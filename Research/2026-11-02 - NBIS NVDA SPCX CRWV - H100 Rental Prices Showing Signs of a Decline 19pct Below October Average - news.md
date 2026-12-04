---
date: 2026-11-02
tags: [research, daily-intel-triage, news, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, NBIS, NVDA, SPCX, CRWV, GPU-rental, residual-value]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://techflowpost.com/en-US/newsletter/142426'
source_type: news
propagated_to: [NBIS, NVDA, SPCX, CRWV]
---

<!-- vault_filename: 2026-11-02 - NBIS NVDA SPCX CRWV - H100 Rental Prices Showing Signs of a Decline 19pct Below October Average - news.md -->
<!-- secondary sources used: the two primary data pages TechFlow cites, both free and public: GPU Economy Cloud GPU Price Index (https://gpueconomy.com/price-index, read 3 Nov 2026 ~05:40 UTC) and Compute Terminal H100 price page (https://compute-terminal.com/gpu-prices/h100, updated 2 Nov 2026 12:21 UTC). The TechFlow flash itself is ~240 words. -->

# H100 Rental Prices Are Showing Signs of a Decline This Week, About 19% Below the October Average

## Thesis Delta
Consensus, as the TechFlow headline and the Daily Intel brief frame it, now reads the H100 rental market as rolling over: a weekly median of $3.39 against an October average of $4.20 looks like the first reversal of the price strength logged on 25 October ([[Research/2026-10-25 - NBIS NVDA CRWV - H100 Rental Prices Spiking Even as Wall Street Worries About an AI Bubble - news]]), and so like the start of the residual-value and second-cycle re-rent problem for GPU-backed balance sheets. The primary data behind the headline implies something different. The "−19%" compares two numbers built on different panels, and like-for-like listed prices did not fall. GPU Economy's weekly median has been $3.39 for three straight weeks (19 Oct, 26 Oct, 2 Nov). The October average ($4.197) was taken over a fixed panel of only 17 provider-region pairs, and GPU Economy says the nine quotes outside the November panel all list below the month average. Its chain-linked base-100 index, which moves only when a provider changes a listed price, rose from 105.1 to 106.5 over the same three weeks and +3.7% October over September. Compute Terminal's neocloud H100 trimmed mean edged up from $4.14 to $4.19 between 24 October and 2 November, and the marketplace "decline" from $2.48 to $2.39 had already reversed back to $2.48 by 2 November. So the 25 October signal has **not** reversed yet. What TechFlow adds is the supply-side mechanism that could reverse it: Blackwell ramp, expiry of 2023–24 leases, and second-hand H100/A100 entering the market. That is a re-rent risk for [[Theses/CRWV - CoreWeave]] and a residual-value question for [[Theses/SPCX - SpaceX]], not yet a price print. No Conviction Trigger touched; conviction/status unchanged for [[Theses/NBIS - Nebius Group]] (Full), [[Theses/NVDA - Nvidia]] (Medium) and SPCX (Medium).

## Summary
TechFlow's 2 November flash reports that GPU Economy's Cloud GPU Price Index put this week's median on-demand H100 rental at $3.39 per GPU-hour across 40 quotes from 38 providers. It compares that with an October monthly average of $4.20 (about 19% lower) and a November month-to-date average of $3.90. Over a longer window, the article says H100 rental prices are still up about 19.4% from October 2025. It also cites SemiAnalysis data showing the one-year H100 contract price rising from a low of $1.70 in October 2025 to $2.35 in March 2026, a gain of nearly 40%.

The article's cooling argument rests on one price series and three supply mechanisms. The price series is Compute Terminal's marketplace number, which it says fell from about $2.48 in late October to $2.39. The mechanisms are rising Blackwell output, leases signed in 2023–24 coming up for expiry, and second-hand H100 and A100 GPUs starting to reach the market. Each could put downward pressure on rental rates. Against that it lists two supports: inference demand is still growing, and the H100 has been discontinued, so the installed base can only shrink. It concludes that the market is divided on whether GPU prices have peaked.

The primary pages TechFlow cites undercut the headline comparison. GPU Economy publishes three windows of the same index and warns against treating differences between them as price moves. Its weekly value is the median of the newest listed rate for each provider-region pair. Its monthly average is the mean of hourly medians over a panel fixed before the month starts (17 pairs for October; 31 pairs from 29 providers for November). It states that 9 of this week's 40 quotes are outside the November panel and that all 9 list below $3.90, "which is why the month runs above this week's $3.39". In other words, cheaper providers have joined the weekly panel, and the October average came from a smaller, dearer panel. GPU Economy's recommended measure of change is its chain-linked base-100 index, built only from provider-region pairs quoted in consecutive weeks. That index rose, not fell. The weekly median dipped intra-week from $3.53 to $3.39 on 29 October because Meshive ($3.06) and OpenRelay ($2.60) entered the panel, not because existing providers cut prices. The one like-for-like change in the window was VESSL AI raising its rate from $2.98 to $3.57.

Compute Terminal measures by provider class. Its neocloud trimmed mean (CoreWeave, Crusoe, DigitalOcean, Jarvislabs, Lambda, Nebius, Together AI, Verda) was $4.19 on 2 November against $4.14 on 24 October. Its marketplace-and-spot series moved between $2.35 and $2.48 over the same ten days, printing $2.39 on 30 October–1 November and $2.48 again on 2 November. Its broader weekly advertised median, compiled from the GetDeploying dataset across 46 providers, rose for a fifth straight week to $3.93 in the week of 2 November, +31.5% on the week of 3 November 2025. Both sources stress that these are advertised rates, not transaction or contract prices. That matters for the book: on-demand list rates are the marginal, most mobile slice of demand. They are not the renewal prices that set neocloud collateral value, and they are not the contracted rates behind NBIS's or SpaceX's revenue.

## Evidence

**Headline claims as reported**

| Item | Figure | Provenance |
|---|---|---|
| GPU Economy H100 weekly median, week of 2 Nov 2026 | $3.39 / GPU-hr, 40 quotes, 38 providers (provisional) | [2 sources: techflowpost.com; gpueconomy.com] |
| October 2026 monthly average | $4.197 (fixed panel, 17 pairs, 750 hourly points) | [web: gpueconomy.com] |
| November 2026 month-to-date average | $3.90 (fixed panel, 31 pairs / 29 providers) | [2 sources] |
| "Decline" vs October average | ~−19% | [1×: techflowpost.com] |
| Change since Oct 2025 (month-end chart) | +19.4% | [2 sources] |
| SemiAnalysis 1-yr H100 contract | $1.70 (Oct 2025 low) → $2.35 (Mar 2026), ~+40% | [1×: SemiAnalysis via techflowpost.com] |
| Compute Terminal marketplace H100 | ~$2.48 (late Oct) → $2.39 | [2 sources: techflowpost.com; compute-terminal.com] |

**GPU Economy weekly series (like-for-like check)**

| Week of | Median $/GPU-hr | p25–p75 | Quotes / providers | Base-100 index |
|---|---|---|---|---|
| 2 Nov 2026 (prov.) | 3.39 | 2.99–4.17 | 40 / 38 | 106.5 |
| 26 Oct 2026 | 3.39 | 2.99–4.09 | 40 / 38 | 106.4 |
| 19 Oct 2026 | 3.39 | 2.99–4.29 | 38 / 36 | 105.1 |
| 12 Oct 2026 | 3.53 | 2.99–4.39 | 36 / 34 | 105.0 |
| 5 Oct 2026 | 3.49 | 2.99–4.39 | 33 / 31 | 104.2 |
| 7 Sep 2026 | 3.92 | 3.12–6.00 | 20 / 18 | 100.0 |

All rows [web: gpueconomy.com]. Listed H100 rates +3.7% Oct vs Sep on the base-100 index [web: gpueconomy.com].

**What moved the weekly median (late October)**

| Scrape (UTC) | Median | Cause | Provenance |
|---|---|---|---|
| 29 Oct 13:40 | 3.39 → 3.53 | VESSL AI raised $2.98 → $3.57 | [web: gpueconomy.com] |
| 29 Oct 16:40 | 3.53 → 3.49 | OpenRelay entered at $2.60 | [web: gpueconomy.com] |
| 29 Oct 19:40 | 3.49 → 3.39 | Meshive entered at ~$3.06 | [web: gpueconomy.com] |

**Compute Terminal by provider class**

| Day | Neocloud (n) | Hyperscaler list | Marketplace and spot |
|---|---|---|---|
| 2 Nov 2026 | 4.19 (8) | 10.04 (4) | 2.48 (5) |
| 1 Nov 2026 | 4.18 (8) | 10.04 (4) | 2.39 (5) |
| 30 Oct 2026 | 4.17 (6) | 10.04 (4) | 2.39 (5) |
| 29 Oct 2026 | 4.11 (7) | 10.04 (4) | 2.48 (5) |
| 24 Oct 2026 | 4.14 (8) | n/a (3) | 2.35 (5) |

All rows [web: compute-terminal.com]. Weekly advertised median (GetDeploying, 46 providers): $3.93 week of 2 Nov vs $3.83 / $3.72 / $3.50 prior three weeks; +31.5% YoY [web: compute-terminal.com].

**Holding-relevant list rates in this week's GPU Economy panel**

| Provider | $/GPU-hr | vs specialist median $3.23 | Provenance |
|---|---|---|---|
| Nebius | 4.50 | ~1.39× [est.] | [web: gpueconomy.com] |
| CoreWeave | 6.16 (node $49.24 / 8) | ~1.91× [est.] | [web: gpueconomy.com] |
| Lambda | 4.09 | ~1.27× [est.] | [web: gpueconomy.com] |
| Crusoe | 3.90 | ~1.21× [est.] | [web: gpueconomy.com] |
| Hyperscaler median (4) | 9.90 | +207% | [web: gpueconomy.com] |
| Cheapest (Cudo, Norway) | 1.79 | −47% vs index | [web: gpueconomy.com] |

**Term structure (all GPUs, same-provider pairs)**

| Term | Median vs on-demand | Cheapest H100 SXM | Provenance |
|---|---|---|---|
| Spot | −40% (106 pairs, 13 providers) | — | [web: gpueconomy.com] |
| 1-year | −15% (38 pairs, 7 providers) | $1.81 (Seeweb) | [web: gpueconomy.com] |
| 3-year | −30% (22 pairs, 5 providers) | $2.46 (Bitdeer AI) | [web: gpueconomy.com] |

**Long-run reconstructed series (different panel, not merged)**: base-100 80.2 in the week of 26 Oct 2026 vs 100 in the week of 6 Jan 2025, i.e. listed H100 rates −20% among providers present week to week; reconstructed median $7.24 → $4.25 with 4–7 providers [web: gpueconomy.com].

## Contradiction Check
**[[Theses/NVDA - Nvidia]] §Mental Models #18 (price-vs-volume decomposition): no reversal of the 25 October finding.** The 25 October note recorded the H100 entering #18's "$2.50–3.00 by Q4" band from below, rising (Silicon Data $2.00 → $2.88). TechFlow's headline reads as the first sign of the forecast deflation, but on like-for-like measures the listed price is flat to up: GPU Economy base-100 +1.3% in three weeks, Compute Terminal neocloud +1.2% in ten days [est.]. The one series near #18's band (marketplace $2.35–2.48) is range-bound, not falling. #18 should not be scored as starting to confirm on this print. The falsifier to watch is a sustained fall in the chain-linked index or the neocloud trimmed mean, not a gap between the weekly median and the monthly average.

**[[Theses/CRWV - CoreWeave]] Insight #2 / §Risks (DDTL collateral and second-cycle re-rent): mechanism named, price not yet confirming.** TechFlow's three supply forces (Blackwell ramp, 2023–24 lease expiries, second-hand Hopper/Ampere supply) are the bear path for CoreWeave's earliest Hopper contracts, which were signed in exactly that 2023–24 window. CoreWeave's on-demand H100 list ($6.16) sits about 1.9× the specialist median and above every neocloud peer in the panel, so if expiring leases reprice toward market, the gap to close is wide [est.]. But the price evidence in this note does not show that repricing starting. Treat this as a named mechanism with no confirming print yet. Watch for a dated re-rent disclosure at the 11 November print.

**[[Theses/NBIS - Nebius Group]] Insight #5 (prepay-funded vs GPU-collateralised capital) and the pricing-power reading: mildly supportive, low signal.** Nebius's $4.50 list (raised 1 October) is still about 1.39× the specialist median a month later, and it has not been cut as cheaper providers entered the panel. That is consistent with [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]]. The 2023–24 lease-expiry channel bites a younger, prepay-funded fleet less than CoreWeave's. The source has no NBIS active-MW, contract-rate or funding data, so the Q3 binaries (HIGH ≥600 MW active; LOW on power miss or >15% dilutive raise; CLOSE on GPU-collateralised funding) are untouched. Honest read: this does not challenge the NBIS thesis. It mainly stops a misread headline from being logged as a bear signal before the 13 November print.

**[[Theses/SPCX - SpaceX]] capital-recovery clock (D&A lives vs ~90-day CSA exits) and residual value: watch item, not evidence.** If second-hand H100s reaching the market start to show up in like-for-like prices, the post-lease residual on older Colossus Hopper capacity and the re-rent value of 90-day-cancellable paper both weaken. Neither has happened in this data. The 1-year commitment discount (median −15%) and cheapest 1-year H100 ($1.81) give a reference point for what an H100 re-rents at on term paper: well below the on-demand median, close to the SemiAnalysis $1.70–2.35 one-year band. On-demand list prices should not be used as the residual-value anchor for SpaceX or for the Apollo lessor structure.

Mental-model triggers fired: NVDA #18 price-vs-volume (read: not confirming); index-composition caution, i.e. a panel change is not a price change (the methodological lesson for future Daily Intel rental prints). Conviction-trigger touches: none.

## Source Excerpts
- TechFlow: "the median on-demand rental price for the NVIDIA H100 this week was $3.39 per GPU per hour, based on 40 quotes from 38 service providers, which is approximately 19% lower than the monthly average of $4.20 in October."
- TechFlow: "Blackwell chip output is ramping up, leases signed between 2023 and 2024 are gradually expiring, and second-hand H100 and A100 GPUs are beginning to enter the market, all of which could exert downward pressure on prices."
- TechFlow: "the H100 has been discontinued and its existing inventory is strictly decreasing. As a result, the market remains divided on whether GPU prices have already peaked."
- GPU Economy: "9 of those 9 list below the month's $3.9, which is why the month runs above this week's $3.39."
- GPU Economy: "It moves when the panel changes as well as when prices do — a cheaper provider joining lowers it without any rate card moving ... Cite the median for a level and the index for a change."
- Compute Terminal: "Advertised prices, not transaction prices; the latest week may still change."
