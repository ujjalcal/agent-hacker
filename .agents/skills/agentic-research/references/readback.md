# Read back and correct (stages 3 and 5)

Read at stage 3 (read back) and stage 5 (correct). Syntheses are a
running story: each cycle checks whether earlier pieces still hold
against what was just filed.

## Stage 3: read back

Read earlier syntheses against the new rows (Weekly: against the whole
week's rows and syntheses):

- Looking back is mandatory, linking is earned. Which to read: every
  synthesis from the last 14 days, plus any older one that shares the
  topic — search `syntheses/` and the catalog by keyword before
  deciding none applies. Most pieces here are related somehow; check.
  But if it is not related, it is not related: never force a
  connection to fill `builds_on`.
- For each related earlier synthesis, name the outcome:
  - **confirms** — new evidence supports a stated claim;
  - **extends** — new evidence continues the thread;
  - **contradicts** — new evidence says a stated claim no longer holds;
  - **corrects** — the earlier synthesis itself was wrong (a wrong
    number, a wrong attribution).
- Only "contradicts" and "corrects" need a new source that says so.
  A connection without such a source is "extends" or "confirms", never
  dressed up as a reversal.
- Output is the thread note (not committed):

      builds_on: [<synthesis id>, ...]
      corrections:
      - synthesis: <id>
        outcome: confirms | extends | contradicts | corrects
        claim: <the stated claim>
        source: <new article URL>
        change: <what changed, one line>

  A synthesis id is its file name without `SYNTHESIS-` and `.md`,
  lowercased (e.g. `2026-12-15-1048-rules-infrastructure`); its
  permalink is `https://news.ujjalb.com/#s/<id>`.
- `builds_on` lists only earlier syntheses with a genuine extends /
  confirms / contradicts / corrects relation. It is required in the
  new synthesis's meta line; an empty list is correct when nothing is
  genuinely related (a Deep dive or Weekly with an empty list notes
  why in the thread note — "looked back, nothing related" is a valid
  reason, a forced link is not).

## Stage 5: correct

`## Since published` is the only section ever added to a published
synthesis, and the only edit the agent makes to one on its own
initiative. Its body text above stays as published. One dated bullet
per item, newest last, rendered last:

- `Dec 15: Continued in [title](#s/<id>).`
- `Dec 16: Confirmed by [source](url): <one line>.`
- `Dec 16: Contradicted by [source](url): <the claim> no longer holds because <one line>.`
- `Dec 16: Corrected: <the claim> → <the fix> ([source](url)).` For
  the synthesis's own errors (a wrong number, a wrong attribution).
- `Dec 16: Revised at the editor's request: <what changed, one line>.`
  Only when the maintainer asked for a body revision (spec #61): the
  agent never rewrites a published synthesis on its own initiative —
  new material goes into Since published bullets, or a new synthesis
  if it changes the point. A maintainer-requested revision revises
  the body and records itself with this dated bullet.

Rules:

- Add a "Continued in" bullet to every synthesis in the new piece's
  `builds_on`, so the thread reads both ways: backward links in the
  new piece's opening and `builds_on`, forward links here.
- Add Confirmed / Contradicted / Corrected bullets for every such
  outcome in the thread note, each with its new source linked.
- Stage 5 runs even when stage 4 writes nothing: a correction found by
  a scheduled run that fails the Update strict test is still published.
- Never rewrite, re-date or silently fix a published synthesis's body
  on the agent's own initiative. The dated bullet is the record;
  maintainer-requested revisions carry the Revised bullet above.
