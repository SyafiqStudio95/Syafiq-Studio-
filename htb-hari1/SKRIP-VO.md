# Skrip Voiceover — Recap Hari 1, Kem Cuti Sekolah Temuduga Hafiz to be 2026 (MUST)

Nada: tenang, hangat, gaya dokumentari. Sederhana perlahan (~2 perkataan sesaat).
Masa ikut video preview (1:59). Bahagian **[SENYAP]** = suara asli ustaz / fasilitator, jangan ada VO.

## A. Versi bermasa (untuk disusun dalam video)

| Masa | Bahagian | Skrip |
|---|---|---|
| 0:00 – 0:04 | Hook | Tiga hari. Satu impian… menjadi hafiz. |
| 0:04 – 0:08 | Tajuk | Kem Cuti Sekolah, Temuduga Hafiz to be 2026. Hari pertama. |
| 0:08 – 0:11 | Pendaftaran · Taklimat | Pagi Rabu, peserta tiba… dan taklimat bermula. |
| 0:11 – 0:25 | Break The Boundaries | Sesi pertama, Break The Boundaries. Rasa malu dan segan dipecahkan, satu demi satu. Berpegang tangan, bergelak ketawa… yang tadinya asing, kini mula mesra. |
| 0:25 – 0:28 | Qailulah · Makan | Rehat seketika. Qailulah, dan makan tengah hari. |
| 0:28 – 0:42 | Ta'aruf | Selepas itu, sesi Ta'aruf. Berbisik nama, mengenal hati. Kerana ukhuwah… adalah langkah pertama, sebelum memulakan perjalanan seorang hafiz. |
| 0:42 – 0:44 | Zohor | Zohor, berjemaah. |
| 0:44 – 0:56 | Tazkirah | Tazkirah bersama Ustaz Abdullah Amin. Satu soalan untuk direnung… Mengapa Tuhan memilih kita, untuk memelihara al-Quran? |
| 0:56 – 0:59 | Tahsin Wudhuk | Kemudian, Tahsin Wudhuk. |
| 0:59 – 1:01 | **[SENYAP]** | *(ustaz: "Okey, basuh muka… basuh muka.")* |
| 1:01 – 1:03 | Tahsin Wudhuk | Satu demi satu, diperbetulkan. |
| 1:03 – 1:09 | **[SENYAP]** | *(ustaz: "Sampai ke siku… Okey, buat tiga kali." / "Tak sampai siku pun!")* |
| 1:09 – 1:11 | Tahsin Wudhuk | Biar sempurna. |
| 1:11 – 1:13 | Asar | Asar, berjemaah. |
| 1:13 – 1:16 | Explorace | Lima petang… Explorace! |
| 1:16 – 1:25 | **[SENYAP]** | *(fasilitator: "So, ketua kumpulan… awak kena main peranan penting, boleh?" / "Pegang checkpoint ni.")* |
| 1:25 – 1:46 | Explorace | Setiap kumpulan, satu misi. Membaca arahan, merangka strategi, berlari dari satu checkpoint ke checkpoint yang lain. Ada yang jatuh, ada yang ketawa… tetapi semuanya belajar satu perkara. Bersama, kita lebih kuat. |
| 1:46 – 1:53 | Malam | Malamnya diisi dengan Mathurat, solat berjemaah, dan hafazan al-Quran… sebelum berehat untuk hari esok. |
| 1:53 – 1:59 | Penutup | Alhamdulillah, hari pertama selesai. Bersama membina generasi Qur'ani. Jumpa di hari kedua. |

## B. Versi untuk ditampal terus ke ElevenLabs

Setiap perenggan = satu fail audio (senang disusun ikut masa di atas). Baris kosong antara perenggan.

```
Tiga hari. Satu impian... menjadi hafiz.

Kem Cuti Sekolah, Temuduga Hafiz to be 2026. Hari pertama.

Pagi Rabu, peserta tiba... dan taklimat bermula.

Sesi pertama, Break The Boundaries. Rasa malu dan segan dipecahkan, satu demi satu. Berpegang tangan, bergelak ketawa... yang tadinya asing, kini mula mesra.

Rehat seketika. Qailulah, dan makan tengah hari.

Selepas itu, sesi Ta-aruf. Berbisik nama, mengenal hati. Kerana ukhuwah... adalah langkah pertama, sebelum memulakan perjalanan seorang hafiz.

Zohor, berjemaah.

Tazkirah bersama Ustaz Abdullah Amin. Satu soalan untuk direnung... Mengapa Tuhan memilih kita, untuk memelihara al-Quran?

Kemudian, Tahsin Wudhuk.

Satu demi satu, diperbetulkan.

Biar sempurna.

Asar, berjemaah.

Lima petang... Explorace!

Setiap kumpulan, satu misi. Membaca arahan, merangka strategi, berlari dari satu checkpoint ke checkpoint yang lain. Ada yang jatuh, ada yang ketawa... tetapi semuanya belajar satu perkara. Bersama, kita lebih kuat.

Malamnya diisi dengan Ma'thurat, solat berjemaah, dan hafazan al-Quran... sebelum berehat untuk hari esok.

Alhamdulillah, hari pertama selesai. Bersama membina generasi Qur'ani. Jumpa di hari kedua.
```

## Tip ElevenLabs

- Model: **Eleven Multilingual v2** (atau v3) — paling baik untuk Bahasa Melayu.
- Settings cadangan: Stability ~50%, Similarity ~75%, Style 15–25%, Speed 0.95.
- `...` = jeda pendek. Nak jeda lebih jelas, guna `<break time="0.6s" />` (Multilingual v2).
- Sebutan: kalau "Ta'aruf" tersasul, guna **Ta-aruf**; "Mathurat" → **Ma'thurat**; "Explorace" → **Eksplo-reis**; "Qailulah" → **Kai-lu-lah**.
- Export MP3 44.1 kHz; satu fail setiap perenggan supaya mudah diselaraskan dengan video.
