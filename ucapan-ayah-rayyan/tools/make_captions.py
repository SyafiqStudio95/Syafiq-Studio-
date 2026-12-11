#!/usr/bin/env python3
"""transcript/asr.json (Whisper word times, source) -> captions.json chunks (film time, via prep.film_time), spelling fixed.
Edit captions.json by hand afterwards; build.py reads it. *word* = gold emphasis."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "tools"))
from prep import film_time
A = json.load(open(f"{R}/transcript/asr.json"))
W = []
for s in A:
    for a, b, w in s["words"]:
        w = w.strip()
        if W and (w.startswith("-") or w.startswith("'")) and film_time(a) is not None:
            W[-1][2] += w; W[-1][1] = b; continue
        fa, fb = film_time(a), film_time(b)
        if fa is None or fb is None: continue
        W.append([a, b, w])
DROP = {"Invertakoma"}
W = [w for w in W if w[2] not in DROP]
FIX = {"tidaklah": "tidak lain", "Bandarasa": "Madrasah", "Osmaniyah": "Uthmaniyah", "Sumat": "Smart", "Tafiq": "Tahfiz",
       "perpisaan": "peperiksaan", "Ta'ala": "Taala", "bapalah,": "bapa,", "utamalah.": "utama.", "Insya-Allah": "Insya-Allah",
       "Wallahualam.": "Wallahua'lam."}
EM = {"Rayyan", "Hakimi,", "20", "Turki.", "bersyukur", "peluang", "tiga", "perkara", "Pertama,", "memilih", "tanggungjawab",
      "kemuliaan", "Quran", "kedua,", "adab", "sahsiah", "Al-Quran", "akhlak", "tertinggi", "ketiga,", "duta-duta", "Madrasah",
      "Uthmaniyah", "Smart", "Tahfiz", "selamat,", "cemerlang,", "peperiksaan", "jaga", "berjaya", "kehidupan", "seharian",
      "Assalamualaikum"}
out = []; cur = []
for i, (a, b, w) in enumerate(W):
    w = FIX.get(w, w); t = film_time(a)
    if w == "Al-Quran" and i + 1 < len(W) and W[i + 1][2] == "itu" and a > 110: w = "“Al-Quran”"
    cur.append([("*" + w + "*") if w.strip("“”") in EM or w in EM else w, t])
    end = w.endswith((".", ",", "?", "!")) or len(cur) >= 4
    nxt = W[i + 1][0] if i + 1 < len(W) else None
    gap = (film_time(nxt) - film_time(b)) if nxt is not None else 9
    if end or nxt is None or gap > 0.45:
        out.append({"start": cur[0][1], "end": round(min(film_time(b), film_time(nxt) if nxt else 1e9) + 0.15, 3), "words": cur}); cur = []
# "Dan" before "yang kedua" falls just before the cut in Whisper's times: put it back
for c in out:
    if c["words"][0][0] == "yang" and len(c["words"]) > 1 and "kedua" in c["words"][1][0]:
        c["words"].insert(0, ["Dan", c["start"]]); break
# fold one-word tails ("lah.", "sana.", "mereka.") into the chunk before
m = []
for c in out:
    if m and len(c["words"]) == 1 and len(m[-1]["words"]) <= 4 and c["start"] - m[-1]["end"] < 0.3 and not c["words"][0][0].startswith(("Jadi", "*Pertama", "Wallah", "*“")):
        m[-1]["words"] += c["words"]; m[-1]["end"] = c["end"]
    else: m.append(c)
out = m
for k in range(len(out) - 1): out[k]["end"] = min(out[k]["end"], out[k + 1]["start"])
json.dump({"note": "film time (see tools/prep.py SEGS); edit words freely (keep [word, time] pairs)", "chunks": out},
          open(f"{R}/captions.json", "w"), ensure_ascii=False, indent=0)
for c in out: print(f'{c["start"]:6.2f}-{c["end"]:6.2f}', " ".join(w for w, _ in c["words"]))
