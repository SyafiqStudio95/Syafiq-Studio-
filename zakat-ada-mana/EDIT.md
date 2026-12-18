# Zakat Ada Mana (MUST)

Video animasi 9:16 dalam gaya yang sama dengan `zakat-riqab` (latar krim, kad navy/hijau/merah,
caption kata kunci merah, Pengetua MUST sebagai penyampai, logo MUST di header).

- Suara: video LZS "Agihan: Zakat Ada Mana" (Google Drive), audio sahaja, 0–71 s → `assets/audio/vo.mp3`.
- Transkrip: `transcript/words.txt` (Whisper large-v3); permulaan caption diletak pada jeda sebenar.
- Babak: tajuk/duit raya, 5 tempat, rumah sewa RM168j, dapur RM277j, sekolah RM36.5j / 85,336 pelajar,
  Skuad Saidina Umar, hospital RM41j, jenazah asnaf, setiap fasa, terima kasih, tunaikan → MUST.
- 71–77 s: animasi logo MUST (`assets/video/logo_reveal.mp4`, dari projek Riqab). 77–85 s: kad Penolong Amil.
- Bina: `python3 tools/make_index.py` → `index.html`. Render: `npm run render`.
- Preview: `tools/make_preview.sh` bina `preview/` (film/index.html = index.html dengan gsap & runtime tempatan).
- Gaya ini disimpan sebagai skill `/video-infografik` (`.claude/skills/video-infografik/SKILL.md`).
