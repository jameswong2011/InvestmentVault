---
date: 2026-11-29
tags: [research, advanced-packaging, cowos, custom-silicon, NVDA, TSM, MRVL, AVGO]
sector: ABF Substrates & Advanced Packaging Supply Chain
ticker: TSM
source: 'https://www.knews.com.tw/news/53DD21EA304DBD951C66F7E185BF3A15'
source_type: news
propagated_to: ['TSM', 'NVDA', 'AVGO', 'MRVL', '2454', 'INTC', 'AMD']
---

<!-- vault_filename: 2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news.md -->

# DIGITIMES 2027 CoWoS Forecast: 2.165M Wafers of TSMC Demand, 85.8% of High-End AI Accelerators on TSMC Packaging, Broadcom + MediaTek at 393k Wafers

## Thesis Delta

Consensus treats 2027 CoWoS as an Nvidia-allocated resource with ASICs as a rounding error, and treats the custom-silicon threat to Nvidia as a 2028 question. DIGITIMES (report published 19 Nov 2026, relayed in Taiwan press 26–28 Nov) implies the contest for packaging is already a 2027 fact: Broadcom and MediaTek's combined TPU-driven CoWoS demand of ~393k wafers is about the same size as Nvidia's *incremental* 2027 demand (~400k), not its total. Nvidia still grows its absolute wafer count. What changes is who sets the marginal allocation at TSMC. The non-consensus caveat for [[Theses/TSM - Taiwan Semiconductor]] is the gap between forecasts. DIGITIMES puts 2027 TSMC customer *demand* at 2.165M wafers (~180k/month), while Nomura, the same week, puts 2027 CoWoS *capacity* at ~1.81M. If both are right, roughly 355k wafers of demand (~16%) has no TSMC capacity behind it [est.]. That supports the CoWoS pricing-power leg (the 20% price-increase report) and explains why server CPUs (AMD Venice, Nvidia Vera) are being pushed to ASE and Amkor. For [[Theses/NVDA - Nvidia]] it is a share-of-allocation datapoint, not a demand datapoint. For [[Theses/AVGO - Broadcom]] and [[Theses/2454 - MediaTek]] it is an independent third-party sizing of TPU volume. For [[Theses/MRVL - Marvell Technology]] it is a caution: the source names Broadcom and MediaTek as the ASIC wafer consumers and does not mention Marvell. No conviction trigger is crossed. Flag only.

## Summary

The primary source is Knews (知新聞, 27 Nov 2026), one of several near-identical Taiwanese relays of a DIGITIMES Research report by analyst Weng Shu-ting (翁書婷) titled "2027 high-end compute chip packaging led by TSMC; ASE and Amkor capacity to expand" (DIGITIMES, 19 Nov 2026). The same text appears in Economic Daily News (26 Nov), the CNA wire via Commercial Times (26 Nov) and Next Apple (28 Nov). The full DIGITIMES report is subscriber-only research. Its public table of contents shows it contains 2025–2027 shipment forecasts by packaging vendor, 2025–2027 CoWoS wafer demand by customer, and quarterly 1Q25–4Q27 end-of-quarter CoWoS monthly capacity, but the relays report only headline numbers. The argument has three parts. (1) TSMC keeps its grip: of an estimated 26M high-end cloud AI accelerators shipped in 2027, 85.8% use TSMC packaging, and CoWoS-L alone is 54.6% of all shipments. (2) Inside TSMC, the customer mix shifts. Nvidia stays the largest CoWoS customer, but as Google's in-house TPU ramps, Broadcom and MediaTek together need ~393k wafers, close to the ~400k wafers Nvidia *adds* over the same period. Total TSMC CoWoS customer demand is 2.165M wafers, or ~180k per month on average. (3) Because TSMC CoWoS is fully loaded, chiplet-based server CPUs overflow to OSATs. AMD Venice and Nvidia Vera are planned for joint supply by TSMC and OSATs, because multi-chiplet CPUs need high die-to-die bandwidth at a controlled package cost. Venice uses TSMC CoWoS-L plus ASE FOCoS-Bridge, SPIL FO-EB and Amkor S-Connect. As a result, ASE (including SPIL) and Amkor's combined 2027 CoWoS-like demand reaches ~466k wafers, 5.5x 2026. ASE expands faster, to 45k wafers per month by end-2027 versus Amkor's 20k. Lower-cost large-package alternatives are also entering roadmaps: some Amazon Trainium 3 on Intel EMIB-M in 1H 2027, Google TPU v9 on EMIB-T in 1H 2028, and AMD Venice on Powertech's panel-level PiFO in 2H 2027.

The second source is a boerse-global.de editorial on ad-hoc-news.de (28 Nov 2026) on Nomura's TSMC call, which gives the capacity side the DIGITIMES relays leave out. Nomura reiterated Buy, raised its 2026 AI server shipment forecast by 9%, nudged 2027 up, and cut general-purpose servers for both years. It sees CoWoS output rising ~80% to ~1.81M wafers in 2027 and expects Nvidia to hold 54–56% of it, with Google, AMD and AWS also taking share. The editorial stresses that these are forecasts of allocation, not confirmed orders. It argues that the risk is timing rather than disappearance: component shortages, regulation and data-center construction delays shift capacity needs out in time, so the build-out could arrive before the orders that justify it. UBS (Buy) judged the direct effect of tighter US export controls on the AI GPU chain to be limited. The rest of the editorial covers TSMC's ~$22.6B Brazos County, Texas plant: the board approved no investment funds for October 2026, TSMC has applied for a property tax abatement it told Texas is decisive, and appropriation is a separate step from the application. It also notes the 20 Nov request that Chinese designers suspend ≤16nm orders without US licences, A14 risk production in 2H 2027, and the November revenue release on 10 Dec.

## Evidence

| Item | Value | Tag |
|---|---|---|
| 2027 high-end cloud AI accelerator shipments | ~26M units | [4 relays, one origin: DIGITIMES] |
| Share packaged by TSMC (2027) | 85.8% | [4 relays, one origin: DIGITIMES] |
| CoWoS-L share of all shipments (2027) | 54.6% | [4 relays, one origin: DIGITIMES] |
| TSMC CoWoS customer demand (2027) | 2.165M wafers, ~180k/month avg | [4 relays, one origin: DIGITIMES] |
| Broadcom + MediaTek combined CoWoS demand (2027) | ~393k wafers (~18% of 2.165M [est.]) | [4 relays, one origin: DIGITIMES] |
| Nvidia incremental CoWoS demand, same period | ~400k wafers ("同期新增") | [4 relays, one origin: DIGITIMES] |
| Nvidia share of TSMC CoWoS demand | 53.4% → 45.6% (~987k wafers) | [1×: aiposthub.com, unattributed; not in DIGITIMES relays] |
| ASE (incl. SPIL) + Amkor CoWoS-like demand (2027) | ~466k wafers, 5.5x 2026 (implies ~85k in 2026 [est.]) | [4 relays, one origin: DIGITIMES] |
| ASE end-2027 CoWoS-like monthly capacity | 45k wafers/month | [4 relays, one origin: DIGITIMES] |
| Amkor end-2027 CoWoS-like monthly capacity | 20k wafers/month | [4 relays, one origin: DIGITIMES] |
| Venice package options | TSMC CoWoS-L, ASE FOCoS-Bridge, SPIL FO-EB, Amkor S-Connect; Powertech PiFO from 2H27 | [4 relays, one origin: DIGITIMES] |
| Trainium 3 (part) on Intel EMIB-M | 1H 2027 | [4 relays, one origin: DIGITIMES] |
| Google TPU v9 on Intel EMIB-T | 1H 2028 | [4 relays, one origin: DIGITIMES] |
| Nomura 2027 CoWoS capacity | ~1.81M wafers, up ~80% | [1×: Nomura via ad-hoc-news.de] |
| Nomura Nvidia share of 2027 CoWoS | 54–56% (~0.98–1.01M wafers [est.]) | [1×: Nomura via ad-hoc-news.de] |
| Nomura 2026 AI server shipment forecast | raised 9%; 2027 nudged up; general servers cut | [1×: Nomura via ad-hoc-news.de] |
| DIGITIMES demand minus Nomura capacity (2027) | ~355k wafers (~16% of demand) | [est.] |
| TSMC Texas (Brazos County) project | ~$22.6B; no Oct-2026 board funds; tax abatement applied | [1×: Reuters via ad-hoc-news.de] |
| Next TSMC marker | Nov revenue, 10 Dec 2026 | [1×: ad-hoc-news.de] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] (2027 supply-gated, demand "settled"):** **neutral to mildly negative on mix, not on volume.** Both forecasts put Nvidia's absolute 2027 CoWoS need near ~1M wafers: Nomura's 54–56% of 1.81M is ~0.98–1.01M, and the unverified 45.6% of 2.165M is ~0.99M [est.]. The disagreement is entirely in the non-Nvidia pool. Nvidia's volume is not in question. What is new is that the ASIC camp's *total* (~393k for Broadcom + MediaTek alone) now equals Nvidia's *growth*. In a shortage, that makes Nvidia's prepayments and capacity financing (SPIL/ASE funding, ~$390B supply commitments) defensive spending to protect allocation, not optional spending. It is consistent with the "2028 share loss through budget reallocation" bear frame, and it pulls the observable forward into 2027 allocations.
- **[[Theses/TSM - Taiwan Semiconductor]] (CoWoS pricing power, capex, customer concentration):** **supports.** 85.8% share plus demand above Nomura's capacity reinforces the [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]] read and the [[Research/2026-11-19 - TSM NVDA NBIS 2454 - TSMC Reportedly Setting Credit Limits for AI Customers - news]] logic (TSMC rations scarce capacity by credit and price). The **challenge** is that TSMC chooses to let server CPUs and some accelerators go to OSATs, Intel EMIB and panel packaging. The 85.8% share is a 2027 peak-share number, and the alternative-route dates (EMIB-M 1H27, PiFO 2H27, EMIB-T 1H28) mark when that share starts to erode at the margin. Customer concentration falls whichever source is right.
- **[[Theses/AVGO - Broadcom]] (TPU/XPU ramp):** **supports** with an independent sizing. 393k wafers is a wafer-level check on TPU system sales (see [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]]). The source does not split Broadcom from MediaTek. TPU v9 moving to Intel EMIB-T in 1H28 is a packaging-route change, not a design-partner change.
- **[[Theses/2454 - MediaTek]]:** **supports** the custom-ASIC ramp ([[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]). MediaTek is named as a CoWoS wafer consumer next to Broadcom.
- **[[Theses/MRVL - Marvell Technology]]:** **mildly challenging by omission.** DIGITIMES names Broadcom and MediaTek as the ASIC wafer consumers and mentions Trainium only for Intel EMIB-M. Marvell is not mentioned. The relays give no Trainium or Maia CoWoS wafer figure, so this is absence of evidence, not evidence of loss. Watch for Marvell's CoWoS allocation at the 2 Dec print.
- **[[Theses/INTC - Intel]] / [[Theses/AMD - Advanced Micro Devices]]:** EMIB-M (Trainium 3) and EMIB-T (TPU v9) are dated customer roadmaps, which is stronger than "evaluating". Venice spans four package types, so AMD is deliberately multi-sourcing.
- **Sectors:** [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]], [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] (ASE 45k vs Amkor 20k/month; see [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]] and [[Research/2026-11-07 - NVDA - Nvidia Financing Billions SPIL ASE CoWoS Capacity - news]]), [[Sectors/Semiconductor Foundries]], [[Sectors/Custom Silicon & Networking Semiconductors]], [[Sectors/Compute & AI Compute Accelerators]].
- **Low-signal honesty:** all four Chinese articles are one DIGITIMES press summary, so they count as one source. The 2.165M is customer *demand*, not capacity or orders. Nomura's 1.81M is a broker *capacity* estimate. The demand-capacity gap is my arithmetic across two firms' models with possibly different scopes (for example, whether CoWoS-like OSAT output or the oS step is included), so treat it as directional. Nomura's AI-server raise is probably already reflected in [[Research/2026-11-27 - NVDA SPCX CRWV - NVIDIA Rack Shipment Forecasts Raised as Nomura Lifts 2027 NVL72 Target to 75000 - news]].

## Mental-model triggers

- `BM-1` (bottleneck forecasting): the constrained step is CoWoS-L, and the source quantifies both demand (2.165M) and the overflow valve (466k CoWoS-like at OSATs). The observable is TSMC's quarterly CoWoS monthly capacity versus 180k/month.
- `CY-6` (phase diagnostics): allocation language plus price increases plus multi-sourcing (EMIB, PiFO) is the shortage-phase signature. Alternative routes being qualified is also the early sign of the capacity response that ends a shortage.

## Portfolio Impact

- **TSM:** supportive for 2027 CoWoS pricing and utilisation. Watch the 10 Dec November revenue, the next board capex appropriation and the 2026 Q4 call CoWoS capacity guide versus ~180k/month.
- **NVDA (held):** volume intact (~1M wafers on either source). Allocation bargaining power falls as ASIC demand matches Nvidia's growth.
- **AVGO / 2454:** independent TPU wafer sizing at ~393k. Positive.
- **MRVL:** not named. Check CoWoS commentary at the 2 Dec print.

## Source Excerpts

> "隨Google自研TPU放量，2027年博通與聯發科合計的CoWoS需求估達39.3萬片，逼近NVIDIA同期新增的40萬片。" ("As Google's in-house TPU ramps, Broadcom and MediaTek's combined 2027 CoWoS demand is estimated at 393,000 wafers, approaching the 400,000 wafers NVIDIA adds over the same period.") (Knews, citing DIGITIMES)

> "2027年台積電CoWoS客戶需求合計將達216.5萬片，平均每月需18萬片。" ("TSMC's total 2027 CoWoS customer demand will reach 2.165 million wafers, requiring an average of 180,000 wafers per month.") (Knews, citing DIGITIMES)

> "The capacity figure doing the heavy lifting is CoWoS production, which Nomura sees climbing roughly 80% to 1.81 million wafers in 2027. That is the analyst's projection, not a TSMC production target." (ad-hoc-news.de)

Second source (included in source_words): https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/tsmc-s-2027-capacity-bet-meets-a-texas-decision-still-on-paper/70565567. Cross-checks (Chinese, not counted in source_words): https://www.ctee.com.tw/news/20261126701040-430501 (CNA wire), https://money.udn.com/money/story/5612/9902945, https://news.nextapple.com/finance/20261128/45C8E10236F6CB92C2FC6360A3EE26EA, DIGITIMES report page https://www.digitimes.com.tw/research/report/?cnlid=3&n=1&v=20261119-389 (subscriber-only; TOC only), and https://www.aiposthub.com/tsmc-2027-cowos-2165k-wafers-nvidia-share-45-6-asic-20261126/ (source of the unverified 53.4%→45.6% share figure).
