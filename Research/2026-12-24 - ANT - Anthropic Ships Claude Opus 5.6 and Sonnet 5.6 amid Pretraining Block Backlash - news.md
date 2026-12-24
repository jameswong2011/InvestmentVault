---
date: 2026-12-24
tags: [research, frontier-ai-model-labs, ANT]
sector: Frontier AI Model Labs
ticker: ANT
source: 'https://siliconangle.com/2026/12/21/anthropic-ships-claude-opus-5-6-and-sonnet-5-6-amid-backlash-over-its-pretraining-block/'
source_type: news
propagated_to: [ANT]
---

# Anthropic Ships Claude Opus 5.6 and Sonnet 5.6 amid Backlash over Its Pretraining Block

## Thesis Delta

Consensus assumes the frontier premium is being competed away, with GPT-6 Astra leading GDPx at lower cost per task and Gemini 4 Neon leading a real-developer benchmark ([[Theses/ANT - Anthropic]] §Bear Case, "The frontier premium erodes from two sides"), and that Anthropic's safety restrictions are a net cost to developer adoption; this source implies that, on Anthropic's own coding and agentic evaluations, the new workhorse Opus 5.6 leads both rivals while list prices stay flat from the previous generation, and that the much-criticised pretraining block is narrower than the backlash suggests, since it routes flagged work to the still-available Opus 5.5 and is expected to touch fewer than 0.1% of sessions. The counterweight is that every capability figure here is company-reported, the article carries no usage, revenue or churn data, and Anthropic chose to ship the contested restriction with the model rather than soften it.

## Summary

SiliconANGLE (Duncan Riley), published 21 December 2026 according to the date in its URL, reports that Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6, updated versions of its high-end and midsized large language models, pitched at coding, analysis and design work. According to the company, the general release of Opus 5.6 was held back until its safeguards could be strengthened. The model arrives alongside a block on pretraining research that has drawn a backlash since it was announced the previous week. That announcement and the backlash are already covered in [[Research/2026-12-21 - ANT - Anthropic Restricting AI Research Safety or Kneecap Competitors - News]] (TechCrunch, 19 December). What is new here is the launch itself: the capability claims, the pricing, the scope and mechanics of the safeguards as shipped, and Anthropic's first response to the criticism after shipping.

On capability, the article lists better vision and spatial awareness, stronger front-end web development and more accurate reading of dense charts and documents for Opus 5.6 over Opus 5.5. Although it was not trained as an image or video model, Opus 5.6 can create both by writing code. The benchmark figures are all Anthropic-reported. On FrontierCode 2.0, Opus 5.6 scored 57.6%, ahead of OpenAI's GPT-6.3 Astra at 44.1% and Google's Gemini 4 Neon at 46.2%. Its 73% on Terminal-Bench 4.1 put it ahead of GPT-6.3 Astra's 67.3%. At high effort, according to Anthropic, Opus 5.6 matches Astra's best result on the Artificial Analysis Intelligence Index for about a third of the cost. Sonnet 5.6 is now the default model for users on Claude's free plan. It is described as more dependable on high-volume work, and it reached 47% on FrontierCode 2.0 where Sonnet 5.5 managed 15% at medium effort. Both models support Claude 3D Builds, a new artifact type for designing 3D models that can be refined before export for building or 3D printing. Both are also rolling out in Claude Duet, the proactive AI agent Anthropic took out of research preview this month.

On safeguards, the article sets out three layers. Without safeguards, Opus 5.6 meets the CB-2 threshold in Anthropic's Responsible Scaling Policy, which covers providing scarce expertise toward a novel chemical or biological weapon. Users are notified when biology requests that trip the company's classifiers are redirected to older models. A new classifier now handles most research in cryptography, number theory, complexity theory and quantum algorithms, passing those requests to Opus 5.5 or Sonnet 5.5. The most contentious safeguard applies to Opus 5.6 alone. It is a separate classifier designed to block research on pretraining large language models, and it routes work on pretraining data, tokenizers, architectures, optimizers and scaling to Opus 5.5. Anthropic expects it to affect fewer than 0.1% of sessions, and fine-tuning and traditional machine learning research are not meant to be caught.

The backlash has been led by developers and researchers since co-founder Sam McCandlish announced the block on Friday. Many have called it anticompetitive, and some have pointed out that Anthropic's own researchers are not subject to it. Hugging Face CEO Clément Delangue called the move "a very bad decision that makes the world much more unsafe," arguing that it speeds up the concentration of extreme power and capabilities in fewer hands. Anthropic acknowledged the criticism in the launch announcement but said it continues to believe that blocking external pretraining research is the right call. On the argument that its own research should face limits too, it pointed to its decision to delay its own next major pretraining run by at least six weeks. Pricing is unchanged from the previous generation: $4 per million input tokens and $20 per million output tokens for Opus 5.6, and $2 and $10 for Sonnet 5.6. Both are available on the Claude Platform and through Amazon Web Services, Google Cloud and Microsoft Foundry, as well as in the Claude apps on all paid plans. A faster mode for Opus 5.6 is offered on Google Cloud at double the standard rates.

## Evidence

### Model launch and positioning

| Item | Detail | Provenance |
|---|---|---|
| Article publication | 21 December 2026 (URL date); body says Anthropic released the models "today" | [web: siliconangle.com] |
| Models released | Claude Opus 5.6 (high-end) and Claude Sonnet 5.6 (midsized) | [web: siliconangle.com] |
| Target workloads | Coding, analysis and design work | [web: siliconangle.com] |
| Release timing | General release of Opus 5.6 held back until safeguards could be strengthened (company) | [1×: siliconangle.com, citing Anthropic] |
| Opus 5.6 improvements over Opus 5.5 | Better vision and spatial awareness; stronger front-end web development; more accurate reading of dense charts and documents; can create images and video by writing code | [web: siliconangle.com] |
| Sonnet 5.6 positioning | Default model for Claude free-plan users; "more dependable on high-volume work" | [web: siliconangle.com] |
| New product surfaces | Claude 3D Builds artifact type (both models); Claude Duet proactive agent, out of research preview this month | [web: siliconangle.com] |

### Benchmarks (Anthropic-reported)

| Benchmark | Opus 5.6 | Comparator | Provenance |
|---|---|---|---|
| FrontierCode 2.0 (coding) | 57.6% | GPT-6.3 Astra 44.1%; Gemini 4 Neon 46.2% | [1×: siliconangle.com, Anthropic-reported] |
| Terminal-Bench 4.1 (agentic coding) | 73% | GPT-6.3 Astra 67.3% | [1×: siliconangle.com, Anthropic-reported] |
| Artificial Analysis Intelligence Index | Matches Astra's best result at high effort, for about a third of the cost (company claim) | GPT-6.3 Astra | [1×: siliconangle.com, citing Anthropic] |
| FrontierCode 2.0, Sonnet generation-on-generation | Sonnet 5.6 47% | Sonnet 5.5 15% at medium effort | [1×: siliconangle.com, Anthropic-reported] |

Derived gaps [est.], computed from the figures above: Opus 5.6 leads GPT-6.3 Astra by 13.5 points and Gemini 4 Neon by 11.4 points on FrontierCode 2.0, and leads GPT-6.3 Astra by 5.7 points on Terminal-Bench 4.1. Sonnet 5.6's FrontierCode 2.0 score is 32 points above Sonnet 5.5's and 10.6 points below Opus 5.6's. The article does not state the effort level for the Opus 5.6 FrontierCode or Terminal-Bench figures, and it gives no Gemini score on Terminal-Bench.

### Pricing and distribution

| Item | Detail | Provenance |
|---|---|---|
| Opus 5.6 price | $4 / $20 per million input / output tokens, unchanged from previous generation | [web: siliconangle.com] |
| Sonnet 5.6 price | $2 / $10 per million input / output tokens, unchanged from previous generation | [web: siliconangle.com] |
| Channels | Claude Platform; Amazon Web Services; Google Cloud; Microsoft Foundry; Claude apps on all paid plans | [web: siliconangle.com] |
| Faster Opus 5.6 mode | Offered on Google Cloud at double the standard rates | [web: siliconangle.com] |

Cross-check against the vault, not the article: [[Sectors/Frontier AI Model Labs]] §Flagship model families lists Opus 5.5 (released 22 September 2026) at $4 / $20 per million tokens, which is consistent with the article's "unchanged from the previous generation". The sector table lists Gemini 4 Neon at $3 / $15, below Opus 5.6's $4 / $20.

### Safeguards as shipped

| Safeguard | Scope and behaviour | Provenance |
|---|---|---|
| CB-2 threshold | Without safeguards, Opus 5.6 meets CB-2 in the Responsible Scaling Policy: providing scarce expertise toward a novel chemical or biological weapon | [web: siliconangle.com] |
| Biology redirect | Users notified when biology requests tripping classifiers are redirected to older models | [web: siliconangle.com] |
| Mathematics/cryptography classifier | Handles most research in cryptography, number theory, complexity theory and quantum algorithms; passes requests to Opus 5.5 or Sonnet 5.5 | [web: siliconangle.com] |
| Pretraining-research classifier | Opus 5.6 only; routes work on pretraining data, tokenizers, architectures, optimizers and scaling to Opus 5.5 | [web: siliconangle.com] |
| Expected reach of pretraining block | Fewer than 0.1% of sessions (company expectation) | [1×: siliconangle.com, citing Anthropic] |
| Exclusions | Fine-tuning and traditional machine learning research not meant to be caught | [web: siliconangle.com] |

### Backlash and Anthropic's response

| Item | Detail | Provenance |
|---|---|---|
| Block announced | By co-founder Sam McCandlish on Friday (18 December 2026, per the 21 December note) | [web: siliconangle.com] |
| Critics | Developers and researchers; many call it anticompetitive; some note Anthropic's own researchers are not subject to it | [web: siliconangle.com] |
| Named critic | Hugging Face CEO Clément Delangue, replying to McCandlish on X | [web: siliconangle.com] |
| Company stance at launch | Acknowledged criticism; continues to believe blocking external pretraining research is the right call | [web: siliconangle.com] |
| Answer to internal-exemption critique | Pointed to delaying its own next major pretraining run by at least six weeks | [web: siliconangle.com] |

## Contradiction Check

**Capability leadership and Insight #3.** [[Theses/ANT - Anthropic]] §Key Non-consensus Insights, Insight #3, holds that per-step reliability compounds over long agent tasks, so willingness to pay is convex in capability and the frontier keeps the dollars even when open-weight models win the tokens. The Opus 5.6 figures support the capability-lead half of that claim on coding: 57.6% on FrontierCode 2.0 against 44.1% for GPT-6.3 Astra and 46.2% for Gemini 4 Neon, and 73% against 67.3% on Terminal-Bench 4.1 [1×: siliconangle.com, Anthropic-reported]. Insight #3's first confirming observable names Terminal-Bench among the long-horizon agentic evaluations on which the gap to the best open-weight model should hold at 10 points or more through H1 2027. This article gives no open-weight comparator, so it does not test that observable directly. It does push back on the §Bear Case bullet "The frontier premium erodes from two sides", which says GPT-6 Astra leads GDPx at lower cost per task and Gemini 4 Neon leads a real-developer benchmark. On these two coding tests, a GPT-6.3 Astra trails the new Opus, and on Anthropic's account Opus 5.6 matches Astra's best Artificial Analysis Intelligence Index result at high effort for about a third of the cost. The limits are significant. All comparisons are vendor-reported, the benchmarks are coding-specific rather than the broader GDPx, and the GPT-6.3 Astra version is newer than the GPT-6 Astra named in the thesis, so the article does not settle the GDPx comparison. Inference: a mid-cycle point release (Opus 5.5 to 5.6) that widens coding leads is consistent with Anthropic still extracting capability gains between frontier pretraining runs, which bears on §Outstanding Questions, "What does the pretraining delay cost?". The article does not say whether Opus 5.6 came from a new pretraining run.

**Pricing and the premium.** Pricing is unchanged at $4 / $20 for Opus 5.6 and $2 / $10 for Sonnet 5.6. That cuts against the bear-case path in which the premium tier must cut 30–50% to hold share, and it is relevant to §Outstanding Questions, "How much of the growth is price and how much is volume?", which records blended Opus token prices falling ~46% between Opus 5 and Opus 5.5. The article gives list prices only. It says nothing about blended realised prices, discounts or concessions, so flat list prices do not rule out continued realised-price pressure. The Sonnet 5.6 jump on FrontierCode 2.0, from 15% to 47%, and its role as the free-plan default are relevant to §Outstanding Questions, "What does the marginal token earn after channel fees and free-tier compute?": a stronger free-tier model could raise free-tier inference cost, but the article gives no cost or usage data. The Google Cloud faster mode at double standard rates is a premium-priced speed tier, which is consistent with willingness to pay for performance, though the article gives no uptake.

**Developer trust and the pretraining block.** The 21 December Risks bullet "Developer-trust backlash to pretraining-research blocks (added 2026-12-21)" in [[Theses/ANT - Anthropic]] §Risks recorded sentiment only (291 of 374 tallied posts against) and noted that users would be told and could fall back to an older model. This article adds operational detail. The block routes flagged work to Opus 5.5, it is expected to affect fewer than 0.1% of sessions, and fine-tuning and traditional machine learning research are not meant to be caught. It also adds Anthropic's decision to ship the block unchanged after a week of criticism. Inference: if the company's fewer-than-0.1% estimate holds, the direct commercial cost through blocked sessions is small, and the larger exposure is reputational and regulatory, through developer sentiment and antitrust framing. The fewer-than-0.1% figure is Anthropic's own expectation, not a measured rate, and McCandlish had earlier conceded the blocks "may flag some work we didn't mean to block", as recorded in the 21 December note. The §Bear Case bullet "Capability gets withheld, by choice or by the state" lists the pretraining delay and the refusal of mathematics that could break encryption. The new mathematics/cryptography classifier, which passes most research in cryptography, number theory, complexity theory and quantum algorithms to Opus 5.5 or Sonnet 5.5, is a further instance of capability withheld from external users. The §Management and culture swing variable, "whether safety-driven decisions start to cost share", remains untested because the article has no adoption data.

**Pretraining delay.** Anthropic's answer to the internal-exemption critique, that it delayed its own next major pretraining run by at least six weeks, is the same delay already recorded in §Outstanding Questions, "What does the pretraining delay cost?". It is not a new concession. Inference: pointing to a delay already taken, rather than offering new limits on internal use, suggests the company does not plan to extend restrictions to its own researchers.

**Conviction-trigger touches (flag-only).** No pre-registered trigger in [[Theses/ANT - Anthropic]] §Conviction Triggers is met. The third → LOW trigger needs an open-weight model within 3 points of Anthropic's best public model on a long-horizon agentic benchmark for two consecutive releases and a top-tier list-price cut of 30% or more within a quarter. The article reports neither; list prices are unchanged. The second → HIGH trigger (licensed or certified deployment in regulated industries) and the → CLOSE triggers (government control of access; hyperscaler withdrawal) are not addressed. Cloud availability on AWS, Google Cloud and Microsoft Foundry is consistent with continued hyperscaler distribution but is not evidence on marketplace priority. No conviction or status change is proposed.

**Mental-model triggers.** `Generalist [G-13] · expectations investing`: the thesis names revenue per dollar of compute as the single operating variable. A coding lead at unchanged list prices supports the price-and-mix side of that variable, but only through vendor benchmarks. `Generalist [G-6] · pricing power`: unchanged list prices alongside a reported capability lead are consistent with pricing power in the coding workhorse tier, while the Value Layer Monopoly §2 political/geopolitical ceiling is relevant to the anticompetitive framing of the pretraining block, which could attract scrutiny. `Management & Culture` revealed behaviour: shipping a contested restriction unchanged is another costly-to-fake safety decision, and its cost to share is still unmeasured.

## Source Excerpts

> "According to the company, the general release of Opus 5.6 was held back until its safeguards could be strengthened."

> "On FrontierCode 2.0, a coding benchmark, Opus 5.6 scored 57.6%, ahead of 44.1% for OpenAI Group PBC's GPT-6.3 Astra and 46.2% for Google LLC's Gemini 4 Neon."

> "At high effort, according to Anthropic, Opus 5.6 matches Astra's best result on the Artificial Analysis Intelligence Index for about a third of the cost."

> "Sonnet 5.5 managed 15% on FrontierCode 2.0 at medium effort, where the new midsize model reached 47%."

> "Without safeguards, Opus 5.6 meets the CB-2 threshold in Anthropic's Responsible Scaling Policy, which covers providing scarce expertise toward a novel chemical or biological weapon."

> "Anthropic expects the classifier to affect fewer than 0.1% of sessions. Fine-tuning and traditional machine learning research are not meant to be caught by it."

> "Many have called it anticompetitive. Some have also pointed out that Anthropic's own researchers are not subject to it."

> "a very bad decision that makes the world much more unsafe" — Clément Delangue, Hugging Face CEO

> "Anthropic acknowledged the criticism in today's announcement but said it continues to believe that blocking external pretraining research is the right call."

> "Pricing is unchanged from the previous generation, at $4 per million input tokens and $20 per million output tokens for Opus 5.6 and $2 and $10 for Sonnet 5.6."

> "A faster mode for Opus 5.6 is offered on Google Cloud at double the standard rates."
