---
publish: false
date: 2026-05-16
tags: [thesis, semiconductors, semiconductor-test-equipment, ATE, HBM, AI-compute, 6857, ADVT]
status: active
conviction: medium
sector: Semiconductor Test Equipment
ticker: 6857.T
source: Q4 FY2025 results (8 May 2026), sell-side reports, vault sector note [[Sectors/Semiconductor Test Equipment]]
key_metrics_last_refreshed: 2026-12-02
quartr_id: 15570
---

# Advantest (6857.T)

## Summary

Advantest is the pure-play winner of an under-modelled capacity step-function in HBM final test. HBM3 final test consumes ~6 hours per stack; HBM3e runs 8-10 hours; HBM4 will run 14-18 hours per credible vendor field-data, yet sell-side ATE capacity models still assume ~10 hours flat through HBM5. If 14-18 hours holds, the installed base of V93000 EXA Scale systems required to test 2027 HBM unit volumes is ~60-80% above current capacity. Advantest holds a dominant position in HBM final test (management discloses ~66% overall tester share, up ~10pp YoY, and a "majority" in AI accelerators; the ~95% HBM-final-test / ~80% high-end-logic figures are sell-side sub-segment estimates, not management-stated), has guided to scale V93000 SoC-tester production capacity from ~5,000 to ~10,000 systems per year (annual capacity, NOT installed base; the 10,000/yr level targeted end-CY2028 but "more likely into CY2029" per the Apr 2026 FY25 call), and is repositioning services revenue toward SEMICAP-style annuity (currently ~22% of revenue, targeted >30% by FY2027). The non-consensus angle is that the HBM test-time scaling curve is steeper than capacity adds, rather than "AI = test demand", creating a multi-year tester shortage that pricing already reflects partially but volumes have not yet caught. The bear setup is real: at ~¥27,860 (~¥20.1T, ~26.6x FY2026e on FMP consensus EPS ¥1,046 / 35.2x TTM) FY25 EPS ¥515 already cleared the May ¥420-480 book and the multiple has since de-rated into the 22-28x SEMICAP peer range, so residual risk is a further cyclical de-rating on post-2027 AI-spend doubts rather than a missed print or a premium still to unwind; a single Teradyne win in HBM5 hybrid-bonding test qualification (plausible by Q4 2027) re-rates the position immediately. Medium conviction reflects the multiple, not the operating thesis.

## Key Non-consensus Insights

**HBM4 test-time is a step-function, not a continuation.** Sell-side ATE capacity models extrapolate ~10 hours/stack through HBM5; vendor field data and TSMC/SK Hynix CoWoS-L qualification trials suggest HBM4 final test runs 14-18 hours per stack, a 40-80% jump driven by 16-Hi/20-Hi die counts, doubled I/O lanes (2,048-bit vs 1,024-bit), expanded BIST coverage for thermal/timing failure modes in hybrid-bonded stacks, and KGSD (Known-Good Stacked Die) gates required for $40K+ HBM4 assemblies. At 16 hours average and 2027 HBM unit volumes of ~21M stacks (consensus), Advantest needs ~5,800 active V93000 systems, versus ~3,000 today. Even at consensus 10-hour assumption, the installed base is undersized; at the field-data 16h assumption, the tester shortage runs through 2029. This is not in any sell-side EPS model.

**The 5,000 → 10,000 systems/year production-capacity call option.** Advantest's own multi-year capacity guidance, confirmed on the Apr 2026 FY25 call, steps annual V93000 build capacity 5,000 → 7,500 → 10,000 systems/year. This is annual production capacity, not installed base; the 10,000/yr level was targeted for end-CY2028 but "more likely into CY2029" per management (Apr 2026); on 13 Nov 2026 Advantest pulled the 10,000/yr target forward a year to end-CY2027 on AI demand [2 sources: Nikkei; Digitimes via Semi Doped] ([[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]), so the option is being exercised early rather than discounted. Buy-side has discounted this as "aspirational" given the 2024-2025 down-cycle. The downturn was driven by mature-node ATE inventory absorption (smartphone modems, automotive MCU), entirely separate from leading-edge HBM/AI-ASIC capacity. The 3K→10K number backsolves the 2027-2028 HBM unit volume × test-time-per-stack math; it is not aspirational. If the math holds, capacity utilization stays >85% through 2029 and pricing on tester upgrades (V93000 EXA Scale Gen 3 expected 2027) embeds 15-20% ASP step-ups. Buy-side modelling 2026-2028 unit growth at GDP+ rates is mispricing the unit volume tail.

**Services revenue is converging to a SEMICAP annuity model.** Advantest historically traded at ~25x forward earnings, an equipment OEM multiple. Services and parts revenue ran 18-22% of total. CMD March 2026 disclosed targeted services mix >30% by FY2027, paralleling the ASML/AMAT/LRCX SEMICAP playbook (ASML services ~35%, LRCX CSBG ~37%). If executed, the multiple re-rates structurally: SEMICAP comp group trades 28-35x forward; Advantest at 30x is reasonable, and at ~26.6x FY2026e (~¥27,860) the stock sits below that range, so the re-rating is no longer fully in the price. Services mix expansion is real and underwritten by installed-base growth (tester service contracts are sticky; HBM final test customers cannot multi-source without re-certifying V93000 BIST IP across thousands of test programs), and at ~26.6x the multiple prices less than the full transition: spot sits below the 30x destination rather than in the old 40-50x 'fully priced' bucket, so the re-rating now leans on the earnings line more than on the multiple line. The two meet between FY2027 and FY2028; either revenue exceeds CMD targets and the multiple closes on 30x, or the services mix stalls and the multiple stays below the comp band.

**Custom AI ASIC test program proliferation is the second-derivative driver.** Beyond HBM, Advantest holds incumbent positions in test programs for AWS Trainium 2/3, Microsoft Maia, Meta MTIA, Google TPU v5/v6 and v7 prototypes. Each program is a 2-4 year tester deployment with custom load boards, probe cards (FormFactor single-source for high-end), and test methodology IP that is not portable to Teradyne without 12-18 months of re-qualification. Custom AI ASIC TAM was ~$25-35B in 2025, growing to ~$80-120B by 2028 per Marvell/Broadcom commentary. Even at conservative ATE-intensity of 1.5-2.0% of die value, this adds $1.2-2.4B to ATE TAM. Advantest's share of high-end logic ATE is ~80%; they capture the bulk. This is not a one-time AI bubble. Every hyperscaler that builds custom silicon needs a 5-7 year test infrastructure commitment, and the qualification moat means today's wins are forward bookings through 2030.

**Tokyo Seimitsu collaboration is the vertical-integration optionality.** Advantest's March 2026 collaboration MoU with Tokyo Seimitsu (probe stations) is the first equipment-level vertical move from a Japanese ATE OEM in 15 years. The thesis: HBM probe-card-to-tester integration is becoming a system optimization problem (signal integrity at 2,048-bit I/O, thermal envelope at 18-hour test cycles, throughput at $40K+ HBM assembly values). If Advantest/Seimitsu deliver an integrated HBM probe+test platform by 2028, they compress the FormFactor moat (probe cards are ~$2.5-3B TAM; Advantest captures none today) and capture pricing power. This is option-value, not base case, but the optionality is real and not in any sell-side model.

> [!question] 2026-05-17 → Addressed 2026-05-17
> **Prompt:** *Explain what a probe card is and how does it relate to a testing equipment.*
>
> **Response:** Probe card is the wear-part electromechanical interface that physically lands thousands of micro-spring contacts on die pads — for HBM4 at 2,048-bit I/O it lands ~3,000+ contacts at micron-level position tolerance while maintaining signal integrity at multi-GHz speeds, sitting between the V93000 tester and the wafer/die. Full breakdown of the tester + probe-card + load-board + handler stack and probe-card OPEX economics: §Business Model & Product Description → Tester ecosystem — probe cards, handlers, load boards.

> [!question] 2026-05-17 → Addressed 2026-05-17
> **Prompt:** *Are there test quality, test 'yield' issues for the ATE process, influenced by equipment age/quality and specific OSAT operating knowhow*
>
> **Response:** Yes — test "yield" is bidirectional (escapes vs overkill, with HBM4 overkill at 0.5% representing ~$260M/year of scrapped good silicon at 2027 industry volumes). Equipment age effects are modest on the leading-edge fleet (HBM lines run ≤3-year-old EXA Scale exclusively), but OSAT and customer operator know-how is the bigger variable and compounds the IP moat — pushing realistic switching cycles to 18-30 months rather than the 12-18 months cited from IP re-qualification alone. Full mechanism: §Industry Context → Test quality, yield, and operator know-how dynamics.

## Outstanding Questions

**Does HBM4 test-time actually run 14-18 hours in production, or does Samsung/SK Hynix BIST optimization compress it back toward 10 hours?** This is the single most important variable in the thesis. The 14-18h number comes from CoWoS-L qualification trials at TSMC and early HBM4 sampling at SK Hynix M16. Production runs at FCEPS/Yongin (HBM4 ramp 2H 2026) may differ. If memory vendors invest in parallel-test infrastructure (testing 4-8 stacks simultaneously per tester) the per-stack time stays high but per-system throughput improves, partially offsetting the capacity step-function. Answer comes from SK Hynix's Q4 2026 earnings (first full quarter of HBM4 commercial shipment) and Advantest's CY2026 backlog disclosure.

**Will Teradyne win one HBM5 hybrid-bonding memory qualification before Q4 2027?** Teradyne has been investing in HBM test for two years and held 1-2 qualification slots at Samsung historically. SK Hynix is locked on V93000 for HBM3/3e/4; Samsung is the most likely path-in. HBM5 introduces hybrid bonding (BESI's D2W moat) which requires new test methodology; both vendors will run dual-source qualification trials. If Teradyne wins even one slot, the duopoly narrative shifts from "Advantest monopoly" to "Advantest 70% / Teradyne 30%" and the multiple compresses 25-30%. This is the explicit kill trigger in Conviction Triggers below.

**Can capacity adds keep pace with the demand step-function, or does Advantest become supply-constrained in 2027-2028?** V93000 EXA Scale production capacity at Gunma + Singapore is the limiter. If Advantest can ship 600-800 systems/year against 1,000+ demand, lead times extend (current 9-12 months) and customers may accelerate Teradyne dual-sourcing trials. Self-cap is a competitive risk masquerading as a positive demand signal. CMD guidance of "capacity-aligned" investment is non-specific; need quarterly tracking of build-out at Gunma.

**What share of custom AI ASIC test do Advantest vs Teradyne actually capture going forward?** Historical ~80/20 in high-end logic. Trainium 2 was V93000; Maia 100 was V93000; TPU v5p was V93000 per teardown chatter. But hyperscaler procurement teams actively avoid single-source dependencies: Google has reportedly run TPU v7 qualifications on both platforms. If the share shifts to 65/35 or 60/40 by 2028, Advantest's high-end logic TAM share drops 15-20 ppts and the custom AI ASIC tailwind weakens materially. Answer comes from hyperscaler ASIC roadmap disclosures + procurement signals (rare but observable through SEMICON West conference attendance + ATE OEM RFI activity).

**Does the China entity-list / export-control regime expand to include leading-edge ATE in 2026-2027?** Advantest's China exposure is ~12-15% of revenue, primarily mature-node logic and memory test. BIS October 2024 controls already restricted certain test equipment exports above defined performance thresholds. A future expansion to cover all leading-edge ATE (including V93000 EXA Scale) would eliminate ~$400-600M annual China revenue and force inventory write-downs on tester systems already in production. Low-probability but not de minimis given the trajectory of US-China semiconductor controls. Watch BIS October 2026 update cycle.

**Does TSMC begin internalising HBM final test as part of CoWoS-L value-chain capture?** TSMC's CoWoS-L architecture for HBM4/5 pulls more of the integration value chain into the foundry (logic die, HBM stack, interposer all tested as integrated assembly). Historically HBM final test is done by memory vendors (SK Hynix, Samsung) before shipment to TSMC. There is a credible bear case where TSMC pushes for "ship-and-integrate" model where final test happens post-CoWoS-L, and TSMC procures its own ATE fleet directly, bypassing memory vendor relationships. This would not eliminate Advantest demand (they would supply TSMC instead) but would reset pricing power, since TSMC has scale-buyer leverage that SK Hynix lacks. Watch TSMC technology symposium April 2026 and JEDEC HBM4 spec updates for value-chain disclosures.

**Does ~26.6x forward P/E leave V93000 EXA Scale any premium to the SEMICAP comp group, which trades 22-28x on the peers named below?** Advantest trades at ~26.6x FY2026e (FMP EPS ¥1,046, ~¥27,860) / 35.2x TTM: the May ¥420-480 EPS book is obsolete after FY25 printed ¥515. ASML at 28x, AMAT at 22x, LRCX at 24x, KLAC at 28x. The stock now sits inside that peer range on a raised earnings base, so any further compression is a multiple event, not a missed May-consensus print. If any one of services mix, HBM step-function, or custom-ASIC TAM underperforms, a further ~25-30% compression would put the stock at ~19-20x, below every peer named, so the multiple-driven downside is narrower than at ¥36,870. The operating thesis can still be right while the stock underperforms.
**Is the SiPh production cell Advantest's socket or FormFactor's?** (added 2026-10-16) The V93000 + FormFactor/TEL TRITON electro-optical cell is installed at 300 mm SiPh foundries and in volume, and turnkey optical racks are selling out ("couldn't keep up with demand"), so SiPh test is now a small shipping line, not only press-release optionality. But the cell runs on FormFactor's optical/fiber-alignment prober IP, and Teradyne took $300M of FormFactor equity under a collab that names SiPh (13 Oct). If FormFactor offers the same stack under Teradyne testers, Advantest's first-mover cell becomes a contested socket — a SiPh version of the Teradyne-share question, and a challenge to Insight #5's tester-ecosystem framing. *Answered by*: TRITON exclusivity terms; any Advantest steer of SiPh probing to Tokyo Seimitsu; V93000 count per SiPh cell; SiPh sizing on the 28 Oct Q2 FY2027 call. No unit, order or revenue data yet; OpenLight remains unshipped ([[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]]).

## Business Model & Product Description

**Core business**: Automated Test Equipment (ATE): large-format semiconductor test systems that verify die functionality at wafer probe and final test stages. ATE is the "exit gate" for every advanced semiconductor before shipment. Advantest's product line splits across SoC test (logic, including AI accelerators and CPUs), memory test (DRAM, HBM, NAND), and a smaller mechanical handling/services arm.

**Revenue segmentation** (FY2024 actuals, ¥622B total revenue):

| Segment | FY2024 Revenue | % of Total | Key Products |
|---------|----------------|------------|--------------|
| SoC Test | ¥381B | 61% | V93000 EXA Scale, V93000 Smart Scale (legacy) |
| Memory Test | ¥106B | 17% | T5503HS2 (DRAM), T5851 (NAND), V93000 EXA Scale Memory |
| Mechatronics & Handlers | ¥41B | 7% | M4841 (memory handler), M4171 (SoC handler) |
| Services & Support | ¥94B | 15% | Test program development, field service, parts |

**Flagship product, V93000 EXA Scale**: Multi-site, multi-platform ATE introduced 2021. Modular pin scale architecture allows configuration for 5nm/3nm/2nm leading-edge logic (HBM, AI ASICs, CPUs) or memory (HBM final test). Single system price: $3-5M depending on pin count and instrument loadout. Approximate FY2024 unit shipments: 800-1,000 V93000 systems. ASP trending up 8-12% per generation.

**HBM test workflow analogy**: Think of HBM final test like "stress-testing a 16-storey building before signing off occupancy." Each floor (DRAM die) must be individually verified, then the building's vertical integration (through-silicon vias, signal integrity across 2,048 I/O lanes, thermal performance under load) is tested as a system. A failed test means the entire $40K+ assembly is scrapped. The economic value of accurate test is therefore extreme, and the test step lengthens with every additional floor (HBM3 = 12-Hi, HBM4 = 16-Hi, HBM5 = 20-Hi to 24-Hi).

**Business model nuances**:
- **Test program IP lock-in**: Customer engineering teams spend 6-12 months developing test programs for each new chip. The test program is V93000-platform-native. Switching to Teradyne requires a 12-18 month re-qualification cycle. This is the source of the 80% high-end logic share moat.
- **Capital intensity at customer**: A typical HBM final test cell costs $4-5M (tester + handler + probe card + load board). SK Hynix is deploying 200-400 cells for HBM4 ramp; Samsung similar. Tester is the largest single line item.
- **Services revenue is sticky but lower margin**: 35-40% operating margin on services vs 25-30% on hardware. As mix shifts, blended margin improves.

**Geographic mix** (FY2024): Taiwan 31% (TSMC ecosystem), Korea 25% (SK Hynix + Samsung), China 14%, US 12%, Japan 11%, RoW 7%.

### Tester ecosystem — probe cards, handlers, load boards

A complete test cell is an integrated four-component stack, not the ATE alone. The tester is the most expensive line item but the smallest fraction of total cell touchpoints over a 7-10 year service life.

| Component | Function | Vendor landscape | Price per HBM4 cell |
|-----------|----------|------------------|---------------------|
| **Tester** | Signal generation / measurement: drives test patterns into the die, captures response data, runs BIST routines | Advantest V93000 EXA Scale ~95% in HBM final test; Teradyne <5% | $3-5M |
| **Probe card** | Electromechanical interface: thousands of micro-spring contacts land on die pads (wafer probe) or socket contacts (final test); routes signals tester ↔ die | FormFactor dominant in high-end; MJC/Micronics (Japan) and Korean players (Korea Instrument, MicroFriend) at adjacent tiers | $150K-$500K |
| **Load board** | PCB that routes signals between tester pin electronics and the probe card / socket; custom-designed per chip program | Customer engineering teams + third-party fabricators | $50K-$200K |
| **Handler** | Mechanical robot: picks, places, temperature-conditions, and presents die to the tester; performs binning and throughput sequencing | Advantest M4841 (memory) / M4171 (SoC), Cohu, Hon Tech | $400K-$1M |

**Probe card economics**: the probe card is the wear part. It physically contacts die pads hundreds of thousands of times per shift, oxidizes, deforms, and requires periodic cleaning + eventual replacement. For HBM4 the lifetime is roughly 2,000-10,000 touchdowns depending on geometry and contact metallurgy. Probe-card OPEX over a tester's service life can rival the tester capex itself, making FormFactor the single largest consumable-spend vendor in the V93000 HBM ecosystem.

**Why this matters to the Advantest thesis**: probe-card consumption scales with test cycles. As HBM4 final test lengthens from 10h to 14-18h per stack, probe-card touchdowns per assembly rise proportionally: replacement frequency goes up 40-80%, benefiting FormFactor. The March 2026 Tokyo Seimitsu collaboration MoU is strategically logical against this backdrop: vertical integration would let Advantest capture probe + test platform economics rather than leak rising probe-card value to FormFactor. The integrated platform is the optionality flagged in Non-consensus Insight #5.

## Industry Context

The ATE market is a structural duopoly: Advantest ~31% global share, Teradyne ~23%, Cohu ~6%, with the remaining ~40% fragmented across mature-node specialists (Hon Tech, ChromaATE, others). The duopoly has been stable for two decades. Switching costs (test program IP), capital intensity of the equipment base ($3-5M per tester), and the multi-decade qualification cycle for new chip programs prevent new entrants. China's domestic ATE push (HPSemi, others) is targeted at mature nodes; 7nm and below remain Advantest/Teradyne.

**Sub-segment dynamics**:

- **HBM final test**: Advantest ~95% share (V93000 EXA Scale Memory configuration). Teradyne <5%, primarily Samsung legacy positions. SK Hynix is single-sourced on V93000 for HBM3/3e/4. This is the highest-margin, fastest-growing pocket of the ATE market, and the most concentrated.
- **High-end logic (AI accelerators, advanced CPUs)**: Advantest ~80%, Teradyne ~20%. Custom AI ASICs (Trainium, Maia, MTIA, TPU) primarily V93000. NVIDIA Blackwell/Rubin uses V93000. AMD MI300/MI350 uses both platforms.
- **Mobile SoC (smartphone application processors)**: Teradyne ~60%, Advantest ~40%. Apple A-series, Qualcomm Snapdragon historically Teradyne UltraFLEX.
- **Mature logic, microcontrollers**: Fragmented, Teradyne slight lead.
- **NAND test**: Advantest ~40%, Teradyne ~35%, others 25%.

**Value chain position**: ATE sits between fabrication (TSMC, Samsung Foundry, SK Hynix) and assembly/test outsourcers (ASE, Amkor, JCET), or, for IDMs (Samsung, Intel), inside the fab itself. The customer is the chip designer or memory vendor; the deployment is at the fab or at the OSAT. Test economics are increasingly being pulled forward in the value chain: wafer test (Cohu strength) handles defect screening before packaging, final test (Advantest strength) handles post-packaging validation. As HBM packaging value rises ($40K+ for HBM4), the cost of late-stage test failure rises proportionally, making final test ROI extremely positive even at elongated test cycles.

**Pricing power trajectory**: Stable to improving. ATE has historically been a price-taker in logic (Teradyne competition), but HBM has shifted dynamics: SK Hynix needs throughput more than price, and V93000 EXA Scale is the only platform that delivers 16-channel parallel HBM test at scale. Advantest has held ASPs flat through 2024-2025 downturn (a SEMICAP-style display of pricing discipline) and is expected to step ASPs +15-20% on V93000 EXA Scale Gen 3 in 2027.

**Structural forces reshaping the sector**:
- HBM test-time elongation (the central thesis)
- Custom AI ASIC proliferation (every hyperscaler builds their own silicon, each needs a 5-7 year test infrastructure commitment)
- Hybrid bonding adoption (BESI's D2W moat → HBM5+ requires new test methodology, opening Teradyne window)
- China onshore ATE buildout (targeted at mature nodes, not yet a leading-edge threat)
- WLBI burn-in proliferation (Aehr Test Systems territory; Advantest has not entered)

### Test quality, yield, and operator know-how dynamics

ATE test "yield" is a bidirectional problem and both sides have meaningful $-impact at HBM-class assembly values:

1. **Test escapes** (underkill): defective die passes test, ships, fails in the field. Worst outcome: for HBM4 a single escape contaminating a $40K+ HBM assembly triggers multi-million-dollar customer warranty claims plus brand damage at the memory vendor. Drivers: inadequate test coverage, BIST instrumentation gaps, recipe blind spots, measurement drift over calibration cycles.
2. **Overkill** (false rejects): good die fails test and gets scrapped. Pure yield loss: at HBM4 16-Hi stacks the marginal die value is ~$2,500, so overkill of 0.5% across 2027 industry volumes (~21M stacks) is ~$260M of scrapped good silicon annually. Drivers: tester calibration drift, recipe over-tightening, probe-card wear at end-of-life, handler thermal variability.

**Equipment age effects are modest on the leading-edge fleet**. V93000 Smart Scale systems deployed 2015-2019 require more frequent calibration, exhibit higher field-failure rates on legacy pin electronics, and lack the BIST instrument modularity of EXA Scale, but SK Hynix and Samsung have actively rotated those out of HBM lines. HBM3/3e/4 production uses ≤3-year-old EXA Scale exclusively. For mature-node logic and DRAM the legacy fleet matters more, but that segment is not where the thesis lives. Age is therefore not the differentiator at the leading edge.

**OSAT and customer operator know-how is the bigger variable, and it compounds the IP moat**. Test program development, recipe tuning, parallel-test choreography, BIST configuration, and handler-tester synchronization require 6-18 months of customer engineering effort per new chip program. ASE (Taiwan), Amkor (Korea), SPIL, JCET, plus SK Hynix and Samsung in-house test engineering teams have built institutional expertise in V93000 EXA Scale methodology across thousands of chip programs since 2021: recipe libraries, parallel-test patterns, handler-integration tricks, BIST tuning conventions, calibration workflows. This is operator tribal knowledge that lives in engineering teams, not codified IP.

Even if Teradyne's UltraFLEX matched V93000 spec-for-spec tomorrow, the operator know-how would take 12-18 additional months to rebuild equivalent recipe maturity at any given OSAT or memory vendor. The realistic switching cycle for high-complexity chips is therefore 18-30 months: IP re-qualification PLUS operator skill rebuild PLUS probe-card/handler ecosystem re-optimization, meaningfully stickier than the 12-18 month IP-only number cited in Non-consensus Insight #4.

Hyperscalers who actively multi-source ASIC test (Google maintaining both V93000 and UltraFLEX qualifications across TPU generations per industry chatter) deliberately preserve OSAT know-how on both platforms as a procurement hedge, confirming the know-how moat is real, valuable, and recognized by the most sophisticated procurement teams in the customer base.

## Key Metrics

| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ¥20.11T | At ~¥27,860/share, 724M shares outstanding |
| Enterprise Value | ¥26.4T (~$170B USD) | Net cash position ~¥305B |
| EV/Revenue (FY2026e) | 16.3x | Consensus FY2026e revenue ¥1.62T (FMP, 18 analysts); TTM EV/Sales 21.4x |
| EV/EBITDA (FY2026e) | 34x | FY2026e on ¥1.62T × FY25 48% EBITDA margin; TTM 43x |
| Forward P/E (FY2026e) | 45.5x | FMP FY2026e EPS ¥1,046 at ~¥27,860 (~26.6x); TTM P/E 35.2x |
| Revenue Growth (FY2026e YoY) | +43% | FMP FY2026e ¥1.62T vs FY25 ¥1.13T; LFY was +44.7% |
| Gross Margin (FY2024) | 56% | FY25 printed 64%; TTM 65.7%: already through the ~63% FY26 guide |
| Operating Margin (FY2024) | 26% | FY25 printed 44%; TTM 45.8%: already through the 32% FY2027 target |
| FCF Yield (FY2026e) | 1.5% | Low: reflects valuation, not cash generation |
| Net Cash | ¥305B (~$2.0B USD) | Funds buybacks + capacity expansion |
| HBM final-test share | ~95% (sell-side est.) | NOT management-stated; mgmt discloses ~66% overall tester share (FY25, +10pp YoY) and "majority" in AI accelerators |
| High-end logic test share | ~80% (sell-side est.) | NVIDIA, custom AI ASICs; mgmt frames AI-accelerator share as "majority" globally |
| V93000 production capacity | ~5,000 → 10,000 systems/yr | Annual build capacity (NOT installed base); 10,000/yr target pulled forward to end-CY2027 (13 Nov 2026, Nikkei/Digitimes via Semi Doped); was end-CY2028, "more likely into CY2029" (Apr 2026 FY25 call) |
| Services Mix | 15% FY2024 → >30% target FY2027 | SEMICAP convergence narrative |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (HBM test-time, SiPh, die-level probing are a real optionality feed); Gate 2 fails at ¥36,870 / 45.5x FY2026e, where the conversion premium is already in the multiple. Org conversion would grade Weak if psychosis reopened. [MC-7] product/functional org confirmed: Test System Business Group with V93000 Product Unit (Ralf Stoffels), Memory Test BU (Mitsuru Sakai), DH/ATS units as Executive Officer seats; 7,241 employees (Mar 31, 2026) past any matrix ceiling. [MC-2] May 22, 2025 policy sets Group CEO mix 1:1:4 base:bonus:stock; FY2025 Lefever ¥1,217M (~68% RS+PSU); bonus on net income, PSU on EPS + r-TSR vs Nikkei Semiconductor Index; no ROIC or product-volume metric; no open-market buys found; parent policy-held listed book is Micronics Japan ¥1.4B (probe-card stake), not a keiretsu pile. [MC-6] fighting mechanisms vs 1954-vintage entropy: Apr 1, 2024 Lefever (Advantest America 1998) succeeded Yoshida as Group CEO, Tsukui as President/COO; Japan-parent tenure 20.16 years / age 45.68; MP-1 first graduates May 2025 (application-not-recommendation, 20s promoted); Feb 2026 authority delegated to unit leaders. [MC-6]/[G-10] not beaten: Yoshida remains Chair and Nom/Comp member; Tokyo Seimitsu die-level prober (Dec 16, 2025) and OpenLight SiPh (Jun 23, 2026) are unshipped press-release optionalities. Swing: a shipped Seimitsu/OpenLight product or ROIC in PSU; until then grade on #2 qualification-gate and [G-7].

## Bull Case

The HBM test-time scaling thesis plays out as predicted: HBM4 final test runs 14-18 hours per stack in production at SK Hynix and Samsung, with parallel-test optimization providing only ~15% throughput recovery rather than the 40%+ assumed in current capacity models. Advantest scales V93000 production capacity toward 10,000 systems/year (now targeted for end-CY2027 after the Nov 2026 pull-forward, from ~CY2029 in earlier guidance), supported by rising system shipments through the period. Services revenue ramps to 32-35% of total by FY2027 per CMD, blending operating margins toward 33-35%. Custom AI ASIC programs continue to single-source V93000: Trainium 3, Maia 100/200, MTIA v2/v3, TPU v6/v7 all qualify on V93000 with Teradyne capturing <15% of incremental high-end logic ATE wins. China entity-list expansion is held off through 2027, preserving ~$500M annual China revenue. FY2028 revenue reaches ¥1.1T, operating income ¥365B, EPS ¥600-650. At 32x forward P/E (SEMICAP peer multiple after re-rating), shares trade ¥19,000-21,000, 3x current price. The position becomes the highest-quality SEMICAP exposure in the public market with monopoly characteristics, secular AI tailwind, and SEMICAP-grade margin profile.

**Key valuation framework**: ¥1.1T revenue × 33% operating margin = ¥365B operating income. Net income ~¥260B after tax. EPS ~¥350 fully-diluted is too low: need to consider the buyback cadence (¥150B/year through FY2028 reduces share count ~3% annually). Adjusted EPS path ¥420 (FY2026) → ¥520 (FY2027) → ¥620 (FY2028) at 32x = ¥19,840 share target by FY2028.

## Bear Case

HBM4 test-time is compressed back to 10-12 hours through SK Hynix parallel-test deployment (16-32 stacks tested simultaneously per system), reducing the capacity step-function from 60-80% above current to a more manageable 25-35%. Advantest still grows but at SEMICAP-typical 8-12% revenue CAGR rather than the 18-22% implied by the 3K→10K trajectory. Worse, Teradyne wins a HBM5 hybrid-bonding qualification at Samsung in 2027 (plausible given hybrid bonding requires new test methodology and Samsung has been the natural Teradyne path-in), shifting HBM share to 80/20 and triggering a 25-30% multiple compression. Services mix expansion stalls at 22-25% (not 30%+) because customer service contracts price-compete against domestic Asian competitors at mature nodes. China entity-list expands in 2026 to cover leading-edge ATE, eliminating ~$500M annual revenue with inventory writedowns. AI capex digests through 2027 as hyperscalers realize aggregate ROIC on AI infrastructure is below cost of capital; order cadence for custom ASIC programs slows. FY2027 revenue ¥820B (consensus ¥895B), operating margin 26% (consensus 30%), EPS ¥350 (consensus ¥460). Multiple compresses to 22x (SEMICAP equipment median) on lower growth + Teradyne competitive concern. Share price ¥7,700, 20% decline from current. Operating thesis can be partially right and shares can still underperform meaningfully.

## Catalysts

| Date | Event | Direction |
|------|-------|-----------|
| 2026-07-31 | Q1 FY2026 earnings (Advantest) | Mixed: first full quarter of HBM4 system shipments at scale |
| 2026-09 | TSMC Q2 earnings + HBM packaging cadence | Indirect: HBM4 CoWoS-L production ramp signal |
| 2026-10 | BIS update cycle (US export controls) | Bear risk: leading-edge ATE expansion possible |
| 2026-11 | SK Hynix Q3 earnings | First commercial HBM4 quarter: test capacity comments |
| 2026-12 | Samsung HBM4 customer qualifications | Watch for any Teradyne HBM dual-source mentions |
| 2027-Q1 | Advantest Q3 FY2026 earnings | Critical: backlog disclosure for CY2027 |
| 2027-Q1 | SEMICON Japan / Tokyo Seimitsu update | Watch for vertical integration MoU progress |
| 2027-Q2 | NVIDIA GTC (Vera Rubin / Rubin Ultra) | Indirect: HBM4 demand confirmation |
| 2027-Q3 | First HBM5 qualification trials (Samsung) | Critical: Teradyne competitive risk window opens |
| 2027-Q4 | V93000 EXA Scale Gen 3 product announcement | Bull: pricing power on next-gen ASP step |
| 2028-Q1 | Capacity utilization commentary at March CMD | Bull: track installed-base trajectory |
- **Nvidia-funded test capacity doubling, 2026 → 2027 (added 2026-11-19):** Nvidia's supply-chain release recaps KYEC's commitment to double semiconductor test capacity from 2026 to 2027 and expand into the US, alongside SPIL's turnkey bump/interposer/assembly/test line (mid-2029). Each doubling of OSAT test floor is tester demand; watch V93000 bookings against the >900-unit HIGH leg ([[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]). SemiAnalysis's capex cut is mostly price, with wafer area −15% and HBM bits −12%, so unit-driven test demand is among the least-hit layers ([[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]).

## Risks

**Thesis risks** (the investment case is wrong):

1. **HBM4 test-time normalizes via parallel-test optimization**: most consequential. If SK Hynix deploys 16-32-channel parallel test in 2027 H2, per-system throughput improves 50-100% and the capacity step-function compresses by half. Mitigation: monitor SK Hynix HBM4 test commentary on earnings calls, FormFactor probe-card volume signals (parallel test requires more probe cards per tester), and any explicit Advantest commentary on V93000 EXA Scale parallel-test instrument adoption.

2. **Teradyne wins HBM5 hybrid-bonding qualification at Samsung or SK Hynix**: see Conviction Triggers for explicit threshold. Hybrid bonding requires new test methodology (BIST IP for D2W interface verification), which is the most plausible Teradyne entry point in 5+ years. Mitigation: track HBM5 qualification trial cadence at both memory vendors through 2027.

3. **Services mix expansion stalls below 25%**: would invalidate the SEMICAP re-rating thesis. Services growth depends on (a) installed-base growth (likely positive), (b) ARPS expansion (uncertain; depends on test program complexity), and (c) avoiding mature-node domestic Asian competition. Mitigation: track services revenue % of total by quarter against CMD trajectory.

4. **Custom AI ASIC growth falls below expectations**: if hyperscaler ASIC programs underperform (Trainium fails commercially, Maia loses to Blackwell internally at Microsoft, MTIA cancelled), the second-derivative tailwind dries up. Mitigation: monitor hyperscaler AI capex disclosures and accelerator product commentary.

**Position risks** (the thesis is right but the stock underperforms):

5. **Multiple compression from peak valuation — now largely realised**: the de-rating this risk named has happened without a print miss. On 25 Nov the stock fell 12.94% to ¥23,745 with no company-specific news (Tokyo Electron −12.5%, SoftBank −14.8% the same session), ~32% below the 28 Oct guide-raise close, while the FY26 guide (OP ¥967B) went up; market cap over guided FY26 net income has moved from ~34.5x to ~23x [est.] `[1×: GuruFocus; CNBC cross-check]`. That puts Advantest inside the SEMICAP 22-28x band rather than far above it, so the residual risk is no longer convergence from a premium but a cyclical de-rating on post-2027 AI-spend doubts (Futurum's Bulk: Japanese equipment makers carry the most beta to a 2028 WFE decline), a sentiment argument with no order, booking or test-hour data behind it. The multiple recovers only if the HBM4 test-time step-function shows up in the Jan–Feb 2027 Q3 order / CY2027 V93000 booking disclosure. The stock has since retraced to ~¥27,860 (~26.6x FY2026e, ~27x market cap over guided FY26 net income on the same basis), ~17% above the 25 Nov close and still inside the 22-28x peer range, so the de-rating is partly retraced rather than extended.

6. **Currency risk on JPY/USD**: Advantest reports in JPY; ~85% of revenue is non-Japan. USD weakness vs JPY reduces translated revenue. JPY at ¥155/USD currently; a move to ¥130 reduces revenue ~16%. Limited hedging.

7. **China entity-list expansion in 2026-2027**: eliminates ~$500M annual revenue and triggers inventory writedowns. Low probability but observable through BIS update cycles.

## Conviction Triggers

```
→ HIGH if:
  - SK Hynix Q3 2026 earnings (Nov 2026) confirms HBM4 final test time >14 hours per stack in production with explicit per-stack disclosure, AND
  - Advantest Q3 FY2026 backlog disclosure (Jan-Feb 2027) shows V93000 system bookings >900 units for CY2027, AND
  - No Teradyne HBM qualification win at SK Hynix or Samsung disclosed through Q4 2027

→ LOW if:
  - Services revenue mix tracks below 22% of total at any Q1/Q3 FY2027 disclosure (signal: SEMICAP re-rating thesis failing), OR
  - Two consecutive quarters of V93000 system shipment guidance below 700 units/year cadence (signal: capacity step-function deferred or absent), OR
  - China entity-list expansion published by BIS that explicitly covers V93000 EXA Scale class testers (signal: ~$500M revenue gone, multiple compresses)

→ CLOSE if:
  - Teradyne wins at least one HBM5 hybrid-bonding memory qualification at Samsung or SK Hynix by Q4 2027 (signal: duopoly resumes, monopoly multiple invalidated), OR
  - Stock trades above ¥10,000 (~55-60x forward P/E on FY2027 consensus) — reflecting full SEMICAP re-rating priced in with no remaining margin of safety, OR
  - SK Hynix or Samsung publicly disclose parallel-test deployment (>16 channels per system) that compresses HBM4 effective test time per stack below 9 hours
```

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-2 pass, evidence-tested against July-2026 web research; 2026-08-20 Management & Culture backfill): [[Generalist - Overview]] · [[Industry - Semiconductors]] (#2, #13, #18, #19) · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *#18 right stock, wrong mechanism*: the core HBM4 test-time pillar (14–18h/stack) remains UNCORROBORATED by any public source; the realized driver is SoC/AI-accelerator test (share 56%→66% CY2025, +10pp). FY26 guide raised ~33% within one quarter to ¥1.42T (Apr 27); the operating thesis is winning on the pillar the thesis called secondary. Needs decomposition before re-underwriting.
	- *#2 qualification-gate: eroding at the periphery before the CLOSE window*: Teradyne Magnum 7H "ramping at the largest HBM manufacturers" (plural, KGSD-capable; the <5%-Teradyne framing is stale); Korean insurgents at SK Hynix (Digital Frontier wafer-inspection kit, Techwing cube-prober first order); SK Hynix built in-house HBM4 SiP/SLT test. None trips the CLOSE trigger literally (no HBM5 hybrid-bonding qual win), but the kill-trigger's Q4-2027 timing may be too late: the gate is being probed now.
	- *Services annuity (Insight #3)*: REFUTED direction: services ~10% of sales (¥103B / ¥988B FY25), not the thesis's ~22% baseline, and falling as hardware surges; the SEMICAP-annuity re-rate pillar is failing on its own metric.
	- *Capacity call option (Insight #2)*: CONFIRMED: 3K→5K (Mar 2027 "bare minimum")→7.5K→10K by end-2028, may accelerate. *#5 Tokyo Seimitsu*: real, announced Dec 2025. New optionality: OpenLight silicon-photonics test partnership (Jun 23).
	- *#19*: >6-month ATE lead times are the demand signal; yen at 162 (guide assumes 150) is a tailwind that inverts the thesis's JPY-strength risk; BOJ at 1.00% hiking is the reversal tail.
	- Management & Culture [MC-1] · gates: Gate 1 pass (HBM/SiPh/die-level probing feed); Gate 2 fail at 45.5x FY2026e, conversion premium already priced.
	- Management & Culture [MC-2] · incentive duration: CEO 1:1:4 mix, FY2025 Lefever ¥1,217M (~68% stock); bonus = net income, PSU = EPS + r-TSR; no ROIC/product-volume; no open-market buys.
	- Management & Culture [MC-5] · merit vs tenure: MP-1 (May 2025) opened manager seats to 20s via application; Japan-parent tenure still 20.16 years / age 45.68; Gallup engaged 26%→32% (2021→2024).
	- Management & Culture [MC-6] · entropy fighting mechanism: 1954-vintage JP instrument co.; Lefever Apr-2024 succession + Feb-2026 unit-leader delegation vs Yoshida still Chair/NomComp; Seimitsu/OpenLight unshipped.
	- Management & Culture [MC-7] · product/functional org: Test System Business Group with V93000 / Memory Test / DH / ATS product-unit EO seats; 7,241 headcount past matrix ceiling; form matches environment.
- **Disconfirming check** (evidence-updated): the CLOSE price trigger (>¥10,000) is literally breached ~3x (¥28,550), but the thesis's price basis (¥6,400 / ¥4.8T mcap, May 2026) is irreconcilable with market data (~¥21T mcap, no split): all trigger arithmetic is unusable until a `/numbers 6857` rebase; on the trigger's intent (~55–60x fwd) the stock sits at ~45x, inside the thesis's stated band. Data corrections: China 20–25% of revenue (thesis 12–15%; tail 2x modeled), services ~10% (thesis ~22%). The single falsifier to watch is SK Hynix parallel-test disclosure compressing test time <9h (CLOSE leg 3, unfired); nearest test: Q1 FY26 print Jul 29 into the post-rout tape (Jul 2: -6.7% with Nikkei chip rout). Batch flag: the test duopoly is re-converging (TER at 70% AI mix); the monopoly-multiple premise deserves the hardest disconfirm in this batch. [MC-6]/[G-10] adversary on this backfill: a 72-year-old Japanese instrument company is the entropy reference class, and most corporate new-venture pursuit destroys value; Lefever succession + MP-1 + stock-heavy EPS pay are fighting mechanisms, not proof the firm is the outlier; Tokyo Seimitsu and OpenLight remain announcement-stage, so the new-mines conversion claim has not beaten the base rate.

## Related Research

- [[Research/2026-10-15 - 6857 - Stress Test]] — portfolio monthly stress (2026-10-15)
- [[Sectors/Semiconductor Test Equipment]]: parent sector note; central HBM test-time scaling thesis
- [[Theses/000660 - SK Hynix]]: HBM4 lead customer (Vera Rubin ~70% allocation)
- [[Theses/BESI - BE Semiconductor Industries]]: hybrid bonding peer; HBM5 D2W ecosystem
- [[Theses/FORM - FormFactor]]: single-sourced probe card supplier for V93000 HBM4 deployments
- [[Theses/AEHR - Aehr Test Systems]]: WLBI burn-in adjacent; Advantest has not entered this segment
- [[Theses/TSM - Taiwan Semiconductor]]: CoWoS-L value chain capture risk
- [[Research/2025-11-27 - HBM4 Breakthroughs and Yields]]: HBM4 market sizing through 2030
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: equipment vs materials moat framework
- [[Research/2026-01-17 - Semis - Gemini AI Compute HBM Canvas]]: DeepSeek MLA + HBM "Three-to-One" wafer penalty
- [[Macro & Technology/AI Compute Infrastructure]]: adjacent macro context (if exists)
- [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Advantest vs Ajinomoto on ROIC × valuation × growth; AI-purity premium vs conglomerate-discount asymmetry, shared HBM/AI-capex driver overlap (~75%), and SEMICAP comp-anchor vs Japanese-conglomerate multiple-compression risk asymmetry
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: Advantest named among E/O photonic-test positioners (emerging un-standardized TAM); adjacent optionality to the core HBM/SoC ATE thesis
- [[Research/2026-08-12 - 6857 000660 BESI - HBM 3D Assembly Test Yield - news]]: HBM3D/hybrid bonding test & DFT ownership blur
- [[Research/2026-07-27 - FORM Advantest CPO HVM Testing Bottleneck - deep-dive]]: CPO HVM test stages; Advantest positioning
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Layer 5 test-time adjacency; no HBM4 test-time print

- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: Nomura medium-term Buy on Advantest — rising ASIC/CPU tester demand alongside GPU; sentiment/mix colour only

- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Teradyne Magnum E2 HBM/AI-DRAM test launch (watch)
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]] — China DUVi ban push; no ATE content (BIS update-cycle colour)
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: wafer-level ATE named as standard flow; Cerebras' bottleneck is system-level test ATE does not solve
- [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]] — China memory ATE >80% imported; Advantest >50% global memory test (61% of $2.1B 2025, own est.); TBSTest DRAM CP+FT volume since 2024, ~15% China memory ATE 2026E; SEICHITECH DDR RDBI validated; no Chinese HBM FT adoption
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]] — CXMT CNY 10.8B phase-two in-house DRAM test + module-assembly plant (Feixi, 37-month build); ATE vendor undisclosed
- [[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]] — Teradyne Titan HP enhanced burn-in (6 Oct): kW-class per-device power, per-site junction-temperature control, async slots; SLT + reliability on one tool; Atlas program portability; no customer/wattage/revenue disclosed
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: SK hynix validates 8-high HBM stacks in groups of four layers, so a stack with one bad group sells as 4-high
- [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]] — Aehr Sonoma follow-on: reliability stress stays a per-device insertion outside the ATE final-test socket frame

- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]] — Damnang Micron Taiwan PI: HBM die-value / W2W pushes inspection & yield-management intensity up — soft positive test-intensity framing
- [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]

- [[Research/2026-10-12 - Macro - Shanaka Geopolitics Monthly Issue 01 - deep-dive]] — Shanaka Geopolitics Monthly #01 — Japan semi test geo/policy adjacency
- [[Research/2026-10-13 - 6857 - FormFactor Teradyne 300M Strategic HBM Test Collab - news]] — FORM–TER HBM/test collab + $300M TER equity into FORM; no named customer
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]] — Advantest named EPIC innovation partner (front-end ↔ back-end test convergence for 3D/heterogeneous integration); Teradyne/FormFactor not on roster
- [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]] — Advantest SiPh: V93000 + FormFactor/TEL TRITON cell in foundry volume; ~40→80→100+ fibers; racks sold out; no orders/revenue disclosed
- [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]] — Nvidia GTC Berlin DSX Pods: seven Vera Rubin NVL72 racks per factory-built container (~25 EFLOPS), partner-built from early 2027, arrival-to-tokens ~4–5 months→~1; Huang: ~$10B/quarter cost of delay on a $50B 1 GW campus [NextPlatform; ServeTheHome]
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]] — 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]] — Report, unconfirmed by TSMC: another 10–20% CoWoS price increase under consideration, tool discounts forgone, equipment lead times 6–8 months, Rubin test time up to ~7x Hopper; 2027 wafer increase 3–6% vs 5–10% unsettled
- [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]] — ZDNet Korea / TrendForce: Nvidia in talks since 3Q26 to move Rubin Ultra from 12-Hi HBM4E to an 8-Hi HBM4/HBM4E mix; Samsung and SK hynix target 8-Hi mass shipments 2Q27 under a separate Nvidia qualification
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]] — Advantest Q2 FY2026: record quarter; FY guide raised (OP ¥967B, 51.9% margin, net profit ¥741.5B ≈ ¥1,020/sh [est.]); CY26 SoC tester market at top of range (~$11.5B), memory held at midpoint of $2.5–3.0B; >5,000 SoC systems/yr capacity in place, 10,000 'well ahead' of plan [Investing.com summary + prepared remarks]
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]] — Teradyne Q3 2026: revenue $1.306B (+70% YoY), record Memory test, Robotics profitable ($96M); Q4 guide $1.25–1.35B, non-GAAP EPS midpoint $2.10 vs Q3 $2.29 → H2 ≈ H1 (~$2.61B) on a three-quarter plateau [IR press release]
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]] — AEHR Q1 FY27: $33.0M, GM 47.5%, bookings $46.7M, backlog $100.9M, FY27 $150M; new FOX-XP HVM evaluation at a Taiwan OSAT; Sonoma >12 systems/month, second hyperscaler processor qualified; SiPh silent [IR via StockTitan]
- [[Research/2026-11-05 - 6857 - Advantest AI Demand Higher FY2026 Outlook - news]] — Advantest FY2026 outlook raise on AI demand; ¥280B buyback; H1 record [ad-hoc-news]
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]] — BigGo flags Advantest’s raised FY2026 guide as first in line for revision if AI demand is double-counted
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]] — KCS 1–10 Nov: Korean chip exports $16.6B (+331.2% YoY) [1×]
- [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]] — SEDaily: Samsung HBM4E mass production H1 2027; Onyang 46T-won back-end fab from June 2028 [1×]
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]] — Semi Doped Daily 13 Nov: DOJ probes incl. an antitrust probe aimed at Nvidia itself [1×: Semafor]; ≥4 export bills (overseas GPU-rental ban, allied tool pressure) aimed at the NDAA; SemiAnalysis >1.5GW restricted Nvidia chips in China [1×]; Huang testimony expected before Thanksgiving; AMAT 2027 WFE >+30% vs bullwhip caveat; Cisco FQ1 $18.5B, hyperscaler AI target $9B; Nebius/Cerebras both blame land/power/construction; Advantest 10,000 testers/yr pulled to end-2027 [Nikkei; Digitimes]; Samsung in talks to buy Modine [1×: Bloomberg]; Marvell adds Lam CFO Bettinger to board
- [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]] — ETNews: SK hynix HBM4 back-end POs (bonding, dicing, inspection) pulled into Q1/H1 2027 at P&T6, >20k wpm; no test vendor or tester count named
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: SK hynix P&T6 HBM4 back-end expansion (20,000+ wafers/month); test vendors not named
- [[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]] — Rubin ramp slip to H1 2027 on HBM4 supply; more HBM test capacity vs later GPU final-test volume (net ambiguous)
- [[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]] — Nvidia supply-chain commitments: KYEC test capacity doubling 2026→2027 with US expansion; SPIL turnkey incl. testing
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]] — SemiAnalysis capex cut mostly price; wafer area −15%, HBM bits −12% by 2030
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]] — China Customs Jan–Jul 2026: Singapore-origin tool imports into Shanghai/Beijing/Anhui $3.456B (2x YoY), CVD $1.93B (~56%), TC/bonding only $6.39M; Anhui heat-treatment Singapore share 3.9%→58.5%; CXMT reportedly mass-producing HBM3E; the US-share fall 16%→4.3% mixes FY2022 with 7M 2026 and is a country-of-origin series [1× web: BigGo/SEDaily]
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]] — SEMIVISION policy essay: the 16nm curb moves control from chip specs to eligibility to use the manufacturing ecosystem (fab, packaging, HBM, cloud access); scarcity shifts to trusted, traceable, compliant capacity; freed TSMC capacity absorbed with a reallocation lag; framing on public reporting, no new data, Chinese revenue at stake not quantified.
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]] — SEMIVISION ficonTEC/HTSI: photonic probing integrates into existing ATE (V93000 socket intact); DLT-D1 can also use dedicated instrumentation
- [[Research/2026-11-26 - 6857 - Advantest Stocks Crash 12p94pct in Tokyo Despite Raised Profit Forecast - news]] — GuruFocus/CNBC 25 Nov: −12.94% to ¥23,745 alongside TEL −12.5%, no company news; FY guide (OP ¥967B) intact; ~23x guided FY26 NI [est.]; Bulk: Japanese semicap most exposed to a 2028 WFE decline
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]] — 456X 29 Nov brief: Samsung pitches 2nm for Graviton 6 / Axion 3 (~2028, partial); MS advanced-logic WFE growth 42%→57% (2027E) vs memory flat at 40%; DRAM front-end shipments +58% YTD vs logic +16%; SK hynix LTSAs >50% of 2027–28 with some floors and no caps `[1×: fund estimate]`; IREN 90% prepay / $20.3B backlog

## Log
### 2026-11-26
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥19.63T→¥17.14T (Δ-12.7). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥22.70T→¥19.63T (Δ-13.5). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥24.96T→¥22.70T (Δ-9.1). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥25.22T→¥24.96T (Δ-1.0). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261105-012801)]]
- [[Research/2026-11-05 - 6857 - Advantest AI Demand Higher FY2026 Outlook - news]]: Oct 28 H1 record + July→Nov FY raise (sales ¥1,714→1,863B / OI ¥846→967B / NI ¥660→741.5B) plus ¥49 interim div and ¥280B buyback — incremental AI-tester demand confirmation; Investor Day not in extract — conviction unchanged (medium).

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥24.93T→¥25.22T (Δ1.2). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥29.23T→¥24.93T (Δ-14.7). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261022-012552)]]

### 2026-10-15
- [[2026-10-15]] | Stress test: confirmed sev 3 — Risk #1 misses HBM4 volume deferral from backend slip; FORM–TER collab live. [[Research/2026-10-15 - 6857 - Stress Test]] / [[Research/2026-10-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥29.89T→¥29.23T (Δ-2.2). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥24.80T→¥29.89T (Δ20.5). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥23.2T→¥24.80T (Δ6.9). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥22.2T→¥23.2T (+4.5%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥23.6T→¥22.2T. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260917-005712).md]]
### 2026-09-02
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-215550)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-215034)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-213947)]]
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥26.7T (~$172B USD)→¥23.6T. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-213309)]]
### 2026-05-16
- Initial thesis created. Conviction: medium — HBM test-time step-function + V93000 monopoly + 3K→10K capacity trajectory offset by 40-57x forward P/E multiple risk. Filename uses TSE code 6857 per vault convention for Japanese-listed equities (consistent with 285A-Kioxia, 6981-Murata, 2802-Ajinomoto); user-supplied alias ADVT retained in tags for search continuity. Kill trigger: any Teradyne HBM5 hybrid-bonding qualification win at Samsung or SK Hynix by Q4 2027.

### 2026-05-17
- Addressed user callouts: 6857 — added §Business Model → "Tester ecosystem — probe cards, handlers, load boards" (four-component test-cell stack table, probe-card OPEX economics, FormFactor consumable-spend dynamic, Tokyo Seimitsu MoU strategic logic) and §Industry Context → "Test quality, yield, and operator know-how dynamics" (test-escape vs overkill bidirectional economics with ~$260M/yr HBM4 overkill loss math, equipment-age effects modest on leading-edge fleet, OSAT operator know-how as moat-compounding factor pushing realistic switching cycles to 18-30 months). Conviction unchanged — additions strengthen moat understanding without altering the central HBM test-time scaling thesis.

### 2026-05-22 (manual)
- Status change: portfolio-wide realignment — not in current Live Portfolio holdings; status active→monitoring.

### 2026-05-24
- Comparison [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Advantest wins decisively on consolidated ROIC (~25-28% vs Ajinomoto group ~10-12%) and headline growth purity (+26% revenue, zero food/amino dilution), but trades at ~80% multiple premium to Ajinomoto on EV/Revenue (5.8× vs 3.2×) and ~50% FCF-yield discount (2.1% vs 3.5-4%) for ~75% of the same AI-capex correlation — the spread is the AI-purity premium and the SEMICAP comp anchor. The Ajinomoto ABF segment standalone (>50% margin, +31% growth) actually rivals Advantest's consolidated ROIC, meaning the cross-comparison reveals less about competitive superiority and more about whether the investor is paying for purity or buying embedded discount. Conviction unchanged at MEDIUM — comparison reinforces the multiple-compression risk already flagged (#5) and the China entity-list tail (#7) but introduces no new disconfirming evidence on the HBM test-time monopoly framing.

### 2026-05-29
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]: share corrected to mgmt-stated ~66% overall (+10pp) / "majority" in AI accelerators (95%/80% were sell-side est.); "10K by 2028" → 10K systems/yr capacity, "more likely CY2029"; FY26 GM guided ~63%. HBM4 test-time pillar uncorroborated in FY25 calls — realized driver is SoC/AI accelerators — conviction unchanged (medium).

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis names Advantest among E/O photonic-test positioners (un-standardized emerging TAM) — net-new optionality adjacent to the core HBM/SoC test thesis, not yet sized. Conviction unchanged (medium).

### 2026-07-09
- Mental models pass: batch-2 evidence sweep populated ## Mental Models — HBM4 test-time pillar still uncorroborated (#18: realized driver is SoC/AI share 56→66%), services annuity refuted (~10% mix not 22%), TER Magnum 7H + Korean insurgents probing the gate; CLOSE price trigger breached 3x on a broken price basis — /numbers 6857 + trigger re-anchor required — conviction unchanged (medium); Q1 FY26 print Jul 29.

### 2026-07-12
- Numbers refresh: 1 metric updated, 1 material. Market Cap ¥4.8T→¥21.6T (confirms the ¥28,550 vs ¥6,400 price-basis break already flagged in Mental Models; USD parenthetical left unconverted, JPY/USD rate not confirmed). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260712-173508)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 0 metrics changed — Market Cap ¥21.6T essentially flat (+0.1%), rounds to the same displayed value. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260712-183936)]]

### 2026-08-12
- [[Research/2026-08-12 - 6857 000660 BESI - HBM 3D Assembly Test Yield - news]]: HBM4/5 test complexity + hybrid bonding raises ATE content — conviction unchanged (medium).

### 2026-08-15
- Metrics synced: 24 figures across 5 sections. Price basis ¥6,400 / ¥21.6T / 5.8x EV-Rev → ¥36,870 / ¥26.7T / 16.3x; fwd P/E 40-57x→45.5x on ¥810 EPS. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Inert (Gate 2 fail; org conversion Weak); 45.5x already prices the pipeline. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-27
- Status change: monitoring → active — watchlist coverage-tier review; conviction unchanged (medium). Sector note annotation corrected in [[Sectors/Semiconductor Test Equipment]].

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Layer-5 adjacency (100-second / 4-stage CPO test stack); does not print HBM4 production test-time >14h or Teradyne HBM5 qual — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).

### 2026-09-12
- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: Nomura Buy + ASIC/CPU tester mix colour — no HBM4 test-time or backlog unit print — conviction unchanged (medium).

### 2026-10-02
- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Teradyne Magnum E2 launches for next-gen HBM/AI-DRAM test — product-roadmap watch vs Outstanding Q / CLOSE trigger; not a disclosed HBM5 qual win — conviction unchanged (medium).

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap — optical probe / packaging-test constraint beside SiPh foundry scarcity — soft ATE adjacency — conviction unchanged.
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang — path-agnostic optical/ATE test toll; CPO ramp multiplies full-wafer/double-sided probe intensity — conviction unchanged.

### 2026-10-05
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]]: no ATE content — export-control colour for the 2026-10 BIS update-cycle catalyst only — conviction unchanged (medium).

### 2026-10-06
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA names wafer-level ATE (Teradyne/Advantest) as standard flow, but the Cerebras bottleneck is system-level test of an assembled wafer that ATE does not solve — no incremental test-intensity read — conviction unchanged (medium).
- [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]]: weakens, does not break, Risk #7 — domestic DRAM CP/FT substitution (TBSTest TM8000 in volume since 2024, 300+ systems, ~15% China memory ATE 2026E) is a second, gradual, non-BIS channel into the China sleeve (unsized); HBM final-test share not contradicted (no Chinese HBM FT adoption evidenced); Insight #1 mechanism supported but no per-stack hours, so HIGH leg 1 not touched and "HBM4 test-time UNCORROBORATED" stands; MM #2 periphery now has Chinese counterparties; LOW leg 3 (BIS) untouched — conviction unchanged (medium).

### 2026-10-07
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]: mixed for the China OQ (~12–15% exposure) / Risk #7 — a larger captive test floor at China's largest DRAM maker supports test-intensity volume, but CXMT is plausibly the unnamed TBSTest CP+FT user in the 10-06 note [inference], so commodity-memory test localises at Advantest's expense; HBM test untouched; LOW leg 3 (BIS) untouched — conviction unchanged (medium).
- [[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]]: widens the AI-ASIC share OQ — Teradyne adds a reliability-stress insertion per AI device outside the ATE final-test socket where the ~80% share is measured, a per-device test-spend pool the thesis does not model; whether Advantest has an AI-logic SLT/burn-in answer is open (sources silent); MM #2 periphery read extended; no HIGH/LOW/CLOSE leg touched — conviction unchanged (medium).

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: low weight — layer-group partial-good binning implies more test insertions per HBM stack [VB read, low confidence]; no vendor named — conviction unchanged (medium).
- [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]]: low weight — same read as 10-07: burn-in is a per-device insertion outside V93000 final test; no registered trigger touched — conviction unchanged (medium).

### 2026-10-10
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]]: soft positive for HBM test-intensity framing — PI expects inspection/metrology to matter more as die value rises; no Advantest order content — conviction unchanged (medium).
- [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]: Counterpoint — 16-Hi remains prep-not-volume for Rubin (12-Hi stays primary); do not treat Rubin as near-term demand catalyst for broad 16-Hi/hybrid-bonding ATE ramp — conviction unchanged (medium).

### 2026-10-13
- [[Research/2026-10-12 - Macro - Shanaka Geopolitics Monthly Issue 01 - deep-dive]]: Shanaka Issue 01 — Hormuz/geo monthly; Japan semi-test equipment geo-risk adjacency only — conviction unchanged (medium).
- [[Research/2026-10-13 - 6857 - FormFactor Teradyne 300M Strategic HBM Test Collab - news]]: FORM–TER broad HBM/advanced-pkg/SiPh test collab + TER $300M FORM equity; no end-customer/SKU; FORM already largest V93000 HBM consumable — peer ecosystem deepen, not Advantest displacement print — conviction unchanged (medium).

### 2026-10-14
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]]: Advantest joins AMAT EPIC innovation tier (Lefever: joining front-end process data with back-end test for 3D/heterogeneous integration, yield and ramp); Teradyne/FormFactor absent from roster — option value on test intensity, mildly supportive of incumbency; no HBM4 test-time/V93000/Teradyne trigger touch — conviction unchanged (medium).

### 2026-10-16
- [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]]: SiPh test moves from option to small shipping line (TRITON cell in foundry volume at five-foundry 300 mm SiPh base; racks sold out) but depends on FormFactor prober IP now partly Teradyne-aligned → Insight #5 challenged, new OQ added; no HBM/V93000-unit/BIS trigger touched; still unsized — conviction unchanged (medium).

### 2026-10-22
- [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]]: weak match — Nvidia supply-chain test capacity doubling cited with DSX/Rubin ramp [inference] — conviction unchanged.

### 2026-10-23
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: Nvidia expects total test capacity 2× CY26→CY27 (KYEC $1.1B US advance, HVM Apr 2027; Singapore Feb 2027) — cleanest third-party SoC-tester volume signal this cycle and relevant to the LOW '<700 units/yr V93000 guidance' leg (moves away) ahead of the 28 Oct print; but 5,000/yr Advantest plan (+67%) < 2×, so either test time per device rises or another vendor (TER/SLT) takes share — watch 28 Oct; HIGH legs (HBM4 test time, >900 CY27 bookings) untouched — conviction unchanged.

### 2026-10-24
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: weak match — test names caught in the 22 Oct macro sell-off; no structural input — conviction unchanged.

### 2026-10-28
- [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]]: Rubin final-test time up to ~7x Hopper (no vendor or units named) → colour for the test-intensity insight, not a trigger touch — conviction unchanged (medium).
- [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]]: weak match — more, shorter 8-Hi stacks per bit imply more HBM test inserts (analysis) — conviction unchanged.

### 2026-10-29
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]]: Record Q2; FY guide raised (OP ¥967B, 51.9%; net ¥741.5B ≈ ¥1,020/sh [est.] vs FMP ¥810 → ~34x, not ~45x, guided EPS; Risk #5 / 45.5x question overstated); upside from SoC (top of range ~$11.5B) while memory held at midpoint → #18 'right stock, wrong mechanism' confirmed a third quarter; >5,000 SoC systems/yr already in place (Insight #2 pulled forward ~5 months). ⚠️ Conviction Triggers unit basis looks mis-scaled (>900 V93000 bookings HIGH / <700 units/yr LOW vs >5,000/yr capacity) — re-anchor via /deepen Conviction Triggers; no trigger fired — conviction unchanged (medium).
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]]: Peer read: Teradyne record Memory test quarter is not a disclosed HBM final-test/HBM5 qualification → HIGH leg (no Teradyne HBM qual through Q4 2027) and CLOSE leg untouched; peer-demand confirmation, not share loss — conviction unchanged.

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: restates the 29 Oct guide raise (HBM + advanced-logic test); no trigger touched — conviction unchanged (medium).

### 2026-11-03
- [[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]: weak match — Aehr's Q1 FY27 (Sonoma >12 systems/month; new FOX-XP HVM evaluation at a Taiwan OSAT) implies no Advantest WLBI entry; AEHR's incumbent-native-WLBI LOW leg not fired — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]: Raised FY2026 guide flagged as first in line for revision; no V93000 / services / BIS leg touched — conviction unchanged (medium).

### 2026-11-13
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]]: Memory output at record pace supports memory test-time demand (HBM/DRAM test intensity) — supportive, low signal, conviction unchanged (medium).
- [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]]: A new Samsung back-end fab plus HBM4E is incremental memory test demand in 2027–28 — supportive, conviction unchanged (medium).

### 2026-11-14
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]: 10,000 testers/yr target pulled forward a year to end-CY2027 [2 sources: Nikkei; Digitimes via Semi Doped], superseding 'end-CY2028, more likely CY2029' (Insight #2, Key Metrics, Bull Case updated, Tier A); unit-basis trigger legs still mis-scaled (29 Oct flag stands); bullwhip lag applies — supportive, conviction unchanged (medium).

- [[2026-11-15]] | Stress test: confirmed sev 3 (unchanged) — trigger legs mis-scaled vs the 10,000 testers/yr target; HBM4 volume-deferral still unmodelled. [[Research/2026-11-15 - 6857 - Stress Test]] / [[Research/2026-11-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.

### 2026-11-16
- [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]]: A new HBM4 back-end line at the V93000-single-sourced HBM customer implies more final-test cells in H1 2027 (inference; source says 'inspection', no ATE named), so the HBM4 test-time and >900-unit CY2027 legs are not touched — directional order-flow signal only, supportive, conviction unchanged (medium).

### 2026-11-17
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]: SK hynix back-end tool orders are a weak positive; no test vendor named — unchanged.
- [[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]]: HBM4 output bottleneck argues for more test capacity, while a delayed Rubin ramp pushes GPU final-test volume right; read-through only — unchanged, conviction unchanged (medium).

### 2026-11-19
- [[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]: KYEC test capacity doubling 2026→27 and SPIL turnkey test, Nvidia-funded — Catalyst — strengthened (tester demand), conviction unchanged (medium).
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]: AI capex cut lands on price rather than units; test volume least affected — Catalyst note — unchanged.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: ASE's NT$248.9B AI chip test plant (Kaohsiung, due 2028–2029) adds to test-capacity build-out evidence with no Advantest-specific data; no trigger leg touched — low signal, conviction unchanged (medium).
- [[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]]: test not covered; a real CXMT HBM3E ramp would need memory testers — context only — unchanged.
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]: WFE excludes test; logic and HBM ramps seen as robust — unchanged; conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]: test named as a leading indicator of AI supply constraints and a traceability requirement for test houses; no data and Advantest not named — low signal; conviction unchanged (medium).

### 2026-11-24
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]: ATE-attached optical probers leave the tester socket with incumbents; the SiPh-cell question becomes three-way at the prober layer — Related Research only — strengthened (mild); conviction unchanged (medium).

### 2026-11-26
- [[Research/2026-11-26 - 6857 - Advantest Stocks Crash 12p94pct in Tokyo Despite Raised Profit Forecast - news]]: 25 Nov −12.94% to ¥23,745 on sector-wide AI-capex doubt with the FY26 guide intact → the 'de-rating, not a print miss' risk is realised (~23x guided NI [est.]) — Risks #5 (rewritten) — weakened (price/multiple, not operating); no Conviction Trigger touched (V93000 >900 HIGH, sub-700 cadence LOW and BIS legs untouched; excess-capacity tariff is not an export control); Key Metrics/Summary 45.5x basis flagged stale → /numbers 6857; conviction unchanged (medium).

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: KYEC (Nvidia GPU tester) files for a 2nd, larger Singapore site ~6 months after its first and cites strong AI test demand [1×: MoneyDJ]; ASE LEAP+test ~$8B 2027 — consistent with the 19 Nov test-capacity doubling — conviction unchanged (supports).

### 2026-11-30
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]]: 456X cites WinWay on test times doubling `[1×]` — supports the test-intensity insight; no new Advantest data — conviction unchanged (medium).

### 2026-12-02
- Numbers refresh: 1 metric updated (FMP), 0 material; 9 custom FY-basis rows skipped. Market Cap ¥17.14T→¥20.11T (+17.3%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 8 locations in 5 sections (all via refreshed Key Metrics table). Largest: Stock Price / Market Cap / Forward P/E basis reconciled across 8 locations. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-deepen-metrics-sync 2026-12-02-215119)]]
