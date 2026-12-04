---
date: 2026-11-07
tags: [research, memory-semiconductors, 000660, NVDA, DRAM]
sector: memory-semiconductors
ticker: 000660
propagated_to: [000660, NVDA, TSM]
source: 'https://hwbusters.com/news/tsmc-3d-dram-plans-reportedly-drafted-at-nvidias-request-as-the-memory-crunch-drags-on'
source_type: news
---

<!-- vault_filename: 2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news.md -->

# TSMC 3D DRAM Plans Reportedly Drafted at Nvidia Request as Memory Crunch Drags On

## Thesis Delta

Consensus prices the AI memory shortage as a multi-year oligopoly rent for Samsung, SK hynix and Micron — shortage into 2028, HBM allocation as the binding scarce asset, and foundries (TSMC) as packaging partners rather than DRAM competitors. This Hardware Busters write-up of a Friday The Information report (picked up by Reuters and Bloomberg; neither company commenting) implies a different long-dated path: **Nvidia is asking its foundry to become a fourth advanced-DRAM source via 3D DRAM**, with TSMC advanced-packaging VP Hsu Kuo-chin leading planning and greenfield-or-convert capacity routes on the table. For [[Theses/000660 - SK Hynix]] (High sleeve / DRAM ETF) that is a **competitive-structure threat, not a near-term volume print** — plans being drafted, zero timeline/capacity/process disclosed — but it also extends Nvidia's custom-memory verticalization (October custom-HBM base-die-at-TSMC colour → DRAM itself). Conviction and status unchanged; flag for `$sync` Log only.

## Summary

Hardware Busters (crmaris, 6 November 2026) summarises a The Information report that TSMC has **begun drafting plans** to manufacture 3D DRAM, and that the idea came from Nvidia, described as TSMC's largest customer [web: hwbusters.com citing The Information]. Reuters and Bloomberg both picked the story up; at the time of writing, neither TSMC nor Nvidia had commented [web: hwbusters.com]. The piece is explicit that this is **not an announcement**: no timeline, no capacity figure, no process node, and no confirmation from either company — the analytical bar is "plans being drafted," not committed wafers.

What is specific is organisational and option-set. The effort is reportedly led by **Hsu Kuo-chin**, a TSMC vice president who currently runs advanced packaging — the group behind CoWoS and panel-level CoPoS [web: hwbusters.com]. Capacity routes under consideration are (1) building new fabs from scratch, or (2) **buying an existing plant and converting it to DRAM**. The convert path is framed as the more time-relevant option because a greenfield fab takes years to build and qualify and "nobody short of memory is in a mood to wait that long" [web: hwbusters.com]. That framing is strategically important for 000660 readers: even a convert would still face DRAM-specific yield learning (cell capacitors, refresh behaviour, cost-per-bit economics) that "cannot be bought along with a converted fab," and the incumbents hold decades of that learning [web: hwbusters.com].

The technical distinction matters for not over-reading HBM adjacency. Conventional planar DRAM is hitting capacitor-scaling limits; **3D DRAM stacks cells vertically on a single die** — the NAND-style vertical-cell trick — which is **different from HBM**, which stacks finished DRAM dies and connects them with TSVs [web: hwbusters.com]. Micron last month dropped its 4F² DRAM cell after roughly 20 years of research and pointed its roadmap at 3D instead, so the architecture bet is already industry-visible among incumbents [web: hwbusters.com]. Timing colour: AI data centers are consuming memory faster than Samsung / SK hynix / Micron can add wafers; knock-on reaches PC builders via DDR5 and GDDR pricing; Micron has said it expects the shortage to last **into 2028**, and Team Group this week warned it sees no relief before then either [web: hwbusters.com]. A fourth advanced-DRAM source run by the company that already builds Nvidia's GPUs "would shift that picture considerably" — but only if and when commitment, process, and yield catch up.

Continuity with Nvidia's memory verticalization is the second hinge. In October Nvidia reportedly wanted the **base die of its custom HBM built at TSMC**, which had already pulled the foundry deeper into the memory stack; making the DRAM itself is framed as "the next, much larger step," and would put TSMC in **direct competition with three companies that are also its packaging partners** [web: hwbusters.com]. Even if TSMC commits, first wafers would "almost certainly go to AI accelerators" — Nvidia's preferred sink — so consumer DDR5 kit pricing this winter is unchanged [web: hwbusters.com]. The strategic signal the piece lands on: Nvidia "apparently no longer wants to wait for the memory makers to catch up, and is asking its foundry to become one."

**What is new vs prior vault colour.** Named Hsu Kuo-chin / advanced-packaging ownership of the draft; greenfield-vs-convert capacity fork; explicit 3D-DRAM-≠-HBM distinction; Micron 4F² drop → 3D roadmap colour; Micron/Team Group shortage-into-2028 colour; October custom-HBM base-die-at-TSMC as precursor step; and the hard "plans drafted / no timeline / no capacity / no confirmation" caveat. Does **not** disclose volume, node, customer offtake contracts, or any SK hynix / Samsung / Micron response.

## Evidence

### Report mechanics and scope

| Item | Fact | Tag |
|------|------|-----|
| Primary claim | TSMC has begun **drafting plans** to manufacture 3D DRAM | [web: hwbusters.com citing The Information] |
| Request origin | Idea said to come from **Nvidia** (TSMC's largest customer) | [web: hwbusters.com citing The Information] |
| Amplifiers | Reuters and Bloomberg picked up the story | [web: hwbusters.com] |
| Company confirmation | Neither TSMC nor Nvidia had commented at writing | [web: hwbusters.com] |
| Report date (HWBusters) | 6 November 2026 (Friday Information report) | [web: hwbusters.com] |
| Commitment status | **Plans being drafted — not an announcement** | [web: hwbusters.com] |
| Timeline / capacity / node | **None disclosed** | [web: hwbusters.com] |

### Organisational lead and capacity options

| Item | Fact | Tag |
|------|------|-----|
| Effort lead | Hsu Kuo-chin, TSMC VP, currently runs advanced packaging | [web: hwbusters.com] |
| Packaging franchise under Hsu | CoWoS and panel-level CoPoS | [web: hwbusters.com] |
| Capacity route A | Build new fabs from scratch (greenfield; years to build/qualify) | [web: hwbusters.com] |
| Capacity route B | Buy an existing plant and convert it to DRAM | [web: hwbusters.com] |
| Why convert matters | Market "short of memory" unwilling to wait greenfield cycle | [web: hwbusters.com] |
| Yield caveat | DRAM cell / refresh / cost-per-bit learning "cannot be bought along with a converted fab"; incumbents have decades of yield learning | [web: hwbusters.com] |

### 3D DRAM vs HBM and incumbent roadmap colour

| Item | Fact | Tag |
|------|------|-----|
| 3D DRAM definition | Stack memory cells vertically on a **single die** (NAND-style vertical cell) | [web: hwbusters.com] |
| HBM contrast | Stacks **finished DRAM dies**, wired with TSVs — different architecture | [web: hwbusters.com] |
| Planar DRAM limit | Capacitor at heart of each cell "getting very hard to scale any further" | [web: hwbusters.com] |
| Micron roadmap signal | Dropped 4F² DRAM cell after ~20 years research; pointed roadmap at 3D | [web: hwbusters.com] |
| Shortage colour (Micron) | Expects shortage to last **into 2028** | [web: hwbusters.com] |
| Shortage colour (Team Group) | Sees no relief before then either (this week) | [web: hwbusters.com] |
| Demand colour | AI DCs consuming memory faster than Samsung / SK hynix / Micron wafer adds; knock-on to DDR5 / GDDR pricing | [web: hwbusters.com] |

### Nvidia custom-memory verticalization path

| Step | Claim | Tag |
|------|-------|-----|
| October precursor | Nvidia reportedly wanted custom-HBM **base die built at TSMC** | [web: hwbusters.com] |
| This report | Making the **DRAM itself** = next, much larger step | [web: hwbusters.com] |
| Competitive irony | Would put TSMC in direct competition with Samsung / SK hynix / Micron — also its packaging partners | [web: hwbusters.com] |
| First-wafer sink (if committed) | Almost certainly AI accelerators (Nvidia-preferred) | [web: hwbusters.com] |
| Near-term consumer read | 64 GB DDR5 kit pricing this winter **unchanged** | [web: hwbusters.com] |
| Strategic signal (article) | Nvidia "no longer wants to wait for the memory makers to catch up" and is asking its foundry to become one | [web: hwbusters.com] |

### Book / sleeve incidence (synthesis, not article numbers)

| Layer | Read | Tag |
|-------|------|-----|
| [[Theses/000660 - SK Hynix]] High sleeve | Long-dated **competitive-structure** threat if foundry enters 3D DRAM at Nvidia request; **not** a 2026–27 volume falsifier given zero timeline/capacity | [est. from report scope] |
| DRAM ETF / memory oligopoly | Fourth advanced-DRAM source would dilute scarcity rent **if and when** yield/cost catch up; near-term shortage colour (into 2028) still intact in this piece | [web: hwbusters.com] + [est.] |
| [[Theses/NVDA - Nvidia]] | Extends custom-memory path (base die → DRAM); customer-side supply insurance, not a Nvidia P&L line | [web: hwbusters.com] |
| TSMC packaging partners | Samsung / SK hynix / Micron remain CoWoS/HBM packaging counterparties even while becoming DRAM rivals — partnership tension, not instant divorce | [web: hwbusters.com] |

Vault links: [[Theses/000660 - SK Hynix]], [[Theses/NVDA - Nvidia]], [[Theses/TSM - Taiwan Semiconductor]], [[Sectors/Memory Semiconductors]], [[Sectors/Foundry & Advanced Packaging]].

## Contradiction Check

**[[Theses/000660 - SK Hynix]] — High-conviction AI-HBM / DRAM scarcity thesis and the oligopoly-rent assumption.** **Challenges the long-dated competitive-structure half, not the near-term shortage half.** The piece's own Micron/Team Group colour (shortage into 2028; no near-term DDR5 relief) **supports** the scarcity/pricing sleeve through the medium term. What it challenges is treating the three-player advanced-DRAM set as a durable closed club once Nvidia has asked TSMC to draft 3D DRAM plans: a foundry-led fourth source with Nvidia offtake preference would, if realised, compress the scarcity rent and reprice HBM/DRAM competitive intensity. **Honest qualifier the article itself supplies:** this is drafting, not commitment — no timeline, capacity, process, or confirmation — so it does **not** fire a near-term HIGH/LOW/CLOSE on volume, ASP, or HBM share. It is a **Log-worthy structural overhang**, not a conviction change.

**DRAM ETF / memory-sector framing.** Same split: near-term shortage narrative intact; long-dated "who gets to make the bits" narrative opened. Convert-vs-greenfield optionality and DRAM yield-learning caveat cut both ways — convert shortens calendar risk relative to greenfield, but does not buy incumbent yield curves. Micron's own 4F² drop → 3D roadmap means incumbents are already racing the same architecture; TSMC entry would add a foundry-scale competitor with Nvidia pull-through, not invent 3D DRAM as a category.

**[[Theses/NVDA - Nvidia]] — custom silicon / supply-chain control.** **Supports** the verticalization read: October custom-HBM base-die-at-TSMC colour → DRAM-itself ask is a coherent escalation of "don't wait for memory makers." Does **not** change Nvidia near-term P&L (no offtake dollars, no capacity reservation disclosed). Relevant to Outstanding Questions around memory bottleneck as a constraint on GPU attach and to the broader customer-financed capacity pattern (adjacent to CoWoS/partner-capacity colour elsewhere in this week's brief). Flag-only for NVDA Log; primary book incidence remains 000660 / DRAM sleeve.

**[[Theses/TSM - Taiwan Semiconductor]] adjacency (if held/watched).** Would be a new product-line optionality story (DRAM foundry) sitting on top of the packaging franchise Hsu already runs — but same "plans only" caveat applies; packaging-partner conflict with memory customers is the open organisational risk the article names.

**Honest read / what would change it.** Secondary HWBusters piece on a The Information leak; highest-value facts are (1) Nvidia-originated ask, (2) Hsu/advanced-packaging ownership, (3) greenfield-vs-convert fork, (4) explicit no-timeline/no-capacity/no-confirmation, (5) 3D≠HBM distinction, (6) October base-die precursor. Motive (Nvidia impatience with memory makers) is inferred. Action for `$sync`: Log on 000660 (long-dated foundry 3D-DRAM competitive overhang; scarcity into 2028 still supported), Log on NVDA (custom-memory verticalization step), optional TSM Log if thesis exists; sector Recent Research on memory competitive structure; **no conviction or status change**.

## Source Excerpts

> "TSMC has started sketching out plans to make 3D DRAM, according to The Information, and the push is said to come from NVIDIA. If it goes ahead, the world's biggest foundry would be taking on Samsung, SK hynix and Micron on their home turf."

> "Citing people familiar with the plans, the outlet says the Taiwanese foundry has begun drafting plans to manufacture 3D DRAM, and that the idea came from NVIDIA, its largest customer. Reuters and Bloomberg both picked up the story; neither TSMC nor NVIDIA had commented at the time of writing."

> "The effort is reportedly led by Hsu Kuo-chin, a TSMC vice president who currently runs advanced packaging, the group behind CoWoS and the panel-level CoPoS. TSMC is said to be weighing two routes to capacity: building new fabs from scratch, or buying an existing plant and converting it to DRAM."

> "3D DRAM borrows the trick that rescued NAND flash a decade ago: stack the cells vertically on a single die instead of packing them tighter side by side. That is a different thing from HBM, which stacks finished DRAM dies on top of one another and wires them together with through-silicon vias."

> "Micron made its own bet clear last month when it dropped its 4F² DRAM cell after roughly 20 years of research and pointed its roadmap at 3D instead. … Micron has said it expects the shortage to last into 2028, and Team Group warned this week that it sees no relief before then either."

> "In October NVIDIA reportedly wanted the base die of its custom HBM built at TSMC, which had already pulled the foundry deeper into the memory stack. Making the DRAM itself is the next, much larger step, and it would put TSMC in direct competition with three companies that are also its packaging partners."

> "This is a report about plans being drafted, not an announcement. There is no timeline, no capacity figure, no process node and no confirmation from either company. … the incumbents have decades of yield learning that cannot be bought along with a converted fab."

> "Even if TSMC does commit, the first wafers would almost certainly go to AI accelerators, which is exactly where NVIDIA wants them. … NVIDIA apparently no longer wants to wait for the memory makers to catch up, and is asking its foundry to become one."
