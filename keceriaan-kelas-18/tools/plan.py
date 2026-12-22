#!/usr/bin/env python3
"""Fill hook, overlays, cards and sfx of edit.json from the EDL (run after toolkit/make_edl.py)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(R, "edit.json")
E = json.load(open(F, encoding="utf8"))
S = E["edl"]
assert len(S) == 21, len(S)
fr = lambda t: round(t * 30) / 30
dur = lambda i, j: sum(fr(s["out"]) - fr(s["in"]) for s in S[i:j + 1])
at = lambda i: ["c1", S[i]["in"]]
end = lambda i: ["c1", round(S[i]["out"] - 0.02, 2)]
img = "assets/images/"

p0, h = round(dur(0, 0), 2), round(dur(0, 1), 2)   # hook = the first two phrases
E["hook"] = {"overVoice": True,
  "clips": [{"src": s, "in": i, "out": round(i + dur(0, 1) / 4, 4)} for s, i in (("a6", 3.2), ("a1", 2.6), ("a5", 1.5), ("a4", 9.0))],
  "lines": [
    {"text": "Setiap pagi,", "style": "slam", "y": 600, "in": 0.03, "out": p0},
    {"text": "Cikgu masuk kelas", "style": "slam", "y": 600, "in": round(p0 + .05, 2), "out": 2.35},
    {"text": "dengan satu", "style": "sub", "y": 540, "in": 2.4, "out": h},
    {"text": "harapan…", "style": "slam", "y": 660, "in": 3.05, "out": h}]}

# (first cut, last cut, footage, in-point)
OV = [(2, 2, "a4", 1.0), (3, 3, "a5", 5.5), (4, 4, "a1", 0.0), (5, 5, "a5", 3.0), (6, 6, "a3", 4.2),
      (7, 7, "a1", 4.6), (8, 8, "a2", 0.2), (9, 9, "a4", 5.4), (10, 10, "a4", 0.2), (11, 11, "a3", 0.3),
      (12, 12, "a5", 4.6), (13, 14, "a6", 0.3), (15, 15, "a3", 2.0), (16, 16, "a4", 12.0), (17, 17, "a5", 0.0),
      (18, 18, "a2", 2.4), (19, 20, "a1", 3.4)]
E["overlays"] = [{"mode": "full", "src": s, "in": t, "dur": round(dur(i, j), 4), "at": at(i)} for i, j, s, t in OV]
E["tail"] = {"src": "a6", "in": 0.3, "dur": 2.4}

item = lambda id, i, n, name, image=None: {"id": id, "kind": "item", "in": at(i), "out": end(i), "n": n, "name": name,
                                           **({"image": img + image} if image else {})}
GEM = 6.62   # "gembira"
BTN, MER = 39.05, 44.40   # "beg kuning", "Meroket"
E["cards"] = [
  {"id": "p-belajar", "kind": "photo", "in": at(2), "out": ["c1", GEM - .02], "image": img + "murid-aktif.jpg", "pos": "50% 45%", "tag": "Murid belajar"},
  {"id": "p-gembira", "kind": "photo", "in": ["c1", GEM], "out": end(2), "image": img + "senyum.jpg", "pos": "50% 40%", "tag": "dengan gembira!"},
  {"id": "p-ceria", "kind": "photo", "in": at(3), "out": end(3), "image": img + "kelas-cantik.jpg", "tag": "Kelas yang ceria"},
  {"id": "title-main", "kind": "title", "in": at(4), "out": end(4), "kicker": "Kenalkan", "title": "Set Keceriaan Kelas", "sub": "edisi 2027", "y": 330},
  {"id": "f-design", "kind": "feature", "in": at(5), "out": end(5), "image": img + "pilihan43.jpg", "pos": "0% 0%", "stat": "43", "label": "pilihan design"},
  {"id": "t-suasana", "kind": "title", "in": at(6), "out": end(6), "kicker": "Bantu cikgu", "title": "Suasana Lebih Ceria!", "sub": "lengkap 8 item", "y": 330},
  item("i-datang", 7, 1, "Selamat Datang"), item("i-peraturan", 8, 2, "Peraturan Kelas"),
  item("i-waktu", 9, 3, "Jadual Waktu"), item("i-tugasan", 10, 4, "Jadual Tugasan"),
  item("i-organisasi", 11, 5, "Carta Organisasi"), item("i-lahir", 12, 6, "Carta Hari Lahir"),
  item("i-parking", 13, 7, "Parking Lot", "parking-space.jpg"), item("i-ganjaran", 14, 8, "Carta Ganjaran", "ganjaran-space.jpg"),
  {"id": "f-kalis", "kind": "feature", "in": at(15), "out": end(15), "image": img + "space-pintu.jpg", "pos": "50% 50%", "stat": "Kalis air", "statSize": 104, "label": "tebal & tahan lasak"},
  {"id": "f-yuran", "kind": "feature", "in": ["c1", 30.9], "out": end(16), "image": img + "cikgu-murid.jpg", "pos": "50% 50%", "stat": "RM2–3", "label": "kutip yuran pun boleh"},
  {"id": "p-tanggung", "kind": "photo", "in": at(17), "out": end(17), "image": img + "kelas-belajar.jpg", "pos": "50% 60%", "tag": "Lebih bertanggungjawab"},
  {"id": "cta", "kind": "cta", "in": at(18), "buttonAt": ["c1", BTN], "pulseAt": ["c1", MER], "kicker": "Keceriaan Kelas 2027", "title": "Kelas Ceria!", "by": "murid teruja · cikgu meroket", "button": "Klik beg kuning"},
]
wh = lambda a, v=.25: {"file": "whoosh.mp3", "at": a, "lead": .13, "dur": .57, "vol": v}
pop = lambda a, v=.3: {"file": "pop.mp3", "at": a, "lead": .1, "dur": .72, "vol": v}
boom = lambda a, v: {"file": "impact-bass-1.mp3", "at": a, "lead": .04, "dur": 2.1, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": .57, "vol": .22}, boom(round(p0 + .1, 2), .28), wh(2.4), pop(3.05)]
E["sfx"] += [wh(at(i)) for i in (2, 3, 4, 5, 6, 7, 15, 16, 17, 18, 19)] + [wh(at(i), .14) for i in range(8, 15)]
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("feature", "photo", "item")]
E["sfx"] += [boom(at(4), .3), {"file": "sparkle.mp3", "at": ["c1", 10.86], "dur": 1.8, "vol": .25}, pop(["c1", BTN], .35), boom(["c1", MER], .32)]
for s in S[7:15]:
    s["cap"] = ""   # the numbered item pills already spell these out
json.dump(E, open(F, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"hook {h:.2f}s; film {dur(0, 20) + 2.4:.2f}s")
lim = {"a1": 7.36, "a2": 5.5, "a3": 7.83, "a4": 16.96, "a5": 9.2, "a6": 4.7}
for o in E["overlays"] + [E["tail"]]: assert o["in"] + o["dur"] <= lim[o["src"]], o
for c in E["hook"]["clips"]: assert c["out"] <= lim[c["src"]], c
