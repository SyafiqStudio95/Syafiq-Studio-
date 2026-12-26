#!/usr/bin/env python3
"""Write edit.json for this film: theme, grade, cut list, hook, shots, cards and SFX.
The voice-over (c1) has a black picture, so every second is covered by a full-frame shot,
anchored at voice-over times; each shot holds until the next one starts.
    python3 tools/plan.py && python3 tools/cut.py && python3 tools/build.py     (from the project root)"""
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(P)
K = json.load(open("../kipas-goojodoq/edit.json"))
CLIPS = ["c1"] + [f"a{i}" for i in range(1, 15)]
STILLS = [f"s_{k}" for k in ("pelajar", "buku", "nota", "lama", "timbun", "kumpulan")]  # photos, slow zoom
E = {"sources": {s: f"assets/video/{s}.mp4" for s in CLIPS + STILLS}, "theme": K["theme"], "edl": [],
     "grade": {"note": "Silver mouse on a cyan backdrop: teal-amber LUT calms the cyan, dark laptop shots lifted.",
               "base": K["grade"]["base"], "exposure": {s: 0 for s in CLIPS + STILLS} | {"a7": .15, "a8": .15, "a14": .15},
               "bakedLut": "grading/teal-amber.cube"}}
E["theme"]["tokens"]["--gold"] = "#5ff0ff"
json.dump(E, open("edit.json", "w"))
subprocess.run(["python3", "../toolkit/make_edl.py", "."], check=True)
E = json.load(open("edit.json"))

fr = lambda t: round(round(t * 30) / 30, 4)
segs, t = [], 0.0
for s in E["edl"]:
    segs.append((s["in"], s["out"], t)); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
END = t
def film(x):
    for a, b, f in segs:
        if x <= b: return fr(f + max(0, x - a))

E["hook"] = {"overVoice": True,
  "clips": [{"src": "s_pelajar", "in": 0, "out": .9}, {"src": "s_nota", "in": 1, "out": 1.9},
            {"src": "a8", "in": 17.0, "out": 17.9}, {"src": "a9", "in": 9.0, "out": 9.9}],
  "lines": [{"text": "SESI SEKOLAH", "style": "kicker", "y": 600, "in": .02, "out": 2.2},
            {"text": "& semester baharu", "style": "question", "y": 680, "in": .5, "out": 2.2},
            {"text": "HAMPIR TIBA!", "style": "slam", "y": 600, "in": 2.25, "out": 3.6}]}
HOOK = 3.6

# (voice time the shot starts at; source; source in)
SHOTS = [(None, "s_kumpulan", 0), (6.48, "s_buku", 0), (8.77, "s_lama", 0), (11.60, "s_nota", 2.0), (13.86, "s_timbun", 0),
  (16.18, "a1", 22.0), (17.89, "a2", 9.0), (19.44, "a2", 37.0), (20.77, "a8", 10.5),
  (24.38, "a10", 34.0), (25.75, "a10", 26.8), (28.80, "a10", 18.0), (31.48, "a6", 2.0), (32.65, "a6", 11.0), (34.55, "a5", 3.0),
  (36.21, "a9", 10.0), (37.10, "a8", 14.5), (39.08, "a14", 1.2), (39.98, "a3", 6.0), (41.00, "a2", 31.0),
  (43.71, "a10", 3.0), (45.10, "a1", 11.5), (47.95, "a11", 6.0)]
starts = [HOOK] + [film(x) for x, _, _ in SHOTS[1:]] + [END]
E["overlays"] = [{"mode": "full", "src": s, "in": i, "dur": fr(starts[k + 1] - starts[k]), "at": starts[k]} for k, (_, s, i) in enumerate(SHOTS)]
E["tail"] = {"src": "a5", "in": 4.0, "dur": 2.4}

def title(id, a, b, k, t, s, y=330): return {"id": id, "kind": "title", "in": film(a), "out": film(b), "kicker": k, "title": t, "sub": s, "y": y}
def feat(id, a, b, img, stat, lbl, pos, size=118): return {"id": id, "kind": "feature", "in": film(a), "out": film(b), "image": f"assets/images/{img}.jpg", "stat": stat, "label": lbl, "pos": pos, "statSize": size}
def photo(id, a, b, img, tag, pos="50% 50%"): return {"id": id, "kind": "photo", "in": film(a), "out": film(b), "image": f"assets/images/{img}.jpg", "tag": tag, "pos": pos}
E["cards"] = [
  photo("p-sedia", 4.1, 6.05, "kumpulan", "Dah bersedia?", "35% 50%"),
  title("t-baharu", 6.48, 8.55, "Beg baharu", "Buku baharu", "semua dah siap…", 330),
  title("t-lama", 8.85, 11.4, "Tapi peralatan", "Masih lama!", "belum bertukar"),
  title("t-susah", 13.86, 15.8, "buat tugasan & nota", "Susahnya!", "baru terasa…"),
  title("title-main", 16.18, 17.7, "Cuba sediakan", "GOOJODOQ", "Wireless Mouse"),
  title("t-bt", 17.95, 20.35, "Sambung melalui", "Bluetooth", "terus boleh guna"),
  title("t-cepat", 20.9, 24.15, "Mudah dikawal", "Cepat siap!", "kerja & tugasan"),
  feat("f-click", 24.38, 28.5, "p-click", "Klik senyap", "tak ganggu orang lain waktu malam", "40% 30%", 100),
  feat("f-92g", 28.9, 31.0, "p-92g", "92 g", "ringan sahaja", "60% 75%"),
  feat("f-beg", 31.1, 32.6, "p-beg", "Ringan", "dalam beg", "50% 60%", 104),
  title("t-led", 32.75, 36.1, "Lampu LED", "Tukar warna", "di sekeliling mouse"),
  feat("f-wide", 37.15, 40.9, "p-wide", "1 mouse", "laptop · PC · tablet · telefon", "50% 50%"),
  feat("f-tv", 41.05, 43.35, "p-tv", "Smart TV", "yang ada Bluetooth", "50% 35%", 104),
  title("t-cas", 43.71, 47.6, "Boleh dicas semula", "Cas!", "kabel ada dalam kotak"),
  {"id": "cta", "kind": "cta", "in": film(47.95), "buttonAt": film(48.9), "pulseAt": film(49.8), "kicker": "Nak cuba?",
   "title": "GOOJODOQ", "by": "Wireless Mouse", "button": "Tekan beg kuning"}]

W = lambda t: {"file": "whoosh.mp3", "at": film(t), "lead": .13, "dur": .57, "vol": .25}
POP = lambda t, v=.3: {"file": "pop.mp3", "at": film(t), "lead": .1, "dur": .72, "vol": v}
HIT = lambda at: {"file": "impact-bass-1.mp3", "at": at, "lead": .04, "dur": 2.1, "vol": .3}
SPK = lambda t: {"file": "sparkle.mp3", "at": film(t), "dur": 1.8, "vol": .25}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": .57, "vol": .25}, HIT(2.25),
  POP(4.1), W(6.48), POP(8.85), W(11.6), HIT(film(13.86)), HIT(film(16.18)), SPK(16.4), W(17.89), W(20.77),
  POP(24.38), POP(28.9), POP(31.1), SPK(32.75), W(36.21), POP(37.15), POP(41.05), W(43.71), W(45.10), W(47.95), POP(48.9)]
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print(f"edit.json: voice {END:.2f}s, film {END + E['tail']['dur']:.2f}s, {len(SHOTS)} shots")
