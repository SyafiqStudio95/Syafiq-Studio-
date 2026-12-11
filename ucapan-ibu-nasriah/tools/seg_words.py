#!/usr/bin/env python3
"""Merge kept chunks into segments and transcribe each one alone, with word times (local, so no drift).
    python3 tools/seg_words.py  -> transcript/seg_words.json"""
import json, wave, numpy as np
from faster_whisper import WhisperModel
K = [[24.46,26.06],[26.56,27.58],[28.06,35.66],[36.00,36.92],[37.24,41.06],[41.28,42.10],[42.52,46.26],[46.64,50.28],[50.78,52.94],[53.16,55.40],[55.62,59.86],[60.22,62.80],[67.60,69.06],[69.90,72.52],[72.82,74.94],[75.48,80.14],[80.48,82.70],[83.08,87.24],[87.92,88.46],[88.72,90.68],[91.08,91.98],[92.48,93.48],[94.02,95.10],[95.62,96.84],[97.22,98.80],[100.68,102.38],[102.68,104.04],[104.46,108.38],[108.88,111.76],[112.08,116.44],[116.66,118.50],[118.84,120.50],[120.80,124.70],[124.96,130.30],[130.74,134.20]]
w = wave.open("transcript/audio/c1.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
out = []
for a, b in K:
    s, _ = m.transcribe(x[int(a*16000):int(b*16000)], language="ms", beam_size=5, word_timestamps=True,
                        initial_prompt="Isparta, Turki, EMAS, Kur'an Kursu, asatizah, insya-Allah")
    ws = [[q.word.strip(), round(a + q.start, 2), round(a + q.end, 2)] for t in s for q in t.words]
    out.append({"a": a, "b": b, "words": ws}); print(a, b, " ".join(q[0] for q in ws), flush=True)
json.dump(out, open("transcript/seg_words.json", "w"), ensure_ascii=False, indent=0)
