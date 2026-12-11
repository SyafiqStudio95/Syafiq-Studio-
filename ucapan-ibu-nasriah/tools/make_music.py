#!/usr/bin/env python3
"""Generate a soft, royalty-free piano bed (own synthesis, no samples).
    python3 tools/make_music.py <seconds> <out.wav>
I-V-vi-IV in D major, gentle arpeggios + sustained low notes, simple reverb.
"""
import sys, wave
import numpy as np

SR = 44100
dur = float(sys.argv[1]); out = sys.argv[2]
N = int((dur + 3) * SR)
mix = np.zeros(N)

def note(midi, t0, length, vel):
    f = 440 * 2 ** ((midi - 69) / 12)
    n = int(min(length + 2.5, dur + 3 - t0) * SR)
    if n <= 0: return
    t = np.arange(n) / SR
    env = np.exp(-t * (1.6 + f / 900)) * (1 - np.exp(-t * 400))
    rel = np.clip((length + 0.6 - t) / 0.6, 0, 1)
    sig = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 3)
           + 0.12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 5) + 0.05 * np.sin(8 * np.pi * f * t) * np.exp(-t * 7))
    s = int(t0 * SR)
    seg = sig * env * rel * vel
    mix[s:s + n] += seg[:N - s]

bpm = 70; beat = 60 / bpm; bar = 4 * beat
# D, A, Bm, G  (root midi, chord tones)
chords = [(50, [62, 66, 69, 74]), (45, [61, 64, 69, 73]), (47, [62, 66, 71, 74]), (43, [62, 67, 71, 74])]
pattern = [0, 1, 2, 3, 2, 1, 2, 3]  # eighth-note arpeggio
melody = [78, 76, 74, 76, 73, 74, 76, 69, 74, 73, 71, 74, 71, 69, 67, 69]
b = 0; t = 0.0
while t < dur:
    root, tones = chords[b % 4]
    note(root, t, bar, 0.30); note(root + 12, t, bar, 0.16)
    for i, p in enumerate(pattern):
        note(tones[p], t + i * beat / 2, beat * 1.5, 0.15 if i % 2 else 0.19)
    if b >= 2:  # simple melody enters after two bars
        for k in range(2):
            note(melody[(b * 2 + k) % len(melody)], t + k * 2 * beat, 2 * beat, 0.13)
    b += 1; t += bar

# reverb: a few feedback combs + lowpass
rev = np.zeros(N)
for d, g in [(0.0297, .78), (0.0371, .76), (0.0411, .74), (0.0437, .72)]:
    k = int(d * SR); y = mix.copy()
    for i in range(k, N, k):
        y[i:i + k] += g * y[i - k:i][:len(y[i:i + k])]
    rev += y
rev /= 4
alpha = 0.25; lp = np.zeros(N); acc = 0.0
lp = np.convolve(rev, np.ones(6) / 6, "same")
y = 0.75 * mix + 0.35 * lp
y = y[:int(dur * SR)]
fade = int(2.5 * SR); y[-fade:] *= np.linspace(1, 0, fade); y[:int(0.4 * SR)] *= np.linspace(0, 1, int(0.4 * SR))
y = y / (np.max(np.abs(y)) + 1e-9) * 0.8
st = np.stack([y, np.roll(y, int(0.012 * SR))], 1)
with wave.open(out, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("wrote", out, dur, "s")
