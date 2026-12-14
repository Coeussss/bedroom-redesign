# Bedroom Redesign — Master Project Context

Unified project context consolidated from three threads:
1. **Bedroom Interior Design Renders** (`thr_cx39tmv62p`)
2. **Bedroom Redesign Cost and Links** (`thr_5nc22b98aa`)
3. **Multi-Panel Personal Art Canvas** (`thr_wf3bv3ersi`)

---

## 1. Executive Summary (Updated — True-to-Scale & Buy-Ready)

- **Goal:** Redesign Robbie's **Bedroom 2** (exact architectural floor plan: **2.81 m × 4.87 m × 2.50 m** / `9'3" × 16'0"`) into a cohesive **2700K warm evening** sanctuary using existing core furniture (**UK King bed `150 × 200 cm`**, **55" OLED TV `121.8 × 68.5 cm`**, **175 cm oak desk on 2× `36 × 58 × 70 cm` IKEA ALEX units**) + **21 verified UK retail purchases**, including the framed above-bed impasto painting *Warm Horizon* (`100 × 75 cm`).
- **Budget Status:** **£794.34** live UK checkout across **21 items & 7 retailers** against a **£1,500** budget — **£705.66 under budget** (includes the corrected `160 × 213 cm` Nora/Tatum bedroom rug at £178.99 [variant `55296612827518`] and MYPICTURE UK's `100 × 75 cm` Oak Vintage Flair framed canvas print at £55.00).
- **Interactive Deliverables (All Live on GitHub Pages):**
  - **Master Hub:** `index.html` (links all tools + SolidCraft CAD downloads)
  - **HD True-to-Scale 3D Space:** `3d-space/index.html` (Three.js PBR, 6 cameras, Feng Shui & Scale toggles, mobile HUD, 21 pins deep-linked via `?focus=item-N`)
  - **Smart Shopping List & 1-Click Basket Builder:** `shop/index.html` (Amazon UK multi-ASIN cart, Rugs Direct 1-click Shopify cart, `?item=item-N` highlight, `3D →` spotlight links, external `images_web/` thumbnails)
  - **Printable Weekend Install & 2D Clearance Guide:** `install-guide/index.html` (interactive mm SVG floor plan, mounting heights, 1-tap Bedtime Yin wiring map, checkable 5-phase sequence)
  - **Native Parametric SolidCraft CAD:** `cad/bedroom_redesign.sc` & `.step` (verified **0 / 71 solid body interferences**, including 318×70 mm West pillar, 325×65 mm East pillar, 300 mm bed–window gap, 400×360 mm West oak cabinet & 240×360×650 mm bin)
  - **True-to-Scale Renders:** All 5 evening angles (`view_1`–`view_5` `.jpg`) + 2 Feng Shui Bedtime Yin renders in `renders/renders/gallery.html`
  - **Feng Shui Audit (9.5/10):** All 5 upgrades implemented (`feng-shui/index.html`, `FENG_SHUI_AUDIT.md`)
  - **Automated Price & Stock Monitor:** `scripts/check_prices.py` + `.github/workflows/check-prices.yml` (runs weekly Mondays)
  - **Privacy Cleanup:** Original personal room photos, `art-canvas/` (`bobby_reference.jpg`), and archived `v1`–`v3` PNG drafts were moved out of the public git repo into gitignored `local-private/` on Robbie's Windows PC.

---

## 2. Room Layout & v3 Ground-Truth Geometry (`renders/`)

### Fixed Existing Architecture & Kept Furniture
- **Dimensions & Surfaces:** 3.1 m × 5.4 m × 2.5 m rectangular bedroom, warm-taupe/grey wall-to-wall carpet, smooth warm off-white plaster walls, two circular perforated-linen drum pendant lights along the ceiling centerline.
- **Kept Furniture:** Double bed with dark walnut storage headboard + charcoal-grey duvet; full-length **2×2 (4-drawer wide)** oak bedside chest; white-framed full-length floor-standing tilted mirror; full-width, full-depth **oak 4-drawer chest** near doorway; tall **strictly TWO-SECTION** charcoal carcass / white-front wardrobe (doorway side: upper door + 3 drawers; TV side: full-height door + bottom kick panel); wall-mounted 55" black OLED TV + black soundbar; natural oak butcher-block desk on two white IKEA ALEX 5-drawer units + dual stacked monitors + boom mic + white PC tower + grey woven-fabric Secretlab chair; outer taupe curtains.
- **Free Cleanup Tweaks:** Remove old red-and-black gaming chair, white window box/dehumidifier, loose wardrobe-top blanket, and surface clutter. Set PC tower internal lighting and keyboard backlight to static warm amber (`#FFB454` / ~2700K).

### Wall-by-Wall Compass Map
- **NORTH WALL (Window Wall):** Floor-to-ceiling white uPVC balcony window/door (night view), taupe outer curtains, **80 cm Artificial Monstera Deliciosa** in the North-West corner uplit from behind by a matte-black GU10 floor canister uplight.
- **EAST WALL (Right wall from doorway, North → South):**
  1. Double bed pushed flush into the NE corner, walnut headboard flat against East wall (facing TV). Dressed with 2× Dunelm Cartmel natural/cream linen cushions, 1× terracotta chenille lumbar cushion, 1× chunky waffle oatmeal fringed throw, anchored over the ivory geometric fringe rug. Centered above headboard: **HARPER LIVING brushed-brass wireless picture light** (2700K) over clean bare plaster *(potential home for the 980 × 735 mm personal art canvas)*. Tiny IKEA FEJKA vine tucked in headboard cubby.
  2. **Full-length 2×2 wide oak bedside chest** immediately South of the bed: **IKEA SOLKLINT** fluted smoked-grey glass & brass table lamp on top; **1× 80 cm Dunelm floating oak shelf** directly above with a **Gritin 2700K LED bar** underneath and cascading **Golden Pothos** draping over the edge.
  3. **Tilted white standing mirror** leaning on carpet immediately South of the bedside chest.
  4. **Leaf 70 cm Artificial Zeylanica Snake Plant** in matte-black pot standing directly on carpet right in front of the protruding white structural pillar (old red-and-black chair completely gone).
  5. **Bare white protruding structural pillar** (no framed diptych).
  6. South of pillar (beside PC desk): **1× 80 cm Dunelm floating oak shelf** with Gritin 2700K LED bar, neutral books, and white-pot mini succulents.
- **WEST WALL (Left wall from doorway, South → North):**
  1. Open white paneled bedroom door swung against West wall, revealing warm hallway.
  2. **Full-depth oak 4-drawer chest** immediately North of the door, styled strictly with cascading **Golden Pothos** only (bare wall above; no tray, candle, or arch print).
  3. **Tall 2-section charcoal/white wardrobe** (clean bare top).
  4. **Media & Radiator Zone (opposite bed):** 55" OLED TV with warm 2700K rear bias backglow, soundbar below, single slim white cable trunking, and **Vida Designs Arlington white vertical-slatted radiator cover with oak top** directly below — styled with **Trailing English Ivy** on the window end and bare oak on the wardrobe end (no ceramic vases).
- **SOUTH WALL (Back wall — PC Desk & Doorway):**
  - Open doorway on SW corner; oak/ALEX PC desk on SE corner with TTWAY 2700K rear COB LED strip washing up the wall, white PC tower in warm amber, white-pot mini succulent on corner.
  - Above desk: **2× staggered 80 cm Dunelm floating oak shelves** with Gritin 2700K under-shelf LED bars, neutral books, cascading **Golden Pothos** (upper shelf), and **33 cm Oairse compact Snake Plant** in matte-white pot (lower shelf). Bare plaster beside shelves (no botanical print).

### Render Files & Version History (`renders/`)
- **Original Photos:** `renders/IMG_20261201_171350.jpg` (Doorway), `renders/IMG_20261201_171406.jpg` (Bed to Desk), `renders/IMG_20261201_171357.jpg` (TV & Wardrobe).
- **Interactive Gallery:** `renders/renders/gallery.html` (Before/After toggles + lightbox).
- **Current Views (`renders/renders/`):**
  - `view_1_doorway_wide.png` — **v3** (locked v1 geometry + 20 selected products + 6 removals)
  - `view_2_bed_to_desk.png` — **v3** (locked v1 geometry + 20 selected products + 6 removals)
  - `view_3_tv_radiator_wardrobe.png` — **v2/v3 product-accurate** (passed QA first shot)
  - `view_4_bed_art_wall_straight.png` — **v2 product-accurate** *(optional 1-shot v3 refresh pending to widen bedside chest & close left curtain gap)*
  - `view_5_desk_shelves_entry.png` — **v2/v3 product-accurate** (passed QA first shot)
- **Archives:** `renders/renders/v1_concept/` (3 generic concept views with ground-truth geometry) and `renders/renders/v2_products/` (5 v2 product views).
- **Product Reference Kit:** `renders/selected_products/` contains `sheet_A_bed_lighting_textiles.png`, `sheet_B_tv_radiator_window.png`, `sheet_C_desk_shelves_plants.png`, `sheet_ALL_18_visible_products.png`, `manifest.json`, `continuation_prompt.md`, and `individual/` (all 20 clean JPGs).

---

## 3. Selected UK Products, Pricing & Storefront (`shop/`)

### Budget Summary (20 Selected Items across 6 UK Stores)
- **Live Store Checkout Total:** **£649.34** *(exact pack-size math: 2× 2-packs for LED bars & Pothos, 1× 2-pack for Ivy)*
- **Planner JSON Total:** **£634.69**
- **Original Estimates Total:** **£1,203.00**
- **Budget Target:** **£1,500.00** (**£850.66 under budget**)

### Spend by Retailer (Live Checkout)
- **Amazon UK:** 10 items — **£291.85**
- **Dunelm:** 5 items — **£182.00**
- **Rugs Direct:** 1 item — **£88.99**
- **Tesco:** 1 item — **£35.99** *(£34.19 Clubcard)*
- **Screwfix:** 2 items — **£35.51**
- **IKEA UK:** 1 item — **£15.00**

### Complete 20-Item Catalog

#### Furniture & Shelving (£104.00)
1. **Vida Designs Arlington radiator cover** (White, Medium, oak top) — Dunelm — Qty 1 — **£40.00** — [Link](https://www.dunelm.com/product/vida-designs-arlington-radiator-cover-1000249223?defaultSkuId=30949006&colour=White&size=Medium)
2. **Floating natural oak wall shelves** (L 80 cm, Oak Brown) — Dunelm — Qty 4 — **£64.00** (£16 ea) — [Link](https://www.dunelm.com/product/oak-floating-shelf-1000187492?branchCode=0675&defaultSkuId=30733544&colour=Oak+Brown&size=L+80cm)

#### 2700K Warm Lighting (£175.38)
3. **HARPER LIVING brushed-brass wireless picture light** — Amazon UK — Qty 1 — **£38.99** — [Link](https://www.amazon.co.uk/HARPER-LIVING-Rechargeable-Dimmable-Dartboard/dp/B0D5S3KX2N?source=ps-sl-shoppingads-lpcontext&smid=A1EJP8Z9KO0GQ5)
4. **IKEA SOLKLINT brass & fluted grey glass table lamp** — IKEA UK — Qty 1 — **£15.00** — [Link](https://www.ikea.com/gb/en/p/solklint-table-lamp-brass-grey-clear-glass-90464279/)
5. **Gritin rechargeable under-shelf LED bars (2-pack)** — Amazon UK — Qty 4 (2 packs) — **£45.98** — [Link](https://www.amazon.co.uk/Gritin-5-Brightness-Rechargeable-Lasting-Easy-Installation/dp/B0F1C8ZPBN/ref=sr_1_1_sspa?sr=8-1-spons&aref=myo7tmqNc7&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY)
6. **TTWAY 3 m 2700K COB LED strip + driver & remote** — Amazon UK — Qty 1 — **£20.99** — [Link](https://www.amazon.co.uk/TTWAY-Controller-480LEDs-Dimmable-Decoration/dp/B0C3LHBFXC/ref=sr_1_8?sr=8-8)
7. **Happy Homewares matte-black GU10 floor canister uplight** — Amazon UK — Qty 1 — **£30.90** — [Link](https://www.amazon.co.uk/Black-Uplighter-Capability-Happy-Homewares/dp/B07CYXWBZP?source=ps-sl-shoppingads-lpcontext&psc=1&smid=A175QCGS6J39RX)
8. **Philips B22 2700K warm-white LED bulbs** — Screwfix — Qty 4 — **£23.52** (£5.88 ea) — [Link](https://www.screwfix.com/c/electrical-lighting/light-bulbs/cat8350001?brand=philips&capfittingtype=b22)

#### Rug & Soft Textiles (£166.99)
9. **Nora / Tatum high-pile ivory geometric fringe rug** — Rugs Direct — Qty 1 — **£88.99** *(NOTE: saved link opens 80×220 cm variant; planner notes specify 160×230 cm @ £71.17 — double-check size before buying!)* — [Link](https://www.rugsdirect.co.uk/products/tatum-scandi-global-high-pile-ivory-rug?variant=55296612761982&country=GB&tw_adid=&tw_kwdid=)
10. **Cartmel washed cream linen cushion (43×43 cm)** — Dunelm — Qty 2 — **£40.00** (£20 ea) — [Link](https://www.dunelm.com/product/cartmel-linen-cushion-43x43cm-apricot-1000164747?defaultSkuId=30697838&branchCode=0675)
11. **Chenille spot terracotta rectangular lumbar cushion** — Dunelm — Qty 1 — **£8.00** — [Link](https://www.dunelm.com/product/chenille-spot-rectangular-cushion-1000211078?defaultSkuId=30663312&branchCode=0675)
12. **Chunky waffle oatmeal-cream throw with fringe** — Dunelm — Qty 1 — **£30.00** — [Link](https://www.dunelm.com/product/chunky-waffle-throw-1000278984?defaultSkuId=30998572)

#### Wall Mounting Hardware (£11.99)
17. **Command Medium/Large Picture Hanging Strips (12-pack)** — Screwfix — Qty 1 — **£11.99** — [Link](https://www.screwfix.com/c/screws-nails-fixings/picture-hanging-strips/cat13170002?brand=command)

#### Faux Plants & Planters (£190.98)
18. **Leaf Design UK Artificial Monstera Deliciosa (80 cm)** — Tesco — Qty 1 — **£35.99** (£34.19 CC) — [Link](https://www.tesco.com/shop/en-GB/products/325613049)
19. **Leaf Artificial Zeylanica Sansevieria Snake Plant (70 cm)** — Amazon UK — Qty 1 — **£27.99** — [Link](https://www.amazon.co.uk/Leaf-LEAF-7536-Artificial-Zeylanica-Sansevieria/dp/B08J9QGS5L/ref=sr_1_1?s=kitchen&sr=1-1)
20. **alyptus Trailing Golden Pothos Hanging Plants (Set of 2)** — Amazon UK — Qty 3 (2 packs, 1 spare) — **£57.98** — [Link](https://www.amazon.co.uk/alyptus-Fake-Pothos-Hanging-Plants/dp/B0GL7TJK89/ref=sr_1_7?s=kitchen&sr=1-7)
21. **Fake English Ivy Plants in Pots (Set of 2)** — Amazon UK — Qty 2 (1 pack) — **£32.99** — [Link](https://www.amazon.co.uk/Fake-English-Ivy-Plants-Pots/dp/B0GL8DR22B/ref=sr_1_1_sspa?s=kitchen&sr=1-1-spons&aref=XyDkKN86TU&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY)
22. **Oairse Compact Artificial Snake Plant in white pot (33 cm)** — Amazon UK — Qty 1 — **£18.99** — [Link](https://www.amazon.co.uk/Artificial-Sansevieria-Decorative-Bathroom-Decoration/dp/B0BHNVNHK8/ref=sr_1_1?sr=8-1)
23. **IKEA FEJKA 9 cm Artificial Hanging Plant** — Amazon UK — Qty 1 — **£9.15** — [Link](https://www.amazon.co.uk/IKEA-artificial-potted-outdoor-hanging/dp/B07QQRD8GL/ref=sr_1_6?sr=8-6)
24. **Mini Artificial Succulents in White Ceramic Pots (Set of 4)** — Amazon UK — Qty 1 — **£7.89** — [Link](https://www.amazon.co.uk/Artificial-Succulent-Ceramic-Decorative-Accessories/dp/B0894N9VRW/ref=sr_1_8?sr=8-8)

### Explicitly Removed Items (6)
- Minimalist matte ceramic/stoneware vases (varied heights)
- Oval matte cream jesmonite tray + minimalist jar candle
- Oversized horizontal warm abstract landscape (100×70 cm) + oak frame
- Monochrome architectural photography prints + matte-black frames w/ mounts
- Warm terracotta & sand architectural arch print + oak frame
- Warm minimalist botanical print + oak frame

### Storefront Files (`shop/`)
- `shop/index.html` — Full local interactive storefront (Shop Grid, Moodboard, Cost Table, Live/Planner/Estimate switcher, Bag drawer, JSON export).
- `shop/google-sites-embed.html` — Mobile-responsive Google Sites Full Page Embed HTML ready to publish.
- `shop/room-moodboard.png` — Visual product board.
- `shop/data/` — `catalog.json`, `planner.json`, `scraped.json`, `bedroom-redesign-2700k-planner-desktop.json`.
- `shop/scripts/` — Python scripts used to scrape, build the storefront, build the Google Sites embed, and prepare render reference sheets.

---

## 4. Personal Art Canvas (`art-canvas/`)

### Spec & Design Evolution
- **Original idea:** 4×3 3D-printed minimalist tile canvas (`980 × 735 mm`, 12 tiles of `245 × 245 mm`, 4 filament colors per tile).
- **Pivot:** Dropped 3D-printing constraints in favor of gallery-grade artwork (`980 × 735 mm`, `4:3` landscape) to print on canvas or have painted.
- **Locked Art Direction:** **Option B — Contemporary Mixed-Media Gallery Mural** (chosen over Option A Oil Dreamscape).
- **Delivery Format:** **Interactive HTML Canvas Studio** (`art-canvas/index.html` + `base_artwork.js` + `painter.js` + `option_b_clean_base.png`) so Robbie can tweak layout/scale/style locally with zero AI image quota and export a high-res `980 × 735 mm` print PNG with optional wrap bleed.

### Final 12 Themes
- **Included:**
  1. **Bobby the cat** — exact likeness from `art-canvas/bobby_reference.jpg` (dark mask, piercing blue eyes, bright white whiskers, fluffy cream ruff, white mittens)
  2. **Formula 1**
  3. **Cars**
  4. **Apex Legends**
  5. **Programming**
  6. **Engineering** — brushed-steel & gold machined gears + cyan CAD/blueprint crosshairs (replaced Poké Ball)
  7. **Horses**
  8. **Ipswich Town FC (`ITFC`)**
  9. **Film / Cinema** — vintage spotlights, film reels, projector beams
  10. **The Gym**
  11. **Pint of Cider** — added as painted interactive motif in `painter.js`
  12. **Cooking** — added as painted interactive motif in `painter.js`
- **Removed:** Name (`ROBBIE`) and **all Pokémon** (Poké Ball and Pikachu completely removed from the base artwork).

### Canvas Assets (`art-canvas/`)
- `art-canvas/index.html` — Interactive Option B Canvas Studio with live controls and high-res print export.
- `art-canvas/option_b_clean_base.png` — Pikachu-removed Option B base artwork.
- `art-canvas/bobby_reference.jpg` — Original photo of Bobby.
- `art-canvas/concepts/` — Full visual history (v1 4×3 tile grid, Option A & Option B v1–v4).

---

## 5. Open Decisions & Next Steps

1. **Refresh View 4 to v3:** Run a 1-shot image refresh on `renders/renders/view_4_bed_art_wall_straight.png` to widen the bedside chest to match the 2×2 oak unit and tighten the left curtain gap.
2. **Test the Canvas in the Bedroom:** The `980 × 735 mm` personal art canvas is nearly identical in size to the cut 100×70 cm bed print — decide whether to hang it above the walnut headboard beneath the HARPER LIVING brass picture light (and optionally preview it inside v3 View 1 & View 4 renders).
3. **Inspect & Finalize Canvas Studio Export:** Open `art-canvas/index.html`, visually inspect the painted cider & cooking motifs over the Pikachu-free Option B base, tweak positioning, and export the final `980 × 735 mm @ 300 DPI` print file.
4. **Resolve Two Shopping Catches Before Checkout:**
   - Confirm **Rugs Direct `item-9`** size variant (**80×220 cm @ £88.99** vs. **160×230 cm @ £71.17**).
   - Confirm whether to keep **Command strips (`item-17`, £11.99)** and **HARPER LIVING brass picture light (`item-3`, £38.99)**.
5. **Publish Storefront Online:** Paste `shop/google-sites-embed.html` into Google Sites (Full Page Embed) or deploy `shop/index.html` to static hosting so it's accessible on phone/tablet/PC.
