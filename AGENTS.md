# Bedroom Redesign — Agent Instructions & Ground Truth

Master project for Robbie's **2700K Warm Evening Bedroom Redesign** (`Bedroom 2`, exact architectural floor plan: **2.81 m × 4.87 m × 2.50 m**).

Read `PROJECT_CONTEXT.md` for full design history and itemized specs.

---

## Workspace Map

- `index.html` — Master Project Hub (https://coeussss.github.io/bedroom-redesign/)
- `3d-space/index.html` — HD True-to-Scale Three.js walkthrough (`2.81 × 4.87 × 2.50 m`, PMREM PBR lighting, 6 cameras, 22 deep-linked pins via `?focus=item-N`, Feng Shui & Scale toggles, responsive mobile HUD)
- `shop/index.html` — Smart Shopping List & One-Click Real-Website Basket Builder (21 UK items, **£831.34** live checkout across 7 retailers, `?item=item-N` deep links, `3D →` spotlight buttons, `shop/images_web/` thumbnails, `shop/data/catalog.json`)
- `install-guide/index.html` — Printable A4 Weekend Install & 2D Clearance Guide (true-scale mm SVG plan, mounting heights, 1-tap Bedtime Yin wiring map, interactive 5-phase checklist)
- `cad/` — Native parametric SolidCraft CAD (`bedroom_redesign.sc`, `bedroom_redesign.step`, `build_bedroom.json`, `floor_plan_reference.png`, `solidcraft_iso.png`, `solidcraft_top.png`) — verified **0 interferences across all 72 solid bodies**
- `art/` — *Warm Horizon* calm Earth-toned impasto painting (`hero_artwork.jpg` web version + `hero_artwork_print_100x75cm.jpg`, `5906 × 4429 px` 150 DPI exact 4:3 print master)
- `renders/renders/` — All 7 photorealistic true-scale JPGs (`view_1`–`view_5` evening + `view_1_feng_shui_bedtime` + `view_2_feng_shui_bedtime`) + `gallery.html` + `renders/selected_products/sheet_ALL_18_visible_products.png`
- `feng-shui/index.html` & `FENG_SHUI_AUDIT.md` — Full Feng Shui audit (**9.5 / 10**, up from 7.4/10 with all 5 fixes implemented)
- `scripts/check_prices.py` & `.github/workflows/check-prices.yml` — Zero-dependency Python 3 link/stock/price checker (weekly Monday GitHub Action)
- `local-private/` *(gitignored on user's PC)* — Personal room photos (`IMG_20261201_*.jpg`), archived `art-canvas/` studio, and `v1`/`v2`/`v3` render drafts kept off public GitHub for privacy.

---

## Non-Negotiable Ground Truths

### 1. Exact Floor Plan & Furniture Scale
- **Interior Dimensions:** **2810 mm (W–E) × 4870 mm (N–S) × 2500 mm (H)** (`9'3" × 16'0"`), 200 mm exterior/North/East/upper-West walls, 100 mm lower-West/South walls.
- **Openings:** North window **2165 mm** wide (3 separate glass panes, 365 mm W return, 280 mm E return); SW doorway **815 mm** wide (**762 mm** inward-swinging 4-panel white UK door leaf), leaving **1995 mm** South desk wall.
- **Strict 2700K warm evening lighting** across every light source (keyboard backlight static warm amber `#FFB454`; switched completely off in Bedtime Yin mode; PC tower moved to adjacent room via South-wall cable patch plate).
- **Compass layout (never violate):**
  - **North (Window Wall):** 2165 mm balcony window with full-height pleated oatmeal-taupe blackout curtains (drawn edge-to-edge in Bedtime Yin mode), 80 cm Monstera Deliciosa in NW corner uplit by matte-black GU10 floor canister.
  - **East (Right Wall from doorway, North → South):** **UK King bed (`150 × 200 cm`)** starting **300 mm from the North window wall** (`Y = 3070..4570 mm`, centered at `z = -1.385 m`) directly opposite TV (dark walnut storage headboard, *Warm Horizon* 100×75 cm oak-framed canvas + HARPER LIVING brass picture light at 2040 mm AFFL) → **full-length 2×2 wide oak 4-drawer bedside chest** (`45 × 100 × 54 cm`) with **IKEA SOLKLINT** fluted smoked-glass lamp + 80 cm oak floating shelf above → **leaning white full-length mirror** (with brass anti-tip wall tether) → **East structural pillar (`325 × 65 mm`, `1260 mm` from South wall)** shielded by **70 cm Leaf Zeylanica Snake Plant** → East bay 80 cm oak floating shelf.
  - **West (Left Wall from doorway, South → North):** SW 815 mm doorway → **stainless pedal bin (`240 × 360 × 650 mm`)** → **West structural pillar (`318 × 70 mm`, `1290 mm` from SW door)** with **narrow oak shelving & 2-drawer cabinet (`400 × 360 × 960 mm`)** backed against it (cascading Golden Pothos on top) → **strictly TWO-SECTION charcoal/white wardrobe (`56 × 120 × 212 cm`, bare top, flush against North side of West pillar)** → **55" OLED TV (`121.8 × 68.5 cm`, center 1440 mm AFFL)** + matte-black soundbar (990 mm AFFL) + slim white vertical cable trunking + **Vida Designs Arlington white vertical-slatted radiator cover (`19 × 112 × 80 cm`, oak top 816 mm)** with Trailing English Ivy on window end.
  - **South (Desk Wall, 1995 mm) & SE Workbench:** **175 × 65 cm straight oak desktop** or **183 × 158.5 cm L-Desk** (with `325 × 65 mm` East pillar cutout) resting on **two white IKEA ALEX 5-drawer units (`36 × 58 × 70 cm`)**, stacked dual monitors, boom mic, Secretlab chair, **South-wall 2-gang cable patch plate** (PC tower in adjacent room), **digital soldering station + self-healing cut-proof mat** on the East wing, **76 × 56 cm SKÅDIS pegboard** mounted below the East bay floating oak shelf next to the pillar, TTWAY 2700K rear COB LED strip, and two staggered 80 cm Dunelm oak floating shelves with Gritin 2700K under-shelf LEDs.

### 2. Selected UK Products (22 Items · £831.34 Live Checkout)
- **7 UK retailers** (**£831.34** live checkout = **£668.66 under £1,500 budget**):
  - **Amazon UK (10 items):** 1-click multi-ASIN basket URL with exact pack math (2× 2-packs Gritin, 2× 2-packs Pothos, 1× 2-pack Ivy).
  - **Rugs Direct (1 item — `item-9`):** Verified **160 × 213 cm** Nora/Tatum ivory geometric fringe rug (`£178.99`, Shopify variant `55296612827518`, 1-click `/cart/55296612827518:1?storefront=true`).
  - **MYPICTURE UK (1 item — `item-27`):** *Warm Horizon* **100 × 75 cm** Framed Canvas Print in Oak Vintage Flair floating frame (`£55.00`, free UK delivery, upload `art/hero_artwork_print_100x75cm.jpg`).
  - **Dunelm (6 items):** Arlington radiator cover, 4× 80 cm Oak floating shelves, 2× Cartmel linen cushions, terracotta lumbar, chunky waffle throw.
  - **Screwfix (2 items):** 4× Philips B22 2700K LED bulbs, Command hanging strips (use proper wall plugs/stud screws for shelves, TV, and radiator cover).
  - **IKEA UK (1 item):** SOLKLINT fluted smoked-glass & brass table lamp.
  - **Tesco (1 item):** Leaf 80 cm Monstera Deliciosa in seagrass basket.
- **6 permanently cut items (DO NOT reintroduce):** generic stock prints (3×), ceramic vases, jesmonite tray + candle.

### 3. Privacy & Maintenance Rules
- Never commit personal photos (`IMG_20261201_*.jpg`, `bobby_reference.jpg`, `art-canvas/`) or uncompressed multi-MB draft PNGs to this public repo.
- Keep `shop/index.html` referencing `images_web/item-N.jpg` (never inline base64 product images).
- Keep `3d-space/index.html` (`PRODUCTS`), `shop/data/catalog.json`, and `shop/index.html` (`INITIAL_CATALOG`) in sync on item IDs (`item-1`..`item-27`).
