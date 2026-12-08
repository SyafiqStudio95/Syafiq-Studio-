#!/usr/bin/env bash
# Prep for this tutorial: talking-head clips go full frame; phone screen recordings (324x720)
# are scaled to 756x1680 and placed at x162 y150 on black; build.py clips that rect (rounded) and the
# black-gold vo-bg composition shows around it (nothing of the screen is cropped).
#   tools/prep_screen.sh <src folder>   (run from the project dir)
set -euo pipefail
SRC=${1:?folder}; OUT=assets/video; mkdir -p $OUT grading
ORDER=(VID_20261208_080430 SVID_20261208_100749_1 SVID_20261208_100937_1 SVID_20261208_101116_1 SVID_20261208_101248_1 SVID_20261208_101407_1 VID_20261208_102424)
ENC="-c:v libx264 -preset veryfast -crf 18 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -ar 48000"
echo "{" > sources.json; i=1
for b in "${ORDER[@]}"; do
  if [ -n "${ONLY:-}" ] && [[ $b != $ONLY ]]; then i=$((i+1)); continue; fi
  f="$SRC/$b.mp4"
  if [[ $b == SVID* ]]; then
    ffmpeg -nostdin -v error -y -i "$f" -vf \
     "fps=30,scale=756:1680:flags=lanczos,unsharp=5:5:0.6,pad=1080:1920:162:150:black,format=yuv420p" $ENC $OUT/c$i.mp4
  else
    ffmpeg -nostdin -v error -y -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p" $ENC $OUT/c$i.mp4
  fi
  [ $i = 1 ] || echo "," >> sources.json
  printf ' "c%s": {"file": "assets/video/c%s.mp4", "original": "%s.mp4"}' $i $i $b >> sources.json
  echo "c$i <- $b"; i=$((i+1))
done
echo "}" >> sources.json
for c in $OUT/c*.mp4; do printf '%s ' "$(basename $c)"; ffmpeg -v error -i $c -vf "fps=1,scale=270:-1,signalstats,metadata=print:file=-" -f null - | grep -o 'YAVG=[0-9.]*' | cut -d= -f2 | awk '{s+=$1;n++} END {printf "avg luma %.0f\n", s/n}'; done
