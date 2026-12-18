#!/usr/bin/env python3
"""Turn product stills into 1080x1920 b-roll clips (this project has no footage, only a voice-over).

    python3 tools/stills.py

Each assets/images/<name>.jpg becomes assets/video/<key>.mp4 (10 s, 30 fps, silent): a blurred,
darkened copy of the image fills the frame and the sharp image sits at full width in the upper
middle with a slow push-in. Keys and framing are in STILLS below; sources.json/edit.json refer to them.
"""
import os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR, FPS = 10, 30
# key: (image, top of the sharp image in px, push-in direction "in"/"out")
STILLS = {
    "b1": ("i1-orang.jpg", 300, "in"),
    "b2": ("i2-receiver.jpg", 330, "out"),
    "b3": ("i3-laptop.jpg", 330, "in"),
    "b4": ("i4-stres.jpg", 0, "in"),     # landscape: fills the frame
    "b5": ("i5-warna.jpg", 300, "in"),
    "b6": ("i6-ringan.jpg", 300, "out"),
    "b7": ("i7-dpi.jpg", 300, "in"),
    "b8": ("i8-senyap.jpg", 300, "out"),
    "b9": ("i9-dual.jpg", 300, "in"),
    "b10": ("i10-port.jpg", 300, "out"),
    # same stills set low, leaving the top clear for title cards and the CTA
    "b11": ("i5-warna.jpg", 700, "in"),
    "b12": ("i6-ringan.jpg", 700, "out"),
}

import sys
for key, (img, top, way) in STILLS.items():
    if sys.argv[1:] and key not in sys.argv[1:]:
        continue
    src = os.path.join(ROOT, "assets/images", img)
    out = os.path.join(ROOT, "assets/video", f"{key}.mp4")
    n = DUR * FPS
    # zoom 1.0 -> 1.08 (or back) over the clip, done on a 2x canvas so the motion is smooth
    z = f"(1+0.08*on/{n})" if way == "in" else f"(1.08-0.08*on/{n})"
    if top == 0:
        fg = (f"[0:v]scale=-2:3840,crop=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps={FPS}[v]")
        fc = fg
    else:
        fc = (f"[0:v]split[s1][s2];[s1]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,"
              f"eq=brightness=-0.12:saturation=1.1,setsar=1[bg];"
              f"[s2]scale=2160:-2,setsar=1,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:"
              f"s=1080x1080:fps={FPS}[fg];"
              f"[bg][fg]overlay=0:{top}:shortest=1[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", str(DUR), "-i", src, "-filter_complex", fc,
                    "-map", "[v]", "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                    "-g", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-colorspace", "bt709", "-an", out], check=True)
    print(key, "<-", img)
