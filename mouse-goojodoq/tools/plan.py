#!/usr/bin/env python3
"""Write edit.json for the mouse ad: theme, grade, hook, cards, b-roll shot list and SFX.
The voice-over (c1) has a black picture, so every kept second is covered by a full-frame b-roll shot.
Shots are anchored at voice-over times; each runs until the next shot starts (film time).
    python3 tools/plan.py && python3 ../toolkit/make_edl.py . && python3 tools/plan.py
(the second run fills the overlay durations once edl exists)"""
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EJ = os.path.join(P, "edit.json")
E = json.load(open(EJ)) if os.path.exists(EJ) else {}
K = json.load(open(os.path.join(P, "../kipas-goojodoq/edit.json")))
SRC = ["c1", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "a9", "a10", "a11", "a12", "a13", "s1"]
E["sources"] = {s: f"assets/video/{s}.mp4" for s in SRC}
E["theme"] = json.loads(json.dumps(K["theme"]))
E["theme"]["tokens"]["--gold"] = "#5ff0ff"
E["grade"] = {
    "note": "Silver mouse on a cyan backdrop: teal-amber LUT calms the cyan, laptop clips (darker room) lifted.",
    "base": K["grade"]["base"],
    "exposure": {s: 0 for s in SRC} | {"a7": 0.15, "a8": 0.15, "s1": 0},
    "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
    "clips": [{"src": "a9", "in": 1.0, "out": 1.7}, {"src": "a2", "in": 21.0, "out": 21.7}, {"src": "a5", "in": 1.0, "out": 1.7}],
    "lines": [{"text": "PENGGUNA", "style": "kicker", "y": 560, "in": 0.05, "out": 2.3},
              {"text": "Smart TV?", "style": "question", "y": 640, "in": 0.1, "out": 2.3},
              {"text": "MESTI FAHAM!", "style": "slam", "y": 640, "in": 2.3, "out": 3.4}]}
E["tail"] = {"src": "a12", "in": 0.5, "dur": 2.4}
# (voice-over anchor, source, in-point)
SHOTS = [(2.10, "a6", 1.0), (5.80, "a4", 0.5), (8.04, "a2", 4.0), (10.62, "a2", 31.0), (13.30, "a3", 6.0),
         (15.90, "a4", 5.0), (18.60, "a1", 0.0), (20.30, "s1", 15.0), (22.40, "a2", 12.0), (24.92, "a2", 33.0),
         (28.04, "a3", 9.0), (30.14, "a8", 8.0), (32.38, "a6", 5.0), (37.52, "a10", 24.0), (42.03, "a9", 2.0),
         (43.60, "a5", 0.0), (45.46, "a8", 2.0), (47.68, "a7", 27.0), (48.18, "a2", 37.0), (51.86, "a10", 0.0),
         (54.64, "a1", 13.5), (62.08, "a11", 0.0)]
if E.get("edl"):
    import importlib.util, sys
    fr = lambda t: round(round(t * 30) / 30, 4)
    segs, t = [], 0.0
    for s in E["edl"]:
        d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
    end = t
    def film(x):
        if x <= 2.1001 and x == 2.10: return 2.1  # hook ends at 2.1 s film time
        for a, b, st in segs:
            if a - 1e-6 <= x <= b + 1e-6: return fr(st + x - a)
        return min(st for a, b, st in segs if a > x)
    ov = []
    for i, (at, src, cin) in enumerate(SHOTS):
        f0 = film(at); f1 = film(SHOTS[i + 1][0]) if i + 1 < len(SHOTS) else end
        ov.append({"mode": "full", "src": src, "in": cin, "dur": round(f1 - f0, 2), "at": f0})
    E["overlays"] = ov
C = lambda t: ["c1", t]
E["cards"] = [
    {"id": "p-masa", "kind": "photo", "in": C(5.80), "out": C(7.84), "image": "assets/images/stress.jpg", "pos": "50% 40%", "tag": "Makan masa!"},
    {"id": "t-remote", "kind": "title", "in": C(8.04), "out": C(10.3), "kicker": "Remote biasanya", "title": "Lambat!", "sub": "bila nak menaip", "y": 420},
    {"id": "t-huruf", "kind": "title", "in": C(10.62), "out": C(15.86), "kicker": "kiri · kanan · atas", "title": "Huruf demi huruf", "sub": "nak cari satu tajuk…", "y": 420},
    {"id": "t-ulang", "kind": "title", "in": C(15.9), "out": C(18.5), "kicker": "Tersilap?", "title": "Ulang semula!", "sub": "buang masa…", "y": 420},
    {"id": "title-main", "kind": "title", "in": C(18.6), "out": C(20.2), "kicker": "Cuba guna", "title": "GOOJODOQ", "sub": "Wireless Mouse", "y": 330},
    {"id": "f-tv", "kind": "feature", "in": C(22.4), "out": C(24.7), "image": "assets/images/p-tv.jpg", "pos": "50% 35%", "stat": "Smart TV", "statSize": 104, "label": "sambung terus melalui Bluetooth"},
    {"id": "t-cepat", "kind": "title", "in": C(30.14), "out": C(32.0), "kicker": "Klik terus di skrin", "title": "Cepat!", "sub": "jauh lebih mudah", "y": 330},
    {"id": "f-click", "kind": "feature", "in": C(32.38), "out": C(36.3), "image": "assets/images/p-click.jpg", "pos": "40% 30%", "stat": "Klik senyap", "statSize": 100, "label": "tak ganggu orang lain waktu malam"},
    {"id": "f-92g", "kind": "feature", "in": C(37.52), "out": C(39.3), "image": "assets/images/p-92g.jpg", "pos": "60% 75%", "stat": "92 g", "label": "ringan & nipis"},
    {"id": "t-led", "kind": "title", "in": C(42.1), "out": C(44.98), "kicker": "Lampu LED", "title": "Tukar warna", "sub": "sentiasa bertukar warna", "y": 330},
    {"id": "f-wide", "kind": "feature", "in": C(45.46), "out": C(47.6), "image": "assets/images/p-wide.jpg", "pos": "50% 50%", "stat": "1 mouse", "label": "laptop · komputer · tablet · telefon"},
    {"id": "t-cas", "kind": "title", "in": C(51.86), "out": C(56.9), "kicker": "Boleh dicas semula", "title": "Cas!", "sub": "kabel ada dalam kotak", "y": 330},
    {"id": "cta", "kind": "cta", "in": C(62.08), "buttonAt": C(65.26), "pulseAt": C(66.4), "kicker": "Tonton lebih mudah", "title": "GOOJODOQ", "by": "Wireless Mouse", "button": "Tekan beg kuning"}]
W = lambda t: {"file": "whoosh.mp3", "at": C(t), "lead": 0.13, "dur": 0.57, "vol": 0.25}
POP = lambda t: {"file": "pop.mp3", "at": C(t), "lead": 0.1, "dur": 0.72, "vol": 0.3}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
            {"file": "impact-bass-1.mp3", "at": 2.3, "lead": 0.04, "dur": 2.1, "vol": 0.3},
            POP(5.80), W(8.04), W(10.62), POP(15.9),
            {"file": "impact-bass-1.mp3", "at": C(18.6), "lead": 0.04, "dur": 2.1, "vol": 0.3},
            {"file": "sparkle.mp3", "at": C(18.7), "dur": 1.8, "vol": 0.25},
            W(20.30), POP(22.4), W(24.92), W(30.14), POP(32.38), POP(37.52),
            {"file": "sparkle.mp3", "at": C(42.1), "dur": 1.8, "vol": 0.25},
            POP(45.46), W(47.68), W(51.86), W(54.64), W(62.08), POP(65.26)]
json.dump(E, open(EJ, "w"), ensure_ascii=False, indent=1)
print("edit.json written", "with overlays" if E.get("overlays") else "(run make_edl, then this again)")
