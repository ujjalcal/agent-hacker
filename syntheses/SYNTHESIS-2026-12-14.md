# Less Agent, More Structure
<!-- agent-hacker {"kind": "Daily", "date": "Dec 14, 2026", "meta": "Based on 3 articles from December 13–December 14, 2026, across 2 organizations."} -->

- What if the agent does not need more freedom, but ==better folders==? That is the whole weekend in one question. Only 3 articles landed, and two of them say the same thing.

- [ICM Architect](https://github.com/RinDig/icm-architect) got about 6,600 stars this week. It turns a process into numbered folders: the numbers carry the order, the folders carry the context, plain markdown carries the state. Every step ends at a check, and a memoryless agent must pass a [walk test](https://github.com/RinDig/icm-architect) — orient and report from the files alone.

- [Archify](https://github.com/tt-a1i/archify) got about 5,100 stars this week, 109,913 in total. The agent does not draw the diagram. It writes a structured spec, a fixed renderer builds the page, and [layout checks run before handoff](https://github.com/tt-a1i/archify), with claims citing sources pinned to a commit.

- Meanwhile, the one customer story points the same way. Placer.ai replaced a stack of engines with [single SQL statements](https://www.databricks.com/blog/placerai-goes-real-time-databricks) on Databricks, checked value-for-value — [260 of 260](https://www.databricks.com/blog/placerai-goes-real-time-databricks) on a key metric — with the old engine kept as fallback on about 0.7% of requests. Reported speed: p50 from 18.3s to 3.2s.

- The pattern is clear: ==structure does the work== the agent used to improvise. Folders, specs, and one query — each with a check at the end.

## Verdict

- ==Checkable beats clever==. A [walk test from files alone](https://github.com/RinDig/icm-architect), renderer validation before handoff, and a [260-of-260 value check](https://www.databricks.com/blog/placerai-goes-real-time-databricks) are the same idea: prove it, then ship it.

- ==Skills are becoming architecture==. Both trending projects are skills, not new agents, and both run across harnesses — [Claude Code, Codex, Cursor](https://github.com/RinDig/icm-architect) and others. The portable unit is the method, not the model.

- Simplify the stack before adding the agent. Placer.ai's win came from deleting engines, not adding intelligence: [most Spark jobs became single SQL](https://www.databricks.com/blog/placerai-goes-real-time-databricks), and serving cost fell 8% while requests grew 7%.

## Contradictions

- ==Stars are not use==. [6,600 stars](https://github.com/RinDig/icm-architect) and [5,100 stars](https://github.com/tt-a1i/archify) in a week measure attention, not production proof. Neither project reports failure rates.

- One of the three articles is marketing. The Placer.ai numbers are [vendor-published](https://www.databricks.com/blog/placerai-goes-real-time-databricks), not independently verified. The real core today is two skills and a lesson.

## Blind spots

- The sample is tiny. Three articles, a quiet weekend, no lab research and no papers in the window. This is a mood, not a measurement.

- No failure data. Neither skill says where folder structure or spec-first rendering breaks — large repos, messy processes, stale state. That is where the idea will be tested.

## What to watch

- What to watch next: whether folder-and-spec patterns show up inside the labs' own harnesses — and whether trending skills start shipping ==evals, not just stars==.
