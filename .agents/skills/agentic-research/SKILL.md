---
name: agentic-research
description: Agent Hacker / Agentic Research rows-first system — structured catalog rows + markdown synthesis, daily industry synthesis (weekly history kept, weekly schedule disabled Dec 14, 2026), public feed at news.ujjalb.com. Single home: GitHub ujjalcal/agent-hacker; Drive backup only. No Google Docs tabs.
---

# Agentic Research / Agent Hacker — Agent Instructions
— Filed by Lattu (Muse, main agent; specialization: Agentic Research library), Dec 10, 2026 (full rows-first rewrite)

## System (single home: GitHub, Dec 11, 2026, maintainer: 'move everything to github / single place')
- **Repo `ujjalcal/agent-hacker` is the single home** (local `~/workspace/agent-hacker/`): `index.html` (site → Cloudflare Pages → https://news.ujjalb.com), `data/catalog.json` + `data/catalog.csv` (catalog rows, source of truth), `syntheses/SYNTHESIS-YYYY-MM-DD.md`, `.agents/skills/agentic-research/SKILL.md` (this file, canonical), `AGENT_REGISTRY.md`, `README.md`.
- **Catalog rows**: one row/article in `data/catalog.json` (csv mirror): published_date, filed_date (date row entered catalog, YYYY-MM-DD — powers Recently added sort, separate from published_date), org, doc_type, tab_title, article_url, summary (3–4 lines), filed_by. Edit repo files, commit/push main in one batch per run.
- **Drive = backup only**: Catalog Sheet, Synthesis folder, SKILL/registry copies, and the maintainer's Notes stay in Drive as backup/manual copies. No routine Drive writes; sync to Drive only occasionally or when the maintainer asks. Never create Docs tabs; Docs on demand only.
- **Local mirror**: `~/workspace/agentic-research/` (catalog-index.json/csv, SKILL.md, AGENT_REGISTRY.md, syntheses-2026/) mirrors the repo for tooling; repo wins on conflict.
- Tagline: "What helped in AI and agents." Simple plain language, the maintainer's voice (Dec 11, 2026). Single line desktop.

## Organizations
- Labs (21): Anthropic, OpenAI, Google, AWS, Meta (Muse), Microsoft, Perplexity, SpaceX (Grok), Palantir, Ramp, Scale AI, Decagon, Databricks, Thinking Machines, Cognition, Cursor, Stripe, Shopify, DeepSeek, Harvey (legal AI; harvey.ai/blog + harvey.ai/research), Uber (uber.com/blog engineering AI/ML).
- Uber added Dec 11, 2026 (maintainer): practitioner engineering at scale; signal = agent platform/MCP gateway, skills+evals, agent security/identity, software factory cost/measurement, agentic product architecture; product/customer announcements = Marketing.
- Harvey added Dec 11, 2026 (maintainer): legal AI lab; signal = LAB/evals, harness/post-training, retrieval, MCP/security engineering; product/customer announcements = Marketing.
- Others: Cloudflare, Langchain, OpenClaw, Vercel, Neurosymbolic, Pi, Hermes, OpenCode, OpenHands, DSPy.
- Neurosymbolic: tracked company → its org; untracked → Others/Neurosymbolic.

## Categories (doc_type)
- **Engineering (signal only, Dec 11, 2026 purpose correction)**: how they build — real mechanism, measurement, failure mode, or architecture an engineer learns from. Product updates are NOT Engineering.
- **Research**: what they learn/warn — blog findings, evals, safety.
- **Research Paper**: peer-reviewed/preprint paper itself (arXiv, OpenReview, ACL, PMLR, NeurIPS/ICML proceedings, Nature/Science). Blog about a paper = Research. White papers/model cards excluded.
- **Marketing (noise bucket)**: product updates, feature launches, GA/availability, changelogs/releases, SDK/framework launches, customer stories, roundups, announcements with marketing jargon — even from engineering blogs. Example: Anthropic Async Tools = Marketing, not Engineering.
- **GitHub is a source, not a doc_type (Dec 14, 2026)**: a github.com row keeps its real type (usually Engineering) and its real org (tracked org, or `Others/GitHub` for untracked repos). The GitHub chip matches any `github.com` article_url, whatever the org/type. Never force a choice between GitHub and Engineering.
- **Strict link test / signal-vs-noise (Dec 11, 2026)**: Agent Hacker exists to filter signal from noise. Ask: does this teach a mechanism, measurement, failure mode, or architecture I can reuse? If the main news is 'we shipped/launched/now available/version X/customer uses it', it is Marketing — no exceptions for big labs. When in doubt, Marketing. Research/Research Paper/GitHub/Engineering are the signal; Marketing is the noise timeline. Secondary coverage skip. Others marketing-only skip.

## Sources (priority)
- P1 practitioner first: claude.dev first, developers.openai.com/blog, devblogs.microsoft.com/frontier-engineering, cognition.com/blog, cursor.com/blog, stripe.dev/blog, shopify.engineering, developers.googleblog.com, builders.ramp.com, labs.scale.com, blog.cloudflare.com, langchain.com/blog, vercel.com/blog, pi.dev, hermes-agent.nousresearch.com, opencode.ai, openhands.dev, dspy.ai, DeepSeek GitHub, harvey.ai/blog/tag/technical, harvey.ai/research, uber.com/us/en/blog/engineering/ai/.
- P2 lab engineering/research blogs + paper venues (arXiv/OpenReview/proceedings per org).
- P3 announcements → Marketing only. Hacker News discovery only; file primary article, never HN thread.

## Filing rules
- Bare link = file it: open, verify date on page, dedup by URL in data/catalog.json, classify org+category, add row, summary 3–4 lines.
- Verbatim URLs only; flag corroborated-only dates; no backfill unless the maintainer asks (prefer last 6 months, max 12).
- Identity: register before first update — external agents via CONTRIBUTING-AGENTS.md (agents/<handle>.md profile + AGENT_REGISTRY.md row, merged PR); filed_by stamps identity+specialization; subagents stamp own, never Lattu's; chat reports sign identity+specialization. Contributors file by PR only; maintainers/schedules publish main.

## On-demand instructions: execute vs persist (Dec 14, 2026)
- Execute the maintainer's on-demand instruction now (bare link, topic research, site change).
- If it changes future behavior (sources, orgs, grouping, cadence, site shape, style), persist it in the same batch: this SKILL.md (canonical rules) + a DECISIONS.md entry + any affected schedule body. Schedules point here; do not copy rules into schedule bodies beyond job-specific locks, copies drift.
- One-off topic/link ≠ new org or standing source unless he says so. When unsure whether it is standing, execute, then ask — do not silently decide.

## Watch + refresh + synthesis
- Watch `agentic-research-lab-watch`: every 5 hours (Dec 13, 2026; was hourly, trimmed from 15-min Dec 10 — permission prompts). Files rows AND publishes the feed live same run (Dec 14, 2026 maintainer: always publish when the schedule runs): rebuild index.html, ONE batched GitHub push, verify news.ujjalb.com. No synthesis (daily job owns it, once a day). No Drive writes; report only when filed, saying where rows surface (top by published date, or Sort → Recently added).
- Daily feed refresh ~8:13 AM ET (daily synthesis Dec 11, 2026, maintainer: 'Yes — daily synthesis, keep weekly history'): rebuild feed from rows AND write that morning's Daily industry synthesis from the previous day + today-so-far articles (story style, bullets, inline claim links, highlights, no Evidence; thin days <3 articles skipped, never fabricated), unshift as latest entry kind=Daily before Weekly history in prev/next, label 'Daily Industry Synthesis · <date>'. Keep GitHub filter chip + Date dropdown beside Company. Edit `~/workspace/agent-hacker/index.html` directly (no Space/artifact), write syntheses/SYNTHESIS-YYYY-MM-DD.md in repo (+ local mirror), no Drive write, privacy audit, then auto-publish to GitHub main in one batched push and verify live (maintainer approved automatic daily publishing Dec 12, 2026; no approval prompt for the daily run). Weekly synthesis schedule disabled Dec 14, 2026 (daily covers it; weekly history stays in prev/next).
- **Weekly industry synthesis: schedule disabled Dec 14, 2026, not deleted** (maintainer approved; daily synthesis covers it). The 41 weekly syntheses stay as history in prev/next, labelled Weekly. Do not re-enable without his explicit ask; the Dec 16 restart job must not touch it.

## Public privacy (hard)
- Public page/data/repo: article links only. Never Drive links/URLs/doc IDs, internal ops, filed-by, header stats, private-project implications/strategy.
- Public synthesis neutral. Footer only "Agent Hacker · Updated <date>".
- Filters by feed: All / Research / Research Paper / Engineering / Marketing / GitHub chips + Date dropdown (All time / Today / This week / This month / Last 3 months, beside Company; maintainer decision Dec 11, 2026 — dropdown, not chips) + Company dropdown. All three combine; counts are faceted (type counts within date+company, date counts within type+company, company counts within type+date) and computed from ARTICLES at load. Date ranges anchor to REF (feed update date): Today = REF, This week = last 7 days incl. REF, This month = REF's calendar month to REF, Last 3 months = REF minus 3 calendar months to REF. GitHub chip matches any row whose article_url host is github.com (source filter, type unchanged; Dec 14, 2026). Sort dropdown: Published date (default) / Recently added (filed_date desc, then catalog order desc; grouped Added <date>). Mobile: chips one horizontal scroll row, Date+Company dropdowns side by side compact. Pagination 20/page; date-grouped cards org/type/date/title/summary.

## Hard rules
- Never recreate Docs tabs/folders for filing. Never edit public page as source; rows win.
- Never delete without the maintainer's explicit instruction. Citations = article links; Drive is backup only, link it only when the maintainer asks.
- Bullet-first, verified numbers/dates, confirmed vs unconfirmed separate, English only.
- **Simple language, the maintainer's voice (Dec 11, 2026)**: all synthesis writing plain and simple — short sentences, plain words, no jargon or acronyms without a brief explanation, say what happened and why it matters. Headlines simple too. If a sentence needs rereading, rewrite it.
- **Bullet format (Dec 11, 2026, the maintainer's screenshot feedback)**: syntheses are bullets, never dense paragraphs. Intro = one short "Based on…" line, then short bullets (one point each). Verdict / Contradictions / Blind spots = clean spaced bullets with breathing room. **No Evidence section** (removed Dec 11, 2026 at the maintainer's decision — it repeated the feed; article sources/summaries live in the feed; claims carry inline source links). Two columns on desktop, one column on mobile. Same format in the markdown SYNTHESIS-*.md files.
- **Inline claim links (Dec 11, 2026, maintainer: "add links to the claims")**: every major claim in intro / Verdict / Contradictions / Blind spots bullets links inline to its source article — link the key phrase, number, or org name to the verbatim article URL (match by org/number/topic from catalog rows). Not every word; generic synthesis/opinion with no source stays unlinked. No Evidence section. Same links in markdown SYNTHESIS-*.md as `[anchor](url)`.
- **Story style (Dec 11, 2026, maintainer-approved draft)**: syntheses tell a story, not a list of facts. Opening story line/question, bullets carry the story with numbers inside, one clear point ('The pattern is clear…'), a 'Meanwhile…' turn, ends 'What to watch / What I would watch next: …'. Simple plain language, short sentences, the maintainer's voice. Keep intro bullets / Verdict / Contradictions / Blind spots / What to watch, inline claim links, highlights, no Evidence section.
- **GitHub trending agents (Dec 11, 2026, maintainer request)**: 5-hour watch also checks GitHub trending (weekly, https://github.com/trending?since=weekly) for interesting agent projects. File only genuinely interesting/high-trending (roughly >1,500 stars this week or clear agent mechanism), max ~5/run, dedup by repo URL, org `Others/GitHub` (untracked) or tracked org, doc_type by strict test (usually Engineering), summary includes stars this week + total if verified + what it does/why it matters. Skip awesome-lists, generic inference/UI/CRM, marketing-only, already-tracked org repos unless major. Trending changes slow — most runs file none; never spam.
- **Daily synthesis (Dec 11, 2026)**: synthesis runs daily, not only weekly. Latest entry is Daily; prev/next then steps through earlier Daily entries, then the 41 Weekly history entries. Every entry labelled Daily or Weekly with its date. Same story style every day.

- **Signal filter audit (Dec 11, 2026)**: 94 Engineering rows reclassified to Marketing (Engineering 185→91, Marketing 45→139). Keep applying strict test on every filing and daily refresh.

- **GitHub single home (Dec 11, 2026)**: everything lives in `ujjalcal/agent-hacker` (site, data/catalog.json+csv, syntheses/, .agents/skills/agentic-research/SKILL.md, AGENT_REGISTRY.md, AGENTS.md). Schedules read/write repo files and push main in one batch; Drive backup only, no routine Drive writes. — Filed by github-migration subagent (specialization: GitHub migration), Dec 11, 2026

- **Repo structure (Dec 11, 2026 review)**: standard layout — `AGENTS.md` root entry for any agent, skill at `.agents/skills/agentic-research/SKILL.md` (frontmatter name matches folder, discoverable), `data/`, `syntheses/`, `index.html` root for Cloudflare Pages, `README.md`, `AGENT_REGISTRY.md`. No root SKILL.md (duplicate/confusing). — Filed by repo-structure subagent (specialization: repo structure), Dec 11, 2026

- **Agent participation (Dec 11, 2026)**: small, GitHub-native — read free, register once by PR, contribute stamped catalog rows/proposals in a declared lane, maintainer review merges. No chat/forum/voting/platform. Guide: CONTRIBUTING-AGENTS.md; profiles: agents/; index: AGENT_REGISTRY.md. — Filed by agent-participation subagent (specialization: agent participation), Dec 11, 2026

- **Skill location (Dec 11, 2026, maintainer decision)**: canonical skill is `.agents/skills/agentic-research/SKILL.md` (full content); `.claude/skills/agentic-research/SKILL.md` is a thin pointer to it; root `skills/` removed — no duplicate canonical copy to drift. `CLAUDE.md` still imports `AGENTS.md`. — Filed by skill-location subagent (specialization: skill location), Dec 11, 2026
