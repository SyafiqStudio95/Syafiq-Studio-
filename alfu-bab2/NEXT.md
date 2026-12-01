# Alfu Sanatin Bab 2 · Jalan ke Karbala — status & cara sambung

**Status (1 Dis 2026):** diluluskan & dirender. 1:30 (90 s), 1080×1920, 30 fps, suara sahaja + animasi "review bab".
- Render: `renders/alfu-bab2-jalan-ke-karbala-master.mp4` dan `-social.mp4` (-14 LUFS) — tidak masuk git (`renders/` diabaikan).
  Social: 90.1 s, 10 MB, -14 LUFS. Terlalu besar untuk connector Drive (had 10 MB setiap panggilan): pengguna simpan sendiri.
- Caption + hashtag TikTok: `CAPTION.txt`.
- Preview (Artifact peribadi): https://claude.ai/artifact/4JZ5oHZN7Lu8L4NvZ7WK7p
- Branch git: `ccr-d5c22b94-9xsaqs` (repo SyafiqStudio95/Syafiq-Studio-). Bab 1 (`alfu-bab1/`, `alfu-bab1-ali/`) juga ada dalam branch ini.
- Sumber: folder Drive https://drive.google.com/drive/folders/1tL3jePdOqOiKrqHYWZ6_Swyujca1mA8O
  (`VID_20261201_080523.mp4` + Google Doc "Skrip").

## Dalam chat baharu: bina semula dari kosong (video tidak disimpan dalam git)
```bash
S=<scratchpad>; mkdir -p $S/vid
python3 -I toolkit/fetch_drive.py https://drive.google.com/drive/folders/1tL3jePdOqOiKrqHYWZ6_Swyujca1mA8O $S/vid
toolkit/prep.sh $S/vid alfu-bab2            # -> assets/video/c1.mp4
cd alfu-bab2
python3 tools/cut.py && python3 tools/build.py   # edit.json sudah lengkap: tak perlu transcribe semula
npx hyperframes check && cd ..
toolkit/preview.sh alfu-bab2 && python3 toolkit/smooth_preview.py alfu-bab2   # preview
toolkit/finish.sh alfu-bab2 alfu-bab2-jalan-ke-karbala                           # render
```
Untuk ubah potongan: edit `keep.txt` →
`python3 ../toolkit/make_edl.py . && python3 tools/fixups.py && python3 tools/panels_spec.py && python3 tools/cut.py && python3 tools/build.py`
(fixups.py memasang semula sempadan yang ditetapkan dengan tangan, termasuk cantuman Mujahid & permulaan 1.41 s).
Babak animasi: `tools/panels_spec.py` (senarai `P`); prop baharu Bab 2 dalam `tools/story.py`
(ship, walls, crown, logs, nail, island, eye, tent, sun, flag).

## Keputusan pengguna (kekalkan untuk Bab 3)
- Suara mesti bermula terus dengan perkataan pertama: tiada dengung/"emmm", tiada SFX di atas perkataan pertama.
  Rakaman Bab 2 bermula dengan dengung 1.4 s — Whisper menganggapnya sebahagian "Selepas". Semak permulaan dengan spektrogram.
- Tiada gagap langsung. Whisper menyorok gagap ("kota, kota ku-, kubu"): semak audio yang dipotong dalam tetingkap 7 s
  dengan prompt nama-nama sahaja (prompt yang mengandungi gagap yang disyaki membuatkan Whisper mereka-reka; prompt kosong
  menghasilkan "Terima kasih kerana menonton"), dan lihat profil tenaga di setiap ulangan.
- Panjang sasaran ~1:30: pengguna minta buang ayat yang tidak perlu (dibuang: Husin "tidak selembut abangnya",
  "penduduk Syam … arkitek kapal", "tetapi mereka menahan marah").
- Sahabat & Ahlul Bait tidak dilukis (cahaya + nama). Yazid dilukis sebagai figura.
- Tiada muzik dalam fail (TikTok affiliate: tambah dari Commercial Music Library).
