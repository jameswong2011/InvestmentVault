---
date: 2026-11-09
tags: [research, daily-intel-triage, news, Compute & AI Compute Accelerators, Neoclouds & GPU-as-a-Service, NVDA, NBIS, B200, GPU-rental]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://cryptobriefing.com/nvidia-b200-gpu-rental-rates-surge'
source_type: news
propagated_to: [NVDA, NBIS]
---

# Nvidia's B200 GPU Rental Rates Surge 74% in Three Months

## Thesis Delta

Consensus, and the [[Theses/NVDA - Nvidia]] §Mental Models #18 price-vs-volume entry, still expects the marginal Blackwell hour to deflate as supply ramps ("rental deflation toward $2.50–3.00 by Q4"), with Rubin volume eventually pulling B200 down the way Blackwell was supposed to pull Hopper down. This Crypto Briefing piece (Diego Almada Lopez, published Monday 9 November 2026) points the other way for Q3–Q4: three separate trackers show B200 rental rising 48–79% over roughly three months, to $8.01 (SemiAnalysis, end-September) and $9.76 (Ornn, late October) per GPU-hour, with early-November on-demand medians at $6–8.50. That is the "B200 rental path through Q4" falsifier the NVDA thesis names, and so far it reads for scarcity, not deflation. For [[Theses/NBIS - Nebius Group]] it is peer cash-rate colour that sits near the thesis's ~$7 Blackwell spot reference, not a Nebius contract print. The spread across trackers (48% vs 79%, $8.01 vs $9.76) is wide enough that no single headline rate should be booked as fact. No conviction or status change on either name.

## Summary

The article reports that B200 rental rates rose 74% over the past three months, citing an unnamed GPU rental marketplace. It then lines up two named series. SemiAnalysis recorded a 79% increase in B200 on-demand rates, to $8.01 per GPU-hour by the end of September 2026. The Ornn Compute Price Index, over a slightly later window (late July to late October 2026), shows B200 moving from $6.58 to $9.76 per GPU-hour, up 48%. Live listings from early November across roughly 10 to 20 cloud providers ranged from $1.89 to $16.11 per GPU-hour. Google Cloud and AWS sat at the top, above $14–16. Typical on-demand medians were $6–8.50, and spot capacity, where offered, mostly cleared at $3–5 because it can be reclaimed or interrupted.

The mechanism the piece proposes is a supply-demand gap. B200 is a Blackwell-series part with 180 GB of HBM3e, and demand for Blackwell has run ahead of the rate at which providers can buy, install and bring hardware online. It says Nvidia's own forecasting points to limited availability through 2028, and that rising component costs, memory in particular, will feed into the cost of AI infrastructure as demand carries into 2027. The scope is narrow. It is a pricing roundup, not a contract disclosure. It names no provider other than Google Cloud and AWS, gives no utilisation, term-contract or reserved pricing, and does not say which marketplace produced the 74% headline.

Its closing section is about who pays. Startups and mid-sized AI firms that rent rather than own feel the increase directly in operating costs. The wide spread across providers means buyers who will use smaller clouds or design for interruptible spot can save a lot against hyperscaler list rates. The piece expects volatility to continue. It names the next SemiAnalysis and Ornn readings and live listings as the signals to watch, with medians holding above the $6–8.50 band as the sign of more pressure on AI budgets.

## Evidence

| Claim | Figure | Tag |
|---|---|---|
| Publication | Mon 9 Nov 2026, 11:12 EST (Diego Almada Lopez) | [web: cryptobriefing.com] |
| Headline B200 rental move (unnamed marketplace) | +74% over ~3 months | [1×: cryptobriefing.com] |
| SemiAnalysis B200 on-demand | +79%, to $8.01/GPU-hr by end-Sep 2026 | [web: cryptobriefing.com] |
| Ornn Compute Price Index B200 | $6.58 → $9.76/GPU-hr, late Jul → late Oct 2026 (+48%) | [web: cryptobriefing.com] |
| Early-Nov live on-demand range | $1.89–$16.11/GPU-hr across ~10–20 providers | [web: cryptobriefing.com] |
| Hyperscaler on-demand (Google Cloud, AWS) | above $14–16/GPU-hr | [web: cryptobriefing.com] |
| Typical on-demand median | $6–8.50/GPU-hr | [web: cryptobriefing.com] |
| Spot, where available | ~$3–5/GPU-hr | [web: cryptobriefing.com] |
| B200 memory | 180 GB HBM3e | [web: cryptobriefing.com] |
| Supply outlook (Nvidia forecasting, as reported) | constrained availability through 2028 | [1×: cryptobriefing.com] |
| Prior vault B200 marks | Silicon Data $5.50–5.80 Aug 2026; Ornn/a16z B200 ~+120% 1 Jan→mid-Oct | [[Research/2026-09-19 - NVDA NBIS - NVIDIA B200 Residual Value 158pct - news]]; [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]] |
| Not disclosed | named marketplace for 74%; reserved/term pricing; utilisation; any Nebius rate | [est. absence] |

## Contradiction Check

**Challenges [[Theses/NVDA - Nvidia]] §Mental Models #18 (price-vs-volume decomposition)** a second time. That entry has the marginal GPU-hour deflating while contracted volume holds. Here B200 marginal pricing rises across three trackers from August to October, following the Ornn/a16z B200 ~+120% YTD print already filed in [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]]. It also sits on top of the Silicon Data residual-value read in [[Research/2026-09-19 - NVDA NBIS - NVIDIA B200 Residual Value 158pct - news]] (B200 at 158% of launch, rental $5.50–5.80 in August). On those marks the August→October move is from about $5.50 to $8–9.76. It **supports** the "unexercised pricing power" insight and the scarcity frame, and it is the thesis's own named falsifier ("B200 rental path through Q4") reading favourably. It does **not** settle the ASIC share question, China, or Rubin pricing, and the article's "limited availability through 2028" line is a single-source paraphrase, not a dated Nvidia statement.

**For [[Theses/NBIS - Nebius Group]]**, the $6–8.50 median and $8.01–9.76 index sit around the thesis's ~$7 Blackwell spot reference and below the working $10 Rubin hour in Insight #6 and the 5GW endgame. That is consistent with the cash-rate assumptions but does not test them. No Conviction Trigger fires: HIGH still needs Q3 active power ≥600MW, 2026 exit ARR ≥$8B and ≥$1B non-core cash, and those resolve on the Q3 print (13 Nov AEDT), not on market rental indices. Upstream risk #5 (NVIDIA pricing power compresses neocloud economics) is the honest tension: rising rental helps NBIS only if its own GPU costs and contract terms do not reprice upward by the same amount, and the piece's memory-cost line points that way.

**Caveat on data quality.** The 48% and 79% figures cover different windows and methods, the 74% source is unnamed, and the $1.89–$16.11 range shows how fragmented listed pricing is. Read this as a direction-of-travel confirmation, not a precise rate. The H100 "−19%" panel artefact in [[Research/2026-11-02 - NBIS NVDA SPCX CRWV - H100 Rental Prices Showing Signs of a Decline 19pct Below October Average - news]] is the reminder that tracker comparisons across windows can mislead.

## Source Excerpts

> "Research firm SemiAnalysis recorded a 79% increase in B200 on-demand rental rates, bringing the price to $8.01 per GPU-hour by the end of September 2026." [web: cryptobriefing.com]

> "Between late July and late October 2026, it showed the B200 rental price rising from $6.58 to $9.76 per GPU-hour, a 48% increase." [web: cryptobriefing.com]

> "Across roughly 10 to 20 cloud service providers, on-demand B200 rates ranged from $1.89 to $16.11 per GPU-hour." [web: cryptobriefing.com]

> "Nvidia's own forecasting points to limited availability stretching through to 2028." [web: cryptobriefing.com]
