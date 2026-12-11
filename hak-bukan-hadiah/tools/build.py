#!/usr/bin/env python3
"""Build index.html for "Hak Bukan Hadiah" (Tadabbur Zakat, Surah Az-Zariyat 51:19).

Same house style as the Riqab video: cream infographic, navy/green/red cards, mono labels,
captions with red underlined keywords, the MUST principal as a cartoon presenter, then the
MUST logo reveal and the contact end card. Voice: the LZS voice-over (assets/audio/vo.mp3).

    python3 tools/build.py      (from the project folder)
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "index.html")

VO_END = 43.6                      # LZS voice-over, cut before their own logo outro
REVEAL, END = VO_END, VO_END + 6.0 # MUST logo reveal (6 s), then end card (8 s)
TOTAL = END + 8.0

# scene id, start, chapter label (end = next start)
SCENES = [
    ("s1", 0.0,   "01 · SOALAN"),
    ("s2", 6.9,   "01 · FIRMAN"),
    ("s3", 20.2,  "02 · PERKATAAN"),
    ("s4", 25.9,  "02 · BAHAGIAN"),
    ("s5", 31.55, "03 · GOLONGAN"),
    ("s6", 36.9,  "03 · ZAKAT"),
    ("s7", 40.25, "TUNAIKAN"),
]
WIPES = [20.2, 36.9, VO_END]       # red wipe lands on these cuts

# caption start, text (*word* = red keyword); a caption holds until the next one,
# or until its explicit end when a pause follows
CAPS = [
    (0.00, "Bila kita membayar *zakat*,", 2.2),
    (2.26, "adakah kita sedang *memberi*?", 3.5),
    (3.56, "atau sebenarnya *memulangkan*?", 6.6),
    (7.10, "Allah berfirman dalam", 8.2),
    (8.24, "*Surah Az-Zariyat* ayat 19", 10.1),
    (10.20, "yang bermaksud:", 11.35),
    (11.42, "“Dan pada harta-harta mereka", 13.85),
    (13.90, "ada *hak* untuk orang miskin", 15.6),
    (15.66, "yang meminta,", 16.3),
    (16.34, "dan orang miskin yang", 17.9),
    (17.98, "*menahan diri* daripada meminta.”", 19.95),
    (20.38, "Perhatikan perkataan", 21.5),
    (21.54, "yang *Allah pilih*.", 22.95),
    (23.02, "*Hak*,", 23.68),
    (23.72, "bukan hadiah,", 24.9),
    (24.96, "bukan belas ihsan.", 25.98),
    (26.02, "Dalam harta yang kita miliki,", 28.4),
    (28.46, "ada *bahagian*", 29.2),
    (29.24, "yang Allah tetapkan", 30.38),
    (30.42, "untuk *orang lain*.", 31.6),
    (31.70, "Ada yang *meminta* dan ada yang", 33.58),
    (33.62, "*tidak pernah* meminta", 35.08),
    (35.12, "kerana menjaga *maruah*.", 36.95),
    (37.02, "Zakat memastikan", 38.1),
    (38.14, "*kedua-duanya*", 39.0),
    (39.04, "tidak terlepas.", 40.3),
    (40.38, "*Tunaikan zakat* anda", 41.46),
    (41.50, "di Lembaga Zakat Selangor.", 43.45),
]

# sfx: (time, file, volume)
SFX = [
    (0.10, "impact-bass-1", 0.3), (2.95, "pop", 0.45), (5.25, "pop", 0.5),
    (6.77, "whoosh", 0.22), (8.20, "pop", 0.4), (11.35, "pop", 0.35), (14.25, "pop", 0.5), (17.0, "pop", 0.35),
    (20.07, "whoosh", 0.25), (22.95, "impact-bass-1", 0.35), (23.95, "pop", 0.45), (25.25, "pop", 0.45),
    (25.77, "whoosh", 0.22), (28.7, "pop", 0.4), (29.65, "sparkle", 0.3),
    (31.42, "whoosh", 0.22), (32.05, "pop", 0.45), (33.75, "pop", 0.45), (35.65, "pop", 0.4),
    (36.77, "whoosh", 0.25), (38.6, "pop", 0.4), (39.35, "sparkle", 0.4),
    (40.12, "whoosh", 0.22), (41.85, "pop", 0.4), (42.8, "pop", 0.5),
    (47.95, "impact-bass-1", 0.3), (49.6, "whoosh", 0.3), (50.35, "pop", 0.4), (51.2, "pop", 0.5),
    (51.9, "pop", 0.3), (52.2, "pop", 0.3), (52.5, "pop", 0.3), (53.2, "sparkle", 0.35),
]
SFX_DUR = {"impact-bass-1": 1.6, "pop": 0.4, "whoosh": 0.6, "sparkle": 1.2}

PERSON = '<svg viewBox="0 0 24 24" fill="#fff"><circle cx="12" cy="7" r="4.2"/><path d="M3.5 22c0-5 3.8-8.2 8.5-8.2s8.5 3.2 8.5 8.2z"/></svg>'
ASKER = ('<svg viewBox="0 0 24 24" fill="#fff"><circle cx="10" cy="7" r="4.2"/>'
         '<path d="M1.5 22c0-5 3.8-8.2 8.5-8.2 2.2 0 4.2.7 5.6 2L19.5 9l2.3 1.2-4.2 8.3c.3 1.1.4 2.3.4 3.5z"/></svg>')
CHECK = '<svg viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def cap_html(text):
    return re.sub(r"\*([^*]+)\*", r'<span class="kw">\1</span>', text)


def build():
    T = []  # timeline lines
    add = T.append
    ends = [s[1] for s in SCENES[1:]] + [VO_END]
    for (sid, t0, _), t1 in zip(SCENES, ends):
        add(f'tl.set("#{sid}", {{opacity:1}}, {t0}); tl.set("#{sid}", {{opacity:0}}, {t1});')
        add(f'tl.fromTo("#ch_{sid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.35, ease:E, immediateRender:false}}, {t0}); tl.set("#ch_{sid}", {{opacity:0}}, {t1});')
    for i, (t0, _, t1) in enumerate(CAPS):
        add(f'tl.fromTo("#cap{i}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.22, ease:"power2.out", immediateRender:false}}, {t0}); tl.set("#cap{i}", {{opacity:0}}, {t1});')
    # presenter: rise, gentle sway, a small nod on every phrase
    add('tl.fromTo("#host", {y:700}, {y:0, duration:0.8, ease:E, immediateRender:false}, 0);')
    add(f'tl.to("#host", {{rotation:1.2, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{int((VO_END - 1.6) / 1.6) - 1}}}, 0.8);')
    for t0, _, _ in CAPS[1:]:
        add(f'tl.to("#host", {{scale:1.025, duration:0.16, ease:"power2.out", yoyo:true, repeat:1}}, {t0});')
    add('tl.fromTo("#tag", {opacity:0, x:-30}, {opacity:1, x:0, duration:0.45, ease:E, immediateRender:false}, 0.7); tl.to("#tag", {opacity:0, duration:0.3}, 4.6);')
    add(f'tl.to("#host", {{y:700, duration:0.4, ease:"power2.in"}}, {VO_END - 0.4});')
    for w in WIPES:
        add(f'tl.fromTo("#wipe", {{x:-1100}}, {{x:0, duration:0.22, ease:"power2.in", immediateRender:false}}, {w - 0.22:.2f});')
        add(f'tl.to("#wipe", {{x:1100, duration:0.28, ease:"power2.out"}}, {w});')

    caps = "".join(f'<div class="cap" id="cap{i}"><span>{cap_html(t)}</span></div>' for i, (_, t, _) in enumerate(CAPS))
    chaps = "".join(f'<span id="ch_{sid}">{lbl}</span>' for sid, _, lbl in SCENES)
    sfx = "\n".join(
        f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t:.2f}" '
        f'data-duration="{SFX_DUR[f]}" data-volume="{v}" data-track-index="2"></audio>'
        for i, (t, f, v) in enumerate(SFX))

    html = TEMPLATE
    for k, v in {"__TOTAL__": f"{TOTAL:.1f}", "__VO__": f"{VO_END}", "__REVEAL__": f"{REVEAL}", "__END__": f"{END}",
                 "__CAPS__": caps, "__CHAPS__": chaps, "__SFX__": sfx, "__GEN__": "\n      ".join(T),
                 "__PERSON__": PERSON, "__ASKER__": ASKER, "__CHECK__": CHECK}.items():
        html = html.replace(k, v)
    open(OUT, "w", encoding="utf8").write(html)
    print(f"index.html: {TOTAL:.1f}s, {len(CAPS)} captions, {len(SCENES)} scenes, {len(SFX)} sfx")


TEMPLATE = r'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Poppins"; src: url("assets/fonts/Poppins-600.woff2") format("woff2"); font-weight: 600; }
      @font-face { font-family: "Poppins"; src: url("assets/fonts/Poppins-800.woff2") format("woff2"); font-weight: 800; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-400.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-700.woff2") format("woff2"); font-weight: 700; }
      @font-face { font-family: "Mono"; src: url("assets/fonts/JetBrainsMono.woff2") format("woff2"); font-weight: 400 800; }
      :root { --cream:#f4f1ea; --ink:#1b2236; --navy:#1f2b4a; --green:#1f8a5b; --red:#d4553a; --gold:#d9a531; --line:#2a2f3d; --grey:#59606f; }
      * { margin:0; padding:0; box-sizing:border-box; }
      html, body { width:1080px; height:1920px; overflow:hidden; background:var(--cream); }
      #root { position:relative; width:100%; height:100%; overflow:hidden; background:var(--cream); color:var(--ink); font-family:"Inter",Arial,sans-serif; }
      .paper { position:absolute; inset:0; background:
          radial-gradient(1200px 900px at 50% 40%, rgba(255,255,255,.55), rgba(255,255,255,0) 70%), var(--cream); }
      .mono { font-family:"Mono",monospace; font-weight:700; letter-spacing:.08em; text-transform:uppercase; }
      /* header */
      #hdr { position:absolute; left:80px; right:120px; top:150px; height:104px; display:flex; align-items:center; gap:20px; z-index:30; }
      #hdr img { width:100px; height:auto; }
      #hdr .who { font-size:27px; line-height:1.25; color:var(--ink); }
      #hdr .who b { color:var(--green); }
      #chap { margin-left:auto; position:relative; height:34px; width:250px; text-align:right; font-size:24px; color:var(--grey); }
      #chap span { position:absolute; right:0; top:0; white-space:nowrap; opacity:0; }
      #rule { position:absolute; left:80px; right:120px; top:268px; height:4px; background:var(--line); z-index:30; transform-origin:0 50%; }
      /* scenes: content spread over the whole box */
      .scene { position:absolute; left:80px; right:120px; top:296px; height:840px; opacity:0; z-index:10;
               display:flex; flex-direction:column; justify-content:space-evenly; }
      .scene > .lbl { align-self:flex-start; }
      .lbl { display:inline-block; border:4px solid var(--line); background:#fff; padding:16px 26px 20px; }
      .lbl small { display:block; font-size:28px; color:var(--grey); margin-bottom:8px; }
      .lbl strong { font:800 72px/1.06 "Poppins",sans-serif; color:var(--ink); }
      .lbl.navy { background:var(--navy); border-color:var(--navy); } .lbl.navy small { color:#aab3c8; } .lbl.navy strong { color:#fff; }
      .lbl.green { background:var(--green); border-color:var(--green); } .lbl.green small { color:#cfeadc; } .lbl.green strong { color:#fff; }
      .lbl.red { background:var(--red); border-color:var(--red); } .lbl.red small { color:#ffd9cf; } .lbl.red strong { color:#fff; }
      .card { border:4px solid var(--line); background:#fff; }
      .card .bar { background:var(--navy); color:#fff; text-align:center; font-size:28px; padding:18px; }
      .card .body { padding:34px 36px 38px; text-align:center; }
      .card .big { font:800 68px/1.1 "Poppins",sans-serif; color:var(--red); }
      .card .sub { margin-top:18px; font-size:28px; color:var(--grey); }
      .flow { display:flex; align-items:center; justify-content:center; gap:24px; }
      .flow .box b, .flow .box small { white-space:nowrap; }
      .box { border:4px solid var(--line); padding:22px 26px; text-align:center; background:#fff; }
      .box b { display:block; font:800 46px/1.1 "Poppins",sans-serif; }
      .box small { display:block; margin-bottom:8px; font-size:26px; color:var(--grey); }
      .box.navy { background:var(--navy); border-color:var(--navy); color:#fff; } .box.navy small { color:#aab3c8; }
      .box.green { background:var(--green); border-color:var(--green); color:#fff; } .box.green small { color:#cfeadc; }
      .box.red { background:var(--red); border-color:var(--red); color:#fff; } .box.red small { color:#ffd9cf; }
      .arrow { width:120px; height:8px; background:var(--line); position:relative; transform-origin:0 50%; flex:none; }
      .arrow::after { content:""; position:absolute; right:-4px; top:-14px; border:18px solid transparent; border-left:26px solid var(--line); border-right:0; }
      .person { width:120px; height:120px; margin:0 auto; background:var(--green); display:grid; place-items:center; position:relative; }
      .person svg { width:70px; height:70px; }
      .person.navy { background:var(--navy); }
      .stamp { display:inline-block; border:5px solid var(--green); color:var(--green); padding:14px 28px; font-size:32px; transform:rotate(-4deg); background:#fff; }
      .stamp.red { border-color:var(--red); color:var(--red); }
      .center { text-align:center; }
      /* s1: memberi vs memulangkan */
      .swap { display:flex; align-items:center; justify-content:center; gap:34px; margin-top:110px; }
      .hand { width:220px; height:220px; border:4px solid var(--line); background:#fff; display:grid; place-items:center; text-align:center; }
      .hand b { font:800 42px/1.1 "Poppins",sans-serif; } .hand small { display:block; font-size:24px; color:var(--grey); margin-top:6px; }
      .coin { width:130px; height:130px; border-radius:50%; background:var(--gold); border:7px solid #b9861b; display:grid; place-items:center;
              font:800 42px/1 "Poppins",sans-serif; color:#3b2a00; position:relative; z-index:2; }
      .q2 { display:flex; justify-content:center; gap:24px; }
      .q2 .box { width:428px; padding:22px 12px; } .q2 .box b { font-size:48px; }
      .strike { position:relative; }
      .strike i { position:absolute; left:-6%; right:-6%; top:50%; height:9px; margin-top:-4px; background:var(--red); transform-origin:0 50%; }
      /* s2: ayat card */
      #s2card .body { text-align:left; padding:30px 40px 36px; }
      .ln { font:800 56px/1.2 "Poppins",sans-serif; color:var(--ink); margin-top:14px; }
      .ln .hk { color:#fff; background:var(--red); padding:0 14px; }
      .quote { font:800 160px/0.7 "Poppins",sans-serif; color:var(--red); height:76px; }
      .src { margin-top:24px; font-size:26px; color:var(--grey); }
      /* s3: HAK */
      #hak { font:800 360px/0.9 "Poppins",sans-serif; color:var(--red); text-align:center; letter-spacing:.02em; }
      .nots { display:flex; justify-content:center; gap:24px; }
      .nots .box { width:428px; } .nots .box b { font-size:50px; color:var(--grey); }
      /* s4: pie */
      .pie { display:flex; align-items:center; justify-content:center; gap:36px; }
      .pie svg { width:440px; height:440px; display:block; flex:none; }
      .legend { display:grid; gap:34px; }
      .lg { display:flex; align-items:center; gap:16px; font:800 40px/1.1 "Poppins",sans-serif; }
      .lg i { width:56px; height:56px; flex:none; }
      .lg small { display:block; font:700 24px "Mono",monospace; letter-spacing:.04em; color:var(--grey); margin-top:6px; text-transform:uppercase; }
      /* s5 / s6: two groups */
      .two { display:flex; justify-content:center; gap:60px; }
      .grp { width:400px; text-align:center; }
      .grp .person { width:250px; height:250px; } .grp .person > svg { width:150px; height:150px; }
      .grp b { display:block; font:800 46px/1.12 "Poppins",sans-serif; margin-top:24px; }
      .grp small { display:block; font-size:26px; color:var(--grey); margin-top:10px; }
      .tick { position:absolute; right:-30px; top:-30px; width:92px; height:92px; border-radius:50%; background:var(--green); border:6px solid #fff;
              display:grid; place-items:center; } .tick svg { width:54px; height:54px; }
      /* captions */
      #caps { position:absolute; left:80px; right:120px; top:1150px; height:170px; z-index:40; }
      .cap { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; text-align:center;
              font:800 60px/1.18 "Poppins",sans-serif; color:var(--ink); opacity:0; }
      .kw { color:var(--red); text-decoration:underline; text-decoration-thickness:7px; text-underline-offset:10px; }
      /* presenter */
      #host { position:absolute; left:50%; bottom:-6px; width:660px; margin-left:-330px; z-index:35; transform-origin:50% 100%; }
      #host img { display:block; width:100%; height:auto; }
      #tag { position:absolute; left:660px; top:1440px; z-index:36; background:var(--navy); color:#fff; padding:14px 24px; font-size:28px; opacity:0; }
      #tag b { display:block; font:800 40px/1.1 "Poppins",sans-serif; letter-spacing:0; text-transform:none; margin-top:4px; }
      #wipe { position:absolute; top:0; bottom:0; left:0; width:1080px; background:var(--red); z-index:80; }
      /* logo reveal */
      #revealcam { position:absolute; inset:0; z-index:60; opacity:0; }
      #revealcam video { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }
      #revealTxt { position:absolute; left:80px; right:120px; top:230px; z-index:61; text-align:center; color:#fff; opacity:0; }
      #revealTxt .mono { font-size:32px; color:#e9c46a; }
      #revealTxt h2 { font:800 76px/1.1 "Poppins",sans-serif; margin-top:14px; }
      #revealBadge { position:absolute; left:80px; right:120px; top:1340px; z-index:61; text-align:center; opacity:0; }
      #revealBadge span { display:inline-block; background:var(--gold); color:#1d1400; padding:20px 34px; font:800 48px "Poppins",sans-serif; }
      /* end card */
      #endc { position:absolute; inset:0; z-index:50; opacity:0; }
      #endc .logo { position:absolute; left:400px; top:150px; width:240px; }
      #endc .name { position:absolute; left:80px; right:120px; top:425px; text-align:center; font:800 56px/1.12 "Poppins",sans-serif; }
      #endc .amil { position:absolute; left:80px; right:120px; top:590px; }
      #endc .amil .bar { font-size:28px; }
      #endc .amil .body { padding:24px 26px 26px; }
      #endc .amil .big { font-size:52px; color:var(--green); }
      #endc .amil .sub { font-size:30px; margin-top:12px; color:var(--ink); }
      #endc .amil .sub b { color:var(--red); }
      #endc .pct { position:absolute; right:150px; top:170px; width:190px; height:190px; border-radius:50%; background:var(--red); color:#fff;
                    display:grid; place-items:center; text-align:center; font:800 60px/1 "Poppins",sans-serif; transform:rotate(8deg); }
      #endc .pct small { display:block; font:700 24px "Mono",monospace; letter-spacing:.05em; margin-top:8px; }
      #endc .contact { position:absolute; left:80px; right:120px; top:955px; }
      #endc .crow { display:flex; align-items:center; border:4px solid var(--line); background:#fff; margin-top:14px; }
      #endc .crow .k { background:var(--navy); color:#fff; padding:0 18px; font-size:24px; width:200px; flex:none; align-self:stretch; display:flex; align-items:center; }
      #endc .crow .v { padding:12px 22px; font:800 40px/1.12 "Poppins",sans-serif; }
      #endc .crow .v small { display:block; font:600 30px "Poppins",sans-serif; color:var(--grey); }
      #endc .jom { position:absolute; left:80px; right:120px; top:1365px; text-align:center; font:800 54px/1.15 "Poppins",sans-serif; color:var(--ink); }
      #endc .jom span { color:var(--green); }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-fps="30" data-width="1080" data-height="1920">
      <div class="paper"></div>

      <div id="hdr">
        <img src="assets/images/logo.png" alt="" />
        <div class="who mono"><b>MUST</b> · Penolong Amil<br/>Bertauliah Zakat Selangor</div>
        <div id="chap" class="mono">__CHAPS__</div>
      </div>
      <div id="rule"></div>

      <!-- S1 title + question: memberi atau memulangkan? -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Tadabbur Zakat</small><strong>Hak, Bukan Hadiah</strong></div>
        <div class="swap" style="margin-top:60px">
          <div class="hand" id="s1h1"><div><b>Kita</b><small class="mono">Pembayar</small></div></div>
          <div class="coin" id="s1coin">RM</div>
          <div class="hand" id="s1h2"><div><b>Asnaf</b><small class="mono">Penerima</small></div></div>
        </div>
        <div class="q2">
          <div class="box" id="s1q1"><small class="mono">Adakah kita</small><b>Memberi?</b></div>
          <div class="box red" id="s1q2"><small class="mono">Atau sebenarnya</small><b>Memulangkan?</b></div>
        </div>
      </div>

      <!-- S2 Surah Az-Zariyat 51:19 -->
      <div id="s2" class="scene">
        <div class="card" id="s2card">
          <div class="bar mono">Allah berfirman · Surah Az-Zariyat : 19</div>
          <div class="body">
            <div class="quote" id="s2q">“</div>
            <div class="ln" id="s2l1">Dan pada harta-harta mereka,</div>
            <div class="ln" id="s2l2">ada <span class="hk" id="s2hk">hak</span> untuk orang miskin yang meminta,</div>
            <div class="ln" id="s2l3">dan orang miskin yang menahan diri daripada meminta.</div>
            <div class="src mono" id="s2src">Al-Quran 51:19 · terjemahan maksud</div>
          </div>
        </div>
      </div>

      <!-- S3 the word Allah chose: HAK, not hadiah, not belas ihsan -->
      <div id="s3" class="scene">
        <div class="lbl" id="s3a"><small class="mono">Perhatikan perkataan</small><strong>Yang Allah pilih</strong></div>
        <div id="hak">HAK</div>
        <div class="nots">
          <div class="box" id="s3n1"><small class="mono">Bukan</small><b class="strike">Hadiah<i id="s3x1"></i></b></div>
          <div class="box" id="s3n2"><small class="mono">Bukan</small><b class="strike">Belas ihsan<i id="s3x2"></i></b></div>
        </div>
      </div>

      <!-- S4 a share of our wealth belongs to others -->
      <div id="s4" class="scene">
        <div class="lbl" id="s4a"><small class="mono">Dalam harta kita</small><strong>Ada bahagian orang lain</strong></div>
        <div class="pie">
          <svg viewBox="0 0 200 200" id="s4pie">
            <circle cx="100" cy="100" r="92" fill="#1f2b4a"/>
            <path id="s4w" d="M100 100 L100 8 A92 92 0 0 1 165.05 34.95 Z" fill="#d4553a"/>
            <circle cx="100" cy="100" r="92" fill="none" stroke="#2a2f3d" stroke-width="4"/>
          </svg>
          <div class="legend">
            <div class="lg" id="s4l1"><i style="background:var(--navy)"></i><div>Harta kita<small>Yang kita miliki</small></div></div>
            <div class="lg" id="s4l2"><i style="background:var(--red)"></i><div>Hak orang lain<small>Allah tetapkan</small></div></div>
          </div>
        </div>
      </div>

      <!-- S5 those who ask, those who keep their dignity -->
      <div id="s5" class="scene">
        <div class="lbl" id="s5a"><small class="mono">Orang miskin</small><strong>Dua golongan</strong></div>
        <div class="two">
          <div class="grp" id="s5g1"><div class="person navy">__ASKER__</div><b>Yang meminta</b><small class="mono">Datang memohon</small></div>
          <div class="grp" id="s5g2"><div class="person navy">__PERSON__</div><b>Yang tidak meminta</b><small class="mono">Menahan diri</small></div>
        </div>
        <div class="center"><span class="stamp red mono" id="s5s">Kerana menjaga maruah</span></div>
      </div>

      <!-- S6 zakat makes sure neither is missed -->
      <div id="s6" class="scene">
        <div class="card" id="s6card">
          <div class="bar mono">Peranan zakat</div>
          <div class="body" style="padding:28px 30px 30px"><div class="big" style="color:var(--ink);font-size:60px">Kedua-duanya <span style="color:var(--green)">tidak terlepas</span></div></div>
        </div>
        <div class="two">
          <div class="grp" id="s6g1"><div class="person">__ASKER__<div class="tick" id="s6t1">__CHECK__</div></div><b>Yang meminta</b></div>
          <div class="grp" id="s6g2"><div class="person">__PERSON__<div class="tick" id="s6t2">__CHECK__</div></div><b>Yang tidak meminta</b></div>
        </div>
      </div>

      <!-- S7 tunaikan -->
      <div id="s7" class="scene">
        <div class="lbl red" id="s7a"><small class="mono">Jom</small><strong>Tunaikan zakat anda</strong></div>
        <div class="flow">
          <div class="box navy" id="s7b1"><small class="mono">Lembaga</small><b>Zakat Selangor</b></div>
          <div class="arrow" id="s7ar"></div>
          <div class="box green" id="s7b2"><small class="mono">Penolong Amil</small><b>MUST</b></div>
        </div>
        <div class="center"><span class="stamp mono" id="s7s">Pulangkan hak mereka</span></div>
      </div>

      <div id="caps">__CAPS__</div>

      <div id="host"><img src="assets/images/pengetua.png" alt="" /></div>
      <div id="tag" class="mono" data-layout-allow-safe-zone>Pengetua<b>MUST</b></div>

      <!-- logo reveal -->
      <div id="revealcam"><video id="reveal" class="clip" src="assets/video/logo_reveal.mp4" data-start="__REVEAL__" data-duration="6.0" data-media-start="0" data-has-audio="true" data-volume="0.7" data-track-index="1" playsinline></video></div>
      <div id="revealTxt"><div class="mono">Tunaikan zakat melalui</div><h2>Madrasah Uthmaniyah<br/>Smart Tahfiz</h2></div>
      <div id="revealBadge"><span>Penolong Amil Bertauliah</span><div class="mono" style="color:#fff;font-size:24px;margin-top:18px">Dilantik rasmi oleh Lembaga Zakat Selangor</div></div>

      <!-- end card -->
      <div id="endc">
        <img class="logo" id="e_logo" src="assets/images/logo.png" alt="" />
        <div class="name" id="e_name">Madrasah Uthmaniyah<br/>Smart Tahfiz (MUST)</div>
        <div class="pct" id="e_pct"><div>2.5%<small>sahaja</small></div></div>
        <div class="card amil" id="e_amil">
          <div class="bar mono">Penolong Amil Bertauliah</div>
          <div class="body"><div class="big">Dilantik rasmi oleh<br/>Lembaga Zakat Selangor</div>
          <div class="sub">Tunai zakat, <b>sokong institusi ilmu agama</b> anak-anak kita</div></div>
        </div>
        <div class="contact">
          <div class="crow" id="e_c1"><div class="k mono">Hubungi</div><div class="v">Ustaz Abdul Baith<small>011-1521 3259</small></div></div>
          <div class="crow" id="e_c2"><div class="k mono">Hubungi</div><div class="v">Ustaz Firas<small>011-2069 3250</small></div></div>
          <div class="crow" id="e_c3"><div class="k mono">E-mel</div><div class="v">mutahfiz@gmail.com</div></div>
        </div>
        <div class="jom" id="e_jom">Jom sucikan harta,<br/><span>suburkan pahala!</span></div>
      </div>

      <div id="wipe"></div>

      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="__VO__" data-media-start="0" data-volume="1" data-track-index="0"></audio>
__SFX__
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
      const E = "expo.out", B = "back.out(1.7)";
      const IN = (sel, t, from, d) => { const f = Object.assign({opacity:0, y:40}, from || {}); const kr = f.keepRot; delete f.keepRot; tl.set(sel, {opacity:0}, 0); return tl.fromTo(sel, f, {opacity:1, x:0, y:0, scale:1, rotation: kr ? f.rotation : 0, duration:d||0.45, ease:E, immediateRender:false}, t); };
      tl.set("#wipe", {x:-1100}, 0);
      tl.fromTo("#hdr", {opacity:0, y:-20}, {opacity:1, y:0, duration:0.5, ease:E, immediateRender:false}, 0.05);
      tl.fromTo("#rule", {scaleX:0}, {scaleX:1, duration:0.7, ease:E, immediateRender:false}, 0.1);
      tl.set(["#hdr","#rule"], {opacity:0}, __VO__);
      __GEN__

      // S1: pembayar → asnaf, then the coin turns back: memberi? / memulangkan?
      IN("#s1a", 0.15, {y:-30, scale:0.92});
      IN("#s1h1", 0.6, {x:-50}); IN("#s1h2", 0.8, {x:50}); IN("#s1coin", 1.1, {scale:0.3}, 0.5);
      tl.fromTo("#s1coin", {x:0, y:0}, {x:209, y:-150, duration:0.9, ease:"power2.inOut", immediateRender:false}, 2.4);
      IN("#s1q1", 2.95, {y:30, scale:0.9});
      tl.to("#s1coin", {x:0, y:0, rotation:360, duration:0.8, ease:"power2.inOut"}, 4.4);
      tl.to("#s1h2", {borderColor:"#d4553a", duration:0.2}, 5.2);
      IN("#s1q2", 5.25, {scale:0.7}, 0.5);
      tl.to("#s1q2", {scale:1.06, duration:0.2, yoyo:true, repeat:1}, 6.0);

      // S2: the ayat, line by line, "hak" stamped
      IN("#s2card", 6.95, {y:50}); IN("#s2q", 8.2, {scale:0.5}, 0.4);
      IN("#s2l1", 11.35, {y:20}); tl.set("#s2l1", {opacity:0}, 6.9);
      IN("#s2l2", 13.85, {y:20}); tl.set("#s2l2", {opacity:0}, 6.9);
      tl.fromTo("#s2hk", {scale:1}, {scale:1.25, duration:0.18, yoyo:true, repeat:1, ease:"power2.out", immediateRender:false}, 14.3);
      IN("#s2l3", 16.95, {y:20}); tl.set("#s2l3", {opacity:0}, 6.9);
      IN("#s2src", 18.2, {y:10}); tl.set("#s2src", {opacity:0}, 6.9);

      // S3: HAK slams in, hadiah + belas ihsan struck through
      IN("#s3a", 20.3, {y:-30});
      IN("#hak", 22.98, {scale:2.2}, 0.35); tl.set("#hak", {opacity:0}, 20.2);
      tl.to("#hak", {x:-10, duration:0.06, yoyo:true, repeat:5}, 23.33);
      IN("#s3n1", 23.75, {y:30}); IN("#s3n2", 24.95, {y:30});
      tl.set(["#s3x1","#s3x2"], {scaleX:0}, 0);
      tl.fromTo("#s3x1", {scaleX:0}, {scaleX:1, duration:0.3, ease:"power2.out", immediateRender:false}, 24.0);
      tl.fromTo("#s3x2", {scaleX:0}, {scaleX:1, duration:0.3, ease:"power2.out", immediateRender:false}, 25.3);

      // S4: our wealth, with a share set aside
      IN("#s4a", 26.0, {y:-30}); IN("#s4pie", 26.6, {scale:0.5, rotation:-90}, 0.7);
      IN("#s4l1", 27.4, {x:40});
      tl.fromTo("#s4w", {opacity:0, scale:0.6, transformOrigin:"100px 100px"}, {opacity:1, scale:1, duration:0.45, ease:B, immediateRender:false}, 28.7);
      tl.set("#s4w", {opacity:0}, 25.9);
      tl.to("#s4w", {x:10, y:-10, duration:0.5, ease:B}, 30.45);
      IN("#s4l2", 29.3, {x:40});

      // S5: two groups
      IN("#s5a", 31.65, {y:-30}); IN("#s5g1", 32.0, {y:40, scale:0.8}, 0.5); IN("#s5g2", 33.7, {y:40, scale:0.8}, 0.5);
      tl.to("#s5g1 .person", {y:-12, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 32.5);
      IN("#s5s", 35.6, {scale:1.8, keepRot:true, rotation:-4}, 0.35);

      // S6: both ticked
      IN("#s6card", 37.0, {y:50}); IN("#s6g1", 38.1, {y:40}); IN("#s6g2", 38.35, {y:40});
      IN("#s6t1", 39.3, {scale:0.2}, 0.4); IN("#s6t2", 39.5, {scale:0.2}, 0.4);

      // S7: tunaikan, LZS → MUST
      IN("#s7a", 40.35, {scale:0.85}); IN("#s7b1", 41.5, {x:-50});
      tl.fromTo("#s7ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 42.2); IN("#s7b2", 42.75, {scale:0.6}, 0.45);
      IN("#s7s", 43.0, {scale:1.6, keepRot:true, rotation:-4}, 0.3);

      // MUST logo reveal + end card
      tl.set("#revealcam", {opacity:1}, __REVEAL__); tl.set("#revealcam", {opacity:0}, __END__);
      IN("#revealTxt", __REVEAL__ + 3.4, {y:-30}, 0.6); tl.set("#revealTxt", {opacity:0}, __END__);
      IN("#revealBadge", __REVEAL__ + 4.2, {scale:0.6}, 0.5); tl.set("#revealBadge", {opacity:0}, __END__);
      tl.set("#endc", {opacity:1}, __END__);
      IN("#e_logo", __END__ + 0.05, {scale:0.5}, 0.6); IN("#e_name", __END__ + 0.35); IN("#e_amil", __END__ + 0.75, {y:50});
      IN("#e_pct", __END__ + 1.6, {scale:0.3, keepRot:true, rotation:8}, 0.5);
      IN("#e_c1", __END__ + 2.3, {x:-50}); IN("#e_c2", __END__ + 2.6, {x:-50}); IN("#e_c3", __END__ + 2.9, {x:-50}); IN("#e_jom", __END__ + 3.6, {scale:0.85});
      tl.fromTo("#host", {y:700, scale:0.72, rotation:0}, {y:90, scale:0.72, duration:0.7, ease:E, immediateRender:false}, __END__ + 1.0);
      tl.to("#e_logo", {rotation:4, duration:1.5, ease:"sine.inOut", yoyo:true, repeat:2}, __END__ + 0.8);
      tl.set({}, {}, __TOTAL__);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''

if __name__ == "__main__":
    build()
