#!/usr/bin/env python3
"""Fill hook / overlays / cards / sfx / tail of edit.json for Set Keceriaan Kelas 2027 (VO Video 19).
All anchors are VO (c1) source times; overlay durations are computed in film time."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json"); E = json.load(open(P, encoding="utf8"))
segs, t = [], 0.0
for s in E["edl"]:
    d = s["out"] - s["in"]; segs.append((s["in"], s["out"], t)); t += d
END = t
def film(st):
    for a, b, f in segs:
        if a - 1e-6 <= st <= b + 1e-6: return f + st - a
    return min(f for a, b, f in segs if a > st)
C = lambda x: ["c1", x]

E["hook"] = {"overVoice": True,
  "clips": [{"src": "a8", "in": 0.5, "out": 1.2}, {"src": "a7", "in": 1.0, "out": 1.7}, {"src": "a1", "in": 1.5, "out": 2.2}],
  "lines": [{"text": "CUTI SEKOLAH", "style": "kicker", "y": 600, "in": 0.05, "out": 2.1},
            {"text": "hiasan kelas dah beli?", "style": "question", "y": 680, "in": 0.15, "out": 2.1}]}

# full-screen b-roll over the voice: (VO anchor, clip, clip in)
ov = [(2.8, "a7", 0.0), (8.53, "a8", 0.0), (11.73, "a6", 0.0), (13.61, "a1", 2.4), (16.08, "a4", 0.0),
      (21.0, "a1", 4.6), (22.1, "a2", 1.2), (23.15, "a4", 6.0), (25.25, "a3", 1.0), (26.3, "a5", 0.5),
      (27.2, "a5", 5.0), (29.25, "a2", 2.6), (32.59, "a4", 9.0), (36.65, "a3", 3.0), (38.45, "a5", 1.6)]
E["overlays"] = []
for i, (s, src, cin) in enumerate(ov):
    nxt = film(ov[i + 1][0]) if i + 1 < len(ov) else END
    E["overlays"].append({"mode": "full", "src": src, "in": cin, "dur": round(nxt - film(s), 2), "at": C(s)})
E["tail"] = {"src": "a6", "in": 2.6, "dur": 1.8}

E["cards"] = [
 {"id": "p-cuti", "kind": "photo", "image": "assets/images/cikgu.jpg", "pos": "50% 40%", "tag": "Cuti… lega!", "in": C(2.85), "out": C(6.3)},
 {"id": "t-alamak", "kind": "title", "kicker": "Tiba-tiba…", "title": "Alamak!", "sub": "hiasan kelas belum beli!", "y": 420, "in": C(8.53), "out": C(11.6)},
 {"id": "title-main", "kind": "title", "kicker": "Jangan panik, Cikgu", "title": "Set Keceriaan Kelas", "sub": "2027 · ready stock", "y": 330, "in": C(13.61), "out": C(16.05)},
 {"id": "f-design", "kind": "feature", "image": "assets/images/warna43.jpg", "pos": "50% 25%", "stat": "43 design", "statSize": 104, "label": "pilih tema & warna", "in": C(16.08), "out": C(18.35)},
 {"id": "f-hantar", "kind": "feature", "image": "assets/images/set.jpg", "pos": "50% 50%", "stat": "1–2 hari", "statSize": 104, "label": "ready stock, terus pos", "in": C(18.4), "out": C(20.6)},
 {"id": "f-set", "kind": "feature", "image": "assets/images/space.jpg", "pos": "50% 50%", "stat": "8 keping", "statSize": 104, "label": "lengkap satu set", "in": C(27.2), "out": C(29.2)},
 {"id": "t-kalis", "kind": "title", "kicker": "Bahan tebal · tahan lasak", "title": "Kalis Air", "sub": "PVC tarpaulin", "y": 330, "in": C(29.25), "out": C(32.3)},
 {"id": "f-yuran", "kind": "feature", "image": "assets/images/murid.jpg", "pos": "50% 40%", "stat": "RM2–3", "label": "kutip seorang, cukup!", "in": C(33.6), "out": C(36.6)},
 {"id": "p-murid", "kind": "photo", "image": "assets/images/ceria.jpg", "pos": "50% 50%", "tag": "Murid bertanggungjawab", "in": C(36.65), "out": C(38.42)},
 {"id": "cta", "kind": "cta", "kicker": "Kelas ceria", "title": "Cikgu Meroket!", "by": "Set Keceriaan Kelas 2027", "button": "Tekan beg kuning",
  "in": C(38.45), "buttonAt": C(38.9), "pulseAt": C(40.4)},
]
W = lambda at, v=0.25: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": v}
Pp = lambda at: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": 0.3}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.2}, W(C(2.8)), Pp(C(2.9)),
       {"file": "impact-bass-1.mp3", "at": C(8.55), "lead": 0.04, "dur": 2.1, "vol": 0.3},
       W(C(11.73)), {"file": "sparkle.mp3", "at": C(13.7), "dur": 1.8, "vol": 0.25},
       Pp(C(16.08)), Pp(C(18.4)), Pp(C(27.2)), Pp(C(29.25)), Pp(C(33.6)), Pp(C(36.65)),
       {"file": "sparkle.mp3", "at": C(38.5), "dur": 1.8, "vol": 0.25}]
for s, src, cin in ov[5:11]: sfx.append(W(C(s), 0.2))
for s in (32.59, 38.45): sfx.append(W(C(s)))
E["sfx"] = sfx
json.dump(E, open(P, "w"), ensure_ascii=False, indent=1)
print(f"A-roll {END:.2f}s, {len(ov)} overlays, {len(E['cards'])} cards, {len(sfx)} sfx")
