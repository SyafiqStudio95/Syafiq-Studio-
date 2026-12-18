# Siapa Mengawasi LZS? (MUST · Penolong Amil)

Video animasi 9:16 gaya infografik krim (sama seperti "Zakat Ada Mana"), Pengetua MUST sebagai penyampai,
atas suara latar video LZS "Governance: Siapa Mengawasi LZS" (Drive, 57.7 s).

- `python3 tools/build.py` → `preview/film/index.html` (69.5 s: 55.4 s penerangan + logo MUST 6 s + kad penutup 8 s).
- `tools/head.html` (CSS) dan `tools/outro.html` (penyampai, logo reveal, kad penutup) diambil dari artifact Zakat Ada Mana.
- Suara: `ffmpeg -i "Governance: Siapa Mengawasi LZS.mp4" -t 55.6 -vn -af "afade=t=out:st=54.9:d=0.7" -b:a 128k preview/film/assets/audio/vo.mp3`
- `logo_reveal.mp4` dari artifact Zakat Ada Mana (film/assets/video/).
- Semak: salin film ke folder lain dengan `gsap.min.js` di sebelahnya (laluan `../` ditolak oleh `hyperframes check`).
