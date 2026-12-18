#!/usr/bin/env python3
"""Build index.html for "Pembangunan Asnaf: Mualaf Bukan Pengakhiran" (MUST cream infographic style,
Pengetua as presenter). Voice-over from the Lembaga Zakat Selangor clip, then the MUST logo weave
and the MUST amil end card.
    cd mualaf-bukan-pengakhiran && python3 tools/make_index.py
"""
import re

VO_END = 60.1          # voice-over ends (speech stops at 59.6)
REVEAL = (60.1, 6.0)   # MUST logo weaving clip
END = (66.1, 8.0)      # MUST end card
TOTAL = END[0] + END[1]

# caption phrases: (start, text) ; *word* = red underlined keyword
# starts sit on measured pauses in the voice-over (transcript/pauses.txt)
CAPS = [
    (0.44, "Memeluk Islam ialah *permulaan*,"), (3.28, "*bukan pengakhiran*."),
    (4.84, "Selepas *syahadah*,"), (6.50, "datang *soalan baru*."),
    (8.42, "Bagaimana belajar *solat*?"), (9.96, "Di mana hendak *tinggal*?"), (11.70, "Siapa yang *membimbing*?"),
    (13.32, "Pada tahun *2025*,"), (15.28, "Zakat Selangor mengagihkan"), (16.70, "lebih *45 juta ringgit*"),
    (18.60, "kepada *4,748*"), (20.64, "keluarga *mualaf*."),
    (22.74, "Lebih *11 juta ringgit* ialah elaun"), (24.90, "untuk mualaf yang hadir ke *kelas asas agama*."),
    (27.96, "*3,686 orang* menerimanya."),
    (31.48, "Hampir *7 juta* lagi untuk elaun guru"), (33.50, "yang *mengajar* mereka."),
    (35.40, "Ada yang dibantu dengan *sewa rumah*."),
    (37.76, "Ada yang menerima *bantuan kewangan bulanan*"), (40.26, "ketika hidup sedang *berubah*."),
    (42.04, "Dan bagi yang memerlukan *tempat berlindung*,"), (44.66, "*Baitus Salam* membuka pintunya."),
    (46.80, "Menjadi Muslim bukan perjalanan *seorang diri*."),
    (49.94, "*Zakat anda* memastikan mereka"), (51.50, "tidak berjalan *sendirian*."),
    (53.90, "*Terima kasih* kerana menyambut saudara baru kita."),
    (56.84, "*Tunaikan zakat* anda"), (58.20, "di Lembaga Zakat Selangor."),
]

# scenes: id, start, end, chapter label
SCENES = [
    ("s1", 0.0, 4.7, "PERMULAAN"),
    ("s2", 4.7, 13.2, "SOALAN BAHARU"),
    ("s3", 13.2, 22.6, "AGIHAN 2025"),
    ("s4", 22.6, 35.1, "01 / 03 · KELAS AGAMA"),
    ("s5", 35.1, 41.8, "02 / 03 · KEWANGAN"),
    ("s6", 41.8, 46.6, "03 / 03 · PERLINDUNGAN"),
    ("s7", 46.6, 53.7, "BERSAMA"),
    ("s8", 53.7, 56.7, "TERIMA KASIH"),
    ("s9", 56.7, VO_END, "TUNAIKAN ZAKAT"),
]

SFX = []  # (t, file, vol)
def sfx(t, f, v): SFX.append((t, f, v))

def cap_html(i, t):
    t = re.sub(r"\*([^*]+)\*", r'<span class="kw">\1</span>', t)
    return f'<div class="cap" id="cap{i}"><span>{t}</span></div>'

# line icons, 200x200, stroke = currentColor
ICON = {
    "rumah": '<path d="M28 98 L100 36 L172 98"/><path d="M46 84 V168 H154 V84"/><rect x="84" y="116" width="32" height="52"/>',
    "sekolah": '<path d="M100 58 Q66 42 28 48 V160 Q66 156 100 172 Q134 156 172 160 V48 Q134 42 100 58 Z"/><path d="M100 58 V172"/>',
    "solat": '<path d="M44 170 V112 Q44 62 100 44 Q156 62 156 112 V170"/><path d="M100 44 V20"/><path d="M90 28 Q100 18 110 28"/><path d="M24 170 H176"/><path d="M84 170 V136 Q100 118 116 136 V170"/>',
    "orang": '<circle cx="100" cy="62" r="30"/><path d="M42 174 Q42 110 100 110 Q158 110 158 174"/>',
    "bimbing": '<circle cx="72" cy="62" r="26"/><circle cx="140" cy="84" r="19"/><path d="M22 172 Q22 108 72 108 Q122 108 122 172"/><path d="M112 172 Q114 124 140 124 Q168 124 172 172"/>',
    "keluarga": '<circle cx="58" cy="66" r="22"/><circle cx="142" cy="66" r="22"/><circle cx="100" cy="102" r="16"/><path d="M18 168 Q18 108 58 108 Q86 108 94 128"/><path d="M182 168 Q182 108 142 108 Q114 108 106 128"/><path d="M72 172 Q72 132 100 132 Q128 132 128 172"/>',
    "guru": '<rect x="18" y="28" width="112" height="78"/><path d="M40 52 H104 M40 78 H84"/><circle cx="152" cy="98" r="20"/><path d="M112 174 Q114 132 152 132 Q188 132 190 174"/><path d="M128 120 L104 98"/>',
    "duit": '<ellipse cx="100" cy="52" rx="62" ry="20"/><path d="M38 52 V92 Q100 128 162 92 V52"/><path d="M38 92 V132 Q100 168 162 132 V92"/>',
    "pintu": '<path d="M42 176 V92 Q100 22 158 92 V176"/><path d="M20 176 H180"/>',
}
def icon(k, cls="ico", extra=""):
    return f'<svg class="{cls}" viewBox="0 0 200 200" {extra}><g fill="none" stroke="currentColor" stroke-width="11" stroke-linejoin="round" stroke-linecap="round">{ICON[k]}</g></svg>'

QS = [("solat", "Belajar solat?"), ("rumah", "Tempat tinggal?"), ("bimbing", "Pembimbing?")]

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
      .tl3 { margin-top:40px; }
      .tl3 .row { margin-top:24px; }
      .tl3 .num { width:110px; height:110px; position:relative; }
      .tl3 .num .q2 { font:800 64px/1 "Poppins",sans-serif; }
      .tl3 .num svg { position:absolute; inset:18px; width:74px; height:74px; color:#fff; }
      .tl3 .item { height:110px; font-size:46px; }
      .num.green { background:var(--green); }
      .num svg { width:56px; height:56px; color:#fff; }
      #s3r { margin-top:26px; } #s3r .num { width:96px; height:96px; } #s3r .item { height:96px; font-size:44px; }
      #s4r { margin-top:30px; } #s4r .item { font-size:40px; }
      .endbox { display:inline-block; position:relative; padding:14px 40px; }
      .endbox b { font-size:44px; color:#59606f; }
      .brow .t svg { width:52px; height:52px; color:var(--navy); flex:none; align-self:center; }
      .brow { margin-top:34px; }
      .door { position:relative; width:300px; height:300px; margin:36px auto 0; color:var(--navy); }
      .door .ico { position:relative; z-index:2; }
      .door .leaf { position:absolute; left:23%; top:16%; width:54%; height:72%; background:var(--navy); border-radius:150px 150px 0 0; transform-origin:0 50%; z-index:1; }
      .door .glowin { position:absolute; left:23%; top:16%; width:54%; height:72%; background:var(--gold); border-radius:150px 150px 0 0; z-index:0; }
      #s7h { margin-top:90px; }
      #s7h div { width:120px; height:120px; padding:20px; }
      #s7h div:nth-child(3).on { background:var(--red); border-color:var(--red); }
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

      <!-- S1 hook: permulaan, bukan pengakhiran -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Pembangunan Asnaf · 2025</small><strong>Mualaf bukan pengakhiran</strong></div>
        <div class="flow" style="margin-top:60px">
          <div class="box green" id="s1b1"><small class="mono">Titik mula</small><b>Syahadah</b></div>
          <div class="arrow" id="s1ar"></div>
          <div class="box navy" id="s1b2"><small class="mono">Seterusnya</small><b>Hidup baharu</b></div>
        </div>
        <div style="text-align:center;margin-top:46px"><div class="box endbox" id="s1end"><b>Tamat?</b><div class="strike" id="s1x" style="left:-8px;right:-8px;height:10px"></div></div></div>
        <div style="text-align:center;margin-top:30px"><span class="stamp mono" id="s1s" style="border-color:var(--red);color:var(--red)">Bukan pengakhiran</span></div>
      </div>

      <!-- S2 soalan baharu -->
      <div id="s2" class="scene">
        <div class="lbl" id="s2a"><small class="mono">Selepas syahadah</small><strong>Datang soalan baru</strong></div>
        <div class="tl3"><div class="row" id="s2r0"><div class="num qn"><span class="q2">?</span>{icon("solat", "ico q3")}</div><div class="item">Belajar solat?</div></div><div class="row" id="s2r1"><div class="num qn"><span class="q2">?</span>{icon("rumah", "ico q3")}</div><div class="item">Tempat tinggal?</div></div><div class="row" id="s2r2"><div class="num qn"><span class="q2">?</span>{icon("bimbing", "ico q3")}</div><div class="item">Pembimbing?</div></div></div>
      </div>

      <!-- S3 agihan 2025 -->
      <div id="s3" class="scene">
        <div class="lbl navy" id="s3a"><small class="mono">Zakat Selangor · Tahun</small><strong>2025</strong></div>
        <div class="card" id="s3card" style="margin-top:30px">
          <div class="bar mono">Jumlah agihan · asnaf mualaf</div>
          <div class="body"><div class="big n">RM<span id="s3n">0.0</span><span class="u"> juta</span></div>
          <div class="sub" id="s3sub">diagihkan oleh <b>Zakat Selangor</b></div></div>
        </div>
        <div class="row" id="s3r"><div class="num green">{icon("keluarga")}</div><div class="item"><span id="s3f">0</span>&nbsp;keluarga <span class="mono">Mualaf</span></div></div>
        <div class="meta mono" id="s3m">Sumber: Laporan Bersepadu 2025, Zakat Selangor</div>
      </div>

      <!-- S4 kelas asas agama -->
      <div id="s4" class="scene">
        <div class="lbl navy" id="s4a"><small class="mono">Bantuan 01 · Pendidikan</small><strong>Kelas asas agama</strong></div>
        <div class="split">
          <div class="hero" id="s4h">{icon("sekolah")}</div>
          <div class="card" id="s4card">
            <div class="bar mono">Elaun kehadiran</div>
            <div class="body"><div class="big n">RM<span id="s4n">0.0</span><span class="u"> juta</span></div>
            <div class="sub" id="s4sub"><b id="s4p">0</b> penerima</div></div>
          </div>
        </div>
        <div class="row" id="s4r"><div class="num">{icon("guru")}</div><div class="item hot" id="s4i">RM6.8 juta <span class="mono">Elaun guru · 183</span></div></div>
      </div>

      <!-- S5 kewangan: sewa rumah + bantuan bulanan -->
      <div id="s5" class="scene">
        <div class="lbl" id="s5a"><small class="mono">Bantuan 02 · Kebajikan</small><strong>Ketika hidup berubah</strong></div>
        <div class="brow" id="s5r1"><div class="t">{icon("rumah","")}<b>Sewa rumah</b><span class="mono">755 penerima</span><span class="v">RM5.0j</span></div><div class="track"><div class="fill" id="s5f1"></div></div></div>
        <div class="brow" id="s5r2"><div class="t">{icon("duit","")}<b>Bantuan bulanan</b><span class="mono">1,874 penerima</span><span class="v">RM7.3j</span></div><div class="track"><div class="fill g" id="s5f2"></div></div></div>
        <div class="dots" id="s5dots">{''.join('<b class="dot"></b>' for _ in range(12))}</div>
        <div class="meta mono" id="s5m">Setiap bulan · ketika hidup sedang berubah</div>
      </div>

      <!-- S6 Baitus Salam -->
      <div id="s6" class="scene">
        <div class="lbl red" id="s6a"><small class="mono">Bantuan 03 · Tempat berlindung</small><strong>Baitus Salam</strong></div>
        <div class="door" id="s6d">
          <div class="glowin" id="s6g"></div>
          <div class="leaf" id="s6leaf"></div>
          {icon("pintu")}
        </div>
        <div style="text-align:center;margin-top:26px"><span class="stamp mono" id="s6s">Membuka pintunya</span></div>
        <div class="meta mono" id="s6m">Pusat perlindungan mualaf</div>
      </div>

      <!-- S7 bersama -->
      <div id="s7" class="scene">
        <div class="lbl green" id="s7a"><small class="mono">Menjadi Muslim</small><strong>Bukan seorang diri</strong></div>
        <div class="heart" id="s7h">{''.join(f'<div>{icon("orang")}</div>' for _ in range(5))}</div>
        <div style="text-align:center;margin-top:40px"><span class="stamp mono" id="s7s">Zakat anda menemani mereka</span></div>
      </div>

      <!-- S8 terima kasih -->
      <div id="s8" class="scene">
        <div class="card" id="s8card" style="margin-top:40px">
          <div class="bar mono">Terima kasih</div>
          <div class="body">
            <div class="big" style="color:var(--ink)">Kerana menyambut <span style="color:var(--red)">saudara baru</span> kita</div>
            <div class="sub mono">Kepada setiap pembayar zakat</div>
          </div>
        </div>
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
L('tl.set(["#s2 .q3","#s5dots .dot","#s7h div"], {opacity:0}, 0);')
L('IN("#s1a", 0.15, {y:-30, scale:0.92});')
L('IN("#s1b1", 0.6, {scale:0.6}, 0.45); tl.set("#s1ar", {scaleX:0}, 0); tl.fromTo("#s1ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 1.3); IN("#s1b2", 1.85, {scale:0.6}, 0.45);')
L('IN("#s1end", 3.0, {y:30}); tl.set("#s1x", {scaleX:0}, 0); tl.fromTo("#s1x", {scaleX:0}, {scaleX:1, duration:0.3, ease:"power2.out", immediateRender:false}, 3.4);')
L('IN("#s1s", 3.75, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
sfx(0.1, "impact-bass-1", 0.35); sfx(0.6, "pop", 0.45); sfx(1.85, "pop", 0.45); sfx(3.4, "pop", 0.45); sfx(3.75, "pop", 0.5)

# S2 three questions: "?" tiles flip to icons as each is asked
L('IN("#s2a", 4.85, {y:-30});')
for i, t in enumerate((8.42, 9.96, 11.70)):
    L(f'IN("#s2r{i}", {t - 0.05:.2f}, {{x:-60}});')
    L(f'tl.to("#s2r{i} .q3", {{opacity:1, duration:0.25}}, {t + 0.55:.2f});')
    L(f'tl.set("#s2r{i} .q2", {{opacity:1}}, 4.7); tl.to("#s2r{i} .q2", {{opacity:0, duration:0.15}}, {t + 0.5:.2f});')
    sfx(t - 0.05, "pop", 0.45)
L('tl.to("#s2r0 .item, #s2r1 .item", {opacity:0.55, duration:0.3}, 11.7);')

# S3 agihan 2025: RM45.5 juta, 4,748 keluarga
L('IN("#s3a", 13.35, {x:-50});')
L('IN("#s3card", 15.3, {y:50}); COUNT("s3n", 45.5, 1, 16.75, 1.5);')
L('IN("#s3r", 18.6, {x:-60}); COUNT("s3f", 4748, 0, 18.7, 1.8);')
L('IN("#s3m", 20.7, {y:12});')
sfx(13.35, "pop", 0.45); sfx(16.7, "impact-bass-1", 0.35); sfx(18.6, "pop", 0.45); sfx(20.64, "sparkle", 0.35)

# S4 kelas asas agama: RM11.3 juta, 3,686 penerima, RM6.8 juta guru
L('IN("#s4a", 22.75, {x:-50}); IN("#s4h", 22.9, {scale:0.4, y:40}, 0.55);')
L('IN("#s4card", 23.0, {y:50}); COUNT("s4n", 11.3, 1, 23.1, 1.3);')
L('tl.to("#s4h", {rotation:-6, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 25.7);')
L('COUNT("s4p", 3686, 0, 28.0, 1.6); tl.to("#s4sub", {scale:1.12, duration:0.2, yoyo:true, repeat:1}, 29.7);')
L('IN("#s4r", 31.5, {x:-60});')
sfx(22.9, "pop", 0.45); sfx(23.1, "impact-bass-1", 0.3); sfx(28.0, "pop", 0.4); sfx(31.5, "pop", 0.5)

# S5 sewa rumah + bantuan bulanan (bars share of the RM45.5 juta)
L('IN("#s5a", 35.2, {x:-50});')
L('IN("#s5r1", 35.45, {x:-60}); tl.set("#s5f1", {scaleX:0}, 0); tl.fromTo("#s5f1", {scaleX:0}, {scaleX:0.11, duration:0.9, ease:"power3.out", immediateRender:false}, 36.2);')
L('IN("#s5r2", 37.8, {x:-60}); tl.set("#s5f2", {scaleX:0}, 0); tl.fromTo("#s5f2", {scaleX:0}, {scaleX:0.16, duration:0.9, ease:"power3.out", immediateRender:false}, 38.6);')
L('tl.fromTo("#s5dots .dot", {opacity:0, scale:0.4}, {opacity:1, scale:1, duration:0.25, ease:B, stagger:0.04, immediateRender:false}, 39.2);')
L('tl.to("#s5dots .dot", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", duration:0.12, stagger:0.06}, 40.3);')
L('IN("#s5m", 39.5, {y:12});')
sfx(35.45, "pop", 0.45); sfx(37.8, "pop", 0.45); sfx(40.3, "sparkle", 0.35)

# S6 Baitus Salam: the door swings open
L('IN("#s6a", 41.95, {y:-30}); IN("#s6d", 42.3, {scale:0.5, y:40}, 0.55);')
L('tl.set("#s6leaf", {scaleX:1}, 0); tl.set("#s6g", {opacity:0}, 0);')
L('tl.to("#s6leaf", {scaleX:0.08, duration:0.9, ease:"power2.inOut"}, 44.7); tl.to("#s6g", {opacity:1, duration:0.6}, 44.9);')
L('IN("#s6s", 45.3, {scale:1.8, keepRot:true, rotation:-4}, 0.3); IN("#s6m", 43.0, {y:12});')
sfx(42.3, "pop", 0.45); sfx(44.7, "sparkle", 0.4); sfx(45.3, "pop", 0.45)

# S7 bersama: one person, then others join
L('IN("#s7a", 46.9, {scale:0.85});')
L('tl.fromTo("#s7h div:nth-child(3)", {opacity:0, y:30}, {opacity:1, y:0, duration:0.4, ease:B, immediateRender:false}, 47.4);')
L('tl.fromTo("#s7h div:not(:nth-child(3))", {opacity:0, y:30}, {opacity:1, y:0, duration:0.35, ease:B, stagger:0.12, immediateRender:false}, 50.0);')
L('tl.set("#s7h div", {className:""}, 46.5); tl.set("#s7h div:nth-child(3)", {className:"on"}, 47.4); tl.set("#s7h div", {className:"on"}, 51.5);')
L('IN("#s7s", 51.6, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
sfx(47.4, "pop", 0.45); sfx(50.0, "pop", 0.4); sfx(51.5, "sparkle", 0.4)

# S8 terima kasih
L('IN("#s8card", 53.85, {y:50});')
sfx(53.9, "sparkle", 0.35)

# S9 tunaikan
L('IN("#s9a", 56.85, {scale:0.85}); IN("#s9b1", 57.4, {x:-50}); tl.set("#s9ar", {scaleX:0}, 0); tl.fromTo("#s9ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 58.0); IN("#s9b2", 58.4, {scale:0.6}, 0.45);')
L('IN("#s9s", 58.8, {scale:1.6, keepRot:true, rotation:-4}, 0.3);')
sfx(58.35, "pop", 0.5)

# red wipes on chapter changes
for t in (13.2, 46.6, VO_END):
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
