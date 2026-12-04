---
date: 2026-11-04
tags: [research, semiconductors, packaging, substrates, ABF, 2802, 3110, 2383, NVDA, AVGO, INTC]
sector: ABF Substrates & Advanced Packaging Supply Chain
ticker: 2802
source: 'https://www.damnang.com/p/why-exactly-are-substrates-the-bottleneck'
source_type: deep-dive
propagated_to: ['2802', '3110', '2383', NVDA, AVGO, INTC]
title: 'Why Exactly Are Substrates the Bottleneck?'
publication: Damnang Research
audience: only_paid
---

# Why Exactly Are Substrates the Bottleneck? — Damnang Research

## Thesis Delta

Consensus treats “substrate shortage” as a single undifferentiated choke — often conflating CoWoS interposer scarcity with organic package-substrate scarcity, and pricing [[Theses/2802 - Ajinomoto]] as the near-term bottleneck because ABF film is the named monopoly material → this 4 November 2026 Damnang paid deep-dive implies the market has the **layer and the clock** wrong: the binding constraint *today* is **ABF package-substrate build-up line throughput plus Nittobo T-glass core cloth**, not Ajinomoto film; ABF film is explicitly *not* short through 2030 on Ajinomoto’s own plan, while panel packing, layer-count compounding, and ~2-year fab / ~30-month tool lead times make *effective* substrate output shrink even when nominal panel capacity rises. For the vault: consensus that “buy Ajinomoto = buy the substrate bottleneck” overstates near-term film scarcity and understates [[Theses/3110 - Nitto Boseki]] T-glass (~90% share, plants full, hyperscalers booked) and build-up-line yield/area math; the source *supports* Ajinomoto’s longer-duration monopoly (film becomes the next bottleneck around 2030 *if* substrates keep growing in area and layers) while **challenging** a 2026–27 “ABF film sold-out” narrative. Chip-side: [[Theses/AVGO - Broadcom]] and [[Theses/NVDA - Nvidia]] are described as having locked T-glass/substrates early; [[Theses/INTC - Intel]] remains the short side (EMIB substrate yield ~45% industry estimate, capacity add mostly H2 2027). Conviction/status unchanged — flag-only; no HIGH/LOW/CLOSE numeric trigger on 2802/3110 is freshly fired here.

## Summary

Damnang’s 4 November 2026 subscriber essay is an engineering taxonomy and supply-chain map of *why* every recent semiconductor headline names substrates as a bottleneck — written to stop readers from treating “substrate” as one object. The piece walks wafer substrate → interposer → package substrate (IC substrate) → PCB, then concentrates on the layer that is actually short today: the **ABF package substrate** that fans out tens of thousands of connections from an AI chip or CoWoS interposer down to motherboard pitch. Wafer substrates (Si / InP / SiC), silicon interposers (TSMC CoWoS; Intel EMIB as the no-interposer bridge alternative), and server PCBs all matter, but the binding scarcity the author isolates is the organic ABF / FC-BGA carrier under AI GPUs, ASICs, switch chips, and increasingly large server CPUs.

Mechanically, an ABF package substrate is a CCL core (glass-fiber cloth in resin with copper foil — AI grades use **T-glass** for low CTE) with alternating **Ajinomoto Build-up Film** dielectric and copper wiring stacked above and below. Fan-out layer count rises with pin count and power delivery: more current → more copper power layers → more SAP (semi-additive process) build-up cycles. AI packages therefore hit the substrate industry on three simultaneous axes: **body size** (interposer area grows with dual-reticle GPUs + HBM stacks — B200-class interposer cited ~2,800 mm²), **layer count** (Ibiden roadmap: side length 80 mm in 2025 → 130 mm+ after 2030; build-up layers per side 9 → 14), and **yield** (per-layer defects compound across the stack; warpage from CTE mismatch forces T-glass cores and keeps glass-core substrates still off the ground).

The capacity math is the essay’s analytical spine. Substrate makers process many units on a 510×515 mm panel. With edge margin and kerf, a panel holds ~16 substrates at 100 mm side length but only ~9 at 120–150 mm; growing from 100 mm to 140 mm raises area ~1.96× while cutting units per panel ~44%. Count falls in discrete steps (110 → 120 mm drops 16 → 9), so incremental die/interposer growth can destroy panel productivity without a matching panel-capacity add. Layer growth compounds the hit: each extra build-up pass consumes line time and multiplies yield risk. Author worked example: mature 99.5% per-layer yield → ~90% overall on a 100 mm / 20-layer part vs ~78% on a 140 mm / 24-layer part with roughly 2× area — so “more AI chip units” understates substrate *effective* demand.

Supply cannot clear that intensity quickly. New substrate factories take ~2 years investment → mass production; Unimicron’s S.C. Chien is cited that some key tools now take **30 months** to arrive. Inside the chain, the author locates the tightest nodes at **substrate makers’ build-up lines** and **T-glass** for cores — not ABF film. Ibiden colour: build-up processing demand rises **5.4× through 2030** while Ibiden can only **~2×** its own capacity over the same window. Nittobo alone makes ~**90%** of world T-glass; plants are full; large cloud/GPU buyers booked most of this year’s premium supply early; CCL makers say glass cloth — more than their own presses — caps output; substrate makers receive core CCL late and pay ~**30%** more. Ajinomoto, by contrast, **denied** price-hike reports and says current plans cover demand through **2030**. Damnang’s own sequencing: from **2028**, when Nittobo’s added capacity lands, the binding constraint rotates from glass cloth toward **equipment deliveries and new-line yields on build-up lines**; a worked shortage-clearing path has 100 mm / 20-layer shortage ending **2029** and 140 mm / 24-layer ending **2030** under 20%/yr demand growth after a 20% 2027 shortfall — slip one year if demand grows 25%/yr or capacity only 30%/yr. Around 2030, as line shortage eases, **ABF film** (no replaceable second source) is the author’s candidate for the *next* bottleneck if packages keep growing. Watch variable named for “is the shortage ending?”: ABF substrate lead times (**48–56 weeks**) starting to shrink.

Procurement power sits with the **chip designer**, not the foundry or OSAT. GPU/ASIC houses co-design the substrate, qualify makers, and lock volume/price; TSMC / ASE / Amkor assemble on customer-secured boards. For scarce AI substrates, chip companies buy or prepay directly. On disclosed contracts and management colour: **Broadcom** locked T-glass and substrates early and claims supply secured for **2026–2028**; **NVIDIA** has agreements with Ibiden, Samsung Electro-Mechanics, and Unimicron and (per Nikkei via Damnang) also booked T-glass early. **Intel** is the problem child: prepayment to Ibiden already made, still short EMIB package substrates, constraining server CPU shipment growth; EMIB substrates (silicon bridges buried in the organic) estimated ~**45%** yield in Q3 by industry colour, with most of a ~**40%** capacity addition arriving only in **H2 2027**. Tesla is noted as having a reported five-year SEMCO substrate contract from **2029** for self-driving chips and Optimus — underscoring that non-GPU AI silicon also pulls ABF area. Closing investment frame: as bottlenecks settle into multi-year production constraints, competitive edge shifts to companies that manage each supply-chain node with spare capacity — watch supply-chain control, not just chip architecture headlines.

## Framework / Mental Model

**Name:** Substrate Taxonomy + Effective Panel Capacity (Damnang, Nov 2026) — distinguish *which* substrate is scarce, then convert body size × layer count × yield into panels of good units.

**Components.**

| Component | Definition | How the source applies it |
|---|---|---|
| Four-layer taxonomy | Wafer / interposer / package substrate (ABF or BT) / PCB | Stops “substrate bottleneck” headlines from being misread as wafer or CoWoS-only; names ABF package substrate as today’s short item |
| Fan-out hierarchy | Package substrate widens pitch layer-by-layer from die/interposer to motherboard | More pins and power → more layers → more SAP cycles per panel |
| Panel packing step-function | Units per 510×515 mm panel fall in discrete size bins (e.g. 16 @ 100 mm → 9 @ 120–150 mm) | Small side-length growth can cut panel output ~44% (100→140 mm) without a fab add |
| Layer × yield compound | Overall yield ≈ (per-layer yield)^N; area growth raises defect opportunity | 99.5%/layer → ~90% (100 mm / 20L) vs ~78% (140 mm / 24L, ~2× area) |
| Warpage / CTE control | Si vs organic expansion mismatch; T-glass CTE ~2.8 ppm/°C; glass-core still unstable (brittle via drill/fill) | Explains T-glass scarcity premium and why glass-core is not yet a near-term substitute |
| Bottleneck clock | Near-term: build-up lines + T-glass; mid: post-2028 equipment/yield; late (~2030): ABF film if area/layers keep rising | Separates [[Theses/3110 - Nitto Boseki]] / laminator scarcity from [[Theses/2802 - Ajinomoto]] film duration |
| Procurement locus | Chip designer qualifies and contracts substrates; foundry/OSAT assemble | Explains why AVGO/NVDA lock supply while Intel’s EMIB short constrains CPU shipments |

**Methodology.** When a “substrate” headline hits, classify the object (wafer / interposer / ABF carrier / PCB), then ask whether the news moves (1) panel packing / body size, (2) layer count / SAP throughput, (3) T-glass / core CCL, or (4) ABF film. Only (4) is a direct near-term Ajinomoto sold-out signal; (1)–(3) are the 2026–28 binding set. Track clearing via ABF lead-time compression (48–56 weeks → shorter) and Nittobo capacity timing (~2028), not film ASP alone.

## Evidence

All quantitative claims below are single-sourced to this Damnang Research 4 November 2026 paid essay unless noted. Author shortage-clearing years and yield illustrations are worked examples / estimates, not census. [1×: Damnang / damnang.com]

| Claim | Figure / statement | Tag |
|---|---|---|
| Publication | Damnang Research; post date **2026-11-04**; URL `https://www.damnang.com/p/why-exactly-are-substrates-the-bottleneck` (alias `damnang2.substack.com` same slug) | [1×: Damnang] |
| Named bottleneck speakers | Oct colour: NVIDIA’s Jensen Huang and Intel’s Lip-Bu Tan both named substrates as a key supply bottleneck | [1×: Damnang] |
| Taxonomy — wafer | Si for logic/memory; InP for many DC optical lasers; SiC for some high-voltage power | [1×: Damnang] |
| Taxonomy — interposer | Holds GPU dies + HBM (or multi-GPU) with fine wiring; HBM4 cited **2,048** data pins to GPU | [1×: Damnang] |
| CoWoS vs EMIB | TSMC CoWoS built around interposer; Intel EMIB buries small Si bridge in package substrate, no full interposer | [1×: Damnang] |
| Package substrate types | High-perf CPU/GPU/switch → **ABF** (also called FC-BGA); memory/mobile mostly **BT** resin | [1×: Damnang] |
| Today’s short item | Of wafer / interposer / package / PCB, shortest supply = **ABF package substrate** under AI chips | [1×: Damnang] |
| Substrate stack | Core = CCL (glass cloth + resin + Cu foil); AI cores use **T-glass**; build-up = ABF film ↔ Cu alternating | [1×: Damnang] |
| B200-class geometry | Each GPU die near reticle limit **858 mm²**; two dies + up to 8 HBM → interposer ~**2,800 mm²** | [1×: Damnang] |
| Panel size | Typical multi-up panel **510 × 515 mm** | [1×: Damnang] |
| Panel packing | ~**16**/panel @ 100 mm side; ~**9**/panel @ 120–150 mm (20 mm edge margin, 3 mm spacing) | [1×: Damnang; est.] |
| Size shock | 100 → 140 mm: area **×1.96**, count 16 → 9 ≈ **−44%** substrate output per panel | [1×: Damnang; est.] |
| Step-function drop | 110 → 120 mm (+10 mm) can cut count **16 → 9** | [1×: Damnang; est.] |
| Ibiden size/layer roadmap | Side length **80 mm (2025) → 130 mm+ after 2030**; build-up layers **per side 9 → 14** | [1×: Damnang] / [IR: Ibiden via Damnang] |
| Non-GPU ABF demand | Cloud ASICs, server CPUs, switch chips, auto/robot AI chips also consume ABF; Tesla reportedly 5-yr SEMCO contract from **2029** (FSD + Optimus) | [1×: Damnang] |
| Fab lead time | New substrate factory ~**2 years** investment → mass production | [1×: Damnang] |
| Tool lead time | Unimicron S.C. Chien: some key tools now **~30 months** to arrive | [1×: Damnang] |
| Yield compound (worked) | 99.5%/layer mature → ~**90%** overall @ 100 mm / 20 layers; ~**78%** @ 140 mm / 24 layers (~2× area) | [1×: Damnang; est.] |
| T-glass CTE | ~**2.8 ppm/°C**, close to silicon — used to control warpage | [1×: Damnang] |
| Glass core status | Glass-core substrates in prep to cut bend; via drill/fill in brittle glass **not yet stable** — not in volume ground use; “glass substrate” in news can also mean glass interposer or removable glass carrier | [1×: Damnang] |
| Build-up demand vs Ibiden capacity | Ibiden: build-up processing demand **×5.4 through 2030**; Ibiden capacity only ~**×2** over same window | [1×: Damnang] / [IR: Ibiden via Damnang] |
| T-glass share / tightness | Nittobo ~**90%** world supply; plants full; large cloud/GPU buyers booked most of this year’s premium early | [1×: Damnang] |
| Core CCL cost | Substrate makers get core CCL late and pay ~**+30%** | [1×: Damnang] |
| ABF film availability | Ajinomoto **denied** price-increase reports; current plan said to meet demand through **2030** | [1×: Damnang] / [IR: Ajinomoto via Damnang] |
| Author bottleneck rotation | From **2028** (Nittobo adds): equipment delivery + new build-up line yields > glass cloth as binding node | [1×: Damnang; est.] |
| Shortage clear (base) | If 2027 good-unit shortfall **20%** and demand **+20%/yr**: 100 mm/20L shortage ends **2029**; 140 mm/24L ends **2030** | [1×: Damnang; est.] |
| Shortage clear (stress) | Demand **+25%/yr** or capacity only **+30%/yr** → both clear dates slip **+1 year** (2030 / 2031) | [1×: Damnang; est.] |
| Watch metric | ABF substrate lead times **48–56 weeks** — shortage ending when these start to shrink | [1×: Damnang] |
| Next bottleneck (~2030) | If substrates keep gaining area/layers after line shortage eases → **ABF film** (no substitute) likely next choke | [1×: Damnang; est.] |
| Who contracts | Chip designer co-designs, qualifies, signs volume/price; TSMC / ASE / Amkor assemble; AI boards often prepaid/direct-buy | [1×: Damnang] |
| AVGO supply lock | Locked T-glass + substrates early; secured supply needed for **2026–2028** | [1×: Damnang] / [IR: Broadcom via Damnang] |
| NVDA supply lock | Agreements with **Ibiden, SEMCO, Unimicron**; Nikkei colour: also booked T-glass early | [1×: Damnang] / [web: Nikkei via Damnang] |
| INTC short | Prepay to Ibiden made; still lacks enough EMIB substrates → cannot raise server CPU shipments as planned | [1×: Damnang] / [transcript: Intel via Damnang] |
| EMIB yield / capacity | Industry estimate EMIB substrate yield ~**45%** in Q3; most of ~**40%** capacity add arrives **H2 2027** | [1×: Damnang] |

**Book / thesis transmission (this article → vault):**

| Ticker / note | Channel | Immediate read |
|---|---|---|
| [[Theses/2802 - Ajinomoto]] | ABF film *not* short through 2030 per company plan; becomes *next* bottleneck ~2030 if area/layers keep rising | Near-term “film sold-out” narrative weakened; duration/monopoly narrative *strengthened* for post-line-clearing era. Touches Insight #2 area×layers demand curve without firing HIGH (¥150B / 50% OM / Hanwha) or CLOSE (glass volume ≤24 mo / Hanwha ≥10%) |
| [[Theses/3110 - Nitto Boseki]] | T-glass ~90%, plants full, early booking, +30% core CCL — named *current* core bottleneck | Strongly supports NCI #1 “most-upstream chokepoint” and capacity-discipline framing; watch 2028 capacity add as the author’s rotation date. No numeric HIGH/LOW fired |
| [[Theses/2383 - Elite Material]] | CCL makers say glass cloth (not own plants) caps output; core CCL late/+30% | Upstream input tightness, not an EMC M8/M9 design-win event — weak/sector adjacency only |
| [[Theses/NVDA - Nvidia]] | Triple-sourced substrate (Ibiden/SEMCO/Unimicron) + early T-glass book; B200 geometry drives panel packing pain | Allocation risk mitigated vs peers; still consumes the scarce high-end bin — supports board-ASP / substrate-watch colour from prior ABF notes |
| [[Theses/AVGO - Broadcom]] | Explicit 2026–2028 T-glass + substrate lock | Supply-chain management edge per author’s closing frame |
| [[Theses/INTC - Intel]] | EMIB substrate short + ~45% yield + H2’27 capacity — binds server CPU shipment growth | Supports packaging/EMIB execution risk already in thesis; not a new 18A yield event |
| [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] | Taxonomy + effective panel capacity + bottleneck clock | Prefer this frame over undifferentiated “substrate shortage” headlines in `$sync` |

## Contradiction Check

- [[Theses/2802 - Ajinomoto]] **§Key Non-consensus Insights #1–#2** (ABF as under-modeled EBIT compounder; demand = area × layers × yield-adjusted throughput) and **§Conviction Triggers** (HIGH: EM sales >¥150B + OM >50% + Hanwha fail-to-qualify; CLOSE: TSMC glass volume ≤24 months or Hanwha ≥10% share) — **supports the demand-intensity half, challenges the near-term scarcity half**. Damnang’s panel/layer/yield math is the same physical mechanism as Insight #2 and the sector primer’s body-size curve; Ibiden’s 80→130 mm+ / 9→14 layers roadmap is additive colour. But Ajinomoto’s own denial of a price hike and claim of adequate film through **2030** **contradicts** any 2026–27 “ABF film is the sold-out bottleneck” trading narrative — the source relocates today’s choke to build-up lines + T-glass, and only *re-elevates* film as the ~2030 successor choke if packages keep growing. That is friendly to duration/monopoly (CLOSE glass-core trigger **not** fired — glass cores “not yet stable / not in ground use”) and **does not** print the HIGH sales/OM/Hanwha triad. Honest read: low-to-moderate incremental signal on 2802 near-term scarcity; high signal on *when* film matters. Conviction/status unchanged (medium / active).

- [[Theses/3110 - Nitto Boseki]] **§NCI #1** (upstream toll under both EMC CCL and ABF cores) and **§Conviction Triggers** (HIGH: ≥50% M9 design-wins + EM margin hold; CLOSE: glass-core volume qual *and* T-glass share loss) — **supports NCI #1 hard**. ~90% T-glass, full plants, early hyperscaler booking, and CCL makers blaming glass cloth are direct evidence of the chokepoint the thesis already owns. Author’s **2028** Nittobo capacity-add date is the live calendar for whether scarcity rents persist or rotate to build-up equipment/yield — map to thesis capacity-discipline NCI, not a numeric trigger fire. CLOSE’s glass-core clause is **not** satisfied (source says glass core not volume-ready). Conviction/status unchanged (medium / draft).

- [[Theses/2383 - Elite Material]] — **weak adjacency only**. Source’s CCL/glass-cloth colour explains input tightness into cores and motherboards; it does not confirm or break EMC M8/M9 design-win share, gross-margin, or Shengyi CLOSE conditions. Do not propagate as a segment-estimate event.

- [[Theses/NVDA - Nvidia]] — **supports supply-chain preparedness, does not retire substrate intensity**. Triple maker agreements + early T-glass book reduce *relative* allocation risk versus Intel; B200-class 858 mm² dies / ~2,800 mm² interposer still drive the panel-packing and layer math that tightens industry effective capacity. Consistent with prior vault ABF notes ([[Research/2026-09-23 - NVDA LRCX - ABF Substrate CPU GPU ASIC Bottleneck - news]]) that treat substrate as board-ASP / allocation colour rather than a CoWoS-only story. No NVDA conviction-trigger section to fire; conviction unchanged.

- [[Theses/AVGO - Broadcom]] — **supports “supply-chain management as edge”** framing in the essay’s conclusion. Explicit 2026–2028 lock is positive colour for execution risk on custom/ASIC and switch packages that also consume ABF; not a new dollar guide. Conviction unchanged.

- [[Theses/INTC - Intel]] **§Industry Context advanced packaging / EMIB** and server CPU shipment constraints — **supports the packaging-execution risk already in the thesis**. Prepay-but-still-short + ~45% EMIB substrate yield (industry estimate) + H2 2027 capacity timing is concrete mechanism for why CPU shipments cannot simply follow demand colour. Distinct from 18A wafer-yield debates; do not conflate. Conviction/status unchanged (low / monitoring).

- **Vs prior vault ABF note (AllWeather 23 Sep).** That news piece stressed CPU as a *third* demand curve into high-end ABF and Goldman laminator-to-2031 colour; Damnang is complementary, not contradictory: same effective-capacity physics (area × layers × yield), sharper taxonomy (ABF carrier ≠ interposer ≠ film), and a clearer **bottleneck clock** (T-glass/build-up now → equipment/yield from 2028 → film ~2030). Prefer Damnang’s clock when scoring Ajinomoto vs Nittobo timing; keep AllWeather for CPU-attach and laminator-lead-time colour.

- **Honest low-signal clause.** For readers who already held “AI packages grow area and layers faster than substrate fabs,” much of the panel math is confirmation. The incremental non-consensus is the **disaggregation**: today’s short objects are build-up lines + Nittobo T-glass; Ajinomoto film is adequate through 2030 on company colour and only becomes the successor choke later — so “substrate bottleneck → buy 2802 now for scarcity” is the trade the source pushes back on. Conviction/status unchanged across 2802, 3110, 2383, NVDA, AVGO, INTC.

## Source Excerpts

> "Of wafers, interposers, package substrates and PCBs, the one in shortest supply today is the ABF package substrate that connects AI chips to the motherboard." — Damnang Research

> "When the substrate grows from 100mm to 140mm, its area grows 1.96 times while the count per panel drops from 16 to 9. Meaning, a 44% cut in substrate output." — Damnang Research

> "Ibiden estimates the demand for build-up processing rises 5.4 times until 2030. However, over the same period, Ibiden said they could doubles their capacity." — Damnang Research

> "Nittobo alone makes about 90% of the world’s supply, its plants are already full, and large cloud and GPU companies booked most of this year’s premium supply early… substrate makers receive core CCL late and pay 30% more for it." — Damnang Research

> "ABF film is not short today. Ajinomoto denied reports of a price increase and has said its current plan can meet demand through 2030." — Damnang Research

> "I believe that from 2028, when Nittobo’s added capacity comes in, equipment deliveries and new line yields at build-up lines, more than glass fiber cloth, will set substrate supply." — Damnang Research

> "Broadcom said it locked up T-glass and substrates early and has secured all the supply it needs for 2026 through 2028. NVIDIA has agreements with three makers, Ibiden, Samsung Electro-Mechanics and Unimicron… The main problem is Intel." — Damnang Research

> "Around 2030, when the substrate line shortage eases, ABF film supply has less room to spare. If substrates keep getting larger and adding layers after that, ABF film, which no other company can replace, is likely to become the next bottleneck." — Damnang Research
