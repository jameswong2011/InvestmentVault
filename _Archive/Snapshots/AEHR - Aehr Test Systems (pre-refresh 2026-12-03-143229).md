---
publish: false
date: 2026-04-29
tags: [thesis, semiconductors, semiconductor-capital-equipment, AEHR]
status: active
conviction: medium
sector: Semiconductor Capital Equipment
ticker: AEHR
source: Q3 FY2026 earnings (April 2026) + market data + sell-side coverage
key_metrics_last_refreshed: 2026-12-02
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

AEHR is mispriced as a SiC-burn-in pure play in the middle of a forced re-classification into a multi-end-market wafer-level test platform. Q3 FY2026 (April 2026) crystallized the transition: revenue collapsed 43.7% YoY to $10.3M as the SiC cycle drained the legacy backlog, but bookings hit $37.2M (5x QoQ, book-to-bill >3.5x) on a then-record $50.9M effective backlog, with AI processor customers then >35% of the book and a hyperscale silicon photonics design-in landed in March 2026. FY26 printed $50.0M; FY27 is guided $130-150M (2.6-3.0x) on $100.6M effective backlog. Sell-side already discounts "SiC recovers". The non-consensus claim is that AEHR's FOX-XP installed base, optimized for high-power (3,500W/wafer) and high-parallelism (9x300mm) burn-in, is the only commercially deployed wafer-level burn-in (WLBI) platform that scales to AI accelerator and CPO test bottlenecks before Advantest/Teradyne build native WLBI capacity. The platform is non-fungible inside that window. Conviction is medium: the inflection is real and the $130-150M guide is signed against backlog, but FY26 10-K still puts 70% of revenue in the top five (largest 26%), the stock is ~34x EV/sales on printed $50.0M and ~11x on the $150M upper end of that FY27 guide, and equipment lumpiness precludes high conviction until at least two more concentrated wins disperse the mix.

## Key Non-consensus Insights

**1. The "SiC pure play" framing is two product cycles stale.** Street has moved off the $29.50–$68 book (consensus now ~$137, Hold) but the SiC-cycle frame still lingers versus the printed mix. FY26 was ~95% non-EV-SiC; FY27 mix is guided ~70% AI / 15-20% SiPh / remainder power, versus FY24 when SiC was ~80%+. Each new design-in (AI accelerator, GaN auto, silicon photonics, HBM-adjacent) compounds because FOX-XP is hardware-locked: once a customer qualifies the platform for their part, switching costs are 12-18 months of re-qualification. The tape can still treat this as one cycle and one customer category; the platform now spans four, and management is signaling a fifth (HBM/CoWoS) in the FY27 pipeline.

**2. WLBI is structurally non-substitutable for AI accelerators above ~600W TDP, and Advantest/Teradyne don't have it.** The reason Advantest and Teradyne (combined ~80% ATE share) haven't moved into burn-in isn't strategic neglect: their handler-based functional test platforms cannot deliver the simultaneous high-power, long-duration, multi-DUT thermal stress required to weed out infant-mortality defects in 700W+ accelerators. Once an NVIDIA Rubin or AMD MI400-class part hits the field with a 1-in-1000 latent defect rate, the data center economics force WLBI upstream of package test; the ~$15K-$25K per-wafer test cost is trivial against a $40K accelerator and the downstream AOC network impact of mid-life failures. AEHR has been selling this exact value proposition since 2023 and finally has an anchor AI customer ($14M Feb 2026 follow-on order). The competitive moat is the 4-7 year R&D and qualification gap any new entrant faces, against an installed base that's already shipping, not IP.

**3. Silicon photonics WLBI is the asymmetric kicker the market is undervaluing because it hasn't hit the income statement yet.** The March 2026 silicon photonics design-in (described as "global networking leader"; Marvell, AVGO, or Cisco are the realistic candidates) is the first hyperscale CPO/SiPh customer to commit to wafer-level optical-electrical test. CPO ramps with NVIDIA Rubin Ultra (2027) and AMD's networking pivot will require WLBI for laser-on-die yield management because optical KGD failure rates at the package level are economically unacceptable. AEHR's FOX-XP modification for optical I/O test (versus the standard electrical-only configuration) is a 12-month engineering effort that no competitor has publicly initiated. If CPO volumes follow the bull case from the [[Research/2026-03-09 - Photonics and CPO Investment Outlook.md]] note, AEHR captures $20-40M of incremental TAM by FY28 from this single customer alone.

**4. Customer concentration is the obvious bear point and also the wrong one to focus on.** The thesis carried ~88% as Q3 FY26 one-customer concentration; the FY26 10-K printed 26% / 14% / 11% (top five 70%), and the Q3 10-Q had Customer A at 42.1%; last year's P&L is not an 88% single-name cliff. The live risk is FY27 re-concentration: the Aug 2026 $22M FOX-XP follow-on is the same unnamed lead AI-processor customer. Identity is still undisclosed. NVIDIA remains top-of-bull; a hyperscaler captive remains bottom-of-bull. The 10-K answered the number, not the name.

**5. The valuation was uncomfortable; price, not the guide, has done most of the correcting.** At ~$54 after the Q1 FY27 print and the drawdown that followed (~$1.77B cap, ~$1.68B EV net of $105.1M cash [est.]), EV/sales is ~11x on the $150M FY27 guide, against ~28–33x when this insight was written. The FY28 framing ($200M at ~15x ≈ $3.0B EV) now sits above the tape rather than behind it, so the reverse-DCF no longer needs the outlier ~$200M FY28 case ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]). Discipline check: the multiple still breaks if AI WLBI design-ins stall at the lead customer or Advantest announces native WLBI; both remain observable. Bookings deceleration (book-to-bill ~1.4) is the live reason the tape de-rated.

## Outstanding Questions

**1. What is the identity and durability of the lead AI processor customer?** The FY26 10-K answered the number (largest 26%; three names 26% / 14% / 11%; top five 70%) and not the name. The investment case still rests on that unnamed lead AI-processor design pipeline: the Aug 2026 $22M FOX-XP follow-on is the same customer. NVIDIA, AMD, and the major hyperscalers (Google TPU, AWS Trainium, Microsoft Maia, Meta MTIA) each have radically different volume trajectories and burn-in adoption curves. NVIDIA at 70% data center GPU share is the top-of-bull outcome; a single hyperscaler captive is bottom-of-bull. Next answer event is a named disclosure, not another concentration footnote.

**2. Has Advantest or Teradyne committed (publicly or in customer conversations) to a native WLBI roadmap?** AEHR's competitive moat is the 4-7 year qualification gap. If either incumbent announces a WLBI-capable platform with a 2027-2028 GA target, the moat narrative compresses immediately. Watch Advantest IR commentary at SEMICON Japan 2026, Teradyne's 2027 CapEx and product roadmap call, and any partnership announcements with Onto Innovation, FormFactor, or KLAC (the probe-card and inspection vendors most likely to bridge into burn-in).

**3. What is the realistic SiPh/CPO ramp timing and AEHR's unit economics on optical-test FOX-XP configurations?** The March 2026 design-in is now inside a FY27 mix guide of 15-20% SiPh (~$20-30M on $130-150M); some of the 12-18 month lag is pulled into the current year. Hyperscale CPO volumes still likely don't fully ramp until 2027-2028 (NVIDIA Rubin Ultra). Question for management: what ASP delta vs. standard FOX-XP, and how much of the 15-20% is already in the $100.6M backlog vs. still forecast?

**4. Why is the SiC weakness lasting longer than the 2024 management framing implied, and what does that say about AEHR's read on its end markets?** Yole Group now sees SiC weakness extending through 2027-2028 versus AEHR's earlier framing of a 2026 recovery. Either AEHR misread its lead customer's destocking, or EV demand is structurally slower than the 2022-2023 run-rate implied. The answer matters for AI/SiPh/GaN forecast credibility: if management is overestimating cycle recoveries on the upside in adjacent markets, the bookings narrative weakens.

**5. Can the gross margin profile hold as the customer/product mix shifts?** FY26 GAAP GM printed 35.3% (Q3 36.5%; Q4 ~42.6% on the Q1 FY27 release's comparative column, not the 40.6% previously recorded [est.]). Q1 FY27 then printed 47.5% GAAP / 48.5% non-GAAP on a quarter dominated by Sonoma volume for the same anchor, back inside the 45–50% history ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]). One quarter is not a trend, but it weakens the permanent-price-concession reading (Feb $14M + Aug $22M follow-ons). Q2 FY27 tests whether 47–48% holds as WLBI cells ship. The answer still determines whether AEHR is a 25%+ FCF margin business at scale or a 12-15% one, which differs by ~2x in terminal value.

**6. What is the path to operating leverage given the small revenue base?** Partly answered 2026-11-03: Q1 FY27 revenue rose 200% YoY while non-GAAP opex rose 31% YoY and 4% QoQ ($7.8M), for a ~25% non-GAAP operating margin [est.] on a ~$132M annualised run-rate ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]). The FY27 guide of $150M at ≥20% non-GAAP NI (≥$30M) implies only ~17.6% across Q2–Q4 [est.]: either cushioning for mix and opex, or Q1's tax benefit flattering the comparison. Watch hiring cadence and DSO (~73 days [est.]) while the ramp is funded from the balance sheet (Q1 OCF −$3.1M).

**7. How should the position be sized given the optionality structure?** The thesis is asymmetric: a small position with binary AI/SiPh ramp validation. 50bp-100bp position with adds on ramp evidence (second AI customer, SiPh systems revenue, HBM win) versus 200bp+ initial position with averaging down on cycle weakness. Sizing question depends on portfolio's existing semicap exposure (LRCX, KLAC, AMAT in [[Sectors/Semiconductor Capital Equipment.md]] thesis basket).

## Business Model & Product Description

AEHR sells wafer-level burn-in (WLBI) systems and consumables to semiconductor manufacturers and IDMs. The core platform is the **FOX-XP** (multi-wafer, up to 9 wafers in parallel for 300mm) and **FOX-NP** (single-wafer, lower-throughput entry tier). A WLBI system stress-tests every die on a wafer simultaneously by applying voltage and elevated temperature for hours-to-days, weeding out infant-mortality defects before the wafer is diced. The economic value is yield management at the field-failure tail: for high-value or high-reliability applications (automotive, AI accelerators, networking), the cost of WLBI ($15K-$25K per wafer) is far below the cost of one in-field failure.

**Product mix** (estimated from disclosures):
- Systems revenue (FOX-XP/FOX-NP): ~70-75%, equipment sale, lumpy, high gross margin (50%+ at volume)
- Consumables (WaferPak™ test contactors, DiePak™ for singulated die): ~20-25%, recurring per-wafer revenue, locked to installed base, durable
- Service/upgrade: ~5%, installed-base maintenance and capacity expansion kits

**Revenue is best segmented by end market**, not by reported segment:

| End Market | Q3 FY26 share (est.) | Driver | TAM trajectory |
|---|---|---|---|
| AI processors | >35% | Hyperscale accelerator burn-in for >600W TDP parts | Expanding fast (lead customer Feb 2026 $14M follow-on) |
| Silicon photonics | <5% (design-in only) | CPO yield management for hyperscale optics | Ramps 2027-2028 |
| SiC (EV power) | ~30-40% | EV inverter SiC MOSFET reliability test | Cycle-weak through 2027-2028 |
| GaN (auto + RF) | ~5% (first order) | EV onboard chargers, RF | Early innings |
| Memory/silicon photonics-adjacent | ~5-10% | Opportunistic | Speculative |

**Analogy**: AEHR is to wafer-level burn-in what ASML is to EUV: a single dominant equipment vendor in a specialized step where the cost of substitution is platform requalification. The difference: AEHR printed $50.0M in FY26 (guided $130-150M FY27) vs. ASML's ~$30B, and AEHR's "EUV moment" is now a guided 2.6-3x year, not just early-innings bookings.

**Management**: CEO Gayn Erickson (since January 2012; 35+ years prior at HP's Automated Test Group; deeply technical, treats the platform as a portfolio bet not a SiC bet); CFO Chris Siu (June 2023). Management has been explicit about diversifying off SiC since 2023, and the Q3 FY26 print validated the diversification claim.

## Industry Context

**Where AEHR sits in the semicap value chain**: WLBI is a niche between wafer probe (ATE handlers: Advantest, Teradyne) and final package test. Probe is ~$5-7B annual market; final test is ~$5-6B. WLBI is $200-400M today, but every credible AI/CPO bottoming-out scenario has it growing to $1-2B by 2030. AEHR has the only deployed multi-wafer high-power (3,500W/wafer) platform; no public competitor offers >2-wafer parallelism above 600W TDP.

**Competitive landscape**:

| Player | Position | Moat |
|---|---|---|
| **AEHR** | Sole commercial WLBI platform at scale for high-power AI/SiC/SiPh | Installed base + 4-7yr qualification gap |
| Advantest | ATE incumbent (~50% ATE share) | Functional test, no WLBI offering |
| Teradyne | ATE incumbent (~30% ATE share) | Functional test, no WLBI offering |
| FormFactor (FORM) | Probe cards + cryo test (memory-adjacent) | Strong in HBM probe; not WLBI |
| Cohu | Handlers + inspection | Adjacent, no high-power burn-in |
| InTest | Thermal test, vacuum chambers | Sub-scale; component supplier |

**Pricing power dynamics**: AEHR's pricing power is asymmetric across the customer base. With the lead AI customer (FY26 largest 26%; top five 70%), pricing power is constrained: that customer still drives the FY27 bookings ramp (Aug $22M follow-on) and could pressure ASPs. With smaller customers (GaN auto, SiPh), pricing power is high because AEHR is the only validated vendor. Management's challenge is to keep the 10-K mix (three customers already >10%) from re-collapsing into one AI name as FOX-XP capacity ships.

**The engineering / physics moat — real, crossable, and economically contingent**

The moat is genuine engineering, not exotic physics, which makes it time-limited, and the "too small to bother with" read is roughly half the reason Advantest and Teradyne aren't here.

*Why incumbents can't repurpose existing machines.* The V93000 (Advantest) and UltraFLEX (Teradyne) are built for functional/parametric test: high-speed digital patterns (multi-Gbps SerDes, pattern-in/pattern-out) verifying a chip works at speed, one-to-few devices at a time, seconds to minutes, through a pick-and-place handler. WLBI is the inverse physical process: sustained DC bias + 85-150°C held for hours-to-days across every die on a full wafer at once, using Arrhenius acceleration to force out infant-mortality defects. A V93000 cannot be reconfigured into a wafer-level burn-in oven; it is a different machine. This architectural separation, not IP, is the first-order barrier.

*The three things that are actually hard:*

| Barrier | What it is | Why it's hard | How it's crossed |
|---|---|---|---|
| Full-wafer contactor (WaferPak) | Simultaneous electrical (+ optical) contact to every die across 300mm, held through hours of thermal cycling | Contact-force uniformity, CTE matching, current density at high power, contactor life over thousands of touchdowns — a thermo-mechanical / materials problem, not a patent | 2-4yr cold build; one deal if an incumbent buys AEHR or the contactor IP |
| High-power thermal uniformity | Deliver + dissipate kilowatts (3,500W/wafer SiC; 600W+/die AI) while holding junction temp to ±few °C | Arrhenius is exponential in temperature, so uniformity sets screen quality; thermal-runaway risk on power devices | Engineering, not invention |
| Optical co-stimulus + sub-µm alignment (photonics only) | Couple light in/out of every die during the thermal soak | Single-mode core 9µm, coupling tolerance <2µm, alignment must hold across the temperature sweep — the "5-10yr optical co-development" leg | Hardest barrier; AEHR's deepest lead |

*None of it is uncrossable.* The vault's own [[Sectors/Photonic Metrology]] position (pinned callout, Apr 2026): "FOX-XP physics is not exotic and a determined Teradyne organic build is technically possible." AEHR's real edge is accumulated, customer-funded, embedded engineering (the contactor IP, the alignment know-how, and the process-of-record qualified into each customer's flow (12-24 months per customer to displace)), not a physics wall. The "4-7 year qualification gap" cited in Insight #2 is the cold-start *build* path; it carries no vault source, and an acquisition collapses it to a single deal.

*Why the user's framing is the right risk.* WLBI was a $200-400M niche against the incumbents' $5-7B functional-test franchises, too small to clear their build hurdle, and burn-in had been a commoditized, shrinking business (Aehr was near-bankrupt sub-$50M through 2014 when DRAM parallel-test collapsed). The moat was as much neglect as engineering. As AI + CPO drag WLBI toward $1-2B by 2030, the calculus inverts, and the bridges already exist: Teradyne owns Quantifi Photonics (2023); Advantest co-develops wafer-level HBM test with FormFactor. Neither is WLBI, but both are footholds plus the partnership template. The moat therefore holds only inside a closing window: durable while the TAM stays sub-critical and AEHR's install base + embedded IP stay ahead, eroding the moment photonics makes the market worth attacking. This is the 🟡 "incumbents stay out" assumption in [[Research/2026-05-26 - AEHR - Stress Test]] and the Bear Case's re-rate-to-$30-on-announcement risk, viewed from the engineering side.

**SiPh test value chain — where AEHR sits and what it captures**

AEHR plays in exactly one of seven sequential SiPh test steps, wafer-level burn-in, capturing ~100% of that step where adopted but only ~5-10% of the total SiPh test value chain on a blended-volume basis today. The slice expands disproportionately in the CPO HVM bull case.

| Step | What it does | Dominant vendors | AEHR role | ~Share of SiPh test value |
|---|---|---|---|---|
| 1. Epi / substrate qualification | Incoming-wafer in-spec check before PIC fab | Yokogawa, Keysight OSAs run at IQE / Sumitomo / Freiberger | None | ~2-4% |
| 2. In-fab process control | Overlay, CD metrology, defect inspection during PIC fab | KLA, Onto, Camtek | None | ~10-15% |
| 3. Wafer-level functional probe | Room-temp wavelength sweep, modulator response, photodetector responsivity — KGD pass/fail | **[[Theses/FORM - FormFactor]]** (electrical + optical probe cards, ~31% global probe-card share); MPI Corp; Keysight test electronics | None — FORM's territory | ~22-28% |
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
- **AI compute thermal envelope** is forcing test methodology change. Pre-2023 GPUs ran 300-400W; Hopper (H100) is 700W; Blackwell B200 is ~1000W; Rubin/Rubin Ultra targets 1200W+. Functional probe alone cannot characterize reliability at these power densities. WLBI becomes mandatory.
- **CPO and SiPh integration**: laser yield at the wafer level is the long-pole problem in CPO commercialization. Optical KGD requires optical-electrical co-test, which today only AEHR has demonstrated with a deployed customer.
- **Automotive Si-IC reliability standards** (AEC-Q100/Q104) are tightening as ADAS/ADS adoption requires zero-defect ICs. WLBI is increasingly part of the qualification flow even for non-power-semi parts.

See [[Sectors/Semiconductor Capital Equipment.md]] for full sector context: AEHR is positioned as a "test-cycle leverage" name in the photonics/AI enabler basket alongside FormFactor.

## Key Metrics

| Metric | Value | Notes |
|---|---|---|
| Market Cap | ~$1.77B | At ~$54.02 (2 Dec 2026 refresh) × 32.66M shares [est.]; was ~$59 after hours on 2 Nov 2026 (close $51.47); 52w high $147.40 |
| EV | ~$1.82B | Market cap less $105.1M cash, equivalents and restricted cash (25 Sep 2026); no debt line on the Q1 FY27 balance sheet [est.]. Corrected 2026-11-03: the prior ~$4.27B was inconsistent with net cash |
| 52-week range | $16.38–$147.40 | Massive re-rating on AI WLBI design-ins |
| EV/Revenue (FY27 guide) | ~12x | On the $150M FY27 point guide [est.]; ~34x on FY26 $50.0M printed. This thesis was written at ~28–33x FY27 |
| EV/Revenue (FY28E bull) | ~9x | If revenue ramps to $200M [est.]; the tape no longer prices the ~$200M FY28 case as central |
| Revenue (Q1 FY27) | $33.0M | Record; +200% YoY, +75% QoQ (Q4 FY26 $18.8M); Street $26.8M. Q3 FY26 was $10.3M |
| Revenue (FY27 guide) | $150M | Point guide raised from $130–150M (2 Nov 2026); FY26 printed $50.0M; implies ~$39M/qtr for Q2–Q4 [est.]; non-GAAP NI ≥20% of revenue |
| Bookings (Q1 FY27) | $46.7M | Book-to-bill ~1.4, down from >3.5x in Q3 FY26; Q4 FY26 record $60.7M; ~$8.4M booked 26 Sep–1 Nov [est.] |
| Backlog (Q1 FY27) | $100.9M | $109.3M effective at 1 Nov; covers ~86–93% of the remaining FY27 guide [est.]. Prior: $80.6M / $100.6M effective (Jul 14) |
| Gross Margin (Q1 FY27) | 47.5% GAAP / 48.5% non-GAAP | Back inside the 45–50% historical band. Q4 FY26 ~42.6% GAAP [est.: $8.0M / $18.8M from the Q1 FY27 release comparative column; supersedes the 40.6% previously recorded]; FY26 35.3%; Q3 FY26 36.5% |
| FCF Yield | -0.4% | Path to non-GAAP profitability in Q4 FY26 |
| Operating Cash | Negative on working capital | Q1 FY27 OCF −$3.1M on $7.2M net income (AR +$10.7M, inventory +$9.0M); cash $105.1M (from $116.5M) after $4.5M RSU withholding; DSO ~73 days [est.] |
| Customer concentration (Q3 FY26) | ~88% | Q3 thesis figure; FY26 10-K 26%/14%/11%, top 5 70% (Q3 10-Q Customer A 42.1%) | Q1 FY27 release discloses no concentration figure. |
| Sell-side targets | $29.50 (Stifel Hold) — $62-68 (Buy) | Street now ~$137 consensus (high $175 / low $110); Hold — the $29-68 book is stale |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (SiC/GaN/AI/SiPh WLBI is a real feed); Gate 2 fails: after the SiC bust the remaining photonics/AI optionality is already in a story multiple (~$4.37B, ~85x FY26 / ~28–33x FY27; Street ~$137). Grade on VLM / Industry-Semis #10/#13. Public artifacts are thin. [MC-2] Erickson CEO since Jan 2012 (14.6yrs); founder Posedel chair since 1977; single-class; Aug 28, 2025 DEF 14A Erickson 1.4% / Posedel 1.8%; FY25 CEO $3.43M, Jul 2024 PRSUs on cumulative "certain-markets" revenue to May 31, 2026 (no ROIC), profit-bonus $0; Form 4s are clustered sales not buys (Erickson 152,824 sh Apr 10, 2026 @ ~$70.58; 40,000 Aug 12, 2026 @ ~$131). [MC-7] 138 RFT May 29, 2026, well below the ~5,000 ceiling. [MC-6]/[G-10] not beaten: SiC already destroyed capital and the next optionalities are priced while insiders sell. Swing: clustered open-market buys, or a multiple reset that reopens Gate 2.

## Bull Case

The bull case is a re-rating, not a steady-state DCF.

**Mechanism**: The AI WLBI design-in pattern compounds. The lead customer's Feb 2026 $14M follow-on validates the platform; a second AI customer (likely a non-NVIDIA hyperscaler captive) commits in FY27; the SiPh design-in converts to systems revenue in late FY27/early FY28; HBM/CoWoS WLBI wins emerge. By FY28, AEHR runs at $200M+ revenue with 50%+ gross margin and 25-30% operating margin, generating $50-60M of operating income. At a 25-30x P/E (in line with high-quality semicap during growth phases), the equity is worth $4-5B, 35-70% upside from current $2.94B with significant optionality on the SiPh ramp.

**Specific drivers**:
1. Second AI customer commits: moves customer concentration <70%, validates platform-not-customer narrative
2. SiPh converts to systems revenue: adds $20-40M annual run rate
3. HBM/CoWoS WLBI win: opens memory test as a fifth end market (~$300-500M TAM by 2030)
4. Gross margin recovers to 45%+ as volume ramps: operating leverage drops cleanly to bottom line
5. Equipment cycle visibility extends to 4-6 quarters of forward bookings: multiple compression risk falls

**Valuation framework**: $4-5B equity / ~35M shares = $115-140/share. Current $86.91. ~30-60% upside on bull case execution by FY28.

## Bear Case

The bear case is twofold: cycle compression and competitive dilution.

**Mechanism (cycle)**: SiC weakness persists into 2028 (Yole base case). The lead AI customer doesn't follow through with a third order in FY27, either because their internal yield improved (less burn-in needed) or because they switch to an in-house solution. SiPh design-in stalls in qualification (CPO TAM smaller or later than bull case). GaN never scales. Revenue plateaus at $50-60M for 2-3 years. The 30-60x EV/sales multiple compresses to ~10x sales as the growth narrative breaks, implying ~$500-600M equity value or ~$15-20/share, 75-80% downside.

**Mechanism (competitive)**: Advantest or Teradyne announces a partnership with a probe-card vendor (FormFactor or Onto) to deliver a WLBI-capable platform with a 2028 GA. Even if the product is 2-3 years from production, the moat narrative compresses immediately. The stock re-rates to ~$30 (consensus Hold target) as the platform's terminal value is reassessed.

**What does the world look like where this loses money**: The lead AI customer is revealed to be a captive hyperscaler (e.g., Google TPU) with limited volume scaling beyond 2027. SiPh fails to commercialize at scale before 2030. Q1 FY27 (Sep 2026) bookings come in at <$10M (below the $30M+ implied trajectory). Stock falls to $20-30 range, and the multi-year story is reset.

**Specific risks driving the bear**:
1. Customer concentration realizes as a tail event: single customer pulls back, revenue drops 50%
2. Advantest/Teradyne move (publicly or in negotiations) breaks the moat
3. SiPh cycle slips 1-2 years vs. bull timeline
4. Equipment lumpiness creates a 2-3 quarter air pocket between SiC cycle end and AI ramp

## Catalysts

**Near-term (next 6-12 months)**:
- **Q4 FY26 earnings (June-July 2026)**: Customer disclosure, gross margin recovery trajectory, FY27 booking visibility. Expected revenue $14-20M; bookings >$25M would extend the trajectory.
- **FY27 guide (Q1 FY27 print, September 2026)**: First explicit FY27 revenue framing. Bull case requires $80-100M FY27 guide.
- **SiPh customer first systems revenue (late 2026 / early 2027)**: Conversion of design-in to dollar revenue is the bull-case validation.
- **Second AI customer announcement**: Most material single catalyst for de-risking concentration.
- **SEMICON West / SEMI Test conferences (July 2026, December 2026)**: Industry signaling of WLBI competitive moves.

**Medium-term (12-24 months)**:
- **NVIDIA Rubin / Rubin Ultra production ramp (2027)**: If WLBI demand materializes from NVIDIA itself (vs. through hyperscaler captives), TAM expands materially.
- **CPO commercialization at hyperscale (2027-2028)**: SiPh WLBI revenue ramp.
- **HBM test win**: Memory WLBI validation, opens new end market.

**Negative catalysts**:
- **Advantest/Teradyne WLBI announcement**: Moat compression event.
- **Lead customer revenue cliff (FY27)**: Concentration risk realization.
- **SiC cycle extension into 2028+**: Validates Yole bear case.
- **CPO volume disappointment**: Compresses SiPh thesis.

- **Optical dollar-pool wideners (Damnang Sep 2026):** Second major SiPh customer already confirmed; next map-promote triggers are repeat capacity from customer #2 or a third major SiPh production customer — not "get a second customer" ([[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]).
- **New FOX-XP WLBI evaluation customer (added 2026-11-03)**: a "major supplier of AI accelerators, CPUs, and network processors" bought one fully configured FOX-XP cell for HVM evaluation at a Taiwan OSAT; install early CY2027, production decision "several months" after validation. This is the dated path for the HIGH trigger's binding leg (second AI customer >$5M), which cannot fire before ~mid-CY2027 on this timeline ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]).
- **SiPh order before end-CY2026 (HIGH-leg window)**: the Q1 FY27 release lists silicon photonics only among end markets, with no order, shipment or revenue figure, two months before the window closes ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]).


## Risks

**Thesis risks (investment case is wrong)**:

1. **Customer concentration → revenue cliff**: FY26 10-K largest customer 26%, top five 70% (Q3 10-Q Customer A 42.1%; the 88% figure is stale). A single-name pullback is no longer an automatic 50%+ two-quarter wipe on last year's P&L, but FY27 bookings remain lead-AI-heavy ($22M Aug follow-on from the same unnamed processor customer).
2. **Advantest/Teradyne competitive entry**: WLBI moat is qualification time + installed base, not patent. A partnership announcement (incumbent + probe-card vendor) compresses the moat immediately even before product ships.
3. **AI WLBI demand is one-cycle, not structural**: If hyperscalers solve infant-mortality at the design or process level (e.g., better DFM, in-fab burn-in, package-level test improvements), WLBI demand normalizes after the Rubin generation.
4. **SiPh design-in stalls**: The March 2026 design-in is one customer at one stage. Conversion to systems revenue is not guaranteed; CPO commercialization timeline could slip.
5. **Gross margin permanent reset**: If lead AI customer extracted pricing concessions to win volume, GM may not recover to historical 45-50%, reducing terminal margin profile.

**Position risks (thesis right, stock down)**:

6. **Multiple compression on macro/rates**: ~34x trailing / ~11x FY27 EV/sales sits below the old 30-60x FY26E range on a forward basis, so rate sensitivity is lower than at the prior ~85x trailing, though a 100bp rate move can still compress the multiple 20-30% even with the $130-150M guide intact.
7. **Equipment lumpiness creates negative-gamma quarters**: $10M revenue quarter on top of $37M bookings quarter is the pattern. Small caps with revenue volatility get punished disproportionately by quant flows.
8. **Insider/secondary supply**: At ~$54 / ~$1.77B (52-week high $147.40, ~63% below it and ~38% below the April $86.91 print), insider selling or a second raise after the ~$60M ATM remains a near-term risk, and a raise at this price is more dilutive per dollar than at the ~$134 prior peak.
9. **Index/ETF mechanical risk**: AEHR's small float and rapid market cap expansion create entry risk for index funds that drives volatility.

## Conviction Triggers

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
## Log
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
