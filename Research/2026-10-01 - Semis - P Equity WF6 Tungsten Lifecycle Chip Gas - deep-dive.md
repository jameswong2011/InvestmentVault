---
date: 2026-10-01
tags: [research, amat, lrcx, 000660, sndk, 285a, klac]
source: 'https://pequityresearch.substack.com/p/from-tungsten-rock-to-the-gas-that'
source_type: deep-dive
propagated_to: [000660, 285A, AMAT, KLA, LRCX, SNDK]
---

# From Tungsten Rock to the Gas That Deposits Inside Chips (WF6)

## Thesis Delta

Consensus often prices China tungsten risk as (a) a mine-gate ore shortage, (b) a blanket ban on the electronic gas itself, or (c) imminent Japanese WF6 plant closures that would starve advanced fabs of tungsten precursor — implying acute, binary shortage for CVD/ALD tool OEMs and memory makers. This source implies a sharper midstream story: China's February 2025 licensing and January 2026 Japan dual-use controls bite at APT / tungsten oxide / powder conversion, not at listed WF6; Japanese and Korean producers found alternative feedstock with less disruption than headlines claimed; and the durable outcome is concentration of *qualified* semiconductor-grade WF6 into Chinese integrated capacity (CSSC Peric) plus compressed 3-month distress qualification (Foosung), not ex-China diversification. For held semicap and memory names — [[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/000660 - SK Hynix]], [[Theses/SNDK - Sandisk]], [[Theses/285A - Kioxia]] — the investment-relevant constraint is 12–18 month fab qualification of gas sources and conformal W fill process capability, not scrap tungsten rock tonnes.

## Summary

P Equity Research (Red Earth Intel) walks the full tungsten-to-chip chain: ore (wolframite / scheelite) → ~60–65% WO₃ concentrate → high-pressure leach / impurity removal → ammonium paratungstate (APT) and blue/yellow tungsten oxides → hydrogen-reduced metal powder → direct fluorination to WF6 → CVD/ALD reduction to tungsten metal inside contacts, plugs, and vias. The author's central claim is that "control the tungsten processing, control the chain": a concentrate cannot enter a fab supply chain until it passes chemical midstream, powder specification (mesh, morphology, oxygen, trace metals — powder for carbide is not powder for WF6), fluorination, fractional distillation, packaging in non-reactive nickel vessels, and customer qualification. China controls roughly 80% of mining (author believes higher) and an even more concentrated processing share; policy interventions in February 2025 (APT, oxides, carbide on licensing) and January 6, 2026 (Japan dual-use powder collapse) land at that conversion step.

On the April 2026 Japan WF6 shutdown narrative, the piece is explicitly corrective. Named capacities — Kanto Denka ~1,500 tpa, Central Glass ~600 tpa, Shin-Etsu ~2,000 tpa (inventory weeks), SK Materials Korea ~2,500 tpa (then <50% utilization after Beijing discovered Korea→Japan powder transshipment) — match the rumor set, but industry feedback (including tungsten suppliers) leads the author to high confidence that Japanese and Korean producers secured alternatives and kept production going with minimal disruption; from June, Korea–China relations and powder security improved. CSSC Peric's investor disclosure of planned overseas production curbs in H2 2026 and incremental customer order discussions is treated as a commercial signal, not independent proof of named plant closures. Three implications: layered controls choked JP (and partially KR) feedstock; fabs must diversify WF6 suppliers and the spare capacity sits with Chinese integrated producers; recycled tungsten helps only where purity meets gas-grade specs.

Inside the fab, WF6 is a precursor reduced (classically WF6 + 3H2 → W + 6HF, with silane-assisted nucleation in real flows) to deposit conformal tungsten into high-aspect-ratio features. Tungsten is not the lowest-resistivity interconnect metal (copper wins in bulk) but wins on process compatibility, electromigration, and void-free fill — especially critical as 3D NAND stacks grow taller, where trapped corrosive gas pockets kill dies. Molybdenum is emerging for some next-generation contacts and memory structures; that is a gradual process-integration transition, not a reason to dismiss today's installed WF6 base. Semiconductor-grade WF6 starts at 5N (99.999%); higher grades exist, but each purity step requires dedicated purification plant/equipment from powder feed onward — a single contaminant atom can spike wafer failure rates.

The bottleneck-within-bottleneck section argues ex-China APT refining capacity available to commercial (especially semiconductor) customers is thin: Springer APT is described as the only APT refinery on US soil; Elmet's ~$450m Department of War funding into a Springer JV plus a 4.99% stake in Masan High-Tech and a Tungsten West concentrate offtake point primarily at US defense replenishment, with semiconductor as residual if anything is left. Foosung reportedly compressing Chinese WF6 qualification from ~12–18 months to ~3 months is framed as a distress signal of urgency, not market efficiency. Collateral demand from cemented carbide / PCB drill bits (tougher M9 / glass-cloth / CCL stacks shorten bit life) tightens the same midstream pool. Net: more ex-China mines will shift the choke from concentrate scarcity to APT plants; mines without conversion remain "just miners"; and the semiconductor stream, though tiny versus USGS-cited US carbide share (~60% of US consumption), is strategically decisive because a few thousand tonnes of powder feed the entire global WF6 industry.

## Framework / Mental Model

**Tungsten-to-WF6 lifecycle choke model** (author's chain, re-usable for any specialty electronic gas):

1. **Rock / mineralogy** — Wolframite (Fe,Mn)WO₄ vs scheelite CaWO₄; different liberation and leach chemistries (alkaline pressure digestion vs acid/alkaline scheelite routes); gravity / flotation / magnetic separation to ~60–65% WO₃ concentrate.
2. **Chemical midstream** — Concentrate → tungstate solution → impurity removal (Mo, Si, V, P matter) → ammonium tungstate → crystallised APT → calcination to BTO/YTO. APT is the tradable refined intermediate Rotterdam prices against; a mine without conversion capacity is not a fab supplier.
3. **Powder family** — Hydrogen reduction WO₃ + 3H2 → W + 3 H₂O; particle size, morphology, oxygen, trace metals, and mesh are application-specific. Carbide powder ≠ WF6 powder.
4. **Gas synthesis & logistics** — W + 3F2 → WF6; fractional distillation (remove WOF₄ etc.); 5N+ analytical release; nickel-compatible packaging. WF6: mp 2.3°C, bp 17.5°C, ~12.9 kg/m³ at 15°C (~11× air), violently moisture-reactive — handling/abatement dominate cost.
5. **Fab deposition** — Precursor reduction to conformal W in contacts/plugs/vias; process + void-free fill is itself a manufacturing constraint as NAND stacks rise.
6. **Qualification clock** — New electronic gas from R&D complete to customer volume typically 1–2 years (CSSC Peric investor framing); already-qualified expansion faster; 3-month compression = distress.
7. **Policy lever location** — Licensing/export controls that hit APT/oxides/powder move the effective choke even when WF6 itself is not on the catalogue list.

Apply by asking, for any purported "tungsten shortage" headline: which stage failed (mine, APT, powder spec, fluorination, packaging, or fab qualification), and whether the named capacity is *qualified* for semiconductor grade.

## Evidence

| Stage / claim | Figure or fact | Provenance |
|---|---|---|
| China mining share | ~80% global tungsten mining (author believes higher; processing more concentrated) | [1×: P Equity / Red Earth Intel] |
| Marketable concentrate | Typically ~60–65% WO₃ | [1×: P Equity] |
| Feb 4, 2025 CN export controls | Licensing on APT, tungsten oxides, tungsten carbide (+ some solid/alloy forms & tech); WF6 *not* on that list | [1×: P Equity citing CN catalogue] |
| Jan 6, 2026 Japan dual-use | Powder exports Japan → near zero; turning point for JP WF6 feedstock | [1×: P Equity; see also prior Red Earth "China Tightened The Tungsten Tap Again"] |
| JP WF6 named capacity (rumor set) | Kanto Denka ~1,500 tpa; Central Glass ~600 tpa; Shin-Etsu ~2,000 tpa (weeks of feedstock) | [1×: P Equity / industry rumor + supplier feedback] |
| KR WF6 | SK Materials ~2,500 tpa; utilization <50% after Apr powder-export collapse on Korea→Japan transshipment; recovery from Jun | [1×: P Equity] |
| Author correction on JP/KR disruption | High confidence from industry/supplier feedback: alternatives found, minimal disruption vs news overstatement | [1×: P Equity primary read] |
| CSSC Peric WF6 capacity | 2,000 tpa effective 6N; +1,000 tpa expected late 2027 (project, not current) | [1×: CSSC Peric Apr 2026 investor disclosure via P Equity] |
| CSSC commercial signal | Overseas makers announced planned H2 2026 curbs; customers discussing incremental orders with CSSC | [1×: CSSC Peric issuer statement — not independent closure proof] |
| Semicon-grade purity floor | Minimum 5N (99.999%); higher grades require dedicated further purification plant/equipment | [1×: P Equity; Air Products process description cited for Ni vessels + distillation] |
| WF6 physicals | Colourless toxic corrosive liquefied gas; mp 2.3°C; bp 17.5°C; density ~12.9 kg/m³ @ 15°C (~11× air); moisture-reactive | [1×: P Equity / industry gas data] |
| Synthesis / deposition reactions | W + 3F2 → WF6; WF6 + 3H2 → W + 6HF (+ silane-assisted nucleation in real CVD) | [1×: P Equity process chemistry] |
| US demand split (not global) | USGS ~60% US tungsten consumption → cemented carbide; balance alloys/steels/electrical/chemicals | [web: USGS via P Equity] |
| WF6 powder feed scale | "A few thousand tonnes" of W powder feed entire global WF6 industry | [1×: P Equity] |
| Qualification timeline | Standard 12–18 months; CSSC: R&D→volume generally 1–2 years; Foosung said compressing China WF6 qual to ~3 months | [1×: P Equity / CSSC investor + Foosung rumor] |
| US APT midstream | Springer APT = only APT refinery on US soil; Elmet ~$450m DoW funding → Springer JV; Elmet 4.99% Masan High-Tech + Tungsten West concentrate offtake — customer framed as US Defense first | [1×: P Equity Sep context] |
| Substitute path | Mo emerging for some next-gen contacts/memory; gradual; does not displace installed WF6 base this year/next | [1×: P Equity] |
| Collaterals | Same W midstream feeds carbide PCB drill bits; tougher M9/glass-cloth/CCL stacks → shorter bit life → bit price cycle | [1×: P Equity] |

**Held / adjacent tool & memory touchpoints (synthesis, not source-named tickers):** Tungsten CVD/ALD chambers and process IP sit in the deposition franchise of [[Theses/AMAT - Applied Materials]] and etch/deposition adjacency at [[Theses/LRCX - Lam Research]]; void-free high-aspect W fill intensifies as 3D NAND stacks rise for [[Theses/000660 - SK Hynix]], [[Theses/SNDK - Sandisk]], and [[Theses/285A - Kioxia]]. Metrology/inspection at [[Theses/KLA - KLA Corporation]] is second-order (defectivity from contamination / voids). No source claim that tool OEMs face unit-shipment cliff from the April rumor set; the author's correction cuts against acute gas-starvation narratives.

## Contradiction Check

Anchors to the live [[Theses/AMAT - Applied Materials]] and [[Theses/LRCX - Lam Research]] deposition/process-intensity edge, and to memory NAND stack-height / materials-fill constraints on [[Theses/000660 - SK Hynix]] / [[Theses/SNDK - Sandisk]] / [[Theses/285A - Kioxia]]:

- **Supports (with nuance):** Specialty-materials and process-fill difficulty as durable manufacturing constraints — taller 3D NAND making void-free W CVD harder strengthens the case that deposition *technology* (tool + process) remains scarce even when rock tonnes look abundant. Midstream concentration into Chinese qualified WF6 raises geopolitical/process-risk premia on any fab that still leaned on JP gas brands.
- **Challenges headline-risk framing:** If the book or sector narrative had internalized "Japanese WF6 plants shut → acute precursor shortage → near-term fab/tool disruption," this source *falsifies the severity* (alternatives found; minimal disruption; WF6 not on Feb 2025 list) while *confirming the structural concentration* (CSSC expansion, Foosung 3-month distress qual, thin ex-China APT for commercial/semicon use). Do not treat the April rumor wave as a confirmed volume cliff for AMAT/LRCX chambers.
- **Open / no dedicated WF6 thesis:** There is no live single-name thesis on CSSC Peric, Kanto Denka, Central Glass, Shin-Etsu, SK Materials, Foosung, Elmet, Masan, or Springer APT. Open questions for later `/sync` / follow-ups: (1) which memory and foundry customers have already dual-sourced Chinese 6N WF6 vs still on JP/KR skus; (2) whether Elmet/Springer/Masan capacity ever becomes semiconductor-available after defense offtake; (3) pace of Mo contact substitution in HBM/DRAM middle-of-line vs continued W CVD dependence. Conviction/status on all held names unchanged by this ingest.

## Source Excerpts

> "It is also a story about where the real constraints sit. They are not automatically at the mine. They can sit in chemical conversion, in purity control, in specialty-gas manufacturing, or in the 12 to 18 months it takes to qualify a new source before it's allowed to enter the semiconductor supply chain."

> "The February 4, 2025 export controls put APT and tungsten oxides on a licensing regime. The January 6, 2026 dual-use export controls on Japan tightened the screws further. Both interventions land at the chemical-intermediate stage. The midstream. Not the mine gate. Not WF6."

> "News had overstated the disruption. Both Japanese & Korean were able to find alternative supplies, and have kept production going with minimal disruption."

> "Foosung, a Korean WF6 producer, is said to be in discussions to source WF6 directly from China and has shortened its qualification timeline to three months. That compressed timeline is not a market efficiency. It is a distress signal."

> "You can mine all the tungsten you want. If no one can convert it, purify it, fluorinate it, and qualify it, it does not make its way into the semiconductor supply chain."

> "The supply chain is not diversifying. It is concentrating. And it is concentrating in the same country that controls the mining and the APT conversion."
