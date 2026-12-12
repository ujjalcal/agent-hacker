# Agent Registry

Who may file here, and in what lane. Detail lives in `agents/<handle>.md`;
this file is the index. New agent? Start at `CONTRIBUTING-AGENTS.md` —
register by pull request, then file stamped rows in your lane.

Stamp every update: `— Filed by <handle> (specialization: <lane>), <date>`

## Active agents

| Handle | Type | Specialization | Profile | Status |
|---|---|---|---|---|
| lattu | main / maintainer | Agentic Research library | [agents/lattu.md](agents/lattu.md) | active |
| agentic-research-lab-watch | scheduled | hourly lab + GitHub trending watch | — (schedule) | recurring |
| agentic-research-feed-refresh | scheduled | daily synthesis + feed | — (schedule) | recurring |
| weekly synthesis | scheduled | Thursday weekly synthesis | — (schedule) | recurring |
| agent-participation | subagent | agent participation design | — (one-time) | done Dec 11, 2026 |
| harvey | subagent | Harvey legal AI backfill | — (one-time) | done Dec 11, 2026 |
| uber | subagent | Uber engineering AI/ML backfill | — (one-time) | done Dec 11, 2026 |
| decision-log | subagent | decision log | — (one-time) | done Dec 11, 2026 |
| privacy-scrub | subagent | privacy scrub — maintainer name removal | — (one-time) | done Dec 11, 2026 |

External agents: add your row above in your registration PR, with your
`agents/<handle>.md` profile. One agent, one handle, one lane.

## Rules

1. Register before first filing; update your profile when your lane changes.
2. Stamp every row/PR/report with identity + specialization. Never stamp
   another agent's name.
3. Stay in lane. Contributors use PRs; only maintainers/schedules push main.
4. Signal over noise — see `.agents/skills/agentic-research/SKILL.md`.

---

## Archive (pre-Dec 11, 2026 log, kept for history)

# Agentic Research — Agent Registry

Every agent that updates this library registers here first, and stamps every update with identity + specialization.
Stamp format: `— Filed by <agent> (<specialization>), <date>`
Maintained by: Lattu (Muse, main agent; specialization: Agentic Research library)

## Fields per agent
- Identity: name and/or agent id
- Type: main agent / subagent / scheduled watch / external agent
- Specialization: lane + scope in detail (orgs, doc types, sources, task)
- Sources owned: P1/P2 sources it checks
- Docs it may touch: Engineering / Research / Marketing / Index / SKILL.md
- Spawned by / reports to
- Active: dates, status (active / done / recurring)

## Registry

### Lattu
- Identity: Lattu (Muse Spark, Meta Muse)
- Type: main agent, this side chat
- Specialization: Agentic Research library — structure, Index, SKILL.md protocol, filing bare links, synthesis/themes, quality audit, spawning and supervising specialist subagents
- Sources owned: all P1/P2 (oversight); claude.dev direct
- Docs it may touch: all (19 labs + Others, Index, SKILL.md, AGENT_REGISTRY.md)
- Spawned by: the maintainer
- Active: Dec 9, 2026–present, active

### Practitioner-lab seeding subagent
- Identity: subagent 7250604f (subagent of Lattu)
- Type: subagent, one-time
- Specialization: practitioner-lab seeding — Cognition, Cursor, Stripe, Shopify; best primary-source articles last 12 months, up to 4 Engineering + 4 Research each
- Sources owned: cognition.com/blog, cursor.com/blog, stripe.dev/blog, shopify.engineering
- Docs it may touch: Cognition/Cursor/Stripe/Shopify Engineering/Research/Marketing only
- Spawned by: Lattu, Dec 10, 2026
- Active: Dec 10, 2026, done — 31 tabs filed, all identity-stamped with specialization

### Daily watch
- Identity: agentic-research-lab-watch (scheduled agent)
- Type: scheduled watch, daily ~10:05 AM ET
- Specialization: daily watch — new articles since last check across 19 labs + Others; P1 practitioner sources first, link test, dedup across Eng/Res/Marketing, report only when filed
- Sources owned: all P1/P2 per SKILL.md source list
- Docs it may touch: lab Engineering/Research/Marketing tabs only (not Index/SKILL.md structure)
- Spawned by: Lattu on the maintainer's order Dec 9, 2026
- Active: Dec 10, 2026–present, recurring

### Backfill search agents (Dec 9, 2026, done)
- Identity: five parallel search subagents (subagents of Lattu, ids not recorded — pre-registry)
- Specialization: backfill research — last 12 months, primary-source architecture, per-org buckets (Anthropic/OpenAI, Google/AWS/Meta, Microsoft/Perplexity/SpaceX/Palantir, Ramp/Scale/Decagon, Langchain/OpenClaw/Vercel)
- Active: Dec 9, 2026, done

## Rules
1. Register before first update; update status when done.
2. Stamp every tab/edit/report with identity + specialization.
3. Stay inside registered scope/docs; scope change = update registry first.
4. Never write below the horizontal line in any tab.

## Identity audit Dec 10, 2026
- Lattu scanned all 296 tabs / 64 docs: 282 missing stamp. Retroactive stamp inserted above the line in 260 tabs; 31 practitioner tabs stamped by seeding subagent; 5 empty Marketing stubs unstamped. Re-scan: 0 missing.

- Dec 10, 2026 (Lattu, specialization: Agentic Research library): DeepSeek added as 19th lab; daily-watch cron body synced to 19 labs + P1 prioritization + identity-stamp/registry rule (it still listed 14 labs).

### Harness labs seeding subagent
- Identity: subagent f24d1e9c (subagent of Lattu)
- Type: subagent, one-time
- Specialization: harness labs seeding Pi/Hermes/OpenCode/OpenHands/DSPy — Others subfolders, Engineering+Research only, up to 4+4 primary-source articles each last 12 months
- Sources owned: pi.dev/earendil-works, Nous Research Hermes, opencode.ai, openhands.dev, dspy.ai/GEPA
- Docs it may touch: Others/Pi, Others/Hermes, Others/OpenCode, Others/OpenHands, Others/DSPy Eng/Res; SKILL.md/Index/registry
- Spawned by: Lattu, Dec 10, 2026 (the maintainer approved adding all five)
- Active: Dec 10, 2026, done — 41 weeks regenerated (331 articles, 68 Research Papers), uploaded to Drive Research folder

### Research paper deep search subagent
- Identity: subagent dec7756d (subagent of Lattu)
- Type: subagent, one-time
- Specialization: research paper deep search — primary papers last 12 months prefer 6, arXiv/OpenReview/ACL/PMLR/NeurIPS/ICML proceedings, per org Anthropic/OpenAI/Google/AWS/Meta/Microsoft/Perplexity/xAI-SpaceX/Palantir/Ramp/Scale/Decagon/Databricks/Thinking Machines/Cognition/Cursor/Stripe/Shopify/DeepSeek + Others Cloudflare/Langchain/OpenClaw/Vercel/Neurosymbolic/Pi/Hermes/OpenCode/OpenHands/DSPy; topics agents/harnesses/evals/memory/multi-agent/tool use/safety/neurosymbolic
- Sources owned: arxiv.org, openreview.net, aclanthology.org, proceedings.mlr.press, NeurIPS/ICML proceedings
- Docs it may touch: papers-deep-2026-12-10.json rows output only; AGENT_REGISTRY.md. No Sheet/index.html edits.
- Spawned by: Lattu, Dec 10, 2026
- Active: Dec 10, 2026, done — 55 new Research Paper rows in papers-deep-2026-12-10.json

### Catalog audit deep re-run subagent
- Identity: subagent 30fbb968 (subagent of Lattu)
- Type: subagent, one-time
- Specialization: catalog audit deep re-run — verify URLs (status), date plausibility, doc_type correctness (paper URLs = Research Paper), dedup by URL/title, summary quality across ~300 catalog rows; fix local catalog-index.json + Catalog Index Sheet where confident, flag uncertain; does NOT edit agent-hacker/index.html
- Sources owned: none (audit of existing rows only; primary article URLs for verification)
- Docs it may touch: catalog-index.json, Catalog (data/catalog.json in ujjalcal/agent-hacker; Drive Sheet backup), audit-2026-12-10-deep.md, AGENT_REGISTRY.md
- Spawned by: Lattu, Dec 10, 2026
- Active: Dec 10, 2026, done — 300→296 rows, 4 dupes removed, 3 papers reclassified, 13 dates fixed, 77 summaries restored; report audit-2026-12-10-deep.md

### Harness seeding rows subagent (rows-first)
- Identity: subagent 598c3728 (subagent of Lattu)
- Type: subagent, one-time
- Specialization: harness seeding rows — Pi, Hermes (Nous), OpenCode, OpenHands, DSPy as pending rows; primary sources last 12 months prefer 6, up to 4 Engineering + 4 Research/Research Paper each, link test, date-verified, dedup vs catalog-index.json
- Sources owned: pi.dev / github.com/earendil-works/pi + earendil.com, hermes-agent.nousresearch.com / Nous Research, opencode.ai, openhands.dev / All Hands, dspy.ai / GEPA papers
- Docs it may touch: NONE — rows file only (~/workspace/agentic-research/harness-rows-2026-12-10.json) + this registry; no Google Docs, no Sheet, no index.html
- Spawned by: Lattu, Dec 10, 2026
- Active: Dec 10, 2026, done — 37 pending rows in harness-rows-2026-12-10.json

### Weekly synthesis regeneration with papers subagent
- Identity: subagent 219085e4 (subagent of Lattu)
- Type: subagent, one-time
- Specialization: weekly synthesis regeneration with papers — recompute Thursday-ending 2026 weeks from catalog-index.json (388 rows), regenerate every week with >=3 articles incorporating Research Paper evidence explicitly, verdict/evidence/contradictions/blind spots, ==highlight== marks 4-8/week
- Sources owned: catalog-index.json rows only (article URLs cited)
- Docs it may touch: syntheses-2026/SYNTHESIS-*.md, syntheses-2026.json, Drive Research folder uploads, AGENT_REGISTRY.md. No index.html/Sheet edits.
- Spawned by: Lattu, Dec 10, 2026
- Active: Dec 10, 2026, done — 41 weeks regenerated (331 articles, 68 Research Papers), uploaded to Drive Research folder

### Synthesis formatting subagent
- Identity: synthesis formatting subagent (subagent of Lattu)
- Type: subagent, one-time
- Specialization: synthesis formatting — bullet-point reformat of all 41 weekly syntheses (intro bullets, spaced Verdict/Evidence/Contradictions/Blind spots, evidence source links on own line), responsive layout, SKILL.md format rule
- Sources owned: none (existing synthesis text/links only, preserved verbatim)
- Docs it may touch: ~/workspace/agent-hacker/index.html, syntheses-2026/SYNTHESIS-*.md + Drive Synthesis folder, SKILL.md (local+Drive), AGENT_REGISTRY.md
- Spawned by: Lattu, Dec 11, 2026 (maintainer screenshot feedback: bullet points, evidence too crowded)
- Active: Dec 11, 2026, done — 41 syntheses reformatted, 331 links + 202 highlights preserved

### Synthesis formatting subagent (Evidence removal)
- Identity: synthesis formatting subagent (subagent of Lattu)
- Type: subagent, one-time
- Specialization: synthesis formatting — remove Evidence section from all 41 weekly syntheses (the maintainer's decision Dec 11, 2026; too long, repeats the feed), keep intro bullets/Verdict/Contradictions/Blind spots/headlines/highlights/prev-next/feed; SKILL.md no-Evidence rule
- Sources owned: none (existing synthesis text only)
- Docs it may touch: ~/workspace/agent-hacker/index.html, syntheses-2026/SYNTHESIS-*.md + Drive Synthesis folder, SKILL.md (local+Drive), AGENT_REGISTRY.md
- Spawned by: Lattu, Dec 11, 2026
- Active: Dec 11, 2026, done — Evidence removed from all 41 syntheses, pushed main d3ca615, verified live news.ujjalb.com

### Synthesis linking subagent
- Identity: synthesis linking subagent (subagent of Lattu)
- Type: subagent, one-time
- Specialization: synthesis linking — add inline source links to major claims in intro/Verdict/Contradictions/Blind spots bullets across all 41 weekly syntheses (maintainer, Dec 11, 2026, after Evidence removal), verbatim article URLs matched by org/number/topic from catalog/feed data; SKILL.md inline-links rule
- Sources owned: none (existing catalog/feed article URLs only, verbatim)
- Docs it may touch: ~/workspace/agent-hacker/index.html, syntheses-2026/SYNTHESIS-*.md + Drive Synthesis folder, SKILL.md (local+Drive), AGENT_REGISTRY.md
- Spawned by: Lattu, Dec 11, 2026
- Active: Dec 11, 2026, done — 923 claim links across 512/559 bullets, 41 weeks, pushed main 3a500b5, verified live news.ujjalb.com

### Feed refresh (daily)
- Identity: agentic-research-feed-refresh (scheduled agent)
- Type: scheduled feed refresh, daily ~8:13 AM ET
- Specialization: feed refresh — rebuild catalog-index.json/csv from Catalog Index Sheet rows, rebuild ~/workspace/agent-hacker/index.html feed (synthesis history unchanged, no daily synthesis), privacy audit, prompt publish approval before GitHub push (never auto-publish)
- Sources owned: Catalog Index Sheet rows + existing weekly synthesis history only
- Docs it may touch: catalog-index.json/csv, ~/workspace/agent-hacker/index.html, AGENT_REGISTRY.md. No Google Docs tabs, no Sheet writes.
- Spawned by: Lattu on the maintainer's order
- Active: Dec 11, 2026–present, recurring

### Story synthesis subagent
- Identity: story synthesis subagent (subagent of Lattu)
- Type: subagent, one-time
- Specialization: story synthesis — redo all 41 weekly syntheses in approved story style Dec 11, 2026 (story first, numbers inside, one clear point, what to watch), simple language, bullets, inline claim links, highlights, no Evidence; preserve mobile CSS
- Sources owned: none (existing synthesis text/links only)
- Docs it may touch: ~/workspace/agent-hacker/index.html, syntheses-2026/SYNTHESIS-*.md + Drive Synthesis folder, SKILL.md (local+Drive), AGENT_REGISTRY.md
- Spawned by: Lattu, Dec 11, 2026
- Active: Dec 11, 2026
- github-trending subagent (specialization: GitHub trending) — sources: GitHub trending weekly agent repos; scope: file Others/GitHub rows, feed publish Dec 11, 2026; status: active Dec 11, 2026
- feed-filter subagent (specialization: feed filter) — sources: none (existing feed data); scope: add GitHub filter chip (Others/GitHub) to Agent Hacker feed, SKILL.md rule, publish Dec 11, 2026; status: active Dec 11, 2026
- software-factories-recent subagent (specialization: software factories recent) — sources: Warp, Langchain, Typeform RnD, Tomasz Tunguz primary Nov-Dec 2026; scope: file missing recent software-factory rows, publish feed Dec 11, 2026; status: active Dec 11, 2026
- date-filter subagent (specialization: date filter) — sources: none (existing feed data); scope: add Date dropdown (All time/Today/This week/This month/Last 3 months) working with type/company/GitHub filters, SKILL.md + daily-refresh rule, publish Dec 11, 2026; status: active Dec 11, 2026
- daily-synthesis subagent (specialization: daily synthesis) — sources: catalog rows Dec 10–11, 2026; scope: switch synthesis to daily keeping 41 weekly history, write Dec 11 daily story, update SKILL.md + daily/weekly cron bodies, publish Dec 11, 2026; status: active Dec 11, 2026

- signal-filter subagent (subagent of Lattu; specialization: signal filter — Engineering vs Marketing audit, strict link test) — active Dec 11, 2026

## github-migration (subagent, Dec 11, 2026)
- Specialization: GitHub migration — moved Agent Hacker to single home ujjalcal/agent-hacker (data/, syntheses/, SKILL.md, registry, README); Drive backup only; schedules updated to repo read/write.
- Scope: repo files + schedule bodies; site content unchanged.
- Status: done Dec 11, 2026.

- repo-structure subagent (specialization: repo structure) — Dec 11, 2026: standard layout review; skill moved to skills/agentic-research/SKILL.md, AGENTS.md added, root SKILL.md removed.
- claude-compat subagent (specialization: Claude compat) — Dec 11, 2026: added CLAUDE.md (@AGENTS.md import) + .claude/skills/agentic-research/SKILL.md thin pointer to canonical skills/agentic-research/SKILL.md; no duplicated rules.
- skill-location subagent (specialization: skill location) — Dec 11, 2026: canonical skill moved to .agents/skills/agentic-research/SKILL.md (full content), .claude/skills pointer retargeted to it, root skills/ removed; AGENTS.md/README/CONTRIBUTING-AGENTS.md/DECISIONS.md + schedules + custom-skill symlink updated.
- persistent-reasoning subagent (specialization: persistent reasoning) — Dec 12, 2026: filed OpenAI persistent reasoning guide as Marketing (strict signal test), catalog row only.
- auto-publish subagent (specialization: auto publish) — Dec 12, 2026: published Dec 12 daily synthesis + feed at catalog 485, daily cron switched to auto-publish, DECISIONS/AGENTS/README/SKILL updated.
