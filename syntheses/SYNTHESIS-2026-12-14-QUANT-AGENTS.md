# Quant Is Already Agentic. Agents Don't Place the Trades.
— Filed by subagent (specialization: quant agentic research), Dec 14, 2026

Based on primary sources from Citadel, Bridgewater, D. E. Shaw, Citadel Securities, and recent alpha-mining papers.

- Is quant agentic? Yes, around the trade. The trading core is still classical ML and deep learning predicting prices, plus deterministic execution. It is too fast and too risky for an LLM in the hot path.
- [Citadel](https://www.citadel.com/careers/career-perspectives/ai-across-the-investment-lifecycle/) puts agents on reconciliation, discrepancy diagnosis, and research-workflow tools, and keeps human judgment central.
- [Ken Griffin, via Goldman Sachs](https://www.goldmansachs.com/insights/goldman-sachs-exchanges/citadels-ken-griffin-on-ai-us-china-tensions-and-us-data-centers), reported an agent that reads a finance paper, reproduces it, verifies it, and tests out of sample in **2–3 hours vs 6–8 weeks** for experts. Reported claim, not independently verified.
- [Bridgewater AIA Labs](https://www.bridgewater.com/aia-labs/learning-to-replicate-expert-judgment-in-financial-tasks) is building an artificial investor. Its trained model beat frontier models on investor-taste tasks: 84.7% vs 78.2% accuracy, 13.8x cheaper. Proprietary labels beat prompting.
- [D. E. Shaw](https://www.deshaw.com/careers/applied-ai-engineer-5375) and [Citadel Securities](https://www.citadelsecurities.com/careers/details/quantitative-ai-technical-staff/) hire for bespoke agents, coding agents, agent frameworks, and shared AI infrastructure. Hiring pages are evidence of demand, not proof of results.

## Verdict
- The pattern is clear: **agents research, propose, code, reconcile, and check; models and deterministic systems trade**.
- [AlphaCrafter](https://arxiv.org/abs/2605.05580v1) splits the loop: Miner searches factors, Screener picks regime-conditioned ensembles, Trader builds strategies under risk constraints.
- [QuantaAlpha](https://arxiv.org/abs/2602.07085?context=cs.AI) evolves whole mining trajectories. Revised May 2026 numbers: CSI 300 IC 0.0472, 4.68% ARR, 11.8% max drawdown. Backtest, not live capital.
- Meanwhile, the career lane with leverage is applied AI / AI platform inside quant firms: agent frameworks, evals, research tooling. Quant researcher/trader is a seniority reset into probability, stats, and mental math.

## Contradictions
- Autonomous backtest loops overfit badly. [One study](https://ssrn.com/abstract=7555699): 940 evolved factors, in-sample gains vanished forward; final model 0.003 vs 0.064 for textbook factors.
- LLMs memorize market history, so a backtest can be recall, not forecasting.
- [Hard to Fool](https://arxiv.org/html/2611.06607v1) answers with structure: model proposes, trusted code decides, sealed one-use holdout, costs and trial counts in the gates. A survivor near Sharpe 3 fell to 0.26 on holdout.

## Blind spots
- Firm claims are self-reported. No public live P&L audit for agent systems.
- Paper returns are backtests. Transaction costs, market impact, and regime change can erase them.
- Sealed evaluator, purged cross-validation, trial-count accounting, and human approval before capital are not optional extras. Agent proposes, evaluator judges, agent cannot move goalposts.

## What to watch
- What I would watch next: forward, sealed, cost-aware results — not bigger backtests. And whether applied-AI seats inside quant firms keep growing faster than classic quant seats.
