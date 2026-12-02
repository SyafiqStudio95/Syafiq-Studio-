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
 "exposure": {**{f"a{i}": 0.0 for i in range(1, 19)}, "c1": 0.0, "a2": 0.12, "a14": 0.12, "a12": 0.08, "a10": 0.05},
 "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
 "clips": [{"src": "a11", "in": 0.4, "out": 1.55}, {"src": "a16", "in": 27.2, "out": 28.35}, {"src": "a11", "in": 21.6, "out": 22.79}],
 "lines": [{"text": "PERNAH TAK RASA", "style": "kicker", "y": 560, "in": 0.05, "out": 3.45},
           {"text": "TERGANGGU?", "style": "slam", "y": 660, "in": 0.9, "out": 3.45},
           {"text": "dengan klik mouse orang lain?", "style": "question", "y": 800, "in": 1.8, "out": 3.45}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (6.12, "a11", 3.0),   # bunyi kecil berulang (klik)
 (9.90, "a10", 6.0),   # perpustakaan / pejabat
 (11.96, "a11", 9.0),  # bunyi klik jadi masalah
 (14.42, "a9", 0.0),   # mouse ni lain
 (15.3, "a11", 18.0),  # klik tak berbunyi
 (17.46, "a11", 13.0), # kerja tetap lancar
 (18.86, "a11", 24.0), # orang sekeliling selesa
 (20.54, "a16", 45.0), # 92 gram
 (22.72, "a16", 48.0), # ringan di tangan
 (23.92, "a16", 27.0), # ergonomik
 (26.53, "a16", 30.0), # selesa digenggam
 (29.02, "a9", 6.0),   # 2 cara sambungan
 (30.66, "a5", 6.0),   # Bluetooth (phone)
 (32.58, "a4", 0.0),   # receiver tersimpan di bawah
 (34.70, "a10", 13.2), # receiver 2.4G dicucuk
 (37.55, "a11", 0.5),  # laptop, komputer
 (39.72, "a5", 31.0),  # tablet, telefon, Smart TV
 (44.18, "a13", 2.0),  # LED bertukar warna
 (48.24, "a16", 4.0),  # boleh dicas
 (49.72, "a2", 12.0),  # kabel dalam kotak
 (52.74, "a17", 4.2),  # mahu kerja lebih tenang
 (54.26, "a18", 4.3),  # CTA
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
 {"id": "p-stress", "kind": "photo", "in": c(6.15), "out": c(9.4), "image": "assets/images/stress.jpg", "pos": "50% 35%", "tag": "Hilang fokus…"},
 {"id": "p-pustaka", "kind": "photo", "in": c(9.92), "out": c(11.8), "image": "assets/images/pustaka.jpg", "pos": "50% 50%", "tag": "Perpustakaan · pejabat"},
 {"id": "t-masalah", "kind": "title", "in": c(11.98), "out": c(13.95), "kicker": "Bunyi klik pun", "title": "Jadi Masalah", "sub": "tak boleh fokus", "y": 330},
 {"id": "f-senyap", "kind": "feature", "in": c(15.3), "out": c(17.1), "image": "assets/images/p-senyap.jpg", "pos": "50% 50%", "stat": "Senyap", "label": "klik tak berbunyi"},
 {"id": "p-selesa", "kind": "photo", "in": c(18.88), "out": c(20.4), "image": "assets/images/selesa.jpg", "pos": "50% 45%", "tag": "Semua pun selesa"},
 {"id": "f-ringan", "kind": "feature", "in": c(20.56), "out": c(23.7), "image": "assets/images/p-nipis.jpg", "pos": "50% 50%", "stat": "92 g", "label": "ringan di tangan"},
 {"id": "t-ergo", "kind": "title", "in": c(23.94), "out": c(28.85), "kicker": "Reka bentuk", "title": "Ergonomik", "sub": "selesa digenggam lama", "y": 330},
 {"id": "title-main", "kind": "title", "in": c(29.04), "out": c(30.55), "kicker": "2 cara sambungan", "title": "2 Mod", "sub": "Bluetooth · 2.4G", "y": 330},
 {"id": "f-duamod", "kind": "feature", "in": c(30.68), "out": c(32.4), "image": "assets/images/p-duamod.jpg", "pos": "50% 50%", "stat": "Bluetooth", "label": "atau receiver", "statSize": 96},
 {"id": "f-simpan", "kind": "feature", "in": c(32.6), "out": c(34.5), "image": "assets/images/p-simpan.jpg", "pos": "50% 50%", "stat": "Tersimpan", "label": "receiver di bawah mouse", "statSize": 92},
 {"id": "f-receiver", "kind": "feature", "in": c(34.72), "out": c(37.1), "image": "assets/images/receiver.jpg", "pos": "50% 50%", "stat": "2.4G", "label": "receiver USB wireless"},
 {"id": "f-peranti", "kind": "feature", "in": c(39.74), "out": c(43.2), "image": "assets/images/p-peranti.jpg", "pos": "50% 55%", "stat": "5 Peranti", "label": "laptop · tablet · telefon · TV", "statSize": 96},
 {"id": "t-led", "kind": "title", "in": c(44.2), "out": c(47.9), "kicker": "Lampu LED", "title": "Tukar Warna", "sub": "sentiasa berwarna-warni", "y": 330},
 {"id": "f-cas", "kind": "feature", "in": c(48.26), "out": c(52.15), "image": "assets/images/p-cas.jpg", "pos": "50% 50%", "stat": "Boleh Dicas", "label": "kabel ada dalam kotak", "statSize": 88},
 {"id": "t-tenang", "kind": "title", "in": c(52.76), "out": c(53.95), "kicker": "Mahu kerja lebih", "title": "Tenang?", "sub": "klik senyap · dua mod", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(54.26), "buttonAt": c(54.85), "pulseAt": c(55.4), "kicker": "Klik senyap · dua mod", "title": "GOOJODOQ", "by": "Wireless Bluetooth Mouse", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 0.9, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(15.4), "dur": 1.8, "vol": 0.22},
      {"file": "sparkle.mp3", "at": c(29.1), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(44.3), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(54.85), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(55.4), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
