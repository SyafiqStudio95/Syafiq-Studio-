#!/usr/bin/env python3
"""Kurma Ajwa Video 13: writes sources/hook/overlays/cards/sfx into edit.json (run after make_edl.py).
B-roll cues are voice-over source times; each shot lasts until the next cue.
g1-g4 come from tools/prep_photos.py (drawn clock, clock close-up with heartbeat, jug and table at night)."""
import json, os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "edit.json")
E = json.load(open(P, encoding="utf8"))
G = [f"g{i}" for i in range(1, 5)]
E["sources"].pop("g5", None); E["grade"]["exposure"].pop("g5", None)
for s in G:
    E["sources"][s] = f"assets/video/{s}.mp4"; E["grade"]["exposure"][s] = 0
fr = lambda t: round(round(t * 30) / 30, 4)
starts, t = [], 0
for s in E["edl"]:
    starts.append(t); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
END = t
def C(c):
    for s, st in zip(E["edl"], starts):
        if c < s["in"]: return st
        if c <= s["out"]: return fr(st + c - s["in"])
HOOK = C(3.28)
h = C(2.02)
E["theme"]["tokens"].update({"--slam-size": "190px", "--hook-scrim": ".05", "--hook-edge": ".3"})
E["hook"] = {"overVoice": True, "clips": [{"src": "g1", "in": 0, "out": h}, {"src": "g1", "in": 3.0, "out": 3.0 + fr(HOOK - h)}],
  "lines": [{"text": "Jam", "style": "question", "y": 430, "in": 0.03, "out": h - .03},
            {"text": "5:40", "style": "slam", "y": 540, "in": 0.3, "out": h - .03},
            {"text": "Anda", "style": "question", "y": 450, "in": h, "out": HOOK - .03},
            {"text": "tersedar…", "style": "question", "y": 565, "in": h + .3, "out": HOOK - .03}]}
SHOTS = [(3.28, "g2", 0), (5.56, "g3", 0), (8.34, "g4", 0), (10.08, "g2", 2.4), (11.68, "g3", 3.0),
  (14.56, "v8", 5.7), (15.36, "v6", 5.6), (16.9, "v4", 0.6), (18.24, "v6", 26.0), (20.2, "v3", 16.6), (22.70, "v7", 18.4),
  (24.9, "v5", 26.0), (27.06, "v9", 46.0), (28.29, "v6", 0.4), (29.9, "v7", 5.1), (31.65, "v9", 57.6), (33.3, "v8", 0.2),
  (34.82, "v9", 63.0), (36.65, "v10", 1.6), (38.5, "v2", 2.8), (40.09, "v1", 26.2)]
cues = [C(c) for c, *_ in SHOTS] + [END]
E["overlays"] = [{"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a}
                 for (_, s, i), a, b in zip(SHOTS, cues, cues[1:])]
def title(id, a, b, k, t, s, y=330): return {"id": id, "kind": "title", "in": C(a), "out": C(b), "kicker": k, "title": t, "sub": s, "y": y}
def photo(id, a, b, img, tag, pos="50% 50%"): return {"id": id, "kind": "photo", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "tag": tag, "pos": pos}
def feat(id, a, b, img, st, l, size=104): return {"id": id, "kind": "feature", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "stat": st, "label": l, "statSize": size}
E["cards"] = [
  title("t-jantung", 3.28, 5.3, "Jantung berdegup", "Kencang", "terlambat bangun sahur"),
  {"id": "k-dapur", "kind": "chapter", "in": C(5.56), "out": C(9.75), "name": "Waktu sahur", "tag": "tinggal sekejap lagi",
   "nodes": [{"label": "Subuh hampir", "at": C(5.8)}, {"label": "Dapur gelap", "at": C(7.4)}, {"label": "Belum masak", "at": C(8.5)}]},
  title("t-tanpa", 10.08, 14.2, "Anda hampir mengalah", "Tanpa Sahur?", "terfikir untuk terus berpuasa"),
  title("t-rasul", 15.36, 18.05, "Sabda", "Rasulullah S.A.W.", "tentang sahur orang beriman"),
  title("t-sahur", 18.24, 22.55, "Sebaik-baik sahur", "Ialah Kurma", "bagi orang beriman"),
  title("t-hadis", 22.70, 26.8, "Hadis riwayat", "Abu Daud", "No. 2345"),
  feat("f-biji", 27.06, 29.8, "uhud3", "Beberapa biji", "tidak perlu memasak", 76),
  photo("p-air", 29.9, 31.48, "airsuam", "…dan seteguk air", "30% 50%"),
  title("t-tahun", 31.65, 34.65, "Tahun ini", "Jangan Terlepas", "sahur anda"),
  title("t-katil", 34.82, 36.5, "Sediakan kurma", "Di Tepi Katil", "sebelum tidur"),
  title("t-produk", 36.65, 39.95, "Uhud Food", "Ajwa Mix 1 kg", "Asli dan Berpatutan!"),
  {"id": "cta", "kind": "cta", "in": C(40.09), "buttonAt": C(40.39), "pulseAt": C(41.6),
   "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"}]
wh = lambda t, v=.2: {"file": "whoosh.mp3", "at": t, "lead": .13, "dur": .57, "vol": v}
pop = lambda t, v=.3: {"file": "pop.mp3", "at": t, "lead": .1, "dur": .72, "vol": v}
bass = lambda t, v=.3: {"file": "impact-bass-1.mp3", "at": t, "lead": .04, "dur": 2.1, "vol": v}
E["sfx"] = [{**wh(0, .25), "lead": 0}, bass(0.3), *[bass(fr(HOOK + k), .22) for k in (0.0, 0.6, 1.2)], bass(C(14.56), .45)]
E["sfx"] += [wh(c) for c in cues[:-1]]
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("photo", "feature")]
E["sfx"] += [{"file": "sparkle.mp3", "at": C(x), "dur": 1.8, "vol": .25} for x in (15.5, 36.8)]
E["sfx"] += [pop(n["at"]) for c in E["cards"] for n in c.get("nodes", [])]
E["sfx"] += [pop(C(40.39), .35), bass(C(41.6), .35)]
E["tail"] = {"src": "v9", "in": 68.4, "dur": 2.2}
json.dump(E, open(P, "w"), ensure_ascii=False, indent=1)
print(f"hook {HOOK}s, voice ends {END}s"); print([(round(c, 2), s) for c, (_, s, _i) in zip(cues, SHOTS)])
