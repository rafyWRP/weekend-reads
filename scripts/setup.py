"""One-time setup: python scripts/setup.py --email you@example.com [--downloads FOLDER]"""
import argparse, json
from pathlib import Path
from common import *

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--email"); p.add_argument("--downloads")
a = p.parse_args()
print("Checking Python packages...")
missing = []
for m in ("requests", "markdown", "pdfplumber", "pypdfium2", "PIL"):
    try: __import__(m)
    except ImportError: missing.append(m)
if missing: die("Missing: " + ", ".join(missing) + ". Run: python -m pip install -r requirements.txt")
import requests

c = json.loads(LOCAL.read_text(encoding="utf-8")) if LOCAL.exists() else {}
e = (a.email or c.get("contact_email", "")).strip()
if "@" not in e: die("Pass --email. It is sent only to Crossref and Unpaywall.")
f = (a.downloads or c.get("downloads_dir") or str(Path.home() / "Downloads")).strip().strip('"')
if not Path(f).expanduser().is_dir(): die(f"{f} is not a folder. Pass --downloads with the folder your browser saves to.")
write_atomic(LOCAL, json.dumps({"wiley_token": "", "elsevier_key": "", **c, "contact_email": e, "downloads_dir": f}, indent=1))
print(f"Saved config.local.json (kept out of GitHub). Downloads folder: {f}")
doi = "10.5194/hess-30-5857-2026"
for name, url, par in (("Crossref", "https://api.crossref.org/works/" + doi, None), ("Unpaywall", "https://api.unpaywall.org/v2/" + doi, {"email": e})):
    try:
        r = requests.get(url, params=par, timeout=30); print(f"{name}: {'OK' if r.ok else 'returned ' + str(r.status_code)}")
    except requests.RequestException as x: print(f"{name}: could not connect ({type(x).__name__})")
print(f"Known posts: {len(load_progress())}. Setup is done.")
