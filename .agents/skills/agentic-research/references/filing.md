# Filing rows

Read when filing or fixing catalog rows. `check.py` enforces the data
rules; fix what it reports. File with `scripts/add_row.py`; it cleans the
URL, rejects duplicates, validates, stamps, and inserts in order.

## Types (`doc_type`)

- **Engineering** — real mechanism, measurement, failure mode, or
  architecture an engineer can reuse.
- **Research** — blog findings, evals, safety, warnings.
- **Research Paper** — the paper itself (arXiv, OpenReview, proceedings,
  Nature/Science). Blog about a paper = Research. White papers and model
  cards excluded.
- **Marketing** — product updates, launches, GA, changelogs/releases, SDK
  launches, customer stories, roundups, marketing jargon. Even from
  engineering blogs, even big labs.
- **GitHub** — the article itself is on github.com (repo, release, PR).
  Every github.com row is `doc_type=GitHub`; org stays real.
- **Opinion** — a named scholar/practitioner/lab researcher's considered
  thesis about agentic progress, argued from reasoning/evidence. Hard
  gate: author has a track record, thesis is explicit, primary source is
  the essay/op-ed/journal opinion piece itself, commercial intent does
  not drive it. CEO vision that funnels to a product = Marketing; new
  findings/data = Research; arXiv position paper = Research Paper;
  interview/podcast only with a clear thesis; tweet/LinkedIn threads
  skipped. Org is `Others/<author>`. Slow lane: max ~2/run.
- **Books** — a book whose thesis helps understand/build/govern agents.
  Hard gate: real publisher or established author, verifiable ISBN +
  publication date, summary states thesis + who it is for + ISBN, link is
  publisher/author page (never Amazon/affiliate). Exclude framework
  how-to churn, self-published/AI-assisted slop, launch-only book
  announcements. Org is `Others/<author or publisher>`. Slow lane: sweep
  monthly, not every run; an established older book may be seeded.
- **Competitions** — a contest, challenge or prize that tests agents or
  AI systems, with a named organizer, rules and a deadline or results
  date (ARC Prize, Kaggle agent competitions, DARPA challenges,
  benchmark leaderboards run as a contest). Link the official
  competition page, or its official results report once results are
  out. `published_date` is the announcement date (or the results date
  for a results row). Skip sponsored hackathons that only promote a
  product (Marketing). Org is the real organizer when tracked,
  otherwise `Others/<organizer>`. Slow lane: max ~2/run.
- **Conferences** — an event about agents or AI research and
  engineering: a conference, a workshop, or its call for papers (a
  NeurIPS or ICML agents workshop, AI Engineer events). Link the
  official event page. `published_date` is the date the page or call
  was announced; the summary states the event dates, place and who it
  is for. A vendor's own product event (keynotes, launches) is
  Marketing. A single talk or paper from a conference keeps its own
  type (Opinion, Research, Research Paper); the Conferences row is the
  event itself. Org is the real organizer when tracked, otherwise
  `Others/<organizer>`. Slow lane: max ~2/run.

## Strict signal test

Does it teach a reusable mechanism, measurement, failure mode, or
architecture? If the main news is "shipped/launched/available/version
X/customer uses it" → Marketing. When in doubt, Marketing. Skip
secondary coverage and Others marketing-only. Opinion/Books/
Competitions/Conferences are the slow-lane exception: they file on a
named mind's argued thesis, a real contest, or a real event, and their
hard gates replace the mechanism test without waiving quality or the
signal bar for relevance to agents. A book
excerpt published as an essay may be an Opinion row and the book a Books
row; dedup by URL keeps both.

## Orgs

Do not hardcode the org list; derive it from data. Tracked orgs are the
distinct `org` values in `data/catalog.json` (the site Company dropdown).
Read the catalog first, every run; use the exact existing string.

- New org only when the maintainer asks, or repeated signal clearly
  belongs. File the rows; the org appears in the dropdown automatically.
  Log the choice in `DECISIONS.md`.
- Untracked one-offs → `Others/<name>` (the real firm/institution/lab).
- `Others/<topic>` only for an established cluster: at least 3 filed
  rows on that topic from distinct untracked sources, or maintainer
  direction. A single paper never creates a topic org, and a paper,
  benchmark or product name is never an org — use the authors'
  affiliation (`Others/<institution>`; tracked affiliation wins).
- GitHub rows use the real org when one exists, else `Others/GitHub`.
- Product/customer announcements = Marketing for every org;
  mechanism/evals/security = signal.

## Sources

Derive the source list from the catalog; do not hardcode domains.

- P1 practitioner/engineering blogs of tracked orgs first, where builders
  explain mechanism. Find them from existing rows' domains per org.
- P2 lab research blogs + paper venues (arXiv/OpenReview/proceedings).
- P3 announcements/product pages → Marketing only.
- Opinion/Books primary sources only: the author's essay venue/op-ed/
  journal; publisher/author book page. Competitions/Conferences:
  official competition/event page or official results report only.
  Reviews, retailer listings and aggregator roundups are discovery only.
- Aggregators (Hacker News etc.) are discovery only; file the primary
  source, never the aggregator thread.

## Rules

- **12-month rule:** `published_date` must be within 12 months of
  `filed_date`, Books exempt. No backfill unless the maintainer asks.
- **GitHub trending:** check https://github.com/trending?since=weekly
  each scheduled run. File only genuinely interesting/high-trending:
  roughly >1,500 stars/week or a clear agent mechanism, max ~5/run, most
  runs none. Skip awesome-lists, generic inference/UI/CRM,
  marketing-only, tracked-org repos unless major. Summary: stars/week +
  total if verified, what it does, why it matters.
- Bare link from the maintainer is steered: file it (open, verify the
  date on the page, dedup by cleaned URL, classify, summarize), then
  continue the steered pipeline — narrow research, read back, Deep dive
  always (repeat test in `references/synthesis.md`), correct, publish.
  Filing the row alone does not finish a steered link.
- **Unverifiable date:** never guess early. If the page shows no date,
  `published_date` is the first-seen date (the day we found/filed it),
  so a link sent today surfaces under Published → Today. File with
  `add_row.py --date-unverified` (sets that date, appends the first-seen
  note to the summary). No date notes in titles.
- Re-read the latest catalog before writing (concurrent agents).
- Titles state the point; never an internal angle label ("Legal
  Angle:", "Industry:").
- Summary: 3–4 lines, numbers kept. What happened, the
  number/mechanism, why it matters.
- Report where the row surfaces: top by published date, or Sort →
  Recently added if older. Verify it is actually on page 1 of that view;
  "live" alone is not surfacing.

## Examples

- Good Engineering: Google, "Eval Is the Spec: Fixed Domain Checks Cut
  Verdict Flips 7 to 1, Pass 21% to 72%" — a measured mechanism with
  numbers an engineer can reuse.
- Borderline, resolved as Marketing: "Scaling Git to 40 Million Repos:
  Artifacts GA" — the main news is a GA launch, however interesting the
  scale; a launch is Marketing even on an engineering blog.
- Research Paper with affiliation org: `Others/Emory University`,
  "Skill Attribution: Which Skill Chunks Help or Hurt the Agent?" — the
  paper itself, org from the authors' affiliation, not the topic.
