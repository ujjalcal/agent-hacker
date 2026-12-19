# Synthesis

Read when writing any synthesis. Before writing, read the
agent-hacker-taste skill. Model example:
`syntheses/SYNTHESIS-2026-12-14-QUANT-AGENTS.md`.

## Three modes (maintainer taxonomy, 2026-12-16)

This section is the one home for the mode taxonomy. Other files point
here; they do not restate it.

- **Deep dive is topic-specific.** Steered only: the maintainer sends a
  link, topic or domain, and the piece goes deep on that one topic. It
  is never a general latest sweep, and a scheduled run never invents
  one.
- **General search is broader, every cycle, latest.** The 5-hour cycle
  sweeps the latest in agentic overall (`references/angles.md` is the
  calibration home), files rows, and writes an Update only if the
  strict test passes. No topic capture: a prior Deep dive's thread
  does not set the cycle's agenda — it is read back like any earlier
  piece, nothing more.
- **Weekly is overall general plus deep dive.** Friday's Weekly covers
  the whole week generally and treats the week's strongest topic(s)
  in depth, linking that week's Deep dives. `## What held up` is
  retained (see Weekly review below).

| | Update (general search) | Deep dive (topic-specific) | Weekly (general + deep dive) |
|---|---|---|---|
| Trigger | 5-hour scheduled cycle | Maintainer sends a link, topic or domain | Friday 15:13 ET |
| Search | Broad: latest across all angles, every cycle | Narrow: depth on that one topic (web + existing catalog rows) | None new: the week's rows, Updates and Deep dives |
| Rows | Filed every time | Filed every time | No new rows |
| Test | Strict test below; may skip | Repeat test below; otherwise always publishes | Thin-week test below |
| File | `syntheses/SYNTHESIS-YYYY-MM-DD-HHMM.md` | `syntheses/SYNTHESIS-YYYY-MM-DD-HHMM-<TOPIC>.md` | `syntheses/SYNTHESIS-YYYY-MM-DD-WEEKLY.md` |
| Meta `kind` | `Update` | `Deep dive` | `Weekly` |
| Chips | Latest + Updates | Latest + Deep dives | Latest + Weekly |

`HHMM` is the America/New_York start time of the run or request,
24-hour. `<TOPIC>` is uppercase, hyphenated, at most 4 words.

## Strict test (Updates only)

An Update is written only if all three hold:

1. At least 3 new signal rows filed since the previous Update's
   timestamp. Signal = Engineering, Research, Research Paper, GitHub,
   Opinion, Books, Competitions, Conferences (not Marketing).
2. A new main point. Every synthesis carries a one-sentence `point` in
   its meta line; the new point must not restate the `point` of any of
   the last 3 syntheses of any kind.
3. Every claim links to a source (inline link on the key phrase or
   number).

If it fails, the rows are filed and published, no synthesis is written,
and the run's report says nothing about a synthesis.

## Builds on: opening links, not a closing list

Syntheses are a running story, not isolated pieces. Stage 3 (read
back, `references/readback.md`) decides the thread; writing carries it:

- Open with "This builds on [title](#s/<id>)" for every id in
  `builds_on`, stating the connection: what this piece extends,
  confirms, contradicts, or corrects. A synthesis id is its file name
  without `SYNTHESIS-` and `.md`, lowercased; `#s/<id>` is its
  permalink on the site.
- Builds-on opening stays short. One predecessor per bullet: linked
  title plus one correlation clause. Never stack every `builds_on`
  title, their summaries, and this piece's thesis into one opening
  bullet — the thesis gets its own line after the thread is named.
- Article links are evidence only and never carry a synthesis title.
- No closing See also list: it repeats the opening. Forward links
  live on the earlier synthesis as dated `## Since published`
  bullets (stage 5).
- Do not restate the earlier piece; reference it and write what changed.
- No related previous synthesis: `builds_on` is empty (Updates) or
  the thread note says why (Deep dive / Weekly). Looking back is
  mandatory; linking is earned — only a genuine extends / confirms /
  contradicts / corrects relation is linked, never a forced one.
  Empty `builds_on` is correct when unrelated.

## Correlation is not causation

A connection across syntheses or articles is written as a connection
("builds on", "points the same way", "appears alongside"). A causal
claim ("led to", "caused", "because of") needs a linked source that
tested the cause, such as a with-and-without comparison. Otherwise
the claim is reworded or labelled as a pattern, not a cause.

## Deep dives always publish

1. Every claim links to a source: a new article, or an existing catalog
   row's URL. Every article a claim rests on is filed as a catalog row
   (spec #59); background links that are not articles (docs, product
   pages, government notices) may stay unfiled only on the
   `BACKGROUND_LINKS` allowlist in `check.py`, with a reason. The
   checker errors on any other unfiled external link, in every
   synthesis.
2. New first, background labelled. Lead with what is new; older catalog
   rows are context, introduced as such ("Earlier work showed…",
   "Already in the catalog:…").
3. Build on overlap, don't restate. Open with "This builds on
   [title](#s/<id>)" for every id in `builds_on` (see Builds on
   above) and spend the story on what is different.
4. Repeat test. If a synthesis on the same topic was published in the
   last 24 hours, the new material joins it as dated
   `## Since published` bullets (`Confirmed by`, `Contradicted by`,
   `Corrected:`) and no new synthesis is written, unless its `point`
   differs from that piece's (the same test as Updates, rule 2). A
   steered request still files its rows and still gets a reply naming
   what was added.
5. Otherwise never skipped. If the search finds little new, the deep
   dive says so plainly and synthesizes from the catalog.
6. At most 1,500 words (spec #62; `check.py` enforces on new Deep
   dives). Existing pieces are not cut.
7. Proposals (spec #62): a proposal the maintainer asks for — an
   architecture, a workflow, how to build something — is published as
   a Deep dive, labelled as a proposal: the `point` starts with
   `Proposal:` and the body opens by saying which parts are observed
   in sources and which are composed by the article. Built only from
   public sources, each filed as a row. Nothing from the maintainer's
   private research or internal work, not even paraphrased or unnamed
   (the private-research rule applies in full). No new kind or chip.

## Weekly review

- Every Friday at 15:13 ET. Covers Saturday 00:00 to Friday run time.
- Publishes automatically, no approval prompt.
- No new research and no new rows. Input is that week's Updates, Deep
  dives and signal rows.
- Two components, both required: (1) overall general — what changed
  this week across agentic overall (3–5 bullets), what contradicted
  what, what is still unknown, what to watch next week; (2) deep
  dive — the week's strongest topic(s) treated in depth, linking
  that week's Deep dives (`#s/<id>`) and going beyond their summaries:
  what the topic now means, what remains contested. If the week had
  no Deep dive, the strongest topic in the week's rows gets the
  in-depth treatment instead; say so plainly. Each claim links to the
  synthesis or article it came from.
- Before writing, search the whole `syntheses/` folder, not only the
  week, for earlier pieces on the week's themes (shared article
  links, same subject). Where one connects, link it in the Weekly's
  text with `#s/<id>`; re-read both pieces and use only connections
  that hold, worded as a connection, not a cause. Plain text only:
  no new note types, no script, no backfill.
- `## What held up`: claims that new evidence confirmed, contradicted
  or corrected, each linked to the `Since published` bullet on that
  synthesis (`[title](#s/<id>)`); say what the week confirmed or
  contradicted in earlier pieces it connects to.
- File: `syntheses/SYNTHESIS-YYYY-MM-DD-WEEKLY.md` (Friday's date), meta
  `kind` `Weekly`.
- Thin week: if the week has no synthesis and fewer than 5 signal rows,
  skip and report "thin week".

## Meta line and labels

Every new synthesis markdown starts with:

    # <Title that states the point>
    <!-- agent-hacker {"kind": "Update|Deep dive|Weekly", "date": "Dec 15, 2026 · 5:56 AM ET", "point": "<one sentence>", "meta": "Based on N items ...", "builds_on": ["<synthesis id>", ...]} -->

`builds_on` is required on new syntheses (empty list allowed for
Updates; a Deep dive or Weekly with an empty list needs a reason in
the thread note). Legacy files are exempt.

`meta` is reader-facing and count-exact. Update/Deep dive: "Based on
N items" plus an optional plain topic phrase, where N is the number
of catalog rows linked in the body (Since-published tail excluded) —
exactly what the build-linked `/news?s=<slug>` view shows.
Weekly/Daily: "Based on N cited items · P filed that week" (Daily:
"P signal items filed that day", or "P filed in that period" when
the piece spans more than a day) plus the period's date range and
organization/paper counts; N is the cited count as above, P is the
period count stored explicitly in the meta at writing time (the
catalog is cleaned over time, so P is never re-derived later).
`check.py` errors when N drifts from the linked-row count, when a
Weekly/Daily meta omits either count, or when P < N. Never run
notes — no rotation, angle, lane, thin, folded in, or run wording;
`check.py` errors on those too. If an angle is worth showing, the
body says it in a reader's words.

Kicker labels on the site: `Update · <date>`, `Deep dive · <date>`,
`Weekly review · Week ending <date>`. Legacy Daily files keep their
kind and date-only names.

## Format and style (procedure, not taste)

- `# Title`, meta line, intro (plain-first opening; builds-on links
  as short bullets), `## Verdict`, `## Contradictions`,
  `## Blind spots`, `## What to watch`, filed-by line last
  (not rendered).
  `## Since published` is added later by stage 5 and renders last.
- Headlines are 2–6 simple words, prefer 3–5. The words say what
  the article is about, in plain spoken language. No clever phrase,
  metaphor, personification, abstract noun stack, or two-sentence
  punchline. A stranger must know the topic in five seconds. The
  point sentence in metadata and the opening carry the argument;
  the headline only names the subject. `check.py` enforces 2–6
  words and no sentence punctuation except a final question mark.
  Never an internal angle label ("Legal Angle:", "Industry:").
- Inline claim links on the key phrase, number, or org, in site and
  markdown. No Evidence section.
- Mixed format: bullets for scan points (lists, numbers, comparisons,
  caveats, builds-on links); paragraphs for story, explanation, and
  verdict flow. A piece that is all bullets reads like notes; a piece
  that is all paragraphs cannot be scanned.
- Length limits: a bullet at most 45 words, a paragraph at most 70
  words. Count words with links and `==` highlight marks stripped;
  `check.py` enforces both on new syntheses. One idea per bullet,
  one movement of thought per paragraph. Split compound units: a
  claim, its number, its caveat, and its meaning are separate
  bullets or paragraphs when together they form a wall.
- 14–18 `==highlights==` in a Deep dive (10–14 Update): scanning
  anchors, roughly one per paragraph/bullet cluster, every section;
  short phrases only, never whole sentences; mixed format must not
  reduce the count. If a bullet carries a number, a contrast, or
  the point of its section and nothing is highlighted, highlight
  the shortest phrase that carries it.
- Voice judgment lives in the agent-hacker-taste skill. Plain lines
  in the markdown render as paragraphs, `- ` lines as bullets.
- Confirmed vs unconfirmed kept separate; verified numbers/dates.
- English only. Neutral public tone.
- Privacy: no maintainer's private work or strategy, in any industry.
- The maintainer's own research, experiments, results and conclusions
  never appear on the site: not quoted, not paraphrased, not unnamed,
  not as "the pattern". A synthesis states only what its linked sources
  show. If the maintainer shares private results to steer a Deep dive,
  they decide what to search for, never what the synthesis concludes.

Sequence diagrams: when a Deep dive's point is how parts fit in a
workflow, a small ```mermaid sequenceDiagram fence (rendered to inline
SVG at build time, see references/site.md) may carry the sequence.
Diagram labels stay short; evidence tags and references stay in the
step-by-step text. One diagram per loop/clock, not decoration.
Proper sequence form and the self-render check: references/site.md.
