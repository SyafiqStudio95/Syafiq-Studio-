import json, subprocess, sys, os
P = sys.argv[1]
hb = json.load(open(os.path.join(os.path.dirname(P), "hover-ball-3/edit.json")))
E = {"sources": {"c1": "assets/video/c1.mp4", **{f"a{i}": f"assets/video/a{i}.mp4" for i in range(1, 11)}}}
E["theme"] = {"fonts": hb["theme"]["fonts"], "tokens": {
 "--ink": "#120a06", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#e0a800", "--gold-hi": "#ffe680",
 "--btn-ink": "#1d1400", "--ember": "#b0412a", "--serif": "\"Poppins\", Arial, sans-serif", "--sans": "\"Inter\", Arial, sans-serif",
 "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px", "--title-size": "104px", "--slam-size": "120px",
 "--hook-scrim": ".45", "--panel": "440px", "--btn-hi": "#ffe45c", "--btn-deep": "#ffb400", "--yellow": "#ffd23f"}}
g = hb["grade"]; g["note"] = "Teal-amber: the blue backdrop softened, dates warmer; darker unboxing/bag clips lifted."
g["exposure"] = {"c1": 0, "a1": 0.1, "a2": 0.18, "a3": 0.05, "a4": 0.05, "a5": 0, "a6": 0, "a7": 0, "a8": 0.12, "a9": 0, "a10": 0}
E["grade"] = g
E["hook"] = {"overVoice": True, "clips": [
  {"src": "a8", "in": 0.6, "out": 1.53}, {"src": "a7", "in": 16.6, "out": 17.53}, {"src": "a1", "in": 18.4, "out": 19.33}],
 "lines": [
  {"text": "HAAAH,", "style": "kicker", "y": 600, "in": 0.05, "out": 1.5},
  {"text": "jam dah pukul…", "style": "question", "y": 680, "in": 0.12, "out": 1.5},
  {"text": "7 PAGI!", "style": "slam", "y": 600, "in": 1.5, "out": 2.79}]}
E["edl"] = []
E["tail"] = {"src": "a9", "in": 57.6, "dur": 2.2}
json.dump(E, open(os.path.join(P, "edit.json"), "w"), ensure_ascii=False, indent=1)
subprocess.run(["python3", os.path.join(os.path.dirname(P), "toolkit/make_edl.py"), P], check=True)
E = json.load(open(os.path.join(P, "edit.json")))
# film time of a source anchor
t, segs = 0.0, []
for s in E["edl"]:
    segs.append((s["in"], s["out"], t)); t += s["out"] - s["in"]
END = t
def F(x):
    for a, b, st in segs:
        if a - 1e-6 <= x <= b + 1e-6: return st + x - a
    raise SystemExit(f"bad anchor {x}")
HOOK_END = F(3.06) - 0.0
# b-roll plan: (c1 anchor, src, in)  -- covers everything after the hook
plan = [
 (3.06, "a1", 2.0), (4.40, "a1", 6.0), (5.94, "a3", 3.0), (7.24, "a2", 0.5),
 (8.82, "a4", 0.3), (10.56, "a3", 9.0), (12.58, "a1", 10.5),
 (15.36, "a5", 1.0), (16.92, "a5", 5.0), (18.14, "a5", 9.5),
 (20.42, "a6", 0.3), (21.9, "a9", 4.5), (23.94, "a6", 4.0), (26.26, "a5", 18.0),
 (29.18, "a5", 22.0), (31.64, "a6", 13.0), (34.5, "a7", 4.0),
 (37.66, "a9", 44.0), (39.4, "a9", 50.6), (41.40, "a7", 16.0),
 (44.70, "a6", 18.0), (47.58, "a8", 3.0), (49.56, "a9", 8.0),
 (53.68, "a10", 0.0), (55.3, "a3", 0.3), (57.10, "a9", 46.0), (59.2, "a9", 62.0),
 (61.46, "a2", 2.0), (63.28, "a9", 66.0)]
ov = []
for i, (x, src, sin) in enumerate(plan):
    st = F(x) - (0.05 if x in [s["a"] for s in E["edl"]] else 0)
    nx = (F(plan[i+1][0]) - (0.05 if plan[i+1][0] in [s["a"] for s in E["edl"]] else 0)) if i + 1 < len(plan) else END
    ov.append({"mode": "full", "src": src, "in": sin, "dur": round(nx - st, 3), "at": ["c1", round(x - (0.05 if x in [s["a"] for s in E["edl"]] else 0), 2)]})
E["overlays"] = ov
def A(x): return ["c1", x]
cards = [
 {"id": "t-pagi", "kind": "title", "in": A(3.06), "out": A(5.7), "kicker": "Anak belum siap", "title": "Kelam-kabut!", "sub": "beg pun belum dikemas", "y": 420},
 {"id": "p-sarapan", "kind": "photo", "in": A(5.94), "out": A(8.3), "image": "assets/images/lari.jpg", "pos": "50% 35%", "tag": "Sarapan… entah ke mana?"},
 {"id": "p-biasa", "kind": "photo", "in": A(8.82), "out": A(10.3), "image": "assets/images/kejut.jpg", "pos": "50% 20%", "tag": "Biasa dengar?"},
 {"id": "t-mudah", "kind": "title", "in": A(12.58), "out": A(15.0), "kicker": "Bila pagi kelam-kabut", "title": "Jalan mudah?", "sub": "ramai antara kita…", "y": 420},
 {"id": "p-roti", "kind": "photo", "in": A(15.36), "out": A(16.8), "image": "assets/images/roti.jpg", "pos": "50% 60%", "tag": "Roti bersalut gula"},
 {"id": "p-manis", "kind": "photo", "in": A(16.92), "out": A(17.95), "image": "assets/images/manis.jpg", "pos": "50% 40%", "tag": "Minuman manis"},
 {"id": "p-tak", "kind": "photo", "in": A(18.14), "out": A(20.1), "image": "assets/images/tak.jpg", "pos": "50% 40%", "tag": "Tak bersarapan"},
 {"id": "t-rumit", "kind": "title", "in": A(20.42), "out": A(23.7), "kicker": "Sebenarnya", "title": "Tak perlu rumit", "sub": "pilihan yang lebih baik", "y": 420},
 {"id": "p-susu", "kind": "photo", "in": A(26.26), "out": A(29.0), "image": "assets/images/susubuah.jpg", "pos": "50% 50%", "tag": "Kurma + susu + buah"},
 {"id": "t-minit", "kind": "title", "in": A(29.18), "out": A(31.4), "kicker": "Siap dalam", "title": "Beberapa minit", "sub": "sarapan sihat, tak leceh", "y": 420},
 {"id": "f-tenaga", "kind": "feature", "in": A(31.64), "out": A(34.5), "image": "assets/images/tenaga.jpg", "pos": "50% 50%", "stat": "Gula asli", "label": "sumber tenaga semula jadi"},
 {"id": "f-serat", "kind": "feature", "in": A(34.5), "out": A(37.45), "image": "assets/images/serat.jpg", "pos": "50% 50%", "stat": "Serat", "label": "bantu penghadaman"},
 {"id": "p-meja", "kind": "photo", "in": A(37.66), "out": A(39.4), "image": "assets/images/meja.jpg", "pos": "50% 50%", "tag": "Makan di meja"},
 {"id": "t-bekal", "kind": "title", "in": A(39.4), "out": A(41.25), "kicker": "Atau bawa sebagai", "title": "Bekal sekolah", "sub": "mudah dibawa", "y": 330},
 {"id": "t-biji", "kind": "title", "in": A(41.4), "out": A(44.5), "kicker": "Untuk si kecil", "title": "Buang biji", "sub": "jangan lupa!", "y": 330},
 {"id": "t-tabiat", "kind": "title", "in": A(44.7), "out": A(49.4), "kicker": "Pemakanan sihat", "title": "Tabiat kecil", "sub": "tak perlu berubah sekali gus", "y": 420},
 {"id": "p-esok", "kind": "photo", "in": A(49.56), "out": A(53.45), "image": "assets/images/pagi.jpg", "pos": "50% 50%", "tag": "Mulakan esok pagi"},
 {"id": "t-produk", "kind": "title", "in": A(53.68), "out": A(57.0), "kicker": "Kurma Ajwa Mix · 1 kg", "title": "Uhud Food", "sub": "Asli dan Berpatutan!", "y": 330},
 {"id": "f-rumah", "kind": "feature", "in": A(57.1), "out": A(61.3), "image": "assets/images/uhud1.jpg", "pos": "50% 55%", "stat": "1 kg", "label": "stok sarapan di rumah"},
 {"id": "cta", "kind": "cta", "in": A(61.46), "buttonAt": A(63.28), "pulseAt": A(64.6), "kicker": "Untuk keluarga", "title": "Kurma Ajwa Mix", "by": "Uhud Food · 1 kg", "button": "Tekan beg kuning"}]
E["cards"] = cards
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.25},
       {"file": "impact-bass-1.mp3", "at": 1.5, "lead": 0.04, "dur": 2.1, "vol": 0.3}]
for o in ov:
    sfx.append({"file": "whoosh.mp3", "at": o["at"], "lead": 0.13, "dur": 0.57, "vol": 0.2})
for c in cards:
    if c["kind"] in ("photo", "feature"):
        sfx.append({"file": "pop.mp3", "at": c["in"], "lead": 0.1, "dur": 0.72, "vol": 0.3})
sfx += [{"file": "sparkle.mp3", "at": A(53.8), "dur": 1.8, "vol": 0.25},
        {"file": "pop.mp3", "at": A(63.28), "lead": 0.1, "dur": 0.72, "vol": 0.35},
        {"file": "impact-bass-1.mp3", "at": A(64.6), "lead": 0.04, "dur": 2.1, "vol": 0.35}]
E["sfx"] = sfx
json.dump(E, open(os.path.join(P, "edit.json"), "w"), ensure_ascii=False, indent=1)
print("film", round(END, 2), "hook end", round(HOOK_END, 2), "overlays", len(ov))
