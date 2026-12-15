#!/usr/bin/env python3
"""Film look LUT for the Madrasah Uthmaniyah piece.

- Lime-green uniforms pulled down to a deep emerald (less saturation, hue toward teal, a touch darker).
- Sky / cyan toward a quiet teal.
- Skin and warm tones kept, a little richer.
- Soft film S-curve: lifted blacks, rolled-off highlights.
- Split tone: teal in the shadows, warm amber in the highlights.
Every hue change is weighted by the pixel's saturation, so greys and skin stay smooth.
Writes grading/film.cube (33^3).
"""
import colorsys, math, os
N = 33
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "grading", "film.cube")

def bump(h, c, w):
    d = abs(((h - c + 180) % 360) - 180)
    return 0.5 * (1 + math.cos(math.pi * d / w)) if d < w else 0.0

def ss(x, a, b):
    t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)

def curve(x):  # film S-curve, black lift 0.035, highlight roll to 0.955
    s = x + 0.22 * math.sin(2 * math.pi * x) * -0.25   # gentle S
    s = min(1, max(0, s))
    s = 0.5 + (s - 0.5) * 1.08
    s = min(1, max(0, s))
    return 0.035 + s * (0.955 - 0.035)

lines = ['TITLE "film"', f"LUT_3D_SIZE {N}", "DOMAIN_MIN 0 0 0", "DOMAIN_MAX 1 1 1"]
for bi in range(N):
    for gi in range(N):
        for ri in range(N):
            r, g, b = ri / (N - 1), gi / (N - 1), bi / (N - 1)
            h, s, v = colorsys.rgb_to_hsv(r, g, b)
            hd = h * 360
            ws = ss(s, 0.10, 0.50)
            gr = bump(hd, 115, 50) * ws        # greens / lime
            cy = bump(hd, 200, 35) * ws        # sky / cyan
            sk = bump(hd, 28, 25) * ws         # skin / amber
            s2 = s * (1 - 0.55 * gr) * (1 - 0.30 * cy) * (1 + 0.06 * sk)
            v2 = v * (1 - 0.14 * gr) * (1 - 0.06 * cy)
            h2 = (hd + 18 * gr - 8 * cy) / 360 % 1.0
            s2 *= 0.90                          # overall a little muted
            r2, g2, b2 = colorsys.hsv_to_rgb(h2, min(1, s2), min(1, v2))
            r2, g2, b2 = curve(r2), curve(g2), curve(b2)
            # split tone by luminance
            y = 0.2126 * r2 + 0.7152 * g2 + 0.0722 * b2
            sh = (1 - ss(y, 0.05, 0.5)); hi = ss(y, 0.5, 0.95)
            r2 += -0.020 * sh + 0.030 * hi
            g2 += 0.006 * sh + 0.010 * hi
            b2 += 0.026 * sh - 0.030 * hi
            lines.append(" ".join(f"{min(1, max(0, c)):.6f}" for c in (r2, g2, b2)))
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w").write("\n".join(lines) + "\n")
print("wrote", out)
