---
date: 2026-10-28
tags: [research, Semiconductor-Foundries, Advanced-Packaging, INTC, TSM, MRVL, 000660, EMIB, EMIB-T, CoWoS, UCIe, co-packaged-optics, heterogeneous-integration]
sector: Semiconductor Foundries
ticker: INTC
source: 'https://daily.semidoped.com/p/new-episode-intel-foundry-ravi-mahajan'
source_type: video-transcript
title: '🎙️ NEW EPISODE: Intel Foundry - Ravi Mahajan'
publication: Semi Doped
author: 'Austin Lyons (Chipstrat) with Ravi Mahajan (Intel Foundry)'
source_words: 6639
propagated_to: ['INTC', 'TSM', 'MRVL', '000660']
---

# 🎙️ NEW EPISODE: Intel Foundry - Ravi Mahajan

## Thesis Delta

Consensus now prices EMIB as a cheaper CoWoS substitute whose only real constraint is a yield problem Intel has yet to solve. The vault's own October inputs carry that read: TPU v9 on EMIB-T at 45–50% substrate yield ([[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]), and CoWoS pricing up as much as +20% "capped only by EMIB-T yield" ([[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]). The inventor's own account puts the hard part somewhere more specific. The bridge silicon is cheap and easy, since many thin strips come off one passive wafer, and its losses do not compound with final assembly. The difficult part, which Ravi Mahajan says took "the most of our energy", is placing thin bridges precisely in the substrate and then attaching coarse-pitch and fine-pitch bumps with very different solder volumes in one thermo-compression step. That makes EMIB's yield risk a substrate-and-assembly problem, separate from Intel's wafer fab, and it is a problem Intel solved once already for the 2014 HBM generation. On this reading the EMIB-T yield shortfall is a TSV-plus-larger-panel re-run of a known learning curve, not evidence that the architecture is broken. It also means the competitive moat sits in the embedding and attach recipe plus its substrate ecosystem ("Intel Foundry is the only foundry packaging EMIB today"), not in silicon. The bear-relevant caveat is source bias: this is Intel's EMIB inventor on a sponsored podcast, he gives no yield, cost or capacity numbers, and he says EMIB-T "will take a lot more work". Flag only: no conviction or status change.

Conviction-trigger touches (ingest identifies, `/sync` writes): [[Theses/INTC - Intel]] → HIGH leg "external Foundry quarterly revenue exceeds $500M wafer + $500M packaging" gains no number, but gains a mechanism for why packaging-only revenue does not need Intel's wafer yield, since Ravi says taking dies from other foundries is "not harder necessarily, conceptually very similar". That adds to the Mental Models note that Insight #3 is "partially CUT AGAINST" by the Google TPU packaging bookings. [[Theses/TSM - Taiwan Semiconductor]] Insight #1 (CoWoS as a separable $10B+ annuity) is touched by Ravi's structural critique: interposer size has to grow with total die area (2×, 4× reticle), so fewer interposers come off each wafer as AI packages grow, while EMIB is "easily scalable to a panel scale process" with packages already carrying "16, 20ish bridges". Mental-model triggers for a later `/sync`: Industry-Semis #8 (architecture transition remaps the bottleneck: in a bridge architecture the scarce step moves from interposer wafer area to embed/attach yield and substrate panel size), Industry-Semis #2 (qualification gate: an embed-and-attach recipe that took 2012–14 to mature, with a 7→150–200 person ramp, is a process know-how gate that share data will not show), Industry-Semis #10 (anchor-customer test: first use cases were captive, an FPGA plus HBM and an Intel graphics chip with HBM), Generalist [G-10] (base rate: the first generation took ~7 years from the 2007 idea to the August 2014 announcement; EMIB-T's TSV addition was deferred for complexity even though it was in the original patent).

## Summary

The episode is a Semi Doped interview in which Austin Lyons (Chipstrat) talks with Ravi Mahajan, distinguished engineer and director of the Technology and Pathfinding Group in Intel Foundry's Advanced Packaging Technology and Manufacturing Division. Mahajan has been at Intel for 34.5 years. He started in package reliability and then ran the thermal group (when he joined, the maximum power dissipated was 4.5 W and laptops did not exist; "today, we easily cool more than a kilowatt"), and he has led pathfinding since 2000, looking three to five years ahead. He is also an industry sponsor of the Heterogeneous Integration Roadmap (HIR), the IEEE / SEMI / ASME systems-driven roadmap that took over when the silicon-driven ITRS ended in 2016. He describes it as non-confidential, strategic and volunteer-driven, so architects, designers, assembly houses and equipment and materials vendors converge on one direction. The show notes frame the episode around five topics: EMIB's origin, EMIB versus CoWoS, EMIB-T / EMIB-M and active bridges, the HIR, and Intel's top-side optical interconnect work. The episode is presented by Crusoe.

The origin argument is a roadmap exercise, not a product request. Intel aligned packaging milestones to silicon nodes (90, 65, 45, 32, 22 nm), which raised the question of which package attribute should scale at node cadence. Mahajan picked interconnect. He defined two metrics: IO per mm² (bump density, a vertical metric set by pitch) and IO per mm of die edge per package layer (wire escape, a lateral metric). Plotting escape density back to 90 nm showed roughly 10% improvement per generation. Asking "why not more?" led to the observation that organic packages are printed with coarser lithography than silicon, so silicon wiring could break the 10% slope. A second demand vector arrived at the same time, die disaggregation for cost and yield, first raised by the FPGA team, who were already stitching heterogeneous devices onto packages. In 2007 a visiting architect asked for what is now called fan-out wafer-level packaging. Mahajan showed him the silicon-patch idea, which the architect liked but thought "almost science fiction". Devendra Malik told him to file a patent. Sandeep Sunny solved the obvious failure mode (silicon cracking from expansion mismatch in an organic package) by cushioning the silicon on a soft pad. Mahajan also credits Bob Segman (former Intel fellow). The first patent described an open-cavity bridge: silicon in a cavity, cushioned, with die attached on top. The organising idea was interconnect "only where you need it", which he contrasts with a full silicon interposer.

The engineering section explains the ten-year gap between patent and HVM. The bridge was about half the thickness of an A4 sheet of paper. It needed a passive silicon process with four 2 µm thick metal layers where typical processes use one or two, plus thinning and handling, an embedding process borrowed from Intel's bumpless build-up layer work, precise placement of about 5,000 bumps in a tiny area, and a mixed joint where fine-pitch bumps with little solder sit next to coarse-pitch bumps with a lot of solder, all formed in one thermo-compression bond. Signal integrity was hard because on-die wires normally need active repeaters about every 500 µm, while the bridge had to carry signal about 6 mm with no boost. Small solder volumes also electromigrate and form brittle intermetallics under repeated heating, which Intel fixed by containing and designing the solder volume per pitch. Bump patterns had to match a standard chiplet link, first AIB and now UCIe. The timeline runs from PowerPoint into labs in 2012, integration of equipment, process, materials and design across 2012–13, manufacturing nuance in 2013, confidence to scale with HBM in 2014, and a public announcement around August 2014. The team grew from seven people in 2013 to about 150–200 by the first half of 2014, plus supplier teams. HBM was chosen as the first application against Wide IO2 (mobile) and other candidates because it was the most demanding case. If EMIB worked for HBM it would "waterfall" down to everything else. The first two programmes were an FPGA with HBM and an Intel graphics chip with HBM, starting at four HBM stacks.

The comparative and forward-looking sections make three claims. First, against CoWoS: a silicon interposer has similar pitch and wiring density to EMIB, but its area has to exceed the total die area it carries, so larger AI packages mean larger interposers (2×, 4× reticle) and fewer per wafer. Signals also pass through interposer TSVs, which adds length and an interposer-to-package pitch that must be designed for reliability, and every die region has to sit on fine-pitch interconnect. EMIB uses much less silicon, separates bridge fab and embedding from final assembly so losses do not compound, has no base-size limit, and scales to panel processing. Second, on the product line: "the original EMIB patent had everything", including EMIB-T (TSVs) and EMIB-M (MIM capacitors), but Intel first built the version without TSVs because it was simpler. That forced power to wrap around the bridge, which is "torturous in design". EMIB-T delivers power straight up, which allows multiple rails and voltage control. EMIB-M adds local capacitance for voltage-droop management. An active bridge with simple repeaters was shown in a paper last year. Third, on foundry posture: packaging dies from other foundries is "conceptually very similar", provided incoming die specs meet assembly requirements, and Intel is currently the only foundry packaging EMIB. Mahajan sees AI being used to find optimisation paths faster, to filter out yield-loss mechanisms in manufacturing, and eventually to build predictive digital twins for stress and reliability. On optics, Intel's published work focuses on top-side optics: light in and out of the package's top surface to add bandwidth density, with EIC-to-PIC attach, integrated light sources and a scalable PIC-to-system interface. Intel has a photonics IC fab and has shown "high yielding attach in some regions". He expects co-packaged optics to arrive "for power and density reasons", package to package rather than die to die.

The source has a scope gap. In the published transcript, Mahajan's answer to "what is the industry's biggest packaging gap" breaks off mid-sentence ("ask what kind of systems are going to") and jumps straight to Austin's next question. The HIR gap analysis is therefore missing from this source. The episode also gives no yield, cost, capacity, customer or EMIB-T schedule figures, so every investable number in the vault's EMIB thread still comes from third parties.

## Framework / Mental Model

**Name:** "Interconnect only where you need it" (Mahajan's framing): two-axis interconnect scaling, plus a decoupled-loss bridge architecture.

**Components.**

| Component | Definition | How the episode applies it |
|---|---|---|
| IO per mm² (vertical) | Bumps per unit die area, set by bump pitch | Fine pitch needed only at die-to-die IO edges; scaled with EMIB fine-pitch bumps |
| IO per mm per layer (lateral) | Wires escaping the die edge, per package layer | Organic slope ~10%/node; silicon wiring breaks the slope |
| Localisation | Fine wiring only in the IO region; fat wires elsewhere | Separates high-speed IO from power delivery; keeps expensive silicon small |
| Decoupled loss | Bridge fab, embed and assembly yield separately (known-good bridge) | Bridge losses "don't get compounded" with assembly; contrast with large interposers |
| Base-size independence | Package grows by adding bridges, not by enlarging a silicon base | 16–20 bridge packages; panel-scale path |
| Bridge feature ladder | Passive → TSV (EMIB-T) → MIM (EMIB-M) → active (repeaters) | Each step adds power or signal function at a different maturity |
| Standard link | Bridge designed to a chiplet PHY standard | AIB, then UCIe; UCIe-S (organic, no bridge) vs UCIe-A (advanced) |

**Methodology.** Start from which interconnect metric the system needs to scale (area density or edge escape). Put fine-pitch wiring only where die-to-die bandwidth is needed and keep power on coarse wiring. Then choose the packaging option by where yield loss compounds: if the silicon base has to grow with total die area, wafer use and compounding loss grow with the package, and if the base is a substrate with embedded bridges, scaling becomes a substrate-panel and embed/attach-yield problem. Mahajan treats it as a portfolio, "just like you use bridges only where you need them, you use CoWoS when you need it", and notes that many chiplet designs (UCIe-S) need no bridge at all.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Mahajan tenure at Intel | 34.5 years | [1×: Semi Doped transcript] |
| Max power when he started vs today | 4.5 W → ">1 kW" cooled | [1×: Semi Doped transcript] |
| Pathfinding horizon | 3–5 years out | [1×: Semi Doped transcript] |
| ITRS end / HIR start | 2016 | [1×: Semi Doped transcript] |
| Historic organic wire-escape improvement | ~10% per node (90 nm onward) | [1×: Semi Doped transcript] |
| First EMIB concept / patent era | 2007 (idea predates) | [1×: Semi Doped transcript] |
| Bridge thickness | ~half an A4 sheet | [1×: Semi Doped transcript] |
| Bridge metal stack | 4 thick metal layers, ~2 µm each (vs typical 1–2) | [1×: Semi Doped transcript] |
| Bumps in bridge region | ~5,000 in a very small area | [1×: Semi Doped transcript] |
| Repeater spacing on-die vs bridge length | ~500 µm vs ~6 mm unboosted | [1×: Semi Doped transcript] |
| Lab start / integration | 2012; 2012–13 | [1×: Semi Doped transcript] |
| Public announcement | ~August 2014 ("if I'm not mistaken") | [1×: Semi Doped transcript] |
| Team size | 7 (2013) → ~150–200 (1H14) + supplier teams | [1×: Semi Doped transcript] |
| First applications | FPGA + HBM; Intel graphics chip + HBM; started at 4 HBM | [1×: Semi Doped transcript] |
| Competing memory interface at the time | Wide IO2 (mobile) | [1×: Semi Doped transcript] |
| Chiplet link standard | AIB → UCIe (UCIe-S organic, UCIe-A advanced) | [1×: Semi Doped transcript] |
| Current large EMIB packages | "16, 20ish bridges" | [1×: Semi Doped transcript] |
| CoWoS interposer sizes cited | 2×, 4× reticle | [1×: Semi Doped transcript] |
| EMIB foundry exclusivity | "only foundry packaging EMIB today" | [1×: Semi Doped transcript] |
| Active-bridge (repeater) paper | published "last year" (2025) | [1×: Semi Doped transcript] |
| Optics focus | top-side optics; Intel photonics IC fab; "high yielding attach in some regions" | [1×: Semi Doped transcript] |
| Yield / cost / capacity / EMIB-T dates | not disclosed | [1×: Semi Doped transcript] |

Cross-reference (not from this source): the vault's EMIB numbers, which are 36/35 µm validated pitch, 25 µm under test, a 240 × 240 mm quarter-panel, MIM at 500 fF/µm² and 68–80% DC-drop reduction from TSVs, come from [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]. The 45–50% EMIB-T substrate yield comes from GF via the 2026-10-19 MRVL note. Ravi's qualitative mechanism lines up with both: the ECTC note says the limiter below 25 µm "shifts from bridge routing density → bump formation / placement / assembly yield", which is the same embed-and-attach step he calls the hardest.

## Contradiction Check

[[Theses/INTC - Intel]], §Industry Context "Advanced packaging: Foveros as competitive moat, not standalone differentiator". The claim that the "packaging-only foundry pivot is not a real strategic option" (reason 1: no external packaging-only customers) is challenged, not just softened. Mahajan treats foreign-foundry dies as a spec-compliance question rather than a technical barrier, and he places EMIB's hard yield step in substrate embedding and attach, a process Intel runs with a substrate ecosystem whatever its wafer yield. Together with the Google TPU packaging bookings already recorded in the thesis Mental Models, this supports moving the "foreclosed" language to "materialising, yield-gated". Reason 2 (the CHIPS 50.1% rule) is untouched. The thesis's "Foveros is a competitive moat for Intel-fabbed silicon" also needs a split: the source supports EMIB (2.5D) as the externally sellable product, consistent with [[Research/2026-07-14 - Intel Foveros Direct vs CoWoS Advanced Packaging - deep-dive]]. The source is low-signal on Insights #1, #2, #4 and #5 and on the 18A/14A triggers. One caution: the thesis Catalysts row "H2 2026 EMIB-T launches" sits awkwardly with Mahajan's "EMIB T will take a lot more work". The transcript is ambiguous about whether he meant EMIB-T or the active bridge, so treat this as a soft schedule-risk flag rather than evidence of a slip.

[[Theses/TSM - Taiwan Semiconductor]], Insight #1 (CoWoS as a $10B+ annuity with +20% pricing accepted) and Risk #6 (CoWoS overbuild). Ravi's critique, that interposer area has to grow with total die area so wafer use rises with package size, is the structural reason an EMIB alternative caps CoWoS-L pricing at the largest package sizes. It does not threaten CoWoS on mid-size packages, where TSMC's >98–99% 5.5× reticle yields remove the yield argument. The challenge is to the durability of the +20% pricing at the 4×+ reticle frontier, not to share. Bias check: TSMC's own CoWoS-L and CoPoS (panel) roadmap ([[Macro & Technology/CoWoS-to-CoPoS Panel-Level Packaging Transition]]) answers the "base size" critique directly, and Mahajan does not address it.

[[Theses/MRVL - Marvell Technology]], §Insights 1–2 (the EMIB-T second-source packaging seat). The episode supports EMIB as a real second source, with the inventor confirming the external-die model, and adds nothing on TPU v9 timing. Marvell's OMIB ("PIC only where needed") is the same localisation logic applied to optics, which fits Mahajan's top-side optics direction. That is a soft supporting read for the MRVL optics thread, with no new datapoint.

[[Theses/000660 - SK Hynix]]: HBM was EMIB's original design point because it was the hardest memory-attach case, so SK Hynix's EMIB testing (recorded in the INTC thesis) is a return to the founding use case, not a new qualification class. Low-signal for the thesis: it supports HBM attach optionality outside CoWoS but carries no volume figure.

Honest read: the source is mainly confirming history and mechanism. Its one non-trivial contribution is locating EMIB's yield problem in embed and attach rather than in bridge silicon, which reframes the EMIB-T yield datapoint. The rest supports existing vault positions, and the inventor has an obvious advocacy bias.

## Source Excerpts

> Ravi: "It turns out that generation over generation, we were getting 10% better, roughly ... So if there was a way by which you could do silicon wires instead of package wires ... perhaps you have a path to increase IO density."

> Ravi: "You get interconnect only where you need it. So you don't take the entire area and make interconnect, which is a difference from the silicon interposer."

> Ravi: "It's really easy to build a wafer and take small strips out of it. You get a lot of those strips. So the cost is mitigated by doing a bridge."

> Ravi, on the hardest step: "That's what took the most of our energy to figure out a way by which you embed them and get the yield up ... how do you do the attach where you have coarse pitch attach in the central regions and localized fine pitch attach at the edges?"

> Ravi, on CoWoS: "As you increase the size of the base, you get fewer and fewer die out of a wafer ... That's why you hear terms like 2X reticle, 4X reticle."

> Ravi, on EMIB: "Whatever losses you take, don't get compounded with the loss of the assembly at the end. There is no size or scaling limitation ... That's why you see packages with 16, 20ish bridges ... EMIB is easily scalable to a panel scale process."

> Ravi: "Actually the original EMIB patent had everything. It had M, it had T, all flavors ... we thought it was easier to develop a technology complex as it was without the through silicon vias."

> Ravi, on foreign dies: "It's not harder necessarily, conceptually very similar. You just have to make sure that the specs of the die that comes in for packaging meets what you require for your assembly process."

> Ravi: "Intel Foundry is the only foundry packaging EMIB today. And we have a pretty robust ecosystem that enables this packaging with EMIB."

> Ravi, on optics: "Eventually, and I hope it happens sooner than later, you will have co-packaged optics for power and density reasons. But it will be package to package."

Related: [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]], [[Sectors/Semiconductor Foundries]], [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]], [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]], [[Sectors/Optical Networking & Photonics]], [[Macro & Technology/Organic ABF to Glass-Core Substrate Transition]].
