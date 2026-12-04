---
date: 2026-11-26
tags: [research, deep-dive, Compute-AI-Accelerators, frontier-models, benchmarks, GDPx, OpenAI, Anthropic, Gemini, SpaceXAI, inference-economics, prompt-caching, cyber-models, NVDA, SPCX, CRWD]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://newsletter.semianalysis.com/p/evaluating-recent-model-releases'
source_type: deep-dive
title: 'Evaluating Recent Model Releases on GDPx'
publication: 'SemiAnalysis (paid; user holds a paid subscription)'
email_date: '2026-11-26T00:05:35Z (11:05 AEDT, 26 Nov 2026)'
source_words_basis: '2,268 words: full article text from the Gmail delivery, title to the closing lab-partnership line'
capture_note: 'Both GDPx leaderboards, the cost-vs-performance Pareto chart and the per-domain charts are images and were not in the email text. Only figures the authors state in prose are used below.'
propagated_to: [NVDA, SPCX, CRWD]
---

# Evaluating Recent Model Releases on GDPx (SemiAnalysis)

## Thesis Delta

Consensus, as the authors describe it on X, has swung to Gemini 4 Neon as "the single best model in the world" and dismissed GPT-6.2 Astra as OpenAI's worst release. The market version of that view is that Google has closed the frontier gap, and that its TPU-plus-Gemini stack is now the low-cost winner. Our own [[Theses/NVDA - Nvidia]] §Bear Case echoes it: "the two best frontier models already run majority inference on non-Nvidia hardware." SemiAnalysis's first GDPx update (26 Nov 2026) reads the other way on both points. On its hard, high-ROI agentic benchmark, OpenAI is first (Astra 19.3%) and Anthropic second (Fable 5.2 16.4%). Google's best model, Gemini 4 Carbon, is fifth at 10.9%, and Neon is sixth at 10.1%. The authors call Google "a distant third" tier. OpenAI also holds "the entire" cost-performance Pareto frontier. Neon's serving bill on GDPx was about 18–32% higher than it would have been at Anthropic's or OpenAI's prompt-cache hit rates, so Google's hardware cost edge is partly given back in the serving stack. The non-consensus read for NVDA: frontier rank and cost leadership on the hardest work currently sit with the lab that, by our understanding, is the most GPU-heavy (OpenAI; analyst inference, not the source's claim). Token intensity per hard task is also rising fast. Fable 5.2 used 1.23M output tokens and $88 per task. That supports the demand-durability leg and weakens the "TPU stack wins the frontier" bear framing at the margin. It does not touch the 2028 XPU-reallocation risk the thesis logged on 17 Nov. For [[Theses/SPCX - SpaceX]], this is a second GDPx datapoint against the AI leg. SpaceX is named only among the labs "fighting for 4th," with no top-six placing. For [[Theses/CRWD - CrowdStrike Holdings]], the cyber finding is a new competitive vector. Frontier labs are restricting cyber capability through safety classifiers, so most cyber users will be "better off using models from different providers," meaning domain post-trains. Conviction-trigger touches (flag only, for $sync): none of the pre-registered triggers on SPCX (nameplate, CSA, Connectivity margin) or CRWD (reliability, Flex, NRR) are met. NVDA has no `## Conviction Triggers` section. Nothing here changes conviction or status.

## Summary

This is a short follow-up to SemiAnalysis's 1 Nov launch of GDPx ([[Research/2026-11-02 - NVDA SPCX - SemiAnalysis GDPx Measuring Frontier Model Capabilities - deep-dive]]). It scores the month's frontier releases on the same benchmark. The authors restate their premise first. AI's economic impact is very uneven, and many tasks "already can't justify paying for Fable 5.2, much less Fable 7." So a frontier benchmark should weight the domains where frontier intelligence pays, not GDP share or the O*NET taxonomy, which is the mistake they attribute to GDPval and Agent's Last Exam. GDPx covers 11 domains (chip design, cyber, biology, finance, legal, quant trading, RSI, hardware design, materials science, alignment and software engineering). It has 206 tasks built with 14 specialist data partners, and it deliberately leaves out government and real estate. Its defining feature is difficulty. Opus 5.5 led on launch day with just 12%, and that headroom is what lets GDPx separate future models, unlike saturated benchmarks such as Terminal Bench 4.0.

Since 1 Nov, Anthropic and OpenAI have both shipped new frontier models, Google has released the Gemini 4 series, and Alibaba and Moonshot have released models too. The authors publish two leaderboards and say either could be called "correct." The main board covers all domains. The second excludes cyber, bio and alignment, where safety classifiers sometimes refuse tasks, and switches finance and legal from binary to partial grading. The rationale is that classifiers really do limit usefulness in cyber and bio, but penalising a model's measured intelligence for refusals is unfair. On either board OpenAI is "the current king." Astra ranks first (19.3%), Fable 5.2 second (16.4%), Gemini 4 Carbon fifth (10.9%) and Neon sixth (10.1%). On the classifier-excluded, partial-grading board the gap narrows to 32.2% for Astra against 29.9% for Fable. The authors also note that Astra 6.2's classifiers are weaker than Astra 6's, but the model itself now refuses tasks the older classifiers used to block. Alignment, in other words, has moved from the filter into the weights.

The central argument is that GDPx measures raw capability, while X sentiment measures how pleasant a model is to work with. Most influencers "aren't working on hard enough problems" to push frontier models to their limit. Neon's popularity is put down to behaviour: cheerful, heavy on exclamation marks, a GPT-4o-like personality. Astra's poor reception is put down to it being too literal, poor at inferring intent, "annoying to talk to," and only middling at software engineering, the domain X tests most. The authors trace this to OpenAI running RL "extremely hard and very far" with poor SFT data. They back Astra's intelligence with OpenAI's disclosed drop in base-model log-perplexity, which they call one of the best proxies for pretraining intelligence and sample efficiency. They also give a domain example. On an M&A task, Astra searched the data room for documents dated after the buyout model and found a signed letter that changed a payment the company already owed. It was the first correct answer any model had produced on that task. The authors openly reverse an earlier call. Earlier this year they predicted the "demise of Gemini/DeepMind," and they now say they were wrong because DeepMind's progress has inflected up. Even so, their lab ranking is Anthropic and OpenAI in a tier of their own, Google a distant third in its own tier, and Meta, SpaceX, Moonshot, Alibaba and others "fighting for 4th."

The rest of the article covers economics and domain specialisation. Fable 5.2 is the most expensive model to run, because of its persistence and its habit of spawning subagents for testing and review (all runs use the highest reasoning setting). It costs 1.9x as much as Astra per task and uses 3.9x the output tokens, for a lower score. Its one clear win is software engineering. Google's cost problem is in serving, not hardware. Weak prompt caching made Neon's GDPx run cost $15,286, against $12,536 at Opus 5.5's cache hit rate and $10,403 at Astra's. Google shipped a caching fix on the day of publication, and the authors expect AI-driven serving optimisation to keep closing the gap. Chinese models trail: Qwen4-Max is the best at 7.44%. Kimi K3.1 Pro is described as "benchmaxxed" on Terminal Bench 4.1, which makes up 10% of the Artificial Analysis index. Finally, SemiAnalysis tested three custom cyber models. It argues that tighter classifiers at Anthropic, OpenAI and Google, Anthropic's deliberate "nerfing" of RSI capability, and proprietary-data domains such as materials science will make domain-specific models from non-frontier labs increasingly relevant. The early results are mixed.

## Framework / Mental Model

**Name:** Capability vs. behaviour (GDPx "two leaderboards" lens).

**Components:**
- *Raw capability.* Pass rate on hard, environment-rich, high-ROI agentic tasks (GDPx), with log-perplexity as a pretraining-intelligence proxy.
- *Behaviour / pleasantness.* Instruction inference, tone and collaborative feel. This drives public sentiment and coding-centric impressions, not frontier performance.
- *Safety-classifier drag.* Refusals in cyber, bio and alignment lower some labs' headline totals. Show scores both with and without those domains, and with partial grading where binary grading is too sparse (finance, legal).
- *Cost per task.* Output tokens × price, which reasoning depth, subagent spawning and serving efficiency (prompt-cache hit rate) shape directly.
- *Domain spikiness.* Leaders differ by domain, and families repeat their spikes. So model choice is per domain, and domain post-trains can win where frontier labs restrict capability.

**Methodology:** When a release's reception and its benchmark scores disagree, split the gap into behaviour and capability before updating. Check whether refusals are deflating the headline. Then rank on the Pareto of score against cost per task, not score alone. The investor's version: treat X sentiment about model rank as a behaviour signal, and treat compute-demand and lab-competitiveness evidence as coming from hard-task capability and cost-per-task data.

## Evidence

| Data point | Value | Tag |
|---|---|---|
| GDPx scope | 11 domains, 206 tasks, 14 data partners | [web: semianalysis.com, 1×] |
| Launch-day top score | Opus 5.5, 12% | [web: semianalysis.com, 1×] |
| Main leaderboard #1 | GPT-6.2 Astra 19.3% | [web: semianalysis.com, 1×] |
| #2 | Fable 5.2 16.4% | [web: semianalysis.com, 1×] |
| #5 / #6 | Gemini 4 Carbon 10.9% / Gemini 4 Neon 10.1% | [web: semianalysis.com, 1×] |
| GPT-6.2 Sol | 11.5% | [web: semianalysis.com, 1×] |
| Ex-safety-domains, partial grading | Astra 32.2% vs Fable 5.2 29.9% | [web: semianalysis.com, 1×] |
| Best Chinese model | Qwen4-Max 7.44% (a little below Claude Sonnet 5.5, much cheaper) | [web: semianalysis.com, 1×] |
| Cost-performance Pareto | Entirely OpenAI; DeepSeek v4.1 Flash only at the very low end | [web: semianalysis.com, 1×] |
| Fable 5.2 cost / tokens per task | ~$88, ~1.23M output tokens; 1.9x Astra's cost, 3.9x its output tokens | [web: semianalysis.com, 1×] |
| Materials science | Astra 41.3% vs Fable 21.8% vs Sol 25.8%; Fable ~2x Astra cost and 3.7x tokens; Sol ~$8 vs Fable ~$79 per task | [web: semianalysis.com, 1×] |
| Finance (partial grading) | Opus 5.5 54.6%, Fable 53.6%, Astra 53.5%; Fable 2.3x Opus tokens, 12x Astra tokens, 6.6x Astra cost | [web: semianalysis.com, 1×] |
| Software engineering | Fable 24.4% vs Sol 15.6% vs Opus 8.9%; Fable ~2.8x Opus cost, ~17x Sol cost; Astra about half Fable's score | [web: semianalysis.com, 1×] |
| RSI | Astra 33.22% vs Fable 24.13% (authors attribute this to Anthropic nerfing) | [web: semianalysis.com, 1×] |
| Legal | Astra is the first model above 0% | [web: semianalysis.com, 1×] |
| Neon GDPx run cost | $15,286 actual; $12,536 at Opus 5.5 cache hit rate (~18% less); $10,403 at Astra's (~32% less) | [web: semianalysis.com, 1×] |
| Google caching update (26 Nov) | +4.5% Neon cache hit rate, ~17–18% bill cut (as stated) | [web: semianalysis.com, 1×] |
| Kimi K3.1 Pro | #1 on Terminal Bench (10% of the AA index); weaker on GDPx; inference via Modal | [web: semianalysis.com, 1×] |
| Custom cyber models | Hinoki HO1 (DeepSeek v4.1 Flash post-train) marginally better than vanilla; two Boundless abliterated models (Kimi K3.1 Pro, DeepSeek v4.1 Flash) slightly worse | [web: semianalysis.com, 1×] |
| Lab tiering (authors' view) | Tier 1: Anthropic, OpenAI. Tier 2: Google. Fighting for 4th: Meta, SpaceX, Moonshot, Alibaba | [web: semianalysis.com, 1×] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Bear Case / §Outstanding Questions ("How durable is the CUDA moat as hyperscaler ASICs mature for inference?").** The thesis bear point leans on "the two best frontier models (Claude 4.5 Opus, Gemini 3) run majority inference on TPU/Trainium." This source challenges the Gemini half for current models. Google is a distant third on GDPx, and its serving stack (prompt caching) costs it about 18–32% on a hard workload, so TPU's ~70% cost-per-token hardware gain is not reaching Gemini's delivered cost per task. OpenAI holds the Pareto frontier. Analyst caveat: the source does not say which silicon each lab serves on. OpenAI's own planned GPU-to-XPU shift (thesis bear point, 17 Nov, Damnang 2028) is untouched, and Anthropic (Trainium/TPU) is still tier one. Net: a partial challenge to the "frontier runs on ASICs" framing, not a rebuttal. **Supports** the §Bull Case leg "hyperscaler capex cycle extends… on agentic AI… inference scaling demand." Hard-task performance is bought with heavy test-time compute (1.23M output tokens per task, subagents, highest reasoning), and the authors still see large headroom (top score 19%). It **mildly challenges** the Bull Case "open-source proliferation… Jevons" leg. Chinese and open models trail more on GDPx than on popular indices (Kimi is benchmaxxed), so frontier token spend concentrates at two US labs, a concentration-risk angle for NVDA's customer book.
- **[[Theses/SPCX - SpaceX]] §Key Non-consensus Insights (AI leg priced as a frontier lab) and §Outstanding Questions (does the Cursor deal turn the AI segment into application-layer attach?).** This confirms the 4 Nov "compute has not yet bought model rank" Log entry. SpaceX is in the "fighting for 4th" group and has no top-six score on either board. The source does not name a Grok version or give a score, so this is a ranking signal only. It touches no SPCX Conviction Trigger, since those are nameplate, CSA and Connectivity-margin based.
- **[[Theses/CRWD - CrowdStrike Holdings]] §Key Non-consensus Insights ("12–24 month agentic-AI lead") and §Bear Case (competitive collapse of the agentic lead).** New vector: frontier labs are tightening cyber safety classifiers, and SemiAnalysis says getting unmitigated cyber access is "extremely non-trivial." That pushes offensive and defensive cyber automation toward domain post-trains (Hinoki HO1) and open models, which "never refused any of our cyber tasks." Read one way, it lowers the odds that a frontier lab ships a general cyber agent that commoditises Charlotte AI. Read the other way, it opens cyber to unrestricted open-weight tools on both sides of the attacker/defender line. The source is silent on CRWD, so this is an analyst read and low-signal for the thesis. No CRWD Conviction Trigger is touched.
- **Low-signal caveat.** Every figure is single-source, from a benchmark SemiAnalysis owns and is commercialising (it is hiring for GDPx and working with labs on release benchmarking). The leaderboards themselves are images that were not captured. Treat the rank order as SemiAnalysis's view, not independent consensus.
- **Mental-model triggers (for $sync):** *Lens – Automation & AI Readiness*: capability is spiky by domain, and finance, legal, chip design and materials are now non-zero but low, so automation readiness differs sharply by vertical. *Lens – Value Layer Monopoly*: the model layer is not commoditising at the frontier (two-lab tier, a 2x score gap to Google's best on the main board), which keeps pricing power with the leading labs rather than spreading it to open models.

## Source Excerpts

- "Opus 5.5—the highest-scoring model on release day—scored just 12% on GDPx."
- "Either way, OpenAI is the current king of GDPx."
- "In terms of the overall AI race, we believe Anthropic and OpenAI are still clearly in a tier of their own. Google is a distant third, but also deserves its own tier. Meta, SpaceX, Moonshot, Alibaba, etc. are all fighting for 4th."
- "Running Neon on GDPx cost us $15,286. Had Neon matched Opus 5.5's cache hit rate, that bill would have been $12,536, about 18% less. At 6.2 Astra's cache hit rate, it would have been $10,403, about 32% less."
- "At $88 and 1.23M output tokens per task, Fable 5.2 costs 1.9x as much as 6.2 Astra and uses 3.9x as many output tokens, for a lower score."
- "We attribute this to OpenAI RLing the model extremely hard and very far while having poor SFT data."
- "From here on out, the majority of users will be better off using models from different providers for these select domains."
