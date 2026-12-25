#!/usr/bin/env python3
"""Anatolia LUT (Syafiq Studio Cinematic): soft S-curve, warm honey on the marble highlights,
teal in the shadows, richer autumn leaves, and the overcast blue sky calmed to steel.
All weights are smooth (no keyed edges). Writes grading/teal-amber.cube (33^3)."""
import colorsys, math, os
N = 33
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "grading", "teal-amber.cube")
def bump(h, c, w):
    d = abs(((h - c + 180) % 360) - 180)
    return 0.5 * (1 + math.cos(math.pi * d / w)) if d < w else 0.0
def ss(x, a, b):
    t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
L = ['TITLE "anatolia"', f"LUT_3D_SIZE {N}", "DOMAIN_MIN 0 0 0", "DOMAIN_MAX 1 1 1"]
cl = lambda x: min(1.0, max(0.0, x))
for bi in range(N):
    for gi in range(N):
        for ri in range(N):
            r, g, b = ri / (N - 1), gi / (N - 1), bi / (N - 1)
            h, s, v = colorsys.rgb_to_hsv(r, g, b); hd = h * 360
            w = ss(s, 0.10, 0.5) * ss(v, 0.06, 0.3)
            sky, leaf, grn = bump(hd, 212, 50) * w, bump(hd, 42, 34) * w, bump(hd, 100, 50) * w
            s2 = s * (1 - 0.30 * sky) * (1 + 0.20 * leaf) * (1 - 0.18 * grn)
            v2 = v * (1 - 0.08 * sky) * (1 + 0.03 * leaf) * (1 - 0.05 * grn)
            h2 = ((hd - 10 * sky - 4 * leaf - 14 * grn) / 360) % 1.0
            c = colorsys.hsv_to_rgb(h2, cl(s2), cl(v2))
            c = [x + 0.30 * (ss(x, -0.02, 1.02) - x) for x in c]             # soft S-curve
            y = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
            hi, lo = ss(y, 0.35, 0.85) * (1 - 0.6 * ss(y, 0.9, 1.0)), 1 - ss(y, 0.05, 0.42)
            lo *= ss(y, 0.0, 0.10)
            c = [c[0] + 0.030 * hi - 0.022 * lo, c[1] + 0.006 * hi + 0.004 * lo, c[2] - 0.040 * hi + 0.018 * lo]
            L.append("%.6f %.6f %.6f" % tuple(cl(x) for x in c))
open(out, "w").write("\n".join(L) + "\n"); print("wrote", os.path.relpath(out))
