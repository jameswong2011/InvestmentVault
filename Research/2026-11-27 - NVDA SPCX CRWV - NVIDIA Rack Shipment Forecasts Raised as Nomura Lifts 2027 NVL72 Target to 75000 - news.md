---
date: 2026-11-27
tags: [research, ai-compute, rack-shipments, neoclouds, NVDA, SPCX, CRWV]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://456xresearch.substack.com/p/nvidia-rack-shipment-forecasts-raised'
source_type: news
propagated_to: ['NVDA', '000660', 'CRWV', 'NBIS', 'SPCX']
---


# NVIDIA Rack Shipment Forecasts Raised as Nomura Lifts 2027 NVL72 Target to 75,000

## Thesis Delta

Consensus has spent November pricing a 2027 air pocket for Nvidia: neocloud credit is cracking (CoreWeave 2032 bonds at 16.9%), and hyperscaler free cash flow is being squeezed. Nomura's revision says unit demand for 2027 is going up, not down, and it names the buyer, SpaceX. The headline overstates it, though. Of the +9,000-rack lift to 75,000 in 2027, about 2,000 racks are simply 2026 deliveries slipping (2026 cut 62,000 → 60,000). The two-year total rises only from 128,000 to 135,000 (+5.5%) [est.]. The more non-consensus number is buried: Nomura pencils in 77,000 racks for 2028, i.e. **flat unit volume** (+2.7%) after 2027, because Feynman's higher compute density per chip means fewer racks per unit of compute. For [[Theses/NVDA - Nvidia]] this supports the "demand half is settled" read for 2027 and moves the debate to 2028, where unit growth stalls in Nomura's own model and revenue growth has to come from content per rack. For [[Theses/SPCX - SpaceX]] it is the first broker quantification I have seen of SpaceX as an Nvidia anchor customer: Nomura's base case of +7 GW of SpaceX AI power in 2027 implies roughly 21,000 racks, or about 28% of the 2027 forecast [est.]. That makes SpaceX's capex plan a single-customer concentration risk for Nvidia volumes. No conviction trigger is formally touched. Flag for `/sync` only.

## Summary

The source is the 456X Semi-AI "Morning Brief" for 27 November 2026 (US Eastern edition), a multi-sector daily roundup that leads with Nomura's revision of Nvidia NVL72 rack shipments. Its pre-market section reports that Nomura raised its 2027 NVL72 forecast from 66,000 to 75,000 units, citing incremental demand from SpaceX and emerging neocloud providers. At the same time it cut 2026 from 62,000 to 60,000 because of component shortages and Rubin delays, which the brief calls "delivery spillovers across calendar years alongside expanding aggregate demand." In the compute section the brief adds that SpaceX is targeting AI capacity of more than 13 GW by year-end 2027, up from about 3 GW at year-end 2026. Nomura uses a more conservative +7 GW baseline for SpaceX and has a preliminary 2028 rack estimate of 77,000. The same section reports that on 26 November Nvidia told server OEMs including Dell and Supermicro to halt AI server shipments to Malaysia, Singapore, Thailand and Indonesia pending export-compliance reviews. GTC starts on 30 November, with the main keynote on 2 December.

The second 456X piece the same morning, the "Morning Narrative Brief" (cited below, not counted in source_words), fills in Nomura's mechanism. Nomura estimates that a net 10 GW addition equals about 30,000 VR200 racks. It notes that its base case takes only 7 GW of the "at least 10 GW" SpaceX internal guidance cited in the report. It expects foundation-model labs and neoclouds to buy more aggressively around their IPO windows, noting that Anthropic completed its IPO on 19 November 2026 and that other labs and neoclouds are preparing listings. It attributes the flat 2028 to the Feynman architecture's higher compute density per chip, which reduces the racks needed for the same aggregate compute, plus delivery uncertainty around export rules and architecture transitions. Both briefs therefore describe the same structure: 2027 is supply-gated with real new demand on top, while the debt market is flashing the opposite signal on capital availability.

The rest of the main brief is context for the same demand chain, not separate theses. On the capital side, Bank of America says consensus 2027 capex for Microsoft, Amazon, Google, Meta and Oracle has been revised up 91% year-to-date against only a 24% upward revision to AI revenue estimates. HSBC expects aggregate US hyperscaler FCF to bottom around Q1–Q2 2027, and J.P. Morgan's base case has a ~$595B cumulative funding gap for the top six US hyperscalers over 2027–2028. CoreWeave's 2032 bonds trade at a 26% discount to par, with yields up from 9.4% in June to 16.9% and implied five-year cumulative default probability above 70%, against 2026 capex of $37–39B and revenue of $13.0–13.3B. On the supply side, Quanta says VR200 ramps in Q4 2026 with higher volume in Q1 2027. Samsung says PCIe Gen 6 SSDs for Vera Rubin entered volume production early with orders up 2–3x. KYEC says AI test capacity is fully utilised, with Nvidia committing $1.1B in advance payments for its US facility. Kinsus has ABF demand visibility under its Nvidia partnership through 2030, and Elite Material has 2027–2028 capacity fully booked. TF International projects data-center AI chip shipments up ~48% in 2026 and ~50% in 2027, with aggregate compute in 2027 more than doubling 2026. A later DRAM view warns that contract prices could fall from Q1 2028 if server shipment growth cools as expected.

The brief closes with a caveat that matters here. Rack shipments, DRAM pricing and capacity figures are "institutional forecasts and scenario modeling," and unconfirmed supply-chain relationships "remain market reports." Nothing in the piece comes from Nvidia, SpaceX or Nomura's own published note. It is a relay of a broker forecast.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Nomura 2027 NVL72 rack forecast | 66,000 → 75,000 (+9,000, +13.6%) | [2 sources, one origin: Nomura via 456X] |
| Nomura 2026 NVL72 rack forecast | 62,000 → 60,000 (−2,000) | [2 sources, one origin: Nomura via 456X] |
| 2026+2027 combined | 128,000 → 135,000 (+7,000, +5.5%) | [est.] |
| Nomura 2028 preliminary | 77,000 (+2.7% vs 2027) | [2 sources, one origin: Nomura via 456X] |
| Drivers of 2027 raise | SpaceX + emerging neoclouds; delivery rollover | [2 sources, one origin: Nomura via 456X] |
| Drivers of 2026 cut | Component bottlenecks, Rubin schedule shifts | [2 sources, one origin: Nomura via 456X] |
| SpaceX AI power target | ~3 GW (YE2026) → >13 GW (YE2027) | [2 sources, one origin: Nomura via 456X] |
| SpaceX internal guidance cited | ≥10 GW net additions in 2027 | [1×: 456X narrative brief] |
| Nomura SpaceX base case | +7 GW in 2027 | [2 sources, one origin: Nomura via 456X] |
| Rack-per-GW conversion | 10 GW ≈ 30,000 VR200 racks (~3,000/GW) | [1×: 456X narrative brief] |
| Implied SpaceX racks at +7 GW | ~21,000 (~28% of 2027 forecast) | [est.] |
| Implied SpaceX racks at +10 GW | ~30,000 (~40% of 2027 forecast) | [est.] |
| Nvidia OEM shipment pause | Malaysia, Singapore, Thailand, Indonesia; Dell, Supermicro named | [2 sources: 456X briefs, "reports"] |
| GTC | Starts 30 Nov; keynote 2 Dec | [1×: 456X] |
| Anthropic IPO | Completed 19 Nov 2026 | [1×: 456X narrative brief] |
| Hyperscaler 2027 capex revisions YTD | +91% capex vs +24% AI revenue | [1×: BofA via 456X] |
| US hyperscaler FCF trough | ~Q1–Q2 2027 | [1×: HSBC via 456X] |
| Top-6 hyperscaler funding gap 2027–28 | ~$595B | [1×: J.P. Morgan via 456X] |
| Amazon 2027 infrastructure capex | ~$250B (+~$83B YoY) | [1×: Citi via 456X] |
| CoreWeave 2032 bonds | 26% discount; yield 9.4% (Jun) → 16.9% | [2 sources, one origin: 456X] |
| CoreWeave implied 5-yr default probability | >70% | [1×: 456X] |
| CoreWeave 2026 capex vs revenue | $37–39B vs $13.0–13.3B | [2 sources: 456X briefs] |
| CoreWeave quarterly net loss / net interest | $709M (+545% YoY) / $846M (+173% YoY) | [1×: 456X narrative brief] |
| Quanta VR200 ramp | Q4 2026 start, higher volume Q1 2027 | [1×: 456X] |
| Samsung PCIe Gen 6 SSD for Vera Rubin | Early volume production; orders 2–3x | [2 sources: 456X briefs] |
| KYEC Nvidia prepayment | $1.1B for US facility | [1×: 456X] |
| DC AI chip shipment growth | ~48% (2026), ~50% (2027) | [1×: TF International via 456X] |
| DRAM contract price turn | Base case down from Q1 2028; bear case Q4 2027 | [2 sources: 456X briefs; attribution differs, see below] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Summary (demand half settled) and §Bear Case (2028 share loss through budget reallocation, not 2027 cancellations): supports the 2027 leg and sharpens the 2028 leg.** A broker raising 2027 units in the same week that CoreWeave credit hit new lows is a direct counterweight to the air-pocket narrative. The 2028 number of 77,000 is the more important datapoint, though. Nomura is not modelling a cliff, but it is modelling flat units, explained by chip density rather than lost demand. That means 2028 revenue growth depends on ASP and content per rack (Rubin Ultra, then Feynman), not on rack count. The bear case already places risk in 2028; this gives it a unit-volume shape: flat racks, with growth only if pricing holds. Watch whether GTC (keynote 2 December) reframes Feynman density and pricing.
- **NVDA §Risks (earnings quality, not demand, as the live risk): mildly negative.** The 2026 cut is caused by component shortages and Rubin delays, which is an execution signal at the product transition. It matches last week's B300 lead-time and Rubin-allocation reads in [[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]]. Quanta's comment that insufficient component consignment will dilute its margins also shows the cost of the ramp is being pushed down the supply chain. That is good for Nvidia gross margin only if ODMs absorb it.
- **Customer concentration (new, not in any thesis I can anchor): challenges.** At Nomura's +7 GW base case, SpaceX alone is roughly 21,000 racks, or ~28% of 2027 volume [est.]. At the ≥10 GW internal guidance it would be ~40% [est.]. The 3,000-racks-per-GW conversion is Nomura's, and it assumes all of SpaceX's added power goes to VR200-class racks, which overstates the Nvidia share if any of it is power headroom or non-Nvidia silicon. Even after haircuts, the 2027 raise relies heavily on one customer's power build, and that customer's ramp from ~3 GW to >13 GW in a year is the most aggressive power plan in the sector.
- **[[Theses/SPCX - SpaceX]] AI-compute leg: supports scale, raises execution risk.** The thesis gains a third-party anchor for the size of the AI build (>13 GW target by YE2027), but Nomura only underwrites 7 GW of the ≥10 GW net. That gap is the cleanest falsifiable observable in the note. Energised GW at SpaceX sites through 2027 can be tracked against 7 GW (Nomura base) and 10 GW (internal). The brief gives no funding detail for SpaceX's build, so it cannot address capex-intensity or balance-sheet questions.
- **[[Theses/CRWV - CoreWeave]] and [[Sectors/Neoclouds & GPU-as-a-Service]]: the tension is in the source itself.** Nomura counts emerging neoclouds as incremental 2027 buyers and expects IPO-window purchases. The same brief reports CoreWeave bonds at 16.9% yields with >70% implied five-year default probability, and the narrative brief notes that rising borrowing costs "threaten to squeeze future expansion headroom." If the neocloud half of Nomura's raise depends on equity windows staying open, a bad 2027 IPO tape would cut it. The SpaceX half would be untouched. Read the raise as SpaceX-solid, neocloud-conditional. For [[Theses/NBIS - Nebius Group]] this is context only.
- **Export pause:** stopping OEM shipments to four Southeast Asian countries pending compliance reviews is an immediate delivery bottleneck. It may explain part of the 2026 → 2027 slip, though the source does not connect them. Duration is unconfirmed. If it runs past year-end, it pushes more units from Q4 2026 into 2027, flattering 2027 again without adding demand.
- **[[Theses/000660 - SK Hynix]] / [[Sectors/DRAM & HBM Memory]]:** the DRAM outlook in the same brief (base-case contract prices falling from Q1 2028; bear case Q4 2027) lines up with Nomura's flat 2028 rack view. Both point to 2028 as the year server unit growth cools. The main brief credits the DRAM forecast to "TF International Securities" and the narrative brief credits it to "TrendForce," so the attribution is unreliable. Citi still models +35% blended 2027 contract ASPs, with its supply deficit narrowed from 8.7% to 3.8%.
- **Low-signal honesty:** a single broker forecast relayed twice by one newsletter. Nvidia, SpaceX and Nomura are not quoted directly, and the brief's own footer labels the figures scenario modelling.

## Mental-model triggers

- `BM-1` (two conditions forecast together): the 2026 cut names the constraint (components, Rubin timing) but not which component, so the binding step stays unidentified.
- `CY-3` ("AI demand is forever" error): flat 2028 racks in a bull-leaning broker model is an early sign that unit growth is being priced to plateau.
- `CY-6` (phase diagnostics): units rising with delivery spillovers plus a widening credit spread at the most levered buyers is the classic late-expansion mix of shortage at the top and financing stress at the edge.

## Portfolio Impact

- **NVDA (held):** positive for 2027 unit visibility. The flat 2028 rack view is the new watch item, and GTC on 30 Nov–2 Dec is the next chance to hear Feynman density and pricing framing.
- **SPCX (held):** SpaceX is now quantified as a top Nvidia customer by a broker. Track energised GW against 7 GW and ≥10 GW through 2027.
- **CRWV (not held, related):** credit pricing contradicts the neocloud half of Nomura's demand raise. Context for the neocloud cluster.

## Source Excerpts

> "Nomura raised its 2027 NVL72 rack shipment forecast for NVIDIA from 66,000 to 75,000 units, driven by incremental demand from SpaceX and emerging neo-cloud providers. Concurrently, component shortages and Rubin delays prompted a reduction in the 2026 forecast from 62,000 to 60,000 units, reflecting delivery spillovers across calendar years alongside expanding aggregate demand." (456X Morning Brief)

> "SpaceX is targeting capacity expansion from ~3 GW at year-end 2026 to over 13 GW by year-end 2027; Nomura adopts a more conservative baseline assumption of +7 GW. Nomura preliminary estimates for 2028 rack shipments stand at 77,000 units." (456X Morning Brief)

> "The brokerage estimates that a net addition of 10 GW translates into approximately 30,000 VR200 racks." (456X Narrative Brief)

> "Nomura projects that the next-generation Feynman architecture will deliver significantly higher compute density per chip than Rubin and Rubin Ultra, reducing the total rack count required to deliver equivalent aggregate compute." (456X Narrative Brief)

Additional source (same publisher, same day; used for Nomura mechanism detail, not counted in source_words): https://456xresearch.substack.com/p/nomura-lifts-nvidia-2027-nvl72-rack. Discrepancies between the two 456X pieces: the DRAM outlook is credited to TF International Securities in one and TrendForce in the other, and the Samsung SSD executive is named "Executive Vice President Wu Wenxu" in one and "Vice President Oh Moon-wook" in the other. Treat both attributions as unverified.
