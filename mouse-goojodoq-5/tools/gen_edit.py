#!/usr/bin/env python3
"""Fill edit.json (everything but the edl, which toolkit/make_edl.py writes from keep.txt).
Mouse Goojodoq Video 5 (voice-over from Drive folder 'Video 5'). Overlay lengths are worked out from film time so the b-roll covers the black voice-over track end to end.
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
 "clips": [{"src": "a5", "in": 20.0, "out": 21.0}, {"src": "a5", "in": 12.0, "out": 13.0},
           {"src": "a5", "in": 24.5, "out": 25.5}, {"src": "a9", "in": 9.0, "out": 10.08}],
 "lines": [{"text": "MOUSE SEMURAH INI", "style": "kicker", "y": 560, "in": 0.05, "out": 2.8},
           {"text": "boleh connect telefon?", "style": "question", "y": 640, "in": 0.6, "out": 2.8},
           {"text": "saya memang", "style": "kicker", "y": 560, "in": 2.9, "out": 4.05},
           {"text": "TAK SANGKA!", "style": "slam", "y": 660, "in": 3.25, "out": 4.05}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (7.28, "a2", 0.0),     # ingat mouse murah biasa-biasa (unboxing)
 (10.14, "a9", 8.0),    # bila cuba, teruja (lights up)
 (14.00, "a5", 8.0),    # melalui Bluetooth (phone Bluetooth menu + mouse; a1 has a black frame here)
 (15.34, "a11", 0.5),   # laptop, komputer
 (18.98, "a6", 0.0),    # tablet, telefon, Smart TV (phone + mouse)
 (22.50, "a5", 30.0),   # satu mouse banyak kegunaan
 (24.36, "a16", 20.0),  # bila dipegang, ringan
 (26.90, "a11", 25.6),  # 92 gram, ergonomik
 (29.56, "a16", 32.0),  # selesa di tangan
 (31.00, "a16", 42.0),  # nipis dan padat
 (32.20, "a14", 0.0),   # masuk beg
 (33.80, "a13", 2.0),   # LED tukar warna
 (37.80, "a11", 7.6),   # klik tak berbunyi
 (39.42, "a16", 4.0),   # dicas semula
 (41.00, "a2", 12.0),   # kabel dalam kotak
 (43.28, "a17", 0.0),   # pilih warna
 (44.56, "a17", 4.2),   # banyak pilihan
 (47.04, "a8", 0.0),    # harga murah, ciri menarik
 (52.02, "a18", 4.3),   # CTA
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
 {"id": "t-biasa", "kind": "title", "in": c(7.3), "out": c(9.85), "kicker": "Mula-mula ingat", "title": "Biasa-biasa?", "sub": "mouse murah…", "y": 330},
 {"id": "t-teruja", "kind": "title", "in": c(10.16), "out": c(12.35), "kicker": "Bila dah cuba", "title": "Teruja!", "sub": "GOOJODOQ · 2 mod", "y": 330},
 {"id": "f-duamod", "kind": "feature", "in": c(14.02), "out": c(15.1), "image": "assets/images/p-duamod.jpg", "pos": "50% 50%", "stat": "Bluetooth", "label": "+ receiver 2.4G", "statSize": 96},
 {"id": "f-peranti", "kind": "feature", "in": c(15.36), "out": c(18.8), "image": "assets/images/p-peranti.jpg", "pos": "50% 55%", "stat": "Banyak Peranti", "label": "laptop · PC · tablet · telefon · TV", "statSize": 84},
 {"id": "t-guna", "kind": "title", "in": c(22.52), "out": c(24.25), "kicker": "Satu mouse", "title": "Banyak Guna", "sub": "di mana-mana", "y": 330},
 {"id": "f-ringan", "kind": "feature", "in": c(26.92), "out": c(29.3), "image": "assets/images/p-ringan.jpg", "pos": "50% 50%", "stat": "92 g", "label": "ringan & ergonomik"},
 {"id": "f-beg", "kind": "feature", "in": c(31.02), "out": c(33.4), "image": "assets/images/p-beg.jpg", "pos": "50% 50%", "stat": "Nipis", "label": "senang masuk beg"},
 {"id": "t-led", "kind": "title", "in": c(33.82), "out": c(37.45), "kicker": "Paling menarik", "title": "LED Tukar Warna", "sub": "sentiasa berwarna-warni", "y": 330},
 {"id": "f-senyap", "kind": "feature", "in": c(37.82), "out": c(39.3), "image": "assets/images/p-senyap.jpg", "pos": "50% 50%", "stat": "Senyap", "label": "klik tak berbunyi"},
 {"id": "f-warna", "kind": "feature", "in": c(43.3), "out": c(46.7), "image": "assets/images/p-warna.jpg", "pos": "50% 50%", "stat": "Pilih Warna", "label": "ikut citarasa anda", "statSize": 88},
 {"id": "t-harga", "kind": "title", "in": c(47.06), "out": c(48.75), "kicker": "Harga murah", "title": "Ciri Menarik", "sub": "berbaloi!", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(52.02), "buttonAt": c(52.3), "pulseAt": c(56.45), "kicker": "Murah · menarik", "title": "GOOJODOQ", "by": "Wireless Bluetooth Mouse", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 3.25, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
cardat = {cd["in"][1]: cd["kind"] for cd in E["cards"]}
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(10.3), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(34.0), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(52.3), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(56.45), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
