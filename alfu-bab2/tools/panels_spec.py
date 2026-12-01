"""Panels for Alfu Sanatin Bab 1 (writes edit.json 'panels' and 'sfx'). Cues: (src, t) source anchors."""
import json
def c(t, s="c1"): return [s, t]
R = lambda x, face="angry", at=None, **k: dict(t="person", kind="rebel", x=x, face=face, at=at, **k)
LIGHT = lambda x, y, at=None, label="Sayidina Uthman r.a.", s=0.7, **k: dict(t="light", x=x, y=y, s=s, at=at, label=label, labelStyle="solid", **k)
L = lambda x, y, name, at=None, s=0.6, **k: dict(t="light", x=x, y=y, s=s, at=at, label=name, labelStyle="solid", **k)
K = lambda x, face="angry", at=None, **k: dict(t="person", kind="khawarij", x=x, face=face, at=at, **k)
P = [
 ("guru", c(0.79), c(3.2), [K(330, "smile", None, label="Guru al-Quran", arm="down", s=0.8, still=True), dict(t="mushaf", x=760, s=0.8, still=True)]),
 ("subuh", c(3.2), c(9.3), [dict(t="mosque", x=680, s=1.05, at=c(3.3)), L(680, 1240, "Sayidina Ali r.a.", c(3.6), s=0.45),
     dict(t="moon", x=860, y=760, s=0.7, at=c(6.9)), dict(t="tag", text="solat subuh", style="solid", x=680, y=560, at=c(7.0)),
     K(220, "sly", c(4.2), s=0.85, arm="point"), dict(t="tag", text="menikam", style="red", x=260, y=640, at=c(5.4), shake=c(5.6))]),
 ("bertempur", c(9.3), c(15.6), [dict(t="swords", x=540, y=1000, s=1.0, at=c(9.4)),
     dict(t="person", kind="crowd", x=180, face="angry", s=0.7, at=c(9.5), arm="point"), dict(t="person", kind="crowd", x=330, face="angry", s=0.7, at=c(9.6)),
     dict(t="person", kind="man", x=750, face="angry", s=0.7, at=c(9.7), flip=True), dict(t="person", kind="man", x=900, face="angry", s=0.7, at=c(9.8), arm="point", flip=True)]),
 ("dua-sahabat", c(15.6), c(23.77), [dict(t="tag", text="ribuan terkorban", style="red", x=540, y=600, at=c(15.8), outAt=c(19.5)),
     L(270, 1060, "Sayidina Ali r.a.", c(17.3)), L(810, 1060, "Muawiyah r.a.", c(18.3)),
     dict(t="heart", x=540, y=1050, s=0.9, at=c(20.3)), dict(t="tag", text="dua sahabat Nabi", style="line", x=540, y=640, at=c(21.5))]),
 ("rom", c(23.77), c(29.11), [L(270, 1060, "Muawiyah r.a.", c(23.8)),
     dict(t="person", kind="roman", x=780, face="sly", s=0.9, at=c(25.6), label="Rom", arm="point", flip=True),
     dict(t="bubble", x=680, y=560, w=520, text="Kami hantar [tentera]!", tail="70%", at=c(26.2))]),
 ("balas", c(29.11), c(36.6), [L(270, 1060, "Muawiyah r.a.", c(29.12)),
     dict(t="person", kind="roman", x=780, face="sly", s=0.9, faces=[(c(32.4), "shock")], arm="down", flip=True),
     dict(t="bubble", x=540, y=540, w=760, text="“Dua saudara bertelingkah, [siapa kamu] untuk masuk campur?”", tail="18%", at=c(30.7))]),
 ("khawarij", c(36.6), c(46.29), [dict(t="tag", text="lebih parah", style="red", x=540, y=600, at=c(39.6), outAt=c(41.0)),
     K(220, "angry", c(41.1), s=0.8, arm="point"), K(420, "angry", c(41.25), s=0.8), K(620, "angry", c(41.4), s=0.8, arm="point"),
     dict(t="tag", text="semua orang salah", style="red", x=700, y=700, at=c(42.4)),
     dict(t="bubble", x=600, y=560, w=520, text="Hanya kami yang [benar]!", tail="20%", at=c(44.9))]),
 ("tiga", c(46.29), c(50.9), [L(220, 1000, "Sayidina Ali r.a.", c(46.5), s=0.5), L(540, 1000, "Muawiyah r.a.", c(46.8), s=0.5), L(860, 1000, "Amr bin al-As r.a.", c(47.1), s=0.5),
     dict(t="tag", text="serentak", style="red", x=540, y=620, at=c(47.8))]),
 ("sasaran", c(50.9), c(60.5), [L(220, 760, "Ali r.a.", c(50.95), s=0.45), L(540, 760, "Muawiyah r.a.", c(54.0), s=0.45), L(860, 760, "Amr r.a.", c(58.4), s=0.45),
     K(220, "sly", c(51.0), s=0.62, label="Ibnu Muljam"), K(540, "sly", c(54.0), s=0.62, label="Burak"), K(860, "sly", c(56.6), s=0.62, label="Ibnu Bakr")]),
 ("hasil", c(60.5), c(64.43), [L(220, 1000, "Sayidina Ali r.a.", c(60.5), s=0.5, outAt=c(63.4)), L(540, 1000, "Muawiyah r.a.", c(60.5), s=0.5), L(860, 1000, "Amr bin al-As r.a.", c(60.5), s=0.5),
     dict(t="tag", text="gagal", style="solid", x=540, y=640, at=c(60.6)), dict(t="tag", text="gagal", style="solid", x=860, y=640, at=c(61.0)),
     dict(t="tag", text="berjaya", style="red", x=220, y=640, at=c(62.7), shake=c(62.9))]),
 ("yakin", c(64.43), c(69.47), [K(330, "smile", c(64.5), label="Ibnu Muljam"), dict(t="tag", text="yakin perbuatannya mulia", style="line", x=640, y=760, at=c(65.5)),
     dict(t="tag", text="penyakit", style="red", x=760, y=880, at=c(68.1), shake=c(68.3))]),
 ("hari-ini", c(69.47), c(71.71), [dict(t="person", kind="man", x=320, face="shock", at=c(69.5), label="Hari ini"), dict(t="phone", x=760, y=1150, s=1.1, at=c(69.7))]),
 ("buku", c(71.71), c(79.27), [dict(t="cover", image="assets/images/cover1.jpg", x=540, y=1300, h=700, at=c(71.8)),
     dict(t="tag", text="Bab 1", style="solid", x=540, y=520, at=c(73.2))]),
 ("fahami", c(79.27), c(90.13), [dict(t="person", kind="man", x=260, face="smile", at=c(79.3), wave=True),
     dict(t="cover", image="assets/images/cover1.jpg", x=700, y=1300, h=560, at=c(79.35)), dict(t="tag", text="karya Ibnu Rijal", style="solid", x=700, y=640, at=c(79.5))]),
 ("cta", c(90.13), 79.1, [dict(t="cta", y=560, name="Syafiq Studio", sub="Review buku · Alfu Sanatin", button="TEKAN BEG KUNING 🛒", at=c(90.2), pulseAt=c(90.5)),
     dict(t="icons", x=540, y=1100, at=c(92.0))]),
]
panels, sfx = [], []
for pid, a, b, items in P:
    for it in items:
        if it.get("at") is None: it.pop("at", None)
    panels.append(dict(id=pid, **{"in": a, "out": b}, items=items))
    sfx.append(dict(file="whoosh.mp3", at=a, lead=0.13, dur=0.6, vol=0.18))
    for it in items:
        if it.get("at") and it["t"] in ("tag", "glyph", "calendar", "coins", "drop"):
            sfx.append(dict(file="pop.mp3", at=it["at"], lead=0.1, dur=0.4, vol=0.22))
for at in (c(5.4), c(62.7), c(41.1), c(68.1)):
    sfx.append(dict(file="impact-bass-1.mp3", at=at, lead=0.04, dur=1.2, vol=0.3))
E = json.load(open("edit.json"))
E["panels"], E["sfx"] = panels, sfx
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print(len(panels), "panels", len(sfx), "sfx")
