#!/usr/bin/env python3
"""Fill edit.json (everything but the edl, which toolkit/make_edl.py writes from keep.txt).
Mouse Goojodoq Video 10: ElevenLabs voice-over from Drive folder 'Video 10' (3 DPI levels),
edited in the Lark A1 Video 6 style: full-screen dark-gold info cards (tools/custom_scenes.py),
gold lower-thirds over product b-roll, b-roll covering the black voice-over track end to end.
    python3 ../toolkit/make_edl.py . && python3 tools/gen_edit.py && python3 tools/cut.py && python3 tools/build.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "edit.json")
E = json.load(open(P, encoding="utf8"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)
c = lambda t: ["c1", t]

E["sources"] = {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 19)}}
E["theme"] = {
 "fonts": [["Poppins", "assets/fonts/Poppins-600.woff2", 600], ["Poppins", "assets/fonts/Poppins-800.woff2", 800],
           ["Inter", "assets/fonts/Inter-400.woff2", 400], ["Inter", "assets/fonts/Inter-700.woff2", 700]],
 "tokens": {"--ink": "#0b0b0d", "--paper": "#f6efe0", "--gold": "#e2bf5a", "--gold-deep": "#a8842c", "--gold-hi": "#f3d98b",
            "--btn-ink": "#141108", "--ember": "#c8283a", "--serif": "\"Poppins\", Arial, sans-serif",
            "--sans": "\"Inter\", Arial, sans-serif", "--em-style": "normal", "--cap-right": "240px",
            "--title-size": "104px", "--cta-size": "104px", "--slam-size": "150px", "--hook-scrim": ".5", "--btn-size": "38px"}}
E["grade"] = {
 "note": "Silver mouse on a cyan desk: teal-amber LUT calms the cyan and keeps the RGB glow; darker laptop/LED clips lifted.",
 "base": {"intensity": 1, "adjust": {"contrast": 0.1, "highlights": -0.14, "shadows": 0.08, "whites": 0.02, "blacks": -0.03,
          "temperature": 0.02, "vibrance": 0.12, "saturation": 0.03},
          "wheels": {"highlights": {"hue": 45, "amount": 0.04, "level": 0}},
          "details": {"vignette": 0.08, "vignetteFeather": 0.75}},
 "exposure": {**{f"a{i}": 0.0 for i in range(1, 19)}, "c1": 0.0, "a11": 0.06, "a12": 0.12, "a14": 0.12, "a10": 0.06},
 "bakedLut": "grading/teal-amber.cube"}

# ---- hook: voice from frame 0, three quick shots under "Mouse lama terlalu laju untuk kerja halus"
E["hook"] = {"overVoice": True,
 "clips": [{"src": "a11", "in": 0.5, "out": 1.2}, {"src": "a13", "in": 3.0, "out": 3.7}, {"src": "a9", "in": 0.4, "out": 1.1}],
 "lines": [{"text": "MOUSE LAMA", "style": "kicker", "y": 440, "in": 0.05, "out": 2.1},
           {"text": "terlalu laju,", "style": "question", "y": 580, "in": 0.9, "out": 2.1},
           {"text": "KERJA HALUS?", "style": "slam", "y": 830, "in": 1.55, "out": 2.1}]}

# ---- full-frame b-roll over the voice (source time on c1 -> clip, in point); cards sit on top
B = [
 (2.10, "a10", 24.0, "kerja halus: mouse di sebelah laptop"),
 (3.30, "a9", 10.0, "(bawah kad masalah)"),
 (7.44, "a11", 8.0, "setiap kerja ada kelajuan sendiri: kerja di laptop"),
 (10.12, "a12", 0.0, "(bawah kad kerja)"),
 (17.26, "a16", 30.0, "(bawah kad DPI)"),
 (23.60, "a16", 32.0, "DPI: ibu jari pada butang DPI"),
 (26.26, "a11", 18.0, "(bawah kad guna)"),
 (31.82, "a16", 24.0, "ergonomik: tangan atas mouse"),
 (34.50, "a16", 47.0, "92 gram: mouse di tapak tangan"),
 (37.18, "a11", 7.6, "klik tak berbunyi"),
 (38.48, "a16", 4.0, "dicas semula: kabel dicucuk"),
 (39.96, "a5", 8.0, "(bawah kad dua cara)"),
 (43.20, "a10", 0.0, "receiver dikeluarkan dari bawah mouse"),
 (44.96, "a2", 10.0, "kabel dalam kotak"),
 (47.12, "a13", 4.0, "satu mouse, banyak kelajuan: lampu LED"),
 (49.32, "a18", 4.3, "(bawah CTA)"),
]
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["in"], s["out"], t)); t = fr(t + d)
END = t
def film(st):
    for a, b, f in segs:
        if a - 1e-6 <= st <= b + 1e-6: return fr(f + st - a)
    return [f for a, b, f in segs if a > st][0]
ov = []
for k, (st, src, i, note) in enumerate(B):
    f0 = film(st); f1 = film(B[k + 1][0]) if k + 1 < len(B) else END
    ov.append({"mode": "full", "src": src, "in": i, "dur": fr(f1 - f0), "at": c(st), "note": note})
E["overlays"] = ov
E["tail"] = {"src": "a9", "in": 10.0, "dur": 2.0}

# ---- dark-gold info cards (Lark A1 Video 6 style)
E["bcards"] = [
 {"id": "b-masalah", "kind": "list", "tone": "bad", "in": c(3.30), "out": c(7.30), "kicker": "Mouse lama",
  "title": "Tak boleh<br><span class=\"rx\">LARAS</span>", "items": ["Kerja halus: laju", "Main game: perlahan"],
  "i0": c(3.45), "i1": c(4.35), "hero": "mouse", "icons": ["fast", "slow"]},
 {"id": "b-kerja", "kind": "list", "tone": "good", "in": c(10.12), "out": c(16.95), "kicker": "Setiap kerja",
  "title": "Kelajuan<br><span class=\"bx\">SENDIRI</span>", "items": ["Edit gambar: teliti", "Main game: laju"],
  "i0": c(10.5), "i1": c(14.85), "hero": "dial", "icons": ["brush", "game"]},
 {"id": "b-dpi", "kind": "spec", "in": c(17.26), "out": c(23.55), "n": "3", "title": "Tahap<br>DPI",
  "image": "assets/images/p-dpi.jpg", "pos": "50% 78%", "imgW": 520, "imgH": 270, "stat": "3 TAHAP", "statAt": c(18.3),
  "label": "ikut kerja anda", "chips": ["800", "1200", "1600"], "onChip": 2,
  "c0": c(19.75), "c1": c(20.8), "c2": c(22.1)},
 {"id": "l-dpi", "kind": "lower", "in": c(23.60), "out": c(26.0), "kicker": "DPI", "title": "= kelajuan mouse", "y": 300},
 {"id": "b-guna", "kind": "list", "tone": "good", "in": c(26.26), "out": c(31.7), "kicker": "Ikut keperluan anda",
  "title": "Tukar<br><span class=\"bx\">SAHAJA</span>", "items": ["Kerja biasa", "Lukisan", "Main game"],
  "i0": c(28.85), "i1": c(29.8), "i2": c(30.85), "icons": ["doc", "brush", "game"]},
 {"id": "l-ergo", "kind": "lower", "in": c(31.82), "out": c(34.45), "kicker": "Ergonomik", "title": "Selesa di tangan", "y": 300},
 {"id": "l-berat", "kind": "lower", "in": c(34.5), "out": c(36.95), "kicker": "Ringan", "title": "Hanya 92 gram", "y": 300},
 {"id": "l-klik", "kind": "lower", "in": c(37.18), "out": c(38.45), "kicker": "Klik senyap", "title": "Tak berbunyi", "y": 300},
 {"id": "l-cas", "kind": "lower", "in": c(38.5), "out": c(39.8), "kicker": "Bateri", "title": "Boleh dicas", "y": 300},
 {"id": "b-dua", "kind": "spec", "in": c(39.96), "out": c(43.2), "n": "2", "title": "Cara<br>sambungan",
  "image": "assets/images/p-duamod.jpg", "pos": "50% 45%", "imgW": 520, "imgH": 270, "stat": "2 MOD", "statAt": c(40.3),
  "label": "", "chips": ["Bluetooth", "Receiver"], "c0": c(41.35), "c1": c(42.35)},
 {"id": "l-simpan", "kind": "lower", "in": c(43.25), "out": c(44.92), "kicker": "Receiver", "title": "Simpan di bawah", "y": 300},
 {"id": "l-kabel", "kind": "lower", "in": c(44.96), "out": c(46.85), "kicker": "Dalam kotak", "title": "Ada kabel cas", "y": 300},
 {"id": "l-satu", "kind": "lower", "in": c(47.12), "out": c(49.2), "kicker": "Satu mouse", "title": "Banyak kelajuan", "y": 300},
 {"id": "b-cta", "kind": "cta", "in": c(49.32), "kicker": "Wireless Mouse", "image": "assets/images/p-hero.jpg", "pos": "50% 55%",
  "title": "GOOJODOQ", "label": "3 tahap DPI · 2 mod", "button": "Tekan beg kuning", "buttonAt": c(49.45)},
]
E["cards"] = []

# ---- sound: whoosh on every b-roll change, pop on chips, bass on the hook slam and the button
S = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
     {"file": "impact-bass-1.mp3", "at": 1.55, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for st, src, i, note in B:
    S.append({"file": "whoosh.mp3", "at": c(st), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for cd in E["bcards"]:
    for k in ("i0", "i1", "i2", "c0", "c1", "c2"):
        if k in cd:
            S.append({"file": "pop.mp3", "at": cd[k], "lead": 0.1, "dur": 0.72, "vol": 0.28})
    if cd["kind"] == "lower":
        S.append({"file": "pop.mp3", "at": cd["in"], "lead": 0.1, "dur": 0.72, "vol": 0.22})
S += [{"file": "sparkle.mp3", "at": c(18.3), "dur": 1.8, "vol": 0.22},
      {"file": "sparkle.mp3", "at": c(47.2), "dur": 1.8, "vol": 0.2},
      {"file": "impact-bass-1.mp3", "at": c(49.45), "lead": 0.04, "dur": 2.1, "vol": 0.32}]
E["sfx"] = S
json.dump(E, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"film {END:.2f}s + tail; {len(ov)} overlays, {len(E['bcards'])} cards, {len(S)} sfx")
