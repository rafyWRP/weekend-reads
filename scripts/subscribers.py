"""Email a new issue to subscribers through Buttondown. GitHub runs this; see .github/workflows/subscribers.yml.

python scripts/subscribers.py            send issues dated today or yesterday that have not been sent
python scripts/subscribers.py --draft    make a draft of the newest issue in Buttondown, send nothing
Needs BUTTONDOWN_API_KEY in the environment. Without it, nothing happens.
"""
import datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo
from common import *

API = "https://api.buttondown.com/v1/emails"


def call(url, data=None, **headers):
    h = {"Authorization": "Token " + os.environ["BUTTONDOWN_API_KEY"].strip(), "Content-Type": "application/json", **headers}
    req = urllib.request.Request(url, json.dumps(data).encode() if data else None, h)
    try:
        with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        die(f"Buttondown answered HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")


def message(name, number):
    c = config(); md = (ISSUES / name / "README.md").read_text(encoding="utf-8")
    date = md.splitlines()[0].rsplit(":", 1)[-1].strip()
    mins = re.search(r"(?m)^\d+ min read$", md)
    url = f"{c['site']}issues/{name}/"
    body = [f"{date}{' · ' + mins.group(0) if mins else ''}", f"**[Read Issue {number}]({url})**"]
    for sec in re.split(r"(?m)^(?=## )", md)[1:]:
        titles = re.findall(r"(?m)^### \d+\.\s*(.+)$", sec)
        if titles: body += ["## " + sec.splitlines()[0][3:].strip(), "\n".join(f"- {t}" for t in titles)]
    return url, dict(subject=f"{c['title'].partition(' - ')[0]}, Issue {number}: {date}",
                     body="<!-- buttondown-editor-mode: plaintext -->\n" + "\n\n".join(body))


def main():
    draft = "--draft" in sys.argv
    if not os.environ.get("BUTTONDOWN_API_KEY", "").strip():
        print("No BUTTONDOWN_API_KEY, so there is no subscriber list yet. Nothing sent."); return
    numbers = {n: k for n, k in issue_numbers().items() if (ISSUES / n / "README.md").exists()}
    if draft:
        name = max(numbers); _, m = message(name, numbers[name])
        call(API, {**m, "status": "draft"}); print(f"Draft of {name} is in Buttondown. Nothing was sent."); return
    today = dt.datetime.now(ZoneInfo("America/New_York")).date()
    due = [n for n in sorted(numbers) if 0 <= (today - dt.date.fromisoformat(n[:10])).days <= 1]
    if not due: print("No issue is due today."); return
    seen, url = [], API                                   # every email that is not a draft counts as sent
    while url:
        r = call(url); seen += [e for e in r["results"] if e.get("status") not in ("draft", "deleted")]; url = r.get("next")
    for n in due:
        link, m = message(n, numbers[n])
        if any(link in (e.get("body") or "") for e in seen): print(f"{n}: already sent"); continue
        call(API, {**m, "status": "about_to_send"}, **{"X-Buttondown-Live-Dangerously": "true", "X-Idempotency-Key": n})
        print(f"{n}: sent to subscribers")


if __name__ == "__main__":
    main()
