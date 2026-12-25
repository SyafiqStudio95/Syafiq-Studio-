#!/usr/bin/env python3
"""Rebuild the photo shots g1-g5 and card images from the downloaded Drive folder.
    python3 tools/prep_photos.py <folder with originals>      (run from the project folder)"""
import glob, os, subprocess, sys, tempfile
from PIL import Image, ImageEnhance, ImageFilter
SRC, A, T = sys.argv[1], "assets/images/", tempfile.mkdtemp()
W, H = 1296, 2304
g = lambda p: Image.open(glob.glob(f"{SRC}/{p}*")[0]).convert("RGB")
def cover(im, cx=.5):
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = round((im.width - W) * cx), round((im.height - H) * .5); return im.crop((x, y, x + W, y + H))
sharp = lambda i: i.filter(ImageFilter.UnsharpMask(3, 70, 2))
blur = lambda i: ImageEnhance.Brightness(cover(i).filter(ImageFilter.GaussianBlur(26))).enhance(.62)
night, day, table, kids = g("obj44188770"), g("TRAFIK"), g("depositphotos"), g("sejumlah")
os.makedirs(A, exist_ok=True)
table.save(A + "hidangan.jpg", quality=92); kids.save(A + "tunggu.jpg", quality=92)
for i, n in enumerate(("24513", "24525", "24539")):
    x = g("com.ss.android.ugc.trill_202612130" + n); x.thumbnail((1000, 1000)); x.save(f"{A}uhud{i + 1}.jpg", quality=88)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "19.5", "-i", f"{SRC}/VID_20261213_022717.mp4", "-frames:v", "1",
                "-vf", "crop=iw:iw,scale=900:-1", "-q:v", "3", A + "isi.jpg"], check=True)
for name, im, z in (("g1", sharp(cover(night, .42)), "1+0.0011*on"), ("g2", sharp(cover(night, .62)), "1.2-0.0011*on"),
                    ("g3", sharp(cover(day, .70)), "1+0.0009*on"), ("g4", blur(table), "1+0.0006*on"), ("g5", blur(kids), "1+0.0006*on")):
    p = f"{T}/{name}.png"; im.save(p)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "6", "-i", p, "-vf",
        f"scale=2592:4608,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,format=yuv420p",
        "-t", "6", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-g", "30", f"assets/video/{name}.mp4"], check=True)
