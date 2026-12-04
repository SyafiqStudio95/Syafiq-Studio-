"""Panels for Alfu Sanatin Bab 2 · Tragedi Karbala (writes edit.json 'panels' and 'sfx'). Cues: (src, t) source anchors.
Sahabah / Ahlul Bait are never drawn: they are lights with a name tag (Husin, Ali, Hasan, Muslim bin Aqil, Nu'man bin Basyir).
The killing is never shown: Husin's light dims out."""
import json
def c(t, s="c1"): return [s, t]
L = lambda x, y, name, at=None, s=0.6, **k: dict(t="light", x=x, y=y, s=s, at=at, label=name, labelStyle="solid", **k)
CR = lambda x, face="angry", at=None, **k: dict(t="person", kind="munafik", x=x, face=face, at=at, **k)
PE = lambda kind, x, face, at, label=None, s=0.8, **k: dict(t="person", kind=kind, x=x, face=face, at=at, s=s, label=label, **k)
TAG = lambda text, style, x, y, at, **k: dict(t="tag", text=text, style=style, x=x, y=y, at=at, **k)
E = json.load(open("edit.json"))
TOTAL = round(sum(round(s["out"] * 30) - round(s["in"] * 30) for s in E["edl"]) / 30 + 1.0, 2)
HUSIN = "Sayidina Husin r.a."
P = [
 ("soalan", c(0.43), c(4.20), [dict(t="glyph", ch="?", x=780, y=1200, s=1.3, at=c(1.6)),
     dict(t="tent", x=380, s=0.9, at=c(1.7), label="Karbala", labelStyle="solid", labelAbove=True)]),
 ("yazid", c(4.20), c(9.18), [PE("man", 300, "smile", c(4.25), "Yazid bin Muawiyah", arm="down"),
     dict(t="flag", x=780, s=0.9, at=c(5.6), label="Umayyah · Damsyik", labelStyle="solid", labelAbove=True, outAt=c(7.4)),
     dict(t="crown", x=760, y=1240, s=0.9, at=c(7.5)), TAG("naik takhta", "line", 760, 700, c(7.8))]),
 ("surat", c(9.18), c(18.76), [CR(220, "sly", c(9.9), s=0.7, label="Kufah", faces=[(c(16.45), "fake")]), CR(400, "sly", c(10.05), s=0.7, arm="point", faces=[(c(16.45), "fake")]),
     TAG("rampas kuasa", "red", 320, 640, c(11.4), shake=c(11.6), outAt=c(13.0)),
     dict(t="letters", x=800, s=0.7, at=c(13.3), outAt=c(15.3), label="ratusan surat", labelStyle="solid", labelAbove=True),
     L(760, 1060, HUSIN, c(15.3), s=0.5),
     dict(t="bubble", text="Datanglah! [Pimpinlah kami!]", x=330, y=560, w=420, tail="40%", at=c(16.5))]),
 ("ragu", c(18.76), c(26.52), [L(540, 1060, HUSIN, c(18.8), outAt=c(20.9)), TAG("masih ragu", "line", 540, 640, c(19.6), outAt=c(20.9)),
     L(320, 1060, "Sayidina Ali r.a.", c(21.0), s=0.5), TAG("dibunuh di Kufah", "red", 340, 640, c(23.3), shake=c(23.5)),
     L(760, 1060, "Sayidina Hasan r.a.", c(24.4), s=0.5), dict(t="cup", x=760, s=0.6, at=c(25.4)),
     TAG("diracun", "red", 760, 700, c(25.6))]),
 ("muslim", c(26.52), c(31.44), [L(320, 1060, HUSIN, c(26.6), s=0.5), L(760, 1060, "Muslim bin Aqil", c(28.7), s=0.5),
     dict(t="eye", x=540, y=1300, s=0.7, at=c(30.1)), TAG("menyiasat", "solid", 540, 640, c(30.2))]),
 ("numan", c(31.44), c(41.26), [L(320, 1060, "Nu'man bin Basyir r.a.", c(31.5), s=0.5), TAG("tidak tegas", "line", 320, 560, c(34.8)),
     PE("rider", 760, "angry", c(36.5), "Pembesar Umayyah", arm="point", flip=True),
     TAG("mengadu", "solid", 800, 600, c(37.4), outAt=c(39.2)), TAG("berani angkat kepala!", "red", 600, 600, c(39.3), shake=c(39.5))]),
 ("ubaidillah", c(41.26), c(48.18), [PE("man", 280, "angry", c(41.3), "Yazid", arm="point"),
     TAG("dipecat", "red", 540, 600, c(42.4), outAt=c(43.5)),
     PE("zalim", 800, "evil", c(43.6), "Ubaidillah bin Ziyad", flip=True, arm="down"),
     TAG("gabenor Basrah", "solid", 540, 600, c(45.1))]),
 ("tangkap", c(48.18), c(51.40), [PE("zalim", 300, "evil", c(48.2), "Ubaidillah", arm="point"),
     dict(t="eye", x=780, y=1000, s=0.9, at=c(48.5), outAt=c(49.6)), dict(t="chains", x=780, s=0.9, at=c(49.6)),
     TAG("penyokong Husin ditangkap", "red", 540, 600, c(49.8))]),
 ("janji", c(51.40), c(55.12), [CR(200, "fake", c(51.45), s=0.65, label="Kufah", faces=[(c(54.0), "evil")]), CR(360, "fake", c(51.6), s=0.65, arm="up", faces=[(c(54.0), "evil")]), CR(520, "fake", c(51.75), s=0.65, arm="up", faces=[(c(54.0), "evil")]),
     L(760, 1060, "Muslim bin Aqil", c(53.4), s=0.5), TAG("berjanji setia", "solid", 400, 600, c(52.3)), TAG("janji palsu", "red", 400, 690, c(54.1), shake=c(54.3))]),
 ("seorang", c(55.12), c(59.36), [dict(t="dim", x=540, y=1060, s=0.6, at=c(55.2), fadeAt=c(56.0), label="Muslim bin Aqil", labelStyle="solid"),
     CR(200, "evil", c(57.2), s=0.65, flip=True, arm="down"), CR(880, "evil", c(57.35), s=0.65, arm="down"),
     TAG("tiada seorang pun", "red", 540, 620, c(57.3), shake=c(57.5))]),
 ("nasihat", c(59.36), c(67.38), [L(260, 1000, "Sahabat Nabi", c(59.5), s=0.45, outAt=c(62.95)), L(820, 1000, "Sahabat Nabi", c(59.7), s=0.45, outAt=c(62.95)),
     dict(t="bubble", text="[Jangan pergi!]", x=540, y=600, w=360, tail="50%", at=c(61.2), outAt=c(62.9)),
     dict(t="camel", x=360, s=0.7, at=c(63.1)), L(760, 1060, HUSIN, c(63.6), s=0.5), TAG("sudah bertolak", "line", 540, 640, c(65.0))]),
 ("kepung", c(67.38), c(72.26), [dict(t="tent", x=540, s=1.0, at=c(67.45), label="Karbala", labelStyle="solid", labelAbove=True),
     dict(t="horse", x=170, s=0.55, at=c(67.9)), dict(t="horse", x=910, s=0.55, at=c(68.1)),
     TAG("dikepung", "red", 540, 620, c(67.6), shake=c(67.8), outAt=c(69.2)),
     TAG("Hurru bin Yazid menghalang", "solid", 540, 620, c(69.4))]),
 ("umar", c(72.26), c(79.90), [PE("rider", 280, "smile", c(72.3), "Umar bin Saad"),
     TAG("ketua polis Kufah", "solid", 540, 600, c(74.0), outAt=c(75.9)),
     L(760, 1060, HUSIN, c(75.3), s=0.5), TAG("boleh bertemu Yazid", "line", 540, 600, c(76.0), outAt=c(78.2)),
     TAG("Ubaidillah setuju", "solid", 540, 600, c(78.3)), PE("zalim", 540, "evil", c(78.4), s=0.55, arm="down")]),
 ("syamr", c(79.90), c(87.02), [PE("khawarij", 300, "sly", c(80.0), "Syamr bin Zihaushan", arm="point"),
     TAG("pegawai khas gabenor", "line", 540, 600, c(80.6), outAt=c(84.1)),
     TAG("menghasut", "red", 640, 600, c(84.2), shake=c(84.4)), dict(t="chains", x=800, s=0.8, at=c(85.1))]),
 ("tukar", c(87.02), c(92.76), [PE("khawarij", 260, "sly", c(87.1), "Syamr", s=0.75),
     TAG("tugas diserahkan", "solid", 260, 600, c(88.0)),
     PE("rider", 820, "worry", c(89.2), "Umar bin Saad", s=0.75, flip=True, arm="down"), TAG("ditukar", "red", 820, 660, c(91.0), shake=c(91.2))]),
 ("pedang", c(92.76), c(102.50), [PE("rider", 280, "worry", c(92.8), "anak Saad bin Abi Waqqas", arm="down"),
     TAG("tak akan berani", "red", 540, 600, c(95.4)),
     dict(t="swords", x=780, y=1250, s=0.7, at=c(96.5), outAt=c(97.7)), L(760, 1060, "cucu Nabi", c(97.6), s=0.5)]),
 ("seru", c(102.50), c(113.70), [L(540, 1060, HUSIN, c(102.6)), dict(t="letters", x=540, s=0.45, at=c(104.8), outAt=c(107.8)),
     dict(t="bubble", text="Mana [kamu semua?]", x=540, y=580, w=440, tail="50%", at=c(106.0), outAt=c(107.8)),
     CR(200, "sly", c(107.95), s=0.6, arm="down"), TAG("bersembunyi", "line", 220, 640, c(108.1)),
     CR(880, "evil", c(109.4), s=0.6, flip=True, arm="point"), TAG("pihak musuh", "red", 840, 640, c(110.3), shake=c(110.5))]),
 ("tentera", c(113.70), c(119.26), [dict(t="person", kind="rebel", x=200, face="worry", at=c(113.8), s=0.6, arm="down"),
     dict(t="person", kind="rebel", x=370, face="worry", at=c(113.95), s=0.6, arm="down"),
     TAG("tiada yang berani", "line", 290, 640, c(114.8), outAt=c(116.5)),
     PE("khawarij", 800, "angry", c(116.6), "Syamr", arm="up"), TAG("marah!", "red", 540, 600, c(118.2), shake=c(118.4))]),
 ("serbu", c(119.26), c(124.64), [PE("khawarij", 250, "angry", c(119.3), "Syamr", s=0.7),
     PE("khawarij", 520, "angry", c(119.6), "Sinnan bin Anas", s=0.7),
     dict(t="spear", x=760, s=0.9, at=c(121.0)), dict(t="spear", x=880, s=0.8, at=c(121.2)),
     TAG("menyerbu serentak", "red", 540, 600, c(122.9), shake=c(123.1))]),
 ("syahid", c(124.64), c(128.20), [dict(t="dim", x=540, y=1100, s=0.9, at=c(124.7), fadeAt=c(126.0), label=HUSIN, labelStyle="solid")]),
 ("usap", c(128.20), c(139.44), [dict(t="moon", x=800, y=780, s=0.8, at=c(128.3)),
     dict(t="light", x=540, y=1100, s=0.4, at=c(128.5)), dict(t="heart", x=540, y=1320, s=0.5, at=c(131.8)),
     dict(t="palm", x=200, s=0.6, at=c(134.9)), dict(t="palm", x=880, s=0.5, at=c(135.1)),
     dict(t="tent", x=540, s=0.6, at=c(137.2), label="Karbala · 10 Muharram 61H", labelStyle="line", labelAbove=True)]),
 ("buku", c(139.44), c(143.30), [dict(t="cover", image="assets/images/cover1.jpg", x=540, y=1300, h=700, at=c(139.5))]),
 ("rijal", c(143.30), c(144.66), [dict(t="person", kind="man", x=260, face="smile", at=c(143.31), wave=True),
     dict(t="cover", image="assets/images/cover1.jpg", x=700, y=1300, h=560, at=c(143.33)), TAG("karya Ibnu Rijal", "solid", 700, 640, c(143.31))]),
 ("cta", c(144.66), TOTAL, [dict(t="cta", y=560, name="Syafiq Studio", sub="Review buku · Alfu Sanatin", button="TEKAN BEG KUNING 🛒", at=c(144.7), pulseAt=c(145.6)),
     dict(t="icons", x=540, y=1100, at=c(145.1))]),
]
panels, sfx = [], []
for pid, a, b, items in P:
    for it in items:
        if it.get("at") is None: it.pop("at", None)
        if it.get("label") is None: it.pop("label", None)
    panels.append(dict(id=pid, **{"in": a, "out": b}, items=items))
    if pid not in ("soalan", "syahid", "usap"):  # no whoosh over the first word, none in the solemn part
        sfx.append(dict(file="whoosh.mp3", at=a, lead=0.13, dur=0.6, vol=0.18))
    for it in items:
        if it.get("at") and it["t"] in ("tag", "bubble") and pid not in ("syahid", "usap"):
            sfx.append(dict(file="pop.mp3", at=it["at"], lead=0.1, dur=0.4, vol=0.22))
for at in (c(23.3), c(57.3), c(67.6), c(84.2), c(122.9)):
    sfx.append(dict(file="impact-bass-1.mp3", at=at, lead=0.04, dur=1.2, vol=0.3))
# sad part (synthesised in-house, no licence issue): a slow D-minor string pad from "Sinnan bin Anas memancung..."
# through "...gugur syahid di tanah Karbala", and one low bell toll in the pause after "...kepala Sayidina Husin".
# (tools/make_sad_sfx.py) A heartbeat that slows from "bersama Sinnan" and stops on "memancung" comes first.
# Baked into the A-roll audio by tools/mix_bed.py (not <audio> clips), so the preview always plays them.
E["bed"] = [dict(file="heartbeat.mp3", at=c(119.73), dur=6.0, vol=0.6),
            dict(file="sad-pad.mp3", at=c(124.59), dur=13.7, vol=0.7),
            dict(file="bell-toll.mp3", at=c(127.32), dur=6.0, vol=0.5)]
E["panels"], E["sfx"] = panels, sfx
E["tail"] = {"src": "c1", "in": 0.0, "dur": 1.0}
json.dump(E, open("edit.json", "w"), ensure_ascii=False, indent=1)
print(len(panels), "panels", len(sfx), "sfx", "total", TOTAL)
