"""Reference-style cards for the Claude Pro video (top-zone UI panels, numbered labels, header).

Every card lives in the top zone (y 290-720), over the wall and forehead, so the face's eyes,
the mouth and the captions (y ~1100-1248) stay clear. build.py imports `register(ns)`.
Times use the same T() / fr() / esc() / scene() helpers as build.py.
"""

PANEL_CSS = """
    .panel { position: absolute; left: 120px; right: 192px; top: 300px; border-radius: 28px; padding: 22px 28px 24px;
             background: rgba(22,22,22,.86); border: 1px solid rgba(255,255,255,.14);
             box-shadow: 0 26px 70px rgba(0,0,0,.45); color: #fff; font-family: var(--sans); }
    .phead { display: flex; align-items: center; gap: 14px; font: 700 30px/1 var(--sans); color: rgba(255,255,255,.75); }
    .spark { width: 38px; height: 38px; color: var(--claude); }
    .pk { font: 800 30px/1 var(--sans); letter-spacing: .2em; color: var(--gold); text-transform: uppercase; }
"""

SPARK = ('<svg class="spark" viewBox="0 0 24 24"><g stroke="currentColor" stroke-width="2.6" stroke-linecap="round">'
         '<path d="M12 2.5v19"/><path d="M2.5 12h19"/><path d="M5.3 5.3l13.4 13.4"/><path d="M18.7 5.3L5.3 18.7"/></g></svg>')


def typed(txt):
    """Typed text, one span per character, grouped per word so lines only break between words."""
    words = txt.split(" ")
    out = []
    for i, w in enumerate(words):
        sp = "".join(f'<span class="tc">{__import__("html").escape(ch)}</span>' for ch in w)
        if i < len(words) - 1:
            sp += '<span class="tc">&nbsp;</span>'
        out.append(f'<span class="wd">{sp}</span>')
    return "".join(out)


def register(ns):
    T, fr, esc, scene, scenes = ns["T"], ns["fr"], ns["esc"], ns["scene"], ns["scenes"]

    def win(c, end=None):
        a = T(c["in"])
        b = T(c["out"]) if "out" in c else end
        return a, fr(b - a)

    def rel(x, a):
        return fr(max(0.0, T(x) - a))

    def pop_in(sel, t=0.0):
        return f'    tl.fromTo("{sel}", {{opacity: 0, y: -30, scale: 0.92, filter: "blur(8px)"}}, {{opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, {t});'

    def pop_out(sel, d):
        return f'    tl.to("{sel}", {{opacity: 0, y: -20, filter: "blur(10px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.24)});'

    # ------------------------------------------------------------ 01/03 label
    def label(cid, c):
        a, d = win(c)
        body = f"""    <div id="{cid}-w" class="lab">
      <div id="{cid}-n" class="num">{esc(c["num"])}</div>
      <div id="{cid}-t" class="big">{"".join(f'<span class="ch">{esc(ch) if ch != " " else "&nbsp;"}</span>' for ch in c["text"])}</div>
      {f'<div id="{cid}-s" class="ls">{esc(c["sub"])}</div>' if c.get("sub") else ""}
    </div>"""
        css = """
    .lab { position: absolute; left: 120px; right: 192px; top: 300px; text-align: center; }
    .num { display: inline-block; padding: 10px 22px; border-radius: 999px; background: rgba(20,20,20,.8); font: 800 40px/1 var(--sans); color: #fff; letter-spacing: .04em; }
    .big { font: 800 126px/1 var(--sans); color: var(--gold); letter-spacing: -.03em; margin-top: 10px;
           text-shadow: 0 4px 0 rgba(0,0,0,.3), 0 10px 40px rgba(0,0,0,.6); white-space: nowrap; }
    .big .ch { display: inline-block; }
    .ls { display: inline-block; padding: 8px 20px; border-radius: 14px; background: rgba(20,20,20,.7); font: 700 42px/1.1 var(--sans); color: #fff; margin-top: 12px; }
"""
        js = [f'    tl.fromTo("#{cid}-n", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, 0);',
              f'    tl.fromTo("#{cid}-t .ch", {{opacity: 0, y: 50, scale: 0.6}}, {{opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "back.out(2)", stagger: 0.03}}, 0.08);']
        if c.get("sub"):
            js.append(f'    tl.fromTo("#{cid}-s", {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.3, ease: "power3.out"}}, 0.45);')
        js.append(pop_out(f"#{cid}-w", d))
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ chat UI with a typed prompt
    def chat(cid, c):
        a, d = win(c)
        txt = c["prompt"]
        chars = typed(txt)
        reply = c.get("reply", "")
        body = f"""    <div id="{cid}-p" class="panel">
      <div class="phead">{SPARK}<span>{esc(c.get("name", "Claude"))}</span><span class="tagpro">{esc(c.get("badge", "Pro"))}</span></div>
      <div class="box"><span class="typed">{chars}</span><span id="{cid}-cur" class="cur"></span>
        <div id="{cid}-send" class="send"><svg viewBox="0 0 24 24" width="34" height="34"><path d="M12 19V5M6 11l6-6 6 6" stroke="#fff" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
      {f'<div id="{cid}-r" class="reply">{SPARK}<span>{esc(reply)}</span></div>' if reply else ""}
    </div>"""
        css = PANEL_CSS + """
    .tagpro { margin-left: auto; font: 800 28px/1 var(--sans); color: #1d1400; background: var(--gold); padding: 8px 14px; border-radius: 999px; }
    .box { position: relative; margin-top: 16px; min-height: 96px; padding: 20px 100px 20px 24px; border-radius: 22px;
           background: #2c2c2c; border: 1px solid rgba(255,255,255,.12); font: 600 38px/1.25 var(--sans); color: #fff; }
    .wd { display: inline-block; white-space: nowrap; }
    .tc { display: inline-block; opacity: 0; }
    .cur { display: inline-block; width: 4px; height: 44px; background: var(--claude); vertical-align: -8px; margin-left: 4px; }
    .send { position: absolute; right: 18px; bottom: 16px; width: 60px; height: 60px; border-radius: 18px; background: var(--claude);
            display: flex; align-items: center; justify-content: center; }
    .reply { display: flex; gap: 14px; align-items: center; margin-top: 16px; font: 700 36px/1.2 var(--sans); color: #fff; opacity: 0; }
    .reply .spark { flex: none; }
"""
        tt = c.get("typeDur", min(1.4, d * 0.45))
        js = [pop_in(f"#{cid}-p"),
              f'    tl.to("#{cid}-p .tc", {{opacity: 1, duration: 0.01, stagger: {tt / max(1, len(txt)):.4f}}}, 0.3);',
              f'    tl.fromTo("#{cid}-cur", {{opacity: 1}}, {{opacity: 0, duration: 0.2, repeat: {int(d / 0.4)}, yoyo: true, ease: "none"}}, 0.3);',
              f'    tl.fromTo("#{cid}-send", {{scale: 1}}, {{scale: 1.18, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out"}}, {fr(0.35 + tt)});']
        if reply:
            js.append(f'    tl.fromTo("#{cid}-r", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.35, ease: "expo.out"}}, {rel(c["replyAt"], a) if c.get("replyAt") else fr(0.6 + tt)});')
        js.append(pop_out(f"#{cid}-p", d))
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ checklist
    def checklist(cid, c):
        a, d = win(c)
        rows, js = [], [pop_in(f"#{cid}-p")]
        for i, it in enumerate(c["items"]):
            rows.append(f'      <div id="{cid}-i{i}" class="row"><div class="ck"><svg viewBox="0 0 24 24" width="34" height="34"><path id="{cid}-m{i}" d="M5 12.5l4.5 4.5L19 7.5" stroke="#1d1400" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><span>{esc(it["label"])}</span></div>')
            t = rel(it["at"], a)
            js.append(f'    tl.fromTo("#{cid}-i{i}", {{opacity: .35}}, {{opacity: 1, duration: 0.2, ease: "power2.out"}}, {t});')
            js.append(f'    tl.fromTo("#{cid}-i{i} .ck", {{scale: 0.4, backgroundColor: "rgba(255,255,255,0)"}}, {{scale: 1, backgroundColor: "#ffe066", duration: 0.35, ease: "back.out(2.4)"}}, {t});')
            js.append(f'    tl.fromTo("#{cid}-m{i}", {{opacity: 0}}, {{opacity: 1, duration: 0.15}}, {fr(t + 0.08)});')
        body = f"""    <div id="{cid}-p" class="panel">
      <div class="pk">{esc(c["head"])}</div>
      <div class="rows">
{chr(10).join(rows)}
      </div>
    </div>"""
        css = PANEL_CSS + """
    .rows { display: grid; grid-template-columns: 1fr 1fr; gap: 18px 20px; margin-top: 18px; }
    .row { display: flex; align-items: center; gap: 16px; font: 700 42px/1 var(--sans); color: #fff; opacity: .35; white-space: nowrap; }
    .ck { flex: none; width: 50px; height: 50px; border-radius: 16px; border: 3px solid var(--gold); display: flex; align-items: center; justify-content: center; }
"""
        js.append(pop_out(f"#{cid}-p", d))
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ chips wall (video types)
    def chips(cid, c):
        a, d = win(c)
        items, js = [], [f'    tl.fromTo("#{cid}-h", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.35, ease: "expo.out"}}, 0);']
        for i, it in enumerate(c["items"]):
            rot = [-4, 3, -2, 4, -3, 2][i % 6]
            items.append(f'      <div id="{cid}-c{i}" class="chip{" hi" if it.get("hi") else ""}" style="transform: rotate({rot}deg)">{esc(it["label"])}</div>')
            js.append(f'    tl.fromTo("#{cid}-c{i}", {{opacity: 0, scale: 0.3, y: 40}}, {{opacity: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(2.2)"}}, {rel(it["at"], a)});')
        body = f"""    <div id="{cid}-w" class="wall">
      <div id="{cid}-h" class="pk">{esc(c["head"])}</div>
      <div class="chips">
{chr(10).join(items)}
      </div>
    </div>"""
        css = PANEL_CSS + """
    .wall { position: absolute; left: 120px; right: 192px; top: 300px; text-align: center; }
    .wall .pk { text-shadow: 0 2px 14px rgba(0,0,0,.7); }
    .chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 18px 16px; margin-top: 24px; }
    .chip { padding: 18px 30px; border-radius: 999px; background: rgba(22,22,22,.88); border: 2px solid rgba(255,255,255,.2);
            color: #fff; font: 800 44px/1 var(--sans); box-shadow: 0 14px 34px rgba(0,0,0,.4); }
    .chip.hi { background: var(--gold); color: #1d1400; border-color: var(--gold); }
"""
        js.append(pop_out(f"#{cid}-w", d))
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ connect two apps
    def connect(cid, c):
        a, d = win(c)
        L, R = c["left"], c["right"]
        body = f"""    <div id="{cid}-p" class="panel">
      <div class="pk">{esc(c["head"])}</div>
      <div class="link">
        <div id="{cid}-l" class="app"><div class="ico l">{SPARK}</div><span>{esc(L)}</span></div>
        <div class="wire"><div id="{cid}-f" class="fill"></div></div>
        <div id="{cid}-r" class="app"><div class="ico r"><svg viewBox="0 0 48 48" width="60" height="60"><rect x="5" y="5" width="20" height="20" rx="4" fill="#ffe066"/><circle cx="33" cy="33" r="11" fill="#ff7a59"/><path d="M28 6l14 0-7 13z" fill="#7dd3fc"/></svg></div><span>{esc(R)}</span></div>
      </div>
      <div id="{cid}-ok" class="ok">✓ {esc(c.get("ok", "Connected"))}</div>
    </div>"""
        css = PANEL_CSS + """
    .link { display: flex; align-items: center; justify-content: space-between; margin-top: 14px; }
    .app { display: flex; flex-direction: column; align-items: center; gap: 12px; font: 800 36px/1 var(--sans); color: #fff; }
    .ico { width: 100px; height: 100px; border-radius: 28px; display: flex; align-items: center; justify-content: center;
           font: 800 60px/1 var(--sans); color: #fff; box-shadow: 0 14px 30px rgba(0,0,0,.4); }
    .ico.l { background: #f4ede4; } .ico.l .spark { width: 60px; height: 60px; }
    .ico.r { background: #2b2b2b; border: 2px solid rgba(255,255,255,.18); }
    .wire { position: relative; flex: 1; height: 8px; margin: 0 26px 46px; border-radius: 4px; background: rgba(255,255,255,.16); }
    .fill { position: absolute; inset: 0; border-radius: 4px; background: var(--gold); transform-origin: 0 50%; transform: scaleX(0); }
    .pulse { position: absolute; top: -9px; left: 0; width: 26px; height: 26px; border-radius: 50%; background: var(--gold);
             box-shadow: 0 0 24px var(--gold); opacity: 0; }
    .ok { position: absolute; right: 28px; top: 22px; font: 800 30px/1 var(--sans); color: #7dff9a; opacity: 0; }
"""
        tc = rel(c["at"], a) if c.get("at") else 0.5
        js = [pop_in(f"#{cid}-p"),
              f'    tl.fromTo("#{cid}-l", {{scale: 0.5, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)"}}, 0.1);',
              f'    tl.fromTo("#{cid}-r", {{scale: 0.5, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)"}}, {fr(tc)});',
              f'    tl.to("#{cid}-f", {{scaleX: 1, duration: 0.5, ease: "power2.inOut"}}, {fr(tc + 0.2)});',
              f'    tl.fromTo("#{cid}-ok", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, {fr(tc + 0.72)});',
              pop_out(f"#{cid}-p", d)]
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ bar comparison (chart grow)
    def bars(cid, c):
        a, d = win(c)
        rows, js = [], [pop_in(f"#{cid}-p")]
        for i, r in enumerate(c["rows"]):
            rows.append(f'      <div class="br"><div class="bl">{esc(r["label"])}</div><div class="track"><div id="{cid}-b{i}" class="bar{" good" if r.get("good") else ""}"></div></div><div id="{cid}-v{i}" class="bv{" good" if r.get("good") else ""}">{esc(r["value"])}</div></div>')
            t = rel(r["at"], a)
            js.append(f'    tl.fromTo("#{cid}-b{i}", {{scaleX: 0}}, {{scaleX: {r["w"]}, duration: 0.6, ease: "expo.out"}}, {t});')
            js.append(f'    tl.fromTo("#{cid}-v{i}", {{opacity: 0, x: 20}}, {{opacity: 1, x: 0, duration: 0.3, ease: "expo.out"}}, {fr(t + 0.25)});')
        foot = ""
        if c.get("foot"):
            foot = f'      <div id="{cid}-ft" class="foot">{esc(c["foot"])}</div>'
            js.append(f'    tl.fromTo("#{cid}-ft", {{opacity: 0, scale: 1.3, filter: "blur(8px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out"}}, {rel(c["footAt"], a)});')
        body = f"""    <div id="{cid}-p" class="panel">
      <div class="pk">{esc(c["head"])}</div>
{chr(10).join(rows)}
{foot}
    </div>"""
        css = PANEL_CSS + """
    .br { position: relative; margin-top: 16px; }
    .bl { font: 700 30px/1 var(--sans); color: rgba(255,255,255,.8); margin-bottom: 10px; line-height: 44px; }
    .track { height: 34px; border-radius: 14px; background: rgba(255,255,255,.08); overflow: hidden; }
    .bar { height: 100%; border-radius: 14px; background: linear-gradient(90deg, #ff7a59, #ff4d4d); transform-origin: 0 50%; transform: scaleX(0); }
    .bar.good { background: linear-gradient(90deg, var(--gold-deep), var(--gold)); }
    .bv { position: absolute; right: 0; top: 0; font: 800 44px/44px var(--sans); color: #ff8a70; }
    .bv.good { color: var(--gold); }
    .foot { margin-top: 18px; text-align: center; font: 800 46px/1 var(--sans); color: #1d1400; background: var(--gold);
            border-radius: 16px; padding: 14px 10px; }
"""
        js.append(pop_out(f"#{cid}-p", d))
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ verdict stamp
    def verdict(cid, c):
        a, d = win(c)
        body = f"""    <div id="{cid}-w" class="ver">
      <div id="{cid}-q" class="q">{esc(c["question"])}</div>
      <div id="{cid}-s" class="stamp">{esc(c["stamp"])}</div>
      <div id="{cid}-why" class="why">{esc(c["why"])}</div>
    </div>"""
        css = """
    .ver { position: absolute; left: 120px; right: 192px; top: 300px; text-align: center; }
    .q { font: 800 50px/1.1 var(--sans); color: #fff; text-shadow: 0 3px 18px rgba(0,0,0,.7); }
    .stamp { display: inline-block; margin-top: 18px; padding: 14px 40px 18px; border: 8px solid var(--gold); border-radius: 22px;
             font: 800 112px/1 var(--sans); color: var(--gold); letter-spacing: -.02em; background: rgba(20,20,20,.55);
             box-shadow: 0 18px 50px rgba(0,0,0,.4); transform: rotate(-4deg); }
    .why { margin-top: 20px; font: 700 40px/1.15 var(--sans); color: #fff; text-shadow: 0 3px 18px rgba(0,0,0,.75); }
"""
        st = rel(c["stampAt"], a) if c.get("stampAt") else 0.35
        js = [f'    tl.fromTo("#{cid}-q", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, 0);',
              f'    tl.fromTo("#{cid}-s", {{opacity: 0, scale: 2.2, rotation: -14}}, {{opacity: 1, scale: 1, rotation: -4, duration: 0.32, ease: "power4.in"}}, {fr(max(0, st - 0.3))});',
              f'    tl.fromTo("#{cid}-why", {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.3, ease: "power3.out"}}, {fr(st + 0.25)});',
              pop_out(f"#{cid}-w", d)]
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ comment box CTA (runs to the end)
    def comment(cid, c):
        a = T(c["in"])
        d = fr(ns["TOTAL"] - a)
        txt = c["typed"]
        chars = typed(txt)
        body = f"""    <div id="{cid}-p" class="panel">
      <div class="pk">{esc(c["head"])}</div>
      <div class="cm"><div class="av">{esc(c.get("avatar", "A"))}</div>
        <div class="cb"><div class="cn">{esc(c.get("who", "anda"))}</div><div class="ct">{chars}<span id="{cid}-cur" class="cur"></span></div></div>
        <div id="{cid}-hrt" class="hrt"><svg viewBox="0 0 24 24" width="44" height="44"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.6 1.2 5.3 3.1 1.7-1.9 3.2-3.1 5.3-3.1 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z" fill="currentColor"/></svg></div>
      </div>
      <div id="{cid}-btn" class="cbtn">{esc(c["button"])}</div>
    </div>"""
        css = PANEL_CSS + """
    .cm { display: flex; gap: 18px; align-items: flex-start; margin-top: 16px; }
    .av { flex: none; width: 76px; height: 76px; border-radius: 50%; background: var(--claude); color: #fff; font: 800 38px/76px var(--sans); text-align: center; }
    .cb { flex: 1; }
    .cn { font: 700 28px/1 var(--sans); color: rgba(255,255,255,.6); }
    .ct { margin-top: 8px; font: 700 40px/1.25 var(--sans); color: #fff; min-height: 50px; }
    .wd { display: inline-block; white-space: nowrap; }
    .tc { display: inline-block; opacity: 0; }
    .cur { display: inline-block; width: 4px; height: 42px; background: var(--gold); vertical-align: -6px; margin-left: 4px; }
    .hrt { flex: none; color: rgba(255,255,255,.4); margin-top: 20px; }
    .cbtn { margin-top: 16px; text-align: center; padding: 18px; border-radius: 999px; background: var(--gold); color: #1d1400; font: 800 42px/1 var(--sans); }
"""
        tt = 1.8
        hb = rel(c["heartAt"], a)
        js = [pop_in(f"#{cid}-p"),
              f'    tl.to("#{cid}-p .tc", {{opacity: 1, duration: 0.01, stagger: {tt / max(1, len(txt)):.4f}}}, 0.4);',
              f'    tl.fromTo("#{cid}-cur", {{opacity: 1}}, {{opacity: 0, duration: 0.2, repeat: {int(d / 0.4)}, yoyo: true, ease: "none"}}, 0.4);',
              f'    tl.fromTo("#{cid}-btn", {{opacity: 0, y: 30, scale: 0.85}}, {{opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.8)"}}, {rel(c["buttonAt"], a)});',
              f'    tl.to("#{cid}-hrt", {{color: "#ff4d6d", scale: 1.35, duration: 0.18, ease: "power2.out"}}, {hb});',
              f'    tl.to("#{cid}-hrt", {{scale: 1, duration: 0.3, ease: "power2.inOut"}}, {fr(hb + 0.22)});']
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    # ------------------------------------------------------------ fan of thumbnails (mid frame, under the top card)
    def gallery(cid, c):
        a, d = win(c)
        its = c["items"]; n = len(its)
        W = c.get("w", 260); H = round(W * 16 / 9)
        span = 888 - 120 - W
        cards, js = [], []
        for i, it in enumerate(its):
            x = 120 + (span * i / max(1, n - 1) if n > 1 else span / 2)
            rot = (i - (n - 1) / 2) * c.get("spread", 6)
            yy = abs(i - (n - 1) / 2) * 18
            cards.append(f'      <div id="{cid}-g{i}" class="gc" style="left:{x:.0f}px; top:{c.get("y", 600) + yy:.0f}px; width:{W}px; height:{H}px; transform: rotate({rot:.1f}deg); z-index:{i + 1}">'
                         f'<img src="{it["image"]}" alt="">{f"<div class=gn>{esc(it[chr(110)])}</div>" if it.get("n") else ""}</div>')
            t = rel(it["at"], a)
            js.append(f'    tl.fromTo("#{cid}-g{i}", {{opacity: 0, y: 160, scale: 0.6}}, {{opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.7)"}}, {t});')
        js.append(f'    tl.to("#{cid}-w .gc", {{opacity: 0, y: 80, duration: 0.22, ease: "power2.in", stagger: 0.03}}, {fr(d - 0.3)});')
        body = f"""    <div id="{cid}-w" class="gal">
{chr(10).join(cards)}
    </div>"""
        css = """
    .gal { position: absolute; inset: 0; }
    .gc { position: absolute; border-radius: 22px; overflow: hidden; border: 5px solid #fff; background: #111;
          box-shadow: 0 24px 60px rgba(0,0,0,.55); transform-origin: 50% 100%; }
    .gc img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .gn { position: absolute; left: 12px; top: 12px; width: 56px; height: 56px; border-radius: 50%; background: var(--gold);
          color: #1d1400; font: 800 34px/56px var(--sans); text-align: center; box-shadow: 0 6px 16px rgba(0,0,0,.4); }
"""
        scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js), d))

    return {"gallery": gallery, "label": label, "chat": chat, "checklist": checklist, "chips": chips, "connect": connect,
            "bars": bars, "verdict": verdict, "comment": comment}


def header(ns, h, cards):
    """Persistent top title (like the reference's '17 video effects / claude can create'),
    hidden while any top-zone card is on screen."""
    T, fr, esc, scene, scenes = ns["T"], ns["fr"], ns["esc"], ns["scene"], ns["scenes"]
    a = T(h["in"])
    b = T(h["out"]) if "out" in h else ns["TOTAL"]
    d = fr(b - a)
    body = f"""    <div id="hdr" class="hdr">
      <div id="hdr-t" class="ht">{esc(h["title"])}</div>
      <div id="hdr-s" class="hs">{esc(h["sub"])}</div>
    </div>"""
    css = """
    .hdr { position: absolute; left: 120px; right: 192px; top: 330px; text-align: center; }
    .ht { font: 800 70px/1 var(--sans); color: var(--gold); letter-spacing: -.02em; text-shadow: 0 3px 0 rgba(0,0,0,.3), 0 6px 28px rgba(0,0,0,.6); }
    .hs { font: 700 44px/1 var(--sans); color: #fff; margin-top: 6px; text-shadow: 0 3px 18px rgba(0,0,0,.7); }
"""
    js = [f'    tl.fromTo("#hdr-t", {{opacity: 0, y: -24, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out"}}, 0);',
          f'    tl.fromTo("#hdr-s", {{opacity: 0, y: -14}}, {{opacity: 1, y: 0, duration: 0.35, ease: "expo.out"}}, 0.12);']
    # merge card windows, hide header during them
    wins = []
    for c in cards:
        ca = T(c["in"]) - a
        cb = (T(c["out"]) if "out" in c else ns["TOTAL"]) - a
        if cb <= 0 or ca >= d:
            continue
        if wins and ca <= wins[-1][1] + 0.6:
            wins[-1][1] = max(wins[-1][1], cb)
        else:
            wins.append([ca, cb])
    for ca, cb in wins:
        js.append(f'    tl.to("#hdr", {{opacity: 0, y: -16, duration: 0.18, ease: "power2.in"}}, {fr(max(0, ca - 0.18))});')
        if cb < d - 0.3:
            js.append(f'    tl.to("#hdr", {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, {fr(cb + 0.02)});')
    scenes["header"] = (a, d, scene("header", css, body, "\n".join(js), d))
