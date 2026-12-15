# Synthesis

Read when writing any synthesis. Before writing, read the
agent-hacker-taste skill. Model example:
`syntheses/SYNTHESIS-2026-12-14-QUANT-AGENTS.md`.

## One process, two search scopes

| | Update | Deep dive |
|---|---|---|
| Trigger | 5-hour scheduled run | Maintainer sends a link, topic or domain |
| Search | Broad: what is new across all angles | Narrow: what is new around that link or topic (web + existing catalog rows) |
| Rows | Filed every time | Filed every time |
| Test | Strict test below; may skip | No skip: always publishes |
| File | `syntheses/SYNTHESIS-YYYY-MM-DD-HHMM.md` | `syntheses/SYNTHESIS-YYYY-MM-DD-HHMM-<TOPIC>.md` |
| Meta `kind` | `Update` | `Deep dive` |
| Chips | Latest | Latest + Deep dives |

`HHMM` is the America/New_York start time of the run or request,
24-hour. `<TOPIC>` is uppercase, hyphenated, at most 4 words.

## Strict test (Updates only)

An Update is written only if all three hold:

1. At least 3 new signal rows filed since the previous Update's
   timestamp. Signal = Engineering, Research, Research Paper, GitHub,
   Opinion, Books (not Marketing).
2. A new main point. Every synthesis carries a one-sentence `point` in
   its meta line; the new point must not restate the `point` of any of
   the last 3 syntheses of any kind.
3. Every claim links to a source (inline link on the key phrase or
   number).

If it fails, the rows are filed and published, no synthesis is written,
and the run's report says nothing about a synthesis.

## Continuation: reference the previous syntheses

Syntheses are a running story, not isolated pieces (maintainer,
2026-12-15). Before writing, read the recent related syntheses (at
least the last 3, more when a thread is running) and make the
correlation explicit:

- Opening: when this piece extends, correlates with, contradicts, or
  corrects an earlier synthesis, name and link that synthesis in the
  opening bullets ("This continues <title>: …", "That piece argued X;
  the new evidence moves it to Y").
- `## See also` (last section): link each related previous synthesis
  with one line on how it connects — extends, correlates, contradicts,
  corrects. Link the synthesis file in the repo
  (`https://github.com/ujjalcal/agent-hacker/blob/main/syntheses/<file>`)
  until the site has per-synthesis URLs.
- Do not restate the earlier piece; reference it and write what changed.
- No related previous synthesis: no forced See also. The correlation
  must be real, not decorative.

## "See also" instead of a repeat (Updates only)

If the new rows mainly extend a synthesis published in the last 7 days
(same main point), do not write an Update. Instead, append a
`## See also` section to that synthesis's markdown, or add to it if it
exists, with one bullet per new row: linked title plus one line on what
it adds. This is the only allowed edit to an existing synthesis file.
`build.py` renders `## See also` as the last section.

## Deep dives always publish

1. Every claim links to a source: a new article, or an existing catalog
   row's URL.
2. New first, background labelled. Lead with what is new; older catalog
   rows are context, introduced as such ("Earlier work showed…",
   "Already in the catalog:…").
3. Build on overlap, don't restate. If an existing synthesis covers
   similar ground, link it in the opening ("This builds on <title>")
   with the correlation stated, spend the story on what is different,
   and close with `## See also` linking the related previous syntheses
   (see Continuation above).
4. Never skipped. If the search finds little new, the deep dive says so
   plainly and synthesizes from the catalog.

## Weekly review

- Every Friday at 15:13 ET. Covers Saturday 00:00 to Friday run time.
- Publishes automatically, no approval prompt.
- No new research and no new rows. Input is that week's Updates, Deep
  dives and signal rows.
- Content: what changed this week (3–5 bullets), what contradicted
  what, what is still unknown, what to watch next week. Each claim links
  to the synthesis or article it came from.
- File: `syntheses/SYNTHESIS-YYYY-MM-DD-WEEKLY.md` (Friday's date), meta
  `kind` `Weekly`.
- Thin week: if the week has no synthesis and fewer than 5 signal rows,
  skip and report "thin week".

## Meta line and labels

Every new synthesis markdown starts with:

    # <Title that states the point>
    <!-- agent-hacker {"kind": "Update|Deep dive|Weekly", "date": "Dec 15, 2026 · 5:56 AM ET", "point": "<one sentence>", "meta": "Based on N articles ..."} -->

Kicker labels on the site: `Update · <date>`, `Deep dive · <date>`,
`Weekly review · Week ending <date>`. Legacy Daily files keep their
kind and date-only names.

## Format and style (procedure, not taste)

- `# Title`, meta line, intro bullets, `## Verdict`,
  `## Contradictions`, `## Blind spots`, `## What to watch`,
  `## See also` linking related previous syntheses when a thread
  exists, filed-by line last (not rendered).
- Inline claim links on the key phrase, number, or org, in site and
  markdown. No Evidence section.
- 10–14 `==highlights==`, roughly one per bullet; short phrases only.
- Confirmed vs unconfirmed kept separate; verified numbers/dates.
- English only. Neutral public tone.
- Privacy: no maintainer's private work or strategy, in any industry.
- The maintainer's own research, experiments, results and conclusions
  never appear on the site: not quoted, not paraphrased, not unnamed,
  not as "the pattern". A synthesis states only what its linked sources
  show. If the maintainer shares private results to steer a Deep dive,
  they decide what to search for, never what the synthesis concludes.
