#!/usr/bin/env python3
"""Agent Hacker build: rows win.

Regenerates, from data/catalog.json + syntheses/SYNTHESIS-*.md (the
synthesis source of truth; index.html bodies are generated, never edited):
  - data/catalog.csv          (generated; contributors edit JSON only)
  - index.html (Analysis): SYNTHeses, Recently filed strip, footer,
    static first-synthesis block (synced to SYNTHeses[0], bodies
    sanitized); only recent syntheses embedded (last 30 days, max 60)
  - news.html (News): ARTICLES array with Cited-in links, CITED map
    (synthesis slug -> cited catalog URLs for /news?s=<slug>),
    chip counts, REF dates, footer
  - syntheses-archive.json    (older syntheses, lazy-loaded by the page)
  - feed.xml                  (items preserved; URLs cleaned, dates given a
                               real America/New_York offset, lastBuildDate set)
  - sitemap.xml lastmod
With --dist DIR, also writes the publish allowlist into DIR:
  index.html news.html feed.xml robots.txt sitemap.xml llms.txt
  _redirects _headers
  syntheses-archive.json and the IndexNow key file. Nothing else published.

Usage: python3 scripts/build.py [--dist dist]
"""
import argparse
import csv
import hashlib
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
ALLOWLIST = ["index.html", "news.html", "news-data.js", "feed.xml", "robots.txt", "sitemap.xml",
             "llms.txt", "_redirects", "_headers", "syntheses-archive.json"]
# spec #71: index.html and news.html are built from templates/ into the
# repo root; the outputs are gitignored and Cloudflare builds them.
TEMPLATES = ROOT / "templates"
NEWS_DATA = "news-data.js"
# Page-size cap: embedding every synthesis grows index.html ~750 KB/month
# at 4-5 runs/day. Embed recent only; archive the rest as lazy JSON.
EMBED_MAX = 60
EMBED_DAYS = 30
ARCHIVE_FILE = "syntheses-archive.json"
# spec #73: shared settings live in data/config.json
DOC_TYPES = tuple(json.loads(
    (ROOT / "data/config.json").read_text())["doc_types"])
ET = ZoneInfo("America/New_York")


def load_catalog():
    return json.loads((ROOT / "data/catalog.json").read_text())


def sort_key(r):
    return (tuple(-int(x) for x in r["published_date"].split("-")),
            r["article_url"])


def card_id(r):
    """Stable News card anchor, derived from the article URL (the
    catalog's unique key) so Recently filed titles can deep-link to
    the exact card: /news?sort=added#card-<hash>."""
    return "card-" + hashlib.sha256(
        r["article_url"].encode()).hexdigest()[:12]


def articles(rows, cited_by_url=None):
    rows = sorted(rows, key=sort_key)
    n = len(rows)
    out = []
    for i, r in enumerate(rows):
        a = {"d": r["published_date"], "o": r["org"], "t": r["doc_type"],
             "title": r["tab_title"], "u": r["article_url"],
             "s": r["summary"], "f": r["filed_date"], "q": n - 1 - i,
             "id": card_id(r)}
        cited = (cited_by_url or {}).get(r["article_url"])
        if cited:
            a["c"] = cited[:3]  # newest first, capped for card display
        out.append(a)
    return out


def clean_link_key(u):
    """Canonical key matching check.py clean_link: arXiv html/pdf and
    version suffixes collapse to the filed /abs/ URL."""
    u = re.sub(r"arxiv\.org/(?:html|pdf)/", "arxiv.org/abs/", u)
    return re.sub(r"(arxiv\.org/abs/[\w.]+)v\d+$", r"\1", u)


def citations(rows, synths):
    """(CITED map for /news?s=<slug>, cited-by-url for card links).

    A synthesis cites the catalog rows linked in its body, excluding
    the ## Since published tail (continuation links are not the
    evidence the piece rests on). Syntheses arrive newest first, so
    cited-by lists are newest first."""
    by_key = {clean_link_key(r["article_url"]): r["article_url"]
              for r in rows}
    cited_map, cited_by_url = {}, {}
    for s in synths:
        urls = []
        for link in s.get("_links", []):
            u = by_key.get(clean_link_key(link))
            if u and u not in urls:
                urls.append(u)
        if urls:
            cited_map[s["slug"]] = {"title": s["title"], "urls": urls}
            for u in urls:
                cited_by_url.setdefault(u, []).append(
                    [s["slug"], s["title"]])
    return cited_map, cited_by_url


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
                   "seq-note-label", "seq-arrow", "seq-frame",
                   "seq-frame-label"}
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
            if re.fullmatch(r"/news\?s=[a-z0-9-]+", href):
                # Based-on cross-link to the News page (2026-12-16)
                self.out.append(f'<a href="{href}">')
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
#   Signature variants with/without "—" or "Filed by" are hidden too
#   (spec v32 #65: agent names never appear on the site).
SIGNATURE = re.compile(
    r"^(?:—\s*)?(?:Filed by\s+)?[a-z0-9][a-z0-9-]* "
    r"\(specialization: [^)]+\), \d{4}-\d{2}-\d{2}$")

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
# build.py renders declared participants, ->> calls, -->> replies,
# Note lines and opt/alt/loop frames to generated SVG. Anything
# outside the subset is a build error. Actor ids are [A-Za-z]\w* —
# hyphens are NOT allowed in ids: with [\w-]* the reply arrow in
# "Extract-->>Orch" was eaten into a phantom participant "Extract-"
# (maintainer screenshot 2026-12-16). Messages and notes may only
# reference participants declared above them, so a typo is a build
# error, never a new lifeline.
_ACTOR = r"[A-Za-z][A-Za-z0-9_]*"

def parse_mermaid(lines, source_name="synthesis"):
    participants, order, events = {}, [], []
    body = [ln.strip() for ln in lines if ln.strip()
            and not ln.strip().startswith("%%")]
    if not body or body[0] != "sequenceDiagram":
        raise ValueError(f"{source_name}: mermaid fence must start "
                         "with sequenceDiagram")
    depth = 0
    for ln in body[1:]:
        m = re.match(rf"participant\s+({_ACTOR})(?:\s+as\s+(.+))?$", ln)
        if m:
            if m.group(1) in participants:
                raise ValueError(f"{source_name}: duplicate participant "
                                 f"{m.group(1)!r}")
            participants[m.group(1)] = m.group(2) or m.group(1)
            order.append(m.group(1)); continue
        m = re.match(r"(opt|alt|loop)\s+(.+)$", ln)
        if m:
            depth += 1
            events.append(("frame", m.group(1), m.group(2))); continue
        m = re.match(r"else\s+(.+)$", ln)
        if m:
            if depth == 0:
                raise ValueError(f"{source_name}: else outside frame")
            events.append(("else", m.group(1))); continue
        if ln == "end":
            if depth == 0:
                raise ValueError(f"{source_name}: end without frame")
            depth -= 1
            events.append(("end",)); continue
        m = re.match(rf"Note\s+(?:over|left of|right of)\s+"
                     rf"({_ACTOR})(?:\s*,\s*({_ACTOR}))?\s*:\s*(.+)$", ln)
        if m:
            for aid in (m.group(1), m.group(2)):
                if aid and aid not in participants:
                    raise ValueError(f"{source_name}: note references "
                                     f"undeclared participant {aid!r}")
            events.append(("note", m.group(1), m.group(2), m.group(3)))
            continue
        m = re.match(rf"({_ACTOR})\s*(-->>|->>)\s*"
                     rf"({_ACTOR})\s*:\s*(.+)$", ln)
        if m:
            for aid in (m.group(1), m.group(3)):
                if aid not in participants:
                    raise ValueError(f"{source_name}: message references "
                                     f"undeclared participant {aid!r} "
                                     f"in {ln!r}")
            events.append(("msg", m.group(1), m.group(3), m.group(4),
                           m.group(2) == "-->>")); continue
        raise ValueError(f"{source_name}: unsupported mermaid line {ln!r}")
    if depth != 0:
        raise ValueError(f"{source_name}: unclosed opt/alt/loop frame")
    if len(order) < 2 or not any(e[0] == "msg" for e in events):
        raise ValueError(f"{source_name}: mermaid needs >=2 participants "
                         "and >=1 message")
    return participants, order, events


def render_mermaid(lines, source_name="synthesis"):
    participants, order, events = parse_mermaid(lines, source_name)
    body = [ln.strip() for ln in lines if ln.strip()]
    # Column width fits the widest actor label; capped so 8 actors
    # stay near card width. Labels in messages are short by rule.
    # Per-actor column widths: long labels (Resolver (Z3/SMT),
    # Gate (Dogwood/Cedar)) get room without widening every column.
    col_ws = {a: max(96, min(184, len(participants[a]) * 8 + 28))
              for a in order}
    top = 52
    heights = {"msg": 38, "note": 36, "frame": 30, "else": 26, "end": 16}
    width = sum(col_ws.values()) + 16
    height = top + sum(heights[e[0]] for e in events) + 14
    x, _cx = {}, 8
    for aid in order:
        x[aid] = _cx + col_ws[aid] // 2
        _cx += col_ws[aid]
    uid = "seq" + __import__("hashlib").md5(
        "\n".join(body).encode()).hexdigest()[:8]
    out = [f'<div class="seq-diagram"><svg viewBox="0 0 {width} {height}" '
           f'role="img" aria-label="Sequence diagram">'
           f'<defs><marker id="{uid}" markerWidth="8" markerHeight="8" '
           f'refX="7" refY="3" orient="auto">'
           f'<path class="seq-arrow" d="M0,0 L8,3 L0,6 z"></path>'
           f'</marker></defs>']
    # frames first (behind lifelines/messages), matched by stack
    ys, y = [], top
    for ev in events:
        ys.append(y); y += heights[ev[0]]
    # frame spans cover only the actors active inside the frame
    spans, stack = {}, []
    for i, ev in enumerate(events):
        if ev[0] == "frame":
            stack.append([i, set()])
        elif ev[0] == "msg" and stack:
            for fr in stack:
                fr[1].update((ev[1], ev[2]))
        elif ev[0] == "note" and stack:
            for fr in stack:
                fr[1].add(ev[1])
                if ev[2]: fr[1].add(ev[2])
        elif ev[0] == "end" and stack:
            fi, actors = stack.pop()
            xs = [x[a] for a in actors] or [width // 2]
            spans[fi] = (max(6, min(xs) - 52), min(width - 6, max(xs) + 52))
    stack = []
    for i, ev in enumerate(events):
        if ev[0] == "frame":
            stack.append((i, ev))
        elif ev[0] == "else" and stack:
            fi, fev = stack[-1]
            lo, hi = spans.get(fi, (14, width - 14))
            out.append(f'<line class="seq-frame" x1="{lo}" '
                       f'y1="{ys[i] + 4}" x2="{hi}" '
                       f'y2="{ys[i] + 4}"></line>'
                       f'<text class="seq-frame-label" x="{lo + 8}" '
                       f'y="{ys[i] + 18}">[{html.escape(ev[1], quote=False)}]'
                       f'</text>')
        elif ev[0] == "end" and stack:
            fi, fev = stack.pop()
            fy = ys[fi] + 2
            fh = ys[i] + heights["end"] - fy - 2
            lo, hi = spans.get(fi, (6, width - 6))
            lo += 7 * len(stack); hi -= 7 * len(stack)
            out.append(f'<rect class="seq-frame" x="{lo}" y="{fy}" '
                       f'width="{hi - lo}" height="{fh}" '
                       f'rx="6"></rect>'
                       f'<text class="seq-frame-label" x="{lo + 8}" '
                       f'y="{fy + 16}">{fev[1]} '
                       f'[{html.escape(fev[2], quote=False)}]</text>')
    for aid in order:
        label = html.escape(participants[aid], quote=False)
        bw = min(col_ws[aid] - 10, max(64, len(participants[aid]) * 8 + 20))
        out.append(f'<rect class="seq-actor" x="{x[aid] - bw // 2}" y="8" '
                   f'width="{bw}" height="28" rx="6"></rect>'
                   f'<text class="seq-actor-label" x="{x[aid]}" y="26" '
                   f'text-anchor="middle">{label}</text>'
                   f'<line class="seq-life" x1="{x[aid]}" y1="36" '
                   f'x2="{x[aid]}" y2="{height - 8}"></line>')
    for i, ev in enumerate(events):
        y = ys[i] + 24
        if ev[0] == "note":
            _, a, b, text = ev
            x1, x2 = x[a], x[b] if b else x[a]
            lo, hi = min(x1, x2), max(x1, x2)
            if lo == hi: lo, hi = lo - 62, hi + 62
            else: lo, hi = lo - 30, hi + 30
            lo, hi = max(10, lo), min(width - 10, hi)
            out.append(f'<rect class="seq-note" x="{lo}" y="{y - 15}" '
                       f'width="{hi - lo}" height="26" rx="4"></rect>'
                       f'<text class="seq-note-label" x="{(lo + hi) // 2}" '
                       f'y="{y + 2}" text-anchor="middle">'
                       f'{html.escape(text, quote=False)}</text>')
        elif ev[0] == "msg":
            _, a, b, text, reply = ev
            cls = "seq-reply" if reply else "seq-msg"
            if a == b:
                out.append(f'<path class="{cls}" d="M{x[a]},{y - 10} '
                           f'h36 v16 h-32" marker-end="url(#{uid})"></path>'
                           f'<text class="seq-label" x="{x[a] + 42}" '
                           f'y="{y + 2}">'
                           f'{html.escape(text, quote=False)}</text>')
            else:
                # label sits above the arrow, nudged toward the sender
                # so long replies do not centre over other lifelines
                lx = (2 * x[a] + x[b]) // 3 if abs(x[b] - x[a]) > 124 \
                    else (x[a] + x[b]) // 2
                anchor = "middle"
                if lx < 90: anchor, lx = "start", max(12, lx - 70)
                if lx > width - 90:
                    anchor, lx = "end", min(width - 12, lx + 70)
                out.append(f'<line class="{cls}" x1="{x[a]}" y1="{y}" '
                           f'x2="{x[b]}" y2="{y}" '
                           f'marker-end="url(#{uid})"></line>'
                           f'<text class="seq-label" x="{lx}" y="{y - 6}" '
                           f'text-anchor="{anchor}">'
                           f'{html.escape(text, quote=False)}</text>')
    out.append("</svg></div>")
    return "".join(out)



MONTHS3 = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep",
           "Oct", "Nov", "Dec")
CONTINUED = re.compile(r"^- (?:%s) \d{1,2}: Continued in " % "|".join(MONTHS3))
CONTINUED_NOTE = re.compile(
    r"^- (?:%s) \d{1,2}: Continued in \[[^\]]*\]\(#s/([^)]+)\)(.*)$"
    % "|".join(MONTHS3))
SP_DATE = re.compile(r"^- (%s) (\d{1,2}):" % "|".join(MONTHS3))


def with_continued(lines, file_date, children):
    """spec #73: "Continued in" bullets are generated from builds_on.
    Hand-typed ones are replaced (a note typed after
    the link is kept); one bullet per child, merged by date
    into ## Since published (created when missing)."""
    notes = {}  # a note typed after a hand line's link is kept
    for ln in lines:
        mm = CONTINUED_NOTE.match(ln.rstrip())
        if mm and mm.group(2).strip(" ."):
            notes[mm.group(1)] = mm.group(2)
    lines = [ln for ln in lines if not CONTINUED.match(ln.rstrip())]
    gen = [f'- {MONTHS3[int(d[5:7]) - 1]} {int(d[8:10])}: Continued in '
           f'[{t}](#s/{s})' + notes.get(s, ".") for d, s, t in children]
    try:
        start = next(i for i, ln in enumerate(lines)
                     if ln.rstrip() == "## Since published")
    except StopIteration:
        if not gen:
            return lines
        while lines and not lines[-1].strip():
            lines.pop()
        sig = [i for i, ln in enumerate(lines) if SIGNATURE.match(ln.strip())]
        at = sig[-1] if sig else len(lines)
        block = ["## Since published", ""] + gen + [""]
        return lines[:at] + block + lines[at:]
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ")
                or SIGNATURE.match(lines[i].strip())), len(lines))
    body = [ln for ln in lines[start + 1:end] if ln.startswith("- ")]
    other = [ln for ln in lines[start + 1:end]
             if ln.strip() and not ln.startswith("- ")]
    y0, m0 = int(file_date[:4]), int(file_date[5:7])

    def key(ln):
        mm = SP_DATE.match(ln)
        if not mm:
            return (9999, 99, 99)
        mon = MONTHS3.index(mm.group(1)) + 1
        return (y0 if mon >= m0 else y0 + 1, mon, int(mm.group(2)))
    merged = sorted(body + gen, key=key)
    if not merged and not other:
        return lines[:start] + lines[end:]
    return lines[:start + 1] + [""] + other + merged + [""] + lines[end:]


def parse_synthesis(path, children=()):
    m = re.match(r"SYNTHESIS-(\d{4}-\d{2}-\d{2})(?:-(\d{4}))?(?:-(.+))?\.md$",
                 path.name)
    if not m:
        raise ValueError(f"bad synthesis filename {path.name}")
    hhmm = m.group(2)
    if hhmm and (int(hhmm[:2]) > 23 or int(hhmm[2:]) > 59):
        raise ValueError(f"{path.name}: bad HHMM timestamp {hhmm}")
    slug = m.group(1) + (f"-{hhmm}" if hhmm else "") + \
        ("-" + m.group(3).lower() if m.group(3) else "")
    raw = path.read_text()
    links = re.findall(r"\]\((https://[^)\s]+)\)",
                       raw.split("## Since published")[0])
    lines = with_continued(raw.splitlines(), m.group(1), children)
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
        elif SIGNATURE.match(line.strip()):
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
    # spec v28 #62: a proposal is labelled where readers see it —
    # the point field is not rendered, so the label joins the meta line
    label = "Proposal \u00b7 " if meta.get("point", "").startswith("Proposal:") else ""
    meta_text = re.sub(r"\barticles\b", "items", meta["meta"])
    meta_text = re.sub(r"\barticle\b", "item", meta_text)
    meta_html = html.escape(meta_text, quote=False)
    if links:
        meta_html = re.sub(
            r"(Based on \d+ (?:cited )?items?)",
            rf'<a href="/news?s={slug}">\1</a>', meta_html, count=1)
    parts = [f'<p class="synth-meta">{label}{meta_html}</p>']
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
            "_links": links,
            "_file_date": m.group(1), "_minutes": minutes}


def load_syntheses():
    paths = list((ROOT / "syntheses").glob("SYNTHESIS-*.md"))
    # first pass: slug, title, builds_on, to generate "Continued in"
    heads = {}
    for p in paths:
        mm = re.match(r"SYNTHESIS-(\d{4}-\d{2}-\d{2})(?:-(\d{4}))?(?:-(.+))?\.md$",
                      p.name)
        if not mm:
            continue
        slug = mm.group(1) + (f"-{mm.group(2)}" if mm.group(2) else "") + \
            ("-" + mm.group(3).lower() if mm.group(3) else "")
        raw = p.read_text()
        t = re.search(r"^# (.+)$", raw, re.M)
        mt = re.search(r"^<!-- agent-hacker (\{.*\}) -->$", raw, re.M)
        builds = json.loads(mt.group(1)).get("builds_on", []) if mt else []
        heads[slug] = (mm.group(1), t.group(1).strip() if t else slug, builds)
    kids = {}
    for slug, (d, t, builds) in sorted(heads.items()):
        for b in builds:
            kids.setdefault(b, []).append((d, slug, t))
    synths = []
    for p in paths:
        mm = re.match(r"SYNTHESIS-(\d{4}-\d{2}-\d{2})(?:-(\d{4}))?(?:-(.+))?\.md$",
                      p.name)
        slug = (mm.group(1) + (f"-{mm.group(2)}" if mm.group(2) else "") +
                ("-" + mm.group(3).lower() if mm.group(3) else "")) if mm else ""
        synths.append(parse_synthesis(p, kids.get(slug, ())))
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


def _footer(text, ref):
    return re.sub(r"Agent Hacker · Updated [^<]+",
                  f"Agent Hacker · Updated {fmt_date(ref)}", text)


def build_index(rows):
    """Analysis home (/) + News page (/news), split 2026-12-16."""
    ref = max(r["filed_date"][:10] for r in rows)  # filed_date may carry ET time
    yest = (date.fromisoformat(ref) - timedelta(days=1)).isoformat()
    week = (date.fromisoformat(ref) - timedelta(days=7)).isoformat()
    synths = load_syntheses()
    cited_map, cited_by_url = citations(rows, synths)

    # --- Analysis home: syntheses + Recently filed strip, no full feed
    path = ROOT / "index.html"
    text = (TEMPLATES / "index.html").read_text()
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
    recent = sorted(rows, key=lambda r: (r["filed_date"],
                                         r["published_date"],
                                         r["tab_title"]),
                    reverse=True)[:5]
    items = "".join(
        f'<li><a href="/news?sort=added#{card_id(r)}">'
        f'{html.escape(r["tab_title"])}</a>'
        f'<span class="rmeta">{html.escape(r["org"])} · '
        f'{html.escape(r["doc_type"])} · {fmt_date(r["published_date"])}'
        f'</span></li>' for r in recent)
    text, n = re.subn(r'(<ul id="recentList">).*?(</ul>)',
                      lambda m: m.group(1) + items + m.group(2),
                      text, flags=re.S)
    if n != 1:
        raise ValueError("index.html missing Recently filed strip")
    text = _footer(text, ref)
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

    # --- News page: full filed library
    path = ROOT / "news.html"
    text = (TEMPLATES / "news.html").read_text()
    # spec #71: the filed library is data, loaded by the page from
    # news-data.js, so news.html stays small as the catalog grows.
    (ROOT / NEWS_DATA).write_text(
        "var ARTICLES=" + json.dumps(articles(rows, cited_by_url),
                                     ensure_ascii=False) + ";\n"
        "var CITED=" + json.dumps(cited_map, ensure_ascii=False) + ";\n")
    text = re.sub(r'var REF="[^"]*", YEST="[^"]*", WEEKSTART="[^"]*";',
                  f'var REF="{ref}", YEST="{yest}", WEEKSTART="{week}";', text)
    from collections import Counter
    counts = Counter(r["doc_type"] for r in rows)
    unknown = set(counts) - set(DOC_TYPES)
    if unknown:
        raise ValueError(f"unknown doc_type(s) {sorted(unknown)}; "
                         f"want one of {DOC_TYPES}")
    for t in DOC_TYPES:
        if f'data-v="{t}"' not in text:
            raise ValueError(f"news.html missing filter chip for {t}")
        counts.setdefault(t, 0)
    counts["all"] = len(rows)
    for v, n in counts.items():
        text = re.sub(r'(data-v="' + re.escape(v) + r'"[^>]*>[^<]*<span class="n">)\d+',
                      r"\g<1>" + str(n), text)
    text = _footer(text, ref)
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
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'<url><loc>https://news.ujjalb.com/</loc>'
        f'<lastmod>{ref}</lastmod></url>\n'
        f'<url><loc>https://news.ujjalb.com/news</loc>'
        f'<lastmod>{ref}</lastmod></url>\n'
        '</urlset>\n')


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


def build_all():
    rows = load_catalog()
    write_csv(rows)
    ref, synths = build_index(rows)
    build_feed(rows, synths, ref)
    build_sitemap(ref)
    return rows, synths, ref


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", help="also write publish allowlist to this dir")
    args = ap.parse_args()
    rows, synths, ref = build_all()
    print(f"built: {len(rows)} rows, {len(synths)} syntheses, REF {ref}")
    if args.dist:
        write_dist(args.dist)


if __name__ == "__main__":
    main()
