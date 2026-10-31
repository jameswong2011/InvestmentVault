---
date: 2026-10-28
tags: [research, daily-intel-triage, news, DRAM & HBM Memory, Compute & AI Compute Accelerators, 000660, NVDA, DRAM, HBM4, HBM4E, Rubin-Ultra, 8-Hi]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/'
source_type: news
propagated_to: ['000660', 'NVDA', '6857']
---

<!-- vault_filename: 2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news.md -->
<!-- secondary sources used: https://zdnet.co.kr/view/?no=20261026115227 (ZDNet Korea original, 26 Oct 2026 14:21 KST, Jang Gyeong-yun; adds the H2'26 slip, parts/materials prep and the 'easier than 12-Hi' qualification quote); https://wccftech.com/samsung-sk-hynix-downgraded-hbm4-q2-2027-nvidia-rubin-ultra/ (26 Oct; 35% 'Questionable' rumour rating, Rubin Ultra dual-die and rack-cost context). Bandwidth derate already ingested: see 2026-10-26 Vera Rubin note linked below. -->

# NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%

## Thesis Delta
Consensus, including the vault's own October chain ([[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]] and [[Research/2026-10-08 - 000660 NVDA DRAM - Samsung 12-Hi HBM4E Reportedly Passes Nvidia Qual - news]]), treats 12-Hi qualification as the gate that decides HBM share, with 12-Hi HBM4E on Rubin Ultra as the generation where [[Theses/000660 - SK Hynix]] can re-earn a premium; ZDNet Korea (26 October, relayed by TrendForce on 27 October) reports instead that Nvidia began talks in 3Q26 to move Rubin Ultra to a mix of 8-Hi HBM4 and 8-Hi HBM4E, that Samsung and SK hynix are targeting 8-Hi mass shipments from 2Q27, and that the 8-Hi parts need a separate Nvidia qualification even though both suppliers already hold 12-Hi HBM4 qualification, so the contest for 2027 Rubin Ultra sockets moves to a new and easier gate where neither incumbent starts ahead and where yield, stacking throughput and delivery reliability, not stack height or pin speed, set share. As such the 12-Hi HBM4E premium that the thesis's → HIGH leg 2 ('HBM4E samples qualify sole-source') leans on is deferred for the volume Rubin Ultra SKUs, which is evidence-touched in the LOW direction for that leg (already scored partial after the Samsung HBM4E report), while → LOW (Samsung >35% of the first two Rubin HBM4 quarters) and → CLOSE are not touched because this concerns 2027 Rubin Ultra, not 2026 Rubin allocation. For [[Theses/NVDA - Nvidia]] the read is the Damnang 'volume unlock' (more GPUs per scarce HBM bit) now carrying a supplier-side date, which the market has not separated from the 26 October bandwidth-derate headline. Flag only: no conviction or status change.

## Summary
TrendForce bundles two Nvidia memory changes under one headline, and only the first is new to the vault. The bandwidth derate on Vera Rubin (per-GPU HBM4 22 → 19.2 TB/s, NVLink 6 3.6 → 3 TB/s, HGX NVL8 down up to 26%, edited between 1 and 11 September) was ingested on 26 October in [[Research/2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news]], so this note treats it only where TrendForce adds something, which is the per-pin arithmetic from Economy Tribune and IT Home's line on Vera CPU memory. The new story is the stack-height change on Rubin Ultra. According to ZDNet Korea's own reporting, 8-Hi HBM4 was not in Nvidia's supply plan at all until discussions became serious in 3Q26, when Nvidia changed its HBM loadout strategy for Rubin Ultra, which had been slated to carry 12-Hi HBM4E; Nvidia is now strongly considering fitting 8-Hi HBM4 and 8-Hi HBM4E in parallel, which ZDNet interprets as a response to 12-Hi HBM4 and HBM4E stacks causing supply problems through worse heat and lower yields. A source familiar with the matter told ZDNet that Nvidia will mix the two 8-Hi parts depending on the scale of the Rubin Ultra 'NVL' rack, and that while 12-Hi HBM4 is the main product through this year, the 8-Hi share will expand sharply from the middle of next year.

The supplier side of the ZDNet story carries the qualification angle. Samsung and SK hynix have set their 8-Hi HBM4 mass-shipment target for Nvidia at around 2Q27, are securing the parts and materials needed to build 8-Hi stacks, and are preparing quality tests, because their completed 12-Hi HBM4 qualification does not carry over and the 8-Hi products need separate certification. A second source told ZDNet that some had expected 8-Hi HBM4 supply as early as 2H26 on the back of the Korean makers' early preparation, but the schedule has slipped somewhat; the same source said that because 8-Hi certification is easier than 12-Hi, further surprises are unlikely. TrendForce adds its own economics: 8-Hi uses fewer DRAM dies per stack, lowering cost per stack and the GPU bill of materials, and lets the same HBM bit output serve more GPUs, so with HBM supply still tight it expects many GPU and ASIC vendors to prioritise evaluating 8-Hi in 2027. It extends the shift beyond Nvidia by citing Economy Tribune, which relays Daishin Securities that Anthropic's in-house AI chip could also use 8-Hi HBM4, raising the prospect of Samsung supplying both the foundry service and the memory for that project.

Wccftech's relay of the same ZDNet report rates the rumour 35% ('Questionable', timeline 2/5), stresses that Nvidia is reviewing the mixed configuration as a likely option rather than a final decision, and notes that 12-Hi HBM4 and HBM4E are not excluded from Rubin Ultra. It recalls that Rubin Ultra was already scaled back to a dual-die design on supply-chain concerns and that its earlier estimate put a Rubin Ultra rack at about $21M with HBM4E at about $1.5M per unit, a figure it expects 8-Hi to reduce. On the bandwidth side, TrendForce relays Economy Tribune's point that Samsung and SK hynix have both disclosed 11.7 Gbps per pin for HBM4 (Samsung up to 13 Gbps) and Micron above 11 Gbps, about 3.0 TB/s per stack for the Korean pair and above 2.8 TB/s for Micron, while eight 36 GB stacks per Rubin GPU need only about 10.7 Gbps for the original 22 TB/s and about 9.4 Gbps for the revised 19.2 TB/s; IT Home's read is that the lower bar lets more HBM4 parts qualify for Rubin and lifts usable output, and it also reports Nvidia changed the Vera CPU memory spec from a fixed 1.5 TB of LPDDR5X per chip to 'up to 1.5 TB'.

## Evidence

**Rubin Ultra stack-height shift (new)**

| Item | Figure / claim | Provenance |
|---|---|---|
| Original Rubin Ultra HBM plan | 12-Hi HBM4E | [2 sources: zdnet.co.kr, trendforce.com] |
| Reported new plan | 8-Hi HBM4 + 8-Hi HBM4E mixed by NVL rack size; 'strongly considering', not final | [1×: ZDNet Korea, relayed by TrendForce and Wccftech] |
| Talks began | 3Q26 (8-Hi absent from prior plan) | [1×: ZDNet Korea] |
| 8-Hi mass-shipment target, Samsung and SK hynix | ~2Q27 | [1×: ZDNet Korea] |
| Earlier expectation | 2H26, slipped | [1×: ZDNet Korea, anonymous source] |
| 12-Hi HBM4 Nvidia qualification | completed by both Samsung and SK hynix | [1×: ZDNet Korea] |
| 8-Hi qualification | separate certification required; described as easier than 12-Hi | [1×: ZDNet Korea, anonymous source] |
| Mix outlook | 12-Hi HBM4 main in 2026; 8-Hi share up sharply from mid-2027 | [1×: ZDNet Korea] |
| Stated cause | heat and lower yields in 12-Hi HBM4/HBM4E | [1×: ZDNet Korea, interpretation] |
| Rumour rating | 35% 'Questionable', timeline 2/5 | [web: wccftech.com] |
| Rubin Ultra rack cost (prior estimate) | ~$21M; HBM4E ~$1.5M per unit | [1×: wccftech.com] |
| Anthropic in-house chip | could use 8-Hi HBM4; Samsung foundry plus memory possible | [1×: Daishin via Economy Tribune, relayed by TrendForce] |

**Stack arithmetic (vault estimates, not source claims)**

| Item | Figure | Provenance |
|---|---|---|
| HBM4 core-die capacity (36 GB ÷ 12) | 3 GB | [est.] |
| 8-Hi HBM4 stack capacity | 24 GB (−33% vs 12-Hi) | [est.] |
| Rubin Ultra 8-Hi working spec | ~192 GB per GPU | [1×: Damnang via [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]] |
| Implied stacks per Rubin Ultra GPU at 192 GB | 8 | [est.] |
| Stacking-count output sensitivity, 12-Hi → 8-Hi | up to ~1.63× | [1×: Damnang via vault note] |
| Supplier HBM revenue vs planned 4E at 50% / 60% price | ~81.5% / ~98% | [1×: Damnang via vault note] |

**Bandwidth arithmetic (adds to the 26 Oct note)**

| Item | Figure | Provenance |
|---|---|---|
| Disclosed HBM4 pin rate, Samsung and SK hynix | 11.7 Gbps (Samsung max 13 Gbps) | [1×: Economy Tribune, relayed by TrendForce] |
| Disclosed HBM4 pin rate, Micron | >11 Gbps | [1×: Economy Tribune] |
| Per-stack bandwidth | ~3.0 TB/s (Samsung, SK hynix); >2.8 TB/s (Micron) | [1×: Economy Tribune] |
| Pin rate needed for 22 TB/s, 8 stacks | ~10.7 Gbps | [1×: Economy Tribune] |
| Pin rate needed for 19.2 TB/s, 8 stacks | ~9.4 Gbps (TechPowerUp: 9.6 Gbps) | [1×: Economy Tribune; 1×: TechPowerUp via 26 Oct note] |
| 19.2 TB/s ÷ 8 stacks ÷ 2,048-bit interface | ~9.375 Gbps | [est.] |
| Vera CPU LPDDR5X | fixed 1.5 TB → 'up to 1.5 TB' | [1×: IT Home, relayed by TrendForce] |

## Contradiction Check
**Reconciles rather than contradicts [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]].** Counterpoint's October call was that most Vera Rubin products stay on 12-Hi HBM4, and ZDNet agrees that 12-Hi HBM4 is the main product through 2026; the disagreement is only about Rubin Ultra in 2027, which Counterpoint did not address. The vault should therefore stop treating the 12-Hi versus 8-Hi debate as one question, since the 12-Hi call holds for the 2026 Rubin ramp and the 8-Hi call applies to the 2027 Rubin Ultra ramp, consistent with [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]] and [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]], which had the 8-Hi 192 GB working spec from SemiAnalysis-side reporting; what ZDNet adds is the supplier calendar (2Q27) and the requalification step.

**Bears on [[Theses/000660 - SK Hynix]] Key Non-consensus Insight #2 and Conviction Trigger → HIGH leg 2.** Insight #2 already carries the Damnang read that if 8-Hi life extends, yield, capacity and supply stability outweigh 12-Hi and 16-Hi qualification as the near-term competitive axis, and this source supports that sentence with a dated supplier plan. Analysis, not a source claim: a separate and easier 8-Hi qualification for both makers resets the gate that produced the Samsung share-shock reconstruction in [[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]], and combined with the lower Rubin pin bar (~9.4 Gbps against 11.7 Gbps disclosed by both Korean makers) it removes two of the gates on which Samsung's reported 'speed headroom' premium rested ([[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]]), which cuts both ways for SK hynix: its 1b/12nm stack is less disadvantaged, but its MR-MUF tall-stack expertise also matters less at 8-Hi, so 2027 share becomes a question of qualifying the most 8-Hi stacks at yield, with Samsung's HBM4 capacity build and 2027 bookings ([[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]]) pointing the other way. The Anthropic line is a small negative for 000660 if a Samsung turnkey foundry-plus-memory offer wins that socket, but it is a single broker view relayed second-hand and does not name volumes.

**Bears on [[Theses/NVDA - Nvidia]] Risk #4 (HBM supply constraints).** The source supports the risk's mechanism and the response to it: Nvidia is again resizing memory to the supply that qualifies (the Rubin bandwidth bar and the Rubin Ultra stack height both moved down in the same quarter), which protects unit volume at the cost of per-GPU capacity. The Wccftech rack figures imply a lower memory bill per Rubin Ultra rack, which is margin-supportive for Nvidia if HBM prices step up in 2027 as [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]] relays; this is analysis, not a source claim. NVDA has no `## Conviction Triggers` section to touch.

**DRAM sleeve via [[Sectors/DRAM & HBM Memory]].** The 10 October fear chain (8-Hi frees wafers, commodity DRAM loosens) does not follow from this source under a sold-out market, because TrendForce frames 8-Hi as a way to serve more GPUs from the same bits, not to buy fewer bits; the bit-demand driver becomes GPU count, which Nvidia is trying to raise. The Vera CPU 'up to 1.5 TB' LPDDR5X wording is the only direct commodity-DRAM content cut in the article and carries no volume figure. Weak sector match, not in the source: [[Theses/6857 - Advantest]], since more and shorter stacks per bit mean more HBM test inserts.

**What would break this read.** (1) Nvidia or a second outlet confirms Rubin Ultra keeps 12-Hi HBM4E as the volume SKU; (2) 8-Hi qualification slips past 2Q27 or one supplier fails it, which would turn the 'easier gate' into a share event; (3) SK hynix or Samsung guidance shows 2027 HBM bit growth falling rather than unit-driven.

## What to Watch
- **SK hynix Q3 call (28 October):** any reference to 8-Hi HBM4 qualification, Rubin Ultra configuration, or 2027 HBM4 versus HBM4E mix.
- **Samsung Q3 call:** whether Samsung claims 8-Hi readiness or a foundry-plus-memory customer, which tests the Anthropic line.
- **Nvidia Q3 FY27 print (18 November):** Rubin Ultra memory configuration and timing commentary.
- **First report of an 8-Hi HBM4 qualification pass** at Nvidia by either Korean maker, and its order.
- **2027 HBM LTA pricing:** whether 8-Hi parts price on a die-count basis (Damnang's ~60% case) or a per-bit basis (~45% case).

## Source Excerpts
> "Originally expected to rely on 12-Hi HBM4E, the next-generation AI accelerator could instead adopt a mix of 8-Hi HBM4 and HBM4E, potentially easing supply constraints linked to thermal challenges and lower yields in 12-Hi stacks." TrendForce, 27 Oct 2026, citing ZDNet [web: trendforce.com]

> "ZDNet adds that although both Samsung and SK hynix have completed NVIDIA's qualification for 12-Hi HBM4, their 8-Hi products will require separate certification." TrendForce [web: trendforce.com]

> "These configurations also enable the same HBM bit output to support more GPUs. Given the ongoing tight HBM supply, 8-Hi setups are expected to be a priority for evaluation by many GPU and ASIC vendors in 2027." TrendForce [web: trendforce.com]

> A second source told ZDNet that supply had been expected from 2H26 but 'the schedule has slipped somewhat', adding that 'because 8-Hi certification is easier than 12-Hi, the chance of further variables is low' (translated). ZDNet Korea, 26 Oct 2026 [web: zdnet.co.kr]

> "Economy Tribune, citing Daishin Securities, suggests Anthropic's in-house AI chip could also feature 8-Hi HBM4, raising the prospect of Samsung supplying both foundry services and memory for the project." TrendForce [web: trendforce.com]
