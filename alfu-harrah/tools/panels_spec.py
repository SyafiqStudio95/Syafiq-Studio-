"""Panels for Alfu Sanatin Bab 2 · Tragedi Harrah, Madinah & Makkah (writes edit.json 'panels' and 'sfx'). Cues: (src, t) source anchors.
Sahabah / Ahlul Bait are never drawn: they are lights with a name tag (Husin, Abdullah bin Zubair).
No killing is shown: Harrah is told with black rocks, a calendar and a burning house."""
import json
def c(t, s="c1"): return [s, t]
L = lambda x, y, name, at=None, s=0.6, **k: dict(t="light", x=x, y=y, s=s, at=at, label=name, labelStyle="solid", **k)
CR = lambda x, face="angry", at=None, **k: dict(t="person", kind="munafik", x=x, face=face, at=at, **k)
PE = lambda kind, x, face, at, label=None, s=0.8, **k: dict(t="person", kind=kind, x=x, face=face, at=at, s=s, label=label, **k)
TAG = lambda text, style, x, y, at, **k: dict(t="tag", text=text, style=style, x=x, y=y, at=at, **k)
E = json.load(open("edit.json"))
TOTAL = round(sum(round(s["out"] * 30) - round(s["in"] * 30) for s in E["edl"]) / 30 + 1.0, 2)
HUSIN = "Sayidina Husin r.a."
RB = lambda x, at, arm="up", label=None, s=0.6: dict(t="person", kind="rebel", x=x, face="angry", at=at, s=s, arm=arm, label=label)
P = [
 ("soalan", c(0.84), c(4.92), [dict(t="tent", x=380, s=0.9, at=c(1.9), label="Karbala", labelStyle="solid", labelAbove=True),
     dict(t="glyph", ch="?", x=780, y=1200, s=1.3, at=c(2.2)), TAG("belum berakhir", "red", 540, 640, c(3.4), shake=c(3.6))]),
 ("kota", c(4.92), c(7.76), [dict(t="mosque", x=290, s=0.85, at=c(5.0), label="Madinah", labelStyle="solid", labelAbove=True),
     dict(t="kaabah", x=790, s=0.85, at=c(5.4), label="Makkah", labelStyle="solid", labelAbove=True),
     TAG("bergolak", "red", 540, 640, c(6.0), shake=c(6.2))]),
 ("marah", c(7.76), c(15.12), [L(270, 1060, HUSIN, c(7.9), s=0.5), TAG("kemarahan", "red", 540, 600, c(9.6), shake=c(9.8)),
     RB(620, c(10.3), label="Penduduk Madinah"), RB(780, c(10.45)), RB(930, c(10.6))]),
 ("pulau", c(15.12), c(18.68), [RB(200, c(15.15), arm="point", label="Madinah"), RB(360, c(15.3), arm="point"),
     dict(t="flag", x=820, s=0.9, at=c(16.0), label="Bani Umayyah", labelStyle="solid", labelAbove=True),
     TAG("mengancam", "solid", 540, 600, c(15.5), outAt=c(16.6)), TAG("dipulaukan", "red", 540, 600, c(16.7), shake=c(16.9))]),
 ("penulis", c(18.68), c(25.02), [PE("man", 300, "flat", c(18.75), "Yazid", arm="down"),
     TAG("menurut penulis", "line", 540, 600, c(18.8), outAt=c(19.85)),
     TAG("tidak mengarahkan", "solid", 720, 600, c(20.3)), L(780, 1060, HUSIN, c(21.4), s=0.45)]),
 ("salah", c(25.02), c(33.20), [PE("man", 280, "worry", c(25.1), "Yazid", arm="down"),
     TAG("boleh dipersalahkan", "red", 540, 600, c(26.0), shake=c(26.2), outAt=c(27.6)),
     PE("zalim", 800, "evil", c(27.7), "Ubaidillah bin Ziyad", flip=True, arm="down"),
     TAG("tidak dihukum", "red", 540, 600, c(27.8))]),
 ("tentera", c(33.20), c(36.54), [PE("man", 220, "angry", c(33.25), "Yazid", s=0.7, arm="point"),
     PE("rider", 560, "angry", c(34.4), "Muslim bin Uqbah", s=0.8),
     dict(t="horse", x=880, s=0.55, at=c(34.8))]),
 ("harrah", c(36.54), c(41.08), [dict(t="rocks", x=540, s=1.5, at=c(36.6)),
     dict(t="swords", x=540, y=900, s=0.6, at=c(37.0), outAt=c(38.4)),
     TAG("pertempuran di Harrah", "red", 540, 600, c(37.2), shake=c(37.4), outAt=c(38.4)),
     TAG("batu hitam · pinggir Madinah", "line", 540, 600, c(38.6))]),
 ("tewas", c(41.08), c(48.12), [TAG("Madinah tewas", "red", 540, 600, c(41.1), shake=c(41.3), outAt=c(42.6)),
     dict(t="calendar", x=300, s=0.9, at=c(42.9), num="3", unit="HARI"),
     dict(t="house", x=770, s=0.85, at=c(43.8)), dict(t="fire", x=770, y=1180, s=0.7, at=c(44.6)),
     TAG("pembunuhan", "red", 540, 600, c(44.7)), TAG("rampasan", "red", 540, 690, c(45.4)),
     TAG("pencabulan kehormatan", "red", 540, 780, c(46.3))]),
 ("makkah", c(48.12), c(55.82), [dict(t="horse", x=190, s=0.5, at=c(48.3)),
     dict(t="kaabah", x=820, s=0.75, at=c(49.4), label="Makkah", labelStyle="solid", labelAbove=True),
     L(460, 980, "Abdullah bin Zubair r.a.", c(50.4), s=0.5),
     TAG("sahabat Nabi · cucu Abu Bakar", "line", 540, 600, c(51.8), outAt=c(53.7)),
     TAG("enggan berbaiah", "red", 540, 600, c(53.8), shake=c(54.0))]),
 ("mati", c(55.82), c(59.88), [PE("rider", 300, "worry", c(55.9), "Muslim bin Uqbah", arm="down"), dict(t="horse", x=800, s=0.55, at=c(56.2)),
     TAG("mati dalam perjalanan", "red", 540, 600, c(56.5), shake=c(56.7))]),
 ("kepung", c(59.88), c(65.42), [dict(t="kaabah", x=540, s=0.9, at=c(59.95), label="Makkah", labelStyle="solid", labelAbove=True),
     dict(t="horse", x=170, s=0.55, at=c(60.4)), dict(t="horse", x=910, s=0.55, at=c(60.55)),
     TAG("kepungan diteruskan", "red", 540, 600, c(60.7), shake=c(60.9))]),
 ("manjaniq", c(65.42), c(75.00), [dict(t="manjaniq", x=290, s=0.8, at=c(65.5), label="Manjaniq", labelStyle="solid", labelAbove=True),
     TAG("alat pelontar batu gergasi", "line", 540, 600, c(66.6), outAt=c(68.8)),
     dict(t="boulder", x=640, y=900, s=0.8, at=c(67.5), fly=True),
     dict(t="kaabah", x=820, s=0.7, at=c(69.0)), dict(t="fire", x=820, y=1180, s=0.6, at=c(70.0)),
     TAG("Kaabah terbakar", "red", 540, 600, c(70.0), shake=c(70.2))]),
 ("damai", c(75.00), c(79.68), [PE("man", 300, "flat", c(75.05), "Yazid", arm="down", outAt=c(76.2)),
     TAG("Yazid mati", "line", 540, 600, c(75.7), outAt=c(76.4)),
     TAG("berdamai", "solid", 540, 600, c(77.0), outAt=c(78.4)), dict(t="horse", x=760, s=0.6, at=c(76.6), outAt=c(78.9)),
     TAG("berundur", "line", 540, 600, c(78.5))]),
 ("muawiyah2", c(79.68), c(84.10), [PE("man", 300, "smile", c(79.75), "Muawiyah II", arm="down", faces=[(c(82.6), "worry")]),
     dict(t="crown", x=780, y=1240, s=0.8, at=c(80.6)), TAG("wafat", "red", 540, 600, c(82.9), shake=c(83.1))]),
 ("pengajaran", c(84.10), c(91.66), [dict(t="card", head="Pengajaran", body="Apabila [kuasa] jadi rebutan, [rakyat] yang menderita", x=540, y=600, w=760, at=c(84.2)),
     dict(t="crown", x=540, y=1240, s=0.7, at=c(85.8)),
     dict(t="person", kind="crowd", x=200, face="worry", at=c(87.6), s=0.55, arm="down"),
     dict(t="person", kind="crowd", x=880, face="worry", at=c(87.75), s=0.55, arm="down")]),
 ("krisis", c(91.66), c(97.12), [dict(t="crown", x=540, y=1240, s=1.0, at=c(92.8)),
     TAG("krisis kekosongan takhta", "red", 540, 600, c(92.9), shake=c(93.1), outAt=c(94.7)),
     dict(t="glyph", ch="?", x=820, y=1200, s=1.1, at=c(94.9)), TAG("siapa pengganti?", "solid", 540, 600, c(94.9))]),
 ("penamat", c(97.12), c(99.28), [dict(t="flag", x=480, s=1.0, at=c(97.2), label="Bani Umayyah", labelStyle="solid", labelAbove=True),
     dict(t="glyph", ch="?", x=780, y=1200, s=1.1, at=c(98.0)), TAG("penamat?", "red", 540, 600, c(98.2), shake=c(98.4))]),
 ("buku", c(99.28), c(100.98), [dict(t="cover", image="assets/images/cover1.jpg", x=540, y=1300, h=700, at=c(99.35))]),
 ("cta", c(100.98), TOTAL, [dict(t="cta", y=560, name="Syafiq Studio", sub="Review buku · Alfu Sanatin", button="TEKAN BEG KUNING 🛒", at=c(101.0), pulseAt=c(101.3)),
     dict(t="icons", x=540, y=1100, at=c(102.3))]),
]
for pid, a, b, items in P:
    for it in items:
        if it.get("t") == "person" and it.get("outAt") is None and "outAt" in it: it.pop("outAt")

panels, sfx = [], []
for pid, a, b, items in P:
    for it in items:
        if it.get("at") is None: it.pop("at", None)
        if it.get("label") is None: it.pop("label", None)
    panels.append(dict(id=pid, **{"in": a, "out": b}, items=items))
    if pid not in ("soalan",):  # no whoosh over the first word, none in the solemn part
        sfx.append(dict(file="whoosh.mp3", at=a, lead=0.13, dur=0.6, vol=0.18))
    for it in items:
        if it.get("at") and it["t"] in ("tag", "bubble") :
            sfx.append(dict(file="pop.mp3", at=it["at"], lead=0.1, dur=0.4, vol=0.22))
for at in (c(6.0), c(16.7), c(37.2), c(41.1), c(70.0), c(92.9)):
    sfx.append(dict(file="impact-bass-1.mp3", at=at, lead=0.04, dur=1.2, vol=0.3))
E["bed"] = []
E["panels"], E["sfx"] = panels, sfx
E["tail"] = {"src": "c1", "in": 0.0, "dur": 1.0}
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print(len(panels), "panels", len(sfx), "sfx", "total", TOTAL)
