#!/usr/bin/env python3
"""Agent Hacker validator. Run before every push.

Errors fail (exit 1). No warnings, no grandfathering: every row must
pass every rule, including the 12-month rule (Books exempt) and
published_date required.
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlparse, parse_qsl

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["published_date", "filed_date", "org", "doc_type", "tab_title",
          "article_url", "summary", "filed_by"]
TYPES = {"Engineering", "Research", "Research Paper", "Marketing", "GitHub",
         "Opinion", "Books", "Competitions", "Conferences"}
FILED_BY = re.compile(r"^[a-z0-9][a-z0-9-]* \(specialization: [^)]+\), \d{4}-\d{2}-\d{2}$")
UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
errors = []


def err(m):
    errors.append(m)



# spec v25 #59: background links a synthesis may cite without a
# catalog row — not articles (docs, product pages, government
# notices), older than 12 months, or Others marketing-only
# counter-evidence. Every other external link in every
# synthesis must be a catalog row (after URL cleaning).
BACKGROUND_LINKS = {
    "https://singlefamily.fanniemae.com/applications-technology/du-validation-service": "product page, Others marketing-only",
    "https://investor.blend.com/news/news-details/2026/Early-Production-Results-for-Blends-Autopilot-Show-What-Agentic-AI-Means-For-Lending/default.aspx": "vendor production claim; Others marketing-only, cited as vendor evidence",
    "https://www.ocrolus.com/blog/reduce-cost-per-loan-mortgage/": "vendor client study; Others marketing-only, cited as vendor evidence",
    "https://mortgagetech.ice.com/blog/the-ai-native-mortgage-supporting-intelligent-compliant-adoption": "vendor architecture claim; Others marketing-only",
    "https://tavant.com/article/ai-powered-touchless-mortgage-lending-automation-platform": "vendor claim; Others marketing-only, cited as vendor evidence",
    "https://confersolutions.ai/": "vendor product page, Others marketing-only, cited as vendor claim",
    "https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/": "government guidance, 2022, older than 12 months",
    "https://www.fhfa.gov/advisory-bulletin/ab-2022-02": "government guidance, revised May 2025, older than 12 months",
    "https://www.ftc.gov/business-guidance/blog/2024/05/safeguards-rule-notification-requirement-now-effect": "government guidance, 2024, older than 12 months",
    "https://cursor.com/docs/rules#project-rules": "product docs (rule application modes)",
    "https://developers.openai.com/plugins/concepts/skills": "product docs (skill loading)",
    "https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/": "paper Apr 2025, older than 12 months",
    "https://arxiv.org/abs/2511.04161": "first submitted Nov 2025, older than 12 months",
    "https://arxiv.org/abs/2511.09769": "first submitted Nov 2025, older than 12 months",
    "https://arxiv.org/abs/2511.17607": "submitted Nov 2025, older than 12 months",
    "https://aws.amazon.com/about-aws/whats-new/2025/08/automated-reasoning-checks-amazon-bedrock-guardrails/": "GA announcement Aug 2025, older than 12 months",
    "https://beeckcenter.georgetown.edu/the-digital-benefits-network-and-massive-data-institute-experiment-with-ai-to-translate-public-benefits-policies-into-software-code/": "Mar 2025 report, older than 12 months",
    "https://beeckcenter.georgetown.edu/wp-content/uploads/2022/02/Benefit-Eligibility-Rules.pdf": "Feb 2022 report, older than 12 months",
    "https://www.cncf.io/announcements/2021/02/04/cloud-native-computing-foundation-announces-open-policy-agent-graduation/": "2021 announcement, older than 12 months",
    "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill": "government notice, Oct 2025, older than 12 months",
    "https://arxiv.org/abs/2612.15392": "pure-math background reference, no agentic content",
    "https://www.claymath.org/millennium/Riemann-Hypothesis/": "background problem explainer, undated",
    "https://reflex-prover.github.io": "project page companion to the filed ReFlex paper row",
    "https://assets.catala-lang.org/catala.html": "compiler man page (docs)",
    "https://book.catala-lang.org/en/2-4-states-dynamic.html": "tutorial chapter (docs)",
    "https://www.ibm.com/docs/en/odmoc?topic=work-decision-tables": "product docs",
    "https://aws.amazon.com/greenlight/": "product page, undated",
    "https://aws.amazon.com/security/provable-security/": "product overview page, undated",
    "https://code.claude.com/docs/en/agent-sdk/overview": "docs",
    "https://developers.openai.com/api/docs/guides/agents": "docs",
    "https://developers.openai.com/api/docs/guides/agents-api/observability": "docs",
    "https://developers.openai.com/api/docs/guides/agents/integrations-observability": "docs",
    "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html": "docs",
    "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-core-concepts.html": "docs page, cited for Dogwood/Cedar choice",
    "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html": "docs",
    "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents": "docs",
    "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces": "docs",
    "https://docs.langchain.com/langsmith/fleet/essentials": "docs",
    "https://docs.langchain.com/langsmith/observability": "docs",
    "https://learn.chatgpt.com/docs/codex-sdk": "docs",
    "https://learn.microsoft.com/en-us/microsoft-agent-365/overview": "docs",
    "https://openai.github.io/openai-agents-python/": "docs",
    "https://platform.claude.com/docs/en/managed-agents/observability": "docs",
    "https://platform.claude.com/docs/en/managed-agents/overview": "docs",
    "https://platform.claude.com/docs/en/managed-agents/permission-policies": "docs",
    "https://www.palantir.com/docs/foundry/agent-manager/overview/": "docs",
    "https://www.palantir.com/docs/foundry/agent-manager/session-debugging/": "docs",
    "https://www.palantir.com/docs/foundry/agent-sdk/overview/": "docs",
    "https://github.com/HarnessRouter/harnessrouter": "repo homepage, background reference",
    "https://github.com/anomalyco/opencode": "repo homepage, background reference",
    "https://github.com/earendil-works/pi": "repo homepage, background reference",
    "https://github.com/mvschwarz/openrig": "repo homepage, background reference",
    "https://github.com/omnigent-ai/omnigent": "repo homepage, background reference",
    "https://github.com/openclaw/openclaw": "repo homepage, background reference",
    "https://camunda.com/blog/2026/04/why-bpmn-still-matters-especially-in-the-age-of-ai/": "vendor thesis with product funnel; Others marketing-only, cited as counter-evidence",
    "https://hub.openhands.dev/blog/new-in-agent-canvas-september-2026": "release roundup; Others marketing-only",
    "https://sakana.ai/sakana-code-release/": "product launch; Others marketing-only",
    "https://temporal.io/blog/ai-framework-integrations": "GA announcement; Others marketing-only",
    "https://vercel.com/blog/ai-sdk-7": "release post; Others marketing-only",
    "https://www.ibm.com/new/announcements/introducing-the-agentic-control-plane": "product announcement; Others marketing-only",
    "https://www.inria.fr/fr/cnaf-inria-convention-partenariat-catala-2026": "partnership announcement, no date shown",
    "https://www.warp.dev/blog/next-hard-problems-software-engineering": "founder essay funnelling to product; fails Opinion gate, Others marketing-only",
    "https://www.citadelsecurities.com/careers/details/quantitative-ai-technical-staff/": "job posting, not an article",
    "https://www.deshaw.com/careers/applied-ai-engineer-5375": "job posting, not an article",
    "https://www.instagram.com/p/DaLcSADkT5T/": "secondary funding summary; no primary announcement found, cited as unverified report",
}

def clean_link(u):
    u = re.sub(r"arxiv\.org/(?:html|pdf)/", "arxiv.org/abs/", u)
    u = re.sub(r"(arxiv\.org/abs/[\w.]+)v\d+$", r"\1", u)
    return u

def main():
    # spec #71: pages are built outputs (gitignored), so build first;
    # a fresh clone then checks cleanly.
    sys.path.insert(0, str(ROOT / "scripts"))
    import build as _b
    _b.build_all()
    rows = json.loads((ROOT / "data/catalog.json").read_text())
    ref = max(r["filed_date"][:10] for r in rows)
    ref_d = date.fromisoformat(ref)

    urls = Counter(r["article_url"] for r in rows)
    for u, n in urls.items():
        if n > 1:
            err(f"duplicate URL x{n}: {u}")

    for i, r in enumerate(rows):
        tag = f"row {i} {r.get('tab_title', '?')[:60]}"
        if list(r.keys()) != FIELDS:
            err(f"{tag}: fields {list(r.keys())} != {FIELDS}")
            continue
        for f in ("filed_date", "org", "doc_type", "tab_title",
                  "article_url", "summary", "filed_by"):
            if not isinstance(r[f], str) or not r[f].strip():
                err(f"{tag}: {f} empty/not string")
        if r["doc_type"] not in TYPES:
            err(f"{tag}: doc_type {r['doc_type']}")
        # filed_date: YYYY-MM-DD (legacy) or YYYY-MM-DDTHH:MM (ET filing
        # time; intra-day order for Recently added). Date part is the day.
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T([01]\d|2[0-3]):[0-5]\d)?",
                            r["filed_date"]):
            err(f"{tag}: bad filed_date {r['filed_date']!r}")
        else:
            try:
                fd = date.fromisoformat(r["filed_date"][:10])
                if fd > ref_d:
                    err(f"{tag}: filed_date in future")
            except ValueError:
                err(f"{tag}: bad filed_date")
        if not r["published_date"]:
            err(f"{tag}: published_date required")
        else:
            try:
                pd = date.fromisoformat(r["published_date"])
                fd = date.fromisoformat(r["filed_date"][:10])
                if pd > ref_d:
                    err(f"{tag}: published_date in future")
                if r["doc_type"] != "Books":
                    try:
                        limit = fd.replace(year=fd.year - 1)
                    except ValueError:
                        limit = fd.replace(year=fd.year - 1, day=28)
                    if pd < limit:
                        err(f"{tag}: 12-month rule: published "
                            f"{r['published_date']} filed {r['filed_date'][:10]}")
            except (ValueError, TypeError):
                err(f"{tag}: bad published_date {r['published_date']!r}")
        if re.match(r"^(\w+ )?Angle:|^Industry:", r["tab_title"]):
            err(f"{tag}: title starts with an internal angle label")
        if re.match(r"^(\w+ )?angle:|^Industry:", r["summary"]):
            err(f"{tag}: summary starts with an internal angle label "
                "(spec #60)")
        if re.search(r"corroborated|date (?:note|unverified|unknown)",
                     r["tab_title"], re.I):
            err(f"{tag}: title carries a date note")
        u = urlparse(r["article_url"])
        if u.scheme != "https":
            err(f"{tag}: URL not https")
        for k, _ in parse_qsl(u.query):
            if k.startswith("utm_") or k in ("scid", "ref"):
                err(f"{tag}: tracking param {k}")
        if u.hostname and u.hostname.endswith("github.com") \
                and r["doc_type"] != "GitHub":
            err(f"{tag}: github.com row must be doc_type=GitHub")
        if u.hostname and u.hostname.endswith("arxiv.org") \
                and r["doc_type"] != "Research Paper":
            err(f"{tag}: arXiv row must be Research Paper")
        if len(r["summary"]) > 600:
            err(f"{tag}: summary {len(r['summary'])} > 600 chars")
        if not FILED_BY.match(r["filed_by"]):
            err(f"{tag}: filed_by not normalized: {r['filed_by']}")
        if r["filed_by"].startswith("lattu (specialization: lab watch)"):
            err(f"{tag}: scheduled run must stamp agentic-research-lab-watch")
        if r["org"] in ("Others/Agent Memory", "Others/Agent Skills",
                        "Others/ResearchWorld"):
            err(f"{tag}: single-paper topic org {r['org']}; use affiliation")
        if r["org"] == "Others":
            err(f"{tag}: bare Others org; use Others/<name>")
        if r["doc_type"] in ("Opinion", "Books") \
                and not r["org"].startswith("Others/"):
            err(f"{tag}: {r['doc_type']} org must be Others/<author> "
                f"(Books may use Others/<publisher>), got {r['org']}")
        if r["doc_type"] == "Books":
            if not re.search(r"ISBN[: ]?[0-9][0-9-]{9,16}[0-9Xx]", r["summary"]):
                err(f"{tag}: Books summary must carry a verifiable ISBN")
            if u.hostname and "amazon." in u.hostname:
                err(f"{tag}: Books link must be publisher/author, not Amazon")
        if r["org"].startswith("Others/") and r["doc_type"] == "Marketing":
            err(f"{tag}: Others marketing-only row; skip it")

    # deterministic order: published desc, then URL
    # null/bad published_date already errored above; sort those last
    # instead of crashing before the error report (spec v2 #30)
    def key(r):
        try:
            pd = date.fromisoformat(r["published_date"])
            return (0, -pd.toordinal(), r["article_url"] or "")
        except (ValueError, TypeError):
            return (1, 0, r["article_url"] or "")
    if rows != sorted(rows, key=key):
        err("catalog.json not in deterministic order (published desc, "
            "URL); run the sort or scripts/build.py after fixing")

    # CSV must equal JSON
    with open(ROOT / "data/catalog.csv", newline="") as fh:
        csv_rows = list(csv.DictReader(fh))
    if len(csv_rows) != len(rows):
        err(f"CSV {len(csv_rows)} rows != JSON {len(rows)}")
    else:
        for jr, cr in zip(rows, csv_rows):
            for f in FIELDS:
                if jr[f] != cr[f]:
                    err(f"CSV/JSON mismatch {jr['tab_title'][:40]} field {f}")
                    break

    # Analysis home (index.html) + News page (news.html), split
    # 2026-12-16: home carries syntheses + Recently filed strip only;
    # the full filed library lives on /news.
    text = (ROOT / "index.html").read_text()
    news = (ROOT / "news.html").read_text() if (ROOT / "news.html").exists() else ""
    data_js = (ROOT / "news-data.js").read_text() \
        if (ROOT / "news-data.js").exists() else ""
    if not data_js:
        err("news-data.js missing; run build.py (spec #71)")
    if '<script src="/news-data.js"></script>' not in news:
        err("news.html must load /news-data.js (spec #71)")
    if not news:
        err("news.html missing; Analysis/News split incomplete")
    for page, name in ((text, "index.html"), (news, "news.html")):
        if '<a href="/" aria-current="page">Analysis</a>' not in page \
                and '<a href="/">Analysis</a>' not in page:
            err(f"{name} missing Analysis nav link")
        if '<a href="/news" aria-current="page">News</a>' not in page \
                and '<a href="/news">News</a>' not in page:
            err(f"{name} missing News nav link")
    if 'aria-current="page">Analysis</a>' not in text:
        err("index.html nav must mark Analysis current")
    if 'aria-current="page">News</a>' not in news:
        err("news.html nav must mark News current")
    if "var ARTICLES=" in text or 'id="feed"' in text:
        err("index.html must not carry the full feed (News page owns it)")
    if text.count('class="rmeta"') != 5 or 'id="recentList"' not in text:
        err("index.html Recently filed strip must list 5 items")
    # Recently filed titles deep-link to the exact News card
    # (/news?sort=added#card-<sha256(url)[:12]>), never the generic
    # sort view; only "All news" stays generic (maintainer 2026-12-17).
    strip = re.search(r'<ul id="recentList">(.*?)</ul>', text, re.S)
    hrefs = re.findall(r'href="([^"]+)"', strip.group(1)) if strip else []
    recent = sorted(rows, key=lambda r: (r["filed_date"],
                                         r["published_date"],
                                         r["tab_title"]),
                    reverse=True)[:5]
    want = ["/news?sort=added#card-" + hashlib.sha256(
        r["article_url"].encode()).hexdigest()[:12] for r in recent]
    if hrefs != want:
        err(f"Recently filed hrefs {hrefs} != exact-card {want}")
    if len(set(hrefs)) != len(hrefs):
        err("Recently filed hrefs must be unique")
    if '<a class="allnews" href="/news?sort=added">' not in text:
        err("Recently filed All news link must stay /news?sort=added")
    if "var SYNTHeses=" in news or 'id="synthesis"' in news:
        err("news.html must not carry the synthesis reader")
    if 'rel="canonical" href="https://news.ujjalb.com/"' not in text:
        err("index.html canonical must be https://news.ujjalb.com/")
    if 'rel="canonical" href="https://news.ujjalb.com/news"' not in news:
        err("news.html canonical must be https://news.ujjalb.com/news")
    def style_of(page):
        m = re.search(r"<style>(.*?)</style>", page, re.S)
        return m.group(1) if m else ""
    if style_of(text) != style_of(news):
        err("index/news style blocks drifted; keep one design system")
    # news.html ARTICLES must equal catalog-derived articles
    i = data_js.index("var ARTICLES=") + len("var ARTICLES=")
    arts, _ = json.JSONDecoder().raw_decode(data_js[i:])
    if len(arts) != len(rows):
        err(f"news ARTICLES {len(arts)} != catalog {len(rows)}; run build.py")
    else:
        by_url = {r["article_url"]: r for r in rows}
        for a in arts:
            r = by_url.get(a["u"])
            want_id = "card-" + hashlib.sha256(
                a["u"].encode()).hexdigest()[:12]
            if a.get("id") != want_id:
                err(f"news card id mismatch: {a.get('title', '?')[:60]}")
                break
            if not r or a["title"] != r["tab_title"] or a["s"] != r["summary"] \
                    or a["t"] != r["doc_type"] or a["o"] != r["org"] \
                    or a["d"] != r["published_date"] \
                    or a["f"] != r["filed_date"]:
                err(f"news/catalog mismatch: {a.get('title', '?')[:60]}; run build.py")
                break
    # Recently added must stay visible: date filter follows sort (filed
    # day, not published), Added page fits a full day's filings.
    if '(a.f||"").slice(0,10)' not in news:
        err("news.html Date filter must use filed day in Recently added")
    if 'currentSort==="added"?40:PAGE_SIZE' not in news:
        err("news.html Recently added page size must be 40")
    for t in sorted(TYPES):
        if f'data-v="{t}"' not in news:
            err(f"news.html missing filter chip for doc_type {t}")
    for cls in ("tag opinion", "tag book", "tag comp", "tag conf"):
        if cls not in news:
            err(f"news.html missing card tag class {cls!r}")
    for page, name in ((text, "index.html"), (news, "news.html")):
        if "filed_by" in page or "doc_id" in page:
            err(f"{name} leaks filed_by/doc_id")
    for need in ("URLSearchParams", "syncURL", "matchesCited",
                 'params.get("s")', "Cited in:", "targetCard",
                 "card-target", "window.scrollTo"):
        if need not in news:
            err(f"news.html missing URL-param/cited wiring {need}")

    # syntheses: every embedded slug has an MD, links https-only
    i = text.index("var SYNTHeses=") + len("var SYNTHeses=")
    synths, _ = json.JSONDecoder().raw_decode(text[i:])
    md_slugs = set()
    synth_meta, synth_text = {}, {}
    for p in (ROOT / "syntheses").glob("SYNTHESIS-*.md"):
        m = re.match(r"SYNTHESIS-(\d{4}-\d{2}-\d{2})(?:-(\d{4}))?(?:-(.+))?\.md$",
                     p.name)
        if not m:
            err(f"bad synthesis filename {p.name}; want "
                "SYNTHESIS-YYYY-MM-DD-HHMM[-TOPIC].md (legacy date-only ok)")
            continue
        if m.group(2) and (int(m.group(2)[:2]) > 23 or int(m.group(2)[2:]) > 59):
            err(f"{p.name}: bad HHMM timestamp {m.group(2)}")
        slug = m.group(1) + (f"-{m.group(2)}" if m.group(2) else "") + \
            ("-" + m.group(3).lower() if m.group(3) else "")
        if slug in md_slugs:
            err(f"duplicate synthesis slug {slug}")
        md_slugs.add(slug)
        # Maintainer headline taste (2026-12-18): 2-6 simple words,
        # prefer 3-5; no clever two-sentence punchlines.
        h1 = re.search(r"^# (.+)$", p.read_text(), re.M)
        if not h1:
            err(f"{p.name}: missing H1 headline")
        else:
            title = h1.group(1).strip()
            words = title.rstrip("?").split()
            if not 2 <= len(words) <= 6:
                err(f"{p.name}: headline {title!r} is {len(words)} words; "
                    "want 2-6 simple words")
            if re.search(r"[.;:]", title):
                err(f"{p.name}: headline {title!r} has sentence "
                    "punctuation; use simple words only")
        # kind/timestamp agreement: Run syntheses are timestamped, and a
        # timestamped file is a Run (or a timestamped Special).
        meta_m = re.search(r'<!-- agent-hacker (\{.*\}) -->', p.read_text())
        if meta_m:
            try:
                kind = json.loads(meta_m.group(1)).get("kind")
            except ValueError:
                kind = None
                err(f"{p.name}: bad agent-hacker meta JSON")
            meta = json.loads(meta_m.group(1))
            topic = m.group(3)
            if "order" in meta:
                err(f"{p.name}: legacy order field removed; sort is date+HHMM+kind")
            if kind not in ("Update", "Deep dive", "Weekly", "Daily"):
                err(f"{p.name}: kind {kind!r} not Update/Deep dive/Weekly/Daily")
            elif kind == "Update" and (not m.group(2) or topic):
                err(f"{p.name}: Update must be -HHMM with no topic")
            elif kind == "Deep dive" and not topic:
                err(f"{p.name}: Deep dive must carry a -TOPIC suffix")
            elif kind == "Weekly" and m.group(2):
                err(f"{p.name}: Weekly must not be timestamped")
            elif kind == "Daily" and (m.group(2) or topic):
                err(f"{p.name}: Daily is legacy date-only, never new")
            if (m.group(2) or topic == "WEEKLY") and not meta.get("point"):
                err(f"{p.name}: new synthesis must carry a one-sentence point")
            synth_meta[slug] = (meta, m.group(1), m.group(2))
            synth_text[slug] = p.read_text()
            heads = re.findall(r"^## (.+)$", p.read_text(), re.M)
            if "See also" in heads:
                err(f"{p.name}: See also retired (spec v12 #43); use "
                    "builds_on + opening links, and ## Since published "
                    "on the earlier synthesis")
            if "Since published" in heads and heads[-1] != "Since published":
                err(f"{p.name}: Since published must be the last section")
    # spec v12 #41/#43/#44: permalink ids, builds_on, Since published
    for slug, (meta, fdate, hhmm) in synth_meta.items():
        name = f"synthesis {slug}"
        for lid in re.findall(r"\]\(#s/([a-z0-9-]+)\)", synth_text[slug]):
            if lid not in md_slugs:
                err(f"{name}: #s/{lid} link has no synthesis")
        # spec v25 #59: every external link is a catalog row or a
        # BACKGROUND_LINKS entry with a reason — all syntheses.
        catalog_urls = {clean_link(r["article_url"]) for r in rows}
        for link in sorted(set(re.findall(
                r"\]\((https://[^)\s]+)\)", synth_text[slug]))):
            if clean_link(link) not in catalog_urls \
                    and clean_link(link) not in BACKGROUND_LINKS:
                err(f"{name}: external link not filed and not on "
                    f"BACKGROUND_LINKS (spec #59): {link}")
        builds = meta.get("builds_on")
        # required on new syntheses (from spec v12, 2026-12-15 11:32 ET);
        # legacy files exempt. Empty list allowed for Updates.
        is_new = (fdate, hhmm or "9999") > ("2026-12-15", "1132")
        if builds is None and is_new:
            err(f"{name}: new synthesis must carry builds_on "
                "(empty list allowed for Updates)")
        if builds is not None:
            if not isinstance(builds, list) or \
                    not all(isinstance(b, str) for b in builds):
                err(f"{name}: builds_on must be a list of synthesis ids")
            else:
                for b in builds:
                    if b not in md_slugs:
                        err(f"{name}: builds_on unknown id {b}")
                    if b == slug:
                        err(f"{name}: builds_on must not include itself")
                if len(set(builds)) != len(builds):
                    err(f"{name}: builds_on has duplicates")
        # ## Since published bullets: dated, one of four verbs, linked
        sec = re.search(r"^## Since published\n(.*?)(?=^## |\Z)",
                        synth_text[slug], re.M | re.S)
        if sec:
            for line in sec.group(1).splitlines():
                if not line.startswith("- "):
                    continue
                bullet = line[2:].strip()
                if not re.match(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|"
                                r"Oct|Nov|Dec) \d{1,2}: (Continued in|"
                                r"Confirmed by|Contradicted by|Corrected:|"
                                r"Revised at the editor's request:)",
                                bullet):
                    err(f"{name}: Since published bullet must start "
                        f"'Mon D: Continued in|Confirmed by|Contradicted "
                        f"by|Corrected:|Revised at the editor's "
                        f"request:': {bullet[:70]}")
                if "Revised at the editor's request:" not in bullet \
                        and not re.search(r"\]\((https://|#s/)", bullet):
                    err(f"{name}: Since published bullet needs a link: "
                        f"{bullet[:70]}")
        # spec v22 #57: meta is reader-facing, never run notes
        meta_text = meta.get("meta") or ""
        if re.search(r"rotated|folded in|\bthin\b|\brun\b|angle|lane",
                     meta_text, re.I):
            err(f"{name}: meta carries run notes (spec #57): "
                f"{meta_text[:80]!r}; meta is 'Based on N items' "
                "plus an optional plain topic phrase")
        # spec v19 #55: bullet <=45 words, paragraph <=70, enforced on
        # syntheses created after the change (filename timestamp, like
        # builds_on; cutoff = maintainer instruction 2026-12-16 10:50
        # ET). Earlier pieces are exempt and stay as published.
        if (fdate, hhmm or "9999") > ("2026-12-16", "1050"):
            def word_count(s):
                s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
                return len(s.replace("==", "").split())
            body = re.sub(r"<!--.*?-->", "", synth_text[slug],
                          flags=re.S)
            body = re.sub(r"```mermaid.*?```", "", body, flags=re.S)
            for block in re.split(r"\n\s*\n", body):
                b = block.strip()
                if not b or b.startswith("#") or \
                        b.startswith("Filed by") or b == "---":
                    continue
                lines = b.splitlines()
                if any(ln.startswith("- ") for ln in lines):
                    units = []
                    for ln in lines:
                        if ln.startswith("- "):
                            units.append(ln[2:])
                        elif units:
                            units[-1] += " " + ln.strip()
                    for u in units:
                        n = word_count(u)
                        if n > 45:
                            err(f"{name}: bullet {n} words > 45 "
                                f"(spec #55): {u[:70]}")
                else:
                    n = word_count(b)
                    if n > 70:
                        err(f"{name}: paragraph {n} words > 70 "
                            f"(spec #55): {b[:70]}")
        # spec v28 #62: new Deep dives (proposals included) at most
        # 1,500 words; existing pieces are not cut. Cutoff = spec v28
        # maintainer order 2026-12-16 14:18 ET (filename timestamp).
        if meta.get("kind") == "Deep dive" and \
                (fdate, hhmm or "9999") > ("2026-12-16", "1418"):
            body = re.sub(r"<!--.*?-->", "", synth_text[slug],
                          flags=re.S)
            body = re.sub(r"```mermaid.*?```", "", body, flags=re.S)
            body = re.sub(r"^# .*$", "", body, flags=re.M)
            body = re.sub(r"^Filed by .*$", "", body, flags=re.M)
            body = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body)
            n = len(body.replace("==", "").split())
            if n > 1500:
                err(f"{name}: Deep dive {n} words > 1500 (spec #62)")
        # spec v28 #62: a proposal says so — point starts "Proposal:"
        # and the body opens by separating observed from composed.
        if (meta.get("point") or "").startswith("Proposal:"):
            opening = synth_text[slug][:3000].lower()
            if "observed" not in opening or "composed" not in opening:
                err(f"{name}: Proposal point but opening does not "
                    "separate observed from composed (spec #62)")
    # embedded (recent, capped) + archive JSON must equal markdown-derived
    sys.path.insert(0, str(ROOT / "scripts"))
    import build as _build
    archive = []
    try:
        derived = [_build.public_synth(s) for s in _build.load_syntheses()]
        emb, arc = _build.split_syntheses(_build.load_syntheses())
        want_emb = [_build.public_synth(s) for s in emb]
        want_arc = [_build.public_synth(s) for s in arc]
        apath = ROOT / _build.ARCHIVE_FILE
        if not apath.exists():
            err(f"{_build.ARCHIVE_FILE} missing; run build.py")
        else:
            archive = json.loads(apath.read_text())
        if len(synths) > _build.EMBED_MAX:
            err(f"embedded syntheses {len(synths)} > cap {_build.EMBED_MAX}")
        if synths != want_emb:
            err("embedded syntheses != recent markdown set "
                f"(last {_build.EMBED_DAYS}d, max {_build.EMBED_MAX}); run build.py")
        if archive != want_arc:
            err("synthesis archive JSON drift; run build.py")
        if synths + archive != derived:
            err("embedded+archive != all markdown syntheses; run build.py")
        mtotal = re.search(r"var SYNTH_TOTAL=(\d+)", text)
        if not mtotal or int(mtotal.group(1)) != len(derived):
            err("SYNTH_TOTAL != synthesis count; run build.py")
        if 'id="synthTabs"' not in text or 'data-kind="updates"' not in text \
                or 'data-kind="deepdive"' not in text \
                or 'data-kind="weekly"' not in text \
                or 's.kind==="Update"||s.kind==="Daily"' not in text:
            err("index.html missing Latest/Updates/Deep dives/Weekly synthesis chips (spec #54)")
        if "__small" not in news or "Others (small)" not in news:
            err("news.html missing Others (small) company grouping")
        # CITED map + card Cited-in must equal build-derived citations
        ci = data_js.index("var CITED=") + len("var CITED=")
        cited_map, _ = json.JSONDecoder().raw_decode(data_js[ci:])
        want_map, want_by_url = _build.citations(
            rows, _build.load_syntheses())
        if cited_map != want_map:
            err("news.html CITED map drift; run build.py")
        catalog_url_set = {r["article_url"] for r in rows}
        for slug, entry in cited_map.items():
            if slug not in md_slugs:
                err(f"CITED slug {slug} has no synthesis")
            for u in entry["urls"]:
                if u not in catalog_url_set:
                    err(f"CITED {slug} URL not in catalog: {u}")
        # Based-on counts (2026-12-16): the meta's cited N is the
        # number of catalog rows linked in the body (Since-published
        # excluded) — exactly what /news?s=<slug> shows — for every
        # synthesis, no exceptions. Weekly/Daily also state the
        # period count explicitly in the meta ("P filed that
        # week/day/period"); it is stored, not derived, because the
        # catalog is cleaned over time and period definitions vary,
        # so the guard validates its shape and that it covers the
        # cited set. The rendered meta must link the cited phrase.
        body_by_slug = {x["slug"]: x["body"] for x in derived}
        for slug, (meta, _fd, _hh) in synth_meta.items():
            kind = meta.get("kind")
            meta_text = meta.get("meta") or ""
            cited_n = len(want_map.get(slug, {}).get("urls", []))
            if kind == "Weekly":
                mm = re.match(r"Based on (\d+) cited items? · "
                              r"(\d+) filed that week(?: · .+)?$",
                              meta_text)
            elif kind == "Daily":
                mm = re.match(r"Based on (\d+) cited items? · "
                              r"(\d+) (?:signal items? filed that day|"
                              r"filed in that period)(?: · .+)?$",
                              meta_text)
            else:
                mm = re.match(r"Based on (\d+) items?(?: · .+)?$",
                              meta_text)
            if not mm:
                err(f"synthesis {slug}: meta must state cited count "
                    f"('Based on N items', Weekly/Daily 'Based on N "
                    f"cited items · P filed ...'): {meta_text[:80]!r}")
                continue
            if int(mm.group(1)) != cited_n:
                err(f"synthesis {slug}: meta cited {mm.group(1)} != "
                    f"{cited_n} catalog rows linked in body "
                    f"(/news?s={slug} count)")
            if kind in ("Weekly", "Daily"):
                period_n = int(mm.group(2))
                if period_n < cited_n:
                    err(f"synthesis {slug}: meta period count "
                        f"{period_n} < cited {cited_n}")
            link = (f'<a href="/news?s={slug}">Based on '
                    f'{mm.group(1)}')
            if link not in body_by_slug.get(slug, ""):
                err(f"synthesis {slug}: rendered meta missing "
                    f"Based-on link to /news?s={slug}")
        for a in arts:
            want_c = want_by_url.get(a["u"], [])[:3]
            if a.get("c", []) != want_c:
                err(f"news card Cited-in drift: {a.get('title','?')[:50]}")
                break
        if "/news?s=" not in text:
            err("index.html missing Based-on cross-link to /news?s=")
        if 'fetch(SYNTH_ARCHIVE,{cache:"no-cache"})' not in text:
            err("index.html missing lazy archive fetch")
        for need in ('id="synthCopy"', "gotoSynth", "synthHashId",
                     "hashchange", "synthFallback"):
            if need not in text:
                err(f"index.html missing synthesis permalink wiring {need}")
        if text.count('synthNext.addEventListener') != 1:
            err("index.html synthNext listener duplicated/missing")
        if 'synthPos.textContent=(synthIdx+1)+" of "+synthTotal()' not in text:
            err("index.html synthPos must show count only (no duplicate kicker)")
        # spec v21 #56 + v23 #58: compact masthead/card header, title
        # full text width, desktop card fits text, phone frameless
        for need, label in (
                ('.masthead{width:min(810px,100%);margin:0 auto;display:flex',
                 "masthead one row in the 810px synthesis column"),
                ('.synth{width:min(810px,100%);margin:0 auto 8px',
                 "desktop card fits text (~810px, centered)"),
                ('max-width:72ch}', "synth title full text width"),
                ('.synth{width:100%;margin:0 0 6px;padding:0;border:none;'
                 'border-radius:0;box-shadow:none;background:transparent}',
                 "phone synthesis frameless, 16px page margin"),
                ('class="arr-compact"', "phone compact prev/next arrows"),
                ('class="copy-icon"', "phone copy-link icon button")):
            if need not in text:
                err(f"index.html missing spec #56/#58 layout: {label}")
        if ".selectbars{width:100%;display:grid;grid-template-columns:1fr 1fr" not in news:
            err("news.html mobile dropdowns must use two-column grid (spec #32)")
        for page, name in ((text, "index.html"), (news, "news.html")):
            for need in ('id="themeToggle"', 'data-theme="dark"',
                         "prefers-color-scheme: dark", "agent-hacker-theme",
                         'name="color-scheme" content="light dark"'):
                if need not in page:
                    err(f"{name} missing dark-mode wiring {need}")
    except Exception as e:
        err(f"synthesis markdown parse failed: {e}")
    for s in synths + archive:
        if s.get("slug") and s["slug"] not in md_slugs:
            err(f"synthesis slug {s['slug']} has no MD file")
        for href in re.findall(r'href="([^"]+)"', s["body"]):
            if href.startswith("#s/"):
                if href[3:] not in md_slugs:
                    err(f"synthesis {s.get('slug')} permalink {href} "
                        "has no synthesis")
                continue
            if href.startswith("/news?s="):
                if href[len("/news?s="):] not in md_slugs:
                    err(f"synthesis {s.get('slug')} Based-on link {href} "
                        "has no synthesis")
                continue
            if not href.startswith("https://"):
                err(f"synthesis {s.get('slug')} non-https link {href}")
            if re.search(r"[?&](utm_|scid=|ref=)", href):
                err(f"synthesis {s.get('slug')} tracking link {href}")
        if re.search(r"<(script|iframe|img|form)\b", s["body"]):
            err(f"synthesis {s.get('slug')} body has disallowed tag")
        if re.search(r'<svg[^>]+(?:href|src)=|url\(https?:', s["body"]):
            err(f"synthesis {s.get('slug')} svg references external asset")
    # mermaid fences must parse and render to inline SVG (build-time,
    # no JS/CDN); page must stay sane with diagrams embedded
    _reg = _build.render_mermaid(
        ["sequenceDiagram", "participant Orch as Orchestrator",
         "participant Extract", "Orch->>Extract: extract typed facts",
         "Extract-->>Orch: facts + citations"], "regression")
    _labels = re.findall(r'class="seq-actor-label"[^>]*>([^<]+)<', _reg)
    if _labels != ["Orchestrator", "Extract"]:
        err(f"mermaid regression: reply invented actors {_labels}")
    try:
        _build.render_mermaid(
            ["sequenceDiagram", "participant A", "A->>B: hi"],
            "regression")
        err("mermaid regression: undeclared participant accepted")
    except ValueError:
        pass
    for slug, txt in synth_text.items():
        fences = re.findall(r"```mermaid\n(.*?)```", txt, re.S)
        for fence in fences:
            try:
                svg = _build.render_mermaid(fence.splitlines(), slug)
            except Exception as e:
                err(f"synthesis {slug}: mermaid fence invalid: {e}")
                continue
            if "<svg" not in svg or "seq-diagram" not in svg:
                err(f"synthesis {slug}: mermaid fence did not render SVG")
            # regression (2026-12-16): -->> replies once invented
            # phantom participants ("Extract-") because the actor-id
            # regex ate an arrow dash. Rendered actor labels must be
            # exactly the declared participants, in order, no more.
            try:
                parts, order, _ev = _build.parse_mermaid(
                    fence.splitlines(), slug)
                labels = re.findall(
                    r'class="seq-actor-label"[^>]*>([^<]+)<', svg)
                want = [parts[a] for a in order]
                if labels != want:
                    err(f"synthesis {slug}: sequence actors {labels} "
                        f"!= declared participants {want}")
                if any(lbl.endswith("-") for lbl in labels):
                    err(f"synthesis {slug}: phantom hyphen actor "
                        f"in {labels}")
            except Exception as e:
                err(f"synthesis {slug}: mermaid parse check: {e}")
        if fences:
            body = next((x["body"] for x in synths + archive
                         if x.get("slug") == slug), "")
            if body.count("<svg") < len(fences):
                err(f"synthesis {slug}: rendered SVG missing from body")
    for page, name in ((text, "index.html"), (news, "news.html")):
        if len(page) > 900_000:
            err(f"{name} {len(page)} bytes > 900KB page-size guard")

    # spec v32 #65: agent signature never reaches readers
    for name in ("index.html", "news.html", "news-data.js",
                 "syntheses-archive.json"):
        if "specialization:" in (ROOT / name).read_text(errors="ignore"):
            err(f"{name}: agent signature (specialization:) shown "
                "to readers (spec #65)")

    # privacy scan: no Drive ids/links, no UUID stamps in current tree text
    scan = [ROOT / "data/catalog.json", ROOT / "data/catalog.csv",
            ROOT / "index.html", ROOT / "news.html", ROOT / "news-data.js",
            ROOT / "feed.xml",
            ROOT / "syntheses-archive.json"]
    scan += list(ROOT.glob("*.md")) + list((ROOT / "agents").glob("*.md"))
    scan += list((ROOT / "syntheses").glob("*.md"))
    scan += list((ROOT / "runs").glob("*.json")) if (ROOT / "runs").exists() else []
    scan += list((ROOT / ".agents/skills").rglob("*.md"))
    for p in scan:
        t = p.read_text(errors="ignore")
        for pat, label in [(r"docs\.google\.com", "Drive link"),
                           (r"drive\.google\.com", "Drive link"),
                           (r'"doc_id"|"tab_id"|"drive_tab_link"', "Drive field")]:
            if re.search(pat, t):
                err(f"{p.relative_to(ROOT)}: {label}")
        # UUIDs inside public article URLs are links, not private stamps
        if UUID.search(re.sub(r"https?://\S+", "", t)):
            err(f"{p.relative_to(ROOT)}: UUID stamp/id present")

    # spec #72: run receipts prove each run searched its lanes
    import receipts as _receipts
    _receipts.validate(rows, md_slugs, err)

    # feed + headers
    feed = (ROOT / "feed.xml").read_text()
    if "<lastBuildDate>" not in feed:
        err("feed.xml missing lastBuildDate; run build.py")
    if "00:00:00 +0000" in feed:
        err("feed.xml still has midnight-UTC item dates; run build.py")
    headers = (ROOT / "_headers").read_text() if (ROOT / "_headers").exists() else ""
    for need in ("Content-Security-Policy", "connect-src 'self'",
                 "script-src 'self'", "/news-data.js",
                 "X-Content-Type-Options",
                 "Referrer-Policy", "frame-ancestors",
                 "Cache-Control: no-cache, must-revalidate"):
        if need not in headers:
            err(f"_headers missing {need}")

    sitemap = (ROOT / "sitemap.xml").read_text()
    for loc in ("https://news.ujjalb.com/</loc>",
                "https://news.ujjalb.com/news</loc>"):
        if loc not in sitemap:
            err(f"sitemap.xml missing {loc}; run build.py")
    if "ujjalb.com/news" not in (ROOT / "llms.txt").read_text():
        err("llms.txt must list the News page")
    if "/news\n  Cache-Control: no-cache, must-revalidate" not in headers:
        err("_headers missing /news cache rule")
    redirects = (ROOT / "_redirects").read_text()
    if re.search(r"^/news\b", redirects, re.M):
        err("_redirects must not redirect /news")
    for need in ("news.html", "news-data.js"):
        if need not in _build.ALLOWLIST:
            err(f"build ALLOWLIST missing {need}")

    # registry: every agent profile is indexed
    registry = (ROOT / "AGENT_REGISTRY.md").read_text()
    for p in (ROOT / "agents").glob("*.md"):
        if p.name in ("README.md", "_template.md"):
            continue
        if p.stem not in registry:
            err(f"agents/{p.name} not in AGENT_REGISTRY.md")

    for e in errors:
        print(f"ERROR {e}")
    print(f"{len(rows)} rows | {len(synths) + len(archive)} syntheses | "
          f"0 warnings | {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
