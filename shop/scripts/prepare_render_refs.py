import json
import math
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

SHOP_DIR = Path(r"C:\Users\robbi\.gemini\antigravity\scratch\bedroom-redesign-shop")
RENDER_DIR = Path(r"C:\Users\robbi\.gemini\antigravity\scratch\bedroom_renders")
OUT_DIR = RENDER_DIR / "selected_products"
INDIV_DIR = OUT_DIR / "individual"
ARTIFACT_DIR = Path(r"C:\Users\robbi\.gemini\antigravity\brain\dcf2fa64-2fec-434c-bd10-97235cbcf42c")

INDIV_DIR.mkdir(parents=True, exist_ok=True)

PRODUCTS = [
    {
        "id": "item-1",
        "file": "01_radiator_cover_dunelm_arlington.jpg",
        "label": "RADIATOR COVER",
        "sub": "Vida Designs Arlington · White slats + oak top",
        "zone": "Under TV & soundbar (West wall)",
        "visible": True,
        "views": [3],
    },
    {
        "id": "item-2",
        "file": "02_floating_oak_shelf_dunelm_80cm.jpg",
        "label": "FLOATING OAK SHELVES (×4)",
        "sub": "Dunelm 80cm Oak Brown · Concealed mounts",
        "zone": "1× bedside, 1× East bay, 2× desk",
        "visible": True,
        "views": [1, 2, 4, 5],
    },
    {
        "id": "item-3",
        "file": "03_picture_light_brass_harper_living.jpg",
        "label": "BRASS WALL LIGHT (2700K)",
        "sub": "HARPER LIVING Antique Brass · Curved arm",
        "zone": "Above bed headboard (no art print)",
        "visible": True,
        "views": [1, 2, 4],
    },
    {
        "id": "item-4",
        "file": "04_table_lamp_ikea_solklint.jpg",
        "label": "BEDSIDE LAMP (IKEA SOLKLINT)",
        "sub": "Fluted smoked glass + brushed brass base",
        "zone": "On oak bedside nightstand (near side)",
        "visible": True,
        "views": [1, 2, 4],
    },
    {
        "id": "item-5",
        "file": "05_under_shelf_leds_gritin_2700k.jpg",
        "label": "UNDER-SHELF LED BARS (×4)",
        "sub": "Gritin 26cm slim black · Warm 2700K glow",
        "zone": "Underside of all 4 oak wall shelves",
        "visible": True,
        "views": [1, 2, 4, 5],
    },
    {
        "id": "item-6",
        "file": "06_desk_cob_led_strip_ttway_2700k.jpg",
        "label": "DESK REAR LED STRIP (2700K)",
        "sub": "TTWAY 3m dotless COB warm-white strip",
        "zone": "Behind oak PC desk rear edge",
        "visible": True,
        "views": [2, 5],
    },
    {
        "id": "item-7",
        "file": "07_floor_uplight_black_gu10.jpg",
        "label": "FLOOR CANISTER UPLIGHT",
        "sub": "Matte black GU10 cylinder · 2700K spot",
        "zone": "Hidden on floor behind corner Monstera",
        "visible": True,
        "views": [1, 3],
    },
    {
        "id": "item-8",
        "file": "08_led_bulbs_philips_b22_2700k.jpg",
        "label": "2700K WARM LED BULBS (×4)",
        "sub": "Philips B22 2700K · Functional (hidden)",
        "zone": "Inside ceiling drum pendants & lamps",
        "visible": False,
        "views": [1, 2, 3, 4, 5],
    },
    {
        "id": "item-9",
        "file": "09_ivory_geometric_fringe_rug_tatum.jpg",
        "label": "IVORY GEOMETRIC FRINGE RUG",
        "sub": "High-pile ivory shag + knotted fringe",
        "zone": "Under lower 2/3 of bed on taupe carpet",
        "visible": True,
        "views": [1, 2, 3, 4],
    },
    {
        "id": "item-10",
        "file": "10_cream_linen_cushions_dunelm_cartmel.jpg",
        "label": "LINEN EURO CUSHIONS (×2)",
        "sub": "Dunelm Cartmel · Natural oatmeal linen",
        "zone": "Upright against dark walnut headboard",
        "visible": True,
        "views": [1, 2, 4],
    },
    {
        "id": "item-11",
        "file": "11_terracotta_lumbar_cushion_dunelm.jpg",
        "label": "TERRACOTTA LUMBAR PILLOW",
        "sub": "Dunelm Chenille Spot · Deep rust lumbar",
        "zone": "Centered in front of linen cushions",
        "visible": True,
        "views": [1, 2, 4],
    },
    {
        "id": "item-12",
        "file": "12_chunky_waffle_throw_dunelm.jpg",
        "label": "CHUNKY WAFFLE FRINGE THROW",
        "sub": "Dunelm Oatmeal waffle knit w/ fringe",
        "zone": "Folded cleanly across foot of bed",
        "visible": True,
        "views": [1, 2, 3, 4],
    },
    {
        "id": "item-17",
        "file": "13_command_mounting_strips_screwfix.jpg",
        "label": "WALL MOUNTING HARDWARE",
        "sub": "Command strips & anchors · Hidden",
        "zone": "Concealed wall mounting hardware",
        "visible": False,
        "views": [],
    },
    {
        "id": "item-18",
        "file": "14_monstera_80cm_tesco_leaf.jpg",
        "label": "LARGE MONSTERA (80 CM)",
        "sub": "Leaf Design Monstera · Woven basket",
        "zone": "North-West window corner, uplit",
        "visible": True,
        "views": [1, 3],
    },
    {
        "id": "item-19",
        "file": "15_tall_snake_plant_70cm_leaf.jpg",
        "label": "TALL SNAKE PLANT (70 CM)",
        "sub": "Leaf Zeylanica · Matte black pot",
        "zone": "Between leaning mirror & East pillar",
        "visible": True,
        "views": [1, 2, 4, 5],
    },
    {
        "id": "item-20",
        "file": "16_trailing_pothos_alyptus_x3.jpg",
        "label": "TRAILING GOLDEN POTHOS (×3)",
        "sub": "alyptus 33\" cascading vines w/ pots",
        "zone": "Bedside shelf, upper desk & West chest",
        "visible": True,
        "views": [1, 2, 4, 5],
    },
    {
        "id": "item-21",
        "file": "17_trailing_english_ivy_x2.jpg",
        "label": "TRAILING ENGLISH IVY (×2)",
        "sub": "Potted cascading dark-green ivy vines",
        "zone": "Window end of radiator cover oak top",
        "visible": True,
        "views": [3],
    },
    {
        "id": "item-22",
        "file": "18_compact_snake_plant_33cm_white_pot.jpg",
        "label": "COMPACT SNAKE PLANT (33 CM)",
        "sub": "Oairse yellow-edged · White ceramic pot",
        "zone": "Lower staggered oak desk shelf",
        "visible": True,
        "views": [2, 5],
    },
    {
        "id": "item-23",
        "file": "19_small_hanging_vine_ikea_fejka.jpg",
        "label": "SMALL HANGING VINE (9 CM)",
        "sub": "IKEA FEJKA trailing vine · Black pot",
        "zone": "Tucked in walnut headboard cubby",
        "visible": True,
        "views": [1, 2, 4],
    },
    {
        "id": "item-24",
        "file": "20_mini_succulents_4pk_white_pots.jpg",
        "label": "MINI SUCCULENTS (SET OF 4)",
        "sub": "4 faux succulents · Square white pots",
        "zone": "East bay shelf & right corner of desk",
        "visible": True,
        "views": [2, 5],
    },
]

SHEETS = {
    "sheet_A_bed_lighting_textiles.png": {
        "title": "SELECTED PRODUCT REFERENCE — BED, LIGHTING, TEXTILES & EAST WALL (VIEWS 1, 2, 4)",
        "subtitle": "Match exact finishes, shapes & colors · NO wall art prints · NO ceramic vases · NO jesmonite tray",
        "cols": 5,
        "ids": ["item-4", "item-3", "item-2", "item-5", "item-9", "item-10", "item-11", "item-12", "item-19", "item-23"],
    },
    "sheet_B_tv_radiator_window.png": {
        "title": "SELECTED PRODUCT REFERENCE — TV WALL, RADIATOR COVER & WINDOW CORNER (VIEW 3)",
        "subtitle": "Match exact white slatted radiator cover w/ oak top, 80cm Monstera, uplight, trailing ivy, rug & throw · NO extra vases",
        "cols": 3,
        "ids": ["item-1", "item-18", "item-7", "item-21", "item-9", "item-12"],
    },
    "sheet_C_desk_shelves_plants.png": {
        "title": "SELECTED PRODUCT REFERENCE — DESK, OAK SHELVES, EAST BAY & WEST CHEST (VIEWS 2, 5)",
        "subtitle": "Match exact Dunelm oak shelves, 2700K LED bars/strip, IKEA SOLKLINT lamp & faux plants · NO art prints · NO tray/vases",
        "cols": 4,
        "ids": ["item-2", "item-5", "item-6", "item-4", "item-20", "item-22", "item-24", "item-19"],
    },
    "sheet_ALL_18_visible_products.png": {
        "title": "MASTER SELECTED PRODUCTS SHEET — ALL 18 VISIBLE BEDROOM REDESIGN ITEMS",
        "subtitle": "Exact real products for photorealistic rendering · Wall art prints, ceramic vases & jesmonite tray intentionally EXCLUDED",
        "cols": 6,
        "ids": [p["id"] for p in PRODUCTS if p["visible"]],
    },
}


def load_font(size: int, bold: bool = False):
    for p in (
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ):
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def copy_individuals():
    """Copy clean high-res RGB JPGs into selected_products/individual/."""
    by_id = {}
    for prod in PRODUCTS:
        src = SHOP_DIR / "images_web" / f"{prod['id']}.jpg"
        dst = INDIV_DIR / prod["file"]
        shutil.copy2(src, dst)
        by_id[prod["id"]] = {**prod, "path": str(dst)}
    return by_id


def make_sheet(filename: str, spec: dict, by_id: dict):
    ids = spec["ids"]
    cols = spec["cols"]
    rows = math.ceil(len(ids) / cols)
    pad = 28
    gap = 18
    cell_w = 320
    cell_h = 340
    header_h = 94
    W = pad * 2 + cols * cell_w + (cols - 1) * gap
    H = header_h + pad + rows * cell_h + (rows - 1) * gap + pad

    canvas = Image.new("RGB", (W, H), (247, 245, 241))
    draw = ImageDraw.Draw(canvas)

    f_h1 = load_font(22, bold=True)
    f_h2 = load_font(14, bold=False)
    f_lbl = load_font(14, bold=True)
    f_sub = load_font(12, bold=False)
    f_zone = load_font(11, bold=False)

    # Clean studio header
    draw.rectangle([0, 0, W, header_h], fill=(32, 28, 24))
    draw.text((pad, 20), spec["title"], fill=(250, 244, 236), font=f_h1)
    draw.text((pad, 54), spec["subtitle"], fill=(255, 198, 122), font=f_h2)

    for idx, iid in enumerate(ids):
        p = by_id[iid]
        r, c = divmod(idx, cols)
        x = pad + c * (cell_w + gap)
        y = header_h + pad + r * (cell_h + gap)

        # Clean white product tile
        draw.rounded_rectangle([x, y, x + cell_w, y + cell_h], radius=12, fill=(255, 255, 255), outline=(218, 210, 198), width=2)

        with Image.open(p["path"]) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((cell_w - 28, 236), Image.Resampling.LANCZOS)
            ix = x + (cell_w - im.width) // 2
            iy = y + 12 + (236 - im.height) // 2
            canvas.paste(im, (ix, iy))

        # Divider + crisp placement labels (zero prices!)
        draw.line([x + 12, y + 256, x + cell_w - 12, y + 256], fill=(235, 229, 220), width=1)
        draw.text((x + 14, y + 264), p["label"], fill=(28, 24, 20), font=f_lbl)
        draw.text((x + 14, y + 286), p["sub"], fill=(95, 86, 76), font=f_sub)
        draw.text((x + 14, y + 308), "Place: " + p["zone"], fill=(150, 96, 36), font=f_zone)

    out_path = OUT_DIR / filename
    canvas.save(out_path, optimize=True)
    # Also copy into current conversation artifact dir so user can preview directly
    shutil.copy2(out_path, ARTIFACT_DIR / filename)
    print(f"Created {out_path} ({W}x{H}, {out_path.stat().st_size // 1024} KB)")


def main():
    by_id = copy_individuals()
    for fname, spec in SHEETS.items():
        make_sheet(fname, spec, by_id)

    manifest = {
        "folder": str(OUT_DIR),
        "sheets": {k: str(OUT_DIR / k) for k in SHEETS},
        "removedFromEarlierConcept": [
            "Oversized horizontal warm abstract landscape (100x70 cm) + oak frame",
            "Monochrome architectural photography prints + matte-black frames (pillar diptych)",
            "Warm terracotta & sand architectural arch print + oak frame (above West chest)",
            "Warm minimalist botanical print + oak frame (beside desk shelves)",
            "Minimalist matte ceramic/stoneware vases (varied heights)",
            "Oval matte cream jesmonite tray + minimalist jar candle",
        ],
        "products": list(by_id.values()),
    }
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Prepared {len(by_id)} individual images + {len(SHEETS)} composite render sheets in {OUT_DIR}")


if __name__ == "__main__":
    main()
