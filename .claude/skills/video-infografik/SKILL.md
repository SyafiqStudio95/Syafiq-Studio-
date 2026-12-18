---
name: video-infografik
description: Make a vertical 9:16 animated infographic video for MUST (Madrasah Uthmaniyah Smart Tahfiz, Penolong Amil Bertauliah Zakat Selangor) in the house style - cream paper, navy/green/red cards, mono labels, captions with red underlined keywords, the cartoon Pengetua as host, MUST header, logo-reveal + contact end card - over a voiceover (usually the original audio of a reference video from Google Drive). Use when the user shares a reference video and asks for "video infografik", "video animasi seperti ini", or "gaya MUST / Zakat Ada Mana".
---

# Video infografik (gaya MUST)

Reference projects: `pembangunan-asnaf/` (Dec 2026, "Tahun 1 ke Universiti") and the earlier
"Zakat Ada Mana" artifact. Reply to the user in Bahasa Melayu. Preview before render, always.

## Steps

1. **Reference video** (Drive file link): download with
   `curl -sSL -o <scratch>/ref.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
   Contact sheet: `ffmpeg -i ref.mp4 -vf "fps=1/2,scale=270:-1,tile=6x5" sheet.jpg` and read it for the
   scene list, numbers and the source line ("Sumber: ...").
2. **Topic = the video's title** unless the user says otherwise. Keep the figures exactly as the reference
   shows them and show its source line in the video. Never invent numbers.
3. **Voiceover**: transcribe the reference audio with word times (faster-whisper `medium`, `language="ms"`,
   `word_timestamps=True`; pass the audio as a numpy array - the installed `av` rejects file paths).
   Save to `<project>/transcript/words.json`. Whisper invents "Terima kasih kerana menonton" on trailing
   silence: cut the VO just after the last real word (`ffmpeg -t <end> -af afade=t=out...` → `assets/audio/vo.mp3`).
4. **Project**: `hyperframes init <name> --example blank --resolution portrait --non-interactive --skip-skills`,
   then copy from `pembangunan-asnaf/`: `assets/fonts/`, `assets/sfx/`, `assets/images/{logo,pengetua}.png`,
   `assets/video/logo_reveal.mp4`, `tools/style.css.html` (the shared CSS head) and `tools/build.py`.
5. **Edit `tools/build.py`** for the new script - it generates `index.html`:
   - `SC`: scenes (id, start, end, header chapter label) cut on sentence starts from words.json;
     `WIPES`: red wipe at the big section changes and at `VO_END`.
   - `SCENES`: one block per sentence group. Components: `.lbl` (navy/green/red/white) with mono `small`,
     `.split` = `.hero` icon + `.card` (`.bar` mono header, `.big.n` red number counted with `COUNT`),
     `.brow` bar rows, `.flow` boxes with `.arrow`, `.stamp` rotated tag, `.tl5 .row` lists, `.heart` tile row.
     Icons: stroke SVGs in `I` (viewBox 200, stroke 11).
   - `CAPS` + `CAP_WORDS`: caption phrases (`*keyword*` → red underline) and how many transcript words each
     spans. Print phrase vs words to check the alignment before building (Whisper splits "RM36" ",5").
   - `ANIM`: entrances timed a beat after the word is spoken; `SFX`: whoosh on scene change, pop on cards,
     impact on big numbers, sparkle on payoffs.
   - Outro (`OUTRO`) is the MUST logo reveal (6 s) + end card (8 s) with the contacts: keep as is.
6. `python3 tools/build.py && npx --yes hyperframes@0.9.96 check` until 0 errors (watch for the scene
   overlapping the captions at y≈1095 and rows overflowing 783 px), then
   `npx hyperframes snapshot --at <one time per scene>` and read the contact sheet.
7. **Preview**: `toolkit/preview.sh <name>`, fill `preview/index.html` (title, `claude:search` meta, notes,
   CHAPTERS = scene starts), test in Playwright, publish with `publish_files` using
   `<name>/preview-files.json` + `index.html`.
8. On approval: `toolkit/finish.sh <name> <output-name>`.
