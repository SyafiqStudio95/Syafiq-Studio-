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
 "clips": [{"src": "a13", "in": 0.5, "out": 1.5}, {"src": "a11", "in": 6.0, "out": 7.0}, {"src": "a8", "in": 3.0, "out": 4.0}, {"src": "a12", "in": 0.2, "out": 1.25}],
 "lines": [{"text": "MEJA KEMAS", "style": "kicker", "y": 560, "in": 0.05, "out": 2.1},
           {"text": "boleh bantu fikiran…", "style": "question", "y": 640, "in": 0.1, "out": 2.1},
           {"text": "jadi lebih", "style": "kicker", "y": 560, "in": 2.2, "out": 4.05},
           {"text": "TENANG", "style": "slam", "y": 660, "in": 2.8, "out": 4.05}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (5.79, "a10", 13.2),  # wayar bersepah / port USB (receiver into laptop port)
 (10.15, "a11", 0.5),  # kerja dari rumah / kafe
 (13.83, "a12", 0.2),  # pasti alami
 (15.05, "a9", 0.0),   # mouse ini tanpa wayar (hero in hand)
 (17.05, "a5", 9.0),   # Bluetooth pairing on phone
 (20.77, "a4", 0.0),   # receiver tersimpan di bawah
 (25.35, "a11", 9.0),  # satu mouse - laptop
 (26.41, "a5", 30.0),  # banyak peranti - phone
 (29.47, "a6", 3.0),   # tablet, telefon, Smart TV
 (32.57, "a16", 39.0), # nipis dan padat, 92 g
 (35.85, "a14", 0.2),  # muat dalam beg
 (41.69, "a16", 24.0), # ergonomik
 (44.65, "a13", 2.0),  # LED bertukar warna
 (48.23, "a11", 15.0), # klik senyap
 (52.85, "a16", 4.0),  # kabel pengecasan
 (55.29, "a11", 18.0), # ruang kerja kemas
 (58.03, "a18", 4.3),  # CTA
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
 {"id": "p-sepah", "kind": "photo", "in": c(5.79), "out": c(7.4), "image": "assets/images/meja.jpg", "pos": "50% 50%", "tag": "Wayar bersepah…"},
 {"id": "f-usb", "kind": "feature", "in": c(7.45), "out": c(9.7), "image": "assets/images/usb.jpg", "pos": "50% 60%", "stat": "Port USB", "label": "tak cukup", "statSize": 96},
 {"id": "p-kerja", "kind": "photo", "in": c(10.15), "out": c(12.95), "image": "assets/images/kerja.jpg", "pos": "50% 45%", "tag": "Rumah · kafe"},
 {"id": "p-stress", "kind": "photo", "in": c(13.83), "out": c(14.68), "image": "assets/images/stress.jpg", "pos": "50% 35%", "tag": "Pasti pernah alami"},
 {"id": "t-wayar", "kind": "title", "in": c(15.05), "out": c(16.6), "kicker": "Mouse ini", "title": "Tanpa Wayar", "sub": "Bluetooth · 2.4G", "y": 330},
 {"id": "f-bt", "kind": "feature", "in": c(17.1), "out": c(20.3), "image": "assets/images/p-duamod.jpg", "pos": "50% 50%", "stat": "Bluetooth", "label": "tak perlu port USB", "statSize": 96},
 {"id": "f-simpan", "kind": "feature", "in": c(22.17), "out": c(24.9), "image": "assets/images/p-simpan.jpg", "pos": "50% 50%", "stat": "Tersimpan", "label": "receiver di bawah mouse", "statSize": 92},
 {"id": "t-peranti", "kind": "title", "in": c(25.35), "out": c(28.7), "kicker": "Satu mouse", "title": "Banyak Peranti", "sub": "laptop · tablet · telefon · TV", "y": 330},
 {"id": "f-peranti", "kind": "feature", "in": c(29.47), "out": c(32.1), "image": "assets/images/p-peranti.jpg", "pos": "50% 55%", "stat": "5 Peranti", "label": "yang ada Bluetooth", "statSize": 96},
 {"id": "f-ringan", "kind": "feature", "in": c(32.57), "out": c(35.35), "image": "assets/images/p-nipis.jpg", "pos": "50% 50%", "stat": "92 g", "label": "nipis & padat"},
 {"id": "f-beg", "kind": "feature", "in": c(35.85), "out": c(36.7), "image": "assets/images/p-bawa.jpg", "pos": "50% 50%", "stat": "Muat", "label": "dalam beg"},
 {"id": "f-ergo", "kind": "feature", "in": c(41.69), "out": c(44.3), "image": "assets/images/p-senyap.jpg", "pos": "50% 85%", "stat": "Ergonomik", "label": "tangan tak cepat lenguh", "statSize": 88},
 {"id": "t-led", "kind": "title", "in": c(44.65), "out": c(47.95), "kicker": "Lampu LED", "title": "Tukar Warna", "sub": "sentiasa berwarna-warni", "y": 330},
 {"id": "f-senyap", "kind": "feature", "in": c(48.23), "out": c(49.6), "image": "assets/images/p-senyap.jpg", "pos": "50% 20%", "stat": "Senyap", "label": "klik tak berbunyi"},
 {"id": "t-kabel", "kind": "title", "in": c(52.85), "out": c(54.95), "kicker": "Turut diberikan", "title": "Kabel Cas", "sub": "boleh dicas semula", "y": 330},
 {"id": "t-kemas", "kind": "title", "in": c(55.29), "out": c(57.45), "kicker": "Ruang kerja", "title": "Lebih Kemas", "sub": "satu mouse, dua mod", "y": 330},
 {"id": "cta", "kind": "cta", "in": c(58.03), "buttonAt": c(58.3), "pulseAt": c(58.9), "kicker": "Ruang kerja kemas", "title": "GOOJODOQ", "by": "Wireless Bluetooth Mouse", "button": "Tekan beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 2.8, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
cardat = {cd["in"][1]: cd["kind"] for cd in E["cards"]}
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(15.1), "dur": 1.8, "vol": 0.25},
      {"file": "sparkle.mp3", "at": c(44.7), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(58.3), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(58.9), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
