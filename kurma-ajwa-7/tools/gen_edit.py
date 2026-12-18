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
 "clips": [{"src": "a6", "in": 6.0, "out": 7.0}, {"src": "a7", "in": 13.5, "out": 14.5}, {"src": "a5", "in": 12.0, "out": 13.0}],
 "lines": [{"text": "SETIAP PAGI,", "style": "slam", "y": 620, "in": 0.05, "out": 1.1},
           {"text": "ibu bapa tertanya", "style": "kicker", "y": 560, "in": 1.12, "out": 2.86},
           {"text": "SOALAN SAMA…", "style": "slam", "y": 660, "in": 1.9, "out": 2.86}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (3.34, "a5", 3.0),    # apa nak letak dalam bekal anak
 (6.0, "a3", 6.0),     # kadangkala kita terburu-buru
 (8.2, "a4", 0.0),     # snek bergula dan berproses
 (11.38, "a6", 6.0),   # esok
 (12.16, "a5", 15.0),  # cuba letak 2 biji kurma Ajwa
 (15.44, "a7", 15.0),  # ringkas, anak suka manisnya
 (19.8, "a7", 19.5),   # tenaga semula jadi serta serat
 (23.28, "a6", 21.0),  # anak yang aktif sepanjang hari
 (25.64, "a8", 3.0),   # bersama botol air kosong
 (28.16, "a5", 21.0),  # tabiat makan yang baik
 (29.6, "a9", 42.0),   # sejak mereka kecil
 (31.9, "a1", 13.0),   # Kurma Ajwa Mix 1 kg
 (33.6, "a10", 0.5),   # label Uhud Food
 (35.54, "a2", 1.0),   # tekan beg kuning
 (37.0, "a9", 60.0),   # letak dalam troli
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
 {"id": "t-bekal", "kind": "title", "in": c(3.34), "out": c(5.56), "kicker": "Apa nak letak dalam", "title": "Bekal Anak?", "sub": "soalan setiap pagi", "y": 330},
 {"id": "t-buru", "kind": "title", "in": c(6.0), "out": c(7.96), "kicker": "Kadangkala kita", "title": "Terburu-buru", "sub": "pagi yang sibuk", "y": 330},
 {"id": "p-elak", "kind": "photo", "in": c(8.6), "out": c(11.08), "image": "assets/images/elak.jpg", "pos": "50% 72%", "tag": "Snek bergula & berproses"},
 {"id": "t-esok", "kind": "title", "in": c(11.38), "out": c(15.12), "kicker": "Esok, cuba letak", "title": "2 Biji Kurma", "sub": "Ajwa tanpa biji", "y": 330},
 {"id": "f-ringkas", "kind": "feature", "in": c(15.44), "out": c(19.36), "image": "assets/images/uhud3.jpg", "pos": "50% 50%", "stat": "Ringkas", "label": "tak berselerak · anak suka", "statSize": 96},
 {"id": "f-tenaga", "kind": "feature", "in": c(19.8), "out": c(21.85), "image": "assets/images/uhud1.jpg", "pos": "50% 50%", "stat": "Tenaga", "label": "semula jadi"},
 {"id": "f-serat", "kind": "feature", "in": c(21.9), "out": c(23.0), "image": "assets/images/isi.jpg", "pos": "50% 50%", "stat": "Serat", "label": "baik untuk perut"},
 {"id": "t-aktif", "kind": "title", "in": c(23.28), "out": c(25.46), "kicker": "Untuk anak yang", "title": "Aktif", "sub": "sepanjang hari", "y": 330},
 {"id": "p-air", "kind": "photo", "in": c(25.64), "out": c(27.82), "image": "assets/images/air.jpg", "pos": "50% 50%", "tag": "Bersama botol air kosong"},
 {"id": "t-kecil", "kind": "title", "in": c(28.16), "out": c(31.48), "kicker": "Tabiat makan yang baik", "title": "Sejak Kecil", "sub": "kita yang bentuk", "y": 330},
 {"id": "t-produk", "kind": "title", "in": c(31.9), "out": c(35.38), "kicker": "Uhud Food", "title": "Ajwa Mix 1 kg", "sub": "asli dan berpatutan", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(35.54), "buttonAt": c(35.9), "pulseAt": c(37.0), "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Bekal sihat untuk anak!", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 1.9, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.2})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(12.2), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(31.95), "dur": 1.8, "vol": 0.25},
      {"file": "pop.mp3", "at": c(35.9), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(37.0), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
