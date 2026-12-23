#!/usr/bin/env python3
"""Fill hook, overlays, cards and sfx of edit.json from the EDL (run after toolkit/make_edl.py)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(R, "edit.json")
E = json.load(open(F, encoding="utf8"))
S = E["edl"]
assert len(S) == 24, len(S)
fr = lambda t: round(t * 30) / 30
dur = lambda i, j: sum(fr(s["out"]) - fr(s["in"]) for s in S[i:j + 1])
at = lambda i: ["c1", S[i]["in"]]
end = lambda i: ["c1", round(S[i]["out"] - 0.02, 2)]
img = "assets/images/"

p0, h = round(dur(0, 0), 2), round(dur(0, 1), 2)   # hook = the first two phrases, over the illustration
E["hook"] = {"overVoice": True,
  "clips": [{"src": "a9", "in": 0.0, "out": round(dur(0, 0), 4)}, {"src": "a10", "in": 0.0, "out": round(dur(1, 1), 4)}],
  "lines": [
    {"text": "Cuti sekolah…", "style": "slam", "y": 620, "in": 0.03, "out": p0},
    {"text": "Baring di sofa,", "style": "sub", "y": 450, "in": round(p0 + .05, 2), "out": h},
    {"text": "Minum teh", "style": "slam", "y": 550, "in": round(p0 + 1.1, 2), "out": h}]}

# (first cut, last cut, footage, in-point)
OV = [(2, 2, "a9", 1.3), (3, 3, "a7", 2.4), (4, 5, "a8", 3.0), (6, 6, "a6", 3.1), (7, 7, "a1", 0.0), (8, 8, "a2", 0.5),
      (9, 9, "a3", 3.4), (10, 10, "a1", 4.6), (11, 11, "a2", 0.2), (12, 12, "a4", 5.4), (13, 13, "a4", 0.2), (14, 14, "a3", 0.3),
      (15, 15, "a5", 4.6), (16, 17, "a6", 0.0), (18, 18, "a3", 2.0), (19, 19, "a4", 12.0), (20, 20, "a1", 0.6),
      (21, 21, "a2", 2.2), (22, 23, "a1", 3.4)]
E["overlays"] = [{"mode": "full", "src": s, "in": t, "dur": round(dur(i, j), 4), "at": at(i)} for i, j, s, t in OV]
E["tail"] = {"src": "a6", "in": 0.3, "dur": 2.4}

item = lambda id, i, n, name, image=None: {"id": id, "kind": "item", "in": at(i), "out": end(i), "n": n, "name": name,
                                           **({"image": img + image} if image else {})}
BTN, MER = 38.75, 42.45   # "beg kuning", "Cikgu Meroket"
E["cards"] = [
  {"id": "p-kosong", "kind": "photo", "in": at(3), "out": end(3), "image": img + "kelas-kosong.jpg", "tag": "Eh… kelas 2027?"},
  {"id": "t-alamak", "kind": "title", "in": at(4), "out": end(5), "kicker": "Baru teringat", "title": "Alamak!", "sub": "hiasan kelas belum beli!", "y": 420},
  {"id": "t-panik", "kind": "title", "in": at(6), "out": end(6), "kicker": "Tenang…", "title": "Jangan Panik!", "sub": "masih sempat", "y": 330},
  {"id": "title-main", "kind": "title", "in": at(7), "out": end(7), "kicker": "Ready stock", "title": "Set Keceriaan Kelas", "sub": "edisi 2027", "y": 330},
  {"id": "f-design", "kind": "feature", "in": at(8), "out": end(8), "image": img + "pilihan43.jpg", "pos": "0% 0%", "stat": "43", "label": "pilihan design"},
  {"id": "f-hantar", "kind": "feature", "in": at(9), "out": end(9), "image": img + "garden-pintu.jpg", "pos": "50% 50%", "stat": "1–2 hari", "statSize": 104, "label": "ready stock, terus hantar"},
  item("i-datang", 10, 1, "Selamat Datang"), item("i-peraturan", 11, 2, "Peraturan Kelas"),
  item("i-waktu", 12, 3, "Jadual Waktu"), item("i-tugasan", 13, 4, "Jadual Tugasan"),
  item("i-organisasi", 14, 5, "Carta Organisasi"), item("i-lahir", 15, 6, "Carta Hari Lahir"),
  item("i-parking", 16, 7, "Parking Lot", "parking.jpg"), item("i-ganjaran", 17, 8, "Carta Ganjaran", "ganjaran.jpg"),
  {"id": "f-kalis", "kind": "feature", "in": at(18), "out": end(18), "image": img + "space-pintu.jpg", "pos": "50% 50%", "stat": "Kalis air", "statSize": 104, "label": "tebal & tahan lasak"},
  {"id": "f-yuran", "kind": "feature", "in": ["c1", 34.1], "out": end(19), "image": img + "cikgu-murid.jpg", "pos": "50% 50%", "stat": "RM2–3", "label": "kutip yuran pun boleh"},
  {"id": "p-tanggung", "kind": "photo", "in": at(20), "out": end(20), "image": img + "hari-pertama.jpg", "pos": "50% 50%", "tag": "Lebih bertanggungjawab"},
  {"id": "cta", "kind": "cta", "in": at(21), "buttonAt": ["c1", BTN], "pulseAt": ["c1", MER], "kicker": "Keceriaan Kelas 2027", "title": "Kelas Ceria!", "by": "murid teruja · cikgu meroket", "button": "Klik beg kuning"},
]
wh = lambda a, v=.25: {"file": "whoosh.mp3", "at": a, "lead": .13, "dur": .57, "vol": v}
pop = lambda a, v=.3: {"file": "pop.mp3", "at": a, "lead": .1, "dur": .72, "vol": v}
boom = lambda a, v: {"file": "impact-bass-1.mp3", "at": a, "lead": .04, "dur": 2.1, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": .57, "vol": .22}, pop(.1), wh(p0), pop(round(p0 + 1.1, 2))]
E["sfx"] += [wh(at(i)) for i in (2, 3, 5, 6, 7, 8, 9, 10, 18, 19, 20, 21, 22)] + [wh(at(i), .14) for i in range(11, 18)]
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("feature", "photo", "item")]
E["sfx"] += [boom(at(4), .4), boom(at(7), .3), {"file": "sparkle.mp3", "at": ["c1", 13.86], "dur": 1.8, "vol": .25}, pop(["c1", BTN], .35), boom(["c1", MER], .32)]
for s in S[10:18]:
    s["cap"] = ""   # the numbered item pills already spell these out
json.dump(E, open(F, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"hook {h:.2f}s; film {dur(0, len(S) - 1) + 2.4:.2f}s")
lim = {"a1": 7.36, "a2": 5.5, "a3": 7.83, "a4": 16.96, "a5": 9.2, "a6": 4.7, "a7": 8.33, "a8": 5.66, "a9": 5.0, "a10": 2.6}
for o in E["overlays"] + [E["tail"]]: assert o["in"] + o["dur"] <= lim[o["src"]], o
for c in E["hook"]["clips"]: assert c["out"] <= lim[c["src"]], c
