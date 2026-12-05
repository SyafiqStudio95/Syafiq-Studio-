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
HOOK = 2.85
E["hook"] = {"overVoice": True,
  "clips": [{"src": "a6", "in": 3.0, "out": 3.95}, {"src": "a4", "in": 0.3, "out": 1.25}, {"src": "a5", "in": 4.4, "out": 5.35}],
  "lines": [{"text": "CIKGU!", "style": "kicker", "y": 560, "in": 0.05, "out": 2.85},
            {"text": "STOP SCROLL!", "style": "slam", "y": 650, "in": 1.85, "out": 2.85}]}
# b-roll plan: (voice-over anchor, clip, clip in) — each runs until the next anchor
B = [("film", HOOK, "a8", 0.2),      # Nak kelas cantik … (bare door)
     (4.40, "a7", 0.3),              # … tanpa serabut kepala? (bare wall)
     (5.94, "a6", 0.0),              # Set Keceriaan Kelas 2027
     (8.74, "a4", 6.6),              # 43 design
     (10.92, "a3", 0.2),             # Siap 8 item
     (12.72, "a1", 0.6),             # Selamat Datang
     (13.70, "a2", 0.3),             # Peraturan Kelas
     (14.62, "a4", 4.3),             # Jadual Waktu
     (15.40, "a4", 0.0),             # Jadual Tugasan
     (16.58, "a3", 1.6),             # Carta Organisasi
     (17.90, "a5", 1.0),             # Carta Hari Lahir
     (18.92, "a6", 0.0),             # Parking Lot (photo card on top)
     (19.70, "a1", 4.6),             # Carta Ganjaran (photo card on top)
     (20.86, "a2", 1.6),             # Bahan tebal, tahan lasak, kalis air
     (23.64, "a3", 4.6),             # Tulis guna marker pen
     (24.95, "a4", 3.6),             # atau tampal sticker
     (26.78, "a5", 5.2),             # Beli guna duit sendiri / yuran
     (30.68, "a4", 9.0),             # Murid lebih bertanggungjawab
     (32.32, "a1", 0.0),             # Klik beg kuning
     (33.72, "a6", 1.2),             # Belum pasti? troli
     (35.74, "a5", 0.0)]             # Kelas Ceria … Cikgu Meroket
ov = []
for i, b in enumerate(B):
    st = HOOK if b[0] == "film" else F(b[0])
    en = END if i + 1 == len(B) else F(B[i + 1][0])
    src, cin = b[-2], b[-1]
    ov.append({"mode": "full", "src": src, "in": cin, "dur": round(en - st, 2), "film": round(st, 2)})
E["overlays"] = [{"mode": "full", "src": o["src"], "in": o["in"], "dur": o["dur"], "at": round(o["film"], 2)} for o in ov]
E["tail"] = {"src": "a1", "in": 2.0, "dur": 2.4}
C = lambda x: ["c1", x]
E["cards"] = [
 {"id": "t-serabut", "kind": "title", "in": C(3.40), "out": C(5.50), "kicker": "Nak kelas cantik", "title": "Tak Serabut?", "sub": "tanpa pening kepala…", "y": 420},
 {"id": "title-main", "kind": "title", "in": C(5.94), "out": C(8.45), "kicker": "Kenalkan", "title": "Set Keceriaan Kelas", "sub": "edisi 2027", "y": 330},
 {"id": "f-43", "kind": "feature", "in": C(8.74), "out": C(10.66), "image": "assets/images/p-43design.jpg", "pos": "50% 30%", "stat": "43 design", "label": "tema & warna untuk dipilih"},
 {"id": "f-8item", "kind": "feature", "in": C(10.92), "out": C(12.45), "image": "assets/images/p-set.jpg", "pos": "50% 50%", "stat": "8 item", "label": "satu set lengkap"},
 {"id": "p-parking", "kind": "photo", "in": C(18.92), "out": C(19.66), "image": "assets/images/p-space.jpg", "pos": "85% 75%", "tag": "Parking Lot"},
 {"id": "p-ganjaran", "kind": "photo", "in": C(19.70), "out": C(20.58), "image": "assets/images/p-ocean.jpg", "pos": "90% 80%", "tag": "Carta Ganjaran"},
 {"id": "t-lasak", "kind": "title", "in": C(20.86), "out": C(23.15), "kicker": "PVC tarpaulin tebal", "title": "Tahan Lasak", "sub": "kalis air · tak mudah koyak", "y": 330},
 {"id": "t-marker", "kind": "title", "in": C(23.64), "out": C(26.2), "kicker": "Isi nama murid", "title": "Marker Pen", "sub": "atau tampal sticker", "y": 330},
 {"id": "f-yuran", "kind": "feature", "in": C(26.78), "out": C(30.45), "image": "assets/images/kelas-ceria.jpg", "pos": "50% 50%", "stat": "RM2–3", "label": "kutip yuran seorang pun boleh"},
 {"id": "p-tugas", "kind": "photo", "in": C(30.68), "out": C(32.1), "image": "assets/images/murid-tugas.jpg", "pos": "50% 35%", "tag": "Lebih bertanggungjawab"},
 {"id": "t-troli", "kind": "title", "in": C(33.72), "out": C(35.42), "kicker": "Belum pasti?", "title": "Masuk Troli", "sub": "simpan dulu", "y": 330},
 {"id": "cta", "kind": "cta", "in": C(35.74), "buttonAt": C(36.6), "pulseAt": C(38.0), "kicker": "Murid teruja", "title": "Cikgu Meroket!", "by": "Set Keceriaan Kelas 2027", "button": "Tekan beg kuning"},
]
W = lambda x, **k: {"file": "whoosh.mp3", "at": x, "lead": 0.13, "dur": 0.57, "vol": 0.22, **k}
P = lambda x: {"file": "pop.mp3", "at": x, "lead": 0.1, "dur": 0.72, "vol": 0.28}
sfx = [{"file": "whoosh.mp3", "at": 0.0, "dur": 0.57, "vol": 0.22},
       {"file": "impact-bass-1.mp3", "at": 1.85, "lead": 0.04, "dur": 2.1, "vol": 0.3},
       {"file": "sparkle.mp3", "at": C(6.0), "dur": 1.8, "vol": 0.25},
       {"file": "impact-bass-1.mp3", "at": C(35.74), "lead": 0.04, "dur": 2.1, "vol": 0.28}]
cardsAt = {c["in"][1] for c in E["cards"] if c["kind"] in ("feature", "photo")} | {33.72, 36.6}
for i, b in enumerate(B[1:], 1):
    x = b[0]
    if x in cardsAt: continue
    sfx.append(W(C(x)))
for x in sorted(cardsAt): sfx.append(P(C(x)))
E["sfx"] = sfx
E["theme"]["tokens"]["--panel"] = "440px"
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
print("A-roll", round(END, 2), "film", round(END + 2.4, 2))
for o in E["overlays"]: print(o)
