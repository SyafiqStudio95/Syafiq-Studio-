# Madrasah Uthmaniyah Smart Tahfiz — cinematic (Panitia Media 2026)

9:16, 1080x1920, 30 fps, 57.6 s. Voice over: ElevenLabs "Zulfikar – Expressive Narrator" (from the Drive folder), starts at 5.0 s.
Built with the Syafiq Studio cinematic toolkit (toolkit/cinematic, ffmpeg): `python3 tools/build.py preview` / `python3 tools/build.py final` (writes master.mp4 and madrasah-cinematic-tiktok.mp4), `python3 tools/thumbnail.py`.
Source files are in the Drive folder; copy them to assets/video (open, assembly, teachers, podium-wide, podium-close, logo) and assets/audio/vo.mp3.

| T | dur | source | in | VO line |
|---|---|---|---|---|
| 0.0 | 9.0 | open (VID_20261119_085405) | 0.0 | credit title, then "Orang nampak aku hanya membaca…" |
| 9.0 | 5.8 | open | 9.0 | "…hampir mengalah" |
| 14.8 | 3.3 | assembly (…879) | 0.0 | Di sini, kami datang dengan cerita yang berbeza |
| 18.1 | 2.9 | assembly | 5.5 | Ada yang laju, ada yang perlahan |
| 21.0 | 4.0 | teachers (…731) | 7.5 | Tapi setiap seorang sedang berjuang |
| 25.0 | 1.9 | open | 25.0 | Dan ketika semangat mula pudar |
| 26.9 | 2.2 | podium-wide (…842), 2.39:1 band | 0.0 | ada suara yang mengingatkan kami |
| 29.1 | 1.9 | podium-close (…172), 2.39:1 band | 0.4 | kenapa kami bermula |
| 31.0 | 6.4 | open | 19.0 | Tahfiz bukan sekadar menghafaz… bangun semula |
| 37.4 | 3.9 | assembly | 10.0 | Perjalanan ini panjang, tapi kami tidak sendiri |
| 41.3 | 4.7 | teachers | 0.0 | Terima kasih kerana mendoakan kami… |
| 46.0 | 10+1.6 | logo (Threads_weaving…) | 0.0 | …Bersama membina generasi Qurani. Terima kasih. |

Grade: `tools/make_film_lut.py` → grading/film.cube (lime uniforms to emerald, teal shadows / amber highlights,
lifted blacks, soft highlight roll-off), vignette, film grain; logo keeps its own colours.
Audio: the boy's recitation from the opening scene is the bed (full under the title, ~-13 dB under the VO, fades by 36 s),
light ambient on other shots, the logo's own sound at the end; -14 LUFS.
SVID_20261118_133844_1.mp4 not used: it is a screen recording with camera UI and grid lines over the picture.
