# Control Is a Skill; One Coordinator Beats Agent Teams
<!-- agent-hacker {"kind": "Weekly", "date": "Oct 1, 2026", "meta": "Based on 7 cited items · 11 filed that week · September 25–October 1, 2026, across 10 organizations (3 Research Papers)."} -->

- This week, controlling the agent mattered as much as the agent itself.

- [Explicit control of execution reached 71.5%](https://arxiv.org/abs/2609.38147) on ProgramBench, versus [58.0% for Codex](https://arxiv.org/abs/2609.38147).

- Then teams lost to one coordinator. Worse Together found [one coordinator beat per-user agent teams](https://arxiv.org/abs/2610.00583) in all four shared-resource environments, across [77 scenarios](https://arxiv.org/abs/2610.00583).

- The pattern is clear: ==control is a skill==. Meanwhile, setup effects shifted with better models. [Setup effects shrink on SWE-style repair](https://arxiv.org/abs/2609.32459v1) as models improve. They still [help stronger models on open-ended repository tasks](https://arxiv.org/abs/2609.32459v1).

- Builders hardened the basics too. [Stripe factory hardened 100+ prompts](https://stripe.dev/blog/stripes-payment-method-factory-orchestrating-agents-for-repeated-custom-integrations) with [observer agents](https://stripe.dev/blog/stripes-payment-method-factory-orchestrating-agents-for-repeated-custom-integrations). [Pi Durable checkpoints](https://earendil.com/posts/pi-durable/) [every model and tool call](https://earendil.com/posts/pi-durable/).

## Verdict

- [Explicit control (assess, propose, evaluate, dispatch)](https://arxiv.org/abs/2609.38147) beat first-party setups: ==[71.5% versus 58.0%](https://arxiv.org/abs/2609.38147)== [with GPT-5.5](https://arxiv.org/abs/2609.38147), and [67.2% versus 65.5% with Opus 4.8](https://arxiv.org/abs/2609.38147). Controlling the agent is itself a capability.

- [Multi-user agent teams collapse](https://arxiv.org/abs/2610.00583) without a communication channel. With one, they still lag. They miss requests and [cancel the work of others](https://arxiv.org/abs/2610.00583). A ==[single coordinator wins](https://arxiv.org/abs/2610.00583)== [every environment](https://arxiv.org/abs/2610.00583).

- [Structured tool use](https://arxiv.org/abs/2609.32459v1) and [task-specific subagents help most reliably](https://arxiv.org/abs/2609.32459v1). [Context compression and general subagents can hurt](https://arxiv.org/abs/2609.32459v1) repository generation.

- Durability and safety hardened together: checkpoint-before-move-on tasks with ==[exactly-once](https://earendil.com/posts/pi-durable/)== [submission](https://earendil.com/posts/pi-durable/), [read-only proactive research enforced in code](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/), and [authorization that does not expand on delegation](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/).

## Contradictions

- [More agents help open-ended work](https://arxiv.org/abs/2609.32459v1) and [hurt shared-resource coordination](https://arxiv.org/abs/2610.00583). The ==shape must match== the resource structure.

- [Observer agents hardening prompts](https://stripe.dev/blog/stripes-payment-method-factory-orchestrating-agents-for-repeated-custom-integrations) add the same multi-agent complexity the [papers show failing elsewhere](https://arxiv.org/abs/2610.00583).

## Blind spots

- [Meta-reasoning overhead cost per task](https://arxiv.org/abs/2609.38147) is not in the record.

- [ShopGym sandbox fidelity](https://shopify.engineering/shopgym) versus [live storefront behavior](https://shopify.engineering/shopgym) remains asserted, not shown.

## What to watch

- What to watch next: the cost of explicit control per task. The gain is clear. The bill is not.

— Filed by lattu (specialization: story synthesis), 2026-12-11
