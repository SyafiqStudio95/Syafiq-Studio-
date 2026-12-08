"""Fill edit.json hook / overlays / cards / sfx / tail from a plan in voice-over (v1) source times."""
import json
E = json.load(open("edit.json"))
segs, t = [], 0.0
for s in E["edl"]:
    segs.append((s["in"], s["out"], t)); t += s["out"] - s["in"]
def F(x):
    for a, b, st in segs:
        if a - 1e-6 <= x <= b + 1e-6: return st + x - a
    return min(st for a, b, st in segs if a > x)
A = lambda x: ["v1", x]

E["hook"] = {"overVoice": True,
  "clips": [{"src": "c13", "in": 0.0, "out": 0.65}, {"src": "c13", "in": 2.0, "out": 2.65}, {"src": "c13", "in": 14.6, "out": 15.21}],
  "lines": [{"text": "CUTI SEKOLAH", "style": "kicker", "y": 600, "in": 0.05, "out": 1.91},
            {"text": "Anak\u2011anak", "style": "question", "y": 680, "in": 0.3, "out": 1.91},
            {"text": "sebulan di rumah!", "style": "sub", "y": 820, "in": 1.0, "out": 1.91}]}
HOOK_END = 1.91
# (v1 from, v1 to, footage, footage in)
plan = [(None, 5.2, "c15", 4.0), (5.2, 6.9, "c16", 0.0), (6.9, 8.6, "c15", 26.0),
        (8.6, 11.6, "c9", 10.8), (11.6, 13.7, "c12", 2.0), (13.7, 16.1, "c11", 2.0),
        (16.1, 18.8, "c16", 0.5), (18.8, 21.15, "c15", 18.0), (21.15, 22.9, "c8", 2.0),
        (22.9, 25.85, "c15", 10.0), (25.85, 28.0, "c16", 8.0), (28.0, 30.9, "c15", 20.0),
        (30.9, 32.3, "c16", 4.0), (32.3, 35.15, "c15", 8.4), (35.15, 36.9, "c13", 6.0),
        (36.9, 38.7, "c16", 16.0), (38.7, 44.5, "c16", 10.0), (44.5, 47.2, "c7", 2.0),
        (47.2, 53.9, "c15", 14.0), (53.9, None, "c15", 0.0)]
total = t
ov = []
for a, b, src, i0 in plan:
    fa = HOOK_END if a is None else F(a)
    fb = total if b is None else F(b)
    ov.append({"mode": "full", "src": src, "in": i0, "dur": round(fb - fa, 2), "at": round(fa, 3)})
E["overlays"] = ov
E["tail"] = {"src": "c16", "in": 2.0, "dur": 2.4}
E["cards"] = [
 {"id": "p-lasak", "kind": "photo", "in": A(2.95), "out": A(5.05), "image": "assets/images/p-main.jpg", "pos": "50% 50%", "tag": "Meja pun kena lasak!"},
 {"id": "p-makan", "kind": "photo", "in": A(5.45), "out": A(8.5), "image": "assets/images/p-makan.jpg", "pos": "50% 50%", "tag": "Sarapan & makan tengah hari"},
 {"id": "p-aktiviti", "kind": "photo", "in": A(10.65), "out": A(12.25), "image": "assets/images/p-aktiviti.jpg", "pos": "50% 50%", "tag": "Petang: aktiviti anak"},
 {"id": "p-lukis", "kind": "photo", "in": A(12.3), "out": A(13.5), "image": "assets/images/p-lukis.jpg", "pos": "50% 45%", "tag": "& kerja sekolah"},
 {"id": "t-goyang", "kind": "title", "in": A(13.95), "out": A(15.95), "kicker": "Meja biasa?", "title": "Goyang & Rosak", "sub": "cepat sangat", "y": 330},
 {"id": "title-main", "kind": "title", "in": A(16.9), "out": A(20.9), "kicker": "LAVIN STOCK", "title": "Meja Makan", "sub": "rattan · 6 seater", "y": 330},
 {"id": "f-kukuh", "kind": "feature", "in": A(21.3), "out": A(23.4), "image": "assets/images/prod-kerusi.jpg", "pos": "28% 55%", "stat": "Kukuh", "label": "tak mudah goyang"},
 {"id": "f-6seater", "kind": "feature", "in": A(23.45), "out": A(25.7), "image": "assets/images/prod-set.jpg", "pos": "50% 55%", "stat": "6 Seater", "label": "tahan setiap hari"},
 {"id": "t-moden", "kind": "title", "in": A(26.05), "out": A(30.7), "kicker": "Design minimalis", "title": "Moden", "sub": "teres · banglo", "y": 330},
 {"id": "t-tukar", "kind": "title", "in": A(31.15), "out": A(33.0), "kicker": "Lagi satu", "title": "Tukar Awal!", "sub": "meja baru", "y": 330},
 {"id": "p-puasa", "kind": "photo", "in": A(33.05), "out": A(35.05), "image": "assets/images/p-doa.jpg", "pos": "50% 50%", "tag": "Dah nak puasa"},
 {"id": "t-fikir", "kind": "title", "in": A(35.25), "out": A(38.5), "kicker": "Bulan puasa nanti", "title": "Tak Perlu Fikir", "sub": "nak beli meja lagi", "y": 330},
 {"id": "p-sahur", "kind": "photo", "in": A(38.85), "out": A(40.5), "image": "assets/images/p-feast.jpg", "pos": "50% 50%", "tag": "Bersahur bersama"},
 {"id": "p-buka", "kind": "photo", "in": A(40.55), "out": A(42.2), "image": "assets/images/p-buka.jpg", "pos": "50% 50%", "tag": "& berbuka bersama"},
 {"id": "t-murah", "kind": "title", "in": A(44.65), "out": A(46.95), "kicker": "Jangan beli meja murah", "title": "Cepat Rosak!", "sub": "rugi duit", "y": 330},
 {"id": "t-pilih", "kind": "title", "in": A(47.35), "out": A(48.7), "kicker": "Pilih yang", "title": "Berkualiti!", "sub": "LAVIN STOCK", "y": 330},
 {"id": "cta", "kind": "cta", "in": A(54.0), "buttonAt": A(54.25), "pulseAt": A(54.95), "kicker": "Harga istimewa", "title": "LAVIN STOCK", "by": "sempena cuti sekolah", "button": "Tekan Beg Kuning"}]
W = lambda at, v=0.25: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": v}
P = lambda at, v=0.3: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
  W(A(2.9)), P(A(3.1)), W(A(5.4)), P(A(5.6)), W(A(10.6)), P(A(10.8)), P(A(12.4)),
  {"file": "impact-bass-1.mp3", "at": A(13.95), "lead": 0.04, "dur": 2.1, "vol": 0.3},
  W(A(16.28)), {"file": "sparkle.mp3", "at": A(17.0), "dur": 1.8, "vol": 0.25},
  W(A(21.28)), P(A(21.5)), P(A(23.6)), W(A(26.0)), {"file": "sparkle.mp3", "at": A(26.6), "dur": 1.8, "vol": 0.22},
  W(A(31.1)), P(A(33.15)), W(A(35.18)), P(A(38.95)), P(A(40.65)), W(A(44.6)),
  {"file": "impact-bass-1.mp3", "at": A(45.0), "lead": 0.04, "dur": 2.1, "vol": 0.25}, W(A(47.34)),
  W(A(53.96)), P(A(54.25), 0.35), {"file": "impact-bass-1.mp3", "at": A(54.95), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["grade"]["exposure"] = {k: 0 for k in E["sources"]}
for k in ("c4", "c10", "c15", "c16"): E["grade"]["exposure"][k] = 0.1
E["grade"]["exposure"]["c11"] = 0.15
E["theme"]["tokens"].update({"--cta-size": "96px", "--gold": "#ffc65c", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c", "--panel": "440px"})
E["grade"]["note"] = "Warm indoor footage: soft teal-amber LUT, slightly lifted darker clips; rattan kept golden."
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
for o in ov: print(o)
