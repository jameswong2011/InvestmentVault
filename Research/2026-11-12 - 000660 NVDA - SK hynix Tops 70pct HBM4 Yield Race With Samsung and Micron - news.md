---
date: 2026-11-12
tags: [research, semiconductors, DRAM, HBM, 000660, NVDA]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://biz.chosun.com/en/en-it/2026/11/12/7XTICBS4V5BJPD4IYCNFKP7DWE'
source_type: news
propagated_to: [000660, NVDA]
---

<!-- vault_filename: 2026-11-12 - 000660 NVDA - SK hynix Tops 70pct HBM4 Yield Race With Samsung and Micron - news.md -->

# SK hynix tops 70% HBM4 yield, sharpening race with Samsung and Micron

## Thesis Delta

Consensus on [[Theses/000660 - SK Hynix]] reads "HBM4 yield above 70%, beat plan, targets raised" as proof that the 12-Hi Rubin supply worry is over and that SK hynix keeps its HBM3E-era lead. This source implies something narrower: the number is an unofficial industry figure on an undisclosed basis, it sits *below* the ~80% Samsung print reported in September and below the ~80% SKH figure the vault has carried since August, and the article itself says the contest has moved from performance qualification to a fight over yield and cost. On the reported numbers this is parity at best, not a widening lead, so it supports Insight #1's dual-source-at-parity path more than it rebuts it. Trigger touch (flag only): LOW leg (Samsung >35% of Rubin allocation) and HIGH leg 1 (SKH ≥60% Rubin share) are evidence-adjacent but **not touched**, because no allocation or share figure is given. CLOSE is not touched. Mental-model trigger: *definition risk / non-comparable metrics*. Yield numbers measured at different stages and times can't be ranked against each other.

## Summary

CHOSUNBIZ reported on 12 November 2026, citing the semiconductor industry, that SK hynix's sixth-generation HBM4 production yield has recently surpassed 70%. SK hynix does not officially disclose yield figures, and the article warns twice that HBM yield bases differ by manufacturing stage and measurement timing, so cross-company comparisons need care. The figure is anchored to management's 28 October third-quarter call, where SK hynix said HBM4 front-end and back-end yields were among the industry's best and had beaten the original plan, so internal targets were raised. Management gave no numbers on that call. The 70%+ leak is the first figure attached to those remarks.

The article's mechanism is cost, not just output. HBM4 stacks multiple DRAM dies vertically and doubles the interface to 2,048 bits versus HBM3E. Unlike standard DRAM, it passes through die fabrication, stacking, packaging and final test. A defect late in the flow writes off the cost already sunk in earlier steps, so lower yield means more production resources for the same good output and a higher unit cost. On the same calculation basis, going from 60% to 70% yield gives about 16.7% more good units from the same input. The article is clear that no single yield threshold defines mass-production stability. Real competitiveness depends on performance, manufacturing cost and customer requirements taken together.

The competitive framing is explicit. Better HBM4 yield directly strengthens SK hynix's supply position with AI-chip customers including Nvidia, where the key test is whether a vendor can meet performance and quality specs while delivering volume reliably. Samsung and Micron are both pushing HBM4. In September, industry views put Samsung's HBM4 production yield at around 80%, though the article again says that vendor figures can't be ranked. SK hynix won HBM3E, but the article says holding that position into HBM4 needs yield and capacity as well as performance. Initial mass-production yield and supply stability are named as the variables that will set future share.

The closing industry quote states the scope of the claim: for HBM4, Samsung and SK hynix have moved past meeting customers' performance requirements into a battle over mass-production yield and cost competitiveness, and the pace of yield improvement at each company will decide actual market share. Micron gets no figure and no detail beyond "stepping up." The article contains no allocation, pricing, stack-height (8-Hi vs 12-Hi) or customer-qualification data.

## Evidence

| Item | Fact | Tag |
|---|---|---|
| SK hynix HBM4 production yield | Recently **>70%**; not officially disclosed | [1×: biz.chosun.com citing industry] |
| Basis caveat | Yield basis varies by manufacturing stage; comparisons need caution | [web: biz.chosun.com] |
| Q3 call (28 Oct 2026) | HBM4 front- and back-end yields "among the industry's best"; beat original plan; internal targets raised; no figures | [web: biz.chosun.com]; [[Research/2026-10-28 - 000660 285A DRAM SNDK - SK hynix 3Q26 Business Results Record 104.6T Won Revenue 80pct Margin LTAs Over Half of 2027-28 Capacity - earnings]] |
| HBM4 interface | **2,048-bit**, double HBM3E's data lanes | [web: biz.chosun.com] |
| Yield arithmetic | 60% → 70% = about **+16.7%** good units for the same input (same basis) | [web: biz.chosun.com] |
| Samsung HBM4 production yield | About **80%** (industry views, September) | [1×: biz.chosun.com citing industry] |
| Prior vault SKH HBM4 figure | About **80%** headline stack yield (Aug 2026, Infostock Daily) | [1×: [[Research/2026-08-13 - MU - DDR HBM Yield vs Samsung SK Hynix Deep Dive]]] |
| Micron HBM4 yield | Not given | [web: biz.chosun.com] |
| Named customer | Nvidia (supply reliability) | [web: biz.chosun.com] |
| CHOSUNBIZ publication | 12 November 2026, 06:00 KST | [web: biz.chosun.com] |

## Contradiction Check

**[[Theses/000660 - SK Hynix]] Insight #1 (share erosion 62% → 45%, dual-source at parity once Samsung yield crosses 70%) and Risk #11 (Samsung ~80% golden yield): supported, not challenged.** The thesis's own condition, Samsung above 70%, has already been met on the reported numbers, and this article places SKH at >70% against Samsung at ~80%. Even with the article's basis caveats, the reported figures do not show an SKH yield lead. Do not read the "beat plan, raised targets" language as one.

**Risk #11a (Damnang 12-Hi SiP defect / 8-Hi mix shock): partially eased, not resolved.** A >70% production yield fits management's 28 Oct claim that 12-high shipments are on schedule, but the article doesn't say which stack height or which stage (die, stack, or post-SiP) the figure measures. That is exactly where the Damnang read ([[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]]) located the failure. It also leaves the 8-Hi requalification axis open ([[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]]).

**Data hygiene flag:** the vault's ~80% SKH HBM4 figure (Aug) and this >70% figure (Nov) are either on different bases or the earlier one was generous. `/sync` should not overwrite one with the other without labelling the basis.

**[[Theses/NVDA - Nvidia]]:** this is low signal. Two Korean suppliers at ≥70% yield helps Rubin HBM supply security and Nvidia's dual-source pricing leverage, which supports the supply-not-demand framing. It doesn't move the 18 Nov Q3 setup and doesn't revisit [[Research/2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news]]. **Weak match:** [[Theses/6857 - Advantest]] gets only the article's point that HBM defects at final test write off sunk cost. No tester data is given, so it is colour only.

## Source Excerpts

> "According to the semiconductor industry on the 12th, SK hynix's HBM4 Production yield recently surpassed 70%. However, SK hynix is not officially disclosing specific yield figures."

> "Under the same basis of calculation, lifting yield from 60% to 70% increases the number of good units secured with the same production input by about 16.7%."

> "For Samsung Electronics, industry views emerged in September that its HBM4 Production yield had climbed to around 80%."

> "For HBM4, both Samsung Electronics and SK hynix have moved beyond meeting customers' performance requirements to a battle to secure mass-production yields and cost competitiveness."
