---
date: 2026-11-26
tags: [research, ai-compute, gpu-supply, memory, NVDA, 000660, MU]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://wccftech.com/nvidia-faces-booming-demand-despite-woes-as-b300-lead-times-reportedly-stretch-to-40-weeks-for-new-orders-gb300-buyers-now-face-14-to-26-weeks-says-report/'
source_type: news
propagated_to: [NVDA, '000660', MU, NBIS]
---

<!-- vault_filename: 2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news.md -->

# NVIDIA Faces Booming Demand as B300 Lead Times Reportedly Stretch to 40 Weeks for New Orders, GB300 Buyers Face 14 to 26 Weeks

## Thesis Delta

After a month of SemiAnalysis's capex cut, Nebius construction delays, record-low CoreWeave bonds and the CEO affair, consensus prices a 2027 demand air pocket, with Nvidia's long tail of neocloud buyers as the weak point. This report says the opposite about the *new-order* book. Taiwanese ODMs quote 26–40 weeks for B300 and 14–26 weeks for GB300, and say most projects ordered in the last two quarters will not ship until Q2–Q3 2027. Read at face value, calendar 2027 is supply-gated, not demand-gated. That matches what Dell's COO said this week. The non-consensus caveat matters as much: lead times measure *gross orders placed*, not consumption. The original Commercial Times piece says actual allocations are "still to be stock-taken" and that neocloud add-on volume could change if financing stays tight. A 40-week queue is also exactly when customers double-order (`CY-6`). For [[Theses/NVDA - Nvidia]] this supports the "demand half is settled" line in §Summary. It does not touch the open half, revenue quality, and it adds a new question: is the B300 queue durable tightness, or a product-transition bottleneck as wafers and ODM lines move to Vera Rubin? The thesis has no `## Conviction Triggers` section, so no trigger is touched. Flag only.

## Summary

The primary source is a Wccftech write-up (Ramish Zafar, 25 Nov 2026 US) of a Taiwanese Commercial Times (工商時報) report, framed as "booming demand despite woes" around the Huang controversy. Its claims come from unnamed supply-chain sources. Existing B300 and GB300 orders are unaffected and shipping normally. New orders face 26–40 weeks for B300 and 14–26 weeks for GB300. The GB300 workstation superchip in DGX Station is around 26 weeks, and RTX Pro server and workstation GPUs are 26 weeks or more. New orders from the past two quarters may not be delivered until Q2 or Q3 2027. On the consumer side, memory makers are prioritising server DRAM, which limits GDDR7 supply. RTX 60, slated for production at the end of 2027, could slip mainly because of memory. Board makers could lean on RTX 50 to bridge the gap, but Nvidia is gradually cutting RTX 50 supply, which undercuts that fallback.

TrendForce's English relay of the same Commercial Times story (25 Nov 2026) is the second source and adds context. Nvidia is reportedly scaling back GeForce RTX 50 shipments, and wafer capacity freed from RTX 50 is expected to move to data-center chips. TrendForce adds a timeline: The Information reported in February that Nvidia postponed an RTX 50 refresh to protect AI memory supply. TechSpot (September) suggested Rubin-based RTX 60 and most of AMD's RDNA 5 Radeon 10000 cards could slip to 2028. TechPowerUp reports that Micron discontinued its 2GB GDDR7 chips, narrowing Nvidia's sourcing. It also repeats that Vera Rubin NVL72 and the Vera CPU entered volume shipments in Q3 on TSMC 3nm/5nm and CoWoS.

The Commercial Times original (翁毓嵐 and 張珈睿, 25 Nov 2026) was read in Chinese as a cross-check. It has three points both relays drop or garble. (1) Wccftech's "higher CPU prices have also impacted the memory chip allocations" is a mistranslation. The original says that after PC prices were raised, sales weakened in Asia and Europe, North American channel PC inventory rose, and some brands are re-evaluating even their Q1 2027 memory purchase volumes. That is a consumer demand-elasticity signal, not a CPU story. (2) It ties the shift to Nvidia's 17 Nov expansion of long-term supply-chain agreements, then says "actual allocations are still to be stock-taken" and that GPU add-on volumes could change if neoclouds delay build-outs because financing is tight. (3) It notes the board has stepped up national-security and export-compliance oversight, and says it is unclear whether that slows new products into controlled markets. The original also says Nvidia's main ODM partners have all shifted to B300, GB300 and the ramping Vera Rubin platform. Nvidia has not published lead times by SKU, so all the figures are supply-chain estimates, not contract dates.

## Evidence

| Item | Value | Tag |
|---|---|---|
| B300 new-order lead time | 26–40 weeks | [3 sources, all one origin: Commercial Times via Wccftech, TrendForce] |
| GB300 new-order lead time | 14–26 weeks | [3 sources, one origin: Commercial Times] |
| DGX Station GB300 workstation superchip | ~26 weeks | [3 sources, one origin: Commercial Times] |
| RTX Pro server/workstation GPUs | ≥26 weeks | [3 sources, one origin: Commercial Times] |
| New orders from last two quarters | Delivery mostly Q2–Q3 2027 or later | [3 sources, one origin: Commercial Times] |
| Existing orders (B300/GB300, RTX Pro, DGX Station, RTX Spark) | Shipping on schedule | [3 sources, one origin: Commercial Times] |
| RTX 60 mass production | Late-2027 target, at risk of slipping | [3 sources, one origin: Commercial Times] |
| RTX 60 / RDNA 5 | Possible slip to 2028 | [1×: TechSpot via TrendForce] |
| RTX 50 supply | Being reduced; freed wafers to data center | [2 sources: Commercial Times, TrendForce] |
| Memory allocation | Server DRAM prioritised; GDDR7 constrained; graphics DRAM prices rising | [3 sources, one origin: Commercial Times] |
| Micron 2GB GDDR7 | Reportedly discontinued | [1×: TechPowerUp via TrendForce] |
| PC demand | Asia/Europe sales weaker after price rises; NA channel inventory up; Q1 2027 memory buys being re-evaluated | [1×: Commercial Times (zh)] |
| Vera Rubin NVL72 + Vera CPU | Volume shipments since Q3; TSMC 3nm/5nm + CoWoS | [2 sources: Commercial Times, TrendForce] |
| Gaming share of Nvidia revenue | $16.0B, 7.4% of FY2026 | [thesis Business Model table] |
| Nvidia confirmation | None; SKU lead times not disclosed | [1×: TokenPost relay] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Summary ("the first Kress print settled the demand half of that debate") and §Bear Case ("2028 GPU-share loss through customer budget reallocation, not 2027 cancellations"):** this **supports** both. If orders placed in mid- to late 2026 deliver in Q2–Q3 2027, the 2027 book is largely spoken for, and the bear case's timing (2028 repeat orders, not 2027) is the right frame. It **challenges** one assumption: that queue length equals end demand. ODMs quote lead times on gross orders. The same article warns that neocloud volumes may move with financing, and [[Theses/NBIS - Nebius Group]] (third-party construction delays) and CoreWeave (record-low bonds) are the buyers most exposed. Long queues invite duplicate orders across ODMs. The test is cancellation or push-out language from ODMs or neoclouds in Q1 2027, not the lead-time quote.
- **NVDA §Risks ("Earnings quality replaces demand as the live risk"; GM to a guided 71–72%):** neutral to mildly negative. Moving wafers from gaming (7.4% of revenue) to data center helps mix. The same memory squeeze that starves GDDR7 is also why Nvidia's supply commitments rose to ~$390B (mainly multi-year memory). A longer B300 queue does not raise realised prices unless old purchase orders roll off. The source gives no pricing.
- **Product transition, not disclosed:** B300 (HGX) carries a *longer* range than GB300 racks. One reading is that ODM lines and CoWoS are moving to GB300 and Vera Rubin, so the older SKU has the longest queue because it is being deprioritised, not because demand for it is highest [est.]. If so, the 40-week figure says more about Rubin transition management than about durable B300 scarcity. Partner-confirmed delivery schedules and actual Rubin allocations would separate the two.
- **[[Theses/000660 - SK Hynix]] and [[Theses/MU - Micron Technology]]:** **supports** the server-DRAM priority and graphics-DRAM pricing legs (memory makers send leading-edge capacity to server). The Chinese original also carries the first consumer-side `CY-6` warning in this cluster: weaker PC sales after price rises, rising North American channel inventory, and brands re-evaluating Q1 2027 memory buys. That is demand destruction at the PC end, single-sourced and unquantified. It does not reach HBM, but it is the elasticity datapoint the "shortage through 2027" leg needs to watch.
- **Export compliance:** the board's tighter national-security oversight may slow new SKUs into controlled markets. This is consistent with the Q4 guide carrying no China data-center compute. No new datapoint.
- **Low-signal honesty:** these are single-origin ODM estimates relayed twice. Nvidia has confirmed nothing, and the existing-orders-on-schedule caveat limits the read to *incremental* availability.

## Mental-model triggers

- `BM-1` (two conditions forecast together): lead times at the constrained step are the named observable. The source gives the GPU step (14–40 wks) but not CoWoS or HBM lead times, so it cannot say where the bottleneck sits.
- `CY-6` (phase diagnostics): data-center units are up with allocation language (shortage). Consumer PCs show units down after price rises with channel inventory building, an early inventory-disposal signature at the consumer edge.
- `CY-3` ("AI demand is forever" error): the double-ordering failure mode is what would make a 40-week queue a false signal.

## Portfolio Impact

- **NVDA (held):** modest positive on 2027 visibility, with no change to the revenue-quality debate. Watch Q1 2027 ODM cancellation or push-out language and Rubin allocation disclosures.
- **000660 / memory names:** server-DRAM priority is supportive. The PC-side demand weakness is a new watch item.
- **NBIS:** longer queues delay incremental GPU capacity for neoclouds ordering now. The article ties neocloud volumes to financing, so this is context, not new evidence.

## Source Excerpts

> "For the B300, the delivery time, or the lead time, ranges between 26 weeks and 40 weeks, while for the GB300 it is 14 weeks to 26 weeks." (Wccftech, citing China Times)

> "Most new orders placed over the past two quarters are not expected to be fulfilled until the second or third quarter of 2027 or later." (TrendForce, citing Commercial Times)

> "PC售價調高後，亞洲、歐洲銷售轉弱，北美通路整機庫存也攀升，部分品牌連明年首季的記憶體採購量都在重估。" ("After PC prices were raised, sales weakened in Asia and Europe, North American channel inventory rose, and some brands are re-evaluating even next year's Q1 memory purchases.") (Commercial Times)

> "實際配額仍待盤點。新興雲端業者（Neocloud）若因融資吃緊延後擴建，GPU追加量也會變動。" ("Actual allocations are still to be stock-taken. If neoclouds delay build-outs because financing is tight, GPU add-on volumes will also change.") (Commercial Times)

Second source (included in source_words): https://www.trendforce.com/news/2026/11/25/news-nvidia-b300-lead-times-reportedly-hit-40-weeks-rtx-60-may-face-delays-as-memory-supply-tightens/. Original cross-check (Chinese, not counted in source_words): https://www.ctee.com.tw/news/20261125700183-439901. Also briefly noted in [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]].
