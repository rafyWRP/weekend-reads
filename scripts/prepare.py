"""Read the newest LinkedIn export and plan the weekend's two issues.

python scripts/prepare.py                  newest export in Downloads, coming weekend
python scripts/prepare.py --export FILE    a specific export
python scripts/prepare.py --no-export      plan from what is already known
python scripts/prepare.py --date 2026-12-26   the Saturday to plan for
"""
import argparse, datetime as dt, json, re
from pathlib import Path
from common import *

PAPER = re.compile(r"doi\.org|\bpaper\b|\bjournal\b|preprint|published|our (new |latest )?(study|article|research)|et al", re.I)


def find_export(cfg):
    folder = Path(cfg.get("downloads_dir") or Path.home() / "Downloads").expanduser()
    files = sorted(folder.glob("linkedin_saved_*.json"), key=lambda p: p.stat().st_mtime)
    if not files:
        die(f"No linkedin_saved_*.json in {folder}. Click the LinkedIn bookmark first, or use --no-export.")
    return files[-1]


def ingest(path, archive, rows):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    items = data.get("items", [])
    if not items:
        die(f"{path} has no posts. Reload the saved-posts page, wait for the list, and export again.")
    if not all(i.get("url") for i in items):
        die(f"{path} is an old or broken export (posts without links). Export again with the current bookmark.")
    known = {r["post"] for r in rows}
    fresh = [i for i in items if i["url"] not in known]
    if len(fresh) == len(items) and known:
        die("None of these posts are known, so the export may have stopped before reaching last week's saves. "
            "Export again with LI Backlog (all).")
    seq = max((r["seq"] for r in rows), default=0)
    for i in reversed(fresh):                              # exports list the newest save first
        seq += 1
        rows.append(dict(seq=seq, kind="new", status="pending", issue="", doi="", post=i["url"]))
    for i in items:                                        # refreshes text without losing older posts
        archive[i["url"]] = {k: i.get(k) for k in ("author", "text", "external_links")}
    return len(items), len(fresh)


def body(text):
    m = re.search(r"\n\d+(m|h|d|w|mo|yr)\s*•[^\n]*\n", text or "")
    return (text[m.end():] if m else text or "").strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--export"); p.add_argument("--no-export", action="store_true"); p.add_argument("--date")
    a = p.parse_args()
    cfg, archive, rows = config(), load_archive(), load_progress()
    if not a.no_export:
        path = a.export or find_export(cfg)
        n, f = ingest(path, archive, rows)
        save_archive(archive); save_progress(rows)
        print(f"Export: {path}\n  {n} posts, {f} not seen before")

    today = dt.date.today()
    if a.date:
        sat = dt.date.fromisoformat(a.date)
        if sat.weekday() != 5:
            die(f"{sat} is not a Saturday.")
    else:
        sat = today - dt.timedelta(1) if today.weekday() == 6 else today + dt.timedelta((5 - today.weekday()) % 7)
    days = [("saturday", sat), ("sunday", sat + dt.timedelta(1))]
    names = [f"{d.isoformat()}-{n}" for n, d in days]
    done = {r["issue"] for r in rows if r["issue"]}
    if all(n in done for n in names):
        die(f"Both issues for {sat} are already finished.")
    plans = [PLANS / f"{n}.json" for n in names]
    started = any(n in done or (ISSUES / n / "README.md").exists() for n in names)
    if started and all(f.exists() for f in plans):         # never change a plan someone is writing from
        print(f"Keeping the existing plan for {sat}. Any newer posts wait for next weekend.")
        for n in names:
            state = "finished" if n in done else "started" if (ISSUES / n / "README.md").exists() else "not started"
            print(f"{n}: {state}")
        return

    pending = sorted((r for r in rows if r["status"] == "pending"), key=lambda r: r["seq"])
    new = [r for r in pending if r["kind"] == "new"]
    old = [r for r in pending if r["kind"] == "backlog"]
    is_paper = lambda r: bool(PAPER.search(archive[r["post"]]["text"] or ""))
    per = int(cfg["backlog_per_issue"])
    split = [[], []]
    turn = 0
    for group in ([r for r in new if is_paper(r)], [r for r in new if not is_paper(r)]):
        for r in group:                                    # share papers and short items evenly
            split[turn % 2].append(r); turn += 1
    PLANS.mkdir(parents=True, exist_ok=True)
    for k, name in enumerate(names):
        chosen = [("new", r) for r in sorted(split[k], key=lambda r: r["seq"])] + \
                 [("backlog", r) for r in old[k * per:(k + 1) * per]]
        posts = []
        for section, r in chosen:
            i = archive[r["post"]]
            posts.append(dict(section=section, looks_like_paper=is_paper(r), post=r["post"], author=i["author"],
                              links=i["external_links"], text=body(i["text"])))
        np = sum(x["looks_like_paper"] for x in posts)
        words = np * cfg["paper_words"] + (len(posts) - np) * cfg["short_words"]
        write_atomic(PLANS / f"{name}.json", json.dumps(dict(issue=name, posts=posts), ensure_ascii=False, indent=1))
        print(f"{name}: {len(split[k])} new + {len(posts) - len(split[k])} backlog, "
              f"about {np} papers, roughly {round(words / cfg['words_per_minute'] + np * 0.5)} min to read")
    left = max(0, len(old) - 2 * per)
    print(f"Backlog after this weekend: {left} posts, about {-(-left // (2 * per))} more weekends")


if __name__ == "__main__":
    main()
