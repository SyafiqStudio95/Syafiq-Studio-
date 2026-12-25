#!/usr/bin/env bash
# Still photos from the Drive folder -> card images + slow-zoom portrait clips (problem section, no footage exists for it).
#   tools/prep_stills.sh <downloaded root folder>
set -euo pipefail
R=${1:?root folder}; I=assets/images; V=assets/video; mkdir -p $I $V
s() { # name file gravity
  convert "$R/$2" -resize 1200x\> -quality 88 "$I/$1.jpg"
  # portrait crop with a slow push-in; gravity 0..1 = left..right
  ffmpeg -nostdin -v error -y -loop 1 -framerate 30 -t 5 -i "$I/$1.jpg" -filter_complex \
   "[0]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840:x=(iw-ow)*$3,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p" \
   -t 5 -c:v libx264 -preset veryfast -crf 17 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an "$V/s_$1.mp4"; echo "s_$1"; }
s meja  "images _29_.jpeg" 0.4
s timbun "AdobeStock_418856391-1024x684.jpeg" 0.55
s lama  "Screenshot_2024-03-13_132247.png" 0.95
s selesa "how-to-deal-with-stress-at-work-2.webp" 0.8
s kuat "Manage-Stress-and-Prevent-Managerial-Burnout-768x512.jpg" 0.5
s sangkut "stress-management.jpg" 0.55
# not used: the pngtree cluttered desk photo (it carries a pngtree watermark)
# blurred version for behind the "Tersangkut!" photo card
ffmpeg -nostdin -v error -y -i $V/s_sangkut.mp4 -vf "gblur=sigma=28,eq=brightness=-0.10" -c:v libx264 -preset veryfast -crf 17 -g 30 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an $V/_b.mp4 && mv $V/_b.mp4 $V/s_sangkut.mp4
