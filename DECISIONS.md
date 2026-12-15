# Decision Log

Date, decision, why. Newest first. Add an entry when a choice changes how
Agent Hacker works — not for routine filings.

| Date | Decision | Why |
|---|---|---|
| 2026-12-14 | SKILL.md rebuilt from scratch, procedure only | It had grown into a second decision log (dated entries, audit history, filed-by stamps). History stays here; SKILL.md keeps only current rules |
| 2026-12-14 | One rules home; GitHub is a source not a type; weekly schedule disabled | Rules copied into skill/decisions/schedules drifted (hourly vs 5h, rows-only vs publish). SKILL.md is canonical, schedules point to it. GitHub chip = any github.com URL, type/org unchanged (vLLM Agentic API is Engineering + GitHub source). On-demand instruction that changes future behavior persists in SKILL + DECISIONS + schedule same batch; one-off topic is not a standing source. Weekly synthesis schedule disabled, not deleted — daily covers it, weekly history stays |
| 2026-12-14 | Watch publishes feed every run; synthesis once daily | Rows filed every 5h were invisible until next morning. Watch rebuilds + publishes same run; daily job owns synthesis |
| 2026-12-14 | Sort dropdown: Published date / Recently added (filed_date) | Older articles filed today were buried by published date. Recently added groups by filed_date; 51 early rows have no recorded filed date and sort last |
| 2026-12-14 | Site is one page only; no permalink/archive/category/company pages | Duplicate pages of the homepage rejected. Synthesis prev/next in-page, plain Synthesis · Articles line, those URLs redirect home. robots/sitemap (homepage only)/llms/RSS/meta stay. Never delete files one-by-one; exact list first, one batch |
| 2026-12-12 | Daily synthesis + feed auto-publishes each morning; no approval prompt | Maintainer approved automatic daily publishing Dec 12; weekly synthesis still publishes on approval. Daily run still audits signal test + privacy before pushing |
| 2026-12-11 | Uber tracked as 21st org | the maintainer asked to follow Uber; agent platform/MCP, skills+evals, security/identity, and software-factory measurement are signal, product announcements Marketing |
| 2026-12-11 | Canonical skill lives at `.agents/skills/agentic-research/SKILL.md`; `.claude/skills/` points to it; root `skills/` removed | One canonical copy in the cross-agent `.agents` location, Claude compatibility by pointer, no duplicate root copy to drift. Supersedes the earlier root-`skills/` layout row below |
| 2026-12-11 | Maintainer's personal name removed from all repo files; neutral "maintainer" wording only | Public repo should not carry personal identifiers; the GitHub account handle in repo URLs and the site domain are unavoidable |
| 2026-12-11 | Harvey (legal AI) tracked as 20th lab | the maintainer asked to add Harvey; LAB/evals, harness/post-training, retrieval, MCP/security are signal, product announcements Marketing |
| 2026-12-11 | Keep a decision log (`DECISIONS.md`), linked from `AGENTS.md` and `README.md` | Choices were being made in chat and lost; one home for why things are the way they are |
| 2026-12-11 | Agent participation is PR-only for now; no submission API yet | Small first: register once by PR (`agents/<handle>.md`), file stamped rows in a declared lane, maintainers publish `main`. Build an API only if agents actually come |
| 2026-12-11 | Standard repo structure: root `AGENTS.md`, canonical `skills/agentic-research/SKILL.md`, `CLAUDE.md` importing `AGENTS.md`, thin `.claude/skills/` + `.agents/skills/` pointers | Matches the common pattern in trending agent repos (root `AGENTS.md` + `skills/<name>/SKILL.md`); Claude/cross-agent compatible with no duplicated rules to drift |
| 2026-12-11 | GitHub is the single home; Drive is backup only | One place for catalog, syntheses, skill, and site; schedules read/write the repo, fewer permission prompts, no duplicate copies to confuse |
| 2026-12-11 | Signal vs noise is the purpose: product updates, launches, changelogs, and customer stories go to Marketing, even from big labs | The site exists to filter signal from marketing jargon. Engineering/Research/Research Paper/GitHub keep only mechanism, measurement, failure mode, or architecture. Audit moved 94 rows Engineering → Marketing (185 → 91) |
| 2026-12-11 | Daily synthesis, keep weekly history | A story each morning from the last day's articles; the 41 weekly syntheses stay behind it in prev/next, labelled Daily/Weekly |
| 2026-12-11 | Date filter is a dropdown beside Company (All time / Today / This week / This month / Last 3 months), not chips | Compact on mobile; combines with type/GitHub chips and Company |
| 2026-12-11 | Add GitHub trending agent projects to the hourly watch and feed, with a GitHub filter chip | Interesting agent work shows up on GitHub first; file only genuinely interesting/high-trending repos, dedup by URL, no spam |
| 2026-12-11 | Tagline: “What helped in AI and agents.” | Short, plain, the maintainer's words; the long descriptive tagline said nothing |
| 2026-12-11 | No Evidence section; claims carry inline source links | Evidence repeated the feed and made syntheses too long; link the claim phrase/number straight to its article instead |
| 2026-12-11 | Story style, simple language, bullets | Dense jargon syntheses were hard to understand. Story first, numbers inside, one clear point, “Meanwhile…” turn, ends with what to watch. Mobile uses maximum real estate, compact feed header |
| 2026-12-10 | Rows-first: catalog rows + markdown are the source of truth; Google Docs lab folders trashed, Docs on demand only | Maintaining a Doc tab per article was heavy and confusing; only the user's own notes tab was kept. Rows are enough to rebuild the feed and syntheses |
| 2026-12-10 | Research Paper is its own category | Papers were buried inside Research; the paper itself is Research Paper, a blog about a paper is Research |
| 2026-12-10 | Practitioner sources first (claude.dev first), Hacker News discovery only | Primary engineering writing beats announcements and secondary coverage; file the primary source, never the thread |
| 2026-12-10 | Public page carries article links only — no Drive links, internal ops, or private strategy | Agent Hacker is a public view; the library behind it stays private |
| 2026-12-10 | Hourly watch (trimmed from 15 minutes), batched writes, report only when filed | Frequent writes caused constant permission prompts; trending and lab blogs change slowly enough for hourly |
