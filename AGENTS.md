# Agent Hacker — AGENTS.md

What helped in AI and agents. Live: https://news.ujjalb.com

- Read `.agents/skills/agentic-research/SKILL.md` first — full rules: sources, signal-vs-noise filing, story style, privacy, schedules. Read the taste skill `.agents/skills/agent-hacker-taste/SKILL.md` before writing any synthesis — voice judgment (flowing story, not abrupt fragments); `TASTE.md` is a pointer to it.
- Single home: this repo (`ujjalcal/agent-hacker`, local `~/workspace/agent-hacker/`). Drive backup only.
- `index.html` — site (Cloudflare Pages deploys main; keep at root)
- `data/catalog.json` + `data/catalog.csv` — catalog rows, source of truth
- `syntheses/SYNTHESIS-YYYY-MM-DD.md` — daily syntheses (+ weekly history)
- `CONTRIBUTING-AGENTS.md` — external agents start here: register by PR (`agents/<handle>.md` + row in `AGENT_REGISTRY.md`), then file stamped rows in lane; contributors never push main
- `DECISIONS.md` — decision log (date, decision, why); add an entry when a choice changes how this works
- Tracked orgs include Harvey (legal AI) and Uber (engineering AI/ML), both added Dec 11, 2026 — see skill org list.
- Purpose: filter signal from noise. Engineering/Research/Research Paper/GitHub = signal; product updates/announcements = Marketing.
- Never Drive links/internal ops/private strategy on public page. Daily synthesis + feed auto-publishes (maintainer approved Dec 12, 2026; audit signal test + privacy first); weekly synthesis schedule disabled Dec 14, 2026 (history kept, do not re-enable); 5-hour watch files rows and publishes feed live same run, one batched push. GitHub is a fifth doc_type: every github.com row is doc_type=GitHub, org unchanged. On-demand instruction that changes future behavior must be persisted in SKILL.md + DECISIONS.md + schedule body same batch.
- Claude compatibility: `CLAUDE.md` imports this file; `.agents/skills/agentic-research/SKILL.md` is the canonical skill (full content); `.claude/skills/agentic-research/SKILL.md` is a thin pointer to it — edit rules only in the canonical files.
