"""Verify DOIs against the public Crossref API and print APA 7th style references.

Usage:
    python verify_doi.py 10.1029/2007JD009214 [10.xxxx/yyyy ...]
    python verify_doi.py --file dois.txt [--json]
    python verify_doi.py --query "title or authors" [--rows 5]

The request identifies itself with a generic client name and carries no personal
data. Exit code is 0 when every DOI resolves and 1 otherwise. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.crossref.org/works/"
USER_AGENT = "verify-doi-script/1.0"
DOI_RE = re.compile(r"10\.\d{4,9}/\S+")


def clean_doi(raw: str) -> str:
    """Return the bare DOI from a DOI string or doi.org URL (empty when none is found)."""
    match = DOI_RE.search(urllib.parse.unquote(raw.strip()))
    if not match:
        return ""
    doi = match.group(0).rstrip(".,;\"'>]")
    while doi.endswith(")") and doi.count(")") > doi.count("("):
        doi = doi[:-1]
    return doi


def fetch(doi: str, timeout: float = 20.0) -> dict:
    """Return the Crossref record for a DOI, retrying once when the service is busy."""
    request = urllib.request.Request(
        API + urllib.parse.quote(doi, safe="/"), headers={"User-Agent": USER_AGENT}
    )
    for attempt in (0, 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.load(response)["message"]
        except urllib.error.HTTPError as exc:
            if attempt == 0 and (exc.code == 429 or exc.code >= 500):
                time.sleep(3)
                continue
            raise
    raise RuntimeError("unreachable")


def _initials(given: str) -> str:
    parts = [p for p in re.split(r"\s+", given.strip()) if p]
    return " ".join("-".join(f"{s[0]}." for s in p.split("-") if s) for p in parts)


def format_authors(authors: list[dict]) -> str:
    """Format the author list in APA 7th style (up to 20 names)."""
    names = []
    for author in authors:
        if author.get("family"):
            initials = _initials(author.get("given", ""))
            names.append(f"{author['family']}, {initials}" if initials else author["family"])
        elif author.get("name"):
            names.append(author["name"])
    if not names:
        return "[no author in Crossref]"
    if len(names) == 1:
        return names[0]
    if len(names) > 20:
        return ", ".join(names[:19]) + ", ... " + names[-1]
    return ", ".join(names[:-1]) + ", & " + names[-1]


def format_apa(record: dict) -> str:
    """Format a Crossref record as an APA 7th style journal reference."""
    parts = (record.get("issued") or {}).get("date-parts") or [[None]]
    year = parts[0][0] if parts and parts[0] and parts[0][0] else "n.d."
    title = " ".join((record.get("title") or ["[no title]"])[0].split()).rstrip(".")
    journal = (record.get("container-title") or [""])[0]
    source = f"*{journal}*" if journal else record.get("publisher", "")
    if record.get("volume"):
        source += f", *{record['volume']}*"
        if record.get("issue"):
            source += f"({record['issue']})"
    pages = record.get("page") or record.get("article-number")
    if pages:
        source += f", {pages.replace('-', '–')}"
    authors = format_authors(record.get("author") or [])
    end = "" if authors.endswith(".") else "."
    return f"{authors}{end} ({year}). {title}. {source}. https://doi.org/{record.get('DOI', '')}"


def verify(raw: str) -> dict:
    """Verify one DOI and return a result dictionary."""
    doi = clean_doi(raw)
    if not doi:
        return {"input": raw, "status": "INVALID", "detail": "no DOI pattern found"}
    try:
        record = fetch(doi)
    except urllib.error.HTTPError as exc:
        status = "NOT_FOUND" if exc.code == 404 else "ERROR"
        return {"input": raw, "doi": doi, "status": status, "detail": f"HTTP {exc.code}"}
    except (OSError, ValueError, KeyError) as exc:
        return {"input": raw, "doi": doi, "status": "ERROR", "detail": str(exc)}
    return {
        "input": raw,
        "doi": record.get("DOI", doi),
        "status": "OK",
        "type": record.get("type", ""),
        "apa": format_apa(record),
    }


def search(query: str, rows: int = 5) -> list[dict]:
    """Return APA references for a bibliographic search (title, authors, year)."""
    params = urllib.parse.urlencode({"query.bibliographic": query, "rows": rows})
    request = urllib.request.Request(f"{API.rstrip('/')}?{params}", headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        items = json.load(response)["message"]["items"]
    return [format_apa(item) for item in items]


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify DOIs via Crossref and print APA 7th references.")
    parser.add_argument("dois", nargs="*", help="DOIs or doi.org URLs.")
    parser.add_argument("--file", type=Path, help="UTF-8 text file with one DOI per line (# starts a comment).")
    parser.add_argument("--query", help="Search by title, authors or year instead of verifying DOIs.")
    parser.add_argument("--rows", type=int, default=5, help="Results for --query (default: 5).")
    parser.add_argument("--json", action="store_true", help="Print the results as JSON.")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if args.query:
        found = search(args.query, args.rows)
        print(json.dumps(found, ensure_ascii=False, indent=2) if args.json else "\n".join(f"[{i}] {r}" for i, r in enumerate(found, 1)))
        return 0 if found else 1

    items = list(args.dois)
    if args.file:
        lines = args.file.read_text(encoding="utf-8-sig").splitlines()
        items += [ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith("#")]
    if not items:
        parser.error("give at least one DOI or --file")

    results = []
    for index, item in enumerate(items):
        if index:
            time.sleep(0.2)
        results.append(verify(item))

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for result in results:
            detail = result.get("apa") or result.get("detail", "")
            note = "" if result.get("type") in (None, "", "journal-article") else f" [type: {result['type']}]"
            print(f"[{result['status']}] {result.get('doi') or result['input']}{note}\n    {detail}")
    return 0 if all(r["status"] == "OK" for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
