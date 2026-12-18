#!/usr/bin/env python3
"""Fill edit.json (everything but the edl, which toolkit/make_edl.py writes from keep.txt).
Overlay lengths are worked out from film time so the b-roll covers the black voice-over track end to end.
    python3 tools/gen_edit.py   (after make_edl)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
E = json.load(open(P, encoding="utf8"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)

E["sources"] = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 11)}}
E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#120a06", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#e0a800", "--gold-hi": "#ffe680",
            "--btn-ink": "#1d1400", "--ember": "#b0412a", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px",
            "--title-size": "104px", "--slam-size": "120px", "--hook-scrim": ".45", "--panel": "440px",
            "--btn-hi": "#ffe45c", "--btn-deep": "#ffb400", "--yellow": "#ffd23f"}}
E["grade"] = {
 "note": "Dark Ajwa dates on a cyan desk: teal-amber LUT calms the cyan and warms the dates; the darker bag shots lifted.",
 "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.1, "whites": 0.02, "blacks": -0.03,
          "temperature": 0.04, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.05, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": {**{f"a{i}": 0.0 for i in range(1, 11)}, "c1": 0.0, "a2": 0.12, "a1": 0.06, "a8": 0.06},
 "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
 "clips": [{"src": "a8", "in": 0.2, "out": 1.3}, {"src": "a7", "in": 13.5, "out": 14.6}, {"src": "a6", "in": 6.0, "out": 7.1}],
 "lines": [{"text": "PUKUL 4 PETANG.", "style": "slam", "y": 620, "in": 0.05, "out": 1.6},
           {"text": "perut mula", "style": "kicker", "y": 560, "in": 1.68, "out": 3.3},
           {"text": "BERBUNYI…", "style": "slam", "y": 660, "in": 2.2, "out": 3.3}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (3.41, "a5", 0.0),    # makan malam masih jauh
 (6.31, "a5", 9.0),    # tangan mencapai keropok, biskut, minuman manis
 (10.51, "a6", 6.0),   # cuba ganti dengan kurma Ajwa
 (12.75, "a8", 3.0),   # dan secawan teh tanpa gula
 (15.21, "a7", 15.0),  # manisnya semula jadi
 (17.11, "a7", 19.5),  # serat, penghadaman
 (19.87, "a6", 21.0),  # cukup untuk mengalas perut
 (21.53, "a9", 42.0),  # tanpa makan berlebihan
 (23.55, "a4", 0.0),   # ingat, ambil secukupnya
 (25.65, "a3", 13.0),  # bukan tentang larangan
 (28.15, "a8", 5.5),   # pilihan yang lebih bijak
 (30.89, "a1", 13.0),  # Kurma Ajwa Mix 1 kg
 (32.6, "a10", 0.5),   # label Uhud Food
 (34.51, "a2", 1.0),   # tekan beg kuning
 (36.07, "a9", 60.0),  # letak dalam troli
]
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
END = t
def film(st):
    for a, b, f in segs:
        if a - 1e-6 <= st <= b + 1e-6: return fr(f + st - a)
    nxt = [f for a, b, f in segs if a > st]
    return nxt[0]
ov = []
for k, (st, src, i) in enumerate(B):
    f0 = film(st); f1 = film(B[k + 1][0]) if k + 1 < len(B) else END
    ov.append({"mode": "full", "src": src, "in": i, "dur": fr(f1 - f0), "at": ["c1", st]})
E["overlays"] = ov
E["tail"] = {"src": "a9", "in": 15.5, "dur": 2.2}

c = lambda t: ["c1", t]
E["cards"] = [
 {"id": "t-malam", "kind": "title", "in": c(3.46), "out": c(6.0), "kicker": "Waktu makan malam", "title": "Masih Jauh", "sub": "perut dah lapar", "y": 330},
 {"id": "p-elak", "kind": "photo", "in": c(7.3), "out": c(10.3), "image": "assets/images/elak.jpg", "pos": "50% 72%", "tag": "Keropok · biskut · air manis"},
 {"id": "t-ganti", "kind": "title", "in": c(10.56), "out": c(12.7), "kicker": "Cuba ganti dengan", "title": "Kurma Ajwa", "sub": "beberapa biji pun cukup", "y": 330},
 {"id": "p-teh", "kind": "photo", "in": c(12.75), "out": c(15.0), "image": "assets/images/teh.jpg", "pos": "50% 50%", "tag": "Teh tanpa gula"},
 {"id": "f-manis", "kind": "feature", "in": c(15.26), "out": c(17.05), "image": "assets/images/uhud3.jpg", "pos": "50% 50%", "stat": "Manis Asli", "label": "semula jadi", "statSize": 96},
 {"id": "f-serat", "kind": "feature", "in": c(17.16), "out": c(19.7), "image": "assets/images/isi.jpg", "pos": "50% 50%", "stat": "Serat", "label": "bantu penghadaman"},
 {"id": "t-alas", "kind": "title", "in": c(19.92), "out": c(23.36), "kicker": "Cukup untuk", "title": "Alas Perut", "sub": "tanpa makan berlebihan", "y": 330},
 {"id": "t-cukup", "kind": "title", "in": c(23.6), "out": c(25.48), "kicker": "Ingat,", "title": "Secukupnya", "sub": "ambil ikut keperluan", "y": 330},
 {"id": "p-pilihan", "kind": "photo", "in": c(25.7), "out": c(28.0), "image": "assets/images/pilihan.jpg", "pos": "50% 50%", "tag": "Bukan tentang larangan"},
 {"id": "t-bijak", "kind": "title", "in": c(28.2), "out": c(30.66), "kicker": "Tentang pilihan", "title": "Lebih Bijak", "sub": "pemakanan sihat", "y": 330},
 {"id": "t-produk", "kind": "title", "in": c(30.94), "out": c(34.32), "kicker": "Uhud Food", "title": "Ajwa Mix 1 kg", "sub": "asli dan berpatutan", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(34.56), "buttonAt": c(34.9), "pulseAt": c(36.12), "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Snek petang yang lebih bijak!", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 2.2, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.2})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(10.6), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(31.0), "dur": 1.8, "vol": 0.25},
      {"file": "pop.mp3", "at": c(34.9), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(36.12), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
