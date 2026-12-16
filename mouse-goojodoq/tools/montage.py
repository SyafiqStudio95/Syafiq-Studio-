#!/usr/bin/env python3
"""Voice-over-only project: bake the A-roll source c1.mp4 from the VO recording plus a
montage of the product footage (f*.mp4, from toolkit/prep.sh), timed on VO time.

edit.json "montage": {"vo": <audio path>, "shots": [{"at": vo_time, "src": "f2", "in": t}, ...]}
Each shot runs until the next shot's "at" (the last until the end of the VO).
Then: python3 tools/cut.py && python3 tools/build.py   (the edl cuts c1 = VO time)
"""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(ROOT, "edit.json"), encoding="utf8"))
M = E["montage"]; FPS = 30
vo = os.path.join(ROOT, M["vo"])
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo]))
shots = M["shots"]; parts, labels, ins = [], "", []
for k, s in enumerate(shots):
    end = shots[k + 1]["at"] if k + 1 < len(shots) else dur
    d = round(round((end - s["at"]) * FPS) / FPS, 4)
    ins += ["-ss", str(s["in"]), "-t", str(d + 0.2), "-i", os.path.join(ROOT, E["sources"][s["src"]])]
    parts.append(f"[{k}:v]trim=duration={d},setpts=PTS-STARTPTS,fps={FPS},settb=1/{FPS}"
                 + (f",eq=gamma={s['gamma']}:saturation=1.05" if s.get("gamma") else "") + f"[v{k}]")
    labels += f"[v{k}]"
n = len(shots)
parts.append(f"{labels}concat=n={n}:v=1:a=0[v]")
# light clean-up of the phone recording: rumble cut + gentle denoise
parts.append(f"[{n}:a]highpass=f=80,afftdn=nr=10:nf=-45,aresample=48000[a]")
out = os.path.join(ROOT, "assets", "video", "c1.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-i", vo, "-filter_complex", ";".join(parts),
                "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-g", "30",
                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print(f"c1.mp4: {n} shots over {dur:.2f}s of voice-over")
