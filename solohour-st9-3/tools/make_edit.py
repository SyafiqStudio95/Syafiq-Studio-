#!/usr/bin/env python3
"""Fill edit.json (after toolkit/make_edl.py): sources, theme, hook, overlays, cards, sfx, tail, grade.
Overlay times are film times computed from the edl; cards anchor to voice-over (v1) source time."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
E = json.load(open(P, encoding="utf8"))
SRC = json.load(open(os.path.join(ROOT, "sources.json")))
E["sources"] = {k: v["file"] for k, v in SRC.items()}
E["sources"].update({"v1": "assets/video/v1.mp4", "r1": "assets/video/r1.mp4", "r2": "assets/video/r2.mp4", "r3": "assets/video/r3.mp4"})
E["edl"][[s["src"] for s in E["edl"]].index("c7")]["gain"] = -12  # test bunyi: music down to the voice level

E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#0b1418", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
            "--btn-ink": "#1d1400", "--ember": "#ff6a1a", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px",
            "--title-size": "112px", "--slam-size": "140px", "--hook-scrim": ".45", "--panel": "440px"}}

E["hook"] = {"overVoice": True,
 "clips": [{"src": "r1", "in": 0.3, "out": 1.1}, {"src": "r3", "in": 0.3, "out": 1.1}, {"src": "r2", "in": 0.3, "out": 1.1}],
 "lines": [{"text": "TEMBAK DULU,", "style": "kicker", "y": 600, "in": 0.05, "out": 2.4},
           {"text": "bunyi baru sampai?", "style": "question", "y": 680, "in": 0.75, "out": 2.4}]}

starts, t = [], 0.0
for s in E["edl"]:
    starts.append(t); t += round(s["out"] - s["in"], 4)
AEND = round(t, 2)
def F(v, src="v1"):
    """film time of a source time (voice-over by default)"""
    for st, s in zip(starts, E["edl"]):
        if s["src"] == src and s["in"] - 1e-6 <= v <= s["out"] + 1e-6:
            return round(st + v - s["in"], 2)
    raise ValueError(v)
C7 = starts[[s["src"] for s in E["edl"]].index("c7")]

# full-screen b-roll over the voice: (voice time, src, src in); each runs to the next one
OVV = [(3.0, "c16", 9.0), (5.15, "c5", 0.0), (7.4, "c9", 0.0), (9.25, "r3", 0.5), (10.93, "c11", 30.0),
       (12.7, "c3", 12.0), (14.37, "c13", 6.0),
       (16.83, "c18", 5.0), (19.0, "r1", 1.0), (20.87, "c21", 0.3), (21.7, "c20", 0.0), (22.83, "c12", 9.0),
       (24.65, "c10", 6.0), (27.12, "c13", 8.0), (28.36, "c10", 12.0), (30.0, "c18", 2.0),
       (31.91, "c10", 24.0), (34.0, "c8", 0.0), (36.0, "c13", 11.0), (38.29, "c1", 0.0)]
OV = [(F(v), src, a) for v, src, a in OVV]
ENDS = {F(14.37): round(C7, 2)}  # c7 (test bunyi) is A-roll and shows itself
ov = []
for k, (st, src, a) in enumerate(OV):
    end = ENDS.get(st, OV[k + 1][0] if k + 1 < len(OV) else AEND)
    ov.append({"mode": "full", "src": src, "in": a, "dur": round(end - st, 2), "at": st})
E["overlays"] = ov
E["tail"] = {"src": "c16", "in": 15.0, "dur": 2.2}

V = lambda t: ["v1", t]
E["cards"] = [
 {"id": "t-main", "kind": "title", "in": V(3.02), "out": V(4.95), "kicker": "Ngam untuk gamer", "title": "Solohour ST9", "sub": "true wireless earbuds", "y": 330},
 {"id": "f-bt", "kind": "feature", "in": V(5.2), "out": V(9.2), "image": "assets/images/bt6.jpg", "pos": "50% 50%", "stat": "BT 6.0", "label": "stabil · low latency"},
 {"id": "t-game", "kind": "title", "in": V(9.3), "out": V(10.85), "kicker": "Sesuai untuk", "title": "Main game", "sub": "bunyi tak lambat", "y": 330},
 {"id": "f-13mm", "kind": "feature", "in": V(10.98), "out": V(14.3), "image": "assets/images/driver.jpg", "pos": "50% 85%", "stat": "13mm", "label": "pemacu besar"},
 {"id": "t-dengar", "kind": "title", "in": V(14.42), "out": V(16.6), "kicker": "Jom dengar", "title": "Test bunyi", "sub": "bunyi padu, jernih", "y": 330},
 {"id": "f-ringan", "kind": "feature", "in": V(16.88), "out": V(20.7), "image": "assets/images/light.jpg", "pos": "40% 50%", "stat": "3.5 g", "label": "selesa masa push rank"},
 {"id": "f-kecil", "kind": "feature", "in": V(20.92), "out": V(22.75), "image": "assets/images/small.jpg", "pos": "50% 50%", "stat": "Kecil", "label": "senang dibawa"},
 {"id": "f-warna", "kind": "feature", "in": V(22.88), "out": V(24.4), "image": "assets/images/warna.jpg", "pos": "50% 50%", "stat": "2 warna", "label": "hitam · putih"},
 {"id": "c-lagu", "kind": "chapter", "in": V(24.7), "out": V(29.95), "num": "♪", "name": "Kawal lagu", "tag": "tap pada earbud",
  "nodes": [{"at": V(24.7), "label": "1×", "sub": "main / jeda"}, {"at": V(27.17), "label": "2×", "sub": "lagu depan"}, {"at": V(28.4), "label": "3×", "sub": "lagu belakang"}]},
 {"id": "c-call", "kind": "chapter", "in": V(30.05), "out": V(33.8), "num": "☎", "name": "Ada call?", "tag": "terus dari earbud",
  "nodes": [{"at": V(30.55), "label": "2×", "sub": "angkat"}, {"at": V(32.48), "label": "Tahan 2s", "sub": "tak jawab"}]},
 {"id": "f-ipx4", "kind": "feature", "in": V(34.05), "out": V(38.2), "image": "assets/images/ipx4.jpg", "pos": "50% 50%", "stat": "IPX4", "label": "tahan peluh masa bersukan"},
 {"id": "cta", "kind": "cta", "in": V(38.34), "buttonAt": V(38.5), "pulseAt": V(39.6), "kicker": "Solohour ST9", "title": "Earbud Gamer", "by": "hitam · putih", "button": "Tekan beg kuning"},
]

W = lambda at: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": 0.22}
Pp = lambda at, v=0.3: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": v}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.22},
       {"file": "impact-bass-1.mp3", "at": 1.2, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
sfx += [W(o["at"]) for o in ov if o["at"] > 1]
sfx += [W(round(C7 + 10.21, 2))]
for c in E["cards"]:
    if c["kind"] == "title":
        sfx.append({"file": "sparkle.mp3", "at": c["in"], "dur": 1.8, "vol": 0.2})
    elif c["kind"] in ("feature", "photo"):
        sfx.append(Pp(c["in"]))
    elif c["kind"] == "chapter":
        sfx += [Pp(n["at"]) for n in c["nodes"]]
sfx += [Pp(V(38.5), 0.35), {"file": "impact-bass-1.mp3", "at": V(39.6), "lead": 0.04, "dur": 2.1, "vol": 0.3}]
E["sfx"] = sfx

E["grade"] = {"note": "Teal-amber LUT like Video 1/2; dark pairing/settings clips lifted.",
 "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.08, "whites": 0.02, "blacks": -0.03,
          "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}}, "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": {k: 0 for k in E["sources"]}, "bakedLut": "grading/teal-amber.cube"}
E["grade"]["exposure"].update({"c5": 0.15, "c21": 0.2, "c17": 0.1, "c19": 0.1, "c7": 0.05, "r1": 0, "r2": 0, "r3": -0.05})
json.dump(E, open(P, "w"), ensure_ascii=False, indent=1)
print("film", AEND, "+ tail", E["tail"]["dur"], "overlays", len(ov), "cards", len(E["cards"]), "sfx", len(sfx))
