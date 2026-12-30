---
date: 2026-12-30
tags: [research, neoclouds, GPU-as-a-Service, NBIS, ANT, '000660', MRVL, NVDA, CRWV]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
propagated_to: [NBIS, ANT, CRWV, '000660', MRVL, NVDA, TSM, NET, PANW, BTC-CRYPTO]
source: 'https://ilyadushin.substack.com/p/the-compute-deflation-wave-hits-spot'
source_type: deep-dive
---

# The Compute Deflation Wave Hits Spot Markets. Why B200 and H100 Rental Rates Are Rolling Over?

*Ilya Dushin, published 28 December 2026 at 22:09 AEDT. Full free article. Primary holding: [[Theses/NBIS - Nebius Group]] (Full 25%+ in [[Live Portfolio]]). The article does not mention Nebius by name.*

## Thesis Delta

The bullish consensus described by Dushin assumes the November–December drop is largely seasonal, and [[Macro & Technology/AI Supply-Demand Considerations to 2030]] expects the market to remain tight through 2027 → this source implies that commissioned Blackwell supply, debt-driven discounting and labs moving to custom silicon have already ended unconditional compute scarcity. For Nebius the risk is that the next renewal and the next loan reset at these lower prices; for Anthropic the same move lowers the cost of flexible capacity. No conviction or status change is proposed.

**Conviction-trigger touches (flag only):** indirect pressure toward LOW on [[Theses/NBIS - Nebius Group]], whose LOW trigger includes AI-cloud adjusted EBITDA margin below 35% in a quarter, and indirect support toward HIGH on [[Theses/ANT - Anthropic]], whose HIGH trigger includes compute and infrastructure at or below 50% of revenue. The article reports neither measured variable, and no trigger is met.

## Summary

Dushin argues that in capital-intensive commodity markets such as ocean freight, telecom bandwidth and memory, the spot price of physical capacity turns before hardware vendors revise guidance or analysts cut multiples. He reads newly released Ornn data as the clearest warning since the generative AI boom began. Ornn tracks closed spot and short-term contract transactions. This matters because, during 2025 and 2026, hyperscalers and neoclouds kept published list prices sticky while filling racks through off-list discounts, free setup credits and flexible burst terms. The realized H100 rate of $2.66 per hour now sits just below the $2.70 baseline in his 19 September 2026 SSRN working paper, and he presents the decline as confirmation of that paper's prediction that real revenue per accelerator-hour would fall through 2026–2028.

Across the quarter, the four newer accelerators were volatile and peaked in mid-October to mid-November before falling, whereas workstation and legacy cards stayed flat. Dushin concedes that exhausted year-end IT budgets could explain a few percentage points of the drop, but says seasonality does not explain a 21% monthly decline on a new flagship chip. He gives five structural causes: expanded TSMC CoWoS capacity, with chips shipped in mid-2026 only now becoming rentable; leveraged neoclouds cutting prices to service fixed debt; a narrow pool of frontier-lab buyers for Blackwell, which leaves excess capacity to be sold to enterprises that prefer cheaper cards; anchor tenants moving to custom silicon; and serving-efficiency gains that reduce the GPU-hours needed for a given volume of tokens.

The claimed consequences for 2027 are conditional on closed-deal rates failing to rebound sustainably in Q1 2027 and continuing toward the legacy operating-cost floor. Dushin expects API-first model providers and enterprise software builders to gain gross margin, private-credit and data-centre SPV lenders to restructure loans and force neocloud consolidation, and hardware buyers to stop paying peak prices for depreciating assets two to three quarters after the rental rollover. He compares the transition to fibre-optic bandwidth in 2001 and to cloud storage, dating the end of unconditional scarcity to November 2026. The scope is the spot and short-term market for six Nvidia accelerators; the article gives no data on multi-year contract pricing or on the share of capacity sold on spot terms.

## Framework / Mental Model

**Two pricing regimes above an operating-cost floor.** Dushin's September paper, *Structural Imbalances in the Generative AI Market*, set four falsifiable predictions; the article quotes only the second, that effective realized revenue per accelerator-hour falls in real terms as efficiency and new supply outrun monetized demand. Applied to closed transactions, it separates two regimes:

- **Commoditized legacy silicon:** rental equals electricity, cooling, rack space and basic maintenance. Operators switch servers off rather than rent below this marginal cost, so the price is stable.
- **Deflating frontier silicon:** rental equals the operating-cost floor plus capital recovery and scarcity rent. The premium over the legacy rate is Dushin's measure of that surplus, and its compression signals excess supply. This comparison is across different chips with different power and space requirements, which he does not adjust for.

**Inverted Jevons.** When tokens per second per chip grow faster than paid end-user token volume, developers rent fewer GPU-hours to serve the same customers. Dushin says efficiency spreads at the speed of open-source code, while enterprise adoption moves at the speed of IT procurement, legal review and workflow redesign, so the demand response expected by hardware bulls arrives later.

## Evidence

### Closed rental rates, October to late December 2026

Ornn data as relayed by Dushin; the chart covers biweekly intervals from 5 October 2026.

| Accelerator | October start and other Q4 moves | Late December | Latest monthly or peak change | Provenance |
|---|---|---|---|---|
| B300 | ~$11.80/hr start; above $14.00/hr mid-October; below $10.00/hr early November | $9.70/hr | ~−31% from peak | [1×: ilyadushin.substack.com, citing Ornn] |
| B200 | ~$8.10/hr start; ~$6.70/hr mid-October; ~$9.80/hr peak early November | $7.74/hr | −21% m/m | [1×: ilyadushin.substack.com, citing Ornn] |
| H200 | ~$4.70/hr start; range $4.50–$7.50/hr; peak ~$7.50/hr mid-November | $4.98/hr | Autumn premium fully reversed | [1×: ilyadushin.substack.com, citing Ornn] |
| H100 | ~$2.50/hr start; ~$3.60/hr peak early November | $2.66/hr | −17% m/m; ~−26% from November peak | [1×: ilyadushin.substack.com, citing Ornn] |
| RTX PRO 6000 | Sideways $1.40–$1.55/hr for three months | $1.48/hr | Flat | [1×: ilyadushin.substack.com, citing Ornn] |
| A100 | $0.90–$1.00/hr for twelve weeks | $0.91/hr | Flat | [1×: ilyadushin.substack.com, citing Ornn] |

### Supply, demand and credit

| Item | Figure | Provenance |
|---|---|---|
| Dushin's September 2026 H100 baseline | $2.70/hr | [1×: ilyadushin.substack.com] |
| TSMC CoWoS capacity, 2025–2026 | ~35,000 → 120,000–140,000 wafers/month | [1×: ilyadushin.substack.com] |
| Lag from Nvidia revenue recognition to rentable instances | 3–6 months (networking, liquid cooling, grid energization) | [1×: ilyadushin.substack.com] |
| Hyperscaler funding shift | Operating cash flow below 100% of capex from mid-2026 | [1×: ilyadushin.substack.com] |
| Frontier-lab buyers for large Blackwell clusters | Barely a dozen globally | [1×: ilyadushin.substack.com] |
| Anthropic Google TPU commitment | Up to 1 million TPUs | [1×: ilyadushin.substack.com] |
| Custom-ASIC total cost of ownership saving | 30–50% | [1×: ilyadushin.substack.com] |
| Serving-efficiency growth per accelerator, 2026 | ~46% annualised (FP8/INT4, paged attention, continuous batching, distillation, speculative decoding) | [1×: ilyadushin.substack.com] |
| 2024–2026 GPU loan underwriting assumptions | H100 $3.50–$4.00+/hr; B200 $9.00–$12.00/hr | [1×: ilyadushin.substack.com] |
| Nvidia operating margin | 65%+ | [1×: ilyadushin.substack.com] |
| Lag from sustained lease-rate rollover to hardware order digestion | ~2–3 quarters | [1×: ilyadushin.substack.com] |
| AI infrastructure capital requirement cited | $1.4 trillion | [1×: ilyadushin.substack.com] |

### Derived comparisons

| Item | Figure | Provenance |
|---|---|---|
| Change from early October to late December | H100 +6%; B200 −4%; B300 −18% | [est., from approximate October starting rates] |
| Current rate versus loan underwriting assumptions | H100 −24% to −34%; B200 −14% to −36% | [est.] |
| Blackwell premium to A100 | B200 8.5×; B300 10.7× | [est.] |
| B200 change since 20 December Ornn reading of $7.87/hr | −1.7% | [est.; prior reading from [[Research/2026-12-22 - NBIS NVDA CRWV - Nvidia Wants First 5 Dollars an Hour From Each Vera Rubin Chip Rental - news]]] |

## What is new versus prior vault coverage

The December decline itself was already filed. [[Research/2026-12-22 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Fall in December and Blackwell Payback Cushion - news]] reported Jefferies' 7.4% average decline across five GPU models early in the month, and [[Research/2026-12-27 - NBIS CRWV NVDA - CoreWeave Says 2027 Demand Is 10x Spare Supply as B200 Offtake Falls to 4.17 - news]] recorded a weaker one-year B200 offtake price. This article adds a later six-accelerator cross-section and a combined explanation of the causes. It also conflicts on one point: Jefferies reported A100 prices down 7% in early December, while Dushin describes the A100 as completely flat for twelve weeks. The two series use different measures and should not be averaged.

## Analysis: read-through to the book

**NBIS.** The direct exposure is uncontracted capacity, renewals and new deals. Signed multi-year contracts delay the effect, but the 28 December log of [[Sectors/Neoclouds & GPU-as-a-Service]] records a wide spread by contract type: Nebius one-to-five-year capacity above $25B per GW, against Citi's cloud estimate of $11–14B per GW [1×: vault sector log, citing Citi]. A falling spot price gives customers a reference point when those contracts come up. The reported October Nebius on-demand list prices, recorded from leaked client notifications in [[Research/2026-09-17 - NBIS - Nebius Oct1 On-Demand GPU Price Hike - news]], were $4.50 for H100 and $8.50 for B200; current Ornn rates are about 41% and 9% below those respective list prices [est.]. Nebius may be less exposed than its most leveraged peers: an independent read in its thesis separates it from CoreWeave because more than $40B of committed revenue supports borrowing against contract payments. Distressed neocloud consolidation could also put energized capacity up for sale to better-funded buyers, though the article does not identify any such buyer.

**ANT.** Anthropic benefits as a buyer. Dushin says lower rental costs flow straight to gross margin for disciplined API-first labs, which overstates the speed of transmission for any lab with fixed commitments. The Anthropic thesis describes a barbell in which base-load obligations sit on custom silicon and peak capacity sits on Nvidia GPUs, consistent with the TPU deployment described here. Its SpaceX arrangement becomes cancellable on 90 days' notice after the January and March 2027 windows, so cheaper alternatives improve its negotiating position. Any savings passed on to customers through lower API prices would reduce the margin benefit. Anthropic's gain in buying flexibility is a loss of negotiating power for the platforms renting it Nvidia capacity.

**000660.** The knock-on to memory is delayed. If lower rental yields lead operators to slow accelerator purchases in two to three quarters, HBM orders for merchant Nvidia GPUs would follow. TPUs and other custom ASICs also consume memory, so a shift between accelerator types is less damaging to SK hynix than a reduction in total accelerator deployments. Long-term memory agreements provide additional insulation; the article itself gives no memory pricing data.

**MRVL.** Mixed. Migration to Trainium, TPUs, Maia and MTIA supports demand for custom silicon, where Marvell seeks a second-source position. A broader slowdown in cluster construction would hurt interconnect and networking demand whichever chip is deployed. The article does not name Marvell.

**NET and PANW.** Modestly positive as consumers and distributors of AI services. Cloudflare's inference and agent workloads become cheaper to serve if it can buy compute at lower rates, and the benefit depends on how much it retains rather than passing through. Palo Alto's AI security features would see a smaller cost benefit. Neither company is discussed.

**BTC short.** No meaningful read-through to the Bitcoin short, which rests on confidence in cryptographic ownership. A credit squeeze among data-centre operators that also mine Bitcoin would be an indirect channel only.

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights #5** (the second sale of the same machine can be the cheapest capacity to finance): challenged. The thesis already identifies renewal below a lender's assumed rate as the risk, and says a second prepaid customer releases cash without new hardware. Lower spot rates reduce both the renewal price and the advance a new customer will pay.
- **[[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights #4** (software and integration differentiate Nebius from interchangeable hardware operators): unresolved. Dushin treats neocloud hours as perishable commodity capacity, like airline seats. If Nebius customers renew because their training and inference workloads are integrated, its realized prices should fall less than Ornn's spot rates. That difference is the test.
- **[[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights #6** (Rubin decouples earnings growth from incremental ROIC): supported as a warning. Every newer generation lost its autumn premium within weeks. The article reports no Rubin price, so it cannot be compared directly with the thesis's $10 Rubin sensitivity.
- **[[Theses/NBIS - Nebius Group]] §Bear Case #2, #3 and #4** (funding gap, margin on occupied hours, customer becomes a competitor): supported. Custom-silicon migration reaches renewal pricing, duration and advances before it cancels existing agreements, which is how the thesis describes the sequence.
- **[[Theses/NBIS - Nebius Group]] §Conviction Triggers:** LOW includes quarterly AI-cloud adjusted EBITDA margin below 35%; Q3 was 53.2%. CLOSE includes Meta amending down or not drawing its $15B flexible tranche as MTIA ramps, and primarily GPU-collateralized funding of the capex gap. Dushin names MTIA among the custom-silicon programmes but gives no Meta-specific Nebius evidence. [[Theses/CRWV - CoreWeave]] is the closer match to the debt-financed operator he describes. Flag only.
- **[[Theses/ANT - Anthropic]] §Key Non-consensus Insights** (compute barbell; a demand shortfall reaches GPU rental prices before Anthropic's solvency): supported. Flexible Nvidia capacity is repricing downward while Anthropic builds custom-silicon base load. Its registered triggers measure reported compute costs as a share of revenue and actual repricing of SpaceX capacity, neither of which appears here.
- **[[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #1** (a customer can cut purchases without cutting its contractual commitment): potentially relevant on a lag. No HBM-specific trigger is touched.
- **[[Theses/MRVL - Marvell Technology]] §Conviction Triggers:** custom-silicon gains are directionally supportive, but none of the named Google, Trainium or Celestial conditions is addressed.
- **[[Macro & Technology/AI Supply-Demand Considerations to 2030]] §Summary:** challenged on timing. That note expects token demand to run above supply through 2027 and normalisation rather than a glut in 2028, while allowing a glut if customers release capacity or demand grows more slowly than delivered throughput. It also assumes larger efficiency gains than Dushin's 46%, but expects token demand growth to absorb them. Dushin gives no token-volume data, so he does not show the condition his own Inverted Jevons test requires.
- **Other linked notes:** [[Macro & Technology/Sustainability of AI Capex]] and [[Macro & Technology/AI Datacenter Financing Mechanism Design]] address the externally financed capacity most exposed to this decline. [[Theses/NVDA - Nvidia]] and [[Theses/TSM - Taiwan Semiconductor]] sit upstream; [[Sectors/Custom Silicon & Networking Semiconductors]] covers the substitute. [[Theses/NET - Cloudflare]], [[Theses/PANW - Palo Alto Networks]] and [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] have only the indirect links described above.
- **Mental models (hypotheses):** [[Generalist - Overview]] [G-4] · Perez cycles — infrastructure overbuild may be transferring surplus from financed builders to application companies. [[Generalist - Overview]] [G-3] · reflexivity — lower rental rates can reduce collateral values and lender advances, forcing more discounting. [[Generalist - Overview]] [G-14] · Jevons — the contrary hypothesis is that cheaper compute opens workloads that were previously uneconomic. [[Industry - Semiconductors]] #1 · bottlenecks — the end of the CoWoS constraint removed one support for rental pricing. [[Industry - Semiconductors]] #9 · spot leads contracts — the next signal should be 2027 contract renewals.

## Source caveats

- The author has a stake in his own earlier forecast and interprets the chart as validating it. He does not disclose Ornn's sample size, geography, contract mix or transaction volumes.
- The monthly declines start near the autumn peaks. H100 ended the quarter slightly above its early-October level, which qualifies the claim that the whole quarter shows a one-way collapse.
- The claim that a single threshold such as the A100 rate is a common floor for all accelerators ignores differences in power consumption and rack density.
- Concluding from a roughly 20% monthly drop in rental yield that payback now exceeds chip life depends on purchase prices, utilization and financing terms that are not shown. Jefferies, in the earlier vault note, estimated that B200 could fall well below current rates before payback exceeded 24 months.
- The reported December rotation by derivatives traders into frontier software labs and against merchant hardware is unsupported by figures.
- A sustained rebound in closed rates during Q1 2027, after enterprise budgets reset, would weaken the structural interpretation.

## Source Excerpts

> "effective realized revenue per accelerator-hour in AI cloud services will decline in real terms across 2026–2028 as efficiency gains and supply additions outrun monetized demand." — Dushin, restating prediction two of his 19 September 2026 working paper.
