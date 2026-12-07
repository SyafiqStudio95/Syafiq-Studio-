#!/usr/bin/env python3
"""Fill edit.json (everything but the edl, which toolkit/make_edl.py writes from keep.txt).
The voice-over (c1) is a black track: full-frame b-roll covers it end to end. The car test (a1)
plays with its own sound and picture, so overlays stop where an a1 run starts.
    python3 tools/gen_edit.py   (after make_edl)"""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
E = json.load(open(P, encoding="utf8"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)
N = 16
E["sources"] = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, N + 1)}}
LEN = {k: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                os.path.join(ROOT, v)], capture_output=True, text=True).stdout) for k, v in E["sources"].items()}
E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#06121a", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#e0a800", "--gold-hi": "#ffe680",
            "--btn-ink": "#1d1400", "--ember": "#ff4d2e", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "250px", "--cta-size": "120px",
            "--title-size": "128px", "--slam-size": "118px", "--hook-scrim": ".40", "--panel": "460px",
            "--btn-hi": "#ffe45c", "--btn-deep": "#ffb400", "--yellow": "#ffd23f"}}
E["grade"] = {
 "note": "Black mic on a cyan desk: teal-amber LUT calms the cyan; car and indoor clips lifted a little.",
 "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.12, "shadows": 0.08, "whites": 0.02, "blacks": -0.03,
          "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": {**{f"a{i}": 0.0 for i in range(1, N + 1)}, "c1": 0.0, "a10": 0.18, "a9": 0.06, "a1": 0.05},
 "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
 "clips": [{"src": "a15", "in": 3.0, "out": 3.95}, {"src": "a14", "in": 1.6, "out": 2.5}, {"src": "a6", "in": 2.6, "out": 3.5},
           {"src": "a8", "in": 1.0, "out": 1.9}, {"src": "a7", "in": 8.0, "out": 8.9}, {"src": "a12", "in": 0.3, "out": 1.27}],
 "lines": [{"text": "CONTENT CREATOR,", "style": "kicker", "y": 560, "in": 0.05, "out": 2.4},
           {"text": "vlogger & streamer!", "style": "question", "y": 640, "in": 1.1, "out": 2.4},
           {"text": "BERHENTI MEMBAZIR!", "style": "slam", "y": 560, "in": 2.45, "out": 5.5},
           {"text": "beli mic tak berkualiti", "style": "kicker", "y": 860, "in": 3.6, "out": 5.5}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (6.68, "a14", 1.5),   # cukup beli sekali je (box + case)
 (8.26, "a3", 0.0),    # Hollyland Lark A1 (box front)
 (10.04, "a6", 2.6),   # puas hati (case open)
 (12.96, "a9", 0.0),   # pasang terus ke phone
 (15.1, "a7", 7.9),    # plug and play (USB-C receiver)
 (17.68, "a8", 0.0),   # saiz: syiling 20 sen
 (21.36, "a6", 13.5),  # 8 gram, magnet
 (24.0, "a15", 1.5),   # klip di baju, tak nampak
 (29.28, "a13", 1.5),  # case dalam genggaman
 (31.3, "a10", 0.0),   # senang bawa (poket)
 (33.94, "a7", 0.0),   # kualiti studio (case + lampu)
 (36.4, "a15", 6.0),  # setiap butiran suara
 (41.28, "a12", 3.5),  # kat luar: angin (pengering rambut)
 (46.9, "a12", 9.4),   # tapis angin
 (50.46, "a1", 10.6),  # ujian dalam kereta
 (54.71, "a7", 11.0),   # kemudian dihidupkan
 (58.0, "a6", 24.0),  # gaya suara
 (60.6, "a9", 2.5),    # app HollyAudio
 (65.64, "a6", 20.0),  # EQ, reverb
 (73.88, "a7", 2.0),   # bateri 54 jam
 (76.8, "a13", 5.0),   # charging case
 (79.8, "a11", 0.0),  # jarak 200 m
 (82.88, "a14", 3.0),  # jualan 12.12
 (87.7, "a6", 2.7),    # tak menyesal
 (89.78, "a3", 1.5),   # promosi
 (91.6, "a14", 5.0),   # CTA
]
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["src"], s["in"], s["out"], t, fr(t + d))); t = fr(t + d)
END = t


def film(src, st):
    for sr, a, b, f, _ in segs:
        if sr == src and a - 1e-6 <= st <= b + 1e-6: return fr(f + st - a)
    return [f for sr, a, b, f, _ in segs if sr == src and a > st][0]


def run_end(f0):  # end of the c1 run that holds film time f0
    e = f0
    for sr, a, b, f, g in segs:
        if f <= e + 1e-6 and g > e - 1e-6:
            if sr != "c1": return e
            e = g
    return e


ov = []
for k, (st, src, i) in enumerate(B):
    f0 = film("c1", st)
    f1 = min(film("c1", B[k + 1][0]) if k + 1 < len(B) else END, run_end(f0))
    d = fr(f1 - f0)
    assert i + d <= LEN[src] + 0.01, f"overlay {k} ({src} {i}+{d}) runs past the clip ({LEN[src]:.2f})"
    ov.append({"mode": "full", "src": src, "in": i, "dur": d, "at": ["c1", st]})
E["overlays"] = ov
E["tail"] = {"src": "a13", "in": 8.0, "dur": 2.2}

c = lambda t: ["c1", t]
a1 = lambda t: ["a1", t]
E["cards"] = [
 {"id": "t-lark", "kind": "title", "in": c(6.68), "out": c(11.1), "kicker": "Cukup beli sekali", "title": "Lark A1", "sub": "Hollyland · mic wireless", "y": 330},
 {"id": "b-plug", "kind": "badge", "in": c(15.1), "out": c(17.5), "icon": "plug", "label": "Plug & Play", "x": 394, "y": 340, "glow": "rgba(255,210,63,.6)"},
 {"id": "w-20sen", "kind": "bigword", "in": c(19.2), "out": c(21.34), "word": "20 SEN", "sub": "sebesar syiling", "y": 360, "ring": "#ffd23f"},
 {"id": "b-8g", "kind": "badge", "in": c(21.4), "out": c(23.9), "icon": "magnet", "value": "8 gram", "label": "ada magnet", "x": 394, "y": 300},
 {"id": "w-studio", "kind": "bigword", "in": c(33.94), "out": c(36.35), "word": "STUDIO", "sub": "48kHz / 24-bit", "y": 380},
 {"id": "f-nc", "kind": "feature", "in": c(42.7), "out": c(46.7), "image": "assets/images/p-nc.jpg", "pos": "50% 55%", "stat": "3 Tahap", "label": "lemah · sederhana · kuat"},
 {"id": "b-off", "kind": "badge", "in": a1(0.1), "out": a1(3.25), "icon": "mute", "label": "ANC OFF", "x": 150, "y": 300, "size": 150, "color": "#ff5a5f", "glow": "rgba(255,90,95,.6)"},
 {"id": "b-on", "kind": "badge", "in": a1(3.35), "out": a1(5.98), "icon": "wave", "label": "ANC ON", "x": 150, "y": 300, "size": 150, "color": "#3dff8a", "glow": "rgba(61,255,138,.6)"},
 {"id": "w-clear", "kind": "bigword", "in": a1(13.6), "out": a1(15.7), "word": "CLEAR!", "y": 300, "size": 150},
 {"id": "b-app", "kind": "badge", "in": c(60.6), "out": c(63.4), "image": "assets/images/app-store.jpg", "pos": "28% 40%", "label": "App HollyAudio", "x": 334, "y": 300, "size": 420},
 {"id": "f-gain", "kind": "feature", "in": c(63.4), "out": c(65.56), "image": "assets/images/p-gain.jpg", "pos": "20% 50%", "stat": "Gain 6 Tahap", "label": "laras ikut suara anda", "statSize": 92},
 {"id": "f-eq", "kind": "feature", "in": c(65.64), "out": c(67.8), "image": "assets/images/app-eq.jpg", "pos": "50% 38%", "stat": "EQ + Reverb", "label": "pilih gaya suara sendiri", "statSize": 92},
 {"id": "w-54", "kind": "bigword", "in": c(73.88), "out": c(77.6), "word": "54 JAM", "sub": "dengan charging case", "y": 360, "ring": "#ffd23f"},
 {"id": "w-200", "kind": "bigword", "in": c(79.8), "out": c(82.6), "word": "200 M", "sub": "tanpa putus-putus", "y": 360, "ring": "#3da0ff"},
 {"id": "p-1212", "kind": "promo", "in": c(82.88), "out": c(86.85), "image": "assets/images/promo-product.jpg", "kicker": "JUALAN", "big": "12.12", "sub": "Akhir Tahun · Disember 2026", "name": "Hollyland Lark A1", "shop": "Di TikTok Shop"},
 {"id": "b-puas", "kind": "badge", "in": c(87.7), "out": c(89.45), "icon": "check", "label": "Tak menyesal!", "x": 394, "y": 340, "color": "#3dff8a", "glow": "rgba(61,255,138,.6)"},
 {"id": "cta", "kind": "cta", "in": c(89.78), "buttonAt": c(92.3), "pulseAt": c(92.9), "kicker": "Promosi 12.12", "title": "LARK A1", "by": "Hollyland Wireless Mic", "button": "Tekan beg kuning"},
]
# light-leak flash transitions on the big section changes (style reference)
E["flashes"] = [c(6.68), c(33.94), c(41.28), a1(0.0), c(58.0), c(73.88), c(82.88), c(89.78)]

S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 2.45, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
S.append({"file": "whoosh.mp3", "at": a1(0.0), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo", "badge"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
    if cd["kind"] in ("bigword", "promo"):
        S.append({"file": "impact-bass-2.mp3", "at": cd["in"], "lead": 0.04, "dur": 1.5, "vol": 0.22})
        S.append({"file": "sparkle.mp3", "at": cd["in"], "dur": 1.8, "vol": 0.18})
S += [{"file": "sparkle.mp3", "at": c(8.3), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(92.3), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(92.9), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
