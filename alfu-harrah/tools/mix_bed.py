#!/usr/bin/env python3
"""Bake the sad sound bed (edit.json "bed": heartbeat, sad pad, bell) into the A-roll audio.
Baked rather than placed as <audio> clips, so the live preview always plays it (the
preview player was not starting the long sfx clips). Run after tools/cut.py:

    python3 tools/cut.py && python3 tools/mix_bed.py && python3 tools/build.py
Needs a single A-roll run starting at film 0 (voice-only edit, hook over voice).
"""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(ROOT, "edit.json"), encoding="utf8"))
fr = lambda t: round(round(t * 30) / 30, 4)
segs, t = [], 0.0
for s in E["edl"]:
    segs.append((s["src"], s["in"], s["out"], t)); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
def at(x):
    if isinstance(x, (int, float)): return fr(x)
    src, st = x; best = None
    for sv, a, b, start in segs:
        if sv == src and a - 1e-6 <= st <= b + 1e-6: return fr(start + st - a)
        if sv == src and st < a and (best is None or a < best[0]): best = (a, start)
    return best[1]
aroll = os.path.join(ROOT, "assets/video/aroll_r0.mp4")
tmp = aroll + ".tmp.mp4"
bed = E.get("bed", [])
ins, flt = ["-i", aroll], []
for k, b in enumerate(bed):
    ins += ["-i", os.path.join(ROOT, "assets/sfx", b["file"])]
    ms = int(round(at(b["at"]) * 1000))
    flt.append(f"[{k + 1}:a]atrim=0:{b['dur']},volume={b['vol']},adelay={ms}|{ms}[b{k}]")
    print(f"{b['file']}: film {ms / 1000:.2f}s vol {b['vol']}")
mixin = "[0:a]" + "".join(f"[b{k}]" for k in range(len(bed)))
flt.append(f"{mixin}amix=inputs={len(bed) + 1}:duration=first:normalize=0[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", tmp], check=True)
os.replace(tmp, aroll)
