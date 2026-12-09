---
date: 2026-12-08
tags: [research, semiconductors, export-controls, neoclouds, NBIS, 000660, MRVL, NVDA]
sector: Semiconductors
ticker: NBIS
source: 'https://www.legal500.com/intelligence/global/technology/bis-interim-final-rule-restricts-remote-access-to-advanced-si-chips'
source_type: news
author: 'Jones Day (Carl Kukkonen III, Robert Latta, Lexi A. Heon), via Legal 500 Market Intelligence'
propagated_to: [NBIS, 000660, MRVL, NVDA]
---

# BIS Interim Final Rule Restricts Remote Access To Advanced SI Chips

## Thesis Delta

Consensus has treated the November 16 remote-access IFR as a China/Southeast Asia diversion story the book has already absorbed (see the vault's first-pass note [[Research/2026-11-16 - NVDA NBIS 000660 MRVL - US Commerce Rule Restricts Remote Access to Advanced AI Chips Five Diversion Hubs - news]]). Jones Day's reading of the rule text points to something narrower that the market is not pricing. The binding mechanism is a **presumption of knowledge**: if a data center cannot or will not document how it screens for China-controlled customers, the exporter is presumed to know of a violation. The rule also sets a **12,000,000 TPP (~750 H100) networked-compute threshold**, allows **no license exceptions**, and gives incumbent operators a **February 17, 2027 licensing deadline**. For [[Theses/NBIS - Nebius Group]], a non-US-headquartered operator outside the US-HQ carve-out, that turns KYC paperwork into a condition of GPU supply. It is a dated observable, not a diffuse reputational risk. For [[Theses/NVDA - Nvidia]], [[Theses/000660 - SK Hynix]] and [[Theses/MRVL - Marvell Technology]], the formal repeal of the AI Diffusion Rule's country tiers removes a tail risk to sovereign demand outside the five newly licensed countries. Net: this is a refinement of mechanism, not a new shock. No conviction trigger fires.

## Summary

Jones Day's client alert, published on Legal 500 on December 8, 2026, summarizes the interim final rule the U.S. Commerce Department's Bureau of Industry and Security (BIS) released on November 16, 2026. The rule addresses remote access to advanced "superintelligence" (SI) chips and servers. SI is the rule's new term for what was previously called artificial intelligence. The firm describes the IFR as taking effect on Federal Register publication, scheduled for November 19, 2026, with comments due 60 days after publication. Its core move is a new **data-center end-use control**. Exporters need a license to ship advanced SI chips and servers to any data center worldwide that gives companies tied to China, Macau or other U.S. arms-embargoed countries (Russia, Iran, North Korea, Syria, Venezuela, Cuba, Afghanistan, among others) large-scale remote compute. That covers companies based in those countries or ultimately owned by a parent based there. The trigger is knowledge at shipment that the chips are headed to a data center that, alone or networked (including digitally linked) with others, offers such companies more than 12,000,000 aggregate TPP. Jones Day equates that to roughly 750 Nvidia H100s. The control also reaches indirect arrangements, such as a non-restricted customer that trains or supplies SI models for a covered company.

The enforcement mechanism shifts the burden onto the supply chain. Exporters are expected to obtain information on how data centers verify whether customers are directly or indirectly owned or controlled by covered companies. A data center that cannot or will not provide it triggers a presumption that the exporter knows of a violation, unless the concern is resolved. Recommendation-only systems (online retail, social-media feeds) are exempt if reported to BIS, but the exemption explicitly excludes generative AI. Licenses are reviewed case by case with no license exceptions. Data centers already providing covered compute must obtain a license within 90 days of the effective date. Jones Day gives that as February 17, 2027.

The rule adds a **destination control**. Advanced SI chips shipped to Indonesia, Malaysia, Singapore, Thailand and Brazil now need a license, because BIS views these countries as carrying higher-than-normal diversion risk. Commerce may add further countries and will consider consequences for governments that tolerate evasion. Shipments to companies headquartered in the United States, or whose ultimate parent is, are exempt if the exporter files monthly reports with BIS. For **chip manufacturers**, contract chipmakers and packagers will have fewer ways to show that an advanced chip falls outside the controls when the designer is based in China or one of the five new countries.

The IFR also formally **repeals most of the January 2025 AI Diffusion Rule**, including its AI-model controls and country tiers. BIS had stopped enforcing that rule in May 2025. Shipments in transit at publication may proceed under the prior rules if completed within 30 days. The alert is a legal summary, not market commentary. It gives no revenue, volume or company-impact estimates, so all book transmission below is vault inference.

## Evidence

| Item | Detail | Tag |
|---|---|---|
| Rule released | November 16, 2026 (BIS interim final rule) | [web: legal500.com] |
| Effective date | November 19, 2026 (scheduled Federal Register publication) | [web: legal500.com] |
| Comment period | 60 days after publication | [web: legal500.com] |
| Compute threshold | >12,000,000 aggregate TPP offered to covered companies, alone or networked | [web: legal500.com] |
| H100 equivalence | ~750 Nvidia H100 | [1×: Jones Day] |
| Covered parties | Companies based in, or ultimately owned by a parent in, China, Macau or other U.S. arms-embargoed countries | [web: legal500.com] |
| Burden mechanism | Exporter presumed to know of a violation if the data center will not document ownership screening | [web: legal500.com] |
| Exemption | Recommendation-only systems if reported to BIS; generative AI excluded | [web: legal500.com] |
| License policy | Case-by-case review; no license exceptions | [web: legal500.com] |
| Incumbent DC license deadline | 90 days after effective date: February 17, 2027 | [web: legal500.com] |
| New licensed destinations | 5: Indonesia, Malaysia, Singapore, Thailand, Brazil | [web: legal500.com] |
| US-HQ carve-out | Exempt with monthly reporting to BIS | [web: legal500.com] |
| AI Diffusion Rule | January 2025 rule largely repealed (unenforced since May 2025) | [web: legal500.com] |
| In-transit window | 30 days from publication | [web: legal500.com] |

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] §Risks "Operator-level export liability (added 2026-11-17)"**: this source supports and sharpens that bullet. The vault framed the risk as compliance and reputational, tied to Insight #4 (Yandex provenance). The rule text as Jones Day reads it makes the operator's ownership-screening documentation a precondition the *exporter* (Nvidia and its OEMs) must collect, or else carry a presumption of violation. Nebius is Amsterdam-headquartered and so outside the US-HQ carve-out. The practical test is whether any GPU delivery slips while that paperwork is collected. A slip would feed straight into the Conviction Trigger's active-power legs (Q3 ≥600MW for HIGH; a YE2026 ramp miss >30% for CLOSE). Neither leg is touched yet. The Europe/US footprint avoids the five licensed hubs, and the vault's earlier read still holds: closing SEA diversion capacity partly supports rental pricing. Net neutral to slightly negative; no trigger touched.
- **[[Theses/NVDA - Nvidia]] §Outstanding Questions, "Does the China export control framework represent a resolved risk or an evolving vulnerability?"**: this source challenges the "resolved" reading. The presumption-of-knowledge clause, together with "Commerce may add further countries", leaves the control open-ended. The formal repeal of the Diffusion tiers cuts the other way and lowers the tail risk to the "$30B sovereign AI" question. Net: an evolving vulnerability, not resolved. Conviction (high) unchanged.
- **[[Theses/000660 - SK Hynix]] §Risks "Post-Huang pricing/allocation"**: the chip-manufacturer clause confirms the vault's earlier read that the foundry/packager presumption narrows grey-channel HBM pull-through when the designer is China- or SEA-based. Core HBM-to-Nvidia volume is unaffected. No HIGH/LOW/CLOSE leg is touched (those key on Rubin allocation share, Samsung capture and CXMT qualification). This is a low-signal confirmation of priors.
- **[[Theses/MRVL - Marvell Technology]]**: custom-ASIC work for US hyperscalers sits inside the US-HQ carve-out, which supports the earlier "IFR neutral" read. No Conviction Trigger (Google contract, Trainium 3 allocation, Celestial PO) is touched. This source challenges nothing in the thesis.
- Mental-model trigger: regulatory-burden shifting (the liability moves to the supplier, who then polices the customer). The rule enforces through the supply chain, so the compliance cost lands on non-US-headquartered operators and on the five hub countries. Flag for /sync, which decides.

## Source Excerpts

- "Exporters now need a license to ship advanced SI chips and servers to any data center worldwide that gives companies tied to China, and other restricted countries, large-scale remote access to computing power."
- "...computing power above 12,000,000 aggregate total processing performance (roughly 750 Nvidia H100 chips)."
- "If a data center cannot or will not provide that information, exporters are presumed to know of a violation unless the concern is resolved."
- "Systems used only to recommend products or content, such as those of online retailers and social media platforms, are exempt if reported to BIS, but this exemption does not cover generative AI."
- "License deadline for data centers already providing covered compute: February 17, 2027."
- "Contract chipmakers and packagers will have fewer ways to show that an advanced chip falls outside the controls when the chip designer is based in China or the five new countries."
- Also reported by: [DCD, 17 Nov 2026](https://www.datacenterdynamics.com/en/news/us-dept-of-commerce-issues-rule-to-restrict-remote-access-to-advanced-ai-chips/), which the vault already ingested as the first-pass note on this rule.
