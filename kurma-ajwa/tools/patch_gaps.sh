#!/usr/bin/env bash
# The render leaves 1 black frame where a shot starts at a rounded-up time (frames 152 and 302 = 5.07 s, 10.07 s).
# Replace each with the next frame while encoding the social copy. Run from the project root after toolkit/finish.sh.
set -euo pipefail
N=renders/kurma-ajwa-ibu
ffmpeg -nostdin -v error -y -i $N-master.mp4 -i $N-master.mp4 -filter_complex \
 "[0:v]split=3[a][b][c];[b]null[b1];[a][b1]freezeframes=first=152:last=152:replace=153[x];[x][c]freezeframes=first=302:last=302:replace=303[v]" \
 -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 28M -profile:v high -pix_fmt yuv420p \
 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
 -c:a aac -b:a 192k -ar 48000 $N-social.mp4
