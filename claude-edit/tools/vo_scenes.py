# Syafiq Gold animated voice-over scenes. exec'd by tools/build.py when edit.json has "voSources".
# core (background, captions, watermark, helpers) -> this video's beats (tools/beats.py) -> tail
# (lower-third, hook flash, light sweeps, SFX merge). Only tools/beats.py changes per video.
import os as _os
for _f in ("style/vo_core.py", "beats.py", "style/vo_tail.py"):
    exec(open(_os.path.join(ROOT, "tools", _f), encoding="utf8").read())
