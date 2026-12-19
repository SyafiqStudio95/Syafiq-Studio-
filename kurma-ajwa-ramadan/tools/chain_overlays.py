#!/usr/bin/env python3
"""Turn edit.json `shots` into full-frame `overlays` whose durations chain in FILM time (after the cuts),
so b-roll covers the whole voice-over from the end of the hook to the end of the A-roll."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json"); E = json.load(open(P, encoding="utf8"))
fr = lambda t: round(round(t * 30) / 30, 4)
t, segs = 0.0, []
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
END = t
def film(st):
    for a, b, f in segs:
        if a - 1e-6 <= st <= b + 1e-6: return fr(f + st - a)
    return min(f for a, b, f in segs if a > st)
ov = []
sh = E["shots"]
for i, (st, src, cin) in enumerate(sh):
    a = film(st); b = film(sh[i + 1][0]) if i + 1 < len(sh) else END
    ov.append({"mode": "full", "src": src, "in": cin, "dur": fr(b - a), "at": ["c1", st]})
E["overlays"] = ov
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(ov), "overlays, A-roll ends", END, "first overlay at film", film(sh[0][0]))
