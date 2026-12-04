---
date: 2026-11-11
tags: [research, semiconductors, SPCX, NVDA, 2383]
sector: Compute & AI Compute Accelerators
ticker: SPCX
source: 'https://www.tomshardware.com/tech-industry/artificial-intelligence/spacex-develops-its-own-kessel-rack-scale-system-featuring-72-nvidia-rubin-gpus-for-data-centers-in-space-report-claims-replaces-conventional-nvlink-cable-assemblies-with-a-massive-84-layer-printed-circuit-board'
source_type: news
propagated_to: [SPCX, NVDA, 2383]
---

<!-- vault_filename: 2026-11-11 - SPCX NVDA - SpaceX Kessel Rack 72 Rubin GPUs 84-Layer PCB Midplane Replaces NVLink Cables - news.md -->

# SpaceX develops its own Kessel rack-scale system featuring 72 Nvidia Rubin GPUs for data centers in space, report claims, replacing conventional NVLink cable assemblies with a massive 84-layer printed circuit board

## Thesis Delta

Consensus on [[Theses/SPCX - SpaceX]] treats the AI campus as a pure Nvidia reseller that rents every scarce layer, and treats Nvidia's move to sell assembled L6 boards and L10 trays as a one-way gain in system content. Kessel, as reported by SemiAnalysis and expanded by Tom's Hardware on 11 November 2026, points the other way on both. SpaceX would buy only chip packages from Nvidia and own the rack integration layer itself. That gives it a first owned layer in the AI stack, but it also takes on yield and validation risk at an 84-layer M10 midplane, and for [[Theses/NVDA - Nvidia]] it takes board and tray content out of the largest named Vera Rubin customer. No conviction trigger on either thesis fires. This is single-source design chatter, not a shipment or a contract.

## Summary

Tom's Hardware (Anton Shilov), relying on a SemiAnalysis report, says SpaceX/xAI is building a custom version of Nvidia's Vera Rubin NVL72 rack, codenamed Kessel, meant for both terrestrial and orbital data centers. The rack keeps the NVL72 bill of compute (36 Vera CPUs, 72 Rubin GPU packages across 18 compute trays, and nine NVLink switch trays) but drops Nvidia's internal NVLink copper cable cartridges. Compute and switch trays sit back-to-back around a passive PCB midplane instead. SemiAnalysis calls it a smaller version of Nvidia's own Kyber design (576 GPUs in 144 packages), which also uses a PCB interconnect rather than cables.

The defining part is the midplane: 84 layers on ultra-low-loss M10 copper-clad laminate, compared with the 156-layer M9 backplane reported for Kyber. The article argues that nearly halving the layer count could improve manufacturability and yield, while the higher-grade laminate will almost certainly cost more. It stresses that 84 layers is still extraordinarily hard to build: high-end server motherboards run 15 to 20 layers and development boards just over 20, and a defect in any inner layer can scrap the whole board. Removing cables simplifies assembly but does not necessarily lower cost. Kessel's economics depend on whether cable savings plus independent procurement outweigh an expensive, yield-sensitive midplane.

The bigger change is procurement. Instead of buying Nvidia's assembled L6 compute boards, or the L10 trays Nvidia plans to sell with Vera Rubin, SpaceX would buy accelerators, CPUs, switches and networking parts from Nvidia and source everything else from third parties. That lets it choose its own PCB fabricators and component vendors, tune the hardware for its own sites (which matters for orbit), and perhaps cut intermediary margin. In return it carries system design, validation, manufacturing quality and supply-chain risk itself, as hyperscalers have done in recent years. The author also questions how easily SpaceX/xAI can buy memory amid current shortages.

For Nvidia the article calls the outcome mixed. Selling packages instead of assembled boards could reduce revenue per system. But a successful customer-built Nvidia rack could encourage other large buyers to build their own Nvidia-based systems instead of moving to custom silicon, which matters as hyperscaler ASICs gain ground. That only happens if Kessel is a clear success with real advantages over Nvidia-designed racks. The vault first logged Kessel as unconfirmed chatter in [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]]. This note adds Tom's Hardware's cost, yield and procurement analysis.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Codename / scope | Kessel; custom Vera Rubin NVL72 for terrestrial and orbital deployment | [1×: SemiAnalysis via tomshardware.com] |
| Compute configuration | 36 Vera CPUs, 72 Rubin GPU packages, 18 compute trays, 9 NVLink switch trays | [1×: SemiAnalysis via tomshardware.com] |
| Interconnect | Passive PCB midplane replaces internal NVLink cable cartridges; trays back-to-back | [1×: SemiAnalysis via tomshardware.com] |
| Kessel midplane | 84 layers, M10 ultra-low-loss CCL | [1×: SemiAnalysis via tomshardware.com] |
| Kyber backplane (comparison) | 156 layers, M9 CCL; 576 GPUs in 144 packages | [1×: SemiAnalysis via tomshardware.com] |
| Reference boards | High-end server motherboards 15–20 layers; dev boards >20 | [web: tomshardware.com] |
| Procurement | Buys GPU/CPU/switch/networking packages from Nvidia; bypasses Nvidia L6 boards and L10 trays; third-party for the rest | [1×: SemiAnalysis via tomshardware.com] |
| Confirmation status | Neither SpaceX nor Nvidia has commented; report reported 11 Nov 2026 | [web: tomshardware.com] |

## Contradiction Check

- **[[Theses/SPCX - SpaceX]], Key Non-consensus Insight #3** (the AI campus "rents every scarce layer", the reverse of Starlink's owned-complement model). Kessel is a partial challenge: SpaceX would own rack architecture and component sourcing, the first sign of an owned layer above the silicon. It does not own the scarce input (Rubin packages, HBM), so the insight stands. Orbital use links to the Outstanding Question on whether Starmind AI1 is near-term revenue or a 2029+ option; a space-qualified rack design is still option value. The HIGH/LOW/CLOSE legs (Connectivity margin, CSA duration, YE26 nameplate ≥2 GW) are untouched. Execution risk on an 84-layer midplane could slow the nameplate ramp described in [[Research/2026-11-05 - SPCX NVDA - SpaceX 3p6GW Under Construction SemiAnalysis 13GW YE27 Target - news]], but the source gives no timing.
- **[[Theses/NVDA - Nvidia]], Industry Context / Custom ASICs and Bear Case on share erosion.** Kessel supports the thesis's full-stack framing in one respect: the customer stays on Nvidia silicon and NVLink switching rather than moving to an ASIC. It cuts against the system-content story, because Nvidia loses L6/L10 assembly revenue on a customer estimated at ~5% of revenue ([[Research/2026-08-31 - SPCX NVDA - Munster 5pct NVDA Revenue Hyperscaler Reclass - news]]). The NVDA thesis has no registered Conviction Triggers, so nothing fires. Net effect is mix colour into the 18 Nov AEDT Q3 print.
- **[[Theses/2383 - Elite Material]] / [[Copper-Clad Laminate & PCB Materials]]** (weak match). An M10 84-layer midplane adds high-layer-count, top-grade CCL demand beyond Nvidia's Kyber and Rubin Ultra backplanes, consistent with the "bottleneck moved up the stack" framing. Fewer layers than Kyber means less area per rack. Single-source, so it stays colour. It is also linked to [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]] and [[Research/2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news]] (NVLink spec context). The memory-procurement caveat touches [[Theses/000660 - SK Hynix]] only loosely.
- Mental-model triggers: [[Industry - Semiconductors]] #8 (architecture transitions remap the bottleneck from copper cable assemblies to high-layer PCB/laminate), and the vertical-integration layer test in the SPCX §Mental Models VLM entry (an owned integration layer, but not an owned scarce layer).

## Source Excerpts

> "SpaceX/xAI is developing a custom version of Nvidia's Vera Rubin NVL72 rack-scale AI system that replaces conventional NVLink cable assemblies with a massive 84-layer printed circuit board (PCB), in part for use in orbital data centers, reports SemiAnalysis."

> "The reduction in layer count by nearly half could substantially improve manufacturability and production yields, but the more advanced copper-clad laminate will almost certainly increase material costs."

> "Consequently, the economic viability of Kessel will depend on whether savings from cable elimination and independent component procurement can offset the cost of its complex midplane."

> "Instead of purchasing Nvidia's assembled L6 compute boards or even L10 trays that Nvidia plans to sell with its Vera Rubin generation, SpaceX reportedly plans to acquire AI accelerators, CPUs, switches, and networking components directly from Nvidia and procure other components from third-party suppliers."

> "However, to make this happen, Kessel must be a smashing success that will offer clear advantages over systems designed by Nvidia."
