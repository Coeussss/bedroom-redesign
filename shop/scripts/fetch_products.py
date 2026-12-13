import html
import json
import os
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PLANNER_PATH = BASE_DIR / "data" / "planner.json"
OUT_PATH = BASE_DIR / "data" / "scraped.json"
IMAGES_DIR = BASE_DIR / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-GB,en;q=0.9",
}

CTX = ssl.create_default_context()


def fetch_url(url: str, timeout: int = 18):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as resp:
            raw = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            charset = "utf-8"
            m = re.search(r"charset=([^\s;]+)", ctype, re.I)
            if m:
                charset = m.group(1).strip('"\'')
            try:
                text = raw.decode(charset, errors="replace")
            except LookupError:
                text = raw.decode("utf-8", errors="replace")
            return resp.status, resp.geturl(), ctype, text, raw
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read().decode("utf-8", errors="replace")[:2000]
        except Exception:
            pass
        return e.code, url, "", body, b""
    except Exception as e:
        return 0, url, "", str(e), b""


def detect_bot_gate(text: str) -> str | None:
    low = text[:30000].lower()
    checks = [
        ("captcha", "captcha" in low and ("robot" in low or "enter the characters" in low or "validatecaptcha" in low)),
        ("cloudflare", "just a moment..." in low and ("cf-browser-verification" in low or "challenge-platform" in low or "turnstile" in low)),
        ("datadome", "datadome" in low and "captcha" in low),
        ("perimeterx", "px-captcha" in low or "press & hold" in low),
        ("akamai", "access denied" in low and "edgesuite" in low),
    ]
    for name, hit in checks:
        if hit:
            return name
    return None


def parse_json_ld(text: str):
    scripts = re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        text,
        re.S | re.I,
    )
    products = []
    for s in scripts:
        s_clean = s.strip()
        if not s_clean:
            continue
        try:
            data = json.loads(s_clean)
        except Exception:
            continue
        stack = [data]
        while stack:
            cur = stack.pop()
            if isinstance(cur, list):
                stack.extend(cur)
            elif isinstance(cur, dict):
                t = cur.get("@type")
                if t == "Product" or (isinstance(t, list) and "Product" in t):
                    products.append(cur)
                if "@graph" in cur:
                    stack.append(cur["@graph"])
    return products


def extract_meta(text: str):
    metas = {}
    for tag in re.findall(r"<meta\s+[^>]+>", text, re.I):
        prop = re.search(r'(?:property|name)=["\']([^"\']+)["\']', tag, re.I)
        cont = re.search(r'content=["\']([^"\']*)["\']', tag, re.I)
        if prop and cont:
            key = prop.group(1).lower()
            val = html.unescape(cont.group(1)).strip()
            if key not in metas and val:
                metas[key] = val
    return metas


def normalize_price(val):
    if val is None:
        return None
    if isinstance(val, (int, float)):
        return round(float(val), 2)
    s = str(val).replace(",", "")
    m = re.search(r"(\d+(?:\.\d{1,2})?)", s)
    if m:
        return round(float(m.group(1)), 2)
    return None


def pick_image_from_ld(prod):
    img = prod.get("image")
    if isinstance(img, str):
        return img
    if isinstance(img, list) and img:
        first = img[0]
        if isinstance(first, str):
            return first
        if isinstance(first, dict):
            return first.get("url") or first.get("contentUrl")
    if isinstance(img, dict):
        return img.get("url") or img.get("contentUrl")
    return None


def pick_price_from_ld(prod):
    offers = prod.get("offers")
    if isinstance(offers, list) and offers:
        offers = offers[0]
    if isinstance(offers, dict):
        for k in ("price", "lowPrice", "highPrice"):
            if k in offers and offers[k] is not None:
                p = normalize_price(offers[k])
                if p is not None:
                    return p, offers.get("priceCurrency", "GBP")
        if "offers" in offers and isinstance(offers["offers"], list) and offers["offers"]:
            sub = offers["offers"][0]
            if isinstance(sub, dict) and sub.get("price") is not None:
                return normalize_price(sub["price"]), sub.get("priceCurrency", "GBP")
    return None, None


def extract_amazon(text: str):
    title = None
    m = re.search(r'<span[^>]+id=["\']productTitle["\'][^>]*>(.*?)</span>', text, re.S | re.I)
    if m:
        title = re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()

    img = None
    # High-res landingImage or colorImages
    for pat in [
        r'data-old-hires=["\'](https://[^"\']+)["\']',
        r'"hiRes"\s*:\s*"(https://m\.media-amazon\.com/images/I/[^"]+)"',
        r'"large"\s*:\s*"(https://m\.media-amazon\.com/images/I/[^"]+)"',
        r'id=["\']landingImage["\'][^>]+src=["\'](https://[^"\']+)["\']',
    ]:
        m = re.search(pat, text)
        if m:
            img = m.group(1).replace("\\/", "/")
            break

    price = None
    # Core price display
    for pat in [
        r'class=["\']a-price\s+aok-align-center[^"\']*["\'][^>]*>.*?<span[^>]*class=["\']a-offscreen["\'][^>]*>\s*£\s*([\d,.]+)\s*</span>',
        r'id=["\']corePriceDisplay_desktop_feature_div["\'][\s\S]{0,2500}?<span[^>]*class=["\']a-offscreen["\'][^>]*>\s*£\s*([\d,.]+)\s*</span>',
        r'id=["\']corePrice_feature_div["\'][\s\S]{0,2500}?<span[^>]*class=["\']a-offscreen["\'][^>]*>\s*£\s*([\d,.]+)\s*</span>',
        r'"priceAmount"\s*:\s*([\d.]+)',
        r'<span[^>]*class=["\']a-offscreen["\'][^>]*>\s*£\s*([\d,.]+)\s*</span>',
    ]:
        m = re.search(pat, text, re.S)
        if m:
            price = normalize_price(m.group(1))
            if price is not None:
                break

    return title, img, price


def try_shopify_json(url: str):
    parsed = urllib.parse.urlparse(url)
    qs = urllib.parse.parse_qs(parsed.query)
    variant_id = qs.get("variant", [None])[0]
    json_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}.json"
    status, _, _, text, _ = fetch_url(json_url)
    if status != 200:
        return None
    try:
        data = json.loads(text)
    except Exception:
        return None
    prod = data.get("product")
    if not prod:
        return None
    title = prod.get("title")
    price = None
    img = None
    variants = prod.get("variants") or []
    chosen = None
    if variant_id:
        for v in variants:
            if str(v.get("id")) == str(variant_id):
                chosen = v
                break
    if not chosen and variants:
        chosen = variants[0]
    if chosen:
        price = normalize_price(chosen.get("price"))
        if chosen.get("title") and chosen.get("title") != "Default Title":
            title = f"{title} ({chosen.get('title')})"
    images = prod.get("images") or []
    if images:
        img = images[0].get("src")
    return {"title": title, "price": price, "imageUrl": img, "currency": "GBP"}


def extract_dunelm(text: str, url: str):
    # Check __NEXT_DATA__
    m = re.search(r'<script[^>]+id=["\']__NEXT_DATA__["\'][^>]*>(.*?)</script>', text, re.S | re.I)
    if not m:
        return None, None, None
    try:
        data = json.loads(m.group(1))
    except Exception:
        return None, None, None
    parsed = urllib.parse.urlparse(url)
    sku = urllib.parse.parse_qs(parsed.query).get("defaultSkuId", [None])[0]

    # Walk JSON for product / sku match
    title = None
    img = None
    price = None

    def walk(obj):
        nonlocal title, img, price
        if isinstance(obj, dict):
            if sku and str(obj.get("skuId") or obj.get("id") or "") == str(sku):
                if not title and obj.get("title"):
                    title = obj.get("title")
                if price is None:
                    p = obj.get("price")
                    if isinstance(p, dict):
                        price = normalize_price(p.get("current") or p.get("amount") or p.get("value"))
                    elif p is not None:
                        price = normalize_price(p)
                if not img:
                    imgs = obj.get("images") or obj.get("media")
                    if isinstance(imgs, list) and imgs:
                        first = imgs[0]
                        if isinstance(first, str):
                            img = first
                        elif isinstance(first, dict):
                            img = first.get("url") or first.get("src")
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for v in obj:
                walk(v)

    walk(data)
    return title, img, price


def download_image(item_id: str, img_url: str, referer: str | None = None):
    if not img_url:
        return None, "no_url"
    if img_url.startswith("//"):
        img_url = "https:" + img_url
    headers = dict(HEADERS)
    headers["Accept"] = "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(img_url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as resp:
            ctype = resp.headers.get("Content-Type", "").lower()
            raw = resp.read()
            if len(raw) < 1000:
                return None, f"too_small({len(raw)})"
            if "image" not in ctype and not raw[:4] in (b"\xff\xd8\xff\xe0", b"\xff\xd8\xff\xe1", b"\x89PNG", b"RIFF"):
                return None, f"not_image({ctype})"
            ext = ".jpg"
            if "png" in ctype or raw[:4] == b"\x89PNG":
                ext = ".png"
            elif "webp" in ctype or (raw[:4] == b"RIFF" and raw[8:12] == b"WEBP"):
                ext = ".webp"
            elif "avif" in ctype:
                ext = ".avif"
            out_file = IMAGES_DIR / f"{item_id}{ext}"
            out_file.write_bytes(raw)
            return f"images/{out_file.name}", "ok"
    except Exception as e:
        return None, str(e)


def process_item(item: dict):
    item_id = item["id"]
    url = (item.get("url") or "").strip()
    result = {
        "id": item_id,
        "url": url,
        "domain": urllib.parse.urlparse(url).netloc if url else "",
        "status": "no_url" if not url else "pending",
        "httpStatus": None,
        "botGate": None,
        "storeTitle": None,
        "livePrice": None,
        "currency": "GBP",
        "imageUrl": None,
        "localImage": None,
        "imageStatus": None,
    }
    if not url:
        return result

    domain = result["domain"].lower()

    # Special fast path for Shopify stores (rugsdirect.co.uk)
    if "rugsdirect.co.uk" in domain and "/products/" in url:
        shop = try_shopify_json(url)
        if shop and (shop.get("imageUrl") or shop.get("price")):
            result["status"] = "ok_shopify_json"
            result["httpStatus"] = 200
            result["storeTitle"] = shop.get("title")
            result["livePrice"] = shop.get("price")
            result["imageUrl"] = shop.get("imageUrl")
            local, ist = download_image(item_id, result["imageUrl"], referer=url)
            result["localImage"] = local
            result["imageStatus"] = ist
            return result

    status, final_url, ctype, text, _ = fetch_url(url)
    result["httpStatus"] = status

    gate = detect_bot_gate(text)
    if gate:
        result["botGate"] = gate
        result["status"] = f"blocked_{gate}"
        return result

    if status != 200:
        result["status"] = f"http_{status}"
        return result

    metas = extract_meta(text)
    lds = parse_json_ld(text)

    title = None
    img = None
    price = None

    if "amazon.co.uk" in domain:
        title, img, price = extract_amazon(text)
    elif "dunelm.com" in domain:
        title, img, price = extract_dunelm(text, url)

    # Fallback / supplement from JSON-LD
    if lds:
        prod = lds[0]
        if not title:
            title = prod.get("name")
        if not img:
            img = pick_image_from_ld(prod)
        if price is None:
            ld_p, ld_cur = pick_price_from_ld(prod)
            if ld_p is not None:
                price = ld_p
                if ld_cur:
                    result["currency"] = ld_cur

    # Fallback from OpenGraph / meta tags
    if not title:
        title = metas.get("og:title") or metas.get("twitter:title")
    if not img:
        img = metas.get("og:image") or metas.get("og:image:secure_url") or metas.get("twitter:image")
    if price is None:
        for mk in ("product:price:amount", "og:price:amount", "twitter:data1"):
            if mk in metas:
                p = normalize_price(metas[mk])
                if p is not None:
                    price = p
                    break

    # Resolve relative image URLs
    if img and img.startswith("/"):
        img = urllib.parse.urljoin(final_url, img)

    result["storeTitle"] = html.unescape(title).strip() if title else None
    result["livePrice"] = price
    result["imageUrl"] = img
    result["status"] = "ok"

    if img:
        local, ist = download_image(item_id, img, referer=final_url)
        result["localImage"] = local
        result["imageStatus"] = ist
    else:
        result["imageStatus"] = "no_image_found"

    return result


def main():
    planner = json.loads(PLANNER_PATH.read_text(encoding="utf-8"))
    items = planner["items"]
    results = {}

    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_item, it): it["id"] for it in items}
        for f in as_completed(futs):
            r = f.result()
            results[r["id"]] = r

    ordered = [results[it["id"]] for it in items]
    OUT_PATH.write_text(json.dumps(ordered, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"{'ID':8} {'HTTP':5} {'STATUS':18} {'PLAN£':7} {'LIVE£':7} {'IMG':22} {'DOMAIN'}")
    print("-" * 100)
    by_id = {it["id"]: it for it in items}
    for r in ordered:
        it = by_id[r["id"]]
        plan_p = it["actualPrice"] if it["actualPrice"] is not None else it["estUnit"]
        live_p = f"{r['livePrice']:.2f}" if r["livePrice"] is not None else "-"
        img_s = r["localImage"] or (r["imageStatus"] or "-")
        print(f"{r['id']:8} {str(r['httpStatus'] or '-'):5} {r['status'][:18]:18} {plan_p:7.2f} {live_p:>7} {img_s[:22]:22} {r['domain']}")


if __name__ == "__main__":
    main()
