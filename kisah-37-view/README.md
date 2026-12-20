# 37 View · Kisah Aisyah (animasi kartun gaya anime)

Filem pendek menegak 9:16 (1080×1920, 30 fps, ±91 s). Animasi dilukis oleh Claude dalam SVG,
dan suara dijana dengan ElevenLabs.

## Suara (ElevenLabs, model eleven_v4)
| Watak | Suara |
| --- | --- |
| Aisyah | Aisyah – Expressive Conversational Malay Voice (`qAJVXEQ6QgjOQ25KuoU8`) |
| Narator | Shahrul – The Chill Story Narrator (`ycMmN8fmMkZtlu4oNgjs`) |
| Suami | Shahrul – Calm, Friendly (`G3mZ5fAxCu3ThFPWdD3D`) |

Muzik latar (eleven_music_v2_5, instrumental) dan bunyi notifikasi (eleven_text_to_sound_v3) juga daripada ElevenLabs.
SFX lain (whoosh, sparkle, pop, impact) dari Pixabay, sama seperti projek lain.

## Struktur
- `tools/timeline.json`: masa setiap baris suara, sari kata dan SFX (sumber tunggal)
- `anim/film.js`: watak, 6 adegan, sari kata. `window.renderFrame(t)` melukis saat t
- `anim/index.html?t=12`: lihat satu bingkai. Buka tanpa parameter untuk main bersama audio
- `tools/envelope.py`: kekuatan suara setiap bingkai untuk lip-sync → `anim/vo_env.js`
- `tools/mix.py`: campuran suara + muzik (ducking) + SFX → `out/mix.m4a`
- `assets/thumb-tutorial-claude.jpg`: thumbnail video tutorial (pinned) untuk kad penutup
- `tools/render.js`: tangkap setiap bingkai dengan Chromium → `out/video.mp4`

## Bina semula
```bash
python3 -I tools/envelope.py
python3 -I tools/mix.py
node tools/render.js out/video.mp4
ffmpeg -i out/video.mp4 -i out/mix.m4a -c:v copy -c:a copy -shortest out/37-view-kisah-aisyah.mp4
```
