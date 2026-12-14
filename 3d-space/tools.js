/**
 * Spatial Interaction Tools for Bedroom 2 HD True-to-Scale 3D Space
 * Inspired by Flixis/De-Putte-91-Veldhoven (Grid & Compass, Measure Pins, Move/Rotate/Undo)
 */
import * as THREE from 'three';

function roundMm(m) {
  return Math.round(m * 1000);
}

export function makeBadgeSprite(text, opts = {}) {
  const {
    width = 256,
    height = 72,
    fontSize = 30,
    fg = '#f5efe6',
    bg = 'rgba(18, 16, 14, 0.88)',
    border = 'rgba(255, 180, 84, 0.55)',
    scale = 0.65,
  } = opts;

  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext('2d');

  ctx.fillStyle = bg;
  const r = 16;
  ctx.beginPath();
  ctx.moveTo(r, 3);
  ctx.lineTo(width - r, 3);
  ctx.quadraticCurveTo(width - 3, 3, width - 3, r);
  ctx.lineTo(width - 3, height - r);
  ctx.quadraticCurveTo(width - 3, height - 3, width - r, height - 3);
  ctx.lineTo(r, height - 3);
  ctx.quadraticCurveTo(3, height - 3, 3, height - r);
  ctx.lineTo(3, r);
  ctx.quadraticCurveTo(3, 3, r, 3);
  ctx.closePath();
  ctx.fill();

  ctx.strokeStyle = border;
  ctx.lineWidth = 3;
  ctx.stroke();

  ctx.fillStyle = fg;
  ctx.font = `700 ${fontSize}px -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(text, width / 2, height / 2 + 1);

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false });
  const sprite = new THREE.Sprite(mat);
  sprite.scale.set(scale * (width / height), scale, 1);
  sprite.renderOrder = 25;
  return { sprite, tex, mat };
}

/**
 * Floor coordinate grid (0.5m minor / 1.0m major), A-C x 1-5 cell badges, and Cardinal Compass labels.
 * Room bounds: x in [-HW, +HW] (W = 2.81 m), z in [-HL, +HL] (L = 4.87 m).
 */
export function createGridAndCompass(scene, W, L) {
  const HW = W / 2;
  const HL = L / 2;
  const group = new THREE.Group();
  group.name = 'GridAndCompass';
  const y = 0.014;

  // Minor 0.5m grid
  const minorPts = [];
  for (let x = -HW; x <= HW + 0.001; x += 0.5) {
    minorPts.push(new THREE.Vector3(x, y, -HL), new THREE.Vector3(x, y, HL));
  }
  for (let z = -HL; z <= HL + 0.001; z += 0.5) {
    minorPts.push(new THREE.Vector3(-HW, y, z), new THREE.Vector3(HW, y, z));
  }
  const minorGeo = new THREE.BufferGeometry().setFromPoints(minorPts);
  const minorMat = new THREE.LineBasicMaterial({ color: 0xffb454, transparent: true, opacity: 0.16 });
  const minorLines = new THREE.LineSegments(minorGeo, minorMat);
  minorLines.renderOrder = 10;
  group.add(minorLines);

  // Major 1.0m grid + room perimeter outline
  const majorPts = [];
  for (let x = -HW; x <= HW + 0.001; x += 1.0) {
    majorPts.push(new THREE.Vector3(x, y + 0.002, -HL), new THREE.Vector3(x, y + 0.002, HL));
  }
  majorPts.push(new THREE.Vector3(HW, y + 0.002, -HL), new THREE.Vector3(HW, y + 0.002, HL));
  for (let z = -HL; z <= HL + 0.001; z += 1.0) {
    majorPts.push(new THREE.Vector3(-HW, y + 0.002, z), new THREE.Vector3(HW, y + 0.002, z));
  }
  majorPts.push(new THREE.Vector3(-HW, y + 0.002, HL), new THREE.Vector3(HW, y + 0.002, HL));
  const majorGeo = new THREE.BufferGeometry().setFromPoints(majorPts);
  const majorMat = new THREE.LineBasicMaterial({ color: 0xffb454, transparent: true, opacity: 0.42 });
  const majorLines = new THREE.LineSegments(majorGeo, majorMat);
  majorLines.renderOrder = 11;
  group.add(majorLines);

  // Column labels A-C (West -> East) along North & South outside edges
  const cols = Math.ceil(W);
  for (let i = 0; i < cols; i++) {
    const letter = String.fromCharCode(65 + i);
    const cx = Math.min(-HW + i + 0.5, HW - 0.35);
    for (const zPos of [-HL - 0.28, HL + 0.28]) {
      const { sprite } = makeBadgeSprite(letter, {
        width: 84, height: 84, fontSize: 40, scale: 0.28,
        fg: '#ffb454', border: 'rgba(255,180,84,0.55)',
      });
      sprite.position.set(cx, 0.08, zPos);
      group.add(sprite);
    }
  }

  // Row labels 1-5 (North -> South) along West & East outside edges
  const rows = Math.ceil(L);
  for (let j = 0; j < rows; j++) {
    const num = String(j + 1);
    const cz = Math.min(-HL + j + 0.5, HL - 0.35);
    for (const xPos of [-HW - 0.28, HW + 0.28]) {
      const { sprite } = makeBadgeSprite(num, {
        width: 84, height: 84, fontSize: 40, scale: 0.28,
        fg: '#ffb454', border: 'rgba(255,180,84,0.55)',
      });
      sprite.position.set(xPos, 0.08, cz);
      group.add(sprite);
    }
  }

  // Cardinal Compass Badges
  const cardinals = [
    { text: 'N · Window (2165 mm)', pos: [0, 0.14, -HL - 0.68], fg: '#8dc4f5', border: 'rgba(141,196,245,0.65)', width: 380, scale: 0.30 },
    { text: 'S · 175cm Desk & SW Door', pos: [0, 0.14, HL + 0.68], fg: '#f5efe6', border: 'rgba(255,224,185,0.35)', width: 420, scale: 0.30 },
    { text: 'W · TV & Wardrobe', pos: [-HW - 1.28, 0.14, 0], fg: '#f5efe6', border: 'rgba(255,224,185,0.35)', width: 330, scale: 0.28 },
    { text: 'E · UK King Bed', pos: [HW + 1.24, 0.14, 0], fg: '#ffb454', border: 'rgba(255,180,84,0.55)', width: 300, scale: 0.28 },
  ];
  for (const c of cardinals) {
    const { sprite } = makeBadgeSprite(c.text, {
      width: c.width, height: 74, fontSize: 28, fg: c.fg, border: c.border, scale: c.scale,
    });
    sprite.position.set(...c.pos);
    group.add(sprite);
  }

  group.visible = false;
  scene.add(group);
  return {
    group,
    setVisible(v) { group.visible = Boolean(v); },
  };
}

/**
 * Interactive 3D Floor Pin & Tape-Measure Manager
 * Clicking floor in Measure mode (or Shift+Click anytime) drops P1, P2... with exact wall distances
 * and renders dashed tape-measure lines + mm badges between consecutive pins.
 */
export function createPinManager(scene, W, L) {
  const HW = W / 2;
  const HL = L / 2;
  const group = new THREE.Group();
  group.name = 'MeasurePins';
  scene.add(group);

  const pins = [];

  function addPin(x, z) {
    const cx = Math.max(-HW, Math.min(HW, x));
    const cz = Math.max(-HL, Math.min(HL, z));
    const idx = pins.length + 1;
    const label = `P${idx}`;
    const distW = roundMm(cx + HW);
    const distE = roundMm(HW - cx);
    const distN = roundMm(cz + HL);
    const distS = roundMm(HL - cz);
    const col = String.fromCharCode(65 + Math.min(2, Math.floor(cx + HW)));
    const row = Math.min(5, Math.floor(cz + HL) + 1);
    const cell = `${col}${row}`;

    const prev = pins.length > 0 ? pins[pins.length - 1] : null;
    const segMm = prev ? Math.round(Math.hypot(cx - prev.x, cz - prev.z) * 1000) : null;

    const pinObj = {
      id: `pin-${idx}`,
      label,
      x: Number(cx.toFixed(3)),
      z: Number(cz.toFixed(3)),
      cell,
      walls: { N: distN, S: distS, W: distW, E: distE },
      segMm,
      text: `${label} [${cell}] — N:${distN}mm S:${distS}mm W:${distW}mm E:${distE}mm` + (segMm !== null ? ` (Δ ${segMm}mm from ${prev.label})` : ''),
    };
    pins.push(pinObj);

    const marker = new THREE.Group();
    marker.position.set(cx, 0, cz);

    const ringGeo = new THREE.RingGeometry(0.055, 0.095, 24);
    ringGeo.rotateX(-Math.PI / 2);
    const ring = new THREE.Mesh(ringGeo, new THREE.MeshBasicMaterial({ color: 0xffb454, side: THREE.DoubleSide }));
    ring.position.y = 0.022;
    marker.add(ring);

    const stem = new THREE.Mesh(
      new THREE.CylinderGeometry(0.008, 0.008, 0.42, 10),
      new THREE.MeshBasicMaterial({ color: 0xffb454 })
    );
    stem.position.y = 0.21;
    marker.add(stem);

    const tip = new THREE.Mesh(
      new THREE.SphereGeometry(0.032, 12, 12),
      new THREE.MeshBasicMaterial({ color: 0xffe0a6 })
    );
    tip.position.y = 0.43;
    marker.add(tip);

    const { sprite } = makeBadgeSprite(label, {
      width: 96, height: 64, fontSize: 34, fg: '#18120c', bg: '#ffb454', border: '#fff2d8', scale: 0.22,
    });
    sprite.position.y = 0.58;
    marker.add(sprite);
    group.add(marker);

    // Draw dashed tape-measure segment & midpoint mm badge from previous pin
    if (prev) {
      const lineGeo = new THREE.BufferGeometry().setFromPoints([
        new THREE.Vector3(prev.x, 0.035, prev.z),
        new THREE.Vector3(cx, 0.035, cz),
      ]);
      const lineMat = new THREE.LineDashedMaterial({ color: 0x7ec495, dashSize: 0.08, gapSize: 0.05 });
      const line = new THREE.Line(lineGeo, lineMat);
      line.computeLineDistances();
      line.renderOrder = 15;
      group.add(line);

      const { sprite: distSprite } = makeBadgeSprite(`${segMm} mm`, {
        width: 196, height: 64, fontSize: 30, fg: '#dff5e6', bg: 'rgba(18, 28, 22, 0.92)', border: '#7ec495', scale: 0.22,
      });
      distSprite.position.set((prev.x + cx) / 2, 0.22, (prev.z + cz) / 2);
      group.add(distSprite);
    }

    return pinObj;
  }

  function clearPins() {
    pins.length = 0;
    while (group.children.length > 0) group.remove(group.children[0]);
  }

  return {
    group,
    addPin,
    getPins: () => [...pins],
    clearPins,
  };
}

/**
 * Interactive Furniture Move / Rotate / Arrow-Nudge / Undo / Reset Controller
 */
export function createFurnitureMover(scene, getActiveCamera, controls, domEl, W, L, onChange) {
  const HW = W / 2;
  const HL = L / 2;
  const LAYOUT_KEY = 'bedroom_2700k_3d_custom_layout_v1';
  const items = []; // { id, name, object, dims, fit, initPos, initRotY, productId }
  const undoStack = [];
  const raycaster = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  const floorPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);
  const hitPt = new THREE.Vector3();

  let enabled = false;
  let selected = null;
  let dragging = false;
  let dragOffset = new THREE.Vector3();
  let dragStartSnapshot = null;

  const boxHelper = new THREE.BoxHelper(new THREE.Object3D(), 0xffb454);
  boxHelper.visible = false;
  scene.add(boxHelper);

  function register(entry) {
    const rec = {
      ...entry,
      initPos: entry.object.position.clone(),
      initRotY: entry.object.rotation.y,
    };
    entry.object.traverse((child) => {
      child.userData.selectableId = entry.id;
    });
    items.push(rec);
    return rec;
  }

  function loadSavedLayout() {
    try {
      const saved = JSON.parse(localStorage.getItem(LAYOUT_KEY) || '{}');
      items.forEach((it) => {
        const s = saved[it.id];
        if (s && Array.isArray(s.pos)) {
          it.object.position.set(s.pos[0], s.pos[1], s.pos[2]);
          if (typeof s.rotY === 'number') it.object.rotation.y = s.rotY;
        }
      });
    } catch {}
  }

  function saveLayout() {
    const out = {};
    items.forEach((it) => {
      out[it.id] = {
        pos: [
          Number(it.object.position.x.toFixed(3)),
          Number(it.object.position.y.toFixed(3)),
          Number(it.object.position.z.toFixed(3)),
        ],
        rotY: Number(it.object.rotation.y.toFixed(4)),
      };
    });
    try { localStorage.setItem(LAYOUT_KEY, JSON.stringify(out)); } catch {}
  }

  function updateBox() {
    if (selected && selected.object.visible) {
      boxHelper.setFromObject(selected.object);
      boxHelper.visible = true;
    } else {
      boxHelper.visible = false;
    }
  }

  function selectById(id) {
    selected = items.find((i) => i.id === id) || null;
    updateBox();
    onChange?.('select', selected);
    return selected;
  }

  function selectByProductId(productId) {
    const match = items.find((i) => i.productId === productId) || null;
    selected = match;
    updateBox();
    return match;
  }

  function clearSelection() {
    selected = null;
    boxHelper.visible = false;
    onChange?.('select', null);
  }

  function pushUndo(it) {
    undoStack.push({
      id: it.id,
      pos: it.object.position.clone(),
      rotY: it.object.rotation.y,
    });
    if (undoStack.length > 40) undoStack.shift();
  }

  function clampToRoom(obj) {
    obj.position.x = Math.max(-HW + 0.08, Math.min(HW - 0.08, obj.position.x));
    obj.position.z = Math.max(-HL + 0.08, Math.min(HL - 0.08, obj.position.z));
  }

  function rotateSelected(rad = Math.PI / 2) {
    if (!selected) return;
    pushUndo(selected);
    selected.object.rotation.y += rad;
    updateBox();
    saveLayout();
    onChange?.('transform', selected);
  }

  function nudgeSelected(dx, dz) {
    if (!selected) return;
    pushUndo(selected);
    selected.object.position.x += dx;
    selected.object.position.z += dz;
    clampToRoom(selected.object);
    updateBox();
    saveLayout();
    onChange?.('transform', selected);
  }

  function undo() {
    const snap = undoStack.pop();
    if (!snap) return false;
    const it = items.find((i) => i.id === snap.id);
    if (!it) return false;
    it.object.position.copy(snap.pos);
    it.object.rotation.y = snap.rotY;
    selected = it;
    updateBox();
    saveLayout();
    onChange?.('transform', selected);
    return true;
  }

  function resetAll() {
    undoStack.length = 0;
    items.forEach((it) => {
      it.object.position.copy(it.initPos);
      it.object.rotation.y = it.initRotY;
    });
    try { localStorage.removeItem(LAYOUT_KEY); } catch {}
    updateBox();
    onChange?.('reset', selected);
  }

  function setPointer(ev) {
    const rect = domEl.getBoundingClientRect();
    pointer.x = ((ev.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((ev.clientY - rect.top) / rect.height) * 2 + 1;
  }

  function raycastSelectable(ev) {
    setPointer(ev);
    raycaster.setFromCamera(pointer, getActiveCamera());
    const roots = items.filter((i) => i.object.visible).map((i) => i.object);
    const hits = raycaster.intersectObjects(roots, true);
    if (!hits.length) return null;
    let obj = hits[0].object;
    while (obj && !obj.userData.selectableId) obj = obj.parent;
    if (!obj) return null;
    return items.find((i) => i.id === obj.userData.selectableId) || null;
  }

  function raycastFloor(ev) {
    setPointer(ev);
    raycaster.setFromCamera(pointer, getActiveCamera());
    return raycaster.ray.intersectPlane(floorPlane, hitPt) ? hitPt.clone() : null;
  }

  domEl.addEventListener('pointerdown', (ev) => {
    if (!enabled || ev.button !== 0) return;
    const hit = raycastSelectable(ev);
    if (!hit) return;
    selected = hit;
    const pt = raycastFloor(ev);
    if (!pt) return;
    dragging = true;
    controls.enabled = false;
    dragStartSnapshot = { id: hit.id, pos: hit.object.position.clone(), rotY: hit.object.rotation.y };
    dragOffset.subVectors(hit.object.position, pt);
    domEl.style.cursor = 'grabbing';
    updateBox();
    onChange?.('select', selected);
  });

  window.addEventListener('pointermove', (ev) => {
    if (!dragging || !selected) return;
    const pt = raycastFloor(ev);
    if (!pt) return;
    // Snap cleanly to 20mm grid while dragging
    const nx = Math.round((pt.x + dragOffset.x) / 0.02) * 0.02;
    const nz = Math.round((pt.z + dragOffset.z) / 0.02) * 0.02;
    selected.object.position.x = nx;
    selected.object.position.z = nz;
    clampToRoom(selected.object);
    updateBox();
    onChange?.('transform', selected);
  });

  window.addEventListener('pointerup', () => {
    if (!dragging) return;
    dragging = false;
    controls.enabled = true;
    domEl.style.cursor = enabled ? 'grab' : '';
    if (dragStartSnapshot && selected) {
      if (dragStartSnapshot.pos.distanceTo(selected.object.position) > 0.005) {
        undoStack.push(dragStartSnapshot);
        saveLayout();
      }
    }
    dragStartSnapshot = null;
  });

  return {
    register,
    loadSavedLayout,
    setEnabled(v) {
      enabled = Boolean(v);
      domEl.style.cursor = enabled ? 'grab' : '';
      if (!enabled && dragging) {
        dragging = false;
        controls.enabled = true;
      }
    },
    isEnabled: () => enabled,
    getSelected: () => selected,
    selectById,
    selectByProductId,
    clearSelection,
    rotateSelected,
    nudgeSelected,
    undo,
    resetAll,
    raycastSelectable,
    raycastFloor,
    updateBox,
  };
}
