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

E["sources"] = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 9)}}
E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#06121a", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#e0a800", "--gold-hi": "#ffe680",
            "--btn-ink": "#1d1400", "--ember": "#ff5a5f", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "300px", "--cta-size": "96px",
            "--title-size": "104px", "--slam-size": "120px", "--hook-scrim": ".45", "--panel": "440px",
            "--btn-hi": "#ffe45c", "--btn-deep": "#ffb400", "--yellow": "#ffd23f"}}
E["grade"] = {
 "note": "Colourful printed charts on cream walls under fluorescent light: gentle teal-amber LUT (cyan pulled only a little so blue/teal designs stay vivid), warmer highlights, a touch of contrast; darker Peraturan clip lifted.",
 "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.12, "shadows": 0.06, "whites": 0.02, "blacks": -0.03,
          "temperature": 0.03, "vibrance": 0.14, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": {**{f"a{i}": 0.0 for i in range(1, 9)}, "c1": 0.0, "a2": 0.1, "a3": 0.06, "a7": -0.06},
 "bakedLut": "grading/teal-amber.cube"}
# hook: voice from frame 0 ("Cikgu, sesi persekolahan dah nak mula. Tapi dinding kelas masih kosong.")
# empty door -> empty wall, then the second phrase starts at film 4.81 on "Masa pula tak cukup"
E["hook"] = {"overVoice": True,
 "clips": [{"src": "a8", "in": 0.3, "out": 1.9}, {"src": "a7", "in": 0.5, "out": 2.1}, {"src": "a7", "in": 3.6, "out": 5.21}],
 "lines": [{"text": "CIKGU,", "style": "kicker", "y": 560, "in": 0.05, "out": 2.45},
           {"text": "sesi baru dah nak mula", "style": "question", "y": 640, "in": 0.6, "out": 2.45},
           {"text": "tapi dinding kelas", "style": "kicker", "y": 560, "in": 2.55, "out": 4.78},
           {"text": "MASIH KOSONG?", "style": "slam", "y": 660, "in": 3.4, "out": 4.78}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (7.69, "a8", 2.0),    # masa pula tak cukup (pintu kosong)
 (9.23, "a6", 0.9),    # jangan risau -> Selamat Datang muncul
 (13.1, "a1", 0.0),    # 43 design
 (16.03, "a1", 2.6),   # semuanya siap, tinggal pasang
 (18.39, "a6", 0.0),   # dalam satu set ada
 (20.35, "a1", 5.0),   # Selamat Datang
 (21.45, "a2", 1.0),   # Peraturan dalam Kelas
 (23.11, "a4", 5.0),   # Jadual Waktu
 (24.29, "a4", 0.2),   # Jadual Tugasan
 (25.49, "a3", 0.3),   # Carta Organisasi
 (26.8, "a5", 0.5),    # Carta Hari Lahir
 (28.0, "a6", 1.0),    # Parking Lot
 (29.39, "a5", 5.0),   # Carta Ganjaran
 (30.81, "a2", 2.4),   # tebal, tahan lasak, kalis air
 (33.81, "a3", 5.5),   # duit sendiri
 (35.69, "a5", 2.5),   # kutip yuran RM2-3
 (39.27, "a4", 9.0),   # murid bertanggungjawab (nama dalam jadual bertugas)
 (42.03, "a5", 5.5),   # CTA
 (45.67, "a1", 3.5),   # Kelas Ceria...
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
E["tail"] = {"src": "a1", "in": 6.0, "dur": 1.2}

c = lambda t: ["c1", t]
E["cards"] = [
 {"id": "t-risau", "kind": "title", "in": c(9.28), "out": c(13.05), "kicker": "Jangan risau", "title": "Set Keceriaan Kelas", "sub": "Terbaru 2027", "y": 330},
 {"id": "f-design", "kind": "feature", "in": c(13.15), "out": c(15.8), "image": "assets/images/warna43.jpg", "pos": "50% 30%", "stat": "43 Design", "label": "pilih tema kegemaran cikgu", "statSize": 100, "pw": 520, "ph": 560},
 {"id": "p-siap", "kind": "photo", "in": c(16.08), "out": c(18.1), "image": "assets/images/set-b.jpg", "pos": "50% 50%", "tag": "Siap, tinggal pasang!"},
 {"id": "f-set", "kind": "feature", "in": c(18.44), "out": c(20.3), "image": "assets/images/space.jpg", "pos": "50% 50%", "stat": "8 Keping", "label": "dalam satu set", "statSize": 100, "pw": 560, "ph": 564},
 {"id": "f-parking", "kind": "feature", "in": c(28.0), "out": c(29.3), "image": "assets/images/garden.jpg", "pos": "50% 50%", "stat": "Parking Lot", "label": "untuk soalan & idea murid", "statSize": 80, "pw": 560, "ph": 564},
 {"id": "f-ganjaran", "kind": "feature", "in": c(29.44), "out": c(30.78), "image": "assets/images/ocean.jpg", "pos": "50% 50%", "stat": "Carta Ganjaran", "label": "galakkan murid", "statSize": 64, "pw": 560, "ph": 564},
 {"id": "t-lasak", "kind": "title", "in": c(30.86), "out": c(33.72), "kicker": "Tarpaulin tebal", "title": "Tahan Lasak", "sub": "& kalis air", "y": 330},
 {"id": "t-yuran", "kind": "title", "in": c(35.74), "out": c(39.1), "kicker": "Kutip yuran keceriaan", "title": "RM2–3", "sub": "seorang pun cukup", "y": 330},
 {"id": "t-murid", "kind": "title", "in": c(39.32), "out": c(41.75), "kicker": "Murid pun rasa", "title": "Bertanggungjawab", "sub": "kelas jadi milik mereka", "y": 330, "titleSize": 76},
 {"id": "cta", "kind": "cta", "in": c(42.08), "buttonAt": c(42.2), "pulseAt": c(42.58), "kicker": "Belum beli? Masuk troli", "title": "Set Keceriaan Kelas 2027", "by": "Kelas Ceria · Murid Teruja · Cikgu Meroket", "button": "Klik beg kuning"},
]
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "whoosh.mp3", "at": 1.6, "lead": 0.13, "dur": 0.57, "vol": 0.18},
     {"file": "whoosh.mp3", "at": 3.2, "lead": 0.13, "dur": 0.57, "vol": 0.18},
     {"file": "impact-bass-1.mp3", "at": 3.4, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
S += [{"file": "sparkle.mp3", "at": c(10.6), "dur": 1.8, "vol": 0.25},
      {"file": "impact-bass-1.mp3", "at": c(31.0), "lead": 0.04, "dur": 2.1, "vol": 0.22},
      {"file": "sparkle.mp3", "at": c(37.6), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(42.2), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(42.58), "lead": 0.04, "dur": 2.1, "vol": 0.3},
      {"file": "sparkle.mp3", "at": c(45.7), "dur": 1.8, "vol": 0.22}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
