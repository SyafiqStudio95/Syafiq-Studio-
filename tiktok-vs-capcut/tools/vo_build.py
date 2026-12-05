#!/usr/bin/env python3
"""Black-and-gold voice-over layer, after the "Edit Guna Claude" look.

Runs after tools/build.py (which writes index.html, hook, captions, sfx).
Reads edit.json["vo"] and adds:
  vo-bg     dark gold backdrop over the face while a window is open (blobs, lines, dust, vignette)
  vo-caps   top captions in the windows, keywords in gold boxes (normal captions are dropped there)
  vo-fx     gold light sweep at every scene change
  brand     SYAFIQ STUDIO pill watermark
  lower3    SYAFIQ STUDIO · Video Editor lower third
  hookfx    letterbox + flash over the hook
  b-<id>    one scene per edit.json["vo"]["scenes"] entry (kinds below)
and SFX for every scene start (whoosh) and item (pop).

    python3 tools/cut.py && python3 tools/build.py && python3 tools/vo_build.py
"""
import html, json, os, re, sys

sys.argv = sys.argv[:1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build as B  # noqa: E402  (re-runs build: same timeline maths, same files)

E, fr, scene, W, H = B.E, B.fr, B.scene, B.W, B.H
T = lambda x: min(B.T(x), B.TOTAL)  # 999 = end of film
VO = E["vo"]
esc = lambda s: html.escape(s, quote=True)
GOLD = "linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%)"
WIN = [(T(a), T(b)) for a, b in VO["windows"]]
TOTAL = B.TOTAL


def in_win(t):
    return any(a - 0.2 <= t < b - 0.2 for a, b in WIN)


scenes = {}
extra_sfx = []  # (time, file, vol, dur)


def S(t, f, vol, dur):
    extra_sfx.append((fr(max(0, t)), f, vol, dur))


def emph(text):
    """*word* -> gold box span"""
    return re.sub(r"\*([^*]+)\*", r'<span class="bx">\1</span>', esc(text).replace("&#x27;", "'"))


# ------------------------------------------------------------- captions split
groups = []
for s in B.segs:
    if not s.get("cap"):
        continue
    parts = [p.strip() for p in s["cap"].split("|") if p.strip()]
    a0 = s["start"] + (s["a"] - fr(s["in"]))
    b0 = s["start"] + (s["b"] - fr(s["in"]))
    tot = sum(len(p) for p in parts)
    acc = 0
    for p in parts:
        ga = a0 + (b0 - a0) * acc / tot
        acc += len(p)
        gb = a0 + (b0 - a0) * acc / tot
        if gb <= B.HOOK_DUR + 0.05:
            continue
        groups.append([fr(max(s["start"], ga - 0.06, B.HOOK_DUR)), fr(gb), p])
for k, g in enumerate(groups):
    nxt = groups[k + 1][0] if k + 1 < len(groups) else B.AROLL_END
    g[1] = fr(min(nxt, max(g[1] + 0.12, min(nxt, g[1] + 0.35))))


def cap_scene(cid, gs, start, dur, css, cls, wcls):
    body, js = [], []
    for gi, (ga, gb, text) in enumerate(gs):
        a, b = fr(ga - start), fr(gb - start)
        if b <= a:
            continue
        spans = []
        for w in text.split(" "):
            em = "*" in w
            spans.append(f'<span class="{wcls}{" em" if em else ""}">{esc(w.replace("*", ""))}</span>')
        gid = f"{cid}-{gi}"
        inner = " ".join(spans)
        body.append(f'    <div id="{gid}" class="{cls}">' + (f'<div class="line">{inner}</div>' if cls == "grp" else inner) + "</div>")
        js.append(f'    tl.fromTo("#{gid}", {{opacity: 0}}, {{opacity: 1, duration: 0.01}}, {a});')
        js.append(f'    tl.fromTo("#{gid} .{wcls}", {{opacity: 0, y: 16, filter: "blur(6px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.17, ease: "power4.out", stagger: 0.05}}, {a});')
        js.append(f'    tl.to("#{gid}", {{opacity: 0, duration: 0.06, ease: "power2.in"}}, {fr(b - 0.1)});')
        js.append(f'    tl.set("#{gid}", {{opacity: 0, visibility: "hidden"}}, {b});')
    return scene(cid, css, "\n".join(body), "\n".join(js), dur)


face = [g for g in groups if not in_win(g[0])]
vo = [g for g in groups if in_win(g[0])]
CAP_CSS = """
    .grp { position: absolute; left: 120px; right: var(--cap-right, 200px); bottom: 690px; text-align: center; opacity: 0; }
    .line { display: inline-flex; flex-wrap: wrap; justify-content: center; align-items: baseline; column-gap: 15px;
            padding: 14px 26px 18px; border-radius: 18px; background: rgba(8,8,10,.55); border: 1.5px solid rgba(212,175,55,.35); }
    .w { display: inline-block; font: 700 56px/1.18 "Poppins", Arial, sans-serif; color: #fffaf0; text-shadow: 0 3px 18px rgba(0,0,0,.55); }
    .w.em { color: #f3d98b; }
"""
cs, ce = B.HOOK_DUR, B.AROLL_END
scenes["captions"] = (cs, fr(ce - cs), cap_scene("captions", face, cs, fr(ce - cs), CAP_CSS, "grp", "w"))
VCAP_CSS = f"""
    .vgrp {{ position: absolute; left: 120px; width: 768px; top: 300px; display: flex; flex-wrap: wrap; justify-content: center;
            align-items: center; column-gap: 14px; row-gap: 8px; opacity: 0; }}
    .vw {{ display: inline-block; font: 700 52px/1.2 "Poppins", Arial, sans-serif; color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,.35); }}
    .vw.em {{ background: {GOLD}; color: #141108; border-radius: 12px; padding: 0 14px 2px; text-shadow: none; box-shadow: 0 8px 22px rgba(0,0,0,.3); }}
"""
v0 = WIN[0][0]
scenes["vo-caps"] = (v0, fr(TOTAL - v0), cap_scene("vo-caps", vo, v0, fr(TOTAL - v0), VCAP_CSS, "vgrp", "vw"))

# ------------------------------------------------------------- vo-bg (one host per window)
dust = "".join(f'<div id="dust{i}" class="dust" style="left:{(i * 217 + 43) % 1040}px; top:{(i * 389 + 11) % 1920}px; '
               f'width:{3 + i % 6}px; height:{3 + i % 6}px; opacity:{0.25 + (i * 7 % 10) / 20:.2f}"></div>' for i in range(30))
for wi, (a, b) in enumerate(WIN):
    d = fr(b - a)
    cid = f"vo-bg{wi}"
    js = [f'    tl.fromTo("#vbroot", {{clipPath: "circle(0% at 50% 45%)"}}, {{clipPath: "circle(120% at 50% 45%)", duration: 0.6, ease: "power3.inOut"}}, 0);']
    t = 0.0
    k = 0
    while t < d:
        sg = 1 if k % 2 == 0 else -1
        step = min(9.0, d - t)
        js.append(f'    tl.to("#vb1", {{x: {160 * sg}, y: {120 * sg}, duration: {step:.2f}, ease: "sine.inOut"}}, {t:.2f});')
        js.append(f'    tl.to("#vb2", {{x: {-180 * sg}, y: {-140 * sg}, duration: {step:.2f}, ease: "sine.inOut"}}, {t:.2f});')
        t += 9.0
        k += 1
    for i in range(30):
        js.append(f'    tl.fromTo("#dust{i}", {{y: 0}}, {{y: {-(300 + i * 37 % 500) * d / 30:.0f}, duration: {d}, ease: "none"}}, 0);')
    if b < TOTAL - 0.05:
        js.append(f'    tl.to("#vbroot", {{clipPath: "circle(0% at 50% 45%)", duration: 0.45, ease: "power3.inOut"}}, {fr(d - 0.45)});')
    css = """
    #vbroot { position: absolute; inset: 0; }
    .vbg { position: absolute; inset: 0; background: radial-gradient(130% 85% at 50% 8%, #2a2215 0%, #141210 42%, #09090a 72%, #050506 100%); }
    .lines { position: absolute; inset: 0; opacity: .06;
             background: repeating-linear-gradient(115deg, rgba(212,175,55,1) 0px, rgba(212,175,55,1) 1px, transparent 1px, transparent 46px); }
    .blob { position: absolute; border-radius: 50%; background: radial-gradient(circle, rgba(212,175,55,.26) 0%, rgba(168,132,44,.10) 40%, rgba(0,0,0,0) 70%); }
    .dust { position: absolute; border-radius: 50%; background: #f3d98b; box-shadow: 0 0 10px rgba(243,217,139,.9); }
    .vig { position: absolute; inset: 0; background: radial-gradient(120% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.65) 100%); }
"""
    body = f"""    <div id="vbroot"><div class="vbg"></div><div class="lines"></div>
    <div id="vb1" class="blob" style="left:-320px; top:-260px; width:1000px; height:1000px"></div>
    <div id="vb2" class="blob" style="left:480px; top:1000px; width:900px; height:900px; opacity:.6"></div>
    {dust}<div class="vig"></div></div>"""
    scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))
    S(a - 0.13, "whoosh.mp3", 0.28, 0.57)

# ------------------------------------------------------------- brand, lower3, hookfx
bs = fr(B.HOOK_DUR)
bd = fr(TOTAL - bs)
scenes["brand"] = (bs, bd, scene("brand", """
    .brand { position: absolute; display: inline-flex; align-items: center; gap: 12px; padding: 8px 20px 8px 8px; border-radius: 999px;
             background: rgba(8,8,10,.62); border: 1.5px solid rgba(212,175,55,.45); }
    .bm { width: 46px; height: 46px; display: flex; align-items: center; justify-content: center; }
    .bm img { width: 40px; height: auto; display: block; }
    .bt2 { font: 700 28px/1 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .16em; white-space: nowrap; }
    #wm { left: 50%; top: 1372px; transform: translateX(-50%); opacity: 0; }
""", '    <div id="wm" class="brand"><span class="bm"><img src="assets/images/logo-cam.png" alt=""></span><span class="bt2">SYAFIQ STUDIO</span></div>',
    f'    tl.fromTo("#wm", {{opacity: 0, y: 12}}, {{opacity: 0.92, y: 0, duration: 0.5, ease: "power2.out"}}, 0.3);\n'
    f'    tl.to("#wm", {{opacity: 0, duration: 0.3}}, {fr(T(VO["brandOut"]) - bs)});', bd))

L3 = VO.get("lower3")
if L3:
    a = T(L3["in"])
    d = fr(L3.get("dur", 2.7))
    scenes["lower3"] = (a, d, scene("lower3", """
    .l3 { position: absolute; left: 120px; top: 300px; display: flex; align-items: center; gap: 22px; padding: 18px 34px 18px 18px;
          border-radius: 26px; background: linear-gradient(160deg, rgba(24,22,20,.92), rgba(12,12,13,.92)); border: 1.5px solid rgba(212,175,55,.55);
          box-shadow: 0 20px 60px rgba(0,0,0,.5); overflow: hidden; }
    .l3 img { width: 92px; height: auto; display: block; }
    .l3 .n { font: 800 44px/1.05 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .06em; }
    .l3 .r { font: 700 26px/1.2 "Inter", Arial, sans-serif; color: #d4af37; letter-spacing: .22em; text-transform: uppercase; margin-top: 8px; }
    .l3 .bar { position: absolute; left: 0; top: 0; bottom: 0; width: 6px; background: linear-gradient(#f3d98b, #a8842c); }
    .l3 .gl { position: absolute; top: -40px; left: -200px; width: 120px; height: 300px; transform: rotate(20deg);
              background: linear-gradient(90deg, rgba(255,240,200,0), rgba(255,240,200,.28), rgba(255,240,200,0)); }
""", f'''    <div id="l3" class="l3"><div class="bar"></div><img src="assets/images/logo-cam.png" alt="">
      <div><div class="n">SYAFIQ STUDIO</div><div class="r">{esc(L3.get("role", "Video Editor"))}</div></div><div id="l3g" class="gl"></div></div>''',
        f'''    tl.fromTo("#l3", {{opacity: 0, x: -80, clipPath: "inset(0 100% 0 0 round 26px)"}}, {{opacity: 1, x: 0, clipPath: "inset(0 0% 0 0 round 26px)", duration: 0.6, ease: "expo.out"}}, 0.05);
    tl.fromTo("#l3g", {{x: 0}}, {{x: 900, duration: 0.9, ease: "power2.inOut"}}, 0.5);
    tl.to("#l3", {{opacity: 0, x: -40, duration: 0.3, ease: "power2.in"}}, {fr(d - 0.33)});''', d))
    S(a - 0.1, "whoosh.mp3", 0.2, 0.57)

hd = fr(B.HOOK_DUR + 0.1)
flash = fr(VO.get("hookFlash", B.HOOK_DUR / 2))
scenes["hookfx"] = (0, hd, scene("hookfx", """
    #fl { position: absolute; inset: 0; background: radial-gradient(circle at 50% 45%, rgba(255,246,220,.95), rgba(243,217,139,.5) 45%, rgba(0,0,0,0) 80%); opacity: 0; }
    #bars i { position: absolute; left: 0; right: 0; height: 120px; background: #000; }
""", '    <div id="fl"></div><div id="bars"><i id="bt" style="top:0"></i><i id="bb" style="bottom:0"></i></div>',
    f'''    tl.fromTo("#fl", {{opacity: 0}}, {{opacity: 0.85, duration: 0.05, ease: "none"}}, {flash});
    tl.to("#fl", {{opacity: 0, duration: 0.35, ease: "power2.out"}}, {fr(flash + 0.05)});
    tl.fromTo("#bt", {{y: -120}}, {{y: 0, duration: 0.4, ease: "expo.out"}}, 0);
    tl.fromTo("#bb", {{y: 120}}, {{y: 0, duration: 0.4, ease: "expo.out"}}, 0);
    tl.to("#bt", {{y: -120, duration: 0.3, ease: "power2.in"}}, {fr(hd - 0.35)});
    tl.to("#bb", {{y: 120, duration: 0.3, ease: "power2.in"}}, {fr(hd - 0.35)});''', hd))

# ------------------------------------------------------------- b-scenes
BASE_CSS = f"""
    .st {{ position: absolute; left: 120px; width: 768px; top: 470px; height: 860px; }}
    .a {{ opacity: 0; }}
    .col {{ display: flex; flex-direction: column; align-items: center; gap: 22px; }}
    .pill {{ display: inline-block; padding: 12px 28px; border-radius: 999px; background: {GOLD}; color: #141108;
            font: 800 30px/1 "Poppins", Arial, sans-serif; letter-spacing: .12em; text-transform: uppercase; box-shadow: 0 12px 30px rgba(0,0,0,.30); white-space: nowrap; }}
    .big {{ font: 800 84px/1.02 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-align: center; text-shadow: 0 10px 40px rgba(0,0,0,.35); }}
    .bx {{ display: inline-block; background: {GOLD}; color: #141108; border-radius: 16px; padding: 0 16px 4px; text-shadow: none; }}
    .card {{ background: linear-gradient(160deg, #202024 0%, #141417 100%); border: 1.5px solid rgba(212,175,55,.38); border-radius: 34px;
             box-shadow: 0 30px 80px rgba(0,0,0,.38); color: #f3ead7; }}
    .chip {{ display: inline-flex; align-items: center; gap: 14px; padding: 16px 28px; border-radius: 999px; background: rgba(255,255,255,.10);
             border: 2px solid rgba(212,175,55,.5); color: #f3ead7; font: 700 36px/1 "Poppins", Arial, sans-serif; white-space: nowrap; box-shadow: 0 14px 36px rgba(0,0,0,.25); }}
    .chip.on {{ background: {GOLD}; color: #141108; border-color: #fff; }}
    .chip.bad {{ background: #6e1a22; border-color: #d04a57; color: #fff; }}
    .chip svg {{ width: 38px; height: 38px; flex: none; }}
    .lbl {{ font: 800 36px/1 "Poppins", Arial, sans-serif; color: #fff; letter-spacing: .08em; text-transform: uppercase; text-align: center; }}
    .icon {{ width: 230px; height: 230px; border-radius: 52px; overflow: hidden; background: #000; box-shadow: 0 30px 70px rgba(0,0,0,.45), 0 0 0 4px rgba(212,175,55,.6); }}
    .icon img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
    .shot {{ border-radius: 26px; overflow: hidden; border: 4px solid rgba(212,175,55,.75); box-shadow: 0 30px 80px rgba(0,0,0,.5); background: #000; }}
    .shot img {{ width: 100%; height: 100%; display: block; transform-origin: 50% 50%; }}
"""
ICON = {
    "ok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg>',
    "no": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.8l2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.3l-5.6 2.9 1.1-6.3L2.9 9.5l6.3-.9z"/></svg>',
}
POP_IN = '{opacity: 0, scale: 0.6, y: 30}, {opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.7)"}'
RISE_IN = '{opacity: 0, y: 50, filter: "blur(8px)"}, {opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}'


def chips_html(cid, items, a, js, top):
    """items: [{text, at, kind: on|bad|plain, icon}] — each pops on its spoken word."""
    out = []
    for i, it in enumerate(items):
        k = it.get("kind", "on")
        ic = ICON.get(it.get("icon", "ok" if k == "on" else "no" if k == "bad" else ""), "")
        out.append(f'<div id="{cid}-c{i}" class="chip {k} a">{ic}<span>{esc(it["text"])}</span></div>')
        t = fr(T(it["at"]) - a)
        js.append(f'    tl.fromTo("#{cid}-c{i}", {POP_IN}, {t});')
        S(T(it["at"]) - 0.1, "pop.mp3", 0.22, 0.72)
    return f'<div class="chips" style="position:absolute; left:0; right:0; top:{top}px; display:flex; flex-direction:column; align-items:center; gap:18px">{"".join(out)}</div>'


def b_scene(c):
    cid = "b-" + c["id"]
    a, b = T(c["in"]), T(c["out"])
    d = fr(b - a)
    js = [f'    tl.fromTo("#{cid}-st", {{opacity: 0, scale: 1.05, filter: "blur(12px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out"}}, 0);']
    css = BASE_CSS
    k = c["kind"]
    if k == "versus":
        # two app icons slam in, VS between, question underneath
        body = f'''      <div id="{cid}-l" class="col a" style="position:absolute; left:20px; top:120px; width:300px"><div class="icon"><img src="assets/images/icon-tiktok.png" alt=""></div><div class="lbl">{esc(c.get("left", "TikTok"))}</div></div>
      <div id="{cid}-r" class="col a" style="position:absolute; right:40px; top:120px; width:300px"><div class="icon" style="background:#fff"><img src="assets/images/icon-capcut.png" alt=""></div><div class="lbl">{esc(c.get("right", "CapCut"))}</div></div>
      <div id="{cid}-vs" class="a" style="position:absolute; left:50%; top:200px; margin-left:-70px; width:140px; height:140px; border-radius:50%; background:{GOLD}; color:#141108; font:800 60px/140px Poppins, Arial, sans-serif; text-align:center; box-shadow:0 0 0 6px rgba(20,17,8,.8), 0 20px 50px rgba(0,0,0,.5)">VS</div>
      <div id="{cid}-q" class="big a" style="position:absolute; left:0; right:20px; top:540px; font-size:64px; white-space:nowrap">{emph(c.get("question", "Mana *lebih* *baik?*"))}</div>'''
        js += [f'    tl.fromTo("#{cid}-l", {{opacity: 0, x: -200, rotation: -8}}, {{opacity: 1, x: 0, rotation: 0, duration: 0.5, ease: "back.out(1.6)"}}, {fr(T(c.get("leftAt", c["in"])) - a + 0.1)});',
               f'    tl.fromTo("#{cid}-r", {{opacity: 0, x: 200, rotation: 8}}, {{opacity: 1, x: 0, rotation: 0, duration: 0.5, ease: "back.out(1.6)"}}, {fr(T(c.get("rightAt", c["in"])) - a + 0.3)});',
               f'    tl.fromTo("#{cid}-vs", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "expo.out"}}, {fr(T(c.get("rightAt", c["in"])) - a + 0.55)});',
               f'    tl.fromTo("#{cid}-q", {RISE_IN}, {fr(T(c.get("qAt", c["in"])) - a)});']
        S(T(c.get("rightAt", c["in"])) + 0.55 - 0.04, "impact-bass-1.mp3", 0.3, 2.1)
    elif k == "shot":
        # framed screenshot + header pill + optional chips that pop on their words
        ar = c.get("aspect", "16 / 10")
        wpx = c.get("w", 768)
        body = f'''      <div id="{cid}-h" class="a" style="position:absolute; left:0; right:0; top:0; text-align:center"><span class="pill">{esc(c["pill"])}</span></div>
      <div id="{cid}-f" class="shot a" style="position:absolute; left:{(768 - wpx) // 2}px; width:{wpx}px; top:90px; aspect-ratio:{ar}"><img id="{cid}-img" src="{c["image"]}" alt="" style="object-fit:{c.get("fit", "cover")}; object-position:{c.get("pos", "50% 50%")}"></div>'''
        js += [f'    tl.fromTo("#{cid}-h", {RISE_IN}, 0.05);',
               f'    tl.fromTo("#{cid}-f", {{opacity: 0, y: 60, scale: 0.88, rotation: -2}}, {{opacity: 1, y: 0, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.5)"}}, 0.12);',
               f'    tl.fromTo("#{cid}-img", {{scale: 1.1}}, {{scale: 1.0, duration: {d}, ease: "power1.out"}}, 0);']
        if c.get("chips"):
            body += chips_html(cid, c["chips"], a, js, c.get("chipsTop", 560))
    elif k == "points":
        # header (icon + title) then a column of chips
        icon = f'<div class="icon" style="width:150px; height:150px; border-radius:36px{"; background:#fff" if "capcut" in c.get("icon", "") else ""}"><img src="{c["icon"]}" alt=""></div>' if c.get("icon") else ""
        body = f'''      <div id="{cid}-h" class="col a" style="position:absolute; left:0; right:0; top:0">{icon}<div class="big" style="font-size:64px">{emph(c["title"])}</div></div>'''
        body += chips_html(cid, c["chips"], a, js, c.get("chipsTop", 330))
        js += [f'    tl.fromTo("#{cid}-h", {RISE_IN}, 0.05);']
    elif k == "score":
        # scoreboard: rows of criteria, a winner mark per row
        rows = []
        for i, r in enumerate(c["rows"]):
            lw = r["win"] in ("left", "both")
            rw = r["win"] in ("right", "both")
            mk = lambda on: f'<div style="width:64px; height:64px; border-radius:50%; display:flex; align-items:center; justify-content:center; {"background:" + GOLD + "; color:#141108" if on else "background:rgba(255,255,255,.08); color:rgba(255,255,255,.35)"}"><div style="width:38px; height:38px">{ICON["ok"] if on else ICON["no"]}</div></div>'
            rows.append(f'<div id="{cid}-r{i}" class="card a" style="display:grid; grid-template-columns:110px 1fr 110px; align-items:center; padding:18px 10px; font:700 38px/1.1 Poppins, Arial, sans-serif; text-align:center; border-radius:24px">'
                        f'<div style="display:flex; justify-content:center">{mk(lw)}</div><div>{esc(r["text"])}</div><div style="display:flex; justify-content:center">{mk(rw)}</div></div>')
            js.append(f'    tl.fromTo("#{cid}-r{i}", {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: 0.4, ease: "expo.out"}}, {fr(T(r["at"]) - a)});')
            S(T(r["at"]) - 0.1, "pop.mp3", 0.22, 0.72)
        body = f'''      <div id="{cid}-h" class="a" style="position:absolute; left:0; right:0; top:0; display:grid; grid-template-columns:110px 1fr 110px; align-items:center">
        <div class="icon" style="width:110px; height:110px; border-radius:28px"><img src="assets/images/icon-tiktok.png" alt=""></div>
        <div style="text-align:center"><span class="pill">{esc(c.get("pill", "Perbandingan"))}</span></div>
        <div class="icon" style="width:110px; height:110px; border-radius:28px; background:#fff"><img src="assets/images/icon-capcut.png" alt=""></div></div>
      <div style="position:absolute; left:0; right:0; top:150px; display:flex; flex-direction:column; gap:16px">{"".join(rows)}</div>'''
        js += [f'    tl.fromTo("#{cid}-h", {RISE_IN}, 0.05);']
    elif k == "verdict":
        rows = "".join(f'<div id="{cid}-w{i}" class="card a" style="display:flex; align-items:center; gap:22px; padding:22px 28px; margin-top:20px">'
                       f'<div class="icon" style="width:110px; height:110px; border-radius:28px; flex:none{"; background:#fff" if "capcut" in w["icon"] else ""}"><img src="{w["icon"]}" alt=""></div>'
                       f'<div><div style="font:600 28px/1.2 Inter, Arial, sans-serif; color:#a99f8a">{esc(w["for"])}</div>'
                       f'<div style="font:800 46px/1.1 Poppins, Arial, sans-serif; color:#f3ead7; margin-top:6px">{esc(w["pick"])}</div></div></div>'
                       for i, w in enumerate(c["picks"]))
        body = f'''      <div id="{cid}-h" class="a" style="position:absolute; left:0; right:0; top:0; text-align:center"><span class="pill">{esc(c.get("pill", "Kesimpulan"))}</span></div>
      <div id="{cid}-t" class="big a" style="position:absolute; left:-20px; right:-20px; top:90px; font-size:70px">{emph(c["title"])}</div>
      <div style="position:absolute; left:0; right:0; top:{c.get("rowsTop", 330)}px">{rows}</div>'''
        js += [f'    tl.fromTo("#{cid}-h", {RISE_IN}, 0.05);', f'    tl.fromTo("#{cid}-t", {{opacity: 0, scale: 1.25, filter: "blur(12px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, {fr(T(c.get("titleAt", c["in"])) - a)});']
        for i, w in enumerate(c["picks"]):
            js.append(f'    tl.fromTo("#{cid}-w{i}", {RISE_IN}, {fr(T(w["at"]) - a)});')
            S(T(w["at"]) - 0.1, "pop.mp3", 0.24, 0.72)
        S(T(c.get("titleAt", c["in"])) - 0.04, "impact-bass-1.mp3", 0.28, 2.1)
    elif k == "cta":
        lbl = ["Follow", "Like", "Comment", "Share", "Save"]
        svg = [
            '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/>',
            '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>',
            '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
            '<path d="M14 5l7 7-7 7M21 12H9a6 6 0 0 0-6 6"/>',
            '<path d="M6 3h12v18l-6-4-6 4z"/>',
        ]
        icons = "".join(f'<div id="{cid}-i{i}" class="a" style="display:flex; flex-direction:column; align-items:center; gap:12px; width:140px">'
                        f'<div style="width:120px; height:120px; border-radius:50%; background:{GOLD}; color:#141108; display:flex; align-items:center; justify-content:center; box-shadow:0 16px 40px rgba(0,0,0,.4)">'
                        f'<svg viewBox="0 0 24 24" width="62" height="62" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{svg[i]}</svg></div>'
                        f'<div style="font:700 28px/1 Poppins, Arial, sans-serif; color:#f3ead7">{lbl[i]}</div></div>' for i in range(5))
        body = f'''      <div id="{cid}-t" class="big a" style="position:absolute; left:-20px; right:-20px; top:0; font-size:70px">{emph(c["title"])}</div>
      <div style="position:absolute; left:-40px; right:-40px; top:300px; display:flex; justify-content:center; gap:8px">{icons}</div>
      <div id="{cid}-logo" class="a" style="position:absolute; left:50%; top:560px; margin-left:-150px; width:300px"><img src="assets/images/logo-full.png" alt="" style="width:100%; display:block"></div>
      <div id="{cid}-gl" style="position:absolute; left:50%; top:560px; margin-left:-150px; width:300px; height:330px; overflow:hidden; opacity:0"><div id="{cid}-gls" style="position:absolute; top:-40px; left:-160px; width:90px; height:420px; transform:rotate(20deg); background:linear-gradient(90deg, rgba(255,244,214,0), rgba(255,244,214,.55), rgba(255,244,214,0))"></div></div>'''
        js += [f'    tl.fromTo("#{cid}-t", {RISE_IN}, {fr(T(c.get("titleAt", c["in"])) - a)});']
        for i, t in enumerate(c["iconsAt"]):
            js.append(f'    tl.fromTo("#{cid}-i{i}", {POP_IN}, {fr(T(t) - a)});')
            S(T(t) - 0.1, "pop.mp3", 0.26, 0.72)
        la = fr(T(c["logoAt"]) - a)
        js += [f'    tl.fromTo("#{cid}-logo", {{opacity: 0, scale: 0.8, filter: "blur(10px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out"}}, {la});',
               f'    tl.set("#{cid}-gl", {{opacity: 1}}, {la});',
               f'    tl.fromTo("#{cid}-gls", {{x: 0}}, {{x: 560, duration: 1.0, ease: "power2.inOut"}}, {fr(la + 0.5)});']
        S(T(c["logoAt"]) + 0.3, "sparkle.mp3", 0.22, 1.8)
    else:
        raise SystemExit(f"unknown vo scene kind {k}")
    if not c.get("hold"):
        js.append(f'    tl.to("#{cid}-st", {{opacity: 0, y: -24, filter: "blur(8px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.24)});')
    full = f'    <div id="{cid}-st" class="st">\n{body}\n    </div>'
    scenes[cid] = (a, d, scene(cid, css, full, "\n".join(js), d))
    S(a - 0.13, "whoosh.mp3", 0.2, 0.57)
    return a


starts = [b_scene(c) for c in VO["scenes"]]

# light sweep on every scene change inside the windows
sw_js = []
for t in sorted(set([w[0] for w in WIN] + starts)):
    st = fr(t - v0)
    if st < 0:
        continue
    sw_js.append(f'    tl.fromTo("#sw", {{x: -1500, opacity: 1}}, {{x: 1500, opacity: 1, duration: 0.55, ease: "power2.inOut", immediateRender: false}}, {st});')
    sw_js.append(f'    tl.set("#sw", {{opacity: 0}}, {fr(st + 0.56)});')
scenes["vo-fx"] = (v0, fr(TOTAL - v0), scene("vo-fx", """
    #sw { position: absolute; top: -400px; left: 240px; width: 600px; height: 2700px; opacity: 0;
          background: linear-gradient(90deg, rgba(243,217,139,0) 0%, rgba(243,217,139,.10) 40%, rgba(255,244,214,.32) 50%, rgba(243,217,139,.10) 60%, rgba(243,217,139,0) 100%);
          rotate: 16deg; }
""", '    <div id="sw"></div>', "\n".join(sw_js), fr(TOTAL - v0)))

# ------------------------------------------------------------- write + patch index.html
Z = {"vo-bg": 8, "b-": 12, "vo-caps": 21, "brand": 22, "vo-fx": 19, "hookfx": 18, "lower3": 21, "captions": 20}
for cid, (_, _, txt) in scenes.items():
    open(os.path.join(ROOT, "compositions", f"{cid}.html"), "w", encoding="utf8").write(txt)
idx = open(os.path.join(ROOT, "index.html"), encoding="utf8").read()
idx = re.sub(r'      <div id="captions" class="layer"[^\n]*\n', "", idx)
hosts, css = [], []
for cid, (st, d, _) in scenes.items():
    kind = "captions" if "caps" in cid or cid == "captions" else "graphics"
    hosts.append(f'      <div id="{cid}" class="layer" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
                 f'data-start="{st}" data-duration="{d}" data-track-index="{11 if kind == "captions" else 10}" data-track-kind="{kind}" data-width="{W}" data-height="{H}"></div>')
    z = next((v for k, v in Z.items() if cid.startswith(k)), 10)
    css.append(f"      #{cid} {{ z-index: {z}; }}")
idx = idx.replace("      <!-- sound effects -->", "\n".join(hosts) + "\n      <!-- sound effects -->", 1)
idx = idx.replace("      #captions { z-index: 20; }", "\n".join(css), 1)
sfx = [f'      <audio id="vsfx{k:02d}" class="clip" src="assets/sfx/{f}" data-start="{t}" data-duration="{du}" data-volume="{v}" data-track-index="{6 + k % 3}"></audio>'
       for k, (t, f, v, du) in enumerate(sorted(set(extra_sfx))) if t < TOTAL - 0.1]
idx = idx.replace("    </div>\n    <script>", "\n".join(sfx) + "\n    </div>\n    <script>", 1)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf8").write(idx)
print(f"vo layer: {len(WIN)} windows, {len(VO['scenes'])} scenes, {len(vo)} top captions, {len(face)} face captions, {len(sfx)} sfx")
