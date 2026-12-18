#!/usr/bin/env bash
# Build preview/ (the shareable player page) from index.html and assets/.
#   cd <project> && tools/make_preview.sh
# Then publish preview/ as an artifact (all files, served paths as in preview/).
# preview/index.html (title, notes, CHAPTERS list) is edited by hand for each video.
set -euo pipefail
cd "$(dirname "$0")/.."
P=preview/film; mkdir -p $P/assets/{audio,fonts,images,sfx,video}
sed -e 's#<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>#<script src="../gsap.min.js"></script>#' \
    -e 's#<head>#<head>\n    <script src="../runtime.js"></script>#' index.html > $P/index.html
cp assets/fonts/*.woff2 $P/assets/fonts/; rm -f $P/assets/fonts/EBGaramond-*
cp assets/sfx/{whoosh,pop,sparkle,impact-bass-1}.mp3 $P/assets/sfx/
cp assets/video/logo_reveal.mp4 $P/assets/video/
ffmpeg -v error -y -i assets/audio/vo.mp3 -ac 1 -b:a 64k $P/assets/audio/vo.mp3
python3 -I - <<'EOF'
from PIL import Image
for f, w in (("logo.png", 500), ("pengetua.png", 900)):
    im = Image.open("assets/images/" + f); im.thumbnail((w, w * 2), Image.LANCZOS)
    im.save("preview/film/assets/images/" + f, optimize=True)
EOF
du -sh preview
