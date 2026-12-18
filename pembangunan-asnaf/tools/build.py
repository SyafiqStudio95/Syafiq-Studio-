#!/usr/bin/env python3
"""Build index.html for "Pembangunan Asnaf: Tahun 1 ke Universiti" in the MUST infographic style
(cream paper, navy/green/red cards, mono labels, red-underlined caption keywords, cartoon host,
MUST logo reveal + end card). Voice: the original 2025 voiceover (assets/audio/vo.mp3).

    python3 tools/build.py        (run from the project folder)
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PRJ = os.path.dirname(HERE)

VO_END = 58.2          # voiceover cut point (wipe to the MUST outro)
REVEAL = 6.0           # logo_reveal.mp4 length
END = 8.0              # end card hold
TOTAL = round(VO_END + REVEAL + END, 2)

# ---------- icons (viewBox 200, stroke style shared with the MUST film) ----------
def ico(paths, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 200 200"><g fill="none" stroke="currentColor" stroke-width="11" '
            f'stroke-linejoin="round" stroke-linecap="round">{paths}</g></svg>')

I = {
    "book": ico('<path d="M100 58 Q66 42 28 48 V160 Q66 156 100 172 Q134 156 172 160 V48 Q134 42 100 58 Z"/><path d="M100 58 V172"/>'),
    "school": ico('<path d="M22 98 L100 42 L178 98"/><path d="M40 86 V170 H160 V86"/><rect x="86" y="124" width="28" height="46"/>'
                  '<path d="M100 42 V12 H132 V30 H100"/><path d="M62 112 h12 M126 112 h12"/>'),
    "cert": ico('<rect x="26" y="40" width="148" height="108"/><path d="M58 72 H142 M58 98 H142 M58 124 H104"/>'
                '<circle cx="146" cy="150" r="20"/><path d="M134 166 L128 190 L146 180 L164 190 L158 166"/>'),
    "cap": ico('<path d="M100 40 L188 80 L100 120 L12 80 Z"/><path d="M52 100 V146 Q100 172 148 146 V100"/><path d="M180 84 V142"/>'),
    "oku": ico('<circle cx="94" cy="34" r="14"/><path d="M94 60 V116 H142 L164 166"/><path d="M94 88 H136"/>'
               '<path d="M64 104 A54 54 0 1 0 144 162"/>'),
    "globe": ico('<circle cx="100" cy="100" r="72"/><path d="M28 100 H172"/><path d="M100 28 Q58 100 100 172 Q142 100 100 28"/>'),
    "stairs": ico('<path d="M22 172 H62 V132 H102 V92 H142 V52 H180"/><circle cx="160" cy="28" r="12"/>'),
    "people": ico('<circle cx="100" cy="64" r="30"/><path d="M42 172 Q42 110 100 110 Q158 110 158 172"/>'),
    "star": ico('<path d="M100 22 L122 74 L178 78 L135 114 L149 170 L100 140 L51 170 L65 114 L22 78 L78 74 Z"/>'),
    "heart": ico('<path d="M100 170 L34 104 Q12 78 34 52 Q62 28 100 68 Q138 28 166 52 Q188 78 166 104 Z"/>'),
}

# ---------- scenes: id, start, end, header chapter label ----------
SC = [
    ("s1", 0.0, 4.2, "ZAKAT PENDIDIKAN"),
    ("s2", 4.2, 12.2, "AGIHAN 2025"),
    ("s3", 12.2, 26.2, "01 / 03 · SEKOLAH"),
    ("s4", 26.2, 33.5, "02 / 03 · BIASISWA"),
    ("s5", 33.5, 38.65, "03 / 03 · UNIVERSITI"),
    ("s6", 38.65, 43.35, "PELAJAR OKU"),
    ("s7", 43.35, 48.2, "TANGGA ILMU"),
    ("s8", 48.2, 54.3, "TERIMA KASIH"),
    ("s9", 54.3, VO_END, "TUNAIKAN ZAKAT"),
]
WIPES = [12.2, 43.35, VO_END]

SCENES = f'''
      <!-- S1 hook -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Siri Zakat · Pendidikan</small><strong>Berapa banyak zakat untuk pendidikan?</strong></div>
        <div class="hero" id="s1h">{I["book"]}</div>
        <div class="qs" id="s1qs" style="margin-top:40px"><div class="q">?</div><div class="q" style="background:var(--green)">?</div><div class="q" style="background:var(--red)">?</div></div>
      </div>

      <!-- S2 jumlah 2025 -->
      <div id="s2" class="scene">
        <div style="display:flex;align-items:center;justify-content:space-between"><div class="lbl" id="s2a"><small class="mono">Pada tahun</small><strong>2025</strong></div><span class="stamp mono" id="s2s" style="border-color:var(--red);color:var(--red);font-size:30px">Naik lebih 26%</span></div>
        <div class="card" id="s2card" style="margin-top:30px">
          <div class="bar mono">Agihan zakat untuk pendidikan</div>
          <div class="body"><div class="big n">RM<span id="s2n">0.0</span><span class="u"> juta</span></div></div>
        </div>
        <div class="brow" id="s2r1"><div class="t"><b>2024</b><span class="mono">Tahun sebelumnya</span><span class="v" style="color:var(--ink)">RM195.0j</span></div><div class="track"><div class="fill" id="s2f1" style="width:79%"></div></div></div>
        <div class="brow" id="s2r2"><div class="t"><b>2025</b><span class="mono">Tahun ini</span><span class="v">RM246.6j</span></div><div class="track"><div class="fill g" id="s2f2" style="width:100%"></div></div></div>
      </div>

      <!-- S3 sekolah -->
      <div id="s3" class="scene">
        <div class="lbl navy" id="s3a"><small class="mono">Fasa 01 · Ia bermula di</small><strong>Sekolah</strong></div>
        <div class="split">
          <div class="hero" id="s3h">{I["school"]}</div>
          <div class="card" id="s3card">
            <div class="bar mono">Yuran &amp; kelengkapan</div>
            <div class="body"><div class="big n">RM<span id="s3n">0.0</span><span class="u"> juta</span></div>
            <div class="sub" id="s3sub"><b id="s3p">0</b> pelajar asnaf</div></div>
          </div>
        </div>
        <div style="text-align:center;margin-top:34px"><span class="stamp mono" id="s3s">Sesi persekolahan 2026</span></div>
      </div>

      <!-- S4 biasiswa -->
      <div id="s4" class="scene">
        <div class="lbl" id="s4a"><small class="mono">Fasa 02 · Kemudian</small><strong>Biasiswa</strong></div>
        <div class="split">
          <div class="hero" id="s4h">{I["cert"]}</div>
          <div class="card" id="s4card">
            <div class="bar mono">Biasiswa pelajaran</div>
            <div class="body"><div class="big n">RM<span id="s4n">0.0</span><span class="u"> juta</span></div>
            <div class="sub" id="s4sub">pelajar keluarga <b>fakir &amp; miskin</b></div></div>
          </div>
        </div>
      </div>

      <!-- S5 universiti -->
      <div id="s5" class="scene">
        <div class="lbl green" id="s5a"><small class="mono">Fasa 03 · Dermasiswa ke</small><strong>Universiti</strong></div>
        <div class="hero" id="s5h" style="color:var(--green)">{I["cap"]}</div>
        <div class="flow">
          <div class="box navy" id="s5b1"><small class="mono">Universiti</small><b>Dalam negara</b></div>
          <div class="arrow" id="s5ar"></div>
          <div class="box green" id="s5b2"><small class="mono">Malah</small><b>Luar negara</b></div>
        </div>
      </div>

      <!-- S6 OKU -->
      <div id="s6" class="scene">
        <div class="lbl red" id="s6a"><small class="mono">Turut dibantu</small><strong>Pelajar OKU</strong></div>
        <div class="split">
          <div class="hero" id="s6h" style="color:var(--red)">{I["oku"]}</div>
          <div class="card" id="s6card">
            <div class="bar mono">Bantuan pendidikan OKU</div>
            <div class="body"><div class="big n">RM<span id="s6n">0.0</span><span class="u"> juta</span></div>
            <div class="sub" id="s6sub">pelajar <b>orang kelainan upaya</b></div></div>
          </div>
        </div>
      </div>

      <!-- S7 tangga -->
      <div id="s7" class="scene">
        <div class="lbl green" id="s7a"><small class="mono">Kerana pendidikan ialah</small><strong>Tangga paling kukuh</strong></div>
        <div class="tl5 stairs">
          <div class="row" id="s7r3" style="margin-left:210px"><div class="num" style="background:var(--green)">{I["star"]}</div><div class="item on" id="s7i3">Masa depan</div></div>
          <div class="row" id="s7r2" style="margin-left:140px"><div class="num">{I["cap"]}</div><div class="item">Universiti</div></div>
          <div class="row" id="s7r1" style="margin-left:70px"><div class="num">{I["cert"]}</div><div class="item">Biasiswa <span class="mono">RM47.4j</span></div></div>
          <div class="row" id="s7r0" style="margin-left:0"><div class="num">{I["school"]}</div><div class="item">Sekolah <span class="mono">RM36.5j</span></div></div>
        </div>
        <div style="text-align:center;margin-top:30px"><span class="stamp mono" id="s7s" style="border-color:var(--red);color:var(--red)">Keluar daripada kemiskinan</span></div>
      </div>

      <!-- S8 terima kasih -->
      <div id="s8" class="scene">
        <div class="card" id="s8card">
          <div class="bar mono">Terima kasih</div>
          <div class="body">
            <div class="big" style="color:var(--ink)">Zakat anda membuka <span style="color:var(--red)">pintu</span></div>
            <div class="sub mono">Untuk anak-anak asnaf</div>
          </div>
        </div>
        <div class="heart doors" id="s8h">
          <div id="s8d0">{I["school"]}<span class="mono">Sekolah</span></div>
          <div id="s8d1">{I["book"]}<span class="mono">Kolej</span></div>
          <div id="s8d2">{I["cap"]}<span class="mono">Universiti</span></div>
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
        <div style="text-align:center;margin-top:50px"><span class="stamp mono" id="s9s">Bantu mereka ke menara gading</span></div>
      </div>
'''

EXTRA_CSS = '''
      .stairs .row { width:auto; }
      .stairs .item { flex:none; width:440px; }
      .doors { gap:26px; margin-top:40px; }
      .doors div { width:200px; height:210px; padding:26px 40px 0; text-align:center; }
      .doors div svg { width:110px; height:110px; margin:0 auto; }
      .doors div span { display:block; font-size:22px; margin-top:16px; }
      #src { position:absolute; left:70px; right:70px; top:1036px; z-index:30; text-align:center; font-size:22px; color:#7a808c; }
'''

# ---------- captions: phrase text with *keyword* marks, matched to words.json ----------
CAPS = [
    "Berapa banyak zakat yang pergi", "kepada *pendidikan* setiap tahun?",
    "Pada tahun 2025,", "*RM246 juta*,", "naik *lebih 26%*", "daripada tahun sebelumnya.",
    "Ia bermula di *sekolah*.", "Untuk sesi persekolahan 2026,", "*RM36.5 juta* disalurkan",
    "untuk yuran dan kelengkapan sekolah", "kepada *85,336*", "pelajar asnaf.",
    "Kemudian, *biasiswa*.", "Lebih *RM47 juta*", "untuk pelajar daripada keluarga", "*fakir dan miskin*.",
    "Ada *dermasiswa*", "untuk pelajar di universiti", "dalam negara,", "malah di *luar negara*.",
    "Dan lebih *RM7 juta*", "untuk pendidikan pelajar", "*orang kelainan upaya*.",
    "Kerana pendidikan ialah", "*tangga paling kukuh*", "untuk keluar daripada kemiskinan.",
    "Terima kasih,", "kerana zakat anda membuka pintu", "*sekolah*, *kolej*", "dan *universiti* untuk mereka.",
    "*Tunaikan zakat* anda", "di Lembaga Zakat Selangor.",
]
# number of transcript words each phrase spans (whisper splits "RM36" ",5" etc.)
CAP_WORDS = [5, 4, 3, 2, 4, 3, 4, 4, 4, 5, 3, 2, 2, 3, 4, 3, 2, 4, 2, 4, 4, 3, 3, 3, 3, 4, 2, 5, 2, 4, 3, 4]


def captions():
    words = json.load(open(os.path.join(PRJ, "transcript", "words.json")))
    assert len(CAPS) == len(CAP_WORDS)
    starts, i = [], 0
    for n in CAP_WORDS:
        starts.append(words[i][0]); i += n
    last_end = words[i - 1][1] + 0.3
    ends = [s - 0.02 for s in starts[1:]] + [min(last_end, VO_END - 0.4)]
    html_caps, tl = [], []
    for k, (txt, a, b) in enumerate(zip(CAPS, starts, ends)):
        inner = re.sub(r"\*([^*]+)\*", r'<span class="kw">\1</span>', txt)
        html_caps.append(f'<div class="cap" id="cap{k}"><span>{inner}</span></div>')
        a = max(a, 0.25) if k == 0 else a
        tl.append(f'tl.fromTo("#cap{k}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.22, ease:"power2.out", immediateRender:false}}, {a:.2f}); '
                  f'tl.set("#cap{k}", {{opacity:0}}, {b:.2f});')
    return "".join(html_caps), "\n      ".join(tl), starts


ANIM = '''
      IN("#s1a", 0.15, {y:-30, scale:0.92});
      IN("#s1h", 1.0, {scale:0.4, y:40}, 0.55); tl.to("#s1h", {rotation:-6, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 2.3);
      tl.fromTo("#s1qs .q", {opacity:0, scale:0.3, rotation:-15}, {opacity:1, scale:1, rotation:0, duration:0.4, ease:B, stagger:0.15, immediateRender:false}, 2.9);

      IN("#s2a", 4.3, {y:-30});
      IN("#s2card", 5.0, {y:50}); COUNT("s2n", 246.6, 1, 6.5, 1.4);
      IN("#s2r1", 8.1, {x:-50}); tl.fromTo("#s2f1", {scaleX:0}, {scaleX:1, duration:0.8, ease:E, immediateRender:false}, 8.2);
      IN("#s2r2", 8.5, {x:-50}); tl.fromTo("#s2f2", {scaleX:0}, {scaleX:1, duration:1.0, ease:E, immediateRender:false}, 8.6);
      IN("#s2s", 9.4, {scale:1.8, keepRot:true, rotation:-4}, 0.3);

      IN("#s3a", 12.35, {x:-50}); IN("#s3h", 12.5, {scale:0.4, y:40}, 0.55);
      IN("#s3s", 14.6, {scale:1.8, keepRot:true, rotation:-4}, 0.3);
      IN("#s3card", 16.3, {y:50}); COUNT("s3n", 36.5, 1, 17.1, 1.3);
      tl.to("#s3h", {rotation:-6, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 20.0);
      IN("#s3sub", 22.2, {y:16}); COUNT("s3p", 85336, 0, 22.3, 2.0);
      tl.to("#s3sub", {scale:1.08, duration:0.2, yoyo:true, repeat:1}, 25.0);

      IN("#s4a", 26.35, {x:-50}); IN("#s4h", 26.5, {scale:0.4, y:40}, 0.55);
      IN("#s4card", 27.6, {y:50}); COUNT("s4n", 47.4, 1, 27.9, 1.3);
      IN("#s4sub", 31.9, {y:16}); tl.set("#s4sub", {opacity:0}, 26.1);

      IN("#s5a", 33.65, {y:-30}); IN("#s5h", 33.9, {scale:0.3, y:-120, rotation:-20}, 0.7);
      tl.to("#s5h", {rotation:4, duration:0.3, yoyo:true, repeat:3, ease:"sine.inOut"}, 34.8);
      IN("#s5b1", 35.4, {x:-50}); tl.fromTo("#s5ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 37.0);
      IN("#s5b2", 37.5, {scale:0.6}, 0.45);

      IN("#s6a", 38.8, {y:-30}); IN("#s6h", 38.95, {scale:0.4}, 0.55);
      IN("#s6card", 39.1, {y:50}); COUNT("s6n", 7.4, 1, 39.3, 1.2);
      IN("#s6sub", 41.9, {y:16}); tl.set("#s6sub", {opacity:0}, 38.5);

      IN("#s7a", 43.5, {scale:0.85});
      IN("#s7r0", 44.3, {x:-60}); IN("#s7r1", 44.6, {x:-60}); IN("#s7r2", 44.9, {x:-60}); IN("#s7r3", 45.2, {x:-60, scale:0.8});
      tl.to("#s7r3", {scale:1.06, duration:0.2, yoyo:true, repeat:1}, 45.7);
      IN("#s7s", 46.4, {scale:1.8, keepRot:true, rotation:-4}, 0.3);

      IN("#s8card", 48.35, {y:50});
      tl.fromTo("#s8h div", {opacity:0, scale:0.4}, {opacity:1, scale:1, duration:0.35, ease:B, stagger:0.12, immediateRender:false}, 50.3);
      tl.to("#s8d0", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", color:"#ffffff", duration:0.15}, 51.1);
      tl.to("#s8d1", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", color:"#ffffff", duration:0.15}, 52.04);
      tl.to("#s8d2", {backgroundColor:"#1f8a5b", borderColor:"#1f8a5b", color:"#ffffff", duration:0.15}, 52.66);
      tl.set("#s8h div", {backgroundColor:"#ffffff", borderColor:"#2a2f3d", color:"#1f2b4a"}, 48.2);

      IN("#s9a", 54.45, {scale:0.85}); IN("#s9b1", 55.0, {x:-50});
      tl.fromTo("#s9ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 55.5); IN("#s9b2", 55.8, {scale:0.6}, 0.45);
      IN("#s9s", 56.3, {scale:1.6, keepRot:true, rotation:-4}, 0.3);
'''

SFX = [  # (file, start, volume)
    ("impact-bass-1", 0.10, 0.35), ("pop", 1.0, 0.45), ("pop", 2.9, 0.4), ("pop", 3.05, 0.4), ("pop", 3.2, 0.4),
    ("whoosh", 4.07, 0.22), ("pop", 5.0, 0.4), ("impact-bass-1", 6.5, 0.3), ("pop", 8.1, 0.35), ("pop", 8.5, 0.35),
    ("sparkle", 9.4, 0.35),
    ("whoosh", 11.98, 0.25), ("pop", 12.5, 0.45), ("pop", 14.6, 0.45), ("impact-bass-1", 17.1, 0.3), ("pop", 22.2, 0.4),
    ("sparkle", 24.4, 0.3),
    ("whoosh", 26.07, 0.22), ("pop", 26.5, 0.45), ("impact-bass-1", 27.9, 0.3), ("pop", 31.9, 0.35),
    ("whoosh", 33.37, 0.22), ("pop", 34.5, 0.45), ("pop", 35.4, 0.4), ("pop", 37.5, 0.45),
    ("whoosh", 38.52, 0.22), ("pop", 38.95, 0.45), ("impact-bass-1", 39.3, 0.3),
    ("whoosh", 43.13, 0.25), ("pop", 44.3, 0.3), ("pop", 44.6, 0.3), ("pop", 44.9, 0.3), ("sparkle", 45.2, 0.4), ("pop", 46.4, 0.45),
    ("whoosh", 48.07, 0.22), ("pop", 51.1, 0.35), ("pop", 52.04, 0.35), ("pop", 52.66, 0.35),
    ("whoosh", 54.17, 0.22), ("pop", 55.0, 0.4), ("pop", 55.8, 0.45), ("sparkle", 56.3, 0.35),
    ("impact-bass-1", VO_END + 3.95, 0.3), ("whoosh", VO_END + REVEAL, 0.3), ("pop", VO_END + REVEAL + 0.75, 0.4),
    ("pop", VO_END + REVEAL + 1.6, 0.5), ("pop", VO_END + REVEAL + 2.3, 0.3), ("pop", VO_END + REVEAL + 2.6, 0.3),
    ("pop", VO_END + REVEAL + 2.9, 0.3), ("sparkle", VO_END + REVEAL + 3.6, 0.35),
]
SFX_LEN = {"whoosh": 0.6, "pop": 0.4, "impact-bass-1": 1.6, "sparkle": 1.2}

# end card and logo reveal: MUST outro (same copy as the "Zakat Ada Mana" film)
OUTRO = f'''
      <div id="revealcam"><video id="reveal" class="clip" src="assets/video/logo_reveal.mp4" data-start="{VO_END}" data-duration="{REVEAL}" data-media-start="0" data-has-audio="true" data-volume="0.7" data-track-index="1" playsinline></video></div>
      <div id="revealTxt"><div class="mono">Tunaikan zakat melalui</div><h2>Madrasah Uthmaniyah<br/>Smart Tahfiz</h2></div>
      <div id="revealBadge"><span>Penolong Amil Bertauliah</span><div class="mono" style="color:#fff;font-size:32px;line-height:1.35;margin-top:24px">Dilantik rasmi oleh<br/>Lembaga Zakat Selangor</div></div>

      <div id="endc">
        <img class="logo" id="e_logo" src="assets/images/logo.png" alt="" />
        <div class="name" id="e_name">Madrasah Uthmaniyah<br/>Smart Tahfiz (MUST)</div>
        <div class="pct" id="e_pct"><div>2.5%<small>sahaja</small></div></div>
        <div class="card amil" id="e_amil">
          <div class="bar mono">Penolong Amil Bertauliah</div>
          <div class="body"><div class="big">Dilantik rasmi oleh<br/>Lembaga Zakat Selangor</div>
          <div class="sub">Tunai zakat, <b>buka pintu ilmu</b><br/>untuk anak-anak asnaf</div></div>
        </div>
        <div class="contact">
          <div class="crow" id="e_c1"><div class="k mono">Hubungi</div><div class="v">Ustaz Abdul Baith<small>011-1521 3259</small></div></div>
          <div class="crow" id="e_c2"><div class="k mono">Hubungi</div><div class="v">Ustaz Firas<small>011-2069 3250</small></div></div>
          <div class="crow" id="e_c3"><div class="k mono">E-mel</div><div class="v">mutahfiz@gmail.com</div></div>
        </div>
        <div class="jom" id="e_jom">Jom sucikan harta,<br/><span>suburkan pahala!</span></div>
      </div>
'''

OUTRO_ANIM = f'''
      tl.set("#revealcam", {{opacity:1}}, {VO_END}); tl.set("#revealcam", {{opacity:0}}, {VO_END + REVEAL});
      IN("#revealTxt", {VO_END + 2.6}, {{y:-30}}, 0.6); tl.set("#revealTxt", {{opacity:0}}, {VO_END + REVEAL});
      IN("#revealBadge", {VO_END + 3.2}, {{scale:0.6}}, 0.5); tl.set("#revealBadge", {{opacity:0}}, {VO_END + REVEAL});
      tl.set("#endc", {{opacity:1}}, {VO_END + REVEAL});
      IN("#e_logo", {VO_END + REVEAL + 0.05}, {{scale:0.5}}, 0.6); IN("#e_name", {VO_END + REVEAL + 0.35}); IN("#e_amil", {VO_END + REVEAL + 0.75}, {{y:50}});
      IN("#e_pct", {VO_END + REVEAL + 1.6}, {{scale:0.3, keepRot:true, rotation:8}}, 0.5);
      IN("#e_c1", {VO_END + REVEAL + 2.3}, {{x:-50}}); IN("#e_c2", {VO_END + REVEAL + 2.6}, {{x:-50}}); IN("#e_c3", {VO_END + REVEAL + 2.9}, {{x:-50}});
      IN("#e_jom", {VO_END + REVEAL + 3.6}, {{scale:0.85}});
'''


def main():
    head = open(os.path.join(HERE, "style.css.html")).read()
    head = head.replace('    <script src="../runtime.js"></script>\n', "")
    head = head.replace('<script src="../gsap.min.js"></script>',
                        '<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>')
    head = head.replace("    </style>", EXTRA_CSS + "    </style>")
    caps_html, caps_tl, cap_starts = captions()

    chap = "".join(f'<span id="ch_{sid}">{lab}</span>' for sid, _, _, lab in SC)
    scene_tl, chap_tl = [], []
    for sid, a, b, _ in SC:
        scene_tl.append(f'tl.set("#{sid}", {{opacity:1}}, {a}); tl.set("#{sid}", {{opacity:0}}, {b});')
        chap_tl.append(f'tl.fromTo("#ch_{sid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.35, ease:E, immediateRender:false}}, {a}); '
                       f'tl.set("#ch_{sid}", {{opacity:0}}, {b});')
    wipe_tl = []
    for w in WIPES:
        wipe_tl.append(f'tl.fromTo("#wipe", {{x:-1100}}, {{x:0, duration:0.22, ease:"power2.in", immediateRender:false}}, {w - 0.22:.2f}); '
                       f'tl.to("#wipe", {{x:1100, duration:0.28, ease:"power2.out"}}, {w});')
    sway_repeat = int((VO_END - 0.8) / 1.6) - 1
    host_tl = [
        'tl.fromTo("#host", {y:700}, {y:0, duration:0.8, ease:E, immediateRender:false}, 0);',
        f'tl.to("#host", {{rotation:1.2, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{sway_repeat}}}, 0.8);',
    ] + [f'tl.to("#host", {{scale:1.025, duration:0.16, ease:"power2.out", yoyo:true, repeat:1}}, {s:.2f});' for s in cap_starts[1:]] + [
        'tl.fromTo("#tag", {opacity:0, x:-30}, {opacity:1, x:0, duration:0.45, ease:E, immediateRender:false}, 0.7); tl.to("#tag", {opacity:0, duration:0.3}, 3.9);',
        f'tl.to("#host", {{y:700, duration:0.4, ease:"power2.in"}}, {VO_END - 0.4});',
        f'tl.set(["#hdr","#rule","#src"], {{opacity:0}}, {VO_END});',
    ]
    sfx = "\n".join(
        f'      <audio id="sfx{k:02d}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t:.2f}" data-duration="{SFX_LEN[f]}" data-volume="{v}" data-track-index="2"></audio>'
        for k, (f, t, v) in enumerate(SFX))

    body = f'''  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="30" data-width="1080" data-height="1920">
      <div class="paper"></div>

      <div id="hdr">
        <img src="assets/images/logo.png" alt="" />
        <div class="who mono"><b>MUST</b> · Penolong Amil<br/>Bertauliah Zakat Selangor</div>
        <div id="chap" class="mono">{chap}</div>
      </div>
      <div id="rule"></div>
{SCENES}
      <div id="src" class="mono" data-layout-ignore>Sumber: Laporan Bersepadu 2025, Lembaga Zakat Selangor</div>
      <div id="caps">{caps_html}</div>

      <div id="host"><img src="assets/images/pengetua.png" alt="" /></div>
      <div id="tag" class="mono" data-layout-allow-safe-zone>Pengetua<b>MUST</b></div>
{OUTRO}
      <div id="wipe"></div>

      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="{VO_END}" data-media-start="0" data-volume="1" data-track-index="0"></audio>
{sfx}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const E = "expo.out", B = "back.out(1.7)";
      const IN = (sel, t, from, d) => {{ const f = Object.assign({{opacity:0, y:40}}, from || {{}}); const kr = f.keepRot; delete f.keepRot; tl.set(sel, {{opacity:0}}, 0); return tl.fromTo(sel, f, {{opacity:1, x:0, y:0, scale:1, rotation: kr ? f.rotation : 0, duration:d||0.45, ease:E, immediateRender:false}}, t); }};
      const COUNT = (id, to, dec, t, d) => {{ const o = {{v:0}}; tl.fromTo(o, {{v:0}}, {{v:to, duration:d, ease:"power2.out", immediateRender:false, onUpdate:()=>{{ document.getElementById(id).textContent = o.v.toLocaleString("en-US", {{minimumFractionDigits:dec, maximumFractionDigits:dec}}); }}}}, t); }};
      tl.set("#wipe", {{x:-1100}}, 0);
      tl.fromTo("#hdr", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:0.5, ease:E, immediateRender:false}}, 0.05);
      tl.fromTo("#rule", {{scaleX:0}}, {{scaleX:1, duration:0.7, ease:E, immediateRender:false}}, 0.1);
      tl.fromTo("#src", {{opacity:0}}, {{opacity:1, duration:0.4, immediateRender:false}}, 12.4); tl.set("#src", {{opacity:0}}, 0);
      tl.set("#src", {{opacity:0}}, 48.2);
      {chr(10).join("      " + l for l in scene_tl).strip()}
      {chr(10).join("      " + l for l in chap_tl).strip()}
      {caps_tl}
      {chr(10).join("      " + l for l in host_tl).strip()}
{ANIM}
      {chr(10).join("      " + l for l in wipe_tl).strip()}
{OUTRO_ANIM}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(os.path.join(PRJ, "index.html"), "w").write(head + body)
    print(f"index.html: {TOTAL}s, {len(CAPS)} captions, {len(SFX)} sfx")


if __name__ == "__main__":
    main()
