#!/usr/bin/env python3
"""Cover / thumbnail 1080x1920 from a graded segment. Run from the project folder after build.py:
    python3 tools/thumbnail.py   -> renders/thumbnail.jpg
edit.json "thumbnail": {"segment": "A", "at": 7.5, "kicker": "TAHFIZ", "line1": "Bukan Sekadar",
                        "line2": "Menghafaz.", "sub": "Nama institusi", "credit": "PANITIA MEDIA 2026"}
"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

E = json.load(open("edit.json")); T = E["thumbnail"]
W, H = 1080, 1920; F = "assets/fonts/"
GOLD = tuple(E.get("accent", [214, 186, 120]))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(T.get("at", 1)), "-i", f"build/seg_{T['segment']}.mp4",
                "-frames:v", "1", "build/thumb_src.png"], check=True)
img = Image.open("build/thumb_src.png").convert("RGB")
img = Image.blend(img, Image.effect_noise((W, H), 18).convert("RGB"), 0.04).convert("RGBA")
scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(scrim)
for y in range(860, H):
    d.line([(0, y), (W, y)], fill=(0, 0, 0, int(225 * min(1, (y - 860) / 640) ** 1.2)))
img = Image.alpha_composite(img, scrim)

def tracked(dd, cy, text, fnt, fill, track):
    ws = [dd.textlength(c, font=fnt) for c in text]
    x = (W - (sum(ws) + track * (len(text) - 1))) / 2
    for c, w in zip(text, ws):
        dd.text((x, cy), c, font=fnt, fill=fill, anchor="lm"); x += w + track

def draw(dd, white, gold):
    if T.get("kicker"): tracked(dd, 1150, T["kicker"], ImageFont.truetype(F + "Inter-700.ttf", 34), gold, 22)
    big = ImageFont.truetype(F + "EBGaramond-700.ttf", T.get("size", 150))
    dd.text((W / 2, 1290), T["line1"], font=big, fill=white, anchor="mm")
    dd.text((W / 2, 1440), T["line2"], font=big, fill=gold, anchor="mm")
    dd.line([(W / 2 - 80, 1560), (W / 2 + 80, 1560)], fill=gold, width=3)
    if T.get("sub"): dd.text((W / 2, 1620), T["sub"], font=ImageFont.truetype(F + "EBGaramond-400.ttf", 50), fill=white, anchor="mm")
    if T.get("credit"): tracked(dd, 1690, T["credit"], ImageFont.truetype(F + "Inter-400.ttf", 26), gold, 8)

sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(sh), (0, 0, 0, 210), (0, 0, 0, 210))
tx = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(tx), (255, 255, 255, 255), GOLD + (255,))
img = Image.alpha_composite(Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(10))), tx).convert("RGB")
img.save("renders/thumbnail.jpg", quality=93); print("wrote renders/thumbnail.jpg")
