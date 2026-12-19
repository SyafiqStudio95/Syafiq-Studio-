#!/usr/bin/env python3
"""Write edit.json for Kurma Ajwa (Ramadan, Video 8 voice-over): theme, grade, hook, b-roll overlays
chained over the whole voice-over, cards and SFX. Then: python3 ../toolkit/make_edl.py . (edl from keep.txt)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
old = json.load(open(P, encoding="utf8")) if os.path.exists(P) else {}
src = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 11)}}
fonts = [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
         ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]]
tokens = {"--ink": "#0b1a12", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
          "--btn-ink": "#1d1400", "--ember": "#e8452f", "--serif": "\"Poppins\", Arial, sans-serif", "--sans": "\"Inter\", Arial, sans-serif",
          "--em-style": "normal", "--cap-right": "300px", "--cta-size": "100px", "--title-size": "104px", "--slam-size": "150px",
          "--hook-scrim": ".40", "--panel": "460px"}
grade = {"note": "Teal-amber LUT quiets the cyan table; darker bag shots lifted.",
         "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.1, "whites": 0.02, "blacks": -0.03,
                  "temperature": 0.04, "vibrance": 0.12, "saturation": 0.03},
                  "wheels": {"highlights": {"hue": 45, "amount": 0.05, "level": 0}},
                  "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
         "exposure": {"c1": 0, "a1": 0.08, "a2": 0.15, "a3": 0.05, "a4": 0, "a5": 0, "a6": 0, "a7": 0, "a8": 0.08, "a9": 0, "a10": 0},
         "bakedLut": "grading/teal-amber.cube"}
hook = {"overVoice": True,
        "clips": [{"src": "a7", "in": 16.0, "out": 16.5667}, {"src": "a8", "in": 1.0, "out": 1.5667}, {"src": "a3", "in": 15.0, "out": 15.5667}],
        "lines": [{"text": "RAMADAN", "style": "kicker", "y": 600, "in": 0.05, "out": 1.7},
                  {"text": "bakal tiba!", "style": "slam", "y": 680, "in": 0.55, "out": 1.7}]}
# b-roll shot list: [voice-over time it starts on, clip, clip in]; each runs until the next one
SHOTS = [(1.86, "a9", 3.5), (4.0, "a9", 42.5), (6.22, "a8", 0.0), (8.6, "a6", 0.5), (11.38, "a5", 10.0), (13.0, "a5", 19.0),
         (15.06, "a6", 6.0), (17.5, "a3", 13.0), (19.4, "a4", 0.0), (21.70, "a6", 20.5), (24.80, "a8", 3.0), (26.58, "a7", 16.3),
         (29.0, "a7", 2.0), (31.72, "a1", 12.0), (33.0, "a2", 0.0), (34.76, "a10", 0.0), (36.30, "a9", 57.0), (38.2, "a9", 63.0),
         (40.24, "a6", 9.0), (42.0, "a8", 5.5), (43.18, "a9", 45.0), (45.0, "a5", 21.5), (47.04, "a3", 3.0), (49.18, "a1", 15.0),
         (50.50, "a9", 69.0), (52.06, "a2", 3.0)]
C = lambda t: ["c1", t]
cards = [
 {"id": "p-juadah", "kind": "photo", "image": "assets/images/juadah.jpg", "pos": "50% 50%", "in": C(1.9), "out": C(5.85), "tag": "Juadah keluarga"},
 {"id": "t-sabda", "kind": "title", "in": C(6.25), "out": C(11.0), "kicker": "Cuba fikirkan", "title": "Sabda Nabi", "sub": "Rasulullah S.A.W.", "y": 380},
 {"id": "p-berbuka", "kind": "photo", "image": "assets/images/hidangan.jpg", "pos": "50% 50%", "in": C(11.42), "out": C(14.75), "tag": "Beri makan orang berbuka"},
 {"id": "t-pahala", "kind": "title", "in": C(15.1), "out": C(21.3), "kicker": "Ganjarannya", "title": "Pahala sama", "sub": "tanpa kurang sedikit pun", "y": 380},
 {"id": "t-sunnah", "kind": "title", "in": C(21.74), "out": C(24.5), "kicker": "Berbuka dengan kurma", "title": "Amalan indah", "sub": "", "y": 380},
 {"id": "f-manis", "kind": "feature", "in": C(24.84), "out": C(26.4), "image": "assets/images/uhud3.jpg", "pos": "50% 55%", "stat": "Manis asli", "statSize": 100, "label": "semula jadi"},
 {"id": "f-lembut", "kind": "feature", "in": C(26.62), "out": C(29.0), "image": "assets/images/lembut.jpg", "pos": "50% 50%", "stat": "Lembut", "label": "untuk perut yang kosong"},
 {"id": "t-lebih", "kind": "title", "in": C(31.76), "out": C(34.5), "kicker": "Tahun ini", "title": "Beli lebih", "sub": "daripada satu pek", "y": 380},
 {"id": "f-keluarga", "kind": "feature", "in": C(34.8), "out": C(36.25), "image": "assets/images/uhud1.jpg", "pos": "50% 55%", "stat": "1 pek", "label": "untuk keluarga"},
 {"id": "f-kongsi", "kind": "feature", "in": C(36.34), "out": C(40.0), "image": "assets/images/uhud2.jpg", "pos": "50% 55%", "stat": "+1 pek", "label": "surau · jiran · yang memerlukan"},
 {"id": "t-ikhlas", "kind": "title", "in": C(40.28), "out": C(43.0), "kicker": "Sedikit pun cukup", "title": "Asal ikhlas", "sub": "", "y": 380},
 {"id": "t-kongsi", "kind": "title", "in": C(43.22), "out": C(46.85), "kicker": "Makan sederhana", "title": "Kongsikan", "sub": "dengan murah hati", "y": 380},
 {"id": "t-produk", "kind": "title", "in": C(47.08), "out": C(50.3), "kicker": "Uhud Food", "title": "Ajwa Mix 1 kg", "sub": "Asli dan Berpatutan!", "y": 330},
 {"id": "cta", "kind": "cta", "in": C(50.5), "buttonAt": C(50.6), "pulseAt": C(52.1), "kicker": "Kongsi rezeki", "title": "Ajwa Mix 1 kg", "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"},
]
W = lambda t, v=0.25: {"file": "whoosh.mp3", "at": C(t), "lead": 0.13, "dur": 0.57, "vol": v}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.22},
       {"file": "impact-bass-1.mp3", "at": 0.55, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
cardstarts = {c["in"][1]: c for c in cards}
for t, _, _ in SHOTS:
    near = [c for c in cards if abs(c["in"][1] - t) < 0.1]
    if not near or near[0]["kind"] == "title":
        sfx.append(W(t))
for c in cards:
    t = c["in"][1]
    if c["kind"] in ("photo", "feature"): sfx.append({"file": "pop.mp3", "at": C(t), "lead": 0.1, "dur": 0.72, "vol": 0.3})
    if c["id"] in ("t-sabda", "t-produk"): sfx.append({"file": "sparkle.mp3", "at": C(t + 0.1), "dur": 1.8, "vol": 0.22})
    if c["id"] == "t-produk": sfx.append({"file": "impact-bass-1.mp3", "at": C(t), "lead": 0.04, "dur": 2.1, "vol": 0.28})
    if c["id"] == "cta": sfx.append({"file": "pop.mp3", "at": C(50.6), "lead": 0.1, "dur": 0.72, "vol": 0.3})
E2 = {"sources": src, "theme": {"fonts": fonts, "tokens": tokens}, "grade": grade, "hook": hook,
      "tail": {"src": "a9", "in": 66.0, "dur": 2.4}, "shots": SHOTS, "overlays": [], "cards": cards, "sfx": sfx, "edl": old.get("edl", [])}
json.dump(E2, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("edit.json written; run make_edl then tools/chain_overlays.py")
