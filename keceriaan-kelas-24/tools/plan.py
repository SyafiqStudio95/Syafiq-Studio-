#!/usr/bin/env python3
"""Writes edit.json (hook, overlays, cards, sfx) around the cuts in keep.txt. Overlay lengths run
to the next overlay, so moving a cut re-times everything:
    python3 tools/plan.py && python3 tools/cut.py && python3 tools/build.py"""
import json, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = os.path.join(R, "edit.json")
fr = lambda t: round(round(t * 30) / 30, 4)
hover = json.load(open(os.path.join(R, "../hover-ball-3/edit.json"), encoding="utf8"))
E = {"sources": {k: f"assets/video/{k}.mp4" for k in ["c1"] + [f"a{i}" for i in range(1, 10)]}, "theme": hover["theme"], "grade": hover["grade"], "edl": []}
E["theme"]["tokens"] = {"--ink": "#0b1a12", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
  "--btn-ink": "#1d1400", "--ember": "#ff4f7b", "--serif": '"Poppins", Arial, sans-serif', "--sans": '"Inter", Arial, sans-serif',
  "--em-style": "normal", "--cap-right": "300px", "--cta-size": "104px", "--title-size": "112px", "--slam-size": "116px", "--hook-scrim": ".45", "--panel": "440px"}
E["grade"]["note"] = "Same look as Video 23: soft teal-amber LUT, poster colours lively, cream walls neutral."
E["grade"]["exposure"] = {"c1": 0, "a1": 0, "a2": 0.08, "a3": 0.08, "a4": 0.04, "a5": 0, "a6": 0.04, "a7": -0.05, "a8": 0, "a9": 0.04}
json.dump(E, open(J, "w")); subprocess.run([sys.executable, os.path.join(R, "../toolkit/make_edl.py"), R], check=True)
E = json.load(open(J)); t = 0; st = []
for s in E["edl"]:
    s["film"] = fr(t); t = fr(t + fr(s["out"]) - fr(s["in"])); st.append(s["film"])
END = t
def film(x):
    for s in E["edl"]:
        if s["in"] - 1e-6 <= x <= s["out"] + 1e-6: return fr(s["film"] + x - s["in"])
        if x < s["in"]: return s["film"]
c = lambda x: ["c1", x]
h = fr(st[1] / 3)
E["hook"] = {"overVoice": True, "clips": [{"src": a, "in": i, "out": round(i + (h if n < 2 else fr(st[1] - 2 * h)), 4)} for n, (a, i) in enumerate([("a1", 2.2), ("a4", 3.0), ("a5", 3.0)])],
  "lines": [{"text": "TINGGAL", "style": "kicker", "y": 540, "in": 0.05, "out": fr(st[1] - .05)},
            {"text": "beberapa hari", "style": "question", "y": 620, "in": 0.2, "out": fr(st[1] - .05)},
            {"text": "sekolah buka!", "style": "slam", "y": 860, "in": 1.85, "out": fr(st[1] - .05)}]}
OV = [("a7", 0.3, 3.42), ("a8", 0.5, 5.64), ("a6", 0.6, 7.5), ("a1", 0.2, 9.34), ("a3", 5.0, 12.08),
      ("a1", 1.0, 15.06), ("a2", 1.0, 16.22), ("a9", 0.8, 17.24), ("a4", 0.5, 18.30), ("a3", 1.2, 19.56), ("a5", 0.6, 20.90),
      ("a6", 0.0, 22.19), ("a6", 2.8, 22.80), ("a2", 3.0, 24.50), ("a4", 9.0, 27.41), ("a5", 5.4, 30.96), ("a1", 3.6, 32.88), ("a4", 11.6, 35.80)]
f = [film(x[2]) for x in OV] + [END]
E["overlays"] = [{"mode": "full", "src": a, "in": i, "dur": fr(f[n + 1] - f[n]), "at": f[n]} for n, (a, i, _) in enumerate(OV)]
E["tail"] = {"src": "a6", "in": 2.9, "dur": 1.8}
img = "assets/images/"
E["cards"] = [
 {"id": "senarai", "kind": "checklist", "in": c(3.42), "out": c(7.24), "head": "Persediaan Cikgu",
  "rows": [{"text": "Buku rekod", "at": c(3.95)}, {"text": "Alat tulis", "at": c(4.35)}, {"text": "Meja & kerusi", "at": c(4.75)}, {"text": "Hiasan kelas?", "at": c(5.75)}]},
 {"id": "title-main", "kind": "title", "in": c(7.5), "out": c(9.29), "kicker": "Kenalkan", "title": "Set Keceriaan Kelas", "sub": "edisi 2027", "y": 330},
 {"id": "f-design", "kind": "feature", "in": c(9.34), "out": c(11.75), "image": img + "pilihan43.jpg", "pos": "50% 50%", "stat": "43 design", "label": "pilih tema kegemaran"},
 {"id": "f-hantar", "kind": "feature", "in": c(12.08), "out": c(14.76), "image": img + "set-space.jpg", "pos": "50% 50%", "stat": "1–2 hari", "label": "ready stock · terus dihantar"},
 {"id": "lapan", "kind": "counter", "in": c(15.06), "out": c(24.06), "items": [
   {"name": "Selamat Datang", "at": c(15.06)}, {"name": "Peraturan Kelas", "at": c(16.22)}, {"name": "Jadual Waktu", "at": c(17.24)}, {"name": "Jadual Tugasan", "at": c(18.30)},
   {"name": "Carta Organisasi", "at": c(19.56)}, {"name": "Carta Hari Lahir", "at": c(20.90)}, {"name": "Parking Lot", "at": c(22.19), "image": img + "parking-lot.jpg"},
   {"name": "Carta Ganjaran", "at": c(22.80), "image": img + "carta-ganjaran.jpg"}]},
 {"id": "f-kalis", "kind": "feature", "in": c(24.5), "out": c(27.08), "image": img + "set-ocean.jpg", "pos": "50% 50%", "stat": "Kalis air", "label": "tebal & tahan lasak"},
 {"id": "f-yuran", "kind": "feature", "in": c(27.41), "out": c(30.66), "image": img + "cikgu-murid.jpg", "pos": "50% 40%", "stat": "RM2–3", "label": "seorang pun dah cukup"},
 {"id": "p-tanggung", "kind": "photo", "in": c(30.96), "out": c(32.5), "image": img + "murid-aktif.jpg", "pos": "50% 50%", "tag": "Lebih bertanggungjawab"},
 {"id": "cta", "kind": "cta", "in": c(32.88), "buttonAt": c(33.0), "pulseAt": c(35.9), "kicker": "Keceriaan Kelas 2027", "title": "Kelas Ceria!", "by": "murid teruja · cikgu meroket", "button": "Klik beg kuning"}]
def fx(file, at, vol, lead=0.0, dur=0.57): return {"file": file + ".mp3", "at": at, "lead": lead, "dur": dur, "vol": vol}
whoosh = lambda at, v=.25: fx("whoosh", at, v, .13)
pop = lambda at, v=.3: fx("pop", at, v, .1, .72)
E["sfx"] = [fx("whoosh", 0.0, .22), fx("impact-bass-1", 1.85, .28, .04, 2.1)]
E["sfx"] += [whoosh(f[n], .18 if 6 <= n <= 12 else .25) for n in range(len(OV))]
E["sfx"] += [pop(c(x), .22) for x in (3.95, 4.35, 4.75)] + [pop(c(5.75), .35)]
E["sfx"] += [pop(c(x)) for x in (9.36, 12.1, 24.52, 27.43, 30.98)] + [pop(c(x), .24) for x in (15.08, 16.24, 17.26, 18.32, 19.58, 20.92, 22.21, 22.82)]
E["sfx"] += [fx("impact-bass-1", c(7.5), .3, .04, 2.1), fx("sparkle", c(7.6), .25, 0, 1.8), pop(c(33.05), .35), fx("impact-bass-1", c(35.82), .32, .04, 2.1)]
for s in E["edl"]: del s["film"]
json.dump(E, open(J, "w"), ensure_ascii=False, indent=1)
print("film", END + E["tail"]["dur"])
