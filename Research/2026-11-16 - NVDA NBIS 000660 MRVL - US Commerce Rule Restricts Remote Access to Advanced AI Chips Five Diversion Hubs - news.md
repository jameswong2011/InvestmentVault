---
date: 2026-11-16
tags: [research, semiconductors, export-controls, neoclouds, NVDA, NBIS, 000660, MRVL]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.datacenterdynamics.com/en/news/us-dept-of-commerce-issues-rule-to-restrict-remote-access-to-advanced-ai-chips/'
source_type: news
propagated_to: [NVDA, NBIS, 000660, MRVL]
---

<!-- vault_filename: 2026-11-16 - NVDA NBIS 000660 MRVL - US Commerce Rule Restricts Remote Access to Advanced AI Chips Five Diversion Hubs - news.md -->

# US Dept of Commerce issues rule to restrict remote access to advanced AI chips

## Thesis Delta

The market treats Nvidia's China exposure as already at zero: the Q3 FY2027 guide carries **no China data-center compute**, so another export rule should not change the numbers in [[Theses/NVDA - Nvidia]]. This interim final rule says that view is too narrow. It does not target China revenue, which is already out of the guide. It targets the third-country channel: cloud capacity rented to Chinese or Macau-controlled customers anywhere in the world, and chip shipments into Singapore, Malaysia, Indonesia, Thailand and Brazil. That channel sits inside reported non-China revenue, so the open question for the 17 Nov print is how much "Singapore/Malaysia" and neocloud demand was really Chinese demand. For [[Theses/NBIS - Nebius Group]], consensus reads export controls as an Nvidia problem. The rule moves KYC and end-use liability onto the data-center operator itself, and the US-headquarters carve-out does not cover an Amsterdam-headquartered neocloud.

## Summary

Datacenter Dynamics (Charlotte Trueman, 16 November 2026) reports that the US Department of Commerce's Bureau of Industry and Security (BIS) has issued an interim final rule (IFR) that does two things. First, it restricts **remote access** to advanced AI chips and servers. Second, it adds five countries to the export licence list. BIS says the aim is to make sure existing restrictions "cannot be circumvented through remote computing arrangements involving data centers in third countries." Data centers, overseas foundries and chip exporters must now carry out "robust due diligence on customers," which includes checking that customers are not owned, directly or indirectly, by restricted parties. Exports, reexports and in-country transfers of advanced semiconductors to **Indonesia, Malaysia, Singapore, Thailand and Brazil** now need a licence, because BIS says these countries present "a higher-than-normal risk of diversion." The licence requirement does **not** apply when the chips go to companies that are headquartered in the US, or whose parent is, provided they meet reporting requirements. DCD ties the timing to the Jensen Huang / Alice Huang / Megaspeed fallout, which is already in the vault. BIS presents the rule as bringing remote-access protections in line with the controls on physical shipments, given how "SI (super intelligence) infrastructure" now makes remote access to US compute practical.

Wccftech (Rohail Saleem, 16 November 2026) gives the free full-text detail of the rule's mechanics, which DCD leaves out. **(1) Remote-access threshold:** any data center, anywhere, needs US permission before it rents compute equal to **12 million aggregate TPP** to Chinese (Country Group D:5) or Macau-based companies. Wccftech puts that at about **760 H100s or 200 B300s**, which is a very small cluster. **(2) KYC:** foreign data centers, foundries and exporters must find out whether any customer is directly or indirectly owned or controlled by D:5 or Macau persons. The point is to close the restructuring and spin-off route. **(3) Subsequent end-use authorization:** if a data center received chips for a permitted use and later switches to serving significant compute to D:5 or Macau customers, the operator must notify and obtain BIS authorization. **(4) Foundry/packager presumption:** if the designer is from D:1, D:4 or D:5, fabs can no longer use the paperwork or technical-proof routes to argue a chip is benign, so the chip is treated as controlled and needs a licence. **(5) Destination licences** for the five hubs. **(6) De minimis stripped for commingled items:** a foreign-built server containing restricted US AI chips cannot use the "mostly foreign" exemption if the seller knows it is headed to a restricted data center serving China or Macau. Wccftech says **ByteDance's TikTok search-algorithm compute is apparently exempt**.

Wccftech's second section is the part not yet filed in the vault: Treasury Secretary Scott Bessent's **ten-day demand**. Bessent said whether Alice Huang is a spy "doesn't matter" to him. He said the real question is Nvidia's culture: "were they pressing these seemingly illicit sales to goose their revenues and their earnings? I think we need answers in the next ten days from the board and from the outside counsel." Wccftech repeats the diversion figures already in the vault for context: more than **1.5 GW** of restricted Nvidia chips in China (SemiAnalysis), Megaspeed arranging nearly **$12B** of chips to Chinese firms between March 2024 and June 2025 (WSJ tabulation, deliveries unclear), and at least **$7.5B / ~240,000 GPUs** through Megaspeed and a Malaysian subsidiary (The Information). It notes that Nvidia reports this week.

The two articles agree on the rule's scope: China/Macau as the controlled end-users, plus five destination hubs. The 14 Nov News Brief headline described "seven countries". Read against the primary, that headline was most likely China + Macau + the five hubs, or a pre-publication draft, so treat "five hubs" as the authoritative scope. Neither article says Megaspeed has been added to the Entity List, so that catalyst in the NVDA thesis is still open.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Instrument | BIS interim final rule (IFR); effective date and comment period not given in either article | [2 sources: DCD, Wccftech] |
| Published / reported | 16 Nov 2026 (DCD; Wccftech 10:14am EST = ~02:14 17 Nov Sydney, AEDT) | [2 sources] |
| Remote-access licence threshold | 12,000,000 aggregate TPP to D:5 / Macau customers | [1×: Wccftech] |
| Threshold in GPUs | ~760 H100 or ~200 B300 | [1×: Wccftech; consistent with ~15.8k TPP/H100 [est.]] |
| New destination licence countries | 5: Indonesia, Malaysia, Singapore, Thailand, Brazil | [2 sources] |
| Carve-out | US-HQ company or US-HQ parent, subject to reporting | [1×: DCD] |
| KYC scope | Direct/indirect ownership or control by D:5 / Macau persons | [2 sources] |
| Foundry presumption | No benign-chip pathway for D:1 / D:4 / D:5 designers | [1×: Wccftech] |
| De minimis | Stripped for commingled servers bound for restricted DCs | [1×: Wccftech] |
| Exemption noted | ByteDance TikTok search compute ("apparently") | [1×: Wccftech] |
| Restricted Nvidia compute in China | >1.5 GW | [1×: SemiAnalysis via Wccftech] |
| Megaspeed arranged to China | ~$12B, Mar 2024 – Jun 2025; delivered amount unclear | [1×: WSJ via Wccftech] |
| Megaspeed + Malaysian sub | ≥$7.5B, ~240,000 GPUs | [1×: The Information via Wccftech] |
| Bessent deadline | "Next ten days", board + outside counsel; ~25–26 Nov if counted from 16 Nov | [1×: Wccftech quote; date est.] |
| NVDA Q3 FY27 guide | $108.0B ± 2%, no China DC compute | [IR, per thesis Key Metrics] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Outstanding Questions, "Does the China export control framework represent a resolved risk or an evolving vulnerability?"** This answers *evolving*, and the scope has widened. Enforcement now reaches third-country remote access and five billing/ship-to hubs, not just direct China licensing. This **challenges** the comfort taken from "guide excludes China DC". The exposure is now non-China-labelled revenue in SEA, and the US-HQ carve-out pushes that demand toward US hyperscalers (Oracle, Microsoft, AWS, Google in Johor/Singapore) and away from local and Chinese-parent operators. If those customers re-book through US clouds, the revenue may move rather than disappear; the print/10-Q geography split is the test. It fits [[Research/2026-11-06 - NVDA NBIS - Nvidia 51pct Non-Chinese Cloud Services Floor - news]]: Nvidia's verbal 51% floor now has a legal backstop that is far stricter, a licence above ~200 B300s of China-controlled tenancy. Mental-model fire: Value Layer Monopoly §2 political ceiling, which [[Research/2026-11-16 - Insight Surface Scan]] already logged as moving from licensing to enforcement on distribution. Conviction-trigger touch: the Surface Scan's proposed LOW trigger (a) is "BIS Entity List action naming a current NCP". This IFR is **not** that: it is rule-making, not a listing, and the Megaspeed Entity List catalyst stays open. Flag only; conviction unchanged.
- **NVDA §Catalysts (House GOP briefing 18 Nov; Lutnick Senate Banking 10 Dec; Megaspeed listing):** add the Bessent ten-day board/outside-counsel answer (~25–26 Nov [est.]) as a dated revenue-quality checkpoint between the print and Lutnick. It turns the "goosed earnings" headline (unfiled in the 16 Nov Surface Scan) into a primary-sourced quote. Links: [[Research/2026-11-13 - NVDA - Bessent Lot of Leakage in Chip Export System Treasury Backed Megaspeed Entity List for Months - news]], [[Research/2026-11-11 - NVDA - Alice Huang 7.5B Nvidia GPU Imports 240000 Banned Chips China Megaspeed Century Litong - news]], [[Research/2026-11-15 - NVDA - Banned Nvidia Chips Shanghai Data Center Alice Huang Super Micro Dell - news]] (the de minimis change for commingled servers is aimed at the Dell / Super Micro path described there), [[Research/2026-11-12 - NVDA - Nvidia Confirms Jensen Huang Resigned Colette Kress Interim CEO - news]].
- **[[Theses/NBIS - Nebius Group]] §Industry Context ("Pricing power is upstream-pinned at NVIDIA") and Insight #4 (Yandex provenance):** the rule makes the operator, not just the chip vendor, liable for KYC and subsequent end-use. NBIS's footprint is Europe-centric (Finland, UK, Israel, France, Spain) plus US sites, with none of the five hubs, so the destination licence does not bind directly. But NBIS is headquartered in Amsterdam, so it gets no carve-out if it expands into SEA. The remote-access threshold is small enough that self-serve and spare-hour tenancy has to screen for China/Macau control. Given Insight #4's sanctions-heritage framing, compliance scrutiny is a reputational risk more than a revenue risk. Partly offsetting: closing the SEA diversion capacity and the Oracle–Tencent style leases ([[Research/2026-11-05 - NBIS NVDA - Oracle Drops Tencent SEA GPU Lease Multibillion - news]]) removes grey-market supply of compliant-looking hours, which supports rental pricing ([[Research/2026-11-12 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Rise With H200 Up Nearly 49pct in a Month - news]]). Net: neutral to slightly negative for NBIS; no trigger touched.
- **[[Theses/000660 - SK Hynix]] (secondary):** the foundry/packager presumption change narrows the route described in [[Research/2026-11-05 - 000660 - Alleged HBM China Packaging Loophole Junk-Chip Strip - news]]. Chinese-designed accelerators made at foreign fabs and packagers now default to controlled. This is marginally negative for any grey HBM pull-through and neutral for the core HBM-to-Nvidia volume. It does not touch CXMT timing (Insight #4).
- **[[Theses/MRVL - Marvell Technology]] (secondary):** custom-ASIC work for US hyperscalers is unaffected by the destination rule (US-HQ carve-out). The foundry presumption applies to D-group designers, not to Marvell. Low-signal for MRVL: it confirms the political-ceiling backdrop and challenges nothing in the thesis. Related: [[Research/2026-11-12 - NVDA AMAT LRCX KLAC 000660 - House Foreign Affairs Chair Mast Chips Restrictions Defense Bill Likely - news]] (the legislative track; this IFR is the executive-branch track moving first).

## Source Excerpts

> "cannot be circumvented through remote computing arrangements involving data centers in third countries." (BIS, via DCD)

> "Rapid advancement in cloud computing and SI (super intelligence) infrastructure has made it increasingly possible to access advanced American computing capabilities remotely... This IFR addresses this evolving technological landscape by further aligning protections governing remote access to advanced computing capabilities with existing controls on the physical shipment of sensitive American technology." (BIS, via DCD)

> "...renting out computing power equivalent to 12 million aggregate TPP, which equates to 760 units of the H100 GPU or 200 units of the B300, to Chinese or Macau-based companies." (Wccftech)

> "were they pressing these seemingly illicit sales to goose their revenues and their earnings? I think we need answers in the next ten days from the board and from the outside counsel." (Scott Bessent, via Wccftech)

Also reported by: https://wccftech.com/the-u-s-shuts-chinas-access-to-advanced-chips-via-singapore-brazil-indonesia-malaysia-and-thailand-as-scott-bessent-gives-nvidia-10-days-to-show-it-did-not-goose-its-revenues/ (secondary free full text used for rule mechanics and the Bessent quote).
