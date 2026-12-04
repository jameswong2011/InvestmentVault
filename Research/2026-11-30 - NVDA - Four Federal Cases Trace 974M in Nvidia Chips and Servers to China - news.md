---
date: 2026-11-30
tags: [research, Compute & AI Compute Accelerators, NVDA, SMCI, export-controls, ECRA, DOJ, smuggling, Malaysia, Thailand]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://techbytes.app/posts/four-federal-cases-trace-974m-in-nvidia-chips-and-servers'
source_type: news
propagated_to: ['NVDA']
---

# Four Federal Cases Trace $974 Million in Nvidia Chips and Servers to China

*Tech Bytes, Dillip Chowdary, published 29 Nov 2026 (20:00 IST; 01:30 AEDT 30 Nov). A rewrite of an ailately.com report; it pulls together four Justice Department cases unsealed between Nov 2025 and Oct 2026 and adds no new filing. Affects [[Theses/NVDA - Nvidia]]. Super Micro (SMCI) and Earthmade Computer are named but have no thesis note.*

## Thesis Delta

Consensus has priced the diversion story as being about one family: Alice Huang, Megaspeed and the Shanghai facility. The fix assumed is narrow, namely the Megaspeed Entity List listing, the 19 Nov Southeast Asia licence rule and Huang's 3 Dec Senate Banking testimony. This aggregation implies the leakage is **structural and channel-wide**. Four unrelated rings (a Tampa "real estate" shell, a Texas shell, Super Micro-affiliated brokers and an LA server reseller) used the same three steps (front-company purchase, false end-user paperwork, Malaysia/Thailand transshipment) to move about $974M of A100/H100/H200/B200 hardware. The money involved also dwarfs the $122M the US spent on export-control enforcement in 2025. That gives senators a ready-made, documented exhibit for 3 Dec that does not depend on any Huang allegation, and it strengthens the case for the pending bipartisan export bills and for KYC duties on Nvidia's distribution and cloud-partner channel.

For [[Theses/NVDA - Nvidia]] this bears on the compliance-discount / legislative-risk branch of Risks ("Customer screening (KYC) is the question Washington is asking"), not on demand. The Q4 guide already excludes China DC compute, and none of the four cases charges Nvidia. NVDA has no Conviction Triggers section, so no trigger is touched. Conviction and status unchanged.

## Summary

The article's argument is that four indictments, read together, reveal one repeatable diversion route rather than isolated crimes. Eleven people have been charged under the Export Control Reform Act (ECRA) since November 2025, and the cases span very different scales. At one end, Janford Realtor LLC in Tampa posed as a commercial real estate firm. Partners Hon Ning Ho and Cham Li took $3.89M in wire transfers from Chinese accounts and exported 400 A100s via Malaysia and Thailand before agents stopped a second shipment of 50 H200s. In Missouri City, Texas, Alan Hao Hsu's Hao Global LLC, a shell with virtually no operating assets, bought H100 and H200 chips from a North Carolina supplier, labelled the exports as "adapter modules" and "computer servers", and moved $160M before it was intercepted. The largest flows went through West Coast server distribution. Three Super Micro-affiliated individuals (Wally Liaw, Steven Chang, Willy Sun) sold $2.5B of servers to a Southeast Asian intermediary, which forwarded $510M of B200/H200 systems to China. Separately, Greg Lui of Earthmade Computer shipped $300M of servers from Los Angeles through Kuala Lumpur.

The timeline runs from the Tampa indictment (20 Nov 2025) to Operation Gatekeeper in Houston (8 Dec 2025), the Super Micro affiliates (19 Mar 2026) and Earthmade (1 Oct 2026). Hsu pleaded guilty in October 2025 and Sun in October 2026. Houston defendants Fanyue Gong and Benlin Yuan are heading to a jury trial over exporting, or trying to export, more than 7,000 GPUs, and Chang is a fugitive. U.S. Attorney Jay Clayton said the defendants kept "an elaborate web of concealment" to drive revenue in breach of export law. Super Micro said the conduct violated company policy and internal controls. Nvidia said diversion is "a losing proposition" and that existing enforcement is rigorous and effective.

On policy, the piece notes that Trump announced on 8 Dec 2025 (the same day as Gatekeeper) that Nvidia could sell H200s to China once Commerce finalised licensing rules. CEPA's Elly Rostoum argues that White House shifts do not change DOJ's duty to prosecute violations of the controls in force at the time. FDD's Jack Burnham says Washington is struggling to fund enforcement, and the $122M spent in 2025 compares with $2.5B of servers in the Super Micro case alone. For compliance teams, the article prescribes independent audits of every reseller between purchase and delivery, independent export licences from Southeast Asian partners rather than signed compliance forms, and accounting flags on large GPU wires routed through entities with negligible operations. It says unexplained stops in Malaysian or Thai ports are now an established evidentiary pattern in charging documents.

The forward-looking section ties the cases to 3 Dec, when Jensen Huang testifies before the Senate Banking Committee after reports that restricted Blackwell hardware is running in a Shanghai data center. DOJ is said to be probing that installation's corporate backer under the same statutes and to be checking whether other domestic suppliers helped divert Blackwell systems. These are charges and pleas against third parties. No case alleges Nvidia knowledge, and the article reports no new enforcement action.

## Evidence

| Case | Unsealed / charged | Hardware | Value | Status | Provenance |
|---|---|---|---|---|---|
| Super Micro affiliates (Liaw, Chang, Sun) | 19 Mar 2026 | B200, H200 servers | $2.5B sold to SE Asian intermediary; $510M forwarded to China | Sun pleaded guilty Oct 2026; Chang fugitive | [1×: techbytes.app via ailately.com] |
| Earthmade Computer (Greg Lui) | 1 Oct 2026 | Servers, LA → Kuala Lumpur | $300M | Charged | [1×: techbytes.app] |
| Hao Global LLC (Alan Hao Hsu), Operation Gatekeeper | 8 Dec 2025 | H100, H200 labelled "adapter modules" / "servers" | $160M | Hsu pleaded guilty Oct 2025, sentencing set 18 Feb 2026; Gong and Yuan to jury trial (>7,000 GPUs) | [1×: techbytes.app] |
| Janford Realtor LLC (Ho, Li) | 20 Nov 2025 | 400 A100s exported; 50 H200s stopped | $3.89M wires from Chinese accounts | Charged | [1×: techbytes.app] |

| Aggregate data point | Value | Provenance |
|---|---|---|
| Total named across the four cases | ~$974M (510 + 300 + 160 + 3.89) | [1×: techbytes.app] |
| Individuals charged since Nov 2025 | 11 (9 named in the article) | [1×: techbytes.app] |
| ECRA statutory maximum | 20 years in prison, plus separate smuggling and money-laundering charges | [1×: techbytes.app] |
| US export-control enforcement spend, 2025 | $122M | [1×: techbytes.app] |
| Transit hubs | Malaysia, Thailand (Kuala Lumpur named) | [1×: techbytes.app] |
| Huang Senate Banking testimony | 3 Dec 2026 (US) | [2 sources: techbytes.app; Reuters] (see [[Research/2026-11-25 - NVDA - Schumer Accuses Nvidia CEO of Violating US Export Control Law - news]]) |

## Contradiction Check

**Challenges** the [[Theses/NVDA - Nvidia]] Risks entry "Customer screening (KYC) is the question Washington is asking" if it is read as a Megaspeed-only issue. Four independent rings, including one running through an OEM (Super Micro) and one through a reseller (Earthmade), show the exposure is the whole indirect channel. That points the same way as [[Research/2026-11-26 - NVDA DELL SMCI - Nvidia Halts Chip Shipments to Southeast Asia Amid US Export Controls FT - news]] (Malaysia and Thailand are exactly the hubs now under licence) and [[Research/2026-11-16 - NVDA NBIS 000660 MRVL - US Commerce Rule Restricts Remote Access to Advanced AI Chips Five Diversion Hubs - news]]. It widens the scope of the compliance discount beyond the Huang family, ahead of [[Research/2026-11-15 - NVDA - Banned Nvidia Chips Shanghai Data Center Alice Huang Super Micro Dell - news]]'s Shanghai trail.

**Supports** the "demand-settled" read in the thesis Summary: the dollar amounts are small next to a $130B quarterly guide, and none of the cases charges Nvidia. The risk is that legislation or a KYC mandate raises channel friction and delays Southeast Asian deliveries, not that revenue is reversed.

**Mental-model trigger:** regulatory reflexivity / enforcement-gap. Under-funded enforcement ($122M) against multi-billion flows invites legislation to replace enforcement, which raises the odds of a statutory KYC duty on the vendor. This is for /sync to merge.

**Caveats:** this is a secondary aggregation of older cases, not a new action. The ~$974M adds hardware value to Janford's wire receipts and uses the forwarded $510M rather than the $2.5B sold. Only nine of the "eleven" defendants are named. Hsu's 18 Feb 2026 sentencing is reported as still pending with no outcome, so the article may be recycling stale copy. Everything here is allegation or plea against third parties.

## Source Excerpts

- "Federal prosecutors charged eleven people across four smuggling cases detailing how $974 million in restricted Nvidia chips and servers were diverted to China."
- "Intermediate shipping stops through maritime ports in Malaysia or Thailand now constitute an established evidentiary pattern in federal charging documents rather than routine transport logistics."
- "The federal government spent $122 million policing export controls across 2025, contrasting sharply with the $2.5 billion in hardware cited in the Supermicro case."
- Also reported by: ailately.com, "Chip smuggling route to China" (the original report this piece rewrites).
