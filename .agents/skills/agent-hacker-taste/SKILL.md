---
name: agent-hacker-taste
description: Agent Hacker synthesis taste — voice judgment for writing syntheses at news.ujjalb.com. Read before writing any synthesis. Flowing story, not abrupt fragments; plain maintainer voice.
---

Procedure lives in `.agents/skills/agentic-research/SKILL.md`. Decisions live in `DECISIONS.md`. This skill is taste: the judgment calls that make a synthesis feel right, learned from maintainer feedback. Read it before writing any synthesis.

## The lesson (quant synthesis)

First draft was rejected: correct facts, but abrupt fragments — clipped bullets, no flow, read like notes. Redraft was approved ("much better"): same facts, numbers, and links, rewritten as a flowing story. Facts were never the problem. Voice was.

## Rules

- **Story, not fragments.** Bullets carry full, connected thoughts — each bullet explains, it does not just state. If a bullet reads like a telegram, rewrite it.
- **Open with the picture, then correct it.** Start from what the reader probably imagines, then show what is actually happening. ("Picture a quant firm… an agent deciding what to buy and sell. That is not what is happening.")
- **Continuation, not isolated pieces.** Syntheses are a running story. Before writing, read the recent related syntheses and say how this one connects: what it extends, correlates with, contradicts, or corrects. Name the previous synthesis in the opening when the thread is real, and close with a `## See also` linking the related previous syntheses with one line each on the correlation. A synthesis that could have been written without reading the previous ones is missing its context.
- **Updates:** if the main point matches any of the last 3 syntheses, skip or add a See also — but when a new point grows out of an earlier one, reference that earlier synthesis explicitly instead of presenting the point as standalone.
- **Deep dives:** link the overlapping synthesis, state the correlation in the opening, write only what is different, and carry the thread in `## See also`.
- **One clear point.** Say it plainly once ("The pattern is clear: …"), then let every section support it.
- **Explain why a number matters.** Never drop a figure alone. 84.7% vs 78.2% matters because the firm's own judgment, captured as data, beat clever prompting. The number is evidence; the sentence after it is the meaning.
- **Connect the sections.** Verdict flows into Contradictions ("Here is the catch, and it is a serious one"), Contradictions into Blind spots, ending in "What to watch". A "Meanwhile…" turn where the story changes direction.
- **Plain voice.** Short sentences, plain words, explain jargon in place. Say what happened and why it matters. If a sentence needs rereading, rewrite it.
- **Honest caveats inside the story**, not bolted on: reported vs verified, backtest vs live, self-reported firm claims — named where the claim appears.
- **Titles say the point.** "Quant Firms Already Use Agents — Just Not to Place the Trade", not a topic label. Never an internal angle label ("Legal Angle:", "Industry:").
- **No Evidence section, no dense paragraphs.** Inline claim links on the key phrase, number, or org.
- **Highlight generously — look for the opportunities.** Aim for **10–14 highlights** in a synthesis, roughly one per bullet. Scan every bullet for a highlightable unit: the key number or contrast (7 of 24 → 1 of 24), the verdict phrase, the surprising cost or catch, the named mechanism. If a bullet carries a number, a contrast, or the point of its section and nothing is highlighted, that is a missed opportunity — highlight the shortest phrase that carries it. Highlights are short phrases, never whole sentences, and never two competing in one clause; generous means every section glows a little, not that everything glows.

## Before publishing, check

1. Read it aloud in your head — does it flow, or stutter?
2. Does every bullet explain, or merely state?
3. Is there one point, said plainly?
4. Would the maintainer recognize the maintainer's own voice in it?
5. Repetition check: does the `point` differ from the last 3 syntheses (Updates), or does it build on them (Deep dives)?
6. Continuation check: does it reference the related previous syntheses — correlation stated in the opening, linked in `## See also` — or does it read as an isolated piece?
7. Highlight scan: 10–14 highlights, roughly one per bullet — did any number, contrast, or verdict phrase go unhighlighted?
