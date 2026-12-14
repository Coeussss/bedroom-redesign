#!/usr/bin/env python3
"""
UK Bedroom Redesign — Live Product Link, Stock & Price Checker
Reads shop/data/catalog.json and checks every retailer URL.
Zero external dependencies (Python 3 stdlib only).
"""

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_PATH = os.path.join(ROOT, "shop", "data", "catalog.json")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-GB,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
}


def fetch_url(url, timeout=15):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(300_000).decode("utf-8", errors="ignore")
            return resp.getcode(), resp.geturl(), body, None
    except urllib.error.HTTPError as e:
        return e.code, url, "", f"HTTP {e.code}"
    except Exception as e:
        return 0, url, "", str(e)


def check_rugs_direct(item):
    parsed = urllib.parse.urlparse(item["url"])
    qs = urllib.parse.parse_qs(parsed.query)
    variant_id = qs.get("variant", [None])[0]
    js_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}.js"
    code, _, body, err = fetch_url(js_url)
    if code != 200 or not body:
        return {"status": "warn", "http": code, "live_price": None, "note": err or "Shopify JS unavailable"}
    try:
        data = json.loads(body)
        for v in data.get("variants", []):
            if str(v.get("id")) == str(variant_id):
                price = round(v.get("price", 0) / 100.0, 2)
                avail = v.get("available", False)
                return {
                    "status": "ok" if avail else "oos",
                    "http": 200,
                    "live_price": price,
                    "note": f"{v.get('title')} ({'in stock' if avail else 'OUT OF STOCK'})",
                }
        return {"status": "warn", "http": 200, "live_price": None, "note": f"Variant {variant_id} not found"}
    except Exception as e:
        return {"status": "warn", "http": code, "live_price": None, "note": f"JSON parse error: {e}"}


def extract_price_generic(html, expected, item_id=""):
    if not html:
        return None
    # Special case MYPICTURE UK framed canvas 100x75 table
    if item_id == "item-27":
        m = re.search(r"100x75\s*cm[\s\S]{0,450}?pricecell[\s\S]{0,60}?£\s*(\d+(?:\.\d{2})?)", html, re.I)
        if m:
            return float(m.group(1))
    # Prefer JSON-LD offers price first (avoids shipping £3.95 / £12.95 noise)
    ld_prices = [float(m) for m in re.findall(r'"price"\s*:\s*"?(\d+(?:\.\d{1,2})?)"?', html)]
    ld_valid = [p for p in ld_prices if 1.0 <= p <= 500.0]
    if ld_valid:
        if expected:
            ld_valid.sort(key=lambda p: abs(p - expected))
        return ld_valid[0]
    pound_prices = [float(m) for m in re.findall(r"£\s*(\d+(?:\.\d{2}))", html)]
    candidates = [p for p in pound_prices if 1.0 <= p <= 500.0 and p not in (3.95, 12.95)]
    if not candidates:
        return None
    if expected:
        candidates.sort(key=lambda p: abs(p - expected))
        if abs(candidates[0] - expected) / max(expected, 1) <= 0.45:
            return candidates[0]
    return candidates[0]


def check_item(item):
    url = item.get("url", "")
    if not url:
        return {"status": "missing", "http": 0, "live_price": None, "note": "No URL"}
    if "rugsdirect.co.uk" in url and "variant=" in url:
        return check_rugs_direct(item)

    code, final_url, body, err = fetch_url(url)
    if code == 200:
        expected = item.get("livePackPrice") or item.get("liveUnitPrice")
        price = extract_price_generic(body, expected, item.get("id", ""))
        lower = body.lower()
        oos = any(k in lower for k in ["currently unavailable", "out of stock", "sold out"])
        blocked = (
            ("enter the characters you see below" in lower)
            or ("cf-browser-verification" in lower)
            or ("access denied" in lower and len(body) < 15000)
        )
        if blocked:
            return {"status": "blocked", "http": 200, "live_price": None, "note": "Bot wall (manual browser check)"}
        return {
            "status": "oos" if oos else "ok",
            "http": 200,
            "live_price": price,
            "note": "Possible OOS phrase detected" if oos else "Reachable",
        }
    if code in (202, 403, 429, 503):
        return {"status": "blocked", "http": code, "live_price": None, "note": f"Bot protection ({code})"}
    return {"status": "fail", "http": code, "live_price": None, "note": err or f"HTTP {code}"}


def main():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    items = catalog.get("items", [])
    results = []
    ok = blocked = warn = fail = 0
    drift_list = []

    print(f"Checking {len(items)} UK product URLs ({datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')})...\n")
    for idx, item in enumerate(items, 1):
        res = check_item(item)
        saved_pack = float(item.get("livePackPrice") or item.get("liveUnitPrice") or 0)
        live_p = res["live_price"]
        delta_str = ""
        if live_p is not None and saved_pack > 0:
            diff = round(live_p - saved_pack, 2)
            if abs(diff) >= 0.50:
                delta_str = f" [DRIFT: saved £{saved_pack:.2f} -> live £{live_p:.2f} ({diff:+.2f})]"
                drift_list.append((item["id"], item["title"], saved_pack, live_p, diff))
            else:
                delta_str = f" [£{live_p:.2f} match]"

        st = res["status"]
        if st == "ok":
            ok += 1
        elif st == "blocked":
            blocked += 1
        elif st in ("warn", "oos"):
            warn += 1
        else:
            fail += 1

        print(f"{idx:2d}. [{st.upper():7s}] {item['id']:7s} ({item['retailer']:12s}) HTTP {res['http']:3d} | {res['note']}{delta_str}")
        results.append({"id": item["id"], "retailer": item["retailer"], "title": item["title"], "saved": saved_pack, **res})

    print(f"\nSummary: {ok} OK | {blocked} bot-protected | {warn} warn/OOS | {fail} dead links")
    if drift_list:
        print("\nPrice drifts >= £0.50:")
        for d in drift_list:
            print(f"  - {d[0]}: £{d[2]:.2f} -> £{d[3]:.2f} ({d[4]:+.2f}) — {d[1]}")

    # Write markdown summary if GITHUB_STEP_SUMMARY is set
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as sf:
            sf.write(f"## UK Bedroom Redesign — Weekly Price & Link Check\n\n")
            sf.write(f"- **OK:** {ok} | **Bot-protected:** {blocked} | **Warn/OOS:** {warn} | **Dead links:** {fail}\n\n")
            sf.write("| Item | Retailer | Status | Saved | Live | Notes |\n|---|---|---|---|---|---|\n")
            for r in results:
                lp = f"£{r['live_price']:.2f}" if r["live_price"] is not None else "—"
                sf.write(f"| {r['id']} | {r['retailer']} | {r['status'].upper()} ({r['http']}) | £{r['saved']:.2f} | {lp} | {r['note']} |\n")

    sys.exit(1 if fail > 0 else 0)


if __name__ == "__main__":
    main()
