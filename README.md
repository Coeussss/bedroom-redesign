# Bedroom Redesign — Master Project

Unified workspace for Robbie's 2700K warm evening bedroom redesign (**Bedroom 2: 2.81 m × 4.87 m × 2.50 m**), combining an HD true-to-scale 3D walkthrough, 21-item UK shopping storefront with 1-click basket builder, printable weekend install & 2D mm clearance guide, parametric SolidCraft CAD, photorealistic 7-view renders, and a 9.5/10 Feng Shui audit.

## Quick Launch (Live on GitHub Pages)

- **Master Project Hub:** https://coeussss.github.io/bedroom-redesign/ (`index.html`)
- **Interactive HD 3D Space:** https://coeussss.github.io/bedroom-redesign/3d-space/ (`3d-space/index.html`)
- **Smart Shopping List & 1-Click Basket Builder (£794.34):** https://coeussss.github.io/bedroom-redesign/shop/ (`shop/index.html`)
- **Printable Weekend Install & 2D Clearance Guide:** https://coeussss.github.io/bedroom-redesign/install-guide/ (`install-guide/index.html`)
- **True-to-Scale 7-View Render & CAD Gallery:** https://coeussss.github.io/bedroom-redesign/renders/renders/gallery.html (`renders/renders/gallery.html`)
- **Feng Shui Audit (9.5/10):** https://coeussss.github.io/bedroom-redesign/feng-shui/ (`feng-shui/index.html` & `FENG_SHUI_AUDIT.md`)

## Project Structure

- `AGENTS.md` / `CLAUDE.md` / `PROJECT_CONTEXT.md` — Ground-truth specs for AI agents and collaborators
- `3d-space/index.html` — Three.js HD true-to-scale walkthrough (`2.81 × 4.87 × 2.50 m`, PBR lighting, Feng Shui & Scale toggles, mobile HUD, deep-linked `?focus=item-N` pins)
- `shop/` — Smart List storefront (`index.html`), canonical product thumbnails (`images_web/`), moodboard, and structured `data/catalog.json`
- `install-guide/index.html` — A4-printable build guide with true-scale 2D clearance SVG, exact wall mounting heights, Bedtime Yin wiring map, and interactive 5-phase checklist
- `cad/` — Native parametric SolidCraft CAD (`bedroom_redesign.sc`, `bedroom_redesign.step`, `build_bedroom.json`, renders & floor-plan guide — verified **0 / 71 solid body interferences**)
- `art/` — Calm impasto above-bed painting *Warm Horizon* (`hero_artwork.jpg` + print-ready `hero_artwork_print_100x75cm.jpg`, `5906 × 4429 px` 4:3)
- `renders/renders/` — All 5 refreshed evening renders (`view_1`–`view_5` `.jpg`) + 2 Feng Shui Bedtime Yin renders + `gallery.html`
- `scripts/check_prices.py` & `.github/workflows/check-prices.yml` — Zero-dependency UK product URL, stock & price checker (runs weekly Mondays)

## Key Numbers

- **Room Scale (Floor Plan Locked):** `2810 × 4870 × 2500 mm` (`9'3" × 16'0"`), UK King bed (`150 × 200 cm`), 55" OLED TV (`121.8 × 68.5 cm`), `175 cm` oak desk on 2× IKEA ALEX 5-drawer units (`36 × 58 × 70 cm`)
- **Live UK Checkout Total:** **£794.34** across 21 items & 7 UK retailers (**£705.66 under £1,500 budget**) — includes verified 160×213 cm Nora/Tatum ivory rug (£178.99) and 100×75 cm oak-framed *Warm Horizon* canvas print (£55.00, MYPICTURE UK)
- **Feng Shui Score:** **9.5 / 10** (all 5 audit upgrades implemented)
- **Privacy Note:** Personal room photos and archived `art-canvas/` / `v1`–`v3` drafts are excluded from this public repo and kept locally in gitignored `local-private/`.
