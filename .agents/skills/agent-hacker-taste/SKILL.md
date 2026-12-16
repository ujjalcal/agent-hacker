---
name: agent-hacker-taste
description: Agent Hacker synthesis taste — voice judgment for writing syntheses at news.ujjalb.com. Read before writing any synthesis. Flowing story, not abrupt fragments; plain maintainer voice.
---

Procedure lives in `.agents/skills/agentic-research/SKILL.md`. Decisions live in `DECISIONS.md`. This skill is taste: the judgment calls that make a synthesis feel right, learned from maintainer feedback. Read it before writing any synthesis.

## The lesson (quant synthesis)

First draft was rejected: correct facts, but abrupt fragments — clipped bullets, no flow, read like notes. Redraft was approved ("much better"): same facts, numbers, and links, rewritten as a flowing story. Facts were never the problem. Voice was.

## Rules

- **Editorial lens: what breaks the shackles?** (maintainer, 2026-12-16) Foreground what breaks incumbent constraints — goal-driven agents given an outcome and constraints, choosing their own path, beyond BPM's pre-modeled process. BPM plus an LLM call inside a workflow is the known baseline, not the novelty, however well researched. Incumbent and vendor defenses of workflow (deterministic routers, durable engines, BPM surveys, control-flow critiques) are counter-evidence to weigh honestly in Contradictions — never the verdict's center of gravity. Deterministic decision layers and gates are guardrails that *enable* goal-driven freedom, not a return to workflow. A sequence diagram shows one observed or composed path, not a fixed workflow the agent must follow; say so.
- **Story, not fragments.** Connected thoughts that explain, not telegrams. If a line reads like notes, rewrite it.
- **Mixed format: bullets where applicable, paragraphs where meaningful** (maintainer, 2026-12-16). Not every paragraph needs to be a bullet. Bullets for scan points — lists, numbers, comparisons, caveats, builds-on links. Paragraphs for story, explanation, and verdict flow, where connected prose carries the reader better than fragments. A piece that is all bullets reads like notes; a piece that is all paragraphs cannot be scanned. Use both, on purpose.
- **Length limits: a bullet at most 45 words, a paragraph at most 70 words.** Count words with links and `==` highlight marks stripped; `check.py` enforces both on new syntheses. One idea per bullet, one movement of thought per paragraph. Split compound units: a claim, its number, its caveat, and its meaning are separate bullets or paragraphs when together they form a wall. A wall of text is a defect, however good the prose — the reader meets it on a phone first.
- **Builds-on opening stays short.** One predecessor per bullet: linked title plus one correlation clause. Never stack every `builds_on` title, their summaries, and this piece's thesis into one opening bullet — the thesis gets its own line after the thread is named.
- **Open with the picture, then correct it.** Start from what the reader probably imagines, then show what is actually happening. ("Picture a quant firm… an agent deciding what to buy and sell. That is not what is happening.")
- **Start with the problem people are solving.** A synthesis is an article for a reader who never asked the question — never structure it as answers to the maintainer's questions, no Q&A framing, no per-tool "X: yes…" verdict headers. Open on the problem in plain words (who built or found what, the key number), name the confusion or tension explicitly, then let tools and evidence enter inside that problem. The maintainer's question steers the research; the article's own logic carries the answer.
- **Thread language is allowed when it means something.** Coined phrases from earlier pieces ("division of authority", "audit the boundary") may stay — they carry the running story — but define each in plain words at first use in the piece. Never assume the reader has read the previous four; a reader may go back to an earlier piece, so the link must make that trip worthwhile, not mandatory.
- **Uncompress packed lines.** If a bullet or sentence packs several ideas into noun phrases the reader must unpack, split it into plain sentences. Compression is not clarity.
- **Continuation, not isolated pieces — but never forced.** Looking back is mandatory: before writing, read back over the recent syntheses and check whether this piece genuinely extends, confirms, contradicts, or corrects an earlier one (most things here are related somehow). Linking is earned: only a real relation goes in the opening and `builds_on`. If it is not related, it is not related — an empty `builds_on` is correct, never decorate a piece with a forced connection. The thread lives in the opening ("This builds on …") and in `builds_on` — not in a closing list.
- **Updates:** if the main point matches any of the last 3 syntheses, skip the Update (stage 5 corrections still publish) — but when a new point grows out of an earlier one, reference that earlier synthesis explicitly instead of presenting the point as standalone.
- **Deep dives:** link the overlapping synthesis in the opening, state the connection, and write only what is different.
- **One clear point.** Say it plainly once ("The pattern is clear: …"), then let every section support it.
- **Explain why a number matters.** Never drop a figure alone. 84.7% vs 78.2% matters because the firm's own judgment, captured as data, beat clever prompting. The number is evidence; the sentence after it is the meaning.
- **Connect the sections.** Verdict flows into Contradictions ("Here is the catch, and it is a serious one"), Contradictions into Blind spots, ending in "What to watch". A "Meanwhile…" turn where the story changes direction.
- **Plain voice.** Short sentences, plain words, explain jargon in place. Say what happened and why it matters. If a sentence needs rereading, rewrite it.
- **Honest caveats inside the story**, not bolted on: reported vs verified, backtest vs live, self-reported firm claims — named where the claim appears.
- **Titles say the point.** "Quant Firms Already Use Agents — Just Not to Place the Trade", not a topic label. Never an internal angle label ("Legal Angle:", "Industry:").
- **No Evidence section, no dense paragraphs.** Inline claim links on the key phrase, number, or org. Paragraphs are welcome; walls are not.
- **Highlight generously — look for the opportunities.** Aim for **14–18 highlights** in a Deep dive (10–14 in a shorter Update), as scanning anchors — roughly one per paragraph or bullet cluster, in every section; mixed paragraph/bullet format must not reduce the count. Scan every paragraph and bullet for a highlightable unit: the key number or contrast (7 of 24 → 1 of 24), the verdict phrase, the surprising cost or catch, the named mechanism. If a bullet carries a number, a contrast, or the point of its section and nothing is highlighted, that is a missed opportunity — highlight the shortest phrase that carries it. Highlights are short phrases, never whole sentences, and never two competing in one clause; generous means every section glows a little, not that everything glows.

## Before publishing, check

1. Read it aloud in your head — does it flow, or stutter?
2. Mixed-format check: bullets where applicable (numbers, lists, caveats), paragraphs where meaningful (story, explanation, verdict)? Does every line explain, or merely state?
3. Is there one point, said plainly?
4. Would the maintainer recognize the maintainer's own voice in it?
5. Repetition check: does the `point` differ from the last 3 syntheses (Updates), or does it build on them (Deep dives)?
6. Continuation check: did you look back, and is every link earned — genuine extends/confirms/contradicts/corrects in the opening and `builds_on`, nothing forced? Empty `builds_on` when unrelated is correct.
7. Problem-first check: does the opening start with the problem people are solving and name the confusion, with who did what and the key number in simple words — and nowhere read as answers to the maintainer's questions? Is every key term defined plainly at first use? Any packed noun-phrase bullet gets uncompressed.
8. Highlight scan: 14–18 highlights in a Deep dive (10–14 Update), every section, for scanning — did any number, contrast, or verdict phrase go unhighlighted?
9. Density scan: is every bullet one idea, every paragraph one movement, both within the length limits above? Is the builds-on opening one predecessor per bullet, thesis separate? Any wall gets split before publishing.
