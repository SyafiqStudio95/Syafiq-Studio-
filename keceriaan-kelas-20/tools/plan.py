#!/usr/bin/env python3
"""Fill hook, overlays, cards and sfx of edit.json from the EDL (run after toolkit/make_edl.py)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(R, "edit.json")
E = json.load(open(F, encoding="utf8"))
S = E["edl"]
assert len(S) == 19, len(S)
fr = lambda t: round(t * 30) / 30
dur = lambda i, j: sum(fr(s["out"]) - fr(s["in"]) for s in S[i:j + 1])
at = lambda i: ["c1", S[i]["in"]]
end = lambda i: ["c1", round(S[i]["out"] - 0.02, 2)]
img = "assets/images/"

h = round(dur(0, 1), 4)                          # hook = the first sentence
T = lambda x: round(dur(0, 0) + x - S[1]["in"], 2)   # voice time inside the second cut -> film time
cut = round(T(3.44) * 30) / 30                    # "...| pada hari pertama sekolah nanti"
E["hook"] = {"overVoice": True,
  "clips": [{"src": "a9", "in": 0.0, "out": round(cut, 4)}, {"src": "a8", "in": 0.2, "out": round(.2 + h - cut, 4)}],
  "lines": [
    {"text": "Bayangkan", "style": "slam", "y": 420, "in": 0.03, "out": round(cut, 2)},
    {"text": "wajah murid ini", "style": "sub", "y": 580, "in": T(2.3), "out": round(cut, 2)},
    {"text": "hari pertama", "style": "sub", "y": 470, "in": round(cut + .05, 2), "out": round(h, 2)},
    {"text": "Sekolah", "style": "slam", "y": 560, "in": T(4.1), "out": round(h, 2)}]}

# (first cut, last cut, footage, in-point)
OV = [(2, 3, "a10", 0.0), (4, 4, "a12", 0.0), (5, 5, "a1", 4.6), (6, 6, "a11", 0.0), (7, 7, "a7", 2.4), (8, 8, "a6", 2.3),
      (9, 10, "a2", 0.3), (11, 11, "a2", 2.6), (12, 13, "a6", 0.0), (14, 14, "a1", 0.6), (15, 15, "a6", 3.0), (16, 16, "a1", 2.2),
      (17, 18, "a13", 0.0)]
E["overlays"] = [{"mode": "full", "src": s, "in": t, "dur": round(dur(i, j), 4), "at": at(i)} for i, j, s, t in OV]
E["tail"] = {"src": "a6", "in": 0.3, "dur": 2.4}

MER = 45.0   # "Meroket"
E["cards"] = [
  {"id": "t-masa", "kind": "title", "in": at(7), "out": end(7), "kicker": "Jangan risau", "title": "Masih Sempat!", "sub": "sebelum sekolah buka", "y": 380},
  {"id": "title-main", "kind": "title", "in": at(8), "out": end(8), "kicker": "Baru", "title": "Set Keceriaan Kelas", "sub": "edisi 2027", "y": 330},
  {"id": "f-design", "kind": "feature", "in": at(9), "out": end(10), "image": img + "pilihan43.jpg", "pos": "0% 0%", "stat": "43 design", "statSize": 104, "label": "ready stock"},
  {"id": "f-kalis", "kind": "feature", "in": at(11), "out": end(11), "image": img + "garden-pintu.jpg", "pos": "50% 50%", "stat": "Kalis air", "statSize": 104, "label": "tebal & tahan lasak"},
  {"id": "f-yuran", "kind": "feature", "in": at(13), "out": end(13), "image": img + "cikgu-murid.jpg", "pos": "50% 50%", "stat": "RM2–3", "label": "kutip yuran pun boleh"},
  {"id": "p-tanggung", "kind": "photo", "in": at(14), "out": end(14), "image": img + "murid-aktif.jpg", "pos": "50% 50%", "tag": "Lebih bertanggungjawab"},
  {"id": "t-klik", "kind": "title", "in": at(15), "out": end(15), "kicker": "Jom, Cikgu", "title": "Klik Beg Kuning", "sub": "", "y": 380},
  {"id": "t-troli", "kind": "title", "in": at(16), "out": end(16), "kicker": "Belum pasti?", "title": "Letak Dalam Troli", "sub": "beli bila dah sedia", "y": 380},
  {"id": "cta", "kind": "cta", "in": at(17), "buttonAt": ["c1", 43.4], "pulseAt": ["c1", MER], "kicker": "Keceriaan Kelas 2027", "title": "Kelas Ceria!", "by": "murid teruja · cikgu meroket", "button": "Klik beg kuning"},
]
wh = lambda a, v=.25: {"file": "whoosh.mp3", "at": a, "lead": .13, "dur": .57, "vol": v}
pop = lambda a, v=.3: {"file": "pop.mp3", "at": a, "lead": .1, "dur": .72, "vol": v}
boom = lambda a, v: {"file": "impact-bass-1.mp3", "at": a, "lead": .04, "dur": 2.1, "vol": v}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": .57, "vol": .22}, pop(.1), wh(round(cut, 2)), pop(T(4.1))]
E["sfx"] += [wh(at(i)) for i in (2, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17)]
E["sfx"] += [pop(["c1", 8.5], .22), pop(["c1", 8.88], .22), pop(["c1", 9.26], .22)]   # the three question marks
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("feature", "photo")]
E["sfx"] += [{"file": "sparkle.mp3", "at": ["c1", 20.2], "dur": 1.8, "vol": .3}, boom(at(5), .3), boom(at(8), .3), pop(["c1", 43.4], .35), boom(["c1", MER], .32)]
json.dump(E, open(F, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"hook {h:.2f}s; film {dur(0, len(S) - 1) + 2.4:.2f}s")
lim = {"a1": 7.36, "a2": 5.5, "a3": 7.83, "a4": 16.96, "a5": 9.2, "a6": 4.7, "a7": 8.33, "a8": 5.66, "a9": 3.2, "a10": 5.6, "a11": 2.6, "a12": 3.2, "a13": 4.6}
for o in E["overlays"] + [E["tail"]]: assert o["in"] + o["dur"] <= lim[o["src"]], o
for c in E["hook"]["clips"]: assert c["out"] <= lim[c["src"]], c
