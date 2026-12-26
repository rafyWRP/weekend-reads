"""Check an issue against its plan, then mark its posts as covered.

python scripts/finish.py 2026-12-26-saturday --check    check only
python scripts/finish.py 2026-12-26-saturday            check, record, update the README list
"""
import json, re, sys
from common import *
from build import KINDS
from paper import pdf_name, record_file, text_name

MARK = re.compile(r"<!--\s*post:\s*(\S+)\s*-->")
DOI = re.compile(r"<!--\s*doi:\s*(\S+)\s*-->")
IMG = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
START, END = "<!-- issues:start -->", "<!-- issues:end -->"


def main():
    args = [x for x in sys.argv[1:] if x != "--check"]
    if len(args) != 1:
        print(__doc__); sys.exit(1)
    name, check_only = args[0], "--check" in sys.argv
    plan_file, md_file = PLANS / f"{name}.json", ISSUES / name / "README.md"
    if not plan_file.exists(): die(f"No plan for {name}. Run prepare.py first.")
    if not md_file.exists(): die(f"{md_file} has not been written.")
    plan = [p["post"] for p in json.loads(plan_file.read_text(encoding="utf-8"))["posts"]]
    md = md_file.read_text(encoding="utf-8")
    marks, bad = MARK.findall(md), []
    for u in plan:
        if u not in marks: bad.append(f"missing post: {u}")
    for u in set(marks) - set(plan): bad.append(f"post not in the plan: {u}")
    for u in {u for u in marks if marks.count(u) > 1}: bad.append(f"post listed twice: {u}")
    entries = re.split(r"(?m)^(?=### )", md)[1:]
    dois, notes = {}, []
    low, _ = config()["paper_range"]
    for e in entries:
        title = e.splitlines()[0][4:].strip()
        posts, d = MARK.findall(e), DOI.findall(e)
        if not posts: bad.append(f"entry without a post marker: {title}")
        for u in posts: dois[u] = d[0].lower() if d else ""
        kind = re.search(r"<!--\s*type:\s*(\w+)\s*-->", e)
        if not kind or kind.group(1) not in KINDS: bad.append(f"entry needs a type marker ({', '.join(KINDS)}): {title}")
        elif kind.group(1) == "paper":
            words = len(re.findall(r"\w[\w'’.-]*", re.sub(r"<!--.*?-->|\]\([^)]*\)", " ", e.split("\n## ")[0], flags=re.S)))
            if d and (pdf_name(d[0].lower()).exists() or text_name(d[0].lower()).exists()) and words < low: bad.append(f"too short for a paper read in full ({words} words, at least {low}): {title}")
            if not re.search(r"(?m)^> \*\*", e): notes.append(f"no key number: {title}")
        if d and pdf_name(d[0].lower()).exists() and record_file(d[0].lower()).exists():
            allowed = json.loads(record_file(d[0].lower()).read_text(encoding="utf-8")).get("figures_allowed")
            if allowed and not IMG.search(e) and not re.search(r"<!--\s*no-figure:\s*\S", e):
                bad.append(f"the license allows figures but the entry has none: {title}")
            if not allowed and IMG.search(e): bad.append(f"no open license found, so the figure cannot be published: {title}")
        for alt, src in IMG.findall(e):
            if re.match(r"https?:", src): bad.append(f"figure is hot-linked, save it locally: {title}")
            elif not (md_file.parent / src).exists(): bad.append(f"figure file missing: {src}")
            if not alt.strip(): bad.append(f"figure needs alt text: {title}")
        if IMG.search(e) and not re.search(r"(?i)licen[sc]e:\s*\S", e): bad.append(f"figure without a license line: {title}")
    if re.search(r"\b(TODO|TBD)\b", md): bad.append("unfinished text (TODO or TBD)")
    if bad:
        print("\n".join("  - " + b for b in bad)); die(f"{len(bad)} problem(s) in {name}. Nothing was recorded.")
    if notes: print("\n".join("  note: " + n for n in notes))
    import build
    cfg = config()
    figs, mins = len(IMG.findall(md)), build.minutes(md, cfg)
    print(f"{name}: {len(plan)} posts in {len(entries)} entries, {figs} figures, {mins} min read")
    if not re.search(rf"(?m)^{mins} min read$", md):
        md_file.write_text(re.sub(r"(?m)^\d+ min read$", f"{mins} min read", md, count=1), encoding="utf-8", newline="\n")
    if mins > cfg["target_minutes"] + 5: print(f"  Longer than your {cfg['target_minutes']} minutes. Tighten the longest entries.")
    if check_only: return
    rows = load_progress()
    for r in rows:
        if r["post"] in plan:
            r.update(status="covered", issue=name, doi=dois.get(r["post"], ""))
    save_progress(rows)
    lines = []
    for n, k in sorted(issue_numbers().items(), reverse=True):
        f = ISSUES / n / "README.md"
        t = f.read_text(encoding="utf-8").splitlines()[0].rsplit(":", 1)[-1].strip() if f.exists() else n
        lines.append(f"- [Issue {k}](issues/{n}/README.md): {t}")
    left = sum(r["status"] == "pending" and r["kind"] == "backlog" for r in rows)
    rd = ROOT / "README.md"; s = rd.read_text(encoding="utf-8")
    a, b = s.index(START) + len(START), s.index(END)
    write_atomic(rd, s[:a] + "\n" + "\n".join(lines) + "\n" + s[b:])
    for n in issue_numbers():                              # an earlier issue finished late shifts the numbers
        if (ISSUES / n / "README.md").exists(): build.issue(ISSUES / n / "README.md")
    build.index()
    print(f"Recorded. Backlog left: {left}. Page: issues/{name}/index.html")


if __name__ == "__main__":
    main()
