---
date: 2026-11-19
tags: [research, semiconductors, ai-capex, hbm, semicap, neoclouds, NVDA, 000660, NBIS, LRCX, AMAT, KLAC, 6857, DRAM]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.htx.com/news/semianalysis-slashes-ai-compute-capex-forecast-again-2029-cu-6ZpLQh59'
source_type: news
propagated_to: [NVDA, '000660', NBIS, LRCX, AMAT, KLA, '6857', '2454', AVGO, AMD]
---

<!-- vault_filename: 2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news.md -->

# SemiAnalysis Slashes AI Compute Capex Forecast Again: 2029 Cut by 41%, 2030 Down to Only $923 Billion

## Thesis Delta

Consensus has been modelling AI accelerator capex as a curve that keeps climbing and crosses $1 trillion a year by 2029. The book's semis exposure is priced off that curve: Nvidia volume, HBM tightness at [[Theses/000660 - SK Hynix]], and wafer-area demand for [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]] and [[Theses/KLA - KLA Corporation]]. SemiAnalysis's 13 Nov model update says the curve stays roughly intact through 2026 and bends from 2027. The 2029 estimate is cut 41% ($1.352T → $796B), and the 2030 estimate is cut 40% ($1.531T → $923B). The cut is not uniform. Most of it is **price, not silicon**: 2030 dollar capex falls ~40%, but logic wafer area falls only ~15% and HBM bits only ~12%. The non-consensus read is that the dollar cut hits [[Theses/NVDA - Nvidia]] (shipments and Feynman ASP/markup) and HBM pricing hardest. It hits wafer-area-driven semicap and test least. Conviction-trigger touch (flag only, for `/sync`): NVDA's pricing-power and share assumptions, and 000660's HBM-pricing assumption. No status or conviction change implied.

## Summary

HTX Insights (byline "marsbit", published 17 Nov 2026) is a short secondary write-up of SemiAnalysis's latest model update; it is **not** the SemiAnalysis report itself, and SemiAnalysis's own note is subscriber-only and was not read. HTX reports SemiAnalysis's headline numbers: 2028 AI accelerator capex cut 28%, 2029 cut 41%, 2030 cut 40%, with 2030 falling from $1.531T to $923B (−$608B); cumulative 2026–2030 accelerator logic wafer area cut 17%, with Nvidia 66% of that reduction; 2028 HBM shipments cut 30%; 2030 accelerator power demand cut 34%; and Feynman ASP lowered from ~$110k to ~$78k and Feynman Ultra from ~$175k to ~$98k. HTX gives SemiAnalysis's three reasons. (1) Net-new ARR growth at frontier labs slowed in Q3, which raises the question of whether token revenue can cover compute cost. (2) Financing is tightening for projects that lack hyperscaler procurement commitments, which affects land, power and shells. (3) US regulatory and grid-connection constraints are delaying 5.8 GW of data centres due between H2 2027 and H1 2028. Everything else in the HTX piece is the outlet's own commentary, not SemiAnalysis's view. That includes the "limitless expansion narrative broken" framing, "early de-bubbling calibration", the claim that competition is moving from "who has capacity" to "who has better cost-effectiveness", the watch-list, and the closing advice to wait for capitulation and a possible "explosive rebound".

The HTX page is ~840 words of article body, so the more detailed vendor breakdown here comes from **one free full-text second source**: 36Kr's English edition of a 半导体行业观察 (Semiconductor Industry Observer) piece, also dated 17 Nov 2026. It walks through the same SemiAnalysis update. It dates the update to 13 Nov and gives the full old→new capex path: 2027 $770B → $627B (−19%), 2028 $1.054T → $758B (−28%), 2029 $1.352T → $796B (−41%), 2030 $1.531T → $923B (~−40%). That is about $1.6T less cumulative 2027–2030 spend than the prior model. It still has capex rising from $392B in 2026, though 36Kr (citing BigGo Finance) notes 2029 growth may be only ~5% y/y. 36Kr adds that SemiAnalysis treats the 5.8 GW delay as tied to US midterm-election regulatory factors, and **explicitly ranks slower revenue growth and tighter financing as the main drivers**, ahead of the grid and regulatory delays.

The mechanism SemiAnalysis proposes (per 36Kr) is mostly **deflation of the price stack**. A large part of the previously forecast spending growth, especially for 2027, came from memory price increases. As shipment forecasts come down, HBM supply and demand rebalance, so SemiAnalysis lowered its HBM price assumptions and passed the lower BOM cost through to every chip's ASP. For Nvidia from Feynman onward, it also cut the markup, because it believes Nvidia "needs to... accept lower gross margins to maintain competitiveness". That is why 2030 capex falls ~40% while logic wafer area falls only ~15% and HBM bits ~12%. 36Kr draws the semicap/packaging/test conclusion directly: a 40% capex cut "cannot be simply interpreted as a 40% reduction in demand across the entire industry chain." HBM in exabytes is still projected to grow each year (9.6 EB in 2030 vs 6.4 EB in 2028), just more slowly than before.

The vendor breakdown (SemiAnalysis via 36Kr) is where the cut lands unevenly. **Nvidia** takes the largest cut: shipments measured by compute revenue are down 22/39/56/66% for 2027/28/29/30, and by total system power 14/35/50/59%. Feynman Next is cut from ~$191k to ~$118k, and the cuts extend to Groq LPU and standalone CPUs. SemiAnalysis's reasons are customer choice and funding mix. Anthropic runs TPU, Trainium, AMD and Nvidia and, on SemiAnalysis's reading, prefers the other three. OpenAI has AMD warrants plus its own Jalapeno/Serrano ASICs. Nvidia also has the highest neocloud and long-tail exposure of any supplier, and those customers buy GPUs on debt and are hurt most by tighter financing. A possible US RASA Act could treat remote GPU use by Chinese tenants as an export. SemiAnalysis says the revision **excludes** any Jensen Huang departure effect and would be the same with him in place, though it sees the leadership transition as an added share-loss risk. Near-term, ~100k Rubin GPUs moved from Q3 to Q4 with the Vera Rubin L6 board delay; 2026 Vera Rubin stays ~980k units; GB300 is +130k in Q3 and −260k in Q4, and H200 −150k in Q4; Microsoft's 2027 Vera Rubin rack orders are down 200; and SemiAnalysis models Nvidia revenue of ~$109.1B and ~$125.3B for "Q3 and Q4 2026". **Broadcom** ASIC revenue for 2026–2030 is cut only 11%, on HBM-driven ASP rather than volume, and it is helped by its ability to support customer financing. **MediaTek** TPU volumes are cut: Humufish −~470k lifetime units on EMIB-T yield risk, and Triggerfish −42% as Anthropic's financing capacity shifted. **AMD** is cut less than Nvidia: power −23/55/57% for 2028–30, spend −29/35/32%, and 2027 spend −11% with flat power, while some MI400/MI450-MC volume is pulled into Q4 2026. **Trainium** is unchanged for 2027–28.

## Evidence

| Item | Old | New | Change | Tag |
|---|---|---|---|---|
| Model update date | | 13 Nov 2026 | | [1×: 36Kr] |
| 2026 AI accelerator capex | | $392B | "basically stable" | [1×: 36Kr; HTX says stable] |
| 2027 AI accelerator capex | $770B | $627B | −19% | [1×: 36Kr] |
| 2028 AI accelerator capex | $1.054T | $758B | −28% | [2 sources: HTX %, 36Kr $] |
| 2029 AI accelerator capex | $1.352T | $796B | −41% | [2 sources: HTX %, 36Kr $] |
| 2030 AI accelerator capex | $1.531T | $923B | −40% (−$608B) | [2 sources] |
| Cumulative 2027–30 capex reduction | | ~$1.6T | | [1×: 36Kr; ~$1.60T by sum est.] |
| Implied y/y growth 2027 / 2028 / 2029 / 2030 | | ~+60% / ~+21% / ~+5% / ~+16% | | [est. from 36Kr path] |
| Logic wafer area 2026–30 cumulative | | | −17% (Nvidia = 66% of cut) | [2 sources] |
| Logic wafer area 2029 / 2030 single-year | | | −24% / ~−15% | [1×: 36Kr] |
| HBM 2028 | 9.0 EB | 6.4 EB | −30% | [2 sources] |
| HBM 2029 | 10.3 EB | 7.9 EB | −23% | [1×: 36Kr] |
| HBM 2030 | 10.9 EB | 9.6 EB | −12% | [1×: 36Kr] |
| Accelerator power 2030 | 122.8 GW | 80.7 GW | −34% | [2 sources: HTX %, 36Kr GW] |
| US DC capacity delayed (H2'27–H1'28) | | 5.8 GW | | [2 sources] |
| Nvidia shipments, compute revenue, 2027/28/29/30 | | | −22/−39/−56/−66% | [1×: 36Kr] |
| Nvidia shipments, total power, 2027/28/29/30 | | | −14/−35/−50/−59% | [1×: 36Kr] |
| Feynman ASP | ~$110k | ~$78k | ~−29% [est.] | [2 sources] |
| Feynman Ultra ASP | ~$175k | ~$98k | ~−44% | [2 sources] |
| Feynman Next ASP | ~$191k | ~$118k | ~−38% [est.] | [1×: 36Kr] |
| Vera Rubin 2026 units | | ~980k (unchanged) | ~100k moved Q3→Q4 | [1×: 36Kr] |
| GB300 / H200 Q4 2026 | | | −260k / −150k units (GB300 +130k in Q3) | [1×: 36Kr] |
| Nvidia revenue "Q3 / Q4 2026" (SemiAnalysis) | | ~$109.1B / ~$125.3B | | [1×: 36Kr] |
| Microsoft 2027 Vera Rubin racks | | | −200 | [1×: 36Kr] |
| Broadcom ASIC revenue 2026–30 | | | −11% (price, not volume) | [1×: 36Kr] |
| Anthropic TPU 700MW | 2027 | 2028 | delayed (Crusoe/Goodnight ~275MW; Nexus Hubbard ~330MW unpermitted) | [1×: 36Kr] |
| MediaTek Humufish lifetime units 2028–29 | | | −~470k (EMIB-T yield risk) | [1×: 36Kr] |
| MediaTek Triggerfish lifetime units | | | −42% | [1×: 36Kr] |
| AMD power 2028/29/30 | | | −23/−55/−57% | [1×: 36Kr] |
| AMD spend 2027/28/29/30 | | | −11/−29/−35/−32% | [1×: 36Kr] |
| AMD pull-ins to Q4 2026 | | ~25k MI400 + ~30k MI450-MC | from Q4 2027 | [1×: 36Kr] |
| Trainium 2027–28 shipments | | | unchanged | [1×: 36Kr] |
| NVDA Q3 FY27 guide (comparison) | | $108.0B ± 2% | | [IR, per thesis Key Metrics] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]], §Outstanding Questions (pricing power / share) and the conviction triggers on share loss to ASICs:** this **challenges** the thesis. SemiAnalysis is not making a demand-collapse call. It is calling a markup call: it now models Nvidia accepting lower gross margins from Feynman onward, with Feynman Ultra ASP down ~44%, and it ranks Nvidia GPUs fourth of four at Anthropic on performance per dollar. The 66% Nvidia share of the wafer-area cut, set against Broadcom's 11% revenue trim and unchanged Trainium, is a direct quantitative claim of share shift to ASICs from 2027. It also links Nvidia's neocloud/long-tail mix to the financing squeeze, which makes the customer base itself a risk factor. The near-term numbers are not a miss: SemiAnalysis's ~$109.1B "Q3 2026" is at the top of the $108.0B ± 2% guide, assuming its quarter labels map to Nvidia's fiscal Q3 FY27 (36Kr does not say). The risk sits in 2028–30, outside current-print visibility. SemiAnalysis also separates this from the Huang exit: the cut stands with or without him, and the leadership change is extra share-loss risk on top. Mental-model fire: Value Layer Monopoly, markup erosion from buyer-side alternatives. Flag only; conviction unchanged. Related: [[Research/2026-11-12 - NVDA - Nvidia Confirms Jensen Huang Resigned Colette Kress Interim CEO - news]].
- **[[Theses/000660 - SK Hynix]] (HBM pricing / bit-growth assumption):** this **partly challenges** it. SemiAnalysis says a "considerable part" of prior AI capex growth was memory price inflation and now models HBM prices normalising as supply and demand rebalance. 2028 HBM bits are cut 30% (9.0 → 6.4 EB) while bits still grow every year to 9.6 EB in 2030. For Hynix that means volume growth survives and the price/margin leg weakens from 2028. Note the timing tension: this is a 2028+ call. It does not contradict near-term contract-price strength, and it does not touch the CXMT timing question (Insight #4). DRAM (Roundhill Memory ETF) carries the same memory-price sensitivity; it has no thesis file. HTX's own commentary ("HBM4, advanced packaging, and customized memory still offer structural opportunities") is the outlet's opinion, not SemiAnalysis's.
- **[[Theses/NBIS - Nebius Group]], §Industry Context ("Pricing power is upstream-pinned at NVIDIA"):** this is **mixed**. Tighter financing for projects without hyperscaler offtake is a headwind for the neocloud model generally, and SemiAnalysis names neocloud long-tail exposure as a reason for Nvidia's cut. But the vault already holds (13 Nov triage, not from this source) NBIS signing $12B of deals with 100% prepayment. That is the kind of committed, pre-funded demand SemiAnalysis says investors now require, so NBIS looks better positioned than the long tail SemiAnalysis is describing. Lower future GPU ASPs (Feynman markup cut) would also lower NBIS's per-MW capex, which is a positive for the "upstream-pinned" pricing problem. Net: a sector-level headwind and an NBIS-specific relative positive. No trigger touched. Related: [[Research/2026-11-12 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Rise With H200 Up Nearly 49pct in a Month - news]].
- **[[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]] (AI-driven leading-edge logic and HBM WFE demand):** this is a **softer headwind than the headline**. The relevant variable for WFE is wafer area and HBM bits, not dollar capex, and those are cut ~15–17% and ~12% (2030), not ~40%. 36Kr says outright that the capex cut "cannot be simply interpreted as a 40% reduction" for fab, equipment and packaging/test. Still, a 24% cut to 2029 logic wafer area is a real cut to the leading-edge capacity build that the semicap theses lean on. It challenges any assumption of uninterrupted AI-driven WFE growth into 2029. Flag for `/sync`; no conviction change.
- **[[Theses/6857 - Advantest]] (AI/HBM test intensity):** this is **mildly negative and secondary**. Test volume tracks units and HBM stacks more than ASP, so the ~12–30% bit cuts and Nvidia unit cuts matter more than the 40% dollar cut. The shift toward ASIC/TPU/Trainium (more distinct designs) is not addressed by either source. Low signal.
- **MRVL:** 36Kr mentions AMD/Marvell only as a comparison point in MediaTek's TPU share. Neither source gives a Marvell custom-ASIC revision, so this is not evidence for or against [[Theses/MRVL - Marvell Technology]].

## Source Excerpts

> "Based on the new model, global AI accelerator capital expenditure in 2030 will fall from the previously forecast $1.531 trillion to $923 billion, a reduction of $608 billion." (HTX, reporting SemiAnalysis)

> "Taking 2030 as an example, the AI accelerator capital expenditure forecast is reduced by about 40%, but the logic wafer shipment area is only reduced by 15%, and the HBM bit demand is reduced by 12%." (36Kr, reporting SemiAnalysis)

> "SemiAnalysis believes that in addition to the impact of falling HBM costs, NVIDIA also needs to reduce product markup and accept lower gross margins to maintain competitiveness." (36Kr)

> "SemiAnalysis also specifically stated that this forecast adjustment does not take into account the possible impact of Jensen Huang leaving his position as NVIDIA CEO. Even if Jensen Huang remains in office, the agency will make the same downward revision of the forecast." (36Kr)

> "Although valuations appear to have fallen a lot, the question is whether the forecast parameters in valuation models have been revised down in tandem. If not, then valuations may not actually look cheap." (HTX commentary, not SemiAnalysis)

Second source (free full text, same SemiAnalysis update): https://eu.36kr.com/en/p/4073175160460424 (36Kr English, from 半导体行业观察, 17 Nov 2026), used for the full old→new capex path, HBM EB figures, and the Nvidia, Broadcom, MediaTek, AMD and Trainium breakdown. SemiAnalysis's own report is subscriber-only and was not read; all SemiAnalysis figures here come via these two outlets.
