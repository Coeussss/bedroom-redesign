import base64
import io
import json
import os
import re
import ssl
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PLANNER_PATH = BASE_DIR / "data" / "planner.json"
SCRAPED_PATH = BASE_DIR / "data" / "scraped.json"
CATALOG_PATH = BASE_DIR / "data" / "catalog.json"
IMAGES_DIR = BASE_DIR / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "image/avif,image/webp,image/apng,image/jpeg,image/*,*/*;q=0.8",
    "Accept-Language": "en-GB,en;q=0.9",
}
CTX = ssl.create_default_context()

CATEGORIES = {
    "cat-1": {"name": "Furniture & Shelving", "short": "Furniture", "icon": "shelf"},
    "cat-2": {"name": "2700K Warm Lighting", "short": "Lighting", "icon": "lamp"},
    "cat-3": {"name": "Rug & Soft Textiles", "short": "Textiles", "icon": "rug"},
    "cat-4": {"name": "Wall Art & Hardware", "short": "Wall Art", "icon": "frame"},
    "cat-5": {"name": "Faux Plants & Planters", "short": "Plants", "icon": "plant"},
    "cat-6": {"name": "Ceramic Decor & Accents", "short": "Decor", "icon": "vase"},
}

# Verified live data collected from the browser subagents + direct HTTP fetch
LIVE_UPDATES = {
    "item-1": {
        "retailer": "Dunelm",
        "storeTitle": "Vida Designs Arlington Radiator Cover (White, Medium)",
        "liveUnitPrice": 40.00,
        "livePackPrice": 40.00,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at Dunelm",
        "imageUrl": "https://images.dunelm.com/30949006.jpg?$v8srpgrid$&img404=noimagedefault",
        "hiResUrl": "https://images.dunelm.com/30949006.jpg?wid=900&hei=900",
    },
    "item-2": {
        "retailer": "Dunelm",
        "storeTitle": "Floating Shelf (Oak Brown, L 80cm)",
        "liveUnitPrice": 16.00,
        "livePackPrice": 16.00,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at Dunelm",
        "imageUrl": "https://images.dunelm.com/30733544.jpg?$v8srpgrid$&img404=noimagedefault",
        "hiResUrl": "https://images.dunelm.com/30733544.jpg?wid=900&hei=900",
    },
    "item-3": {
        "retailer": "Amazon UK",
        "storeTitle": "HARPER LIVING Rechargeable Picture Light — Antique Brass, Dimmable & 3 Colour Temps",
        "liveUnitPrice": 38.99,
        "livePackPrice": 38.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock · Antique Brass",
        "imageUrl": "https://m.media-amazon.com/images/I/61sA3K-KJJL._AC_SL1500_.jpg",
    },
    "item-4": {
        "retailer": "IKEA UK",
        "storeTitle": "SOLKLINT Table Lamp — Brass / Grey Clear Glass (28 cm)",
        "liveUnitPrice": 15.00,
        "livePackPrice": 15.00,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at IKEA UK",
        "imageUrl": "https://www.ikea.com/gb/en/images/products/solklint-table-lamp-brass-grey-clear-glass__0842257_pe781832_s5.jpg?f=xl",
    },
    "item-5": {
        "retailer": "Amazon UK",
        "storeTitle": "Gritin Rechargeable Under-Cabinet LED Lights (2-Pack, 26cm Black, 3 Colour Temps)",
        "liveUnitPrice": 11.50,
        "livePackPrice": 22.99,
        "packSize": 2,
        "priceSource": "live",
        "stockNote": "In stock · Sold as 2-Pack (£22.99 / pack = £11.50 ea)",
        "imageUrl": "https://m.media-amazon.com/images/I/61EzWupIOKL._AC_SL1500_.jpg",
    },
    "item-6": {
        "retailer": "Amazon UK",
        "storeTitle": "TTWAY 2700K Warm White COB LED Strip Lights 3m + Power Supply & Remote",
        "liveUnitPrice": 20.99,
        "livePackPrice": 20.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock · 3m / 2700K, 480 LEDs/m, CRI90+",
        "imageUrl": "https://m.media-amazon.com/images/I/81MnhFyInnL._AC_SL1500_.jpg",
    },
    "item-7": {
        "retailer": "Amazon UK",
        "storeTitle": "Happy Homewares Matt Black GU10 Floor / Table Uplighter with Tilt",
        "liveUnitPrice": 30.90,
        "livePackPrice": 30.90,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at Amazon UK",
        "imageUrl": "https://m.media-amazon.com/images/I/51iin5D0cdL._AC_SL1000_.jpg",
    },
    "item-8": {
        "retailer": "Screwfix",
        "storeTitle": "Philips B22 A60 LED Light Bulb 1521lm 13W Warm White 2700K",
        "liveUnitPrice": 5.88,
        "livePackPrice": 5.88,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "Category link · Top match £5.88 (was £7.98; 7W 806lm also £3.28)",
        "imageUrl": "https://media.screwfix.com/is/image/ae235/768CJ_P?wid=700&hei=700&fmt=jpeg",
        "fallbackUrl": "https://media.screwfix.com/is/image/ae235/768CJ_P?$autoprodblock$=&wid=136&hei=136&dpr=on",
    },
    "item-9": {
        "retailer": "Rugs Direct",
        "storeTitle": "Nora / Tatum Global High Pile Ivory Fringe Rug (80×220cm variant linked)",
        "liveUnitPrice": 88.99,
        "livePackPrice": 88.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "Live £88.99 (planner had £71.17 — likely w/ 20% promo code; check size variant)",
        "imageUrl": "https://cdn.shopify.com/s/files/1/0586/0999/1778/files/noa2305-roomscene_201.webp?v=1742034454",
    },
    "item-10": {
        "retailer": "Dunelm",
        "storeTitle": "Cartmel Linen Square Cushion (SKU 30697838)",
        "liveUnitPrice": 20.00,
        "livePackPrice": 20.00,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at Dunelm · Live £20.00 (planner had £26.00)",
        "imageUrl": "https://images.dunelm.com/30697838.jpg?$v8srpgrid$&img404=noimagedefault",
        "hiResUrl": "https://images.dunelm.com/30697838.jpg?wid=900&hei=900",
    },
    "item-11": {
        "retailer": "Dunelm",
        "storeTitle": "Chenille Spot Rectangular Cushion (SKU 30663312)",
        "liveUnitPrice": 8.00,
        "livePackPrice": 8.00,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at Dunelm",
        "imageUrl": "https://images.dunelm.com/30663312.jpg?$v8srpgrid$&img404=noimagedefault",
        "hiResUrl": "https://images.dunelm.com/30663312.jpg?wid=900&hei=900",
    },
    "item-12": {
        "retailer": "Dunelm",
        "storeTitle": "Chunky Waffle Throw (SKU 30998572)",
        "liveUnitPrice": 30.00,
        "livePackPrice": 30.00,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at Dunelm",
        "imageUrl": "https://images.dunelm.com/30998572.jpg?$v8srpgrid$&img404=noimagedefault",
        "hiResUrl": "https://images.dunelm.com/30998572.jpg?wid=900&hei=900",
    },
    "item-13": {
        "retailer": "No Link Saved",
        "storeTitle": "Oversized Warm Abstract Landscape (100×70 cm) + Oak Frame",
        "liveUnitPrice": None,
        "livePackPrice": None,
        "packSize": 1,
        "priceSource": "planner",
        "stockNote": "No product link saved in JSON yet · Planner price £30.00 (est. £95)",
        "imageUrl": None,
    },
    "item-14": {
        "retailer": "Poster Store",
        "storeTitle": "Monochrome Architecture Poster (PS54568)",
        "liveUnitPrice": 9.60,
        "livePackPrice": 9.60,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "30×40 cm print £9.60 (45% off; 21×30 £6.57; frame extra — planner £20 incl. frame)",
        "imageUrl": "https://media.posterstore.com/site_images/69d622191cde69d8000a230a_806672303_PS54568-8.jpg?auto=compress%2Cformat&fit=max&w=1080",
    },
    "item-15": {
        "retailer": "Desenio",
        "storeTitle": "Painted Arches No1 Print (SKU 14459)",
        "liveUnitPrice": 12.90,
        "livePackPrice": 12.90,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "40×50 cm £12.90 / 50×70 cm £19.50 (45% off; 30×40 £10.42; frame extra)",
        "imageUrl": "https://media.desenio.com/site_images/685b228d6e3c869838332393_1106230080_14459-0.jpg?auto=compress%2Cformat&fit=max&w=1080",
    },
    "item-16": {
        "retailer": "Poster Store",
        "storeTitle": "Beige Minimalist Botanical Poster (PS65010)",
        "liveUnitPrice": 9.60,
        "livePackPrice": 9.60,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "30×40 cm £9.60 / 50×70 cm £15.37 (45% off; frame extra)",
        "imageUrl": "https://media.posterstore.com/site_images/6a96fac45a6b52e4cbb2934c_394688292_PS65010-8.jpg?auto=compress%2Cformat&fit=max&w=1080",
    },
    "item-17": {
        "retailer": "Screwfix",
        "storeTitle": "Command Picture Hanging Strips Medium/Large 12-Pack",
        "liveUnitPrice": 11.99,
        "livePackPrice": 11.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "Category link · Top seller £11.99 (14-pack Large £13.99; planner £16 w/ anchors)",
        "imageUrl": "https://media.screwfix.com/is/image/ae235/810AX_P?wid=700&hei=700&fmt=jpeg",
        "fallbackUrl": "https://media.screwfix.com/is/image/ae235/810AX_P?$autoprodblock$=&wid=136&hei=136&dpr=on",
    },
    "item-18": {
        "retailer": "Tesco",
        "storeTitle": "Leaf Design UK Artificial Monstera Cheese Plant (80 cm)",
        "liveUnitPrice": 35.99,
        "livePackPrice": 35.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "£35.99 (£34.19 Clubcard) · Free standard delivery",
        "imageUrl": "https://digitalcontent.api.tesco.com/v2/media/marketplace/f74b547e-080f-4095-95fb-b78116811871/_Oq_VQcww_DR00f4XxtkGBEUM_207150264.jpeg",
    },
    "item-19": {
        "retailer": "Amazon UK",
        "storeTitle": "Leaf Artificial Sansevieria Tropical Snake Plant (70 cm)",
        "liveUnitPrice": 27.99,
        "livePackPrice": 27.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock · 70cm Zeylanica Sansevieria (pot/stand separate)",
        "imageUrl": "https://m.media-amazon.com/images/I/71sc4sI2caL._AC_SL1500_.jpg",
    },
    "item-20": {
        "retailer": "Amazon UK",
        "storeTitle": "alyptus Fake Pothos Hanging Plants — 33\" Set of 2 w/ Pots",
        "liveUnitPrice": 14.50,
        "livePackPrice": 28.99,
        "packSize": 2,
        "priceSource": "live",
        "stockNote": "In stock · Sold as Set of 2 (£28.99 / set = £14.50 ea; qty 3 needs 2 sets = £57.98)",
        "imageUrl": "https://m.media-amazon.com/images/I/71CHYJcRqUL._AC_SL1500_.jpg",
    },
    "item-21": {
        "retailer": "Amazon UK",
        "storeTitle": "Fake English Ivy Plants in Pots — Set of 2",
        "liveUnitPrice": 16.50,
        "livePackPrice": 32.99,
        "packSize": 2,
        "priceSource": "live",
        "stockNote": "Only 15 left · Sold as Set of 2 (£32.99 / set = £16.50 ea)",
        "imageUrl": "https://m.media-amazon.com/images/I/71OFdxGlWmL._AC_SL1500_.jpg",
    },
    "item-22": {
        "retailer": "Amazon UK",
        "storeTitle": "Oairse Artificial Snake Plant in White Pot (33 cm)",
        "liveUnitPrice": 18.99,
        "livePackPrice": 18.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock · 33cm in white pot",
        "imageUrl": "https://m.media-amazon.com/images/I/713H1WMb0uL._AC_SL1500_.jpg",
    },
    "item-23": {
        "retailer": "Amazon UK",
        "storeTitle": "IKEA FEJKA Artificial Potted Hanging Plant (9 cm)",
        "liveUnitPrice": 9.15,
        "livePackPrice": 9.15,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock at Amazon UK (£5 direct at IKEA)",
        "imageUrl": "https://m.media-amazon.com/images/I/71mivIe9bML._AC_SL1400_.jpg",
    },
    "item-24": {
        "retailer": "Amazon UK",
        "storeTitle": "Artificial Mini Succulent Plants in White Ceramic Pots (Set of 4)",
        "liveUnitPrice": 7.89,
        "livePackPrice": 7.89,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "In stock · Set of 4 ceramic potted succulents (£1.97 each)",
        "imageUrl": "https://m.media-amazon.com/images/I/61wxSoS9B4L._AC_SL1000_.jpg",
    },
    "item-25": {
        "retailer": "Dunelm",
        "storeTitle": "Ceramic Ribbed Vase with Beaded Edge (Dunelm Vases Range)",
        "liveUnitPrice": 12.00,
        "livePackPrice": 12.00,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "Category link · £12–£20 (ribbed ceramic vase; also £22 Amalfi stoneware)",
        "imageUrl": "https://images.dunelm.com/31003821.jpg?$v8srpgrid$&img404=noimagedefault",
        "hiResUrl": "https://images.dunelm.com/31003821.jpg?wid=900&hei=900",
    },
    "item-26": {
        "retailer": "Etsy UK",
        "storeTitle": "Handmade Oval Jesmonite Decorative Tray (ROXeStudio)",
        "liveUnitPrice": 16.99,
        "livePackPrice": 16.99,
        "packSize": 1,
        "priceSource": "live",
        "stockNote": "Only 5 left · £16.99 (was £19.99) + £3.95 UK postage (£20.94 delivered)",
        "imageUrl": "https://i.etsystatic.com/65374725/r/il/8cf687/8681677450/il_1080xN.8681677450_aqcx.jpg",
    },
}


def fetch_bytes(url: str):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=22, context=CTX) as resp:
        ctype = resp.headers.get("Content-Type", "").lower()
        raw = resp.read()
        if len(raw) < 1500:
            raise ValueError(f"too small: {len(raw)}")
        return raw, ctype


def detect_ext(raw: bytes, ctype: str) -> str:
    if raw[:4] == b"\x89PNG" or "png" in ctype:
        return ".png"
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP" or "webp" in ctype:
        return ".webp"
    if raw[4:8] == b"ftyp" or "avif" in ctype:
        return ".avif"
    return ".jpg"


def download_one(item_id: str, meta: dict):
    urls = []
    if meta.get("hiResUrl"):
        urls.append(meta["hiResUrl"])
    if meta.get("imageUrl"):
        urls.append(meta["imageUrl"])
    if meta.get("fallbackUrl"):
        urls.append(meta["fallbackUrl"])

    if not urls:
        return item_id, None, "no_url"

    last_err = None
    for u in urls:
        try:
            raw, ctype = fetch_bytes(u)
            ext = detect_ext(raw, ctype)
            # Clean up any old image extensions for this item
            for old in IMAGES_DIR.glob(f"{item_id}.*"):
                old.unlink(missing_ok=True)
            out_path = IMAGES_DIR / f"{item_id}{ext}"
            out_path.write_bytes(raw)
            return item_id, f"images/{out_path.name}", f"ok ({len(raw)//1024}KB {ext})"
        except Exception as e:
            last_err = f"{u[:50]} -> {e}"
    return item_id, None, f"failed: {last_err}"


def main():
    planner = json.loads(PLANNER_PATH.read_text(encoding="utf-8"))
    items = planner["items"]

    # Download all images in parallel
    img_results = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(download_one, it["id"], LIVE_UPDATES[it["id"]]): it["id"] for it in items}
        for f in as_completed(futs):
            iid, local, st = f.result()
            img_results[iid] = (local, st)

    # Also check Dunelm SKU 30697838 price just in case via live product page? Already have 20.00 / 26.00 noted.
    catalog_items = []
    for it in items:
        iid = it["id"]
        upd = LIVE_UPDATES[iid]
        local, st = img_results[iid]
        cat_info = CATEGORIES.get(it["categoryId"], {"name": it["categoryId"], "short": it["categoryId"]})
        catalog_items.append({
            "id": iid,
            "categoryId": it["categoryId"],
            "categoryName": cat_info["name"],
            "categoryShort": cat_info["short"],
            "title": it["title"],
            "storeTitle": upd["storeTitle"],
            "retailer": upd["retailer"],
            "qty": it["qty"],
            "estUnit": it["estUnit"],
            "plannerUnit": it["actualPrice"],
            "liveUnitPrice": upd["liveUnitPrice"],
            "livePackPrice": upd["livePackPrice"],
            "packSize": upd["packSize"],
            "priceSource": upd["priceSource"],
            "stockNote": upd["stockNote"],
            "notes": it["notes"],
            "url": it["url"],
            "searchQuery": it["searchQuery"],
            "purchased": it["purchased"],
            "imageUrl": upd["imageUrl"],
            "localImage": local,
            "downloadStatus": st,
        })

    catalog = {
        "theme": planner.get("theme", "dark"),
        "targetBudget": planner.get("targetBudget", 1500),
        "deliveryExtra": planner.get("deliveryExtra", 0),
        "prepTasks": planner.get("prepTasks", []),
        "categories": CATEGORIES,
        "items": catalog_items,
    }
    CATALOG_PATH.write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"{'ID':8} {'RETAILER':12} {'QTY':3} {'PLAN£':7} {'LIVE£':7} {'IMAGE'}")
    print("-" * 80)
    ok_count = 0
    for c in catalog_items:
        p_plan = c["plannerUnit"] if c["plannerUnit"] is not None else c["estUnit"]
        p_live = f"{c['liveUnitPrice']:.2f}" if c["liveUnitPrice"] is not None else "-"
        if c["localImage"]:
            ok_count += 1
        print(f"{c['id']:8} {c['retailer'][:12]:12} {c['qty']:3} {p_plan:7.2f} {p_live:>7} {c['localImage'] or c['downloadStatus']}")
    print(f"\nDownloaded {ok_count}/{len(catalog_items)} product images.")


if __name__ == "__main__":
    main()
