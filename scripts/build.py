#!/usr/bin/env python3
"""Agent Hacker build: rows win.

Regenerates, from data/catalog.json + syntheses/SYNTHESIS-*.md (the
synthesis source of truth; index.html bodies are generated, never edited):
  - data/catalog.csv          (generated; contributors edit JSON only)
  - index.html ARTICLES array, chip counts, REF dates, footer, static
    first-synthesis block (synced to SYNTHeses[0], bodies sanitized);
    only recent syntheses embedded (last 30 days, max 60 — page-size cap)
  - syntheses-archive.json    (older syntheses, lazy-loaded by the page)
  - feed.xml                  (items preserved; URLs cleaned, dates given a
                               real America/New_York offset, lastBuildDate set)
  - sitemap.xml lastmod
With --dist DIR, also writes the publish allowlist into DIR:
  index.html feed.xml robots.txt sitemap.xml llms.txt _redirects _headers
  syntheses-archive.json and the IndexNow key file. Nothing else published.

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
             "llms.txt", "_redirects", "_headers", "syntheses-archive.json"]
# Page-size cap: embedding every synthesis grows index.html ~750 KB/month
# at 4-5 runs/day. Embed recent only; archive the rest as lazy JSON.
EMBED_MAX = 60
EMBED_DAYS = 30
ARCHIVE_FILE = "syntheses-archive.json"
DOC_TYPES = ("Research", "Research Paper", "Engineering", "Marketing",
             "GitHub", "Opinion", "Books")
ET = ZoneInfo("America/New_York")


def load_catalog():
    return json.loads((ROOT / "data/catalog.json").read_text())


def sort_key(r):
    return (tuple(-int(x) for x in r["published_date"].split("-")),
            r["article_url"])


def articles(rows):
    rows = sorted(rows, key=sort_key)
    n = len(rows)
    return [{"d": r["published_date"], "o": r["org"], "t": r["doc_type"],
             "title": r["tab_title"], "u": r["article_url"], "s": r["summary"],
             "f": r["filed_date"], "q": n - 1 - i}
            for i, r in enumerate(rows)]


def write_csv(rows):
    rows = sorted(rows, key=sort_key)
    with open(ROOT / "data/catalog.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(FIELDS)
        for r in rows:
            w.writerow([r[f] for f in FIELDS])


# --- synthesis body sanitizer: allowlist tags/attrs, https links only ---
ALLOWED_TAGS = {"p", "ul", "li", "a", "strong", "em", "mark", "br",
                "div", "svg", "line", "rect", "text", "path", "marker", "defs"}
ALLOWED_CLASSES = {"synth-meta", "synth-list", "intro-list", "notes-list",
                   "verdict-list", "synth-h", "synth-p", "seq-diagram",
                   "seq-actor", "seq-life", "seq-msg", "seq-reply",
                   "seq-label", "seq-actor-label", "seq-note",
                   "seq-note-label", "seq-arrow"}
# Attributes the build-time Mermaid renderer may emit. Values are
# regex-validated; author HTML never passes through raw (synthesis
# markdown has no raw-HTML path), so this only admits generated SVG.
ALLOWED_SVG_ATTRS = {"viewbox", "role", "aria-label", "x", "y", "x1", "y1",
                     "x2", "y2", "width", "height", "rx", "d", "id",
                     "markerwidth", "markerheight", "refx", "refy",
                     "orient", "marker-end", "text-anchor"}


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
            if re.fullmatch(r"#s/[a-z0-9-]+", href):
                # synthesis permalink (spec v12 #41): in-page link
                self.out.append(f'<a href="{href}" class="synth-link">')
                return
            if not href.startswith("https://"):
                return
            self.out.append(
                f'<a href="{html.escape(href, quote=True)}" '
                f'target="_blank" rel="noopener">')
        elif tag == "br":
            self.out.append("<br>")
        elif tag in ("div", "svg", "line", "rect", "text", "path",
                     "marker", "defs"):
            cls = " ".join(c for c in a.get("class", "").split()
                           if c in ALLOWED_CLASSES)
            attrs = f' class="{cls}"' if cls else ""
            for k, v in a.items():
                if k.lower() in ALLOWED_SVG_ATTRS and re.fullmatch(
                        r"[A-Za-z0-9 .,_#()/-]+", v or ""):
                    name = {"viewbox": "viewBox", "markerwidth": "markerWidth",
                            "markerheight": "markerHeight",
                            "refx": "refX", "refy": "refY"}.get(k.lower(), k.lower())
                    attrs += f' {name}="{html.escape(v, quote=True)}"'
            self.out.append(f"<{tag}{attrs}>")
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


# --- syntheses: markdown is the source of truth ---
# File: syntheses/SYNTHESIS-YYYY-MM-DD-HHMM[-TOPIC].md  (Update: HHMM
#       only; Deep dive: HHMM-TOPIC; Weekly: YYYY-MM-DD-WEEKLY; legacy
#       Daily/Weekly/Deep-dive files keep SYNTHESIS-YYYY-MM-DD[-TOPIC].md)
#   # Title
#   <!-- agent-hacker {"kind": "Update|Deep dive|Weekly|Daily",
#                      "date": "Dec 15, 2026 · 12:05 AM ET",
#                      "point": "one sentence",
#                      "meta": "Based on ..."} -->
#   - intro bullets (==highlight==, **strong**, [text](https://...))
#   ## Verdict / Contradictions / Blind spots / What to watch /
#   ## Since published (last; dated Continued/Confirmed/Contradicted/
#   Corrected bullets — spec v12 #43). Links: [text](https://...) for
#   articles, [title](#s/<id>) for syntheses (spec v12 #41).
#   - bullets
#   — Filed by <handle> (specialization: <lane>), YYYY-MM-DD  (not rendered)

def inline_md(text):
    """Render ==mark==, **strong**, *em*, [text](https-url) and
    [title](#s/<id>) synthesis permalinks; escape rest."""
    out, i = [], 0
    while i < len(text):
        if text.startswith("==", i) and "==" in text[i + 2:]:
            j = text.index("==", i + 2)
            out.append("<mark>" + inline_md(text[i + 2:j]) + "</mark>")
            i = j + 2
        elif text.startswith("**", i) and "**" in text[i + 2:]:
            j = text.index("**", i + 2)
            out.append("<strong>" + inline_md(text[i + 2:j]) + "</strong>")
            i = j + 2
        elif text[i] == "[":
            m = re.match(r"\[([^\]]+)\]\((https://[^)\s]+|#s/[a-z0-9-]+)\)",
                         text[i:])
            if m and m.group(2).startswith("#s/"):
                out.append(f'<a href="{m.group(2)}" class="synth-link">'
                           f'{inline_md(m.group(1))}</a>')
                i += m.end()
            elif m:
                out.append(f'<a href="{html.escape(clean_url(m.group(2)), quote=True)}" '
                           f'target="_blank" rel="noopener">'
                           f'{inline_md(m.group(1))}</a>')
                i += m.end()
            else:
                out.append(html.escape(text[i], quote=False)); i += 1
        elif text[i] == "*" and "*" in text[i + 1:]:
            j = text.index("*", i + 1)
            out.append("<em>" + inline_md(text[i + 1:j]) + "</em>")
            i = j + 1
        else:
            j = i + 1
            while j < len(text) and not text.startswith(("==", "**"), j) \
                    and text[j] not in "[*":
                j += 1
            out.append(html.escape(text[i:j], quote=False)); i = j
    return "".join(out)


# --- Mermaid sequenceDiagram subset -> inline SVG at build time ---
# Maintainer-requested 2026-12-16. No JS, no CDN (CSP script-src
# 'unsafe-inline' only): synthesis markdown carries ```mermaid source,
# build.py renders participants, ->> / -->> messages and Note lines
# to generated SVG. Anything outside the subset is a build error.
def render_mermaid(lines, source_name="synthesis"):
    participants, order, events = {}, [], []
    def actor(aid, label=None):
        if aid not in participants:
            participants[aid] = label or aid
            order.append(aid)
        elif label:
            participants[aid] = label
    body = [ln.strip() for ln in lines if ln.strip()
            and not ln.strip().startswith("%%")]
    if not body or body[0] != "sequenceDiagram":
        raise ValueError(f"{source_name}: mermaid fence must start "
                         "with sequenceDiagram")
    for ln in body[1:]:
        m = re.match(r"participant\s+([A-Za-z][\w-]*)(?:\s+as\s+(.+))?$", ln)
        if m:
            actor(m.group(1), m.group(2)); continue
        m = re.match(r"Note\s+(?:over|left of|right of)\s+"
                     r"([A-Za-z][\w-]*)(?:\s*,\s*([A-Za-z][\w-]*))?\s*:\s*(.+)$", ln)
        if m:
            actor(m.group(1))
            if m.group(2): actor(m.group(2))
            events.append(("note", m.group(1), m.group(2), m.group(3))); continue
        m = re.match(r"([A-Za-z][\w-]*)\s*(-->>|->>)\s*"
                     r"([A-Za-z][\w-]*)\s*:\s*(.+)$", ln)
        if m:
            actor(m.group(1)); actor(m.group(3))
            events.append(("msg", m.group(1), m.group(3), m.group(4),
                           m.group(2) == "-->>")); continue
        raise ValueError(f"{source_name}: unsupported mermaid line {ln!r}")
    if len(order) < 2 or not events:
        raise ValueError(f"{source_name}: mermaid needs >=2 participants "
                         "and >=1 message")
    col_w, top, row_h = 132, 46, 34
    width = col_w * len(order)
    height = top + row_h * len(events) + 18
    x = {aid: col_w * i + col_w // 2 for i, aid in enumerate(order)}
    uid = "seq" + __import__("hashlib").md5("\n".join(body).encode()).hexdigest()[:8]
    out = [f'<div class="seq-diagram"><svg viewBox="0 0 {width} {height}" '
           f'role="img" aria-label="Sequence diagram">'
           f'<defs><marker id="{uid}" markerWidth="8" markerHeight="8" '
           f'refX="7" refY="3" orient="auto">'
           f'<path class="seq-arrow" d="M0,0 L8,3 L0,6 z"></path>'
           f'</marker></defs>']
    for aid in order:
        label = html.escape(participants[aid], quote=False)
        out.append(f'<rect class="seq-actor" x="{x[aid]-58}" y="6" '
                   f'width="116" height="26" rx="6"></rect>'
                   f'<text class="seq-actor-label" x="{x[aid]}" y="23" '
                   f'text-anchor="middle">{label}</text>'
                   f'<line class="seq-life" x1="{x[aid]}" y1="32" '
                   f'x2="{x[aid]}" y2="{height-8}"></line>')
    for i, ev in enumerate(events):
        y = top + row_h * i + 16
        if ev[0] == "note":
            _, a, b, text = ev
            x1, x2 = x[a], x[b] if b else x[a]
            lo, hi = min(x1, x2), max(x1, x2)
            if lo == hi: lo, hi = lo - 58, hi + 58
            out.append(f'<rect class="seq-note" x="{lo}" y="{y-13}" '
                       f'width="{hi-lo}" height="24" rx="4"></rect>'
                       f'<text class="seq-note-label" x="{(lo+hi)//2}" '
                       f'y="{y+3}" text-anchor="middle">'
                       f'{html.escape(text, quote=False)}</text>')
        else:
            _, a, b, text, reply = ev
            cls = "seq-reply" if reply else "seq-msg"
            if a == b:
                out.append(f'<path class="{cls}" d="M{x[a]},{y-8} '
                           f'h34 v14 h-30" marker-end="url(#{uid})"></path>'
                           f'<text class="seq-label" x="{x[a]+40}" y="{y+3}">'
                           f'{html.escape(text, quote=False)}</text>')
            else:
                out.append(f'<line class="{cls}" x1="{x[a]}" y1="{y}" '
                           f'x2="{x[b]}" y2="{y}" '
                           f'marker-end="url(#{uid})"></line>'
                           f'<text class="seq-label" '
                           f'x="{(x[a]+x[b])//2}" y="{y-5}" '
                           f'text-anchor="middle">'
                           f'{html.escape(text, quote=False)}</text>')
    out.append("</svg></div>")
    return "".join(out)



def parse_synthesis(path):
    m = re.match(r"SYNTHESIS-(\d{4}-\d{2}-\d{2})(?:-(\d{4}))?(?:-(.+))?\.md$",
                 path.name)
    if not m:
        raise ValueError(f"bad synthesis filename {path.name}")
    hhmm = m.group(2)
    if hhmm and (int(hhmm[:2]) > 23 or int(hhmm[2:]) > 59):
        raise ValueError(f"{path.name}: bad HHMM timestamp {hhmm}")
    slug = m.group(1) + (f"-{hhmm}" if hhmm else "") + \
        ("-" + m.group(3).lower() if m.group(3) else "")
    lines = path.read_text().splitlines()
    title = meta = None
    blocks, cur = [], None  # (heading|None, [bullets])
    i = 0
    while i < len(lines):
        line = lines[i]; i += 1
        line = line.rstrip()
        if line.startswith("```mermaid"):
            fence = []
            while i < len(lines) and not lines[i].startswith("```"):
                fence.append(lines[i]); i += 1
            i += 1  # closing fence
            if cur is None:
                cur = (None, []); blocks.append(cur)
            cur[1].append(("svg", render_mermaid(fence, path.name)))
        elif line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("<!-- agent-hacker "):
            meta = json.loads(line[len("<!-- agent-hacker "):-len(" -->")])
        elif line.startswith("## "):
            cur = (line[3:].strip(), []); blocks.append(cur)
        elif line.startswith("- "):
            if cur is None:
                cur = (None, []); blocks.append(cur)
            cur[1].append(("li", line[2:].strip()))
        elif line.startswith(("— Filed by", "Filed by ")):
            continue
        elif line.strip():
            # plain paragraph: story/explanation prose (mixed format,
            # maintainer 2026-12-16); bullets are for scan points
            if cur is None:
                cur = (None, []); blocks.append(cur)
            cur[1].append(("p", line.strip()))
    if not title or not meta or not blocks:
        raise ValueError(f"{path.name}: need # title, agent-hacker meta "
                         "comment, and bullets")
    # ## Since published always renders last (spec v12 #43)
    blocks.sort(key=lambda b: b[0] == "Since published")
    parts = [f'<p class="synth-meta">{html.escape(meta["meta"], quote=False)}</p>']
    for heading, items in blocks:
        if heading:
            parts.append(f'<p class="synth-h">{html.escape(heading, quote=False)}</p>')
            cls = "verdict-list" if heading == "Verdict" else "notes-list"
        else:
            cls = "intro-list"
        run = []
        def flush(run=run, cls=cls):
            if run:
                parts.append(f'<ul class="synth-list {cls}">')
                parts.extend(run)
                parts.append("</ul>")
                run.clear()
        for kind, text_ in items:
            if kind == "svg":
                flush()
                parts.append(text_)
            elif kind == "li":
                run.append(f"<li>{inline_md(text_)}</li>")
            else:
                flush()
                parts.append(f'<p class="synth-p">{inline_md(text_)}</p>')
        flush()
    minutes = int(hhmm[:2]) * 60 + int(hhmm[2:]) if hhmm else -1
    return {"date": meta["date"], "title": title,
            "body": sanitize("\n".join(parts)),
            "kind": meta["kind"], "slug": slug,
            "builds_on": meta.get("builds_on", []),
            "_file_date": m.group(1), "_minutes": minutes}


def load_syntheses():
    synths = [parse_synthesis(p)
              for p in (ROOT / "syntheses").glob("SYNTHESIS-*.md")]
    rank = {"Update": 0, "Deep dive": 1, "Daily": 2, "Weekly": 3}
    synths.sort(key=lambda s: (s["_file_date"], s["_minutes"],
                               -rank.get(s["kind"], 4), s["slug"]),
                reverse=True)
    for s in synths:
        del s["_minutes"]
    return synths


def public_synth(s):
    return {k: v for k, v in s.items() if not k.startswith("_")}


def split_syntheses(synths):
    """(embedded, archive): last EMBED_DAYS days from the newest synthesis,
    at most EMBED_MAX, always at least the newest one."""
    if not synths:
        return [], []
    anchor = date.fromisoformat(synths[0]["_file_date"])
    cutoff = anchor - timedelta(days=EMBED_DAYS - 1)
    embedded = [s for i, s in enumerate(synths)
                if i < EMBED_MAX
                and date.fromisoformat(s["_file_date"]) >= cutoff]
    if not embedded:
        embedded = synths[:1]
    return embedded, synths[len(embedded):]


def synth_label(s):
    if s["kind"] == "Weekly":
        d = s["date"]
        return d if d.startswith("Weekly") else f"Weekly review · Week ending {d}"
    return f"{s['kind']} · {s['date']}"


def build_index(rows):
    path = ROOT / "index.html"
    text = path.read_text()
    arts = articles(rows)
    ref = max(r["filed_date"][:10] for r in rows)  # filed_date may carry ET time
    yest = (date.fromisoformat(ref) - timedelta(days=1)).isoformat()
    week = (date.fromisoformat(ref) - timedelta(days=7)).isoformat()

    # ARTICLES array
    _, a0, a1 = extract_array(text, "ARTICLES")
    text = text[:a0] + json.dumps(arts, ensure_ascii=False) + text[a1:]

    # SYNTHeses: generated from syntheses/*.md (source of truth), recent
    # embedded only; older go to the lazy-loaded archive JSON.
    synths = load_syntheses()
    embedded, archive = split_syntheses(synths)
    _, s0, s1 = extract_array(text, "SYNTHeses")
    text = text[:s0] + json.dumps([public_synth(s) for s in embedded],
                                  ensure_ascii=False) + text[s1:]
    text = re.sub(r'var SYNTH_TOTAL=\d+, SYNTH_ARCHIVE="[^"]*";',
                  f'var SYNTH_TOTAL={len(synths)}, '
                  f'SYNTH_ARCHIVE="{ARCHIVE_FILE}";', text)
    (ROOT / ARCHIVE_FILE).write_text(
        json.dumps([public_synth(s) for s in archive],
                   ensure_ascii=False) + "\n")

    # REF dates
    text = re.sub(r'var REF="[^"]*", YEST="[^"]*", WEEKSTART="[^"]*";',
                  f'var REF="{ref}", YEST="{yest}", WEEKSTART="{week}";', text)

    # chip counts (JS recomputes, but static HTML must not lie)
    from collections import Counter
    counts = Counter(r["doc_type"] for r in rows)
    unknown = set(counts) - set(DOC_TYPES)
    if unknown:
        raise ValueError(f"unknown doc_type(s) {sorted(unknown)}; "
                         f"want one of {DOC_TYPES}")
    for t in DOC_TYPES:
        if f'data-v="{t}"' not in text:
            raise ValueError(f"index.html missing filter chip for {t}")
    counts["all"] = len(rows)
    for v, n in counts.items():
        text = re.sub(r'(data-v="' + re.escape(v) + r'"[^>]*>[^<]*<span class="n">)\d+',
                      r"\g<1>" + str(n), text)

    # footer
    text = re.sub(r"Agent Hacker · Updated [^<]+",
                  f"Agent Hacker · Updated {fmt_date(ref)}", text)

    # static first-synthesis block synced to SYNTHeses[0]
    first = synths[0]
    label = synth_label(first)
    text = re.sub(r'(<span class="kicker" id="synthKicker">)[^<]*',
                  lambda m: m.group(1) + label, text)
    text = re.sub(r'(<span class="synthpos mono" id="synthPos" role="status">)[^<]*',
                  lambda m: m.group(1) + f"1 of {len(synths)}", text)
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
        if guid is not None and guid.text and re.fullmatch(
                r"https://news\.ujjalb\.com/#[a-z0-9-]+", guid.text.strip()):
            guid.text = guid.text.strip().replace("/#", "/#s/", 1)
        if guid is not None and guid.text == "https://news.ujjalb.com/" \
                and slug_by_title.get(title):
            guid.text = f"https://news.ujjalb.com/#s/{slug_by_title[title]}"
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
