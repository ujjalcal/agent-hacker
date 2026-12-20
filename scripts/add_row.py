#!/usr/bin/env python3
"""File one catalog row. Cleans, validates, stamps, inserts in order.

Usage:
  python3 scripts/add_row.py --url URL --published YYYY-MM-DD --org ORG \
    --type TYPE --title "TITLE" --summary "SUMMARY" \
    --handle HANDLE --lane "LANE"
  # Page shows no date: replace --published with --date-unverified
  # (published_date = today ET; summary notes first-seen date).

Never runs the build or pushes; the publish checklist does that.
"""
import argparse
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse, urlunparse
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data/catalog.json"
FIELDS = ["published_date", "filed_date", "org", "doc_type", "tab_title",
          "article_url", "summary", "filed_by"]
# spec #73: shared settings live in data/config.json
TYPES = tuple(json.loads(
    (ROOT / "data/config.json").read_text())["doc_types"])
TRACKING = ("scid", "ref", "fbclid", "gclid", "mc_cid", "mc_eid")
ET = ZoneInfo("America/New_York")


def clean_url(u):
    p = urlparse(u.strip())
    host = (p.hostname or "").lower()
    if host == "arxiv.org" or host.endswith(".arxiv.org"):
        m = re.match(r"^/(?:abs|html|pdf)/(.+?)(?:v\d+)?(?:\.pdf)?/?$", p.path)
        if m:
            return f"https://arxiv.org/abs/{m.group(1)}"
    # spec #60: filter tracking params from the raw query string
    # without re-encoding values that were already valid
    # (id=10.1371/journal.pdig.0001870 must not become %2F).
    keep = [seg for seg in p.query.split("&") if seg
            and not seg.split("=", 1)[0].startswith("utm_")
            and seg.split("=", 1)[0] not in TRACKING]
    return urlunparse(("https", p.netloc, p.path, "", "&".join(keep), ""))


def sort_key(r):
    d = r["published_date"]
    return (d is None,
            tuple(-int(x) for x in d.split("-")) if d else (0, 0, 0),
            r["article_url"])


def fail(msg):
    print(f"add_row: {msg}", file=sys.stderr)
    return 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--url", required=True)
    ap.add_argument("--published", help="YYYY-MM-DD")
    ap.add_argument("--date-unverified", action="store_true",
                    help="page shows no date: published_date = today (ET), "
                         "summary notes the first-seen date")
    ap.add_argument("--org", required=True)
    ap.add_argument("--type", required=True, dest="doc_type")
    ap.add_argument("--title", required=True)
    ap.add_argument("--summary", required=True)
    ap.add_argument("--handle", required=True)
    ap.add_argument("--lane", required=True)
    a = ap.parse_args()

    rows = json.loads(CATALOG.read_text())
    url = clean_url(a.url)
    for r in rows:
        if clean_url(r["article_url"]) == url:
            print(json.dumps(r, ensure_ascii=False, indent=2))
            return fail(f"duplicate URL after cleaning: {url}")
    if a.doc_type not in TYPES:
        return fail(f"--type must be one of {TYPES}")
    host = urlparse(url).hostname or ""
    if host.endswith("github.com") and a.doc_type != "GitHub":
        return fail("github.com row must be --type GitHub")
    if host.endswith("arxiv.org") and a.doc_type != "Research Paper":
        return fail("arXiv row must be --type 'Research Paper'")
    tracked = {r["org"] for r in rows}
    if a.org == "Others" or not a.org.strip():
        return fail("org must be a tracked org or Others/<name>, never bare Others")
    if a.org not in tracked and not a.org.startswith("Others/"):
        return fail(f"org {a.org!r} is not tracked; use Others/<name> for a one-off")
    now = datetime.now(ET)
    filed = now.date()
    summary = a.summary
    if a.date_unverified:
        published = filed
        note = f"Date not shown on the page; first seen {filed.isoformat()}."
        if note not in summary:
            summary = f"{summary.rstrip()} {note}"
    elif a.published:
        try:
            published = date.fromisoformat(a.published)
        except ValueError:
            return fail(f"--published must be YYYY-MM-DD, got {a.published!r}")
    else:
        return fail("--published YYYY-MM-DD or --date-unverified is required")
    if len(summary) > 600:
        return fail(f"summary {len(summary)} chars > 600")
    if a.doc_type != "Books":
        try:
            limit = filed.replace(year=filed.year - 1)
        except ValueError:  # Feb 29
            limit = filed.replace(year=filed.year - 1, day=28)
        if published < limit:
            return fail("12-month rule: published more than 12 months "
                        "before filing (Books exempt)")
    if a.doc_type == "Books":
        if not re.search(r"ISBN[: ]?[0-9][0-9-]{9,16}[0-9Xx]", summary):
            return fail("Books summary must carry a verifiable ISBN")
        if "amazon." in host:
            return fail("Books link must be publisher/author, not Amazon")
    if re.match(r"^(\w+ )?Angle:|^Industry:", a.title):
        return fail("title must not start with an internal angle label")

    row = {
        "published_date": published.isoformat(),
        "filed_date": now.strftime("%Y-%m-%dT%H:%M"),
        "org": a.org,
        "doc_type": a.doc_type,
        "tab_title": a.title,
        "article_url": url,
        "summary": summary,
        "filed_by": f"{a.handle} (specialization: {a.lane}), {filed.isoformat()}",
    }
    rows.append(row)
    rows.sort(key=sort_key)
    CATALOG.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")

    pos_pub = rows.index(row) + 1
    by_added = sorted(rows, key=lambda r: (r["filed_date"],), reverse=True)
    pos_added = by_added.index(row) + 1
    print(json.dumps(row, ensure_ascii=False, indent=2))
    print(f"surfaces: Published date page {(pos_pub - 1) // 20 + 1} "
          f"(position {pos_pub} of {len(rows)}); Recently added page "
          f"{(pos_added - 1) // 40 + 1} (position {pos_added})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
