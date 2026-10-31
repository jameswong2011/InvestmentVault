---
publish: true
date: 2026-04-22
tags: [sector, moc]
status: active
---
# Semiconductor Foundries

## Active Theses
- [[Theses/TSM - Taiwan Semiconductor]]: Taiwan Semiconductor (leading-edge foundry monopoly / 92% ≤7nm share / N2 +20% premium / Taiwan-tail risk materially higher than thesis-modeled)

## Key industry questions
1. Does leading-edge become a durable monopoly or a 2-of-3 oligopoly by 2028? TSMC is 70.2% of total foundry revenue (Q2 2025) and ~92% of ≤7nm wafers; Samsung (7.3%) and Intel (~2%) each need ONE external anchor at N2-class to matter. Tesla AI6 ($16.5B on Samsung Taylor 2nm, through 2033) and AWS AI Fabric + Microsoft on Intel 18A are the binary validation tests already in play.
2. Is the 2nm-era ~+50% wafer-cost step (N3 ~$20K → N2 ~$30K) absorbed by end-customer ASPs or compressed into design-cycle delays? Apple holds ≥50% of 2026-2027 N2 allocation; NVDA pre-booked A16 exclusively; the marginal ASIC customer is re-qualifying on Samsung or skipping a node.
3. Does advanced packaging (CoWoS, Foveros, I-Cube) become the new pinch-point replacing logic wafers as the leading-edge constraint? TSMC CoWoS scaling 35K → 75K → 130K wpm (2024 → 2026 → 2027), 100% in Taiwan (Kaohsiung + Chunan), is the single largest foundry capex bucket shift of this cycle. **Q2'26 answered directionally**: Wei: packaging capacity "so tight that now it's limiting my customers' growth"; AP now 10-20% of a $60-64B capex; overflow openly welcomed to EMIB-T/OSATs (Google TPU v9 reportedly evaluating EMIB), the first at-scale qualification path for a CoWoS alternative, framed by TSMC as relief rather than threat.
4. Can Intel Foundry survive operationally separate from Intel Products at 14A? Anchor wins (AWS + Microsoft on 18A, Google likely to follow) prove technical viability; break-even needs 2+ 14A customers with committed volume; two early 14A prospects exist with zero commitments.
5. Does Rapidus' IBM-tech 2nm Chitose pilot convert to credible small-batch foundry in 2027-2028 and split US/JP customers from TSMC? ¥267.6B first-round funding plus $4B METI commitment; IIM-1 cleanroom activated mid-2025; PDK release 2H 2026; mass-production target end-2027.
6. How permanent is the China-domestic foundry split? SMIC targeting 5x total 7nm/5nm output by 2027; Ascend 950PR shipped Q1 2026 on SMIC N+2 at 15-46% yield; Huawei Atlas 950DT SuperCluster (524 EFLOPS FP8) is the first non-NVDA + non-TSMC hyperscale AI architecture. Separate-supply-chain permanence removes a ~$40-50B AI-compute bucket from TSMC.
7. Is the mature-node (≥22nm) segment entering a 2026-2027 "volume up, prices down" reset as TSMC recycles mature capacity toward advanced while UMC/VIS/PSMC/Nexchip price-compete on excess? UMC is hiking 2H26 list prices +5-10% while cutting supplier contracts 15%; divergent signals point to supply/demand mismatch.
8. Does High-NA EUV ($380-400M per scanner) adoption by Intel (14A) and Samsung (SF1.4) leapfrog TSMC's multi-patterning posture at A14? TSMC has explicitly stated it will not use High-NA at 1.4nm. The TSMC ROI-first bet is consensus; a Samsung/Intel process-lead swap would be the largest foundry realignment in 20 years.
9. How is the Taiwan concentration tail priced: as a ~15% discount (consensus) or as an 85-95% permanent-impairment binary (per [[Research/2026-04-19 - TSM - Stress Test]])? Arizona is 5-8% of total capacity through 2030; EUV replication elsewhere consumes 100% of ASML global output for 12-18mo.

## Industry history

**1987: Morris Chang founds TSMC as the world's first pure-play foundry.** Production technology and IP transfer from Philips for 27.6% equity; 48.3% from Taiwan's National Development Fund. The category insight was misaligned incentives: fabless firms would not trust IDMs (Intel, TI, Motorola) with their designs because IDMs competed for the same end markets. Until 1987, "fabless" did not exist as a viable model; by 2024 global fabless revenue exceeded $700B.

**1980s-1990s: the fabless revolution TSMC enabled.** Qualcomm (1985), Xilinx (1984), Altera (1983), Broadcom (1991), NVIDIA (1993), MediaTek (1997) built design-only businesses around contract foundry capacity. Unit economics: $10-50M design capital reached product-market fit vs $10B+ for a greenfield fab. The foundry industry became the infrastructure that made every subsequent chip-design startup possible.

**1994-2005: UMC and IBM as first challengers, both losing to scale.** UMC (founded 1980, pivoted to pure-play 1995) was TSMC's principal rival at 200mm wafers. IBM Microelectronics ran Fishkill as a contract foundry for AMD, Sony, Nintendo. Both lost the transition to 300mm + immersion lithography because TSMC's yield-learning curve at scale was structurally superior and its CapEx discipline (partnered with ASML and AMAT) outran IBM's internal roadmap.

**2005-2014: Samsung enters, AMD spins off GlobalFoundries, IBM exits.** Samsung Electronics began foundry operations in 2005, leveraging memory-manufacturing scale (DRAM/NAND). GlobalFoundries formed March 2009 as AMD manufacturing carve-out (Mubadala + AMD equity), acquired Singapore's Chartered Semiconductor (Sept 2009, $1.8B), then took over IBM Microelectronics in Oct 2014, deal structured with IBM PAYING GF $1.5B to take the East Fishkill + Essex Junction fabs. AMD divested its final 14% GF stake March 2012.

**2015-2020: three-way race collapses to one.** Intel missed 10nm HVM repeatedly (originally 2016, shipping 2019); Samsung 3nm GAA (2022) yielded poorly and lost NVIDIA HBM qualification; GlobalFoundries publicly exited leading edge August 2018 (canceled 7nm). TSMC reached 80%+ leading-edge share by 2020. The pure-play model plus EUV bet (TSMC took ~70% of ASML's EUV shipments 2018-2022) compounded into structural advantage.

**2020-2023: pandemic + AI inflection.** COVID exposed auto-industry mature-node shortages; the 2022-2023 ChatGPT/GPU capex cycle created structural leading-edge and packaging shortages. TSMC ASP rose ~20% post-pandemic (one-time) plus 3-6% annually thereafter. CoWoS-L became the bottleneck for NVDA Hopper then Blackwell. Foundry moved from cost-optimized global supply chain to strategic national-security asset.

**2024-2026: geopolitical restructuring.** CHIPS Act (Aug 2022, $52B direct funding + $25B ITC) finalized: Intel $7.86B, TSMC $6.6B (later expanded to $165B Arizona commitment + $100B Trump 2025 additional pledge), Samsung $4.75B. Rapidus founded 2022 (Japan METI + IBM 2nm tech license, $4B+ committed). EU Chips Act (Feb 2023) allocated €43B. The industry transitioned from a cost-optimized global supply chain to a subsidized multi-regional oligopoly with margin dilution baked in for a decade.

## Competitive dynamics

**Leading-edge is a de facto monopoly.** Q2 2025 foundry rankings by revenue: TSMC 70.2%, Samsung 7.3%, SMIC 5.1%, UMC 4.4%, GlobalFoundries 3.9%, Hua Hong 2.5%, Vanguard 0.9%, Tower 0.9%, Nexchip 0.8%, Powerchip 0.8%. Leading-edge (≤7nm) concentration tighter still: TSMC ~92%, Samsung ~5%, Intel ~2%, SMIC ~1% (Chinese-domestic only).

**Yield divergence is the binary gating variable.** TSMC N2 reported 90%+ at mature and 65-80% at ramp phases; Samsung SF2 climbed 30% → 50% → 55-60% through 2025, remains below the 65-70% survival threshold; SMIC N+2 runs 15-46% across Huawei Kirin 9030 and Ascend 910C; Intel 18A improving ~7%/month, entering 2026 at reported 65-75%. Yield directly drives the gross-margin gap: TSMC 67.7% Q2 2026 (record; +910bps YoY) vs Samsung Foundry reported losses.

**Customer-lock-in is asymmetric and anchor-customer-driven.** Apple takes ≥50% of N2 allocation 2026-2027 and treats TSMC as sole foundry. NVDA took A16 exclusivity for Feynman (2027). Samsung won Tesla AI6 ($16.5B, through 2033) plus AMD EPYC Venice dual-foundry talks. Intel 18A locked AWS AI Fabric (multi-billion) plus Microsoft. Each non-TSMC leading-edge foundry survives on 1-2 anchor customers, not a diversified book, which means any single anchor loss is existential.

**Pricing power is now nakedly divergent.** TSMC N2 prices at ~$30K/wafer (+~50% vs N3 ~$20K); full 2026 price hikes 5-10% across advanced nodes announced. Samsung undercut TSMC 2nm pricing to ~$20K (33% discount) to buy customer re-qualification trials. UMC + VIS + PSMC + Nexchip raising 2H26 mature-node quotes +5-10% while selectively cutting supplier contracts −15%; mature pricing discipline is collapsing because TSMC is redirecting mature capacity to advanced, leaving mature foundries with incremental supply chasing normalizing auto/IoT demand.

**Advanced packaging has become a second foundry franchise.** TSMC CoWoS scaling 35K → 75K → 130K wpm (2024 → 2026 → 2027), >50% of 2026 CoWoS pre-booked by NVDA at +20% pricing. Intel Foveros / EMIB capacity scaling +150% / +30% in New Mexico; Intel has confirmed some customer designs have ported from CoWoS to Foveros without modification. Samsung I-Cube in volume ramp targeting NVDA as secondary partner. OSATs (ASE VIPack, Amkor, SPIL) absorb lower-end InFO and overflow. Packaging capacity is now the 2021-equivalent of leading-edge wafer capacity as the binding AI-supply constraint.

> [!question] 2026-04-29 → Addressed 2026-04-29 [[pinned]]
> **Prompt:** *What is the yield / product capability delta between Intel and TSMC's advanced packaging businesses. Does TSMC have improvements to its COWOS process that is under development.*
>
> **Response:** TSMC leads on platform breadth (CoWoS-S/L + SoIC-X + COUPE), volume scale (10-15× competitor capacity) and pitch advance (SoIC-X 9µm vs Foveros Direct ~12µm); Intel matches only on backside-power + packaging combination (closing in late 2026 with TSMC A16). TSMC roadmap: CoWoS-L 12-stack HBM (2027), CoPoS panel substrate (2028+), COUPE volume with NVDA Spectrum-X (2027), SoIC-X sub-5µm pitch, glass interposer R&D. Full table + roadmap detail in §Product level analysis → Advanced packaging — capability + yield comparison.

**Geographic diversification is aspirational at leading edge through 2028.** TSMC Arizona Fab 21 (N4) reached yield parity with Taiwan in ~2 quarters (2025); Fab 22 (N2) first-wafer 2027-2028; A16 in Arizona 2029+. Arizona is 5-8% of total capacity at 2030 full-ramp. Samsung Taylor 2nm delayed to late 2026 (skipping originally planned N4 lines). Intel Ohio Fab 52 delayed from 2025 to 2030. Leading-edge through 2028 is >95% Taiwan-physical regardless of accounting-share redistribution.

## Product level analysis

### TSMC — the reference foundry node stack

| Node | Status 2026 | Use case | Revenue share Q2 2026 |
|---|---|---|---|
| N5/N4/N4P family | Mature HVM, workhorse | AAPL A-series 2020-2024, NVDA Hopper/Ada, AMD Zen 4/5 | 33% |
| N3/N3E/N3P | HVM; the binding AI constraint | AAPL M5/A18 Pro, NVDA Blackwell/Rubin, AMD Zen 5/Turin | 30% |
| N2 | HVM Q4 2025, ramping; sold out | AAPL M-series 2026, AMD EPYC Venice, AI accelerators | 3% (→35%+ by 2028) |
| N2P | 2026 refresh | Backside-power preview | — |
| A16 | Late 2026 HVM | Super Power Rail backside; NVDA Feynman exclusive (unmentioned on Q2'26 call) | — |
| A14 / A14P | Pre-production 2027, volume 2028; A13/A12 derivatives 2029 (per Q2'26 call) | 2nd-gen nanosheet | — |
| N7/N7P/N6 | Mature HVM | Prior-gen AI, networking | 11% |
| 16/28/mature | Declining share | Auto, IoT, industrial | ~23% |

**Advanced packaging**: CoWoS-S (silicon interposer, HBM-adjacent GPU logic: NVDA H100/H200/B200), CoWoS-L (large interposer, 8-stack HBM: NVDA B300/Rubin, AMD MI325X), SoIC-X (hybrid bonding, 3D stacking: AAPL M5, NVDA Rubin Ultra, AMD 3D V-Cache), InFO (lower-cost fan-out for phones/edge), COUPE (Compact Universal Photonic Engine: AMD risk production Feb 2026).

### Samsung — SF2 and SF1.4 gate-all-around

SF2 (2nm GAA) entered mass production Q4 2025. Anchor products: Exynos 2600 (consumer phone), Tesla AI6 (2028 first-in-vehicle, $16.5B through 2033, Taylor TX), AMD EPYC Venice (negotiation). SF1.4 (1.4nm "SF2X") in development with High-NA EUV. Yield trajectory 55-60% (Nov 2025) → 65-70% target end-2026 = survival threshold. Wafer pricing ~$20K (−33% vs TSMC N2) to buy re-qualification trials. Samsung unique advantage: introduced GAA at 3nm (2022), so institutional learning curve on GAA exceeds TSMC's; disadvantage: 3nm yield failures cost the company NVIDIA HBM qualification from 2023-2025.

### Intel Foundry — 18A to 14A

Intel 18A (1.8nm-class, RibbonFET + PowerVia backside power) in HVM at Fab 52 Arizona. Lead products: Panther Lake (client), Clearwater Forest (server). Q1 2026 IFS reported **$5.4B revenue / -$2.4B op loss / -45% op margin** (narrowed $72M QoQ); External Foundry revenue at $174M (up from $31M Q1 2025, 5.6x YoY) with CFO Zinsner Q1 2026 commentary "close to closing deals in the billions." **CFO Zinsner disclosed 18A yield is "two quarters ahead of plan"**: cost-target landing mid-2026 vs industry-standard 2027, a tangible credibility datapoint. External anchors: Microsoft Maia 2/3 ("Griffin") on 18A/18A-P under ~$15B contract, AWS AI Fabric (multi-billion lifetime), Google "likely to follow" by H2 2026. 18A-P (performance variant) launching 2026; 18A-PT scheduled 2028. Intel 14A targeted 2028-2029 HVM with **Tesla committed as first true external customer (April 22, 2026 earnings call: Terafab volume 2029)** and **Apple preliminary multi-year 14A deal disclosed WSJ May 8, 2026** (+14% single-day INTC rally; products/volumes/node specifics undisclosed; entry-level M-series scope only per industry interpretation). Lip-Bu Tan stated 14A could be slowed or cancelled if additional external customers beyond Tesla do not commit by H1 2027. 14A is Intel's High-NA EUV bet vs TSMC's multi-patterning A14. **Advanced packaging cost arbitrage emerging as parallel franchise**: Intel EMIB-T (H2 2026 launch, 120×180mm 24-HBM-stack package vs CoWoS-L 100×100mm 8-stack on NVDA Blackwell) priced "low hundreds of dollars" vs $900–1,000 for CoWoS Rubin-class packaging (Bernstein cited in Tom's Hardware), first quantified cost-arbitrage datapoint on Intel packaging vs TSMC franchise; **Nova Lake (Intel Core Ultra 4) >90% on TSMC N2** confirms structural N2 dependency for Intel Products through 2027 even as IFS scales. Capex 2026 flat to down from $17.7B 2025 under Lip-Bu Tan's CapEx discipline; Fab 34 Apollo 49% minority buyback closed April 1, 2026 ($14.2B cash + ~$6.5B new debt) consolidates EUV-fab control.

> [!question]  2026-04-29 → Addressed 2026-04-29 [[pinned]]
> **Prompt:** *What signals of manufacturing process architecture divergence can be found today between the major fabs (INTC,Samsung,TSMC) at the leading edge.*
>
> **Response:** Three live divergence signals: (1) backside-power timing — Intel 18A ships PowerVia now, Samsung on SF2P refresh, TSMC delays to A16 late 2026; (2) High-NA EUV — Intel + Samsung committed (14A / SF1.4), TSMC declines through A14; (3) MTr/mm² density has converged within 5% across TSMC N2 / Samsung SF2 / Intel 18A — competition has shifted from raw density to DTCO. Architecture battleground is **2028 (TSMC A14 vs Intel 14A vs Samsung SF1.4)**. Full vendor table + analysis in §Product level analysis → Process architecture divergence.

### SMIC — DUV multi-patterning at sub-7nm

N+2 (7nm-class, LELELE multipatterning on DUV) in volume at Shanghai + Beijing fabs; fabricates Huawei Kirin 9030 + Ascend 910C. 5nm pilot running, HVM target 2026 for Huawei and Alibaba AI accelerators. Yields 46% (Kirin) to 15-36% (5nm prototypes). Capacity target: 5x 7nm+5nm output over 2 years per China-domestic self-sufficiency mandate. DUV multi-patterning extends toward 5nm/3nm at yield and cost penalty that only works with state-subsidized CapEx and guaranteed domestic-customer offtake.

### GlobalFoundries — Foundry 2.0 specialty

Strategy: 12nm and above, differentiated platforms (FDX, RF-SOI, SiGe, BCD, integrated transceivers). Q4 2025 revenue $1.83B at 29.0% gross margin (vs TSMC 58.8%). Anchor customers: Infineon, NXP, Bosch, Aumovio under long-term automotive-supply agreements. 7nm canceled 2018; GF is the largest pure-mature Western foundry. Revenue CAGR modeled high-single-digit to low-double-digit through 2026-2027 as auto / industrial / connectivity demand normalizes.

### UMC — 22/28nm + Singapore expansion

Most advanced process 22/28nm. Q2 2025: 22/28nm = 40% of wafer revenue (up from 37% Q1), 40nm = 15%. New Singapore Fab 12i expansion (22/28nm, production 2026) the strategic response to mature-node geographic redistribution. Q2 2025 foundry share 4.4%, #4 globally. 2H26 price hikes announced against "volume up, prices down" sector backdrop; profitability defense through price.

### Rapidus — IBM-licensed 2nm, pilot 2026 → HVM end-2027

**Process and facility.** IIM-1 Chitose (Hokkaido): cleanroom activated mid-2025; EUV installed (NXE:3800E, second-hand from IBM Albany on 2-year lease); 2nm GAA nanosheet test wafers running on IBM-licensed RibbonFET-equivalent architecture; PDK release 2H 2026. More than 150 Rapidus engineers trained at IBM Albany 2023-2024. Test-wafer yields are not publicly disclosed; PDK release with published process parameters in 2H 2026 is the binary credibility signal: without commercial-viable yield trajectory, no fabless customer commits silicon.

**Volume capacity through 2030.** IIM-1 designed for **~25K wpm at full ramp** (end-2027 target). Compare to TSMC N2 fully-ramped at ~120-140K wpm; Rapidus is ≤20% of TSMC's leading-edge wafer capacity even at design-spec utilisation. METI's $4B 2026 follow-on commitment implies IIM-2 (Hokkaido follow-on or co-located) feasibility study running for 2028-2030 decision; if approved, **total Rapidus 2030 capacity = 50-75K wpm**. Total estimated capital need to reach end-2027 HVM is $15-20B; ~$5.7B committed to date (¥267.6B first round + $4B METI 2026), so funding gap is real and depends on Japan METI follow-through plus possible foreign equity (rumoured talks with Apple, Microsoft for sovereign-compute capacity).

**Advanced packaging.** Rapidus partnered with TEL (Tokyo Electron) on hybrid-bonding equipment and has pilot 3D-packaging facility planned at Chitose alongside IIM-1. Less mature than wafer-fab work; primarily a wafer-foundry play through 2028. Backside power delivery (BSPDN) targeted for IIM-2 era (2029+); Rapidus is not first-to-volume on backside power.

**Threat assessment by vector.** *(1) Sovereign-compute / defense*: fastest credible vector; Japanese government, US DARPA-Trusted-Foundry adjacency, NATO-ally sovereign AI. Small volume but high ASP. *(2) Fast-iteration startups*: Tenstorrent, Esperanto, Rivos-style customers needing 6-month design cycles where TSMC's queue is 9-18 months. Genuine differentiation if cycle-time delivery materialises. *(3) Japanese domestic semiconductor renaissance*: Sony image sensors, Renesas auto, Rohm power, Toshiba memory adjacency. Probably the largest 2028-2030 bookings vector. *(4) Hyperscaler second-source*: speculative; AWS / MSFT have Intel 18A; Apple is Taiwan-locked. Net threat to TSMC: limited share loss (~2-5% of leading-edge wafers by 2030) but high strategic optionality if any anchor customer materialises.

**Why this matters more than the volume math suggests.** Rapidus is the only credible non-Taiwan, non-Korea, non-China leading-edge entrant since Samsung's 2005 entry. Probability of materially threatening TSMC's monopoly position remains <30% but is structurally non-zero, and the optionality is essentially un-priced into TSMC's 22x multiple.

### Advanced packaging — capability + yield comparison (TSMC vs Intel vs Samsung)

| Vendor | Platform(s) | Volume status (2026) | Yield (estimated/disclosed) | Differentiation |
|---|---|---|---|---|
| **TSMC** | CoWoS-S, CoWoS-L, SoIC-X, InFO, COUPE (CPO) | CoWoS at 75K wpm (2026) → 130K wpm (2027); SoIC in NVDA Rubin Ultra + AAPL M5 + AMD 3D V-Cache; COUPE risk-prod with AMD Feb 2026 | CoWoS-S ~80-85% mature; CoWoS-L (8-stack HBM4) ~65-75% ramping; SoIC-X >70% per AAPL volume implication | Only platform with full stack across 2.5D + 3D + photonic; CoWoS-L holds the 8-stack-HBM lead; SoIC-X hybrid bonding 2-gen ahead of competitors |
| **Intel** | Foveros, Foveros Direct, EMIB | Foveros in Meteor Lake/Lunar Lake/Panther Lake client chips; Foveros Direct (hybrid bonding) in Lake-family; New Mexico packaging capacity +150% in 2026 | Foveros yields not formally disclosed but cited "high" at OCP 2025; estimated 70-80% mature; Foveros Direct lower (~50-65%, ramping) | Only vendor offering true backside power + advanced packaging today; Foveros Direct hybrid-bond pitch <10µm comparable to SoIC-X spec |
| **Samsung** | I-Cube (2.5D), X-Cube (3D), H-Cube | I-Cube in volume ramp targeting NVDA as secondary partner; X-Cube hybrid-bond in qualification with BESI Kinex tooling | I-Cube ~70-75%; X-Cube hybrid bonding behind TSMC SoIC-X by ~2 generations; HBM packaging integration challenged by HBM-share collapse 41%→17% | Memory-foundry vertical integration on paper; in practice hampered by Samsung HBM yield issues and NVDA qualification gap |
| **OSATs** (ASE / Amkor / SPIL) | Fan-out InFO, lower-end CoWoS | ASE VIPack handling overflow CoWoS; Amkor + SPIL absorbing TSMC CoWoS allocation | n/a: outsourced TSMC processes | Capacity-relief layer; not differentiated technology |

**TSMC CoWoS roadmap under development.** (i) **CoWoS-L expansion to 12-stack HBM** (2027 timing): accommodates HBM4-12Hi and HBM5 transition; required for NVDA Rubin Ultra and beyond. (ii) **CoPoS (Compact Panel-on-Substrate)**: large-format panel substrate replacing 12-inch wafer interposer for accelerator-scale dies; under development at Hsinchu pilot, 2028+ HVM target. (iii) **COUPE (Compact Universal Photonic Engine)**: co-packaged optics integrating SiPh transceivers with logic at the package level; AMD risk production Feb 2026, NVDA Rubin Spectrum-X integration 2027. (iv) **SoIC-X pitch shrink**: current generation ~9µm bond pitch; next-gen targets sub-5µm enabling truly stacked logic. (v) **Glass interposer** under research: substrate alternative to silicon for cost/scale.

**Capability delta summary.** TSMC leads on platform breadth (2.5D + 3D + CPO), volume scale (10-15x competitor capacity), and pitch advance (SoIC-X 9µm vs Foveros Direct ~12µm). Intel leads only on backside power + packaging combination, but TSMC closes that with A16 backside power in late 2026. Samsung trails on every metric. The CoWoS bottleneck (line 132 macro shifts) is the single largest structural advantage in semicap today and is widening, not narrowing, through 2027.

### Process architecture divergence — RibbonFET / nanosheet GAA / backside power at the leading edge

| Vendor | 2nm-class node | Transistor architecture | Backside power | High-NA EUV strategy | Cell density (MTr/mm² claimed) |
|---|---|---|---|---|---|
| **TSMC** | N2 (HVM Q4 2025) | GAA nanosheet, 3-sheet NMOS / PMOS-tunable | Deferred to **A16** (late 2026 HVM), branded "Super Power Rail" | Multi-patterning DUV through A14; **explicitly skipping High-NA EUV for N2 / A16 / A14**; first High-NA at 1.4nm (~2028) | ~313 (vs N3 215), +45% density |
| **Samsung** | SF2 (HVM Q4 2025), SF2P (refresh 2026) | GAA nanosheet ("MBCFET" branding, 2nd-gen since 3GAE 2022), institutional GAA learning lead | Backside power on **SF2P** (refresh) and **SF1.4** (1.4nm class) | First High-NA EUV unit late 2025; SF1.4 is High-NA-dependent | SF2 ~331 (claimed); SF1.4 not disclosed |
| **Intel** | Intel 18A (HVM Fab 52, Jan 2026) | **RibbonFET** (GAA nanosheet, Intel branding) + integrated PowerVia | **PowerVia backside power on 18A from day one**, first to volume globally | Twinscan EXE:5200B High-NA delivered Dec 2024 (Fab 52 Chandler); 18A uses High-NA on select layers; **14A is full High-NA platform** (2028-2029) | Intel 18A claims density parity with TSMC N2 (~313 MTr/mm²) |
| **SMIC** (China-domestic only) | N+2 (7nm-class via DUV multi-patterning) | FinFET: **no GAA capability** in domestic toolchain through 2027 | Not in roadmap before 2030 | No EUV (export-controlled): DUV LELELE multi-patterning for sub-7nm; cost + yield penalty | ~80-100 MTr/mm² (estimated, no public disclosure) |
| **Rapidus** | IIM-1 2nm GAA nanosheet (HVM end-2027 target) | IBM-licensed nanosheet (RibbonFET-equivalent) | Targeted for IIM-2 era (2029+); not on IIM-1 | NXE:3800E (second-hand from IBM); High-NA on IIM-2 if funded | Not yet disclosed |

**Three architecture-divergence signals visible today.** *(1) Backside-power timing*: Intel ships PowerVia in 18A volume now; Samsung in SF2P refresh; TSMC waits until A16 (late 2026). This is the single largest near-term divergence: Intel claims +25% density, +6-15% perf, -30% power for backside-power vs traditional front-side; if real and sustained, AMD/MSFT/AWS gain meaningful per-watt advantage on Intel 18A products vs TSMC N2 client/server silicon. *(2) High-NA EUV bet*: Intel committed (14A is full-platform); Samsung committed (SF1.4); TSMC declined through A14 (~2027-2028). If High-NA achieves the projected ~40% reduction in mask layers vs multi-patterning, Intel 14A and Samsung SF1.4 could leapfrog TSMC A14 on cost and cycle time around 2028. *(3) Density convergence*: Claimed MTr/mm² is now within 5% across TSMC N2 / Samsung SF2 / Intel 18A, first generation in a decade where leading-edge density isn't a TSMC walkover. The differentiation has shifted from "who has more density" to "who has better DTCO (design-technology co-optimisation)": backside power, RibbonFET ribbon-count flexibility, MBCFET sheet-tunability.

**What it means for the foundry race.** TSMC's ROI-first posture (defer backside power, defer High-NA, milk current ecosystem) is consensus-validated through 2026: yields are the binary gating variable and TSMC wins on yield. The genuine architecture-divergence battleground is **2028 (TSMC A14 vs Intel 14A vs Samsung SF1.4)**: Intel + Samsung on High-NA, TSMC on multi-patterning + 2nd-gen backside power. If yields converge there, Intel + Samsung have a real shot at leading-edge node-leadership for the first time since 2017. If TSMC's ROI-first thesis holds, the architecture differences are academic and TSMC's monopoly extends another decade.

> [!question] 2026-04-29 → Addressed 2026-04-29 [[pinned]]
> **Prompt:** *What is the threat from Rapidus in breaking existing competitive dynamics, what is their volume capacity up to 2030 and what if any data exists on their product specifications, advanced packaging capabilities, and die-level yields.*
>
> **Response:** IIM-1 designed for ~25K wpm at full ramp (~20% of TSMC N2 capacity); 2030 ceiling 50-75K wpm if IIM-2 funded. 2nm GAA on IBM-licensed RibbonFET-equivalent; advanced packaging via TEL hybrid-bonding partnership (less mature than wafer fab); test-wafer yields not disclosed — 2H 2026 PDK release is the binary credibility signal. Threat is concentrated in sovereign-compute / fast-iteration startups / Japanese domestic renaissance — net <30% probability of materially threatening TSMC, but the optionality is largely un-priced. Full subsection rewritten in §Product level analysis → Rapidus.
### VIS, PSMC, Hua Hong, Nexchip, Tower — specialty tier

- **Vanguard (VIS)**: 8-inch mature, TSMC+Philips JV legacy; Q2 2025 share 0.9%.
- **Powerchip (PSMC)**: legacy DRAM foundry pivoting to image sensors + auto; Q2 2025 share 0.8%.
- **Hua Hong**: Shanghai mature foundry for China-domestic auto/IoT; Q2 2025 share 2.5%; beneficiary of China's 5x 7nm+5nm expansion mandate.
- **Nexchip**: fastest-growing China mature foundry; Q2 2025 share 0.8%.
- **Tower Semiconductor**: Israeli specialty foundry (SiGe, BiCMOS, SOI, RF-CMOS, CMOS image sensors, BCD, MEMS); 2025 revenue $1.57B (+9% YoY); $18.4B market cap (~3.4x the $5.4B Intel offered pre-2023 acquisition collapse). Post-failed-merger, Intel/Tower 300mm New Mexico deal also terminated in 2026, with arbitration ongoing.

## Acquisitions and new entrants

**GlobalFoundries formation (2009-2015): the defining foundry-industry roll-up.** AMD manufacturing → GF (Mar 2009, Mubadala-funded); GF + Chartered Semiconductor (Sept 2009, $1.8B); GF + IBM Microelectronics (Oct 2014 → Jul 2015 close, IBM paid GF $1.5B to take on East Fishkill 300mm + Essex Junction 200mm); GF → ON Semiconductor sale of Fishkill (Apr 2019, $430M). Net effect: consolidated four substandard leading-edge efforts (AMD + Chartered + IBM + later IBM-Sony-Toshiba co-dev) into one mature-specialty platform, clearing the leading-edge field for TSMC and Samsung.

**Intel-Tower acquisition failure (Feb 2022 announced → Aug 2023 terminated).** Intel agreed $5.4B to acquire Tower to accelerate specialty-foundry buildout; China's SAMR refused to approve; Intel paid $353M termination fee. Subsequent Intel/Tower $300M 2023 New Mexico manufacturing-services agreement also cancelled in 2026; both parties now in arbitration. Tower compounded to $18.4B standalone market cap. The failure is the foundry industry's clearest proof of specialty-foundry scarcity value + export-regulatory-regime control points over M&A.

**Foundry-adjacent equipment consolidation.** Applied Materials took 9% equity in BESI (April 2025) to co-develop the Kinex hybrid-bonding platform, the first equipment-maker integration since AMAT/Varian (2011). Lam Research signaled parallel interest. Marvell's $10B InPhi acquisition (2020) pulled optical-interconnect IP into the hyperscaler ASIC stack. Coherent absorbed II-VI + Finisar ($7B) to consolidate EMLs. The pattern: consolidation concentrated at the equipment and IP layer, not at the foundry layer: structural capital concentration favoring TSMC's customer-facing position.

**New entrants to watch.**
- **Rapidus**: only credible Western leading-edge entrant since 2010; IBM-tech-licensed, Japan state-backed, 2nm pilot running.
- **Huawei (vertically integrated new entrant)**: Ascend chip designs fabbed at SMIC with in-house HBM planning; 1.6M dies target 2026; 750K units of Ascend 950PR shipping Q1 2026; ByteDance $5.6B committed order; Atlas 950DT SuperCluster (520,000+ chips, 524 EFLOPS FP8) Q4 2026. IDM-like model, structurally separate from fabless-foundry market.
- **China-domestic parallel ecosystem**: SMIC 5x capacity expansion + Hua Hong + Nexchip + CXMT (memory). Represents a parallel-universe supply chain, not a new entrant into the Western customer market. Addressable TAM lost to TSMC: ~$40-50B annual by 2027.

**Failed or stalled new entries.** Apple's rumored in-house 2nm fab (2020-2022 reports): never materialized once TSMC relationship quality + scaling CapEx eliminated incentive. Amazon's foundry rumor (2023): never credible; AWS instead selected Intel 18A. MediaTek rumored Samsung-Foundry-ownership talks (2024): abandoned. Pattern: at >$40B CapEx per leading-edge fab cluster, only states and incumbent foundries can fund greenfield competition.

## Macro shifts

**Export controls are now structural, not cyclical.** Oct 2022 BIS rules + Oct 2023 expansion + Trump 2025 tightening created a hard bifurcation: EUV embargo to China (no ASML NXE/EXE deliveries); US-origin EDA tools blocked; 14nm+ wafer production for blacklisted entities prohibited; hyperscaler AI chip exports constrained. TSMC Chinese revenue capped ~6% and declining; Samsung's constrained; Huawei Ascend 100% SMIC-fabbed. The Chinese foundry ecosystem (SMIC + Hua Hong + Nexchip) operates DUV multi-patterning on domestic SMEE/Naura tools in a parallel supply chain. This split is policy-locked for a decade-plus horizon.

**AI capex is the foundry demand cycle.** Hyperscaler 2026 aggregate capex ~$400-450B (Microsoft, Google, Meta, Amazon, Oracle, xAI), majority directed at AI silicon. TSMC 2026 revenue growth guided "slightly above 40%" (~$170B implied; raised Jul-16 from >30%) on capex of $60-64B (raised from $52-56B), with capex "in the next three years even more significantly higher than the past three." Q2 2026 HPC platform was 66% of TSMC revenue (+20% QoQ) vs 41% Q1 2023. The foundry industry has been absorbed into the AI infrastructure cycle: (i) 2027-2028 AI capex deceleration hits foundries first via utilization, then pricing; (ii) the customer base has narrowed from ~30 meaningful clients to ~8 hyperscalers + AAPL. See [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]] for Jensen's own CEO testimony that supply-chain depth + annual cadence, not CUDA, is the primary moat.

Per [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]] (SemiAnalysis), **N3 is now THE binding leading-edge constraint**, and the binding constraint has migrated CoWoS packaging (now easing) → datacenter power (now in excess) → front-end logic + memory. All main AI accelerator families converged on N3 in 2026 (NVDA Rubin 3NP, AMD MI350X + MI400 AID/MID tiles, Google TPU v7 N3E, AWS Trainium3 N3P, Meta MTIA, plus the Vera CPU, NVLink 6 / Tomahawk 6 / Spectrum 6 networking, and Rubin's 3nm 200G optical DSPs), pushing AI to **~60% of 2026 N3 wafer output and ~86% in 2027**, squeezing smartphone/CPU toward N2. **Effective N3 utilization exceeds 100% in H2 2026** and TSMC is cleanroom-space-constrained for ~2 years (usable fab area must be built before tools install), so allocation is zero-sum: TSMC plays **kingmaker**, prioritizing AI for larger die / higher ASP / multi-year compute-commitment visibility. The capacity scarcity is also building diversification momentum at the #2/#3 foundries: Samsung's Tesla AI5/AI6 (dual-tracked with TSMC) and its entry into Nvidia's datacenter supply chain, plus Intel's administration backing, the customer-pressure mechanism behind Key Question #1's "2-of-3 oligopoly" path.

**CHIPS Act geographic redistribution is capex-positive but margin-dilutive.** Commitments: TSMC US $265B (Jul 2026 +$100B expansion: several more ≤2nm fabs + AP plants, atop the original 6 fabs + 2 advanced-packaging + 1 R&D; CFO open to bond issuance), Intel $100B US, Samsung $40B Texas (Taylor), Rapidus $4B+ Japan. Industry capex 2026 ~$200B (+20% YoY); WFE 2026 ~$122B (+10%). US and Japan fab cost disadvantage is structurally 10-15% above Taiwan (labor, energy, supply-chain integration). TSMC Arizona margin dilution modeled at 2-3pts by 2030 is the canonical metric. Samsung's Taylor subsidy cuts (Dec 2025) + Intel Ohio delay to 2030 signal CHIPS-Act reality is bumpier than subsidy announcements suggested.

**Taiwan concentration tail is the industry's single unpriced macro variable.** TSMC: 92% of leading-edge wafers, 100% of CoWoS, ~95% of advanced-packaging output, all in a ~100-mile Taiwan Strait window. Per [[Research/2026-04-19 - TSM - Stress Test]]: Arizona is 5-8% of total capacity through 2030; full EUV fleet replication elsewhere consumes 100% of ASML global output for 12-18 months; "destroy the fabs" is documented US Commerce contingency (Bloomberg Mar 2023, former NSA O'Brien on-record). Realistic downside under invasion/destruction: 85-95% permanent impairment vs the ~15% Taiwan-risk discount embedded in TSM's 22x multiple. Joint Sword 2024 rehearsed encirclement; Taiwan's 14-day crude reserves + 97% energy-import dependence mean a 60-90-day blockade produces $100B+ TSMC revenue loss plus permanent customer transfer to Samsung/Intel. This is a thesis risk for every foundry-exposed long position, not a position risk.

**High-NA EUV adoption split is a technology-macro event.** ASML High-NA scanners at $380-400M each. Intel deployed Twinscan EXE:5200B (Dec 2024) for 14A development. Samsung received first High-NA unit late 2025, second H1 2026, deploying on 2nm / SF1.4. TSMC has stated it will not use High-NA at 2nm, A16, or 1.4nm, extending current-gen EUV with multi-patterning. If Intel/Samsung achieve cost-competitive 14A/SF1.4 ahead of TSMC A14, the 8-year TSMC node-leadership window compresses for the first time since 2018. Consensus bet is TSMC ROI-first posture is correct; the alternative is unpriced.

**Mature-node pricing reset (2026-2027).** TSMC has recycled mature capacity toward advanced (shrinking mature supply), while UMC/VIS/PSMC/Nexchip/Hua Hong expanded 2022-2024 on expected auto/IoT demand. Auto semiconductor inventory now normalizing → mature supply glut. Trendforce forecast: mature pricing enters "volume up, prices down" through 2026-2027. UMC 2H26 hikes + 15% supplier price cuts + PSMC / VIS pricing plans are inconsistent signals from a sector reaching pricing-discipline breakdown. GF Foundry 2.0 specialty-pivot is the pre-positioned defensive strategy.

## Investor heuristics

**Consensus framing: TSMC is a capex-cyclical with monopoly-adjacent margins.** TSM re-rated to ~24x FY26E through mid-2026 (vs 25-35x for monopoly-analogue comparables: ASML 35x, LVMH 25x, Visa 28x), the residual discount attributing ~10-15% to customer concentration (NVDA ~22% + AAPL ~18%) and ~10-15% to Taiwan risk. **The July 2026 tell**: TSM fell ~5% on a records-everywhere beat-and-raise (FY26 >40% growth, capex $60-64B); the market rotated from under-pricing the monopoly to fearing the capex cycle ("AI capex fatigue", margin-peak narrative), i.e. the capex-cyclical framing reasserted at the exact moment fundamentals maximally contradicted it. The framing remains internally inconsistent: a de facto monopoly on ~$250B of AI accelerator BOM through 2028 does not cycle with WFE, but consensus now demands 2027 demand confirmation, not more 2026 beats.

**Where consensus is likely wrong (non-consensus insights):**

1. **Advanced packaging is a separable, re-rateable franchise.** CoWoS + SoIC + COUPE approaching ~15% of TSMC revenue by 2027 at 55-60% gross margin, NVDA paying +20% pricing. Reported separately, the packaging franchise would deserve 35-40x forward earnings as a monopoly, tools-adjacent business. Consensus models it as wafer revenue, compressed to the TSMC blended multiple.

2. **Taiwan risk is mispriced as position risk, not thesis risk.** [[Research/2026-04-19 - TSM - Stress Test]] quantifies realistic downside at -85-95% permanent impairment under invasion or destruction scenarios, not the ~-30% embedded in bear cases. Arizona is 5-8% of capacity through 2030; "silicon shield" theory fails the Ukraine-precedent stress test; US defense of Taiwan is not an Article-5-equivalent treaty; Xi's 2027 PLA readiness deadline coincides with current bull-case horizons. The embedded Taiwan discount is too narrow for a 2027-2028 horizon.

3. **Intel Foundry equity optionality is over-priced relative to capacity economics: Apple preliminary 14A and 18A "two quarters ahead" complicate but don't resolve.** Intel 18A yields are "two quarters ahead of plan" per CFO Zinsner Q1 2026 with cost-target landing mid-2026; AWS + Microsoft + Tesla anchors confirmed; **Apple preliminary multi-year 14A deal disclosed WSJ May 8, 2026** with +14% single-day rally, scope-limited (entry-level M-series only) but materially upgrades Intel as a credible second-source for the gold-standard anchor customer. Q1 2026 IFS at $5.4B revenue / -$2.4B op loss / -45% op margin shows the unit economics: external Foundry revenue at $174M is up 5.6x YoY but still only 3.2% of segment revenue. **EMIB-T packaging cost arbitrage** ("low hundreds" vs $900–1,000 CoWoS Rubin-class) introduces a parallel-franchise optionality vector independent of wafer-share share-of-leading-edge. Break-even requires 20K+ wpm external volume through 2028, and the Fab 52 Arizona + Ohio timeline still doesn't support that scale even with Apple validation. Most-probable outcome refined: Intel Foundry as **a multi-anchor second-source on 18A/18A-P (MSFT + AWS + GOOG + Tesla + potential AAPL low-end + NVDA supporting silicon) AND a credible advanced-packaging participant via EMIB-T cost arb**, not yet a leading-edge scale alternative, but the "niche-second-source" framing was too narrow as of pre-2026 sector view; the credible-second-source framing now requires re-rating EMIB packaging as an attached annuity.

4. **Samsung Foundry is priced as memory + foundry optionality; both segments are margin-challenged.** Samsung Foundry reports losses; memory HBM market share fell 41% → 17% (Q2 2024 → Q2 2025) post-NVIDIA qualification failures. Tesla AI6 is a 2028 revenue event, not a 2026-2027 one. Samsung's foundry business alone is worth <$20B enterprise value on standalone yield trajectory; the parent trades as if 2nm GAA leadership is worth materially more.

5. **Mature-node foundries face asymmetric 2026-2027 earnings risk.** UMC, VIS, PSMC, GlobalFoundries priced as "non-AI beneficiaries" at 12-15x earnings. 2026 "volume up, prices down" reset + TSMC continued mature-capacity migration implies 2027 EPS revisions down 15-25%. GF's specialty-auto focus is defensive but not immune to the broader mature-node repricing.

6. **Rapidus is an out-of-the-money option not in consensus.** If 2nm pilot converts to small-volume HVM end-2027 with credible US/JP anchor customers (Intel-adjacent sovereign compute, Tenstorrent-class startups, small-volume defense), Rapidus creates the first leading-edge alternative TSMC has faced since Samsung's 2005 entry. Probability <30% but completely unpriced.

7. **Per Jensen's own testimony, the supply-chain depth is structurally not replicable.** [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]]: NVDA has ~$100B in explicit upstream commitments, CEO-to-CEO allocation with Morris Chang / C.C. Wei, co-developed silicon photonics ecosystem (Lumentum, Coherent, TSMC COUPE licensing). The TSMC-NVDA relationship is infrastructural rather than a supplier-customer contract. Any ASIC challenger (Google TPU, Amazon Trainium, Microsoft Maia) has to recreate this across 20+ upstream suppliers without CEO-level pre-commitment.

8. **"No second" logic-leader thesis is structurally robust but financially fragile.** TSMC's dominance is real; the fragility is that the entire AI infrastructure buildout rests on one company's Taiwan operations. Portfolio implication: any long-foundry exposure needs a paired Taiwan-event hedge (long defense LMT/NOC, long INTC call spreads as US-based foundry optionality, or outright put premium on TSM).

9. **TSMC's 2026–28 capex step-up is a supply response, not a margin peak — and it is the long-dated bear.** (2026-10-16) The Q3 call added a fourth new N3 fab, guided N2-family capacity to more than double in 2027 and A14 to be bigger than N2, while GM fell only to 66.4% on N2 ramp arithmetic; the market priced it as a peak (−1.8%). Wei's "no intention to leave food on the table for others" plus no secondary wafer market and a 5x-reticle CoWoS sole-source claim means TSMC controls allocation as well as price. The same capacity wave is what eventually ends scarcity rents (capital-cycle response); watch it as a 2028+ bear, not a 2027 event. Terafab: TSMC joins only as operator of its own lines ([[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]], [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]]).

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this sector. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the sector evidence above, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]]
- **Triggers that fired**:
  - Industry Semiconductors #15/#16 · geopolitical overlay: hypothesis: silicon shield is now dual-ledger (US $265B co-investment and Taipei converting TSMC-cluster tax receipts into defence >3% GDP + AI Ten Major Infrastructure), a fiscal event, not only a wafer/CoWoS event (per [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]]).
  - VLM §2 political ceiling: hypothesis: a visible cash transfer + defence/tech budget funded by the AI boom raises the political salience of TSMC-cluster rents inside Taiwan even as it funds the shield; CLOSE (blockade) is the opposite tail.
- **Disconfirming check**: Models agree the boom is already a Taiwan fiscal event: hunt the bear: the windfall is spent as a one-off cheque and does not finance the next growth cycle before AI capex slows (same durability question as [[Macro & Technology/Sustainability of AI Capex]]). Single falsifier: FY growth revisions reverse and the FY2027 budget slips into new borrowing / defence share <3% GDP.

## Related Research

- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]

### Vault research (sector-relevant)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Intel Q1 2026 sixth-consecutive-beat ($13.58B rev, $0.29 non-GAAP EPS, IFS $5.4B rev / -$2.4B op loss); 18A "two quarters ahead of plan" cost target mid-2026; EMIB-T H2 2026 cost arbitrage ($900–1,000 CoWoS Rubin vs "low hundreds" EMIB); Diamond Rapids slipped 2026 → mid-2027; Apple preliminary 14A deal (WSJ May 8, +14% rally); Tesla Terafab 14A volume 2029; Microsoft Maia 2/3 $15B contract; Nova Lake >90% TSMC N2
- [[Research/2026-04-19 - TSM - Stress Test]]: Taiwan invasion / blockade stress test; 8/9 bull-case assumptions rated 🔴; realistic downside -85-95% permanent impairment; drives the Taiwan-tail mispricing insight
- [[Research/2026-04-10 - Hybrid Bonding and BESI Revenue Impact]]: CoWoS / SoIC packaging ecosystem; BESI / EVG / ASMPT hybrid-bonding supply chain; relevant to TSMC advanced-packaging franchise economics
- [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]]: NVDA CEO testimony on foundry dependencies ($100B upstream commitments), supply-chain swarming, ASIC margin spread (65% vs 70%), China compute-sufficiency admission
- [[Research/2026-04-19 - Huawei Ascend Roadmap - news]]: Huawei Ascend 950PR/950DT/960/970 roadmap fabbed at SMIC with in-house HBM; quantifies the ~$40-50B China-domestic bucket structurally lost to TSMC
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis: N3 the binding AI constraint (AI ~60%→86% of N3 output 2026→2027, >100% util H2'26, ~2-yr cleanroom ceiling, TSMC kingmaker); binding-constraint migration CoWoS→power→silicon (power now in excess); Samsung/Intel foundry-diversification design wins (Tesla AI5/AI6 dual-track, Samsung into Nvidia DC supply chain)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: Q2'26 beat-and-raise the market sold (−5%): rev $40.2B +36%, GM 67.7% record, FY26 >40%, capex $60-64B + "next 3 years significantly higher", US $265B; Wei: packaging "limiting my customers' growth", EMIB-T overflow welcomed; N2 3% of revenue sold out; A14 pre-prod 2027

### Macro linkage
- [[AI Bubble Risk and Semiconductor Valuations]]: AI capex cycle is the demand driver for foundry advanced-node / advanced-packaging pricing power
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: SemiAnalysis projects TSMC 2028 capex ~$100B; "good people" single-digit pricing discipline is both durability signal and hidden option value
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Japanese PR/BARC supply chain risk to leading-edge foundry EUV lithography; TSM less exposed than Samsung/Hynix per Taiwan/Korean localization status

### Related sectors
- [[Sectors/Semiconductor Capital Equipment]]: WFE sector hub; demand is a derivative of foundry CapEx; shared customer-concentration tail risk
- [[Compute & AI Compute Accelerators]]: NVDA + AMD foundry dependency is the largest single leading-edge demand bucket
- [[Sectors/Custom Silicon & Networking Semiconductors]]: AVGO ASIC + hyperscaler XPU demand is the second-largest leading-edge bucket
- [[Sectors/NAND Memory & Storage]]: adjacent foundry-tech franchise; hybrid-bonding overlap with TSMC SoIC
- [[Sectors/Optical Networking & Photonics]]: COUPE / co-packaged-optics integration with TSMC advanced packaging
- [[Research/2026-08-12 - TSM AMAT LRCX KLAC - TSMC Board US29.4B Capex Sony JV - news]]
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]
- [[Research/2026-08-13 - INTC SMIC TSM - SMIC N+3 vs Intel 18A Metal Pitch Teardown - deep-dive]]
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]
- [[Research/2026-08-13 - INTC - Intel Should Raise Capital - deep-dive]]

- [[Research/2026-08-13 - TSM SONY TSMC Sony vs China CIS Ecosystem - deep-dive]]: Sony–TSMC Koshi CIS JV as stacked-sensor / physical-AI platform export
- [[Research/2026-08-13 - Superposition Seeing Stack Map US JP KR EU - deep-dive]]: EU SPIRIT CMOS-ROIC gap (weak foundry adjacency)
- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]
- [[Research/2026-08-15 - TSM NVDA - Microsoft Maia 300 TSMC - news]]: Maia 300 TSMC talks >300k by 2027; opposite of an Intel-18A foundry win

- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: Feynman onto A16; AP7/AP8 + SoIC ~50k wpm YE27 [1×]
- [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]]: Lai NT$10,000 cash + FY2027 budget: AI boom as Taiwan fiscal event; silicon shield funded from Taipei as well as the US Treasury
- [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]: H1 US-HQ 75.64%; Arizona H1 profit; HQ ≠ wafer share
- [[Research/2026-08-19 - TSM AVGO - TSPA Taiwan AI Five Tigers - news]]: system-platform foundry; industrial-density moat; bottleneck off CoWoS
- [[Research/2026-08-20 - TSM - TSPA US vs Taiwan Tech Podcasts - news]]: B2B Trust Economy vs Narrative Economy; no wafer print
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Wafer + advanced packaging short into 2027
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: N12 logic base die into SKH HBM4
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — TSMC 3nm >NT$400B 2H26 crown shift; AI tape-outs

- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]

- [[Research/2026-09-19 - Semis - Semi Doped MPC79 Conway Foundry Origins - deep-dive]]: Semi Doped MPC79/Conway — foundry/fabless split as deliberate invention (lambda rules, MPW, MOSIS), not Moore inevitability
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS — 2027 CoWoS demand 2.63M WE; YE27 270k wpm (TSMC 180k); ASIC/CPU mix dilutes NVDA share to 49%
- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: SemiAnalysis — CoWoS/packaging adjacency via NVL-domain inference map (foundry peripheral)

- [[Research/2026-09-23 - TSM CRWV NVDA - Semi Doped Daily Update September 23 - news]]: Semi Doped 23 Sep — TechInsights Apple A20 Pro on TSMC N2 commercial proof
- [[Research/2026-09-24 - TSM 000660 AMAT - SEMIVISION Taiwan Localization Supply Chain - news]]: SEMIVISION — Taiwan foundry moat as ecosystem time-to-HVM under localisation
- [[Research/2026-09-26 - INTC TSM AMAT - SemiAnalysis Intel Panther Lake Teardown - deep-dive]]: SemiAnalysis — Panther Lake teardown; Intel 18A vs TSMC foundry bar
- [[Research/2026-09-28 - NVDA - TSMC Chiayi Five More Packaging Plants - news]]: TSMC Chiayi +5 packaging → 10-plant hub; Phase II→2031; Phase III 198.65ha; packaging stays Taiwan vs overseas wafer
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-04 - SPCX - Musk Confirms TSMC Terafab Talks - news]]
- [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]] — allied foundries named displaced-demand beneficiaries of a China DUVi ban; SMIC 7nm weak
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]] — Goldman TSMC: N3 200k→220k / N2 140k→200k wpm end-2027/28; CoWoS 2.73M/3.48M wafers 2027/28; GM 67.5%/67.3% Q3/Q4 then 67.8% 2028; Texas after 2032; Terafab an "emerging competitor"
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct: Musk confirms TSMC early talks on the $119B Terafab; Intel still the only other named partner; TSM +1.13%, INTC down
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: SK hynix HBM base-die team evaluating Intel process (feasibility only; TSMC PDK switch cost)
- [[Research/2026-10-08 - SPCX INTC TSM - Musk Rejects TSMC Terafab Takeover Intel 14A Sublease - news]] — Musk rejects a TSMC Terafab takeover ("we will build and run the fab"); Intel reaffirms its 14A role; TSMC at most a sublessee
- [[Research/2026-10-09 - SPCX AMAT LRCX KLAC - Terafab JETI Four-Phase Up to 119B Eligible Investment - news]] — Terafab four-phase JETI; owner-run fab claim; sub-2nm via partners [1×]
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]] — Semi Doped 8 Oct: TSMC revenue +51% YoY; Siemens EDA agentic AI on TSMC nodes; muted stock reaction

- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]] — Intel/Qualcomm CPU hikes as TSMC wafer+CoWoS pass-through; Rapidus/MediaTek 2nm fringe
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — TSMC Q3 $44.6–45.8B guide; 2026 $60–64B capex; Musk Terafab sublease colour
- [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]] — TSMC Q3'26 call: capex step-up, extra N3 fab, N2 >2× 2027, CoWoS 5x sole-source, no secondary wafer market
- [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]] — TSMC Terafab condition: TSMC-run lines only
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]] — Semi Doped 15 Oct: Q3 recap; Terafab 'run by TSMC'; ASML EUV price rises as pass-through
- [[Research/2026-10-16 - TSM AMAT LRCX KLAC NVDA 000660 - Vocus TSMC Q3 Broker Views Capex Band and 2028 EPS Dispersion - deep-dive]] — Brokers: GM cut while revenue raised; overseas dilution 2pp → 3–4pp; 2028 EPS NT$165–217
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — MS: foundry mid-to-late cycle; TSMC OW NT$3,088
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — TSMC Arizona Fab 2 construction complete; Texas/TeraFab only if TSMC runs the fab; UBS $105B 2028 capex; Japan up to $21B for GF US complex
- [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]] — Samsung taps TSMC N3 for NVHBM base dies (first HBM-stage cooperation); Fab 18 ×2 N3 1H27/1H28, Arizona F2 3Q27, Kumamoto F2 2028; SF2 ~60% vs N3 >90% yield (industry est.)
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]] — Terafab: first ASML EUV mid-2027; Grimes phase 1 late 2029, volume mid-2030 on reported Intel 14A, behind Intel 14A HVM (2H28) and TSMC A12 (late 2029)
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]] — SemiAnalysis DC Industry Model: +51.2 GW ex-China IT capacity in 2027 (39.4 GW operational/under construction), ~$1.36T leases 1Q–3Q26, −6.6 GW Q1'27 deficit flipping to ~9.7 GW shell surplus by Q4'28; HBM bits +27% 2027 [1×: SemiAnalysis]
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]] — Samsung M2800 modem to 2nm; Qualcomm evaluating Samsung 2nm for Snapdragon; Samsung 4nm capacity reorganised toward HBM base dies; TSMC Kaohsiung construction suspension

## Log

### 2026-09-28
- [[Research/2026-09-28 - NVDA - TSMC Chiayi Five More Packaging Plants - news]]: TSMC Chiayi +5 adv packaging plants (→10); Phase II by 2031; Phase III NSTC consult; most advanced packaging remains Taiwan-anchored — conviction/status unchanged on active theses.
- [[Research/2026-09-26 - INTC TSM AMAT - SemiAnalysis Intel Panther Lake Teardown - deep-dive]]: SemiAnalysis Panther Lake teardown — Intel Foundry 18A shipped-leadership narrative stress-tested at die level vs TSMC competitive bar.
### 2026-04-22
- Initial sector note created via subsector split from [[_Archive/Sectors/Semiconductors]] — pending prompt-fill of sector analysis sections.
- Reordered sections: Active Theses moved to first position per Sector Template / CLAUDE.md §Sector Notes (MOC navigation goes first).
- Sector fill (web-primary + vault-secondary): populated Key industry questions, Industry history, Competitive dynamics, Product level analysis, Acquisitions and new entrants, Macro shifts, Investor heuristics, Related Research. Status flipped draft → active (8 sections filled ≥ 5 threshold). Web sources: TSMC Q1 2026 (70% share, 74% ≤7nm, 58.8% GM, N2 HVM); Samsung SF2 55-60% yield + Tesla AI6 $16.5B; Intel 18A HVM at Fab 52 + AWS/MSFT anchors; SMIC N+2 at 15-46%; Rapidus IIM-1 2nm pilot; GF Foundry 2.0; UMC/VIS/PSMC/Hua Hong/Nexchip/Tower mature tier; foundry history (Chang 1987 → UMC → Samsung 2005 → GF 2009 → IBM 2014); CHIPS Act finalized ($7.86B Intel / $6.6B TSMC / $4.75B Samsung); advanced packaging (CoWoS 35K→130K wpm, Foveros, I-Cube); High-NA EUV split. Vault-secondary: TSM Stress Test, Hybrid Bonding/BESI, Jensen moat interview, Huawei Ascend roadmap.

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: $100B 2028 capex + "good people" pricing discipline validates monopoly-rents thesis for TSM; ASML sold out adds upstream tail-risk. Sector-level implication reinforces the "leading-edge de-facto monopoly" core framing.
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Leading-edge PR/BARC supply chain (Shin-Etsu, TOK feed TSMC too); Taiwan localization farther along than Japanese per source — TSM less exposed but not zero. Adds a fifth unmodeled foundry supply-chain vector.

### 2026-04-29
- Addressed user callouts: 3 pinned `[!question]` callouts on the sector. (i) Advanced packaging capability + yield delta TSMC vs Intel vs Samsung + TSMC CoWoS roadmap → new subsection "Advanced packaging — capability + yield comparison" added to §Product level analysis (4-vendor table + 5-item TSMC roadmap: CoWoS-L 12-stack, CoPoS, COUPE, SoIC-X pitch shrink, glass interposer R&D). (ii) Process architecture divergence INTC/Samsung/TSMC at leading edge → new subsection "Process architecture divergence" added to §Product level analysis (5-vendor table + 3 live divergence signals: backside-power timing, High-NA EUV bet, density convergence with DTCO shift). (iii) Rapidus threat / volume capacity / specs / packaging / yields → existing Rapidus subsection materially expanded with Volume Capacity Through 2030 (~25K wpm IIM-1 → 50-75K wpm 2030 if IIM-2 funded), Advanced Packaging (TEL hybrid-bond partnership), Threat Assessment by Vector (4 vectors), and capital-need framing ($15-20B total to HVM vs ~$5.7B committed). Callouts marked addressed in place; `[[pinned]]` markers retained per perpetual-revisit semantic — re-open by deleting the `→ Addressed`/`Prompt`/`Response` blocks when new data warrants. Conviction unchanged.

### 2026-05-12 (/sync)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Updated §Product level analysis → Intel Foundry — 18A to 14A: integrated Q1 2026 IFS actuals ($5.4B rev / -$2.4B op loss / -45% op margin, $174M external up 5.6x YoY), CFO Zinsner "two quarters ahead of plan" yield datapoint (cost target mid-2026 vs industry-standard 2027), Tesla Terafab 14A volume 2029 + Apple preliminary 14A deal (WSJ May 8 + 14% rally, entry-level M-series scope), Microsoft Maia 2/3 $15B contract, Nova Lake >90% TSMC N2 (Intel Products structural N2 dependency through 2027), and EMIB-T H2 2026 cost arbitrage ("low hundreds" vs $900–1,000 CoWoS Rubin). Updated §Investor Heuristics #3 from "niche second-source" framing to "credible multi-anchor second-source on 18A/18A-P + EMIB packaging franchise" — Apple validation materially upgrades the credibility while wafer-share scale economics remain gated by Fab 52 + Ohio capacity timeline. Sector framework unchanged: leading-edge de-facto monopoly intact; Intel optionality re-rated incrementally positive. Conviction unchanged on TSM (low — Taiwan tail dominates).

### 2026-05-19 (/sync)
- Cross-sector propagation from [[Macro & Technology/800VDC Adoption]]: Macro note (created 2026-05-18, enhanced 2026-05-19) covers 800VDC rack-architecture transition + new quant-screening framework (AI-DC Rev/OP %, ROIC/EV-EBIT LTM) across the six-layer value chain. Foundry relevance: indirect — TSMC produces NVIDIA Rubin/Rubin Ultra under the Kyber 800VDC reference, with power-delivery thermal envelope at >2,000A per processor affecting CoWoS-L substrate design choices (the same packaging franchise tracked in §Product level analysis here). The 800VDC transition does not directly change wafer or CoWoS economics, but widens TSMC's silicon-vendor concentration as power-delivery integration becomes another design-in lock-in vector. SiC fab capacity additions (Wolfspeed Mohawk Valley, ROHM India, STMicro Catania, onsemi Czech, Infineon Kulim) and GaN-on-Si fabs (Innoscience Suzhou, GlobalFoundries) are tracked in the macro's Layer 4 — these are foundry adjacencies outside the leading-edge logic stack but matter for the wide-bandgap power-electronics ramp. No conviction changes (TSM low — Taiwan tail dominates).

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: Integrated into §Macro shifts (AI capex is the foundry demand cycle) — N3 is THE binding leading-edge constraint (AI ~60%→86% of N3 output 2026→2027, effective util >100% H2'26, ~2-yr cleanroom capacity ceiling → zero-sum allocation, TSMC kingmaker); binding-constraint migration CoWoS→power→silicon (power now modeled in *excess* of compute). Capacity scarcity is the customer-pressure mechanism building Samsung/Intel diversification (Tesla AI5/AI6 dual-track, Samsung into Nvidia DC supply chain) — feeds Key Question #1's 2-of-3-oligopoly path. Sector framework unchanged; reinforces leading-edge-monopoly + pricing-power core. Snapshot: [[_Archive/Snapshots/Semiconductor Foundries (pre-sync 2026-06-06-211354)]]

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: Q2'26 rebase — node table to Q2 actuals (N5 33 / N3 30 / N2 3 / mature ~23; HPC 66% of revenue), GM anchor 58.8%→67.7%, FY26 guide >40% (~$170B) + capex $60-64B with "next 3 years significantly higher", US commitment $165B→$265B. Key Question #3 answered directionally: Wei — packaging "so tight it's limiting my customers' growth", AP 10-20% of capex, overflow welcomed to EMIB-T/OSATs (first at-scale qualification path for a CoWoS alternative). §Investor heuristics updated with the sell-the-beat tell (market refused to re-rate a maximal print — capex-cyclical framing reasserting; 2027 demand confirmation now the gate). Snapshot: [[_Archive/Snapshots/Semiconductor Foundries (pre-sync 2026-07-24-234253)]]

### 2026-08-12
- [[Research/2026-08-12 - TSM AMAT LRCX KLAC - TSMC Board US29.4B Capex Sony JV - news]]: TSMC US$29.4B board appropriations + Sony JV
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]: CoWoS near-balance signal

### 2026-08-13
- [[Research/2026-08-13 - INTC SMIC TSM - SMIC N+3 vs Intel 18A Metal Pitch Teardown - deep-dive]]: SMIC N+3 pitch cherry-pick ≠ leading-edge catch-up; 18A 36 nm M0 is PowerVia DTCO.
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]: packaging constraint splits; EMIB-T contests largest packages, TSMC extends into cooling/photonics.
- [[Research/2026-08-13 - INTC - Intel Should Raise Capital - deep-dive]]: $40B raise is a hypo, not a disclosed action.
### 2026-08-14
- [[Research/2026-08-13 - TSM SONY TSMC Sony vs China CIS Ecosystem - deep-dive]]: Koshi CIS JV is 2029 volume / METI-anchored cluster, not a 2026 foundry P&L print; qualification of bonding/stacking steps is the WFE tell.
- [[Research/2026-08-13 - Superposition Seeing Stack Map US JP KR EU - deep-dive]]: SPIRIT treats advanced CMOS-ROIC as a planned EU gap — second-order foundry adjacency only.

- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]: EDN/Wccftech N2 20k→100k wpm YE26; N3 180k early; N2 3% Q3; 50% rumor grade — not TSMC IR.

### 2026-08-15
- [[Research/2026-08-15 - TSM NVDA - Microsoft Maia 300 TSMC - news]]: custom-ASIC loading on tight CoWoS remainder; Maia-on-TSMC weakens the 18A-external-customer LOW leg — [1×].
- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: A16/Feynman pull-forward + SoIC 50k wpm YE27 supports packaging-annuity; exclusivity/2028 commit unconfirmed.

### 2026-08-18
- [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]]: Q1 15.43% / H1 14.15% / FY 11.05% (39-year high) funds cash transfer + defence >NT$1.12T + NT$40.6B AI infrastructure. First-populated §Mental Models (empty scaffold + qualifying fiscal/shield content).

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]: Arizona recast as customer-pull; 75.64% is the commercial centre-of-gravity, not a factory map.
- [[Research/2026-08-19 - TSM AVGO - TSPA Taiwan AI Five Tigers - news]]: Five Tigers = design+logic+OSAT+ABF+rack; competitive unit chip→package→rack→AI factory.

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Leading-edge wafer + advanced packaging still short into 2027 on shipment clock — no conviction/status change.
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: TSMC N12 as SKH HBM4 logic base die — annuity colour only — no conviction/status change.

### 2026-09-10
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — TrendForce TSMC 3nm >NT$400B 2H26 to displace 5nm revenue crown on Apple/Nvidia/AMD AI tape-outs; advanced share >70% — no conviction/status change.

### 2026-09-12
- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]: ASML formal High-NA + 12-inch mask commitments from TSMC (A10/A11 ~2030) and Samsung; Intel Foundry already running Panther Lake High-NA layers in HVM.

### 2026-09-17
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]: ABF Very Tight + High-NA 12" photomask coalition; GPU Balanced — packaging/memory bind before foundry CUDA capacity.
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]: Hyperscaler peer demand floors (ORCL/MSFT) as sustained CoWoS/advanced-node pull.


### 2026-09-23
- [[Research/2026-09-19 - Semis - Semi Doped MPC79 Conway Foundry Origins - deep-dive]]: MPC79 load test + Mead-Conway dimensionless rules + MOSIS pipeline — load-bearing origin of pure-play foundry operating system; Soft Semis industry-structure memory, not a TSMC print.
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS — 2027 CoWoS demand 2.63M WE; YE27 270k wpm (TSMC 180k); ASIC/CPU mix dilutes NVDA share to 49% — conviction/status unchanged on active theses.

### 2026-09-24
- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: Peripheral foundry/CoWoS color from MoE NVL-domain serving map

### 2026-09-26
- [[Research/2026-09-23 - TSM CRWV NVDA - Semi Doped Daily Update September 23 - news]]: Semi Doped 23 Sep — TechInsights confirms Apple A20 Pro on TSMC N2 in shipping iPhone 18 Pro — commercial-scale N2 yield with Apple anchor — conviction/status unchanged on active theses.
- [[Research/2026-09-24 - TSM 000660 AMAT - SEMIVISION Taiwan Localization Supply Chain - news]]: SEMIVISION 24 Sep — localisation reframes foundry advantage as cluster response time / time-to-HVM, not subsidised fab count — conviction/status unchanged on active theses.

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — Qualcomm/MediaTek/Apple A20 Pro on TSMC 2nm wave + panel-level packaging colour at 3D IC — leading-edge fill adjacency — conviction/status unchanged on active theses.

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap — merchant PIC wafer starts + Photonics-SOI scarce; CPO accrues in TSM SoIC bonding not bare-wafer ASP — no conviction/status change.
- [[Research/2026-10-04 - SPCX - Musk Confirms TSMC Terafab Talks - news]]: Musk confirms TSMC–Terafab Texas collab talks; Culpan most-likely own/operate colour; no node/capacity/timeline — foundry-ops optionality colour — no conviction/status change.
- [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]: Soft — Micron HBM4E/NVHBM base die believed on TSMC 3nm-class; logic-base-die foundry wallet into custom HBM — no conviction/status change.

### 2026-10-05
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]]: Soft — CTS DUVi ban push names TSMC/Intel/Samsung as displaced-demand beneficiaries; SMIC 7nm yields weak in spring 2026 — parallel-market (Industry #16) colour — no conviction/status change.

### 2026-10-07
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]]: Goldman's TSMC path — capacity held, GM dip on N2 ramp then recovery, capex up on equipment inflation + Texas — keeps incremental leading-edge and CoWoS capacity in Taiwan through 2032; Terafab named an "emerging competitor" alongside Intel and Samsung for the 15 Oct call — no conviction/status change.

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: Terafab tilts toward TSMC know-how — optionality for TSM, dilution (not exit) for Intel Foundry's anchor-customer story; TSMC 15 Oct call is the next read — no conviction/status change.
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: an Intel base-die feasibility look by SK hynix is the first memory-customer probe of IFS for HBM; PDK-switch cost keeps HBM4/4E base dies at TSMC — no conviction/status change.
- [[Research/2026-10-08 - SPCX INTC TSM - Musk Rejects TSMC Terafab Takeover Intel 14A Sublease - news]]: reverses the 10-05 "Terafab tilts toward TSMC know-how" read at the announced-structure level — Intel 14A licence + self-operation, TSMC capped at tenant, and Intel's role may be licence-only (IFS revenue unclear). Cross-thesis: TSM optionality read weakened, INTC CLOSE leg evidence-away (both logged) — no conviction/status change.
### 2026-10-09
- [[Research/2026-10-09 - SPCX AMAT LRCX KLAC - Terafab JETI Four-Phase Up to 119B Eligible Investment - news]]: Terafab filings claim sub-2nm-class via partnerships; owner-operator path (Musk) with optional foundry sublease — still no process partner contract.

### 2026-10-10
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]]: TSMC +51% YoY AI demand; growth largely priced; Siemens EDA agentic flow colour.

### 2026-10-13
- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]]: Intel/Qualcomm CPU hikes as TSMC wafer+CoWoS pass-through; Rapidus/MediaTek 2nm fringe
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: TSMC Q3 $44.6–45.8B guide; 2026 $60–64B capex; Musk Terafab sublease colour

### 2026-10-16
- [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]]: Q3 GM 66.4%, Q4 $52.3–54.3B, FY26 ~44%, extra Tainan N3, N2 >2× 2027, CoWoS 5x sole-source + EMIB-T backup, High-NA 2030; investor heuristic #9 added; cross-thesis sweep: INTC 18A/EMIB-T leg weakened at the packaging layer (logged on INTC via Terafab entry), no foundry peer contradicted.
- [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]]: TSMC must run any Terafab fab → two-operator campus; Texas optionality for TSM, 14A-coexistence fork for INTC.

### 2026-10-17
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: confirmatory Q3/Terafab recap; ASML EUV price rises and 2029–30 slot rationing are a cost TSMC passes through and an allocation lever for whoever holds slots ('T' customer hint = Terafab per Culpium, one outlet); no foundry peer contradicted.

### 2026-10-18
- [[Research/2026-10-16 - TSM AMAT LRCX KLAC NVDA 000660 - Vocus TSMC Q3 Broker Views Capex Band and 2028 EPS Dispersion - deep-dive]]: first sell-side read that price lags node/location cost; concurrent multi-node demand (N2 3%→8%, N3 30%→33%).
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: supportive positioning frame.

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: Arizona Fab 2 to tool-in and TSMC's 'run it ourselves' condition on TeraFab extend the US build on TSMC's terms; Japan's up-to-$21B GF offer adds subsidised duplication (Industry #15).
- [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]]: NVHBM base dies on TSMC N3 for all three memory vendors add a new logic-die demand line to N3 (Fab 18 ×2 1H27/1H28, Arizona F2 3Q27, Kumamoto F2 2028); Samsung Foundry SF2 (~60% vs N3 >90% yield, industry est.) is validating as overflow; the N3 "allocation ceiling" shared with HPC/smartphone is the bottleneck flag. Cross-thesis sweep: TSM validates; no peer contradiction.

### 2026-10-20
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]]: Terafab re-anchors to a copied Intel 14A process on conventional EUV (no FEL), at least 1.5 years behind Intel's own HVM and behind TSMC A12, which is in tension with Wei's 'TSMC must run it'; both operator stories stay live. Cross-thesis sweep: INTC validates (external 14A use); TSM operator-role read challenged but not a named TSM assumption.

### 2026-10-21
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]]: N3 co-binding with HBM; CoWoS sized to front-end wafers; supportive for TSM 2027 capex ≥$70B leg.

### 2026-10-23
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: Samsung Foundry back in contention for high-volume flagship mobile logic (M2800 modem 2nm; Qualcomm evaluating SF2 for Snapdragon — evaluation, not a win) and redeploying 4nm toward HBM base dies [1×]. Cross-thesis sweep: [[Theses/TSM - Taiwan Semiconductor]] "no second" at mobile logic — touched, not contradicted yet (Outstanding Question added on TSM). TSMC Kaohsiung scaffolding collapse suspended some construction (not a fab delay as reported).
