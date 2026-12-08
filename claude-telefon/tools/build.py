#!/usr/bin/env python3
"""Build the Alfu Sanatin HyperFrames project from edit.json.

edit.json holds the edit decision list (source in/out points), captions,
motion-graphic cues and sound effects, all anchored to SOURCE time.
This script maps source time -> film time and writes index.html plus
the scene files in compositions/.

Run:  python3 tools/build.py   (from the project root)
"""
import json, html, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(ROOT, "edit.json"), encoding="utf8"))
FPS = 30
W, H = 1080, 1920


def fr(t):  # snap to frame grid
    return round(round(t * FPS) / FPS, 4)


# ---------------------------------------------------------------- timeline
# hook clips (muted b-roll), then the A-roll cuts, then a muted tail shot
hook_clips, t = [], 0.0
for i, s in enumerate(E["hook"]["clips"]):
    d = fr(fr(s["out"]) - fr(s["in"]))
    hook_clips.append({**s, "i": i, "start": fr(t), "dur": d})
    t = fr(t + d)
HOOK_DUR = t
OVER_VOICE = bool(E["hook"].get("overVoice", True))  # house style: voice from frame 0, hook visuals over it
if OVER_VOICE:
    t = 0.0
segs, runs = [], []
for i, s in enumerate(E["edl"]):
    d = fr(fr(s["out"]) - fr(s["in"]))
    seg = {**s, "i": i, "start": fr(t), "dur": d}
    segs.append(seg)
    if runs and runs[-1]["src"] == s["src"]:
        runs[-1]["segs"].append(seg)
        runs[-1]["dur"] = fr(runs[-1]["dur"] + d)
    else:
        runs.append({"src": s["src"], "start": fr(t), "dur": d, "segs": [seg]})
    t = fr(t + d)
AROLL_END = t
tail = E["tail"]
TAIL = {**tail, "start": t, "dur": fr(tail["dur"])}
TOTAL = fr(t + tail["dur"])


def at(src, st):
    """Film time for source time `st` in clip `src` (first kept segment that holds it)."""
    best = None
    for s in segs:
        if s["src"] != src:
            continue
        if s["in"] - 1e-6 <= st <= s["out"] + 1e-6:
            return fr(s["start"] + st - s["in"])
        if st < s["in"] and (best is None or s["in"] < best["in"]):
            best = s
    if best is None:
        raise SystemExit(f"source time {src}@{st} is not in the edit")
    return best["start"]


def T(x):
    """A cue time: number = film time, [src, t] = source anchor."""
    if isinstance(x, (int, float)):
        return fr(x)
    return at(x[0], x[1])


def esc(s):
    return html.escape(s, quote=True)


FONT_FACE = """
      @font-face { font-family: "EB Garamond"; src: url("assets/fonts/EBGaramond-400.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "EB Garamond"; src: url("assets/fonts/EBGaramond-700.woff2") format("woff2"); font-weight: 700; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-400.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-700.woff2") format("woff2"); font-weight: 700; }"""

TOKENS = """
      :root {
        --ink: #0b1418;
        --paper: #f6ecd6;
        --gold: #e8b85c;
        --gold-deep: #b9832f;
        --ember: #c4512f;
        --serif: "EB Garamond", Georgia, serif;
        --sans: "Inter", Arial, sans-serif;
      }"""


TH = E.get("theme")
if TH:  # per-project fonts and colours: {"fonts": [[family, file, weight], ...], "tokens": {"--x": value}}
    FONT_FACE = "".join(f'\n      @font-face {{ font-family: "{f}"; src: url("{u}") format("woff2"); font-weight: {w}; }}' for f, u, w in TH["fonts"])
    TOKENS = "\n      :root {\n" + "".join(f"        {k}: {v};\n" for k, v in TH["tokens"].items()) + "      }"


def scene(cid, css, body, js, dur):
    return f"""<template>
  <style>{FONT_FACE}{TOKENS}
    #root {{ position: absolute; inset: 0; overflow: visible; pointer-events: none; }}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-start="0" data-duration="{dur}" data-width="{W}" data-height="{H}">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


scenes = {}  # cid -> (start, dur, html)

# ---------------------------------------------------------------- hook
hk = E["hook"]
hook_dur = HOOK_DUR
lines = hk["lines"]
body = []
js = []
for n, L in enumerate(lines):
    lid = f"hook-l{n}"
    cls = L.get("style", "kicker")
    words = L["text"].split(" ")
    spans = "".join(f'<span class="w">{esc(w)}</span> ' for w in words)
    body.append(f'    <div id="{lid}" class="hk {cls}" style="top:{L["y"]}px">{spans.strip()}</div>')
    a, b = fr(L["in"]), fr(L["out"])
    if cls == "slam":
        js.append(f'    tl.fromTo("#{lid}", {{opacity: 0, scale: 1.35, filter: "blur(14px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.32, ease: "expo.out"}}, {a});')
    else:
        js.append(f'    tl.fromTo("#{lid} .w", {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power4.out", stagger: 0.07}}, {a});')
    js.append(f'    tl.to("#{lid}", {{opacity: 0, filter: "blur(10px)", duration: 0.16, ease: "power2.in"}}, {fr(b - 0.16)});')
    js.append(f'    tl.set("#{lid}", {{opacity: 0}}, {b});')
css = """
    .hk { position: absolute; left: 120px; right: 120px; display: flex; flex-wrap: wrap; justify-content: center;
          column-gap: .26em; color: var(--paper); text-shadow: 0 6px 30px rgba(0,0,0,.55); }
    .hk .w { display: inline-block; }
    .kicker { font: 700 46px/1.1 var(--sans); letter-spacing: .32em; text-transform: uppercase; }
    .question { font: var(--em-style, italic) 700 112px/1.0 var(--serif); }
    .slam { font: 700 var(--slam-size, 210px)/0.95 var(--serif); color: var(--gold); letter-spacing: -.01em;
            text-shadow: 0 10px 50px rgba(0,0,0,.6), 0 0 80px rgba(232,184,92,.25); }
    .sub { font: var(--em-style, italic) 400 84px/1.05 var(--serif); }
    #hook-scrim { position: absolute; inset: 0;
      background: radial-gradient(120% 70% at 50% 40%, rgba(5,10,12,var(--hook-scrim, .15)), rgba(5,10,12,.78)); }
"""
body.insert(0, '    <div id="hook-scrim"></div>')
js.append(f'    tl.to("#hook-scrim", {{opacity: 0, duration: 0.25, ease: "power2.in"}}, {fr(hook_dur - 0.25)});')
scenes["hook"] = (0, hook_dur, scene("hook", css, "\n".join(body), "\n".join(js), hook_dur))

# ---------------------------------------------------------------- generic cards
def title_scene(cid, c):
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    body = f"""    <div id="{cid}-scrim" class="topscrim"></div>
    <div id="{cid}-wrap" class="lock">
      <div id="{cid}-rule-l" class="rule"></div>
      <div id="{cid}-kick" class="kick">{esc(c["kicker"])}</div>
      <div id="{cid}-title" class="ttl">{" ".join('<span class="wd">' + "".join(f'<span class="ch">{esc(ch)}</span>' for ch in w) + '</span>' for w in c["title"].split())}</div>
      <div id="{cid}-sub" class="sub">{esc(c["sub"])}</div>
      <div id="{cid}-rule-r" class="rule"></div>
    </div>"""
    css = f"""
    .topscrim {{ position: absolute; left: 0; right: 0; top: 0; height: 1000px;
                 background: linear-gradient(180deg, rgba(5,10,12,.82) 0%, rgba(5,10,12,.62) 45%, rgba(5,10,12,0) 100%); }}
    .lock {{ position: absolute; left: 0; right: 0; top: {c.get("y", 330)}px; text-align: center; }}
    .kick {{ font: 700 34px/1 var(--sans); letter-spacing: .42em; color: var(--gold); text-transform: uppercase;
             text-shadow: 0 2px 16px rgba(0,0,0,.6); }}
    .ttl {{ font: 700 var(--title-size, 150px)/1.02 var(--serif); color: var(--paper); margin: 18px 120px 0; letter-spacing: .01em; text-wrap: balance;
            text-shadow: 0 8px 40px rgba(0,0,0,.65); }}
    .ttl .wd {{ display: inline-block; white-space: nowrap; }}
    .ttl .ch {{ display: inline-block; }}
    .sub {{ font: var(--em-style, italic) 400 54px/1.1 var(--serif); color: var(--paper); opacity: .92; margin-top: 14px;
            text-shadow: 0 4px 24px rgba(0,0,0,.7); }}
    .rule {{ width: 420px; height: 3px; margin: 22px auto; background: linear-gradient(90deg, transparent, var(--gold), transparent);
             transform-origin: 50% 50%; }}
"""
    js = f"""    tl.fromTo("#{cid}-scrim", {{opacity: 0}}, {{opacity: 1, duration: 0.35, ease: "power2.out"}}, 0.0);
    tl.to("#{cid}-scrim", {{opacity: 0, duration: 0.3, ease: "power2.in"}}, {fr(d - 0.3)});
    tl.fromTo("#{cid}-rule-l", {{scaleX: 0}}, {{scaleX: 1, duration: 0.5, ease: "expo.out"}}, 0.0);
    tl.fromTo("#{cid}-kick", {{opacity: 0, y: 16, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, 0.05);
    tl.fromTo("#{cid}-title .ch", {{opacity: 0.0, y: 26, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out", stagger: 0.035}}, 0.12);
    tl.fromTo("#{cid}-sub", {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 0.92, filter: "blur(0px)", duration: 0.25, ease: "power4.out"}}, 0.55);
    tl.fromTo("#{cid}-rule-r", {{scaleX: 0}}, {{scaleX: 1, duration: 0.5, ease: "expo.out"}}, 0.5);
    tl.to("#{cid}-wrap", {{opacity: 0, filter: "blur(10px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.24)});"""
    scenes[cid] = (a, d, scene(cid, css, body, js, d))


def chapter_scene(cid, c):
    """Volume card (top) + an animated era line with two or three nodes."""
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    nodes = c["nodes"]
    n = len(nodes)
    X0, XW = 260, 510
    xs = [X0 + i * (XW / (n - 1)) for i in range(n)]
    node_html = []
    js = [
        f'    tl.fromTo("#{cid}-card", {{opacity: 0, y: -40}}, {{opacity: 1, y: 0, duration: 0.55, ease: "expo.out"}}, 0);',
        f'    tl.fromTo("#{cid}-num", {{opacity: 0, scale: 1.6, filter: "blur(10px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, 0.08);',
        f'    tl.fromTo("#{cid}-name", {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.25, ease: "power4.out"}}, 0.25);',
        f'    tl.fromTo("#{cid}-tag", {{opacity: 0}}, {{opacity: 0.9, duration: 0.3, ease: "power2.out"}}, 0.4);',
        f'    tl.fromTo("#{cid}-rail", {{opacity: 0}}, {{opacity: 1, duration: 0.3, ease: "power2.out"}}, 0.35);',
    ]
    for i, nd in enumerate(nodes):
        nt = fr(max(0.45, T(nd["at"]) - a))
        node_html.append(
            f'      <div id="{cid}-n{i}" class="node" style="left:{xs[i]:.0f}px"><div class="dot"></div>'
            f'<div class="lbl"><b>{esc(nd["label"])}</b>{"<br>" + esc(nd["sub"]) if nd.get("sub") else ""}</div></div>')
        js.append(f'    tl.fromTo("#{cid}-n{i} .dot", {{scale: 0}}, {{scale: 1, duration: 0.45, ease: "back.out(2)"}}, {nt});')
        js.append(f'    tl.fromTo("#{cid}-n{i} .lbl", {{opacity: 0, y: 14, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.35, ease: "expo.out"}}, {fr(nt + 0.08)});')
        if i > 0:
            pt = fr(max(0.45, T(nodes[i - 1]["at"]) - a))
            frac0 = (xs[i - 1] - X0) / XW
            frac1 = (xs[i] - X0) / XW
            js.append(f'    tl.fromTo("#{cid}-fill", {{scaleX: {frac0:.3f}}}, {{scaleX: {frac1:.3f}, duration: {max(0.15, min(0.6, nt - pt - 0.02)):.2f}, ease: "power2.inOut", immediateRender: false}}, {fr(max(pt, nt - 0.6))});')
    js.append(f'    tl.to(["#{cid}-card", "#{cid}-rail"], {{opacity: 0, filter: "blur(10px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.24)});')
    body = f"""    <div id="{cid}-card" class="card">
      {f'<div id="{cid}-num" class="num">{esc(c["num"])}</div>' if c.get("num") else f'<div id="{cid}-num"></div>'}
      <div class="meta">
        <div id="{cid}-name" class="name">{esc(c["name"])}</div>
        <div id="{cid}-tag" class="tag">{esc(c["tag"])}</div>
      </div>
    </div>
    <div id="{cid}-rail" class="rail">
      <div class="track"></div>
      <div id="{cid}-fill" class="fill"></div>
{chr(10).join(node_html)}
    </div>"""
    css = f"""
    .card {{ position: absolute; left: 110px; right: 190px; top: 300px; display: flex; align-items: center; gap: 34px;
             padding: 30px 40px; border-radius: 26px; background: rgba(9,16,19,.72); backdrop-filter: blur(22px);
             border: 1px solid rgba(232,184,92,.35); box-shadow: 0 20px 60px rgba(0,0,0,.35); }}
    .num {{ font: 700 112px/0.9 var(--serif); color: var(--gold); min-width: 120px; text-align: center; }}
    .name {{ font: 700 54px/1.05 var(--serif); color: var(--paper); }}
    .tag {{ font: 700 28px/1.3 var(--sans); letter-spacing: .16em; text-transform: uppercase; color: var(--gold); margin-top: 10px; opacity: .9; }}
    .rail {{ position: absolute; left: 0; right: 0; top: {c.get("railY", 560)}px; height: 220px; }}
    .track {{ position: absolute; left: 260px; width: 510px; top: 30px; height: 4px; background: rgba(246,236,214,.28); border-radius: 2px; }}
    .fill {{ position: absolute; left: 260px; width: 510px; top: 30px; height: 4px; border-radius: 2px; transform-origin: 0 50%;
             transform: scaleX(0); background: linear-gradient(90deg, var(--gold-deep), var(--gold)); box-shadow: 0 0 18px rgba(232,184,92,.6); }}
    .node {{ position: absolute; top: 14px; width: 0; }}
    .dot {{ position: absolute; left: -18px; top: 0; width: 36px; height: 36px; border-radius: 50%; background: var(--gold);
            border: 6px solid var(--ink); box-shadow: 0 0 0 3px var(--gold), 0 0 26px rgba(232,184,92,.7); transform: scale(0); }}
    .lbl {{ position: absolute; left: -112px; width: 224px; top: 54px; text-align: center; color: var(--paper);
            font: 400 28px/1.2 var(--sans); padding: 10px 8px 12px; border-radius: 14px; background: rgba(6,12,14,.62);
            backdrop-filter: blur(12px); }}
    .lbl b {{ font: 700 34px/1.1 var(--serif); color: var(--paper); }}
"""
    scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))


def trilogy_scene(cid, c):
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    items, js = [], []
    for i, it in enumerate(c["items"]):
        it_t = fr(max(0, T(it["at"]) - a))
        items.append(f'      <div id="{cid}-i{i}" class="vol"><div class="r">{esc(it["num"])}</div><div class="l">{esc(it["label"])}</div></div>')
        js.append(f'    tl.fromTo("#{cid}-i{i}", {{opacity: 0, y: 60, scale: 0.7}}, {{opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.7)"}}, {it_t});')
    js.insert(0, f'    tl.fromTo("#{cid}-head", {{opacity: 0, y: 16, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, 0);')
    js.append(f'    tl.to("#{cid}-wrap", {{opacity: 0, filter: "blur(10px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.24)});')
    body = f"""    <div id="{cid}-wrap" class="tri">
      <div id="{cid}-head" class="head">{esc(c["head"])}</div>
      <div class="row">
{chr(10).join(items)}
      </div>
    </div>"""
    css = """
    .tri { position: absolute; left: 0; right: 0; top: 320px; text-align: center; }
    .head { font: 700 36px/1 var(--sans); letter-spacing: .38em; color: var(--gold); text-transform: uppercase; text-shadow: 0 2px 16px rgba(0,0,0,.7); }
    .row { display: flex; justify-content: center; gap: 22px; margin-top: 34px; margin-right: var(--row-shift, 0px); }
    .vol { width: var(--vol-w, 250px); padding: 26px 0 22px; border-radius: 22px; background: rgba(9,16,19,.74); backdrop-filter: blur(20px);
           border: 1px solid rgba(232,184,92,.4); box-shadow: 0 16px 50px rgba(0,0,0,.35); }
    .vol .r { font: 700 120px/0.9 var(--serif); color: var(--gold); }
    .vol .l { font: 700 30px/1.2 var(--sans); letter-spacing: .14em; color: var(--paper); text-transform: uppercase; margin-top: 12px; }
"""
    scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))


def cta_scene(cid, c):
    a = T(c["in"])
    d = fr(TOTAL - a)
    body = f"""    <div id="{cid}-scrim" class="scrim"></div>
    <div id="{cid}-wrap" class="cta">
      <div id="{cid}-kick" class="kick">{esc(c["kicker"])}</div>
      <div id="{cid}-title" class="ttl">{esc(c["title"])}</div>
      <div id="{cid}-by" class="by">{esc(c["by"])}</div>
      <div id="{cid}-btn" class="btn"><span>{esc(c["button"])}</span><svg viewBox="0 0 24 24" width="46" height="46"><path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    </div>"""
    bt = fr(T(c["buttonAt"]) - a)
    pt = fr(T(c["pulseAt"]) - a)
    js = f"""    tl.fromTo("#{cid}-scrim", {{opacity: 0}}, {{opacity: 1, duration: 0.6, ease: "power2.inOut"}}, 0);
    tl.fromTo("#{cid}-kick", {{opacity: 0, y: 16, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, 0.1);
    tl.fromTo("#{cid}-title", {{opacity: 0, scale: 1.12, filter: "blur(12px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out"}}, 0.2);
    tl.fromTo("#{cid}-by", {{opacity: 0}}, {{opacity: 0.9, duration: 0.4, ease: "power2.out"}}, 0.55);
    tl.fromTo("#{cid}-btn", {{opacity: 0, y: 40, scale: 0.85}}, {{opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.8)"}}, {bt});
    tl.to("#{cid}-btn", {{scale: 1.12, duration: 0.16, ease: "power2.out"}}, {pt});
    tl.to("#{cid}-btn", {{scale: 1, duration: 0.4, ease: "power2.inOut"}}, {fr(pt + 0.16)});"""
    css = """
    .scrim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(5,10,12,.78) 0%, rgba(5,10,12,.35) 42%, rgba(5,10,12,.15) 60%, rgba(5,10,12,.7) 100%); }
    .cta { position: absolute; left: 120px; right: 180px; top: 330px; text-align: center; }
    .kick { font: 700 34px/1 var(--sans); letter-spacing: .4em; color: var(--gold); text-transform: uppercase; }
    .ttl { font: 700 var(--cta-size, 150px)/0.95 var(--serif); color: var(--paper); margin-top: 22px; text-shadow: 0 10px 44px rgba(0,0,0,.6); }
    .by { font: var(--em-style, italic) 400 50px/1.1 var(--serif); color: var(--paper); margin-top: 14px; }
    .btn { display: inline-flex; align-items: center; gap: 18px; white-space: nowrap; margin-top: 110px; padding: 30px 56px; border-radius: 999px;
           background: linear-gradient(180deg, var(--gold-hi, #f0c470), var(--gold-deep)); color: var(--btn-ink, var(--ink));
           font: 700 var(--btn-size, 46px)/1 var(--sans); letter-spacing: .1em; text-transform: uppercase;
           box-shadow: 0 18px 50px rgba(0,0,0,.45), 0 0 0 2px rgba(255,236,190,.5) inset; }
"""
    scenes[cid] = (a, d, scene(cid, css, body, js, d))


def feature_scene(cid, c):
    """Product cutaway: a rounded panel with a product image, a big stat and a short label."""
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    stat = "".join(f'<span class="ch">{esc(ch) if ch != " " else "&nbsp;"}</span>' for ch in c["stat"])
    body = f"""    <div id="{cid}-scrim" class="fscrim"></div>
    <div id="{cid}-wrap" class="feat">
      <div id="{cid}-panel" class="panel"><img id="{cid}-img" src="{c["image"]}" alt="" style="object-position: {c.get("pos", "50% 60%")}"></div>
      <div id="{cid}-stat" class="stat">{stat}</div>
      <div id="{cid}-lbl" class="lbl">{esc(c["label"])}</div>
    </div>"""
    css = f"""
    .fscrim {{ position: absolute; inset: 0; background: radial-gradient(90% 60% at 50% 38%, rgba(6,14,22,.55), rgba(6,14,22,.82)); }}
    .feat {{ position: absolute; left: 120px; right: 240px; top: 300px; display: flex; flex-direction: column; align-items: center; }}
    .panel {{ width: var(--panel, 540px); height: var(--panel, 540px); border-radius: 40px; overflow: hidden; background: #eef3f8;
              box-shadow: 0 30px 80px rgba(0,0,0,.45), 0 0 0 3px rgba(255,255,255,.25); }}
    .panel img {{ width: 100%; height: 100%; object-fit: cover; display: block; transform-origin: 50% 50%; }}
    .stat {{ margin-top: 28px; font: 800 {c.get("statSize", 118)}px/1 var(--serif); color: var(--gold); letter-spacing: -.02em;
             text-shadow: 0 8px 30px rgba(0,0,0,.45); }}
    .stat .ch {{ display: inline-block; }}
    .lbl {{ margin-top: 14px; max-width: 640px; text-align: center; font: 600 44px/1.2 var(--serif); color: var(--paper);
            text-shadow: 0 4px 20px rgba(0,0,0,.6); }}
"""
    js = f"""    tl.fromTo("#{cid}-scrim", {{opacity: 0}}, {{opacity: 1, duration: 0.3, ease: "power2.out"}}, 0);
    tl.fromTo("#{cid}-panel", {{opacity: 0, y: 70, scale: 0.86, filter: "blur(10px)"}}, {{opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out"}}, 0.02);
    tl.fromTo("#{cid}-img", {{scale: 1.12}}, {{scale: 1.0, duration: {d}, ease: "power1.out"}}, 0);
    tl.fromTo("#{cid}-stat .ch", {{opacity: 0, y: 40, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.32, ease: "expo.out", stagger: 0.035}}, 0.22);
    tl.fromTo("#{cid}-lbl", {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.25, ease: "power4.out"}}, 0.45);
    tl.to(["#{cid}-wrap", "#{cid}-scrim"], {{opacity: 0, filter: "blur(10px)", duration: 0.2, ease: "power2.in"}}, {fr(d - 0.22)});"""
    scenes[cid] = (a, d, scene(cid, css, body, js, d))


def photo_scene(cid, c):
    """A still photo (problem / lifestyle shot) on a rounded card with a bold tag, upper half of frame."""
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    body = f"""    <div id="{cid}-card" class="pcard">
      <div class="pframe"><img id="{cid}-img" src="{c["image"]}" alt="" style="object-position:{c.get("pos", "50% 50%")}"></div>
      <div id="{cid}-tag" class="ptag">{esc(c["tag"])}</div>
    </div>"""
    css = """
    .pcard { position: absolute; left: 140px; right: 220px; top: 330px; }
    .pframe { width: 100%; aspect-ratio: 3 / 2; border-radius: 30px; overflow: hidden; border: 6px solid #fff;
              box-shadow: 0 26px 70px rgba(0,0,0,.5); background: #111; }
    .pframe img { width: 100%; height: 100%; object-fit: cover; display: block; transform-origin: 50% 50%; }
    .ptag { margin: -30px auto 0; position: relative; width: max-content; white-space: nowrap; padding: 14px 26px; border-radius: 999px;
            background: var(--ember); color: #fff; font: 800 40px/1 var(--serif); box-shadow: 0 12px 28px rgba(0,0,0,.35); }
"""
    js = f"""    tl.fromTo("#{cid}-card", {{opacity: 0, y: 60, scale: 0.85, rotation: -2}}, {{opacity: 1, y: 0, scale: 1, rotation: 0, duration: 0.45, ease: "back.out(1.5)"}}, 0);
    tl.fromTo("#{cid}-img", {{scale: 1.12}}, {{scale: 1.0, duration: {d}, ease: "power1.out"}}, 0);
    tl.fromTo("#{cid}-tag", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, 0.25);
    tl.to("#{cid}-card", {{opacity: 0, scale: 0.9, duration: 0.2, ease: "power2.in"}}, {fr(d - 0.22)});"""
    scenes[cid] = (a, d, scene(cid, css, body, js, d))


BOARD_CSS = """
    .vbg { position: absolute; inset: 0; background: radial-gradient(130% 85% at 50% 8%, #2a2215 0%, #141210 42%, #09090a 72%, #050506 100%); }
    .lines { position: absolute; inset: 0; opacity: .06;
             background: repeating-linear-gradient(115deg, rgba(212,175,55,1) 0px, rgba(212,175,55,1) 1px, transparent 1px, transparent 46px); }
    .blob { position: absolute; border-radius: 50%; background: radial-gradient(circle, rgba(212,175,55,.26) 0%, rgba(168,132,44,.10) 40%, rgba(0,0,0,0) 70%); }
    .dust { position: absolute; border-radius: 50%; background: #f3d98b; box-shadow: 0 0 10px rgba(243,217,139,.9); }
    .vig { position: absolute; inset: 0; background: radial-gradient(120% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.65) 100%); }
    .st { position: absolute; left: 120px; width: 768px; top: 300px; height: 760px; display: flex; align-items: center; justify-content: center; }
    .a { opacity: 0; }
    .row { display: flex; justify-content: center; align-items: center; gap: 22px; }
    .col { display: flex; flex-direction: column; align-items: center; gap: 22px; }
    .pill { display: inline-block; padding: 12px 28px; border-radius: 999px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108;
            font: 800 30px/1 "Poppins", Arial, sans-serif; letter-spacing: .12em; text-transform: uppercase; box-shadow: 0 12px 30px rgba(0,0,0,.30); white-space: nowrap; }
    .pill.bad { background: #c8283a; color: #fff; }
    .pill.claude { background: #d97757; color: #fff; }
    .big { font: 800 var(--big, 92px)/1.02 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-align: center;
           letter-spacing: -.01em; text-shadow: 0 10px 40px rgba(0,0,0,.35); }
    .big .bx { display: inline-block; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-radius: 16px; padding: 0 16px 4px; }
    .big .rx { display: inline-block; background: #c8283a; color: #fff; border-radius: 16px; padding: 0 16px 4px; }
    .big .cx { display: inline-block; background: #d97757; color: #fff; border-radius: 16px; padding: 0 16px 4px; }
    .chip { display: inline-flex; align-items: center; gap: 14px; padding: 16px 28px; border-radius: 999px;
            background: rgba(255,255,255,.12); border: 2px solid rgba(212,175,55,.5); color: #f3ead7;
            font: 700 36px/1 "Poppins", Arial, sans-serif; white-space: nowrap; box-shadow: 0 14px 36px rgba(0,0,0,.25); }
    .chip.on { background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-color: #fff; }
    .chip.bad { background: #8e1f2a; border-color: #d04a57; color: #fff; }
    .chip svg { width: 38px; height: 38px; flex: none; }
    .chip .n { display: inline-flex; width: 48px; height: 48px; border-radius: 14px; align-items: center; justify-content: center;
               background: #141108; color: #f3d98b; font: 800 34px/1 "Poppins", Arial, sans-serif; flex: none; }
    .num { display: inline-flex; align-items: center; justify-content: center; width: 120px; height: 120px; border-radius: 30px; flex: none;
           background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; font: 800 84px/1 "Poppins", Arial, sans-serif; box-shadow: 0 20px 50px rgba(0,0,0,.35); }
    .stat { font: 800 104px/1 "Poppins", Arial, sans-serif; color: #f3d98b; letter-spacing: -.02em; text-align: center; text-shadow: 0 10px 40px rgba(0,0,0,.45); }
    .lbl { font: 600 40px/1.25 "Inter", Arial, sans-serif; color: #f3ead7; text-align: center; }
"""
ICON = {
    "ok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg>',
    "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
}


def rich(t):
    """[[gold]] {{red}} <<claude orange>> | = line break"""
    t = esc(t)
    for a, b, c in (("[[", "]]", "bx"), ("{{", "}}", "rx"), ("&lt;&lt;", "&gt;&gt;", "cx")):
        while a in t:
            i = t.index(a); j = t.index(b, i)
            t = t[:i] + f'<span class="{c}">' + t[i + len(a):j] + "</span>" + t[j + len(b):]
    return t.replace("|", "<br>")


def board_scene(cid, c):
    """Full-screen black-gold info card (Mic LARK style): kicker pill, big title, chips that pop in on cue."""
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    dust = "".join(f'<div class="dust" style="left:{(113 + k * 397) % 1080}px; top:{(41 + k * 733) % 1900}px; width:{3 + k % 6}px; height:{3 + k % 6}px; opacity:{0.25 + (k * 0.13) % 0.5:.2f}"></div>' for k in range(26))
    inner = []
    js = [f'    tl.fromTo("#{cid}-bg", {{opacity: 0}}, {{opacity: 1, duration: 0.25, ease: "power2.out"}}, 0);',
          f'    tl.to("#{cid}-bg", {{opacity: 0, duration: 0.22, ease: "power2.in"}}, {fr(d - 0.23)});',
          f'    tl.fromTo("#{cid}-b1", {{x: 0, y: 0}}, {{x: 120, y: 90, duration: {d}, ease: "sine.inOut"}}, 0);',
          f'    tl.fromTo("#{cid}-b2", {{x: 0, y: 0}}, {{x: -140, y: -100, duration: {d}, ease: "sine.inOut"}}, 0);',
          f'    tl.fromTo("#{cid}-bg .dust", {{y: 0}}, {{y: -120, duration: {d}, ease: "none"}}, 0);']
    pop = lambda el, t: js.append(f'    tl.fromTo("#{el}", {{opacity: 0, scale: 0.6, y: 30}}, {{opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.7)"}}, {t});')
    if c.get("num"):
        inner.append(f'<div id="{cid}-n" class="num a">{esc(c["num"])}</div>'); pop(f"{cid}-n", 0.05)
    if c.get("kicker"):
        inner.append(f'<div id="{cid}-k" class="pill {c.get("kickerStyle", "")} a">{esc(c["kicker"])}</div>'); pop(f"{cid}-k", 0.07)
    if c.get("title"):
        inner.append(f'<div id="{cid}-t" class="big a" style="--big:{c.get("size", 92)}px">{rich(c["title"])}</div>')
        js.append(f'    tl.fromTo("#{cid}-t", {{opacity: 0, y: 50, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, 0.17);')
    if c.get("stat"):
        inner.append(f'<div id="{cid}-s" class="stat a">{esc(c["stat"])}</div>'); pop(f"{cid}-s", fr(T(c["statAt"]) - a) if c.get("statAt") else 0.5)
    if c.get("lbl"):
        inner.append(f'<div id="{cid}-l" class="lbl a">{rich(c["lbl"])}</div>'); pop(f"{cid}-l", fr(T(c["lblAt"]) - a) if c.get("lblAt") else 0.6)
    chips = []
    for k, it in enumerate(c.get("items", [])):
        ic = it.get("icon", "ok")
        lead = f'<span class="n">{esc(ic[1:])}</span>' if ic.startswith("#") else ICON.get(ic, "")
        chips.append(f'<div id="{cid}-i{k}" class="chip {it.get("style", "on")} a" style="font-size:{c.get("chipSize", 36)}px">{lead}{esc(it["text"])}</div>')
        t = fr(T(it["at"]) - a) if it.get("at") is not None else fr(0.9 + 0.7 * k)
        pop(f"{cid}-i{k}", min(t, d - 0.6))
    if chips:
        inner.append(f'<div class="col" style="gap:{c.get("chipGap", 20)}px; align-items:{c.get("align", "center")}">{"".join(chips)}</div>')
    body = f"""    <div id="{cid}-bg">
      <div class="vbg"></div><div class="lines"></div>
      <div id="{cid}-b1" class="blob" style="left:-320px; top:-260px; width:1000px; height:1000px"></div>
      <div id="{cid}-b2" class="blob" style="left:480px; top:1000px; width:900px; height:900px; opacity:.6"></div>
      {dust}
      <div class="vig"></div>
    </div>
    <div id="{cid}-st" class="st" style="top:{c.get("top", 300)}px; height:{c.get("height", 760)}px"><div class="col" style="gap:{c.get("gap", 30)}px">{"".join(inner)}</div></div>"""
    js.append(f'    tl.to("#{cid}-st", {{opacity: 0, y: -24, filter: "blur(8px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.23)});')
    scenes[cid] = (a, d, scene(cid, BOARD_CSS, body, "\n".join(js), d))


def step_scene(cid, c):
    """Tutorial step badge over the screen recording: gold number + step name, slides in, holds, slides out."""
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    css = """
    .stp { position: absolute; left: 96px; top: 300px; display: flex; align-items: center; gap: 18px; padding: 14px 30px 14px 14px;
           border-radius: 28px; background: rgba(10,10,12,.86); border: 2px solid rgba(212,175,55,.6); box-shadow: 0 20px 50px rgba(0,0,0,.5); }
    .stp .n { display: inline-flex; width: 92px; height: 92px; border-radius: 22px; align-items: center; justify-content: center;
              background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; font: 800 60px/1 "Poppins", Arial, sans-serif; }
    .stp .k { font: 800 30px/1 "Poppins", Arial, sans-serif; letter-spacing: .2em; color: #e2bf5a; text-transform: uppercase; }
    .stp .t { font: 800 44px/1.05 "Poppins", Arial, sans-serif; color: #fff; margin-top: 8px; white-space: nowrap; }
"""
    body = f'    <div id="{cid}-b" class="stp"><div class="n">{esc(c["num"])}</div><div><div class="k">{esc(c.get("kicker", "Langkah " + str(c["num"])))}</div><div class="t">{esc(c["title"])}</div></div></div>'
    js = f"""    tl.fromTo("#{cid}-b", {{opacity: 0, x: -80, scale: 0.9}}, {{opacity: 1, x: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)"}}, 0);
    tl.to("#{cid}-b", {{opacity: 0, x: -60, duration: 0.25, ease: "power2.in"}}, {fr(d - 0.26)});"""
    scenes[cid] = (a, d, scene(cid, css, body, js, d))



def outro_scene(cid, c):
    """Closing card (Edit Guna Claude style): 'Jangan lupa!', five gold social icons on their words, tag line, then the full logo with a shine."""
    a = T(c["in"]); d = fr(TOTAL - a)
    rel = lambda x: fr(T(x) - a)
    soc = open(os.path.join(ROOT, "tools", "parts", "social-icons.html"), encoding="utf8").read()
    dust = "".join(f'<div class="dust" style="left:{(113 + k * 397) % 1080}px; top:{(41 + k * 733) % 1900}px; width:{3 + k % 6}px; height:{3 + k % 6}px; opacity:{0.25 + (k * 0.13) % 0.5:.2f}"></div>' for k in range(26))
    css = BOARD_CSS + """
    .st2 { position: absolute; left: 120px; width: 840px; top: 470px; height: 900px; }
    .soc { position: absolute; left: -40px; right: -40px; top: 210px; display: flex; justify-content: center; gap: 16px; }
    .sc { display: flex; flex-direction: column; align-items: center; gap: 14px; opacity: 0; }
    .si { width: 132px; height: 132px; border-radius: 36px; padding: 32px; color: #141108;
          background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); box-shadow: 0 20px 50px rgba(0,0,0,.5); }
    .si svg { width: 100%; height: 100%; }
    .sl { font: 800 32px/1 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .04em; }
    .tag2 { position: absolute; left: 0; right: 0; top: 470px; text-align: center; font: 700 46px/1.25 "Poppins", Arial, sans-serif; color: #f3ead7; }
    .tag2 b { color: #e2bf5a; }
    .endb { position: absolute; left: 120px; width: 600px; top: -170px; height: 668px; overflow: hidden; }
    .endb img { width: 600px; display: block; }
    .shine { position: absolute; top: -100px; left: 150px; width: 160px; height: 900px; transform: rotate(18deg);
             background: linear-gradient(90deg, rgba(255,240,200,0), rgba(255,240,200,.22), rgba(255,240,200,0)); mix-blend-mode: screen; }
"""
    body = f"""    <div id="{cid}-bg">
      <div class="vbg"></div><div class="lines"></div>
      <div id="{cid}-b1" class="blob" style="left:-320px; top:-260px; width:1000px; height:1000px"></div>
      <div id="{cid}-b2" class="blob" style="left:480px; top:1000px; width:900px; height:900px; opacity:.6"></div>
      {dust}
      <div class="vig"></div>
    </div>
    <div id="{cid}-st" class="st2">
      <div id="ct-jl" class="big a" style="position:absolute; left:0; right:0; top:20px; font-size:88px">Jangan <span class="bx">lupa!</span></div>
      {soc}
      <div id="ct-tag" class="tag2 a">{c.get("tag", "Semoga <b>bermanfaat</b>")}</div>
      <div id="ct-brand" class="endb a"><img src="assets/images/logo-full.png" alt="Syafiq Studio"><div id="ct-shine" class="shine"></div></div>
    </div>"""
    js = [f'    tl.fromTo("#{cid}-bg", {{opacity: 0}}, {{opacity: 1, duration: 0.3, ease: "power2.out"}}, 0);',
          f'    tl.fromTo("#{cid}-b1", {{x: 0, y: 0}}, {{x: 120, y: 90, duration: {d}, ease: "sine.inOut"}}, 0);',
          f'    tl.fromTo("#{cid}-b2", {{x: 0, y: 0}}, {{x: -140, y: -100, duration: {d}, ease: "sine.inOut"}}, 0);',
          f'    tl.fromTo("#{cid}-bg .dust", {{y: 0}}, {{y: -160, duration: {d}, ease: "none"}}, 0);',
          f'    tl.fromTo("#ct-jl", {{opacity: 0, scale: 1.3, y: 30}}, {{opacity: 1, scale: 1, y: 0, duration: 0.5, ease: "back.out(1.7)"}}, 0.05);']
    for k, t in enumerate(c["icons"]):
        tt = rel(t)
        js.append(f'    tl.fromTo("#ct-s{k}", {{opacity: 0, scale: 0.4, y: 30}}, {{opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.7)"}}, {tt});')
        js.append(f'    tl.to("#ct-s{k} .si", {{boxShadow: "0 0 0 6px rgba(212,175,55,.35), 0 20px 50px rgba(0,0,0,.5)", duration: 0.3, ease: "power2.out"}}, {fr(tt + 0.45)});')
    js.append(f'    tl.fromTo("#ct-tag", {{opacity: 0, y: 30, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out"}}, {rel(c["tagAt"])});')
    lo = rel(c["logoAt"])
    js.append(f'    tl.to("#ct-jl, #ct-soc, #ct-tag", {{y: -80, opacity: 0, duration: 0.35, ease: "power2.in"}}, {fr(lo - 0.3)});')
    js.append(f'    tl.fromTo("#ct-brand", {{opacity: 0, scale: 0.4, y: 30}}, {{opacity: 1, scale: 1, y: 0, duration: 0.7, ease: "back.out(1.7)"}}, {lo});')
    js.append(f'    tl.fromTo("#ct-shine", {{x: -700}}, {{x: 700, duration: 1.1, ease: "power2.inOut"}}, {fr(lo + 0.4)});')
    js.append(f'    tl.fromTo("#ct-shine", {{x: -700}}, {{x: 700, duration: 1.1, ease: "power2.inOut", immediateRender: false}}, {fr(lo + 2.4)});')
    scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))



def fire_scene(cid, c):
    """Seek-safe canvas fire that follows a tracked point (the palm): every particle is a pure
    function of time, drawn on each timeline update. c["track"] = [[src_t, x, y], ...] in the clip's source time."""
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    src = c["in"][0]
    trk = [[fr(T([src, k[0]]) - a), k[1], k[2]] for k in c["track"]]
    css = """
    #fc { position: absolute; inset: 0; width: 1080px; height: 1920px; }
"""
    body = '    <canvas id="fc" width="1080" height="1920"></canvas>'
    js = f"""    const TR = {json.dumps(trk)};
    const D = {d}, N = 220, LIFE = 0.55;
    const cv = document.getElementById("fc"), cx = cv.getContext("2d");
    const at = (t) => {{ if (t <= TR[0][0]) return [TR[0][1], TR[0][2]]; for (let i = 1; i < TR.length; i++) if (t <= TR[i][0]) {{
        const p = TR[i - 1], q = TR[i], u = (t - p[0]) / (q[0] - p[0]); return [p[1] + (q[1] - p[1]) * u, p[2] + (q[2] - p[2]) * u]; }}
      const l = TR[TR.length - 1]; return [l[1], l[2]]; }};
    const h = (i, k) => {{ const s = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return s - Math.floor(s); }};
    const env = (t) => Math.min(1, t / 0.18) * Math.min(1, (D - t) / 0.3);
    const st = {{ t: 0 }};
    function draw() {{
      const t = st.t; cx.clearRect(0, 0, 1080, 1920);
      const e = Math.max(0, env(t)); if (e <= 0) return;
      cx.globalCompositeOperation = "lighter";
      const [hx, hy] = at(t);
      const g = cx.createRadialGradient(hx, hy - 60, 0, hx, hy - 60, 320);
      g.addColorStop(0, `rgba(255,170,60,${{0.55 * e}})`); g.addColorStop(1, "rgba(255,80,0,0)");
      cx.fillStyle = g; cx.fillRect(hx - 340, hy - 400, 680, 680);
      for (let i = 0; i < N; i++) {{
        const ph = h(i, 1), age = ((t / LIFE + ph) % 1);
        const born = t - age * LIFE; if (born < -0.05) continue;
        const [bx, by] = at(Math.max(0, born));
        const sp = 0.6 + h(i, 2) * 0.8, sw = (h(i, 3) - 0.5) * 2;
        const x = bx + sw * 70 * (1 - age * 0.6) + Math.sin((t + ph) * 11 + i) * 18 * age;
        const y = by - 40 - age * 520 * sp;
        const r = (1 - age) * (38 + h(i, 4) * 46) + 6;
        const hot = 1 - age;
        const col = hot > 0.7 ? [255, 240, 190] : hot > 0.4 ? [255, 170, 50] : [230, 70, 20];
        const al = Math.min(1, hot * 1.6) * 0.42 * e;
        const gr = cx.createRadialGradient(x, y, 0, x, y, r);
        gr.addColorStop(0, `rgba(${{col[0]}},${{col[1]}},${{col[2]}},${{al}})`);
        gr.addColorStop(1, `rgba(${{col[0]}},${{Math.max(0, col[1] - 60)}},0,0)`);
        cx.fillStyle = gr; cx.beginPath(); cx.arc(x, y, r, 0, 6.2832); cx.fill();
      }}
      for (let i = 0; i < 40; i++) {{ // embers
        const age = ((t / 0.9 + h(i, 7)) % 1), born = t - age * 0.9; if (born < 0) continue;
        const [bx, by] = at(born);
        const x = bx + (h(i, 8) - 0.5) * 220 * age + Math.sin(t * 6 + i) * 10, y = by - 60 - age * 700 * (0.5 + h(i, 9));
        cx.fillStyle = `rgba(255,${{150 + 80 * h(i, 5)}},60,${{(1 - age) * 0.9 * e}})`;
        cx.beginPath(); cx.arc(x, y, 2.5 + 3 * (1 - age), 0, 6.2832); cx.fill();
      }}
      cx.globalCompositeOperation = "source-over";
    }}
    tl.to(st, {{ t: D, duration: D, ease: "none", onUpdate: draw }}, 0);"""
    scenes[cid] = (a, d, scene(cid, css, body, js, d))


for c in E["cards"]:
    {"title": title_scene, "chapter": chapter_scene, "trilogy": trilogy_scene, "cta": cta_scene,
     "feature": feature_scene, "photo": photo_scene, "board": board_scene, "step": step_scene, "outro": outro_scene, "fire": fire_scene}[c["kind"]](c["id"], c)

# ---------------------------------------------------------------- captions
cap_start = hook_dur
cap_dur = fr(AROLL_END - cap_start)
# each edl cut carries "cap": "group one|group two" (*word* = emphasis).
# Group times are spread across the cut's speech by character count.
cap_groups = []
for s in segs:
    if not s.get("cap"):
        continue
    parts = [p.strip() for p in s["cap"].split("|") if p.strip()]
    sp_a = s["start"] + (s["a"] - fr(s["in"]))
    sp_b = s["start"] + (s["b"] - fr(s["in"]))
    total = sum(len(p) for p in parts)
    acc = 0
    for p in parts:
        ga = sp_a + (sp_b - sp_a) * acc / total
        acc += len(p)
        gb = sp_a + (sp_b - sp_a) * acc / total
        if gb <= hook_dur + 0.05:
            continue  # spoken under the hook: the hook's own lines carry it
        cap_groups.append([fr(max(s["start"], ga - 0.06, hook_dur)), fr(gb), p])
# a group holds until the next one opens (never past its cut + 0.35 s)
for k, g in enumerate(cap_groups):
    nxt = cap_groups[k + 1][0] if k + 1 < len(cap_groups) else AROLL_END
    g[1] = fr(min(nxt, max(g[1] + 0.12, min(nxt, g[1] + 0.35))))
groups, cjs = [], []
for gi, (ga, gb, text) in enumerate(cap_groups):
    a = fr(ga - cap_start)
    b = fr(gb - cap_start)
    if b <= a:
        raise SystemExit(f"caption {gi} has no time: {text}")
    spans = []
    for w in text.split(" "):
        is_em = "*" in w          # *word*, *word*, *word*. all mark emphasis
        w = w.replace("*", "")
        spans.append(f'<span class="{"w em" if is_em else "w"}">{esc(w)}</span>')
    gid = f"cap-{gi}"
    groups.append(f'    <div id="{gid}" class="grp"><div class="line">{" ".join(spans)}</div></div>')
    cjs.append(f'    tl.fromTo("#{gid}", {{opacity: 0}}, {{opacity: 1, duration: 0.01}}, {a});')
    cjs.append(f'    tl.fromTo("#{gid} .w", {{opacity: 0, y: 18, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.18, ease: "power4.out", stagger: 0.06}}, {a});')
    cjs.append(f'    tl.to("#{gid}", {{opacity: 0, duration: 0.1, ease: "power2.in"}}, {fr(b - 0.1)});')
    cjs.append(f'    tl.set("#{gid}", {{opacity: 0, visibility: "hidden"}}, {b});')
css = """
    .grp { position: absolute; left: 120px; right: var(--cap-right, 200px); bottom: 690px; text-align: center; opacity: 0; }
    .line { display: inline-flex; flex-wrap: wrap; justify-content: center; align-items: baseline; column-gap: 17px;
            padding: 14px 26px 18px; border-radius: 18px; background: rgba(6,8,10,.72); }
    .w { display: inline-block; font: 700 58px/1.18 var(--sans); color: #fffaf0; letter-spacing: -.01em;
         text-shadow: 0 3px 18px rgba(0,0,0,.55); }
    .w.em { font: var(--em-style, italic) 700 70px/1.0 var(--serif); color: var(--gold); letter-spacing: 0; }
"""
scenes["captions"] = (cap_start, cap_dur, scene("captions", css, "\n".join(groups), "\n".join(cjs), cap_dur))


# ---------------------------------------------------------------- house extras ("Edit Guna Claude" look)
NEUTRAL = set(E["grade"].get("neutral", []))
X = E.get("extras", {})


def GOLD_DUST(n, seed=0):
    return "".join(
        f'<div class="dust" style="left:{(543 + seed + k * 857) % 1080}px; top:{(11 + k * 1534) % 1920}px; width:{3 + (k * 5) % 6}px; height:{3 + (k * 5) % 6}px; opacity:{0.25 + (k * 0.1) % 0.5:.2f}"></div>'
        for k in range(n))


# black-gold animated ground behind the screen-recording runs, with the gold phone frame
scr_runs = [r for r in runs if r["src"] in NEUTRAL]
if scr_runs:
    va = scr_runs[0]["start"]; vb = fr(scr_runs[-1]["start"] + scr_runs[-1]["dur"])
    vd = fr(vb - va)
    js = ['    tl.fromTo("#root", {clipPath: "circle(0% at 50% 45%)"}, {clipPath: "circle(120% at 50% 45%)", duration: 0.7, ease: "power3.inOut"}, 0);']
    k = 0.0; flip = 1
    while k < vd:
        js.append(f'    tl.to("#vb1", {{x: {160 * flip}, y: {120 * flip}, duration: 9, ease: "sine.inOut"}}, {k:.2f});')
        js.append(f'    tl.to("#vb2", {{x: {-180 * flip}, y: {-140 * flip}, duration: 9, ease: "sine.inOut"}}, {k:.2f});')
        k += 9; flip = -flip
    js.append(f'    tl.fromTo("#vo-bg-d .dust", {{y: 0}}, {{y: -260, duration: {vd}, ease: "none"}}, 0);')
    js.append(f'    tl.fromTo("#pf", {{opacity: 0, scale: 0.9}}, {{opacity: 1, scale: 1, duration: 0.6, ease: "expo.out"}}, 0.25);')
    css = BOARD_CSS + """
    #pf { position: absolute; left: 154px; top: 142px; width: 772px; height: 1696px; border-radius: 52px;
          border: 4px solid #d4af37; box-shadow: 0 0 0 1px rgba(243,217,139,.35), 0 0 60px rgba(212,175,55,.35), 0 40px 120px rgba(0,0,0,.7);
          background: #000; }
"""
    body = f"""    <div class="vbg"></div><div class="lines"></div>
    <div id="vb1" class="blob" style="left:-320px; top:-260px; width:1000px; height:1000px"></div>
    <div id="vb2" class="blob" style="left:480px; top:1000px; width:900px; height:900px; opacity:.6"></div>
    <div id="vo-bg-d">{GOLD_DUST(30)}</div>
    <div class="vig"></div>
    <div id="pf"></div>"""
    scenes["vo-bg"] = (va, vd, scene("vo-bg", css, body, "\n".join(js), vd))

# gold light sweep on every scene change (source change, board card in and out)
sw = sorted(set([r["start"] for r in runs[1:]] + [T(c["in"]) for c in E["cards"] if c["kind"] == "board"]
                + [T(c["out"]) for c in E["cards"] if c["kind"] == "board"] + [T(t) for t in X.get("sweeps", [])]))
sw = [t for t in sw if hook_dur < t < AROLL_END - 0.3]
if sw:
    fa = fr(sw[0] - 0.3); fd = fr(AROLL_END - fa)
    js = []
    for t in sw:
        lt = fr(t - fa - 0.25)
        js.append(f'    tl.fromTo("#sw", {{x: -1500, opacity: 1}}, {{x: 1500, opacity: 1, duration: 0.55, ease: "power2.inOut", immediateRender: false}}, {lt});')
        js.append(f'    tl.set("#sw", {{opacity: 0}}, {fr(lt + 0.5667)});')
    css = """
    #sw { position: absolute; top: -400px; left: 240px; width: 600px; height: 2700px; opacity: 0; transform-origin: 50% 50%;
          background: linear-gradient(90deg, rgba(243,217,139,0) 0%, rgba(243,217,139,.10) 40%, rgba(255,244,214,.32) 50%, rgba(243,217,139,.10) 60%, rgba(243,217,139,0) 100%);
          rotate: 16deg; }
"""
    scenes["vo-fx"] = (fa, fd, scene("vo-fx", css, '    <div id="sw"></div>', "\n".join(js), fd))

# cinematic letterbox + gold flash on the hook's slam line
if X.get("hookFlash") is not None:
    fl = fr(X["hookFlash"]); hd = fr(hook_dur + 0.1)
    css = """
    #fl { position: absolute; inset: 0; background: radial-gradient(circle at 50% 45%, rgba(255,246,220,.95), rgba(243,217,139,.5) 45%, rgba(0,0,0,0) 80%); opacity: 0; }
    #bars i { position: absolute; left: 0; right: 0; height: 120px; background: #000; }
"""
    js = f"""    tl.fromTo("#fl", {{opacity: 0}}, {{opacity: 0.85, duration: 0.05, ease: "none"}}, {fl});
    tl.to("#fl", {{opacity: 0, duration: 0.35, ease: "power2.out"}}, {fr(fl + 0.05)});
    tl.fromTo("#bt", {{y: -120}}, {{y: 0, duration: 0.4, ease: "expo.out"}}, 0);
    tl.fromTo("#bb", {{y: 120}}, {{y: 0, duration: 0.4, ease: "expo.out"}}, 0);
    tl.to("#bt", {{y: -120, duration: 0.3, ease: "power2.in"}}, {fr(hd - 0.35)});
    tl.to("#bb", {{y: 120, duration: 0.3, ease: "power2.in"}}, {fr(hd - 0.35)});"""
    scenes["hookfx"] = (0, hd, scene("hookfx", css, '    <div id="fl"></div><div id="bars"><i id="bt" style="top:0"></i><i id="bb" style="bottom:0"></i></div>', js, hd))

# lower third: SYAFIQ STUDIO · Video Editor
if X.get("lower3"):
    la = T(X["lower3"]); ld = 2.7
    css = """
    .l3 { position: absolute; left: 120px; top: 360px; display: flex; align-items: center; gap: 22px; padding: 18px 34px 18px 18px;
          border-radius: 26px; background: linear-gradient(160deg, rgba(24,22,20,.92), rgba(12,12,13,.92)); border: 1.5px solid rgba(212,175,55,.55);
          box-shadow: 0 20px 60px rgba(0,0,0,.5); overflow: hidden; }
    .l3 img { width: 92px; height: auto; display: block; }
    .l3 .n { font: 800 44px/1.05 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .06em; }
    .l3 .r { font: 700 26px/1.2 "Inter", Arial, sans-serif; color: #d4af37; letter-spacing: .22em; text-transform: uppercase; margin-top: 8px; }
    .l3 .bar { position: absolute; left: 0; top: 0; bottom: 0; width: 6px; background: linear-gradient(#f3d98b, #a8842c); }
    .l3 .gl { position: absolute; top: -40px; left: -200px; width: 120px; height: 300px; transform: rotate(20deg);
              background: linear-gradient(90deg, rgba(255,240,200,0), rgba(255,240,200,.28), rgba(255,240,200,0)); }
"""
    body = ('    <div id="l3" class="l3"><div class="bar"></div><img src="assets/images/logo-cam.png" alt="">'
            '<div><div class="n">SYAFIQ STUDIO</div><div class="r">' + esc(X.get("lower3Role", "Video Editor")) + '</div></div><div id="l3g" class="gl"></div></div>')
    js = """    tl.fromTo("#l3", {opacity: 0, x: -80, clipPath: "inset(0 100% 0 0 round 26px)"}, {opacity: 1, x: 0, clipPath: "inset(0 0% 0 0 round 26px)", duration: 0.6, ease: "expo.out"}, 0.05);
    tl.fromTo("#l3g", {x: 0}, {x: 900, duration: 0.9, ease: "power2.inOut"}, 0.5);
    tl.to("#l3", {opacity: 0, x: -40, duration: 0.3, ease: "power2.in"}, 2.3667);"""
    scenes["lower3"] = (la, ld, scene("lower3", css, body, js, ld))

# watermark pill
if X.get("brand", True):
    ba = hook_dur; bd = fr(TOTAL - ba)
    bo = fr(T(X["brandOut"]) - ba) if X.get("brandOut") else fr(bd - 0.5)
    css = """
    .brand { position: absolute; display: inline-flex; align-items: center; gap: 12px; padding: 8px 20px 8px 8px; border-radius: 999px;
             background: rgba(8,8,10,.62); border: 1.5px solid rgba(212,175,55,.45); }
    .bm { width: 46px; height: 46px; overflow: hidden; display: flex; align-items: center; justify-content: center; }
    .bm img { width: 40px; height: auto; display: block; }
    .bt2 { font: 700 28px/1 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .16em; white-space: nowrap; }
    #wm { left: 50%; top: """ + str(X.get("brandY", 1372)) + """px; transform: translateX(-50%); opacity: 0; }
"""
    js = f"""    tl.fromTo("#wm", {{opacity: 0, y: 12}}, {{opacity: 0.92, y: 0, duration: 0.5, ease: "power2.out"}}, 0.3);
    tl.to("#wm", {{opacity: 0, duration: 0.3}}, {bo});"""
    scenes["brand"] = (ba, bd, scene("brand", css, '    <div id="wm" class="brand"><span class="bm"><img src="assets/images/logo-cam.png" alt=""></span><span class="bt2">SYAFIQ STUDIO</span></div>', js, bd))

# hand-written compositions kept in compositions/ (e.g. the closing CTA): {"id", "in", "dur"}
for c in X.get("custom", []):
    a = T(c["in"]); d = fr(c.get("dur", TOTAL - a))
    scenes[c["id"]] = (a, d, None)

# ---------------------------------------------------------------- write scenes
os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
for cid, (_, _, txt) in scenes.items():
    if txt is None:
        continue
    open(os.path.join(ROOT, "compositions", f"{cid}.html"), "w", encoding="utf8").write(txt)

# ---------------------------------------------------------------- root
SRC = E["sources"]
GRADE = E["grade"]
vids, wraps_js = [], []


def grade_attr(src):
    if src in GRADE.get("neutral", []):  # screen recordings: UI colours stay true, only a lift
        g = {"intensity": 1, "adjust": {"exposure": GRADE["exposure"].get(src, 0), "contrast": 0.06}}
        return esc(json.dumps(g, separators=(",", ":")))
    g = json.loads(json.dumps(GRADE["base"]))
    g.setdefault("adjust", {})["exposure"] = GRADE["exposure"].get(src, 0)
    return esc(json.dumps(g, separators=(",", ":")))


def cam(wid, vid, src_path, start, dur, mstart, audio, src_key, z=1.0, oy=46):
    vids.append(
        f'      <div id="{wid}" class="{"cam scr" if src_key in GRADE.get("neutral", []) else "cam"}"><video id="{vid}" class="clip footage" src="{src_path}" '
        f'data-start="{start}" data-duration="{dur}" data-media-start="{mstart}" data-track-index="0" {audio} '
        f'data-color-grading="{grade_attr(src_key)}" playsinline></video></div>')
    wraps_js.append(f'    tl.set("#{wid}", {{scale: {z}, transformOrigin: "50% {oy}%"}}, 0);')


for h in hook_clips:
    wid = f"hookcam{h['i']}"
    cam(wid, f"hook{h['i']}", f"assets/video/hook_{h['i']}.mp4", h["start"], h["dur"], 0, "muted", h["src"], h.get("z", 1.0))
    if OVER_VOICE:
        vids[-1] = vids[-1].replace('class="cam"', 'class="cam hookcam"', 1)
    wraps_js.append(f'    tl.fromTo("#{wid}", {{scale: {h.get("z", 1.0) * 1.14:.3f}}}, {{scale: {h.get("z", 1.0)}, duration: 0.45, ease: "expo.out", immediateRender: false}}, {h["start"]});')

for r, run in enumerate(runs):
    wid = f"cam{r}"
    cam(wid, f"aroll{r}", f"assets/video/aroll_r{r}.mp4", run["start"], run["dur"], 0,
        'data-has-audio="true"', run["src"], run["segs"][0].get("z", 1.0))
    # entering a new source: a short settle from a push, caused by the whoosh on the cut
    wraps_js.append(f'    tl.fromTo("#{wid}", {{scale: {run["segs"][0].get("z", 1.0) * 1.12:.3f}, y: 70}}, {{scale: {run["segs"][0].get("z", 1.0)}, y: 0, duration: 0.5, ease: "expo.out", immediateRender: false}}, {run["start"]});')
    # jump cuts inside the run alternate framing so they read as edits, not glitches
    for s in run["segs"][1:]:
        wraps_js.append(f'    tl.set("#{wid}", {{scale: {s.get("z", 1.0)}}}, {s["start"]});')
    for s in run["segs"]:
        for p in s.get("punch", []):
            wraps_js.append(f'    tl.to("#{wid}", {{scale: {s.get("z", 1.0) * 1.07:.3f}, duration: 0.35, ease: "expo.out"}}, {T(p)});')

# overlays: kids-playing clips over the demo, muted, while the voice carries on
OV = E.get("overlays", [])
for i, o in enumerate(OV):
    st = fr(T(o["at"]))
    d = fr(o["dur"])
    wid = f"ov{i}"
    if o.get("mode") == "image":
        # still-image cutaway card (problem / lifestyle photos), centred in the upper half
        tag = f'<div class="imgTag">{esc(o["tag"])}</div>' if o.get("tag") else ""
        vids.append(f'      <div id="{wid}" class="imgCard clip" data-start="{st}" data-duration="{d}" data-track-index="1">'
                    f'<div class="imgFrame"><img id="ovi{i}" src="{o["image"]}" alt="" style="object-position:{o.get("pos", "50% 50%")}"></div>{tag}</div>')
        wraps_js.append(f'    tl.fromTo("#{wid}", {{opacity: 0, y: 60, scale: 0.85, rotation: -2}}, {{opacity: 1, y: 0, scale: 1, rotation: 0, duration: 0.45, ease: "back.out(1.5)"}}, {st});')
        wraps_js.append(f'    tl.fromTo("#ovi{i}", {{scale: 1.12}}, {{scale: 1.0, duration: {d}, ease: "power1.out"}}, {st});')
        wraps_js.append(f'    tl.to("#{wid}", {{opacity: 0, scale: 0.9, duration: 0.2, ease: "power2.in"}}, {fr(st + d - 0.2)});')
        continue
    if o.get("mode", "pip") == "full":
        vids.append(f'      <div id="{wid}" class="cam ovfull"><video id="ovv{i}" class="clip footage" src="assets/video/ov_{i}.mp4" '
                    f'data-start="{st}" data-duration="{d}" data-media-start="0" data-track-index="1" muted '
                    f'data-color-grading="{grade_attr(o["src"])}" playsinline></video></div>')
        wraps_js.append(f'    tl.fromTo("#{wid}", {{scale: 1.12}}, {{scale: 1.0, duration: 0.5, ease: "expo.out", immediateRender: false}}, {st});')
    else:
        side = o.get("side", "left")
        x = 120 if side == "left" else 888 - 330 - 24  # TikTok-safe right edge, room for the tilt
        tag = f'<div class="pipTag">{esc(o["tag"])}</div>' if o.get("tag") else ""
        vids.append(f'      <div id="{wid}" class="pip" style="left:{x}px"><div class="pipFrame"><video id="ovv{i}" class="clip footage" src="assets/video/ov_{i}.mp4" '
                    f'data-start="{st}" data-duration="{d}" data-media-start="0" data-track-index="1" muted '
                    f'data-color-grading="{grade_attr(o["src"])}" playsinline></video></div>{tag}</div>')
        wraps_js.append(f'    tl.set("#{wid}", {{opacity: 0}}, 0);')
        wraps_js.append(f'    tl.fromTo("#{wid}", {{opacity: 0, scale: 0.6, rotation: {-6 if side == "left" else 6}, y: 40}}, {{opacity: 1, scale: 1, rotation: {-2 if side == "left" else 2}, y: 0, duration: 0.5, ease: "back.out(1.6)"}}, {st});')
        wraps_js.append(f'    tl.to("#{wid}", {{opacity: 0, scale: 0.85, duration: 0.22, ease: "power2.in"}}, {fr(st + d - 0.22)});')

# background swap: a still backdrop under a cut-out of the speaker (assets/fx/*.webm with alpha)
for i, bs in enumerate(E.get("bgswap", [])):
    st = fr(T(bs["in"])); d = fr(bs["dur"])
    vids.append(f'      <div id="bgs{i}" class="bgswap clip" data-start="{st}" data-duration="{d}" data-track-index="1">'
                f'<img id="bgsi{i}" src="{bs["image"]}" alt=""></div>')
    vids.append(f'      <div id="bgc{i}" class="cam bgcut"><video id="bgcv{i}" class="clip" src="{bs["video"]}" data-start="{st}" data-duration="{d}" '
                f'data-media-start="0" data-track-index="1" muted playsinline></video></div>')
    wraps_js.append(f'    tl.fromTo("#bgs{i}", {{clipPath: "circle(0% at {bs.get("ox", 30)}% {bs.get("oy", 30)}%)"}}, {{clipPath: "circle(150% at {bs.get("ox", 30)}% {bs.get("oy", 30)}%)", duration: 0.45, ease: "power3.inOut"}}, {st});')
    wraps_js.append(f'    tl.fromTo("#bgsi{i}", {{scale: 1.15}}, {{scale: 1.0, duration: {d}, ease: "power1.out"}}, {st});')

cam("tailcam", "tail", "assets/video/tail.mp4", TAIL["start"], TAIL["dur"], 0, "muted", TAIL["src"], TAIL.get("z", 1.0))
wraps_js.append(f'    tl.fromTo("#tailcam", {{scale: 1.1}}, {{scale: 1.0, duration: {TAIL["dur"]}, ease: "power2.out", immediateRender: false}}, {TAIL["start"]});')

sfx, lane_end, seen_sfx = [], [], set()
for k, x in enumerate(sorted(E["sfx"], key=lambda x: T(x["at"]) - x.get("lead", 0))):
    st = fr(max(0, T(x["at"]) - x.get("lead", 0)))
    if any((x["file"], round(st * 30)) == (f, round(t * 30) + dt) for f, t in seen_sfx for dt in (-3, -2, -1, 0, 1, 2, 3)):
        continue  # the same sound within 0.1 s (a step badge on a source change): play it once
    seen_sfx.add((x["file"], st))
    lane = next((i for i, e in enumerate(lane_end) if e <= st), None)
    if lane is None:
        lane_end.append(0); lane = len(lane_end) - 1
    lane_end[lane] = st + x["dur"]
    sfx.append(f'      <audio id="sfx{k:02d}" class="clip" src="assets/sfx/{x["file"]}" data-start="{st}" data-duration="{x["dur"]}" '
               f'data-volume="{x.get("vol", 0.35)}" data-track-index="{2 + lane}"></audio>')

hosts = []
for cid, (st, d, _) in scenes.items():
    kind = "captions" if cid == "captions" else "graphics"
    lane = 11 if cid == "captions" else 10
    hosts.append(f'      <div id="{cid}" class="layer" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
                 f'data-start="{st}" data-duration="{d}" data-track-index="{lane}" data-track-kind="{kind}" data-width="{W}" data-height="{H}"></div>')

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{FONT_FACE}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #05090b; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam {{ position: absolute; inset: 0; z-index: 3; }}
      .cam.scr {{ clip-path: inset(150px 162px 90px 162px round 46px); }}
      #vo-bg {{ z-index: 1; }}
      #vo-fx {{ z-index: 19; }} #hookfx {{ z-index: 18; }} #lower3 {{ z-index: 21; }} #brand {{ z-index: 22; }}
      .cam video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .layer {{ position: absolute; inset: 0; z-index: 10; }}
      .imgCard {{ position: absolute; left: 140px; right: 220px; top: 330px; z-index: 6; }}
      .imgFrame {{ width: 100%; aspect-ratio: 3 / 2; border-radius: 30px; overflow: hidden; border: 6px solid #fff;
                   box-shadow: 0 26px 70px rgba(0,0,0,.5); background: #111; }}
      .imgFrame img {{ width: 100%; height: 100%; object-fit: cover; display: block; transform-origin: 50% 50%; }}
      .imgTag {{ margin: -30px auto 0; position: relative; width: max-content; white-space: nowrap; padding: 14px 26px; border-radius: 999px;
                 background: var(--img-tag-bg, #e8452f); color: #fff; font: 800 40px/1 "Poppins", Arial, sans-serif;
                 box-shadow: 0 12px 28px rgba(0,0,0,.35); }}
      .hookcam {{ z-index: 4; }}
      .tailcam {{ z-index: 3; }}
      .bgswap {{ position: absolute; inset: 0; z-index: 5; overflow: hidden; }}
      .bgswap img {{ width: 100%; height: 100%; object-fit: cover; display: block; transform-origin: 70% 30%; }}
      .bgcut {{ z-index: 6; }}
      #fx-fire {{ z-index: 7; }}
      .ovfull {{ z-index: 2; }}
      .pip {{ position: absolute; top: 300px; width: 330px; z-index: 5; transform-origin: 50% 0%; }}
      .pipFrame {{ position: relative; width: 330px; height: 587px; border-radius: 28px; overflow: hidden;
                  border: 6px solid #fff; box-shadow: 0 24px 60px rgba(0,0,0,.45); background: #000; }}
      .pipFrame video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .pipTag {{ margin: -22px auto 0; position: relative; width: max-content; white-space: nowrap; padding: 10px 18px; border-radius: 999px;
                background: var(--pip-tag-bg, #ffd23f); color: var(--pip-tag-ink, #1d1400); font: 800 32px/1 "Poppins", Arial, sans-serif;
                box-shadow: 0 10px 24px rgba(0,0,0,.3); }}
      #captions {{ z-index: 20; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="{FPS}" data-width="{W}" data-height="{H}">
      <!-- footage: one <video> per kept cut; wrappers carry punch-ins -->
{chr(10).join(vids)}
      <!-- motion graphics and captions -->
{chr(10).join(hosts)}
      <!-- sound effects -->
{chr(10).join(sfx)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(wraps_js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(ROOT, "index.html"), "w", encoding="utf8").write(index)

# a readable cut sheet
with open(os.path.join(ROOT, "EDIT.md"), "w", encoding="utf8") as f:
    f.write(f"# Claude di Telefon — edit sheet\n\nFilm length: {TOTAL:.2f}s ({len(segs)} cuts)\n\n")
    f.write("| # | film in | dur | source | src in | src out | note |\n|---|---|---|---|---|---|---|\n")
    for s in segs:
        f.write(f"| {s['i']} | {s['start']:.2f} | {s['dur']:.2f} | {s['src']} | {s['in']:.2f} | {s['out']:.2f} | {s.get('note','')} |\n")
print(f"built: {TOTAL:.2f}s, {len(segs)} cuts in {len(runs)} runs, {len(scenes)} scenes, {len(cap_groups)} caption groups, {len(sfx)} sfx")
