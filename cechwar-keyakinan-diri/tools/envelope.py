#!/usr/bin/env python3
"""Per-frame loudness (0..1) of each voice line, for lip-sync. Writes anim/vo_env.js."""
import json, os, subprocess, numpy as np
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(P, "tools/timeline.json")))
fps = tl["fps"]; out = {}
for v in tl["vo"]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(P, "audio/vo", v["id"] + ".mp3"),
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 16000 // fps
    rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    db = 20 * np.log10(rms + 1e-6)
    env = np.clip((db + 42) / 26, 0, 1)
    out[v["id"]] = [round(float(x), 2) for x in env]
os.makedirs(os.path.join(P, "anim"), exist_ok=True)
with open(os.path.join(P, "anim/vo_env.js"), "w") as f:
    f.write("window.VO_ENV=" + json.dumps(out, separators=(",", ":")) + ";\n")
    f.write("window.TIMELINE=" + json.dumps(tl, separators=(",", ":")) + ";\n")
print({k: len(v) for k, v in out.items()})
