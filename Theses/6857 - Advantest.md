---
publish: true
date: 2026-12-03
tags: [thesis, semiconductors, semiconductor-test-equipment, ATE, HBM, AI-compute, 6857, ADVT]
status: active
conviction: medium
sector: Semiconductor Test Equipment
ticker: 6857.T
source: Q4 FY2025 results (8 May 2026), sell-side reports, vault sector note [[Sectors/Semiconductor Test Equipment]]
key_metrics_last_refreshed: 2026-12-31
quartr_id: 15570
---

# Advantest (6857.T)

## Summary

Our earlier March 2028 bull case of ¥2.6tn sales and ¥1,370 EPS now sits alongside [S&P Global’s 23 December consensus](https://stockanalysis.com/quote/tyo/6857/forecast/) of roughly ¥2.59tn and ¥1,440. At ¥26,340 (FMP, 28 December) we pay 18.3× those earnings but 25.6× [management’s March 2027 guidance](https://www.advantest.com/en/investors/financial-highlights/forecast/); to earn the current price at a 20× exit multiple on the longer-dated sales estimate, Advantest would need to sustain a 50.3% operating margin, assuming 27% tax, no net financial income and 722m shares. We would underwrite that margin on the additional instruments and licences a customer buys for its logic testers as components get more expensive, with no need to assume that a taller memory stack occupies a tester for longer.

## Key Non-consensus Insights

[SK hynix’s 27 December production announcement](https://news.skhynix.com/en/mass-production-hbm4e/) lets us separate the number of stacks from the number of memory dies. At a constant 96GB of HBM4E on 32Gb dies, three 8-high stacks replace two 12-high stacks, so the 24 memory dies are unchanged whilst base dies and completed stacks rise 50%. Holding yield and parallelism constant, final-test hours per GB rise unless time per stack falls by at least one third; this comparison across output volumes assumes no particular accelerator layout. [[Theses/000660 - SK Hynix]] has already ordered [₩35.64bn from UniTest](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261221900126) and [₩49.2bn from Digital Frontier](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261221800244) including HBM4 wafer testers, the latter also covering other equipment. These purchases show a route for local vendors to capture part of the expenditure before final test.

**The memory test estimate needs two measurements.** The May assumption of 14–18 hours per HBM4 stack has no corroborating disclosure of elapsed hours or concurrently tested stacks. Neither can be inferred from annual production capacity for V93000 logic testers. The [memory line](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_slide.pdf#page=16) includes non-volatile memory, so even growth above DRAM bit shipments would not isolate final test per stack.

**The 5,000 → 10,000 systems/year capacity option concerns AI logic.** SoC-tester build capacity (annual production capacity, not installed base) passed 5,000 systems a year by the 28 October call, about five months ahead of our May read of 5,000 as a March 2027 'bare minimum'; the 10,000 level originally scheduled for end-FY2028 was reported by Nikkei and Digitimes as moving to end-CY2027 ([[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]), whilst [management’s Q7](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_QA.pdf#page=2) left the precise date open and treated 20,000 as an internal discussion ahead of the next medium-term plan. Buy-side discounted the target as aspirational after the FY2023 down-cycle (sales down 13% to ¥486.5B on mature-node inventory absorption, separate from leading-edge AI capacity); contract manufacturing can limit fixed costs, but the components still sit on Advantest’s balance sheet. The capacity is sized to GPU, custom-ASIC and CPU tester demand under 18-month customer forecasts, and HBM test hours play no visible part in it. The open leg is price: the EXA Scale QX test head (17 November 2026) extends the platform, but the 15-20% ASP step-up we attached to a 'Gen 3' system in 2027 is our May estimate, unconfirmed by the company, and the evidence of pricing power so far is gross margin (57% in FY2024, 64% in FY2025, 71.1% in Q2 FY2026), part of it mix and a one-time inventory reversal.

**Support is smaller than the reported segment.** [Management forecasts ¥148.5bn in Services and Others](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_slide.pdf#page=17) for the year to March 2027, 8.0% of sales. Only ¥86bn (4.6%) is support, with growth in the remaining ¥62.5bn driven in part by interface boards. Even an expanding installed base can therefore increase the proportion of earnings exposed to the next purchase of equipment; our prior expectation of a services-led re-rating has little support in the current mix.

**AI-logic test proliferation was the second-derivative driver in May and is the first-order driver now.** Advantest holds incumbent test programs for AWS Trainium 2/3, Microsoft Maia, Meta MTIA and Google TPU v5/v6 (our May mapping, from teardown and channel chatter), each a 2-4 year tester deployment with custom load boards, probe cards (FormFactor an incumbent, exclusivity unverified) and test methodology IP that does not port to Teradyne without 12-18 months of re-qualification. Since then the SoC tester market grew 68% to $6.9B in CY2025 and management's CY2026 estimate has moved from $8.7-9.5B in April to ~$11.5B in October, Advantest's share rose from 56% to 66% with further gains expected in 2026 and 2027, including at accounts 'where we weren't necessarily the incumbent', and agentic AI has added server CPUs (x86 and Arm on the same V93000) as a volume leg that was in nobody's model. Customers are quoting mid-to-high-50s CAGRs through 2029, which the base rate for sustained growth at this revenue scale argues against, and the counter-evidence sits at the edges of the share number: Teradyne's compute test rose nearly 50% YoY in Q3 2026, it expects dual-vendor sourcing to open more compute sockets in 2027, and its Titan HP burn-in adds an insertion outside the final-test socket where share is measured. Today's wins are forward bookings for as long as procurement teams tolerate a single vendor at 66-70%.

**The additional test opportunity sits on either side of packaging.** The [HA1210](https://www.advantest.com/en/news/2026/20261208_02.html), developed with Tokyo Seimitsu for the V93000, has undergone customer evaluation for testing individual dies before assembly, with commercial availability planned for spring 2027. At the other end of the line the [6037](https://www.advantest.com/en/news/2026/20261207.html) has begun shipping for package burn-in at up to 3kW of thermal control per device, with configurations offering up to 192 sites. A customer adding an earlier screen to avoid scrapping a finished package could also shorten its final test programme, so the investment case depends on total paid tester time across both steps.

> [!question] 2026-05-17 → Addressed 2026-05-17
> **Prompt:** *Explain what a probe card is and how does it relate to a testing equipment.*
>
> **Response:** Probe card is the wear-part electromechanical interface that physically lands thousands of micro-spring contacts on die pads — for HBM4 at 2,048-bit I/O it lands ~3,000+ contacts at micron-level position tolerance while maintaining signal integrity at multi-GHz speeds, sitting between the V93000 tester and the wafer/die. Full breakdown of the tester + probe-card + load-board + handler stack and probe-card OPEX economics: §Business Model & Product Description → Tester ecosystem — probe cards, handlers, load boards.

> [!question] 2026-05-17 → Addressed 2026-05-17
> **Prompt:** *Are there test quality, test 'yield' issues for the ATE process, influenced by equipment age/quality and specific OSAT operating knowhow*
>
> **Response:** Yes — test "yield" is bidirectional (escapes vs overkill, with HBM4 overkill at 0.5% representing ~$260M/year of scrapped good silicon at 2027 industry volumes). Equipment age effects are modest on the leading-edge fleet (HBM lines run ≤3-year-old EXA Scale exclusively), but OSAT and customer operator know-how is the bigger variable and compounds the IP moat — pushing realistic switching cycles to 18-30 months rather than the 12-18 months cited from IP re-qualification alone. Full mechanism: §Industry Context → Test quality, yield, and operator know-how dynamics.

## Outstanding Questions

**What do final-test time and parallelism imply for hours per GB?** [SK hynix](https://news.skhynix.com/en/mass-production-hbm4e/) has begun 8-high HBM4E production to provide qualification units, with volumes to follow customer demand. Even if the number of completed stacks rises, the test benefit disappears if elapsed time falls or more stacks can run simultaneously. The January result is a chance to separate disclosure of memory tester sales from disclosure of customer test methodology.

**Will Teradyne win an HBM hybrid-bonding qualification, and does the window open before our Q4 2027 deadline?** Hybrid bonding (BESI's D2W moat) requires new test methodology and dual-source qualification trials, but JEDEC's April 2026 package-thickness relaxation deferred its mandatory adoption to HBM5, which puts the re-qualification window in 2028-2029, probably beyond the date our CLOSE trigger was written to. The gate is being probed earlier and lower in the stack instead: Teradyne's Magnum 7H (HBM2E through HBM4E, base-die wafer test to memory core test and burn-in) is shipping in volume at 'the largest HBM manufacturers', Magnum E2 launched in September for next-generation HBM, Teradyne reported a record Memory test quarter in Q3 2026 and agreed a $300M FormFactor stake in October, and Korean suppliers (Techwing's cube prober, Digital Frontier) plus SK Hynix's in-house HBM4 SiP/SLT test are taking insertions around the final-test socket. None of this is a disclosed final-test win at Samsung or SK Hynix, and SK Hynix remains on Advantest for HBM3/3e/4 final test as far as any source shows, but Samsung, the natural Teradyne path-in, has been closing the HBM revenue gap (Bernstein has it ahead of SK Hynix in 3Q26, [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]), which raises the weight of the less-locked customer. A first final-test win would weaken the incumbent, but the written CLOSE rule requires a specifically identified HBM5 hybrid-bonding qualification at Samsung or SK hynix by Q4 2027; it does not specify any arbitrary reassignment of market share.

**Has the capacity question flipped from shortage to overbuild?** In May the worry was that Advantest could not build fast enough and would push customers into Teradyne dual-sourcing trials; with more than 5,000 SoC systems a year in place, an unconfirmed timetable for 10,000 and 20,000 under discussion, the constraint has moved to components (memory for the testers themselves, where customers 'have to provide us the memory' to get testers) and the risk has moved to the other side of the ledger. Management now runs a 'just-in-case' model with strategic inventory, has lifted some product capacity tenfold and some module capacity twentyfold, and states that insufficient capacity is a greater risk than inventory write-downs, which is the correct call in an allocation market and also the posture equipment vendors hold at the top of a cycle. The offsets are that contract manufacturers carry most of the fixed cost, the platforms are long-lived so inventory does not obsolesce quickly, and customers are sharing 18-month forecasts. We need quarterly tracking of inventory against sales and of lead times (reported, unconfirmed, at 6-8 months for packaging and test tools in October), since lengthening inventory with shortening lead times would be the first sign that the build has overshot.

**What share of AI-logic test does Advantest hold once hyperscalers second-source?** Management's answer is 66% of SoC test in CY2025 heading above 70%, a majority in each of GPU, custom ASIC and CPU, and share gains continuing through 2027, with the official statement on the 70% level due around the April 2027 results. Trainium 2, Maia 100 and TPU v5p were V93000 per teardown chatter, but hyperscaler procurement teams avoid single-source dependencies, and the opposing datapoints have accumulated: Teradyne's first merchant-GPU win in Q1 2026 (customer unnamed through its Q3 release), its expectation that dual-vendor sourcing opens more compute sockets in 2027 with a hyperscaler ramp weighted to mid-2027, and Google's reported qualification of TPU v7 on both platforms. Nvidia expects its total test capacity to double from CY2026 to CY2027, funding KYEC's US and Singapore sites directly, and whether that floor fills with V93000 alone is the test of the 'industry standard' claim. A drift from 66% towards 60% by 2028 would not show in revenue while the market grows 50% a year, which is why the share figure at each calendar-year disclosure matters more than the sales line.

**How much of the China business is exposed to restrictions or substitution?** [Shipments into China](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_slide.pdf#page=7) represented ¥159.5bn of ¥845.2bn first-half sales. The [enrolled S.6088, §3](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm) refers to equipment classifications including 3B002; that does not establish an Entity List expansion naming the V93000 class, nor the loss of every sale to China. We would look separately for buyer-level licensing restrictions and domestic alternatives winning production work.

**Does final test move towards the foundry as the HBM base die becomes logic?** TSMC's CoWoS-L architecture for HBM4/5 pulls more of the integration value chain into the foundry (logic die, HBM stack and interposer tested as an integrated assembly), whereas HBM final test has historically been done by the memory vendors before shipment. There is a credible bear case in which TSMC pushes a 'ship-and-integrate' model where final test happens post-CoWoS-L and it procures its own ATE fleet; this would not eliminate Advantest demand but would reset pricing power, since TSMC has scale-buyer leverage that SK Hynix lacks. The April 2026 TSMC technology symposium and the JEDEC HBM4 updates passed without such a disclosure in any source we hold, and the question has instead sharpened at the custom base die: Google is reported to be sourcing a custom HBM5 base die through MediaTek for TPU v10, SK Hynix has built in-house HBM4 SiP/SLT test, and hybrid-bonded stacks blur who owns design-for-test between memory vendor, foundry and ASIC house. Advantest's seat in Applied's EPIC programme (joining front-end process data to back-end test, with Teradyne and FormFactor absent from the roster) is the hedge; the observable is who buys the testers for HBM4E/HBM5 base-die and stack test in 2027-2028.

**What multiple are we paying for tester earnings?** The [interim securities report](https://www.advantest.com/document/en/investors/ir-library/report/IR_SecuritiesReport_85th_1H_en.pdf) identifies ¥54.17bn of first-half gains on financial instruments tied to strategic investments. Subtracting only this item from guided net income at an illustrative 27% tax rate reduces EPS to about ¥972, or 27.1× at the 28 December price; that sensitivity leaves the economic value of the investment assets separate from the return on manufacturing testers.

**Is the SiPh production cell Advantest's socket or FormFactor's?** (added 2026-10-16) The V93000 + FormFactor/TEL TRITON electro-optical cell is installed at 300 mm SiPh foundries and in volume, and turnkey optical racks are selling out ("couldn't keep up with demand"), so SiPh test is now a small shipping line, not only press-release optionality. But the cell runs on FormFactor's optical/fiber-alignment prober IP, and Teradyne took $300M of FormFactor equity under a collab that names SiPh (13 Oct). If FormFactor offers the same stack under Teradyne testers, Advantest's first-mover cell becomes a contested socket — a SiPh version of the Teradyne-share question, and a challenge to the tester’s ability to retain the integration margin. The 28 October call gave the first sizing: management sees CPO test doubling or tripling annually for a couple of years to a roughly $1B market, growing fast but 'smaller than SoC testing', and claims a strong and growing share; FormFactor lifted its 2026 TRITON/CPO outlook to >$30M the same day, and ficonTEC's ATE-agnostic prober (16 November) makes the prober layer a three-way contest with the tester socket left with the incumbents. *Still to be answered by*: TRITON exclusivity terms; any Advantest steer of SiPh probing to Tokyo Seimitsu; V93000 count per SiPh cell; Advantest's own SiPh revenue, which remains undisclosed, as does any OpenLight shipment ([[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]]; [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]).

## Business Model & Product Description

**Core business**: Automated Test Equipment (ATE): large-format semiconductor test systems that verify die functionality at wafer probe and final test stages. ATE is the "exit gate" for every advanced semiconductor before shipment. Advantest's product line splits across SoC test (logic, including AI accelerators and CPUs), memory test (DRAM, HBM, NAND), and a smaller mechanical handling/services arm.

**Revenue segmentation** (FY2025 actuals to March 2026, ¥1,128.6B total revenue; Advantest moved to two reportable segments from FY2025, and the four-way FY2024 split in our May underwriting summed to ¥622B against reported FY2024 sales of ¥779.7B, so it is withdrawn):

| Segment | FY2025 Revenue | % of Total | FY2026 read (28 Oct guide: ¥1,863.0B) | Key Products |
|---------|----------------|------------|----------------------------------------|--------------|
| Test System Business | ¥1,019.4B (+49.3%) | 90.3% | H1 ¥770.2B (+61.2%); SoC test systems guided to ¥1,375.0B and memory test systems to ¥229.0B for the year | V93000 EXA Scale (SoC); T5503HS2 / T5801 (DRAM), T5851 (NAND); M4841 / M5241 handlers |
| Services and Others | ¥109.2B (+12.7%) | 9.7% | H1 ¥75.0B (+53.7%), 8.9% of H1 sales | Support services, consumables, test interface boards |

**Flagship product, V93000 EXA Scale**: Multi-site, multi-platform ATE introduced 2021. Modular pin scale architecture allows configuration for 5nm/3nm/2nm leading-edge logic (GPUs, AI ASICs, CPUs, networking), extended in 2026 by the Pin Scale 5000B digital card (April) and the EXA Scale QX test head with 36 instrument slots (November). Single system price: $3-5M depending on pin count and instrument loadout (our May estimate). Advantest does not disclose unit shipments; annual SoC-tester build capacity passed 5,000 systems in October 2026, which makes the 800-1,000 unit figure in our May underwriting unreliable and leaves the unit thresholds in Conviction Triggers mis-scaled.

**Memory test sequence.** Screening DRAM dies before assembly reduces the risk of losing the other good dies on a defective stack; testing the stack validates the interconnects, and burn-in on the finished package can expose failures caused by prolonged thermal stress. A purchase order for one insertion gives no direct measurement of the cycle time at the others.

**Business model nuances**:
- **Test program IP lock-in**: Customer engineering teams spend 6-12 months developing test programs for each new chip. The test program is V93000-platform-native. Switching to Teradyne requires a 12-18 month re-qualification cycle. This is the source of the high-end logic share moat (66% of SoC test in CY2025 on management's figure).
- **Capital intensity at customer**: A typical HBM final test cell costs $4-5M (tester + handler + probe card + load board). Our May 2026 estimate had SK Hynix deploying 200-400 cells for the HBM4 ramp and Samsung similar; neither has disclosed a count. Tester is the largest single line item, and since October 2026 customers have begun funding the test floor directly (Nvidia's $1.1B advance to KYEC).
- **Services revenue is sticky and lower margin than hardware**: the May underwriting had 35-40% operating margin on services against 25-30% on hardware; reported segment margins run the other way, ~8% for Services and Others in FY2025 and ~28% in H1 FY2026 against ~51% and ~59% for Test Systems, so mix shift towards hardware is what has lifted the blended margin from 29.3% in FY2024 to a guided 51.9%.

**Geographic mix.** [First-half ship-to data](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_slide.pdf#page=7) put Taiwan at ¥439.9bn (52.0%), China at ¥159.5bn (18.9%) and South Korea at ¥132.0bn (15.6%); the destination is where the machine is delivered, which need not be the domicile of the chip designer funding the programme.

### Tester ecosystem — probe cards, handlers, load boards

A complete test cell is an integrated four-component stack, not the ATE alone. The tester is the most expensive line item but the smallest fraction of total cell touchpoints over a 7-10 year service life.

| Component | Function | Vendor landscape | Price per HBM4 cell |
|-----------|----------|------------------|---------------------|
| **Tester** | Signal generation / measurement: drives test patterns into the die, captures response data, runs BIST routines | Advantest ~95% in HBM final test (sell-side est. at May 2026); Teradyne Magnum 7H now ramping at the largest HBM makers | $3-5M |
| **Probe card / socket** | The probe card contacts die pads during wafer or bare-die probing; sockets interface with packaged devices | FormFactor and Micronics at probe; [[Theses/6515 - WinWay Technology]] and Cohu in sockets | Varies by process and pin count |
| **Load board** | PCB that routes signals between tester pin electronics and the probe card / socket; custom-designed per chip program | Customer engineering teams + third-party fabricators | $50K-$200K |
| **Handler** | Mechanical robot: picks, places, temperature-conditions, and presents die to the tester; performs binning and throughput sequencing | Advantest M4841 (memory) / M4171 (SoC), Cohu, Hon Tech | $400K-$1M |

**Contact wear.** Holding the probe on a die while the tester runs a longer sequence can increase occupied tester hours without adding a single touchdown. We would therefore model replacement demand using actual contacts per site, cleaning cycles and yield, allowing for a larger interface at higher parallelism without automatically increasing the number of cards consumed.

[Teradyne’s US$300m investment in FormFactor closed on 9 November](https://www.sec.gov/Archives/edgar/data/1039399/000110465926126227/tm2629559d2_s3asr.htm) with 2,234,887 shares issued. That strengthens the integration incentive for Teradyne, but a joint prober with Accretech does not give Advantest ownership of the cards or imply that FormFactor will stop supplying the rival platform.

## Industry Context

The ATE market is a structural duopoly that has tilted towards Advantest as AI took over the mix: the tester market reached ~$9B in CY2025, the SoC tester market within it grew 68% to $6.9B and is tracking ~$11.5B for CY2026 alongside $2.5-3.0B for memory testers, and management puts its SoC share at 66% (56% in CY2024) and cites 61% of the $2.1B CY2025 memory-tester market, which supersedes the ~31% / ~23% / ~6% Advantest / Teradyne / Cohu split we carried in May. The duopoly has been stable for two decades. Switching costs (test program IP), capital intensity of the equipment base ($3-5M per tester), and the multi-year qualification cycle for new chip programs prevent new entrants. China's domestic ATE push (Changchuan, Huafeng, TBSTest in memory) is targeted at mature nodes and commodity DRAM; 7nm and below remain Advantest/Teradyne.

**Sub-segment dynamics** (shares are vault sub-segment estimates set in May 2026 unless stated as management figures):

- **HBM final test**: Advantest ~95% share on sell-side estimates. The 'Teradyne <5%, Samsung legacy positions' framing is stale: Magnum 7H is ramping at the largest HBM manufacturers across wafer test, memory core test and burn-in, and our Teradyne work has it above 50% of HBM wafer test, a different insertion from final test. SK Hynix is single-sourced on Advantest for HBM3/3e/4 final test as far as any source shows. This is the most concentrated pocket of the ATE market, though at ~12% of Advantest's guided FY2026 sales the memory line is no longer the largest or fastest-growing one.
- **High-end logic (AI accelerators, advanced CPUs)**: Advantest ~80%, Teradyne ~20% on sell-side estimates, with management claiming a majority in each of GPU, custom ASIC and CPU. Custom AI ASICs (Trainium, Maia, MTIA, TPU) primarily V93000. NVIDIA Blackwell/Rubin uses V93000, although Teradyne booked a first merchant-GPU win in Q1 2026 with the customer unnamed. AMD MI300/MI350 uses both platforms.
- **Mobile SoC (smartphone application processors)**: Teradyne ~60%, Advantest ~40%. Apple A-series, Qualcomm Snapdragon historically Teradyne UltraFLEX.
- **Mature logic, microcontrollers**: Fragmented, Teradyne slight lead.
- **NAND test**: Advantest ~40%, Teradyne ~35%, others 25%.

A wafer prober positions the contacts, a probe card connects the die and automated test equipment supplies the stimuli and measures the response. A final-test insertion uses a different interface on a packaged device. Screening earlier protects the value of other good components that would be lost in a defective assembly, but an extra wafer insertion benefits Advantest only to the extent it supplies the tester, and it may shorten the time the customer pays for later in the process.

**Pricing power trajectory**: Improving, and visible in the margin more than in any disclosed ASP. ATE has historically been a price-taker in logic (Teradyne competition), but allocation has shifted dynamics: customers need throughput more than price, TSMC is reported to be forgoing tool discounts, and Advantest reprices through configurations and licensing to pass on DDR component costs. Gross margin has gone from 57% in FY2024 to 64% in FY2025 and 71.1% in Q2 FY2026 (with a one-time inventory reversal in H1 and management guiding operating margin to settle in the low 50s). The +15-20% ASP step on a V93000 'Gen 3' in 2027 remains our May estimate; the pricing-discipline test will come in the first flat year, since the last down-cycle (FY2023) took operating margin from 29.9% to 16.8%.

**Structural forces reshaping the sector**:
- AI-logic test content and insertions per device (the realised driver: GPU, custom ASIC, and CPU volume from agentic AI)
- HBM test-time elongation (the original central thesis, still unreported)
- Custom AI ASIC proliferation (every hyperscaler builds their own silicon, each needs a 5-7 year test infrastructure commitment)
- Hybrid bonding adoption (BESI's D2W moat; deferred to HBM5 in 2028-2029, which is when the Teradyne window opens)
- Customer-funded test capacity (Nvidia's $1.1B KYEC advance; total Nvidia test capacity to double CY2026 → CY2027)
- China onshore ATE buildout (targeted at mature nodes and commodity DRAM, not yet a leading-edge threat)
- Advantest’s [6037 package burn-in](https://www.advantest.com/en/news/2026/20261207.html) and Teradyne’s [Titan HP burn-in and system-level platform](https://www.teradyne.com/products/titan-hp/) compete for reliability spending; neither establishes a win in wafer-level burn-in or a particular HBM5 qualification.
- Silicon-photonics / CPO test (a ~$1B market on management's estimate; Advantest ships the V93000 + TRITON cell on a FormFactor prober)

### Test quality, yield, and operator know-how dynamics

ATE test "yield" is a bidirectional problem and both sides have meaningful $-impact at HBM-class assembly values:

1. A defect missed at wafer test can destroy the value of all the good dies assembled with it. Price that loss as the probability of escape times the unrecoverable cost at the stage of discovery; a complete accelerator includes compute, memory and packaging and its selling price should not be used as the cost of one HBM stack.
2. **False rejects.** If a 0.5% irreversible false-reject rate applied to 21m stacks, 105,000 stacks would be lost, worth ¥10.5bn at an illustrative ¥100,000 of unrecoverable cost each. That calculation requires a consistent unit of loss and must exclude devices recovered by cleaning, calibration or retest.

**Fleet age.** We have not verified the age distribution of installed HBM testers or exclusive use of one platform at the leading memory makers; compare the rate of false rejects, recovery on retest and equipment downtime by cell before assigning a cost advantage to the newer machines.

**OSAT and customer operator know-how is the bigger variable, and it compounds the IP moat**. Test program development, recipe tuning, parallel-test choreography, BIST configuration, and handler-tester synchronization require 6-18 months of customer engineering effort per new chip program. ASE (Taiwan), Amkor (Korea), SPIL, JCET, plus SK Hynix and Samsung in-house test engineering teams have built institutional expertise in V93000 EXA Scale methodology across thousands of chip programs since 2021: recipe libraries, parallel-test patterns, handler-integration tricks, BIST tuning conventions, calibration workflows. This is operator tribal knowledge that lives in engineering teams, not codified IP.

A switch between V93000 and UltraFLEX requires programme porting, correlation against known samples, retraining and confirmation that the probe and handling interface can sustain throughput. Some of this work can proceed in parallel. The evidence we would use to price the barrier is the interval between a successful evaluation and the first paid production lot on the rival platform, followed by its share on the next device, rather than a fixed number of months added to every qualification.

Hyperscalers who actively multi-source ASIC test (Google maintaining both V93000 and UltraFLEX qualifications across TPU generations per industry chatter) deliberately preserve OSAT know-how on both platforms as a procurement hedge, confirming the know-how moat is real, valuable, and recognized by the most sophisticated procurement teams in the customer base.

## Key Metrics

### 28 December 2026 close, trailing accounts to 30 September

Group figures combine [March 2026 accounts](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2025_FN.pdf) and [September interim less comparator](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2026_2Q.pdf). FY2026 ends March 2027; FY2027 ends March 2028.

| Metric | Value | Notes |
|---|---:|---|
| Stock Price | ¥27,210 | FMP [local close](https://finance.yahoo.com/quote/6857.T/history/), 28 December 2026 (6857.T) |
| Market Cap | ¥19.64tn | 721.953m shares outside treasury in September. [Subsequent purchases](https://www.advantest.com/ja/news/2026/njlhe80000000313-att/J_Info_20261201.pdf) of 4.7735m through November imply ¥18.89tn pro forma, ignoring other changes |
| EV/Revenue | 12.94× trailing / 10.05× guided | September share basis less [¥294.54bn net cash](https://www.advantest.com/document/en/investors/ir-library/report/IR_SecuritiesReport_85th_1H_en.pdf#page=17), after bonds and leases. Updating just the buyback reduces cash by ¥135.49bn against ¥125.73bn of equity at the current price |
| Revenue Growth | +44.7% YoY | ¥1,447.08bn trailing sales; [prior interim](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2025_2Q.pdf). Management guides March 2027 sales of ¥1,863bn |
| Gross Margin | 68.2% | ¥986.21bn trailing gross profit. Operating income ¥723.49bn, 50.0% margin |
| FCF Yield | 2.37% | ¥502.23bn operating cash less ¥36.16bn PP&E and ¥2.89bn intangibles, over equity using the September share count |
| Price / March 2027 EPS | 25.6× guided / 24.7× estimated | Management ¥1,027.08 vs [S&P Global](https://stockanalysis.com/quote/tyo/6857/forecast/) ¥1,067.72. Excluding only the ¥54.17bn H1 investment revaluation gain at 27% tax gives ~¥972 and 27.1× |
| Price / March 2028 EPS | 18.3× | Approximately ¥1,440 on 23 December estimates, not the same year as the company forecast |
| Services and Others | 8.0% of planned sales | [¥148.5bn includes more than support](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_slide.pdf#page=15); support alone ¥86bn or 4.6%. Neither is a measured HBM installed-base annuity |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (HBM test-time, SiPh, die-level probing are a real optionality feed); Gate 2 failed when graded in August 2026 at ¥36,870 / 45.5x FY2026e, where the conversion premium was already in the multiple; at ¥26,340, 25.6× the March 2027 guide, we still have to underwrite next year’s margin before putting a value on further adjacencies. [MC-7] product/functional org confirmed: Test System Business Group with V93000 Product Unit (Ralf Stoffels), Memory Test BU (Mitsuru Sakai), DH/ATS units as Executive Officer seats; 7,241 employees (Mar 31, 2026) past any matrix ceiling. [MC-2] May 22, 2025 policy sets Group CEO mix 1:1:4 base:bonus:stock; FY2025 Lefever ¥1,217M (~68% RS+PSU); bonus on net income, PSU on EPS + r-TSR vs Nikkei Semiconductor Index; no ROIC or product-volume metric; no open-market buys found; parent policy-held listed book is Micronics Japan ¥1.4B (probe-card stake), not a keiretsu pile. [MC-6] fighting mechanisms vs 1954-vintage entropy: Apr 1, 2024 Lefever (Advantest America 1998) succeeded Yoshida as Group CEO, Tsukui as President/COO; Japan-parent tenure 20.16 years / age 45.68; MP-1 first graduates May 2025 (application-not-recommendation, 20s promoted); Feb 2026 authority delegated to unit leaders. [MC-6]/[G-10] not beaten: Yoshida remains Chair and Nom/Comp member; the [Tokyo Seimitsu prober](https://www.advantest.com/en/news/2026/20261208_02.html) reached customer evaluation with sales planned for spring 2027, whilst the OpenLight programme remains unquantified, and the V93000 + FormFactor/TEL TRITON SiPh cell (foundry volume, Oct 2026), runs on a partner's prober. Swing: a shipped Seimitsu/OpenLight product or ROIC in PSU; until then grade on #2 qualification-gate and [G-7].

## Bull Case

If a customer screens chiplets before assembly and retains the full test programme after packaging, Advantest can sell an additional insertion without displacing the incumbent tester. For [[Theses/MRVL - Marvell Technology]] and other suppliers of custom silicon, the value of early screening rises with the cost of the good components that would otherwise be discarded alongside a defective one.

The previous FY2027 (March 2028) upside scenario of ¥2.6tn sales, 52% operating margin and approximately ¥1,370 EPS now offers little revenue upside to consensus. We would need either better earnings or a longer duration of high returns than the market allows; applying 30× to that EPS yields ¥41,100 (+56% against 28 December), but at 20× the same operating outcome gives only ¥27,400 (+4%).

**Sensitivity.** Every point of operating margin on ¥2.59tn of sales adds about ¥26 of earnings per share at 27% tax and 722m shares. The [1 December buyback notice](https://www.advantest.com/ja/news/2026/njlhe80000000313-att/J_Info_20261201.pdf) shows 4.7735m shares acquired for ¥135.49bn through November on a trade-date basis, 0.66% of September net shares, versus the board’s authority for up to 11m shares and ¥280bn through 24 March 2027.

## Bear Case

Of the [¥149bn increase in FY2026 sales guidance](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_slide.pdf#page=15), ¥131.5bn came from SoC testers and just ¥2bn from memory. [Management](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_QA.pdf) attributed part of first-half profitability to cheaper DRAM bought earlier and a write-down reversal. A flat year at ¥1.863tn of sales and [FY2025’s 44.2% margin](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2025_FN.pdf) gives ¥833 EPS on the same assumptions as above, or 31.6×, without losing a programme; in [FY2023](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2023_FN.pdf) a 13.2% decline in sales cut operating profit by 51.3%, including impairment.

At the 28 December price, a one-third decline in guided earnings would lift the multiple from 25.6× to 38.5×. The reduction in buying by a single major test house would matter most if it coincided with other customers drawing on the machines they had ordered ahead of demand.

AI capex digests in CY2027-2028 as hyperscalers conclude that aggregate ROIC on AI infrastructure sits below the cost of capital, and tester orders, which customers placed on 18-month forecasts in an allocation market, are among the first items pushed out: SemiAnalysis has already cut its 2030 accelerator capex forecast by 40% to $923B (mostly price, with logic wafer area down 15% and HBM bits down 12%), GPU rental prices lost upward momentum in late November, and TrendForce has DRAM contract prices declining from 1Q28. Advantest enters that with capacity doubled and doubling again, 'just-in-case' inventory, and a 52-56% operating margin that includes mix and one-off benefits, and its own history gives the operating leverage, since a 13% sales decline in FY2023 halved operating income. Teradyne converts dual-vendor sourcing into compute share and its FormFactor-aligned stack into an HBM final-test slot at Samsung, effective test demand per stack falls as more stacks are processed in parallel so the memory leg never arrives, services stay near 10% of sales, new equipment restrictions reach affected tester configurations and takes a slice of the ~19% China exposure with inventory write-downs, and the yen strengthens from the ¥160 H1 average through the ¥150 guidance rate. FY2027 sales fall ~20% from the FY2026 guide to ~¥1.5T (still a third above FY2025), operating margin retreats to ~42%, below FY2025's 44.2%, and operating income of ~¥630B gives EPS of ~¥640 [est.], nearly 40% under FY2026 guidance. At 20×, that gives ¥12,800, 51% below the 28 December price. The 25 November session, a 12.94% fall with the guide intact, showed how little operating news that path needs in order to start; the operating thesis can be partly right and the shares can still underperform by a wide margin.

## Catalysts

A ¥10,000 share price at 55–60× implies roughly ¥167–182 EPS, against [¥641.61 in the April forecast for March 2027](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2025_FN.pdf#page=2). The April convertible’s ¥36,000 conversion price and the subsequent repurchases did not rebase the common shares; [March and September each had 732m shares issued](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2026_2Q.pdf#page=2).

The [October guidance](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_slide.pdf#page=15) requires second-half sales of ¥762.1bn in SoC and ¥127.6bn in memory, or respective quarterly averages 7.9% and 19.5% above September. [Management](https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_QA.pdf) expects SoC to increase in both quarters and memory strength in the March quarter; a single quarter below the half-year average does not settle that test.

| Date | Event | Direction |
|------|-------|-----------|
| 2026-07-29 / 2026-10-28 (passed) | Q1 and Q2 FY2026 earnings (Advantest) | Resolved bullish: record quarters and two guide raises (sales ¥1,420B → ¥1,714B → ¥1,863B; OP ¥627.5B → ¥846B → ¥967B); upside from SoC, memory testers at midpoint, no HBM4 per-stack disclosure |
| 2026-10 / 2026-11 (passed) | BIS update cycle; SK Hynix Q3 results | Resolved neutral: no ATE-specific listing in sources held; no HBM4 test-time disclosure, so the first HIGH leg went untested; Samsung 12-Hi HBM4E reported through Nvidia qualification with no Teradyne final-test mention |
| 2026-12-07 to 08 | [6037](https://www.advantest.com/en/news/2026/20261207.html) and [HA1210](https://www.advantest.com/en/news/2026/20261208_02.html) | Initial burn-in deliveries; die-level prober evaluated and scheduled for spring sales |
| 2026-12-27 | [S.6088 passed Congress; President indicated he would not sign or block it](https://www.axios.com/2026/12/27/trump-chip-exports-china-bill) | Monitor implementing decisions and covered customers; no V93000-class action established |
| 2026-11-09 | [FormFactor private placement closed](https://www.sec.gov/Archives/edgar/data/1039399/000110465926126227/tm2629559d2_s3asr.htm) | Follow any named hybrid-bonding production qualification separately from ownership |
| 2027-01-27 | Advantest Q3 FY2026 earnings | Critical: quantified CY2027 tester market, date for 10,000 systems/yr, memory test trajectory; test date for the second HIGH leg |
| 2027-01 (late) | SK Hynix Q4 2026 and Teradyne Q4 2026 results | HBM4 test commentary; Teradyne memory test and compute dual-sourcing |
| 2027-03-24 | Repurchase window ends | Check cash spent and net shares outstanding against the 11m-share and ¥280bn limits; neither limit is an assurance of retirement |
| 2027-04 (indicative) | FY2026 results and first FY2027 guide | Compare achieved output with the next capacity target and ask for the proportion of incremental installations versus upgrades |
| 2027-05 | Mid-Term Plan 4 | Critical: 20,000-system step, visibility through 2028-2029, margin targets |
| 2027-H1 | Compare accepted 8-high and 12-high stacks, test seconds per stack and throughput per site | A change in stack count can raise demand for final test even if DRAM die volumes do not increase |
| 2027-Q4 | Teradyne qualification deadline and reported SoC capacity goal | Timing of 10,000 systems per year still needs management confirmation; no conversion from nameplate capacity to customer bookings |
| 2028-2029 | HBM5 hybrid-bonding re-qualification window | Critical: Teradyne's best opening in memory final test, after our Q4 2027 deadline |

- **Nvidia-funded test capacity doubling, 2026 → 2027 (added 2026-11-19):** Nvidia's supply-chain release recaps KYEC's commitment to double semiconductor test capacity from 2026 to 2027 and expand into the US, alongside SPIL's turnkey bump/interposer/assembly/test line (mid-2029). [KYEC’s 23 December budget](https://www.cna.com.tw/news/afe/202612230225.aspx) allows further HPC expansion on comparable equipment spending as construction falls, so we need the actual V93000 allocation to test the >900-unit HIGH leg ([[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]). SemiAnalysis's capex cut is mostly price, with wafer area −15% and HBM bits −12%, so unit-driven test demand is among the least-hit layers ([[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]).

## Risks

**Thesis risks** (the investment case is wrong):

1. **Effective test time and volume.** A move to more parallel testing or faster screening could offset the larger number of 8-high stacks per GB. Conversely, a shipment delay shifts the machine requirement even where test time is unchanged. We would compare actual customer volumes, retest rates and parallel sites at each step rather than infer them from probe-card shipments alone.

2. **Teradyne wins an HBM final-test qualification at Samsung or SK Hynix**: see Conviction Triggers for the explicit threshold. Hybrid bonding requires new test methodology (BIST IP for D2W interface verification) and is the most plausible entry point in 5+ years, but its deferral to HBM5 puts that window in 2028-2029, and in the meantime Teradyne is building position around the socket: Magnum 7H in volume at the largest HBM makers, Magnum E2, a record Memory test quarter and a $300M FormFactor stake that aligns the prober layer with it. Mitigation: track Teradyne's memory disclosures each quarter, Samsung's HBM share (the less-locked customer), and FORM–TER product announcements following the 9 November close.

3. **Services mix stays near 10%**: realised. The SEMICAP-annuity re-rating we underwrote required 22% rising to >30%; the reported segment is 9.7% of FY2025 sales and 8.9% of H1 FY2026, growing more slowly than hardware in FY2025 and at a lower margin. The live form of the risk is that 50%+ operating margins rest on hardware mix and allocation pricing with no annuity underneath them, so a flat year tests the margin directly. Mitigation: track Services and Others growth against the installed base, and segment margins by half.

4. **AI-logic test demand digests into a doubled capacity base**: the risk has widened from individual programs underperforming (Trainium failing commercially, Maia losing to Nvidia internally at Microsoft, MTIA cancelled) to the aggregate. Tester orders lag and amplify chip volumes, customers ordering on 18-month forecasts in allocation can push out as quickly as they pulled in, and Advantest is carrying strategic inventory and a 10,000-unit build plan into a period where the 2030 capex forecasts are being cut and the raised FY2026 guide has been named as first in line for revision if AI demand is double-counted. Mitigation: monitor inventory against sales, lead times, hyperscaler capex disclosures and OSAT test-floor plans (KYEC, ASE), where ASE has already put its 2027 priority on assembly and wafer probe over final test.

**Position risks** (the thesis is right but the stock underperforms):

5. **Valuation.** An 18.3× March 2028 estimate looks modest against the previous premium but already assumes sales 27% above the annualised second-half guide. If a customer’s early order increases installed idle capacity, a subsequent delay in replenishment could cut the earnings against which that multiple is measured.

6. Geography and invoicing currency are different exposures. [Management’s sensitivity](https://www.advantest.com/en/investors/financial-highlights/forecast/) is ¥5.8bn of full-year operating income per ¥1 weakening against the dollar and negative ¥0.4bn per ¥1 weakening against the euro. At the same sensitivity, a ¥10 appreciation against the dollar alone removes ¥58bn, about 6% of guided operating profit. The ¥150/US$ assumption applies to H2, against ¥155 for the full year.

7. **Geographic risk.** Separate new orders, continued support for existing machines and the customer’s decision to buy a local substitute. [Section 3](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm) requires equipment and facility assessments; none of those categories can be equated to all revenue shipped to China.

## Conviction Triggers

### Review at 29 December 2026

The ¥10,000 CLOSE test was already met at inception: [JPX’s 15 May close](https://www.jpx.co.jp/english/markets/statistics-equities/daily/vk0khi000001fvrl-att/stq_20260515.pdf#page=26) was ¥26,360, years after the [four-for-one split](https://www.advantest.com/en/news/2023/rki43h0000000we9-att/E_Info_20230519_02.pdf). At ¥1,440 of March 2028 estimated earnings the stated price would be 6.9×, whereas 55–60× would correspond to ¥79,200–86,400. Neither is proposed as a replacement; we would resolve whether price or the valuation rationale governs before acting. No qualifying SK hynix per-stack disclosure establishes HIGH; [27 January](https://www.advantest.com/en/investors/ir-calendar/) should test SoC sales against the ¥762.1bn second-half requirement and management’s 10,000-system timing, keeping capacity separate from bookings. The 22% LOW test specifies FY2027 Q1 or Q3, not the current period; neither local wafer orders nor a rival product announcement establishes the named HBM5 qualification.

### Registered conditions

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
- **Models applied** (2026-07-09 batch-2 pass, evidence-tested against July-2026 web research; 2026-08-20 Management & Culture backfill; 2026-12-03 refresh added #3): [[Generalist - Overview]] · [[Industry - Semiconductors]] (#2, #3, #13, #18, #19) · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- Generalist [G-13] · [SPIL’s NT$9.566bn of purchases](https://www.moneydj.com/kmdj/news/newsviewer.aspx?a=33582567-5e89-408c-a44c-9be52ba54772&c=MB00) identifies the supplier without revealing tester numbers, whilst [KYEC](https://www.cna.com.tw/news/afe/202612230225.aspx) expects similar equipment spend in 2027 despite lower construction costs; paid upgrades and utilisation would tell us more about pricing power than another increase in announced factory capacity. (29 December 2026)
	- Industry #18 · ~~longer HBM final test alone explains the upgrade~~ → Retired 2026-12-29: SoC accounted for ¥131.5bn of the ¥149bn increase in the annual sales plan. A customer disclosure of final-test time, cost and parallel sites is still missing.
	- *#2 qualification-gate: eroding at the periphery before the CLOSE window*: Teradyne Magnum 7H "ramping at the largest HBM manufacturers" (plural, KGSD-capable; the <5%-Teradyne framing is stale); Korean insurgents at SK Hynix (Digital Frontier wafer-inspection kit, Techwing cube-prober first order); SK Hynix built in-house HBM4 SiP/SLT test. None trips the CLOSE trigger literally (no HBM5 hybrid-bonding qual win), but the kill-trigger's Q4-2027 timing may be too late: the gate is being probed now.
	- *Services hypothesis*: [FY2025 consolidated sales](https://www.advantest.com/document/en/investors/ir-library/result/E_FR_FY2025_FN.pdf) included ¥109.2bn of Services and Others on ¥1,128.6bn, as distinct from the parent-only denominator. Demand for new interface boards can raise the segment without creating a comparable stream of support fees.
	- *SoC capacity*: more than 5,000 systems per year available, with earlier attainment of 10,000 planned and 20,000 under discussion; neither a new capacity target nor an evaluation unit measures a production order.
	- *Industry-Semis #19*: extended lead times can induce duplicate reservations. Test whether utilisation and paid upgrades grow as supply catches up.
	- *#3 capital cycle* (fired 2026-12-03 refresh; hypothesis): the supply response is now visible on the vendor's own side: SoC capacity >5,000/yr with 10,000 targeted earlier (end-CY2027 is a press estimate) and 20,000 discussed, 'just-in-case' strategic inventory, and management ranking under-capacity above write-down risk (12 Nov) while 18-month customer forecasts replace orders as the planning input. Reference class: FY2023, sales −13% and operating income −51%. Counter: EMS-carried fixed costs and long-lived platforms; test against inventory/sales and lead times.
	- Generalist [G-13] · the 2 December reference is historical. The close-price test was met before the note existed, whilst neither the March 2027 nor March 2028 earnings estimate puts the business at 55–60×.
	- Management & Culture [MC-1] · gates: Gate 1 pass (HBM/SiPh/die-level probing feed); Gate 2 fail at 45.5x FY2026e, conversion premium already priced.
	- Management & Culture [MC-2] · incentive duration: CEO 1:1:4 mix, FY2025 Lefever ¥1,217M (~68% stock); bonus = net income, PSU = EPS + r-TSR; no ROIC/product-volume; no open-market buys.
	- Management & Culture [MC-5] · merit vs tenure: MP-1 (May 2025) opened manager seats to 20s via application; Japan-parent tenure still 20.16 years / age 45.68; Gallup engaged 26%→32% (2021→2024).
	- Management & Culture [MC-6] · entropy fighting mechanism: 1954-vintage JP instrument co.; Lefever Apr-2024 succession + Feb-2026 unit-leader delegation vs Yoshida still Chair/NomComp; the HA1210 has reached evaluation, but revenue from that collaboration or OpenLight is not quantified.
	- Management & Culture [MC-7] · product/functional org: Test System Business Group with V93000 / Memory Test / DH / ATS product-unit EO seats; 7,241 headcount past matrix ceiling; form matches environment.
- **Disconfirming check:** a customer could improve screening with the [ACS Edge 4.0 platform](https://www.advantest.com/en/news/2026/20261207_02.html) and buy fewer additional systems if analysis during production eliminates unnecessary test cycles. Track licence revenue and paid instrument upgrades alongside throughput. The historical price mismatch is separate from this question of operating leverage and still requires owner review.

## Related Research

- [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]

- [[Research/2026-10-15 - 6857 - Stress Test]] — portfolio monthly stress (2026-10-15)
- [[Research/2026-11-15 - 6857 - Stress Test]] — portfolio monthly stress (2026-11-15): trigger legs mis-scaled against the 10,000 testers/yr target; HBM4 volume deferral unmodelled
- [[Research/2026-12-01 - Portfolio - Internal Contradictions - sleeve]] — 6857 flagged: services / HBM mechanism against the thesis's own refutation and mis-scaled triggers
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]: FY25 call corrections (management-stated ~66% SoC share; HBM4 test-time uncorroborated)
- [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]] — Samsung ahead of SK Hynix in 3Q26 HBM revenue (Bernstein): the less-locked HBM test customer gains weight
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
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: Advantest HA1210 prober tests individual dies before chiplet stacking [2 sources: Advantest, RTTNews]

## Log
### 2026-12-24
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ¥18.61T→¥19.60T (+5.3%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ¥19.32T→¥18.61T (-3.7%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ¥20.11T→¥19.32T (-3.9%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261210-013809).md]]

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
- Refreshed: body rebuilt on FY25 actuals (¥1,128.6B / EPS ¥515) and the 28 Oct FY26 guide (¥1,863B / OP ¥967B / EPS ¥1,027); realised driver is SoC test (66% share, >5,000 → 10,000 systems/yr by end-CY2027) while services (9.7%, not 22%) and the HBM4 test-time pillar (unreported; memory test 12% of sales) fail or stay unproven; Bull/Bear re-based (~¥41,000 / ~¥12,800 [est.]), Catalysts re-dated to 27 Jan 2027 and MTP4 — conviction unchanged (medium): right stock, wrong mechanism, cyclical risk now on a doubled capacity base.

### 2026-12-09
- Advantest October FY26 forecast: flagged the literal CLOSE-price breach and its conflicting valuation premise — conviction unchanged; see the revised case and catalyst assessment.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: HA1210 die-level prober supports chiplet test intensity — low signal, no trigger touched — conviction unchanged.

### 2026-12-29
- Regional re-underwrite: March 2028 sales consensus matches our old bull case — conviction unchanged, margin durability unresolved and ¥10,000 CLOSE already breached at inception.

### 2026-12-31
- Numbers refresh: 4 metrics updated (4 FMP), 0 material. Largest Δ: Revenue Growth +48.1% YoY→+44.7% YoY (-3.35pp). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261231-013433)]]
