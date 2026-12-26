"""Shared paths and helpers. Every script runs from anywhere: paths are relative to the repo."""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "data" / "private" / "archive.json"     # full post text, never committed
PROGRESS = ROOT / "data" / "progress.csv"                 # committed: what is covered and where
PLANS = ROOT / "data" / "private" / "plans"
ISSUES = ROOT / "issues"
PAPERS = ROOT / "papers"                                  # PDFs, never committed
CONFIG = ROOT / "config.json"
LOCAL = ROOT / "config.local.json"                        # your email, never committed
FIELDS = ["seq", "kind", "status", "issue", "doi", "post"]

for s in (sys.stdout, sys.stderr):
    if hasattr(s, "reconfigure"):
        s.reconfigure(encoding="utf-8")


def die(msg):
    print("STOP: " + msg, file=sys.stderr)
    sys.exit(1)


def config():
    c = json.loads(CONFIG.read_text(encoding="utf-8"))
    if LOCAL.exists():
        c.update(json.loads(LOCAL.read_text(encoding="utf-8")))
    return c


def load_archive():
    if "worktrees" in ROOT.parts:
        die("This session is running in a git worktree, which has no saved posts. Start a new session with Worktree turned off.")
    if not ARCHIVE.exists():
        die(f"{ARCHIVE} is missing. Restore it from the setup zip, or re-export your saved posts.")
    return json.loads(ARCHIVE.read_text(encoding="utf-8"))


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(path)


def save_archive(a):
    write_atomic(ARCHIVE, json.dumps(a, ensure_ascii=False, indent=1))


def load_progress():
    with open(PROGRESS, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["seq"] = int(r["seq"])
    return rows


def issue_numbers():
    """Finished issues in date order, numbered from 1: {"2026-12-26-saturday": 1, ...}"""
    return {n: k for k, n in enumerate(sorted({r["issue"] for r in load_progress() if r["issue"]}), 1)}


def save_progress(rows):
    import io
    b = io.StringIO()
    w = csv.DictWriter(b, FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(sorted(rows, key=lambda r: r["seq"]))
    write_atomic(PROGRESS, b.getvalue())
