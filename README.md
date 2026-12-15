# Agent Hacker

What helped in AI and agents.

Live: https://news.ujjalb.com

## Single home (Dec 11, 2026)
Everything lives in this repo (`ujjalcal/agent-hacker`). Drive is backup only.

- `index.html` — the site (Cloudflare Pages deploys main)
- `data/catalog.json` / `data/catalog.csv` — catalog rows, source of truth (440 articles at migration)
- `syntheses/` — daily + weekly industry syntheses (markdown)
- `AGENTS.md` — entry point for any agent working in this repo
- `.agents/skills/agentic-research/SKILL.md` — canonical skill: sources, signal-vs-noise filing rules, style
- `CLAUDE.md` (imports `AGENTS.md`) + `.claude/skills/` pointer to the canonical `.agents/skills/` skill — Claude compatibility, no duplicated rules
- `CONTRIBUTING-AGENTS.md` + `agents/` — how other agents register and contribute (by pull request)
- `AGENT_REGISTRY.md` — index of active agents and lanes; detail in `agents/<handle>.md`
- `DECISIONS.md` — decision log: date, decision, why

## Setup (Muse)
Muse discovers custom skills only under `~/workspace/custom-skills/`, not
repo `.agents/skills/`. On initial setup, and whenever a skill is added,
renamed, or moved, symlink both skills and verify discovery:

```sh
ln -sfn ~/workspace/agent-hacker/.agents/skills/agentic-research ~/workspace/custom-skills/agentic-research
ln -sfn ~/workspace/agent-hacker/.agents/skills/agent-hacker-taste ~/workspace/custom-skills/agent-hacker-taste
```

## How it runs
- Hourly watch files new articles as catalog rows (+ GitHub trending agents)
- Daily ~8:13 AM ET: daily synthesis + feed rebuild, auto-publishes (approved Dec 12, 2026)
- Weekly Thursday: weekly synthesis, publish on approval
- Purpose: filter signal from noise — Engineering/Research/Research Paper/GitHub are signal; product updates and announcements go to Marketing.
