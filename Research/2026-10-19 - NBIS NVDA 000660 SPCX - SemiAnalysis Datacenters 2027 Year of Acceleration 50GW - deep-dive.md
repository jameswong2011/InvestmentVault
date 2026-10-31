---
date: 2026-10-19
tags: [research, Neoclouds, Compute-AI, Datacenter-Power, DRAM-HBM, NBIS, NVDA, '000660', SPCX, TSM, MU, CRWV, VRT, BE, datacenter-buildout]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://newsletter.semianalysis.com/p/datacenters-2027-the-year-of-acceleration'
source_type: deep-dive
propagated_to: ['NBIS', '000660', 'NVDA', 'TSM', 'SPCX', 'LRCX', 'AMAT', 'KLA', 'BE', 'VRT', 'CRWV', 'ORCL']
---

# Datacenters 2027: The Year of Acceleration, +50GW in a Single Year

## Thesis Delta

The bear consensus on the 2027 buildout, voiced by Brad Gerstner on All-In as a ~25 GW 'hunch' and quantified by Jefferies/Aterio at 18 GW of North American additions (see [[Research/2026-10-17 - NBIS SPCX - Datacenter Buildout Forecast Census Jefferies Aterio - news]]), still treats shells, power and labour as the binding constraint, so it reads 2027 as the year the build falls short of the chips; SemiAnalysis's Datacenter Industry Model implies the reverse ordering, with 51.2 GW of global ex-China IT capacity added in 2027 (39.4 GW of it already operational or under construction), ~$1.36T of binding lease value signed in 1Q–3Q26, and the shortage flipping from shells to silicon so that the world carries a ~9.7 GW shell surplus by Q4 2028 because HBM bit supply grows only +27% in 2027 and no new memory fab contributes before 2028. For our book the delta is a migration of scarcity rent: it strengthens the memory and leading-edge leg ([[Theses/000660 - SK Hynix]], [[Theses/TSM - Taiwan Semiconductor]]) and caps [[Theses/NVDA - Nvidia]] units at the silicon rather than the datacenter, while it turns the 'we can energise MW' moat that underwrites Full-weight [[Theses/NBIS - Nebius Group]] (and the campus-scarcity value behind [[Theses/SPCX - SpaceX]]) into a depreciating advantage from 2028, when powered shells stop being scarce. No conviction trigger fires; flags only, conviction and status unchanged.

## Summary

SemiAnalysis (Jeremie Eliahou Ontiveros, Reyk Knuhtsen and Dylan Patel, 19 October 2026) writes a direct rebuttal of the datacenter 'FUD' that has run through the autumn, naming Gerstner's All-In claim that SemiAnalysis's +43 GW 2027 forecast is too aggressive and that only about 25 GW gets built. The piece does not deny the constraints (labour no-shows, vendor slippage, fundraising, its own record of calling the Oracle New Mexico force-majeure delay in April) but argues that its building-by-building model already nets those out and still prints a step-change, with more than 24 GW sitting in advanced construction across just the 40 largest campuses, most of them more than halfway done with exterior cooling and electrical gear already installed. The headline number has also moved up from the +43 GW Gerstner attacked to 51.2 GW in the model as of October, which SemiAnalysis frames as the global cumulative datacenter market through 2024 being built in a single year; Crusoe Abilene, AWS Indiana and QTS/Microsoft Georgia are offered as proof that giant sites arrive on time.

The evidentiary core is two leading indicators that run ahead of physical delivery. The first is quarterly hyperscaler self-build construction starts, which the model tracks per building and which went from a flat ~1.5–2.3 GW per quarter through 2024 and most of 2025 to 3.3 GW in 4Q25, 4.3 GW in 1Q26 and 6.4 GW in 2Q26, a parabolic move the article says is driven above all by two hyperscalers. The second is leasing: developers typically spend only 5–10% of project capital before a customer signs a 15–20 year pre-lease worth $30–50B per GW of total contract value, and those leases lead debt raises, which in turn lead construction. Leasing was flat from H2 2023 to H1 2025 because Microsoft, which had single-handedly driven 2023–24 leasing, froze in December 2024 (a call SemiAnalysis claims it made first), and that flat stretch is why 2026 growth looks unremarkable next to 2025. Oracle broke the pattern by closing ~4.5 GW across three sites between August and October 2025, and since then the buyer pool has widened to Meta, AWS, Microsoft, Google, Nvidia, AMD, Anthropic, OpenAI and a long tail of neoclouds signing hundred-MW deals, with quarterly signings climbing from 8.1 GW in 1Q26 to 12.1 GW and 13.7 GW in 2Q26 and 3Q26. The new Compute, Capital & Markets Model is cited as confirming that most of the debt behind those leases has already been raised.

The middle section explains how 50 GW can physically be delivered. Designs are being simplified and prefabricated: Google moved from 2023 generator groups wired through a web of overhead racks to a 2025 layout with one straight generator row and a wall-mounted electrical line-up; Meta uses its tent design; AWS has a rapid shell design ('SAMDC') and prefabricated data halls ('Project Houdini') that push construction under ten months and cut mechanical, electrical and plumbing labour (normally 7–11 months of work) by up to 63%. Modular-first developers such as DayOne (~3 GW leased since early 2023, ~9 month builds against >18 months for traditional developers, deals with Firmus, OpenAI and Nvidia) are the commercial proof, and a satellite comparison shows a legacy Northern Virginia hyperscale building taking 19 months from vertical start to first phases while a Batam modular build was roofed in three months. Power is declared 'largely solved' by behind-the-meter (BtM) generation: after turbine incumbents such as GE Vernova hit production limits, ~75 GW of onsite generation was booked across 22 named suppliers in the US and Canada (gas turbines, reciprocating engines, steam turbines, fuel cells, refurbished units). Geography is the third release valve, with ex-US additions rising to 13.2 GW in 2027 and the ex-US share recovering from 26% in 2027 to ~35% in 2028 as US labour, power and permitting push builders abroad.

The final section is where the article turns on its own bullishness. SemiAnalysis's Accelerator Model team set chip supply against the bottoms-up shell count and found that global datacenter supply minus demand goes from a deficit of 6.6 GW in Q1 2027 to a surplus of 2.8 GW in Q2 2028 and 9.7 GW in Q4 2028, meaning shells built or leased with no XPU servers to fill them, which last happened briefly in mid-2025 when GB200 racks could not be produced fast enough but which may now be structural. The cause is supply-side crowding by new entrants (crypto miners bringing GWs, neoclouds self-building, new colocation providers, BtM and powered-land vendors), and the consequence SemiAnalysis expects is a slowdown in new leases and new orders across the datacenter and power supply chain from late 2027 or early 2028. On silicon the piece restates The Great AI Silicon Shortage: memory (HBM especially) and TSMC N3 bind, CoWoS is 'tight but easing' because TSMC sizes packaging to front-end wafer supply, HBM consumes ~3x the wafer area of commodity DRAM per bit (approaching ~4x at HBM4, more at HBM4E), and doubling GPU output would need ~1.2 exabytes of extra HBM (~22% of the whole 2027 market and more than Micron's entire 2027 output) plus ~0.8M CoWoS wafers. The industry response so far is to despec memory, with Rubin Ultra shipping 192 GB per GPU against 288 GB on Rubin and B300, and a lab-driven push towards 4-Hi stacks, which SemiAnalysis flags as unmodelled upside to GPU shipments.

## Framework / Mental Model

**Leading-indicator chain for datacenter capacity.** SemiAnalysis's method orders observables by lead time so that the forecast is anchored before physical delivery: (1) lease signings, measured in GW and USD of total contract value, because developers will not commit more than 5–10% of capital without a pre-lease; (2) debt raises, which follow leases and are tracked separately in the Compute, Capital & Markets Model; (3) self-build construction starts, counted at each building's full planned capacity in the quarter work began; (4) building status (planned, under construction, operational) validated by satellite imagery, permits and equipment installation. Net additions are then the change in year-end operating IT capacity, split into 'operational plus under construction' (capacity already online plus scheduled additions from buildings now under construction) and 'planned' (scheduled additions from buildings not yet started). The analytical rule is that a forecast built from leases and starts will look aggressive to anyone anchored on announcements or delivered MW, because it runs 12–24 months ahead of both.

**Relative-elasticity test for where the bottleneck moves.** The article implicitly compares the supply elasticity of each input to the buildout. Shells became elastic through prefabrication and modular design (sub-10 month builds, up to 63% less MEP labour), power through BtM and a flood of new OEMs (22 named suppliers, ~75 GW), and labour and permitting through geographic diversification ex-US. Silicon stayed inelastic because HBM consumes ~3–4x the wafer per bit, no new memory fab contributes until 2028, and N3 is cleanroom-bound. When one input becomes elastic and another does not, the elastic layer over-builds and loses pricing power while the inelastic layer captures the rent; the supply/demand chart is the output of applying this test, and it is the same mechanism as Industry #1 in reverse (the bottleneck has moved from power back to silicon).

**Despec as a release valve.** When memory binds, the system substitutes GPU units for memory per GPU: Rubin Ultra at 192 GB versus 288 GB on Rubin/B300 and an original ~1 TB ambition, and 4-Hi stacks that both use fewer wafers than 12-Hi cubes and fix 'stranded' capacity that a stack's fixed bandwidth cannot serve. The test SemiAnalysis applies is whether the despec unlocks more XPU units per HBM bit than the original spec, which is why it counts despec as upside to GPU shipments rather than a downgrade.

## Evidence

| Capacity forecast (Datacenter Industry Model, Oct 2026) | Figure | Tag |
|---|---|---|
| Global ex-China IT net additions 2023 / 2024 / 2025 | 5.8 / 9.8 / 15.6 GW | [web: SemiAnalysis DIM chart] |
| Global ex-China net additions 2026E | 25.0 GW (24.6 operational + under construction) | [web: SemiAnalysis DIM chart] |
| Global ex-China net additions 2027E | 51.2 GW (39.4 operational + under construction; 11.9 planned) | [web: SemiAnalysis DIM chart] |
| US / ex-US split 2026E | 18.1 / 6.9 GW | [web: SemiAnalysis DIM chart] |
| US / ex-US split 2027E | 38.0 / 13.2 GW | [web: SemiAnalysis DIM chart] |
| Ex-US share of additions 2023 → 2027E → 2028E | 38% → 26% → ~35% | [web: SemiAnalysis DIM chart] |
| Capacity in advanced construction, top-40 campuses | >24 GW, mostly 2027 delivery | [1×: SemiAnalysis] |
| Forecast Gerstner disputed / his 'hunch' | +43 GW / ~25 GW | [1×: SemiAnalysis citing All-In] |

| Leading indicators | Figure | Tag |
|---|---|---|
| Top-4 hyperscaler self-build construction starts 1Q24–3Q25 | 1.5–2.3 GW per quarter | [web: SemiAnalysis DIM chart] |
| Construction starts 4Q25 / 1Q26 / 2Q26 | 3.3 / 4.3 / 6.4 GW | [web: SemiAnalysis DIM chart] |
| Global lease signings 2023 (by quarter) | 0.3 / 0.9 / 1.4 / 0.8 GW | [web: SemiAnalysis DIM chart] |
| Lease signings 2024 / 2024 lease TCV | 1.4 / 2.2 / 2.5 / 1.8 GW; $236B | [web: SemiAnalysis DIM chart] |
| Lease signings 1Q25 → 4Q25 | 2.6 / 2.5 / 8.0 / 6.8 GW | [web: SemiAnalysis DIM chart] |
| Lease signings 1Q26 / 2Q26 / 3Q26 | 8.1 / 12.1 / 13.7 GW | [web: SemiAnalysis DIM chart] |
| Lease TCV contracted 1Q–3Q26 | $1.36T (text variously 'slightly under' and 'over' $1T) | [1×: SemiAnalysis] |
| Developer capital at risk before pre-lease | 5–10% of project | [1×: SemiAnalysis] |
| Typical pre-lease tenor / TCV per GW | 15–20 years / $30–50B | [1×: SemiAnalysis] |
| Oracle leases closed Aug–Oct 2025 | ~4.5 GW across 3 sites | [1×: SemiAnalysis] |

| Delivery mechanics | Figure | Tag |
|---|---|---|
| AWS prefabricated build timeline | <10 months | [1×: SemiAnalysis] |
| MEP labour saved by modular (base 7–11 months of work) | up to 63% | [1×: SemiAnalysis] |
| DayOne leased since early 2023 / build time | ~3 GW / ~9 months vs >18 months traditional | [1×: SemiAnalysis] |
| Legacy NoVA hyperscale vertical start to first phases | 19 months (shell 7 months, fit-out 12+) | [web: SemiAnalysis satellite chart] |
| Modular-first Batam build vertical start to roof / ready | 3 months / ~8 months (Mar 2027) | [web: SemiAnalysis satellite chart] |
| BtM onsite generation booked, US and Canada, to 24 Aug 2026 | ~75 GW across 22 named suppliers | [web: SemiAnalysis Energy Model chart] |

| Supply/demand and silicon | Figure | Tag |
|---|---|---|
| Global DC supply minus demand Q1 / Q2 2027 | −6.6 / −6.5 GW | [web: SemiAnalysis DIM chart, 14 Oct 2026] |
| Q4 2027 / Q1 2028 | −2.3 / −0.9 GW | [web: SemiAnalysis DIM chart] |
| Q2 / Q3 / Q4 2028 | +2.8 / +6.2 / +9.7 GW | [web: SemiAnalysis DIM chart] |
| Expected supply-chain slowdown (new leases / orders) | late 2027 to early 2028 | [1×: SemiAnalysis] |
| HBM bit supply growth 2027 | +27% | [1×: SemiAnalysis] |
| HBM wafer area per bit vs commodity DRAM | ~3x; ~4x at HBM4 | [1×: SemiAnalysis] |
| Extra HBM to double GPU output | ~1.2 EB (~22% of 2027 market; > Micron 2027 output) | [1×: SemiAnalysis] |
| Extra CoWoS to double GPU output | ~0.8M wafers (≈ Broadcom + AMD + AWS 2027 allocation) | [1×: SemiAnalysis] |
| HBM per GPU: Rubin Ultra vs Rubin / B300 | 192 GB vs 288 GB (original ambition ~1 TB) | [1×: SemiAnalysis] |

| Cross-source context (vault) | Figure | Tag |
|---|---|---|
| Jefferies/Aterio NA new capacity 2026 / 2027 | 12.9 / 18.0 GW | [[Research/2026-10-17 - NBIS SPCX - Datacenter Buildout Forecast Census Jefferies Aterio - news]] |
| Morgan Stanley hyperscaler capex increment 2027 / 2028 | ~$550B / ~$169B | [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] |
| KeyBanc HBM price step Q1 2027 | +80–100% QoQ | [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]] |

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] (book: Full; conviction medium), Insight #1 (execution bet, not credit bet) and the HIGH/LOW active-power legs: supported for 2026–27, challenged for 2028+.** A −6.6 GW global deficit in Q1 2027 is the strongest third-party evidence yet that any MW Nebius energises next year is absorbed at scarce-compute pricing, which fits the BNP 'scarce compute repricing' read in [[Research/2026-10-16 - NBIS - BNP Paribas Upgrade Scarce Compute Repricing 22B ARR - analyst-report]]; but the same chart says that by Q2 2028 powered shells are in surplus and the scarce input is GPUs, so the differentiation NBIS has been paid for (getting MW built and energised faster than peers) depreciates exactly as its >1 GW/yr build from 2027 lands, and new entrants (crypto miners, self-building neoclouds, new colo) compete for the same GPU allocation. The 2028 question for the thesis thus becomes allocation and cost of capital rather than construction, and SemiAnalysis's own aside that rates 'reflexively' have to rise to fund the build points at the funding leg of the LOW and CLOSE triggers (dilutive raises, GPU-collateralised debt) rather than the power leg. No trigger fires; Q3 (Nov) active power remains the deciding observable.
- **[[Theses/000660 - SK Hynix]] (book: High; conviction medium), L1 anchor and Morgan Stanley's 'memory late cycle' counter-case: supports the anchor, leaves the share-based LOW trigger untouched.** If HBM bits grow only +27% in 2027, no new fabs help before 2028, and doubling GPU output would need ~22% of the market in extra HBM, memory is the binding input of 2027 and the KeyBanc Q1 2027 price step is the mechanism by which that scarcity is monetised; MS's FIFO framing (memory peaks first) assumes the increment of capex sets the price, whereas this source says shells will be waiting for every HBM wafer through 2028. Against that, despec (192 GB Rubin Ultra, 4-Hi) is the customer's escape route: it lowers HBM content per GPU and spreads the scarcity across more units, which caps bit-content growth even as units rise. The LOW leg (Samsung >35% of Rubin, HBM price −10% YoY) is not touched; the CLOSE leg's CXMT clause sits in the same 2028 window in which SemiAnalysis's shell glut arrives, so 2028 is the joint test year for both theses.
- **[[Theses/NVDA - Nvidia]] (book: Medium; conviction high), Outstanding Question on share (~87% → ~75%) and Risk #8 (FY2028 consensus ramp): challenges the demand-led bear case, introduces a supply cap.** The article says GPU shipments through 2027 are set by HBM and N3, not by datacenter readiness, so a 'datacenters won't be ready' bear argument is wrong but a 'NVDA can't ship more than its memory allocation' ceiling is real; Nvidia's pre-secured HBM (the vault's June supply-orchestration point in [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]) becomes the edge against ASIC peers competing for the same wafers. NVDA has no `## Conviction Triggers` section to test.
- **[[Theses/TSM - Taiwan Semiconductor]] (not held; conviction high), HIGH-reaffirm leg 3 (2027 capex ≥$70B in January): supportive input, not a fire.** N3 named as co-binding with HBM, and TSMC sizing CoWoS to front-end wafers rather than overbuilding packaging, is consistent with pricing power absorbing N2 dilution; the incentive to raise capex rises when 6.6 GW of shells are short of silicon. Read-through to WFE holdings [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]] and [[Theses/KLA - KLA Corporation]] is positive on memory and N3 capacity additions, unchanged on triggers.
- **[[Theses/SPCX - SpaceX]] (book: Medium; conviction medium), capital-recovery clock (CLOSE) and YE26 ≥2 GW nameplate (HIGH/LOW): low signal.** SpaceX is not named; the relevant read is that the 2028 shell surplus lowers the scarcity value of SpaceX/xAI campuses and of the Terafab power story, while higher rates lengthen the capital-recovery clock. No trigger touched.
- **Non-held power and cooling names ([[Theses/BE - Bloom Energy]] low/draft, [[Theses/VRT - Vertiv Holdings]] medium): LOW-leg mechanism approached.** SemiAnalysis calls power generation 'broadly solved' through new OEMs and refurbished turbines, which is the shortening-lead-time condition in BE's LOW trigger, and forecasts a slowdown in new datacenter and power orders from late 2027, the precondition for VRT's 'two consecutive quarters of negative organic orders' LOW trigger. Flag for `/sync` to [[Sectors/Data Center Power & Cooling]]; [[Theses/CRWV - CoreWeave]] and [[Theses/ORCL - Oracle Corporation]] take the same 2028 shell-surplus read as NBIS, with ORCL's ~4.5 GW of 2025 leases now the reference for lease-led capacity.
- **Mental-model triggers fired (hypotheses for `/sync`, not verdicts):** Industry #1 (bottleneck relocation: power → HBM + N3), #8 (architecture remaps bottleneck: despec and 4-Hi as the response to memory scarcity), #17 inverted (datacenter shells and BtM power proved elastic where semis are not, so the shell layer is the one at risk of over-supply), Generalist G-4 (Perez frenzy: new entrants over-funding infrastructure that a later phase uses cheaply) and G-10 (base rate: +51 GW equals the cumulative global market to 2024 in one year, so the reference class for schedule slippage is unfavourable even if leases are binding). L3's 'no glut' bullet holds for silicon but is challenged at the shell and power layer.
- **Honest signal grade:** high for direction and timing of the bottleneck shift, moderate for precision. SemiAnalysis sells the model it cites, the lease value is stated three ways ($1T, 'over a trillion', $1.36T on the chart), the 2028 bar is blurred, the 2027 figure uses scheduled rather than delivered capacity, and the oversupply is relative to chips, not to end demand, so a demand shortfall would make it larger and an HBM despec breakthrough would make it smaller.

## Source Excerpts

> "And here's the truth for you: one picture, >24GW of datacenters in advanced stage of construction, most of it to be delivered in 2027. Most of them are more than halfway done, with exterior cooling and electrical equipment already installed."

> "Just in 2026 year-to-date, we've identified over a trillion USD of lease value that was signed and closed. That trillion is supporting a gigantic datacenter buildout in 2027-28."

> "While everyone is worried about datacenter supply constraints driving a temporary global AI slowdown, we are more worried about oversupply of datacenters relative to chips. In 2028, our Accelerator Model team puts up their potential chip supply against our bottoms-up datacenter supply count. We see a risk of a ~10GW datacenter oversupply by year end 2028."

> "Our model has HBM bit supply growing only by +27% in 2027. No new fabs contribute until 2028. Doubling GPU output would require ~1.2 exabytes of extra HBM. That's ~22% of the entire 2027 market and more than Micron's whole 2027 output."

> "That also means unthinkable capex numbers. Reflexively rates will have to shoot up to enable the buildouts from a capital demand perspective."

> "From fuel cells to truck engines to refurbished turbines, the power generation problem has broadly been solved."
