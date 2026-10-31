---
date: 2026-09-14
tags: [research, semiconductors, networking, AI-compute, QCOM, AMZN, AAPL, CRDO, CBRS, NVDA, MRVL]
sector: Custom Silicon & Networking Semiconductors
ticker: QCOM
source: 'https://irrationalanalysis.substack.com/p/market-memo-qualcommamazon-apple'
source_type: news
propagated_to: [CRDO, CBRS, NVDA, MRVL, ALAB, AVGO, LITE]
---

# [Market Memo] Qualcomm/Amazon, Apple C2 Modem, Credo uLED 30M Claim, Cerebras I/O Conspiracy Theory — Irrational Analysis

## Thesis Delta
Consensus still prices the Qualcomm–Amazon announcement as a material AI/datacenter diversification offset to Apple modem risk, treats Apple’s C2 mmWave modem as on-track-but-not-early relative to the April 2027 QTL cliff, reads Credo’s Goldman Sachs TMT uLED “30-meter” claim as optical-leg validation colour for [[Theses/CRDO - Credo Technology]], and treats Cerebras SuperNova / CS-4 I/O doubling (1.2→2.4 Tb/s) as a clock-scaled bandwidth print without committing to physical I/O topology. This 14 September 2026 Irrational Analysis market memo instead frames the AWS deal as low-margin backend physical-design plus Alphawave SerDes IP (and possibly coherent-lite DSP already underway on SF4X) already inside guidance and timed to drown Apple modem news; upgrades the Apple C2 mmWave print to **ahead of schedule**, fully self-sufficient, and the reason last-minute Apple modem share to Qualcomm was slashed from the original ~20% plan to low-single-digit (contractual MOV only) with “spicy” April 2027 QTL exposure; calls the Credo 30 m uLED claim physically non-credible (chromatic + modal dispersion; maybe 10 m; OCP demo pending); and, after Hot Chips 2026, elevates confidence from 70%→100% that Cerebras on/off-wafer I/O is a parallel-port **direct extension of the NoC** — shoreline efficiency ~0.0056 Tbps/mm versus ≥1 Tbps/mm for even weak SerDes — with a SkyeChip custom-interface engagement as the only named remediation path. Continuity: [[Research/2026-07-30 - QCOM Apple Modem Design-Out War Preview - deep-dive]], [[Research/2026-08-19 - CBRS NVDA VICR - Irrational Cerebras Supernova - news]]. Live Holdings (15 names, 2026-09-10) include [[Theses/NVDA - Nvidia]] and [[Theses/MRVL - Marvell Technology]]; not QCOM/AMZN/AAPL/CRDO/CBRS. No conviction or status change.

## Summary
IA’s 14 September 2026 “market memo” is labelled low-effort side-topic filler: four mini-briefs. The load-bearing spines are Apple C2 mmWave and Cerebras I/O topology; Qualcomm/Amazon and Credo uLED are framing and falsification colour.

**Qualcomm / Amazon.** Deal is likely **backend physical design services with Alphawave SerDes IP bundled**, not a headline AI-accelerator franchise win. Secondary colour: assumed **800G DSP on SF4X** (optical DSP shortage); heard the project is actually **coherent-lite DSP** underway **before** the Alphawave buy. Alphawave/QCOM framed as the only good **112G SerDes on SF4X**; **224G** “has never shown evidence of functioning.” AWS historically blacklisted Alphawave after an N7 episode. Commercial read: deal “fine,” but **margins likely low** — much lower than Apple modem margins this revenue attempts to replace and QTL revenues “definitely going to be in jeopardy early next year.” Deal was **already in guidance**; IA thinks the press release was timed to drown Apple modem news. No QCOM/AMZN thesis in vault — key question against any read that AWS services cleanly offset QTL cliff. Soft adjacency: [[Theses/MRVL - Marvell Technology]]; Alphawave colour in [[Theses/CRDO - Credo Technology]].

**Apple C2 modem.** Apple got **mmWave support in time for the QTL licensing cliff** — “massive implications and… very under-covered.” Original IA theory (also [[Research/2026-07-30 - QCOM Apple Modem Design-Out War Preview - deep-dive]]) was a **temporary Verizon waiver** for one year of US iPhones without mmWave while C-band (2021 purchase) finished, with compromise mmWave next year. Ahead-of-schedule C2 means Apple is **fully self-sufficient** and can attack Qualcomm with little repercussion; Apple kept this under wraps and **surprised Qualcomm management last month or so**. Original plan **~20% share to Qualcomm this year** → last-minute **low single-digit** (contractual MOV). “Things are gonna get spicy in April 2027.” Confirmatory escalation of the July design-out note: the mmWave gate scored open then is now scored cleared.

**Credo uLED 30 m.** Credo CEO claims at Goldman Sachs TMT (SF) that IA missed. Even after fixing several “un-fixable” problems, uLED hits **massive chromatic and modal dispersion**. Verdict: **no way 30-meter works, let alone reliably** — “bullshit”; “MAYBE 10 meter”; “no amount of DSP” fixes 30 m. OCP demo coming; IA wants ≥30 minutes of interrogation. Physics challenge to Goldman optical colour — **no-touch** AEC share / FY27 optical guide / GM triggers on [[Theses/CRDO - Credo Technology]].

**Cerebras I/O.** Pre–Hot Chips 2026 IA was **70% confident** on/off-wafer I/O was a direct NoC extension; after JP at the conference “pretended not to understand,” confidence is **100%**. Mechanism: **parallel port** + NoC extension — explains I/O defensiveness and why improving existing I/O has been “effectively impossible.” Schematic: NoC → buffer chain → far pads on two edges (post-wafer N5 / custom metal stack unclear). Better cooling/power **doubled all clocks**; NoC and external I/O doubled **because they are one and the same**. Parallel = many wires at chip clock; SerDes = fewer wires much faster. Speculative lanes ~200→~400 MHz on CS-3. Shoreline: **2×21.5 cm = 43 cm**; WSE-3 turbo **2.4 Tbps** → **0.0056 Tbps/mm** vs ≥**1 Tbps/mm** weak SerDes. Remediation tip: **SkyeChip** custom interface IP (Design & Reuse) — unclear serialize vs better parallel NoC extension. Continuity: SuperNova I/O-from-NoC-clock colour; [[Theses/CBRS - Cerebras Systems]] Insight #3 / Outstanding Q4.

## Evidence

| Claim | Figure / fact | Provenance |
| --- | --- | --- |
| QCOM–AMZN deal | Backend PD + Alphawave SerDes IP; margins low; already in guidance; PR timed vs Apple modem | [1×: Irrational Analysis] |
| DSP colour | Assumed 800G SF4X; heard coherent-lite, pre-Alphawave buy; 112G good / 224G unproven on SF4X | [1×: IA] |
| QTL / Apple cliff | Early next year / April 2027 “spicy” | [1×: IA]; [Research/2026-07-30] Apr 1 2027 |
| Apple C2 mmWave | Ahead of schedule; self-sufficient; surprised QCOM ~last month | [1×: IA] |
| Apple→QCOM modem share | Plan ~20% this year → low-single-digit (MOV) | [1×: IA] |
| Prior mmWave theory | Temporary Verizon waiver; C-band from 2021 | [1×: IA] |
| Credo uLED | CEO claimed 30 m at GS TMT; IA: non-credible; maybe 10 m; OCP demo | [1×: IA] |
| Cerebras I/O confidence | Pre–HC 70% → post–HC 100%: parallel NoC extension | [1×: IA] |
| Clock identity | NoC + external I/O same doubled clock domain | [1×: IA] |
| Lane rate (est.) | ~200→~400 MHz on CS-3 | [1×: IA / est.] |
| Shoreline / I/O density | 2×21.5 cm=43 cm; 2.4 Tbps → 0.0056 Tbps/mm vs ≥1 Tbps/mm SerDes | [1×: IA] |
| Remediation | SkyeChip custom interface IP | [1×: IA] / [web: design-reuse.com] |
| Absences | No AWS $, Apple share 8-K, uLED datasheet, NoC clock, or SkyeChip serialize choice | [est. absence] |

## Contradiction Check
**Corroborates / escalates**: [[Research/2026-07-30 - QCOM Apple Modem Design-Out War Preview - deep-dive]] — C2 mmWave ahead of schedule **clears** the Verizon-waiver hedge; ~20%→low-single-digit and April 2027 QTL **reconfirmed**. [[Research/2026-08-19 - CBRS NVDA VICR - Irrational Cerebras Supernova - news]] — I/O-from-NoC-clock upgraded to **100%** parallel-port topology; shoreline math quantifies “still the bottleneck.” [[Research/2026-08-19 - CBRS NVDA - SemiAnalysis Cerebras CS-4 - deep-dive]] 1.2→2.4 Tb/s consistent with WSE-3 turbo total.

**No QCOM / AAPL / AMZN thesis**: raises whether low-margin AWS PD/SerDes (already guided) offsets QTL once Apple is mmWave-self-sufficient — no conviction path created.

**[[Theses/CRDO - Credo Technology]]** (draft, low): uLED 30 m is a **physics-credibility challenge** to conference optical colour — **no-touch** → HIGH / → LOW / → CLOSE (AEC share, optical >$600M GM, concentration). Soft adjacency to Non-consensus Insight #2 only as “do not treat uLED reach claims as optical-leg confirmation.” Conviction / status unchanged.

**[[Theses/CBRS - Cerebras Systems]]** (active, low): parallel NoC I/O + 0.0056 Tbps/mm **supports** Insight #3 / interconnect asymmetry and Outstanding Q4 — **no-touch** → HIGH / → LOW / → CLOSE. SkyeChip is a named remediation **option**, not a serialize decision. Conviction / status unchanged.

**[[Theses/NVDA - Nvidia]]** / **[[Theses/MRVL - Marvell Technology]]** (Live Portfolio): no CUDA/ASIC, Rubin, or MRVL DSP-share print — SerDes/handset colour only. Soft backdrop [[Theses/ALAB - Astera Labs]] / [[Theses/AVGO - Broadcom]] / [[Theses/LITE - Lumentum]]. Conviction unchanged.

## Open Questions
1. Apple C2 mmWave attach / residual QCOM modem share before April 2027 QTL?
2. AWS–QCOM mix (PD vs SerDes IP vs coherent-lite DSP) and margin vs QTL?
3. Credo OCP uLED demo: measured reach / BER?
4. Cerebras/SkyeChip: serialize vs parallel; two vs four edges; NoC clock / edge pin util?

## Source Excerpts
> "This deal is likely for backend physical design services with some SerDes IP (Alphawave) bundeld. … Already in Qualcomm’s financial guidance… timed… to drown out Apple modem news." [1×: IA]

> "Surprised they got mmWave support in time for the QTL licensing cliff. … Original plan was for 20% share… slashed to low single-digit… spicy in April 2027." [1×: IA]

> "No way they have 30-meter working at all… No amount of DSP can make uLED work at 30-meter. MAYBE 10 meter." [1×: IA]

> "Before Hot Chips 2026, I was 70% confident… now 100% confident. … I/O is a parallel port and direct extension of the NoC." [1×: IA]

> "2 edges each at 21.5 cm = 43 cm … total I/O = 2.4 Tbps… 0.0056 Tbps/mm … Even a dogshit LR/VSR/XR SerDes can hit at least 1 Tbps/mm." [1×: IA]
