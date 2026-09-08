---
date: 2026-09-07
tags: [research, synthesis, NAND, HDD, semiconductors, SNDK, 285A, '000660', MU]
status: active
sector: NAND Memory & Storage
source: https://www.sec.gov/Archives/edgar/data/2023554/000162828026057406/sndk-20260703.htm
source_type: synthesis
---
# NAND/HDD fab and retrofit reconciliation

## Thesis Delta

The earlier +20% NAND-wafer assumption requires 254,000 additional monthly array wafers on the model's estimated 1.27 million starting base, whereas the identifiable, numerically reported YMTC third-fab ramp and Dalian investment account for only 80,000–100,000 gross wafers/month before offsets; the remaining 154,000–174,000 must come from projects whose net throughput has not been disclosed, thus the original wafer forecast remains an assumption rather than a completed bottom-up sum. [est.; reported project inputs below]

The low-conversion alternative is also too restrictive to promote to a central forecast: manufacturers are funding replacement production, node transitions and more components per drive within existing footprints, so the absence of many new assembly factories does not imply that most wafer or HDD production stays at its starting storage intensity. This weakens the inference of a persistent industry-wide shortage in [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]] and [[Theses/000660 - SK Hynix]], without changing their conviction or the separate case for qualified enterprise products.

This record supports [[Macro & Technology/AI Generated Media and Storage]] and preserves both [[Research/2026-09-06 - NAND HDD and AI Media to 2030 - synthesis]] and [[Research/2026-09-07 - NAND HDD Conversion and Supply Demand - synthesis]] as historical scenarios; it also corrects the K2 opening interpretation and distinguishes the newer Dalian equipment report from the earlier design-capacity report.

## Summary

The public disclosures support a late-period NAND supply response and a material HDD technology transition, but they do not provide a complete industry census of net wafer additions, qualified head/media capacity, customer migration or yields; we should therefore retain the cohort equations, downgrade both earlier endpoints from 'forecast' to conditional cases, and keep undisclosed quantities visible rather than fill them with dollar-to-wafer or floor-area-to-drive conversions.

The operating distinction is between a new physical building and additional effective production: Kioxia/Sandisk can move existing wafer capacity into a new cleanroom, while an HDD manufacturer can expand head/media production merely to maintain drive units as each drive consumes more components and process time, so adding project announcements to a density multiplier can count the same production response twice. The model now records the named projects, the residual necessary to reach the earlier throughput assumptions, and separate demand/migration sensitivities instead of presenting one mechanically precise market-clearing outcome.

## Evidence

### Coverage and counting rules

The review covers material projects identified through 7 September 2026 for Samsung, SK hynix/Solidigm, Micron, Kioxia/Sandisk and YMTC, the three HDD manufacturers, and major head, disk, substrate, suspension, circuit and motor suppliers; smaller specialty-memory producers were checked for perimeter errors, but this is not a claim to know undisclosed investments, every equipment purchase, or a site-level operating census. The machine-readable ledger contains 29 project/programme/scope-check rows, not 29 additive factories. [est.; scope definition]

| Item | Treatment in the model |
|---|---|
| Gross array-wafer installation | Count only throughput not already represented in the opening calibration; separate announced nameplate from tool-equipped, utilised output |
| Replacement line or transferred equipment | Remove the displaced throughput before adding the replacement; its density benefit is conversion, not a second wafer addition |
| Bonded NAND | Count memory-array wafers separately from peripheral-CMOS wafers; two processed wafers do not necessarily produce two memory arrays |
| Larger HDD component supply | Divide good disks/heads/suspensions by content per drive and check the other bottlenecks before inferring finished units |
| New production technology | Apply density gains only to production actually migrated, net of yield and throughput loss; samples and leading products do not define the shipment average |
| Umbrella investment | Count physical production once across project phases, corporate capex, subsidies and JV partners; funding sources are not additional fabs |
| Undisclosed capacity | `null` in JSON and blank in CSV, not zero and not a fabricated estimate |

### NAND: announced additions, replacements and unallocated capacity

| Supplier / ledger IDs | Disclosed physical project and timing | Capacity information | Reconciliation treatment |
|---|---|---|---|
| Micron, N01–02 | New Singapore NAND fab, initial wafer output H2 2028; existing next-node volume planned H2 2027 | $24bn over ten years; eventual 700,000 sq ft cleanroom; no net WPM [IR] | Existing-node migration precedes the new fab; part of the cleanroom supports transitions. Separate HBM packaging is excluded. [Fab release](https://micron.gcs-web.com/news-releases/news-release-details/micron-breaks-ground-advanced-wafer-fabrication-facility), [June prepared remarks](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q3/Q3-FY26-Prepared-Remarks.pdf) |
| SK hynix, N03 | Cheongju M17: first cleanroom December 2028, operations H1 2029 | ₩19.1tn initial construction/infrastructure within the ₩80tn M17 plan; broader ₩100tn Cheongju programme includes ₩20tn of other/packaging investment; no WPM [IR] | Do not sum these overlapping budgets or include P&T7 packaging as NAND wafers; the 680,000 m² figure is total floor area, not a throughput disclosure. [August approval](https://news.skhynix.com/en/fab-facility-investment-2026/), [July programme](https://news.skhynix.com/en/fact-07/) |
| SK hynix/Solidigm, N04 | Dalian phase 2, tools during H2 2026 and initial production H1 2027 reported | August 24 report: 30,000 WPM initial equipment investment; August 11 report: 50,000 WPM eventual phase capacity, against approximately 100,000 existing [1×: each originating report] | Treat 30,000 and 50,000 as alternative phase descriptions, not 80,000 additional wafers; exact ramp, net output and equipment access remain unresolved. [ZDNet Korea](https://zdnet.co.kr/view/?no=20260824150803), [earlier report via Tom's Hardware](https://www.tomshardware.com/pc-components/ssds/sk-hynix-to-expand-production-capacity-in-china-as-it-mulls-solidigm-ipo-report-claims-second-phase-of-fab-could-boost-local-production-by-50-percent) |
| Kioxia/Sandisk, N06 | Kitakami K2 opened September 2025; meaningful output H1 2026; BiCS10 production began July 2026 | No net wafer addition disclosed [IR] | July was a node-production milestone, not a new opening; some output is already in the starting year, and replacement throughput cannot be added again. [Opening](https://www.kioxia.com/en-jp/about/news/2025/20250930-1.html), [BiCS10 start](https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html) |
| Kioxia/Sandisk, N07–09 | Kitakami K3 operations targeted FY2029; continuing Yokkaichi/Kitakami buildout and conversions | Joint investment over $31bn/¥5tn through 2032, conditional on government support; no K3 WPM [IR] | One shared production system, not separate Kioxia and Sandisk factories; later investment and nameplate cannot all be treated as full-year 2030 output. [K3](https://www.kioxia.com/en-jp/about/news/2026/20260827-2.html), [joint programme](https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-27-kioxia-and-sandisk-to-invest-over-31-billion-in-japan-extending-leadership-in-memory-industry) |
| Samsung, N10 | Pyeongtaek P5 memory production announced for 2028; P4 and further shells have product-allocation uncertainty | No verified NAND-specific net WPM [company statement via Reuters] | Unallocated memory capacity is optional NAND supply, not committed NAND output; exclude DRAM/HBM allocations and avoid counting renamed shells twice. [Samsung statement reported by Reuters](https://finance.yahoo.com/news/samsung-electronics-add-chip-production-085256389.html) |
| Samsung, N11–13 | Xi'an X2 V9 conversion reported from H1 2026; further tool investment H2 2027; Hwaseong Line 12 NAND-to-DRAM conversion reported | Xi'an affected throughput approximately 40,000–50,000 WPM; comparable retirement WPM not verified [1×: ZDNet; 1×: The Elec] | Xi'an is conversion, not net expansion, and overlaps the starting year; do not subtract an old planar-NAND line from a 3D-array-equivalent base without checking whether it was already excluded. [Xi'an](https://zdnet.co.kr/view/?no=20260824150803), [Line 12](https://www.thelec.net/news/articleView.html?idxno=5592) |
| YMTC, N14 | Third fab reported to start late 2026, reach 50,000 WPM during 2027, eventually 100,000 | Existing two fabs approximately 200,000 WPM [1×: Reuters source reporting] | Existing production is in the base; the ramp and mature figures are alternatives, not additive phases. [Reuters report](https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690) |
| YMTC, N15 | Two further planned fabs, no firm start dates | Eventual 100,000 WPM each [1×: Reuters source reporting] | 'Three new fabs' includes N14; ultimate extra capacity is 300,000, not 400,000 WPM. Timing, NAND/DRAM allocation and good-bit execution prevent treating it as firm 2030 supply. Same Reuters report. |
| Specialty tail, N16 | Winbond and Macronix mixed-product facilities | No verified incremental bulk-3D-NAND WPM by 2030 in this review | NOR, specialty DRAM and low-density NAND are not interchangeable with the bulk NAND wafer denominator. [Winbond annual report](https://www.winbond.com.tw/export/sites/winbond/about-winbond/investor/financial-information/annual-report/report/2024-Winbond-Annual-Report_Final_EN.pdf), [Macronix facilities](https://www.macronix.com/en-us/about/Pages/company-overview.aspx) |

Sandisk's filing explicitly describes K1, Y7 and K2 as principally providing cleanroom for transitioning existing wafer capacity, which supplies the missing mechanism in the earlier conversation: a production base can undergo broad technological replacement even when little equipment is retrofitted in its original room, thus a count of physical retrofits cannot determine the share of annual output receiving better storage intensity. [10-K] [Note 10](https://www.sec.gov/Archives/edgar/data/2023554/000162828026057406/sndk-20260703.htm)

The existing [[Research/2026-08-12 - 000660 SNDK - SK hynix Solidigm Dalian NAND Expansion - news]] remains the earlier design-capacity report, while [[Research/2026-08-30 - 285A SNDK - 31B Japan NAND Kitakami Fab3 FY2029 - news]] remains the investment announcement; neither should propagate as a measured net addition without the qualifications above. YMTC's reported IPO financing is another funding source, not an independent fab, and an official prospectus sufficient to establish a new net-throughput number was not verified in this review.

### Reconcile the +20% wafer target rather than hide the residual

`Net 2030 array throughput = starting throughput + genuinely additional equipped throughput − displaced/retired throughput − capacity diverted to other products ± utilisation and process-throughput effects`.

The model's estimated starting capacity is 1.27 million array wafers/month, not an audited supplier census; exact +20% requires 254,000 net additional monthly wafers and a 1.524 million endpoint, while the original compounded path used a slightly different +20.3% assumption, a distinction too small to resolve the much larger undisclosed project residual. [est.; inherited calibration]

| Reported project phase counted, not a dated global forecast [est.] | YMTC additions | Dalian phase 2 | Gross subtotal | Share of opening base | Residual to +254,000 net WPM |
|---|---:|---:|---:|---:|---:|
| Third-fab 2027 ramp milestone | 50,000 | 30,000–50,000 | 80,000–100,000 | 6.3–7.9% | +154,000–174,000 |
| Third fab at eventual design | 100,000 | 30,000–50,000 | 130,000–150,000 | 10.2–11.8% | +104,000–124,000 |
| All three planned new YMTC fabs at eventual design | 300,000 | 30,000–50,000 | 330,000–350,000 | 26.0–27.6% | −96,000 to −76,000 |

These are alternative gross-capacity bridges, not hard supply floors: a portion can overlap the opening-year calibration, arrive after the forecast horizon, replace other capacity or remain unequipped, while Singapore, M17, K3 and Samsung's actual NAND allocations sit in the unquantified remainder. In the first row, unquantified net additions after all offsets must provide the positive residual; in the last row, offsets or deferrals are required even before adding the unquantified projects, otherwise the retained +20% assumption is too low.

### Retrofit density: count good bits, not generation names

| Disclosure | What changes in the model |
|---|---|
| Micron's G9 ramp and next-node volume in H2 2027 [IR] | Migration is not confined to the new Singapore fab; the forecast still needs the share of starting wafers affected, not merely the next-node date. [Prepared remarks](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q3/Q3-FY26-Prepared-Remarks.pdf) |
| SK hynix 321-layer mass production announced in 2024, with 59% productivity improvement over the 238-layer platform [IR] | Some benefit predates the forecast base; 'productivity' is not enough to separate die density, yield and wafer throughput. [Production release](https://news.skhynix.com/en/sk-hynix-starts-mass-production-of-world-first-321-high-nand/) |
| BiCS9 reuses the BiCS8 array; BiCS10 QLC density approximately +60% versus BiCS8 [IR] | A new generation label can change CMOS rather than add array layers; avoid a second TLC-to-QLC uplift on a QLC-to-QLC comparison. [Sandisk Investor Day](https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026) |
| Samsung V10 exceeds 400 layers and raises bit density approximately 58% versus V9 [IR] | Apply the improvement to qualified migrated output only; a product disclosure cannot establish a global 2030 layer count. [Samsung technology release](https://news.samsungsemiconductor.com/global/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/) |

### HDD: finished-drive factories and the component bottlenecks

| Supplier / ledger IDs | Addition or conversion disclosed | Timing and quantified scope | What is and is not incremental |
|---|---|---|---|
| Seagate, H01–02 | Existing head/media network conversions; Springtown head/photonics development | £115m Springtown programme over five years from 2025; no finished-drive unit addition disclosed [IR] | Later physical extension belongs to the same programme; head development and production tools support density but cannot be counted as new assembly units. [Investment](https://www.seagate.com/stories/articles/seagate-and-invest-northern-ireland-strengthen-collaboration-to-spur-data-storage-innovation-and-boost-economy-pr/), [FY2026 facilities/capex filing](https://www.sec.gov/Archives/edgar/data/1137789/000113778926000159/stx-20260703.htm) |
| Western Digital, H03–04 | Expansion at existing Thailand operations; head/media capacity and automation | THB23.5bn investment confirmed in 2024; FY2026 capex $418m, higher FY2027 spending expected [government; 10-K] | Some investment is already in the starting year; annual capex and the Thai project overlap, while net finished units remain undisclosed. [Government confirmation](https://www.mfa.go.th/en/content/western-digital-2024-en), [FY2026 filing](https://www.sec.gov/Archives/edgar/data/106040/000162828026057139/wdc-20260703.htm) |
| Toshiba, H05–06 | Philippines expansion and second China production base; MAMR/platter upgrades | Historical nearline capacity target approximately 2× FY2020–FY2025; current 40 TB/12-platter target for 2027 [IR] | Do not repeat the historical doubling over 2026–30; current density roadmap is not a disclosed unit-capacity increase. [Historical capacity plan](https://www.global.toshiba/content/dam/toshiba/ww/ir/corporate/pr/pdf/tpr20220208_4e.pdf), [2026 outlook](https://www.toshiba-storage.com/wp/wp-content/uploads/2026/03/TOSHIBA_Article-Storage-Trends-2026.pdf) |
| Resonac, H07 | New Singapore disk-media lines, using existing space and relocated Taiwan equipment | 160m → 210m disks/year, +31%; lines sequentially from 2027 [IR; percentage derived] | Do not count relocated equipment at both sites; increased disk production can be absorbed by more platters per drive. [Company release, syndicated unaltered](https://uk.marketscreener.com/news/resonac-expanding-hard-disk-media-production-capacity-in-response-to-growing-storage-demand-towar-ce7f5bd8dd8af220) |
| HOYA, H08 | Equipment fill in Laos; new Vietnam glass-substrate fab | ¥50bn first phase; Vietnam operations FY2028; eventual concept 1.5× one existing Vietnam plant, initial phase less than half [transcript] | The multiple is not global HOYA growth; glass substitution for aluminium can consume capacity without increasing HDD units. [FY2025 Q4 transcript, pp.10/19](https://www.hoya.com/wp-content/uploads/2026/05/FY25-Q4-Transcript_E.pdf) |
| TDK, H09 | Head wafer-start ramp; HAMR-head and suspension investment | Investment/ramp disclosed, numerical increment not disclosed [IR] | Head wafers are neither NAND wafers nor finished drives; count bottleneck relief rather than add units. [FY2027 Q1 Q&A](https://www.tdk.com/en/ir/ir_events/conference/2027/1q_qa.html) |
| NHK Spring, H10 | New Wellgrow Thailand inspection building frees existing suspension-production space | ¥15bn building within ¥35bn total programme; December 2027 completion; site capacity expandable up to 1.6× [IR] | Not ¥50bn of separate projects and not 60% more global drives; implementation is phased. [July 16 release](https://www.nhkspg.co.jp/hubfs/nhkspg.co.jp/pdf/news/management_business/2026/20260716.pdf) |
| JX Advanced Metals, H11 | Isohara magnetic sputtering-target capacity | Phased start H2 FY2026; quantity undisclosed [IR] | An upstream materials addition, not an independent HDD production line. [June release](https://www.jx-nmm.com/english/newsrelease/fy2026/20260611_02.html) |
| Nitto Denko, H12 | CISFLEX circuit expansion/automation | Reported ¥28bn through FY2028 and capacity +40% versus FY2025 [1×: Nikkei via MoneyDJ] | Primary project schedule not verified; older ¥43bn reporting has a different/unresolved perimeter, so budgets are not summed. [August report](https://www.moneydj.com/kmdj/news/newsviewer.aspx?a=c288e13a-ff81-4fd2-a694-5013f5fce10a) |
| Nidec / MinebeaMitsumi, H13 | Existing HDD motor networks checked | No quantified new HDD-specific capacity addition verified | Unrelated motor-factory projects are excluded; absence of an identified disclosure does not establish zero investment. [Nidec network](https://www.nidec.com/en/corporate/network/factory/), [Minebea HDD production](https://minebeamitsumi.com/english/product/rotary/1181998_6224.html) |

Seagate's July call provides a direct operating reconciliation: heads and disks per box grew approximately 15–20% while drive units stayed flat, and new products take longer through equipment; HAMR was approximately 40% of nearline exabytes at the FY2026 exit, with management saying the previously announced 70% FY2027 goal remained on track, which challenges both 'no new factories means no bit growth' and the assumption that component expansion translates directly into drive units. [transcript] [Company-hosted call, pp.4/12–13](https://s24.q4cdn.com/101481333/files/doc_financials/2026/q4/STX-US-CORRECTED-TRANSCRIPT-Seagate-Technology-Holdings-PlcSTXUS-Q4-2026-Earnings-Call-28-ET-PM-27-07-2026-2026-07-27-0.pdf)

`Effective HDD units = min(assembly capacity, good heads / heads per drive, good disks / disks per drive, qualified test-hours / test-hours per drive, other component limits)`.

For illustration, Resonac's 160m disks at ten platters per drive represent 16m drive-equivalents, while 210m at twelve platters represent 17.5m, giving only 9.4% more drive-equivalents despite 31.3% more disks; this is not a finished-drive forecast because customer allocation, yields and the other component constraints are unknown, but it quantifies how component growth and restrained unit growth can coexist. [est.]

HAMR exabyte share also needs conversion to units: `unit share = (HAMR EB share / HAMR TB) / [(HAMR EB share / HAMR TB) + (other EB share / other TB)]`; at an illustrative 40 TB HAMR average and 20–28 TB for other drives, 70% HAMR exabytes corresponds to approximately 54–62% of units, not 70%, and neither measure is the global share of starting throughput converted after 2026. [est.]

### What the disclosures change in the endpoint model

We retain the starting 1,200 EB of NAND and 2,050 EB of total HDD, with 90m nearline drives averaging 21.1 TB plus legacy HDD, solely to isolate the production-response assumptions; net +20% NAND wafers and +8.2% nearline units remain unverified inputs, and the conversion sensitivities below are not assigned probabilities or inferred mechanically from project counts. [est.]

`NAND2030 = 1,200 × [1 + 0.20d + r(d−1)]`, where `d = 1.6–2.0` good-bit density relative to the opening average and `r` is the converted share of starting throughput.

`HDD2030 = 90(1−r) × 21.111 + [90r + (97.419−90)] × Tnew + 98.415`, with `Tnew = 40–50 TB` and declining legacy output. All equation inputs are `[est.]`; the separate source model retains exact, unrounded starting values.

| Conversion of opening annual throughput [est.] | NAND supply, ZB/year | NAND growth | Total HDD supply, ZB/year | Total HDD growth |
|---|---:|---:|---:|---:|
| Requested 5–10% constrained case | 1.620–1.800 | +35–50% | 2.380–2.629 | +16–28% |
| 25% sensitivity | 1.764–1.980 | +47–65% | 2.720–3.019 | +33–47% |
| 50% sensitivity | 1.944–2.280 | +62–90% | 3.145–3.669 | +53–79% |
| 75% sensitivity | 2.124–2.580 | +77–115% | 3.570–4.319 | +74–111% |

These outputs are full-year-average 2030 production, not a forecast of the installed storage stock or December nameplate; the additional HDD sensitivity in the model holds nearline units completely flat, under which 50% conversion still gives 2.848–3.298 ZB of total HDD, +39–61%, demonstrating that a large bit response does not require any net new assembly units. [est.]

### Demand comparison without mechanically preserving an aggressive base

The old 19% NAND and 20% HDD CAGRs are retained as strong-demand tests, not relabelled as verified consensus; an alternative uses half of opening NAND demand growing 20% and half 5%, and nearline HDD growing 15% with legacy falling 10%, which produces approximately 13.2% and 13.7% aggregate demand CAGRs respectively. [est.] These are illustrative segment weights and rates, not newly measured market shares, and the alternative does not receive a second standalone AI-media overlay because its embedded allowance has not been independently recalibrated.

| At 50% conversion, not a proposed base forecast [est.] | NAND | HDD |
|---|---:|---:|
| Annual 2030 supply | 1.944–2.280 ZB | 3.145–3.669 ZB |
| Segmented moderation demand | 2.066 ZB | 3.422 ZB |
| Supply / moderation demand − 1 | −5.9% to +10.3% | −8.1% to +7.2% |
| Original strong demand | 2.520 ZB | 4.251 ZB |
| Supply / strong demand − 1 | −22.9% to −9.5% | −26.0% to −13.7% |

At the higher assumed cohort intensities, meeting moderated demand requires approximately 32% NAND conversion and 40% HDD conversion, versus 70% and 72% for the original strong-demand paths; at the lower intensities those moderation thresholds rise to 67% and 66%, so both realised density and adoption matter, and a central AI-media overlay cannot by itself resolve uncertainty that already changes the sign of the market balance. [est.]

### Reproducibility

- [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/reconciliation-model.py]] contains the source URLs, counting rules and calculation inputs; it verifies the frozen original JSON hash and refuses to overwrite existing outputs, so corrections require another version rather than rewriting the source record.
- [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/project-ledger.csv]] and [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/wafer-bridge.csv]] expose the named projects and the unfilled throughput residual; blank net-capacity cells mean undisclosed, not zero.
- [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/model-results.json]], [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/supply-sensitivities.csv]], [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/2030-balance.csv]] and [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/conversion-requirements.csv]] retain the unrounded outputs and inverse conversion requirements, with the original model bundles unchanged.

## Contradiction Check

| Claim under review | Evidence against it | Current judgement |
|---|---|---|
| +20% NAND wafers is a reconciled project forecast | Major projects disclose timing/budgets but no net WPM; reported China phases span a wide range | Plausible parameter, unverified net total; do not silently equate the residual with zero or invent its allocation |
| Only 5–10% conversion is a more accurate base | Replacement cleanrooms and existing-node ramps; HDD migration targets and observed component-intensity growth | Useful constrained stress, insufficient evidence for central status |
| Original +84% NAND and +94% HDD intensity gains are established | Neither had a supplier-weighted migration/yield schedule | Original broad-conversion benchmarks remain possible, not proven |
| Every disclosed component addition is an HDD unit addition | More disks/heads per drive and longer process times | Convert through the bottleneck equation; avoid summing serial stages |
| The industry must remain short to 2030 | Moderated demand and broader migration can clear in the model | Scarcity must be demonstrated by qualified output and realised purchases, not inferred from one extreme assumption pair |

The strongest evidence against a broad-conversion supply response is Micron's warning that node-driven bit growth is slowing and cleanroom constraints persist, together with Seagate's longer tool cycles and customer qualification limits; these observations can prevent a nominal density roadmap from becoming good annual output, so the disclosure audit should not be inverted into an equally unsupported abundance forecast. [IR; transcript] The decisive missing measurements are net equipped array WPM after replacements, good bits per starting cohort, and shipment-weighted HDD TB/drive alongside qualified component throughput.

[[Mental Models/Industry - Semiconductors]] #19 changes the observation from capex to operating throughput, #4 tests whether competing suppliers must migrate to sustain cost competitiveness, and #3 keeps late-cycle additions in the downside case for producer margins; [[Mental Models/Generalist - Overview]] [G-10] runs against both extreme forecasts, while [[Mental Models/Lens - Automation & AI Readiness]] preserves the distinction between useful persistent state and raw retained bytes. These are hypotheses to test; the earlier value-layer qualification argument remains unchanged, and no thesis trigger, status or portfolio allocation is altered.
