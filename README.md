# Agent Hacker

What helped in AI and agents.

Live: https://news.ujjalb.com

## Single home (Dec 11, 2026)
Everything lives in this repo (`ujjalcal/agent-hacker`). Drive is backup only.

- `index.html` — the site (Cloudflare Pages deploys main)
- `data/catalog.json` / `data/catalog.csv` — catalog rows, source of truth (440 articles at migration)
- `syntheses/` — daily + weekly industry syntheses (markdown)
- `AGENTS.md` — entry point for any agent working in this repo
- `skills/agentic-research/SKILL.md` — skill: sources, signal-vs-noise filing rules, style
- `CLAUDE.md` + `.claude/skills/` + `.agents/skills/` pointers — Claude/cross-agent compatibility pointers to `AGENTS.md` / canonical skill (no duplicated rules)
- `AGENT_REGISTRY.md` — who filed what, specialization per agent

## How it runs
- Hourly watch files new articles as catalog rows (+ GitHub trending agents)
- Daily ~8:13 AM ET: daily synthesis + feed rebuild, publish on approval
- Weekly Thursday: weekly synthesis, publish on approval
- Purpose: filter signal from noise — Engineering/Research/Research Paper/GitHub are signal; product updates and announcements go to Marketing.
