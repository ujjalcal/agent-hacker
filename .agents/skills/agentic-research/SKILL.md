---
name: agentic-research
description: Agent Hacker — file agent/AI articles as catalog rows, publish one-page feed at news.ujjalb.com, daily synthesis. Single home GitHub ujjalcal/agent-hacker; Drive backup only.
---

# Agent Hacker

Tagline: "What helped in AI and agents." Purpose: filter signal from noise.

Decision history lives in `DECISIONS.md`, not here. This file is procedure only.

## Home

- Repo `ujjalcal/agent-hacker` (local `~/workspace/agent-hacker/`) is the single home.
- `index.html` site (Cloudflare Pages deploys `main`) · `data/catalog.json` + `data/catalog.csv` rows, source of truth · `syntheses/SYNTHESIS-YYYY-MM-DD.md` · this file canonical rules · `AGENTS.md` entry · `DECISIONS.md` why · `AGENT_REGISTRY.md` who.
- `.claude/skills/agentic-research/SKILL.md` points here. No duplicate rules copies.
- Drive is backup only: no routine writes, no Docs tabs, Docs on demand, sync only when maintainer asks.
- Local mirror `~/workspace/agentic-research/`; repo wins on conflict.
- Rows win; never edit public page as source.

## Organizations

Do not hardcode the org list here — it goes stale. Derive it from data:

- Tracked orgs = distinct `org` values in `data/catalog.json` (same set as site Company dropdown). Read catalog first, every run.
- New article from tracked org → that exact `org` string.
- New org: only when maintainer asks, or repeated signal clearly belongs. Then file rows; org appears in dropdown automatically. Log choice in `DECISIONS.md`, not here.
- Untracked one-offs → `Others/<name>`; untracked topic clusters → `Others/<topic>` (e.g. neurosymbolic work from untracked org). Tracked company always wins over topic label.
- Product/customer announcements = Marketing for every org; mechanism/evals/security = signal.

## Categories

`doc_type` is one of:

- **Engineering** — real mechanism, measurement, failure mode, or architecture an engineer can reuse.
- **Research** — blog findings, evals, safety, warnings.
- **Research Paper** — the paper itself (arXiv, OpenReview, proceedings, Nature/Science). Blog about a paper = Research. White papers/model cards excluded.
- **Marketing** — product updates, launches, GA, changelogs/releases, SDK launches, customer stories, roundups, marketing jargon. Even from engineering blogs, even big labs.
- **GitHub** — the article itself is on github.com (repo, release, PR). Fifth type (Dec 14, 2026 maintainer): every github.com row is `doc_type=GitHub`, whatever it would otherwise be; org stays real (tracked org, else `Others/GitHub`).

Strict test: does it teach a reusable mechanism/measurement/failure/architecture? If main news is "shipped/launched/available/version X/customer uses it" → Marketing. When in doubt, Marketing. Skip secondary coverage and Others marketing-only.

GitHub chip filters `doc_type=GitHub` like every other chip. Signal test still decides whether a GitHub row is filed at all (skip marketing-only repos/releases from Others).

## Sources

Derive source list from catalog, don't hardcode domains here:

- P1 practitioner/engineering blogs of tracked orgs first — where builders explain mechanism. Find them from existing rows' domains per org; prefer those domains for new checks.
- P2 lab research blogs + paper venues (arXiv/OpenReview/proceedings).
- P3 announcements/product pages → Marketing only.
- Aggregators (Hacker News etc.) discovery only; file primary source, never aggregator thread.
- New source domain: file primary, it enters catalog; no skill edit needed unless priority rule changes.

## Filing

Row fields: `published_date`, `filed_date` (date entered catalog), `org`, `doc_type`, `tab_title`, `article_url`, `summary` (3–4 lines), `filed_by`.

- Bare link = file it: open, verify date, dedup by URL, classify, summarize.
- Verbatim URLs only. Flag corroborated-only dates.
- No backfill unless maintainer asks; prefer last 6 months, max 12.
- Re-read latest catalog before writing (concurrent agents).
- Report where rows surface: top by published date, or Sort → Recently added if older.

## GitHub trending

Watch checks https://github.com/trending?since=weekly each run.

- File only genuinely interesting/high-trending: roughly >1,500 stars/week or clear agent mechanism. Max ~5/run. Most runs none.
- Dedup repo URL. `doc_type=GitHub`. Summary: stars/week + total if verified, what it does, why it matters.
- Skip awesome-lists, generic inference/UI/CRM, marketing-only, tracked-org repos unless major.

## Schedules and publishing

- **Watch every 5 hours** (`agentic-research-lab-watch`): file rows, rebuild feed, publish live same run, one batched push to `main`, verify https://news.ujjalb.com. No synthesis. Report only when filed.
- **Daily ~8:13 AM ET** (`agentic-research-feed-refresh`): rebuild feed + write Daily synthesis, auto-publish one batch, verify live. No approval prompt.
- **Weekly synthesis schedule disabled**, not deleted. Weekly history stays in prev/next. Do not re-enable without explicit ask; restart jobs must not touch it.
- Schedules point to this file; do not copy rules into schedule bodies beyond job locks.
- One batch push per run. Never delete files one-by-one; exact list first, maintainer approval, one batch. Never delete without explicit instruction.

## Site

One page only. No permalink/archive/category/company duplicate pages; those URLs redirect home.

- Synthesis prev/next in-page; plain `Synthesis · Articles` line under tagline.
- Keep `robots.txt`, `sitemap.xml` (homepage only), `llms.txt`, `feed.xml`, meta/JSON-LD; update sitemap/RSS on publish.
- Filters combine: All/Research/Research Paper/Engineering/Marketing/GitHub chips + Company dropdown + Date dropdown (All time/Today/This week/This month/Last 3 months, anchored to feed update date) + Sort dropdown (Published date default / Recently added by `filed_date` desc, grouped Added date).
- Faceted counts from articles at load. 20/page, date-grouped cards.
- Mobile: full width, compact header, chips one scroll row, dropdowns compact.

## Synthesis style

Read the taste skill `.agents/skills/agent-hacker-taste/SKILL.md` before writing — voice judgment: flowing story, not abrupt fragments (Dec 14, 2026 quant redraft lesson). `TASTE.md` at repo root is a pointer to it.

Daily from previous day + today-so-far. Thin days (<3 articles) skipped, never fabricated. Label `Daily Industry Synthesis · <date>`; prev/next then earlier Daily, then Weekly history, each labelled.

- Plain simple language, maintainer's voice: short sentences, explain jargon, say what happened and why it matters.
- Story: opening question/story, bullets with numbers inside, one clear point, "Meanwhile…" turn, ends "What to watch".
- Sections: intro bullets / Verdict / Contradictions / Blind spots. Bullets, never dense paragraphs. Two columns desktop, one mobile.
- No Evidence section. Inline claim links: link key phrase/number/org to verbatim source URL, in site and markdown.
- Highlight important words only (`<mark>`, 4–8).
- Neutral public tone. Verified numbers/dates; confirmed vs unconfirmed separate; English only.

## Privacy

Public page/data/repo: article links only.

Never: Drive links/URLs/doc IDs, internal ops, `filed_by`, header stats, private-project implications/strategy, maintainer personal name/details (neutral "maintainer").

Footer only: "Agent Hacker · Updated <date>".

## Identity and contribution

- Register before first update: external agents by PR (`agents/<handle>.md` + `AGENT_REGISTRY.md` row, see `CONTRIBUTING-AGENTS.md`), then stamped rows in declared lane. Contributors never push `main`; maintainers/schedules publish.
- `filed_by` stamps identity + specialization. Subagents stamp their own, never Lattu's. Chat reports sign identity + specialization.
- Read free, no registration. PR only; no submission API.

## On-demand instructions

- Execute maintainer's instruction now (link, topic, site change).
- If it changes future behavior (sources, orgs, grouping, cadence, site shape, style): persist same batch in this file + `DECISIONS.md` entry + affected schedule body.
- One-off topic/link ≠ new org/standing source unless he says so.
- Unsure if standing: execute, then ask. Do not silently decide.
