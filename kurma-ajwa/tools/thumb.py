#!/usr/bin/env python3
"""Build thumbnail.html (1080x1920) from the product photo and the smiling mother art."""
import os, re
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
svg = open(P + "/tools/ibu-muka.svg", encoding="utf8").read()
svg = svg.replace('width="740" height="832"', 'width="800" height="900"')
hide = "#ibu-tired,#ibu-worry,#ibu-lids,#ibu-steam,#ibu-dr0,#ibu-dr1,#ibu-dr2{display:none}"
open(P + "/thumbnail.html", "w", encoding="utf8").write(f"""<!DOCTYPE html><html lang="ms"><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url(assets/fonts/Poppins-800.woff2);font-weight:800}}@font-face{{font-family:P;src:url(assets/fonts/Poppins-600.woff2);font-weight:600}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:P;text-align:center;color:#fff;background:#120a06}}
.bg{{position:absolute;inset:-40px;background:url(assets/images/uhud3.jpg) 60% 50%/cover;filter:blur(5px) brightness(.62)}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,10,6,.88) 0,rgba(18,10,6,.55) 40%,rgba(18,10,6,.1) 62%,rgba(18,10,6,.75) 100%)}}
.t{{position:absolute;left:70px;right:70px;top:270px}}.a{{font:600 66px/1.1 P}}.b{{font:800 158px/.98 P;color:#ffd23f;text-shadow:0 10px 40px rgba(0,0,0,.6);margin-top:12px}}
.m{{position:absolute;left:50px;top:690px;filter:drop-shadow(0 26px 40px rgba(0,0,0,.5))}}svg{{overflow:visible;display:block}}
.p{{position:absolute;right:50px;top:1130px;width:400px;height:400px;border-radius:44px;border:10px solid #fff;background:url(assets/images/uhud2.jpg) 50% 55%/cover;box-shadow:0 26px 60px rgba(0,0,0,.5);transform:rotate(4deg)}}
.c{{position:absolute;left:0;right:0;top:1555px}}.c span{{display:inline-block;background:#ffd23f;color:#1d1400;font:800 60px/1 P;padding:26px 46px;border-radius:99px;box-shadow:0 14px 34px rgba(0,0,0,.45)}}
{hide}</style><div class="bg"></div><div class="sh"></div>
<div class="t"><div class="a">Ramadan ini,</div><div class="b">Ringankan<br>Beban Ibu</div></div>
<div class="m">{svg}</div><div class="p"></div><div class="c"><span>Kurma Ajwa Mix 1 kg</span></div></html>""")
