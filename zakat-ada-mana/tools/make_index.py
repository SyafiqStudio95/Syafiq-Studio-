#!/usr/bin/env python3
"""Build index.html for the Zakat Ada Mana explainer (cream editorial style, Pengetua as presenter).
Same look as zakat-riqab: voice-over "Agihan: Zakat Ada Mana" (Lembaga Zakat Selangor), then
the MUST logo weave and the MUST amil end card.
    cd zakat-ada-mana && python3 tools/make_index.py
"""
import re

VO_END = 71.0          # voice-over ends (speech stops at 70.5)
REVEAL = (71.0, 6.0)   # MUST logo weaving clip
END = (77.0, 8.0)      # MUST end card
TOTAL = END[0] + END[1]

# caption phrases: (start, text) ; *word* = red underlined keyword
# starts sit on measured pauses in the voice-over (transcript/words.txt + energy envelope)
CAPS = [
    (0.40, "Bila sebut bantuan zakat,"), (2.42, "ramai terbayang *sampul duit raya*."),
    (4.70, "*Hakikatnya*,"), (5.98, "zakat anda berada di tempat"), (7.58, "yang *jarang* kita fikirkan."),
    (9.76, "Di *rumah sewa*."),
    (11.06, "Pada tahun 2025,"), (13.06, "lebih *168 juta ringgit* zakat"),
    (15.84, "membantu keluarga asnaf"), (17.56, "membayar *sewa rumah*."),
    (19.18, "Di *dapur*,"), (20.32, "bantuan kewangan"), (21.20, "dan makanan bulanan"),
    (22.66, "supaya ada *beras* dalam periuk"), (24.56, "*setiap bulan*."),
    (25.74, "Di *sekolah*,"), (26.84, "*36.5 juta ringgit*"), (28.40, "untuk yuran dan kelengkapan"),
    (30.52, "bagi lebih *85,000 pelajar* asnaf"), (33.38, "untuk sesi persekolahan baharu."),
    (35.56, "Dan bagi anak yang lama *tercicir*,"), (38.22, "*Skuad Saidina Umar* datang ke rumah"),
    (40.44, "lalu membantu mereka"), (41.82, "*kembali ke sekolah*."),
    (43.22, "Di *hospital*,"), (44.46, "lebih *41 juta ringgit*"), (46.40, "untuk rawatan perubatan"),
    (47.70, "dan *dialisis*"), (49.00, "asnaf fakir dan miskin."),
    (51.12, "Dan apabila"), (52.10, "tiba *saat terakhir*,"), (54.36, "zakat turut membiayai"),
    (55.60, "*pengurusan jenazah* asnaf."),
    (57.96, "Zakat bukan bantuan *sekali-sekala*,"), (60.42, "ia hadir dalam *setiap fasa*"), (62.06, "hidup mereka."),
    (63.46, "*Terima kasih*"), (64.10, "kepada setiap *pembayar zakat*"), (65.94, "yang menjadikannya mungkin."),
    (67.72, "*Tunaikan zakat* anda"), (69.08, "di Lembaga Zakat Selangor."),
]

# scenes: id, start, end, chapter label
SCENES = [
    ("s1", 0.0, 4.6, "ZAKAT ADA MANA?"),
    ("s2", 4.6, 9.65, "5 TEMPAT"),
    ("s3", 9.65, 19.05, "01 / 05 · RUMAH"),
    ("s4", 19.05, 25.6, "02 / 05 · DAPUR"),
    ("s5", 25.6, 35.45, "03 / 05 · SEKOLAH"),
    ("s6", 35.45, 43.1, "03 / 05 · TERCICIR"),
    ("s7", 43.1, 50.95, "04 / 05 · HOSPITAL"),
    ("s8", 50.95, 57.7, "05 / 05 · AKHIR HAYAT"),
    ("s9", 57.7, 63.3, "SETIAP FASA"),
    ("s10", 63.3, 67.55, "TERIMA KASIH"),
    ("s11", 67.55, VO_END, "TUNAIKAN ZAKAT"),
]

SFX = []  # (t, file, vol)
def sfx(t, f, v): SFX.append((t, f, v))

def cap_html(i, t):
    t = re.sub(r"\*([^*]+)\*", r'<span class="kw">\1</span>', t)
    return f'<div class="cap" id="cap{i}"><span>{t}</span></div>'

# line icons, 200x200, stroke = currentColor
ICON = {
    "rumah": '<path d="M28 98 L100 36 L172 98"/><path d="M46 84 V168 H154 V84"/><rect x="84" y="116" width="32" height="52"/>',
    "dapur": '<path d="M32 96 H168 L152 162 H48 Z"/><path d="M58 96 Q100 58 142 96"/><path d="M92 62 h16"/><path d="M18 104 h14 M168 104 h14"/>',
    "sekolah": '<path d="M100 58 Q66 42 28 48 V160 Q66 156 100 172 Q134 156 172 160 V48 Q134 42 100 58 Z"/><path d="M100 58 V172"/>',
    "hospital": '<path d="M80 34 H120 V80 H166 V120 H120 V166 H80 V120 H34 V80 H80 Z"/>',
    "jenazah": '<path d="M126 36 A70 70 0 1 0 164 132 A56 56 0 0 1 126 36 Z"/>',
}
def icon(k, cls="ico", extra=""):
    return f'<svg class="{cls}" viewBox="0 0 200 200" {extra}><g fill="none" stroke="currentColor" stroke-width="11" stroke-linejoin="round" stroke-linecap="round">{ICON[k]}</g></svg>'

PLACES = [("rumah", "Rumah", "RM168j"), ("dapur", "Dapur", "RM277j"), ("sekolah", "Sekolah", "RM36.5j"),
          ("hospital", "Hospital", "RM41j"), ("jenazah", "Akhir hayat", "Jenazah")]

EXTRA_CSS = """
      .ico { display:block; width:100%; height:100%; }
      .hero { width:230px; height:230px; margin:34px auto 0; color:var(--navy); position:relative; }
      .split { display:flex; align-items:center; gap:34px; margin-top:34px; }
      .split .hero { margin:0; flex:none; width:210px; height:210px; }
      .split .card { flex:1; }
      .card .big.n { font-size:76px; color:var(--red); white-space:nowrap; }
      .card .big .u { font-size:44px; }
      .card .sub b { color:var(--ink); }
      .meta { margin-top:18px; text-align:center; font-size:20px; color:#59606f; }
      .qs { display:flex; justify-content:center; gap:22px; margin-top:70px; }
      .q { width:126px; height:126px; background:var(--navy); color:#fff; display:grid; place-items:center; font:800 70px/1 "Poppins",sans-serif; position:relative; }
      .q svg { position:absolute; inset:22px; width:82px; height:82px; color:#fff; opacity:0; }
      .dots { display:flex; justify-content:center; gap:14px; margin-top:26px; }
      .dot { width:40px; height:40px; border:3px solid var(--line); background:#fff; }
      .dot.on { background:var(--green); border-color:var(--green); }
      .steam path { fill:none; stroke:var(--navy); stroke-width:8; stroke-linecap:round; }
      .env { width:360px; height:240px; margin:56px auto 0; position:relative; }
      .env svg { width:100%; height:100%; display:block; }
      .strike { position:absolute; left:-30px; right:-30px; top:50%; height:16px; background:var(--red); transform-origin:0 50%; }
      .tl5 .row { margin-top:12px; }
      .tl5 .num { width:72px; height:72px; padding:12px; }
      .tl5 .num svg { width:48px; height:48px; color:#fff; }
      .tl5 .item { height:72px; font-size:34px; }
      .tl5 .item.on { background:var(--green); border-color:var(--green); color:#fff; } .tl5 .item.on .mono { color:#d8f1e4; }
      .heart { display:flex; justify-content:center; gap:18px; margin-top:44px; }
      .heart div { width:104px; height:104px; background:#fff; border:3px solid var(--line); padding:18px; color:var(--navy); }
      .heart div.on { background:var(--green); border-color:var(--green); color:#fff; }
"""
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

      <!-- S1 hook: sampul duit raya -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Siri Zakat · Agihan 2025</small><strong>Zakat ada di mana?</strong></div>
        <div class="env" id="s1env">
          <svg viewBox="0 0 360 240"><rect x="6" y="6" width="348" height="228" rx="10" fill="#7cc243" stroke="#1b2236" stroke-width="6"/>
            <path d="M8 14 L180 130 L352 14" fill="none" stroke="#1b2236" stroke-width="6" stroke-linejoin="round"/>
            <circle cx="180" cy="128" r="16" fill="#f2c230" stroke="#1b2236" stroke-width="5"/></svg>
          <div class="strike" id="s1x1" style="transform:rotate(-14deg)"></div>
        </div>
        <div style="text-align:center;margin-top:40px"><span class="stamp mono" id="s1s" style="border-color:var(--red);color:var(--red)">Bukan sekadar duit raya</span></div>
      </div>

      <!-- S2 hakikatnya: 5 tempat yang jarang difikirkan -->
      <div id="s2" class="scene">
        <div class="lbl" id="s2a"><small class="mono">Hakikatnya</small><strong>Tempat yang jarang kita fikirkan</strong></div>
        <div class="qs" id="s2qs">{''.join(f'<div class="q"><span>?</span>{icon(k)}</div>' for k, _, _ in PLACES)}</div>
        <div class="meta mono" id="s2m" style="font-size:24px;margin-top:30px">Rumah · Dapur · Sekolah · Hospital · Akhir hayat</div>
      </div>

      <!-- S3 rumah sewa -->
      <div id="s3" class="scene">
        <div class="lbl navy" id="s3a"><small class="mono">Tempat 01 · Di</small><strong>Rumah sewa</strong></div>
        <div class="split">
          <div class="hero" id="s3h">{icon("rumah")}</div>
          <div class="card" id="s3card">
            <div class="bar mono">Bantuan sewa rumah · 2025</div>
            <div class="body"><div class="big n">RM<span id="s3n">0</span><span class="u"> juta</span></div>
            <div class="sub" id="s3sub">membantu keluarga asnaf <b>membayar sewa rumah</b></div></div>
          </div>
        </div>
        <div class="meta mono" id="s3m">Asnaf fakir, miskin &amp; mualaf</div>
      </div>

      <!-- S4 dapur -->
      <div id="s4" class="scene">
        <div class="lbl" id="s4a"><small class="mono">Tempat 02 · Di</small><strong>Dapur</strong></div>
        <div class="split">
          <div class="hero" id="s4h">
            <svg class="steam" viewBox="0 0 200 80" style="position:absolute;left:0;top:-58px;width:200px;height:80px"><path id="st1" d="M78 74 q-12 -16 0 -32 t0 -32"/><path id="st2" d="M100 74 q-12 -16 0 -32 t0 -32"/><path id="st3" d="M122 74 q-12 -16 0 -32 t0 -32"/></svg>
            {icon("dapur")}
          </div>
          <div class="card" id="s4card">
            <div class="bar mono">Bantuan bulanan · 2025</div>
            <div class="body"><div class="big n">RM<span id="s4n">0</span><span class="u"> juta</span></div>
            <div class="sub">bantuan <b>kewangan &amp; makanan</b> bulanan</div></div>
          </div>
        </div>
        <div class="dots" id="s4dots">{''.join('<b class="dot"></b>' for _ in range(12))}</div>
        <div class="meta mono" id="s4m">Setiap bulan · beras dalam periuk</div>
      </div>

      <!-- S5 sekolah -->
      <div id="s5" class="scene">
        <div class="lbl navy" id="s5a"><small class="mono">Tempat 03 · Di</small><strong>Sekolah</strong></div>
        <div class="split">
          <div class="hero" id="s5h">{icon("sekolah")}</div>
          <div class="card" id="s5card">
            <div class="bar mono">Yuran &amp; kelengkapan</div>
            <div class="body"><div class="big n">RM<span id="s5n">0.0</span><span class="u"> juta</span></div>
            <div class="sub" id="s5sub"><b id="s5p">0</b> pelajar asnaf</div></div>
          </div>
        </div>
        <div style="text-align:center;margin-top:34px"><span class="stamp mono" id="s5s">Sesi persekolahan baharu</span></div>
      </div>

      <!-- S6 tercicir: Skuad Saidina Umar -->
      <div id="s6" class="scene">
        <div class="lbl red" id="s6a"><small class="mono">Anak yang lama tercicir</small><strong>Skuad Saidina Umar</strong></div>
        <svg viewBox="0 0 780 300" style="display:block;width:780px;margin-top:40px">
          <g id="s6home" transform="translate(40 60) scale(0.9)" style="color:#1f2b4a">{icon("rumah", "", 'width="200" height="200"')}</g>
          <g id="s6school" transform="translate(560 60) scale(0.9)" style="color:#1f8a5b">{icon("sekolah", "", 'width="200" height="200"')}</g>
          <path id="s6p" d="M150 210 C 280 300, 480 300, 610 210" fill="none" stroke="#1b2236" stroke-width="8" stroke-dasharray="20 16"/>
          <circle id="s6kid" cx="150" cy="210" r="24" fill="#d4553a"/>
          <text x="130" y="290" font-family="Mono" font-weight="700" font-size="24" fill="#59606f" text-anchor="middle">RUMAH</text>
          <text x="650" y="290" font-family="Mono" font-weight="700" font-size="24" fill="#59606f" text-anchor="middle">SEKOLAH</text>
        </svg>
        <div style="text-align:center;margin-top:24px"><span class="stamp mono" id="s6s">Kembali ke sekolah</span></div>
      </div>

      <!-- S7 hospital -->
      <div id="s7" class="scene">
        <div class="lbl" id="s7a"><small class="mono">Tempat 04 · Di</small><strong>Hospital</strong></div>
        <div class="split">
          <div class="hero" id="s7h" style="color:var(--red)">{icon("hospital")}</div>
          <div class="card" id="s7card">
            <div class="bar mono">Rawatan &amp; dialisis</div>
            <div class="body"><div class="big n">RM<span id="s7n">0</span><span class="u"> juta</span></div>
            <div class="sub">rawatan perubatan &amp; <b>dialisis</b></div></div>
          </div>
        </div>
        <svg viewBox="0 0 780 110" style="display:block;width:780px;margin-top:22px"><path id="s7ecg" d="M0 60 H230 L260 60 L280 14 L304 104 L326 34 L344 60 H500 L520 60 L540 20 L560 96 L578 60 H780" fill="none" stroke="#d4553a" stroke-width="7" stroke-linejoin="round"/></svg>
        <div class="meta mono" id="s7m">Asnaf fakir &amp; miskin</div>
      </div>

      <!-- S8 akhir hayat -->
      <div id="s8" class="scene">
        <div class="lbl navy" id="s8a"><small class="mono">Tempat 05 · Apabila tiba</small><strong>Saat terakhir</strong></div>
        <div class="hero" id="s8h" style="color:var(--gold);width:200px;height:200px">{icon("jenazah")}</div>
        <div class="card" id="s8card" style="margin-top:30px">
          <div class="bar mono">Turut dibiayai zakat</div>
          <div class="body"><div class="big" style="color:var(--ink)">Pengurusan <span style="color:var(--red)">jenazah</span> asnaf</div></div>
        </div>
      </div>

      <!-- S9 setiap fasa -->
      <div id="s9" class="scene">
        <div class="lbl green" id="s9a"><small class="mono">Bukan bantuan sekali-sekala</small><strong>Setiap fasa hidup</strong></div>
        <div class="tl5">{''.join(f'<div class="row" id="s9r{i}"><div class="num">{icon(k)}</div><div class="item" id="s9i{i}">{n} <span class="mono">{v}</span></div></div>' for i, (k, n, v) in enumerate(PLACES))}</div>
      </div>

      <!-- S10 terima kasih -->
      <div id="s10" class="scene">
        <div class="card" id="s10card">
          <div class="bar mono">Terima kasih</div>
          <div class="body">
            <div class="big" style="color:var(--ink)">Kepada setiap <span style="color:var(--red)">pembayar zakat</span></div>
            <div class="sub mono">Yang menjadikannya mungkin</div>
          </div>
        </div>
        <div class="heart" id="s10h">{''.join(f'<div>{icon(k)}</div>' for k, _, _ in PLACES)}</div>
      </div>

      <!-- S11 tunaikan -->
      <div id="s11" class="scene">
        <div class="lbl red" id="s11a"><small class="mono">Jom</small><strong>Tunaikan zakat anda</strong></div>
        <div class="flow" style="margin-top:70px">
          <div class="box navy" id="s11b1"><small class="mono">Lembaga</small><b>Zakat Selangor</b></div>
          <div class="arrow" id="s11ar"></div>
          <div class="box green" id="s11b2"><small class="mono">Penolong Amil</small><b>MUST</b></div>
        </div>
        <div style="text-align:center;margin-top:50px"><span class="stamp mono" id="s11s">Melalui sekolah anak kita</span></div>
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
      const IN = (sel, t, from, d) => {{ const f = Object.assign({{opacity:0, y:40}}, from || {{}}); const kr = f.keepRot; delete f.keepRot; if (!from || (!('y' in from))) {{}} tl.set(sel, {{opacity:0}}, 0); return tl.fromTo(sel, f, {{opacity:1, x:0, y:0, scale:1, rotation: kr ? f.rotation : 0, duration:d||0.45, ease:E, immediateRender:false}}, t); }};
      tl.set("#wipe", {{x:-1100}}, 0);
      __TL__
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

HTML = HTML.replace("    </style>", EXTRA_CSS + "    </style>", 1)

T = []  # timeline lines
def L(s): T.append(s)

L('const COUNT = (id, to, dec, t, d) => { const o = {v:0}; tl.fromTo(o, {v:0}, {v:to, duration:d, ease:"power2.out", immediateRender:false, onUpdate:()=>{ document.getElementById(id).textContent = o.v.toLocaleString("en-US", {minimumFractionDigits:dec, maximumFractionDigits:dec}); }}, t); };')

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

# presenter: rise in, idle sway, nod on each phrase, leaves for the logo reveal
L('tl.fromTo("#host", {y:700}, {y:0, duration:0.8, ease:E, immediateRender:false}, 0);')
L(f'tl.to("#host", {{rotation:1.2, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{int(VO_END/1.6)-1}}}, 0.8);')
for s, _ in CAPS[1:]:
    L(f'tl.to("#host", {{scale:1.025, duration:0.16, ease:"power2.out", yoyo:true, repeat:1}}, {s});')
L('tl.fromTo("#tag", {opacity:0, x:-30}, {opacity:1, x:0, duration:0.45, ease:E, immediateRender:false}, 0.7); tl.to("#tag", {opacity:0, duration:0.3}, 4.4);')
L(f'tl.to("#host", {{y:700, duration:0.4, ease:"power2.in"}}, {VO_END - 0.4});')

# S1 hook
L('tl.set(["#s2qs .q","#s4dots .dot","#s6p","#s7ecg","#s10h div"], {opacity:0}, 0);')
L('IN("#s1a", 0.15, {y:-30, scale:0.92});')
L('IN("#s1env", 2.45, {scale:0.5, rotation:-8}, 0.55); tl.to("#s1env", {rotation:3, duration:0.3, yoyo:true, repeat:3, ease:"sine.inOut"}, 3.0);')
L('tl.set("#s1x1", {scaleX:0}, 0);')
L('tl.fromTo("#s1x1", {scaleX:0}, {scaleX:1, duration:0.3, ease:"power2.out", immediateRender:false}, 3.9);')
L('IN("#s1s", 4.1, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
sfx(0.1, "impact-bass-1", 0.35); sfx(2.45, "pop", 0.5); sfx(3.9, "pop", 0.45)

# S2 five unknown places
L('IN("#s2a", 4.7, {y:-30});')
L('tl.fromTo("#s2qs .q", {opacity:0, scale:0.3, rotation:-15}, {opacity:1, scale:1, rotation:0, duration:0.4, ease:B, stagger:0.12, immediateRender:false}, 6.0);')
L('tl.to("#s2qs .q span", {opacity:0, duration:0.15, stagger:0.12}, 7.7); tl.to("#s2qs .q svg", {opacity:1, duration:0.25, stagger:0.12}, 7.75);')
L('tl.set("#s2qs .q span", {opacity:1}, 4.6); tl.set("#s2qs .q svg", {opacity:0}, 4.6);')
L('IN("#s2m", 8.4, {y:16});')
sfx(6.0, "pop", 0.45); sfx(7.75, "sparkle", 0.35)

# S3 rumah sewa: RM168 juta
L('IN("#s3a", 9.75, {x:-50}); IN("#s3h", 9.9, {scale:0.4, y:40}, 0.55);')
L('IN("#s3card", 11.1, {y:50}); COUNT("s3n", 168, 0, 13.1, 1.4);')
L('IN("#s3sub", 15.85, {y:16}); tl.set("#s3sub", {opacity:0}, 9.6); IN("#s3m", 17.6, {y:12});')
L('tl.to("#s3h", {scale:1.1, duration:0.2, yoyo:true, repeat:1}, 17.6);')
sfx(9.9, "pop", 0.45); sfx(13.05, "impact-bass-1", 0.35); sfx(17.6, "pop", 0.4)

# S4 dapur: RM277 juta, 12 months
L('IN("#s4a", 19.2, {x:-50}); IN("#s4h", 19.3, {scale:0.4, y:40}, 0.55);')
L('tl.fromTo(["#st1","#st2","#st3"], {opacity:0, y:14}, {opacity:1, y:-6, duration:0.9, ease:"sine.inOut", stagger:0.25, yoyo:true, repeat:5, immediateRender:false}, 19.8);')
L('IN("#s4card", 20.3, {y:50}); COUNT("s4n", 277, 0, 20.5, 1.4);')
L('tl.fromTo("#s4dots .dot", {opacity:0, scale:0.4}, {opacity:1, scale:1, duration:0.25, ease:B, stagger:0.05, immediateRender:false}, 22.7);')
L('tl.to("#s4dots .dot", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", duration:0.12, stagger:0.07}, 24.55);')
L('IN("#s4m", 22.8, {y:12});')
sfx(19.3, "pop", 0.45); sfx(20.5, "impact-bass-1", 0.3); sfx(24.55, "sparkle", 0.35)

# S5 sekolah: RM36.5 juta, 85,336 pelajar
L('IN("#s5a", 25.8, {x:-50}); IN("#s5h", 25.9, {scale:0.4, y:40}, 0.55);')
L('IN("#s5card", 26.6, {y:50}); COUNT("s5n", 36.5, 1, 26.85, 1.3);')
L('IN("#s5sub", 30.5, {y:16}); tl.set("#s5sub", {opacity:0}, 25.5); COUNT("s5p", 85336, 0, 30.6, 1.6);')
L('IN("#s5s", 33.4, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
L('tl.to("#s5h", {rotation:-6, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 28.4);')
sfx(25.9, "pop", 0.45); sfx(26.85, "impact-bass-1", 0.3); sfx(30.6, "pop", 0.4); sfx(33.4, "pop", 0.5)

# S6 Skuad Saidina Umar: kid walks home -> school
L('IN("#s6a", 35.6, {y:-30}); tl.fromTo("#s6home", {opacity:0}, {opacity:1, duration:0.4, immediateRender:false}, 35.8);')
L('tl.fromTo("#s6school", {opacity:0}, {opacity:0.35, duration:0.4, immediateRender:false}, 36.1);')
L('tl.fromTo("#s6p", {strokeDashoffset:600, opacity:0}, {strokeDashoffset:0, opacity:1, duration:1.2, ease:"power1.inOut", immediateRender:false}, 38.3);')
L('tl.set("#s6kid", {attr:{cx:150, cy:210}}, 35.4);')
L('const kp = {u:0}; tl.fromTo(kp, {u:0}, {u:1, duration:2.2, ease:"power1.inOut", immediateRender:false, onUpdate:()=>{ const u=kp.u, m=1-u; const x=m*m*m*150+3*m*m*u*280+3*m*u*u*480+u*u*u*610, y=m*m*m*210+3*m*m*u*300+3*m*u*u*300+u*u*u*210; const c=document.getElementById("s6kid"); c.setAttribute("cx", x); c.setAttribute("cy", y); }}, 40.0);')
L('tl.to("#s6school", {opacity:1, duration:0.3}, 41.9); IN("#s6s", 41.9, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
sfx(38.25, "pop", 0.45); sfx(41.9, "sparkle", 0.4)

# S7 hospital: RM41 juta, ECG
L('IN("#s7a", 43.25, {x:-50}); IN("#s7h", 43.4, {scale:0.4}, 0.55);')
L('tl.to("#s7h", {scale:1.08, duration:0.18, yoyo:true, repeat:9, ease:"power2.out", repeatDelay:0.4}, 44.2);')
L('IN("#s7card", 44.3, {y:50}); COUNT("s7n", 41, 0, 44.5, 1.3);')
L('tl.fromTo("#s7ecg", {strokeDasharray:1400, strokeDashoffset:1400}, {strokeDashoffset:0, duration:2.4, ease:"none", immediateRender:false}, 46.4);')
L('IN("#s7m", 49.0, {y:12});')
sfx(43.4, "pop", 0.45); sfx(44.5, "impact-bass-1", 0.3); sfx(49.0, "pop", 0.4)

# S8 akhir hayat
L('IN("#s8a", 51.15, {y:-30}); IN("#s8h", 52.1, {scale:0.3, rotation:-30}, 0.8);')
L('tl.to("#s8h", {y:-10, duration:1.2, ease:"sine.inOut", yoyo:true, repeat:3}, 53.0);')
L('IN("#s8card", 54.4, {y:50});')
sfx(52.1, "sparkle", 0.35); sfx(54.4, "pop", 0.4)

# S9 every phase of life
L('IN("#s9a", 57.95, {scale:0.85});')
for i in range(5):
    L(f'IN("#s9r{i}", {58.3 + 0.18 * i:.2f}, {{x:-60}});')
    L(f'tl.set("#s9i{i}", {{className:"item on"}}, {60.45 + 0.32 * i:.2f}); tl.set("#s9i{i}", {{className:"item"}}, 57.6);')
    sfx(60.45 + 0.32 * i, "pop", 0.3)

# S10 thanks
L('IN("#s10card", 63.4, {y:50});')
L('tl.fromTo("#s10h div", {opacity:0, y:30}, {opacity:1, y:0, duration:0.35, ease:B, stagger:0.1, immediateRender:false}, 64.1);')
L('tl.set("#s10h div", {className:""}, 63.2); tl.set("#s10h div", {className:"on", stagger:0.12}, 65.95);')
sfx(65.95, "sparkle", 0.4)

# S11 tunaikan
L('IN("#s11a", 67.75, {scale:0.85}); IN("#s11b1", 68.4, {x:-50}); tl.fromTo("#s11ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 69.1); IN("#s11b2", 69.4, {scale:0.6}, 0.45);')
L('IN("#s11s", 70.0, {scale:1.6, keepRot:true, rotation:-4}, 0.3);')
sfx(69.35, "pop", 0.5)

# red wipes on chapter changes
for t in (9.65, 57.7, VO_END):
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
