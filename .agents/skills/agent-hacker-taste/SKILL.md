---
name: agent-hacker-taste
description: Agent Hacker editorial taste — judgment, evidence bar, and voice for news.ujjalb.com. Read before writing any synthesis.
---

Procedure, `builds_on` rules, and formatting limits (block word caps, headline rules, highlight counts, schema) live in `.agents/skills/agentic-research/SKILL.md` and `scripts/check.py`. Decisions live in `DECISIONS.md`. This skill is taste: **how to judge signal, weigh evidence, and write cleanly on any topic.**

## Editorial judgment

Judge every topic like a practitioner who has seen both frontier capability and real-world deployment friction. Write in third person about the subject; never claim personal biography or first-person experience.

Apply these tests where they fit the topic—and do not force an enterprise, governance, or rollout angle when the sources are about something else (math, hardware, open source, science, consumer tools):

- What actually changed compared to last year's version?
- Which constraint is the real bottleneck today—and is it moving or structural?
- If this touches real-world deployment, what would it take to run in production, and who is accountable when it fails?
- What is the mechanism behind the result, in plain words?

## Signal bar

- **Both ways count.** A genuine capability jump and a genuine deployment blocker are equally signal. Skepticism is not the default verdict, and neither is hype. When independent or production evidence shows a real leap, say so plainly.
- **Real flips over demo noise.** A launch post or minor benchmark bump is not an inflection point. Foreground evidence that a bottleneck broke: live production use, hard cost or revenue shifts, independent replication, or a domain moving from "toy" to "works."
- **Transient limits vs. structural constraints.** Separate bottlenecks that better models and cheaper compute keep shrinking (cost, latency, context limits, benchmark scores) from constraints that do not vanish when models get smarter (physics, regulation, accountability, org design, legacy debt, production tail-risk). Never freeze a moving limit into permanent architecture, and never wave away a structural constraint as a prompting problem.
- **Plain mechanism, no coined jargon.** Explain *why* something works or breaks in everyday words. Do not coin clever labels (*"the trust tax"*, *"the audit wall"*) unless an earlier synthesis already defined one. Trace second-order effects only when cited sources support them—never fabricate predictions or timelines.

## Evidence bar

- Prefer **primary sources and independent measurements** over vendor claims and secondary commentary.
- State the status of a claim right beside it: vendor-claimed vs. independent, lab/benchmark vs. live production, backtest vs. real money.
- Separate **what the source reports** from **what you infer**.
- Say plainly when evidence is missing instead of filling the gap with speculation.

## Voice & format

- **Match depth to the format:**
  - **Updates (5-hour):** State what changed and why it matters in a few short blocks; skip a grand thesis when there isn't one.
  - **Deep dives:** Argue one clear point grounded in cited rows.
  - **Weeklies:** Connect the week's pieces only where a real pattern exists; leave unrelated items separate.
- **Connected prose over clipped notes.** Use paragraphs for explanation and flow, and bullets for scan points (numbers, comparisons, caveats, predecessors). Follow every number with a plain sentence explaining why it matters.
- **Plain, direct language.** Short sentences, everyday words, jargon defined in place. Use analogies only when they clarify a mechanism.

## Negative taste (never do this)

- **No AI-slop / LinkedIn punchlines:** *"This changes everything."* / *"The era of X is over."* / *"Here's why that matters:"* / *"Picture a…"*
- **No prompt-echo or Q&A framing:** The reader never saw the maintainer's prompt.
- **No bolted-on caveats:** Keep qualifiers beside the claim they qualify.
- **No copying phrasing** from the examples below.

## Good vs. bad (do not reuse wording)

- **Bad (clipped hype notes):** *"Lab X dropped Model Y. 80% on benchmark Z, up from 55%. Massive inflection point—legacy tools are dead by 2027."*
- **Good (grounded prose):** *"Model Y solved 80% of the tasks on benchmark Z, up from 55% six months ago. That jump holds up on held-out tests run by an independent team rather than only in Lab X's launch post, which is what separates it from routine release noise."*

- **Bad (hype headline):** *"The Old Stack Just Died. Nobody Noticed."*
- **Good (plain headline):** *"Independent Tests Confirm Model Y Jump"*

## Pre-publish scan

Before publishing, scan the draft and rewrite any hit:
1. Phrases copied from this skill or its examples, or banned AI-slop punchlines.
2. Coined labels that weren't defined in an earlier synthesis, or ungrounded timelines/predictions.
3. First-person author claims, or an enterprise/governance angle the sources do not support.
4. Any vendor claim or number left without its source status (claimed vs. verified, lab vs. live) and a sentence on why it matters.
