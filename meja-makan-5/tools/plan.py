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

HOOK_END = round(F(4.06), 3)
h3 = round(HOOK_END / 3, 3)
E["hook"] = {"overVoice": True,
  "clips": [{"src": "c13", "in": 0.0, "out": h3}, {"src": "c15", "in": 0.0, "out": h3}, {"src": "c16", "in": 3.0, "out": round(3.0 + HOOK_END - 2 * h3, 3)}],
  "lines": [{"text": "DAH MASUK REJAB", "style": "kicker", "y": 600, "in": 0.05, "out": HOOK_END},
            {"text": "Rumah awak", "style": "question", "y": 680, "in": round(F(1.6), 2), "out": HOOK_END},
            {"text": "dah bersedia untuk Ramadan?", "style": "sub", "y": 820, "in": round(F(2.3), 2), "out": HOOK_END}]}
# (v1 from, v1 to, footage, footage in)
plan = [(None, 7.24, "c15", 4.0), (7.24, 9.46, "c16", 0.0), (9.46, 13.94, "c13", 6.0),
        (13.94, 18.42, "c16", 15.0), (18.42, 23.52, "c15", 18.0), (24.28, 28.20, "c16", 10.0),
        (28.20, 36.22, "c15", 10.0), (36.22, 40.92, "c15", 20.0), (40.92, 45.16, "c16", 8.0),
        (45.16, 49.78, "c15", 14.0), (49.78, 53.72, "c13", 9.0), (53.72, None, "c15", 0.0)]
total = t
ov = []
for a, b, src, i0 in plan:
    fa = HOOK_END if a is None else F(a)
    fb = total if b is None else F(b)
    ov.append({"mode": "full", "src": src, "in": i0, "dur": round(fb - fa, 2), "at": round(fa, 3)})
E["overlays"] = ov
E["tail"] = {"src": "c16", "in": 2.0, "dur": 2.4}
E["cards"] = [
 {"id": "p-juadah", "kind": "photo", "in": A(4.1), "out": A(5.6), "image": "assets/images/p-juadah.jpg", "pos": "50% 50%", "tag": "Sibuk fikir juadah"},
 {"id": "p-ibadah", "kind": "photo", "in": A(5.65), "out": A(6.82), "image": "assets/images/p-ibadah.jpg", "pos": "50% 50%", "tag": "& ibadah"},
 {"id": "t-lupa", "kind": "title", "in": A(7.26), "out": A(8.94), "kicker": "Tapi lupa", "title": "Ruang Makan!", "sub": "tempat semua berkumpul", "y": 330},
 {"id": "p-kumpul", "kind": "photo", "in": A(9.5), "out": A(13.66), "image": "assets/images/p-kumpul.jpg", "pos": "50% 50%", "tag": "Satu family berkumpul"},
 {"id": "p-sahur", "kind": "photo", "in": A(13.96), "out": A(14.95), "image": "assets/images/p-sahur.jpg", "pos": "50% 50%", "tag": "Bersahur"},
 {"id": "p-buka", "kind": "photo", "in": A(15.0), "out": A(15.78), "image": "assets/images/p-buka.jpg", "pos": "50% 50%", "tag": "& berbuka"},
 {"id": "title-main", "kind": "title", "in": A(18.45), "out": A(21.04), "kicker": "LAVIN STOCK", "title": "Meja Makan", "sub": "rattan · 6 seater", "y": 330},
 {"id": "f-6seater", "kind": "feature", "in": A(21.34), "out": A(23.14), "image": "assets/images/prod-set.jpg", "pos": "50% 55%", "stat": "6 Seater", "label": "muat 6 orang selesa"},
 {"id": "f-kukuh", "kind": "feature", "in": A(24.3), "out": A(27.92), "image": "assets/images/prod-kerusi.jpg", "pos": "28% 55%", "stat": "Kukuh", "label": "kerusi stabil"},
 {"id": "t-puasa", "kind": "title", "in": A(28.22), "out": A(32.2), "kicker": "Tahan harian", "title": "Bulan Puasa", "sub": "& seterusnya", "y": 330},
 {"id": "t-moden", "kind": "title", "in": A(36.24), "out": A(40.72), "kicker": "Rattan minimalis moden", "title": "Kemas & Mewah", "sub": "ruang makan anda", "y": 330},
 {"id": "poster-1212", "kind": "poster", "in": A(40.94), "out": A(44.6), "pill": "JUALAN", "big": "12.12", "head": "[Harga istimewa] meja makan untuk Ramadan!", "sub": "Cuma hari ni je", "image": "assets/images/prod-set.jpg", "pos": "50% 60%", "badgeBig": "6", "badgeSmall": "SEATER", "label": "LAVIN STOCK · RATTAN 6 SEATER", "button": "BELI SEKARANG"},
 {"id": "t-naik", "kind": "title", "in": A(45.18), "out": A(49.5), "kicker": "Tunggu dekat Ramadan?", "title": "Harga Naik!", "sub": "stok mungkin habis", "y": 330},
 {"id": "t-rugi", "kind": "title", "in": A(49.8), "out": A(50.92), "kicker": "Jangan terlepas", "title": "Rugi!", "sub": "promo 12.12", "y": 330},
 {"id": "cta", "kind": "cta", "in": A(53.74), "buttonAt": A(53.95), "pulseAt": A(55.0), "kicker": "Promo 12.12", "title": "LAVIN STOCK", "by": "sebelum promo tamat", "button": "Beli Sekarang"}]
W = lambda at, v=0.25: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": v}
P = lambda at, v=0.3: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": v}
I = lambda at, v=0.3: {"file": "impact-bass-1.mp3", "at": at, "lead": 0.04, "dur": 2.1, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
  W(A(4.08)), P(A(4.25)), P(A(5.75)), I(A(7.26)), W(A(9.48)), P(A(9.7)), P(A(14.0)), P(A(15.05)),
  W(A(18.43)), {"file": "sparkle.mp3", "at": A(18.9), "dur": 1.8, "vol": 0.25},
  W(A(21.32)), P(A(21.55)), P(A(24.45)), W(A(28.21)), W(A(36.23)), {"file": "sparkle.mp3", "at": A(36.8), "dur": 1.8, "vol": 0.22},
  W(A(40.93)), I(A(41.1), 0.25), W(A(45.17)), I(A(46.6), 0.25), W(A(49.79)), P(A(50.0)),
  W(A(53.73)), P(A(53.95), 0.35), I(A(55.0), 0.35)]
E["grade"]["exposure"] = {k: 0 for k in E["sources"]}
for k in ("c4", "c10", "c15", "c16"): E["grade"]["exposure"][k] = 0.1
E["sources"]["v1"] = "assets/video/v1.mp4"
E["grade"]["exposure"]["c11"] = 0.15
E["theme"]["tokens"].update({"--cta-size": "96px", "--gold": "#ffc65c", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c", "--panel": "440px"})
E["grade"]["note"] = "Warm indoor footage: soft teal-amber LUT, slightly lifted darker clips; rattan kept golden."
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
for o in ov: print(o)
