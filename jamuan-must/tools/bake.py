#!/usr/bin/env python3
"""Bake the picture + natural-sound track of the montage from shots.json.

Every shot becomes a 1080x1920 / 30 fps / graded segment in build/seg_NN.mp4
(photos get a slow Ken Burns move, clips are cropped to 9:16, landscape clips
sit framed over a blurred copy, splits stack 2-4 photos). The segments are
joined into assets/video/film.mp4 with their room sound at `vol`.

    python3 tools/bake.py [--only N,N]      (SRC env var = folder with the raw clips)
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get("SRC", "/tmp/claude-0/s/564203845188/scratchpad/must-src")
IMG = os.environ.get("IMG", "/tmp/claude-0/s/564203845188/scratchpad/work/full")
LUT = os.path.join(P, "grading", "must-warm.cube")
B = os.path.join(P, "build"); os.makedirs(B, exist_ok=True)
FPS, W, H = 30, 1080, 1920
spec = json.load(open(os.path.join(P, "shots.json")))
GRADE = f"lut3d={LUT},eq=contrast=1.05:saturation=1.03:gamma={{g}},vignette=angle=0.42"


def run(cmd):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *cmd], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr)


def kb(move, n):
    """zoompan expressions for a Ken Burns move over n frames (input pre-scaled to 2x)."""
    t = f"(on/{max(1, n - 1)})"
    e = f"({t}*(2-{t}))"  # ease-out
    z = {"in": f"1.0+0.10*{e}", "out": f"1.10-0.10*{e}"}.get(move, "1.08")
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    if move == "left":  cx = f"(iw-iw/zoom)*(0.85-0.7*{e})"
    if move == "right": cx = f"(iw-iw/zoom)*(0.15+0.7*{e})"
    if move == "up":    cy = f"(ih-ih/zoom)*(0.8-0.6*{e})"
    if move == "down":  cy = f"(ih-ih/zoom)*(0.2+0.6*{e})"
    return f"zoompan=z='{z}':x='{cx}':y='{cy}':d={n}:s={W}x{H}:fps={FPS}"


def photo_chain(name, n, move, fx=0.5, w=W, h=H):
    # cover-crop the still to w:h (focus fx across), upscale 2x for smooth zoompan
    return (f"[0:v]scale={2*w}:{2*h}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={2*w}:{2*h}:(iw-{2*w})*{fx}:(ih-{2*h})/2,setsar=1,"
            + kb(move, n).replace(f"s={W}x{H}", f"s={w}x{h}"))


def seg(i, s):
    out = os.path.join(B, f"seg_{i:02d}.mp4")
    d = s["dur"]; n = round(d * FPS); g = 1 + s.get("lift", 0)
    grade = GRADE.format(g=f"{g:.3f}")
    silent = ["-f", "lavfi", "-t", f"{d}", "-i", "anullsrc=r=48000:cl=stereo"]
    vol = s.get("vol", 0.0)
    if s["type"] == "photo":
        fc = photo_chain(s["src"], n, s.get("move", "in"), s.get("fx", 0.5)) + f",{grade},format=yuv420p[v]"
        run(["-loop", "1", "-framerate", str(FPS), "-t", f"{d}", "-i", f"{IMG}/IMG_{s['src']}.jpg", *silent,
             "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-frames:v", str(n), *enc(), out])
    elif s["type"] == "split":
        k = len(s["srcs"]); hh = H // k
        ins, parts = [], []
        for j, src in enumerate(s["srcs"]):
            ins += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d}", "-i", f"{IMG}/IMG_{src}.jpg"]
            mv = ["left", "right"][j % 2]
            parts.append(photo_chain(src, n, mv, 0.5, W, hh).replace("[0:v]", f"[{j}:v]") + f"[p{j}]")
        fc = ";".join(parts) + ";" + "".join(f"[p{j}]" for j in range(k)) + \
             f"vstack=inputs={k},pad={W}:{H}:0:(oh-ih)/2:black,drawbox=x=0:y={hh}:w={W}:h=6:color=white@0.9:t=fill" + \
             (f",drawbox=x=0:y={2*hh}:w={W}:h=6:color=white@0.9:t=fill" if k > 2 else "") + f",{grade},format=yuv420p[v]"
        run([*ins, *silent, "-filter_complex", fc, "-map", "[v]", "-map", f"{k}:a", "-frames:v", str(n), *enc(), out])
    elif s["type"] == "grid":
        ins, parts = [], []
        for j, src in enumerate(s["srcs"]):
            ins += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d}", "-i", f"{IMG}/IMG_{src}.jpg"]
            parts.append(photo_chain(src, n, "in", 0.5, W // 2, H // 2).replace("[0:v]", f"[{j}:v]") + f"[p{j}]")
        fc = ";".join(parts) + ";[p0][p1]hstack[t];[p2][p3]hstack[b];[t][b]vstack," + \
             f"drawbox=x={W//2-3}:y=0:w=6:h={H}:color=white@0.9:t=fill,drawbox=x=0:y={H//2-3}:w={W}:h=6:color=white@0.9:t=fill,{grade},format=yuv420p[v]"
        run([*ins, *silent, "-filter_complex", fc, "-map", "[v]", "-map", "4:a", "-frames:v", str(n), *enc(), out])
    elif s["type"] == "clip":
        src = f"{SRC}/IMG_{s['src']}.MOV"
        zoom = s.get("zoom", 1.0); fy = s.get("fy", 0.5); fx = s.get("fx", 0.5)
        sp = s.get("speed", 1.0)
        v = (f"[0:v]setpts=(PTS-STARTPTS)/{sp},scale={round(W*zoom)}:{round(H*zoom)}:force_original_aspect_ratio=increase,"
             f"crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},fps={FPS},setsar=1,{grade},format=yuv420p[v]")
        a = f"[0:a]atempo={sp},volume={vol},afade=t=in:d=0.05,afade=t=out:st={d-0.06:.3f}:d=0.06,aresample=48000,aformat=channel_layouts=stereo[a]" if sp != 1 else \
            f"[0:a]volume={vol},afade=t=in:d=0.05,afade=t=out:st={d-0.06:.3f}:d=0.06,aresample=48000,aformat=channel_layouts=stereo[a]"
        run(["-ss", f"{s.get('in', 0)}", "-t", f"{d*sp+0.2}", "-i", src, "-filter_complex", v + ";" + a,
             "-map", "[v]", "-map", "[a]", "-frames:v", str(n), "-t", f"{d}", *enc(), out])
    elif s["type"] == "wide":  # landscape clip framed over its own blurred copy
        src = f"{SRC}/IMG_{s['src']}.MOV"; fh = s.get("frameh", 760)
        fw = W - 2 * s.get("margin", 0)
        v = (f"[0:v]fps={FPS},split[a0][b0];[a0]scale=-2:{H},crop={W}:{H},gblur=sigma=40,eq=brightness=-0.12[bg];"
             f"[b0]scale=-2:{round(fh*s.get('zoom',1.0))},crop={fw}:{fh}[fg];[bg][fg]overlay=(W-w)/2:{s.get('y', (H-fh)//2)},"
             f"setsar=1,{grade},format=yuv420p[v]")
        a = f"[0:a]volume={vol},afade=t=in:d=0.05,afade=t=out:st={d-0.06:.3f}:d=0.06,aresample=48000,aformat=channel_layouts=stereo[a]"
        run(["-ss", f"{s.get('in', 0)}", "-t", f"{d+0.2}", "-i", src, "-filter_complex", v + ";" + a,
             "-map", "[v]", "-map", "[a]", "-frames:v", str(n), "-t", f"{d}", *enc(), out])
    elif s["type"] == "widephoto":
        fh = s.get("frameh", 810)
        fc = (f"[0:v]split[a0][b0];[a0]scale=-2:{H},crop={W}:{H},gblur=sigma=40,eq=brightness=-0.12,loop=-1:1,trim=end_frame={n}[bg];"
              f"[b0]scale={2*W}:-2,crop={2*W}:{2*fh},setsar=1,{kb(s.get('move','in'), n).replace(f's={W}x{H}', f's={W}x{fh}')}[fg];"
              f"[bg][fg]overlay=0:(H-h)/2,{grade},format=yuv420p[v]")
        run(["-loop", "1", "-framerate", str(FPS), "-t", f"{d}", "-i", f"{IMG}/IMG_{s['src']}.jpg", *silent,
             "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-frames:v", str(n), *enc(), out])
    elif s["type"] == "black":
        run(["-f", "lavfi", "-t", f"{d}", "-i", f"color=c=0x07090a:s={W}x{H}:r={FPS}", *silent,
             "-map", "0:v", "-map", "1:a", "-frames:v", str(n), *enc(), out])
    return out


def enc():
    return ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest"]


if __name__ == "__main__":
    shots = spec["shots"]
    only = None
    if "--only" in sys.argv: only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    with ThreadPoolExecutor(4) as ex:
        outs = list(ex.map(lambda a: seg(*a) if (only is None or a[0] in only) else os.path.join(B, f"seg_{a[0]:02d}.mp4"),
                           enumerate(shots)))
    lst = os.path.join(B, "list.txt")
    open(lst, "w").write("".join(f"file '{o}'\n" for o in outs))
    os.makedirs(os.path.join(P, "assets", "video"), exist_ok=True)
    film = os.path.join(P, "assets", "video", "film.mp4")
    run(["-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
         "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", film])
    t = 0.0
    for i, s in enumerate(shots):
        print(f"{i:02d} {t:6.2f} {s['dur']:4.1f} {s['type']:9s} {s.get('src', s.get('srcs'))}"); t += s["dur"]
    print("total", round(t, 2), "->", film)
