#!/usr/bin/env python3
"""Kurma Ajwa Video 11: writes hook/overlays/cards/sfx into edit.json (run after make_edl.py).
B-roll cues are voice-over source times; each shot lasts until the next cue."""
import json, os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "edit.json")
E = json.load(open(P, encoding="utf8"))
fr = lambda t: round(round(t * 30) / 30, 4)
starts, t = [], 0
for s in E["edl"]:
    starts.append(t); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
END = t
def film(c):
    for s, st in zip(E["edl"], starts):
        if c < s["in"]: return st
        if c <= s["out"]: return fr(st + c - s["in"])
C = lambda x: fr(film(x))
HOOK = C(3.21)
h = fr(HOOK / 3)
E["theme"]["tokens"]["--slam-size"] = "82px"
E["hook"] = {"overVoice": True, "clips": [
    {"src": "v6", "in": 17.0, "out": 17.0 + h}, {"src": "v4", "in": 1.3, "out": 1.3 + h},
    {"src": "v8", "in": 0.2, "out": 0.2 + fr(HOOK - 2 * h)}],
  "lines": [{"text": "ADA YANG BERKATA", "style": "kicker", "y": 560, "in": 0.03, "out": HOOK - .03},
            {"text": "“Saya mahu", "style": "question", "y": 640, "in": C(1.42), "out": HOOK - .03},
            {"text": "BERSEDEKAH”", "style": "slam", "y": 775, "in": C(1.95), "out": HOOK - .03}]}
SHOTS = [(3.21, "v9", 1.9), (5.57, "v8", 5.6), (8.46, "v6", 0.4), (9.77, "v8", 3.4), (12.46, "v7", 3.3),
  (15.24, "v7", 18.4), (17.49, "v7", 5.1), (19.52, "v7", 29.7), (21.02, "v6", 25.8), (24.04, "v3", 13.2),
  (25.53, "v9", 44.4), (27.91, "v5", 26.1), (29.88, "v1", 26.4), (31.88, "v9", 6.4), (33.5, "v6", 21.3),
  (34.66, "v9", 9.0), (35.49, "v9", 52.9), (37.72, "v5", 23.9), (38.69, "v3", 16.6), (41.01, "v6", 6.6),
  (43.17, "v2", 0.8), (44.64, "v10", 1.9), (46.66, "v2", 3.0), (48.00, "v9", 62.2)]
cues = [C(c) for c, *_ in SHOTS] + [END]
E["overlays"] = [{"mode": "full", "src": s, "in": i, "dur": fr(b - a), "at": a}
                 for (_, s, i), a, b in zip(SHOTS, cues, cues[1:])]
def title(id, a, b, k, t, s, y=330): return {"id": id, "kind": "title", "in": C(a), "out": C(b), "kicker": k, "title": t, "sub": s, "y": y}
def photo(id, a, b, img, tag, pos="50% 50%"): return {"id": id, "kind": "photo", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "tag": tag, "pos": pos}
def feat(id, a, b, img, st, l, size=104): return {"id": id, "kind": "feature", "in": C(a), "out": C(b), "image": f"assets/images/{img}.jpg", "stat": st, "label": l, "statSize": size}
E["cards"] = [
  title("t-mampu", 3.21, 5.2, "Tetapi saya", "Tidak Mampu?", "dengar pesan Nabi ini"),
  title("t-rasul", 5.57, 9.5, "Tunjuk ajar", "Rasulullah S.A.W.", "mengajar kita"),
  title("t-pelihara", 9.77, 12.2, "Sabda Nabi S.A.W.", "Peliharalah Diri", "daripada api neraka"),
  title("t-bukhari", 14.75, 17.44, "Hadis riwayat", "Imam Bukhari", "Sahih al-Bukhari, no. 1417"),
  feat("f-separuh", 17.49, 20.7, "separuh", "Separuh biji", "betapa ringannya", 88),
  title("t-ikhlas", 21.02, 23.9, "Betapa besarnya", "Nilai Ikhlas", "biar sedikit"),
  photo("p-ramadan", 24.04, 25.41, "ramadan", "Ramadan ini", "50% 45%"),
  title("t-ada", 27.91, 29.6, "Mulakan dengan", "Apa Yang Ada", "walau sedikit"),
  title("t-pek", 29.88, 31.7, "Belilah", "1 Pek Kurma", "Uhud Food"),
  {"id": "k-kongsi", "kind": "chapter", "in": C(31.88), "out": C(37.45), "name": "Kongsi beberapa biji", "tag": "dengan orang sekeliling",
   "nodes": [{"label": "Jiran", "at": C(33.76)}, {"label": "Rakan", "at": C(34.68)}, {"label": "Tukang kebersihan", "at": C(35.8)}]},
  photo("p-makan", 38.69, 40.8, "makan", "Jaga pemakanan", "50% 50%"),
  feat("f-sederhana", 41.01, 42.85, "uhud2", "Sederhana", "jangan berlebihan", 96),
  photo("p-air", 43.17, 44.4, "airsuam", "Minum air", "50% 60%"),
  title("t-produk", 44.64, 47.8, "Uhud Food", "Ajwa Mix 1 kg", "Asli dan Berpatutan!"),
  {"id": "cta", "kind": "cta", "in": C(48.0), "buttonAt": C(48.3), "pulseAt": C(49.5),
   "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD", "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"}]
wh = lambda t, v=.2: {"file": "whoosh.mp3", "at": t, "lead": .13, "dur": .57, "vol": v}
pop = lambda t, v=.3: {"file": "pop.mp3", "at": t, "lead": .1, "dur": .72, "vol": v}
E["sfx"] = [{**wh(0, .25), "lead": 0}, {"file": "impact-bass-1.mp3", "at": C(1.95), "lead": .04, "dur": 2.1, "vol": .3}]
E["sfx"] += [wh(c) for c in cues[:-1]]
E["sfx"] += [pop(c["in"]) for c in E["cards"] if c["kind"] in ("photo", "feature")]
E["sfx"] += [{"file": "sparkle.mp3", "at": C(x), "dur": 1.8, "vol": .25} for x in (21.2, 44.8)]
E["sfx"] += [pop(C(x)) for x in (33.76, 34.68, 35.8)]
E["sfx"] += [pop(C(48.3), .35), {"file": "impact-bass-1.mp3", "at": C(49.5), "lead": .04, "dur": 2.1, "vol": .35}]
E["tail"] = {"src": "v9", "in": 68.4, "dur": 2.2}
json.dump(E, open(P, "w"), ensure_ascii=False, indent=1)
print(f"hook {HOOK}s, voice ends {END}s"); print([(round(c, 2), s) for c, (_, s, _i) in zip(cues, SHOTS)])
