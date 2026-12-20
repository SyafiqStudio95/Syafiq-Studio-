#!/usr/bin/env python3
"""Write edit.json for Kurma Ajwa (Ramadan anak yatim, Video 9 voice-over): theme, grade, hook, b-roll overlays
chained over the whole voice-over, cards and SFX. Then: python3 ../toolkit/make_edl.py . (edl from keep.txt)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
old = json.load(open(P, encoding="utf8")) if os.path.exists(P) else {}
src = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 11)}, **{f"k{i}": f"assets/video/k{i}.mp4" for i in range(1, 6)}}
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
         "exposure": {"c1": 0, "a1": 0.08, "a2": 0.15, "a3": 0.05, "a4": 0, "a5": 0, "a6": 0, "a7": 0, "a8": 0.08, "a9": 0, "a10": 0, "k1": 0, "k2": 0, "k3": 0, "k4": 0, "k5": 0},
         "bakedLut": "grading/teal-amber.cube"}
hook = {"overVoice": True,
        "clips": [{"src": "k2", "in": 0.0, "out": 0.7}, {"src": "k3", "in": 0.0, "out": 0.7}, {"src": "k5", "in": 0.0, "out": 0.7}],
        "lines": [{"text": "Di luar sana, ada", "style": "kicker", "y": 600, "in": 0.05, "out": 2.1},
                  {"text": "anak-anak…", "style": "slam", "size": 124, "y": 680, "in": 0.85, "out": 2.1}]}
# b-roll shot list: [voice-over time it starts on, clip, clip in]; each runs until the next one
SHOTS = [(2.1, "k4", 0.0), (3.7, "k1", 0.0), (5.36, "a3", 13.0), (7.6, "a6", 0.5), (10.3, "k5", 1.0), (13.5, "a6", 6.0),
         (16.7, "a1", 12.0), (18.5, "a2", 0.0), (20.72, "a9", 3.0), (22.0, "a9", 42.0), (23.78, "a6", 20.5), (25.34, "a7", 16.3), (26.6, "k1", 2.0),
         (28.18, "a5", 19.0), (29.5, "a9", 48.0), (31.38, "a4", 0.0), (32.6, "a6", 24.0), (34.46, "a9", 57.0), (35.98, "k3", 1.0),
         (37.98, "a3", 3.0), (40.2, "a1", 15.0), (41.74, "a9", 69.0), (43.14, "a2", 3.0)]
C = lambda t: ["c1", t]
cards = [
 {"id": "t-yatim", "kind": "title", "in": C(2.3), "out": C(5.0), "kicker": "Ada yang berbuka", "title": "Tanpa ibu ayah", "sub": "di sisi mereka", "y": 380},
 {"id": "t-sabda", "kind": "title", "in": C(5.4), "out": C(10.4), "kicker": "Sabda", "title": "Rasulullah", "sub": "sallallahu alaihi wasallam", "y": 380},
 {"id": "t-syurga", "kind": "title", "in": C(10.6), "out": C(13.5), "kicker": "Penjaga anak yatim", "title": "Dekat di syurga", "sub": "", "y": 380},
 {"id": "f-jari", "kind": "feature", "in": C(13.6), "out": C(16.25), "image": "assets/images/jari.jpg", "pos": "50% 45%", "stat": "2 jari", "label": "sedekat ini dengan baginda"},
 {"id": "t-ramadan", "kind": "title", "in": C(16.74), "out": C(20.3), "kicker": "Ramadan ini", "title": "Jangan kenyang", "sub": "berbuka sendirian", "y": 380},
 {"id": "f-bekas", "kind": "feature", "in": C(20.76), "out": C(23.3), "image": "assets/images/bekas.jpg", "pos": "50% 60%", "stat": "Sebekas", "label": "kurma Ajwa untuk mereka"},
 {"id": "f-manis", "kind": "feature", "in": C(23.82), "out": C(25.1), "image": "assets/images/uhud3.jpg", "pos": "50% 55%", "stat": "Manis asli", "statSize": 100, "label": "semula jadi"},
 {"id": "f-lembut", "kind": "feature", "in": C(25.38), "out": C(26.55), "image": "assets/images/lembut.jpg", "pos": "50% 50%", "stat": "Lembut", "label": "mudah dimakan"},
 {"id": "t-baik", "kind": "title", "in": C(28.22), "out": C(31.0), "kicker": "Berilah yang baik", "title": "Sederhana", "sub": "dalam kadar yang cukup", "y": 380},
 {"id": "p-air", "kind": "photo", "image": "assets/images/air.jpg", "pos": "50% 50%", "in": C(31.42), "out": C(32.6), "tag": "Air kosong"},
 {"id": "p-hidangan", "kind": "photo", "image": "assets/images/hidangan.jpg", "pos": "50% 50%", "in": C(32.64), "out": C(33.95), "tag": "Hidangan seimbang"},
 {"id": "t-hati", "kind": "title", "in": C(34.5), "out": C(37.5), "kicker": "Kecil di mata kita", "title": "Besar di hati", "sub": "mereka", "y": 380},
 {"id": "t-produk", "kind": "title", "in": C(38.02), "out": C(41.25), "kicker": "Uhud Food", "title": "Ajwa Mix 1 kg", "sub": "Asli dan Berpatutan!", "y": 330},
 {"id": "cta", "kind": "cta", "in": C(41.74), "buttonAt": C(41.84), "pulseAt": C(43.2), "kicker": "Kongsi rezeki", "title": "Ajwa Mix 1 kg", "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"},
]
W = lambda t, v=0.25: {"file": "whoosh.mp3", "at": C(t), "lead": 0.13, "dur": 0.57, "vol": v}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.22},
       {"file": "impact-bass-1.mp3", "at": 0.85, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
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
    if c["id"] == "cta": sfx.append({"file": "pop.mp3", "at": C(41.84), "lead": 0.1, "dur": 0.72, "vol": 0.3})
E2 = {"sources": src, "theme": {"fonts": fonts, "tokens": tokens}, "grade": grade, "hook": hook,
      "tail": {"src": "a10", "in": 0.0, "dur": 2.4}, "shots": SHOTS, "overlays": [], "cards": cards, "sfx": sfx, "edl": old.get("edl", [])}
json.dump(E2, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("edit.json written; run make_edl then tools/chain_overlays.py")
