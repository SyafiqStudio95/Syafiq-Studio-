# Cechwar dan Keyakinan Diri (animasi 3D)

Filem pendek menegak 9:16 (1080×1920, 30 fps, 152.6 s), 12 babak dan kad penutup, ikut papan cerita
"Cechwar dan keyakinan diri". Gaya suntingan ikut `rezeki-seorang-ayah` (bar sinematik, tajuk di babak 1, sari kata
dengan label watak, gred warna setiap babak, malap antara babak, kad penutup), tetapi semua watak dan set ialah 3D sebenar
(Three.js, dirender dengan Chromium tanpa GPU).

## Suara (ElevenLabs, eleven_v4)
| Watak | Suara |
| --- | --- |
| Narator | Aisyah – Expressive, Engaging and Clear (`qAJVXEQ6QgjOQ25KuoU8`) |
| Cechwar (loghat Kelantan) | Shahrul – The Chill Story Narrator (`ycMmN8fmMkZtlu4oNgjs`) |
| Hirwan (loghat Perak) | Daud M – Malay Influencer (`dNnVzcebCLVAswzGKvfO`) |

Hasinah dan Amreena tiada dialog. Muzik dan SFX: ElevenLabs. Sebutan loghat patut disemak penutur asal sebelum terbit.

## Babak
| # | Masa (s) | Babak |
| --- | --- | --- |
| 1 | 0–10.2 | Kedai kopi: Hasinah masuk, hati Cechwar jatuh ke meja |
| 2 | 10.2–20.6 | Berlatih depan cermin, belon kata pecah |
| 3 | 20.6–34.4 | Duit tak menentu, dompet berisi daun kering |
| 4 | 34.4–50.6 | Kad jemputan dan kenduri Hasinah |
| 5 | 50.6–61.4 | Perpustakaan: Amreena, dan Cechwar diam lagi |
| 6 | 61.4–70 | Gerai mamak malam hujan, dua kad kahwin |
| 7 | 70–91.2 | Hirwan datang, "Kome belum mule je" |
| 8 | 91.2–100.8 | Rakaman pertama yang kekok, 0 view |
| 9 | 100.8–110 | Satu video sehari, komisen pertama (tiada jumlah) |
| 10 | 110–121.4 | Live yang yakin, kerepek Hirwan tumpah |
| 11 | 121.4–131 | Simpanan, aset, dan keyakinan |
| 12 | 131–142.8 | Cermin yang sama, mesej penutup |
| – | 142.8–152.6 | Kad penutup: tutorial pinned dan follow |

## Struktur
- `tools/make_timeline.py`: sumber tunggal masa suara, sari kata, SFX, muzik dan babak
- `tools/envelope.py`: kekuatan suara setiap bingkai untuk gerak bibir. `tools/mix.py`: campuran audio
- `anim/lib.js`: enjin (bahan, watak, muka, pasca-proses). `anim/cast.js`: empat watak. `anim/props.js`: prop
- `anim/shots.js`: semua syot dan kamera. `anim/film.js`: sari kata, UI 2D, kad penutup, thumbnail
- `tools/snap.js`: semak bingkai terpilih. `tools/render.js`: render penuh. `tools/thumb.js`: thumbnail

## Bina semula
```bash
npm install
python3 -I tools/make_timeline.py && python3 -I tools/envelope.py && python3 -I tools/mix.py
node tools/render.js 4        # lama: tiada GPU, setiap bingkai dikira CPU
ffmpeg -i out/video.mp4 -i out/mix.m4a -c copy -movflags +faststart out/cechwar-keyakinan-diri.mp4
node tools/thumb.js
```
Video siap tidak disimpan dalam git (`out/` diabaikan).
