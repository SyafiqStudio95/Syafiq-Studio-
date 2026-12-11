#!/usr/bin/env python3
"""Write film.json: kept segments, corrected caption text timed from per-segment Whisper words, cards.
    python3 tools/make_film_json.py
Caption text: '|' forces a line break, '*' marks a gold keyword. Lines over 4 words are split evenly."""
import json, os, re
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(P)
SW = json.load(open("transcript/seg_words.json", encoding="utf8"))
TEXT = [
    None,  # Assalamualaikum (under the title)
    None,  # Bismillah (under the title)
    "Saya *ibu kepada dua orang | anak saya yang akan | menyambung pelajaran | ke *Isparta.",
    "*Alhamdulillah.",
    "Pertama-tama sekali | saya ucapkan | *terima *kasih",
    "kepada pihak *MUST",
    "dengan pihak Turki, *Isparta, | Mekke Kur'an Kursu",
    "yang memberi *peluang | kepada dua orang anak saya | untuk sambung belajar.",
    "So, kat sini saya",
    "selaku *ibu | ingin memberikan *nasihat",
    "kepada kesemua anak-anak | yang bakal",
    "memulakan *perjalanan | dalam petang ni.",
    "Untuk anak-anak semua,",
    "nanti *doakan semoga",
    "perjalanan ini *dipermudahkan",
    "and then *diberkati *Allah. | Jangan lupa *tujuan, | apa tujuan?",
    "Untuk sambung belajar | kat sana.",
    "Jangan lupa *amanat | yang diberikan oleh | *ibu *bapa,",
    "oleh",
    "pihak *asatizah sekolah.",
    "Tolong jangan lupa,",
    "jaga *adab",
    "and then jangan *give *up.",
    "Kalau rasa down",
    "dan sebagainya, | ingat *Allah.",
    "Jangan *menyerahlah.",
    "Teruskan *perjuangan ini.",
    "Ada *dugaan | here and there, | itu bagi",
    "mungkin itu adalah dianggap | sebagai *asam *garam.",
    "Okey, jadikan ini | sebagai *peluang. | Tak semua orang ada | this *chance,",
    "*golden *chance | untuk sambung belajar.",
    "So take this | very *seriously",
    "and then sambung belajar | sehingga exam nanti, | buat, *do *your *best",
    "and then *cemerlang, insya-Allah. | Nanti doakan semua cemerlang | *dunia dan *akhirat.",
    "Okey, itu sahaja, | pesan daripada ibu. | Assalamualaikum | warahmatullahi wabarakatuh.",
]
assert len(TEXT) == len(SW)

def split4(ws):
    if len(ws) <= 4: return [ws]
    n = -(-len(ws) // 4); k = -(-len(ws) // n)
    return [ws[i:i + k] for i in range(0, len(ws), k)]

caps = []
for seg, txt in zip(SW, TEXT):
    if not txt: continue
    lines = []
    for part in txt.split("|"):
        lines += split4(part.split())
    flat = [w for l in lines for w in l]
    ww = seg["words"]
    if len(ww) == len(flat):
        times = [q[1] for q in ww]
    else:  # whisper heard a different word count: spread by length over its spoken span
        s0, s1 = (ww[0][1], ww[-1][2]) if ww else (seg["a"], seg["b"])
        L = [len(re.sub(r"\W", "", w)) + 2 for w in flat]; tot = sum(L); acc = 0; times = []
        for l in L:
            times.append(round(s0 + (s1 - s0) * acc / tot, 2)); acc += l
    times = [min(max(t, seg["a"]), seg["b"] - 0.1) for t in times]
    i = 0
    for li, l in enumerate(lines):
        ws = [[w.lstrip("*"), times[i + j], w.startswith("*")] for j, w in enumerate(l)]
        i += len(l)
        end = times[i] if i < len(flat) else seg["b"]
        caps.append({"w": ws, "end": end})

S = lambda a, b: [a, b]
cards = [
    {"id": "title", "kind": "title", "film": True, "t0": 0.0, "t1src": 28.06, "top": 820, "chip": "Pesanan Ibu untuk",
     "line1": "Muhammad", "line2": "Ahnaf Nufail", "line3": "Muhammad", "line4": "Atmam Najjad"},
    {"id": "ibu", "kind": "plate", "t0": 28.1, "t1": 36.92, "k": "Ibu",
     "t": "Puan Nasriah bt Ali", "s": "Ibu kepada Muhammad Ahnaf Nufail<br>&amp; Muhammad Atmam Najjad"},
    {"id": "c1", "kind": "chip", "t0": 39.8, "t1": 46.26, "text": "Terima kasih <i>MUST</i> &amp; Isparta"},
    {"id": "c2", "kind": "chip", "t0": 53.9, "t1": 59.86, "text": "Nasihat seorang <i>ibu</i>"},
    {"id": "c3", "kind": "chip", "t0": 73.4, "t1": 77.1, "text": "Dipermudahkan &amp; <i>diberkati</i>"},
    {"id": "c4", "kind": "chip", "t0": 77.3, "t1": 80.14, "text": "Jangan lupa <i>tujuan</i>"},
    {"id": "list", "kind": "list", "t0": 83.08, "t1": 98.8, "items": [
        {"t": 83.6, "text": "Ingat amanat"}, {"t": 92.6, "text": "Jaga adab"},
        {"t": 94.4, "text": "Jangan give up"}, {"t": 98.1, "text": "Ingat Allah"}]},
    {"id": "c5", "kind": "chip", "t0": 102.7, "t1": 104.04, "text": "Teruskan <i>perjuangan</i>"},
    {"id": "c6", "kind": "chip", "t0": 109.6, "t1": 111.76, "text": "Dugaan itu <i>asam garam</i>"},
    {"id": "c7", "kind": "chip", "t0": 116.66, "t1": 118.5, "text": "<i>Golden chance</i>"},
    {"id": "c8", "kind": "chip", "t0": 123.4, "t1": 124.7, "text": "<i>Do your best</i>"},
    {"id": "c9", "kind": "chip", "t0": 127.3, "t1": 130.3, "text": "Cemerlang <i>dunia &amp; akhirat</i>"},
    {"id": "end", "kind": "end", "chip": "Pesanan Ibu", "pre": "Selamat berjuang,",
     "big": "Ahnaf &amp;<br>Atmam!", "sub": "Semoga cemerlang<br>dunia dan akhirat", "from": "Puan Nasriah bt Ali", "tiny": "MUST &#183; Isparta, Turki"},
]
segs = [[s["a"], s["b"]] for s in SW]
# keep short natural pauses: merge neighbours closer than 0.45 s
merged = []
for a, b in segs:
    if merged and a - merged[-1][1] < 0.45: merged[-1][1] = b
    else: merged.append([a, b])
merged = [[round(max(0, a - 0.06), 2), round(b + 0.06, 2)] for a, b in merged]
json.dump({"segments": merged, "tail": 4.2, "captions": caps, "cards": cards}, open("film.json", "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
print(len(merged), "segments,", round(sum(b - a for a, b in merged), 2), "s voice,", len(caps), "caption lines")
