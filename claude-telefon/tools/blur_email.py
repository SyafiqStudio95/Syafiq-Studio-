#!/usr/bin/env python3
"""Blur the e-mail address found by tools/find_email.py in the baked runs (in place).
Run after tools/cut.py:   python3 tools/blur_email.py
Hits 1/3 s apart at about the same place are merged into one box held from 0.4 s before to 0.4 s after."""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = json.load(open(os.path.join(ROOT, "transcript", "email_hits.json")))
for run, hits in H.items():
    if not hits:
        continue
    groups = []  # [t0, t1, x0, y0, x1, y1]
    for t, x, y, w, h in sorted(hits):
        for g in groups:
            if t - g[1] <= 0.7 and abs(y - g[3]) < 80:
                g[1] = max(g[1], t); g[2] = min(g[2], x); g[3] = min(g[3], y); g[4] = max(g[4], x + w); g[5] = max(g[5], y + h)
                break
        else:
            groups.append([t, t, x, y, x + w, y + h])
    src = os.path.join(ROOT, "assets", "video", f"aroll_{run}.mp4")
    tmp = src[:-4] + ".blur.mp4"
    chain, last = [], "0:v"
    for k, (t0, t1, x0, y0, x1, y1) in enumerate(groups):
        x0 = max(162, x0 - 24); y0 = max(150, y0 - 60); x1 = min(918, x1 + 24); y1 = min(1830, y1 + 30)
        w, h = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
        en = f"between(t,{max(0, t0 - 0.4):.2f},{t1 + 0.4:.2f})"
        chain.append(f"[{last}]split[b{k}][m{k}];[m{k}]crop={w}:{h}:{x0}:{y0},boxblur=18:3[z{k}];[b{k}][z{k}]overlay={x0}:{y0}:enable='{en}'[o{k}]")
        last = f"o{k}"
        print(run, f"{t0 - 0.4:.1f}-{t1 + 0.4:.1f}s box {x0},{y0} {w}x{h}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(chain), "-map", f"[{last}]", "-map", "0:a",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                    "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, src)
