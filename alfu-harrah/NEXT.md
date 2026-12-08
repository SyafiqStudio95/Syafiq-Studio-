# Alfu Sanatin Bab 2 · Harrah di Madinah & Makkah (folder alfu-harrah) — status & cara sambung

**Status (8 Dis 2026):** diluluskan & dirender: `renders/alfu-bab2-harrah-madinah-makkah-master.mp4` + `-social.mp4` (8.4 MB, -14 LUFS; renders/ tidak masuk git). Thumbnail `thumbnail/cover.jpg` (`python3 tools/make_thumbnail.py`). Tajuk: "Harrah di Madinah & Makkah" (pengguna: bukan bab Karbala, tiada khemah Karbala di pembukaan). 1:19 (79.2 s), 1080×1920, 30 fps,
suara sahaja + animasi "review bab" (gaya Jalan ke Karbala / Tragedi Karbala). Caption TikTok: `CAPTION.txt`.
- Preview (Artifact peribadi): https://claude.ai/artifact/Jr1o6SHTLwVs2Rn1UXZVSr
- Sumber: folder Drive "Harrah Madinah & Makkah" https://drive.google.com/drive/folders/13uvblYOMnUJ_SbZi6UyU9qEmo9zFcoSh
  (`Recorder - 20261208-1629.wav` + Google Doc skrip). Projek asas: `alfu-bab3` (branch `ccr-d813f1a1-koufd3`).

## Bina semula dari kosong (audio tidak disimpan dalam git)
```bash
S=<scratchpad>; mkdir -p $S/h
python3 -I toolkit/fetch_drive.py https://drive.google.com/drive/folders/13uvblYOMnUJ_SbZi6UyU9qEmo9zFcoSh $S/h
mkdir -p alfu-harrah/assets/video
ffmpeg -f lavfi -i color=c=black:s=1080x1920:r=30 -i "$S/h/Recorder - 20261208-1629.wav" -shortest \
  -c:v libx264 -preset veryfast -crf 35 -g 30 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 alfu-harrah/assets/video/c1.mp4
cd alfu-harrah && python3 tools/cut.py && python3 tools/build.py && npx hyperframes check && cd ..
toolkit/preview.sh alfu-harrah && python3 toolkit/smooth_preview.py alfu-harrah
toolkit/finish.sh alfu-harrah alfu-bab2-harrah-madinah-makkah      # render selepas pengguna setuju
```
Ubah potongan: edit `keep.txt` →
`python3 ../toolkit/make_edl.py . && python3 tools/fixups.py && python3 tools/panels_spec.py && python3 tools/cut.py && python3 tools/build.py`
Prop baharu dalam `tools/story.py`: rocks (batu hitam Harrah), kaabah, manjaniq, boulder (`fly: true` = batu dilontar).
Pembetulan: tag yang bergegar (`shake`) kini guna margin-left, bukan x (x memadam translateX(-50%) dan tag terlari ke kanan).

## Keputusan
- Sahabat & Ahlul Bait tidak dilukis (Sayidina Husin, Abdullah bin Zubair): cahaya + nama. Yazid, Muawiyah II,
  Ubaidillah (zalim), Muslim bin Uqbah (penunggang) dilukis sebagai figura. Kaabah dilukis tanpa orang.
- Tiada adegan pembunuhan: Harrah = batu hitam, kalendar "3 hari", rumah terbakar, tag.
- Dibuang "Penduduk Madinah bangkit marah" (sebutan kurang jelas + mengulang "penduduk Madinah"): beritahu pengguna, boleh dipulihkan.
- Tiada muzik dalam fail (TikTok affiliate: tambah dari Commercial Music Library).
