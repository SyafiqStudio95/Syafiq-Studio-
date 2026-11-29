# Syafiq Gold voice-over layer, part 2/2: name lower-third on the face clip (E["style"]["lower3"]),
# hook flash + letterbox bars (hookfx), gold light sweep at every beat change (vo-fx), then merges
# the beats' SFX into E["sfx"]. Run AFTER the beats.

# ---------------------------------------------------------------- face section: name lower-third + hook flash
STYLE = E.get("style", {})
L3 = STYLE.get("lower3")  # {"in": ["c1", 5.95], "out": ["c1", 8.34], "name": "SYAFIQ STUDIO", "role": "Video Editor"}; omit = no lower-third
if L3:
  l3a, l3b = T(L3["in"]), T(L3["out"])
  l3d = fr(l3b - l3a + 0.3)
  scenes["lower3"] = (l3a, l3d, scene("lower3", """
      .l3 { position: absolute; left: 120px; top: 985px; display: flex; align-items: center; gap: 22px; padding: 18px 34px 18px 18px;
            border-radius: 26px; background: linear-gradient(160deg, rgba(24,22,20,.92), rgba(12,12,13,.92)); border: 1.5px solid rgba(212,175,55,.55);
            box-shadow: 0 20px 60px rgba(0,0,0,.5); overflow: hidden; }
      .l3 img { width: 92px; height: auto; display: block; }
      .l3 .n { font: 800 44px/1.05 "Poppins", Arial, sans-serif; color: #f3ead7; letter-spacing: .06em; }
      .l3 .r { font: 700 26px/1.2 "Inter", Arial, sans-serif; color: #d4af37; letter-spacing: .22em; text-transform: uppercase; margin-top: 8px; }
      .l3 .bar { position: absolute; left: 0; top: 0; bottom: 0; width: 6px; background: linear-gradient(#f3d98b, #a8842c); }
      .l3 .gl { position: absolute; top: -40px; left: -200px; width: 120px; height: 300px; transform: rotate(20deg);
                background: linear-gradient(90deg, rgba(255,240,200,0), rgba(255,240,200,.28), rgba(255,240,200,0)); }
  """, f"""    <div id="l3" class="l3"><div class="bar"></div><img src="assets/images/logo-cam.png" alt="">
        <div><div class="n">{esc(L3.get("name", "SYAFIQ STUDIO"))}</div><div class="r">{esc(L3.get("role", "Video Editor"))}</div></div><div id="l3g" class="gl"></div></div>""",
      f"""    tl.fromTo("#l3", {{opacity: 0, x: -80, clipPath: "inset(0 100% 0 0 round 26px)"}}, {{opacity: 1, x: 0, clipPath: "inset(0 0% 0 0 round 26px)", duration: 0.6, ease: "expo.out"}}, 0.05);
      tl.fromTo("#l3g", {{x: 0}}, {{x: 900, duration: 0.9, ease: "power2.inOut"}}, 0.5);
      tl.to("#l3", {{opacity: 0, x: -40, duration: 0.3, ease: "power2.in"}}, {fr(l3d - 0.32)});""", l3d))
  SFX_ADD.append({"file": "whoosh.mp3", "at": L3["in"], "lead": 0.13, "dur": 0.57, "vol": 0.22})
_slam = [l for l in E.get("hook", {}).get("lines", []) if l.get("style") == "slam"]
FLASH = round(_slam[0]["in"] - 0.04, 2) if _slam else None  # white-gold flash right before the slam word
scenes["hookfx"] = (0, 2.2, scene("hookfx", """
    #fl { position: absolute; inset: 0; background: radial-gradient(circle at 50% 45%, rgba(255,246,220,.95), rgba(243,217,139,.5) 45%, rgba(0,0,0,0) 80%); opacity: 0; }
    #bars i { position: absolute; left: 0; right: 0; height: 120px; background: #000; }
""", '    <div id="fl"></div><div id="bars"><i id="bt" style="top:0"></i><i id="bb" style="bottom:0"></i></div>',
    (f"""    tl.fromTo("#fl", {{opacity: 0}}, {{opacity: 0.85, duration: 0.05, ease: "none"}}, {FLASH});
    tl.to("#fl", {{opacity: 0, duration: 0.35, ease: "power2.out"}}, {round(FLASH + 0.05, 2)});
""" if FLASH is not None else "") + """    tl.fromTo("#bt", {y: -120}, {y: 0, duration: 0.4, ease: "expo.out"}, 0);
    tl.fromTo("#bb", {y: 120}, {y: 0, duration: 0.4, ease: "expo.out"}, 0);
    tl.to("#bt", {y: -120, duration: 0.3, ease: "power2.in"}, 1.85);
    tl.to("#bb", {y: 120, duration: 0.3, ease: "power2.in"}, 1.85);""", 2.2))

# ---------------------------------------------------------------- transition light sweep at each beat change
fx_d = fr(vb - va)
fx_js = []
for k, st in enumerate(sorted(set(BEAT_STARTS))):
    t0 = fr(max(0, st - va - 0.12))
    fx_js.append(f'    tl.fromTo("#sw", {{x: -1500, opacity: 1}}, {{x: 1500, opacity: 1, duration: 0.55, ease: "power2.inOut", immediateRender: false}}, {t0});')
    fx_js.append(f'    tl.set("#sw", {{opacity: 0}}, {fr(t0 + 0.56)});')
scenes["vo-fx"] = (va, fx_d, scene("vo-fx", """
    #sw { position: absolute; top: -400px; left: 240px; width: 600px; height: 2700px; opacity: 0; transform-origin: 50% 50%;
          background: linear-gradient(90deg, rgba(243,217,139,0) 0%, rgba(243,217,139,.10) 40%, rgba(255,244,214,.32) 50%, rgba(243,217,139,.10) 60%, rgba(243,217,139,0) 100%);
          rotate: 16deg; }
""", '    <div id="sw"></div>', "\n".join(fx_js), fx_d))

E["sfx"] = list(E["sfx"]) + SFX_ADD
