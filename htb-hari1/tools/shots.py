#!/usr/bin/env python3
"""Render every shot of recap.json to a graded 1080x1920 clip, then join them into
assets/video/base.mp4 and write timeline.json (film time of every section and shot).

Layout of each frame: a 1080x1440 picture window at y=WIN_Y over a blurred, darkened
copy of the same picture (fills the bands above and below). Grade, grain and the
slow push-in are baked here, so the HyperFrames page only plays one video.

    python3 tools/shots.py            # renders shots that changed (cache by params)
"""
import hashlib, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(ROOT, "recap.json"), encoding="utf8"))
SRC = E["src"]
OUT = os.path.join(ROOT, "assets", "video")
CACHE = os.path.join(ROOT, "build-cache")
os.makedirs(OUT, exist_ok=True); os.makedirs(CACHE, exist_ok=True)
FPS, W, H, WH, WIN_Y = 30, 1080, 1920, 1440, 200

GRADE = ("eq=contrast=1.07:saturation=1.05:brightness={b}:gamma=1.0,"
         "colorbalance=rs=-0.02:gs=0.0:bs=0.03:rh=0.035:gh=0.01:bh=-0.03,"
         "curves=all='0/0.03 0.25/0.22 0.75/0.79 1/0.97',"
         "vignette=angle=PI/5")


def fr(t):
    return round(round(t * FPS) / FPS, 4)


def vfile(n):
    return os.path.join(SRC, f"VID-20261218-WA{n}.mp4")


def pfile(n):
    return os.path.join(SRC, f"IMG-20261218-WA{n}.jpg")


_lufs = {}


def lufs(path):
    if path not in _lufs:
        cf = os.path.join(CACHE, "lufs-" + os.path.basename(path) + ".txt")
        if not os.path.exists(cf):
            r = subprocess.run(["ffmpeg", "-nostdin", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                               capture_output=True, text=True).stderr
            val = [l for l in r.splitlines() if l.strip().startswith("I:")][-1].split()[1]
            open(cf, "w").write(val)
        _lufs[path] = float(open(cf).read())
    return _lufs[path]


def picture_chain(shot, dur):
    """Filter from [src] to [win] (1080x1440) and [bg] (1080x1920)."""
    F = shot.get("focus", 0.5)
    kb = shot.get("kb", "in")
    z0, z1 = ((1.0, 1.08) if kb == "in" else (1.08, 1.0)) if "p" in shot else (1.0, 1.045)
    zexpr = f"({z0}+({z1}-{z0})*min(t/{dur:.3f},1))"
    pre = "crop=1104:1184:48:256," if shot.get("framed") else ""
    # crop source to 3:4 around the focus point, scale with a slow zoom, crop back to the window
    win = (f"{pre}crop=w='min(iw,ih*3/4)':h='min(ih,iw*4/3)':x='(iw-ow)*{F}':y='(ih-oh)/2',"
           f"scale=w='trunc({W}*{zexpr}/2)*2':h='trunc({WH}*{zexpr}/2)*2':eval=frame:flags=lanczos,"
           f"crop={W}:{WH}:'(iw-{W})/2':'(ih-{WH})/2',setsar=1,"
           + GRADE.format(b=shot.get("exp", 0.0)))
    if shot.get("blur"):
        win += f",gblur=sigma={14*shot['blur']:.1f},eq=brightness=-0.10"
    win += ",unsharp=5:5:0.5,noise=alls=5:allf=t"
    bg = (f"{pre}scale={W//4}:{H//4}:force_original_aspect_ratio=increase,crop={W//4}:{H//4},"
          f"gblur=sigma=10,eq=brightness=-0.16:saturation=0.75,scale={W}:{H},setsar=1")
    return (f"[src]split=2[a][b];[a]{win}[win];[b]{bg}[bg];"
            f"[bg][win]overlay=0:{WIN_Y},format=yuv420p,fps={FPS}[v]")


def render(shot, dur, amb, amb_off, out):
    args = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
    if "v" in shot:
        f = vfile(shot["v"])
        args += ["-ss", f"{shot['in']:.3f}", "-t", f"{dur:.3f}", "-i", f]
        gain = shot.get("lufs", -24) - lufs(f)
        afilt = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain:.2f}dB,"
                 f"afade=t=in:d=0.05,afade=t=out:st={dur-0.06:.3f}:d=0.06,apad,atrim=0:{dur:.3f}[a]")
    else:
        args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", pfile(shot["p"])]
        if amb:
            a = vfile(amb)
            d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                      "csv=p=0", a], capture_output=True, text=True).stdout)
            off = amb_off % max(0.1, d - dur - 0.1)
            args += ["-ss", f"{off:.3f}", "-t", f"{dur:.3f}", "-i", a]
            gain = -31 - lufs(a)
            afilt = (f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain:.2f}dB,"
                     f"afade=t=in:d=0.25,afade=t=out:st={dur-0.25:.3f}:d=0.25,apad,atrim=0:{dur:.3f}[a]")
        else:
            args += ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
            afilt = "[1:a]anull[a]"
    fc = "[0:v]null[src];" + picture_chain(shot, dur) + ";" + afilt
    args += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-g", "30", "-pix_fmt", "yuv420p",
             "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    subprocess.run(args, check=True)


timeline, t, k, files = [], 0.0, 0, []
only = set(sys.argv[1:])
for sec in E["sections"]:
    st = {"id": sec["id"], "start": fr(t), "shots": []}
    amb_off = 0.0
    for shot in sec["shots"]:
        dur = fr(shot["dur"])
        key = hashlib.md5(json.dumps([shot, dur, sec.get("amb"), amb_off, GRADE,
                                      picture_chain(shot, dur)], sort_keys=True).encode()).hexdigest()[:10]
        out = os.path.join(CACHE, f"s{k:02d}-{key}.mp4")
        if not os.path.exists(out):
            print(f"render s{k:02d} {sec['id']} {shot.get('v') or 'img ' + shot['p']} {dur}s", flush=True)
            render(shot, dur, sec.get("amb"), amb_off, out)
        files.append(out)
        st["shots"].append({"k": k, "start": fr(t), "dur": dur, **{x: shot[x] for x in ("cap",) if x in shot},
                            "src": shot.get("v") or shot.get("p"), "kind": "v" if "v" in shot else "p"})
        if "p" in shot:
            amb_off += dur
        t = fr(t + dur); k += 1
    st["dur"] = fr(t - st["start"])
    timeline.append(st)

lst = os.path.join(CACHE, "list.txt")
open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-g", "30", "-pix_fmt", "yuv420p",
                "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", os.path.join(OUT, "base_raw.mp4")], check=True)
json.dump({"total": fr(t), "sections": timeline}, open(os.path.join(ROOT, "timeline.json"), "w"), indent=1)
print(f"base.mp4 {fr(t)}s, {k} shots")
