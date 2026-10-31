---
date: 2026-10-20
tags: [research, Semiconductors, DRAM & HBM Memory, 000660, DRAM, NVDA, CXMT]
sector: Semiconductors — DRAM & HBM Memory
ticker: 000660
source: 'https://www.trendforce.com/news/2026/10/20/news-dram-prices-seen-rising-20-qoq-in-4q26-despite-slower-gains-ai-demand-tight-supply-support-outlook/'
source_type: news
propagated_to: ['000660', 'NVDA', 'MU']
---

<!-- vault_filename: 2026-10-20 - 000660 DRAM NVDA - TrendForce DRAM Contract Plus 20pct QoQ 4Q26 Slower Gains LTA Caps - news.md -->

# DRAM Prices Seen Rising 20% QoQ in 4Q26 Despite Slower Gains; AI Demand, Tight Supply Support Outlook

## Thesis Delta

The week's memory selloff (the DRAM sleeve and SK hynix both down roughly 7–9% over one week on the Live Portfolio tape) prices the deceleration in contract-price growth, from about +80% QoQ in 2Q26 to +40% in 3Q26 to about +20% in 4Q26, as if it were the start of a cycle top. This source says the slowdown has three named causes: a higher comparison base, weaker end-market purchasing power and LTA price ceilings gradually taking effect. Only the second is a demand signal. The third is a contract-structure effect that caps upside in exchange for volume visibility, and it cuts the other way for [[Theses/000660 - SK Hynix]]. A +20% sequential print still compounds the 1Q26 contract base to roughly 3x by year-end [est.], and the tightness has spread from HBM into commodity DRAM. Consensus reads "slower gains" as "late cycle". The source implies the second derivative is falling because the industry has moved pricing into LTAs, not because supply is catching up, while CXMT 4F² remains a post-2028 bit story. The one demand-side crack worth tracking is "weakening end-market purchasing power", meaning consumer devices, not datacentre. Conviction-trigger touch: none (no HBM price print, no Rubin allocation print, no CXMT HBM qualification). This is a flag only. Conviction and status are unchanged.

## Summary

TrendForce's news desk (20 October 2026), citing Commercial Times, MoneyToday and Chosun Biz, frames the piece as a rebuttal to the three worries behind the recent memory derating: Chinese technical advances (CXMT 4F²), possible changes to HBM specifications (Nvidia trimming HBM stack height) and the sustainability of AI capex. Institutional investors quoted by Commercial Times stay positive on the long-term outlook. They point to growing AI inference demand and limited new supply of mature memory products, and they expect 4Q26 DRAM contract prices to rise about 20% QoQ. The report also says plainly that this is a slowdown from about 80% in 2Q26 and 40% in 3Q26. It gives three reasons: a higher comparison base, weaker purchasing power in end markets, and price ceilings under long-term agreements (LTAs) gradually taking effect. The article is not a TrendForce price-forecast press release and has no product-level price table. The 20% figure is an aggregate DRAM contract number attributed to institutional investors through Commercial Times, not a TrendForce segment forecast.

On China, the piece reports that CXMT has announced progress on a 4F² DRAM architecture. In theory that cuts cell area by about 33% compared with mainstream 6F², but smaller cells do not translate one-for-one into usable bits per wafer. MoneyToday adds that the announcement has not moved DRAM spot prices, which are still rising. Its industry sources list yield, leakage current and data retention as unsolved mass-production problems, say it is unclear whether 4F² covers the whole cell array or only parts of it, and expect full commercialisation after 2028. Chosun Biz reports that Apple and Tesla have floated switching to CXMT and YMTC as memory costs rise. Analysts quoted there see little near-term price pressure from this because Chinese suppliers are limited on pricing competitiveness, available volume and addressable markets.

On HBM, the article sets out the trade-off GPU makers face while memory is tight: accept less HBM per GPU in order to ship more GPUs. Commercial Times works through the Rubin Ultra case. If Nvidia moves from 12-Hi to 8-Hi stacks while keeping stack count per GPU and capacity per DRAM layer fixed, HBM capacity per GPU falls by about 33%, and the same DRAM die supply could in theory support 50% more GPUs. TrendForce's own contribution is the pricing effect. Every stack needs one base die whatever its height, so the base die is a larger share of cost per Gb in an 8-Hi stack, and TrendForce expects 8-Hi HBM to cost 10–20% more per Gb than 12-Hi in 2027. The piece ends with the demand mechanism: larger models, longer context windows and growing KV-cache needs are raising demand for memory capacity and bandwidth, especially server DRAM and enterprise SSDs. Because the big makers are prioritising high-end products, investors expect supply and demand to hold up better than in past cycles.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| 4Q26 DRAM contract price, QoQ | about **+20%** | [1×: trendforce.com citing Commercial Times / institutional investors] |
| 3Q26 DRAM contract price, QoQ | about **+40%** | [1×: trendforce.com citing Commercial Times] |
| 2Q26 DRAM contract price, QoQ | about **+80%** | [1×: trendforce.com citing Commercial Times] |
| Implied 4Q26 contract level vs 1Q26 | about **3.0x** (1.8 × 1.4 × 1.2) | [est.] |
| Stated causes of the deceleration | higher base; weaker end-market purchasing power; LTA price ceilings taking effect | [1×: trendforce.com] |
| CXMT 4F² vs 6F² cell area | about **−33%** (theoretical); bits per wafer not proportional | [1×: trendforce.com citing Commercial Times] |
| CXMT 4F² full commercialisation | after **2028**; yield, leakage and retention unsolved | [1×: trendforce.com citing MoneyToday] |
| DRAM spot reaction to CXMT news | none significant; spot still rising | [1×: trendforce.com citing MoneyToday] |
| Apple, Tesla dual-sourcing | floated CXMT / YMTC as cost leverage; limited near-term price impact | [1×: trendforce.com citing Chosun Biz] |
| Rubin Ultra 12-Hi → 8-Hi: HBM per GPU | about **−33%** | [1×: trendforce.com citing Commercial Times; arithmetic] |
| Rubin Ultra 12-Hi → 8-Hi: GPUs per die supply | about **+50%** (theoretical) | [1×: trendforce.com citing Commercial Times; arithmetic] |
| 8-Hi vs 12-Hi HBM cost per Gb, 2027 | **+10–20%** | [web: trendforce.com, TrendForce estimate] |
| Demand drivers named | larger models, longer context, KV cache → server DRAM, enterprise SSD | [1×: trendforce.com] |

Vault links: [[Theses/000660 - SK Hynix]] (primary), [[Theses/NVDA - Nvidia]] (Rubin Ultra stack-height trade-off), sector [[Sectors/DRAM & HBM Memory]] (the DRAM sleeve has no thesis and transmits here). Prior notes this one updates: [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]] (LTA mechanics), [[Research/2026-10-14 - DRAM 000660 - Nanya Q3 85.7pct GM ASP Plus 60pct LTA Pricing - earnings]] (LTA pricing in commodity DRAM), [[Research/2026-10-13 - DRAM 000660 - Barclays DDR4 Contract Plus 24pct Three Month Shortage - news]] (commodity contract tape), [[Research/2026-10-17 - 000660 DRAM - SK Hynix Confirms 4F2 DRAM as Citi Dates CXMT Mass Output 2028 - news]] (CXMT 4F² timing), [[Research/2026-10-19 - 000660 DRAM LRCX AMAT KLAC - CXMT 320k to 600k wpm Capacity Path Apple Pricing Beijing Fab - news]] (Apple leverage), [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]] (contrary stack-height read) and [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] (the late-cycle consensus this note pushes against). Weak sector matches only, since the source does not name them: [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]] (one line on enterprise SSD demand; YMTC as a bargaining chip), [[Theses/6857 - Advantest]] (more stacks per die supply means more HBM test inserts).

## Contradiction Check

**Supports [[Theses/000660 - SK Hynix]] Key Non-consensus Insight #4 ('CXMT is the right bear case, but the wrong timing bear case').** MoneyToday's post-2028 commercialisation window and the lack of any spot-price reaction agree with Citi's 2028 floor in the 17 October note. This source adds one point the earlier notes lacked: 4F²'s 33% cell-area cut does not convert proportionally into usable bits per wafer, so even the 2028 bit-supply step is smaller than the headline. Apple and Tesla using CXMT and YMTC as leverage is customer pushback on pricing power, but analysts see no near-term volume behind it. It touches the LOW trigger's HBM-price leg in spirit only and is not a price print.

**Challenges the late-cycle framing in the 17 October Morgan Stanley note, but not cleanly.** That note reads peaking hyperscaler capex growth as memory being late cycle. This source makes the deceleration in contract growth explicit, but attributes part of it to LTA ceilings, a structural change in how DRAM is contracted (consistent with Nanya's LTA pricing on 14 October and KeyBanc's LTA-renewal mechanics on 19 October), and not to falling demand. Mental Model #18 (conflating cycle and structural shifts) fires here: LTAs give up peak spot upside for duration and should damp the downcycle as well as the upcycle. The honest caveat is the "weakening end-market purchasing power" leg. It is the first explicit demand-elasticity statement in recent DRAM notes, it bears on consumer and PC/handset DRAM rather than server, and it is what a real cycle turn would look like at the start. It needs a named data point (PC/handset bit shipments or a contract settlement below +20%) before it moves anything.

**Mixed for [[Theses/NVDA - Nvidia]] and positive at the margin for 000660 on the 8-Hi trade-off.** The 10 October Counterpoint note said Rubin stays on 12-Hi HBM4. This source treats 8-Hi on Rubin Ultra as a scenario GPU makers are "considering", not a decision, so the two do not strictly conflict, but the stack-height question is still open. If it happens, Nvidia gets about 50% more GPUs from the same die supply, which eases its memory-supply limit on shipments, while giving each GPU about 33% less HBM. For SK hynix, the same DRAM dies sold as 8-Hi carry 10–20% more cost per Gb (TrendForce) and need more base dies and more stacks to package and test. On TrendForce's arithmetic, the shift raises memory content value per wafer. It does not erode it, which is the opposite of the bear reading of "HBM specification changes" [est.]. For `$sync`: Log on 000660 and NVDA, Recent Research on the DRAM & HBM Memory sector, and add the 2Q/3Q/4Q contract path to the sector pricing record. No conviction or status change.

## Source Excerpts

> "Fourth-quarter DRAM contract prices are expected to rise about 20% quarter-on-quarter."

> "Still, the projected increase marks a slowdown from approximately 80% in the second quarter and 40% in the third, reflecting a higher comparison base, weakening end-market purchasing power, and price ceilings under long-term agreements (LTAs) gradually taking effect, the report notes."

> "MoneyToday adds that CXMT's announcement has yet to significantly affect DRAM spot prices, which continue to rise."

> "If NVIDIA switches Rubin Ultra from 12-Hi to 8-Hi HBM while keeping the number of stacks per GPU and capacity per DRAM layer unchanged, HBM capacity per GPU would fall by about 33%, while the same DRAM die supply could theoretically support 50% more GPUs."

> "As a result, 8-Hi HBM is expected to cost 10–20% more per Gb than 12-Hi in 2027."

Related TrendForce coverage linked from the article (not used for figures here): "[News] CXMT Accelerates 4F² DRAM Push, Eyes Year-End Server DDR5 RDIMM Launch" and "HBM Supply Constraints Persist, 2027 Price Outlook Revised Upward with Blended ASP Forecast to Rise 121% YoY, Says TrendForce".
