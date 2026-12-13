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
    .st { position: absolute; left: 120px; width: 768px; top: 330px; height: 740px; }
    .a { opacity: 0; }
    .row { display: flex; justify-content: center; align-items: center; gap: 22px; }
    .col { display: flex; flex-direction: column; align-items: center; gap: 22px; }
    .pill { display: inline-block; padding: 12px 28px; border-radius: 999px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108;
            font: 800 40px/1 "Poppins", Arial, sans-serif; letter-spacing: .1em; text-transform: uppercase; box-shadow: 0 12px 30px rgba(0,0,0,.30); white-space: nowrap; }
    .pill.bad { background: #c8283a; color: #fff; }
    .big { font: 800 104px/1.04 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-align: center;
           letter-spacing: -.01em; text-shadow: 0 10px 40px rgba(0,0,0,.35); }
    .big .bx { display: inline-block; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-radius: 16px; padding: 0 16px 4px; }
    .big .rx { display: inline-block; background: #c8283a; color: #fff; border-radius: 16px; padding: 0 16px 4px; }
    .chip { display: inline-flex; align-items: center; gap: 14px; padding: 16px 28px; border-radius: 999px;
            background: rgba(255,255,255,.12); border: 2px solid rgba(212,175,55,.5); color: #f3ead7;
            font: 700 46px/1 "Poppins", Arial, sans-serif; white-space: nowrap; box-shadow: 0 14px 36px rgba(0,0,0,.25); }
    .chip.on { background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-color: #fff; }
    .chip.bad { background: #8e1f2a; border-color: #d04a57; color: #fff; }
    .chip svg { width: 48px; height: 48px; flex: none; }
    .shot { border-radius: 30px; overflow: hidden; border: 5px solid rgba(255,255,255,.9); box-shadow: 0 30px 80px rgba(0,0,0,.45); background: #fff; }
    .shot img { width: 100%; height: 100%; object-fit: cover; display: block; transform-origin: 50% 50%; }
    .num { display: inline-flex; align-items: center; justify-content: center; width: 120px; height: 120px; border-radius: 30px; flex: none;
           background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; font: 800 84px/1 "Poppins", Arial, sans-serif; box-shadow: 0 20px 50px rgba(0,0,0,.35); }
    .ttl { font: 800 76px/1.02 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-shadow: 0 8px 30px rgba(0,0,0,.35); }
    .stat { font: 800 124px/1 "Poppins", Arial, sans-serif; color: #f3d98b; letter-spacing: -.02em; text-align: center; text-shadow: 0 10px 40px rgba(0,0,0,.45); }
    .lbl { font: 600 50px/1.25 "Inter", Arial, sans-serif; color: #f3ead7; text-align: center; }
"""

ICON = {
    "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    "ok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg>',
    "mic": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
    "cart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4h2l2.4 11h10.2L20 8H6.2"/><circle cx="9" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/></svg>',
}

ICON.update({
    "mic-broken": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="2.5" width="8" height="12" rx="4"/><path d="M12.6 3.2l-1.8 3.4 2.4 1.9-1.9 3.6"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8.5 21h7"/><path d="M20.5 3.5l-1.6 1.6M22 7.5h-2.2"/></svg>',
    "mic-plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="7" height="11" rx="3.5"/><path d="M3 10.5a6.5 6.5 0 0 0 13 0M9.5 17v3.5M6.5 20.5h6"/><path d="M19 6v6M16 9h6"/></svg>',
    "repeat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M17 2l3 3-3 3"/><path d="M4 11v-1a5 5 0 0 1 5-5h11"/><path d="M7 22l-3-3 3-3"/><path d="M20 13v1a5 5 0 0 1-5 5H4"/></svg>',
    "wallet": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7.5l11-4 1.5 4"/><rect x="2.5" y="7.5" width="19" height="13" rx="2.5"/><path d="M21.5 11.5h-4a2 2 0 0 0 0 4h4"/><circle cx="17.5" cy="13.5" r=".6" fill="currentColor"/></svg>',
    "hourglass": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2.5h12M6 21.5h12"/><path d="M7 2.5c0 5 10 6.5 10 9.5s-10 4.5-10 9.5M17 2.5c0 5-10 6.5-10 9.5s10 4.5 10 9.5"/><path d="M9.5 19h5"/></svg>',
    "noise": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9.5h3.5L11 5.5v13l-4.5-4H3z"/><path d="M15 9a4 4 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/><path d="M21 4l-1 1M21 20l-1-1"/></svg>',
    "mute": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9.5h3.5L11 5.5v13l-4.5-4H3z"/><path d="M15.5 9l5.5 6M21 9l-5.5 6"/></svg>',
    "wind": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h9.5a2.5 2.5 0 1 0-2.5-2.5"/><path d="M3 12h15a3 3 0 1 1-3 3"/><path d="M3 16h6"/></svg>',
    "scroll": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="6.5" y="2" width="11" height="20" rx="2.5"/><path d="M12 16V7.5M9 10.5l3-3 3 3"/><path d="M10.5 19h3"/></svg>',
    "cart-ok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 3.5h2.2l2.4 11h10.4l2.3-7.5H6"/><circle cx="9" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/><path d="M10.5 10.5l1.8 1.8 3.4-3.4"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5l8 3v6c0 5-3.4 8.8-8 10.5-4.6-1.7-8-5.5-8-10.5v-6z"/><path d="M12 7.5l1.4 2.9 3.1.4-2.3 2.2.6 3.1-2.8-1.5-2.8 1.5.6-3.1-2.3-2.2 3.1-.4z"/></svg>',
    "battery": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="17" height="10" rx="2.2"/><path d="M22 10.5v3"/><path d="M11.5 8.8l-2.5 3.6h3.2l-2.5 3.6"/></svg>',
    "signal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1.2" fill="currentColor"/></svg>',
    "app": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/></svg>',
})


ICON.update({
    "mouse": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="12" height="19" rx="6"/><path d="M12 2.5v6.5M6 9h12"/></svg>',
    "fast": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h3M2 8h5M3 16h4"/><path d="M13 3l-3 9h5l-3 9 8-12h-5l3-6z"/></svg>',
    "slow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9.5 2.5h5"/></svg>',
    "brush": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 3.5L10.5 13"/><path d="M14.5 5.5l4 4"/><path d="M9.5 12.5c-2.5 0-4 1.6-4 4 0 1.5-1 2.6-2.5 3 4.5 1.5 9 .5 9-3.5z"/></svg>',
    "game": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 7h11a4.5 4.5 0 0 1 4.3 5.8l-1.2 4a2.6 2.6 0 0 1-4.4 1L14.5 16h-5l-1.7 1.8a2.6 2.6 0 0 1-4.4-1l-1.2-4A4.5 4.5 0 0 1 6.5 7z"/><path d="M8 10v4M6 12h4"/><circle cx="16" cy="11" r=".9" fill="currentColor"/><circle cx="18" cy="13" r=".9" fill="currentColor"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.5V8h5.5M8.5 13h7M8.5 17h5"/></svg>',
    "dial": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 17a9 9 0 1 1 17 0"/><path d="M12 14l4.5-5"/><circle cx="12" cy="14" r="1.6"/></svg>',
    "hand": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V11M11 10.5V4a1.5 1.5 0 0 1 3 0v6.5M14 10.5V5.5a1.5 1.5 0 0 1 3 0V14c0 4-2.5 7.5-7 7.5-3 0-4.5-2-6-4.5L2.5 14a1.5 1.5 0 0 1 2.5-1.5L8 15"/></svg>',
    "feather": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.2 4a6 6 0 0 0-8.5 0L5 10.7V19h8.3l6.9-6.7a6 6 0 0 0 0-8.3z"/><path d="M16 8L2 22M17.5 15H9"/></svg>',
    "bt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 7l10 10-5 5V2l5 5L7 17"/></svg>',
    "usb": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="9" width="10" height="13" rx="2"/><path d="M8.5 9V3h7v6M10.5 5.5h0M13.5 5.5h0"/></svg>',
})

HERO_CSS = """
    .hero { width: 170px; height: 170px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none;
            background: radial-gradient(circle at 35% 30%, #fff3c4 0%, #f3d98b 30%, #d4af37 62%, #8f6f22 100%); color: #141108;
            box-shadow: 0 0 0 10px rgba(212,175,55,.16), 0 0 0 22px rgba(212,175,55,.07), 0 26px 60px rgba(0,0,0,.5); }
    .hero.bad { background: radial-gradient(circle at 35% 30%, #ff8a95 0%, #e23a4c 40%, #a3172a 100%); color: #fff;
                box-shadow: 0 0 0 10px rgba(226,58,76,.18), 0 0 0 22px rgba(226,58,76,.07), 0 26px 60px rgba(0,0,0,.5); }
    .hero svg { width: 96px; height: 96px; }
"""


def _hero(cid, c, tone):
    if not c.get("hero"):
        return ""
    return f'<div id="{cid}-h" class="hero {"bad" if tone == "bad" else ""} a">{ICON[c["hero"]]}</div>'


def _hero_js(cid, c):
    if not c.get("hero"):
        return []
    return [f'    tl.fromTo("#{cid}-h", {{opacity: 0, scale: 0.3, rotation: -25}}, {{opacity: 1, scale: 1, rotation: 0, duration: 0.55, ease: "back.out(2)"}}, 0.02);',
            f'    tl.to("#{cid}-h", {{rotation: 6, duration: 0.18, ease: "sine.inOut", yoyo: true, repeat: 3}}, 0.6);']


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
        ic = (c.get("icons") or [None] * 99)[k] or ("x" if tone == "bad" else "ok")
        items.append(f'<div id="{cid}-i{k}" class="{cls} a">{ICON[ic]}{esc(it)}</div>')
    img = ""
    if c.get("image"):
        img = (f'<div id="{cid}-img" class="shot a" style="width:{c.get("imgW", 520)}px; height:{c.get("imgH", 380)}px">'
               f'<img src="{c["image"]}" alt="" style="object-position:{c.get("pos", "50% 50%")}"></div>')
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:30px">
      {_hero(cid, c, tone)}
      <div id="{cid}-k" class="pill {"bad" if tone == "bad" else ""} a">{esc(c["kicker"])}</div>
      <div id="{cid}-t" class="big a">{head}</div>
      {img}
      <div class="col" style="gap:20px">{"".join(items)}</div>
    </div></div>"""
    js = _bg_js(cid, d)
    js += _hero_js(cid, c)
    js.append(_pop(f"#{cid}-k", 0.05))
    js.append(_pop(f"#{cid}-t", 0.18, "rise"))
    if img:
        js.append(_pop(f"#{cid}-img", c.get("imgAt", 0.5), "rise"))
    n = len(c["items"])
    for k in range(n):
        t = _rel(c, f"i{k}", a, None) if f"i{k}" in c else (0.8 + k * (d - 1.6) / max(1, n))
        js.append(_pop(f"#{cid}-i{k}", t))
    _register(cid, a, d, body, HERO_CSS, js)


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
        js.append(_pop(f"#{cid}-c{k}", _rel(c, f"c{k}", a, st + 0.6 + 0.35 * k)))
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
    <div id="{cid}-st" class="st" style="width:660px"><div class="col" style="gap:22px">
      <div id="{cid}-k" class="pill a">{esc(c["kicker"])}</div>
      <div id="{cid}-img" class="shot a" style="width:340px; height:340px"><img src="{c["image"]}" alt="" style="object-position:{c.get("pos", "50% 50%")}"></div>
      <div id="{cid}-t" class="big a" style="font-size:92px">{c["title"]}</div>
      <div id="{cid}-l" class="lbl a">{esc(c["label"])}</div>
      <div id="{cid}-btn" class="chip on a" style="font-size:54px; padding:30px 38px; gap:14px; border-width:4px">{ICON["cart"]}{esc(c["button"])}</div>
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
      <div id="{cid}-t" class="ttl a" style="font-size:80px; line-height:1.05; text-align:left">{c["title"]}</div>
    </div>"""
    js = [_pop(f"#{cid}-k", 0.0), _pop(f"#{cid}-t", 0.12, "rise")]
    css = BG_CSS
    scenes[cid] = (a, d, scene(cid, css, body, "\n".join(js + [f'    tl.to("#{cid}-st", {{opacity: 0, y: -20, duration: 0.2, ease: "power2.in"}}, {fr(d - 0.22)});']), d))


def b_math(cid, c):
    """Mic A + Mic B = one better mic: two price tiles, an X on A, then the sum."""
    a, b = T(c["in"]), T(c["out"]); d = fr(b - a)
    R = lambda k, dflt: _rel(c, k, a, dflt)
    tile = lambda tid, name, sub, ic="mic", tag="": (f'<div id="{cid}-{tid}" class="mt a"><div class="mi">{ICON[ic]}</div>'
                                   f'<div class="mn">{esc(name)}</div><div class="ms">{esc(sub)}</div>'
                                   + (f'<div class="mtag">{esc(tag)}</div>' if tag else "") + '</div>')
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:24px">
      <div id="{cid}-k" class="pill a">{esc(c["kicker"])}</div>
      <div class="row" style="gap:26px; align-items:center">
        <div style="position:relative">{tile("A", "Mic A", c.get("subA", "beli dulu"), c.get("iconA", "mic"), c.get("tagA", ""))}<div id="{cid}-x" class="mx a">{ICON["x"]}</div></div>
        <div id="{cid}-plus" class="op a">+</div>
        {tile("B", "Mic B", c.get("subB", "beli lagi"), c.get("iconB", "mic"), c.get("tagB", ""))}
      </div>
      <div id="{cid}-eq" class="op a" style="font-size:84px">=</div>
      <div id="{cid}-res" class="chip {"bad" if c.get("resultTone") == "bad" else "on"} a" style="font-size:44px; padding:24px 40px">{ICON[c.get("resultIcon") or ("x" if c.get("resultTone") == "bad" else "ok")]}{esc(c["result"])}</div>
      <div id="{cid}-l" class="lbl a">{esc(c.get("label", ""))}</div>
    </div></div>"""
    css = """
    .mt { position: relative; }
    .mtag { position: absolute; top: -18px; right: -18px; padding: 8px 16px; border-radius: 12px; background: #c8283a; color: #fff;
            font: 800 26px/1 "Poppins", Arial, sans-serif; letter-spacing: .06em; transform: rotate(8deg); box-shadow: 0 10px 24px rgba(0,0,0,.4); }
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


def b_app(cid, c):
    """App screens: kicker, headline, three phone screenshots fanned out, chips."""
    a, b = T(c["in"]), T(c["out"]); d = fr(b - a)
    rot = [-9, 0, 9]
    shots = "".join(
        f'<div id="{cid}-p{k}" class="ph a" style="transform: rotate({rot[k]}deg) translateY({abs(rot[k]) * 3}px); z-index:{2 if k == 1 else 1}">'
        f'<img src="{im}" alt="" style="object-position:{c.get("pos", "50% 52%")}"></div>' for k, im in enumerate(c["images"]))
    chips = "".join(f'<div id="{cid}-c{k}" class="chip on a">{esc(x)}</div>' for k, x in enumerate(c.get("chips", [])))
    body = _bg(cid) + f"""
    <div id="{cid}-st" class="st"><div class="col" style="gap:26px">
      <div id="{cid}-k" class="pill a">{ICON["app"].replace("<svg ", '<svg style="width:30px;height:30px;vertical-align:-6px;margin-right:10px" ', 1)}{esc(c["kicker"])}</div>
      <div id="{cid}-t" class="big a" style="font-size:78px">{c["title"]}</div>
      <div class="row" style="gap:0">{shots}</div>
      <div class="row" style="gap:14px; flex-wrap:wrap">{chips}</div>
    </div></div>"""
    css = """
    .ph { width: 236px; height: 400px; margin: 0 -14px; border-radius: 34px; overflow: hidden; background: #0d0d0f;
          border: 4px solid rgba(243,217,139,.75); box-shadow: 0 30px 70px rgba(0,0,0,.55); }
    .ph img { width: 100%; height: 100%; object-fit: cover; display: block; }
"""
    js = _bg_js(cid, d)
    js.append(_pop(f"#{cid}-k", 0.05))
    js.append(_pop(f"#{cid}-t", 0.15, "rise"))
    for k in range(len(c["images"])):
        js.append(f'    tl.fromTo("#{cid}-p{k}", {{opacity: 0, y: 120, scale: 0.7}}, {{opacity: 1, y: {abs(rot[k]) * 3}, scale: 1, duration: 0.5, ease: "back.out(1.6)"}}, {fr(0.3 + k * 0.22)});')
    for k in range(len(c.get("chips", []))):
        js.append(_pop(f"#{cid}-c{k}", 1.0 + k * 0.25))
    _register(cid, a, d, body, css, js)


for c in E.get("bcards", []):
    {"list": b_list, "spec": b_spec, "sale": b_sale, "cta": b_cta, "lower": b_lower, "math": b_math, "app": b_app}[c["kind"]](c["id"], c)
