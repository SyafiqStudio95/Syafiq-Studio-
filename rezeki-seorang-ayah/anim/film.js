/* Rezeki Seorang Ayah — animasi kartun gaya anime, versi sedih (SVG, dilukis setiap bingkai).
   window.renderFrame(t) melukis saat t; render.js menangkap setiap bingkai. */
(() => {
const TL = window.TIMELINE, ENV = window.VO_ENV, FPS = TL.fps, DUR = TL.duration;
const svg = document.getElementById('film');
const subEl = document.getElementById('sub');

/* ---------- utiliti ---------- */
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const p = (t, a, b) => clamp((t - a) / (b - a));
const eio = x => x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
const eout = x => 1 - Math.pow(1 - x, 3);
const back = x => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const rnd = i => { const v = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return v - Math.floor(v); };
const f1 = n => Math.round(n * 10) / 10;
const fade = (t, a, b, f = .4) => clamp(Math.min((t - a) / f, (b - t) / f));
const G = (tr, inner, extra = '') => `<g transform="${tr}" ${extra}>${inner}</g>`;
const cam = (cx, cy, z, dx = 0, dy = 0) => `translate(${f1(cx + dx)},${f1(cy + dy)}) scale(${z}) translate(${-cx},${-cy})`;

function mouthFor(who, t) {
  for (const v of TL.vo) {
    if (v.who !== who) continue;
    const i = Math.floor((t - v.at) * FPS), e = ENV[v.id];
    if (i >= 0 && i < e.length) {
      const a = e[i], b = e[Math.min(i + 1, e.length - 1)];
      return clamp(((a + b) / 2) * (0.8 + 0.25 * Math.sin(t * 41)) * 1.15);
    }
  }
  return 0;
}
const blinkAt = (t, seed = 0, every = 3.6) => ((t + seed * 1.37) % every) < 0.13;

function sparkle(x, y, r, c = '#fff', op = 1) {
  return `<path d="M${f1(x)},${f1(y - r)} Q${f1(x)},${f1(y)} ${f1(x + r)},${f1(y)} Q${f1(x)},${f1(y)} ${f1(x)},${f1(y + r)} Q${f1(x)},${f1(y)} ${f1(x - r)},${f1(y)} Q${f1(x)},${f1(y)} ${f1(x)},${f1(y - r)}Z" fill="${c}" opacity="${f1(op * 100) / 100}"/>`;
}
function sparkles(t, n, seed, box, color = '#fff', size = 16) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const x = box[0] + rnd(seed + i) * box[2], y = box[1] + rnd(seed + i * 3.1) * box[3];
    const tw = 0.5 + 0.5 * Math.sin(t * (2 + rnd(i + seed) * 3) + i);
    s += sparkle(x, y - (t * 12 * rnd(i + 7)) % 60, size * (0.4 + tw * 0.8), color, tw);
  }
  return s;
}
function bokeh(t, n, seed, colors, box, rmin = 20, rmax = 70, op = .35) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const x = box[0] + rnd(seed + i) * box[2] + Math.sin(t * .3 + i) * 12;
    const y = box[1] + rnd(seed + i * 2.3) * box[3] + Math.cos(t * .25 + i) * 10;
    const r = rmin + rnd(seed + i * 5.7) * (rmax - rmin);
    const c = colors[i % colors.length];
    s += `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${c}" opacity="${f1(op * (0.5 + 0.5 * rnd(i + seed * 2)) * 100) / 100}"/>`;
  }
  return s;
}
function dust(t, n, seed, box, color = '#FFE9B8') {
  let s = '';
  for (let i = 0; i < n; i++) {
    const x = box[0] + ((rnd(seed + i) * box[2] + t * 8 * (rnd(i) - .5)) % box[2] + box[2]) % box[2];
    const y = box[1] + ((rnd(seed + i * 1.7) * box[3] - t * 14 * (0.3 + rnd(i * 2))) % box[3] + box[3]) % box[3];
    s += `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(1.5 + rnd(i * 9) * 3)}" fill="${color}" opacity="${f1((0.3 + 0.5 * Math.sin(t * 2 + i)) * 100) / 100}"/>`;
  }
  return s;
}
function speedLines(cx, cy, t, n = 48, color = '#fff', op = .5, r0 = 380, r1 = 1300) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2 + rnd(i) * 0.08;
    const j = rnd(i + Math.floor(t * 12)) * 120;
    const w = 3 + rnd(i * 3) * 8;
    const x0 = cx + Math.cos(a) * (r0 + j), y0 = cy + Math.sin(a) * (r0 + j);
    const x1 = cx + Math.cos(a) * r1, y1 = cy + Math.sin(a) * r1;
    s += `<line x1="${f1(x0)}" y1="${f1(y0)}" x2="${f1(x1)}" y2="${f1(y1)}" stroke="${color}" stroke-width="${f1(w)}" opacity="${op}" stroke-linecap="round"/>`;
  }
  return s;
}
const txt = (x, y, str, size, fill, extra = '') =>
  `<text x="${f1(x)}" y="${f1(y)}" font-family="Poppins" font-weight="800" font-size="${size}" fill="${fill}" text-anchor="middle" ${extra}>${str}</text>`;

/* ---------- watak ---------- */
const SKIN = '#F8DCC8', SKIN_S = '#EBBBA2', LASH = '#2B1A17';

function eyesAndFace(o, c) {
  // c: {x, y, rx, ry, iris, skin, browW, browGap}
  let s = '';
  const lx = o.look ? o.look[0] : 0, ly = o.look ? o.look[1] : 0;
  const lid = o.lid || 0;
  for (const side of [-1, 1]) {
    const ex = side * c.x, ey = c.y;
    const closedHappy = o.expr === 'happy' || o.expr === 'cry' || o.closed === 'happy';
    const ry = c.ry * (o.expr === 'wow' ? 1.12 : 1), rx = c.rx;
    if (closedHappy) {
      s += `<path d="M${ex - rx - 2},${ey + 6} Q${ex},${ey - 18} ${ex + rx + 2},${ey + 6}" stroke="${LASH}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
    } else if (o.blink || o.closed) {
      s += `<path d="M${ex - rx - 2},${ey + 4} Q${ex},${ey + 14} ${ex + rx + 2},${ey + 4}" stroke="${LASH}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
      s += `<path d="M${ex + side * (rx + 2)},${ey + 4} l${side * 8},-6" stroke="${LASH}" stroke-width="5" stroke-linecap="round"/>`;
    } else {
      s += `<ellipse cx="${ex}" cy="${ey}" rx="${rx}" ry="${f1(ry)}" fill="#FFFDFB"/>`;
      s += `<ellipse cx="${f1(ex + lx)}" cy="${f1(ey + 3 + ly)}" rx="${f1(rx * .72)}" ry="${f1(ry * .8)}" fill="${c.iris}"/>`;
      s += `<ellipse cx="${f1(ex + lx)}" cy="${f1(ey + 6 + ly)}" rx="${f1(rx * .34)}" ry="${f1(ry * .42)}" fill="#1A0D0A"/>`;
      s += `<ellipse cx="${f1(ex + lx)}" cy="${f1(ey + ry * .45 + ly)}" rx="${f1(rx * .5)}" ry="${f1(ry * .18)}" fill="#fff" opacity=".18"/>`;
      s += `<circle cx="${f1(ex + lx - rx * .28)}" cy="${f1(ey - ry * .25 + ly)}" r="${f1(rx * .27)}" fill="#fff"/>`;
      s += `<circle cx="${f1(ex + lx + rx * .3)}" cy="${f1(ey + ry * .38 + ly)}" r="${f1(rx * .12)}" fill="#fff" opacity=".9"/>`;
      if (o.expr === 'wow' || o.sparkle) s += sparkle(ex + lx + rx * .22, ey - ry * .05 + ly, rx * .3, '#fff');
      const y0 = ey - ry + lid * ry * 1.1;
      if (lid > 0) s += `<path d="M${ex - rx - 4},${ey - ry - 6} L${ex + rx + 4},${ey - ry - 6} L${ex + rx + 4},${f1(y0 + 4)} Q${ex},${f1(y0 - 6)} ${ex - rx - 4},${f1(y0 + 4)}Z" fill="${c.skin}"/>`;
      s += `<path d="M${ex - rx - 4},${f1(y0 + 9)} Q${ex},${f1(y0 - 11)} ${ex + rx + 4},${f1(y0 + 6)}" stroke="${LASH}" stroke-width="${c.lashW || 7}" fill="none" stroke-linecap="round"/>`;
      if (c.flick !== false) s += `<path d="M${ex + side * (rx + 3)},${f1(y0 + 7)} l${side * 10},-9" stroke="${LASH}" stroke-width="5" stroke-linecap="round"/>`;
      s += `<path d="M${f1(ex - rx * .7)},${f1(ey + ry + 1)} Q${ex},${f1(ey + ry + 5)} ${f1(ex + rx * .7)},${f1(ey + ry + 1)}" stroke="${LASH}" stroke-width="3" fill="none" opacity=".35"/>`;
    }
    // kening
    const by = ey - c.ry - (c.browGap || 14);
    const inner = ex - side * 18, outer = ex + side * 18;
    let di = 0, dO = 0, mid = -6;
    if (o.brow === 'sad' || o.expr === 'sad' || o.expr === 'down') { di = -10; dO = 5; mid = -4; }
    if (o.brow === 'up' || o.expr === 'wow' || o.expr === 'happy' || o.expr === 'cry') { di = -8; dO = -6; mid = -12; }
    if (o.brow === 'firm') { di = 6; dO = -4; mid = -4; }
    s += `<path d="M${inner},${by + di} Q${ex},${by + mid} ${outer},${by + dO}" stroke="${c.browC || '#4A2C24'}" stroke-width="${c.browW || 5}" fill="none" stroke-linecap="round"/>`;
    // air mata
    if (o.tear) s += `<path d="M${ex - rx * .6},${f1(ey + ry * .7)} Q${ex},${f1(ey + ry * 1.05)} ${ex + rx * .6},${f1(ey + ry * .7)}" stroke="#BFE6FF" stroke-width="5" fill="none" opacity="${o.tear}"/>`;
    if (o.stream) {
      const k = o.stream, sx = ex + side * 4;
      s += `<path d="M${sx},${ey + 10} C${sx + side * 6},${ey + 50} ${sx - side * 4},${ey + 80} ${sx + side * 3},${f1(ey + 70 + 60 * k)}" stroke="#A8DBFF" stroke-width="9" fill="none" stroke-linecap="round" opacity=".85"/>`;
      const dt = (o.t * 1.6 + (side > 0 ? .5 : 0)) % 1;
      s += `<ellipse cx="${sx + side * 6}" cy="${f1(ey + 90 + dt * 90)}" rx="6" ry="9" fill="#A8DBFF" opacity="${f1((1 - dt) * 100) / 100}"/>`;
    }
  }
  return s;
}

function mouth(o, y, scale = 1) {
  const m = o.mouth || 0;
  const smile = o.expr === 'happy' || o.expr === 'cry' || o.expr === 'smile';
  if (m > 0.07) {
    const w = (smile ? 20 : 14) + 10 * m, h = 4 + 20 * m;
    const top = smile ? 2 : -2;
    return `<g transform="translate(0,${y}) scale(${scale})"><path d="M${-w},0 Q0,${top} ${w},0 Q${w * .6},${f1(h * 1.6)} 0,${f1(h * 1.7)} Q${-w * .6},${f1(h * 1.6)} ${-w},0Z" fill="#8E2F3A"/>` +
      `<ellipse cx="0" cy="${f1(h * 1.15)}" rx="${f1(w * .55)}" ry="${f1(h * .45)}" fill="#E5868C"/>` +
      (smile ? `<path d="M${-w + 4},2 Q0,5 ${w - 4},2 L${w - 8},6 Q0,9 ${-w + 8},6Z" fill="#fff" opacity=".9"/>` : '') + `</g>`;
  }
  let d = 'M-11,0 Q0,3 11,0';
  if (smile) d = 'M-17,-4 Q0,10 17,-4';
  if (o.expr === 'sad' || o.expr === 'down') d = 'M-12,4 Q0,-4 12,4';
  if (o.expr === 'wow') return `<g transform="translate(0,${y})"><ellipse cx="0" cy="4" rx="9" ry="11" fill="#8E2F3A"/></g>`;
  return `<path transform="translate(0,${y}) scale(${scale})" d="${d}" stroke="#8E3A40" stroke-width="5" fill="none" stroke-linecap="round"/>`;
}

function blush(o, x = 54, y = 56) {
  const b = o.blush == null ? .45 : o.blush;
  if (!b) return '';
  let s = '';
  for (const side of [-1, 1]) {
    s += `<ellipse cx="${side * x}" cy="${y}" rx="20" ry="9" fill="#F59AA0" opacity="${b}"/>`;
    for (let k = 0; k < 3; k++) s += `<line x1="${side * x - 10 + k * 8}" y1="${y + 4}" x2="${side * x - 6 + k * 8}" y2="${y - 4}" stroke="#E57B85" stroke-width="2.5" opacity="${b}"/>`;
  }
  return s;
}

/* Aisyah / jiran: wanita bertudung. o: {mouth, blink, expr, look, lid, tear, stream, hijab, hijabD, hijabL, baju, iris, gloom, tilt} */
function girl(o) {
  const H = o.hijab || '#DA8FA2', HD = o.hijabD || '#B76E83', HL = o.hijabL || '#F0B9C6', B = o.baju || '#8DB2D8';
  let s = '';
  s += `<path d="M-245,370 C-236,245 -162,192 0,186 C162,192 236,245 245,370 Z" fill="${B}"/>`;
  s += `<path d="M-245,370 C-236,245 -162,192 -60,188 C-130,230 -170,300 -180,370Z" fill="#000" opacity=".12"/>`;
  s += `<path d="M-152,30 C-180,140 -202,242 -184,332 C-70,364 70,364 184,332 C202,242 180,140 152,30 Z" fill="${H}"/>`;
  s += `<path d="M-152,30 C-180,140 -202,242 -184,332 C-150,340 -122,346 -96,350 C-122,250 -112,140 -92,60 Z" fill="${HD}" opacity=".55"/>`;
  s += `<path d="M-58,150 C-70,220 -76,282 -70,348 M42,160 C56,232 62,292 58,352" stroke="${HD}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>`;
  s += `<path d="M-130,10 C-140,-114 -62,-168 0,-168 C62,-168 140,-114 130,10 C126,88 94,142 0,162 C-94,142 -126,88 -130,10 Z" fill="${H}"/>`;
  s += `<path d="M-120,-60 C-102,-132 -40,-158 12,-155 C-40,-142 -92,-112 -110,-40 Z" fill="${HL}" opacity=".85"/>`;
  s += `<path d="M-62,130 C-30,154 30,154 62,130" stroke="${HD}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  // muka
  s += `<path d="M-86,-30 C-88,40 -55,108 0,124 C55,108 88,40 86,-30 C80,-95 -80,-95 -86,-30 Z" fill="${SKIN}"/>`;
  s += `<path d="M86,-30 C88,40 55,108 0,124 C40,100 68,50 72,-20 Z" fill="${SKIN_S}" opacity=".5"/>`;
  s += `<path d="M-92,-16 C-66,-56 66,-56 92,-16 C66,-30 -66,-30 -92,-16 Z" fill="${SKIN_S}" opacity=".75"/>`;
  s += `<path d="M-92,-20 C-68,-64 68,-64 92,-20 C68,-50 -68,-50 -92,-20 Z" fill="#F5EFEA"/>`;
  s += `<path d="M-102,-8 C-98,-98 -50,-126 0,-126 C50,-126 98,-98 102,-8 C82,-72 -82,-72 -102,-8 Z" fill="${H}"/>`;
  s += `<path d="M-102,-8 C-98,-98 -50,-126 0,-126 C-40,-118 -84,-90 -92,-30Z" fill="${HL}" opacity=".5"/>`;
  s += `<circle cx="66" cy="142" r="7" fill="#F2D27A" stroke="#C9A24A" stroke-width="2"/>`;
  s += eyesAndFace(o, { x: 38, y: 20, rx: 23, ry: 27, iris: o.iris || 'url(#irisA)', skin: SKIN });
  s += `<path d="M-1,54 Q4,60 -3,62" stroke="${SKIN_S}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`;
  s += blush(o);
  s += mouth(o, 88);
  if (o.gloom) s += `<path d="M-86,-30 C-88,30 -70,60 -60,70 L60,70 C70,60 88,30 86,-30 C80,-80 -80,-80 -86,-30Z" fill="url(#gloom)" opacity="${o.gloom}"/>` +
    [-40, -20, 0, 20, 40].map((x, i) => `<line x1="${x}" y1="-34" x2="${x}" y2="${-4 + (i % 2) * 10}" stroke="#3B3570" stroke-width="3" opacity="${o.gloom * .7}"/>`).join('');
  return s;
}

function hand(x, y, rot, s, extra = '', sk = SKIN, sks = SKIN_S) {
  return G(`translate(${f1(x)},${f1(y)}) rotate(${f1(rot)}) scale(${s})`,
    `<rect x="-42" y="-30" width="84" height="96" rx="36" fill="${sk}"/>` +
    [0, 1, 2, 3].map(i => `<rect x="${-42 + i * 21}" y="-70" width="20" height="56" rx="10" fill="${sk}" stroke="${sks}" stroke-width="2"/>`).join('') +
    `<ellipse cx="-46" cy="6" rx="15" ry="34" transform="rotate(-28 -46 6)" fill="${sk}" stroke="${sks}" stroke-width="2"/>` + extra);
}
function phoneBody(x, y, w, h, inner, id, glow = 0) {
  return `<defs><clipPath id="${id}"><rect x="${x + 14}" y="${y + 14}" width="${w - 28}" height="${h - 28}" rx="44"/></clipPath></defs>` +
    (glow ? `<rect x="${x - 40}" y="${y - 40}" width="${w + 80}" height="${h + 80}" rx="90" fill="#9FD0FF" opacity="${glow}" filter="url(#blur30)"/>` : '') +
    `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="58" fill="#15151D" stroke="#3A3A48" stroke-width="4"/>` +
    `<g clip-path="url(#${id})">${inner}</g>` +
    `<rect x="${x + w / 2 - 60}" y="${y + 26}" width="120" height="30" rx="15" fill="#0B0B10"/>`;
}
function eyeIcon(x, y, s, c = '#fff') {
  return G(`translate(${x},${y}) scale(${s})`,
    `<path d="M-22,0 Q0,-18 22,0 Q0,18 -22,0Z" fill="none" stroke="${c}" stroke-width="4"/><circle cx="0" cy="0" r="6" fill="${c}"/>`);
}
function bottle(x, y, s, rot = 0) {
  return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,
    `<path d="M-10,-120 Q0,-150 10,-120 L14,-96 L-14,-96Z" fill="#F4C9A0"/>` +
    `<rect x="-34" y="-100" width="68" height="26" rx="8" fill="#8EC5E8"/>` +
    `<rect x="-30" y="-76" width="60" height="150" rx="22" fill="#F7FBFF" opacity=".95" stroke="#BFD9EC" stroke-width="3"/>` +
    `<rect x="-26" y="-20" width="52" height="90" rx="18" fill="#FFF6E6"/>` +
    [-50, -30, -10, 10].map(yy => `<line x1="-30" y1="${yy}" x2="-14" y2="${yy}" stroke="#8EC5E8" stroke-width="3"/>`).join(''));
}
const fmt = n => Math.round(n).toLocaleString('en-US');

/* ---------- watak lelaki: Hafiz, Bos, Cechwar ----------
   o: {mouth, blink, expr, look, lid, tear, stream, t, baju, hair:'messy'|'neat'|'curly', hairC, stubble, bags,
       glasses, tie, beard, jacket, helmet, cap, capDown, gloom, skin, skinS, collar} */
function man(o) {
  const SK = o.skin || SKIN, SKS = o.skinS || SKIN_S, B = o.baju || '#5B6680', HC = o.hairC || '#1E1B26';
  let s = '';
  s += `<g transform="translate(0,-36)"><path d="M-255,380 C-246,250 -170,200 0,196 C170,200 246,250 255,380 Z" fill="${B}"/>` +
    `<path d="M-255,380 C-246,250 -170,200 -70,198 C-140,240 -175,310 -185,380Z" fill="#000" opacity=".15"/>`;
  if (o.tie) s += `<path d="M-70,198 L0,262 L70,198 L46,196 L0,236 L-46,196Z" fill="#F2F2F4"/><path d="M-14,232 L14,232 L22,380 L0,400 L-22,380Z" fill="${o.tie}"/><path d="M-16,214 L16,214 L12,236 L-12,236Z" fill="${o.tie}"/>`;
  else if (o.jacket) s += `<path d="M-80,200 L-40,250 L0,214 L40,250 L80,200 L60,192 L0,206 L-60,192Z" fill="${o.jacket}"/><line x1="0" y1="214" x2="0" y2="380" stroke="#00000055" stroke-width="6"/><rect x="-140" y="290" width="90" height="16" rx="8" fill="#F2E6C8" opacity=".85"/>`;
  else s += `<path d="M-60,198 Q0,250 60,198" stroke="#00000040" stroke-width="10" fill="none"/>`;
  s += `</g>`;
  s += `<rect x="-36" y="100" width="72" height="80" rx="20" fill="${SKS}"/>`;
  if (!o.helmet) s += `<path d="M-108,-10 C-118,-124 -44,-172 8,-168 C84,-164 122,-108 108,-10 Z" fill="${HC}"/>`;
  s += `<ellipse cx="-90" cy="22" rx="16" ry="24" fill="${SK}"/><ellipse cx="90" cy="22" rx="16" ry="24" fill="${SKS}"/>`;
  s += `<path d="M-90,-40 C-92,40 -62,112 0,126 C62,112 92,40 90,-40 C84,-100 -84,-100 -90,-40 Z" fill="${SK}"/>`;
  s += `<path d="M90,-40 C92,40 62,112 0,126 C44,104 70,50 74,-30 Z" fill="${SKS}" opacity=".5"/>`;
  if (o.stubble) s += `<path d="M-78,40 C-70,92 -40,118 0,124 C40,118 70,92 78,40 C60,84 30,104 0,106 C-30,104 -60,84 -78,40Z" fill="#4A3A38" opacity="${o.stubble}"/>` +
    `<path d="M-30,80 Q0,70 30,80 Q0,92 -30,80Z" fill="#4A3A38" opacity="${o.stubble * .9}"/>`;
  if (o.beard) s += `<path d="M-40,86 Q0,150 40,86 Q20,104 0,106 Q-20,104 -40,86Z" fill="${HC}"/><path d="M-34,78 Q0,66 34,78 Q0,86 -34,78Z" fill="${HC}"/>`;
  if (o.helmet) {
    s += `<path d="M-118,10 C-126,-130 -50,-182 0,-182 C50,-182 126,-130 118,10 L96,14 C92,-70 50,-110 0,-110 C-50,-110 -92,-70 -96,14Z" fill="${o.helmet}"/>` +
      `<path d="M-100,-60 C-80,-140 -20,-166 20,-166" stroke="#fff" stroke-width="10" fill="none" opacity=".25" stroke-linecap="round"/>` +
      `<path d="M-96,-56 C-70,-100 70,-100 96,-56 L90,-80 C60,-120 -60,-120 -90,-80Z" fill="#20222E" opacity=".8"/>` +
      `<path d="M-82,-44 C-60,-86 60,-86 82,-44 C50,-60 20,-50 0,-40 C-20,-52 -50,-60 -82,-44Z" fill="${HC}"/>`;
  } else if (o.hair === 'neat') {
    s += `<path d="M-100,-20 C-108,-120 -40,-158 10,-156 C80,-152 112,-100 100,-20 C92,-70 60,-96 30,-104 C-10,-90 -60,-92 -84,-60 Z" fill="${HC}"/>` +
      `<path d="M28,-104 C50,-130 80,-120 96,-80" stroke="#9A97A6" stroke-width="6" fill="none" opacity=".7"/>`;
  } else if (o.hair === 'curly') {
    let c = '';
    for (let i = 0; i < 9; i++) { const a = Math.PI * (1.05 + i * .1); c += `<circle cx="${f1(Math.cos(a) * 92)}" cy="${f1(-30 + Math.sin(a) * 110)}" r="34" fill="${HC}"/>`; }
    s += c + `<path d="M-96,-20 C-96,-90 -40,-120 0,-120 C40,-120 96,-90 96,-20 C80,-60 40,-76 0,-76 C-40,-76 -80,-60 -96,-20Z" fill="${HC}"/>`;
  } else {
    s += `<path d="M-100,-10 L-88,-62 L-66,-14 L-54,-76 L-28,-26 L-8,-84 L14,-28 L40,-82 L58,-22 L86,-64 L100,-6 C108,-116 44,-156 0,-156 C-52,-156 -108,-116 -100,-10 Z" fill="${HC}"/>` +
      `<path d="M-70,-110 C-40,-140 20,-146 50,-128" stroke="#4A4560" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>`;
  }
  if (o.cap) {
    const d = o.capDown || 0;
    s += G(`translate(0,${f1(d * 70)})`, `<path d="M-108,-30 C-110,-130 -50,-170 0,-170 C50,-170 110,-130 108,-30 Z" fill="${o.cap}"/>` +
      `<path d="M-112,-34 C-60,-${f1(20 - d * 10)} 60,-${f1(20 - d * 10)} 140,-${f1(24 - d * 30)} L150,${f1(-4 + d * 30)} C60,${f1(6 + d * 20)} -60,${f1(6 + d * 20)} -114,0Z" fill="#00000035"/>` +
      `<path d="M-112,-34 C-60,-24 60,-24 150,-20 L150,0 C60,10 -60,10 -114,0Z" fill="${o.cap}"/>` +
      `<circle cx="0" cy="-168" r="8" fill="#00000030"/>`);
  }
  const eo = Object.assign({}, o);
  if (o.cap && (o.capDown || 0) > .6) eo.closed = true;
  s += eyesAndFace(eo, { x: 38, y: 26, rx: 18, ry: 19, iris: o.iris || 'url(#irisS)', skin: SK, browW: 9, browGap: 12, browC: HC, lashW: 6, flick: false });
  if (o.bags) for (const side of [-1, 1]) s += `<path d="M${side * 38 - 18},52 Q${side * 38},${60} ${side * 38 + 18},52" stroke="#8A6A8E" stroke-width="4" fill="none" opacity="${o.bags}"/>`;
  if (o.glasses) for (const side of [-1, 1]) s += `<rect x="${side * 38 - 30}" y="4" width="60" height="46" rx="12" fill="#ffffff10" stroke="#2A2A33" stroke-width="5"/>` + (side < 0 ? `<line x1="-8" y1="22" x2="8" y2="22" stroke="#2A2A33" stroke-width="5"/>` : '');
  s += `<path d="M-1,58 Q5,66 -4,68" stroke="${SKS}" stroke-width="4" fill="none" stroke-linecap="round"/>`;
  s += blush({ blush: o.blush == null ? .12 : o.blush }, 54, 62);
  s += mouth(o, 92);
  if (o.gloom) s += `<path d="M-90,-40 C-92,20 -80,50 -70,60 L70,60 C80,50 92,20 90,-40 C84,-90 -84,-90 -90,-40Z" fill="url(#gloom)" opacity="${o.gloom}"/>`;
  return s;
}
const hafiz = o => man(Object.assign({ hair: 'messy', baju: '#5B6680', stubble: .22, bags: .55 }, o));
const bos = o => man(Object.assign({ hair: 'neat', hairC: '#3A3842', baju: '#2F3445', tie: '#6A2E3A', glasses: true, skin: '#EFD2BE', skinS: '#D9B49C' }, o));
const cechwar = o => man(Object.assign({ hair: 'curly', hairC: '#2A1E1A', baju: '#8A4F3A', beard: true, skin: '#E3B998', skinS: '#C9997A', iris: 'url(#irisC)' }, o));

/* ---------- Adam: bayi ----------
   o: {mode:'bundle'|'sit', sleep, cry, laugh, flush, wave, t, wrap, hat} */
function baby(o) {
  const SK = '#F9E1D0', SKS = '#EDC3AA', W = o.wrap || '#CFE0F0', t = o.t || 0;
  let s = '';
  if (o.mode === 'sit') {
    s += `<path d="M-90,150 C-100,60 -60,40 0,40 C60,40 100,60 90,150 C60,170 -60,170 -90,150Z" fill="${W}"/>`;
    s += `<ellipse cx="-60" cy="160" rx="44" ry="26" fill="${W}"/><ellipse cx="60" cy="160" rx="44" ry="26" fill="${W}"/>`;
    s += `<circle cx="-96" cy="162" r="18" fill="${SK}"/><circle cx="96" cy="162" r="18" fill="${SK}"/>`;
    const wv = o.wave ? Math.sin(t * 8) * 20 : 0;
    s += `<path d="M-70,70 Q-110,100 -100,130" stroke="${W}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="-100" cy="132" r="18" fill="${SK}"/>`;
    if (o.wave) s += G(`rotate(${f1(-30 + wv)} 70 70)`, `<path d="M70,70 Q110,30 110,-10" stroke="${W}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="110" cy="-14" r="20" fill="${SK}"/>`);
    else s += `<path d="M70,70 Q110,100 100,130" stroke="${W}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="100" cy="132" r="18" fill="${SK}"/>`;
  } else {
    s += `<path d="M-110,40 C-130,140 -80,230 0,240 C80,230 130,140 110,40 C90,-20 -90,-20 -110,40Z" fill="${W}"/>`;
    s += `<path d="M-100,70 C-40,110 40,110 100,70" stroke="#00000020" stroke-width="8" fill="none"/><path d="M-80,160 C-30,190 30,190 80,160" stroke="#00000018" stroke-width="7" fill="none"/>`;
  }
  // kepala
  if (o.mode !== 'sit') s += `<path d="M-84,20 C-100,-80 -40,-110 0,-110 C40,-110 100,-80 84,20Z" fill="${W}"/>`;
  s += `<ellipse cx="0" cy="-6" rx="66" ry="62" fill="${SK}"/>`;
  s += `<path d="M66,-6 C64,40 30,58 0,56 C30,40 52,20 56,-20Z" fill="${SKS}" opacity=".45"/>`;
  if (o.mode === 'sit') s += `<path d="M-20,-64 C-10,-84 10,-84 6,-66 C16,-80 30,-70 20,-60" stroke="#3A2A24" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  if (o.hat) s += `<path d="M-68,-20 C-70,-90 70,-90 68,-20 C40,-40 -40,-40 -68,-20Z" fill="${o.hat}"/><circle cx="0" cy="-86" r="12" fill="${o.hat}"/>`;
  // mata
  for (const side of [-1, 1]) {
    const ex = side * 24, ey = 0;
    if (o.sleep || o.laugh) s += `<path d="M${ex - 12},${ey + (o.laugh ? 4 : 0)} Q${ex},${ey + (o.laugh ? -10 : 8)} ${ex + 12},${ey + (o.laugh ? 4 : 0)}" stroke="#3A2A24" stroke-width="4.5" fill="none" stroke-linecap="round"/>`;
    else if (o.cry) s += `<path d="M${ex - side * 12},${ey - 8} L${ex + side * 10},${ey} L${ex - side * 12},${ey + 8}" stroke="#3A2A24" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    else s += `<ellipse cx="${ex}" cy="${ey}" rx="11" ry="13" fill="#2A1A14"/><circle cx="${ex - 4}" cy="${ey - 5}" r="4.5" fill="#fff"/><circle cx="${ex + 4}" cy="${ey + 5}" r="2" fill="#fff"/>`;
  }
  const fl = o.flush || 0;
  s += `<ellipse cx="-40" cy="22" rx="14" ry="8" fill="#F28C8C" opacity="${f1((.35 + fl * .5) * 100) / 100}"/><ellipse cx="40" cy="22" rx="14" ry="8" fill="#F28C8C" opacity="${f1((.35 + fl * .5) * 100) / 100}"/>`;
  if (fl) s += `<path d="M-30,-40 Q0,-50 30,-40" stroke="#E66" stroke-width="3" opacity="${fl * .5}" fill="none"/>`;
  if (o.cry) { const w = 12 + 4 * Math.sin(t * 14); s += `<ellipse cx="0" cy="30" rx="${f1(w)}" ry="${f1(w * .8)}" fill="#8E2F3A"/>` + `<path d="M-30,10 Q-34,30 -30,44 M30,10 Q34,30 30,44" stroke="#A8DBFF" stroke-width="5" fill="none" opacity=".8"/>`; }
  else if (o.laugh) s += `<path d="M-14,22 Q0,44 14,22Z" fill="#8E2F3A"/>`;
  else s += `<path d="M-6,28 Q0,32 6,28" stroke="#B5646A" stroke-width="3.5" fill="none" stroke-linecap="round"/>`;
  return s;
}

/* ---------- kepingan latar ---------- */
function rain(t, n, op = .45, len = 80, seed = 1, sp = 1900) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const x = ((rnd(seed + i) * 1400 + t * 260) % 1400) - 160;
    const y = ((rnd(seed + i * 2.7) * 2100 + t * sp * (0.8 + rnd(i) * .4)) % 2100) - 90;
    s += `<line x1="${f1(x)}" y1="${f1(y)}" x2="${f1(x - len * .2)}" y2="${f1(y + len)}" stroke="#C8D6F0" stroke-width="${f1(2 + rnd(i * 3) * 2.5)}" opacity="${op}" stroke-linecap="round"/>`;
  }
  return s;
}
function splashes(t, n, y0, y1, seed = 5) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const ph = (t * 1.7 + rnd(seed + i)) % 1, x = rnd(seed + i * 4.1) * 1080, y = y0 + rnd(i * 7.7) * (y1 - y0);
    s += `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(6 + ph * 26)}" ry="${f1(2 + ph * 7)}" fill="none" stroke="#C8D6F0" stroke-width="2" opacity="${f1((1 - ph) * 50) / 100}"/>`;
  }
  return s;
}
function wallClock(x, y, r, hh, mm) {
  const ha = (hh % 12 + mm / 60) / 12 * 360, ma = mm / 60 * 360;
  let s = `<circle cx="${x}" cy="${y}" r="${r + 10}" fill="#3A3F55"/><circle cx="${x}" cy="${y}" r="${r}" fill="#DCDCE4"/>`;
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; s += `<line x1="${f1(x + Math.sin(a) * r * .8)}" y1="${f1(y - Math.cos(a) * r * .8)}" x2="${f1(x + Math.sin(a) * r * .92)}" y2="${f1(y - Math.cos(a) * r * .92)}" stroke="#555A70" stroke-width="5"/>`; }
  s += `<line x1="${x}" y1="${y}" x2="${f1(x + Math.sin(ha * Math.PI / 180) * r * .5)}" y2="${f1(y - Math.cos(ha * Math.PI / 180) * r * .5)}" stroke="#2A2D3A" stroke-width="10" stroke-linecap="round"/>`;
  s += `<line x1="${x}" y1="${y}" x2="${f1(x + Math.sin(ma * Math.PI / 180) * r * .78)}" y2="${f1(y - Math.cos(ma * Math.PI / 180) * r * .78)}" stroke="#2A2D3A" stroke-width="6" stroke-linecap="round"/><circle cx="${x}" cy="${y}" r="8" fill="#C0504D"/>`;
  return s;
}
function nightWindow(x, y, w, h, t, sky = '#141C38') {
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="${sky}" stroke="#3A4060" stroke-width="12"/>` + sparkles(t, 6, x, [x + 10, y + 10, w - 20, h * .6], '#C9D3FF', 6) +
    `<line x1="${x + w / 2}" y1="${y}" x2="${x + w / 2}" y2="${y + h}" stroke="#3A4060" stroke-width="9"/>` +
    `<path d="M${x - 20},${y - 10} L${x + w * .3},${y - 10} L${x + w * .22},${y + h + 30} L${x - 20},${y + h + 30}Z" fill="#4A4F6E" opacity=".85"/>`;
}
function stamp(x, y, label, size = 40, bg = '#0E1022', fg = '#C9D3FF') {
  const w = label.length * size * .62 + 60;
  return `<rect x="${f1(x - w / 2)}" y="${y - size - 10}" width="${f1(w)}" height="${size + 36}" rx="${(size + 36) / 2}" fill="${bg}" opacity=".8" stroke="${fg}" stroke-opacity=".4" stroke-width="2"/>` +
    txt(x, y + 6, label, size, fg, 'letter-spacing="4"');
}
/* Hafiz memangku Adam (bundel di dada) */
function holdBaby(hO, bO) {
  const B = hO.baju || '#5B6680';
  return hafiz(hO) + G('translate(0,262) scale(.74)', baby(Object.assign({ mode: 'bundle' }, bO))) +
    `<path d="M-215,360 Q-120,470 60,400" stroke="${B}" stroke-width="78" fill="none" stroke-linecap="round"/>` +
    `<path d="M215,360 Q140,440 -20,420" stroke="${B}" stroke-width="78" fill="none" stroke-linecap="round" opacity=".96"/>` +
    hand(70, 380, -100, .62) + hand(-40, 405, 95, .6);
}

/* ---------- BABAK 1: kehilangan (0–9.5) ---------- */
function scene1(t) {
  let s = '';
  if (t < 5.2) {
    const z = lerp(1, 1.12, eio(p(t, 0, 5.2)));
    let w = `<rect width="1080" height="1920" fill="url(#hospWall)"/>`;
    // koridor perspektif
    w += `<polygon points="0,0 1080,0 760,620 320,620" fill="#C9D6E8"/>`;
    for (let i = 0; i < 4; i++) { const k = i / 4, y = lerp(40, 600, k), hw = lerp(380, 140, k); w += `<rect x="${f1(540 - hw / 2)}" y="${f1(y)}" width="${f1(hw)}" height="${f1(lerp(36, 10, k))}" rx="6" fill="#F4FAFF" opacity="${f1((.9 - k * .4) * 100) / 100}"/>`; }
    w += `<polygon points="0,0 320,620 320,1100 0,1920" fill="#AFC0D8"/><polygon points="1080,0 760,620 760,1100 1080,1920" fill="#A3B6D0"/>`;
    w += `<rect x="320" y="620" width="440" height="480" fill="#E2ECF6"/>`;
    w += `<rect x="420" y="660" width="240" height="300" rx="6" fill="#FFE9D2"/><rect x="420" y="660" width="240" height="300" rx="6" fill="#fff" opacity="${f1((.3 + .3 * p(t, 0, 5)) * 100) / 100}" filter="url(#blur30)"/>`;
    w += `<line x1="540" y1="660" x2="540" y2="960" stroke="#B9C6D8" stroke-width="8"/><line x1="420" y1="810" x2="660" y2="810" stroke="#B9C6D8" stroke-width="8"/>`;
    w += `<polygon points="0,1920 320,1100 760,1100 1080,1920" fill="url(#hospFloor)"/>`;
    for (const [x0, x1] of [[80, 250], [180, 290]]) w += `<polygon points="${x0},${f1(lerp(360, 900, (x0 - 80) / 300))} ${x1},${f1(lerp(500, 820, (x1 - 80) / 300))} ${x1},${f1(lerp(1150, 1080, (x1 - 80) / 300))} ${x0},${f1(lerp(1400, 1200, (x0 - 80) / 300))}" fill="#8FA2C0"/>`;
    w += `<polygon points="860,560 980,470 980,1500 860,1260" fill="#8FA2C0"/><rect x="880" y="600" width="70" height="40" rx="6" fill="#5E8F7A" transform="skewY(-30) translate(0,520)" opacity=".7"/>`;
    w += `<ellipse cx="540" cy="820" rx="420" ry="520" fill="url(#coolSpot)"/>`;
    w += G('translate(540,1000) scale(1.45)', holdBaby({ expr: 'sad', lid: .45, look: [0, 8], mouth: 0, blink: blinkAt(t, 1, 4.4), tear: .5 * p(t, 2, 5) }, { sleep: true, t }));
    w += dust(t, 20, 11, [200, 300, 680, 1100], '#E8F2FF');
    s += G(cam(540, 1050, z), w);
  } else {
    const lt = t - 5.2, z = lerp(1.0, 1.08, eio(p(lt, 0, 4.3)));
    let w = `<rect width="1080" height="1920" fill="url(#hospClose)"/>` + bokeh(t, 12, 21, ['#DDE9FF', '#A9C2E8', '#FFE9D2'], [0, 0, 1080, 1200], 30, 90, .25);
    w += G('translate(540,880) scale(2.6)', hafiz({ expr: 'sad', lid: .3, look: [0, 6], mouth: 0, blink: blinkAt(t, 2, 5), tear: .95, brow: 'sad' }));
    // tapak tangan dengan cincin
    const ry = lerp(1820, 1560, eout(p(lt, .3, 1.6)));
    w += G(`translate(560,${f1(ry)}) rotate(180) scale(1.6)`, hand(0, 0, 0, 1));
    w += `<circle cx="560" cy="${f1(ry - 40)}" r="30" fill="none" stroke="url(#gold)" stroke-width="11"/>` + sparkle(580, ry - 66, 20 + 8 * Math.sin(t * 5), '#FFF6DA', .9);
    s += G(cam(540, 1000, z), w);
  }
  s += `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
  const tt = fade(t, .6, 4.8, .9);
  if (tt > 0) s += `<g opacity="${f1(tt * 100) / 100}">${txt(540, 380, 'REZEKI', 120, '#F4F8FF', 'letter-spacing="18" filter="url(#glow)"')}` +
    `${txt(540, 470, 'SEORANG AYAH', 64, '#F4F8FF', 'letter-spacing="12"')}` +
    `${txt(540, 530, 'kisah seorang pejuang untuk keluarga', 30, '#C9D6EE', 'font-weight="600" letter-spacing="2"')}</g>`;
  return s;
}

/* ---------- BABAK 2: malam tanpa tidur (9.5–17) ---------- */
function homeBG(t, dark = 0) {
  let s = `<rect width="1080" height="1920" fill="url(#homeWall)"/>`;
  s += nightWindow(640, 360, 300, 380, t);
  s += wallClock(270, 470, 90, 3, 7);
  // sinki dengan timbunan botol
  s += `<rect x="560" y="1040" width="560" height="40" fill="#4A5070"/><rect x="560" y="1080" width="560" height="320" fill="#363B57"/>`;
  s += `<rect x="640" y="1100" width="180" height="280" rx="8" fill="#3D4262" stroke="#2A2E48" stroke-width="5"/><rect x="840" y="1100" width="180" height="280" rx="8" fill="#3D4262" stroke="#2A2E48" stroke-width="5"/>`;
  for (let i = 0; i < 6; i++) s += bottle(640 + i * 55 + (i % 2) * 10, 990 - (i % 3) * 20, .42, -20 + i * 9);
  s += `<rect x="0" y="1400" width="1080" height="520" fill="url(#homeFloor)"/>`;
  if (dark) s += `<rect width="1080" height="1920" fill="#05060E" opacity="${dark}"/>`;
  return s;
}
function scene2(t) {
  const lt = t - 9.5, crying = t < 14.2;
  const px = Math.sin(lt * .9) * 110, bob = Math.abs(Math.sin(lt * 1.8)) * 10;
  let w = homeBG(t);
  w += `<circle cx="540" cy="200" r="260" fill="#FFE0A8" opacity=".12" filter="url(#blur30)"/>`;
  const hm = mouthFor('hafiz', t);
  const fig = holdBaby({ expr: 'sad', lid: .5, look: [px > 0 ? -4 : 4, 10], mouth: hm, blink: blinkAt(t, 3, 3.2), brow: 'sad', bags: .85, stubble: .3 }, { cry: crying, sleep: !crying, t }) +
    G('translate(-190,330)', bottle(0, 0, .55, -24));
  w += G(`translate(${f1(540 + px)},${f1((lt < 3.6 ? 1030 : 940) - bob)}) scale(${lt < 3.6 ? 1.35 : 1.7})`, fig);
  w += `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
  let s = G(cam(540, 1000, lerp(1, 1.05, lt / 7.5)), w);
  s += stamp(540, 300, '3:07 PAGI', 44);
  return s;
}

/* ---------- BABAK 3: hilang kerja (17–30.4) ---------- */
function officeBG(t) {
  let s = `<rect width="1080" height="1920" fill="url(#officeWall)"/>`;
  for (let i = 0; i < 3; i++) s += `<rect x="${70 + i * 330}" y="300" width="280" height="560" fill="#D6E0EA"/><line x1="${210 + i * 330}" y1="300" x2="${210 + i * 330}" y2="860" stroke="#9AA6B4" stroke-width="6"/>`;
  for (let i = 0; i < 4; i++) s += `<rect x="${60 + i * 260}" y="170" width="200" height="22" rx="6" fill="#F4F8FF" opacity=".9"/>`;
  s += `<rect x="0" y="1220" width="1080" height="700" fill="#7A828E"/>`;
  return s;
}
function letter(x, y, rot, s, shake = 0) {
  return G(`translate(${f1(x)},${f1(y)}) rotate(${f1(rot + shake)}) scale(${s})`,
    `<rect x="-160" y="-210" width="320" height="420" rx="6" fill="#F6F4EE" stroke="#C7C2B6" stroke-width="3"/>` +
    `<text x="0" y="-150" font-family="Poppins" font-weight="800" font-size="26" fill="#3A3A42" text-anchor="middle">SURAT PENAMATAN</text>` +
    `<text x="0" y="-118" font-family="Poppins" font-weight="600" font-size="20" fill="#6A6A72" text-anchor="middle">PERKHIDMATAN</text>` +
    [-70, -40, -10, 20, 50, 80].map((yy, i) => `<rect x="-120" y="${yy}" width="${i % 2 ? 200 : 240}" height="9" rx="4" fill="#C9C5BB"/>`).join('') +
    `<path d="M40,150 q20,-30 40,0 q15,20 40,-10" stroke="#3A5AA0" stroke-width="4" fill="none"/>`);
}
function scene3(t) {
  let s = '';
  if (t < 22.6) {
    const lt = t - 17;
    let w = officeBG(t);
    w += G('translate(780,930) scale(1.35)', bos({ expr: 'neutral', brow: 'sad', mouth: mouthFor('bos', t), blink: blinkAt(t, 4), look: [-6, 4] }));
    w += `<rect x="440" y="1180" width="720" height="60" fill="#5A4A3E"/><rect x="460" y="1240" width="680" height="700" fill="#4A3D33"/>`;
    w += letter(720, 1205, -84, .45);
    const bag = `<path d="M-160,180 L150,330" stroke="#C9A97A" stroke-width="22"/><g transform="translate(160,340)"><rect x="-80" y="-40" width="170" height="150" rx="30" fill="#E7B8C4"/><rect x="-50" y="-70" width="110" height="40" rx="20" fill="none" stroke="#C88E9C" stroke-width="12"/>${bottle(5, 40, .32, 0)}</g>`;
    w += G('translate(270,1000) scale(1.5)', hafiz({ expr: 'down', lid: .6, look: [4, 12], mouth: 0, blink: false, bags: .7, brow: 'sad' }) + bag);
    w += `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
    s += G(cam(600, 1000, lerp(1, 1.06, lt / 5.6)), w);
  } else if (t < 26.4) {
    const lt = t - 22.6, sh = Math.sin(t * 31) * 1.6 + Math.sin(t * 47) * 1.1;
    let w = `<rect width="1080" height="1920" fill="#8C96A4"/><rect width="1080" height="1920" fill="url(#officeWall)" opacity=".6" filter="url(#blur30)"/>`;
    w += letter(540, 900, 0, 2.05, sh * .6);
    w += hand(160, 1180 + sh * 3, 40, 1.4) + hand(920, 1180 - sh * 3, -40, 1.4);
    w += `<circle cx="${f1(600 + sh * 2)}" cy="${f1(lerp(700, 1080, p(lt, 1.2, 3.2)))}" r="14" fill="#BFE0F6" opacity="${f1(p(lt, 1.2, 1.4) * 80) / 100}"/>`;
    s += G(cam(540, 900, lerp(1.0, 1.08, eio(p(lt, 0, 3.8)))), w) + `<rect width="1080" height="1920" fill="url(#vignetteHeavy)"/>`;
  } else {
    const lt = t - 26.4, bob = Math.abs(Math.sin(lt * 2.6)) * 12;
    let w = `<rect width="1080" height="1920" fill="url(#greySky)"/>`;
    for (let i = 0; i < 5; i++) w += `<rect x="${i * 230 - 40}" y="${380 - (i % 3) * 120}" width="200" height="1200" fill="${['#6E7684', '#646C7A', '#737B89'][i % 3]}"/>` +
      Array.from({ length: 12 }, (_, k) => `<rect x="${i * 230 - 10 + (k % 3) * 55}" y="${440 - (i % 3) * 120 + Math.floor(k / 3) * 120}" width="34" height="70" fill="#8C94A2"/>`).join('');
    w += `<rect x="0" y="1300" width="1080" height="620" fill="#565C66"/><rect x="0" y="1300" width="1080" height="14" fill="#7A808A"/>`;
    const box = `<g transform="translate(0,330)"><rect x="-150" y="-40" width="300" height="190" rx="8" fill="#B08A60"/><rect x="-150" y="-40" width="300" height="36" fill="#9A7650"/>` +
      `<rect x="-110" y="-110" width="70" height="80" rx="6" fill="#5A7A9A"/><rect x="40" y="-90" width="34" height="60" rx="6" fill="#6A9A6A"/></g>` + hand(-150, 360, 70, .6) + hand(150, 360, -70, .6);
    w += G(`translate(${f1(lerp(620, 470, lt / 4))},${f1(1140 - bob)}) scale(1.25)`, hafiz({ expr: 'down', lid: .55, look: [0, 12], mouth: 0, blink: blinkAt(t, 1), bags: .7, gloom: .35 }) + box);
    w += dust(t, 24, 41, [0, 200, 1080, 1300], '#D9DDE6');
    s += G(cam(540, 1000, lerp(1.04, 1.0, lt / 4)), w) + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
  }
  return s;
}

/* ---------- BABAK 4: penghantar makanan (30.4–40) ---------- */
function cityNight(t, streak = 1) {
  let s = `<rect width="1080" height="1920" fill="url(#cityNight)"/>`;
  for (let i = 0; i < 7; i++) {
    const x = i * 170 - 60, h = 500 + rnd(i + 3) * 500;
    s += `<rect x="${x}" y="${1000 - h}" width="150" height="${h + 400}" fill="#141634"/>`;
    for (let k = 0; k < 14; k++) if (rnd(i * 17 + k) > .45) s += `<rect x="${x + 16 + (k % 3) * 44}" y="${1040 - h + Math.floor(k / 3) * 90}" width="26" height="46" fill="${['#FF5FA8', '#4FE0FF', '#FFD36A', '#8A7BFF'][(i + k) % 4]}" opacity=".55"/>`;
  }
  s += bokeh(t, 22, 51, ['#FF5FA8', '#4FE0FF', '#FFD36A', '#8A7BFF'], [0, 200, 1080, 1100], 20, 70, .35);
  if (streak) for (let i = 0; i < 16; i++) {
    const y = 1100 + rnd(i) * 600, ph = (t * (1.2 + rnd(i * 2)) + rnd(i * 5)) % 1, x = lerp(-300, 1300, ph);
    s += `<line x1="${f1(x)}" y1="${f1(y)}" x2="${f1(x + 260)}" y2="${f1(y)}" stroke="${['#FF5FA8', '#4FE0FF', '#FFD36A'][i % 3]}" stroke-width="5" opacity=".35" stroke-linecap="round"/>`;
  }
  s += `<rect x="0" y="1300" width="1080" height="620" fill="#0C0D1E"/>`;
  return s;
}
function sling(t, babyO) {
  return `<path d="M-170,210 L120,420 M170,210 L-120,420" stroke="#6B7FA0" stroke-width="26"/>` +
    G('translate(0,300) scale(.6)', `<ellipse cx="0" cy="120" rx="150" ry="130" fill="#6B7FA0"/>` + baby(Object.assign({ mode: 'bundle', wrap: '#8FA3C4', hat: '#E8B04A', t }, babyO)));
}
function scene4(t) {
  let s = '';
  const jacket = '#D9783A';
  if (t < 35.6) {
    const lt = t - 30.4, vib = Math.sin(t * 40) * 2;
    let w = cityNight(t);
    let r = '';
    r += `<ellipse cx="0" cy="560" rx="120" ry="40" fill="#000" opacity=".5"/>`;
    r += `<rect x="-60" y="380" width="120" height="200" rx="50" fill="#16161E"/>`;
    r += `<path d="M-120,360 Q0,300 120,360 L100,420 Q0,380 -100,420Z" fill="#2B2E3E"/>`;
    // kotak penghantaran di belakang
    r += `<rect x="-200" y="-270" width="400" height="260" rx="20" fill="#C85A2A"/><rect x="-200" y="-270" width="400" height="40" rx="12" fill="#A84A22"/>`;
    r += hafiz({ expr: 'sad', brow: 'firm', lid: .3, look: [0, 4], mouth: 0, blink: blinkAt(t, 5), bags: .8, baju: jacket, jacket: '#B8602C', helmet: '#3A3F55' });
    r += sling(t, { sleep: true });
    r += `<path d="M-330,250 Q0,200 330,250" stroke="#22232E" stroke-width="22" fill="none" stroke-linecap="round"/>`;
    r += `<circle cx="-330" cy="250" r="26" fill="#22232E"/><circle cx="330" cy="250" r="26" fill="#22232E"/>`;
    r += `<rect x="-370" y="170" width="70" height="44" rx="10" fill="#3A3F55"/><rect x="300" y="170" width="70" height="44" rx="10" fill="#3A3F55"/>`;
    r += hand(-300, 250, -90, .55) + hand(300, 250, 90, .55);
    r += `<circle cx="0" cy="430" r="46" fill="#FFF6D0"/><circle cx="0" cy="430" r="160" fill="#FFF6D0" opacity=".22" filter="url(#blur30)"/>`;
    // telefon di pemegang
    const ph = `<rect x="150" y="80" width="110" height="190" rx="16" fill="#111"/><rect x="158" y="90" width="94" height="170" rx="10" fill="#26304F"/>`;
    r += ph;
    w += G(`translate(540,${f1(1000 + vib)}) scale(1.35)`, r);
    const nb = back(p(t, 30.9, 31.3)) * fade(t, 30.9, 34.5, .3);
    if (nb > 0) w += G(`translate(780,520) scale(${f1(nb * 100) / 100})`, `<rect x="-230" y="-70" width="460" height="140" rx="30" fill="#fff" opacity=".95"/><circle cx="-160" cy="0" r="40" fill="${jacket}"/>` +
      `<path d="M-180,-10 L-140,-10 L-146,20 L-174,20Z" fill="#fff"/>` +
      `<text x="-100" y="-8" font-family="Poppins" font-weight="800" font-size="34" fill="#22243A">Pesanan baharu</text><text x="-100" y="34" font-family="Poppins" font-weight="600" font-size="26" fill="#6A6D82">Ambil dalam 10 minit</text>`);
    s += G(cam(540, 1000, lerp(1.0, 1.1, eio(p(lt, 0, 5.2)))), w);
  } else {
    const lt = t - 35.6;
    let w = cityNight(t, 0) + `<rect width="1080" height="1920" fill="#0A0B1A" opacity=".35"/>`;
    let r = hafiz({ expr: 'neutral', brow: 'firm', lid: .25, look: [-3, 2], mouth: 0, blink: blinkAt(t, 2, 4), bags: .9, stubble: .35, baju: jacket, jacket: '#B8602C', helmet: '#3A3F55' });
    r += `<g transform="translate(-150,250) rotate(-8)"><rect x="-40" y="-60" width="90" height="70" fill="#F3EDE2"/><text x="5" y="-18" font-family="Poppins" font-weight="800" font-size="22" fill="#8A2E2E" text-anchor="middle">BIL</text><rect x="-30" y="-80" width="90" height="70" fill="#E9E2D2" transform="rotate(10)"/></g>`;
    r += sling(t, { sleep: true });
    w += G(`translate(540,${f1(900 + Math.sin(t * 2) * 4)}) scale(2.3)`, r);
    s += G(cam(540, 900, lerp(1.0, 1.06, lt / 4.4)), w);
  }
  s += `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
  const d = fade(t, 30.8, 39.7, .4);
  s += `<g opacity="${f1(d * 100) / 100}"><rect x="140" y="172" width="800" height="62" rx="31" fill="#000" opacity=".55"/>` +
    `<text x="540" y="213" font-family="Poppins" font-weight="600" font-size="25" fill="#FFE3C4" text-anchor="middle">Kisah realiti. Jangan contohi: bayi tidak selamat di atas motosikal.</text></g>`;
  return s;
}

/* ---------- BABAK 5: hujan (40–49.2) ---------- */
const THUNDER = [40.4, 44.38];
function busStop(t) {
  let s = `<rect width="1080" height="1920" fill="url(#stormSky)"/>`;
  for (let i = 0; i < 6; i++) s += `<rect x="${i * 200 - 40}" y="${700 - rnd(i) * 300}" width="170" height="900" fill="#1A2034" opacity=".8"/>`;
  s += `<rect x="0" y="1260" width="1080" height="660" fill="#151A2C"/>`;
  s += `<rect x="40" y="420" width="1000" height="40" rx="8" fill="#5A6478"/><path d="M20,420 L1060,420 L1000,380 L80,380Z" fill="#6E7890"/>`;
  s += `<rect x="90" y="460" width="22" height="900" fill="#4A5266"/><rect x="968" y="460" width="22" height="900" fill="#4A5266"/>`;
  s += `<rect x="130" y="470" width="300" height="420" rx="10" fill="#2A3350" stroke="#4A5266" stroke-width="6"/><rect x="150" y="490" width="260" height="380" fill="#D9E6FF" opacity=".12"/>`;
  s += `<rect x="160" y="1180" width="760" height="40" rx="10" fill="#6A6070"/><rect x="200" y="1220" width="20" height="120" fill="#4A4250"/><rect x="860" y="1220" width="20" height="120" fill="#4A4250"/>`;
  s += `<circle cx="540" cy="470" r="200" fill="#FFF0C0" opacity=".14" filter="url(#blur30)"/>`;
  return s;
}
function flash(t) { let f = 0; for (const a of THUNDER) if (t > a && t < a + .5) f = Math.max(f, (1 - (t - a) / .5) * (Math.sin((t - a) * 60) > -.3 ? 1 : .4)); return f; }
function scene5(t) {
  let s = '';
  const cough = t > 41.1 && t < 41.8 ? Math.sin((t - 41.1) * 40) * 6 : 0;
  if (t < 44.4) {
    const lt = t - 40;
    let w = busStop(t);
    const fig = holdBaby({ expr: 'sad', brow: 'up', lid: .2, look: [0, 10], mouth: 0, blink: blinkAt(t, 3), bags: .8, baju: '#D9783A', jacket: '#B8602C' }, { sleep: !(t > 41.1 && t < 42), cry: t > 41.1 && t < 42, flush: .9, t, wrap: '#8FA3C4' });
    w += G(`translate(540,${f1(1020 + cough)}) scale(1.25)`, fig);
    w += rain(t, 90, .4, 90, 1) + splashes(t, 26, 1300, 1900);
    s += G(cam(540, 1000, lerp(1, 1.06, lt / 4.4)), w);
    // telefon hampir mati
    const pb = fade(t, 42.2, 44.3, .3);
    if (pb > 0) s += G(`translate(840,640) rotate(6) scale(${f1(pb * 100) / 100})`, `<rect x="-100" y="-170" width="200" height="340" rx="26" fill="#111"/><rect x="-88" y="-156" width="176" height="312" rx="18" fill="#1A1E30"/>` +
      `<rect x="-40" y="-30" width="74" height="40" rx="6" fill="none" stroke="#fff" stroke-width="5"/><rect x="36" y="-18" width="8" height="16" fill="#fff"/><rect x="-34" y="-24" width="6" height="28" fill="#FF4A4A"/>` +
      txt(0, 60, '3%', 44, '#FF6A6A'));
  } else {
    const lt = t - 44.4;
    let w = busStop(t) + `<rect width="1080" height="1920" fill="#0A0E1C" opacity=".35"/>`;
    w += G(`translate(540,${f1(880 + cough * .5)}) scale(2.2)`, hafiz({ expr: 'sad', brow: 'up', lid: .1, look: [0, 8], mouth: mouthFor('hafiz', t), blink: blinkAt(t, 1, 4), bags: .9, baju: '#D9783A', jacket: '#B8602C', tear: .4 }) +
      G('translate(-10,250) scale(.8)', baby({ mode: 'bundle', sleep: true, flush: 1, wrap: '#8FA3C4', t })) + hand(110, 330, -60, .55) + hand(-120, 320, 60, .55));
    w += rain(t, 60, .55, 140, 9, 2600);
    s += G(cam(540, 900, lerp(1.04, 1.0, eout(p(lt, 0, 4.8)))), w);
  }
  const fl = flash(t);
  if (fl > 0) s += `<rect width="1080" height="1920" fill="#E8F0FF" opacity="${f1(fl * 55) / 100}"/>`;
  return s + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
}

/* ---------- BABAK 6: menangis (49.2–57.6) ---------- */
function photoFrame(x, y, s, rot = 0) {
  return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,
    `<rect x="-120" y="-150" width="240" height="300" rx="10" fill="#7A5A44"/><rect x="-100" y="-130" width="200" height="260" fill="#E9D8C8"/>` +
    `<defs><clipPath id="pf${Math.round(x)}"><rect x="-100" y="-130" width="200" height="260"/></clipPath></defs>` +
    `<g clip-path="url(#pf${Math.round(x)})">${G('translate(0,-10) scale(.5)', girl({ expr: 'smile', mouth: 0, blush: .5, hijab: '#E8D5C0', hijabD: '#C9B49E', hijabL: '#F6EBDD', baju: '#C9B49E' }))}</g>`);
}
function scene6(t) {
  let s = '';
  if (t < 53) {
    const lt = t - 49.2;
    let w = `<rect width="1080" height="1920" fill="url(#homeWall)"/><rect width="1080" height="1920" fill="#07080F" opacity=".45"/>`;
    w += nightWindow(80, 340, 260, 340, t, '#0C1226');
    // katil bayi
    w += `<rect x="560" y="880" width="460" height="300" rx="12" fill="#3E445E"/>`;
    for (let i = 0; i < 9; i++) w += `<rect x="${580 + i * 50}" y="760" width="12" height="320" fill="#5A607C"/>`;
    w += `<rect x="560" y="740" width="460" height="24" rx="10" fill="#6A7090"/>`;
    w += G('translate(790,920) scale(.6) rotate(-90)', baby({ mode: 'bundle', sleep: true, t, wrap: '#AFC0DA' }));
    w += `<rect x="460" y="1060" width="80" height="140" rx="10" fill="#B85A4A"/><rect x="474" y="1030" width="52" height="40" rx="6" fill="#E8E2D6"/><rect x="470" y="1110" width="60" height="40" fill="#F3EDE2"/>`;
    w += `<rect x="0" y="1300" width="1080" height="620" fill="url(#homeFloor)"/>`;
    w += G('translate(300,1180) scale(1.2)', hafiz({ expr: 'sad', lid: .4, look: [6, 12], mouth: mouthFor('hafiz', t), blink: false, bags: .9, stubble: .35, stream: clamp(lt / 1.5), t, gloom: .4 }) + photoFrame(40, 330, .7, -8) + hand(-60, 380, 40, .5) + hand(140, 380, -40, .5));
    s += G(cam(450, 1100, lerp(1, 1.08, lt / 3.8)), w);
  } else {
    const lt = t - 53;
    let w = `<rect width="1080" height="1920" fill="#14161F"/>` + bokeh(t, 8, 61, ['#5A6280', '#3A4058'], [0, 0, 1080, 1300], 40, 100, .3);
    w += G('translate(540,860) scale(2.55)', hafiz({ expr: 'sad', brow: 'sad', lid: .35, look: [0, 10], mouth: mouthFor('hafiz', t), blink: false, bags: .9, stubble: .35, stream: 1, t }));
    w += photoFrame(560, 1640, 1.35, 4);
    s += G(cam(540, 1000, lerp(1, 1.07, lt / 4.6)), w);
  }
  return s + `<rect width="1080" height="1920" fill="url(#vignetteHeavy)"/>`;
}

/* ---------- BABAK 7: nasihat seorang kawan (57.6–75.9) ---------- */
function dawnRoom(t, k) {
  // k: 0..1 kekuatan cahaya fajar
  let s = `<rect width="1080" height="1920" fill="url(#homeWall)"/><rect width="1080" height="1920" fill="#07080F" opacity="${f1((.45 - k * .3) * 100) / 100}"/>`;
  s += `<rect x="380" y="300" width="320" height="400" rx="8" fill="url(#dawnSky)" stroke="#5A4A50" stroke-width="12"/><line x1="540" y1="300" x2="540" y2="700" stroke="#5A4A50" stroke-width="9"/>`;
  s += `<polygon points="380,700 700,700 1080,1700 0,1700" fill="#FFB067" opacity="${f1(k * 22) / 100}"/>`;
  s += `<circle cx="540" cy="500" r="${f1(200 + k * 120)}" fill="#FFB067" opacity="${f1(k * 35) / 100}" filter="url(#blur30)"/>`;
  s += `<rect x="0" y="1300" width="1080" height="620" fill="url(#homeFloor)"/>`;
  return s;
}
function foodBag(x, y, s) {
  return G(`translate(${x},${y}) scale(${s})`, `<path d="M-90,-60 L90,-60 L110,120 L-110,120Z" fill="#F2F0EA" opacity=".92"/><path d="M-50,-60 Q-50,-120 0,-120 Q50,-120 50,-60" stroke="#E2DED4" stroke-width="12" fill="none"/>` +
    `<rect x="-70" y="10" width="140" height="70" rx="10" fill="#E8A44A" opacity=".7"/>`);
}
function scene7(t) {
  let s = '';
  const k = p(t, 57.6, 75.9);
  if (t < 59.2) {
    const lt = t - 57.6, open = eio(p(lt, .4, 1.4));
    let w = `<rect width="1080" height="1920" fill="#0B0C14"/>`;
    w += `<rect x="300" y="420" width="480" height="1100" fill="#FFC58A"/><circle cx="540" cy="900" r="420" fill="#FFC58A" opacity=".35" filter="url(#blur30)"/>`;
    w += `<polygon points="300,1520 780,1520 1080,1920 0,1920" fill="#FFC58A" opacity="${f1(open * 30) / 100}"/>`;
    w += G('translate(540,1020) scale(1.5)', cechwar({ expr: 'neutral', brow: 'sad', mouth: 0, blink: false }), `opacity="${f1(open * 100) / 100}" filter="url(#silWarm)"`);
    w += foodBag(700, 1380, .9);
    w += `<path d="M300,420 L${f1(300 + 480 * (1 - open))},${f1(420 - open * 40)} L${f1(300 + 480 * (1 - open))},${f1(1520 + open * 40)} L300,1520Z" fill="#3A2E2A"/>`;
    s += w;
  } else if (t < 69.3) {
    const lt = t - 59.2;
    let w = dawnRoom(t, k);
    w += G('translate(300,1080) scale(1.25)', hafiz({ expr: 'sad', lid: .35, look: [8, 6], mouth: 0, blink: blinkAt(t, 2), bags: .85, stubble: .35, tear: .5 }));
    w += G('translate(770,1060) scale(1.3)', cechwar({ expr: 'neutral', brow: lt > 6 ? 'up' : 'sad', mouth: mouthFor('cechwar', t), blink: blinkAt(t, 5), look: [-8, 4] }) + hand(-170, 330, 30, .6));
    w += foodBag(540, 1560, .85);
    s += G(cam(540, 1050, lerp(1, 1.06, lt / 10.1)), w);
  } else if (t < 72.4) {
    let w = dawnRoom(t, k);
    w += G('translate(500,950) scale(2.3)', hafiz({ expr: 'sad', brow: 'up', lid: .2, look: [10, 0], mouth: mouthFor('hafiz', t), blink: blinkAt(t, 3), bags: .8, stubble: .35, tear: .4 }));
    s += G(cam(540, 1000, lerp(1.04, 1.0, p(t, 69.3, 72.4))), w);
  } else {
    let w = dawnRoom(t, k);
    const ph = `<g transform="translate(80,290) rotate(-12)"><rect x="-70" y="-120" width="140" height="240" rx="18" fill="#111"/><rect x="-60" y="-108" width="120" height="216" rx="12" fill="#FFF3E2"/>` +
      `<rect x="-36" y="-50" width="72" height="66" rx="10" fill="#E8A44A"/><path d="M-20,-50 Q-20,-74 0,-74 Q20,-74 20,-50" stroke="#C9822A" stroke-width="6" fill="none"/>` +
      `<rect x="-44" y="40" width="88" height="14" rx="7" fill="#E0D4C2"/><rect x="-30" y="64" width="60" height="12" rx="6" fill="#E0D4C2"/></g>`;
    w += G('translate(560,960) scale(2.2)', cechwar({ expr: 'smile', mouth: mouthFor('cechwar', t), blink: blinkAt(t, 4), look: [-6, 2], blush: .25 }) + ph + hand(80, 390, -10, .6, '', '#E3B998', '#C9997A'));
    s += G(cam(540, 1000, lerp(1.0, 1.05, p(t, 72.4, 75.9))), w);
  }
  return s + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
}

/* ---------- BABAK 8: mula dari sifar (75.9–85) ---------- */
function profileUI(X, Y, W, H, followers, views, name = '@ayah.adam') {
  let s = `<rect x="${X}" y="${Y}" width="${W}" height="${H}" fill="#F4F5F8"/>`;
  s += `<circle cx="${X + W / 2}" cy="${Y + 230}" r="90" fill="#D8DEEA"/>` + G(`translate(${X + W / 2},${Y + 240}) scale(.42)`, hafiz({ expr: 'smile', mouth: 0, bags: .3 }));
  s += `<rect x="${X + W / 2 - 92}" y="${Y + 138}" width="184" height="184" rx="92" fill="none" stroke="#fff" stroke-width="8"/>`;
  s += txt(X + W / 2, Y + 380, name, 38, '#22243A');
  [['0', 'Mengikuti'], [fmt(followers), 'Follower'], ['0', 'Suka']].forEach(([n, l], i) => {
    const cx = X + W * (.2 + i * .3);
    s += txt(cx, Y + 470, n, 50, '#22243A') + `<text x="${cx}" y="${Y + 510}" font-family="Poppins" font-weight="600" font-size="26" fill="#7A7D92" text-anchor="middle">${l}</text>`;
  });
  s += `<rect x="${X + 40}" y="${Y + 560}" width="${W - 80}" height="4" fill="#E2E4EC"/>`;
  s += `<rect x="${X + 40}" y="${Y + 600}" width="${(W - 100) / 3}" height="300" rx="10" fill="#C9D3E6"/>` + eyeIcon(X + 80, Y + 870, .9, '#fff') +
    `<text x="${X + 108}" y="${Y + 882}" font-family="Poppins" font-weight="800" font-size="30" fill="#fff">${views}</text>`;
  for (let i = 1; i < 3; i++) s += `<rect x="${X + 40 + i * ((W - 100) / 3 + 10)}" y="${Y + 600}" width="${(W - 100) / 3}" height="300" rx="10" fill="#E6E8EE"/>`;
  return s;
}
function scene8(t) {
  let s = '';
  if (t < 80) {
    const lt = t - 75.9;
    let w = `<rect width="1080" height="1920" fill="#2A2630"/><circle cx="540" cy="900" r="520" fill="#E8A44A" opacity=".12" filter="url(#blur30)"/>`;
    const X = 230, Y = 300, PW = 620, PH = 1240;
    w += phoneBody(X, Y, PW, PH, profileUI(X, Y, PW, PH, 0, '3'), 'ph8', .06);
    w += `<rect x="440" y="1540" width="200" height="200" fill="#3A3540"/><rect x="380" y="1700" width="320" height="40" rx="10" fill="#3A3540"/>`;
    s += G(cam(540, 900, lerp(1, 1.1, eio(p(lt, 0, 4.1)))), w);
    const sb = back(p(t, 77.3, 77.8));
    if (sb > 0) s += G(`translate(540,330) scale(${f1(sb * 100) / 100})`, `<rect x="-230" y="-60" width="460" height="110" rx="55" fill="#E5484D"/>` + txt(0, 20, 'Follower: 0', 58, '#fff'));
  } else {
    const lt = t - 80, cd = t < 82.7 ? eio(p(t, 80.2, 80.8)) : 1 - eio(p(t, 82.7, 83.3));
    let w = dawnRoom(t, .35);
    w += `<rect x="0" y="1300" width="1080" height="80" fill="#6A4A3A"/><rect x="0" y="1380" width="1080" height="540" fill="#4E3628"/>`;
    // buaian Adam
    w += `<path d="M720,1180 Q880,1320 1040,1180" stroke="#8A6A50" stroke-width="18" fill="#B8957A"/>` + G('translate(880,1180) scale(.5)', baby({ mode: 'bundle', sleep: true, t, wrap: '#C9D8EE' }));
    w += G('translate(420,1000) scale(1.45)', hafiz({ expr: cd > .5 ? 'down' : 'neutral', brow: t > 83 ? 'firm' : 'sad', lid: .2, look: [0, 4], mouth: mouthFor('hafiz', t), blink: blinkAt(t, 2), bags: .7, stubble: .3, cap: '#3A4A6A', capDown: cd, blush: cd * .5 }));
    w += `<g transform="translate(250,1420)"><rect x="-70" y="-130" width="140" height="240" rx="20" fill="#18181F"/><circle cx="40" cy="-100" r="12" fill="#2A2A36"/><rect x="-10" y="110" width="20" height="120" fill="#555"/><rect x="-60" y="220" width="120" height="16" rx="8" fill="#555"/></g>`;
    s += G(cam(460, 1050, lerp(1, 1.08, lt / 5)), w);
  }
  return s + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
}

/* ---------- BABAK 9: jatuh bangun (85–97.8) ---------- */
function scene9(t) {
  let s = '';
  if (t < 87) {
    let w = `<rect width="1080" height="1920" fill="#14151F"/>`;
    const X = 230, Y = 300, PW = 620, PH = 1240;
    let inner = `<rect x="${X}" y="${Y}" width="${PW}" height="${PH}" fill="#2B3350"/>` + G(`translate(${X + PW / 2},${Y + 520}) scale(1.0)`, hafiz({ expr: 'smile', mouth: 0, bags: .5, cap: '#3A4A6A' }));
    inner += `<rect x="${X}" y="${Y + PH - 420}" width="${PW}" height="420" fill="#F4F5F8"/>` + `<text x="${X + 40}" y="${Y + PH - 350}" font-family="Poppins" font-weight="800" font-size="32" fill="#22243A">Komen (0)</text>` +
      `<text x="${X + PW / 2}" y="${Y + PH - 200}" font-family="Poppins" font-weight="600" font-size="30" fill="#9A9DB2" text-anchor="middle">Tiada komen lagi</text>`;
    inner += `<rect x="${X + 30}" y="${Y + 90}" width="210" height="64" rx="32" fill="#000" opacity=".45"/>` + eyeIcon(X + 74, Y + 122, 1) + `<text x="${X + 104}" y="${Y + 135}" font-family="Poppins" font-weight="800" font-size="34" fill="#fff">0 view</text>`;
    w += phoneBody(X, Y, PW, PH, inner, 'ph9a', .05);
    s += G(cam(540, 900, lerp(1, 1.04, p(t, 85, 87))), w);
  } else if (t < 91.9) {
    const lt = t - 87;
    let w = `<rect width="1080" height="1920" fill="#06070F"/>`;
    const X = 200, Y = 220, PW = 680, PH = 1340;
    let inner = `<rect x="${X}" y="${Y}" width="${PW}" height="${PH}" fill="#F3F4F8"/><rect x="${X}" y="${Y}" width="${PW}" height="${PH}" fill="#000" opacity=".45"/>`;
    inner += `<rect x="${X + 50}" y="${Y + 620}" width="${PW - 100}" height="440" rx="36" fill="#fff"/>` + txt(540, Y + 720, 'Padam akaun?', 50, '#22243A') +
      `<text x="540" y="${Y + 790}" font-family="Poppins" font-weight="600" font-size="28" fill="#7A7D92" text-anchor="middle">Semua video anda akan hilang.</text>` +
      `<rect x="${X + 90}" y="${Y + 900}" width="230" height="100" rx="50" fill="${t > 91.0 ? '#C9CBD6' : '#E6E7EE'}"/>` + txt(X + 205, Y + 965, 'Batal', 34, '#55586E') +
      `<rect x="${X + PW - 320}" y="${Y + 900}" width="230" height="100" rx="50" fill="#E5484D"/>` + txt(X + PW - 205, Y + 965, 'Padam', 34, '#fff');
    const nb = back(p(t, 87.1, 87.5));
    inner += G(`translate(0,${f1((1 - nb) * -300)})`, `<rect x="${X + 30}" y="${Y + 80}" width="${PW - 60}" height="210" rx="30" fill="#fff" opacity=".97"/>` +
      G(`translate(${X + 110},${Y + 185}) scale(.3)`, cechwar({ expr: 'smile', mouth: 0 })) +
      `<text x="${X + 190}" y="${Y + 160}" font-family="Poppins" font-weight="800" font-size="32" fill="#22243A">Cechwar</text>` +
      `<text x="${X + 190}" y="${Y + 205}" font-family="Poppins" font-weight="600" font-size="25" fill="#55586E">Kita cari rezeki untuk keluarga, Fiz.</text>` +
      `<text x="${X + 190}" y="${Y + 243}" font-family="Poppins" font-weight="600" font-size="25" fill="#55586E">Tak payah malu. Jangan mengalah.</text>`);
    const vib = t > 87.1 && t < 87.6 ? Math.sin(t * 90) * 6 : 0;
    w += G(`translate(${f1(vib)},0)`, phoneBody(X, Y, PW, PH, inner, 'ph9b', .1));
    // jari: hampir tekan Padam, kemudian beralih ke Batal
    const app = eio(p(lt, 0, 1.6)), mv = eio(p(t, 90.2, 90.9)), press = t > 90.95 && t < 91.3 ? 20 : 0;
    const fx = lerp(X + PW - 205, X + 205, mv), fy = lerp(1950, 1160, app) + press + Math.sin(t * 30) * 2 * app * (1 - mv);
    w += G(`translate(${f1(fx)},${f1(fy)})`, `<rect x="-38" y="0" width="76" height="560" rx="38" fill="${SKIN}" stroke="${SKIN_S}" stroke-width="3"/><rect x="-24" y="14" width="48" height="56" rx="20" fill="#FBE9DE"/><rect x="-120" y="300" width="240" height="420" rx="90" fill="${SKIN}"/>`);
    s += G(cam(540, 1000, lerp(1, 1.08, eio(p(lt, 0, 4.9)))), w) + `<rect width="1080" height="1920" fill="url(#vignetteHeavy)"/>`;
  } else {
    const lt = t - 91.9;
    const steps = [[91.9, 0], [93.6, 12], [94.6, 87], [95.6, 87]];
    let n = 0; for (const [a, v] of steps) if (t >= a) n = v;
    const day = Math.floor(lt / 1.6);
    const tints = ['#2A2E48', '#5A4A50', '#3A4660', '#6A5246'];
    let w = `<rect width="1080" height="1920" fill="${tints[day % 4]}"/>`;
    w += `<rect x="0" y="1300" width="1080" height="620" fill="#2A2228"/>`;
    w += `<circle cx="${f1(200 + (lt * 120) % 700)}" cy="420" r="70" fill="#FFE2A8" opacity=".3"/>`;
    w += G('translate(650,1060) scale(1.35)', hafiz({ expr: 'smile', brow: 'firm', mouth: .1 + .12 * Math.max(0, Math.sin(t * 9)), blink: blinkAt(t, 3), bags: .6, stubble: .25, look: [0, 0] }) +
      `<g transform="translate(-210,300) rotate(-10)"><rect x="-55" y="-100" width="110" height="190" rx="16" fill="#18181F"/></g>` + hand(-200, 330, -20, .6));
    if (t < 94.6) w += `<path d="M120,1260 Q260,1380 400,1260" stroke="#8A6A50" stroke-width="16" fill="#B8957A"/>` + G('translate(260,1260) scale(.45)', baby({ mode: 'bundle', sleep: true, t }));
    else w += G('translate(250,1320) scale(.95)', baby({ mode: 'sit', t, wrap: '#AFC8E6' }));
    s += G(cam(540, 1000, 1.02), w);
    const pop = back(clamp((t - [91.9, 93.6, 94.6].filter(a => t >= a).pop()) / .35));
    s += G(`translate(540,360) scale(${f1(pop * 100) / 100})`, `<rect x="-240" y="-90" width="480" height="170" rx="40" fill="#0E1022" opacity=".8"/>` +
      `<text x="0" y="-36" font-family="Poppins" font-weight="600" font-size="30" fill="#C9D3FF" text-anchor="middle" letter-spacing="6">FOLLOWER</text>` + txt(0, 50, fmt(n), 90, '#FFF3DD'));
  }
  return s + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
}

/* ---------- BABAK 10: bangkit (97.8–106.6) ---------- */
function scene10(t) {
  let s = '';
  if (t < 99.4) {
    const lt = t - 97.8, on = p(t, 98.0, 98.15);
    let w = `<rect width="1080" height="1920" fill="#3A2A22"/>`;
    let inner = `<rect x="240" y="260" width="600" height="1300" fill="#0C0D14"/><rect x="240" y="260" width="600" height="1300" fill="url(#lockWarm)" opacity="${on}"/>`;
    inner += `<text x="540" y="560" font-family="Poppins" font-weight="600" font-size="130" fill="#fff" text-anchor="middle" opacity="${on}">9:14</text>`;
    const bn = back(p(t, 98.15, 98.5));
    inner += G(`translate(0,${f1((1 - bn) * -260)})`, `<rect x="270" y="680" width="540" height="170" rx="34" fill="#fff" opacity=".96"/>` +
      `<circle cx="340" cy="765" r="38" fill="#F2C14E"/><path d="M322,752 L358,752 L352,784 L328,784Z M330,752 Q340,730 350,752" fill="none" stroke="#7A5A10" stroke-width="5"/>` +
      `<text x="400" y="755" font-family="Poppins" font-weight="800" font-size="32" fill="#22243A">Komisen pertama</text>` +
      `<text x="400" y="800" font-family="Poppins" font-weight="600" font-size="26" fill="#55586E">telah diterima. Tahniah!</text>`);
    w += phoneBody(226, 246, 628, 1328, inner, 'ph10', .25 * on);
    if (on > 0) w += `<circle cx="540" cy="900" r="${f1(200 + (t - 98.1) * 500)}" fill="none" stroke="#FFE3A0" stroke-width="10" opacity="${f1(clamp(1 - (t - 98.1) * 1.5) * 100) / 100}"/>` + sparkles(t, 18, 81, [120, 300, 840, 1200], '#FFE9B0', 24);
    s += G(cam(540, 900, lerp(1.0, 1.06, lt / 1.6)), w);
  } else if (t < 103.4) {
    const lt = t - 99.4;
    let w = `<rect width="1080" height="1920" fill="url(#hopeBG)"/>` + bokeh(t, 16, 91, ['#FFD9A0', '#FFC27A', '#FFF0D0'], [0, 0, 1080, 1920], 30, 90, .25);
    w += sparkles(t, 12, 93, [80, 200, 920, 900], '#FFF3D0', 16);
    w += G(`translate(540,${f1(900 + Math.sin(t * 1.5) * 4)}) scale(2.45)`, hafiz({ expr: 'cry', stream: clamp(lt / 1.2), t, mouth: Math.max(.12, mouthFor('hafiz', t)), blush: .4, bags: .4, stubble: .25 }));
    s += G(cam(540, 950, lerp(1.0, 1.07, eio(p(lt, 0, 4)))), w);
  } else {
    const lt = t - 103.4;
    let w = `<rect width="1080" height="1920" fill="url(#hopeBG)"/>`;
    w += `<rect x="0" y="1300" width="1080" height="620" fill="#8A6A50"/><ellipse cx="540" cy="1480" rx="460" ry="120" fill="#C98B5A"/>`;
    w += G('translate(360,1050) scale(1.3)', hafiz({ expr: 'smile', closed: 'happy', tear: .7, mouth: mouthFor('hafiz', t), blush: .4, bags: .4, stubble: .25 }));
    w += G(`translate(760,${f1(1300 - Math.abs(Math.sin(t * 5)) * 8)}) scale(1.05)`, baby({ mode: 'sit', laugh: t > 106.1 || lt < 1.4, t, wrap: '#F2D08A' }));
    const cb = back(p(t, 103.6, 104.0));
    w += G(`translate(540,420) scale(${f1(cb * 100) / 100})`, `<rect x="-260" y="-90" width="520" height="170" rx="40" fill="#5A3A22" opacity=".7"/>` +
      `<text x="0" y="-36" font-family="Poppins" font-weight="600" font-size="30" fill="#FFE3B8" text-anchor="middle" letter-spacing="6">FOLLOWER</text>` + txt(0, 50, '1,000', 90, '#FFF6E0', 'filter="url(#glow)"'));
    w += sparkles(t, 10, 95, [120, 260, 840, 400], '#FFF3D0', 18);
    s += G(cam(540, 1050, lerp(1.04, 1.0, lt / 3.2)), w);
  }
  return s + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
}

/* ---------- BABAK 11: ramai yang menyokong (106.6–115.5) ---------- */
const COMMENTS = [['Kak Lina', 'Semangat, bang!'], ['Aiman', 'Doakan Adam sihat selalu'], ['Ummi Hana', 'Saya pun ayah tunggal. Terima kasih'],
  ['Farid', 'Jangan mengalah, bang!'], ['Siti', 'Adam comel sangat'], ['Pak Long', 'Rezeki halal, insya-Allah berkat'], ['Nurul', 'Teruskan, kami sokong!'], ['Hakim', 'Semoga dipermudahkan']];
function scene11(t) {
  const lt = t - 106.6;
  let w = `<rect width="1080" height="1920" fill="url(#hopeBG)"/>`;
  const X = 170, Y = 230, PW = 740, PH = 1440;
  let inner = `<rect x="${X}" y="${Y}" width="${PW}" height="${PH}" fill="url(#liveBG)"/>`;
  inner += `<rect x="${X}" y="${Y + 780}" width="${PW * .72 + 10}" height="${PH - 780}" fill="#5B6680"/>`;
  inner += G(`translate(${X + PW * .36},${Y + 430}) scale(1.1)`, hafiz({ expr: 'smile', mouth: .08 + .12 * Math.max(0, Math.sin(t * 8)), blink: blinkAt(t, 4), bags: .3, stubble: .25, blush: .3 }));
  inner += G(`translate(${X + PW * .76},${Y + 640}) scale(.8)`, baby({ mode: 'sit', wave: true, laugh: true, t, wrap: '#F2D08A' }));
  inner += `<rect x="${X}" y="${Y + PH - 820}" width="${PW}" height="820" fill="url(#fadeDown)"/>`;
  inner += `<rect x="${X + 36}" y="${Y + 80}" width="120" height="54" rx="12" fill="#EA4459"/>` + txt(X + 96, Y + 119, 'LIVE', 32, '#fff');
  inner += `<rect x="${X + 170}" y="${Y + 80}" width="170" height="54" rx="12" fill="#000" opacity=".4"/>` + eyeIcon(X + 205, Y + 107, .8) + `<text x="${X + 232}" y="${Y + 119}" font-family="Poppins" font-weight="800" font-size="28" fill="#fff">${fmt(lerp(120, 2480, eio(p(lt, 0, 8))))}</text>`;
  // komen naik
  COMMENTS.forEach(([nm, c], i) => {
    const a = .2 + i * 1.05, k = p(lt, a, a + .4); if (k <= 0) return;
    const age = lt - a, y = Y + PH - 300 - age * 105;
    if (y < Y + PH - 700) return;
    const op = clamp(k) * clamp((y - (Y + PH - 700)) / 120);
    const wd = Math.max(nm.length, c.length) * 17 + 120;
    inner += `<g opacity="${f1(op * 100) / 100}"><rect x="${X + 30}" y="${f1(y - 50)}" width="${wd}" height="92" rx="24" fill="#000" opacity=".35"/>` +
      `<circle cx="${X + 70}" cy="${f1(y - 4)}" r="24" fill="${['#F2B46A', '#8FB8E8', '#E88FA8', '#8FD0A8'][i % 4]}"/>` +
      `<text x="${X + 108}" y="${f1(y - 14)}" font-family="Poppins" font-weight="800" font-size="24" fill="#FFE3B8">${nm}</text>` +
      `<text x="${X + 108}" y="${f1(y + 22)}" font-family="Poppins" font-weight="600" font-size="28" fill="#fff">${c}</text></g>`;
  });
  for (let i = 0; i < 10; i++) {
    const ph = ((lt * .6 + rnd(i * 3)) % 1), x = X + PW - 90 + Math.sin(lt * 2 + i) * 30, y = Y + PH - 140 - ph * 700;
    inner += `<path d="M0,10 C-22,-8 -14,-28 0,-16 C14,-28 22,-8 0,10Z" transform="translate(${f1(x)},${f1(y)}) scale(${f1((1.2 + rnd(i) * .8) * 100) / 100})" fill="${['#FF5F7E', '#FFB45F', '#FF8FB0'][i % 3]}" opacity="${f1((1 - ph) * 90) / 100}"/>`;
  }
  w += phoneBody(X, Y, PW, PH, inner, 'ph11', .15);
  const fc = lerp(1000, 12480, eio(p(lt, .5, 8.5)));
  w += `<rect x="${X + PW - 330}" y="${Y + 80}" width="290" height="54" rx="12" fill="#5A3A22" opacity=".75"/>` + txt(X + PW - 185, Y + 118, `${fmt(fc)} follower`, 28, '#FFF3DD');
  return G(cam(540, 960, lerp(1.0, 1.05, lt / 8.9)), w) + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
}

/* ---------- BABAK 12: penutup (115.5–125.6) ---------- */
function scene12(t) {
  const lt = t - 115.5;
  let w = `<rect width="1080" height="1920" fill="url(#goldDawn)"/>`;
  w += `<circle cx="540" cy="${f1(1000 - lt * 12)}" r="170" fill="#FFF1C4" opacity=".9"/><circle cx="540" cy="${f1(1000 - lt * 12)}" r="380" fill="#FFE3A0" opacity=".35" filter="url(#blur30)"/>`;
  w += `<rect x="0" y="1180" width="1080" height="740" fill="#6A3E36" opacity=".6"/>`;
  for (let i = 0; i < 6; i++) w += `<path d="M${i * 200 - 60},1180 L${i * 200 + 40},${1080 - rnd(i) * 80} L${i * 200 + 140},1180Z" fill="#4A2A2A" opacity=".5"/>`;
  // bingkai tingkap
  w += `<rect x="120" y="260" width="840" height="1500" fill="none" stroke="#2A1A1E" stroke-width="40"/><line x1="540" y1="260" x2="540" y2="1100" stroke="#2A1A1E" stroke-width="24"/><line x1="120" y1="1100" x2="960" y2="1100" stroke="#2A1A1E" stroke-width="24"/>`;
  w += G('translate(560,1260) scale(1.5)', holdBaby({ expr: 'smile', mouth: 0, look: [0, 8] }, { sleep: true, t }), 'filter="url(#sil)"');
  w += dust(t, 30, 111, [0, 200, 1080, 1500], '#FFF1C8');
  let s = G(cam(540, 1100, lerp(1.0, 1.06, lt / 10)), w);
  const lines = [[116.1, 'Setiap affiliate ada', 'kisah jatuh bangun.'], [119.4, 'Jangan mengalah.', ''], [120.8, 'Jangan malu, kerana kita', 'mencari rezeki untuk keluarga.']];
  lines.forEach(([a, l1, l2], i) => {
    const k = fade(t, a, 125.4, .6); if (k <= 0) return;
    const y = 330 + i * 190 + (1 - eout(clamp((t - a) / .8))) * 30;
    s += `<g opacity="${f1(k * 100) / 100}">` + txt(540, y, l1, 54, '#FFF8EA', 'filter="url(#glowSoft)"') + (l2 ? txt(540, y + 70, l2, 54, '#FFF8EA', 'filter="url(#glowSoft)"') : '') + `</g>`;
  });
  const sm = fade(t, 122.6, 125.4, .6);
  s += `<text x="540" y="1700" font-family="Poppins" font-weight="600" font-size="28" fill="#FFF1D8" text-anchor="middle" opacity="${f1(sm * 90) / 100}">Diilhamkan daripada kisah realiti. Hasil setiap orang berbeza.</text>`;
  return s + `<rect width="1080" height="1920" fill="url(#vignette)" opacity=".7"/>`;
}

/* ---------- kad penutup (125.6–139) ---------- */
function brandPill(x, y, s) {
  return G(`translate(${x},${y}) scale(${s})`,
    `<rect x="-290" y="-50" width="580" height="100" rx="50" fill="#0E0B07" fill-opacity=".85" stroke="#C9A45A" stroke-width="3"/>` +
    G('translate(-215,0)', `<rect x="-30" y="-20" width="60" height="42" rx="7" fill="none" stroke="url(#gold)" stroke-width="4"/>` +
      `<path d="M-14,-20 L-8,-30 L8,-30 L14,-20" fill="none" stroke="url(#gold)" stroke-width="4"/>` +
      `<circle cx="0" cy="1" r="12" fill="none" stroke="url(#gold)" stroke-width="4"/><circle cx="20" cy="-11" r="3" fill="#E8C877"/>`) +
    `<text x="45" y="15" font-family="Poppins" font-weight="800" font-size="44" fill="url(#gold)" text-anchor="middle" letter-spacing="5">SYAFIQ STUDIO</text>`);
}
function endCard(t) {
  let w = `<rect width="1080" height="1920" fill="url(#endBG)"/>`;
  w += bokeh(t, 18, 91, ['#E8C877', '#C9A45A', '#FFB67A'], [0, 0, 1080, 1920], 16, 60, .16);
  w += dust(t, 30, 93, [0, 0, 1080, 1920], '#FFE9B8');
  const h = fade(t, 125.9, 150, .4);
  w += `<g opacity="${f1(h * 100) / 100}">` + txt(540, 205, 'Nak belajar buat video', 58, '#fff') +
    `<text x="540" y="280" font-family="Poppins" font-weight="800" font-size="58" fill="#fff" text-anchor="middle">guna <tspan fill="#E07B57">Claude AI</tspan>?</text></g>`;
  const k = back(p(t, 125.75, 126.45)), bob = Math.sin(t * 1.6) * 6;
  const cw = 440, ch = 780, cx = 540, cy = 750 + bob;
  w += G(`translate(${cx},${f1(cy)}) rotate(${f1(-3 + Math.sin(t * .9) * 1)}) scale(${f1(k * 100) / 100})`,
    `<rect x="${-cw / 2 - 30}" y="${-ch / 2 - 30}" width="${cw + 60}" height="${ch + 60}" rx="46" fill="#E8C877" opacity=".25" filter="url(#blur30)"/>` +
    `<defs><clipPath id="thumbClip"><rect x="${-cw / 2}" y="${-ch / 2}" width="${cw}" height="${ch}" rx="30"/></clipPath></defs>` +
    `<image href="../assets/thumb-tutorial-claude.jpg" x="${-cw / 2}" y="${-ch / 2}" width="${cw}" height="${ch}" clip-path="url(#thumbClip)" preserveAspectRatio="xMidYMid slice"/>` +
    `<rect x="${-cw / 2}" y="${-ch / 2}" width="${cw}" height="${ch}" rx="30" fill="none" stroke="url(#gold)" stroke-width="6"/>` +
    `<rect x="${-cw / 2 + 18}" y="${-ch / 2 + 18}" width="150" height="54" rx="8" fill="#EA4459"/>` +
    `<text x="${-cw / 2 + 93}" y="${-ch / 2 + 56}" font-family="Poppins" font-weight="800" font-size="32" fill="#fff" text-anchor="middle">Pinned</text>`);
  w += sparkles(t, 10, 97, [200, 340, 680, 840], '#FFF1C8', 20);
  const tp = fade(t, 128.7, 150, .4);
  w += `<text x="540" y="1230" font-family="Poppins" font-weight="600" font-size="38" fill="#E8C877" text-anchor="middle" opacity="${f1(tp * 100) / 100}">Tutorial PERCUMA di video pinned profil ↑</text>`;
  const b = back(p(t, 132.6, 133.2));
  w += brandPill(540, 1350, f1(b * 100) / 100);
  const f = back(p(t, 132.9, 133.5)), pulse = 1 + .04 * Math.sin(t * 5);
  w += G(`translate(540,1500) scale(${f1(f * pulse * 100) / 100})`, `<rect x="-370" y="-60" width="740" height="120" rx="60" fill="#EA4459"/>` + txt(0, 17, '+ FOLLOW @syafiq_studio', 44, '#fff', 'letter-spacing="1"'));
  const sp = fade(t, 134.3, 150, .5);
  w += `<text x="540" y="1650" font-family="Poppins" font-weight="600" font-size="36" fill="#FFF1D8" text-anchor="middle" opacity="${f1(sp * 100) / 100}">Sebarkan manfaat pada orang ramai</text>`;
  return w;
}

/* ---------- defs statik ---------- */
const DEFS = `<defs>
<radialGradient id="irisA" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#C98A4B"/><stop offset=".6" stop-color="#7A4524"/><stop offset="1" stop-color="#3B1E10"/></radialGradient>
<radialGradient id="irisS" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#8A6A55"/><stop offset=".6" stop-color="#4A3226"/><stop offset="1" stop-color="#1E140F"/></radialGradient>
<radialGradient id="irisC" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#B08050"/><stop offset=".6" stop-color="#6A4020"/><stop offset="1" stop-color="#2A160A"/></radialGradient>
<linearGradient id="gloom" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E1B40" stop-opacity=".85"/><stop offset="1" stop-color="#1E1B40" stop-opacity="0"/></linearGradient>
<linearGradient id="hospWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9C9E0"/><stop offset="1" stop-color="#8296B6"/></linearGradient>
<linearGradient id="hospFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C5D2E4"/><stop offset="1" stop-color="#7286A6"/></linearGradient>
<linearGradient id="hospClose" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2D2EA"/><stop offset="1" stop-color="#6A7EA2"/></linearGradient>
<radialGradient id="coolSpot"><stop offset="0" stop-color="#F2F8FF" stop-opacity=".45"/><stop offset="1" stop-color="#F2F8FF" stop-opacity="0"/></radialGradient>
<linearGradient id="homeWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A3050"/><stop offset="1" stop-color="#3A3F5E"/></linearGradient>
<linearGradient id="homeFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2A40"/><stop offset="1" stop-color="#14141F"/></linearGradient>
<linearGradient id="officeWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C4CCD6"/><stop offset="1" stop-color="#9AA4B2"/></linearGradient>
<linearGradient id="greySky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8E96A6"/><stop offset="1" stop-color="#B8BEC8"/></linearGradient>
<linearGradient id="cityNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A0B1E"/><stop offset="1" stop-color="#2A1E46"/></linearGradient>
<linearGradient id="stormSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A2036"/><stop offset="1" stop-color="#2E3650"/></linearGradient>
<linearGradient id="dawnSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3A66"/><stop offset=".6" stop-color="#E08A5A"/><stop offset="1" stop-color="#FFC27A"/></linearGradient>
<linearGradient id="lockWarm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9824A"/><stop offset="1" stop-color="#F2C46A"/></linearGradient>
<radialGradient id="hopeBG" cx=".5" cy=".4" r=".9"><stop offset="0" stop-color="#FFD9A6"/><stop offset=".6" stop-color="#D99A66"/><stop offset="1" stop-color="#8A5A44"/></radialGradient>
<linearGradient id="liveBG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8B884"/><stop offset="1" stop-color="#A8704C"/></linearGradient>
<linearGradient id="fadeDown" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>
<linearGradient id="goldDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5A8A"/><stop offset=".45" stop-color="#F2A86A"/><stop offset="1" stop-color="#FFE0A0"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6DC8E"/><stop offset="1" stop-color="#C9963E"/></linearGradient>
<radialGradient id="endBG" cx=".5" cy=".4" r=".9"><stop offset="0" stop-color="#3A2E3E"/><stop offset="1" stop-color="#0E0B14"/></radialGradient>
<radialGradient id="vignette" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#050816" stop-opacity=".75"/></radialGradient>
<radialGradient id="vignetteHeavy" cx=".5" cy=".55" r=".7"><stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></radialGradient>
<filter id="blur30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glowSoft" x="-20%" y="-60%" width="140%" height="220%"><feFlood flood-color="#5A2A1A" flood-opacity=".7"/><feComposite in2="SourceAlpha" operator="in"/><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="sil"><feFlood flood-color="#2A1820"/><feComposite in2="SourceAlpha" operator="in"/></filter>
<filter id="silWarm"><feFlood flood-color="#3A241C"/><feComposite in2="SourceAlpha" operator="in"/></filter>
</defs>`;

/* ---------- sari kata ---------- */
const CUES = [];
for (const v of TL.vo) for (const [a, b, tx] of v.cues) CUES.push({ a: v.at + a, b: v.at + b + .2, tx, who: v.who });
const LABEL = { hafiz: 'Hafiz', cechwar: 'Cechwar', bos: 'Bos' };
let lastSub = '';
function subtitle(t) {
  let html = '', cls = '';
  if (t < 115.5) {
    const c = CUES.find(c => t >= c.a && t < c.b);
    if (c) {
      cls = c.who;
      html = (LABEL[c.who] ? `<span class="who">${LABEL[c.who]}</span>` : '') + `<span class="txt">${c.tx}</span>`;
    }
  }
  const key = cls + html;
  if (key !== lastSub) { subEl.className = cls; subEl.innerHTML = html; lastSub = key; }
}

/* ---------- gred warna setiap babak (versi sedih: pudar & sejuk, emas di hujung) ---------- */
const GRADE = [
  [.55, '#9FB8E8', .16], [.5, '#7E8FB8', .14], [.3, '#8A9099', .12], [.65, '#5D6FA8', .08], [.45, '#6C7FA6', .14], [.25, '#5A5E6A', .16],
  [.55, '#E8A060', .08], [.6, '#D9A070', .06], [.6, '#C9A080', .06], [.75, '#F2B46A', .08], [.8, '#F2C27A', .08], [.88, '#F6D08A', .1], [1, '#000', 0]];

/* ---------- butiran filem ---------- */
const grain = document.getElementById('grain').getContext('2d');
const grainFrames = [];
for (let k = 0; k < 6; k++) {
  const img = grain.createImageData(540, 960);
  for (let i = 0; i < img.data.length; i += 4) { const v = Math.random() * 255; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }
  grainFrames.push(img);
}

const BOUNDS = TL.bounds;
const SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, endCard];
function renderFrame(t) {
  let i = BOUNDS.findIndex((b, k) => t >= b && t < BOUNDS[k + 1]);
  if (i < 0) i = SCENES.length - 1;
  let body = SCENES[i](t);
  let dip = 0;
  for (const b of BOUNDS.slice(1, -1)) dip = Math.max(dip, 1 - Math.abs(t - b) / .4);
  dip = Math.max(dip, 1 - t / .8, p(t, DUR - 1.0, DUR));
  const [sat, tint, top] = GRADE[i];
  const bars = i < 12 ? `<rect width="1080" height="150" fill="#000"/><rect y="1770" width="1080" height="150" fill="#000"/>` : '';
  svg.style.filter = `saturate(${sat}) contrast(1.04)`;
  svg.innerHTML = DEFS + body +
    (top ? `<rect width="1080" height="1920" fill="${tint}" opacity="${top}" style="mix-blend-mode:color"/>` : '') + bars +
    (dip > 0 ? `<rect width="1080" height="1920" fill="#000" opacity="${f1(clamp(dip) * 100) / 100}"/>` : '');
  subtitle(t);
  grain.putImageData(grainFrames[Math.floor(t * FPS) % grainFrames.length], 0, 0);
}
window.renderFrame = renderFrame;
window.FILM_DURATION = DUR;
const thumbImg = new Image(); thumbImg.src = '../assets/thumb-tutorial-claude.jpg';
window.FILM_READY = Promise.all([document.fonts.ready, thumbImg.decode().catch(() => null)]).then(() => true);

/* pratonton: ?t=12 untuk satu bingkai, tanpa parameter untuk main dengan audio */
const q = new URLSearchParams(location.search);
if (q.has('t')) renderFrame(parseFloat(q.get('t')));
else if (q.has('play') || !navigator.webdriver) {
  const fit = () => { const s = Math.min(innerWidth / 1080, innerHeight / 1920); document.getElementById('stage').style.transform = `scale(${s})`; };
  fit(); addEventListener('resize', fit);
  const audio = new Audio('../out/mix.m4a');
  const ui = document.getElementById('ui');
  ui.innerHTML = '<button id="pl">▶ Main</button>';
  let t0 = null;
  document.getElementById('pl').onclick = () => { audio.currentTime = 0; audio.play(); t0 = performance.now(); };
  const loop = () => { const t = t0 == null ? 3 : audio.currentTime; renderFrame(Math.min(t, DUR - .01)); requestAnimationFrame(loop); };
  loop();
}
})();
