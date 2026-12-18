#!/usr/bin/env python3
"""Transcribe a voice-over for the infografik style: word times + measured pauses + speech end.

    python3 -I toolkit/vo_words.py <vo16.wav> <out dir> [--prompt "names, terms"]

Writes to <out dir>:
  words.txt    one line per Whisper segment, "word@start" (word times drift ~0.3-0.5 s)
  pauses.txt   quiet runs >= 0.15 s, "start-end" (put caption starts on these, not on word times)
  speech_end   last moment of speech in seconds (VO_END = this + ~0.5)
Needs faster-whisper (large-v3) and the huggingface hosts (see edit-video skill).
"""
import argparse, os, wave
import numpy as np
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser()
ap.add_argument("wav"); ap.add_argument("out")
ap.add_argument("--prompt", default="Zakat Selangor, asnaf fakir, miskin, mualaf, riqab, Madrasah Uthmaniyah Smart Tahfiz")
ap.add_argument("--lang", default="ms")
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)

with wave.open(a.wav) as f:
    x = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32) / 32768

m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
segs, _ = m.transcribe(x, language=a.lang, word_timestamps=True, beam_size=5, initial_prompt=a.prompt)
lines = [" ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words) for s in segs]
open(os.path.join(a.out, "words.txt"), "w").write("\n".join(lines) + "\n")

hop = 320; n = len(x) // hop
db = 20 * np.log10(np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-10)
db = np.convolve(db, np.ones(3) / 3, "same")
fl, sp = np.percentile(db, 10), np.percentile(db, 90)
q = db < fl + 0.35 * (sp - fl)
runs, i = [], 0
while i < n:
    if q[i]:
        j = i
        while j < n and q[j]: j += 1
        if (j - i) * 0.02 >= 0.15: runs.append((i * 0.02, j * 0.02))
        i = j
    else:
        i += 1
open(os.path.join(a.out, "pauses.txt"), "w").write(" ".join(f"{s:.2f}-{e:.2f}" for s, e in runs) + "\n")
dur = len(x) / 16000
end = runs[-1][0] if runs and runs[-1][1] >= dur - 0.1 else dur
open(os.path.join(a.out, "speech_end"), "w").write(f"{end:.2f}\n")
print("\n".join(lines)); print(f"\nspeech ends at {end:.2f}s (file {dur:.2f}s)")
