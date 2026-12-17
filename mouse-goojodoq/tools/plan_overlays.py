#!/usr/bin/env python3
"""Cover every A-roll cut (black picture under the voice-over) with full-frame b-roll.
PLAN: edl index -> shots [(src, in), ...]; the cut's film time is split evenly between them."""
import json
E = json.load(open("edit.json", encoding="utf8"))
PLAN = {
 1: [("a10", 0.2), ("a10", 16.6)],          # cabut receiver ... terlupa letak mana
 2: [("a10", 27.0)],                         # Pernah alami?
 3: [("a4", 0.1)],                           # Receiver itu kecil
 4: [("a10", 1.8), ("a4", 13.2)],            # cabut sekejap, letak atas meja ...
 5: [("a10", 21.2), ("a14", 0.2)],           # tertinggal pada laptop ... dibawa keluar
 6: [("a9", 0.0)],                           # Mouse ini menyelesaikan masalah itu
 7: [("a4", 9.2)],                           # Receiver tersimpan di bawah mouse
 8: [("a4", 4.4)],                           # simpan semula di tempat yang sama
 9: [("a2", 23.9)],                          # senang, tak mudah hilang
 10: [("a5", 0.2)],                          # tak nak guna receiver
 11: [("a5", 7.0)],                          # mod Bluetooth
 12: [("a5", 14.0)],                         # sambung tanpa receiver
 13: [("a16", 39.4)],                        # nipis dan padat
 14: [("a9", 2.0)],                          # 92 gram
 15: [("a16", 30.8), ("a16", 4.4)],          # klik senyap, boleh dicas
 16: [("a2", 11.8)],                         # kabel dalam kotak
 17: [("a11", 4.0)],                         # tak perlu risau
 18: [("a17", 4.2)],                         # Tekan beg kuning
}
ov = []
for i, shots in PLAN.items():
    s = E["edl"][i]
    d = (s["out"] - s["in"]) / len(shots)
    for k, (src, t) in enumerate(shots):
        ov.append({"mode": "full", "src": src, "in": t, "dur": round(d, 2), "at": ["c1", round(s["in"] + k * d, 2)]})
E["overlays"] = ov
json.dump(E, open("edit.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(ov), "overlays")
