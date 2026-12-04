# Alfu Sanatin Bab 2 · Tragedi Karbala (folder alfu-bab3) — status & cara sambung

**Status (4 Dis 2026):** diluluskan & dirender: `renders/alfu-bab2-tragedi-karbala-master.mp4` + `-social.mp4` (13 MB, -14 LUFS; renders/ tidak masuk git). Thumbnail `thumbnail/cover.jpg` (`python3 tools/make_thumbnail.py`), caption `CAPTION.txt`. 2:10 (130.3 s), 1080×1920, 30 fps, suara sahaja + animasi "review bab" (gaya Bab 2).
- Preview (Artifact peribadi): https://claude.ai/artifact/VrHdgZhFbqzgZtrJcopTXu
- Sumber: folder Drive "Karbala" https://drive.google.com/drive/folders/1mpZRbc0W2WimnTl1PTf0w_2v2TigpNk3
  (`Recorder - 20261204-1016.wav` + Google Doc skrip). Bab 2 (rujukan gaya) ada dalam branch `ccr-d5c22b94-9xsaqs`.

## Bina semula dari kosong (audio tidak disimpan dalam git)
```bash
S=<scratchpad>; mkdir -p $S/k
python3 -I toolkit/fetch_drive.py https://drive.google.com/drive/folders/1mpZRbc0W2WimnTl1PTf0w_2v2TigpNk3 $S/k
mkdir -p alfu-bab3/assets/video
ffmpeg -f lavfi -i color=c=black:s=1080x1920:r=30 -i "$S/k/Recorder - 20261204-1016.wav" -shortest \
  -c:v libx264 -preset veryfast -crf 35 -g 30 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 alfu-bab3/assets/video/c1.mp4
cd alfu-bab3 && python3 tools/cut.py && python3 tools/mix_bed.py && python3 tools/build.py && npx hyperframes check && cd ..
toolkit/preview.sh alfu-bab3 && python3 toolkit/smooth_preview.py alfu-bab3
toolkit/finish.sh alfu-bab3 alfu-bab2-tragedi-karbala      # render selepas pengguna setuju
```
Ubah potongan: edit `keep.txt` →
`python3 ../toolkit/make_edl.py . && python3 tools/fixups.py && python3 tools/panels_spec.py && python3 tools/cut.py && python3 tools/mix_bed.py && python3 tools/build.py`
(caption pertama dikosongkan dalam edit.json: tajuk besar "Tragedi Karbala" menutup soalan pembukaan sehingga 3.0 s).
Prop baharu Bab 3 dalam `tools/story.py`: cup, chains, spear, letters, palm, horse, dim (cahaya malap, `fadeAt`).

## Keputusan
- Penduduk Kufah = watak munafik (kind "munafik": tudung kepala gelap, muka "fake" → "evil"); Ubaidillah = watak zalim (kind "zalim", muka "evil").
- Sahabat & Ahlul Bait tidak dilukis (Husin, Ali, Hasan, Muslim bin Aqil, Nu'man bin Basyir): cahaya + nama.
- Pembunuhan tidak ditunjukkan: cahaya Sayidina Husin malap.
- Panjang belum dipendekkan ke ~1:30 (menunggu pengguna).
- Babak syahid: degupan jantung `heartbeat.mp3` (berhenti pada "memancung"), alunan sayu `sad-pad.mp3` (biola + koir + cello, vol 0.55) + loceng `bell-toll.mp3`; semua dihasilkan oleh `python3 tools/make_sad_sfx.py assets/sfx`. Tiada whoosh/pop di situ.
- Bunyi sedih ialah `edit.json` "bed", DIGABUNG ke dalam aroll_r0.mp4 oleh tools/mix_bed.py (pemain preview tidak memainkan klip <audio> panjang). Jangan lupa jalankan mix_bed.py selepas cut.py.
- Pengguna: video ini dilabel **Bab 2** (bukan Bab 3), walaupun foldernya alfu-bab3.
