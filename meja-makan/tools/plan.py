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
  "clips": [{"src": "c13", "in": 0.3, "out": 1.37}, {"src": "c16", "in": 1.0, "out": 2.07}, {"src": "c15", "in": 19.2, "out": 20.27}],
  "lines": [{"text": "CUTI SEKOLAH NI", "style": "kicker", "y": 600, "in": 0.05, "out": 3.21},
            {"text": "Saudara\u2011mara", "style": "question", "y": 680, "in": 1.25, "out": 3.21},
            {"text": "datang rumah!", "style": "sub", "y": 820, "in": 2.3, "out": 3.21}]}
HOOK_END = 3.21
# (v1 from, v1 to, footage, footage in)
plan = [(None, 7.8, "c1", 0.0), (7.8, 9.9, "c2", 4.0), (9.9, 12.6, "c16", 0.0),
        (12.6, 14.9, "c13", 0.0), (14.9, 17.4, "c15", 27.0), (17.4, 18.8, "c15", 4.2),
        (18.8, 20.1, "c8", 2.0), (20.1, 22.3, "c16", 14.0), (22.3, 25.0, "c13", 2.5),
        (25.0, 27.4, "c15", 20.9), (27.4, 29.8, "c15", 14.0), (29.8, 32.0, "c16", 4.0),
        (32.0, 34.6, "c15", 28.6), (34.6, 36.3, "c16", 16.0), (36.3, 38.0, "c15", 8.4),
        (38.0, 41.9, "c7", 2.0), (41.9, 49.45, "c13", 13.0), (49.45, 51.8, "c2", 0.0),
        (51.8, 54.43, "c15", 16.5), (54.43, None, "c15", 0.0)]
total = t
ov = []
for a, b, src, i0 in plan:
    fa = HOOK_END if a is None else F(a)
    fb = total if b is None else F(b)
    ov.append({"mode": "full", "src": src, "in": i0, "dur": round(fb - fa, 2), "at": round(fa, 3)})
E["overlays"] = ov
E["tail"] = {"src": "c16", "in": 2.0, "dur": 2.4}
E["cards"] = [
 {"id": "p-lantai", "kind": "photo", "in": A(4.45), "out": A(7.72), "image": "assets/images/p-lantai.jpg", "pos": "50% 60%", "tag": "Kerusi tak cukup?"},
 {"id": "t-upgrade", "kind": "title", "in": A(8.0), "out": A(9.6), "kicker": "Masa ni lah", "title": "Upgrade!", "sub": "meja makan baru", "y": 330},
 {"id": "title-main", "kind": "title", "in": A(9.98), "out": A(12.6), "kicker": "LAVIN STOCK", "title": "Meja Makan", "sub": "rattan · 6 seater", "y": 330},
 {"id": "f-6seater", "kind": "feature", "in": A(12.64), "out": A(17.0), "image": "assets/images/prod-set.jpg", "pos": "50% 55%", "stat": "6 Seater", "label": "muat satu family sekaligus"},
 {"id": "t-padu", "kind": "title", "in": A(17.48), "out": A(20.0), "kicker": "Bukan cantik je", "title": "Padu!", "sub": "kualiti terjamin", "y": 330},
 {"id": "f-kukuh", "kind": "feature", "in": A(20.12), "out": A(25.0), "image": "assets/images/prod-kerusi.jpg", "pos": "28% 55%", "stat": "Kukuh", "label": "selamat dari budak kecil sampai orang tua"},
 {"id": "t-mewah", "kind": "title", "in": A(25.06), "out": A(29.7), "kicker": "Design rattan minimalis", "title": "Terpegun!", "sub": "tetamu masuk terus perasan", "y": 330},
 {"id": "t-serba", "kind": "title", "in": A(29.86), "out": A(34.1), "kicker": "Kualiti yang sama", "title": "Serba Guna", "sub": "kafe · restoran · pejabat", "y": 330},
 {"id": "t-tukar", "kind": "title", "in": A(34.62), "out": A(36.2), "kicker": "Tukar awal", "title": "Sekarang!", "sub": "meja makan baru", "y": 330},
 {"id": "p-puasa", "kind": "photo", "in": A(36.25), "out": A(37.74), "image": "assets/images/p-doa.jpg", "pos": "50% 50%", "tag": "Lepas ni dah nak puasa"},
 {"id": "p-buka", "kind": "photo", "in": A(41.9), "out": A(44.72), "image": "assets/images/p-buka.jpg", "pos": "50% 50%", "tag": "Fokus ibadah & berbuka"},
 {"id": "p-family", "kind": "photo", "in": A(49.5), "out": A(51.46), "image": "assets/images/p-feast.jpg", "pos": "50% 50%", "tag": "Sebelum saudara-mara sampai"},
 {"id": "t-siap", "kind": "title", "in": A(51.82), "out": A(54.34), "kicker": "Pastikan meja berkualiti", "title": "Dah Ada!", "sub": "kat rumah", "y": 330},
 {"id": "cta", "kind": "cta", "in": A(54.48), "buttonAt": A(54.7), "pulseAt": A(55.3), "kicker": "Stok terhad", "title": "LAVIN STOCK", "by": "Meja Rattan 6 Seater", "button": "Beli Sekarang"}]
W = lambda at, v=0.25: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": v}
P = lambda at, v=0.3: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
  {"file": "impact-bass-1.mp3", "at": A(4.48), "lead": 0.04, "dur": 2.1, "vol": 0.3}, P(A(4.7)),
  W(A(8.0)), W(A(9.98)), {"file": "sparkle.mp3", "at": A(10.1), "dur": 1.8, "vol": 0.25},
  P(A(12.9)), W(A(17.48)), W(A(20.12)), P(A(20.4)), W(A(25.06)), {"file": "sparkle.mp3", "at": A(28.6), "dur": 1.8, "vol": 0.22},
  W(A(29.86)), W(A(34.62)), P(A(36.35)), W(A(38.0)), P(A(42.0)), W(A(49.5)), P(A(49.7)), W(A(51.82)), W(A(54.48)),
  P(A(54.7), 0.35), {"file": "impact-bass-1.mp3", "at": A(55.3), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["grade"]["exposure"] = {k: 0 for k in E["sources"]}
for k in ("c4", "c10", "c11", "c15", "c16"): E["grade"]["exposure"][k] = 0.1
E["theme"]["tokens"].update({"--gold": "#ffc65c", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c", "--panel": "440px"})
E["grade"]["note"] = "Warm indoor footage: soft teal-amber LUT, slightly lifted darker clips; rattan kept golden."
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
for o in ov: print(o)
