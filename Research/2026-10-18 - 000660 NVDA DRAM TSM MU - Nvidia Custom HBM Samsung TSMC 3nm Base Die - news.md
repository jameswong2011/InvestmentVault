---
date: 2026-10-18
tags: [research, Semiconductors, DRAM & HBM Memory, 000660, NVDA, DRAM, TSM, MU, NVHBM, HBM4E]
sector: Semiconductors — DRAM & HBM Memory
ticker: 000660
source: 'https://wccftech.com/nvidia-custom-hbm-samsung-tsmc-3nm-base-die/'
source_type: news
propagated_to: ['000660', NVDA, TSM, MU, LRCX, AMAT, KLA]
---

# Nvidia Custom HBM: Samsung and TSMC Co-Develop the NVHBM Base Die on 3nm

## Thesis Delta

Consensus treats the HBM base die as a point of difference between memory makers. On that view SK hynix's early TSMC base-die alliance is part of its moat, and Samsung's 'turnkey' memory-plus-foundry pitch is its route back into Nvidia. The reports say Nvidia is erasing that difference for NVHBM. It is asking all three suppliers (Samsung, SK hynix, Micron) to build the base die on the same TSMC 3nm process, to an Nvidia design that pulls in the memory controller, and to use 1c DRAM for the core die. If so, the logic value in the stack moves to Nvidia, which owns the controller design, and to TSMC, which makes the N3 wafers. Competition between memory makers narrows to core-die yield, stacking and capacity. Samsung's qualification gap at Nvidia also gets smaller, because Nvidia no longer has to validate each vendor's own base-die sample. For [[Theses/000660 - SK Hynix]], this weakens the share-defence leg for the Feynman generation (2028 and later) and leaves the 2027 pricing leg intact or stronger: UBS has 2027 HBM demand up 91% with supply ~10% short. Conviction-trigger touch: none of HIGH (Rubin allocation print), LOW (HBM price print) or CLOSE (CXMT HBM qualification) is touched. This is a flag only, and conviction and status are unchanged.

## Summary

Wccftech (Omar Sohail, 18 October 2026, 06:23 EDT / 21:23 AEDT) rewrites a Seoul Economic Daily report. Nvidia's custom HBM, NVHBM, needs a more streamlined manufacturing flow than Samsung's usual turnkey model, where Samsung makes both the core die and the base die. Nvidia promises up to 30% more bandwidth than standard HBM4E at up to 15% lower power, and Wccftech ties it to the Feynman GPU generation. To get those gains consistently, Nvidia has reportedly asked Samsung, Micron and SK hynix to make the NVHBM base die on TSMC's 3nm node and the core die on sixth-generation (1c) DRAM. With one base-die process, Nvidia does not have to verify each vendor's sample separately. Samsung has accepted, which the outlet calls its first move away from turnkey. It keeps in-house core and base dies for standard HBM and is still evaluating its own foundry in case NVHBM demand outruns TSMC capacity. Wccftech adds a figure from an earlier estimate: Samsung's foundry loss shrank 41%, from ₩6.74T in 2025 to ₩3.92T in 2026, and it credits HBM for that.

The original Seoul Economic Daily article (Lee Seok-jin, published 18 October 17:59 KST / 19:59 AEDT) carries the mechanism and numbers. It frames the deal as a response to a two-sided memory bottleneck. On performance, HBM transfer speeds are not keeping up with GPUs. On supply, there is not enough HBM. Nvidia is co-designing the base die, the logic layer at the bottom of the stack that sets transfer speed, with Samsung and TSMC. The NVHBM base die takes in the memory controller that used to sit on the GPU, which frees GPU area for more compute. To fit the controller, the PHY (the circuitry that signals to external chips) was shrunk 60% versus standard HBM. That is why the base die needs an ultra-fine 3nm process. It also needs high yield to keep costs down. The industry puts TSMC N3 yield above 90% and Samsung Foundry's comparable SF2 at roughly 60%, so consolidating at TSMC is described as the stable choice for Nvidia.

The paper says the bigger driver is supply. UBS projects 2027 HBM demand at about 61.5B Gb, up 91% year on year, against new shipments of about 54.6B Gb, a shortfall of roughly 10%. Samsung's core-die capacity runs on 1c DRAM at Hwaseong Line 17 and Pyeongtaek P2, P3 and P4, and P5-1 (targeted to start the year after next) will be mainly 1c. Its 4nm base-die lines, though, exist only at Hwaseong Line 17 and part of P3, which cannot absorb custom-HBM volumes like NVHBM. TSMC fills that gap. At its Q3 briefing it said it would add two N3 lines at Fab 18 in Tainan, with mass production in 1H27 and 1H28, plus N3 at Arizona fab 2 (3Q27) and Kumamoto fab 2 (2028). The arrangement is not locked in. One industry official warned that TSMC N3 also serves HPC and smartphones, so allocations 'could hit a ceiling', and said Samsung Foundry is validating NVHBM base-die production on SF2. Another expert noted that the two companies already worked together on CoWoS four years ago.

Reuters (Kyu-seok Shim, 18 October, via The Star) confirms the core points as Seoul Economic Daily reporting from industry sources. It is the first time Samsung has worked with TSMC at the HBM manufacturing stage. Nvidia asked Samsung, SK Hynix and Micron to use TSMC's process for NVHBM base dies and 1c DRAM for core dies. NVHBM was unveiled in August, integrates Nvidia's custom memory controller into the base die, and is meant to standardise implementation across suppliers. Samsung accepted after an internal review, keeps its in-house model for standard HBM and other customers' custom products, and is assessing its own foundry for overflow. None of the three sources gives a volume, price, per-stack cost, timeline for SK hynix's or Micron's acceptance, or which Nvidia generation ships first. Only Wccftech names Feynman.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| NVHBM bandwidth vs standard HBM4E | Up to **+30%** | [2 sources: sedaily.com, wccftech.com; Nvidia claim] |
| NVHBM power vs standard HBM4E | Up to **−15%** | [2 sources: sedaily.com, wccftech.com; Nvidia claim] |
| PHY area vs standard HBM | Shrunk **60%** to fit the memory controller | [1×: sedaily.com] |
| Base-die process requested by Nvidia | TSMC **3nm**, for all three vendors (Samsung, SK hynix, Micron) | [3 reports; all trace to Seoul Economic Daily] |
| Core-die process requested | **1c** (sixth-gen) DRAM | [3 reports; one origin] |
| TSMC N3 yield (industry estimate) | **>90%** | [1×: sedaily.com, unnamed industry] |
| Samsung SF2 yield (industry estimate) | **~60%** | [1×: sedaily.com, unnamed industry] |
| UBS 2027 HBM demand | **~61.5B Gb**, **+91%** y/y | [1×: sedaily.com citing UBS] |
| UBS 2027 HBM new supply | **~54.6B Gb** → shortfall **~10%** of demand (arithmetic: 6.9B Gb ≈ 11%) | [1×: sedaily.com citing UBS; est.] |
| Samsung 1c core-die lines | Hwaseong L17; Pyeongtaek P2, P3, P4; P5-1 (mainly 1c) targeted ~2028 | [1×: sedaily.com] |
| Samsung 4nm base-die lines | Hwaseong L17 + part of Pyeongtaek P3 only | [1×: sedaily.com] |
| TSMC Fab 18 (Tainan) new N3 lines | **2** lines; MP **1H27** and **1H28** | [1×: sedaily.com citing TSMC Q3 briefing] |
| TSMC Arizona fab 2 N3 | MP **3Q27** | [1×: sedaily.com citing TSMC] |
| TSMC Kumamoto fab 2 N3 | MP **2028** | [1×: sedaily.com citing TSMC] |
| Samsung foundry operating loss | **₩6.74T** (2025) → **₩3.92T** (2026), **−41%** | [1×: wccftech.com, 'earlier estimation'] |
| NVHBM unveiled | August 2026 | [web: thestar.com.my / Reuters] |
| Prior Samsung–TSMC cooperation | CoWoS packaging, ~4 years ago | [1×: sedaily.com, unnamed expert] |

Vault links: [[Theses/000660 - SK Hynix]] (primary, High weight), [[Theses/NVDA - Nvidia]] (Medium), [[Theses/TSM - Taiwan Semiconductor]] (N3 capacity), [[Theses/MU - Micron Technology]] (named as asked vendor), sectors [[Sectors/DRAM & HBM Memory]] (the DRAM ETF sleeve transmits here), [[Sectors/Semiconductor Foundries]], [[Sectors/Compute & AI Compute Accelerators]]. Weak match: [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]] via TSMC N3 line adds and the 1c DRAM ramp. Neither source names a tool order, so these are left for review.

## Contradiction Check

**Challenges** [[Theses/000660 - SK Hynix]] on the durability of its HBM share lead (Bull Case and moat framing: TSMC base-die partnership plus first-to-qualify at Nvidia). If Nvidia specifies the base die and fixes it at TSMC N3 for every vendor, SK hynix's head start on TSMC-made base dies stops being exclusive. The step Samsung has historically failed at Nvidia, per-vendor qualification, also gets simpler, because Nvidia validates one base-die process instead of three. What stays differentiated is core-die 1c yield, TSV/stacking yield, thermal behaviour and capacity. Those are real SK hynix strengths, but they are narrower and more easily copied than a logic-die co-design edge. The timing matters for the book. Wccftech places NVHBM at Feynman, after Rubin and HBM4E-class, so Rubin-generation allocation is not touched by this report. The share-dilution risk sits in 2028 and later, the same window the thesis already flags for commodity-DRAM supply. That is an inference from the source's generation mapping, not a source claim. Treat the Feynman attribution as single-sourced.

**Supports** the 000660 pricing leg and the [[Sectors/DRAM & HBM Memory]] tight-supply view. UBS's 2027 numbers (demand +91%, supply ~10% short) and Samsung's base-die capacity limits both argue that HBM stays short through 2027. Nvidia standardising on TSMC partly reflects that it cannot get enough HBM. A buyer that is short of supply has less room to squeeze price, so the near-term LOW trigger (HBM price print) is not touched. Open question for `$sync`: who pays for the TSMC N3 base-die wafer. If the memory maker buys it, a high-cost logic wafer replaces an in-house 12nm/4nm-class die and per-stack margin compresses. If Nvidia supplies it (consigned), the memory maker's revenue per stack shrinks while its margin percentage may hold. None of the sources answers this, so it should be carried as an unresolved risk, not an assumption.

**Supports** [[Theses/NVDA - Nvidia]] on platform control. Pulling the memory controller into a base die that Nvidia designs means Nvidia owns more of the memory subsystem's IP. It frees GPU die area for compute, and it turns three memory suppliers into interchangeable sources on one specification. That improves Nvidia's sourcing leverage and qualification speed, and it is a commoditise-the-complement move against memory makers' pricing power over the long run. The risk side for NVDA is concentration: base die, GPU and CoWoS would all sit on TSMC, and the industry official's 'allocation ceiling' warning on N3 is a genuine bottleneck flag.

**Supports** [[Theses/TSM - Taiwan Semiconductor]] (not held, read-through only). Every NVHBM stack adds an N3 logic die, and the Fab 18, Arizona and Kumamoto N3 adds give it somewhere to run. Samsung SF2 validation as a fallback (~60% yield vs >90%) is the competitive check to watch. For [[Theses/MU - Micron Technology]], the same standardisation logic applies: Micron loses any base-die differentiation and gains easier qualification. For the DRAM ETF, the net effect is roughly neutral on share and positive on 2027 tightness. Caveats: every figure traces to one Seoul Economic Daily report built on unnamed industry sources, and Reuters and Wccftech are rewrites, not independent confirmation. SK hynix's and Micron's acceptance is not reported. The Samsung foundry loss figures are an 'earlier estimation' of unclear origin. Action for `$sync`: Log on 000660 (Feynman-era share-defence caveat; base-die cost-allocation open question), NVDA (memory-subsystem control), TSM read-through; sector Recent Research on DRAM & HBM Memory and Semiconductor Foundries; no conviction or status change.

## Source Excerpts

> "NVIDIA has also promised that the in-house solution can deliver up to 30 percent more memory bandwidth than standard HBM4E while utilizing up to 15 percent lower power draw." (Wccftech)

> "With only TSMC's 3nm process being used for the base die, NVIDIA won't have to verify each vendor's sample separately, saving valuable time and resources." (Wccftech)

> "To make room for the controller on the base die, the physical layer, the circuitry that exchanges electrical signals with external chips, was shrunk by 60% from standard HBM." (Seoul Economic Daily)

> "Investment bank UBS projects HBM demand next year at about 61.5 billion gigabits, a 91% increase from this year. New shipments from memory makers, by contrast, are expected to reach only 54.6 billion gigabits, leaving a supply shortfall of about 10% against demand." (Seoul Economic Daily)

> "TSMC's 3-nanometer lines also make chips for high-performance computing and smartphones, so allocated volumes could hit a ceiling. Samsung Foundry is therefore validating NVHBM base die production on its 2-nanometer process." (Seoul Economic Daily, unnamed industry official)

> "The move would mark the first time Samsung has worked with the Taiwanese contract chipmaker at the HBM manufacturing stage." (Reuters)

Also reported by: https://en.sedaily.com/finance/2026/10/18/samsung-to-tap-tsmc-3-nanometer-lines-for-nvidia-custom-hbm (original report, full text used above), https://www.thestar.com.my/tech/tech-news/2026/10/18/samsung-to-use-tsmc-technology-for-nvidia039s-next-generation-memory-chips-seoul-newspaper-reports (Reuters), https://economictimes.indiatimes.com/tech/technology/samsung-to-use-tsmc-technology-for-nvidias-next-generation-memory-chips-report/articleshow/135029867.cms (Reuters syndication, not fetched).
