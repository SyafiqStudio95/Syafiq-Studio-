#!/usr/bin/env bash
# Apply a saved editing style to a project made by toolkit/new_project.sh.
#   toolkit/apply_style.sh <project> [style=syafiq-gold] [vo source, e.g. c2]
# Copies the style's tools (tools/style/, tools/vo_scenes.py), a starting tools/beats.py (example
# beats to rewrite), the logo images and a thumbnail template, and merges theme + grade (+ lower-third,
# + voSources/vo/tail when a VO source is given) into <project>/edit.json. Never overwrites an
# existing tools/beats.py or thumbnail/thumb.html.
set -euo pipefail
NAME=${1:?project}; STYLE=${2:-syafiq-gold}; VO=${3:-}
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$HERE"); S="$HERE/styles/$STYLE"
[ -d "$S" ] || { echo "no style $S"; exit 1; }
cd "$REPO/$NAME"
mkdir -p tools/style assets/images thumbnail
cp "$HERE/project-tools/build.py" tools/build.py
cp "$S"/tools/vo_core.py "$S"/tools/vo_tail.py tools/style/
cp "$S"/tools/vo_scenes.py tools/
[ -f tools/beats.py ] || cp "$S/beats.example.py" tools/beats.py
cp "$S"/assets/images/* assets/images/
[ -f thumbnail/thumb.html ] || cp "$S/thumbnail/thumb.example.html" thumbnail/thumb.html
python3 - "$S/style.json" "$VO" <<'PY'
import json, os, sys
P = json.load(open(sys.argv[1])); vo = sys.argv[2]
E = json.load(open("edit.json")) if os.path.exists("edit.json") else {}
E["theme"] = P["theme"]; E["grade"] = P["grade"]; E["style"] = P["style"]
if vo:
    E["voSources"] = [vo]; E["vo"] = dict(P["vo"], src=vo); E["tail"] = dict(P["tail"], src=vo)
json.dump(E, open("edit.json", "w"), indent=1, ensure_ascii=False)
PY
echo "style $STYLE applied to $NAME. Next: rewrite tools/beats.py for this script, set style.lower3 times, edit thumbnail/thumb.html"
