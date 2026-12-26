"""Find a paper, read its record and fetch a legal open-access PDF.

python scripts/paper.py find "title, or title plus first author"
python scripts/paper.py get 10.1029/2024ms004415
python scripts/paper.py resolve https://lnkd.in/abc123
python scripts/paper.py access        test which publishers this computer can download from
python scripts/paper.py fetch data/private/links.json      save PDFs from {"doi": "https link"} pairs
python scripts/paper.py collect       rename PDFs dropped in papers/ by the DOI printed inside them
"""
import html, re, sys
from urllib.parse import quote
import json
import requests
from pathlib import Path
from common import *

UA = "hydro-saves/1.0 (personal reading list; mailto:%s)"
OPEN = ("cc0", "cc-by", "public-domain", "pd", "us-gov")


def session():
    email = config().get("contact_email")
    if not email:
        die("Setup is not finished: type /first-setup with your email.")
    s = requests.Session(); s.headers["User-Agent"] = UA % email
    return s, email


def norm_license(x):
    x = (x or "").lower().strip()
    m = re.search(r"creativecommons\.org/(licenses|publicdomain)/([a-z-]+)", x)
    if m:
        return "cc0" if m.group(2) == "zero" else "public-domain" if m.group(1) == "publicdomain" else "cc-" + m.group(2)
    return x


def record(m):
    date = (m.get("issued") or {}).get("date-parts") or [[None]]
    return dict(
        doi=m.get("DOI"), title=" ".join(m.get("title") or []), journal=" ".join(m.get("container-title") or []),
        year=date[0][0], type=m.get("type"),
        authors=[dict(name=f"{x.get('given', '')} {x.get('family', x.get('name', ''))}".strip(),
                      affiliation=[y.get("name") for y in x.get("affiliation", [])]) for x in m.get("author", [])],
        abstract=re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.get("abstract") or ""))).strip() or None,
        licenses=sorted({norm_license(l.get("URL")) for l in m.get("license", [])}))


def find(q):
    s, _ = session()
    r = s.get("https://api.crossref.org/works", params={"query.bibliographic": q, "rows": 4}, timeout=30)
    r.raise_for_status()
    out = []
    for m in r.json()["message"]["items"]:
        x = record(m)
        out.append(dict(doi=x["doi"], title=x["title"], journal=x["journal"], year=x["year"],
                        first_author=x["authors"][0]["name"] if x["authors"] else None))
    print(json.dumps(out, ensure_ascii=False, indent=1))


def pdf_name(doi):
    return PAPERS / (re.sub(r"[^A-Za-z0-9.-]+", "_", doi) + ".pdf")


def record_file(doi):
    return ROOT / "data" / "private" / "records" / (pdf_name(doi).stem + ".json")


WILEY = ("10.1002/", "10.1029/", "10.1111/", "10.1046/")       # includes AGU journals
ELSEVIER = ("10.1016/",)


def is_pdf(r):
    return r.ok and r.content[:1024].lstrip().startswith(b"%PDF")


def wiley(s, doi, token):
    return s.get("https://api.wiley.com/onlinelibrary/tdm/v1/articles/" + quote(doi, safe=""),
                 headers={"Wiley-TDM-Client-Token": token}, timeout=90)


def elsevier(s, doi, key, accept="application/pdf"):
    return s.get("https://api.elsevier.com/content/article/doi/" + quote(doi, safe="/"),
                 headers={"X-ELS-APIKey": key, "Accept": accept}, timeout=90)


def is_preview(doi, data):
    """Without full access, Elsevier answers with page one only instead of an error."""
    if not doi.startswith(ELSEVIER):
        return False
    import pypdfium2
    try:
        d = pypdfium2.PdfDocument(data)
        try: return len(d) < 2
        finally: d.close()
    except pypdfium2.PdfiumError:
        return True


def text_name(doi):
    return pdf_name(doi).with_suffix(".txt")


def elsevier_text(xml):
    """Readable text of an Elsevier article, or None when the reply has no body (abstract only)."""
    import xml.etree.ElementTree as ET
    try:
        root = ET.fromstring(xml)
    except ET.ParseError:
        return None
    tag = lambda e: e.tag.rsplit("}", 1)[-1] if isinstance(e.tag, str) else ""
    flat = lambda e: re.sub(r"\s+", " ", "".join(e.itertext())).strip()
    if not any(tag(e) == "sections" for e in root.iter()):
        return None
    out = []

    def walk(e):
        t = tag(e)
        if t in ("bibliography", "coredata", "objects"): return
        if t == "section-title": out.append("\n## " + flat(e))
        elif t in ("figure", "table"): out.append(f"[{t}] " + flat(e))
        elif t in ("para", "simple-para"): out.append(flat(e))
        else:
            for c in e: walk(c)

    walk(root)
    text = "\n".join(x for x in out if x.strip())
    return text if len(text.split()) > 800 else None


ARXIV = "10.48550/arxiv."


def datacite(s, doi):
    """arXiv and Zenodo DOIs are not in Crossref."""
    r = s.get("https://api.datacite.org/dois/" + quote(doi, safe="/"), timeout=30)
    if not r.ok:
        return None
    a = r.json()["data"]["attributes"]
    text = [d.get("description") for d in a.get("descriptions") or [] if d.get("descriptionType") == "Abstract"]
    return dict(doi=doi, title=" ".join(t.get("title", "") for t in (a.get("titles") or [])[:1]), journal=a.get("publisher"),
                year=a.get("publicationYear"), type=(a.get("types") or {}).get("resourceTypeGeneral"),
                authors=[dict(name=c.get("name"), affiliation=[x if isinstance(x, str) else x.get("name") for x in c.get("affiliation") or []])
                         for c in a.get("creators") or []],
                abstract=re.sub(r"\s+", " ", text[0]).strip() if text else None,
                licenses=sorted({norm_license(x.get("rightsUri")) for x in a.get("rightsList") or []}))


def official(s, doi, cfg):
    """Publisher API for this DOI: (name, function) or (name, None) when its key is missing."""
    if doi.startswith(ARXIV):
        return "arXiv", lambda: s.get("https://arxiv.org/pdf/" + doi[len(ARXIV):], timeout=90)
    if doi.startswith(WILEY):
        t = cfg.get("wiley_token"); return "Wiley API", (lambda: wiley(s, doi, t)) if t else None
    if doi.startswith(ELSEVIER):
        k = cfg.get("elsevier_key"); return "Elsevier API", (lambda: elsevier(s, doi, k)) if k else None
    return None, None


def landing_pdf(s, url):
    """Many journals name their open PDF in a page tag meant for Google Scholar."""
    r = s.get(url, timeout=45)
    m = re.search(r'<meta[^>]+name=["\']citation_pdf_url["\'][^>]*>', r.text, re.I) if r.ok else None
    h = re.search(r'content=["\']([^"\']+)', m.group(0)) if m else None
    return html.unescape(h.group(1)) if h else None


def download(s, doi, locs, cfg):
    tried = []

    def attempt(name, fn):
        try:
            r = fn()
        except requests.RequestException as e:
            tried.append(f"{name}: {type(e).__name__}"); return None
        if r is not None and is_pdf(r):
            if not is_preview(doi, r.content): return r.content
            status = r.headers.get("X-ELS-Status")
            tried.append(f"{name}: first page only" + (f" ({status})" if status else "")); return None
        tried.append(f"{name}: " + ("no PDF" if r is None or r.ok else f"HTTP {r.status_code}"))

    name, fn = official(s, doi, cfg)
    if fn:
        b = attempt(name, fn)
        if b: return b, name, tried
    elif name:
        tried.append(f"{name}: no key in config.local.json")
    for l in locs:
        url = l.get("url_for_pdf")
        if url:
            b = attempt(url.split("/")[2], lambda: s.get(url, timeout=60))
            if b: return b, url, tried
    for l in locs:
        page = l.get("url_for_landing_page")
        if page:
            def via():
                u = landing_pdf(s, page); return s.get(u, timeout=60) if u and u.startswith("http") else None
            b = attempt("page " + page.split("/")[2], via)
            if b: return b, page, tried
    return None, None, tried


def get(doi):
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", doi.strip(), flags=re.I).lower()
    s, email = session()
    r = s.get("https://api.crossref.org/works/" + quote(doi, safe=""), timeout=30)
    rec = record(r.json()["message"]) if r.ok else datacite(s, doi) or dict(doi=doi, licenses=[], note="Not found in Crossref or DataCite")
    seen = [p["issue"] for p in load_progress() if p["doi"] and p["doi"].lower() == doi]
    rec["already_covered_in"] = seen or None
    u = s.get("https://api.unpaywall.org/v2/" + quote(doi, safe="/"), params={"email": email}, timeout=30)
    locs = []
    if u.ok:
        j = u.json(); best = j.get("best_oa_location")
        locs = ([best] if best else []) + [l for l in j.get("oa_locations") or [] if l != best]
    rec["open_access"] = bool(locs)
    lic = [norm_license(l.get("license")) for l in locs if l.get("license")] + rec["licenses"]
    rec["license"] = next((l for l in lic if l.startswith(OPEN)), None)
    rec["figures_allowed"] = bool(rec["license"])
    PAPERS.mkdir(exist_ok=True)
    out, txt = pdf_name(doi), text_name(doi)
    if out.exists() and is_preview(doi, out.read_bytes()):
        out.unlink()                                         # a one-page preview saved by an earlier version
    if not out.exists():
        cfg = config()
        data, source, tried = download(s, doi, locs, cfg)
        if data:
            out.write_bytes(data); rec["pdf_source"] = source
        elif doi.startswith(ELSEVIER) and cfg.get("elsevier_key") and not txt.exists():
            try:
                x = elsevier(s, doi, cfg["elsevier_key"], "text/xml"); body = elsevier_text(x.content) if x.ok else None
                if body: write_atomic(txt, body)
                else: tried.append("Elsevier text: " + ("no full text" if x.ok else f"HTTP {x.status_code}"))
            except requests.RequestException as e:
                tried.append(f"Elsevier text: {type(e).__name__}")
        rec["tried"] = tried or None
    rec["pdf"] = str(out.relative_to(ROOT)) if out.exists() else None
    rec["full_text"] = str(txt.relative_to(ROOT)) if txt.exists() and not rec["pdf"] else None
    if rec["full_text"]:
        rec["next"] = "No PDF, but full_text holds the whole article without its figures. Read it as the paper."
    elif not rec["pdf"]:
        rec["next"] = "Add this DOI to the Undermind batch. If that has no PDF either, use the abstract."
    write_atomic(record_file(doi), json.dumps(rec, ensure_ascii=False, indent=1))
    print(json.dumps(rec, ensure_ascii=False, indent=1))


def fetch(path):
    f = Path(path)
    links = json.loads(f.read_text(encoding="utf-8"))
    s = requests.Session(); s.headers["User-Agent"] = "weekend-reads/1.0"
    for doi, url in links.items():
        out = pdf_name(doi.lower())
        if out.exists():
            print(f"{doi}: already have it"); continue
        if not url.startswith("https://"):
            print(f"{doi}: skipped, not an https link"); continue
        try:
            r = s.get(url, timeout=120)
        except requests.RequestException as e:
            print(f"{doi}: {type(e).__name__}"); continue
        if is_pdf(r) and is_preview(doi.lower(), r.content):
            print(f"{doi}: first page only, not saved")
        elif is_pdf(r):
            PAPERS.mkdir(exist_ok=True); out.write_bytes(r.content); print(f"{doi}: saved {out.relative_to(ROOT)}")
        else:
            print(f"{doi}: no PDF (HTTP {r.status_code}). Links expire quickly, so ask for a new one.")
    f.unlink()                                              # the links are private and short-lived


def access():
    s, _ = session(); cfg = config()
    for doi in ("10.1029/2024ms004415", "10.1016/j.jhydrol.2026.136246"):
        name, fn = official(s, doi, cfg)
        if not fn:
            print(f"{name}: no key yet"); continue
        try:
            r = fn()
            if is_pdf(r) and is_preview(doi, r.content):
                x = elsevier(s, doi, cfg["elsevier_key"], "text/xml")
                full = x.ok and elsevier_text(x.content)
                print(f"{name}: PDF is first page only; " + ("full text without figures works" if full else "full text is not available either"))
                print(f"  Elsevier's status: {r.headers.get('X-ELS-Status') or 'none given'}")
            else:
                print(f"{name}: " + ("working" if is_pdf(r) else f"not working (HTTP {r.status_code})"))
        except requests.RequestException as e:
            print(f"{name}: could not connect ({type(e).__name__})")


def collect():
    import pdfplumber
    for f in sorted(PAPERS.glob("*.pdf")):
        if f.name.startswith("10."):
            continue
        try:
            with pdfplumber.open(f) as d:
                text = " ".join((p.extract_text() or "") for p in d.pages[:2])
        except Exception:
            print(f"{f.name}: could not be read"); continue
        m = re.search(r"\b10\.\d{4,9}/[^\s\"<>]+", text)
        if not m:
            print(f"{f.name}: no DOI found inside"); continue
        doi = m.group(0).rstrip(".,;)]").lower(); new = pdf_name(doi)
        if new.exists():
            print(f"{f.name}: already have {doi}"); continue
        f.rename(new); print(f"{f.name} -> {new.name}")


def resolve(url):
    if not re.match(r"https://lnkd\.in/", url):
        die("resolve only expands lnkd.in short links.")
    s, _ = session()
    r = s.get(url, timeout=30, allow_redirects=False)
    target = r.headers.get("Location")
    if not target:
        m = re.search(r'<a[^>]+external_url_click[^>]*>', r.text)
        h = re.search(r'href="([^"]+)"', m.group(0)) if m else None
        target = html.unescape(h.group(1)) if h else None
    print(target or "Could not expand this link. Search for the title instead.")


if __name__ == "__main__":
    cmds, plain = dict(find=find, get=get, resolve=resolve, fetch=fetch), dict(access=access, collect=collect)
    a = sys.argv[1:]
    if not (len(a) == 2 and a[0] in cmds or len(a) == 1 and a[0] in plain):
        print(__doc__); sys.exit(1)
    try:
        cmds[a[0]](a[1]) if len(a) == 2 else plain[a[0]]()
    except requests.RequestException as e:
        die(f"Network problem: {e}")
