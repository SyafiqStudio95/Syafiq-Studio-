# Saluran Bayaran: Melalui Amil Sah (MUST)

Restyle video LZS "Saluran Bayaran: Melalui Amil Sah" (Drive) ke gaya infografik krim MUST,
sama seperti "Tahun 1 ke Universiti": suara latar asal (0-56.2 s) + babak animasi + Pengetua MUST,
kemudian animasi benang logo MUST (6 s) dan kad penutup (8 s). Jumlah 70.2 s.

- `tools/build.py` menjana `index.html` (babak, caption, SFX, masa ikut perkataan dalam `transcript/words.json`).
- `tools/base.css` = gaya rumah filem MUST sebelum ini.
- `assets/audio/vo.mp3` = audio asal dipotong pada 56.2 s (fade 0.35 s), tanpa kad kuning LZS.
- Caption: "syarah" (Whisper) dibetulkan kepada "syarak".
- Pratonton: `toolkit/preview.sh amil-sah` (kini menyalin `assets/audio/` dan tidak perlukan `compositions/`).
