#!/usr/bin/env python3
"""Fill edit.json (hook, overlays, cards, sfx, tail) for the Earbud ST9 ad.
Voice-over is c1 (audio on a plain plate); every second of picture is b-roll (full overlays).
Anchors are voice-over source times; overlay durations are computed in film time."""
import json
E = json.load(open("edit.json"))
FPS = 30
fr = lambda t: round(round(t * FPS) / FPS, 4)
for s in E["edl"]:
    s["z"] = 1.0
    if s["src"] == "c1":
        s["out"] = min(s["out"], 48.9)
    else:  # 10 s sound test: end on the song's own pause, slow push-in halfway so the shot doesn't sit still
        s["out"] = min(s["out"], 41.66)
        s["punch"] = [["c8", 36.4]]
segs, t = [], 0.0
for s in E["edl"]:
    d = fr(fr(s["out"]) - fr(s["in"])); segs.append((s["src"], s["in"], s["out"], t)); t = fr(t + d)
END = t
def film(st, src="c1"):
    for sr, a, b, f in segs:
        if sr == src and a - 1e-6 <= st <= b + 1e-6: return fr(f + st - a)
    return min(f for sr, a, b, f in segs if sr == src and a > st)

# hook: three muted product shots over the opening question, ending where "Jom tengok" begins
H = film(2.99)
hk = [("c12", 18.6), ("c13", 2.6), ("c5", 26.6)]
dd = fr(H / 3)
E["hook"] = {"overVoice": True,
  "clips": [{"src": s, "in": a, "out": round(a + (dd if i < 2 else H - 2 * dd), 4)} for i, (s, a) in enumerate(hk)],
  "lines": [
    {"text": "Tengah cari", "style": "kicker", "y": 560, "in": 0.05, "out": H},
    {"text": "earbud bajet", "style": "question", "y": 640, "in": 0.35, "out": H},
    {"text": "tapi OKAY?", "style": "slam", "y": 790, "in": 1.55, "out": H}]}

# b-roll: (voice-over time it starts on, clip, clip in-point)
B = [(2.99, "c2", 0.4), (5.55, "c21", 0.6), (7.93, "c19", 5.5), (11.75, "c12", 33.0), (13.45, "c13", 9.0),
     (15.55, "c4", 15.0), (17.65, "c19", 9.0), ((31.57, "c8"), None, 0), (19.49, "c6", 1.0), (21.6, "c10", 0.5), (23.61, "c9", 2.0),
     (25.99, "c14", 2.5), (28.77, "c14", 7.5), (31.53, "c19", 2.0), (33.77, "c14", 11.5), (36.27, "c19", 11.0),
     (38.93, "c14", 15.0), (41.27, "c5", 17.0), (43.3, "c12", 12.0), (45.43, "c17", 12.5)]
# an entry with no clip leaves the A-roll in view: the c8 sound test (phone playing a song beside the buds)
F = lambda v: film(*v) if isinstance(v, tuple) else film(v)
K = lambda v: [v[1], v[0]] if isinstance(v, tuple) else ["c1", v]
E["overlays"] = []
for i, (v, src, a) in enumerate(B):
    nxt = F(B[i + 1][0]) if i + 1 < len(B) else END
    if src:
        E["overlays"].append({"mode": "full", "src": src, "in": a, "dur": fr(nxt - F(v)), "at": K(v)})
E["tail"] = {"src": "c17", "in": 16.4, "dur": 2.2}

A = lambda x: ["c1", x]
I = "assets/images/"
E["cards"] = [
  {"id": "t-main", "kind": "title", "in": A(3.04), "out": A(5.3), "kicker": "Jom tengok", "title": "Solohour ST9",
   "sub": "true wireless earbuds", "y": 330},
  {"id": "f-kecil", "kind": "feature", "in": A(5.6), "out": A(7.7), "image": I + "small.jpg", "pos": "40% 50%",
   "stat": "Kecil", "label": "senang masuk poket"},
  {"id": "f-ringan", "kind": "feature", "in": A(8.0), "out": A(11.5), "image": I + "light.jpg", "pos": "35% 45%",
   "stat": "3.5 g", "label": "selesa dipakai lama"},
  {"id": "f-warna", "kind": "feature", "in": A(11.8), "out": A(13.3), "image": I + "warna.jpg", "pos": "50% 45%",
   "stat": "Hitam · Putih", "statSize": 84, "label": "dua pilihan warna"},
  {"id": "f-13mm", "kind": "feature", "in": A(13.5), "out": A(17.45), "image": I + "driver.jpg", "pos": "60% 50%",
   "stat": "13 mm", "label": "pemacu besar, bunyi padu"},
  {"id": "t-dengar", "kind": "title", "in": A(17.7), "out": A(19.35), "kicker": "Jom dengar", "title": "Kualiti Audio",
   "sub": "bunyi padu, jernih", "y": 330},
  {"id": "f-bt", "kind": "feature", "in": A(19.55), "out": A(23.5), "image": I + "bt6.jpg", "pos": "50% 50%",
   "stat": "BT 6.0", "label": "stabil & low latency"},
  {"id": "t-game", "kind": "title", "in": A(23.66), "out": A(25.85), "kicker": "Sesuai untuk", "title": "Game & Video",
   "sub": "tiada lag", "y": 330},
  {"id": "p-sentuh", "kind": "photo", "in": A(26.04), "out": A(28.55), "image": I + "sentuh.jpg", "pos": "50% 40%",
   "tag": "Sentuh saja!"},
  {"id": "c-lagu", "kind": "chapter", "in": A(28.82), "out": A(36.05), "num": "♪", "name": "Kawal lagu",
   "tag": "tap pada earbud", "nodes": [
     {"at": A(30.68), "label": "1×", "sub": "main / jeda"},
     {"at": A(32.82), "label": "2×", "sub": "lagu depan"},
     {"at": A(35.18), "label": "3×", "sub": "lagu belakang"}]},
  {"id": "c-call", "kind": "chapter", "in": A(36.32), "out": A(41.05), "num": "☎", "name": "Panggilan",
   "tag": "terus dari earbud", "nodes": [
     {"at": A(37.4), "label": "2×", "sub": "angkat"},
     {"at": A(39.76), "label": "Tahan 2s", "sub": "tolak"}]},
  {"id": "f-ipx4", "kind": "feature", "in": A(41.32), "out": A(45.3), "image": I + "ipx4.jpg", "pos": "50% 50%",
   "stat": "IPX4", "label": "tahan peluh masa bersukan"},
  {"id": "cta", "kind": "cta", "in": A(45.48), "buttonAt": A(46.36), "pulseAt": A(47.6), "kicker": "Solohour ST9",
   "title": "Earbud Bajet Padu", "by": "hitam · putih", "button": "Tekan beg kuning"}]

sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.22},
       {"file": "impact-bass-1.mp3", "at": 1.55, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for v, *_ in B:
    sfx.append({"file": "whoosh.mp3", "at": K(v), "lead": 0.13, "dur": 0.57, "vol": 0.22})
for c in E["cards"]:
    if c["kind"] in ("feature", "photo"):
        sfx.append({"file": "pop.mp3", "at": c["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
    if c["kind"] == "title":
        sfx.append({"file": "sparkle.mp3", "at": c["in"], "dur": 1.8, "vol": 0.2})
    for n in c.get("nodes", []):
        sfx.append({"file": "pop.mp3", "at": n["at"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
sfx.append({"file": "pop.mp3", "at": A(46.36), "lead": 0.1, "dur": 0.72, "vol": 0.35})
sfx.append({"file": "impact-bass-1.mp3", "at": A(47.6), "lead": 0.04, "dur": 2.1, "vol": 0.3})
E["sfx"] = sfx

E["theme"]["tokens"].update({"--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
                             "--ember": "#ff6a1a", "--ink": "#0b1418"})
E["grade"]["note"] = "Black product on a cyan desk: teal-amber LUT, slight lift for the dark case."
E["grade"]["exposure"] = {**{k: 0.0 for k in E["sources"]}, "c6": 0.08, "c8": 0.05, "c10": 0.05, "c5": 0.03}
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
print("film", END, "hook", H)
