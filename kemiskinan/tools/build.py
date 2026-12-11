#!/usr/bin/env python3
"""Build kemiskinan/index.html: "Kemiskinan Tidak Selesai" explainer in the MUST zakat house style
(cream infographic, navy/green/red cards, mono labels, underlined red keywords, Pengetua as presenter).
Voice: original LZS audio 0-93.6 s. Then MUST logo reveal (6 s) and end card (8 s).
    python3 tools/build.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "index.html")

VO_END = 93.6
REVEAL = 93.6
ENDC = 99.6
TOTAL = 107.6

# (start, caption html) - start times from Whisper word starts; [k]..[/k] = red underlined keyword
CAPS = [
    (0.05, "Kalau [k]zakat[/k] benar-benar berkesan,"),
    (2.29, "kenapa masih ada [k]orang miskin[/k]?"),
    (4.75, "Logiknya mudah."),
    (6.05, "Kita [k]bantu[/k], dia [k]keluar[/k]."),
    (7.97, "Lama-kelamaan, orang miskin"),
    (9.67, "sepatutnya semakin [k]berkurang[/k]."),
    (11.27, "Tetapi kemiskinan"),
    (12.61, "[k]tidak bekerja[/k] begitu."),
    (14.33, "Pada tahun 2025,"),
    (16.33, "lebih [k]2,800 keluarga[/k] asnaf"),
    (18.65, "di Selangor berjaya"),
    (19.97, "[k]keluar[/k] daripada kategori miskin."),
    (21.71, "Dalam tempoh yang sama,"),
    (23.17, "lebih [k]14,000 keluarga[/k]"),
    (25.11, "fakir dan miskin dikenal pasti"),
    (26.85, "sebagai [k]asnaf baharu[/k]."),
    (28.15, "Bukan semuanya"),
    (29.45, "[k]baru[/k] jatuh miskin."),
    (30.63, "Ada yang sudah lama susah,"),
    (32.47, "tetapi [k]baru ditemui[/k]."),
    (34.51, "Kemiskinan ada [k]pintu keluar[/k],"),
    (36.45, "tetapi ia juga ada [k]pintu masuk[/k]."),
    (39.11, "[k]Hilang pekerjaan[/k],"),
    (40.35, "[k]perniagaan gagal[/k],"),
    (41.73, "ketua keluarga [k]meninggal dunia[/k]."),
    (43.77, "Atau gaji masih sama,"),
    (45.59, "tetapi [k]kos hidup[/k] terus naik."),
    (47.55, "Semalam dia [k]bukan asnaf[/k],"),
    (49.37, "hari ini mungkin dia [k]asnaf[/k]."),
    (51.77, "Dan tidak semua akan [k]graduasi[/k]."),
    (54.11, "[k]Warga emas[/k],"),
    (55.33, "[k]pesakit kronik[/k],"),
    (56.31, "[k]orang kurang upaya[/k]."),
    (57.45, "Adakah itu bermakna [k]zakat gagal[/k]?"),
    (60.23, "Zakat bukan sekadar [k]tangga[/k] untuk naik."),
    (62.85, "Ia juga [k]jaring[/k]"),
    (64.03, "supaya tidak jatuh lebih jauh."),
    (66.13, "Jadi soalannya bukan lagi"),
    (67.71, "kenapa masih ada orang miskin."),
    (69.89, "Tetapi berapa ramai"),
    (71.81, "yang [k]jatuh[/k] setiap tahun."),
    (73.13, "Berapa ramai yang keluar"),
    (74.51, "dan [k]kembali semula[/k]."),
    (75.93, "Dan soalan yang"),
    (77.03, "paling [k]tidak selesa[/k],"),
    (78.45, "berapa ramai yang sedang susah"),
    (80.67, "tetapi [k]belum kita temui[/k]."),
    (82.87, "Apabila seseorang jatuh miskin,"),
    (84.93, "berapa [k]cepat[/k] kita menemuinya?"),
    (87.45, "Berapa [k]tepat[/k] kita membantunya?"),
    (89.15, "Dan sejauh mana kita mampu"),
    (90.63, "[k]mengubah[/k] perjalanan hidupnya?"),
]
CAPS_END = 93.0

# scenes: id, start, end, chapter label
SCENES = [
    ("s1", 0.0, 4.75, "BAB 01 / 04 · SOALAN"),
    ("s2", 4.75, 11.27, "BAB 01 / 04 · LOGIK"),
    ("s3", 11.27, 14.33, "BAB 01 / 04 · REALITI"),
    ("s4", 14.33, 28.15, "BAB 02 / 04 · DATA 2025"),
    ("s5", 28.15, 34.51, "BAB 02 / 04 · DITEMUI"),
    ("s6", 34.51, 43.77, "BAB 03 / 04 · PINTU MASUK"),
    ("s7", 43.77, 51.77, "BAB 03 / 04 · KOS HIDUP"),
    ("s8", 51.77, 60.23, "BAB 03 / 04 · TIDAK SEMUA"),
    ("s9", 60.23, 66.13, "BAB 04 / 04 · TANGGA & JARING"),
    ("s10", 66.13, 82.87, "BAB 04 / 04 · SOALAN BAHARU"),
    ("s11", 82.87, VO_END, "BAB 04 / 04 · CEPAT · TEPAT"),
]
WIPES = [14.33, 34.51, 60.23, REVEAL]

# sfx: (time, file, volume). Times are the hit; file lead is subtracted below.
LEAD = {"whoosh": 0.13, "impact-bass-1": 0.04, "pop": 0.10, "sparkle": 0.0}
SFX = [
    (0.14, "impact-bass-1", 0.30), (2.35, "pop", 0.45),
    (6.1, "pop", 0.45), (7.1, "pop", 0.5), (10.7, "pop", 0.4),
    (12.0, "impact-bass-1", 0.25),
    (16.4, "pop", 0.45), (20.0, "pop", 0.4), (23.2, "pop", 0.5), (26.9, "pop", 0.4), (27.4, "impact-bass-1", 0.3),
    (33.2, "sparkle", 0.35),
    (35.65, "pop", 0.45), (37.8, "pop", 0.5), (39.2, "pop", 0.35), (40.4, "pop", 0.35), (41.8, "pop", 0.35),
    (46.2, "pop", 0.4), (48.3, "pop", 0.4), (49.6, "pop", 0.5),
    (54.15, "pop", 0.35), (55.4, "pop", 0.35), (56.4, "pop", 0.35), (58.2, "impact-bass-1", 0.3),
    (61.9, "pop", 0.4), (64.9, "pop", 0.45),
    (69.0, "pop", 0.35), (70.7, "pop", 0.4), (73.7, "pop", 0.4), (78.5, "pop", 0.4), (80.7, "impact-bass-1", 0.25),
    (85.55, "pop", 0.4), (87.7, "pop", 0.4), (90.1, "pop", 0.4), (91.3, "sparkle", 0.35),
    (97.3, "impact-bass-1", 0.3),
    (ENDC, "whoosh", 0.3), (ENDC + 0.75, "pop", 0.4), (ENDC + 1.6, "pop", 0.5),
    (ENDC + 2.3, "pop", 0.3), (ENDC + 2.6, "pop", 0.3), (ENDC + 2.9, "pop", 0.3), (ENDC + 3.6, "sparkle", 0.35),
]
for s in SCENES[1:]:
    SFX.append((s[1], "whoosh", 0.22))
DUR = {"whoosh": 0.6, "impact-bass-1": 1.6, "pop": 0.4, "sparkle": 1.2}

LINK = '<i class="lk"><svg viewBox="0 0 120 56"><rect x="6" y="6" width="108" height="44" rx="22" fill="none" stroke="currentColor" stroke-width="10"/></svg></i>'
PERSON = '<svg viewBox="0 0 24 24" fill="#fff"><circle cx="12" cy="7" r="4.2"/><path d="M3.5 22c0-5 3.8-8.2 8.5-8.2s8.5 3.2 8.5 8.2z"/></svg>'

# dot grid for s5: 40 dots, these indices are "lama susah, baru ditemui"
FOUND = [2, 5, 9, 13, 16, 18, 22, 27, 29, 31, 34, 38]
DOTS = "".join(f'<i class="dot{" f" if i in FOUND else ""}"></i>' for i in range(40))


def cap_html(t):
    return t.replace("[k]", '<span class="kw">').replace("[/k]", "</span>")


CSS = r"""
      @font-face { font-family: "Poppins"; src: url("assets/fonts/Poppins-600.woff2") format("woff2"); font-weight: 600; }
      @font-face { font-family: "Poppins"; src: url("assets/fonts/Poppins-800.woff2") format("woff2"); font-weight: 800; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-400.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-700.woff2") format("woff2"); font-weight: 700; }
      @font-face { font-family: "Mono"; src: url("assets/fonts/JetBrainsMono.woff2") format("woff2"); font-weight: 400 800; }
      :root { --cream:#f4f1ea; --ink:#1b2236; --navy:#1f2b4a; --green:#1f8a5b; --red:#d4553a; --gold:#d9a531; --line:#2a2f3d; }
      * { margin:0; padding:0; box-sizing:border-box; }
      html, body { width:1080px; height:1920px; overflow:hidden; background:var(--cream); }
      #root { position:relative; width:100%; height:100%; overflow:hidden; background:var(--cream); color:var(--ink); font-family:"Inter",Arial,sans-serif; }
      .paper { position:absolute; inset:0; background:
          radial-gradient(1200px 900px at 50% 40%, rgba(255,255,255,.55), rgba(255,255,255,0) 70%), var(--cream); }
      .mono { font-family:"Mono",monospace; font-weight:700; letter-spacing:.08em; text-transform:uppercase; }
      #hdr { position:absolute; left:120px; right:180px; top:290px; height:80px; display:flex; align-items:center; gap:18px; z-index:30; }
      #hdr img { width:80px; height:auto; }
      #hdr .who { font-size:20px; white-space:nowrap; line-height:1.25; color:var(--ink); }
      #hdr .who b { color:var(--green); }
      #chap { margin-left:auto; position:relative; height:34px; width:300px; text-align:right; font-size:20px; line-height:1.15; color:#59606f; }
      #chap span { position:absolute; right:0; top:-8px; white-space:normal; width:240px; opacity:0; }
      #top { position:absolute; left:0; right:0; top:0; height:262px; background:var(--navy); z-index:29; overflow:hidden; }
      #top .in { position:absolute; left:120px; right:180px; bottom:40px; }
      #top .in small { display:block; font-size:24px; color:#aab3c8; margin-bottom:10px; }
      #top .in h1 { font:800 68px/1 "Poppins",sans-serif; color:#fff; white-space:nowrap; }
      #top .in h1 span { color:var(--gold); }
      #prog { position:absolute; left:0; right:0; bottom:0; height:12px; background:#33416a; }
      #prog i { display:block; height:100%; background:var(--gold); transform-origin:0 50%; }
      #rule { position:absolute; left:120px; right:180px; top:384px; height:4px; background:var(--line); z-index:30; transform-origin:0 50%; }
      .scene { position:absolute; left:120px; right:180px; top:412px; height:700px; opacity:0; z-index:10; }
      .lbl { display:inline-block; border:4px solid var(--line); background:#fff; padding:16px 26px 18px; }
      .lbl small { display:block; font-size:26px; color:#59606f; margin-bottom:6px; }
      .lbl strong { font:800 66px/1.05 "Poppins",sans-serif; color:var(--ink); }
      .lbl.navy { background:var(--navy); border-color:var(--navy); } .lbl.navy small { color:#aab3c8; } .lbl.navy strong { color:#fff; }
      .lbl.green { background:var(--green); border-color:var(--green); } .lbl.green small { color:#cfeadc; } .lbl.green strong { color:#fff; }
      .lbl.red { background:var(--red); border-color:var(--red); } .lbl.red small { color:#ffd9cf; } .lbl.red strong { color:#fff; }
      .card { border:3px solid var(--line); background:#fff; }
      .card .bar { background:var(--navy); color:#fff; text-align:center; font-size:26px; padding:16px; }
      .card .body { padding:30px 34px 34px; text-align:center; }
      .card .big { font:800 64px/1.1 "Poppins",sans-serif; color:var(--red); }
      .card .sub { margin-top:16px; font-size:30px; color:#59606f; }
      .chain { display:flex; justify-content:center; color:var(--navy); }
      .lk { display:block; width:118px; margin:0 -14px; } .lk svg { display:block; width:100%; }
      .lk:nth-child(even) { transform:scaleY(.62); }
      .row { display:flex; align-items:center; gap:18px; margin-top:22px; }
      .num { width:104px; height:104px; flex:none; background:var(--navy); color:#fff; display:grid; place-items:center; font:800 50px "Poppins",sans-serif; }
      .item { flex:1; height:104px; border:4px solid var(--line); background:#fff; display:flex; align-items:center; padding:0 26px; font:800 46px "Poppins",sans-serif; gap:16px; white-space:nowrap; }
      .item .mono { margin-left:auto; font-size:19px; color:#4a505c; }
      .item.hot { background:var(--red); border-color:var(--red); color:#fff; } .item.hot .mono { color:#ffe1d8; }
      .row.sm { margin-top:16px; } .row.sm .num { width:90px; height:90px; font-size:42px; } .row.sm .item { height:90px; font-size:40px; }
      .flow { display:flex; align-items:center; justify-content:center; gap:22px; margin-top:34px; }
      .box { border:4px solid var(--line); padding:22px 30px; text-align:center; background:#fff; }
      .box b { display:block; font:800 48px/1.1 "Poppins",sans-serif; }
      .box small { display:block; margin-bottom:6px; font-size:24px; color:#59606f; }
      .box.navy { background:var(--navy); border-color:var(--navy); color:#fff; } .box.navy small { color:#aab3c8; }
      .box.green { background:var(--green); border-color:var(--green); color:#fff; } .box.green small { color:#cfeadc; }
      .box.red { background:var(--red); border-color:var(--red); color:#fff; } .box.red small { color:#ffd9cf; }
      .arrow { width:100px; height:8px; background:var(--line); position:relative; transform-origin:0 50%; }
      .arrow::after { content:""; position:absolute; right:-4px; top:-11px; border:14px solid transparent; border-left:20px solid var(--line); border-right:0; }
      .brow { margin-top:30px; }
      .brow .t { display:flex; align-items:baseline; gap:14px; }
      .brow .t b { font:800 52px "Poppins",sans-serif; }
      .brow .t .mono { font-size:26px; color:#59606f; }
      .brow .t .v { margin-left:auto; font:800 56px "Poppins",sans-serif; color:var(--red); }
      .track { margin-top:12px; height:56px; border:4px solid var(--line); background:#fff; }
      .fill { height:100%; background:var(--navy); transform-origin:0 50%; }
      .fill.g { background:var(--green); } .fill.r { background:var(--red); }
      .person { width:120px; height:120px; margin:0 auto; background:var(--green); display:grid; place-items:center; }
      .person svg { width:70px; height:70px; }
      .stamp { display:inline-block; border:5px solid var(--green); color:var(--green); padding:12px 26px; font-size:30px; transform:rotate(-4deg); background:#fff; }
      .stamp.red { border-color:var(--red); color:var(--red); }
      /* s1 */
      #s1q { width:200px; height:200px; flex:none; background:var(--red); color:#fff; display:grid; place-items:center; font:800 150px/1 Poppins; }
      /* stat (s4) */
      .stat { margin-top:28px; border:4px solid var(--line); background:#fff; padding:20px 26px 24px; }
      .stat .n { display:flex; align-items:center; font:800 88px/1 "Poppins",sans-serif; font-variant-numeric:tabular-nums; }
      .stat .d { font-size:26px; line-height:1.25; margin-top:6px; color:var(--ink); }
      .stat .track { margin-top:16px; height:40px; }
      .stat.g .n { color:var(--green); } .stat.r .n { color:var(--red); }
      /* dots (s5) */
      .dots { display:grid; grid-template-columns:repeat(10, 1fr); gap:22px 16px; width:780px; margin:48px auto 0; }
      .dot { display:block; width:60px; height:60px; border-radius:50%; background:var(--navy); justify-self:center; }
      .legend { display:flex; flex-direction:column; align-items:flex-start; gap:14px; margin-top:44px; font-size:28px; }
      .legend span { display:flex; align-items:center; gap:10px; }
      .legend i { display:block; width:32px; height:32px; border-radius:50%; }
      /* doors (s6) */
      .doors { display:flex; justify-content:center; gap:80px; margin-top:26px; }
      .door { width:250px; height:180px; border:6px solid var(--green); border-bottom:0; background:#fff; position:relative; display:grid; place-items:center; }
      .door b { font:800 40px/1.1 "Poppins",sans-serif; color:var(--green); text-align:center; }
      .door.in { border-color:var(--red); } .door.in b { color:var(--red); }
      .door .knob { position:absolute; right:22px; top:90px; width:16px; height:16px; border-radius:50%; background:currentColor; }
      .door .ar { position:absolute; bottom:-6px; left:-40px; right:-40px; height:6px; background:var(--line); }
      /* ladder + net (s9) */
      .ln { display:flex; justify-content:space-between; margin-top:44px; }
      .ln .col { width:380px; text-align:center; }
      .ln svg { display:block; margin:0 auto; }
      .ln .tag { margin-top:16px; }
      .ln .tag b { display:block; font:800 54px "Poppins",sans-serif; }
      .ln .tag small { display:block; font-size:26px; line-height:1.3; color:#59606f; margin-top:4px; }
      /* struck question (s10) */
      #s10old { white-space:nowrap; font:800 38px/1.2 "Poppins",sans-serif; color:#6f7480; position:relative; display:inline-block; margin-top:14px; }
      #s10strike { position:absolute; left:-6px; right:-6px; top:52%; height:5px; background:var(--red); transform-origin:0 50%; }
      /* big word rows (s11) */
      .qrow { display:flex; align-items:center; gap:22px; margin-top:28px; border:4px solid var(--line); background:#fff; }
      .qrow .w { background:var(--navy); color:#fff; font:800 50px/1 "Poppins",sans-serif; padding:34px 16px; width:300px; text-align:center; flex:none; }
      .qrow .s { font:700 36px/1.15 "Poppins",sans-serif; }
      .qrow.g .w { background:var(--green); } .qrow.r .w { background:var(--red); }
      #caps { position:absolute; left:120px; right:180px; top:1118px; height:130px; z-index:40; }
      .cap { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; text-align:center;
              font:800 54px/1.15 "Poppins",sans-serif; color:var(--ink); opacity:0; }
      .kw { color:var(--red); text-decoration:underline; text-decoration-thickness:6px; text-underline-offset:9px; }
      #host { position:absolute; left:50%; bottom:-6px; width:720px; margin-left:-360px; z-index:35; transform-origin:50% 100%; }
      #host img { display:block; width:100%; height:auto; }
      #tag { position:absolute; left:690px; top:1480px; z-index:36; background:var(--navy); color:#fff; padding:14px 22px; font-size:26px; opacity:0; }
      #tag b { display:block; font:800 38px/1.1 "Poppins",sans-serif; letter-spacing:0; text-transform:none; margin-top:4px; }
      #wipe { position:absolute; top:0; bottom:0; left:0; width:1080px; background:var(--red); z-index:80; }
      #revealcam { position:absolute; inset:0; z-index:60; opacity:0; }
      #revealcam video { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }
      #revealTxt { position:absolute; left:120px; right:180px; top:330px; z-index:61; text-align:center; color:#fff; opacity:0; }
      #revealTxt .mono { font-size:30px; color:#e9c46a; }
      #revealTxt h2 { font:800 66px/1.1 "Poppins",sans-serif; margin-top:12px; }
      #revealBadge { position:absolute; left:120px; right:180px; top:1380px; z-index:61; text-align:center; opacity:0; }
      #revealBadge span { display:inline-block; background:var(--gold); color:#1d1400; padding:18px 30px; font:800 42px "Poppins",sans-serif; }
      #endc { position:absolute; inset:0; z-index:50; opacity:0; }
      #endc .logo { position:absolute; left:390px; top:290px; width:240px; }
      #endc .name { position:absolute; left:110px; right:170px; top:555px; text-align:center; font:800 50px/1.12 "Poppins",sans-serif; }
      #endc .amil { position:absolute; left:120px; right:180px; top:705px; }
      #endc .amil .body { padding:22px 26px 24px; }
      #endc .amil .big { font-size:46px; color:var(--green); }
      #endc .amil .sub { font-size:25px; line-height:1.3; margin-top:10px; color:var(--ink); }
      #endc .amil .sub b { color:var(--red); }
      #endc .pct { position:absolute; right:190px; top:310px; width:180px; height:180px; border-radius:50%; background:var(--red); color:#fff;
                    display:grid; place-items:center; text-align:center; font:800 54px/1 "Poppins",sans-serif; transform:rotate(8deg); }
      #endc .pct small { display:block; font:700 24px "Mono",monospace; letter-spacing:.05em; margin-top:6px; }
      #endc .contact { position:absolute; left:120px; right:180px; top:1015px; }
      #endc .crow { display:flex; align-items:center; border:3px solid var(--line); background:#fff; margin-top:12px; }
      #endc .crow .k { background:var(--navy); color:#fff; padding:0 16px; font-size:22px; width:170px; flex:none; align-self:stretch; display:flex; align-items:center; }
      #endc .crow .v { padding:12px 20px; font:800 36px/1.15 "Poppins",sans-serif; }
      #endc .crow .v small { display:block; font:600 28px "Poppins",sans-serif; color:#59606f; }
      #endc .jom { position:absolute; left:110px; right:170px; top:1358px; text-align:center; font:800 46px/1.15 "Poppins",sans-serif; color:var(--ink); }
      #endc .jom span { color:var(--green); }
"""

STAIRS = "M20 30 H120 V80 H220 V130 H320 V180 H420 V230 H520 V270"

SCENES_HTML = f"""
      <!-- S1 soalan -->
      <div id="s1" class="scene">
        <div class="lbl navy" id="s1a"><small class="mono">Soalan yang sering ditanya</small><strong>Zakat berkesan?</strong></div>
        <div class="card" id="s1card" style="margin-top:44px">
          <div class="bar mono">Jika benar-benar berkesan</div>
          <div class="body" style="display:flex;align-items:center;gap:30px;text-align:left;padding:44px 34px 48px">
            <div id="s1q">?</div>
            <div class="big" style="font-size:72px">Kenapa masih ada orang miskin?</div>
          </div>
        </div>
      </div>

      <!-- S2 logik -->
      <div id="s2" class="scene">
        <div class="lbl" id="s2a"><small class="mono">Teorinya</small><strong>Logiknya mudah.</strong></div>
        <div class="flow" style="margin-top:36px">
          <div class="box navy" id="s2b1"><small class="mono">Kita</small><b>Bantu</b></div>
          <div class="arrow" id="s2ar"></div>
          <div class="box green" id="s2b2"><small class="mono">Dia</small><b>Keluar</b></div>
        </div>
        <svg id="s2chart" viewBox="0 0 780 300" style="display:block;width:780px;margin-top:30px">
          <text x="20" y="22" font-family="Mono" font-weight="700" font-size="24" letter-spacing="1.5" fill="#59606f">JUMLAH ORANG MISKIN</text>
          <path id="s2path" d="{STAIRS}" transform="translate(40 10)" fill="none" stroke="#1f2b4a" stroke-width="8" stroke-dasharray="1000" stroke-dashoffset="1000"/>
          <g transform="translate(560 280)"><g id="s2end"><circle r="16" fill="#1f8a5b"/><text x="28" y="9" font-family="Mono" font-weight="700" font-size="26" letter-spacing="1.5" fill="#1f8a5b">BERKURANG</text></g></g>
        </svg>
      </div>

      <!-- S3 realiti -->
      <div id="s3" class="scene">
        <div class="lbl red" id="s3a"><small class="mono">Realitinya</small><strong>Tidak begitu.</strong></div>
        <svg viewBox="0 0 780 420" style="display:block;width:780px;margin-top:70px">
          <path d="{STAIRS}" transform="translate(40 80)" fill="none" stroke="#b7bbc6" stroke-width="6" stroke-dasharray="14 10"/>
          <text x="560" y="395" font-family="Mono" font-weight="700" font-size="24" letter-spacing="1.5" fill="#9aa0ad">TEORI</text>
          <path id="s3wave" d="M40 150 C 110 70, 170 70, 240 150 S 370 230, 440 150 S 570 70, 660 140" fill="none" stroke="#d4553a" stroke-width="10" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900"/>
          <g transform="translate(600 70)"><g id="s3tag"><rect x="-40" y="-36" width="190" height="54" fill="#d4553a"/><text x="-20" y="2" font-family="Mono" font-weight="800" font-size="30" letter-spacing="2" fill="#fff">REALITI</text></g></g>
        </svg>
      </div>

      <!-- S4 data 2025 -->
      <div id="s4" class="scene">
        <div class="lbl navy" id="s4a"><small class="mono">Selangor · 2025</small><strong>Dua arah serentak</strong></div>
        <div class="stat g" id="s4r1">
          <div class="n"><span id="s4n1">0</span>+</div>
          <div class="d">keluarga asnaf <b style="color:var(--green)">keluar</b> daripada kategori miskin</div>
          <div class="track"><div class="fill g" id="s4f1"></div></div>
        </div>
        <div class="stat r" id="s4r2">
          <div class="n"><span id="s4n2">0</span>+<span class="stamp red mono" id="s4s" style="margin-left:auto;font-size:26px;letter-spacing:.04em">Masuk ≈ 5× keluar</span></div>
          <div class="d">keluarga fakir &amp; miskin dikenal pasti <b style="color:var(--red)">asnaf baharu</b></div>
          <div class="track"><div class="fill r" id="s4f2"></div></div>
        </div>
      </div>

      <!-- S5 baru ditemui -->
      <div id="s5" class="scene">
        <div class="lbl" id="s5a"><small class="mono">Bukan semuanya</small><strong>Baru jatuh miskin</strong></div>
        <div class="dots" id="s5dots">{DOTS}</div>
        <div class="legend mono" id="s5leg"><span><i style="background:var(--navy)"></i>Asnaf dikenal pasti</span><span><i style="background:var(--gold)"></i>Lama susah, baru ditemui</span></div>
      </div>

      <!-- S6 pintu -->
      <div id="s6" class="scene">
        <div class="lbl" id="s6a"><small class="mono">Kemiskinan ada</small><strong>Dua pintu</strong></div>
        <div class="doors">
          <div class="door" id="s6out"><b>PINTU<br/>KELUAR</b><i class="knob" style="color:var(--green)"></i></div>
          <div class="door in" id="s6in"><b>PINTU<br/>MASUK</b><i class="knob" style="color:var(--red)"></i></div>
        </div>
        <div style="height:6px;background:var(--line);margin:0 40px" id="s6floor"></div>
        <div class="row sm" id="s6r1"><div class="num">1</div><div class="item">Hilang pekerjaan</div></div>
        <div class="row sm" id="s6r2"><div class="num">2</div><div class="item">Perniagaan gagal</div></div>
        <div class="row sm" id="s6r3"><div class="num">3</div><div class="item">Ketua keluarga meninggal</div></div>
      </div>

      <!-- S7 kos hidup -->
      <div id="s7" class="scene">
        <div class="lbl" id="s7a"><small class="mono">Gaji sama</small><strong>Kos hidup naik</strong></div>
        <div class="brow" id="s7r1"><div class="t"><b>Gaji</b><span class="mono">Masih sama</span><span class="v" style="color:var(--navy)">=</span></div><div class="track"><div class="fill" id="s7f1"></div></div></div>
        <div class="brow" id="s7r2"><div class="t"><b>Kos hidup</b><span class="mono">Terus naik</span><span class="v">↑</span></div><div class="track"><div class="fill r" id="s7f2"></div></div></div>
        <div class="flow" style="margin-top:40px">
          <div class="box" id="s7b1"><small class="mono">Semalam</small><b>Bukan asnaf</b></div>
          <div class="arrow" id="s7ar"></div>
          <div class="box red" id="s7b2"><small class="mono">Hari ini</small><b>Asnaf</b></div>
        </div>
      </div>

      <!-- S8 tidak semua graduasi -->
      <div id="s8" class="scene">
        <div class="lbl" id="s8a"><small class="mono">Tidak semua akan</small><strong>“Graduasi”</strong></div>
        <div>
          <div class="row" id="s8r1"><div class="num">1</div><div class="item">Warga emas</div></div>
          <div class="row" id="s8r2"><div class="num">2</div><div class="item">Pesakit kronik</div></div>
          <div class="row" id="s8r3"><div class="num">3</div><div class="item">Orang kurang upaya</div></div>
        </div>
        <div style="text-align:center;margin-top:50px"><span class="lbl red" id="s8q" style="padding:16px 36px"><strong style="font-size:64px">Zakat gagal?</strong></span></div>
      </div>

      <!-- S9 tangga + jaring -->
      <div id="s9" class="scene">
        <div class="lbl green" id="s9a"><small class="mono">Zakat bukan sekadar</small><strong>Tangga &amp; jaring</strong></div>
        <div class="ln">
          <div class="col" id="s9c1">
            <svg viewBox="0 0 200 300" width="210" height="315">
              <g stroke="#1f2b4a" stroke-width="10" stroke-linecap="round"><line x1="50" y1="10" x2="50" y2="290"/><line x1="150" y1="10" x2="150" y2="290"/>
              <line x1="50" y1="50" x2="150" y2="50"/><line x1="50" y1="110" x2="150" y2="110"/><line x1="50" y1="170" x2="150" y2="170"/><line x1="50" y1="230" x2="150" y2="230"/></g>
              <circle id="s9climb" cx="100" cy="260" r="20" fill="#1f8a5b"/>
            </svg>
            <div class="tag"><b>Tangga</b><small class="mono">Untuk naik</small></div>
          </div>
          <div class="col" id="s9c2">
            <svg viewBox="0 0 300 300" width="315" height="315">
              <circle id="s9ball" cx="150" cy="30" r="20" fill="#d4553a"/>
              <path id="s9net" d="M20 200 Q150 260 280 200" fill="none" stroke="#1f2b4a" stroke-width="8"/>
              <g stroke="#1f2b4a" stroke-width="4" opacity=".55"><line x1="60" y1="212" x2="80" y2="236"/><line x1="110" y1="224" x2="120" y2="244"/><line x1="190" y1="224" x2="180" y2="244"/><line x1="240" y1="212" x2="220" y2="236"/></g>
              <circle cx="20" cy="200" r="9" fill="#1f2b4a"/><circle cx="280" cy="200" r="9" fill="#1f2b4a"/>
            </svg>
            <div class="tag"><b>Jaring</b><small class="mono">Supaya tidak jatuh lebih jauh</small></div>
          </div>
        </div>
      </div>

      <!-- S10 soalan baharu -->
      <div id="s10" class="scene">
        <div class="mono" style="font-size:28px;color:#59606f" id="s10k">Soalannya bukan lagi</div>
        <div id="s10old">“Kenapa masih ada orang miskin?”<i id="s10strike"></i></div>
        <div style="margin-top:30px;display:flex;align-items:center"><div class="lbl navy" id="s10a"><small class="mono">Tetapi</small><strong>Berapa ramai…</strong></div><span class="stamp red mono" id="s10s" style="margin-left:auto;font-size:24px;line-height:1.25;text-align:center">Paling<br/>tidak selesa</span></div>
        <div class="row sm" id="s10r1"><div class="num">1</div><div class="item">jatuh setiap tahun?</div></div>
        <div class="row sm" id="s10r2"><div class="num">2</div><div class="item">keluar &amp; kembali semula?</div></div>
        <div class="row sm" id="s10r3"><div class="num">3</div><div class="item" id="s10i3">belum kita temui?</div></div>
      </div>

      <!-- S11 cepat tepat -->
      <div id="s11" class="scene">
        <div style="display:flex;align-items:center"><div class="lbl navy" id="s11a"><small class="mono">Apabila seseorang</small><strong>Jatuh miskin</strong></div><span class="stamp mono" id="s11s" style="margin-left:auto;font-size:26px;line-height:1.25;text-align:center">Bantu kami<br/>bantu asnaf</span></div>
        <div class="qrow" id="s11r1"><div class="w">CEPAT</div><div class="s">kita menemuinya?</div></div>
        <div class="qrow g" id="s11r2"><div class="w">TEPAT</div><div class="s">kita membantunya?</div></div>
        <div class="qrow r" id="s11r3"><div class="w" style="font-size:42px;padding:16px">SEJAUH MANA</div><div class="s">kita mengubah hidupnya?</div></div>
      </div>
"""

JS_SCENES = r"""
      // S1
      IN("#s1a", 0.15, {y:-30, scale:0.92});
      IN("#s1card", 2.3, {y:50});
      IN("#s1q", 2.45, {scale:0.3, rotation:-20}, 0.6);
      tl.to("#s1q", {rotation:8, duration:0.25, yoyo:true, repeat:3, ease:"sine.inOut"}, 3.2);
      // S2
      IN("#s2a", 4.8, {y:-30});
      IN("#s2b1", 6.05, {x:-40}); tl.fromTo("#s2ar", {scaleX:0}, {scaleX:1, duration:0.4, ease:E, immediateRender:false}, 6.6); IN("#s2b2", 7.05, {scale:0.7}, 0.5);
      IN("#s2chart", 7.9, {y:30});
      tl.fromTo("#s2path", {strokeDashoffset:1000}, {strokeDashoffset:0, duration:2.6, ease:"power1.inOut", immediateRender:false}, 8.1);
      IN("#s2end", 10.69, {scale:0.4}, 0.4);
      // S3
      IN("#s3a", 11.3, {y:-30});
      tl.fromTo("#s3wave", {strokeDashoffset:900}, {strokeDashoffset:0, duration:1.8, ease:"power1.inOut", immediateRender:false}, 11.95);
      IN("#s3tag", 13.3, {scale:0.5}, 0.35);
      // S4
      IN("#s4a", 14.4, {y:-30});
      IN("#s4r1", 16.33, {x:-60});
      const c1 = {v:0}; tl.fromTo(c1, {v:0}, {v:2800, duration:1.3, ease:"power2.out", immediateRender:false, onUpdate:()=>{document.getElementById("s4n1").textContent = Math.round(c1.v).toLocaleString("en-US");}}, 16.4);
      tl.set(["#s4f1","#s4f2"], {scaleX:0}, 0);
      tl.fromTo("#s4f1", {scaleX:0}, {scaleX:0.2, duration:0.8, ease:E, immediateRender:false}, 19.97);
      IN("#s4r2", 23.17, {x:-60});
      const c2 = {v:0}; tl.fromTo(c2, {v:0}, {v:14000, duration:1.5, ease:"power2.out", immediateRender:false, onUpdate:()=>{document.getElementById("s4n2").textContent = Math.round(c2.v).toLocaleString("en-US");}}, 23.25);
      tl.fromTo("#s4f2", {scaleX:0}, {scaleX:1, duration:1.4, ease:E, immediateRender:false}, 26.85);
      IN("#s4s", 27.4, {scale:1.8, keepRot:true, rotation:-4}, 0.35);
      // S5
      IN("#s5a", 28.2, {y:-30});
      tl.fromTo("#s5dots .dot", {opacity:0, scale:0.3}, {opacity:1, scale:1, duration:0.3, ease:B, stagger:0.025, immediateRender:false}, 28.5);
      tl.to("#s5dots .dot.f", {backgroundColor:"#b7bbc6", duration:0.4, stagger:0.04}, 31.0);
      tl.set("#s5dots .dot.f", {backgroundColor:"#1f2b4a"}, 28.1);
      tl.to("#s5dots .dot.f", {backgroundColor:"#d9a531", scale:1.25, duration:0.35, ease:B, stagger:0.05}, 33.15);
      tl.set("#s5dots .dot.f", {scale:1}, 28.1);
      IN("#s5leg", 31.3, {y:20});
      // S6
      IN("#s6a", 34.55, {y:-30});
      tl.fromTo("#s6floor", {scaleX:0}, {scaleX:1, duration:0.6, ease:E, immediateRender:false}, 34.9);
      IN("#s6out", 35.63, {y:40});
      IN("#s6in", 37.77, {y:40});
      tl.to("#s6in", {scale:1.06, duration:0.18, yoyo:true, repeat:1}, 38.67);
      IN("#s6r1", 39.11, {x:-60}); IN("#s6r2", 40.35, {x:-60}); IN("#s6r3", 41.73, {x:-60});
      // S7
      IN("#s7a", 43.8, {y:-30});
      tl.set(["#s7f1","#s7f2"], {scaleX:0}, 0);
      IN("#s7r1", 44.3, {y:30}); tl.fromTo("#s7f1", {scaleX:0}, {scaleX:0.5, duration:0.7, ease:E, immediateRender:false}, 44.6);
      IN("#s7r2", 45.6, {y:30}); tl.fromTo("#s7f2", {scaleX:0}, {scaleX:0.42, duration:0.5, ease:E, immediateRender:false}, 45.8);
      tl.to("#s7f2", {scaleX:0.92, duration:1.0, ease:"power2.inOut"}, 46.3);
      IN("#s7b1", 48.2, {x:-50}); tl.fromTo("#s7ar", {scaleX:0}, {scaleX:1, duration:0.5, ease:E, immediateRender:false}, 49.0); IN("#s7b2", 49.5, {scale:0.6}, 0.5);
      // S8
      IN("#s8a", 51.8, {y:-30});
      IN("#s8r1", 54.11, {x:-60}); IN("#s8r2", 55.33, {x:-60}); IN("#s8r3", 56.31, {x:-60});
      IN("#s8q", 58.15, {scale:0.4, rotation:-8}, 0.5);
      tl.to("#s8q", {rotation:3, duration:0.2, yoyo:true, repeat:3, ease:"sine.inOut"}, 58.7);
      // S9
      IN("#s9a", 60.3, {y:-30});
      IN("#s9c1", 61.0, {x:-60});
      tl.fromTo("#s9climb", {attr:{cy:260}}, {attr:{cy:30}, duration:1.6, ease:"steps(4)", immediateRender:false}, 61.85);
      IN("#s9c2", 62.85, {x:60});
      tl.fromTo("#s9ball", {attr:{cy:30}}, {attr:{cy:208}, duration:0.6, ease:"power2.in", immediateRender:false}, 64.3);
      tl.fromTo("#s9net", {attr:{d:"M20 200 Q150 260 280 200"}}, {attr:{d:"M20 200 Q150 300 280 200"}, duration:0.2, ease:"power2.out", yoyo:true, repeat:1, immediateRender:false}, 64.9);
      tl.to("#s9ball", {attr:{cy:190}, duration:0.35, ease:"power2.out", yoyo:true, repeat:1}, 65.1);
      // S10
      IN("#s10k", 66.2, {y:-20}); IN("#s10old", 66.4, {y:20});
      tl.fromTo("#s10strike", {scaleX:0}, {scaleX:1, duration:0.5, ease:E, immediateRender:false}, 69.0);
      tl.to("#s10old", {opacity:0.55, duration:0.3}, 69.5);
      IN("#s10a", 70.0, {y:-30});
      IN("#s10r1", 71.31, {x:-60}); IN("#s10r2", 73.65, {x:-60}); IN("#s10r3", 79.21, {x:-60});
      tl.set("#s10i3", {className:"item hot"}, 81.29); tl.set("#s10i3", {className:"item"}, 66.0);
      IN("#s10s", 80.7, {scale:1.8, keepRot:true, rotation:-4}, 0.35);
      // S11
      IN("#s11a", 82.95, {y:-30});
      IN("#s11r1", 85.53, {x:-60}); IN("#s11r2", 87.65, {x:-60}); IN("#s11r3", 90.05, {x:-60});
      IN("#s11s", 91.3, {scale:1.8, keepRot:true, rotation:-4}, 0.35);
"""


def build():
    chap = "".join(f'<span id="ch_{s[0]}">{s[3]}</span>' for s in SCENES)
    caps = "".join(f'<div class="cap" id="cap{i}"><span>{cap_html(t)}</span></div>' for i, (_, t) in enumerate(CAPS))
    sfx = []
    for i, (t, f, v) in enumerate(sorted(SFX)):
        st = max(0.0, t - LEAD[f])
        sfx.append(f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{f}.mp3" data-start="{st:.2f}" data-duration="{DUR[f]}" data-volume="{v}" data-track-index="2"></audio>')
    js = []
    for sid, a, b, _ in SCENES:
        js.append(f'      tl.set("#{sid}", {{opacity:1}}, {a}); tl.set("#{sid}", {{opacity:0}}, {b});')
        js.append(f'      tl.fromTo("#ch_{sid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.35, ease:E, immediateRender:false}}, {a}); tl.set("#ch_{sid}", {{opacity:0}}, {b});')
    for i, (t, _) in enumerate(CAPS):
        end = (CAPS[i + 1][0] if i + 1 < len(CAPS) else CAPS_END + 0.02) - 0.02
        js.append(f'      tl.fromTo("#cap{i}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.22, ease:"power2.out", immediateRender:false}}, {t}); tl.set("#cap{i}", {{opacity:0}}, {end:.2f});')
    js.append('      tl.fromTo("#host", {y:700}, {y:0, duration:0.8, ease:E, immediateRender:false}, 0);')
    js.append(f'      tl.to("#host", {{rotation:1.2, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{int((VO_END - 1.6) / 1.6) // 2 * 2}}}, 0.8);')
    for t, _ in CAPS[1:]:
        js.append(f'      tl.to("#host", {{scale:1.025, duration:0.16, ease:"power2.out", yoyo:true, repeat:1}}, {t});')
    js.append('      tl.fromTo("#tag", {opacity:0, x:-30}, {opacity:1, x:0, duration:0.45, ease:E, immediateRender:false}, 0.7); tl.to("#tag", {opacity:0, duration:0.3}, 4.4);')
    js.append(f'      tl.to("#host", {{y:700, rotation:0, duration:0.4, ease:"power2.in"}}, {VO_END - 0.4});')
    js.append(JS_SCENES)
    for w in WIPES:
        js.append(f'      tl.fromTo("#wipe", {{x:-1100}}, {{x:0, duration:0.22, ease:"power2.in", immediateRender:false}}, {w - 0.22:.2f}); tl.to("#wipe", {{x:1100, duration:0.28, ease:"power2.out"}}, {w});')
    R, C = REVEAL, ENDC
    js.append(f"""      tl.set(["#hdr","#rule"], {{opacity:0}}, {R});
      tl.set("#revealcam", {{opacity:1}}, {R}); tl.set("#revealcam", {{opacity:0}}, {C});
      IN("#revealTxt", {R + 3.2:.2f}, {{y:-30}}, 0.6); tl.set("#revealTxt", {{opacity:0}}, {C});
      IN("#revealBadge", {R + 3.5:.2f}, {{scale:0.6}}, 0.5); tl.set("#revealBadge", {{opacity:0}}, {C});
      tl.set("#endc", {{opacity:1}}, {C});
      IN("#e_logo", {C + 0.05:.2f}, {{scale:0.5}}, 0.6); IN("#e_name", {C + 0.35:.2f}); IN("#e_amil", {C + 0.75:.2f}, {{y:50}});
      IN("#e_pct", {C + 1.6:.2f}, {{scale:0.3, keepRot:true, rotation:8}}, 0.5);
      IN("#e_c1", {C + 2.3:.2f}, {{x:-50}}); IN("#e_c2", {C + 2.6:.2f}, {{x:-50}}); IN("#e_c3", {C + 2.9:.2f}, {{x:-50}}); IN("#e_jom", {C + 3.6:.2f}, {{scale:0.85}});
      tl.fromTo("#host", {{y:700, scale:0.62, rotation:0}}, {{y:40, scale:0.62, duration:0.7, ease:E, immediateRender:false}}, {C + 1.0:.2f});
      tl.to("#e_logo", {{rotation:4, duration:1.5, ease:"sine.inOut", yoyo:true, repeat:2}}, {C + 0.8:.2f});
      tl.set({{}}, {{}}, {TOTAL});""")

    html = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="30" data-width="1080" data-height="1920">
      <div class="paper"></div>
      <div id="top">
        <div class="in" id="topin"><small class="mono">Siri Zakat · Agihan asnaf</small><h1>Kemiskinan <span>Tidak Selesai</span></h1></div>
        <div id="prog"><i id="progf"></i></div>
      </div>

      <div id="hdr">
        <img src="assets/images/logo.png" alt="" />
        <div class="who mono"><b>MUST</b> · Penolong Amil<br/>Bertauliah Zakat Selangor</div>
        <div id="chap" class="mono">{chap}</div>
      </div>
      <div id="rule"></div>
{SCENES_HTML}
      <div id="caps">{caps}</div>

      <div id="host"><img src="assets/images/pengetua.png" alt="" /></div>
      <div id="tag" class="mono" data-layout-allow-safe-zone>Pengetua<b>MUST</b></div>

      <div id="revealcam"><video id="reveal" class="clip" src="assets/video/logo_reveal.mp4" data-start="{REVEAL}" data-duration="6.0" data-media-start="0" data-has-audio="true" data-volume="0.7" data-track-index="1" playsinline></video></div>
      <div id="revealTxt"><div class="mono">Tunaikan zakat melalui</div><h2>Madrasah Uthmaniyah<br/>Smart Tahfiz</h2></div>
      <div id="revealBadge"><span>Penolong Amil Bertauliah</span><div class="mono" style="color:#fff;font-size:28px;margin-top:20px;line-height:1.4">Dilantik rasmi oleh Lembaga Zakat Selangor</div></div>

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

      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="{VO_END}" data-media-start="0" data-volume="1" data-track-index="0"></audio>
{chr(10).join(sfx)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const E = "expo.out", B = "back.out(1.7)";
      const IN = (sel, t, from, d) => {{ const f = Object.assign({{opacity:0, y:40}}, from || {{}}); const kr = f.keepRot; delete f.keepRot; return tl.fromTo(sel, f, {{opacity:1, x:0, y:0, scale:1, rotation: kr ? f.rotation : 0, duration:d||0.45, ease:E, immediateRender:false}}, t); }};
      tl.set("#wipe", {{x:-1100}}, 0);
      tl.fromTo("#hdr", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:0.5, ease:E, immediateRender:false}}, 0.05);
      tl.fromTo("#top", {{y:-262}}, {{y:0, duration:0.5, ease:E, immediateRender:false}}, 0);
      tl.fromTo("#topin", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.5, ease:E, immediateRender:false}}, 0.2);
      tl.fromTo("#progf", {{scaleX:0}}, {{scaleX:1, duration:{VO_END}, ease:"none", immediateRender:false}}, 0);
      tl.fromTo("#rule", {{scaleX:0}}, {{scaleX:1, duration:0.7, ease:E, immediateRender:false}}, 0.1);
{chr(10).join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(OUT, "w").write(html)
    print("wrote", os.path.normpath(OUT), len(html), "bytes")


if __name__ == "__main__":
    build()
