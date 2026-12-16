# Who Controls the Fleet?
<!-- agent-hacker {"kind": "Daily", "date": "Dec 11, 2026", "meta": "Based on 13 cited items · 40 filed in that period · December 10–December 11, 2026, across 16 organizations (1 Research Paper)."} -->

- Today the question changed. It is no longer: can one agent do the job? It is: ==who controls the fleet==?

- On GitHub, [Orca got 18,651 stars this week](https://github.com/stablyai/orca) for running many coding bots side by side. [OpenWorker](https://github.com/andrewyng/openworker) adds approvals, an audit trail (a record of what happened), and a sandbox (a safe box to run in). [Hindsight](https://github.com/hindsightai/hindsight) gives agents memory that learns.

- AWS answered from the other side. Each agent version gets a [signed passport](https://aws.amazon.com/blogs/machine-learning/from-approval-to-enforcement-how-hyland-and-aws-built-ai-agent-governance-with-agentcore/) that names its allowed tools and limits. Approval is checked on every call, not once at launch.

- Anthropic raised the stakes. Misalignment risk (the model working against us) stays [low, but it has increased](https://www.anthropic.com/news/risk-report-updates). Automated AI research moved from low to ==uncertain==. And in [490,074 interviews](https://institute.anthropic.com/your-thoughts-on-ai/analysis/), people split between safety and access.

- The pattern is clear: ==control is the product now==. Passports. Approvals. Memory. Judges. The agent itself is becoming the easy part.

- Meanwhile, the scale is real. Cloudflare Artifacts passed [40 million repos](https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos/), with over 500,000 created daily. A Meta paper has [agents training models from scratch](https://arxiv.org/abs/2612.17333v1) across 29 long research tasks.

## Verdict

- Running one agent is solved. Running a fleet, with review, is the new problem. That is why [Orca](https://github.com/stablyai/orca) and [OpenWorker](https://github.com/andrewyng/openworker) spread fast: the trust pattern is agent does the work, human approves, everything is logged.

- Approval must live outside the agent. AWS puts [two checkpoints outside the agent](https://aws.amazon.com/blogs/machine-learning/from-approval-to-enforcement-how-hyland-and-aws-built-ai-agent-governance-with-agentcore/) and tracks recurring failures with [permanent IDs](https://aws.amazon.com/blogs/machine-learning/track-agent-failures-with-continuous-insights-in-amazon-bedrock-agentcore/), so the same problem keeps the same name.

- Memory is now a control, not a feature. [Hindsight](https://github.com/hindsightai/hindsight) learns from past actions. Databox gives its analyst [memory with a 3-second budget](https://aws.amazon.com/blogs/machine-learning/how-databox-built-personalization-into-genie-with-amazon-bedrock-agentcore-memory) — load it fast, or answer without it.

- Models are finding real bugs. OpenAI models found [unpatched critical flaws in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/), a widely used library, including code execution from untrusted data. That is help and warning in one story.

## Contradictions

- Agents are getting more freedom and more control at the same time. Claude Duet is [proactive, with no waitlist](https://claude.com/changelog/claude-duet-out-of-research-preview), and Stripe lets it [discover, pay for, and provision accounts](https://stripe.com/blog/launch-and-grow-your-business-faster-with-stripe-in-claude-duet). AWS, meanwhile, checks a passport on every call.

- Ten of the 40 articles are marketing. The real core is smaller: passports, fleet review, memory, and failure tracking.

## Blind spots

- GitHub stars are not production use. [18,651 stars](https://github.com/stablyai/orca) show hunger for fleets, not proof fleets work well.

- Anthropic's risk move to [uncertain](https://www.anthropic.com/news/risk-report-updates) has no number behind it in the record. Uncertain is honest. It is also hard to plan around.

## What to watch

- What to watch next: whether ==agent passports== become standard, and whether fleet tools add real review — or just more bots.
