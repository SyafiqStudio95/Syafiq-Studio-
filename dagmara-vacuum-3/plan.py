#!/usr/bin/env python3
"""Shots, cards and SFX for this ad, laid on the voice-over cuts -> edit.json. Run after make_edl.py."""
import json
E = json.load(open("edit.json", encoding="utf8")); ref = json.load(open("../badlab-caveman/edit.json", encoding="utf8"))
fr = lambda t: round(round(t * 30) / 30, 4)
st, t = [], 0.0
for s in E["edl"]:
    st.append(t); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
st.append(t)
E["sources"] = {f"c{i}": f"assets/video/c{i}.mp4" for i in range(1, 13)}
E["theme"] = ref["theme"]
E["theme"]["tokens"] = {"--ink": "#071417", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
  "--btn-ink": "#1d1400", "--ember": "#00a3b4", "--serif": '"Poppins", Arial, sans-serif', "--sans": '"Inter", Arial, sans-serif',
  "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px", "--title-size": "112px", "--slam-size": "118px",
  "--hook-scrim": ".45", "--panel": "440px", "--vol-w": "205px", "--row-shift": "80px"}
E["grade"] = ref["grade"]; E["grade"]["note"] = "Soft teal-amber; product teal kept (LUT leaves cyan alone)"
E["grade"]["exposure"] = {f"c{i}": .08 for i in range(1, 13)} | {"c2": .16, "c3": .12, "c9": .04, "c12": .04}
h = st[2]; a = fr(h / 3); b = fr(2 * h / 3)
E["hook"] = {"overVoice": True, "clips": [
    {"src": "c10", "in": 18.2, "out": fr(18.2 + a)}, {"src": "c11", "in": 5.6, "out": fr(5.6 + b - a)}, {"src": "c4", "in": 47.6, "out": fr(47.6 + h - b)}],
  "lines": [{"text": "Kereta sepah", "style": "question", "y": 620, "in": .05, "out": st[1]},
            {"text": "LAGI?", "style": "slam", "y": 900, "in": .68, "out": st[1]},
            {"text": "Jangan terus", "style": "question", "y": 620, "in": fr(st[1] + .05), "out": h},
            {"text": "MARAH!", "style": "slam", "y": 900, "in": fr(st[1] + .8), "out": h}]}
# (first cut, last cut, [(src, in, share)...])
shots = [(2, 2, [("c10", 12.5, .5), ("c10", 16.1, .5)]), (3, 3, [("c2", 5.5, 1)]),
  (4, 5, [("c6", 33.4, .55), ("c7", 1.6, .45)]), (6, 6, [("c6", 24.0, .4), ("c7", 4.0, .6)]),
  (7, 7, [("c5", 15.0, 1)]), (8, 8, [("c6", 9.6, 1)]), (9, 9, [("c6", 26.2, 1)]), (10, 10, [("c3", .3, 1)]),
  (11, 11, [("c5", 10.0, 1)]), (12, 12, [("c5", 16.0, 1)]), (13, 13, [("c6", 9.0, 1)]), (14, 14, [("c6", 18.4, 1)]),
  (15, 15, [("c6", 42.0, 1)]), (16, 16, [("c6", 43.9, 1)]), (17, 17, [("c7", 11.0, .5), ("c12", 5.6, .5)]),
  (18, 18, [("c4", 18.0, 1)]), (19, 19, [("c10", 29.1, 1)]), (20, 20, [("c6", 53.6, 1)])]
E["overlays"] = []
for i, j, L in shots:
    p, end = st[i], st[j + 1]; tot = end - p
    for k, (src, sin, share) in enumerate(L):
        q = end if k == len(L) - 1 else fr(p + tot * share)
        E["overlays"].append({"mode": "full", "src": src, "in": sin, "at": p, "dur": fr(q - p)}); p = q
E["tail"] = {"src": "c5", "in": 3.4, "dur": 1.6}
g = lambda i, j=None: {"in": st[i], "out": fr(st[(j or i) + 1] - .06)}
im = "assets/images/"
E["cards"] = [
 {"id": "p-anak", "kind": "photo", **g(2), "image": im + "anak-kereta.jpg", "pos": "50% 60%", "tag": "Mana reti jaga kebersihan"},
 {"id": "p-isteri", "kind": "photo", **g(3), "image": im + "isteri-penat.jpg", "pos": "50% 45%", "tag": "Isteri dah penat"},
 {"id": "title-main", "kind": "title", **g(4, 5), "kicker": "Ambil vacuum", "title": "Dagmara", "sub": "selesaikan sendiri", "y": 330},
 {"id": "t-cordless", "kind": "title", **g(6), "kicker": "Tanpa wayar", "title": "Cordless", "sub": "tak perlu plug", "y": 330},
 {"id": "f-200w", "kind": "feature", **g(7), "image": im + "k-motor.jpg", "pos": "50% 40%", "stat": "200W", "label": "motor"},
 {"id": "f-20v", "kind": "feature", **g(8), "image": im + "k-20v.jpg", "pos": "50% 88%", "stat": "20V", "label": "bateri"},
 {"id": "f-650g", "kind": "feature", **g(9), "image": im + "k-ringan.jpg", "pos": "50% 45%", "stat": "650g", "label": "ringan, senang dibawa"},
 {"id": "tri-guna", "kind": "trilogy", **g(10), "head": "Bukan kereta saja", "items": [
   {"at": st[10], "num": "1", "label": "Kereta"}, {"at": fr(st[10] + 1.0), "num": "2", "label": "Sofa"}, {"at": fr(st[10] + 1.5), "num": "3", "label": "Meja"}]},
 {"id": "f-set", "kind": "feature", **g(16), "image": im + "k-set.jpg", "pos": "50% 45%", "stat": "SET LENGKAP", "statSize": 92, "label": "bateri · charger · nozzle"},
 {"id": "p-tenang", "kind": "photo", **g(18), "image": im + "anak-lena.jpg", "pos": "50% 60%", "tag": "Anak & isteri tenang"},
 {"id": "t-harmoni", "kind": "title", **g(19), "kicker": "Rumah tangga", "title": "Harmoni", "sub": "hati tenang", "y": 330},
 {"id": "cta", "kind": "cta", "in": st[20], "buttonAt": fr(st[20] + .45), "pulseAt": fr(st[20] + 1.5), "kicker": "Vacuum kereta", "title": "Dagmara", "by": "cordless · set lengkap", "button": "Tekan beg kuning"}]
S = []
def sfx(kind, at, vol=None):
    f, lead, dur, v = {"w": ("whoosh", .13, .57, .25), "p": ("pop", .1, .72, .3), "i": ("impact-bass-1", .04, 2.1, .3), "s": ("sparkle", 0, 1.8, .22)}[kind]
    S.append({"file": f + ".mp3", "at": fr(at), "lead": lead, "dur": dur, "vol": vol or v})
sfx("w", .13); sfx("i", fr(st[1] + .8))
for i in (6, 11, 13, 15, 17, 20): sfx("w", st[i])
for i in (2, 3, 7, 8, 9, 16, 18): sfx("p", st[i] + .03)
for d in (.03, 1.0, 1.5): sfx("p", st[10] + d, .22)
sfx("i", st[4]); sfx("s", st[4] + .1); sfx("s", st[19] + .1); sfx("p", st[20] + .45)
E["sfx"] = S
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
for i, s in enumerate(E["edl"]): print(f"{st[i]:6.2f} {s['note']}")
print("aroll end", st[-1])
