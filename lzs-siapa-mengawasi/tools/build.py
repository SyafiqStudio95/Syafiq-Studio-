#!/usr/bin/env python3
"""Build preview/film/index.html: "Siapa Mengawasi LZS?" in the house infographic style
(cream paper, navy/green/red cards, mono labels, Pengetua MUST as presenter, MUST outro).

    python3 tools/build.py

Voice-over: LZS video "Governance: Siapa Mengawasi LZS" (0-55.6 s, faded out).
Timings come from the Whisper word times of that voice-over.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "preview", "film", "index.html")

VO_END = 55.6          # voice-over clip length (faded from 54.9)
REVEAL = 55.4          # MUST logo thread animation (6 s)
ENDC = REVEAL + 6.0    # end card
DUR = round(ENDC + 8.1, 2)

# ---------- icons (stroke style, viewBox 200) ----------
def ico(paths, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 200 200"><g fill="none" stroke="currentColor" stroke-width="11" '
            f'stroke-linejoin="round" stroke-linecap="round">{paths}</g></svg>')

I_PERSON = '<circle cx="100" cy="64" r="30"/><path d="M42 172 Q42 112 100 112 Q158 112 158 172 Z"/>'
I_DOC = '<path d="M50 24 H126 L156 54 V176 H50 Z"/><path d="M126 24 V54 H156"/><path d="M74 92 H132 M74 118 H132 M74 144 H112"/>'
I_GLASS = '<circle cx="86" cy="86" r="52"/><path d="M124 124 L172 172"/>'
I_BLDG = '<path d="M24 76 L100 32 L176 76 Z"/><path d="M46 88 V148 M78 88 V148 M122 88 V148 M154 88 V148"/><path d="M24 166 H176"/>'
I_CHECK = '<path d="M40 104 L84 146 L162 58"/>'
I_SHIELD = '<path d="M100 24 L164 48 V100 Q164 150 100 178 Q36 150 36 100 V48 Z"/><path d="M70 100 L94 124 L134 80"/>'
I_BOOK = '<path d="M100 58 Q66 42 28 48 V160 Q66 156 100 172 Q134 156 172 160 V48 Q134 42 100 58 Z"/><path d="M100 58 V172"/>'
I_HEART = '<path d="M100 170 L36 106 Q12 78 34 52 Q60 28 100 66 Q140 28 166 52 Q188 78 164 106 Z"/>'

# ---------- scenes: (id, start, end, chapter label) ----------
SCENES = [
    ("s1", 0.0, 3.35, "SIAPA MENGAWASI?"),
    ("s2", 3.35, 6.35, "BUKAN SATU PIHAK"),
    ("s3", 6.35, 13.08, "01 / 05 · AMANAH"),
    ("s4", 13.08, 21.05, "02 / 05 · FATWA"),
    ("s5", 21.05, 29.3, "03 / 05 · AUDIT"),
    ("s6", 29.3, 35.38, "04 / 05 · LUAR"),
    ("s7", 35.38, 43.95, "05 / 05 · DALAMAN"),
    ("s8", 43.95, 49.3, "DALAM & LUAR"),
    ("s9", 49.3, 51.6, "TERIMA KASIH"),
    ("s10", 51.6, REVEAL, "TUNAIKAN ZAKAT"),
]
WIPES = [6.35, 43.95, REVEAL]

# ---------- captions: (start, end, html) ; kw = red underlined keyword ----------
def k(t): return f'<span class="kw">{t}</span>'
CAPS = [
    (0.15, 1.48, f"Siapa yang {k('mengawasi')}"),
    (1.50, 3.40, "Lembaga Zakat Selangor?"),
    (3.42, 6.40, f"Jawapannya, {k('bukan satu pihak')} sahaja."),
    (6.42, 9.16, f"{k('Pertama')}, Lembaga Pemegang Amanah."),
    (9.18, 11.30, f"{k('Enam daripada sebelas')} ahlinya"),
    (11.32, 13.14, f"ialah ahli {k('lembaga bebas')}."),
    (13.16, 14.80, f"{k('Kedua')}, Fatwa."),
    (14.82, 16.54, f"Semua {k('kutipan dan agihan')}"),
    (16.56, 18.94, "berpandukan fatwa yang dikeluarkan oleh"),
    (18.96, 21.08, f"{k('Jawatankuasa Fatwa')} Negeri Selangor."),
    (21.10, 23.60, f"{k('Ketiga')}, Jabatan Audit Negara."),
    (23.62, 25.58, f"Ia menyemak dan {k('mengesahkan')}"),
    (25.60, 27.10, f"{k('kawalan dalaman')} serta"),
    (27.12, 29.32, f"ketepatan {k('penyata kutipan dan agihan')}."),
    (29.34, 32.24, f"{k('Keempat')}, Juruaudit Luar yang Bebas"),
    (32.26, 34.44, f"dilantik untuk mengaudit {k('akaun amil')}"),
    (34.46, 35.42, f"{k('setiap tahun')}."),
    (35.44, 37.30, f"Dan {k('di dalam organisasi')},"),
    (37.32, 38.68, "Audit Dalam serta"),
    (38.70, 40.48, f"Pengurusan {k('Risiko dan Integriti')}"),
    (40.50, 41.88, f"{k('melapor terus')} kepada"),
    (41.90, 44.00, f"jawatankuasa {k('lembaga yang bebas')}."),
    (44.02, 45.70, f"Kerana {k('amanah')} sebesar ini"),
    (45.72, 46.92, "perlu diawasi"),
    (46.94, 48.76, f"dari {k('dalam')} dan dari {k('luar')}."),
    (48.78, 50.12, "Terima kasih kerana"),
    (50.14, 51.66, f"terus {k('mempercayai')} kami."),
    (51.68, 53.32, f"{k('Tunaikan zakat')} anda di"),
    (53.34, 55.20, "Lembaga Zakat Selangor."),
]

EXTRA_CSS = """
      .hero.sm { width:150px; height:150px; margin:0; flex:none; }
      .lzs { position:relative; width:300px; height:300px; margin:40px auto 0; color:var(--navy); }
      .lzs .glass { position:absolute; left:120px; top:110px; width:190px; height:190px; color:var(--red); }
      .ppl { display:flex; justify-content:center; gap:6px; margin-top:40px; }
      .ppl div { width:64px; height:78px; background:var(--navy); color:#fff; padding:10px 8px 6px; }
      .ppl div.b { }
      .legend { display:flex; justify-content:center; gap:30px; margin-top:16px; font-size:20px; color:#59606f; }
      .legend i { display:inline-block; width:22px; height:22px; vertical-align:-4px; margin-right:8px; }
      .ratio { margin-top:30px; }
      .ratio .big { font-size:92px; }
      .flow.tight { gap:14px; margin-top:40px; }
      .flow.tight .arrow { width:62px; }
      .flow .hero.sm { width:150px; height:150px; color:var(--navy); }
      .chk .num { background:var(--line); }
      .chk .num.on { background:var(--green); }
      .chk .item { font-size:36px; }
      .yrs { display:flex; justify-content:center; gap:24px; margin-top:30px; }
      .yr { width:150px; border:3px solid var(--line); background:#fff; text-align:center; padding:12px 0 14px; }
      .yr b { display:block; font:800 36px "Poppins",sans-serif; }
      .yr .c { width:56px; height:56px; margin:8px auto 0; background:#c8ccd6; color:#fff; padding:8px; }
      .yr .c.on { background:var(--green); }
      .org { position:relative; width:783px; height:430px; margin-top:34px; }
      .org .top { position:absolute; left:121px; top:0; width:540px; }
      .org .l { position:absolute; left:0; top:270px; width:350px; }
      .org .r { position:absolute; right:0; top:270px; width:350px; }
      .org .box b { font-size:34px; }
      .org .up { position:absolute; width:8px; height:150px; top:110px; background:var(--line); transform-origin:50% 100%; }
      .org .up::after { content:""; position:absolute; left:-12px; top:-18px; border:16px solid transparent; border-bottom:22px solid var(--line); border-top:0; }
      .org .stamp { position:absolute; left:262px; top:162px; }
      .rings { display:block; width:783px; margin-top:20px; }
      .thanks { display:flex; justify-content:center; gap:18px; margin-top:40px; }
      .thanks div { width:96px; height:96px; background:#fff; border:3px solid var(--line); padding:16px; color:var(--navy); }
      .thanks div.on { background:var(--green); border-color:var(--green); color:#fff; }
"""

def scene_html():
    h = []
    # S1 hook
    h.append(f'''
      <!-- S1 hook: siapa mengawasi LZS? -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Siri Zakat · Tadbir urus</small><strong>Siapa yang mengawasi?</strong></div>
        <div class="lzs" id="s1h">{ico(I_BLDG)}<div class="glass" id="s1g">{ico(I_GLASS)}</div></div>
        <div style="text-align:center;margin-top:26px"><span class="stamp mono" id="s1s" style="border-color:var(--navy);color:var(--navy)">Lembaga Zakat Selangor</span></div>
      </div>''')
    # S2 bukan satu pihak
    icons = [I_PERSON, I_BOOK, I_GLASS, I_DOC, I_SHIELD]
    qs = "".join(f'<div class="q"><span>{i+1}</span>{ico(p)}</div>' for i, p in enumerate(icons))
    h.append(f'''
      <!-- S2 bukan satu pihak -->
      <div id="s2" class="scene">
        <div class="lbl" id="s2a"><small class="mono">Jawapannya</small><strong>Bukan satu pihak sahaja</strong></div>
        <div class="qs" id="s2qs">{qs}</div>
        <div class="meta mono" id="s2m" style="font-size:22px;margin-top:30px">Amanah · Fatwa · Audit Negara · Audit luar · Dalaman</div>
      </div>''')
    # S3 lembaga pemegang amanah 6/11
    ppl = "".join(f'<div id="p{i}">{ico(I_PERSON)}</div>' for i in range(11))
    h.append(f'''
      <!-- S3 lembaga pemegang amanah -->
      <div id="s3" class="scene">
        <div class="lbl navy" id="s3a"><small class="mono">Pengawas 01</small><strong>Lembaga Pemegang Amanah</strong></div>
        <div class="ppl" id="s3ppl">{ppl}</div>
        <div class="legend mono" id="s3l"><span><i style="background:var(--green)"></i>Ahli bebas</span><span><i style="background:var(--navy)"></i>Ahli lain</span></div>
        <div class="card ratio" id="s3card">
          <div class="bar mono">Ahli lembaga bebas</div>
          <div class="body"><div class="big n"><span id="s3n">0</span><span style="color:var(--ink)"> / 11</span></div>
          <div class="sub"><b>Majoriti</b> ahli lembaga adalah bebas</div></div>
        </div>
      </div>''')
    # S4 fatwa
    h.append(f'''
      <!-- S4 fatwa -->
      <div id="s4" class="scene">
        <div class="lbl" id="s4a"><small class="mono">Pengawas 02 · Berpandukan</small><strong>Fatwa</strong></div>
        <div class="flow tight">
          <div class="box navy" id="s4b1"><small class="mono">Semua</small><b>Kutipan</b></div>
          <div class="arrow" id="s4ar1"></div>
          <div class="hero sm" id="s4h">{ico(I_DOC)}</div>
          <div class="arrow" id="s4ar2"></div>
          <div class="box green" id="s4b2"><small class="mono">Semua</small><b>Agihan</b></div>
        </div>
        <div class="card" id="s4card" style="margin-top:34px">
          <div class="bar mono">Fatwa dikeluarkan oleh</div>
          <div class="body"><div class="big" style="color:var(--ink);font-size:50px">Jawatankuasa <span style="color:var(--red)">Fatwa</span><br/>Negeri Selangor</div>
          <div class="sub mono" id="s4s" style="color:var(--green)">Patuh ketetapan syarak</div></div>
        </div>
      </div>''')
    # S5 jabatan audit negara
    chk = ico(I_CHECK)
    h.append(f'''
      <!-- S5 jabatan audit negara -->
      <div id="s5" class="scene">
        <div class="lbl navy" id="s5a"><small class="mono">Pengawas 03</small><strong>Jabatan Audit Negara</strong></div>
        <div class="split" style="margin-top:30px">
          <div class="hero sm" id="s5h" style="color:var(--navy)">{ico(I_GLASS)}</div>
          <div class="meta mono" id="s5m" style="text-align:left;font-size:28px;margin:0;color:var(--ink)">Menyemak &amp;<br/>mengesahkan</div>
        </div>
        <div class="tl5 chk" style="margin-top:18px">
          <div class="row" id="s5r0"><div class="num" id="s5c0">{chk}</div><div class="item">Kawalan dalaman <span class="mono">Disemak</span></div></div>
          <div class="row" id="s5r1"><div class="num" id="s5c1">{chk}</div><div class="item">Penyata kutipan &amp; agihan <span class="mono">Tepat</span></div></div>
        </div>
        <div style="text-align:center;margin-top:34px"><span class="stamp mono" id="s5s">Disahkan</span></div>
      </div>''')
    # S6 juruaudit luar bebas
    yrs = "".join(f'<div class="yr" id="y{i}"><b>{y}</b><div class="c" id="yc{i}">{chk}</div></div>' for i, y in enumerate([2023, 2024, 2025]))
    h.append(f'''
      <!-- S6 juruaudit luar bebas -->
      <div id="s6" class="scene">
        <div class="lbl red" id="s6a"><small class="mono">Pengawas 04</small><strong>Juruaudit luar bebas</strong></div>
        <div class="split">
          <div class="hero" id="s6h">{ico(I_DOC)}</div>
          <div class="card" id="s6card">
            <div class="bar mono">Dilantik untuk mengaudit</div>
            <div class="body"><div class="big" style="font-size:60px">Akaun amil</div>
            <div class="sub"><b>setiap tahun</b></div></div>
          </div>
        </div>
        <div class="yrs" id="s6yrs">{yrs}</div>
      </div>''')
    # S7 di dalam organisasi
    h.append(f'''
      <!-- S7 di dalam organisasi -->
      <div id="s7" class="scene">
        <div class="lbl green" id="s7a"><small class="mono">Pengawas 05 · Di dalam</small><strong>Organisasi</strong></div>
        <div class="org">
          <div class="box navy top" id="s7top"><small class="mono">Melapor terus kepada</small><b>Jawatankuasa Lembaga Bebas</b></div>
          <div class="up" id="s7u1" style="left:171px"></div>
          <div class="up" id="s7u2" style="left:604px"></div>
          <div class="box l" id="s7l"><small class="mono">Unit</small><b>Audit Dalam</b></div>
          <div class="box r" id="s7r"><small class="mono">Pengurusan</small><b>Risiko &amp; Integriti</b></div>
          <span class="stamp mono" id="s7s">Melapor terus</span>
        </div>
      </div>''')
    # S8 dalam & luar rings
    h.append('''
      <!-- S8 dari dalam & luar -->
      <div id="s8" class="scene">
        <div class="lbl red" id="s8a"><small class="mono">Amanah sebesar ini</small><strong>Diawasi dalam &amp; luar</strong></div>
        <svg class="rings" viewBox="0 0 783 450">
          <g id="s8out"><circle cx="391" cy="225" r="205" fill="none" stroke="#d4553a" stroke-width="8" stroke-dasharray="22 14"/>
            <text x="391" y="46" font-family="Mono" font-weight="700" font-size="24" fill="#d4553a" text-anchor="middle">LUAR</text></g>
          <g id="s8in"><circle cx="391" cy="225" r="130" fill="#ffffff" stroke="#1f2b4a" stroke-width="8"/>
            <text x="391" y="132" font-family="Mono" font-weight="700" font-size="20" fill="#1f2b4a" text-anchor="middle">DALAM</text></g>
          <g id="s8c"><rect x="301" y="190" width="180" height="76" fill="#1f2b4a"/>
            <text x="391" y="241" font-family="Poppins" font-weight="800" font-size="40" fill="#ffffff" text-anchor="middle">LZS</text></g>
          <g font-family="Mono" font-weight="700" font-size="20" text-anchor="middle">
            <g class="chipo"><rect x="10" y="80" width="170" height="44" fill="#d4553a"/><text x="95" y="109" fill="#fff">AMANAH</text></g>
            <g class="chipo"><rect x="603" y="80" width="170" height="44" fill="#d4553a"/><text x="688" y="109" fill="#fff">FATWA</text></g>
            <g class="chipo"><rect x="10" y="330" width="170" height="44" fill="#d4553a"/><text x="95" y="359" fill="#fff">AUDIT NEGARA</text></g>
            <g class="chipo"><rect x="603" y="330" width="170" height="44" fill="#d4553a"/><text x="688" y="359" fill="#fff">AUDIT LUAR</text></g>
            <g class="chipi"><rect x="306" y="284" width="170" height="40" fill="#1f8a5b"/><text x="391" y="311" fill="#fff">AUDIT DALAM</text></g>
            <g class="chipi"><rect x="306" y="146" width="170" height="36" fill="#1f8a5b"/><text x="391" y="171" fill="#fff">RISIKO</text></g>
          </g>
        </svg>
      </div>''')
    # S9 terima kasih
    th = "".join(f"<div>{ico(p)}</div>" for p in [I_PERSON, I_BOOK, I_GLASS, I_DOC, I_SHIELD])
    h.append(f'''
      <!-- S9 terima kasih -->
      <div id="s9" class="scene">
        <div class="card" id="s9card" style="margin-top:20px">
          <div class="bar mono">Terima kasih</div>
          <div class="body">
            <div class="big" style="color:var(--ink)">Kerana terus <span style="color:var(--red)">mempercayai</span> kami</div>
            <div class="sub mono">Lembaga Zakat Selangor</div>
          </div>
        </div>
        <div class="thanks" id="s9h">{th}</div>
        <div class="meta mono" id="s9m">5 lapisan pengawasan · 1 amanah</div>
      </div>''')
    # S10 tunaikan
    h.append('''
      <!-- S10 tunaikan -->
      <div id="s10" class="scene">
        <div class="lbl red" id="s10a"><small class="mono">Jom</small><strong>Tunaikan zakat anda</strong></div>
        <div class="flow" style="margin-top:70px">
          <div class="box navy" id="s10b1"><small class="mono">Lembaga</small><b>Zakat Selangor</b></div>
          <div class="arrow" id="s10ar"></div>
          <div class="box green" id="s10b2"><small class="mono">Penolong Amil</small><b>MUST</b></div>
        </div>
        <div style="text-align:center;margin-top:50px"><span class="stamp mono" id="s10s">Melalui sekolah anak kita</span></div>
      </div>''')
    return "\n".join(h)

# ---------- SFX: (file, time, volume) ----------
SFX_LEN = {"impact-bass-1": 1.6, "pop": 0.4, "whoosh": 0.6, "sparkle": 1.2}
SFX = [
    ("impact-bass-1", 0.10, 0.3), ("pop", 1.55, 0.45), ("pop", 2.2, 0.4),
    ("whoosh", 3.22, 0.22), ("pop", 4.30, 0.4), ("pop", 4.42, 0.25), ("pop", 4.66, 0.25), ("pop", 4.90, 0.25), ("pop", 5.14, 0.25),
    ("whoosh", 6.22, 0.22), ("pop", 7.4, 0.35), ("impact-bass-1", 9.15, 0.3), ("sparkle", 11.0, 0.35),
    ("whoosh", 12.95, 0.22), ("pop", 15.5, 0.45), ("pop", 16.2, 0.45), ("pop", 17.3, 0.4), ("sparkle", 19.9, 0.35),
    ("whoosh", 20.92, 0.22), ("pop", 24.0, 0.4), ("sparkle", 25.75, 0.35), ("sparkle", 28.3, 0.35), ("impact-bass-1", 28.95, 0.25),
    ("whoosh", 29.17, 0.22), ("pop", 32.3, 0.45), ("pop", 34.46, 0.35), ("pop", 34.68, 0.35), ("pop", 34.90, 0.35),
    ("whoosh", 35.25, 0.22), ("pop", 37.35, 0.45), ("pop", 38.75, 0.45), ("whoosh", 40.45, 0.2), ("impact-bass-1", 41.9, 0.28),
    ("whoosh", 43.82, 0.22), ("pop", 47.1, 0.45), ("impact-bass-1", 48.3, 0.3),
    ("whoosh", 49.17, 0.22), ("sparkle", 50.4, 0.4),
    ("whoosh", 51.47, 0.22), ("pop", 53.3, 0.45), ("pop", 54.2, 0.5),
    # outro (same offsets as the Zakat Ada Mana outro)
    ("impact-bass-1", REVEAL + 4.15, 0.3), ("whoosh", ENDC, 0.3), ("pop", ENDC + 0.75, 0.4), ("pop", ENDC + 1.6, 0.5),
    ("pop", ENDC + 2.3, 0.3), ("pop", ENDC + 2.6, 0.3), ("pop", ENDC + 2.9, 0.3), ("sparkle", ENDC + 3.6, 0.35),
]

def timeline():
    j = []
    a = j.append
    a('window.__timelines = window.__timelines || {};')
    a('const tl = gsap.timeline({ paused: true });')
    a('const E = "expo.out", B = "back.out(1.7)";')
    a("const IN = (sel, t, from, d) => { const f = Object.assign({opacity:0, y:40}, from || {}); const kr = f.keepRot; delete f.keepRot; "
      "tl.set(sel, {opacity:0}, 0); return tl.fromTo(sel, f, {opacity:1, x:0, y:0, scale:1, rotation: kr ? f.rotation : 0, duration:d||0.45, ease:E, immediateRender:false}, t); };")
    a('tl.set("#wipe", {x:-1100}, 0);')
    a("const COUNT = (id, to, dec, t, d) => { const o = {v:0}; tl.fromTo(o, {v:0}, {v:to, duration:d, ease:\"power2.out\", immediateRender:false, "
      "onUpdate:()=>{ document.getElementById(id).textContent = o.v.toLocaleString(\"en-US\", {minimumFractionDigits:dec, maximumFractionDigits:dec}); }}, t); };")
    a('tl.fromTo("#hdr", {opacity:0, y:-20}, {opacity:1, y:0, duration:0.5, ease:E, immediateRender:false}, 0.05);')
    a('tl.fromTo("#rule", {scaleX:0}, {scaleX:1, duration:0.7, ease:E, immediateRender:false}, 0.1);')
    a(f'tl.set(["#hdr","#rule"], {{opacity:0}}, {REVEAL});')
    for sid, s, e, _ in SCENES:
        a(f'tl.set("#{sid}", {{opacity:1}}, {s}); tl.set("#{sid}", {{opacity:0}}, {e});')
        a(f'tl.fromTo("#ch_{sid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.35, ease:E, immediateRender:false}}, {s}); tl.set("#ch_{sid}", {{opacity:0}}, {e});')
    for i, (s, e, _) in enumerate(CAPS):
        a(f'tl.fromTo("#cap{i}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.22, ease:"power2.out", immediateRender:false}}, {s}); tl.set("#cap{i}", {{opacity:0}}, {e});')
    # presenter
    a('tl.fromTo("#host", {y:700}, {y:0, duration:0.8, ease:E, immediateRender:false}, 0);')
    a(f'tl.to("#host", {{rotation:1.2, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{int((REVEAL - 1.2) / 1.6)}}}, 0.8);')
    for s, _, _ in CAPS[1:]:
        a(f'tl.to("#host", {{scale:1.025, duration:0.16, ease:"power2.out", yoyo:true, repeat:1}}, {s});')
    a('tl.fromTo("#tag", {opacity:0, x:-30}, {opacity:1, x:0, duration:0.45, ease:E, immediateRender:false}, 0.7); tl.to("#tag", {opacity:0, duration:0.3}, 3.2);')
    a(f'tl.to("#host", {{y:700, duration:0.4, ease:"power2.in"}}, {REVEAL - 0.4});')
    a('tl.set(["#s7u1","#s7u2"], {scaleY:0}, 0); tl.set(["#s4ar1","#s4ar2","#s10ar"], {scaleX:0}, 0);')
    a('tl.set(["#s2qs .q","#s3ppl div","#s6yrs .yr",".chipo",".chipi","#s9h div"], {opacity:0}, 0);')
    # S1
    a('IN("#s1a", 0.15, {y:-30, scale:0.92});')
    a('IN("#s1h", 1.5, {scale:0.5, y:40}, 0.55);')
    a('tl.fromTo("#s1g", {x:-140, y:-60, rotation:-10}, {x:-20, y:-90, rotation:0, duration:0.9, ease:"sine.inOut", yoyo:true, repeat:1, immediateRender:false}, 1.6);')
    a('IN("#s1s", 2.2, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
    # S2
    a('IN("#s2a", 3.45, {y:-30});')
    a('tl.fromTo("#s2qs .q", {opacity:0, scale:0.3, rotation:-15}, {opacity:1, scale:1, rotation:0, duration:0.4, ease:B, stagger:0.24, immediateRender:false}, 4.3);')
    a('tl.set("#s2qs .q span", {opacity:1}, 3.3); tl.set("#s2qs .q svg", {opacity:0}, 3.3);')
    a('tl.to("#s2qs .q span", {opacity:0, duration:0.15, stagger:0.08}, 5.3); tl.to("#s2qs .q svg", {opacity:1, duration:0.25, stagger:0.08}, 5.35);')
    a('IN("#s2m", 4.9, {y:16});')
    # S3
    a('IN("#s3a", 6.5, {x:-50});')
    a('tl.fromTo("#s3ppl div", {opacity:0, y:30, scale:0.6}, {opacity:1, y:0, scale:1, duration:0.3, ease:B, stagger:0.06, immediateRender:false}, 7.4);')
    a('tl.set("#s3ppl div", {backgroundColor:"#1f2b4a"}, 6.3);')
    a('tl.to(["#p0","#p1","#p2","#p3","#p4","#p5"], {backgroundColor:"#1f8a5b", duration:0.15, stagger:0.12}, 11.0);')
    a('IN("#s3card", 9.2, {y:50}); COUNT("s3n", 6, 0, 9.4, 1.2);')
    a('IN("#s3l", 11.3, {y:12});')
    # S4
    a('IN("#s4a", 13.2, {x:-50});')
    a('IN("#s4b1", 15.5, {x:-40}); tl.fromTo("#s4ar1", {scaleX:0}, {scaleX:1, duration:0.35, ease:E, immediateRender:false}, 16.0);')
    a('IN("#s4h", 16.2, {scale:0.4}, 0.5); tl.fromTo("#s4ar2", {scaleX:0}, {scaleX:1, duration:0.35, ease:E, immediateRender:false}, 16.5); IN("#s4b2", 16.2, {x:40});')
    a('IN("#s4card", 17.3, {y:50});')
    a('IN("#s4s", 19.9, {y:16});')
    # S5
    a('IN("#s5a", 21.2, {x:-50}); IN("#s5h", 22.2, {scale:0.4}, 0.5);')
    a('tl.to("#s5h", {x:16, y:-10, duration:0.5, ease:"sine.inOut", yoyo:true, repeat:5}, 22.8);')
    a('IN("#s5m", 24.0, {y:16});')
    a('IN("#s5r0", 25.5, {x:-60}); IN("#s5r1", 27.1, {x:-60});')
    a('tl.set(["#s5c0","#s5c1"], {className:"num"}, 21.0);')
    a('tl.set("#s5c0", {className:"num on"}, 25.75); tl.set("#s5c1", {className:"num on"}, 28.3);')
    a('IN("#s5s", 28.95, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
    # S6
    a('IN("#s6a", 29.45, {y:-30}); IN("#s6h", 30.3, {scale:0.4, y:40}, 0.55);')
    a('IN("#s6card", 32.3, {y:50});')
    a('tl.fromTo("#s6yrs .yr", {opacity:0, y:30}, {opacity:1, y:0, duration:0.3, ease:B, stagger:0.12, immediateRender:false}, 33.6);')
    a('tl.set(["#yc0","#yc1","#yc2"], {className:"c"}, 29.2);')
    a('tl.set("#yc0", {className:"c on"}, 34.46); tl.set("#yc1", {className:"c on"}, 34.68); tl.set("#yc2", {className:"c on"}, 34.90);')
    # S7
    a('IN("#s7a", 35.55, {scale:0.85});')
    a('IN("#s7l", 37.35, {x:-50}); IN("#s7r", 38.75, {x:50});')
    a('tl.fromTo(["#s7u1","#s7u2"], {scaleY:0}, {scaleY:1, duration:0.5, ease:E, stagger:0.15, immediateRender:false}, 40.5);')
    a('IN("#s7s", 40.9, {scale:1.8, keepRot:true, rotation:-4}, 0.3);')
    a('IN("#s7top", 41.9, {y:-40, scale:0.9});')
    # S8
    a('IN("#s8a", 44.1, {y:-30}); IN("#s8c", 44.7, {scale:0.5}, 0.5);')
    a('tl.set("#s8c", {transformOrigin:"50% 50%"}, 0);')
    a('tl.fromTo("#s8in", {opacity:0, scale:0.4, transformOrigin:"50% 50%"}, {opacity:1, scale:1, duration:0.5, ease:B, immediateRender:false}, 47.08);')
    a('tl.set("#s8in", {opacity:0}, 43.9);')
    a('tl.fromTo(".chipi", {opacity:0}, {opacity:1, duration:0.25, stagger:0.12, immediateRender:false}, 47.3);')
    a('tl.fromTo("#s8out", {opacity:0, scale:0.6, transformOrigin:"50% 50%"}, {opacity:1, scale:1, duration:0.5, ease:B, immediateRender:false}, 48.3);')
    a('tl.set("#s8out", {opacity:0}, 43.9);')
    a('tl.fromTo(".chipo", {opacity:0, scale:0.6, transformOrigin:"50% 50%"}, {opacity:1, scale:1, duration:0.25, stagger:0.06, immediateRender:false}, 48.4);')
    # S9
    a('IN("#s9card", 49.4, {y:50});')
    a('tl.fromTo("#s9h div", {opacity:0, y:30}, {opacity:1, y:0, duration:0.35, ease:B, stagger:0.1, immediateRender:false}, 49.8);')
    a('tl.set("#s9h div", {className:""}, 49.2); tl.set("#s9h div", {className:"on", stagger:0.12}, 50.4);')
    a('IN("#s9m", 50.6, {y:12});')
    # S10
    a('IN("#s10a", 51.75, {scale:0.85}); IN("#s10b1", 53.3, {x:-50});')
    a('tl.fromTo("#s10ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 53.9); IN("#s10b2", 54.2, {scale:0.6}, 0.45);')
    a('IN("#s10s", 54.7, {scale:1.6, keepRot:true, rotation:-4}, 0.3);')
    # wipes
    for w in WIPES:
        a(f'tl.fromTo("#wipe", {{x:-1100}}, {{x:0, duration:0.22, ease:"power2.in", immediateRender:false}}, {round(w - 0.22, 2)});')
        a(f'tl.to("#wipe", {{x:1100, duration:0.28, ease:"power2.out"}}, {w});')
    # outro (same as Zakat Ada Mana)
    R, C = REVEAL, ENDC
    a(f'tl.set("#revealcam", {{opacity:1}}, {R}); tl.set("#revealcam", {{opacity:0}}, {C});')
    a(f'IN("#revealTxt", {R + 3.4:.2f}, {{y:-30}}, 0.6); tl.set("#revealTxt", {{opacity:0}}, {C});')
    a(f'IN("#revealBadge", {R + 4.2:.2f}, {{scale:0.6}}, 0.5); tl.set("#revealBadge", {{opacity:0}}, {C});')
    a(f'tl.set("#endc", {{opacity:1}}, {C});')
    a(f'IN("#e_logo", {C + 0.05:.2f}, {{scale:0.5}}, 0.6); IN("#e_name", {C + 0.35:.2f}); IN("#e_amil", {C + 0.75:.2f}, {{y:50}});')
    a(f'IN("#e_pct", {C + 1.6:.2f}, {{scale:0.3, keepRot:true, rotation:8}}, 0.5);')
    a(f'IN("#e_c1", {C + 2.3:.2f}, {{x:-50}}); IN("#e_c2", {C + 2.6:.2f}, {{x:-50}}); IN("#e_c3", {C + 2.9:.2f}, {{x:-50}}); IN("#e_jom", {C + 3.6:.2f}, {{scale:0.85}});')
    a(f'tl.to("#e_logo", {{rotation:4, duration:1.5, ease:"sine.inOut", yoyo:true, repeat:2}}, {C + 0.8:.2f});')
    a(f'tl.set({{}}, {{}}, {DUR});')
    a('window.__timelines["main"] = tl;')
    return "\n      ".join(j)

def main():
    head = open(os.path.join(HERE, "head.html")).read()
    outro = open(os.path.join(HERE, "outro.html")).read().replace("{REVEAL}", str(REVEAL))
    chap = "".join(f'<span id="ch_{sid}">{lab}</span>' for sid, _, _, lab in SCENES)
    caps = "".join(f'<div class="cap" id="cap{i}"><span>{t}</span></div>' for i, (_, _, t) in enumerate(CAPS))
    sfx = "\n".join(
        f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t:.2f}" data-duration="{SFX_LEN[f]}" data-volume="{v}" data-track-index="2"></audio>'
        for i, (f, t, v) in enumerate(sorted(SFX, key=lambda x: x[1])))
    html = f'''{head}{EXTRA_CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="30" data-width="1080" data-height="1920">
      <div class="paper"></div>

      <div id="hdr">
        <img src="assets/images/logo.png" alt="" />
        <div class="who mono"><b>MUST</b> · Penolong Amil<br/>Bertauliah Zakat Selangor</div>
        <div id="chap" class="mono">{chap}</div>
      </div>
      <div id="rule"></div>
{scene_html()}

      <div id="caps">{caps}</div>

{outro}
      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="{VO_END}" data-media-start="0" data-volume="1" data-track-index="0"></audio>
{sfx}
    </div>
    <script>
      {timeline()}
    </script>
  </body>
</html>
'''
    open(OUT, "w").write(html)
    print("wrote", OUT, "duration", DUR)

if __name__ == "__main__":
    main()
