#!/usr/bin/env python3
"""Fill edit.json (everything but the edl, which toolkit/make_edl.py writes from keep.txt).
The voice-over (c1) is a black track: full-frame b-roll covers it end to end. The fan test (b3)
plays with its own sound and picture, so overlays stop where the b3 run starts.
    python3 tools/gen_edit.py   (after make_edl)"""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
E = json.load(open(P, encoding="utf8"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)
N = 15
E["sources"] = {"c1": "assets/video/c1.mp4", "c2": "assets/video/c2.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, N + 1)},
                **{f"b{i}": f"assets/video/b{i}.mp4" for i in (1, 2, 3)}}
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
 "exposure": {**{f"a{i}": 0.0 for i in range(1, N + 1)}, "c1": 0.0, "c2": 0.0, "a10": 0.18, "a9": 0.06, "a1": 0.05, "b1": 0.0, "b2": 0.0, "b3": 0.0},
 "bakedLut": "grading/teal-amber.cube"}
E["hook"] = {"overVoice": True,
 "clips": [{"src": "a15", "in": 3.0, "out": 3.9, "crop": {"z": 1.6, "y": 0.34}}, {"src": "a12", "in": 0.3, "out": 1.2}, {"src": "a8", "in": 1.0, "out": 1.9},
           {"src": "a14", "in": 1.6, "out": 2.5}, {"src": "a7", "in": 8.0, "out": 8.9}, {"src": "a6", "in": 2.6, "out": 3.52}],
 "lines": [{"text": "KENAPA RAMAI", "style": "kicker", "y": 560, "in": 0.05, "out": 3.1},
           {"text": "content creator pilih mic ni?", "style": "question", "y": 640, "in": 0.6, "out": 3.1},
           {"text": "5 SEBAB!", "style": "slam", "y": 560, "in": 3.15, "out": 5.4},
           {"text": "kenapa ia berbaloi", "style": "kicker", "y": 860, "in": 4.3, "out": 5.4}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point)
B = [
 (6.11, "b1", 2.0),    # Hollyland Lark A1 (box front)
 (8.31, "a9", 0.0),    # mic wireless untuk phone
 (9.99, "a6", 2.6),    # sebab pertama: kecil (case open)
 (11.87, "a8", 0.0),   # syiling 20 sen, 8 gram
 (15.77, "b2", 44.0),  # ada magnet (magnet test)
 (16.85, "a15", 1.5),  # klip dekat baju, tak nampak
 (19.37, "a7", 7.9),   # sebab kedua: plug and play (USB-C receiver)
 (21.71, "a9", 2.5),   # cucuk ke phone, terus rakam
 (26.55, "a15", 6.0),  # sebab ketiga: noise cancellation
 (30.69, "b3", 6.8),   # bawah kipas laju
 (36.35, "a6", 24.0),  # sebab keempat
 (38.19, "a9", 0.5),   # download app HollyAudio
 (41.0, "a6", 13.5),   # gain 6 tahap
 (42.4, "a6", 20.0),   # EQ dan reverb
 (45.53, "b1", 42.0),  # sebab kelima: tahan lama
 (47.66, "a11", 0.0),  # jarak jauh
 (49.89, "a7", 2.0),   # bateri 54 jam dengan case
 (52.81, "a11", 2.3),  # jarak 200 meter
 (55.39, "a13", 1.5),  # case dalam genggaman
 (58.29, "a10", 0.0),  # bawa ke mana-mana
 (60.41, "a14", 1.5),  # cukup beli sekali je
 (82.78, "a6", 2.6, "c2"),   # jualan 12.12 (Video 2 VO line; poster card on top)
 (89.78, "a3", 1.5, "c2"),   # beli waktu promosi dan sale
 (61.71, "a14", 5.0),  # CTA
]
B = [b if len(b) == 4 else (*b, "c1") for b in B]
VO = ("c1", "c2")
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["src"], s["in"], s["out"], t, fr(t + d))); t = fr(t + d)
END = t


def film(src, st):
    for sr, a, b, f, _ in segs:
        if sr == src and a - 1e-6 <= st <= b + 1e-6: return fr(f + st - a)
    return [f for sr, a, b, f, _ in segs if sr == src and a > st][0]


def run_end(f0):  # end of the voice-over run that holds film time f0
    e = f0
    for sr, a, b, f, g in segs:
        if f <= e + 1e-6 and g > e + 1e-6:
            if sr not in VO: return e
            e = g
    return e


NOFACE = {"z": 1.6, "y": 0.34}  # a15 (collar clip): zoom in below the chin
ov = []
for k, (st, src, i, vo) in enumerate(B):
    f0 = film(vo, st)
    f1 = min(film(B[k + 1][3], B[k + 1][0]) if k + 1 < len(B) else END, run_end(f0))
    d = fr(f1 - f0)
    assert i + d <= LEN[src] + 0.01, f"overlay {k} ({src} {i}+{d}) runs past the clip ({LEN[src]:.2f})"
    ov.append({"mode": "full", "src": src, "in": i, "dur": d, "at": [vo, st], **({"crop": NOFACE} if src == "a15" else {})})
E["overlays"] = ov
E["tail"] = {"src": "a13", "in": 8.0, "dur": 2.2}

c = lambda t: ["c1", t]
b3 = lambda t: ["b3", t]
E["cards"] = [
 {"id": "t-lark", "kind": "title", "in": c(6.11), "out": c(9.9), "kicker": "5 sebab berbaloi", "title": "Lark A1", "sub": "Hollyland · mic wireless untuk phone", "y": 330},
 {"id": "w-1", "kind": "bigword", "in": c(10.0), "out": c(11.55), "word": "#1", "sub": "kecil gila", "y": 360, "size": 220},
 {"id": "w-20sen", "kind": "bigword", "in": c(12.4), "out": c(14.4), "word": "20 SEN", "sub": "sebesar syiling", "y": 360, "ring": "#ffd23f"},
 {"id": "b-8g", "kind": "badge", "in": c(14.45), "out": c(16.6), "icon": "magnet", "value": "8 gram", "label": "ada magnet", "x": 394, "y": 300},
 {"id": "w-2", "kind": "bigword", "in": c(19.4), "out": c(21.55), "word": "#2", "sub": "plug & play", "y": 360, "size": 220},
 {"id": "b-plug", "kind": "badge", "in": c(21.76), "out": c(25.8), "icon": "plug", "label": "Type-C · terus rakam", "x": 394, "y": 340, "glow": "rgba(255,210,63,.6)"},
 {"id": "w-3", "kind": "bigword", "in": c(26.6), "out": c(28.0), "word": "#3", "sub": "ANC", "y": 360, "size": 220},
 {"id": "f-nc", "kind": "feature", "in": c(28.05), "out": c(30.2), "image": "assets/images/p-nc.jpg", "pos": "50% 55%", "stat": "3 Tahap", "label": "lemah · sederhana · kuat"},
 {"id": "b-off", "kind": "badge", "in": b3(15.1), "out": b3(20.6), "icon": "mute", "label": "ANC OFF", "x": 150, "y": 300, "size": 150, "color": "#ff5a5f", "glow": "rgba(255,90,95,.6)"},
 {"id": "b-on", "kind": "badge", "in": b3(20.9), "out": b3(23.3), "icon": "wave", "label": "ANC ON", "x": 150, "y": 300, "size": 150, "color": "#3dff8a", "glow": "rgba(61,255,138,.6)"},
 {"id": "w-clear", "kind": "bigword", "in": b3(23.4), "out": b3(25.5), "word": "CLEAR!", "y": 300, "size": 150},
 {"id": "w-4", "kind": "bigword", "in": c(36.4), "out": c(37.8), "word": "#4", "sub": "app", "y": 360, "size": 220},
 {"id": "b-app", "kind": "badge", "in": c(38.6), "out": c(40.95), "image": "assets/images/app-store.jpg", "pos": "28% 40%", "label": "App HollyAudio", "x": 334, "y": 300, "size": 420},
 {"id": "f-gain", "kind": "feature", "in": c(41.0), "out": c(42.4), "image": "assets/images/p-gain.jpg", "pos": "20% 50%", "stat": "Gain 6 Tahap", "label": "ikut suara", "statSize": 92},
 {"id": "f-eq", "kind": "feature", "in": c(42.44), "out": c(45.25), "image": "assets/images/app-eq.jpg", "pos": "50% 38%", "stat": "EQ + Reverb", "label": "ikut gaya suara anda", "statSize": 92},
 {"id": "w-5", "kind": "bigword", "in": c(45.6), "out": c(49.6), "word": "#5", "sub": "tahan lama & jarak jauh", "y": 360, "size": 220},
 {"id": "w-54", "kind": "bigword", "in": c(49.94), "out": c(52.65), "word": "54 JAM", "sub": "dengan charging case", "y": 360, "ring": "#ffd23f"},
 {"id": "w-200", "kind": "bigword", "in": c(52.86), "out": c(55.0), "word": "200 M", "sub": "jarak tanpa putus", "y": 360, "ring": "#3da0ff"},
 {"id": "b-sekali", "kind": "badge", "in": c(60.46), "out": c(61.68), "icon": "check", "label": "Sekali beli!", "x": 394, "y": 340, "color": "#3dff8a", "glow": "rgba(61,255,138,.6)"},
 {"id": "p-1212", "kind": "promo", "in": ["c2", 82.85], "out": ["c2", 86.82], "image": "assets/images/promo-product.jpg", "kicker": "JUALAN", "big": "12.12", "sub": "Akhir Tahun · Disember 2026", "name": "Hollyland Lark A1", "shop": "Di TikTok Shop"},
 {"id": "cta", "kind": "cta", "in": c(61.71), "buttonAt": c(62.0), "pulseAt": c(62.7), "kicker": "Promosi 12.12", "title": "LARK A1", "by": "Hollyland Wireless Mic", "button": "Tekan beg kuning"},
]
# light-leak flash transitions on each new reason (style reference)
E["flashes"] = [c(6.11), c(9.99), c(19.37), c(26.55), b3(15.0), c(36.35), c(45.53), ["c2", 82.78], c(61.71)]

S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 3.15, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i, vo in B:
    S.append({"file": "whoosh.mp3", "at": [vo, st], "lead": 0.13, "dur": 0.57, "vol": 0.22})
S.append({"file": "whoosh.mp3", "at": b3(15.0), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["cards"]:
    if cd["kind"] in ("feature", "photo", "badge"):
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
    if cd["kind"] in ("bigword", "promo"):
        S.append({"file": "impact-bass-2.mp3", "at": cd["in"], "lead": 0.04, "dur": 1.5, "vol": 0.22})
        S.append({"file": "sparkle.mp3", "at": cd["in"], "dur": 1.8, "vol": 0.18})
S += [{"file": "sparkle.mp3", "at": c(6.2), "dur": 1.8, "vol": 0.22},
      {"file": "pop.mp3", "at": c(62.0), "lead": 0.1, "dur": 0.72, "vol": 0.35},
      {"file": "impact-bass-1.mp3", "at": c(62.7), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['cards'])} cards, {len(S)} sfx")
