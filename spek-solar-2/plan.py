#!/usr/bin/env python3
"""Shots, cards and SFX for this ad, laid on the voice-over cuts -> edit.json. Run after make_edl.py."""
import json
E = json.load(open("edit.json", encoding="utf8")); look = json.load(open("look.json", encoding="utf8"))
fr = lambda t: round(round(t * 30) / 30, 4)
st, t = [], 0.0
for s in E["edl"]:
    st.append(t); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
st.append(t)
E["sources"] = {f"c{i}": f"assets/video/c{i}.mp4" for i in range(1, 17)}
E["theme"], E["grade"] = look["theme"], look["grade"]
h = st[2]; a, b = 1.2, st[1]       # hook = "Kaki DIY yang suka welding kat rumah, ni untuk anda."
c = fr((a + b) / 2)
E["hook"] = {"overVoice": True, "clips": [
    {"src": "c14", "in": 4.2667, "out": fr(4.2667 + a)}, {"src": "c15", "in": 3.0, "out": fr(3.0 + c - a)},
    {"src": "c14", "in": 6.8, "out": fr(6.8 + b - c)}, {"src": "c4", "in": 7.1, "out": fr(7.1 + h - b)}],
  "lines": [{"text": "Kaki", "style": "question", "y": 620, "in": .05, "out": a},
            {"text": "DIY", "style": "slam", "y": 760, "in": .35, "out": a},
            {"text": "Suka welding", "style": "question", "y": 620, "in": fr(a + .03), "out": b},
            {"text": "KAT RUMAH", "style": "slam", "y": 760, "in": 1.9, "out": b},
            {"text": "Ni untuk", "style": "question", "y": 1020, "in": fr(b + .03), "out": h},
            {"text": "ANDA!", "style": "slam", "y": 1130, "in": fr(b + .5), "out": h}]}
# main demo, c13: lens clear (20.45), then the second arc strikes at 22.07 and the lens stays dark to 23.77
DEMO_SPEED, LEAD, IN2, ARC = .78, .5, 21.75, 22.07
cutin = fr(st[9] + LEAD); demo = fr(cutin + (ARC - IN2) / DEMO_SPEED)
auto = fr(st[3] + .4)               # first arc of c13 (0.75 s) under "auto gelap"
dm = {"speed": DEMO_SPEED, "crop": [1.2, .3, .8]}; L9 = LEAD / (st[10] - st[9])
# (first cut, last cut, [(src, in, share, extra)...])
shots = [(2, 2, [("c3", .3, 1)]), (3, 3, [("c13", .35, 1, {"crop": [1.2, 0, 1]})]),
  (4, 4, [("c10", 1.2, 1)]), (5, 5, [("c9", 4.0, 1)]),
  (6, 6, [("c14", 5.4, 1)]), (7, 7, [("c15", .3, 1)]), (8, 8, [("c14", 7.75, 1)]),
  (9, 9, [("c13", 20.45, L9, dm), ("c13", IN2, 1 - L9, dm)]),
  (10, 10, [("c3", 14.9, .5), ("c4", 5.0, .5)]), (11, 11, [("c9", 5.75, 1)]),
  (12, 12, [("c6", 3.9, 1)]), (13, 13, [("c8", 1.0, 1)]),
  (14, 14, [("c8", 5.0, 1)]), (15, 15, [("c12", 3.7, 1)]), (16, 16, [("c15", 3.9, 1)]),
  (17, 17, [("c14", 1.4, 1)]), (18, 18, [("c2", 1.0, .45), ("c16", 17.0, .55)]),
  (19, 20, [("c10", 11.6, 1)])]
E["overlays"] = []
for i, j, L in shots:
    p, end = st[i], st[j + 1]; tot = end - p
    for k, (src, sin, share, *x) in enumerate(L):
        q = end if k == len(L) - 1 else fr(p + tot * share)
        E["overlays"].append({"mode": "full", "src": src, "in": sin, "at": p, "dur": fr(q - p), **(x[0] if x else {})}); p = q
E["tail"] = {"src": "c3", "in": 2.1, "dur": 1.6}
g = lambda i, j=None: {"in": st[i], "out": fr(st[(j or i) + 1] - .06)}
im = "assets/images/"
E["cards"] = [
 {"id": "title-main", "kind": "title", **g(2), "kicker": "Jaga mata", "title": "Spek Mata Solar", "sub": "untuk welding", "y": 330},
 {"id": "t-auto", "kind": "title", **g(3), "kicker": "Kanta", "title": "Auto Gelap", "sub": "cerah jadi gelap sendiri", "y": 330},
 {"id": "f-solar", "kind": "feature", **g(4, 5), "image": im + "k-solar.jpg", "pos": "50% 50%", "stat": "KUASA SOLAR", "statSize": 84, "label": "tak payah cas"},
 {"id": "p-demo", "kind": "phase", **g(9), "switch": demo, "kicker": "Demo sebenar", "before": "Kanta cerah", "after": "Terus gelap"},
 {"id": "t-laras", "kind": "title", **g(10), "kicker": "Tangkai", "title": "Boleh Laras", "sub": "ikut selesa kepala", "y": 330},
 {"id": "t-tali", "kind": "title", **g(12, 13), "kicker": "Tak nak tangkai?", "title": "Tukar Tali", "sub": "ikut kesesuaian anda", "y": 330},
 {"id": "tri-guna", "kind": "trilogy", **g(14, 16), "head": "Senang guna", "items": [
   {"at": st[14], "num": "1", "label": "Pakai"}, {"at": st[15], "num": "2", "label": "Laras"}, {"at": st[16], "num": "3", "label": "Kerja"}]},
 {"id": "p-bengkel", "kind": "photo", **g(17), "image": im + "bengkel.jpg", "pos": "50% 50%", "tag": "Bengkel & DIY"},
 {"id": "t-berbaloi", "kind": "title", **g(18), "kicker": "Harga murah", "title": "Berbaloi", "sub": "untuk jaga mata", "y": 330},
 {"id": "cta", "kind": "cta", "in": st[19], "buttonAt": st[20], "pulseAt": fr(st[20] + 1.0), "kicker": "Nak cuba?", "title": "Spek Mata Solar", "by": "auto gelap · tak payah cas", "button": "Tekan beg kuning"}]
S = []
def sfx(kind, at, vol=None):
    f, lead, dur, v = {"w": ("whoosh", .13, .57, .25), "p": ("pop", .1, .72, .3), "i": ("impact-bass-1", .04, 2.1, .3), "s": ("sparkle", 0, 1.8, .22)}[kind]
    S.append({"file": f + ".mp3", "at": fr(at), "lead": lead, "dur": dur, "vol": vol or v})
sfx("w", .13); sfx("w", a); sfx("i", 1.9); sfx("i", fr(st[1] + .5)); sfx("i", auto, .22); sfx("i", st[2]); sfx("s", st[2] + .1)
for i in (3, 6, 10, 12, 18, 19): sfx("w", st[i])
for i in (4, 17): sfx("p", st[i] + .03)
for i in (14, 15, 16): sfx("p", st[i] + .03, .22)
sfx("i", demo); sfx("s", st[18] + .1); sfx("p", st[20])
# real welding sound from the same clips, under the voice
def amb(f, i, vol): S.append({"file": f, "at": st[i], "lead": 0, "dur": fr(st[i + 1] - st[i]), "vol": vol})
amb("arka-contoh.mp3", 6, .5)
S.append({"file": "arka-demo.mp3", "at": cutin, "lead": 0, "dur": fr(st[10] - cutin), "vol": .5})
E["sfx"] = S
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
for i, s in enumerate(E["edl"]): print(f"{st[i]:6.2f} {s['note']}")
print("aroll end", st[-1], "demo arc", demo)
