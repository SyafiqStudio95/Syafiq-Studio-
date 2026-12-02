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
 "clips": [{"src": "a10", "in": 13.2, "out": 14.2}, {"src": "a4", "in": 0.1, "out": 1.1}, {"src": "a10", "in": 25.0, "out": 26.0}, {"src": "a2", "in": 21.4, "out": 22.43}],
 "lines": [{"text": "ASYIK HILANG", "style": "kicker", "y": 560, "in": 0.05, "out": 1.9},
           {"text": "receiver mouse?", "style": "question", "y": 640, "in": 0.1, "out": 1.9},
           {"text": "lepas tu terus", "style": "kicker", "y": 560, "in": 2.0, "out": 4.0},
           {"text": "BELI BARU?", "style": "slam", "y": 660, "in": 2.6, "out": 4.0}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (6.58, "a9", 0.0),    # jangan risau (hero mouse)
 (7.6, "a5", 0.3),     # 2 mod (phone + mouse)
 (9.32, "a10", 0.0),   # ramai pernah alami
 (11.92, "a10", 13.2), # receiver dicucuk pada laptop
 (15.04, "a10", 24.0), # terjatuh / hilang
 (18.22, "a12", 0.0),  # tak boleh guna
 (21.42, "a8", 0.0),   # tapi dengan mouse ini
 (24.48, "a1", 13.0),  # boleh guna Bluetooth (pairing screen)
 (29.2, "a4", 0.0),    # receiver tersimpan di bawah
 (31.6, "a4", 6.2),
 (34.48, "a11", 0.5),  # laptop, komputer
 (39.74, "a5", 31.0),  # tablet, telefon, Smart TV
 (42.86, "a16", 39.0), # nipis dan padat
 (44.46, "a14", 0.0),  # 92 gram (masuk beg)
 (46.16, "a11", 25.6), # ergonomik
 (47.9, "a13", 2.0),   # LED bertukar warna
 (51.38, "a11", 7.6),  # klik senyap
 (52.6, "a16", 4.0),   # dicas semula
 (53.92, "a2", 12.0),  # kabel dalam kotak
 (56.1, "a17", 4.2),   # satu mouse dua mod
 (63.0, "a18", 4.3),   # CTA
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
 {"id": "title-main", "kind": "title", "in": c(6.6), "out": c(9.25), "kicker": "Jangan risau", "title": "2 Mod", "sub": "Bluetooth · 2.4G", "y": 330},
 {"id": "p-stress", "kind": "photo", "in": c(9.32), "out": c(11.7), "image": "assets/images/stress.jpg", "pos": "50% 40%", "tag": "Pernah alami?"},
 {"id": "f-receiver", "kind": "feature", "in": c(11.92), "out": c(14.8), "image": "assets/images/receiver.jpg", "pos": "50% 50%", "stat": "Receiver", "label": "dicucuk pada laptop", "statSize": 96},
 {"id": "p-hilang", "kind": "photo", "in": c(15.04), "out": c(17.9), "image": "assets/images/meja.jpg", "pos": "50% 50%", "tag": "Hilang entah ke mana…"},
 {"id": "t-masalah", "kind": "title", "in": c(18.22), "out": c(21.3), "kicker": "Tak boleh guna", "title": "Beli Baru?", "sub": "membazir…", "y": 330},
 {"id": "t-risau", "kind": "title", "in": c(21.42), "out": c(24.2), "kicker": "Dengan mouse ini", "title": "Tak Perlu Risau", "sub": "ada dua mod", "y": 330},
 {"id": "f-duamod", "kind": "feature", "in": c(24.5), "out": c(28.4), "image": "assets/images/p-duamod.jpg", "pos": "50% 50%", "stat": "Bluetooth", "label": "receiver hilang pun boleh guna", "statSize": 96},
 {"id": "f-simpan", "kind": "feature", "in": c(29.6), "out": c(34.3), "image": "assets/images/p-simpan.jpg", "pos": "50% 50%", "stat": "Tersimpan", "label": "receiver di bawah mouse", "statSize": 92},
 {"id": "f-peranti", "kind": "feature", "in": c(39.74), "out": c(42.3), "image": "assets/images/p-peranti.jpg", "pos": "50% 55%", "stat": "5 Peranti", "label": "laptop · tablet · telefon · TV", "statSize": 96},
 {"id": "f-ringan", "kind": "feature", "in": c(44.46), "out": c(47.0), "image": "assets/images/p-nipis.jpg", "pos": "50% 50%", "stat": "92 g", "label": "nipis, padat, ergonomik"},
 {"id": "t-led", "kind": "title", "in": c(47.9), "out": c(51.2), "kicker": "Lampu LED", "title": "Tukar Warna", "sub": "sentiasa berwarna-warni", "y": 330},
 {"id": "f-senyap", "kind": "feature", "in": c(51.38), "out": c(53.7), "image": "assets/images/p-senyap.jpg", "pos": "50% 50%", "stat": "Senyap", "label": "klik tak berbunyi · boleh dicas"},
 {"id": "t-duamod", "kind": "title", "in": c(56.1), "out": c(58.7), "kicker": "Satu mouse", "title": "Dua Mod", "sub": "tak perlu risau lagi", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(63.0), "buttonAt": c(63.9), "pulseAt": c(64.6), "kicker": "Satu mouse · dua mod", "title": "GOOJODOQ", "by": "Wireless Bluetooth Mouse", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 2.6, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
cardat = {cd["in"][1]: cd["kind"] for cd in E["cards"]}
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(7.7), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(48.0), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(63.9), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(64.6), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
