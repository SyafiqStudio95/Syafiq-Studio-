#!/usr/bin/env python3
"""Fill edit.json for the Kurma Ajwa ad: gapless b-roll list, cards, SFX, grade.
All times are voice-over (c1) source seconds.  Run: python3 tools/make_edit.py, then cut.py and build.py."""
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = os.path.join(P, "edit.json")
E = json.load(open("%s/../kipas-goojodoq/edit.json" % P, encoding="utf8"))
E["edl"] = []
E["sources"] = {k: v["file"] for k, v in json.load(open(P + "/sources.json", encoding="utf8")).items()}
json.dump(E, open(J, "w"))
subprocess.run(["python3", P + "/../toolkit/make_edl.py", P], check=True)
E = json.load(open(J, encoding="utf8"))
edl = E["edl"]
edl[1]["in"], edl[1]["out"] = 4.02, 5.10      # let "Ibu." breathe: it is the answer to the hook
fr = lambda t: round(round(t * 30) / 30, 4)
t, st = 0.0, []
for s in edl:
    st.append(t); t = fr(t + fr(fr(s["out"]) - fr(s["in"])))
END = t
def film(x):
    for s, a in zip(edl, st):
        if x < s["in"]: return a
        if x <= s["out"]: return fr(a + x - s["in"])
    return END
A = lambda x: ["c1", x]

E["theme"]["tokens"] = {
 "--ink": "#120a06", "--paper": "#ffffff", "--gold": "#ffd23f", "--gold-deep": "#ffb400", "--gold-hi": "#ffe45c",
 "--btn-ink": "#1d1400", "--ember": "#b0412a", "--serif": "\"Poppins\", Arial, sans-serif", "--sans": "\"Inter\", Arial, sans-serif",
 "--em-style": "normal", "--cap-right": "300px", "--cta-size": "112px", "--title-size": "104px", "--slam-size": "100px",
 "--hook-scrim": ".45", "--panel": "440px"}
g = E["grade"]; g["note"] = "Blue table calmed by the teal-amber LUT, dates kept warm; bag shots lifted."
g["base"]["adjust"].update(temperature=0.05, shadows=0.12)
g["exposure"] = {"c1": 0, "c2": .12, "c3": .18, "c4": .08, "c5": .05, "c6": 0, "c7": .04, "c8": .02, "c9": .1, "c10": .02, "c11": .04}

H = st[1]; q = [0, fr(H * .25), fr(H * .5), fr(H * .75), H]
E["hook"] = {"overVoice": True,
 "clips": [{"src": s, "in": a, "out": round(a + q[i + 1] - q[i], 4)} for i, (s, a) in enumerate([("c9", .3), ("c4", 14.0), ("c8", 18.6), ("c7", 12.1)])],
 "lines": [
  {"text": "SETIAP RAMADAN,", "style": "slam", "y": 350, "in": .05, "out": 1.0},
  {"text": "siapa paling", "style": "kicker", "y": 320, "in": 1.02, "out": H - .03},
  {"text": "LEWAT DUDUK", "style": "slam", "y": 390, "in": 1.85, "out": H - .03},
  {"text": "berbuka?", "style": "question", "y": 500, "in": 2.9, "out": H - .03}]}

SHOTS = [(4.02, "c7", 17.2), (5.16, "c10", 15.3), (7.02, "c6", 14.2), (8.76, "c10", 8.9), (10.36, "c7", 6.4),
 (12.04, "c5", 1.2), (13.62, "c4", 17.4), (14.88, "c10", 5.6), (17.10, "c7", 1.0), (19.00, "c7", 25.0), (21.04, "c10", 45.2),
 (22.88, "c9", 5.0), (24.64, "c7", 20.9), (26.24, "c7", 26.1), (28.06, "c8", 4.4), (29.68, "c8", 20.0), (32.02, "c4", 2.0),
 (33.66, "c3", 2.4), (35.76, "c10", 63.3), (37.30, "c11", 1.2)]
b = [film(x) for x, _, _ in SHOTS]; b[0] = H; b.append(END)
E["overlays"] = [{"mode": "full", "src": s, "in": a, "dur": round(b[i + 1] - b[i], 4), "at": b[i]} for i, (_, s, a) in enumerate(SHOTS)]
E["tail"] = {"src": "c10", "in": 68.6, "dur": 1.8}

title = lambda i, a, z, k, ti, su: {"id": i, "kind": "title", "in": A(a), "out": A(z), "kicker": k, "title": ti, "sub": su, "y": 330}
E["cards"] = [
 {"id": "ibu-muka", "kind": "face", "art": "ibu-muka", "in": 0.0, "out": film(5.16), "revealAt": H},
 title("t-ibu", 4.02, 5.08, "Jawapannya", "Ibu.", "setiap tahun"),
 {"id": "p-meja", "kind": "photo", "in": A(5.16), "out": A(6.82), "image": "assets/images/hidangan.jpg", "pos": "50% 50%", "tag": "Kita sudah menunggu"},
 title("t-dapur", 7.02, 8.64, "Ibu masih", "Di Dapur", "belum duduk"),
 title("t-senyum", 8.76, 11.78, "Berpeluh · berdiri", "Tetap Senyum", "itulah ibu"),
 title("t-ringan", 12.04, 14.66, "Ramadan ini", "Ringankan Beban Ibu", "mulakan dari meja berbuka"),
 {"id": "f-ajwa", "kind": "feature", "in": A(17.10), "out": A(19.02), "image": "assets/images/uhud2.jpg", "pos": "50% 50%", "stat": "Kurma Ajwa", "statSize": 92, "label": "beberapa biji sahaja"},
 {"id": "p-air", "kind": "photo", "in": A(19.0), "out": A(20.95), "image": "assets/images/air.jpg", "pos": "50% 60%", "tag": "Segelas air"},
 title("t-tenang", 21.74, 24.42, "Waktu berbuka", "Lebih Tenang", "tanpa kelam-kabut"),
 title("t-duduk", 25.06, 27.78, "Tarik tangan ibu", "Suruh Dia Duduk", "giliran kita pula"),
 title("t-jaga", 28.06, 31.8, "Pemakanan sihat", "Saling Menjaga", "bermula dengan keluarga"),
 title("t-produk", 32.02, 35.56, "Uhud Food", "Ajwa Mix 1 kg", "asli dan berpatutan"),
 {"id": "cta", "kind": "cta", "in": A(35.76), "buttonAt": A(35.95), "pulseAt": A(37.64), "kicker": "Kurma Ajwa Mix 1 kg", "title": "UHUD FOOD",
  "by": "Asli dan Berpatutan!", "button": "Tekan beg kuning"}]

fx = lambda f, a, v, d, l=0: {"file": f, "at": a, "dur": d, "vol": v, **({"lead": l} if l else {})}
S = [fx("whoosh.mp3", 0.0, .25, .57), fx("impact-bass-1.mp3", 1.85, .3, 2.1, .04)]
S += [fx("whoosh.mp3", x, .2, .57, .13) for x in b[:-1]]
S += [fx("pop.mp3", c["in"], .3, .72, .1) for c in E["cards"] if c["id"] not in ("cta", "t-ibu", "ibu-muka")]
S += [fx("sparkle.mp3", H, .22, 1.8), fx("impact-bass-1.mp3", H + .05, .3, 2.1, .04), fx("sparkle.mp3", A(12.2), .25, 1.8), fx("sparkle.mp3", A(32.2), .25, 1.8),
      fx("pop.mp3", A(35.95), .35, .72, .1), fx("impact-bass-1.mp3", A(37.64), .35, 2.1, .04)]
E["sfx"] = S
json.dump(E, open(J, "w"), ensure_ascii=False, indent=1)
print("hook", H, "end", END, "shots", [(s, x, o["at"], o["dur"]) for (x, s, _), o in zip(SHOTS, E["overlays"])])
