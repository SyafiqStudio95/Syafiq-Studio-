# Synthesise the sad sounds of the martyrdom scene (original, no licence):
#   python3 tools/make_sad_sfx.py assets/sfx
# sad-pad.mp3   14 s  D-minor strings + soft "aah" choir + slow cello lament (i - VI - iv - V)
# heartbeat.mp3  6 s  heartbeat that slows down; the last beat lands on "memancung"
# bell-toll.mp3  6 s  one low funeral bell
import numpy as np, subprocess, sys, os
SR = 48000
OUT = sys.argv[1]
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def env(n, a, r):
    e = np.ones(n); A = max(1, int(a * SR)); R = max(1, int(r * SR))
    e[:A] = np.linspace(0, 1, A) ** 1.6; e[-R:] *= np.linspace(1, 0, R) ** 1.6; return e
def osc(freq, n, harm=8, roll=1.6, vib=0.0, vib_on=0.0, ph=0.0):
    t = np.arange(n) / SR
    depth = vib * np.clip((t - vib_on) / 0.8, 0, 1)
    f = (freq if np.ndim(freq) else np.full(n, freq)) * (1 + depth * np.sin(2 * np.pi * 5.0 * t + ph))
    phase = 2 * np.pi * np.cumsum(f) / SR
    return sum(np.sin(k * phase + ph * k) / k ** roll for k in range(1, harm + 1))
def formant(x, centers):  # crude vowel "aah": sum of resonant band-passes via FFT
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); H = np.zeros_like(fr)
    for c, bw, g in centers: H += g * np.exp(-0.5 * ((fr - c) / bw) ** 2)
    return np.fft.irfft(X * H, len(x))
def reverb(x, wet=0.35):
    out = x.copy()
    for d, g in ((0.0297, .82), (0.0371, .8), (0.0411, .79), (0.0437, .78), (0.0533, .76)):
        D = int(d * SR); y = x.copy()
        for i in range(D, len(x), D): y[i:i + D] += y[i - D:i - D + len(y[i:i + D])] * g
        out += y * wet / 5
    return out
def save(st, name, af="anull"):
    st = st / np.abs(st).max() * 0.85
    pcm = (st * 32767).astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", af, "-b:a", "192k",
                    os.path.join(OUT, name)], input=pcm, check=True)

# ---------------------------------------------------------------- sad pad
L = 14.0; N = int(L * SR); mix = np.zeros((N, 2))
def add(sig, start, pan=0.0, g=1.0):
    s = int(start * SR); e = min(N, s + len(sig)); sig = sig[:e - s] * g
    mix[s:e, 0] += sig * (1 - pan) / 2; mix[s:e, 1] += sig * (1 + pan) / 2
chords = [(0.0, 4.2, [38, 50, 53, 57, 62]),   # Dm
          (3.6, 3.8, [34, 46, 50, 53, 58]),   # Bb
          (6.9, 3.6, [31, 43, 46, 50, 55]),   # Gm
          (10.0, 4.0, [33, 45, 49, 52, 57])]  # A (V, unresolved)
for st, du, notes in chords:
    n = int(du * SR)
    for i, m in enumerate(notes):
        for d, p in ((-0.002, -0.7), (0.0, 0.0), (0.0021, 0.7)):
            add(osc(hz(m) * (1 + d), n, 7, 2.0, 0.002, 0, i + d * 700) * env(n, 1.2, 1.3), st, p, 0.045 if m > 40 else 0.09)
        if m > 45:  # choir "aah" an octave up, formants ~700 / 1200 / 2600 Hz
            v = osc(hz(m + 12), n, 30, 1.0, 0.004, 0.3, i)
            add(formant(v, ((700, 120, 1.0), (1220, 140, 0.6), (2600, 200, 0.25))) * env(n, 1.5, 1.4), st, (i - 2) * 0.3, 0.06)
# cello lament: slow descending sighs (appoggiaturas), with portamento
mel = [(0.6, 1.6, 69), (2.2, 1.6, 65), (3.8, 1.4, 70), (5.2, 1.7, 69), (6.9, 1.2, 67), (8.1, 1.9, 65), (10.0, 1.3, 64), (11.3, 2.4, 61)]
for k, (st, du, m) in enumerate(mel):
    n = int(du * SR); f = np.full(n, hz(m)); prev = hz(mel[k - 1][2]) if k else hz(m)
    g = int(0.12 * SR); f[:g] = np.linspace(prev, hz(m), g)
    add(osc(f, n, 12, 1.25, 0.007, 0.35) * env(n, 0.35, 0.7), st, 0.15, 0.11)
mix[:, 0] = reverb(mix[:, 0]); mix[:, 1] = reverb(mix[:, 1])
mix *= env(N, 1.6, 2.0)[:, None]
save(mix, "sad-pad.mp3", "lowpass=f=6000")

# ---------------------------------------------------------------- heartbeat (slowing, stops)
H = 6.0; n = int(H * SR); hb = np.zeros(n); t = 0.15; gap = 0.78
def thump(at, amp):
    m = int(0.18 * SR); tt = np.arange(m) / SR
    s = np.sin(2 * np.pi * (55 - 25 * tt / 0.18) * tt) * np.exp(-tt / 0.05) * amp
    i = int(at * SR); hb[i:i + m] += s[:n - i]
beats = []
while t < H - 0.4:
    beats.append(t); t += gap; gap *= 1.16
for b in beats:
    thump(b, 1.0); thump(b + 0.24, 0.6)
print("heartbeat last beat at", round(beats[-1], 2))
save(np.stack([hb, hb], 1), "heartbeat.mp3", "lowpass=f=900")

# ---------------------------------------------------------------- funeral bell
T = 6.0; n = int(T * SR); tt = np.arange(n) / SR; b = np.zeros(n)
for r, a, d in ((0.5, .5, 4.5), (1.0, 1.0, 3.5), (1.19, .6, 2.5), (1.56, .35, 2.0), (2.0, .3, 1.6), (2.74, .2, 1.0), (3.0, .12, .8)):
    b += a * np.sin(2 * np.pi * hz(50) * r * tt) * np.exp(-tt / d)
b *= np.minimum(1, tt / 0.004)
save(np.stack([b, b], 1), "bell-toll.mp3", "aecho=0.8:0.7:60|130:0.35|0.2")
