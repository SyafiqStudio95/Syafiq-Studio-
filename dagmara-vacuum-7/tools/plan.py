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
            "--cta-size": "112px", "--title-size": "112px", "--slam-size": "108px", "--vol-w": "236px", "--row-shift": "80px", "--hook-scrim": ".45", "--panel": "440px"}}
exp = {k: 0 for k in src}; exp.update({"c5": 0.05, "c6": 0.05, "c7": -0.05, "c2": 0.05})
E["grade"] = {
 "note": "Soft teal-amber, product teal kept (LUT cyan pull reduced); bright rear-floor clip c7 pulled down a touch.",
 "base": {"intensity": 1,
          "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.1, "whites": 0.02, "blacks": -0.03,
                     "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": exp, "bakedLut": "grading/teal-amber.cube"}
Q, H = film(1.04), film(2.30)  # second hook line / first caption
def split(a, b, srcs):
    n, out = len(srcs), []
    for k, (s, i) in enumerate(srcs):
        d = fr(fr(a + (b - a) * (k + 1) / n) - fr(a + (b - a) * k / n)); i = fr(i)
        out.append({"src": s, "in": i, "out": fr(i + d)})
    return out
E["hook"] = {"overVoice": True,
 "clips": split(0, Q, [("c9", 17.7), ("c2", 0.3)]) + split(Q, H, [("c3", 46.0), ("c1", 22.3)]),
 "lines": [{"text": "Cuti", "style": "question", "y": 640, "in": 0.03, "out": Q},
           {"text": "SEKOLAH?", "style": "slam", "y": 800, "in": film(0.26), "out": Q},
           {"text": "Nak balik", "style": "question", "y": 640, "in": Q, "out": H},
           {"text": "KAMPUNG?", "style": "slam", "y": 800, "in": film(1.35), "out": H}]}
HOOK = fr(sum(fr(c["out"] - c["in"]) for c in E["hook"]["clips"]))
assert abs(HOOK - H) < 1e-3, (HOOK, H)
v = lambda t: ["v1", t]
# b-roll plan: (VO time it starts on, source, source in)
plan = [(2.30, "c9", 29.4), (6.03, "c1", 0.4), (8.62, "c1", 34.0), (10.91, "c9", 11.6), (13.16, "c2", 0.2),
        (16.53, "c5", 24.4), (18.22, "c5", 0.2), (20.43, "c5", 17.9), (21.96, "c5", 27.0), (24.21, "c4", 10.2),
        (26.48, "c5", 9.4), (27.33, "c5", 44.3), (29.26, "c8", 2.4), (30.71, "c6", 2.4), (32.25, "c6", 9.8), (33.95, "c5", 29.2)]
ov = []
for k, (t0, s, i) in enumerate(plan):
    a = film(t0); b = film(plan[k + 1][0]) if k + 1 < len(plan) else END
    ov.append({"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a})
E["overlays"] = ov
E["tail"] = {"src": "c5", "in": fr(29.2 + ov[-1]["dur"]), "dur": 1.8}
E["cards"] = [
 {"id": "p-anak", "kind": "photo", "in": v(2.30), "out": v(5.72), "image": "assets/photos/anak-kereta.jpg", "pos": "50% 60%", "tag": "Makan sepanjang jalan"},
 {"id": "tri-makan", "kind": "trilogy", "in": v(6.03), "out": v(8.5), "head": "Bekal anak",
  "items": [{"at": v(6.03), "num": "1", "label": "Biskut"}, {"at": v(6.84), "num": "2", "label": "Roti"}, {"at": v(7.44), "num": "3", "label": "Air manis"}]},
 {"id": "t-marah", "kind": "title", "in": v(10.91), "out": v(12.85), "kicker": "Abang-abang", "title": "Jangan marah", "sub": "jangan bising", "y": 330},
 {"id": "p-isteri", "kind": "photo", "in": v(13.16), "out": v(16.15), "image": "assets/photos/isteri-penat.jpg", "pos": "50% 45%", "tag": "Isteri dah banyak bantu"},
 {"id": "title-main", "kind": "title", "in": v(16.53), "out": v(18.88), "kicker": "Vacuum kereta", "title": "Dagmara", "sub": "cordless, tanpa wayar", "y": 330},
 {"id": "f-20v", "kind": "feature", "in": v(20.43), "out": v(21.8), "image": "assets/images/k-20v.jpg", "pos": "50% 78%", "stat": "20V", "label": "bateri lithium"},
 {"id": "f-650g", "kind": "feature", "in": v(21.96), "out": v(24.0), "image": "assets/images/k-ringan.jpg", "pos": "50% 40%", "stat": "650g", "label": "ringan, senang bawa"},
 {"id": "f-set", "kind": "feature", "in": v(27.33), "out": v(29.1), "image": "assets/images/k-set.jpg", "pos": "50% 45%", "stat": "SET LENGKAP", "statSize": 92, "label": "bateri · charger · nozzle"},
 {"id": "p-sampai", "kind": "photo", "in": v(29.26), "out": v(30.55), "image": "assets/photos/anak-tidur.jpg", "pos": "50% 40%", "tag": "Sampai destinasi"},
 {"id": "t-harmoni", "kind": "title", "in": v(32.25), "out": v(33.8), "kicker": "Rumah tangga", "title": "Harmoni", "sub": "hati tenang", "y": 330},
 {"id": "cta", "kind": "cta", "in": v(33.95), "buttonAt": v(34.4), "pulseAt": v(35.7), "kicker": "Vacuum kereta", "title": "Dagmara", "by": "cordless · 20V · 650g", "button": "Tekan beg kuning"}]
def fx(f, at, lead, dur, vol): return {"file": f, "at": at if isinstance(at, float) else film(at[1]), "lead": lead, "dur": dur, "vol": vol}
W = lambda t: fx("whoosh.mp3", v(t), 0.13, 0.57, 0.25)
Pp = lambda t, vol=0.3: fx("pop.mp3", v(t), 0.1, 0.72, vol)
Im = lambda t: fx("impact-bass-1.mp3", v(t), 0.04, 2.1, 0.3)
Sp = lambda t: fx("sparkle.mp3", v(t), 0, 1.8, 0.22)
E["sfx"] = [fx("whoosh.mp3", 0.0, 0, 0.57, 0.25), Im(1.35), Pp(2.30), Pp(6.03), Pp(6.84), Pp(7.44), W(8.62), Im(10.91), Pp(13.16),
            Im(16.53), Sp(16.7), W(18.22), Pp(20.43), Pp(21.96), W(24.21), W(26.48), Pp(27.33), Pp(29.26), W(30.71), Sp(32.3),
            W(33.95), Pp(34.4)]
json.dump(E, open(os.path.join(P, "edit.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("A-roll", END, "hook", HOOK, [o["dur"] for o in ov])
