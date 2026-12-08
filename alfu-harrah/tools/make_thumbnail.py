"""TikTok cover 1080x1920 in the board style: python3 tools/make_thumbnail.py -> thumbnail/cover.html (screenshot it)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import story
def svg(w, h, inner, s, x, y, extra=""):
    return (f'<div style="position:absolute;left:{x - w * s / 2:.0f}px;top:{y - h * s:.0f}px">'
            f'<svg viewBox="0 0 {w} {h}" width="{w * s:.0f}" height="{h * s:.0f}" style="overflow:visible"><g{extra}>{inner}</g></svg></div>')
FLIP = ' transform="translate(300,0) scale(-1,1)"'
mosque = svg(*story.svg_mosque(), 1.0, 300, 1500)
kaabah = svg(*story.svg_kaabah(), 1.0, 790, 1500)
fire1 = svg(*story.svg_fire(), 0.7, 180, 1500)
fire2 = svg(*story.svg_fire(), 0.6, 930, 1500)
rocks = svg(*story.svg_rocks(), 1.9, 540, 1560)
html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Poppins; src: url(../assets/fonts/Poppins-800.woff2); font-weight: 800; }}
@font-face {{ font-family: Poppins; src: url(../assets/fonts/Poppins-600.woff2); font-weight: 600; }}
body {{ margin:0; width:1080px; height:1920px; overflow:hidden; font-family:Poppins, sans-serif; }}
.board {{ position:absolute; inset:0; background: radial-gradient(110% 70% at 50% 45%, #1d4a38 0%, #143728 55%, #0b2219 100%); }}
.frame {{ position:absolute; left:44px; right:44px; top:44px; bottom:44px; border:2px solid rgba(217,165,63,.55); border-radius:8px; }}
.ln {{ stroke:{story.LINE}; stroke-width:11; stroke-linecap:round; }} .hand {{ fill:{story.SKIN}; stroke:{story.LINE}; stroke-width:5; }}
.ol {{ stroke:{story.LINE}; stroke-width:7; }} .ol2 {{ stroke:{story.LINE}; stroke-width:4; }}
.k {{ position:absolute; top:300px; width:100%; text-align:center; }}
.pill {{ display:inline-block; padding:16px 40px 15px; border-radius:999px; background:linear-gradient(180deg,#dcae4c,#b8862c); color:#20160a; font:800 34px/1 Poppins; letter-spacing:.06em; text-transform:uppercase; }}
.t {{ position:absolute; top:380px; width:100%; text-align:center; font:800 150px/0.95 Poppins; color:#f4ead2; text-transform:uppercase; text-shadow:0 8px 30px rgba(0,0,0,.5); }}
.t em {{ font-style:normal; color:#e2ad45; display:block; font-size:170px; }}
.q {{ position:absolute; top:715px; left:120px; right:120px; text-align:center; font:800 52px/1.15 Poppins; color:#f4ead2; }}
.q b {{ color:#ffb29e; }}
.ground {{ position:absolute; left:120px; right:120px; top:1560px; height:3px; background:rgba(160,200,180,.25); }}
.lab {{ position:absolute; transform:translateX(-50%); padding:8px 18px 7px; border-radius:10px; font:800 30px/1 Poppins; letter-spacing:.06em; text-transform:uppercase; white-space:nowrap; }}
.lab.s {{ background:#f4ead2; color:#0f2a20; }} .lab.r {{ border:4px solid #c9472f; color:#ffb29e; background:rgba(30,6,3,.85); transform:translateX(-50%) rotate(-6deg); }}
.wm {{ position:absolute; bottom:300px; width:100%; text-align:center; font:600 30px/1 Poppins; letter-spacing:.3em; color:#d9c9a0; }}
</style></head><body>
<div class="board"></div><div class="frame"></div>
<div class="k"><span class="pill">Bab 2 · Alfu Sanatin</span></div>
<div class="t">Harrah<em style="font-size:96px;line-height:1.05;margin-top:14px">di Madinah<br>&amp; Makkah</em></div>
<div class="q" style="top:830px">Karbala belum berakhir: <b>Dua Kota Suci bergolak</b></div>
{rocks}{mosque}{kaabah}{fire1}{fire2}
<div class="lab s" style="left:300px;top:1110px">Madinah</div>
<div class="lab s" style="left:790px;top:1100px">Makkah</div>
<div class="lab r" style="left:540px;top:1000px">Kaabah terbakar</div>
<div class="ground"></div>
<div class="wm">SYAFIQ STUDIO</div>
</body></html>"""
open(os.path.join(os.path.dirname(__file__), "..", "thumbnail", "cover.html"), "w").write(html)
