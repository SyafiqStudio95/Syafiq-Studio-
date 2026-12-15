#!/usr/bin/env bash
# Scaffold a Syafiq Studio cinematic project (9:16, voice-over driven, ffmpeg).
#   toolkit/cinematic/new_cinematic.sh <name>
set -euo pipefail
NAME=${1:?project name}; HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$(dirname "$HERE")")
cd "$REPO"; [ -e "$NAME" ] && { echo "$NAME already exists"; exit 1; }
mkdir -p "$NAME"/{tools,assets/video,assets/audio,assets/fonts,grading,renders}
cp "$HERE"/{build.py,make_film_lut.py,thumbnail.py} "$NAME/tools/"
cp "$HERE"/fonts/* "$NAME/assets/fonts/"
sed "s/\"name\": \"example\"/\"name\": \"$NAME\"/" "$HERE/edit.example.json" > "$NAME/edit.json"
printf '# large media: originals live in Google Drive\nassets/video/\nassets/audio/\nbuild/\nrenders/\n*.log\n' > "$NAME/.gitignore"
( cd "$NAME" && python3 tools/make_film_lut.py >/dev/null )
echo "created $NAME/ -> put clips in assets/video, VO in assets/audio, fill edit.json, then: cd $NAME && python3 tools/build.py preview"
