#!/usr/bin/env python3
"""Shot, card and SFX plan for this film: writes edit.json (then run toolkit/make_edl.py order below).
   python3 tools/plan.py && python3 tools/cut.py && python3 tools/build.py     (from the project root)"""
import json, os, subprocess
K = json.load(open("../kipas-goojodoq/edit.json"))
E = {"sources": {"c1": "assets/video/c1.mp4", **{f"b{i}": f"assets/video/b{i}.mp4" for i in range(2, 19)},
                 **{f"s_{k}": f"assets/video/s_{k}.mp4" for k in ("susah", "padam", "kursor", "klik", "lama")}},  # still photos, full frame
     "theme": K["theme"], "grade": K["grade"], "edl": []}
E["theme"]["tokens"]["--gold"] = "#5ff0ff"
E["grade"]["note"] = "Silver mouse on a cyan desk: teal-amber LUT calms the cyan; dark laptop shots lifted."
E["grade"]["exposure"] = {"c1": 0, **{f"b{i}": 0 for i in range(2, 19)}, "b10": .15, "b11": .15, "b12": .15, "b4": .08, "b14": .08, **{k: 0 for k in E["sources"] if k[0] == "s"}}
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
c = lambda x: ["c1", x]

E["hook"] = {"overVoice": True,
  "clips": [{"src": "b13", "in": 4.6, "out": 5.3}, {"src": "b9", "in": 10.4, "out": 11.1}, {"src": "b11", "in": 26.4, "out": 27.1}],
  "lines": [{"text": "TAHUN BARU", "style": "kicker", "y": 600, "in": .05, "out": 1.45},
            {"text": "tak lama lagi…", "style": "question", "y": 680, "in": .12, "out": 1.45},
            {"text": "AZAM 2027?", "style": "slam", "y": 600, "in": 1.45, "out": 2.1}]}

# (voice time the shot starts at, or film seconds; source; source in) - each shot holds until the next
SHOTS = [(None, "b11", 9.0), (6.0, "b9", 6.0), (7.4, "s_susah", 0), (10.2, "s_padam", 0), (12.46, "s_kursor", 0),
  (13.66, "s_klik", 0), (15.0, "s_lama", 0), (16.5, "b17", 1.6), (19.88, "b5", 9.4), (21.4, "b5", 31.6),
  (22.68, "b12", 1.2), (23.92, "b11", 17.6), (25.38, "b16", 33.0), (29.72, "b2", 21.6), (31.98, "b14", .3),
  (33.18, "b13", 9.2), (35.0, "b8", 3.0), (36.74, "b9", .4), (37.58, "b11", 0.4), (39.6, "b6", 7.6),
  (41.82, "b5", 38.8), (44.22, "b16", 4.4), (45.43, "b2", 11.4), (48.32, "b18", 4.6)]
starts = [2.1] + [film(x) for x, _, _ in SHOTS[1:]] + [END]
E["overlays"] = [{"mode": "full", "src": s, "in": i, "dur": fr(starts[k + 1] - starts[k]), "at": starts[k]} for k, (_, s, i) in enumerate(SHOTS)]
E["tail"] = {"src": "b13", "in": 11.4, "dur": 2.4}

def title(id, a, b, k, t, s, y=330): return {"id": id, "kind": "title", "in": film(a), "out": film(b), "kicker": k, "title": t, "sub": s, "y": y}
def feat(id, a, b, img, stat, lbl, pos, size=118): return {"id": id, "kind": "feature", "in": film(a), "out": film(b), "image": f"assets/images/{img}.jpg", "stat": stat, "label": lbl, "pos": pos, "statSize": size}
def photo(id, a, b, img, tag, pos="50% 50%"): return {"id": id, "kind": "photo", "in": film(a), "out": film(b), "image": f"assets/images/{img}.jpg", "tag": tag, "pos": pos}
E["cards"] = [
  {**photo("p-azam", 3.1, 5.72, "azam", "Kerja lebih lancar"), "tagStyle": ' style="background:#0a7d5a"'},
  photo("p-susah", 7.5, 10.15, "susah", "Menyusahkan!", "60% 40%"),
  title("t-padam", 10.2, 12.1, "Alatan menyusahkan", "Semangat padam", "kerja pun tertangguh", 380),
  photo("p-kursor", 12.46, 13.6, "kursor", "Kursor lambat!"),
  photo("p-klik", 13.66, 14.9, "klik", "Klik tersasar!"),
  photo("p-lama", 15.0, 16.45, "lama", "Kerja jadi lama!"),
  title("title-main", 17.0, 19.56, "Mulakan tahun baru", "GOOJODOQ", "Wireless Mouse"),
  title("t-tenang", 23.92, 25.3, "Kerja lebih mudah", "Hati tenang", "lebih lancar"),
  feat("f-click", 25.38, 29.5, "p-click", "Klik senyap", "tak ganggu orang lain waktu malam", "40% 30%", 100),
  feat("f-92g", 29.72, 31.84, "p-92g", "92 g", "ringan sahaja", "60% 75%"),
  title("t-led", 33.3, 36.6, "Lampu LED", "Tukar warna", "cantik di atas meja"),
  feat("f-wide", 39.6, 41.78, "p-wide", "1 mouse", "laptop · tablet · telefon", "50% 50%"),
  feat("f-tv", 41.82, 43.86, "p-tv", "Smart TV", "yang ada Bluetooth", "50% 35%", 104),
  title("t-cas", 44.22, 47.3, "Tak perlu beli bateri", "Boleh dicas", "kabel ada dalam kotak"),
  {"id": "cta", "kind": "cta", "in": film(48.32), "buttonAt": film(49.3), "pulseAt": film(49.95),
   "kicker": "Nak cuba?", "title": "GOOJODOQ", "by": "Wireless Mouse", "button": "Tekan beg kuning"}]

def fx(f, x, vol=None):
    d = {"whoosh": (.13, .57, .25), "pop": (.1, .72, .3), "impact-bass-1": (.04, 2.1, .3), "sparkle": (0, 1.8, .25)}[f]
    return {"file": f + ".mp3", "at": x if isinstance(x, float) and x < 0 else film(x), "lead": d[0], "dur": d[1], "vol": vol or d[2]}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": .57, "vol": .25},
            {"file": "impact-bass-1.mp3", "at": 1.45, "lead": .04, "dur": 2.1, "vol": .3}] + [fx(f, x) for f, x in [
  ("pop", 3.1), ("whoosh", 6.0), ("pop", 7.5), ("whoosh", 10.2), ("whoosh", 12.46), ("whoosh", 13.66), ("pop", 15.0),
  ("whoosh", 16.5), ("impact-bass-1", 17.0), ("sparkle", 17.1), ("whoosh", 19.88), ("pop", 21.4), ("whoosh", 22.68), ("pop", 25.38), ("pop", 29.72),
  ("whoosh", 31.98), ("sparkle", 33.3), ("pop", 36.74), ("whoosh", 37.58), ("pop", 39.6), ("pop", 41.82), ("whoosh", 44.22),
  ("whoosh", 45.43), ("whoosh", 48.32), ("pop", 49.3)]]
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print("film", END + 2.4); [print(f"{a:6.2f} {b - a:5.2f} {s} {i}") for a, b, (_, s, i) in zip(starts, starts[1:], SHOTS)]
