#!/usr/bin/env python3
"""Write index.html + compositions/*.html for the MUST dinner montage.
Picture + room sound come baked in assets/video/film.mp4 (tools/bake.py);
this file places the voice lines, ambience, SFX, cards and captions."""
import html, json, os

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR = 90.0
FONTS = """
      @font-face { font-family: "Poppins"; src: url("assets/fonts/Poppins-600.woff2") format("woff2"); font-weight: 600; }
      @font-face { font-family: "Poppins"; src: url("assets/fonts/Poppins-800.woff2") format("woff2"); font-weight: 800; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-400.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-700.woff2") format("woff2"); font-weight: 700; }
      :root { --gold: #f4c25b; --paper: #ffffff; --ink: #07090a; }
      #root { position: absolute; inset: 0; overflow: visible; pointer-events: none; }
      .topscrim { position: absolute; left: 0; right: 0; top: 0; height: 900px;
                  background: linear-gradient(180deg, rgba(4,6,7,.70) 0%, rgba(4,6,7,.40) 45%, rgba(4,6,7,0) 100%); }
      .row { position: absolute; left: 120px; right: 190px; display: flex; justify-content: space-between; align-items: baseline; column-gap: 26px; }
      .w { font: 700 38px/1 "Inter", Arial, sans-serif; letter-spacing: .22em; color: var(--paper); text-transform: uppercase;
           text-shadow: 0 2px 18px rgba(0,0,0,.55); white-space: nowrap; }
      .num { font: 700 30px/1 "Inter", Arial, sans-serif; letter-spacing: .3em; color: var(--gold); text-shadow: 0 2px 14px rgba(0,0,0,.6); }
      .big { font: 800 150px/0.95 "Poppins", Arial, sans-serif; color: var(--paper); letter-spacing: -.01em;
             text-shadow: 0 10px 50px rgba(0,0,0,.55); }
      .rule { height: 3px; background: linear-gradient(90deg, transparent, var(--gold), transparent); }
"""


def comp(cid, dur, body, tl):
    js = "\n".join("    " + l for l in tl)
    return f"""<template>
  <style>{FONTS}
  </style>
  <div id="root" data-composition-id="{cid}" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


def words_row(cid, words, top, step=0.28, t0=0.1):
    """reference look: small spaced uppercase words, one by one, spread across the line"""
    spans = "".join(f'<span class="w {cid}-w">{html.escape(w)}</span>' for w in words)
    body = f'    <div id="{cid}-row" class="row" style="top:{top}px">{spans}</div>'
    tl = [f'tl.fromTo("#{cid}-row .{cid}-w", {{opacity: 0, y: 14, filter: "blur(8px)"}}, '
          f'{{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", stagger: {step}}}, {t0});']
    return body, tl


cards = []  # (id, start, dur, html)

# --- hook: "SATU MALAM PENUH KENANGAN"
b, t = words_row("hook", ["Satu", "malam", "penuh", "kenangan"], 330, 0.42, 0.15)
b = b.replace('class="w hook-w"', 'class="w hook-w" style="font-size:31px;letter-spacing:.12em"')
t.append('tl.to("#hook-row", {opacity: 0, filter: "blur(10px)", duration: 0.25, ease: "power2.in"}, 3.95);')
cards.append(("hook", 0.0, 4.3, comp("hook", 4.3, '    <div id="hook-scrim" class="topscrim" style="height:700px"></div>\n' + b,
                                     ['tl.fromTo("#hook-scrim", {opacity: 0}, {opacity: 1, duration: 0.4}, 0);'] + t)))

# --- title
title_body = """    <div id="title-scrim" class="topscrim" style="height:1150px"></div>
    <div id="title-wrap" style="position:absolute;left:120px;right:150px;top:320px;text-align:center">
      <div id="title-kick" class="w" style="font-size:24px;letter-spacing:.16em;color:var(--gold)">Madrasah Uthmaniyah Smart Tahfiz</div>
      <div id="title-rule" class="rule" style="width:520px;margin:30px auto 26px"></div>
      <div id="title-l1" class="big">JAMUAN</div>
      <div id="title-l2" class="big" style="font-size:92px;font-weight:600;margin-top:10px;letter-spacing:.04em">AKHIR TAHUN</div>
      <div id="title-yr" class="big" style="font-size:210px;margin-top:6px;color:transparent;-webkit-text-stroke:4px var(--gold);text-shadow:none">2026</div>
    </div>"""
title_tl = [
    'tl.fromTo("#title-scrim", {opacity: 0}, {opacity: 1, duration: 0.35}, 0);',
    'tl.fromTo("#title-kick", {opacity: 0, y: 14, filter: "blur(6px)"}, {opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out"}, 0.05);',
    'tl.fromTo("#title-rule", {scaleX: 0}, {scaleX: 1, duration: 0.6, ease: "expo.out"}, 0.1);',
    'tl.fromTo("#title-l1", {opacity: 0, scale: 1.18, filter: "blur(14px)"}, {opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "expo.out"}, 0.15);',
    'tl.fromTo("#title-l2", {opacity: 0, y: 30, filter: "blur(8px)"}, {opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out"}, 0.45);',
    'tl.fromTo("#title-yr", {opacity: 0, y: 40}, {opacity: 1, y: 0, duration: 0.6, ease: "expo.out"}, 0.75);',
    'tl.to("#title-wrap", {opacity: 0, y: -30, filter: "blur(10px)", duration: 0.3, ease: "power2.in"}, 3.85);',
    'tl.to("#title-scrim", {opacity: 0, duration: 0.3}, 3.9);',
]
cards.append(("title", 4.3, 4.2, comp("title", 4.2, title_body, title_tl)))

# --- chapter labels
CH = [("ch1", 8.5, "01", ["Berkumpul", "bersama"]),
      ("ch2", 14.5, "02", ["Nasihat", "&", "tahniah"]),
      ("ch3", 25.0, "03", ["Makan", "bersama"]),
      ("ch4", 33.5, "04", ["Anugerah", "pelajar", "cemerlang"]),
      ("ch5", 61.0, "05", ["Pesanan", "untuk", "cuti"])]
for cid, st, num, ws in CH:
    d = 2.6
    b, t = words_row(cid, ws, 372, 0.22, 0.25)
    body = (f'    <div id="{cid}-scrim" class="topscrim" style="height:620px"></div>\n'
            f'    <div id="{cid}-num" class="num" style="position:absolute;left:120px;top:318px">{num} —</div>\n' + b)
    tl = [f'tl.fromTo("#{cid}-scrim", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 0);',
          f'tl.fromTo("#{cid}-num", {{opacity: 0, x: -20}}, {{opacity: 1, x: 0, duration: 0.4, ease: "expo.out"}}, 0.1);'] + t + [
          f'tl.to(["#{cid}-row", "#{cid}-num"], {{opacity: 0, filter: "blur(10px)", duration: 0.25, ease: "power2.in"}}, {d - 0.3});',
          f'tl.to("#{cid}-scrim", {{opacity: 0, duration: 0.3}}, {d - 0.3});']
    cards.append((cid, st, d, comp(cid, d, body, tl)))

# --- finale over the group shot: "SATU KELUARGA" + big MUST (sits in the blurred band above the frame)
b, t = words_row("fin", ["Satu", "keluarga"], 330, 0.3, 0.2)
fin_body = '    <div id="fin-scrim" class="topscrim" style="height:760px;background:linear-gradient(180deg,rgba(4,6,7,.8),rgba(4,6,7,.55) 70%,rgba(4,6,7,0))"></div>\n' + b + """
    <div id="fin-big" class="big" style="position:absolute;left:0;right:0;top:395px;text-align:center;font-size:190px;letter-spacing:.06em">MUST</div>
    <div id="fin-rule" class="rule" style="position:absolute;left:300px;right:300px;top:600px"></div>"""
fin_tl = ['tl.fromTo("#fin-scrim", {opacity: 0}, {opacity: 1, duration: 0.4}, 0);'] + t + ['tl.fromTo("#fin-big", {opacity: 0, scale: 1.2, filter: "blur(16px)"}, {opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.7, ease: "expo.out"}, 0.8);',
              'tl.fromTo("#fin-rule", {scaleX: 0}, {scaleX: 1, duration: 0.7, ease: "expo.out"}, 1.1);',
              'tl.to(["#fin-row", "#fin-big", "#fin-rule"], {opacity: 0, filter: "blur(10px)", duration: 0.35, ease: "power2.in"}, 7.9);']
cards.append(("finale", 78.7, 8.3, comp("finale", 8.3, fin_body, fin_tl)))

# --- TAHNIAH card inside the awards chapter
tah_body = """    <div id="tah-scrim" class="topscrim" style="height:1000px"></div>
    <div id="tah-wrap" style="position:absolute;left:120px;right:150px;top:330px;text-align:center">
      <div id="tah-kick" class="w" style="font-size:30px;letter-spacing:.2em;color:var(--gold)">Anugerah pelajar cemerlang</div>
      <div id="tah-big" class="big" style="font-size:170px;margin-top:18px">TAHNIAH!</div>
      <div id="tah-rule" class="rule" style="width:480px;margin:26px auto 22px"></div>
      <div id="tah-sub" style="font:600 44px/1.2 'Poppins',Arial,sans-serif;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.6)">Keputusan cemerlang<br>Peperiksaan Akhir Tahun 2026</div>
    </div>"""
tah_tl = ['tl.fromTo("#tah-scrim", {opacity: 0}, {opacity: 1, duration: 0.3}, 0);',
          'tl.fromTo("#tah-kick", {opacity: 0, y: 14, filter: "blur(6px)"}, {opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}, 0.05);',
          'tl.fromTo("#tah-big", {opacity: 0, scale: 1.3, filter: "blur(16px)"}, {opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "expo.out"}, 0.12);',
          'tl.fromTo("#tah-rule", {scaleX: 0}, {scaleX: 1, duration: 0.6, ease: "expo.out"}, 0.4);',
          'tl.fromTo("#tah-sub", {opacity: 0, y: 24}, {opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}, 0.5);',
          'tl.to("#tah-wrap", {opacity: 0, filter: "blur(10px)", duration: 0.3, ease: "power2.in"}, 3.2);',
          'tl.to("#tah-scrim", {opacity: 0, duration: 0.3}, 3.25);']
cards.append(("tahniah", 42.5, 3.6, comp("tahniah", 3.6, tah_body, tah_tl)))

b, t = words_row("usaha", ["Usaha", "·", "doa", "·", "tawakal"], 360, 0.3, 0.1)
cards.append(("usaha", 55.0, 3.0, comp("usaha", 3.0, '    <div id="usaha-scrim" class="topscrim" style="height:620px"></div>\n' + b,
             ['tl.fromTo("#usaha-scrim", {opacity: 0}, {opacity: 1, duration: 0.3}, 0);'] + t +
             ['tl.to("#usaha-row", {opacity: 0, filter: "blur(10px)", duration: 0.25, ease: "power2.in"}, 2.7);',
              'tl.to("#usaha-scrim", {opacity: 0, duration: 0.3}, 2.7);'])))

# --- end card on black
end_body = """    <div id="end-wrap" style="position:absolute;left:0;right:0;top:560px;text-align:center">
      <div id="end-logo" class="big" style="font-size:200px;letter-spacing:.08em">MUST</div>
      <div id="end-name" class="w" style="font-size:26px;letter-spacing:.16em;margin-top:22px">Madrasah Uthmaniyah Smart Tahfiz</div>
      <div id="end-rule" class="rule" style="width:560px;margin:44px auto"></div>
      <div id="end-event" style="font:600 56px/1.1 'Poppins',Arial,sans-serif;color:var(--gold)">Jamuan Akhir Tahun 2026</div>
      <div id="end-credit" style="font:400 30px/1.4 'Inter',Arial,sans-serif;color:rgba(255,255,255,.78);margin-top:120px;letter-spacing:.04em">Video dihasilkan oleh<br><b style="font-weight:700;color:#fff">Panitia Media MUST 2026</b></div>
    </div>"""
end_tl = ['tl.fromTo("#end-logo", {opacity: 0, scale: 1.15, filter: "blur(14px)"}, {opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.8, ease: "expo.out"}, 0.1);',
          'tl.fromTo("#end-name", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}, 0.5);',
          'tl.fromTo("#end-rule", {scaleX: 0}, {scaleX: 1, duration: 0.7, ease: "expo.out"}, 0.7);',
          'tl.fromTo("#end-event", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}, 0.6);',
          'tl.fromTo("#end-credit", {opacity: 0}, {opacity: 1, duration: 0.6, ease: "power2.out"}, 0.9);']
cards.append(("endcard", 87.0, 3.0, comp("endcard", 3.0, end_body, end_tl)))

# --- captions for the voice lines (film time)
CAP = [(0.55, 3.0, "Jamuan akhir tahun *2026*!"),
       (14.72, 16.02, "Ustaz hanya nak ucapkan"), (16.02, 18.18, "tahniah kepada *pelajar-pelajar*"),
       (18.18, 20.7, "yang telah memperoleh"), (20.7, 21.72, "keputusan yang *cemerlang*"),
       (21.72, 23.32, "dalam peperiksaan akhir tahun"), (23.32, 24.1, "baru-baru ni."),
       (33.73, 35.77, "Jadi insyaAllah kita ada"), (35.77, 37.79, "sedikit *hadiah* kepada pelajar-pelajar"),
       (37.79, 38.75, "tersebut, sekejap lagi."),
       (61.08, 62.5, "Dan kemudian yang terakhir sekali,"), (62.5, 63.5, "masa cuti nanti,"),
       (63.5, 65.55, "sila manfaatkan cuti baik-baik."), (65.7, 67.3, "Jangan sekadar main game,"),
       (67.5, 68.7, "jangan sekadar tidur,"), (68.7, 69.75, "jangan sekadar makan."),
       (70.05, 72.85, "Tapi, banyakkan menghafal *al-Quran*,"), (72.95, 75.4, "sentiasa lazimi *masjid*,"),
       (75.4, 78.2, "dan bantu *mak ayah* di rumah,"), (78.2, 78.72, "insyaAllah."),
       (78.85, 81.65, "Jamuan akhir tahun *2026*!"), (81.85, 82.95, "Kenyang,"), (83.05, 84.4, "*alhamdulillah!*")]
cap_lines, cap_tl = [], []
for i, (a, b2, txt) in enumerate(CAP):
    out, on = [], False
    for w in txt.split():
        s = w.startswith("*"); e = "*" in w[1:]
        if s: on = True
        out.append(f'<span class="cw{" hl" if on else ""}">{html.escape(w.replace("*", ""))}</span>')
        if e: on = False
    cap_lines.append(f'    <div id="cap{i}" class="cap">{"".join(out)}</div>')
    n = len(out); st = min(0.08, (b2 - a) * 0.4 / max(1, n))
    cap_tl += [f'tl.set("#cap{i}", {{opacity: 1}}, {a:.2f});',
               f'tl.fromTo("#cap{i} .cw", {{opacity: 0, y: 18, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out", stagger: {st:.3f}}}, {a:.2f});',
               f'tl.to("#cap{i}", {{opacity: 0, duration: 0.12}}, {b2 - 0.1:.2f});']
cap_css = """
      .cap { position: absolute; left: 130px; right: 190px; bottom: 690px; display: flex; flex-wrap: wrap; justify-content: center;
             column-gap: 14px; row-gap: 6px; opacity: 0; }
      .cw { font: 700 50px/1.12 "Poppins", Arial, sans-serif; color: #fff; text-shadow: 0 3px 4px rgba(0,0,0,.55), 0 0 26px rgba(0,0,0,.6); }
      .cw.hl { color: var(--gold); }
      .capscrim { position: absolute; left: 0; right: 0; top: 1000px; height: 420px;
                  background: linear-gradient(180deg, rgba(4,6,7,0), rgba(4,6,7,.35) 50%, rgba(4,6,7,0)); }"""
cap_html = f"""<template>
  <style>{FONTS}{cap_css}
  </style>
  <div id="root" data-composition-id="captions" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{chr(10).join(cap_lines)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join('    ' + l for l in cap_tl)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""

# --- write compositions
os.makedirs(os.path.join(P, "compositions"), exist_ok=True)
for f in os.listdir(os.path.join(P, "compositions")):
    if f.endswith(".html"): os.remove(os.path.join(P, "compositions", f))
for cid, st, d, h in cards:
    open(os.path.join(P, "compositions", f"{cid}.html"), "w").write(h)
open(os.path.join(P, "compositions", "captions.html"), "w").write(cap_html)

# --- main
CHAPTERS = [4.3, 8.5, 14.5, 25.0, 33.5, 61.0, 78.7]
VO = [("vo_chant", 0.1, 2.9), ("vo_tahniah", 14.6, 9.5), ("vo_hadiah", 33.6, 5.2), ("vo_pesan", 61.05, 17.7)]
SFX = [("whoosh", t - 0.13, 0.57, 0.3) for t in CHAPTERS[1:]] + [("whoosh", 4.17, 0.57, 0.3), ("impact-bass-1", 4.26, 2.1, 0.35),
       ("whoosh", 86.87, 0.57, 0.25), ("sparkle", 87.1, 1.8, 0.3), ("impact-bass-2", 78.66, 2.1, 0.15), ("sparkle", 42.5, 1.8, 0.3), ("whoosh", 54.87, 0.57, 0.22)] + \
      [("pop", 0.15 + 0.42 * k + 0.05, 0.72, 0.18) for k in range(4)]
layers = "\n".join(
    f'      <div id="{cid}" class="layer" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st}" '
    f'data-duration="{d}" data-track-index="10" data-track-kind="graphics" data-width="1080" data-height="1920"></div>'
    for cid, st, d, _ in cards)
audio = "\n".join(
    f'      <audio id="{n}" class="clip" src="assets/audio/{n}.m4a" data-start="{st}" data-duration="{d}" data-volume="1" data-track-index="5"></audio>'
    for n, st, d in VO)
sfx = "\n".join(
    f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{n}.mp3" data-start="{max(0, st):.2f}" data-duration="{d}" data-volume="{v}" data-track-index="{6 + i % 2}"></audio>'
    for i, (n, st, d, v) in enumerate(SFX))
flashes = "\n".join(f'    tl.fromTo("#flash", {{opacity: 0.55}}, {{opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false}}, {t});' for t in CHAPTERS[1:])
punches = "\n".join(f'    tl.fromTo("#cam", {{scale: 1.07}}, {{scale: 1.0, duration: 0.6, ease: "expo.out", immediateRender: false}}, {t});' for t in CHAPTERS)
index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #07090a; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      #cam {{ position: absolute; inset: 0; transform-origin: 50% 48%; }}
      #cam video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #flash {{ position: absolute; inset: 0; background: #fff6e6; opacity: 0; z-index: 8; }}
      #grain {{ position: absolute; inset: 0; z-index: 9; background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.28) 100%); }}
      .layer {{ position: absolute; inset: 0; z-index: 10; }}
      #captions {{ z-index: 20; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="30" data-width="1080" data-height="1920">
      <div id="cam"><video id="film" class="clip footage" src="assets/video/film.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0" data-has-audio="true" playsinline></video></div>
      <div id="flash"></div>
      <div id="grain"></div>
{layers}
      <div id="captions" class="layer" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="11" data-track-kind="captions" data-width="1080" data-height="1920"></div>
      <audio id="amb" class="clip" src="assets/audio/ambience.m4a" data-start="0" data-duration="{DUR}" data-volume="0.22" data-track-index="4"></audio>
      <audio id="music" class="clip" src="assets/audio/music.mp3" data-start="0" data-duration="{DUR}" data-volume="0.45" data-track-index="3"></audio>
{audio}
{sfx}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{punches}
{flashes}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(P, "index.html"), "w").write(index)
print("wrote index.html +", len(cards) + 1, "compositions")
