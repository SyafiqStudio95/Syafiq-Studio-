# Gaya "Syafiq Gold" (Syafiq Studio)

Gaya editing yang dipakai pada `claude-edit/` ("Adakah Edit Guna Claude AI ni Trend atau Lebih Baik?", Nov 2026).
Tema: fotografer dan editor profesional, premium, hitam & emas.

Guna pada projek baru:

```bash
toolkit/new_project.sh <nama>
toolkit/apply_style.sh <nama> syafiq-gold c2   # c2 = klip voice-over (tanpa gambar); kosongkan kalau tiada VO
```

## Rupa

| Unsur | Nilai |
|---|---|
| Warna | hitam `#0b0b0d`, emas `#e2bf5a`, emas gelap `#a8842c`, emas cerah `#f3d98b`, krim `#f6efe0` |
| Gradien emas | `linear-gradient(135deg, #f3d98b 0%, #d4af37 45%, #a8842c 100%)` (pill, kotak kata kunci, nombor) |
| Kad | `linear-gradient(160deg, #202024, #141417)`, sempadan emas `rgba(212,175,55,.38)`, radius 34px |
| Fon | Poppins 600/800 (tajuk, caption), Inter 400/700 (teks kad) |
| Grade muka | gelap, hangat ke emas, vignette 0.42, exposure c1 -0.08, LUT teal-amber (`grade` dalam style.json) |

## Struktur video

1. **Hook (0-2.2 s)**: suara dari frame pertama, 3 punch-in muka (zoom 1.0 / 1.15 / 1.3), teks kinetik
   (kicker → soalan → kata "slam" emas), flash putih-emas tepat sebelum kata slam, letterbox bar hitam.
2. **Kad tajuk** atas muka, kemudian **lower-third** "SYAFIQ STUDIO / Video Editor" (logo kamera, bar emas,
   kilauan) bila memperkenalkan diri: `edit.json → style.lower3` (masa sumber, nama, peranan).
3. **Bahagian voice-over** (sumber dalam `voSources`):
   - Latar hitam radial dengan cahaya emas yang bergerak perlahan, garis serong emas, 34 habuk emas naik dan
     berkelip, vignette. Masuk dengan bulatan terbuka.
   - Caption di atas (y 292), putih Poppins 50px, kata `*penting*` dalam kotak emas, perkataan masuk satu demi satu.
   - Satu "beat" animasi bagi setiap idea (`tools/beats.py`): masuk scale 1.05 + blur, keluar naik + blur.
   - Kilauan cahaya emas menyapu skrin pada setiap pertukaran beat.
   - Watermark pill "SYAFIQ STUDIO" di y 1372, hilang 4 s sebelum tamat.
4. **Penutup**: soalan + pilihan + kotak komen, "Jangan lupa!" dengan ikon Follow / Like / Comment / Share / Save
   yang muncul ikut suara, kemudian kad logo penuh dengan kilauan + bunyi sparkle.
5. **Thumbnail** 1080x1920 (`thumbnail/thumb.html`): logo nama di atas, pill emas, tajuk besar putih dengan satu kata
   dalam kotak krim, kata kunci emas, muka digelapkan di bawah, ikon "lama" dipangkah → ikon baru.

## Bunyi

whoosh pada setiap tukar sumber/beat, pop pada ikon/chip, impact-bass pada hook, sparkle pada logo akhir.
Kuat suara akhir -14 LUFS (`toolkit/finish.sh`).

## Fail

- `style.json` — theme, grade, contoh hook, lower-third, tetapan VO (digabung ke `edit.json` oleh apply_style.sh)
- `tools/vo_core.py` — kit CSS emas, ikon, `beat()`, `sfx()`, latar, caption atas, watermark (tak perlu diubah)
- `tools/vo_tail.py` — lower-third, flash hook, kilauan beat, gabung SFX (tak perlu diubah)
- `tools/vo_scenes.py` — pemacu: core → `tools/beats.py` → tail
- `beats.example.py` — 18 beat contoh; salin & tulis semula ikut skrip video baru. Gambar yang dirujuk
  (icon-pr.png, premiere-ui.jpg, …) khusus video itu: buang atau ganti.
- `assets/images/logo-{cam,full,name}.png` — logo sebenar Syafiq Studio (PNG lutsinar)
- `thumbnail/thumb.example.html` — templat thumbnail; render dengan Playwright pada 1080x1920

## Pelajaran yang dah dibayar

- Watermark dan lower-third jangan tutup mulut/kandungan: watermark y 1372, lower-third y 985.
- Pilih take yang jelas; dengar semula setiap sambungan (transcribe klip kecil) — kata hujung mudah terpotong.
- `tools/cut.py` mesti potong ikut frame (`trim=start_frame/end_frame`), kalau tak, video lari dan kata akhir terpotong.
- Klip VO panjang 1080p buat cut.py kehabisan memori: tukar gambar jadi hitam 270x480, salin audio asal.
