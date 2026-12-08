#!/usr/bin/env python3
"""Cover v2: 'cikgu cuti, lupa beli hiasan kelas' — cartoon teacher + thought bubble, before/after doors."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Poppins-{w}.woff2", s)
def fit(p, w, h, cy=.5):
    im = Image.open(p).convert("RGB"); r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
def rounded(im, rad, border=0, bc="white"):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), rad, fill=255)
    out = Image.new("RGBA", im.size); out.paste(im, (0, 0), m)
    if border: ImageDraw.Draw(out).rounded_rectangle((0, 0, im.width - 1, im.height - 1), rad, outline=bc, width=border)
    return out
def shadow_paste(c, im, xy, rot=0, blur=24):
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", (im.width + 80, im.height + 80), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (40, 55), im.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    c.alpha_composite(sh, (xy[0] - 40, xy[1] - 40)); c.alpha_composite(im, xy)
# background: empty classroom, dim + soft
bg = fit("assets/images/cuti.jpg", W, H).filter(ImageFilter.GaussianBlur(6))
bg = ImageEnhance.Brightness(bg).enhance(.45).convert("RGBA")
tint = Image.new("RGBA", (W, H), (20, 14, 40, 110)); c = Image.alpha_composite(bg, tint)
d = ImageDraw.Draw(c)
def ctext(y, s, f, fill, stroke=0, sc="#000", x=None):
    w = d.textlength(s, font=f); d.text(((W - w) / 2 if x is None else x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
ctext(200, "CUTI SEKOLAH…", F(800, 64), "#ffd23f", 4, "#1d1400")
ctext(290, "Cikgu LUPA beli", F(800, 104), "white", 6)
ctext(410, "hiasan kelas?!", F(800, 120), "#ffd23f", 7, "#1d1400")
# teacher card, tilted, with thought bubble
t = rounded(fit("assets/images/cikgu_clean.jpg", 470, 470, .45), 44, 10)
shadow_paste(c, t, (110, 600), rot=-4)
d = ImageDraw.Draw(c)
bx = (600, 640, 1000, 880)
for (x, y, r) in [(600, 900, 24), (568, 945, 14)]:
    d.ellipse((x - r, y - r, x + r, y + r), fill="white")
d.rounded_rectangle(bx, 120, fill="white")
f1, f2 = F(800, 72), F(600, 40)
for s, f, y, col in [("Alamak!", f1, 675, "#ff5a5f"), ("hiasan kelas", f2, 768, "#1d1400"), ("belum beli…", f2, 815, "#1d1400")]:
    w = d.textlength(s, font=f); d.text(((bx[0] + bx[2] - w) / 2, y), s, font=f, fill=col)
# before / after doors
pw, ph = 330, 470
for i, (p, lab, col, rot, x) in enumerate([(f"{S}/th_a8.jpg", "SEBELUM", "#ff5a5f", -3, 150), (f"{S}/th_a1.jpg", "SELEPAS", "#3ecf6a", 3, 600)]):
    im = rounded(fit(p, pw, ph, .4), 30, 8)
    shadow_paste(c, im, (x, 1130), rot=rot)
    d = ImageDraw.Draw(c); f = F(800, 40); w = d.textlength(lab, font=f)
    cx = x + pw // 2 + 10; d.rounded_rectangle((cx - w / 2 - 26, 1090, cx + w / 2 + 26, 1160), 35, fill=col)
    d.text((cx - w / 2, 1098), lab, font=f, fill="white")
# arrow between
d.polygon([(500, 1330), (560, 1370), (500, 1410)], fill="#ffd23f")
d.rectangle((462, 1355, 505, 1385), fill="#ffd23f")
f = F(800, 62); s = "SET KECERIAAN KELAS 2027"; tw = d.textlength(s, font=f)
x0 = (W - tw) / 2 - 40; d.rounded_rectangle((x0, 1660, W - x0, 1780), 60, fill="#ffd23f")
ctext(1677, s, f, "#1d1400")
c.convert("RGB").save(OUT, quality=92); print(OUT)
