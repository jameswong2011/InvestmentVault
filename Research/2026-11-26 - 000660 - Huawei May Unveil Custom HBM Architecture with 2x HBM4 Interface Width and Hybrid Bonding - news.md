---
date: 2026-11-26
tags: [research, memory, hbm, china-semis, ai-compute, 000660, MU, NVDA]
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://trendforce.com/news/2026/11/26/news-huawei-reportedly-set-to-unveil-custom-hbm-architecture-with-twice-hbm4s-interface-width-and-hybrid-bonding'
source_type: news
propagated_to: ['NVDA', '000660', 'AMAT', 'BESI', 'MU']
---


# Huawei May Unveil Custom HBM Architecture with 2x HBM4 Interface Width and Hybrid Bonding

## Thesis Delta

Consensus treats Chinese HBM as a distant, low-end threat: CXMT trails by generations, so the Huawei Ascend ramp is either a grey-market demand leak or irrelevant to SK Hynix's moat. This source changes the *direction* of the threat more than its timing. Huawei is not copying the JEDEC roadmap. Its ISSCC 2027 paper describes a 4096-bit, 64-channel HBM with an integrated controller, stacked by five-layer wafer-to-wafer (W2W) hybrid bonding instead of TSV and micro-bump stacking. That is twice HBM4's 2048-bit width, using a bonding step Samsung and SK Hynix have pushed back to 16-high HBM4E at the earliest. The non-consensus read cuts both ways for [[Theses/000660 - SK Hynix]]. (1) China is building an architectural workaround to its equipment limits, not a process catch-up. Seoul National University's Choi Jae-hyuk says this lack of equipment access is what pushes Chinese firms toward hybrid bonding and LogicFolding. So the "they're three nodes behind" defence weakens over a 2028+ horizon. (2) In the near term the same reporting confirms the opposite. The Information (via KOCPC) says Huawei told customers its flagship Ascend 960DT, shipping Q1 2027, will use "a significant proportion" of Samsung and SK Hynix HBM, reportedly sourced through grey-market channels at several times overseas prices. Self-developed HBM is a post-2027 option, not a 2027 substitute. No conviction trigger is touched. This is a watch item for the moat leg, flag only.

## Summary

TrendForce (26 Nov 2026) aggregates Chinese and Korean coverage of the preliminary ISSCC 2027 agenda, released by IEEE on 23 November. Citing STAR Market Daily and ITHome, it reports that Huawei will present a custom HBM design with 64 channels, a 4096-bit interface and five-layer W2W hybrid bonding, with memory controllers integrated into the stack. Its frame is Huawei's push into 3D integration. Huawei already ships self-developed HBM in the Ascend 950 series: the 950PR has 128GB at 1.6TB/s and the 950DT has 144GB at 4TB/s. Quoting EE Times China, TrendForce says the industry is exploring 4096 I/Os for future HBM generations. That would shrink interconnect pitch enough to make hybrid bonding essential. Samsung and SK Hynix have both delayed hybrid bonding because JEDEC relaxed stack-thickness limits, so it is now expected first in 16-layer HBM4E at the earliest. Sisa Journal adds that Huawei's W2W method bonds whole wafers rather than individual dies. That allows vertical interconnect across several circuit layers but demands very tight wafer alignment and uniform bond quality. CXMT is also on the agenda, with a 32Gb DDR5 die at 9.2Gb/s per pin built with vertical surrounding-gate transistors and W2W hybrid copper bonding. Professor Choi frames all of this as a response to restricted equipment access: no immediate commercial threat, but vertical-integration know-how could give a long-term edge. Huawei has four papers in the programme, including a LogicFolding flagship mobile SoC. All four are scheduled for 16 February 2027, at a conference running 14–18 February in San Francisco.

KOCPC (27 Nov 2026), the second source, adds the spec context and the commercial counterweight. It sets Huawei's design against JEDEC JESD270-4. HBM4 is 2048 bits, at most 8Gb/s per pin and 2TB/s per stack, with 32 channels each split into two pseudo-channels. HBM3 is 1024 bits across 16 channels. KOCPC links the wider bus to Ascend 960's 9.6TB/s package bandwidth, which exceeds the 8TB/s of Nvidia's B300. It also warns that bus width is not bandwidth, because per-pin rate and controller design matter too. Everything public so far is at paper-title level, with no yield, manufacturer or production path. KOCPC calls the current product HBM "third generation": HiBL 1.0 on the 950PR and HiZQ 2.0 on the 950DT, the latter close to the H200's 4.8TB/s. It recaps the Huawei Connect roadmap from 17 September 2026. The 960DT (2 PFLOPS FP8, 4 PFLOPS FP4, up to 288GB HBM, 9.6TB/s) moves three quarters early to Q1 2027. The 960PR follows in Q3 2027, then the 970 in 2028 and the 980 in 2029. The 970 targets 14.4TB/s, against Rubin's 22TB/s. KOCPC's main point is that Huawei has never said who manufactures HiBL or HiZQ, and The Information reports the 960DT still leans heavily on Samsung and SK Hynix HBM bought through grey channels. Its conclusion: self-developed HBM is "a bargaining chip that can only be cashed in after 2027."

KOCPC also sets the story against the memory-cycle debate. Jim Handy (Objective Analysis) argues that hyperscaler capex near 40% of revenue is temporary, that prices revert to 2024 levels, and that gross margins could fall from above 80% to near zero within about two quarters. Over the past three months Samsung is down about 33% and SK Hynix about 34%. Daeye Securities stress-tests memory price declines of 10–70% and finds both firms still profitable even at −70%. KOCPC points out that the model holds 20% shipment growth and HBM profit fixed, which contradicts a 70% price fall. In KOCPC's framing, in-house HBM is Huawei's way out of choosing between a demand crash and permanent scarcity. Finally, it argues that once bandwidth reaches the 8–10TB/s range, memory stops being the weakest link in Chinese AI compute and scale-out interconnect becomes the binding constraint. On that view the value of self-developed HBM is control of supply, not benchmark numbers.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Huawei custom HBM interface | 4096-bit / 4096 DQ pins, 64 channels | [2 sources: STAR Market Daily via TrendForce; KOCPC from ISSCC title] |
| Stacking method | 5-layer W2W hybrid bonding, controller integrated in stack (replaces TSV) | [2 sources] |
| JEDEC HBM4 (JESD270-4) | 2048-bit, ≤8Gb/s/pin, ≤2TB/s/stack, 32 channels × 2 pseudo-channels | [1×: KOCPC] |
| JEDEC HBM3 | 1024-bit, 16 channels × 64-bit | [1×: KOCPC] |
| Ascend 950PR HBM (HiBL 1.0) | 128GB, 1.6TB/s | [2 sources] |
| Ascend 950DT HBM (HiZQ 2.0) | 144GB, 4TB/s (vs H200 4.8TB/s) | [2 sources] |
| Ascend 960DT | 2 PF FP8 / 4 PF FP4; up to 288GB HBM; 9.6TB/s; Q1 2027 (3 quarters early) | [1×: KOCPC, citing Huawei Connect 17 Sep 2026] |
| Ascend 960PR | 2 PF FP8 / 8 PF FP4; Q3 2027 (1 quarter early) | [1×: KOCPC] |
| Ascend 970 / 980 | 2028 / 2029; 970 targets 14.4TB/s vs Rubin 22TB/s | [1×: KOCPC] |
| B300 memory bandwidth (comparison) | 8TB/s | [1×: KOCPC] |
| 960DT HBM sourcing | "Significant proportion" Samsung + SK Hynix HBM | [1×: The Information via KOCPC] |
| Grey-market HBM price | Several times overseas price | [1×: The Information via KOCPC] |
| Samsung / SK Hynix hybrid bonding timing | Delayed; 16-high HBM4E at earliest | [1×: EE Times China via TrendForce] |
| CXMT ISSCC paper | 32Gb DDR5, 9.2Gb/s/pin, VGAA + W2W hybrid Cu bonding | [1×: TrendForce] |
| Huawei ISSCC papers | 4 accepted; all presented 16 Feb 2027 | [2 sources] |
| ISSCC 2027 | San Francisco, 14–18 Feb 2027; draft programme released 23 Nov 2026 | [2 sources] |
| Samsung / SK Hynix 3-month share move | ~−33% / ~−34% | [1×: KOCPC] |
| Daeye stress test, −70% memory price | Samsung OP KRW 81.5T; SK Hynix OP KRW 85.4T | [1×: KOCPC] |
| Daeye stress test, −10% memory price | Samsung OP KRW 605.2T; SK Hynix OP KRW 438T | [1×: KOCPC] |
| Handy cycle view | GM >80% → near zero within ~2 quarters if past cycles repeat | [1×: Korea Times via KOCPC] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]], HBM competitive moat (technology lead + qualification lock-in):** this **mildly challenges** the long-dated part of the moat. The usual framing measures China's HBM threat by CXMT's process gap on TSV-stacked HBM3/3E. Huawei is attacking along a different axis: interface width, controller integration and W2W bonding. On that axis the leaders are *deliberately later*, since Samsung and SK Hynix pushed hybrid bonding to 16-high HBM4E. If a domestic fab can make a wide-and-slow, wafer-bonded stack at acceptable yield, Ascend could reach H200- to B300-class package bandwidth without leading-edge DRAM cells. That would wall off the Chinese AI accelerator market from Korean HBM after 2027. Nothing here proves yield or capacity. KOCPC is explicit that the facts end at paper titles, and five-layer W2W is called "even more complex" than standard wafer bonding.
- **Same thesis, near-term demand:** this **supports** it. The 960DT, Huawei's Q1 2027 flagship, reportedly still relies heavily on Samsung and SK Hynix HBM, despite US controls since December 2024 and BIS guidance treating any Ascend use as a violation. That is leakage demand at several times list price. It is reputational and regulatory risk for SK Hynix, not a revenue line it can count on. It also means the 2027 Chinese AI build still uses Korean memory. The substitution clock starts no earlier than the Ascend 970 generation in 2028.
- **Hybrid bonding timing (equipment read-across):** this is an **open question** for the WFE and back-end names. The TrendForce/EE Times claim that the Korean leaders delayed hybrid bonding because thickness rules were relaxed matches the TSV + MR-MUF incumbency that favours SK Hynix through HBM4. A Chinese W2W-first path would create bonding-tool demand outside the Korean roadmap, relevant to [[Theses/BESI - BE Semiconductor Industries]] and [[Theses/AMAT - Applied Materials]]. Export controls may cap that, and the source names no tool vendors.
- **[[Theses/MU - Micron Technology]]:** the same moat read applies, with less direct China exposure. No new datapoint.
- **[[Theses/NVDA - Nvidia]]:** the 960DT at 9.6TB/s beating B300's 8TB/s is a headline spec comparison, but the 970 target (14.4TB/s) still trails Rubin (22TB/s). The source does not change the China-zero assumption in Nvidia's data-center guide.
- **Cycle overlay ([[Sectors/DRAM & HBM Memory]]):** the Handy and Daeye material is commentary KOCPC reuses, not new evidence. KOCPC itself shows the Daeye model is internally inconsistent. Low signal for the cycle debate.
- **Honest signal level:** this is a conference-abstract story. The primary facts are a paper title and roadmap specs Huawei already disclosed in September. What is new is the 4096-bit / five-layer W2W architecture, plus the clearest reporting yet that Huawei's "self-developed" HBM sits alongside heavy Korean HBM use in the current generation.

## Mental-model triggers

- Moat-durability lens: an incumbent's technology lead gets bypassed along an axis it chose to defer (hybrid bonding), not overtaken on its own axis. The observable is ISSCC 2027 paper detail (16 Feb 2027) on yield, bonding pitch and per-pin rate, then any disclosure of who manufactures HiBL/HiZQ.
- Constraint-driven innovation: equipment denial pushing China toward architectural workarounds (hybrid bonding, LogicFolding), per Choi Jae-hyuk.

## Portfolio Impact

- **000660 (held):** no change to 2027. The Ascend 960DT reportedly still consumes SK Hynix and Samsung HBM. The 2028+ China-AI share assumption now carries an architectural substitution risk worth tracking. Watch ISSCC on 16 Feb 2027 and any BIS action on grey-market HBM flows, since that is regulatory exposure for the leakage demand.

## Source Excerpts

> "Huawei will present a custom HBM design featuring 64 channels, a 4096-bit interface, twice the 2048-bit width of the HBM4 standard, and five-layer wafer-to-wafer (W2W) hybrid bonding." (TrendForce, citing STAR Market Daily)

> "Samsung Electronics and SK hynix have both delayed its adoption due to relaxed thickness requirements, with the technology expected to debut in 16-layer HBM4E at the earliest." (TrendForce, citing EE Times China)

> "Huawei has told some customers that its flagship Ascend 960DT will use a significant proportion of HBM manufactured by Samsung and SK Hynix." (KOCPC, citing The Information)

> "Self-developed HBM is a bargaining chip that can only be cashed in after 2027; in the current batch of chips, Huawei is still buying memory from Samsung and SK Hynix." (KOCPC)

Second source (included in source_words): https://en.kocpc.com.tw/archives/28300. TrendForce's underlying citations (STAR Market Daily, ITHome, EE Times China, Sisa Journal) and The Information (via KOCPC) were not read directly.
