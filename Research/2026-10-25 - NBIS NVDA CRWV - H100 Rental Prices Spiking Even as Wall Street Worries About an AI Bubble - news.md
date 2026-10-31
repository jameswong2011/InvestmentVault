---
date: 2026-10-25
tags: [research, daily-intel-triage, news, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, NBIS, NVDA, CRWV, ORCL, GPU-rental, neocloud-credit]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://startupfortune.com/h100-rental-prices-are-spiking-even-as-wall-street-worries-about-an-ai-bubble/'
source_type: news
propagated_to: [NBIS, NVDA, CRWV]
---

<!-- vault_filename: 2026-10-25 - NBIS NVDA CRWV - H100 Rental Prices Spiking Even as Wall Street Worries About an AI Bubble - news.md -->
<!-- secondary sources used: none (single source, ~690 words full text; companion vault note [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]] covers the a16z/Ornn H200 series and is not repeated here) -->

# H100 Rental Prices Are Spiking Even as Wall Street Worries About an AI Bubble

## Thesis Delta
Consensus treats the October neocloud credit rout as evidence the GPU-hour itself is over-supplied, so a falling rental price should be the next shoe to drop, and [[Theses/NVDA - Nvidia]] §Mental Models #18 still pencils "rental deflation toward $2.50–3.00 by Q4". This source implies the opposite on the cleanest independent benchmark the vault has not yet logged: Silicon Data's daily H100 Rental Index rose from $2.00 per GPU-hour on 9 December 2025 to $2.88 on 24 October 2026 (+44%), so the H100 has entered the #18 "$2.50–3.00" band **from below, rising**, not from above, falling. Paired with CoreWeave CDS at roughly 1,200bp in the same month, the article splits the two risks the market is merging: asset scarcity (prices up) and issuer solvency (spreads up) are separate variables. For [[Theses/NBIS - Nebius Group]] that split favours the owner of energised capacity with non-distressed funding, but the article also shows NBIS trading down with CoreWeave (−10.08% on 14 October), so the market is not yet pricing the split. No Conviction Trigger touched; conviction/status unchanged.

## Summary
Startup Fortune (Dave Barr, published 25 October 2026) argues that two charts the market reads as one story are actually measuring different things. The first is the price of renting compute. GPU rental rates have climbed as much as 44% since December, and the article gives three dated prints: Nebius lifted its on-demand H100 list from $3.85 to $4.50 per GPU-hour on 1 October 2026 (about +17%); Runpod's Secure Cloud H100 SXM rate rose from $3.29 in early September to $3.99 by mid-October; and Silicon Data's H100 Rental Index, launched in May 2025 as the first daily benchmark for GPU rental pricing, went from $2 on 9 December 2025 to $2.88 on 24 October 2026. That reverses most of 2025, when falling H100 rates were read as evidence that the shortage was easing and the AI boom cooling. The article's mechanism is plain: demand still outruns available capacity, so the normal pattern, where a superseded chip is discounted as buyers migrate to newer silicon, has not appeared, even though the H100 now sits two generations behind Blackwell and the shipping Vera Rubin line. It cites Nvidia's disclosed supply constraints on current and future data-centre systems and Amazon CEO Andy Jassy's 23 October remark that AWS capacity is largely sold out through 2027, with significant commitments into 2028. Overflow demand therefore lands on H100 clusters that are already racked and running. Product decisions are offered as colour on how compute access still gates availability: OpenAI discontinued the Sora app in March, and Anthropic's May compute partnership with SpaceX let it raise Claude Code and API usage limits.

The author's anti-bubble argument is definitional. A bubble should show up as too much supply chasing too little demand, with prices falling while the excess is worked off. The GPU-hour chart shows the reverse: prices rising because buyers cannot get capacity, not because anyone is stuck with unwanted inventory.

The second half turns to credit, which the article calls "equally real". CoreWeave, carrying about $50B of debt (LSEG data via Reuters), saw some bond yields rise to roughly 15–16% in mid-October, and the cost of insuring its debt reached about 1,200bp, a level the article says can imply a five-year default probability above 60% under commonly used recovery assumptions. On 14 October CoreWeave closed down 15.46%, Nebius down 10.08% and Oracle down 8.83% as financing fears spread across AI infrastructure. CoreWeave's Q2 explains the lenders' nerves: $2.575B revenue (+112% YoY), a $626M quarterly loss, and $6.422B of property and equipment spend against $679M operating cash flow. The piece adds Gartner's forecast that 80% of neocloud providers cease independent operation by 2030 through acquisition, partnership or failure.

The conclusion is that both stories are correct and not in conflict. The equipment is scarce and getting dearer to rent "by the week"; the financing behind the companies racking it is what is shaky. A founder budgeting against a $4.50 H100 is pricing a genuinely hard-to-get chip, while a CFO reading CoreWeave's bonds is pricing whether the landlord survives long enough to keep renting it. The author expects both lines to keep rising together for a while.

## Evidence

**H100 rental prints (new to the vault except the Nebius list, already logged 2026-09-17)**

| Series | From → To | Change | Provenance |
|---|---|---|---|
| Silicon Data H100 Rental Index | $2.00 (9 Dec 2025) → $2.88 (24 Oct 2026) | +44% | [1×: startupfortune.com citing Silicon Data] |
| Runpod Secure Cloud H100 SXM | $3.29 (early Sep) → $3.99 (mid-Oct 2026) | ~+21% in ~6 weeks [est.] | [1×: startupfortune.com] |
| Nebius on-demand H100 list | $3.85 → $4.50 (effective 1 Oct 2026) | ~+17% | [2 sources: startupfortune.com; vault 2026-09-17 note] |

**Derived spreads (analysis, not source claims)**

| Measure | Figure | Provenance |
|---|---|---|
| Nebius H100 list vs Silicon Data index | $4.50 / $2.88 ≈ 1.56× | [est.] |
| Runpod H100 SXM vs Silicon Data index | $3.99 / $2.88 ≈ 1.39× | [est.] |
| NVDA #18 deflation band vs index | $2.50–3.00 target; index $2.88, arrived from $2.00 | [est.; NVDA thesis §Mental Models] |
| CDS ~1,200bp → 5Y PD at 40% recovery | hazard ≈ 0.12/0.6 = 20%/yr → ~63% | [est.; consistent with source's ">60%"] |

**Credit and equity, mid-October 2026**

| Item | Figure | Provenance |
|---|---|---|
| CoreWeave total debt | ~$50B | [1×: LSEG via Reuters via startupfortune.com] |
| CoreWeave bond yields (some issues) | ~15–16% | [web: startupfortune.com] |
| CoreWeave debt insurance cost | ~1,200bp (vault had ">1,000bp" on 16 Oct) | [web: startupfortune.com] |
| Implied 5Y default probability | >60% (common recovery assumptions) | [web: startupfortune.com] |
| 14 Oct close: CRWV / NBIS / ORCL | −15.46% / −10.08% / −8.83% | [1×: startupfortune.com] |

**CoreWeave Q2 2026**

| Item | Figure | Provenance |
|---|---|---|
| Revenue | $2.575B, +112% YoY | [web: startupfortune.com] |
| Net loss | $626M | [2 sources: startupfortune.com; vault 2026-08-15 note] |
| PP&E spend | $6.422B | [web: startupfortune.com] |
| Operating cash flow | $679M | [web: startupfortune.com] |
| Capex / OCF | ~9.5× [est.] | derived |

**Demand-side and industry**

| Item | Figure | Provenance |
|---|---|---|
| AWS capacity (Jassy, 23 Oct 2026) | largely sold out through 2027, significant commitments into 2028 | [2 sources: startupfortune.com; vault 2026-10-23 note] |
| Gartner neocloud forecast | 80% cease independent operation by 2030 | [1×: Gartner via startupfortune.com] |
| Silicon Data index launch | May 2025 (first daily GPU-rental benchmark) | [web: startupfortune.com] |

## Contradiction Check
**Challenges [[Theses/NVDA - Nvidia]] §Mental Models #18 (price-vs-volume decomposition), with a sharper instrument than the 24 October note.** #18 reads volume (sold out) and price ("rental deflation toward $2.50–3.00 by Q4") as diverging. [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]] made that case with the a16z/Ornn H200 series. This note adds the H100 leg on Silicon Data, the index CME's rental futures settle against: the H100 is inside the $2.50–3.00 band, but it got there by rising 44% off $2.00. The Q4 number #18 forecast has effectively printed, with the sign reversed. Analysis: the a16z/Ornn H100 figure (+~35% from 1 January) and this +44% (from 9 December) use different series and bases and should not be averaged. The "+45% since December" Social Capital figure in the 24 October note is very likely this Silicon Data series, but the sources do not say so; treat that as inference. Still rental colour, not an Nvidia P&L print. No conviction or status change.

**Supports [[Theses/NBIS - Nebius Group]] pricing-power reading; flags a market-pricing gap rather than a thesis change.** The Nebius list ($4.50) sits about 1.56× the market index ($2.88) and about 1.13× Runpod's $3.99 SXM rate, so Nebius is still priced as a premium provider after the hike, consistent with [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]]. The article's real contribution for NBIS is the two-variable split: scarcity helps every owner of energised GPUs, while the credit leg is issuer-specific. NBIS fell 10.08% with CoreWeave on 14 October, so the market is applying the CRWV credit discount to NBIS anyway. That is the setup Insight #5 (prepay-funded vs GPU-collateralised capital) is meant to exploit. The article gives no Nebius active-MW figure, contracted rate or funding print, so the Q3 binaries (HIGH ≥600MW active plus ARR and monetisation legs; LOW active-power miss or >15%-dilutive raise; CLOSE on primarily GPU-collateralised funding) are untouched.

**Extends [[Theses/CRWV - CoreWeave]] Risks #9 (unsecured credit repricing) and Insight #2 (credit leads equity).** The vault logged 5Y CDS ">1,000bp" on 16 October ([[Research/2026-10-16 - NBIS CRWV - CoreWeave Bonds Turn Distressed Neocloud Cost of Capital - news]], [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]]). About 1,200bp with an implied >60% five-year default probability is a further leg wider. Q2 capex at about 9.5× operating cash flow is the arithmetic behind it. Low-signal for CRWV: it is not a holding, and nothing here is a covenant or maturity event.

**Weak read for [[Theses/ORCL - Oracle Corporation]]** (−8.83% on 14 October) and [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: contagion colour only, already covered by [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]].

**Honest overlap read.** The Nebius list hike, the Jassy remark, the ~15% CoreWeave yields and the $626M Q2 loss are already in the vault. The incremental content is the Silicon Data H100 index level and path, the Runpod print, the ~1,200bp / >60% PD credit pricing, the exact 14 October closes, and CoreWeave's capex-versus-OCF gap. That is enough for a distinct note, not a thesis-moving one.

**What would break this read.** (1) Silicon Data H100 index rolling back below $2.50 as Rubin volume lands; (2) CME H100 futures curve pricing a steep backwardation into 2027; (3) Nebius or CoreWeave Q3 disclosures showing realised H100 rates well below list.

## What to Watch
- **Silicon Data H100 index vs $2.88**: the first daily, futures-settling H100 series in the vault. A print below $2.50 would revive #18 deflation; a hold above $2.88 through Rubin ramp retires it.
- **NBIS-vs-CRWV equity correlation on credit days**: if NBIS keeps falling 10% when CRWV CDS widens, the market is not yet pricing the funding-quality split.
- **CoreWeave CDS above or below ~1,200bp into its Q3 print**, the cleanest contagion gauge for the neocloud cost of capital.
- **Nebius Q3 (10 Nov)**: whether the 1 October list hike shows up in ARR or margin commentary.

## Source Excerpts
> "Silicon Data's H100 Rental Index, launched in May 2025 as the first daily benchmark of its kind for GPU rental pricing, rose from $2 per GPU-hour on December 9, 2025, to $2.88 on October 24, 2026, a 44% increase." — Startup Fortune, 25 Oct 2026 [web: startupfortune.com]

> "The cost of insuring its debt climbed to about 1,200 basis points, a level that can imply a five-year default probability above 60% under commonly used recovery assumptions." — Startup Fortune [web: startupfortune.com]

> "The equipment itself is scarce and getting more expensive to rent by the week. The financing behind the companies racking that equipment is what's shaky." — Startup Fortune [web: startupfortune.com]

> "Those two charts, one climbing because demand is real, one climbing because debt is real, are going to keep moving in the same direction for a while. They're measuring different things." — Startup Fortune [web: startupfortune.com]
