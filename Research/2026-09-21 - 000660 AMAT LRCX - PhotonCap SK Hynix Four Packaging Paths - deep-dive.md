---
date: 2026-09-21
tags: [research, Semiconductors, HBM, packaging, 000660, AMAT, LRCX, deep-dive]
sector: Semiconductors
ticker: 000660
source: 'https://photoncap.net/p/sk-hynixs-four-packaging-paths-where'
source_type: deep-dive
title: 'SK hynix Four Packaging Paths: Where Is the Fight After HBM?'
publication: PhotonCap
author: PhotonCap
propagated_to: [000660, AMAT, LRCX, KLA, AEHR]

---

# SK hynix Four Packaging Paths: Where Is the Fight After HBM?

## Thesis Delta

Consensus still prices [[Theses/000660 - SK Hynix]] primarily as the HBM share/capacity winner — a memory-chip race scored on cube ASP, layer count, and GPU attach — and treats packaging as a supporting process cost rather than the next competitive arena. This 21 September 2026 PhotonCap deep-dive (paid unlock; closed Global Forum roundtable on 18 September plus Hot Chips 2026 public slides) implies the opposite frame: the three walls (scaling, memory, heat/power) have collapsed into one problem that device shrink can no longer break, so the fight after HBM happens in four packaging platforms (HBM extension, VFO, heterogeneous stacking, chiplets/2.5D) more than in DRAM dies themselves — and whichever path wins, the first money seat is test and inspection that screens parts before bond. Consensus that “HBM leadership = equity thesis complete” underweights the packaging executive’s own admission that there isn’t much time left to get by on memory packaging alone, and that the company lacks logic-device and logic-packaging knowledge; consensus that scores only bonder OEMs (AMAT/LRCX-adjacent hybrid bonding maps) misses PhotonCap’s cross-path claim that electrical test (Teradyne/Advantest/FormFactor/Korean DI/Unitest/Techwing) and process control ([[Theses/KLA - KLA Corporation]] / KLAC ~$1.1B advanced-packaging process-control revenue, +70% y/y) collect the toll first. For WFE names [[Theses/AMAT - Applied Materials]] and [[Theses/LRCX - Lam Research]], the note expands the equipment map beyond single-path hybrid bonding into wafer-bond NAND, DRAM-on-logic integration difficulty, and CoWoS-class 2.5D optionality (Indiana R&D testbed) without changing any conviction or status. Trigger touch: **no-touch** on named HIGH/LOW/CLOSE prints — this is a packaging-platform and test-intensity map, not a quarter print. Conviction/status unchanged.

## Summary

PhotonCap’s lead is engineering, not narrative cheerleading. At SK hynix’s US Global Forum on the afternoon of 18 September 2026, a packaging development executive said there isn’t much time left to get by on memory packaging technology alone — delivered in a recruiting-event roundtable that became the day’s most technical session (<40 minutes talk, >1 hour Q&A). The same temperature shows in public: at the 8 September Future Forum in Icheon, the VP for advanced packaging development said 3D technology is changing the technical boundary between fab and packaging. The author’s roundtable takeaway in one sentence: the fight after HBM happens in packaging platforms more than in memory chips. A 17 September PhotonCap hybrid-bonding investment map of 22 listed companies is reframed here as covering only one of four paths; this piece is Part 1 of three (Part 2 = 2.5D sideways; Part 3 = 3D upward). Closed-session material without slides is flagged as heard-in-room; every numbered fact is rechecked against public sources, with large overlap to the same company’s Hot Chips 2026 packaging talk on 23 August.

The analytical spine is that the scaling wall, memory wall, and heat/power wall are one loop. Raise bandwidth (the memory-wall answer) and you buy bandwidth with power; Hot Chips slides show thermal burden growing 2.2× as bandwidth doubles every two generations, and HBM power crossing a system-limit line at HBM4. Heat concentrates in the base die facing the GPU, with heat-sensitive DRAM stacked above it — the May iHBM announcement targets that hotspot (>30% thermal-resistance cut from HBM5, design-compatible with customer SiP). Device-side fixes are blocked: DRAM voltage is already ~1 V with little room left, so from HBM4 the base die moves to a TSMC leading-edge logic process (“Logic Foundry” on the Hot Chips slide); DRAM cell scaling at ≤10 nm-class needs a new upright-cell structure plus wafer bonding of peri under the cell (VLSI 2025 CTO roadmap). Heat reduction inside the HBM package has hit its limit and must be solved at SiP level including the GPU; HBM now enters at the first step of AI advanced-packaging assembly, so reliability burden has grown.

Once walls become a packaging problem, gaps open in the memory hierarchy. Between HBM and SSD sits HBF (high bandwidth flash): SK hynix + Sandisk first standard in August — up to 512 GB, 8/16-layer NAND stacks, 0.4–3 TB/s bandwidth grades. Between DRAM and storage sits CXL pooled memory (live demos at FMS 2026). Between SRAM and HBM sits 3D stacked DRAM (DRAM directly on logic): public at TSMC symposium in April; Future Forum set three directions (widen bus, cut transmission distance, logic-foundry peri); San Jose hiring for co-design with a US customer reported in July. Edge-length limits how many lanes HBM can add beside a GPU; put memory on top and the entire contact face becomes the lane. Competitiveness, per the FMS keynote, is no longer a single memory product but where each tier is placed and how tiers connect to cut data movement.

Packaging therefore splits into four platforms of equal map weight but unequal sequencing. Path 1 (HBM extension) stacks today’s HBM higher/denser via MR-MUF today and hybrid bonding later — 12→16 layers under JEDEC’s 775 μm ceiling, 20+ layers hybrid-bonding research, HBF also lands here. Path 2 (VFO / Vertical wire Fan-Out) skips TSVs for mobile-class bandwidth between conventional DRAM and HBM — technology disclosed 2023, still no named customer or mass-production product in company material three years on. Path 3 (heterogeneous stacking) splits into cell/peri wafer bonding inside memory (375-layer NAND, enterprise SSD mass production 1H27; DRAM direction only) and memory-on-logic Die-on-Die (no date/product/customer on Hot Chips; room language: process-integration difficulty like building a core DRAM technology from scratch; Qualcomm HBC commercial sampling mid-2027 as external example). Path 4 (chiplets + 2.5D) covers MOSAIC CXL-controller chiplets and a careful 2.5D read: large Si interposer called a “chicken rib” in 2024; local Si bridge as alternative; CoWoS-S vs CoWoS-L stress peaks differ; EMIB testing reported May 2026; Indiana >$4B advanced-packaging R&D testbed (cleanroom Oct 2028, MP 2H29) without a decided 2.5D line in the groundbreaking text. Author sequencing: Path 1 and Path 3 attach money and people first; Path 2 and Path 4 lack dates/customers in public material. Heat on DRAM-on-logic decides Path 3 speed — first-gen HBM originally proposed as 3D, retreated to 2.5D on heat ~15 years ago; that problem is not solved yet.

The investment punchline is the cross-path toll. Whichever path wins, parts must be screened before bond; one defective HBM early in assembly can discard ~20× its value of downstream work (room figure, unverified). Global test/inspection OEMs all point the same way in Jul–Aug earnings: Teradyne (advanced packaging structural tailwind; memory test market >40% larger y/y; HBM base-die test growth; front-end vs test growth flipped in 2024), Advantest (test content/insertions over unit volume; 3D packaging drives longer final test; tester market midpoint raised ~20%), KLA (~$1.1B advanced-packaging process-control revenue this year, +>70% vs prior high-50s growth guide; HBM + hybrid bonding named), Camtek (inspection entering hybrid bonding), Technoprobe (test intensity per wafer rising), Aehr (lead AI customer pulling burn-in from system to wafer level), FormFactor (Q2 DRAM probe cards $85M, ~+50% y/y, ~¾ of increase from HBM; 24.3% of quarterly revenue is SK hynix alone). Korean filings split: electrical test (DI/Digital Frontier HBM4 wafer testers; Unitest; Techwing cube prober) posted sharp OP swings up; optical inspection/metrology (Nextin, Auros, Intekplus, Park Systems) posted losses or sharp OP compression — and no Korean listed name yet shows mass-production revenue from hybrid-bonding / wafer-bonding dedicated inspection. PhotonCap’s reading: electrical-test toll is being collected now at SK hynix; optical/metrology toll sits with global KLA/Camtek/Onto until hybrid bonding clears yield/lifetime gates into MP. Share prices only half-follow the earnings split. Base/Alternative/Downside close through 2028 with dated catalysts (Oct–Dec 2026 earnings + OCP/SEDEX/IEDM; 1H27 wafer-bonded NAND SSD; Indiana 2028–29).

## Framework / Mental Model

**Name:** Four packaging paths after HBM + cross-path test/inspection toll. When the three walls (scaling / memory / heat-power) lock into one loop that device shrink cannot break, competitive value migrates from the memory die to the packaging platform that places and connects hierarchy tiers — and the first durable equipment seat is the screen-before-bond toll that rises with package value.

**Components.**

| Axis | Definition | How the source applies it |
|---|---|---|
| Three walls = one problem | Scaling, memory bandwidth, heat/power interlock; push one, the next fails | Bandwidth doubling → thermal burden 2.2×; HBM4 power vs system limit; ~1 V DRAM voltage floor; SiP-level heat |
| Memory-hierarchy gaps | New tiers between SRAM–HBM–DRAM–SSD | 3D stacked DRAM (SRAM–HBM); HBM (existing); HBF (HBM–SSD); CXL pooled (DRAM–storage) |
| Path 1 — HBM extension | Stack higher/denser in today’s HBM frame (MR-MUF → hybrid bond) | 12→16L under 775 μm; 20L+ HB research; HBF TSV stacks here too |
| Path 2 — VFO | Vertical-wire fan-out; no TSVs; mobile bandwidth band | 2023 disclose; 4.6× shorter wire; still no customer/MP in primary material |
| Path 3 — Heterogeneous stacking | Bond dissimilar wafers/chips (cell↔peri; memory↔logic) | 375L wafer-bonded NAND MP 1H27; DRAM-on-logic Die-on-Die undated; Qualcomm HBC mid-2027 sample |
| Path 4 — Chiplets / 2.5D | Split functions into chiplets; reconnect on interposer/bridge | MOSAIC CXL controller; Si interposer “chicken rib”; local Si bridge; EMIB test; Indiana R&D testbed |
| Sequencing rule | Money/people attach where public material has date + customer | Path 1 + Path 3 first; Path 2 + Path 4 deferred |
| Heat as Path-3 clock | DRAM-on-logic contest decided by where heat goes | Orig. HBM was 3D→retreated to 2.5D; iHBM from HBM5 only; co-design with customer |
| Cross-path toll | Screen before bond regardless of which path wins | HBM enters assembly first; defect cost escalates; test intensity ↑ with package value |
| Electrical vs optical split | Same “test & inspection” label, opposite near-term P&L | Korean electrical test OP up with HBM4 orders; Korean optical/metrology OP down until HB MP |
| Global vs Korean collection | Who collects the toll depends on process maturity | Electrical → DI/Unitest/Techwing + Teradyne/FormFactor; optical HB voids → KLA/Camtek/Onto for now |

**Methodology.** Map hierarchy gaps first, then assign each gap a packaging path and a disclosed stage (research / sample / MP / undated). Sequence by whether public material carries a date and a customer — not by slide aesthetics. Treat hybrid-bonding equipment maps as Path-1-only unless Part 2/3 expand. For equipment investing, ask who collects the screen-before-bond toll on *all* paths before picking path-specific bonders; separate electrical-test (live HBM4 orders) from optical/metrology (waiting on HB MP). Hold PhotonCap’s own limits: no OEM quantified how much test time grows with stack height; Advantest English materials this quarter omit “HBM”; path-comparison is author inference joining Teradyne + KLA, not a customer process confirmation. Job of `/sync` is Mental Models / packaging-platform color on [[Theses/000660 - SK Hynix]], WFE intensity on [[Theses/AMAT - Applied Materials]] / [[Theses/LRCX - Lam Research]], process-control on [[Theses/KLA - KLA Corporation]], and burn-in timing color on [[Theses/AEHR - Aehr Test Systems]] if held — not an auto conviction change.

## Evidence

All figures below are single-sourced to this 2026-09-21 PhotonCap paid deep-dive (`https://photoncap.net/p/sk-hynixs-four-packaging-paths-where`), which itself cites Hot Chips slides, SK hynix newsroom, DART filings, and OEM earnings. Provenance for every quantitative claim in this section: [web: photoncap.net] (single-source PhotonCap synthesis; inline row tags also carry [1×: PhotonCap]). Price/mcap as of 18 Sep 2026 close (TradingView, retrieved 20 Sep).

### Setup — walls, hierarchy, company posture

| Item | Figure | Tag |
|---|---|---|
| 000660 1y move / mcap | >5× in a year; mcap ~$970B range, $1T in sight (18 Sep close) | [1×: PhotonCap] |
| Roundtable | SK hynix Global Forum US, afternoon 18 Sep 2026; packaging exec; <40 min talk, >1 hr Q&A | [1×: PhotonCap] |
| Self-diagnosis | Lacks logic-device and logic-packaging knowledge; HBM value inside package may exceed GPU die (room, unverified) | [1×: PhotonCap] |
| Future Forum | 8 Sep Icheon; VP advanced packaging: 3D changing fab↔packaging boundary | [1×: PhotonCap] |
| HBM4 interconnect | >20,000 TSVs per cube; >16,000 microbumps; bandwidth >2 TB/s (Hot Chips) | [1×: PhotonCap] |
| Thermal burden | Bandwidth ×2 / 2 gens → thermal burden ×2.2; HBM power crosses system limit at HBM4 | [1×: PhotonCap] |
| iHBM | Hotspot on base die facing GPU; >30% thermal-resistance cut; from HBM5; SiP-compatible | [1×: PhotonCap] |
| Base die foundry | From HBM4, base die on TSMC leading-edge logic (not own DRAM process) | [1×: PhotonCap] |
| HBF standard (Aug) | Up to 512 GB; 8/16-layer NAND; 0.4–3 TB/s bandwidth grades; with Sandisk | [1×: PhotonCap] |
| 3D DRAM-on-logic | Public at TSMC symposium Apr; San Jose hiring for US-customer co-design (Jul report) | [1×: PhotonCap] |

### Path 1 — HBM extension

| Item | Figure | Tag |
|---|---|---|
| Method | MR-MUF (stack → batch heat bond → underfill); hybrid bonding (Cu-Cu, no bumps) for later gens | [1×: PhotonCap] |
| 12→16L height | Package height 720→775 μm; 775 μm = JEDEC HBM4 ceiling | [1×: PhotonCap] |
| Geometry cuts (slide) | Chip thickness ×0.9; interlayer gap ×0.5; bump pitch ×0.9 — only gap halved (outlets wrongly said all ~half) | [1×: PhotonCap] |
| Roadmap | 8/12L MP; 16L advanced MR-MUF + HB parallel; 20L+ HB research | [1×: PhotonCap] |
| HBM4E samples | 12L samples to customers Jun; advanced MR-MUF | [1×: PhotonCap] |
| HB benefits (slide) | At 20L, core die ~24% thicker vs MR-MUF; pitch <18 μm; ~25% better thermal resistance vs own MR-MUF (~35% is vs TC-NCF, not MR-MUF) | [1×: PhotonCap] |
| HB adoption gates | Yield 90–98%; lifetime 3–5 years (SEMI San Jose panel, 9 Sep, SK hynix America) | [1×: PhotonCap] |
| Hardness | Logic HB = wafer-to-wafer; HBM HB ≈ stacking ~20 diced chips — dicing dust + height steps every layer | [1×: PhotonCap] |

### Path 2 — VFO

| Item | Figure | Tag |
|---|---|---|
| Structure | Vertical wires up from stacked DRAM onto thin RDL; no TSVs; no substrate | [1×: PhotonCap] |
| 2023 disclose metrics | Wire length ÷4.6; power eff. +4.9%; heat +1.4%; thickness −27% | [1×: PhotonCap] |
| ECTC 2024 | Thickness 0.69→0.50 mm; glass carrier rearrange → mold → RDL last | [1×: PhotonCap] |
| I/O | Conventional wire ~64 I/O; vertical wires understood ≥512 | [1×: PhotonCap] |
| Commercial status | 3 years post-disclose: no customer, no MP product in primary company material; room: tech ready, seeking use-case | [1×: PhotonCap] |
| Equipment (inferred) | Wire bonders, wafer molding, RDL litho/plate, carrier debond — author did not map named suppliers | [1×: PhotonCap] |

### Path 3 — Heterogeneous stacking

| Item | Figure | Tag |
|---|---|---|
| NAND cell/peri bond | 375-layer NAND at FMS Aug = first SK hynix NAND with wafer bonding; enterprise SSD MP 1H next year | [1×: PhotonCap] |
| Bonder names (market) | EVG and Tokyo Electron named in Dec reporting for this market | [1×: PhotonCap] |
| DRAM cell/peri | VLSI direction only; no year | [1×: PhotonCap] |
| Memory-on-logic | Hot Chips last slide: 2D → 2.5D → 3D “Die on Die”; no date/product/customer | [1×: PhotonCap] |
| Room difficulty | Process integration ~ building a core DRAM technology from scratch; customers asking for structure “all at once” since spring | [1×: PhotonCap] |
| External product analog | Qualcomm HBC (compute+memory 3D); commercial sampling of first-gen accelerator mid-2027; memory/stack supplier undisclosed | [1×: PhotonCap] |

### Path 4 — Chiplets / 2.5D

| Item | Figure | Tag |
|---|---|---|
| MOSAIC | Chiplet program; industry expect widen CXL controller → SSD controllers → HBM base die; company: commercialization undecided | [1×: PhotonCap] |
| CXL controller | 2023 newsroom: applying chiplets; 2.5D = chiplets side-by-side on RDL interposer | [1×: PhotonCap] |
| Si interposer view (2024) | Large Si interposer = “chicken rib”; alternative = local Si bridge only between HBM and AI chip | [1×: PhotonCap] |
| CoWoS stress (Hot Chips chart) | CoWoS-S: stress peaks on interposer side; CoWoS-L: peaks on HBM base-die side; CoWoS-R / Intel EMIB = drawings only | [1×: PhotonCap] |
| EMIB | May report: testing 2.5D mounting own HBM on Intel EMIB | [1×: PhotonCap] |
| Indiana | >$4B; advanced packaging R&D testbed; cleanroom Oct 2028; MP 2H 2029; groundbreaking text does not say “2.5D” | [1×: PhotonCap] |

### Sequencing + scenarios

| Item | Figure | Tag |
|---|---|---|
| Author order | Path 1 + Path 3 first (shortage + matured wafer-bond products); Path 2 + Path 4 lack date/customer | [1×: PhotonCap] |
| Prior art wafer bond | Sony image sensors; YMTC NAND 2019; Kioxia 2023; SK hynix own first product 1H next year | [1×: PhotonCap] |
| Base case through 2028 | Path 1 center: 16L advanced MR-MUF; HB when yield/lifetime clear; Path 3 NAND MP 1H27; DRAM-on-logic prototype with customers; electrical test grows first | [1×: PhotonCap] |
| Alternative | Nvidia next product / JEDEC pulls ≥20L forward → Path 1 lead; HB timing up; Korean inspection/metrology toll returns sooner; Path 3 weight down | [1×: PhotonCap] |
| Downside | No named customer/design-complete for DRAM-on-logic by YE2027 → half of Path 3 was a slide; if TSMC takes all logic↔memory bond work, map subject shifts 000660→TSMC | [1×: PhotonCap] |

### Test & inspection money map

| Item | Figure | Tag |
|---|---|---|
| Assembly order | HBM enters at first step of AI advanced-packaging assembly (Hot Chips) | [1×: PhotonCap] |
| Defect cost (room) | Single HBM die failure → lose ~20× that HBM’s value downstream (unverified) | [1×: PhotonCap] |
| Teradyne | Adv. pkg structural tailwind; memory test mkt >40% larger y/y; HBM base-die test growth; FE vs test growth flipped 2024; Q3 rev guide below Q2 (AI compute orders 1H-concentrated) | [1×: PhotonCap] |
| Advantest | Test content/insertions drive demand; 3D packaging → longer/harder final test; tester mkt midpoint +~20%; may lose memory-tester share / missed some new steps | [1×: PhotonCap] |
| KLA (KLAC) | Adv. pkg process-control rev ~$1.1B this year, +>70% y/y (prior guide high-50s%); HBM + hybrid bonding named as intensity drivers | [1×: PhotonCap] |
| Camtek / Technoprobe | Camtek tool entering hybrid-bonding step; Technoprobe: test intensity/wafer rising with volumes | [1×: PhotonCap] |
| Aehr (AEHR) | Lead AI customer pulling burn-in from system level → wafer level | [1×: PhotonCap] |
| FormFactor | Q2 DRAM probe cards $85M, ~+50% y/y; ~¾ of increase from HBM; 24.3% of qtr rev = SK hynix; Q3 DRAM probe cards expected flat, mix → conventional DRAM | [1×: PhotonCap] |
| DI / Digital Frontier | HBM4 wafer tester contracts with SK hynix: KRW 99.75B (Jan), 96.25B (Mar), 36.1B (Aug); Q2 OP KRW 39.6B, >3× y/y | [1×: PhotonCap] |
| Unitest | HBM4 wafer tester: KRW 29.16B (May), 22.68B (Jul); Q2 OP KRW 7.9B (swing from loss) | [1×: PhotonCap] |
| Techwing | Cube prober passed SK hynix final eval Mar, first volume order Jun; Samsung HBM test contract ~KRW 9.7B; Q2 OP KRW 12.5B, ~2× y/y | [1×: PhotonCap] |
| Nextin / Auros / Intekplus / Park | Nextin: KRW 10.6B SK hynix inspect contract Mar but Q2 OP loss KRW 0.8B / 1H loss 6.3B; plans ~KRW 6.6B through 2029 for inline X-ray void inspect; Auros 1H rev −40%, Q2 OP loss 2.3B; Intekplus Q2 OP loss 5.1B; Park Q2 OP 4.2B vs 12.0B y/y | [1×: PhotonCap] |
| Onto | Record advanced-packaging revenue in Q2; report Samsung using Onto ultrasonic on HB void inspect MP lines | [1×: PhotonCap] |
| 1y returns (18 Sep) | TER/FormFactor >3×; Advantest >2×; DI >2×; TSE (probe cards to all 3 memory makers) >5×; Nextin <−30%; Auros ~−50%; Unitest <−40% despite contracts; Techwing below start; Intekplus loss-making yet +2.7× | [1×: PhotonCap] |
| Author limits | No OEM quantified test-time vs stack height; Advantest EN materials omit “HBM”; path-agnostic toll = inference from Teradyne + KLA, not customer-confirmed | [1×: PhotonCap] |

### Near-term dates to check (author list)

| Date | What | Tag |
|---|---|---|
| 2026-10-15 | TSMC Q3 — advanced packaging expansion comments | [1×: PhotonCap] |
| 2026-10-22 | Intel + BESI — EMIB external customers; memory HB orders | [1×: PhotonCap] |
| 2026-10-27 | SK hynix + Teradyne — Indiana R&D testbed use; HBM test demand | [1×: PhotonCap] |
| 2026-10-28 | Advantest (IR-confirmed) + KLA — memory tester share; adv. pkg process-control outlook | [1×: PhotonCap] |
| Oct 2026 | OCP Global Summit, SEDEX — HBF / 3D stacked DRAM follow-ups | [1×: PhotonCap] |
| 2026-11-04 | FormFactor — HBM vs conventional DRAM mix | [1×: PhotonCap] |
| 2026-11-11 | Technoprobe 9M results (IR-confirmed) | [1×: PhotonCap] |
| Dec 2026 | IEDM — wafer-bonded DRAM / DRAM-on-logic papers | [1×: PhotonCap] |
| 1H 2027 | Enterprise SSD MP on 375L wafer-bonded NAND | [1×: PhotonCap] |
| 2028-10 | Indiana cleanroom opens | [1×: PhotonCap] |

## Contradiction Check

**Supports (with named targets).** Strengthens [[Theses/000660 - SK Hynix]] packaging / HBM-leadership framing by converting “HBM share winner” into an explicit four-path platform map and by documenting management’s own admission that memory packaging alone is time-limited — consistent with any thesis Non-consensus Insight that the next edge is co-optimization with GPU/foundry/SiP rather than cube count alone. Supports WFE intensity read-through to [[Theses/AMAT - Applied Materials]] and [[Theses/LRCX - Lam Research]] on Path-1 hybrid bonding and Path-3 wafer bonding (EVG/TEL named on NAND bond; prior PhotonCap bonding maps), without requiring a new layer-count print. Strongly supports [[Theses/KLA - KLA Corporation]] process-control intensity: named ~$1.1B advanced-packaging process-control revenue (+>70%) with HBM and hybrid bonding as explicit drivers — the cleanest single global number in the money-map chapter. Supports [[Theses/AEHR - Aehr Test Systems]] if the live book holds it: Aehr’s lead AI customer pulling burn-in from system to wafer level is exactly the “screen earlier because package value rose” mechanism. Aligns with sector packaging ABF+CoWoS / three-buyer race color already circulating on NVDA/LRCX/AMAT/KLAC surfaces: CoWoS-S vs CoWoS-L stress peaks and EMIB optionality are concrete substrate for that race from the HBM supplier’s side.

**Challenges (with named targets).** Challenges any 000660 bull that treats the equity as a pure HBM-bit volume compounder with packaging as a solved cost center — the packaging exec’s HBM-centric package wish (and immediate self-check that the company cannot do it yet / TSMC would not sit still) is a named capability gap, not false modesty. Challenges Path-agnostic “buy all Korean test & inspection” baskets: filings show electrical test collecting the HBM4 toll now while optical/metrology Korean names are loss-making until hybrid bonding reaches MP — same label, opposite P&L. Softly challenges over-weighting Path 4 / Indiana 2.5D as near-term: company says commercialization undecided; groundbreaking omits “2.5D”; author sequences Path 4 behind 1 and 3. Challenges a hybrid-bonding-only equipment map (including PhotonCap’s own 17 Sep 22-company list): that map is Path 1 of four. Challenges reading FormFactor/Teradyne as pure package-value annuities: FormFactor Q3 DRAM probe cards guided flat with mix shift HBM→conventional DRAM; Teradyne Q3 below Q2 on AI-compute order timing — toll rises with opportunity cost of HBM wafers, but quarterly collection still follows wafer-start allocation.

**Honest low-signal admission.** This source does not print SK hynix quarterly HBM bit share, cube ASP, or a customer-confirmed test-seconds-per-stack curve — the operating falsifiers that would touch conviction. It is a packaging-platform and test-intensity map built from a closed roundtable plus public slides/filings. A note that only restates “HBM is important and needs packaging” without the consensus contrast (memory-chip race vs four-path packaging + cross-path test toll) would be low-signal; the contrast is the ingestable edge. No conviction or status change implied on 000660, AMAT, LRCX, KLAC, or AEHR.

## Source Excerpts

> "From a packaging development executive at that company, I heard in person that there isn’t much time left to get by on memory packaging technology alone."

> "If I boil down the answer I heard into one sentence, the fight after HBM happens in packaging platforms more than in memory chips."

> "Raise bandwidth to get over the memory wall and power goes up, power goes up and heat hits the DRAM, and the road to fixing that through device scaling is blocked. Push on one wall and the wall next to it gives way. So the road that remains is how you stack the chips, where you place them, and what you connect them with, which is to say packaging."

> "I drew the four paths with equal weight. Which ones I think come first is a separate matter… I see Path 1 and Path 3 as where money and people attach first."

> "Whichever of the four paths wins, you still have to screen parts before you bond them. It’s the seat that collects a toll. The more expensive the package gets, the more one defect costs, and the money spent on test rises with the value of the package."

> "The toll is currently being collected first in electrical test… The toll in optical inspection and metrology is, for now, being collected by global companies like KLA, Camtek and Onto."

> "Base Case. Through 2028 the center of revenue stays on Path 1… Either way, test that screens HBM in advance of its entry at the first step of assembly keeps growing, and those orders show up first in electrical test, as they do now."

> "Downside. If no named customer or design completion news appears for SK hynix’s DRAM on logic by the end of 2027, it means half of Path 3 was a slide. And if TSMC takes all of the work of bonding logic and memory together, memory companies’ packaging investment shrinks and the subject of this map changes from SK hynix to TSMC."
