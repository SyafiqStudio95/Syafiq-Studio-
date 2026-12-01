"""Panels for Alfu Sanatin Bab 2 · Jalan ke Karbala (writes edit.json 'panels' and 'sfx'). Cues: (src, t) source anchors.
Sahabah / Ahlul Bait are never drawn: they are lights with a name tag."""
import json
def c(t, s="c1"): return [s, t]
L = lambda x, y, name, at=None, s=0.6, **k: dict(t="light", x=x, y=y, s=s, at=at, label=name, labelStyle="solid", **k)
CR = lambda x, face="angry", at=None, **k: dict(t="person", kind="crowd", x=x, face=face, at=at, **k)
TAG = lambda text, style, x, y, at, **k: dict(t="tag", text=text, style=style, x=x, y=y, at=at, **k)
TOTAL = 103.3
P = [
 ("hasan", c(1.41), c(8.31), [L(540, 1060, "Sayidina Ali r.a.", c(1.45), outAt=c(2.9)),
     L(300, 1060, "Sayidina Hasan r.a.", c(3.3)),
     dict(t="calendar", num="6", unit="BULAN", x=740, s=0.85, at=c(5.9))]),
 ("serah", c(8.31), c(17.47), [L(230, 1060, "Hasan r.a.", c(8.32), s=0.5), L(850, 1060, "Muawiyah r.a.", c(9.3), s=0.5),
     dict(t="crown", x=540, y=1000, s=0.9, at=c(8.5), outAt=c(13.6)),
     TAG("mengapa?", "solid", 540, 620, c(10.2), outAt=c(13.6)),
     dict(t="swords", x=540, y=1180, s=0.75, at=c(13.7)), TAG("tamatkan persengketaan", "line", 540, 640, c(14.4))]),
 ("kufah", c(17.47), c(24.69), [CR(230, "angry", c(17.5), s=0.75, label="Kufah", faces=[(c(21.9), "sly")]), CR(420, "angry", c(17.65), s=0.75, faces=[(c(21.9), "sly")]),
     CR(610, "angry", c(17.8), s=0.75, arm="point", faces=[(c(21.9), "sly")]),
     TAG("dikhianati", "red", 660, 640, c(18.7), shake=c(18.9), outAt=c(21.8)),
     TAG("menunggu masa", "line", 790, 700, c(21.9))]),
 ("muawiyah", c(24.69), c(29.85), [L(300, 1060, "Muawiyah r.a.", c(24.7)), TAG("ahli politik bijak", "solid", 300, 640, c(25.6)),
     dict(t="flag", x=780, s=1.0, at=c(28.2))]),
 ("kota", c(29.85), c(50.17), [dict(t="walls", x=540, s=1.15, at=c(30.8), label="Konstantinopel", labelStyle="solid", labelAbove=True),
     TAG("3 lapis", "solid", 540, 600, c(34.4)), TAG("tak pernah tewas", "red", 540, 690, c(35.5), shake=c(35.7))]),
 ("kapal", c(50.17), c(54.47), [dict(t="ship", x=380, s=1.05, at=c(50.6)),
     dict(t="island", x=820, s=0.75, at=c(52.5), label="Kepulauan Raudhah", labelStyle="solid", labelAbove=True)]),
 ("bekal", c(54.47), c(62.33), [dict(t="logs", x=230, s=0.9, at=c(55.3), label="kayu Mesir", labelStyle="solid", labelAbove=True),
     dict(t="nail", x=470, s=0.8, at=c(56.6), label="paku", labelStyle="solid", labelAbove=True),
     dict(t="person", kind="man", x=800, face="smile", s=0.8, at=c(57.9), label="Syam", arm="point", flip=True),
     TAG("arkitek kapal", "line", 540, 640, c(60.3))]),
 ("intip", c(64.40), c(75.31), [dict(t="eye", x=540, y=820, s=1.0, at=c(64.5), outAt=c(66.0)),
     dict(t="island", x=290, s=0.75, at=c(66.0), label="Cyprus", labelStyle="solid", labelAbove=True),
     dict(t="island", x=790, s=0.75, at=c(66.8), label="Rhodes", labelStyle="solid", labelAbove=True),
     TAG("maklumat", "solid", 290, 640, c(67.6)), TAG("bina kubu", "solid", 790, 640, c(68.9))]),
 ("mujahid", c(75.31), c(83.21), [L(300, 1060, "Mujahid bin Jabr", c(75.4)), dict(t="mushaf", x=780, s=0.9, at=c(76.8)),
     TAG("pelan sandaran", "red", 600, 640, c(73.35))]),
 ("sahabat", c(83.21), c(88.51), [L(200, 1000, "Sahabat Nabi", c(83.6), s=0.45), L(880, 1000, "Sahabat Nabi", c(83.9), s=0.45),
     L(540, 1060, "Abu Ayyub al-Ansari r.a.", c(85.3), s=0.6), TAG("gugur syahid", "line", 540, 640, c(87.3))]),
 ("kepung", c(88.51), c(105.61), [dict(t="walls", x=540, s=0.9, at=c(88.6)),
     dict(t="ship", x=170, s=0.5, at=c(88.9)), dict(t="ship", x=910, s=0.5, at=c(89.1)),
     TAG("dikepung 6 bulan", "red", 540, 620, c(89.5), outAt=c(97.0)),
     TAG("belum berjaya", "solid", 540, 600, c(97.1), outAt=c(99.3)), TAG("bukan mustahil!", "line", 540, 660, c(99.5))]),
 ("yazid", c(105.61), c(112.81), [L(250, 1060, "Muawiyah r.a.", c(105.7), s=0.5),
     dict(t="crown", x=540, y=1010, s=0.8, at=c(107.4)),
     dict(t="person", kind="man", x=830, face="smile", s=0.8, at=c(108.3), label="Yazid", flip=True, arm="down"),
     TAG("Kufah bergelora", "red", 540, 640, c(110.6), shake=c(110.8))]),
 ("takhta", c(112.81), c(117.19), [dict(t="crown", x=540, y=1100, s=1.2, at=c(112.9)), TAG("belum pernah!", "red", 540, 620, c(113.1), shake=c(113.3)),
     TAG("ayah → anak", "solid", 540, 720, c(115.4))]),
 ("husin", c(117.19), c(128.51), [L(540, 1060, "Sayidina Husin r.a.", c(117.3)), TAG("tak selembut abangnya", "line", 540, 640, c(118.5))]),
 ("peluang", c(128.51), c(136.57), [CR(220, "sly", c(128.6), s=0.75, label="Kufah"), CR(400, "sly", c(128.75), s=0.75),
     TAG("peluang", "solid", 320, 660, c(129.6), outAt=c(132.2)),
     L(760, 1040, "Muawiyah r.a.", c(132.3), s=0.45, outAt=c(133.85)),
     dict(t="flag", x=800, s=0.95, at=c(133.9)), TAG("revolusi syiah", "red", 640, 640, c(134.8), shake=c(135.0))]),
 ("karbala", c(136.57), c(141.19), [dict(t="sun", x=800, y=820, s=0.9, at=c(136.7)), TAG("bagaimana berakhir?", "solid", 400, 620, c(136.8), outAt=c(138.3)),
     dict(t="tent", x=400, s=1.0, at=c(138.4), label="Karbala", labelStyle="solid", labelAbove=True)]),
 ("buku", c(141.19), c(145.41), [dict(t="cover", image="assets/images/cover1.jpg", x=540, y=1300, h=700, at=c(141.3))]),
 ("rijal", c(145.41), c(150.42), [dict(t="person", kind="man", x=260, face="smile", at=c(145.42), wave=True),
     dict(t="cover", image="assets/images/cover1.jpg", x=700, y=1300, h=560, at=c(145.45)), TAG("karya Ibnu Rijal", "solid", 700, 640, c(145.5), outAt=c(146.8)),
     TAG("1000 tahun sejarah", "line", 700, 640, c(146.9))]),
 ("cta", c(150.42), TOTAL, [dict(t="cta", y=560, name="Syafiq Studio", sub="Review buku · Alfu Sanatin", button="TEKAN BEG KUNING 🛒", at=c(150.5), pulseAt=c(151.2)),
     dict(t="icons", x=540, y=1100, at=c(151.9))]),
]
panels, sfx = [], []
for pid, a, b, items in P:
    for it in items:
        if it.get("at") is None: it.pop("at", None)
    panels.append(dict(id=pid, **{"in": a, "out": b}, items=items))
    if pid != "hasan":  # no whoosh over the first spoken word
        sfx.append(dict(file="whoosh.mp3", at=a, lead=0.13, dur=0.6, vol=0.18))
    for it in items:
        if it.get("at") and it["t"] in ("tag", "calendar"):
            sfx.append(dict(file="pop.mp3", at=it["at"], lead=0.1, dur=0.4, vol=0.22))
for at in (c(18.7), c(35.5), c(113.1), c(134.8), c(139.18)):
    sfx.append(dict(file="impact-bass-1.mp3", at=at, lead=0.04, dur=1.2, vol=0.3))
E = json.load(open("edit.json"))
E["panels"], E["sfx"] = panels, sfx
E["tail"] = {"src": "c1", "in": 0.0, "dur": 2.0}
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print(len(panels), "panels", len(sfx), "sfx")
