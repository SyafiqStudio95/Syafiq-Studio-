#!/usr/bin/env python3
"""Original background score for the MUST montage, synthesised from scratch (no samples,
no AI service). 120 BPM, D major, warm pads + plucked piano-like arpeggio + soft bass and
light percussion, with risers/impacts on the chapter changes and ducking under the voice.

    python3 tools/make_music.py   -> assets/audio/music.wav (90 s, 48 kHz stereo)
"""
import os
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
DUR = 90.0
N = int(SR * DUR)
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(7)
BEAT = 0.5           # 120 BPM
BAR = 4 * BEAT
T0 = 0.3             # first downbeat (cuts sit on x.0 / x.5, chapters on x.3/x.5)

# timeline (film seconds)
DROP1, CH2, CH5, FIN, END = 4.3, 14.5, 33.5, 78.7, 87.0
VO = [(0.1, 3.0), (14.6, 24.1), (33.6, 38.8), (61.05, 78.75)]
CHANT = (78.7, 86.0)


def hz(m): return 440.0 * 2 ** ((m - 69) / 12)


def env_adsr(n, a, d, s, r, sr=SR):
    a, d, r = int(a * sr), int(d * sr), int(r * sr)
    e = np.full(n, s, float)
    e[:a] = np.linspace(0, 1, a, endpoint=False) if a else e[:a]
    if d: e[a:a + d] = np.linspace(1, s, min(d, max(0, n - a)) or 1)[:len(e[a:a + d])]
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, "low", fs=SR, output="sos"), x)


def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)


L = np.zeros(N); R = np.zeros(N)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    sig = sig[: N - i]
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    L[i:i + len(sig)] += sig * gain * gl * 1.414
    R[i:i + len(sig)] += sig * gain * gr * 1.414


# ---------- instruments
def pad_note(m, dur, bright=1.0):
    n = int((dur + 1.2) * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for det in (-0.09, 0.0, 0.08):
        f = hz(m + det)
        for k in range(1, 9):
            if f * k > 6000: break
            s += np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6.28)) / k * (0.85 ** (k - 1) if bright < 1 else 1)
    s = lp(s, 900 + 1600 * bright)
    return s * env_adsr(n, 0.6, 0.4, 0.8, 1.2) * 0.06


def pluck(m, dur=0.9):
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(m); s = np.zeros(n)
    for k in range(1, 8):
        s += np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k * k)) * (1 / k ** 1.3) * np.exp(-t * (3.5 + 2.6 * k))
    s *= np.minimum(1, t / 0.003)
    return s * 0.22


def bass(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t) + 0.08 * np.sin(6 * np.pi * f * t)
    return s * env_adsr(n, 0.01, 0.15, 0.7, 0.08) * 0.32


def kick():
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 46 + 90 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7.5) * 0.7 + rng.normal(0, 1, n) * np.exp(-t * 300) * 0.05


def clap():
    n = int(0.3 * SR); t = np.arange(n) / SR
    nz = bp(rng.normal(0, 1, n), 900, 4200)
    e = np.zeros(n)
    for o in (0, 0.011, 0.022):
        i = int(o * SR); e[i:] += np.exp(-(t[: n - i]) * 38)
    return nz * e * 0.13


def shaker():
    n = int(0.08 * SR); t = np.arange(n) / SR
    return hp(rng.normal(0, 1, n), 6000) * np.sin(np.pi * t / t[-1]) ** 2 * 0.045


def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    nz = rng.normal(0, 1, n); out = np.zeros(n); seg = SR // 20
    for i in range(0, n, seg):
        fc = 300 + 7000 * (i / n) ** 2
        out[i:i + seg] = lp(nz[max(0, i - 2000):i + seg], fc)[-len(out[i:i + seg]):]
    return out * (t / dur) ** 2.2 * 0.16


def impact():
    n = int(2.5 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (38 + 30 * np.exp(-t * 6)) * t) * np.exp(-t * 2.2)
    air = lp(rng.normal(0, 1, n), 2500) * np.exp(-t * 5)
    return boom * 0.55 + air * 0.12


def lead(m, dur):
    n = int((dur + 0.4) * SR); t = np.arange(n) / SR; f = hz(m)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.4)
    ph = 2 * np.pi * f * np.cumsum(vib) / SR
    s = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
    return lp(s, 2800) * env_adsr(n, 0.08, 0.2, 0.75, 0.4) * 0.1


# ---------- harmony: D major. I V vi IV  (D A Bm G); lift: vi IV I V
CH_A = [[50, 57, 62, 66, 69], [45, 57, 61, 64, 69], [47, 54, 59, 62, 66], [43, 55, 59, 62, 67]]
CH_B = [[47, 54, 59, 62, 66], [43, 55, 59, 62, 67], [50, 57, 62, 66, 69], [45, 57, 61, 64, 69]]
MEL = [74, 76, 78, 76, 74, 73, 71, 73,  74, 73, 71, 69, 71, 74, 73, 69]   # lead (2 notes per bar)

bars = []
t = T0 - BAR  # pickup bar so the pad is already sounding at 0
while t < DUR: bars.append(t); t += BAR

for bi, bt in enumerate(bars):
    mid = bt + BAR / 2
    lift = CH5 - 0.3 <= bt < END
    prog = CH_B if lift else CH_A
    ch = prog[bi % 4]
    # energy per section
    if bt < DROP1 - 0.2: lvl = "intro"
    elif bt >= END - 0.2: lvl = "outro"
    elif bt < 8.3: lvl = "title"
    elif lift and bt >= FIN - 0.3: lvl = "peak"
    elif lift: lvl = "lift"
    else: lvl = "groove"
    bright = {"intro": 0.3, "title": 0.7, "groove": 0.8, "lift": 1.0, "peak": 1.0, "outro": 0.4}[lvl]
    # pad
    for m in ch[1:]:
        add(pad_note(m, BAR, bright), max(0, bt), 1.0 if lvl != "outro" else 0.9, pan=rng.uniform(-0.4, 0.4))
    if lvl in ("lift", "peak"):
        for m in ch[2:]:
            add(pad_note(m + 12, BAR, 1.0), max(0, bt), 0.45, pan=rng.uniform(-0.6, 0.6))
    if lvl == "outro": continue
    # arpeggio (8ths), pattern up through chord tones an octave up
    tones = [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[4] + 12, ch[3] + 12, ch[2] + 12, ch[3] + 12, ch[4] + 12]
    if lvl == "intro": tones = tones[::2]; step = BEAT
    else: step = BEAT / 2
    for k, m in enumerate(tones):
        tt = bt + k * step
        if 0 <= tt < DUR:
            add(pluck(m + (12 if lvl == "peak" and k % 4 == 3 else 0)), tt, 0.9 if lvl != "intro" else 0.7,
                pan=-0.35 if k % 2 else 0.35)
    if lvl == "intro": continue
    # bass
    for k in range(4):
        tt = bt + k * BEAT
        if tt >= 0: add(bass(ch[0] - 12 + (0 if k != 3 else 7), BEAT * 0.9), tt, 1.0 if lvl != "title" else 0.7)
    if lvl == "title": continue
    # drums
    for k in range(4):
        tt = bt + k * BEAT
        if tt < 0: continue
        add(kick(), tt, 0.75 if lvl == "groove" else 0.9)
        if k in (1, 3): add(clap(), tt, 1.0, pan=0.05)
    for k in range(8):
        tt = bt + k * BEAT / 2 + BEAT / 4
        if tt >= 0: add(shaker(), tt, 1.0 if lvl != "groove" else 0.8, pan=0.45)
    # lead melody in lift/peak
    if lvl in ("lift", "peak"):
        mi = (bi * 2) % len(MEL)
        add(lead(MEL[mi], BEAT * 2), bt, 1.0 if lvl == "peak" else 0.8, pan=-0.1)
        add(lead(MEL[mi + 1], BEAT * 2), mid, 1.0 if lvl == "peak" else 0.8, pan=-0.1)

# risers + impacts on the big turns, final chord
for at, d in ((DROP1, 2.0), (CH5, 2.0), (FIN, 2.5), (END, 1.5)):
    add(riser(d), at - d, 1.0)
for at in (DROP1, CH5, FIN):
    add(impact(), at, 1.0)
for m in (50, 57, 62, 66, 69, 74):
    add(pad_note(m, 3.0, 0.6), END + 0.0, 0.9, pan=rng.uniform(-0.5, 0.5))
    add(pluck(m + 12, 3.0), END + 0.05 * (m % 5), 0.6)

# ---------- reverb (synthetic stereo hall)
ir_n = int(2.4 * SR); ti = np.arange(ir_n) / SR
irL = rng.normal(0, 1, ir_n) * np.exp(-ti * 2.6); irR = rng.normal(0, 1, ir_n) * np.exp(-ti * 2.6)
irL = lp(irL, 5000); irR = lp(irR, 5000)
irL /= np.sqrt(np.sum(irL ** 2)); irR /= np.sqrt(np.sum(irR ** 2))
wetL = fftconvolve(L, irL)[:N]; wetR = fftconvolve(R, irR)[:N]
mixL = L * 0.82 + wetL * 0.32; mixR = R * 0.82 + wetR * 0.32

# ---------- ducking under the voice (and fade in/out)
g = np.ones(N); tt = np.arange(N) / SR
for a, b in VO:
    g = np.minimum(g, np.clip(1 - 0.55 * np.clip(np.minimum((tt - (a - 0.25)) / 0.25, ((b + 0.35) - tt) / 0.35), 0, 1), 0, 1))
a, b = CHANT
g = np.minimum(g, np.clip(1 - 0.8 * np.clip(np.minimum((tt - (a - 0.3)) / 0.3, ((b + 0.5) - tt) / 0.5), 0, 1), 0, 1))
g *= np.clip(tt / 0.4, 0, 1) * np.clip((DUR - tt) / 2.5, 0, 1)
mixL *= g; mixR *= g
mixL, mixR = hp(mixL, 30), hp(mixR, 30)
peak = max(np.abs(mixL).max(), np.abs(mixR).max())
out = np.stack([mixL, mixR], 1) / peak * 0.89
out = np.tanh(out * 1.1) / np.tanh(1.1)

import wave
os.makedirs(os.path.join(P, "assets", "audio"), exist_ok=True)
fn = os.path.join(P, "assets", "audio", "music.wav")
with wave.open(fn, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype("<i2").tobytes())
print("wrote", fn)
