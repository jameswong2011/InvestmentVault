---
date: 2026-10-05
tags: [research, ai-infrastructure, ai-labs, nvda, nbis, spcx]
sector: 'AI Infrastructure / AI Labs'
ticker: NVDA
source: 'https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x'
source_type: deep-dive
propagated_to: [NVDA, NBIS, SPCX, AVGO, SNDK, 000660]
---

# Anthropic Subscriptions Offer 5x+ More Value vs OAI

Pub: SemiAnalysis (paid) · Posted 2026-10-05 · Chart figures read from the article's embedded SemiAnalysis Tokenomics Model graphics.

## Thesis Delta

Consensus models AI-lab compute demand as lab revenue divided by an API-implied revenue per MW (roughly $100M/MW for Anthropic), and treats subscriber token demand as exogenous growth. This source implies two things the market under-weights. First, Anthropic's subscriptions eat ~42% of inference compute for ~10% of revenue, so each revenue dollar pulls ~1.5x more MW than API math implies (blended ~$67M/MW, not ~$103M/MW). That is bullish for raw GPU/neocloud MW demand per lab dollar ([[Theses/NVDA - Nvidia]], [[Theses/NBIS - Nebius Group]]). Second, that ~42% slice is discretionary. Labs can cut it overnight with a silent meter change, and OpenAI just halved its $200 plan. So a large part of "inference demand" is a subsidy policy, not end-demand. When compute gets tight, it is the first tranche to be repriced away. This is the low-yield, flexible bottom of the Anthropic spending waterfall flagged in [[Research/2026-10-07 - Insight Surface Scan]]. Conviction-trigger touch (flag only, no status change): NVDA/NBIS inference-demand triggers should be read net of subscription-limit policy. For [[Theses/SPCX - SpaceX]], Cursor (now SpaceX-owned) prices its own Composer and Grok 4.7 models ~6x more generously than third-party models. That shows the first-party-model margin logic now drives the Cursor channel.

## Summary

SemiAnalysis argues that you cannot model lab financials without modeling subscription limits. Subscriptions are heavily subsidized customer-acquisition tools, so their effect on compute and margins is far bigger than their share of revenue. In SemiAnalysis's rough numbers, Claude subscriptions are 10% of Anthropic revenue but 41.7% of inference compute. They earn ~$16M revenue per MW at ~50% gross margin, against ~$102.9M per MW at ~92% for the API, which drags blended revenue per MW down by ~$36M. The authors also note OpenAI is more subscription-heavy than Anthropic, so the effect is larger there.

The core analytical move is to stop valuing a plan in isolation. A subscription grants hidden "credits." Each (model, token type) pair burns credits at its own rate, and those credit ratios differ sharply from API price ratios. So a plan's API-equivalent value only makes sense for a full (plan, model, workload) tuple. The same $200 Claude Max 20x plan is worth ~$2.5K–$12.5K a month depending on model and workload. Labs change limits publicly with promos and launches, and silently by tweaking credit costs. SemiAnalysis therefore re-measures every (plan, model, token type) daily in a new Subscriptions Dashboard. It covers Anthropic, OpenAI, Meta, SpaceXAI, Cursor, Cognition, Z.ai, MiniMax and Moonshot. While building it, SemiAnalysis caught a provider running an "extremely tiny" A/B test with ~20% lower limits on one of three identical accounts. That is direct proof that limits move without notice.

The headline finding: on the mid-tier "daily driver" models, Claude Opus 5.5 gives ~5x the API-equivalent value of GPT-6.1 Sol at every price point ($20/$100/$200). The gap persists, at ~2.8x, even on raw tokens, where Sol's cheaper per-token price would favor OpenAI. On flagships, GPT-6 Astra and Claude Fable 5.1 look similar per plan. But Fable is capped at 50% of the plan's limit, which leaves the other half for Opus or Sonnet. OpenAI's 29 September change halved the $200 Pro plan's tokens for every model tier and added a $500 tier. Old $200 buyers are grandfathered to 29 October. The cut flattened OpenAI's per-dollar value across Pro 100/200/500. Anthropic already offered flat per-dollar value across all tiers. The authors conclude the old belief that OpenAI is the generous plan for indie developers is no longer true. Pro plans having no 5-hour window is the only real offset, and it does not close a ~4x gap.

On margins, the two labs take different routes to cutting subsidies. Anthropic shrinks API-equivalent value as model tiers climb. Sonnet and Opus are near-identical, but Fable is ~5x less generous, so Fable-heavy use already earns software-like subscription margins. OpenAI took the "nuclear option" of cutting everything to roughly Fable-level value. It mostly escaped backlash thanks to DevDay news flow and grandfathering. Neither lab fully passes API price cuts through to subscribers. Chinese lab plans are still subsidized but vary widely by model. First-party plans beat third-party wrappers (Cursor, Cognition/Devin) by a wide margin. Anthropic's subscription margins are probably higher than those wrappers' even though its limits are 9x+ more generous, which is "the power of owning the models."

## Framework / Mental Model

**(Plan, model, workload) tuple valuation with meter-step limit measurement**

1. **Components.** Token types: uncached input, cache write, cache read (cached input), and output. Each is measured separately because plans price them at different ratios than the API does. Meters: the 5-hour and 7-day windows, plus model-specific meters (for example, Fable's separate weekly cap). Workload shape: SemiAnalysis's own September agentic mix of 0.4% input, 96.6% cached input, 2.6% cache writes and 0.3% output. The chat mix is 2% / 75% / 13% / 10%.
2. **Isolation experiments.** Each experiment repeats a prompt that maximizes one token type. Input runs use a *War and Peace* passage with a random tag, so nothing caches. Cache-write runs mark the prompt cacheable with a fresh tag each time. Cache-read runs use a fixed tag. Output runs use a technical essay, because models refuse mechanical "repeat X" prompts.
3. **Meter-step rate.** Meters move in fixed units, so one request often does not register. SemiAnalysis logs cumulative tokens at each meter tick, drops the partial first and last steps, and divides meter movement by tokens over complete steps. Each step can be off by one request, so they keep adding steps until the range is within ±5%. Fixed per-request instruction overhead is subtracted using the other measured rates. If 500M cache-read tokens do not move the meter, cache reads are treated as free.
4. **Window → month → dollars.** Each rate is converted to "% of limit per MTok," then to tokens per window. The month is bound by the weekly caps, not the 5-hour window. The % of monthly limit is priced in plan dollars (1% of a $200 plan = $2). Tokens are blended by the workload shape and multiplied by blended list API price to get the API-equivalent value.
5. **Application.** Compare labs on "API value per $1 of fee," and cross-check on tokens per dollar when a model is unusually cheap or expensive at list price. Implied subscription gross margin is a function of utilization, assuming a 92% API gross margin. The key output is the *breakeven utilization*: the share of the limit a subscriber can use before the plan becomes gross-margin negative.

## Evidence

**Anthropic unit economics (rough)** [1×: SemiAnalysis Tokenomics Model]

| Segment | Share of compute | Share of revenue | Revenue/MW | Gross margin |
|---|---|---|---|---|
| Subscription | 41.7% | 10.0% | ~$16M | ~50% |
| API | 58.3% | 90.0% | ~$102.9M | ~92.2% |
| Blended | — | — | ~$66.7M | ~88.0% (compute COGS ~$8M/MW) |

**Worked example — Claude Max 20x ($200) on Opus 5.5, agentic** [1×: SemiAnalysis]

| Token type | % of monthly limit per MTok | Plan $/MTok | API list $/MTok | Implied discount |
|---|---|---|---|---|
| Input | 0.045% | ~$0.089 | $4.00 | ~45x [est.] |
| Cache write | 0.056% | ~$0.112 | $5.00 | ~45x [est.] |
| Cached input | 0.0011% | ~$0.0022 | $0.20 | ~90x [est.] |
| Output | 0.223% | ~$0.446 | $20.00 | ~45x [est.] |
| Blended | — | ~$0.007 | ~$0.41 | → 28.6B tokens/mo = ~$11,726 API value |

**$200 Claude Max 20x by model and workload** [1×: SemiAnalysis]: Sonnet 5.5 is $12,529 agentic (62.6x fee) and $7,009 chat (35.0x). Opus 5.5 is $11,726 (58.6x) and $9,200 (46.0x). Fable 5.1 is ~$2,485 (12.4x) for both, and only half the limit is usable on Fable.

**OpenAI vs Anthropic, agentic, API value per month (x fee)** [1×: SemiAnalysis]

| Tier | GPT-6.1 Sol | Claude Opus 5.5 | Ratio [est.] | GPT-6 Astra | Claude Fable 5.1 |
|---|---|---|---|---|---|
| $200 | $2,084 (10.4x) | $11,726 (58.6x) | ~5.6x | $2,897 (14.5x) | $2,485 (12.4x) |
| $100 | $1,055 (10.6x) | $5,725 (57.3x) | ~5.4x | $1,322 (13.2x) | $1,273 (12.7x) |
| $20 | $211 (10.6x) | $1,178 (58.9x) | ~5.6x | $162 (8.1x) | not offered |

Tokens per month, Sol vs Opus: $200 is 10.2B vs 28.6B (~51M vs ~143M per $); $100 is 5.1B vs 14.0B; $20 is 1.0B vs 2.9B [1×: SemiAnalysis].

**OpenAI 29 Sep cut** [1×: SemiAnalysis; tracking confirmed OpenAI's announcement]: on Pro 200, Astra fell from $5,734 to $2,897 (−49%) and tokens from 3.8B to 1.9B. Sol went from $5,904 (GPT-6 Sol) to $2,084 (6.1 Sol), −65% in value, and tokens from 19.6B to 10.2B (−48%). The new Pro 500 gives Astra $6,955 / 4.6B tokens, +21% vs the old Pro 200 for +150% fee. On Sol it gives $5,386 (−9% value) but 26.3B tokens (+34%). Before the cut, Pro 200 delivered ~29x per $ vs ~13–15x now [1×: SemiAnalysis chart].

**Implied subscription gross margin at 92% API GM** [1×: SemiAnalysis]

| Plan · model | Breakeven utilization | GM @10% | GM @25% | GM @100% |
|---|---|---|---|---|
| Max 20x · Opus 5.5 | 21% | +53% | −17% | −369% |
| Max 20x · Fable 5.1 | >100% | +90% | +75% | +1% |
| Max 5x · Fable 5.1 | 98% | +90% | +75% | −2% |
| ChatGPT Pro 200 · Astra | 86% | +88% | +71% | −16% |
| ChatGPT Pro 200 · 6.1 Sol | >100% | +92% | +79% | +17% |
| ChatGPT Pro 500 · Astra | 90% | +89% | +72% | −11% |

At a "realistic" ~20% average utilization, Opus vs Fable maxing implies ~6% vs ~80% GM [1×: SemiAnalysis].

**API price cut vs token-limit response** [1×: SemiAnalysis]: Opus 5→5.5 cut the blended price −46% ($0.75→$0.41/M). Tokens rose +51% on Pro, +20% on Max 5x and +25% on Max 20x, so API value still fell −18% / −35% / −32%. Fable 5→5.1 cut −48%, with tokens +1–4% and value −46/−47%. GPT-6 Sol→6.1 cut −32%, with tokens +5–19% and value −19% to −29%.

**Chinese labs (agentic, value x fee)** [1×: SemiAnalysis]: Z.ai GLM-5.3 runs from 7.7x (Lite $18) to 11.6x (Max $168, $1,942), and GLM-5.3-Flash only 1.3–2.0x. MiniMax-M3 runs from 19.4x (Plus $22) to 23.4–23.7x (Max $55 / Ultra $132, 43.4B tokens). Kimi K3 runs from 2.5x (Plus $19) to 6.7x (Ultra $199). Value per dollar rises with tier. The average is a bit under OpenAI's ~12x.

**First vs third party, Claude models (value x fee)** [1×: SemiAnalysis]: Anthropic gives ~57–63x on Opus/Sonnet and ~12–13x on Fable. Cursor gives 2.3x (Pro $20), 1.9x (Pro+ $60) and 2.5x (Ultra $200, $507/mo). Devin gives 4.2–5.9x (Pro $20) and 6.3–6.7x (Max $200). OpenAI on Devin gives 7.7–8.7x, against 13–15x on ChatGPT for GPT-6. On Cursor Ultra ($200), Composer 2.5 and Grok 4.7 share one allowance worth $3,041 (15.2x). That is 14.0B Composer tokens or 5.4B Grok 4.7 tokens. Third-party models draw on a smaller allowance: Claude $507 (2.5x), and the prior-gen GPT-5.6 Sol $648 (3.2x). OpenAI's newest models are no longer on Cursor after the SpaceX acquisition.

## Contradiction Check

- **[[Theses/NVDA - Nvidia]], inference-demand leg / Conviction Triggers on lab compute demand (verify exact trigger text at /sync).** This supports *more* MW per lab revenue dollar than API-based models assume, since ~42% of Anthropic inference compute serves ~10% of revenue. It also challenges any assumption that token growth is purely end-demand. OpenAI's 29 Sep cut halved Pro 200 tokens. If that is a capacity-rationing signal, it confirms compute scarcity, which supports NVDA. If it is a margin-repair signal, demand from the subsidized tranche is elastic to lab profitability. Net: neutral to mildly supportive on scarcity, with a new falsifier. Watch whether Anthropic follows with Opus limit cuts. Open question: does the subsidy shrink as model serving costs fall?
- **[[Theses/NBIS - Nebius Group]] and the 2026-10-07 "Anthropic spending waterfall / neocloud flexible tier" insight.** This is direct support. Subscription compute is the lowest-yield workload (~$16M/MW vs ~$103M/MW API) and the most policy-elastic. If neoclouds are the marginal or flexible capacity tier, their utilization is exposed to exactly this tranche. Contract structure (take-or-pay vs on-demand) matters more than headline token growth. The thesis assumption that lab demand is uniformly sticky needs a haircut for the subscription slice.
- **[[Theses/SPCX - SpaceX]], SpaceXAI / Cursor distribution assumption.** Cursor now sells its own models (Composer, Grok 4.7) at 15.2x per dollar, against 2.5x for Anthropic models. That is consistent with SemiAnalysis's point that wrapper margins only work when you own the model. OpenAI pulling its newest models from Cursor raises dependence on Anthropic plus in-house models. This is mildly supportive of the vertical-integration case but flags channel risk. The article gives no SpaceXAI subscription numbers (dashboard only).
- **Second-order, weak match.** Agentic usage is 96.6% cache reads, and plans discount cache reads ~90x vs API. Subscription economics therefore hinge on cheap KV-cache serving, which is a memory/storage-tier argument relevant to [[Theses/SNDK - SanDisk]] and [[Theses/000660 - SK Hynix]]. This is an inference, not a source claim. [[Theses/AVGO - Broadcom]] (Anthropic TPU) is only indirectly touched through Anthropic's revenue/MW.
- **Caveats.** All figures are single-source SemiAnalysis estimates at list prices. Token efficiency per task is unmeasured, and SemiAnalysis rejects Artificial Analysis benchmarks as unrepresentative. API-equivalent value overstates "value" when list prices are themselves off-market. Limits change silently, so this is a snapshot as of 5 Oct 2026. No conviction or status change is proposed.

## Source Excerpts

- "Despite being just 10% of overall revenue, subscriptions can take up over 40% of inference compute and lower blended revenue per MW by ~$36M."
- "It doesn't make sense to say a plan is worth $X in isolation—you need to consider the full (plan, model, workload) tuple."
- "Anthropic would likely already have software like margins on their subscription plans if everyone only used Fable."
- "Anthropic's subscription margins are likely much higher than both Cursor and Cognition despite offering 9x+ more generous limits."
