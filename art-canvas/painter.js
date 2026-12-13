// ============================================================================
// Mixed-Media Gallery Painter Engine (Option B Style)
// Renders painterly Pint of Cider, Cooking (Cast-Iron Skillet, Flame & Damascus
// Chef's Knife), unified canvas weave, gallery-wrap bleed, and print export.
// ============================================================================

(function (global) {
  'use strict';

  // Deterministic PRNG (Mulberry32) so brushstrokes stay rock-steady across frames
  function createRng(seed) {
    let a = (seed >>> 0) || 1;
    return function () {
      a |= 0;
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function lerp(a, b, t) {
    return a + (b - a) * t;
  }

  // Expressive acrylic dry-brush slash (palette-knife / bristle texture)
  function drawDryBrushSlash(ctx, x1, y1, x2, y2, width, color, alpha, rng, bristles) {
    const count = bristles || 22;
    const dx = x2 - x1;
    const dy = y2 - y1;
    const len = Math.hypot(dx, dy) || 1;
    const nx = -dy / len;
    const ny = dx / len;

    ctx.save();
    ctx.strokeStyle = color;
    ctx.lineCap = 'round';
    for (let i = 0; i < count; i++) {
      const spread = (rng() - 0.5) * width;
      const startTrim = rng() * 0.18;
      const endTrim = 1 - rng() * 0.18;
      const sx = x1 + dx * startTrim + nx * spread;
      const sy = y1 + dy * startTrim + ny * spread;
      const ex = x1 + dx * endTrim + nx * (spread + (rng() - 0.5) * width * 0.2);
      const ey = y1 + dy * endTrim + ny * (spread + (rng() - 0.5) * width * 0.2);
      const mx = (sx + ex) * 0.5 + nx * (rng() - 0.5) * width * 0.14;
      const my = (sy + ey) * 0.5 + ny * (rng() - 0.5) * width * 0.14;

      ctx.globalAlpha = alpha * (0.22 + rng() * 0.65);
      ctx.lineWidth = Math.max(0.7, (width / count) * (0.9 + rng() * 2.2));
      ctx.beginPath();
      ctx.moveTo(sx, sy);
      ctx.quadraticCurveTo(mx, my, ex, ey);
      ctx.stroke();
    }
    ctx.restore();
  }

  // Organic acrylic splatter burst + subtle gravity drips
  function drawPaintSplatters(ctx, cx, cy, radius, colors, count, rng, grit) {
    if (grit <= 0.01) return;
    const total = Math.round(count * grit);
    ctx.save();
    for (let i = 0; i < total; i++) {
      const ang = rng() * Math.PI * 2;
      const dist = radius * (0.35 + Math.pow(rng(), 0.7) * 0.95);
      const px = cx + Math.cos(ang) * dist;
      const py = cy + Math.sin(ang) * dist;
      const r = 0.7 + Math.pow(rng(), 2.2) * 3.8 * grit;
      const col = colors[Math.floor(rng() * colors.length)];
      ctx.fillStyle = col;
      ctx.globalAlpha = 0.35 + rng() * 0.6;
      ctx.beginPath();
      ctx.ellipse(px, py, r, r * (0.7 + rng() * 0.65), rng() * Math.PI, 0, Math.PI * 2);
      ctx.fill();

      // Occasional tiny vertical paint drip (signature Option B touch)
      if (rng() < 0.085 && r > 1.6) {
        const dripLen = 10 + rng() * 26 * grit;
        ctx.strokeStyle = col;
        ctx.lineWidth = r * 0.75;
        ctx.lineCap = 'round';
        ctx.globalAlpha = 0.25 + rng() * 0.35;
        ctx.beginPath();
        ctx.moveTo(px, py);
        ctx.lineTo(px + (rng() - 0.5) * 1.4, py + dripLen);
        ctx.stroke();
      }
    }
    ctx.restore();
  }

  // Double-pass expressive hand-inked outline matching Option B's graphic brush-pen lines
  function strokeHandInk(ctx, pathFn, width, color, alpha) {
    ctx.save();
    ctx.lineJoin = 'round';
    ctx.lineCap = 'round';
    ctx.strokeStyle = color || '#0D1216';
    ctx.globalAlpha = alpha !== undefined ? alpha : 0.96;
    ctx.lineWidth = width;
    ctx.beginPath();
    pathFn(ctx);
    ctx.stroke();

    // Subtle secondary offset ink pass for organic painted weight
    ctx.translate(0.55, 0.45);
    ctx.globalAlpha = (alpha !== undefined ? alpha : 0.96) * 0.42;
    ctx.lineWidth = width * 0.62;
    ctx.beginPath();
    pathFn(ctx);
    ctx.stroke();
    ctx.restore();
  }

  // ============================================================================
  // LAYER 1: PINT OF CIDER (Classic British Nonic Pint Glass + Optional Apple)
  // Local space: centered at (0, 0), glass roughly x[-48..48], y[-88..90]
  // ============================================================================
  const CIDER_PALETTES = {
    golden: {
      deep: '#5C2204',
      mid: '#C7660C',
      bright: '#F2A922',
      glow: '#FFE578',
      highlight: '#FFF6C4',
      foamTop: '#FFFBF0',
      foamShadow: '#E5CFA2',
      washA: '#D98E24',
      washB: '#F5D58E',
      cloudy: 0.0,
    },
    scrumpy: {
      deep: '#6E3409',
      mid: '#C97E1B',
      bright: '#EBB746',
      glow: '#FAD97F',
      highlight: '#FFF5CC',
      foamTop: '#FCF6E6',
      foamShadow: '#DEC594',
      washA: '#C7882A',
      washB: '#F0D590',
      cloudy: 0.32,
    },
    berry: {
      deep: '#3D0719',
      mid: '#8F1638',
      bright: '#CF2F4B',
      glow: '#FF7589',
      highlight: '#FFD1D8',
      foamTop: '#FFF1F3',
      foamShadow: '#E3B4BC',
      washA: '#B82342',
      washB: '#F5A4B0',
      cloudy: 0.06,
    },
  };

  function defineNonicGlassPath(ctx, shrink) {
    const s = shrink || 0;
    const topY = -80 + s;
    const botY = 82 - s;
    const topW = 43 - s;
    const bulgeY = -44;
    const bulgeW = 47.5 - s;
    const neckY = -20;
    const neckW = 42.5 - s;
    const botW = 30.5 - s;

    ctx.moveTo(-topW, topY);
    // Left side: smooth nonic pub pint bulge then straight tapered body
    ctx.bezierCurveTo(-topW - 2.5, -67, -bulgeW, -56, -bulgeW, bulgeY);
    ctx.bezierCurveTo(-bulgeW, -32, -neckW - 1.5, -26, -neckW, neckY);
    ctx.lineTo(-botW, botY);
    // Curved bottom base
    ctx.quadraticCurveTo(0, botY + 11 - s * 0.4, botW, botY);
    // Right side back up
    ctx.lineTo(neckW, neckY);
    ctx.bezierCurveTo(neckW + 1.5, -26, bulgeW, -32, bulgeW, bulgeY);
    ctx.bezierCurveTo(bulgeW, -56, topW + 2.5, -67, topW, topY);
    // Top outer lip back curve
    ctx.quadraticCurveTo(0, topY + 9, -topW, topY);
    ctx.closePath();
  }

  function drawOrchardApple(ctx, x, y, r, rng) {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(0.14);

    // Subtle cast shadow under apple
    ctx.fillStyle = 'rgba(8, 12, 16, 0.55)';
    ctx.beginPath();
    ctx.ellipse(2, r * 0.92, r * 1.05, r * 0.34, 0, 0, Math.PI * 2);
    ctx.fill();

    // Apple silhouette
    const applePath = (c) => {
      c.moveTo(0, -r * 0.72);
      c.bezierCurveTo(r * 0.55, -r * 1.15, r * 1.22, -r * 0.45, r * 1.0, r * 0.35);
      c.bezierCurveTo(r * 0.85, r * 0.98, r * 0.28, r * 1.05, 0, r * 0.88);
      c.bezierCurveTo(-r * 0.28, r * 1.05, -r * 0.85, r * 0.98, -r * 1.0, r * 0.35);
      c.bezierCurveTo(-r * 1.22, -r * 0.45, -r * 0.55, -r * 1.15, 0, -r * 0.72);
      c.closePath();
    };

    const g = ctx.createRadialGradient(-r * 0.35, -r * 0.3, r * 0.12, 0, 0, r * 1.2);
    g.addColorStop(0, '#F5C445');
    g.addColorStop(0.32, '#D94426');
    g.addColorStop(0.75, '#9A1D1B');
    g.addColorStop(1, '#470D11');

    ctx.fillStyle = g;
    ctx.beginPath();
    applePath(ctx);
    ctx.fill();

    // Painterly acrylic brush dabs inside apple
    ctx.save();
    ctx.beginPath();
    applePath(ctx);
    ctx.clip();
    for (let i = 0; i < 14; i++) {
      ctx.fillStyle = i % 2 === 0 ? 'rgba(255, 214, 92, 0.26)' : 'rgba(180, 26, 26, 0.28)';
      ctx.beginPath();
      ctx.ellipse(
        (rng() - 0.55) * r * 1.3,
        (rng() - 0.5) * r * 1.3,
        r * (0.2 + rng() * 0.28),
        r * (0.09 + rng() * 0.14),
        rng() * Math.PI,
        0,
        Math.PI * 2
      );
      ctx.fill();
    }
    // Crisp impasto white-gold specular glint
    ctx.fillStyle = 'rgba(255, 250, 232, 0.9)';
    ctx.beginPath();
    ctx.ellipse(-r * 0.42, -r * 0.26, r * 0.16, r * 0.32, -0.35, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    strokeHandInk(ctx, applePath, 2.6, '#0E1216', 0.96);

    // Stem
    ctx.strokeStyle = '#3D2310';
    ctx.lineWidth = 3.2;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(0, -r * 0.72);
    ctx.quadraticCurveTo(r * 0.08, -r * 1.22, r * 0.26, -r * 1.32);
    ctx.stroke();

    // Crisp emerald cider leaf
    const leafPath = (c) => {
      c.moveTo(r * 0.1, -r * 0.95);
      c.quadraticCurveTo(r * 0.65, -r * 1.48, r * 1.15, -r * 1.05);
      c.quadraticCurveTo(r * 0.65, -r * 0.68, r * 0.1, -r * 0.95);
      c.closePath();
    };
    const lg = ctx.createLinearGradient(0, -r * 1.3, r * 1.1, -r * 0.8);
    lg.addColorStop(0, '#8CE068');
    lg.addColorStop(0.55, '#3E8A42');
    lg.addColorStop(1, '#1E4C29');
    ctx.fillStyle = lg;
    ctx.beginPath();
    leafPath(ctx);
    ctx.fill();
    strokeHandInk(ctx, leafPath, 1.9, '#0E1216', 0.92);

    ctx.restore();
  }

  function drawPintOfCider(ctx, opts) {
    if (!opts.visible) return;
    const rng = createRng((opts.seed || 707) + 101);
    const pal = CIDER_PALETTES[opts.style || 'golden'] || CIDER_PALETTES.golden;
    const grit = opts.grit !== undefined ? opts.grit : 1.0;
    const splash = opts.splash !== undefined ? opts.splash : 0.85;
    const fizz = opts.fizz !== undefined ? opts.fizz : 1.0;

    ctx.save();
    ctx.translate(opts.x, opts.y);
    ctx.rotate(((opts.rotation || 0) * Math.PI) / 180);
    ctx.scale(opts.scale || 1, opts.scale || 1);

    // 1) Mixed-media painterly backdrop aura & diagonal palette-knife strokes
    if (splash > 0.02) {
      const glow = ctx.createRadialGradient(0, 6, 12, 0, 6, 118);
      glow.addColorStop(0, 'rgba(242, 169, 34, ' + (0.28 * splash).toFixed(3) + ')');
      glow.addColorStop(0.55, 'rgba(184, 102, 18, ' + (0.14 * splash).toFixed(3) + ')');
      glow.addColorStop(1, 'rgba(20, 26, 31, 0)');
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(0, 6, 118, 0, Math.PI * 2);
      ctx.fill();

      drawDryBrushSlash(ctx, -78, 52, 74, -44, 34, pal.washA, 0.34 * splash, rng, 20);
      drawDryBrushSlash(ctx, -64, 16, 68, -68, 22, pal.washB, 0.22 * splash, rng, 14);
      drawDryBrushSlash(ctx, -56, 78, 72, 46, 20, '#F5F0E3', 0.16 * splash, rng, 12);
    }

    // 2) Grounded dark painterly shadow beneath glass
    ctx.save();
    const sh = ctx.createRadialGradient(2, 91, 4, 2, 91, 56);
    sh.addColorStop(0, 'rgba(6, 9, 12, 0.78)');
    sh.addColorStop(0.65, 'rgba(6, 9, 12, 0.36)');
    sh.addColorStop(1, 'rgba(6, 9, 12, 0)');
    ctx.fillStyle = sh;
    ctx.beginPath();
    ctx.ellipse(2, 91, 54, 15, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    // 3) Back glass dark translucent tint
    ctx.save();
    ctx.beginPath();
    defineNonicGlassPath(ctx, 0);
    const backGlass = ctx.createLinearGradient(-46, -80, 46, 82);
    backGlass.addColorStop(0, 'rgba(235, 244, 248, 0.22)');
    backGlass.addColorStop(0.5, 'rgba(32, 42, 48, 0.52)');
    backGlass.addColorStop(1, 'rgba(245, 232, 198, 0.25)');
    ctx.fillStyle = backGlass;
    ctx.fill();

    // Clip to inner glass silhouette for liquid, brushwork, bubbles & foam
    ctx.beginPath();
    defineNonicGlassPath(ctx, 2.5);
    ctx.clip();

    // 4) Rich Golden-Amber Cider Liquid (fills up to y = -63)
    const liquidTopY = -63;
    const liqGrad = ctx.createLinearGradient(-44, liquidTopY, 44, 72);
    liqGrad.addColorStop(0, pal.deep);
    liqGrad.addColorStop(0.22, pal.mid);
    liqGrad.addColorStop(0.46, pal.bright);
    liqGrad.addColorStop(0.62, pal.glow);
    liqGrad.addColorStop(0.84, pal.mid);
    liqGrad.addColorStop(1, pal.deep);

    ctx.fillStyle = liqGrad;
    ctx.fillRect(-52, liquidTopY, 104, 158);

    // Warm internal luminous core (backlit pub glow)
    const coreGlow = ctx.createRadialGradient(-4, -10, 4, -2, -4, 52);
    coreGlow.addColorStop(0, pal.highlight);
    coreGlow.addColorStop(0.42, pal.glow);
    coreGlow.addColorStop(1, 'rgba(242, 169, 34, 0)');
    ctx.globalAlpha = 0.65;
    ctx.fillStyle = coreGlow;
    ctx.fillRect(-52, liquidTopY, 104, 150);
    ctx.globalAlpha = 1;

    // Optional cloudy scrumpy haze
    if (pal.cloudy > 0) {
      const haze = ctx.createLinearGradient(0, liquidTopY, 0, 74);
      haze.addColorStop(0, 'rgba(255, 238, 185, ' + pal.cloudy + ')');
      haze.addColorStop(1, 'rgba(180, 112, 26, ' + (pal.cloudy * 0.7) + ')');
      ctx.fillStyle = haze;
      ctx.fillRect(-52, liquidTopY, 104, 145);
    }

    // Expressive angled acrylic brushstrokes inside cider liquid
    for (let i = 0; i < 36; i++) {
      const bx = (rng() - 0.5) * 82;
      const by = lerp(liquidTopY + 10, 68, rng());
      const bw = 10 + rng() * 24;
      const bh = 2.5 + rng() * 5.5;
      ctx.fillStyle = rng() < 0.5 ? pal.glow : pal.deep;
      ctx.globalAlpha = 0.08 + rng() * 0.14;
      ctx.beginPath();
      ctx.ellipse(bx, by, bw, bh, -0.35 + (rng() - 0.5) * 0.3, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;

    // Thick heavy glass base refraction (y = 66..92)
    const baseGrad = ctx.createLinearGradient(0, 62, 0, 92);
    baseGrad.addColorStop(0, 'rgba(92, 34, 4, 0.25)');
    baseGrad.addColorStop(0.32, 'rgba(255, 236, 170, 0.72)');
    baseGrad.addColorStop(0.58, 'rgba(34, 44, 52, 0.78)');
    baseGrad.addColorStop(0.82, 'rgba(240, 188, 92, 0.65)');
    baseGrad.addColorStop(1, 'rgba(18, 24, 28, 0.92)');
    ctx.fillStyle = baseGrad;
    ctx.beginPath();
    ctx.moveTo(-36, 65);
    ctx.quadraticCurveTo(0, 75, 36, 65);
    ctx.lineTo(36, 94);
    ctx.lineTo(-36, 94);
    ctx.closePath();
    ctx.fill();

    // Base caustic golden prism highlight
    ctx.strokeStyle = 'rgba(255, 246, 205, 0.85)';
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(-24, 72);
    ctx.quadraticCurveTo(0, 81, 24, 72);
    ctx.stroke();

    // 5) Crisp sparkling cider effervescence (rising bubble streams)
    const bubbleCount = Math.round(72 * fizz);
    for (let i = 0; i < bubbleCount; i++) {
      // Cluster bubbles into realistic rising streams from center-base
      const stream = Math.floor(rng() * 5);
      const streamX = (stream - 2) * 13 + (rng() - 0.5) * 8;
      const t = rng(); // 0 bottom -> 1 top
      const by = lerp(63, liquidTopY + 5, t);
      const bx = streamX * (0.65 + t * 0.55) + Math.sin(t * 9 + stream) * 2.5;
      const br = 0.75 + Math.pow(rng(), 2) * 2.4;

      ctx.fillStyle = 'rgba(255, 250, 224, ' + (0.45 + rng() * 0.5).toFixed(2) + ')';
      ctx.beginPath();
      ctx.arc(bx, by, br, 0, Math.PI * 2);
      ctx.fill();

      if (br > 1.7) {
        ctx.strokeStyle = 'rgba(255, 255, 245, 0.75)';
        ctx.lineWidth = 0.65;
        ctx.stroke();
      }
    }

    // 6) Crisp Cider Foam Collar (delicate thin frothy cider fizz, NOT thick stout head)
    // Underside foam shadow
    ctx.fillStyle = pal.foamShadow;
    ctx.beginPath();
    ctx.moveTo(-48, liquidTopY + 1);
    for (let x = -46; x <= 46; x += 6) {
      const wobble = Math.sin(x * 0.23) * 2.2 + (rng() - 0.5) * 2.8;
      ctx.lineTo(x, liquidTopY + 4.5 + wobble);
    }
    ctx.lineTo(48, liquidTopY - 8);
    ctx.lineTo(-48, liquidTopY - 8);
    ctx.closePath();
    ctx.fill();

    // Crisp creamy-white bubbly cider fizz collar
    const foamGrad = ctx.createLinearGradient(0, liquidTopY - 12, 0, liquidTopY + 5);
    foamGrad.addColorStop(0, pal.foamTop);
    foamGrad.addColorStop(0.7, '#F9EED6');
    foamGrad.addColorStop(1, pal.foamShadow);
    ctx.fillStyle = foamGrad;
    ctx.beginPath();
    ctx.ellipse(0, liquidTopY - 4.5, 45, 8.2, 0, 0, Math.PI * 2);
    ctx.fill();

    // Frothy bubble clusters along foam rim
    for (let i = 0; i < 38; i++) {
      const fx = (rng() - 0.5) * 84;
      const fy = liquidTopY - 4 + (rng() - 0.5) * 8.5;
      const fr = 1.2 + rng() * 3.1;
      ctx.fillStyle = rng() < 0.68 ? '#FFFDF6' : pal.foamShadow;
      ctx.globalAlpha = 0.65 + rng() * 0.35;
      ctx.beginPath();
      ctx.arc(fx, fy, fr, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;

    // 7) Bold painted glass interior rim reflections & impasto specular bars
    // Left bright painterly curved highlight bar (signature mixed-media style)
    ctx.save();
    ctx.strokeStyle = 'rgba(255, 253, 245, 0.88)';
    ctx.lineCap = 'round';
    ctx.lineWidth = 6.2;
    ctx.beginPath();
    ctx.moveTo(-34, -56);
    ctx.bezierCurveTo(-39, -45, -36, -24, -33, -10);
    ctx.lineTo(-24, 56);
    ctx.stroke();

    ctx.strokeStyle = 'rgba(255, 253, 245, 0.5)';
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(-25, -48);
    ctx.lineTo(-17, 46);
    ctx.stroke();

    // Right secondary cool-rim bounce highlight
    ctx.strokeStyle = 'rgba(218, 240, 248, 0.55)';
    ctx.lineWidth = 3.2;
    ctx.beginPath();
    ctx.moveTo(35, -54);
    ctx.bezierCurveTo(38, -42, 35, -24, 32, -8);
    ctx.lineTo(24, 52);
    ctx.stroke();

    // Dark side refraction edges (gives crisp 3D glass thickness)
    ctx.strokeStyle = 'rgba(28, 14, 4, 0.55)';
    ctx.lineWidth = 4.0;
    ctx.beginPath();
    ctx.moveTo(-43, -52);
    ctx.lineTo(-30, 72);
    ctx.moveTo(43, -52);
    ctx.lineTo(30, 72);
    ctx.stroke();
    ctx.restore();

    // End glass clip
    ctx.restore();

    // 8) Crisp Outer Glass Rim Ellipse (top drinking lip)
    ctx.save();
    ctx.strokeStyle = 'rgba(255, 252, 244, 0.85)';
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.ellipse(0, -79.5, 42.5, 6.2, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();

    // 9) Glistening Cold Condensation Droplets on outer glass
    const dropCount = Math.round(24 * fizz);
    for (let i = 0; i < dropCount; i++) {
      const t = rng();
      const dy = lerp(-52, 56, t);
      const halfW = lerp(41, 29, t);
      const dx = (rng() - 0.5) * 2 * halfW * 0.82;
      const dr = 1.2 + Math.pow(rng(), 1.8) * 2.9;

      // Subtle dark cast crescent under droplet
      ctx.fillStyle = 'rgba(32, 14, 2, 0.45)';
      ctx.beginPath();
      ctx.ellipse(dx + 0.6, dy + 1.1, dr * 0.9, dr * 1.15, 0, 0, Math.PI * 2);
      ctx.fill();

      // Translucent bead body
      ctx.fillStyle = 'rgba(255, 232, 155, 0.42)';
      ctx.beginPath();
      ctx.ellipse(dx, dy, dr * 0.85, dr * 1.1, 0, 0, Math.PI * 2);
      ctx.fill();

      // Crisp white pinpoint specular glint
      ctx.fillStyle = 'rgba(255, 255, 250, 0.95)';
      ctx.beginPath();
      ctx.arc(dx - dr * 0.25, dy - dr * 0.3, Math.max(0.55, dr * 0.34), 0, Math.PI * 2);
      ctx.fill();
    }

    // 10) Bold Hand-Inked Glass Contour (Option B comic/mural ink energy)
    strokeHandInk(ctx, (c) => defineNonicGlassPath(c, 0), 3.3, '#0D1216', 0.98);
    strokeHandInk(
      ctx,
      (c) => {
        c.ellipse(0, -79.5, 43, 6.5, 0, 0, Math.PI * 2);
      },
      2.3,
      '#0D1216',
      0.92
    );
    // Subtle dark ink accent curve marking thick glass base
    strokeHandInk(
      ctx,
      (c) => {
        c.moveTo(-29, 66);
        c.quadraticCurveTo(0, 75, 29, 66);
      },
      1.9,
      '#0D1216',
      0.75
    );

    // 11) Bright starburst rim glint on upper-left glass lip
    ctx.save();
    ctx.translate(-35, -75);
    ctx.strokeStyle = '#FFFDF5';
    ctx.lineWidth = 2.0;
    ctx.lineCap = 'round';
    for (let k = 0; k < 4; k++) {
      const a = (k * Math.PI) / 4;
      const rl = k % 2 === 0 ? 11 : 6;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * -rl, Math.sin(a) * -rl);
      ctx.lineTo(Math.cos(a) * rl, Math.sin(a) * rl);
      ctx.stroke();
    }
    ctx.fillStyle = '#FFFDF5';
    ctx.beginPath();
    ctx.arc(0, 0, 2.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    // 12) Optional Glossy Orchard Cider Apple tucked beside base
    if (opts.showApple) {
      drawOrchardApple(ctx, 41, 69, 21, rng);
    }

    // 13) Mixed-media acrylic splatters & paint drips
    drawPaintSplatters(
      ctx,
      0,
      4,
      82,
      [pal.glow, pal.bright, '#FFFDF5', pal.washA],
      34,
      rng,
      grit
    );

    ctx.restore();
  }

  // ============================================================================
  // LAYER 2: COOKING MOTIF (Damascus Chef's Knife + Cast-Iron Skillet + Flame)
  // Local space: centered at (0, 0), roughly x[-115..115], y[-95..95]
  // ============================================================================
  function drawDamascusKnife(ctx, rng) {
    ctx.save();

    // Blade silhouette (gyuto / French chef's knife running from handle (-96, 54) to razor tip (96, -58))
    // Drawn in horizontal knife space then rotated -31 deg for effortless precision!
    ctx.rotate(-0.54);

    const bladePath = (c) => {
      // Heel at x=-18, y=17; razor tip at x=108, y=-14
      c.moveTo(-20, -14); // top spine at bolster
      c.lineTo(66, -15);
      c.quadraticCurveTo(94, -15, 112, -8); // dramatic sweeping drop-point tip
      c.bezierCurveTo(92, 9, 44, 20, -18, 20); // classic belly curve to heel
      c.quadraticCurveTo(-22, 16, -20, 4);
      c.closePath();
    };

    // Metallic forged steel gradient
    const bg = ctx.createLinearGradient(-10, -18, 30, 24);
    bg.addColorStop(0, '#36444E');
    bg.addColorStop(0.26, '#8B9EA9');
    bg.addColorStop(0.46, '#E4ECF2');
    bg.addColorStop(0.64, '#6A7C88');
    bg.addColorStop(0.84, '#B9C7D0');
    bg.addColorStop(1, '#FBFDFE');

    ctx.save();
    ctx.beginPath();
    bladePath(ctx);
    ctx.fillStyle = bg;
    ctx.fill();
    ctx.clip();

    // Authentic Damascus layered steel wave striations along the blade
    ctx.strokeStyle = 'rgba(24, 34, 42, 0.34)';
    for (let row = -12; row <= 14; row += 3.6) {
      ctx.lineWidth = 1.0 + rng() * 0.7;
      ctx.beginPath();
      for (let x = -22; x <= 114; x += 6) {
        const wave = Math.sin(x * 0.095 + row * 0.65) * 3.1 + Math.cos(x * 0.21 - row) * 1.4;
        if (x === -22) ctx.moveTo(x, row + wave);
        else ctx.lineTo(x, row + wave);
      }
      ctx.stroke();
    }

    // Warm firelight reflection dancing across the lower steel blade
    const fireRef = ctx.createLinearGradient(0, -4, 48, 22);
    fireRef.addColorStop(0, 'rgba(255, 162, 46, 0.34)');
    fireRef.addColorStop(0.6, 'rgba(240, 88, 24, 0.16)');
    fireRef.addColorStop(1, 'rgba(255, 220, 120, 0)');
    ctx.fillStyle = fireRef;
    ctx.fillRect(-22, -16, 136, 40);

    // Gleaming razor cutting bevel edge
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.94)';
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(-17, 18.5);
    ctx.bezierCurveTo(44, 18.5, 90, 8, 110, -8);
    ctx.stroke();

    // Spine highlight
    ctx.strokeStyle = 'rgba(245, 250, 255, 0.65)';
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(-18, -12.8);
    ctx.lineTo(74, -13.5);
    ctx.stroke();
    ctx.restore();

    // Bold hand-inked blade contour
    strokeHandInk(ctx, bladePath, 2.8, '#0D1216', 0.98);

    // Polished warm brass bolster collar
    const bolsterPath = (c) => {
      c.moveTo(-28, -14);
      c.lineTo(-18, -14);
      c.lineTo(-18, 6);
      c.lineTo(-28, 5);
      c.closePath();
    };
    const bolGrad = ctx.createLinearGradient(-28, -14, -20, 6);
    bolGrad.addColorStop(0, '#FFF1B8');
    bolGrad.addColorStop(0.45, '#D49A35');
    bolGrad.addColorStop(1, '#5E380B');
    ctx.fillStyle = bolGrad;
    ctx.beginPath();
    bolsterPath(ctx);
    ctx.fill();
    strokeHandInk(ctx, bolsterPath, 2.4, '#0D1216', 0.96);

    // Ergonomic dark walnut wood handle with 3 gleaming brass rivets
    const handlePath = (c) => {
      c.moveTo(-28, -13.5);
      c.bezierCurveTo(-52, -14.5, -82, -13, -104, -15.5);
      c.quadraticCurveTo(-113, -15.5, -114, -5);
      c.quadraticCurveTo(-114, 6.5, -102, 7.5);
      c.bezierCurveTo(-80, 6, -54, 4.5, -28, 5);
      c.closePath();
    };
    const wg = ctx.createLinearGradient(-70, -16, -68, 9);
    wg.addColorStop(0, '#8A5229');
    wg.addColorStop(0.35, '#592E14');
    wg.addColorStop(0.75, '#33190B');
    wg.addColorStop(1, '#1A0C05');
    ctx.fillStyle = wg;
    ctx.beginPath();
    handlePath(ctx);
    ctx.fill();

    // Subtle woodgrain highlights
    ctx.save();
    ctx.beginPath();
    handlePath(ctx);
    ctx.clip();
    ctx.strokeStyle = 'rgba(218, 146, 78, 0.25)';
    ctx.lineWidth = 1.4;
    for (let y = -11; y <= 5; y += 3.5) {
      ctx.beginPath();
      ctx.moveTo(-112, y);
      ctx.bezierCurveTo(-82, y + 2, -55, y - 2, -28, y + 1);
      ctx.stroke();
    }
    ctx.restore();
    strokeHandInk(ctx, handlePath, 2.7, '#0D1216', 0.98);

    // Three polished brass handle rivets
    [-46, -71, -95].forEach((rx) => {
      const rg = ctx.createRadialGradient(rx - 1, -5.5, 0.5, rx, -4.5, 4);
      rg.addColorStop(0, '#FFF5C4');
      rg.addColorStop(0.55, '#D49A35');
      rg.addColorStop(1, '#5A360B');
      ctx.fillStyle = rg;
      ctx.beginPath();
      ctx.arc(rx, -4.5, 3.6, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = '#0D1216';
      ctx.lineWidth = 1.3;
      ctx.stroke();
    });

    // Razor tip sparkle
    ctx.save();
    ctx.translate(106, -9);
    ctx.strokeStyle = '#FFFFFF';
    ctx.lineWidth = 1.8;
    ctx.lineCap = 'round';
    for (let k = 0; k < 4; k++) {
      const a = (k * Math.PI) / 4;
      const rl = k % 2 === 0 ? 10 : 5;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * -rl, Math.sin(a) * -rl);
      ctx.lineTo(Math.cos(a) * rl, Math.sin(a) * rl);
      ctx.stroke();
    }
    ctx.restore();

    ctx.restore();
  }

  function drawCulinaryFlame(ctx, cx, cy, intensity, rng) {
    if (intensity <= 0.05) return;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(0.85 + intensity * 0.25, 0.8 + intensity * 0.35);

    // Warm radiant glow behind flames
    const fglow = ctx.createRadialGradient(0, -30, 8, 0, -28, 86);
    fglow.addColorStop(0, 'rgba(255, 168, 42, 0.42)');
    fglow.addColorStop(0.55, 'rgba(225, 58, 22, 0.2)');
    fglow.addColorStop(1, 'rgba(225, 58, 22, 0)');
    ctx.fillStyle = fglow;
    ctx.beginPath();
    ctx.arc(0, -28, 86, 0, Math.PI * 2);
    ctx.fill();

    // Layer 1: Outer dramatic crimson-orange curling flame tongues
    const outerFlame = (c) => {
      c.moveTo(-42, 6);
      c.bezierCurveTo(-56, -18, -42, -48, -22, -62);
      c.bezierCurveTo(-28, -44, -18, -34, -14, -42);
      c.bezierCurveTo(-18, -68, -2, -94, 16, -104); // hero high curling flame tongue!
      c.bezierCurveTo(6, -78, 22, -66, 26, -52);
      c.bezierCurveTo(36, -64, 52, -56, 46, -34);
      c.bezierCurveTo(56, -24, 52, -4, 38, 8);
      c.quadraticCurveTo(0, 18, -42, 6);
      c.closePath();
    };
    const og = ctx.createLinearGradient(0, 12, 8, -102);
    og.addColorStop(0, '#B81D13');
    og.addColorStop(0.42, '#E84917');
    og.addColorStop(0.85, '#F88A1E');
    og.addColorStop(1, '#FFD24C');
    ctx.fillStyle = og;
    ctx.beginPath();
    outerFlame(ctx);
    ctx.fill();
    strokeHandInk(ctx, outerFlame, 2.3, '#1B0B08', 0.85);

    // Layer 2: Mid vibrant orange-gold expressive flame body
    const midFlame = (c) => {
      c.moveTo(-30, 8);
      c.bezierCurveTo(-40, -14, -26, -38, -10, -48);
      c.bezierCurveTo(-10, -64, 4, -80, 12, -84);
      c.bezierCurveTo(6, -64, 22, -48, 22, -32);
      c.bezierCurveTo(34, -36, 38, -14, 28, 8);
      c.quadraticCurveTo(0, 15, -30, 8);
      c.closePath();
    };
    const mg = ctx.createLinearGradient(0, 12, 4, -84);
    mg.addColorStop(0, '#F5731B');
    mg.addColorStop(0.55, '#FFB72B');
    mg.addColorStop(1, '#FFF09E');
    ctx.fillStyle = mg;
    ctx.beginPath();
    midFlame(ctx);
    ctx.fill();

    // Layer 3: Incandescent cream-white hot core
    const coreFlame = (c) => {
      c.moveTo(-17, 7);
      c.bezierCurveTo(-22, -10, -10, -28, 2, -48);
      c.bezierCurveTo(10, -28, 22, -14, 16, 7);
      c.quadraticCurveTo(0, 12, -17, 7);
      c.closePath();
    };
    const cg = ctx.createLinearGradient(0, 10, 0, -48);
    cg.addColorStop(0, '#FFE47A');
    cg.addColorStop(0.65, '#FFF9DA');
    cg.addColorStop(1, '#FFFFFF');
    ctx.fillStyle = cg;
    ctx.beginPath();
    coreFlame(ctx);
    ctx.fill();

    // Rising glowing culinary embers / sparks
    const sparkCount = Math.round(18 * intensity);
    for (let i = 0; i < sparkCount; i++) {
      const sx = (rng() - 0.45) * 96;
      const sy = -36 - rng() * 82;
      const sr = 1.0 + rng() * 2.4;
      ctx.fillStyle = rng() < 0.55 ? '#FFF3B0' : '#FF7E26';
      ctx.globalAlpha = 0.55 + rng() * 0.45;
      ctx.beginPath();
      ctx.ellipse(sx, sy, sr * 0.7, sr * 1.45, (rng() - 0.5) * 0.6, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;
    ctx.restore();
  }

  function drawCastIronSkillet(ctx, cx, cy, rng) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(0.08);

    // Heavy iron handle extending left-downward
    const handlePath = (c) => {
      c.moveTo(-52, 2);
      c.lineTo(-108, 12);
      c.quadraticCurveTo(-118, 14, -118, 21);
      c.quadraticCurveTo(-118, 28, -106, 28);
      c.lineTo(-48, 18);
      c.closePath();
    };
    const hg = ctx.createLinearGradient(-118, 6, -48, 28);
    hg.addColorStop(0, '#505E69');
    hg.addColorStop(0.45, '#252E34');
    hg.addColorStop(1, '#11161A');
    ctx.fillStyle = hg;
    ctx.beginPath();
    handlePath(ctx);
    ctx.fill();
    strokeHandInk(ctx, handlePath, 2.8, '#090D10', 0.98);

    // Handle teardrop eyelet hole
    ctx.fillStyle = '#242E35';
    ctx.beginPath();
    ctx.ellipse(-104, 19.5, 7, 3.2, -0.1, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#0A0E12';
    ctx.lineWidth = 1.8;
    ctx.stroke();

    // Warm golden highlight line along top ridge of iron handle
    ctx.strokeStyle = 'rgba(245, 200, 125, 0.55)';
    ctx.lineWidth = 2.0;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(-108, 14);
    ctx.lineTo(-54, 4.5);
    ctx.stroke();

    // Outer cast-iron pan skirt/body (deep weighty curve)
    const bodyPath = (c) => {
      c.moveTo(-58, 2);
      c.bezierCurveTo(-56, 36, -32, 46, 0, 46);
      c.bezierCurveTo(32, 46, 56, 36, 58, 2);
      c.closePath();
    };
    const panGrad = ctx.createLinearGradient(-58, 4, 58, 46);
    panGrad.addColorStop(0, '#12171B');
    panGrad.addColorStop(0.24, '#3D4B55');
    panGrad.addColorStop(0.46, '#232B31');
    panGrad.addColorStop(0.74, '#4B3A2C'); // warm firelight bounce on iron!
    panGrad.addColorStop(1, '#13181C');
    ctx.fillStyle = panGrad;
    ctx.beginPath();
    bodyPath(ctx);
    ctx.fill();

    // Gritty cast-iron painted brush highlights on pan side
    ctx.save();
    ctx.beginPath();
    bodyPath(ctx);
    ctx.clip();
    for (let i = 0; i < 18; i++) {
      ctx.fillStyle = rng() < 0.5 ? 'rgba(255, 196, 110, 0.16)' : 'rgba(180, 200, 214, 0.12)';
      ctx.beginPath();
      ctx.ellipse(
        (rng() - 0.5) * 98,
        10 + rng() * 30,
        8 + rng() * 18,
        2 + rng() * 3.5,
        0.05,
        0,
        Math.PI * 2
      );
      ctx.fill();
    }
    ctx.restore();
    strokeHandInk(ctx, bodyPath, 3.1, '#090D10', 0.98);

    // Top oval pan rim + glowing hot seasoned interior
    const rimPath = (c) => {
      c.ellipse(0, 2, 59, 20, 0, 0, Math.PI * 2);
    };
    const rimGrad = ctx.createLinearGradient(-58, -16, 58, 22);
    rimGrad.addColorStop(0, '#72828E');
    rimGrad.addColorStop(0.3, '#262F36');
    rimGrad.addColorStop(0.55, '#F5BD63'); // bright firelit rim catchlight!
    rimGrad.addColorStop(0.85, '#3A464F');
    rimGrad.addColorStop(1, '#181E23');
    ctx.fillStyle = rimGrad;
    ctx.beginPath();
    rimPath(ctx);
    ctx.fill();
    strokeHandInk(ctx, rimPath, 2.8, '#090D10', 0.98);

    // Inner sizzling seasoned pan floor illuminated by firelight
    const innerGrad = ctx.createRadialGradient(0, 2, 4, 0, 2, 52);
    innerGrad.addColorStop(0, '#FFAE38');
    innerGrad.addColorStop(0.42, '#8F3E12');
    innerGrad.addColorStop(0.78, '#292221');
    innerGrad.addColorStop(1, '#12161A');
    ctx.fillStyle = innerGrad;
    ctx.beginPath();
    ctx.ellipse(0, 2.5, 51.5, 15.2, 0, 0, Math.PI * 2);
    ctx.fill();

    // Crisp impasto white-gold front rim edge glint
    ctx.strokeStyle = 'rgba(255, 240, 198, 0.85)';
    ctx.lineWidth = 2.4;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.ellipse(0, 2, 56, 18.2, 0, 0.25, 1.35);
    ctx.stroke();

    // Little front helper tab on right side of cast-iron skillet
    ctx.fillStyle = '#2B353C';
    ctx.beginPath();
    ctx.ellipse(61, 3, 7, 5, 0.1, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#090D10';
    ctx.lineWidth = 2.2;
    ctx.stroke();

    ctx.restore();
  }

  function drawRosemarySprig(ctx, x, y, rot) {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(rot || 0);

    // Woody herb stem
    ctx.strokeStyle = '#3B4D2B';
    ctx.lineWidth = 3.0;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(-30, 8);
    ctx.quadraticCurveTo(0, -2, 34, -8);
    ctx.stroke();

    // Crisp painted rosemary needles
    for (let i = 0; i < 11; i++) {
      const t = i / 10;
      const sx = lerp(-24, 30, t);
      const sy = lerp(6, -7, t);
      [-1, 1].forEach((side) => {
        const ang = -0.22 + side * (0.65 + (i % 2) * 0.15);
        const len = 12 + (1 - Math.abs(t - 0.45)) * 7;
        const ex = sx + Math.cos(ang) * len;
        const ey = sy + Math.sin(ang) * len;
        ctx.strokeStyle = '#0D1310';
        ctx.lineWidth = 4.2;
        ctx.beginPath();
        ctx.moveTo(sx, sy);
        ctx.lineTo(ex, ey);
        ctx.stroke();

        ctx.strokeStyle = side > 0 ? '#5FA654' : '#90CF6E';
        ctx.lineWidth = 2.4;
        ctx.beginPath();
        ctx.moveTo(sx, sy);
        ctx.lineTo(ex, ey);
        ctx.stroke();
      });
    }
    ctx.restore();
  }

  function drawCookingMotif(ctx, opts) {
    if (!opts.visible) return;
    const rng = createRng((opts.seed || 707) + 404);
    const grit = opts.grit !== undefined ? opts.grit : 1.0;
    const splash = opts.splash !== undefined ? opts.splash : 0.85;
    const flame = opts.flame !== undefined ? opts.flame : 1.0;
    const variant = opts.variant || 'skillet-knife';

    ctx.save();
    ctx.translate(opts.x, opts.y);
    ctx.rotate(((opts.rotation || 0) * Math.PI) / 180);
    ctx.scale(opts.scale || 1, opts.scale || 1);

    // 1) Expressive mixed-media painterly wash behind the cooking motif
    if (splash > 0.02) {
      const aura = ctx.createRadialGradient(4, -6, 10, 4, -6, 128);
      aura.addColorStop(0, 'rgba(244, 106, 27, ' + (0.28 * splash).toFixed(3) + ')');
      aura.addColorStop(0.5, 'rgba(210, 46, 26, ' + (0.14 * splash).toFixed(3) + ')');
      aura.addColorStop(1, 'rgba(20, 26, 31, 0)');
      ctx.fillStyle = aura;
      ctx.beginPath();
      ctx.arc(4, -6, 128, 0, Math.PI * 2);
      ctx.fill();

      drawDryBrushSlash(ctx, -96, 54, 92, -58, 36, '#E8531E', 0.30 * splash, rng, 20);
      drawDryBrushSlash(ctx, -78, -28, 86, 44, 24, '#F5B942', 0.24 * splash, rng, 15);
      drawDryBrushSlash(ctx, -60, 74, 84, 34, 18, '#F6F1E5', 0.14 * splash, rng, 10);
    }

    if (variant === 'crossed-knives') {
      // Bold culinary crest: Dramatic central flame framed by crossed Damascus chef's knives
      drawCulinaryFlame(ctx, 0, 26, flame * 1.08, rng);
      ctx.save();
      ctx.translate(-2, 6);
      drawDamascusKnife(ctx, rng);
      ctx.restore();
      ctx.save();
      ctx.translate(2, 6);
      ctx.scale(-1, 1);
      drawDamascusKnife(ctx, rng);
      ctx.restore();
      if (opts.showHerbs) {
        drawRosemarySprig(ctx, 0, 56, 0.05);
      }
    } else {
      // Default hero: Damascus Chef's Knife behind + Seasoned Cast-Iron Skillet + Flambé Flame!
      ctx.save();
      ctx.translate(6, -12);
      drawDamascusKnife(ctx, rng);
      ctx.restore();

      // Skillet anchored front-center-bottom
      drawCastIronSkillet(ctx, 10, 32, rng);

      // Dramatic flambé flame rising straight out of the hot cast-iron pan!
      drawCulinaryFlame(ctx, 12, 30, flame, rng);

      // Fresh painted rosemary sprig tucked cleanly at lower-right
      if (opts.showHerbs) {
        drawRosemarySprig(ctx, 48, 72, -0.25);
      }
    }

    // 2) Mixed-media paint splatters & drips matching Option B
    drawPaintSplatters(
      ctx,
      4,
      0,
      95,
      ['#FFBD38', '#F26419', '#FFF8E2', '#D93420'],
      36,
      rng,
      grit
    );

    ctx.restore();
  }

  // ============================================================================
  // UNIFIED CANVAS WEAVE & MASTER COMPOSITOR
  // ============================================================================
  let cachedWeavePattern = null;

  function getCanvasWeaveCanvas() {
    if (cachedWeavePattern) return cachedWeavePattern;
    const c = document.createElement('canvas');
    c.width = 96;
    c.height = 96;
    const g = c.getContext('2d');
    const rng = createRng(99123);

    g.fillStyle = 'rgb(128,128,128)';
    g.fillRect(0, 0, 96, 96);

    // Fine woven linen threads (horizontal & vertical)
    for (let y = 0; y < 96; y += 3) {
      const v = 114 + Math.floor(rng() * 28);
      g.fillStyle = `rgb(${v},${v},${v})`;
      g.fillRect(0, y, 96, 1.5);
    }
    for (let x = 0; x < 96; x += 3) {
      const v = 112 + Math.floor(rng() * 32);
      g.fillStyle = `rgba(${v},${v},${v},0.52)`;
      g.fillRect(x, 0, 1.5, 96);
    }
    // Micro grain
    for (let i = 0; i < 450; i++) {
      const v = rng() < 0.5 ? 92 : 164;
      g.fillStyle = `rgba(${v},${v},${v},0.16)`;
      g.fillRect(rng() * 96, rng() * 96, 1.5, 1.5);
    }
    cachedWeavePattern = c;
    return c;
  }

  // Render the exact 4:3 artwork at ANY output resolution (w x h)
  function renderArtworkToContext(ctx, w, h, baseImg, state, options) {
    const opts = options || {};
    const sx = w / 1200;
    const sy = h / 896;

    ctx.save();
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = 'high';

    // Fill fallback charcoal
    ctx.fillStyle = '#1E262B';
    ctx.fillRect(0, 0, w, h);

    // 1) Draw spotless Option B master base scaled cleanly
    if (baseImg && baseImg.complete) {
      ctx.drawImage(baseImg, 0, 0, w, h);
    }

    // 2) Draw painted layers in native 1200x896 coordinate space scaled cleanly to output w x h!
    // Vector/Canvas brushstrokes render at INFINITE native resolution at 4800px or 11575px!
    ctx.save();
    ctx.scale(sx, sy);

    const common = {
      seed: state.seed,
      grit: state.grit,
    };

    // Draw Cooking & Cider in user-defined z-order (Cooking then Cider by default)
    drawCookingMotif(ctx, Object.assign({}, common, state.cooking));
    drawPintOfCider(ctx, Object.assign({}, common, state.cider));

    ctx.restore();

    // 3) Unified woven canvas texture overlay (harmonizes base + new painted elements into one physical canvas)
    if (state.canvasWeave > 0.01) {
      ctx.save();
      const weave = getCanvasWeaveCanvas();
      const pat = ctx.createPattern(weave, 'repeat');
      ctx.globalCompositeOperation = 'overlay';
      ctx.globalAlpha = state.canvasWeave * 0.24;
      // Scale weave subtly with resolution so grain stays crisp and tactile on large canvas
      const tileScale = Math.max(1, w / 1600);
      ctx.scale(tileScale, tileScale);
      ctx.fillStyle = pat;
      ctx.fillRect(0, 0, w / tileScale, h / tileScale);
      ctx.restore();
    }

    // 4) Unified color warmth & subtle gallery vignette
    if (Math.abs(state.warmth) > 0.01) {
      ctx.save();
      ctx.globalCompositeOperation = state.warmth > 0 ? 'soft-light' : 'color';
      ctx.globalAlpha = Math.abs(state.warmth) * 0.22;
      ctx.fillStyle = state.warmth > 0 ? '#FFB85C' : '#58A8D8';
      ctx.fillRect(0, 0, w, h);
      ctx.restore();
    }

    if (state.vignette > 0.01) {
      ctx.save();
      const vg = ctx.createRadialGradient(w * 0.5, h * 0.5, w * 0.32, w * 0.5, h * 0.5, w * 0.72);
      vg.addColorStop(0, 'rgba(0,0,0,0)');
      vg.addColorStop(1, 'rgba(8,12,16,' + (state.vignette * 0.38).toFixed(3) + ')');
      ctx.fillStyle = vg;
      ctx.fillRect(0, 0, w, h);
      ctx.restore();
    }

    // 5) Optional on-screen interactive selection ring & 980x735mm print wrap guides (NEVER included in export!)
    if (opts.showGuides) {
      ctx.save();
      ctx.scale(sx, sy);

      // 38mm gallery-wrap edge preview overlay (38/980 = 3.88% inset safe line)
      if (state.showWrapGuides) {
        const insetX = 1200 * (38 / 980);
        const insetY = 896 * (38 / 735);
        ctx.strokeStyle = 'rgba(0, 232, 232, 0.72)';
        ctx.lineWidth = 2;
        ctx.setLineDash([8, 6]);
        ctx.strokeRect(insetX, insetY, 1200 - insetX * 2, 896 - insetY * 2);
        ctx.setLineDash([]);
        ctx.fillStyle = 'rgba(0, 232, 232, 0.85)';
        ctx.font = '600 13px system-ui, sans-serif';
        ctx.fillText('980×735mm Safe Zone (38mm inner reference)', insetX + 8, insetY + 18);
      }

      // Active draggable layer indicator
      if (opts.selectedLayer && state[opts.selectedLayer] && state[opts.selectedLayer].visible) {
        const L = state[opts.selectedLayer];
        ctx.save();
        ctx.translate(L.x, L.y);
        ctx.rotate((L.rotation * Math.PI) / 180);
        const bw = opts.selectedLayer === 'cider' ? 116 * L.scale : 210 * L.scale;
        const bh = opts.selectedLayer === 'cider' ? 190 * L.scale : 185 * L.scale;
        ctx.strokeStyle = 'rgba(255, 212, 92, 0.85)';
        ctx.lineWidth = 2;
        ctx.setLineDash([7, 5]);
        ctx.strokeRect(-bw / 2, -bh / 2, bw, bh);
        ctx.setLineDash([]);
        // Corner handles
        ctx.fillStyle = '#FFD45C';
        [
          [-bw / 2, -bh / 2],
          [bw / 2, -bh / 2],
          [-bw / 2, bh / 2],
          [bw / 2, bh / 2],
        ].forEach(([hx, hy]) => {
          ctx.beginPath();
          ctx.arc(hx, hy, 4.5, 0, Math.PI * 2);
          ctx.fill();
        });
        ctx.restore();
      }
      ctx.restore();
    }

    ctx.restore();
  }

  // Render full print master WITH optional 38mm mirrored gallery-wrap bleed on all 4 sides
  function renderPrintCanvas(widthPx, heightPx, includeBleed, baseImg, state) {
    const face = document.createElement('canvas');
    face.width = widthPx;
    face.height = heightPx;
    const fctx = face.getContext('2d');
    renderArtworkToContext(fctx, widthPx, heightPx, baseImg, state, { showGuides: false });

    if (!includeBleed) return face;

    // 38mm mirrored gallery wrap around 980x735mm face
    const bleedX = Math.round(widthPx * (38 / 980));
    const bleedY = Math.round(heightPx * (38 / 735));
    const out = document.createElement('canvas');
    out.width = widthPx + bleedX * 2;
    out.height = heightPx + bleedY * 2;
    const ctx = out.getContext('2d');

    // Center face
    ctx.drawImage(face, bleedX, bleedY);

    // Mirror Left edge
    ctx.save();
    ctx.translate(bleedX, bleedY);
    ctx.scale(-1, 1);
    ctx.drawImage(face, 0, 0, bleedX, heightPx, 0, 0, bleedX, heightPx);
    ctx.restore();

    // Mirror Right edge
    ctx.save();
    ctx.translate(bleedX + widthPx, bleedY);
    ctx.scale(-1, 1);
    ctx.drawImage(face, widthPx - bleedX, 0, bleedX, heightPx, -bleedX, 0, bleedX, heightPx);
    ctx.restore();

    // Mirror Top edge (full width including mirrored corners!)
    ctx.save();
    ctx.translate(0, bleedY);
    ctx.scale(1, -1);
    ctx.drawImage(out, 0, bleedY, out.width, bleedY, 0, 0, out.width, bleedY);
    ctx.restore();

    // Mirror Bottom edge (full width including mirrored corners!)
    ctx.save();
    ctx.translate(0, bleedY + heightPx);
    ctx.scale(1, -1);
    ctx.drawImage(out, 0, bleedY + heightPx - bleedY, out.width, bleedY, 0, -bleedY, out.width, bleedY);
    ctx.restore();

    return out;
  }

  global.CanvasPainter = {
    renderArtworkToContext,
    renderPrintCanvas,
  };
})(window);
