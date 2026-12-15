---
name: cinematic-video
description: Syafiq Studio cinematic house style - turn Drive footage plus a voice over into a film-look vertical 9:16 video (teal-amber film LUT, slow push-ins, film grain, vignette, 2.39:1 bands, serif credit and subtitles, logo outro), with a preview before the final render, then thumbnail, caption and hashtags. Use when the user asks for a "video cinematic", "gaya filem", "colour grading macam filem", a voice-over/documentary-style piece for a school, madrasah or event, or says "guna gaya cinematic Syafiq Studio".
---

# Cinematic video (Syafiq Studio house style)

Proven on `madrasah-cinematic/` (Panitia Media 2026, Madrasah Uthmaniyah Smart Tahfiz, Dec 2026).
That project is the reference: read its `edit.json`, `EDIT.md`, `CAPTION.md`. Reply in Bahasa Melayu.
Built with ffmpeg + Python (PIL), not HyperFrames: faster and fully predictable for a VO-driven montage.

## The look (keep it unless the user asks otherwise)

| Part | Setting |
|---|---|
| Grade | `grading/film.cube` from `tools/make_film_lut.py`: greens -55% sat, hue toward teal, -14% value (lime uniforms -> emerald); sky -30% sat toward teal; skin +6%; film S-curve, lifted blacks 0.035, highlight roll-off 0.955; split tone teal shadows / amber highlights; overall sat x0.90. Per-shot `gamma` 1.04-1.06 for dark interiors. |
| Motion | slow push-in or pull-out on every shot (`zoom` 4-8%, alternate directions), done on a 2x canvas so it is smooth; fade in from black 1 s; dip to black before the logo; hold last frame 1.6 s and fade out. |
| Film texture | grain `noise=alls=7`, vignette PI/4.6; landscape shots as a 2.39:1 band on black (`frame: "scope"`), raised 150 px so subtitles sit under it. |
| Type | EB Garamond (serif) for credit + subtitles, Inter tracked caps for small labels, gold accent #D6BA78, soft shadow, bottom scrim under the credit, 0.18 s subtitle fades. |
| Edit | one shot per VO line, picture matches the words; the logo's reveal lands on the tagline; the opening scene the user names comes first with the credit over it. |
| Sound | VO from the user (ElevenLabs), natural sound of the opening scene as a bed (full under the credit, 0.22 under the VO), ambient 0.10-0.18, logo sound 0.55; -14 LUFS, true peak -1.5. No baked-in music for TikTok. |
| Format | 1080x1920, 30 fps. TikTok safe zone: credit at y 990-1225, subtitles centred at x 520, y 1180, max width 740. |

## Pipeline

1. Download: `python3 -I toolkit/fetch_drive.py <drive folder> <scratchpad>/src` (Drive hosts must be allowed).
   Single files: `https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t`.
2. `toolkit/cinematic/new_cinematic.sh <name>`; copy clips to `<name>/assets/video`, VO to `<name>/assets/audio`.
   Check orientation with ffprobe (`side_data rotation`: a 1920x1080 file with -90 is portrait).
3. Transcribe the VO with faster-whisper large-v3 (pass a numpy array, not a path: this PyAV rejects
   `metadata_errors`). Contact sheets of every clip (1 frame / 1-3 s). Skip screen recordings with camera UI.
4. Fill `edit.json` (template `toolkit/cinematic/edit.example.json`): sources, voiceover offset (~5 s after the
   credit), segments (dur sums to the VO + logo), title, subtitles in VO time (fix spelling), bed, thumbnail.
5. `cd <name> && python3 tools/build.py preview` -> send `renders/preview.mp4`; read a contact sheet of
   frames first (subtitle over a scope band? text in the safe zone?).
6. Only after the user approves: `python3 tools/build.py final` (~15-20 min on 4 CPUs; run in the background)
   -> `renders/master.mp4` (~800 MB) and `renders/<name>-tiktok.mp4` (~100 MB). Send the TikTok file.
7. `python3 tools/thumbnail.py` -> `renders/thumbnail.jpg`; write `CAPTION.md` (story caption from the VO,
   credit line, 5 hashtags). Commit the project (media is git-ignored).
