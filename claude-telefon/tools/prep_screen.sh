#!/usr/bin/env bash
# Prep for this tutorial: talking-head clips go full frame; phone screen recordings (324x720)
# are placed as a rounded "phone" card over a blurred, darkened copy of themselves (nothing cropped).
#   tools/prep_screen.sh <src folder>   (run from the project dir)
set -euo pipefail
SRC=${1:?folder}; OUT=assets/video; mkdir -p $OUT grading
python3 - <<'PY'
from PIL import Image, ImageDraw
W,H,R=756,1680,44
m=Image.new("L",(W,H),0); ImageDraw.Draw(m).rounded_rectangle([0,0,W-1,H-1],R,fill=255); m.save("grading/screen_mask.png")
PY
ORDER=(VID_20261208_080430 SVID_20261208_100749_1 SVID_20261208_100937_1 SVID_20261208_101116_1 SVID_20261208_101248_1 SVID_20261208_101407_1 VID_20261208_102424)
ENC="-c:v libx264 -preset veryfast -crf 18 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -ar 48000"
echo "{" > sources.json; i=1
for b in "${ORDER[@]}"; do
  f="$SRC/$b.mp4"
  if [[ $b == SVID* ]]; then
    ffmpeg -nostdin -v error -y -i "$f" -i grading/screen_mask.png -filter_complex \
     "[0:v]fps=30,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:2,eq=brightness=-0.22:saturation=0.6[bg];\
      [b]scale=756:1680:flags=lanczos,unsharp=5:5:0.6,format=rgba[s];[s][1:v]alphamerge[sr];[bg][sr]overlay=162:150,format=yuv420p[v]" \
     -map "[v]" -map 0:a $ENC $OUT/c$i.mp4
  else
    ffmpeg -nostdin -v error -y -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p" $ENC $OUT/c$i.mp4
  fi
  [ $i = 1 ] || echo "," >> sources.json
  printf ' "c%s": {"file": "assets/video/c%s.mp4", "original": "%s.mp4"}' $i $i $b >> sources.json
  echo "c$i <- $b"; i=$((i+1))
done
echo "}" >> sources.json
for c in $OUT/c*.mp4; do printf '%s ' "$(basename $c)"; ffmpeg -v error -i $c -vf "fps=1,scale=270:-1,signalstats,metadata=print:file=-" -f null - | grep -o 'YAVG=[0-9.]*' | cut -d= -f2 | awk '{s+=$1;n++} END {printf "avg luma %.0f\n", s/n}'; done
