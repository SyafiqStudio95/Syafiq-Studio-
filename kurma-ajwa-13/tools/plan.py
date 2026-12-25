#!/usr/bin/env python3
"""Kurma Ajwa Video 12: writes sources/hook/overlays/cards/sfx into edit.json (run after make_edl.py).
B-roll cues are voice-over source times; each shot lasts until the next cue.
g1-g5 are slow push-ins made from the Drive photos (night jam x2, day jam, blurred table, blurred kids)."""
import json, os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "edit.json")
E = json.load(open(P, encoding="utf8"))
G = [f"g{i}" for i in range(1, 6)]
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
HOOK = C(2.27)
h = fr(HOOK / 2)
E["theme"]["tokens"]["--slam-size"] = "118px"
E["hook"] = {"overVoice": True, "clips": [{"src": "g1", "in": 0, "out": h}, {"src": "g2", "in": 0.5, "out": 0.5 + fr(HOOK - h)}],
  "lines": [{"text": "Azan", "style": "question", "y": 600, "in": 0.03, "out": HOOK - .03},
            {"text": "MAGHRIB", "style": "slam", "y": 690, "in": 0.4, "out": HOOK - .03},
            {"text": "berkumandang…", "style": "kicker", "y": 860, "in": 1.0, "out": HOOK - .03}]}
SHOTS = [(2.27, "g3", 0), (5.76, "g4", 0), (9.04, "g5", 0), (12.53, "g2", 1.2),
  (16.38, "v4", 0.6), (18.86, "v9", 45.2), (20.2, "v9", 63.0), (21.81, "v8", 5.7), (23.35, "v6", 5.6), (25.0, "v6", 26.0),
  (26.76, "v6", 0.4), (28.33, "v7", 18.4), (29.82, "v7", 5.1), (30.94, "v7", 29.7), (32.34, "v3", 16.6),
  (33.88, "g1", 1.5), (35.78, "v5", 26.0), (36.74, "v8", 0.2), (38.43, "v10", 1.6), (40.73, "v2", 2.8), (42.13, "v1", 26.2)]
cues = [C(c) for c, *_ in SHOTS] + [END]
E["overlays"] = [{"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a}
                 for (_, s, i), a, b in zip(SHOTS, cues, cues[1:])]
def title(id, a, b, k, t, s, y=330): return {"id": id, "kind": "title", "in": C(a), "out": C(b), "kicker": k, "title": t, "sub": s, "y": y}
def photo(id, a, b, img, tag, pos="50% 50%"): return {"id": id, "kind": "photo", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "tag": tag, "pos": pos}
def feat(id, a, b, img, st, l, size=104): return {"id": id, "kind": "feature", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "stat": st, "label": l, "statSize": size}
E["cards"] = [
  title("t-jem", 2.27, 5.25, "Dan anda masih", "Terperangkap", "dalam kesesakan jalan raya"),
  photo("p-rumah", 5.76, 8.55, "hidangan", "Di rumah…"),
  photo("p-tunggu", 9.04, 12.15, "tunggu", "Mereka menunggu…", "45% 40%"),
  {"id": "k-tiada", "kind": "chapter", "in": C(12.53), "out": C(16.0), "name": "Dalam kereta", "tag": "waktu berbuka dah masuk",
   "nodes": [{"label": "Tiada kuih", "at": C(12.75)}, {"label": "Tiada air", "at": C(13.7)}, {"label": "Perut kosong", "at": C(15.1)}]},
  title("t-awal", 16.38, 18.55, "Tahun ini", "Bersedia Awal", "sebelum terperangkap lagi"),
  title("t-kereta", 18.86, 21.5, "Simpan di dalam kereta", "Sebekas Kurma", "Ajwa dari Uhud Food"),
  title("t-rasul", 21.81, 28.0, "Pilihan pertama", "Rasulullah S.A.W.", "untuk berbuka puasa"),
  feat("f-manis", 28.33, 29.6, "uhud3", "Manis", "semula jadi"),
  feat("f-mudah", 29.82, 32.05, "isi", "Mudah", "ditelan, tanpa risau"),
  title("t-tenang", 32.34, 35.5, "Berbukalah dengan", "Tenang", "walau di tengah jalan raya"),
  feat("f-sederhana", 35.78, 38.2, "uhud2", "Sederhana", "bila pulang nanti", 96),
  title("t-produk", 38.43, 41.9, "Uhud Food", "Ajwa Mix 1 kg", "Asli dan Berpatutan!"),
  {"id": "cta", "kind": "cta", "in": C(42.13), "buttonAt": C(42.43), "pulseAt": C(43.65),
   "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"}]
wh = lambda t, v=.2: {"file": "whoosh.mp3", "at": t, "lead": .13, "dur": .57, "vol": v}
pop = lambda t, v=.3: {"file": "pop.mp3", "at": t, "lead": .1, "dur": .72, "vol": v}
bass = lambda t, v=.3: {"file": "impact-bass-1.mp3", "at": t, "lead": .04, "dur": 2.1, "vol": v}
E["sfx"] = [{**wh(0, .25), "lead": 0}, bass(0.4), bass(C(2.6), .25)]
E["sfx"] += [wh(c) for c in cues[:-1]]
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("photo", "feature")]
E["sfx"] += [{"file": "sparkle.mp3", "at": C(x), "dur": 1.8, "vol": .25} for x in (23.4, 38.6)]
E["sfx"] += [pop(n["at"]) for c in E["cards"] for n in c.get("nodes", [])]
E["sfx"] += [pop(C(42.43), .35), bass(C(43.65), .35)]
E["tail"] = {"src": "v9", "in": 68.4, "dur": 2.2}
json.dump(E, open(P, "w"), ensure_ascii=False, indent=1)
print(f"hook {HOOK}s, voice ends {END}s"); print([(round(c, 2), s) for c, (_, s, _i) in zip(cues, SHOTS)])
