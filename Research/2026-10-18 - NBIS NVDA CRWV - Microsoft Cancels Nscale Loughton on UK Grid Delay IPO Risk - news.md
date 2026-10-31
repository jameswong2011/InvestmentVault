---
date: 2026-10-18
tags: [research, daily-intel-triage, news, Neoclouds, NBIS, NVDA, CRWV, Nscale, NSCL, MSFT]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://siliconangle.com/2026/10/18/neocloud-operator-nscales-ipo-plans-could-be-at-risk-after-microsoft-pulls-the-plug-on-u-k-data-center-project/'
source_type: news
propagated_to: [NBIS, CRWV, IREN, NVDA, ORCL]
---

<!-- vault_filename: 2026-10-18 - NBIS NVDA CRWV - Microsoft Cancels Nscale Loughton on UK Grid Delay IPO Risk - news.md -->

# Neocloud Operator Nscale's IPO Plans Could Be at Risk After Microsoft Pulls the Plug on UK Data Center Project

## Thesis Delta

Consensus prices neocloud backlog as if a signed hyperscaler offtake is sticky demand and only the operator's financing is at risk; this event implies the binding variable is the energisation date. When the grid date slips past the contracted delivery window, the hyperscaler simply walks: Microsoft terminated the Loughton (Essex) rental after UK grid officials told Nscale adequate power would not arrive until the 2030s, against a planned first-GPU date of Q1 2027. This is the first public case in the vault where hyperscaler paper was cancelled because of interconnect alone, not credit, price or demand. It is Nscale's second Microsoft walk in 2026, after the lapsed 1.35 GW Monarch LOI flagged in [[Research/2026-10-07 - NBIS NVDA - Nscale Anthropic Compute Financing Monarch IPO - deep-dive]]. For [[Theses/NBIS - Nebius Group]] (Full) it sharpens Outstanding Q#1 and Risk #1, the >4x energisation build: what matters into the November Q3 print is energised MW, delivery-date termination language and how much of the build is on owned or behind-the-meter power, not contracted GW. NBIS is also the most likely winner if Microsoft re-places Loughton's 23,040 GB300s at an operator with live power. Conviction-trigger touch: none (no NBIS active-MW, funding or Meta-tranche print); flag only, conviction and status unchanged.

## Summary

SiliconANGLE (Mike Wheatley, updated 18 October 2026, 20:57 EDT, which is 19 October 11:57 AEDT) relays a Telegraph report from that day: Microsoft has terminated its agreement to rent AI infrastructure at Nscale's planned Loughton, Essex facility. The project had already suffered repeated construction delays, and it was effectively derailed when UK grid officials told Nscale they could not supply adequate power until the 2030s. The article sets this against construction trouble at a second Nscale site in Norway (cooling-system leaks, regulatory hurdles and a fire). Nscale's spokesperson says the Microsoft relationship remains "strong and long-term", that the grid issue has no impact on its other Microsoft contracts, and that it is exploring alternative power sources for Loughton as well as other UK expansion sites. Loughton was one of four sites announced in September 2025 under a reported $24 billion Microsoft contract; the others, in Texas, Portugal and a second Norway facility next to an existing Nscale data centre, are "still believed to be on track". The original Loughton plan was 23,040 Nvidia GPUs installed by Q1 2027 for an initial 50 MW, expandable to 90 MW.

The article's argument concerns the IPO. Nscale confidentially filed with the SEC about a month ago to list on the NYSE as NSCL, reportedly seeking about $3 billion at about a $35 billion valuation against a $15 billion private mark. Per the IPO filing, Microsoft and Anthropic together account for about 85% of Nscale's contract value, so losing a Microsoft site lands on one of only two major customers. SiliconANGLE then widens the frame to neocloud funding: expansion depends on raising billions for buildings and equipment, which leaves operators "extremely vulnerable should delivery schedules slip or projects end up being canceled". It cites four signs that financing is getting harder: CoreWeave's stock fell more than 25% last week on financing concerns; a weekend FT piece described cracks in a "debt-laden $10tn" US AI infrastructure boom; Australia's Firmus Technologies abandoned its IPO last week for lack of demand; and Oracle sent a force-majeure notice last month to the developer of its New Mexico site amid power-supply reports. The article concludes that NSCL will be a test of investor appetite for growth that depends on infrastructure still under construction.

The Register (Carly Page, Monday 19 October, 13:15 UTC, which is 20 October 00:15 AEDT) adds the grid mechanics. The site was meant to start operating in 2027 but might not get enough grid power until the early to mid-2030s. Microsoft was the anchor tenant, which leaves Nscale with no publicly announced customer for what it pitched as the UK's largest sovereign AI data centre. The GPUs are specified as GB300s for Azure. UK Power Networks had warned Nscale last month (via The Guardian) that capacity might not be available until the 2030s. UKPN would not discuss the connection (Section 105, Utilities Act), but said many data centres that can connect to its distribution network are "awaiting works on the national transmission network which we do not own". The site was still a scaffolding yard in March. Loughton had been part of Microsoft's £22 billion UK investment announcement in September 2025. Across the UK, Ofgem has proposed charging developers for connection requests after the queue grew from 41 GW to 125 GW in under a year, at least 80 GW of it data centres. Some developers have switched to on-site gas rather than wait. Microsoft did not comment.

The new facts compared with [[Research/2026-09-19 - NBIS - Nscale S-1 NSCL IPO Filing Peer - news]] are the termination itself, the grid cause and timetable, the Norway build faults, the reported $35 billion target (the 19 September note carried about $30 billion), and the UK connection-queue data. The S-1 backlog, P&L and syndicate are not re-covered here.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Microsoft termination, Loughton (Essex) | Rental agreement terminated; first reported by The Telegraph on Sun 18 Oct 2026 | [2 sources: siliconangle.com, theregister.com, both citing The Telegraph] |
| Cause | Grid power unavailable until the 2030s ("early to mid-2030s" per The Register) | [2 sources] |
| Planned Loughton spec | 23,040 Nvidia GPUs (GB300 per The Register); 50 MW initial, 90 MW expansion; first chips Q1/early 2027 | [2 sources] |
| Implied density | ~2.2 kW IT per GPU at 50 MW | [est.: 50 MW / 23,040] |
| Microsoft–Nscale master contract | Reported $24B across four sites (Loughton, Texas, Portugal, Norway #2), announced Sep 2025 | [1×: siliconangle.com, "reported"] |
| Other three sites | "Still believed to be on track"; Nscale says "no impact on our other contracts" | [2 sources; company claim] |
| Norway site issues | Cooling-system leaks, regulatory hurdles, a fire | [1×: siliconangle.com, "reportedly"] |
| NSCL IPO target | ~$3B raise at ~$35B valuation vs ~$15B private mark | [1×: siliconangle.com, "reportedly"] |
| Customer concentration | Microsoft + Anthropic ≈ 85% of contract value | [1×: siliconangle.com citing IPO filing; consistent with vault S-1 note] |
| Prior Microsoft walk | 1.35 GW non-binding Monarch LOI lapsed summer 2026 | [vault: Research/2026-10-07 Nscale Monarch deep-dive; 1×: S-1] |
| CoreWeave share move, week to 16 Oct | Down >25% on financing concerns | [1×: siliconangle.com] |
| Firmus Technologies | IPO abandoned last week, insufficient demand | [1×: siliconangle.com] |
| Oracle New Mexico | Force-majeure notice to developer last month; power-supply reports | [1×: siliconangle.com; vault: Research/2026-09-25 Oracle Blue Owl note] |
| Microsoft UK programme | £22B UK investment announcement, Sep 2025 (Loughton included) | [1×: theregister.com] |
| UK connection queue | 41 GW → 125 GW in under a year; data centres ≥80 GW | [1×: theregister.com citing Ofgem context] |
| UKPN position | Distribution connection possible; transmission works (not UKPN-owned) are the bottleneck | [1×: theregister.com, UKPN spokesperson] |
| Site status, Mar 2026 | Still a scaffolding yard; since cleared | [1×: theregister.com] |
| Vault baseline: NBIS power path | ~170 MW active YE2025 → 800 MW–1 GW targeted YE2026; Microsoft contract ~$17.4–19.4B, ~$7B prepay | [vault: Theses/NBIS - Nebius Group] |

Vault links: [[Theses/NBIS - Nebius Group]] (primary, Full), [[Theses/CRWV - CoreWeave]] and [[Theses/IREN - IREN Limited]] (peer operators with live power that could absorb re-placed Microsoft demand), [[Theses/NVDA - Nvidia]] (23,040 GB300s lose their named site), [[Theses/ORCL - Oracle Corporation]] (New Mexico force majeure), [[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/Data Center Power & Cooling]], and prior Nscale notes [[Research/2026-09-19 - NBIS - Nscale S-1 NSCL IPO Filing Peer - news]], [[Research/2026-09-25 - NBIS NVDA - Nscale Nvidia 3p1B Financing Going Concern - news]], [[Research/2026-10-07 - NBIS NVDA - Nscale Anthropic Compute Financing Monarch IPO - deep-dive]]. Peer credit context: [[Research/2026-10-16 - NBIS CRWV - CoreWeave Bonds Turn Distressed Neocloud Cost of Capital - news]], [[Research/2026-09-25 - NBIS SPCX - Oracle Blue Owl Force Majeure Stargate NM - news]].

## Contradiction Check

**Supports and sharpens [[Theses/NBIS - Nebius Group]] Outstanding Q#1 and Risk #1 (execution and power-build risk).** The thesis already says demand is de-risked and supply is not. Loughton shows the mechanism by which a supply miss becomes a demand loss: the hyperscaler does not wait for a 2030s grid date, it exits and re-places the capacity elsewhere. A slipped NBIS site therefore risks losing the contract outright, not just a quarter of revenue timing. That is a harsher version of the CLOSE trigger's ">30% YE2026 ramp miss breaks backlog conversion" than the thesis assumes. What we should check before the November print is whether the NBIS–Microsoft Vineland agreement carries a delivery-date termination right; one was reported at signing in September 2025, but this note has not re-checked the exhibit. The second check is how much of the 800 MW–1 GW target sits on transmission-dependent grid connections versus on-site generation. Vineland's gas-fired supply, which the thesis logs as a permitting and ESG tail, reads more like a hedge against exactly this failure. That is an inference, not a source claim.

**Challenges the neocloud-backlog framing in [[Sectors/Neoclouds & GPU-as-a-Service]] and the S-1 note's TCV layers.** The 19 September note treated Nscale's ~$103B active-plus-contracted TCV as "take-or-pay" with financing as the delivery risk. Loughton adds a second conditionality: power. Contracted MW without an energisation date inside the offtaker's window is an option the offtaker holds, not a receivable. Applied to NBIS, Insight #5 (customer prepayment avoids the DDTL trap) holds only while sites energise on time, because a cancelled site sends prepay back as a liability, not forward as funding. The source gives no Microsoft refund or penalty terms for Nscale, so the cash consequence is unknown.

**Neutral to mildly positive for NBIS on relative positioning.** Microsoft still needs the 50–90 MW of Azure capacity. If it re-places it, the candidates are operators with live or near-live power (NBIS, [[Theses/CRWV - CoreWeave]], [[Theses/IREN - IREN Limited]]); that would confirm the brief's read and counts as a weak Insight #1 positive, since the market should separate build-capable operators from paper-GW builders. The source does not say where the demand goes. For [[Theses/NVDA - Nvidia]] the read is small: 23,040 GB300s is a rounding error against supply-constrained demand, and the GPUs can be re-sited.

**Read-through to the NSCL IPO and peer cost of capital.** A $35B target on two customers at ~85%, with one walking a second time, lowers the odds NSCL prices at that mark. An NSCL pricing below its target would hand the market a public mark that resets neocloud multiples just as CRWV credit is distressed ([[Research/2026-10-16 - NBIS CRWV - CoreWeave Bonds Turn Distressed Neocloud Cost of Capital - news]]) and Firmus has withdrawn. Through Risk #7 (valuation de-rate) that is a mark-to-model risk for NBIS's premium, independent of NBIS execution. Mental-model triggers: G-13 expectations (the public peer mark resets the sector) and the reflexivity of the funding window, where the window narrows as marks fall. Caveats: every termination fact is second-hand via The Telegraph; Microsoft has not commented; the $24B and $35B figures are "reported"; and SiliconANGLE's "confidentially filed" sits awkwardly with the public 18 September S-1 in the vault. Action for `$sync`: Log on NBIS (Q#1/Risk #1 sharpening; Vineland termination clause and on-site-power share to verify), sector Recent Research, a weak-match Log on CRWV and IREN, and no conviction or status change.

## Source Excerpts

> "The project, which had already been beset by repeated construction delays, has effectively been derailed after U.K. grid officials told Nscale they would not be able to provide adequate power to the site until the 2030s." (SiliconANGLE)

> "We remain committed to both the Loughton project and the U.K., and we are exploring alternative power sources for the site, in addition to other expansion sites in the U.K." (Nscale spokesperson, via The Telegraph)

> "Microsoft and Anthropic PBC account for approximately 85% of Nscale's entire contract value, according to its IPO filing." (SiliconANGLE)

> "That leaves them extremely vulnerable should delivery schedules slip or projects end up being canceled." (SiliconANGLE)

> "However, in general, many datacenters, whilst they can connect to our distribution network, are awaiting works on the national transmission network which we do not own." (UK Power Networks spokesperson, The Register)

> "Demand for new connections had surged from 41GW to 125GW in less than a year, with datacenters accounting for at least 80GW." (The Register)

Also reported by: https://theregister.com/on-prem/2026/10/19/microsoft-abandons-uk-ai-supercomputer-as-grid-struggles-to-keep-up/5303824 (secondary full text used above), https://theguardian.com/uk-news/2026/oct/18/microsoft-drops-huge-ai-datacentre-project-in-essex-over-power-supply-concerns, https://bbc.com/news/articles/c9m26kl5y7epo, https://www.datacenterknowledge.com/build-design/microsoft-exits-nscale-data-center-deal-over-uk-power-delays, https://gbnews.com/money/microsoft-nscale-ai-data-centre (not used for figures in this note).
