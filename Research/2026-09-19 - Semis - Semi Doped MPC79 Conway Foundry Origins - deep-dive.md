---
date: 2026-09-19
tags: [research, Semiconductors, TSM, LRCX, AMAT, KLAC, NVDA, 000660]
sector: Semiconductors
ticker: TSM
source: 'https://semidoped.substack.com/p/til-in-1979-82-chip-designs-went'
source_type: deep-dive
title: 'In 1979, 82 chip designs went to packaged silicon'
publication: Semi Doped
propagated_to: [TSM, LRCX, AMAT, KLA, NVDA, 000660]
---

# In 1979, 82 chip designs went to packaged silicon

## Thesis Delta

Consensus prices today's foundry/fabless split — and the design-vs-manufacturing wall that makes [[Theses/TSM - Taiwan Semiconductor]] a pure-play contract foundry — as if it were physics or an eternal industry natural. Semi Doped's 2026-09-19 historical essay implies the opposite: dimensionless design rules, the multi-project wafer that amortised fab cost across remote designers, and the MOSIS pipeline that institutionalised that operating system were deliberate inventions (Mead-Conway lambda rules → MIT 1978 class → MPC79 load test → USC MOSIS 1981), not inevitable outcomes of Moore's Law. Soft relevance only: no ticker price call, no conviction/status change; the delta is industry-structure memory for [[Sectors/Semiconductor Foundries]] and for WFE theses on the manufacturing side of that wall ([[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]]), plus [[Theses/NVDA - Nvidia]] / [[Theses/000660 - SK Hynix]] as fabless or IDM-adjacent consumers of the foundry separation.

Mental-model triggers for a later `/sync` (ingest does not write thesis/sector bodies): Generalist [G-4] Perez irruption — "toy methods" push-back against dimensionless rules was craft priesthood defending the pre-abstraction regime; Generalist [G-13] expectations investing — market prices TSMC rents as node/CoWoS capacity, while this source isolates the prior institutional invention that made pure-play foundry thinkable; Value Layer Monopoly adjacency — once design abstracts from fab physics, scarcity migrates to whoever owns the manufacturing OS and yield curve.

## Summary

Semi Doped reconstructs the December 1979 Multi-Project Chip run (MPC79) as the load-bearing origin story of fabless silicon. On the morning of 5 December 1979, Xerox PARC delivered merged mask data — late against a 4 December 17:00 deadline — holding 82 chip designs by 124 designers, packed into 12 die types across two wafer types, gathered over the ARPANET from MIT, Caltech, Stanford, Illinois, Rochester, plus faculty projects from Berkeley, CMU, Yale, Washington, Colorado Springs and Bristol. Micro Mask wrote patterns with an electron beam; first masks reached Hewlett-Packard's IC Processing Laboratory on the afternoon of 6 December, wafers already running. A poly-deposition failure cost roughly eight days; Christmas cost more. One wafer set completed 28 December, the other 31 December; individually wire-bonded packaged chips shipped 2 January 1980 — twenty-nine days if a design fit its allocation, had syntactically correct code, and was submitted as finished. Conway's documentation labels last-minute self-breaks "glorious disasters."

The heresy was not the calendar. Before Mead-Conway, chip design meant cutting Rubylith with an X-Acto knife while holding doping profiles, electron mobility, and lithography resolution in the same head — design and manufacturing as one priesthood. Carver Mead (Caltech) and Lynn Conway (PARC LSI Systems) argued in the mid-1970s that denser chips would choke Moore's Law if every designer still worried about physics. Their answer was software-like abstraction: throw out the physics, keep the geometry. Conway's design rules were dimensionless, scaled by a single variable lambda. Draw rectangles, obey the ratios, and the chip works — no lithography-tool briefing for a CS graduate student.

Design became cheap; fab stayed ruinously expensive. Conway's next move was economic: pull all 82 student designs back across the ARPANET, compile one master file, and share one piece of silicon — the multi-project wafer (MPW). She had already prototype-taught the pipeline in Fall 1978 as a visiting associate professor at MIT from a near-finished draft of *Introduction to VLSI Systems*: that December the class sent 19 projects to PARC and got packaged silicon back 18 January. Spring 1979 she specified what amounted to an operating system for the whole pipeline — remote design intake, space allocation, mask-making, fab, packaging against a deadline. Alan Bell and Martin Newell architected it over summer and coded it that fall; MPC79 was the load test (about four times the project count, on a broken fab, over a holiday). When it held, the system moved to USC's Information Sciences Institute and became MOSIS in 1981. The textbook was in use at nearly 120 universities by 1983. Stanford's James Gibbons later wrote that Conway was the singular force behind the entire foundry development that followed.

The essay's second half is attribution repair, not a second industry thesis. Mead became a Silicon Valley legend; Conway did not become a household name. Eleven years earlier, in 1968, she was primary architect of dynamic instruction scheduling in IBM's secret Advanced Computing Systems division — out-of-order execution still in every modern laptop and smartphone. The Computer History Museum says ACS appears to have been the first superscalar design; it was secret, then cancelled. Tomasulo's 1967 single-issue scheme got the textbook name; Conway's work sat in classified memos for decades. After she told a supervisor she was transitioning, IBM fired her in August 1968. She restarted under a new name in deep stealth, came out in 1999 when Mark Smotherman was reconstructing ACS, and received IBM's public apology and lifetime achievement award in 2020 at age 82 — fifty-two years later. For the vault the biography is provenance of who invented the foundry OS, not a separate catalyst.

## Framework / Mental Model

### Mead-Conway abstraction stack → foundry operating system

Semi Doped advances a named causal stack. Re-apply it to today's foundry/fabless and WFE structure.

| Layer | What it does | Pre-Mead-Conway | Post-invention |
|---|---|---|---|
| Geometry-only design rules | Dimensionless lambda-scaled rectangles | Design = manufacturing craft | CS students design without tool briefings |
| Remote design intake | Network submission of finished, allocated layouts | Local fab access; gatekeeping | Distributed university + research designs |
| Multi-project wafer (MPW) | Many designs share one mask/wafer run | One design → one expensive lot | Amortised fab cost across N projects |
| Pipeline OS (MPC → MOSIS) | Allocation, mask, fab, package against deadline | Ad-hoc PARC favour runs | Institutional foundry service (MOSIS 1981) |
| Industry consequence | Design separates from manufacturing | IDM-integrated priesthood | Fabless + pure-play foundry thinkable |

**Methodology:** treat every modern pure-play foundry claim (customer design files in / silicon out, ASP × volume × yield) as an instance of this stack. Ask which layer is still scarce: design-tool abstraction is commoditised EDA; MPW-style cost-sharing evolved into shuttle/NTO runs; the scarce OS today is leading-edge process + yield learning + advanced packaging. Do not confuse the 1979 invention (separation became possible) with the 2026 rent location (who owns the manufacturing OS).

**Falsifier:** if design and manufacturing re-merge as the binding constraint (e.g., tightly coupled backside-power / CoWoS co-optimisation that only an IDM-like partnership can hold), the abstraction wall thins — consistent with [[Theses/TSM - Taiwan Semiconductor]] §Key Non-consensus Insights on A16/NVDA architectural dependence, without overturning the foundry model.

## Evidence

All figures below are Semi Doped's recounting unless tagged otherwise. Quantitative claims: `[1×: Semi Doped]` / `[web: semidoped.substack.com]`.

**MPC79 run chronology** `[1×: Semi Doped]`

| Event | Date / figure | Note |
|---|---|---|
| Soft deadline | 4 Dec 1979, 17:00 | Designs finished/submitted |
| Mask data to Micro Mask | 5 Dec 1979, ~10:00 | Late vs prior-afternoon deadline |
| Designs / designers | 82 designs; 124 designers | Students + faculty/research staff |
| Die / wafer packing | 12 die types; 2 wafer types | Merged master file (Alan Bell) |
| First masks at HP IC lab | 6 Dec 1979, ~17:00 | E-beam at Micro Mask; wafers already started |
| Poly-deposition failure | ~8 days delay | Plus Christmas calendar drag |
| Wafer set exits | 28 Dec and 31 Dec 1979 | Two wafer types |
| Packaged chips shipped | 2 Jan 1980 | Individually wire-bonded per project |
| Door-to-door elapsed | 29 days | Fit + syntax-correct + submitted-as-finished gate |

**Prototype → institutionalisation** `[1×: Semi Doped]`

| Milestone | Figure / date | Role |
|---|---|---|
| MIT visiting class (Conway) | Fall 1978 | Near-finished textbook draft |
| MIT class → packaged Si | 19 projects; Si back 18 Jan | First networked class→PARC→package loop |
| MPC79 vs MIT prototype | ~4× project count | Load test on broken fab over holiday |
| MOSIS institutional home | USC ISI, 1981 | Pipeline OS leaves PARC |
| Textbook adoption | ~120 universities by 1983 | *Introduction to VLSI Systems* |
| Attribution (Gibbons / Stanford, as cited) | Conway as "singular force" behind subsequent foundry development | Secondary quote via Semi Doped |

**Pre-abstraction regime** `[1×: Semi Doped]`

| Claim | Content |
|---|---|
| Tooling | Rubylith + X-Acto; designer held doping, mobility, litho resolution |
| Gatekeeping | Design and manufacturing same priesthood |
| Abstraction move | Dimensionless lambda rules; "toy methods" push-back (incl. inside PARC) |
| Economic bottleneck | Designing cheap; fabbing expensive → MPW as cost-share |

**ACS / attribution timeline** `[1×: Semi Doped]`

| Item | Figure |
|---|---|
| Dynamic instruction scheduling / ACS | Primary architect, IBM ACS, 1968 era |
| CHM characterisation (as cited) | ACS appears first superscalar; secret then cancelled |
| Tomasulo contrast | 1967 single-issue → textbook name + Eckert-Mauchly |
| IBM firing | Aug 1968, Amdahl office Sunnyvale |
| Coming-out / self-publish | 1999 |
| IBM apology + lifetime achievement | 2020; age 82; 52 years after firing |

## Contradiction Check

**Supports (named targets), soft / structural — not a price catalyst:**

- [[Theses/TSM - Taiwan Semiconductor]] §Business Model & Product Description ("Pure-play contract foundry — makes chips designed by others") and [[Sectors/Semiconductor Foundries]] §Industry history: the essay supplies the 1978–81 origin mechanism (lambda abstraction + MPW + MOSIS OS) behind the foundry/fabless split the thesis treats as present industry. It does **not** move CoWoS annuity, A16 exclusivity, Taiwan-tail, or any Conviction Trigger on TSM.
- [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]] §Industry Context (WFE oligopoly on the manufacturing side of the wall): once design abstracts from fab physics, capital and recipe intensity concentrate on equipment + process control. Historical confirmation of *why* that wall exists; no change to Aether/Akara/dry-resist or metrology conviction objects.
- [[Theses/NVDA - Nvidia]] (fabless, TSMC-dependent) and [[Theses/000660 - SK Hynix]] (IDM memory with foundry-adjacent HBM/base-die links): soft reminder that designer leverage and manufacturer leverage are different layers of the same invented stack.

**Challenges / does not challenge:**

- Does **not** challenge TSM §Key Non-consensus Insights on CoWoS-as-annuity, A16/NVDA lock-in, or COUPE — those are 2020s capacity/integration claims; MPC79 is institutional prehistory.
- Does **not** challenge live-book conviction or status on any holding; no Conviction Trigger variable is observed here.
- Honest low-signal ingest on ticker cash-flows: historical essay with biography coda. Non-consensus value is industry-structure memory (foundry separation was invented, not physics), not a catalyst-day delta. If `/sync` propagates, prefer a one-line Log on [[Sectors/Semiconductor Foundries]] §Industry history and a Related Research link on TSM — not Bull/Bear case edits.

## Source Excerpts

> "If a design fit its space allocation, had syntactically correct code, and was submitted as finished before the cutoff, it went on the wafer." — MPC79 acceptance gate `[1×: Semi Doped]`

> "Their answer was to throw out the physics and keep the geometry. Conway's design rules were dimensionless, scaled by a single variable called lambda." — Mead-Conway abstraction `[1×: Semi Doped]`

> "She specified what amounted to an operating system for the whole pipeline: take design files from remote users, juggle space allocation, drive mask-making and fab and packaging against a deadline." — MPC → MOSIS OS `[1×: Semi Doped]`

> "Stanford's James Gibbons later wrote that Conway was the singular force behind the entire foundry development that followed." — attribution `[1×: Semi Doped]`
