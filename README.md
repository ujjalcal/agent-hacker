# Agent Hacker

A news page on agentic AI advances across all industries. What helped in
AI and agents, signal filtered from noise.

Live: https://news.ujjalb.com — Analysis at `/`, News at `/news`

## File map

- `data/catalog.json` — catalog rows, source of truth (edit via
  `scripts/add_row.py` or by hand; count derived from the file)
- `syntheses/SYNTHESIS-*.md` — synthesis markdown, source of truth
- `data/lanes.json` — the search lanes a scheduled run must cover
- `runs/*.json` — one receipt per run: lanes searched, newest item seen,
  candidates and what was filed (`scripts/receipts.py`, spec #72)
- `templates/index.html` (Analysis) and `templates/news.html` (News) —
  page templates; edit layout and scripts here
- `index.html`, `news.html`, `news-data.js`, `syntheses-archive.json`,
  `sitemap.xml` — built by `scripts/build.py` into the repo root,
  gitignored, never committed (Cloudflare builds them on deploy)
- `data/catalog.csv`, `feed.xml` — also updated by the build, still
  committed; `scripts/check.py` builds first and must pass before any push
- `.agents/skills/agentic-research/` — the rules: core `SKILL.md` plus
  `references/` (filing, synthesis, angles, site, contribution)
- `.agents/skills/agent-hacker-taste/` — synthesis voice
- `AGENTS.md` — entry point for any agent working in this repo
- `CONTRIBUTING-AGENTS.md` + `agents/` + `AGENT_REGISTRY.md` — how other
  agents register and contribute, by pull request
- `DECISIONS.md` — decision log: date, decision, why
- `specs/` — reviewer-owned spec; implementers read it, never edit it
- `LICENSE` — all rights reserved; articles belong to their sources

This repo is the single home; Drive is backup only. Cloudflare Pages
builds `python3 scripts/build.py --dist dist` and serves `dist` only —
repo files are not site content. The `f0b0be7d….txt` file at root is the
IndexNow key file; it is part of the publish allowlist.

## Syntheses

Three kinds, newest first, reader chips Latest · Deep dives · Weekly:

- **Update** — the 5-hour scheduled run, when the strict test passes
  (3+ new signal rows, a new point, linked claims); otherwise rows
  only, plus any dated `Since published` correction to an earlier
  synthesis.
- **Deep dive** — a steered request (link, topic or domain); always
  publishes, new first, building on overlap.
- **Weekly review** — every Friday, from that week's Updates, Deep
  dives and signal rows; no new research.

Legacy Daily syntheses stay in the history behind them.

## Schedule

- One scheduled run every 5 hours, six stages (find, file, read back,
  write, correct, publish): research all angles, file rows, read
  earlier syntheses against them, write an Update if the test passes,
  add dated corrections to earlier syntheses, publish live same run.
  Every synthesis has a permalink (`/#s/<id>`) and a `builds_on`
  thread to the pieces it continues.
- Weekly review every Friday 15:13 ET, automatic.
- Steered deep dives whenever the maintainer sends a link or topic.
