#!/usr/bin/env python3
"""Sumber tunggal masa: suara, sari kata, SFX, muzik dan sempadan babak -> tools/timeline.json"""
import json, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VO = [
 ("n1", "narator", 3.6, [(0.1, 2.2, "Namanya Cechwar."), (2.4, 6.3, "Dan hari itu, hatinya... sudah jatuh.")]),
 ("c2", "cechwar", 10.9, [(0.0, 3.25, "Hasinah, ambo... ambo sebenarnyo..."), (3.3, 4.7, "...suko demo."), (4.9, 6.3, "Eh, tok."), (6.6, 9.1, "Hasinah, demo nok... teh tarik?")]),
 ("c3", "cechwar", 21.4, [(0.8, 3.6, "Nok kawin, keno ado duit."), (3.8, 6.8, "Duit ambo... mari gi macam ujan.")]),
 ("n3", "narator", 28.4, [(0.1, 1.8, "Dia mahu berani."), (2.2, 5.6, "Tetapi tiada yang boleh dijadikan pegangan.")]),
 ("c4", "cechwar", 39.2, [(0.0, 2.0, "Tahniah, Hasinah."), (2.3, 4.1, "Moga demo bahagio...")]),
 ("n4", "narator", 43.6, [(0.4, 2.0, "Dia terlambat."), (2.3, 6.8, "Bukan kerana masa, tetapi kerana... diam.")]),
 ("n5", "narator", 52.0, [(0.0, 2.4, "Tuhan beri peluang kedua."), (3.5, 7.2, "Cechwar beri jawapan yang sama... diam.")]),
 ("c6", "cechwar", 62.9, [(0.1, 2.7, "Duo-duo kawin ngan orang lain."), (3.2, 6.2, "Duo-duo... sebab ambo diam.")]),
 ("h7a", "hirwan", 73.4, [(0.0, 2.95, "Cechwar, kome ni bukan malang lah."), (3.0, 4.65, "Kome belum mule je."), (4.75, 6.25, "Kome kene tambah side income."), (6.3, 7.7, "Cube affiliate tuh.")]),
 ("c7", "cechwar", 81.2, [(0.0, 1.3, "Affiliate?"), (1.9, 3.8, "Ambo mano pandai.")]),
 ("h7b", "hirwan", 85.2, [(0.0, 1.78, "Tak pandai pun takpe."), (1.84, 3.0, "Mule dulu."), (3.45, 5.7, "Pandai tuh datang kemudian.")]),
 ("c8", "cechwar", 92.2, [(0.0, 3.4, "Hai semuo... ini... produk yang ambo guno."), (3.5, 4.95, "Eh, cut. Cut."), (5.0, 6.1, "Rakam balik.")]),
 ("n9", "narator", 101.5, [(0.1, 2.0, "Satu video sehari."), (2.05, 5.2, "Kadang sunyi, kadang ada yang menonton."), (5.6, 7.5, "Dia tidak berhenti.")]),
 ("c10", "cechwar", 110.7, [(0.2, 1.75, "Assalamualaikum semuo!"), (1.8, 4.3, "Ari ni ambo nok kongsi satu produk"), (4.32, 6.7, "yang betul-betul ambo guno.")]),
 ("h10", "hirwan", 117.9, [(0.2, 0.9, "Wah!"), (0.95, 3.2, "Ni Cechwar yang aku kenal ke tuh?")]),
 ("n11", "narator", 122.0, [(0.1, 1.9, "Bukan sekadar duit."), (2.0, 4.8, "Dia ada simpanan, ada aset,"), (5.0, 8.5, "dan yang paling penting... ada keyakinan.")]),
 ("c12", "cechwar", 132.0, [(0.0, 3.2, "Kali ni, ambo tok diam doh.")]),
 ("n12a", "narator", 135.5, [(0.0, 3.2, "Affiliate bukan sekadar menambah income."), (3.5, 7.0, "Ia membina karakter dan keyakinan diri.")]),
 ("n12b", "narator", 143.4, [(0.0, 2.7, "Nak belajar buat video guna Claude AI?"), (2.8, 7.5, "Tonton video tutorial percuma di pinned profile TikTok Syafiq Studio.")]),
]
SFX = [  # fail, mula, gain, [tempoh], [ss]
 ("sparkle", 0.5, .35), ("heart", 3.4, 1.1, 5.4), ("whoosh", 8.75, .35), ("pop", 9.15, .6),
 ("pop", 11.0, .35), ("pop", 14.15, .5), ("pop", 15.9, .5), ("pop", 17.4, .35), ("pop", 19.75, .6),
 ("ding", 21.0, .3), ("whoosh", 28.3, .25),
 ("page", 34.9, .7), ("kompang", 38.2, .35, 7.0),
 ("sparkle", 51.0, .3), ("pop", 55.3, .35), ("pop", 58.7, .35), ("book", 59.75, 1.3),
 ("rain", 61.4, .9, 8.6, 2.35), ("spoon", 62.0, .5), ("spoon", 66.0, .35),
 ("knock", 70.2, .9), ("snack", 72.2, .7), ("pop", 85.2, .2), ("sparkle", 89.6, .25),
 ("ding", 91.6, .3), ("pop", 98.0, .5),
 ("page", 101.0, .8), ("page", 101.7, .8), ("page", 102.4, .8), ("whoosh", 103.5, .2), ("pop", 104.7, .25), ("ding", 105.6, .5), ("coin", 107.75, .9),
 ("whoosh", 109.9, .25), ("pop", 112.0, .15), ("pop", 113.4, .15), ("pop", 114.8, .15), ("snack", 118.0, 1.0),
 ("sparkle", 122.0, .3), ("sparkle", 126.8, .3), ("coin", 124.6, .4), ("sparkle", 135.4, .3), ("whoosh", 142.6, .3), ("pop", 143.0, .4), ("ding", 146.4, .35), ("pop", 148.6, .4),
]
MUSIC = [  # fail, mula, tamat, ss, gain
 ("musA", 0.0, 35.2, 0.0, .36), ("musB", 34.0, 59.6, 0.0, .40), ("musB", 60.6, 72.0, 27.0, .30), ("musC", 71.0, 152.6, 2.4, .36)]
tl = {"fps": 30, "duration": 152.6,
      "bounds": [0, 10.2, 20.6, 34.4, 50.6, 61.4, 70.0, 91.2, 100.8, 110.0, 121.4, 131.0, 142.8, 152.6],
      "vo": [{"id": i, "who": w, "at": a, "cues": [list(c) for c in cs]} for i, w, a, cs in VO],
      "sfx": [dict(zip(("file", "at", "gain", "dur", "ss"), s)) for s in SFX],
      "music": [dict(zip(("file", "at", "end", "ss", "gain"), m)) for m in MUSIC]}
json.dump(tl, open(os.path.join(P, "tools/timeline.json"), "w"), indent=1, ensure_ascii=False)
print("ok", len(VO), "vo", len(SFX), "sfx")
