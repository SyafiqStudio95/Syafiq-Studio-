# EXAMPLE beats from claude-edit ("Adakah Edit Guna Claude AI ni Trend?", Nov 2026).
# Copy to <project>/tools/beats.py and rewrite per video. Each beat: beat(id, src_start, src_end|None,
# html, css, build_js(L)) with times in the voice-over SOURCE clock; sfx(kind, src_t) for pops/whooshes.
# Reusable patterns here: app icon + UI screenshot cards (b-premiere), chips that tick in (b-capcut),
# chat mock (b-chat), numbered advantage cards adv() (b-adv1..4), journey timeline (b-journey),
# CTA with poll + Follow/Like/Comment/Share/Save icons + logo end card with shine (b-cta).
# ================================================================ BEATS
# ---- 1. Premiere Pro: hebat, but the laptop can't keep up
def _b(L):
    j = [j_pop("#pr-tag", L(0.3)), j_pop("#pr-icon", L(1.6), 0.6), j_up("#pr-name", L(2.0)),
         j_pop("#pr-c1", L(3.7)), j_pop("#pr-c2", L(4.4)),
         j_to("#pr-top", L(5.2), "y: -40, scale: 0.62, opacity: 0.0", 0.45, "power3.inOut"),
         j_up("#pr-lap", L(5.6), 0.55, 120),
         j_fade("#pr-bar", L(7.86)), j_to("#pr-fill", L(7.86), "width: '23%'", 1.0, "power1.out"),
         j_pop("#pr-hang", L(8.9)), j_pop("#pr-crash", L(9.9), 0.4, 1.6),
         '    tl.fromTo("#pr-lap", {x: -14}, {x: 14, duration: 0.06, repeat: 5, yoyo: true, ease: "none", immediateRender: false}, %s);' % L(9.95),
         j_to("#pr-lap", L(10.4), "x: 0", 0.1, "none"),
         j_pop("#pr-p1", L(11.0)), j_pop("#pr-p2", L(12.0))]
    for t_, k in [(0.3, "pop"), (1.6, "pop"), (3.7, "pop"), (4.4, "pop"), (5.6, "whoosh"), (8.9, "pop"), (9.9, "impact"), (11.0, "pop"), (12.0, "pop")]:
        sfx(k, t_)
    return j


beat("b-premiere", 0.05, 13.17, f"""
      <div id="pr-top" class="col" style="position:absolute; left:0; right:0; top:0">
        <div id="pr-tag" class="pill a">Dulu</div>
        <div id="pr-icon" class="icon a"><img src="assets/images/icon-pr.png" alt=""></div>
        <div id="pr-name" class="lbl a">Adobe Premiere Pro</div>
        <div class="row"><div id="pr-c1" class="chip on a">{I_CHECK}Hebat</div><div id="pr-c2" class="chip on a">{I_CHECK}Profesional</div></div>
      </div>
      <div id="pr-lap" class="lap a">
        <div class="scr"><img src="assets/images/premiere-ui.jpg" alt="">
          <div id="pr-bar" class="bar a"><div class="bt">Rendering…</div><div class="track"><div id="pr-fill" class="fill"></div></div></div>
          <div id="pr-hang" class="hang a">Not Responding</div>
          <div id="pr-crash" class="crash a">CRASH</div>
        </div>
        <div class="base"></div>
        <div class="row" style="margin-top:46px"><div id="pr-p1" class="chip bad a">{I_HOUR}Penat menunggu</div></div>
        <div class="row" style="margin-top:18px"><div id="pr-p2" class="chip bad a">{I_LOOP}Penat mengulang</div></div>
      </div>""", """
    .lap { position: absolute; left: 24px; right: 24px; top: 40px; }
    .lap .scr { position: relative; height: 420px; border-radius: 24px 24px 6px 6px; overflow: hidden; border: 14px solid #1b1a18; background: #000;
                box-shadow: 0 30px 80px rgba(0,0,0,.45); }
    .lap .scr img { width: 100%; height: 100%; object-fit: cover; display: block; filter: brightness(.7); }
    .lap .base { height: 26px; margin: 0 -40px; border-radius: 0 0 26px 26px; background: linear-gradient(#5a5650, #2a2826); }
    .bar { position: absolute; left: 60px; right: 60px; bottom: 50px; padding: 22px 26px; border-radius: 20px; background: rgba(20,20,23,.94); border: 1.5px solid rgba(212,175,55,.4); }
    .bt { font: 700 30px/1 "Inter", Arial, sans-serif; color: #f3ead7; margin-bottom: 14px; }
    .track { height: 16px; border-radius: 8px; background: #2b2b31; overflow: hidden; }
    .fill { width: 2%; height: 100%; background: #d4af37; border-radius: 8px; }
    .hang { position: absolute; left: 50%; top: 40px; transform: translateX(-50%); padding: 14px 26px; border-radius: 14px;
            background: rgba(20,20,23,.94); color: #f3ead7; font: 700 32px/1 "Inter", Arial, sans-serif; white-space: nowrap; box-shadow: 0 10px 30px rgba(0,0,0,.35); }
    .crash { position: absolute; left: 50%; top: 150px; margin-left: -170px; width: 340px; text-align: center; padding: 14px 0; border-radius: 18px;
             background: #b3202f; color: #fff; font: 800 76px/1 "Poppins", Arial, sans-serif; letter-spacing: .06em; transform: rotate(-8deg);
             box-shadow: 0 16px 40px rgba(120,0,10,.45); }
    .lap .row { justify-content: center; }
""", _b)


# ---- 2. KineMaster: easy, anywhere, but limited
def _b(L):
    j = [j_pop("#km-tag", L(13.4)), j_up("#km-phone", L(14.9), 0.6, 120), j_pop("#km-icon", L(15.4)),
         j_pop("#km-c1", L(16.8)), j_pop("#km-c2", L(17.6)),
         j_to("#km-c1, #km-c2", L(19.2), "opacity: 0.35", 0.4, "power2.out"),
         j_to("#km-top", L(21.2), "y: -60, opacity: 0", 0.3, "power3.in"),
         j_fade("#km-grid", L(21.6), 0.2)]
    for i in range(6):
        j.append(j_pop(f"#km-t{i}", fr(L(21.69) + 0.07 * i), 0.4))
    j.append(j_pop("#km-no", L(23.9), 0.4, 1.6))
    for t_, k in [(13.4, "pop"), (14.9, "whoosh"), (16.8, "pop"), (17.6, "pop"), (21.69, "pop"), (23.9, "impact")]:
        sfx(k, t_)
    return j


tiles = [("Keyframe", 0), ("Mask", 1), ("Tracking", 1), ("Layer", 0), ("Efek Pro", 1), ("Export 4K", 1)]
beat("b-kinemaster", 13.38, 24.60, f"""
      <div id="km-top" style="position:absolute; left:0; right:0; top:0">
        <div class="row"><div id="km-tag" class="pill a">Jalan lain</div></div>
        <div id="km-phone" class="phone a"><img src="assets/images/kinemaster-ui.jpg" alt=""></div>
        <div id="km-icon" class="icon a kmi"><img src="assets/images/icon-kinemaster.png" alt=""></div>
        <div class="row" style="margin-top:40px"><div id="km-c1" class="chip on a">{I_CHECK}Senang</div><div id="km-c2" class="chip on a">{I_PIN}Di mana-mana</div></div>
      </div>
      <div id="km-grid" class="grid a">
        {"".join(f'<div id="km-t{i}" class="tile a{" locked" if lk else ""}">{I_LOCK if lk else I_CHECK}<span>{n}</span></div>' for i, (n, lk) in enumerate(tiles))}
      </div>
      <div id="km-no" class="no a">{I_X}<span>Tak boleh</span></div>""", """
    .phone { position: relative; margin: 34px auto 0; width: 640px; height: 340px; border-radius: 46px; overflow: hidden;
             border: 16px solid #1b1a18; box-shadow: 0 30px 80px rgba(0,0,0,.45); background: #000; }
    .phone img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .kmi { position: absolute; width: 150px; height: 150px; border-radius: 40px; right: 10px; top: 300px; }
    .grid { position: absolute; left: 34px; right: 34px; top: 40px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
    .tile { height: 200px; border-radius: 28px; background: linear-gradient(160deg, #202024, #141417); border: 1.5px solid rgba(212,175,55,.45); display: flex; flex-direction: column; align-items: center;
            justify-content: center; gap: 16px; color: #d4af37; font: 700 30px/1 "Poppins", Arial, sans-serif; box-shadow: 0 20px 50px rgba(0,0,0,.3); }
    .tile svg { width: 64px; height: 64px; }
    .tile.locked { background: rgba(255,255,255,.04); border: 2px dashed rgba(243,234,215,.35); color: #8d8676; }
    .no { position: absolute; left: 50%; top: 520px; margin-left: -230px; width: 460px; display: flex; align-items: center; justify-content: center; gap: 16px;
          padding: 26px 0; border-radius: 26px; background: #8e1f2a; color: #fff; font: 800 64px/1 "Poppins", Arial, sans-serif;
          box-shadow: 0 20px 50px rgba(120,0,10,.4); transform: rotate(-4deg); }
    .no svg { width: 70px; height: 70px; }
""", _b)


# ---- 3. CapCut: templates, effects, fell in love, yearly sub
def _b(L):
    j = [j_pop("#cc-icon", L(25.9), 0.6), j_up("#cc-name", L(26.2)),
         j_to("#cc-head", L(27.2), "y: -30, scale: 0.6, opacity: 0", 0.4, "power3.inOut"),
         j_fade("#cc-tpl", L(27.25), 0.2)]
    for i in range(6):
        j.append(j_pop(f"#cc-p{i}", fr(L(27.3) + 0.08 * i), 0.4))
    for i, t_ in enumerate([29.1, 29.7, 30.3, 31.1]):
        j.append(j_pop(f"#cc-c{i}", L(t_)))
        sfx("pop", t_)
    j += [j_to("#cc-tpl, #cc-chips", L(32.2), "opacity: 0, y: -40", 0.35, "power2.in"),
          j_pop("#cc-heart", L(32.9), 0.6, 0.2),
          '    tl.to("#cc-heart svg", {scale: 1.15, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut"}, %s);' % L(33.4),
          j_up("#cc-sub", L(33.7)), j_pop("#cc-best", L(36.0), 0.5, 1.4)]
    for t_, k in [(25.9, "pop"), (27.3, "whoosh"), (32.9, "pop"), (33.7, "pop"), (36.0, "sparkle")]:
        sfx(k, t_)
    return j


tpl_cols = ["#ff7a59,#ffb36b", "#7b5cff,#c77dff", "#11c5a5,#62e6ff", "#ff4f8b,#ff9fb8", "#ffcc33,#ff8a3d", "#3aa0ff,#9dd1ff"]
beat("b-capcut", 24.86, 37.00, f"""
      <div id="cc-head" class="col" style="position:absolute; left:0; right:0; top:60px">
        <div id="cc-icon" class="icon a"><img src="assets/images/icon-capcut.png" alt=""></div>
        <div id="cc-name" class="lbl a">CapCut</div>
      </div>
      <div id="cc-tpl" class="tpl a">
        {"".join(f'<div id="cc-p{i}" class="tp a" style="background:linear-gradient(150deg,{c})"><div class="tl"></div><div class="tl s"></div></div>' for i, c in enumerate(tpl_cols))}
      </div>
      <div id="cc-chips" class="chips">
        <div id="cc-c0" class="chip on a">Grafik</div><div id="cc-c1" class="chip on a">Efek</div>
        <div id="cc-c2" class="chip on a">Filter</div><div id="cc-c3" class="chip on a">Font</div>
      </div>
      <div id="cc-heart" class="heart a">{I_HEART}</div>
      <div id="cc-sub" class="card sub a">
        <img src="assets/images/icon-capcut.png" alt="">
        <div><div class="t1">CapCut Pro</div><div class="t2">Langganan 12 bulan</div></div>
        <div class="ok">{I_CHECK}</div>
      </div>
      <div id="cc-best" class="best a">{I_STAR}<span>Terbaik</span></div>""", """
    .tpl { position: absolute; left: 34px; right: 34px; top: 20px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
    .tp { height: 250px; border-radius: 24px; position: relative; box-shadow: 0 18px 44px rgba(0,0,0,.32); border: 4px solid rgba(255,255,255,.85); }
    .tp .tl { position: absolute; left: 20px; right: 50px; bottom: 44px; height: 16px; border-radius: 8px; background: rgba(255,255,255,.9); }
    .tp .tl.s { right: 100px; bottom: 20px; height: 12px; opacity: .7; }
    .chips { position: absolute; left: 0; right: 0; top: 600px; display: flex; flex-wrap: wrap; justify-content: center; gap: 18px; }
    .heart { position: absolute; left: 50%; top: 40px; margin-left: -130px; width: 260px; height: 260px; color: #d4af37;
             filter: drop-shadow(0 20px 40px rgba(212,175,55,.35)); }
    .heart svg { width: 100%; height: 100%; }
    .sub { position: absolute; left: 70px; right: 70px; top: 360px; display: flex; align-items: center; gap: 26px; padding: 30px 34px; }
    .sub img { width: 110px; height: 110px; border-radius: 26px; }
    .sub .t1 { font: 800 44px/1.1 "Poppins", Arial, sans-serif; color: #f3ead7; }
    .sub .t2 { font: 600 30px/1.3 "Inter", Arial, sans-serif; color: #a99f8a; }
    .sub .ok { margin-left: auto; width: 76px; height: 76px; border-radius: 50%; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; padding: 14px; }
    .best { position: absolute; left: 50%; top: 600px; margin-left: -200px; width: 400px; display: flex; align-items: center; justify-content: center;
            gap: 14px; padding: 22px 0; border-radius: 999px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; font: 800 54px/1 "Poppins", Arial, sans-serif;
            text-transform: uppercase; box-shadow: 0 18px 44px rgba(90,60,0,.35); }
    .best svg { width: 56px; height: 56px; }
""", _b)


# ---- 4. Claude appears: didn't expect it, faster, easier
def _b(L):
    j = [j_pop("#cl-tag", L(42.0)), j_pop("#cl-logo", L(42.95), 0.7, 0.3),
         '    tl.fromTo("#cl-logo svg", {rotation: -90}, {rotation: 0, duration: 1.0, ease: "expo.out"}, %s);' % L(42.95),
         j_up("#cl-word", L(43.2)),
         j_pop("#cl-wow", L(45.0), 0.45, 1.5),
         j_pop("#cl-c1", L(46.45)), j_pop("#cl-c2", L(47.3))]
    for t_, k in [(42.0, "pop"), (42.95, "sparkle"), (45.0, "impact"), (46.45, "pop"), (47.3, "pop")]:
        sfx(k, t_)
    return j


beat("b-claude", 41.90, 48.20, f"""
      <div class="col" style="position:absolute; left:0; right:0; top:10px">
        <div id="cl-tag" class="pill a">Lepas tu</div>
        <div id="cl-logo" class="logo a">{claude_mark(170)}</div>
        <div id="cl-word" class="cword a">Claude</div>
      </div>
      <div id="cl-wow" class="big a" style="position:absolute; left:0; right:0; top:500px">Tak <span class="bx">sangka!</span></div>
      <div class="row" style="position:absolute; left:0; right:0; top:680px">
        <div id="cl-c1" class="chip on a">{I_BOLT}Lebih laju</div><div id="cl-c2" class="chip on a">{I_CHECK}Lebih mudah</div>
      </div>""", """
    .logo { width: 250px; height: 250px; border-radius: 60px; background: linear-gradient(160deg, #202024, #141417); border: 2px solid rgba(212,175,55,.6); display: flex; align-items: center; justify-content: center;
            box-shadow: 0 30px 80px rgba(0,0,0,.45); margin-top: 20px; }
    .cword { font: 600 96px/1 Georgia, "Times New Roman", serif; color: #fff; text-shadow: 0 10px 30px rgba(0,0,0,.35); }
""", _b)


# ---- 5. Claude chat: describe the video, Claude does it start to finish
steps5 = [("Tulis skrip", I_DOC, 54.9), ("Susun babak", I_LIST, 55.8), ("Cadangkan potongan", I_SCISSORS, 56.9), ("Buat subtitle", I_CC, 60.5)]


def _b(L):
    j = [j_up("#ch-card", L(49.83), 0.55, 80),
         '    tl.fromTo("#ch-type", {width: 0}, {width: 560, duration: %s, ease: "steps(34)"}, %s);' % (fr(L(51.9) - L(50.1)), L(50.1)),
         j_to("#ch-send", L(52.0), "scale: 1.2", 0.15, "power2.out"), j_to("#ch-send", fr(L(52.0) + 0.15), "scale: 1", 0.2, "power2.out"),
         j_up("#ch-reply", L(52.3)), j_fade("#ch-steps", L(52.6), 0.2)]
    for i, (_, _, t_) in enumerate(steps5):
        j.append(j_up(f"#ch-s{i}", L(t_), 0.4, 30))
        j.append(j_pop(f"#ch-s{i} .tick", fr(L(t_) + 0.25), 0.35, 0.2))
        sfx("pop", t_)
    sfx("whoosh", 49.83)
    sfx("pop", 52.0)
    return j


beat("b-chat", 49.83, 61.50, f"""
      <div id="ch-card" class="card chat a">
        <div class="hd"><span class="m">{claude_mark(34)}</span>Claude<span class="sh">Opus 5.5</span></div>
        <div class="msg"><div id="ch-type" class="type">Edit video ni: buang jeda, letak caption…</div></div>
        <div id="ch-send" class="send">{svg('<path d="M12 19V5M5 12l7-7 7 7"/>', w=3)}</div>
      </div>
      <div id="ch-reply" class="reply a">{claude_mark(40)}<span>Baik! Saya bantu dari awal hingga akhir.</span></div>
      <div id="ch-steps" class="steps a">
        {"".join(f'<div id="ch-s{i}" class="stp a"><span class="ic">{ic}</span><span class="tx">{esc(n)}</span><span class="tick">{I_CHECK}</span></div>' for i, (n, ic, _) in enumerate(steps5))}
      </div>""", """
    .chat { position: absolute; left: 20px; right: 20px; top: 0; padding: 28px 32px 34px; }
    .chat .hd { display: flex; align-items: center; gap: 12px; font: 700 30px/1 "Inter", Arial, sans-serif; color: #f3ead7; }
    .chat .sh { margin-left: auto; font: 600 28px/1 "Inter", Arial, sans-serif; color: #a99f8a; padding: 8px 14px; border-radius: 10px; background: #26262c; }
    .chat .msg { margin-top: 26px; height: 60px; padding: 0 22px; border-radius: 18px; background: #222227; display: flex; align-items: center; overflow: hidden; }
    .type { white-space: nowrap; overflow: hidden; font: 500 30px/1 "Inter", Arial, sans-serif; color: #f3ead7; border-right: 3px solid #d4af37; }
    .send { position: absolute; right: 30px; bottom: 30px; width: 58px; height: 58px; border-radius: 16px; background: #d97757; color: #fff; padding: 12px; }
    .reply { position: absolute; left: 20px; right: 20px; top: 250px; display: flex; align-items: center; gap: 16px; padding: 22px 26px; border-radius: 24px;
             background: rgba(212,175,55,.08); border: 2px solid rgba(212,175,55,.4); color: #fff; font: 700 32px/1.2 "Inter", Arial, sans-serif; }
    .steps { position: absolute; left: 60px; right: 60px; top: 380px; display: flex; flex-direction: column; gap: 16px; }
    .stp { display: flex; align-items: center; gap: 20px; padding: 18px 24px; border-radius: 22px; background: linear-gradient(160deg, #202024, #141417); border: 1.5px solid rgba(212,175,55,.38);
           box-shadow: 0 14px 36px rgba(0,0,0,.28); font: 700 36px/1 "Poppins", Arial, sans-serif; color: #f3ead7; }
    .stp .ic { width: 50px; height: 50px; color: #d4af37; }
    .stp .ic svg, .stp .tick svg { width: 100%; height: 100%; }
    .stp .tick { margin-left: auto; width: 54px; height: 54px; border-radius: 50%; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; padding: 11px; }
""", _b)


# ---- 6. Animation with code
code_lines = ['<span class="k">const</span> tl = gsap.<span class="f">timeline</span>();',
              'tl.<span class="f">from</span>(<span class="s">"#tajuk"</span>, {',
              '  y: <span class="n">60</span>, opacity: <span class="n">0</span>,',
              '  ease: <span class="s">"back.out"</span>',
              '});']


def _b(L):
    j = [j_up("#cd-win", L(62.4), 0.5, 80)]
    for i in range(len(code_lines)):
        j.append(j_fade(f"#cd-l{i}", fr(L(62.7) + 0.32 * i), 0.15))
    j += [j_pop("#cd-prev", L(64.4), 0.5),
          '    tl.fromTo("#cd-ball", {y: -120, opacity: 0}, {y: 0, opacity: 1, duration: 0.7, ease: "bounce.out"}, %s);' % L(64.6),
          j_up("#cd-ttl", L(65.0), 0.4, 40)]
    for t_, k in [(62.4, "whoosh"), (64.4, "pop")]:
        sfx(k, t_)
    return j


beat("b-code", 62.30, 66.25, f"""
      <div id="cd-win" class="win a">
        <div class="dots"><i></i><i></i><i></i><span>animasi.js</span></div>
        {"".join(f'<div id="cd-l{i}" class="ln a"><b>{i + 1}</b>{l}</div>' for i, l in enumerate(code_lines))}
      </div>
      <div id="cd-prev" class="card prev a">
        <div id="cd-ball" class="ball"></div>
        <div id="cd-ttl" class="ptt a">Video animasi</div>
      </div>""", """
    .win { position: absolute; left: 10px; right: 10px; top: 0; padding: 26px 30px 30px; border-radius: 28px; background: #0e0e11; border: 1.5px solid rgba(212,175,55,.38);
           box-shadow: 0 30px 80px rgba(0,0,0,.5); font: 500 30px/1.7 "JetBrains Mono", Menlo, monospace; color: #dfe6ff; }
    .dots { display: flex; align-items: center; gap: 10px; margin-bottom: 14px; font: 600 28px/1 "Inter", Arial, sans-serif; color: #8b97c2; }
    .dots i { width: 16px; height: 16px; border-radius: 50%; background: #ff5f57; }
    .dots i:nth-child(2) { background: #febc2e; } .dots i:nth-child(3) { background: #28c840; }
    .dots span { margin-left: 14px; }
    .ln b { display: inline-block; width: 40px; color: #6b6457; font-weight: 500; }
    .k { color: #ff7ab6; } .f { color: #7cc4ff; } .s { color: #9cf0a8; } .n { color: #ffcf6b; }
    .prev { position: absolute; left: 130px; right: 130px; top: 470px; height: 300px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; }
    .ball { width: 120px; height: 120px; border-radius: 30px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); box-shadow: 0 16px 36px rgba(212,175,55,.45); }
    .ptt { font: 800 40px/1 "Poppins", Arial, sans-serif; color: #f3ead7; }
""", _b)


# ---- 7. Hours -> much shorter
def _b(L):
    j = [j_up("#tm-r1", L(68.3)), '    tl.fromTo("#tm-b1", {width: 0}, {width: 640, duration: 1.2, ease: "power2.out"}, %s);' % L(69.0),
         j_pop("#tm-v1", L(69.7)),
         j_up("#tm-r2", L(70.4)), '    tl.fromTo("#tm-b2", {width: 0}, {width: 120, duration: 0.4, ease: "expo.out"}, %s);' % L(70.7),
         j_pop("#tm-v2", L(71.0)), j_pop("#tm-fast", L(72.4), 0.45, 1.4)]
    for t_, k in [(68.3, "whoosh"), (69.7, "pop"), (70.7, "pop"), (72.4, "impact")]:
        sfx(k, t_)
    return j


beat("b-time", 68.27, 73.15, f"""
      <div id="tm-r1" class="tr a"><div class="tk">{I_CLOCK}Dulu</div><div class="tb"><div id="tm-b1" class="b1"></div></div><div id="tm-v1" class="tv a">Berjam-jam</div></div>
      <div id="tm-r2" class="tr a" style="top:300px"><div class="tk">{I_BOLT}Sekarang</div><div class="tb"><div id="tm-b2" class="b2"></div></div><div id="tm-v2" class="tv a on">Jauh lebih singkat</div></div>
      <div id="tm-fast" class="big a" style="position:absolute; left:0; right:0; top:620px; font-size:84px">Lebih <span class="bx">pantas</span></div>""", """
    .tr { position: absolute; left: 20px; right: 20px; top: 20px; }
    .tk { display: flex; align-items: center; gap: 14px; font: 800 40px/1 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; }
    .tk svg { width: 46px; height: 46px; }
    .tb { margin-top: 22px; height: 64px; border-radius: 20px; background: rgba(255,255,255,.05); border: 2px solid rgba(212,175,55,.35); overflow: hidden; }
    .b1 { height: 100%; width: 0; background: linear-gradient(90deg, #6d6658, #a99f8a); }
    .b2 { height: 100%; width: 0; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); }
    .tv { display: inline-block; margin-top: 20px; padding: 12px 22px; border-radius: 14px; background: #3a3630; color: #f3ead7; font: 800 38px/1 "Poppins", Arial, sans-serif; }
    .tv.on { background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; }
""", _b)


# ---- 8. What is Opus? model picker
models = [("Opus 5.5", "Kerja kompleks & berperingkat"), ("Sonnet 5.5", "Laju & seimbang"), ("Haiku 5.5", "Paling pantas")]


def _b(L):
    j = [j_pop("#op-q", L(74.7), 0.5, 1.3),
         j_to("#op-q", L(76.3), "y: -60, scale: 0.7, opacity: 0", 0.4, "power3.in"),
         j_up("#op-card", L(76.4), 0.55, 80)]
    for i in range(len(models)):
        j.append(j_up(f"#op-m{i}", fr(L(76.6) + 0.12 * i), 0.4, 30))
    j += [j_pop("#op-k1", L(78.9)), j_pop("#op-k2", L(79.6)),
          j_to("#op-m1, #op-m2", L(81.3), "opacity: 0.35", 0.4, "power2.out"),
          j_to("#op-m0", L(81.3), "scale: 1.06", 0.45, "back.out(2)"),
          j_pop("#op-tick", L(84.95), 0.4, 0.2), j_pop("#op-ver", L(84.95), 0.5, 1.3)]
    for t_, k in [(74.7, "impact"), (76.4, "whoosh"), (78.9, "pop"), (79.6, "pop"), (81.3, "pop"), (84.95, "sparkle")]:
        sfx(k, t_)
    return j


beat("b-opus", 74.67, 85.45, f"""
      <div id="op-q" class="big a" style="position:absolute; left:0; right:0; top:220px">Apa itu<br><span class="bx">Opus?</span></div>
      <div id="op-card" class="card mp a">
        <div class="mh">Pilih model</div>
        {"".join(f'<div id="op-m{i}" class="md a{" sel" if i == 0 else ""}"><div><div class="mn">{esc(n)}</div><div class="ms">{esc(s)}</div></div>{"<div id=op-tick class=" + chr(34) + "mt a" + chr(34) + ">" + I_CHECK + "</div>" if i == 0 else ""}</div>' for i, (n, s) in enumerate(models))}
      </div>
      <div class="row" style="position:absolute; left:0; right:0; top:560px">
        <div id="op-k1" class="chip on a">Kompleks</div><div id="op-k2" class="chip on a">Berperingkat</div>
      </div>
      <div id="op-ver" class="ver a">Claude <b>Opus 5.5</b></div>""", """
    .mp { position: absolute; left: 60px; right: 60px; top: 0; padding: 26px 26px 18px; }
    .mh { font: 700 28px/1 "Inter", Arial, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: #a99f8a; margin: 4px 0 18px 10px; }
    .md { display: flex; align-items: center; padding: 20px 22px; border-radius: 20px; margin-bottom: 10px; transform-origin: 50% 50%; }
    .md.sel { background: rgba(212,175,55,.12); border: 3px solid #d4af37; }
    .mn { font: 800 40px/1.1 "Poppins", Arial, sans-serif; color: #f3ead7; }
    .ms { font: 500 26px/1.3 "Inter", Arial, sans-serif; color: #a99f8a; }
    .mt { margin-left: auto; width: 60px; height: 60px; border-radius: 50%; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; padding: 12px; }
    .ver { position: absolute; left: 50%; top: 700px; margin-left: -260px; width: 520px; text-align: center; padding: 22px 0; border-radius: 999px;
           background: linear-gradient(160deg, #202024, #141417); border: 2px solid rgba(212,175,55,.6); color: #f3ead7; font: 600 46px/1 "Poppins", Arial, sans-serif; box-shadow: 0 18px 44px rgba(0,0,0,.35); }
    .ver b { color: #d4af37; font-weight: 800; }
""", _b)


# ---- 9. What Opus can do
abil = [("Faham arahan panjang", I_DOC, 86.0), ("Berfikir langkah demi langkah", I_LIST, 88.2), ("Siap dari mula hingga habis", I_CHECK, 90.1)]


def _b(L):
    j = []
    for i, (_, _, t_) in enumerate(abil):
        j.append(j_up(f"#ab-{i}", L(t_), 0.45, 50))
        sfx("pop", t_)
    j.append(j_pop("#ab-eye", L(92.6)))
    sfx("pop", 92.6)
    return j


beat("b-abil", 85.94, 94.27, f"""
      <div class="col" style="position:absolute; left:20px; right:20px; top:10px; gap:22px">
        {"".join(f'<div id="ab-{i}" class="card ab a"><span class="n">{i + 1}</span><span class="ic">{ic}</span><span>{esc(n)}</span></div>' for i, (n, ic, _) in enumerate(abil))}
      </div>
      <div class="row" style="position:absolute; left:0; right:0; top:620px"><div id="ab-eye" class="chip on a">{I_EYE}Tak perlu pantau</div></div>""", """
    .ab { width: 100%; display: flex; align-items: center; gap: 20px; padding: 30px 30px; font: 700 38px/1.15 "Poppins", Arial, sans-serif; }
    .ab .n { width: 70px; height: 70px; flex: none; border-radius: 20px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #fff; display: flex; align-items: center;
             justify-content: center; font: 800 40px/1 "Poppins", Arial, sans-serif; color: #141108; }
    .ab .ic { width: 48px; height: 48px; flex: none; color: #d4af37; }
    .ab .ic svg { width: 100%; height: 100%; }
""", _b)


# ---- 10. Perfect for multi-part video projects: idea -> script -> scenes -> subtitle
pipe = [("Idea", I_IDEA, 112.4), ("Skrip", I_DOC, 113.0), ("Babak", I_FILM, 114.3), ("Subtitle", I_CC, 116.0)]


def _b(L):
    j = [j_pop("#ps-t", L(101.4), 0.5, 1.3), j_fade("#ps-sub", L(103.4))]
    for i in range(4):
        j.append(j_pop(f"#ps-blk{i}", fr(L(103.6) + 0.1 * i), 0.4))
    j += [j_to("#ps-top", L(112.2), "y: -40, opacity: 0", 0.35, "power2.in"), j_fade("#ps-rail", L(112.3), 0.2)]
    for i, (_, _, t_) in enumerate(pipe):
        j.append(j_pop(f"#ps-n{i}", L(t_), 0.45))
        sfx("pop", t_)
        if i:
            j.append('    tl.to("#ps-fill", {width: %d, duration: 0.35, ease: "power2.out"}, %s);' % (int(608 * i / 3), fr(max(0, L(t_) - 0.2))))
    sfx("impact", 101.4)
    return j


beat("b-sesuai", 100.13, 116.66, f"""
      <div id="ps-top" style="position:absolute; left:0; right:0; top:60px">
        <div id="ps-t" class="big a">Sangat<br><span class="bx">sesuai</span></div>
        <div id="ps-sub" class="lbl a" style="margin-top:34px">Projek video banyak bahagian</div>
        <div class="row" style="margin-top:34px">{"".join(f'<div id="ps-blk{i}" class="blk a"></div>' for i in range(4))}</div>
      </div>
      <div id="ps-rail" class="rail a"><div class="tr"></div><div id="ps-fill" class="fl"></div>
        {"".join(f'<div id="ps-n{i}" class="nd a" style="left:{int(608 * i / 3)}px"><div class="cir">{ic}</div><div class="nl">{n}</div></div>' for i, (n, ic, _) in enumerate(pipe))}
      </div>""", """
    .blk { width: 150px; height: 110px; border-radius: 20px; background: rgba(212,175,55,.08); border: 2px solid rgba(212,175,55,.5); }
    .rail { position: absolute; left: 80px; width: 608px; top: 250px; height: 300px; }
    .rail .tr, .rail .fl { position: absolute; left: 0; top: 68px; height: 8px; border-radius: 4px; }
    .rail .tr { width: 608px; background: rgba(243,234,215,.18); }
    .rail .fl { width: 0; background: #d4af37; box-shadow: 0 0 20px rgba(212,175,55,.8); }
    .nd { position: absolute; top: 0; width: 0; }
    .cir { position: absolute; left: -72px; width: 144px; height: 144px; border-radius: 40px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; padding: 34px;
           box-shadow: 0 20px 50px rgba(0,0,0,.4); }
    .cir svg { width: 100%; height: 100%; }
    .nl { position: absolute; left: -110px; width: 220px; top: 170px; text-align: center; font: 800 36px/1 "Poppins", Arial, sans-serif; color: #fff; }
""", _b)


# ---- 11. Advantages intro
def _b(L):
    sfx("impact", 117.05)
    return [j_pop("#kl-t", L(117.05), 0.5, 1.3)] + [j_pop(f"#kl-n{i}", fr(L(117.3) + 0.12 * i), 0.4) for i in range(4)]


beat("b-kelebihan", 117.01, 118.07, f"""
      <div id="kl-t" class="big a" style="margin-top:120px">Kelebihan<br><span class="bx">Claude</span></div>
      <div class="row" style="margin-top:60px">{"".join(f'<div id="kl-n{i}" class="num a">{i + 1}</div>' for i in range(4))}</div>""", "", _b)


def adv(cid, t0, t1, n, title, inner, css, extra):
    def _b(L):
        sfx("whoosh", t0)
        return [j_pop(f"#{cid}-n", L(t0 + 0.05), 0.45), j_up(f"#{cid}-t", L(t0 + 0.15), 0.45, 40)] + extra(L)
    beat(cid, t0, t1, f"""
      <div class="row" style="gap:26px; justify-content:flex-start; margin-left:20px">
        <div id="{cid}-n" class="num a">{n}</div><div id="{cid}-t" class="ttl a">{title}</div>
      </div>
{inner}""", """
    .ttl { font: 800 60px/1.02 "Poppins", Arial, sans-serif; color: #fff; text-transform: uppercase; text-shadow: 0 8px 30px rgba(0,0,0,.35); }
""" + css, _b)


# ---- 12. 1: no expensive laptop, heavy work in the cloud
def _x(L):
    sfx("pop", 119.9); sfx("pop", 121.6); sfx("pop", 122.6)
    return [j_up("#a1-lap", L(119.9), 0.5), j_pop("#a1-x", L(120.7), 0.4, 1.5), j_pop("#a1-cl", L(121.6), 0.5),
            '    tl.fromTo("#a1-arr", {y: 30, opacity: 0}, {y: -30, opacity: 1, duration: 0.6, repeat: 2, ease: "power1.out"}, %s);' % L(121.9),
            j_pop("#a1-tag", L(122.6))]


adv("b-adv1", 118.85, 123.42, "1", "Tak perlu<br>laptop mahal", f"""
      <div id="a1-lap" class="card plap a"><div class="pr">RM 8,000</div><div class="pl">Laptop gaming</div><div id="a1-x" class="px a">{I_X}</div></div>
      <div id="a1-cl" class="cl a">{I_CLOUD}<div id="a1-arr" class="arr">{svg('<path d="M12 19V5M5 12l7-7 7 7"/>', w=3)}</div></div>
      <div class="row" style="position:absolute; left:0; right:0; top:700px"><div id="a1-tag" class="chip on a">{I_CLOUD}Kerja berat di cloud</div></div>""", """
    .plap { position: absolute; left: 40px; width: 330px; top: 300px; padding: 34px 28px; text-align: center; }
    .plap .pr { font: 800 54px/1 "Poppins", Arial, sans-serif; color: #f3ead7; }
    .plap .pl { font: 600 28px/1.3 "Inter", Arial, sans-serif; color: #a99f8a; margin-top: 10px; }
    .px { position: absolute; inset: -10px; color: #ff3b4e; } .px svg { width: 100%; height: 100%; }
    .cl { position: absolute; right: 30px; width: 300px; top: 250px; height: 300px; color: #fff; }
    .cl > svg { width: 100%; height: 100%; filter: drop-shadow(0 20px 40px rgba(0,0,0,.4)); }
    .arr { position: absolute; left: 115px; top: 150px; width: 70px; height: 70px; color: #fff; }
    .arr svg { width: 100%; height: 100%; }
""", _x)


# ---- 13. 2: plain language
def _x(L):
    sfx("pop", 125.3); sfx("pop", 128.9)
    return [j_up("#a2-u", L(125.3), 0.45, 40), j_up("#a2-c", L(128.9), 0.4, 40)]


adv("b-adv2", 123.74, 129.38, "2", "Guna bahasa<br>biasa", f"""
      <div id="a2-u" class="bub me a">Buang jeda, letak caption &amp; hook yang menarik</div>
      <div id="a2-c" class="bub ai a"><span class="m">{claude_mark(40)}</span>Baik, saya buat sekarang!</div>""", """
    .bub { position: absolute; max-width: 600px; padding: 26px 30px; border-radius: 30px; font: 600 36px/1.3 "Inter", Arial, sans-serif; }
    .bub.me { right: 20px; top: 300px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; border-bottom-right-radius: 8px; box-shadow: 0 20px 50px rgba(0,0,0,.35); }
    .bub.ai { left: 20px; top: 560px; background: rgba(212,175,55,.08); border: 2px solid rgba(212,175,55,.45); color: #fff; border-bottom-left-radius: 8px;
              display: flex; align-items: center; gap: 16px; }
""", _x)


# ---- 14. 3: a co-worker, not just a tool
def _x(L):
    for t_ in (155.3, 157.0, 157.5, 166.3):
        sfx("pop", t_)
    return [j_pop("#a3-p", L(155.3), 0.5), j_pop("#a3-plus", L(155.6), 0.4), j_pop("#a3-c", L(155.8), 0.5),
            j_pop("#a3-i0", L(157.0)), j_pop("#a3-i1", L(157.5)), j_pop("#a3-i2", L(166.3))]


adv("b-adv3", 152.40, 168.20, "3", "Rakan<br>sekerja", f"""
      <div class="row" style="position:absolute; left:0; right:0; top:290px; gap:40px">
        <div id="a3-p" class="av a">{I_USER}</div><div id="a3-plus" class="pl a">{I_PLUS}</div><div id="a3-c" class="av cv a">{claude_mark(120)}</div>
      </div>
      <div class="row" style="position:absolute; left:0; right:0; top:620px">
        <div id="a3-i0" class="chip on a">{I_IDEA}Idea</div><div id="a3-i1" class="chip on a">{I_DOC}Skrip</div><div id="a3-i2" class="chip on a">{I_FILM}Struktur</div>
      </div>""", """
    .av { width: 220px; height: 220px; border-radius: 60px; background: rgba(255,255,255,.05); border: 3px solid rgba(243,234,215,.35); color: #f3ead7; padding: 46px;
          display: flex; align-items: center; justify-content: center; }
    .av svg { width: 100%; height: 100%; }
    .av.cv { background: linear-gradient(160deg, #202024, #141417); border-color: rgba(212,175,55,.7); }
    .pl { width: 70px; height: 70px; color: #fff; } .pl svg { width: 100%; height: 100%; }
""", _x)


# ---- 15. 4: saves time (a day -> an hour)
def _x(L):
    sfx("pop", 171.4); sfx("impact", 173.8)
    return [j_up("#a4-d", L(171.4), 0.45, 40), j_pop("#a4-arr", L(172.7), 0.4),
            j_pop("#a4-h", L(173.8), 0.5, 1.4)]


adv("b-adv4", 169.01, 174.84, "4", "Jimat<br>masa", f"""
      <div class="row" style="position:absolute; left:0; right:0; top:330px; gap:30px">
        <div id="a4-d" class="tcard a"><div class="tv2">24j</div><div class="tl2">Dulu: sehari</div></div>
        <div id="a4-arr" class="ar2 a">{svg('<path d="M5 12h14M13 6l6 6-6 6"/>', w=3)}</div>
        <div id="a4-h" class="tcard on a"><div class="tv2">1j</div><div class="tl2">Sekarang: sejam</div></div>
      </div>""", """
    .tcard { width: 300px; padding: 40px 0 34px; border-radius: 34px; text-align: center; background: rgba(255,255,255,.05); border: 2px solid rgba(243,234,215,.3); color: #f3ead7; }
    .tcard.on { background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; box-shadow: 0 30px 70px rgba(0,0,0,.45); }
    .tv2 { font: 800 120px/1 "Poppins", Arial, sans-serif; }
    .tl2 { font: 700 30px/1.2 "Inter", Arial, sans-serif; margin-top: 12px; }
    .ar2 { width: 80px; height: 80px; color: #fff; } .ar2 svg { width: 100%; height: 100%; }
""", _x)


# ---- 16. Journey: Premiere -> KineMaster -> CapCut -> Claude
jour = [("icon-pr.png", "Premiere", 180.8), ("icon-kinemaster.png", "KineMaster", 182.3), ("icon-capcut.png", "CapCut", 183.3), (None, "Claude", 184.3)]


def _b(L):
    j = [j_pop("#jr-tag", L(178.9)), j_fade("#jr-rail", L(180.5), 0.2)]
    for i, (_, _, t_) in enumerate(jour):
        j.append(j_pop(f"#jr-n{i}", L(t_), 0.5))
        sfx("pop", t_)
        if i:
            j.append('    tl.to("#jr-fill", {height: %d, duration: 0.35, ease: "power2.out"}, %s);' % (int(150 * i), fr(max(0, L(t_) - 0.25))))
    j.append(j_to("#jr-n3", fr(L(184.3) + 0.5), "scale: 1.12", 0.4, "back.out(2)"))
    j.append(j_pop("#jr-one", L(185.6), 0.45))
    sfx("pop", 178.9)
    sfx("sparkle", 185.6)
    return j


beat("b-journey", 178.83, 186.48, f"""
      <div class="row"><div id="jr-tag" class="pill a">Kesimpulannya</div></div>
      <div id="jr-rail" class="jrail a"><div class="jt"></div><div id="jr-fill" class="jf"></div>
        {"".join(f'<div id="jr-n{i}" class="jn a" style="top:{150 * i}px">' + (f'<div class="ji"><img src="assets/images/{img}" alt=""></div>' if img else f'<div class="ji cj">{claude_mark(78)}</div>') + f'<div class="jl">{n}</div></div>' for i, (img, n, _) in enumerate(jour))}
      </div>
      <div id="jr-one" class="pill a" style="position:absolute; left:50%; top:760px; transform:translateX(-50%); font-size:34px">1 pelajaran</div>""", """
    .jrail { position: absolute; left: 150px; top: 110px; width: 500px; height: 560px; }
    .jt, .jf { position: absolute; left: 56px; top: 60px; width: 8px; border-radius: 4px; }
    .jt { height: 450px; background: rgba(243,234,215,.18); }
    .jf { height: 0; background: #d4af37; box-shadow: 0 0 18px rgba(212,175,55,.8); }
    .jn { position: absolute; left: 0; display: flex; align-items: center; gap: 30px; transform-origin: 60px 60px; }
    .ji { width: 120px; height: 120px; border-radius: 32px; overflow: hidden; background: #fff; box-shadow: 0 16px 40px rgba(0,0,0,.4); }
    .ji img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .ji.cj { display: flex; align-items: center; justify-content: center; }
    .jl { font: 800 48px/1 "Poppins", Arial, sans-serif; color: #fff; text-shadow: 0 6px 20px rgba(0,0,0,.35); }
""", _b)


# ---- 17. Not a trend: easiest, fastest, best -> Claude is the answer
def _b(L):
    j = [j_pop("#tr-t", L(186.75), 0.5, 1.3),
         '    tl.fromTo("#tr-line", {scaleX: 0}, {scaleX: 1, duration: 0.35, ease: "power3.out"}, %s);' % L(187.7),
         j_to("#tr-top", L(188.9), "y: -40, scale: 0.75, opacity: 0", 0.4, "power3.in"),
         j_pop("#tr-c0", L(190.8)), j_pop("#tr-c1", L(191.5)), j_pop("#tr-c2", L(192.9)),
         j_to("#tr-chips", L(193.9), "y: -40, opacity: 0", 0.35, "power2.in"),
         j_pop("#tr-ans", L(194.0), 0.6, 0.5),
         '    tl.fromTo("#tr-ans svg", {rotation: -120}, {rotation: 0, duration: 1.1, ease: "expo.out"}, %s);' % L(194.0),
         j_pop("#tr-lbl", L(195.4), 0.4)]
    for t_, k in [(186.75, "impact"), (187.7, "whoosh"), (190.8, "pop"), (191.5, "pop"), (192.9, "pop"), (194.0, "sparkle"), (195.4, "impact")]:
        sfx(k, t_)
    return j


beat("b-trend", 186.70, 196.49, f"""
      <div id="tr-top" style="position:absolute; left:0; right:0; top:120px">
        <div id="tr-t" class="big a">Bukan ikut<br><span class="bx tw">trend<i id="tr-line" class="line"></i></span></div>
      </div>
      <div id="tr-chips" class="col" style="position:absolute; left:0; right:0; top:120px; gap:26px">
        <div id="tr-c0" class="chip on a big2">Paling mudah</div><div id="tr-c1" class="chip on a big2">Paling cepat</div><div id="tr-c2" class="chip on a big2">Paling bagus</div>
      </div>
      <div id="tr-ans" class="ans a">{claude_mark(200)}<div class="aw">Claude</div></div>
      <div id="tr-lbl" class="pill a" style="position:absolute; left:50%; top:620px; transform:translateX(-50%); font-size:36px">Jawapannya</div>""", """
    .tw { position: relative; }
    .line { position: absolute; left: -10px; right: -10px; top: 50%; height: 12px; margin-top: -6px; border-radius: 6px; background: #ff3b4e;
            transform-origin: 0 50%; transform: rotate(-6deg); }
    .big2 { font-size: 54px; padding: 24px 44px; }
    .ans { position: absolute; left: 50%; top: 100px; margin-left: -240px; width: 480px; height: 460px; border-radius: 60px; background: linear-gradient(160deg, #202024, #141417); border: 2px solid rgba(212,175,55,.6);
           display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 20px; box-shadow: 0 40px 100px rgba(0,0,0,.5); }
    .aw { font: 600 92px/1 Georgia, "Times New Roman", serif; color: #f3ead7; }
""", _b)


# ---- 18. Your turn: old app or Claude? comment, then Follow / Like / Comment / Share / Save
SOC = [("Follow", I_FOLLOW), ("Like", I_HEART), ("Comment", I_CHAT),
       ("Share", svg('<path d="M14 5l7 7-7 7M21 12H9a6 6 0 0 0-6 6"/>')), ("Save", svg('<path d="M6 3h12v18l-6-4-6 4z"/>'))]
SOC_T = [214.95, 216.02, 216.45, 216.95, 217.75]
def _b(L):
    j = [j_pop("#ct-q", L(197.15), 0.5, 1.3),
         j_to("#ct-q", L(198.7), "y: -30, scale: 0.7, opacity: 0", 0.35, "power3.in"),
         j_up("#ct-o0", L(199.6), 0.45, 40), j_up("#ct-o1", L(201.3), 0.45, 40),
         j_to("#ct-opts", L(202.6), "y: -40, opacity: 0", 0.35, "power2.in"),
         j_up("#ct-box", L(202.75), 0.5, 60),
         '    tl.fromTo("#ct-type", {width: 0}, {width: 470, duration: 1.4, ease: "steps(24)"}, %s);' % fr(L(202.75) + 0.4),
         j_to("#ct-box", fr(L(213.75) - 0.3), "y: -40, opacity: 0", 0.3, "power2.in"),
         j_pop("#ct-jl", L(213.8), 0.5, 1.3)]
    end_t = fr(T(C(219.88)) - T(C(197.12)) + 0.15)
    for i, t_ in enumerate(SOC_T):
        j.append(j_pop(f"#ct-s{i}", L(t_), 0.45, 0.4))
        j.append(j_to(f"#ct-s{i} .si", fr(L(t_) + 0.45), "boxShadow: '0 0 0 6px rgba(212,175,55,.35), 0 20px 50px rgba(0,0,0,.5)'", 0.3, "power2.out"))
        sfx("pop", t_, 0.26)
    j += [j_up("#ct-tag", L(218.3), 0.5, 30),
          j_to("#ct-jl, #ct-soc, #ct-tag", end_t, "y: -80, opacity: 0", 0.35, "power2.in"),
          j_pop("#ct-brand", fr(end_t + 0.25), 0.7, 0.4),
          '    tl.fromTo("#ct-shine", {x: -700}, {x: 700, duration: 1.1, ease: "power2.inOut"}, %s);' % fr(end_t + 0.65)]
    for t_, k in [(197.15, "impact"), (199.6, "pop"), (201.3, "pop"), (202.75, "whoosh"), (213.8, "impact")]:
        sfx(k, t_)
    SFX_ADD.append({"file": "sparkle.mp3", "at": T(C(197.12)) + end_t + 0.25, "lead": 0.0, "dur": 1.8, "vol": 0.22})
    return j


beat("b-cta", 197.12, None, f"""
      <div id="ct-q" class="big a" style="position:absolute; left:0; right:0; top:180px">Anda<br><span class="bx">pula?</span></div>
      <div id="ct-opts" class="col" style="position:absolute; left:40px; right:40px; top:120px; gap:24px">
        <div id="ct-o0" class="card opt a"><span class="rb"></span>Masih aplikasi lama</div>
        <div id="ct-o1" class="card opt on a"><span class="rb on">{I_CHECK}</span>Dah cuba Claude</div>
      </div>
      <div id="ct-box" class="card cbox a">
        <div class="ch2">{I_CHAT}<span>Komen</span></div>
        <div class="in"><div id="ct-type" class="type2">Saya dah cuba Claude!</div></div>
      </div>
      <div id="ct-jl" class="big a" style="position:absolute; left:0; right:0; top:60px; font-size:88px">Jangan <span class="bx">lupa!</span></div>
      <div id="ct-soc" class="soc">
        {"".join(f'<div id="ct-s{i}" class="sc a"><div class="si">{ic}</div><div class="sl">{n}</div></div>' for i, (n, ic) in enumerate(SOC))}
      </div>
      <div id="ct-tag" class="tag2 a">agar tidak terlepas tips<br>yang <b>bermanfaat</b> ini</div>
      <div id="ct-brand" class="endb a"><img id="ct-logo" src="assets/images/logo-full.png" alt="Syafiq Studio"><div id="ct-shine" class="shine"></div></div>""", """
    .opt { display: flex; align-items: center; gap: 24px; width: 100%; padding: 32px 34px; font: 700 42px/1.1 "Poppins", Arial, sans-serif; }
    .opt.on { border: 4px solid #fff; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; box-shadow: 0 0 0 8px rgba(255,255,255,.3), 0 30px 80px rgba(0,0,0,.4); }
    .rb { width: 56px; height: 56px; flex: none; border-radius: 50%; border: 4px solid #5b574d; padding: 6px; }
    .rb.on { border: none; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; padding: 10px; }
    .cbox { position: absolute; left: 40px; right: 40px; top: 160px; padding: 30px; }
    .ch2 { display: flex; align-items: center; gap: 14px; font: 800 40px/1 "Poppins", Arial, sans-serif; color: #f3ead7; }
    .ch2 svg { width: 46px; height: 46px; color: #d4af37; }
    .cbox .in { margin-top: 22px; height: 74px; padding: 0 22px; border-radius: 20px; background: #222227; display: flex; align-items: center; overflow: hidden; }
    .type2 { white-space: nowrap; overflow: hidden; font: 600 34px/1 "Inter", Arial, sans-serif; color: #f3ead7; border-right: 3px solid #d4af37; }
    .fol { position: absolute; left: 50%; top: 200px; margin-left: -230px; width: 460px; display: flex; align-items: center; justify-content: center; gap: 20px;
           padding: 34px 0; border-radius: 999px; background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); color: #141108; font: 800 72px/1 "Poppins", Arial, sans-serif; text-transform: uppercase;
           box-shadow: 0 0 0 10px rgba(255,255,255,.3), 0 30px 80px rgba(0,0,0,.45); }
    .fol svg { width: 80px; height: 80px; }
    .soc { position: absolute; left: 0; right: 0; top: 270px; display: flex; justify-content: center; gap: 16px; }
    .sc { display: flex; flex-direction: column; align-items: center; gap: 14px; }
    .si { width: 132px; height: 132px; border-radius: 36px; padding: 32px; color: #141108;
          background: linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%); box-shadow: 0 20px 50px rgba(0,0,0,.5); }
    .si svg { width: 100%; height: 100%; }
    .sl { font: 800 28px/1 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .04em; }
    .tag2 { position: absolute; left: 0; right: 0; top: 520px; text-align: center; font: 700 46px/1.25 "Poppins", Arial, sans-serif; color: #f3ead7; }
    .tag2 b { color: #e2bf5a; }
    .endb { position: absolute; left: 84px; width: 600px; top: -60px; height: 668px; overflow: hidden; }
    .endb img { width: 600px; display: block; }
    .shine { position: absolute; top: -100px; left: 150px; width: 160px; height: 900px; transform: rotate(18deg);
             background: linear-gradient(90deg, rgba(255,240,200,0), rgba(255,240,200,.22), rgba(255,240,200,0)); mix-blend-mode: screen; }
    .ebm { width: 220px; height: 220px; border-radius: 60px; background: #fff; display: flex; align-items: center; justify-content: center;
           box-shadow: 0 30px 80px rgba(0,0,0,.5); }
    .ebm svg { width: 150px; height: 150px; fill: #1645f0; }
    .ebt { font: 700 64px/1 "Poppins", Arial, sans-serif; color: #fff; letter-spacing: .16em; text-shadow: 0 8px 30px rgba(0,0,0,.4); }
    .ebt b { font-weight: 800; }
""", _b)

