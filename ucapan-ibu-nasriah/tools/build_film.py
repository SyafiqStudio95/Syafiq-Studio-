#!/usr/bin/env python3
"""Build the 'Ucapan Ibu' film in the house style of 'Pesanan Ayah untuk Anas':
one cut A-roll (main.mp4, muted), cleaned voice (vo.mp3), ducked piano bed (music_mix.mp3),
title / name plate / keyword chips / checklist / closing card, word-lit captions.

    python3 tools/build_film.py            # reads film.json, writes assets + index.html
    python3 tools/build_film.py --html     # only rewrite index.html (no re-encode)
"""
import json, os, subprocess, sys, html
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(P)
F = json.load(open("film.json", encoding="utf8"))
SEGS = F["segments"]
FPS = 30
TAIL = F.get("tail", 4.0)  # closing card held over a frozen, blurred last frame

def run(*a):
    subprocess.run(list(a), check=True)

# ---- timeline mapping (source time -> film time)
offs, acc = [], 0.0
for s, e in SEGS:
    offs.append((s, e, acc)); acc += e - s
VO_DUR = round(acc, 3)
DUR = round(VO_DUR + TAIL, 3)

def m(t):
    for s, e, o in offs:
        if s - 0.05 <= t <= e + 0.05:
            return round(o + min(max(t, s), e) - s, 3)
    return None

def media():
    os.makedirs("assets/audio", exist_ok=True)
    src = "assets/video/c1.mp4"
    g = F.get("grade", "eq=contrast=1.05:saturation=1.08:gamma=0.98,unsharp=5:5:0.7")
    vparts, aparts, n = [], [], len(SEGS)
    for i, (s, e) in enumerate(SEGS):
        vparts.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}]")
        aparts.append(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={e-s-0.012:.3f}:d=0.012[a{i}]")
    fc = ";".join(vparts + aparts) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc];" \
        + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[ac];" \
        + f"[vc]{g},tpad=stop_mode=clone:stop_duration={TAIL},format=yuv420p[vo];" \
        + "[ac]highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5:LRA=9[ao]"
    run("ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[vo]", "-an", "-c:v", "libx264", "-preset", "medium",
        "-crf", "18", "-g", "30", "-r", str(FPS), "assets/video/main.mp4",
        "-map", "[ao]", "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "44100", "assets/audio/vo.mp3")
    run("python3", "tools/make_music.py", str(DUR), "assets/audio/music.wav")
    # duck the bed under the voice, lift it for the closing card
    up = VO_DUR
    run("ffmpeg", "-v", "error", "-y", "-i", "assets/audio/music.wav", "-i", "assets/audio/vo.mp3", "-filter_complex",
        f"[0:a]volume='if(lt(t,{up}),0.16,0.16+0.5*min(1,(t-{up})/0.8))':eval=frame[mu];"
        f"[1:a]apad[sc];[mu][sc]sidechaincompress=threshold=0.04:ratio=4:attack=30:release=500[o]",
        "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "160k", "assets/audio/music_mix.mp3")
    os.remove("assets/audio/music.wav")

# ---- HTML
CSS = open("tools/film.css", encoding="utf8").read()

def chars(s):
    return "".join(f'<span class="ch">{"&nbsp;" if c == " " else html.escape(c)}</span>' for c in s)

def build_html():
    cards, tl, auds = [], [], []
    A = lambda sel, t: tl.append(f'tl.fromTo("{sel} .a", {{opacity: 0, y: 24, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.6)", stagger: 0.12}}, {t+0.02:.3f});')
    sfx_n = [0]
    def sfx(f, t, d, v):
        auds.append(f'<audio id="sfx{sfx_n[0]:02d}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t:.3f}" data-duration="{d}" data-volume="{v}" data-track-index="{3 + sfx_n[0] % 3}"></audio>')
        sfx_n[0] += 1
    for c in F["cards"]:
        cid = "card-" + c["id"]
        if c["id"] == "end":
            t0, t1 = VO_DUR - 0.2, DUR - 0.3
        else:
            t0 = c["t0"] if c.get("film") else m(c["t0"])
            t1 = m(c["t1src"]) + 0.2 if "t1src" in c else (c["t1"] if c.get("film") else m(c["t1"]))
        k = c["kind"]
        if k == "title":
            body = f'''<div class="scrim low"></div>
  <div class="blk tt" style="top:{c.get("top", 900)}px">
    <div class="chip gold a">{c["chip"]}</div>
    <div class="name1 a">{c["line1"]}</div>
    <div class="name2">{chars(c["line2"])}</div>
    <div class="amp a">&amp;</div>
    <div class="name1 a">{c["line3"]}</div>
    <div class="name2 n2b">{chars(c["line4"])}</div>
  </div>'''
        elif k == "plate":
            body = f'''<div class="plate a" style="top:300px">
    <div class="pk">{c["k"]}</div>
    <div class="pt">{c["t"]}</div>
    <div class="ps">{c["s"]}</div>
  </div>'''
        elif k == "chip":
            body = f'<div class="blk" style="top:330px"><div class="chip big a">{c["text"]}</div></div>'
        elif k == "list":
            body = '<div class="list" style="top:300px">' + "".join(
                f'<div class="li" id="{cid}-li{i}"><span class="tick">&#10003;</span>{it["text"]}</div>' for i, it in enumerate(c["items"])) + "</div>"
        elif k == "end":
            body = f'''<div class="scrim full"></div>
  <div class="blk endb" style="top:420px">
    <div class="chip gold a">{c["chip"]}</div>
    <div class="pre a">{c["pre"]}</div>
    <div class="name1 big a">{c["big"]}</div>
    <div class="rule"></div>
    <div class="sub a">{c["sub"]}</div>
    <div class="from a">{c["from"]}</div>
    <div class="tiny a">{c.get("tiny", "")}</div>
  </div>'''
        cards.append(f'<div id="{cid}" class="card">\n  {body}\n</div>')
        tl.append(f'tl.set("#{cid}", {{opacity: 1}}, {t0:.3f});')
        if k == "title":
            tl.append(f'tl.fromTo("#{cid} .scrim", {{opacity: 0}}, {{opacity: 1, duration: 0.35}}, {t0:.3f});'); A("#" + cid, t0)
            tl.append(f'tl.fromTo("#{cid} .name2:not(.n2b) .ch", {{opacity: 0, y: 40, rotate: 8}}, {{opacity: 1, y: 0, rotate: 0, duration: 0.45, ease: "back.out(2)", stagger: 0.04}}, {t0+0.35:.3f});')
            tl.append(f'tl.fromTo("#{cid} .n2b .ch", {{opacity: 0, y: 40, rotate: 8}}, {{opacity: 1, y: 0, rotate: 0, duration: 0.45, ease: "back.out(2)", stagger: 0.04}}, {t0+1.2:.3f});')
            sfx("whoosh", max(0, t0 - 0.0), 0.57, 0.3); sfx("impact-bass-1", t0 + 0.2, 2.1, 0.35); sfx("sparkle", t0 + 0.6, 1.8, 0.16)
        elif k == "list":
            for i, it in enumerate(c["items"]):
                ti = m(it["t"])
                tl.append(f'tl.fromTo("#{cid}-li{i}", {{opacity: 0, x: -40}}, {{opacity: 1, x: 0, duration: 0.45, ease: "back.out(1.8)"}}, {ti:.3f});')
                tl.append(f'tl.fromTo("#{cid}-li{i} .tick", {{scale: 0}}, {{scale: 1, duration: 0.35, ease: "back.out(3)"}}, {ti+0.2:.3f});')
                sfx("pop", ti, 0.72, 0.28)
        elif k == "end":
            tl.append(f'tl.fromTo("#{cid} .scrim", {{opacity: 0}}, {{opacity: 1, duration: 0.5}}, {t0:.3f});'); A("#" + cid, t0); tl.append(f'tl.fromTo("#{cid} .rule", {{scaleX: 0}}, {{scaleX: 1, duration: 0.7, ease: "expo.out"}}, {t0+0.3:.3f});')
            tl.append(f'tl.to("#cam", {{filter: "brightness(0.8) blur(6px)", duration: 0.5}}, {t0-0.2:.3f});')
            sfx("whoosh", t0 - 0.2, 0.57, 0.3); sfx("impact-bass-2", t0, 1.1, 0.35); sfx("sparkle", t0 + 0.2, 1.8, 0.25)
        else:
            A("#" + cid, t0); sfx("pop", t0, 0.72, 0.25 if k == "plate" else 0.28)
        if c["id"] != "end":
            tl.append(f'tl.to("#{cid}", {{opacity: 0, duration: 0.3, ease: "power2.in"}}, {t1-0.3:.3f});')
    # captions
    caps = []
    for i, ln in enumerate(F["captions"]):
        ws = "".join(f'<span class="w{" em" if em else ""}">{html.escape(w)}</span> ' for w, t, em in ln["w"]).strip()
        caps.append(f'<div id="cap{i}" class="cap"><div class="line">{ws}</div></div>')
        t0 = m(ln["w"][0][1]); t1 = m(ln["end"])
        tl.append(f'tl.fromTo("#cap{i}", {{opacity: 0, y: 18, scale: 0.96}}, {{opacity: 1, y: 0, scale: 1, duration: 0.16, ease: "power2.out"}}, {t0:.3f});')
        for j, (w, t, em) in enumerate(ln["w"]):
            tw = m(t)
            tl.append(f'tl.fromTo("#cap{i} .w:nth-child({j+1})", {{opacity: 0.42}}, {{opacity: 1, duration: 0.08, ease: "none"}}, {tw:.3f});')
            tl.append(f'tl.fromTo("#cap{i} .w:nth-child({j+1})", {{scale: 1.14}}, {{scale: 1, duration: 0.28, ease: "back.out(2)"}}, {tw:.3f});')
        tl.append(f'tl.set("#cap{i}", {{opacity: 0}}, {t1:.3f});')
    head = [f'tl.fromTo("#cam", {{scale: 1.0}}, {{scale: 1.07, duration: {VO_DUR:.3f}, ease: "none"}}, 0);',
            'tl.fromTo("#fadein", {opacity: 1}, {opacity: 0, duration: 0.45, ease: "power1.out"}, 0);']
    tail = [f'tl.fromTo("#fadeout", {{opacity: 0}}, {{opacity: 1, duration: 0.7, ease: "power1.in"}}, {DUR-0.7:.3f});']
    doc = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/js/gsap.min.js"></script>
    <style>
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="30" data-width="1080" data-height="1920">
      <div id="cam"><video id="main" class="clip footage" src="assets/video/main.mp4" data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0" muted playsinline></video></div>
      {chr(10).join(cards)}
      {chr(10).join(caps)}
      <div id="fadein"></div>
      <div id="fadeout"></div>
      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="{VO_DUR}" data-media-start="0" data-volume="1" data-track-index="1"></audio>
      <audio id="music" class="clip" src="assets/audio/music_mix.mp3" data-start="0" data-duration="{DUR}" data-media-start="0" data-volume="1" data-track-index="2"></audio>
      {chr(10).join(auds)}
    </div>
    <script>
    window.__timelines = window.__timelines || {{}};
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + x for x in head + tl + tail).strip()}
    window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open("index.html", "w", encoding="utf8").write(doc)
    print(f"index.html: {DUR}s ({VO_DUR}s voice), {len(F['captions'])} captions, {len(F['cards'])} cards")

if "--html" not in sys.argv:
    media()
build_html()
