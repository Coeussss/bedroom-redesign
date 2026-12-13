# Google Antigravity Master Prompt — 5 Layout-Accurate Photorealistic Room Renders

## Before You Paste (Quick 30-Second Setup)
1. Put these **4 files** into a single project folder and open that folder in **Google Antigravity**:
   - `IMG_20261201_171350.jpg` *(Original Photo 1: Doorway looking toward window)*
   - `IMG_20261201_171406.jpg` *(Original Photo 2: Bed corner looking back toward desk & doorway)*
   - `IMG_20261201_171357.jpg` *(Original Photo 3: Looking at TV, radiator & wardrobe)*
   - `bedroom_3d_preview.html` *(Your interactive 3D preview)*
2. Copy everything inside the **Prompt to Paste into Antigravity** section below and run it.

---

## Prompt to Paste into Antigravity

```text
You are an architectural visualization and interior design agent. Your job is to generate 5 photorealistic, interior-design-magazine-quality photographs of my redesigned bedroom from 5 different camera angles—while staying 100% FAITHFUL to the real room's exact architecture and furniture layout shown in my 3 original photos (`IMG_20261201_171350.jpg`, `IMG_20261201_171406.jpg`, `IMG_20261201_171357.jpg`) and `bedroom_3d_preview.html`.

### STEP 1: INSPECT & CAPTURE GEOMETRY GUIDES
1. First, inspect all 3 original room photos (`IMG_20261201_171350.jpg`, `IMG_20261201_171406.jpg`, `IMG_20261201_171357.jpg`) so you lock the exact architectural proportions, ceiling height, dual perforated drum pendant lights, carpet, window mullions, structural pillar, and wall-to-wall relationships.
2. Optionally start a quick local server or open `bedroom_3d_preview.html` in your browser subagent and capture clean reference screenshots of the matching camera views (especially View 4: Art & Bed Wall, and View 5: Desk & Shelves) into a `refs/` folder. Remember that `generate_image` accepts a maximum of 3 `ImagePaths` per call—so for each of the 5 renders, pass the 1–2 closest original room photos plus (if helpful) the matching 3D angle screenshot as structural layout references.

### STEP 2: STRICT GROUND-TRUTH ROOM LAYOUT (DO NOT VIOLATE ANY OF THESE)
Treat the room as a rectangular 3.1m × 5.4m × 2.5m bedroom with warm-taupe/grey wall-to-wall carpet, smooth warm off-white walls, and TWO matching circular perforated-linen drum pendant lights hanging along the ceiling centerline.

Use these compass directions to keep every single wall 100% consistent across all 5 renders:

- **NORTH WALL (Far End — Window Wall):**
  - Floor-to-ceiling white uPVC balcony window/door spanning nearly the full wall, showing a dark night sky/city lights outside.
  - Floor-length pleated taupe/beige curtains on both edges, layered over soft ivory sheer linen curtains.
  - Full **Monstera Deliciosa** in a woven seagrass basket sitting in the **North-West (left-window) corner**, gently uplit from behind by a hidden warm 2700K floor uplight.

- **EAST WALL (Right Wall when standing in the doorway looking at the window):**
  Going strictly from North (window) → South (back/desk wall):
  1. **Double Bed** tucked near the North-East corner with its **dark walnut storage headboard flat against the EAST WALL** (so the bed projects horizontally across the room from East → West, directly facing the TV on the West wall).
     - Bedding: Dark charcoal-grey duvet layered with two crisp cream linen Euro sham pillows upright against the headboard, a warm terracotta-rust accent lumbar pillow in front, and a textured woven oatmeal-cream throw blanket folded cleanly across the foot of the bed.
     - Floor: Plush warm cream/oatmeal textured area rug with subtle minimalist geometric lines & fringe anchored beneath the lower two-thirds of the bed (clearing the wardrobe and radiator cover).
     - Wall above headboard: **One oversized horizontal warm abstract landscape canvas (approx. 1.06m × 0.70m)** in a slim natural oak frame (earthy sand, terracotta, ochre, and deep charcoal tones), centered above the bed and grazed from above by a **brushed-brass 2700K picture light**.
     - Tiny trailing vine tucked into one corner of the walnut headboard cubby.
  2. **Oak 2-drawer bedside cabinet/nightstand** immediately South of the bed, flat against the East wall.
     - On top: A glowing **frosted opal-glass globe lamp** on a warm oak base (2700K) + neat folded throw/remote.
     - Directly above the nightstand on the East wall: A **floating natural oak shelf** with subtle warm 2700K under-shelf LED lighting, 3 hardcover books, a small ceramic vase, and a **lush cascading trailing vine/pothos plant** in a cream ceramic pot draping naturally over the front edge of the shelf.
  3. **White-framed full-length standing mirror** leaning slightly back (~8°) on the carpet against the East wall right next to the nightstand (NOT wall-mounted; has a subtle floor-standing tilt).
  4. **THE OLD RED-AND-BLACK GAMING CHAIR IS COMPLETELY REMOVED.** In the clean open gap between the standing mirror and the structural pillar sits a **tall architectural Snake Plant** in a matte cream pot on a warm-oak tripod plant stand.
  5. **Protruding white structural plaster pillar/column** jutting slightly out from the East wall. Mounted vertically on its front face: a **stacked vertical monochrome architectural diptych** (two slim matte-black framed prints).
  6. South of the pillar (beside the PC desk): One **floating natural oak shelf** on the East wall with warm 2700K under-shelf LED, books, ceramic vase, and a terracotta Echeveria succulent.

- **WEST WALL (Left Wall when standing in the doorway looking at the window):**
  Going strictly from South (doorway) → North (window):
  1. **Bedroom Door (South-West corner):** White paneled interior door with chrome lever handle, swung **ALL THE WAY OPEN** (~95–100°) resting parallel against the West wall, revealing a warmly lit hallway behind the doorway.
  2. **Oak 4-drawer chest of drawers** just North of the fully-open door, flat against the West wall. Styled with a ceramic tray, scented candle, and a compact trailing Pothos plant on top. Centered on the wall directly above the chest: a **framed warm terracotta/sand architectural arch print** in a natural oak frame.
  3. **Tall TWO-SECTION Wardrobe** (matte dark charcoal carcass with off-white fronts — STRICTLY TWO SECTIONS, NOT THREE):
     - South/doorway-side section: upper white cabinet door + 3 white drawers below.
     - North/TV-side section: full-height white cabinet door + 1 bottom white kick drawer panel.
     - Neat woven storage basket resting on top.
  4. **Media & Radiator Zone (directly opposite the bed!):**
     - **55" ultra-thin black OLED TV** wall-mounted on the West wall directly facing the bed, surrounded by a soft, realistic **warm 2700K perimeter bias backglow** washing the plaster wall behind it.
     - **Matte black soundbar** wall-mounted directly beneath the TV, with **clean white paint-matched cable trunking** hiding all cords (zero dangling black wires!).
     - **Custom vertical-slatted Radiator Cover** enclosing the radiator directly below the soundbar: crisp matte-white vertical slatted body with a **natural oak overhanging top shelf**. Styled neatly on the top shelf (clear of the soundbar): a stoneware trailing ivy planter on the window-side end and a small minimalist cream ceramic vase on the wardrobe-side end.

- **SOUTH WALL (Back Wall — Desk & Doorway Wall):**
  - **West/Left side of South wall (as viewed from inside the room looking South):** No—careful! Looking South from the bed:
    - **Right side of South wall** = The open bedroom doorway (South-West corner).
    - **Center to Left side of South wall** (South-East corner) = **PC Desk Setup**:
      - Thick natural oak butcher-block tabletop resting on **two white IKEA ALEX 5-drawer units** (left and right).
      - **White PC tower** on the East-wall (pillar-side) end of the desk, glowing subtly with **warm amber 2700K interior lighting** (no harsh cold blue RGB).
      - **Dual stacked monitors** centered on a black VESA pole (wide lower monitor, smaller angled upper monitor), matte black desk mat, warm-amber backlit keyboard, boom mic arm and red-lid shaker bottle on the doorway-side end of the desk, plus a tiny terracotta succulent on the corner.
      - **Grey woven-fabric ergonomic gaming chair** (Secretlab Titan style with black head pillow) tucked at the desk.
      - Soft **warm 2700K LED strip glow** behind the back edge of the oak desk washing up the plaster wall.
      - **Wall above the desk:** Two staggered **floating natural oak shelves** with subtle 2700K under-shelf LED strips, curated hardcover books, matte ceramic vases, a **cascading Golden Pothos** on the upper shelf, and a **compact mini Snake Plant** on the lower shelf. Beside the shelves (aligned cleanly to their baseline): one oak-framed warm minimalist botanical print.

### STEP 3: UNIFIED LIGHTING & PHOTOGRAPHIC STYLE (ALL 5 IMAGES)
- **Strict 2700K Warm Evening Atmosphere:** Every single light source in the room (both overhead perforated drum pendants casting warm circular halos on the ceiling, brushed-brass picture light, bedside opal globe lamp, TV rear bias backglow, under-shelf LEDs, desk back-edge LED, Monstera corner uplight, PC amber glow, and warm hallway spill) MUST be cohesive **2700K warm white**.
- **Camera & Realism:** Shot on a 24mm architectural lens (no extreme fisheye distortion), natural vertical lines, authentic smartphone/mirrorless interior photography grain, realistic shadows, realistic carpet pile and fabric creases, lived-in yet impeccably styled.

### STEP 4: GENERATE ALL 5 CAMERA ANGLES
Generate 5 separate high-resolution images saved into `renders/` with these exact camera viewpoints and reference inputs:

1. **`renders/view_1_doorway_wide.png`** *(Pass `IMG_20261201_171350.jpg` + optional 3D doorway screenshot)*
   - **Camera:** Standing just inside the open South-West doorway looking straight North down the length of the room toward the night balcony window (exact perspective of `IMG_20261201_171350.jpg`).
   - **Must show:** Fully-open white door edge + oak chest of drawers (with framed warm arch art above & Pothos) + tall 2-section charcoal/white wardrobe along the LEFT wall; floor-to-ceiling night window with taupe curtains, ivory sheers, and uplit corner Monstera straight ahead; bed projecting from the RIGHT wall with dark walnut headboard, layered cream/terracotta/oatmeal bedding, anchored rug, oversized warm landscape canvas + 2700K brass picture light above bed, oak nightstand + opal globe lamp + floating shelf with cascading vine, tilted white standing mirror, tripod snake plant (NO red/black chair!), structural pillar with stacked black-framed diptych, and foreground-right edge of the oak desk & grey chair. Both perforated drum pendants glowing warmly overhead.

2. **`renders/view_2_bed_to_desk.png`** *(Pass `IMG_20261201_171406.jpg` + optional 3D bed-to-desk screenshot)*
   - **Camera:** Standing near the North-East bed/window corner looking South-Southeast across the bed toward the PC desk and open doorway (exact perspective of `IMG_20261201_171406.jpg`).
   - **Must show:** Layered bed (dark charcoal duvet, cream Euro shams, terracotta lumbar pillow, oatmeal throw) in bottom-left foreground; along the LEFT wall going back: walnut headboard, oak nightstand with glowing opal globe lamp & floating oak shelf with cascading vine above, tilted white standing mirror, tall tripod snake plant (NO red/black chair!), protruding structural pillar with stacked monochrome diptych, and right-wall floating oak shelf; straight ahead on the BACK wall: oak/ALEX dual-monitor PC desk with grey fabric chair, warm 2700K desk back-edge glow, white PC tower with warm amber glow on the left corner of the desk, staggered floating oak shelves above with under-shelf 2700K LEDs, books, ceramics, cascading Pothos & mini snake plant; to the RIGHT of the desk: fully-open bedroom doorway revealing warm hallway; on the far RIGHT edge: dark charcoal side of the tall wardrobe. Both perforated drum pendants glowing overhead.

3. **`renders/view_3_tv_radiator_wardrobe.png`** *(Pass `IMG_20261201_171357.jpg` + optional 3D TV-wall screenshot)*
   - **Camera:** Standing beside/on the bed looking West-Northwest toward the TV wall, slatted radiator cover, two-section wardrobe, and window corner (exact perspective of `IMG_20261201_171357.jpg`).
   - **Must show:** Corner of the charcoal bed + oatmeal woven throw + plush area rug in bottom-right foreground; tall **TWO-SECTION** wardrobe (charcoal frame, white fronts: upper door + 3 drawers on left section, full-height door + bottom kick panel on right section) on the LEFT; center of the West wall: wall-mounted 55" black OLED TV with a rich, soft **warm 2700K backglow halo** on the plaster wall behind it, wall-mounted black soundbar directly below, crisp white cable trunking (zero messy wires!), and a **white vertical-slatted radiator cover with a natural oak top shelf** directly below the soundbar (styled with a stoneware trailing ivy planter on the window side and ceramic vase on the wardrobe side); on the RIGHT: floor-to-ceiling night window with taupe curtains + ivory sheers, and the woven-basket Monstera glowing gently from its warm 2700K corner uplight. Perforated drum pendant glowing overhead.

4. **`renders/view_4_bed_art_wall_straight.png`** *(Pass `IMG_20261201_171350.jpg` + `IMG_20261201_171406.jpg` + 3D `Art & Bed Wall` screenshot)*
   - **Camera:** Positioned against the West TV wall looking straight East across the bed at the entire East feature wall (head-on interior editorial composition).
   - **Must show:** Far-left edge showing the North window with taupe curtains & ivory sheers; center-left: full double bed jutting toward camera with walnut storage headboard flat against the East wall, dark charcoal duvet, cream Euro shams, terracotta lumbar pillow, oatmeal foot throw, and anchored geometric area rug; centered above the headboard: oversized 1.06m × 0.70m warm abstract landscape canvas in slim oak frame illuminated from above by a brushed-brass 2700K picture light; to the right of the bed: oak 2-drawer nightstand with glowing frosted opal globe lamp and floating oak shelf directly above it with under-shelf 2700K LED, books, vase, and lush cascading trailing vine draping down; to the right of the nightstand: tilted white full-length standing mirror (reflecting the warm TV wall glow), tall Snake Plant on an oak tripod stand, and the protruding white structural pillar with stacked black-framed monochrome diptych on the far right. Perforated drum pendant centered above in 2700K light.

5. **`renders/view_5_desk_shelves_entry.png`** *(Pass `IMG_20261201_171406.jpg` + 3D `Desk & Shelves` screenshot)*
   - **Camera:** Standing near the middle of the room (by the wardrobe/bedside) looking South-Southeast toward the PC desk, staggered floating oak shelves, structural pillar, and open doorway.
   - **Must show:** Full natural-oak butcher-block desk on white IKEA ALEX drawer units, dual stacked monitors, boom mic arm, warm-backlit keyboard, red-lid shaker bottle on the right/doorway end, white PC tower with warm amber internal glow on the left/pillar end, grey fabric Secretlab-style ergonomic chair, warm 2700K rear desk edge LED washing up the wall; directly above the desk: two staggered floating oak shelves with 2700K under-shelf LEDs, hardcover books, matte ceramic vases, cascading Golden Pothos on the upper shelf, mini Snake Plant on the lower shelf, plus an oak-framed warm botanical print aligned beside the shelves; on the LEFT (East wall): protruding pillar with stacked monochrome diptych + right-wall floating oak shelf with books, terracotta succulent & under-shelf LED; on the RIGHT (South-West corner): fully-open white paneled door swung against the West wall beside the oak chest of drawers (with framed warm arch print above & Pothos on top) and open doorway into a warm hallway. Perforated drum pendant glowing overhead.

### STEP 5: MANDATORY VISUAL QA & AUTO-CORRECTION
After generating all 5 images, open and inspect EVERY SINGLE rendered image carefully against this checklist. If ANY image fails even one check, regenerate ONLY the failing image(s) with explicit correction instructions until all 5 pass:
- [ ] **TV Position Check:** Is the TV strictly on the WEST wall directly opposite the bed (between the 2-section wardrobe and the window) — NEVER on the window wall, NEVER next to the bed headboard?
- [ ] **Bed Orientation Check:** Is the bed headboard flat against the EAST wall (NOT against the window wall, NOT facing the doorway)?
- [ ] **Wardrobe Check:** Does the wardrobe clearly have TWO sections (not three), charcoal sides and white fronts, located on the WEST wall between the chest of drawers and the TV?
- [ ] **Chair Removal Check:** Is the old red-and-black gaming chair 100% GONE, replaced by clean floor space + the tripod Snake Plant between the standing mirror and pillar?
- [ ] **Mirror & Bedside Shelf Check:** Is the mirror floor-standing/tilted, and is there a floating oak shelf with a cascading vine plant directly above the oak bedside drawers?
- [ ] **Radiator Cover & Cables Check:** Does the radiator have a white slatted cover with an oak top, and are messy TV wires completely hidden?
- [ ] **Lighting Check:** Is the entire room unified in cozy 2700K warm lighting (no daylight, no harsh cold blue/purple RGB)?

### STEP 6: DELIVERABLE
Once all 5 renders pass QA, create a clean local `renders/gallery.html` page displaying all 5 views in a dark, warm-toned architectural presentation grid with labels and click-to-zoom lightbox so I can review every angle easily.
```