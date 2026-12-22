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
            "--cta-size": "112px", "--title-size": "112px", "--slam-size": "118px", "--vol-w": "205px", "--row-shift": "80px", "--hook-scrim": ".45", "--panel": "440px"}}
exp = {k: 0 for k in src}; exp.update({"c5": 0.05, "c6": 0.05, "c7": -0.05, "c2": 0.05})
E["grade"] = {
 "note": "Soft teal-amber, product teal kept (LUT cyan pull reduced); bright rear-floor clip c7 pulled down a touch.",
 "base": {"intensity": 1,
          "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.1, "whites": 0.02, "blacks": -0.03,
                     "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": exp, "bakedLut": "grading/teal-amber.cube"}
Q, H = film(1.59), film(3.34)  # second hook line / first checklist item
def split(a, b, srcs):
    n, out = len(srcs), []
    for k, (s, i) in enumerate(srcs):
        d = fr(fr(a + (b - a) * (k + 1) / n) - fr(a + (b - a) * k / n)); i = fr(i)
        out.append({"src": s, "in": i, "out": fr(i + d)})
    return out
E["hook"] = {"overVoice": True,
 "clips": split(0, Q, [("c9", 18.4), ("c1", 14.0)]) + split(Q, H, [("c3", 20.9), ("c9", 26.2)]),
 "lines": [{"text": "Ada anak-anak", "style": "question", "y": 620, "in": 0.03, "out": Q},
           {"text": "KECIL?", "style": "slam", "y": 900, "in": film(0.72), "out": Q},
           {"text": "Dalam kereta", "style": "question", "y": 620, "in": Q, "out": H},
           {"text": "WAJIB ADA", "style": "slam", "y": 900, "in": film(2.4), "out": H}]}
HOOK = fr(sum(fr(c["out"] - c["in"]) for c in E["hook"]["clips"]))
assert abs(HOOK - H) < 1e-3, (HOOK, H)
v = lambda t: ["v1", t]
# b-roll plan: (VO time it starts on, source, source in)
plan = [(3.34, "c1", 1.0), (5.27, "c5", 14.4), (7.00, "c6", 0.5), (8.21, "c1", 20.5), (11.64, "c9", 35.4),
        (15.03, "c5", 0.3), (18.07, "c5", 8.6), (19.95, "c5", 27.0), (22.07, "c9", 0.3), (23.98, "c4", 9.4),
        (26.10, "c5", 18.6), (26.88, "c5", 43.0), (29.05, "c6", 10.0), (30.52, "c8", 2.4), (33.05, "c5", 51.4),
        (34.80, "c5", 25.6)]
ov = []
for k, (t0, s, i) in enumerate(plan):
    a = film(t0); b = film(plan[k + 1][0]) if k + 1 < len(plan) else END
    ov.append({"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a})
E["overlays"] = ov
E["tail"] = {"src": "c5", "in": fr(25.6 + ov[-1]["dur"]), "dur": 1.8}
E["cards"] = [
 {"id": "tri-wajib", "kind": "trilogy", "in": v(3.34), "out": v(6.75), "head": "Wajib ada",
  "items": [{"at": v(3.40), "num": "1", "label": "Tisu"}, {"at": v(4.32), "num": "2", "label": "Plastik"}, {"at": v(5.40), "num": "3", "label": "Vacuum"}]},
 {"id": "p-anak", "kind": "photo", "in": v(8.21), "out": v(11.25), "image": "assets/photos/anak-kereta.jpg", "pos": "50% 60%", "tag": "Sepah tak boleh elak"},
 {"id": "p-isteri", "kind": "photo", "in": v(11.64), "out": v(14.72), "image": "assets/photos/isteri-penat.jpg", "pos": "50% 45%", "tag": "Isteri dah cukup penat"},
 {"id": "title-main", "kind": "title", "in": v(15.03), "out": v(16.52), "kicker": "Vacuum kereta", "title": "Dagmara", "sub": "tanpa wayar", "y": 330},
 {"id": "f-20v", "kind": "feature", "in": v(18.07), "out": v(19.68), "image": "assets/images/k-20v.jpg", "pos": "50% 78%", "stat": "20V", "label": "bateri lithium"},
 {"id": "f-650g", "kind": "feature", "in": v(19.95), "out": v(21.98), "image": "assets/images/k-ringan.jpg", "pos": "50% 40%", "stat": "650g", "label": "ringan, senang pegang"},
 {"id": "f-set", "kind": "feature", "in": v(26.88), "out": v(28.66), "image": "assets/images/k-set.jpg", "pos": "50% 45%", "stat": "SET LENGKAP", "statSize": 92, "label": "bateri · charger · nozzle"},
 {"id": "p-tenang", "kind": "photo", "in": v(30.52), "out": v(32.75), "image": "assets/photos/anak-tidur.jpg", "pos": "50% 40%", "tag": "Anak & isteri tenang"},
 {"id": "t-harmoni", "kind": "title", "in": v(33.05), "out": v(34.42), "kicker": "Rumah tangga", "title": "Harmoni", "sub": "hati tenang", "y": 330},
 {"id": "cta", "kind": "cta", "in": v(34.80), "buttonAt": v(35.2), "pulseAt": v(36.7), "kicker": "Wajib ada anak kecil", "title": "Dagmara", "by": "vacuum kereta cordless", "button": "Tekan beg kuning"}]
def fx(f, at, lead, dur, vol): return {"file": f, "at": at if isinstance(at, float) else film(at[1]), "lead": lead, "dur": dur, "vol": vol}
W = lambda t: fx("whoosh.mp3", v(t), 0.13, 0.57, 0.25)
Pp = lambda t, vol=0.3: fx("pop.mp3", v(t), 0.1, 0.72, vol)
Im = lambda t: fx("impact-bass-1.mp3", v(t), 0.04, 2.1, 0.3)
Sp = lambda t: fx("sparkle.mp3", v(t), 0, 1.8, 0.22)
E["sfx"] = [fx("whoosh.mp3", 0.0, 0, 0.57, 0.25), Im(0.72), Im(2.4), Pp(3.40, .25), Pp(4.32, .25), Pp(5.40, .25), W(7.00), Pp(8.21), Pp(11.64),
            Im(15.03), Sp(15.12), Pp(18.07), Pp(19.95), W(22.07), W(23.98), Pp(26.88), W(29.05), Pp(30.52), Sp(33.12), W(34.80), Pp(35.2)]
json.dump(E, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("A-roll", END, "hook", HOOK, [o["dur"] for o in ov])
