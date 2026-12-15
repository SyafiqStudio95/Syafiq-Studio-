#!/usr/bin/env python3
"""Build the cinematic film from edit.json with ffmpeg.

    python3 tools/build.py preview   -> renders/preview.mp4  (540x960, quick)
    python3 tools/build.py final     -> renders/master.mp4   (1080x1920, -14 LUFS)

Steps: per-segment clips (framing, slow push, film LUT) -> concat -> grain + title + subtitles
-> audio (VO, recitation bed from the opening scene, ambient, logo) -> loudness.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(P)
MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
E = json.load(open("edit.json"))
FPS = E["fps"]; W, H = 1080, 1920
B = "build"; os.makedirs(B, exist_ok=True); os.makedirs("renders", exist_ok=True)
SRC = {"open": "assets/video/open.mp4", "assembly": "assets/video/assembly.mov",
       "teachers": "assets/video/teachers.mov", "podium-wide": "assets/video/podium-wide.mov",
       "podium-close": "assets/video/podium-close.mov", "logo": "assets/video/logo.mp4"}
LUT = "grading/film.cube"
F = "assets/fonts/"

def run(cmd):
    print(" ".join(cmd[:12]), "...", flush=True)
    subprocess.run(cmd, check=True)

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
    if s["frame"] == "portrait":
        vf = (f"fps={FPS},scale=2160:3840:flags=lanczos,setsar=1,{zp}:s={W}x{H},"
              f"lut3d={LUT}{gam},vignette=PI/4.6")
    elif s["frame"] == "scope":   # landscape shot shown as a 2.39:1 band on black
        vf = (f"fps={FPS},crop=1280:536:0:{s.get('cropY',60)},scale=2160:904:flags=lanczos,setsar=1,"
              f"{zp}:s=1080x452,lut3d={LUT}{gam},vignette=PI/5,pad={W}:{H}:0:(oh-ih)/2-150:black")
    else:  # logo: keep its own colours, large and centred, edges feathered into black
        vf = (f"fps={FPS},scale=1778:1000:flags=lanczos,crop=1080:1000,setsar=1,"
              f"pad={W}:{H}:0:(oh-ih)/2:black[v];movie={B}/feather.png[m];[v][m]overlay=0:0")
    if s.get("fadeIn"): vf += f",fade=in:st=0:d={s['fadeIn']}"
    if s.get("fadeOut"): vf += f",fade=out:st={s['dur']-s['fadeOut']:.3f}:d={s['fadeOut']}"
    if s.get("hold"): vf += f",tpad=stop_mode=clone:stop_duration={s['hold']}"
    if s["frame"] == "logo":
        fm = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fm)
        top = (H - 1000) // 2
        for i in range(220):   # feather 220 px above and below the logo band
            a = int(255 * (1 - i / 220) ** 1.6)
            d.line([(0, top + i), (W, top + i)], fill=(0, 0, 0, a))
            d.line([(0, top + 999 - i), (W, top + 999 - i)], fill=(0, 0, 0, a))
        fm.save(f"{B}/feather.png")
    if os.path.exists(out) and os.path.getmtime(out) > max(os.path.getmtime("edit.json"), os.path.getmtime(LUT)):
        continue
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["in"]), "-t", str(s["dur"]), "-i", SRC[s["src"]],
         "-filter_complex", vf, "-r", str(FPS)] + enc + [out])

with open(f"{B}/concat.txt", "w") as f:
    for s in E["segments"]:
        f.write(f"file 'seg_{s['id']}.mp4'\n")

# ---------- 2. text overlays (full-frame PNGs) ----------
def font(name, size): return ImageFont.truetype(F + name, size)

def tracked(d, xy_center_y, text, fnt, fill, track):
    widths = [d.textlength(c, font=fnt) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x = (W - total) / 2
    for c, w in zip(text, widths):
        d.text((x, xy_center_y), c, font=fnt, fill=fill, anchor="lm"); x += w + track

def shadowed(layer_fn):
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(txt), (255, 255, 255, 255))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(sh), (0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    return Image.alpha_composite(sh, txt)

GOLD = (214, 186, 120, 255)
t = E["title"]
def title_layer():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for y in range(700, H):   # bottom scrim so the credit reads over the scene
        a = int(190 * min(1, (y - 700) / 520) ** 1.3); d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    def draw(dd, fill):
        f1 = font("Inter-400.ttf", 28); f2 = font("EBGaramond-700.ttf", 86); f3 = font("EBGaramond-400.ttf", 46)
        gold = fill if fill[0] == 0 else GOLD
        tracked(dd, 990, t["lines"][0], f1, gold, 9)
        dd.text((W / 2, 1085), t["lines"][1], font=f2, fill=fill, anchor="mm")
        dd.line([(W / 2 - 70, 1162), (W / 2 + 70, 1162)], fill=gold, width=2)
        dd.text((W / 2, 1225), t["lines"][2], font=f3, fill=fill, anchor="mm")
    return Image.alpha_composite(img, shadowed(draw))
title_layer().save(f"{B}/title.png")

def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= maxw: cur = trial
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

subs = []
fs = font("EBGaramond-400.ttf", 58)
probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
for i, (a, b, text) in enumerate(E["subtitles"]):
    lines = wrap(probe, text, fs, 740)
    def draw(dd, fill, lines=lines):
        y0 = 1180 - (len(lines) - 1) * 36
        for k, ln in enumerate(lines):
            dd.text((520, y0 + k * 72), ln, font=fs, fill=fill, anchor="mm")
    p = f"{B}/sub_{i:02d}.png"; shadowed(draw).save(p)
    subs.append((a + E["voOffset"], b + E["voOffset"], p))

# ---------- 3. picture: concat + grain + overlays ----------
inputs = ["-f", "concat", "-safe", "0", "-i", f"{B}/concat.txt"]
fc = [f"[0:v]noise=alls=7:allf=t,fade=in:st=0:d=1.0,fade=out:st={TOTAL-1.4:.2f}:d=1.4[v0]"]
ov = [(t["start"], t["end"], f"{B}/title.png", 0.6)] + [(a, b, p, 0.18) for a, b, p in subs]
for k, (a, b, p, fd) in enumerate(ov, start=1):
    inputs += ["-loop", "1", "-t", f"{b - a + 2*fd:.3f}", "-i", p]
    fc.append(f"[{k}:v]format=rgba,fade=in:st=0:d={fd}:alpha=1,fade=out:st={b-a:.3f}:d={fd}:alpha=1,"
              f"setpts=PTS-STARTPTS+{a - fd/2:.3f}/TB[o{k}]")
    fc.append(f"[v{k-1}][o{k}]overlay=0:0:eof_action=pass[v{k}]")
last = f"v{len(ov)}"

# ---------- 4. audio ----------
na = len(ov) + 1
inputs += ["-i", SRC["open"], "-i", "assets/audio/vo.mp3", "-i", SRC["logo"]]
ai_open, ai_vo, ai_logo = na, na + 1, na + 2
vo = E["voOffset"]
amix = []
# recitation bed from the opening scene, in sync with A/B: present under the title, then low under the VO
fc.append(f"[{ai_open}:a]atrim=0:36.3,asetpts=PTS-STARTPTS,"
          f"volume='if(lt(t,{vo-0.8}),1.0,if(lt(t,{vo}),1.0-0.78*(t-{vo-0.8})/0.8,0.22))':eval=frame,"
          f"afade=in:st=0:d=1.2,afade=out:st=33.8:d=2.5[bed]"); amix.append("[bed]")
fc.append(f"[{ai_vo}:a]adelay={int(vo*1000)}:all=1,volume=1.0[vo]"); amix.append("[vo]")
for s in E["segments"]:
    if isinstance(s.get("audio"), (int, float)) and s["src"] != "logo":
        k = len(inputs)
        inputs += ["-ss", str(s["in"]), "-t", str(s["dur"]), "-i", SRC[s["src"]]]
        idx = inputs.count("-i") - 1
        fc.append(f"[{idx}:a]asetpts=PTS-STARTPTS,volume={s['audio']},afade=in:d=0.25,"
                  f"afade=out:st={s['dur']-0.3:.2f}:d=0.3,adelay={int(s['T']*1000)}:all=1[a{s['id']}]")
        amix.append(f"[a{s['id']}]")
L = [s for s in E["segments"] if s["src"] == "logo"][0]
fc.append(f"[{ai_logo}:a]volume={L['audio']},afade=in:d=0.4,afade=out:st=8.6:d=1.4,"
          f"adelay={int(L['T']*1000)}:all=1[alogo]"); amix.append("[alogo]")
fc.append(f"{''.join(amix)}amix=inputs={len(amix)}:normalize=0:duration=longest,apad,"
          f"atrim=0:{TOTAL:.3f},afade=out:st={TOTAL-1.6:.2f}:d=1.6[amix]")

def render(out, vscale, venc, loud):
    g = list(fc)
    g.append(f"[{last}]{vscale}format=yuv420p[vout]")
    g.append(f"[amix]{loud}[aout]")
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(g),
         "-map", "[vout]", "-map", "[aout]", "-t", f"{TOTAL:.3f}", "-r", str(FPS)] + venc +
        ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])

if MODE == "preview":
    render("renders/preview.mp4", "scale=540:960,",
           ["-c:v", "libx264", "-preset", "veryfast", "-crf", "25"], "loudnorm=I=-14:TP=-1.5:LRA=11")
else:
    # two-pass loudness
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
print(f"done: {TOTAL:.2f}s")
