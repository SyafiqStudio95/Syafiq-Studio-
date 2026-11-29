# Syafiq Gold voice-over layer, part 1/2: helpers, gold CSS kit (.pill .big .card .chip .num .icon .shot),
# inline icons, beat()/sfx() helpers, the animated black & gold background (vo-bg), the top captions
# for the voice-over (vo-caps) and the SYAFIQ STUDIO watermark (brand).
# exec'd by tools/vo_scenes.py (itself exec'd by tools/build.py), so it shares T, fr, esc, scene,
# scenes, segs, E, TOTAL, W, H, HOOK_DUR.
#
# Every cue is a SOURCE time in the voice-over clip (C(t) = [vo.src, t]); each beat is its own
# composition so a change to one beat never shifts another.

VO = E["vo"]
VSRC = VO.get("src", "c2")
va = T([VSRC, VO["in"]])
vb = TOTAL


def C(t):
    return [VSRC, t]


BLUE = "#1645f0"
VCSS = """
    .st { position: absolute; left: 120px; width: 768px; top: 510px; height: 820px; }
    .a { opacity: 0; }
    .row { display: flex; justify-content: center; align-items: center; gap: 22px; }
    .col { display: flex; flex-direction: column; align-items: center; gap: 22px; }
    .pill { display: inline-block; padding: 12px 28px; border-radius: 999px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108;
            font: 800 30px/1 "Poppins", Arial, sans-serif; letter-spacing: .12em; text-transform: uppercase;
            box-shadow: 0 12px 30px rgba(0,0,0,.30); white-space: nowrap; }
    .big { font: 800 92px/1.0 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-align: center;
           letter-spacing: -.01em; text-shadow: 0 10px 40px rgba(0,0,0,.35); }
    .big .bx { display: inline-block; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-radius: 16px; padding: 0 16px 4px; }
    .card { background: linear-gradient(160deg, #202024 0%, #141417 100%); border: 1.5px solid rgba(212,175,55,.38); border-radius: 34px; box-shadow: 0 30px 80px rgba(0,0,0,.38);
            color: #f3ead7; font: 600 32px/1.25 "Inter", Arial, sans-serif; }
    .glass { background: rgba(255,255,255,.14); border: 2px solid rgba(255,255,255,.38); border-radius: 28px;
             box-shadow: 0 20px 60px rgba(0,0,0,.25); }
    .chip { display: inline-flex; align-items: center; gap: 14px; padding: 16px 28px; border-radius: 999px;
            background: rgba(255,255,255,.16); border: 2px solid rgba(212,175,55,.5); color: #f3ead7;
            font: 700 36px/1 "Poppins", Arial, sans-serif; white-space: nowrap; box-shadow: 0 14px 36px rgba(0,0,0,.25); }
    .chip.on { background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-color: #fff; }
    .chip.bad { background: #8e1f2a; border-color: #d04a57; color: #fff; }
    .chip svg { width: 38px; height: 38px; flex: none; }
    .lbl { font: 800 34px/1 "Poppins", Arial, sans-serif; color: #fff; letter-spacing: .08em; text-transform: uppercase;
           text-align: center; text-shadow: 0 6px 20px rgba(0,0,0,.35); }
    .icon { width: 230px; height: 230px; border-radius: 52px; overflow: hidden; background: #fff;
            box-shadow: 0 30px 70px rgba(0,0,0,.45), 0 0 0 4px rgba(255,255,255,.5); }
    .icon img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .shot { border-radius: 26px; overflow: hidden; border: 5px solid rgba(255,255,255,.9); box-shadow: 0 30px 80px rgba(0,0,0,.45); background: #000; }
    .shot img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .num { display: inline-flex; align-items: center; justify-content: center; width: 120px; height: 120px; border-radius: 30px;
           background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; font: 800 84px/1 "Poppins", Arial, sans-serif; box-shadow: 0 20px 50px rgba(0,0,0,.35); }
"""

# ---------------------------------------------------------------- small inline icons
def svg(path, stroke="currentColor", fill="none", w=2.6, vb="0 0 24 24"):
    return (f'<svg viewBox="{vb}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round">{path}</svg>')


I_CHECK = svg('<path d="M4 12.5l5 5L20 6.5"/>')
I_X = svg('<path d="M6 6l12 12M18 6L6 18"/>')
I_LOCK = svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>')
I_BOLT = svg('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>')
I_HEART = svg('<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>', fill="currentColor", w=1.5)
I_CLOUD = svg('<path d="M7 18a5 5 0 1 1 .9-9.9A6 6 0 0 1 19 10a4 4 0 0 1-1 8z"/>')
I_CLOCK = svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I_PIN = svg('<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>')
I_HOUR = svg('<path d="M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9"/>')
I_LOOP = svg('<path d="M4 12a8 8 0 0 1 14-5.3L20 9M20 4v5h-5M20 12a8 8 0 0 1-14 5.3L4 15M4 20v-5h5"/>')
I_EYE = svg('<path d="M3 3l18 18M10.6 6.1A9.8 9.8 0 0 1 12 6c6 0 9.5 6 9.5 6a16 16 0 0 1-2.6 3.3M6.2 7.6A16.5 16.5 0 0 0 2.5 12S6 18 12 18c1.6 0 3-.4 4.3-1"/>')
I_LIST = svg('<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>')
I_STAR = svg('<path d="M12 2.8l2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.3l-5.6 2.9 1.1-6.3L2.9 9.5l6.3-.9z"/>', fill="currentColor", w=1.2)
I_CHAT = svg('<path d="M4 5h16v11H9l-5 4z"/>')
I_USER = svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>')
I_PLUS = svg('<path d="M12 5v14M5 12h14"/>')
I_IDEA = svg('<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>')
I_DOC = svg('<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>')
I_FILM = svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 9h18M3 15h18M8 5v4M16 5v4M8 15v4M16 15v4"/>')
I_CC = svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 10.5a2 2 0 1 0 0 3M17 10.5a2 2 0 1 0 0 3"/>')
I_SCISSORS = svg('<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.1 8.1L20 20M8.1 15.9L20 4"/>')
I_FOLLOW = svg('<circle cx="10" cy="8" r="4"/><path d="M2 21c0-4.4 3.6-7 8-7 1.5 0 2.9.3 4 .9M19 14v6M16 17h6"/>')


def claude_mark(size=120, color="#d97757"):
    rays = "".join(f'<rect x="46" y="6" width="8" height="40" rx="4" transform="rotate({k * 30} 50 50)"/>' for k in range(12))
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" fill="{color}">{rays}</svg>'


# ---------------------------------------------------------------- tween helpers (local beat time)
def j_pop(sel, t, d=0.5, s=0.6):
    return f'    tl.fromTo("{sel}", {{opacity: 0, scale: {s}, y: 30}}, {{opacity: 1, scale: 1, y: 0, duration: {d}, ease: "back.out(1.7)"}}, {t});'


def j_up(sel, t, d=0.5, y=60):
    return f'    tl.fromTo("{sel}", {{opacity: 0, y: {y}, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: {d}, ease: "expo.out"}}, {t});'


def j_fade(sel, t, d=0.35, to=1):
    return f'    tl.fromTo("{sel}", {{opacity: 0}}, {{opacity: {to}, duration: {d}, ease: "power2.out"}}, {t});'


def j_out(sel, t, d=0.25):
    return f'    tl.to("{sel}", {{opacity: 0, scale: 0.9, duration: {d}, ease: "power2.in"}}, {t});'


def j_to(sel, t, props, d=0.45, ease="expo.out"):
    return f'    tl.to("{sel}", {{{props}, duration: {d}, ease: "{ease}"}}, {t});'


def beat(cid, t0, t1, body, css, build_js):
    """Composition `cid` from source t0 to t1 (None = film end). build_js(L) returns js lines; L(t) = local time of source t."""
    a = T(C(t0))
    b = T(C(t1)) if t1 is not None else vb
    d = fr(b - a)

    def L(t):
        return fr(min(max(0.0, T(C(t)) - a), d - 0.3))

    js = build_js(L)
    js.insert(0, f'    tl.fromTo("#{cid}-st", {{opacity: 0, scale: 1.05, filter: "blur(12px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out"}}, 0);')
    BEAT_STARTS.append(a)
    js.append(f'    tl.to("#{cid}-st", {{opacity: 0, y: -24, filter: "blur(8px)", duration: 0.22, ease: "power2.in"}}, {fr(d - 0.24)});')
    html_body = f'    <div id="{cid}-st" class="st">\n{body}\n    </div>'
    scenes[cid] = (a, d, scene(cid, VCSS + css, html_body, "\n".join(js), d))


SFX_ADD = []
BEAT_STARTS = []


def sfx(kind, t, vol=None):
    f = {"pop": ("pop.mp3", 0.1, 0.72, 0.22), "whoosh": ("whoosh.mp3", 0.13, 0.57, 0.2),
         "impact": ("impact-bass-1.mp3", 0.04, 2.1, 0.28), "sparkle": ("sparkle.mp3", 0.0, 1.8, 0.18)}[kind]
    SFX_ADD.append({"file": f[0], "at": C(t), "lead": f[1], "dur": f[2], "vol": vol if vol is not None else f[3]})


# ---------------------------------------------------------------- background field (whole VO stretch)
bg_d = fr(vb - va)
# gold dust: deterministic pseudo-random positions
def _h(i, k):
    x = (i * 2654435761 + k * 40503) % 1000003
    return (x % 1000) / 1000.0
DUST = [(int(_h(i, 1) * 1080), int(_h(i, 2) * 1920), 3 + int(_h(i, 3) * 6), 0.25 + 0.5 * _h(i, 4)) for i in range(34)]
bg_body = """    <div id="vbg" class="vbg"></div>
    <div class="lines"></div>
    <div id="vb1" class="blob" style="left:-320px; top:-260px; width:1000px; height:1000px"></div>
    <div id="vb2" class="blob" style="left:480px; top:1000px; width:900px; height:900px; opacity:.6"></div>
    <div id="vb3" class="blob" style="left:260px; top:380px; width:640px; height:640px; opacity:.35"></div>
""" + "\n".join(f'    <div id="dust{i}" class="dust" style="left:{x}px; top:{y}px; width:{d}px; height:{d}px; opacity:{o:.2f}"></div>' for i, (x, y, d, o) in enumerate(DUST)) + """
    <div class="vig"></div>"""
bg_css = """
    .vbg { position: absolute; inset: 0; background: radial-gradient(130% 85% at 50% 8%, #2a2215 0%, #141210 42%, #09090a 72%, #050506 100%); }
    .lines { position: absolute; inset: 0; opacity: .06;
             background: repeating-linear-gradient(115deg, rgba(212,175,55,1) 0px, rgba(212,175,55,1) 1px, transparent 1px, transparent 46px); }
    .blob { position: absolute; border-radius: 50%; background: radial-gradient(circle, rgba(212,175,55,.26) 0%, rgba(168,132,44,.10) 40%, rgba(0,0,0,0) 70%); }
    .dust { position: absolute; border-radius: 50%; background: #f3d98b; box-shadow: 0 0 10px rgba(243,217,139,.9); }
    .vig { position: absolute; inset: 0; background: radial-gradient(120% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.65) 100%); }
"""
bg_js = [
    '    tl.fromTo("#root", {clipPath: "circle(0% at 50% 45%)"}, {clipPath: "circle(120% at 50% 45%)", duration: 0.7, ease: "power3.inOut"}, 0);',
]
# slow, deterministic drift of the light blobs
seg_len = 9.0
k = 0
t = 0.0
while t < bg_d:
    dd = min(seg_len, bg_d - t)
    sx = 1 if k % 2 == 0 else -1
    bg_js.append(f'    tl.to("#vb1", {{x: {sx * 160}, y: {sx * 120}, duration: {dd:.2f}, ease: "sine.inOut"}}, {t:.2f});')
    bg_js.append(f'    tl.to("#vb2", {{x: {-sx * 180}, y: {-sx * 140}, duration: {dd:.2f}, ease: "sine.inOut"}}, {t:.2f});')
    bg_js.append(f'    tl.to("#vb3", {{x: {sx * 120}, y: {-sx * 160}, scale: {1.2 if k % 2 == 0 else 0.9}, duration: {dd:.2f}, ease: "sine.inOut"}}, {t:.2f});')
    t += seg_len
    k += 1
for i, (x, y, d, o) in enumerate(DUST):  # dust rises slowly and twinkles
    rise = 160 + int(_h(i, 5) * 260)
    bg_js.append(f'    tl.fromTo("#dust{i}", {{y: 0}}, {{y: -{rise * bg_d / 20:.0f}, duration: {bg_d}, ease: "none"}}, 0);')
    bg_js.append(f'    tl.to("#dust{i}", {{opacity: {o * 0.25:.2f}, duration: {1.6 + _h(i, 6) * 2:.2f}, yoyo: true, repeat: {int(bg_d / 3)}, ease: "sine.inOut"}}, {_h(i, 7) * 2:.2f});')
scenes["vo-bg"] = (va, bg_d, scene("vo-bg", bg_css, bg_body, "\n".join(bg_js), bg_d))
SFX_ADD.append({"file": "whoosh.mp3", "at": C(VO["in"]), "lead": 0.13, "dur": 0.57, "vol": 0.3})

# ---------------------------------------------------------------- top captions for the voice-over
vgroups = []
for s in segs:
    if s["src"] != VSRC or not s.get("cap"):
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
        vgroups.append([fr(max(s["start"], ga - 0.06)), fr(gb), p])
for k, g in enumerate(vgroups):
    nxt = vgroups[k + 1][0] if k + 1 < len(vgroups) else vb
    g[1] = fr(min(nxt, g[1] + 0.35))
cap_d = fr(vb - va)
cb, cj = [], []
for gi, (ga, gb, text) in enumerate(vgroups):
    a_, b_ = fr(ga - va), fr(gb - va)
    spans = []
    for w in text.split(" "):
        em = "*" in w
        spans.append(f'<span class="{"vw em" if em else "vw"}">{esc(w.replace("*", ""))}</span>')
    gid = f"vc{gi}"
    cb.append(f'    <div id="{gid}" class="vgrp">{" ".join(spans)}</div>')
    cj.append(f'    tl.fromTo("#{gid}", {{opacity: 0}}, {{opacity: 1, duration: 0.01}}, {a_});')
    cj.append(f'    tl.fromTo("#{gid} .vw", {{opacity: 0, y: 14, filter: "blur(5px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.16, ease: "power4.out", stagger: 0.05}}, {a_});')
    cj.append(f'    tl.to("#{gid}", {{opacity: 0, duration: 0.07}}, {fr(b_ - 0.1)});')
    cj.append(f'    tl.set("#{gid}", {{opacity: 0, visibility: "hidden"}}, {b_});')
cap_css = """
    .vgrp { position: absolute; left: 120px; width: 768px; top: 292px; display: flex; flex-wrap: wrap; justify-content: center;
            align-items: center; column-gap: 14px; row-gap: 8px; opacity: 0; }
    .vw { display: inline-block; font: 700 50px/1.2 "Poppins", Arial, sans-serif; color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,.35); }
    .vw.em { background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-radius: 12px; padding: 0 14px 2px; text-shadow: none;
             box-shadow: 0 8px 22px rgba(0,0,0,.3); }
"""
scenes["vo-caps"] = (va, cap_d, scene("vo-caps", cap_css, "\n".join(cb), "\n".join(cj), cap_d))



# ---------------------------------------------------------------- Syafiq Studio brand (watermark + end card)
BRAND_MARK = ('<span class="bm"><img src="assets/images/logo-cam.png" alt=""></span>'
              '<span class="bt2">SYAFIQ STUDIO</span>')
BRAND_CSS = """
    .brand { position: absolute; display: inline-flex; align-items: center; gap: 12px; padding: 8px 20px 8px 8px; border-radius: 999px;
             background: rgba(8,8,10,.62); border: 1.5px solid rgba(212,175,55,.45); }
    .bm { width: 46px; height: 46px; overflow: hidden; display: flex; align-items: center; justify-content: center; }
    .bm img { width: 40px; height: auto; display: block; }
    .bt2 { font: 700 28px/1 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .16em; white-space: nowrap; }
"""
br_a = HOOK_DUR
br_d = fr(TOTAL - br_a)
scenes["brand"] = (br_a, br_d, scene("brand", BRAND_CSS + """
    #wm { left: 50%; top: 1372px; transform: translateX(-50%); opacity: 0; }
""", f'    <div id="wm" class="brand">{BRAND_MARK}</div>',
    f'    tl.fromTo("#wm", {{opacity: 0, y: 12}}, {{opacity: 0.92, y: 0, duration: 0.5, ease: "power2.out"}}, 0.3);\n'
    f'    tl.to("#wm", {{opacity: 0, duration: 0.3}}, {fr(br_d - 4.2)});', br_d))

