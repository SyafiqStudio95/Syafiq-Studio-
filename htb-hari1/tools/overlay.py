#!/usr/bin/env python3
"""Write index.html + compositions/*.html for the Hari 1 recap from recap.json + timeline.json.

Look: Syafiq Studio cinematic (EB Garamond + Inter, gold on deep ink, blur-in words),
recoloured to the MUST green and gold. Layers:
  frame     brand band on top, day-progress rail ("jam program") under the picture
  hook      kinetic opening lines over the montage
  title     logo + programme title
  ch-*      chapter card per activity (time, name, tagline), then a small activity chip
  rail-*    tentative list for slots with no footage (Qailulah, solat, malam ...)
  quote     tazkirah title
  cap-*     captions for the sound bites (ustaz / fasilitator)
  close     closing card
    python3 tools/overlay.py
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(ROOT, "recap.json"), encoding="utf8"))
T = json.load(open(os.path.join(ROOT, "timeline.json")))
FPS = 30
TOTAL = T["total"]
SEC = {s["id"]: s for s in T["sections"]}
CFG = {s["id"]: s for s in E["sections"]}
os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)


def fr(t):
    return round(round(t * FPS) / FPS, 4)


def esc(s):
    return html.escape(s, quote=True)


def words(s):
    return " ".join(f'<span class="w">{esc(w)}</span>' for w in s.split())


HEAD = """
      @font-face { font-family: "EB Garamond"; src: url("assets/fonts/EBGaramond-400.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "EB Garamond"; src: url("assets/fonts/EBGaramond-700.woff2") format("woff2"); font-weight: 700; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-400.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-700.woff2") format("woff2"); font-weight: 700; }
      :root {
        --ink: #07130d;
        --green: #0f4a2c;
        --paper: #f7efdc;
        --gold: #e6bd62;
        --gold-deep: #b98a2e;
        --serif: "EB Garamond", Georgia, serif;
        --sans: "Inter", Arial, sans-serif;
      }
    #root { position: absolute; inset: 0; overflow: visible; pointer-events: none; }
    .w { display: inline-block; }
    .scrim { position: absolute; inset: 0; background: radial-gradient(110% 60% at 50% 48%, rgba(4,12,8,.25), rgba(4,12,8,.78)); }
    .kick { font: 700 34px/1.2 var(--sans); letter-spacing: .3em; text-transform: uppercase; color: var(--gold); }
    .rule { height: 3px; width: 300px; margin: 0 auto; transform-origin: 50% 50%;
            background: linear-gradient(90deg, rgba(230,189,98,0), var(--gold), rgba(230,189,98,0)); }
"""


def comp(cid, dur, css, body, js):
    open(os.path.join(ROOT, "compositions", f"{cid}.html"), "w", encoding="utf8").write(f"""<template>
  <style>{HEAD}{css}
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
""")


layers, sfx = [], []


def layer(cid, start, dur, track=10):
    layers.append(f'      <div id="L-{cid}" class="layer" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
                  f'data-start="{fr(start)}" data-duration="{fr(dur)}" data-track-index="{track}" data-track-kind="graphics" '
                  f'data-width="1080" data-height="1920"></div>')


def sound(name, at, vol, dur):
    sfx.append((name, fr(max(0, at)), vol, dur))


BLUR_IN = 'tl.fromTo("{sel}", {{opacity: 0, filter: "blur(10px)", y: {y}}}, {{opacity: 1, filter: "blur(0px)", y: 0, duration: {d}, ease: "power4.out", stagger: {st}}}, {t});'
BLUR_OUT = 'tl.to("{sel}", {{opacity: 0, filter: "blur(10px)", duration: 0.22, ease: "power2.in"}}, {t});'

# ------------------------------------------------------------------ hook
hk = CFG["hook"]
hd = SEC["hook"]["dur"]
css = """
    .hk { position: absolute; left: 100px; right: 100px; display: flex; flex-wrap: wrap; justify-content: center;
          column-gap: 22px; color: var(--paper); text-shadow: 0 6px 30px rgba(0,0,0,.6); text-align: center; }
    .kicker { font: 700 44px/1.1 var(--sans); letter-spacing: .3em; color: var(--gold); }
    .question { font: italic 400 110px/1.0 var(--serif); }
    .slam { font: 700 230px/0.95 var(--serif); color: var(--gold); letter-spacing: .02em;
            text-shadow: 0 10px 50px rgba(0,0,0,.6), 0 0 80px rgba(230,189,98,.28); }
    .sub { font: italic 400 96px/1.0 var(--serif); }
"""
body = ['    <div id="hscrim" class="scrim"></div>']
js = []
for i, l in enumerate(hk["hook"]):
    body.append(f'    <div id="h{i}" class="hk {l["style"]}" style="top:{l["y"]}px">{words(l["text"])}</div>')
    if l["style"] == "slam":
        js.append(f'    tl.fromTo("#h{i}", {{opacity: 0, scale: 1.35, filter: "blur(14px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.34, ease: "expo.out"}}, {l["in"]});')
        sound("impact-bass-1", l["in"] - 0.04, 0.4, 2.0)
    else:
        js.append("    " + BLUR_IN.format(sel=f"#h{i} .w", y=0, d=0.18, st=0.07, t=l["in"]))
    js.append("    " + BLUR_OUT.format(sel=f"#h{i}", t=round(l["out"] - 0.2, 3)))
js.append(f'    tl.to("#hscrim", {{opacity: 0, duration: 0.25}}, {hd - 0.25:.3f});')
comp("hook", hd, css, "\n".join(body), "\n".join(js))
layer("hook", 0, hd)
for s in SEC["hook"]["shots"][1:]:
    sound("whoosh", s["start"] - 0.13, 0.16, 0.57)

# ------------------------------------------------------------------ frame (brand band + jam program)
CLOCK = {"title": 9.0, "pagi": 9.0, "btb": 10.5, "tengahari": 11.67, "taaruf": 13.0, "zohor": 14.0,
         "tazkirah": 14.5, "wudhuk": 15.5, "asar": 16.5, "explorace": 17.0, "malam": 18.25, "close": 22.5}
f0 = SEC["title"]["start"]
fdur = SEC["close"]["start"] - f0
css = """
    .band { position: absolute; left: 0; right: 0; top: 0; height: 200px;
            background: linear-gradient(180deg, rgba(4,12,8,.72), rgba(4,12,8,.35)); }
    .logo { position: absolute; left: 60px; top: 40px; width: 112px; height: 120px; filter: drop-shadow(0 6px 16px rgba(0,0,0,.5)); }
    .bt1 { position: absolute; left: 196px; top: 58px; font: 700 24px/1.2 var(--sans); letter-spacing: .22em; color: var(--gold); }
    .bt2 { position: absolute; left: 194px; top: 92px; font: 700 52px/1.05 var(--serif); color: var(--paper); }
    .bt2 i { font-weight: 400; color: var(--gold); }
    .hair { position: absolute; left: 0; right: 0; height: 2px;
            background: linear-gradient(90deg, rgba(230,189,98,0), rgba(230,189,98,.85), rgba(230,189,98,0)); }
    .foot { position: absolute; left: 0; right: 0; top: 1640px; bottom: 0;
            background: linear-gradient(0deg, rgba(4,12,8,.8), rgba(4,12,8,.45)); }
    .day { position: absolute; left: 0; right: 0; top: 1672px; text-align: center; font: 700 26px/1 var(--sans);
           letter-spacing: .26em; color: var(--paper); }
    .day b { color: var(--gold); }
    .track { position: absolute; left: 140px; width: 800px; top: 1736px; height: 4px; border-radius: 2px; background: rgba(247,239,220,.22); }
    .fill { position: absolute; left: 140px; width: 800px; top: 1736px; height: 4px; border-radius: 2px; transform-origin: 0 50%;
            transform: scaleX(0); background: linear-gradient(90deg, var(--gold-deep), var(--gold)); box-shadow: 0 0 16px rgba(230,189,98,.7); }
    .dot { position: absolute; left: 128px; top: 1726px; width: 24px; height: 24px; border-radius: 50%; background: var(--gold);
           border: 5px solid var(--ink); box-shadow: 0 0 0 2px var(--gold), 0 0 20px rgba(230,189,98,.8); }
    .end { position: absolute; top: 1762px; font: 400 28px/1 var(--sans); letter-spacing: .18em; color: rgba(247,239,220,.7); }
"""
body = """    <div class="band"></div>
    <img class="logo" src="assets/logo.png" alt="">
    <div class="bt1" data-layout-ignore>MADRASAH UTHMANIYAH SMART TAHFIZ</div>
    <div class="bt2" data-layout-ignore>Hafiz <i>to be</i> 2026</div>
    <div class="hair" style="top:199px"></div>
    <div class="foot"></div>
    <div class="hair" style="top:1639px"></div>
    <div class="day" data-layout-ignore><b>HARI 1</b> · RABU, 16 DISEMBER 2026</div>
    <div class="track"></div>
    <div id="fill" class="fill"></div>
    <div id="dot" class="dot"></div>
    <div class="end" style="left:140px" data-layout-ignore>9.00 PAGI</div>
    <div class="end" style="right:140px" data-layout-ignore>10.30 MALAM</div>"""
js = ['    tl.fromTo(".band, .logo, .bt1, .bt2, .foot, .day, .track, .end, .dot, .hair", {opacity: 0}, {opacity: 1, duration: 0.5, ease: "power2.out"}, 0);']
prev = 0.0
for sid, clock in CLOCK.items():
    frac = (clock - 9.0) / 13.5
    t = round(SEC[sid]["start"] - f0, 3)
    if frac != prev:
        js.append(f'    tl.fromTo("#fill", {{scaleX: {prev:.4f}}}, {{scaleX: {frac:.4f}, duration: 0.8, ease: "power2.inOut", immediateRender: false}}, {t});')
        js.append(f'    tl.fromTo("#dot", {{x: {prev*800:.1f}}}, {{x: {frac*800:.1f}, duration: 0.8, ease: "power2.inOut", immediateRender: false}}, {t});')
        prev = frac
js.append(f'    tl.to(".band, .logo, .bt1, .bt2, .foot, .day, .track, .end, .dot, .fill, .hair", {{opacity: 0, duration: 0.4}}, {fdur - 0.4:.3f});')
comp("frame", fr(fdur), css, body, "\n".join(js))
layer("frame", f0, fdur, 9)

# ------------------------------------------------------------------ title
st, sd = SEC["title"]["start"], SEC["title"]["dur"]
css = """
    .c { position: absolute; left: 120px; right: 192px; text-align: center; color: var(--paper); text-shadow: 0 6px 30px rgba(0,0,0,.6); }
    .biglogo { position: absolute; left: 400px; top: 450px; width: 220px; height: 236px; filter: drop-shadow(0 14px 40px rgba(0,0,0,.6)); }
    .t1 { top: 760px; font: italic 400 76px/1 var(--serif); }
    .t2 { font: 700 170px/0.95 var(--serif); color: var(--gold); text-shadow: 0 10px 50px rgba(0,0,0,.6), 0 0 80px rgba(230,189,98,.25); }
    .t2 i { font-weight: 400; font-size: 84px; color: var(--paper); }
    .t3 { top: 1162px; font-size: 28px; letter-spacing: .16em; }
"""
body = """    <div id="tscrim" class="scrim"></div>
    <img id="tlogo" class="biglogo" src="assets/logo.png" alt="">
    <div id="tk" class="c kick" style="top:712px">Kem Cuti Sekolah</div>
    <div id="t1" class="c t1" style="top:760px">Temuduga</div>
    <div id="t2" class="c t2" style="top:856px">HAFIZ</div>
    <div id="t2b" class="c t1" style="top:1032px"><i>to be</i> <b style="font-style:normal;color:var(--gold)">2026</b></div>
    <div id="tr" class="rule" style="position:absolute;left:354px;top:1136px"></div>
    <div id="t3" class="c kick t3">Hari 1 · Rabu · 16.12.2026</div>"""
js = """    tl.fromTo("#tlogo", {opacity: 0, scale: 0.7, filter: "blur(10px)"}, {opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out"}, 0.05);
    tl.fromTo("#tk", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}, 0.3);
    tl.fromTo("#t1", {opacity: 0, filter: "blur(8px)"}, {opacity: 1, filter: "blur(0px)", duration: 0.35}, 0.4);
    tl.fromTo("#t2b", {opacity: 0, filter: "blur(8px)"}, {opacity: 1, filter: "blur(0px)", duration: 0.35}, 0.75);
    tl.fromTo("#t2", {opacity: 0, scale: 1.25, filter: "blur(14px)"}, {opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out"}, 0.45);
    tl.fromTo("#tr", {scaleX: 0}, {scaleX: 1, duration: 0.6, ease: "power2.out"}, 0.8);
    tl.fromTo("#t3", {opacity: 0}, {opacity: 1, duration: 0.4, ease: "power2.out"}, 0.95);
    tl.to("#tlogo, #tk, #t1, #t2, #t2b, #tr, #t3, #tscrim", {opacity: 0, filter: "blur(8px)", duration: 0.3, ease: "power2.in"}, %.3f);""" % (sd - 0.3)
comp("title", sd, css, body, js)
layer("title", st, sd)
sound("whoosh", st - 0.13, 0.3, 0.57)
sound("sparkle", st + 0.4, 0.22, 1.8)
sound("impact-bass-2", st + 0.41, 0.3, 2.0)

# ------------------------------------------------------------------ chapters, chips
CH_CSS = """
    .cc { position: absolute; left: 120px; right: 192px; text-align: center; color: var(--paper); text-shadow: 0 6px 30px rgba(0,0,0,.65); }
    .num { font: 700 30px/1 var(--sans); letter-spacing: .34em; color: var(--gold); }
    .name { font: 700 116px/0.98 var(--serif); }
    .sub { font: italic 400 46px/1.15 var(--serif); color: var(--paper); opacity: .92; }
    .chip { position: absolute; left: 120px; top: 300px; display: flex; align-items: center; gap: 18px; padding: 14px 26px 14px 18px;
            border-radius: 999px; background: rgba(4,12,8,.62); border: 1px solid rgba(230,189,98,.45);
            box-shadow: 0 10px 30px rgba(0,0,0,.3); }
    .chip .tm { font: 700 28px/1 var(--sans); letter-spacing: .16em; color: var(--ink); background: var(--gold);
                padding: 9px 14px; border-radius: 999px; text-transform: uppercase; }
    .chip .nm { font: 700 38px/1 var(--serif); color: var(--paper); }
"""
for sid, sec in CFG.items():
    card = sec.get("card")
    if not card or card["type"] != "chapter":
        continue
    s0, d0 = SEC[sid]["start"], SEC[sid]["dur"]
    hold = 2.7
    body = f"""    <div id="scr" class="scrim"></div>
    <div id="cn" class="cc num" style="top:720px">AKTIVITI {card["n"]} &nbsp;·&nbsp; {esc(card["time"].upper())}</div>
    <div id="cname" class="cc name" style="top:780px">{words(card["name"])}</div>
    <div id="crule" class="rule" style="position:absolute;left:354px;top:{940 if len(card["name"]) < 12 else 1060}px"></div>
    <div id="csub" class="cc sub" style="top:{968 if len(card["name"]) < 12 else 1088}px">{esc(card["sub"])}</div>
    <div id="chip" class="chip"><span class="tm">{esc(card["time"])}</span><span class="nm">{esc(sec["chip"][1])}</span></div>"""
    js = f"""    tl.fromTo("#scr", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 0);
    tl.fromTo("#cn", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 0.1);
    {BLUR_IN.format(sel="#cname .w", y=0, d=0.3, st=0.09, t=0.22)}
    tl.fromTo("#crule", {{scaleX: 0}}, {{scaleX: 1, duration: 0.6, ease: "power2.out"}}, 0.5);
    tl.fromTo("#csub", {{opacity: 0, filter: "blur(6px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.4}}, 0.7);
    tl.to("#scr, #cn, #cname, #crule, #csub", {{opacity: 0, filter: "blur(10px)", duration: 0.3, ease: "power2.in"}}, {hold});
    tl.set("#chip", {{opacity: 0}}, 0);
    tl.fromTo("#chip", {{opacity: 0, x: -40}}, {{opacity: 1, x: 0, duration: 0.5, ease: "expo.out"}}, {hold + 0.2});
    tl.to("#chip", {{opacity: 0, x: -30, duration: 0.3, ease: "power2.in"}}, {d0 - 0.35:.3f});"""
    comp(f"ch-{sid}", d0, CH_CSS, body, js)
    layer(f"ch-{sid}", s0, d0)
    sound("whoosh", s0 - 0.13, 0.3, 0.57)
    sound("impact-bass-1", s0 + 0.2, 0.28, 2.0)
    sound("pop", s0 + hold + 0.1, 0.22, 0.72)

# ------------------------------------------------------------------ rails (tentative slots without footage)
RAIL_CSS = """
    .panel { position: absolute; left: 90px; right: 160px; border-radius: 28px; padding: 46px 36px 40px;
             background: rgba(4,12,8,.66); border: 1px solid rgba(230,189,98,.4); box-shadow: 0 24px 70px rgba(0,0,0,.45); }
    .hd { font: 700 30px/1 var(--sans); letter-spacing: .34em; color: var(--gold); text-transform: uppercase; margin-bottom: 30px; }
    .row { position: relative; display: flex; align-items: baseline; gap: 22px; padding: 12px 0 12px 44px; height: 80px; }
    .row::before { content: ""; position: absolute; left: 6px; top: 30px; width: 16px; height: 16px; border-radius: 50%;
                   background: var(--gold); box-shadow: 0 0 14px rgba(230,189,98,.8); }
    .line { position: absolute; left: 49px; width: 4px; border-radius: 2px; background: rgba(230,189,98,.35); transform-origin: 50% 0; }
    .tm { font: 700 26px/1 var(--sans); letter-spacing: .08em; color: var(--gold); min-width: 206px; text-transform: uppercase; white-space: nowrap; }
    .nm { font: 700 40px/1.05 var(--serif); color: var(--paper); white-space: nowrap; }
"""
for sid, sec in CFG.items():
    card = sec.get("card")
    if not card or card["type"] != "rail":
        continue
    s0, d0 = SEC[sid]["start"], SEC[sid]["dur"]
    n = len(card["items"])
    rowh = 80
    ph = 46 + 60 + n * rowh + 40
    top = max(320, int(800 - ph / 2))
    rows = "\n".join(f'      <div id="r{i}" class="row"><span class="tm">{esc(a)}</span><span class="nm">{esc(b)}</span></div>'
                     for i, (a, b) in enumerate(card["items"]))
    body = f"""    <div id="panel" class="panel" style="top:{top}px">
      <div id="rh" class="hd">{esc(card["kicker"])} · Hari 1</div>
      <div id="rl" class="line" style="top:{46 + 60 + 30}px;height:{max(0, (n - 1) * rowh)}px"></div>
{rows}
    </div>"""
    step = min(0.55, (d0 - 1.6) / max(1, n))
    js = [f'    tl.fromTo("#panel", {{opacity: 0, y: 40, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out"}}, 0.05);',
          f'    tl.fromTo("#rl", {{scaleY: 0}}, {{scaleY: 1, duration: {max(0.3, step * (n - 1)):.2f}, ease: "none"}}, 0.35);']
    for i in range(n):
        at = round(0.35 + i * step, 3)
        js.append(f'    tl.fromTo("#r{i}", {{opacity: 0, x: -30, filter: "blur(6px)"}}, {{opacity: 1, x: 0, filter: "blur(0px)", duration: 0.35, ease: "power3.out"}}, {at});')
        sound("pop", s0 + at - 0.1, 0.2, 0.72)
    js.append(f'    tl.to("#panel", {{opacity: 0, y: -20, filter: "blur(10px)", duration: 0.3, ease: "power2.in"}}, {d0 - 0.32:.3f});')
    comp(f"rail-{sid}", d0, RAIL_CSS, body, "\n".join(js))
    layer(f"rail-{sid}", s0, d0)
    sound("whoosh", s0 - 0.13, 0.26, 0.57)

# ------------------------------------------------------------------ quote (tazkirah)
q = CFG["tazkirah"]["quote"]
qs = SEC["tazkirah"]["start"] + q["at"]
css = """
    .qbox { position: absolute; left: 110px; right: 180px; top: 760px; text-align: center; padding: 50px 40px;
            background: radial-gradient(90% 90% at 50% 50%, rgba(4,12,8,.72), rgba(4,12,8,0)); }
    .qt { font: italic 400 70px/1.12 var(--serif); color: var(--paper); text-shadow: 0 6px 30px rgba(0,0,0,.6); }
    .qa { margin-top: 26px; font: 700 28px/1 var(--sans); letter-spacing: .26em; color: var(--gold); }
"""
body = f"""    <div id="qb" class="qbox"><div class="kick" style="font-size:28px;margin-bottom:24px">Tajuk Tazkirah</div><div id="qt" class="qt">{words(q["text"])}</div>
      <div id="qa" class="qa">USTAZ ABDULLAH AMIN</div></div>"""
js = f"""    tl.fromTo("#qb", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 0);
    {BLUR_IN.format(sel="#qt .w", y=8, d=0.3, st=0.08, t=0.15)}
    tl.fromTo("#qa", {{opacity: 0}}, {{opacity: 1, duration: 0.4}}, 1.0);
    tl.to("#qb", {{opacity: 0, filter: "blur(10px)", duration: 0.3, ease: "power2.in"}}, {q["dur"] - 0.3:.3f});"""
comp("quote", q["dur"], css, body, js)
layer("quote", qs, q["dur"], 11)
sound("sparkle", qs, 0.16, 1.8)

# ------------------------------------------------------------------ sound-bite captions
CAP_CSS = """
    .cap { position: absolute; left: 120px; right: 192px; bottom: 740px; display: flex; flex-wrap: wrap; justify-content: center;
           column-gap: 16px; text-align: center; font: 700 58px/1.15 var(--sans); color: #fff;
           text-shadow: 0 4px 18px rgba(0,0,0,.85), 0 0 3px rgba(0,0,0,.9); }
    .who { position: absolute; left: 120px; right: 192px; bottom: 692px; text-align: center; font: 700 28px/1 var(--sans);
           letter-spacing: .24em; color: var(--gold); text-shadow: 0 2px 10px rgba(0,0,0,.8); }
"""
WHO = {"wudhuk": "FASILITATOR · TAHSIN WUDHUK", "explorace": "FASILITATOR · EXPLORACE"}
ci = 0
for sid, sec in SEC.items():
    for sh in sec["shots"]:
        for (a, b, text) in sh.get("cap", []):
            cid = f"cap-{ci}"; ci += 1
            d = round(b - a, 3)
            body = f'    <div id="cp" class="cap">{words(text)}</div>\n    <div id="cw" class="who">{WHO.get(sid, "")}</div>'
            js = (f'    {BLUR_IN.format(sel="#cp .w", y=10, d=0.22, st=0.05, t=0)}\n'
                  f'    tl.fromTo("#cw", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 0.1);\n'
                  f'    tl.to("#cp, #cw", {{opacity: 0, duration: 0.18, ease: "power2.in"}}, {d - 0.18:.3f});')
            comp(cid, d, CAP_CSS, body, js)
            layer(cid, sh["start"] + a, d, 12)

# ------------------------------------------------------------------ close
cs, cd = SEC["close"]["start"], SEC["close"]["dur"]
css = """
    .c { position: absolute; left: 80px; right: 80px; text-align: center; color: var(--paper); text-shadow: 0 6px 30px rgba(0,0,0,.65); }
    .a1 { font: 700 150px/1 var(--serif); color: var(--gold); text-shadow: 0 10px 50px rgba(0,0,0,.6), 0 0 80px rgba(230,189,98,.28); }
    .a2 { font: italic 400 66px/1.1 var(--serif); }
    .a3 { font: 700 30px/1.4 var(--sans); letter-spacing: .22em; color: var(--paper); }
    .a3 b { color: var(--gold); }
    .a4 { font: italic 400 46px/1.1 var(--serif); color: var(--gold); }
    .slogo { position: absolute; left: 434px; top: 1310px; width: 140px; height: 150px; filter: drop-shadow(0 10px 30px rgba(0,0,0,.6)); }
"""
body = """    <div id="xs" class="scrim" style="background: rgba(4,12,8,.6)"></div>
    <div id="x1" class="c a1" style="top:560px">Alhamdulillah</div>
    <div id="x2" class="c a2" style="top:740px">Hari pertama selesai.</div>
    <div id="xr" class="rule" style="position:absolute;left:354px;top:860px"></div>
    <div id="x3" class="c a3" style="top:900px">BERSAMBUNG <b>HARI 2</b><br>KHAMIS, 17 DISEMBER 2026</div>
    <div id="x4" class="c a4" style="top:1060px">Bersama Membina Generasi Qur'ani</div>
    <img id="xl" class="slogo" src="assets/logo.png" alt="">
    <div id="x5" class="c kick" style="top:1480px;font-size:28px">Madrasah Uthmaniyah Smart Tahfiz (MUST)</div>"""
js = """    tl.fromTo("#xs", {opacity: 0}, {opacity: 1, duration: 0.6}, 0);
    tl.fromTo("#x1", {opacity: 0, scale: 1.2, filter: "blur(14px)"}, {opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out"}, 0.2);
    tl.fromTo("#x2", {opacity: 0, filter: "blur(8px)"}, {opacity: 1, filter: "blur(0px)", duration: 0.4}, 0.7);
    tl.fromTo("#xr", {scaleX: 0}, {scaleX: 1, duration: 0.6, ease: "power2.out"}, 1.0);
    tl.fromTo("#x3", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.4}, 1.3);
    tl.fromTo("#x4", {opacity: 0}, {opacity: 1, duration: 0.5}, 1.8);
    tl.fromTo("#xl", {opacity: 0, scale: 0.7}, {opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)"}, 2.2);
    tl.fromTo("#x5", {opacity: 0}, {opacity: 1, duration: 0.4}, 2.4);
    tl.to("#root", {opacity: 0, duration: 0.4, ease: "power2.in"}, %.3f);""" % (cd - 0.4)
comp("close", cd, css, body, js)
layer("close", cs, cd)
sound("whoosh", cs - 0.13, 0.26, 0.57)
sound("sparkle", cs + 0.2, 0.2, 1.8)
sound("impact-bass-2", cs + 0.18, 0.3, 2.0)

# ------------------------------------------------------------------ index.html
sfx.sort(key=lambda x: x[1])
aud = "\n".join(f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{n}.mp3" data-start="{a}" '
                f'data-duration="{min(d, TOTAL - a):.3f}" data-volume="{v}" data-track-index="{2 + i % 3}"></audio>'
                for i, (n, a, v, d) in enumerate(sfx))
open(os.path.join(ROOT, "index.html"), "w", encoding="utf8").write(f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #040c08; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam {{ position: absolute; inset: 0; }}
      .cam video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .layer {{ position: absolute; inset: 0; z-index: 10; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="30" data-width="1080" data-height="1920">
      <div id="cam" class="cam"><video id="base" class="clip footage" src="assets/video/base.mp4" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-track-index="0" data-has-audio="true" playsinline></video></div>
{chr(10).join(layers)}
{aud}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
print(f"index.html: {TOTAL}s, {len(layers)} layers, {len(sfx)} sfx")
