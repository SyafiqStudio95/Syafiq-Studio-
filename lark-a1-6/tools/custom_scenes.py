# Hand-made infographic scenes in the "Edit Guna Claude" reference style:
# full-screen dark-gold voice-over background, gold number tiles, chips (good = gold, bad = red),
# product shot cards, back.out pops. Exec'd by build.py (shares its globals: E, T, fr, esc, scene, scenes).
# Cards live in edit.json "bcards": {"id", "kind", "in", "out", ...}.

BG_CSS = """
    .vbg { position: absolute; inset: 0; background: radial-gradient(130% 85% at 50% 8%, #2a2215 0%, #141210 42%, #09090a 72%, #050506 100%); }
    .lines { position: absolute; inset: 0; opacity: .06;
             background: repeating-linear-gradient(115deg, rgba(212,175,55,1) 0px, rgba(212,175,55,1) 1px, transparent 1px, transparent 46px); }
    .blob { position: absolute; border-radius: 50%; background: radial-gradient(circle, rgba(212,175,55,.26) 0%, rgba(168,132,44,.10) 40%, rgba(0,0,0,0) 70%); }
    .dust { position: absolute; border-radius: 50%; background: #f3d98b; box-shadow: 0 0 10px rgba(243,217,139,.9); }
    .vig { position: absolute; inset: 0; background: radial-gradient(120% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.65) 100%); }
    .st { position: absolute; left: 120px; width: 768px; top: 300px; height: 740px; }
    .a { opacity: 0; }
    .row { display: flex; justify-content: center; align-items: center; gap: 22px; }
    .col { display: flex; flex-direction: column; align-items: center; gap: 22px; }
    .pill { display: inline-block; padding: 12px 28px; border-radius: 999px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108;
            font: 800 30px/1 "Poppins", Arial, sans-serif; letter-spacing: .12em; text-transform: uppercase; box-shadow: 0 12px 30px rgba(0,0,0,.30); white-space: nowrap; }
    .pill.bad { background: #c8283a; color: #fff; }
    .big { font: 800 92px/1.0 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-align: center;
           letter-spacing: -.01em; text-shadow: 0 10px 40px rgba(0,0,0,.35); }
    .big .bx { display: inline-block; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-radius: 16px; padding: 0 16px 4px; }
    .big .rx { display: inline-block; background: #c8283a; color: #fff; border-radius: 16px; padding: 0 16px 4px; }
    .chip { display: inline-flex; align-items: center; gap: 14px; padding: 16px 28px; border-radius: 999px;
            background: rgba(255,255,255,.12); border: 2px solid rgba(212,175,55,.5); color: #f3ead7;
            font: 700 36px/1 "Poppins", Arial, sans-serif; white-space: nowrap; box-shadow: 0 14px 36px rgba(0,0,0,.25); }
    .chip.on { background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-color: #fff; }
    .chip.bad { background: #8e1f2a; border-color: #d04a57; color: #fff; }
    .chip svg { width: 38px; height: 38px; flex: none; }
    .shot { border-radius: 30px; overflow: hidden; border: 5px solid rgba(255,255,255,.9); box-shadow: 0 30px 80px rgba(0,0,0,.45); background: #fff; }
    .shot img { width: 100%; height: 100%; object-fit: cover; display: block; transform-origin: 50% 50%; }
    .num { display: inline-flex; align-items: center; justify-content: center; width: 120px; height: 120px; border-radius: 30px; flex: none;
           background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; font: 800 84px/1 "Poppins", Arial, sans-serif; box-shadow: 0 20px 50px rgba(0,0,0,.35); }
    .ttl { font: 800 62px/1.02 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-shadow: 0 8px 30px rgba(0,0,0,.35); }
    .stat { font: 800 104px/1 "Poppins", Arial, sans-serif; color: #f3d98b; letter-spacing: -.02em; text-align: center; text-shadow: 0 10px 40px rgba(0,0,0,.45); }
    .lbl { font: 600 40px/1.25 "Inter", Arial, sans-serif; color: #f3ead7; text-align: center; }
"""

ICON = {
    "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    "ok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg>',
    "mic": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
    "cart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4h2l2.4 11h10.2L20 8H6.2"/><circle cx="9" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/></svg>',
}


def _bg(cid):
    dust = []
    for k in range(26):  # deterministic scatter
        x = (k * 397 + 113) % 1060
        y = (k * 733 + 41) % 1900
        s = 3 + (k * 7) % 6
        o = 0.25 + ((k * 13) % 50) / 100
        dust.append(f'<div id="{cid}-d{k}" class="dust" style="left:{x}px; top:{y}px; width:{s}px; height:{s}px; opacity:{o:.2f}"></div>')
    return (f'    <div id="{cid}-bg">\n      <div class="vbg"></div><div class="lines"></div>\n'
            f'      <div id="{cid}-b1" class="blob" style="left:-320px; top:-260px; width:1000px; height:1000px"></div>\n'
            f'      <div id="{cid}-b2" class="blob" style="left:480px; top:1000px; width:900px; height:900px; opacity:.6"></div>\n'
            f'      {"".join(dust)}\n      <div class="vig"></div>\n    </div>')


def _bg_js(cid, d, full=True):
    js = []
    if full:
        js.append(f'    tl.fromTo("#{cid}-bg", {{opacity: 0}}, {{opacity: 1, duration: 0.25, ease: "power2.out"}}, 0);')
        js.append(f'    tl.to("#{cid}-bg", {{opacity: 0, duration: 0.22, ease: "power2.in"}}, {fr(d - 0.22)});')
    js.append(f'    tl.fromTo("#{cid}-b1", {{x: 0, y: 0}}, {{x: 120, y: 90, duration: {d}, ease: "sine.inOut"}}, 0);')
    js.append(f'    tl.fromTo("#{cid}-b2", {{x: 0, y: 0}}, {{x: -140, y: -100, duration: {d}, ease: "sine.inOut"}}, 0);')
    js.append(f'    tl.fromTo("#{cid}-bg .dust", {{y: 0}}, {{y: -120, duration: {d}, ease: "none", stagger: 0.0}}, 0);')
    return js


def _pop(sel, t, kind="pop"):
    if kind == "pop":
        return f'    tl.fromTo("{sel}", {{opacity: 0, scale: 0.6, y: 30}}, {{opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.7)"}}, {fr(t)});'
    if kind == "rise":
        return f'    tl.fromTo("{sel}", {{opacity: 0, y: 50, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, {fr(t)});'
    if kind == "slam":
        return f'    tl.fromTo("{sel}", {{opacity: 0, scale: 1.5, y: 30}}, {{opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.7)"}}, {fr(t)});'
    raise ValueError(kind)


def _rel(c, key, a, default):
    """A beat inside the card: film/source anchor -> seconds from the card's start."""
    v = c.get(key)
    return default if v is None else max(0.0, fr(T(v) - a))


def _register(cid, a, d, body, css, js):
    js_all = js + [f'    tl.to("#{cid}-st", {{opacity: 0, y: -24, filter: "blur(8px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.24)});']
    scenes[cid] = (a, d, scene(cid, BG_CSS + css, body, "\n".join(js_all), d))


def b_list(cid, c):
    """Kicker pill, big headline, then chips popping one by one (bad = red X, good = gold tick)."""
    a, b = T(c["in"]), T(c["out"]); d = fr(b - a)
    tone = c.get("tone", "bad")
    head = c["title"]
    beats = c.get("beats") or []
    items = []
    for k, it in enumerate(c["items"]):
        cls = "chip bad" if tone == "bad" else "chip on"
        items.append(f'<div id="{cid}-i{k}" class="{cls} a">{ICON["x" if tone == "bad" else "ok"]}{esc(it)}</div>')
    img = ""
    if c.get("image"):
        img = (f'<div id="{cid}-img" class="shot a" style="width:{c.get("imgW", 520)}px; height:{c.get("imgH", 380)}px">'
               f'<img src="{c["image"]}" alt="" style="object-position:{c.get("pos", "50% 50%")}"></div>')
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:30px">
      <div id="{cid}-k" class="pill {"bad" if tone == "bad" else ""} a">{esc(c["kicker"])}</div>
      <div id="{cid}-t" class="big a">{head}</div>
      {img}
      <div class="col" style="gap:20px">{"".join(items)}</div>
    </div></div>"""
    js = _bg_js(cid, d)
    js.append(_pop(f"#{cid}-k", 0.05))
    js.append(_pop(f"#{cid}-t", 0.18, "rise"))
    if img:
        js.append(_pop(f"#{cid}-img", c.get("imgAt", 0.5), "rise"))
    n = len(c["items"])
    for k in range(n):
        t = _rel(c, f"i{k}", a, None) if f"i{k}" in c else (0.8 + k * (d - 1.6) / max(1, n))
        js.append(_pop(f"#{cid}-i{k}", t))
    _register(cid, a, d, body, "", js)


def b_spec(cid, c):
    """Numbered feature: gold number + title, product image card, big stat + label, optional chips."""
    a, b = T(c["in"]), T(c["out"]); d = fr(b - a)
    chips = "".join(f'<div id="{cid}-c{k}" class="chip {"on" if k == c.get("onChip", -1) else ""} a">{esc(x)}</div>'
                    for k, x in enumerate(c.get("chips", [])))
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:18px">
      <div class="row" style="gap:26px; justify-content:flex-start; width:100%">
        <div id="{cid}-n" class="num a">{esc(c["n"])}</div><div id="{cid}-t" class="ttl a">{c["title"]}</div>
      </div>
      <div id="{cid}-img" class="shot a" style="width:{c.get("imgW", 520)}px; height:{c.get("imgH", 320)}px"><img src="{c["image"]}" alt="" style="object-position:{c.get("pos", "50% 50%")}"></div>
      <div id="{cid}-s" class="stat a">{esc(c["stat"])}</div>
      <div id="{cid}-l" class="lbl a">{esc(c["label"])}</div>
      {f'<div class="row" style="gap:16px; flex-wrap:wrap">{chips}</div>' if chips else ""}
    </div></div>"""
    js = _bg_js(cid, d)
    js.append(_pop(f"#{cid}-n", 0.07))
    js.append(_pop(f"#{cid}-t", 0.17, "rise"))
    js.append(_pop(f"#{cid}-img", 0.4, "rise"))
    js.append(f'    tl.fromTo("#{cid}-img img", {{scale: 1.12}}, {{scale: 1.0, duration: {d}, ease: "power1.out"}}, 0);')
    st = _rel(c, "statAt", a, 0.9)
    js.append(_pop(f"#{cid}-s", st, "slam"))
    js.append(_pop(f"#{cid}-l", st + 0.25, "rise"))
    for k in range(len(c.get("chips", []))):
        js.append(_pop(f"#{cid}-c{k}", st + 0.6 + 0.35 * k))
    _register(cid, a, d, body, "", js)


def b_sale(cid, c):
    """12.12 badge: big gold 12.12, kicker, line, optional product image."""
    a, b = T(c["in"]), T(c["out"]); d = fr(b - a)
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:26px; padding-top:40px">
      <div id="{cid}-k" class="pill a">{esc(c["kicker"])}</div>
      <div id="{cid}-big" class="a" style="font: 800 250px/0.9 'Poppins', Arial, sans-serif; letter-spacing: -.03em;
           background: linear-gradient(180deg, #fff3c4 0%, #f3d98b 35%, #d4af37 70%, #a8842c 100%); -webkit-background-clip: text; background-clip: text; color: transparent;
           filter: drop-shadow(0 16px 40px rgba(0,0,0,.5));">12.12</div>
      <div id="{cid}-t" class="big a" style="font-size:72px">{c["title"]}</div>
      <div id="{cid}-l" class="lbl a">{esc(c.get("label", ""))}</div>
      {f'<div id="{cid}-img" class="shot a" style="width:460px; height:330px"><img src="{c["image"]}" alt="" style="object-position:{c.get("pos", "50% 50%")}"></div>' if c.get("image") else ""}
    </div></div>"""
    js = _bg_js(cid, d)
    js.append(_pop(f"#{cid}-k", 0.05))
    js.append(_pop(f"#{cid}-big", 0.2, "slam"))
    js.append(f'    tl.to("#{cid}-big", {{scale: 1.06, duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: {max(1, int((d - 1.2) / 0.5))}}}, 0.8);')
    js.append(_pop(f"#{cid}-t", 0.55, "rise"))
    js.append(_pop(f"#{cid}-l", 0.85, "rise"))
    if c.get("image"):
        js.append(_pop(f"#{cid}-img", 1.1, "rise"))
    _register(cid, a, d, body, "", js)


def b_cta(cid, c):
    """Closing call to action to the end of the film: product shot, name, yellow-basket button pulsing."""
    a = T(c["in"]); d = fr(TOTAL - a)
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:22px">
      <div id="{cid}-k" class="pill a">{esc(c["kicker"])}</div>
      <div id="{cid}-img" class="shot a" style="width:340px; height:340px"><img src="{c["image"]}" alt="" style="object-position:{c.get("pos", "50% 50%")}"></div>
      <div id="{cid}-t" class="big a" style="font-size:96px">{c["title"]}</div>
      <div id="{cid}-l" class="lbl a">{esc(c["label"])}</div>
      <div id="{cid}-btn" class="chip on a" style="font-size:42px; padding:24px 44px">{ICON["cart"]}{esc(c["button"])}</div>
    </div></div>"""
    js = _bg_js(cid, d)
    js[1] = "    // cta holds to the end"
    js.append(_pop(f"#{cid}-k", 0.05))
    js.append(_pop(f"#{cid}-img", 0.2, "rise"))
    js.append(f'    tl.fromTo("#{cid}-img img", {{scale: 1.1}}, {{scale: 1.0, duration: {d}, ease: "power1.out"}}, 0);')
    js.append(_pop(f"#{cid}-t", 0.5, "slam"))
    js.append(_pop(f"#{cid}-l", 0.8, "rise"))
    bt = _rel(c, "buttonAt", a, 1.4)
    js.append(_pop(f"#{cid}-btn", bt))
    js.append(f'    tl.to("#{cid}-btn", {{scale: 1.1, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: {max(1, int((d - bt - 0.6) / 0.35))}}}, {fr(bt + 0.6)});')
    scenes[cid] = (a, d, scene(cid, BG_CSS, body, "\n".join(js), d))


def b_lower(cid, c):
    """Small lower-third over the camera (no background): gold pill + name line."""
    a, b = T(c["in"]), T(c["out"]); d = fr(b - a)
    body = f"""    <div id="{cid}-st" style="position:absolute; left:120px; top:{c.get("y", 300)}px" class="col">
      <div id="{cid}-k" class="pill a">{esc(c["kicker"])}</div>
      <div id="{cid}-t" class="ttl a" style="font-size:58px; text-align:center">{c["title"]}</div>
    </div>"""
    js = [_pop(f"#{cid}-k", 0.0), _pop(f"#{cid}-t", 0.12, "rise")]
    css = BG_CSS
    scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js + [f'    tl.to("#{cid}-st", {{opacity: 0, y: -20, duration: 0.2, ease: "power2.in"}}, {fr(d - 0.22)});']), d))


def b_math(cid, c):
    """Mic A + Mic B = one better mic: two price tiles, an X on A, then the sum."""
    a, b = T(c["in"]), T(c["out"]); d = fr(b - a)
    R = lambda k, dflt: _rel(c, k, a, dflt)
    tile = lambda tid, name, sub: (f'<div id="{cid}-{tid}" class="mt a"><div class="mi">{ICON["mic"]}</div>'
                                   f'<div class="mn">{esc(name)}</div><div class="ms">{esc(sub)}</div></div>')
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:24px">
      <div id="{cid}-k" class="pill a">{esc(c["kicker"])}</div>
      <div class="row" style="gap:26px; align-items:center">
        <div style="position:relative">{tile("A", "Mic A", c.get("subA", "beli dulu"))}<div id="{cid}-x" class="mx a">{ICON["x"]}</div></div>
        <div id="{cid}-plus" class="op a">+</div>
        {tile("B", "Mic B", c.get("subB", "beli lagi"))}
      </div>
      <div id="{cid}-eq" class="op a" style="font-size:84px">=</div>
      <div id="{cid}-res" class="chip {"bad" if c.get("resultTone") == "bad" else "on"} a" style="font-size:44px; padding:24px 40px">{ICON["x" if c.get("resultTone") == "bad" else "ok"]}{esc(c["result"])}</div>
      <div id="{cid}-l" class="lbl a">{esc(c.get("label", ""))}</div>
    </div></div>"""
    css = """
    .mt { width: 290px; padding: 26px 20px 24px; border-radius: 34px; text-align: center;
          background: linear-gradient(160deg, #202024 0%, #141417 100%); border: 1.5px solid rgba(212,175,55,.38); box-shadow: 0 30px 80px rgba(0,0,0,.38); }
    .mi { width: 90px; height: 90px; margin: 0 auto; color: #f3d98b; } .mi svg { width: 100%; height: 100%; }
    .mn { font: 800 58px/1 "Poppins", Arial, sans-serif; color: #fff; margin-top: 16px; }
    .ms { font: 600 30px/1.2 "Inter", Arial, sans-serif; color: #a99f8a; margin-top: 10px; }
    .mx { position: absolute; inset: -16px; color: #ff3b4e; } .mx svg { width: 100%; height: 100%; }
    .op { font: 800 110px/1 "Poppins", Arial, sans-serif; color: #f3d98b; text-shadow: 0 10px 30px rgba(0,0,0,.4); }
"""
    js = _bg_js(cid, d)
    js.append(_pop(f"#{cid}-k", 0.05))
    js.append(_pop(f"#{cid}-A", R("aAt", 0.3), "rise"))
    if c.get("xAt") is not None:
        js.append(_pop(f"#{cid}-x", R("xAt", 1.0), "slam"))
    js.append(_pop(f"#{cid}-plus", R("plusAt", 1.2)))
    js.append(_pop(f"#{cid}-B", R("bAt", 1.4), "rise"))
    if c.get("eqAt") is not None:
        js.append(_pop(f"#{cid}-eq", R("eqAt", 2.0)))
        js.append(_pop(f"#{cid}-res", R("eqAt", 2.0) + 0.3, "slam"))
        js.append(_pop(f"#{cid}-l", R("eqAt", 2.0) + 0.7, "rise"))
    _register(cid, a, d, body, css, js)


for c in E.get("bcards", []):
    {"list": b_list, "spec": b_spec, "sale": b_sale, "cta": b_cta, "lower": b_lower, "math": b_math}[c["kind"]](c["id"], c)
