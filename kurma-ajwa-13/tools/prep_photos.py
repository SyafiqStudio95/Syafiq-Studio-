#!/usr/bin/env python3
"""Build the photo/clock shots g1-g4 and the card images.
    python3 tools/prep_photos.py <folder with Drive originals>      (run from the project folder)
g1 = digital clock 5:40 on a bedside table (drawn here, blinking colon), g2 = its close-up with a
heartbeat zoom, g3 = the glass jug photo at night, g4 = the breakfast table, blurred, at night."""
import glob, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
SRC, A, T = sys.argv[1], "assets/images/", tempfile.mkdtemp()
W, H = 1296, 2304
g = lambda p: Image.open(glob.glob(f"{glob.escape(SRC)}/{glob.escape(p)}*")[0]).convert("RGB")
def cover(im, cx=.5):
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = round((im.width - W) * cx), round((im.height - H) * .5); return im.crop((x, y, x + W, y + H))
def night(im, k=.42):
    im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(.45)).enhance(k)
    return ImageChops.multiply(im, Image.new("RGB", im.size, (150, 185, 255)))
SEG = {"5": "afgcd", "4": "fgbc", "0": "abcdef"}
def digit(d, x, y, w, h, t, on, col):
    m, k = h / 2, t / 2
    def hz(cy): return [(x + k + 5, cy), (x + t + 5, cy - k), (x + w - t - 5, cy - k), (x + w - k - 5, cy), (x + w - t - 5, cy + k), (x + t + 5, cy + k)]
    def vt(cx, a, b): return [(cx, a + 5), (cx + k, a + k + 5), (cx + k, b - k - 5), (cx, b - 5), (cx - k, b - k - 5), (cx - k, a + k + 5)]
    P = {"a": hz(y + k), "g": hz(y + m), "d": hz(y + h - k), "f": vt(x + k, y + k, y + m), "b": vt(x + w - k, y + k, y + m),
         "e": vt(x + k, y + m, y + h - k), "c": vt(x + w - k, y + m, y + h - k)}
    for s, p in P.items():
        if (s in on): d.polygon(p, fill=col)
def clock(colon, up=0):                                          # up = raise the table and clock
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        f = y / H; d.line([(0, y), (W, y)], fill=(int(9 + 8 * f), int(14 + 12 * f), int(30 + 16 * f)))
    win = Image.new("RGB", (W, H)); w = ImageDraw.Draw(win)          # soft moonlit window
    for x, y in ((760, 220), (1010, 220), (760, 560), (1010, 560)): w.rectangle([x, y, x + 220, y + 310], fill=(44, 66, 112))
    im = ImageChops.add(im, win.filter(ImageFilter.GaussianBlur(34)))
    d = ImageDraw.Draw(im); B = 1600 - up; d.rectangle([0, B, W, H], fill=(30, 20, 17)); d.rectangle([0, B, W, B + 8], fill=(66, 45, 36))
    x0, y0, x1, y1 = 178, B - 450, 1118, B
    d.rounded_rectangle([x0, y0, x1, y1], 58, fill=(16, 17, 21), outline=(52, 56, 68), width=5)
    d.rounded_rectangle([x0 + 38, y0 + 38, x1 - 38, y1 - 38], 34, fill=(7, 5, 6))
    lit = Image.new("RGB", (W, H)); l = ImageDraw.Draw(lit); col = (255, 74, 48); top, h = y0 + 88, 274
    for c, x in (("5", 290), ("4", 610), ("0", 840)): digit(l, x, top, 172, h, 34, SEG[c], col)
    if colon:
        for y in (top + 78, top + 172): l.rounded_rectangle([518, y, 552, y + 34], 8, fill=col)
    refl = lit.crop((0, B - 450, W, B)).transpose(Image.FLIP_TOP_BOTTOM); r = Image.new("RGB", (W, H)); r.paste(refl, (0, B + 4))
    im = ImageChops.add(im, ImageEnhance.Brightness(r.filter(ImageFilter.GaussianBlur(26))).enhance(.45))
    for rad, k in ((160, .8), (46, .6), (12, .5)): im = ImageChops.add(im, ImageEnhance.Brightness(lit.filter(ImageFilter.GaussianBlur(rad))).enhance(k))
    return ImageChops.lighter(im, lit.filter(ImageFilter.GaussianBlur(1)))
os.makedirs(A, exist_ok=True)
g("images _1_ _16_").save(A + "airsuam.jpg", quality=92)
for i, n in enumerate(("24513", "24525", "24539")):
    x = g("com.ss.android.ugc.trill_202612130" + n); x.thumbnail((1000, 1000)); x.save(f"{A}uhud{i + 1}.jpg", quality=88)
table = night(cover(g("depositphotos")).filter(ImageFilter.GaussianBlur(20)), .5)
jug = night(cover(g("images _1_ _16_"), .8).filter(ImageFilter.GaussianBlur(3)), .6)
clock(1).save(f"{T}/on.png"); clock(0).save(f"{T}/off.png"); clock(1, 325).save(f"{T}/near.png"); jug.save(f"{T}/g3.png"); table.save(f"{T}/g4.png")
def shot(name, inp, z, yc="ih/2-ih/zoom/2"):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inp, "-vf",
        f"fps=30,scale=2592:4608,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='{yc}':d=1:s=1080x1920:fps=30,format=yuv420p",
        "-t", "6", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-g", "30", f"assets/video/{name}.mp4"], check=True)
still = lambda p: ["-loop", "1", "-framerate", "30", "-t", "6", "-i", f"{T}/{p}.png"]
open(f"{T}/blink.txt", "w").write("".join(f"file '{T}/{n}.png'\nduration 0.5\n" for _ in range(7) for n in ("on", "off")))
blink = ["-f", "concat", "-safe", "0", "-i", f"{T}/blink.txt"]
BEAT = "1.12+0.05*exp(-9*mod(on/30,0.6))+0.03*exp(-9*mod(on/30+0.38,0.6))"
with ThreadPoolExecutor(2) as ex:
    list(ex.map(lambda a: shot(*a), [("g1", blink, "1+0.0010*on"),
        ("g2", still("near"), BEAT), ("g3", still("g3"), "1+0.0008*on"), ("g4", still("g4"), "1.12-0.0008*on")]))
