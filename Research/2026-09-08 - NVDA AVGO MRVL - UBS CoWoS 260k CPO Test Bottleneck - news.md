---
date: 2026-09-08
tags: [research, daily-intel-triage, news, semiconductors, advanced-packaging, CoWoS, CPO, CoPoS, NVDA, AVGO, MRVL, TSMC, ASE]
sector: Compute & AI Compute Accelerators
ticker: NVDA
propagated_to: [NVDA, AVGO, MRVL]
source: 'https://allweatherfinance.com/this-years-semiconductor-highlights-advanced-packaging-evolves-towards-3d-system-integration-cpo-manufacturing-bottlenecks-lie-in-testing/'
source_type: news
---

# 2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck

## Thesis Delta
Consensus still prices the AI packaging/optics chain as a TSMC CoWoS capacity story that eases as TSMC adds wpm and OSATs soak spillover — with CPO treated as a 2027+ optionality layer behind Tomahawk/optical-DSP attach. AllWeatherFinance's SEMICON Taiwan 2026 roundup of UBS / Citi / Nomura instead implies a full-chain shift: UBS lifts eoy-2027 CoWoS to **260k wpm**, puts 5.5× mask at **>98% yield**, calendars 14× / **20-Hi HBM in 2028** and **24-Hi in 2029**, marks CoPoS POR mid-2027 / MP 2028 with ASE CoW spillover in H2-2027, and maps TSMC COUPE **200G/ch 2026 → 400G/ch 2030** — while Nomura flags the **post-EIC/PIC bond Insertion-2 test step** and **tool lead times out to two years** as the binding CPO mass-production bottleneck, not the photonic design itself. Non-consensus overlay versus [[Theses/NVDA - Nvidia]]: merchant GPU attach stays CoWoS/HBM-constrained further out the stack (20-Hi/24-Hi, panel CoPoS) even as front-end capacity expands; versus [[Theses/AVGO - Broadcom]]: CPO/InP/optical-engine test throughput — not just Tomahawk silicon — becomes the rate-limiter for high-density switch attach; versus [[Theses/MRVL - Marvell Technology]]: custom-silicon/optics seats inherit the same Insertion-2/3 known-good-die discipline and OSAT spillover geometry. No conviction or status change — this is SEMICON sell-side color, not a foundry or customer print.

## Summary
AllWeatherFinance (2026-09-08) synthesizes three SEMICON Taiwan 2026 research notes — UBS on TSMC 3DFabric / advanced-packaging capacity, Citi on CPO process (active coupling and automated bonding), Nomura on post-bond testing and equipment lead times — into six exhibition highlights: advanced packaging upgrading toward 3D system integration; CoWoS continuing to expand and shifting work to OSAT; CPO accelerating toward mass production; testing emerging as a new bottleneck; key-equipment delivery times lengthening; and the AI ASIC ecosystem maturing further. The framing thesis across all three houses is that AI semiconductor expansion is migrating from front-end wafer/fab adds to **full-chain** capacity (packaging, optical interconnects, test, tools), so the next binding constraints sit downstream of the logic die.

UBS's packaging roadmap is the load-bearing capacity print. TSMC's 5.5× CoWoS mask is already in mass production at **>98% yield**; the path extends to a **14× mask in 2028** co-timed with **20-layer HBM stacking**, then **24-layer HBM in 2029**. Separately, UBS raises its **end-of-2027 CoWoS capacity forecast to 260,000 wafers/month** — the headline number for Live Portfolio CoWoS-constraint tracking — while noting TSMC is taking a more cautious stance on H2-2027 CoWoS expansion, with some CoW outsourcing expected to spill more to **ASE**, i.e. advanced packaging capacity migrating from captive TSMC lines into the OSAT layer. Panel-level CoPoS (310×310 mm²) is framed as gaining equipment-supplier confidence: TSMC aims to complete process and equipment selection by **mid-2027** and reach mass production in **2028**. Optical interconnects sit on the same 3DFabric system-integration path: UBS cites TSMC's **COUPE** roadmap at **200G per channel in 2026**, scaling to **400G per channel by 2030**, motivated by a TSMC speaker's bandwidth gap — AI compute demand growing ~**3× every two years** while I/O bandwidth grows only ~**1.4×**, so copper limits push optical further into the package.

CPO manufacturing, per Citi and Nomura, is past "can it be done" and into "can it be done stably at volume." Citi maps the integration stack — EIC, PIC, lenses, fiber/FAU — and flags **active coupling** (real-time optical-power feedback + multi-axis positioning) as the step that still needs faster alignment, more parallelism, and higher automated-bonding maturity once true mass production starts. Nomura focuses on **Insertion 2**: the test insertion after EIC and PIC complete wafer bonding. Throughput is currently low enough that the supply chain is debating whether to skip the step; Nomura argues skipping shortens cycle time but leaves yield and supply-chain responsibility gaps that later insertions cannot fully cover. UBS expects the industry to **simplify Insertion 2** and lean harder on **Insertion 3** (single optical-engine test). Chroma, presenting at the show, pushed a **"shift-to-middle"** test philosophy: on high-density extended-scale switches, a single bad optical engine can scrap the entire CoWoS-level package, so **100% known-good verification at Insertion 3** may become a mass-production prerequisite. Nomura also reports that delivery times for some key equipment have stretched to **two years** — a capacity-side constraint that sits alongside factory-space limits and reinforces why packaging/CPO/test tool lead times now matter as much as leading-edge wafer starts for NVDA GPU, AVGO switch/XPU, and MRVL custom/optics attach timing.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Event / sources | SEMICON Taiwan 2026; UBS + Citi + Nomura research via AllWeatherFinance 2026-09-08 | [web: allweatherfinance.com] |
| Six exhibition highlights | 3D system integration; CoWoS→OSAT spill; CPO MP acceleration; test bottleneck; equipment lead-time stretch; AI ASIC ecosystem maturity | [web: allweatherfinance.com] |
| UBS CoWoS capacity | End-2027 forecast raised to **260,000 wafers/month** | [web: allweatherfinance.com / UBS] |
| 5.5× CoWoS mask | Mass production; yield **>98%** | [web: allweatherfinance.com / UBS] |
| 14× mask + HBM stack | **2028**: 14× mask + **20-Hi HBM**; **2029**: **24-Hi HBM** | [web: allweatherfinance.com / UBS] |
| CoPoS panel | 310×310 mm²; equipment suppliers gaining MP confidence; **POR / tool select mid-2027**; **MP 2028** | [web: allweatherfinance.com / UBS] |
| ASE / OSAT spillover | TSMC more cautious on H2-2027 CoWoS adds; more CoW outsourcing expected at **ASE** (OSAT layer) | [web: allweatherfinance.com / UBS] |
| COUPE optical roadmap | **200G/channel in 2026** → **400G/channel by 2030** (TSMC via UBS) | [web: allweatherfinance.com / UBS] |
| Compute vs I/O gap | AI compute ~**3× / 2 years**; I/O bandwidth ~**1.4×** — copper limits → optical in-package | [web: allweatherfinance.com / TSMC speaker] |
| Citi CPO process focus | Active coupling + automated bonding; EIC/PIC/lens/fiber-FAU integration; need faster alignment, parallelism, automation at MP | [web: allweatherfinance.com / Citi] |
| Nomura Insertion 2 | Post **EIC/PIC wafer-bond** test; low throughput; skip debated; Nomura: skip shortens cycle but loses yield/responsibility coverage | [web: allweatherfinance.com / Nomura] |
| UBS Insertion 2→3 | Industry may simplify Insertion 2; increase reliance on Insertion 3 (single optical-engine test) | [web: allweatherfinance.com / UBS] |
| Chroma shift-to-middle | High-density switch: one bad optical engine can scrap CoWoS-level package → **100% known-good Insertion 3** may be MP prerequisite | [web: allweatherfinance.com / Chroma] |
| Equipment lead times | Some key tools extended to **~2 years** (Nomura) | [web: allweatherfinance.com / Nomura] |
| Chain thesis | AI semi expansion shifting from front-end capacity to full-chain (packaging, CPO, test, equipment) | [web: allweatherfinance.com] |

## Contradiction Check
**Supports / tightens** [[Theses/NVDA - Nvidia]] CoWoS-and-HBM constraint framing without firing a named Conviction Trigger: a UBS **260k wpm eoy-2027** print and a calendared path to **20-Hi (2028) / 24-Hi (2029)** plus panel **CoPoS MP 2028** are consistent with merchant-GPU attach remaining packaging- and stack-height-bound even as TSMC expands — i.e. the bottleneck migrates up the stack (larger masks, taller HBM, panel substrates, optical I/O) rather than disappearing when front-end wafers free up. ASE spillover in H2-2027 is mildly constructive for multi-source packaging availability but does **not** by itself clear NVDA substrate scarcity; it redistributes who runs CoW steps. COUPE 200G→400G is roadmap color for in-package optics on the 3DFabric path, not a substitute for NVLink/Ethernet volume ships. Treat as SEMICON sell-side capacity calendaring, not a TSMC official capacity guide or Nvidia confirmation.

**Supports** [[Theses/AVGO - Broadcom]] networking / CPO / InP substrate thesis and the call-side framing that optical-engine and packaging constraints bind AI switch/XPU attach: Citi's active-coupling automation gap, Nomura's Insertion-2 throughput problem, Chroma's 100% known-good Insertion-3 requirement for high-density switches, and **2-year tool lead times** all push the rate-limiter downstream of Tomahawk/DSP silicon into **test and bonding throughput**. That is constructive for AVGO's optical/CPO franchise if Broadcom and its OSAT/test partners clear the Insertion-2/3 discipline first — and a timeline risk if tool lead times and known-good-die coverage slip CPO MP. Does **not** print a new AVGO revenue number, customer rank, or CoWoS allocation award; does **not** create an AVGO Conviction Trigger fire. Prior vault CoWoS sold-out / 52–78 week lead-time color (Sep-4 Anthropic/XPU roadmap note) remains directionally consistent with UBS still lifting 2027 capacity while flagging H2-2027 caution and OSAT spill.

**Supports competitive geometry for** [[Theses/MRVL - Marvell Technology]] custom-silicon and optics seats on the same full-chain constraints: OSAT spillover, panel CoPoS, and CPO test discipline are TAM-level packaging/optics infrastructure, not a Marvell-specific foundry or Google-seat award. Useful as overlay evidence that custom XPU/DSP/optics programs share the Insertion-2/3 and tool-lead-time bottleneck with merchant GPU and AVGO switch attach — **not** a substitute for Marvell-disclosed commercial wins. No MRVL → HIGH path from this note alone.

**Process / provenance caveats.** Primary is an AllWeatherFinance synthesis of UBS/Citi/Nomura SEMICON notes, not the underlying PDFs; figures (260k wpm, >98% yield, 14×/20-Hi/24-Hi, CoPoS mid-2027/2028, COUPE 200G/400G, 2-year tool LT) should be treated as sell-side exhibition color pending primary-broker confirmation. Article text mistranslates CPO once as "Consumer Product Owners" and ASE once as "Application Service Provider" — corrected here to **co-packaged optics** and **Advanced Semiconductor Engineering (OSAT)**. No conviction or status change on NVDA, AVGO, or MRVL.

## Source Excerpts
> "UBS focuses on TSMC's 3D Fabric and advanced packaging capacity expansion, raising its CoWoS capacity forecast for the end of 2027 to 260,000 wafers/month; Citi focuses on the CPO manufacturing process, paying particular attention to active coupling and automated bonding; Nomura… focuses on testing and equipment, believing that testing after EIC/PIC bonding may become a bottleneck for CPO mass production, and has found that the delivery time for some equipment has been extended to two years." — AllWeatherFinance [web: allweatherfinance.com]

> "TSMC's 5.5x size CoWoS mask has achieved mass production with a yield of over 98%; in 2028, it will further expand to 14x size mask and support 20-layer HBM stacking, and in 2029 it plans to further support 24-layer HBM." — UBS via AllWeatherFinance

> "Equipment suppliers are gaining confidence in the mass production of TSMC's CoPoS (310×310mm²). TSMC aims to complete process and equipment selection by mid-2027 and achieve mass production in 2028." — UBS via AllWeatherFinance

> "TSMC appears to be taking a more cautious approach to its CoWoS capacity expansion in the second half of 2027, with some CoW outsourcing work potentially being handled more by ASE… advanced packaging capacity expansion is further spilling over from TSMC to OSAT vendors." — UBS via AllWeatherFinance

> "TSMC's COUPE roadmap aims to achieve 200G/channel by 2026 and increase to 400G/channel by 2030." — UBS via AllWeatherFinance

> "AI computing demand is growing at a rate of approximately three times every two years, while I/O bandwidth is only growing at a rate of about 1.4 times." — TSMC speaker via AllWeatherFinance

> "Nomura is focusing on Insertion 2, the testing phase after the EIC and PIC complete wafer bonding. Due to the current low testing throughput, the industry chain has begun discussing whether this step can be skipped." — Nomura via AllWeatherFinance

> "Chroma Electronics… suggested that CPO testing may shift towards a 'shift-to-middle' approach: for high-density extended-scale switches, a defect in any optical engine could lead to the scrapping of the CoWoS-level package; therefore, 100% known good verification of Insertion 3 may become a necessary condition for mass production." — Chroma via AllWeatherFinance
