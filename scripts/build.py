#!/usr/bin/env python3
"""Agent Hacker build: rows win.

Regenerates, from data/catalog.json + the synthesis bodies already embedded
in index.html (authored from syntheses/*.md at publish time):
  - data/catalog.csv          (generated; contributors edit JSON only)
  - index.html ARTICLES array, chip counts, REF dates, footer, static
    first-synthesis block (synced to SYNTHeses[0], bodies sanitized)
  - feed.xml                  (items preserved; URLs cleaned, dates given a
                               real America/New_York offset, lastBuildDate set)
  - sitemap.xml lastmod
With --dist DIR, also writes the publish allowlist into DIR:
  index.html feed.xml robots.txt sitemap.xml llms.txt _redirects _headers
  and the IndexNow key file. Nothing else is published.

Usage: python3 scripts/build.py [--dist dist]
"""
import argparse
import csv
import html
import json
import re
import shutil
import sys
from datetime import date, timedelta
from email.utils import format_datetime
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["published_date", "filed_date", "org", "doc_type", "tab_title",
          "article_url", "summary", "filed_by"]
ALLOWLIST = ["index.html", "feed.xml", "robots.txt", "sitemap.xml",
             "llms.txt", "_redirects", "_headers"]
ET = ZoneInfo("America/New_York")


def load_catalog():
    return json.loads((ROOT / "data/catalog.json").read_text())


def sort_key(r):
    d = r["published_date"]
    return (d is None,
            tuple(-int(x) for x in d.split("-")) if d else (0, 0, 0),
            r["article_url"])


def articles(rows):
    rows = sorted(rows, key=sort_key)
    n = len(rows)
    return [{"d": r["published_date"] or "", "o": r["org"], "t": r["doc_type"],
             "title": r["tab_title"], "u": r["article_url"], "s": r["summary"],
             "f": r["filed_date"], "q": n - 1 - i}
            for i, r in enumerate(rows)]


def write_csv(rows):
    rows = sorted(rows, key=sort_key)
    with open(ROOT / "data/catalog.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(FIELDS)
        for r in rows:
            w.writerow([r[f] or "" for f in FIELDS])


# --- synthesis body sanitizer: allowlist tags/attrs, https links only ---
ALLOWED_TAGS = {"p", "ul", "li", "a", "strong", "em", "mark", "br"}
ALLOWED_CLASSES = {"synth-meta", "synth-list", "intro-list", "notes-list",
                   "verdict-list", "synth-h"}


class Sanitizer(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag not in ALLOWED_TAGS:
            return
        a = dict(attrs)
        if tag == "a":
            href = a.get("href", "")
            if not href.startswith("https://"):
                return
            self.out.append(
                f'<a href="{html.escape(href, quote=True)}" '
                f'target="_blank" rel="noopener">')
        elif tag == "br":
            self.out.append("<br>")
        else:
            cls = " ".join(c for c in a.get("class", "").split()
                           if c in ALLOWED_CLASSES)
            self.out.append(f'<{tag} class="{cls}">' if cls else f"<{tag}>")

    def handle_endtag(self, tag):
        if tag in ALLOWED_TAGS and tag != "br":
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        self.out.append(html.escape(data, quote=False))


def sanitize(body):
    s = Sanitizer()
    s.feed(body)
    return "".join(s.out)


def extract_array(text, name):
    i = text.index(f"var {name}=") + len(name) + 5
    obj, end = json.JSONDecoder().raw_decode(text[i:])
    return obj, i, i + end


def clean_url(u):
    u = u.replace("http://arxiv.org/", "https://arxiv.org/")
    u = u.replace("http://fanpu.io/", "https://fanpu.io/")
    if "?" in u:
        base, q = u.split("?", 1)
        q = q.replace("&amp;", "&")
        keep = [p for p in q.split("&")
                if not re.match(r"(utm_|scid=|ref=)", p)]
        u = base + ("?" + "&".join(keep) if keep else "")
    return u


def fmt_date(iso):
    d = date.fromisoformat(iso)
    return d.strftime("%b %-d, %Y")


def build_index(rows):
    path = ROOT / "index.html"
    text = path.read_text()
    arts = articles(rows)
    ref = max(r["filed_date"] for r in rows)
    yest = (date.fromisoformat(ref) - timedelta(days=1)).isoformat()
    week = (date.fromisoformat(ref) - timedelta(days=7)).isoformat()

    # ARTICLES array
    _, a0, a1 = extract_array(text, "ARTICLES")
    text = text[:a0] + json.dumps(arts, ensure_ascii=False) + text[a1:]

    # SYNTHeses: sanitize bodies, clean links, neutral watch wording
    synths, s0, s1 = extract_array(text, "SYNTHeses")
    for s in synths:
        body = s["body"].replace("What I would watch next", "What to watch next")
        body = body.replace(
            "- No benchmark yet for QC / post-close. Origination got one first.",
            "- Benchmarks so far cover origination and document audit; later loan stages are untested.")
        body = re.sub(r'href="([^"]+)"',
                      lambda m: f'href="{clean_url(m.group(1))}"', body)
        s["body"] = sanitize(body)
    text = text[:s0] + json.dumps(synths, ensure_ascii=False) + text[s1:]

    # REF dates
    text = re.sub(r'var REF="[^"]*", YEST="[^"]*", WEEKSTART="[^"]*";',
                  f'var REF="{ref}", YEST="{yest}", WEEKSTART="{week}";', text)

    # chip counts (JS recomputes, but static HTML must not lie)
    from collections import Counter
    counts = Counter(r["doc_type"] for r in rows)
    counts["all"] = len(rows)
    for v, n in counts.items():
        text = re.sub(r'(data-v="' + re.escape(v) + r'"[^>]*>[^<]*<span class="n">)\d+',
                      r"\g<1>" + str(n), text)

    # footer
    text = re.sub(r"Agent Hacker · Updated [^<]+",
                  f"Agent Hacker · Updated {fmt_date(ref)}", text)

    # static first-synthesis block synced to SYNTHeses[0]
    first = synths[0]
    kind = first.get("kind", "Weekly")
    text = re.sub(r'(<span class="kicker" id="synthKicker">)[^<]*',
                  rf"\g<1>{kind} Industry Synthesis · {first['date']}", text)
    text = re.sub(r'(<span class="synthpos mono" id="synthPos" role="status">)[^<]*',
                  rf"\g<1>{kind} · {first['date']} · 1 of {len(synths)}", text)
    text = re.sub(r'(<h2 id="synthTitle">)[^<]*',
                  lambda m: m.group(1) + html.escape(first["title"]), text)
    text = re.sub(r'(<div id="synthBody">).*?(\n</div>\n</section>)',
                  lambda m: m.group(1) + "\n" + first["body"] + m.group(2),
                  text, flags=re.S)

    path.write_text(text)
    return ref, synths


def rfc822(iso):
    """Date at noon America/New_York: a real offset, not midnight UTC.
    The catalog records dates, not times; noon ET is the honest midpoint."""
    d = date.fromisoformat(iso)
    from datetime import datetime, time
    return format_datetime(datetime.combine(d, time(12, 0), tzinfo=ET))


def build_feed(rows, synths, ref):
    import xml.etree.ElementTree as ET
    path = ROOT / "feed.xml"
    tree = ET.parse(path)
    ch = tree.getroot().find("channel")
    slug_by_title = {s["title"]: s.get("slug", "") for s in synths}
    summary_by_url = {r["article_url"]: r["summary"] for r in rows}
    for item in ch.findall("item"):
        for tag in ("link", "guid"):
            el = item.find(tag)
            if el is not None and el.text:
                el.text = clean_url(el.text.strip())
        link = item.findtext("link", "").strip()
        desc = item.find("description")
        if desc is not None and link in summary_by_url:
            desc.text = summary_by_url[link]
        title = item.findtext("title", "")
        guid = item.find("guid")
        if guid is not None and guid.text == "https://news.ujjalb.com/" \
                and slug_by_title.get(title):
            guid.text = f"https://news.ujjalb.com/#{slug_by_title[title]}"
        pub = item.find("pubDate")
        if pub is not None and pub.text:
            m = re.search(r"(\d{1,2}) (\w{3}) (\d{4})", pub.text)
            if m:
                d = date(int(m.group(3)),
                         ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul",
                          "Aug", "Sep", "Oct", "Nov", "Dec"].index(m.group(2)) + 1,
                         int(m.group(1)))
                pub.text = rfc822(d.isoformat())
    lbd = ch.find("lastBuildDate")
    if lbd is None:
        lbd = ET.Element("lastBuildDate")
        ch.insert(4, lbd)
    lbd.text = rfc822(ref)
    ET.indent(tree, space="")
    tree.write(path, encoding="UTF-8", xml_declaration=True)


def build_sitemap(ref):
    p = ROOT / "sitemap.xml"
    p.write_text(re.sub(r"<lastmod>[^<]*</lastmod>",
                        f"<lastmod>{ref}</lastmod>", p.read_text()))


def write_dist(dist):
    dist = (ROOT / dist).resolve() if not Path(dist).is_absolute() else Path(dist)
    if dist.exists():
        shutil.rmtree(dist)
    dist.mkdir(parents=True)
    names = list(ALLOWLIST)
    names += [p.name for p in ROOT.glob("*.txt")
              if re.fullmatch(r"[0-9a-f]{32}\.txt", p.name)]  # IndexNow key
    for name in names:
        shutil.copy2(ROOT / name, dist / name)
    print(f"dist allowlist ({len(names)}): {', '.join(sorted(names))}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", help="also write publish allowlist to this dir")
    args = ap.parse_args()
    rows = load_catalog()
    write_csv(rows)
    ref, synths = build_index(rows)
    build_feed(rows, synths, ref)
    build_sitemap(ref)
    print(f"built: {len(rows)} rows, {len(synths)} syntheses, REF {ref}")
    if args.dist:
        write_dist(args.dist)


if __name__ == "__main__":
    main()
