#!/usr/bin/env python3
"""Cover image 1080x1920: collage of the real set (door, rules, birthday chart, roster) + hook text."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = sys.argv[1]; OUT = sys.argv[2]
W, H = 1080, 1920
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Poppins-{w}.woff2", s)
def fit(p, w, h, cy=.5):
    im = Image.open(p).convert("RGB"); r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
c = Image.new("RGB", (W, H), "#12101f")
# left: tall welcome door; right: stacked rules / birthday / roster
c.paste(fit(f"{S}/th_a1.jpg", 540, 1920, .5), (0, 0))
for i, (n, cy) in enumerate([("a2", .3), ("a5", .35), ("a4", .3)]):
    c.paste(fit(f"{S}/th_{n}.jpg", 540, 640, cy), (540, i * 640))
# darken top & bottom for text
g = Image.new("L", (1, H))
for y in range(H):
    t = y / H
    g.putpixel((0, y), int(255 * max(0, (0.55 - t) / 0.55) ** 1.2 * .88 + 255 * max(0, (t - .62) / .38) ** 1.3 * .9))
shade = Image.new("RGB", (W, H), "#0d0a1a"); c = Image.composite(shade, c, g.resize((W, H)))
d = ImageDraw.Draw(c)
def ctext(y, s, f, fill, stroke=0, sc="#000"):
    w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
ctext(250, "ALAMAK!", F(800, 190), "#ffd23f", 8, "#1d1400")
ctext(480, "Hiasan kelas", F(800, 104), "white", 5)
ctext(600, "belum beli?", F(800, 104), "white", 5)
# yellow pill
f = F(800, 66); s = "SET KECERIAAN KELAS 2027"; tw = d.textlength(s, font=f)
x0 = (W - tw) / 2 - 44; d.rounded_rectangle((x0, 1290, W - x0, 1420), 65, fill="#ffd23f")
ctext(1310, s, f, "#1d1400")
ctext(1460, "43 design · ready stock · kalis air", F(600, 50), "white", 3)
c.save(OUT, quality=92); print(OUT)
