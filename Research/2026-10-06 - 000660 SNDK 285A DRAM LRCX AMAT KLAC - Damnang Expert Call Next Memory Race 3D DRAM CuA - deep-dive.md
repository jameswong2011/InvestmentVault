---
date: 2026-10-06
tags: [research, memory, semicap, '000660', sndk, 285a, dram, lrcx, amat, klac, mu]
sector: 'Memory & Semiconductor Equipment'
ticker: '000660'
source: 'https://www.damnang.com/p/the-next-memory-race-will-not-be'
source_type: deep-dive
publication: 'Damnang Research (paid subscriber)'
propagated_to: [000660, MU, SNDK, 285A, LRCX, AMAT, KLA, BESI, 6857, AEHR, TSM, INTC, ASMI, 036930, ONTO, CAMT, 6146]
---

# The Next Memory Race Will Not Be Decided by Scaling Alone

*Damnang Research expert call report, published 2026-10-06. Interview held September 19, 2026 (Pacific time), roughly 90 minutes, with a process development engineer at SK hynix's future technology research institute. Damnang edited it by theme rather than as a verbatim transcript and says the expert's answers are personal views, not company positions. In this note, **Expert** marks the engineer's claims, **Damnang** marks the editor's interpretation or added background, and **[VB read]** marks this vault's own inference.*

## Thesis Delta

**Consensus assumes** that [[Theses/000660 - SK Hynix]]'s HBM lead carries over into the next memory generation, and that the DRAM roadmap is still a node race (1c → 1d → High-NA EUV) whose equipment spend follows lithography and etch intensity. **This source implies** that leadership is earned one technology at a time. The SK hynix insider says, in his own view, that the company was *late* to cell/peripheral separation (Peri-on-Cell, wafer-to-wafer bonded DRAM), that Samsung, Micron and CXMT are already pursuing it, and that SK hynix had *not yet produced* HBM hybrid-bonding samples while Samsung reportedly had. He also expects vertical-gate 4F² to last only one or two nodes, and says rising EUV and etch costs are making the company weigh node transitions against cost. That moves the incremental DRAM equipment wallet toward wafer-to-wafer bonding, lateral (selective/chemical) etch inside the clean tool category, and new 3D internal metrology, and away from a pure High-NA-led shrink. **Conviction-trigger touch (flag for /sync, not a status change):** any 000660 trigger or Non-consensus Insight that assumes HBM process leadership transfers to HBM4E/HBM5 hybrid bonding gets a dated, qualified negative data point. Memory-WFE theses ([[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]]) get a mix-shift data point, not a volume one.

## Summary

The call's core argument is that conventional DRAM scaling is running into a physics-and-cost wall. Several different structural escapes are being developed in parallel, and each has its own bottleneck. **Expert:** DRAM has scaled by making capacitors taller within an ever-smaller cell footprint. As area shrinks, keeping enough capacitance and controlling leakage become *simultaneous* problems that "do not automatically disappear by moving to the next node." Vertical-gate (VG) 4F² structures, which he understands both Samsung and SK hynix are considering, may extend the 1T1C approach for "one or two nodes" rather than many generations (he flags that he does not work on VG directly). After that, density gains need a structural change. 3D DRAM is the NAND-style answer: lay the cell horizontally and stack it in many layers. He cites a report from last year that put mass production around 2033, calls that date unconfirmed, and says efforts are under way to pull it in. On his telling, 3D DRAM is not a spare-resources moonshot but a required successor if the existing structure stops scaling.

The second escape, which he now thinks may matter "just as much as scaling to the next node," is **cell/peripheral separation**. He calls it 2D POC (Peri on Cell). Cells go on one wafer and peripheral circuits (decoders, sense amplifiers, I/O buffers) go on another, and the two wafers are bonded, as NAND already does. That frees cell area for density, keeps proven cell technology, and lets the peripheral circuits pick up advanced-logic techniques that memory has not fully adopted. **Damnang** adds imec background: in the conventional flow, peripheral circuits built first must survive later cell-formation anneals of roughly 550–600°C for several hours, which is why a standard logic process cannot simply be dropped in. A separate wafer relaxes that thermal constraint at the cost of extra fabrication and bonding steps. **Expert:** wafer-to-wafer bonding is *relatively less difficult* than HBM die stacking, because it has a deep existing base in Sony image sensors and in memory makers' own NAND. He also sees a strong chance of separation being used inside HBM, because HBM's core dies are conventional DRAM. By contrast, putting TSVs through an already-3D-stacked cell array and then stacking those again "requires more thought." His personal view is that separation "could become more important next year than 1d itself."

The third thread is **who is ahead**, and the answer is deliberately split. **Expert:** in his personal view, SK hynix was late to separation because it leaned on continued shrink toward 1d and beyond, while Samsung (which has foundry and logic know-how to draw on), Micron and CXMT moved earlier. On HBM hybrid bonding he says SK hynix "is still facing technical difficulties" and that HB samples "have not yet been produced." He notes reports that Samsung had already sampled customers, and says people inside are watching that with concern. **Damnang** reads this as a sample-development gap at the time of the interview. Damnang understood Samsung to have HBM4/HBM4E hybrid-bonded samples, but warns explicitly against reading it as a yield or qualification lead, because the conversation also included reservations about Samsung's sample performance. Against that, the expert credits SK hynix's cross-team data sharing and persistent customer support for its HBM lead. Examples include quality engineers kept at a customer (NVIDIA is the reference customer in the exchange) on two-week rotations until a problem is fixed, and design circuits that validate 8-high stacks in groups of four layers, so a stack with one bad group can be sold as a 4-high product instead of being scrapped.

The last thread is **strategic repositioning**. **Expert:** this year's internal future forum focused less on node roadmaps and more on SK hynix's role inside AI architectures, including proposing new memory tiers such as HBF between DRAM and NAND. Hiring now includes a posting for hundreds of entry-level design roles, the design organization is short on space, and there is a push to globalize (English-first email, international interns, US recruiting). Someone on the design side told him the base-die team had asked for an evaluation of Intel's process for the HBM base die. He stresses this is feasibility work, not a decision, because moving a TSMC-developed design means a new PDK and substantial redesign. On Solidigm, he worries that its floating-gate NAND (inherited from Intel) differs from SK hynix's charge-trap (CTF) NAND, so expanding production needs a dedicated development team to keep the technology moving, not just more fab capacity. **Damnang's closing frame:** evaluate a memory company technology by technology. Ask which structures it chooses, whether the methods to *evaluate* those structures are ready, and where the cost and performance gains over existing processes actually come from.

## Framework / Mental Model

**Damnang's "technology-by-technology" evaluation lens** (stated in the closing and applied section by section). It has four components:

1. **Structural choice:** which escape route a company backs (VG 4F² extension, 3D DRAM, cell/peripheral separation) and *how* it builds it. Even under one label, the three majors differ in patterning and hardmask build-up (Samsung vs SK hynix), and Micron reportedly intends to skip VG and go straight to 3D DRAM.
2. **Evaluation-method readiness:** whether metrology can tell *which internal layer* failed quickly enough to close the learning loop. Fabrication and validation sit in the same development cycle, so a slow measurement method is a development-speed limit even when the structure can be built.
3. **Cost and performance locus:** where the benefit comes from (cell density vs peripheral-circuit performance vs avoided High-NA/etch capex), measured against added bonding and process steps.
4. **Packaging continuity:** whether the cell-level innovation carries into HBM (TSVs, stacking) or forces a separate package path.

**Milestone ladder (Damnang):** patent activity → implementing the structure → extending the stack height → competitive mass production. These are separate milestones and should not be collapsed into one "lead." Applying the ladder: Chinese patent intensity (YMTC/CXMT) sits on rung one; Samsung's HB samples sit on rung two for that process; SK hynix's mass-production HBM lead sits on rung four for *conventional* TSV/MR-MUF stacking only. **[VB read]** This is a useful lens to re-apply to any "X is ahead in HBM4E/HBM5" headline: ask which rung and which technology.

**Three kinds of "stacking" that must not be conflated (Damnang terminology box):** (a) 3D DRAM, where the cell array itself is built in layers; (b) 3D stacked DRAM / HBM, where whole memory and logic dies are stacked; (c) cell/peripheral separation, where a cell wafer and a peripheral wafer are bonded wafer-to-wafer. Each draws on a different equipment and know-how base.

## Evidence

**Roadmap and structure claims**

| Claim | Attribution | Qualifier |
|---|---|---|
| 3D DRAM mass production cited for ~2033 | Expert, citing a prior-year report [1×: Damnang call] | "Not an officially confirmed production schedule"; acceleration efforts exist |
| VG 4F² usable for ~1–2 nodes | Expert, relaying assessments he has heard [1×: Damnang call] | He does not work on VG directly |
| Samsung and SK hynix both considering VG 4F² | Expert [1×: Damnang call] | "My understanding" |
| Micron to go directly to 3D DRAM, skipping VG | Expert, via equipment suppliers [1×: Damnang call] | Secondhand; method unknown |
| Samsung vs SK hynix use different hardmask build-up approaches | Expert [1×: Damnang call] | Details withheld |
| YMTC and CXMT filing actively on 3D memory patents | Expert, from internal patent analysis [1×: Damnang call] | Not a statement on proximity to mass production |
| China's NAND bonding (Xtacking) experience may carry into 3D DRAM | Expert, personal interpretation [1×: Damnang call] | Inference |
| Peripheral circuits exposed to ~550–600°C for several hours in conventional flow | Damnang supplement citing imec [web: imec] | General background, not a specific company's process |
| TEM cross-sectioning is the main way to inspect internal layers in current dev work | Expert [1×: Damnang call] | Adds specimen prep time and evaluation wafer count |
| NIST researching electron tomography for 3D semiconductor structures | Damnang supplement [web: nist.gov] | Not evidence SK hynix uses it |

**Competitive position (as of the 2026-09-19 interview)**

| Item | SK hynix | Samsung | Micron | CXMT | Attribution |
|---|---|---|---|---|---|
| Cell/peripheral separation (POC) | Late, in expert's personal view; resources now being added | Actively pursuing; can draw on foundry/logic | Actively pursuing | Actively pursuing | Expert [1×: Damnang call] |
| HBM hybrid-bonding samples | Not yet produced; "technical difficulties" | Reportedly sampled to customers; Damnang understood HBM4/HBM4E HB samples existed | — | — | Expert + Damnang [1×: Damnang call] |
| 3D DRAM path | Own approach, acceleration efforts | Different hardmask approach | Straight to 3D, skip VG | Heavy patent filing | Expert [1×: Damnang call] |
| Quality caveat | — | Reservations voiced about HB sample performance | — | — | Damnang [1×: Damnang call] |

**Operational and strategic data points (SK hynix)**

| Item | Detail | Attribution |
|---|---|---|
| Customer support model | Quality engineers on two-week rotations at the customer site until resolved | Expert, an example he heard [1×: Damnang call] |
| 8-high salvage | Circuits validate groups of 4 layers, so a stack with one bad group can be sold as 4-high | Expert, from the design side [1×: Damnang call]; unknown if peers do this |
| Design hiring | Posting for hundreds of entry-level design roles; design org short of space | Expert [1×: Damnang call] |
| Intel base die | Evaluation requested by the base-die team; feasibility only, no decision | Expert, secondhand from the design side [1×: Damnang call] |
| Future forum focus | AI architecture role, new tiers (HBF between DRAM and NAND) | Expert [1×: Damnang call] |
| Node-transition stance | More emphasis on maximizing the existing base given costly etch/EUV tools; High-NA cost questioned vs separation | Expert [1×: Damnang call] |
| Solidigm | Floating gate (ex-Intel) vs SK hynix CTF; capacity expansion needs a dedicated dev team | Expert [1×: Damnang call] |

**[VB read] Equipment exposure map** (vault inference from the mechanisms above; the expert names only KLA)

| Mechanism | Who it points to | Direction / confidence |
|---|---|---|
| Lateral chemical etch and film formation inside the 3D stack, "within the cleaning area" | Wet-clean / selective-etch vendors (Lam selective etch and clean, AMAT selective removal, TEL, SCREEN, SEMES); conformal ALD for lateral films ([[Theses/ASMI - ASM International]], [[Theses/036930 - Jusung Engineering]]) | Positive mix for clean/selective etch; medium-low confidence, timing 2030s [est.] |
| Metrology of internal 3D layers | [[Theses/KLA - KLA Corporation]] (named; expert says capability is not yet established), [[Theses/ONTO - Onto Innovation]], [[Theses/CAMT - Camtek]]; TEM/FIB vendors near term | "Growing need and opportunity for new metrology equipment" (Expert); vendor fit unproven [est.] |
| Wafer-to-wafer bonding for POC | W2W bonders (EV Group, TEL), plus thinning and grinding ([[Theses/6146 - DISCO]]); AMAT via its hybrid-bonding work | Positive if POC lands, possibly as early as next year in the expert's framing [est.] |
| HBM die-to-wafer hybrid bonding | [[Theses/BESI - BE Semiconductor Industries]] and peers; Samsung ahead at sample stage | Supports HB timeline at Samsung; SK hynix HB delay may extend TC/MR-MUF incumbency [est.] |
| Partial-good HBM binning (4-of-8 salvage) | Test insertion intensity: [[Theses/6857 - Advantest]], [[Theses/AEHR - Aehr Test Systems]] | Small positive for layer-group test; low confidence [est.] |
| Cost scrutiny of High-NA shrink in DRAM | Litho-led DRAM WFE | Mild negative for litho intensity per node; WFE dollars shift mix rather than vanish [est.] |

## Contradiction Check

**[[Theses/000660 - SK Hynix]]: challenges the technology-leadership-transfer assumption.** The thesis rests on SK hynix's HBM leadership with NVIDIA. The call *supports* the execution part of that, through concrete customer-support behavior, cross-team data sharing and a layer-group salvage scheme that improves effective HBM yield economics. It *challenges* any Non-consensus Insight or Conviction Trigger that treats the lead as automatically extending to (a) hybrid-bonded HBM4E/HBM5, where an insider says samples had not yet been produced while Samsung's reportedly had, and (b) next-gen DRAM structure, where the same insider calls the company late on cell/peripheral separation. Qualifiers matter here. It is one engineer's personal view, the HB comment is secondhand ("from what I have heard"), the comparison dates from 19 Sep 2026, and Damnang explicitly declines to read it as a yield or qualification gap. **Net for /sync:** log as a dated risk item for the falsifier "SK hynix loses HBM share at the hybrid-bonding transition." It is not evidence of share loss today. Recommend an Outstanding Q: *When does SK hynix ship its first hybrid-bonded HBM sample, and does MR-MUF stretch far enough (stack height, JEDEC thickness) to make the gap irrelevant for HBM4E?*

**[[Theses/MU - Micron Technology]]: new strategic-path data point.** Micron reportedly skipping VG for direct 3D DRAM, and actively pursuing separation, is a non-consensus read on Micron's roadmap optionality. It is a single secondhand source via suppliers, so it is an open question, not a thesis input.

**Memory WFE ([[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]]): mixed, with mix shift rather than volume.** The 2026-10-07 Insight Surface framing ("TSMC capex raise is price not wafers") gets a memory analogue. The expert describes SK hynix weighing node transitions against costly etch and EUV tools and "making the most of the existing base." That is a mild headwind to any thesis assumption that each DRAM node step brings rising capital intensity. Against it, the new structures add *new* process steps: W2W bonding, lateral chemical etch and deposition in the clean category, and internal 3D metrology. For KLA specifically, the expert says the internal-structure metrology methods "are not yet" broadly available. That is an opportunity, but also a warning that the 3D DRAM learning loop is currently bottlenecked on destructive TEM, which favors failure-analysis tools over inline inspection near term. None of this contradicts current-cycle memory capex strength. It bears on the composition of 2028+ DRAM WFE.

**[[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]: adjacent support.** The expert's argument that W2W bonding is the *easier* bonding problem because NAND has already industrialized it (the expert cites NAND bonding and YMTC Xtacking; [VB read] Kioxia/SanDisk CBA is the same precedent) validates the bonded-NAND capability as transferable know-how. SK hynix's internal push for an HBF tier between DRAM and NAND keeps the HBF demand vector alive for SanDisk. Damnang's own counterpoint is the open question for that thesis: would customers change OS or system behavior to accommodate a new tier, even for read-heavy, predictable-access workloads? That is the adoption falsifier.

**[[Theses/TSM - Taiwan Semiconductor]] / [[Theses/INTC - Intel]]: low-signal.** An Intel base-die *evaluation* is real but early. The PDK-switch cost the expert describes argues against a near-term shift away from TSMC for HBM4/4E base dies.

**DRAM ETF sleeve (no thesis):** no contradiction. A structural-diversity read (more escape routes, China patent positioning on 3D) is neutral-to-slightly-negative for long-run oligopoly concentration, but irrelevant to the current pricing cycle.

**Honest overall read:** this is primarily a *qualifier* source for 000660 (it complicates the "lead transfers" narrative) and a *mix* source for semicap. It does not challenge near-term memory pricing or HBM demand, and nothing here warrants a conviction or status change.

## Source Excerpts

- **Expert:** "Being able to scale a technology and producing it at a viable unit cost are different things."
- **Expert:** "My personal view is that separating cells and peripheral circuits could become more important next year than 1d itself."
- **Expert:** "From what I have heard, SK hynix is still facing technical difficulties in developing hybrid bonding for HBM. My understanding is that samples using hybrid bonding have not yet been produced."
- **Expert:** "Having a process that can build the structure does not mean we also have a way to validate it quickly."
- **Expert:** "An established company such as KLA could address it, but we should distinguish conventional inspection from metrology of these internal structures."
- **Damnang:** "SK hynix's lead in existing HBM does not, by itself, establish the same lead in hybrid bonding."
- **Damnang:** "Patent activity, implementing a structure, extending the stack, and achieving competitive mass production should not be treated as a single milestone."
