---
date: 2026-09-08
tags: [research, DRAM HBM, 000660, NVDA, AVGO]
sector: DRAM HBM
ticker: 000660
source: 'https://zdnet.co.kr/view/?no=20260907110055'
propagated_to: [000660, NVDA, AVGO]
source_type: news
---

# 2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies

## Thesis Delta
Consensus still prices Samsung HBM4 as a *shipped-but-small* H2 catch-up story — Q2 Counterpoint revenue share already at 33% is treated as ASP/mix ahead of bit share, and sell-side / vault Key Metrics still carry SK hynix mid-50s share as the durable 2026 base. The ZDNet Korea capacity print (7 September 2026; free Spanish Wccftech mirror used for retention floor: https://masterbitzreviewhn.com/post/informe-las-l%C3%ADneas-de-4-nm-de-samsung-funcionan-a-pleno-rendimiento-ya-que-los-chips-hbm4-absorben) moves the argument from *share-of-revenue* to *share-of-logic-wafers*: SF4 is at full load, **50–60%** of ~**30k wpm** 4nm (~**15k wpm**) is locked to HBM4 base dies through H2, Q3 HBM4 revenue is guided **>3× Q2**, and H2 HBM4 is guided to **>60%** of Samsung HBM sales. That is concrete foundry-mix evidence that Samsung's captive SF4 base-die path is absorbing logic capacity at scale while SK hynix continues to outsource base dies to TSMC — the NVHBM / custom-base-die axis the vault has been tracking, not just another revenue-share datapoint. It does **not** name a Rubin SKU split or bit-share ladder, so it does not fire → LOW on its own. No conviction or status change.

## Summary
ZDNet Korea reports that Samsung Electronics Foundry has pushed HBM4 base-die wafer starts past half of its 4nm (SF4) capacity as a preemptive build for second-half supply into Nvidia, Broadcom, and AMD. Industry sources say SF4 is already in a full-production regime; of that load, HBM4 base dies account for a **50–60%** share that management intends to hold through H2. Capacity context is hard: Pyeongtaek P2/P3 foundry lines S5/S6 run 4–7nm-class processes, of which 4nm is estimated at ~**30,000 wafers per month**, implying ~**15,000 wpm** directed at HBM4 base dies. Samsung began industry-first HBM4 mass-production shipments in February for Vera Rubin-class accelerators; H1 volumes were still initial-ramp small, with the earnest volume step planned from Q3 once the mid-year wafer-start surge converts.

The same piece restates Samsung's Q2 earnings-call guidance that anchors the commercial claim: **Q3 HBM4 revenue >3× Q2**, and on an H2 basis HBM4 revenue will **comfortably exceed 60%** of Samsung's total HBM revenue. That guidance converts the wafer-mix print into a P&L mix print — HBM4 is not a niche SKU inside Samsung's HBM book; it is the majority of H2 HBM sales if the call lands. The base die itself is the logic floor under the DRAM stack that moves data between memory and the system SoC; each HBM generation raises its importance, which is why Samsung is advancing the die through captive System LSI + Foundry rather than farming it out, and why HBM4 uses a competitor-ahead 4nm logic node instead of a DRAM process.

The free Spanish Wccftech-sourced mirror (MasterBitz / Wccftech) restates the same ZDNet figures and adds the competitive architecture the primary piece only implies: HBM DRAM core dies stay on custom memory nodes, but the base die runs on logic-foundry tech; Samsung can design both DRAM and base die in-house; **SK hynix outsources base-die production to TSMC**; Micron is believed to use a custom process. That captive-vs-outsourced split is the load-bearing contrast for [[Theses/000660 - SK Hynix]] and for Nvidia/Broadcom custom-base-die demand (NVHBM / ASIC customers asking for memory controllers and PHYs on the base die). The mirror also recalls the August ZDNet thread that Samsung is weighing **2nm** HBM base dies on a repurposed Giheung line, potentially reserved for Nvidia — a roadmap extension, not a change to the current SF4 50–60% allocation.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| SF4 load status | Full-production regime | [web: zdnet.co.kr] |
| HBM4 base-die share of SF4 | 50–60% (maintained through H2) | [web: zdnet.co.kr] / [web: masterbitzreviewhn.com] |
| SF4 total capacity (est.) | ~30,000 wpm | [web: zdnet.co.kr] |
| HBM4 base-die wafer starts (implied) | ~15,000 wpm | [web: zdnet.co.kr] / [web: masterbitzreviewhn.com] |
| Fab / lines | Pyeongtaek P2 & P3; foundry S5, S6; 4–7nm class | [web: zdnet.co.kr] |
| Process node for HBM4 base die | Samsung Foundry SF4 (4nm) | [web: zdnet.co.kr] |
| Named HBM4 customers / sockets | Nvidia (Vera Rubin), Broadcom, AMD | [web: zdnet.co.kr] |
| Samsung HBM4 MP start | February 2026 (industry first); H1 volumes small | [web: zdnet.co.kr] |
| Volume ramp timing | Earnest expansion from Q3; wafer starts raised from mid-year | [web: zdnet.co.kr] |
| Q3 HBM4 revenue guidance | >3× Q2 (Samsung Q2 earnings call) | [web: zdnet.co.kr] |
| H2 HBM4 mix of Samsung HBM sales | >60% (comfortably exceeds) | [web: zdnet.co.kr] |
| Base-die role | Logic floor under DRAM stack; I/O / system-memory bridge; rising importance by generation | [web: zdnet.co.kr] |
| Captive path | Samsung System LSI + Foundry design/manufacture base die | [web: zdnet.co.kr] / [web: masterbitzreviewhn.com] |
| Competitor base-die sourcing | SK hynix → TSMC; Micron believed custom | [web: masterbitzreviewhn.com] |
| DRAM vs base-die process split | DRAM cores on custom memory nodes; base die on logic foundry tech (from HBM3/HBM3E) | [web: masterbitzreviewhn.com] |
| Custom logic on base die (context) | ASIC customers requesting controllers / PHYs on base die to free compute-die area | [web: masterbitzreviewhn.com] (Wccftech framing) |
| Forward roadmap colour | Aug ZDNet: 2nm HBM base dies under study at Giheung; possible Nvidia reservation | [web: masterbitzreviewhn.com] |
| Source date | ZDNet Korea 7 Sep 2026 (KST); Spanish mirror same cycle | [web: zdnet.co.kr] |

## Contradiction Check
**Supports** [[Theses/000660 - SK Hynix]] Insight #1 (Incumbent Erosion / share defense) at medium-high weight on the *capacity* channel that sits beside the 4 Sep Counterpoint *revenue-share* print (Samsung 33% / SKH 50%). A sustained 50–60% SF4 allocation at ~15k wpm is the physical substrate for Samsung's guided Q3 >3× HBM4 revenue step and H2 HBM4 >60% of its HBM book — consistent with early-February MP and the Q2 $1B-in-four-months colour already filed. **Supports** the captive-vs-outsourced base-die axis: Samsung keeps SF4 inside the house while SK hynix leans on TSMC, which is exactly the NVHBM / custom-base-die competitive frame (Samsung can co-design DRAM + base die + foundry; SKH pays an external foundry tax and competes for TSMC advanced-node slots). **Does not fire** → LOW (Samsung >35% of first two Rubin shipping quarters) or → CLOSE: ZDNet names Vera Rubin as a destination socket and Broadcom/AMD as H2 demand, but gives **no** Nvidia procurement %, SKU split, or bit-share ladder — wafer mix ≠ Rubin allocation. **Does not** rewrite hybrid-bonding / HBM4E roadmap notes; this is SF4 HBM4 base-die loading, not bonding chemistry.

**Mechanism discipline vs prior notes.** File next to [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]] (revenue share) and the August 2nm-Giheung base-die thread: today's print is the *wafer* confirmation that the H2 HBM4 mix guidance is being backed with SF4 capacity, not a second Counterpoint share number. Do not merge SF4 50–60% into Samsung's overall foundry utilization or into commodity DRAM wafer reallocation — the piece is explicit that the 30k/15k figures are the **4nm** slice of P2/P3 S5/S6. For [[Theses/NVDA - Nvidia]] this is supplier-capacity colour on Vera Rubin HBM4 and on custom-base-die co-design (controllers/PHYs migrating onto the base die); for [[Theses/AVGO - Broadcom]] it is named H2 HBM4 demand alongside Nvidia/AMD, consistent with ASIC customers wanting logic-rich base dies. Confirm: Samsung Q3 disclosure that separates HBM4 revenue and any Nvidia/Broadcom allocation commentary; independent capacity audits (TrendForce / SemiAnalysis) that put SF4 HBM4 base-die starts near 15k wpm. Refute: SF4 mix walking back below ~40% into commodity/logic ASIC, or Q3 HBM4 revenue printing well under the >3× guide. No conviction or status change.

## Source Excerpts
> "Samsung Electronics' 4nm process is currently in a full-production regime, and of that, HBM4 base dies account for a 50–60% share… the high share will be maintained throughout the second half." [web: zdnet.co.kr]

> Capacity allocated to 4nm is estimated at around 30,000 wafers per month; HBM4 base-die wafer starts are observed at around the 15,000-wafers-per-month level (Pyeongtaek P2/P3, S5/S6). [web: zdnet.co.kr]

> "Third-quarter HBM4 revenue is expected to expand more than threefold versus the prior quarter" and "on a second-half basis, HBM4 revenue will comfortably exceed 60% of our total HBM revenue." — Samsung Q2 earnings call, restated by ZDNet. [web: zdnet.co.kr]

> Samsung began industry-first HBM4 mass-production shipments in February for Nvidia Vera Rubin and others; H1 supply remained initial-ramp small, with earnest Q3 expansion and mid-year wafer-start increases. Named H2 demand: Nvidia, Broadcom, AMD. [web: zdnet.co.kr]

> Unlike HBM DRAM modules on custom memory nodes, the base die is fabricated with logic-chip technologies; Samsung designs both DRAM and base die in-house, while SK hynix has outsourced base-die production to TSMC and Micron is believed to use a custom process. [web: masterbitzreviewhn.com] (Wccftech via Spanish free full-text; used for retention floor — frontmatter `source:` remains ZDNet Korea)

> August ZDNet colour restated in the mirror: Samsung considering 2nm HBM base dies on a repurposed Giheung line, potentially reserved for Nvidia. [web: masterbitzreviewhn.com]
