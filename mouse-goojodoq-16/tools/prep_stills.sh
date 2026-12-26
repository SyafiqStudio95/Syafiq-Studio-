#!/usr/bin/env bash
# Still photos from the Drive folder -> card images + slow-zoom portrait clips (school/problem section, no footage exists for it).
#   tools/prep_stills.sh <downloaded root folder>
set -euo pipefail
R=${1:?root folder}; I=assets/images; V=assets/video; mkdir -p $I $V
s() { # name file gravity [pre-crop] ; gravity 0..1 = left..right of the portrait crop
  convert "$R/$2" ${4:+-crop $4 +repage} -resize 2160x\> -quality 90 "$I/$1.jpg"
  ffmpeg -nostdin -v error -y -loop 1 -framerate 30 -t 5 -i "$I/$1.jpg" -filter_complex \
   "[0]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840:x=(iw-ow)*$3,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p" \
   -t 5 -c:v libx264 -preset veryfast -crf 17 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an "$V/s_$1.mp4"; echo "s_$1"; }
s pelajar pexels-mikhail-nilov-7582416.jpg 0.5
s buku pexels-mikhail-nilov-7582416.jpg 0.5 1800x3200+500+2300
s nota Muslim_Student_Productivity_Study_Smarter_with_Islamic_Principles-9610168.jpeg 0.42
s lama Screenshot_2024-03-13_132247.png 0.95
s timbun AdobeStock_418856391-1024x684.jpeg 0.55
s kumpulan istockphoto-1516345927-612x612.jpg 0.4
# only 612 px wide: shown sharp inside the photo card, blurred behind it
ffmpeg -nostdin -v error -y -i $V/s_kumpulan.mp4 -vf "gblur=sigma=28,eq=brightness=-0.10" -c:v libx264 -preset veryfast -crf 17 -g 30 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an $V/_b.mp4 && mv $V/_b.mp4 $V/s_kumpulan.mp4
# product still "Easy to carry": the bag without its English headline
convert "$R/com.ss.android.ugc.trill_20261202064933.jpg" -gravity south -crop 100%x80%+0+0 +repage -quality 88 $I/p-beg.jpg
# p-92g / p-click / p-tv / p-wide: squares cropped from the other com.ss.android.ugc.trill_*.jpg product stills
# not used: the pngtree desk photo (watermark), the library portrait and the du'a photo (identifiable people)
