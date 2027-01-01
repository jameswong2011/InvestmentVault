---
snapshot_of: "[[Theses/CRWV - CoreWeave]]"
snapshot_date: 2027-01-01
snapshot_trigger: sync
snapshot_batch: sync-2027-01-01-170536
snapshot_publish: true
publish: false
date: 2026-05-15
tags: [thesis, neoclouds, GPU-as-a-Service, AI-infrastructure, CRWV]
status: active
conviction: medium
sector: Neoclouds & GPU-as-a-Service
ticker: CRWV
source: CoreWeave Q1 2026 earnings (May 7 2026, $2.08B revenue, $99.4B backlog), DDTL 4.0 facility disclosure (March 2026, $8.5B IG-rated GPU-collateralized debt), NVIDIA $2B follow-on equity investment (January 2026), [[Research/2025-06-09 - CRWV - CoreWeave Deep Dive]]
key_metrics_last_refreshed: 2026-12-31
quartr_id: 20310
---

# CRWV - CoreWeave

## Summary

CoreWeave raised 2026 sales guidance to $13.0–13.3bn, but also guided to $37–39bn of capex and $1.05–1.15bn of interest expense in Q4 alone. At $44.87 on 8 December the underwriting question is whether the spread between signed rent and all-in capital cost survives refinancing; the $132.5bn September backlog includes estimates beyond accounting RPO and depends on delivery and availability. We cover CoreWeave as a comparator to held Nebius, not as a live position. [Q3 results and backlog definition](https://investors.coreweave.com/news/news-details/2026/CoreWeave-Reports-Strong-Third-Quarter-2026-Results/)

## Key Non-consensus Insights

**1. Counterparty concentration is mis-disclosed, not under-disclosed.** Sell-side flags 67% Microsoft as the concentration risk and accepts management's guidance that the share will "decline below 50% as OpenAI and Meta ramp." The actual risk is the opposite of decline: the OpenAI contract is $22.4B and Meta is $14B+, and the combined OpenAI + Meta + Anthropic addition to Q1 backlog was over $40B in a single quarter, so the mix shift away from Microsoft mechanically increases concentration to OpenAI (which has no operating cash flow and is itself financed by Microsoft) and to a small set of frontier labs whose training programs all face the same architectural-efficiency obsolescence risk. The market is treating the diversification narrative as risk-reducing; the mix shift is risk-redistributing within a tighter counterparty cluster. Lucent's 1999-2001 telco-capex concentration is the closest historical analog: Nortel and Lucent both believed customer diversification mattered while the underlying capex cycle was single-factor. *2026-08-15 Temple 8 Q2 cluster* (Meta +$21B, multi-year Anthropic, Jane Street $6B, backlog $104B excl. >$25B Q3 commitments) [1×: Temple 8] challenges the "no diversification" phrasing only at the surface: Jane Street is a new vertical, Meta is the existing cluster, Anthropic is unsized versus the $5B+ HIGH conjunct, so the insight's "risk-redistributing within a tighter counterparty cluster" read is not broken.

**2. The DDTL collateral mechanic is bull-cycle pattern recognition, not durable credit analysis.** The DDTL 4.0 facility's A3/A-low investment-grade ratings (Moody's, DBRS) are anchored on covenant DSCRs computed against contracted GPU rental rates, not market-clearing rates. GPU spot prices have already fallen 50-70% from peaks per debt-market commentary while underlying DDTL collateral is referenced at acquisition cost or original contracted rates. The 5-7 year initial-contract period creates an "amortization-cliff" structure: covenants hold while contracts are in primary term, then re-rent economics determine the back-end. If second-cycle re-rent rates compress at the rate Dylan Patel flagged (see [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]'s cluster-resign mechanic only works up to a bound), the IG rating is a backward-looking artifact, not forward credit protection. Jim Chanos has flagged this publicly; the market has not re-priced the credit.

> [!question] 2026-05-16
> Explain this dynamic further including pulling Jim Chanos' arguments

**3. NVIDIA's $40B+ AI equity portfolio is vendor financing dressed as strategic validation.** NVIDIA's stake in CRWV (~13%, $4.7B value), Nebius ($2B, ~10%), Nscale ($2B), Lambda, Crusoe, and ~$30B in OpenAI constitute a self-referential investment loop: NVIDIA invests equity → operator/lab uses proceeds to buy NVIDIA GPUs → NVIDIA reports revenue → operator reports backlog → NVIDIA stake appreciates with mark-to-market. The structural identity with 1999-2001 telco vendor financing (Lucent customer loans to CLECs) is precise; the historical outcome was 70-90% drawdowns at the financier. NVIDIA's 28% portfolio concentration in CRWV alone is the early-warning marker. GPU demand is not fake. The non-consensus claim is that the equity-stake validation is being used as a substitute for independent credit and demand analysis by both sell-side and the rating agencies.

**4. Hyperscaler in-housing risk is asymmetric: Microsoft is structurally the most-incentivized to internalize, and CoreWeave is the most-exposed neocloud to that decision.** Microsoft has launched MAIA 200 (30% performance-per-dollar improvement over MAIA 100, TSMC 3nm, 216GB HBM3e) and is publicly cutting commitments to CoreWeave per reports during Q1 2026. The decision tree is mechanical: if MAIA scales and matches H100 economics on inference workloads, Azure does not need to renew the CoreWeave overflow contracts in 2028-2030. This is not a NVIDIA-wide risk (NVIDIA has 4-5 hyperscaler counterparties plus the entire training-frontier-lab demand cluster), but for CoreWeave it is a single-customer-loss event for 67% of disclosed revenue. The mainstream framing groups CoreWeave with NVDA as "AI infrastructure" exposure; this conflates a diversified upstream supplier with a single-counterparty-concentrated downstream lessee.

**5. The Weights & Biases acquisition is a defensive bet against MLOps-layer disintermediation, not a vertical-integration upside.** The $1.7B W&B price assumed CoreWeave could move the MLOps layer onto its compute and capture more developer surplus. The empirical evidence after 12+ months is that frontier labs (OpenAI, Anthropic, Meta AI) use proprietary internal MLOps stacks regardless of where they rent compute, and W&B's 1,400-organization customer base skews to mid-market AI teams that are not the marginal buyers of CoreWeave's largest GPU clusters. The acquisition's strategic logic was correct (capture more of the workflow above the metal) but the execution-friction is high and the revenue contribution is undisclosed and likely sub-$200M. Reading the W&B deal as "MLOps platform play" overstates the upside; reading it as "we needed a defensive moat against AWS SageMaker / Azure ML / GCP Vertex eventually charging GPU-cloud-margins-equivalent on the layer above us" frames it correctly as a cost of staying in the game.

**6. Rubin's marginal fleet is not automatically value-destructive; the contract wrapper is the economic moat, shifting the bear case from launch capex to coverage and the 2028–2029 roll.** The live model prices Rubin on $183K all-in and a $6 numeraire that is not CRWV's realized wholesale. At N=7, 100% five-year take-or-pay, lifetime EBIT is **$9 → $175K · $12 → $282K · $15 → $389K · $18 → $496K**. $9 fails the **$192K gross-book screen** (average EBIT / original cost = 15%) and **clears 15% IRR (18.4%, NPV +$17K)**. Value destruction vs a 15% WACC starts at **~$8.22**, not $9.50. The 1.8×–3.0× "deployment corridor" is retired: $10.60 is revenue-per-watt parity, not a slot test; replacing live $6 Blackwell is indifferent near **$13.75**. The decisive asset remains the five-year take-or-pay: at $12 a contracted GPU earns $282K versus $122K merchant (**+$160K lifetime EBIT, ~$118K NPV @ 8%**). Coverage below ~44% at $12 fails the screen. This weakens "Rubin capex doubles, therefore CRWV destroys value." It strengthens the existing failure mode: pre-surge vintages locked near $3–6, incomplete coverage that puts capacity on the merchant curve from day one, or a 2029 Hopper roll at 35–40% rather than 55%. CRWV's base 120K-Rubin build stays pretax-positive across $9–18, but the build adds ~$22B of debt; better fleet economics do not remove common equity's claim-stack risk. [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]]

## Outstanding Questions

**1. What is the actual second-cycle re-rent rate on Hopper/H100 clusters coming off four-year initial contracts in 2026-2028?** Management discloses contracted backlog but not the rate at which expiring contracts are re-priced. This is the single most important data point for the DDTL covenant analysis. Disclosure trigger: Q3/Q4 2026 earnings if any 2022-vintage clusters reach re-rent; tracker: [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]] flagged cluster-resign gross margin >35% but rate compression vs. original is unknown.

**2. How does OpenAI service the $22.4B CoreWeave commitment if its own revenue trajectory disappoints?** OpenAI's CoreWeave obligation runs to May 2031. OpenAI revenue is real but its cash flow profile remains opaque, and Microsoft's prepayments are the dominant funding source. If OpenAI's own commercial trajectory misses the consensus path (subscription revenue plateaus, enterprise API adoption slower than expected, agentic monetization delayed), the contract becomes a credit event for CoreWeave even if OpenAI continues operating as a going concern. Disclosure trigger: OpenAI 10-K equivalents (none expected pre-IPO), Microsoft 10-Q segment commentary on AI Azure ARR.

**3. Why has Microsoft cut commitments to CoreWeave during Q1 2026, and what does this signal about the 2028+ renewal cycle?** Multiple sources report Microsoft reducing CoreWeave commitments citing delivery issues and missed deadlines. Management has framed Microsoft mix declining as a positive (diversification). The contrary read: Microsoft has surveyed its options (MAIA, Azure-owned capacity, Nscale alternative at $23B GB300, Nebius at $19.4B) and is renegotiating CoreWeave's contracts harder than the 2027-2030 renewal cycle implies. Disclosure trigger: any Microsoft 10-K mention of CoreWeave by name; Azure capacity utilization commentary.

**4. What is the gross margin on the new Anthropic and Meta contracts vs. the historical Microsoft contracts?** The 71.7% FY25 gross margin and 56% Q1 2026 adj EBITDA margin are blended; if the marginal Anthropic / Meta / Perplexity contracts are priced at lower per-GPU-hour rates (because they had less negotiating leverage when signed mid-2025 GPU shortage vs. now), the corporate gross margin may compress as the contract mix shifts. Disclosure trigger: Q2/Q3 2026 earnings if management discloses any segmentation; alternative: RPO-to-revenue conversion rate analysis as new contracts hit recognition.

**5. Does the W&B acquisition close the MLOps disintermediation risk or merely buy time?** Foundation labs build proprietary MLOps; mid-market enterprises use W&B + cloud vendor stacks. If hyperscalers (AWS SageMaker, Azure ML, GCP Vertex) start charging GPU-cloud-equivalent margins on MLOps-layer services, CoreWeave's pricing power on the metal layer compresses even before any GPU rental rate normalization. Disclosure trigger: hyperscaler pricing changes on managed ML services; W&B-attached customer cohort growth disclosure.

**6. What is the depreciation policy on the Hopper / Blackwell / Vera Rubin fleet, and is it aggressive enough?** CoreWeave depreciates GPUs over a useful life that the 2025 10-K disclosed as 5-6 years. Dylan Patel's claim that GPUs can be re-signed at >35% gross margin in years 5-8 supports the policy, but only if H100 inference demand absorbs the older fleet. If Vera Rubin economics are sufficiently better that frontier labs stop wanting Hopper for any workload, the older fleet hits residual-value impairment before depreciation catches up. Disclosure trigger: any impairment charge in 2026-2027 10-Q filings; secondary-market GPU pricing (DGX-Hopper used market).

**7. How much of CRWV's gross margin is sustainable post-debt-service ramp?** Adj EBITDA margin of 56% looks attractive, but interest expense was $311M in Q3 2025 (tripled YoY) and Q2 2026 guide is $650-730M. Annualized interest expense at the new run-rate is $2.6-2.9B against guided $12-13B revenue → roughly 22% of revenue. Net margin remains negative through 2026 even on management's bullish path. *Q2 2026 print ([[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]])*: revenue $2.575B (+112%), adj EBITDA $1.51B at 59% margin (above the 40% CLOSE line), FY guide $12.4–$13.2B / capex $35–$39B, **net loss widened to $626M vs $290M**, opex more than doubled and "marginally exceeded revenue." Temple 8: financing cost is moving the wrong way while credit conditions are "as good as the terms are going to get." Disclosure trigger: Q2 10-Q interest-expense run-rate vs the $650–730M guide; 2027 maturity wall.

**8. What cash Rubin rate and contract coverage does CRWV secure, and how much capacity is exposed to merchant pricing from day one?** The 15% IRR line is **~$8.22/GPU-hour**; the $9.50 figure is a gross-book accounting screen, not NPV. $10.60 is revenue-per-watt parity with a $6 Blackwell, not a deploy rule. The key disclosure is the absolute cash-equivalent rate, covered GPU/MW share, contract vintage vs the memory surge, cancellation/refund rights, and the age-six re-rent step, not headline backlog. *Answered by*: a dedicated Rubin contract or cohort disclosure; cash below ~$8.22 or coverage that puts the blend under the screen the IC is using validates the operating bear; near-full coverage at ~$12+ with a later re-rent near 55% would materially weaken it.

## Business Model & Product Description

CoreWeave operates a vertically-integrated GPU-as-a-Service platform: own the data centers, own the GPUs, sell GPU-hours on long-term contracts to hyperscalers and AI labs. Think of it as a hybrid of Equinix (real estate + power + interconnect), Coatue Black/AWS EC2 (instance rental), and Iron Mountain's specialty REIT model (collateralized lending against a depreciating physical asset class), with the analyst framing that's most useful being **"a specialty REIT for AI compute that finances the underlying asset class itself, with the tenants being a 4-5 hyperscaler/lab cluster instead of a diversified tenant base."**

**Compute platform.** 32+ data centers across North America and Europe house ~250,000+ NVIDIA GPUs (Hopper H100/H200, Blackwell B200/B300, Vera Rubin deployments H2 2026), networked with InfiniBand and direct-liquid-cooled at the highest rack densities in the industry (130 kW/rack public ceiling). 850 MW active power EOY 2025, projected 1.7+ GW EOY 2026, 3.5 GW contracted total. The cluster topology supports rack-scale NVL72 builds for frontier-lab training workloads. The bread-and-butter contract is multi-thousand-GPU dedicated clusters with 5-7 year terms, take-or-pay structure (96% of revenue is locked-in contracts; customer pays whether they use or not).

**MLOps platform (Weights & Biases).** Acquired May 2025 for $1.7B. Experiment tracking, model registry, evaluation, and observability tooling used by 1,400+ organizations and 1M+ developers. Strategic integration with the compute layer: customers using CoreWeave clusters get integrated W&B experiment-tracking and monitoring as a managed service. Revenue contribution is undisclosed and likely sub-$200M but the strategic logic is to capture more of the developer workflow above the metal and to defend against AWS SageMaker / Azure ML / GCP Vertex disintermediation.

**Revenue segmentation (heuristic, not formally reported).**

| Segment | Estimated % FY25 revenue | Notes |
|---|---|---|
| Microsoft (Azure overflow capacity) | 67% | Multi-year contracts, take-or-pay; reported declining as Anthropic/Meta ramp |
| OpenAI (Stargate-adjacent capacity) | ~12% | $22.4B total contract through May 2031; ramping |
| Meta (CoreWeave dedicated capacity) | ~5% (ramping) | $14B+ commitment signed Sept 2025 |
| Anthropic + other AI labs (Cohere, Mistral, Perplexity, World Labs, etc.) | ~10% | Multi-customer ramp through 2026; Anthropic deal April 2026 |
| Enterprise + financial services (Jane Street, Hudson River, etc.) | ~5% | Smaller dedicated clusters; higher margin per GPU-hour |
| W&B legacy software revenue | ~1% | MLOps platform; pre-existing W&B customer base |

The segmentation matters because the dominant pricing-power constraint flows through the Microsoft mix: as MSFT declines (management guidance: <50% by 2027), the marginal revenue is being added at rates negotiated when the AI labs were less price-sensitive but now in markets where Nscale/Nebius/IREN compete. Whether marginal gross margin compresses or expands is the central operating question.

**Unit economics (per disclosed Q1 2026 + 2025 10-K).**
- Gross margin: 71.7% FY25 (blended; pre-D&A and pre-interest)
- Adj EBITDA margin: 56.0% Q1 2026 (excludes D&A, SBC, interest)
- Operating margin: -0.9% FY25 (post-D&A; depreciation of ~$2.5B annualized on $30B+ asset base)
- Net margin: -23% FY25 (post-interest; interest expense alone consumed ~10% of revenue and ramping)
- FCF: -$7.3B FY25 (post-capex of $10.3B); FY26 capex guide $31-35B vs. revenue $12-13B → FCF accelerating negative through 2027

The model is "free cash flow positive on adj EBITDA, but cash-flow negative on operating after capex and ramping debt service": the same shape as a fast-growing telecom in the 1999-2001 cycle. The exit condition is either (a) capex tapers below D&A allowing FCF positivity around 2028-2029, or (b) debt service ramps faster than revenue and a credit event truncates the runway. The investment thesis stands or falls on which path materializes.

## Industry Context

**Nvidia backstop stack (Sep 2026):** SemiAnalysis maps AICP floors, residual-value guarantees (up to 25%), and LPS/lease reassignment as the mechanism converting B-rated Neocloud operators toward bankable credit without Gigascaler offtake. Program new deals reported paused (WSJ) while SA still models growth as a willingness/capacity probe — watch whether CoreWeave sits inside paused pipeline vs live floors. [1×: SemiAnalysis] *(propagated 2026-09-17)*

CoreWeave sits in the **non-hyperscaler GPU infrastructure layer**, between NVIDIA (chip supply) and the customer cluster (hyperscalers buying overflow capacity + frontier labs buying training capacity + enterprises buying inference capacity). The category is structurally young (sub-3 years for the public-market version) and the competitive landscape is described in [[Sectors/Neoclouds & GPU-as-a-Service]]. The high-level competitive map:

| Layer | Player | CRWV relationship |
|---|---|---|
| **Upstream: chip supply** | NVIDIA (95%+ training-relevant GPU share) | Sole supplier; 13% equity holder; "MFN allocation priority" relationship |
| **Upstream: chip supply (competitive)** | AVGO (custom silicon design partner for Google TPU, Meta MTIA, OpenAI Stargate co-design) | Long-term pricing power compression vector; see [[Theses/AVGO - Broadcom]] |
| **Sidestream: pure-play neocloud peers** | Nebius (NBIS), Lambda (private), Crusoe (private), Nscale (private) | Direct competitors for hyperscaler overflow contracts; pricing race-to-bottom in spot ($8/hr H100 → <$2/hr) |
| **Sidestream: miner-pivot landlord model** | Applied Digital (APLD), Cipher Mining (CIFR) | $11B turnkey landlord relationship with APLD (CRWV is the tenant, not competitor); structurally durable model |
| **Sidestream: miner-pivot full-stack** | IREN | Direct competitor on Microsoft contracts ($9.7B IREN-Microsoft deal); same risk profile as CRWV |
| **Downstream: hyperscalers as customers** | Microsoft Azure (67% revenue), AWS, GCP | Customers in the near-term, competitors in the long-term as in-house ASIC scales |
| **Downstream: hyperscalers in-housing risk** | Microsoft (MAIA 200), AWS (Trainium 2/3), Google (TPU v6/v7) | The 2027-2030 demand-compression risk; see [[Sectors/Custom Silicon & Networking Semiconductors]] |
| **Downstream: frontier labs** | OpenAI, Anthropic, Meta AI, Mistral, Cohere, etc. | Growing share of backlog; concentration of model-architecture risk |
| **Adjacent: power + cooling** | Vertiv (VRT), Caterpillar generators, Bloom fuel cells | Neocloud customer base = 8-12% of VRT FY26E revenue at 38-42% gross margin per [[Theses/VRT - Vertiv Holdings]] |
| **Adjacent: edge alternative** | Cloudflare ([[Theses/NET - Cloudflare]] Workers AI), AWS Wavelength | Architectural competition for low-latency inference workloads (not training) |

**Pricing power is upstream-pinned at NVIDIA.** CoreWeave does not set GPU rental rates independently: its take-rate is constrained by the cost of NVIDIA chips on the supply side and by the rate at which Microsoft / Meta / OpenAI / Anthropic will pay on the demand side. The 56% adj EBITDA margin is real but it is a derived margin: if NVIDIA's gross margin compresses (currently ~75% but trending down as custom silicon ramps), CoreWeave's cost of goods rises; if hyperscaler in-housing accelerates, CoreWeave's pricing power compresses. The historical analog is the early 2000s competitive LEC layer: fiber infrastructure businesses sandwiched between upstream equipment (Cisco, Juniper, Lucent) and downstream incumbent telcos. The CLEC layer eventually proved economically untenable as bandwidth deflation outpaced operating leverage.

**Value chain position.** CoreWeave captures the spread between (a) NVIDIA chip + Vertiv-supplied infrastructure costs + Applied Digital landlord costs, and (b) Microsoft/Meta/OpenAI/Anthropic willingness-to-pay. The spread is currently wide because hyperscaler capex cannot scale fast enough to absorb training demand, but the spread is structurally one-way-compressible: every party adjacent to CoreWeave is incentivized to capture more of it (NVIDIA via equity stakes that ratchet allocation priorities, hyperscalers via MAIA/TPU/Trainium internalization, Applied Digital via long-term lease pricing power).

September 2026 operating colour: $5B revenue milestone with GB300 NVL72 (6.5× DeepSeek R1 TP4), first Nvidia Exemplar Cloud on GB200, MLPerf 0.7 Endpoints lead, and Google Interconnect cross-cloud — Blackwell Ultra attach live in production ([[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]).

## Key Metrics

**9 December review.** [CRWV price history](https://finance.yahoo.com/quote/CRWV/history/): USD 44.87 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/CRWV/financials/), twelve months to 2026-09-30: operating revenue USD 9.89bn, operating income USD -76m (-0.8% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/CRWV/cash-flow/) was USD -20.4bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$32.0B | Refreshed 2 Dec 2026; the $43-200 12-month analyst target range dates from Mid-Q2 2026 and predates the credit-led de-rating, so it brackets the current cap loosely |
| EV/Revenue (FY26E) | Prior 6.5× sensitivity retired | Earlier numerator used $59bn equity and pre-expansion debt; use same-date borrowings, cash and share count against $13.0–13.3bn FY26 sales guidance. |
| Revenue Growth (FY25→FY26E) | $5.13bn → $13.0–13.3bn (+153–159%) | FY26 is company guidance, not recognised revenue. |
| Gross Margin (FY25) | 71.7% | Pre-D&A and pre-interest; the 56% adj EBITDA margin is post-SG&A but pre-D&A/interest |
| Operating Margin (FY25) | -0.9% | Post-D&A; $2.5B+ annualized depreciation |
| Net Margin (FY25) | -23% | Post-interest; interest expense ramping from $311M Q3'25 to $650-730M Q2'26 guide |
| FCF Yield (FY25) | -$7.3B / $59B market cap = -12% | Heavily negative through 2027 on management's own capex guide |
| Debt / EBITDA (FY25 trailing) | $21.6B / $2.4B = 9.0x | Levered for a hypergrowth name; DSCR covenants reference contracted rates |
| Total Liabilities / Equity | $46B / $3.3B = 14.0x | Aggressive even by REIT standards; vs. Equinix at ~2.5x |
| Backlog Coverage | $99.4B / $12-13B FY26E revenue = ~8x | RPO-to-current-year multiplier; longest of any public AI infrastructure name |
| NVIDIA Equity Stake | 13% ($4.7bn at the earlier valuation snapshot) | Up from 7% at IPO, 1.2% three years ago |
| Microsoft Concentration | 67% FY25 revenue | Management guides <50% by 2027 (mix-shift, not absolute decline) |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (neocloud offtake/SKU/power/siting is a high-frequency feed); Gate 2 fails after the 11 Aug 2026 Q2 print ($104B backlog, Meta +$21B, Jane Street $6B): the MW pipeline is the sell-side compounder narrative this thesis already disputes, not priced at ≤0. Grade conversion on [G-7]/[G-8]/credit. [MC-2] 15 Apr 2026 DEF 14A: Class B 10-vote, Intrator 38.70% / three founders ~73.6% of votes; FY25 cash bonus 100% of target on discretionary corporate performance; LTI four-year time-based RSUs, no ROIC/EPS/product-volume metric; 10b5-1 sales, not clustered open-market buys (0 Form 4 purchases in the prior six months). [MC-7] 2,189 employees 31 Dec 2025 (881 YE2024). Q2 converted ~+500 MW to 1.5 GW / 51 sites; COO Jain (Aug 2024, Oracle/Google/Amazon) is the ops professionalisation. Debt-funded pace is founder-duration fighting mechanism for conversion speed; leverage vs [[Theses/NBIS - Nebius Group]] is [G-8], not MC. [MC-6]/[G-10]: Core Scientific termination 30 Oct 2025 and Q1 2026 Microsoft delivery misses are the entropy the dual-class claim has not retired.

## Bull Case

Scarcer financed supply supports rent on operating clusters. The positive case needs realised renewals on the same equipment after installation and debt service, since selling new compute at higher rates can reflect a more capable system instead of improved residual value for old GPUs. The December 2026 launch of LTN Compute by an L&T subsidiary with Nvidia as a minority investor, alongside Zettabyte's self-service rentals, shows that new GPU supply can still arrive outside debt-funded specialised neoclouds [1×: linkdood.com], which limits how far lower neocloud capex protects rents. AWS will raise reserved B200 capacity to $15.63 an hour from $14.21 on 7 January 2027 [web: newsable.asianetnews.com], which supports demand for assured hours but is not a realised CoreWeave renewal ([[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]]).

CoreWeave is structurally the best-positioned non-hyperscaler GPU operator in a market that is supply-constrained through at least 2027 and where the dominant customer cohort (hyperscalers + frontier labs) is signing 5-7 year take-or-pay contracts that lock in revenue visibility. The base case for 2030 is annualized revenue of $40-60B at adj EBITDA margins of 50-55%, implying $20-30B adj EBITDA, and a re-rating to specialty-REIT multiples (8-12x EV/EBITDA on stabilized operations) yields equity value of $160-360B vs. current $59B market cap.

The drivers that have to play out:
1. **GPU rental rates hold through second-cycle re-rents.** Dylan Patel's framing on Hopper economics (useful life extends to 7-8 years; cluster-resign gross margin >35%) has to materialize in CoreWeave's actual P&L disclosure through 2027-2028.
2. **Microsoft renews at 2028-2030 contract maturities, even at lower share of revenue.** The mechanical math is that Microsoft going from 67% to 40-45% is fine if absolute revenue grows 3-4x, but Microsoft has to renew most contracts, not walk away entirely.
3. **NVIDIA continues redistributing allocation toward CRWV vs. hyperscaler in-house ASICs.** The 13% equity stake is the strongest signal here; NVIDIA has every incentive to keep CoreWeave alive and scaling because the alternative is hyperscaler MAIA / TPU / Trainium captures CoreWeave's customer cluster.
4. **DDTL 4.0 IG rating holds through one credit cycle.** $8.5B IG-rated GPU-collateralized debt is a precedent; if it survives 2026-2027 spot-rate compression without covenant breach, the asset class is real and CoreWeave's cost of capital structurally compresses by 100-200bps.
5. **Vera Rubin contracts clear cash-rate and coverage tests, not a 1.8×–3.0× corridor.** CRWV is among the first cloud providers deploying Rubin in H2 2026. At **~$12/GPU-hour** the model generates ~$282K lifetime EBIT per $183K over seven years and clears both 15% IRR and the gross-book screen; the five-year take-or-pay adds ~$160K lifetime EBIT vs merchant (~$118K NPV @ 8%). The bull case requires near-full coverage at a cash rate that clears ~$8.22 IRR and a re-rent tail near the 55% blend, not just Rubin's headline performance gain.

**Valuation framework.** At $30B+ ARR by EOY 2027 (management guide), 50% adj EBITDA margin = $15B+ EBITDA. At 10x EV/EBITDA (specialty REIT, sustained 30%+ growth, IG-rated debt) = $150B EV → $130B equity (post-debt). At 25% per-year compounding from $59B current, that's a 5-year path. The bull case is "specialty AI REIT compounding at 25% with operational discipline."

## Bear Case

The prior 6.5× EV/sales illustration used $59bn of equity, $21.6bn of debt and a lower revenue guide; it is not a current multiple. Financing is a claim ahead of common equity even if all contracts perform; a delayed acceptance while debt draws continue is enough to cut the cash return without any fall in AI task demand.

CoreWeave is a textbook late-cycle infrastructure-bubble vehicle whose business model assumes (a) NVIDIA chip economics hold up against custom silicon competition, (b) hyperscaler AI capex continues compounding at 30%+ annually for 4+ more years, (c) GPU rental rates do not compress faster than the DDTL amortization schedule, and (d) Microsoft / OpenAI / Anthropic / Meta all renew contracts in 2028-2031 without forcing rate compression. Each of these is contested, and the probability of all four holding simultaneously is structurally lower than the sum-of-parts narrative suggests.

The drivers that break the thesis:
1. **2026-2027 spot rate compression accelerates and infects contracted rates.** H100 spot has already fallen 50-70% per debt-market commentary. The corrected Rubin model weakens an automatic "new generation destroys value" claim: a fully contracted initial fleet at ~$12 cash clears 15% IRR and the gross-book screen. The bear instead requires one of three observable failures: pre-surge vintages locked near $3–6, incomplete coverage that puts Rubin onto the merchant curve from year one (screen fails below ~44% coverage at $12), or the 2028–2029 age-six re-rent step landing near open-market 35–40% rather than the modeled 55% blend. If the cluster-resign mechanic does not bridge to Vera Rubin economics (i.e., labs prefer brand-new Vera Rubin over re-signed Hopper at any price), the older fleet hits residual impairment and the DDTL collateral base deteriorates. Margin compression cascades through the P&L just as debt service ramps to $2.6-2.9B annualized, an interest burden that at ~25.8% of revenue already sits past the ~20-25% level at which the marginal leveraged builder historically broke in the telecom, railway and shale booms ([[Macro & Technology/Sustainability of AI Capex]]). That framework places CoreWeave in the most cyclically fragile tranche of the AI build (lab-serving, leveraged merchant capacity funded by debt/SPVs/prepays, the ~30-35% "where the correction will concentrate") and dates it: a 2028-29 capex digestion, or a deferred-but-sharper air-pocket if the complex first races its financing ceiling to exhaustion (the sector at ~90-100% of drawable leverage capacity, interest already at the break line). Either path, CoreWeave's profile (single-counterparty exposure, short-duration funding against fast-obsolescing hardware) is exactly what the correction selects first. Late-December 2026 Ornn rates were $7.74/hr for B200 and $2.66/hr for H100, below the ranges reported as assumed in 2024–2026 GPU loan underwriting [1×: ilyadushin.substack.com, citing Ornn]; Dushin argues that leveraged neoclouds are discounting to service fixed debt, although CoreWeave's existing long-term contracts delay any pass-through. In late December the Ornn B200 rate was $7.74 an hour, below the $9.00–$12.00 assumed in 2024–2026 GPU loan underwriting, whereas the new AWS reserved rate is above that range [1×: ilyadushin.substack.com] [web: newsable.asianetnews.com]; a lender's choice of benchmark therefore changes its view of CoreWeave's collateral at renewal ([[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]]).
2. **Microsoft cuts CoreWeave commitments more aggressively than management has signaled.** Reports of Microsoft already reducing capacity during Q1 2026 may be the leading edge; MAIA 200 economics improving year-over-year, Azure-owned capacity scaling, and CoreWeave's "delivery issues and missed deadlines" framing all point toward Microsoft using the 2027-2028 renewal cycle to renegotiate rates 20-30% lower or shift volumes to in-house. A 25% cut to the Microsoft contract translates to ~$2B annual revenue impairment and is likely uncovered by Meta/Anthropic ramp.
3. **OpenAI revenue trajectory disappoints, $22.4B contract becomes a credit event.** OpenAI's commercial revenue is real but undisclosed in detail; if the consensus trajectory ($10B+ annualized exit to 2026 → $30-50B by 2027) misses by 30-50%, the OpenAI contract becomes the cleanest "neocloud counterparty default risk" disclosure event in the cycle. CoreWeave has no fallback customer to absorb $22B of dedicated capacity at short notice.
4. **DDTL covenants breach in 2027-2028 second-cycle re-rent shock.** The IG rating is forward-looking on contracted rates; if 2026-2027 spot rates remain 50-70% below contract rates and the first cohort of 2022-vintage Hopper clusters re-rents at heavy discount, DSCR covenants compress against the second-cycle period. Refinancing the $4.2B 2026 maturity is one event; refinancing a $20B+ DDTL stack in a credit-down scenario is a different problem.
5. **Custom silicon competitiveness scales faster than expected.** MAIA 200, Trainium 3, TPU v7 all show 30%+ performance-per-dollar improvements per cycle. The break-even for hyperscaler in-housing falls below outsourced GPU-cloud cost by ~2028. CoreWeave's structural ROI on Vera Rubin and beyond compresses just as the capex is deployed.

**Downside scenario.** Revenue plateaus at $10-15B (vs. $30B target), gross margins compress to 50%, operating margins remain negative through 2028, debt refinancing happens at 200bps higher coupon, and equity dilutes 30-40% to service the next refinancing tranche. Outcome: -60-80% drawdown from $59B market cap to $15-25B over 18-24 months. Comparable to Nortel 2001-2002 trajectory: not a zero, but a permanent capital impairment for late-cycle entrants.

## Catalysts

Q3 revenue of $3.661bn less $1.183bn cost of revenue implies 67.7% on the note’s pre-technology/infrastructure-cost basis, above the explicit <65% LOW condition. The vault cites secondary reports of Hopper renewals around par, but the [company’s 17 September pricing release](https://investors.coreweave.com/news/news-details/2026/CoreWeave-Continues-to-Contract-New-Compute-Capacity-at-Higher-Prices/default.aspx) describes new three-to-six-month commitments, not a named Hopper renewal against original rent. The Microsoft renewal and first Hopper re-rent at >70% need contract-specific evidence; the combined HIGH gate is unconfirmed and no covenant breach is inferred from an analyst capex cut.

| Catalyst | Approximate timing | Direction |
|---|---|---|
| Q2 2026 earnings (revenue, interest expense run-rate, gross margin) | Aug 2026 | Both — bullish if margin holds with mix-shift; bearish if margin compresses |
| Microsoft contract renewal commentary | Q3-Q4 2026 | Both — bullish if any renewal disclosed at unchanged rates; bearish on rate cuts |
| Vera Rubin first deployments and customer wins | H2 2026 | Bullish if anchor customer wins; bearish if launch slips or pricing disappoints |
| First Hopper cluster re-rent disclosure | Q4 2026 - Q1 2027 | Both — the most informative single data point for DDTL durability |
| Microsoft MAIA 200 commercial deployment scale | 2026-2027 | Bearish — incremental evidence of in-housing acceleration |
| Next major AI lab contract announcement (likely xAI, Mistral expansion, sovereign-AI cloud win) | H2 2026 | Bullish — counterparty diversification beyond MSFT/OpenAI/Meta/Anthropic |
| 2027 maturity wall refinancing | Q1-Q2 2027 | Both — coupon disclosure reveals credit market pricing of CRWV-specific risk |
| OpenAI commercial revenue disclosure (any path) | Speculative 2026-2027 | Both — frames OpenAI's CRWV credit risk |
| Custom silicon ramp scale disclosure (NVDA / AVGO earnings color on Google TPU, Amazon Trainium 3, Meta MTIA volumes) | Ongoing through 2026-2027 | Bearish — incremental signal on in-housing trajectory |
| Lock-up expiry effects (insider selling) | Already past primary lock-up; secondary supply ongoing | Bearish — secondary supply pressure persists |
| First 1.35x DSCR test on DDTL 5.0 (post-Q3) — CLOSE 'DDTL covenant breach' watch-point ([[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]) | ~30 Nov 2026 | Both — pass eases sector cost of capital; waiver/breach fires CLOSE |
| ≥$4B IG GPU loan (chips + Meta contract) pricing vs ~7–7.5% guide, and ~$9B Q4 prepayment collection ([[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]]) | Q4 2026 – Q1 2027 | Both — a print near guide says the asset-level market is open; a wide print or failed syndication approaches the LOW 'negative outlook' leg |

## Risks

**Thesis risks (investment case is wrong):**
1. **Counterparty consolidation risk.** Microsoft + OpenAI + Meta + Anthropic = >85% of contracted backlog. Any one of these cutting capex 25-30% (which has happened in every prior infrastructure cycle) impairs backlog directly and triggers DDTL covenant pressure. CoreWeave has no diversified customer base to fall back on.
2. **Hyperscaler in-housing risk.** MAIA, Trainium, TPU economics improving 30%/year × 2-3 more cycles = breakeven vs. outsourced GPU cloud by 2028. CoreWeave's 2028-2030 renewal cycle hits exactly as this breakeven is crossed.
3. **DDTL collateral compression risk.** $21.6B debt secured by GPUs depreciating at accelerated cycles. If second-cycle re-rent rates compress 30-50% from contracted rates, DSCR covenants pressure ratings and refinancing.
    - *2026-11-16 DDTL V hedge deadline and the filed-vs-posted gap* ([[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]]): the $3.1bn DDTL V requires interest-rate hedges on ≥95% of expected loans within 45 days of the 30 Sep draw-period end, i.e. by Mon 16 Nov; a miss is a general covenant breach with a 30-day cure, not an immediate default, and nothing public confirmed the swaps by 14 Nov [1×: No Diligence citing the credit agreement]. The hedge covers SOFR only: ~$2.75bn carried at ~9% effective, SOFR + 4.50% (~8.4% at 3.90% SOFR), vs 7–7.5% expected on the new Meta-backed loan. Renewal and residual risk stay with CoreWeave to Nov 2031. On collateral, filed 2y contracts sit 28–56% below listed reserved prices (widest for H100) and Nebius's spare H100 hours averaged $1.14 against a $1.40 filed 2y average, so a lender sizing on posted prices overstates revenue cover. The CLOSE 'DDTL covenant breach disclosed' clause is not engaged unless the cure lapses; the HIGH 'Hopper re-rent >70%' leg is touched adversely by the H100 marks (context, not a CoreWeave re-rent print).
4. **NVIDIA strategic divergence risk.** NVIDIA's 13% equity stake aligns interests, but NVIDIA could equally pivot allocation toward AWS/Azure/GCP if hyperscaler ASICs threaten its chip business, leaving CoreWeave structurally short-allocated.
5. **Capex execution risk.** $31-35B FY26 capex against $12-13B revenue requires near-flawless construction, power interconnect, and supply chain execution. Microsoft already cited "delivery issues and missed deadlines"; repeated execution misses compound credit risk.

**Position risks (thesis right, stock wrong):**
6. **Secondary supply pressure.** IPO lockup expired; insiders, NVIDIA, and Magnetar / Blackstone all have unrealized gains; ongoing equity issuance to fund capex creates dilution overhang.
7. **Sentiment regime change.** Any broad "AI bubble" risk-off (DeepSeek-style efficiency-gain surprise, foundation lab capex revision down) hits CRWV harder than NVDA because of leverage and concentration.
8. **Index inclusion timing.** S&P 500 inclusion (likely 2026-2027 given size/seasoning) creates a forced-buying event but is well-telegraphed; if missed or delayed, the stock loses an expected catalyst.
9. **Unsecured credit repricing (14 Oct 2026).** The 2032 notes issued in June at 9.625% traded to ~15% yield / ~77c and 5Y CDS rose above 1,000bp [1×: profilenews.com via LSEG/S&P GMI]; >$30B raised in 2026 and ~$50B debt outstanding at end-June [2 sources]. Equity −17% intraday to $64.41. No covenant event, rating action or missed payment is reported, so the LOW leg (Moody's/DBRS negative outlook) and the CLOSE leg (DDTL breach) are unfired; this is the Insight #2 "credit leads equity" mechanism printing in the unsecured layer. Next-dollar cost of capital now sets the dilution path ([[Research/2026-10-16 - NBIS CRWV - CoreWeave Bonds Turn Distressed Neocloud Cost of Capital - news]]). *2026-11-25: the distress has extended, not reversed.* On 24 Nov all four Bloomberg-tracked CoreWeave notes hit lifetime lows (74.9–80.9c, ~16.5–17.5% yield [est.]) and 5Y CDS rose above 1,200bp, fully undoing the 23 Nov rally on Huang's reinstatement despite the Eisman/Meeks 'Nvidia backstop is back' call. Lenders are pricing Nvidia's support as a commercial contract that depends on one person and on politics [1×: Startup Fortune relaying Bloomberg]. There is still no rating action, covenant event or missed payment, so the LOW (Moody's/DBRS outlook) and CLOSE (DDTL breach) legs remain unfired ([[Research/2026-11-25 - NBIS NVDA CRWV - CoreWeave Bonds Hit Record Lows Wiping Out the Nvidia-Driven Rally - news]]).
    - *2026-10-17 leverage arithmetic* ([[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]]): total debt $27.6B vs ~$5B equity at end-Q2 and 2026E $47.6B debt on ~$7.6B adj EBITDA (~6.3x gross) [1×: Visible Alpha via Yahoo/JournalArta]; ~15% yield vs the ~6% IG cost the model needs; backlog >$104B with ~40% inside 24 months while debt rises ~$20B in two quarters, so "backlog covers debt" holds only if refinancing stays open. ⚠️ Reconcile: the ~$50B end-June debt above vs $27.6B here (lease liabilities vs funded debt?), and Q2 adj EBITDA ~$2.7B annualises above the $7.6B 2026E; treat leverage as ~4–6x until checked against the 10-Q.
10. **Customer concentration and on-balance-sheet residual risk, quantified (added 2026-11-02).** Top-three customers were 36% / 26% / 10% of June-2026-quarter revenue and total debt rose from $2B (end-2023) to $29.8B (end-2025) [1×: TIKR citing 10-Q / TIKR data] ([[Research/2026-10-31 - NBIS CRWV ORCL NVDA - Satya Nadella Bashes Neoclouds Renting AI Capacity Not a Business - news]]); at 30 June, $31.4B recourse plus $3.7B non-recourse [est.: FourWeekMBA arithmetic from 10-Q] ([[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]]). These debt definitions differ from the $27.6B (end-Q2) and ~$50B figures in #9; reconcile at the Q3 10-Q rather than average them. Nadella's 'like 4 customers ... not a business' was read as aimed at CoreWeave and Oracle, and Microsoft, CoreWeave's largest customer, says it will sell capacity only 'as long as the pricing is right', which is renewal-pricing leverage over the Microsoft-renewal HIGH/LOW legs [est.]. Microsoft and Alphabet also tied capex shortfalls to late third-party deliveries (providers unnamed) and CRWV fell on it ([[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]]). Offset: Hood's 'customer demand continues to exceed available supply' keeps racks full near term.
11. **Cost of capital now borrowed from counterparties (added 2026-11-15).** CoreWeave is syndicating a $4B loan secured on its Meta contract (Morgan Stanley / MUFG, ~7.5% blended target vs ~16% on its unsecured debt) and expects ~$9B of customer prepayments over the next three months; Q3 interest was $846M on $46.9B of debt (~7.2% annualised [est.]) [1×: 456X]. The marginal funding cost is now set by the counterparty's rating, and that counterparty (Meta, AA- / S&P Negative) raised ~$25B of its own debt the same week: hyperscaler leverage and contract-backed neocloud debt depend on the same balance sheet ([[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]]). Goldman cites managed inference at +10–20pp gross margin vs bare metal and >$250M Q3 managed-inference ARR [1×].
- **Nvidia steps back as a demand backstop (added 2026-11-17):** the WSJ reports Kress is expected to rein in Nvidia's financing of the AI industry after Huang told neocloud CEOs to get upfront payments from their own customers (UBS: $50B+ impact [1×]). CoreWeave's shift to prepayments and shorter contracts is the right response, but it shortens revenue visibility, and Blackstone's QTS cutting a private debt sale about 60% shows private credit pricing the sector harder. No trigger hit ([[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]).
- **Rate sensitivity and Nvidia-policy exposure (added 2026-11-17):** Wisanggeni puts CoreWeave's Q3 interest bill at ~4× operating income with the 10-year at 5.15%, and noted its $6.3B Nvidia unsold-capacity commitment as a backstop Nvidia could revisit [opinion] — a risk now realised: The New York Times (via The Inference) reports CoreWeave's CFO told investors on 1 Dec that Nvidia halted its pledge to buy CoreWeave's unsold capacity and Huang refused Intrator's request for additional long-term financing, with Nvidia's CFO saying Nvidia must 'be selective' on neoclouds [1×: NYT via theinference.org]. Against $47B of text-cited debt ($66.22B in the Q3'26 SEC series — unreconciled bases), nearly $11B of 2027 maturities, Q3 interest of $846M vs $207M operating income (~4.1× [est.]), Q4 interest guide of $1.05–1.15B, and capex exceeding revenue in all eight quarters since Q4'24, the equity now rests on standalone 2027 refinancing without a supplier floor ([[Research/2026-12-24 - CRWV NBIS NVDA - Nvidia Halts Its Pledge to Buy CoreWeave Unsold Capacity - news]]). Supports the credit-bet framing; pulled-forward deliveries (CIP down $2.6B) are a modest execution positive ([[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]]).
- **Nvidia backstops are conditional on CoreWeave's own funding (added 2026-11-19):** Kress said neocloud commitments ($32B total) and guarantees only activate once the counterparty has financed and built, and that 'our guarantee doesn't exist anymore' if it is delayed; future support is limited to land/power/shell, IG customers and prepay. CoreWeave adopting the Vera CPU is a demand positive, but the call narrows how much of CoreWeave's build the market should treat as Nvidia-underwritten ([[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]]).
- **Funding has moved to asset-level debt plus prepayment; the unsecured tape is a thin hedge market (added 2026-11-24):** of ~$47.8B pre-lease debt, unsecured notes are $10.0B (21%), asset-level term loans $17.6B and converts $10.8B at 2–3%; the weighted cost is 7.9% (−250bp y/y) and only the oldest $1.1B term loan sits near 15% [10-Q via Asymmetrical Bets]. The debt load is still the equity risk: Q3 interest of $846M is ~4x GAAP operating profit of $207M, obligations including $19.3B of leases total $66.2B, and ~$10.6B falls due within a year against $9.8B of liquidity, mostly self-amortising term loans [10-Q]. Lenders have cut neocloud LTV from 80% to 50–60% [1×: press via Asymmetrical Bets], and $1.9B of deferred revenue moved to customer liabilities as contracts became cancellable [10-Q]. Management's forward claims (Nvidia's $6.3B backstop reallocated, Microsoft <10% of backlog, no migration off Nvidia through 2028) are unverified; the 10-Q still shows two customers at 54% of quarterly revenue ([[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]]). The $6.3B unsold-capacity backstop runs to 13 Apr 2032, with modest payments so far (~$326.3M in 2025, $59.6M in Q1 2026) [proxy via Shanaka] ([[Research/2026-11-23 - NVDA CRWV - Shanaka Who Pays First Nvidia Guarantee Loss Waterfall - deep-dive]]).
- **Equity as the marginal funding source, priced below market (added 2026-12-08):** the $3B Jane Street deal ($60 units with a free five-year $95 warrant) implies an effective entry of ~$31–46, a 5–36% discount to Friday's close once the warrant is valued `[est.: ZeroHedge, author's option values]`, with ~18% potential dilution; parent CDS ~1,450bps against ~SOFR+300 on Meta-backed asset debt splits the cost of capital by counterparty. The prospectus disclosure that post-30 Sep contracts run 3–6 months at ~$40M/MW cuts against long-dated take-or-pay backlog assumptions, and a >$1.5B prepayment from an unnamed customer reads as a loan repaid in GPU hours ([[Research/2026-12-08 - CRWV NBIS - CoreWeave Slides After 3B Jane Street Rescue Financing Premium Really Discount - news]]).
- **Nvidia rent-not-sell scope check (added 2026-12-24):** Huang narrowed Nvidia's ownership-retention rule on No Priors to 'wherever there are questions' about end use while keeping direct sales for 'very trusted' US and global partners [1×: Invezz]; covered providers remain undisclosed, leaving CoreWeave's status unconfirmed ([[Research/2026-12-24 - NVDA NBIS CRWV - Nvidia Plan to Own and Rent AI Systems Where End Use Is in Doubt - news]]).

## Conviction Triggers

→ HIGH if:
- Q3 2026 earnings discloses Microsoft contract renewal at flat-to-positive rate (not a cut), AND
- First Hopper cluster re-rent disclosed at >70% of original contracted rate, AND
- Anthropic or xAI signs an additional $5B+ contract (genuine counterparty diversification beyond MSFT/OpenAI/Meta)

→ LOW if:
- Microsoft cuts the Q3-Q4 2026 contract renewal by >15%, OR
- Q3 2026 gross margin compresses below 65% (signals marginal contract rate erosion), OR
- DDTL 4.0 or any prior facility receives a negative outlook revision from Moody's or DBRS, OR
- OpenAI commercial revenue disclosure (or absence) raises questions about $22.4B contract serviceability

→ CLOSE if:
- DDTL covenant breach disclosed in any quarterly filing, OR
- Microsoft contract reduction >30% on aggregate basis disclosed in 10-K or proxy, OR
- Equity dilution exceeds 15% in any 6-month window to fund capex (signals debt market closed and equity is funding-of-last-resort), OR
- Adjusted EBITDA margin compresses below 40% on a trailing 4-quarter basis (signals the operating leverage story has reversed)

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-10 batch-4 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (Perez frenzy, reflexivity) · [[Industry - Semiconductors]] (#3, #10) · [[Lens - Value Layer Monopoly]] (layer-renter test). **2026-08-06 /sync Rubin-economics repair:** [[Generalist - Overview]] ([G-7] ROIIC × runway, [G-13] price-implied operating variable) · [[Industry - Semiconductors]] (#4 generational cost curve, #8 architecture remaps bottlenecks) · [[Lens - Value Layer Monopoly]] (layer-renter / contract-wrapper test). **2026-08-20 MC backfill:** [[Lens - Management and Culture]] (gates + conversion; inert)
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *The Summary's core premise is now CONTESTED by a new competitor class the trigger set never anticipated*: "hyperscaler capex cannot keep pace with demand" met **Meta Compute** (Jul 1: first hyperscaler selling excess capacity, GPU-hours "the same way neoclouds do") and **xAI/SpaceX renting all of Colossus 1 to Anthropic** ($1.25B/mo, 90-day termination either side). A secondary-supply class exists that didn't at thesis creation; CRWV -13.9% on the Meta news. Meta's dual role (marquee $35.2B customer AND named competitor) is a backlog-quality question, not just concentration. **The trigger set has no condition covering this; add one.**
	- *Contract-vs-spot bifurcation is the correct frame and currently protects the P&L*: 98% of Q1 revenue take-or-pay; SemiAnalysis reports H100s renewing at ~100% of original rates (HIGH-trigger re-rent leg trending MET at 100% vs the >70% bar), while B200 spot fell -31% in 3 weeks and the 90-day-out xAI-Anthropic template undermines the assumption that FUTURE deals carry 5–7yr take-or-pay terms. The DDTL amortization-cliff mechanic (Insight #2) now has named supply sources setting the 2027–28 re-contracting price.
	- *Generalist [G-7] · ROIIC × runway / [G-11] inverted / [G-13] · price-implied operating variable: Rubin cash rate, coverage, and vintage, not a 1.8×–3.0× corridor*: $9 fails the $192K gross-book screen and clears 15% IRR (18.4%). $12 contracted earns $282K vs $122K merchant. Coverage below ~44% at $12 fails the screen. Falsifier is a disclosed cash rate + coverage share, not the $6 multiple. (per [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]], rewrite 2026-08-13)
	- *Trigger scoreboard*: LOW/CLOSE: 0 fired (Moody's A3 stable, dilution ~8% <15%, adj EBITDA 56% >40%, GM 68% vs 65% line with 3pts runway). HIGH: 2 of 3 trending (Anthropic + Google + Jane Street = real diversification; re-rent at par); MSFT renewal leg resolves Q3–Q4 with Maia 200 deployed at scale as the bear counter-weight. Yet the stock is -40% YTD to ~$86/$47B: the market repriced the premise while the triggers stayed silent.
	- *Credit market leads equity (Insight #2 extended)*: A3 secured DDTL at 5.9% vs **9.75% unsecured notes**; the structural-subordination wedge priced the residual risk in April that equity only priced in July; converts now ~40% out-of-the-money; ~$120B of sector AI debt moved off-books via SPVs (systemic leverage larger than reported). Interest expense annualizing $2.1B+ on the thesis's modeled path; FCF -$4.7B in Q1.
	- *#10 anchor + execution*: Core Scientific deal TERMINATED (shareholder vote): single-builder dependence persists on the same counterparty whose delays drove the securities class action; >1GW active, $99.4B backlog (+284%), Vera Rubin first bring-up (a weeks-long lead, not quarters); CEO sold $37.7M the day before the Meta news.
	- *VLM layer-renter verdict unchanged and sharpening*: CRWV rents the layer below (NVIDIA allocation + silicon) and sells into a consolidating layer above (labs multi-sourcing with short-notice exits); the durable layers in this stack are NVIDIA's and the grid's. Perez frenzy-phase read: CRWV is the infrastructure over-builder whose capacity becomes the next cycle's cheap substrate; the thesis's Lucent analog is the right reference class.
	- Management & Culture [MC-1] · gates: Gate 1 pass (neocloud offtake/SKU/power feed); Gate 2 fail post-Q2 $104B backlog (pipeline is consensus compounder narrative). Lens inert; grade conversion on [G-7]/[G-8]/credit.
	- Management & Culture [MC-2] · incentive duration / founder control: Dual-class 10-vote, Intrator 38.70% / founders ~73.6% of votes (15 Apr 2026 DEF 14A); time-based RSUs + discretionary cash; 10b5-1 sales not buys. Founder duration is the MW-conversion fighting mechanism; leverage vs NBIS is [G-8], not MC.
	- Management & Culture [MC-6] · bureaucratic entropy: Core Scientific termination (30 Oct 2025) + Microsoft delivery misses (Q1 2026) vs Q2 ~+500 MW conversion; debt-driven pace as entropy vs fighting, unresolved.
	- Management & Culture [MC-7] · product vs matrix: 2,189 employees YE2025 (881 YE2024) still below the ~5,000 heuristic; COO Jain (Aug 2024) professionalising ops. No matrix-ceiling transition yet.
- **Disconfirming check** (evidence-updated): the thesis said to size the position around credit risk and counterparty cadence, and that discipline is validated: the July damage came through the demand-premise channel, not a credit event, and no LOW/CLOSE trigger fired. The steelman for the bull: $18B exit-ARR floor raised, four largest labs all customers, re-rents at par. The corrected Rubin model adds a harder adversarial test: a dedicated contract at ~$12 cash with near-full coverage would clear 15% IRR and the gross-book screen and confine the thesis to capital-structure risk; cash below ~$8.22, a coverage/vintage blend under the screen, or a later 35–40% re-rent would validate the operating bear. Other dated falsifiers: Q2 print (~Aug: GM vs 65% line, Meta Compute commentary); MSFT renewal disclosure Q3–Q4; any DDTL outlook change. Base rate: levered infrastructure builders at 2.2x interest coverage into a supply-normalizing market rarely re-rate up before a full credit cycle passes; the convexity here is in the debt pricing, not the equity multiple. Fresh callout (2026-05-16, Chanos arguments) remains unaddressed; flag. MC lens inert on Gate 2; the [MC-6]/[G-10] entropy and new-venture-destruction base rate is already the thesis's credit-cycle outside view; founder dual-class does not beat it until a Hopper re-rent or Microsoft renewal print.

## Related Research

- [[Research/2026-10-17 - NBIS SPCX - Datacenter Buildout Forecast Census Jefferies Aterio - news]]: Datacenter buildout forecast (Census/Jefferies/Aterio)
- [[Research/2026-10-17 - NBIS - SMM China H100 Five-Year Closed Lease 82k Yuan H200 Near-Spot 127k - news]]: SMM China H100 5-yr closed lease ¥82k / H200 ~¥127k
- [[Research/2026-09-17 - NBIS - BofA FMS Crowded Semis AI Credit Fear - news]]: BofA FMS — crowded semis + AI infra credit fear
- [[Research/2026-09-17 - NVDA - NVIDIA DSX MaxLPS Tokens Per MW - news]]: DSX MaxLPS tokens-per-MW framing
- [[Research/2026-09-17 - NVDA NBIS - CoreWeave Multi-Rack Vera Rubin NVL72 - news]]: CoreWeave multi-rack Vera Rubin NVL72 bring-up
- [[Research/2026-09-17 - NVDA NBIS - MLPerf Vera Rubin First Peer Review - news]]: MLPerf Inference v6.1 — Vera Rubin first peer-reviewed numbers
- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]

- [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: T3 GPU-DDTL template = CRWV's capital structure; 5.9% contract-backed vs 9.625% unsecured = live GPU-residual quote; total principal debt $25.15B (Mar) → ~$35.6B (Jun) via DDTL 5.0 + Aug-10 SOFR+550 facility [web, single-source]

**Research notes:**
- [[Research/2025-06-09 - CRWV - CoreWeave Deep Dive]]: June 2025 snapshot of CoreWeave business model, scale, and unit economics; refresh required for post-Q1 2026 data
- [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]]: Jensen's three-part flywheel explicitly frames CRWV as demand-side reinforcement
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: GPU useful life extension 7-8 years, cluster-resign >35% gross margin, OpenAI's CRWV financing role
- [[Research/2025-12-05 - Macro - Gemini AI Bubble Risk Canvas]]: base rates for AI infrastructure bubble framings
- [[Research/2026-04-23 - Insight Surface Scan]]: vault-wide surface of AI infrastructure tensions
- [[Research/2026-08-04 - NBIS vs CRWV - Competitive Comparison]]
- [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]]: 2026-08-13 rewrite: cash $/hour + coverage + vintage; $9 = 18.4% IRR; 1.8×–3.0× corridor retired
- [[Research/2026-08-13 - NBIS CRWV - Economics of a Neocloud Unit Model - deep-dive]]: degentrading unit model; $11.6/hr is a retail outlier
- [[Research/2026-08-13 - Datacenter Capacity Cancellation Myth - deep-dive]]: 2026 US DC "cancellation wave" is announcement-layer noise
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]: nodal/LMP power-market framework: sharpens the location-level power-cost-pass-through disclosure ask (Outstanding Q#8, delivered power cost is nodal not a single number) and reinforces the willingness-to-pay-vs-bankability / contract-wrapper frame (Insight #6)


**Sector + macro context:**
- [[Sectors/Neoclouds & GPU-as-a-Service]]: parent sector MOC with full competitive landscape, miner-pivot bifurcation, pricing power trajectory
- [[Sectors/Compute & AI Compute Accelerators]]: upstream chip supply; Vera Rubin launch partner lineup
- [[Sectors/Data Center Power & Cooling]]: grid interconnect bottleneck; Vertiv unit economics
- [[Sectors/Custom Silicon & Networking Semiconductors]]: hyperscaler in-housing as dominant long-term demand risk
- [[AI Bubble Risk and Semiconductor Valuations]]: macro framing for credit cycle / capex normalization scenarios
- [[Macro & Technology/Sustainability of AI Capex]]: the AI-capex sustainability model that places CRWV in the fragile leveraged-merchant tranche; 25.8% interest/revenue past the historical builder break line; 2028-29 digestion vs. race-to-financing-ceiling timing and the dark-fiber-substrate second-order read

**Cross-thesis (strong factor exposure):**
- [[Theses/NVDA - Nvidia]]: sole GPU supplier, 13% equity owner, structural pricing-power upstream
- [[Theses/VRT - Vertiv Holdings]]: neoclouds 8-12% of FY26E revenue at 38-42% gross margin; same supply chain leverage
- [[Theses/META - Meta]]: $14B+ CRWV commitment plus $27B Nebius (counterparty concentration on the customer side)
- [[Theses/AVGO - Broadcom]]: custom silicon competition → long-term NVIDIA pricing compression → neocloud rental compression
- [[Theses/NET - Cloudflare]]: architectural alternative (edge AI vs. centralized GPU clusters)
- [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]]: miner-pivot category origin (IREN/APLD/CIFR pathway as comparable neocloud sub-segment)

**Cross-thesis (shared macro):**
- [[Theses/TSM - Taiwan Semiconductor]]: chip-fabrication supply chain underlying NVIDIA GPU shipments
- [[Theses/PSTG - Pure Storage]]: AI Compute Stack cluster adjacency (storage layer for GPU compute workloads)
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]
- [[Research/2026-07-22 - META Infrastructure Culture Reset - deep-dive]]
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]
- [[Research/2026-07-29 - LEGO Modular Datacenter Construction - deep-dive]]
- [[Research/2026-08-07 - GOOGL Gemini Decline GCP Financialization - deep-dive]]
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]
- [[Research/2026-08-08 - META Shanaka Clocks on One Building DC Finance - deep-dive]]
- [[Research/2026-08-10 - NVDA TileRT Ultra-High Interactivity InferenceX - deep-dive]]
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]
- [[Research/2026-08-11 - NVDA Superposition Open Weights Execution Share - deep-dive]]
- [[Research/2026-08-13 - NBIS NVDA - Nebius Q2 5GW Power Target - news]]
- [[Research/2026-08-13 - NVDA NBIS - CoreWeave Q2 104B Backlog - news]]

- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: Q2 print + credit-fragility / $500B MOU inversion; trigger-touch flags only
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM working-capital / Taiwan bank concentration as a delivery choke below the factory SPV
- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: Q2 $2.575B / adj EBITDA $1.51B (58.6%) / $9.4B capex / 1.5 GW·51 sites; A100 contract into 2029 at "attractive price" (2020-vintage residual)
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: named in the Baker book parse; no active-MW or residual-value print in this 13F
- [[Research/2026-08-15 - CRWV - Stress Test]]: late-cycle GPU-rental + leverage; Q2 backlog does not retire model
- [[Research/2026-08-26 - NBIS CRWV IREN vs Neocloud Complex - Competitive Comparison]]: twelve-name comparison; coordination proof (1.5 GW active, +25% list vs +17% input) against credit (covenant-lite over on the $2.6B facility); CRWV is the tenant at APLD 400 MW and CORZ 590 MW
- [[Research/2026-08-29 - NVDA NBIS - Denies Pausing AI Compute Partnership - news]]: ACP denial vs WSJ pause; tenant-control optics risk for neoclouds
- [[Research/2026-08-29 - NBIS CRWV IREN - Neocloud Tape on Nvidia ACP Pause Report - news]]: CRWV/NBIS/IREN fell on Nvidia revenue-share pause report

- [[Research/2026-08-31 - NBIS CRWV NVDA - SemiAnalysis Neocloud Security ClusterMAX - deep-dive]]: SemiAnalysis ClusterMAX 3.0 security chapter — isolation/patch as CISO gate, not TCO badge

- [[Research/2026-09-02 - NBIS - Nscale 3B IG Debt Package - news]]: Nscale ~$3B IG delayed-draw (JPM/GS) for Ward Co / Madison Co; Rubin inside bank paper; backlog→cash falsifier
- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]
- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]
- [[Research/2026-09-14 - NVDA CRWV NBIS - Viks AI Buildout Will Continue - news]]
- [[Research/2026-09-25 - NBIS NVDA - Cape Fear CoreWeave Second Contract Credit - deep-dive]]: Cape Fear deep-dive — CoreWeave second-contract credit; six-year GPU dep / no salvage

- [[Research/2026-09-23 - NBIS NVDA SPCX - SemiAnalysis ClusterMAX 3.0 GPU Cloud Rating - deep-dive]]: ClusterMAX 3.0 — technical Platinum stick; locked bare-metal vs Nebius pricing split
- [[Research/2026-09-23 - TSM CRWV NVDA - Semi Doped Daily Update September 23 - news]]: Semi Doped 23 Sep — $4.2B convertible close (lede; no term sheet)
- [[Research/2026-09-30 - NBIS - Meta Enterprise Platform Neocloud Bet - news]]

- [[Research/2026-10-01 - NVDA NBIS - CoreWeave Vera Rubin Cognition Production - news]]: Vera Rubin NVL72 commercial + Cognition first production customer

- [[Research/2026-09-30 - NVDA NBIS - BEP DevDay Cheaper AI Faster Agents - deep-dive]]: BEP DevDay — OpenAI ARR/agent volume colour for neocloud peer

- [[Research/2026-10-02 - NBIS - AIB Data Centers 50MW SE-US Lease - news]]: Nebius AIB 50MW SE-US lease — peer neocloud leased-power execution colour
- [[Research/2026-10-02 - NBIS - GPU Cloud Sept 2026 Rates Glut Falsified - deep-dive]]: DataStorage Sept 2026 — CoreWeave backlog/power scorecard; glut falsified

- [[Research/2026-10-02 - SPCX NBIS NVDA - TrendForce Data Center Tracker Google AWS GW - news]]
- [[Research/2026-10-04 - NBIS - Lambda 1B GPU Term Loan IG - news]]
- [[Research/2026-10-06 - NBIS - Inferize Acquisition Token Factory Cold Start - news]] — Nebius serving-runtime tuck-ins (Eigen, Clarifai, Inferize) vs CoreWeave developer-lifecycle tuck-ins (W&B, OpenPipe, Marimo, Monolith): orthogonal layers
- [[Research/2026-10-06 - NVDA NBIS - Cognition Vera Rubin 4.8x GB200 V100 Useful Life - news]] — Vera Rubin NVL72 limited availability; "hundreds" of Rubin GPUs across regions; Cognition first production customer; V100s still earning ~a decade after Volta
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct (CoreWeave blog): liquid-cooled switching for Vera Rubin NVL72 — 1.64 Pb/s per rack, +100% switching performance
- [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]] — SpaceX ~$40B Apollo-led, GPU-collateralised bank + IG financing — the same instrument class as CRWV's DDTL / private-credit stack
- [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]] — HB Capital: neocloud-tenant deals now need materially more structure, reserves and covenants; MS ~$800B asset-level/SPV need; ~$130B US DC ABS/CMBS 2026–28
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]] — Semi Doped 8 Oct: CoreWeave 240 MW AI cloud region at AdaniConneX India — first intl deployment outside NA/Europe

- [[Research/2026-10-12 - NVDA - BEP Vera CPU Agentic Execution Economics - deep-dive]] — BEP agentic CPU economics — soft neocloud execution-fleet adjacency
- [[Research/2026-10-16 - NBIS CRWV - CoreWeave Bonds Turn Distressed Neocloud Cost of Capital - news]] — 2032 notes ~15% / 77c; CDS >1,000bp; Luria non-renewal path; ORCL CDS record 288bp
- [[Research/2026-10-16 - NBIS - BNP Paribas Upgrade Scarce Compute Repricing 22B ARR - analyst-report]] — BNP upgrades NBIS but still prefers CRWV over one year
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]] — Bonds >15%, Luria 'destroying value at every turn' at 9%-to-earn-5%; Anthropic $16.8B quarter vs HIGH leg 3 (needs a contract, not revenue)
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — CDS record high, >60% implied default (15 Oct); >$10B value lost in four sessions; Nvidia $6.3B unused-capacity commitment to Apr 2032
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]] — 2032 unsecured ~15% vs ~6% IG need; $27.6B debt / ~$5B equity (Q2); 6.3x 2026E gross leverage; top-two 65% of Q1 revenue; Firmus/Nscale private-public gap
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]] — Anthropic first-loss chip debt 8.5% → 10%+; AI-credit floor read-across (weak match)
- [[Research/2026-10-18 - NBIS NVDA CRWV - Microsoft Cancels Nscale Loughton on UK Grid Delay IPO Risk - news]] — Nscale Loughton termination on a grid date; live-power operators as re-placement venues; CRWV >25% weekly fall cited as financing stress (weak match)
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]] — AWS TorchNeuron; CoreWeave named as the Nvidia-tied neocloud AWS sells Trainium against
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]] — SemiAnalysis DC Industry Model: +51.2 GW ex-China IT capacity in 2027 (39.4 GW operational/under construction), ~$1.36T leases 1Q–3Q26, −6.6 GW Q1'27 deficit flipping to ~9.7 GW shell surplus by Q4'28; HBM bits +27% 2027 [1×: SemiAnalysis]
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-20 - NBIS NVDA - Nscale Anthropic in Talks for Second 45B Monarch Rubin Cloud Deal - news]] — Nscale–Anthropic in talks on second ~$45B deal for a 460 MW Monarch (WV) building on Vera Rubin; ROFR on a third building [Reuters via Korea Times; CNBC]
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]] — Anthropic updated S-1 (WSJ via ZeroHedge): 1H26 revenue ~$16.3B vs $80.7B GAAP loss (~$72B convert reval), >$600B contracted compute heading to ~$750B, two customers 20% of revenue [1×: ZeroHedge]
- [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]] — Nebius CRO: price per MW rising ahead of plan, 20 Oct capacity auction cleared higher, 2027 capacity to sell out; Crusoe says A100/H100 rents above launch; no figures disclosed [CNBC; Stocktwits/Yahoo]
- [[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]] — Nebius $3.5B senior secured Citi facility: 364-day, Term SOFR +2.75% stepping to max +3.50%, sole MLA, DC/GPU/general corporate use; vs July $775M asset-backed SOFR +2.50% to Oct 2030; NBIS short interest 20% of float (15.4% Jan), Piper PT −22% to $185, CRWV bonds ~15% [Invezz; Nebius release]
- [[Research/2026-10-22 - NBIS NVDA CRWV - Jensen Huang Neocloud Demand Off the Charts but Capital Is Scarce - news]] — Huang at GTC Berlin: neocloud demand 'off the charts' but 'scarcity of capital' is the gap; Nvidia working to make its GPUs a 'financeable asset' (residual value), ties to Aug $500B financing platforms; Nebius/Mistral named for European power priority; 'no market is closed forever' on CXMT [CNBC; Stocktwits/Yahoo]
- [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]] — IFR: CoreWeave rout freezes DC financing — five DC IPOs pulled/delayed, Sept 8.875% DC construction bond ~90, banks holding back underwriting; Nvidia backstop (SB Energy) and sponsorship (Firmus) failing to clear [IFR]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]] — 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]] — Bernstein CoreWeave $76B funding gap vs Goldman $23B (deducts ~$15.7B 20%-TCV prepay) vs HSBC Reduce (8.9% ROIC); CRWV −10%, NBIS −7%; first DDTL 5.0 1.35x DSCR test ~30 Nov [Crypto Briefing]
- [[Research/2026-10-24 - SPCX - Memphis City Council Rejects 18-Month Data Center Pause - news]] — Memphis council 18-month data-centre moratorium fails 6–6 (one absent) on 20 Oct; mayoral 90-day regulation study; Southaven turbine Clean Air Act suit; sessions to 10 Nov [Yahoo News]
- [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia AI Guarantees 108.5B Gross Exposure SB Energy OpenAI Backstop - news]] — Nvidia contingent stack: up to $108.5B gross guarantees (~97% a $105B SB Energy/OpenAI PORTS-Pike lease guarantee, live from FY2029), $36B AI-cloud service commitments, $6.3B CoreWeave unsold-capacity backstop to Apr 2032; ~1.9× $56.6B cash [est.] [TokenPost; Nvidia CFO commentary]
- [[Research/2026-10-23 - NBIS NVDA ORCL CRWV - TikTok US Hunts 4GW Compute Capacity Oracle Stays Primary - news]] — CNBC: TikTok USDS JV sounding out multi-GW compute, one source says 4 GW by early 2030s; Oracle stays primary cloud (15% owner); no counterparty/site/price; CTOL sizes 4 GW at ~$85–134B [est.]; Oracle Investor Day 28 Oct [CNBC; CTOL Digital]
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-25 - NBIS BE - Bloom First Fuel-Cell Power Block Ready at Nebius Vineland 300MW Microsoft Campus - news]] — Bloom's first fuel-cell power block ready at Nebius Vineland ~5 months after signing (~250 MW guaranteed / ~328 MW installed, three 10-yr phases, up to $2.6B fees, $1.7B third-party project capital); Nebius hall not yet online; Bloom FY26 guide raised to $4.4–4.6B [Blockspace; Simply Wall St]
- [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]] — a16z/Ornn rental index: H200 +~160% 1 Jan→mid-Oct, B200 +~120%, H100 +~35%, A100 above January; Nebius on-demand H200 $4.50→$5.40 (+20%) and H100 +17% from 1 Oct 2026 [Crypto Briefing; a16z]
- [[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]] — Musk: debt markets largely closed to AI-only neoclouds, 'guppy-level death and consolidation'
- [[Research/2026-10-26 - NBIS CRWV SPCX NVDA - Nebius CEO Admits Neocloud Financing Has Tightened Says Company Has Enough to Build Its Gigawatt - news]] — Volozh: asset-backed/debt channel shut; Zitron 'coreweave is toast outside of whatever plan Blackstone can concoct'
- [[Research/2026-10-25 - NBIS NVDA CRWV - H100 Rental Prices Spiking Even as Wall Street Worries About an AI Bubble - news]] — CoreWeave 5Y CDS ~1,200bp (>60% implied PD); H100 rental index +44% — scarcity and solvency are separate variables
- [[Research/2026-10-28 - NBIS CRWV SPCX - Nebius Raises 250M Euros for Bethune Lille Data Centre First 60MW in December Stock Up 11pct - news]] — Nebius reportedly raises ~€250M (≈$279M) for Béthune (Lille), first 60 MW phase due December 2026; structure undisclosed (L'Informé); stock +~11% on capital-access sentiment
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]] — Microsoft FQ1 FY27: Azure +48% cc, Q2 Azure guide 49–50%; capex incl. finance leases $45.2B vs $50.67B expected (delayed GPU-as-a-service deliveries pushed to H2), ~75% short-lived GPU/CPU; commercial bookings −12% y/y, commercial RPO flat at $677B; FCF −27%; CNBC forward-capex figures internally inconsistent [CNBC + ZeroHedge]
- [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]] — Nvidia weighs RVG on Nscale construction debt: neocloud financing splits into vendor-backstopped vs not; CRWV/NBIS/IREN >30% down in October
- [[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]] — Tekedia: Microsoft (capex $175B→$170B) and Alphabet ($195–205B held) both blame part of capex shortfall on late third-party capacity; CRWV/NBIS/IREN/ORCL sold off; Firmus IPO withdrawn, Nscale prospectus stale, Gartner 80% neocloud consolidation by 2030
- [[Research/2026-10-31 - NBIS CRWV ORCL NVDA - Satya Nadella Bashes Neoclouds Renting AI Capacity Not a Business - news]] — TIKR: Nadella calls concentrated capacity rental 'not a business' and sells to big buyers only 'as long as the pricing is right'; CRWV top-3 36/26/10%, debt $29.8B; ORCL RPO $638B ~half OpenAI (S&P), FCF −$23.7B
- [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]] — FourWeekMBA from 10-Qs: Alphabet $91.9B backstops, Meta $41.5B RVGs (max exposure $68.4B), tenant-credit ~6% vs ~9%; SpaceX $40B Apollo lease on balance sheet; Nvidia $105B SB Energy cap; CoreWeave ~1,000bp CDS
- [[Research/2026-11-02 - NBIS NVDA SPCX CRWV - H100 Rental Prices Showing Signs of a Decline 19pct Below October Average - news]] — H100 '−19%' is a panel artefact; CoreWeave on-demand H100 $6.16 (~1.9× specialist median); 2023–24 lease expiries + second-hand Hopper named as re-rent pressure [TechFlow; GPU Economy; Compute Terminal]
- [[Research/2026-11-02 - NBIS ORCL NVDA SPCX CRWV - Oracle Files to Sell 20 Billion in New Stock Bonds to Finance AI Buildout - news]] — Oracle CDS 292bp (+265% YoY) vs equity −8.8% on a pre-announced raise; ~7.3% IG floor vs CoreWeave ~15% [CNBC; SEC]
- [[Research/2026-11-01 - NBIS SPCX NVDA - SemiAnalysis Datacenter Backlash Goes Bipartisan Midterms 2028 Buildout - deep-dive]] — SemiAnalysis: backlash now bipartisan (9 of 20 nominees want a pause); 2027 ~3/4 under construction (+50 GW kept); Texas ~30% of 2028 US net adds (62.2 GW); TCEQ freeze closes the onsite-power route; first checkpoint ERCOT audit 10 Dec
- [[Research/2026-11-05 - NBIS SPCX CRWV - Texas Ohio Georgia Data Center Risks After Democratic Election Wins - news]] — TX/OH/GA DC politics after Democratic wins; CRWV in Texas-exposure companion set [Investing.com; 247]
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-07 - NBIS - CoreWeave Bond Yield Tops 16pct AI Credit Stress - news]] — CoreWeave bond yield tops 16% as AI credit stress rises; financing continues at re-rated price
- [[Research/2026-11-07 - NBIS - Microsoft Design Change Delays IREN Texas 4B ARR - news]] — MS design-change delay at IREN Texas — peer MS-oversight / delivery-selectivity colour
- [[Research/2026-11-08 - NBIS - IREN 90pct GPU Capex Prepayment vs Microsoft Filing - deep-dive]] — Cape Fear: IREN advertised 90% GPU-capex prepay is ~32.7% of contract value vs Microsoft 20% of value — percentages do not share a base [Cape Fear]
- [[Research/2026-11-08 - SPCX - Musk Says Government Work Under 10pct of Revenue - news]] — Musk: SpaceX government work <10% of revenue; AI unit larger than Starlink; Anthropic reported at 34.5% with 90-day exit from early 2027 [TNW]
- [[Research/2026-11-08 - NBIS NVDA - IREN Recontracts H100s at Double Original Price - news]] — IREN CEO: older H100s recontracted at double the original Prince George contract price [TIKR]
- [[Research/2026-11-08 - NBIS SPCX CRWV - US Voters Favor Data Center Restrictions in 40 of 41 Local Ballot Measures - news]] — Wccftech: post-election datacenter ballot losses; CRWV traded as the sector-beta proxy (Reuters) [1×: Wccftech]
- [[Research/2026-11-07 - NBIS 000660 SPCX NVDA - AI Daily Roundup Lenders Price AI Risk GPU-Backed Debt - news]] — FourWeekMBA roundup: CRWV 2031 notes 16.33% vs Meta 5.85%; 4.2 GW contracted / ~2.7 GW inactive [1×: FourWeekMBA]
- [[Research/2026-11-09 - NBIS CRWV - Norway Halts Grid Connection Applications for New Data Centers - news]] — DCD: Norway grid-reservation halt; CoreWeave named among operators with Norwegian sites; approval status undisclosed [1×: DCD]
- [[Research/2026-11-09 - NBIS SPCX - Riot Platforms Signs 910MW Agreement with Unnamed Frontier AI Lab - news]] — DCD + Riot IR/10-Q: Anthropic signs 910MW / 15-yr powered-land lease with Riot and owns its compute (cross-thesis read) [IR]
- [[Research/2026-11-11 - NBIS CRWV NVDA - Anthropic 34p9B Lambda Computing Deal Now Open to Termination - news]] — Anthropic S-1/A-2 via Chip Dispatch: $34.9B Lambda tranche now terminable by either party after a missed lease; Microsoft floor up to $47.2B regardless of usage; contingent bucket $186.2B
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]] — Semi Doped 11 Nov: Q3 revenue $3.66B (+168%) vs $3.55B est; FY26 raised to $13.0–13.3B; backlog $132.5B; ~$9B customer prepayments over next 3 months; CFO: 2027 capex ~flat if only building for signed contracts; $709M net loss, $846M net interest; bonds still >16%
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]] — Temple 8: names CRWV among neoclouds to resell into the rally; private-credit tightening dated Q1–Q2 2027; no CoreWeave-specific credit data
- [[Research/2026-11-12 - GLD CCJ - TSCSW Are Commodities The Buy Of The Decade - deep-dive]] — TSCSW: CoreWeave paper >16% cited as AI borrowers crowding junior resource issuers out of the capital queue; debt figures single TIKR citation
- [[Research/2026-11-10 - NBIS NVDA CRWV - CoreWeave Q3 Beat Raise 1p1B Quarterly Interest Bill Debt 47B - earnings]] — Q3 2026: rev $3.66B (+168% y/y), adj. op income $379M, FY26 $13.0–13.3B, backlog $132.5B; debt $46.9B (+$11.8B q/q), Q4 interest $1.05–1.15B; ~$9B prepay, IG DDTL ~7–7.5%; 130k/170k paid-off GPUs re-contract 2027/28
- [[Research/2026-11-11 - NBIS CRWV - CoreWeave Turns to Customer Prepayments Shorter Contracts to Fund AI Growth - news]] — TechCrunch: prepayments + DDTL 5.5 for built capacity; short-term >$40M/MW; lender tenor preference caps short-term financing
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]] — SemiAnalysis: Huang exit; founder-mediated Nvidia supply/credit/allocation; SK Hynix 2027 HBM4 ~$3.0–3.3/Gb Nvidia vs ~$3.7–4.1/Gb other Tier 1 [est.]; 'Jensen put' neocloud backstops; RASA House 369–22
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]] — SEMIVISION: three-channel frame (procurement diversification, Nvidia financing withdrawal, cadence slip); TSMC insulated; design wins ≠ shipments
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]] — Nebius Q3: revenue $980.8M beat (~1/3 non-recurring); FY26 guide to low end; 2026 capex ~$27B, 2027 capex $40–45B; enterprise logos Databricks, Datadog, Palantir, Snowflake
- [[Research/2026-11-12 - NBIS - Nebius Signs 12bn Q3 Deals Prepayments Cover 100pct of Capex Microsoft Vineland Delay - news]] — DCD: Nebius $12B Q3 deals; prepayments >100% of capex; Microsoft Vineland delay as DataOne temporary power wound down; Microsoft tightening neocloud oversight (Nebius, IREN, Nscale)
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]] — P Equity (opinion, free post): three-channel key-person read of the Huang exit — regulatory (Megaspeed → tighter export/remote-access controls → guidance risk even on a small DOJ fine), supply-chain relationship discount (restates SemiAnalysis 2027 HBM4 ~$3.0–3.3 vs ~$3.7–4.1/Gb [est.]), vendor financing (Kress questioned backstop deal selection/ROI per WSJ → less neocloud financing → ASIC opening); doubts Culper's >20% grey-channel China share; competitor growth figures [1×: P Equity]
- [[Research/2026-11-12 - NBIS IREN CRWV - Nebius Tests the Neocloud Playbook with 40 Billion in Planned Spending - news]] — TechCrunch: Microsoft termination-on-delay right in Nebius's Vineland contract (read-across to CRWV's Microsoft book)
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Rise With H200 Up Nearly 49pct in a Month - news]] — TokenPost/Ornn: transaction-based H100/H200/B200/A100 rental marks all up m/m
- [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]] — MVC Investing: NBIS Q3 review; CRWV as EBIT-margin / profitability-timing comparison peer
- [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]] — 456X Evening Brief 13 Nov: $4B Meta-contract-backed loan at ~7.5% vs ~16% unsecured; ~$9B prepayments next 3 months; managed inference +10–20pp GM (Goldman); Q3 interest $846M on $46.9B debt [1×]
- [[Research/2026-11-16 - NVDA NBIS CRWV - Irrational Analysis Market Memo Guillotines and Gigawatts - deep-dive]] — Irrational Analysis: political read on 2028 US capacity; vendor-financed startups and neocloud backstops listed as red flags without analysis [1×, opinion]
- [[Research/2026-11-14 - NBIS - Economiyaki Calculating Nebius Funding Gap Who Pays for 45B of 2027 Capex - deep-dive]]: Comparison peer: NBIS's implied 2027 ABF is contract-and-GPU-secured, the same collateral family as CRWV's DDTLs, though ring-fenced and IG-offtaker-backed
- [[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]]: DDTL V ≥95% hedge deadline 16 Nov (30-day cure); filed-vs-posted GPU price gap; ABS spreads T+195→T+257bp
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: Nvidia financing pullback, UBS $50B+ air pocket, QTS debt sale cut ~60%
- [[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]] — Gus Wisanggeni: neocloud sell-off; CRWV interest ~4× operating income; $6.3B Nvidia unsold-capacity commitment
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: CoreWeave the only cloud with multi-rack Vera Rubin MLPerf Training results (DeepSeek-V3 in 17.65 min on 256 GPUs); SemiAnalysis cites tighter financing for non-hyperscaler-backed projects.
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]] — Nvidia Q3 FY27 call: CoreWeave adopts Vera CPU; neocloud commitments and guarantees conditional on counterparty financing and build-out
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news]] — Kress on the Q3 FY27 call: token prices −~60% since May, Hopper recontracted at up to 2x original price on multi-year deals, B300 rents +60% since launch; a vendor 'up to' claim with no $/hr, counterparties or fleet share; supply commitments $309B (Wccftech headline says $390B); FT: Nvidia asked partners for ≥51% non-China allocation [2 sources: Wccftech, KuCoin]
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-21 - SPCX NVDA - SpaceX Lands Record 44B Financing to Buy Nvidia Vera Rubin AI Chips - news]] — SpaceX ~$44B GPU-collateralised, lease-backed financing; ~$25B IG tranche at ~8.3%: a spread benchmark for GPU-backed debt (no CRWV figures)
- [[Research/2026-11-22 - NBIS NVDA CRWV - Nebius Stock Third-Party Construction Delays 27 Billion Build-Out Shares Close Down 16pct at 81 Citi Cuts Target to 215 - news]] — NBIS −16% to $81.31 with CRWV and IREN in the same no-catalyst rout; twin pricing persists
- [[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]] — Asymmetrical Bets background call with McBee: capital-structure decomposition (21% unsecured, 7.9% blended), ≥$4B IG loan at ~7–7.5%, 25% prepay at full rate card, Ampere/Hopper repriced +30–50% above original; Nebius 12–18 months behind (mgmt)
- [[Research/2026-11-23 - NVDA CRWV - Shanaka Who Pays First Nvidia Guarantee Loss Waterfall - deep-dive]] — Shanaka 'Who Pays First': CoreWeave as the worked neocloud-backstop example ($6.3B unsold-capacity order to Apr 2032; ~$326.3M paid 2025, $59.6M Q1 2026)
- [[Research/2026-11-25 - NBIS NVDA CRWV - CoreWeave Bonds Hit Record Lows Wiping Out the Nvidia-Driven Rally - news]] — 24 Nov: all four CRWV notes at lifetime lows (74.9–80.9c, ~17% [est.]), CDS >1,200bp; reinstatement rally fully reversed; NVDA CDS +3.4%
- [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]] — BigGo: SpaceX Blackwell spot cut to contract level ($10–12); CRWV −11.9% on 24 Nov; ~$10bn re-rent claim on ~300k GPUs expiring 2027–28 vs CRWV contract price rises (+25% Jul, +10% late Q3) [1×: SemiAnalysis]
- [[Research/2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s - news]] — Wccftech relay of the same SemiAnalysis note: ~50k H200 re-marketed at ~$5 for early 2027
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: banks to sell a $4.5B loan backed by GPUs for the Meta contract (Bloomberg/Quartz)
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-27 - NVDA - Nvidia B300 Chip Exporters Have to Find New Buyers as US Curbs AI Computing Rentals to China - news]] — CNBC via WinBuzzer: thousands of B300s meant for China-renting DCs being resold; some suppliers refuse neoclouds with any China renters; Liquid Compute B300 index $7.72→$7.19/GPU-hr (end-Oct→24 Nov) [1×]
- [[Research/2026-11-27 - NVDA SPCX CRWV - NVIDIA Rack Shipment Forecasts Raised as Nomura Lifts 2027 NVL72 Target to 75000 - news]] — Nomura lifts 2027 NVL72 racks 66k→75k (≈2k is 2026 slip; 2026 62k→60k; two-year +5.5% [est.]); SpaceX +7 GW ≈21k racks ≈28% of 2027 [est.]; 2028 flat at 77k [1×: Nomura via 456x]
- [[Research/2026-11-26 - NVDA DELL SMCI - Nvidia Halts Chip Shipments to Southeast Asia Amid US Export Controls FT - news]] — Commerce licence rule (eff. 19 Nov) for ID/MY/SG/TH + Brazil, 90-day window for China-serving DCs; Nvidia SEA server pause "unspecified period"; Singapore unconfirmed, Thailand ~0.7% of chip imports [1×: FT via CryptoBriefing/24/7 Wall St]
- [[Research/2026-11-29 - SPCX NVDA - Musk Says Google Wants to Rent More SpaceX Compute on Top of 920M-a-Month 110k-GPU Deal - news]] — Musk (28 Nov X posts): Google "has expressed interest in renting more" on top of the ~$920M/month, ~110k-GPU deal; large coherent blocks reprice up, sub-~5k-GPU rentals cheaper; enforceable part of the ~$30B headline ≈ $5.5B (~18%) on the 90-day post-2026 exit [est.]
- [[Research/2026-11-29 - NVDA - Vera Rubin Sweeps MLPerf Training v6.1 Up to 2x GB300 per GPU 97pct Scaling - news]] — MLPerf Training v6.1 (16 Nov US): Vera Rubin first round, sole full-suite submitter; up to 2x GB300 per GPU only on DeepSeek-V3 671B, median ~1.5x; 97% scaling; Nvidia reruns cut GB300 time-to-train ~20–28% on software alone [est., unverified]
- [[Research/2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news]] — The Information via Crypto Briefing: Nvidia requires neoclouds to submit client lists and per-client GPU needs before allocation, can reclaim hardware if builds slip; neocloud contingent commitments down to $32B `[1×: unnamed sources]`
- [[Research/2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive]] — BuySellRam, 1,330 dated price points (25–26 Nov): H100 indices ~$3.10–3.16/hr, +29.6% y/y; used 8-GPU H100 server ~$235k (Sep 2026) vs ~$210k (Sep 2024); 17–20-month gross payback at 70% utilisation `[1×: ITAD dealer dataset]`
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-11-30 - NET NBIS CRWD PANW - SemiAnalysis Cybersecurity Monday The COVID Moment Is Here - deep-dive]] — SemiAnalysis 30 Nov: CVE volume 4x in ten months, RSA re-signing risk; neoclouds the 'densest concentration of booty' with security now the top ClusterMAX line item; Fireworks breach churn (Cursor, Notion); lab cyber-defence $50B+ 2027 estimate
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-01 - NVDA SPCX CBRS CRWD - BEP All Roads Lead to Nvidia GTC DC - deep-dive]] — BEP 1 Dec: GTC DC scorecard — Cerebras decode inside Nvidia's Dynamo stack, 14-day DSX pod, Kyber Galaxy for SpaceX, LPX security partners (CRWD/PANW/NET); every number is an Nvidia claim; six dated tests incl. 2027-03-31 Sentry gate
- [[Research/2026-12-02 - NBIS CRWV NVDA 000660 SNDK - Semi Doped Beyond GPU Rental Crusoe Managed Inference MemoryAlloy - video-transcript]] — Semi Doped 2 Dec (Crusoe-sponsored): Crusoe pitches per-token managed inference, fine-tune/RL and MemoryAlloy KV-cache fabric on a vertically integrated build — same full-stack playbook as Nebius; self-described, no third-party numbers
- [[Research/2026-12-02 - SPCX NBIS NVDA ORCL META - TrendForce Data Center Tracker 003 AWS Breaks Ground in Indiana 69 GW Left to Build - news]] — TrendForce DC Tracker 003: 69 GW left to build, ~54 GW under construction; newly permitted capacity falling; SpaceX Starbase ~750 MW air permit (16 Nov); Oracle Jupiter delayed; Meta Hyperion ~3.3 GW of 5 GW by 2030
- [[Research/2026-12-03 - NVDA - P Equity Highlights Jensen Huangs Senate Hearing - news]] — P Equity 3 Dec: Huang Senate testimony — end-user blind spot admitted, SEA sales accounting offered to committee, inconsistent Megaspeed timeline, Singapore revenue-reporting defence, China 'practically zero'
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]] — Semi Doped 7 Dec: Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks
- [[Research/2026-12-08 - CRWV NBIS - CoreWeave Slides After 3B Jane Street Rescue Financing Premium Really Discount - news]] — ZeroHedge 8 Dec: $3B Jane Street units at a '25% premium' are a 5–36% effective discount once the $95 warrant is valued; CDS 1,450bps; post-30 Sep contracts 3–6 months at ~$40M/MW
- [[Research/2026-12-08 - NBIS CRWV NVDA - Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40pct - news]] — DCD 8 Dec: BI cuts 2027–30 neocloud spend ~40% to $754.8bn; Microsoft debating new neocloud deals
- [[Research/2026-12-08 - NBIS CRWV - Nebius Auctions GPUs and Asks for Up to Half the Cash Up Front - news]] — The Inference 8 Dec: Nebius GPU auction with up to 50% cash up front; CRWV ~$40M/MW short-term rate, 130,000+ GPUs renewing at November rates
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]] — TrendForce 8 Dec: CRWV grouped with NBIS as funded neoclouds able to hold 2027 capex broadly flat
- [[Research/2026-12-08 - NBIS META - Nebius Expects 17-20B Customer Prepayments to Fund 2027 Buildout - news]] — Blockspace 8 Dec: Nebius SOFR+250 contract-backed facility vs CRWV SOFR+450 GPU-resale paper
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: CFO at Nasdaq conference — Ampere/Hopper pricing +30–50% q/q, qualified demand ~10x remaining 2027 capacity, some older GPUs contracted into a seventh year past depreciable life; Jane Street $3B at $60 vs $109 in April; new $4.3B term loan, backlog capital covered through 2027 [IR / transcript]
- [[Research/2026-12-09 - NBIS CRWV - Crusoe Cloud GPU Price Increase - news]] — explainx.ai 8 Dec: Crusoe on-demand list +10–26% from 1 Dec (H100 $4.50, H200 $5.40, B300 $9.90; B200 newly listed $8.50) [tracker-reported, confirmed on vendor page]; list ≠ contract
- [[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]] — ad-hoc-news / Tom's Hardware 7 Dec: Marvell stops native UALink switches ('Ethernet always wins'), keeps UALink-over-Ethernet, Teralynx T100 as ESUN base; Q3 FY27 $3.155B (+52%), Q4 guide $3.90B ±5%; BI 2027–30 neocloud capex $1.27T → $754.8B
- [[Research/2026-12-10 - NBIS ANT - Nscale and Anyscale End Acquisition Talks Construction Paused at Anthropic Monarch Campus - news]] — DCD 10 Dec: Nscale drops the $1.65bn Anyscale deal and begins a 'managed ramp-down' at Anthropic's Monarch campus until project financing closes (expected Q1 2027); IPO pushed to 2027; Bloomberg: ≥$30bn needed, contract terminable on a funding or delivery slip; the Nvidia guarantee was never finalised
- [[Research/2026-12-10 - NBIS META CRWV - Meta Deal Up to 27 Billion Over 5 Years Bigger Than Microsoft - news]] — TIKR 10 Dec (BofA LevFin conference, 1 Dec): Nebius VP corporate development puts Meta at 'up to ~$27B' over five years — $12B dedicated plus up to $15B take-or-pay backstop on unsold merchant capacity at pre-agreed prices; the IG commitment anchors >$10B of 2027 financing; verbal, not contract text
- [[Research/2026-12-11 - NBIS ANT - Nscale Weighs Selling Monarch Campus Holding Anthropic Contract - news]] — StockAnalysis/FT 11 Dec: Nscale's board weighs bridge financing, Nvidia credit support or (last resort) a sale of the 8GW Monarch campus; Anthropic's $45B lease (40% of Nscale's contracted-unearned revenue) can walk if full financing misses the February 2027 deadline
- [[Research/2026-12-10 - NBIS NVDA - Nvidia Scandal Reshaping Chipmakers Business Model - news]] — WIRED 10 Dec: Huang tells House Intelligence Nvidia will keep title to Vera Rubin systems sold to 'regional cloud providers' (end-user disclosure, Fleet Intelligence, provider-held Commerce licence); WIRED says Nebius 'seemingly' in scope; NBIS −10–14% [1×]
- [[Research/2026-12-11 - NBIS AVGO - Broadcom Kawwas Neocloud Deals Not Interested Unless 1 of the 5 - news]] — 24/7 Wall St. 11 Dec: Broadcom's Kawwas (Barclays, 10 Dec): top 5 customers ~80% of demand, their neocloud slice 'starting to shrink', no neocloud deal unless 1 of the 5 owns the demand; IREN −8%, NBIS −6%, CRWV −5%
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]] — TIKR 10 Dec: Murphy (UBS, 2 Dec): scale-up optics at a $1B annualised run rate in CY2027 from ~0 in 2026 (May guide ~$300M FY28); <5% of the >$22B FY28 outlook against ~1/3 of the combined company going to Lumentum holders; MRVL −6% on 10 Dec
- [[Research/2026-12-14 - NBIS ANT CRWV - CoreWeave Exits the Nasdaq-100 After Six Months as Anthropic Fast-Tracks In Nebius Keeps Its Seat - news]] — investingLive/Invezz 14 Dec: CRWV deleted from the Nasdaq-100 at the annual rank review, ANT added via Fast Entry (no deletion required), NBIS retained within the 101st–125th buffer; ~$13B passive ANT buying concentrated into the 18 Dec close (quarterly expiry); Fast Entry gives reduced weight below 20% float.
- [[Research/2026-12-14 - NBIS ANT NVDA - Nscale Seeks Nvidia Guarantee to Rescue 45B Anthropic Site - news]] — AI Weekly/NYT 14 Dec: Nscale seeks an Nvidia residual-value guarantee to restart the $45B Anthropic Monarch site; it would protect construction lenders, not revenue — Anthropic keeps an SEC-disclosed right to terminate tranches on missed delivery/uptime; Nvidia's disclosed maximum guarantee exposure is $118B ($105B on one OpenAI-linked campus); talks first reported late October.
- [[Research/2026-12-21 - NBIS - CLT1 Permits Cleared and Cloudflare Tie-Up - News]] — ad-hoc-news 18 Dec: CoreWeave completed a $4.3B investment-grade financing line, easing sector funding concerns
- [[Research/2026-12-24 - CRWV NBIS NVDA - Nvidia Halts Its Pledge to Buy CoreWeave Unsold Capacity - news]] — The Inference 22–23 Dec (citing NYT): Nvidia halted CoreWeave unsold-capacity pledge (CFO 1 Dec) and refused extra long-term financing; ~$11B 2027 maturities, Q3 interest $846M vs $207M op inc, Q4 interest guide $1.05–1.15B, $47B text debt vs $66.22B Q3'26 SEC series (unreconciled)
- [[Research/2026-12-24 - NVDA NBIS CRWV - Nvidia Plan to Own and Rent AI Systems Where End Use Is in Doubt - news]] — Invezz 23 Dec: Huang narrowed rent-not-sell to 'wherever there are questions' on end use; covered neoclouds undisclosed
- [[Research/2026-12-27 - NBIS NVDA CRWV - SoftBank Pauses SB Energy IPO and Tests the 500 Billion Ohio Campus - news]] — Bloomberg via The Edge Malaysia 25 Dec: SoftBank puts SB Energy's IPO on hold; Nvidia's up-to-$105B backstop hinges on financing and completing the ~$500B Ohio campus; planned 90% debt / 10% equity
- [[Research/2026-12-27 - NBIS CRWV NVDA - CoreWeave Says 2027 Demand Is 10x Spare Supply as B200 Offtake Falls to 4.17 - news]] — 456X Evening Brief 25 Dec: CoreWeave cites 10x demand for spare 2027 capacity (remark dates from its Q3 call) while a one-year B200 offtake price fell from a $5.5 peak to $4.17 [1×, unnamed supply-chain source, unit not given]
- [[Research/2026-12-27 - NBIS NVDA CRWV - Export Curbs Leave Used Nvidia Servers Unsold and Test GPU Collateral - news]] — Tom's Hardware and TechSpot 24 Dec (from the Guardian): export curbs leave US resellers holding ready-to-ship Nvidia servers; ~$1B-a-year resale market is a thin test of $25–50B GPU fleets; no price decline reported
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]] — Ornn spot and short-term GPU rental rates fall in late December.
- [[Research/2026-12-30 - NBIS - LTN Compute and Zettabyte Launch B300 and Self-Service GPU Clouds - news]] — LTN Compute and Zettabyte launch regional and self-service GPU clouds.
- [[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]] — AWS raises reserved B200 rates while spot and other rental categories diverge.

## Log
### 2026-12-24
- Numbers refresh: 1 metrics updated (FMP), 1 material. Market Cap ~$23.2B→~$29.4B (+26.9%). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ~$25.9B→~$23.2B (-10.3%). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ~$28.4B→~$25.9B (-9.0%). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$27.4B→~$21.6B (Δ-21.0). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$26.9B→~$27.4B (Δ1.8). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$29.6B→~$26.9B (Δ-9.2). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$33.2B→~$29.6B (Δ-10.7). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261105-012801)]]
- [[Research/2026-11-05 - NBIS SPCX CRWV - Texas Ohio Georgia Data Center Risks After Democratic Election Wins - news]]: Election-driven DC politics in TX/OH/GA — CoreWeave named in companion Texas exposure framing; campaign≠statute; no site-level CRWV halt disclosed — conviction unchanged (medium).

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$33.8B→~$33.2B (Δ-1.8). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$36.5B→~$33.8B (Δ-7.4). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$48.6B→~$36.5B (Δ-24.9). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$47B→~$48.6B (Δ3.3). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261008-014025)]]



### 2026-09-30
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$49B→~$47B (Δ-3.6). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20260930-003639)]]

### 2026-09-24
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$46B→~$49B (+5.7%). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$45B→~$46B. Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20260917-005936).md]]
### 2026-05-15
- Initial thesis created. Conviction: medium — best-in-class operating execution (56% adj EBITDA margin, $99.4B backlog, IG-rated GPU-collateralized debt) is genuinely impressive, but the structural setup (67% Microsoft concentration, $46B liabilities vs $3.3B equity, NVIDIA's 13% equity stake as vendor-financing flywheel, OpenAI's $22.4B contract serviceability, second-cycle DDTL re-rent risk) keeps this from being a high-conviction long. Sized as a credit-risk position, not a pure AI demand position; the trade is "long the cleanest neocloud equity while short its counterparty-concentration credit risk via NVDA pair or sector hedges." Primary sources: CoreWeave Q1 2026 earnings ($2.08B revenue +112% YoY, $99.4B backlog, $40B+ Q1 new commitments), DDTL 4.0 disclosure ($8.5B at A3/A-low IG ratings), NVIDIA $2B follow-on equity Jan 2026 (13% stake, $4.7B value), [[Research/2025-06-09 - CRWV - CoreWeave Deep Dive]], [[Sectors/Neoclouds & GPU-as-a-Service]].

### 2026-05-22 (manual)
- Status change: portfolio-wide realignment — not in current Live Portfolio holdings; status active→monitoring.

### 2026-06-03 (/sync)
- [[Research/2026-06-03 - Neoclouds NBIS vs CRWV - deep-dive]] + [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]]: New public peer [[Theses/NBIS - Nebius Group]] created (cleaner balance sheet; execution-vs-credit framing). 40% H100 1-yr contract-rate rebound (Oct'25 $1.70→Mar'26 $2.35) partially rebuts the rental-compression bear thread; rental-economics framework bounds neocloud pricing ($4.92 floor / $9.63-12.25 ceiling at Vera Rubin). Conviction unchanged (medium) — rebound is demand-cyclical not structural; DDTL re-rent risk intact.

### 2026-07-10
- Mental models pass: batch-4 evidence sweep populated ## Mental Models — core premise contested by a competitor class the triggers never anticipated (Meta Compute + xAI→Anthropic 90-day-out template); 0 LOW/CLOSE triggers fired yet stock -40% YTD — the market repriced the premise; contract book (98% take-or-pay, H100 re-rents at par) protects near-term P&L while credit market already priced the wedge (9.75% unsecured vs 5.9% secured); add a hyperscaler-excess-capacity trigger; 05-16 Chanos callout still unaddressed — conviction unchanged (medium); Q2 ~Aug, MSFT renewal Q3-Q4.

### 2026-07-12
- Numbers refresh: 1 metric updated, 0 material. Market Cap ~$59B→~$48B (-17.8%, non-material). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20260712-174510)]]

### 2026-07-12 (/numbers)
- Numbers refresh (second same-day pass): 0 metrics changed — Market Cap rounds to already-current ~$48B. Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20260712-184111)]]

### 2026-07-29 (/sync)
- [[Macro & Technology/Sustainability of AI Capex]]: AI-capex model places CRWV in the fragile leveraged-merchant tranche; cross-sources the 25.8% interest/revenue as *past* the historical ~20-25% builder break line and dates the correction (2028-29 digestion or race-to-ceiling air-pocket) — conviction unchanged (medium): sharpens Bear Case driver #1 with an external outside-view frame, no new failure mode. Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-sync 2026-07-29-155247)]]

### 2026-08-04
- Comparison [[Research/2026-08-04 - NBIS vs CRWV - Competitive Comparison]]: CRWV wins on scale, valuation, and boom-duration torque, but its Q1 interest burden turns a demand miss into capital-stack impairment — conviction unchanged (medium; cheapness offsets no full credit-cycle proof).

### 2026-08-06
- [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]]: ≥2.0× contracted Rubin pricing clears the fleet hurdle; CRWV's risk shifts to coverage, 2028–2029 re-rent and ~$22B pro-forma debt — conviction unchanged (medium; stronger initial economics offset by the same claim-stack risk).
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]: nodal/LMP framework sharpens the location-level power-cost-pass-through ask (Outstanding Q#8) — delivered power cost is nodal (basis/congestion), not one number — and reinforces the duration/counterparty risk (near-term willingness-to-pay ≠ bankable long-duration power). Conviction unchanged (medium).

### 2026-08-12
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]: GPU repricing cycle stresses leveraged neocloud unit economics — reinforces rate/power sensitivity; conviction unchanged.

### 2026-08-13
- [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]]: rewrite retires 1.8×–3.0× corridor; $9 clears 15% IRR and fails only the gross-book screen; coverage <~44% at $12 fails the screen — conviction unchanged (medium): operating bear is still coverage/vintage/re-rent, claim-stack untouched.
- [[Research/2026-08-13 - NBIS CRWV - Economics of a Neocloud Unit Model - deep-dive]]: $11.6/hr payback is a retail outlier; wholesale + Rubin-2× keep CRWV a layer-renter — conviction unchanged (medium).
- [[Research/2026-08-13 - Datacenter Capacity Cancellation Myth - deep-dive]]: 2026 US DC cancellation headlines are announcement-layer noise; does not lift the DDTL/re-rent bear — conviction unchanged (medium).
### 2026-08-14
- [[Research/2026-07-22 - META Infrastructure Culture Reset - deep-dive]]: Meta tokens/$ + SKU tribalism — demand color, not a DDTL print — conviction unchanged (medium).
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]: operator TCO is contract coverage, not $6 numeraire — re-rent still the 2028–29 ask — conviction unchanged (medium).
- [[Research/2026-07-29 - LEGO Modular Datacenter Construction - deep-dive]]: DSX Air twins — execution color, not residual-value — conviction unchanged (medium).
- [[Research/2026-08-07 - GOOGL Gemini Decline GCP Financialization - deep-dive]]: GCP as competing neocloud/TPU host — layer-renter frame intact — conviction unchanged (medium).
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]: 90-day CSA product vs CRWV multi-year take-or-pay — duration contrast, not a backlog print — conviction unchanged (medium).
- [[Research/2026-08-08 - META Shanaka Clocks on One Building DC Finance - deep-dive]]: 20–25y amort vs 4y occupancy — residual-value analog for GPU collateral — conviction unchanged (medium).
- [[Research/2026-08-10 - NVDA TileRT Ultra-High Interactivity InferenceX - deep-dive]]: interactivity TCO is software, not a re-rent rate — conviction unchanged (medium).
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]: DDTL residual/re-rent + vendor-finance analog; correlated PD×LGD — Outstanding Q#1 sharper — conviction unchanged (medium).
- [[Research/2026-08-11 - NVDA Superposition Open Weights Execution Share - deep-dive]]: remarketing/second-cycle clock is the open-weight implication — conviction unchanged (medium).
- [[Research/2026-08-13 - NBIS NVDA - Nebius Q2 5GW Power Target - news]]: peer 5 GW contracted / $3.0B ARR — orthogonal to CRWV credit binary — conviction unchanged (medium).
- [[Research/2026-08-13 - NVDA NBIS - CoreWeave Q2 104B Backlog - news]]: Q2 beat / $104B backlog / $35–39B capex vs $0.2–0.4B guide lift — execution/pass-through is the priced variable — conviction unchanged (medium).
### 2026-08-15
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: Q2 $2.575B / $104B backlog / 59% adj EBITDA; net loss $626M and opex>revenue is the credit line, not the demand line — HIGH Anthropic/$5B+ evidence-touched not satisfied; LOW/CLOSE credit handles not crossed — conviction unchanged (medium).
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM WC / bank-group concentration can slip neocloud energization even with contracted offtake — mechanism-adjacent to Superposition failure-mode #1, no DDTL trigger fire — conviction unchanged (medium).
- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: DCD Q2 recap — $2.575B rev / $1.51B adj EBITDA / $626M net loss / $9.4B capex; A100-into-2029 residual print; no new credit-trigger fire vs the 08-14 Temple 8 note — conviction unchanged (medium).
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: T3 template frames the DDTL amortization-cliff + 325bp contract-vs-marginal spread; total principal debt ~$35.6B (Jun-30) via DDTL 5.0 + Aug-10 SOFR+550 flagged for ingest — conviction unchanged (medium).

### 2026-08-18
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Baker-book mention only — no CRWV MW / residual-value / backlog print — conviction unchanged (medium, monitoring).
- [[Research/2026-08-15 - CRWV - Stress Test]]: late-cycle GPU-rental + leverage; Q2 backlog does not retire the model — conviction unchanged (medium).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail post-$104B backlog); founder-duration converts MW, leverage is [G-8] not MC. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-26 (/compare)
- Comparison [[Research/2026-08-26 - NBIS CRWV IREN vs Neocloud Complex - Competitive Comparison]]: best coordination proof in the complex (1.5 GW active, +~500 MW in Q2, list +25% vs Nvidia +17%, ~8 pts kept above the layer below) against the worst credit (the $2.6B facility repriced +100–125bp with a 1.35x DSCR maintenance covenant; Jefferies / Citi Buy→Hold; CDS round-trip 452→~855bp [T2]) — conviction unchanged (medium, monitoring): operating leg strengthened, credit leg weakened, net flat.

### 2026-08-27
- Status change: monitoring → active — watchlist coverage-tier review; conviction unchanged (medium). Neoclouds sector note annotation corrected (was mislabeled draft).

### 2026-08-29
- [[Research/2026-08-29 - NVDA NBIS - Denies Pausing AI Compute Partnership - news]]: Same ACP-optics risk as peers (tenant-approval / steering); denial keeps $36B take-or-pay stock live and is not a cancelled offtake — Insight #3 vendor-financing-as-validation still the live flag — conviction unchanged (medium).
- [[Research/2026-08-29 - NBIS CRWV IREN - Neocloud Tape on Nvidia ACP Pause Report - news]]: Early-Friday tape on WSJ pause/shelve; first named ACP partners Sharon AI / Firmus; CRWV $8.5B Meta-backed March loan + $6.3B leftover-capacity deal cited as circular-financing overlay — not a cancelled offtake — conviction unchanged (medium).

### 2026-09-01
- [[Research/2026-08-31 - NBIS CRWV NVDA - SemiAnalysis Neocloud Security ClusterMAX - deep-dive]]: SemiAnalysis ClusterMAX security audit — tenant isolation as a fifth differentiation axis beside power/credit/goodput; ranks not re-issued here — conviction unchanged (medium).

### 2026-09-02
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$48B (~$120/share, ~490M shares)→~$45B. Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20260902-220341)]]
- [[Research/2026-09-02 - NBIS - Nscale 3B IG Debt Package - news]]: Peer funding — Nscale ~$3B IG delayed-draw beside CRWV's large GPU-backed facilities; sector rail is bank debt underwriting HW+offtake — conviction unchanged (medium).

### 2026-09-12
- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]: $5B revenue milestone; GB300 NVL72 6.5× DeepSeek R1 TP4; first Exemplar Cloud on GB200; MLPerf 0.7 Endpoints lead; CoreWeave Interconnect w/ Google — conviction unchanged (operating/Blackwell-attach).

### 2026-09-17
- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]: AICP take-or-pay floors (~$2.35/hr GB300 vs ~$4.50–$4.60 5y market) + LPS/lease reassignment as Nvidia credit anchors for non-IG Neoclouds — financing-stack update, not a MW/DDTL print — conviction unchanged.
- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]: NVL72 tokens/$ dominance vs TPU on InferenceX supports neocloud utilization economics if customers buy interactive tokens — conviction unchanged.
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]: ORCL/DoD Fluidstack credit colour + continuous bottleneck-prone supply chain around hyperscaler peer OCI — conviction unchanged.
- [[Research/2026-09-14 - NVDA CRWV NBIS - Viks AI Buildout Will Continue - news]]: Frontier-pacing safety talk ≠ medium-term neocloud/GPU demand cut — conviction unchanged.
- [[Research/2026-09-17 - NVDA NBIS - MLPerf Vera Rubin First Peer Review - news]]: Soft adjacency — peer-reviewed Rubin numbers support neocloud rack-scale sell-through narrative — conviction unchanged.
- [[Research/2026-09-17 - NVDA NBIS - CoreWeave Multi-Rack Vera Rubin NVL72 - news]]: Own IR — multi-rack Vera Rubin NVL72 bring-up as operational readiness, not incremental demand print — conviction unchanged.
- [[Research/2026-09-17 - NVDA - NVIDIA DSX MaxLPS Tokens Per MW - news]]: Soft adjacency — DSX MaxLPS tokens/MW colour for power-constrained GPU-cloud fleets — conviction unchanged.
- [[Research/2026-09-17 - NBIS - BofA FMS Crowded Semis AI Credit Fear - news]]: Cross-thesis — BofA FMS/Slok AI-infra credit fear hits credit-bet twin first (DDTL/GPU-collateral sleeve) — conviction unchanged.

### 2026-09-25
- [[Research/2026-09-25 - NBIS NVDA - Cape Fear CoreWeave Second Contract Credit - deep-dive]]: Cape Fear — second-contract credit thesis: six-year dep, no salvage, hour-of-compute reprice band — direct CRWV credit-mechanics deep-dive — conviction unchanged (medium).

### 2026-09-26
- [[Research/2026-09-23 - NBIS NVDA SPCX - SemiAnalysis ClusterMAX 3.0 GPU Cloud Rating - deep-dive]]: SemiAnalysis ClusterMAX 3.0 — CoreWeave remains technical Platinum measuring stick but strategically worse vs Nebius on locked long-term bare-metal rates missing upward spot/managed price trend — business-vs-cluster split — conviction unchanged (medium).
- [[Research/2026-09-23 - TSM CRWV NVDA - Semi Doped Daily Update September 23 - news]]: Semi Doped 23 Sep — CoreWeave closed $4.2B convertible as AI-infra debt-market stress/access print (lede only; no coupon/premium/use-of-proceeds) — conviction unchanged (medium).

### 2026-09-30
- [[Research/2026-09-30 - NBIS - Meta Enterprise Platform Neocloud Bet - news]]: Tech-Insider — Meta Enterprise Platform (Agents/APIs) + Meta Compute resale atop $130–145B 2026 capex reframes Meta as supplier/compute competitor vs pure offtake — conviction unchanged (medium).

### 2026-10-01
- [[Research/2026-10-01 - NVDA NBIS - CoreWeave Vera Rubin Cognition Production - news]]: DCD/Business Wire — Vera Rubin NVL72 commercial + Cognition first production customer (up to 4.8× SWE-2 vs GB200); capability/ramp print, no rack/$ disclosure — conviction unchanged (medium).

### 2026-10-02
- [[Research/2026-09-30 - NVDA NBIS - BEP DevDay Cheaper AI Faster Agents - deep-dive]]: BEP DevDay — OpenAI ~$70B ARR pace + agent/token expansion as peer utilisation colour; counterparty concentration relevance without disclosed Sol/Astra accelerator mix — conviction unchanged.
- [[Research/2026-10-02 - NBIS - AIB Data Centers 50MW SE-US Lease - news]]: Nebius leases 50MW ESA-ready SE-US halls via AIB — peer residual on near-term powered capacity vs CoreWeave owned-campus path — conviction unchanged (medium).
- [[Research/2026-10-02 - NBIS - GPU Cloud Sept 2026 Rates Glut Falsified - deep-dive]]: DataStorage Sept 2026 — CRWV Q2 ~$104B backlog / ~1.5GW active power vs interest-expense drag; sector rates still rising — conviction unchanged (medium).

### 2026-10-04
- [[Research/2026-10-02 - SPCX NBIS NVDA - TrendForce Data Center Tracker Google AWS GW - news]]: TrendForce DC Tracker — hyperscaler GW velocity/delay colour; adjacent neocloud execution frame not rewritten — conviction unchanged.
- [[Research/2026-10-04 - NBIS - Lambda 1B GPU Term Loan IG - news]]: Soft peer — Lambda $1B publicly rated amortizing GPU term loan to insurers vs GPU-resale private-credit rail; financing-structure competitive colour only — conviction unchanged (medium).

### 2026-10-06
- [[Research/2026-10-06 - NBIS - Inferize Acquisition Token Factory Cold Start - news]]: Nebius's last three tuck-ins sit inside the production serving runtime while CoreWeave's (W&B, OpenPipe, Marimo, Monolith) sit in the training/dev lifecycle — supports Insight #5 (W&B attach) and the 2026-08-31 serving-vs-training orthogonality hypothesis; the Zacks "same template" framing misses this — conviction unchanged (medium).
- [[Research/2026-10-06 - NVDA NBIS - Cognition Vera Rubin 4.8x GB200 V100 Useful Life - news]]: a V100 fleet still earning ~a decade after Volta (Buck) is the most direct support yet that Q#6 5–6yr depreciation is conservative rather than aggressive, but there is no rate, margin, rack price, count or power data; Cognition as first production Rubin customer on "hundreds" of GPUs is early access, not volume — not held, no action — conviction unchanged (medium).

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: Vera Rubin NVL72 deployment colour (liquid-cooled switching, 1.64 Pb/s per rack) — execution, not a financing or contract print — conviction unchanged (medium).
- [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]]: validates the CRWV GPU-collateral template as the sector default (SPCX now borrows the same way) — more comparable paper competing for the same private-credit lenders; no DDTL/rating trigger touched — conviction unchanged (medium).
- [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]]: the lender field read (neocloud-tenant deals need more structure, reserves, covenants) is the cost-of-capital channel behind the LOW leg "DDTL … negative outlook revision" — context only, no agency action printed — conviction unchanged (medium).

### 2026-10-10
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]]: geographic expansion (India 240 MW AdaniConneX) = first intl region outside NA/Europe; siting colour alongside SF DC moratorium / Firmus Australia abandon in same roundup — no CSA/utilization trigger — conviction unchanged (medium).

### 2026-10-13
- [[Research/2026-10-12 - NVDA - BEP Vera CPU Agentic Execution Economics - deep-dive]]: BEP Vera agentic-CPU economics — soft neocloud execution-fleet adjacency; no CRWV contract delta — conviction unchanged (medium).

### 2026-10-16
- [[Research/2026-10-16 - NBIS CRWV - CoreWeave Bonds Turn Distressed Neocloud Cost of Capital - news]]: 2032s ~15% yield / ~77c, 5Y CDS >1,000bp, equity −17% intraday; Insight #2 (credit leads equity) printing in the unsecured layer; no covenant/rating event → LOW/CLOSE unfired; Risk #9 added — conviction unchanged (medium).
- [[Research/2026-10-16 - NBIS - BNP Paribas Upgrade Scarce Compute Repricing 22B ARR - analyst-report]]: BNP still prefers CRWV over NBIS on one year (24 Sep), the relative call the credit tape is now marking against; context only — conviction unchanged (medium).

### 2026-10-17
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: bonds >15%, shares ~−15%, Luria 'destroying value at every turn' at 9%-to-earn-5%, co-founder sales, Gartner >$3.5T write-down risk — repeats the 16 Oct credit read; Anthropic's $16.8B quarter does not touch HIGH leg 3 (needs a $5B+ contract); covenant/dilution CLOSE legs untouched — conviction unchanged (medium).
- [[Research/2026-10-17 - NBIS - SMM China H100 Five-Year Closed Lease 82k Yuan H200 Near-Spot 127k - news]]: SMM China H100 5-yr closed ¥82k + H200 ~¥127k near-spot — peer China scarcity-rent colour (not CRWV CSA/util); conviction unchanged (medium).
- [[Research/2026-10-17 - NBIS SPCX - Datacenter Buildout Forecast Census Jefferies Aterio - news]]: Census DC construction +64.5% YoY — sector MW/siting demand floor; no CRWV contract delta; conviction unchanged (medium).

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: CDS record >60% implied default, ~15% lender cost, insurance-pool raise; Huang's 'no backstop needed' sits on the existing $6.3B Nvidia commitment (Sep 2025–Apr 2032) — market pricing, not a Moody's/DBRS action (LOW agency leg untouched); raise form unknown, so CLOSE >15% dilution leg unresolved — conviction unchanged (medium).
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]]: ~15% 2032 unsecured yield vs ~6% IG need, ~6.3x 2026E gross leverage, top-two 65% of Q1 revenue → Risk 9 sub-bullet; LOW agency leg (Moody's/DBRS) and CLOSE legs (>15% dilution, <40% EBITDA margin) untouched; debt figure conflicts with Risk 9's ~$50B, flagged for reconcile — conviction unchanged (medium).
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]: Anthropic 10%+ first-loss chip debt (8.5% in June) sets the AI-credit floor CoreWeave's unsecured paper trades above — weak match, read-across only — conviction unchanged (medium).

### 2026-10-20
- [[Research/2026-10-18 - NBIS NVDA CRWV - Microsoft Cancels Nscale Loughton on UK Grid Delay IPO Risk - news]]: weak match — Microsoft re-placing Loughton's 50–90 MW would favour operators with live power (CRWV, NBIS, IREN), source names no destination; SiliconANGLE files CRWV's >25% weekly fall with Firmus and Oracle NM as neocloud-financing stress — conviction unchanged (medium).
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]]: AWS pitches Trainium to start-ups against CoreWeave by name (native PyTorch backend) → start-up demand-mix watch item; port cost still high (~22K upstream tests skipped) — conviction unchanged (medium).

### 2026-10-21
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]]: same 2028 shell-surplus read as NBIS: powered-shell scarcity depreciates from 2028 and cost of capital becomes the variable — conviction unchanged (medium).
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: second-hand reports of violent neocloud convert trading (no issuer named) line up with the ~15% 2032s / CDS credit cluster — sentiment, not an event — conviction unchanged (medium).
- [[Research/2026-10-20 - NBIS NVDA - Nscale Anthropic in Talks for Second 45B Monarch Rubin Cloud Deal - news]]: peer read: Anthropic doubling down on Nvidia neocloud capacity (Nscale) despite CRWV −28% in a month → demand intact, cost of capital is the variable — conviction unchanged.
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]]: S-1 take-or-pay of ~1x revenue run-rate per year for up to a decade is the counterparty-credit leg for neocloud offtake — conviction unchanged.

### 2026-10-22
- [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]]: peer read: Nebius says pricing rising while neocloud credit (CRWV bonds ~15%) is under pressure — conviction unchanged.

### 2026-10-23
- [[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]]: peer read: Nebius borrows secured at SOFR +275–350 while CRWV unsecured paper trades ~15% and CRWV short interest is 23.7% of float — widens the visible cost-of-capital gap (secured vs unsecured, not like-for-like); no Moody's/DBRS action or DDTL event, so LOW/CLOSE credit legs untouched — conviction unchanged.
- [[Research/2026-10-22 - NBIS NVDA CRWV - Jensen Huang Neocloud Demand Off the Charts but Capital Is Scarce - news]]: weak match — Huang's 'scarcity of capital' framing names CRWV's debt load as the sector worry; demand side supported, no contract or rating data — conviction unchanged.

### 2026-10-24
- [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]]: IFR: CRWV rout is freezing DC financing market-wide (5 IPOs pulled, DC bond ~90, bank pullback) and frames an Nvidia guarantee as the last non-DDTL route; ⚡ CLOSE dilution leg logic (equity as funding-of-last-resort) gains weight — flag only — conviction unchanged (medium).
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: weak match — 22 Oct risk-off/Fed-hike pricing widens cost of capital for the most levered neocloud — conviction unchanged.
- [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]: Bernstein $76B gap vs Goldman $23B hinges on ~$15.7B prepay; HSBC Reduce at 8.9% ROIC; ⚡ CLOSE 'DDTL covenant breach' now dated — first 1.35x DSCR test on DDTL 5.0 ~30 Nov; CLOSE dilution leg in play (Goldman 'cash options' assume 35M-share sale at $64) — flag only, Catalyst row added — conviction unchanged.
- [[Research/2026-10-24 - SPCX - Memphis City Council Rejects 18-Month Data Center Pause - news]]: weak match — Memphis moratorium failed on a tie; local DC opposition not one-way — conviction unchanged.

### 2026-10-25
- [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia AI Guarantees 108.5B Gross Exposure SB Energy OpenAI Backstop - news]]: Nvidia's $6.3B unsold-capacity backstop to Apr 2032 is now quantified within a $108.5B contingent stack — supports CRWV utilisation floor but ties CRWV credit to Nvidia's balance sheet — conviction unchanged.
- [[Research/2026-10-23 - NBIS NVDA ORCL CRWV - TikTok US Hunts 4GW Compute Capacity Oracle Stays Primary - news]]: TikTok 4 GW search is potential overflow demand, Oracle primary — conviction unchanged.

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: Unsecured neocloud paper ~15% (12% coupon at 95c) and 'financing very difficult without offtake' reprice the refinancing stack — consistent with Bear Case — conviction unchanged (medium).
- [[Research/2026-10-25 - NBIS BE - Bloom First Fuel-Cell Power Block Ready at Nebius Vineland 300MW Microsoft Campus - news]]: weak match — Vineland's on-site power contrasts with grid-dependent builds; no CRWV term — conviction unchanged.
- [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]]: Cross-thesis signal: H200 +~160% / A100 above January YTD contradicts the Insight #2 / Bear #1 / Bear #4 premise 'H100/H200 spot already −50–70%' as a 2026 input (may be historically true peak-to-trough) → review §Key Non-consensus Insights #2 and §Bear Case; flagged, not rewritten — conviction unchanged.

### 2026-10-27
- [[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]] + [[Research/2026-10-26 - NBIS CRWV SPCX NVDA - Nebius CEO Admits Neocloud Financing Has Tightened Says Company Has Enough to Build Its Gigawatt - news]]: Musk/Volozh both describe the asset-backed channel shut for AI-only issuers → supports Bear framing and Risk #9; NBIS/CRWV converge on the 2027 refinancing — conviction unchanged (medium).
- [[Research/2026-10-25 - NBIS NVDA CRWV - H100 Rental Prices Spiking Even as Wall Street Worries About an AI Bubble - news]]: CDS ~1,200bp while H100 rents +44% → extends Risk #9 and Insight #2 (credit leads equity); asset scarcity ≠ issuer solvency — conviction unchanged (medium).

### 2026-10-28
- [[Research/2026-10-28 - NBIS CRWV SPCX - Nebius Raises 250M Euros for Bethune Lille Data Centre First 60MW in December Stock Up 11pct - news]]: weak match — 27 Oct move attributed to an Anthropic-filing lift across CRWV / IREN / NBIS; the twins still trade on one factor — conviction unchanged.

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: Austin cites CRWV's 2023 $2.3B H100 facility (Magnetar/Blackstone) as the GPU-debt precedent now normalised by pensions/insurers; global AI backbone with ME/APAC PoPs in Q4 2026 — Microsoft renewal / Hopper re-rent / GM triggers untouched — conviction unchanged (medium).
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]]: Microsoft publicly names GPU-as-a-service delivery slippage as the cause of its Q1 capex shortfall (provider unnamed) — supports the execution half of the sector bear; no trigger — conviction unchanged.

### 2026-11-01
- Cross-thesis signal via [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]]: 'neocloud capital access is generic/sector-wide' assumption contradicted — lenders now want a strong third balance sheet (vendor RVG) behind construction debt; CRWV's backstop status vs Nscale's sets its marginal funding cost. Review §Risks/§Bear Case. Conviction unchanged.

### 2026-11-02
- [[Research/2026-10-31 - NBIS CRWV ORCL NVDA - Satya Nadella Bashes Neoclouds Renting AI Capacity Not a Business - news]]: Risk #10 added — top-3 36/26/10%, debt $29.8B, Nadella 'not a business' + Microsoft pricing patience. Trigger touch (flag only): LOW 'Microsoft renewal cut >15%' touched in tone, no renewal data — conviction unchanged (medium).
- [[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]]: Microsoft/Alphabet blame late third-party capacity (providers unnamed); CRWV sold off on the disclosure — supports Risk #10; no trigger — conviction unchanged (medium).
- [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]]: on-balance-sheet recourse debt ($31.4B + $3.7B non-recourse [est.]) vs hyperscaler SPV/RVG structures; ~1,000bp CDS ≈ 63% implied 5-yr default; debt-figure definitions conflict with #9, flagged — conviction unchanged (medium).

### 2026-11-03
- [[Research/2026-11-02 - NBIS NVDA SPCX CRWV - H100 Rental Prices Showing Signs of a Decline 19pct Below October Average - news]]: Insight #2 / Risks (second-cycle re-rent) — TechFlow names the mechanism (Blackwell ramp, 2023–24 lease expiries, second-hand Hopper supply) that hits CoreWeave's earliest Hopper contracts; CoreWeave's $6.16 on-demand H100 list is ~1.9× the specialist median [est.], but like-for-like prices rose, so no repricing print yet. HIGH leg 2 (Hopper re-rent >70%) untouched; watch the 11 Nov print — conviction unchanged (medium).
- [[Research/2026-11-02 - NBIS ORCL NVDA SPCX CRWV - Oracle Files to Sell 20 Billion in New Stock Bonds to Finance AI Buildout - news]]: Insight #2 ('credit leads equity') supported at investment grade — Oracle CDS 292bp ('high-end junk' equivalent) repriced ahead of the equity, which fell 8.8% on a pre-announced raise; ~7.3% IG floor vs CoreWeave ~15%. No DDTL/rating/covenant event — conviction unchanged (medium).

### 2026-11-04
- [[Research/2026-11-01 - NBIS SPCX NVDA - SemiAnalysis Datacenter Backlash Goes Bipartisan Midterms 2028 Buildout - deep-dive]]: 2028 grid-cost allocation, deposits and lost sales-tax exemptions fall harder on neoclouds than hyperscalers (interviewees); Pennsylvania's non-AWS 2028 adds are neocloud/crypto conversions under GRID — sector-level cost risk, no CRWV site named — conviction unchanged (medium).

### 2026-11-07
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: MS–Nscale Texas option decline continues neocloud financing-split thread (peer datapoint) — no CRWV-specific trigger — conviction unchanged.
- [[Research/2026-11-07 - NBIS - CoreWeave Bond Yield Tops 16pct AI Credit Stress - news]]: Own-name bond yield >16% with $67B AI bond wave still printing — credit card re-priced not shut; refinancing/cost-of-debt pressure — conviction unchanged (medium).
- [[Research/2026-11-07 - NBIS - Microsoft Design Change Delays IREN Texas 4B ARR - news]]: Peer IREN MS redesign delay — offtaker oversight pattern (design change post-handover) + selective capital markets; no CRWV contract named — conviction unchanged (medium).

### 2026-11-08
- [[Research/2026-11-08 - NBIS - IREN 90pct GPU Capex Prepayment vs Microsoft Filing - deep-dive]]: IREN 90% GPU-capex headline is not comparable to Microsoft 20%-of-value or NBIS 50–60% of capex until they share a denominator — prepay-as-differentiator vs CRWV DDTL is about quality/base, not a CRWV contract print — conviction unchanged (medium).
- [[Research/2026-11-08 - SPCX - Musk Says Government Work Under 10pct of Revenue - news]]: SpaceX mix shift toward cancellable Anthropic GPU rentals (reported 34.5% of revenue; 90-day notice from early 2027) — peer capital-recovery / cancellable-paper colour; no CRWV CSA named — conviction unchanged (medium).
- [[Research/2026-11-08 - NBIS NVDA - IREN Recontracts H100s at Double Original Price - news]]: Peer IREN Hopper recontract at 2× its own prior Prince George rate challenges the sector-wide "GPU layer melts" / second-cycle compression assumption; CRWV HIGH (own Hopper re-rent >70%) not fired — conviction unchanged (medium).

### 2026-11-09
- [[Research/2026-11-08 - NBIS SPCX CRWV - US Voters Favor Data Center Restrictions in 40 of 41 Local Ballot Measures - news]]: Sector-beta proxy for the post-election ballot selling; no company-specific evidence — context only — conviction unchanged (medium).
- [[Research/2026-11-07 - NBIS 000660 SPCX NVDA - AI Daily Roundup Lenders Price AI Risk GPU-Backed Debt - news]]: Credit stress confirmed across 2031/2032 instruments (2031 at 16.33% vs Meta 5.85%); 4.2 GW contracted / ~2.7 GW inactive sharpens the energisation-vs-backlog gap — conviction unchanged (medium).

### 2026-11-10
- [[Research/2026-11-09 - NBIS CRWV - Norway Halts Grid Connection Applications for New Data Centers - news]]: Exposure turns on whether Norwegian capacity is already grid-approved (undisclosed); unapproved expansion waits ≤Aug 2027 then faces critical-workload licensing — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-11-09 - NBIS SPCX - Riot Platforms Signs 910MW Agreement with Unnamed Frontier AI Lab - news]]: HIGH-leg assumption "Anthropic or xAI signs an additional $5B+ contract" contradicted at the margin — Anthropic is buying GW-scale powered land and owning compute rather than renting GPU cloud. Review §Risks/§Bear Case.

### 2026-11-11
- [[Research/2026-11-11 - NBIS CRWV NVDA - Anthropic 34p9B Lambda Computing Deal Now Open to Termination - news]]: A Microsoft-cohort neocloud's $34.9B lab tranche became terminable on a missed real-estate milestone — validates Bear Case conversion/counterparty risk by analogy; no CoreWeave contract named; HIGH leg (Anthropic/xAI +$5B) not touched — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]]: Backlog-conversion leg supported and near-term liquidity answered via prepayments; credit still prices high default risk (bonds >16%); Microsoft renewal and GM not given, so no HIGH/LOW/CLOSE leg scored — primary Q3 ingest needed — conviction unchanged (medium).
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]]: Direction-only support for the → LOW credit-outlook path (DDTL/Moody's-DBRS); no data, no clause fires — conviction unchanged (medium).
- [[Research/2026-11-12 - GLD CCJ - TSCSW Are Commodities The Buy Of The Decade - deep-dive]]: Supports Insight #2 (DDTL collateral = bull-cycle pattern) via unsecured paper priced distressed-adjacent while DDTL stays IG; TIKR debt figures not written pending Q3 reconciliation — conviction unchanged (medium).
- [[Research/2026-11-10 - NBIS NVDA CRWV - CoreWeave Q3 Beat Raise 1p1B Quarterly Interest Bill Debt 47B - earnings]]: Beat-and-raise vs debt +$11.8B on revenue +$1.1B, Q4 interest ≈1.4x adj. op income. ⚡ Trigger touch (flag only): HIGH ‘Hopper re-rent >70% of original’ leaning MET (Hopper/Ampere +30–50% vs Q2, $3B+ re-contract prepay) but UNCONFIRMED — no rate-vs-original ratio; LOW ‘DDTL negative outlook’ contra (high-IG indications); CLOSE legs not fired — conviction unchanged (medium).
- [[Research/2026-11-11 - NBIS CRWV - CoreWeave Turns to Customer Prepayments Shorter Contracts to Fund AI Growth - news]]: Insight #2 (DDTL collateral/amortisation cliff) partially answered — contract-specific DDTL + prepay cut GPU-resale reliance, but lender tenor preference limits how much short-term capacity can be financed — conviction unchanged (medium).

### 2026-11-13
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]]: A weaker 'Jensen put' raises funding risk for backstopped neoclouds (IG-priced debt without IG ratings); existing contracts unaffected; CRWV not named — headwind on funding legs (risk direction only), conviction unchanged (medium).
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]]: CoreWeave named as the operator most tied to Nvidia's priorities; supports Insight #3 (vendor financing dressed as validation) and adds a new path to the DDTL-outlook LOW clause (Nvidia pulls back → wider spreads); no clause touched — headwind, conviction unchanged (medium).
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]: Peer read: neocloud capex is stepping up again and the funding leans on customer prepay/ABF; Nebius' light guide on power timing is the same delivery risk CoreWeave carries — two-sided, conviction unchanged (medium).
- [[Research/2026-11-12 - NBIS - Nebius Signs 12bn Q3 Deals Prepayments Cover 100pct of Capex Microsoft Vineland Delay - news]]: Prepay-funded build is the sector shift CoreWeave also moved to (11 Nov note); Microsoft's tighter oversight of neocloud projects is a counterparty-concentration read across — headwind (counterparty), conviction unchanged (medium).

### 2026-11-14
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]]: Named directly as the main Nvidia-backstopped intermediary; the WSJ account of Kress questioning deal selection, guarantee valuation and ROI makes slower new backstops more likely under the interim CEO — adds to the DDTL-outlook LOW path as risk direction only, no clause fired — headwind, conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-11-12 - NBIS IREN CRWV - Nebius Tests the Neocloud Playbook with 40 Billion in Planned Spending - news]]: Microsoft's missed-date termination right on Nebius's Vineland contract shows a structure CRWV's ~67% Microsoft book may also carry; on a levered balance sheet a delivery-triggered termination is a credit event. CRWV terms not disclosed; read-across only. Review §Risks — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-11-12 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Rise With H200 Up Nearly 49pct in a Month - news]]: Insight #2's DDTL-collateral premise (rental rates 'fallen 50–70% from peaks') contradicted by transaction-based Ornn marks rising across H100/H200/B200/A100 (H200 ~$7.75, +~49% m/m [1×]); helps near-term collateral coverage, does not settle 2027–28 re-rent risk. Review §Key Non-consensus Insights #2 — conviction unchanged (medium).
- [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]]: Comparison peer only: ~5.7% GAAP EBIT margin at ~4× NBIS revenue, adj. NI positive only H1 2028 vs NBIS pre-tax breakeven Q4 2027 [1×: MVC] — low signal, conviction unchanged (medium).

### 2026-11-15
- [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]]: Secured contract-backed borrowing at ~half the unsecured yield shows lenders separating Meta receivables from CRWV corporate risk; supports the funding read near term but concentrates cost of capital on counterparty ratings (new Risk #11); contradicts the Insight #2 framing that DDTL-style collateral is only bull-cycle pattern recognition (surfaced, not rewritten); no trigger touched (no rating action, HIGH leg 3 not addressed) — mixed, conviction unchanged (medium).

### 2026-11-16
- [[Research/2026-11-16 - NVDA NBIS CRWV - Irrational Analysis Market Memo Guillotines and Gigawatts - deep-dive]]: Same 2028 political power read as NBIS plus vendor-financed demand listed as a red flag; nothing CRWV-specific, no trigger touched — low signal, conviction unchanged (medium).
- [[Research/2026-11-14 - NBIS - Economiyaki Calculating Nebius Funding Gap Who Pays for 45B of 2027 Capex - deep-dive]]: NBIS's 2027 plan leans on contract-and-GPU-secured ABF (~$10–21B implied), narrowing the funding-structure gap between the two pure-plays; no CRWV trigger touched — low signal, conviction unchanged (medium).
- [[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]]: DDTL V hedge deadline (16 Nov, 30-day cure) and H100 marks below filed 2y contracts added to Risk #3; CLOSE covenant clause not engaged, HIGH Hopper re-rent leg touched adversely as context — headwind, conviction unchanged (medium).

### 2026-11-17
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]: Nvidia financing pullback and tighter private credit add funding-model pressure; Risks bullet added — unchanged.
- [[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]]: Interest ~4× operating income and Nvidia-backstop dependence confirm the credit-bet framing; Risks bullet — weakened (mild), conviction unchanged (medium).

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: Sole multi-rack Vera Rubin MLPerf submission is a technical credibility point; SemiAnalysis financing driver is a caution for less-backed neoclouds but does not touch the Microsoft-renewal triggers — unchanged.

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: Kress calls Nvidia neocloud support 'disciplined and selective' and is 'rigorously evaluating' guarantees — mild negative for the vendor-financing backstop — headwind, conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]]: assumption that Nvidia's balance sheet backstops CoreWeave's build contradicted at the margin by NVDA's conditional-guarantee disclosure — Risks bullet. Review §Risks/§Bear Case. Vera CPU adoption is a demand positive — mixed, conviction unchanged (medium).

### 2026-11-20
- Cross-thesis signal via [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: assumption that frontier-lab contracted backlog is low-risk contradicted at the margin by Anthropic's own risk factor (providers' third-party chip financing; capacity 'may be delayed, repriced, reduced, or not delivered'), most relevant to debt-funded operators; offset by Anthropic's $107.3B raise. HIGH leg 3 (Anthropic/xAI $5B+ contract) not touched. Review §Risks/§Bear Case — headwind, conviction unchanged (medium).
- [[Research/2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news]]: Nvidia says Hopper recontracted at up to 2x original price on multi-year deals, against the Hopper re-rental bear case; touches HIGH leg 2 (Hopper re-rent >70% of original) directionally only — needs a CoreWeave disclosure, not fired — strengthened (mild); conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: SpaceX's IG hell-or-high-water GPU lease priced at ~8.26% (~231bp over HG) gives lenders a public benchmark for GPU residual risk; no Moody's/DBRS action, so the LOW leg is not touched — weakened (mild, cost of capital); conviction unchanged (medium).
- [[Research/2026-11-21 - SPCX NVDA - SpaceX Lands Record 44B Financing to Buy Nvidia Vera Rubin AI Chips - news]]: SpaceX's IG GPU-ABS at ~8.3% is a pricing benchmark for CoreWeave's GPU-backed debt; context only — Related Research only — unchanged.

### 2026-11-22
- [[Research/2026-11-22 - NBIS NVDA CRWV - Nebius Stock Third-Party Construction Delays 27 Billion Build-Out Shares Close Down 16pct at 81 Citi Cuts Target to 215 - news]]: CRWV fell with NBIS and IREN in a no-catalyst neocloud rout; no company-specific facts — Related Research only — unchanged (medium).

### 2026-11-24
- [[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]]: yield ≠ cost of capital (21% unsecured, 7.9% blended) but $846M interest ≈ 4x GAAP EBIT keeps debt the main risk; Ampere/Hopper re-priced +30–50% above original contract rates meets HIGH leg 2 at leg level (HIGH needs all three); Insight #2 challenged at the margin — Risks + Catalysts — mixed; conviction unchanged (medium).
- [[Research/2026-11-23 - NVDA CRWV - Shanaka Who Pays First Nvidia Guarantee Loss Waterfall - deep-dive]]: confirms the $6.3B Nvidia backstop terms and small payments; no trigger touched — Risks mention — unchanged.

### 2026-11-25
- [[Research/2026-11-25 - NBIS NVDA CRWV - CoreWeave Bonds Hit Record Lows Wiping Out the Nvidia-Driven Rally - news]]: credit-bet framing confirmed — the Oct distress (~15% / 77c) has deepened to ~17% / mid-70s and CDS >1,200bp — Risks #9 — weakened (credit); LOW/CLOSE legs unfired; conviction unchanged (medium).

### 2026-11-26
- Cross-thesis signal via [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]] (with [[Research/2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s - news]], same SemiAnalysis desk note, counted once): second-cycle re-rent assumption (~$10bn on ~300k GPUs expiring 2027–28) contradicted at the margin by SpaceX's Blackwell spot cut to contract level and ~$5 H200 re-marketing — the first input that tests the DDTL collateral mechanic; contract price rises (+25% Jul, +10% late Q3) still argue the other way. Review §Risks/§Bear Case. Related Research only — weakened (mild); no trigger fired; conviction unchanged (medium).

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: banks plan to sell a $4.5B loan backed by GPUs for the Meta contract as early as next week, so the asset-backed GPU market is still open; not a rating action, so the DDTL LOW leg is not touched — Related Research only — unchanged; conviction unchanged (medium).

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Goldman (chatter) 0.5–0.75 GW China-tied capacity to re-lease within 90 days (~$17–25B/yr rent [1×: Goldman via Crypto Briefing]) adds spot Blackwell supply as CRWV signs new tenants — challenges rental-price assumptions — conviction unchanged.
- [[Research/2026-11-27 - NVDA - Nvidia B300 Chip Exporters Have to Find New Buyers as US Curbs AI Computing Rentals to China - news]]: China-committed B300 capacity being remarketed into US/W. Europe competes with marginal neocloud contracts; B300 spot −7% in under a month [1×]; clean-book US operators gain relative chip access — weakened (mild, pricing); triggers (MSFT renewal, re-rent >70%, GM <65%) untouched — conviction unchanged (medium).
- [[Research/2026-11-27 - NVDA SPCX CRWV - NVIDIA Rack Shipment Forecasts Raised as Nomura Lifts 2027 NVL72 Target to 75000 - news]]: Nomura names SpaceX as a 2027 anchor (~28% of NVL72 racks [est.]) — more Blackwell/Rubin supply aimed at the rental market; CRWV 2032 bonds 16.9% cited — mixed; conviction unchanged.
- [[Research/2026-11-26 - NVDA DELL SMCI - Nvidia Halts Chip Shipments to Southeast Asia Amid US Export Controls FT - news]]: SEA licence rule — no direct CRWV exposure; compliance-clean US operators relatively advantaged — no delta.

### 2026-11-29
- [[Research/2026-11-29 - SPCX NVDA - Musk Says Google Wants to Rent More SpaceX Compute on Top of 920M-a-Month 110k-GPU Deal - news]]: Split-market claim (small clusters cheaper, large coherent blocks up) reconciles the 26 Nov spot cuts; CRWV mid/small rental exposure sits in the soft tier — weakened (mild, pricing); triggers (MSFT renewal, re-rent >70%, GM <65%) untouched — conviction unchanged (medium).
- [[Research/2026-11-29 - NVDA - Vera Rubin Sweeps MLPerf Training v6.1 Up to 2x GB300 per GPU 97pct Scaling - news]]: Rubin ~1.5x per-GPU step pressures per-unit-work rental pricing; software uplift extends GB300 earning life [est.] — mixed for the depreciation debate; conviction unchanged (medium).

### 2026-11-30
- [[Research/2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news]]: CoreWeave carries the largest Nvidia backstop ($6.3B unsold capacity) and the most to lose as neocloud contingent commitments shrink to $32B — weakened (mild) — conviction unchanged (medium).
- [[Research/2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive]]: H100 indices +29–32% y/y and CoreWeave's Ampere/Hopper fleet re-priced 30–50% above original contracts challenge the 'DDTL collateral broken' bear angle; credit leg intact (2032 notes ~14%, ~300k GPUs rolling off 2027–28) — mixed — conviction unchanged (medium).

### 2026-12-02
- Numbers refresh: 1 metrics updated (1 FMP), 1 material. Market cap ~$21.6B→~$28.4B (+31.4%); 11 custom rows skipped. Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 1 locations in 1 sections (all via refreshed Key Metrics table). Largest: Market Cap reconciled across 1 locations. Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-08
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Training-oversupply argument challenges neocloud utilisation and pricing — flag only — conviction unchanged (medium).
- [[Research/2026-11-30 - NET NBIS CRWD PANW - SemiAnalysis Cybersecurity Monday The COVID Moment Is Here - deep-dive]]: Neocloud security postures 'not meaningfully improved'; ClusterMAX security a harder gate, Fireworks churn shows fast customer flight — challenges the capacity/price/time-to-power contract-win assumption — conviction unchanged (medium).
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: OpenAI struggling to close $20B while guiding $105B revenue and Anthropic delaying pretraining to January — demand-side caution — conviction unchanged (medium).
- [[Research/2026-12-01 - NVDA SPCX CBRS CRWD - BEP All Roads Lead to Nvidia GTC DC - deep-dive]]: Shorter DSX delivery-to-revenue gap would improve capital turns — unverified Nvidia claim — conviction unchanged (medium).
- [[Research/2026-12-02 - NBIS CRWV NVDA 000660 SNDK - Semi Doped Beyond GPU Rental Crusoe Managed Inference MemoryAlloy - video-transcript]]: Resellers renting GPUs 'also need to start building' supports the bear point that a pure GPU lessor is the most exposed layer [inference from Crusoe framing] — conviction unchanged (medium).
- [[Research/2026-12-02 - SPCX NBIS NVDA ORCL META - TrendForce Data Center Tracker 003 AWS Breaks Ground in Indiana 69 GW Left to Build - news]]: Falling permitted-capacity rate supports scarcity of powered sites; one month of data, noisy — conviction unchanged (medium).
- [[Research/2026-12-03 - NVDA - P Equity Highlights Jensen Huangs Senate Hearing - news]]: Tighter Nvidia neocloud oversight and location verification — compliance cost, low signal for a US-listed operator — conviction unchanged (medium).
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: $4.3B IG loan drawing >$8B of orders shows lenders fund GPU debt with a hyperscaler tenant, vs CRWV bonds at record lows 25 Nov — mixed financing signal — conviction unchanged (medium).
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Nscale equity gap and Anthropic cancellation clause; Asian-bank licence-proof friction — challenges funding access — conviction unchanged (medium).
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]]: Named in BI's financing-led cut cohort; the more debt-dependent the builder, the more exposed — challenges — conviction unchanged (medium).
- [[Research/2026-12-08 - CRWV NBIS - CoreWeave Slides After 3B Jane Street Rescue Financing Premium Really Discount - news]]: Jane Street equity at an effective discount, ~18% potential dilution, 3–6 month post-Sep contracts — new Risks bullet; challenges the 'funding gap closed through 2027' read; guidance and +138% backlog the counterweights — conviction unchanged (medium).
- [[Research/2026-12-08 - NBIS CRWV NVDA - Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40pct - news]]: Named in BI's financing-led −40% neocloud cut; Microsoft reassessing neocloud deals — challenges — conviction unchanged (medium).
- [[Research/2026-12-08 - NBIS CRWV - Nebius Auctions GPUs and Asks for Up to Half the Cash Up Front - news]]: 130,000+ GPUs renewing at November rates make CRWV the direct test of short-term pricing after the first B300/GB300 monthly decline (−10%) — challenges — conviction unchanged (medium).
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]]: TrendForce groups CRWV with NBIS as funded, able to hold 2027 capex flat — supportive relative read — conviction unchanged (medium).
- [[Research/2026-12-08 - NBIS META - Nebius Expects 17-20B Customer Prepayments to Fund 2027 Buildout - news]]: Nebius SOFR+250 vs CRWV SOFR+450 confirms the funding-cost gap on management numbers — relative negative — conviction unchanged (medium).

### 2026-12-09
- Q3 results: backlog $132.5bn, delivery conditional; gross-margin LOW leg not met on the stated basis — unchanged; renewal economics remain unverified.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: vintage repricing and seventh-year contracts are evidence toward Open Questions 1 and 6 and evidence-touch the HIGH re-rent leg (>70% of original rate) without a disclosed re-rent ratio, so it does not fire; equity still raised well below April's strategic price — conviction unchanged.
- [[Research/2026-12-09 - NBIS CRWV - Crusoe Cloud GPU Price Increase - news]]: peer Hopper list +15–26% (and SemiAnalysis's H100 1-yr contract index ~+70% y/y [1×]) challenges Insight #2's '50–70% spot decline' premise — flagged for reconcile; Trigger touch on HIGH conjunct #2 (Hopper re-rent >70%), directional, not satisfied — conviction unchanged (medium).
- [[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]]: BI's ~−41% 2027–30 neocloud capex cut citing financing first — sector build-pace negative, corroborates the 8 Dec BI note — conviction unchanged.

### 2026-12-11
- [[Research/2026-12-10 - NBIS ANT - Nscale and Anyscale End Acquisition Talks Construction Paused at Anthropic Monarch Campus - news]]: Nscale's Monarch pause and Nvidia's unfinalised guarantee read to CRWV's credit leg (debt-funded build into tightening private credit); −3.1% in sympathy — directional only — conviction unchanged.
- [[Research/2026-12-10 - NBIS META CRWV - Meta Deal Up to 27 Billion Over 5 Years Bigger Than Microsoft - news]]: the ~18% 2031 bond yield cited against Nebius borrowing on Meta's IG backstop widens the funding-cost asymmetry behind the credit-bet framing — no new CRWV data — conviction unchanged.

### 2026-12-12
- [[Research/2026-12-11 - NBIS ANT - Nscale Weighs Selling Monarch Campus Holding Anthropic Contract - news]]: Nscale's financing stress and Musk's 'not investment grade' remark put CRWV in the same funding-access basket (−3% premarket) — peer read-across only — conviction unchanged.
- [[Research/2026-12-10 - NBIS NVDA - Nvidia Scandal Reshaping Chipmakers Business Model - news]]: Nvidia rental model for 'regional' clouds; WIRED indicates no change for US businesses, so lower direct exposure than NBIS, but Nvidia-anchored rental pricing narrows differentiation — conviction unchanged.
- [[Research/2026-12-11 - NBIS AVGO - Broadcom Kawwas Neocloud Deals Not Interested Unless 1 of the 5 - news]]: Cross-thesis: Kawwas's shrinking top-5 neocloud slice challenges the broadening-demand assumption for uncontracted capacity (CRWV −5% to $41.87) — conviction unchanged.
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]]: Nvidia's neocloud-financing warning and BI's capex cut cited as the main risk to Marvell's optics run rate — context only — conviction unchanged.
### 2026-12-15
- [[Research/2026-12-14 - NBIS ANT CRWV - CoreWeave Exits the Nasdaq-100 After Six Months as Anthropic Fast-Tracks In Nebius Keeps Its Seat - news]]: Deleted from the Nasdaq-100 after six months on annual rank; >$130B backlog has not stopped a ~$65B market-value fall — confirms the financing-cost/dilution bear frame; forced selling partly pre-positioned — conviction unchanged.
- [[Research/2026-12-14 - NBIS ANT NVDA - Nscale Seeks Nvidia Guarantee to Rescue 45B Anthropic Site - news]]: Nscale's hunt for a Nvidia guarantee shows non-IG neocloud builds now need vendor credit support, while backlog stays terminable on delivery/uptime — validates the financing-cost read — conviction unchanged.

### 2026-12-21
- [[Research/2026-12-21 - NBIS - CLT1 Permits Cleared and Cloudflare Tie-Up - News]]: CoreWeave's completed $4.3B investment-grade financing line is cited as easing AI-cloud funding concerns — sector funding sentiment only, no operating data — augmented target — conviction unchanged.
- [[Research/2026-12-24 - CRWV NBIS NVDA - Nvidia Halts Its Pledge to Buy CoreWeave Unsold Capacity - news]]: Nvidia halted CoreWeave's unsold-capacity backstop and refused extra long-term financing [1×: NYT via theinference.org] ahead of ~$11B 2027 maturities (Q3 interest $846M vs $207M op inc) — updated Risks bullet; no LOW/CLOSE leg fired (no rating/covenant event) — conviction unchanged (medium).
- [[Research/2026-12-24 - NVDA NBIS CRWV - Nvidia Plan to Own and Rent AI Systems Where End Use Is in Doubt - news]]: Huang narrowed rent-not-sell to 'wherever there are questions' on end use [1×: Invezz]; CRWV scope undisclosed — new Risks bullet — conviction unchanged (medium).

### 2026-12-27
- [[Research/2026-12-27 - NBIS NVDA CRWV - SoftBank Pauses SB Energy IPO and Tests the 500 Billion Ohio Campus - news]]: sector financing stress at a peer project; no CoreWeave datapoint — conviction unchanged.
- [[Research/2026-12-27 - NBIS CRWV NVDA - CoreWeave Says 2027 Demand Is 10x Spare Supply as B200 Offtake Falls to 4.17 - news]]: demand claim repeats the Q3 call; short-tenor B200 price is weaker, so financing and delivery remain the tests — conviction unchanged.
- [[Research/2026-12-27 - NBIS NVDA CRWV - Export Curbs Leave Used Nvidia Servers Unsold and Test GPU Collateral - news]]: GPU-collateral value is untested at fleet scale; no price fall reported — conviction unchanged.

### 2026-12-30
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]]: §Bear Case: late-December B200 and H100 spot rents are below reported loan-underwriting assumptions [1×: ilyadushin.substack.com, citing Ornn]. — conviction weakened: debt-funded capacity is exposed to lower re-rent rates (medium).
- [[Research/2026-12-30 - NBIS - LTN Compute and Zettabyte Launch B300 and Self-Service GPU Clouds - news]]: §Bull Case: regional industrial groups and self-service providers continue adding GPU supply, limiting the rent support from lower neocloud capex. — conviction weakened: supply constraint is less protective than assumed (medium).
- Cross-thesis signal via [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]]: "CoreWeave is structurally the best-positioned GPU operator in a market that is supply-constrained through at least 2027" contradicted by NBIS evidence — late-December closed spot rates for Blackwell and Hopper fell sharply, and B200 and H100 are below reported loan-underwriting assumptions. Review §Risks/§Bear Case.

### 2026-12-31
- Numbers refresh: 1 metrics updated (1 FMP), 0 material. Largest Δ: Market Cap ~$29.4B→~$32.0B (+9.0%). Snapshot: [[_Archive/Snapshots/CRWV - CoreWeave (pre-numbers 20261231-013433)]]
- [[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]]: §Bull Case, §Bear Case: AWS reserved rate supports pricing for assured capacity, while spot rates remain below GPU-loan underwriting assumptions. — conviction unchanged: CoreWeave renewal rates not reported (medium).
