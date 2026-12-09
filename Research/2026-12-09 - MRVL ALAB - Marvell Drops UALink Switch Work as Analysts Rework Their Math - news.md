---
date: 2026-12-09
tags: [research, custom-silicon, networking, MRVL, ALAB]
sector: Custom Silicon & Networking Semiconductors
ticker: MRVL
source: 'https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/marvell-drops-ualink-switch-work-as-analysts-rework-their-math/70655820'
source_type: news
propagated_to: [MRVL, ALAB, AVGO, CRWV, NBIS, NVDA]
---

# Marvell Drops UALink Switch Work as Analysts Rework Their Math

## Thesis Delta

Consensus has treated Marvell as the vendor hedged across all three scale-up fabrics (NVLink Fusion, XConn-derived UALink, Teralynx/ESUN) and has read UALink as the open standard that would pull custom-XPU customers out of Nvidia's perimeter. This source says the hedge has been collapsed on purpose: Marvell's leading customers "decisively shifted" to Ethernet scale-up, Marvell says there is "no longer a market for dedicated UAL switches", and the hedge now amounts to Ethernet plus UALink-over-Ethernet. For [[Theses/MRVL - Marvell Technology]] this moves Non-consensus Insight #3 and CLOSE trigger #4 away from the UALink-wins branch. For [[Theses/ALAB - Astera Labs]] the less-discussed implication is that Astera is left as the only prominent independent native UALink switch builder, so its UALink hedge is now a solo bet on a standard its likely co-adopters have abandoned. A second, smaller transmission runs to the book's neocloud holding: Bloomberg Intelligence cut its 2027–2030 neocloud capex forecast by about 40%, which bears on [[Theses/NBIS - Nebius Group]] build-out financing. No conviction or status change is implied; these are flags for /sync to action.

## Summary

The ad-hoc-news.de piece (boerse-global.de editorial, published 7 December 2026) bundles four developments around Marvell's Q3 FY27 report. First, CEO Matt Murphy confirmed on December 1 that Marvell has stopped developing native UALink switches because its largest customers moved toward Ethernet-based networks; it will keep supporting UALink over Ethernet and refocus its switch roadmap on Ethernet. Second, the quarter itself was a record, with revenue of $3.16 billion, up 52% year over year, and a Q4 FY27 guide of $3.90 billion ±5%. Third, Marvell filed a registration statement on December 1 for the all-stock Lumentum acquisition, with completion targeted by the end of 2027, and Reuters attributed post-earnings share weakness partly to investor unease about the all-stock structure. Fourth, the sell-side reset its math: several price-target cuts with ratings held, one raise, and one downgrade, against a wider AI-chip selloff amplified by Bloomberg Intelligence slashing its neocloud capex forecast.

The article's mechanism is that the stock is being re-marked on valuation and sector sentiment rather than on fundamentals: the cuts cite lower peer multiples (Stifel) while ratings stay positive. Shares fell 3.8% on Tradegate (another reading put it at 3.4%) as the AI-chip selloff gathered pace. The UALink exit is presented as a product-roadmap simplification, not a demand problem.

The supplementary Tom's Hardware report, drawn from the same earnings call, fills in the mechanism the primary leaves out. Murphy said Marvell had been "agnostic" and had invested in parallel in UAL and ESUN, which he described as successors to PCIe-based scale-up, and concluded "as they say in the networking business, Ethernet always wins." The UALink team has been reassigned and its I/O IP will be reused in Ethernet platforms. The monolithic 102.4 Tb/s Teralynx T100 is now the architectural base for future ESUN products, and Marvell says the decision accelerates its Ethernet roadmap without delaying customer deployments. It expects first Ethernet scale-up switch revenue as early as 2027 and says it is in advanced discussions with multiple Tier 1 customers, each a multibillion-dollar lifetime opportunity.

Tom's Hardware's interpretation is that this is a major setback for native UALink. UALoE keeps the protocol but runs it over the broad Ethernet ecosystem (switch silicon, SerDes, optics, management tooling), which makes scale-up cheaper even if dedicated UALink switches could have been lower-latency. Many of UALink's founders (AMD, Broadcom, Meta, Microsoft) also back OCP's ESUN, launched in October 2025. Broadcom and Cisco never supported native UALink, so with Marvell gone the only prominent independent native UALink switch vendor is Astera Labs. Because Marvell also designs custom accelerators and sells them alongside its connectivity, its exit implies that a significant part of the market will not use native UALink either. The article stops short of declaring UALink dead as a protocol. Its claim is narrower: early adopters choosing UALoE before dedicated switches became a real business calls the commercial viability of native UALink silicon into question.

## Evidence

**UALink exit and scale-up roadmap**

| Item | Detail | Tag |
|---|---|---|
| Decision date | Murphy confirmed on December 1 (Q3 FY27 call) | [web: ad-hoc-news.de] |
| Native UALink switches | Development ceased; "no longer a market for dedicated UAL switches" | [web: tomshardware.com] |
| Continued support | UALink over Ethernet (UALoE) for customers that planned on UAL | [2 sources] |
| Redeployment | UALink team reassigned; UALink I/O IP reused in Ethernet platforms | [web: tomshardware.com] |
| ESUN foundation | Teralynx T100, monolithic 102.4 Tb/s | [web: tomshardware.com] |
| First Ethernet scale-up switch revenue | As early as 2027 | [web: tomshardware.com] |
| Pipeline | Advanced talks with multiple Tier 1s, each multibillion-dollar lifetime | [web: tomshardware.com] |
| UALink 1.0 spec | April 2025; 200 Gb/s per lane; up to 1,024 XPUs | [web: tomshardware.com] |
| UALink founders (May 2024) | AMD, Broadcom, Cisco, Google, HPE, Intel, Meta, Microsoft | [web: tomshardware.com] |
| ESUN launch | OCP, October 2025; backed by AMD, Broadcom, Meta, Microsoft, Marvell, Nvidia | [web: tomshardware.com] |
| PCIe practical scale-up limit (Murphy) | Hundreds of units vs UALink up to 1,024 and ESUN 1,000+ | [web: tomshardware.com] |
| Remaining independent native UALink switch vendor | Astera Labs | [web: tomshardware.com] |

**Q3 FY27 results and Q4 guide**

| Metric | Value | Tag |
|---|---|---|
| Q3 FY27 revenue | $3.155B (~$3.16B), +52% y/y, +15% q/q | [2 sources] |
| Q3 GAAP gross margin | 52.8% | [web: tomshardware.com] |
| Q3 GAAP net income | $693.1M, $0.75 per diluted share | [web: tomshardware.com] |
| Q3 data center revenue | ~$2.65B, +75% y/y, 84% of sales | [web: tomshardware.com] |
| Q4 FY27 revenue guide | $3.90B ±5% | [2 sources] |
| Q4 GAAP gross margin guide | 55.3%–56.3% | [web: tomshardware.com] |
| Q4 data center guide | More than double y/y | [web: tomshardware.com] |
| 9M FY27 revenue | $8.31B | [web: tomshardware.com] |
| Custom silicon targets | >$12B FY29; $30B FY31 | [web: tomshardware.com] |

**Lumentum, sell-side and tape**

| Item | Detail | Tag |
|---|---|---|
| Lumentum S-4 | Filed December 1; all-stock; close targeted by end-2027 | [1×: ad-hoc-news.de] |
| Exchange ratio as printed | "4,500 Marvell shares for each Lumentum share" (likely a locale-formatting error for 4.5; unverified here) | [1×: ad-hoc-news.de] |
| Stifel | PT $280 → $240, Buy (lower peer multiples), December 2 | [1×: ad-hoc-news.de] |
| Two unnamed firms | PTs cut to $220–$280; Overweight and Strong Buy held | [1×: ad-hoc-news.de] |
| UBS | PT $200 → $210, Buy | [1×: ad-hoc-news.de] |
| Rosenblatt | PT $300 → $250, Buy | [1×: ad-hoc-news.de] |
| Summit Insights | Downgrade Buy → Hold | [1×: ad-hoc-news.de] |
| Share move | −3.8% Tradegate (alt. −3.4%) | [1×: ad-hoc-news.de] |
| BI neocloud capex 2027–2030 | $754.8B, from $1.27T (~−41%) | [1×: ad-hoc-news.de] |
| BI cut reasons | Financing, permitting, data-center construction | [1×: ad-hoc-news.de] |

## Contradiction Check

- **[[Theses/MRVL - Marvell Technology]] §Key Non-consensus Insights #3 (NVLink Fusion as UALink containment):** this partly confirms and partly reframes the insight. Its variant held that Marvell was "the only vendor hedged across all three scale-up fabric candidates", with the XConn UALink switch team as the counter-move. That hedge is now explicitly two-legged (NVLink Fusion and Ethernet/ESUN, with UALink reduced to a protocol carried over Ethernet). The containment framing matters less, because the open alternative that would have pulled customers out of NVLink is now Ethernet scale-up, which Nvidia also backs through ESUN. The insight's falsifier ("UALink wins ≥50% of CY28 scale-up commitments while fabric revenue stays NVLink-concentrated") looks less likely to fire on its UALink leg.
- **MRVL §Conviction Triggers, CLOSE #4:** the "UALink 1.0 wins ≥50% of CY28 commitments AND XConn/ESUN fail to convert" path is weakened on its first leg. The new observable is ESUN/T100 conversion: first scale-up Ethernet revenue "as early as 2027" and the Tier 1 discussions. The Arista read already in the vault (ESUN trials 2027, production 2028) suggests "as early as 2027" is the optimistic end, so this is a timing risk, not confirmation.
- **MRVL §Bull Case #4 / §Risks #4 (fabric-agnostic optionality versus sub-scale in all three):** this challenges Bull #4 ("monetises whichever fabric wins"). Marvell has picked a side rather than staying agnostic. It also partly answers Risk #4: concentrating XConn's team and IP on Ethernet reduces the breadth-without-depth problem. The cost is that XConn's UALink switch thesis (the $540M deal) now carries only its CXL and IP-reuse value. That is a potential write-down flag to watch, not a datapoint.
- **MRVL HIGH/LOW triggers:** untouched. Nothing here bears on the Google contract scope, the Trainium 3 allocation or the Celestial tape-out. Sell-side PT cuts on peer multiples with positive ratings held are a multiple event, not a LOW-trigger event. Q3 revenue of $3.155B and the $3.9B guide do not miss custom-silicon guidance.
- **MRVL Lumentum timeline:** the primary says close by "the end of 2027", while the vault's earlier PhotonCap read cites a 1H28 close. Treat this as an unresolved discrepancy pending the S-4 text; the printed exchange ratio (4,500) is almost certainly a formatting artifact and should not propagate.
- **[[Theses/ALAB - Astera Labs]] §Outstanding Questions ("Does the scale-up standard war strand or favor a PCIe-native fabric?") and §Risks #3 (scale-up standard risk):** this challenges ALAB on the risk side. The thesis already ranks the Ethernet physical layer as the probable economic winner (Industry Context verdict), and Marvell's exit is strong evidence for that ranking. ALAB's UALink switch, described in the thesis as its "own hedge", now stands alone among independent vendors. That could mean either a captive niche, if AMD/AWS-class UALink demand survives natively, or a stranded R&D line if everyone follows the UALoE path. It does not touch ALAB's HIGH/LOW/CLOSE triggers, which are framed on Scorpio concentration and conversion.
- **[[Theses/NBIS - Nebius Group]] (book holding) and [[Theses/CRWV - CoreWeave]]:** the BI cut from $1.27T to $754.8B in 2027–2030 neocloud capex, citing financing, permitting and construction, is a sector-level negative datapoint for neocloud build-out pace. It is a single-source forecast relayed secondhand with no company-specific figures, so it is low weight for NBIS and should be checked against BI's own release before /sync propagates it.
- **[[Theses/AVGO - Broadcom]] and [[Theses/NVDA - Nvidia]]:** these are weak matches. Ethernet scale-up winning favours Broadcom's Tomahawk Ultra/SUE position, and Nvidia's ESUN participation means the open alternative is one Nvidia also sits inside.
- **Honest read:** the UALink exit is a real structural datapoint for the scale-up standards map. The earnings and PT figures largely restate what the vault already holds from the Q3 call.

Mental-model triggers fired: standards-war convergence on the Ethernet physical layer (ALAB Industry Context adoption calculus) is confirmed by a major vendor exit. Conviction-trigger touches: MRVL CLOSE #4 (weakened, UALink leg) and none on ALAB.

## Source Excerpts

- "Over the past quarter, it has become clear that our leading customers have decisively shifted towards Ethernet-based architectures for scale-up networking and away from dedicated UAL switches." — Matt Murphy, via Tom's Hardware.
- "Based on these customer decisions, we believe there is no longer a market for dedicated UAL switches." — Matt Murphy, via Tom's Hardware.
- "And in the end, as they say in the networking business, Ethernet always wins." — Matt Murphy, via Tom's Hardware.
- "Keeping in mind that Broadcom and Cisco have never supported native UALink, the only prominent independent company to build native UALink switches will be Astera Labs." — Tom's Hardware.
- "The research house now expects $754.8 billion of investment across 2027 to 2030, down from $1.27 trillion." — ad-hoc-news.de on Bloomberg Intelligence.

Also reported by: [Tom's Hardware](https://www.tomshardware.com/networking/ualink-adopters-drop-the-technology-as-marvell-cancels-native-ualink-switches-as-they-say-in-the-networking-business-ethernet-always-wins-says-ceo-during-earnings-call) (supplementary full-text source used for call quotes and mechanism), [SDxCentral](https://www.sdxcentral.com/news/marvell-ditches-ualink-switches-to-double-down-on-ethernet/), and [Chip Dispatch](https://chipdispatch.com/articles/marvell-cancels-native-ualink-switches-as-customers-flock-to-ethernet).
