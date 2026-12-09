---
date: 2026-12-09
tags: [research, neoclouds, GPU-as-a-Service, NBIS, CRWV, NVDA]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://explainx.ai/blog/crusoe-cloud-gpu-price-increase-h200-5-40-h100-4-50-b300-9-90-december-2026'
source_type: news
title: 'Crusoe Cloud GPU Price Increase: H200 $5.40, H100 $4.50, B300 $9.90 (December 2026)'
propagated_to: [NBIS, CRWV, NVDA]
---

# Crusoe Cloud GPU Price Increase: H200 $5.40, H100 $4.50, B300 $9.90 (December 2026)

## Thesis Delta

Consensus still prices the neocloud trade, and CoreWeave's DDTL credit in particular, on a "GPU glut" path in which Hopper rental rates keep deflating toward cash cost as Blackwell and Rubin arrive. This source shows the opposite on a private peer's public rate card: Crusoe reported raising on-demand list rates 10–26% on its scarce Nvidia chips, effective 1 December 2026, with the largest percentage rise (+26%) landing on the three-year-old Hopper H200 and +15% on the H100. For [[Theses/NBIS - Nebius Group]] this is incremental support for the pricing-power leg (signed band above the ~$3.35 legacy Microsoft rate) but it does not touch the Q3 active-power binary; for [[Theses/CRWV - CoreWeave]] it bears directly on the HIGH-trigger conjunct "first Hopper cluster re-rent >70% of original contracted rate" and argues the 50–70% spot-decline premise in insight #2 is stale at the list-price layer. Conviction-trigger touches (flag only, for /sync): CRWV → HIGH conjunct #2 (Hopper re-rent), directional support, not satisfied; NBIS → none directly.

## Summary

explainx.ai reported on 8 December 2026 that Crusoe Cloud's on-demand GPU prices now sit 10% to 26% higher on its most in-demand chips: the H200 at $5.40 per GPU-hour, the H100 at $4.50 and the B300 at $9.90. The article is careful about provenance and splits its claims into three layers. The current rates are confirmed on Crusoe's own pricing page. The prior rates ($3.90 H100, $4.29 H200, $8.96 B300) and the 1 December 2026 effective date come from a third-party tracker, PricingSaaS Pulse, which compared captures of the page from 2 and 9 November 2026 and logged "GPU on-demand hikes effective Dec 1, 2026"; Pulse's history also has a 6 December entry recording the raise. Crusoe itself published no announcement or blog post that the author could find, and Pulse's 7 December capture still showed an H100 at $3.90, which conflicts with the 1 December date. The piece therefore labels this a tracker-reported change confirmed on the vendor page, not a company statement. Crusoe also newly listed the B200 at $8.50 (previously contact-sales), kept A100, L40S and MI300X unchanged, and moved Self-Serve Deployment rates up as well (H200 $6.00 to $7.50, H100 $5.50 to $6.30, B200 $9.65 to $10.20, MI355X $7.70 to $8.20).

The mechanism the article proposes is scarcity pricing by chip vintage. Neoclouds such as Crusoe, Nebius and CoreWeave exist because hyperscalers could not supply enough Nvidia capacity to every AI team; when AI demand rises faster than chip supply, these providers have pricing power. A provider that is full on H200 and B300 earns more per hour by raising list rates, and can steer lighter workloads to older cards that would otherwise sit idle, so Hopper and Blackwell are being repriced upward while A100/L40S stay flat. The author places the move in a broader pattern it has covered since the summer: AWS Capacity Blocks rising in October, two Nebius rental increases (one of 20%), CoreWeave re-pricing older Nvidia GPUs 30–50% higher, and index-based reports of H100 rental rises and record B300 rates. The argument is that when many providers move at once, the cause is demand outrunning supply, not one company's pricing choice.

The scope of the claims is deliberately narrow. Every figure is a list on-demand price, not a contract price; the article stresses that contract customers often pay less, spot is priced separately, prices vary by region, term and interconnect, and a tracker capture shows only what a public page displayed on a given day. It explicitly warns analysts not to read one vendor's list price as the market, because list, contract and index prices measure different things. It notes that Crusoe has changed prices several times in the last 90 days, in both directions for different products, and that no source forecasts whether prices fall again. It also points out a counter-current: hosted inference token prices have fallen sharply (citing an 83% OpenRouter token-price drop), so for many workloads renting a model by the token is now cheaper than renting the GPU, unless utilization is high and steady.

The article closes with practical guidance for buyers (re-run cost models, compare spot/on-demand/reserved, right-size to A100 or L40S where possible, ask about 6–12 month "growth-aligned commitments", track cost per outcome) and a watch list: an official Crusoe statement, matching moves from other neoclouds, and whether the $8.50 B200 listing undercuts the B300 enough to pull demand.

## Evidence

| GPU (on-demand, per GPU-hour) | Before (tracker) | Now (Crusoe page) | Change |
| --- | --- | --- | --- |
| Nvidia H100 80GB HGX | $3.90 | $4.50 | ~+15% [web: explainx.ai; tracker: PricingSaaS Pulse] |
| Nvidia H200 141GB HGX | $4.29 | $5.40 | +26% [web: explainx.ai; tracker: PricingSaaS Pulse] |
| Nvidia B300 288GB HGX | $8.96 | $9.90 | +10% [web: explainx.ai; tracker: PricingSaaS Pulse] |
| Nvidia B200 180GB HGX | Contact sales | $8.50 | newly listed [web: explainx.ai] |
| A100, L40S, MI300X | listed | unchanged | no change recorded [web: explainx.ai] |

| Self-Serve Deployment rate | Before | After |
| --- | --- | --- |
| B200 | $9.65 | $10.20 [web: explainx.ai] |
| H200 | $6.00 | $7.50 [web: explainx.ai] |
| H100 | $5.50 | $6.30 [web: explainx.ai] |
| AMD MI355X | $7.70 | $8.20 [web: explainx.ai] |
| B300 | $13.80 (tracker) | Contact sales on page — unreconciled [web: explainx.ai] |

| Monthly list cost (720 hrs, full use) | Before | After | Extra / month |
| --- | --- | --- | --- |
| 1 H100 | $2,808 | $3,240 | $432 [est.: explainx.ai arithmetic] |
| 8 H100 | $22,464 | $25,920 | $3,456 [est.: explainx.ai arithmetic] |
| 1 H200 | $3,089 | $3,888 | $799 [est.: explainx.ai arithmetic] |
| 8 H200 | $24,710 | $31,104 | $6,394 [est.: explainx.ai arithmetic] |
| 1 B300 | $6,451 | $7,128 | $677 [est.: explainx.ai arithmetic] |
| 8 B300 | $51,610 | $57,024 | $5,414 [est.: explainx.ai arithmetic] |
| 64-GPU B300 cluster | — | — | ~$43,000 [est.: explainx.ai arithmetic] |

- Single H200 for a 24-hour day: ~$103 before, ~$130 after [est.: explainx.ai].
- Tracker captures compared: 2 Nov and 9 Nov 2026; Pulse 6 Dec entry records the raise; Pulse 7 Dec capture still shows H100 at $3.90 (conflict) [web: explainx.ai].
- Peer moves cited: Nebius 20% rental increase plus a second hike; CoreWeave older-GPU re-pricing 30–50%; AWS Capacity Blocks rise (October 2026) [web: explainx.ai].
- Counter-current: OpenRouter token prices down ~83% (November 2026) [1×: explainx.ai].

## Contradiction Check

**[[Theses/CRWV - CoreWeave]] — Key Non-consensus Insight #2 (DDTL collateral mechanic) and the HIGH-trigger Hopper re-rent conjunct.** Insight #2 anchors its credit bear case on "GPU spot prices have already fallen 50–70% from peaks" and on second-cycle re-rent compression. A neocloud peer lifting H100 list +15% and H200 +26% in December 2026 challenges that premise at the list-price layer: three-year-old Hopper capacity is getting dearer to rent, not cheaper. SemiAnalysis's reaction to the same move put its H100 one-year contract index at $2.50–3.30/hr in October, up ~70% in a year [1×: SemiAnalysis on X, via tikr.com], which is the closer analogue for DDTL re-rent economics than list prices. This does not satisfy the HIGH conjunct (that needs CoreWeave's own disclosed Hopper re-rent >70% of original rate), but it moves the probability toward it and weakens the "amortization cliff" timing. Honest caveat: the source itself warns that list ≠ contract, and Crusoe's rate card had a capture conflict, so this is directional evidence, not a re-underwrite.

**[[Theses/NBIS - Nebius Group]] — Summary pricing frame and Key Non-consensus Insight #6 (Rubin ROIC / cash-rate vintage problem).** The thesis works from three GPU-hour prices (~$3.35 on the live Microsoft book, ~$7 Blackwell spot, a $9–11 signed Rubin band, $10 working rate). Crusoe's B300 at $9.90 on-demand and B200 at $8.50 sit inside that band, mildly supporting the $10 working rate as a market-clearing level rather than a lighthouse print. It supports existing conviction but challenges nothing on the decisive binary (Q3 active power ≥600MW, funding without GPU-collateralized debt); the 9 December trigger review is unchanged by this source. Low-signal for NBIS specifically.

**[[Theses/NVDA - Nvidia]] — demand durability.** Upward re-pricing of Hopper alongside Blackwell is consistent with supply-constrained demand for Nvidia compute rather than an installed-base overhang; supportive, not decisive. The counter-current the article raises (falling token prices making API inference cheaper than GPU rental at low utilization) is the risk worth carrying into /sync for all three names: GPU-hour pricing power and token-price deflation cannot both persist indefinitely without utilization staying high.

Mental-model triggers (for /sync): scarcity pricing by vintage — rental pricing power concentrated in scarce chips while older SKUs stay flat.

## Source Excerpts

> "Crusoe Cloud's on-demand GPU prices now sit 10% to 26% higher on its most in-demand chips: H200 at $5.40 per GPU-hour, H100 at $4.50 and B300 at $9.90."

> "PricingSaaS Pulse says it compared captures from November 2 and November 9, 2026 and logged 'GPU on-demand hikes effective Dec 1, 2026.'"

> "If many providers move at once, the cause is demand outrunning supply, not one company's pricing choice."

> "Analysts should avoid reading one vendor's list price as the market. List prices, contract prices and index prices measure different things."

Also reported by: https://computemarketprice.com/news/crusoe-gpu-pricing-december-2026/ ; https://sub-pulse.com/blog/gpu-rental-price-rises-november-2026/ ; https://www.tikr.com/blog/crusoe-raises-h100-rents-15-not-really-what-a-gpu-glut-looks-like-says-semianalysis-good-news-for-nvidia ; https://huggingnews.com/ai/crusoe-raises-on-demand-gpu-prices-10percent-to-26percent-4024e2e2 .
