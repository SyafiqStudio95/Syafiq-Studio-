#!/usr/bin/env bash
# Rebuild assets/video/ from the Google Drive originals (folder root = mouse footage, "Video 9" = voice over).
#   tools/prep_media.sh <downloaded root folder> <downloaded Video 9 folder>
# The phone clips are portrait (stored 1920x1080 with a -90 rotation flag; ffmpeg auto-rotates them).
set -euo pipefail
R=${1:?root folder}; V=${2:?Video 9 folder}; O=assets/video; mkdir -p "$O"
enc="-c:v libx264 -preset veryfast -crf 18 -g 30 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an"
ffmpeg -nostdin -v error -y -f lavfi -i color=c=black:s=1080x1920:r=30 -i "$V/Recorder - 20261213-0745.m4a" -shortest \
  -c:v libx264 -preset veryfast -crf 30 -g 30 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 "$O/c1.mp4"
v() { ffmpeg -nostdin -v error -y -i "$R/$2" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" $enc "$O/$1.mp4"; echo "$1 <- $2"; }
v a1 VID_20261202_044426.mp4
v a2 VID_20261202_044926.mp4
v a3 VID_20261202_045131.mp4
v a4 VID_20261202_045149.mp4
v a5 VID_20261202_045226.mp4
v a6 VID_20261202_045255.mp4
v a7 VID_20261202_045532.mp4
v a8 VID_20261202_050604.mp4
v a9 VID_20261202_050807.mp4
v a10 VID_20261202_051435.mp4
v a11 VID_20261202_051547.mp4
v a12 VID_20261202_051604.mp4
v a13 VID_20261202_044614.mp4
ffmpeg -nostdin -v error -y -i "$R/SVID_20261202_034244_1.mp4" -vf "scale=1080:-2,crop=1080:1920,fps=30" $enc "$O/s1.mp4"; echo "s1 <- screen recording"
