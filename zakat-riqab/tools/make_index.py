#!/usr/bin/env python3
"""Build index.html for the Zakat Riqab explainer (cream editorial style, Pengetua as presenter).
    cd zakat-riqab && python3 tools/make_index.py
"""
import re

VO_END = 54.0          # voice-over (Riqab Hari Ini) ends
REVEAL = (54.0, 6.0)   # MUST logo weaving clip
END = (60.0, 8.0)      # MUST end card
TOTAL = END[0] + END[1]

# caption phrases: (start, text) ; *word* = red underlined keyword
CAPS = [
    (0.00, "Dahulu, *riqab* bermaksud"), (2.50, "*hamba* yang perlu dibebaskan."),
    (4.98, "Hari ini,"), (6.24, "siapakah *riqab*?"),
    (7.80, "Bagi Zakat Selangor,"), (9.32, "riqab ialah mereka yang"),
    (10.64, "*terbelenggu* oleh kuasa"), (12.16, "atau keadaan"),
    (13.30, "yang *menghalang* mereka"), (14.50, "menjalani kehidupan yang lebih baik."),
    (17.18, "Ada yang terbelenggu oleh *dadah*."), (19.32, "Ada yang *tersasar* akhlaknya."),
    (21.54, "Pada tahun 2025,"), (23.58, "hampir *30 juta ringgit* zakat"),
    (25.58, "disalurkan kepada"), (26.76, "*Majlis Agama Islam Selangor*"),
    (28.54, "untuk asnaf riqab."),
    (30.20, "Ia membiayai pusat"), (31.54, "pemulihan *dadah tegar*"), (32.76, "di Baitul Islah,"),
    (34.12, "pusat pemulihan *akhlak*"), (35.40, "di Baitul Ehsan,"),
    (36.80, "dan sebahagian besarnya"), (37.98, "untuk program *dakwah* riqab."),
    (40.22, "Kerana setiap orang"), (41.38, "berhak diberi *peluang*"),
    (42.72, "untuk *bebas* dari belenggu"), (44.20, "dan *bermula semula*."),
    (46.22, "Terima kasih,"), (47.00, "kerana zakat anda"), (48.30, "membuka *jalan pulang*"),
    (49.62, "untuk mereka."), (50.68, "*Tunaikan zakat* anda"), (51.94, "di Lembaga Zakat Selangor."),
]

# scenes: id, start, end, chapter label
SCENES = [
    ("s1", 0.0, 4.9, "BAB 01 / 04 · DULU"),
    ("s2", 4.9, 7.7, "BAB 01 / 04 · KINI"),
    ("s3", 7.7, 16.95, "BAB 02 / 04 · TAKRIF"),
    ("s4", 16.95, 21.45, "BAB 02 / 04 · CONTOH"),
    ("s5", 21.45, 30.0, "BAB 03 / 04 · AGIHAN"),
    ("s6", 30.0, 40.0, "BAB 03 / 04 · DIBIAYAI"),
    ("s7", 40.0, 46.1, "BAB 04 / 04 · PELUANG"),
    ("s8", 46.1, 50.55, "BAB 04 / 04 · SYUKUR"),
    ("s9", 50.55, VO_END, "TUNAIKAN ZAKAT"),
]

SFX = []  # (t, file, vol)
def sfx(t, f, v): SFX.append((t, f, v))

def cap_html(i, t):
    t = re.sub(r"\*([^*]+)\*", r'<span class="kw">\1</span>', t)
    return f'<div class="cap" id="cap{i}"><span>{t}</span></div>'

LINK = '<svg viewBox="0 0 120 56"><rect x="6" y="6" width="108" height="44" rx="22" fill="none" stroke="currentColor" stroke-width="10"/></svg>'

def chain(n, cls="chain"):
    return f'<div class="{cls}">' + "".join(f'<i class="lk">{LINK}</i>' for _ in range(n)) + "</div>"

def tiles(n):
    return '<div class="grid">' + "".join(f'<b class="tile"><em>RM</em>1j</b>' for _ in range(n)) + "</div>"

HTML = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Poppins"; src: url("assets/fonts/Poppins-600.woff2") format("woff2"); font-weight: 600; }}
      @font-face {{ font-family: "Poppins"; src: url("assets/fonts/Poppins-800.woff2") format("woff2"); font-weight: 800; }}
      @font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-400.woff2") format("woff2"); font-weight: 400; }}
      @font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-700.woff2") format("woff2"); font-weight: 700; }}
      @font-face {{ font-family: "Mono"; src: url("assets/fonts/JetBrainsMono.woff2") format("woff2"); font-weight: 400 800; }}
      :root {{ --cream:#f4f1ea; --ink:#1b2236; --navy:#1f2b4a; --green:#1f8a5b; --red:#d4553a; --gold:#d9a531; --line:#2a2f3d; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--cream); }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; background:var(--cream); color:var(--ink); font-family:"Inter",Arial,sans-serif; }}
      .paper {{ position:absolute; inset:0; background:
          radial-gradient(1200px 900px at 50% 40%, rgba(255,255,255,.55), rgba(255,255,255,0) 70%), var(--cream); }}
      .mono {{ font-family:"Mono",monospace; font-weight:700; letter-spacing:.08em; text-transform:uppercase; }}
      /* header */
      #hdr {{ position:absolute; left:70px; right:70px; top:110px; height:130px; display:flex; align-items:center; gap:24px; z-index:30; }}
      #hdr img {{ width:120px; height:auto; }}
      #hdr .who {{ font-size:31px; line-height:1.25; color:var(--ink); }}
      #hdr .who b {{ color:var(--green); }}
      #chap {{ margin-left:auto; position:relative; height:40px; width:330px; text-align:right; font-size:26px; color:#59606f; }}
      #chap span {{ position:absolute; right:0; top:0; white-space:nowrap; opacity:0; }}
      #rule {{ position:absolute; left:70px; right:70px; top:262px; height:5px; background:var(--line); z-index:30; transform-origin:0 50%; }}
      /* scenes */
      .scene {{ position:absolute; left:70px; width:783px; top:300px; height:640px; transform:scale(1.2); transform-origin:0 0; opacity:0; z-index:10; }}
      .lbl {{ display:inline-block; border:3px solid var(--line); background:#fff; padding:14px 22px 16px; }}
      .lbl small {{ display:block; font-size:22px; color:#59606f; margin-bottom:6px; }}
      .lbl strong {{ font:800 54px/1.08 "Poppins",sans-serif; color:var(--ink); }}
      .lbl.navy {{ background:var(--navy); border-color:var(--navy); }} .lbl.navy small {{ color:#aab3c8; }} .lbl.navy strong {{ color:#fff; }}
      .lbl.green {{ background:var(--green); border-color:var(--green); }} .lbl.green small {{ color:#cfeadc; }} .lbl.green strong {{ color:#fff; }}
      .lbl.red {{ background:var(--red); border-color:var(--red); }} .lbl.red small {{ color:#ffd9cf; }} .lbl.red strong {{ color:#fff; }}
      .card {{ border:3px solid var(--line); background:#fff; }}
      .card .bar {{ background:var(--navy); color:#fff; text-align:center; font-size:22px; padding:14px; }}
      .card .body {{ padding:30px 34px 34px; text-align:center; }}
      .card .big {{ font:800 56px/1.12 "Poppins",sans-serif; color:var(--red); }}
      .card .sub {{ margin-top:16px; font-size:24px; color:#59606f; }}
      .chain {{ display:flex; justify-content:center; color:var(--navy); }}
      .lk {{ display:block; width:118px; margin:0 -14px; }} .lk svg {{ display:block; width:100%; }}
      .lk:nth-child(even) {{ transform:scaleY(.62); }}
      .row {{ display:flex; align-items:center; gap:18px; margin-top:18px; }}
      .num {{ width:84px; height:84px; flex:none; background:var(--navy); color:#fff; display:grid; place-items:center; font:800 40px "Poppins",sans-serif; }}
      .item {{ flex:1; height:84px; border:3px solid var(--line); background:#fff; display:flex; align-items:center; padding:0 26px; font:800 40px "Poppins",sans-serif; gap:16px; }}
      .item .mono {{ margin-left:auto; font-size:20px; color:#4a505c; }}
      .item.hot {{ background:var(--red); border-color:var(--red); color:#fff; }} .item.hot .mono {{ color:#ffe1d8; }}
      .grid {{ display:grid; grid-template-columns:repeat(10, 1fr); gap:8px; width:680px; margin:26px auto 0; }}
      .tile {{ height:58px; background:var(--navy); color:#fff; display:grid; place-items:center; font:800 22px/1 "Poppins",sans-serif; }}
      .tile em {{ display:none; }}
      .tile.part {{ background:linear-gradient(90deg,var(--navy) 60%, #c8ccd6 60%); }}
      .flow {{ display:flex; align-items:center; justify-content:center; gap:22px; margin-top:34px; }}
      .box {{ border:3px solid var(--line); padding:18px 24px; text-align:center; background:#fff; }}
      .box b {{ display:block; font:800 36px/1.1 "Poppins",sans-serif; }}
      .box small {{ display:block; margin-top:6px; font-size:18px; color:#59606f; }}
      .box.navy {{ background:var(--navy); border-color:var(--navy); color:#fff; }} .box.navy small {{ color:#aab3c8; }}
      .box.green {{ background:var(--green); border-color:var(--green); color:#fff; }} .box.green small {{ color:#cfeadc; }}
      .arrow {{ width:110px; height:6px; background:var(--line); position:relative; transform-origin:0 50%; }}
      .arrow::after {{ content:""; position:absolute; right:-4px; top:-11px; border:14px solid transparent; border-left:20px solid var(--line); border-right:0; }}
      .brow {{ margin-top:28px; }}
      .brow .t {{ display:flex; align-items:baseline; gap:14px; }}
      .brow .t b {{ font:800 40px "Poppins",sans-serif; }}
      .brow .t .mono {{ font-size:20px; color:#59606f; }}
      .brow .t .v {{ margin-left:auto; font:800 40px "Poppins",sans-serif; color:var(--red); }}
      .track {{ margin-top:10px; height:34px; border:3px solid var(--line); background:#fff; }}
      .fill {{ height:100%; background:var(--navy); transform-origin:0 50%; }}
      .fill.g {{ background:var(--green); }}
      .person {{ width:120px; height:120px; margin:0 auto; background:var(--green); display:grid; place-items:center; }}
      .person svg {{ width:70px; height:70px; }}
      .stamp {{ display:inline-block; border:4px solid var(--green); color:var(--green); padding:10px 22px; font-size:22px; transform:rotate(-4deg); background:#fff; }}
      /* captions */
      #caps {{ position:absolute; left:60px; right:60px; top:1095px; height:120px; z-index:40; }}
      .cap {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; text-align:center;
              font:800 54px/1.15 "Poppins",sans-serif; color:var(--ink); opacity:0; }}
      .kw {{ color:var(--red); text-decoration:underline; text-decoration-thickness:5px; text-underline-offset:8px; }}
      /* presenter */
      #host {{ position:absolute; left:50%; bottom:-6px; width:720px; margin-left:-360px; z-index:35; transform-origin:50% 100%; }}
      #host img {{ display:block; width:100%; height:auto; }}
      #tag {{ position:absolute; left:680px; top:1420px; z-index:36; background:var(--navy); color:#fff; padding:14px 24px; font-size:28px; opacity:0; }}
      #tag b {{ display:block; font:800 40px/1.1 "Poppins",sans-serif; letter-spacing:0; text-transform:none; margin-top:4px; }}
      /* wipe */
      #wipe {{ position:absolute; top:0; bottom:0; left:0; width:1080px; background:var(--red); z-index:80; }}
      /* logo reveal */
      #revealcam {{ position:absolute; inset:0; z-index:60; opacity:0; }}
      #revealcam video {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
      #revealTxt {{ position:absolute; left:60px; right:60px; top:200px; z-index:61; text-align:center; color:#fff; opacity:0; }}
      #revealTxt .mono {{ font-size:34px; color:#e9c46a; }}
      #revealTxt h2 {{ font:800 76px/1.1 "Poppins",sans-serif; margin-top:12px; }}
      #revealBadge {{ position:absolute; left:60px; right:60px; top:1370px; z-index:61; text-align:center; opacity:0; }}
      #revealBadge span {{ display:inline-block; background:var(--gold); color:#1d1400; padding:20px 36px; font:800 52px "Poppins",sans-serif; }}
      /* end card */
      #endc {{ position:absolute; inset:0; z-index:50; opacity:0; }}
      #endc .logo {{ position:absolute; left:365px; top:110px; width:350px; }}
      #endc .name {{ position:absolute; left:60px; right:60px; top:495px; text-align:center; font:800 68px/1.1 "Poppins",sans-serif; }}
      #endc .name small {{ display:block; font:700 22px "Mono",monospace; letter-spacing:.08em; color:var(--green); margin-top:8px; }}
      #endc .amil {{ position:absolute; left:70px; right:70px; top:690px; }}
      #endc .amil .body {{ padding:28px 30px 32px; }} #endc .amil .bar {{ font-size:34px; padding:20px; }}
      #endc .amil .big {{ font-size:62px; line-height:1.1; color:var(--green); }}
      #endc .amil .sub {{ font-size:32px; line-height:1.3; margin-top:16px; color:var(--ink); }}
      #endc .amil .sub b {{ color:var(--red); }}
      #endc .pct {{ position:absolute; right:70px; top:150px; width:230px; height:230px; border-radius:50%; background:var(--red); color:#fff;
                    display:grid; place-items:center; text-align:center; font:800 72px/1 "Poppins",sans-serif; transform:rotate(8deg); }}
      #endc .pct small {{ display:block; font:700 28px "Mono",monospace; letter-spacing:.05em; margin-top:6px; }}
      #endc .contact {{ position:absolute; left:70px; right:70px; top:1120px; }}
      #endc .crow {{ display:flex; align-items:stretch; border:4px solid var(--line); background:#fff; margin-top:18px; }}
      #endc .crow .k {{ background:var(--navy); color:#fff; padding:14px 18px; font-size:28px; width:230px; flex:none; display:flex; align-items:center; }}
      #endc .crow .v {{ padding:14px 24px; font:800 46px/1.1 "Poppins",sans-serif; }}
      #endc .crow .v small {{ display:block; font:700 36px "Poppins",sans-serif; color:#59606f; }}
      #endc .jom {{ position:absolute; left:60px; right:60px; top:1610px; text-align:center; font:800 66px/1.15 "Poppins",sans-serif; color:var(--ink); }}
      #endc .jom span {{ color:var(--green); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="30" data-width="1080" data-height="1920">
      <div class="paper"></div>

      <div id="hdr">
        <img src="assets/images/logo.png" alt="" />
        <div class="who mono"><b>MUST</b> · Penolong Amil<br/>Bertauliah Zakat Selangor</div>
        <div id="chap" class="mono">{''.join(f'<span id="ch_{s[0]}">{s[3]}</span>' for s in SCENES)}</div>
      </div>
      <div id="rule"></div>

      <!-- S1 title: Riqab hari ini / dahulu = hamba -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Siri Zakat · Asnaf</small><strong>Riqab Hari Ini</strong></div>
        <div style="margin-top:60px" id="s1chain">{chain(6)}</div>
        <div class="flow" style="margin-top:56px">
          <div class="box" id="s1b"><small class="mono">Dahulu</small><b>Riqab</b></div>
          <div class="arrow" id="s1ar"></div>
          <div class="box navy" id="s1c"><small class="mono">Bermaksud</small><b>Hamba</b></div>
        </div>
      </div>

      <!-- S2 siapakah riqab -->
      <div id="s2" class="scene">
        <div class="lbl" id="s2a"><small class="mono">Hari ini · 2026</small><strong>Siapa riqab?</strong></div>
        <div style="display:flex;justify-content:center;margin-top:60px">
          <div id="s2q" style="width:300px;height:300px;background:var(--red);color:#fff;display:grid;place-items:center;font:800 220px/1 Poppins">?</div>
        </div>
      </div>

      <!-- S3 takrif -->
      <div id="s3" class="scene">
        <div class="card" id="s3card">
          <div class="bar mono">Takrif Riqab · Zakat Selangor</div>
          <div class="body">
            <div class="big" id="s3big">Terbelenggu oleh kuasa atau keadaan</div>
            <div class="sub mono" id="s3sub">Yang menghalang kehidupan lebih baik</div>
          </div>
        </div>
        <div class="flow" style="margin-top:56px">
          <div id="s3chainL">{chain(3)}</div>
          <div class="person" id="s3p"><svg viewBox="0 0 24 24" fill="#fff"><circle cx="12" cy="7" r="4.2"/><path d="M3.5 22c0-5 3.8-8.2 8.5-8.2s8.5 3.2 8.5 8.2z"/></svg></div>
          <div id="s3chainR">{chain(3)}</div>
        </div>
      </div>

      <!-- S4 contoh -->
      <div id="s4" class="scene">
        <div class="lbl" id="s4a"><small class="mono">Riqab masa kini</small><strong>Terbelenggu oleh…</strong></div>
        <div style="margin-top:40px">
          <div class="row" id="s4r1"><div class="num">1</div><div class="item" id="s4i1">Dadah <span class="mono">Penagihan</span></div></div>
          <div class="row" id="s4r2"><div class="num">2</div><div class="item" id="s4i2">Akhlak <span class="mono">Tersasar</span></div></div>
          <div class="row" id="s4r3"><div class="num">3</div><div class="item" id="s4i3">Kuasa / keadaan <span class="mono">Lain-lain</span></div></div>
        </div>
      </div>

      <!-- S5 RM29.6 juta -->
      <div id="s5" class="scene">
        <div class="lbl navy" id="s5a"><small class="mono">Asnaf riqab · 2025</small><strong>RM<span id="s5n">0.0</span> juta</strong></div>
        <div id="s5grid">{tiles(30)}</div>
        <div class="flow">
          <div class="box navy" id="s5b1"><small class="mono">Zakat</small><b>Selangor</b></div>
          <div class="arrow" id="s5ar"></div>
          <div class="box green" id="s5b2"><small class="mono">Majlis Agama<br/>Islam Selangor</small><b>MAIS</b></div>
        </div>
      </div>

      <!-- S6 dibiayai -->
      <div id="s6" class="scene">
        <div class="lbl" id="s6a"><small class="mono">Dibiayai zakat anda</small><strong>Ke mana ia pergi?</strong></div>
        <div class="brow" id="s6r1"><div class="t"><b>Baitul Islah</b><span class="mono">Pemulihan dadah tegar</span><span class="v">RM1.53j</span></div><div class="track"><div class="fill" id="s6f1"></div></div></div>
        <div class="brow" id="s6r2"><div class="t"><b>Baitul Ehsan</b><span class="mono">Pemulihan akhlak</span><span class="v">RM2.21j</span></div><div class="track"><div class="fill" id="s6f2"></div></div></div>
        <div class="brow" id="s6r3"><div class="t"><b style="white-space:nowrap">Program dakwah</b><span class="v" style="color:var(--green);font-size:32px;white-space:nowrap">Sebahagian besar</span></div><div class="track"><div class="fill g" id="s6f3"></div></div></div>
      </div>

      <!-- S7 peluang -->
      <div id="s7" class="scene">
        <div class="lbl green" id="s7a"><small class="mono">Setiap orang berhak</small><strong>Bebas &amp; bermula semula</strong></div>
        <div class="flow" style="margin-top:110px;gap:0">
          <div id="s7L">{chain(3)}</div>
          <div class="person" id="s7p" style="margin:0 10px"><svg viewBox="0 0 24 24" fill="#fff"><circle cx="12" cy="7" r="4.2"/><path d="M3.5 22c0-5 3.8-8.2 8.5-8.2s8.5 3.2 8.5 8.2z"/></svg></div>
          <div id="s7R">{chain(3)}</div>
        </div>
        <div style="text-align:center;margin-top:70px"><span class="stamp mono" id="s7s">Peluang kedua</span></div>
      </div>

      <!-- S8 terima kasih -->
      <div id="s8" class="scene">
        <div class="card" id="s8card">
          <div class="bar mono">Terima kasih</div>
          <div class="body">
            <div class="big" style="color:var(--ink)">Zakat anda membuka <span style="color:var(--red)">jalan pulang</span></div>
            <div class="sub mono">Untuk mereka yang terbelenggu</div>
          </div>
        </div>
        <svg id="s8path" viewBox="0 0 860 220" style="display:block;width:860px;margin-top:40px">
          <path id="s8p" d="M40 170 C 220 170, 260 60, 430 90 S 650 180, 780 70" fill="none" stroke="#1f2b4a" stroke-width="10" stroke-dasharray="24 18"/>
          <circle cx="40" cy="170" r="20" fill="#d4553a"/>
          <g id="s8home" transform="translate(780 70)"><rect x="-38" y="-30" width="76" height="66" fill="#1f8a5b"/><path d="M-52 -26 L0 -70 L52 -26z" fill="#1f8a5b"/></g>
        </svg>
      </div>

      <!-- S9 tunaikan -->
      <div id="s9" class="scene">
        <div class="lbl red" id="s9a"><small class="mono">Jom</small><strong>Tunaikan zakat anda</strong></div>
        <div class="flow" style="margin-top:70px">
          <div class="box navy" id="s9b1"><small class="mono">Lembaga</small><b>Zakat Selangor</b></div>
          <div class="arrow" id="s9ar"></div>
          <div class="box green" id="s9b2"><small class="mono">Penolong Amil</small><b>MUST</b></div>
        </div>
        <div style="text-align:center;margin-top:50px"><span class="stamp mono" id="s9s">Melalui sekolah anak kita</span></div>
      </div>

      <div id="caps">{''.join(cap_html(i, t) for i, (s, t) in enumerate(CAPS))}</div>

      <div id="host"><img src="assets/images/pengetua.png" alt="" /></div>
      <div id="tag" class="mono" data-layout-allow-safe-zone>Pengetua<b>MUST</b></div>

      <!-- logo reveal -->
      <div id="revealcam"><video id="reveal" class="clip" src="assets/video/logo_reveal.mp4" data-start="{REVEAL[0]}" data-duration="{REVEAL[1]}" data-media-start="0" data-has-audio="true" data-volume="0.7" data-track-index="1" playsinline></video></div>
      <div id="revealTxt"><div class="mono">Tunaikan zakat melalui</div><h2>Madrasah Uthmaniyah<br/>Smart Tahfiz</h2></div>
      <div id="revealBadge"><span>Penolong Amil Bertauliah</span><div class="mono" style="color:#fff;font-size:32px;line-height:1.35;margin-top:24px">Dilantik rasmi oleh<br/>Lembaga Zakat Selangor</div></div>

      <!-- end card -->
      <div id="endc">
        <img class="logo" id="e_logo" src="assets/images/logo.png" alt="" />
        <div class="name" id="e_name">Madrasah Uthmaniyah<br/>Smart Tahfiz (MUST)</div>
        <div class="pct" id="e_pct"><div>2.5%<small>sahaja</small></div></div>
        <div class="card amil" id="e_amil">
          <div class="bar mono">Penolong Amil Bertauliah</div>
          <div class="body"><div class="big">Dilantik rasmi oleh<br/>Lembaga Zakat Selangor</div>
          <div class="sub">Tunai zakat, <b>sokong institusi ilmu agama</b><br/>anak-anak kita</div></div>
        </div>
        <div class="contact">
          <div class="crow" id="e_c1"><div class="k mono">Hubungi</div><div class="v">Ustaz Abdul Baith<small>011-1521 3259</small></div></div>
          <div class="crow" id="e_c2"><div class="k mono">Hubungi</div><div class="v">Ustaz Firas<small>011-2069 3250</small></div></div>
          <div class="crow" id="e_c3"><div class="k mono">E-mel</div><div class="v">mutahfiz@gmail.com</div></div>
        </div>
        <div class="jom" id="e_jom">Jom sucikan harta,<br/><span>suburkan pahala!</span></div>
      </div>

      <div id="wipe"></div>

      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="{VO_END + 0.4}" data-media-start="0" data-volume="1" data-track-index="0"></audio>
      __SFX__
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const E = "expo.out", B = "back.out(1.7)";
      const IN = (sel, t, from, d) => {{ const f = Object.assign({{opacity:0, y:40}}, from || {{}}); const kr = f.keepRot; delete f.keepRot; if (!from || (!('y' in from))) {{}} return tl.fromTo(sel, f, {{opacity:1, x:0, y:0, scale:1, rotation: kr ? f.rotation : 0, duration:d||0.45, ease:E, immediateRender:false}}, t); }};
      tl.set("#wipe", {{x:-1100}}, 0);
      __TL__
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

T = []  # timeline lines
def L(s): T.append(s)

# header + rule
L('tl.fromTo("#hdr", {opacity:0, y:-20}, {opacity:1, y:0, duration:0.5, ease:E, immediateRender:false}, 0.05);')
L('tl.fromTo("#rule", {scaleX:0}, {scaleX:1, duration:0.7, ease:E, immediateRender:false}, 0.1);')
L(f'tl.set(["#hdr","#rule"], {{opacity:0}}, {VO_END});')

# scenes visibility + chapter labels
for sid, a, b, _ in SCENES:
    L(f'tl.set("#{sid}", {{opacity:1}}, {a}); tl.set("#{sid}", {{opacity:0}}, {b});')
    L(f'tl.fromTo("#ch_{sid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.35, ease:E, immediateRender:false}}, {a}); tl.set("#ch_{sid}", {{opacity:0}}, {b});')
    if a > 0: sfx(a - 0.13, "whoosh", 0.22)

# captions
for i, (s, _) in enumerate(CAPS):
    e = CAPS[i + 1][0] if i + 1 < len(CAPS) else VO_END
    L(f'tl.fromTo("#cap{i}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.22, ease:"power2.out", immediateRender:false}}, {s}); tl.set("#cap{i}", {{opacity:0}}, {e - 0.02});')

# presenter: rise in, idle bob, talk nods on phrases, gone for the reveal, back for end card
L('tl.fromTo("#host", {y:700}, {y:0, duration:0.8, ease:E, immediateRender:false}, 0);')
L(f'tl.to("#host", {{rotation:1.2, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{int(VO_END/1.6)-1}}}, 0.8);')
for s, _ in CAPS[1:]:
    L(f'tl.to("#host", {{scale:1.025, duration:0.16, ease:"power2.out", yoyo:true, repeat:1}}, {s});')
L('tl.fromTo("#tag", {opacity:0, x:-30}, {opacity:1, x:0, duration:0.45, ease:E, immediateRender:false}, 0.7); tl.to("#tag", {opacity:0, duration:0.3}, 4.6);')
L(f'tl.to("#host", {{y:700, duration:0.4, ease:"power2.in"}}, {VO_END - 0.4});')

# S1
L('IN("#s1a", 0.15, {y:-30, scale:0.92});')
L('tl.fromTo("#s1chain .lk", {opacity:0, y:30}, {opacity:1, y:0, duration:0.35, ease:E, stagger:0.06, immediateRender:false}, 0.45);')
L('IN("#s1b", 1.6, {x:-40}); tl.fromTo("#s1ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 2.3); IN("#s1c", 2.5, {scale:0.7}, 0.5);')
L('tl.to("#s1chain .lk", {y:(i)=> i%2? 26:-26, rotation:(i)=> (i-2.5)*9, duration:0.5, ease:B, stagger:0.04}, 3.6);')
sfx(0.1, "impact-bass-1", 0.35); sfx(2.45, "pop", 0.5); sfx(3.55, "pop", 0.35)

# S2
L('IN("#s2a", 4.95, {y:-30}); IN("#s2q", 6.2, {scale:0.3, rotation:-20}, 0.6);')
L('tl.to("#s2q", {rotation:6, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 6.8);')
sfx(6.15, "pop", 0.55)

# S3
L('IN("#s3card", 7.75, {y:50}); IN("#s3big", 10.6, {scale:0.9}, 0.4); tl.set("#s3big", {opacity:0}, 7.7);')
L('IN("#s3sub", 13.3, {y:16}); tl.set("#s3sub", {opacity:0}, 7.7);')
L('IN("#s3p", 10.7, {scale:0.4}, 0.5); IN("#s3chainL", 11.3, {x:-80}); IN("#s3chainR", 11.3, {x:80});')
L('tl.to("#s3p", {x:-8, duration:0.08, yoyo:true, repeat:7}, 13.6);')
sfx(10.6, "pop", 0.45); sfx(11.3, "impact-bass-1", 0.25)

# S4
L('IN("#s4a", 17.0); IN("#s4r1", 17.2, {x:-60}); IN("#s4r2", 19.3, {x:-60}); IN("#s4r3", 20.4, {x:-60});')
L('tl.set("#s4i1", {className:"item hot"}, 18.3); tl.set("#s4i1", {className:"item"}, 16.9);')
L('tl.set("#s4i2", {className:"item hot"}, 20.5); tl.set("#s4i2", {className:"item"}, 16.9);')
sfx(17.2, "pop", 0.4); sfx(18.3, "pop", 0.5); sfx(19.3, "pop", 0.4); sfx(20.5, "pop", 0.5)

# S5
L('IN("#s5a", 21.55, {y:-30});')
L('const cnt = {v:0}; tl.fromTo(cnt, {v:0}, {v:29.6, duration:1.6, ease:"power2.out", immediateRender:false, onUpdate:()=>{document.getElementById("s5n").textContent = cnt.v.toFixed(1);}}, 23.6);')
L('tl.fromTo("#s5grid .tile", {opacity:0, scale:0.4}, {opacity:1, scale:1, duration:0.25, ease:B, stagger:0.045, immediateRender:false}, 23.6);')
L('IN("#s5b1", 25.6, {x:-50}); tl.fromTo("#s5ar", {scaleX:0}, {scaleX:1, duration:0.5, ease:E, immediateRender:false}, 26.3); IN("#s5b2", 26.75, {scale:0.6}, 0.5);')
L('tl.to("#s5b2", {scale:1.08, duration:0.2, yoyo:true, repeat:1}, 28.6);')
sfx(23.55, "impact-bass-1", 0.35); sfx(25.55, "pop", 0.4); sfx(26.7, "pop", 0.5)

# S6
L('IN("#s6a", 30.05); IN("#s6r1", 31.1, {y:30}); IN("#s6r2", 34.1, {y:30}); IN("#s6r3", 36.8, {y:30});')
L('tl.set(["#s6f1","#s6f2","#s6f3"], {scaleX:0}, 0);')
L('tl.fromTo("#s6f1", {scaleX:0}, {scaleX:0.06, duration:0.8, ease:E, immediateRender:false}, 31.5);')
L('tl.fromTo("#s6f2", {scaleX:0}, {scaleX:0.09, duration:0.8, ease:E, immediateRender:false}, 34.5);')
L('tl.fromTo("#s6f3", {scaleX:0}, {scaleX:0.85, duration:1.4, ease:E, immediateRender:false}, 37.5);')
sfx(31.1, "pop", 0.4); sfx(34.1, "pop", 0.4); sfx(37.5, "sparkle", 0.35)

# S7
L('IN("#s7a", 40.1); IN("#s7L", 40.4, {x:-60}); IN("#s7R", 40.4, {x:60}); IN("#s7p", 40.6, {scale:0.5});')
L('tl.to("#s7L", {x:-50, rotation:-14, opacity:0.25, duration:0.6, ease:E}, 43.0); tl.to("#s7R", {x:50, rotation:14, opacity:0.25, duration:0.6, ease:E}, 43.0);')
L('tl.to("#s7p", {y:-40, scale:1.25, duration:0.6, ease:B}, 43.0);')
L('IN("#s7s", 44.8, {scale:1.8, keepRot:true, rotation:-4}, 0.35);')
sfx(42.95, "impact-bass-1", 0.35); sfx(44.75, "pop", 0.5)

# S8
L('IN("#s8card", 46.2, {y:50}); tl.fromTo("#s8p", {strokeDashoffset:900, opacity:0}, {strokeDashoffset:0, opacity:1, duration:1.6, ease:"power1.inOut", immediateRender:false}, 48.3);')
L('tl.fromTo("#s8home", {opacity:0}, {opacity:1, duration:0.3, immediateRender:false}, 49.5);')
sfx(49.5, "sparkle", 0.4)

# S9
L('IN("#s9a", 50.65, {scale:0.85}); IN("#s9b1", 51.9, {x:-50}); tl.fromTo("#s9ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 52.6); IN("#s9b2", 52.9, {scale:0.6}, 0.45);')
L('IN("#s9s", 53.2, {scale:1.6, keepRot:true, rotation:-4}, 0.3);')
sfx(52.85, "pop", 0.5)

# red wipes on chapter changes
for t in (21.45, 40.0, VO_END):
    L(f'tl.fromTo("#wipe", {{x:-1100}}, {{x:0, duration:0.22, ease:"power2.in", immediateRender:false}}, {t - 0.22});')
    L(f'tl.to("#wipe", {{x:1100, duration:0.28, ease:"power2.out"}}, {t});')

# logo reveal
r0, rd = REVEAL
L(f'tl.set("#revealcam", {{opacity:1}}, {r0}); tl.set("#revealcam", {{opacity:0}}, {r0 + rd});')
L(f'IN("#revealTxt", {r0 + 3.4}, {{y:-30}}, 0.6); tl.set("#revealTxt", {{opacity:0}}, {r0 + rd});')
L(f'IN("#revealBadge", {r0 + 4.2}, {{scale:0.6}}, 0.5); tl.set("#revealBadge", {{opacity:0}}, {r0 + rd});')
sfx(r0 + 4.15, "impact-bass-1", 0.3)

# end card
e0, ed = END
L(f'tl.set("#endc", {{opacity:1}}, {e0});')
L(f'IN("#e_logo", {e0 + 0.05}, {{scale:0.5}}, 0.6); IN("#e_name", {e0 + 0.35}); IN("#e_amil", {e0 + 0.75}, {{y:50}});')
L(f'IN("#e_pct", {e0 + 1.6}, {{scale:0.3, keepRot:true, rotation:8}}, 0.5);')
L(f'IN("#e_c1", {e0 + 2.3}, {{x:-50}}); IN("#e_c2", {e0 + 2.6}, {{x:-50}}); IN("#e_c3", {e0 + 2.9}, {{x:-50}}); IN("#e_jom", {e0 + 3.6}, {{scale:0.85}});')
L(f'tl.to("#e_logo", {{rotation:4, duration:1.5, ease:"sine.inOut", yoyo:true, repeat:2}}, {e0 + 0.8});')
sfx(e0, "whoosh", 0.3); sfx(e0 + 0.75, "pop", 0.4); sfx(e0 + 1.6, "pop", 0.5)
for k in range(3): sfx(e0 + 2.3 + 0.3 * k, "pop", 0.3)
sfx(e0 + 3.6, "sparkle", 0.35)
L(f'tl.set({{}}, {{}}, {TOTAL});')

DUR = {"whoosh": 0.6, "impact-bass-1": 1.6, "pop": 0.4, "sparkle": 1.2}
audio = "\n      ".join(
    f'<audio id="sfx{i:02d}" class="clip" src="assets/sfx/{f}.mp3" data-start="{max(0, t):.2f}" data-duration="{DUR[f]}" data-volume="{v}" data-track-index="2"></audio>'
    for i, (t, f, v) in enumerate(sorted(SFX)))
out = HTML.replace("__SFX__", audio).replace("__TL__", "\n      ".join(T))
open("index.html", "w").write(out)
print("index.html", TOTAL, "s,", len(SFX), "sfx")
