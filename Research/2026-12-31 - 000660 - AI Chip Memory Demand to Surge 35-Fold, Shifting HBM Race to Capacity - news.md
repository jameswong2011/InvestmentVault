---
date: 2026-12-31
tags: [research, semiconductors, memory, hbm, "000660", MRVL]
sector: DRAM & HBM Memory
ticker: "000660"
source: 'https://en.sedaily.com/business/2026/12/29/ai-chip-memory-demand-to-surge-35-fold-shifting-hbm-race-to'
source_type: news
propagated_to: ['000660', MRVL, AVGO, ANT, NBIS, NVDA, MU]
---

# AI Chip Memory Demand to Surge 35-Fold, Shifting HBM Race to Capacity

## Thesis Delta

Counterpoint's forecast links a much larger custom-ASIC inference market to a loss of HBM leadership for [[Theses/000660 - SK Hynix]]: analyst consensus recorded in our thesis expects much higher 2027 HBM prices, from 50–90% (Omdia) to 2–2.2 times the prior level (Bernstein) → this source implies that most 2028 custom-ASIC memory bits will still be HBM3E, at 56.3%, while Samsung takes first place in overall 2027 shipments, so the durability of those price increases beyond 2027 depends on whether hyperscalers keep paying a premium once HBM3E becomes the volume product for their own accelerators. The share forecast repeats the 21 December estimate already recorded in the thesis; the incremental evidence is how long older HBM generations may remain the main product sold into hyperscalers' own accelerators.

Conviction-trigger touch: related to, but not a direct touch on, the registered HIGH, LOW or CLOSE conditions, none of which fires; details are in Contradiction Check below.

## Summary

Seoul Economic Daily reported on 29 December 2026 that Counterpoint Research expects competition between Samsung Electronics and SK hynix to broaden from bandwidth to capacity per stack, because next-generation AI chips will be used mainly for inference and inference retains a key-value (KV) cache, the stored intermediate results of earlier conversation turns, which grows as the conversation continues. Counterpoint projects memory demand from big technology companies' custom AI chips (ASICs) in 2028 at 35 times the 2024 level, and argues that HBM5 designs therefore need to raise both transfer speed and capacity, rather than competing on speed alone.

CHOSUNBIZ, reporting the same 29 December outlook ahead of CES 2027 (6–9 January 2027 in Las Vegas), specifies that the 35-fold figure is HBM measured in bits, reiterates an estimate Counterpoint made in March, and compares it with an expected increase of nearly fivefold in average HBM capacity per AI server ASIC between 2024 and 2028. Together those figures imply that most of the growth comes from the number of accelerators deployed, roughly sevenfold if average capacity rises five times, with the remainder from additional memory on each chip. Capacity per stack can rise either through denser DRAM chips or through more layers, which gives suppliers two routes to the same customer requirement.

Neither report gives absolute bit volumes, prices, or a split of ASIC customers by memory supplier, and CHOSUNBIZ dates the Samsung crossover forecast separately to 21 December 2026. Both articles relay the same Counterpoint work, so their agreement on the headline figures is not independent corroboration; the Seoul Economic Daily version is also an AI translation from Korean and cautions that translated quotations may differ from the original wording.

## Evidence

| Metric | Value | Basis and provenance |
|---|---|---|
| HBM demand for big-tech AI server ASICs, 2028 vs 2024 | 35× | Bit-based memory capacity; first projected in March 2026 [1×: Counterpoint Research] |
| Implied compound annual growth, 2024–2028 | ~143% | 35^(1/4) − 1 [est.] |
| Average HBM capacity per AI server ASIC, 2028 vs 2024 | Nearly 5× | March 2026 Counterpoint forecast [web: biz.chosun.com] |
| Implied increase in deployed ASIC units | Roughly 7× | 35 ÷ ~5, assuming total bits equal units × average capacity [est.] |
| 2028 ASIC HBM demand by generation | HBM3E 56.3%; HBM4 22.1%; HBM4E 15.6% | Bit shares [1×: Counterpoint Research] |
| Combined HBM4 and HBM4E; unspecified remainder | 37.7%; 6.0% | Neither report identifies the remaining generations [est.] |
| 2028 generation demand relative to all 2024 ASIC HBM | HBM3E ~19.7×; HBM4 ~7.7×; HBM4E ~5.5× | 35 × each generation's share [est.] |
| Samsung global HBM shipment share, 2026E → 2027E | 31% → 40%, +9 pp | Forecast dated 21 December 2026 [1×: Counterpoint Research] |
| SK hynix global HBM shipment share, 2026E → 2027E | 46% → 37%, −9 pp | Shipment share, not revenue share [1×: Counterpoint Research] |
| SK hynix lead over Samsung, 2026E → 2027E | +15 pp → −3 pp | Difference between reported shares [est.] |
| All other suppliers combined, 2026E and 2027E | 23% in both years | Residual after the two Korean suppliers [est.] |
| Market growth needed for SK hynix 2027 shipments to stay flat | ~24% | 46 ÷ 37 − 1 [est.] |
| CPUs' share of agentic AI workload latency | 50–90% | Brady Wang, Counterpoint associate director [1×: Counterpoint Research] |

- Counterpoint expects CES 2027 to concentrate on AI features that remain in use after the initial novelty, and says a single user request can trigger several rounds of inference, which would make frequency of AI use as relevant to chip suppliers as the number of devices shipped.
- Where separate accelerators process the user's question and generate the answer, a longer conversation also increases the data transferred between those accelerators, adding a communication requirement to the storage requirement.
- For agentic AI, which carries out multi-step tasks for users, Counterpoint expects cloud CPUs to take a larger role in exchanging data with external systems and ordering tasks while GPUs run the language model, making the CPU-to-GPU ratio a determinant of system performance.
- Counterpoint expects buyers to judge AI chips increasingly by the cost of completing a task, alongside computing performance, which puts the price of additional HBM capacity into the same calculation as the capacity itself.

## Portfolio Implications

For our Full position in SK hynix ([[Live Portfolio]]), the forecast supports continued growth in absolute HBM volume even as the company loses the lead: SK hynix needs global HBM shipments to rise by about 24% in 2027 to offset the decline from 46% to 37%, and anything above that leaves it shipping more than in 2026. Samsung's gain is exactly equal to SK hynix's loss, with every other supplier's combined share unchanged at 23%, so this particular forecast describes a direct transfer of business between the two Korean manufacturers rather than a broad dilution among several competitors. The size of the swing, 18 percentage points in the gap between them, still matters for negotiations, because a customer with two suppliers capable of taking a large allocation can resist the premium SK hynix earned when it had the preferred product.

The generation mix limits how much of the custom-ASIC growth we should model as demand for the newest and presumably highest-priced HBM. HBM3E at more than half of 2028 bits still represents a very large business, almost 20 times the entire 2024 ASIC HBM market, but a mature generation that several suppliers can manufacture gives hyperscalers more room to compare offers on cost per bit. The relevant test for each wafer is therefore the contribution from selling HBM3E into custom accelerators against selling the same dies into newer HBM or conventional server DRAM, particularly where customers ask for more capacity and the supplier has to decide between denser dies and taller stacks.

Medium holding [[Theses/MRVL - Marvell Technology]] participates in the same custom-accelerator expansion through packaging and integration for hyperscaler ASICs, although Counterpoint attributes none of the growth to a specific design partner. Marvell is recorded as the second-tier custom-silicon supplier behind [[Theses/AVGO - Broadcom]], and a preference for HBM3E could lower the memory cost of a finished ASIC system without telling us whether the design win goes to Marvell. The additional traffic between accelerators that split prompt processing from token generation is a second, indirect route by which inference could increase demand for the interconnect products sold by both companies.

For [[Theses/ANT - Anthropic]] and [[Theses/NBIS - Nebius Group]], which consume rather than manufacture HBM, greater memory capacity per accelerator can support longer conversations and multiple inference rounds, while a cheaper, older generation of memory would help reduce the cost of completing each task. That benefit is conditional on supply and pricing, neither of which these reports disclose. The same caution applies to [[Theses/NVDA - Nvidia]]: custom ASICs can take inference workloads away from merchant GPUs while still buying HBM, so SK hynix's end demand is less dependent on Nvidia retaining its accelerator share, but the memory supplier then faces large cloud customers that design their own chips. [[Theses/MU - Micron Technology]] remains the third supplier against which to compare actual 2027 allocations.

The CPU discussion also extends demand beyond HBM. If agentic workloads spend much of their elapsed time waiting on CPUs to coordinate tasks and retrieve external data, a higher ratio of CPUs to GPUs would increase the installed base of servers using conventional host memory, which matters because conventional server DRAM is the larger revenue pool in our SK hynix valuation ([[Sectors/DRAM & HBM Memory]], [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]). Counterpoint supplies no forecast here for the actual CPU-to-GPU ratio, so we would treat this as a mechanism to check rather than a volume estimate.

## Contradiction Check

- **Share risk, [[Theses/000660 - SK Hynix]] §Risks and §Bear Case:** The Samsung crossover is consistent with the risk added on 22 December ([[Research/2026-12-22 - 000660 MU - Samsung to Overtake SK Hynix with 40 Percent HBM Shipment Share - news]]) and should not be counted as a second, independent deterioration. The sector note [[Sectors/DRAM & HBM Memory]] asks whether HBM prices can remain flat or rise while one vendor loses at least five percentage points of share; Counterpoint now forecasts a nine-point shipment-share loss, which makes realised HBM pricing through 2027 the observation that decides whether Samsung is gaining share through better products or through price competition.
- **Custom HBM, §Key Non-consensus Insights (insight 3):** The growth of hyperscaler-designed ASICs enlarges the set of customers for whom customisation can either extend SK hynix's lead or create a common interface that Samsung and Micron can also supply. A 2028 mix dominated by HBM3E makes the second outcome easier to imagine if buyers prioritise cost per completed task, whereas a paid custom HBM4E win in the H1 2027 window listed under §Catalysts would show that at least some of these customers still pay for supplier-specific engineering. Trainium4 production sourcing in H2 2027 through 2028 remains a concrete test of that distinction.
- **Inference demand, §Bull Case versus §Bear Case:** Growing KV caches support the bull case that production inference spreads across many workloads and keeps cloud customers competing for memory. The bear case records customers concentrating on shorter 8-layer, 32GB HBM4E stacks, considering even fewer layers, and moving less frequently accessed data to SSDs. Both can hold across different workloads: capacity can become decisive for HBM5 while near-term buyers economise on HBM per accelerator. Memory history also gives a base rate ([[Generalist - Overview]] [G-10]) in which rapid growth in bit demand attracts supply and eventually lowers price per bit, a question for [[Macro & Technology/Sustainability of AI Capex]]. If the 2027 and 2028 deployments show falling memory content per accelerator alongside lower HBM3E prices, we would reject the favourable reading of the 35-fold demand forecast.
- **§Conviction Triggers:** The LOW condition requires Samsung HBM4 to capture more than 35% of Nvidia's Rubin allocation in Q3–Q4 2026 and realised HBM pricing to decline more than 10% year on year in H1 2026; a 2027 global shipment forecast measures neither. The CLOSE condition requires a hyperscaler-qualified CXMT HBM product by end-2028 and Samsung HBM5 hybrid-bonding yield above 70% at 16-high by mid-2027; Counterpoint's mention of HBM5 concerns capacity requirements and gives no Samsung yield. The HIGH condition depends on Rubin allocation, sole-source HBM4E, bonding qualification and materials contracts, none of which is addressed. Directionally, the repeated share forecast favours retaining the current low conviction under the forward review test, which requires two consecutive quarters of trailing Samsung in worldwide HBM revenue and a common customer accepting Samsung at the same speed and stack height.
- **Mental models:** No new trigger beyond those already recorded. Generalist [G-14] (Jevons paradox) is a possible extension if buyers judge chips by cost per completed task and cheaper inference then generates enough additional requests to absorb the extra memory bits; we would need evidence on usage and realised prices before adding it. Existing Industry - Semiconductors #8 (architecture transitions) already covers the shift of attention from transfer speed toward stack capacity and CPU coordination.

## Source Excerpts

> "As AI inference services grow in scale, memory capacity is becoming increasingly important. With the HBM5 generation, we need to consider not only increasing transfer speeds but also the memory capacity of each stack." (Neil Shah, Counterpoint Research, as reported by CHOSUNBIZ)

> "CPUs account for 50~90% of the total latency of agentic AI workloads. As AI services involve multistep inference and task coordination, the ratio of CPUs to GPUs will become a key factor to watch for its effect on system performance." (Brady Wang, Counterpoint Research, as reported by CHOSUNBIZ)

Also reported by:
- [CHOSUNBIZ, 29 December 2026](https://biz.chosun.com/en/en-it/2026/12/29/RQNNGEIBS5EEZK57Q6LKJ73I74) (supplementary full text used for this note)
- [Longbridge](https://longbridge.com/en/news/309999106)
