"""Fill edit.json hook / overlays / cards / sfx / tail from one plan (anchors in voice-over time)."""
import json
E = json.load(open("edit.json"))
segs, t = [], 0.0
for s in E["edl"]:
    d = round(s["out"] - s["in"], 3); segs.append((s["in"], s["out"], t)); t += d
END = t
def F(x):
    for a, b, st in segs:
        if a - 1e-6 <= x <= b + 1e-6: return st + x - a
    for a, b, st in segs:
        if x < a: return st
    return END
HOOK = round(F(3.96), 2)   # hook ends where the second phrase starts
E["hook"] = {"overVoice": True,
  "clips": [{"src": "a8", "in": 0.3, "out": 1.25}, {"src": "a7", "in": 0.5, "out": 1.45}, {"src": "a2", "in": 0.4, "out": 1.35}],
  "lines": [{"text": "CIKGU-CIKGU,", "style": "kicker", "y": 560, "in": 0.05, "out": HOOK},
            {"text": "MURID PEMALU?", "style": "slam", "y": 650, "in": 1.0, "out": HOOK}]}
# b-roll plan: (voice-over anchor, clip, clip in) — each runs until the next anchor
B = [("film", HOOK, "a7", 0.3),      # Ada soalan tapi tak sempat nak tanya (bare wall)
     (6.08, "a8", 0.2),              # Ada idea tapi malu nak cakap (bare door)
     (8.82, "a6", 0.0),              # Jadi?
     (9.88, "a7", 3.0),              # Parking Lot di dinding (photo card on top)
     (13.10, "a3", 0.2),             # Murid tampal soalan & idea (sticky names)
     (20.48, "a6", 0.0),             # Set Keceriaan Kelas 2027
     (24.18, "a1", 0.6),             # Bersama Selamat Datang
     (26.20, "a2", 0.3),             # Peraturan Kelas
     (27.30, "a4", 4.3),             # Jadual Waktu
     (28.30, "a4", 0.0),             # Jadual Tugasan
     (29.60, "a3", 1.6),             # Carta Organisasi
     (31.10, "a5", 1.0),             # Carta Hari Lahir
     (32.20, "a1", 4.6),             # Carta Ganjaran (photo card on top)
     (33.78, "a4", 6.6),             # 43 design
     (35.60, "a2", 1.6),             # Bahan tebal, tahan lasak, kalis air
     (38.42, "a5", 5.2),             # Yuran 2-3 ringgit / duit sendiri
     (43.90, "a4", 9.0),             # Murid lebih bertanggungjawab
     (46.86, "a1", 0.0),             # Klik beg kuning
     (47.90, "a6", 1.2),             # atau troli dulu
     (50.28, "a5", 0.0)]             # Kelas Ceria … Cikgu Meroket
ov = []
for i, b in enumerate(B):
    st = HOOK if b[0] == "film" else F(b[0])
    en = END if i + 1 == len(B) else F(B[i + 1][0])
    src, cin = b[-2], b[-1]
    ov.append({"mode": "full", "src": src, "in": cin, "dur": round(en - st, 2), "at": round(st, 2)})
E["overlays"] = ov
E["tail"] = {"src": "a1", "in": 2.0, "dur": 2.4}
C = lambda x: ["c1", x]
E["cards"] = [
 {"id": "t-pemalu", "kind": "title", "in": C(3.96), "out": C(8.30), "kicker": "Ada soalan, ada idea…", "title": "Tapi Malu?", "sub": "tak sempat nak tanya", "y": 420},
 {"id": "p-parking", "kind": "photo", "in": C(9.88), "out": C(12.66), "image": "assets/images/c-parking.jpg", "pos": "50% 50%", "tag": "Parking Lot"},
 {"id": "t-tampal", "kind": "title", "in": C(13.10), "out": C(15.86), "kicker": "Murid tampal sendiri", "title": "Soalan & Idea", "sub": "di Parking Lot", "y": 330},
 {"id": "title-main", "kind": "title", "in": C(20.48), "out": C(23.88), "kicker": "Ada dalam", "title": "Set Keceriaan Kelas", "sub": "edisi 2027", "y": 330},
 {"id": "p-ganjaran", "kind": "photo", "in": C(32.20), "out": C(33.16), "image": "assets/images/c-ganjaran.jpg", "pos": "50% 50%", "tag": "Carta Ganjaran"},
 {"id": "f-43", "kind": "feature", "in": C(33.78), "out": C(35.55), "image": "assets/images/p-43design.jpg", "pos": "50% 30%", "stat": "43 design", "label": "tema & warna untuk dipilih"},
 {"id": "t-lasak", "kind": "title", "in": C(35.60), "out": C(38.14), "kicker": "Bahan tebal", "title": "Tahan Lasak", "sub": "kalis air · tak mudah koyak", "y": 330},
 {"id": "f-yuran", "kind": "feature", "in": C(38.42), "out": C(43.46), "image": "assets/images/kelas-ceria.jpg", "pos": "50% 50%", "stat": "RM2–3", "label": "seorang pun dah cukup"},
 {"id": "p-tugas", "kind": "photo", "in": C(43.90), "out": C(45.98), "image": "assets/images/murid-tugas.jpg", "pos": "50% 35%", "tag": "Lebih bertanggungjawab"},
 {"id": "t-troli", "kind": "title", "in": C(47.90), "out": C(49.60), "kicker": "Belum pasti?", "title": "Masuk Troli", "sub": "simpan dulu", "y": 330},
 {"id": "cta", "kind": "cta", "in": C(50.28), "buttonAt": C(51.0), "pulseAt": C(52.4), "kicker": "Murid teruja", "title": "Cikgu Meroket!", "by": "Set Keceriaan Kelas 2027", "button": "Tekan beg kuning"},
]
W = lambda x, **k: {"file": "whoosh.mp3", "at": x, "lead": 0.13, "dur": 0.57, "vol": 0.22, **k}
P = lambda x: {"file": "pop.mp3", "at": x, "lead": 0.1, "dur": 0.72, "vol": 0.28}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.22},
       {"file": "impact-bass-1.mp3", "at": 1.0, "lead": 0.04, "dur": 2.1, "vol": 0.3},
       {"file": "sparkle.mp3", "at": C(20.6), "dur": 1.8, "vol": 0.25},
       {"file": "impact-bass-1.mp3", "at": C(50.28), "lead": 0.04, "dur": 2.1, "vol": 0.28}]
cardsAt = {c["in"][1] for c in E["cards"] if c["kind"] in ("feature", "photo")} | {47.90, 51.0}
for b in B[1:]:
    if b[0] in cardsAt or b[0] in (20.48, 50.28): continue
    sfx.append(W(C(b[0])))
for x in sorted(cardsAt): sfx.append(P(C(x)))
E["sfx"] = sfx
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
print("A-roll", round(END, 2), "hook", HOOK, "film", round(END + 2.4, 2))
