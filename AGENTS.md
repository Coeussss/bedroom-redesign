# Bedroom Redesign — Agent Instructions & Ground Truth

This master project combines all assets, specs, and decisions from three prior threads:
- **Bedroom Interior Design Renders** (`thr_cx39tmv62p`) — 5-angle 2700K photorealistic renders
- **Bedroom Redesign Cost and Links** (`thr_5nc22b98aa`) — 20 verified UK products, live prices, interactive storefront
- **Multi-Panel Personal Art Canvas** (`thr_wf3bv3ersi`) — 980 × 735 mm Option B personal wall canvas & interactive HTML studio

Read `PROJECT_CONTEXT.md` for the full itemized catalog, URLs, room compass spec, and history.

---

## Workspace Map

- `index.html` — Master Project Hub (GitHub Pages: https://coeussss.github.io/bedroom-redesign/)
- `3d-space/index.html` — Interactive Three.js 3D bedroom walkthrough (exact 3.1m × 5.4m × 2.5m v3 layout, 6 cameras, 20 clickable UK product pins, live Option B canvas toggle)
- `renders/` — Original room photos (`IMG_20261201_*.jpg`), v3 final renders + interactive `renders/renders/gallery.html`, archived `v1_concept/` and `v2_products/`, and `selected_products/` (20 clean product JPGs, 4 composite sheets, `manifest.json`)
- `shop/` — Interactive 20-item UK storefront (`index.html`), Google Sites embed (`google-sites-embed.html`), `room-moodboard.png`, JSON data (`data/`), product photos (`images/`), and build scripts (`scripts/`)
- `art-canvas/` — Interactive HTML Canvas Studio (`index.html`, `base_artwork.js`, `painter.js`, `option_b_clean_base.png`), Bobby's photo (`bobby_reference.jpg`), `canvas_concept.md`, and all v1–v4 concept renders (`concepts/`)

---

## Non-Negotiable Ground Truths

### 1. Room Architecture & v3 Geometry Lock (`renders/`)
- Rectangular **3.1 m × 5.4 m × 2.5 m** bedroom, warm-taupe carpet, smooth warm off-white plaster walls, two ceiling-centerline perforated drum pendants.
- **Strict 2700K warm evening lighting** across every light source (including white PC tower internal RGB and keyboard backlight set to static warm amber `#FFB454`). No daylight, no cold blue/purple RGB.
- **Compass layout (never violate):**
  - **North (Window Wall):** Floor-to-ceiling white uPVC balcony window/door, night sky, taupe curtains, corner 80 cm Monstera Deliciosa in NW corner uplit by matte-black GU10 floor canister.
  - **East (Right Wall from doorway, North → South):** Double bed pushed flush into NE corner (dark walnut storage headboard flat against East wall, facing TV) → **full-length 2×2 wide oak 4-drawer bedside chest** → **tilted white full-length standing mirror** → **70 cm Leaf Zeylanica Snake Plant in matte-black pot** directly on carpet in front of the protruding white structural pillar (old red-and-black gaming chair is **100% removed**) → East bay oak floating shelf beside PC desk.
  - **West (Left Wall from doorway, South → North):** White paneled bedroom door swung open against West wall → **full-width, full-depth oak 4-drawer chest** (styled with cascading Golden Pothos only) → **strictly TWO-SECTION charcoal/white wardrobe** (bare top, never 3 sections) → 55" wall-mounted OLED TV (warm 2700K rear bias glow) + black soundbar + single slim white cable trunking + **Vida Designs Arlington white vertical-slatted radiator cover with natural oak top** (Trailing English Ivy on window side; bare oak on wardrobe side).
  - **South (Back Wall):** Natural oak butcher-block desk on two white IKEA ALEX 5-drawer units, dual stacked monitors, boom mic, white PC tower (amber glow), grey fabric Secretlab chair, TTWAY 2700K rear desk LED strip, two staggered 80 cm Dunelm oak floating shelves above with Gritin 2700K LED bars.
- **v3 Geometry Anchor:** v1 nailed real-room spacing (flush NE bed, wide 2×2 oak bedside chest, full-depth West chest, exact mirror/Snake Plant order). Always preserve v3 Views 1 & 2 geometry — never shrink the bedside or West chest.

### 2. Selected Products vs. Removed Items (`shop/`)
- **20 active UK products** across 6 retailers: **£649.34 live checkout** (£634.69 planner / £1,203.00 original est. / £1,500 budget → **£850.66 under budget**).
- Key product signatures to match visually: **IKEA SOLKLINT** fluted smoked-grey glass & brass bedside lamp (not generic white globe), **HARPER LIVING** curved-arm antique-brass wireless picture light above headboard, **Vida Designs Arlington** white slatted/oak-top radiator cover, **4× Dunelm 80 cm Oak Brown** floating shelves + **Gritin** magnetic 2700K bars, **Rugs Direct Nora/Tatum** ivory geometric fringe shag rug, **Dunelm** Cartmel oatmeal linen cushions + terracotta chenille lumbar + chunky waffle oatmeal fringed throw.
- **6 permanently cut items (DO NOT reintroduce in renders or shop unless asked):**
  1. Oversized warm abstract landscape print (100×70 cm) + oak frame above bed
  2. Monochrome architectural diptych + matte-black frames on East pillar
  3. Terracotta/sand architectural arch print + oak frame above West chest
  4. Minimalist botanical print + oak frame beside desk shelves
  5. Minimalist matte ceramic/stoneware vases (all shelves & radiator cover)
  6. Oval matte cream jesmonite tray + jar candle on West chest

### 3. Personal Art Canvas (`art-canvas/`)
- **Dimensions:** `980 mm × 735 mm` (`4:3` landscape, canvas print or painting; ~98 × 73.5 cm — closely matches the above-bed space beneath the HARPER LIVING brass picture light if Robbie hangs it there).
- **Locked style:** **Option B — Contemporary Mixed-Media Gallery Mural**, delivered as an interactive HTML Canvas Studio (`art-canvas/index.html`) with live drag/scale/style controls and 300 DPI print export.
- **Included 12 themes:** Bobby the cat (exact likeness from `art-canvas/bobby_reference.jpg`: dark mask, piercing blue eyes, white whiskers, cream ruff, white mittens), Formula 1, Cars, Apex Legends, Programming, Engineering (machined gears + cyan CAD/blueprint), Horses, Ipswich Town FC (`ITFC`), Film / Cinema, The Gym, **Pint of Cider**, **Cooking**.
- **Permanently removed:** Name (`ROBBIE`) and **all Pokémon** (Poké Ball & Pikachu).

---

## Active Open Items
1. **Renders — View 4 optional v3 refresh:** `renders/renders/view_4_bed_art_wall_straight.png` is still on v2 (blocked by image quota 429 during the v3 run). Refresh in 1 shot to widen the bedside chest to the 2×2 wide unit and tighten the left curtain gap to match v3 Views 1 & 2.
2. **Shop — Verify Rugs Direct `item-9` size:** Saved URL opens **80×220 cm (£88.99)** while planner notes specify **160×230 cm (£71.17)** — confirm variant before ordering.
3. **Shop — Google Sites publish:** `shop/google-sites-embed.html` is ready to paste into Google Sites (Full Page Embed) or deploy to static hosting.
4. **Canvas ↔ Bedroom integration:** Confirm whether the `980 × 735 mm` Option B personal canvas goes above the bed under the HARPER LIVING brass picture light (currently over bare plaster in v3 renders) and inspect/polish the final HTML Canvas Studio export.

---

## Latest Update — Hero Artwork & Feng Shui Audit
- **Above-Bed Artwork:** Replaced Personal Art Canvas Studio with an original calm Earth-toned impasto abstract landscape (`art/hero_artwork.jpg`, "Warm Horizon") in a slim natural oak frame under the HARPER LIVING brass picture light across the 3D space (`3d-space/index.html`) and real-life renders (`view_1_doorway_wide.jpg`, `view_2_bed_to_desk.jpg`, `view_4_bed_art_wall_straight.jpg`; bare-wall v3 archived in `renders/renders/v3_bare_wall/`).
- **Feng Shui Audit (7.4/10):** Full audit documented in `FENG_SHUI_AUDIT.md` and published at `feng-shui/index.html` (https://coeussss.github.io/bedroom-redesign/feng-shui/).
