#!/usr/bin/env python3
"""Kurma Ajwa Video 10: writes hook/overlays/cards/sfx into edit.json (run after make_edl.py).
B-roll cues are voice-over source times; each shot lasts until the next cue."""
import json, os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "edit.json")
E = json.load(open(P, encoding="utf8"))
fr = lambda t: round(round(t * 30) / 30, 4)
starts, t = [], 0
for s in E["edl"]:
    starts.append(t); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
END = t
def film(c):
    for s, st in zip(E["edl"], starts):
        if c < s["in"]: return st
        if c <= s["out"]: return fr(st + c - s["in"])
C = lambda x: fr(film(x))
HOOK = C(2.0)
h = fr(HOOK / 3)
E["hook"] = {"overVoice": True, "clips": [
    {"src": "v8", "in": 0.2, "out": 0.2 + h}, {"src": "v7", "in": 3.4, "out": 3.4 + h},
    {"src": "v3", "in": 18.0, "out": 18.0 + fr(HOOK - 2 * h)}],
  "lines": [{"text": "SIAPA MANUSIA", "style": "kicker", "y": 560, "in": 0.03, "out": HOOK - .03},
            {"text": "PALING", "style": "slam", "y": 640, "in": 0.1, "out": HOOK - .03},
            {"text": "DERMAWAN?", "style": "slam", "y": 780, "in": 0.5, "out": HOOK - .03}]}
SHOTS = [(2.0, "v5", 25.4), (4.72, "v6", 5.0), (6.28, "v4", 0.2), (7.67, "v7", 17.4), (8.96, "v9", 44.4),
  (11.66, "v6", 0.2), (14.45, "v6", 25.6), (16.76, "v6", 9.4), (18.5, "v2", 1.6), (20.32, "v1", 26.0),
  (22.26, "v9", 5.6), (24.6, "v7", 4.6), (26.0, "v9", 9.0), (28.28, "v5", 24.0), (31.02, "v8", 3.6),
  (33.3, "v7", 29.0), (34.81, "v3", 13.0), (36.7, "v6", 16.0), (38.66, "v1", 27.6), (40.92, "v3", 0.4),
  (42.51, "v9", 62.2)]
cues = [HOOK] + [C(c) for c, *_ in SHOTS[1:]] + [END]
E["overlays"] = [{"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a}
                 for (_, s, i), a, b in zip(SHOTS, cues, cues[1:])]
def title(id, a, b, k, t, s, y=330): return {"id": id, "kind": "title", "in": C(a), "out": C(b), "kicker": k, "title": t, "sub": s, "y": y}
def photo(id, a, b, img, tag, pos="50% 50%"): return {"id": id, "kind": "photo", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "tag": tag, "pos": pos}
def feat(id, a, b, img, st, l, size=104): return {"id": id, "kind": "feature", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "stat": st, "label": l, "statSize": size}
E["cards"] = [
  title("t-rasul", 2.02, 7.4, "Kata para sahabat", "Rasulullah S.A.W.", "manusia paling dermawan"),
  title("t-ramadan", 8.96, 11.3, "Paling dermawan", "Bulan Ramadan", "HR Bukhari & Muslim"),
  title("t-lapar", 11.66, 14.0, "Bukan sekadar", "Tahan Lapar", "ia lebih daripada itu"),
  title("t-memberi", 14.45, 16.4, "Ramadan ialah", "Bulan Memberi", "kongsi rezeki"),
  photo("p-surau", 20.32, 22.2, "surau", "Surau & masjid", "50% 60%"),
  photo("p-berbuka", 22.98, 25.7, "berbuka", "Jemaah berbuka", "50% 40%"),
  photo("p-kongsi", 26.0, 27.95, "kongsi", "Mudah dikongsi!", "50% 60%"),
  feat("f-sedia", 28.28, 30.95, "uhud2", "Sedia makan", "tak perlu masak, tak perlu disejukkan", 82),
  feat("f-tenaga", 31.3, 33.3, "uhud3", "Tenaga", "semula jadi"),
  feat("f-serat", 33.32, 34.4, "isi", "Serat", "buah kurma"),
  title("t-sederhana", 34.81, 36.5, "Berbuka secara", "Sederhana", "cukup dengan kurma"),
  photo("p-ikhlas", 36.7, 38.4, "sedekah", "Sedekah dengan ikhlas"),
  title("t-produk", 38.66, 42.2, "Uhud Food", "Ajwa Mix 1 kg", "Asli dan Berpatutan!"),
  {"id": "cta", "kind": "cta", "in": C(42.51), "buttonAt": C(42.8), "pulseAt": C(44.0),
   "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"}]
wh = lambda t, v=.2: {"file": "whoosh.mp3", "at": t, "lead": .13, "dur": .57, "vol": v}
pop = lambda t, v=.3: {"file": "pop.mp3", "at": t, "lead": .1, "dur": .72, "vol": v}
E["sfx"] = [{**wh(0, .25), "lead": 0}, {"file": "impact-bass-1.mp3", "at": .5, "lead": .04, "dur": 2.1, "vol": .3}]
E["sfx"] += [wh(c) for c in cues[:-1]]
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("photo", "feature")]
E["sfx"] += [{"file": "sparkle.mp3", "at": C(x), "dur": 1.8, "vol": .25} for x in (14.6, 38.8)]
E["sfx"] += [pop(C(42.8), .35), {"file": "impact-bass-1.mp3", "at": C(44.0), "lead": .04, "dur": 2.1, "vol": .35}]
E["tail"] = {"src": "v9", "in": 68.4, "dur": 2.2}
json.dump(E, open(P, "w"), ensure_ascii=False, indent=1)
print(f"hook {HOOK}s, voice ends {END}s"); print([(round(c, 2), s) for c, (_, s, _i) in zip(cues, SHOTS)])
