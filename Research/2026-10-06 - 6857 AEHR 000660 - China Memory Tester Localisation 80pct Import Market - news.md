---
date: 2026-10-06
tags: [research, semiconductors, semiconductor-test-equipment, 6857, AEHR, 000660, DRAM, TER, china]
sector: Semiconductor Test Equipment
ticker: 6857
source: 'https://www.trendforce.com/news/2026/10/05/news-ai-hbm-drive-memory-testing-demand-how-chinas-suppliers-are-challenging-an-80-import-market/'
source_type: news
propagated_to: [6857, AEHR, 000660, TER]
---

# 6857 AEHR 000660 — AI and HBM Drive Memory Testing Demand as China's Suppliers Challenge an 80% Import Market

## Thesis Delta

Consensus, and this vault's own [[Sectors/Semiconductor Test Equipment]] §Key industry questions #5, frames Chinese ATE as a low-end parametric/wafer-test effort with no production-scale presence, so China risk for [[Theses/6857 - Advantest]] is modelled as a binary export-control event (Risk #7, LOW trigger leg 3). TrendForce's 5 October 2026 report (citing ijiwei and ETNews) implies something different: in commodity DRAM the substitution is already a share-loss path. TBSTest's TM8000 has run both chip-probe (CP) and final test (FT) in DRAM volume production at a leading Chinese memory maker since 2024, has booked 300+ systems in a year, and is expected to take nearly 15% of China's memory ATE market in 2026. That erodes the China slice of Advantest's memory-test revenue gradually, with no BIS headline needed. HBM final test is the exception: neither source shows a Chinese tool in HBM mass production. The second source (XenoSpectrum on Seichi Tech) is explicit that HBM adoption is unproven, so the moat at the AI end of the book is untouched while the commodity end gets chipped.

Conviction-trigger touches (flag only, for `/sync`): 6857 HIGH leg 1 (HBM4 >14h per-stack production disclosure). Both sources argue qualitatively that test items and test time per device rise with HBM generations, but neither gives an hours figure, so the trigger is **not** touched. 6857 LOW leg 3 (BIS entity-list covering V93000-class testers): not touched, and this is a non-regulatory channel to the same revenue pool. AEHR LOW (Advantest/Teradyne native WLBI roadmap): not touched. The burn-in content is DDR device-level burn-in, not wafer-level. 000660 CLOSE (CXMT qualified HBM at a hyperscaler): not touched. Mental-model triggers: [[Mental Models/Industry - Semiconductors]] #2 (qualification-gate monopolies hidden behind share data) and #16 (geopolitical bifurcation creates parallel markets).

## Summary

TrendForce's piece is a short synthesis of a Chinese trade-press (ijiwei) survey plus an ETNews data point. Its argument runs in three steps. First, AI is reshaping DRAM and HBM, and that raises demand for specialised memory-test equipment. More items have to be tested and test times get longer as HBM advances, so equipment demand "potentially" grows faster than HBM output itself. Starting with HBM4, memory makers increasingly buy dedicated test tools. Second, the incumbents are entrenched. Advantest holds more than 50% of the global memory-test equipment market and works closely with Samsung, SK hynix and Micron. Its V93000 HS2 platform does parallel multi-stack HBM testing at a claimed 40% efficiency gain over the industry average. Teradyne holds about 30% of server-memory test, supplying FT for DRAM used with Intel Xeon, plus three-temperature handlers and system-level test (SLT) for SK hynix HBM modules. Third, Chinese suppliers are making inroads even though imports still make up more than 80% of China's installed back-end memory-test base. TrendForce names TBSTest, MaxOneSemi, ChangChuan Technology and SEICHITECH, and gives detail on two of them: TBSTest (DRAM CP+FT ATE in volume production, the third global supplier able to do both after Advantest and Teradyne) and SEICHITECH (DDR reliability dynamic burn-in, RDBI, validated at a leading Chinese memory maker in 2025).

The second source, a XenoSpectrum analysis translated from Japanese and published the same day, takes the opposite stance on what the order data proves. Seichi Tech (精智達) signed a test-equipment and fixtures contract worth RMB 1,576.35M including tax, announced in a 4 September notice. Its memory-test sales rose 147.05% YoY in H1 2026. The author argues that neither figure shows how far Chinese tools can replace foreign ones in HBM lines. The customer, models, quantities and unit prices are withheld. The total is an expected value based on the customer's forecast quantities and may change. Delivery runs over two years, with revenue contribution across 2026–2028. Seichi's published product pages mainly cover DDR/LPDDR. The 18Gbps final-tester announcement says only that "main technical indicators" hit targets, not that the tool passed acceptance in a customer's mass-production line. The piece frames substitution as stage-by-stage (burn-in, wafer test/repair, final test) rather than "HBM tester" as one unit. It adds that a working domestic test cell also needs probe cards and temperature control that hold contact under thermal drift. That is a system-level gate, not a tester-spec gate.

The two pieces agree on the mechanism: test intensity rises faster than bit output. They disagree on emphasis. TrendForce reads Chinese momentum, while XenoSpectrum separates published specs, signed contracts and mass-production adoption as three different milestones. The useful synthesis for the book is that Chinese memory-test localisation is real and at volume in commodity DRAM CP/FT and DDR burn-in, but unproven in HBM. That splits Advantest's memory-test franchise into a contested commodity tier and a still-gated AI tier.

## Evidence

**Market structure and incumbents**

| Metric | Figure | Tag |
|---|---|---|
| Imported share of China's installed back-end memory-test base | >80% | [1×: trendforce.com citing ijiwei] |
| Advantest share, global memory-test equipment | >50% | [1×: trendforce.com citing ijiwei] |
| Advantest share, 2025 global memory-tester market (own estimate, Apr 27 materials p.18) | 61% | [1×: xenospectrum.com citing advantest.com] |
| 2025 global memory-tester market | $2.1B | [1×: xenospectrum.com citing Advantest] |
| 2026 memory-tester market forecast (Advantest, Jul 29) | $2.5–3B (raised from $2.2–2.7B in April) | [1×: xenospectrum.com citing Advantest] |
| Implied Advantest 2025 memory-tester revenue (61% × $2.1B) | ~$1.3B | [est.] |
| V93000 HS2 multi-stack HBM parallel-test efficiency vs industry average | +40% | [1×: trendforce.com citing ijiwei] |
| Teradyne share, global server-memory test equipment | ~30% (#2 behind Advantest) | [1×: trendforce.com citing ijiwei] |
| Digital Frontier + UniTest SK hynix HBM4 wafer-tester orders, 2026 YTD | KRW 283.94B (DF 232.1B; UniTest 51.84B) | [2 sources: trendforce.com, xenospectrum.com, both citing ETNews] |
| UniTest HBM4 burn-in mass-production qualification | completed early 2026 | [1×: xenospectrum.com] |

**Chinese suppliers**

| Company | Data point | Tag |
|---|---|---|
| TBSTest | TM8000 in DRAM mass production at a leading Chinese memory maker since 2024; CP + FT; third globally after Advantest and Teradyne | [1×: trendforce.com citing ijiwei] |
| TBSTest | >300 systems ordered over the past year, China and overseas memory customers | [1×: trendforce.com citing ijiwei] |
| TBSTest | expected ~15% of China memory ATE market in 2026 | [1×: trendforce.com citing ijiwei] |
| TBSTest | portfolio: DDR, LPDDR, HBM, NAND, NOR | [1×: trendforce.com] |
| SEICHITECH | DDR RDBI validated at a leading Chinese memory maker, 2025; joins Advantest, DI, UniTest, YIKC, TytanTest as DDR production burn-in suppliers | [1×: trendforce.com] |
| Seichi Tech | contract RMB 1,576.35M incl. tax (4 Sep notice); customer/specs/quantities withheld; delivery ≤2 years; revenue 2026–2028 | [1×: xenospectrum.com citing company notice] |
| Seichi Tech | contract at ~7.1 RMB/USD | ~$220M [est.] |
| Seichi Tech | H1 2026 revenue RMB 804M (+81.17% YoY); memory-test segment +147.05% YoY | [1×: xenospectrum.com citing H1 summary] |
| Seichi Tech | 18Gbps high-speed FT: main technical indicators hit targets (development, not acceptance) | [1×: xenospectrum.com] |
| MaxOneSemi, ChangChuan Technology | named as domestic competitors; no figures | [1×: trendforce.com] |

**Seichi published specs (official pages as of 5 Oct 2026)**

| Model | Stage | Speed | Parallel count | Tag |
|---|---|---|---|---|
| S9620 | DDR/LPDDR burn-in + core test, −10 to 150°C | up to 100MHz / 200Mbps | 23,040 DUT total | [1×: xenospectrum.com] |
| S9930 | DRAM wafer test + repair | 200MHz / 400Mbps; expandable to 1.125GHz / 2.25Gbps | 2,048 DUT per TD (TD undefined) | [1×: xenospectrum.com] |
| S9880 | DRAM high-speed FT | up to 9Gbps; 1ps edge resolution | 768 DDR4/5; 384 LPDDR4; 192 LPDDR5 | [1×: xenospectrum.com] |
| Advantest T5503HS2 (comparator) | DRAM test | 9Gbps max; ±45ps overall timing accuracy (not like-for-like with 1ps edge resolution) | — | [1×: xenospectrum.com] |

## Contradiction Check

- **[[Sectors/Semiconductor Test Equipment]] §Key industry questions #5 — challenges.** The sector note says Chinese ATE (Hwatsing, Beijing Huafeng, Shanghai Precise Test) covers "parametric/wafer test at low-end", that none competes at production scale for advanced SoC or HBM final test, and that "parametric and wafer test [are] likely lost to domestic by 2030". The HBM half holds. But the sequencing is wrong for memory: TBSTest is already running *final test* as well as CP in DRAM volume production, two years ahead of the note's 2030 frame. The note also names none of the memory-specific entrants (TBSTest, MaxOneSemi, ChangChuan, SEICHITECH), so the sector's China map is logic-centric and under-counts memory. Macro shift #3 ("export controls have accelerated Chinese domestic ATE development") is supported, with a more specific memory roster.
- **[[Theses/6857 - Advantest]] Risk #7 / Outstanding Question (China entity-list) and Mental Models disconfirming check — weakens, does not break.** The thesis models China loss as a low-probability BIS event worth ~$400–600M, and its Mental Models data correction already lifts China to 20–25% of revenue (vs the 12–15% body text). This source adds a second, non-binary channel: domestic CP/FT substitution in commodity DRAM. Neither source shows Advantest's China memory-test revenue, so the bleed can't be sized here. The direction is clear: the China sleeve is exposed both ways. No conviction change. Leg 3 of the LOW trigger stays untouched.
- **[[Theses/6857 - Advantest]] §Industry Context share table and Insight #1 (HBM test-time step-function) — supports the mechanism, not the number.** Both sources say test items and test time rise per HBM generation, and that equipment demand can outgrow HBM output. XenoSpectrum gives a throughput identity (parallel count ÷ test time) and says power/heat limits parallelism. That cuts against Risk #1, the parallel-test offset. But no source gives a per-stack hours figure, so the Mental Models flag ("HBM4 test-time pillar UNCORROBORATED") stands. The ~95% HBM-final-test share is not contradicted: no Chinese HBM FT adoption is evidenced.
- **[[Theses/6857 - Advantest]] Mental Models #2 (qualification gate eroding at the periphery) — extends.** The thesis already logged Korean insurgents at SK hynix (Digital Frontier, Techwing). The ETNews KRW 283.94B DF/UniTest HBM4 wafer-test figure here matches the per-contract sums already in [[Research/2026-09-21 - 000660 AMAT LRCX - PhotonCap SK Hynix Four Packaging Paths - deep-dive]] (DI 99.75+96.25+36.1 = 232.1; Unitest 29.16+22.68 = 51.84). That part is confirmation, not new. What is new is a parallel Chinese periphery in DDR burn-in and DRAM CP/FT. The bear case's "price-compete against domestic Asian competitors at mature nodes" leg now has named counterparties.
- **[[Theses/TER - Teradyne]] memory sub-segment table — challenges the non-HBM DRAM cell.** Teradyne is credited with ~50% of non-HBM DRAM wafer test (Magnum) against Advantest ~40%. TBSTest's CP entry inside China lands in that cell, while the 30% server-memory share (Xeon DRAM FT, SK hynix HBM-module SLT) sits in the less exposed tier. Weak match (not held).
- **[[Theses/AEHR - Aehr Test Systems]] Bull-case path #3 (HBM/CoWoS WLBI win opens memory as a fifth end market) — mildly weakens the optional leg.** Memory burn-in is already crowded: Advantest, DI, UniTest, YIKC, TytanTest and now SEICHITECH for DDR production burn-in, plus UniTest qualified for HBM4 burn-in. These are device/package-level burn-in tools, not Aehr's multi-wafer, high-power WLBI, so the core AI-processor thesis and the LOW trigger (incumbent WLBI roadmap) are untouched. One nuance for `/sync`: the Industry-Semiconductors anchor "WLBI burn-in proliferation (Advantest has not entered)" remains literally true, because the source puts Advantest in *DDR* burn-in, not WLBI.
- **[[Theses/000660 - SK Hynix]] Insight #4 (CXMT "right bear, wrong timing") and the China-fab licensing risk in [[Research/2026-09-06 - 000660 - Samsung SK Hynix AMEC China Tools After VEU Ends - news]] — inference, low confidence.** The source does not name the "leading Chinese memory manufacturer". If it is CXMT (my inference, not stated), domestic CP/FT at volume removes one back-end chokepoint on CXMT commodity-DRAM capacity growth, consistent with [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]. The HBM gap shown in [[Research/2026-09-10 - 000660 - CXMT HBM3E Yield Stuck Near 25pct - news]] is not closed by anything here. No touch on the 000660 CLOSE trigger. KLA: neither source contains inspection/metrology content, so [[Theses/KLA - KLA Corporation]] gets no read.
- **Honest read:** for the core AI theses (6857 HBM, AEHR WLBI, 000660 HBM) this source mostly confirms priors. Its real contribution is to the *commodity* tier. It corrects the sector note's China-ATE sequencing and gives Advantest's China exposure a named, gradual erosion channel.

## Source Excerpts

- "Imported equipment still accounts for more than 80% of China's installed base across back-end testing processes." (TrendForce citing ijiwei)
- TBSTest's TM8000 "entered mass production at a leading Chinese memory manufacturer, making it the third supplier globally, after Advantest and Teradyne, capable of providing ATE equipment for both chip probing (CP) and final testing (FT) in DRAM volume production." (TrendForce)
- "As HBM advances, more items need to be tested and testing times are getting longer, potentially allowing equipment demand to grow faster than HBM output itself." (TrendForce citing ETNews)
- "If test time per device lengthens and the number that can be measured simultaneously is also constrained, more test capacity is needed even to process the same output." (XenoSpectrum)
- "These pages mainly present product specifications for DDR and LPDDR, and are not evidence of adoption in HBM mass production." (XenoSpectrum on Seichi)
- "The RMB 1,576.35 million is therefore an expected total under the contract, not an amount already booked as revenue for the period." (XenoSpectrum)
- Also reported by: [XenoSpectrum — China's Seichi Tech Wins Bigger Memory-Tester Orders, but HBM Adoption Remains Unproven](https://xenospectrum.com/en/china-memory-testing-hbm-equipment/) (5 Oct 2026; used as second full-text source). The brief's related "SEC Co. Supplies HBM Inspection Equipment to Micron" item covers a Korean X-ray inspection story, not China memory-test localisation, and was not used.
