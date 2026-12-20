/* 37 View · Kisah Aisyah — animasi kartun gaya anime (SVG, dilukis setiap bingkai).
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

/* Shahrul: suami, rambut anime. */
function boy(o) {
  let s = '';
  const B = o.baju || '#41618F';
  s += `<g transform="translate(0,-36)"><path d="M-255,380 C-246,250 -170,200 0,196 C170,200 246,250 255,380 Z" fill="${B}"/>` +
    `<path d="M-60,198 Q0,250 60,198" stroke="#2E4670" stroke-width="10" fill="none"/>` +
    `<path d="M-255,380 C-246,250 -170,200 -70,198 C-140,240 -175,310 -185,380Z" fill="#000" opacity=".15"/></g>`;
  s += `<rect x="-36" y="100" width="72" height="80" rx="20" fill="${SKIN_S}"/>`;
  s += `<path d="M-108,-10 C-118,-124 -44,-172 8,-168 C84,-164 122,-108 108,-10 Z" fill="#1E1B26"/>`;
  s += `<ellipse cx="-90" cy="22" rx="16" ry="24" fill="${SKIN}"/><ellipse cx="90" cy="22" rx="16" ry="24" fill="${SKIN_S}"/>`;
  s += `<path d="M-90,-40 C-92,40 -62,112 0,126 C62,112 92,40 90,-40 C84,-100 -84,-100 -90,-40 Z" fill="${SKIN}"/>`;
  s += `<path d="M90,-40 C92,40 62,112 0,126 C44,104 70,50 74,-30 Z" fill="${SKIN_S}" opacity=".5"/>`;
  s += `<path d="M-100,-14 L-84,-58 L-66,-22 L-50,-74 L-26,-34 L-4,-82 L18,-38 L42,-80 L60,-30 L84,-62 L100,-10 C108,-116 44,-156 0,-156 C-52,-156 -108,-116 -100,-14 Z" fill="#1E1B26"/>`;
  s += `<path d="M-70,-110 C-40,-140 20,-146 50,-128" stroke="#4A4560" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>`;
  s += eyesAndFace(o, { x: 38, y: 26, rx: 18, ry: 19, iris: 'url(#irisS)', skin: SKIN, browW: 9, browGap: 12, browC: '#1E1B26', lashW: 6, flick: false });
  s += `<path d="M-1,58 Q5,66 -4,68" stroke="${SKIN_S}" stroke-width="4" fill="none" stroke-linecap="round"/>`;
  s += blush({ blush: o.blush == null ? .18 : o.blush }, 54, 62);
  s += mouth(o, 92);
  return s;
}

function kid(x, y, s, t, flip = 1) {
  const br = Math.sin(t * 1.6 + x) * 2;
  return G(`translate(${x},${y}) scale(${s * flip},${s})`,
    `<circle cx="0" cy="0" r="42" fill="#E9C9B2"/><path d="M-44,-4 C-44,-50 44,-50 44,-4 C30,-26 -30,-26 -44,-4Z" fill="#1E1B26"/>` +
    `<path d="M-22,6 q8,6 16,0 M8,6 q8,6 16,0" stroke="#3a2a28" stroke-width="3" fill="none" stroke-linecap="round"/>` +
    `<ellipse cx="-24" cy="18" rx="8" ry="4" fill="#F59AA0" opacity=".4"/>` +
    `<path d="M-70,30 C-60,${f1(10 + br)} 120,${f1(8 + br)} 150,30 L150,90 L-70,90Z" fill="#7C8FC4"/>`);
}

function hand(x, y, rot, s, extra = '') {
  return G(`translate(${f1(x)},${f1(y)}) rotate(${rot}) scale(${s})`,
    `<rect x="-42" y="-30" width="84" height="96" rx="36" fill="${SKIN}"/>` +
    [0, 1, 2, 3].map(i => `<rect x="${-42 + i * 21}" y="-70" width="20" height="56" rx="10" fill="${SKIN}" stroke="${SKIN_S}" stroke-width="2"/>`).join('') +
    `<ellipse cx="-46" cy="6" rx="15" ry="34" transform="rotate(-28 -46 6)" fill="${SKIN}" stroke="${SKIN_S}" stroke-width="2"/>` + extra);
}

function bottle(x, y, s, rot = 0) {
  return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,
    `<path d="M-10,-120 Q0,-150 10,-120 L14,-96 L-14,-96Z" fill="#F4C9A0"/>` +
    `<rect x="-34" y="-100" width="68" height="26" rx="8" fill="#8EC5E8"/>` +
    `<rect x="-30" y="-76" width="60" height="150" rx="22" fill="#F7FBFF" opacity=".95" stroke="#BFD9EC" stroke-width="3"/>` +
    `<rect x="-26" y="-20" width="52" height="90" rx="18" fill="#FFF6E6"/>` +
    [-50, -30, -10, 10].map(yy => `<line x1="-30" y1="${yy}" x2="-14" y2="${yy}" stroke="#8EC5E8" stroke-width="3"/>`).join(''));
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

/* ---------- latar ---------- */
function kitchenBG(t) {
  let s = `<rect width="1080" height="1920" fill="url(#nightWall)"/>`;
  // tingkap dengan bulan
  s += `<rect x="690" y="330" width="300" height="360" rx="14" fill="#0E1736" stroke="#3B4670" stroke-width="12"/>`;
  s += `<circle cx="900" cy="430" r="46" fill="#F7EFC8"/><circle cx="918" cy="418" r="40" fill="#0E1736"/>`;
  s += sparkles(t, 8, 3, [700, 340, 280, 330], '#DDE6FF', 7);
  s += `<line x1="840" y1="330" x2="840" y2="690" stroke="#3B4670" stroke-width="10"/><line x1="690" y1="510" x2="990" y2="510" stroke="#3B4670" stroke-width="10"/>`;
  // kabinet atas
  for (let i = 0; i < 2; i++) s += `<rect x="${360 + i * 160}" y="250" width="150" height="300" rx="8" fill="#26304F" stroke="#1A2240" stroke-width="6"/><rect x="${360 + i * 160 + 120}" y="380" width="10" height="50" rx="5" fill="#8A93B8"/>`;
  // pintu ke bilik anak
  s += `<rect x="40" y="560" width="290" height="700" fill="#0B1022"/>`;
  s += `<rect x="40" y="560" width="290" height="700" fill="none" stroke="#2D3760" stroke-width="16"/>`;
  s += `<rect x="60" y="1120" width="250" height="130" rx="20" fill="#1D2647"/>`;
  s += kid(120, 1110, .8, t) + kid(230, 1118, .72, t + 1, -1);
  const zt = (t % 3) / 3;
  s += `<text x="${f1(250 + zt * 30)}" y="${f1(1040 - zt * 90)}" font-family="Poppins" font-weight="800" font-size="${f1(30 + zt * 16)}" fill="#AFC0FF" opacity="${f1((1 - zt) * 80) / 100}">z</text>`;
  s += `<text x="${f1(200 + zt * 20)}" y="${f1(990 - zt * 70)}" font-family="Poppins" font-weight="800" font-size="${f1(22 + zt * 12)}" fill="#AFC0FF" opacity="${f1((1 - zt) * 60) / 100}">z</text>`;
  // kabinet bawah dan kaunter
  s += `<rect x="330" y="930" width="760" height="34" fill="#3A4466"/>`;
  s += `<rect x="330" y="964" width="760" height="300" fill="#232C4A"/>`;
  for (let i = 0; i < 4; i++) s += `<rect x="${350 + i * 182}" y="985" width="165" height="255" rx="8" fill="#28324F" stroke="#1A2240" stroke-width="5"/><rect x="${350 + i * 182 + 70}" y="1010" width="26" height="8" rx="4" fill="#8A93B8"/>`;
  s += `<rect x="0" y="1260" width="1080" height="660" fill="url(#nightFloor)"/>`;
  for (let i = 0; i < 9; i++) s += `<line x1="${i * 140 - 100}" y1="1920" x2="${540 + (i - 4) * 50}" y2="1260" stroke="#232A45" stroke-width="3"/>`;
  return s;
}

function lampCone(x, y, t, op = .32) {
  const sw = Math.sin(t * .9) * 1.6;
  return G(`rotate(${f1(sw)} ${x} 0)`,
    `<line x1="${x}" y1="0" x2="${x}" y2="${y - 40}" stroke="#11152A" stroke-width="5"/>` +
    `<polygon points="${x - 180},${y + 40} ${x + 180},${y + 40} ${x + 560},1920 ${x - 560},1920" fill="url(#cone)" opacity="${op}"/>` +
    `<path d="M${x - 70},${y + 30} L${x - 34},${y - 40} L${x + 34},${y - 40} L${x + 70},${y + 30}Z" fill="#3B3550"/>` +
    `<ellipse cx="${x}" cy="${y + 32}" rx="42" ry="14" fill="#FFE7A8"/>` +
    `<circle cx="${x}" cy="${y + 32}" r="110" fill="#FFD37A" opacity=".25" filter="url(#blur30)"/>`);
}

function paper(x, y, rot, w, h, title, amt, c = '#F6F1E7') {
  return G(`translate(${x},${y}) rotate(${rot})`,
    `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="6" fill="${c}" stroke="#CFC6B4" stroke-width="2"/>` +
    `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h * .18}" rx="6" fill="#E9A5A5" opacity=".7"/>` +
    `<text x="0" y="${-h / 2 + h * .13}" font-family="Poppins" font-weight="800" font-size="${f1(h * .09)}" fill="#7A2E2E" text-anchor="middle">${title}</text>` +
    [0.32, 0.44, 0.56].map(k => `<rect x="${-w / 2 + 16}" y="${f1(-h / 2 + h * k)}" width="${f1(w * .6)}" height="6" rx="3" fill="#C9BFAE"/>`).join('') +
    `<text x="${w / 2 - 14}" y="${f1(h / 2 - 18)}" font-family="Poppins" font-weight="800" font-size="${f1(h * .12)}" fill="#3A2E2E" text-anchor="end">${amt}</text>`);
}

/* ---------- ADEGAN 1: dapur malam (0–14.6) ---------- */
function scene1(t) {
  let s = '';
  if (t < 9.4) {
    const z = lerp(1, 1.14, eio(p(t, 0, 9.4)));
    let w = kitchenBG(t);
    // bil di lantai
    w += paper(330, 1480, -18, 170, 220, 'BIL', 'RM182') + paper(880, 1500, 14, 160, 210, 'YURAN', 'RM250') + paper(760, 1650, -6, 150, 200, 'SEWA', 'RM600');
    w += `<rect x="410" y="1600" width="110" height="160" rx="14" fill="#3A3F55" transform="rotate(10 465 1680)"/><rect x="425" y="1615" width="80" height="40" rx="6" fill="#9FC89A" transform="rotate(10 465 1680)"/>`;
    // Aisyah duduk
    let a = `<path d="M-270,330 C-300,440 -150,480 0,480 C180,480 310,440 280,330 Z" fill="#5F6F9B"/>`;
    a += G('rotate(4) translate(0,10)', girl({ expr: 'sad', lid: .35, look: [0, 6], mouth: 0, blink: blinkAt(t, 1, 4.2), tear: .6 * p(t, 5, 8) }));
    a += `<rect x="-120" y="250" width="240" height="150" rx="8" fill="#F3EDE2" transform="rotate(-6)"/><line x1="0" y1="250" x2="-16" y2="398" stroke="#CFC6B4" stroke-width="4" transform="rotate(-6)"/>`;
    a += hand(-120, 300, -20, .7) + hand(118, 292, 20, .7);
    w += G('translate(640,1080) scale(1.2)', a);
    w += lampCone(640, 420, t);
    w += `<ellipse cx="640" cy="1150" rx="420" ry="520" fill="url(#warmSpot)" style="mix-blend-mode:screen"/>`;
    w += dust(t, 26, 11, [380, 450, 520, 1100]);
    s += G(cam(640, 1150, z), w);
    s += `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
    // tajuk
    const tt = fade(t, .2, 4.0, .8);
    if (tt > 0) s += `<g opacity="${f1(tt * 100) / 100}">${txt(540, 300, '37 VIEW', 128, '#FFF3DD', 'letter-spacing="14" filter="url(#glow)"')}` +
      `${txt(540, 370, 'sebuah kisah tentang bermula', 36, '#C9D3FF', 'font-weight="600" letter-spacing="3"')}</g>`;
  } else {
    const lt = t - 9.4, z = lerp(1.0, 1.08, eio(p(lt, 0, 5.2)));
    let w = `<rect width="1080" height="1920" fill="url(#nightClose)"/>` + bokeh(t, 14, 21, ['#FFCF7A', '#7D8BD9', '#FFB36B'], [0, 0, 1080, 1300], 30, 90, .25);
    w += G('translate(540,1010) scale(2.7)', girl({ expr: 'sad', lid: .2, look: [-2, 2], mouth: mouthFor('aisyah', t), blink: blinkAt(t, 2), tear: .9, brow: 'sad' }));
    w += `<ellipse cx="700" cy="560" rx="420" ry="420" fill="url(#warmSpot)" style="mix-blend-mode:screen" opacity=".7"/>`;
    w += paper(260, 1800, 12, 380, 420, 'BIL ELEKTRIK', 'RM182.40');
    s += G(cam(540, 900, z), w) + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
  }
  return s;
}

/* ---------- ADEGAN 2: sunyi sepi (14.6–29) ---------- */
function feedCard(i, x, y, w, h) {
  const hues = [['#F6C7B6', '#F09CA8'], ['#C7E0F6', '#9DB8F0'], ['#D8F0C7', '#9FD6B1'], ['#F6E7B6', '#F0C59C'], ['#E3D0F6', '#B9A0F0']];
  const [c1, c2] = hues[i % hues.length];
  let s = `<defs><linearGradient id="fc${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs>`;
  s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#fc${i})"/>`;
  // produk dalam video
  s += `<circle cx="${x + w / 2}" cy="${y + h * .42}" r="${w * .3}" fill="#fff" opacity=".5"/>`;
  s += G(`translate(${x + w / 2},${y + h * .46}) scale(.7)`, girl({ expr: 'smile', mouth: 0, blush: .5, look: [0, 0] }));
  s += `<rect x="${x + 30}" y="${y + h - 230}" width="${w * .55}" height="22" rx="11" fill="#fff" opacity=".85"/>`;
  s += `<rect x="${x + 30}" y="${y + h - 196}" width="${w * .4}" height="18" rx="9" fill="#fff" opacity=".6"/>`;
  s += `<text x="${x + 30}" y="${y + h - 250}" font-family="Poppins" font-weight="800" font-size="30" fill="#fff">@aisyah.dirumah</text>`;
  for (let k = 0; k < 3; k++) s += `<circle cx="${x + w - 56}" cy="${y + h * .5 + k * 110}" r="34" fill="#fff" opacity=".55"/>`;
  // kiraan view
  s += `<rect x="${x + 30}" y="${y + 90}" width="230" height="70" rx="35" fill="#000" opacity=".45"/>`;
  s += eyeIcon(x + 78, y + 125, 1.1) + `<text x="${x + 110}" y="${y + 138}" font-family="Poppins" font-weight="800" font-size="38" fill="#fff">37 view</text>`;
  return s;
}

function scene2(t) {
  let s = '';
  if (t < 22.2) {
    const lt = t - 14.6;
    const cardDur = 1.9, idx = Math.floor(lt / cardDur), ph = lt % cardDur;
    const slide = eio(p(ph, cardDur - .35, cardDur));
    let w = `<rect width="1080" height="1920" fill="#080B18"/>` + `<ellipse cx="540" cy="900" rx="520" ry="700" fill="#5D7CD6" opacity=".18" filter="url(#blur30)"/>`;
    const X = 250, Y = 300, PW = 580, PH = 1180;
    const inner = feedCard(idx, X, Y - slide * PH, PW, PH) + feedCard(idx + 1, X, Y + PH - slide * PH, PW, PH) +
      `<rect x="${X}" y="${Y}" width="${PW}" height="${PH}" fill="#000" opacity=".08"/>`;
    w += phoneBody(X, Y, PW, PH, inner, 'ph2', .12);
    w += hand(X + 20, Y + PH - 120, 25, 1.3) + hand(X + PW - 20, Y + PH - 100, -25, 1.3);
    // label hari
    w += `<rect x="340" y="150" width="400" height="90" rx="45" fill="#1B2140" stroke="#3B4A8A" stroke-width="3"/>`;
    w += txt(540, 212, `HARI ${idx + 1}`, 46, '#C9D3FF', 'letter-spacing="6"');
    // denyut "37"
    s += G(cam(540, 900, lerp(1, 1.05, lt / 7.6), Math.sin(t * 1.3) * 4, Math.cos(t * 1.1) * 4), w);
  } else if (t < 24.3) {
    const lt = t - 22.2;
    let w = `<rect width="1080" height="1920" fill="#141A33"/>` + `<circle cx="540" cy="760" r="520" fill="#2A3566" opacity=".5" filter="url(#blur30)"/>`;
    const months = ['JANUARI', 'FEBRUARI', 'MAC', 'MAC'];
    const per = .75, i = Math.min(2, Math.floor(lt / per)), ph = (lt % per) / per;
    const cal = (m, flipK) => {
      let c = `<rect x="-300" y="0" width="600" height="760" rx="18" fill="#F7F3EA"/>`;
      c += `<rect x="-300" y="0" width="600" height="160" rx="18" fill="#D9576B"/><rect x="-300" y="120" width="600" height="40" fill="#D9576B"/>`;
      c += txt(0, 105, m, 70, '#fff', 'letter-spacing="6"');
      for (let r = 0; r < 5; r++) for (let k = 0; k < 7; k++) {
        const n = r * 7 + k + 1; if (n > 31) continue;
        c += `<text x="${-255 + k * 85}" y="${240 + r * 112}" font-family="Poppins" font-weight="600" font-size="40" fill="#5A5160" text-anchor="middle">${n}</text>`;
        if (n < 25 || m !== 'JANUARI') c += `<path d="M${-275 + k * 85},${205 + r * 112} l40,40 M${-235 + k * 85},${205 + r * 112} l-40,40" stroke="#D9576B" stroke-width="4" opacity=".55"/>`;
      }
      return c;
    };
    w += `<g transform="translate(540,420)">${cal(months[i + 1], 0)}` +
      `<g transform="scale(1,${f1(Math.cos(eio(ph) * Math.PI / 2) * 100) / 100})" opacity="${f1((1 - ph * .6) * 100) / 100}">${cal(months[i], 0)}</g>` +
      [-200, -100, 0, 100, 200].map(x => `<rect x="${x - 10}" y="-30" width="20" height="60" rx="10" fill="#8E8A9A"/>`).join('') + `</g>`;
    w += txt(540, 1400, '2 BULAN', 110, '#FFF3DD', `opacity="${f1(fade(t, 22.9, 24.3, .3) * 100) / 100}" filter="url(#glow)" letter-spacing="8"`);
    s += G(cam(540, 800, 1 + lt * .02), w);
  } else if (t < 25.9) {
    const lt = t - 24.3;
    let w = `<rect width="1080" height="1920" fill="#0E1022"/>`;
    w += G(`translate(540,${f1(1020 + lt * 6)}) scale(2.6) rotate(-3)`, girl({ expr: 'down', lid: .55, look: [0, 6], gloom: .85, mouth: 0, blink: false }));
    const words = [[540, 470, 76, 1], [250, 300, 40, .45], [820, 640, 44, .45], [300, 760, 36, .35], [800, 260, 34, .35]];
    for (const [x, y, sz, op] of words) {
      const jx = (rnd(Math.floor(t * 20) + x) - .5) * 6, jy = (rnd(Math.floor(t * 20) + y) - .5) * 6;
      const a = op * fade(t, 24.3 + (sz < 50 ? .3 : 0), 25.9, .2);
      w += `<text x="${f1(x + jx)}" y="${f1(y + jy)}" font-family="Poppins" font-weight="800" font-size="${sz}" fill="#FFD5DB" text-anchor="middle" opacity="${f1(a * 100) / 100}" font-style="italic">"Kau ingat senang ke?"</text>`;
    }
    s += w + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
  } else {
    const lt = t - 25.9;
    let w = `<rect width="1080" height="1920" fill="#06070F"/>`;
    const X = 200, Y = 180, PW = 680, PH = 1380;
    let inner = `<rect x="${X}" y="${Y}" width="${PW}" height="${PH}" fill="#F3F4F8"/>`;
    inner += `<text x="${X + 50}" y="${Y + 150}" font-family="Poppins" font-weight="800" font-size="44" fill="#22243A">Tetapan akaun</text>`;
    ['Profil', 'Privasi', 'Pemberitahuan', 'Keselamatan'].forEach((n, i) => {
      inner += `<rect x="${X + 40}" y="${Y + 210 + i * 110}" width="${PW - 80}" height="90" rx="18" fill="#fff"/>` +
        `<text x="${X + 80}" y="${Y + 268 + i * 110}" font-family="Poppins" font-weight="600" font-size="32" fill="#55586E">${n}</text>`;
    });
    inner += `<rect x="${X}" y="${Y}" width="${PW}" height="${PH}" fill="#000" opacity=".45"/>`;
    const dy = (1 - back(p(lt, 0, .45))) * 200;
    inner += G(`translate(0,${f1(dy)})`,
      `<rect x="${X + 50}" y="${Y + 620}" width="${PW - 100}" height="460" rx="36" fill="#fff"/>` +
      txt(540, Y + 720, 'Padam akaun?', 52, '#22243A') +
      `<text x="540" y="${Y + 790}" font-family="Poppins" font-weight="600" font-size="28" fill="#7A7D92" text-anchor="middle">Semua video anda akan hilang</text>` +
      `<text x="540" y="${Y + 830}" font-family="Poppins" font-weight="600" font-size="28" fill="#7A7D92" text-anchor="middle">dan tidak boleh dikembalikan.</text>` +
      `<rect x="${X + 90}" y="${Y + 900}" width="230" height="100" rx="50" fill="#E6E7EE"/>` + txt(X + 205, Y + 965, 'Batal', 34, '#55586E') +
      `<rect x="${X + PW - 320}" y="${Y + 900}" width="230" height="100" rx="50" fill="#E5484D"/>` + txt(X + PW - 205, Y + 965, 'Padam', 34, '#fff'));
    w += phoneBody(X, Y, PW, PH, inner, 'ph2d', .08);
    // jari menghampiri butang Padam
    const app = eio(p(lt, .3, 2.2)), pull = eio(p(lt, 2.5, 3.1));
    const fy = lerp(1950, 1150, app) + pull * 90 + Math.sin(t * 38) * 3 * app;
    const fx = X + PW - 205 + Math.sin(t * 29) * 2 * app;
    w += G(`translate(${f1(fx)},${f1(fy)})`,
      `<rect x="-38" y="0" width="76" height="560" rx="38" fill="${SKIN}" stroke="${SKIN_S}" stroke-width="3"/>` +
      `<rect x="-24" y="14" width="48" height="56" rx="20" fill="#FBE9DE"/>` +
      `<path d="M-38,200 q38,14 76,0" stroke="${SKIN_S}" stroke-width="4" fill="none"/>` +
      `<rect x="-120" y="300" width="240" height="420" rx="90" fill="${SKIN}"/>`);
    s += G(cam(540, 1100, lerp(1, 1.12, eio(p(lt, 0, 3.1)))), w) + `<rect width="1080" height="1920" fill="url(#vignetteHeavy)"/>`;
  }
  return s;
}

/* ---------- ADEGAN 3: titik perubahan (29–48.4) ---------- */
function diningBG(t) {
  let s = `<rect width="1080" height="1920" fill="url(#warmWall)"/>`;
  s += `<rect x="90" y="300" width="300" height="380" rx="12" fill="#22305A" stroke="#7A5A44" stroke-width="16"/>`;
  s += sparkles(t, 6, 8, [100, 310, 280, 360], '#E8EEFF', 6);
  s += `<rect x="700" y="360" width="200" height="150" rx="6" fill="#F4E6CF" stroke="#7A5A44" stroke-width="10"/><circle cx="760" cy="430" r="26" fill="#E9A5A5"/><circle cx="830" cy="445" r="20" fill="#9FC89A"/>`;
  s += `<line x1="540" y1="0" x2="540" y2="180" stroke="#5A4434" stroke-width="5"/><path d="M460,240 L500,180 L580,180 L620,240Z" fill="#E7B66B"/><circle cx="540" cy="250" r="160" fill="#FFD9A0" opacity=".25" filter="url(#blur30)"/>`;
  return s;
}
function table(y) {
  let s = `<path d="M-60,${y} L1140,${y} L1140,1920 L-60,1920Z" fill="#8A5A3C"/>`;
  s += `<rect x="-60" y="${y}" width="1200" height="26" fill="#A8734F"/>`;
  s += `<ellipse cx="330" cy="${y + 160}" rx="150" ry="50" fill="#F6F3EE"/><ellipse cx="330" cy="${y + 150}" rx="80" ry="34" fill="#fff"/>`;
  s += `<ellipse cx="760" cy="${y + 170}" rx="150" ry="50" fill="#F6F3EE"/><ellipse cx="760" cy="${y + 158}" rx="80" ry="34" fill="#fff"/>`;
  s += `<rect x="520" y="${y + 60}" width="60" height="90" rx="12" fill="#BFE0EA" opacity=".85"/>`;
  return s;
}
function recUI(t, t0) {
  const sec = Math.max(0, Math.floor(t - t0));
  let s = '';
  const br = (x, y, sx, sy) => `<path d="M${x},${y + sy * 70} L${x},${y} L${x + sx * 70},${y}" stroke="#fff" stroke-width="8" fill="none" opacity=".9"/>`;
  s += br(70, 120, 1, 1) + br(1010, 120, -1, 1) + br(70, 1820, 1, -1) + br(1010, 1820, -1, -1);
  if (Math.floor(t * 2) % 2 === 0) s += `<circle cx="140" cy="210" r="16" fill="#FF3B3B"/>`;
  s += `<text x="170" y="223" font-family="Poppins" font-weight="800" font-size="38" fill="#fff">REC</text>`;
  s += `<text x="1000" y="223" font-family="Poppins" font-weight="600" font-size="36" fill="#fff" text-anchor="end">00:${String(sec).padStart(2, '0')}</text>`;
  return s;
}

function scene3(t) {
  let s = '';
  if (t < 35.0) {
    const lt = t - 29;
    let w = diningBG(t);
    const sm = mouthFor('shahrul', t);
    w += G('translate(780,880) scale(1.5)', boy({ expr: 'neutral', brow: 'sad', mouth: sm, blink: blinkAt(t, 3), look: [-4, 2] }));
    w += G('translate(300,910) scale(1.45) rotate(-3)', girl({ expr: 'sad', lid: .45, look: [4, 6], mouth: 0, blink: blinkAt(t, 5, 4) }));
    w += table(1290);
    w += `<ellipse cx="540" cy="700" rx="700" ry="700" fill="url(#warmSpot)" opacity=".5" style="mix-blend-mode:screen"/>`;
    s += G(cam(780, 900, lerp(1, 1.1, eio(p(lt, 0, 6)))), w) + `<rect width="1080" height="1920" fill="url(#vignette)"/>`;
  } else if (t < 43.3) {
    const lt = t - 35;
    let w = `<rect width="1080" height="1920" fill="url(#roomNight)"/>`;
    w += `<rect x="760" y="420" width="220" height="560" rx="12" fill="#2E3A5E"/><rect x="790" y="460" width="160" height="12" fill="#4A5A86"/><rect x="790" y="620" width="160" height="12" fill="#4A5A86"/>`;
    w += `<circle cx="210" cy="520" r="90" fill="#FFD9A0" opacity=".35" filter="url(#blur30)"/><rect x="190" y="520" width="40" height="380" fill="#6A5A70"/><path d="M140,520 L170,430 L250,430 L280,520Z" fill="#E8C690"/>`;
    w += G(`translate(540,${f1(1080 + Math.sin(t * 2.2) * 6)}) scale(1.9)`,
      girl({ expr: 'smile', blush: .35, mouth: 0.08 + 0.1 * Math.max(0, Math.sin(t * 7.5)) * p(t, 37.5, 38) , blink: blinkAt(t, 7), look: [0, 0] }) +
      hand(130, 330, -10, .9) + bottle(150, 230, 1.1, 8));
    w += recUI(t, 35);
    const ringOp = fade(t, 38.0, 40.0, .25);
    if (ringOp > 0) w += `<g opacity="${f1(ringOp * 100) / 100}" transform="translate(860,640)"><circle r="70" fill="none" stroke="#fff" stroke-width="14"/><circle r="40" fill="#fff" opacity=".3"/><line x1="-80" y1="80" x2="80" y2="-80" stroke="#FF5A6A" stroke-width="16" stroke-linecap="round"/></g>`;
    s += G(cam(540, 1000, lerp(1.05, 1.0, eio(p(lt, 0, 8))), Math.sin(t * 1.7) * 6, Math.cos(t * 1.3) * 5), w);
  } else {
    const lt = t - 43.3;
    let w = `<rect width="1080" height="1920" fill="url(#softLight)"/>`;
    w += G(`translate(540,700) rotate(${f1(t * 6)})`, Array.from({ length: 16 }, (_, i) => `<path d="M0,0 L${f1(Math.cos(i / 16 * 6.283) * 1400)},${f1(Math.sin(i / 16 * 6.283) * 1400)} L${f1(Math.cos((i + .45) / 16 * 6.283) * 1400)},${f1(Math.sin((i + .45) / 16 * 6.283) * 1400)}Z" fill="#fff" opacity=".18"/>`).join(''));
    w += sparkles(t, 22, 31, [60, 120, 960, 1300], '#fff', 22);
    w += G('translate(540,1040) scale(2.8)', girl({ expr: 'wow', sparkle: true, mouth: mouthFor('aisyah', t), blink: blinkAt(t, 9, 5), tear: .7, brow: 'up', blush: .55 }));
    s += G(cam(540, 900, lerp(1, 1.1, eio(p(lt, 0, 5.1)))), w);
  }
  return s;
}

/* ---------- ADEGAN 4: bunyi kecil (48.4–61.4) ---------- */
function scene4(t) {
  let s = '';
  if (t < 49.4) {
    const lt = t - 48.4;
    const shake = t > 48.7 && t < 49.1 ? (rnd(Math.floor(t * 60)) - .5) * 18 : 0;
    let w = `<rect width="1080" height="1920" fill="#5E3E2A"/>` + Array.from({ length: 8 }, (_, i) => `<rect x="0" y="${i * 240}" width="1080" height="6" fill="#4C3020" opacity=".6"/>`).join('');
    const on = p(t, 48.55, 48.7);
    let inner = `<rect x="240" y="260" width="600" height="1300" fill="#0C0D14"/>`;
    inner += `<rect x="240" y="260" width="600" height="1300" fill="url(#lockGrad)" opacity="${on}"/>`;
    inner += `<text x="540" y="560" font-family="Poppins" font-weight="600" font-size="130" fill="#fff" text-anchor="middle" opacity="${on}">10:42</text>`;
    const bn = back(p(t, 48.68, 49.0));
    inner += G(`translate(0,${f1((1 - bn) * -260)})`,
      `<rect x="270" y="680" width="540" height="190" rx="34" fill="#fff" opacity=".96"/>` +
      `<circle cx="340" cy="775" r="38" fill="#F2C14E"/><text x="340" y="790" font-family="Poppins" font-weight="800" font-size="38" fill="#7A5A10" text-anchor="middle">RM</text>` +
      `<text x="400" y="755" font-family="Poppins" font-weight="800" font-size="32" fill="#22243A">Komisen diterima</text>` +
      `<text x="400" y="805" font-family="Poppins" font-weight="600" font-size="25" fill="#55586E">Tahniah! Anda dapat RM3.40</text>`);
    w += phoneBody(226, 246, 628, 1328, inner, 'ph4', .25 * on);
    if (on > 0) w += `<circle cx="540" cy="900" r="${f1(200 + lt * 500)}" fill="none" stroke="#FFF3C4" stroke-width="10" opacity="${f1(clamp(1 - (t - 48.7) * 2) * 100) / 100}"/>`;
    s += G(`translate(${f1(shake)},${f1(shake * .6)})`, G(cam(540, 900, lerp(1.0, 1.06, lt)), w));
  } else if (t < 53.8) {
    const lt = t - 49.4;
    let w = `<rect width="1080" height="1920" fill="url(#joyBG)"/>`;
    w += speedLines(540, 900, t, 56, '#fff', .35, 520, 1400);
    w += sparkles(t, 24, 51, [40, 120, 1000, 1400], '#FFF6C9', 26);
    const bounce = Math.abs(Math.sin(t * 6)) * 12;
    w += G(`translate(540,${f1(1060 - bounce)}) scale(2.6)`,
      girl({ expr: 'cry', stream: clamp(lt / 1.2), t, mouth: Math.max(.25, mouthFor('aisyah', t)), blush: .75 }) +
      hand(-110, 250, 18, .75) + hand(110, 250, -18, .75));
    s += G(cam(540, 950, lerp(1.02, 1.1, eio(p(lt, 0, 4.4)))), w);
  } else {
    const lt = t - 53.8;
    let w = `<rect width="1080" height="1920" fill="url(#goldBG)"/>`;
    w += bokeh(t, 18, 61, ['#FFE29A', '#FFC56B', '#FFF3D1'], [0, 0, 1080, 1920], 30, 100, .3);
    w += G(`translate(540,${f1(1150 + Math.sin(t * 1.5) * 6)}) scale(2.05)`,
      girl({ expr: 'smile', closed: 'happy', mouth: 0, blush: .6, tear: .8 }) +
      `<rect x="-60" y="200" width="120" height="200" rx="20" fill="#1B1B26" transform="rotate(-8)"/>` +
      hand(-60, 300, 30, .8) + hand(60, 290, -30, .8));
    const pop = back(p(t, 54.0, 54.6));
    w += `<g transform="translate(540,420) scale(${f1(pop * 100) / 100})">${txt(0, 0, 'RM3.40', 170, '#FFF6D8', 'filter="url(#glow)"')}</g>`;
    for (let k = 0; k < 3; k++) {
      const ph = ((t - 57.2 + k * .6) % 1.8) / 1.8;
      if (t > 57.2) w += `<circle cx="540" cy="1460" r="${f1(60 + ph * 360)}" fill="none" stroke="#FFF3C4" stroke-width="6" opacity="${f1((1 - ph) * 60) / 100}"/>`;
    }
    w += sparkles(t, 14, 71, [80, 200, 920, 600], '#fff', 18);
    s += G(cam(540, 1000, lerp(1.0, 1.08, eio(p(lt, 0, 7.6)))), w);
  }
  return s;
}

/* ---------- ADEGAN 5: hari demi hari (61.4–75.4) ---------- */
function scene5(t) {
  let s = '';
  if (t < 63.2) {
    const lt = t - 61.4;
    const day = 1 + Math.floor(lt * 9);
    let w = `<rect width="1080" height="1920" fill="url(#dawnBG)"/>`;
    const ph = (lt * 9) % 1;
    w += G('translate(540,820)', `<rect x="-260" y="-300" width="520" height="620" rx="24" fill="#F7F3EA"/><rect x="-260" y="-300" width="520" height="140" rx="24" fill="#4F7BC0"/>` +
      txt(0, -210, 'HARI', 56, '#fff', 'letter-spacing="8"') + txt(0, 150, String(day), 300, '#2F3550') +
      `<g transform="translate(0,-160) scale(1,${f1((1 - ph) * 100) / 100})"><rect x="-260" y="0" width="520" height="480" fill="#EFE8DA" opacity=".9"/></g>`);
    s += w;
  } else if (t < 65.0) {
    const lt = t - 63.2;
    let w = `<rect width="1080" height="1920" fill="#FFF4EA"/>`;
    const views = ['37', '52', '41', '120', '89', '310', '205', '1.2K', '640', '2.4K', '980', '5.1K'];
    const hues = ['#F6C7B6', '#C7E0F6', '#D8F0C7', '#F6E7B6', '#E3D0F6', '#F6D0E0'];
    for (let i = 0; i < 12; i++) {
      const r = Math.floor(i / 3), c = i % 3;
      const k = back(p(lt, i * .1, i * .1 + .35));
      if (k <= 0) continue;
      const x = 200 + c * 340, y = 330 + r * 380;
      w += G(`translate(${x},${y}) scale(${f1(k * 100) / 100})`,
        `<rect x="-150" y="-170" width="300" height="350" rx="26" fill="${hues[i % 6]}"/>` +
        G('translate(0,-10) scale(.55)', girl({ expr: i % 2 ? 'smile' : 'happy', mouth: 0, blush: .5 })) +
        `<rect x="-130" y="110" width="200" height="54" rx="27" fill="#000" opacity=".45"/>` + eyeIcon(-96, 137, .8) +
        `<text x="-70" y="150" font-family="Poppins" font-weight="800" font-size="32" fill="#fff">${views[i]}</text>`);
    }
    s += w;
  } else if (t < 67.6) {
    const lt = t - 65.0;
    let w = `<rect width="1080" height="1920" fill="#101631"/>`;
    for (let i = 0; i < 6; i++) w += `<line x1="120" y1="${500 + i * 180}" x2="980" y2="${500 + i * 180}" stroke="#26305A" stroke-width="3"/>`;
    w += `<line x1="120" y1="400" x2="120" y2="1420" stroke="#5A67A0" stroke-width="5"/><line x1="120" y1="1420" x2="980" y2="1420" stroke="#5A67A0" stroke-width="5"/>`;
    const pts = [[120, 1380], [220, 1300], [300, 1350], [400, 1180], [480, 1260], [570, 1050], [650, 1140], [740, 880], [820, 960], [900, 680], [980, 520]];
    const k = eio(p(lt, 0, 2.2)) * (pts.length - 1);
    let d = `M${pts[0][0]},${pts[0][1]}`;
    for (let i = 1; i <= Math.floor(k); i++) d += ` L${pts[i][0]},${pts[i][1]}`;
    const fi = Math.floor(k), fr = k - fi;
    let hx = pts[fi][0], hy = pts[fi][1];
    if (fi < pts.length - 1) { hx = lerp(pts[fi][0], pts[fi + 1][0], fr); hy = lerp(pts[fi][1], pts[fi + 1][1], fr); d += ` L${f1(hx)},${f1(hy)}`; }
    w += `<path d="${d}" stroke="#7CE0A3" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round" filter="url(#glow)"/>`;
    w += `<circle cx="${f1(hx)}" cy="${f1(hy)}" r="18" fill="#fff"/>`;
    w += txt(540, 300, 'NAIK · TURUN · NAIK', 58, '#C9D3FF', 'letter-spacing="4"');
    s += w;
  } else if (t < 69.3) {
    const lt = t - 67.6;
    let w = `<rect width="1080" height="1920" fill="url(#roomNight)"/>`;
    w += speedLines(540, 900, t, 40, '#9FB4FF', .25, 560, 1400);
    w += G('translate(540,1080) scale(2.0)', girl({ expr: 'smile', brow: 'firm', mouth: 0.1 + 0.15 * Math.max(0, Math.sin(t * 9)), blink: blinkAt(t, 4), blush: .4 }) + hand(130, 330, -10, .9) + bottle(150, 230, 1.1, 8));
    w += recUI(t, 67.6 - 23);
    w += `<rect x="330" y="1560" width="420" height="96" rx="48" fill="#E07A97"/>` + txt(540, 1625, 'VIDEO KE-87', 46, '#fff', 'letter-spacing="4"');
    s += G(cam(540, 1000, lerp(1.08, 1.0, eout(p(lt, 0, 1.7)))), w);
  } else {
    const lt = t - 69.3;
    let w = `<rect width="1080" height="1920" fill="#7A5038"/>` + Array.from({ length: 8 }, (_, i) => `<rect x="0" y="${i * 240 + 60}" width="1080" height="6" fill="#64402A" opacity=".6"/>`).join('');
    const stamp = (x, y, at, rot) => {
      const k = p(t, at - .12, at); if (k <= 0) return '';
      const sc = lerp(2.6, 1, eio(k));
      return G(`translate(${x},${y}) rotate(${rot}) scale(${f1(sc * 100) / 100})`,
        `<rect x="-200" y="-70" width="400" height="140" rx="16" fill="none" stroke="#1E9E5A" stroke-width="12" opacity=".9"/>` +
        txt(0, 28, 'DIBAYAR', 84, '#1E9E5A', 'letter-spacing="6" opacity=".9"'), `opacity="${f1(k * 100) / 100}"`);
    };
    w += paper(310, 700, -6, 460, 600, 'BIL ELEKTRIK', 'RM182.40') + stamp(310, 760, 71.8, -12);
    w += paper(780, 1180, 7, 460, 600, 'YURAN TADIKA', 'RM250.00') + stamp(780, 1240, 73.95, 10);
    const sh = (t > 71.8 && t < 72.1) || (t > 73.95 && t < 74.25) ? (rnd(Math.floor(t * 60)) - .5) * 20 : 0;
    s += G(`translate(${f1(sh)},${f1(sh * .5)})`, G(cam(540, 1000, lerp(1.0, 1.06, lt / 6.1)), w));
  }
  return s;
}

/* ---------- ADEGAN 6: memberi semula (75.4–91) ---------- */
function scene6(t) {
  let s = '';
  if (t < 80.0) {
    const lt = t - 75.4;
    let w = `<rect width="1080" height="1920" fill="url(#daySky)"/>`;
    w += `<circle cx="870" cy="260" r="90" fill="#FFF4C2"/><circle cx="870" cy="260" r="160" fill="#FFF4C2" opacity=".3" filter="url(#blur30)"/>`;
    for (let i = 0; i < 3; i++) { const cx = ((i * 420 + t * 14) % 1400) - 160; w += `<g transform="translate(${f1(cx)},${200 + i * 110})"><ellipse rx="90" ry="34" fill="#fff"/><ellipse cx="50" cy="-20" rx="60" ry="34" fill="#fff"/><ellipse cx="-50" cy="-10" rx="50" ry="28" fill="#fff"/></g>`; }
    for (let i = 0; i < 4; i++) w += `<path d="M${-40 + i * 300},900 L${-40 + i * 300},620 L${110 + i * 300},500 L${260 + i * 300},620 L${260 + i * 300},900Z" fill="${['#F2D7C4', '#E7E0F5', '#D6EBDD', '#F5E6C8'][i]}" stroke="#C9B8A8" stroke-width="4"/><path d="M${-60 + i * 300},630 L${110 + i * 300},485 L${280 + i * 300},630" stroke="#B5574F" stroke-width="22" fill="none"/>`;
    w += `<rect x="0" y="880" width="1080" height="1040" fill="#9CCB8E"/>`;
    const nodJ = Math.sin(t * 3) * 1.5;
    w += G('translate(300,1080) scale(1.55)', girl({ expr: 'smile', mouth: mouthFor('aisyah', t), blink: blinkAt(t, 6), look: [4, 0], blush: .45 }));
    w += G(`translate(790,${f1(1090 + Math.abs(nodJ) * 2)}) scale(1.5) rotate(${f1(nodJ)})`, girl({ hijab: '#86C29A', hijabD: '#5E9C74', hijabL: '#B6E2C2', baju: '#F2C77A', iris: 'url(#irisJ)', expr: 'smile', mouth: 0, blink: blinkAt(t, 2), look: [-4, 0], blush: .4 }) +
      `<rect x="-160" y="250" width="70" height="120" rx="12" fill="#1B1B26" transform="rotate(-10)"/>` + hand(-130, 300, 10, .6));
    // pagar
    w += `<rect x="0" y="1520" width="1080" height="400" fill="#E9E2D6"/>`;
    for (let i = 0; i < 12; i++) w += `<rect x="${i * 95 + 10}" y="1400" width="46" height="520" rx="10" fill="#F7F3EC" stroke="#CFC6B4" stroke-width="3"/>`;
    w += `<rect x="0" y="1460" width="1080" height="30" fill="#DCD3C4"/>`;
    for (let i = 0; i < 7; i++) {
      const x = i * 170 + 40, y = 1640 + (i % 2) * 40;
      w += `<ellipse cx="${x}" cy="${y + 60}" rx="120" ry="90" fill="#4E9A55"/>`;
      w += G(`translate(${x + 20},${y + 20}) rotate(${f1(t * 10 + i * 40)})`, [0, 1, 2, 3, 4].map(k => `<ellipse cx="0" cy="-22" rx="16" ry="26" fill="#E8434F" transform="rotate(${k * 72})"/>`).join('') + `<circle r="7" fill="#FFD25A"/>`);
    }
    for (let i = 0; i < 2; i++) { const bx = ((t * 120 + i * 500) % 1400) - 200, by = 420 + i * 80 + Math.sin(t * 4 + i) * 20; w += `<path d="M${f1(bx - 20)},${f1(by)} q10,-12 20,0 q10,-12 20,0" stroke="#3A3F55" stroke-width="5" fill="none"/>`; }
    s += G(cam(540, 1100, lerp(1.06, 1.0, eout(p(lt, 0, 4.6)))), w);
  } else if (t < 84.7) {
    let w = `<rect width="1080" height="1920" fill="#000"/>`;
    const a = fade(t, 80.2, 84.7, .5);
    w += `<g opacity="${f1(a * 100) / 100}">` + eyeIcon(540, 820, 3, '#fff') + txt(540, 1010, '37 view', 120, '#fff', 'filter="url(#glow)"') + `</g>`;
    const b = fade(t, 80.46, 84.7, .4), c = fade(t, 82.22, 84.7, .4);
    w += `<text x="540" y="1200" font-family="Poppins" font-weight="600" font-size="46" fill="#D9DEFF" text-anchor="middle" opacity="${f1(b * 100) / 100}">Setiap kisah besar...</text>`;
    w += `<text x="540" y="1270" font-family="Poppins" font-weight="600" font-size="46" fill="#D9DEFF" text-anchor="middle" opacity="${f1(c * 100) / 100}">bermula dengan 37 view.</text>`;
    s += w;
  } else {
    s += endCard(t);
  }
  return s;
}

/* Kad penutup gaya Syafiq Studio: thumbnail tutorial + follow */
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
  w += bokeh(t, 18, 91, ['#E8C877', '#C9A45A', '#8FA8FF'], [0, 0, 1080, 1920], 16, 60, .16);
  w += dust(t, 30, 93, [0, 0, 1080, 1920], '#FFE9B8');
  // tajuk
  const h = fade(t, 84.8, 99, .4);
  w += `<g opacity="${f1(h * 100) / 100}">` +
    txt(540, 215, 'Nak buat animasi macam ni?', 58, '#fff') +
    `<text x="540" y="290" font-family="Poppins" font-weight="800" font-size="58" fill="#fff" text-anchor="middle">Guna <tspan fill="#E07B57">Claude</tspan> je!</text></g>`;
  // kad thumbnail tutorial (video pinned)
  const k = back(p(t, 84.75, 85.45)), bob = Math.sin(t * 1.6) * 6;
  const cw = 450, ch = 800, cx = 540, cy = 760 + bob;
  w += G(`translate(${cx},${f1(cy)}) rotate(${f1(-3 + Math.sin(t * .9) * 1)}) scale(${f1(k * 100) / 100})`,
    `<rect x="${-cw / 2 - 30}" y="${-ch / 2 - 30}" width="${cw + 60}" height="${ch + 60}" rx="46" fill="#E8C877" opacity=".25" filter="url(#blur30)"/>` +
    `<defs><clipPath id="thumbClip"><rect x="${-cw / 2}" y="${-ch / 2}" width="${cw}" height="${ch}" rx="30"/></clipPath></defs>` +
    `<image href="../assets/thumb-tutorial-claude.jpg" x="${-cw / 2}" y="${-ch / 2}" width="${cw}" height="${ch}" clip-path="url(#thumbClip)" preserveAspectRatio="xMidYMid slice"/>` +
    `<rect x="${-cw / 2}" y="${-ch / 2}" width="${cw}" height="${ch}" rx="30" fill="none" stroke="url(#gold)" stroke-width="6"/>` +
    `<rect x="${-cw / 2 + 18}" y="${-ch / 2 + 18}" width="150" height="54" rx="8" fill="#EA4459"/>` +
    `<text x="${-cw / 2 + 93}" y="${-ch / 2 + 56}" font-family="Poppins" font-weight="800" font-size="32" fill="#fff" text-anchor="middle">Pinned</text>`);
  w += sparkles(t, 10, 97, [200, 340, 680, 840], '#FFF1C8', 20);
  // jenama + follow
  const b = back(p(t, 87.6, 88.2));
  w += G(`translate(0,0)`, brandPill(540, 1285, f1(b * 100) / 100));
  const f = back(p(t, 87.9, 88.5)), pulse = 1 + .04 * Math.sin(t * 5);
  w += G(`translate(540,1430) scale(${f1(f * pulse * 100) / 100})`,
    `<rect x="-370" y="-60" width="740" height="120" rx="60" fill="#EA4459"/>` + txt(0, 17, '+ FOLLOW @syafiq_studio', 44, '#fff', 'letter-spacing="1"'));
  const tp = fade(t, 89.1, 99, .4);
  w += `<g opacity="${f1(tp * 100) / 100}">` +
    `<text x="540" y="1565" font-family="Poppins" font-weight="600" font-size="38" fill="#E8C877" text-anchor="middle">Tutorial penuh ada di profil ↑</text></g>`;
  return w;
}

/* ---------- defs statik ---------- */
const DEFS = `<defs>
<radialGradient id="irisA" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#C98A4B"/><stop offset=".6" stop-color="#7A4524"/><stop offset="1" stop-color="#3B1E10"/></radialGradient>
<radialGradient id="irisJ" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#9BC46A"/><stop offset=".6" stop-color="#4F7A35"/><stop offset="1" stop-color="#25401A"/></radialGradient>
<radialGradient id="irisS" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#8A6A55"/><stop offset=".6" stop-color="#4A3226"/><stop offset="1" stop-color="#1E140F"/></radialGradient>
<linearGradient id="gloom" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E1B40" stop-opacity=".85"/><stop offset="1" stop-color="#1E1B40" stop-opacity="0"/></linearGradient>
<linearGradient id="nightWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141B33"/><stop offset="1" stop-color="#2A3358"/></linearGradient>
<linearGradient id="nightFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1C2240"/><stop offset="1" stop-color="#0D1124"/></linearGradient>
<linearGradient id="nightClose" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A2140"/><stop offset="1" stop-color="#0C1020"/></linearGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3A0" stop-opacity=".9"/><stop offset="1" stop-color="#FFE3A0" stop-opacity="0"/></linearGradient>
<radialGradient id="warmSpot"><stop offset="0" stop-color="#FFC978" stop-opacity=".38"/><stop offset="1" stop-color="#FFC978" stop-opacity="0"/></radialGradient>
<radialGradient id="vignette" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#050816" stop-opacity=".75"/></radialGradient>
<radialGradient id="vignetteHeavy" cx=".5" cy=".55" r=".7"><stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></radialGradient>
<linearGradient id="warmWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9A282"/><stop offset="1" stop-color="#8E6A55"/></linearGradient>
<linearGradient id="roomNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3F66"/><stop offset="1" stop-color="#22263F"/></linearGradient>
<linearGradient id="softLight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FCE6F0"/><stop offset=".6" stop-color="#E6D9FA"/><stop offset="1" stop-color="#C9C2F2"/></linearGradient>
<linearGradient id="lockGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6A7BD9"/><stop offset="1" stop-color="#E07A97"/></linearGradient>
<radialGradient id="joyBG" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#FFF3C9"/><stop offset=".5" stop-color="#FFC2CF"/><stop offset="1" stop-color="#F28CA6"/></radialGradient>
<radialGradient id="goldBG" cx=".5" cy=".3" r=".9"><stop offset="0" stop-color="#FFE8B0"/><stop offset=".6" stop-color="#F2B670"/><stop offset="1" stop-color="#B86E4A"/></radialGradient>
<linearGradient id="dawnBG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FB4FF"/><stop offset="1" stop-color="#FFD3B0"/></linearGradient>
<linearGradient id="daySky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FC4F5"/><stop offset="1" stop-color="#D7F0FF"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6DC8E"/><stop offset="1" stop-color="#C9963E"/></linearGradient>
<radialGradient id="endBG" cx=".5" cy=".4" r=".9"><stop offset="0" stop-color="#2B2F5E"/><stop offset="1" stop-color="#0B0D1F"/></radialGradient>
<filter id="blur30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>`;

/* ---------- sari kata ---------- */
const CUES = [];
for (const v of TL.vo) for (const [a, b, tx] of v.cues) CUES.push({ a: v.at + a, b: v.at + b + .2, tx, who: v.who });
let lastSub = '';
function subtitle(t) {
  let html = '', cls = '';
  if (t < 80.0) {
    const c = CUES.find(c => t >= c.a && t < c.b);
    if (c) {
      cls = c.who;
      const label = c.who === 'aisyah' ? 'Aisyah' : c.who === 'shahrul' ? 'Shahrul' : '';
      html = (label ? `<span class="who">${label}</span>` : '') + `<span class="txt">${c.tx}</span>`;
    }
  }
  const key = cls + html;
  if (key !== lastSub) { subEl.className = cls; subEl.innerHTML = html; lastSub = key; }
}

/* ---------- butiran filem ---------- */
const grain = document.getElementById('grain').getContext('2d');
const grainFrames = [];
for (let k = 0; k < 6; k++) {
  const img = grain.createImageData(540, 960);
  for (let i = 0; i < img.data.length; i += 4) { const v = Math.random() * 255; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }
  grainFrames.push(img);
}

const BOUNDS = [0, 14.6, 29.0, 48.4, 61.4, 75.4, DUR];
const SCENES = [scene1, scene2, scene3, scene4, scene5, scene6];
function renderFrame(t) {
  let i = BOUNDS.findIndex((b, k) => t >= b && t < BOUNDS[k + 1]);
  if (i < 0) i = SCENES.length - 1;
  let body = SCENES[i](t);
  // celup hitam di sempadan adegan
  let dip = 0;
  for (const b of BOUNDS.slice(1, -1)) dip = Math.max(dip, 1 - Math.abs(t - b) / .28);
  dip = Math.max(dip, 1 - t / .5, p(t, DUR - .7, DUR));
  // kilat putih untuk notifikasi
  const flash = t > 48.68 && t < 48.95 ? 1 - (t - 48.68) / .27 : 0;
  svg.innerHTML = DEFS + body +
    (flash > 0 ? `<rect width="1080" height="1920" fill="#fff" opacity="${f1(flash * 70) / 100}"/>` : '') +
    (dip > 0 ? `<rect width="1080" height="1920" fill="#000" opacity="${f1(clamp(dip) * 100) / 100}"/>` : '');
  subtitle(t);
  grain.putImageData(grainFrames[Math.floor(t * FPS) % grainFrames.length], 0, 0);
}
window.renderFrame = renderFrame;
window.FILM_DURATION = DUR;
const thumbImg = new Image(); thumbImg.src = '../assets/thumb-tutorial-claude.jpg';
window.FILM_READY = Promise.all([document.fonts.ready, thumbImg.decode().catch(() => null)]).then(() => true);

/* pratonton: ?t=12 untuk satu bingkai, ?play untuk main dengan audio */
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
