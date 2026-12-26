"""Find and crop figures from a paper PDF.

python scripts/figures.py list papers/x.pdf
python scripts/figures.py crop papers/x.pdf 3 issues/2026-12-26-saturday/figures/05-fig3.png
python scripts/figures.py crop papers/x.pdf 3 out.png --page 6 --box 50 80 540 400     (x0 top x1 bottom, in points)
python scripts/figures.py crop papers/x.pdf 3 out.png --page 6 --region 70 155 351 846  (Undermind's top left bottom right, 0-1000)
"""
import argparse, json, re
from pathlib import Path
import pdfplumber
import pypdfium2 as pdfium
from common import *

FIG = re.compile(r"^(?:Fig(?:ure)?\.?|FIG(?:URE)?\.?)$")
JOINED = re.compile(r"^(?:Fig(?:ure)?\.?|FIG(?:URE)?\.?)(\d+)([.:|)]?)$")
NUM = re.compile(r"^(\d+)([.:|)]?)$")
GAP = 11                                                    # points between columns, wider than a word space


def lines(page):
    """Text runs split at column gaps, so two-column pages read correctly."""
    rows = []
    for w in sorted(page.extract_words(), key=lambda w: (w["bottom"], w["x0"])):
        for r in reversed(rows[-6:]):
            if abs(r[0]["bottom"] - w["bottom"]) < 3:
                r.append(w); break
        else:
            rows.append([w])
    out = []
    for r in rows:
        r.sort(key=lambda w: w["x0"])
        run = [r[0]]
        for w in r[1:]:
            if w["x0"] - run[-1]["x1"] > GAP:
                out.append(run); run = [w]
            else:
                run.append(w)
        out.append(run)
    return out


def captions(page):
    out = []
    for run in lines(page):
        t = [w["text"] for w in run]
        m, rest = JOINED.match(t[0]), t[1:]
        if not m and len(t) > 1 and FIG.match(t[0]):
            m, rest = NUM.match(t[1]), t[2:]
        if not m or not (m.group(2) or not rest or rest[0][:1].isupper() or rest[0][:1] in "|(-\u2013\u2014"):
            continue                                        # skips body text such as "Figure 1 shows"
        out.append(dict(n=int(m.group(1)), x0=run[0]["x0"], x1=run[-1]["x1"], top=min(w["top"] for w in run),
                        bottom=max(w["bottom"] for w in run), text=" ".join(t)))
    return out


def suggest(page, cap, caps):
    W, H = page.width, page.height
    over = lambda a, x0, x1: min(a["x1"], x1) - max(a["x0"], x0) > 0
    floor = max([c["bottom"] for c in caps if c["bottom"] < cap["top"] - 5 and over(c, cap["x0"], cap["x1"])], default=0)
    cx0, cx1 = min(cap["x0"], W / 2) if cap["x0"] < W / 2 else W / 2, max(cap["x1"], W / 2) if cap["x0"] < W / 2 else W
    objs = []                                               # short captions still match a figure in their column
    for o in page.images + page.curves + page.rects + page.lines:
        w, h = o["x1"] - o["x0"], o["bottom"] - o["top"]
        if w > 0.97 * W and h > 0.97 * H:
            continue                                        # page background
        if o["bottom"] < 0.085 * H and h < 36:
            continue                                        # journal logo or rule in the page header
        if o["bottom"] <= cap["top"] + 4 and o["top"] >= floor - 2:
            objs.append(o)
    objs.sort(key=lambda o: -o["bottom"])                   # nearest the caption first
    seed = next((o for o in objs if over(o, cx0, cx1) and o["bottom"] - o["top"] > 15), None)
    if not seed:
        return None
    x0, top, x1, bot = seed["x0"], seed["top"], seed["x1"], seed["bottom"]
    grew = True
    while grew:                                             # join pieces that touch or nearly touch
        grew = False
        for o in objs:
            inside = o["x0"] >= x0 and o["x1"] <= x1 and o["top"] >= top and o["bottom"] <= bot
            if not inside and o["x1"] > x0 - 30 and o["x0"] < x1 + 30 and o["bottom"] > top - 40 and o["top"] < bot + 40:
                x0, top, x1, bot = min(x0, o["x0"]), min(top, o["top"]), max(x1, o["x1"]), max(bot, o["bottom"]); grew = True
    if x1 - x0 < 60 or bot - top < 40:
        return None
    mid = W / 2                                             # keep a one-column figure inside its column
    lo, hi = (0, mid) if x1 <= mid + 6 else (mid, W) if x0 >= mid - 6 else (0, W)
    bx = (x0, top, x1, bot)
    for run in lines(page):                                 # axis labels just outside the frame
        r = dict(x0=run[0]["x0"], x1=run[-1]["x1"], top=min(w["top"] for w in run), bottom=max(w["bottom"] for w in run))
        if r["bottom"] < 0.085 * H and top > r["bottom"]:
            continue                                        # running header text
        if r["bottom"] <= cap["top"] and r["x0"] >= lo and r["x1"] <= hi and r["x1"] > bx[0] - 28 and r["x0"] < bx[2] + 28 \
                and r["bottom"] > bx[1] - 10 and r["top"] < bx[3] + 28:
            x0, top, x1, bot = min(x0, r["x0"]), min(top, r["top"]), max(x1, r["x1"]), max(bot, r["bottom"])
    return [round(v, 1) for v in (max(lo, x0 - 6), max(0, top - 6), min(hi, x1 + 6), min(cap["top"] - 1, bot + 6))]


def scan(pdf):
    res = []
    with pdfplumber.open(pdf) as d:
        for k, page in enumerate(d.pages):
            caps = captions(page)
            for c in caps:
                res.append(dict(figure=c["n"], page=k + 1, page_size=[page.width, page.height], caption=c["text"][:160], box=suggest(page, c, caps)))
    return res


def crop(pdf, n, out, page=None, box=None):
    if box is None:
        hits = [r for r in scan(pdf) if r["figure"] == n and r["box"] and (page is None or r["page"] == page)]
        if not hits:
            die(f"No automatic crop for figure {n}. View the page, then pass --page and --box.")
        page, box = hits[0]["page"], hits[0]["box"]
    elif page is None:
        die("--box needs --page.")
    d = pdfium.PdfDocument(pdf)
    if not 1 <= page <= len(d):
        die(f"Page {page} is out of range (1 to {len(d)}).")
    x0, top, x1, bot = box
    if x1 <= x0 or bot <= top:
        die("The box is empty.")
    s = min(300 / 72, 1600 / (x1 - x0))
    im = d[page - 1].render(scale=s).to_pil().convert("RGB")
    im = im.crop((int(x0 * s), int(top * s), int(x1 * s), int(bot * s)))
    out = Path(out); out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True)
    print(json.dumps(dict(saved=str(out), page=page, box=box, pixels=im.size, kb=out.stat().st_size // 1024)))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("list"); a.add_argument("pdf")
    b = s.add_parser("crop"); b.add_argument("pdf"); b.add_argument("figure", type=int); b.add_argument("out")
    b.add_argument("--region", type=float, nargs=4); b.add_argument("--page", type=int); b.add_argument("--box", type=float, nargs=4)
    x = p.parse_args()
    if not Path(x.pdf).exists():
        die(f"{x.pdf} not found.")
    if x.cmd == "list":
        r = scan(x.pdf)
        print(json.dumps(r, ensure_ascii=False, indent=1) if r else "No figure captions found. View the pages directly.")
    else:
        if x.region:
            if not x.page: die("--region needs --page.")
            with pdfplumber.open(x.pdf) as d:
                g = d.pages[x.page - 1]; t, l, b, r = (v / 1000 for v in x.region)
                x.box = [l * g.width, t * g.height, r * g.width, b * g.height]
        crop(x.pdf, x.figure, x.out, x.page, x.box)
