---
date: 2026-09-23
tags: [research, semiconductors, NVDA, LRCX, AMAT, KLAC]
sector: Semiconductors — ABF Substrates & Advanced Packaging
ticker: NVDA
source: 'https://allweatherfinance.com/after-gpus-and-asics-cpus-are-now-vying-for-production-capacity-why-has-abf-become-a-new-bottleneck-for-ai/'
source_type: news
propagated_to: [AMAT, KLA, LRCX, NVDA]
---

# NVDA LRCX — ABF Substrate Becomes Three-Way Bottleneck (GPU + ASIC + CPU)

## Thesis Delta

Consensus still models high-end ABF as a two-buyer market — NVIDIA GPU packages plus hyperscaler ASICs (TPU / Trainium / custom XPUs) — with server CPUs treated as a residual, lower-ASP sleeve that does not compete for the same large-body, high-layer panels. AllWeather Finance's 23 September industry synthesis flips that frame: **agentic / inference workloads have pulled CPUs into the same scarce high-end capacity pool**, while package area, layer count, and yield drag simultaneously shrink **effective** capacity per square metre of nominal fab. Live-book transmission is direct on [[Theses/NVDA - Nvidia]] (Rubin / Ultra board ASP step-up and substrate allocation risk into the Rubin ramp) and light / tooling-adjacent on [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], and [[Theses/KLA - KLA Corporation]] via substrate-expansion WFE / process-control attach as laminator lead times stretch toward **2031**. Distinct from CoWoS-only bottleneck notes: this is the organic carrier / ABF film layer underneath advanced packaging, not the silicon interposer. Goldman / Ibiden / Ajinomoto figures below are **research attributions in the source**, not vault inventions. No conviction or status change.

## Summary

For two years the ABF narrative ran on two demand curves: continuous NVIDIA GPU package upgrades and the ASIC build-out at Google, AWS, and peers — both driving larger bodies and more build-up layers. The third curve is now CPU. On 21 September US CPU-supply-chain names re-rated (AMD ~+10%; Intel and Arm firm) as the street reassessed inference- and agent-driven server CPU demand. Intel CEO Lip-Bu Tan is quoted saying the company can currently meet only about **50%** of customers' CPU needs; Intel's data-centre and AI revenue grew **59% YoY** in Q2, with Xeon 6 among the fastest-ramping server CPUs in company history. Training concentrated capex on GPUs; inference and agents push CPUs into scheduling, preprocessing, database access, and network/storage control. Intel's disclosed colour is that the AI-datacentre **CPU:GPU ratio may converge from roughly 1:4–1:8 toward 1:1**, with some wafer capacity already redirected toward Xeon. Industry research cited in the piece puts global annual ABF substrate demand near **~35 million units**, of which **~18 million** (~half+) are AI-related GPU / CPU / TPU packages — while traditional PC CPU substrate demand has been roughly flat for two years. Growth has rotated from PC to datacentre.

The price and geometry stack shows why "more CPU units" is not a commodity add-on. Ordinary PC ABF boards run roughly **CNY 40–80**; mid-range server CPU boards **USD 20–50**; complex AI server boards reach **hundreds of dollars**. Industry research has GB300 carrier boards moving from ~**$220** to **$250–260**, Rubin near **~$350**, and Rubin Ultra pre-research near **~$450** — consistent with the Live Portfolio NVDA board-ASP watch. AMD's MI450 is cited at ~**100 × 120 mm** and **24 layers**, near current mass-production body/layer limits and punishing on warpage. Ajinomoto has disclosed that high-performance AI substrate **area indices can reach ~3.5×** traditional products, and that lifting ABF layers from **6 → 18** can take single-product ABF material use to ~**10×** traditional. Linewidth/spacing continues to tighten from 5/5 μm and 3/3 μm, with Df targeting **0.002 or lower**. The research frame therefore shifts: predicting GPU/ASIC unit sales is no longer enough — the binding question is how many **qualified** large-body, high-layer boards the industry can actually deliver when GPUs, ASICs, and CPUs ramp together.

That is an **effective-capacity** problem, not a nominal-sqm problem (see Framework). Yield is the hidden coefficient: Ibiden, Shinko and peers are prototyping Intel **EMIB-T** substrates against a customer yield target near **~57%**, with actual prototype yields still lower; Ibiden delivered a small number of good parts after June prototyping, and Intel plans EMIB-T mass production in **1Q27**. Domestic vs overseas yield gaps that stay within ~5 ppt on low-end PC boards can exceed **~10 ppt** on high-end AI product. Expansion is already equipment-gated: a Goldman Sachs survey of Eternal Precision (major ABF vacuum-laminator supplier) finds high-end laminator order lead times stretched from **2028–2029 out to 2031**, with new demand concentrated in high-end **90-ton three-stage** vacuum laminators and some customers offering premiums to jump the queue — uncommon even in the 2020–2022 ABF upswing. Goldman further estimates mid-to-high-end equipment demand of ~**1,500 units for 2027–2031** versus ~**600 cumulative shipments in 2022–2025** (a capacity/plan projection, not locked orders). Laser drill and high-resolution exposure still lean heavily on Japanese imports, with new-tool delivery often **>2 years**. Certification compounds the lag: Morgan Stanley colour on high-end CCL (M7+) puts customer qualification at **12–18 months**, line- and site-specific; ABF substrate qualification is stricter still as size and layer count rise. Against that backlog, Goldman stress-tests an ABF shortage rate widening from ~**14% in 2H26 → 34% in 2027 → 51% in 2028** — scenario-dependent on AI chip shipments, expansion, and yield, not a census, but directionally clear that nominal adds may not clear effective demand. Pricing power is **structural and high-end-skewed**: Ibiden colour says unilateral hikes against informed mega-customers are hard; scarcity premiums hit smaller customers, new programs, and highest-difficulty SKUs first. Value accrues to whoever converts equipment + materials + process into **certified good product** — overseas carriers (Ibiden, Unimicron, Nanya, Kinsus, SEMCO, AT&S), Ajinomoto film (>**95%** share), and the multi-year tool/materials chain (drill, exposure, plating, fillers, BT core). For the book: NVDA board ASP and allocation risk into Rubin/Ultra; LRCX / AMAT / KLAC as light WFE / process-control attach to substrate expansion — not primary ABF equities.

## Framework / Mental Model — Effective Capacity

**Demand intensity ≈ # chips × carrier area × # layers × manufacturing complexity** — all four terms rising together in AI packages (GPU + ASIC + now CPU). Ajinomoto's ~3.5× area index and ~10× material step from 6→18 layers are the empirical anchors.

**Effective capacity = Nominal capacity × high-end convertible share × yield × certification rate × production efficiency** — AI compresses the right-hand coefficients even when factory "sqm" is flat or rising. An announced 100k m² fab is not 100k m² of Rubin- or next-gen-CPU-capable board. Equipment → install → materials compatibility → customer cert → yield ramp is why laminator books into **2031** bound the *slope* of supply response to a three-buyer shock without implying a literal decade stockout. Prefer this frame in `$sync` / thesis reads over raw substrate unit forecasts.

## Evidence

| Fact | Detail | Attribution |
|------|--------|-------------|
| Third demand curve | CPUs join GPUs + ASICs for high-end ABF capacity | AllWeather / industry research |
| Intel CPU fulfilment | Can meet only ~**50%** of customer CPU demand (CEO Lip-Bu Tan) | AllWeather citing Intel |
| Intel DC/AI growth | Data centre & AI revenue **+59% YoY** Q2; Xeon 6 fast ramp | AllWeather citing Intel |
| CPU:GPU ratio narrative | May converge from ~**1:4–1:8 toward 1:1**; some wafer capacity → Xeon | AllWeather citing Intel |
| Global ABF demand | ~**35M units/yr**; ~**18M** AI-related GPU/CPU/TPU (>half) | Industry research via AllWeather |
| NVDA board ASP colour | GB300 **$220 → $250–260**; Rubin ~**$350**; Rubin Ultra ~**$450** | Industry research via AllWeather |
| AMD MI450 geometry | ~**100 × 120 mm**, **24 layers**; near process limits; warpage stress | Industry research via AllWeather |
| Ajinomoto area / material | AI area index ~**3.5×** traditional; 6→18 layers → ~**10×** ABF material | Ajinomoto via AllWeather |
| Demand / effective-capacity frames | Intensity ≈ chips×area×layers×complexity; Effective = nominal×convertible×yield×cert×efficiency | AllWeather framework |
| EMIB-T yield / MP | Customer target ~**57%**; prototype yields lower; Intel MP plan **1Q27** | Industry research / Intel via AllWeather |
| Yield gap | ≤~5 ppt on low-end PC; can exceed ~**10 ppt** on high-end AI | Industry research via AllWeather |
| Laminator lead times | High-end orders **2028–29 → 2031**; 90-ton 3-stage; premiums for earlier slots | Goldman survey of Eternal Precision via AllWeather |
| Equipment demand vs prior ship | ~**1,500** mid/high-end units 2027–2031 vs ~**600** shipped 2022–2025 (projection) | Goldman via AllWeather |
| Tool / cert lag | Laser drill / high-res exposure Japan-heavy, delivery often **>2 yrs**; M7+ CCL cert **12–18 mo** site-specific | Domestic IR / Morgan Stanley via AllWeather |
| Shortage stress scenario | ABF shortage ~**14% 2H26 → 34% 2027 → 51% 2028** (assumption-sensitive, not census) | Goldman Sachs via AllWeather |
| Pricing power shape | Hard to unilaterally hike mega-customers (Ibiden); scarcity premium first on small / new / hard SKUs | Ibiden industry research via AllWeather |
| Carrier / film supply set | Overseas: Ibiden, Unimicron, Nanya, Kinsus, SEMCO, AT&S; Ajinomoto film **>95%**; domestic Shennan/Xingsen + Huazheng still catching up | Industry research via AllWeather |
| CPU tape colour (21 Sep) | AMD ~**+10%**; Intel and Arm firm on AI-CPU reassessment | AllWeather market colour |

**Book transmission (this article → Live Portfolio):**

| Ticker | Channel | Immediate read |
|--------|---------|----------------|
| NVDA | Rubin / Ultra board ASP (~$350 / ~$450); GB300 board step-up; three-way capacity contest | Substrate allocation + ASP support into Rubin ramp; effective-capacity risk if CPU attach crowds high-end panels |
| LRCX | Substrate fab process (etch/clean adjacency as panel complexity rises) | Light WFE attach to multi-year substrate expansion — not primary ABF equity |
| AMAT | Deposition / interconnect / packaging-adjacent tool attach into FCBGA lines | Same light tooling-cycle colour |
| KLAC | Inspection / metrology as yield and warpage bind on large-body / high-layer product | Process-control attach to yield-limited effective capacity |

## Contradiction Check

- **Goldman shortage 14→34→51% is a stress scenario, not a fact.** Source flags dependence on AI chip shipments, expansion, and yield. Use as direction/sensitivity — do not hard-code into conviction.
- **Laminator books to 2031 ≠ ABF shortage until 2031.** Lead times bound *incremental* high-end tool access and the slope of effective-capacity growth; installed base still ships.
- **CPU:GPU → 1:1 is Intel narrative colour, not fleet census.** Directional agentic/inference thesis raising CPU ABF intensity; verify vs hyperscaler BOM and Xeon/EPYC attach before rewriting GPU-unit models.
- **Board ASP ladder is industry-research attribution**, not Nvidia-reported ASP. Consistent with holdings watch; keep tagged as research colour.
- **Ibiden pricing cuts both ways.** Scarcity supports high-end mix and peripheral premiums; mega-customer cost transparency limits unilateral list hikes. Expect mix-up more than blanket ABF inflation.
- **EMIB-T ~57% yield target** is a 1Q27 Intel-path risk, not proof CoWoS-carrier ABF for NVDA is equally broken. Different packages, different specs.
- **Semicap (LRCX/AMAT/KLAC) attach is second-order.** No invented tool awards or guidance — laminator/drill/exposure/inspection bottlenecks are the WFE transmission mechanism only. Light, multi-year; not a thesis upgrade by itself.
- **Distinct from CoWoS / glass-core notes.** Organic ABF carrier scarcity can coexist with interposer or future glass-core transitions.
- **Conviction/status:** unchanged on NVDA, LRCX, AMAT, KLAC — framework and ASP/allocation colour only.

## Source Excerpts

> "GPUs and ASICs have been consuming high-end ABF substrate capacity for the past two years, and now CPUs have become the new demand variable… the increase in AI chip size, number of layers, and decline in yield are continuously reducing 'effective capacity'." — AllWeather Finance

> "Intel CEO Chen Liwu recently stated that the company can currently only meet about 50% of its customers' CPU needs… the CPU to GPU ratio in AI data centers may converge from approximately 1:4 to 1:8 to 1:1." — AllWeather citing Intel

> "Industry research shows that the price of the GB300 carrier board has increased from about 220 US dollars to 250-260 US dollars, Rubin is about 350 US dollars, and the Rubin Ultra pre-research product even reaches about 450 US dollars." — Industry research via AllWeather

> "Taking the AMD MI450 as an example, industry research indicates that its substrate size reaches approximately 100mm × 120mm and has 24 layers, approaching the size limit of current mass production processes." — Industry research via AllWeather

> "Demand intensity ≈ Number of chips × Carrier area × Number of layers × Manufacturing complexity." / "Effective capacity = Nominal capacity × Proportion of high-end production that can be converted × Yield rate × Certification rate × Production efficiency." — AllWeather framework

> "A recent Goldman Sachs survey of Eternal Precision… revealed that lead times for high-end equipment orders have extended from 2028-2029 to 2031… the ABF substrate shortage rate may widen from approximately 14% in the second half of 2026 to 34% in 2027 and 51% in 2028." — Goldman Sachs via AllWeather (stress scenario)

> "Ajinomoto previously disclosed that the area index of its high-performance AI semiconductor substrate can reach about 3.5 times that of traditional products. After increasing the number of ABF layers from 6 to 18, the amount of ABF material used in a single product can reach about 10 times that of traditional products." — Ajinomoto via AllWeather

> "Ibiden, Shinko, and others are currently prototyping EMIB-T substrates, with customers setting a yield target of approximately 57%… Intel plans to enter mass production in the first quarter of 2027." — Industry research via AllWeather

