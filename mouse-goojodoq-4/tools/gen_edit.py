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

E["sources"] = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 19)}}
E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#06121a", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#e0a800", "--gold-hi": "#ffe680",
            "--btn-ink": "#1d1400", "--ember": "#ff5a5f", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px",
            "--title-size": "112px", "--slam-size": "120px", "--hook-scrim": ".45", "--panel": "440px",
            "--btn-hi": "#ffe45c", "--btn-deep": "#ffb400", "--yellow": "#ffd23f"}}
E["grade"] = {
 "note": "Silver mouse on a cyan desk: teal-amber LUT calms the cyan and keeps the RGB glow; darker laptop/LED clips lifted.",
 "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.08, "whites": 0.02, "blacks": -0.03,
          "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": {**{f"a{i}": 0.0 for i in range(1, 19)}, "c1": 0.0, "a2": 0.12, "a14": 0.12, "a12": 0.08, "a10": 0.05, "a15": 0.1},
 "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
 "clips": [{"src": "a9", "in": 0.4, "out": 1.5}, {"src": "a13", "in": 3.0, "out": 4.1}, {"src": "a2", "in": 0.3, "out": 1.4},
           {"src": "a16", "in": 30.0, "out": 31.1}, {"src": "a8", "in": 2.0, "out": 3.05}],
 "lines": [{"text": "MOUSE BAGUS", "style": "kicker", "y": 560, "in": 0.05, "out": 2.68},
           {"text": "tak semestinya mahal", "style": "question", "y": 640, "in": 0.1, "out": 2.68},
           {"text": "ia hanya perlu", "style": "kicker", "y": 560, "in": 2.75, "out": 5.45},
           {"text": "SELESAI MASALAH", "style": "slam", "y": 660, "in": 3.4, "out": 5.45}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (7.9, "a17", 4.2),    # ini 5 kelebihan (box + mouse)
 (9.8, "a9", 6.0),     # pertama
 (10.8, "a5", 0.3),    # dua cara sambungan (phone + mouse)
 (14.18, "a1", 13.0),  # Bluetooth 5.0 (pairing screen)
 (16.16, "a4", 0.0),   # receiver 2.4G
 (17.8, "a4", 6.2),    # disimpan di bawah mouse
 (19.74, "a11", 0.5),  # banyak peranti
 (22.16, "a11", 9.0),  # laptop
 (23.1, "a12", 0.0),   # komputer
 (24.22, "a5", 31.0),  # tablet, telefon
 (25.84, "a6", 1.0),   # smart TV / Bluetooth
 (27.08, "a11", 7.6),  # ketiga: klik senyap
 (30.16, "a16", 39.0), # keempat: ringan 92 g
 (32.0, "a14", 0.0),   # nipis (masuk beg)
 (34.22, "a15", 0.0),  # mudah dibawa
 (35.96, "a13", 2.0),  # kelima: LED
 (38.0, "a8", 0.0),
 (40.94, "a9", 12.0),  # bonus
 (41.78, "a16", 21.0), # 3 tahap DPI
 (43.72, "a16", 4.0),  # dicas semula
 (45.08, "a13", 9.0),  # banyak pilihan warna
 (46.86, "a2", 12.0),  # kabel dalam kotak
 (49.42, "a18", 4.3),  # CTA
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
E["tail"] = {"src": "a13", "in": 9.0, "dur": 2.2}

c = lambda t: ["c1", t]
E["cards"] = [
 {"id": "title-main", "kind": "title", "in": c(7.95), "out": c(9.5), "kicker": "Ini dia", "title": "5 Kelebihan", "sub": "Wireless Bluetooth Mouse", "y": 330},
 {"id": "f-duamod", "kind": "feature", "in": c(10.85), "out": c(16.0), "image": "assets/images/p-duamod.jpg", "pos": "50% 50%", "stat": "2 Mod", "label": "#1 · Bluetooth 5.0 + Receiver 2.4G"},
 {"id": "f-simpan", "kind": "feature", "in": c(16.3), "out": c(19.5), "image": "assets/images/p-simpan.jpg", "pos": "50% 50%", "stat": "Tersimpan", "label": "receiver di bawah mouse", "statSize": 92},
 {"id": "f-peranti", "kind": "feature", "in": c(19.8), "out": c(27.0), "image": "assets/images/p-peranti.jpg", "pos": "50% 55%", "stat": "5 Peranti", "label": "#2 · laptop · PC · tablet · telefon · TV", "statSize": 96},
 {"id": "f-senyap", "kind": "feature", "in": c(27.15), "out": c(29.9), "image": "assets/images/p-senyap.jpg", "pos": "50% 50%", "stat": "Senyap", "label": "#3 · klik tak berbunyi"},
 {"id": "f-ringan", "kind": "feature", "in": c(30.2), "out": c(35.6), "image": "assets/images/p-nipis.jpg", "pos": "50% 50%", "stat": "92 g", "label": "#4 · nipis, ergonomik, mudah dibawa"},
 {"id": "t-led", "kind": "title", "in": c(36.0), "out": c(40.4), "kicker": "#5 Lampu LED", "title": "Tukar Warna", "sub": "di sekeliling mouse", "y": 330},
 {"id": "t-bonus", "kind": "title", "in": c(40.94), "out": c(44.9), "kicker": "Bonus", "title": "3 Tahap DPI", "sub": "boleh dicas semula", "y": 330},
 {"id": "t-warna", "kind": "title", "in": c(45.08), "out": c(49.2), "kicker": "Bonus", "title": "Banyak Warna", "sub": "+ kabel cas dalam kotak", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(49.42), "buttonAt": c(50.1), "pulseAt": c(50.8), "kicker": "Sebelum stok habis", "title": "GOOJODOQ", "by": "Wireless Bluetooth Mouse", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 3.4, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(8.0), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(36.1), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(41.0), "lead": 0.1, "dur": 0.72, "vol": 0.3},
      {"file": "pop.mp3", "at": c(50.1), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(50.8), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
