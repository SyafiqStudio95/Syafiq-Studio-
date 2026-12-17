#!/usr/bin/env python3
"""Fill edit.json (after toolkit/make_edl.py): sources, theme, hook, overlays, cards, sfx, tail, grade.
Overlay times are film times computed from the edl; cards anchor to voice-over (v1) source time."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
E = json.load(open(P, encoding="utf8"))
SRC = json.load(open(os.path.join(ROOT, "sources.json")))
E["sources"] = {k: v["file"] for k, v in SRC.items()}
E["sources"].update({"v1": "assets/video/v1.mp4", "r1": "assets/video/r1.mp4", "r2": "assets/video/r2.mp4", "r3": "assets/video/r3.mp4", "r4": "assets/video/r4.mp4", "r5": "assets/video/r5.mp4"})
E["edl"][[s["src"] for s in E["edl"]].index("c7")]["gain"] = -12  # test bunyi: music down to the voice level

E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#0b1418", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
            "--btn-ink": "#1d1400", "--ember": "#ff6a1a", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px",
            "--title-size": "112px", "--slam-size": "140px", "--hook-scrim": ".45", "--panel": "440px"}}

E["hook"] = {"overVoice": True,
 "clips": [{"src": "r2", "in": 0.3, "out": 1.12}, {"src": "r4", "in": 0.3, "out": 1.12}, {"src": "r1", "in": 0.3, "out": 1.12}],
 "lines": [{"text": "BARU JOGGING", "style": "kicker", "y": 600, "in": 0.05, "out": 2.46},
           {"text": "dah mandi peluh?", "style": "question", "y": 680, "in": 1.4, "out": 2.46}]}

# full-screen b-roll over the voice: (film start, src, src in); each runs to the next one
OV = [(2.46, "c16", 9.0), (4.3, "c8", 0.0), (5.75, "r5", 0.3), (7.3, "r3", 0.3),
      (8.82, "c18", 5.0), (10.6, "c12", 9.0), (12.96, "c21", 0.3), (14.1, "c20", 0.0), (15.15, "c4", 6.0),
      (16.96, "c11", 30.0), (18.8, "c3", 12.0), (20.63, "c13", 6.0),
      (32.65, "c5", 0.0), (34.8, "c9", 0.0), (37.46, "c13", 8.0), (39.9, "c10", 12.0), (41.57, "c18", 2.0),
      (43.24, "c10", 24.0), (45.38, "c13", 11.0), (47.5, "c1", 0.0)]
ENDS = {20.63: 22.44}  # c7 (test bunyi) is A-roll and shows itself
starts, t = [], 0.0
for s in E["edl"]:
    starts.append(t); t += round(s["out"] - s["in"], 4)
AEND = round(t, 2)
ov = []
for k, (st, src, a) in enumerate(OV):
    end = ENDS.get(st, OV[k + 1][0] if k + 1 < len(OV) else AEND)
    ov.append({"mode": "full", "src": src, "in": a, "dur": round(end - st, 2), "at": st})
E["overlays"] = ov
E["tail"] = {"src": "c16", "in": 15.0, "dur": 2.2}

V = lambda t: ["v1", t]
E["cards"] = [
 {"id": "t-main", "kind": "title", "in": V(2.72), "out": V(4.45), "kicker": "Kawan jogging", "title": "Solohour ST9", "sub": "true wireless earbuds", "y": 330},
 {"id": "f-ipx4", "kind": "feature", "in": V(4.5), "out": V(9.06), "image": "assets/images/ipx4.jpg", "pos": "50% 50%", "stat": "IPX4", "label": "tahan peluh masa bersukan"},
 {"id": "f-ringan", "kind": "feature", "in": V(9.46), "out": V(13.6), "image": "assets/images/light.jpg", "pos": "40% 50%", "stat": "3.5 g", "label": "selesa dipakai lama"},
 {"id": "f-kecil", "kind": "feature", "in": V(13.9), "out": V(15.95), "image": "assets/images/small.jpg", "pos": "50% 50%", "stat": "Kecil", "label": "senang masuk poket"},
 {"id": "f-warna", "kind": "feature", "in": V(16.26), "out": V(17.95), "image": "assets/images/warna.jpg", "pos": "50% 50%", "stat": "2 warna", "label": "hitam · putih"},
 {"id": "f-13mm", "kind": "feature", "in": V(18.3), "out": V(21.8), "image": "assets/images/driver.jpg", "pos": "50% 85%", "stat": "13mm", "label": "bunyi padu"},
 {"id": "t-dengar", "kind": "title", "in": V(22.1), "out": V(23.8), "kicker": "Jom dengar", "title": "Test bunyi", "sub": "bunyi padu, jernih", "y": 330},
 {"id": "f-bt", "kind": "feature", "in": V(24.2), "out": V(28.8), "image": "assets/images/bt6.jpg", "pos": "50% 50%", "stat": "BT 6.0", "label": "stabil · low latency"},
 {"id": "c-lagu", "kind": "chapter", "in": V(29.18), "out": V(35.3), "num": "♪", "name": "Kawal lagu", "tag": "tap pada earbud",
  "nodes": [{"at": V(29.2), "label": "1×", "sub": "main / jeda"}, {"at": V(31.94), "label": "2×", "sub": "lagu depan"}, {"at": V(33.76), "label": "3×", "sub": "lagu belakang"}]},
 {"id": "c-call", "kind": "chapter", "in": V(35.62), "out": V(40.3), "num": "☎", "name": "Ada call?", "tag": "terus dari earbud",
  "nodes": [{"at": V(36.52), "label": "2×", "sub": "angkat"}, {"at": V(39.0), "label": "Tahan 2s", "sub": "tak jawab"}]},
 {"id": "cta", "kind": "cta", "in": V(40.66), "buttonAt": V(40.8), "pulseAt": V(42.0), "kicker": "Solohour ST9", "title": "Tahan Peluh", "by": "hitam · putih", "button": "Tekan beg kuning"},
]

W = lambda at: {"file": "whoosh.mp3", "at": at, "lead": 0.13, "dur": 0.57, "vol": 0.22}
Pp = lambda at, v=0.3: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": v}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.22},
       {"file": "impact-bass-1.mp3", "at": 1.4, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
sfx += [W(o["at"]) for o in ov if o["at"] > 1]
sfx += [W(22.44)]
for c in E["cards"]:
    if c["kind"] == "title":
        sfx.append({"file": "sparkle.mp3", "at": c["in"], "dur": 1.8, "vol": 0.2})
    elif c["kind"] in ("feature", "photo"):
        sfx.append(Pp(c["in"]))
    elif c["kind"] == "chapter":
        sfx += [Pp(n["at"]) for n in c["nodes"]]
sfx += [Pp(V(40.8), 0.35), {"file": "impact-bass-1.mp3", "at": V(42.0), "lead": 0.04, "dur": 2.1, "vol": 0.3}]
E["sfx"] = sfx

E["grade"] = {"note": "Teal-amber LUT like Video 1; jogging photo hook; dark pairing/settings clips lifted.",
 "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.08, "whites": 0.02, "blacks": -0.03,
          "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}}, "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": {k: 0 for k in E["sources"]}, "bakedLut": "grading/teal-amber.cube"}
E["grade"]["exposure"].update({"c5": 0.15, "c21": 0.2, "c17": 0.1, "c19": 0.1, "c7": 0.05, "r1": 0, "r2": 0, "r3": 0, "r4": 0, "r5": 0})
json.dump(E, open(P, "w"), ensure_ascii=False, indent=1)
print("film", AEND, "+ tail", E["tail"]["dur"], "overlays", len(ov), "cards", len(E["cards"]), "sfx", len(sfx))
