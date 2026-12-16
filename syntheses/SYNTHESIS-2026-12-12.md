# Judgment Is the Bottleneck
<!-- agent-hacker {"kind": "Daily", "date": "Dec 12, 2026", "meta": "Based on 10 cited items · 24 filed in that period · December 11–December 12, 2026, across 12 organizations."} -->

- Can a personal agent run your life for a month? Meta tested it. The best model [passed only 27.6% of runs](https://research.meta.ai/blog/psival) — about ==one in four==.

- The failures were not skill. They were [judgment](https://research.meta.ai/blog/psival): deciding for others, waiting when it was already their call, spending too early, dropping follow-ups.

- Meanwhile, everyone is putting the agent on a diet. [Context Mode](https://github.com/mksglu/context-mode) keeps tool output out of the window and returns ==only the slice asked for== — the median reply is [99.4% smaller](https://github.com/mksglu/context-mode) than the raw output. Databricks sends a [small search model](https://www.databricks.com/blog/instructed-retriever-2-frontier-quality-search-across-enterprise-data) to fetch evidence, so raw results never fill the main agent's context.

- ==Small and fitted beat big and general==. Microsoft's fine-tuned 3B decision model scored [0.944 on 2,000 hard decisions](https://commandline.microsoft.com/owning-the-learning-loop-continuous-improvement-down-to-the-weights/), above a frontier model, and answered about 36x faster. Scale's cmx compressor, built for [$421 of agent work](https://labs.scale.com/blog/cmx-lossless-compression), fits a model to each file instead of shipping one fixed model.

- The pattern is clear: the model is not the bottleneck anymore. Judgment, context, and checking are.

## Verdict

- Long-running agents fail on ==judgment, not capability==. Meta's [37 simulated scenarios](https://research.meta.ai/blog/psival) run for weeks or months, and how the agent acts counts alongside whether it finishes. One-month trust is still far away.

- Context is a budget, not a bucket. [Context Mode](https://github.com/mksglu/context-mode), Databricks' [search sub-agent](https://www.databricks.com/blog/instructed-retriever-2-frontier-quality-search-across-enterprise-data), and LangChain's [deferred tool schemas](https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.6.0) all do the same thing: show the model less, on purpose.

- Train the small model for the job. Microsoft splits fixes between the harness and the weights, and keeps a change only when [the score goes up](https://commandline.microsoft.com/owning-the-learning-loop-continuous-improvement-down-to-the-weights/). That loop, not a bigger prompt, is the product.

- Defense is becoming agent work. Anthropic says Claude built working exploits in [72.4% of trials](https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition), and Mozilla found [146 Firefox bugs in three weeks](https://openai.com/business/customer-stories/mozilla-firefox-security) with agent help. Patch fast, log everything, give agents their own identities.

## Contradictions

- Models are sold as running longer while tests say they judge poorly. GPT-6.3 Astra adds a [persistent mode that runs for a day](https://community.openai.com/t/introducing-gpt-6-3-astra-stronger-coding-native-audio-and-video-understanding-and-persistent-mode/1429732). Meta's best agent still passes [one run in four](https://research.meta.ai/blog/psival) over simulated months.

- Seven of the 24 articles are marketing. The real core is smaller: judgment tests, ==context diets==, small fitted models, and agent defense.

## Blind spots

- Meta's numbers are vendor-reported. [PSIVal is held out](https://research.meta.ai/blog/psival) — no public download, no leaderboard, only Meta models tested. Honest, but not field-wide.

- Much of the proof is synthetic. Microsoft's [2,000 decisions](https://commandline.microsoft.com/owning-the-learning-loop-continuous-improvement-down-to-the-weights/) and DeepMind's [grid tests](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/) are simulated. Real data will be messier.

## What to watch

- What to watch next: whether ==judgment gets its own test suite== that everyone shares — and whether ==context diets== become the default way agents are built.
