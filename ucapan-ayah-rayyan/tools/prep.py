#!/usr/bin/env python3
"""Ayah Rayyan: source .mov (960x1920 HEVC, 121 s, KLIA) -> assets/video/main.mp4 (kept segments, 1080x1920,
alternating wide / punch-in framing so the jump cuts read as intended, light warm grade) + blurred tail freeze;
assets/audio/vo.wav (cleaned, 12 ms fades at every cut). Segment list = SEGS (source seconds).
Film time of a source time: see film_time() (also used by make_captions.py)."""
import os, subprocess, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = f"{R}/assets/audio/src/ayah_raw.mov"; FPS = 30; TAIL = 5.5
# (in, out, punch-in?)  dropped: ustaz intro 0-16.4, "Itu pertamalah" 58.1-59.5, "Dan mudah-mudahan..." 86.7-88.4,
# trailing "Al-Quran invertakoma" repeats after Wallahualam
SEGS = [(16.45, 28.85, False), (29.50, 58.10, True), (59.55, 86.70, False), (88.45, 96.85, True), (97.15, 117.50, False)]
GRADE = ("eq=contrast=1.05:saturation=1.06:gamma=0.98,"
         "colorbalance=rs=0.02:bs=-0.03:rm=0.025:bm=-0.025:rh=0.015:bh=-0.02,vignette=angle=0.45")
WIDE = "crop=960:1707:0:180,scale=1080:1920:flags=lanczos"
PUNCH = "crop=889:1580:89:243,scale=1080:1920:flags=lanczos"

def fr(t): return round(round(t * FPS) / FPS, 4)

def film_offsets():
    offs, f = [], 0.0
    for a, b, _ in SEGS:
        a, b = fr(a), fr(b); offs.append((a, b, f)); f = round(f + b - a, 4)
    return offs, f

def film_time(t):
    for a, b, f in film_offsets()[0]:
        if a - 0.02 <= t <= b + 0.02: return round(f + t - a, 3)
    return None

def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)

if __name__ == "__main__":
    os.makedirs(f"{R}/assets/video", exist_ok=True)
    offs, SPEECH = film_offsets()
    parts, labels = [], ""
    for k, ((a, b, f), (_, _, punch)) in enumerate(zip(offs, SEGS)):
        d = b - a
        parts.append(f"[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS,{PUNCH if punch else WIDE},{GRADE},fps=30,format=yuv420p[v{k}]")
        parts.append(f"[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0, d - 0.015):.3f}:d=0.015[a{k}]")
        labels += f"[v{k}][a{k}]"
    parts.append(f"{labels}concat=n={len(offs)}:v=1:a=1[v][a]")
    ff("-i", SRC, "-filter_complex", ";".join(parts), "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
       "-g", "30", f"{R}/.broll_main.mp4", "-map", "[a]", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", f"{R}/.vo_raw.wav")
    a_last = offs[-1][1]
    ff("-ss", str(a_last - 0.2), "-i", SRC, "-vf", WIDE + "," + GRADE + f",fps=30,trim=end_frame=1,loop=loop={round(TAIL * FPS)}:size=1,"
       "gblur=sigma=22,eq=brightness=-0.10,format=yuv420p", "-frames:v", str(round(TAIL * FPS)), "-an", "-c:v", "libx264",
       "-preset", "veryfast", "-crf", "17", "-g", "30", f"{R}/.broll_tail.mp4")
    open(f"{R}/.broll_list.txt", "w").write(f"file '{R}/.broll_main.mp4'\nfile '{R}/.broll_tail.mp4'\n")
    ff("-f", "concat", "-safe", "0", "-i", f"{R}/.broll_list.txt", "-c", "copy", f"{R}/assets/video/main.mp4")
    TOTAL = round(SPEECH + TAIL, 3)
    ff("-i", f"{R}/.vo_raw.wav", "-af",
       "highpass=f=90,afftdn=nr=12:nf=-42,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=1.5,"
       f"loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,afade=t=in:d=0.05,afade=t=out:st={SPEECH - 0.25}:d=0.25,apad",
       "-t", str(TOTAL), "-ac", "1", "-c:a", "pcm_s16le", f"{R}/assets/audio/vo.wav")
    json.dump({"speech_end": SPEECH, "total": TOTAL, "segments": offs}, open(f"{R}/timing.json", "w"), indent=1)
    print("SPEECH", SPEECH, "TOTAL", TOTAL)
