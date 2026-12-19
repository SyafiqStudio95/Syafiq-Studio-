#!/usr/bin/env python3
"""Build amil-sah/index.html: MUST cream-infographic restyle of the LZS video
"Saluran Bayaran: Melalui Amil Sah", over its original voice-over.
Same house style as the "Tahun 1 ke Universiti" MUST film.  Run: python3 amil-sah/tools/build.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "tools/base.css").read_text()

VO_END = 56.2          # VO cut (fade out 55.85-56.2)
REVEAL = 6.0           # logo_reveal.mp4
END = 8.0              # end card
DUR = round(VO_END + REVEAL + END, 2)

# ---- scenes: (id, start, end, chapter label) -------------------------------------------
SC = [
    ("s1", 0.0, 7.0, "ZAKAT IALAH IBADAH"),
    ("s2", 7.0, 14.0, "AT-TAUBAH : 103"),
    ("s3", 14.0, 23.8, "AMIL YANG DILANTIK"),
    ("s4", 23.8, 36.8, "FATWA · 01 / 02"),
    ("s5", 36.8, 44.2, "FATWA · 02 / 02"),
    ("s6", 44.2, 48.5, "CARA YANG SAH"),
    ("s7", 48.5, 52.2, "SAH & SAMPAI"),
    ("s8", 52.2, VO_END, "TUNAIKAN ZAKAT"),
]

# ---- captions: (start, html) ; end = next start, or explicit block end ----------------
K = lambda s: f'<span class="kw">{s}</span>'
CAPS = [
    (0.10, f"Zakat ialah {K('ibadah')}."), (2.02, "Dalam Al-Quran, Allah"),
    (4.24, "memerintahkan Rasulullah"), (5.64, f"untuk {K('mengambilnya')}."),
    (7.04, "“Ambillah zakat"), (8.34, "dari harta mereka,"),
    (9.36, f"dan {K('doakanlah')} mereka.”"), (11.58, "Surah At-Taubah, ayat 103."), (13.6, None),
    (14.10, "Sebab itu, zakat"), (15.98, f"{K('dikutip')} dan {K('diagihkan')}"),
    (17.42, "secara rasmi"), (18.24, f"oleh {K('amil yang dilantik')}."),
    (19.76, "Di Selangor, amil dilantik"), (21.90, f"oleh {K('Majlis Agama')}"),
    (23.10, f"{K('Islam Selangor')}."),
    (23.86, "Pada tahun 2025,"), (26.04, f"Jawatankuasa {K('Fatwa')}"),
    (27.38, "Negeri Selangor memutuskan:"), (29.26, "Kutipan atau agihan zakat"),
    (31.12, "oleh individu atau badan"), (32.90, f"yang {K('tidak diberi kuasa')}"),
    (34.12, f"adalah {K('tidak sah')}"), (35.60, "mengikut hukum syarak."),
    (36.86, "Dan zakat yang dibayar"), (38.48, "kepada mereka"),
    (39.00, f"juga {K('tidak sah')}."), (40.74, "Pembayarnya masih"),
    (41.80, f"{K('belum terlepas')}"), (42.88, "daripada kewajipan zakat."),
    (44.26, f"Mahu menyalurkan {K('sendiri')}?"), (45.88, f"Ada {K('cara yang sah')}."),
    (47.28, f"Melalui {K('wakalah')}."), (48.60, f"Pastikan zakat anda {K('sah')}"),
    (50.26, "dan sampai kepada"), (51.30, f"yang {K('berhak')}."),
    (52.28, f"{K('Tunaikan zakat')} anda"), (53.70, "di Lembaga Zakat Selangor."), (55.85, None),
]

# ---- icons (200x200, stroked) ---------------------------------------------------------
def ico(paths):
    return ('<svg class="ico" viewBox="0 0 200 200"><g fill="none" stroke="currentColor" stroke-width="11" '
            f'stroke-linejoin="round" stroke-linecap="round">{paths}</g></svg>')
I_BOOK = ico('<path d="M100 58 Q66 42 28 48 V160 Q66 156 100 172 Q134 156 172 160 V48 Q134 42 100 58 Z"/><path d="M100 58 V172"/>')
I_HANDS = ico('<path d="M40 150 V96 Q40 80 56 80 H70 V44 Q70 32 82 32 Q94 32 94 44 V104"/>'
              '<path d="M160 150 V96 Q160 80 144 80 H130 V44 Q130 32 118 32 Q106 32 106 44 V104"/><path d="M28 170 H172"/>')
I_MOSQUE = ico('<path d="M50 170 V104 Q50 64 100 50 Q150 64 150 104 V170 Z"/><path d="M100 50 V22"/><path d="M90 30 Q100 18 110 30"/>'
               '<path d="M22 170 V86 M178 170 V86"/><path d="M14 170 H186"/><path d="M86 170 V136 Q100 120 114 136 V170"/>')
I_SCROLL = ico('<path d="M50 30 H150 V150 Q150 172 128 172 H40 Q60 172 60 150 V40"/><path d="M50 30 Q36 30 36 46 V58 H60"/>'
               '<path d="M84 70 H126 M84 96 H126 M84 122 H112"/>')
I_PERSON = ico('<circle cx="100" cy="62" r="30"/><path d="M40 176 Q40 112 100 112 Q160 112 160 176"/>')
I_COIN = ico('<ellipse cx="100" cy="60" rx="62" ry="24"/><path d="M38 60 V100 Q38 124 100 124 Q162 124 162 100 V60"/>'
             '<path d="M38 100 V140 Q38 164 100 164 Q162 164 162 140 V100"/>')
I_CHECK = ico('<path d="M40 104 L82 146 L162 58"/>')
I_HEART = ico('<path d="M100 170 Q22 116 22 70 Q22 36 58 36 Q86 36 100 64 Q114 36 142 36 Q178 36 178 70 Q178 116 100 170 Z"/>')
I_QUOTE = ('<svg class="ico" viewBox="0 0 200 200"><path fill="currentColor" d="M28 150 V104 Q28 52 80 40 L86 60 Q58 70 58 98 H84 V150 Z'
           'M114 150 V104 Q114 52 166 40 L172 60 Q144 70 144 98 H170 V150 Z"/></svg>')

HTML = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    {CSS}
    <style>
      .quote {{ width:150px; height:150px; margin:0 auto; color:var(--gold); }}
      .ayat {{ font:800 58px/1.18 "Poppins",sans-serif; text-align:center; color:var(--ink); }}
      .ayat em {{ font-style:normal; color:var(--green); }}
      .ayat .r {{ color:var(--red); }}
      .vflow {{ display:flex; flex-direction:column; align-items:center; margin-top:30px; }}
      .vflow .box {{ min-width:420px; }}
      .varrow {{ width:6px; height:84px; background:var(--line); position:relative; transform-origin:50% 0; margin:6px 0 20px; }}
      .varrow::after {{ content:""; position:absolute; left:-11px; bottom:-16px; border:14px solid transparent; border-top:20px solid var(--line); border-bottom:0; }}
      .varrow span {{ position:absolute; left:26px; top:22px; font-size:22px; color:var(--red); white-space:nowrap; }}
      .kids {{ display:flex; gap:26px; margin-top:22px; }}
      .kids .box {{ min-width:0; width:200px; }}
      .big.amil {{ font-size:64px; }}
      .rul {{ font:800 40px/1.22 "Poppins",sans-serif; color:var(--ink); text-align:left; }}
      .rul .r {{ color:var(--red); }}
      .sah {{ display:inline-block; border:6px solid var(--red); color:var(--red); background:#fff; padding:12px 30px; font-size:52px; transform:rotate(-6deg); }}
      .ok {{ display:inline-block; border:5px solid var(--green); color:var(--green); background:#fff; padding:10px 24px; font-size:30px; transform:rotate(-4deg); }}
      .coinx {{ width:150px; height:150px; margin:24px auto 0; position:relative; color:var(--navy); }}
      .coinx .strike {{ left:-10px; right:-10px; top:48%; transform:rotate(-28deg); transform-origin:50% 50%; }}
      .warn {{ margin-top:24px; }}
      .warn .body {{ text-align:left; }}
      .warn .big {{ font-size:44px; color:var(--ink); }}
      .warn .big .r {{ color:var(--red); }}
      .wk {{ margin-top:40px; }}
      .wk .box b {{ font-size:40px; }}
      .chk .num {{ background:#c8ccd6; }}
      .chk .num.on {{ background:var(--green); }}
      .chk .item .mono {{ color:inherit; opacity:.75; }}
      #src1, #src2 {{ position:absolute; left:70px; right:70px; top:1030px; z-index:30; text-align:center; font-size:19px; line-height:1.4; color:#7a808c; opacity:0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="30" data-width="1080" data-height="1920">
      <div class="paper"></div>

      <div id="hdr">
        <img src="assets/images/logo.png" alt="" />
        <div class="who mono"><b>MUST</b> · Penolong Amil<br/>Bertauliah Zakat Selangor</div>
        <div id="chap" class="mono">{''.join(f'<span id="ch_{i}">{lab}</span>' for i, _, _, lab in SC)}</div>
      </div>
      <div id="rule"></div>

      <!-- S1 zakat ialah ibadah -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Siri Zakat · Saluran Bayaran</small><strong>Zakat ialah ibadah.</strong></div>
        <div class="hero" id="s1h" style="color:var(--green);width:180px;height:180px;margin-top:26px">{I_BOOK}</div>
        <div class="card" id="s1card" style="margin-top:26px">
          <div class="bar mono">Dalam Al-Quran</div>
          <div class="body"><div class="big" style="font-size:40px;color:var(--ink)">Allah memerintahkan Rasulullah untuk <span style="color:var(--red)">mengambilnya</span></div></div>
        </div>
      </div>

      <!-- S2 at-taubah 103 -->
      <div id="s2" class="scene">
        <div class="quote" id="s2q">{I_QUOTE}</div>
        <div class="ayat" id="s2l1" style="margin-top:20px">Ambillah <em>zakat</em><br/>dari harta mereka…</div>
        <div class="ayat" id="s2l2" style="margin-top:34px">dan <span class="r">doakanlah</span> mereka.</div>
        <div style="text-align:center;margin-top:44px"><span class="stamp mono" id="s2s" style="font-size:30px">Surah At-Taubah : 103</span></div>
      </div>

      <!-- S3 amil yang dilantik -->
      <div id="s3" class="scene">
        <div class="lbl" id="s3a"><small class="mono">Dikutip &amp; diagih secara rasmi oleh</small><strong>Amil yang dilantik</strong></div>
        <div class="vflow">
          <div class="box navy" id="s3m"><small class="mono">Majlis Agama Islam Selangor</small><b>MAIS</b></div>
          <div class="varrow" id="s3ar"><span class="mono">Melantik</span></div>
          <div class="box green" id="s3amil"><small class="mono" id="s3lzs">Lembaga Zakat Selangor</small><b style="font-size:56px">AMIL</b></div>
          <div class="kids">
            <div class="box" id="s3k1"><small class="mono">Rasmi</small><b>Kutip</b></div>
            <div class="box" id="s3k2"><small class="mono">Rasmi</small><b>Agih</b></div>
          </div>
        </div>
      </div>

      <!-- S4 fatwa 01 -->
      <div id="s4" class="scene">
        <div class="lbl navy" id="s4a"><small class="mono">Jawatankuasa Fatwa memutuskan · 2025</small><strong>Fatwa Negeri Selangor</strong></div>
        <div class="row" id="s4r" style="margin-top:40px;align-items:stretch">
          <div class="num">1</div>
          <div class="card" style="flex:1"><div class="body" style="text-align:left;padding:20px 26px">
            <div class="rul">Kutipan atau agihan zakat oleh individu atau badan yang <span class="r">tidak diberi kuasa</span></div>
          </div></div>
        </div>
        <div style="text-align:center;margin-top:44px"><span class="sah mono" id="s4x">Tidak sah</span></div>
      </div>

      <!-- S5 fatwa 02 -->
      <div id="s5" class="scene">
        <div class="row" id="s5r" style="align-items:stretch;margin-top:0">
          <div class="num">2</div>
          <div class="card" style="flex:1"><div class="body" style="text-align:left;padding:24px 28px">
            <div class="rul">Zakat yang dibayar kepada mereka juga <span class="r">tidak sah</span></div>
          </div></div>
        </div>
        <div class="coinx" id="s5c">{I_COIN}<div class="strike" id="s5st"></div></div>
        <div class="card warn" id="s5w">
          <div class="bar mono">Pembayarnya</div>
          <div class="body"><div class="big"><span class="r">Belum terlepas</span> daripada kewajipan zakat</div></div>
        </div>
      </div>

      <!-- S6 cara yang sah -->
      <div id="s6" class="scene">
        <div class="lbl red" id="s6a"><small class="mono">Soalan</small><strong>Mahu menyalurkan sendiri?</strong></div>
        <div style="text-align:center;margin-top:50px"><span class="ok mono" id="s6s">Ada cara yang sah</span></div>
        <div class="flow wk">
          <div class="box" id="s6b1"><small class="mono">Pembayar</small><b>Anda</b></div>
          <div class="arrow" id="s6ar"></div>
          <div class="box green" id="s6b2"><small class="mono">Melalui</small><b>Wakalah</b></div>
        </div>
        <div class="hero" id="s6h" style="width:170px;height:170px;margin-top:30px;color:var(--green)">{I_HANDS}</div>
      </div>

      <!-- S7 sah & sampai -->
      <div id="s7" class="scene">
        <div class="lbl green" id="s7a"><small class="mono">Pastikan zakat anda</small><strong>Sah &amp; sampai</strong></div>
        <div class="tl5 chk" style="margin-top:30px">
          <div class="row" id="s7r1"><div class="num" id="s7n1">{I_CHECK}</div><div class="item" id="s7i1">Sah <span class="mono">Melalui amil</span></div></div>
          <div class="row" id="s7r2"><div class="num" id="s7n2">{I_HEART}</div><div class="item" id="s7i2">Sampai <span class="mono">Kepada yang berhak</span></div></div>
        </div>
        <div class="heart" id="s7p">
          <div>{I_PERSON}</div><div>{I_PERSON}</div><div>{I_PERSON}</div><div>{I_PERSON}</div>
        </div>
      </div>

      <!-- S8 tunaikan -->
      <div id="s8" class="scene">
        <div class="lbl red" id="s8a"><small class="mono">Jom</small><strong>Tunaikan zakat anda</strong></div>
        <div class="flow" style="margin-top:70px">
          <div class="box navy" id="s8b1"><small class="mono">Lembaga</small><b>Zakat Selangor</b></div>
          <div class="arrow" id="s8ar"></div>
          <div class="box green" id="s8b2"><small class="mono">Penolong Amil</small><b>MUST</b></div>
        </div>
        <div style="text-align:center;margin-top:50px"><span class="stamp mono" id="s8s">Saluran yang sah</span></div>
      </div>

      <div id="src1" class="mono" data-layout-ignore>Al-Quran, Surah At-Taubah (9:103), petikan terjemahan</div>
      <div id="src2" class="mono" data-layout-ignore>Sumber: Warta Kerajaan Negeri Selangor,<br/>Sel. P.U. 7 (30 Januari 2025)</div>
      <div id="caps">CAPS_HTML</div>

      <div id="host"><img src="assets/images/pengetua.png" alt="" /></div>
      <div id="tag" class="mono" data-layout-allow-safe-zone>Pengetua<b>MUST</b></div>

      <div id="revealcam"><video id="reveal" class="clip" src="assets/video/logo_reveal.mp4" data-start="{VO_END}" data-duration="{REVEAL}" data-media-start="0" data-has-audio="true" data-volume="0.7" data-track-index="1" playsinline></video></div>
      <div id="revealTxt"><div class="mono">Salurkan zakat melalui</div><h2>Madrasah Uthmaniyah<br/>Smart Tahfiz</h2></div>
      <div id="revealBadge"><span>Penolong Amil Bertauliah</span><div class="mono" style="color:#fff;font-size:32px;line-height:1.35;margin-top:24px">Dilantik rasmi oleh<br/>Lembaga Zakat Selangor</div></div>

      <div id="endc">
        <img class="logo" id="e_logo" src="assets/images/logo.png" alt="" />
        <div class="name" id="e_name">Madrasah Uthmaniyah<br/>Smart Tahfiz (MUST)</div>
        <div class="pct" id="e_pct"><div>2.5%<small>sahaja</small></div></div>
        <div class="card amil" id="e_amil">
          <div class="bar mono">Penolong Amil Bertauliah</div>
          <div class="body"><div class="big">Dilantik rasmi oleh<br/>Lembaga Zakat Selangor</div>
          <div class="sub">Zakat anda <b>sah</b>, dan sampai<br/>kepada yang berhak</div></div>
        </div>
        <div class="contact">
          <div class="crow" id="e_c1"><div class="k mono">Hubungi</div><div class="v">Ustaz Abdul Baith<small>011-1521 3259</small></div></div>
          <div class="crow" id="e_c2"><div class="k mono">Hubungi</div><div class="v">Ustaz Firas<small>011-2069 3250</small></div></div>
          <div class="crow" id="e_c3"><div class="k mono">E-mel</div><div class="v">mutahfiz@gmail.com</div></div>
        </div>
        <div class="jom" id="e_jom">Jom sucikan harta,<br/><span>suburkan pahala!</span></div>
      </div>

      <div id="wipe"></div>

      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="{VO_END}" data-media-start="0" data-volume="1" data-track-index="0"></audio>
SFX_HTML
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const E = "expo.out", B = "back.out(1.7)";
      const IN = (sel, t, from, d) => {{ const f = Object.assign({{opacity:0, y:40}}, from || {{}}); const kr = f.keepRot; delete f.keepRot; tl.set(sel, {{opacity:0}}, 0); return tl.fromTo(sel, f, {{opacity:1, x:0, y:0, scale:1, rotation: kr ? f.rotation : 0, duration:d||0.45, ease:E, immediateRender:false}}, t); }};
      tl.set("#wipe", {{x:-1100}}, 0);
      tl.fromTo("#hdr", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:0.5, ease:E, immediateRender:false}}, 0.05);
      tl.fromTo("#rule", {{scaleX:0}}, {{scaleX:1, duration:0.7, ease:E, immediateRender:false}}, 0.1);
TL_JS
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

# ---- captions -------------------------------------------------------------------------
caps_html, js = [], []
starts = []
for i, (t, h) in enumerate(CAPS):
    if h is None:
        continue
    nxt = CAPS[i + 1][0]
    n = len(starts)
    caps_html.append(f'<div class="cap" id="cap{n}"><span>{h}</span></div>')
    js.append(f'tl.fromTo("#cap{n}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.22, ease:"power2.out", immediateRender:false}}, {t:.2f}); '
              f'tl.set("#cap{n}", {{opacity:0}}, {nxt - 0.02:.2f});')
    starts.append(t)

# ---- scenes + chapter labels ----------------------------------------------------------
for sid, a, b, _ in SC:
    js.append(f'tl.set("#{sid}", {{opacity:1}}, {a}); tl.set("#{sid}", {{opacity:0}}, {b});')
    js.append(f'tl.fromTo("#ch_{sid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.35, ease:E, immediateRender:false}}, {a}); tl.set("#ch_{sid}", {{opacity:0}}, {b});')
js += [
    'tl.set(["#src1","#src2"], {opacity:0}, 0);',
    'tl.fromTo("#src1", {opacity:0}, {opacity:1, duration:0.4, immediateRender:false}, 11.6); tl.set("#src1", {opacity:0}, 14.0);',
    'tl.fromTo("#src2", {opacity:0}, {opacity:1, duration:0.4, immediateRender:false}, 24.2); tl.set("#src2", {opacity:0}, 44.2);',
]

# ---- presenter ------------------------------------------------------------------------
js.append('tl.fromTo("#host", {y:700}, {y:0, duration:0.8, ease:E, immediateRender:false}, 0);')
js.append(f'tl.to("#host", {{rotation:1.2, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{int((VO_END - 1.6) / 1.6) | 1}}}, 0.8);')
for t in starts[1:]:
    js.append(f'tl.to("#host", {{scale:1.025, duration:0.16, ease:"power2.out", yoyo:true, repeat:1}}, {t:.2f});')
js.append('tl.fromTo("#tag", {opacity:0, x:-30}, {opacity:1, x:0, duration:0.45, ease:E, immediateRender:false}, 0.7); tl.to("#tag", {opacity:0, duration:0.3}, 3.9);')
js.append(f'tl.to("#host", {{y:700, duration:0.4, ease:"power2.in"}}, {VO_END - 0.4:.2f});')
js.append(f'tl.set(["#hdr","#rule","#src1","#src2"], {{opacity:0}}, {VO_END});')

# ---- scene animation, timed to the words ----------------------------------------------
js += """
IN("#s1a", 0.15, {y:-30, scale:0.92});
IN("#s1h", 1.3, {scale:0.4, y:40}, 0.55); tl.to("#s1h", {rotation:-6, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 2.7);
IN("#s1card", 4.2, {y:50}); tl.to("#s1card", {scale:1.04, duration:0.2, yoyo:true, repeat:1}, 6.1);

IN("#s2q", 7.05, {scale:0.3, rotation:-20}, 0.5);
IN("#s2l1", 7.2, {y:30}); IN("#s2l2", 9.36, {y:30});
tl.to("#s2l2 .r", {scale:1.12, duration:0.2, yoyo:true, repeat:1}, 9.95);
IN("#s2s", 11.6, {scale:1.8, keepRot:true, rotation:-4}, 0.3);

IN("#s3a", 14.15, {x:-50});
IN("#s3k1", 15.98, {scale:0.5}, 0.4); IN("#s3k2", 16.68, {scale:0.5}, 0.4);
IN("#s3amil", 18.3, {scale:0.6}, 0.5); tl.set("#s3lzs", {opacity:0}, 0); tl.to("#s3lzs", {opacity:1, duration:0.3}, 20.2);
IN("#s3m", 21.9, {y:-40}); tl.fromTo("#s3ar", {scaleY:0}, {scaleY:1, duration:0.45, ease:E, immediateRender:false}, 21.4);
tl.set("#s3ar", {scaleY:0}, 14.0);

IN("#s4a", 23.95, {y:-30});
IN("#s4r", 29.2, {x:-60}, 0.5);
tl.to("#s4r .r", {scale:1.06, duration:0.2, yoyo:true, repeat:1}, 33.4);
IN("#s4x", 34.75, {scale:2.2, keepRot:true, rotation:-6}, 0.3);

IN("#s5r", 36.9, {x:-60}, 0.5);
IN("#s5c", 37.4, {scale:0.4}, 0.5);
tl.fromTo("#s5st", {scaleX:0}, {scaleX:1, duration:0.3, ease:E, immediateRender:false}, 39.6); tl.set("#s5st", {scaleX:0}, 36.8);
IN("#s5w", 40.7, {y:50});
tl.to("#s5w", {scale:1.04, duration:0.2, yoyo:true, repeat:1}, 41.85);

IN("#s6a", 44.3, {scale:0.85});
IN("#s6s", 45.9, {scale:1.8, keepRot:true, rotation:-4}, 0.3);
IN("#s6b1", 46.4, {x:-50}); tl.fromTo("#s6ar", {scaleX:0}, {scaleX:1, duration:0.35, ease:E, immediateRender:false}, 47.2); tl.set("#s6ar", {scaleX:0}, 44.2);
IN("#s6b2", 47.85, {scale:0.6}, 0.45);
IN("#s6h", 47.95, {scale:0.4, y:30}, 0.55);

IN("#s7a", 48.6, {scale:0.85});
IN("#s7r1", 49.0, {x:-60}); IN("#s7r2", 49.3, {x:-60});
tl.set(["#s7n1","#s7n2"], {backgroundColor:"#c8ccd6"}, 48.5);
tl.set(["#s7i1","#s7i2"], {backgroundColor:"#ffffff", borderColor:"#2a2f3d", color:"#1b2236"}, 48.5);
tl.to("#s7n1", {backgroundColor:"#1f8a5b", duration:0.15}, 49.96); tl.to("#s7i1", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", color:"#ffffff", duration:0.15}, 49.96);
tl.to("#s7n2", {backgroundColor:"#1f8a5b", duration:0.15}, 51.62); tl.to("#s7i2", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", color:"#ffffff", duration:0.15}, 51.62);
tl.fromTo("#s7p div", {opacity:0, scale:0.4}, {opacity:1, scale:1, duration:0.35, ease:B, stagger:0.1, immediateRender:false}, 50.7);
tl.set("#s7p div", {opacity:0}, 0);
tl.to("#s7p div", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", color:"#ffffff", duration:0.15, stagger:0.08}, 51.7);
tl.set("#s7p div", {backgroundColor:"#ffffff", borderColor:"#2a2f3d", color:"#1f2b4a"}, 48.5);

IN("#s8a", 52.35, {scale:0.85}); IN("#s8b1", 54.1, {x:-50});
tl.fromTo("#s8ar", {scaleX:0}, {scaleX:1, duration:0.35, ease:E, immediateRender:false}, 54.6); tl.set("#s8ar", {scaleX:0}, 52.2);
IN("#s8b2", 54.9, {scale:0.6}, 0.45);
IN("#s8s", 55.3, {scale:1.6, keepRot:true, rotation:-4}, 0.3);
""".strip().splitlines()

# wipes (red panel) on the big turns
for t in (23.8, 44.2, VO_END):
    js.append(f'tl.fromTo("#wipe", {{x:-1100}}, {{x:0, duration:0.22, ease:"power2.in", immediateRender:false}}, {t - 0.22:.2f}); '
              f'tl.to("#wipe", {{x:1100, duration:0.28, ease:"power2.out"}}, {t:.2f});')

# logo reveal + end card
R, C = VO_END, VO_END + REVEAL
js += [
    f'tl.set("#revealcam", {{opacity:1}}, {R}); tl.set("#revealcam", {{opacity:0}}, {C});',
    f'IN("#revealTxt", {R + 2.6:.2f}, {{y:-30}}, 0.6); tl.set("#revealTxt", {{opacity:0}}, {C});',
    f'IN("#revealBadge", {R + 3.2:.2f}, {{scale:0.6}}, 0.5); tl.set("#revealBadge", {{opacity:0}}, {C});',
    f'tl.set("#endc", {{opacity:1}}, {C});',
    f'IN("#e_logo", {C + 0.05:.2f}, {{scale:0.5}}, 0.6); IN("#e_name", {C + 0.35:.2f}); IN("#e_amil", {C + 0.75:.2f}, {{y:50}});',
    f'IN("#e_pct", {C + 1.6:.2f}, {{scale:0.3, keepRot:true, rotation:8}}, 0.5);',
    f'IN("#e_c1", {C + 2.3:.2f}, {{x:-50}}); IN("#e_c2", {C + 2.6:.2f}, {{x:-50}}); IN("#e_c3", {C + 2.9:.2f}, {{x:-50}});',
    f'IN("#e_jom", {C + 3.6:.2f}, {{scale:0.85}});',
]

# ---- sfx: (file, time, volume) -------------------------------------------------------
SFX = [
    ("impact-bass-1", 0.10, 0.3), ("pop", 1.30, 0.4), ("pop", 4.20, 0.4),
    ("whoosh", 6.87, 0.22), ("pop", 7.05, 0.4), ("sparkle", 9.90, 0.3), ("pop", 11.60, 0.4),
    ("whoosh", 13.87, 0.22), ("pop", 15.98, 0.4), ("pop", 16.68, 0.4), ("impact-bass-1", 18.30, 0.28),
    ("pop", 21.90, 0.4),
    ("whoosh", 23.58, 0.28), ("pop", 23.95, 0.4), ("pop", 29.20, 0.4), ("impact-bass-1", 34.75, 0.35),
    ("pop", 35.60, 0.35),
    ("whoosh", 36.67, 0.22), ("pop", 36.90, 0.4), ("impact-bass-1", 39.60, 0.3), ("pop", 40.70, 0.4),
    ("whoosh", 43.98, 0.28), ("pop", 44.30, 0.4), ("sparkle", 45.90, 0.3), ("pop", 47.85, 0.4),
    ("whoosh", 48.37, 0.22), ("pop", 49.96, 0.4), ("pop", 51.62, 0.4), ("sparkle", 51.70, 0.3),
    ("whoosh", 52.07, 0.22), ("pop", 54.10, 0.35), ("pop", 54.90, 0.4), ("sparkle", 55.30, 0.3),
    ("impact-bass-1", R + 3.95, 0.3), ("whoosh", C, 0.3), ("pop", C + 0.75, 0.4), ("pop", C + 1.6, 0.5),
    ("pop", C + 2.3, 0.3), ("pop", C + 2.6, 0.3), ("pop", C + 2.9, 0.3), ("sparkle", C + 3.6, 0.35),
]
LEN = {"impact-bass-1": 1.6, "pop": 0.4, "whoosh": 0.6, "sparkle": 1.2}
sfx_html = "\n".join(
    f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t:.2f}" data-duration="{LEN[f]}" '
    f'data-volume="{v}" data-track-index="2"></audio>' for i, (f, t, v) in enumerate(SFX))

out = (HTML.replace("CAPS_HTML", "".join(caps_html)).replace("SFX_HTML", sfx_html)
       .replace("TL_JS", "\n".join("      " + l.strip() for l in js if l.strip())))
(ROOT / "index.html").write_text(out)
print(f"wrote index.html  duration {DUR}s  captions {len(starts)}  sfx {len(SFX)}")
