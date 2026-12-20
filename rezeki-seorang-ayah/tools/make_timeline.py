#!/usr/bin/env python3
"""Sumber tunggal masa: setiap baris suara (bila mula, sari kata), SFX dan sempadan babak -> tools/timeline.json"""
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VO = [
 ("n1", "narator", 0.8, [(0.3, 2.8, "Hafiz kehilangan isteri yang dicintai."), (3.7, 8.0, "Kini dia ayah... dan ibu kepada Adam, sekaligus.")]),
 ("h2", "hafiz", 11.0, [(0.2, 2.6, "Syyhh... ayah ada, sayang."), (3.2, 4.2, "Ayah ada.")]),
 ("b3", "bos", 17.8, [(0.2, 1.7, "Kami faham, Hafiz."), (2.3, 4.5, "Tapi kerja tak boleh tunggu.")]),
 ("n3", "narator", 22.8, [(0.1, 3.9, "Terlalu kerap lewat... dan bercuti kerana Adam."), (4.7, 7.0, "Akhirnya, kerja itu hilang.")]),
 ("n4", "narator", 31.2, [(0.1, 3.0, "Tiada pengasuh. Tiada pilihan."), (3.8, 7.9, "Dia menghantar makanan orang... sambil memikul anaknya.")]),
 ("h5", "hafiz", 42.0, [(0.1, 2.9, "Adam... badan adik panas."), (3.5, 6.3, "Sabar ya, sayang. Kita ke klinik sekarang.")]),
 ("h6", "hafiz", 50.4, [(0.1, 4.0, "Ya Allah... kenapa nasib aku macam ni?"), (4.7, 6.3, "Aku dah tak larat.")]),
 ("c7a", "cechwar", 59.2, [(0.1, 2.3, "Fiz, kau tak boleh terus macam ni."), (2.75, 5.07, "Cari kerja yang boleh kau buat sambil jaga Adam."), (5.45, 9.8, "Pasal rezeki, jangan risau. Kita usaha, Allah dah aturkan.")]),
 ("h7", "hafiz", 69.5, [(0.05, 2.45, "Kerja apa yang boleh, Cechwar?")]),
 ("c7b", "cechwar", 72.6, [(0.0, 1.0, "Cuba affiliate."), (1.4, 2.7, "Boleh buat dari rumah.")]),
 ("h8", "hafiz", 76.8, [(0.1, 2.4, "Malu? Memang malu."), (3.3, 7.5, "Tapi anak aku perlukan susu. Aku mula juga.")]),
 ("c9", "cechwar", 87.0, [(0.05, 2.4, "Kita cari rezeki untuk keluarga, Fiz."), (2.66, 4.8, "Tak payah malu. Jangan mengalah.")]),
 ("n9", "narator", 91.9, [(0.1, 2.3, "Setiap hari dia cuba lagi."), (2.9, 5.8, "Ada hari sunyi... ada hari melonjak.")]),
 ("h10", "hafiz", 99.4, [(0.1, 3.6, "Alhamdulillah... ini bukan hasil kecil."), (4.0, 6.7, "Ini bukti, Adam. Ini bukti.")]),
 ("n11", "narator", 107.0, [(0.1, 3.6, "Dari sifar follower, kini ramai yang menyokong."), (4.1, 7.9, "Bukan sekadar angka... tetapi doa dan semangat.")]),
 ("n12a", "narator", 116.0, [(0.1, 2.8, "Setiap affiliate ada kisah jatuh bangun."), (3.4, 4.3, "Jangan mengalah."), (4.8, 9.2, "Jangan malu... kerana kita mencari rezeki untuk keluarga.")]),
 ("n12b", "narator", 126.0, [(0.1, 2.3, "Nak belajar buat video guna Claude AI?"), (2.7, 6.2, "Tonton video tutorial percuma di pinned profile TikTok saya."), (6.6, 7.9, "Follow Syafiq Studio."), (8.3, 10.7, "Sebarkan manfaat pada orang ramai.")]),
]
SFX = [  # file, at, gain, [dur], [ss = mula dari saat ke-]
 ("monitor", 0.0, 0.35, 9.6), ("babycry", 0.6, 0.18, 4.0),
 ("clock", 9.5, 0.5, 7.6), ("babycry", 9.7, 0.4, 5.5),
 ("ding", 30.9, 0.5),
 ("rain", 40.0, 1.5, 9.4, 2.35), ("cough", 41.1, 0.6),
 ("clock", 49.2, 0.3, 8.4),
 ("knock", 56.6, 0.8),
 ("pop", 93.6, 0.25), ("pop", 94.6, 0.25), ("pop", 95.6, 0.25),
 ("ding", 98.2, 0.75), ("sparkle", 98.3, 0.35),
 ("babylaugh", 106.2, 0.55), ("sparkle", 107.0, 0.25),
 ("sparkle", 125.8, 0.35), ("pop", 133.0, 0.35),
]
tl = {"fps": 30, "duration": 139.0,
      "bounds": [0, 9.5, 17.0, 30.4, 40.0, 49.2, 57.6, 75.9, 85.0, 97.8, 106.6, 115.5, 125.6, 139.0],
      "vo": [{"id": i, "who": w, "at": a, "cues": [list(c) for c in cs]} for i, w, a, cs in VO],
      "sfx": [dict(zip(("file", "at", "gain", "dur", "ss"), s)) for s in SFX]}
json.dump(tl, open(os.path.join(P, "tools/timeline.json"), "w"), indent=1, ensure_ascii=False)
print("ok", len(VO), "vo", len(SFX), "sfx")
