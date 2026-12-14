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
 "clips": [{"src": "a8", "in": 0.2, "out": 1.3}, {"src": "a7", "in": 18.0, "out": 19.1}, {"src": "a3", "in": 16.0, "out": 17.12}],
 "lines": [{"text": "PAGI INI,", "style": "slam", "y": 620, "in": 0.05, "out": 1.45},
           {"text": "sebelum anda", "style": "kicker", "y": 560, "in": 1.5, "out": 3.3},
           {"text": "BERGEGAS…", "style": "slam", "y": 660, "in": 1.9, "out": 3.3}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (3.77, "a8", 3.0),    # berhenti sebentar
 (5.17, "a6", 0.0),    # apa pilihan sarapan
 (7.25, "a5", 22.0),   # meja ringkas
 (10.03, "a8", 5.5),   # air suam
 (11.53, "a4", 1.0),   # buah-buahan
 (13.01, "a6", 6.0),   # beberapa biji kurma Ajwa
 (15.41, "a5", 2.5),   # mudah disediakan
 (16.83, "a6", 16.5),  # penuh makna
 (18.69, "a8", 0.0),   # bukan sekadar juadah Ramadan
 (21.41, "a6", 21.0),  # disebut dalam Al-Quran
 (23.45, "a7", 0.5),   # Maryam
 (26.23, "a3", 13.0),  # dikurniakan kurma
 (28.75, "a9", 4.0),   # Rasulullah bersabda
 (31.0, "a6", 24.0),
 (33.33, "a4", 1.5),   # rumah tanpa kurma
 (37.27, "a7", 16.0),  # sains: gula semula jadi
 (42.31, "a7", 21.0),  # serat
 (44.41, "a6", 24.5),  # kalium & magnesium
 (47.83, "a5", 9.0),   # jom ubah sarapan
 (50.67, "a8", 2.0),   # kurangkan gula & proses
 (53.39, "a5", 18.0),  # pilih semula jadi
 (55.29, "a6", 11.5),  # makan sederhana
 (57.01, "a5", 23.5),  # pemakanan seimbang
 (61.05, "a1", 0.0),   # Kurma Ajwa Mix 1 kg - kotak sampai
 (62.6, "a10", 0.5),   # label Uhud Food
 (64.61, "a7", 17.0),  # manis asli, isi lembut
 (67.21, "a9", 6.0),   # seisi keluarga
 (69.99, "a1", 13.0),  # mulakan hari ini
 (71.27, "a6", 2.0),   # sarapan sihat
 (74.77, "a3", 1.0),   # apa tunggu lagi
 (76.09, "a2", 2.0),   # CTA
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
 {"id": "p-henti", "kind": "photo", "in": c(3.77), "out": c(4.9), "image": "assets/images/lari.jpg", "pos": "50% 40%", "tag": "Berhenti sebentar…"},
 {"id": "p-sarapan", "kind": "photo", "in": c(5.17), "out": c(7.05), "image": "assets/images/hidangan.jpg", "pos": "50% 50%", "tag": "Sarapan anda?"},
 {"id": "p-meja", "kind": "photo", "in": c(7.25), "out": c(9.85), "image": "assets/images/sarapan.jpg", "pos": "50% 50%", "tag": "Meja yang ringkas"},
 {"id": "p-air", "kind": "photo", "in": c(10.03), "out": c(11.45), "image": "assets/images/airsuam.jpg", "pos": "50% 60%", "tag": "Air suam"},
 {"id": "p-buah", "kind": "photo", "in": c(11.53), "out": c(12.8), "image": "assets/images/buah.jpg", "pos": "50% 50%", "tag": "Buah-buahan"},
 {"id": "t-makna", "kind": "title", "in": c(16.83), "out": c(18.45), "kicker": "Mudah disediakan", "title": "Penuh Makna", "sub": "kurma Ajwa", "y": 330},
 {"id": "t-quran", "kind": "title", "in": c(21.41), "out": c(23.3), "kicker": "Disebut di dalam", "title": "Al-Quran", "sub": "bukan sekadar juadah Ramadan", "y": 330},
 {"id": "t-maryam", "kind": "title", "in": c(23.45), "out": c(28.6), "kicker": "Kisah Maryam", "title": "Rezeki Kurma", "sub": "Surah Maryam · ayat 23–26", "y": 330},
 {"id": "t-rumah", "kind": "title", "in": c(33.33), "out": c(37.1), "kicker": "Sabda Rasulullah S.A.W.", "title": "Tiada Kurma?", "sub": "penghuninya akan lapar · HR Muslim", "y": 330},
 {"id": "f-gula", "kind": "feature", "in": c(39.2), "out": c(42.2), "image": "assets/images/uhud3.jpg", "pos": "50% 50%", "stat": "Gula Asli", "label": "sumber tenaga semula jadi", "statSize": 96},
 {"id": "f-serat", "kind": "feature", "in": c(42.31), "out": c(44.35), "image": "assets/images/isi.jpg", "pos": "50% 50%", "stat": "Serat", "label": "bantu penghadaman"},
 {"id": "f-mineral", "kind": "feature", "in": c(44.41), "out": c(47.7), "image": "assets/images/uhud1.jpg", "pos": "50% 50%", "stat": "Mineral", "label": "kalium & magnesium", "statSize": 104},
 {"id": "t-ubah", "kind": "title", "in": c(48.51), "out": c(50.6), "kicker": "Jom", "title": "Ubah Sarapan", "sub": "lebih semula jadi", "y": 330},
 {"id": "p-elak", "kind": "photo", "in": c(50.67), "out": c(53.3), "image": "assets/images/elak.jpg", "pos": "50% 45%", "tag": "Kurangkan gula & proses"},
 {"id": "p-asli", "kind": "photo", "in": c(53.39), "out": c(55.2), "image": "assets/images/roti.jpg", "pos": "50% 50%", "tag": "Pilih semula jadi"},
 {"id": "p-seimbang", "kind": "photo", "in": c(57.01), "out": c(60.9), "image": "assets/images/salad.jpg", "pos": "50% 50%", "tag": "Pemakanan seimbang"},
 {"id": "t-produk", "kind": "title", "in": c(61.05), "out": c(64.5), "kicker": "Uhud Food", "title": "Ajwa Mix 1 kg", "sub": "asli dan berpatutan", "y": 330},
 {"id": "f-keluarga", "kind": "feature", "in": c(67.21), "out": c(69.9), "image": "assets/images/uhud2.jpg", "pos": "50% 50%", "stat": "1 kg", "label": "untuk seisi keluarga"},
 {"id": "t-sihat", "kind": "title", "in": c(71.27), "out": c(74.7), "kicker": "Mulakan hari ini", "title": "Sarapan Sihat", "sub": "bersama kurma Ajwa", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(76.09), "buttonAt": c(76.4), "pulseAt": c(77.6), "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 1.9, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.2})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(21.45), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(61.1), "dur": 1.8, "vol": 0.25},
      {"file": "pop.mp3", "at": c(76.4), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(77.6), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
