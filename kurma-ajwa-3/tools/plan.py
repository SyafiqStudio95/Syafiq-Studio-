#!/usr/bin/env python3
"""Fill edit.json (theme, grade, hook, overlays, cards, sfx, tail) for the Kurma Ajwa voice-over edit.
Overlays are given as source anchors; each runs until the next one (film time)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(R, "edit.json"), encoding="utf8"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
END = t
def film(st):
    for a, b, f in segs:
        if a - 1e-6 <= st <= b + 1e-6: return fr(f + st - a)
    for a, b, f in segs:
        if st < a: return f
    raise SystemExit(st)

E["sources"] = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 11)}}
E["theme"] = {"fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
                        ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
              "tokens": {"--ink": "#120a06", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#e0a800", "--gold-hi": "#ffe680",
                         "--btn-ink": "#1d1400", "--ember": "#b0412a", "--serif": "\"Poppins\", Arial, sans-serif",
                         "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "300px",
                         "--cta-size": "112px", "--title-size": "104px", "--slam-size": "92px", "--hook-scrim": ".45",
                         "--panel": "440px", "--btn-hi": "#ffe45c", "--btn-deep": "#ffb400", "--yellow": "#ffd23f"}}
E["grade"] = {"note": "Same blue tabletop as the earlier Uhud shoots: teal-amber LUT quiets the cyan, dates stay rich; darker clips lifted.",
              "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.08, "whites": 0.02, "blacks": -0.03,
                                                  "temperature": 0.03, "vibrance": 0.1, "saturation": 0.02},
                       "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
                       "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
              "exposure": {"c1": 0, "a1": 0.05, "a2": 0.12, "a3": 0, "a4": 0, "a5": 0, "a6": 0, "a7": 0, "a8": 0.05, "a9": 0, "a10": 0},
              "bakedLut": "grading/teal-amber.cube"}

HOOK_END = film(3.16)  # second phrase starts: hook hands over here
h = [("a8", 0.5), ("a7", 15.2), ("a6", 6.2)]
each = fr(HOOK_END / 3); clips = []
for i, (s, a) in enumerate(h):
    d = each if i < 2 else fr(HOOK_END - 2 * each)
    clips.append({"src": s, "in": a, "out": fr(a + d)})
E["hook"] = {"overVoice": True, "clips": clips, "lines": [
    {"text": "BARU PUKUL 10 PAGI", "style": "kicker", "y": 600, "in": 0.05, "out": 2.0},
    {"text": "mata dah berat…", "style": "question", "y": 680, "in": 0.6, "out": 2.0},
    {"text": "MENGANTUK?", "style": "slam", "y": 600, "in": 2.0, "out": HOOK_END}]}

# b-roll over the black voice-over track: (source anchor, clip, in)
OV = [(3.16, "a1", 3.0), (5.90, "a2", 0.0), (8.04, "a8", 2.0), (9.90, "a9", 42.0), (12.36, "a6", 0.5),
      (15.58, "a7", 3.0), (17.60, "a7", 18.0), (19.28, "a10", 0.0), (22.02, "a3", 3.0), (24.74, "a6", 14.5),
      (26.84, "a5", 15.0), (28.40, "a5", 21.0), (30.92, "a4", 0.0), (33.48, "a8", 5.0), (35.08, "a3", 0.0),
      (37.96, "a9", 44.0), (40.00, "a10", 1.5)]
E["overlays"] = []
for k, (anc, s, a) in enumerate(OV):
    st = film(anc); nx = film(OV[k + 1][0]) if k + 1 < len(OV) else END
    E["overlays"].append({"mode": "full", "src": s, "in": a, "dur": fr(nx - st), "at": ["c1", anc]})
E["tail"] = {"src": "a2", "in": 2.6, "dur": 2.2}

A = lambda x: ["c1", x]
E["cards"] = [
    {"id": "p-mata", "kind": "photo", "in": A(3.16), "out": A(5.2), "image": "assets/images/tangga.jpg", "pos": "50% 35%", "tag": "Mata dah berat…"},
    {"id": "t-kopi", "kind": "title", "in": A(5.90), "out": A(7.7), "kicker": "Kopi kedua?", "title": "Biskut manis?", "sub": "lagi?", "y": 400},
    {"id": "t-tukar", "kind": "title", "in": A(8.04), "out": A(11.84), "kicker": "Cuba tukar", "title": "Kurma Ajwa", "sub": "simpan di meja kerja", "y": 360},
    {"id": "f-manis", "kind": "feature", "in": A(12.36), "out": A(15.4), "image": "assets/images/uhud1.jpg", "pos": "50% 50%", "stat": "Manis Asli", "statSize": 96, "label": "daripada buah itu sendiri"},
    {"id": "f-serat", "kind": "feature", "in": A(15.58), "out": A(17.4), "image": "assets/images/uhud2.jpg", "pos": "50% 50%", "stat": "Serat", "statSize": 96, "label": "kurma juga mengandungi"},
    {"id": "f-mineral", "kind": "feature", "in": A(17.60), "out": A(19.1), "image": "assets/images/uhud3.jpg", "pos": "50% 50%", "stat": "Kalium", "statSize": 96, "label": "dan magnesium"},
    {"id": "t-mudah", "kind": "title", "in": A(19.28), "out": A(21.7), "kicker": "Mudah dibawa", "title": "Tak perlu masak", "sub": "terus makan", "y": 360},
    {"id": "t-ingat", "kind": "title", "in": A(22.02), "out": A(24.74), "kicker": "Tetapi ingat", "title": "Sederhana", "sub": "ambil secukupnya", "y": 360},
    {"id": "p-air", "kind": "photo", "in": A(26.84), "out": A(28.4), "image": "assets/images/air.jpg", "pos": "50% 50%", "tag": "Minum air kosong"},
    {"id": "p-makan", "kind": "photo", "in": A(28.40), "out": A(30.8), "image": "assets/images/sarapan.jpg", "pos": "50% 55%", "tag": "Jangan abai makanan utama"},
    {"id": "p-kerja", "kind": "photo", "in": A(30.92), "out": A(33.3), "image": "assets/images/lari.jpg", "pos": "50% 45%", "tag": "Kerja keras setiap hari"},
    {"id": "t-produk", "kind": "title", "in": A(35.08), "out": A(37.9), "kicker": "Uhud Food", "title": "Kurma Ajwa Mix", "sub": "1kg · asli dan berpatutan", "y": 360},
    {"id": "p-kongsi", "kind": "photo", "in": A(37.96), "out": A(39.95), "image": "assets/images/pejabat.jpg", "pos": "50% 45%", "tag": "Kongsi dgn rakan sekerja"},
    {"id": "cta", "kind": "cta", "in": A(40.0), "buttonAt": A(40.64), "pulseAt": A(41.5), "kicker": "Kurma Ajwa Mix 1kg", "title": "Uhud Food", "by": "asli dan berpatutan", "button": "Tekan beg kuning"}]

W = lambda x, v=0.2: {"file": "whoosh.mp3", "at": A(x), "lead": 0.13, "dur": 0.57, "vol": v}
P = lambda x, v=0.3: {"file": "pop.mp3", "at": A(x), "lead": 0.1, "dur": 0.72, "vol": v}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
       {"file": "impact-bass-1.mp3", "at": 2.0, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for anc, *_ in OV: sfx.append(W(anc))
for c in E["cards"]:
    x = c["in"][1]
    if c["kind"] in ("photo", "feature"): sfx.append(P(x))
sfx += [{"file": "sparkle.mp3", "at": A(8.1), "dur": 1.8, "vol": 0.25}, {"file": "sparkle.mp3", "at": A(35.1), "dur": 1.8, "vol": 0.25},
        P(40.64, 0.35), {"file": "impact-bass-1.mp3", "at": A(41.5), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = sfx
json.dump(E, open(os.path.join(R, "edit.json"), "w"), ensure_ascii=False, indent=1)
print("hook", HOOK_END, "end", END, "overlays", len(OV))
