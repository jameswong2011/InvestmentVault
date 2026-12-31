---
publish: true
date: 2026-12-03
tags: [thesis, semiconductors, semiconductor-capital-equipment, AEHR]
status: active
conviction: medium
sector: Semiconductor Capital Equipment
ticker: AEHR
source: Q3 FY2026 earnings (April 2026) + market data + sell-side coverage
key_metrics_last_refreshed: 2026-12-31
quartr_id: 10088
---
> [!question] 2026-05-26 → Addressed 2026-05-26
> **Prompt:** *What is the engineering / physics moat that prevents traditional semi test vendors like Advantest or Teradyne's equipment or newly R&D equipment from competing against AEHR's products. Is this simply a case of photonics test being too small of a market to care about, which presents risk to the case as photonics now becomes a relevant market.*
>
> **Response:** The moat is real engineering but not exotic physics — an architecture mismatch (ATE runs fast functional test, not multi-day full-wafer thermal stress), a full-wafer high-power contactor, and sub-µm optical alignment — none of it uncrossable. Your "too small to care about" read is ~half right: WLBI is a $200-400M niche against the incumbents' $5-7B test franchises, so neglect is as much the barrier as engineering. As AI + CPO scale the TAM toward $1-2B the build/buy calculus inverts (Teradyne owns Quantifi Photonics; Advantest co-develops HBM wafer test with FORM), so the moat holds only inside a closing window — exactly the thesis risk. Full analysis: §Industry Context → The engineering / physics moat — real, crossable, and economically contingent.

> [!question] 2026-06-08 → Addressed 2026-06-08
> **Prompt:** *What are the subsegments of SiPh / optical test (wafer level testing / die level testing etc.) and what is AEHR's role in each subsegment. Of total testing value that occurs before a SiPh product reaches end market, what % of this is captured by AEHR's systems.*
>
> **Response:** SiPh test runs across seven sequential steps from epi substrate to system burn-in; AEHR plays in exactly one (wafer-level burn-in), capturing ~100% of that step where adopted but only ~5-10% of total SiPh test value chain on a blended-volume basis today. Probe (FORM territory, ~22-28%) and module final test (Advantest / Teradyne / Keysight, ~22-28%) dominate run-rate test spend; AEHR's capture expands to ~15-25% in the bull case where hyperscale CPO HVM forces WLBI into the qualification flow industry-wide. Full analysis: §Industry Context → SiPh test value chain — where AEHR sits and what it captures.

# AEHR — Aehr Test Systems

## Summary

Aehr’s first FY27 quarter removed the immediate funding-of-the-order-book bear case: $46.7m bookings and $100.9m quarter-end backlog against $33m revenue, with $109.3m effective backlog including later orders. FY27 revenue guidance rose to $150m; at $43.29 × the note’s estimated 32.66m shares, the stock commands about 9.4× that guided revenue on an equity-value basis, requiring repeatable demand well beyond the original anchor customer. [Primary disclosure](https://staging.aehr.com/2026/11/aehr-test-systems-reports-record-first-quarter-fiscal-2027-revenue-of-33-0-million-raises-full-year-revenue-outlook-to-150-million-triple-fiscal-2026-revenue/)

### Earlier underwriting and dated assumptions


AEHR has been re-classified from a SiC burn-in pure play (SiC was ~90% of revenue two years ago and under 10% of FY26's $50.0M) into the burn-in vendor for AI processors and data-centre optics, and the mispricing has moved with it: the tape, having taken the stock to $147.40 and back to ~$54, now treats the FY27 ramp as two customers' capacity builds, where we see a wafer-level platform whose adoption curve has barely started. Q1 FY27 (reported 2 November 2026) printed record revenue of $33.0M (+200% YoY) at a 47.5% GAAP gross margin, bookings of $46.7M (book-to-bill ~1.4, down from >3.5x two quarters earlier) and backlog of $100.9M ($109.3M effective at 1 November), and FY27 guidance moved to a $150M point (3x FY26) with non-GAAP net income of at least 20% of revenue. The growth runs through two architectures: FOX-XP wafer-level burn-in (WLBI), optimised for high power (3,500W/wafer) and high parallelism (9x300mm) and still the only commercially deployed multi-wafer platform, and Sonoma package-level burn-in (PLBI), which carries the lead hyperscaler's ramp and which Teradyne's Titan HP now contests from the system-level-test side. The non-consensus claim has therefore narrowed to the wafer stage: multi-die AI packages cannot be held at a uniform burn-in condition after assembly, so the screen migrates upstream to the one vendor that has it in production, before Advantest or Teradyne build native WLBI. Conviction is medium: effective backlog covers ~93% of the $117M still to ship against the guide and the margin objection broke in Q1, but the Q1 FY27 10-Q puts 72.6% of revenue in two customers (47.5% and 25.1%), the second merchant AI customer is a single evaluation cell with no production decision before roughly mid-CY2027, silicon photonics carries no disclosed dollar figure, and the stock still trades at ~11x EV/sales on the FY27 guide and ~33x on printed FY26.

## Key Non-consensus Insights

**1. The 'SiC pure play' frame is dead, and the frame that replaced it ('one hyperscaler's burn-in ramp') misses the consumable annuity building under the installed base.** FY26 printed ~71% AI, CPU and network processors, ~20% optical and under 10% SiC, against ~90% SiC two years earlier; FY27 is guided ~70% AI / 15-20% SiPh / remainder power, with no memory revenue assumed. Each design-in compounds because the platform is hardware-locked (12-18 months of re-qualification to leave) and because every new device generation forces a fresh set of proprietary WaferPaks or burn-in modules onto systems already installed: contactors and related consumables were 41% of Q1 FY27 revenue ($13.5M) against 29% of FY26, are guided to ~35% of FY27, and Erickson argues 50% is reachable in a good systems year, the SiC base (WaferPak-only buyers for eighteen months) being the evidence that the re-buy survives a capex drought. Sell-side has trailed the stock down (Jefferies $140 from $175 and Lake Street $90 from $110 after the Q1 print, both Buy, against ~$54), and what the tape prices is one cycle of system shipments to one or two names; the platform now spans AI processors at two insertions, silicon photonics, SiC and GaN (two production customers added in six months), with HBM base-die WLBI the fifth option management is signalling while NAND slips.

**2. WLBI is non-substitutable at the wafer stage for multi-die AI packages, and that narrower claim is the one the evidence supports.** The original form of this insight (incumbents cannot deliver high-power, long-duration, multi-DUT thermal stress, so burn-in above ~600W TDP defaults to AEHR) did not survive October 2026: Teradyne's Titan HP now runs kilowatt-class per-device burn-in inside system-level test, in production, and Erickson himself concedes that 'most ASICs are not burnt-in' and that only about half of AI accelerators are, which makes WLBI an adoption curve and leaves the package and SLT insertions contested (by Titan HP, by Hon Precision, Chroma and AEM, and by customers' in-house builds). What holds is the physics of the insertion: once four accelerator die, twelve HBM stacks and optical I/O share one substrate and one heat sink, the hottest die sets the limit and the coldest never reaches its burn-in condition, so infant mortality passes through a package-level screen the customer has paid for, whereas at the wafer AEHR isolates each die (the DiTC die-temperature-control WaferPak, patented per management, manipulates each die's thermals independently) across nine 300mm wafers at several thousand watts apiece, a capability no incumbent has announced. The demand evidence is the lead WLBI customer (an AI accelerator supplier on TSMC wafers, $14M in February and $22M in August 2026) and a 'major supplier of AI accelerators, CPUs, and network processors' that passed a benchmark and bought a FOX-XP cell for HVM evaluation at a Taiwan OSAT; the counter-evidence is that the lead hyperscaler re-selected package-level Sonoma for its second processor and that Nvidia's own back-end disclosure (test capacity 2x into CY27) never names burn-in. Management sizes the prize at 5-10 FOX-XP systems, or $35-70M including consumables, per million units a year against ~25M accelerators in 2027, which we hold as TAM arithmetic until orders follow. The moat is accumulated contactor and thermal engineering plus process-of-record qualification, and it buys a window and no more.

**3. Silicon photonics WLBI has reached the income statement, and the market cannot see it because management will not put a number on it.** Optical test and burn-in was ~20% of FY26 revenue (~$10M) and is guided to 15-20% of FY27 (~$22-30M on $150M), from two major customers: the original transceiver anchor and the 'global leader in networking products' won in March 2026 (Marvell, AVGO or Cisco are the realistic candidates), which placed a follow-on for a fully automated nine-wafer FOX-XP in June and forecast more for the calendar year; Q1 FY27 added 'production orders from multiple customers' for photonic integrated circuits. No release since has carried a SiPh order size, revenue line or backlog share, so the leg is real in the mix guide and invisible in the disclosure, and our own HIGH trigger ($10M+ SiPh systems order before end-CY2026) reaches its deadline this month untouched. The structural case has firmed around it: CPO test remains the bottleneck (SPIL is building ~15x optical-engine capacity by mid-2027 under Nvidia prepayment), CPO ramps with NVIDIA Rubin Ultra (2027) need laser-on-die yield management because optical KGD failures at the package are economically unacceptable, and the functional-test entrants (Advantest's V93000 with FormFactor's TRITON, ficonTEC's 300mm platform) sit at the probe and singulated-die steps, leaving optical burn-in at the wafer without a competing product. The $20-40M by FY28 that this insight first sized from a single customer under the [[Research/2026-03-09 - Photonics and CPO Investment Outlook.md]] bull case is now roughly what the FY27 guide implies across two; the risk is that hyperscalers accept integration-stage scrap and the value migrates to packaging-stage test.

**4. Customer concentration is the obvious bear point, and the filings now describe two customers on two platforms, which changes what a pullback would look like.** The ~88% single-customer figure this thesis carried from Q3 FY26 was never the annual picture (FY26 10-K: 26% / 14% / 11%, top five 70%), but FY27 has re-concentrated as the systems ship: the Q1 FY27 10-Q shows Customer A at 47.5% of revenue and Customer B at 25.1%, 72.6% between them, with Customer A also 44.3% of gross receivables. Management describes the lead WLBI customer (an AI accelerator supplier on TSMC wafers) and the lead Sonoma hyperscaler in separate terms and says FOX-XP is only 'in discussion' with the hyperscaler for future devices, so the two lines are most plausibly two distinct AI customers [est.], each with CY2026 orders well above $5M ($14M + $22M of WLBI; $41M + ~$6M of Sonoma), though the customers of record may be the Taiwan OSATs that take delivery. Neither is named: NVIDIA as the merchant WLBI customer remains top-of-bull, and a single hyperscaler captive on Sonoma remains the thesis's own CLOSE class, softened by that customer forecasting its second processor above its first. The filings have answered the number twice and the name not at all, and Erickson's reference to unverified 'rumours' of the WLBI customer speaking publicly about the tool is the nearest path to one.

**5. The valuation was uncomfortable; price has done the correcting, and what remains is a multiple on earnings that have only just appeared.** At ~$54 (~$1.77B cap, ~$1.67B EV net of $105.1M cash [est.]) EV/sales is ~11x on the $150M FY27 guide, against ~28–33x at the August peak, and the FY28 framing ($200M at ~15x ≈ $3.0B EV) now sits above the tape, so the reverse-DCF no longer needs the outlier ~$200M FY28 case ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]). The earnings lens is less forgiving: the cap is ~59x the guided FY27 non-GAAP net income floor of $30M [est.], a multiple that needs FY28 growth the order book has yet to fund, since book-to-bill fell to ~1.4 and post-quarter bookings ran at ~$8.4M in five weeks, and the de-rating also rode a sector-wide compression in semicap multiples (Lake Street's stated reason for cutting its target). The multiple still breaks if WLBI design-ins stall at the lead customer or an incumbent announces native WLBI; both remain observable.

## Outstanding Questions

**1. Who are the two customers behind 72.6% of Q1 FY27 revenue, and how durable is each programme?** The FY26 10-K answered the number for last year (26% / 14% / 11%; top five 70%) and the Q1 FY27 10-Q for this one (Customer A 47.5%, Customer B 25.1%), and neither names anyone. The case rests on two unnamed pipelines: the lead WLBI customer, an AI accelerator supplier on TSMC wafers whose forecast management calls encouraging 'in both the short and long term' after the $22M August follow-on, and the lead Sonoma hyperscaler, whose second processor is qualified for a CY2027 ramp at volumes it forecasts above the first. NVIDIA, AMD and the hyperscaler captives (Google TPU, AWS Trainium, Microsoft Maia, Meta MTIA) carry radically different volume trajectories and burn-in adoption curves; NVIDIA at ~70% data-centre GPU share is the top-of-bull identity for the WLBI line, and a single captive is bottom-of-bull for either. What we still cannot establish is whether the two labels are two companies (the HIGH trigger's 'second AI customer' leg turns on it) or whether the 10-Q lines are the OSATs taking delivery. The next answer events are the Q2 FY27 print and 10-Q (earnings on 4 February 2027) and a named disclosure.

**2. Will Teradyne or Advantest carry their October 2026 moves down to the wafer?** The question as first written (has either incumbent committed to burn-in at all) is answered at the package: Teradyne launched production kilowatt-class burn-in on Titan HP at SLT on 6 October and six days later took a $300M strategic stake in FormFactor under a collaboration naming HPC, advanced packaging, HBM and silicon photonics, which is the incumbent-plus-probe-card-vendor template our LOW trigger was written around, without a wafer-level burn-in product attached ([[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]], [[Research/2026-10-13 - 6857 - FormFactor Teradyne 300M Strategic HBM Test Collab - news]]). Advantest's Q2 FY2026 remarks and Teradyne's Q3 release carried no WLBI platform. Erickson's rebuttal is that SLT derivatives run devices in user mode and cannot reach true burn-in voltages and temperatures at low cost, and that the only route to the wafer without Aehr's IP is a standard prober under an ATE at a device at a time; that is the view of the party with most to lose. Watch SEMICON Japan this month, Teradyne's Q4 2026 call and FY27 roadmap, and any FormFactor full-wafer contactor announcement, the piece a Teradyne WLBI cell would need (Onto and KLAC remain the other plausible bridges).

**3. How much of the FY27 guide is silicon photonics, and what are the unit economics of the optical FOX-XP configuration?** Optical was ~20% of FY26 (~$10M) and the July mix guide put SiPh at 15-20% of FY27 (~$22-30M on $150M), so part of the 12-18 month design-in lag has already been pulled into the current year, yet the Q1 FY27 release and call gave no SiPh revenue, bookings or backlog figure and the November raise to $150M was attributed to AI programmes. Hyperscale CPO volumes still do not fully ramp until 2027-2028 (NVIDIA Rubin Ultra). Questions for management: the ASP delta versus the standard FOX-XP, how much of the $109.3M effective backlog is optical, and whether the second customer's forecast for further CY2026 systems has converted to orders.

**4. Management misread the SiC cycle by more than two years; what does that say about the 'staggering' AI unit arithmetic it now presents?** SiC fell from ~90% of revenue to under 10% of FY26 while management framed a 2026 recovery, and Yole (at April 2026) carried the weakness through 2027-2028. The recovery signals are now real but small and consumable-led (~$8M of SiC WaferPak orders around the Q4 FY26 call including direct orders from a major automotive company, installed-base utilisation 'about full', data-centre SiC placed further out by Erickson), and the broader SiC upturn sits with the scaled IDMs. The credibility question transfers directly to AI: the same CEO sizes WLBI at $35-70M per million accelerator units against ~25M units in 2027 while conceding most ASICs are not burnt in, so we weight the unit arithmetic as TAM and the order book as evidence.

**5. Does gross margin hold near 48% as Sonoma dominates shipments?** FY26 GAAP GM printed 35.3% (Q3 36.5%; Q4 ~42.6% on the Q1 FY27 release's comparative column [est.]) and Q1 FY27 printed 47.5% GAAP / 48.5% non-GAAP, back inside the 45–50% history on a quarter where consumables were 41% of revenue ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]). That weakens the permanent-price-concession reading of the anchor follow-ons, and management now guides full-year FY27 non-GAAP GM to within about half a point of Q1's 48.5%, with Q2 lower on heavy Sonoma shipments to the hyperscaler. The CFO's caveat implies package-level systems carry a lower margin than FOX cells and WaferPaks, so the durable margin depends on the wafer-level and consumable share of mix, the same variable as the moat. Q2 FY27 (4 February 2027) is the test: a print back below ~42% would revive the reset reading, and the answer still separates a 25%+ FCF margin business at scale from a 12-15% one, roughly 2x in terminal value.

**6. How much operating leverage survives the ramp, and when does it convert to cash?** Q1 FY27 revenue rose 200% YoY while non-GAAP opex rose 31% YoY and 4% QoQ ($7.8M), a ~25% non-GAAP operating margin [est.] on a ~$132M annualised run-rate ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]), and capacity is being added without fixed cost: a Southeast Asian contract manufacturer brings room for 20+ further Sonoma systems a month and FOX-XP assembly hours are targeted at a third of today's by year-end. The FY27 guide of $150M at ≥20% non-GAAP NI (≥$30M) implies only ~17.6% across Q2–Q4 [est.], either cushion for the Sonoma-heavy mix and opex or Q1's tax benefit flattering the comparison. Cash conversion is the open half: Q1 OCF was −$3.1M on $7.2M of net income as receivables and inventory absorbed $19.7M, DSO is ~73 days [est.], and Customer A alone is 44.3% of gross receivables.

**7. How should the position be sized given the optionality structure?** The holding sits in the Low band (<3.5%) of the Live Portfolio, consistent with the stress tests' reading of AEHR as a convex bet held at 1-2% and never as a core position. The evidence that would justify adds is unchanged and now dated: a production order from the merchant FOX-XP evaluation customer (roughly mid-CY2027), a quantified SiPh line, or an HBM base-die win; a 63% drawdown is price and tells us nothing about any of the three. Sizing also has to net against the book's existing test and semicap exposure (6857, LRCX, KLAC, AMAT in the [[Sectors/Semiconductor Capital Equipment.md]] basket), which rides the same AI back-end capex variable.

## Business Model & Product Description

AEHR sells burn-in systems and proprietary consumables at two insertions. The original platform is wafer-level burn-in (WLBI): the **FOX-XP** (multi-wafer, up to 9 wafers in parallel for 300mm) and **FOX-NP** (single-wafer, lower-throughput entry tier) stress-test every die on a wafer simultaneously by applying voltage and elevated temperature for hours-to-days, weeding out infant-mortality defects before the wafer is diced. The second is package-level burn-in (PLBI) on **Sonoma**, acquired with Incal Technology in 2024, which stresses finished high-power AI packages with multi-zone thermal control and ships with turnkey burn-in modules (BIMs) and device-specific sockets; it carries the lead hyperscaler's ramp at more than a dozen systems a month. The economic value at both is yield management at the field-failure tail: for high-value or high-reliability applications (automotive, AI accelerators, networking), the cost of the screen ($15K-$25K per wafer for WLBI, at April 2026) is far below the cost of one in-field failure.

**Product mix** (management disclosure, Q1 FY27 call):
- Systems (FOX-XP/FOX-NP cells with Auto Aligners; Sonoma): roughly two-thirds of a typical sale, lumpy, with package-level Sonoma carrying the lower gross margin on the CFO's Q2 FY27 caveat
- Consumables (WaferPak™ full-wafer contactors, DiePak™ for singulated die, Sonoma BIMs and sockets): 29% of FY26 revenue, 41% of Q1 FY27 ($13.5M), guided ~35% for FY27 against a ~30% long-term model; device-specific, re-bought every one to three years as new parts arrive, locked to the installed base
- Service/upgrade: small remainder [est.], installed-base maintenance and capacity expansion kits

**Revenue is best segmented by end market**, not by reported segment:

| End Market | FY26 share → FY27 guide | Driver | TAM trajectory |
|---|---|---|---|
| AI processors (FOX WLBI + Sonoma PLBI) | ~71% → ~70% | Burn-in of accelerators, CPUs and network processors; multi-die packages push the screen to the wafer | Expanding fast: $14M + $22M WLBI follow-ons and $41M + ~$6M Sonoma orders in CY2026; merchant FOX-XP evaluation early CY2027 |
| Silicon photonics / optical | ~20% → 15-20% | CPO and transceiver PIC yield management for hyperscale optics | Two major customers, no dollar disclosure; CPO ramps 2027-2028 |
| SiC (EV power) | <10% → within 'remainder power' | EV inverter SiC MOSFET reliability test | Consumable-led recovery; ~90% of revenue two years ago |
| GaN (auto + power infrastructure) | small [est.] | EV onboard chargers, power conversion | Two production customers added in six months; first 300mm GaN WLBI solution |
| Memory (HBM base die, NAND) | 0% → none assumed | Logic base-die burn-in before stacking; high-bandwidth flash | Speculative; NAND slower than expected; device-level memory burn-in is crowded |

**Analogy**: AEHR is to wafer-level burn-in what ASML is to EUV: a single dominant equipment vendor in a specialised step where the cost of substitution is platform requalification. The analogy fails in two places we weight heavily: the step is still optional (most ASICs are not burnt in, so the toll is not yet mandatory), and the faster-growing Sonoma line sits at a package-level insertion with named competitors. AEHR printed $50.0M in FY26 and guides $150M for FY27 against ASML's ~$30B.

**Management**: CEO Gayn Erickson (since January 2012; 35+ years prior at HP's Automated Test Group; deeply technical, treats the platform as a portfolio bet not a SiC bet); CFO Chris Siu (June 2023). Management has been explicit about diversifying off SiC since 2023, and the FY26 mix (under 10% SiC) validated the claim; Vijay Rao (30 years in hyperscale data-centre infrastructure, AI accelerators, memory and optical networking) joined the board ahead of the Q1 FY27 call.

## Industry Context

**Where AEHR sits in the semicap value chain**: WLBI is a niche between wafer probe (ATE handlers: Advantest, Teradyne) and final package test. Probe is ~$5-7B annual market; final test is ~$5-6B. WLBI was sized at $200-400M at April 2026 (AEHR alone now guides $150M for FY27 across wafer and package level), and every credible AI/CPO scenario has it growing to $1-2B by 2030. AEHR has the only deployed multi-wafer high-power (3,500W/wafer) platform; no public competitor offers >2-wafer parallelism above 600W TDP.

**Competitive landscape**:

| Player | Position | Moat |
|---|---|---|
| **AEHR** | Sole commercial WLBI platform at scale for high-power AI/SiC/SiPh; Sonoma PLBI in production at a hyperscaler | Installed base + 4-7yr qualification gap; DiTC per-die thermal control |
| Advantest | ATE incumbent (~50% ATE share) | Functional test, no WLBI offering; V93000 + FormFactor TRITON cell for SiPh functional wafer test |
| Teradyne | ATE incumbent (~30% ATE share) | No WLBI; Titan HP kW-class per-device burn-in at SLT, in production (Oct 2026); $300M FormFactor stake |
| FormFactor (FORM) | Probe cards + optical probe (memory-adjacent cryo test) | Strong in HBM probe; not WLBI; now the shared prober layer under both ATE incumbents |
| Cohu | Handlers + inspection | Adjacent, no high-power burn-in |
| InTest | Thermal test, vacuum chambers | Sub-scale; component supplier |
| SLT and PLBI alternatives (Hon Precision, Chroma, AEM; in-house builds) | Package and system-level stress competing with Sonoma | Lower burn-in performance per Erickson; cost advantage where self-built |

**Pricing power dynamics**: AEHR's pricing power is asymmetric across the customer base, and Q1 FY27 moved the evidence in its favour. With the two anchor AI customers (47.5% and 25.1% of Q1 FY27 revenue) the worry was that follow-on volume had been bought with price, which the 36.5% gross margin of Q3 FY26 appeared to confirm; a 47.5% GAAP margin on an anchor-dominated quarter says the compression was under-absorption on a $10M revenue base more than concession. With smaller customers (GaN auto, SiPh) pricing power is high because AEHR is the only validated vendor. The live constraint is mix: Sonoma competes against SLT derivatives and in-house builds and carries the lower margin, so pricing power is weakest in the line that is currently shipping the most units.

**The engineering / physics moat — real, crossable, and economically contingent**

The moat is genuine engineering, not exotic physics, which makes it time-limited, and the "too small to bother with" read is roughly half the reason Advantest and Teradyne aren't here.

*Why incumbents can't repurpose existing machines.* The V93000 (Advantest) and UltraFLEX (Teradyne) are built for functional/parametric test: high-speed digital patterns (multi-Gbps SerDes, pattern-in/pattern-out) verifying a chip works at speed, one-to-few devices at a time, seconds to minutes, through a pick-and-place handler. WLBI is the inverse physical process: sustained DC bias + 85-150°C held for hours-to-days across every die on a full wafer at once, using Arrhenius acceleration to force out infant-mortality defects. A V93000 cannot be reconfigured into a wafer-level burn-in oven; it is a different machine. This architectural separation, not IP, is the first-order barrier.

*The three things that are actually hard:*

| Barrier | What it is | Why it's hard | How it's crossed |
|---|---|---|---|
| Full-wafer contactor (WaferPak) | Simultaneous electrical (+ optical) contact to every die across 300mm, held through hours of thermal cycling | Contact-force uniformity, CTE matching, current density at high power, contactor life over thousands of touchdowns — a thermo-mechanical / materials problem, not a patent | 2-4yr cold build; one deal if an incumbent buys AEHR or the contactor IP |
| High-power thermal uniformity | Deliver + dissipate kilowatts (3,500W/wafer SiC; 600W+/die AI) while holding junction temp to ±few °C | Arrhenius is exponential in temperature, so uniformity sets screen quality; thermal-runaway risk on power devices | Engineering, not invention; AEHR's DiTC per-die control (2026, patented per management) raises the bar for multi-die AI wafers |
| Optical co-stimulus + sub-µm alignment (photonics only) | Couple light in/out of every die during the thermal soak | Single-mode core 9µm, coupling tolerance <2µm, alignment must hold across the temperature sweep — the "5-10yr optical co-development" leg | Hardest barrier; AEHR's deepest lead |

*None of it is uncrossable.* The vault's own [[Sectors/Photonic Metrology]] position (pinned callout, Apr 2026): "FOX-XP physics is not exotic and a determined Teradyne organic build is technically possible." AEHR's real edge is accumulated, customer-funded, embedded engineering (the contactor IP, the alignment know-how, and the process-of-record qualified into each customer's flow (12-24 months per customer to displace)), not a physics wall. The "4-7 year qualification gap" cited in Insight #2 is the cold-start *build* path; it carries no vault source, and an acquisition collapses it to a single deal.

*Why the user's framing is the right risk.* WLBI was a $200-400M niche against the incumbents' $5-7B functional-test franchises, too small to clear their build hurdle, and burn-in had been a commoditized, shrinking business (Aehr was near-bankrupt sub-$50M through 2014 when DRAM parallel-test collapsed). The moat was as much neglect as engineering. As AI + CPO drag WLBI toward $1-2B by 2030, the calculus inverts, and the bridges already exist and lengthened in October 2026: Teradyne owns Quantifi Photonics (2023), put production burn-in on Titan HP at system-level test and took a $300M stake in FormFactor; Advantest co-develops wafer-level HBM test with FormFactor. None is WLBI, but together they are footholds plus the partnership template. The moat therefore holds only inside a closing window: durable while the TAM stays sub-critical and AEHR's install base + embedded IP stay ahead, eroding the moment photonics makes the market worth attacking. This is the 🟡 "incumbents stay out" assumption in [[Research/2026-05-26 - AEHR - Stress Test]] and the Bear Case's re-rate-to-$30-on-announcement risk, viewed from the engineering side.

**SiPh test value chain — where AEHR sits and what it captures**

AEHR plays in exactly one of seven sequential SiPh test steps, wafer-level burn-in, capturing ~100% of that step where adopted but only ~5-10% of the total SiPh test value chain on a blended-volume basis today. The slice expands disproportionately in the CPO HVM bull case.

| Step | What it does | Dominant vendors | AEHR role | ~Share of SiPh test value |
|---|---|---|---|---|
| 1. Epi / substrate qualification | Incoming-wafer in-spec check before PIC fab | Yokogawa, Keysight OSAs run at IQE / Sumitomo / Freiberger | None | ~2-4% |
| 2. In-fab process control | Overlay, CD metrology, defect inspection during PIC fab | KLA, Onto, Camtek | None | ~10-15% |
| 3. Wafer-level functional probe | Room-temp wavelength sweep, modulator response, photodetector responsivity — KGD pass/fail | **[[Theses/FORM - FormFactor]]** (electrical + optical probe cards, ~31% global probe-card share; TRITON cell with Advantest's V93000); MPI Corp; Keysight test electronics; ficonTEC 300mm electro-optical platform (Nov 2026) | None — FORM's territory | ~22-28% |
| 4. **Wafer-level burn-in (WLBI)** | 85-150°C sustained bias, 24-72 hour soak, weed infant-mortality defects pre-bond | **AEHR FOX-XP / FOX-NP** — sole deployed at scale | ~100% of step where adopted | ~5-25% (variable by product class — see below) |
| 5. Singulated die test (pre-bond) | KGD verification on diced die before package assembly | Quantifi Photonics (Teradyne 2023 acq), ficonTEC, custom in-house tooling | Adjacent via DiePak™; sub-dominant role | ~8-12% |
| 6. Module / package final test | BER, eye-diagram, thermal cycling on packaged transceiver or CPO module | Advantest, Teradyne (via Quantifi), Keysight, EXFO, VIAVI | None today; CoWoS-package burn-in "interest building" per Q3 FY26 call — potential adjacent extension | ~22-28% |
| 7. System / customer-side burn-in | Final reliability soak at system integrator | Custom solutions per customer | None | ~5-8% |

WLBI's share of total SiPh test value swings widely by product class because adoption is a yield-management cost-benefit decision, not a universal requirement:

- **Hyperscale CPO and high-power AI photonic dies** (Marvell / AVGO / Cisco CPO engines; NVIDIA-spec'd optical I/O chiplets): WLBI is increasingly mandatory: post-bond failure of a $40K+ CPO module is economically catastrophic. AEHR captures ~15-25% of test value per die.
- **800G / 1.6T datacom pluggables** (the LITE / COHR transceiver volume, largest SiPh die volume today): WLBI variable, adopted by telecom-heritage IDMs with stringent reliability targets, skipped or done in-house elsewhere. AEHR captures ~5-10%.
- **Sensing / non-datacom SiPh** (LiDAR PICs, biosensor SiPh, on-chip optical I/O outside CPO): WLBI rarely used. AEHR captures <2%.

Weighting by 2026 SiPh die mix (datacom 70%+ of units; CPO / AI low single digits but rising; sensing low single digits), the blended capture rate is **~5-10% of total SiPh test value chain today**. The bull-case path expands this to ~15-25% as (i) CPO HVM forces WLBI into the qualification flow industry-wide and (ii) hyperscaler data-center economics on $40K+ accelerator and CPO modules make in-field failure intolerable, pulling WLBI from optional to mandatory across more of the high-end mix.

The framing matters for the thesis: AEHR is not the dominant captor of SiPh test spend: probe (FORM) and module test (Advantest / Teradyne / Keysight) each dominate larger run-rate slices. AEHR captures the **highest-leverage slice** (one yield point caught at the wafer saves a multi-thousand-dollar bonded package downstream), and that slice expands disproportionately if hyperscale CPO HVM forces WLBI adoption industry-wide. The bull case is leveraged to that WLBI-adoption mix-shift, not to capturing the dominant share of any single product's test spend. See [[Sectors/Photonic Metrology]] §Competitive dynamics → Customer base composition for the complementary FORM-side framing.

**Structural forces reshaping the industry**:
- **AI compute thermal envelope** is forcing test methodology change. Pre-2023 GPUs ran 300-400W; Hopper (H100) is 700W; Blackwell B200 is ~1000W; Rubin/Rubin Ultra targets 1200W+. Functional probe alone cannot characterise reliability at these power densities, so burn-in becomes mandatory; which insertion carries it (wafer, package or system-level test) is the open contest.
- **CPO and SiPh integration**: laser yield at the wafer level is the long-pole problem in CPO commercialisation. Optical KGD requires optical-electrical stress at the wafer, which today only AEHR has deployed as burn-in; functional electro-optical probe is FormFactor's ground, contested since November 2026 by ficonTEC.
- **Automotive Si-IC reliability standards** (AEC-Q100/Q104) are tightening as ADAS/ADS adoption requires zero-defect ICs. WLBI is increasingly part of the qualification flow even for non-power-semi parts.

See [[Sectors/Semiconductor Capital Equipment.md]] for full sector context: AEHR is positioned as a "test-cycle leverage" name in the photonics/AI enabler basket alongside FormFactor.

## Key Metrics

**9 December review.** [AEHR price history](https://finance.yahoo.com/quote/AEHR/history/): USD 43.29 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/AEHR/financials/), twelve months to 2026-05-31: operating revenue USD 50m, operating income USD -14.1m (-28.3% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/AEHR/cash-flow/) was USD -5.38m on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|---|---|---|
| Market Cap | ~$1.52B | At ~$54.02 (2 Dec 2026 refresh) × 32.66M shares [est.]; was ~$59 after hours on 2 Nov 2026 (close $51.47); 52w high $147.40 |
| EV | ~$1.67B | As of 2 Dec 2026: market cap ~$1.77B less $105.1M cash, equivalents and restricted cash (25 Sep 2026); debt-free per the Q1 FY27 call [est.]. Supersedes ~$1.82B, struck at the ~$59 after-hours price of 2 Nov and above the current market cap despite net cash |
| 52-week range | $16.38–$147.40 | Massive re-rating on AI WLBI design-ins |
| EV/Revenue (FY27 guide) | ~11x | As of 2 Dec 2026 on the $150M FY27 point guide [est.]; ~33x on FY26 $50.0M printed. This thesis was written at ~28–33x FY27 |
| EV/Revenue (FY28E bull) | ~8x | As of 2 Dec 2026, if revenue ramps to $200M [est.]; the tape no longer prices the ~$200M FY28 case as central |
| Revenue (Q1 FY27) | $33.0M | Record; +200% YoY, +75% QoQ (Q4 FY26 $18.8M); Street $26.8M. Q3 FY26 was $10.3M |
| Revenue (FY27 guide) | $150M | Point guide raised from $130–150M (2 Nov 2026); FY26 printed $50.0M; implies ~$39M/qtr for Q2–Q4 [est.]; non-GAAP NI ≥20% of revenue |
| Bookings (Q1 FY27) | $46.7M | Book-to-bill ~1.4, down from >3.5x in Q3 FY26; Q4 FY26 record $60.7M; ~$8.4M booked 26 Sep–1 Nov [est.] |
| Backlog (Q1 FY27) | $100.9M | $109.3M effective at 1 Nov; covers ~86–93% of the remaining FY27 guide [est.]. Prior: $80.6M / $100.6M effective (Jul 14) |
| Gross Margin (Q1 FY27) | 47.5% GAAP / 48.5% non-GAAP | Back inside the 45–50% historical band. Q4 FY26 ~42.6% GAAP [est.: $8.0M / $18.8M from the Q1 FY27 release comparative column; supersedes the 40.6% previously recorded]; FY26 35.3%; Q3 FY26 36.5% |
| FCF Yield | -0.4% | Path to non-GAAP profitability in Q4 FY26 |
| Operating Cash | Negative on working capital | Q1 FY27 OCF −$3.1M on $7.2M net income (AR +$10.7M, inventory +$9.0M); cash $105.1M (from $116.5M) after $4.5M RSU withholding; DSO ~73 days [est.] |
| Customer concentration (Q1 FY27) | 47.5% / 25.1% | Q1 FY27 10-Q (filed Nov 2026): Customer A 47.5% and Customer B 25.1% of revenue; Customer A 44.3% of gross receivables. FY26 10-K 26%/14%/11%, top 5 70% (Q3 FY26 10-Q Customer A 42.1%); the ~88% Q3 FY26 thesis figure is retired |
| Sell-side targets | $90 (Lake Street, Buy) — $140 (Jefferies, Buy) | Cut after the Q1 FY27 print from $110 and $175 [Stocktwits, Nov 2026]; the ~$137 consensus dates from August and is unverified since; the $29.50–$68 April book is retired |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]], with Gate 2 back in play: Gate 1 passes (SiC/GaN/AI/SiPh WLBI is a real feed); Gate 2 failed in August, when after the SiC bust the remaining photonics/AI optionality sat in a story multiple (~$4.37B, ~85x FY26 / ~28–33x FY27; Street ~$137), and the 63% reset to ~$1.77B (~33x FY26 / ~11x FY27, sell-side targets of $90–140 still above the tape) is one of the two swings named below, so whether the market now prices the unbooked options (the merchant FOX-XP evaluation, quantified SiPh, HBM base die) at or below zero is the open test. Grade on VLM / Industry-Semis #10/#13. Public artifacts are thin. [MC-2] Erickson CEO since Jan 2012 (14.6yrs); founder Posedel chair since 1977; single-class; Aug 28, 2025 DEF 14A Erickson 1.4% / Posedel 1.8%; FY25 CEO $3.43M, Jul 2024 PRSUs on cumulative "certain-markets" revenue to May 31, 2026 (no ROIC), profit-bonus $0; Form 4s are clustered sales not buys (Erickson 152,824 sh Apr 10, 2026 @ ~$70.58; 40,000 Aug 12, 2026 @ ~$131). [MC-7] 138 RFT May 29, 2026, well below the ~5,000 ceiling. [MC-6]/[G-10] not beaten: SiC already destroyed capital, and the Form 4 record on file is sales into strength with no buying into the drawdown (not re-checked since August 2026). Swing: clustered open-market buys, now that the multiple reset has occurred.

## Bull Case

A second independently funded processor or photonics customer that commits to production systems would spread support costs across more installations. Repeated consumable contactor purchases per installed system are better evidence of durable economics than the first equipment purchase.

The bull case needs revenue well beyond the guided year or a re-rating on sales; on the guided numbers alone the earnings are already in the price.

**Mechanism**: FY27 delivers $150M or better (Q1 printed $33.0M, effective backlog covers ~93% of the remainder, and management says it is not supply limited and has infrastructure in place for more). The merchant 'AI accelerators, CPUs, and network processors' supplier converts its Taiwan OSAT evaluation into HVM orders by mid-CY2027 across several product lines, which on management's arithmetic (5-10 FOX-XP cells, $35-70M with consumables, per million units a year) is the largest opportunity the company has pursued; the lead hyperscaler's second processor ramps on Sonoma through CY2027 at volumes above the first; SiPh holds 15-20% of a larger base as CPO engines scale; and each installed cell throws off a WaferPak re-buy with every device change. By FY28 AEHR runs at $200M+ revenue with a 48-50% gross margin and 25-30% operating margin, generating $50-60M of operating income, with HBM base-die WLBI as unpriced optionality.

**Specific drivers**:
1. Merchant FOX-XP evaluation converts to a production order (customer sees data January-March 2027, decision 'several months' after install): validates platform over customer and is the binding leg of the HIGH trigger
2. Lead hyperscaler's second processor ramps on Sonoma in CY2027 and pulls FOX-XP into its next generation, which the October release says is under discussion
3. SiPh gets a number: a quantified optical bookings line or a third major customer on top of the 15-20% already guided
4. Gross margin holds ~48% through the Sonoma-heavy Q2 and consumables stay at 35%+ of revenue, so operating leverage reaches the bottom line and then cash
5. Bookings re-accelerate above the $46.7M Q1 level, extending visibility into FY28 and lowering multiple-compression risk
6. HBM base-die WLBI win: opens memory test as a fifth end market (~$300-500M TAM by 2030, sized at April 2026)

**Valuation framework**: $200M at a 25-30% operating margin is $50-60M of operating income, and 25-30x that is $1.3-1.8B against today's ~$1.77B cap, so an earnings lens gives no upside at $200M [est.]. The upside needs either a growth-semicap sales multiple (12-15x EV/sales on $200M is $2.4-3.0B of EV, ~$75-93 a share on ~33.5M diluted shares and $105M of cash, 40-70% above ~$54) or FY28 revenue of $250-300M on a second WLBI production customer, where $70-85M of operating income at 30x supports $2.1-2.5B before cash [est.].

## Bear Case

Backlog can be genuine and concentrated. If the lead processor customer buys ahead of deployment, the following fiscal year can fall while warranty and engineering costs remain. Compare repeat bookings from other buyers at gross margin, not the growth rate against the $50m FY26 trough.

The bear case is twofold: a digestion air pocket after two customers' capacity builds, and competitive dilution working inward from the package level.

**Mechanism (cycle)**: FY27's $150M is delivered and proves to be the peak of a build. The lead hyperscaler's Sonoma fleet reaches the capacity its two processors need, the WLBI lead customer pauses once the August follow-on has shipped, and bookings stay below revenue (book-to-bill was already ~1.4 in Q1 against >3.5x two quarters earlier, with ~$8.4M booked in the five weeks after quarter-end). The merchant evaluation ends in a small order or none, either because yield at the wafer improves (less burn-in needed) or because the customer settles for package-level or SLT screening. SiPh stays unquantified, and GaN and memory never scale. FY28 revenue falls back to ~$100M, the consumable stream cushions margin but not growth, and a stock at ~11x EV/sales on a growth story reprices to 5-6x on a cyclical one: $500-600M of EV, roughly $18-21 a share including cash, 61-67% below ~$54 [est.].

**Mechanism (competitive)**: Half of the scenario this section first described has happened. Teradyne partnered with the leading probe-card vendor (the $300M FormFactor stake, October 2026) and put production burn-in on Titan HP at system-level test; what is missing is a multi-wafer burn-in product, and a roadmap for one, even two to three years from production, would compress the wafer-stage moat narrative immediately, while Titan HP, Hon Precision, Chroma, AEM and in-house builds price against Sonoma today. We would expect ~$30 on such an announcement, about 6x FY27 EV/sales [est.].

**What does the world look like where this loses money**: The Q2 FY27 10-Q shows Customer A above 50% and the buyer behind it turns out to be one hyperscaler captive whose volumes stop scaling after 2027. Gross margin falls back below ~42% as Sonoma dominates shipments. Q2 and Q3 FY27 bookings come in below ~$30M, so backlog shrinks under a ~$39M quarterly revenue run-rate, the merchant evaluation passes mid-CY2027 without an HVM order, and SiPh fails to commercialise at scale before 2030. The stock revisits $20-30 and the multi-year story is reset.

**Specific risks driving the bear**:
1. Two-customer concentration realises as a tail event: either anchor pulls back and revenue drops by a quarter to a half
2. Teradyne or Advantest move from package and probe to the wafer
3. SiPh cycle slips 1-2 years versus the bull timeline, or stays undisclosed
4. Equipment lumpiness creates a 2-3 quarter air pocket between the FY27 capacity builds and the next customer's production decision

## Catalysts

Use quarter-end backlog consistently, not effective backlog after the cut-off; request the dollar size and production purpose of optical orders before attributing processor bookings to photonics.

### Earlier catalyst calendar (past dates retained as forecast history)

**Resolved since the thesis was written**:
- **Q4 FY26 earnings (14 July 2026)**: revenue $18.8M, record bookings of $60.7M and a first FY27 guide of $130-150M, against the $80-100M the bull case required.
- **Q1 FY27 print (2 November 2026)**: guide raised to a $150M point on $33.0M of revenue, a 47.5% GAAP gross margin and $109.3M of effective backlog; the CLOSE binary (bookings <$15M and backlog <$40M) cleared by a wide margin.
- **SEMICON West (October 2026)**: the competitive signal arrived as Teradyne's Titan HP burn-in launch (6 October) and its FormFactor stake (12 October); no wafer-level product from either incumbent.

**Near-term (next 6-12 months)**:
- **NYC CEO Summit (15 December 2026) and SEMICON Japan (December 2026)**: management colour on the evaluation schedule, and the incumbents' last 2026 venue for a WLBI roadmap.
- **Q2 FY27 earnings (4 February 2027)**: gross margin under a Sonoma-heavy mix (guided below Q1's 48.5%), bookings against the $46.7M Q1 level, the 10-Q concentration table and any SiPh quantification; management expects each remaining quarter to step up, with Q4 the highest of the year.
- **Teradyne Q4 2026 call and FY27 roadmap (late January 2027 [est.])**: the LOW trigger's second named venue.
- **Lead hyperscaler's second AI processor (CY2027 ramp)**: Sonoma volumes forecast above the first device, with FOX-XP in discussion for later generations ([[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]]).

**Medium-term (12-24 months)**:
- **NVIDIA Rubin / Rubin Ultra production ramp (2027)**: Nvidia is prepaying to double test capacity from CY26 to CY27 without naming burn-in ([[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]); if WLBI demand materialises from NVIDIA itself, TAM expands materially.
- **CPO commercialisation at hyperscale (2027-2028)**: SiPh WLBI revenue ramp, with SPIL's ~15x optical-engine build by mid-2027 the leading indicator.
- **HBM base-die WLBI win**: memory validation and a new end market; no memory revenue sits in the FY27 guide.

**Negative catalysts**:
- **Teradyne/Advantest/FormFactor wafer-level burn-in announcement**: moat compression event.
- **Bookings below revenue for two consecutive quarters**: the FY28 air pocket becomes visible in backlog.
- **Either anchor customer pausing**: concentration risk realised (47.5% and 25.1% of Q1 FY27 revenue).
- **Merchant evaluation slipping past mid-CY2027 or ending without an HVM order**: the platform-over-customer claim stays unproven.
- **CPO volume disappointment**: compresses the SiPh leg.
- **Patent litigation in China (Semight)**: an adverse validity ruling would weaken the IP Erickson says he will defend 'ferociously'.

**Dated paths to the triggers and the optical pool**:
- **Optical dollar-pool wideners (Damnang Sep 2026):** Second major SiPh customer already confirmed; the next map-promote triggers are repeat capacity from customer #2 or a third major SiPh production customer ([[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]).
- **New FOX-XP WLBI evaluation customer**: a 'major supplier of AI accelerators, CPUs, and network processors' bought one fully configured FOX-XP cell (with DiTC) for HVM evaluation at a Taiwan OSAT; install early CY2027, customer data by January-March, production decision 'several months' after validation. This is the dated path for the HIGH trigger's binding leg (second AI customer >$5M), which cannot fire before ~mid-CY2027 on this timeline ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]).
- **SiPh order before end-CY2026 (HIGH-leg window)**: the Q1 FY27 release and call cite silicon photonics production orders from multiple customers with no order size, shipment or revenue figure, and the window closes on 31 December ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]).


## Risks

**Thesis risks (investment case is wrong)**:

1. **Customer concentration → revenue cliff**: The Q1 FY27 10-Q shows Customer A at 47.5% of revenue and Customer B at 25.1%, with Customer A 44.3% of gross receivables (FY26 10-K: largest 26%, top five 70%; the 88% figure is retired). Backlog covers ~93% of the remaining FY27 guide, so the cliff sits in FY28: either anchor completing its capacity build removes a quarter to a half of the run-rate, and customer forecasts are non-binding.
2. **Teradyne/Advantest competitive entry**: The WLBI moat is qualification time, installed base and contactor know-how, with patents a secondary layer. Teradyne already sells production burn-in at SLT (Titan HP) and holds a $300M stake in FormFactor, the vendor best placed to supply a full-wafer contactor; a wafer-level roadmap from that pairing compresses the moat before any product ships. The patent litigation against Semight in China, with validity proceedings open, tests how far the IP defends.
3. **AI burn-in demand is one-cycle, or settles at the wrong insertion**: Burn-in for AI silicon is becoming mandatory (Teradyne's own launch argues it), which helps; the risk is that hyperscalers solve infant mortality at the design, process or package level (better DFM, SLT-based stress, in-house ovens), so that demand normalises after the Rubin generation or stays at the package, where AEHR is one vendor among several.
4. **SiPh leg stays unquantified or stalls**: Two major customers and ~20% of FY26 revenue, yet no FY27 order size, revenue line or backlog share has been disclosed; conversion of the 15-20% mix guide is unevidenced, and the CPO commercialisation timeline could slip or shift test value to the packaging stage.
5. **Gross margin reset through mix**: The price-concession reading weakened with Q1 FY27's 47.5%, but the CFO guides Q2 lower on Sonoma volume; if growth stays package-led, blended margin settles below the 45-50% history and takes the terminal margin profile with it.

**Position risks (thesis right, stock down)**:

6. **Multiple compression on macro/rates**: ~33x trailing / ~11x FY27 EV/sales sits below the old 30-60x FY26E range on a forward basis, so rate sensitivity is lower than at the prior ~85x trailing, though a 100bp rate move can still compress the multiple 20-30% even with the $150M guide intact, as the October sell-off (oil ~$112, Fed-hike pricing) showed.
7. **Equipment lumpiness creates negative-gamma quarters**: The Q3 FY26 pattern ($10M of revenue on $37M of bookings) has given way to revenue catching up with orders (book-to-bill down from >3.5x to ~1.4), and the first bookings quarter below revenue will read as a peak whatever the backlog says; working capital amplifies it (Q1 OCF −$3.1M, inventory $53.1M). Small caps with revenue volatility get punished disproportionately by quant flows.
8. **Insider/secondary supply**: At ~$54 / ~$1.77B (52-week high $147.40, ~63% below it and ~38% below the April $86.91 print), insider selling (Erickson sold in April and August) or a further raise after the $97.4M of FY26 offering proceeds remains a risk; $105.1M of cash and no debt make a raise optional, and one at this price is more dilutive per dollar than at the ~$134 prior peak.
9. **Index/ETF mechanical risk**: AEHR's small float and rapid market cap expansion create entry risk for index funds that drives volatility.

## Conviction Triggers

The September CLOSE conjunction (<$15m bookings and <$40m backlog) is definitively false. The $150m guide does not retrospectively satisfy every condition of the earlier Q4 HIGH; a ≥$10m optical systems order remains a separate, dollar-specific test.

→ **HIGH if**: (a) Q4 FY26 (June-July 2026) discloses a second AI customer at >$5M order size AND (b) gross margin recovers to >42% in Q4 FY26 AND (c) FY27 guide implied at $80M+ revenue. All three conditions signal platform-not-customer, margin durability, and demand visibility.

→ **HIGH if**: SiPh customer signs a $10M+ systems order before end of CY2026 — would validate optical WLBI thesis a year earlier than base case.

→ **LOW if**: Q4 FY26 customer concentration remains >75% AND no new design-in is disclosed AND book-to-bill falls below 1.5x. Signals the AI inflection was a single-customer event, not a platform breakout.

→ **LOW if**: Advantest or Teradyne announces a WLBI-capable platform partnership or roadmap (specifically: native multi-wafer high-power burn-in capability) at SEMICON Japan 2026 or in the Teradyne FY27 product roadmap call.

→ **CLOSE if**: Lead AI customer is disclosed (in 10-K or earnings) as a single hyperscaler captive (Google TPU, AWS Trainium) AND that captive's annual unit volume guidance falls below 100K units — destroys the volume scaling assumption.

→ **CLOSE if**: Q1 FY27 (Sep 2026) bookings come in below $15M AND backlog shrinks below $40M — implies the FY26 booking surge was front-loading, not a sustained inflection.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Mental Models/Generalist - Overview]] · [[Mental Models/Industry - Semiconductors]] · [[Mental Models/Lens - Value Layer Monopoly]] · [[Mental Models/Lens - Automation & AI Readiness]], applied 2026-06-26 (stress test, [[Research/2026-06-26 - AEHR - Stress Test]]). [[Lens - Management and Culture]], applied 2026-08-20 (lens backfill).
- **Triggers that fired** (each a hypothesis to test, not a verdict):
    - *Industry-Semis #10 · anchor-customer concentration = binary survival test*: 88% one undisclosed AI customer is existential, not "concentration to monitor"; the test is "what if this anchor doesn't renew?" → exit the AI segment. Hypothesis: concentration disperses by FY27 (no 2nd AI customer disclosed yet).
    - *Industry-Semis #13 / #18 · compounder-vs-cyclical misclassification / cycle-confused-with-structural*: vault classifies AEHR "pre-chasm AI WLBI option" yet HIGH + +973% re-rate price it like a compounder; #18 "at maximum risk." Hypothesis: the one-quarter bookings spike is structural, not cycle/momentum.
    - *Industry-Semis #1 / #2 · bottleneck pricing power / qualification-gate monopoly*: a bottleneck needs demand>supply AND inelastic supply; CEO "most ASICs not burnt-in / early innings" weakens condition (a); the qual-gate is real but §Industry Context concedes it is crossable engineering, not exotic physics. Hypothesis: the gate holds only inside a closing window.
    - *Industry-Semis #6 · qual-gated margins don't mean-revert, fires in REVERSE*: GM already compressed 45-50%→36.5% under the anchor's leverage = evidence the gate is weaker than a true qual-gate monopoly (which holds price).
    - *Industry-Semis #19 · equipment orders ≠ demand signal*: the entire re-rate rests on one non-binding bookings quarter; orders push out 6+ months; WaferPak pull-through / utilization (the cleaner signal) is not what re-rated the stock.
    - *Generalist · endgame/reverse-DCF + base rates*: price implies ~$200M FY28 revenue (4x off a $50M, single-customer base); base rate for sustained 4x-in-2-yrs off a concentrated equipment book is a deep outlier the price treats as central case.
    - *Generalist · mean-reversion vs trend-continuation*: +973% 1Y on management-described "early innings" demand = trend-continuation applied to a pre-chasm/cyclical name (2nd-most-expensive error per the Industry note).
    - *Generalist · barbell / position-sizing*: AEHR is a correct convex bet ONLY at 1-2% (loss capped, upside a multiple); the HIGH tag mis-sizes a convex tail bet as a core holding.
    - *Value Layer Monopoly · output verdict*: Layer = wafer-level burn-in; fit = **WEAK**: AEHR owns ~100% of a real but OPTIONAL, small ($200-400M) layer most of the stack skips ("most ASICs not burnt-in"), so it is not yet the mandatory toll a value-layer monopoly requires. AI overlay = MIXED (TAM growth widens the prize AND attracts ATE-incumbent build/buy: the "closing window"). Alpha = mispricing largely closed post +973%; quality-but-priced with binary downside.
    - *Automation & AI-Readiness · §6 semis overlay + §5 AI-narrative-without-substance*: AEHR is a Lens-B pick-and-shovel on the AI buildout (indirect), not an operator/context-owner; mild caution, not tailwind; the "AI necessity" story lacks the operational substance the lens demands (analog = multi-customer orders + margin expansion, both missing).
    - Management & Culture [MC-1] · gates: Gate 1 pass (SiC/GaN/AI/SiPh WLBI feed); Gate 2 fail (AI/SiPh already in ~85x/story multiple after SiC bust). Hypothesis: lens inert; conversion does not raise pipeline certainty.
    - Management & Culture [MC-2] · incentive duration / ownership: 14.6yr CEO + founder chair + product-market PRSUs, but clustered Form 4 sales (not buys) and no ROIC. Hypothesis: duration is real; recognition quality is not confirmed by skin-in-the-game.
    - Management & Culture [MC-7] · product vs matrix: 138 RFT, product/functional, far below ~5,000 ceiling. Hypothesis: scale-form is not the binding constraint.
    - Management & Culture [MC-6] · bureaucratic entropy: 138-person org is not decaying into matrix overhead; the attractor that bites is new-venture capital destruction on the next optionalities.
    - *Industry-Semis #6 · reverses back (added 2026-11-03, [[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]])*: Q1 FY27 GAAP GM 47.5% on anchor-dominated Sonoma volume is the opposite datapoint to the 'fires in REVERSE' read above. Hypothesis: the qualification gate does hold price. Disconfirm: Q2 FY27 GM back below ~42% as WLBI cells ship.
    - *Industry-Semis #19 · orders ≠ demand, now cutting the other way (added 2026-11-03)*: bookings fell to $46.7M from the $60.7M record and book-to-bill to ~1.4 from >3.5x while backlog still grew to $100.9M. The second derivative of orders has turned even as revenue converts.
    - *Industry-Semis #10 · anchor concentration re-fires on the Q1 FY27 10-Q (added 2026-12-03)*: Customer A 47.5% / Customer B 25.1% of revenue replaces the retired 88% figure. Hypothesis: these are two distinct AI customers on two insertions, so the binary is two half-sized anchors. Disconfirm: a filing or call that identifies them as one buyer.
    - *Industry-Semis #2 · qualification gate contested at the package step (added 2026-12-03)*: Titan HP production burn-in at SLT and Teradyne's $300M FormFactor stake (October 2026) confine the gate to the wafer insertion. Hypothesis: multi-die thermal physics keeps the wafer screen single-vendor. Disconfirm: an incumbent multi-wafer burn-in roadmap, or the merchant evaluation ending without an HVM order by mid-CY2027.
    - *Generalist [G-13] · reverse-DCF retires in its June form (added 2026-12-03)*: at ~11x EV / FY27 guide the price no longer needs ~$200M in FY28, but still capitalises ~59x the FY27 non-GAAP NI floor [est.], so the embedded expectation has moved from an outlier revenue ramp to growth continuing after the guided year.
    - Management & Culture [MC-1] · Gate 2 re-test (added 2026-12-03): the multiple reset named as a swing has occurred (~$4.37B → ~$1.77B). Hypothesis: the unbooked options are now priced near zero; untested until insider buying or a second production WLBI customer.
- **Disconfirming check**: All four model families converge bearish-on-conviction; per the READING PROTOCOL, convergence is the cue to disconfirm. Steelman/falsifiers: (a) the HIGH trigger is observable within weeks (a 2nd AI customer >$5M + GM >42% + FY27 guide ≥$80M in Q4 FY26 validates platform-not-customer and collapses the bear core); (b) the WLBI/CPO TAM is real ([[Theses/LITE - Lumentum]], [[Sectors/Photonic Metrology]]), only timing/capture contested; (c) SiPh converted to a real systems order (ahead of thesis); (d) the moat has empirically held since 2023. The single falsifying datapoint is a disclosed 2nd >$5M AI customer + GM recovery in Q4 FY26. Base rate the thesis must beat: pre-chasm equipment names crossing the chasm *on schedule* at a 4x-revenue ramp, low. Net: conviction is the vulnerability, not the TAM (HIGH→MEDIUM / 1-2% convex sizing). [MC-6]/[G-10] on this backfill: the Strong-fit claim is not being made; entropy is not the constraint at 138 people, and the new-venture destruction base rate is already visible in the SiC cycle plus insider selling into a priced AI/SiPh multiple; organisational conversion does not beat that base rate.
- **Evidence update (2026-07-09 batch-2 pass, web-tested)**: the stress-test convergence partially countered, partially deepened. *Countered*: SiPh diversification ran AHEAD of thesis: a SECOND SiPh customer (global networking/optical-transceiver leader, Mar 31) plus three SiPh order events in 4 months; H2 FY26 bookings **>$92M** vs $60–80M guidance (multi-order, no longer one spiky quarter; #19 caution softens); the record **$41M order (Apr 16)** predates the thesis yet is absent from it; valuation leg self-corrected -44% off the Jun 4 peak ($116.58→$65.38), dominated by mechanical Russell-reconstitution removal (Jun 27), not news. *Deepened*: the $41M and Feb orders are **Sonoma package-level burn-in from the SAME lead hyperscale customer**: concentration deepened AND the growth engine migrated to PLBI, more-competitive territory with a different margin structure than the FOX-XP/WaferPak moat (VLM layer verdict stays WEAK); customer-identity class effectively confirmed as hyperscaler-captive ASIC, the thesis's own CLOSE-trigger class; $60M ATM + ~$42.8M insider selling cluster at the top = the Risk-#8 supply overhang, realized. **Resolution is 5 days out: Q4 FY26 print Jul 14** (official PR): HIGH legs (2nd AI customer, GM >42%, FY27 ≥$80M; consensus already at $85M) vs the concentration footnote. Pre-commit: act on the print per the existing triggers, not the tape.

## Related Research

- [[Research/2026-10-15 - AEHR - Stress Test]] — portfolio monthly stress (2026-10-15)
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]

- [[Sectors/Photonic Metrology]]: Direct sub-cluster MOC (optical wafer-test / burn-in / metrology); AEHR is one of two Photonic Test Pure-Plays alongside FORM; competitive dynamics, ATE-incumbent acquisition optionality, and 6-inch InP wafer transition framing
- [[Sectors/Semiconductor Capital Equipment.md]]: Parent sector context, vendor map, AI/photonics enabler chain; AEHR listed in Tier 3 satellite allocation alongside FORM
- [[Research/2026-04-29 - AIXA VECO - MOCVD Revenue Exposure to InP Photonics Cycle - synthesis.md]]: InP photonics cycle, SEMICAP enabler chain placement
- [[Research/2026-03-10 - LITE - Gemini Photonics CPO Canvas.md]]: AEHR FOX-XP March 2026 follow-on order, 9x300mm wafer parallel test, CPO context
- [[Research/2026-03-09 - Photonics and CPO Investment Outlook.md]]: AEHR/FORM/TSEM/GFS asymmetric opportunity vs. already-bid laser/transceiver names
- [[Research/2025-11-25 - LITE - Silicon Photonics Supply Chain.md]]: AEHR WLBI systems being adapted for optical ICs
- [[Theses/LITE - Lumentum.md]]: CPO bottleneck, wafer-level optical test row in equipment supply chain
- [[Theses/FORM - FormFactor.md]]: Sister photonic-test pure-play; complementary positioning (AEHR burn-in / FORM probe), shared exposure to ATE-incumbent take-out optionality and CPO yield-closure chokepoint
- [[Theses/BESI - BE Semiconductor Industries.md]]: adjacent semicap with similar CPO/AI photonics exposure pattern
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 5 convex bet; HOLD Low→1-2% (WLBI non-substitutable >600W TDP; second AI customer disclosure is binary catalyst)
- [[Research/2026-05-26 - AEHR - Stress Test]]: Adversarial test: `conviction: high` unsupported (3-way conviction conflict); 5/7 bull assumptions 🔴; single-customer identity + WLBI moat-durability are the binary kill triggers
- [[Research/2026-06-26 - AEHR - Stress Test]]: Second adversarial test (mental-models-driven): HIGH still unsupported a month on; CEO "early innings / most ASICs not burnt-in" contradicts Insight #2; Value-Layer-Monopoly lens → WLBI is a real but *optional, non-mandatory* layer; 5/7 assumptions 🔴 (Insight #2 now management-contradicted; SiPh upgraded design-in→systems order)
- [[Research/2026-08-12 - AMAT LRCX KLAC AEHR - SpaceX Terafab Off-Grid Power - news]]: Terafab off-grid, long-dated WFE/test demand optionality
- [[Research/2026-08-13 - AEHR - 22M AI WLBI Follow-on Order - news]]

- [[Research/2026-08-13 - LITE COHR Optical Investing Round Two Names - deep-dive]]: Damnang L7 pick: FY27 $130–150M / $100.6M backlog; SiPh unmanned line + follow-on; holders' territory
- [[Research/2026-08-15 - AEHR - Stress Test]]: single AI customer remains binary; prior stress tests on file
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang Optical Round Two — AEHR Worth-paying-up (moat 3 / substance 1.8 vs ~65×); 2nd SiPh customer done; next trigger = repeat capacity from #2 or 3rd major SiPh (widens optical dollar pool)
- [[Research/2026-09-21 - 000660 AMAT LRCX - PhotonCap SK Hynix Four Packaging Paths - deep-dive]]: PhotonCap — Aehr named among globals: lead AI customer pulling burn-in from system to wafer level (cross-path test-intensity color)
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]] — DDR production burn-in crowded (Advantest, DI, UniTest, YIKC, TytanTest, SEICHITECH); UniTest HBM4 burn-in qualified — device-level, not WLBI
- [[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]] — Teradyne Titan HP production kW-class per-device burn-in at SLT/package level (6 Oct); targets post-package reliability stress for high-power AI silicon; no wafer-level or multi-wafer capability disclosed
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: SK hynix 4-of-8 HBM layer-group salvage (one bad group → sold as 4-high)
- [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]] — ~$6M follow-on Sonoma PLBI systems + BIMs + sockets from the lead hyperscaler for its second AI processor (CY27 ramp, volume expected above device 1); per-package multi-zone thermal control cited; FOX-XP WLBI "in discussion" for future generations

- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]] — Damnang Micron Taiwan PI: HBM die-value / W2W raises inspection & yield-management intensity — soft adjacency to pre-stack test value, not WLBI proof
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]] — Semi Doped 8 Oct: Aehr ~$6M Sonoma follow-on for next-gen AI processor burn-in — corroborates 10-08 primary filing; Sonoma≠WLBI unchanged
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]] — 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]] — Advantest Q2 FY2026: record quarter; FY guide raised (OP ¥967B, 51.9% margin, net profit ¥741.5B ≈ ¥1,020/sh [est.]); CY26 SoC tester market at top of range (~$11.5B), memory held at midpoint of $2.5–3.0B; >5,000 SoC systems/yr capacity in place, 10,000 'well ahead' of plan [Investing.com summary + prepared remarks]
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]] — Teradyne Q3 2026: revenue $1.306B (+70% YoY), record Memory test, Robotics profitable ($96M); Q4 guide $1.25–1.35B, non-GAAP EPS midpoint $2.10 vs Q3 $2.29 → H2 ≈ H1 (~$2.61B) on a three-quarter plateau [IR press release]
- [[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]] — AEHR Q1 FY27: $33.0M (+200% YoY), GM 47.5%/48.5%, bookings $46.7M (B2B ~1.4), backlog $100.9M ($109.3M eff.), FY27 guide $150M; new FOX-XP HVM evaluation customer (install early CY27); OCF −$3.1M [IR via StockTitan]
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]] — SEMIVISION policy essay: the 16nm curb moves control from chip specs to eligibility to use the manufacturing ecosystem (fab, packaging, HBM, cloud access); scarcity shifts to trusted, traceable, compliant capacity; freed TSMC capacity absorbed with a reallocation lag; framing on public reporting, no new data, Chinese revenue at stake not quantified.
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]] — SEMIVISION ficonTEC/HTSI: functional E-O test at steps 3 and 5, not burn-in; WLBI step 4 unchallenged
- [[Research/2026-10-13 - 6857 - FormFactor Teradyne 300M Strategic HBM Test Collab - news]] — Teradyne $300M strategic stake in FormFactor (12 Oct 2026); collaboration names HPC, advanced packaging, HBM and SiPh; no wafer-level burn-in product
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]] — Q3 FY26 call: 'most ASICs are not burnt-in', WLBI as an adoption curve
- [[Sectors/Semiconductor Test Equipment]] · [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] — test-sector and OSAT context (burn-in stays a post-package step at the OSAT layer through the CY27 hyperscaler ramp)
- [[Theses/6857 - Advantest]] · [[Theses/TER - Teradyne]] — ATE incumbents; Titan HP and the FormFactor stake are the encroachment to track
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$1.42B→~$1.71B (+20.2%); FCF Yield -0.5%→-0.4% (+0.10pp). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ~$1.41B→~$1.42B (+0.8%). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$1.77B→~$1.41B (-20.4%); FCF Yield -0.4%→-0.5% (-0.08pp). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$1.63B→~$1.37B (Δ-15.7). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$1.95B→~$1.63B (Δ-16.3). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$2.13B→~$1.95B (Δ-8.7). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$1.93B→~$2.13B (Δ10.2). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$2.08B→~$2.07B (Δ-0.5). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$2.42B→~$2.08B (Δ-14.0). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261022-012552)]]

### 2026-10-15
- [[2026-10-15]] | Stress test: confirmed sev 3 — Insight #2 narrowed to wafer-stage (Titan HP package burn-in; Sonoma≠WLBI); formal LOW unfired. [[Research/2026-10-15 - AEHR - Stress Test]] / [[Research/2026-10-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$2.89B→~$2.42B (Δ-16.1). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$3.21B→~$2.89B (Δ-9.9). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$3.16B→~$3.21B (Δ1.7). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$2.69B→~$3.16B (+17.4%). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20260924-011202)]]

- [[Research/2026-09-21 - 000660 AMAT LRCX - PhotonCap SK Hynix Four Packaging Paths - deep-dive]]: Burn-in timing color (system→wafer pull by lead AI customer) inside rising test-intensity map — conviction impact: unchanged (no AEHR bookings print)
### 2026-09-17
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$2.50B→~$2.69B. Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20260917-005712).md]]
### 2026-09-02
- Numbers refresh: 2 metrics updated, 2 material. Largest Δ: Market Cap ~$4.37B→~$2.50B. Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20260902-220034)]]
### 2026-04-29
- Initial thesis created. Conviction: medium — AI WLBI inflection real (Q3 FY26 bookings $37.2M, book-to-bill >3.5x, AI processors >35% mix), platform non-fungible inside 4-7yr competitive gap; offset by ~88% customer concentration, ~30-60x EV/sales, equipment lumpiness. Bull case requires second AI customer + SiPh systems revenue + GM recovery. /thesis run.
- Manual edit: Added [[Sectors/Photonic Metrology]] wikilink and [[Theses/FORM - FormFactor]] sister-thesis cross-reference to Related Research. Photonic Metrology sector created same day as a focused sub-cluster of Semiconductor Capital Equipment covering optical wafer-test / burn-in / metrology — AEHR and FORM are the sector's two Photonic Test Pure-Plays. Conviction unchanged.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags HOLD at 1-2% (genuine convex bet; platform validation in motion, 2nd AI customer binary) — sizing call; conviction unchanged (high).
- Stress test [[Research/2026-05-26 - AEHR - Stress Test]]: top vulnerability — `conviction: high` unsupported (frontmatter vs Summary "medium" vs 2026-05-24 rebalancing Tier-5/1-2% convex bet); 5/7 bull assumptions 🔴 (88% single undisclosed-identity customer, SiC −44% YoY drag, WLBI moat=qual-time not patent w/ Teradyne-Quantifi + ATE M&A live 2026-28, GM reset to 36.5%, $200M FY28 = 4x ramp unproven). Conviction weakened — reassess high→medium pending Q4 FY26 (Jun-Jul) customer/GM disclosure.

### 2026-05-26 (Addressed user callouts)
- Addressed user callouts: 1 fresh `[!question]` (moat durability vs Advantest/Teradyne) → new §Industry Context subsection "The engineering / physics moat — real, crossable, and economically contingent." Conclusion: moat is genuine engineering (architecture mismatch + full-wafer high-power contactor + sub-µm optical alignment) but not exotic physics; user's "too small to care about" read is ~half right (WLBI $200-400M niche vs incumbents' $5-7B franchises), and TAM scaling to $1-2B inverts the build/buy calculus (Teradyne-Quantifi 2023, Advantest-FORM HBM partnership = existing footholds). Reinforces the stress-test high→medium reassessment flag — moat is time-limited, not physics-absolute; conviction unchanged pending Q4 FY26. Aligns with existing [[Sectors/Photonic Metrology]] pinned-callout view — no /sync propagation needed.

### 2026-05-29
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]: Q3 FY26 numbers confirmed (bookings $37.2M, b2b >3.5x, backlog $50.9M, GM 36.5%, FY26 guide $45-50M). Nuance on Insight #2 — CEO: "most ASICs are not burnt-in," only ~half of AI accelerators, "early innings": WLBI is an adoption curve, not a present mandate (also = TAM runway). SiPh ahead of thesis (real systems order, not just design-in). Conviction unchanged.

### 2026-06-08 (Addressed user callouts)
- Addressed user callouts: 1 fresh `[!question]` (SiPh test subsegmentation + AEHR % capture) → new §Industry Context → "SiPh test value chain — where AEHR sits and what it captures" subsection. Conclusion: AEHR plays in 1 of 7 sequential SiPh test steps (wafer-level burn-in), captures ~100% of WLBI where adopted but only ~5-10% of total SiPh test value chain on blended-volume basis today; bull-case path expands to ~15-25% as hyperscale CPO HVM forces WLBI into qualification flow industry-wide. Probe (FORM, ~22-28%) and module test (Advantest / Teradyne / Keysight, ~22-28%) dominate run-rate spend — thesis is leveraged to the WLBI-adoption mix-shift, not to capturing dominant share of any one product's test spend. Reinforces "early innings" framing from 2026-05-29 CEO commentary (WLBI is an adoption curve). Conviction unchanged. Aligns with existing [[Sectors/Photonic Metrology]] customer-base composition framing (AEHR rides IDM laser-maker capex at WLBI step; FORM rides foundry capex at probe step); no /sync propagation needed — the value-chain analysis is AEHR-thesis-specific quantification, not a new sector-level insight.

### 2026-06-26
- Stress test [[Research/2026-06-26 - AEHR - Stress Test]]: HIGH conviction still unsupported a month after the 2026-05-26 flag — CEO's own "most ASICs not burnt-in / early innings" (per [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]) now contradicts Insight #2; 5/7 bull assumptions 🔴 — conviction weakened: reassess high→medium (convex-bet 1-2% sizing) before the binary Q4 FY26 print (Jun-Jul).
- Mental Models: populated §Mental Models (was empty scaffold) — applied [[Mental Models/Generalist - Overview]] + [[Mental Models/Industry - Semiconductors]] + [[Mental Models/Lens - Automation & AI Readiness]] + [[Mental Models/Lens - Value Layer Monopoly]]; #10 anchor-concentration, #13/#18 misclassification, #19 orders≠demand, #6 margin-mean-reversion-in-reverse, and VLM "optional, non-mandatory layer" all fire as conviction-reducers.

### 2026-07-09
- Mental models pass: batch-2 evidence sweep appended ## Mental Models update — SiPh leg ran ahead (2nd customer + 3 orders), H2 bookings >$92M multi-order, but record $41M order (absent from thesis) is PLBI from the SAME lead hyperscaler = concentration deepened + moat migrated to competitive package-level; -44% off peak was Russell-mechanical; conviction unchanged pending the Jul 14 Q4 FY26 binary — act on the print per existing triggers, not the tape.

### 2026-07-11
- Status change: conviction high → medium — vault-wide multi-agent valuation scoreboard: the $41M order is package-level burn-in from the same sole hyperscaler (deepened concentration into more-competitive PLBI territory), GM sits at 36.5%, and insiders sold ~$43M near the peak. Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-status 2026-07-11-063211)]]

### 2026-07-12
- Numbers refresh: 1 metric updated (0 material of those edited; FCF Yield flagged material but left unedited — qualitative original cell, format uncertain). Market cap -22.3% to ~$2.28B (share-price pullback since April print). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20260712-173752)]]

### 2026-07-12 (/numbers)
- Numbers refresh: 0 metrics changed (Market Cap re-rendered identical post-rounding); FCF Yield again flagged material (delta -26.5pp vs "Negative on FY26" qualitative cell) but left unedited — format uncertain, same as prior pass. Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20260712-184039)]]

### 2026-08-12
- [[Research/2026-08-12 - AMAT LRCX KLAC AEHR - SpaceX Terafab Off-Grid Power - news]]: Terafab is optionality not near-term AEHR catalyst — conviction unchanged.

### 2026-08-13
- [[Research/2026-08-13 - AEHR - 22M AI WLBI Follow-on Order - news]]: $22M follow-on FOX-XP WLBI from lead AI-processor customer (9×300mm, Taiwan OSAT, 6-mo ship) — production-ramp confirmation, still single-lead-customer concentration — conviction unchanged (medium).
### 2026-08-14
- [[Research/2026-08-13 - LITE COHR Optical Investing Round Two Names - deep-dive]]: FY27 guide $130–150M with $100.6M backlog crosses the $80M+ HIGH conjunct; SiPh follow-on + 4-system new customer touches $10M+ observable (size unstated) — flag-only, not a /status — conviction unchanged (medium).

### 2026-08-16
- Metrics synced: 24 figures across 7 sections. Cap ~$2.28B→~$4.37B; trailing EV/S ~30-60x→~85x (~28-33x on FY27 $130-150M); FY26 10-K concentration 26%/70% replaces the 88% current-state frame. Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-metrics-pass 2026-08-16-000858)]]

### 2026-08-18
- [[Research/2026-08-15 - AEHR - Stress Test]]: 88% one AI customer remains binary; prior stress tests on file — conviction unchanged (medium).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert; Gate 2 fail (AI/SiPh already in ~85x/story multiple after SiC bust). Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-06
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang — Worth-paying-up holders' territory; next optical-pool wideners are repeat #2 capacity or 3rd SiPh customer — conviction unchanged (medium).

### 2026-09-12
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]: PhotonCap Quantum Map does not score AEHR; only prior SiPh wafer-test Three Pillars adjacency (AEHR/FORM/KEYS) — no quantum revenue print; registered AI/GM/FY27 triggers untouched — conviction unchanged.

### 2026-10-04
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang — SiPh WLBI kicker stays live; every arch needs PIC wafer test + laser burn-in + BER; NPO/CPO multiply burn-in intensity — conviction unchanged (medium).

### 2026-10-06
- [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]]: mildly weakens optional Bull path #3 (HBM/memory WLBI as a fifth end market) — memory burn-in is already crowded (Advantest, DI, UniTest, YIKC, TytanTest, now SEICHITECH DDR RDBI; UniTest HBM4 burn-in qualified early 2026); these are device/package-level tools, not multi-wafer WLBI, so the core AI-processor thesis and the LOW trigger (incumbent WLBI roadmap) are untouched; "Advantest has not entered WLBI" still literally true — conviction unchanged (medium).

### 2026-10-07
- [[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]]: weakens Insight #2 — at package/device level the "incumbents cannot do high-power, long-duration stress" claim no longer holds; the moat shrinks to the wafer stage (FOX-XP pre-bond screen); strongest hit is the Sonoma/PLBI growth leg (Apr $41M, Feb orders), now contested by one tool for SLT + burn-in with Atlas portability; OQ#2 partly answered (burn-in roadmap at SLT, not WLBI); Risk #3 two-sided (burn-in becoming mandatory for AI parts, but the package-level substitute is named); LOW (native multi-wafer WLBI) not touched — near-miss flagged; MM Industry-Semis #2 gate contested at the package step — conviction unchanged (medium).

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: low weight — 4-of-8 salvage raises the value of knowing which layer group fails before stacking, a small positive for pre-stack stress/test [VB read, low confidence]; no burn-in content — conviction unchanged (medium).
- [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]]: supports the PLBI leg against the 10-07 Teradyne Titan HP read — the lead hyperscaler re-selected Sonoma a day after the Titan HP launch, on the same independent-thermal-zone feature; weakens Insight #2 (WLBI non-substitutable) again; OQ#1 durability improves, identity still unnamed, and "FOX-XP in discussion" with this hyperscaler opens a possible two-customer reading vs the August WLBI buyer [est.] — ask on the Q1 FY27 call; FLAG trigger touch: CLOSE volume conjunct evidence-touched away from CLOSE; HIGH (second AI customer >$5M — same customer) and LOW untouched; low-weight partial hit on the 10-07 surface Opp 5 falsifier (Sonoma-only order); concentration deepens — conviction unchanged (medium).

### 2026-10-10
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]]: soft adjacency — rising HBM die value and any W2W path make yield management 'extremely important' per PI expert; supports test-intensity framing without naming burn-in/WLBI — conviction unchanged (medium).
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]]: corroborates [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]] — confirmatory PLBI order flow; does not reverse Sonoma≠WLBI — conviction unchanged (medium).

### 2026-10-23
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: Nvidia's most detailed back-end disclosure (test 2×, KYEC/Singapore) never names burn-in or WLBI, so the AI-processor WLBI leg (Key Insight #2) stays unconfirmed rather than supported; no customer/bookings trigger touched — conviction unchanged.

### 2026-10-24
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: weak match — 22 Oct macro sell-off; no WLBI datapoint — conviction unchanged.

### 2026-10-29
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]]: No burn-in/WLBI mention in Advantest prepared remarks; capacity all to functional SoC/memory test — consistent with Insight #2, low signal (no Q&A) — conviction unchanged.
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]]: LOW leg (Advantest/Teradyne WLBI platform) not fired — no WLBI platform in the release; record Integrated Systems Test + 'wafer to data center' framing keeps SLT/burn-in encroachment open — conviction unchanged.

### 2026-11-03
- [[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]: Key Metrics refreshed (Q1 FY27 $33.0M, GM 47.5%/48.5%, bookings $46.7M, backlog $100.9M, FY27 $150M); Q4 FY26 GAAP GM corrected 40.6%→~42.6% [est.] and EV corrected to ~$1.82B (prior $4.27B inconsistent with net cash); Insight #5, OQ#5/#6, Catalysts, MM updated. Trigger touch (flag only): HIGH (a/b/c) 2 of 3 legs met, binding leg (a) second AI customer >$5M not met (new FOX-XP buyer is an evaluation cell); SiPh HIGH untouched; LOW not fired; CLOSE (bookings <$15M AND backlog <$40M) decisively not fired — conviction unchanged (medium).

### 2026-11-20
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]: WFE excludes test; no direct transmission — unchanged; conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]: test named as a leading indicator of AI supply constraints and a traceability requirement for test houses; no data and Aehr not named — low signal; conviction unchanged (medium).

### 2026-11-24
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]: confirms ficonTEC at step 5 and adds step 3; nothing on burn-in, LOW (b) and HIGH not touched — Related Research only — unchanged (medium).

### 2026-12-02
- Numbers refresh: 2 metrics updated, 1 material. Market cap ~$1.37B→~$1.77B (+29.3%); FCF yield -0.5%→-0.4%. Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 6 locations in 4 sections (all via refreshed Key Metrics table). Largest: EV/Revenue reconciled across 6 locations. Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-deepen-metrics-sync 2026-12-02-215119)]]
- Refreshed: body re-based on the Q1 FY27 call and 10-Q (Customer A 47.5% / B 25.1%, consumables 41%, FY27 GM guide ~48.5%), Insight #2 narrowed to the wafer stage after Titan HP and Teradyne's $300M FormFactor stake, Bull/Bear/Catalysts re-struck at ~$54, EV corrected to ~$1.67B — conviction impact: unchanged, margin and CLOSE objections cleared while two-customer concentration and unquantified SiPh persist.

### 2026-12-08
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Author long, calls AEHR asymmetric on systolic-array reliability burn-in need; no numbers (details deferred to 31 Dec post) — supportive, low data — conviction unchanged (medium).

### 2026-12-09
- Underwriting review: Q1 backlog and bookings rule out the dated CLOSE case; customer diversity still determines platform value — conviction unchanged.

### 2026-12-31
- Numbers refresh: 1 metrics updated (1 FMP), 0 material. Largest Δ: Market Cap ~$1.71B→~$1.52B (-10.9%). Snapshot: [[_Archive/Snapshots/AEHR - Aehr Test Systems (pre-numbers 20261231-013433)]]
