#!/usr/bin/env python3
"""Lay the ElevenLabs voiceover (assets/vo/voNN.mp3, voice "Syafiq Studio") over base_raw.mp4.
Each VO clip sits at recap.json section.vo[{f, shot, at}] (at = seconds after the section start,
or after shot index `shot` of that section). VO is levelled to about -16 LUFS; the camera sound is
ducked under it with a sidechain compressor. Writes assets/video/base.mp4 (video copied) and vo.json.
    python3 tools/vo.py
"""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(ROOT, "recap.json"), encoding="utf8"))
T = {s["id"]: s for s in json.load(open(os.path.join(ROOT, "timeline.json")))["sections"]}
V = os.path.join(ROOT, "assets", "video")
cues = []
for sec in E["sections"]:
    for v in sec.get("vo", []):
        base = T[sec["id"]]["start"] if v.get("shot") is None else T[sec["id"]]["shots"][v["shot"]]["start"]
        f = os.path.join(ROOT, "assets", "vo", v["f"] + ".mp3")
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                 capture_output=True, text=True).stdout)
        cues.append({"f": v["f"], "start": round(base + v["at"], 3), "dur": round(d, 3), "sec": sec["id"]})
cues.sort(key=lambda c: c["start"])
for a, b in zip(cues, cues[1:]):
    if a["start"] + a["dur"] > b["start"]:
        print(f"WARNING overlap {a['f']} ends {a['start'] + a['dur']:.2f} > {b['f']} {b['start']:.2f}")
args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(V, "base_raw.mp4")]
fc = []
for i, c in enumerate(cues, 1):
    args += ["-i", os.path.join(ROOT, "assets", "vo", c["f"] + ".mp3")]
    fc.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=7,"
              f"adelay={int(c['start'] * 1000)}|{int(c['start'] * 1000)}[v{i}]")
n = len(cues)
fc.append("".join(f"[v{i}]" for i in range(1, n + 1)) + f"amix=inputs={n}:normalize=0:duration=longest,asplit=2[vo][sc]")
fc.append("[0:a][sc]sidechaincompress=threshold=0.02:ratio=8:attack=25:release=350:makeup=1[duck]")
fc.append("[duck][vo]amix=inputs=2:normalize=0:duration=first[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         os.path.join(V, "base.mp4")]
subprocess.run(args, check=True)
json.dump(cues, open(os.path.join(ROOT, "vo.json"), "w"), indent=1)
for c in cues:
    print(f"{c['start']:7.2f}  {c['dur']:5.2f}  {c['f']}  {c['sec']}")
