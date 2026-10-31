---
date: 2026-10-02
tags: [research, daily-intel-triage, deep-dive, Neoclouds, NBIS, CRWV, NVDA, GPU-cloud]
sector: Neoclouds
ticker: NBIS
source: 'https://datastorage.com/articles/the-state-of-gpu-cloud-september-2026-report'
source_type: deep-dive
title: 'The State of GPU Cloud: September 2026 Report'
publication: DataStorage
propagated_to: [NBIS, CRWV, NVDA]
---

# The State of GPU Cloud: September 2026 Report

## Thesis Delta

Consensus (and the vault's own sector bear frame) still treats a GPU-cloud **glut / rental-rate collapse** as the default 2026–27 clearing path — twelve months ago the street forecast on-demand H100 toward ~$2/GPU-hr as Blackwell ramped, and [[Sectors/Neoclouds & GPU-as-a-Service]] / [[Theses/CRWV - CoreWeave]] Insight #2 still carry the "rental rates fallen 50–70% from peaks → DDTL re-rent cliff" mechanic. This 30 September 2026 DataStorage.com industry report (GetDeploying week of 28 Sep across 40 providers / 87 tracked) **falsifies that glut call on the spot tape**: median on-demand H100 is **$3.42/GPU-hr (+15% YoY)**, the broader basket is **+13% over 12 months** (16 of 22 overlapping models up), Silicon Data B200 index is **+27.6% YTD** to ~$5.62, and CME plans H100/B200 rental futures for 5 Oct — exchanges do not list protection for a commodity that is reliably getting cheaper. For [[Theses/NBIS - Nebius Group]] (Full, medium) the environment is **pricing-power / utilization-supportive for owned, energized capacity**: the report's Nebius scorecard restates Q2 auction clearing **+15% above prior Blackwell highs**, new deals at **$20–25M ACV per MW** vs ~$12M on the 2026 base, and prepay covering 50–60% of related capex — consistent with the thesis working book ($10 Rubin inside the signed $20–25M/MW band) and with ClusterMAX's "commands seller's-price premiums" read. Residual peer color: [[Theses/CRWV - CoreWeave]] shows the same tight market ($104B backlog, older silicon holding or rising) but with **interest ≈ loss** ($640M net interest vs $626M net loss in Q2) — demand yes, credit/leverage still the CRWV vector. No named HIGH/LOW/CLOSE print (no NBIS active-MW or disclosed Rubin cash rate); conviction/status unchanged.

## Summary

DataStorage Editorial's September 2026 GPU-cloud report is a procurement-and-market-structure piece, not a single-name equity note. Its load-bearing claim is simple and falsifiable: **the glut forecast did not arrive**. GetDeploying's weekly tracker (87 providers, 103 GPU models) shows on-demand cloud GPU rental prices up 13% over the twelve months to the week of 28 September 2026; of 22 models priced at both ends of that window, 16 rose and 6 fell, and the median model moved another +2.8% over the prior four weeks. The headline H100 median across 40 providers is $3.42/GPU-hr (+15% YoY). Independent indices agree on direction: Silicon Data's B200 rental index — the reference the new CME contract will settle against — entered September at $5.62/GPU-hr after a flat August ($5.58–$5.69 daily band), +27.6% year to date. Contract pricing reinforces the spot tape: SemiAnalysis (March 2026) had one-year H100 contracts up almost 40% from $1.70 (Oct 2025) to $2.35; renewals of multi-year Hopper paper are landing at original rates into 2028, and half the providers SemiAnalysis asked could not supply even 64 Hopper GPUs. CoreWeave management (Q2 call coverage) said older-generation systems now command prices at or above what they fetched years ago. Massed Compute's Sunny Smith (DataStorage podcast) frames a five-to-seven-year commercial GPU tail with V100s still near full utilization — so "wait for H100 to get cheap because Blackwell exists" is a 2026 strategy the market has not rewarded.

The supply-side paradox is the report's second pillar: **record spending has not loosened available capacity**. NVIDIA fiscal Q2 2027 printed $96.2B revenue (+106% YoY) with $89.0B data center (+117%), guided Q3 to $108.0B, and said Vera Rubin is in full production; Futurum attributes ~$40.3B of that data-center revenue to AI clouds / industrial / enterprise rather than hyperscalers — i.e. the neocloud tier is absorbing a large hardware slice. Hyperscaler capex is still climbing (Amazon/Microsoft/Alphabet/Meta tracking ~$725B combined 2026 after Q1; Alphabet raised to $195–205B after a $44.9B Q2 spend), yet Google Cloud grew 82% YoY to $24.8B in Q2 with a **$514B backlog** and CFO Anat Ashkenazi said Alphabet would **expand third-party capacity rental in Q3** as a bridge — one of the largest compute owners renting from the same neocloud market buyers face. Component costs compound the floor: Microsoft attributed ~$25B of its ~$190B 2026 capex to higher component pricing; TrendForce expects DRAM contracts +13–18% QoQ and NAND +10–15% in Q3 2026. The standing thesis inside the piece: a cheaper token is not a cheaper bill, and a newer GPU is not a cheaper cluster.

The neocloud scorecard is explicitly two-sided. **CoreWeave**: Q2 revenue $2.575B (from $1.212B), ~$104B backlog before >$25B early-Q3 commitments, active power ~1.5 GW (+~500 MW in the quarter) with 3.7 GW contracted — and $640M net interest expense against a $626M net loss (interest ≈ the loss). **Nebius**: revenue +454% to $582.3M, ~$3B annualized run-rate, four deals averaging >$1B each, prepay 50–60% of related capex on most new deals, Blackwell capacity auction **+15% vs prior price highs**, new-deal ACV **$20–25M per MW** vs ~$12M on the existing 2026 base, YE connected-power watch at **800 MW–1 GW**. Buyer takeaways: owned/energized capacity has pricing power and is using it; growth still rests on GPU-secured debt (CRWV) or concentrated large customers (both). Meta Compute (Bloomberg Jul 1) plus SpaceX/xAI capacity deals are framed as **2027 negotiating leverage**, not Q4 supply — no Meta rate card, AMD Instinct 6 GW only beginning to ship H2 2026. Vetting rule unchanged: ask who **owns** the GPUs; brokers lose allocation first when owners reprice.

The forward-looking half is buyer infrastructure. CME/Silicon Data H100 and B200 rental-index futures on NYMEX from **5 October 2026** (pending regulatory review) give a public reference, a budget hedge, and a readable forward curve — Silicon Data notes the B200 **term curve sits below spot**, already pricing some easing once Rubin volume arrives — but futures hedge dollars, not allocation. Storage is the switching tax: AWS first-tier egress $0.09/GB makes a 500 TB move ~$45k, while a $0.50/GPU-hr advantage on 64 GPUs saves only ~$23.4k/month (payback ~1.9 months); NVMe scarcity (Smith: prices roughly tripled; TrendForce NAND) keeps GPU-adjacent storage dear into 2027. The Q4 playbook defaults to **1-year reservations (~29% below on-demand)** for baseline, on-demand/spot for bursts, and avoids 3-year locks (~49% off, effective ~$1.74/GPU-hr at the $3.42 median) through 2029 without a reset clause while Rubin ramps. Hyperscaler H100/B200/H200 premiums of +58% / +81% / +141% vs dedicated GPU clouds remain wide enough to justify a procurement team — pay them only for managed-service / compliance attach, not for batch training that could run anywhere.

## Framework / Mental Model

**Name:** Owned-capacity pricing power + commitment-term discount ladder (DataStorage Q4 2026 buyer playbook). Distinguishes (a) who owns/energizes the GPUs from (b) who brokers them, and prices term as a discount against a public on-demand index rather than as a bet that spot will crash.

**Components.**

| Axis | Definition | How the source applies it |
|---|---|---|
| Spot index | GetDeploying / Silicon Data public medians | Benchmark every quote; ask in writing if well above neocloud median without networking/storage/support reason |
| Ownership filter | Provider owns GPUs + operates DC + disclosed financing | Brokers lose allocation first in a tight market; heavy GPU-backed debt + few giant customers = re-prioritization risk |
| Hyperscaler premium | AWS/Azure/GCP vs dedicated GPU-cloud medians | H100 +58%, B200 +81%, H200 +141% (late-Sep GetDeploying segment set); pay only for managed/compliance attach |
| Term discount ladder | Median discount vs same provider's on-demand | 1 mo 6% · 6 mo 12% · 1 yr 29% · 3 yr 49% · spot 48% (GetDeploying Sep 2026) |
| Default term posture | Baseline vs burst | 1-yr reservation for steady load; on-demand/spot for bursts; avoid 3-yr through 2029 without price-reset (Rubin + term curve below spot) |
| Egress / portability tax | Data-move cost vs GPU-rate gap | 500 TB @ $0.09/GB ≈ $45k; $0.50/hr gap on 64 GPUs ≈ $23.4k/mo → ~1.9 mo payback; keep SoR on low/zero-egress object storage |
| Futures as budget hedge | CME H100/B200 rental index (from 5 Oct) | Public invoice reference + 2027 budget protection; does **not** guarantee allocation |
| Meta Compute / new sellers | Surplus capacity entering merchant market | Treat as 2027 renewal leverage until rate card + ship dates exist |

**Methodology.** Compare quotes to GetDeploying medians + Silicon Data indices; split the portfolio by term; vet ownership/financing; decouple canonical data from compute so the next rate gap is actionable. For `/sync`: this is an environment print for NBIS pricing power / utilization and a CRWV leverage residual — not an active-MW or named-Rubin-rate trigger fire.

## Evidence

All figures single-sourced to DataStorage.com "The State of GPU Cloud: September 2026 Report" (30 Sep 2026) and the primary trackers it cites, unless tagged otherwise.

### Spot / contract rental rates

| Item | Figure | Tag |
|---|---|---|
| GetDeploying H100 median on-demand (wk of 28 Sep 2026) | $3.42 / GPU-hr across 40 providers; +15% YoY | [web: datastorage.com / GetDeploying] |
| Broader GPU rental basket, 12 months | +13%; 16/22 overlapping models up, 6 down | [web: datastorage.com / GetDeploying] |
| Median model, prior 4 weeks | +2.8% | [web: datastorage.com / GetDeploying] |
| Tracker coverage | 87 providers; 103 GPU models | [web: datastorage.com / GetDeploying] |
| Silicon Data B200 index (enter Sep) | $5.62 / GPU-hr; +27.6% YTD; Aug daily band $5.58–$5.69 | [web: datastorage.com / Silicon Data] |
| Silicon Data hyperscaler H100 index (spring 2026) | ~$7.48 / GPU-hr (list/EA, not market-clearing) | [web: datastorage.com / Silicon Data] |
| SemiAnalysis 1-yr H100 contract | $1.70 (Oct 2025) → $2.35 (Mar 2026); ~+40% | [web: datastorage.com / SemiAnalysis] |
| Hopper renewals / availability | Renewing at original rates into 2028; half of asked providers could not supply 64 Hopper GPUs | [web: datastorage.com / SemiAnalysis] |
| B200 term curve vs spot (Sep) | Term curve **below** spot (some easing priced with Rubin volume) | [web: datastorage.com / Silicon Data] |

### Hyperscaler premium vs GPU clouds (median on-demand USD/GPU-hr, GetDeploying wk of 28 Sep; segment set ≠ $3.42 all-provider H100 headline)

| GPU | GPU clouds | Hyperscalers | Premium | Tag |
|---|---|---|---|---|
| A100 | $2.00 | $3.67 | +84% | [web: GetDeploying via datastorage.com] |
| H100 | $5.00 | $7.89 | +58% | [web: GetDeploying via datastorage.com] |
| H200 | $4.50 | $10.85 | +141% | [web: GetDeploying via datastorage.com] |
| B200 | $7.88 | $14.24 | +81% | [web: GetDeploying via datastorage.com] |

### Supply, demand, and neocloud scorecard

| Item | Figure | Tag |
|---|---|---|
| NVIDIA FY Q2 2027 | Rev $96.2B (+106% YoY); DC $89.0B (+117%); Q3 guide $108.0B; Vera Rubin full production | [web: datastorage.com / NVIDIA] |
| Futurum AI-cloud / industrial / enterprise slice of NVDA DC | ~$40.3B | [web: datastorage.com / Futurum] |
| Mag7-ish 2026 capex track (post-Q1) | ~$725B combined AMZN/MSFT/GOOGL/META (+77% vs 2025) | [web: datastorage.com] |
| Alphabet 2026 capex | Raised to $195–205B; Q2 spend $44.9B | [web: datastorage.com / Alphabet] |
| Google Cloud Q2 | Rev $24.8B (+82% YoY); backlog $514B (30 Jun); expanding third-party capacity rental in Q3 | [web: datastorage.com / Alphabet] |
| MSFT component-price share of ~$190B 2026 capex | ~$25B | [web: datastorage.com / Microsoft] |
| Meta 2026 capex range | $125–145B (lifted) | [web: datastorage.com / Meta] |
| TrendForce Q3 2026 memory | DRAM contracts +13–18% QoQ; NAND +10–15% | [web: datastorage.com / TrendForce] |
| CoreWeave Q2 | Rev $2.575B (vs $1.212B); backlog ~$104B (+>$25B early Q3); active power ~1.5 GW (+~500 MW); 3.7 GW contracted; net interest $640M vs net loss $626M | [web: datastorage.com / CoreWeave] |
| Nebius Q2 | Rev $582.3M (+454%); ~$3B ARR run-rate; 4 deals avg >$1B; prepay 50–60% of related capex; Blackwell auction +15% vs prior highs; new deals $20–25M ACV/MW vs ~$12M 2026 base; YE connected power watch 800 MW–1 GW | [web: datastorage.com / Nebius] |
| Meta Compute / new supply | No launch date / rate card; 6 GW AMD Instinct begins shipping H2 2026; framed as 2027 renewal leverage | [web: datastorage.com / Bloomberg cite] |
| CME compute futures | H100 + B200 rental-index futures on NYMEX from 5 Oct 2026 (pending review); 1 GPU × 1 month; settle on Silicon Data daily indices | [web: datastorage.com / CME] |

### Commitment discounts and worked H100 cluster (GetDeploying Sep 2026 medians)

| Term | Discount vs on-demand | Worked 64× H100 @ $3.42 median (12 mo) | Tag |
|---|---|---|---|
| On-demand | — | ~$1,917,389 | [web: GetDeploying via datastorage.com] |
| 1-year reservation | ~29% | ~$1,361,346 (save ~$556,043) | [web: GetDeploying via datastorage.com] |
| 3-year term | ~49% | ~$977,868 / yr → effective ~$1.74 / GPU-hr (locked through 2029) | [web: GetDeploying via datastorage.com] |
| Spot (median discount) | ~48% | — | [web: GetDeploying via datastorage.com] |
| Egress check | 500 TB @ $0.09/GB ≈ $45,000; $0.50/hr gap on 64 GPUs ≈ $23,360/mo → ~1.9 mo payback | [web: datastorage.com / AWS egress] |

## Contradiction Check

**Falsifies / challenges the glut–oversupply rental-collapse bear (sector + CRWV-adjacent, transmits as NBIS environment).** [[Sectors/Neoclouds & GPU-as-a-Service]] investor heuristics and [[Theses/CRWV - CoreWeave]] Insight #2 still encode "GPU rental rates fallen 50–70% from peaks" as the DDTL amortization-cliff substrate. This September 2026 index print is the opposite on the **merchant on-demand and near-term contract tape**: H100 +15% YoY to $3.42, basket +13%, B200 +27.6% YTD, Hopper renewing at original rates, older silicon appreciating. That does **not** retire CRWV's credit/DDTL structure (interest ≈ loss remains the CRWV vector) and does **not** prove NBIS's YE2026 active-MW binary — but it **does** challenge the shared bear that assumes a clearing glut into 2027 as the base case. CME listing (5 Oct) is confirmatory market-structure color: futures for a rising/volatile rent, not a dying one.

**Supports [[Theses/NBIS - Nebius Group]] pricing-power / utilization environment; does not fire Conviction Triggers.** Restates Q2 scorecard already in the thesis (auction +15%, $20–25M/MW new-deal ACV, 50–60% prepay, ~$3B run-rate, 800 MW–1 GW YE connected-power watch) inside an industry-wide tight-market frame. Aligns with Insight #6 / working **$10** Rubin book (inside signed $9–11 at Rubin density) and with ClusterMAX 3.0's "commands seller's-price premiums" Platinum read ([[Research/2026-09-23 - NBIS NVDA SPCX - SemiAnalysis ClusterMAX 3.0 GPU Cloud Rating - deep-dive]]). Outstanding Q#4 (margin durability as base scales) gets **environment support** (sold-out pricing still the industry default) but no new NBIS margin print. Named-Rubin-cash-rate falsifier (Catalysts / Insight #6) **unresolved** — Silicon Data term curve below spot is a market forecast of easing, not a Nebius contract print at ≤$8.22. HIGH (≥600 MW active at Q3 + exit ARR + stake monetization), LOW (active-MW miss / dilutive raise / AI-cloud adj EBITDA <35%), CLOSE (YE power miss / Meta tranche / GPU-collateralized primary funding) **no-touch**. Meta Compute remains Bear Case adjacency / 2027 leverage, same as the Jul 1 tape.

**Residual [[Theses/CRWV - CoreWeave]].** Same demand/pricing environment; leverage asymmetry sharpened ($640M quarterly interest ≈ $626M net loss; $104B backlog). Reinforces Insight #1 twins-decorrelation: CRWV still the credit bet on built supply; NBIS still the execution bet on energizing contracted power. Hyperscaler premium table + Alphabet third-party rental are friendly to neocloud attach generally.

**Watch.** (1) 5 Oct futures launch liquidity and first-month forward curve vs spot. (2) First public Rubin rental quotes — whether B200 finally falls. (3) Meta Compute rate card. (4) Q4 DRAM/NAND — if memory keeps rising, server cost floors hold rental floors into 2027. (5) Do not mark NBIS 2027 to GetDeploying's $3.42 H100 **on-demand** median or to the 3-yr $1.74 effective — thesis book is wholesale / committed ACV ($20–25M/MW → ~$9–11 Rubin), with live Microsoft vintage still ~$3.35. No conviction/status change (NBIS medium / Full; CRWV residual).

## Source Excerpts

> "Twelve months ago, the consensus on GPU cloud was a glut. It did not happen." — DataStorage Editorial [web: datastorage.com]

> "In the week of September 28, 2026, the median on-demand H100 rented for $3.42 per GPU-hour across 40 providers, 15 percent more than a year earlier, according to GetDeploying's GPU price tracker." [web: datastorage.com / GetDeploying]

> "Nobody builds a futures contract for a commodity that is getting reliably cheaper." [web: datastorage.com]

> "Nebius… ran a capacity auction that cleared 15 percent above its previous Blackwell price highs. New deals carry $20 million to $25 million of annual contract value per megawatt, against roughly $12 million across its existing 2026 base." [web: datastorage.com / Nebius]

> "The same income statement shows $640 million of net interest expense against a $626 million net loss. The interest bill is, almost exactly, the loss." — on CoreWeave Q2 [web: datastorage.com / CoreWeave]

> "CFO Anat Ashkenazi said Alphabet would expand its use of third-party capacity in Q3 as a bridge while it builds its own." [web: datastorage.com / Alphabet]

> "Silicon Data noted in September that its B200 term curve sits below spot, meaning the market already prices some easing once Rubin volume arrives." [web: datastorage.com / Silicon Data]

> "The GPU glut was a forecast. The price index is a fact. Build your 2027 compute budget around the fact." [web: datastorage.com]
