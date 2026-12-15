#!/usr/bin/env python3
"""Cover / thumbnail 1080x1920 from a graded frame of the opening scene.
    python3 tools/thumbnail.py   -> renders/thumbnail.jpg (needs build/seg_A.mp4 from tools/build.py)
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(P)
W, H = 1080, 1920
F = "assets/fonts/"
GOLD = (214, 186, 120)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "7.5", "-i", "build/seg_A.mp4", "-frames:v", "1",
                "build/thumb_src.png"], check=True)
img = Image.open("build/thumb_src.png").convert("RGB")
# light film grain
noise = Image.effect_noise((W, H), 18).convert("RGB")
img = Image.blend(img, noise, 0.04)
img = img.convert("RGBA")

scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(scrim)
for y in range(860, H):
    a = int(225 * min(1, (y - 860) / 640) ** 1.2); d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
img = Image.alpha_composite(img, scrim)

def tracked(dd, cy, text, fnt, fill, track):
    ws = [dd.textlength(c, font=fnt) for c in text]
    x = (W - (sum(ws) + track * (len(text) - 1))) / 2
    for c, w in zip(text, ws):
        dd.text((x, cy), c, font=fnt, fill=fill, anchor="lm"); x += w + track

def draw(dd, white, gold):
    tracked(dd, 1150, "TAHFIZ", ImageFont.truetype(F + "Inter-700.ttf", 34), gold, 22)
    big = ImageFont.truetype(F + "EBGaramond-700.ttf", 150)
    dd.text((W / 2, 1290), "Bukan Sekadar", font=big, fill=white, anchor="mm")
    dd.text((W / 2, 1440), "Menghafaz.", font=big, fill=gold, anchor="mm")
    dd.line([(W / 2 - 80, 1560), (W / 2 + 80, 1560)], fill=gold, width=3)
    dd.text((W / 2, 1620), "Madrasah Uthmaniyah Smart Tahfiz",
            font=ImageFont.truetype(F + "EBGaramond-400.ttf", 50), fill=white, anchor="mm")
    tracked(dd, 1690, "PANITIA MEDIA 2026", ImageFont.truetype(F + "Inter-400.ttf", 26), gold, 8)

sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(sh), (0, 0, 0, 210), (0, 0, 0, 210))
sh = sh.filter(ImageFilter.GaussianBlur(10))
tx = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(tx), (255, 255, 255, 255), GOLD + (255,))
img = Image.alpha_composite(Image.alpha_composite(img, sh), tx).convert("RGB")
os.makedirs("renders", exist_ok=True)
img.save("renders/thumbnail.jpg", quality=93)
print("wrote renders/thumbnail.jpg")
