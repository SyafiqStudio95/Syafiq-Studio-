#!/usr/bin/env python3
"""Find a personal e-mail address on screen in the baked screen-recording runs (OCR, 2 fps)
and write transcript/email_hits.json (git-ignored). Then tools/blur_email.py blurs those boxes.
    python3 tools/find_email.py <pattern regex> r1 r2 ...
"""
import subprocess, sys, os, json, re, glob, tempfile
os.environ["OMP_THREAD_LIMIT"] = "1"  # tesseract threads fight the pool and crawl otherwise
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pat = re.compile(sys.argv[1], re.I)
out_p = os.path.join(ROOT, "transcript", "email_hits.json")
out = json.load(open(out_p)) if os.path.exists(out_p) else {}
FPS = 2
def ocr(f):
    r = subprocess.run(["tesseract", f, "-", "--psm", "11", "tsv"], capture_output=True, text=True).stdout
    t = (int(os.path.basename(f)[1:6]) - 1) / FPS
    hits = []
    for line in r.splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 12 and pat.search(p[11]):
            x, y, w, h = map(int, p[6:10]); hits.append([t, x + 162, y + 150, w, h])
    return hits
for run in sys.argv[2:]:
    d = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, f"assets/video/aroll_{run}.mp4"), "-vf", f"fps={FPS},crop=756:1680:162:150", f"{d}/f%05d.png"], check=True)
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(ocr, sorted(glob.glob(f"{d}/*.png"))))
    out[run] = [h for r in res for h in r]
    json.dump(out, open(out_p, "w"))
    print(run, len(out[run]), sorted(set(h[0] for h in out[run])), flush=True)
