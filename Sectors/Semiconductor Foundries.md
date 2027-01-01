---
publish: true
date: 2026-12-09
tags: [sector, moc]
status: active
---
# Semiconductor Foundries

## Active Theses
- [[Theses/TSM - Taiwan Semiconductor]]: Taiwan Semiconductor (leading-edge foundry monopoly / 92% ≤7nm share / N2 +20% premium / Taiwan-tail risk materially higher than thesis-modeled)

## Key industry questions
1. Does leading-edge become a durable monopoly or a 2-of-3 oligopoly by 2028? TSMC is 72.5% of top-10 foundry revenue (TrendForce Q2 2026, $40.2B of $53.49B; 70.2% at Q2 2025) and ~92% of ≤7nm wafers (Q2 2025 basis); Samsung (5.9%, down from 7.3%) and Intel (~2%) each need ONE external anchor at N2-class to matter. Tesla AI6 ($16.5B on Samsung Taylor 2nm, through 2033; volume 2H27 and reportedly slipped ~6 months [1×: Tom's Hardware]) and AWS AI Fabric + Microsoft on Intel 18A are the binary validation tests already in play; Samsung's Q3 2026 release cites 2nm orders from HPC customers 'including major hyperscalers', and a pitch of 2nm as second source for Graviton 6 / Axion 3 (partial, ~2028) is unconfirmed [1×: JUKAN05 via 456X].
2. Is the 2nm-era ~+50% wafer-cost step (N3 ~$20K → N2 ~$30K) absorbed by end-customer ASPs or compressed into design-cycle delays? Apple holds ≥50% of 2026-2027 N2 allocation; NVDA pre-booked A16 exclusively; the marginal ASIC customer is re-qualifying on Samsung or skipping a node.
3. Does advanced packaging (CoWoS, Foveros, I-Cube) become the new pinch-point replacing logic wafers as the leading-edge constraint? TSMC CoWoS scaling 35K → 75K → 130K wpm (2024 → 2026 → 2027; UBS and DIGITIMES now put TSMC at ~180k wpm by YE27 against demand above that), 100% in Taiwan (Kaohsiung + Chunan), is the single largest foundry capex bucket shift of this cycle. **Q2'26 answered directionally**: Wei: packaging capacity "so tight that now it's limiting my customers' growth"; AP now 10-20% of a $60-64B capex; overflow openly welcomed to EMIB-T/OSATs (Google TPU v9 reportedly evaluating EMIB), the first at-scale qualification path for a CoWoS alternative, framed by TSMC as relief rather than threat.
4. Can Intel Foundry survive operationally separate from Intel Products at 14A? Anchor wins (AWS + Microsoft on 18A, Google likely to follow) prove technical viability; break-even needs 2+ 14A customers with committed volume; at Q3 2026 (29 Oct) the 14A 0.9 PDK went to select customers on schedule, external Foundry revenue reached ~$411M (mostly a nonrecurring programme), management still holds 14A capacity until customers commit, and the H1 2027 commit-or-slow deadline stands with no firm 14A commitment beyond Tesla disclosed.
5. Does Rapidus' IBM-tech 2nm Chitose pilot convert to credible small-batch foundry in 2027-2028 and split US/JP customers from TSMC? ¥267.6B first-round funding plus $4B METI commitment; IIM-1 cleanroom activated mid-2025; a preliminary PDK has reached ~10 early adopters out of 60+ companies in talks, and the full PDK (due 2H 2026) was not confirmed released at 3 Dec; METI approved a further ¥631.5B (~$4.0B) in April; mass-production target end-2027.
6. How permanent is the China-domestic foundry split? SMIC targeting 5x total 7nm/5nm output by 2027; Ascend 950PR shipped Q1 2026 on SMIC N+2 at 15-46% yield; Huawei Atlas 950DT SuperCluster (524 EFLOPS FP8) is the first non-NVDA + non-TSMC hyperscale AI architecture. SMIC Q3 2026 printed a record ~$3.19B revenue (+6% QoQ), 29.9% gross margin (guide 26-28%) at 97.3% utilisation, with Q4 guided +4-6% at 26-28% margin, and its Q2 2026 share rose to 5.4% (#3, half a point behind Samsung). Separate-supply-chain permanence removes a ~$40-50B AI-compute bucket from TSMC.
7. Is the mature-node (≥22nm) segment entering a 2026-2027 "volume up, prices down" reset as TSMC recycles mature capacity toward advanced while UMC/VIS/PSMC/Nexchip price-compete on excess? **Q3 2026 prints leaned against the reset**: UMC utilisation 85% → 92%, gross margin 34.0% (32.5% Q2), ASPs guided 'firm' into Q4 and the board added ~$3.2B of capex for Singapore and Tainan; GlobalFoundries printed a record 31.4% non-IFRS gross margin on $1.899B (+13% YoY) and guided Q4 to $2.0B, with 2027 net capex ~$4B (a third on customer prepayments). Unconfirmed 2027 TSMC price notices (reports range 3-6% to 10%, mature nodes included) point the same way; the risk is a 2027-28 capacity response (UMC, GF, Hua Hong all adding) rather than a 2026 glut.
8. Does High-NA EUV ($380-400M per scanner) adoption by Intel (14A) and Samsung (SF1.4) leapfrog TSMC's multi-patterning posture at A14? TSMC has explicitly stated it will not use High-NA at 1.4nm, and the Q3 2026 call dated its adoption to ~2030. The TSMC ROI-first bet is consensus; a Samsung/Intel process-lead swap would be the largest foundry realignment in 20 years.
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

9 December 2026. The [Q3 foundry survey from TrendForce](https://www.trendforce.com/research/download/RP261201MT3) kept the top five rankings unchanged but recorded 3nm overtaking 5/4nm as TSMC’s largest node and Samsung gaining from HBM4 base dies. A captive base-die ramp improves fab utilisation and learning without demonstrating that an independent merchant accelerator customer can transfer its design at comparable yield, cost and speed.

**TSMC leads merchant advanced logic; captive base-die output is a separate competitive segment.** TrendForce Q2 2026 foundry rankings by revenue (top-10 total $53.49B, +11.5% QoQ): TSMC 72.5%, Samsung 5.9%, SMIC 5.4%, UMC 3.9%, GlobalFoundries 3.2%, Hua Hong ~2.4%; the tail was Vanguard 0.9%, Tower 0.9%, Nexchip 0.8%, Powerchip 0.8% at Q2 2025 and the 7th-10th ordering is not verified for Q2 2026. The Q2 2025 comparison (TSMC 70.2%, Samsung 7.3%, SMIC 5.1%, UMC 4.4%, GF 3.9%) shows TSMC +2.3pts and Samsung -1.4pts in a year; the Q3 2026 ranking is due around mid-December. Leading-edge (≤7nm) concentration tighter still: TSMC ~92%, Samsung ~5%, Intel ~2%, SMIC ~1% (Chinese-domestic only), on a Q2 2025 basis.

**Yield divergence is the binary gating variable.** TSMC N2 reported 90%+ at mature and 65-80% at ramp phases; Samsung SF2 climbed 30% → 50% → 55-60% through 2025, remains below the 65-70% survival threshold; SMIC N+2 runs 15-46% across Huawei Kirin 9030 and Ascend 910C; Intel 18A improving ~7%/month, entering 2026 at reported 65-75%. Yield directly drives the gross-margin gap: TSMC 66.4% Q3 2026 (67.7% record in Q2; the 130bp step-down is N2 ramp arithmetic, Q4 guided 65-67%) vs Samsung Foundry still loss-making (non-memory unit loss ~₩2T in Q3 per unconfirmed ZDNet estimate; Samsung cites 'notable' foundry revenue and earnings improvement and guides Q4 foundry earnings higher again). Samsung SF2 sits near ~60% against N3 >90% in industry estimates, not company disclosure.

**Customer-lock-in is asymmetric and anchor-customer-driven.** Apple takes ≥50% of N2 allocation 2026-2027 and treats TSMC as sole foundry. NVDA took A16 exclusivity for Feynman (2027). Samsung won Tesla AI6 ($16.5B, through 2033) plus AMD EPYC Venice dual-foundry talks. Intel 18A locked AWS AI Fabric (multi-billion) plus Microsoft. Each non-TSMC leading-edge foundry survives on 1-2 anchor customers, not a diversified book, which means any single anchor loss is existential.

**Pricing power is now nakedly divergent.** TSMC N2 prices at ~$30K/wafer (+~50% vs N3 ~$20K); full 2026 price hikes 5-10% across advanced nodes announced, and 2027 notices are reported at 3-6% (one outlet) to 10% (Nikkei via Wccftech) with a further reported 10-15% premium for HPC volume above commitment, none confirmed by TSMC. Samsung undercut TSMC 2nm pricing to ~$20K (33% discount) to buy customer re-qualification trials. UMC + VIS + PSMC + Nexchip raised 2H26 mature-node quotes +5-10% while selectively cutting supplier contracts −15%; the Q3 2026 outcome was firm ASPs and UMC utilisation of 92% rather than the discipline collapse the vault expected in April, so the mature-tier reset is now a 2027-28 capacity-response risk, with TSMC's redirection of mature capacity to advanced having tightened rather than loosened supply. IDC expects pure-play foundry revenue to grow 27% to $303B in 2027, with TSMC at 77% and another high-single-digit increase in foundry prices [web: eetasia.com]; it also sees mature nodes tightening as Samsung and TSMC retire 8-inch and older capacity, with utilisation around 90% or higher at several mature-node foundries [web: eetasia.com]. The tightening therefore extends pricing support to non-leading-edge foundries, although IDC forecasts their 2027 revenue growth at a lower 13% [web: eetasia.com].

**Advanced packaging has become a second foundry franchise.** TSMC CoWoS scaling 35K → 75K → 130K wpm (2024 → 2026 → 2027), >50% of 2026 CoWoS pre-booked by NVDA at +20% pricing. Intel Foveros / EMIB capacity scaling +150% / +30% in New Mexico; Intel has confirmed some customer designs have ported from CoWoS to Foveros without modification. DIGITIMES puts 2027 TSMC CoWoS customer demand at ~2.165M wafers (~180k/month, TSMC 85.8% of AI-accelerator packaging) against Nomura capacity of ~1.81M, a ~355k gap [est.], and Wei's Q3 call confirmed 5x-reticle CoWoS in production, 9x and 14x in development, and a 'little bit shortage on the back end'. Samsung I-Cube in volume ramp targeting NVDA as secondary partner. OSATs (ASE VIPack, Amkor, SPIL) absorb lower-end InFO and overflow. Packaging capacity is now the 2021-equivalent of leading-edge wafer capacity as the binding AI-supply constraint.

> [!question] 2026-04-29 → Addressed 2026-04-29 [[pinned]]
> **Prompt:** *What is the yield / product capability delta between Intel and TSMC's advanced packaging businesses. Does TSMC have improvements to its COWOS process that is under development.*
>
> **Response:** TSMC leads on platform breadth (CoWoS-S/L + SoIC-X + COUPE), volume scale (10-15× competitor capacity) and pitch advance (SoIC-X 9µm vs Foveros Direct ~12µm); Intel matches only on backside-power + packaging combination (closing in late 2026 with TSMC A16). TSMC roadmap: CoWoS-L 12-stack HBM (2027), CoPoS panel substrate (2028+), COUPE volume with NVDA Spectrum-X (2027), SoIC-X sub-5µm pitch, glass interposer R&D. Full table + roadmap detail in §Product level analysis → Advanced packaging — capability + yield comparison.

**Geographic diversification is aspirational at leading edge through 2028.** TSMC Arizona Fab 21 (N4) reached yield parity with Taiwan in ~2 quarters (2025); Fab 2 (N3) was pulled in to 3Q27 volume with tool move-in under way (Q3'26 call), N2 follows in later Arizona fabs, A16 in Arizona 2029+. Arizona is 5-8% of total capacity at 2030 full-ramp. Samsung Taylor (2nm) is starting operations, Samsung's Q3 release anticipating commencement and SamMobile reporting an early start in September, with Tesla volume guided to 2H27. Intel Ohio Fab 52 delayed from 2025 to 2030. Leading-edge through 2028 is >95% Taiwan-physical regardless of accounting-share redistribution. Demand for TSMC capacity extends to optical DSPs, where TrendForce reports waits exceeding a year [1×: TrendForce via benzinga.com]; three additional advanced factories are planned by mid-2028, making the 14 January 2027 capex guidance an expectation test rather than an immediate source of supply ([[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]). IDC forecasts China's share of wafer fabrication capacity rising from 35% in 2026 to 41% in 2030, while Korea's capacity declines as Samsung leaves domestic 8-inch foundry and focuses advanced nodes on Texas [web: eetasia.com].

## Product level analysis

### TSMC — the reference foundry node stack

| Node | Status 2026 | Use case | Revenue share Q3 2026 (Q2 2026) |
|---|---|---|---|
| N5/N4/N4P family | Mature HVM, workhorse | AAPL A-series 2020-2024, NVDA Hopper/Ada, AMD Zen 4/5 | 28% (33%) |
| N3/N3E/N3P | HVM; the binding AI constraint; extra Tainan fab 1H28 | AAPL M5/A18 Pro, NVDA Blackwell/Rubin, AMD Zen 5/Turin | 33% (30%) |
| N2 | HVM Q4 2025, ramping; sold out; N2-family capacity more than doubles in 2027 | AAPL A20 Pro / M-series, AMD EPYC Venice, AI accelerators | 8% (3%) (→35%+ by 2028) |
| N2P | 2026 refresh | Backside-power preview | — |
| A16 | Late 2026 HVM | Super Power Rail backside; NVDA Feynman exclusive (unmentioned on Q2'26 call) | — |
| A14 / A14P | Risk production 2027, volume 2028; A13/A12 derivatives 2029; 'bigger than N2' on customer engagement (Q3'26 call) | 2nd-gen nanosheet | — |
| N7/N7P/N6 | Mature HVM | Prior-gen AI, networking | 10% (11%) |
| 16/28/mature | Declining share | Auto, IoT, industrial | ~21% (~23%) |

**Advanced packaging**: CoWoS-S (silicon interposer, HBM-adjacent GPU logic: NVDA H100/H200/B200), CoWoS-L (large interposer, 8-stack HBM: NVDA B300/Rubin, AMD MI325X), SoIC-X (hybrid bonding, 3D stacking: AAPL M5, NVDA Rubin Ultra, AMD 3D V-Cache), InFO (lower-cost fan-out for phones/edge), COUPE (Compact Universal Photonic Engine: AMD risk production Feb 2026).

### Samsung — SF2 and SF1.4 gate-all-around

SF2 (2nm GAA) entered mass production Q4 2025. Anchor products: Exynos 2600 (consumer phone), Tesla AI6 (2028 first-in-vehicle, $16.5B through 2033, Taylor TX), AMD EPYC Venice (negotiation). SF1.4 (1.4nm "SF2X") in development with High-NA EUV. Yield trajectory 55-60% (Nov 2025) → 65-70% target end-2026 = survival threshold; the latest industry estimates (Oct 2026) still read ~55-60%, so the end-2026 target is at risk of being missed. Taylor is starting operations with Tesla AI5 taped out and volume guided to 2H27. Wafer pricing ~$20K (−33% vs TSMC N2) to buy re-qualification trials. Samsung unique advantage: introduced GAA at 3nm (2022), so institutional learning curve on GAA exceeds TSMC's; disadvantage: 3nm yield failures cost the company NVIDIA HBM qualification from 2023-2025.

### Intel Foundry — 18A to 14A

Intel 18A (1.8nm-class, RibbonFET + PowerVia backside power) in HVM at Fab 52 Arizona. Lead products: Panther Lake (client), Clearwater Forest (server). Q3 2026 (29 Oct) IFS reported **$6.7B revenue (+58% YoY incl. intersegment) / -$1.9B op loss / -27.7% margin**, with external revenue ~$411M and Intel 3 yields plus EMIB organic-substrate shortage named as the output limits (18A steered toward data-centre products); the Q1 2026 base was **$5.4B revenue / -$2.4B op loss / -45% op margin** (narrowed $72M QoQ); External Foundry revenue at $174M (up from $31M Q1 2025, 5.6x YoY) with CFO Zinsner Q1 2026 commentary "close to closing deals in the billions." **CFO Zinsner disclosed 18A yield is "two quarters ahead of plan"**: cost-target landing mid-2026 vs industry-standard 2027, a tangible credibility datapoint. External anchors: Microsoft Maia 2/3 ("Griffin") on 18A/18A-P under ~$15B contract, AWS AI Fabric (multi-billion lifetime), Google "likely to follow" by H2 2026. 18A-P (performance variant) launching 2026; 18A-PT scheduled 2028. Intel 14A targeted 2028-2029 HVM with **Tesla committed as first true external customer (April 22, 2026 earnings call: Terafab volume 2029)** and **Apple preliminary multi-year 14A deal disclosed WSJ May 8, 2026** (+14% single-day INTC rally; products/volumes/node specifics undisclosed; entry-level M-series scope only per industry interpretation). Lip-Bu Tan stated 14A could be slowed or cancelled if additional external customers beyond Tesla do not commit by H1 2027. 14A is Intel's High-NA EUV bet vs TSMC's multi-patterning A14. **Advanced packaging cost arbitrage emerging as parallel franchise**: Intel EMIB-T (H2 2026 launch, 120×180mm 24-HBM-stack package vs CoWoS-L 100×100mm 8-stack on NVDA Blackwell) priced "low hundreds of dollars" vs $900–1,000 for CoWoS Rubin-class packaging (Bernstein cited in Tom's Hardware), first quantified cost-arbitrage datapoint on Intel packaging vs TSMC franchise; **Nova Lake (Intel Core Ultra 4) >90% on TSMC N2** confirms structural N2 dependency for Intel Products through 2027 even as IFS scales. Gross capex 2026 is on track for ~$20B (up from $17.7B 2025, superseding the earlier flat-to-down read) and "up strongly" in 2027 with no positive FCF expected, while 14A capacity is held until customers commit; Fab 34 Apollo 49% minority buyback closed April 1, 2026 ($14.2B cash + ~$6.5B new debt) consolidates EUV-fab control.

> [!question]  2026-04-29 → Addressed 2026-04-29 [[pinned]]
> **Prompt:** *What signals of manufacturing process architecture divergence can be found today between the major fabs (INTC,Samsung,TSMC) at the leading edge.*
>
> **Response:** Three live divergence signals: (1) backside-power timing — Intel 18A ships PowerVia now, Samsung on SF2P refresh, TSMC delays to A16 late 2026; (2) High-NA EUV — Intel + Samsung committed (14A / SF1.4), TSMC declines through A14; (3) MTr/mm² density has converged within 5% across TSMC N2 / Samsung SF2 / Intel 18A — competition has shifted from raw density to DTCO. Architecture battleground is **2028 (TSMC A14 vs Intel 14A vs Samsung SF1.4)**. Full vendor table + analysis in §Product level analysis → Process architecture divergence.

### SMIC — DUV multi-patterning at sub-7nm

N+2 (7nm-class, LELELE multipatterning on DUV) in volume at Shanghai + Beijing fabs; fabricates Huawei Kirin 9030 + Ascend 910C. 5nm pilot running, HVM target 2026 for Huawei and Alibaba AI accelerators. Yields 46% (Kirin) to 15-36% (5nm prototypes). Q3 2026: record ~$3.19B revenue, 29.9% gross margin, 97.3% utilisation; FY26 revenue guided above $12B (+~30%). Capacity target: 5x 7nm+5nm output over 2 years per China-domestic self-sufficiency mandate. DUV multi-patterning extends toward 5nm/3nm at yield and cost penalty that only works with state-subsidized CapEx and guaranteed domestic-customer offtake.

### GlobalFoundries — Foundry 2.0 specialty

Strategy: 12nm and above, differentiated platforms (FDX, RF-SOI, SiGe, BCD, integrated transceivers). Q3 2026 revenue $1.899B (+13% YoY) at a record 31.4% non-IFRS gross margin (30.1% IFRS; Q4 2025 was $1.83B at 29.0%, vs TSMC 66.4% Q3 2026), Q4 guided $2.0B at 31.5%; communications infrastructure and data-centre revenue +81% to $316M while smart mobile fell 19%, and a ~$10B Malta fab under the US-Japan initiative adds Japan-capital duplication. Anchor customers: Infineon, NXP, Bosch, Aumovio under long-term automotive-supply agreements. 7nm canceled 2018; GF is the largest pure-mature Western foundry. Revenue CAGR modeled high-single-digit to low-double-digit through 2026-2027 as auto / industrial / connectivity demand normalizes.

### UMC — 22/28nm + Singapore expansion

Most advanced process 22/28nm. Q3 2026: 22/28nm = 35% of wafer revenue (37% in Q2; 22nm a record 18.3%), record 1.212M 12-inch-equivalent wafers shipped, utilisation 92% (85% Q2), gross margin 34.0%. New Singapore Fab 12i expansion (22/28nm, production 2026) the strategic response to mature-node geographic redistribution, and the board approved ~$3.2B of additional capex for Singapore and Tainan on top of the $2B 2026 budget. Q2 2026 foundry share 3.9% (4.4% at Q2 2025), #4 globally. 2H26 price hikes held (ASPs guided firm into Q4), so profitability defence through price worked against the "volume up, prices down" backdrop.

### Rapidus — IBM-licensed 2nm, pilot 2026 → HVM end-2027

**Process and facility.** IIM-1 Chitose (Hokkaido): cleanroom activated mid-2025; EUV installed (NXE:3800E, second-hand from IBM Albany on 2-year lease); 2nm GAA nanosheet test wafers running on IBM-licensed RibbonFET-equivalent architecture; PDK release 2H 2026. More than 150 Rapidus engineers trained at IBM Albany 2023-2024. Test-wafer yields are not publicly disclosed; PDK release with published process parameters in 2H 2026 is the binary credibility signal (a preliminary PDK is with ~10 early adopters, 17 design partners including Synopsys and Infosys were announced in October, and Japan is weighing up to ¥54B of tax relief on the Hokkaido handover; the full release had not been confirmed at 3 Dec): without commercial-viable yield trajectory, no fabless customer commits silicon.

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

DRAM stacked directly on GPU compute dies would extend SoIC-type integration: TSMC already offers SoIC with custom DRAM and SRAM on AI chips and supplies SK hynix's HBM base dies [web: theinference.org]. SK hynix is reportedly preparing a 2027 sHBM prototype, Samsung can combine its own memory and foundry operations, and Intel was named alongside TSMC as a possible collaborator in an SK hynix job posting [1×: TrendForce via theinference.org]. TSMC could collect the integration margin without manufacturing DRAM; whether it does depends on SK hynix's 2027 bonding investments ([[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]]).

DRAM stacked directly on GPU compute dies would extend SoIC-type integration: TSMC already offers SoIC with custom DRAM and SRAM on AI chips and supplies SK hynix's HBM base dies [web: theinference.org]. SK hynix is reportedly preparing a 2027 sHBM prototype, Samsung can combine its own memory and foundry operations, and Intel was named alongside TSMC as a possible collaborator in an SK hynix job posting [1×: TrendForce via theinference.org]. TSMC could collect the integration margin without manufacturing DRAM; whether it does depends on SK hynix's 2027 bonding investments ([[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]]).

### Process architecture divergence — RibbonFET / nanosheet GAA / backside power at the leading edge

| Vendor | 2nm-class node | Transistor architecture | Backside power | High-NA EUV strategy | Cell density (MTr/mm² claimed) |
|---|---|---|---|---|---|
| **TSMC** | N2 (HVM Q4 2025) | GAA nanosheet, 3-sheet NMOS / PMOS-tunable | Deferred to **A16** (late 2026 HVM), branded "Super Power Rail" | Multi-patterning DUV through A14; **explicitly skipping High-NA EUV for N2 / A16 / A14**; first High-NA pushed to ~2030 (A10/A11-class), 'when the tool is mature and cost-reasonable' per the Q3'26 call, with a 12-inch photomask by 2031 | ~313 (vs N3 215), +45% density |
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
- **Hua Hong**: Shanghai mature foundry for China-domestic auto/IoT; Q2 2025 share 2.5%, Q2 2026 revenue ~$1.27B (+3.5% QoQ, #6); beneficiary of China's 5x 7nm+5nm expansion mandate.
- **Nexchip**: fastest-growing China mature foundry; Q2 2025 share 0.8%.
- **Tower Semiconductor**: Israeli specialty foundry (SiGe, BiCMOS, SOI, RF-CMOS, CMOS image sensors, BCD, MEMS); 2025 revenue $1.57B (+9% YoY); $18.4B market cap at April 2026 (~3.4x the $5.4B Intel offered pre-2023 acquisition collapse). Post-failed-merger, Intel/Tower 300mm New Mexico deal also terminated in 2026, with arbitration ongoing.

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

**AI capex is the foundry demand cycle.** Hyperscaler 2026 aggregate capex ~$400-450B (Microsoft, Google, Meta, Amazon, Oracle, xAI), majority directed at AI silicon. TSMC 2026 revenue growth is now guided ~44% in USD (raised on 15 Oct from "slightly above 40%", itself raised Jul-16 from >30%; ~$176B implied [est.]) on capex of $60-64B (raised from $52-56B, reaffirmed Q3), with capex "in the next three years even more significantly higher than the past three." Q3 2026 revenue was $46.7B (+41% YoY), Q4 is guided $52.3-54.3B, October revenue hit a record NT$586.9B (+59.7% YoY) and January-October is NT$4.49T (+43.3%). HPC was 68% of Q3 revenue (+22% QoQ; 66% in Q2) vs 41% Q1 2023. The foundry industry has been absorbed into the AI infrastructure cycle: (i) 2027-2028 AI capex deceleration hits foundries first via utilization, then pricing; (ii) the customer base has narrowed from ~30 meaningful clients to ~8 hyperscalers + AAPL. See [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]] for Jensen's own CEO testimony that supply-chain depth + annual cadence, not CUDA, is the primary moat.

Per [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]] (SemiAnalysis), **N3 is now THE binding leading-edge constraint**, and the binding constraint has migrated CoWoS packaging (now easing) → datacenter power (now in excess) → front-end logic + memory. All main AI accelerator families converged on N3 in 2026 (NVDA Rubin 3NP, AMD MI350X + MI400 AID/MID tiles, Google TPU v7 N3E, AWS Trainium3 N3P, Meta MTIA, plus the Vera CPU, NVLink 6 / Tomahawk 6 / Spectrum 6 networking, and Rubin's 3nm 200G optical DSPs), pushing AI to **~60% of 2026 N3 wafer output and ~86% in 2027**, squeezing smartphone/CPU toward N2. **Effective N3 utilization exceeds 100% in H2 2026** and TSMC is cleanroom-space-constrained for ~2 years (usable fab area must be built before tools install), so allocation is zero-sum: TSMC plays **kingmaker**, prioritizing AI for larger die / higher ASP / multi-year compute-commitment visibility. The capacity scarcity is also building diversification momentum at the #2/#3 foundries: Samsung's Tesla AI5/AI6 (dual-tracked with TSMC) and its entry into Nvidia's datacenter supply chain, plus Intel's administration backing, the customer-pressure mechanism behind Key Question #1's "2-of-3 oligopoly" path.

**CHIPS Act geographic redistribution is capex-positive but margin-dilutive.** Commitments: TSMC US $265B (Jul 2026 +$100B expansion: several more ≤2nm fabs + AP plants, atop the original 6 fabs + 2 advanced-packaging + 1 R&D; CFO open to bond issuance), Intel $100B US, Samsung $40B Texas (Taylor), Rapidus $4B+ Japan. Industry capex 2026 ~$200B (+20% YoY) at the April 2026 estimate; the WFE framing (~$122B, +10% at April 2026) is superseded by Morgan Stanley's +39% 2026E and +38% 2027E, with advanced-logic tool growth accelerating 42% → 57% in 2027 [1×: MS via 456X, 30 Nov]. US and Japan fab cost disadvantage is structurally 10-15% above Taiwan (labor, energy, supply-chain integration). TSMC Arizona margin dilution modeled at 2-3pts by 2030 is the canonical metric. Samsung's Taylor subsidy cuts (Dec 2025) + Intel Ohio delay to 2030 signal CHIPS-Act reality is bumpier than subsidy announcements suggested.

**Taiwan concentration tail is the industry's single unpriced macro variable.** TSMC: 92% of leading-edge wafers, 100% of CoWoS, ~95% of advanced-packaging output, all in a ~100-mile Taiwan Strait window. Per [[Research/2026-04-19 - TSM - Stress Test]]: Arizona is 5-8% of total capacity through 2030; full EUV fleet replication elsewhere consumes 100% of ASML global output for 12-18 months; "destroy the fabs" is documented US Commerce contingency (Bloomberg Mar 2023, former NSA O'Brien on-record). Realistic downside under invasion/destruction: 85-95% permanent impairment vs the ~15% Taiwan-risk discount embedded in TSM's 22x multiple. Joint Sword 2024 rehearsed encirclement; Taiwan's 14-day crude reserves + 97% energy-import dependence mean a 60-90-day blockade produces $100B+ TSMC revenue loss plus permanent customer transfer to Samsung/Intel. This is a thesis risk for every foundry-exposed long position, not a position risk.

**High-NA EUV adoption split is a technology-macro event.** ASML High-NA scanners at $380-400M each. Intel deployed Twinscan EXE:5200B (Dec 2024) for 14A development. Samsung received first High-NA unit late 2025, second H1 2026, deploying on 2nm / SF1.4. TSMC has stated it will not use High-NA at 2nm, A16, or 1.4nm, extending current-gen EUV with multi-patterning. If Intel/Samsung achieve cost-competitive 14A/SF1.4 ahead of TSMC A14, the 8-year TSMC node-leadership window compresses for the first time since 2018. Consensus bet is TSMC ROI-first posture is correct; the alternative is unpriced.

**Mature-node pricing reset (2026-2027): forecast in April, not evidenced by Q3 2026.** TSMC has recycled mature capacity toward advanced (shrinking mature supply), while UMC/VIS/PSMC/Nexchip/Hua Hong expanded 2022-2024 on expected auto/IoT demand, and Trendforce forecast "volume up, prices down" through 2026-2027. The Q3 prints went the other way: UMC utilisation 92% with firm ASPs and 34.0% gross margin, GF a record 31.4% margin with AI-linked data-centre revenue +81%, SMIC 97.3% utilisation, and TSMC's reported 2027 price notices reaching mature nodes. The reset now rests on the capacity each of them has just approved (UMC +$3.2B, GF ~$4B net 2027 capex, SMIC expansion) landing into 2027-28 demand, with memory-driven consumer elasticity (PC units guided -12% 2026 by Intel) the demand-side tell. GF Foundry 2.0 specialty-pivot is the pre-positioned defensive strategy.

**Export control moves from the chip to the customer relationship (2026-11-22).** TSMC and Samsung have suspended some China shipments as the 19 Nov BIS rule takes effect: D:1/D:4/D:5 designers can no longer clear the foundry presumption via fabricator or OSAT attestation, a 12M-TPP data-centre end-use test applies to D:5/Macau firms, and Indonesia, Malaysia, Singapore, Thailand and Brazil need licences unless the buyer is US-HQ; 21 Dec savings clause, BIS estimates ~100 extra licences a year [1×: Federal Register via casrai] ([[Research/2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news]]). Direct revenue exposure is bounded (TSMC China HQ ~6.8% of H1), but KYC becomes an ongoing cost and phone-chip licence timing (Xiaomi/Oppo/Vivo) a volume risk; Samsung named Baidu Kunlun and ByteDance as affected customers, and MOFCOM threatened countermeasures. Chinese designers are pushed onto SMIC, accelerating the parallel market.
- **TSMC Texas 2nm campus is an option, not a commitment (added 2026-11-25):** the $22.6B Brazos County JETI filing (3,200+ acres, 2nm-or-better, construction 2027–2031 in the economic model) calls the property-tax limit 'determinative', names Arizona as the alternative, and has no FID or binding agreements; school-board vote as early as mid-December [1×: TSMC filing via Semi Doped] ([[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]).

## Investor heuristics

TSMC’s [4 December Arizona ceremony](https://pr.tsmc.com/japanese/news/3358) was the groundbreaking of its fifth fab, not delivery of that fab’s production. For custom silicon and HBM suppliers a US front-end site only diversifies the finished package when the right node, package and customer qualification coincide there; count accepted production on a named design before reducing the Taiwan concentration assumption.

**Consensus framing: TSMC is a capex-cyclical with monopoly-adjacent margins.** TSM re-rated to ~24x FY26E through mid-2026 (vs 25-35x for monopoly-analogue comparables: ASML 35x, LVMH 25x, Visa 28x; the comparables are April 2026 marks), and the ADR closed at $378.32 on 2 Dec (~$1.96T market cap, ~20% below its $474.71 high, still ~24x on a derived ~$17.5 FY26E EPS), the residual discount attributing ~10-15% to customer concentration (NVDA ~22% + AAPL ~18%) and ~10-15% to Taiwan risk. **The July 2026 tell**: TSM fell ~5% on a records-everywhere beat-and-raise (FY26 >40% growth, capex $60-64B); the market rotated from under-pricing the monopoly to fearing the capex cycle ("AI capex fatigue", margin-peak narrative), i.e. the capex-cyclical framing reasserted at the exact moment fundamentals maximally contradicted it. The framing remains internally inconsistent: a de facto monopoly on ~$250B of AI accelerator BOM through 2028 does not cycle with WFE, but consensus now demands 2027 demand confirmation, not more 2026 beats.

**Where consensus is likely wrong (non-consensus insights):**

1. **Advanced packaging is a separable, re-rateable franchise.** CoWoS + SoIC + COUPE approaching ~15% of TSMC revenue by 2027 at 55-60% gross margin, NVDA paying +20% pricing. Reported separately, the packaging franchise would deserve 35-40x forward earnings as a monopoly, tools-adjacent business. Consensus models it as wafer revenue, compressed to the TSMC blended multiple.

2. **Taiwan risk is mispriced as position risk, not thesis risk.** [[Research/2026-04-19 - TSM - Stress Test]] quantifies realistic downside at -85-95% permanent impairment under invasion or destruction scenarios, not the ~-30% embedded in bear cases. Arizona is 5-8% of capacity through 2030; "silicon shield" theory fails the Ukraine-precedent stress test; US defense of Taiwan is not an Article-5-equivalent treaty; Xi's 2027 PLA readiness deadline coincides with current bull-case horizons. The embedded Taiwan discount is too narrow for a 2027-2028 horizon.

3. **Intel Foundry equity optionality is over-priced relative to capacity economics: Apple preliminary 14A and 18A "two quarters ahead" complicate but don't resolve.** Intel 18A yields are "two quarters ahead of plan" per CFO Zinsner Q1 2026 with cost-target landing mid-2026; AWS + Microsoft + Tesla anchors confirmed; **Apple preliminary multi-year 14A deal disclosed WSJ May 8, 2026** with +14% single-day rally, scope-limited (entry-level M-series only) but materially upgrades Intel as a credible second-source for the gold-standard anchor customer. Q1 2026 IFS at $5.4B revenue / -$2.4B op loss / -45% op margin shows the unit economics: external Foundry revenue at $174M is up 5.6x YoY but still only 3.2% of segment revenue (Q3 2026: ~$411M, ~6% of $6.7B, mostly a nonrecurring programme). **EMIB-T packaging cost arbitrage** ("low hundreds" vs $900–1,000 CoWoS Rubin-class) introduces a parallel-franchise optionality vector independent of wafer-share share-of-leading-edge. Break-even requires 20K+ wpm external volume through 2028, and the Fab 52 Arizona + Ohio timeline still doesn't support that scale even with Apple validation. Most-probable outcome refined: Intel Foundry as **a multi-anchor second-source on 18A/18A-P (MSFT + AWS + GOOG + Tesla + potential AAPL low-end + NVDA supporting silicon) AND a credible advanced-packaging participant via EMIB-T cost arb**, not yet a leading-edge scale alternative, but the "niche-second-source" framing was too narrow as of pre-2026 sector view; the credible-second-source framing now requires re-rating EMIB packaging as an attached annuity.

4. **Samsung Foundry is priced as memory + foundry optionality; both segments are margin-challenged.** Samsung Foundry reports losses; memory HBM market share fell 41% → 17% (Q2 2024 → Q2 2025) post-NVIDIA qualification failures. Tesla AI6 is a 2028 revenue event, not a 2026-2027 one. Samsung's foundry business alone is worth <$20B enterprise value on standalone yield trajectory; the parent trades as if 2nm GAA leadership is worth materially more.

5. **Mature-node foundries face asymmetric 2026-2027 earnings risk.** UMC, VIS, PSMC, GlobalFoundries priced as "non-AI beneficiaries" at 12-15x earnings. 2026 "volume up, prices down" reset + TSMC continued mature-capacity migration implies 2027 EPS revisions down 15-25%. Q3 2026 contradicted the timing so far (UMC margin 34.0% and utilisation 92%, GF a record 31.4% margin, 2027 price notices reaching mature nodes), so this call is on hold as a 2027-28 capacity-response risk, not a revision already in progress; GF's specialty-auto focus is defensive but not immune to the broader mature-node repricing.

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
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]] — Semi Doped podcast with EMIB inventor Ravi Mahajan (Intel Foundry): EMIB's hard yield step is thin-bridge embedding plus mixed-pitch thermo-compression attach (substrate/assembly), not bridge silicon; foreign-foundry dies 'conceptually very similar'; interposer area scales with die area vs EMIB panel-scalable (16–20 bridges per package); EMIB-T 'will take a lot more work'; no yield/cost/capacity numbers, sponsored + inventor bias
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] — Intel Q3 2026: Foundry $6.7B (+58% incl. intersegment), loss −$1.9B (narrower); 14A PDK 0.9 on time; 18A steered to DC pending substrates; Fab 28 ~$300M Q4 hit; capex ~$20B → up strongly 2027
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nscale $45B Anthropic contract + ~$35B IPO under Nvidia credit support; Samsung Q3 record with device loss; TSMC buying 2 AUO fabs for CoWoS; Kinsus AlN substrate; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ~50% OPM on TC bonders; Ibiden, Unimicron 30-month PCB tool lead times
- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]] — TSMC drafting 3D DRAM at Nvidia request — foundry-into-DRAM optionality
- [[Research/2026-11-08 - 000660 NVDA - TSMC Denies Exploring 3D DRAM at Nvidia Request - news]] — Tom's Hardware: TSMC denies exploring 3D DRAM at Nvidia request; years from viability even for memory incumbents [Tom's Hardware]
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: TSMC–Xintec deal; GF ~$10B Malta fab under a US-Japan initiative (up to $21B); record NT$167.6B TSMC subsidies; Kuo TPU v9+ on EMIB-T
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: BIS IFR narrows foundry/packaging paths for restricted-country designers; 2027 wafer price notices +10% to >20% [1×, unconfirmed]; Altman's double-booked foundry point.
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]] — SEMIVISION policy essay: the 16nm curb moves control from chip specs to eligibility to use the manufacturing ecosystem (fab, packaging, HBM, cloud access); scarcity shifts to trusted, traceable, compliant capacity; freed TSMC capacity absorbed with a reallocation lag; framing on public reporting, no new data, Chinese revenue at stake not quantified.
- [[Research/2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news]] — TSMC/Samsung suspend some China shipments; BIS rule mechanics; MOFCOM countermeasure threat
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]] — Vik's Newsletter (22 Nov, post-TomorrowX): Druckenmiller 'least 12-month clarity in ~50 years', infrastructure a tactical trade on washed-out positioning but no longer the engine, 'tasks, not tokens'; Vik calls bottleneck hunting over and favours TSMC (capex conservatism), WFE and perf-per-watt; cites SemiAnalysis 2030 capex ~$1.5T → ~$900B [1×].
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov: TSMC Texas 2nm filing (conditional, no FID); TSMC limit-up on Nvidia
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-26 - SPCX - SpaceX Funds Half of 18B Share Grant Under 5-Year Lockup - news]] — SpaceX funds half of an $18B child-account share grant: Musk $9B existing stock + SpaceX $9B new issuance (~70M shares at ~$127 [est.]); unlock at 5 yrs or age-17 year-end, whichever first [1×: 456x]
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]] — DIGITIMES via Taiwan press: 2027 TSMC CoWoS customer demand ~2.165M wafers (~180k/month), TSMC 85.8% of AI-accelerator packaging; Broadcom + MediaTek ~393k ≈ Nvidia's ~400k increment; vs Nomura ~1.81M capacity → ~355k gap [est.]; Marvell not named [1× origin]
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: 30 Nov report of SK hynix Ohio DRAM fab ahead of 31 Dec credit deadline (subsequently denied; distinct from Solidigm’s dropped New York NAND project); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]] — Damnang 1 Dec: GlobalFoundries SiGe/SiPh booked through 2027 with ~10% 2027 price rise; TSMC interposer outsourcing to GF from 1H28; Soitec ~71% of GF SOI purchases; field claims of photonics designs moving TSMC→GF `[1×: field]`
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]] — Semi Doped 7 Dec: Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: TSMC/Samsung pause some Chinese 4/5nm automotive projects after the 19 Nov rule; possible unlicensed wafer-start freeze from Q1 2027; Progate Nov −48.6% y/y [1×: LatePost; Commercial Times]
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]] — Korea Herald 6 Dec: SK hynix Japan division-head post, US/Japan/Taiwan AI R&D hubs, TSMC logic base die from HBM4; Counterpoint HBM revenue share 50% in Q2 2026 vs 64% a year earlier
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]] — TIKR 11 Dec (KED interview): Amazon in HBM4/4E talks with SK hynix and Samsung for Trainium4 (2H27, 2x Trainium3 memory capacity, TSMC retained); Micron not named; no contract signed; dual-sourcing gives Amazon price leverage
- [[Research/2026-12-21 - 000660 SK Hynix - HBM Triples in 2027 as Sold-Out Micron Leaves Overflow - News]]
- [[Research/2026-12-21 - 000660 SK Hynix - Huawei Targets Over 2 Million AI Chips in 2027 but Memory Shortage Threatens Goal - News]]
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]] — IDC forecasts record 2027 semiconductor revenue driven mainly by memory.
- [[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]] — SK hynix prepares a 2027 memory-on-GPU prototype; the owner of the bonding step is undecided.
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]] — Advanced optical DSP waits extend as far as the end of 2028.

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

### 2026-10-31
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]]: Intel Foundry EMIB for foreign-foundry dies 'conceptually very similar' (proposal-level challenge to INTC 'packaging-only foreclosed'); CoWoS interposer-scaling critique at 4×+ reticle; sponsored/inventor bias.

### 2026-11-01
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]: Intel Foundry loss narrowing (−$1.9B vs −$2.3B) and 14A PDK 0.9 on schedule, but output now capped by Intel 3 yields + EMIB substrates; spending through negative 2027 FCF — subsidised multi-region capacity (#15) in action.

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: TSMC near buying two used AUO display fabs for CoWoS on top of AP7/AP8 — floor space over greenfield timing; supports CoWoS pricing power (28 Oct price-rise report).

### 2026-11-07
- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]]: TSMC 3D DRAM planning at Nvidia request — long-dated foundry scope expansion colour; zero capacity disclosed.

### 2026-11-08
- [[Research/2026-11-08 - 000660 NVDA - TSMC Denies Exploring 3D DRAM at Nvidia Request - news]]: TSMC spokesperson pure-play foundry language framed as a denial of 3D DRAM plans; requires planar DRAM TSMC does not have.

### 2026-11-17
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]: GlobalFoundries' Malta fab introduces a Japan-capital / GF-operations template (US-Japan initiative up to $21B); TSMC subsidies hit a record NT$167.6B in nine months; Kuo's TPU v9+ on Intel EMIB-T (unconfirmed) is a small packaging-layer challenge to TSMC. Fits Industry Semiconductors #15 (subsidised multi-region oligopoly).

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: Pricing-power rumour vs double-booked capacity planning risk; no sector-level change. Sweep: TSM mixed (direct target).

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: Intel's first (unnamed) 18A-P customer, ~70% 18A-yield chatter (unconfirmed) and Microsoft EMIB; Japan weighing up to ¥54B tax relief on the Rapidus Hokkaido handover. Sweep: TSM packaging-layer assumption contradicted at the margin; Intel 18A LOW leg on TSM touched (one customer), not fired.

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]], [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]: TSMC halts affected Chinese designs at 16nm and below without licences (28/40nm, no HBM or advanced packaging); Samsung also delaying China shipments; SEMIVISION frames it as eligibility-based allocation that favours compliance-ready buyers, with a reallocation lag. Google EMIB-T yield chatter (unconfirmed) favours TSMC CoWoS over Intel packaging.

### 2026-11-22
- [[Research/2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news]]: Macro shifts paragraph on the customer-relationship control regime. Cross-thesis sweep: INTC/SMIC-adjacent reads not evidenced; no peer contradiction.

### 2026-11-23
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]]: Related Research; Vik's durable-moat filter (TSMC passes, Intel fails) and TSMC capex conservatism as the glut-preventer. Mental Models: dissent to Industry - Semiconductors #1 (bottleneck hunting 'over') logged as a hypothesis to test, not adopted — counter-evidence is the HBM 2027 sell-out data. Sweep: TSM HIGH-reaffirm capex leg in tension (opinion, no data; TSM Log); INTC bear validated (opinion); no new peer contradiction.

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: Macro shifts — Texas filing is a location negotiation; no capex change.

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Related Research. TSMC 75% of 3Q26 pure-play revenue; GUC N3 rationed by margin (Axion/Microsoft ahead of AI5); Nomura CoWoS +80% 2027 — TSM pricing power validated.
- [[Research/2026-11-26 - SPCX - SpaceX Funds Half of 18B Share Grant Under 5-Year Lockup - news]]: Related Research only — SpaceX grant note links foundries; no foundry delta.

### 2026-11-29
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]]: Related Research + Log. TSMC 85.8% of 2027 AI-accelerator packaging; demand above Nomura capacity supports CoWoS pricing; Intel EMIB-M/EMIB-T dated customer roadmaps as the release valve.

### 2026-12-03
- Refreshed: foundry share re-based to TrendForce Q2 2026 (TSMC 72.5%, Samsung 5.9%, SMIC 5.4%), node mix to TSMC Q3 2026 (N2 8%, N3 33%, GM 66.4%), Intel capex corrected to ~$20B, and the April mature-node price-reset call marked as not evidenced by Q3 UMC/GF/SMIC prints — leading-edge monopoly view unchanged; mature-tier bear weakened on timing (deferred to a 2027-28 capacity response).

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: Related Research + Log. SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]]: Related Research + Log. GlobalFoundries SiGe/SiPh booked through 2027 with ~10% 2027 price rise; TSMC interposer outsourcing to GF from 1H28; Soitec ~71% of GF SOI purchases; field claims of photonics designs moving TSMC→GF `[1×: field]`
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Related Research + Log. Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Related Research + Log. Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Related Research + Log. GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Related Research + Log. three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]]: Related Research + Log. Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks

### 2026-12-09
- Sector review: Added Q3 node mix and separated Arizona groundbreaking from qualified domestic package output.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: Chinese automotive pause and possible Q1 2027 wafer-start freeze — cost falls mainly on design-service partners; Industry - Semiconductors #16 (parallel markets).
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]]: SK hynix deepens Taiwan R&D around the TSMC HBM4 logic base die — reinforces the HBM base-die revenue stream; low signal.

### 2026-12-12
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]]: Amazon reportedly keeps Trainium4 (2H27) at TSMC: removes a foundry-switch question for the leading-edge custom-silicon leg.

### 2026-12-21
- [[Research/2026-12-21 - 000660 SK Hynix - HBM Triples in 2027 as Sold-Out Micron Leaves Overflow - News]]: NVHBM base dies reportedly on TSMC 3nm; TSMC November revenue +63.5% YoY.
- [[Research/2026-12-21 - 000660 SK Hynix - Huawei Targets Over 2 Million AI Chips in 2027 but Memory Shortage Threatens Goal - News]]: TSMC and other leading-edge foundries suspended some Chinese designs while reviewing export rules; SMIC AI-die yields above 40% and two Shenzhen 7nm foundries support domestic Chinese supply — compliance drag, not a demand signal.

### 2026-12-30
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]]: IDC forecasts record 2027 semiconductor revenue driven mainly by memory. Updated §Competitive dynamics.

### 2026-12-31
- [[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]]: SK hynix prepares a 2027 memory-on-GPU prototype; the owner of the bonding step is undecided. Updated §Product level analysis.

### 2027-01-01
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]: Advanced optical DSP waits extend as far as the end of 2028. Updated §Competitive dynamics.
