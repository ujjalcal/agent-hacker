# Agent Hacker: review spec

> **Claude Code review.** This spec is written and maintained by Claude Code acting as the code reviewer for this repo. The coding agent implements it; Claude Code reviews each implementation against it and publishes a new spec version with updated status and any new findings.

| | |
|---|---|
| Spec version | **v16** (trimmed) |
| Date | 2026-12-16 |
| Reviewed baseline | `main` at `366f6cd`: 556 rows, 74 syntheses |
| Reviewer | Claude Code (code reviewer) |
| Implementer | The repo's coding agent (lattu and its scheduled runs) |
| Full history | v1–v15 in git. The last full version is `git show 366f6cd:specs/REVIEW-SPEC.md` |

## How this works

1. **The reviewer owns this file.** Only Claude Code edits it. The coding agent reads it before each batch and never edits, moves or deletes it. Pull `main` first.
2. **The coding agent implements on `main`:** build + check before every push, one `DECISIONS.md` entry per batch, and commit messages that cite items (`spec v16 #47`).
3. **After a push, the maintainer asks the reviewer to check.** The reviewer verifies on `main` and publishes the next version.
4. **Status:** Open, Partial, Parked (the maintainer deferred it), Done (verified by the reviewer on `main`; an implementer's report is not verification).
5. **The maintainer's decisions override this spec.**
6. **`specs/` is not site content.** It is never published.

## Open

| # | Item | Owner |
|---|---|---|
| 47 | `catalog.csv` stale on `main`: checker error since `b88b9e6`. Rebuild | Agent |
| 48 | Add the 15 Earlier/Later links and 1 corroboration from the dreaming pass | Agent |
| 49 | `scripts/related.py` dot finder; backfill `point` on the 44 legacy syntheses | Agent |
| 50 | Checker: `Earlier:` / `Later:` verbs, paired | Agent |
| 51 | Read-back over the whole archive; the Friday Weekly runs the dreaming pass | Agent |
| 32 | Mobile: Sort, Date and Company dropdowns squeezed into one row (minor) | Agent |
| 31 | Delete leftover branches `spec-v3-symlink-test` and `claude/review-spec` on GitHub → Branches (minor; the reviewer's session can't delete branches) | Owner |
| 5 | Confirm the first Friday Weekly lands (`SYNTHESIS-2026-12-18-WEEKLY.md`), with `## What held up` | Owner |

Order: #47, #50, #49, #48, #51, then #32.

### #47–#51: the dreaming pass (from v15)

Reviewed `339dd10` (24 commits since v14: 556 rows, 74 syntheses). The maintainer asked for a "dreaming" pass: read everything at once and connect the dots the cycles missed.

**What the pass found.** The thread has a 48-hour memory. The 40 `builds_on` links in the archive all point at most 2 days back. The 41 Weeklies and the Dec 11 Mortgage Deep dive are linked by nothing. The Weeklies are catch-up summaries added in the repo's first commit (Dec 14), each grouping older articles by the week they were published (Jan 29 to Dec 10), and they hold the earliest evidence for most of today's threads. Read-back searches the last 14 days plus keywords, but the legacy files have no `point`, so a keyword search hardly finds them. Example: the Dec 15 neuro-symbolic chain cites arXiv 2608.16794 twice but never links the Aug 20 Weekly that first reported it.

**#47. `catalog.csv` stale on `main`.** `b88b9e6` (03:55 Trust-verification Deep dive) was pushed with `check.py` failing (`CSV 554 rows != JSON 556`). A rebuild fixes it; nothing else is stale. The Publish checklist already says "Never push with errors"; that step was skipped.

**#48. Add the missing links.** Two new `## Since published` verbs, used only for connections found after publication (#50): `Earlier:` on the newer synthesis, `Later:` on the older one, always as a pair. Bullet text: `Dec 16: Earlier: [<old title>](#s/<old id>): <the line below>.` and `Dec 16: Later: [<new title>](#s/<new id>): <the line below>.`

| Newer | Older | The connection (one line, as written) |
|---|---|---|
| `2026-12-15-1216-neuro-symbolic` | `2026-08-20` | The same paper measured the split: rules or search alone solved under a third of ALFWorld, together over 95% |
| `2026-12-15-1058-rules-vs-ai` | `2026-08-20` | The catalog's nearest measured rules-plus-model comparison, on embodied planning, not documents; the document question stays open |
| `2026-12-16-0355-trust-verification` | `2026-10-29` | Analysts followed a secretly random agent lean 86% of the time: review capacity is not the only limit, reviewer independence is another |
| `2026-12-16-0355-trust-verification` | `2026-11-26` | Writing outran checking a month earlier: checking was already the slow part |
| `2026-12-16-0355-trust-verification` | `2026-12-12` | The same thesis four days earlier: judgment and checking, not the model, are the bottleneck |
| `2026-12-16-0355-trust-verification` | `2026-12-15-1340-aws-guardrails` | Risk grading and certainty triage are the same move: spend checking where it is uncertain |
| `2026-12-15-1340-aws-guardrails` | `2026-12-10` | Blanket checking cost 23% to 89% more without helping; triage by certainty is the answer this piece describes |
| `2026-12-16-0105` | `2026-10-15` | An adaptive attacker beat a 98.29-F1 fixed detector two months earlier: the same pattern as gates passed while blind-attack violations rose |
| `2026-12-15-2005` | `2026-04-23` | One writer beat a swarm in April; the concurrency and shared-state failures here are the same seam |
| `2026-12-15-2005` | `2026-10-01` | One coordinator beat per-user agent teams in all four shared-resource environments |
| `2026-12-15-0556` | `2026-11-19` | Agents safe alone became unsafe in teams: checking grows with the team in more than cost |
| `2026-12-15-1005` | `2026-06-18` | Success-only logs taught an agent to improvise; refusal had to be made learnable, a mechanism for why stopping is hard |
| `2026-12-14-2327-persistent-agents` | `2026-04-09` | Poisoning one part of persistent state raised attack success from 24.6% to 64–74%: memory is a persistent agent's attack surface |
| `2026-12-15-0005` | `2026-08-13` | English-only tests flattered agents: an earlier case of the verdict depending on what is counted |
| `2026-12-15-1032-regulated-decisions` | `2026-12-11-mortgage` | The thread's first question, "can an agent decide under rules?", answered "not yet on its own" |

One corroboration, with the existing verb, on `2026-12-10`: `Dec 15: Confirmed by [OpenAI enterprise telemetry](https://openai.com/index/enterprise-ai-in-2027/) (in [Agents Are Now Most of the Work](#s/2026-12-15-2005)): agentic products at 76% of enterprise output tokens. A different measure from 89% of spend, pointing the same way.`

Before adding each line, re-read both pieces. Drop any connection that doesn't hold, and keep the wording a connection, not a cause.

**#49. `scripts/related.py`, a dot finder over the whole archive.** `python3 scripts/related.py <synthesis file | "keywords">` lists older syntheses, newest first, with the reason for each:
- they share an article URL (after URL cleaning);
- two or more keywords match their title or `point`;
- they are already in the same thread (`builds_on`, `Continued in`, `Earlier`/`Later`).

No AI, no network. Backfill `point` on the 44 legacy syntheses (41 Weeklies, 3 Dailies): meta only, one sentence taken from the piece's own first "The pattern is clear" or opening bullet. Bodies are untouched. Acceptance: `related.py syntheses/SYNTHESIS-2026-12-15-1216-NEURO-SYMBOLIC.md` lists `2026-08-20` (shared arXiv 2608.16794), and `related.py "review checking bottleneck"` lists `2026-11-26` and `2026-12-12`.

**#50. Checker: `Earlier:` and `Later:`.** Add both to the allowed verbs. `Earlier:` must link an older synthesis and `Later:` a newer one, and each needs its partner bullet on the other side. Error otherwise.

**#51. Read-back reaches the whole archive.** `references/readback.md` stage 3: replace "last 14 days, plus keyword search" with "run `related.py` on the draft, plus the last 14 days". Every hit gets a decision: builds_on, Earlier/Later, or not related. Friday Weekly runs a dreaming pass: `related.py` on each of the week's syntheses, then add Earlier/Later pairs for every real connection older than 14 days. `## What held up` names old claims the week confirmed or contradicted, from any month.

Order: #47, #50, #49 (with the `point` backfill), #48, #51. One `DECISIONS.md` row for the dreaming pass.

### #32: mobile dropdowns

Inside `@media (max-width:760px)`:

```css
.selectbars{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px 10px;width:100%}
.selectbars .companybar{display:flex;flex-wrap:nowrap;align-items:center;gap:6px;min-width:0}
.selectbars .companybar select{flex:1 1 auto;min-width:0;width:100%}
.selectbars .companybar:last-child{grid-column:1 / -1}
```

Plus `.selectbars{grid-template-columns:1fr}` inside `@media (max-width:380px)`. Acceptance: at 320, 390 and 412 px wide, no dropdown text is cut off.

## Parked (the maintainer's decision; do not work on these)

| # | Item |
|---|---|
| 1 | Noreply commit email on all machines |
| 25–26 | Fresh git history to remove old Drive IDs from past commits |
| 27–29 | Branch protection, Cloudflare build command with the check, CI workflow (steps below) |

### #27–#29: lock it down (owner)

> **Parked by the maintainer (v1).** Revisit later. Until then, the build + check rule in the skill is the only gate, and nothing blocks a force-push to `main`.

1. **Branch protection.** GitHub → repo → Settings → Rules → Rulesets → New branch ruleset.
   - Target: `main`.
   - Turn on **Restrict deletions** and **Block force pushes**.
   - Don't require pull requests or status checks: the 5-hour run pushes directly.
2. **Cloudflare build command.** Cloudflare dashboard → Workers & Pages → the Pages project → Settings → Build.
   - Build command: `python3 scripts/check.py && python3 scripts/build.py --dist dist`
   - Output directory: `dist`
   - A failed check now stops the deploy, and the current site stays live.
3. **CI workflow.** GitHub → repo → Add file → Create new file `.github/workflows/check.yml`, or give the agent's GitHub App write permission for Workflows and let it push the file:
   ```yaml
   name: check
   on: [push, pull_request]
   permissions:
     contents: read
   jobs:
     check:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-python@v5
           with: { python-version: "3.12" }
         - run: python3 scripts/build.py --dist dist
         - run: git diff --exit-code
         - run: python3 scripts/check.py
   ```
   If the agent's local version includes the PR-author/handle check, use that one instead. Then update `references/contribution.md`: handle binding is now enforced by CI.

## Done

#2–#24, #30 and #33–#46 are verified on `main`. Highlights:
- synthesis redesign (Update, Deep dive, Weekly);
- progressive-disclosure skill;
- catalog and repo cleanup;
- `add_row.py`;
- `.claude/skills` symlinks;
- first-seen dates;
- the private-research rule;
- canonical arXiv URLs;
- six-stage workflow;
- permalinks;
- `## Since published`;
- `builds_on`.

Details are in git history.

## Version log

| Version | Date | Baseline | Summary |
|---|---|---|---|
| v16 | 2026-12-16 | `366f6cd` | Trimmed at the maintainer's request: 835 lines to open, parked and done items only. No item changed. |
| v15 | 2026-12-16 | `339dd10` | Dreaming pass: 48-hour thread memory, 15 connections, #47–#51 |
| v1–v14 | 2026-12-15 | | See git history |

## Later (recommended, not part of this batch)

1. **A page per synthesis** (`/s/<slug>/`; `#s/<id>` permalinks exist since v12) so each can be shared, indexed by Google and show a link preview. The homepage shows the latest and links to them. This reverses part of "one page only", so log it in `DECISIONS.md`.
2. **Syntheses in `feed.xml`** alongside articles.
3. **A weekly newsletter** sending the Friday review (e.g. Buttondown, fed from RSS).
4. **Watch page size:** the articles array grows about 180 KB a month. Archive it like the syntheses when it matters.
5. **Owner checks the agent's claims:** Cloudflare serves only `dist`, and the 59 Docs are trashed and not public.
