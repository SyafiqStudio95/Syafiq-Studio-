#!/usr/bin/env python3
"""Fill edit.json (theme, grade, hook, overlays, cards, sfx, tail) for Keceriaan Kelas 2.
Overlay durations come from source anchors mapped through the edl, so re-run after make_edl."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
E = json.load(open(P, encoding="utf8"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
END = t
def film(st):
    for a, b, f0 in segs:
        if a - 1e-6 <= st <= b + 1e-6: return fr(f0 + st - a)
    return min(f0 for a, b, f0 in segs if a > st)
C = lambda x: ["c1", x]

# (start anchor, src, in) ; each runs until the next one starts (last: end of A-roll)
OV = [(2.65, "a7", 0.3), (5.15, "a6", 0.0), (8.25, "a1", 0.0), (10.29, "a1", 2.6), (12.0, "a2", 0.3),
      (13.75, "a4", 4.0), (15.71, "a4", 0.0), (17.2, "a3", 0.0), (18.91, "a5", 0.0), (20.87, "a5", 2.5),
      (23.29, "a2", 2.4), (25.99, "a4", 8.0), (27.85, "a3", 3.0), (32.51, "a1", 3.5), (35.75, "a5", 4.5)]
ovs = []
for i, (at, src, a) in enumerate(OV):
    st = film(at); en = film(OV[i + 1][0]) if i + 1 < len(OV) else END
    ovs.append({"mode": "full", "src": src, "in": a, "dur": fr(en - st), "at": C(at)})

E["theme"] = {"fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
                        ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
              "tokens": {"--ink": "#0d1430", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400",
                         "--gold-hi": "#ffe45c", "--btn-ink": "#1d1400", "--ember": "#ff5a5f",
                         "--serif": "\"Poppins\", Arial, sans-serif", "--sans": "\"Inter\", Arial, sans-serif",
                         "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px", "--title-size": "112px",
                         "--slam-size": "140px", "--hook-scrim": ".45", "--panel": "440px"}}
E["grade"] = {"note": "Bright classroom prints on dark-navy tarpaulin: gentle teal-amber LUT, prints kept saturated; darker clips (a2, a3) lifted.",
              "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.08, "whites": 0.02, "blacks": -0.03,
                                                  "temperature": 0.02, "vibrance": 0.14, "saturation": 0.04},
                       "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
                       "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
              "exposure": {"c1": 0, "a1": 0, "a2": 0.12, "a3": 0.08, "a4": 0, "a5": 0, "a6": 0.03, "a7": -0.05, "a8": 0},
              "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
             "clips": [{"src": "a8", "in": 0.3, "out": 0.91}, {"src": "a7", "in": 5.6, "out": 6.21}, {"src": "a8", "in": 2.4, "out": 3.01}],
             "lines": [{"text": "HARI PERTAMA", "style": "kicker", "y": 600, "in": 0.05, "out": 1.83},
                       {"text": "persekolahan…", "style": "question", "y": 680, "in": 0.12, "out": 1.83}]}
E["overlays"] = ovs
E["tail"] = {"src": "a6", "in": 1.5, "dur": 2.4}
E["cards"] = [
    {"id": "p-berdebar", "kind": "photo", "image": "assets/images/murid-berdebar.jpg", "pos": "50% 40%", "in": C(2.70), "out": C(5.0), "tag": "Hati berdebar…"},
    {"id": "p-ceria", "kind": "photo", "image": "assets/images/kelas-warna.jpg", "pos": "50% 45%", "in": C(5.20), "out": C(7.95), "tag": "Ceria & berwarna-warni"},
    {"id": "title-main", "kind": "title", "in": C(8.30), "out": C(10.2), "kicker": "Set Keceriaan Kelas", "title": "2027", "sub": "senyuman mula terukir", "y": 330},
    {"id": "t-pintu", "kind": "title", "in": C(10.34), "out": C(13.6), "kicker": "Dari pintu", "title": "Pintu Ceria", "sub": "selamat datang · peraturan kelas", "y": 330},
    {"id": "t-dinding", "kind": "title", "in": C(13.80), "out": C(18.3), "kicker": "Di dinding", "title": "Jadual", "sub": "waktu · tugasan · carta organisasi", "y": 330},
    {"id": "f-lengkap", "kind": "feature", "in": C(18.96), "out": C(22.85), "image": "assets/images/d-space.jpg", "pos": "50% 55%", "stat": "8 keping", "label": "hari lahir · parking lot · ganjaran"},
    {"id": "f-design", "kind": "feature", "in": C(23.34), "out": C(25.85), "image": "assets/images/design43.jpg", "pos": "50% 30%", "stat": "43 design", "label": "pilih yang cikgu suka"},
    {"id": "p-cikgu", "kind": "photo", "image": "assets/images/cikgu-murid.jpg", "pos": "50% 45%", "in": C(26.04), "out": C(27.75), "tag": "Guna duit sendiri"},
    {"id": "f-yuran", "kind": "feature", "in": C(27.90), "out": C(32.3), "image": "assets/images/murid-aktif.jpg", "pos": "50% 50%", "stat": "RM2–3", "label": "seorang · murid lebih bertanggungjawab"},
    {"id": "cta", "kind": "cta", "in": C(32.56), "buttonAt": C(32.62), "pulseAt": C(36.78), "kicker": "Set Keceriaan Kelas",
     "title": "Kelas Ceria", "by": "murid teruja · cikgu meroket", "button": "Klik beg kuning"}]
W = lambda x, v=0.25: {"file": "whoosh.mp3", "at": C(x), "lead": 0.13, "dur": 0.57, "vol": v}
Pp = lambda x, v=0.3: {"file": "pop.mp3", "at": C(x), "lead": 0.1, "dur": 0.72, "vol": v}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
       {"file": "impact-bass-1.mp3", "at": C(2.70), "lead": 0.04, "dur": 2.1, "vol": 0.3}]
cardsAt = {round(c["in"][1] - 0.05, 2) for c in E["cards"]}
for at, *_ in OV[1:]:
    if at not in cardsAt: sfx.append(W(at))
for c in E["cards"]:
    if c["id"] == "title-main": sfx.append({"file": "sparkle.mp3", "at": C(8.35), "dur": 1.8, "vol": 0.25}); continue
    sfx.append(W(c["in"][1]) if c["kind"] == "title" else Pp(c["in"][1]))
sfx += [Pp(32.62, 0.35), {"file": "impact-bass-1.mp3", "at": C(36.78), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = sfx
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("overlays:", [(o["src"], o["in"], o["dur"]) for o in ovs], "aroll", END)
