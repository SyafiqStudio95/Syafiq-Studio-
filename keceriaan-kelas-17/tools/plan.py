#!/usr/bin/env python3
"""Fill hook, overlays, cards and sfx of edit.json from the EDL (run after toolkit/make_edl.py)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(R, "edit.json")
E = json.load(open(F, encoding="utf8"))
S = E["edl"]
assert len(S) == 20, len(S)
fr = lambda t: round(t * 30) / 30
dur = lambda i, j: sum(fr(s["out"]) - fr(s["in"]) for s in S[i:j + 1])
at = lambda i: ["c1", S[i]["in"]]
end = lambda i: ["c1", round(S[i]["out"] - 0.02, 2)]
img = "assets/images/"

E["sources"] = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 9)}}
h = dur(0, 1) / 3   # hook = the first two phrases
E["hook"] = {"overVoice": True,
  "clips": [{"src": s, "in": i, "out": round(i + h, 4)} for s, i in (("a1", 3.0), ("a5", 1.5), ("a4", 9.0))],
  "lines": [
    {"text": "BANYAKNYA", "style": "kicker", "y": 520, "in": 0.03, "out": round(dur(0, 0), 2)},
    {"text": "43 design!", "style": "slam", "y": 600, "in": 0.45, "out": round(dur(0, 0), 2)},
    {"text": "Yang mana satu", "style": "sub", "y": 540, "in": round(dur(0, 0) + .05, 2), "out": round(dur(0, 1), 2)},
    {"text": "Cikgu suka?", "style": "slam", "y": 660, "in": round(dur(0, 0) + .7, 2), "out": round(dur(0, 1), 2)}]}

# (first cut, last cut, footage, in-point)
OV = [(2, 2, "a6", 0.0), (3, 3, "a5", 3.0), (4, 4, "a1", 0.0), (5, 5, "a1", 4.6), (6, 6, "a2", 0.2),
      (7, 7, "a4", 5.4), (8, 8, "a4", 0.2), (9, 9, "a3", 0.5), (10, 10, "a5", 4.6), (11, 12, "a6", 1.0),
      (13, 13, "a3", 3.4), (14, 14, "a4", 13.0), (15, 15, "a5", 0.0), (16, 16, "a4", 2.0),
      (17, 17, "a2", 2.6), (18, 19, "a1", 3.6)]
E["overlays"] = [{"mode": "full", "src": s, "in": t, "dur": round(dur(i, j), 4), "at": at(i)} for i, j, s, t in OV]
E["tail"] = {"src": "a6", "in": 0.3, "dur": 2.4}

item = lambda id, i, n, name, y=None, image=None: {"id": id, "kind": "item", "in": at(i), "out": end(i), "n": n, "name": name,
                                                   **({"y": y} if y else {}), **({"image": img + image} if image else {})}
E["cards"] = [
  {"id": "p-ceria", "kind": "photo", "in": at(2), "out": ["c1", 4.93], "image": img + "set-garden.jpg", "tag": "Ceria · Garden"},
  {"id": "p-comel", "kind": "photo", "in": ["c1", 4.95], "out": end(2), "image": img + "set-mjw.jpg", "tag": "Comel · MJW V6"},
  {"id": "p-warna", "kind": "feature", "in": at(3), "out": end(3), "image": img + "pilihan43.jpg", "pos": "50% 30%", "stat": "Penuh warna", "statSize": 92, "label": "43 pilihan"},
  {"id": "title-main", "kind": "title", "in": at(4), "out": end(4), "kicker": "Kenalkan", "title": "Set Keceriaan Kelas", "sub": "edisi 2027", "y": 330},
  item("i-datang", 5, 1, "Selamat Datang"), item("i-peraturan", 6, 2, "Peraturan Kelas"),
  item("i-waktu", 7, 3, "Jadual Waktu"), item("i-tugasan", 8, 4, "Jadual Tugasan"),
  item("i-organisasi", 9, 5, "Carta Organisasi"), item("i-lahir", 10, 6, "Carta Hari Lahir"),
  item("i-parking", 11, 7, "Parking Lot", image="parking-space.jpg"), item("i-ganjaran", 12, 8, "Carta Ganjaran", image="ganjaran-garden.jpg"),
  {"id": "f-kalis", "kind": "feature", "in": at(13), "out": end(13), "image": img + "set-ocean.jpg", "pos": "30% 50%", "stat": "Kalis air", "statSize": 104, "label": "tebal & tahan lasak"},
  {"id": "t-troli", "kind": "title", "in": at(14), "out": end(14), "kicker": "Tak boleh pilih?", "title": "Letak Dalam Troli!", "sub": "pilih design kemudian", "y": 330},
  {"id": "f-yuran", "kind": "feature", "in": ["c1", 33.5], "out": end(15), "image": img + "cikgu-murid.jpg", "pos": "50% 50%", "stat": "RM2–3", "label": "seorang pun dah cukup"},
  {"id": "p-tanggung", "kind": "photo", "in": at(16), "out": end(16), "image": img + "murid-aktif.jpg", "pos": "50% 40%", "tag": "Lebih bertanggungjawab"},
  {"id": "cta", "kind": "cta", "in": at(17), "buttonAt": ["c1", 39.98], "pulseAt": ["c1", 43.45], "kicker": "Keceriaan Kelas 2027", "title": "Kelas Ceria!", "by": "murid teruja · cikgu meroket", "button": "Klik beg kuning"},
]
wh = lambda a, v=.25: {"file": "whoosh.mp3", "at": a, "lead": .13, "dur": .57, "vol": v}
pop = lambda a, v=.3: {"file": "pop.mp3", "at": a, "lead": .1, "dur": .72, "vol": v}
boom = lambda a, v: {"file": "impact-bass-1.mp3", "at": a, "lead": .04, "dur": 2.1, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": .57, "vol": .22}, boom(.45, .28), wh(round(dur(0, 0), 2)), pop(round(dur(0, 0) + .7, 2))]
E["sfx"] += [wh(at(i)) for i in (2, 3, 4, 5, 13, 14, 15, 16, 17, 18)] + [wh(at(i), .14) for i in (6, 7, 8, 9, 10, 11, 12)]
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("feature", "photo", "item")]
E["sfx"] += [boom(at(4), .3), {"file": "sparkle.mp3", "at": ["c1", 12.95], "dur": 1.8, "vol": .25}, pop(["c1", 39.98], .35), boom(["c1", 43.45], .32)]
for s in S[6:13]:
    s["cap"] = ""   # the numbered item pills already spell these out
json.dump(E, open(F, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"hook {dur(0,1):.2f}s; film {dur(0,19)+2.4:.2f}s")
lim = {"a1": 7.36, "a2": 5.5, "a3": 7.83, "a4": 16.96, "a5": 9.2, "a6": 4.7}
for o in E["overlays"] + [E["tail"]]: assert o["in"] + o["dur"] <= lim[o["src"]], o
