---
date: 2026-09-22
tags: [research, Neoclouds, power, data-centers, SPCX, NBIS, NVDA, news]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://trendforceinsights.substack.com/p/us-data-center-power-gap'
source_type: news
title: 'US Data Center Power Gap: Servers but Not the Power by 2028'
publication: TrendForce
propagated_to: [SPCX, NBIS, NVDA]

---

# US Data Center Power Gap: Servers but Not the Power by 2028

## Thesis Delta

Consensus still prices US AI infra as a **server-and-GPU scarcity story** — GPU lead times, CoWoS attach, and hyperscaler CapEx as the binding constraints — and treats grid interconnection as a soft permitting overhang that BTM generation and utility catch-up will absorb before it bites the book. TrendForce's 22 September 2026 analysis (shipment-implied demand vs grid-deliverable capacity) implies the opposite timing: AI servers already set the data-center power budget (33.4% of global DC power demand in 2026 → 53.7% by 2030), supply and demand begin diverging in 2026, and **the US turn comes in 2028**, when PJM-style load books (5GW → 29GW by 2030) cross a ~9–10GW deliverable baseline and equipment can arrive without matching megawatts. For the live book this is **capacity-colour risk for [[Theses/SPCX - SpaceX]] AI-campus / YE26 nameplate GW narratives** (power delivery as a second binding constraint beside CSA duration), **first-order operating colour for [[Theses/NBIS - Nebius]]** (neoclouds that must energize leased MW on schedule), and **demand-persistence colour for [[Theses/NVDA - Nvidia]]** (shipment-implied fleet power still compounds even if energization slips — delayed MW does not cancel purchased servers, it stacks idle or BTM-dependent capacity). No conviction or status change.

## Summary

TrendForce published on 22 September 2026 a Substack synthesis arguing that by 2028 US data centers could have the servers but not the grid power to run them. The piece is demand-side first: it does not start from announced campuses or utility filings. It starts from TrendForce server and AI-chip shipment estimates, assigns each system generation a power draw, accumulates the fleet in service, converts annual electricity into power capacity, then allocates the global total to the US, China, and RoW in proportion to public-agency regional demand forecasts. That methodology places a little over half of the 2030 global total in the US — **272.4GW** of shipment-implied demand — against only **100.7GW** that current US grid data indicate can be delivered, a distance exceeding **170GW** by 2030.

Near-term, the growth print is unambiguous. Global data-center power demand capacity is projected at **161.0GW in 2026** (+31.0% YoY) and **211.1GW in 2027** (+31.1% YoY), with AI servers as the largest driver. AI servers take roughly **33.4%** of total DC power demand in 2026, could exceed **40%** in 2027, and reach **53.7%** by 2030. In absolute terms AI-server power demand climbs from **53.8GW in 2026** to **127.1GW in 2028** and roughly **264GW in 2030**, close to a fivefold increase in four years against a **490.7GW** global total. General-purpose servers shrink as a share (to **25.6%** in 2027) even while absolute power demand still grows — just far behind AI. TrendForce notes that electrical and mechanical efficiency gains have cut facility overhead per unit of IT load, but simultaneous IT + non-IT growth is already pushing operators toward HVDC architectures for end-to-end distribution efficiency.

The structural claim is a **timing wedge**, not a blanket "no power forever" call. Before 2025, estimated DC power demand and grid-deliverable capacity closely tracked. Divergence begins in **2026** and widens greatly from **2028**. Globally by 2030, demand hits **490.7GW** while grid-deliverable capacity reaches only **222.6GW** (an upper bound that assumes non-US grids fully deliver DC demand) — a ~**268GW** headline gap. TrendForce itself qualifies that gap: (1) behind-the-meter / on-site generation is excluded from the grid-deliverable line, so the headline may overstate the true shortage; (2) interconnection and T&D delays create genuine shortages. In the US through 2028, a significant portion of planned demand is still expected to energize on schedule via grid connection, with BTM as an additive solution. After 2028, delivery delays are expected to become more frequent and to dominate the growing supply–demand gap.

Against Lawrence Berkeley National Laboratory's Reference Case (~**148GW** of 2030 interconnection capacity), TrendForce's US demand line sits well above. The >170GW US distance splits into two layers: an upper ~**124GW** where shipment-implied demand runs ahead of the LBNL forecast (not itself a grid shortfall — met by faster grid expansion, BTM, offshore deployment, or slippage in time), and a lower ~**49GW** (~**47GW** on the chart check) that TrendForce derives region-by-region from grid-operator and utility filings as demand the grid is not expected to deliver on schedule. By region, **PJM 19.5GW**, **ERCOT 11.2GW**, and **MISO 7.6GW** together are **78.3%** of that delay stack. PJM is the clearest cross: load growth on the books from **5GW in 2025 to 29GW in 2030** against a deliverable baseline of only **9–10GW**; the two lines cross in **2028**, so 2026–2027 delay volumes are still too small to rewrite near-term procurement, but post-2028 a scale mismatch (equipment deployed, power not yet available) becomes the risk.

The regulatory overlay is election-year acceleration, not a one-state quirk. Over the six months into the 22 Sep piece, US public sentiment toward data centers has plummeted; **36** gubernatorial races and **35** Senate seats are in play in the 2026 midterms; negative sentiment spans parties. Even Texas — historically the most DC-friendly state — saw Governor Abbott's **3 August** letter to ERCOT and agencies requesting an audit of every data center in the interconnection queue, after which ERCOT suspended the Batch Zero interconnection study covering roughly **250–300** projects for a multi-month review. Pennsylvania Governor Shapiro's **18 August** executive order removed all data centers from the state's fast-track permitting process and barred re-entry. Two supportive states tightening in the same month is TrendForce's tell that this is a widespread midterm phenomenon. Hyperscalers adapt fastest; deferral risk concentrates on projects still in permitting that have not broken ground. Rising regulatory uncertainty pushes operators toward BTM self-generation — itself constrained by generator and transformer lead times. What TrendForce says it will watch over the next six months: interconnection timelines across PJM / ERCOT / MISO, BTM adoption pace, and post-midterm state regulatory proposals ranging from symbolic to true deferral risk.

## Evidence

All quantitative claims below are single-sourced to TrendForce Insights, 22 September 2026 (`https://trendforceinsights.substack.com/p/us-data-center-power-gap`), unless a secondary lab/utility reference is named. Tags use `[1×: TrendForce]`.

### Global and AI-server power budget

| Item | Figure | Tag |
|---|---|---|
| Article date / pub | 22 Sep 2026; TrendForce Insights Substack | [1×: TrendForce] |
| Global DC power demand 2026 | 161.0GW (+31.0% YoY) | [1×: TrendForce] |
| Global DC power demand 2027 | 211.1GW (+31.1% YoY) | [1×: TrendForce] |
| AI share of DC power demand 2026 | ~33.4% | [1×: TrendForce] |
| AI share 2027 / 2030 | >40% / 53.7% | [1×: TrendForce] |
| AI-server power demand 2026 → 2028 → 2030 | 53.8GW → 127.1GW → ~264GW (~5× in 4 yrs) | [1×: TrendForce] |
| Global DC power demand 2030 | 490.7GW | [1×: TrendForce] |
| General-purpose server share 2027 | 25.6% (down from ~40% historically) | [1×: TrendForce] |
| Architecture response named | HVDC power architectures for end-to-end distribution efficiency | [1×: TrendForce] |

### Demand vs grid-deliverable gap

| Item | Figure | Tag |
|---|---|---|
| Tracking regime pre-2025 | Demand ≈ grid-deliverable | [1×: TrendForce] |
| Divergence onset | Begins 2026; widens greatly from 2028 | [1×: TrendForce] |
| Global demand vs grid-deliverable 2030 | 490.7GW vs 222.6GW → ~268GW gap | [1×: TrendForce] |
| Gap qualifier #1 | BTM / on-site generation excluded from grid-deliverable → headline may overstate shortage | [1×: TrendForce] |
| Gap qualifier #2 | Interconnection + T&D delays = genuine shortage layer | [1×: TrendForce] |
| US through 2028 | Significant share of planned demand still expected grid-connected on schedule; BTM additive | [1×: TrendForce] |
| US post-2028 | Delivery delays become more frequent; dominate growing gap | [1×: TrendForce] |
| US shipment-implied demand 2030 | 272.4GW (~half+ of global total) | [1×: TrendForce] |
| US grid-deliverable 2030 | 100.7GW | [1×: TrendForce] |
| US demand–delivery distance 2030 | >170GW | [1×: TrendForce] |
| Demand methodology | Shipments → gen power draw → fleet accumulation → annual MWh → capacity; then regional allocation | [1×: TrendForce] |
| LBNL Reference Case (DoE lab) | ~148GW 2030 interconnection capacity equivalent | [1×: TrendForce / LBNL via TrendForce] |
| Upper layer vs LBNL | ~124GW (shipment demand ahead of LBNL; not itself a grid shortfall) | [1×: TrendForce] |
| Lower layer (filings-based delay) | ~49GW (~47GW chart cross-check) | [1×: TrendForce] |

### Regional delay stack and 2028 cross

| Item | Figure | Tag |
|---|---|---|
| PJM delay share | 19.5GW | [1×: TrendForce] |
| ERCOT delay share | 11.2GW | [1×: TrendForce] |
| MISO delay share | 7.6GW | [1×: TrendForce] |
| PJM+ERCOT+MISO share of delay total | 78.3% | [1×: TrendForce] |
| PJM load on books 2025 → 2030 | 5GW → 29GW | [1×: TrendForce] |
| PJM deliverable baseline same window | 9–10GW | [1×: TrendForce] |
| PJM lines cross | 2028 (2026–27 delays too small to rewrite procurement) | [1×: TrendForce] |
| Root cause named | Aging grid; years-long T&D/substation buildout; interconnection-request volume > processing speed → rule pauses | [1×: TrendForce] |

### State regulation (H2 2026 midterm tape)

| Item | Figure | Tag |
|---|---|---|
| Midterm surface | 36 gubernatorial races; 35 Senate seats (2026) | [1×: TrendForce] |
| Sentiment claim | Public sentiment toward DCs plummeted over prior ~6 months; bipartisan negative | [1×: TrendForce] |
| Texas / Abbott letter | 3 Aug 2026; audit every DC in interconnection queue | [1×: TrendForce] |
| ERCOT Batch Zero suspension | ~250–300 projects; multi-month review | [1×: TrendForce] |
| Pennsylvania / Shapiro EO | 18 Aug 2026; DCs removed from fast-track; barred from re-entry | [1×: TrendForce] |
| Operator adaptation path | Rising BTM self-gen; constrained by generator + transformer lead times | [1×: TrendForce] |
| Watch list (next 6 months) | PJM/ERCOT/MISO interconnection timelines; BTM adoption; post-midterm state proposals | [1×: TrendForce] |
| Holdings transmission | SPCX (AI-campus GW / power delivery); NBIS (neocloud energization); NVDA (shipment-implied fleet still compounds) | [vault: Live Portfolio] |

## Contradiction Check

**Supports [[Theses/SPCX - SpaceX]] power-delivery / AI-campus colour; does not fire named Conviction Triggers.** The thesis already treats YE26 nameplate ≥2 GW and CSA duration/payback as operating falsifiers beside Connectivity residual. TrendForce does **not** print SpaceX campus MW, Texas TCEQ status, or lock-up flow; what it adds is a dated, region-resolved claim that US grid-connected AI load books and deliverable baselines **cross in 2028**, with PJM/ERCOT/MISO carrying ~78% of the filings-based delay stack and Texas Batch Zero (~250–300 projects) already paused as of August 2026. That is **consistent with** reading power delivery — not only GPU/CoWoS scarcity — as a binding constraint on AI-campus ROIC narratives, and with treating BTM self-gen lead times (generators, transformers) as a second clock. Trigger touch: **no-touch** on SPCX → HIGH (Connectivity ~60% margin + CSA duration + YE26 ≥2 GW), → LOW (YE26 <2 GW / CSA cascade), or → CLOSE — this note is macro power-colour substrate, not a named operating print. Conviction/status unchanged.

**First-order colour for [[Theses/NBIS - Nebius]]; supports the "MW contracted ≠ MW energized" risk.** Neocloud economics hinge on bringing leased or self-built capacity online on the customer clock. TrendForce's post-2028 scale-mismatch frame (servers shipped / power not yet available) and the Texas/Pennsylvania permitting tightenings are direct operating colour for any NBIS site still in interconnection or fast-track queues. Does **not** disclose NBIS MW backlog, offtaker mix, or Texas TCEQ specifics — treat as sector mechanism evidence, not a Nebius print. No NBIS conviction/status change.

**Demand-persistence colour for [[Theses/NVDA - Nvidia]]; soft challenge to "power kills GPU demand" bears.** Shipment-implied AI-server power (53.8 → 127.1 → ~264GW) is the demand line NVDA's customers are already buying into. Delayed energization does not automatically cancel those shipments; TrendForce's own method assumes a purchased server needs power wherever it lands. That **supports** NVDA demand durability through 2027 (near-term delay volumes "too small to alter procurement") and **challenges** a bear that treats 2026–27 grid headlines as an immediate GPU order cliff. It does **not** print GB200/Rubin attach, CoWoS, or ASP — power-capacity colour only. No NVDA conviction/status change.

**Challenges consensus that "the AI constraint is only chips."** The non-consensus edge is the **2028 timing wedge** plus the two-layer US gap read (124GW above LBNL vs ~49GW filings delay). Consensus that prices only GPU/HBM/packaging scarcity underweights interconnection rule pauses and midterm regulatory acceleration even in friendliest states. Falsifiers named by the source itself: faster grid expansion, BTM scale-up, or demand slippage that closes the >170GW US distance; LBNL and filings estimates revising toward each other; PJM/ERCOT/MISO deliverable baselines rising above the cross. Single-source throughout — all MW/GW figures tagged `[1×: TrendForce]` (LBNL ~148GW via TrendForce).

**Does not touch** PLTR, SNDK, 285A, MU, 000660, LRCX, AMAT, KLAC, MRVL, or AEHR beyond the shared AI-infra power channel. No conviction or status change on any live holding.

## Source Excerpts

> "In the US, grid-deliverable capacity is not moving at the same pace, and by 2030 the distance between what the supply chain implies and what the grid can deliver is projected to exceed 170GW. The turn comes in 2028." — TrendForce [1×]

> "AI servers account for approximately 33.4% of total data center power demand capacity in 2026. That share could exceed 40% in 2027 and more than half (53.7%) by 2030… AI server power demand capacity climbs from 53.8GW in 2026 to 127.1GW in 2028 and roughly 264GW in 2030." — TrendForce [1×]

> "Setting TrendForce's shipment-implied demand for the US, 272.4GW in 2030, against the 100.7GW that current grid data indicate can be delivered, the distance between the two will surpass 170GW by 2030." — TrendForce [1×]

> "By region, PJM accounts for 19.5GW, ERCOT for 11.2GW, and MISO for 7.6GW, together representing 78.3% of the total… The two lines cross in 2028, meaning that the volume of delays in 2026 and 2027 is too small to alter procurement decisions for those years." — TrendForce [1×]

> "Even in Texas… Governor Greg Abbott sent a letter on August 3 to ERCOT… ERCOT subsequently suspended the Batch Zero interconnection study, which covers approximately 250 to 300 projects… Pennsylvania Governor Josh Shapiro… signed an executive order on August 18 removing all data centers from the state's fast-track permitting process." — TrendForce [1×]
