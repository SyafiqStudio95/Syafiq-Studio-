"""Illustrated 'review bab' layer for voice-only edits (the footage is black).

Look: dark green board, thin gold inset frame, gold pill label at the top, a headline
(the edl captions, drawn by build.py in headline style) and flat stick-figure scenes on a
ground line. Sahabah are never drawn as figures: they appear as a soft light with a name tag.

build.py calls make(E, T, fr, scene, esc, total) -> {cid: (start, dur, html)}.
edit.json:
  "frame": {"pill": "BAB 1 · ALFU SANATIN", "watermark": "SYAFIQ STUDIO"}
  "panels": [{"id", "in", "out", "items": [item, ...]}]
  item: {"t": kind, "x": centre x, "y": bottom y (default ground), "s": scale, "at": cue, "outAt": cue,
         ...kind fields}. Cues are film seconds or [src, source seconds].
"""
import json, math

GROUND = 1330
INK = "#0f2a20"
LINE = "#efe2c4"
SKIN = "#efd6a8"
GOLD = "#d9a53f"
GREEN = "#3f7d62"
NAVY = "#47548f"
RED = "#c9472f"


def person(kind="man", body=None, faces=("smile",), label=None, arm="up"):
    """Stick figure, 300 x 640 box, feet at the bottom. One <g class=f-NAME> per face."""
    body = body or {"man": GREEN, "rebel": "#7a3a2c", "saba": "#2b2a33", "rider": NAVY, "crowd": "#6b4a36", "roman": "#8e2f1e", "khawarij": "#2b2a33", "munafik": "#3f3d24", "zalim": "#5a1a1a"}.get(kind, GREEN)
    p = []
    # legs
    p.append(f'<line x1="130" y1="440" x2="108" y2="636" class="ln"/><line x1="170" y1="440" x2="192" y2="636" class="ln"/>')
    # arms
    p.append('<line x1="92" y1="300" x2="40" y2="420" class="ln"/><circle cx="38" cy="426" r="15" class="hand"/>')
    if arm == "up":
        p.append('<g class="arm"><line x1="208" y1="300" x2="268" y2="210" class="ln"/><circle cx="270" cy="204" r="15" class="hand"/></g>')
    elif arm == "point":
        p.append('<g class="arm"><line x1="208" y1="300" x2="290" y2="292" class="ln"/><circle cx="294" cy="292" r="15" class="hand"/></g>')
    else:
        p.append('<line x1="208" y1="300" x2="262" y2="420" class="ln"/><circle cx="264" cy="426" r="15" class="hand"/>')
    # body
    p.append(f'<rect x="88" y="262" width="124" height="200" rx="58" fill="{body}" class="ol"/>')
    # head
    p.append(f'<circle cx="150" cy="180" r="78" fill="{SKIN}" class="ol"/>')
    if kind == "man":       # white kopiah
        p.append(f'<path d="M78,150 Q150,70 222,150 L222,160 Q150,140 78,160 Z" fill="#f7f2e6" class="ol"/>'
                 '<line x1="92" y1="128" x2="208" y2="128" stroke="#cfc6b0" stroke-width="5"/>')
    elif kind == "rebel":   # red headband
        p.append(f'<path d="M74,146 Q150,112 226,146 L226,170 Q150,138 74,170 Z" fill="{RED}"/>'
                 f'<path d="M222,156 L258,176 L246,196 Z" fill="{RED}"/>')
    elif kind == "crowd":
        p.append(f'<path d="M74,150 Q150,92 226,150 L226,162 Q150,132 74,162 Z" fill="#a8743f"/>')
    elif kind == "rider":   # turban
        p.append(f'<path d="M76,160 Q80,84 150,84 Q220,84 224,160 Q150,128 76,160 Z" fill="#e8d3a0" class="ol"/>'
                 '<path d="M96,118 Q150,96 204,118" stroke="#c9b27c" stroke-width="6" fill="none"/>')
    elif kind == "roman":   # crested helmet
        p.append(f'<path d="M74,170 Q74,82 150,82 Q226,82 226,170 L206,170 L206,140 L94,140 L94,170 Z" fill="#9aa3ad" class="ol"/>'
                 f'<path d="M110,84 Q150,20 190,84 Z" fill="{RED}"/>')
    elif kind == "khawarij":  # black headband + black flag-like scarf
        p.append('<path d="M74,146 Q150,112 226,146 L226,170 Q150,138 74,170 Z" fill="#141414"/>'
                 '<path d="M222,156 L262,170 L248,194 Z" fill="#141414"/>')
    elif kind == "munafik":  # Kufah: dark hood draped to the shoulders, shadow over the eyes
        p.append('<path d="M52,290 Q34,84 150,70 Q266,84 248,290 Q222,262 218,206 Q214,128 150,124 Q86,128 82,206 Q78,262 52,290 Z" fill="#2f2d1c" class="ol"/>'
                 '<path d="M84,150 Q150,120 216,150 L216,182 Q150,160 84,182 Z" fill="#000" opacity=".35"/>')
    elif kind == "zalim":    # Ubaidillah: black turban with red jewel, red cloak
        p.append(f'<path d="M72,166 Q72,70 150,70 Q228,70 228,166 Q150,126 72,166 Z" fill="#161214" class="ol"/>'
                 f'<path d="M90,118 Q150,92 210,118" stroke="#3a2a2e" stroke-width="7" fill="none"/><circle cx="150" cy="112" r="13" fill="{RED}" stroke="{GOLD}" stroke-width="4"/>'
                 '<path d="M150,262 L88,300 L70,470 L118,470 Z M150,262 L212,300 L230,470 L182,470 Z" fill="#2a0c0c" opacity=".85"/>')
    elif kind == "saba":    # hood, face in shadow
        p.append('<path d="M60,250 Q50,90 150,82 Q250,90 240,250 Q205,215 150,212 Q95,215 60,250 Z" fill="#2b2a33" class="ol"/>')
    faces_svg = []
    for i, f in enumerate(faces):
        g = []
        eye_y = 186
        if f == "angry":
            g.append('<line x1="108" y1="160" x2="136" y2="172" stroke="#3b2a1a" stroke-width="7" stroke-linecap="round"/>'
                     '<line x1="192" y1="160" x2="164" y2="172" stroke="#3b2a1a" stroke-width="7" stroke-linecap="round"/>')
        if f == "worry":
            g.append('<line x1="108" y1="168" x2="136" y2="160" stroke="#3b2a1a" stroke-width="6" stroke-linecap="round"/>'
                     '<line x1="192" y1="168" x2="164" y2="160" stroke="#3b2a1a" stroke-width="6" stroke-linecap="round"/>')
        if f == "evil":
            g.append('<path d="M100,154 L140,172" stroke="#1d140c" stroke-width="10" stroke-linecap="round"/>'
                     '<path d="M200,154 L160,172" stroke="#1d140c" stroke-width="10" stroke-linecap="round"/>')
        if f in ("sly", "evil", "fake"):
            g.append('<line x1="110" y1="184" x2="134" y2="184" stroke="#3b2a1a" stroke-width="7" stroke-linecap="round"/>'
                     '<line x1="166" y1="184" x2="190" y2="184" stroke="#3b2a1a" stroke-width="7" stroke-linecap="round"/>')
        else:
            g.append(f'<circle cx="122" cy="{eye_y}" r="8" fill="#3b2a1a"/><circle cx="178" cy="{eye_y}" r="8" fill="#3b2a1a"/>')
        mouth = {"smile": '<path d="M124,214 Q150,238 176,214" stroke="#3b2a1a" stroke-width="7" fill="none" stroke-linecap="round"/>',
                 "worry": '<path d="M128,230 Q150,214 172,230" stroke="#3b2a1a" stroke-width="7" fill="none" stroke-linecap="round"/>',
                 "angry": '<path d="M126,232 Q150,212 174,232" stroke="#3b2a1a" stroke-width="7" fill="none" stroke-linecap="round"/>',
                 "shock": '<ellipse cx="150" cy="224" rx="13" ry="17" fill="#3b2a1a"/>',
                 "sly": '<path d="M124,218 Q156,232 180,210" stroke="#3b2a1a" stroke-width="7" fill="none" stroke-linecap="round"/>',
                 "fake": '<path d="M114,206 Q150,250 190,206 Q150,224 114,206 Z" fill="#3b2a1a"/><path d="M122,210 Q150,222 182,210" stroke="#fff" stroke-width="5" fill="none"/>',
                 "evil": '<path d="M118,212 Q150,240 186,204" stroke="#3b2a1a" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M168,222 L174,232 L180,218 Z" fill="#fff"/>',
                 "flat": '<line x1="130" y1="222" x2="170" y2="222" stroke="#3b2a1a" stroke-width="7" stroke-linecap="round"/>'}[f]
        g.append(mouth)
        faces_svg.append(f'<g class="face fi{i} f-{f}" style="opacity:{1 if i == 0 else 0}">{"".join(g)}</g>')
    p += faces_svg
    return 300, 640, "".join(p)


def svg_house(label=None):
    return 320, 300, (f'<path d="M20,130 L160,10 L300,130 Z" fill="{GOLD}" class="ol"/>'
                      f'<rect x="45" y="128" width="230" height="168" fill="{SKIN}" class="ol"/>'
                      '<rect x="135" y="190" width="54" height="106" fill="#8a5a2e"/>'
                      f'<rect x="66" y="160" width="46" height="42" fill="#cfe3d6" class="ol2"/><rect x="210" y="160" width="46" height="42" fill="#cfe3d6" class="ol2"/>')


def svg_mushaf():
    return 300, 230, ('<path d="M40,230 L150,150 L260,230" stroke="#8a5a2e" stroke-width="12" fill="none"/>'
                      '<path d="M150,160 L150,40 Q90,20 20,40 L20,150 Q90,132 150,160 Z" fill="#f4ead2" class="ol"/>'
                      '<path d="M150,160 L150,40 Q210,20 280,40 L280,150 Q210,132 150,160 Z" fill="#f4ead2" class="ol"/>'
                      + "".join(f'<line x1="40" y1="{60 + i * 18}" x2="132" y2="{56 + i * 18}" stroke="#9c8a62" stroke-width="4"/>'
                                f'<line x1="168" y1="{56 + i * 18}" x2="260" y2="{60 + i * 18}" stroke="#9c8a62" stroke-width="4"/>' for i in range(5)))


def svg_fire():
    return 220, 220, ('<path d="M110,215 C30,200 30,120 80,70 C80,110 100,120 108,96 C112,60 100,30 130,0 C140,50 200,90 190,150 C185,200 150,215 110,215 Z" fill="#e8743a"/>'
                      '<path d="M112,212 C70,200 72,150 98,124 C104,150 120,150 124,130 C150,150 162,180 150,200 C142,210 128,214 112,212 Z" fill="#f6c453"/>')


def svg_letter(text=""):
    return 330, 250, (f'<g transform="rotate(-6 165 125)"><rect x="10" y="10" width="310" height="230" rx="10" fill="#f1e1bd" class="ol"/>'
                      + "".join(f'<line x1="40" y1="{60 + i * 34}" x2="{270 - (i % 2) * 50}" y2="{60 + i * 34}" stroke="#a88a58" stroke-width="7" stroke-linecap="round"/>' for i in range(4))
                      + f'<circle cx="262" cy="190" r="34" fill="{RED}" class="ol"/><circle cx="262" cy="190" r="20" fill="none" stroke="#f1c7b5" stroke-width="4"/></g>')


def svg_camel():
    return 440, 400, ('<g fill="#b98a4a" class="ol">'
                      '<path d="M60,220 Q70,120 150,140 Q180,60 230,130 Q270,70 320,150 Q350,190 340,230 L80,240 Q50,240 60,220 Z"/>'
                      '<path d="M330,190 Q370,150 360,80 L390,60 Q420,62 420,80 L400,86 Q395,170 350,220 Z"/></g>'
                      + "".join(f'<line x1="{x}" y1="236" x2="{x + d}" y2="400" class="ln" stroke="#8a6232"/>' for x, d in ((100, -8), (130, 8), (280, -8), (310, 8))))


def svg_calendar(num="40", unit="HARI"):
    return 280, 300, (f'<rect x="10" y="30" width="260" height="262" rx="24" fill="#f4ead2" class="ol"/>'
                      f'<rect x="10" y="30" width="260" height="70" rx="24" fill="{RED}"/><rect x="10" y="70" width="260" height="30" fill="{RED}"/>'
                      '<rect x="66" y="8" width="16" height="50" rx="8" fill="#3b2a1a"/><rect x="198" y="8" width="16" height="50" rx="8" fill="#3b2a1a"/>'
                      f'<text x="140" y="220" text-anchor="middle" class="calnum">{num}</text>'
                      f'<text x="140" y="270" text-anchor="middle" class="calunit">{unit}</text>')


def svg_nowater():
    return 220, 260, ('<path d="M110,20 C150,90 190,130 190,175 C190,220 154,250 110,250 C66,250 30,220 30,175 C30,130 70,90 110,20 Z" fill="#6fb6d9" class="ol"/>'
                      f'<line x1="20" y1="240" x2="200" y2="40" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>')


def svg_coins():
    return 260, 200, ("".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="22" fill="{GOLD}" class="ol"/>' for x, y in ((90, 176), (90, 150), (90, 124), (180, 176), (180, 150)))
                      + f'<circle cx="190" cy="70" r="56" fill="{GOLD}" class="ol"/><text x="190" y="90" text-anchor="middle" class="coin">$</text>')


def svg_light():
    return 300, 360, ('<defs><radialGradient id="lg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3c8"/>'
                      '<stop offset=".35" stop-color="#f3cd6a" stop-opacity=".85"/><stop offset="1" stop-color="#f3cd6a" stop-opacity="0"/></radialGradient></defs>'
                      '<circle cx="150" cy="170" r="150" fill="url(#lg)" class="pulse"/>'
                      '<circle cx="150" cy="170" r="46" fill="#fff6dc"/>')


def svg_glyph(ch, color=GOLD, size=200):
    return size, size, f'<text x="{size / 2}" y="{size * 0.82}" text-anchor="middle" fill="{color}" style="font: 800 {size * 0.9:.0f}px Poppins, sans-serif">{ch}</text>'


def svg_crack():
    return 260, 120, f'<path d="M0,60 L70,40 L110,80 L160,30 L200,70 L260,50" stroke="{RED}" stroke-width="10" fill="none" stroke-linejoin="round"/>'


def svg_drop():
    return 120, 160, f'<path d="M60,10 C80,60 110,90 110,115 C110,140 88,156 60,156 C32,156 10,140 10,115 C10,90 40,60 60,10 Z" fill="{RED}"/>'


def svg_moon():
    return 200, 200, (f'<path d="M120,20 A80,80 0 1 0 180,140 A64,64 0 1 1 120,20 Z" fill="#f4ead2"/>'
                      '<circle cx="40" cy="40" r="6" fill="#f4ead2"/><circle cx="180" cy="30" r="5" fill="#f4ead2"/>')


def svg_mosque():
    return 360, 330, (f'<rect x="30" y="150" width="300" height="180" fill="{SKIN}" class="ol"/>'
                      f'<path d="M100,150 Q100,40 180,30 Q260,40 260,150 Z" fill="{GREEN}" class="ol"/>'
                      f'<rect x="174" y="0" width="12" height="34" fill="{GOLD}"/><circle cx="180" cy="0" r="10" fill="{GOLD}"/>'
                      '<path d="M140,330 L140,240 Q180,190 220,240 L220,330 Z" fill="#2b2a33"/>'
                      f'<rect x="0" y="80" width="34" height="250" fill="{SKIN}" class="ol"/><path d="M0,80 L17,40 L34,80 Z" fill="{GOLD}" class="ol2"/>'
                      f'<rect x="326" y="80" width="34" height="250" fill="{SKIN}" class="ol"/><path d="M326,80 L343,40 L360,80 Z" fill="{GOLD}" class="ol2"/>')


def svg_swords():
    blade = lambda r: (f'<g transform="rotate({r} 150 150)"><rect x="142" y="10" width="16" height="200" rx="4" fill="#d8dde2" class="ol2"/>'
                       f'<rect x="110" y="206" width="80" height="16" rx="6" fill="{GOLD}"/><rect x="143" y="222" width="14" height="60" rx="5" fill="#8a5a2e"/></g>')
    return 300, 300, blade(-40) + blade(40)


def svg_heart():
    return 220, 200, f'<path d="M110,190 C40,140 0,100 0,60 C0,25 28,0 60,0 C84,0 102,14 110,32 C118,14 136,0 160,0 C192,0 220,25 220,60 C220,100 180,140 110,190 Z" fill="{RED}"/>'


def svg_phone():
    return 200, 340, ('<rect x="10" y="10" width="180" height="320" rx="28" fill="#1d1f24" class="ol"/>'
                      '<rect x="26" y="40" width="148" height="250" rx="10" fill="#f4ead2"/>'
                      + "".join(f'<rect x="40" y="{60 + i * 44}" width="{120 - (i % 2) * 40}" height="16" rx="8" fill="{RED if i == 0 else "#9c8a62"}"/>' for i in range(5)))


def svg_icons():
    """Like / komen / simpan / kongsi row."""
    icons = [("♥", "Like", "#e0573a"), ("…", "Komen", "#efe2c4"), ("⚑", "Simpan", GOLD), ("➦", "Kongsi", "#efe2c4")]
    g = []
    for i, (ch, lab, col) in enumerate(icons):
        x = 70 + i * 160
        g.append(f'<g class="ic" id="ICN{i}"><circle cx="{x}" cy="70" r="58" fill="#f4ead2"/>'
                 f'<text x="{x}" y="92" text-anchor="middle" fill="{col if col != "#efe2c4" else INK}" style="font: 800 58px Poppins, sans-serif">{ch}</text>'
                 f'<text x="{x}" y="170" text-anchor="middle" class="iclab">{lab}</text></g>')
    return 620, 190, "".join(g)


def svg_ship():
    return 420, 360, (f'<path d="M20,250 L400,250 L350,330 L70,330 Z" fill="#8a5a2e" class="ol"/>'
                      '<line x1="210" y1="250" x2="210" y2="20" class="ln"/>'
                      '<path d="M220,40 Q330,120 220,220 Z" fill="#f4ead2" class="ol2"/><path d="M200,60 Q110,130 200,220 Z" fill="#efd6a8" class="ol2"/>'
                      f'<path d="M210,20 L270,36 L210,52 Z" fill="{RED}"/>'
                      + "".join(f'<circle cx="{x}" cy="290" r="10" fill="#3b2a1a"/>' for x in (110, 170, 230, 290))
                      + '<path d="M0,345 Q35,330 70,345 T140,345 T210,345 T280,345 T350,345 T420,345" stroke="#6fb6d9" stroke-width="8" fill="none"/>')


def svg_walls():
    """Konstantinopel: three layers of wall, front one tallest."""
    def wall(x0, w, top, col):
        merl = "".join(f'<rect x="{x0 + i * 40}" y="{top - 26}" width="24" height="28" fill="{col}" class="ol2"/>' for i in range(int(w / 40)))
        return merl + f'<rect x="{x0}" y="{top}" width="{w}" height="{400 - top}" fill="{col}" class="ol2"/>'
    return 520, 400, (wall(10, 500, 60, "#9c8a62") + wall(30, 460, 150, "#bfa878") + wall(50, 420, 240, "#e4d3a6")
                      + '<path d="M215,400 L215,320 Q260,280 305,320 L305,400 Z" fill="#2b2a33"/>'
                      + f'<circle cx="260" cy="20" r="0" fill="{GOLD}"/>')


def svg_crown():
    return 260, 200, (f'<path d="M20,170 L20,60 L80,110 L130,30 L180,110 L240,60 L240,170 Z" fill="{GOLD}" class="ol"/>'
                      f'<rect x="20" y="150" width="220" height="40" rx="6" fill="{GOLD}" class="ol"/>'
                      f'<circle cx="130" cy="120" r="16" fill="{RED}"/><circle cx="70" cy="140" r="10" fill="#6fb6d9"/><circle cx="190" cy="140" r="10" fill="#6fb6d9"/>')


def svg_logs():
    return 300, 200, ("".join(f'<rect x="{x}" y="{y}" width="200" height="56" rx="28" fill="#a06a36" class="ol2"/><circle cx="{x + 200}" cy="{y + 28}" r="28" fill="#e0b77a" class="ol2"/><circle cx="{x + 200}" cy="{y + 28}" r="12" fill="none" stroke="#a06a36" stroke-width="4"/>'
                              for x, y in ((40, 140), (20, 84), (60, 28)))
                      + '<path d="M10,40 L40,10 M10,10 L40,40" stroke="#d8dde2" stroke-width="0"/>')


def svg_nail():
    return 120, 260, ('<rect x="20" y="10" width="80" height="26" rx="6" fill="#b9c0c6" class="ol2"/>'
                      '<path d="M48,36 L72,36 L66,220 L60,250 L54,220 Z" fill="#d8dde2" class="ol2"/>')


def svg_island():
    return 320, 200, ('<path d="M0,190 Q60,170 120,190 T240,190 T320,190" stroke="#6fb6d9" stroke-width="8" fill="none"/>'
                      '<ellipse cx="160" cy="176" rx="130" ry="30" fill="#d9b779" class="ol2"/>'
                      '<path d="M170,170 Q160,100 176,40" stroke="#8a5a2e" stroke-width="12" fill="none"/>'
                      f'<path d="M176,40 Q120,20 90,60 M176,40 Q230,10 260,56 M176,40 Q150,80 120,100 M176,40 Q210,70 240,96" stroke="{GREEN}" stroke-width="16" fill="none" stroke-linecap="round"/>')


def svg_eye():
    return 260, 160, ('<path d="M10,80 Q130,-20 250,80 Q130,180 10,80 Z" fill="#f4ead2" class="ol"/>'
                      f'<circle cx="130" cy="80" r="44" fill="{NAVY}"/><circle cx="130" cy="80" r="20" fill="#1d1f24"/><circle cx="144" cy="66" r="9" fill="#fff"/>')


def svg_tent():
    return 360, 260, (f'<path d="M20,250 L180,20 L340,250 Z" fill="#c9a26a" class="ol"/>'
                      '<path d="M150,250 L180,120 L210,250 Z" fill="#3b2a1a"/>'
                      f'<line x1="180" y1="20" x2="180" y2="0" class="ln"/><path d="M182,0 L230,12 L182,24 Z" fill="{RED}"/>')


def svg_sun():
    return 240, 240, ("".join(f'<line x1="120" y1="120" x2="{120 + 110 * math.cos(i * math.pi / 6):.0f}" y2="{120 + 110 * math.sin(i * math.pi / 6):.0f}" stroke="#e8743a" stroke-width="8" stroke-linecap="round"/>' for i in range(12))
                      + '<circle cx="120" cy="120" r="66" fill="#f6c453"/>')


def svg_flag():
    return 200, 300, (f'<line x1="30" y1="10" x2="30" y2="300" class="ln"/><path d="M36,20 Q110,0 190,30 Q120,60 190,110 Q110,90 36,110 Z" fill="{GREEN}" class="ol2"/>')


def svg_cup():
    """Poisoned cup (Hasan r.a. diracun): goblet with a green skull-free drip."""
    return 200, 260, (f'<path d="M30,20 L170,20 Q170,120 100,140 Q30,120 30,20 Z" fill="{GOLD}" class="ol"/>'
                      '<path d="M40,34 L160,34 Q156,70 100,74 Q44,70 40,34 Z" fill="#6aa84f"/>'
                      f'<rect x="92" y="138" width="16" height="80" fill="{GOLD}" class="ol2"/><path d="M50,250 Q100,214 150,250 Z" fill="{GOLD}" class="ol"/>'
                      '<path d="M150,60 Q176,90 170,120 Q164,134 156,120 Q152,96 150,60 Z" fill="#6aa84f"/>')


def svg_chains():
    """Ditangkap: two linked shackles."""
    ring = lambda x, y, r: f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.62:.0f}" fill="none" stroke="#b9c0c6" stroke-width="16"/>'
    return 300, 200, (ring(70, 120, 56) + ring(230, 120, 56)
                      + "".join(f'<ellipse cx="{x}" cy="120" rx="22" ry="14" fill="none" stroke="#8d959c" stroke-width="10"/>' for x in (130, 150, 170)))


def svg_spear():
    return 80, 520, (f'<line x1="40" y1="90" x2="40" y2="520" stroke="#8a5a2e" stroke-width="14" stroke-linecap="round"/>'
                     '<path d="M40,0 L66,90 L40,110 L14,90 Z" fill="#d8dde2" class="ol2"/>'
                     f'<rect x="26" y="104" width="28" height="14" rx="4" fill="{RED}"/>')


def svg_letters(text=""):
    """Ratusan surat: a fanned stack of sealed letters."""
    one = lambda r, dx, dy: (f'<g transform="translate({dx},{dy}) rotate({r} 150 100)"><rect x="10" y="10" width="280" height="180" rx="10" fill="#f1e1bd" class="ol2"/>'
                             '<path d="M10,14 L150,110 L290,14" stroke="#a88a58" stroke-width="6" fill="none"/>'
                             f'<circle cx="150" cy="110" r="22" fill="{RED}"/></g>')
    return 420, 320, one(-14, 0, 90) + one(10, 110, 100) + one(-4, 60, 40) + one(6, 40, 120)


def svg_palm():
    return 260, 420, ('<path d="M130,420 Q120,250 140,90" stroke="#8a5a2e" stroke-width="22" fill="none" stroke-linecap="round"/>'
                      f'<path d="M140,90 Q70,50 20,110 M140,90 Q210,40 250,104 M140,90 Q110,20 60,10 M140,90 Q180,20 230,20 M140,90 Q100,130 70,180 M140,90 Q190,130 210,180" stroke="{GREEN}" stroke-width="22" fill="none" stroke-linecap="round"/>')


def svg_horse():
    """Horse with rider silhouette (Hurru / tentera)."""
    return 440, 420, ('<g fill="#6b4a36" class="ol">'
                      '<path d="M70,200 Q80,140 170,140 L300,140 Q340,90 360,40 L410,60 Q420,90 390,110 L370,170 Q360,230 320,250 L110,250 Q60,250 70,200 Z"/></g>'
                      + "".join(f'<line x1="{x}" y1="246" x2="{x + d}" y2="410" class="ln" stroke="#4a3224"/>' for x, d in ((110, -10), (150, 10), (290, -10), (320, 10)))
                      + '<path d="M70,200 Q20,220 30,290" stroke="#3b2a1a" stroke-width="14" fill="none" stroke-linecap="round"/>'
                      f'<rect x="190" y="40" width="70" height="110" rx="30" fill="#2b2a33" class="ol2"/><circle cx="225" cy="24" r="30" fill="{SKIN}" class="ol2"/>'
                      '<path d="M190,10 Q225,-18 260,10 L260,20 Q225,6 190,20 Z" fill="#141414"/>')


def svg_rocks():
    """Harrah: field of black volcanic rocks."""
    rk = [(20, 250, 120, 80), (110, 250, 150, 120), (230, 250, 110, 70), (300, 250, 140, 100), (60, 250, 80, 50), (400, 250, 100, 60)]
    g = "".join(f'<path d="M{x},{y} Q{x + 6},{y - h * .7:.0f} {x + w * .35:.0f},{y - h} Q{x + w * .7:.0f},{y - h * 1.05:.0f} {x + w - 6},{y - h * .5:.0f} L{x + w},{y} Z" fill="#232427" class="ol2"/>'
                f'<path d="M{x + w * .3:.0f},{y - h * .8:.0f} Q{x + w * .5:.0f},{y - h * .92:.0f} {x + w * .7:.0f},{y - h * .7:.0f}" stroke="#4a4c52" stroke-width="5" fill="none"/>'
                for x, y, w, h in rk)
    return 500, 250, g


def svg_kaabah():
    """Kaabah: black cube with the gold band (kiswah), no people."""
    return 340, 340, ('<path d="M40,90 L200,40 L320,80 L320,320 L200,340 L40,300 Z" fill="#141414" class="ol"/>'
                      '<path d="M200,40 L200,340" stroke="#2c2c2c" stroke-width="5"/>'
                      f'<path d="M40,130 L200,86 L320,122 L320,150 L200,116 L40,160 Z" fill="{GOLD}"/>'
                      f'<rect x="232" y="210" width="44" height="80" rx="4" fill="{GOLD}" opacity=".9"/>')


def svg_manjaniq():
    """Manjaniq (trebuchet): A-frame, long throwing arm, counterweight, sling stone."""
    return 460, 420, ('<path d="M120,410 L230,150 L340,410" stroke="#8a5a2e" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                      '<rect x="60" y="396" width="340" height="22" rx="8" fill="#6b4a2a" class="ol2"/>'
                      '<g class="arm"><line x1="80" y1="250" x2="420" y2="70" stroke="#a06a36" stroke-width="20" stroke-linecap="round"/>'
                      '<rect x="40" y="230" width="90" height="90" rx="10" fill="#4a3224" class="ol2"/>'
                      '<line x1="420" y1="70" x2="440" y2="150" stroke="#cfc6b0" stroke-width="5"/><circle cx="440" cy="160" r="22" fill="#3b3b40" class="ol2"/></g>'
                      '<circle cx="230" cy="160" r="14" fill="#cfc6b0"/>'
                      '<circle cx="120" cy="410" r="0"/>')


def svg_boulder():
    return 160, 140, '<path d="M20,90 Q10,30 70,14 Q140,0 150,70 Q156,130 80,136 Q24,136 20,90 Z" fill="#3b3b40" class="ol2"/>'


def svg_dim():
    """A light going out: used for the climax instead of any depiction."""
    return 300, 360, ('<defs><radialGradient id="dg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3c8"/>'
                      '<stop offset=".35" stop-color="#f3cd6a" stop-opacity=".85"/><stop offset="1" stop-color="#f3cd6a" stop-opacity="0"/></radialGradient></defs>'
                      '<circle cx="150" cy="170" r="150" fill="url(#dg)" class="glow"/>'
                      '<circle cx="150" cy="170" r="46" fill="#fff6dc" class="core"/>')


KINDS = {"house": svg_house, "mushaf": svg_mushaf, "fire": svg_fire, "letter": svg_letter, "camel": svg_camel,
         "calendar": svg_calendar, "nowater": svg_nowater, "coins": svg_coins, "light": svg_light, "glyph": svg_glyph,
         "crack": svg_crack, "mosque": svg_mosque, "swords": svg_swords, "heart": svg_heart, "phone": svg_phone, "drop": svg_drop, "moon": svg_moon, "icons": svg_icons,
         "ship": svg_ship, "walls": svg_walls, "crown": svg_crown, "logs": svg_logs, "nail": svg_nail, "island": svg_island,
         "eye": svg_eye, "tent": svg_tent, "sun": svg_sun, "flag": svg_flag,
         "cup": svg_cup, "chains": svg_chains, "spear": svg_spear, "letters": svg_letters, "palm": svg_palm, "horse": svg_horse, "dim": svg_dim,
         "rocks": svg_rocks, "kaabah": svg_kaabah, "manjaniq": svg_manjaniq, "boulder": svg_boulder}

CSS = f"""
    .it {{ position: absolute; transform-origin: 50% 100%; }}
    .it svg {{ display: block; overflow: visible; }}
    .ln {{ stroke: {LINE}; stroke-width: 11; stroke-linecap: round; }}
    .hand {{ fill: {SKIN}; stroke: {LINE}; stroke-width: 5; }}
    .ol {{ stroke: {LINE}; stroke-width: 7; }}
    .ol2 {{ stroke: {LINE}; stroke-width: 4; }}
    .calnum {{ font: 800 130px/1 Poppins, sans-serif; fill: {INK}; }}
    .calunit {{ font: 800 34px/1 Poppins, sans-serif; fill: {RED}; letter-spacing: .12em; }}
    .coin {{ font: 800 64px/1 Poppins, sans-serif; fill: #6b4a14; }}
    .iclab {{ font: 600 28px/1 Poppins, sans-serif; fill: #efe2c4; }}
    .tag {{ position: absolute; transform: translateX(-50%); white-space: nowrap; padding: 8px 18px 7px; border-radius: 10px;
            font: 800 28px/1 Poppins, sans-serif; letter-spacing: .06em; text-transform: uppercase; }}
    .tag.solid {{ background: #f4ead2; color: {INK}; }}
    .tag.line {{ border: 3px dashed {GOLD}; color: {GOLD}; background: rgba(15,42,32,.6); }}
    .tag.red {{ border: 4px solid {RED}; color: #ffb29e; background: rgba(30,6,3,.85); transform: translateX(-50%) rotate(-6deg); font-size: 34px; }}
    .bubble {{ position: absolute; transform: translateX(-50%); max-width: 520px; padding: 22px 28px; border-radius: 26px; background: #f4ead2; color: {INK};
               font: 800 36px/1.2 Poppins, sans-serif; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,.3); }}
    .bubble::after {{ content: ""; position: absolute; left: var(--tail, 30%); bottom: -22px; border: 14px solid transparent; border-top: 18px solid #f4ead2; }}
    .bubble b {{ color: {RED}; }}
    .card {{ position: absolute; transform: translateX(-50%); padding: 26px 30px; border-radius: 22px; border: 3px solid {GOLD};
             background: rgba(10,30,22,.85); color: #f4ead2; text-align: center; }}
    .card .h {{ font: 800 30px/1.2 Poppins, sans-serif; color: {GOLD}; letter-spacing: .06em; text-transform: uppercase; }}
    .card .b {{ font: 600 38px/1.25 Poppins, sans-serif; margin-top: 10px; }}
    .card .b em {{ font-style: normal; color: {GOLD}; font-weight: 800; }}
    .cover {{ position: absolute; transform: translateX(-50%); border-radius: 8px; overflow: hidden; box-shadow: 0 30px 70px rgba(0,0,0,.55), 0 0 0 4px #f4ead2; }}
    .cover img {{ display: block; width: 100%; height: 100%; object-fit: cover; }}
    .split {{ position: absolute; left: 150px; right: 150px; display: flex; gap: 16px; }}
    .split > div {{ flex: 1; height: 230px; border-radius: 22px; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
    .split .a {{ background: {GOLD}; color: {INK}; transform-origin: 0 50%; }}
    .split .b {{ background: #8e2f1e; color: #fbe3d6; transform-origin: 100% 50%; }}
    .split b {{ font: 800 96px/1 Poppins, sans-serif; }}
    .split span {{ font: 800 24px/1.2 Poppins, sans-serif; letter-spacing: .06em; text-align: center; padding: 0 14px; text-transform: uppercase; margin-top: 8px; }}
    .mapb {{ position: absolute; left: 130px; right: 130px; border-radius: 30px; border: 2px solid rgba(217,165,63,.5); background: rgba(8,24,18,.45); }}
    .mlnk {{ fill: none; stroke: {GOLD}; stroke-width: 6; stroke-linecap: round; }}
    .mnode {{ position: absolute; width: 0; height: 0; }}
    .mnode i {{ position: absolute; left: -16px; top: -16px; width: 32px; height: 32px; border-radius: 50%; background: {GOLD}; border: 6px solid {INK}; box-shadow: 0 0 0 3px {GOLD}; }}
    .mnode.o i {{ background: {RED}; box-shadow: 0 0 0 3px {RED}; }}
    .mnode.t i {{ background: #f4ead2; box-shadow: 0 0 0 3px #f4ead2; width: 44px; height: 44px; left: -22px; top: -22px; }}
    .mnode span {{ position: absolute; left: -140px; width: 280px; top: 28px; text-align: center; font: 800 34px/1.1 Poppins, sans-serif; color: #f4ead2; }}
    .mnode.t span {{ color: {GOLD}; font-size: 42px; }}
    .cta {{ position: absolute; left: 160px; right: 160px; padding: 30px; border-radius: 28px; border: 4px solid {GOLD}; background: rgba(10,30,22,.85); }}
    .cta .row {{ display: flex; align-items: center; gap: 22px; }}
    .cta .av {{ width: 96px; height: 96px; border-radius: 50%; border: 4px solid {GOLD}; display: flex; align-items: center; justify-content: center;
                font: 800 36px/1 Poppins, sans-serif; color: {GOLD}; background: {INK}; }}
    .cta .nm {{ font: 800 40px/1.1 Poppins, sans-serif; color: #f4ead2; }}
    .cta .sm {{ font: 600 28px/1.2 Poppins, sans-serif; color: #b9c9bd; margin-top: 6px; }}
    .cta .btn {{ margin-top: 26px; padding: 22px; border-radius: 999px; background: #f2c230; color: #2a1d00; text-align: center;
                 font: 800 38px/1 Poppins, sans-serif; letter-spacing: .04em; }}
"""


def make(E, T, fr, scene, esc, total):
    out = {}

    def rel(x, a):
        return fr(max(0.0, T(x) - a))

    for P in E.get("panels", []):
        cid = P["id"]
        a, b = T(P["in"]), T(P["out"])
        d = fr(b - a)
        body, js = [], []
        for n, it in enumerate(P["items"]):
            iid = f"{cid}-{n}"
            t = it["t"]
            x = it.get("x", 540)
            y = it.get("y", GROUND)
            s = it.get("s", 1.0)
            at = rel(it.get("at", 0.0), a) if it.get("at") is not None else 0.0
            pop = True
            if t == "person":
                w, h, inner = person(it.get("kind", "man"), it.get("body"), tuple([it.get("face", "smile")] + [f for _, f in it.get("faces", [])]),
                                     arm=it.get("arm", "up"))
                flip = ' transform="translate(300,0) scale(-1,1)"' if it.get("flip") else ""
                html = f'<div id="{iid}" class="it" style="left:{x - w * s / 2:.0f}px; top:{y - h * s:.0f}px; width:{w * s:.0f}px; height:{h * s:.0f}px"><svg viewBox="0 0 {w} {h}" width="{w * s:.0f}" height="{h * s:.0f}"><g{flip}>{inner}</g></svg></div>'
                if it.get("label"):
                    html += f'<div id="{iid}-lab" class="tag solid" style="left:{x}px; top:{y - h * s - 56:.0f}px">{esc(it["label"])}</div>'
                    js.append(f'    tl.fromTo("#{iid}-lab", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, {fr(at + 0.15)});')
                for k, (fc, f) in enumerate(it.get("faces", [])):
                    tf = rel(fc, a)
                    js.append(f'    tl.set("#{iid} .face", {{opacity: 0}}, {tf});')
                    js.append(f'    tl.set("#{iid} .fi{k + 1}", {{opacity: 1}}, {tf});')
                if it.get("wave"):
                    js.append(f'    tl.fromTo("#{iid} .arm", {{rotation: 0}}, {{rotation: -10, svgOrigin: "208 300", duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(d / 0.45) - 1)}}}, {fr(at + 0.3)});')
                body.append(html)
            elif t in KINDS:
                args = {k2: it[k2] for k2 in ("text", "num", "unit", "ch", "color", "size") if k2 in it}
                w, h, inner = KINDS[t](**args)
                body.append(f'<div id="{iid}" class="it" style="left:{x - w * s / 2:.0f}px; top:{y - h * s:.0f}px; width:{w * s:.0f}px; height:{h * s:.0f}px"><svg viewBox="0 0 {w} {h}" width="{w * s:.0f}" height="{h * s:.0f}">{inner}</svg></div>')
                if it.get("label"):
                    ly = y - h * s - 60 if it.get("labelAbove") else y + 18
                    body.append(f'<div id="{iid}-lab" class="tag {it.get("labelStyle", "line")}" style="left:{x}px; top:{ly:.0f}px">{esc(it["label"])}</div>')
                    js.append(f'    tl.fromTo("#{iid}-lab", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, {fr(at + 0.15)});')
                if t == "light":
                    js.append(f'    tl.fromTo("#{iid} .pulse", {{scale: 0.9, transformOrigin: "50% 50%"}}, {{scale: 1.08, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(d / 1.1))}}}, {at});')
                if t == "dim" and it.get("fadeAt") is not None:
                    tf = rel(it["fadeAt"], a)
                    js.append(f'    tl.to("#{iid} .glow", {{opacity: 0.08, scale: 0.6, transformOrigin: "50% 50%", duration: 1.6, ease: "power2.in"}}, {tf});')
                    js.append(f'    tl.to("#{iid} .core", {{opacity: 0, duration: 1.2, ease: "power2.in"}}, {fr(tf + 0.5)});')
                if it.get("fly"):  # thrown stone: arcs in from the manjaniq on the left, spinning
                    pop = False
                    js.append(f'    tl.fromTo("#{iid}", {{opacity: 0, x: -360, y: 260, rotation: -200}}, {{opacity: 1, x: 0, y: 0, rotation: 0, duration: 0.9, ease: "power1.out"}}, {at});')
                    js.append(f'    tl.to("#{iid}", {{x: 160, y: 330, scale: 0.6, duration: 0.6, ease: "power2.in"}}, {fr(at + 0.9)});')
                    js.append(f'    tl.to("#{iid}", {{opacity: 0, duration: 0.15}}, {fr(at + 1.45)});')
                if t == "fire":
                    js.append(f'    tl.fromTo("#{iid} svg", {{scaleY: 0.92, transformOrigin: "50% 100%"}}, {{scaleY: 1.06, duration: 0.22, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(d / 0.22))}}}, {at});')
                if t == "icons":
                    pop = False
                    for k in range(4):
                        js.append(f'    tl.fromTo("#{iid} #ICN{k}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)"}}, {fr(at + k * 0.18)});')
            elif t == "tag":
                body.append(f'<div id="{iid}" class="tag {it.get("style", "line")}" style="left:{x}px; top:{y}px">{esc(it["text"])}</div>')
            elif t == "bubble":
                txt = esc(it["text"]).replace("[", "<b>").replace("]", "</b>")
                body.append(f'<div id="{iid}" class="bubble" style="left:{x}px; top:{y}px; width:{it.get("w", 460)}px; --tail:{it.get("tail", "30%")}">{txt}</div>')
            elif t == "card":
                bb = esc(it["body"]).replace("[", "<em>").replace("]", "</em>")
                body.append(f'<div id="{iid}" class="card" style="left:{x}px; top:{y}px; width:{it.get("w", 700)}px"><div class="h">{esc(it.get("head", ""))}</div><div class="b">{bb}</div></div>')
            elif t == "cover":
                hh = it.get("h", 520)
                body.append(f'<div id="{iid}" class="cover" style="left:{x}px; top:{y - hh}px; height:{hh}px; aspect-ratio: {it.get("ar", "941 / 1453")}"><img src="{it["image"]}" alt=""></div>')
                js.append(f'    tl.fromTo("#{iid} img", {{scale: 1.0}}, {{scale: 1.06, duration: {fr(d - at)}, ease: "none"}}, {at});')
            elif t == "split":
                L, R = it["left"], it["right"]
                body.append(f'<div class="split" style="top:{y}px"><div id="{iid}-a" class="a"><b>{esc(L["n"])}</b><span>{esc(L["t"])}</span></div>'
                            f'<div id="{iid}-b" class="b"><b>{esc(R["n"])}</b><span>{esc(R["t"])}</span></div></div>')
                js.append(f'    tl.fromTo("#{iid}-a", {{scaleX: 0, opacity: 0}}, {{scaleX: 1, opacity: 1, duration: 0.5, ease: "expo.out"}}, {rel(L["at"], a)});')
                js.append(f'    tl.fromTo("#{iid}-b", {{scaleX: 0, opacity: 0}}, {{scaleX: 1, opacity: 1, duration: 0.5, ease: "expo.out"}}, {rel(R["at"], a)});')
                pop = False
            elif t == "map":
                nodes = {nd["id"]: nd for nd in it["nodes"]}
                top, hgt = it.get("top", 560), it.get("h", 640)
                paths = []
                for k, L in enumerate(it["links"]):
                    p, q = nodes[L["from"]], nodes[L["to"]]
                    mx, my = (p["x"] + q["x"]) / 2, (p["y"] + q["y"]) / 2 - 70
                    paths.append(f'<path id="{iid}-k{k}" class="mlnk" d="M{p["x"]},{p["y"]} Q{mx},{my} {q["x"]},{q["y"]}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
                    js.append(f'    tl.fromTo("#{iid}-k{k}", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.7, ease: "power2.inOut"}}, {rel(L["at"], a)});')
                nh = []
                for nd in it["nodes"]:
                    nid = f'{iid}-n{nd["id"]}'
                    nh.append(f'<div id="{nid}" class="mnode {nd.get("k", "")}" style="left:{nd["x"]}px; top:{nd["y"]}px"><i></i><span>{esc(nd["label"])}</span></div>')
                    tn = rel(nd["at"], a)
                    js.append(f'    tl.fromTo("#{nid} i", {{scale: 0}}, {{scale: 1, duration: 0.4, ease: "back.out(2.2)"}}, {tn});')
                    js.append(f'    tl.fromTo("#{nid} span", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.3, ease: "expo.out"}}, {fr(tn + 0.06)});')
                body.append(f'<div id="{iid}" class="mapb" style="top:{top}px; height:{hgt}px"></div>'
                            f'<svg class="it" style="left:0; top:0" viewBox="0 0 1080 1920" width="1080" height="1920">{"".join(paths)}</svg>{"".join(nh)}')
                js.append(f'    tl.fromTo("#{iid}", {{opacity: 0, scale: 0.96}}, {{opacity: 1, scale: 1, duration: 0.5, ease: "expo.out"}}, {at});')
                pop = False
            elif t == "cta":
                body.append(f'<div id="{iid}" class="cta" style="top:{y}px"><div class="row"><div class="av">SS</div><div><div class="nm">{esc(it["name"])}</div>'
                            f'<div class="sm">{esc(it.get("sub", ""))}</div></div></div><div id="{iid}-btn" class="btn">{esc(it["button"])}</div></div>')
                if it.get("pulseAt") is not None:
                    tp = rel(it["pulseAt"], a)
                    js.append(f'    tl.to("#{iid}-btn", {{scale: 1.08, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 3}}, {tp});')
            else:
                raise SystemExit(f"unknown item {t}")
            if pop and not it.get("still"):
                js.append(f'    tl.fromTo("#{iid}", {{opacity: 0, y: 40, scale: 0.85}}, {{opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.7)"}}, {at});')
            if it.get("outAt") is not None:
                to = rel(it["outAt"], a)
                js.append(f'    tl.to(["#{iid}", "#{iid}-lab"], {{opacity: 0, duration: 0.25, ease: "power2.in"}}, {to});')
            if it.get("shake") is not None:
                tsh = rel(it["shake"], a)
                # shake on margin-left, not x: tweening x wipes the tag's translateX(-50%) centring
                js.append(f'    tl.fromTo("#{iid}", {{marginLeft: -8}}, {{marginLeft: 8, duration: 0.06, yoyo: true, repeat: 5, ease: "none"}}, {tsh});')
                js.append(f'    tl.set("#{iid}", {{marginLeft: 0}}, {fr(tsh + 0.4)});')
        html = f'    <div id="{cid}-wrap" class="pw">\n' + "\n".join("      " + h for h in body) + "\n    </div>"
        js.append(f'    tl.to("#{cid}-wrap", {{opacity: 0, duration: 0.2, ease: "power2.in"}}, {fr(d - 0.2)});')
        out[cid] = (a, d, scene(cid, CSS + "\n    .pw { position: absolute; inset: 0; }\n", html, "\n".join(js), d))

    # ------------------------------------------------ board: background, frame, pill, ground, watermark
    F = E.get("frame", {})
    bg_body = f"""    <div class="board"></div>
    <div class="frame"></div>
    <div id="pill" class="pill" style="{F.get("pillStyle", "")}">{"<br>".join(esc(x) for x in F.get("pill", "").split("|"))}</div>
    <div class="ground"></div>"""
    BT = F.get("bigTitle")
    bjs = ['    tl.fromTo("#pill", {opacity: 0, y: -20}, {opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}, 0.05);']
    if BT:
        lines = "".join(f'<div class="bt-l">{x}</div>' for x in BT["lines"])
        bg_body += f"""
    <div id="bigtitle" class="bt"><div class="bt-k">{esc(BT.get("kicker", ""))}</div>{lines}<div class="bt-s">{esc(BT.get("sub", ""))}</div></div>"""
        u = BT.get("until", 2.0)
        bjs = [f'    tl.set("#pill", {{opacity: 0}}, 0);',
               f'    tl.fromTo("#bigtitle .bt-l", {{scale: 1.0}}, {{scale: 1.04, duration: {u}, ease: "none"}}, 0);',
               f'    tl.to("#bigtitle", {{y: -170, scale: 0.42, opacity: 0, duration: 0.45, ease: "power3.in"}}, {u});',
               f'    tl.fromTo("#pill", {{opacity: 0, scale: 1.3}}, {{opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)"}}, {u + 0.3});']
    bg_css = f"""
    .board {{ position: absolute; inset: 0; background: radial-gradient(110% 70% at 50% 40%, #1d4a38 0%, #143728 55%, #0b2219 100%); }}
    .frame {{ position: absolute; left: 44px; right: 44px; top: 44px; bottom: 44px; border: 2px solid rgba(217,165,63,.55); border-radius: 8px; }}
    .frame::after {{ content: ""; position: absolute; inset: 10px; border: 1px solid rgba(217,165,63,.22); border-radius: 4px; }}
    .pill {{ position: absolute; left: 50%; top: var(--pill-top, 238px); transform: translateX(-50%); white-space: nowrap; padding: 15px 38px 14px; border-radius: var(--pill-r, 999px);
             background: linear-gradient(180deg, #dcae4c, #b8862c); color: #20160a; font: 800 30px/1 Poppins, sans-serif; letter-spacing: .05em; text-transform: uppercase; text-align: center; line-height: 1.3;
             box-shadow: 0 6px 20px rgba(0,0,0,.3); }}
    .ground {{ position: absolute; left: 120px; right: 120px; top: {GROUND}px; height: 3px; background: rgba(160,200,180,.22); border-radius: 2px; }}
"""
    bg_css += """
    .bt { position: absolute; left: 60px; right: 60px; top: 250px; text-align: center; transform-origin: 50% 0%; }
    .bt-k { display: inline-block; padding: 12px 30px; border-radius: 999px; background: linear-gradient(180deg, #dcae4c, #b8862c); color: #20160a;
            font: 800 32px/1 Poppins, sans-serif; letter-spacing: .08em; text-transform: uppercase; margin-bottom: 18px; }
    .bt-l { font: 800 150px/0.98 Poppins, sans-serif; color: #f4ead2; text-transform: uppercase; letter-spacing: -.02em;
            text-shadow: 0 10px 0 rgba(0,0,0,.25), 0 18px 40px rgba(0,0,0,.45); transform-origin: 50% 50%; }
    .bt-l em { font-style: normal; color: #e2ad45; }
    .bt-s { margin-top: 18px; font: 800 58px/1.05 Poppins, sans-serif; color: #e2ad45; text-transform: uppercase; letter-spacing: .01em;
            text-shadow: 0 6px 24px rgba(0,0,0,.45); }
"""
    out["bg"] = (0, total, scene("bg", bg_css, bg_body, "\n".join(bjs), total))
    wm_body = f'    <div id="wm" class="wm"><span class="mk">SS</span><span class="nm">{esc(F.get("watermark", "SYAFIQ STUDIO"))}</span></div>'
    wm_css = """
    .wm { position: absolute; left: 0; right: 0; top: 1420px; display: flex; justify-content: center; align-items: center; gap: 14px; opacity: .8; }
    .wm .mk { width: 54px; height: 54px; border-radius: 14px; border: 3px solid #d9a53f; display: flex; align-items: center; justify-content: center;
              font: 800 24px/1 Poppins, sans-serif; color: #d9a53f; }
    .wm .nm { font: 800 28px/1 Poppins, sans-serif; letter-spacing: .28em; color: rgba(244,234,210,.8); }
"""
    out["wm"] = (0, total, scene("wm", wm_css, wm_body, "", total))
    return out
