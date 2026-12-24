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
Q, H = film(2.45), film(3.92)  # second hook line / first caption
def split(a, b, srcs):
    n, out = len(srcs), []
    for k, (s, i) in enumerate(srcs):
        d = fr(fr(a + (b - a) * (k + 1) / n) - fr(a + (b - a) * k / n)); i = fr(i)
        out.append({"src": s, "in": i, "out": fr(i + d)})
    return out
E["hook"] = {"overVoice": True,
 "clips": split(0, Q, [("c1", 14.0), ("c9", 26.6), ("c1", 22.3)]) + split(Q, H, [("c9", 17.9), ("c3", 46.2)]),
 "lines": [{"text": "Anak-anak makan", "style": "question", "y": 560, "in": 0.03, "out": Q},
           {"text": "DALAM KERETA", "style": "slam", "y": 820, "in": film(1.06), "out": Q},
           {"text": "Siapa yang", "style": "question", "y": 620, "in": Q, "out": H},
           {"text": "KEMAS?", "style": "slam", "y": 780, "in": film(2.92), "out": H}]}
HOOK = fr(sum(fr(c["out"] - c["in"]) for c in E["hook"]["clips"]))
assert abs(HOOK - H) < 1e-3, (HOOK, H)
v = lambda t: ["v1", t]
# b-roll plan: (VO time it starts on, source, source in)
plan = [(3.92, "c9", 11.6), (5.36, "c3", 10.4), (6.73, "c6", 12.4), (8.53, "c5", 24.4), (11.09, "c5", 0.2), (13.66, "c5", 17.9),
        (15.60, "c5", 27.0), (17.80, "c5", 47.4), (19.80, "c4", 10.2), (21.45, "c5", 20.0), (22.25, "c5", 40.6),
        (24.36, "c6", 2.4), (26.01, "c9", 30.0), (28.16, "c2", 0.2), (29.98, "c6", 9.8), (31.40, "c9", 36.6), (33.71, "c5", 29.2)]
ov = []
for k, (t0, s, i) in enumerate(plan):
    a = film(t0); b = film(plan[k + 1][0]) if k + 1 < len(plan) else END
    ov.append({"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a})
E["overlays"] = ov
E["tail"] = {"src": "c5", "in": fr(29.2 + ov[-1]["dur"]), "dur": 1.8}
E["cards"] = [
 {"id": "p-isteri", "kind": "photo", "in": v(3.92), "out": v(5.33), "image": "assets/photos/isteri-penat.jpg", "pos": "50% 45%", "tag": "Selalunya isteri"},
 {"id": "t-faham", "kind": "title", "in": v(5.36), "out": v(8.2), "kicker": "Tahun ni, suami", "title": "Faham", "sub": "sama-sama jaga kereta", "y": 330},
 {"id": "title-main", "kind": "title", "in": v(8.53), "out": v(10.85), "kicker": "Vacuum kereta", "title": "Dagmara", "sub": "tanpa wayar", "y": 330},
 {"id": "f-20v", "kind": "feature", "in": v(13.66), "out": v(15.3), "image": "assets/images/k-20v.jpg", "pos": "50% 78%", "stat": "20V", "label": "bateri lithium"},
 {"id": "f-650g", "kind": "feature", "in": v(15.60), "out": v(17.74), "image": "assets/images/k-ringan.jpg", "pos": "50% 40%", "stat": "650g", "label": "ringan, senang simpan"},
 {"id": "f-set", "kind": "feature", "in": v(22.25), "out": v(24.0), "image": "assets/images/k-set.jpg", "pos": "50% 45%", "stat": "SET LENGKAP", "statSize": 92, "label": "bateri · charger · nozzle"},
 {"id": "p-tenang", "kind": "photo", "in": v(26.01), "out": v(27.9), "image": "assets/photos/anak-tidur.jpg", "pos": "50% 40%", "tag": "Anak & isteri tenang"},
 {"id": "t-harmoni", "kind": "title", "in": v(28.16), "out": v(29.75), "kicker": "Rumah tangga", "title": "Harmoni", "sub": "hati tenang", "y": 330},
 {"id": "p-anak", "kind": "photo", "in": v(31.40), "out": v(33.28), "image": "assets/photos/anak-kereta.jpg", "pos": "50% 60%", "tag": "Wajib ada anak kecil"},
 {"id": "cta", "kind": "cta", "in": v(33.71), "buttonAt": v(34.0), "pulseAt": v(35.5), "kicker": "Vacuum kereta", "title": "Dagmara", "by": "cordless · 20V · 650g", "button": "Tekan beg kuning"}]
def fx(f, at, lead, dur, vol): return {"file": f, "at": at if isinstance(at, float) else film(at[1]), "lead": lead, "dur": dur, "vol": vol}
W = lambda t: fx("whoosh.mp3", v(t), 0.13, 0.57, 0.25)
Pp = lambda t, vol=0.3: fx("pop.mp3", v(t), 0.1, 0.72, vol)
Im = lambda t: fx("impact-bass-1.mp3", v(t), 0.04, 2.1, 0.3)
Sp = lambda t: fx("sparkle.mp3", v(t), 0, 1.8, 0.22)
E["sfx"] = [fx("whoosh.mp3", 0.0, 0, 0.57, 0.25), Im(1.06), Im(2.92), Pp(3.92), W(5.36), Im(8.53), Sp(8.7), W(11.09),
            Pp(13.66), Pp(15.60), W(17.80), W(19.80), W(21.45), Pp(22.25), W(24.36), Pp(26.01), Sp(28.2), W(29.98), Pp(31.40),
            W(33.71), Pp(34.0)]
json.dump(E, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("A-roll", END, "hook", HOOK, [o["dur"] for o in ov])
