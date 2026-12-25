#!/usr/bin/env python3
"""Write edit.json for this film: theme, grade, cut list, hook, shots, cards and SFX.
The voice-over (c1) has a black picture, so every second is covered by a full-frame shot,
anchored at voice-over times; each shot holds until the next one starts.
    python3 tools/plan.py && python3 tools/cut.py && python3 tools/build.py     (from the project root)"""
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(P)
K = json.load(open("../kipas-goojodoq/edit.json"))
CLIPS = ["c1"] + [f"a{i}" for i in range(1, 15)]
STILLS = [f"s_{k}" for k in ("meja", "timbun", "lama", "selesa", "kuat", "sangkut")]  # photos, slow zoom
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
  "clips": [{"src": "s_meja", "in": 0, "out": .7}, {"src": "s_timbun", "in": 1, "out": 1.7}, {"src": "a9", "in": 9.0, "out": 9.7}],
  "lines": [{"text": "HUJUNG TAHUN", "style": "kicker", "y": 600, "in": .02, "out": 1.4},
            {"text": "meja bersepah?", "style": "question", "y": 680, "in": .1, "out": 1.4},
            {"text": "MASA KEMAS!", "style": "slam", "y": 600, "in": 1.4, "out": 2.1}]}

# (voice time the shot starts at; source; source in)
SHOTS = [(None, "s_meja", 1.5), (4.18, "s_lama", 0), (7.50, "s_selesa", 0), (8.98, "s_kuat", 0), (10.20, "s_sangkut", 0),
  (12.63, "a11", 2.0), (15.23, "a1", 22.0), (16.32, "a2", 9.0), (18.13, "a2", 37.0), (19.51, "a10", 34.0),
  (20.61, "a8", 18.0), (23.75, "a10", 24.0), (26.3, "a6", 12.0), (28.2, "a5", 3.0), (30.06, "a9", 10.0),
  (32.17, "a8", 8.0), (34.17, "a14", 2.0), (35.79, "a3", 6.0), (36.3, "a2", 31.0), (38.69, "a10", 3.0),
  (40.0, "a1", 12.0), (43.03, "a11", 6.0)]
starts = [2.1] + [film(x) for x, _, _ in SHOTS[1:]] + [END]
E["overlays"] = [{"mode": "full", "src": s, "in": i, "dur": fr(starts[k + 1] - starts[k]), "at": starts[k]} for k, (_, s, i) in enumerate(SHOTS)]
E["tail"] = {"src": "a5", "in": 4.0, "dur": 2.4}

def title(id, a, b, k, t, s, y=330): return {"id": id, "kind": "title", "in": film(a), "out": film(b), "kicker": k, "title": t, "sub": s, "y": y}
def feat(id, a, b, img, stat, lbl, pos, size=118): return {"id": id, "kind": "feature", "in": film(a), "out": film(b), "image": f"assets/images/{img}.jpg", "stat": stat, "label": lbl, "pos": pos, "statSize": size}
def photo(id, a, b, img, tag, pos="50% 50%"): return {"id": id, "kind": "photo", "in": film(a), "out": film(b), "image": f"assets/images/{img}.jpg", "tag": tag, "pos": pos}
E["cards"] = [
  title("t-lama", 4.25, 6.95, "Tapi…", "Mouse lama?", "masih dipakai juga"),
  title("t-selesa", 7.50, 8.85, "Klik dah", "Tak selesa!", "setiap hari"),
  title("t-kuat", 8.98, 10.05, "bunyinya kuat", "KLIK! KLIK!", "bising!", 420),
  photo("p-sangkut", 10.20, 12.2, "sangkut", "Tersangkut!", "50% 40%"),
  title("t-tukar", 12.63, 14.85, "Tahun baru", "Tukar baru", "sebelum masuk 2027"),
  title("title-main", 15.23, 17.8, "Cuba guna", "GOOJODOQ", "Wireless Mouse"),
  feat("f-click", 19.51, 23.4, "p-click", "Klik senyap", "tak ganggu sesiapa waktu malam", "40% 30%", 100),
  feat("f-92g", 23.80, 26.0, "p-92g", "92 g", "ringan sahaja", "60% 75%"),
  title("t-led", 26.3, 29.7, "Lampu LED", "Tukar warna", "di sekeliling mouse"),
  title("t-segar", 30.06, 32.0, "Meja pun nampak", "Lebih segar!", "kemas & moden"),
  feat("f-wide", 32.3, 36.1, "p-wide", "1 mouse", "laptop · PC · tablet · telefon", "50% 50%"),
  feat("f-tv", 36.3, 38.4, "p-tv", "Smart TV", "yang ada Bluetooth", "50% 35%", 104),
  title("t-cas", 38.69, 42.5, "Boleh dicas semula", "Cas!", "kabel ada dalam kotak"),
  {"id": "cta", "kind": "cta", "in": film(43.03), "buttonAt": film(44.0), "pulseAt": film(45.0), "kicker": "Nak cuba?",
   "title": "GOOJODOQ", "by": "Wireless Mouse", "button": "Tekan beg kuning"}]

W = lambda t: {"file": "whoosh.mp3", "at": film(t), "lead": .13, "dur": .57, "vol": .25}
POP = lambda t, v=.3: {"file": "pop.mp3", "at": film(t), "lead": .1, "dur": .72, "vol": v}
HIT = lambda at: {"file": "impact-bass-1.mp3", "at": at, "lead": .04, "dur": 2.1, "vol": .3}
SPK = lambda t: {"file": "sparkle.mp3", "at": film(t), "dur": 1.8, "vol": .25}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": .57, "vol": .25}, HIT(1.4),
  POP(4.25), POP(7.50), POP(9.0, .4), POP(9.45, .4), POP(10.20), W(12.63), HIT(film(15.23)), SPK(15.4), W(18.13),
  POP(19.51), POP(23.80), SPK(26.3), W(30.06), POP(32.3), POP(36.3), W(38.69), W(40.0), W(43.03), POP(44.0)]
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print(f"edit.json: voice {END:.2f}s, film {END + E['tail']['dur']:.2f}s, {len(SHOTS)} shots")
