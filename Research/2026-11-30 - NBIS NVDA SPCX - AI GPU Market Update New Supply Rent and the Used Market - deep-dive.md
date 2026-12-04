---
date: 2026-11-30
tags: [research, neoclouds, gpu-rental, used-gpu, residual-value, gpu-financing, NBIS, NVDA, SPCX, CRWV]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://buysellram.com/blog/ai-gpu-market-update'
source_type: deep-dive
propagated_to: ['NBIS', 'CRWV', 'NVDA', 'SPCX']
---

<!-- vault_filename: 2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive.md -->

# AI GPU Market Update

*BuySellRam, "AI GPU Market Update: New Supply, Rent and the Used Market" (BSR Admin, published 28 Nov 2026 17:33 UTC = 29 Nov 04:33 Sydney time; data as of 26 Nov 2026). 1,330 dated price observations.*

## Thesis Delta

Consensus, after the 24 Nov neocloud sell-off on SpaceX's Blackwell spot cut ([[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]]), prices GPU fleets as fast-depreciating assets whose rental curve has just turned; this dataset implies the opposite for the Hopper vintage: H100 rent indices were still at or near the year's highs on 24 Nov (Silicon Data $3.10, Ornn $3.16, +29.6% y/y on the Q3 average), a used 8-GPU H100 server traded at about $235,000 in September 2026, *above* the ~$210,000 it fetched in September 2024, and gross rent repays a used server in 17–20 months at 70% utilisation. For [[Theses/NBIS - Nebius Group]], [[Theses/SPCX - SpaceX]] and [[Theses/CRWV - CoreWeave]] the residual-value leg of fleet economics is stronger than the street's depreciation bear case assumes, and lenders' own residual curves (American Compute: 2–6% for a 36-month H100 deal signed in 2026) sit far below observed used prices. The risk the source points to is credit and concentration (CoreWeave 2032 notes at 14%, Nvidia's $118B guarantee exposure, ~300,000 CoreWeave GPUs rolling off in 2027–28), not rent. For [[Theses/NVDA - Nvidia]], Hopper re-contracting at up to 2× and used H200 servers priced near new quotes support the installed-base-value argument. Conviction-trigger touch: SPCX → CLOSE leg (D&A lives vs demonstrated CSA duration) and NBIS insight #6 (vintage cash-rate) both get indirect evidence that an older vintage keeps earning cash after its first contract; flag-only for /sync, no status implication.

## Summary

BuySellRam, an ITAD firm that buys used GPUs and servers (it links its own GPU buyback service in the piece), assembled 1,330 price observations collected 25–26 Nov 2026 from eBay completed sales, Japanese auctions, dealers, brokers, price trackers, the pricing pages of 29 cloud providers, three rental indices, company filings and calls, and new-hardware resellers. Each row records source link, applicable date and price type (completed sale, ask, list, index, estimate or forecast). The article's central puzzle is that Nvidia just reported a record $107.6B data center quarter, yet renting an H100, a chip first shipped in 2022, costs more now than a year ago. Its answer is that the binding constraints on new supply are memory, advanced packaging and powered buildings, not GPU dies, so older generations keep earning and the used market is priced off rent rather than off age. It explicitly treats AMD and Google TPUs only as competition at the edges.

The mechanism runs in three steps. First, supply is constrained upstream: Kress named wafers, substrates and advanced packaging as limits and said guidance accounts for whether customers' data centers are ready; SK hynix says DRAM and HBM are effectively sold out through 2029 and Samsung's 2027 HBM is sold out; memory costs push Nvidia's gross margin to a 71–72% trough this quarter and drive list-price increases from late January 2027, while server OEMs have repriced signed contracts by up to 45%. Second, rent therefore rises across generations, including Ampere and Hopper, confirmed by three independent indices and by company disclosures (Nvidia, CoreWeave, IREN). Third, used values follow rent: the right comparison is a whole 8-GPU server against a year of rental income, and on that basis used H100 servers at $24,400–29,400 per GPU pay back in 12–14 months of fully billed gross rent, 17–20 months at 70% billing. The author stresses this link is weaker for loose SXM modules, which only fit a matching HGX baseboard and can fall on a retirement wave even if rent holds near $3.

The article is careful about its own scope. It separates completed sales from asks (asks for loose cards can run 2× sales), separates form factors (an A100 80GB PCIe sold for about twice the SXM module), and treats model values (Silicon Data's $24,399 residual) as models, not sales. It admits the samples are thin: Hopper eBay medians rest on 6–16 sales each, seven of 16 H100 SXM sales came from one seller, no H100 card sold outside eBay, no auction or bankruptcy result exists for H100-class hardware, no ITAD buyback price or GPU-server lease payment is public, and no used B200/B300 sale appeared outside China. A verification pass re-opened 84 sampled rows and found no transcription or per-GPU arithmetic errors but corrected one wrong eBay price, one stale index value and several labels.

The risk section reframes where stress would appear first: in credit, not rent. GPU-backed borrowing hit $48.4B in 2026 by 10 October versus $6.6B in all of 2025, and spreads compressed from SOFR+9.62% (CoreWeave 2023) to SOFR+2.25% (A3-rated facility, March 2026), but lenders price the customer and contract length, not the GPU's future value, so renewal risk stays with the borrower. CoreWeave's August facility runs about five years against contracts averaging about three. The piece closes with three 2027 scenarios (tight, gradual cooling, sharp reset) and five monthly indicators to tell them apart. It is an ITAD vendor's market report, so it has a commercial interest in a healthy used market, but its numbers are sourced row by row and its conclusions are hedged.

## Framework / Mental Model

**1. Used-GPU price taxonomy ("what is sold, and did money change hands").** The author's method for reconciling disagreeing used prices has two axes. *Unit*: loose SXM module (only usable on a matching HGX baseboard, thinnest buyer pool), PCIe card (drops into standard servers, sells at a premium to the SXM version of the same chip), whole 8-GPU HGX server (carries CPUs, memory, NVSwitch board, often warranty; priced per GPU by dividing by eight). *Price type*: completed sale > broker indicative range > model residual > dealer ask, in descending reliability. Applying it: offers should be set from realized sales, never asks, and each form factor priced as its own market.

**2. Rent-to-used-price payback.** Months to recover = price per GPU ÷ (rent per GPU-hour × 730 hours × share of hours billed), compared on a whole-server basis, before power, space, staff and financing. Applied with Silicon Data's one-year rate, spot index and a lower-rent September case at 100% and 70% billing.

**3. Three 2027 scenarios with five monthly indicators.** (a) Supply stays tight: memory, packaging, power keep shipments short, hyperscalers absorb Rubin, older GPUs re-contract at or above original prices; Hopper holders win. (b) Gradual cooling: Rubin volume and new memory arrive 2H27, newest-chip rents ease first, each older generation steps down a tier, used prices drift lower. (c) Sharp reset: AI revenue disappoints or financing tightens, some neoclouds fail, liquidation lots appear, H100 rents fall toward today's A100 level (~$2). Indicators: (1) H100 rent index (Silicon Data or Ornn): near $3 → case (a), slide toward $2 → case (c); (2) B300 on-demand median: several months of decline marks case (b); (3) CoreWeave and other neocloud 2027 renewal prices; (4) neocloud bond yields and new GPU-backed loan spreads; (5) hyperscaler 2027 capex guides (late Jan/Feb) and Nvidia's late-February results.

**4. Retirement by revenue per megawatt.** When power is the binding input, an operator retires an old GPU because a newer one earns more per megawatt, not because the old one stopped working; revenue per MW therefore sets the timing of used supply.

## Evidence

**Demand, supply and Nvidia (Q3 FY27, quarter to 25 Oct 2026)**

| Metric | Value | Tag |
|---|---|---|
| Nvidia revenue | $115.8B, +103% y/y | [web: investor.nvidia.com] |
| Data center revenue (incl. networking) | $107.6B, +110% y/y | [web: investor.nvidia.com] |
| Q4 guide | $130B, no China DC compute | [transcript] |
| Vera Rubin first-quarter shipments (from Aug) | nearly $20B | [transcript] |
| Hyperscaler share of DC revenue | ~$60B | [1×: BuySellRam] |
| AI clouds, industrial, enterprise share | ~$47B, nearly 3× y/y | [1×: BuySellRam] |
| MSFT+GOOGL+AMZN+META Q3 capex | $201.9B, +108% y/y | [1×: BuySellRam] |
| Purchase commitments | $390B (from $279B) | [web: nasdaq.com] |
| Gross margin trough guide | 71–72% this quarter | [transcript] |
| China licensed Hopper sales in quarter | $2.4B, since stopped | [transcript] |
| Cloud industry backlog (Kress) / CoreWeave backlog | $2.5T / $132.5B | [transcript] |
| Token prices since May | down nearly 60% | [transcript] |
| Server price increases after signing | up to 45%; GPU servers +20–30% | [web: tomshardware.com, FT] |
| RTX PRO 6000 list | $13,250 (Jun) → $16,000 (mid-Aug) | [web: ghacks.net] |
| Huang resigned / reinstated | 11 Nov / 22 Nov (announced 23 Nov) | [8-K] |

**Rent: on-demand medians, per GPU-hour, read 25 Nov 2026** [1×: BuySellRam, 29 provider pages]

| GPU | Neoclouds | AWS/Azure/Google/Oracle |
|---|---|---|
| A100 80GB | $2.08 (12 listings) | $4.10 (5) |
| H100 SXM | $3.90 (17) | $10.53 (6) |
| H200 | $4.59 (15) | $10.30 (4) |
| B200 | $7.99 (11) | $14.12 (2) |
| B300 | $9.50 (9) | $16.40 (2) |

Hyperscalers charge ~1.7–2.7× neoclouds; spot ran ~half on-demand at the same provider for H100/H200/B200.

**Rent indices and contract disclosures**

| Series | Reading | Tag |
|---|---|---|
| Silicon Data H100 neocloud index | $1.86 (Feb 2025) → $2.00 (Dec 2025) → $3.10 (24 Nov 2026); Q3 avg +29.6% y/y | [web: silicondata.com] |
| Silicon Data H100 one-year / two-year | $2.81 / $2.74 (24 Nov); one-year $2.40 on 30 Sep | [web: silicondata.com] |
| Ornn H100 executed-trade index | $3.16 (24 Nov) | [web: ornnai.com] |
| SemiAnalysis H100 monthly | $2.92 (Apr) → $3.34 (Oct); one-year IQR $2.50–3.30 | [web: semianalysis.com] |
| Silicon Data B200 | $4.40 (1 Jan) → $6.94 (24 Nov); one-year $6.44 | [web: silicondata.com] |
| Silicon Data hyperscaler H100 | Q2 avg $7.45 → $7.06 (25 Nov) | [web: silicondata.com] |
| Silicon Data quarterly avg moves | H100/A100 single digits; H200 +13% | [web: silicondata.com] |
| Silicon Data A100 | Q3 avg +5.8% q/q, but ended Q3 3.7% below start | [web: silicondata.com] |
| Nvidia (Kress) | Hopper re-contracted up to 2× original; B300 rates +60% since launch | [transcript] |
| CoreWeave | Ampere/Hopper prices +30–50% vs original contracts; new 4–5-yr deals $20–25M per MW-yr | [transcript] |
| IREN | H100s re-contracted at 2× prior price | [1×: BuySellRam] |
| Crusoe on-demand from 1 Dec | H100 $3.90→$4.50; H200 $4.29→$5.40; B300 $8.96→$9.90 | [web: crusoe.ai] |
| GetDeploying 23-model median | +29% y/y, +3.1% over 4 weeks; H100 +32% y/y | [web: getdeploying.com] |
| H200 reserved (published) | one-year median $3.00 (7 providers); three-year $2.37 (5) | [web: amcompute.com] |
| H200 indices (25 Nov) | Ornn $6.69 vs Silicon Data $3.66 | [2 sources] |
| Published one-year H100 neocloud prices | only two: $3.26 and $5.17 (Verda) | [1×: BuySellRam] |
| Availability (AIMultiple Nov) | 12.6% of B300 and 18.5% of H100 listings marked available | [web: aimultiple.com] |

**Used H100 SXM, per GPU**

| Source and measure | Per GPU | Date | Tag |
|---|---|---|---|
| American Compute typical completed sale, loose module | $14,250 | Aug | [web: amcompute.com] |
| American Compute median dealer ask, loose module | $16,576 | Aug | [web: amcompute.com] |
| CCIR median of 14 eBay sales, loose module | $17,025 | 180d to 23 Nov | [1×: CCIR] |
| BuySellRam eBay sample, 16 sales, loose module | $21,275 ($20,000 ex open-box, 11 sales) | 27 Aug–25 Nov | [1×: BuySellRam] |
| Compute Exchange broker range | $22,000–27,000 | Q3 | [1×: Compute Exchange] |
| Silicon Data model residual (not a sale) | $24,399 | 24 Nov | [web: silicondata.com] |
| American Compute used 8-GPU server value | $24,400 | Aug | [web: amcompute.com] |
| EPOKA 8-GPU server sales (chart) | ~$29,400 | Sep | [1×: secondary report] |
| Hashrate Index refurbished server median ask | ~$31,000 | late Nov | [1×: Hashrate Index] |
| New 8-GPU H100 servers, two list prices | ~$36,000–40,000 | Nov | [2 sources] |

**Used server price history (8-GPU, EPOKA chart, >200 sales)** [1×: certifiedstrategic.com, secondary]

| | Sep 2024 | Sep 2025 | Sep 2026 |
|---|---|---|---|
| H100 server | ~$210,000 | ~$145,000 | ~$235,000 |
| H200 server | ~$250,000 | ~$276,000 | ~$345,000 |

Hashrate Index refurbished H100 server ask ~$247–248K since mid-Sep; new >$280K. American Compute used HGX H200 $348,500 (limited sample); new 8-GPU H200 quotes $298K–400K, median ~$331K (8 configs). WhiteFiber sold 126 H200 units (~1,000 GPUs) for ~$26.1M ≈ $26,000/GPU ≈ $207K/server [10-Q].

**eBay completed sales, 27 Aug–25 Nov** [1×: BuySellRam]

| Card | Median | Sales |
|---|---|---|
| H100 SXM module | $21,275 | 16 |
| H100 PCIe | $29,275 | 6 |
| H100 NVL | $29,500 | 6 |
| A100 80GB PCIe | $15,700 | 12 |
| A100 80GB SXM module | $8,000 | 5 |
| A100 40GB PCIe | $4,150 | 24 |
| L40S | $7,300 | 8 |
| V100 32GB PCIe | $999 | 29 |

Used vs median new ask: H100 PCIe ~81%, H100 NVL ~86%, L40S ~77%. IT Creations asks for used H100 NVL $54,950–59,500 (~2× eBay median). A100 40GB dealer ask $9,445 vs typical sale $3,207 (~3×); H100 SXM ask/sale ~1.16×. Yahoo! Auctions A100 40GB closed ¥507,100 (~$3,170) on 1 Sep. H200 NVL: 13 eBay sales, median $32,500 vs new ask $33,895 and used ask ~$64,500; one H200 SXM module sale at $44,950. American Compute's realized A100 80GB SXM price fell about a third in the year to August.

**Payback on a used 8-GPU H100 server (gross rent, before opex)** [est.: BuySellRam arithmetic]

| Rent, share billed | $24,400/GPU | $29,400/GPU |
|---|---|---|
| $2.81 one-year, 100% | 12 mo | 14 mo |
| $2.81 one-year, 70% | 17 mo | 20 mo |
| $3.10 index, 100% | 11 mo | 13 mo |
| $3.10 index, 70% | 15 mo | 19 mo |
| $2.40 Sep one-year, 100% | 14 mo | 17 mo |
| $2.40 Sep one-year, 70% | 20 mo | 24 mo |

H200 bought at ~$43,100/GPU (EPOKA Sep) at the $3.00 one-year reserved median: ~20 months of round-the-clock rent [est.].

**China**

| Item | Value | Tag |
|---|---|---|
| Grey-market 8-GPU H200 server (end-Oct) | >6M yuan (~$900K), ~3× a year earlier | [1×: TNW/Reuters] |
| H200 units resold (SMM, 10 Nov) | bought 4.8M yuan early Sep, resold 6.0M after lease fell through | [1×: SMM] |
| Guangdong 64-server H200 three-year lease | ~135,000 yuan/server/month ≈ $3.45/GPU-hr | [1×: SMM] |
| H200s waiting in Hong Kong (early Nov) | ~600,000 | [1×: Reuters] |
| A100 80GB 8-GPU server (Jul) | ~1.17M yuan ($173K), ~1.8× US used | [1×: SMM] |
| H100 complete system spot (Sep) | ~3.4M yuan (~$507K), ~2× EPOKA if 8-GPU | [1×: SMM] |
| DOJ diversion case (Mar) | ~$2.5B purchases, ≥$510M allegedly diverted | [web: justice.gov] |

**Financing, accounting and credit**

| Item | Value | Tag |
|---|---|---|
| New GPU-backed borrowing | $48.4B in 2026 to 10 Oct vs $6.6B in 2025 | [web: amcompute.com] |
| CoreWeave GPU loan cost | SOFR+9.62% (2023) → SOFR+2.25% (A3, Mar 2026) | [web: coreweave.com] |
| Loan pricing, IG customers / others | SOFR+2.25–3.00% / SOFR+4.00–5.50% | [web: amcompute.com] |
| Lease/vendor finance, no IG customer | 9–10% fixed | [web: amcompute.com] |
| American Compute residual guidance, 36-mo deal signed 2026 | HGX H100 2–6%; B200 16–46% of original | [web: amcompute.com] |
| American Compute 2026 band, H100 server | 27–53% of original list (below today's used prices) | [web: amcompute.com] |
| Burry depreciation understatement | $176B over 2026–28 | [web: fortune.com] |
| CoreWeave unsecured 2032 notes | 14% yield on 11 Nov | [1×: FINRA via FourWeekMBA] |
| CoreWeave GPUs off contract | ~130,000 (2027), ~170,000 (2028) | [transcript] |
| Nvidia max guarantee exposure | $118B, of which $105B OpenAI Ohio campus (first building FY29); no payments made | [web: Nvidia CFO commentary] |
| Nvidia neocloud-agreement commitments | $32B | [web: Nvidia CFO commentary] |
| CME H100/B200 rent futures | delayed; CFTC review to 8 Jan 2027 | [web: cftc.gov] |
| CBRE N. America primary vacancy | record-low 1.4% (1H26) vs 1.6%; supply +33.7% | [web: cbre.com] |
| Used HGX H100 vs new HGX B300 | ~$24–29K vs ~$67,500 median list per GPU (13 configs) | [1×: BuySellRam] |
| Dell order dispute | $62–70M extra asked on a $549M signed order | [1×: BuySellRam] |

**Export rule (Federal Register 2026-23529, published 19 Nov):** licences for ECCN 3A090/4A090 exports, reexports and in-country transfers to/within Indonesia, Malaysia, Singapore, Thailand and Brazil (US-HQ exclusion with reporting), and for supplying data centers providing >12M aggregate TPP to China/Macau/D:5-headquartered companies [web: federalregister.gov].

## Contradiction Check

**[[Theses/CRWV - CoreWeave]] insight #2 and [[Sectors/Neoclouds & GPU-as-a-Service]] §Investor heuristics (the "DDTL collateral mechanic is broken" bear angle, premised on rental rates down 50–70% from peaks): challenged.** Every H100 index in this dataset is up 29–32% y/y, CoreWeave's own Ampere/Hopper fleet re-priced 30–50% above original contracts, and a 2022-vintage H100 server sold for more in September 2026 than in September 2024. Second-cycle re-rent economics look better than the collateral-cliff framing assumes, at least on today's prints. The caveat the source supplies itself: Silicon Data reads the 30–50% as mid-2025 contract vs today, not a one-quarter move, and the 2025 trough (H100 $1.86 in Feb 2025, servers ~$145K in Sep 2025) shows how fast this reverses. The credit leg of the bear case survives intact: 2032 notes at 14%, five-year facilities against ~three-year contracts, and lenders explicitly not underwriting residual value.

**[[Theses/NBIS - Nebius Group]] insight #6 (Rubin decouples reported growth from incremental ROIC) and insight #5 (prepayment keeps NBIS out of the DDTL trap): mixed.** The payback table supports the idea that an *old* vintage keeps generating cash, which helps NBIS's Hopper/Blackwell installed base. It does nothing for the insight's actual target, the return on a ~$183K-per-GPU Rubin tranche, and the source flags that a one-year contract at today's rates carries the risk that Rubin capacity loosens the market during 2027. The American Compute loan grid (IG-customer debt at SOFR+2.25–3.00%) is the price at which NBIS's $775M secured facility (SOFR+2.50%) sits, consistent with the thesis's → CLOSE trigger watch on GPU-collateralised funding; nothing here moves the Q3 power/ARR trigger.

**[[Theses/SPCX - SpaceX]] insight #2 (demand printed, capital recovery not) and the → CLOSE trigger (D&A lives exceed demonstrated CSA duration): partially supports the bull rebuttal.** If H100s keep earning at ~$3 three-plus years after launch and H200 server prices are rising year on year, a 90-day-terminable CSA is less fatal than the thesis assumes, because the hardware re-rents. Against that: SpaceX's reported ~$5/hr offer for the ~50,000-GPU H200 cluster Anthropic may not renew sits between the $3.00 reserved median and Ornn's $6.69, and above Silicon Data's $3.66, so the re-rent price is genuinely uncertain, and SpaceX's own small-cluster Blackwell spot cut (26 Nov note) is exactly indicator #2 (B300/Blackwell spot decline) for scenario (b). Low signal on Connectivity.

**[[Theses/NVDA - Nvidia]] §Bear Case / §Risks: supports demand, adds to the financing-risk ledger.** Hopper re-contracting at up to 2×, used H200 servers priced near new quotes and a 1.4% data center vacancy rate support the installed-base value argument. The source lines up the counterweights in one place: $118B maximum guarantee exposure ($105B to one OpenAI campus), $32B of neocloud commitments, the AI-cloud/enterprise customer group (~$47B, nearly tripled) carrying more credit risk than hyperscalers, Huang's 11-day resignation/reinstatement, China absent from guidance, and Google TPU and AMD Helios external deliveries that could limit 2027–28 pricing.

**Against prior vault research:** the 2 Nov note ("H100 rental prices showing signs of a decline", 19% below the October average) and the 26 Nov SpaceX spot-cut note are not confirmed in the H100 series here: Silicon Data, Ornn and SemiAnalysis all sit near $3.1–3.3, GetDeploying is +3.1% over four weeks and Crusoe raises list prices on 1 Dec. The cooling, if real, is at the Blackwell top end, matching scenario (b)'s "newest rents ease first". Source bias: BuySellRam buys used GPUs, so a strong used market is commercially convenient for it; the row-level sourcing and stated sample limits mitigate but do not remove that.

**Mental-model triggers (for /sync):** capital-cycle (supply constraint upstream in memory/packaging/power extends asset lives), collateral-value vs credit (lenders price counterparty, not residual), and reflexivity in neocloud funding (bond yields as the first stress signal).

## Source Excerpts

- "Nvidia's data center revenue reached a record $107.6 billion last quarter, yet renting an H100, a chip first shipped in 2022, costs more now than a year ago."
- "At Silicon Data's November 24 rate of $2.81 an hour for a one-year H100 rental, gross rent would cover the price of a used 8-GPU H100 server in about 17 to 20 months at 70% billable utilization, if the rate holds and before operating costs."
- "Lenders mostly price the customer's credit and the contract length, not what the GPUs will be worth later... That leaves the renewal risk with the borrower."
- "Even American Compute's band for 2026 itself, 27–53% of an H100 server's original list price, sits below today's used server prices."
- "The signals that would show stress first are credit, not rent."
- "CoreWeave has about 130,000 GPUs coming off contract in 2027 and about 170,000 in 2028. The prices they re-sign at will show whether older GPUs keep earning once Rubin is in volume."
- "When power is the limit, an operator retires an old GPU because a newer one earns more per megawatt, not because the old one stopped working."
- "If a wave of identical modules is retired at once, module prices could fall even while rent stays near $3."
- "The often-quoted '$25,000–35,000 for a used H100' comes from asks or from price-guide pages without a source."
