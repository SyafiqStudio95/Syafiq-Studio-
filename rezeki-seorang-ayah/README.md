# Rezeki Seorang Ayah (animasi kartun gaya anime, versi sedih)

Filem pendek menegak 9:16 (1080×1920, 30 fps, 139 s), 12 babak ikut papan cerita
"Rezeki Seorang Ayah". Animasi dilukis oleh Claude dalam SVG, suara, muzik dan bunyi dijana dengan ElevenLabs.
Aliran kerja sama seperti `kisah-37-view` (branch `claude/ecstatic-cerf-khrrk4`).

## Suara (ElevenLabs, model eleven_v4)
| Watak | Suara |
| --- | --- |
| Narator | Aisyah – Expressive, Engaging and Clear (`qAJVXEQ6QgjOQ25KuoU8`) |
| Hafiz (ayah) | Shahrul – Calm Late Night Radio (`GX7zTvzswni3eLU2p10i`) |
| Cechwar (kawan) | Shahrul – Natural Podcast Host (`b8rQEOInWxNtdAoKJco6`) |
| Bos | Zain – Malay Newsroom Narrator (`1wuUVbmqPGK24IaC0QTh`) |
| Adam (bayi) | tiada suara: tangisan, batuk dan ketawa bayi sebagai SFX |

Muzik: piano sedih dengan hujan, eleven_music_v2_5 instrumental (115 s, disambung dengan crossfade hingga 139 s).
SFX ElevenLabs (eleven_text_to_sound_v3): hujan dan guruh, tangisan bayi, ketawa bayi, batuk bayi, monitor hospital, jam berdetik, ketukan pintu.
SFX lain (ding, pop, sparkle) disalin daripada `kisah-37-view`.

## Babak
| # | Masa | Babak |
| --- | --- | --- |
| 1 | 0–9.5 | Kehilangan: koridor hospital waktu subuh, cincin kahwin |
| 2 | 9.5–17 | Malam tanpa tidur, 3:07 pagi |
| 3 | 17–30.4 | Hilang kerja: bos, surat penamatan, keluar membawa kotak |
| 4 | 30.4–40 | Penghantar makanan bersama Adam (dengan amaran keselamatan bayi) |
| 5 | 40–49.2 | Hujan di perhentian bas, Adam demam |
| 6 | 49.2–57.6 | Menangis di lantai dengan gambar arwah isteri |
| 7 | 57.6–75.9 | Nasihat Cechwar, cahaya fajar pertama |
| 8 | 75.9–85 | Mula dari sifar: Follower 0, video 3 view |
| 9 | 85–97.8 | Jatuh bangun: hampir padam akaun, mesej Cechwar, 0 → 12 → 87 |
| 10 | 97.8–106.6 | Komisen pertama (tiada jumlah disebut), 1,000 follower |
| 11 | 106.6–115.5 | Sesi live, ramai yang menyokong |
| 12 | 115.5–125.6 | Siluet subuh keemasan dan mesej penutup |
| – | 125.6–139 | Kad penutup: tutorial pinned + follow Syafiq Studio |

Gred warna setiap babak (pudar dan sejuk, emas hanya di hujung) dan bar sinematik atas/bawah diset dalam `GRADE` dalam `anim/film.js`.

## Struktur
- `tools/make_timeline.py` → `tools/timeline.json`: masa setiap baris suara, sari kata, SFX dan sempadan babak (sumber tunggal)
- `anim/film.js`: watak (Hafiz, Bos, Cechwar, Adam), 12 babak, sari kata. `window.renderFrame(t)` melukis saat t
- `anim/index.html?t=12`: lihat satu bingkai. Buka tanpa parameter untuk main bersama audio
- `anim/thumbnail.html` → `thumbnail.png`: thumbnail TikTok
- `tools/envelope.py`: kekuatan suara setiap bingkai untuk lip-sync → `anim/vo_env.js`
- `tools/mix.py`: campuran suara + muzik (ducking) + SFX → `out/mix.m4a`
- `tools/render.js`: tangkap setiap bingkai dengan Chromium → `out/video.mp4`

## Bina semula
```bash
python3 -I tools/make_timeline.py
python3 -I tools/envelope.py
python3 -I tools/mix.py
node tools/render.js out/video.mp4
ffmpeg -i out/video.mp4 -i out/mix.m4a -c:v copy -c:a copy -shortest out/rezeki-seorang-ayah.mp4
```
