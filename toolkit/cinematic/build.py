#!/usr/bin/env python3
"""Syafiq Studio cinematic builder (9:16, voice-over driven). Run from the project folder:

    python3 tools/build.py preview   -> renders/preview.mp4   (540x960, quick, for approval)
    python3 tools/build.py final     -> renders/master.mp4    (1080x1920, -14 LUFS, two-pass)
                                        renders/<name>-tiktok.mp4 (~100 MB, for TikTok/IG/FB)

Everything comes from edit.json (see toolkit/cinematic/edit.example.json):
  sources    id -> file           voiceover  {"file", "offset"}
  segments   in order; frame = portrait | scope (landscape as a 2.39:1 band) | logo
  title      opening credit       subtitles  [vo_start, vo_end, text] (VO time)
  bed        optional natural sound under the VO (e.g. a recitation from the opening scene)
Look: grading/film.cube (tools/make_film_lut.py), vignette, film grain, slow push-ins, fades.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

P = os.getcwd()
MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
E = json.load(open("edit.json"))
NAME = E.get("name", os.path.basename(P))
FPS = E.get("fps", 30); W, H = 1080, 1920
B = "build"; os.makedirs(B, exist_ok=True); os.makedirs("renders", exist_ok=True)
SRC = E["sources"]
LUT = "grading/film.cube"
F = "assets/fonts/"
GOLD = tuple(E.get("accent", [214, 186, 120])) + (255,)
SUB_Y = E.get("subtitleY", 1180)          # TikTok safe zone: keep text above ~y 1250
VO = E["voiceover"]; vo = VO["offset"]

def run(cmd):
    print(" ".join(cmd[:10]), "...", flush=True)
    subprocess.run(cmd, check=True)

if not os.path.exists(LUT):
    run([sys.executable, "tools/make_film_lut.py"])

# ---------- 1. segments ----------
start = 0.0
for s in E["segments"]:
    s["T"] = start
    start += s["dur"] + s.get("hold", 0)
TOTAL = start
enc = ["-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-an"]
for s in E["segments"]:
    out = f"{B}/seg_{s['id']}.mp4"
    n = round(s["dur"] * FPS)
    z0, z1 = s.get("zoom", [1, 1])
    zp = (f"zoompan=z='{z0}+({z1}-{z0})*on/{max(n-1,1)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2'"
          f":d=1:fps={FPS}")
    gam = f",eq=gamma={s['gamma']}" if "gamma" in s else ""
    if s["frame"] == "portrait":   # fill 9:16, push in on a 2x canvas so the zoom is smooth
        vf = (f"fps={FPS},scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop=2160:3840,setsar=1,{zp}:s={W}x{H},lut3d={LUT}{gam},vignette=PI/4.6")
    elif s["frame"] == "scope":    # landscape shot as a 2.39:1 band on black, raised clear of the subtitles
        vf = (f"fps={FPS},scale=1280:720,crop=1280:536:0:{s.get('cropY',60)},scale=2160:904:flags=lanczos,"
              f"setsar=1,{zp}:s=1080x452,lut3d={LUT}{gam},vignette=PI/5,"
              f"pad={W}:{H}:0:(oh-ih)/2-150:black")
    else:                          # logo: own colours, large, edges feathered into black
        vf = (f"fps={FPS},scale=1778:1000:flags=lanczos,crop=1080:1000,setsar=1,"
              f"pad={W}:{H}:0:(oh-ih)/2:black[v];movie={B}/feather.png[m];[v][m]overlay=0:0")
        fm = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fm)
        top = (H - 1000) // 2
        for i in range(220):
            a = int(255 * (1 - i / 220) ** 1.6)
            d.line([(0, top + i), (W, top + i)], fill=(0, 0, 0, a))
            d.line([(0, top + 999 - i), (W, top + 999 - i)], fill=(0, 0, 0, a))
        fm.save(f"{B}/feather.png")
    if s.get("fadeIn"): vf += f",fade=in:st=0:d={s['fadeIn']}"
    if s.get("fadeOut"): vf += f",fade=out:st={s['dur']-s['fadeOut']:.3f}:d={s['fadeOut']}"
    if s.get("hold"): vf += f",tpad=stop_mode=clone:stop_duration={s['hold']}"
    stamp = json.dumps({k: v for k, v in s.items() if k not in ("T", "note")}, sort_keys=True)
    if os.path.exists(out) and os.path.exists(out + ".json") and open(out + ".json").read() == stamp \
            and os.path.getmtime(out) > os.path.getmtime(LUT):
        continue
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["in"]), "-t", str(s["dur"]), "-i", SRC[s["src"]],
         "-filter_complex", vf, "-r", str(FPS)] + enc + [out])
    open(out + ".json", "w").write(stamp)

with open(f"{B}/concat.txt", "w") as f:
    for s in E["segments"]:
        f.write(f"file 'seg_{s['id']}.mp4'\n")

# ---------- 2. text overlays (full-frame PNGs) ----------
def font(name, size): return ImageFont.truetype(F + name, size)

def tracked(d, cy, text, fnt, fill, track):
    ws = [d.textlength(c, font=fnt) for c in text]
    x = (W - (sum(ws) + track * (len(text) - 1))) / 2
    for c, w in zip(text, ws):
        d.text((x, cy), c, font=fnt, fill=fill, anchor="lm"); x += w + track

def shadowed(layer_fn):
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(txt), (255, 255, 255, 255))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(sh), (0, 0, 0, 200))
    return Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), txt)

ov = []
t = E.get("title")
if t:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for y in range(700, H):   # bottom scrim so the credit reads over the scene
        a = int(190 * min(1, (y - 700) / 520) ** 1.3); d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    def draw(dd, fill):
        gold = fill if fill[0] == 0 else GOLD
        tracked(dd, 990, t["lines"][0], font("Inter-400.ttf", 28), gold, 9)
        dd.text((W / 2, 1085), t["lines"][1], font=font("EBGaramond-700.ttf", 86), fill=fill, anchor="mm")
        dd.line([(W / 2 - 70, 1162), (W / 2 + 70, 1162)], fill=gold, width=2)
        if len(t["lines"]) > 2:
            dd.text((W / 2, 1225), t["lines"][2], font=font("EBGaramond-400.ttf", 46), fill=fill, anchor="mm")
    Image.alpha_composite(img, shadowed(draw)).save(f"{B}/title.png")
    ov.append((t["start"], t["end"], f"{B}/title.png", 0.6))

def wrap(d, text, fnt, maxw):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= maxw: cur = trial
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

fs = font("EBGaramond-400.ttf", 58)
probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
for i, (a, b, text) in enumerate(E.get("subtitles", [])):
    lines = wrap(probe, text, fs, 740)
    def draw(dd, fill, lines=lines):
        y0 = SUB_Y - (len(lines) - 1) * 36
        for k, ln in enumerate(lines):
            dd.text((520, y0 + k * 72), ln, font=fs, fill=fill, anchor="mm")
    p = f"{B}/sub_{i:02d}.png"; shadowed(draw).save(p)
    ov.append((a + vo, b + vo, p, 0.18))

# ---------- 3. picture: concat + grain + overlays ----------
inputs = ["-f", "concat", "-safe", "0", "-i", f"{B}/concat.txt"]
fc = [f"[0:v]noise=alls={E.get('grain', 7)}:allf=t,fade=in:st=0:d=1.0,fade=out:st={TOTAL-1.4:.2f}:d=1.4[v0]"]
for k, (a, b, p, fd) in enumerate(ov, start=1):
    inputs += ["-loop", "1", "-t", f"{b - a + 2*fd:.3f}", "-i", p]
    fc.append(f"[{k}:v]format=rgba,fade=in:st=0:d={fd}:alpha=1,fade=out:st={b-a:.3f}:d={fd}:alpha=1,"
              f"setpts=PTS-STARTPTS+{a - fd/2:.3f}/TB[o{k}]")
    fc.append(f"[v{k-1}][o{k}]overlay=0:0:eof_action=pass[v{k}]")
last = f"v{len(ov)}"

# ---------- 4. audio ----------
def add_input(args):
    inputs.extend(args); return inputs.count("-i") - 1

amix = []
bed = E.get("bed")
if bed:   # natural sound: full under the title, then low under the VO
    i = add_input(["-ss", str(bed.get("in", 0)), "-t", str(bed["dur"]), "-i", SRC[bed["src"]]])
    g0, g1 = bed.get("titleGain", 1.0), bed.get("underVo", 0.22)
    fc.append(f"[{i}:a]asetpts=PTS-STARTPTS,"
              f"volume='if(lt(t,{vo-0.8}),{g0},if(lt(t,{vo}),{g0}-({g0}-{g1})*(t-{vo-0.8})/0.8,{g1}))':eval=frame,"
              f"afade=in:st=0:d=1.2,afade=out:st={bed['dur']-2.5:.2f}:d=2.5,"
              f"adelay={int(bed.get('at', 0)*1000)}:all=1[bed]"); amix.append("[bed]")
i = add_input(["-i", VO["file"]])
fc.append(f"[{i}:a]adelay={int(vo*1000)}:all=1,volume={VO.get('gain', 1.0)}[vo]"); amix.append("[vo]")
for s in E["segments"]:
    if isinstance(s.get("audio"), (int, float)) and s["audio"] > 0:
        i = add_input(["-ss", str(s["in"]), "-t", str(s["dur"]), "-i", SRC[s["src"]]])
        fo = min(1.4, s["dur"] / 3) if s["frame"] == "logo" else 0.3
        fc.append(f"[{i}:a]asetpts=PTS-STARTPTS,volume={s['audio']},afade=in:d=0.25,"
                  f"afade=out:st={s['dur']-fo:.2f}:d={fo:.2f},adelay={int(s['T']*1000)}:all=1[a{s['id']}]")
        amix.append(f"[a{s['id']}]")
fc.append(f"{''.join(amix)}amix=inputs={len(amix)}:normalize=0:duration=longest,apad,"
          f"atrim=0:{TOTAL:.3f},afade=out:st={TOTAL-1.6:.2f}:d=1.6[amix]")

def render(out, vscale, venc, loud):
    g = list(fc) + [f"[{last}]{vscale}format=yuv420p[vout]", f"[amix]{loud}[aout]"]
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(g),
         "-map", "[vout]", "-map", "[aout]", "-t", f"{TOTAL:.3f}", "-r", str(FPS)] + venc +
        ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])

if MODE == "preview":
    render("renders/preview.mp4", "scale=540:960,",
           ["-c:v", "libx264", "-preset", "veryfast", "-crf", "25"], "loudnorm=I=-14:TP=-1.5:LRA=11")
else:
    tmp = f"{B}/mix.wav"
    g = list(fc) + [f"[{last}]nullsink", "[amix]anull[aout]"]
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(g), "-map", "[aout]",
         "-t", f"{TOTAL:.3f}", tmp])
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    loud = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
            f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    render("renders/master.mp4", "", ["-c:v", "libx264", "-preset", "slow", "-crf", "17",
                                      "-profile:v", "high", "-tune", "film"], loud)
    run(["ffmpeg", "-v", "error", "-y", "-i", "renders/master.mp4", "-c:v", "libx264", "-preset", "slow",
         "-crf", "20", "-maxrate", "14M", "-bufsize", "28M", "-profile:v", "high", "-level", "4.2",
         "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", f"renders/{NAME}-tiktok.mp4"])
print(f"done: {TOTAL:.2f}s")
