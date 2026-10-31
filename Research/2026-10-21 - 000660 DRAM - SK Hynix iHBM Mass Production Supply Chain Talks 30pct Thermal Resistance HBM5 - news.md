---
date: 2026-10-21
tags: [research, Semiconductors, DRAM & HBM Memory, 000660, DRAM, HBM5, iHBM, advanced-packaging]
sector: Semiconductors — DRAM & HBM Memory
ticker: 000660
source: 'https://wccftech.com/sk-hynix-starts-discussing-mass-production-plans-for-ihbm-memory-chips-that-aim-to-improve-heat-resistance-by-30-says-report/'
source_type: news
propagated_to: ['000660']
---

<!-- vault_filename: 2026-10-21 - 000660 DRAM - SK Hynix iHBM Mass Production Supply Chain Talks 30pct Thermal Resistance HBM5 - news.md -->

# SK hynix Starts Discussing Mass Production Plans for iHBM Memory Chips That Aim to Improve Heat Resistance by 30%, Says Report

## Thesis Delta

Consensus is pricing SK hynix's HBM lead as a 2025–27 franchise that decays as Samsung closes the HBM4/HBM4E gap and as custom base dies move logic value to TSMC, so the market treats the HBM premium as late-cycle and expiring. This report implies something narrower but longer-dated: SK hynix is taking a packaging-side thermal feature (iHBM, with integrated cooling elements in the base die's die-to-die PHY region) from a May 2026 concept into supplier talks on mass production, aimed at HBM5 around 2029 and built on its own MR-MUF wafer-level packaging. That points to a differentiation lever that sits in the stack-and-package process SK hynix controls, not in the base-die logic that customers and TSMC increasingly own. It does nothing for 2027 earnings. What it does is give [[Theses/000660 - SK Hynix]] a concrete, named post-HBM4 moat candidate to test: it is confirmed if a named ICE materials or equipment process-of-record and HBM5 customer sampling with iHBM appear, and diluted if Samsung or Micron disclose an equivalent in-package thermal path. Conviction-trigger touch: none of the pre-registered HIGH, LOW or CLOSE triggers is touched (no allocation, HBM price or competitor-qualification print). This is a flag only, and conviction and status are unchanged.

## Summary

Wccftech (Ramish Zafar, 21 October 2026, 11:04 UTC, which is 22:04 AEDT) relays an ETNews report that SK hynix has begun consulting domestic and foreign materials, components and equipment suppliers about its next-generation iHBM. The discussions reportedly cover mass production plans and the application of iHBM to cut heat in HBM, and the sources say the company is interested in commercialising the technology. The article lays out the thermal problem as a structural one. HBM stacks DRAM core dies on a base die that sits on a silicon interposer next to the GPU. The heat spreader or cold plate sits on top of the package and the substrate draws heat away from the bottom, so heat generated inside the stack has to travel both up and down and tends to get trapped in the middle. iHBM places integrated cooling elements (ICE) in the die-to-die physical layer (D2D PHY) to reduce thermal resistance by as much as 30%. Wccftech notes that SK hynix is still focused on manufacturing HBM4 and that iHBM is planned for HBM5. ETNews' sources expect the supply chain to look much like today's, because iHBM reuses SK hynix's Mass Reflow Molded Underfill (MR-MUF) process.

The ETNews original (Kwon Dong-jun, 21 October 16:30 KST, front page of the 22 October print edition) adds facts that the English relays dropped. A supplier-side source said SK hynix is "probing materials/parts/equipment collaboration to apply iHBM to the actual process and commercialise it" and appears to have "started commercialisation while checking the feasibility of actual mass production". ETNews places ICE on top of the base die at the bottom of the stack, in the D2D PHY section that carries GPU traffic. That section heats up more as compute load and stack height rise, and today its heat has to escape through the core dies above it. SK hynix told ETNews that the new heat path lowers thermal resistance by "30% or more". iHBM uses the advanced MR-MUF-based wafer-level packaging (WLP) line, so the supplier set should resemble existing HBM. SK hynix is also reported to be considering widening its supply base to raise iHBM performance and productivity. ETNews says the target is to apply iHBM from HBM5, which the roadmap puts at around 2029, and that SK hynix is currently validating HBM5 on TSMC's CoWoS. An industry source framed the move as SK hynix trying to keep its next-generation lead while competitors catch up on HBM technology and capacity.

The underlying technology is not new. SK hynix's newsroom announced iHBM on 26 May 2026. That release describes ICE as an electrically non-conductive, thermally conductive silicon-based element that adds a heat path in the D2D PHY, which it names as the highest-heat area and a key competitive factor for next-generation HBM. It claims a 30% cut in thermal resistance and stable operation at high temperature and pressure, and says the design is highly compatible with existing system-in-package (SiP) designs, so customers would need only minimal changes. Digital Citizen's longer rewrite (21 October) adds no new facts, but it supplies the right caveats. The 30% figure is thermal resistance, not a promised 30% cut in temperature or power. No mass-production schedule, launch date, customer, cost impact or independent performance data has been disclosed. Talks with suppliers do not mean commercial manufacturing has started. So the news is a stage change from a disclosed concept to supply-chain readiness work, not a product launch.

## Evidence

| Item | Figure / fact | Provenance |
|---|---|---|
| Report date | ETNews 2026-10-21 16:30 KST (print 22 Oct p.1); Wccftech 2026-10-21 11:04 UTC; Digital Citizen 2026-10-21 17:13 UTC | [web: etnews.com, wccftech.com, digitalcitizen.life] |
| Stage | Supplier talks (domestic and foreign materials/parts/equipment) on product application and mass-production plans | [1×: etnews.com via unnamed supplier source; relayed by wccftech.com, digitalcitizen.life] |
| Thermal resistance reduction | 30% (newsroom, May); "30% or more" (ETNews); "as much as 30%" (Wccftech) | [IR] + [web: etnews.com] |
| ICE material | Electrically non-conductive, thermally conductive, silicon-based | [IR] |
| ICE placement | D2D PHY region of the base die (HBM–GPU interface), the highest-heat area | [IR] + [web: etnews.com] |
| Original disclosure | iHBM unveiled 2026-05-26 (Kangwook Lee, SVP and Head of PKG Development) | [IR] |
| Process | Advanced MR-MUF-based wafer-level packaging; supply chain similar to existing HBM | [IR] + [1×: etnews.com] |
| Supply-base widening | Under review alongside existing suppliers | [1×: etnews.com] |
| Target generation | HBM5 (not HBM4/HBM4E) | [IR] + [web: etnews.com] |
| HBM5 timing | Around 2029 on SK hynix roadmap | [1×: etnews.com] |
| HBM5 validation | Being validated on TSMC CoWoS | [1×: etnews.com] |
| Customer design impact | High SiP compatibility; minimal design adjustment | [IR, company claim] |
| Undisclosed | Mass-production date, customers, cost, yield, independent thermal data | [web: digitalcitizen.life] |

Vault links: [[Theses/000660 - SK Hynix]] (primary); sector [[Sectors/DRAM & HBM Memory]] (the DRAM sleeve transmits here); [[Sectors/Data Center Power & Cooling]] (the thermal-density read-across); MR-MUF supply-chain context in [[Research/2026-10-15 - 000660 - HBM4 Backend Equipment Orders Slip to 2027 MR-MUF Spec - news]]; next-generation base-die positioning in [[Research/2026-10-16 - 000660 - SEDEX 2026 Samsung SK Hynix HBM4E 16Gbps HBF zHBM Base Die - news]] and [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]]. [[Theses/NVDA - Nvidia]] is a weak match only, because no source names an accelerator customer.

## Contradiction Check

**Supports the durability leg of** [[Theses/000660 - SK Hynix]] **(HBM leadership as a process and packaging moat, not just a share position).** The bear view in the vault and in the market is that HBM4 and later generations commoditise. Samsung catches up, Micron adds capacity, and custom base dies made at TSMC take over the logic, which reduces the memory maker to a supplier of stacked DRAM. iHBM is a direct answer to the last point. The new thermal path is defined by where ICE sits on the base die and by SK hynix's own MR-MUF WLP flow, not by the base-die logic node. If it reaches HBM5 as planned, SK hynix keeps a package-level differentiator even on generations where the customer or TSMC owns the base die. ETNews' note that HBM5 is being validated on CoWoS fits this: the feature has to work inside TSMC's package, not compete with it. This is inference, not a source claim. Two caveats apply. ICE in a customer-designed PHY area needs customer co-design, which cuts against the 'minimal design adjustment' claim. And any heat-path advantage over a TC-NCF or hybrid-bonding rival is asserted, not benchmarked.

**Low-signal for the 2026–27 earnings path.** Nothing here changes HBM4 shipments, 2027 LTA pricing, or the Q3 2026 results on 28 October. The ~2029 HBM5 timing is a single-source roadmap estimate. Read correctly, it means iHBM cannot offset any 2027–28 HBM pricing or share risk captured in the thesis; it bears only on whether the premium survives into the HBM5 cycle. If the thesis's long-duration case currently rests only on the HBM4/HBM4E lead, this source adds a named candidate for the post-2028 period, which `$sync` should log as a watch item, not as evidence.

**Mild challenge to the 'MR-MUF is a constraint' reading.** Recent coverage framed MR-MUF spec choices as a reason HBM4 backend equipment orders slipped to 2027 (see the 15 October note). iHBM shows SK hynix doubling down on MR-MUF WLP for HBM5 rather than switching to a different stacking method, which reinforces its incumbent supplier set. That is good for execution continuity. It also concentrates risk if hybrid bonding becomes mandatory at higher stack counts, a point none of the sources address. Competitive dilution test: if Samsung or Micron disclose an equivalent in-package thermal element, the moat read weakens to table stakes.

Mental-model triggers (for `$sync`): the tech-curve race (a thermal-density limit becomes the next axis of HBM competition after bandwidth and stack height), and switching costs via co-design (a thermal feature that needs PHY-area co-design raises customer switching costs if adopted). Action for `$sync`: add a Log entry on 000660 and a Recent Research entry on DRAM & HBM Memory, with no conviction or status change.

## Source Excerpts

> "iHBM will place cooling elements called integrated cooling elements (ICE) in the die-to-die physical layer (D2D PHY) to reduce thermal resistance by as much as 30%." (Wccftech)

> "While the firm is currently focused on manufacturing HBM4 memory chips, SK hynix's plans do include using the iHBM technology on the next-generation HBM5 chips." (Wccftech)

> SK hynix supplier source to ETNews (translated): SK hynix is "probing materials/parts/equipment collaboration to apply iHBM to the actual process and commercialise it … it appears to have begun commercialisation while checking the feasibility of actual mass production."

> ETNews (translated): "SK hynix has set a goal of applying iHBM technology from HBM5. On SK hynix's HBM5 roadmap it is expected to debut in 2029. The company is currently validating HBM5 using TSMC's advanced packaging technology CoWoS."

> "Existing HBM products rely on an indirect cooling method that draws heat away through the core die. In contrast, the iHBM solution places ICEs directly in the D2D PHY area where heat concentration is the highest, creating an additional 'heat dissipation path'." (SK hynix Newsroom, 26 May 2026)

> "Importantly, this figure refers to thermal resistance rather than a guaranteed 30% reduction in operating temperature or power consumption." (Digital Citizen)

Also reported by: https://www.etnews.com/20261021000240 (Korean original, used above), https://www.digitalcitizen.life/sk-hynix-plans-ihbm-memory-with-integrated-cooling-to-reduce-thermal-resistance-by-30/, background https://news.skhynix.com/en/ihbm-solution/ (26 May 2026 announcement).
