#!/usr/bin/env python3
"""Warm cinematic LUT for the MUST dinner footage (baked with ffmpeg lut3d).
- soft film curve: lifted blacks, gentle roll-off in highlights
- teal in shadows, amber in highlights (split tone, weighted by luma)
- the neon uniform green is calmed (less saturation, nudged toward olive)
- skin hues (15-45 deg) are protected
Writes grading/must-warm.cube (33^3)."""
import colorsys, math, os
N = 33
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "grading", "must-warm.cube")
def bump(h, c, w):
    d = abs(((h - c + 180) % 360) - 180)
    return 0.5 * (1 + math.cos(math.pi * d / w)) if d < w else 0.0
def ss(x, a, b):
    t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def curve(x):  # lifted toe + soft shoulder + slight S
    y = x + 0.10 * math.sin(math.pi * x) * (x - 0.5) * 2 * 0.5
    y = 0.035 + (0.975 - 0.035) * y
    return min(1, max(0, y))
L = ['TITLE "must-warm"', f"LUT_3D_SIZE {N}", "DOMAIN_MIN 0 0 0", "DOMAIN_MAX 1 1 1"]
for bi in range(N):
    for gi in range(N):
        for ri in range(N):
            r, g, b = ri / (N - 1), gi / (N - 1), bi / (N - 1)
            h, s, v = colorsys.rgb_to_hsv(r, g, b); hd = h * 360
            ws = ss(s, 0.10, 0.5) * ss(v, 0.06, 0.3)
            gr = bump(hd, 120, 45) * ws          # uniform green
            sk = bump(hd, 28, 22) * ws           # skin / warm
            bl = bump(hd, 210, 40) * ws          # blue walls / cold LEDs
            s2 = s * (1 - 0.22 * gr) * (1 - 0.30 * bl) * (1 + 0.06 * sk)
            h2 = (hd - 10 * gr - 6 * bl) / 360 % 1.0
            r2, g2, b2 = colorsys.hsv_to_rgb(h2, min(1, s2), v)
            lum = 0.2126 * r2 + 0.7152 * g2 + 0.0722 * b2
            sh, hi = (1 - ss(lum, 0.0, 0.45)), ss(lum, 0.5, 1.0)
            r2 += -0.018 * sh + 0.030 * hi
            g2 += 0.006 * sh + 0.010 * hi
            b2 += 0.020 * sh - 0.030 * hi
            L.append(" ".join(f"{curve(min(1, max(0, c))):.6f}" for c in (r2, g2, b2)))
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w").write("\n".join(L) + "\n"); print("wrote", out)
