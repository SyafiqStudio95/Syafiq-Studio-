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
  "clips": [{"src": "c13", "in": 0.0, "out": 1.1}, {"src": "c15", "in": 0.0, "out": 1.1}, {"src": "c16", "in": 3.0, "out": 4.12}],
  "lines": [{"text": "DAH MASUK REJAB", "style": "kicker", "y": 600, "in": 0.05, "out": 3.32},
            {"text": "Rumah awak", "style": "question", "y": 680, "in": 0.9, "out": 3.32},
            {"text": "dah bersedia untuk Ramadan?", "style": "sub", "y": 820, "in": 1.6, "out": 3.32}]}
HOOK_END = 3.32
# (v1 from, v1 to, footage, footage in)
plan = [(None, 8.58, "c15", 4.0), (8.58, 10.44, "c16", 0.0), (10.44, 14.58, "c13", 6.0),
        (14.58, 19.38, "c16", 16.0), (19.38, 24.66, "c15", 18.0), (24.66, 27.94, "c16", 10.0),
        (27.94, 32.10, "c15", 10.0), (32.10, 37.16, "c15", 20.0), (37.16, 42.44, "c16", 8.0),
        (42.44, 46.64, "c15", 14.0), (46.64, 48.24, "c13", 9.0), (48.24, None, "c15", 0.0)]
total = t
ov = []
for a, b, src, i0 in plan:
    fa = HOOK_END if a is None else F(a)
    fb = total if b is None else F(b)
    ov.append({"mode": "full", "src": src, "in": i0, "dur": round(fb - fa, 2), "at": round(fa, 3)})
E["overlays"] = ov
E["tail"] = {"src": "c16", "in": 2.0, "dur": 2.4}
E["cards"] = [
 {"id": "p-juadah", "kind": "photo", "in": A(3.85), "out": A(5.6), "image": "assets/images/p-juadah.jpg", "pos": "50% 50%", "tag": "Sibuk fikir juadah"},
 {"id": "p-ibadah", "kind": "photo", "in": A(5.65), "out": A(6.8), "image": "assets/images/p-ibadah.jpg", "pos": "50% 50%", "tag": "& ibadah"},
 {"id": "t-lupa", "kind": "title", "in": A(8.6), "out": A(9.92), "kicker": "Tapi lupa", "title": "Ruang Makan!", "sub": "tempat semua berkumpul", "y": 330},
 {"id": "p-kumpul", "kind": "photo", "in": A(10.5), "out": A(14.2), "image": "assets/images/p-kumpul.jpg", "pos": "50% 50%", "tag": "Satu family berkumpul"},
 {"id": "p-sahur", "kind": "photo", "in": A(14.6), "out": A(15.45), "image": "assets/images/p-sahur.jpg", "pos": "50% 50%", "tag": "Bersahur"},
 {"id": "p-buka", "kind": "photo", "in": A(15.5), "out": A(16.36), "image": "assets/images/p-buka.jpg", "pos": "50% 50%", "tag": "& berbuka"},
 {"id": "title-main", "kind": "title", "in": A(19.45), "out": A(22.0), "kicker": "LAVIN STOCK", "title": "Meja Makan", "sub": "rattan · 6 seater", "y": 330},
 {"id": "f-6seater", "kind": "feature", "in": A(22.05), "out": A(24.2), "image": "assets/images/prod-set.jpg", "pos": "50% 55%", "stat": "6 Seater", "label": "muat 6 orang selesa"},
 {"id": "f-kukuh", "kind": "feature", "in": A(24.7), "out": A(27.62), "image": "assets/images/prod-kerusi.jpg", "pos": "28% 55%", "stat": "Kukuh", "label": "kerusi stabil"},
 {"id": "t-puasa", "kind": "title", "in": A(28.0), "out": A(31.8), "kicker": "Tahan harian", "title": "Bulan Puasa", "sub": "& seterusnya", "y": 330},
 {"id": "t-moden", "kind": "title", "in": A(32.15), "out": A(36.9), "kicker": "Rattan minimalis moden", "title": "Kemas & Mewah", "sub": "ruang makan anda", "y": 330},
 {"id": "poster-1212", "kind": "poster", "in": A(37.18), "out": A(41.66), "pill": "JUALAN", "big": "12.12", "head": "[Harga istimewa] meja makan untuk Ramadan!", "sub": "Cuma hari ni je", "image": "assets/images/prod-set.jpg", "pos": "50% 60%", "badgeBig": "6", "badgeSmall": "SEATER", "label": "LAVIN STOCK · RATTAN 6 SEATER", "button": "BELI SEKARANG"},
 {"id": "t-naik", "kind": "title", "in": A(42.5), "out": A(45.94), "kicker": "Tunggu dekat Ramadan?", "title": "Harga Naik!", "sub": "stok mungkin habis", "y": 330},
 {"id": "t-rugi", "kind": "title", "in": A(46.66), "out": A(47.82), "kicker": "Jangan terlepas", "title": "Rugi!", "sub": "promo 12.12", "y": 330},
 {"id": "cta", "kind": "cta", "in": A(48.26), "buttonAt": A(48.5), "pulseAt": A(50.4), "kicker": "Promo 12.12", "title": "LAVIN STOCK", "by": "sebelum promo tamat", "button": "Beli Sekarang"}]
W = lambda at, v=0.25: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": v}
P = lambda at, v=0.3: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": v}
I = lambda at, v=0.3: {"file": "impact-bass-1.mp3", "at": at, "lead": 0.04, "dur": 2.1, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
  W(A(3.82)), P(A(4.0)), P(A(5.7)), I(A(8.6)), W(A(10.46)), P(A(10.7)), P(A(14.65)), P(A(15.55)),
  W(A(19.4)), {"file": "sparkle.mp3", "at": A(19.9), "dur": 1.8, "vol": 0.25},
  W(A(22.03)), P(A(22.25)), P(A(24.85)), W(A(27.96)), W(A(32.12)), {"file": "sparkle.mp3", "at": A(32.7), "dur": 1.8, "vol": 0.22},
  W(A(37.18)), I(A(37.4), 0.25), W(A(42.46)), I(A(43.1), 0.25), W(A(46.65)), P(A(46.9)),
  W(A(48.25)), P(A(48.5), 0.35), I(A(50.4), 0.35)]
E["grade"]["exposure"] = {k: 0 for k in E["sources"]}
for k in ("c4", "c10", "c15", "c16"): E["grade"]["exposure"][k] = 0.1
E["sources"]["v1"] = "assets/video/v1.mp4"
E["grade"]["exposure"]["c11"] = 0.15
E["theme"]["tokens"].update({"--cta-size": "96px", "--gold": "#ffc65c", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c", "--panel": "440px"})
E["grade"]["note"] = "Warm indoor footage: soft teal-amber LUT, slightly lifted darker clips; rattan kept golden."
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
for o in ov: print(o)
