---
date: 2026-10-04
tags: [research, semiconductors, cbrs, tsm, nvda]
sector: 'Semiconductors — AI accelerators / wafer-scale compute'
ticker: CBRS
source: 'https://irrationalanalysis.substack.com/p/practical-parametric-yield'
source_type: deep-dive
propagated_to: [CBRS, NVDA, AVGO, MRVL, 6857, TSM, LITE]
---

# Practical Parametric Yield (Featuring Cerebras)

*Irrational Analysis (free post), published 2026-10-04. Author is a post-silicon validation engineer who discloses being heavily invested in semiconductors; positions not itemised. Primary name: [[Theses/CBRS - Cerebras Systems]] (thesis exists, not in the live book). Cross-reads: [[Theses/NVDA - Nvidia]], [[Theses/MRVL - Marvell Technology]], [[Theses/6857 - Advantest]], [[Theses/TSM - Taiwan Semiconductor|TSM]] (foundry/PDK quality), [[Theses/AVGO - Broadcom|AVGO]] (Jalapeño), [[Theses/LITE - Lumentum|LITE]] (demo conditions).*

## Thesis Delta

Consensus debates Cerebras as a product question (is wafer-scale inference better or worse than Nvidia and the ASIC field?) and treats hardware gross margin and the supply ramp as functions of demand, customer concentration and TSMC wafer allocation → this source argues the product can be good while supply is bad, because the binding constraint is **parametric (product-level) yield of a fully assembled wafer-scale system**, a test-and-tuning physics problem that Cerebras structurally cannot solve with the industry's normal tools (discard, down-bin into cheaper SKUs, or socket-test before final assembly) [1×: IA]. The author calls this "the only thing that matters for the next 12–18 months" for the stock [1×: IA]. The delta for the vault: CBRS hardware gross margin and unit supply should be modelled as yield-gated, not demand-gated; the CS-4 enclosure (better power delivery and cooling around the same WSE-3 silicon) is the first relief valve, and the author's falsifiable timing is a hardware revenue and gross-margin inflection in **H1 2027** [1×: IA]. Bigger design fixes (per-region voltage domains, DVFS, decoupled clocks, PVT-tolerant custom cells) would only arrive with WSE-4, which turns the next silicon generation from a performance story into a yield/margin story.

Conviction-trigger touch (flag only, for `/sync`): bears on whatever CBRS trigger is keyed to hardware gross margin or system shipments; H1 2027 reported hardware GM is the observable. No status or conviction change implied.

## Summary

The article's core claim is that **clock speed, power draw and final product-level yield are economic choices, not design choices**. Manufacturing variation in lithography, etch and deposition shows up to designers as Gaussian distributions over device attributes — threshold voltage, leakage power, rise time, parasitic resistance. The industry handles this with a standard flow: design simulates and margins circuits at ±2 sigma process variation; the foundry (TSMC, Intel Foundry, Samsung Foundry) runs a deliberately over/under-doped *characterization lot* whose process corners are known in advance; post-silicon validation finds one set of default configuration parameters that passes at all corners; then mass production starts with each chip's corner unknown. Done properly, parametric yield — the yield left after catastrophic (defect) failures are already discarded — lands around 95% [1×: IA]. Voltage and temperature add further variation, hence "PVT" (process, voltage, temperature). Catastrophic yield decides which cores are alive; parametric yield decides how fast they run and how much power they burn.

The author shows parametric yield in public SKU stacks. AMD's four 64-core Turin SKUs are the same silicon, separated by base/boost clocks and power (the 9575F draws 33% more power than the 9535) [1×: IA]; the split is parametric, not defect-driven. Illustratively (his numbers are explicitly made up), if only the top ~30% of chiplets qualify for the high-frequency part, the other ~70% are "yield harvested" into slower, cheaper SKUs rather than thrown away. Nvidia's gaming Ti/Super refreshes, roughly six months after launch, are higher bins of the same die (GP104 is cited as one die, two products): the delay is the time needed to stockpile enough top-percentile parts. Process corners (FF/TT/SS plus skewed SF/FS) are a dartboard the fab throws at blindfolded; fast corners hit clock targets easily but leak and run hot. The system integrator has its own dartboard of power-delivery and thermal tolerances. The engineering job is to bake enough margin across PVT that parametric yield, and therefore the economic outcome, is optimal.

Because post-silicon validation reports what reality looks like and product management then picks clocks and the SKU stack, engineering-sample clock leaks are meaningless without knowing the corner. Every chip has a three-region voltage/frequency (shmoo) response: a linear region with good gains, a diminishing-returns region, and an asymptotic region where 20–25% more voltage buys only 3–5% more speed [1×: IA]. Healthy products ship at the green/yellow edge with opportunistic boost; AMD RX Vega (blamed on Raja Koduri's design group) and Nvidia Ampere gaming (blamed on Samsung Foundry) shipped deep into yellow, sometimes red. DVFS and thermal design power (TDP, the *sustained* ceiling; instantaneous peaks are much higher) make the problem multidimensional: allocating a power budget across blocks, avoiding hot spots when a workload stresses one block, and deciding whether "race to idle" beats steady efficiency, all on top of PVT variation.

A long middle section ("be first, be smarter, or cheat", after the Margin Call line) argues that semis are largely self-policed and that demo numbers are often taken under flattering conditions; the only proof is volume samples tested independently. That frames the author's reading of SemiAnalysis' OpenAI "Jalapeño" coverage: a reported 25% perf/watt delta between A0 and B0 steppings is, to him, a catastrophic red flag rather than a positive, implying A0 was broken and parametric yield poor. The final section applies all of this to Cerebras. Ordinary accelerators are reticle-sized dice that can be tested, characterised and tuned at die level before costly packaging. Cerebras must get acceptable parametric yield on **84 reticles on one wafer** [1×: IA], cannot discard slow or hot regions, cannot sell weaker wafers as a cheaper SKU, and can only partially tune registers. Its wafers must be assembled into the final system with custom vertical power delivery and bespoke cooling before meaningful system-level test, and no test rig exists with economics anywhere near a socketed GPU/ASIC rig. The author thinks parametric yield is the existential problem Cerebras has prioritised least, and that it has only recently started to take it seriously. He reads the CS-4 doubling of both IO and core clocks on unchanged WSE-3 silicon ("WSE3-turbo") as evidence that WSE-3 had been running far down the V/F curve, held back by thermals and power-supply ripple, and that CS-4's improved enclosure moved it up the curve.

## Framework / Mental Model

**Name:** Parametric yield as an economic dial (the author's "clock, power and yield are economic choices" model), with a wafer-scale penalty overlay.

**Components:**

| Component | Definition | Investment read |
|---|---|---|
| Catastrophic vs parametric yield | Catastrophic = defect-killed dice/cores (defect density). Parametric = how many survivors meet clock/power/thermal spec across PVT | Analysts usually model defect density; parametric yield is the hidden margin variable |
| PVT corners | Process ±2σ (FF/TT/SS, skewed SF/FS); voltage simulated ±10%, characterised ±5% (sometimes ±3% with tighter customer power delivery); temperature -20/+110°C standard, -40/+125°C extended, 0–70/90°C reduced | A spec is only meaningful with its corner stated |
| V/F (shmoo) curve | Linear → diminishing → asymptotic regions | Where a product ships on this curve tells you how much headroom design and enclosure left |
| Economic levers | (1) discard out-of-spec parts, (2) down-bin into cheaper SKUs (yield harvesting), (3) tune per-part registers/voltage | Lever count = how gracefully a vendor monetises the Gaussian tail |
| Test flow | Wafer-level ATE (Teradyne, Advantest) for basic health → system-level test of packaged parts for tuning | The costlier the item when first truly testable, the worse a parametric miss hurts |
| DVFS / TDP | Dynamic voltage-frequency scaling within a sustained power ceiling across many blocks and sensors | Granular power control is how you recover parametric yield after manufacturing |
| Stepping deltas | A0→B0 (or vs target) clock/perf-watt miss after characterisation: 5–10% modest, ~15% severe, ~25% catastrophic | Heuristic for reading tape-out and stepping disclosures |

**Methodology (how to re-apply):** For any accelerator story, ask (a) how many independent reticles must all meet spec together, (b) how many of the three economic levers the vendor can pull, (c) at what assembly stage the part first gets realistic system-level test and how much value is sunk by then, (d) where on the V/F curve the shipping clock sits relative to what the enclosure allows, and (e) whether demo/benchmark conditions (temperature, cooling, channel length, voltage) match production. Wafer-scale compute scores worst on (a)–(c) by construction; the remedy sits in (d) via enclosure and in future silicon via finer voltage/clock domains.

## Evidence

| Data point | Value | Tag |
|---|---|---|
| Typical parametric yield after catastrophic failures removed, if flow executed well | ~95% | [1×: IA] |
| Process corner margin used in design simulation | ±2 sigma | [1×: IA] |
| Voltage corners: simulated / characterised / tight-spec option | ±10% / ±5% / ±3% | [1×: IA] |
| Temperature corners: standard / extended / reduced | -20 to +110°C / -40 to +125°C / 0 to 70 or 90°C | [1×: IA] |
| AMD Turin 64-core SKUs on the same silicon | 4 SKUs; 9575F draws 33% more power than 9535 | [1×: IA] |
| Illustrative high-bin share (author's made-up example) | top ~30% of chiplets → 9575F; ~70% harvested to lower SKUs | [1×: IA, illustrative] |
| Nvidia gaming Ti/Super cadence | ~6 months after base SKU, to stockpile top bins (GP104 example) | [1×: IA] |
| V/F asymptotic region | +20–25% voltage → +3–5% speed | [1×: IA] |
| Stepping-miss heuristic after characterisation | 5–10% modest; ~15% severe; 25% catastrophic | [1×: IA] |
| OpenAI Jalapeño A0→B0 perf/watt delta (as reported by SemiAnalysis, read by author as red flag) | 25% | [1×: IA citing SemiAnalysis] |
| Jalapeño process node | TSMC N3P (author ranks N5/N4P PDK best, N3P second; N3E/N3P regressions ~2 years ago mostly fixed) | [1×: IA] |
| Competitor undervolt claim vs author's validated figure | -18% claimed; author's work found -12% to -14%; -10% committed to customers | [1×: IA, obfuscated] |
| Laser demo conditions | lasers normally run at ≥40°C die temp; Lumentum UHP demo at OFC 2026 ran at 30°C | [1×: IA] |
| Marvell DesignCon 2025 demo | 3nm 1.6T optical DSP with very aggressive cooling | [1×: IA] |
| Alphawave PCIe 7 demo | 1e-12 BER on a relatively short channel vs marketing claims for lossier channels | [1×: IA] |
| DVFS illustrative scenario | 100W TDP, 10 blocks, 1,000 sensors | [1×: IA, illustrative] |
| Cerebras reticles per wafer needing parametric pass | 84 | [1×: IA] |
| Normal accelerator scrap per failed package | 1–2 reticle-sized logic dice + 4–6 HBM stacks + CoWoS-L area | [1×: IA] |
| Cerebras timeline | founded 2015; WSE-1 2019; WSE-3 2024; upgraded WSE-3 enclosure (CS-4) 2026 | [1×: IA] |
| CS-4 vs CS-3 clocks (same WSE-3 silicon, "WSE3-turbo") | IO and core clocks both doubled | [1×: IA] |
| Expected hardware revenue / gross-margin inflection | H1 2027 | [1×: IA, opinion] |
| WSE-3 private briefing / public AI day | 12 Mar 2024 (Colovore) / 19 Mar 2024 (alongside GTC) | [1×: IA] |
| Failed 2024 raise → G42 deal + option | ~2 months after the failed round, per slides shown to author | [1×: IA, unverified] |

**Author's WSE-4 design-lever list (explicitly guesses, no inside information) [1×: IA]:**

1. Granular voltage control by splitting the power grid — CS-4 renders suggest modular power delivery, for serviceability and possibly per-reticle (or finer) voltage adjustment.
2. DVFS for the compute cores.
3. Decoupled compute, SRAM and NoC clocks.
4. New custom cells more tolerant of PVT variation (author suspects WSE-3 used mostly standard PDK cells; flags he may be wrong).

**Enclosure mechanism:** JP (Cerebras, per the author's conversations) singled out resistive and inductive parasitics. Parasitic resistance = power/efficiency loss; parasitic inductance = supply ripple = stability problems; skewed corners (SF, FS) are the most ripple-sensitive. Better cooling plus lower ripple is the author's explanation for the clock doubling. Cerebras (Sean) was "very evasive" on per-reticle voltage domains; the author's guess is that WSE-3 has one unified power grid with no voltage-tuning escape route [1×: IA].

## Contradiction Check

**Anchor: [[Theses/CBRS - Cerebras Systems]] — the hardware gross-margin and supply-ramp assumption.** I don't have the thesis text in this drafting context, so this is framed as which element the source tests rather than a quote of the §section. Any CBRS thesis that models hardware gross margin rising with scale, or system shipments limited mainly by demand, TSMC wafer allocation or customer concentration (G42/OpenAI), is **challenged** on mechanism: the source says the cap is per-system parametric yield, which scale alone does not fix because every wafer must pass in all 84 reticles and can be neither binned down nor cheaply pre-tested. It is **supported** on direction if the thesis expects CS-4 to be a margin step-up: the author thinks CS-4 product-level yield will be "significantly better" and that numbers should improve by H1 2027. Net: a timing and mechanism challenge, not a thesis break. The open question to carry into `/sync`: does CBRS disclose (or let us infer from hardware GM and system unit counts) a CS-3 → CS-4 yield step, and does WSE-4 add sub-wafer voltage/clock domains? If H1 2027 hardware GM does not inflect once CS-4 is in volume, the yield-gated read gets stronger and the margin-recovery path shifts out to WSE-4. This is a falsifiable trigger.

**Cross-check with prior vault notes:** read alongside [[Research/2026-08-19 - CBRS NVDA - SemiAnalysis Cerebras CS-4 - deep-dive]] (CS-4 system coverage), [[Research/2026-08-19 - CBRS NVDA VICR - Irrational Cerebras Supernova - news]] (same publication's earlier Cerebras coverage) and [[Research/2026-07-13 - CBRS - WSE Workload Price-Performance Deep Dive]] (workload economics). This note adds the supply-side physics those notes leave open: price-performance can be excellent on a per-system basis while the number of shippable systems, and their cost, is set by parametric yield. Also note the analyst disagreement: IA reads the 25% Jalapeño A0→B0 delta as catastrophic, the reverse of SemiAnalysis' framing. That bears on custom-ASIC competition narratives for [[Theses/NVDA - Nvidia]] (a weaker OpenAI ASIC ramp is mildly Nvidia-positive), and on AVGO as the possible design partner, though the author assigns no blame between Broadcom and OpenAI.

**Other cross-reads (low weight):** [[Theses/MRVL - Marvell Technology]] — the 3nm 1.6T DSP DesignCon 2025 demo used very aggressive cooling, a reminder to discount demo specs against production thermals ahead of Investor Day claims; no thesis element is contradicted. LITE — the OFC 2026 UHP laser demo ran at 30°C against a ≥40°C norm, the same demo-conditions caveat. [[Theses/6857 - Advantest]] — wafer-level ATE is named as standard flow, but the article argues Cerebras' real bottleneck is system-level test that ATE does not solve, so there is no incremental test-intensity read. TSM — N3P PDK described as second-best globally and largely repaired; no foundry blame is assigned for Cerebras' issue, which the author calls inherent to wafer-scale rather than a foundry fault.

**Mental-model triggers (candidate, for `/sync` to confirm against the vault list):** supply-constrained-not-demand-constrained (the product is good, the output is capped by yield); and an engineering trade-off with no free lunch (wafer-scale removes interconnect overhead but forfeits binning and pre-assembly test). Honest read: this is a high-signal source for CBRS on mechanism, single-source and partly speculative (the clock-doubling and unified power grid points are the author's guesses), so treat it as a hypothesis to test against H1 2027 reported numbers, not as confirmed fact.

## Source Excerpts

> "Clock speed, power draw, and final product-level yield are an economic choice, not a design choice."

> "Understanding why Cerebras is disproportionately harmed by parametric yield and how they could mitigate this problem is key to understanding the stock. I would argue it is the only thing that matters for the next 12-18 months for them."

> "Cerebras has to effectively get good parametric yield on 84 reticles on the same wafer."

> "I think the parametric (product-level) yield of this new system will be significantly better. They have supply issues now because this CS-4 product is only just starting to ramp. Probably have to wait until H1 2027 to see hardware revenue and gross margin inflection."

> "I believe Cerebras is getting killed by parametric yield issues which destroy hardware gross margins and severely limit supply."
