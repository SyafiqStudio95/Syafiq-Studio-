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
h, a = st[2], st[1]                 # hook = "Stop scroll kejap, kalau anda selalu welding."
c = fr((a + h) / 2)
E["hook"] = {"overVoice": True, "clips": [
    {"src": "c14", "in": 6.6, "out": fr(6.6 + a)}, {"src": "c15", "in": 2.9, "out": fr(2.9 + c - a)},
    {"src": "c13", "in": 1.75, "out": fr(1.75 + h - c), "crop": [1.35, 0, .55]}],
  "lines": [{"text": "STOP", "style": "slam", "y": 620, "in": .05, "out": a},
            {"text": "scroll kejap", "style": "question", "y": 780, "in": .4, "out": a},
            {"text": "Anda selalu", "style": "question", "y": 620, "in": fr(a + .03), "out": h},
            {"text": "WELDING?", "style": "slam", "y": 760, "in": fr(a + 1.0), "out": h}]}
# main demo = the clip the client asked for (c13 = VID_20261222_103704): lens clear, arc strikes at ARC, lens goes black
DEMO_SPEED, IN, ARC = .8, .05, .75
dm = {"speed": DEMO_SPEED, "crop": [1.35, 0, .55]}
demo = fr(st[9] + (ARC - IN) / DEMO_SPEED)
# (first cut, last cut, [(src, in, share, extra)...])
shots = [(2, 2, [("c3", 2.6, 1)]), (3, 3, [("c16", 13.1, 1)]),
  (4, 4, [("c10", 3.0, 1)]), (5, 5, [("c10", 8.0, 1)]),
  (6, 6, [("c14", 6.0, 1)]), (7, 7, [("c15", .8, 1)]), (8, 8, [("c13", 22.05, 1, {"crop": [1.2, .3, .8]})]),
  (9, 9, [("c13", IN, 1, dm)]),
  (10, 10, [("c3", 15.8, .5), ("c4", 4.0, .5)]), (11, 11, [("c3", 18.9, 1)]),
  (12, 12, [("c5", 3.0, 1)]), (13, 13, [("c8", 2.0, 1)]),
  (14, 14, [("c8", .3, 1)]), (15, 15, [("c12", 1.0, 1)]), (16, 16, [("c15", 3.2, 1)]),
  (17, 17, [("c14", 2.5, 1)]), (18, 18, [("c2", 9.0, .45), ("c16", 20.2, .55)]),
  (19, 19, [("c16", 17.2, 1)]), (20, 20, [("c9", 3.6, 1)])]
E["overlays"] = []
for i, j, L in shots:
    p, end = st[i], st[j + 1]; tot = end - p
    for k, (src, sin, share, *x) in enumerate(L):
        q = end if k == len(L) - 1 else fr(p + tot * share)
        E["overlays"].append({"mode": "full", "src": src, "in": sin, "at": p, "dur": fr(q - p), **(x[0] if x else {})}); p = q
E["tail"] = {"src": "c3", "in": 0.2, "dur": 1.6}
g = lambda i, j=None: {"in": st[i], "out": fr(st[(j or i) + 1] - .06)}
im = "assets/images/"
E["cards"] = [
 {"id": "title-main", "kind": "title", **g(2), "kicker": "Jaga mata", "title": "Spek Mata Solar", "sub": "untuk welding", "y": 330},
 {"id": "f-auto", "kind": "feature", **g(3), "image": im + "k-auto.jpg", "pos": "50% 50%", "stat": "AUTO GELAP", "statSize": 92, "label": "cerah jadi gelap sendiri"},
 {"id": "t-solar", "kind": "title", **g(4, 5), "kicker": "Tak payah cas", "title": "Kuasa Solar", "sub": "panel di atas kanta", "y": 330},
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
sfx("i", .05); sfx("w", a); sfx("i", fr(a + 1.0)); sfx("i", st[2]); sfx("s", st[2] + .1)
for i in (4, 6, 10, 12, 18, 19): sfx("w", st[i])
for i in (3, 17): sfx("p", st[i] + .03)
for i in (14, 15, 16): sfx("p", st[i] + .03, .22)
sfx("i", demo); sfx("s", st[18] + .1); sfx("p", st[20])
# real welding sound from the same clips, under the voice
def amb(f, i, vol): S.append({"file": f, "at": st[i], "lead": 0, "dur": fr(st[i + 1] - st[i]), "vol": vol})
amb("arka-contoh.mp3", 6, .5)
S.append({"file": "arka-demo.mp3", "at": st[9], "lead": 0, "dur": fr(st[10] - st[9]), "vol": .35})
E["sfx"] = S
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
for i, s in enumerate(E["edl"]): print(f"{st[i]:6.2f} {s['note']}")
print("aroll end", st[-1], "demo arc", demo)
