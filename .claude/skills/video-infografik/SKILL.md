---
name: video-infografik
description: Turn a voice-over video (usually a Lembaga Zakat Selangor "Agihan" clip on Google Drive) into a MUST animated infographic in the house style - cream paper, navy/green/red cards, mono labels, red underlined caption keywords, the Pengetua cartoon as presenter, MUST logo header, MUST logo reveal and Penolong Amil end card - plus thumbnail, TikTok caption and 5 hashtags. Use when the user shares a Drive video and says "buatkan video animasi seperti ini", "macam video riqab / zakat ada mana", "gaya infografik MUST", or asks for a zakat explainer for MUST.
---

# Video infografik MUST (Syafiq Studio house style)

Reference projects: `zakat-ada-mana/` (Dec 2026, newest, start here) and `zakat-riqab/` (on branch
`ccr-b11f2a67-703co8`). Reply to the user in Bahasa Melayu.

## What the user expects

- The **source video's audio only** (its voice-over) re-told as a new animation. Never reuse its footage or branding.
- Same look every time (below). Pengetua MUST at the bottom, nodding on each phrase.
- Ending: 6 s MUST logo weave (`assets/video/logo_reveal.mp4`) then 8 s end card: logo, "Madrasah
  Uthmaniyah Smart Tahfiz (MUST)", 2.5% sahaja badge, "Penolong Amil Bertauliah · Dilantik rasmi oleh
  Lembaga Zakat Selangor", Ustaz Abdul Baith 011-1521 3259, Ustaz Firas 011-2069 3250,
  mutahfiz@gmail.com, "Jom sucikan harta, suburkan pahala!".
- Deliverables, in order: preview artifact link → MP4 (sent with SendUserFile) → when asked: thumbnail
  (1080×1920 JPG) + caption + exactly 5 hashtags, always including **#BersamaMembinaGenerasiQurani**.
- Logo: `assets/images/logo.png` is the school's clean transparent logo (from the user, Dec 2026). Keep it.

## Pipeline

1. `toolkit/new_infografik.sh <name> <drive file link> <scratch dir>`: copies `zakat-ada-mana/` (tools,
   fonts, logo, Pengetua, SFX, logo reveal, preview runtime), downloads the video, writes
   `transcript/words.txt`, `transcript/pauses.txt`, `transcript/speech_end`, cuts `assets/audio/vo.mp3`
   and contact sheets `.media/source-sheet-*.jpg`. If the curl download is not a video, the file is
   private: use the Google Drive connector (`download_file_content`) or ask the user to share it.
2. Read the contact sheets: they hold the figures on screen (RM amounts, counts, year, source line)
   that the voice-over may not say. Use them as on-screen data; say so to the user.
3. Rewrite `<name>/tools/make_index.py` (only these parts; keep CSS, header, host, reveal, end card):
   - `VO_END` = speech_end + ~0.5; `REVEAL = (VO_END, 6.0)`; `END = (VO_END + 6, 8.0)`.
   - `CAPS`: one phrase per 1-2.5 s, start times on the **pauses** (word times drift 0.3-0.5 s early or
     late). `*kata*` = red underlined keyword, 1 per phrase. Any phrase under ~1.4 s with 3+ words:
     merge it with the next (the check warns `line_unread`).
   - `SCENES`: one per idea, 3-10 s, label in the header: `01 / 05 · RUMAH` style for a numbered
     list, otherwise one short word (`TERIMA KASIH`, `TUNAIKAN ZAKAT`).
   - Scene HTML and the timeline block per scene (see the building blocks below).
   - Wipes: `for t in (...)` at 2-3 big chapter changes plus `VO_END`.
   - Keep the last scene "Tunaikan zakat anda: Lembaga Zakat Selangor → MUST · Melalui sekolah anak kita".
4. `python3 tools/make_index.py && npx --yes hyperframes@0.9.96 check` (0 errors; known OK warnings:
   small label text, overlapping SFX, file size, end-card read time).
5. `npx --yes hyperframes@0.9.96 snapshot --at <one time late in each scene>` and **look** at the
   contact sheet. Also look at a time just after each scene starts: anything that should appear
   later must not be visible yet.
6. `tools/make_preview.sh`, edit `preview/index.html` (title, `claude:search`, lede, stats, notes,
   `CHAPTERS` = scene starts + names), publish `preview/` with `publish_files` (title
   `<Tajuk> · MUST Penolong Amil`, icon `video`). Give the link.
7. Render: `npx --yes hyperframes@0.9.96 render -o renders/<name>-must.mp4 --quiet` in the background
   (~4 min for 85 s), check one frame with ffmpeg, send with SendUserFile (`display: attach`).
8. Thumbnail: edit `thumbnail/thumb.html` (tag, 2-line title: dark word + red line, sub-line with a
   red underlined word, a row of 5 icon tiles or another motif from the video), screenshot with
   Playwright at 1080×1920 to `thumbnail/thumbnail-<name>-must.jpg`, look at it (titles must not wrap
   into the line below; shrink the red line or use `white-space:nowrap`).
9. `CAPTION.txt`: hook line, one emoji line per point with its figure, thanks line, the MUST amil
   paragraph and contacts (copy from `zakat-ada-mana/CAPTION.txt`), "Jom sucikan harta, suburkan
   pahala!", then 5 hashtags: `#ZakatSelangor` + 2 topic tags + `#MadrasahUthmaniyahSmartTahfiz
   #BersamaMembinaGenerasiQurani`. Show it in a code block in chat too.
10. Commit `<name>/` (renders, .media, .hyperframes are ignored; `git add -f assets/video/logo_reveal.mp4`)
    and push to the session branch. Add a line to `README.md`.

## The look (do not drift)

| Item | Value |
| --- | --- |
| Frame | 1080×1920, 30 fps, cream `#f4f1ea` with a soft white radial glow |
| Colours | ink `#1b2236`, navy `#1f2b4a`, green `#1f8a5b`, red `#d4553a`, gold `#d9a531`, line `#2a2f3d` |
| Type | Poppins 800 (titles, numbers, captions), Inter (body), JetBrains Mono uppercase (labels, chapter) |
| Header | logo 120 px + "MUST · Penolong Amil Bertauliah Zakat Selangor" + chapter label, rule under it |
| Scene area | `.scene` 783×640 scaled 1.2 at top 300; captions at top 1095 (54 px Poppins 800) |
| Presenter | `pengetua.png` bottom centre 720 px wide, rises in at 0, sways, 2.5% scale nod on every caption |
| Motion | `expo.out` entrances 0.45 s, `back.out(1.7)` pops, red full-screen wipe on chapter changes |
| Sound | VO + SFX only (whoosh on scene change, pop on reveals, impact-bass on big numbers, sparkle on payoffs). No music |

## Building blocks (CSS classes in make_index.py)

- `.lbl` (+ `.navy` `.green` `.red`): label card, `<small class="mono">` kicker + `<strong>` title. Opens most scenes.
- `.card` with `.bar` (navy header) and `.body` → `.big.n` counting number `RM<span id>0</span><span class="u"> juta</span>` + `.sub`.
- `.split`: icon `.hero` (line icon from `ICON`) beside a `.card`.
- `.row` / `.num` / `.item` (`.hot` red, `.on` green): numbered list; `.tl5` compact 5-row version with icons.
- `.flow` + `.box` + `.arrow`: A → B (e.g. Lembaga Zakat Selangor → MUST).
- `.stamp`: rotated outlined stamp for a punch line. `.dots`: 12 month squares. `.qs`/`.q`: "?" tiles that flip to icons.
- `.grid`/`.tile`: RM1j tiles for a total (riqab). `.brow`/`.track`/`.fill`: bars (riqab). `.chain`: chain links (riqab).
- Timeline helpers: `IN(sel, t, from, dur)` (hides the element at 0, so it only appears at t),
  `COUNT(id, to, decimals, t, dur)`, `sfx(t, file, vol)`. Anything animated with `tl.fromTo` outside
  `IN` must also get `tl.set(sel, {opacity:0}, 0)` or it shows from the start of its scene.
- Inline SVG icons inside another SVG need `width`/`height` attributes (`icon(k, "", 'width="200" height="200"')`).

## Gotchas met so far

- `faster-whisper` cannot open the mp4 directly here (PyAV error): pass a 16 kHz numpy array (vo_words.py does).
- The Drive file may be private; curl then returns HTML. Use the Drive connector instead.
- The logo reveal clip still shows the old logo weave; tell the user if they want it redone with the new logo.
