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
  "clips": [{"src": "c13", "in": 0.3, "out": 1.07}, {"src": "c16", "in": 1.0, "out": 1.77}, {"src": "c15", "in": 19.4, "out": 20.17}],
  "lines": [{"text": "CUTI SEKOLAH", "style": "kicker", "y": 600, "in": 0.05, "out": 2.31},
            {"text": "dah mula!", "style": "question", "y": 680, "in": 0.55, "out": 2.31}]}
HOOK_END = 2.31
# (v1 from, v1 to, footage, footage in)
plan = [(None, 5.12, "c1", 0.0), (5.12, 9.24, "c2", 0.0), (9.24, 12.26, "c16", 0.0),
        (12.26, 14.4, "c13", 0.0), (14.4, 16.58, "c15", 27.0), (16.58, 18.2, "c8", 2.0),
        (18.2, 19.56, "c15", 4.2), (19.56, 20.92, "c16", 14.0), (20.92, 23.86, "c13", 10.0),
        (23.86, 26.3, "c15", 20.9), (26.3, 28.74, "c15", 14.0), (28.74, 30.4, "c16", 4.0),
        (30.4, 32.32, "c15", 0.0), (32.32, 34.6, "c13", 13.0), (34.6, 36.3, "c16", 16.0),
        (36.3, 39.28, "c15", 8.4), (39.28, 41.38, "c13", 3.0), (41.38, None, "c15", 26.5)]
total = t
ov = []
for a, b, src, i0 in plan:
    fa = HOOK_END if a is None else F(a)
    fb = total if b is None else F(b)
    ov.append({"mode": "full", "src": src, "in": i0, "dur": round(fb - fa, 2), "at": round(fa, 3)})
E["overlays"] = ov
E["tail"] = {"src": "c16", "in": 2.0, "dur": 2.4}
E["cards"] = [
 {"id": "p-lantai", "kind": "photo", "in": A(2.6), "out": A(5.12), "image": "assets/images/p-lantai.jpg", "pos": "50% 60%", "tag": "Makan atas lantai?"},
 {"id": "p-family", "kind": "photo", "in": A(5.7), "out": A(9.24), "image": "assets/images/p-feast.jpg", "pos": "50% 50%", "tag": "Berkumpul satu family"},
 {"id": "title-main", "kind": "title", "in": A(9.4), "out": A(12.26), "kicker": "LAVIN STOCK", "title": "Meja Makan", "sub": "rattan · 6 seater", "y": 330},
 {"id": "f-6seater", "kind": "feature", "in": A(12.4), "out": A(16.0), "image": "assets/images/prod-set.jpg", "pos": "50% 55%", "stat": "6 Seater", "label": "duduk · makan · sembang sekali"},
 {"id": "t-kualiti", "kind": "title", "in": A(16.6), "out": A(18.2), "kicker": "Yang penting", "title": "Terjamin", "sub": "kualiti memang padu", "y": 330},
 {"id": "f-kukuh", "kind": "feature", "in": A(18.24), "out": A(23.86), "image": "assets/images/prod-kerusi.jpg", "pos": "28% 55%", "stat": "Kukuh & Stabil", "statSize": 84, "label": "kemas · tahan kegunaan harian"},
 {"id": "t-mewah", "kind": "title", "in": A(24.28), "out": A(28.74), "kicker": "Design rattan minimalis", "title": "Nampak Mewah", "sub": "moden · kemas", "y": 330},
 {"id": "t-tukar", "kind": "title", "in": A(28.96), "out": A(30.4), "kicker": "Tukar awal", "title": "Sekarang!", "sub": "meja makan baru", "y": 330},
 {"id": "p-puasa", "kind": "photo", "in": A(30.45), "out": A(32.32), "image": "assets/images/p-doa.jpg", "pos": "50% 50%", "tag": "Lepas ni dah nak puasa"},
 {"id": "p-buka", "kind": "photo", "in": A(34.7), "out": A(36.4), "image": "assets/images/p-buka.jpg", "pos": "50% 50%", "tag": "Berbuka dengan selesa"},
 {"id": "t-tahan", "kind": "title", "in": A(36.6), "out": A(39.28), "kicker": "Beli sekali", "title": "Tahan Lama", "sub": "guna bertahun-tahun", "y": 330},
 {"id": "t-stok", "kind": "title", "in": A(39.4), "out": A(41.38), "kicker": "Sempena cuti sekolah", "title": "Stok Terhad!", "sub": "sebelum habis", "y": 330},
 {"id": "cta", "kind": "cta", "in": A(41.62), "buttonAt": A(42.1), "pulseAt": A(43.2), "kicker": "Stok terhad", "title": "LAVIN STOCK", "by": "Meja Rattan 6 Seater", "button": "Tekan beg kuning"}]
W = lambda at, v=0.25: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": v}
P = lambda at, v=0.3: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
  {"file": "impact-bass-1.mp3", "at": A(2.6), "lead": 0.04, "dur": 2.1, "vol": 0.3}, P(A(2.75)),
  W(A(5.7)), P(A(5.9)), W(A(9.4)), {"file": "sparkle.mp3", "at": A(9.5), "dur": 1.8, "vol": 0.25},
  W(A(12.4)), P(A(12.65)), W(A(16.6)), W(A(18.24)), P(A(18.5)), W(A(24.28)), {"file": "sparkle.mp3", "at": A(26.4), "dur": 1.8, "vol": 0.22},
  W(A(28.96)), P(A(30.5)), W(A(32.41)), P(A(34.8)), W(A(36.6)), P(A(39.4)), W(A(41.62)),
  P(A(42.1), 0.35), {"file": "impact-bass-1.mp3", "at": A(43.2), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["grade"]["exposure"] = {k: 0 for k in E["sources"]}
for k in ("c4", "c10", "c11", "c15", "c16"): E["grade"]["exposure"][k] = 0.1
E["theme"]["tokens"].update({"--gold": "#ffc65c", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c", "--panel": "440px"})
E["grade"]["note"] = "Warm indoor footage: soft teal-amber LUT, slightly lifted darker clips; rattan kept golden."
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
for o in ov: print(o)
