#!/usr/bin/env python3
"""Procedural space backdrop with Earth (no stock image): stars, soft nebula, a lit Earth with
oceans, continents, clouds, terminator and atmosphere glow. Writes assets/images/space-earth.jpg (1080x1920)."""
import os, numpy as np
from PIL import Image, ImageFilter
W, H = 1080, 1920
rng = np.random.default_rng(7)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def vnoise(p, seed):
    """3-D value noise: random values on an integer lattice, smoothstep-trilinear between them."""
    r = np.random.default_rng(seed); G = 64; lat = r.uniform(-1, 1, (G, G, G)).astype(np.float32)
    i0 = np.floor(p).astype(np.int64); f = p - i0; u = f * f * (3 - 2 * f)
    def g(dx, dy, dz):
        return lat[(i0[..., 0] + dx) % G, (i0[..., 1] + dy) % G, (i0[..., 2] + dz) % G]
    x00 = g(0, 0, 0) * (1 - u[..., 0]) + g(1, 0, 0) * u[..., 0]
    x10 = g(0, 1, 0) * (1 - u[..., 0]) + g(1, 1, 0) * u[..., 0]
    x01 = g(0, 0, 1) * (1 - u[..., 0]) + g(1, 0, 1) * u[..., 0]
    x11 = g(0, 1, 1) * (1 - u[..., 0]) + g(1, 1, 1) * u[..., 0]
    y0 = x00 * (1 - u[..., 1]) + x10 * u[..., 1]; y1 = x01 * (1 - u[..., 1]) + x11 * u[..., 1]
    return y0 * (1 - u[..., 2]) + y1 * u[..., 2]


def fbm(p, octaves=6, seed=0):
    v = np.zeros(p.shape[:-1], np.float32); amp, f = 0.6, 1.8
    for o in range(octaves):
        v += amp * vnoise(p * f + 17.3 * o, seed + o)
        amp *= 0.52; f *= 2.05
    return v

y, x = np.mgrid[0:H, 0:W].astype(np.float32)
# deep space ground + nebula
img = np.zeros((H, W, 3), np.float32)
img[:] = np.array([4, 6, 14]) / 255
q = np.stack([x / 700, y / 700, np.full_like(x, 0.3)], -1)
neb = np.clip(fbm(q, 5, 3) * 0.9 + 0.2, 0, 1) ** 2
img += neb[..., None] * np.array([0.10, 0.05, 0.16]) + (np.clip(fbm(q * 1.3, 4, 9), 0, 1) ** 2)[..., None] * np.array([0.02, 0.06, 0.10])
# stars
n = 1400; sx = rng.integers(0, W, n); sy = rng.integers(0, H, n); sb = rng.uniform(0.25, 1, n) ** 3
star = np.zeros((H, W), np.float32); star[sy, sx] = sb
big = Image.fromarray((star * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
star = np.maximum(star * 0.9, np.asarray(big, np.float32) / 255 * 2.2)
img += star[..., None] * np.array([0.95, 0.97, 1.0])
# Earth
cx, cy, R = 760, 560, 470
dx, dy = (x - cx) / R, (y - cy) / R; rr = dx * dx + dy * dy
inside = rr <= 1
dz = np.sqrt(np.clip(1 - rr, 0, 1))
# rotate the globe a little so continents sit nicely
a = 0.6; nx = dx * np.cos(a) + dz * np.sin(a); nz = -dx * np.sin(a) + dz * np.cos(a)
P = np.stack([nx, dy, nz], -1)
land = fbm(P, 7, 21); cloud = fbm(P * 1.7 + 3, 6, 42)
lat = np.abs(dy)
ocean = np.array([0.02, 0.12, 0.32])[None, None] * (0.75 + 0.35 * dz[..., None])
sm = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
dry = sm(land, 0.28, 0.42)[..., None]
landc = np.array([0.13, 0.30, 0.12]) * (1 - dry) + np.array([0.45, 0.38, 0.25]) * dry
ice = sm(lat, 0.78, 0.88)[..., None]
landc = landc * (1 - ice) + ice * np.array([0.9, 0.93, 0.96])
coast = sm(land, 0.08, 0.12)[..., None]
shelf = sm(land, -0.04, 0.09)[..., None] * (1 - coast)
surf = ocean * (1 - coast) + landc * coast + shelf * np.array([0.02, 0.10, 0.12])
cl = (sm(cloud, 0.08, 0.42) * 0.8)[..., None]
surf = surf * (1 - cl) + cl * np.array([0.95, 0.96, 0.98])
L = np.array([-0.75, -0.35, 0.55]); L /= np.linalg.norm(L)
lam = np.clip(dx * L[0] + dy * L[1] + dz * L[2], 0, 1)
shade = 0.04 + 0.96 * lam ** 0.8
spec = (np.clip(lam, 0, 1) ** 24 * (land <= 0.08))[..., None] * 0.35
earth = surf * shade[..., None] + spec
rim = np.clip(1 - dz, 0, 1) ** 3
earth += rim[..., None] * np.array([0.25, 0.5, 1.0]) * (0.25 + 0.75 * lam[..., None])
eimg = Image.fromarray((np.clip(earth, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
earth = np.asarray(eimg, np.float32) / 255
edge = np.clip((1 - np.sqrt(rr)) * R / 2.0, 0, 1)[..., None]  # anti-aliased limb
img = img * (1 - edge) + earth * edge
# atmosphere halo outside the disc
d = np.sqrt(rr); halo = np.clip(1 - (d - 1) / 0.12, 0, 1) ** 2 * (d > 1)
lit = np.clip(((dx * L[0] + dy * L[1]) / np.maximum(d, 1e-3)) * 0.8 + 0.4, 0.15, 1)
img += (halo * lit)[..., None] * np.array([0.25, 0.55, 1.0]) * 0.9
img = np.clip(img, 0, 1) ** (1 / 1.05)
Image.fromarray((img * 255).astype(np.uint8)).save(os.path.join(ROOT, "assets/images/space-earth.jpg"), quality=92)
print("wrote assets/images/space-earth.jpg")
