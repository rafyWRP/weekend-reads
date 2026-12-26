"""Turn an issue's README.md into a styled page.

python scripts/build.py issues/2026-12-26-saturday      one issue
python scripts/build.py data/private/sample             the sample
python scripts/build.py                                 every issue and the front page
"""
import html, re, sys
from pathlib import Path
import markdown
from common import *

CSS = (Path(__file__).parent / "style.css")
esc = html.escape


def render(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S).replace("<", "&lt;")      # no raw HTML from outside sources
    out = markdown.markdown(md, extensions=["smarty", "tables"])
    return re.sub(r'(href|src)="\s*(?:javascript|data|vbscript):[^"]*"', r'\1="#"', out, flags=re.I)


def page(title, body):
    c = config()
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title>
<meta name="description" content="{esc(c['tagline'])}">{FONT}<style>{CSS.read_text(encoding="utf-8")}</style></head><body>{body}</body></html>'''


def minutes(md, c):
    """Reading time of the entries, with half a minute for each figure."""
    b = md[md.find("\n## "):]
    words = len(re.findall(r"\w[\w'’.-]*", re.sub(r"<!--.*?-->|\]\([^)]*\)", " ", b, flags=re.S)))
    return max(1, round(words / c["words_per_minute"] + 0.5 * len(re.findall(r"!\[", b))))


def subscribe(c):
    """The email sign-up button, shown once config.json has a Buttondown username."""
    u = c.get("buttondown", "").strip()
    return f'<p class="subscribe"><a href="https://buttondown.com/{esc(u)}">Subscribe by email</a></p>' if u else ""


KINDS = {"paper": "Paper", "data": "Data", "tool": "Tool", "job": "Job", "event": "Event", "news": "News"}
FONT = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/figtree@5/index.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/figtree@5/wght-italic.css">'


def banner(c, day, link=""):
    """The illustrated header: morning on Saturday, sunset on Sunday."""
    tree = lambda x, y, s: f'<path d="M{x} {y - 46 * s}l{15 * s} {24 * s}h{-6 * s}l{12 * s} {22 * s}h{-42 * s}l{12 * s} {-22 * s}h{-6 * s}z"/>'
    trees = "".join(tree(*t) for t in ((70, 366, 1.25), (122, 360, .95), (208, 362, 1.1), (1010, 364, 1.2), (1064, 354, .95), (1130, 352, 1.35)))
    big, _, small = c["title"].partition(" - ")
    name = f'<a href="{link}">{esc(big)}</a>' if link else esc(big)
    return f'''<header class="{day}"><svg class="land" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="1200" height="420" class="sky"/><circle cx="905" cy="226" r="62" class="sun"/>
<path class="cloud" transform="translate(24 36)" d="M985 92h112a17 17 0 0 0-6-33 31 31 0 0 0-57-9 23 23 0 0 0-36 14 14 14 0 0 0-13 28z"/><path class="n1" transform="translate(0 48)" d="M0 262C130 190 230 214 340 236S560 150 690 204s190 44 300 6 160-20 210 0V420H0z"/>
<path class="n2" transform="translate(0 26)" d="M0 312c140-62 280-52 420-14s230 10 330-16 290-66 450 8V420H0z"/><path class="river" transform="translate(0 80) scale(1 .81)" d="M742 284c-46 16-120 20-116 40s96 16 88 42-190 26-250 54h470c-12-34-96-40-104-62s70-34 42-52-90-10-130-22z"/>
<path class="n3" d="M0 356c120-30 250-22 372 10 60 16 78 36 92 54H0zM1200 334c-120-14-236 6-300 40-26 14-16 32 34 46h266z"/><g class="trees">{trees}</g><path class="birds" transform="translate(28 20)" d="M948 148q12-12 22 0q10-12 22 0M1004 172q9-9 17 0q8-9 17 0"/></svg>
<div class="wrap"><h1>{name}</h1><p>{esc(small)}</p><p class="by"><b>{esc(c["author"])}</b><span>{esc(c.get("role", ""))}</span></p></div></header>'''


def key_number(b):
    """> **21 of 23** gauges where the new model won   becomes the large number above an entry."""
    m = re.search(r"<blockquote>\s*<p><strong>(.*?)</strong>\s*(.*?)</p>\s*</blockquote>", b, flags=re.S)
    if not m: return "", b
    return f'<p class="num"><strong>{m.group(1)}</strong><span>{m.group(2)}</span></p>', b[:m.start()] + b[m.end():]


def issue(md_file):
    c = config(); md_file = Path(md_file); md = md_file.read_text(encoding="utf-8")
    h1 = md.splitlines()[0].lstrip("# ").strip()
    date = h1.rsplit(":", 1)[-1].strip()
    toc, main, k = [], [], 0
    for sec in re.split(r"(?m)^(?=## )", md)[1:]:
        head = sec.splitlines()[0][3:].strip()
        toc.append(f"<h2>{esc(head)}</h2><ol>"); main.append(f"<h2>{esc(head)}</h2>")
        for e in re.split(r"(?m)^(?=### )", sec)[1:]:
            k += 1
            first, _, rest = e.partition("\n")
            t = re.sub(r"^\d+\.\s*", "", first[4:].strip())
            m = re.search(r"<!--\s*type:\s*(\w+)\s*-->", rest)
            kind = m.group(1).lower() if m and m.group(1).lower() in KINDS else "paper" if "<!-- doi:" in rest else "news"
            num, b = key_number(render(rest))
            b = re.sub(r"<p>(<img [^>]+>)</p>\s*<p><em>(.*?)</em></p>", r"<figure>\1<figcaption>\2</figcaption></figure>", b, flags=re.S)
            b = re.sub(r"<p>(<a [^>]*>[^<]*</a>(?:\s*·\s*<a [^>]*>[^<]*</a>)*)</p>\s*$", lambda m: '<p class="links">' + re.sub(r"\s*·\s*", " ", m.group(1)) + "</p>", b)
            tt = re.sub(r"^<p>|</p>$", "", render(t))
            toc.append(f'<li class="{kind}"><a href="#e{k}">{re.sub("<[^>]+>", "", tt)}</a></li>')
            main.append(f'<article id="e{k}" class="{kind}"><div class="top"><span class="tag">{KINDS[kind]}</span><h3>{tt}</h3>{num}</div>{b}</article>')
        toc.append("</ol>")
    num = issue_numbers().get(md_file.parent.name) if md_file.parent.parent == ISSUES else None
    label = f"Issue {num}" if num else ""
    day = "sunday" if date.lower().startswith("sunday") else "saturday"
    link = "../../index.html" if md_file.parent.parent == ISSUES else ""
    body = f'''{banner(c, day, link)}<div class="wrap"><p class="date"><b>{label or esc(date)}</b>{f" <span>{esc(date)}</span>" if label else ""} <span>{minutes(md, c)} min read</span></p>{subscribe(c)}
<nav aria-label="Contents">{"".join(toc)}</nav><main>{"".join(main)}</main></div>'''
    out = md_file.parent / "index.html"
    write_atomic(out, page(f"{c['title']}: {label or date}", body)); print(f"Built {out}")
    return out


def index():
    c = config(); items = []
    for n, k in sorted(issue_numbers().items(), reverse=True):
        f = ISSUES / n / "README.md"
        if not f.exists(): continue
        md = f.read_text(encoding="utf-8"); t = md.splitlines()[0].rsplit(":", 1)[-1].strip()
        items.append(f'<li><a href="issues/{n}/index.html">Issue {k}</a> <span>{esc(t)}</span> <span>{minutes(md, c)} min read</span></li>')
    body = f'''{banner(c, "saturday")}<div class="wrap"><p class="date">{esc(c['tagline'])}.</p>{subscribe(c)}
<main><ul class="issues">{"".join(items) or "<li>The first issue is on its way.</li>"}</ul></main></div>'''
    write_atomic(ROOT / "index.html", page(c["title"], body)); (ROOT / ".nojekyll").touch(); print("Built index.html")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        f = Path(sys.argv[1]); f = f / "README.md" if f.is_dir() else f
        if not f.exists(): die(f"{f} not found.")
        issue(f.resolve())
    else:
        for d in sorted(ISSUES.glob("*/README.md")): issue(d)
        index()
