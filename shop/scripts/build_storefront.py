import base64
import io
import json
import math
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent
CATALOG_PATH = BASE_DIR / "data" / "catalog.json"
IMAGES_WEB_DIR = BASE_DIR / "images_web"
ARTIFACT_DIR = Path(r"C:\Users\robbi\.gemini\antigravity\brain\dcf2fa64-2fec-434c-bd10-97235cbcf42c")
ARTIFACT_IMG_DIR = ARTIFACT_DIR / "product_images"
OUT_HTML = BASE_DIR / "index.html"

IMAGES_WEB_DIR.mkdir(parents=True, exist_ok=True)
ARTIFACT_IMG_DIR.mkdir(parents=True, exist_ok=True)


def load_font(size: int, bold: bool = False):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for c in candidates:
        if Path(c).exists():
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                pass
    return ImageFont.load_default()


def prepare_images(catalog: dict):
    """Convert all local images to crisp 720px JPEG for universal browser + artifact support and return base64 map."""
    b64_map = {}
    jpg_paths = {}
    for it in catalog["items"]:
        iid = it["id"]
        local = it.get("localImage")
        if not local:
            continue
        src = BASE_DIR / local
        if not src.exists():
            continue
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if im.mode in ("RGBA", "LA", "P"):
                bg = Image.new("RGB", im.size, (250, 248, 245))
                if im.mode == "P":
                    im = im.convert("RGBA")
                bg.paste(im, mask=im.split()[-1] if im.mode in ("RGBA", "LA") else None)
                im = bg
            else:
                im = im.convert("RGB")
            im.thumbnail((720, 720), Image.Resampling.LANCZOS)

            web_jpg = IMAGES_WEB_DIR / f"{iid}.jpg"
            im.save(web_jpg, format="JPEG", quality=84, optimize=True)

            # Copy crisp thumbnail into artifact dir for Antigravity markdown artifact
            art_jpg = ARTIFACT_IMG_DIR / f"{iid}.jpg"
            shutil.copy2(web_jpg, art_jpg)

            # Embedded base64 (max 560px quality 80 keeps single-file HTML fast & crisp)
            im_emb = im.copy()
            im_emb.thumbnail((560, 560), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            im_emb.save(buf, format="JPEG", quality=80, optimize=True)
            b64_map[iid] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
            jpg_paths[iid] = web_jpg
    return b64_map, jpg_paths


def build_moodboard(catalog: dict, jpg_paths: dict):
    """Render a clean 2700K visual shopping board composite PNG."""
    items = catalog["items"]
    cols = 6
    rows = math.ceil(len(items) / cols)
    pad = 24
    gap = 18
    card_w = 240
    card_h = 308
    header_h = 128
    footer_h = 54
    W = pad * 2 + cols * card_w + (cols - 1) * gap
    H = header_h + pad + rows * card_h + (rows - 1) * gap + footer_h

    canvas = Image.new("RGB", (W, H), (20, 18, 16))
    draw = ImageDraw.Draw(canvas)

    f_title = load_font(28, bold=True)
    f_sub = load_font(16, bold=False)
    f_kpi = load_font(20, bold=True)
    f_card_t = load_font(13, bold=True)
    f_card_p = load_font(15, bold=True)
    f_card_m = load_font(12, bold=False)

    # Calculate totals for header & summary block
    live_checkout = 0.0
    plan_total = 0.0
    est_total = 0.0
    cat_totals = {}
    ret_totals = {}
    for it in items:
        q = it["qty"]
        est_total += it["estUnit"] * q
        pu = it["plannerUnit"] if it["plannerUnit"] is not None else it["estUnit"]
        plan_total += pu * q
        ps = it["packSize"]
        packs = math.ceil(q / ps)
        pp = it["livePackPrice"] if it["livePackPrice"] is not None else pu
        line_c = packs * pp
        live_checkout += line_c
        cat_totals[it["categoryName"]] = cat_totals.get(it["categoryName"], 0.0) + line_c
        ret_totals[it["retailer"]] = ret_totals.get(it["retailer"], 0.0) + line_c

    # Header bar
    retailer_count = len({it["retailer"] for it in items})
    draw.rectangle([0, 0, W, header_h], fill=(28, 24, 21))
    draw.line([0, header_h - 1, W, header_h - 1], fill=(64, 54, 44), width=2)
    draw.text((pad, 28), "2700K BEDROOM REDESIGN — SHOPPING BOARD", fill=(246, 239, 230), font=f_title)
    draw.text(
        (pad, 70),
        f"{len(items)} Curated Picks across {retailer_count} UK Stores  ·  Warm Oak, Cream Linen, Brushed Brass & 2700K Amber",
        fill=(186, 173, 158),
        font=f_sub,
    )

    # Right-side KPI pill
    kpi_text = f"Live Cart: £{live_checkout:,.2f}  |  Planner: £{plan_total:,.2f}  |  Budget: £{catalog['targetBudget']:,.0f}"
    tw = draw.textlength(kpi_text, font=f_kpi)
    bx1 = W - pad - tw - 34
    draw.rounded_rectangle([bx1, 36, W - pad, 90], radius=14, fill=(40, 34, 28), outline=(255, 180, 84), width=2)
    draw.text((bx1 + 17, 50), kpi_text, fill=(255, 198, 122), font=f_kpi)

    for idx, it in enumerate(items):
        r, c = divmod(idx, cols)
        x = pad + c * (card_w + gap)
        y = header_h + pad + r * (card_h + gap)
        draw.rounded_rectangle([x, y, x + card_w, y + card_h], radius=14, fill=(31, 27, 24), outline=(58, 50, 43), width=1)

        # Image box
        img_box = [x + 10, y + 10, x + card_w - 10, y + 206]
        draw.rounded_rectangle(img_box, radius=10, fill=(247, 244, 239))
        p = jpg_paths.get(it["id"])
        if p and p.exists():
            with Image.open(p) as im:
                im = im.convert("RGB")
                im.thumbnail((card_w - 28, 188), Image.Resampling.LANCZOS)
                ix = x + 10 + ((card_w - 20) - im.width) // 2
                iy = y + 10 + (196 - im.height) // 2
                canvas.paste(im, (ix, iy))
        else:
            # Tasteful warm abstract placeholder for item-13 (no URL)
            draw.rounded_rectangle([x + 30, y + 36, x + card_w - 30, y + 178], radius=4, fill=(235, 224, 206), outline=(176, 134, 88), width=6)
            draw.rectangle([x + 36, y + 114, x + card_w - 36, y + 148], fill=(196, 118, 82))
            draw.rectangle([x + 36, y + 148, x + card_w - 36, y + 172], fill=(74, 67, 62))
            draw.text((x + 68, y + 66), "No Link Yet", fill=(95, 76, 58), font=f_card_t)

        # Retailer badge
        ret = it["retailer"]
        rw = draw.textlength(ret, font=f_card_m) + 14
        draw.rounded_rectangle([x + 16, y + 16, x + 16 + rw, y + 36], radius=6, fill=(24, 21, 18))
        draw.text((x + 23, y + 19), ret, fill=(255, 198, 122), font=f_card_m)

        # Qty badge if > 1
        if it["qty"] > 1:
            qt = f"×{it['qty']}"
            qw = draw.textlength(qt, font=f_card_m) + 14
            draw.rounded_rectangle([x + card_w - 16 - qw, y + 16, x + card_w - 16, y + 36], radius=6, fill=(255, 180, 84))
            draw.text((x + card_w - 16 - qw + 7, y + 19), qt, fill=(24, 20, 16), font=f_card_m)

        # Title (2 lines max)
        title = it["title"]
        words = title.split()
        lines = []
        cur = ""
        for w in words:
            test = (cur + " " + w).strip()
            if draw.textlength(test, font=f_card_t) <= card_w - 24:
                cur = test
            else:
                lines.append(cur)
                cur = w
                if len(lines) == 2:
                    break
        if cur and len(lines) < 2:
            lines.append(cur)
        if len(lines) == 2 and len(" ".join(words)) > len(" ".join(lines)):
            lines[1] = lines[1][:26].rstrip() + "…"

        ty = y + 216
        for ln in lines:
            draw.text((x + 12, ty), ln, fill=(241, 234, 224), font=f_card_t)
            ty += 17

        # Price line
        pu = it["plannerUnit"] if it["plannerUnit"] is not None else it["estUnit"]
        ps = it["packSize"]
        packs = math.ceil(it["qty"] / ps)
        pp = it["livePackPrice"] if it["livePackPrice"] is not None else pu
        line_p = packs * pp
        price_str = f"£{line_p:.2f}"
        draw.text((x + 12, y + card_h - 32), price_str, fill=(255, 180, 84), font=f_card_p)
        sub_str = f"{it['categoryShort']}" + (f" · {packs}×{ps}pk" if ps > 1 else (f" · £{pp:.2f} ea" if it["qty"] > 1 else ""))
        sw = draw.textlength(sub_str, font=f_card_m)
        draw.text((x + card_w - 12 - sw, y + card_h - 29), sub_str, fill=(166, 152, 138), font=f_card_m)

    # Fill empty bottom-right area on last row with Editorial Cost Summary Panel
    last_row_count = len(items) % cols or cols
    empty_cols = cols - last_row_count
    if empty_cols >= 3:
        sx = pad + last_row_count * (card_w + gap)
        sy = header_h + pad + (rows - 1) * (card_h + gap)
        sw_box = empty_cols * card_w + (empty_cols - 1) * gap
        draw.rounded_rectangle([sx, sy, sx + sw_box, sy + card_h], radius=14, fill=(28, 24, 21), outline=(74, 63, 52), width=2)
        f_sec = load_font(18, bold=True)
        f_big = load_font(28, bold=True)
        f_row = load_font(14, bold=False)
        f_row_b = load_font(14, bold=True)

        # Left column: Headline Totals + Budget bar
        draw.text((sx + 24, sy + 20), "COST & BUDGET SNAPSHOT", fill=(255, 180, 84), font=f_sec)
        draw.text((sx + 24, sy + 54), f"£{live_checkout:,.2f}", fill=(246, 239, 230), font=f_big)
        draw.text((sx + 24, sy + 90), f"Live Store Checkout ({len(items)} items w/ pack math)", fill=(176, 163, 148), font=f_card_m)
        draw.text((sx + 24, sy + 122), f"Your Planner Total:   £{plan_total:,.2f}", fill=(224, 214, 200), font=f_row_b)
        draw.text((sx + 24, sy + 148), f"Original Estimates:   £{est_total:,.2f}", fill=(176, 163, 148), font=f_row)
        draw.text((sx + 24, sy + 174), f"Saved vs. Estimate:   £{est_total - live_checkout:,.2f}", fill=(99, 199, 141), font=f_row_b)
        draw.text((sx + 24, sy + 200), f"Under £1,500 Target:  £{catalog['targetBudget'] - live_checkout:,.2f}", fill=(99, 199, 141), font=f_row_b)

        # Progress bar
        bar_x1, bar_y1, bar_x2, bar_y2 = sx + 24, sy + 240, sx + 320, sy + 256
        draw.rounded_rectangle([bar_x1, bar_y1, bar_x2, bar_y2], radius=8, fill=(44, 38, 33))
        fill_w = int((bar_x2 - bar_x1) * min(1.0, live_checkout / catalog["targetBudget"]))
        draw.rounded_rectangle([bar_x1, bar_y1, bar_x1 + fill_w, bar_y2], radius=8, fill=(255, 180, 84))
        draw.text((sx + 24, sy + 266), f"{live_checkout / catalog['targetBudget'] * 100:.1f}% of £1,500 budget used", fill=(166, 152, 138), font=f_card_m)

        # Middle column: By Category
        cx2 = sx + 356
        draw.line([cx2 - 20, sy + 20, cx2 - 20, sy + card_h - 20], fill=(54, 46, 39), width=1)
        draw.text((cx2, sy + 20), "BY CATEGORY", fill=(255, 180, 84), font=f_sec)
        cy = sy + 62
        for cname, cval in cat_totals.items():
            draw.text((cx2, cy), cname, fill=(230, 220, 208), font=f_row)
            vs = f"£{cval:.2f}"
            vw = draw.textlength(vs, font=f_row_b)
            draw.text((cx2 + 275 - vw, cy), vs, fill=(255, 198, 122), font=f_row_b)
            cy += 40

        # Right column: Top Retailers
        cx3 = sx + 668
        draw.line([cx3 - 20, sy + 20, cx3 - 20, sy + card_h - 20], fill=(54, 46, 39), width=1)
        draw.text((cx3, sy + 20), "BY RETAILER", fill=(255, 180, 84), font=f_sec)
        ry = sy + 62
        for rname, rval in sorted(ret_totals.items(), key=lambda kv: -kv[1]):
            draw.text((cx3, ry), rname, fill=(230, 220, 208), font=f_row)
            vs = f"£{rval:.2f}"
            vw = draw.textlength(vs, font=f_row_b)
            draw.text((sx + sw_box - 24 - vw, ry), vs, fill=(246, 239, 230), font=f_row_b)
            ry += 34

    draw.text(
        (pad, H - 36),
        f"Original Budget Estimate: £{est_total:,.2f}   ·   Live Checkout Savings vs. Estimate: £{est_total - live_checkout:,.2f}   ·   Remaining under £1,500 Target: £{catalog['targetBudget'] - live_checkout:,.2f}",
        fill=(154, 142, 130),
        font=f_sub,
    )

    out_proj = BASE_DIR / "room-moodboard.png"
    out_art = ARTIFACT_DIR / "room-moodboard.png"
    canvas.save(out_proj, optimize=True)
    shutil.copy2(out_proj, out_art)
    print(f"Moodboard saved: {out_proj} ({out_proj.stat().st_size // 1024} KB)")


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>2700K Room Edit — Personal Bedroom Redesign Store</title>
  <style>
    :root {
      --bg: #12100e;
      --bg-elev: #1a1714;
      --card: #1f1b18;
      --card-hover: #26211d;
      --border: #332c25;
      --border-strong: #4a3f34;
      --text: #f5efe6;
      --text-muted: #b0a394;
      --text-soft: #7f7366;
      --amber: #ffb454;
      --amber-deep: #d9892b;
      --amber-soft: rgba(255, 180, 84, 0.14);
      --green: #63c78d;
      --green-soft: rgba(99, 199, 141, 0.14);
      --rust: #e07a5f;
      --rust-soft: rgba(224, 122, 95, 0.15);
      --studio-bg: #f6f3ee;
      --shadow: 0 12px 32px rgba(0, 0, 0, 0.36);
      --radius: 16px;
      --radius-sm: 10px;
    }

    [data-theme="light"] {
      --bg: #f6f2eb;
      --bg-elev: #fdfbf7;
      --card: #ffffff;
      --card-hover: #fcfaf6;
      --border: #e5ddd1;
      --border-strong: #cfc2b1;
      --text: #221c16;
      --text-muted: #685c4f;
      --text-soft: #978a7c;
      --amber: #c47418;
      --amber-deep: #9c580b;
      --amber-soft: rgba(196, 116, 24, 0.11);
      --green: #228751;
      --green-soft: rgba(34, 135, 81, 0.11);
      --rust: #c2553a;
      --rust-soft: rgba(194, 85, 58, 0.11);
      --studio-bg: #f4f0e8;
      --shadow: 0 10px 28px rgba(42, 31, 18, 0.08);
    }

    * { box-sizing: border-box; }
    html, body {
      margin: 0;
      padding: 0;
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, Helvetica, Arial, sans-serif;
      font-size: 14px;
      line-height: 1.45;
      -webkit-font-smoothing: antialiased;
    }

    a { color: inherit; text-decoration: none; }
    button, input, select { font: inherit; color: inherit; }

    /* Sticky Top Navbar */
    .topbar {
      position: sticky;
      top: 0;
      z-index: 40;
      background: color-mix(in srgb, var(--bg) 88%, transparent);
      backdrop-filter: blur(14px);
      border-bottom: 1px solid var(--border);
    }
    .topbar-inner {
      max-width: 1440px;
      margin: 0 auto;
      padding: 12px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .brand-dot {
      width: 34px;
      height: 34px;
      border-radius: 10px;
      background: radial-gradient(circle at 35% 35%, #ffe0a8, var(--amber) 60%, #9b5a14);
      box-shadow: 0 0 22px rgba(255, 180, 84, 0.35);
      display: grid;
      place-items: center;
      color: #1c140c;
      font-weight: 800;
      font-size: 13px;
      letter-spacing: -0.02em;
    }
    .brand h1 {
      margin: 0;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.03em;
      text-transform: uppercase;
    }
    .brand p {
      margin: 0;
      font-size: 12px;
      color: var(--text-muted);
    }

    .topbar-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .segmented {
      display: inline-flex;
      background: var(--bg-elev);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 3px;
      gap: 2px;
    }
    .segmented button {
      border: none;
      background: transparent;
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
      cursor: pointer;
      transition: all 0.16s ease;
    }
    .segmented button.active {
      background: var(--amber);
      color: #19120b;
    }

    .icon-btn {
      border: 1px solid var(--border);
      background: var(--bg-elev);
      color: var(--text);
      padding: 7px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
    }
    .icon-btn:hover { border-color: var(--amber); }

    .bag-btn {
      border: none;
      background: var(--amber);
      color: #19120b;
      padding: 8px 16px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      box-shadow: 0 4px 18px rgba(255, 180, 84, 0.25);
      transition: transform 0.15s ease, filter 0.15s ease;
    }
    .bag-btn:hover { transform: translateY(-1px); filter: brightness(1.06); }
    .bag-count {
      background: rgba(25, 18, 11, 0.16);
      padding: 2px 7px;
      border-radius: 999px;
      font-size: 11px;
      font-variant-numeric: tabular-nums;
    }

    /* Main Container */
    .container {
      max-width: 1440px;
      margin: 0 auto;
      padding: 24px 24px 72px;
    }

    /* Hero Summary Section */
    .hero {
      display: grid;
      grid-template-columns: 1.55fr 1fr;
      gap: 18px;
      margin-bottom: 22px;
    }
    @media (max-width: 980px) {
      .hero { grid-template-columns: 1fr; }
    }
    .panel {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px 22px;
    }

    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
      margin-bottom: 18px;
    }
    @media (max-width: 720px) {
      .kpi-grid { grid-template-columns: repeat(2, 1fr); }
    }
    .kpi {
      background: var(--bg-elev);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 14px;
    }
    .kpi-label {
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-muted);
      margin-bottom: 4px;
    }
    .kpi-val {
      font-size: 24px;
      font-weight: 800;
      font-variant-numeric: tabular-nums;
      letter-spacing: -0.02em;
    }
    .kpi-val.amber { color: var(--amber); }
    .kpi-val.green { color: var(--green); }
    .kpi-sub {
      font-size: 11.5px;
      color: var(--text-muted);
      margin-top: 3px;
    }

    /* Budget Progress */
    .budget-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 8px;
      font-size: 12.5px;
    }
    .budget-bar {
      height: 10px;
      border-radius: 999px;
      background: var(--bg-elev);
      border: 1px solid var(--border);
      overflow: hidden;
      display: flex;
    }
    .budget-seg {
      height: 100%;
      transition: width 0.3s ease;
    }
    .cat-legend {
      display: flex;
      flex-wrap: wrap;
      gap: 10px 16px;
      margin-top: 12px;
      font-size: 12px;
      color: var(--text-muted);
    }
    .legend-item {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      cursor: pointer;
    }
    .legend-item:hover { color: var(--text); }
    .legend-swatch {
      width: 9px;
      height: 9px;
      border-radius: 3px;
    }

    /* Retailer Breakdown Card */
    .retailer-list {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 8px;
      margin-top: 10px;
    }
    @media (max-width: 520px) {
      .retailer-list { grid-template-columns: 1fr; }
    }
    .retailer-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 11px;
      border-radius: 10px;
      background: var(--bg-elev);
      border: 1px solid var(--border);
      cursor: pointer;
      transition: border-color 0.15s ease;
      font-size: 12.5px;
    }
    .retailer-row:hover, .retailer-row.active {
      border-color: var(--amber);
    }
    .retailer-row .r-name { font-weight: 600; }
    .retailer-row .r-cnt { color: var(--text-soft); font-size: 11px; margin-left: 4px; }
    .retailer-row .r-price { font-weight: 700; font-variant-numeric: tabular-nums; color: var(--amber); }

    /* Toolbar */
    .toolbar {
      display: flex;
      flex-direction: column;
      gap: 12px;
      margin-bottom: 20px;
    }
    .cat-pills {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 4px;
      scrollbar-width: thin;
    }
    .pill {
      white-space: nowrap;
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--text-muted);
      padding: 8px 14px;
      border-radius: 999px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      transition: all 0.15s ease;
    }
    .pill:hover { border-color: var(--border-strong); color: var(--text); }
    .pill.active {
      background: var(--amber-soft);
      border-color: var(--amber);
      color: var(--amber);
    }
    .pill .pill-sum {
      font-size: 11px;
      opacity: 0.85;
      font-variant-numeric: tabular-nums;
    }

    .controls-row {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
      justify-content: space-between;
    }
    .controls-left, .controls-right {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
    }
    .search-box {
      position: relative;
      min-width: 240px;
      flex: 1;
    }
    .search-box input {
      width: 100%;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 12px 8px 34px;
      font-size: 13px;
      outline: none;
    }
    .search-box input:focus { border-color: var(--amber); }
    .search-icon {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-soft);
      pointer-events: none;
    }

    select.ctrl {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 12px;
      font-size: 12.5px;
      outline: none;
      cursor: pointer;
    }
    select.ctrl:focus { border-color: var(--amber); }

    /* Product Grid */
    .product-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 18px;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease, opacity 0.18s ease;
    }
    .card:hover {
      transform: translateY(-2px);
      border-color: var(--border-strong);
      box-shadow: var(--shadow);
    }
    .card.excluded {
      opacity: 0.48;
      filter: grayscale(0.45);
    }

    .card-media {
      position: relative;
      aspect-ratio: 4 / 3.4;
      background: var(--studio-bg);
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
      cursor: zoom-in;
      padding: 12px;
    }
    .card-media img {
      max-width: 100%;
      max-height: 100%;
      object-fit: contain;
      border-radius: 6px;
      transition: transform 0.25s ease;
    }
    .card:hover .card-media img { transform: scale(1.03); }

    .badge-tl {
      position: absolute;
      top: 10px;
      left: 10px;
      background: rgba(18, 16, 14, 0.84);
      color: #f8e5c8;
      backdrop-filter: blur(6px);
      padding: 4px 9px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.02em;
    }
    .badge-tr {
      position: absolute;
      top: 10px;
      right: 10px;
      display: flex;
      gap: 5px;
    }
    .status-chip {
      padding: 4px 9px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      border: none;
    }
    .status-chip.bought {
      background: rgba(20, 48, 34, 0.88);
      color: #8ce4b0;
    }
    .status-chip.tobuy {
      background: rgba(196, 116, 24, 0.92);
      color: #fff;
    }
    .badge-bl {
      position: absolute;
      bottom: 10px;
      left: 10px;
      background: rgba(18, 16, 14, 0.78);
      color: #fff;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 600;
    }

    .card-body {
      padding: 15px 16px 14px;
      display: flex;
      flex-direction: column;
      flex: 1;
      gap: 8px;
    }
    .card-cat {
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.07em;
      color: var(--amber);
      font-weight: 700;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .card-title {
      margin: 0;
      font-size: 15px;
      font-weight: 700;
      line-height: 1.3;
      color: var(--text);
    }
    .card-store-title {
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.35;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }
    .card-note {
      font-size: 11.5px;
      color: var(--text-soft);
      background: var(--bg-elev);
      border-left: 2px solid var(--border-strong);
      padding: 6px 9px;
      border-radius: 0 6px 6px 0;
    }
    .stock-flag {
      font-size: 11.5px;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }
    .delta-pill {
      display: inline-flex;
      padding: 2px 7px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .delta-pill.down { background: var(--green-soft); color: var(--green); }
    .delta-pill.up { background: var(--rust-soft); color: var(--rust); }
    .delta-pill.pack { background: var(--amber-soft); color: var(--amber); }

    .price-block {
      margin-top: auto;
      padding-top: 10px;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 10px;
    }
    .price-main {
      font-size: 22px;
      font-weight: 800;
      font-variant-numeric: tabular-nums;
      color: var(--text);
      line-height: 1.1;
    }
    .price-unit {
      font-size: 11.5px;
      color: var(--text-muted);
      margin-top: 2px;
      font-variant-numeric: tabular-nums;
    }
    .price-est {
      font-size: 11.5px;
      color: var(--text-soft);
      text-decoration: line-through;
      margin-left: 6px;
      font-weight: 500;
    }

    .card-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 10px 16px 14px;
    }
    .qty-stepper {
      display: inline-flex;
      align-items: center;
      background: var(--bg-elev);
      border: 1px solid var(--border);
      border-radius: 9px;
      overflow: hidden;
    }
    .qty-stepper button {
      border: none;
      background: transparent;
      width: 28px;
      height: 30px;
      cursor: pointer;
      font-weight: 700;
      color: var(--text);
    }
    .qty-stepper button:hover { background: var(--border); }
    .qty-stepper span {
      min-width: 26px;
      text-align: center;
      font-weight: 700;
      font-size: 12.5px;
      font-variant-numeric: tabular-nums;
    }

    .btn-row {
      display: flex;
      gap: 6px;
      align-items: center;
    }
    .btn-sm {
      border: 1px solid var(--border);
      background: var(--bg-elev);
      color: var(--text);
      padding: 6px 10px;
      border-radius: 9px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .btn-sm:hover { border-color: var(--amber); color: var(--amber); }
    .btn-sm.in-bag {
      border-color: var(--green);
      color: var(--green);
      background: var(--green-soft);
    }
    .btn-store {
      background: var(--amber);
      color: #19120b;
      border: none;
      padding: 7px 12px;
      border-radius: 9px;
      font-size: 12px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      cursor: pointer;
    }
    .btn-store:hover { filter: brightness(1.08); }
    .btn-store.secondary {
      background: var(--bg-elev);
      color: var(--amber);
      border: 1px solid var(--amber);
    }

    /* Moodboard View */
    .moodboard-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
      gap: 12px;
    }
    .mb-tile {
      position: relative;
      aspect-ratio: 1 / 1;
      background: var(--studio-bg);
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid var(--border);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 12px;
    }
    .mb-tile img {
      max-width: 100%;
      max-height: 100%;
      object-fit: contain;
      transition: transform 0.25s ease;
    }
    .mb-tile:hover img { transform: scale(1.05); }
    .mb-overlay {
      position: absolute;
      inset: auto 0 0 0;
      background: linear-gradient(transparent, rgba(16, 13, 10, 0.92) 40%);
      padding: 26px 12px 10px;
      color: #fff;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 8px;
    }
    .mb-overlay .mb-name {
      font-size: 12px;
      font-weight: 600;
      line-height: 1.25;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }
    .mb-overlay .mb-price {
      font-size: 14px;
      font-weight: 800;
      color: #ffb454;
      white-space: nowrap;
      font-variant-numeric: tabular-nums;
    }

    /* Ledger Table View */
    .ledger-wrap {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow-x: auto;
    }
    table.ledger {
      width: 100%;
      border-collapse: collapse;
      min-width: 820px;
    }
    table.ledger th {
      text-align: left;
      padding: 12px 14px;
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-muted);
      border-bottom: 1px solid var(--border);
      background: var(--bg-elev);
    }
    table.ledger td {
      padding: 10px 14px;
      border-bottom: 1px solid var(--border);
      vertical-align: middle;
    }
    table.ledger tr:last-child td { border-bottom: none; }
    table.ledger tr:hover td { background: var(--card-hover); }
    .thumb-sm {
      width: 48px;
      height: 48px;
      border-radius: 8px;
      background: var(--studio-bg);
      padding: 3px;
      object-fit: contain;
      cursor: zoom-in;
    }
    .num { text-align: right; font-variant-numeric: tabular-nums; }

    /* Drawer (Shopping Bag) */
    .drawer-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.58);
      backdrop-filter: blur(4px);
      z-index: 60;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s ease;
    }
    .drawer-backdrop.open { opacity: 1; pointer-events: auto; }
    .drawer {
      position: fixed;
      top: 0;
      right: 0;
      bottom: 0;
      width: min(470px, 100vw);
      background: var(--bg-elev);
      border-left: 1px solid var(--border);
      z-index: 65;
      transform: translateX(100%);
      transition: transform 0.24s cubic-bezier(0.2, 0.8, 0.2, 1);
      display: flex;
      flex-direction: column;
    }
    .drawer.open { transform: translateX(0); }
    .drawer-head {
      padding: 18px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .drawer-head h2 { margin: 0; font-size: 17px; }
    .drawer-body {
      flex: 1;
      overflow-y: auto;
      padding: 16px 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    .bag-group {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      overflow: hidden;
    }
    .bag-group-head {
      padding: 10px 14px;
      background: var(--bg);
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-weight: 700;
      font-size: 13px;
    }
    .bag-item {
      padding: 10px 14px;
      display: flex;
      align-items: center;
      gap: 10px;
      border-bottom: 1px solid var(--border);
    }
    .bag-item:last-child { border-bottom: none; }
    .bag-item img {
      width: 42px;
      height: 42px;
      border-radius: 7px;
      background: var(--studio-bg);
      object-fit: contain;
      padding: 2px;
    }
    .bag-item-info { flex: 1; min-width: 0; }
    .bag-item-title {
      font-size: 12.5px;
      font-weight: 600;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .bag-item-sub { font-size: 11px; color: var(--text-muted); }
    .drawer-foot {
      padding: 16px 20px;
      border-top: 1px solid var(--border);
      background: var(--card);
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .total-line {
      display: flex;
      justify-content: space-between;
      font-size: 13px;
      color: var(--text-muted);
    }
    .total-line.grand {
      font-size: 18px;
      font-weight: 800;
      color: var(--text);
      padding-top: 6px;
      border-top: 1px solid var(--border);
    }

    /* Quick-View Lightbox Modal */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.72);
      backdrop-filter: blur(6px);
      z-index: 80;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .modal-backdrop.open { display: flex; }
    .modal {
      width: min(860px, 100%);
      max-height: 92vh;
      overflow-y: auto;
      background: var(--card);
      border: 1px solid var(--border-strong);
      border-radius: 20px;
      display: grid;
      grid-template-columns: 1fr 1.1fr;
      box-shadow: 0 24px 64px rgba(0, 0, 0, 0.55);
    }
    @media (max-width: 740px) {
      .modal { grid-template-columns: 1fr; }
    }
    .modal-media {
      background: var(--studio-bg);
      padding: 24px;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 300px;
    }
    .modal-media img {
      max-width: 100%;
      max-height: 440px;
      object-fit: contain;
      border-radius: 8px;
    }
    .modal-info {
      padding: 22px 24px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .field-row {
      display: flex;
      gap: 8px;
      align-items: center;
    }
    .field-row input {
      flex: 1;
      background: var(--bg-elev);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 7px 10px;
      font-size: 12.5px;
    }

    /* Prep Checklist Strip */
    .prep-strip {
      margin-top: 28px;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 20px;
    }
    .prep-list {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 10px;
      margin-top: 10px;
    }
    .prep-item {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding: 10px 12px;
      border-radius: 10px;
      background: var(--bg-elev);
      border: 1px solid var(--border);
      cursor: pointer;
      font-size: 12.5px;
    }
    .prep-item.done { opacity: 0.58; text-decoration: line-through; }
    .prep-item input { accent-color: var(--amber); margin-top: 2px; }

    @media print {
      .topbar, .toolbar, .drawer, .drawer-backdrop, .modal-backdrop { display: none !important; }
      body { background: #fff; color: #000; }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand">
        <div class="brand-dot">27K</div>
        <div>
          <h1>2700K Room Edit</h1>
          <p id="brandSub">Your Curated Bedroom Redesign Storefront</p>
        </div>
      </div>

      <div class="topbar-actions">
        <div class="segmented" id="priceModeSwitch" title="Switch pricing basis">
          <button data-mode="live" class="active">Live Store Prices</button>
          <button data-mode="planner">Planner Prices</button>
          <button data-mode="est">Original Est.</button>
        </div>
        <button class="icon-btn" id="themeToggle" title="Toggle Warm Dark / Daylight">☀ Light</button>
        <button class="icon-btn" id="resetBtn" title="Reset quantities & toggles">↺ Reset</button>
        <button class="bag-btn" id="openBagBtn">
          <span>Shopping Bag</span>
          <span id="bagTotalPill">£0.00</span>
          <span class="bag-count" id="bagCountPill">26</span>
        </button>
      </div>
    </div>
  </header>

  <main class="container">
    <!-- Hero Cost & Retailer Breakdown -->
    <section class="hero">
      <div class="panel">
        <div class="kpi-grid">
          <div class="kpi">
            <div class="kpi-label" id="kpiMainLabel">Live Checkout Total</div>
            <div class="kpi-val amber" id="kpiTotal">£0.00</div>
            <div class="kpi-sub" id="kpiTotalSub">Includes pack-size math</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Remaining Budget</div>
            <div class="kpi-val green" id="kpiRemaining">£0.00</div>
            <div class="kpi-sub" id="kpiBudgetSub">of £1,500 target</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Saved vs. Estimates</div>
            <div class="kpi-val" id="kpiSavings">£0.00</div>
            <div class="kpi-sub" id="kpiEstSub">Orig. estimate £0</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Still To Buy</div>
            <div class="kpi-val" id="kpiToBuy">£0.00</div>
            <div class="kpi-sub" id="kpiToBuySub">0 of 26 items left</div>
          </div>
        </div>

        <div class="budget-header">
          <strong>Spend by Room Category</strong>
          <span id="budgetPctText" style="color:var(--text-muted);font-variant-numeric:tabular-nums;">0% of £1,500 budget</span>
        </div>
        <div class="budget-bar" id="budgetBar"></div>
        <div class="cat-legend" id="catLegend"></div>
      </div>

      <div class="panel">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <strong style="font-size:14px;">Checkout Totals by Store</strong>
          <span style="font-size:11.5px;color:var(--text-muted);">Click a store to filter</span>
        </div>
        <div class="retailer-list" id="retailerList"></div>
      </div>
    </section>

    <!-- Category Pills + Filter Controls -->
    <section class="toolbar">
      <div class="cat-pills" id="catPills"></div>

      <div class="controls-row">
        <div class="controls-left">
          <div class="search-box">
            <span class="search-icon">🔍</span>
            <input type="text" id="searchInput" placeholder="Search items, stores, or room placement notes..." />
          </div>
          <select class="ctrl" id="statusFilter">
            <option value="all">All Statuses</option>
            <option value="inbag">In Bag Only</option>
            <option value="tobuy">Still To Buy</option>
            <option value="purchased">Marked Purchased</option>
            <option value="changed">Price Differs from Planner</option>
          </select>
          <select class="ctrl" id="sortSelect">
            <option value="default">Sort: Room Order</option>
            <option value="line-desc">Line Total: High → Low</option>
            <option value="line-asc">Line Total: Low → High</option>
            <option value="unit-desc">Unit Price: High → Low</option>
            <option value="savings-desc">Biggest Savings vs. Est.</option>
          </select>
        </div>

        <div class="controls-right">
          <div class="segmented" id="viewSwitch">
            <button data-view="grid" class="active">Shop Grid</button>
            <button data-view="moodboard">Moodboard</button>
            <button data-view="ledger">Cost Table</button>
          </div>
        </div>
      </div>
    </section>

    <!-- Main Product Showcase -->
    <section id="showcase"></section>

    <!-- Room Prep Checklist from JSON -->
    <section class="prep-strip">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
        <strong>Room Prep Tasks (from your 2700K Planner)</strong>
        <span style="font-size:12px;color:var(--text-muted);" id="prepProgress">0 / 3 done</span>
      </div>
      <div class="prep-list" id="prepList"></div>
    </section>
  </main>

  <!-- Slide-over Shopping Bag Drawer -->
  <div class="drawer-backdrop" id="drawerBackdrop"></div>
  <aside class="drawer" id="bagDrawer">
    <div class="drawer-head">
      <h2>Your Shopping Bag</h2>
      <button class="icon-btn" id="closeBagBtn">✕ Close</button>
    </div>
    <div class="drawer-body" id="bagBody"></div>
    <div class="drawer-foot">
      <div class="total-line">
        <span>Items Subtotal</span>
        <span id="drawerSubtotal" style="font-variant-numeric:tabular-nums;">£0.00</span>
      </div>
      <div class="total-line">
        <span>Planner Comparison Total</span>
        <span id="drawerPlannerCompare" style="font-variant-numeric:tabular-nums;">£0.00</span>
      </div>
      <div class="total-line grand">
        <span>Grand Total</span>
        <span id="drawerGrand" style="color:var(--amber);font-variant-numeric:tabular-nums;">£0.00</span>
      </div>
      <div style="display:flex;gap:8px;margin-top:4px;">
        <button class="btn-sm" style="flex:1;" id="exportJsonBtn">↓ Export Planner JSON</button>
        <button class="btn-store" style="flex:1;justify-content:center;" onclick="window.print()">🖨 Print Cost Sheet</button>
      </div>
    </div>
  </aside>

  <!-- Quick-View Lightbox Modal -->
  <div class="modal-backdrop" id="modalBackdrop">
    <div class="modal" id="modalContent"></div>
  </div>

  <script>
    const INITIAL_CATALOG = __CATALOG_JSON__;
    const IMAGES_B64 = __IMAGES_B64_JSON__;
    const CAT_COLORS = {
      "cat-1": "#ffb454",
      "cat-2": "#f2cf7e",
      "cat-3": "#e07a5f",
      "cat-4": "#9b89b3",
      "cat-5": "#63c78d",
      "cat-6": "#6fb7d6"
    };

    const STORAGE_KEY = "bedroom_2700k_shop_state_v2";

    function defaultState() {
      const overrides = {};
      INITIAL_CATALOG.items.forEach(it => {
        overrides[it.id] = {
          qty: it.qty,
          inBag: true,
          purchased: it.purchased,
          customPrice: null,
          customUrl: it.url || ""
        };
      });
      const prepDone = {};
      INITIAL_CATALOG.prepTasks.forEach(t => { prepDone[t.id] = !!t.done; });
      return {
        theme: INITIAL_CATALOG.theme || "dark",
        priceMode: "live", // live | planner | est
        view: "grid",      // grid | moodboard | ledger
        category: "all",
        retailer: "all",
        status: "all",
        sort: "default",
        search: "",
        includeEtsyShip: true,
        overrides,
        prepDone
      };
    }

    let state = (() => {
      try {
        const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
        if (saved && saved.overrides) {
          const base = defaultState();
          return {
            ...base,
            ...saved,
            overrides: { ...base.overrides, ...saved.overrides },
            prepDone: { ...base.prepDone, ...(saved.prepDone || {}) }
          };
        }
      } catch (e) {}
      return defaultState();
    })();

    function saveState() {
      try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
    }

    function fmt(n) {
      return "£" + (Number(n) || 0).toLocaleString("en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }

    function getItemCalc(it) {
      const ov = state.overrides[it.id];
      const qty = ov.qty;
      const plannerUnit = it.plannerUnit !== null ? it.plannerUnit : it.estUnit;
      const estLine = it.estUnit * qty;
      const plannerLine = plannerUnit * qty;

      let unit = plannerUnit;
      let line = plannerLine;
      let packs = qty;
      let spares = 0;

      if (ov.customPrice !== null && ov.customPrice !== "" && !isNaN(ov.customPrice)) {
        unit = Number(ov.customPrice);
        line = unit * qty;
      } else if (state.priceMode === "live") {
        if (it.livePackPrice !== null && it.livePackPrice !== undefined) {
          const ps = it.packSize || 1;
          packs = Math.ceil(qty / ps);
          spares = packs * ps - qty;
          line = packs * it.livePackPrice;
          unit = it.liveUnitPrice;
        } else {
          unit = plannerUnit;
          line = plannerUnit * qty;
        }
      } else if (state.priceMode === "planner") {
        unit = plannerUnit;
        line = plannerLine;
      } else {
        unit = it.estUnit;
        line = estLine;
      }

      const diffFromPlanner = line - plannerLine;
      return {
        qty,
        inBag: ov.inBag,
        purchased: ov.purchased,
        url: ov.customUrl || it.url || "",
        unit,
        line,
        estLine,
        plannerLine,
        packs,
        spares,
        savingsVsEst: estLine - line,
        diffFromPlanner
      };
    }

    function placeholderArtworkSvg() {
      return `
        <svg viewBox="0 0 320 220" style="width:88%;height:auto;border-radius:6px;box-shadow:0 8px 20px rgba(0,0,0,0.12);" xmlns="http://www.w3.org/2000/svg">
          <rect x="0" y="0" width="320" height="220" rx="4" fill="#c49a6c"/>
          <rect x="10" y="10" width="300" height="200" fill="#f3eadc"/>
          <path d="M10 120 Q90 85 170 112 T310 102 L310 210 L10 210 Z" fill="#d9a66c" opacity="0.72"/>
          <path d="M10 148 Q115 118 205 142 T310 132 L310 210 L10 210 Z" fill="#c66b49" opacity="0.82"/>
          <path d="M10 176 Q140 162 240 178 T310 170 L310 210 L10 210 Z" fill="#463f3a" opacity="0.88"/>
          <circle cx="242" cy="58" r="22" fill="#e5b869" opacity="0.75"/>
          <text x="160" y="54" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="12" font-weight="700" fill="#5e4b3a">100×70 cm Warm Abstract</text>
          <text x="160" y="72" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="10.5" fill="#826c56">No link saved yet — click card to add URL</text>
        </svg>`;
    }

    function getImgMarkup(it, cls = "") {
      const src = IMAGES_B64[it.id];
      if (src) {
        return `<img src="${src}" alt="${escapeHtml(it.title)}" class="${cls}" loading="lazy" />`;
      }
      return placeholderArtworkSvg();
    }

    function escapeHtml(s) {
      return String(s || "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    }

    function render() {
      document.documentElement.setAttribute("data-theme", state.theme);
      document.getElementById("themeToggle").textContent = state.theme === "dark" ? "☀ Light" : "☾ 2700K Dark";

      // Sync segmented switches
      document.querySelectorAll("#priceModeSwitch button").forEach(b => {
        b.classList.toggle("active", b.dataset.mode === state.priceMode);
      });
      document.querySelectorAll("#viewSwitch button").forEach(b => {
        b.classList.toggle("active", b.dataset.view === state.view);
      });

      const items = INITIAL_CATALOG.items;
      const budget = INITIAL_CATALOG.targetBudget || 1500;

      // Aggregate metrics across IN-BAG items
      let total = 0;
      let estTotal = 0;
      let plannerTotal = 0;
      let toBuyTotal = 0;
      let toBuyCount = 0;
      let inBagCount = 0;
      const catTotals = {};
      const catCounts = {};
      const retTotals = {};
      const retCounts = {};

      Object.keys(INITIAL_CATALOG.categories).forEach(k => { catTotals[k] = 0; catCounts[k] = 0; });

      items.forEach(it => {
        const c = getItemCalc(it);
        catCounts[it.categoryId] = (catCounts[it.categoryId] || 0) + 1;
        retCounts[it.retailer] = (retCounts[it.retailer] || 0) + 1;
        if (c.inBag) {
          inBagCount++;
          total += c.line;
          estTotal += c.estLine;
          plannerTotal += c.plannerLine;
          catTotals[it.categoryId] = (catTotals[it.categoryId] || 0) + c.line;
          retTotals[it.retailer] = (retTotals[it.retailer] || 0) + c.line;
          if (!c.purchased) {
            toBuyTotal += c.line;
            toBuyCount++;
          }
        }
      });

      const grandTotal = total;

      // Update Header & KPIs
      document.getElementById("brandSub").textContent = `Your Curated Bedroom Redesign Storefront · ${items.length} Picks`;
      const modeNames = {
        live: "Live Checkout Total",
        planner: "Your Planner Total",
        est: "Original Est. Total"
      };
      document.getElementById("kpiMainLabel").textContent = modeNames[state.priceMode];
      document.getElementById("kpiTotal").textContent = fmt(grandTotal);
      document.getElementById("kpiTotalSub").textContent =
        state.priceMode === "live"
          ? `Includes exact pack-size math`
          : (state.priceMode === "planner" ? `All ${items.length} planner prices` : `Before price hunting`);

      const remaining = budget - grandTotal;
      const remEl = document.getElementById("kpiRemaining");
      remEl.textContent = (remaining >= 0 ? fmt(remaining) : "-" + fmt(Math.abs(remaining)));
      remEl.className = "kpi-val " + (remaining >= 0 ? "green" : "");
      document.getElementById("kpiBudgetSub").textContent = `${Math.round((grandTotal / budget) * 100)}% of £${budget.toLocaleString()} target`;

      const savings = estTotal - grandTotal;
      document.getElementById("kpiSavings").textContent = (savings >= 0 ? fmt(savings) : "-" + fmt(Math.abs(savings)));
      document.getElementById("kpiEstSub").textContent = `vs. ${fmt(estTotal)} estimate`;

      document.getElementById("kpiToBuy").textContent = fmt(toBuyTotal);
      document.getElementById("kpiToBuySub").textContent = `${toBuyCount} of ${inBagCount} items remaining`;

      document.getElementById("bagTotalPill").textContent = fmt(grandTotal);
      document.getElementById("bagCountPill").textContent = inBagCount;

      // Budget stacked bar
      const pct = Math.min(100, (grandTotal / budget) * 100);
      document.getElementById("budgetPctText").textContent = `${fmt(grandTotal)} / ${fmt(budget)} (${pct.toFixed(1)}%)`;
      const bar = document.getElementById("budgetBar");
      const legend = document.getElementById("catLegend");
      bar.innerHTML = "";
      legend.innerHTML = "";
      Object.entries(INITIAL_CATALOG.categories).forEach(([cid, info]) => {
        const val = catTotals[cid] || 0;
        const w = (val / budget) * 100;
        if (w > 0) {
          bar.innerHTML += `<div class="budget-seg" style="width:${w}%;background:${CAT_COLORS[cid]}" title="${info.name}: ${fmt(val)}"></div>`;
        }
        legend.innerHTML += `
          <span class="legend-item" onclick="setCategory('${cid}')">
            <span class="legend-swatch" style="background:${CAT_COLORS[cid]}"></span>
            <span>${info.short} <strong style="color:var(--text);font-variant-numeric:tabular-nums;">${fmt(val)}</strong></span>
          </span>`;
      });

      // Retailer breakdown panel
      const retailers = Object.keys(retCounts).sort((a, b) => (retTotals[b] || 0) - (retTotals[a] || 0));
      const rList = document.getElementById("retailerList");
      rList.innerHTML = retailers.map(r => `
        <div class="retailer-row ${state.retailer === r ? "active" : ""}" onclick="toggleRetailer('${escapeHtml(r)}')">
          <div><span class="r-name">${escapeHtml(r)}</span><span class="r-cnt">(${retCounts[r]})</span></div>
          <div class="r-price">${fmt(retTotals[r] || 0)}</div>
        </div>
      `).join("");

      // Category pills
      const pillsEl = document.getElementById("catPills");
      let pillsHtml = `<button class="pill ${state.category === "all" ? "active" : ""}" onclick="setCategory('all')">All Picks <span>(${items.length})</span> <span class="pill-sum">${fmt(total)}</span></button>`;
      Object.entries(INITIAL_CATALOG.categories).forEach(([cid, info]) => {
        pillsHtml += `<button class="pill ${state.category === cid ? "active" : ""}" onclick="setCategory('${cid}')">${info.name} <span>(${catCounts[cid] || 0})</span> <span class="pill-sum">${fmt(catTotals[cid] || 0)}</span></button>`;
      });
      if (state.retailer !== "all") {
        pillsHtml += `<button class="pill active" onclick="toggleRetailer('${escapeHtml(state.retailer)}')">Store: ${escapeHtml(state.retailer)} ✕</button>`;
      }
      pillsEl.innerHTML = pillsHtml;

      // Filter & sort items
      const q = state.search.trim().toLowerCase();
      let filtered = items.filter(it => {
        const c = getItemCalc(it);
        if (state.category !== "all" && it.categoryId !== state.category) return false;
        if (state.retailer !== "all" && it.retailer !== state.retailer) return false;
        if (state.status === "inbag" && !c.inBag) return false;
        if (state.status === "tobuy" && c.purchased) return false;
        if (state.status === "purchased" && !c.purchased) return false;
        if (state.status === "changed" && Math.abs(c.diffFromPlanner) < 0.5) return false;
        if (q) {
          const hay = `${it.title} ${it.storeTitle} ${it.retailer} ${it.notes} ${it.stockNote} ${it.categoryName}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      if (state.sort === "line-desc") filtered.sort((a, b) => getItemCalc(b).line - getItemCalc(a).line);
      else if (state.sort === "line-asc") filtered.sort((a, b) => getItemCalc(a).line - getItemCalc(b).line);
      else if (state.sort === "unit-desc") filtered.sort((a, b) => getItemCalc(b).unit - getItemCalc(a).unit);
      else if (state.sort === "savings-desc") filtered.sort((a, b) => getItemCalc(b).savingsVsEst - getItemCalc(a).savingsVsEst);

      // Render Showcase
      const showcase = document.getElementById("showcase");
      if (!filtered.length) {
        showcase.innerHTML = `<div class="panel" style="text-align:center;padding:48px;color:var(--text-muted);">No items match your current filters. <button class="btn-sm" style="margin-left:10px;" onclick="clearFilters()">Clear Filters</button></div>`;
      } else if (state.view === "grid") {
        showcase.innerHTML = `<div class="product-grid">${filtered.map(renderCard).join("")}</div>`;
      } else if (state.view === "moodboard") {
        showcase.innerHTML = `<div class="moodboard-grid">${filtered.map(renderMoodTile).join("")}</div>`;
      } else {
        showcase.innerHTML = renderLedger(filtered);
      }

      // Prep Tasks
      const prepDoneCount = INITIAL_CATALOG.prepTasks.filter(t => state.prepDone[t.id]).length;
      document.getElementById("prepProgress").textContent = `${prepDoneCount} / ${INITIAL_CATALOG.prepTasks.length} done`;
      document.getElementById("prepList").innerHTML = INITIAL_CATALOG.prepTasks.map(t => `
        <label class="prep-item ${state.prepDone[t.id] ? "done" : ""}">
          <input type="checkbox" ${state.prepDone[t.id] ? "checked" : ""} onchange="togglePrep('${t.id}')" />
          <span>${escapeHtml(t.text)}</span>
        </label>
      `).join("");

      // Update bag drawer if open
      renderBagDrawer(total, plannerTotal, grandTotal);
    }

    function renderCard(it) {
      const c = getItemCalc(it);
      const packBadge = (state.priceMode === "live" && it.packSize > 1)
        ? `<span class="delta-pill pack">${c.packs}× pack of ${it.packSize} (${fmt(it.livePackPrice)}/pk${c.spares ? `, +${c.spares} spare` : ""})</span>`
        : "";
      let diffBadge = "";
      if (state.priceMode === "live" && it.liveUnitPrice !== null && Math.abs(c.diffFromPlanner) >= 0.5) {
        const up = c.diffFromPlanner > 0;
        diffBadge = `<span class="delta-pill ${up ? "up" : "down"}">${up ? "+" : "-"}${fmt(Math.abs(c.diffFromPlanner))} vs plan</span>`;
      }
      const hasLink = !!c.url;
      const searchUrl = "https://www.google.co.uk/search?q=" + encodeURIComponent(it.searchQuery || it.title);

      return `
        <article class="card ${c.inBag ? "" : "excluded"}">
          <div class="card-media" onclick="openModal('${it.id}')">
            ${getImgMarkup(it)}
            <span class="badge-tl">${escapeHtml(it.retailer)}</span>
            <div class="badge-tr" onclick="event.stopPropagation()">
              <button class="status-chip ${c.purchased ? "bought" : "tobuy"}" onclick="togglePurchased('${it.id}')" title="Click to toggle Purchased / To Buy">
                ${c.purchased ? "✓ Purchased" : "To Buy"}
              </button>
            </div>
            ${c.qty > 1 ? `<span class="badge-bl">Qty ${c.qty}</span>` : ""}
          </div>

          <div class="card-body">
            <div class="card-cat">
              <span>${escapeHtml(it.categoryShort)}</span>
              <span style="color:var(--text-soft);font-weight:500;">${it.id.toUpperCase()}</span>
            </div>
            <h3 class="card-title">${escapeHtml(it.title)}</h3>
            <div class="card-store-title">${escapeHtml(it.storeTitle)}</div>
            <div class="stock-flag">
              ${packBadge}
              ${diffBadge}
              <span>${escapeHtml(it.stockNote)}</span>
            </div>
            <div class="card-note">${escapeHtml(it.notes)}</div>

            <div class="price-block">
              <div>
                <div class="price-main">
                  ${fmt(c.line)}
                  ${c.estLine > c.line + 0.5 ? `<span class="price-est">${fmt(c.estLine)}</span>` : ""}
                </div>
                <div class="price-unit">
                  ${c.qty > 1 ? `${fmt(c.unit)} / unit × ${c.qty}` : `Unit price`}
                  ${state.priceMode === "live" && it.plannerUnit !== null ? ` · Plan: ${fmt(c.plannerLine)}` : ""}
                </div>
              </div>
              <button class="btn-sm" onclick="openModal('${it.id}')">Details</button>
            </div>
          </div>

          <div class="card-footer">
            <div class="qty-stepper">
              <button onclick="changeQty('${it.id}', -1)" aria-label="Decrease quantity">−</button>
              <span>${c.qty}</span>
              <button onclick="changeQty('${it.id}', 1)" aria-label="Increase quantity">+</button>
            </div>
            <div class="btn-row">
              <button class="btn-sm ${c.inBag ? "in-bag" : ""}" onclick="toggleBag('${it.id}')">
                ${c.inBag ? "In Bag" : "Excluded"}
              </button>
              ${hasLink
                ? `<a class="btn-store" href="${escapeHtml(c.url)}" target="_blank" rel="noopener">Shop →</a>`
                : `<a class="btn-store secondary" href="${searchUrl}" target="_blank" rel="noopener">Find UK →</a>`
              }
            </div>
          </div>
        </article>
      `;
    }

    function renderMoodTile(it) {
      const c = getItemCalc(it);
      return `
        <div class="mb-tile ${c.inBag ? "" : "excluded"}" onclick="openModal('${it.id}')">
          ${getImgMarkup(it)}
          <span class="badge-tl" style="font-size:10px;padding:3px 7px;">${escapeHtml(it.retailer)}</span>
          <div class="mb-overlay">
            <div class="mb-name">${escapeHtml(it.title)}</div>
            <div class="mb-price">${fmt(c.line)}</div>
          </div>
        </div>
      `;
    }

    function renderLedger(list) {
      let sumLine = 0, sumPlan = 0, sumEst = 0;
      const rows = list.map(it => {
        const c = getItemCalc(it);
        if (c.inBag) { sumLine += c.line; sumPlan += c.plannerLine; sumEst += c.estLine; }
        const src = IMAGES_B64[it.id];
        return `
          <tr style="${c.inBag ? "" : "opacity:0.45"}">
            <td>
              ${src ? `<img class="thumb-sm" src="${src}" onclick="openModal('${it.id}')" />` : `<div class="thumb-sm" style="display:grid;place-items:center;font-size:10px;color:#666;" onclick="openModal('${it.id}')">No URL</div>`}
            </td>
            <td>
              <div style="font-weight:700;cursor:pointer;" onclick="openModal('${it.id}')">${escapeHtml(it.title)}</div>
              <div style="font-size:11.5px;color:var(--text-muted);">${escapeHtml(it.retailer)} · ${escapeHtml(it.categoryShort)} · ${escapeHtml(it.stockNote)}</div>
            </td>
            <td class="num">${c.qty}${it.packSize > 1 && state.priceMode === "live" ? `<div style="font-size:10.5px;color:var(--amber);">${c.packs}×${it.packSize}pk</div>` : ""}</td>
            <td class="num">${fmt(c.unit)}</td>
            <td class="num" style="color:var(--text-muted);">${fmt(c.plannerLine)}</td>
            <td class="num" style="font-weight:800;color:var(--amber);">${fmt(c.line)}</td>
            <td>
              ${c.url ? `<a class="btn-sm" href="${escapeHtml(c.url)}" target="_blank" rel="noopener">Open →</a>` : `<span style="font-size:11.5px;color:var(--text-soft);">—</span>`}
            </td>
          </tr>
        `;
      }).join("");

      return `
        <div class="ledger-wrap">
          <table class="ledger">
            <thead>
              <tr>
                <th style="width:68px;">Photo</th>
                <th>Item & Store</th>
                <th class="num">Qty</th>
                <th class="num">Unit</th>
                <th class="num">Planner</th>
                <th class="num">Active Total</th>
                <th>Link</th>
              </tr>
            </thead>
            <tbody>${rows}</tbody>
            <tfoot>
              <tr style="background:var(--bg-elev);font-weight:800;">
                <td colspan="4" style="padding:13px 14px;">Filtered In-Bag Total (${list.filter(i => getItemCalc(i).inBag).length} items)</td>
                <td class="num" style="padding:13px 14px;color:var(--text-muted);">${fmt(sumPlan)}</td>
                <td class="num" style="padding:13px 14px;color:var(--amber);font-size:16px;">${fmt(sumLine)}</td>
                <td></td>
              </tr>
            </tfoot>
          </table>
        </div>
      `;
    }

    function renderBagDrawer(subtotal, plannerTotal, grandTotal) {
      const groups = {};
      INITIAL_CATALOG.items.forEach(it => {
        const c = getItemCalc(it);
        if (!c.inBag) return;
        if (!groups[it.retailer]) groups[it.retailer] = { items: [], total: 0 };
        groups[it.retailer].items.push({ it, c });
        groups[it.retailer].total += c.line;
      });

      const body = document.getElementById("bagBody");
      const sorted = Object.entries(groups).sort((a, b) => b[1].total - a[1].total);
      body.innerHTML = sorted.map(([retailer, g]) => `
        <div class="bag-group">
          <div class="bag-group-head">
            <span>${escapeHtml(retailer)} (${g.items.length})</span>
            <span style="color:var(--amber);font-variant-numeric:tabular-nums;">${fmt(g.total)}</span>
          </div>
          ${g.items.map(({ it, c }) => `
            <div class="bag-item">
              ${IMAGES_B64[it.id] ? `<img src="${IMAGES_B64[it.id]}" />` : `<div style="width:42px;height:42px;border-radius:7px;background:var(--studio-bg);display:grid;place-items:center;font-size:9px;color:#555;">Art</div>`}
              <div class="bag-item-info">
                <div class="bag-item-title">${escapeHtml(it.title)}</div>
                <div class="bag-item-sub">Qty ${c.qty}${it.packSize > 1 && state.priceMode === "live" ? ` (${c.packs}× pack of ${it.packSize})` : ""} · ${c.purchased ? "Purchased ✓" : "To Buy"}</div>
              </div>
              <div style="text-align:right;">
                <div style="font-weight:700;font-variant-numeric:tabular-nums;">${fmt(c.line)}</div>
                ${c.url ? `<a href="${escapeHtml(c.url)}" target="_blank" rel="noopener" style="font-size:11px;color:var(--amber);">Buy →</a>` : ""}
              </div>
            </div>
          `).join("")}
        </div>
      `).join("");

      document.getElementById("drawerSubtotal").textContent = fmt(subtotal);
      document.getElementById("drawerPlannerCompare").textContent = fmt(plannerTotal);
      document.getElementById("drawerGrand").textContent = fmt(grandTotal);
    }

    function openModal(id) {
      const it = INITIAL_CATALOG.items.find(x => x.id === id);
      if (!it) return;
      const ov = state.overrides[id];
      const c = getItemCalc(it);
      const searchUrl = "https://www.google.co.uk/search?q=" + encodeURIComponent(it.searchQuery || it.title);

      document.getElementById("modalContent").innerHTML = `
        <div class="modal-media">${getImgMarkup(it)}</div>
        <div class="modal-info">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:11.5px;font-weight:700;color:var(--amber);text-transform:uppercase;letter-spacing:0.06em;">
              ${escapeHtml(it.retailer)} · ${escapeHtml(it.categoryName)}
            </span>
            <button class="icon-btn" onclick="closeModal()">✕</button>
          </div>
          <h2 style="margin:0;font-size:19px;line-height:1.25;">${escapeHtml(it.title)}</h2>
          <div style="font-size:13px;color:var(--text-muted);">${escapeHtml(it.storeTitle)}</div>

          <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:4px;">
            <div class="kpi" style="padding:10px;">
              <div class="kpi-label">Live Total</div>
              <div style="font-size:17px;font-weight:800;color:var(--amber);">${it.livePackPrice !== null ? fmt(Math.ceil(c.qty / (it.packSize || 1)) * it.livePackPrice) : "—"}</div>
            </div>
            <div class="kpi" style="padding:10px;">
              <div class="kpi-label">Planner</div>
              <div style="font-size:17px;font-weight:800;">${fmt(c.plannerLine)}</div>
            </div>
            <div class="kpi" style="padding:10px;">
              <div class="kpi-label">Orig. Est.</div>
              <div style="font-size:17px;font-weight:800;color:var(--text-muted);">${fmt(c.estLine)}</div>
            </div>
          </div>

          <div class="card-note" style="font-size:12.5px;"><strong>Room Placement & Specs:</strong> ${escapeHtml(it.notes)}</div>
          <div style="font-size:12.5px;color:var(--text-muted);"><strong>Store Check:</strong> ${escapeHtml(it.stockNote)}</div>

          <div style="display:flex;flex-direction:column;gap:8px;padding-top:8px;border-top:1px solid var(--border);">
            <label style="font-size:12px;color:var(--text-muted);">Override Unit Price (£) — leave blank to use store/planner price</label>
            <div class="field-row">
              <input id="mPriceInput" type="number" step="0.01" placeholder="${c.unit.toFixed(2)}" value="${ov.customPrice !== null ? ov.customPrice : ""}" />
              <button class="btn-sm" onclick="saveModalEdits('${id}')">Save</button>
            </div>
            <label style="font-size:12px;color:var(--text-muted);">Product Link URL</label>
            <div class="field-row">
              <input id="mUrlInput" type="url" placeholder="https://..." value="${escapeHtml(ov.customUrl || "")}" />
              <button class="btn-sm" onclick="saveModalEdits('${id}')">Update</button>
            </div>
          </div>

          <div style="display:flex;gap:8px;margin-top:auto;padding-top:10px;flex-wrap:wrap;">
            ${c.url
              ? `<a class="btn-store" style="flex:1;justify-content:center;padding:10px 14px;" href="${escapeHtml(c.url)}" target="_blank" rel="noopener">Open on ${escapeHtml(it.retailer)} →</a>`
              : `<a class="btn-store secondary" style="flex:1;justify-content:center;padding:10px 14px;" href="${searchUrl}" target="_blank" rel="noopener">Search UK Stores →</a>`
            }
            <button class="btn-sm" onclick="togglePurchased('${id}');openModal('${id}')">${c.purchased ? "✓ Purchased" : "Mark Purchased"}</button>
          </div>
        </div>
      `;
      document.getElementById("modalBackdrop").classList.add("open");
    }

    function closeModal() {
      document.getElementById("modalBackdrop").classList.remove("open");
    }

    function saveModalEdits(id) {
      const pVal = document.getElementById("mPriceInput").value.trim();
      const uVal = document.getElementById("mUrlInput").value.trim();
      state.overrides[id].customPrice = pVal === "" ? null : Number(pVal);
      state.overrides[id].customUrl = uVal;
      saveState();
      render();
      openModal(id);
    }

    // Actions
    function setCategory(cid) { state.category = cid; saveState(); render(); }
    function toggleRetailer(r) { state.retailer = (state.retailer === r ? "all" : r); saveState(); render(); }
    function clearFilters() {
      state.category = "all"; state.retailer = "all"; state.status = "all"; state.search = "";
      document.getElementById("searchInput").value = "";
      document.getElementById("statusFilter").value = "all";
      render();
    }
    function changeQty(id, delta) {
      state.overrides[id].qty = Math.max(1, state.overrides[id].qty + delta);
      saveState(); render();
    }
    function toggleBag(id) {
      state.overrides[id].inBag = !state.overrides[id].inBag;
      saveState(); render();
    }
    function togglePurchased(id) {
      state.overrides[id].purchased = !state.overrides[id].purchased;
      saveState(); render();
    }
    function togglePrep(id) {
      state.prepDone[id] = !state.prepDone[id];
      saveState(); render();
    }

    // Wire topbar & controls
    document.getElementById("priceModeSwitch").addEventListener("click", e => {
      if (e.target.dataset.mode) { state.priceMode = e.target.dataset.mode; saveState(); render(); }
    });
    document.getElementById("viewSwitch").addEventListener("click", e => {
      if (e.target.dataset.view) { state.view = e.target.dataset.view; saveState(); render(); }
    });
    document.getElementById("themeToggle").addEventListener("click", () => {
      state.theme = state.theme === "dark" ? "light" : "dark";
      saveState(); render();
    });
    document.getElementById("resetBtn").addEventListener("click", () => {
      state = defaultState();
      saveState();
      document.getElementById("searchInput").value = "";
      document.getElementById("statusFilter").value = "all";
      document.getElementById("sortSelect").value = "default";
      render();
    });
    document.getElementById("searchInput").addEventListener("input", e => { state.search = e.target.value; render(); });
    document.getElementById("statusFilter").addEventListener("change", e => { state.status = e.target.value; render(); });
    document.getElementById("sortSelect").addEventListener("change", e => { state.sort = e.target.value; render(); });

    function setDrawer(open) {
      document.getElementById("bagDrawer").classList.toggle("open", open);
      document.getElementById("drawerBackdrop").classList.toggle("open", open);
    }
    document.getElementById("openBagBtn").addEventListener("click", () => setDrawer(true));
    document.getElementById("closeBagBtn").addEventListener("click", () => setDrawer(false));
    document.getElementById("drawerBackdrop").addEventListener("click", () => setDrawer(false));
    document.getElementById("modalBackdrop").addEventListener("click", e => { if (e.target.id === "modalBackdrop") closeModal(); });
    document.addEventListener("keydown", e => { if (e.key === "Escape") { closeModal(); setDrawer(false); } });

    document.getElementById("exportJsonBtn").addEventListener("click", () => {
      const exported = {
        theme: state.theme,
        targetBudget: INITIAL_CATALOG.targetBudget,
        deliveryExtra: 0,
        prepTasks: INITIAL_CATALOG.prepTasks.map(t => ({ ...t, done: !!state.prepDone[t.id] })),
        items: INITIAL_CATALOG.items.map(it => {
          const ov = state.overrides[it.id];
          const c = getItemCalc(it);
          return {
            id: it.id,
            categoryId: it.categoryId,
            title: it.title,
            qty: ov.qty,
            estUnit: it.estUnit,
            actualPrice: ov.customPrice !== null ? ov.customPrice : (state.priceMode === "live" ? it.liveUnitPrice : it.plannerUnit),
            notes: it.notes,
            url: ov.customUrl || it.url,
            searchQuery: it.searchQuery,
            purchased: ov.purchased
          };
        })
      };
      const blob = new Blob([JSON.stringify(exported, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "bedroom-redesign-2700k-updated.json";
      a.click();
    });

    // Hydrate controls on boot
    document.getElementById("searchInput").value = state.search || "";
    document.getElementById("statusFilter").value = state.status || "all";
    document.getElementById("sortSelect").value = state.sort || "default";
    render();
  </script>
</body>
</html>
"""


def main():
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    b64_map, jpg_paths = prepare_images(catalog)
    build_moodboard(catalog, jpg_paths)

    html_out = HTML_TEMPLATE.replace(
        "__CATALOG_JSON__",
        json.dumps(catalog, ensure_ascii=False),
    ).replace(
        "__IMAGES_B64_JSON__",
        json.dumps(b64_map, ensure_ascii=False),
    )
    OUT_HTML.write_text(html_out, encoding="utf-8")
    print(f"Storefront built: {OUT_HTML} ({OUT_HTML.stat().st_size / 1024:.1f} KB, {len(b64_map)} embedded photos)")

    # Print exact verified totals
    est_tot = 0.0
    plan_tot = 0.0
    plan_actual_only = 0.0
    live_checkout = 0.0
    cat_totals = {}
    ret_totals = {}

    for it in catalog["items"]:
        q = it["qty"]
        est = it["estUnit"] * q
        pu = it["plannerUnit"] if it["plannerUnit"] is not None else it["estUnit"]
        plan = pu * q
        if it["plannerUnit"] is not None:
            plan_actual_only += plan
        ps = it["packSize"]
        packs = math.ceil(q / ps)
        pp = it["livePackPrice"] if it["livePackPrice"] is not None else pu
        chk = packs * pp

        est_tot += est
        plan_tot += plan
        live_checkout += chk
        cat_totals[it["categoryName"]] = cat_totals.get(it["categoryName"], 0.0) + chk
        ret_totals[it["retailer"]] = ret_totals.get(it["retailer"], 0.0) + chk

    print("\n=== SUMMARY TOTALS ===")
    print(f"Target Budget:              £{catalog['targetBudget']:,.2f}")
    print(f"Original Estimates Total:   £{est_tot:,.2f}")
    print(f"Planner Total ({len(catalog['items'])} items):  £{plan_tot:,.2f}")
    print(f"Live Store Checkout Total:  £{live_checkout:,.2f}")
    print(f"Remaining vs £1,500 Budget: £{catalog['targetBudget'] - live_checkout:,.2f}")
    print(f"Saved vs Original Estimate: £{est_tot - live_checkout:,.2f}")
    print("\nBy Category (Live Checkout):")
    for k, v in cat_totals.items():
        print(f"  - {k:28} £{v:7.2f}")
    print("\nBy Retailer (Live Checkout):")
    for k, v in sorted(ret_totals.items(), key=lambda x: -x[1]):
        print(f"  - {k:20} £{v:7.2f}")


if __name__ == "__main__":
    main()
