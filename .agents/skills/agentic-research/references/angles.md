# Angles

Read during a scheduled run's research. Every run researches through
seven angles (Opinion/Books/Competitions/Conferences and
neuro-symbolic are slow). The run's
report to the maintainer names the angle that carried the window; the
synthesis mentions an industry only in plain reader words, and only
when it matters — never as a run note in the meta line (spec #57/#60).

- **Company** — what tracked orgs shipped, measured, or broke (orgs
  derived from the catalog; see `filing.md`).
- **Engineering** — mechanism, architecture, failure modes an engineer
  can reuse.
- **Research** — findings, evals, papers; what is now known that was not.
- **GitHub** — trending repos and code where the work shows up first.
- **Opinion/Books/Competitions/Conferences** — what named
  scholars/practitioners argue, the books that carry a thesis, contests
  that test agents, and events where the field gathers. Checked,
  usually thin, never padded: Opinion, Competitions and Conferences
  max ~2 each/run only when material; Books swept monthly or when none
  filed in 30 days, not hunted every run. Definitions and gates in
  `filing.md`.
- **Neuro-symbolic** — where the neural model and the symbolic layer
  (rules, decision tables, solvers, planners, proof checkers) meet:
  who proposes, who decides, who checks, and what is measured when
  they disagree. Slow angle: checked when material, never padded;
  rows keep real type/org (`Others/Neurosymbolic` is the established
  cluster for untracked work). Vendor "hybrid AI" claims without a
  mechanism or measurement are Marketing or skipped.
  UORF watch: UORF (Unified Open Rule Format) was pre-release at
  2026-11-16, being prepared as an AWS open-source project. Each run,
  check whether its repository/spec has shipped; if it has, file it
  and update the Two Clocks Deep dive's Since-published (effective
  dates/transitions, translator fidelity). Silent otherwise.
- **Industry** — how a real sector is using agents, not how labs sell
  to it. Rotate one industry per run so coverage grows instead of
  repeating the home sectors: finance (quant, mortgage, insurance,
  banking), healthcare, legal, then keep growing — retail/commerce,
  manufacturing, energy, government, education, media, logistics, real
  estate, cybersecurity operations. A new industry enters the rotation
  when signal appears; log it in `DECISIONS.md`.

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

## Beyond-workflow angle (2026-12-16)
Every run also checks for goal-driven, beyond-BPM agent architectures:
planning, dynamic task decomposition, replanning, agent-initiated work,
long-horizon goal pursuit. Editorial lens lives in the taste skill.
LLM-inside-BPM/workflow material files only when its mechanism or
measurement is genuinely new; otherwise Marketing or skip (strict test,
`filing.md`). Incumbent workflow defenses are counter-evidence, filed
when they carry real measurement, never padded as the story.
