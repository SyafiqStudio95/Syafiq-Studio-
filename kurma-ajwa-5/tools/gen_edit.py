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
 "clips": [{"src": "a7", "in": 13.5, "out": 14.66}, {"src": "a8", "in": 0.2, "out": 1.36}, {"src": "a6", "in": 6.0, "out": 7.17}],
 "lines": [{"text": "JUJUR SAHAJA.", "style": "slam", "y": 620, "in": 0.05, "out": 1.2},
           {"text": "bila kali terakhir anda makan", "style": "kicker", "y": 560, "in": 1.25, "out": 3.4},
           {"text": "KURMA?", "style": "slam", "y": 660, "in": 2.3, "out": 3.4}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (3.93, "a8", 3.0),    # bulan puasa yang lalu?
 (5.45, "a9", 0.0),    # ramai cari kurma bila Ramadan
 (8.53, "a6", 0.0),    # sepanjang tahun
 (12.15, "a6", 6.0),   # makan begitu sahaja
 (13.73, "a5", 9.0),   # tabur atas oat
 (15.32, "a3", 13.0),  # kisar susu & pisang
 (17.79, "a7", 15.0),  # manis tanpa tambah gula
 (19.97, "a7", 19.5),  # serat
 (21.91, "a8", 5.5),   # mineral & tenaga
 (24.59, "a6", 21.0),  # nikmati secara sederhana
 (26.65, "a1", 0.0),   # jangan tunggu Ramadan
 (29.39, "a5", 22.0),  # hari ini pun hari yang baik
 (31.65, "a1", 13.0),  # Kurma Ajwa Mix 1 kg
 (33.2, "a10", 0.5),   # label Uhud Food
 (35.31, "a2", 1.0),   # tekan beg kuning
 (38.79, "a9", 24.0),  # beli awal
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
 {"id": "t-puasa", "kind": "title", "in": c(3.93), "out": c(5.1), "kicker": "Kali terakhir?", "title": "Bulan Puasa", "sub": "Ramadan lepas?", "y": 330},
 {"id": "t-tahun", "kind": "title", "in": c(9.6), "out": c(11.85), "kicker": "Boleh dinikmati", "title": "Sepanjang Tahun", "sub": "bukan hanya bulan Ramadan", "y": 330},
 {"id": "p-oat", "kind": "photo", "in": c(13.73), "out": c(15.25), "image": "assets/images/oatbowl.jpg", "pos": "50% 50%", "tag": "Tabur atas oat"},
 {"id": "p-susu", "kind": "photo", "in": c(15.32), "out": c(16.5), "image": "assets/images/susu.jpg", "pos": "50% 55%", "tag": "Kisar bersama susu"},
 {"id": "p-pisang", "kind": "photo", "in": c(16.55), "out": c(17.55), "image": "assets/images/pisang.jpg", "pos": "50% 50%", "tag": "…dan pisang"},
 {"id": "f-manis", "kind": "feature", "in": c(17.79), "out": c(19.8), "image": "assets/images/isi.jpg", "pos": "50% 50%", "stat": "Manis Asli", "label": "tanpa tambah gula", "statSize": 96},
 {"id": "f-serat", "kind": "feature", "in": c(19.97), "out": c(21.75), "image": "assets/images/uhud3.jpg", "pos": "50% 50%", "stat": "Serat", "label": "bantu penghadaman"},
 {"id": "f-mineral", "kind": "feature", "in": c(21.91), "out": c(22.95), "image": "assets/images/uhud1.jpg", "pos": "50% 50%", "stat": "Mineral", "label": "kalium & magnesium", "statSize": 104},
 {"id": "f-tenaga", "kind": "feature", "in": c(23.0), "out": c(24.3), "image": "assets/images/oatpisang.jpg", "pos": "50% 50%", "stat": "Tenaga", "label": "semula jadi"},
 {"id": "t-ramadan", "kind": "title", "in": c(26.65), "out": c(29.2), "kicker": "Jangan tunggu", "title": "Ramadan", "sub": "untuk menjaga pemakanan", "y": 330},
 {"id": "t-hari", "kind": "title", "in": c(29.39), "out": c(31.2), "kicker": "Mulakan", "title": "Hari Ini", "sub": "hari ini pun hari yang baik", "y": 330},
 {"id": "t-produk", "kind": "title", "in": c(31.65), "out": c(35.2), "kicker": "Uhud Food", "title": "Ajwa Mix 1 kg", "sub": "asli dan berpatutan", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(35.31), "buttonAt": c(35.7), "pulseAt": c(38.79), "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Beli awal, tak kalut Ramadan!", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 2.3, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.2})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(9.65), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(31.7), "dur": 1.8, "vol": 0.25},
      {"file": "pop.mp3", "at": c(35.7), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(38.79), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
