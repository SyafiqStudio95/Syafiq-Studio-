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
Q, H = film(2.05), film(4.74)  # second hook line / first caption
def split(a, b, srcs):
    n, out = len(srcs), []
    for k, (s, i) in enumerate(srcs):
        d = fr(fr(a + (b - a) * (k + 1) / n) - fr(a + (b - a) * k / n)); i = fr(i)
        out.append({"src": s, "in": i, "out": fr(i + d)})
    return out
E["hook"] = {"overVoice": True,
 "clips": split(0, Q, [("c1", 14.0), ("c9", 26.0)]) + split(Q, H, [("c9", 18.0), ("c6", 12.4), ("c3", 46.2)]),
 "lines": [{"text": "Ramai suami", "style": "question", "y": 620, "in": 0.03, "out": Q},
           {"text": "SALAH FAHAM", "style": "slam", "y": 780, "in": film(0.82), "out": Q},
           {"text": "Kereta sepah", "style": "question", "y": 620, "in": Q, "out": H},
           {"text": "BUKAN SALAH ISTERI", "style": "slam", "y": 780, "in": film(3.0), "out": H}]}
HOOK = fr(sum(fr(c["out"] - c["in"]) for c in E["hook"]["clips"]))
assert abs(HOOK - H) < 1e-3, (HOOK, H)
v = lambda t: ["v1", t]
# b-roll plan: (VO time it starts on, source, source in)
plan = [(4.74, "c9", 5.4), (7.37, "c3", 10.4), (9.57, "c1", 31.6), (11.57, "c4", 5.3), (13.11, "c5", 24.4),
        (14.72, "c5", 22.2), (16.95, "c5", 9.2), (18.77, "c5", 27.0), (21.25, "c4", 9.4), (23.48, "c5", 17.9),
        (26.16, "c5", 20.6), (28.48, "c5", 37.0), (30.40, "c5", 43.4), (32.27, "c8", 3.7), (33.41, "c9", 30.0),
        (35.12, "c9", 32.6), (37.11, "c6", 2.4), (38.80, "c6", 9.8), (41.02, "c5", 29.2)]
ov = []
for k, (t0, s, i) in enumerate(plan):
    a = film(t0); b = film(plan[k + 1][0]) if k + 1 < len(plan) else END
    ov.append({"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a})
E["overlays"] = ov
E["tail"] = {"src": "c5", "in": fr(29.2 + ov[-1]["dur"]), "dur": 1.8}
E["cards"] = [
 {"id": "p-anak", "kind": "photo", "in": v(4.74), "out": v(7.02), "image": "assets/photos/anak-kereta.jpg", "pos": "50% 60%", "tag": "Budak memang macam tu"},
 {"id": "p-isteri", "kind": "photo", "in": v(7.37), "out": v(9.50), "image": "assets/photos/isteri-penat.jpg", "pos": "50% 45%", "tag": "Isteri dah penat"},
 {"id": "title-main", "kind": "title", "in": v(13.11), "out": v(14.45), "kicker": "Vacuum kereta", "title": "Dagmara", "sub": "penyelesaian senang", "y": 330},
 {"id": "f-20v", "kind": "feature", "in": v(16.95), "out": v(18.52), "image": "assets/images/k-20v.jpg", "pos": "50% 78%", "stat": "20V", "label": "bateri lithium"},
 {"id": "f-650g", "kind": "feature", "in": v(18.77), "out": v(20.98), "image": "assets/images/k-ringan.jpg", "pos": "50% 40%", "stat": "650g", "label": "ringan, senang pegang"},
 {"id": "f-40ah", "kind": "feature", "in": v(26.16), "out": v(28.12), "image": "assets/images/k-charger.jpg", "pos": "50% 92%", "stat": "4.0Ah", "label": "bateri DAG-X 20V"},
 {"id": "f-set", "kind": "feature", "in": v(30.40), "out": v(32.00), "image": "assets/images/k-set.jpg", "pos": "50% 45%", "stat": "SET LENGKAP", "statSize": 92, "label": "bateri · charger · nozzle"},
 {"id": "p-tenang", "kind": "photo", "in": v(33.41), "out": v(35.00), "image": "assets/photos/anak-tidur.jpg", "pos": "50% 40%", "tag": "Anak & isteri tenang"},
 {"id": "t-harmoni", "kind": "title", "in": v(35.12), "out": v(36.72), "kicker": "Rumah tangga", "title": "Harmoni", "sub": "hati tenang", "y": 330},
 {"id": "cta", "kind": "cta", "in": v(41.02), "buttonAt": v(41.3), "pulseAt": v(42.8), "kicker": "Wajib ada anak kecil", "title": "Dagmara", "by": "vacuum kereta cordless", "button": "Tekan beg kuning"}]
def fx(f, at, lead, dur, vol): return {"file": f, "at": at if isinstance(at, float) else film(at[1]), "lead": lead, "dur": dur, "vol": vol}
W = lambda t: fx("whoosh.mp3", v(t), 0.13, 0.57, 0.25)
Pp = lambda t, vol=0.3: fx("pop.mp3", v(t), 0.1, 0.72, vol)
Im = lambda t: fx("impact-bass-1.mp3", v(t), 0.04, 2.1, 0.3)
Sp = lambda t: fx("sparkle.mp3", v(t), 0, 1.8, 0.22)
E["sfx"] = [fx("whoosh.mp3", 0.0, 0, 0.57, 0.25), Im(0.82), Im(3.0), Pp(4.74), Pp(7.37), W(9.57), W(11.57), Im(13.11), Sp(13.2),
            Pp(16.95), Pp(18.77), W(21.25), W(23.48), Pp(26.16), W(28.48), Pp(30.40), W(32.27), Pp(33.41), Sp(35.2), W(37.11), W(41.02), Pp(41.3)]
json.dump(E, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("A-roll", END, "hook", HOOK, [o["dur"] for o in ov])
