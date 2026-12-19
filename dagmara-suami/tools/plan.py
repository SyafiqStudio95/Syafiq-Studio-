#!/usr/bin/env python3
"""Fills edit.json (theme, grade, hook, b-roll overlays over the voice-over, cards, sfx) from the VO edl. Run: python3 tools/plan.py ."""
import json, sys, os
P = sys.argv[1]
E = json.load(open(os.path.join(P, "edit.json"), encoding="utf8"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)
# film timeline of the VO cuts (voice from frame 0)
t, segs = 0.0, []
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
END = t
def film(v):
    for a, b, st in segs:
        if a - 1e-6 <= v <= b + 1e-6: return fr(st + v - a)
    for a, b, st in segs:
        if v < a: return st
    raise SystemExit(v)

src = {"v1": "assets/video/v1.mp4"}
for i in range(1, 12): src[f"c{i}"] = f"assets/video/c{i}.mp4"
E["sources"] = src
E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#071417", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
            "--btn-ink": "#1d1400", "--ember": "#00a3b4", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "300px",
            "--cta-size": "112px", "--title-size": "112px", "--slam-size": "132px", "--hook-scrim": ".45", "--panel": "440px"}}
exp = {k: 0 for k in src}; exp.update({"c5": 0.05, "c6": 0.05, "c7": -0.05, "c2": 0.05})
E["grade"] = {
 "note": "Soft teal-amber, product teal kept (LUT cyan pull reduced); bright rear-floor clip c7 pulled down a touch.",
 "base": {"intensity": 1,
          "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.1, "whites": 0.02, "blacks": -0.03,
                     "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": exp, "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
 "clips": [{"src": "c1", "in": 14.0, "out": 14.8}, {"src": "c7", "in": 14.2, "out": 15.0}, {"src": "c9", "in": 18.4, "out": 19.2}],
 "lines": [{"text": "ABANG-ABANG", "style": "kicker", "y": 560, "in": 0.05, "out": 2.4},
           {"text": "jangan marah", "style": "question", "y": 620, "in": 0.55, "out": 2.4},
           {"text": "ISTERI!", "style": "slam", "y": 900, "in": 1.45, "out": 2.4}]}
HOOK = fr(sum(fr(fr(c["out"]) - fr(c["in"])) for c in E["hook"]["clips"]))
# b-roll plan: (VO time it starts on, source, source in)
plan = [(HOOK, "c1", 20.5), (3.7, "c7", 12.6), (5.10, "c2", 0.3), (7.76, "c9", 23.0), (12.48, "c3", 0.5),
        (16.66, "c1", 15.0), (17.76, "c7", 15.0), (19.28, "c5", 0.2), (23.30, "c6", 3.0), (27.44, "c5", 17.6),
        (30.26, "c4", 8.0), (32.42, "c5", 19.0), (34.9, "c5", 9.0), (37.32, "c5", 36.0), (39.88, "c5", 40.0),
        (41.42, "c6", 6.0), (43.72, "c8", 0.0), (46.40, "c5", 48.0), (48.12, "c11", 3.0), (50.0, "c5", 50.0),
        (52.00, "c5", 26.5)]
ov = []
for k, (v, s, i) in enumerate(plan):
    a = film(v); b = film(plan[k + 1][0]) if k + 1 < len(plan) else END
    ov.append({"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": ["v1", v]})
E["overlays"] = ov
E["tail"] = {"src": "c5", "in": 20.5, "dur": 2.0}
E["cards"] = [
 {"id": "p-isteri", "kind": "photo", "in": ["v1", 7.76], "out": ["v1", 11.95], "image": "assets/photos/isteri-penat.jpg", "pos": "50% 45%", "tag": "Isteri dah penat"},
 {"id": "p-kampung", "kind": "photo", "in": ["v1", 12.48], "out": ["v1", 16.3], "image": "assets/photos/anak-kereta.jpg", "pos": "50% 55%", "tag": "Balik kampung jauh"},
 {"id": "title-main", "kind": "title", "in": ["v1", 19.28], "out": ["v1", 22.9], "kicker": "Jadi saya sediakan", "title": "Dagmara", "sub": "vacuum dalam kereta", "y": 330},
 {"id": "f-200w", "kind": "feature", "in": ["v1", 23.30], "out": ["v1", 25.6], "image": "assets/images/k-motor.jpg", "pos": "50% 45%", "stat": "200W", "label": "cordless, sedut kuat"},
 {"id": "f-20v", "kind": "feature", "in": ["v1", 25.78], "out": ["v1", 27.3], "image": "assets/images/k-20v.jpg", "pos": "50% 78%", "stat": "20V", "label": "bateri lithium"},
 {"id": "f-650g", "kind": "feature", "in": ["v1", 27.44], "out": ["v1", 30.1], "image": "assets/images/k-ringan.jpg", "pos": "50% 40%", "stat": "650g", "label": "ringan, senang pegang"},
 {"id": "f-set", "kind": "feature", "in": ["v1", 37.32], "out": ["v1", 41.1], "image": "assets/images/k-set.jpg", "pos": "50% 45%", "stat": "SET LENGKAP", "statSize": 92, "label": "bateri 4.0Ah · charger 1.0A · nozzle"},
 {"id": "p-tenang", "kind": "photo", "in": ["v1", 43.72], "out": ["v1", 46.2], "image": "assets/photos/anak-tidur.jpg", "pos": "50% 40%", "tag": "Anak & isteri tenang"},
 {"id": "t-harmoni", "kind": "title", "in": ["v1", 46.40], "out": ["v1", 48.2], "kicker": "Rumah tangga", "title": "Harmoni", "sub": "hati tenang", "y": 330},
 {"id": "cta", "kind": "cta", "in": ["v1", 52.00], "buttonAt": ["v1", 52.9], "pulseAt": ["v1", 53.9], "kicker": "Wajib ada anak kecil", "title": "Dagmara", "by": "vacuum kereta cordless", "button": "Tekan beg kuning"}]
W = lambda at, lead=0.13: {"file": "whoosh.mp3", "at": at, "lead": lead, "dur": 0.57, "vol": 0.25}
Pp = lambda at: {"file": "pop.mp3", "at": at, "lead": 0.1, "dur": 0.72, "vol": 0.3}
E["sfx"] = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
            {"file": "impact-bass-1.mp3", "at": 1.45, "lead": 0.04, "dur": 2.1, "vol": 0.3},
            W(["v1", 5.10]), Pp(["v1", 7.76]), Pp(["v1", 12.48]), W(["v1", 16.66]),
            {"file": "impact-bass-1.mp3", "at": ["v1", 19.28], "lead": 0.04, "dur": 2.1, "vol": 0.3},
            {"file": "sparkle.mp3", "at": ["v1", 19.4], "dur": 1.8, "vol": 0.22},
            Pp(["v1", 23.30]), Pp(["v1", 25.78]), Pp(["v1", 27.44]), W(["v1", 30.26]), W(["v1", 32.42]),
            Pp(["v1", 37.32]), W(["v1", 41.42]), Pp(["v1", 43.72]),
            {"file": "sparkle.mp3", "at": ["v1", 46.5], "dur": 1.8, "vol": 0.22}, W(["v1", 48.12]),
            W(["v1", 52.00]), Pp(["v1", 52.9])]
json.dump(E, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("A-roll", END, "hook", HOOK, [o["dur"] for o in ov])
