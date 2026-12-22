// Enjin 3D: bahan, tiub dinamik, muka, watak, kamera dan pasca-proses
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const p = (t, a, b) => clamp((t - a) / (b - a));
export const eio = x => x * x * (3 - 2 * x);
export const eout = x => 1 - Math.pow(1 - x, 3);
export const back = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2);
export const E = (t, a, b) => eio(p(t, a, b));
export const rnd = i => { const v = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return v - Math.floor(v); };
const gs = (d, s) => Math.exp(-d * d / (2 * s * s));

/* ---------- bahan ---------- */
export function canvasTex(w, h, draw, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t;
}
const weave = canvasTex(128, 128, (g, w, h) => {
  const im = g.createImageData(w, h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const v = 128 + 60 * Math.sin(x * Math.PI / 2) * Math.cos(y * Math.PI / 2) + (rnd(x * 131 + y) - .5) * 70, i = (y * w + x) * 4;
    im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255;
  } g.putImageData(im, 0, 0);
}, false);
function rimmed(m, color, amt, pow = 2.4) {
  const c = new THREE.Color(color);
  m.onBeforeCompile = s => {
    s.uniforms.uRim = { value: c }; s.uniforms.uAmt = { value: amt };
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uRim; uniform float uAmt;')
      .replace('#include <opaque_fragment>', `{ float fr = pow(1. - saturate(dot(normal, normalize(vViewPosition))), ${pow.toFixed(2)});
        float lum = dot(outgoingLight, vec3(.333)); outgoingLight += uRim * uAmt * fr * (lum + .06); }\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'rim' + pow; return m;
}
export const skinMat = (o = {}) => rimmed(new THREE.MeshPhysicalMaterial({ color: '#fff', roughness: .52, clearcoat: .12, clearcoatRoughness: .5, vertexColors: true, ...o }), '#ff8a6a', .5);
export const cloth = (color, o = {}) => rimmed(new THREE.MeshStandardMaterial({ color, roughness: .88, bumpMap: weave, bumpScale: .6, ...o }), '#ffffff', .35, 3);
export const hairMat = color => rimmed(new THREE.MeshPhysicalMaterial({ color, roughness: .42, clearcoat: .35, clearcoatRoughness: .4 }), '#8a6a5a', .8, 3);
export const std = (color, roughness = .6, o = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...o });
export const gloss = (color, o = {}) => new THREE.MeshPhysicalMaterial({ color, roughness: .25, clearcoat: 1, clearcoatRoughness: .08, ...o });
export const glow = (color, k = 1) => { const m = new THREE.MeshBasicMaterial({ color }); m.color.multiplyScalar(k); return m; };
export const wood = (c1, c2, rx = 1, ry = 1) => { const t = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = c1; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 160; i++) { g.strokeStyle = c2; g.globalAlpha = .05 + rnd(i) * .16; g.lineWidth = 1 + rnd(i + 9) * 4; const y = rnd(i * 3) * h; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + rnd(i + 1) * 22 - 11, w * .6, y + rnd(i + 2) * 22 - 11, w, y); g.stroke(); }
  g.globalAlpha = .5; g.strokeStyle = c2; g.lineWidth = 3; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(0, k * 128); g.lineTo(w, k * 128); g.stroke(); }
}); t.repeat.set(rx, ry); return t; };

/* ---------- pembantu mesh ---------- */
export function mesh(geo, mat, pos, parent, shadow = true) {
  const m = new THREE.Mesh(geo, mat); if (pos) m.position.set(...pos); m.castShadow = shadow; m.receiveShadow = true; if (parent) parent.add(m); return m;
}
export const box = (w, h, d, mat, pos, parent, r = .02) => mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), mat, pos, parent);
export const sph = (r, mat, pos, parent, s) => { const m = mesh(new THREE.SphereGeometry(r, 36, 24), mat, pos, parent); if (s) m.scale.set(...s); return m; };
export const cyl = (r1, r2, h, mat, pos, parent, seg = 36) => mesh(new THREE.CylinderGeometry(r1, r2, h, seg), mat, pos, parent);
export const plane = (w, h, mat, pos, parent) => mesh(new THREE.PlaneGeometry(w, h), mat, pos, parent, false);
export const grp = (parent, pos) => { const g = new THREE.Group(); if (parent) parent.add(g); if (pos) g.position.set(...pos); return g; };
export const lathe = (pts, mat, pos, parent) => mesh(new THREE.LatheGeometry(pts.map(q => new THREE.Vector2(...q)), 40), mat, pos, parent);

/* tiub yang boleh berubah setiap bingkai */
export class Tube {
  constructor(n, m, mat, parent, closed = false) {
    this.n = n; this.m = m; this.closed = closed;
    const g = this.g = new THREE.BufferGeometry(), N = (n + 1) * (m + 1);
    this.P = new Float32Array(N * 3); this.Nn = new Float32Array(N * 3); const uv = new Float32Array(N * 2), idx = [];
    for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const k = i * (m + 1) + j; uv[k * 2] = j / m; uv[k * 2 + 1] = i / n; if (i < n && j < m) idx.push(k, k + 1, k + m + 1, k + 1, k + m + 2, k + m + 1); }
    g.setAttribute('position', new THREE.BufferAttribute(this.P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(this.Nn, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx);
    if (mat.vertexColors) g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(N * 3).fill(1), 3));
    this.mesh = new THREE.Mesh(g, mat); this.mesh.castShadow = this.mesh.receiveShadow = true; this.mesh.frustumCulled = false; if (parent) parent.add(this.mesh);
  }
  tint(c) { const a = this.g.attributes.color; const k = new THREE.Color(c); for (let i = 0; i < a.count; i++) a.setXYZ(i, k.r, k.g, k.b); return this; }
  // pt(u)->Vector3, rad(u)->jejari atau [rx,ry]
  update(pt, rad, up = V(0, 0, 1)) {
    const { n, m, P, Nn } = this; const pts = []; for (let i = 0; i <= n; i++) pts.push(pt(i / n));
    const T = V(0, 0, 0), X = V(0, 0, 0), Y = V(0, 0, 0); let u = up.clone();
    for (let i = 0; i <= n; i++) {
      const a = pts[this.closed ? (i - 1 + n) % n : Math.max(0, i - 1)], b = pts[this.closed ? (i + 1) % n : Math.min(n, i + 1)];
      T.subVectors(b, a).normalize(); X.crossVectors(u, T); if (X.lengthSq() < 1e-6) X.set(1, 0, 0); X.normalize(); Y.crossVectors(T, X).normalize(); if (!this.closed) u.copy(Y);
      let r = rad(i / n); const rx = Array.isArray(r) ? r[0] : r, ry = Array.isArray(r) ? r[1] : r;
      for (let j = 0; j <= m; j++) { const th = j / m * Math.PI * 2, c = Math.cos(th), s = Math.sin(th), k = (i * (m + 1) + j) * 3, q = pts[i];
        P[k] = q.x + X.x * c * rx + Y.x * s * ry; P[k + 1] = q.y + X.y * c * rx + Y.y * s * ry; P[k + 2] = q.z + X.z * c * rx + Y.z * s * ry;
        Nn[k] = X.x * c + Y.x * s; Nn[k + 1] = X.y * c + Y.y * s; Nn[k + 2] = X.z * c + Y.z * s; }
    }
    this.g.attributes.position.needsUpdate = this.g.attributes.normal.needsUpdate = true; return this;
  }
}
export const curve = pts => { const c = new THREE.CatmullRomCurve3(pts, false, 'centripetal'); return u => c.getPoint(u); };
const interp = (tab, h) => { let i = 0; while (i < tab.length - 2 && h > tab[i + 1][0]) i++; const a = tab[i], b = tab[i + 1], u = clamp((h - a[0]) / (b[0] - a[0])), pr = tab[Math.max(0, i - 1)], nx = tab[Math.min(tab.length - 1, i + 2)];
  return a.map((_, k) => { if (!k) return h; const m1 = (b[k] - pr[k]) / 2, m2 = (nx[k] - a[k]) / 2, u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * a[k] + (u3 - 2 * u2 + u) * m1 + (-2 * u3 + 3 * u2) * b[k] + (u3 - u2) * m2; }); };
export function ringSurface(tab, mat, parent, fold) { // permukaan badan: [tinggi, lebar, depan, belakang]
  const n = 48, m = 64, P = [], uv = [], idx = [];
  for (let i = 0; i <= n; i++) { const h = lerp(tab[0][0], tab[tab.length - 1][0], i / n), [, w, f, b] = interp(tab, h);
    for (let j = 0; j <= m; j++) { const a = j / m * Math.PI * 2, s = Math.sin(a), c = Math.cos(a), k = fold ? 1 + fold(a, i / n) : 1; P.push(w * s * k, h, (c > 0 ? f : b) * c * k); uv.push(j / m, i / n); if (i < n && j < m) { const q = i * (m + 1) + j; idx.push(q, q + 1, q + m + 1, q + 1, q + m + 2, q + m + 1); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
  smoothSeam(g, n, m);
  return mesh(g, mat, null, parent);
}
export function smoothSeam(g, n, m) { g.computeVertexNormals();
  const N = g.attributes.normal; for (let i = 0; i <= n; i++) { const a = i * (m + 1), b = a + m; const v = V(N.getX(a) + N.getX(b), N.getY(a) + N.getY(b), N.getZ(a) + N.getZ(b)).normalize(); N.setXYZ(a, v.x, v.y, v.z); N.setXYZ(b, v.x, v.y, v.z); }
}

/* ---------- kepala ---------- */
function headShape(o) {
  const { W = 1, H = 1.08, D = .98, jaw = .1, cheek = .06, nose = .17, noseW = .13, chin = .05 } = o;
  const B = [];
  const add = (x, y, z, s, a) => B.push([V(x, y, z).normalize(), s, a]);
  add(0, -.10, 1, noseW, nose); add(.11, -.17, 1, .075, nose * .36); add(-.11, -.17, 1, .075, nose * .36);
  add(.37, .10, .9, .2, -.10); add(-.37, .10, .9, .2, -.10);
  add(.55, -.32, .75, .26, cheek); add(-.55, -.32, .75, .26, cheek);
  add(.36, .42, .85, .16, .03); add(-.36, .42, .85, .16, .03);
  add(0, -.45, .92, .2, .035); add(0, -.82, .62, .17, chin);
  return d => {
    let k = 1; for (const [c, s, a] of B) k += a * gs(Math.acos(clamp(d.dot(c), -1, 1)), s);
    const lo = clamp(-d.y), jw = 1 + jaw * Math.sin(lo * Math.PI * .75) - (lo > .5 ? (lo - .5) * .25 : 0);
    return V(d.x * W * k * jw, d.y * H * k, d.z * D * k * (1 + jaw * .4 * lo));
  };
}
function sphereMesh(fn, col, nu = 150, nv = 100) {
  const g = new THREE.SphereGeometry(1, nu, nv), a = g.attributes.position, C = [], d = V(0, 0, 0);
  for (let i = 0; i < a.count; i++) { d.set(a.getX(i), a.getY(i), a.getZ(i)).normalize(); const q = fn(d); a.setXYZ(i, q.x, q.y, q.z); if (col) { const c = col(d); C.push(c.r, c.g, c.b); } }
  if (col) g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
  g.computeVertexNormals();
  const N = g.attributes.normal, m = nu + 1; for (let i = 0; i <= nv; i++) { const p0 = i * m, p1 = p0 + nu; const v = V(N.getX(p0) + N.getX(p1), N.getY(p0) + N.getY(p1), N.getZ(p0) + N.getZ(p1)).normalize(); N.setXYZ(p0, v.x, v.y, v.z); N.setXYZ(p1, v.x, v.y, v.z); }
  return g;
}
const irisTex = (c1, c2, c3) => canvasTex(256, 128, (g, w, h) => {
  const im = g.createLinearGradient(0, 0, 0, h); im.addColorStop(0, '#050303'); im.addColorStop(.42, '#050303'); im.addColorStop(.50, c3); im.addColorStop(.72, c2); im.addColorStop(.9, c1); im.addColorStop(1, '#0d0604');
  g.fillStyle = im; g.fillRect(0, 0, w, h); g.globalAlpha = .28; for (let i = 0; i < 90; i++) { g.strokeStyle = rnd(i) > .5 ? '#ffd9a0' : '#200c04'; g.lineWidth = 1; const x = rnd(i * 7) * w; g.beginPath(); g.moveTo(x, h * .5); g.lineTo(x + 3, h * (.75 + rnd(i) * .15)); g.stroke(); }
});
const HANDS = {
  relax: { f: [.35, .4, .45, .5], th: .5 }, open: { f: [.05, .03, .05, .1], th: -.1, spread: .16 }, hold: { f: [.95, 1, 1.05, 1.1], th: .9 },
  fist: { f: [1.65, 1.7, 1.7, 1.7], th: 1.3 }, point: { f: [.02, 1.6, 1.7, 1.7], th: 1.2 }, thumb: { f: [1.65, 1.7, 1.7, 1.7], th: -.35, up: 1 }, flat: { f: [.12, .12, .12, .14], th: .2 },
};
function handMesh(kind, mat, s) {
  const g = grp(null), H = HANDS[kind];
  sph(.05, mat, [0, .045, 0], g, [1.0, 1.08, .58]);
  for (let i = 0; i < 4; i++) {
    const x = (-1.5 + i) * .0245, L = [.066, .074, .070, .056][i], c = H.f[i], a0 = (H.spread || .05) * (-1.5 + i);
    let q = V(x * 1.02, .078, 0), a = c * .5; const pts = [V(x * .8, .05, 0), q.clone()];
    for (let k = 0; k < 3; k++) { q = q.clone().add(V(Math.sin(a0) * L * .42, Math.cos(a) * L * .42, Math.sin(a) * L * .42)); pts.push(q); a += c * .72; }
    new Tube(10, 10, mat, g).update(curve(pts), u => .0155 * (u > .93 ? .55 : u > .85 ? .88 : 1) * (1 - u * .12), V(1, 0, 0)); sph(.0132, mat, pts[4].toArray(), g);
  }
  { const pts = H.up ? [V(.035, .03, .01), V(.052, .06, .012), V(.056, .11, .006), V(.052, .165, -.008)] : [V(.03, .025, .01), V(.058, .045, .018 + H.th * .012), V(.066 - H.th * .012, .073, .022 + H.th * .022), V(.062 - H.th * .032, .096, .022 + H.th * .03)];
    if (H.up) for (const q of pts) { const x = q.x; q.x = x + .0; }
    new Tube(10, 10, mat, g).update(curve(pts), u => (H.up ? .021 : .0185) * (u > .93 ? .6 : u > .85 ? .9 : 1), V(0, 0, 1)); sph(H.up ? .0165 : .0155, mat, pts[3].toArray(), g); }
  g.scale.setScalar(s); g.traverse(m => { if (m.isMesh && m.geometry.attributes.color === undefined) m.geometry.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(m.geometry.attributes.position.count * 3).fill(1), 3)); });
  return g;
}

/* ---------- watak ---------- */
export function makeChar(o) {
  const c = { o }, root = c.root = grp(null), skinC = new THREE.Color(o.skin), blushC = new THREE.Color(o.blush);
  const skin = skinMat(), bodySkin = skinMat({ color: skinC });
  const hR = o.headR, S = headShape(o.head || {});
  c.torso = grp(root); c.head = grp(root); const hd = grp(c.head); hd.scale.setScalar(hR); c.hd = hd;
  /* kulit muka berlapis warna */
  const lip = V(0, -.45, .9).normalize(), sp = [[V(.6, -.22, .75).normalize(), .24, .75], [V(-.6, -.22, .75).normalize(), .24, .75], [V(0, -.12, 1).normalize(), .13, .55], [V(1, 0, 0), .25, .3], [V(-1, 0, 0), .25, .3], [V(0, -.8, .6).normalize(), .2, .2]];
  const dk = skinC.clone().multiplyScalar(.6);
  const col = d => { let k = 0; for (const [q, s, a] of sp) k += a * gs(Math.acos(clamp(d.dot(q), -1, 1)), s); const r = skinC.clone().lerp(blushC, clamp(k * (o.blushAmt ?? .6))); const e = Math.max(gs(d.distanceTo(V(.37, .1, .92).normalize()), .17), gs(d.distanceTo(V(-.37, .1, .92).normalize()), .17)); r.lerp(dk, e * (o.lidDark ?? .25)); if (o.stubble) r.lerp(new THREE.Color('#5a4438'), o.stubble * clamp((-d.y - .32) * 3) * clamp(d.z * 2 + .4)); return r; };
  mesh(sphereMesh(S, col), skin, null, hd);
  const zAt = (x, y) => { let d = V(x, y, 1).normalize(); for (let i = 0; i < 5; i++) { const q = S(d); d.x += (x - q.x) * .8; d.y += (y - q.y) * .8; d.normalize(); } return S(d); };
  const onFace = (x, y, off = 0) => { const q = zAt(x, y); return q.add(q.clone().normalize().multiplyScalar(off)); };
  /* telinga */
  for (const s of [-1, 1]) if (!o.tudung) { const e = grp(hd, [s * (o.head?.W || 1) * 1.0, -.02, -.02]); e.rotation.set(0, s * .45, s * -.12); const m1 = sph(.2, bodySkin, null, e, [.38, 1.12, .8]); m1.geometry.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(m1.geometry.attributes.position.count * 3).fill(1), 3)); const t = mesh(new THREE.TorusGeometry(.13, .035, 12, 28, 4.6), bodySkin, [s * .05, .02, .03], e); t.geometry.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(t.geometry.attributes.position.count * 3).fill(1), 3)); t.rotation.y = s * 1.3; }
  /* mata */
  const eR = o.eyeR || .245, ex = o.eyeX || .35, ey = .09, eyes = []; const white = gloss('#f7f3ee', { roughness: .22 }), lidM = skinMat({ side: THREE.DoubleSide, color: skinC.clone().lerp(dk, .28) }), iris = gloss('#fff', { map: irisTex(...(o.iris || ['#2c1509', '#6b3a1a', '#b3743a'])), roughness: .2 });
  const lashM = std('#120a08', .6), hi = glow('#ffffff', 1.6);
  for (const s of [-1, 1]) {
    const g = grp(hd, [s * ex, ey, zAt(s * ex, ey).z - eR * .62]); g.scale.set(1, 1.14, .92); g.rotation.y = s * .16;
    const ball = grp(g); mesh(new THREE.SphereGeometry(eR, 40, 28), white, null, ball);
    const ir = mesh(new THREE.SphereGeometry(eR * 1.012, 40, 14, 0, Math.PI * 2, 0, .66), iris, null, ball, false); ir.rotation.x = Math.PI / 2;
    const pos = ir.geometry.attributes.position, uv = ir.geometry.attributes.uv; for (let i = 0; i < pos.count; i++) uv.setY(i, 1 - Math.acos(clamp(pos.getY(i) / (eR * 1.012), -1, 1)) / .66);
    const h1 = mesh(new THREE.SphereGeometry(eR * .13, 12, 10), hi, [-eR * .28, eR * .34, eR * .93], g, false), h2 = mesh(new THREE.SphereGeometry(eR * .06, 10, 8), hi, [eR * .24, -eR * .2, eR * .985], g, false);
    const mk = (r) => { const q = new THREE.SphereGeometry(r, 40, 16, 0, Math.PI * 2, 0, Math.PI / 2); q.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(q.attributes.position.count * 3).fill(1), 3)); return q; };
    const up = grp(g), um = mesh(mk(eR * 1.075), lidM, null, up), lo = grp(g), lm = mesh(mk(eR * 1.065), lidM, null, lo); lm.rotation.x = Math.PI;
    const rim = mesh(new THREE.TorusGeometry(eR * 1.078, eR * (o.fem ? .052 : .026), 8, 48, Math.PI), lashM, null, up, false); rim.rotation.x = Math.PI / 2;
    if (o.fem) for (let k = 0; k < 4; k++) { const a = s > 0 ? .25 + k * .17 : Math.PI - .25 - k * .17; const L = new Tube(6, 6, lashM, up); const q = V(Math.cos(a), 0, Math.sin(a)).multiplyScalar(eR * 1.08); L.update(curve([q, q.clone().multiplyScalar(1.14).add(V(s * .01, .015, 0)), q.clone().multiplyScalar(1.24).add(V(s * .03, .055, 0))]), u => eR * .045 * (1 - u * .85)); }
    eyes.push({ g, ball, up, lo, s, h1, h2 });
  }
  /* kening, mulut */
  const browM = hairMat(o.hairC || '#17100d'); const brows = [-1, 1].map(s => ({ s, t: new Tube(18, 10, browM, hd) }));
  const mN = 28, mM = 10, mg = new THREE.BufferGeometry(), mp = new Float32Array((mN + 1) * (mM + 1) * 3), mu = new Float32Array((mN + 1) * (mM + 1) * 2), mi = [];
  for (let i = 0; i <= mN; i++) for (let j = 0; j <= mM; j++) { const k = i * (mM + 1) + j; mu[k * 2] = i / mN; mu[k * 2 + 1] = j / mM; if (i < mN && j < mM) mi.push(k, k + mM + 1, k + 1, k + 1, k + mM + 1, k + mM + 2); }
  mg.setAttribute('position', new THREE.BufferAttribute(mp, 3)); mg.setAttribute('uv', new THREE.BufferAttribute(mu, 2)); mg.setIndex(mi); mg.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(mp.length).map((_, i) => i % 3 == 2 ? 1 : 0), 3));
  const mU = { uOpen: { value: 0 }, uH: { value: 0 } };
  const mouthM = new THREE.MeshStandardMaterial({ roughness: .35, side: THREE.DoubleSide });
  mouthM.onBeforeCompile = s => { Object.assign(s.uniforms, mU); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vM;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvM=uv;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vM; uniform float uOpen,uH;').replace('#include <color_fragment>', `
      float yy = vM.y*uH, dx=abs(vM.x-.5)*2.; vec3 cv = mix(vec3(.10,.012,.012), vec3(.24,.03,.035), smoothstep(.3,1.,vM.y));
      float teeth = (1.-smoothstep(.052,.062,yy)) * (1.-smoothstep(.78,.86,dx)); cv = mix(cv, vec3(.93,.90,.86)*(1.-.35*dx*dx), teeth);
      float tg = smoothstep(.62-.0*dx,.70, vM.y - dx*dx*.35) * smoothstep(.05,.12,uH); cv = mix(cv, vec3(.72,.17,.17), tg*(1.-teeth)); diffuseColor.rgb = cv;`); };
  const mm = mesh(mg, mouthM, null, hd, false); mm.frustumCulled = false;
  const lipM = skinMat({ color: skinC.clone().lerp(new THREE.Color(o.lip || '#9a4a3c'), o.fem ? .8 : .5) }), lips = new Tube(56, 10, lipM, hd, true); lips.mesh.castShadow = false;
  /* rambut */
  const hm = c.hairMat = hairMat(o.hairC || '#17100d');
  if (o.hair) {
    const line = o.hairLine || (d => { const a = Math.atan2(d.x, d.z), aa = Math.abs(a); const h = aa < .95 ? .50 + .05 * Math.cos(a * 3) : aa < 1.55 ? lerp(.48, -.12, (aa - .95) / .6) : aa < 1.85 ? lerp(-.12, .1, (aa - 1.55) / .3) : lerp(.1, -.52, clamp((aa - 1.85) / .5)); return d.y - h; });
    const th = o.hairThick || .13, vol = o.hairVol || (() => 0);
    mesh(sphereMesh(d => { const k = clamp(line(d) / (o.hairSoft || .2)), m = k * k * (3 - 2 * k); const a = Math.atan2(d.x, d.z); const strand = (Math.sin(a * 26 + d.y * 9 + Math.sin(d.y * 7) * 2) * .5 + Math.sin(a * 47 + d.y * 13) * .3) * .014; const q = S(d); const L = q.length(); return q.multiplyScalar((L * .975 + (th + strand + vol(d)) * m) / L); }, null, 190, 120), hm, null, hd);
    if (o.quiff) for (const [x, y, z, dx, dy, dz, r] of o.quiff) { const a = V(x, y, z), b = V(x + dx * .55, y + dy * .9, z + dz * .5), e = V(x + dx, y + dy, z + dz); new Tube(16, 12, hm, hd).update(curve([a, b, e]), u => [r * Math.sin(Math.PI * clamp(.18 + u * .82)) + .004, r * .62 * Math.sin(Math.PI * clamp(.18 + u * .82)) + .004]); }
  }
  if (o.longHair) { // rambut panjang belakang dan sisi
    const tab = [[-2.05, .30, -.18, .42], [-1.7, .62, -.10, .68], [-1.1, .86, .0, .92], [-.4, 1.02, .12, 1.06], [.2, 1.08, .2, 1.1], [.75, .85, .3, .9]].map(r => [r[0], r[1], r[2] + .02, r[3]]);
    const bk = ringSurface(tab, hm, hd, (a, h) => .022 * Math.sin(a * 23 + h * 4) + .012 * Math.sin(a * 41)); bk.material = hm;
    for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { const z = .60 - k * .22, w = .985 + k * .035; const pts = [V(s * (.03 + k * .015), 1.13 - k * .015, z * .62), V(s * .42, 1.03 - k * .01, z * .98), V(s * (.80 + k * .02), .62, z * 1.02 + .02), V(s * w, .0, z * .82), V(s * (w + .02), -.75, z * .72), V(s * (w - .10), -1.45, z * .72 + .06), V(s * (w - .30), -1.98 - k * .05, z * .8 + .04)];
      new Tube(40, 14, hm, hd).update(curve(pts), u => [.23 * Math.pow(Math.sin(Math.PI * clamp(.10 + u * .87)), .7) + .008, .10 * Math.pow(Math.sin(Math.PI * clamp(.10 + u * .87)), .7) + .006], V(s, .2, .4)); }
  }
  if (o.mustache) for (const s of [-1, 1]) new Tube(18, 12, hm, hd).update(curve([onFace(s * .01, -.30, .03), onFace(s * .13, -.305, .045), onFace(s * .27, -.37, .035), onFace(s * .36, -.43, .015)]), u => [.058 * Math.sin(Math.PI * clamp(.25 + u * .73)) + .006, .05 * Math.sin(Math.PI * clamp(.25 + u * .73)) + .004]);
  if (o.tudung) {
    const tm = cloth(o.tudung, { side: THREE.DoubleSide, bumpScale: .25 });
    const op = d => { const x = d.x / .80, y = (d.y + .06) / (d.y > -.06 ? .74 : .92); return d.z > 0 ? Math.sqrt(x * x + y * y) : 9; };
    mesh(sphereMesh(d => { const e = op(d), k = clamp((e - .97) / .10); const q = S(d), L = q.length(); const f = .012 * Math.sin(Math.atan2(d.x, d.y) * 9 + d.z * 6) * k; const peak = .06 * gs(d.x, .16) * clamp(d.y) * clamp(d.z + .3); return q.multiplyScalar((L * (k > 0 ? 1.0 : .9) + (.085 + f + peak) * Math.sqrt(k)) / L); }, null, 170, 120), tm, null, hd);
    ringSurface([[-1.15, .66, .62, .74], [-.95, .74, .74, .84], [-.72, .80, .78, .92], [-.4, .90, .55, 1.0]], tm, hd, (a, h) => .015 * Math.sin(a * 7 + h * 4));
    { // kelim licin di sekeliling muka
      const edge = new Tube(120, 14, tm, hd, true), pt = u => { const a = u * Math.PI * 2, x = .80 * Math.cos(a), y = -.06 + (Math.sin(a) > 0 ? .74 : .92) * Math.sin(a), d = V(x, y, Math.sqrt(Math.max(.02, 1 - x * x - y * y))).normalize(), q = S(d); return q.multiplyScalar(1 + .035 / q.length()); };
      edge.update(pt, () => .058); }
    // labuh: jatuh dari bawah dagu melepasi dada hingga ke pinggang, ikut badan (bukan kepala)
    const L = ringSurface([[-.08, .312, .245, .225], [.08, .298, .236, .214], [.24, .276, .220, .200], [.38, .252, .206, .186], [.48, .230, .200, .180], [.55, .212, .200, .184], [.61, .196, .196, .184], [.66, .172, .172, .172], [.69, .140, .140, .150]], tm, c.torso, (a, h) => (1 - h) * .045 * Math.sin(a * 8 + h * 5 + 1) + (1 - h) * .02 * Math.sin(a * 15 + 2) + .014 * Math.sin(a * 5 - h * 9) + .022 * Math.exp(-(((h - .78) / .1) ** 2)) * Math.sin(a * 3 + h * 26));
    const q = L.geometry.attributes.position; for (let i = 0; i < q.count; i++) { const h = clamp((q.getY(i) + .08) / .77), f = q.getZ(i) / .25; q.setY(i, q.getY(i) - (1 - h) * (1 - h) * .085 * f); } smoothSeam(L.geometry, 48, 64);
  }
  /* badan */
  const B = o.body, tH = B.H; c.tH = tH;
  const top = cloth(o.top, o.topMap ? { map: o.topMap, color: '#fff' } : {}); c.topMat = top;
  c.torsoMesh = ringSurface(B.tab.map(r => [r[0] * tH, r[1], r[2], r[3]]), top, c.torso, B.fold);
  c.surf = (h, a, off = 0) => { const [, w, f, b] = interp(B.tab, h), s = Math.sin(a), q = Math.cos(a); return V((w + off) * s, h * tH, ((q > 0 ? f : b) + off) * q); };
  if (o.collar) { const cm = cloth(o.collar); const t = new Tube(40, 10, cm, c.torso, true); t.update(u => { const a = u * Math.PI * 2; const q = c.surf(.985, a, .012); q.y += .004 - Math.max(0, Math.cos(a)) * .022; return q; }, () => [.016, .024]);
    if (o.lapel) for (const s of [-1, 1]) { const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(s * .085, .01); sh.lineTo(s * .075, -.045); sh.lineTo(s * .02, -.075); const g = new THREE.ExtrudeGeometry(sh, { depth: .008, bevelSize: .004, bevelThickness: .004, bevelSegments: 2 }); const l = mesh(g, cm, null, c.torso); const q = c.surf(.93, 0, .012); l.position.copy(q); l.rotation.set(-.62, s * .25, 0); } }
  if (o.buttons) { const bm = gloss(o.buttons); for (const h of [.78, .62, .46, .30]) { const q = c.surf(h, 0, .003); const b = mesh(new THREE.CylinderGeometry(.011, .011, .006, 18), bm, q.toArray(), c.torso); b.rotation.x = Math.PI / 2 - (h > .5 ? .35 : 0); } }
  if (o.bag) { const bm = cloth('#5b4632'), st = new Tube(50, 8, bm, c.torso, true); st.update(u => { const a = u * Math.PI * 2; const h = .52 + .40 * Math.sin(a + .0) * 1; return c.surf(clamp(h, .1, .93), a, .008); }, () => [.018, .006], V(0, 1, 0)); const g = grp(c.torso); const q = c.surf(.14, -1.25, .055); g.position.copy(q); g.rotation.y = -1.25; box(.2, .15, .075, bm, [0, 0, 0], g, .03); box(.2, .085, .085, cloth('#6d553d'), [0, .036, .003], g, .025); sph(.013, gloss('#d9b45a', { metalness: .8 }), [0, .0, .048], g); }
  const nk = new Tube(8, 20, bodySkin, root); c.neck = nk;
  /* anggota */
  const sl = o.sleeveMat ? cloth(o.sleeveMat) : cloth(o.top); const armR = B.arm || .05;
  c.arms = [-1, 1].map(s => { const g = {}; g.s = s; g.skin = new Tube(26, 16, bodySkin, root); g.sleeve = new Tube(18, 18, sl, root); if (o.cuff) g.cuff = new Tube(3, 18, cloth(o.cuff), root); g.hand = grp(root); g.kinds = {}; return g; });
  const pm = cloth(o.pants || '#33435e'), shoe = gloss(o.shoe || '#e9e6e0', { roughness: .5, clearcoat: .3 }), sole = std('#f4f1ea', .7);
  c.legs = o.dress ? [] : [-1, 1].map(s => { const g = { s, t: new Tube(26, 18, pm, root), f: grp(root) }; sph(.075, shoe, [0, .05, .045], g.f, [.92, .72, 1.6]); sph(.078, sole, [0, .024, .045], g.f, [.98, .30, 1.66]); return g; });
  if (!o.dress) { c.pelvis = sph(1, pm, null, root); }
  const ik = (a, b, l1, l2, pole) => { const d = b.clone().sub(a); let L = d.length(); const mx = (l1 + l2) * .999; if (L > mx) { d.multiplyScalar(mx / L); L = mx; b = a.clone().add(d); } const u = d.clone().normalize(), x = (l1 * l1 - l2 * l2 + L * L) / (2 * L), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)); const pl = pole.clone().sub(u.clone().multiplyScalar(pole.dot(u))).normalize(); return [a.clone().add(u.clone().multiplyScalar(x)).add(pl.multiplyScalar(h)), b]; };
  const legH = o.legH; c.legH = legH;
  c.pose = q => {
    const t = q.t || 0, sd = o.seed || 0, br = Math.sin(t * 2.1 + sd) * .5 + .5;
    root.position.set(q.x || 0, q.y || 0, q.z || 0); root.rotation.y = q.ry || 0; if (q.scale) root.scale.setScalar(q.scale);
    const hip = V(q.hx || 0, q.hipY ?? legH, q.hz || 0);
    c.torso.position.copy(hip); c.torso.rotation.set((q.lean || 0) + br * .008, q.twist || 0, (q.roll || 0) + Math.sin(t * .9 + sd) * .008); c.torso.scale.set(1 + br * .012, 1 + br * .006, 1 + br * .02); c.torso.updateMatrix();
    const M = c.torso.matrix, at = (x, y, z) => V(x, y, z).applyMatrix4(M);
    if (c.pelvis) { c.pelvis.position.copy(hip).add(V(0, .03, 0)); const bw = interp(B.tab, .02); c.pelvis.scale.set(bw[1] * .93, .15, (bw[2] + bw[3]) * .46); }
    const nb = at(0, tH * .95, B.neckZ || 0), nt = at(0, tH + (B.neck || .05), (B.neckZ || 0) + .012);
    c.head.position.copy(nt).add(V(0, hR * .86, hR * .12).applyEuler(new THREE.Euler((q.lean || 0) * .6, 0, (q.roll || 0) * .6)));
    c.head.rotation.set((q.hrx || 0) + Math.sin(t * 1.1 + sd) * .012, (q.hry || 0) + Math.sin(t * .7 + sd * 2) * .02, (q.hrz || 0) + Math.sin(t * .8 + sd) * .012, 'YXZ');
    nk.update(curve([nb.clone().add(V(0, -.03, 0)), nb, c.head.position.clone().add(V(0, -hR * .3, -hR * .12))]), u => (B.neckR || .07) * (1 + .25 * (1 - u)));
    for (const g of c.arms) {
      const s = g.s, k = s < 0 ? 'R' : 'L'; const sh = at(s * B.sw, tH * (B.shY || .82), 0), l1 = B.a1, l2 = B.a2;
      let tg = q['hand' + k]; tg = tg ? V(...tg) : at(s * (B.sw + (o.tudung ? .045 : .09)), tH * .82 - (l1 + l2) * .93, .07);
      const pole = q['pole' + k] ? V(...q['pole' + k]) : V(s * .7, -.6, -.7); const [el, wr] = ik(sh, tg, l1, l2, pole);
      const cv = curve([sh.clone().add(V(-s * armR * 1.0, armR * .25, 0)), sh.clone().lerp(el, .5), sh.clone().lerp(el, .86), el.clone().lerp(wr, .16), el.clone().lerp(wr, .55), wr]);
      g.skin.update(cv, u => armR * (.55 + .45 * clamp(u * 6)) * (1 - .34 * u) * (1 + .1 * gs(u - .62, .12)) * Math.sqrt(Math.max(.0004, 1 - Math.pow(clamp((u - .9) / .1), 2))));
      const sL = o.sleeve || .42; g.sleeve.update(u => cv(u * sL), u => armR * (B.slv || 1.34) * (1 - u * sL * .30) * Math.sqrt(1 - .8 * Math.pow(1 - clamp(u / .16), 2)) * (1 - .16 * Math.pow(clamp((u - .8) / .2), 2)) + (o.longSl ? 0 : .006 * u));
      if (g.cuff) g.cuff.update(u => cv(sL - .035 + u * .04), () => armR * (B.slv || 1.34) * (1 - sL * .28) + .009);
      const kind = q['pose' + k] || 'relax'; if (!g.kinds[kind]) { g.kinds[kind] = handMesh(kind, bodySkin, B.hand || 1); g.hand.add(g.kinds[kind]); } for (const n in g.kinds) g.kinds[n].visible = n === kind;
      const dir = wr.clone().sub(el).normalize(); g.hand.position.copy(wr).add(dir.clone().multiplyScalar(-.012));
      if (q['rot' + k]) g.hand.rotation.set(...q['rot' + k]); else { const y = dir, dn = clamp((-dir.y - .35) * 2.2), x = V(-s * (1 - dn), 0, dn * .95 + .02).multiplyScalar(-s); x.sub(y.clone().multiplyScalar(x.dot(y))).normalize(); const z = V(0, 0, 0).crossVectors(x, y); g.hand.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); }
      g.hand.scale.x = 1; for (const n in g.kinds) { const hs = B.hand || 1; g.kinds[n].scale.set(hs * -s, hs, hs); if (!q['rot' + k]) g.kinds[n].rotation.y = 0; }
      g.wr = wr;
    }
    for (const g of c.legs) { const k = g.s < 0 ? 'R' : 'L', a = hip.clone().add(V(g.s * B.hipW, .03, 0)), f = V(...(q['foot' + k] || [g.s * (B.hipW + .015), 0, 0])), an = f.clone().add(V(0, .085, 0)); const [kn, w] = ik(a, an, legH * .53, legH * .5, V(g.s * .15, 0, 1)); const cv = curve([a, a.clone().lerp(kn, .55), a.clone().lerp(kn, .92), kn.clone().lerp(w, .12), kn.clone().lerp(w, .6), w]); g.t.update(cv, u => B.leg * (1 - .36 * u)); g.f.position.copy(f); g.f.rotation.set(q['footRx' + k] || 0, g.s * .18, 0); }
    /* muka */
    const seedB = (t + sd * 1.37) % (o.blinkEvery || 3.4), bl = q.noBlink ? 0 : seedB < .16 ? Math.sin(seedB / .16 * Math.PI) : 0;
    const lid = lerp(q.lid ?? 1, 0, bl), sq = q.squint || 0, look = q.look || [0, 0], sadT = q.sad || 0;
    for (const e of eyes) { e.ball.rotation.set(-look[1] * .5, look[0] * .55 - e.s * .16 + e.s * -.02, 0); const w = q.wide || 0;
      e.up.rotation.set(lerp(.22, -.62 - w * .3, lid), 0, e.s * -sadT * .34); e.lo.rotation.set(lerp(-.16, .72 + w * .2, lid) - sq * .62, 0, 0); e.h1.visible = e.h2.visible = lid > .35; }
    const bR = q.browUp || 0, bA = q.browIn || 0; // browIn>0: sedih (dalam naik), <0: tegas
    for (const b of brows) { const s = b.s, bw = o.browW || .034, r = (s < 0 ? (q.browUpR ?? bR) : bR); b.t.update(u => { const x = s * lerp(.13, .60, u), y = .475 + r * .13 + (.5 - u) * bA * .22 + .055 * Math.sin(u * Math.PI) - u * .03; return onFace(x, y, .02); }, u => [bw * (.7 + .6 * Math.sin(Math.PI * clamp(.2 + u * .75))), bw * .7 * Math.sin(Math.PI * clamp(.2 + u * .78))]); }
    const op = clamp(q.open || 0), sm = q.smile ?? .2, wd = (o.mouthW || .25) * (1 + sm * .28 - op * (q.round || .18)) , my = -.47, H = op * .27 + .004; mU.uH.value = H; mU.uOpen.value = op;
    const yT = x => { const n = x / wd; return my + (sm * .11) * (n * n - .3) + op * .045 * (1 - n * n); }, yB = x => { const n = clamp(Math.abs(x / wd)); return yT(x) - H * Math.sqrt(1 - Math.pow(n, 2.4)); };
    const shift = q.mx || 0;
    for (let i = 0; i <= mN; i++) { const x = lerp(-wd, wd, i / mN), a = yT(x), b = yB(x); for (let j = 0; j <= mM; j++) { const v = onFace(x + shift, lerp(a, b, j / mM), .006), k = (i * (mM + 1) + j) * 3; mp[k] = v.x; mp[k + 1] = v.y; mp[k + 2] = v.z; } } mg.attributes.position.needsUpdate = true;
    lips.update(u => { const top = u < .5, x = top ? lerp(-wd, wd, u * 2) : lerp(wd, -wd, u * 2 - 1); return onFace(x + shift, (top ? yT(x) + (o.fem ? .012 * Math.cos(x / wd * 6) : 0) : yB(x) - .004), .008); }, u => { const n = Math.abs((u < .5 ? u * 2 : u * 2 - 1) - .5) * 2, k = 1 - .65 * n * n; return (o.fem ? .025 : .019) * k + .003; });
    return c;
  };
  return c;
}

/* ---------- pasca-proses: AO, kedalaman medan, bloom, gred ---------- */
export class Post {
  constructor(r, w, h) {
    this.r = r; this.w = w; this.h = h; const F = THREE.HalfFloatType, rt = (x, y, o = {}) => new THREE.WebGLRenderTarget(x, y, { type: F, depthBuffer: false, ...o });
    this.main = rt(w, h, { samples: 4, depthBuffer: true, depthTexture: new THREE.DepthTexture(w, h, THREE.UnsignedIntType) });
    const hw = w >> 1, hh = h >> 1; this.ao = rt(hw, hh); this.ao2 = rt(hw, hh); this.half = rt(hw, hh); this.dof = rt(hw, hh); this.b1 = rt(w >> 3, h >> 3); this.b2 = rt(w >> 3, h >> 3); this.b3 = rt(w >> 3, h >> 3);
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.s = new THREE.Scene(); this.s.add(this.q); this.q.frustumCulled = false;
    const vs = 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }';
    const lin = `uniform sampler2D tD; uniform float n,f; float Z(vec2 u){ float d=textureLod(tD,u,0.).r; return n*f/(f-d*(f-n)); }`;
    const M = (fs, u) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: 'varying vec2 v;\n' + fs, uniforms: u, depthTest: false, depthWrite: false });
    const D = { tD: { value: this.main.depthTexture }, n: { value: .1 }, f: { value: 40 } }; this.D = D; const px = { value: new THREE.Vector2(1 / w, 1 / h) };
    this.mAO = M(lin + `uniform vec2 px, tn; vec3 P(vec2 u){ float z=Z(u); return vec3((u*2.-1.)*tn*z,-z);} 
      void main(){ vec3 p=P(v); if(-p.z>38.){gl_FragColor=vec4(1.);return;} vec2 e=px*1.5;
      vec3 a=P(v+vec2(e.x,0.))-p,b=p-P(v-vec2(e.x,0.)),c=P(v+vec2(0.,e.y))-p,d=p-P(v-vec2(0.,e.y)); vec3 N=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(d.z)?c:d));
      float r0=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.283; float o=0.; float R=.22; 
      for(int i=0;i<14;i++){ float k=(float(i)+.5)/14.; float an=r0+float(i)*2.39996; vec2 s=vec2(cos(an),sin(an))*sqrt(k)*R/(-p.z)/tn*.5; vec3 w=P(v+s)-p; float L=length(w); o+=max(0.,dot(w,N)/(L+1e-4)-.12)*smoothstep(R*1.6,R*.3,L); }
      gl_FragColor=vec4(vec3(clamp(1.-o/14.*2.3,0.,1.)),1.); }`, { ...D, px, tn: { value: new THREE.Vector2() } });
    this.mBlur = M(lin + `uniform sampler2D t; uniform vec2 px; void main(){ float z=Z(v),s=0.,w=0.; for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){ vec2 u=v+vec2(x,y)*px*2.; float k=exp(-abs(Z(u)-z)*14.); s+=texture2D(t,u).r*k; w+=k;} gl_FragColor=vec4(vec3(s/w),1.); }`, { ...D, px, t: { value: null } });
    this.mHalf = M(lin + `uniform sampler2D t; uniform float fd,ap; void main(){ vec3 c=min(texture2D(t,v).rgb,vec3(8.)); float z=Z(v); gl_FragColor=vec4(c,clamp((z-fd)/z*ap,-1.,1.)); }`, { ...D, t: { value: null }, fd: { value: 3 }, ap: { value: 1 } });
    this.mDof = M(`uniform sampler2D t; uniform vec2 px; void main(){ vec4 c=texture2D(t,v); vec3 s=c.rgb; float w=1.; for(int i=0;i<26;i++){ float k=sqrt((float(i)+.5)/26.); float a=float(i)*2.39996; vec2 o=vec2(cos(a),sin(a))*k; vec4 q=texture2D(t,v+o*px*26.*max(abs(c.a),.0)); float cc=abs(q.a)>=abs(c.a)*.9? 1.: smoothstep(k*abs(c.a)-.1,k*abs(c.a)+.05,abs(q.a)); cc=max(cc,.02); cc*=1.+dot(q.rgb,vec3(.333))*.6; s+=q.rgb*cc; w+=cc;} gl_FragColor=vec4(s/w,c.a); }`, { t: { value: null }, px });
    this.mThr = M(`uniform sampler2D t; void main(){ vec3 c=vec3(0.); for(int x=0;x<3;x++)for(int y=0;y<3;y++){ vec3 q=texture2D(t,v+(vec2(x,y)-1.)*vec2(.0025,.0016)).rgb; float l=max(q.r,max(q.g,q.b)); c+=q*smoothstep(.85,1.6,l);} gl_FragColor=vec4(min(c/9.,vec3(4.)),1.); }`, { t: { value: null } });
    this.mG = M(`uniform sampler2D t; uniform vec2 d; void main(){ vec3 c=vec3(0.); float w=0.; for(int i=-8;i<=8;i++){ float k=exp(-float(i*i)/28.); c+=texture2D(t,v+d*float(i)).rgb*k; w+=k;} gl_FragColor=vec4(c/w,1.); }`, { t: { value: null }, d: { value: new THREE.Vector2() } });
    this.mEnd = M(lin + `uniform sampler2D t,tA,tF,tB; uniform float fd,ap,sat,bloom,time,vig,expo; uniform vec3 tint; uniform float tk;
      vec3 neutral(vec3 c){ float s=.76,x=min(c.r,min(c.g,c.b)); float o=x<.08? x-6.25*x*x : .04; c-=o; float p=max(c.r,max(c.g,c.b)); if(p<s) return c; float d=1.-s; float np=1.-d*d/(p+d-s); c*=np/p; float g=1.-1./(.15*(p-np)+1.); return mix(c,vec3(np),g);} 
      void main(){ vec3 c=texture2D(t,v).rgb; float ao=texture2D(tA,v).r; vec4 q=texture2D(tF,v); float z=Z(v); float k=smoothstep(.06,.22,abs(clamp((z-fd)/z*ap,-1.,1.))); 
      c=mix(c,q.rgb,k); c*=mix(vec3(1.),mix(vec3(.42,.22,.24),vec3(1.),ao),.85); c+=texture2D(tB,v).rgb*bloom; c*=expo;
      c=neutral(c); float l=dot(c,vec3(.3,.59,.11)); c=mix(vec3(l),c,sat); c=mix(c,tint*(l*1.25+.02),tk); 
      c=pow(max(c,0.),vec3(1./2.2)); c=mix(c,c*c*(3.-2.*c),.22); vec2 e=(v-.5)*vec2(.85,1.); c*=1.-vig*smoothstep(.18,.62,dot(e,e)*1.6);
      c+=(fract(sin(dot(gl_FragCoord.xy+fract(time)*91.,vec2(12.9898,78.233)))*43758.5453)-.5)*.018; gl_FragColor=vec4(c,1.); }`,
      { ...D, t: { value: null }, tA: { value: null }, tF: { value: null }, tB: { value: null }, fd: { value: 3 }, ap: { value: 1 }, sat: { value: 1 }, bloom: { value: .5 }, time: { value: 0 }, vig: { value: .5 }, expo: { value: 1 }, tint: { value: new THREE.Color('#fff') }, tk: { value: 0 } });
  }
  pass(m, target) { this.q.material = m; this.r.setRenderTarget(target); this.r.render(this.s, this.cam); }
  render(scene, cam, g) {
    const r = this.r; r.setRenderTarget(this.main); r.clear(); r.render(scene, cam);
    this.D.n.value = cam.near; this.D.f.value = cam.far; const th = Math.tan(cam.fov * Math.PI / 360); this.mAO.uniforms.tn.value.set(th * cam.aspect, th);
    const T = this.main.texture; this.pass(this.mAO, this.ao); this.mBlur.uniforms.t.value = this.ao.texture; this.pass(this.mBlur, this.ao2);
    const u = this.mHalf.uniforms; u.t.value = T; u.fd.value = g.focus; u.ap.value = g.ap; this.pass(this.mHalf, this.half); this.mDof.uniforms.t.value = this.half.texture; this.pass(this.mDof, this.dof);
    this.mThr.uniforms.t.value = this.half.texture; this.pass(this.mThr, this.b1); const G = this.mG.uniforms;
    for (let i = 0; i < 2; i++) { G.t.value = i ? this.b3.texture : this.b1.texture; G.d.value.set((1 + i) / (this.w >> 3), 0); this.pass(this.mG, this.b2); G.t.value = this.b2.texture; G.d.value.set(0, (1 + i) / (this.h >> 3)); this.pass(this.mG, this.b3); }
    const e = this.mEnd.uniforms; e.t.value = T; e.tA.value = this.ao2.texture; e.tF.value = this.dof.texture; e.tB.value = this.b3.texture; e.fd.value = g.focus; e.ap.value = g.ap; e.sat.value = g.sat ?? 1; e.bloom.value = g.bloom ?? .5; e.vig.value = g.vig ?? .55; e.expo.value = g.expo ?? 1; e.tint.value.set(g.tint || '#fff'); e.tk.value = g.tk || 0; e.time.value = g.t;
    this.pass(this.mEnd, null);
  }
}
