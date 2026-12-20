#!/usr/bin/env python3
"""Campur suara, muzik (ducking di bawah suara) dan SFX dari tools/timeline.json -> out/mix.m4a
Muzik 115 s disambung: lapisan 1 dari mula, lapisan 2 (bahagian akhir yang penuh harapan) masuk
dengan crossfade dari saat 100 hingga tamat."""
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(P, "tools/timeline.json")))
D = tl["duration"]
ins, flt, vo_labels, sfx_labels = [], [], [], []
for i, v in enumerate(tl["vo"]):
    ins += ["-i", f"audio/vo/{v['id']}.mp3"]
    ms = int(v["at"] * 1000)
    flt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
    vo_labels.append(f"[v{i}]")
k = len(tl["vo"])
for j, s in enumerate(tl["sfx"]):
    ins += ["-i", f"audio/sfx/{s['file']}.mp3"]
    ms = int(s["at"] * 1000)
    trim = ""
    if s.get("ss"): trim += f"atrim=start={s['ss']},asetpts=PTS-STARTPTS,"
    if s.get("dur"): trim += f"atrim=0:{s['dur']},afade=t=out:st={max(0, s['dur'] - 1.2)}:d=1.2,"
    flt.append(f"[{k+j}:a]aresample=48000,aformat=channel_layouts=stereo,{trim}volume={s['gain']},adelay={ms}|{ms}[s{j}]")
    sfx_labels.append(f"[s{j}]")
m = k + len(tl["sfx"])
ins += ["-i", "audio/music.mp3", "-i", "audio/music.mp3"]
flt.append("".join(vo_labels) + f"amix=inputs={len(vo_labels)}:normalize=0,volume=1.6,apad,asplit=2[vo][vokey]")
flt.append(f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:104,afade=t=out:st=99:d=5[m1]")
flt.append(f"[{m+1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start=55,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=4,adelay=100000|100000[m2]")
flt.append(f"[m1][m2]amix=inputs=2:normalize=0,volume=0.34,afade=t=out:st={D - 4}:d=4[mus]")
flt.append("[mus][vokey]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=600[musd]")
flt.append("[vo][musd]" + "".join(sfx_labels) + f"amix=inputs={2+len(sfx_labels)}:normalize=0,atrim=0:{D},alimiter=limit=0.95,loudnorm=I=-14:TP=-1.0:LRA=11[out]")
os.makedirs(os.path.join(P, "out"), exist_ok=True)
cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "[out]", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "out/mix.m4a"]
subprocess.run(cmd, cwd=P, check=True)
print("out/mix.m4a")
