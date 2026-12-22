// Butiran filem: pilih syot, render 3D, tindih bar sinematik, tajuk, sari kata dan UI 2D
import { THREE, Post, V, clamp, lerp, p, E, eio, back, rnd } from './lib.js';
await Promise.all([document.fonts.load('800 40px Poppins'), document.fonts.load('600 40px Poppins')]);
const { SHOTS } = await import('./shots.js');
const TL = window.TIMELINE, DUR = TL.duration, FPS = TL.fps, B = TL.bounds;
const Q = new URLSearchParams(location.search), RS = +(Q.get('rs') || .8);
const out = document.getElementById('out'), g = out.getContext('2d');
g.imageSmoothingQuality = 'high';
const thumb = new Image(); thumb.src = '../assets/thumb-tutorial-claude.jpg'; await thumb.decode();

/* ---------- 3D ---------- */
const R = new THREE.WebGLRenderer({ preserveDrawingBuffer: true, antialias: false }); R.setPixelRatio(1);
R.outputColorSpace = THREE.LinearSRGBColorSpace; R.shadowMap.enabled = true;
let post = null, pk = '';
function setSize(h) { const W = Math.round(1080 * RS / 8) * 8, H = Math.round(h * RS / 8) * 8, k = W + 'x' + H; if (k === pk) return; pk = k; R.setSize(W, H, false); post = new Post(R, W, H); }
const cache = new Map();
function live(sh) { if (!cache.has(sh)) { if (cache.size > 2) { const k = cache.keys().next().value; const c = cache.get(k); c.S.traverse(o => { if (o.geometry) o.geometry.dispose(); }); cache.delete(k); }
  const S = new THREE.Scene(); S.background = new THREE.Color('#15120f'); cache.set(sh, { S, fr: sh.build(S), cam: new THREE.PerspectiveCamera(32, 1, .1, 40) }); } return cache.get(sh); }

/* ---------- teks 2D ---------- */
export function text(s, x, y, size, o = {}) { g.save(); g.font = `${o.w || 800} ${size}px Poppins`; g.textAlign = o.al || 'center'; g.textBaseline = 'alphabetic'; g.lineJoin = 'round'; if (o.ls) g.letterSpacing = o.ls + 'px'; if (o.a != null) g.globalAlpha *= o.a;
  if (o.line) { g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 22; g.shadowOffsetY = 8; g.strokeStyle = o.lc || '#0E0C1E'; g.lineWidth = o.line; g.strokeText(s, x, y); g.shadowColor = 'transparent'; }
  g.fillStyle = o.c || '#fff'; g.fillText(s, x, y); g.restore(); }
const rr = (x, y, w, h, r, c, st, lw) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (c) { g.fillStyle = c; g.fill(); } if (st) { g.strokeStyle = st; g.lineWidth = lw; g.stroke(); } };
const gold = (y0, y1) => { const l = g.createLinearGradient(0, y0, 0, y1); l.addColorStop(0, '#F6DC8E'); l.addColorStop(1, '#C9963E'); return l; };
const fade = (t, a, b, d = .4) => E(t, a, a + d) * (1 - E(t, b - d, b));
function heart2(x, y, s, c, a = 1) { g.save(); g.translate(x, y); g.scale(s, s); g.globalAlpha *= a; g.fillStyle = c; g.beginPath(); g.moveTo(0, 9); g.bezierCurveTo(-4, 5, -10, 1, -9.5, -4); g.bezierCurveTo(-9, -9, -2.5, -9.5, 0, -4.5); g.bezierCurveTo(2.5, -9.5, 9, -9, 9.5, -4); g.bezierCurveTo(10, 1, 4, 5, 0, 9); g.fill(); g.restore(); }

/* ---------- sari kata ---------- */
const CUES = []; for (const v of TL.vo) for (const [a, b, tx] of v.cues) CUES.push({ a: v.at + a, b: v.at + b + .2, tx, who: v.who });
const WHO = { cechwar: ['CECHWAR', '#C98B4A'], hirwan: ['HIRWAN', '#C8343C'] };
function wrap(s, size, w, mx) { g.font = `${w} ${size}px Poppins`; const L = ['']; for (const k of s.split(' ')) { const q = (L.at(-1) ? L.at(-1) + ' ' : '') + k; if (g.measureText(q).width > mx && L.at(-1)) L.push(k); else L[L.length - 1] = q; }
  if (L.length === 2) { const k = s.split(' '); let best = L, d = 1e9; for (let i = 1; i < k.length; i++) { const a = k.slice(0, i).join(' '), b = k.slice(i).join(' '), wa = g.measureText(a).width, wb = g.measureText(b).width; if (Math.max(wa, wb) < mx && Math.abs(wa - wb) < d) { d = Math.abs(wa - wb); best = [a, b]; } } return best; } return L; }
function subtitle(t) {
  if (t >= 135.4) return; const c = CUES.findLast(c => t >= c.a && t < c.b); if (!c) return;
  const n = !WHO[c.who], sz = n ? 50 : 54; let y = 1545; g.save(); g.globalAlpha = clamp((t - c.a) / .1); 
  if (!n) { const [l, col] = WHO[c.who]; g.font = '800 30px Poppins'; g.letterSpacing = '2px'; const w = g.measureText(l).width + 40; rr(540 - w / 2, y, w, 54, 27, col); text(l, 541, y + 38, 30, { ls: 2 }); y += 68; } else y += 14;
  g.letterSpacing = '0px'; for (const l of wrap(c.tx, sz, 600, 940)) { text(l, 540, y + sz * .98, sz, { w: 600, line: 11, c: n ? '#FFF3DD' : '#fff' }); y += sz * 1.25; } g.restore();
}

/* ---------- tindihan setiap babak ---------- */
function title(t) { const a = fade(t, .5, 3.5, .5); if (a <= 0) return; const y = 1330 + (1 - E(t, .5, 1.3)) * 40; g.save(); g.globalAlpha = a; g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 40; text('CECHWAR', 540, y, 138, { c: gold(y - 110, y), line: 14, lc: '#2a1408', ls: 4 }); text('dan Keyakinan Diri', 540, y + 88, 64, { c: '#FFF6E4', line: 11, lc: '#2a1408' }); g.restore(); }
function rec(t, a, b) { const k = fade(t, a, b, .25); if (!k) return; g.save(); g.globalAlpha = k; if (Math.floor(t * 2) % 2 === 0) { g.fillStyle = '#EA3B45'; g.beginPath(); g.arc(94, 232, 17, 0, 7); g.fill(); } text('REC', 126, 246, 42, { al: 'left', line: 8 }); g.strokeStyle = '#ffffffcc'; g.lineWidth = 6; for (const [x, y, sx, sy] of [[50, 300, 1, 1], [1030, 300, -1, 1], [50, 1480, 1, -1], [1030, 1480, -1, -1]]) { g.beginPath(); g.moveTo(x, y + 70 * sy); g.lineTo(x, y); g.lineTo(x + 70 * sx, y); g.stroke(); } g.restore(); }
function toast(t, a, b, l1, l2, icon, y = 330) { const k = back(p(t, a, a + .4)) * (1 - E(t, b - .3, b)); if (k <= 0) return; g.save(); g.translate(540, y + (1 - k) * -120); g.scale(.9 + .1 * k, .9 + .1 * k); g.globalAlpha = clamp(k); g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 40; g.shadowOffsetY = 14; rr(-430, -90, 860, 180, 44, '#fffaf2'); g.shadowColor = 'transparent'; icon(-330, 0); text(l1, -240, -8, 46, { al: 'left', c: '#2a2030' }); text(l2, -240, 50, 38, { w: 600, al: 'left', c: '#7a6a72' }); g.restore(); }
const icVid = (x, y) => { rr(x - 58, y - 58, 116, 116, 28, '#EA4459'); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(x - 18, y - 28); g.lineTo(x - 18, y + 28); g.lineTo(x + 30, y); g.fill(); };
const icCoin = (x, y) => { g.fillStyle = gold(y - 58, y + 58); g.beginPath(); g.arc(x, y, 58, 0, 7); g.fill(); g.strokeStyle = '#fff3c4'; g.lineWidth = 6; g.beginPath(); g.arc(x, y, 44, 0, 7); g.stroke(); g.strokeStyle = '#7a4a10'; g.lineWidth = 11; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(x - 22, y); g.lineTo(x - 5, y + 18); g.lineTo(x + 24, y - 16); g.stroke(); };
const CM = [['Aina', 'Yakin betul sekarang!'], ['Pak Din', 'Terbaik Cechwar'], ['Mek Yah', 'Nak tengok lagi'], ['Zul', 'Hari-hari saya tunggu'], ['Kak Ros', 'Jelas cara terang'], ['Faiz', 'Semangat bro!'], ['Lina', 'Assalamualaikum!'], ['Hakim', 'Bestnya live ni']];
function liveUI(t, a, b) { const k = fade(t, a, b, .3); if (!k) return; g.save(); g.globalAlpha = k; rr(60, 200, 150, 66, 14, '#EA3B45'); text('LIVE', 135, 248, 42); rr(226, 200, 210, 66, 14, 'rgba(0,0,0,.5)'); g.fillStyle = '#fff'; g.beginPath(); g.arc(262, 224, 10, 0, 7); g.fill(); g.beginPath(); g.ellipse(262, 251, 19, 13, 0, Math.PI, 0); g.fill(); text('Ramai', 352, 247, 36, { w: 600 });
  const n = (t - a) / .85; for (let i = 0; i < 4; i++) { const id = Math.floor(n) - i; if (id < 0) continue; const f = n % 1, y = 1440 - (i + Math.min(1, f * 4) - 1) * 92, [w, m] = CM[id % CM.length]; g.save(); g.globalAlpha *= i === 0 ? Math.min(1, f * 4) : i === 3 ? .45 : .95; g.font = '600 32px Poppins'; const wd = Math.max(g.measureText(m).width, 120) + 100; rr(50, y - 70, wd, 82, 26, 'rgba(20,12,16,.52)'); g.fillStyle = ['#d98a4a', '#5c9a8a', '#b0627a', '#6a7ab0'][id % 4]; g.beginPath(); g.arc(92, y - 29, 27, 0, 7); g.fill(); text(w[0], 92, y - 17, 30); text(w, 132, y - 38, 24, { w: 600, al: 'left', c: '#ffd9a0' }); text(m, 132, y - 4, 32, { w: 600, al: 'left' }); g.restore(); }
  for (let i = 0; i < 16; i++) { const u = ((t - a) * .42 + rnd(i)) % 1; heart2(960 + Math.sin(u * 7 + i) * 46, 1440 - u * 760, 2.4 + rnd(i * 3) * 2.2, ['#ff5a78', '#ffb04a', '#ff8ab0'][i % 3], Math.sin(u * Math.PI)); } g.restore(); }
function overlay(t) {
  title(t); rec(t, 91.4, 97.0); rec(t, 103.5, 105.4);
  toast(t, 98.0, 100.6, 'Video 1: 0 view', 'Cuba lagi.', icVid);
  toast(t, 105.55, 107.5, 'Komisen pertama masuk', 'Usaha kecil, setiap hari', icCoin);
  liveUI(t, 110.3, 117.75);
  if (t > 135.2 && t < 142.8) { const a = fade(t, 135.5, 142.7, .5), b = fade(t, 139.0, 142.7, .5); const l = g.createLinearGradient(0, 150, 0, 640); l.addColorStop(0, 'rgba(20,8,2,.72)'); l.addColorStop(1, 'rgba(20,8,2,0)'); g.save(); g.globalAlpha = a; g.fillStyle = l; g.fillRect(0, 150, 1080, 490); g.restore(); text('Affiliate bukan sekadar', 540, 270, 56, { w: 600, a, c: '#FFF3DD', line: 10 }); text('menambah income.', 540, 342, 56, { w: 600, a, c: '#FFF3DD', line: 10 }); text('Ia membina karakter', 540, 440, 66, { a: b, c: '#F6D27E', line: 11 }); text('dan keyakinan diri.', 540, 520, 66, { a: b, c: '#F6D27E', line: 11 }); text('Cerita rekaan. Hasil setiap orang berbeza.', 540, 1738, 28, { w: 600, a: a, c: '#FFF1D8', line: 6 }); }
}
function endCard(t) {
  const h = E(t, 143.0, 143.4); g.save(); g.globalAlpha = h; text('Nak belajar buat video', 540, 205, 60, { line: 10 }); g.font = '800 60px Poppins'; const w1 = g.measureText('guna ').width, w2 = g.measureText('Claude AI').width, w3 = g.measureText('?').width, x0 = 540 - (w1 + w2 + w3) / 2; text('guna ', x0, 282, 60, { al: 'left', line: 10 }); text('Claude AI', x0 + w1, 282, 60, { al: 'left', c: '#F08A62', line: 10 }); text('?', x0 + w1 + w2, 282, 60, { al: 'left', line: 10 }); g.restore();
  const k = back(p(t, 142.95, 143.65)); if (k > 0) { g.save(); g.translate(540, 700 + Math.sin(t * 1.6) * 6); g.rotate((-3 + Math.sin(t * .9)) * Math.PI / 180); g.scale(k, k); const w = 420, H = 745; g.shadowColor = 'rgba(255,205,110,.6)'; g.shadowBlur = 70; rr(-w / 2, -H / 2, w, H, 30, '#2a2030'); g.shadowColor = 'transparent'; g.save(); g.beginPath(); g.roundRect(-w / 2, -H / 2, w, H, 30); g.clip(); const s = Math.max(w / thumb.width, H / thumb.height); g.drawImage(thumb, -thumb.width * s / 2, -thumb.height * s / 2, thumb.width * s, thumb.height * s); g.restore(); rr(-w / 2, -H / 2, w, H, 30, null, gold(-H / 2, H / 2), 7); rr(-w / 2 + 18, -H / 2 + 18, 150, 54, 8, '#EA4459'); text('Pinned', -w / 2 + 93, -H / 2 + 56, 32); g.restore(); }
  { const a = E(t, 146.3, 146.7), y = 1137 + Math.sin(t * 5) * 6; g.save(); g.globalAlpha = a; g.strokeStyle = '#F2D58A'; g.lineWidth = 8; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(960, y + 14); g.lineTo(960, y - 20); g.moveTo(944, y - 5); g.lineTo(960, y - 21); g.lineTo(976, y - 5); g.stroke(); g.restore(); }
  text('Tutorial PERCUMA di video pinned profil', 515, 1150, 38, { w: 600, c: '#F2D58A', a: E(t, 146.3, 146.7), line: 8 });
  const b = back(p(t, 148.5, 149.1)); if (b > 0) { g.save(); g.translate(540, 1690); g.scale(b, b); rr(-250, -42, 500, 84, 42, 'rgba(14,11,7,.88)', '#C9A45A', 3); g.strokeStyle = gold(-20, 20); g.lineWidth = 4; g.beginPath(); g.roundRect(-212, -17, 52, 36, 7); g.moveTo(-198, -17); g.lineTo(-193, -26); g.lineTo(-179, -26); g.lineTo(-174, -17); g.stroke(); g.beginPath(); g.arc(-186, 1, 10, 0, 7); g.stroke(); text('SYAFIQ STUDIO', 34, 13, 37, { c: gold(-18, 14), ls: 4 }); g.restore(); }
  const f = back(p(t, 148.8, 149.4)) * (1 + .035 * Math.sin(t * 5)); if (f > 0) { g.save(); g.translate(540, 1815); g.scale(f, f); rr(-370, -58, 740, 116, 58, '#EA4459'); text('+ FOLLOW @syafiq_studio', 0, 16, 44, { ls: 1 }); g.restore(); }
}

/* ---------- bingkai ---------- */
let shake = 0;
function renderFrame(t) {
  const i = Math.max(0, SHOTS.findLastIndex(s => t >= s.a - 1e-6)), sh = SHOTS[i], full = sh.full; setSize(full ? 1920 : 1620);
  const L = live(sh), r = L.fr(t), c = r.cam; L.cam.fov = (c[6] || 32) * (full ? 1 : 1.09); L.cam.aspect = 1080 / (full ? 1920 : 1620);
  const hh = r.hand ?? 1; L.cam.position.set(c[0] + Math.sin(t * .7) * .006 * hh, c[1] + Math.sin(t * .9 + 1) * .005 * hh, c[2]); L.cam.lookAt(c[3] + Math.sin(t * .5 + 2) * .006 * hh, c[4] + Math.sin(t * .63) * .005 * hh, c[5]); if (r.roll) L.cam.rotateZ(r.roll); L.cam.updateProjectionMatrix(); L.cam.updateMatrixWorld();
  const fp = r.f ? V(...r.f) : V(c[3], c[4], c[5]); const focus = fp.sub(L.cam.position).dot(L.cam.getWorldDirection(V(0, 0, 0)));
  post.render(L.S, L.cam, { focus, ap: .55, t, ...sh.g, ...r.g });
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.fillStyle = '#000'; g.fillRect(0, 0, 1080, 1920);
  g.drawImage(R.domElement, 0, full ? 0 : 150, 1080, full ? 1920 : 1620);
  if (full) endCard(t); else { g.save(); g.beginPath(); g.rect(0, 150, 1080, 1620); g.clip(); overlay(t); g.restore(); subtitle(t); }
  let dip = Math.max(1 - t / .7, p(t, DUR - .8, DUR)); for (const b of B.slice(1, -1)) dip = Math.max(dip, 1.25 * (1 - Math.abs(t - b) / .34)); if (dip > 0) { g.globalAlpha = clamp(dip); g.fillStyle = '#000'; g.fillRect(0, 0, 1080, 1920); g.globalAlpha = 1; }
}
window.renderFrame = renderFrame; window.FILM_DURATION = DUR;
window.grab = (t, q = .93) => { renderFrame(t); return out.toDataURL('image/jpeg', q).slice(23); };
window.thumbnail = () => { // atas: diam (gerai hujan), bawah: yakin (live)
  const L = [[68.2, 0], [112.05, 1]].map(([t, k]) => { const sh = SHOTS.findLast(s => t >= s.a); setSize(1620); const l = live(sh), r = l.fr(t), c = r.cam; l.cam.fov = c[6] * 1.0; l.cam.aspect = 1080 / 1620; l.cam.position.set(c[0], c[1], c[2] * (k ? 1.18 : 1.6)); l.cam.lookAt(c[3], c[4] - (k ? -.02 : -.02), c[5]); l.cam.updateProjectionMatrix(); l.cam.updateMatrixWorld(); post.render(l.S, l.cam, { focus: l.cam.position.distanceTo(V(...r.f)), ap: .5, t, ...sh.g, ...r.g, vig: .3 }); const o = new OffscreenCanvas(1080, 1620); o.getContext('2d').drawImage(R.domElement, 0, 0, 1080, 1620); return o; });
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.drawImage(L[0], 0, 210, 1080, 1080, 0, 0, 1080, 1080); g.save(); g.beginPath(); g.moveTo(0, 990); g.lineTo(1080, 850); g.lineTo(1080, 1920); g.lineTo(0, 1920); g.clip(); g.drawImage(L[1], 0, 150, 1080, 1080, 0, 840, 1080, 1080); g.restore();
  g.strokeStyle = gold(840, 1000); g.lineWidth = 16; g.beginPath(); g.moveTo(-10, 991); g.lineTo(1090, 849); g.stroke();
  text('Dari DIAM...', 540, 850, 104, { line: 22 }); const y = 1600; text('...jadi YAKIN!', 540, y, 128, { c: gold(y - 100, y), line: 26, lc: '#2a1408' }); text('Kisah Cechwar | Animasi 3D', 540, y + 88, 50, { line: 14, c: '#FFF3DD' }); };
if (Q.has('t')) renderFrame(+Q.get('t'));
window.FILM_READY = 1;
