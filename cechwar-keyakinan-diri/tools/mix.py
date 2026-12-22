#!/usr/bin/env python3
"""Campur suara, muzik (ducking di bawah suara) dan SFX dari tools/timeline.json -> out/mix.m4a"""
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(P, "tools/timeline.json"))); D = tl["duration"]
ins, flt, lab, n = [], [], {"v": [], "s": [], "m": []}, 0
FMT = "aresample=48000,aformat=channel_layouts=stereo"
def add(kind, path, chain, at):
    global n
    ins.extend(["-i", path]); ms = int(at * 1000); flt.append(f"[{n}:a]{FMT},{chain}adelay={ms}|{ms}[{kind}{n}]"); lab[kind].append(f"[{kind}{n}]"); n += 1
os.makedirs(os.path.join(P, "out/vo"), exist_ok=True)
# ratakan setiap suara dahulu (fail berasingan supaya masa mula tepat)
jobs = [subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", f"audio/vo/{v['id']}.mp3", "-af", "loudnorm=I=-18:TP=-2:LRA=11", "-ar", "48000", f"out/vo/{v['id']}.wav"], cwd=P) for v in tl["vo"]]
if any(j.wait() for j in jobs): exit("suara gagal")
for v in tl["vo"]: add("v", f"out/vo/{v['id']}.wav", "", v["at"])
for s in tl["sfx"]:
    c = f"atrim=start={s['ss']},asetpts=PTS-STARTPTS," if s.get("ss") else ""
    if s.get("dur"): c += f"atrim=0:{s['dur']},afade=t=out:st={max(0, s['dur'] - 1)}:d=1,"
    add("s", f"audio/sfx/{s['file']}.mp3", c + f"volume={s['gain']},", s["at"])
for m in tl["music"]:
    L = m["end"] - m["at"]; add("m", f"audio/{m['file']}.mp3", f"atrim=start={m['ss']}:end={m['ss'] + L},asetpts=PTS-STARTPTS,afade=t=in:d=0.8,afade=t=out:st={L - 1.6:.2f}:d=1.6,volume={m['gain']},", m["at"])
mx = lambda k: "".join(lab[k]) + f"amix=inputs={len(lab[k])}:normalize=0"
flt += [mx("v") + ",volume=1.5,apad,asplit=2[vo][key]", mx("m") + "[mu]", "[mu][key]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=500[mud]", mx("s") + "[sf]",
        f"[vo][mud][sf]amix=inputs=3:normalize=0,atrim=0:{D},alimiter=limit=0.95[out]"]
os.makedirs(os.path.join(P, "out"), exist_ok=True)
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], cwd=P).returncode and exit("ffmpeg gagal")
ff(*ins, "-filter_complex", ";".join(flt), "-map", "[out]", "-ar", "48000", "out/mix.wav")
ff("-i", "out/mix.wav", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "out/mix.m4a")
print("out/mix.m4a")
