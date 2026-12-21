#!/usr/bin/env python3
"""Expand edit.json `_shots` ([voice from, voice to, clip, clip in]) into gap-free `overlays`:
each shot runs until the next one starts, the last until the voice ends."""
import json, os
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "edit.json")
E = json.load(open(p, encoding="utf8"))
fr = lambda t: round(round(t * 30) / 30, 4)
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
def at(x):
    for a, b, st in segs:
        if a - 1e-6 <= x <= b + 1e-6: return fr(st + x - a)
    raise SystemExit(f"{x} not kept")
st = [at(s[0]) for s in E["_shots"]] + [t]
# a shot that opens a cut starts on the cut itself, not on the first word
for i, s in enumerate(E["_shots"]):
    for a, b, o in segs:
        if 0 <= st[i] - o <= 0.08: st[i] = o
st[0] = fr(sum(fr(fr(h["out"]) - fr(h["in"])) for h in E["hook"]["clips"]))
E["overlays"] = [{"mode": "full", "src": s[2], "in": s[3], "dur": fr(st[i + 1] - st[i]), "at": st[i]} for i, s in enumerate(E["_shots"])]
json.dump(E, open(p, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("hook", st[0], "first cut", segs[1][2], "voice end", t)
