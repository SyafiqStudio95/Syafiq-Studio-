#!/usr/bin/env bash
# Scaffold a new MUST infografik video (cream style, Pengetua presenter, MUST logo + amil end card)
# from the reference project zakat-ada-mana/, using the voice-over of a video file on Google Drive.
#
#   toolkit/new_infografik.sh <name> <drive file link or id> [scratch dir]
#
# Gives <name>/ with the reference tools, assets and templates, plus:
#   assets/audio/vo.mp3        voice-over only (cut 0.9 s after the speech ends, faded)
#   transcript/words.txt       Whisper words, transcript/pauses.txt quiet runs, transcript/speech_end
#   .media/source-sheet-*.jpg  contact sheets of the source video (one frame / 3 s) to read its scenes and figures
# Next: follow .claude/skills/video-infografik/SKILL.md (rewrite CAPS, SCENES, scenes, timeline).
set -euo pipefail
NAME=${1:?project name}; SRC=${2:?drive file link or id}
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$HERE"); REF="$REPO/zakat-ada-mana"
TMP=${3:-$(mktemp -d)}
[ -e "$REPO/$NAME" ] && { echo "$NAME/ already exists"; exit 1; }

# 1. copy the reference project (tools, assets, preview runtime), without its own media and outputs
mkdir -p "$REPO/$NAME"
tar -C "$REF" --exclude=./renders --exclude=./.hyperframes --exclude=./transcript --exclude=./.media \
    --exclude=./CAPTION.txt --exclude=./EDIT.md --exclude=./assets/audio --exclude=./preview/film/assets/audio \
    --exclude=./thumbnail/thumbnail-zakat-ada-mana-must.jpg -cf - . | tar -C "$REPO/$NAME" -xf -
cp "$REF/assets/video/logo_reveal.mp4" "$REPO/$NAME/assets/video/"
mkdir -p "$REPO/$NAME"/{assets/audio,preview/film/assets/audio,transcript,.media,renders}
sed -i "s/zakat-ada-mana/$NAME/g" "$REPO/$NAME/package.json"
printf '{\n  "id": "%s",\n  "name": "%s",\n  "createdAt": "%s"\n}\n' "$NAME" "$NAME" "$(date -u +%FT%T.000Z)" > "$REPO/$NAME/meta.json"
grep -q '^\.media/' "$REPO/$NAME/.gitignore" || echo ".media/" >> "$REPO/$NAME/.gitignore"

# 2. download the source video (file must be shared "anyone with the link", or use the Drive connector)
ID=$(printf '%s' "$SRC" | sed -E 's#.*/d/([^/?]+).*#\1#; s#.*[?&]id=([^&]+).*#\1#')
mkdir -p "$TMP/src"
curl -sSL -o "$TMP/src/src.mp4" "https://drive.usercontent.google.com/download?id=$ID&export=download&confirm=t"
file "$TMP/src/src.mp4" | grep -qiE 'mp4|iso media|quicktime' || { echo "download is not a video (is the file shared?)"; exit 1; }

# 3. look at the source: one frame every 3 s, 6x4 per sheet
ffmpeg -v error -y -i "$TMP/src/src.mp4" -vf "fps=1/3,scale=270:-1,tile=6x4" "$REPO/$NAME/.media/source-sheet-%d.jpg"

# 4. voice-over: transcribe, find where speech ends, cut the mp3 there
ffmpeg -v error -y -i "$TMP/src/src.mp4" -vn -ac 1 -ar 16000 "$TMP/src/vo16.wav"
python3 -I "$HERE/vo_words.py" "$TMP/src/vo16.wav" "$REPO/$NAME/transcript"
END=$(cat "$REPO/$NAME/transcript/speech_end")
ffmpeg -v error -y -i "$TMP/src/src.mp4" -t "$(echo "$END + 0.9" | bc)" -vn -ac 2 -ar 44100 -b:a 160k \
    -af "afade=t=out:st=$(echo "$END + 0.4" | bc):d=0.5" "$REPO/$NAME/assets/audio/vo.mp3"
echo "created $NAME/  (speech ends at ${END}s -> VO_END ~ $(echo "$END + 0.5" | bc))"
echo "next: read $NAME/.media/source-sheet-*.jpg and $NAME/transcript/, then rewrite $NAME/tools/make_index.py"
