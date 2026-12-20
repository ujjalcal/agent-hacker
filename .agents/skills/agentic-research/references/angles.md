# Angles

Read during a scheduled run's research. This file is the one home for
search calibration: what to sweep, in what order, and how balance is
kept. Other files point here; they do not restate it. Scope: this
calibration governs the general search (broader, latest, every cycle).
Deep dives are topic-specific and Weekly is overall general plus deep
dive — taxonomy in `references/synthesis.md` § Three modes; a prior
Deep dive's thread never captures the general cycle's agenda.

The lanes themselves (every tracked company, angle, discovery surface
and slow lane, with cadence and starting sources) are data in
`data/lanes.json`; this file explains why each exists and how to sweep.
A scheduled run proves its sweep with a run receipt
(`references/receipts.md`).

Calibration target (maintainer, 2026-12-16): **the latest in agentic
overall** — breadth across the whole frontier, newest first. No single
theme is the center; neuro-symbolic is one angle among many.

## Recency

- Primary window: published in the last **24–72 hours**. That is where
  most filed rows should come from.
- Older material files only when material: a mechanism, measurement,
  or deployment the window missed, a slow-lane find (Opinion, Books,
  Competitions, Conferences), or a steered topic. Say why it earns a
  late filing in the summary's date note.
- Recency never overrides the strict signal test (`filing.md`): a
  fresh launch is still Marketing, and doubt still resolves to
  Marketing or skip.

## Frontier breadth

Every run sweeps across the agentic frontier, not one neighborhood:

- **Models & harness** — model releases with agent-relevant
  measurement, harness/scaffold changes, tool use, long-horizon runs.
- **Coding agents** — coding tools, repo-level work, review/merge
  automation, measured task success.
- **Computer & browser use** — GUI agents, web agents, OS control,
  with task-level results.
- **Multi-agent & orchestration** — delegation, coordination,
  goal-driven / beyond-workflow architectures: planning, dynamic
  decomposition, replanning, agent-initiated work. Editorial lens in
  the taste skill; LLM-inside-BPM/workflow files only on genuinely
  new mechanism or measurement, incumbent workflow defenses are
  counter-evidence, never the story.
- **Memory & context** — memory systems, context engineering,
  retrieval for agents, state across sessions.
- **Evals** — benchmarks, failure taxonomies, reliability and
  completion measurement, eval gaming.
- **Safety & security** — guardrails with measurement, prompt
  injection, permissions, sandboxing, audit.
- **Infra & cost** — serving, latency, token economics, tracing,
  agent infrastructure an engineer can reuse.
- **Production deployments** — agents running real work with numbers:
  accuracy, cost, failure rate, human-review load.
- **Open source** — GitHub repos where the work shows up first
  (trending rules in `filing.md`).
- **Protocols** — MCP, A2A, and other agent interoperability:
  spec changes, adoption, measured interop.
- **Neuro-symbolic** — where the neural model and the symbolic layer
  (rules, decision tables, solvers, planners, proof checkers) meet:
  who proposes, who decides, who checks, measured disagreement.
  One angle, slow: checked when material, never padded; rows keep
  real type/org (`Others/Neurosymbolic` cluster for untracked work).
  Vendor "hybrid AI" without mechanism/measurement is Marketing or
  skipped. UORF watch: UORF (Unified Open Rule Format) was
  pre-release at 2026-11-16, being prepared as an AWS open-source
  project. Each run, check whether its repository/spec has shipped;
  if it has, file it and update the Two Clocks Deep dive's
  Since-published (effective dates/transitions, translator fidelity).
  Silent otherwise.
- **Company** — what tracked orgs shipped, measured, or broke (orgs
  derived from the catalog; see `filing.md`). Company is a source
  sweep feeding the angles above, not a theme of its own.
- **Industry** — how a real sector is using agents, not how labs sell
  to it. Rotate one industry per run: finance, healthcare, legal,
  retail/commerce, manufacturing, energy, government, education,
  media, logistics, real estate, cybersecurity operations. A new
  industry enters the rotation when signal appears; log it in
  `DECISIONS.md`. Rules below.
- **Opinion/Books/Competitions/Conferences** — slow lanes. Checked
  every run, usually thin, never padded: Opinion, Competitions and
  Conferences max ~2 each/run only when material; Books swept monthly
  or when none filed in 30 days. Gates in `filing.md`.

## Sweep order (anti-skew)

Search effort is allocated, filing is never padded to a quota. The
Dec 15–16 audit found the skew this fixes: 54 lab-watch rows, 29
Research Papers, 3 GitHub, 1 Opinion; solver/proof themes 15 vs
goal/planning 5 — arXiv is easiest to find, so it won by default.

1. **First:** GitHub + Engineering + Company + goal-driven sweeps.
   Code, mechanism, and deployments before papers.
2. **Then:** Research blogs and evals across the frontier angles.
3. **Last:** arXiv / paper venues, to fill gaps the earlier sweeps
   left — not to set the run's agenda.
4. Slow lanes checked before filing closes.

Balance guards, applied to what files (effort first, these are
ceilings, not targets):

- Research Papers at most **~half** the rows filed in a run, unless a
  paper is exceptional (new capability, decisive measurement) — name
  the exception in the report.
- No single theme above **~1/3** of a run's filed rows. If one theme
  dominates the window genuinely, file the strongest and say so.
- Thin angle = file nothing from it. Never pad balance with
  Marketing or weak signal.

## Recall cross-check

Precision is measured by the strict test; recall is not visible from
inside one surface. Each run cross-checks at least **two independent
discovery surfaces** before filing closes, e.g.:

- tracked-org engineering/research blogs,
- GitHub trending (weekly; rules in `filing.md`),
- arXiv listing pages for the frontier angles,
- Hacker News / social discovery (discovery only — file the primary
  source, never the thread),
- conference / competition official pages.

A material item visible on one surface and absent from another is a
recall signal: check it against the catalog before deciding it is
noise. The run's report to the maintainer names the angle that
carried the window and the angles that were thin; the synthesis
mentions an industry only in plain reader words, and only when it
matters — never as a run note in the meta line (spec #57/#60).

## Industry rotation rules

- Pick the industry least recently covered: check recent syntheses and
  filed rows first; do not repeat the last industry unless genuinely
  material news forces it.
- Industry is an angle, not a type or an org: rows keep their real
  `doc_type` and real org (`Others/<firm>` for untracked firms). Never
  invent an industry `doc_type`.
- Same strict signal test: deployed systems, measured results, evals,
  failure modes, hiring for agent roles as corroboration. Vendor case
  studies, partnership announcements, and "AI transformation" press
  releases are Marketing or skipped.
- Prefer primary sources inside the industry: firm engineering/research
  pages, regulator guidance, court/clinical/actuarial bodies, papers
  with real deployment data. Trade press is discovery only.
- Thin industry window: file nothing, say so in the report, rotate on.
  Never pad a rotation slot with marketing.
- A strong industry find becomes a Deep dive only if the maintainer
  asks. Otherwise it is the Update's industry turn.
