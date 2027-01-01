---
publish: true
date: 2026-04-19
tags: [thesis, semiconductors, TSM, foundry, Taiwan, AI-infrastructure]
status: active
conviction: high
sector: Semiconductor Foundries
ticker: TSM
source: https://pr.tsmc.com/english/news/3264
key_metrics_last_refreshed: 2026-12-31
quartr_id: 3677
---

# TSM — Taiwan Semiconductor Manufacturing Company

## Summary

At $348.03 per ADR we require roughly $121bn of net income in 2028 to earn 10% a year before dividends on an 18× exit multiple, which at a 45% net margin would take almost $270bn of sales against the $176bn implied by the midpoint of [Q4 guidance](https://pr.tsmc.com/english/news/3346). We still have the greatest confidence in TSMC earning its return on manufacturing the logic die, since changing the interconnect between finished dies is considerably easier than transferring a working design and its yield history to a rival fab. Our concern is that [[Theses/MRVL - Marvell Technology]] and the other designers can secure a second packaging supplier whilst continuing to use TSMC’s wafers, at precisely the time TSMC is [ordering equipment for a $22.6bn Texas fab](https://pr.tsmc.com/english/news/3364); the additional capital is committed earlier than the customer has to decide who earns the next packaging dollar.

## Key Non-consensus Insights

### 1. The customer can move the package first

[Microsoft and Intel](https://news.microsoft.com/source/2026/11/18/microsoft-and-intel-deepen-collaboration-to-deliver-differentiated-azure-infrastructure/) have committed to embedded silicon bridges (EMIB) for Azure’s own silicon, whilst [Nvidia](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Expands-Commitments-With-Supply-Chain-Partners-to-Support-AI-Infrastructure-Buildout/) confirmed Rubin volume shipments using TSMC wafers and CoWoS packaging in the same announcement in which it expanded packaging capacity with Amkor and SPIL. The designer can thus obtain a competing bid on the assembly of a new generation without funding a second set of leading-edge masks. We would expect to see the effect first in what the designer pays to reserve a package slot, long before it appeared in TSMC’s foundry share. [[Research/2026-08-19 - TSM AVGO - TSPA Taiwan AI Five Tigers - news]]

### 2. Earlier equipment orders transfer some of the risk to TSMC

The October discussion of an alternative US site has become a [2nm plan in Brazos County](https://pr.tsmc.com/english/news/3364), with land purchases initiated and orders already placed for customised tools and long-lead components. This is a TSMC-operated facility; we have no basis for treating it as a customer-financed Terafab, adding $22.6bn to a single year of capex, or cutting the Taiwan risk discount automatically. A second domestic source of wafers protects a customer only once the same design, packaging and qualified components can be delivered there. [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]] · [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]

### 3. More base dies per gigabyte need not increase leading-edge content

[SK hynix](https://news.skhynix.com/en/mass-production-hbm4e/) chose a 12nm base die for its first production 8-high HBM4E, and did not identify the foundry. A design using 50% more of these 32GB stacks to equal the capacity of 48GB stacks needs 50% more base dies, but does not require a single additional 3nm base die. We should model the value of logic per base die, the foundry award and stacks per system independently, including whether a custom design requires a different process. The same discipline applies to a purported exclusive A16 launch: early design work is not a volume commitment through 2028.

### 4. More integration can raise revenue and dilute the return

[TSMC’s roadmap](https://pr.tsmc.com/english/news/3302) moves from 5.5-reticle CoWoS in production towards 14 reticles in 2028 and integrates the COUPE optical engine on the substrate. If the area required per package rises faster than the price, packaging revenue per system can rise as the return per fully utilised line falls. We would track qualified packages shipped per unit of interposer area and the cost of a failed assembly including the dies already attached. The old estimate of 130,000 wafer equivalents a month at $100,000 each would yield $156bn a year at full use, ten times the stated $15bn ambition; neither unit nor price is sufficiently defined to capitalise that estimate as an annuity. [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]

### 5. The incremental margin sets a harder test than market share

Between Q2 and Q3 [net sales](https://investor.tsmc.com/english/encrypt/files/encrypt_file/qr/phase4_reports/2026-10/f53a64fd40fc0b453f94e077e5aba8cad506f27b/3Q26%20ManagementReport.pdf) increased NT$223.86bn, but operating profit increased about NT$110bn, roughly 49 cents on the incremental dollar against a 60.3% starting margin. HPC supplied NT$183.58bn, 82.0% of the sales increase on the reported amounts below. Management attributed much of the dilution to N2; if the margin on the next tranche stays low as N2 matures, passing through start-up costs will have proved more difficult than the growth in sales suggests. [[Research/2026-10-16 - TSM AMAT LRCX KLAC NVDA 000660 - Vocus TSMC Q3 Broker Views Capex Band and 2028 EPS Dispersion - deep-dive]]

## Outstanding Questions

1. How much of the 2027 packaging reservation is customer-funded and non-refundable? Compare advances, reserved area, actual delivery and pricing on a second order after a customer obtains a working alternative. CoWoS-L capacity and accepted large packages are different denominators.

2. Which new site earns its cost of capital before subsidies, and what does a customer pay to secure delivery from that specific site? Compare Arizona, Texas and the second Japanese plant separately, including ramp depreciation, time to qualification, duplicated engineers and any prepayment.

3. Will a major external design move its logic to Intel or just its assembly? Require production volume, repeat orders and a reduction in comparable TSMC allocation. The original 18A rule is ambiguous on design announcements made before the thesis was written.

4. How much of the rise in reported wafer revenue per shipment is a migration from N5 to N3 or N2, and how much is higher pricing on an unchanged design? A gross margin recovery at mature utilisation would carry more weight than a reported node premium.

5. How much customer concentration is measurable? The 68% HPC revenue share combines merchant accelerators, CPUs and competing custom programmes. A change of market share between two designs fabricated by TSMC can help wafer utilisation while hurting a specific supplier of memory or interconnect.

6. Can an allocated GPU wafer fail to become a delivered rack? [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]] identifies working capital at Foxconn, Quanta, Wistron and Wiwynn. Compare the timing of transfer of ownership, consignment, receivables and bank commitments with deployment at the end customer before treating competing design reservations as additive.

7. Does an evaluation of Samsung 2nm by a high-volume mobile customer convert into repeat production? The relevant evidence is a production allocation on the next flagship at a matched performance and power specification, beyond a second source of engineering samples. [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]

## Business Model & Product Description

A customer designing an accelerator chooses a set of transistors, memory interfaces, libraries and design rules before it orders production wafers. Moving the same design to a rival process requires new physical design, masks and validation, whereas changing the interposer can preserve much of the investment in the die. For a wafer contract we calculate revenue from wafers billed at the contracted price and add separately billed assembly and services. Yield determines good dies per wafer and thus the customer’s effective cost; multiplying the wafer invoice by yield again would assume a different contract.

### Revenue segmentation

[Quarter to September 2026](https://investor.tsmc.com/english/encrypt/files/encrypt_file/qr/phase4_reports/2026-10/f53a64fd40fc0b453f94e077e5aba8cad506f27b/3Q26%20ManagementReport.pdf#page=2). The three cuts overlap. Packaging is not a process node and geography describes the customer’s headquarters, not manufacturing location.

| Basis | Q3 mix | What changed |
|---|---|---|
| Wafer revenue | N2 8%, N3 33%, N5 28%, N7 10%, older 21% | N2 rose from 3% to 8% and ≤7nm from 77% to 79%; other advanced processes lost three points of mix in aggregate, not necessarily sales |
| Consolidated platforms | HPC 68%, smartphone 21%, IoT 4%, automotive 4%, digital consumer 1%, other 2% | HPC up 22% sequentially, smartphones up 10%; neither is a customer share |
| Customer headquarters | North America 79%, other Asia Pacific 10%, China 5%, Japan 3%, EMEA 3% | North America up one point; this does not measure the share of wafers that could ship from US facilities |

[Q2](https://investor.tsmc.com/sites/ir/financial-report/2026/TSMC%202026Q2%20Consolidated%20Financial%20Statements_E_0.pdf#page=32) and [Q3](https://investor.tsmc.com/sites/ir/financial-report/2026/TSMC%202026Q3%20Consolidated%20Financial%20Statements_E_0_0.pdf#page=32) allow a second calculation that is obscured by the node percentages. Wafer sales rose NT$146.06bn, of which N2 contributed NT$71.20bn (48.7%). Dividing wafer sales alone by [12-inch-equivalent shipments](https://investor.tsmc.com/english/encrypt/files/encrypt_file/qr/phase4_reports/2026-10/f53a64fd40fc0b453f94e077e5aba8cad506f27b/3Q26%20ManagementReport.pdf) gives NT$247,626 and NT$272,513 per equivalent wafer. The 10.1% increase still includes currency and node mix; using group sales would additionally credit the wafer with the growth in other activities.

| NT$bn unless indicated | Q2 2026 | Q3 2026 | Share of sequential group growth |
|---|---:|---:|---:|
| Wafer revenue | 1,073.71 | 1,219.77 | 65.2% |
| Other product revenue, not a CoWoS disclosure | 196.67 | 274.47 | 34.8% |
| Equivalent wafer shipments, millions | 4.336 | 4.476 | Volume up 3.2% |
| HPC, separate platform view | 830.37 | 1,013.95 | 82.0%, overlaps both product rows |

### Key products

| Step | Product and competing alternative | Underwriting implication |
|---|---|---|
| Logic | [N2 uses nanosheets; N2P improves performance and power; A16 adds backside power delivery through Super Power Rail](https://investor.tsmc.com/static/annualReports/2025/english/index.html) | A design with dense routing may pay for backside power. A lower-cost N2-family process remains an alternative within TSMC itself |
| Next processes | [A14 volume planned for 2028, A13 shrink and A12 with backside power for 2029](https://pr.tsmc.com/english/news/3302) | The ordering of the names does not imply all existing customers need to migrate together |
| Integration | CoWoS-S uses a silicon interposer, CoWoS-L local silicon interconnects and redistribution wiring. SoIC bonds dies vertically; InFO provides fan-out packaging | Smaller bridge approaches can challenge the assembly work while the most expensive logic stays on a TSMC node |
| Optical | COUPE places electronic and photonic functions close to the switch or accelerator | Track optical engine yield and customer acceptance before attributing the entire optical module bill to the foundry |

## Industry Context

### Competitive landscape

[TrendForce’s Q3 estimate](https://www.trendforce.com/presscenter/news/20261210-13349.html) puts TSMC at 74% of foundry revenue, Samsung at 5.4%, SMIC at 5.1% and UMC at 3.7%. This is an all-node sales measure; TSMC’s own 79% of wafer revenue at 7nm and below is a mix figure, and neither establishes a 92% share within those nodes. Samsung’s own HBM4 business helped its foundry through 4nm base dies even without displacing a merchant accelerator from TSMC, illustrating why the relevant competitor differs by component.

### Pricing power trajectory

At [the October call](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf) management attributed about two points of 2026 gross margin dilution to overseas production and expects three to four points later in the expansion. Relative to a base which already includes two points the incremental cost is one to two points, before offsetting yield gains, currency and repricing. The initial N2 ramp is a separate source of dilution; adding all four points to the reported decline would overstate the cost of geographical expansion.

### Value chain position

```
Logic design → qualified process → tested compute dies ─┐
DRAM dies + base die → accepted HBM stacks ────────────┼→ package assembly → final test → rack
Substrate, interposer or local bridges ─────────────────┘
```

The [24 December report of a first Broadcom reliability pass](https://www.thelec.net/news/articleView.html?idxno=16764) describes Samsung Electro-Mechanics supplying the glass substrate and TSMC assembling and testing the finished package. A change in core material can thus hurt [[Theses/3110 - Nitto Boseki]] whilst preserving TSMC’s role and leaving the build-up film supplied by [[Theses/2802 - Ajinomoto]] contestable. The report names neither a production programme nor the film supplier. The same separation of process steps matters for [[Theses/000660 - SK Hynix]]: a bonding tool sits inside manufacturing rather than downstream of an already assembled GPU. [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]

### Market share & pricing power shifts

The most informative alternative is a customer combining competing technologies. [Reporting on MediaTek’s patent](https://www.trendforce.com/news/2026/12/07/news-mediatek-patent-combines-tsmc-cowos-l-intel-emib-google-reportedly-eyes-emib-like-tech-for-2028-29/) is evidence of design exploration. Displacement would require a credible second quote, an accepted volume package and lower realised economics on the business TSMC retains. A buyer gaining bargaining power on a small allocation can affect the terms of the much larger remaining order. Stacking DRAM directly on the compute die is a further opportunity for TSMC: it already sells SoIC stacking of custom DRAM and SRAM on AI chips and supplies SK hynix with HBM base dies, while SK hynix is reportedly installing equipment to validate a 2027 sHBM prototype [web: theinference.org] [1×: TrendForce via theinference.org]. SK hynix's 2027 tool orders should show whether it builds an internal bonding line; a split arrangement is also possible, and no customer or volume has been disclosed ([[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]]).

## Key Metrics

### 28 December closes and the Q4 revenue test

| Metric | Value | Notes |
|---|---:|---|
| Stock Price | US$348.03 / NT$2,120 | FMP [TSM ADR](https://finance.yahoo.com/quote/TSM/history/) and [2330.TW](https://finance.yahoo.com/quote/2330.TW/history/). Five local shares at NT$33.06/US$ imply US$320.63, an 8.5% ADR premium at separate closes, not an executable spread |
| Market Cap | US$1.805tn ADR equivalent / NT$54.97tn local | [25.931bn Q3 weighted average common shares](https://investor.tsmc.com/sites/ir/financial-report/2026/TSMC%202026Q3%20Consolidated%20Financial%20Statements_E_0_0.pdf) as a proxy, 5.186bn ADR equivalents. Do not sum the listings |
| EV/Revenue | 11.46× ADR / 10.51× local | Each equity value less [NT$2.985tn September net cash](https://investor.tsmc.com/english/encrypt/files/encrypt_file/qr/phase4_reports/2026-10/f53a64fd40fc0b453f94e077e5aba8cad506f27b/3Q26%20ManagementReport.pdf#page=5) in the same currency, over NT$4.945tn trailing September sales |
| Revenue Growth | +41.2% YoY in USD / +50.9% in TWD | [Q3](https://pr.tsmc.com/english/news/3346) US$46.72bn, NT$1,494.24bn. [November](https://investor.tsmc.com/english/monthly-revenue/2026) +63.5% YoY in TWD, −4.3% sequentially |
| Gross Margin | 65.8% | Operating margin 58.7%, net margin 51.1%, EPS NT$29.43 / US$4.60 per ADR. Q4 guide 65–67% gross, 56.5–58.5% operating |
| FCF Yield | 2.48% ADR / 2.69% local | [Company quarterly operating cash less capex](https://investor.tsmc.com/english/encrypt/files/encrypt_file/qr/phase4_reports/2026-10/f53a64fd40fc0b453f94e077e5aba8cad506f27b/3Q26%20ManagementReport.pdf#page=6): NT$368.60bn + 348.21bn + 287.36bn + 476.56bn = NT$1.481tn. Q3 investing receipts including US tax credits are outside this definition |
| Guide to spend | US$19.36–23.36bn implied Q4 | [US$60–64bn budget](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf) less US$40.64bn through Q3; annual spending can shift between quarters |
| Price / annualised September EPS | 18.9× | Last quarter repeated, no allowance for the joint effect of company tax rate, exchange rate, price resets or depreciation |

[FY25 sales of US$122.42bn](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-01/00fe50f72b38d74e6b9b066398f020f337cd4e9d/4Q25%20Management%20Report.pdf), [Q1 US$35.90bn](https://pr.tsmc.com/english/news/3297) and [Q2/Q3 US$40.20bn/46.72bn](https://investor.tsmc.com/english/encrypt/files/encrypt_file/qr/phase4_reports/2026-10/f53a64fd40fc0b453f94e077e5aba8cad506f27b/3Q26%20ManagementReport.pdf) imply Q4 must exceed approximately US$48.57bn for full-year growth above 40%. Guidance of US$52.3–54.3bn would yield 43.0–44.7%. The [October and November figures](https://investor.tsmc.com/english/monthly-revenue/2026) total NT$1,148.797bn. Translating the quarter at a single rate illustrates why the 8 January print cannot by itself settle the USD test.

| Assumed NT$ per US$ | December sales to clear 40% FY USD growth | December sales matching Q4 low / midpoint / high |
|---|---:|---:|
| 31.8, company planning rate | >NT$396bn approx. | NT$514bn / 546bn / 578bn |
| 32.7, indicative quarter to date | >NT$439bn approx. | NT$561bn / 594bn / 627bn |
| 33.0, sensitivity | >NT$454bn approx. | NT$577bn / 610bn / 643bn |

The middle row rounds the mean of 63 FMP weekday USD/TWD closes from 1 October through 28 December. The company’s actual translation may differ. At that rate December could be flat with November and just reach the bottom of guidance, or miss the range materially and still clear the annual trigger.

### What has to happen by December 2028

At a 10% required annual price return excluding dividends, an 18× terminal earnings multiple means US$348.03 × 1.10² ÷ 18 = US$23.40 per ADR, US$121.3bn group earnings at constant shares. We need US$243bn of sales at 50% net margins or US$270bn at 45%. The latter requires roughly 24% annual growth from US$176.1bn at the FY26 guide midpoint. The same exercise on the local line at constant FX needs about US$21.55 of ADR-equivalent earnings.

| Our 2028 illustrations, not forecasts | Sales | Net margin | EPS per ADR | Exit P/E | End value |
|---|---:|---:|---:|---:|---:|
| Lost packaging premium and weaker loading | US$205bn | 41.5% | $16.40 | 15× | $246 |
| High utilisation after dilution | US$250bn | 48.5% | $23.38 | 18× | $421 |
| Price recovery and incremental integration | US$275bn | 50.0% | $26.51 | 20× | $530 |

At US$250bn of sales, each point of net margin is US$2.5bn or US$0.48 per ADR; at 18× that is US$8.68 of equity value. A two-turn contraction to 16× removes US$46.76 even if earnings arrive in full. The original $16–17 bull EPS now sits inside the downside range.

## Management and culture

Hypothesis: Weak fit on [[Lens - Management and Culture]]: Gate 1 passes (N2/A16 + CoWoS/SoIC/COUPE + multi-continent fabs are a high-frequency optionality feed); At the current price a second production region must earn a comparable return, with no reason to pay a further premium for announced capacity. [MC-7] 90,557 employees YE2025 (76,478 YE2023) are a Japanese-industrial functional machine (Fab Ops, R&D Platform, Advanced Packaging Ops (Jun He VP since 2020) and Packaging R&D (K.C. Hsu)), superb at a known process, slow outside foundry. [MC-2] C.C. Wei (Chairman+CEO June 2024, professional, 0.03%) 2025 pay NT$2,422.7M / US$77.2M vs NT$946.4M in 2024 (+156% vs NI +46%); mix is annual profit-share plus a 2025 LTI (TSR-vs-peers + financials + ESG), no ROIC metric; directors+execs 0.23% ex-NDF (NDF 6.38%). Employee pool: statutory ≥1% of profits, 2025 performance + profit-share NT$103.1B each (board 10 Feb 2026). [MC-3] Arizona: July 2023 Mark Liu slipped N4 HVM 2024→2025 on skilled-labor shortage; US-facing chairman Rick Cassidy left July 2025 with no successor; 1 Oct 2025 Hsinchu-rotated VP Ray Chuang became Arizona CEO under SVP Fab Ops I; site P&L sits in the Taiwan ops stack. [MC-4] 27 May 2026 Wei townhall after a quarterly-bonus trim toward ESG; pledged >30% FY26 profit-share growth, did not reverse the trim. [MC-6]/[G-10] 90k entropy is the base rate; fighting mechanism is process + profit-share, not founder control. [MC-8] not applied. The unresolved question under [[Lens - Value Layer Monopoly]] is whether the overseas organisation can clear yield excursions locally, without waiting for a decision from Hsinchu. We would compare repeat customer qualifications and time to recover from a defective lot before assigning a benefit to the additional scale.

## Bull Case

[The larger-package roadmap](https://pr.tsmc.com/english/news/3302) creates the opportunity to sell photonics, stacking and test on the same compute design for which TSMC already makes the logic. If the extra work improves gross profit per occupied line faster than a larger package consumes area, and new fabs qualify in time to serve an additional customer rather than a transfer from Taiwan, US$275bn of 2028 sales at a 50% net margin gives US$26.51 per ADR, US$530 at 20× or 52% above the 28 December price before dividends. The worked assumption is that price and productivity absorb the additional overseas cost, not that it disappears. TSMC could earn the integration margin on memory-on-logic packages through SoIC without manufacturing DRAM, which reconciles this opportunity with its earlier statement that it remains a logic foundry; the commercial timing is around 2030 [1×: TrendForce via theinference.org] ([[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]]).

The older evidence to test against these requirements includes the reported high yield on 5.5-reticle packages and November reports of price notices. A working 5.5-reticle process establishes neither 14-reticle yield nor the amount of an increase a customer ultimately pays. [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]] · [[Research/2026-08-12 - TSM AMAT LRCX KLAC - TSMC Board US29.4B Capex Sony JV - news]] · [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] IDC expects TSMC's 3nm capacity to remain overloaded through 2028 on Nvidia Rubin and Google TPU demand, with another high-single-digit increase in foundry prices and pure-play foundry revenue up 27% to $303B in 2027 [web: eetasia.com]; it also expects TSMC to account for about 75% of combined 2027 CoWoS and CoWoS-like capacity [web: eetasia.com] [est.]. Optical DSPs show the same booking pressure: TrendForce reports customers waiting more than a year for advanced DSPs, with some orders possibly delayed to the end of 2028 [1×: TrendForce via benzinga.com] ([[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]). TSMC's three additional advanced factories planned by mid-2028 will not add supply before its 14 January 2027 guidance.

## Bear Case

The customer can reserve a second package route, qualify less expensive memory and defer a rack without cancelling the original logic tape-out. If the [Texas equipment orders](https://pr.tsmc.com/english/news/3364) arrive as customers slow deployment, depreciation and engineering expenses start before there are enough accepted wafers over which to spread them. A 41.5% net margin on US$205bn of sales still earns US$85bn, but at 15× the ADR is worth US$246, 29% below the close. This case assumes a common demand shock across several programmes, not just share moving between two designs made by TSMC. [[AI Bubble Risk and Semiconductor Valuations]]

Management already expects three to four percentage points of overseas gross margin dilution later in the build. We need additional under-utilisation, weaker package pricing or a change in the share of each design made by TSMC to justify the full downside case. The October broker estimates provide a useful spread of opinions, not authority for an earnings floor. [[Research/2026-10-16 - TSM AMAT LRCX KLAC NVDA 000660 - Vocus TSMC Q3 Broker Views Capex Band and 2028 EPS Dispersion - deep-dive]] IDC forecasts OSAT CoWoS-like capacity doubling in 2027 and Google's next-generation TPU bringing Intel EMIB-T into commercial production [web: eetasia.com], though IDC does not show customers leaving TSMC logic. Separately, the fall in late-December GPU rental rates, attributed partly to expanded CoWoS supply reaching the market with a lag [1×: ilyadushin.substack.com, citing Ornn], is an early warning for downstream demand rather than evidence of cancellations.

## Catalysts

| Window | What resolves | What remains unproved |
|---|---|---|
| [8 January 2027](https://investor.tsmc.com/english/financial-calendar) | December TWD revenue against the exchange-rate table above | Full-year USD growth and product mix |
| [14 January 2027](https://investor.tsmc.com/english/financial-calendar) | Reported FY26 USD growth, Q4 margin, 2027 capex and the proportion for packaging | Spending alone cannot establish incremental returns; compare depreciation and customer funding with shipment guidance |
| H1 2027 and Q3 2027 | [Tainan N3 and Arizona’s second fab](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/eba4fac72873bf546b669bd2b5d973df5c93215d/TSMC%203Q26%20Transcript.pdf), respectively, on management’s schedule | A first wafer or installed tool does not establish volume yield or an Arizona N2 date |
| 2027–28 | First repeat production orders using alternative bridges, larger packages or glass cores; second Tainan N3 facility and second Japanese fab planned for 2028 | Whether TSMC retained both logic and integration, the area consumed per finished package and realised margins |

The [April 2024 Arizona plan](https://pr.tsmc.com/system/files/newspdf/attachment/a958e2086bacfd8039de42d95da6055f175d18a6/240408%20AZ%20%28E%29_final_wmna.pdf#page=2) placed 2nm alongside 3nm in Fab 2. The [current site plan](https://www.tsmc.com/static/abouttsmcaz/index.htm) specifies N3 in Fab 2 and N2/A16 in Fab 3 with volume by the end of the decade. A faster Fab 2 schedule is therefore weak evidence for the timing of N2. The reassignment warrants review against Q3 2028, though ‘by the end of the decade’ does not establish a start after that quarter.

### Prior decisions and subsequent evidence

- The [17 December announcement](https://pr.tsmc.com/english/news/3364) supersedes the earlier inference that Texas was only a negotiating alternative to Arizona. Compare the announced capital programme with the original incentive application; no customer volume or separate Terafab agreement is inferred. [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] · [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]]
- Q2 and Q3 earnings set the thresholds, whilst the competing customer budgets and the factory schedules test whether the revenue arrives in the order assumed. [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]] · [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]] · [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]]

## Risks

### Thesis risks (the investment case is wrong)

1. The customer whose accelerator loses share can cancel a reservation before the winner is able to reuse the same package capacity. Several designers pursuing the same end customer can therefore inflate demand even if aggregate inference volumes are growing. [[AI Bubble Risk and Semiconductor Valuations]]

2. A large buyer has reason to finance a packaging substitute even if it never moves most of its award, because the alternative can change terms on subsequent orders. Customer headquarter shares cannot be substituted for a named-customer concentration test.

3. A customer taking a second-generation flagship design to another leading-edge process would affect both price and the number of wafers over which TSMC can amortise the next node. External design announcements precede that evidence by years and can fail before volume.

4. The cost of duplicating an overseas production line persists after qualification if it runs at lower utilisation, lacks the downstream package or has fewer customers sharing the local engineering and supplier base.

### Position risks (thesis is right but stock drops)

5. Taiwan disruption can impair packaging, materials and the supply of trained engineers even where the logic design has a US production alternative. There is no contractual guarantee of uninterrupted supply in the capital expenditure plan.

6. At constant earnings a compression from 18× to 16× costs 11.1% of terminal value. Loss of the ADR premium alone implies about 7.9% downside to the US line at the observed common price and exchange rate, before any operating change.

7. A stronger Taiwan dollar can reduce local margins on US dollar invoices whilst improving the translation of residual local cash. Separate the operating exposure from the exchange rate embedded in the ADR comparison.

8. The [enrolled US export control bill](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm), existing licensing practices and any subsequent implementing rules affect different orders. Require a customer-specific delay and evidence on how rapidly the slot was reallocated before counting all affected wafer starts as lost revenue.

9. **HBM supply constraint bottleneck**: SK Hynix/Samsung HBM shortage caps CoWoS utilization below TSMC's own packaging capacity. Linked to [[Research/2026-04-10 - Hybrid Bonding and BESI Revenue Impact.md]]. Epoch AI estimates Nvidia's HBM will consume about 5% of global EUV output by Q2 2027 versus about 3.6% for Nvidia's logic wafers [1×: tomshardware.com] [est.]. TSMC, SK hynix and Samsung all depend on ASML, which expects to miss customer demand in 2027 and 2028, so HBM and leading-edge logic draw on the same constrained supply of scanners ([[Research/2026-12-29 - 000660 - Nvidia HBM to Take More EUV Capacity Than Logic by Q2 2027 - news]]).

10. **ODM working-capital / Taiwan bank-group concentration**: even with CoWoS reserved and HBM allocated, Foxconn–Quanta–Wistron–Wiwynn may be unable to finance the box if they own the GPU inventory. TSPA: a fifth financing tranche sits below the factory SPV; group-level bank caps (not a single-name limit) are the choke [1×: TSPA]. Challenges treating an order booked / CoWoS reserved as a delivered rack. Linked to [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]].
- **Equity exposure to its customers' customers (added 2026-11-11):** The 10 Nov board approved up to US$500M each for Anthropic common shares at the IPO price, OpenAI preferred stock, and a new strategic-investment company (up to US$1.5B total) [1×: convergedigest.com]. Small against one quarter's NT$763.06B net income, so this is a governance signal, not a P&L risk. The test is whether it stays capped or recurs as demand support, which would import the circular-financing discount already applied to Nvidia ([[Research/2026-11-11 - TSM AMAT LRCX KLAC NVDA 000660 - TSMC Board 40.9B Capex Appropriations Anthropic OpenAI Investments - news]]).
- **Packaging alternatives keep accumulating while TSMC adds captive capacity (added 2026-11-17):** Kuo says TPU v9 onward uses Intel EMIB-T [1×: Kuo, unconfirmed], re-touching the LOW leg 'named production-scale CoWoS-alternative win' without confirming production scale. Offsets: TSMC signed a seven-year deal (to 2033) for its 41%-owned Xintec to run the CoWoS on-substrate step inside the Central Taiwan Science Park fab (volume 2029, NT$15B of Xintec convertibles funding tools); ASE raised 2026 capex a third time to $11.5B; TSMC is working with AUO on glass substrates for CoPoS; the stock fell 5.74% on 16 Nov on Nvidia contagion ([[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]). Damnang hears Google plans to coordinate directly with TSMC after 2030 ([[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]).
- **Remote-access rule and the double-booked foundry (added 2026-11-18):** the BIS IFR narrows the paths foundries and packagers can use for designers in restricted countries (TSMC slipped in Asia on 17 Nov) and Altman says several new chip companies are booking capacity at the same foundry, each assuming it wins most of OpenAI/Anthropic's orders. That is a direct caution for 2027–2028 capacity planning: some booked N3/N2/CoWoS demand may be the same end demand counted several times. See [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]].
- **Nvidia is funding a CoWoS-class second source at SPIL (added 2026-11-19):** a new multiyear SPIL agreement 'supported by multibillion-dollar funding from NVIDIA' adds turnkey bumping, interposer wafer fabrication, assembly and test lines by mid-2029. That process list is a CoWoS-class flow outside TSMC [est.: inference, the release does not say 'CoWoS'] ([[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]). It touches the LOW leg 'named production-scale CoWoS-alternative win' without firing it (no volume, no product named). Offsetting signal of pricing power: TSMC reportedly sets per-customer credit limits and requires prepay above them, mainly for ASIC customers [1×: Commercial Times, no TSMC confirmation], pushing working-capital risk onto designers ([[Research/2026-11-19 - TSM NVDA NBIS 2454 - TSMC Reportedly Setting Credit Limits for AI Customers - news]]).
- **A public second packaging route for a hyperscaler (added 2026-11-20):** Microsoft is the first company to announce Intel EMIB packaging for its first-party Azure silicon, and Intel says it has signed a first (unnamed) 18A-P wafer customer [1×: Semi Doped] ([[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]). Two LOW legs are touched but not fired: the CoWoS-alternative leg needs a named production-scale win (no volume disclosed), and the Intel leg needs 2+ major external 18A customers (one unnamed 18A-P signing reported; the 2024 18A plans are a different test). The authors frame EMIB as relief while CoWoS stays stretched. That is a pricing-power question at the packaging layer, not a threat to the wafer franchise.
- **China ≤16nm now presumed controlled (added 2026-11-20):** after the BIS rule effective 19 Nov, TSMC is halting affected Chinese orders at 16nm and below unless licensed and limiting them to 28/40nm without HBM or advanced packaging. Self-verification and third-party packaging/test certification no longer clear designs, the smartphone exemption is gone, and KYC now covers parents, major shareholders, intermediaries and shipping routes [2 sources: Reuters, FT via TradingView] ([[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]]). Affected revenue is not sized. The FT's source expects smartphone licences, so handset orders (Xiaomi, Oppo, Vivo) are a timing risk, while Chinese AI-design business is lost for good. Not an AI-demand item; no trigger touched.
- **Eligibility-based allocation and reallocation lag (added 2026-11-21):** the FT reports TSMC and Samsung have told Chinese clients some shipments will wait for licences, and even Xiaomi/Oppo/Vivo phone chips are caught (licences expected) [1×: FT via Semi Doped] ([[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]). SEMIVISION frames the curb as control moving from chip specs to eligibility to use the manufacturing ecosystem: freed ≥16nm capacity is likely absorbed by NVIDIA, AMD, smartphone and HPC demand, and balance-sheet-rich, compliance-ready buyers become preferred, which fits the credit-limit report; but capacity is not fungible across qualifications and libraries, so absorption takes time ([[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]). Framing layer on the 20 Nov Reuters note, not independent confirmation; Chinese revenue at stake is not quantified. Unconfirmed chatter that Google found Intel EMIB-T yields short of target for next TPUs and asked TSMC for help again [1×: MoneyDJ / Newsquawk; unconfirmed] touches the LOW leg 'named production-scale CoWoS-alternative win (Google TPU on EMIB-T)' in the opposite direction; flag only.
- **Export control moves from the chip to the customer relationship (added 2026-11-22):** the 19 Nov BIS rule text requires a licence for any data centre giving >12M aggregate TPP to D:5/Macau-headquartered firms, adds licence requirements for Indonesia, Malaysia, Singapore, Thailand and Brazil unless the buyer is US-HQ and the exporter files monthly reports, and stops D:1/D:4/D:5 designers clearing the foundry presumption through fabricator or OSAT attestation; 21 Dec savings clause, 90-day window [1×: Federal Register via casrai]. The historical assessment assumed limited direct impact (China HQ ~6.8% of H1 revenue) but turns it into an ongoing KYC cost (parents, shareholders, packagers, routes) and licence-timing risk on Xiaomi/Oppo/Vivo phone volume; BIS's ~100 additional licences a year looks low for the SKUs now covered. Watch whether Chinese designers move to SMIC or defer the design. No LOW leg touched; watch the mid-Jan Q4 print for licence commentary ([[Research/2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news]]).
- **Unlicensed Chinese wafer-start freeze (added 2026-12-09):** after the 19 Nov rule removed the licence-free route for Chinese 4/5nm car chips, TSMC paused some Chinese automotive projects and could freeze wafer starts for unlicensed orders from Q1 2027; a small revenue line, with the cost concentrated in design-service partners (Progate −48.6% y/y in November). [1×: LatePost via CnEVPost; Commercial Times, via [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]]

## Conviction Triggers

### Review at 29 December 2026

| Rule retained below | Evidence and decision |
|---|---|
| April HIGH | The historical ‘exhausted’ label overstates what was proved. A quarterly margin is not a full-year result; [the published A16 roadmap](https://investor.tsmc.com/static/annualReports/2025/english/index.html) does not establish an exclusive Feynman commitment through 2028. Retain the historical record without relying on all three ticks |
| July HIGH reaffirmation | One of three observed, 66.4% Q3 gross margin. The full-year growth hurdle is below the Q4 guidance range but unreported, and the first 2027 capex guide remains outstanding. Texas project cost is not annual guidance |
| LOW, Intel | [Microsoft](https://download.intel.com/newsroom/archive/2025/en-us-2024-02-21-intel-launches-worlds-first-systems-foundry-designed-for-the-ai-era.pdf) and [AWS](https://press.aboutamazon.com/aws/2024/9/intel-and-aws-expand-strategic-collaboration-helping-advance-u-s-based-chip-manufacturing) each announced 18A design plans in 2024, before the rule was written. If ‘lands’ means announcements the condition was already true at inception. Intel’s [November report of one signed but unnamed 18A-P customer](https://www.datacenterdynamics.com/en/news/intel-secures-first-external-customer-for-18a-p-process-node/) concerns a derivative and may overlap an earlier programme. Neither two distinct production awards nor two commercial ramps have been substantiated. Seek a definition before treating an announcement as a new breach |
| LOW, package and margins | [Microsoft’s EMIB commitment](https://news.microsoft.com/source/2026/11/18/microsoft-and-intel-deepen-collaboration-to-deliver-differentiated-azure-infrastructure/) names a customer but provides no specific chip at demonstrated production scale. Nvidia’s SPIL expansion does not show a lost CoWoS allocation. The cited [Nova Lake 18A-P confirmation](https://www.tomshardware.com/pc-components/cpus/intel-confirms-nova-lake-will-use-advanced-18a-p-node-more-details-at-ces-company-says-its-taking-panther-lake-capacity-offline-to-build-more-granite-rapids-data-center-cpus) does not quantify cancelled TSMC orders. Neither of the two reported gross margins is below 63%; the Arizona N2 and 2027 HPC conditions remain open |
| CLOSE | No evidence of two qualifying sub-52% quarters or the specified geopolitical event. The disclosed platform and geographic data leave the combined Apple and Nvidia share unscored |

Using the [first-half](https://investor.tsmc.com/sites/ir/financial-report/2026/TSMC%202026Q2%20Consolidated%20Financial%20Statements_E_0.pdf#page=32) and [September](https://investor.tsmc.com/sites/ir/financial-report/2026/TSMC%202026Q3%20Consolidated%20Financial%20Statements_E_0_0.pdf#page=32) platform amounts, quarterly HPC sales below NT$764.22bn, NT$913.41bn and NT$1,115.35bn in Q1, Q2 and Q3 2027 respectively would imply growth below 10% in reported currency, subject to rounding and any reclassification. The original rule does not specify currency. Recalculate at the reported exchange rates as a cross-check if growth falls close to 10%.

The reason recorded on 22 May for raising conviction to high was portfolio alignment. That premise ceased to apply when we sold TSMC in [[Portfolio Snapshot/25-08-2026]]. On fresh underwriting we would take the ADR back to medium for review: repeat leading-edge awards support the business, but sustaining the assumed return after overseas investment and retaining the packaging premium are separate questions. The decision remains open; the earlier scoring below is preserved as history.

### Original framework (2026-04-19) — HIGH block EXHAUSTED by the Q2'26 print; retained for audit

→ **HIGH if**: *(all three legs fired: GM 67.7% Q2'26 ✓ · capex $60-64B ✓ · Feynman sole A16 customer ✓)*
- 2026 full-year gross margin reports >60% AND
- Q2 or Q3 2026 capex guide is raised to $45B+ AND
- NVDA Feynman confirmed exclusively on A16 with volume commit through 2028
- Rationale: confirms pricing power expanding (Insight #5), scale commitment locked (Insight #3), monopoly durability through 2028

### Re-armed 2026-07-24 (post-Q2'26 print — [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]])

→ **HIGH-reaffirm if**:
- FY2026 closes at >40% USD revenue growth AND
- Q3 2026 GM lands ≥66% (upper guide half: N2 dilution absorbed by pricing) AND
- First 2027 capex guide (Jan 2027) ≥$70B
- Rationale: monopoly rents absorbing dilution + demand outrunning the buildout, the durability-beyond-2028 leg strengthening
- *Scoreboard 2026-10-16 (flag only, no conviction change)*: Q3 GM leg **observed** (66.4%); FY26 >40% leg **on track** (~44% guided, closes with the Jan print); 2027 capex ≥$70B leg **pending** (no number given) → HIGH-reaffirm **not fired**. LOW legs: GM <63% not touched (Q4 guide 65–67%); CoWoS-alternative win touched in the *opposite* direction (5x-reticle CoWoS sole-source claim; TSMC offers to back up EMIB-T customers); Arizona N2 delay not touched. [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]]

→ **LOW if**:
- Any 2027 quarter HPC revenue growth <10% YoY (AI capex cycle topping) OR
- GM <63% for 2 consecutive quarters while announced price hikes continue (dilution structurally worse than guided; pricing failing to absorb) OR
- Arizona N2 ramp delayed past Q3 2028 OR Intel 18A lands 2+ major external customers (carried over, unfired) OR
- A named production-scale CoWoS-alternative win (e.g., Google TPU v9 volume on Intel EMIB-T) OR confirmed Nova Lake-scale N2 order pull-back to Intel 18A
- Rationale: invalidates monopoly rent extension OR breaks the "no second" thesis at the wafer or packaging layer

→ **CLOSE if** (unchanged from original):
- Taiwan blockade/invasion or equivalent catastrophic geopolitical event OR
- NVDA+AAPL combined revenue concentration exceeds 50% (systemic risk unmanageable) OR
- Gross margin falls below 52% for 2 consecutive quarters with Arizona mix still <20% (structural cost increase, not transition)

## Mental Models

<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-3 pass, evidence-tested against July-2026 web research; updated 2026-07-24 Q2'26-print pass; 2026-08-20 MC-lens backfill): [[Generalist - Overview]] (expectations, [G-13]) · [[Industry - Semiconductors]] (#1, #2, #6, #15, #16, #18) · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- Industry #2 and #8 · separate qualifications, 29 December 2026: a rated glass core could leave the foundry’s package work intact, whereas a second assembly route could change economics without a lost logic wafer. Compare the next customer’s qualified package allocation with the wafer award for that same design.
	- Generalist [G-13] · retained earnings power, 29 December 2026: the difference between a 45% and 50% sustainable net margin changes the 2028 sales hurdle by US$27bn at 18×. Test the margin on newly loaded lines after adjusting for FX and subsidies.
	- Earlier assessments below, including historical pricing and market-share assumptions, record the evidence available when written.
	- ~~HIGH trigger FIRED on all three legs, and is now a dead letter~~ → Retired 2026-12-29: original exclusive volume commitment not verified; see §Conviction Triggers. Earlier reading: FY26 GM >60% (Q1 actual **66.2%**, Q2 guide 65.5–67.5%); capex $45B+ (guided **$52–56B**, landing at high end); NVDA Feynman confirmed sole A16 customer (2028 volume commit undisclosed; A16 itself slipped to 2027). Conviction was raised to high on 2026-05-22 portfolio alignment, not on the trigger: **re-arm the framework with new thresholds**, the old ones are all exhausted.
	- *VLM/#2 monopoly rents*: CONFIRMED expanding: price hikes 3–10% across nodes covering ~74% of wafer revenue, four consecutive annual increases signaled; N2 $30K/wafer (+10–20%), sold out; N3 the binding AI constraint (~86% AI share of output 2027E). The market has paid for it: spot ($452) **exceeds the thesis bull target ($380–420)**; NTM ~26–27x vs the thesis's 22x anchor, so the predicted monopoly re-rate substantially happened, compressing forward asymmetry. (Watchlist NTM "0.9" = data artifact: NTD/USD mismatch; `/numbers TSM`.)
	- *Bear legs REFUTED*: Arizona margin drag: Arizona's Q1 profit exceeded its full FY25 profit, Kumamoto first profit; HPC deceleration: +40.6% Q1, May sales +30%; Intel 18A threat: 1 tentative customer (MSFT Maia 2), and Intel deepening its own TSMC dependence (Nova Lake >90% N2). *2026-07-24: Intel leg downgraded refuted→CONTESTED. TrendForce reports up to 90% of Nova Lake compute tiles may move to 18A (direct reversal of the >90%-N2 read); reported 18A yield ~85% + NVDA/OpenAI orders (weak sourcing, unconfirmed); EMIB-T absorbing CoWoS overflow. Reversal-watch, not verdict.*
	- *#15/#16 silicon shield*: UPGRADED: Jan 15 US-Taiwan framework ($250B Taiwan-into-US, 2.5x tariff-free import ratio, Section 232 relief) was the basis for the earlier geopolitical argument. Geopolitics: grinding escalation (blockade-rehearsal drills, July supply-chain exercises), elevated, not acute; CLOSE trigger unfired.
	- *New watch items the thesis lacks*: **CoWoS supply-demand gap 20%→10% by end-2026**, the first dated milestone toward the overbuild/utilization-cliff bear (2027 is the test year); CoPoS glass panel (volume 2H28, -30% cost) positioned to replace CoWoS at the largest packages, a pricing-curve lever under the CoWoS-annuity insight; NVDA is now customer #1 (~22%, Apple ~18%): concentration rotated from consumer-cyclical to AI-capex-cyclical, as the earlier concentration question anticipated.
	- *Semis #1 · bottleneck relocated to packaging, CONFIRMED binding, openly managed*: Wei Q2'26: packaging capacity "so tight that now it's limiting my customers' growth"; AP 10-20% of a $60-64B capex; overflow deliberately routed to EMIB-T/OSATs (Google TPU v9 reportedly evaluating EMIB). Hypothesis: restraint-not-erosion. A named at-scale CoWoS-alternative production win would falsify it. (per [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]])
	- ~~*Data-integrity flag: a full regime stale*: Key Metrics carry Q1 = $26.5B/58.8% GM vs actual $35.9B/66.2%; FY26E $116B vs run-rate ~$165–170B; mcap $1.10T vs ~$2.3T. Every quantitative anchor needs `/numbers TSM` before any decision references it.~~ → Retired 2026-07-24: Summary/segmentation/Key Metrics rebased to Q2'26 actuals ([[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]); market-data rows approximate pending `/numbers TSM`.
	- Management & Culture [MC-1] · gates: Gate 1 passes (node + packaging + geo feed); Gate 2 fails (~24x FY26E already prices the conversion premium); lens inert as a conviction raiser.
	- Management & Culture [MC-2] · incentive duration / ownership: professional (non-founder) Wei 0.03%; 2025 pay NT$2,422.7M vs NT$946.4M 2024, new LTI is TSR-relative + financials + ESG; employee profit-share NT$206B is the duration artifact, not executive equity.
	- Management & Culture [MC-3] · information-hop count: Arizona P&L sits under Hsinchu Fab Ops (Ray Chuang CEO 1 Oct 2025; Cassidy chair vacated Jul 2025); 2023 N4 slip is the dated hop-count/bureaucracy print.
	- Management & Culture [MC-4] · mission alignment: May 2026 townhall after bonus-trim-for-ESG is a crack in the employee-covenant; Wei pledged >30% FY26 profit-share growth, did not reverse the trim.
	- Management & Culture [MC-7] · product vs matrix: 90k-headcount functional/fab-site machine (Japanese-industrial analogue); CoWoS/SoIC scaled inside Jun He / K.C. Hsu silos, not a §4 org redesign.
- **Disconfirming check** (evidence-updated 2026-08-15): the **Jul 16 print RESOLVED the live test positive on all three legs** (FY26 >40%; capex $60-64B + "next 3 years even more significantly higher"; dilution quantified at unchanged framing), **and the market still declines to pay**: ~$426 close 08-14 ≈ flat vs pre-print, −11% off the $479 52-week high, ~24x FY26E, after a $374.67 trough (07-29) in hyperscaler-print week. [G-13] the discriminating data landed and split the readings: big-4 2026 capex guides held or rose and July revenue ran +44.7% YoY (+37.0% YTD NT$): estimates rising against a flat price keeps the fully-priced reading intact near-term while the entry-restoration leg quietly improves; Meta's ~9% guide-day sell-off is the first spender-fatigue counter-signal. Single falsifiers, one added: CoWoS gap closing through zero in 2027; hyperscaler-capex second-derivative shock (2026 guides cleared Jul-Aug: Meta $125-145B / MSFT ~$175B / GOOGL $195-205B / AMZN ~$220B; next test: 2027 guides); N2 utilization softening; NEW: a named production-scale CoWoS-alternative win (EMIB-T). Durability-beyond-2028 remains the non-consensus content; the market just re-opened the nearer-dated debate it had closed. [MC-6]/[G-10] adversary on the Weak-fit org read: 90k-headcount entropy plus new-venture capital destruction is the base rate; process discipline + profit-share is not evidence the firm is a justified outlier at optionalities outside the foundry playbook, and Gate 2 already prices the foundry conversion that does work.

## Related Research

- [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]

### Sector & macro context
- [[Sectors/Semiconductor Foundries.md]]: sector MOC; TSMC is #1 foundry dependency
- [[Sectors/Semiconductor Capital Equipment]]: WFE demand driver; sector hub for the SEMICAP basket (KLAC/AMAT/LRCX/ASMI/TEL/BESI)
- [[AI Bubble Risk and Semiconductor Valuations]]: timing-mismatch thesis affecting all TSMC HPC revenue

### Related theses (TSMC as supplier/chokepoint)
- [[Theses/NVDA - Nvidia.md]]: TSMC is NVDA's single-foundry dependency and #1 supply-chain chokepoint
- [[Sectors/Semiconductor Capital Equipment]]: TSMC is the demand driver for all WFE; sector hub for SEMICAP basket (KLAC/AMAT/LRCX/ASMI/TEL/BESI)
- [[Theses/BESI - BE Semiconductor Industries.md]]: TSMC SoIC uses BESI hybrid bonding; Kinex co-platform
- [[Theses/AVGO - Broadcom.md]]: TSMC is sole supplier for AVGO ASIC (Google TPU, Meta MTIA)

### Research notes
- [[Research/2026-04-19 - Huawei Ascend Roadmap - news.md]]: Chinese domestic alternative (SMIC-made, not TSMC, but reduces TSM China TAM)
- [[Research/2026-04-10 - Hybrid Bonding and BESI Revenue Impact.md]]: hybrid bonding yields, SoIC-X timing
- [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive.md]]: NVDA roadmap dependency on TSMC
- [[Research/2026-04-19 - TSM - Stress Test]]: adversarial Taiwan invasion/blockade scenario: 8/9 bull assumptions rated 🔴
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: SemiAnalysis projects TSMC 2028 capex ~$100B (vs $57.4B 2026 baseline); "good people" single-digit pricing discipline as hidden option value; ASML sold out; validates Bull Case monopoly-rents thesis
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: leading-edge PR supply chain indirect exposure (Shin-Etsu/TOK feed TSMC); Korean/Taiwanese localization farther along than Japanese per article: TSM likely less exposed than Samsung/Hynix but not zero
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: TSMC HBM base-die foundry win at 2 of 3 HBM IDMs (SK Hynix + Micron, Samsung in-house); incremental wafer revenue stream tied to HBM volume independent of CoWoS; Vera Rubin HBM4 supply ~70/30/0 SK Hynix/Samsung/Micron initial implicitly drives CoWoS-S/L mix
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 1 anchor compounder; UPSIZE Medium→12-14% (cheapest structural compounder at EV/EBIT NTM 22.5x, 32% ROIC; Taiwan tail unhedged but priced)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: COUPE is the CPO integration option of choice (Broadcom abandoning own FOWLP→COUPE; SoIC bond 23× density; TSMC won't package 3rd-party SiPho = PIC lock-in); reinforces Insight #4 value-concentration-at-TSMC thesis and extends it to later-decade scale-up CPO
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: memory supercycle: TSMC 2026 capex came in well above expectations (logic-side pricing the capex cycle); HBM4 base-die/CoWoS demand intact
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: datacenter CPU landscape: nearly every competitive 2026 CPU is TSMC N2/N3 (AMD Venice N2, Graviton5/Cobalt/Axion/Phoenix 3nm, ARM Venom N2, AMD Florence A16): reinforces leading-edge logic monopoly across the entire CPU vendor set, not just GPUs
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis "silicon shortage phase": N3 the binding AI constraint (AI ~60% of 2026 N3 output → ~86% in 2027, squeezing smartphone/CPU; effective util >100% H2'26; ~2-yr cleanroom capacity ceiling), TSMC "kingmaker" prioritizing higher-ASP AI; corroborates pricing-power Insight #5
- [[Research/2026-07-14 - Intel Foveros Direct vs CoWoS Advanced Packaging - deep-dive]]: advanced-packaging competition read: independently sizes the CoWoS annuity (adv pkg ~8%→low-teens % of TSMC revenue) and confirms the "Intel 18A/packaging threat refuted" leg (no named external Foveros Direct production; TSMC owns the profit pool)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: Q2'26 beat-and-raise (rev $40.2B +36%, GM 67.7% record, FY26 >40%, capex $60-64B, US $265B) that the market sold −5%; all three 07-09 live-test legs resolved positive; packaging bottleneck "limiting customers' growth"; Intel 18A/EMIB reversal-watch opened
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]: 5.5× CoWoS HVM ~99% yield; capacity very close to demand; 14× by 2029 roadmap
- [[Research/2026-08-12 - TSM AMAT LRCX KLAC - TSMC Board US29.4B Capex Sony JV - news]]: Board ~US\$29.4B capex appropriations + Sony image-sensor JV
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]: Alphabet 2026 capex \$195–205B demand pull
- [[Research/2026-07-21 - TSM NVDA PhotonCap Kimi K3 MoE Memory Load - deep-dive]]: Kimi K3 MoE memory load → HBM/GPU count implications
- [[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]
- [[Research/2026-08-12 - AMAT LRCX KLAC AEHR - SpaceX Terafab Off-Grid Power - news]]
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]
- [[Research/2026-08-13 - INTC SMIC TSM - SMIC N+3 vs Intel 18A Metal Pitch Teardown - deep-dive]]
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]
- [[Research/2026-08-07 - GOOGL Gemini Decline GCP Financialization - deep-dive]]
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]
- [[Research/2026-08-11 - LITE PhotonCap Innolight FCC Ban Optics Chain - deep-dive]]
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]

- [[Research/2026-08-13 - TSM SONY TSMC Sony vs China CIS Ecosystem - deep-dive]]: SemiVision: Sony–TSMC Koshi JV as CIS-as-compute / physical-AI eyes; 2026 EPS unchanged; qualification > headline
- [[Research/2026-08-13 - Superposition Seeing Stack Map US JP KR EU - deep-dive]]: EU SPIRIT names advanced CMOS-ROIC as a planned gap, not current capability (weak foundry adjacency)
- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM WC / Taiwan bank concentration as delivery choke below CoWoS
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: $500B MOU as GPU-as-financeable-asset inversion (adjacency)
- [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]]: Samsung 2nm HBM5/custom base-die send-fab (2H28) challenges §Industry Context node-layer framing, not the 2-of-3 HBM4 base-die win; [1×] ZDNet-via-Wccftech
- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: Feynman pull-forward onto A16; AP7/AP8 + SoIC ~50k wpm YE27; [1×] Digitimes-via-Benzinga, exclusivity unconfirmed

- [[Research/2026-08-15 - TSM NVDA - Microsoft Maia 300 TSMC - news]]: The Information via GIGAZINE: Maia 300 fall unveil; TSMC talks >300k units by 2027; >1M ambition; Maia 200 tens of thousands / 2 US DCs

- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: SPIL Douliu ~$3.1B CoWoS/test 2028 (OSAT-complement, not CoWoS-alternative); Maia capacity-hurdle restated
- [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]]: Lai cash transfer + FY2027 budget: AI boom as a Taiwan fiscal event; silicon shield funded from Taipei's ledger, not only the $265B US co-investment
- [[Research/2026-08-16 - Macro PJM - SemiAnalysis 12B Modeling Mistake - deep-dive]]: PJM interconnection/overpay color only; no CoWoS or node print
- [[Research/2026-08-18 - SPCX - 10GW Datacenter Pipeline Feasibility - deep-dive]]: SPCX 10GW CoWoS pull-through: terrestrial base case 4–6GW YE27, orbital ~0 pre-2029; feasibility-gated, still aspiration not a wafer/CoWoS print
- [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]: H1 2026 US-HQ 75.64%; Arizona ~NT$36.1bn H1 profit; HQ ≠ wafer share
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: HBC named interposer-skip; CoWoS sold-out regardless; LOW CoWoS-alternative evidence-touched, not fired
- [[Research/2026-08-19 - TSM AVGO - TSPA Taiwan AI Five Tigers - news]]: foundry as system platform; industrial-density moat; bottleneck migrating off CoWoS
- [[Research/2026-08-20 - TSM - TSPA US vs Taiwan Tech Podcasts - news]]: Narrative vs B2B Trust Economy; no foundry print
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: TSMC HIGH/LOW/CLOSE no-touch; CPO review is memory-layer colour
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Foundry +29% Q2 / Samsung ~7%; CoWoS into 2027 constrained
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Adv. packaging + leading-edge wafer still short into 2027 on shipment clock
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: N12 logic base die into SKH HBM4; foundry annuity unchanged
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce Radar 003 — TSMC 2nm flagship wave

- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-04 - SPCX - Musk Confirms TSMC Terafab Talks - news]]
- [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]] — soft: allied logic foundries named displaced-demand beneficiaries of a China DUVi ban; SMIC 7nm yields weak
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: N3P PDK ranked second-best, regressions mostly fixed; Cerebras yield issue inherent to wafer-scale, not a foundry fault
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]] — Goldman Buy, TP NT$3,100→3,300 / ADR $620→660; capex $64B/$85B/$98B 2026–28; FY26 USD growth 42.0%; Q3/Q4 GM 67.5%/67.3%; EPS 2027/28 NT$150/195.67; Texas after 2032; Terafab named an "emerging competitor"
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: SK hynix base-die team asked for an Intel-process evaluation for the HBM base die — feasibility only; moving a TSMC-developed design needs a new PDK and redesign
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct: Musk confirms TSMC early talks on the $119B Terafab; TSM +1.13%; TrendForce lists Terafab among five themes into the 15 Oct call
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] — 3Q26 call (15 Oct) flagged as the first read on MI450/MI455 capacity and input-price pass-through; wafers among the inputs repricing
- [[Research/2026-10-08 - LRCX AMAT KLAC TSM - Morgan Stanley Lam GAA Era Winner PT 385 - analyst-report]] — MS: Lam share of TSMC capex +~130bp by 2027; WFE per wafer +~30% at N2 vs N3; TSM record high (5 Oct) [1×: Longbridge relay]
- [[Research/2026-10-08 - SPCX INTC TSM - Musk Rejects TSMC Terafab Takeover Intel 14A Sublease - news]] — Musk: TSMC at most a Terafab sublessee; Shilov: TSMC "hardly needs" sublet space with ~10 phases of its own planned

- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]] — Semi Doped 8 Oct: TSMC quarterly revenue +51% YoY on AI demand; stocks barely moved; Siemens EDA agentic AI on TSMC nodes

- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]] — Intel ≤+20% / Qualcomm ~10% CPU hikes tied to TSMC wafer + CoWoS pass-through; Panther Lake N3E tile driver
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — TrendForce: TSMC Q3 guide $44.6–45.8B; 2026 capex $60–64B; Musk Terafab sublease colour only
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]] — TSMC founding EPIC partner; C.C. Wei 'beyond 2nm' early access (new architecture, low-resistance wiring, advanced packaging)
- [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]] — Q3'26 call: GM 66.4%, Q4 $52.3–54.3B, FY26 ~44%, 2026–28 capex step-up, extra Tainan N3 fab, N2 >2× 2027, A14 > N2, 5x CoWoS sole-source, High-NA 2030
- [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]] — Wei on Terafab: TSMC must run any fab it uses; two-operator campus is the only structure consistent with both CEOs
- [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]] — TSMC one of five 300 mm SiPh foundries; Advantest V93000 + FormFactor TRITON cell in volume
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]] — Semi Doped 15 Oct: Q3 recap (rev +51% / NI +69%, FY26 44%), Terafab 'run by TSMC', ASML first EUV price rises as pass-through cost
- [[Research/2026-10-16 - TSM AMAT LRCX KLAC NVDA 000660 - Vocus TSMC Q3 Broker Views Capex Band and 2028 EPS Dispersion - deep-dive]] — Post-call brokers: capex $80–90B 2027 / $92–105B 2028; 2028 EPS NT$165–217; GM cut while revenue raised; overseas dilution 3–4pp later
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — MS Tier-1 AI compute incl. TSMC OW NT$3,088; foundry mid-to-late cycle
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — Arizona Fab 2 construction complete → tool install; Texas/TeraFab 'must control the fab'; UBS $105B 2028 capex; Taiwan AI-chip export curb
- [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]] — every NVHBM stack adds a TSMC N3 base die (all three memory vendors); Fab 18 ×2 N3 (1H27/1H28), Arizona F2 3Q27, Kumamoto F2 2028; Samsung SF2 ~60% vs N3 >90% yield (industry est.)
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]] — TSMC Q3 strength cited as the bull rebuttal to neocloud credit stress
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]] — ~1.5 GW Google TPU financing (foundry not named)
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]] — UBS: CoWoS throughput named the core 2027 HBM risk (finished stacks pile up at memory makers)
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]] — Terafab reportedly copies Intel 14A (volume mid-2030, behind TSMC A12 late 2029); tension with Wei's 'TSMC must run it'
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]] — TPU v9 moves to Intel EMIB-T packaging (45–50% substrate yield)
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]] — SemiAnalysis DC Industry Model: +51.2 GW ex-China IT capacity in 2027 (39.4 GW operational/under construction), ~$1.36T leases 1Q–3Q26, −6.6 GW Q1'27 deficit flipping to ~9.7 GW shell surplus by Q4'28; HBM bits +27% 2027 [1×: SemiAnalysis]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]] — Qualcomm evaluating Samsung 2nm for Snapdragon; Samsung M2800 modem to 2nm; Kaohsiung scaffolding collapse (four deaths) suspends some construction
- [[Research/2026-10-22 - SPCX NVDA TSM - Taiwan Semiconductor Wants In on SpaceX Terafab Only If It Runs the Fab - news]] — 24/7 Wall St. recap of TSMC–SpaceX Terafab operator standoff ('must be run by TSMC' vs Musk 'we will build and run'); adds Musk Q2 line that SpaceX gets 'a very small percentage' of Nvidia GPUs next year, TSM Q3 66.4% GM / HPC 68%, 22 Oct SPCX −3.61% TSM −3.05% [24/7 Wall St.]
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]] — TrendForce (19 Oct): high-performance package-substrate lead times 48–56 wks, MLCC 35 wks vs ~12 balanced; Nvidia ~₩2tn into SEMCO, Sejong MP Sep 2028; Morgan Stanley $14.3B HP-substrate capex tally with SEMCO ~35% and most capacity after 2H28; SEMCO vs LG Innotek profit divergence [CHOSUNBIZ]
- [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]] — Report, unconfirmed by TSMC: another 10–20% CoWoS price increase under consideration, tool discounts forgone, equipment lead times 6–8 months, Rubin test time up to ~7x Hopper; 2027 wafer increase 3–6% vs 5–10% unsettled
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]] — KLA FQ1 FY27: revenue $4.14B (+13% QoQ, +29% YoY); Dec-qtr guide $4.7B ± $0.2B (~$210M above consensus), non-GAAP EPS $1.44 ± $0.11, non-GAAP GM 62.5% (memory-cost headwind); CY26 WFE mid-$150B, CY27 >$200B; FY26 shortfall supply-gated (optics); memory ~60% of 2027 mix [IR + call]
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]] — Semi Doped podcast with EMIB inventor Ravi Mahajan (Intel Foundry): EMIB's hard yield step is thin-bridge embedding plus mixed-pitch thermo-compression attach (substrate/assembly), not bridge silicon; foreign-foundry dies 'conceptually very similar'; interposer area scales with die area vs EMIB panel-scalable (16–20 bridges per package); EMIB-T 'will take a lot more work'; no yield/cost/capacity numbers, sponsored + inventor bias
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]] — TSMC drafting 3D DRAM plans at Nvidia request — potential foundry entry into advanced DRAM
- [[Research/2026-11-08 - 000660 NVDA - TSMC Denies Exploring 3D DRAM at Nvidia Request - news]] — Tom's Hardware: TSMC denies exploring 3D DRAM at Nvidia request; years from viability even for memory incumbents [Tom's Hardware]
- [[Research/2026-11-08 - LRCX - Lam Research 25 Billion Buyback Authorization - news]] — Lam board authorizes $25B buyback after Thursday's chip rout; record $3.24B September-quarter FCF [TIKR]
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]] — IA Avicena deep-dive: Avicena on TSMC N12, co-designed silicon PDs and IO-squared with TSMC [1×: IA]
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]] — Korea Invest Insights: TSMC paid on every HBM base-die path (NVHBM 3nm, SK hynix 12nm-class, Micron HBM4E, C-HBM4E N3P, CoWoS) [1×: KII]
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]] — Semi Doped 10 Nov: Oct revenue NT$586.89B (+59.7% YoY, +14.7% MoM) [2 sources]; ~2% above high-end Q4 monthly pace [est.]; Rapidus 2nm SRAM slip [1×: Bloomberg]
- [[Research/2026-11-11 - NBIS SPCX NVDA 000660 - Anthropic Sets IPO Price Range 70 to 78 Implied Valuation 1p404 Trillion - news]] — TechCrunch: Anthropic IPO $70–78 ($1.404trn FD at top); $26bn non-voting Class N to seven suppliers (Google, Nvidia $10bn each); $81bn end-Oct run-rate; ~$132bn cash
- [[Research/2026-11-11 - TSM AMAT LRCX KLAC NVDA 000660 - TSMC Board 40.9B Capex Appropriations Anthropic OpenAI Investments - news]] — Converge Digest: TSMC board ~US$40.93B capital appropriation (incl. 2027 R&D/sustaining — not a capex-guide raise); up to US$500M each for Anthropic IPO shares, OpenAI preferred, strategic vehicle
- [[Research/2026-11-11 - SPCX 000660 SNDK LRCX - Terafab Targets 1M Wafers Month 700k Memory DRAM HBM - news]] — El Chapuzas/TrendForce via Nikkei: Terafab targets ~1M wpm by 2032, ~700k for memory; Musk-stated mass production Q3/H2 2028 (conflicts with 2026-10-19 mid-2030 volume-fab read); no partner, node or POs
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]] — Semi Doped 11 Nov: $500M Anthropic + $500M OpenAI stakes framed as a demand-verification channel (no supply terms); co-COO Kevin Zhang calls leading-node demand 'insatiable'; ~$40.9B appropriations
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]] — SemiAnalysis: Huang exit; founder-mediated Nvidia supply/credit/allocation; SK Hynix 2027 HBM4 ~$3.0–3.3/Gb Nvidia vs ~$3.7–4.1/Gb other Tier 1 [est.]; 'Jensen put' neocloud backstops; RASA House 369–22
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]] — SEMIVISION: three-channel frame (procurement diversification, Nvidia financing withdrawal, cadence slip); TSMC insulated; design wins ≠ shipments
- [[Research/2026-11-14 - NVDA TSM 000660 AMD INTC - SEMIVISION McDonalds Needs a Great Manager NVIDIA Needs a Leader Who Can See the Future - deep-dive]] — SEMIVISION (opinion): Nvidia succession essay; TSMC named only as a roadmap-dependent supplier; no new data
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: TSMC–Xintec CoWoS on-substrate deal to 2033; ASE capex $11.5B; Kuo TPU v9+ on EMIB-T (unconfirmed); record NT$167.6B subsidies
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: Google plans direct TSMC coordination after 2030
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: BIS IFR foundry/packaging path narrowing, Altman's 'same foundry' double-booking point, 2027 wafer price notice rumour (+10% to >20%).
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]] — PhotonCap: four Apple careers postings (Silicon Photonics EPM, Data Center SoC) staff a product-grade programme for package-level SiPh / optical I/O on Apple's own DC SoC, read as scale-up; FY26 capex $9.0B (−~30%); no supplier, chip or date named; first Baltra generation probably electrical.
- [[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]] — Nvidia supply-chain commitments: SPIL Nvidia-funded bump/interposer/assembly/test by mid-2029; Vera Rubin on TSMC 5nm/3nm/CoWoS
- [[Research/2026-11-19 - TSM NVDA NBIS 2454 - TSMC Reportedly Setting Credit Limits for AI Customers - news]] — TSMC per-customer credit limits and prepay for ASIC customers [1×: Commercial Times]
- [[Research/2026-11-19 - NVDA AVGO AMD MU TSM - Anthropic Sets 70-78 IPO Range Targets 1.02T Valuation - news]] — Anthropic IPO: TSMC $0.5B in the $26B private placement
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]] — Reuters (19–20 Nov): after the BIS rule effective 19 Nov, TSMC halts affected Chinese ≤16nm orders without a licence and limits them to 28/40nm with no HBM or advanced packaging; self-verification and third-party packaging/test certification routes closed; smartphone exemption removed; KYC on parents, shareholders, intermediaries and shipping routes; Samsung also paused some China orders (ByteDance, Kunlun) [2 sources: Reuters, FT via TradingView]
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]] — SEMIVISION policy essay: the 16nm curb moves control from chip specs to eligibility to use the manufacturing ecosystem (fab, packaging, HBM, cloud access); scarcity shifts to trusted, traceable, compliant capacity; freed TSMC capacity absorbed with a reallocation lag; framing on public reporting, no new data, Chinese revenue at stake not quantified.
- [[Research/2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news]] — TSMC and Samsung suspend some China shipments; BIS rule mechanics (12M TPP data-centre control, five-country licences with US-HQ carve-out, attestation route closed, 21 Dec savings clause); MOFCOM countermeasure threat
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]] — Vik's Newsletter (22 Nov, post-TomorrowX): Druckenmiller 'least 12-month clarity in ~50 years', infrastructure a tactical trade on washed-out positioning but no longer the engine, 'tasks, not tokens'; Vik calls bottleneck hunting over and favours TSMC (capex conservatism), WFE and perf-per-watt; cites SemiAnalysis 2030 capex ~$1.5T → ~$900B [1×]; TSMC as the durable-moat archetype, ceding advanced-packaging overflow to competitors.
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]] — Damnang CPO map: every CPO optical engine (Nvidia or Broadcom) goes through TSMC and SPIL
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: Cliff Hou says no client cancellations or adjustments (Google TPUs not addressed)
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]] — SEMIVISION ficonTEC/HTSI: Hsinchu FAT/assembly for production photonic test
- [[Research/2026-11-25 - NVDA TSM 000660 - SEMIVISION Is Jensen Huang Worth 2 Trillion Trust Is the AI Industrys Most Valuable Asset - deep-dive]] — SEMIVISION 25 Nov: Huang-return essay; TSMC mentioned only as unchanged fundamental
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov: Texas 2nm filing is conditional (tax limit 'determinative', Arizona alternative, no FID); TSMC limit-up on Nvidia read-through
- [[Research/2026-11-25 - NVDA - Nvidia Board Unanimously Reinstates Jensen Huang as CEO After Trump Intervention - news]] — AP: Huang reinstated after Trump/Vance lobbying; probes continue; market-wide relief rally is beta
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: Nvidia CoWoS demand +57% to ~1.22M wafers (2027), share 53.4%→45.6% (Commercial Times, unconfirmed); FC-BGA tool lead times ~30 months
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]] — VLSI.kr deep dive: two Nvidia-direct SPIL tracks — multi-year deal to triple SPIL Taiwan advanced-packaging capacity by mid-2029 (18 Nov) and CPO optical-engine assembly, low volume since Q3 2026, 15X by 2027 (21 Oct); no wafer figure
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]] — DIGITIMES via Taiwan press: 2027 TSMC CoWoS customer demand ~2.165M wafers (~180k/month), TSMC 85.8% of AI-accelerator packaging; Broadcom + MediaTek ~393k ≈ Nvidia's ~400k increment; vs Nomura ~1.81M capacity → ~355k gap [est.]; Marvell not named [1× origin]
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]] — KGI (10 Nov) + Korean exclusive via PBX Science: Google TPU v10t (2028/29) custom HBM5 up to 512GB (~2.7× Ironwood), MediaTek candidate for base die + SerDes, TSMC A14 compute die, Intel EMIB-T packaging; no stacked-DRAM vendor named [1× broker origin]
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]] — 456X 29 Nov brief: Samsung pitches 2nm for Graviton 6 / Axion 3 (~2028, partial); MS advanced-logic WFE growth 42%→57% (2027E) vs memory flat at 40%; DRAM front-end shipments +58% YTD vs logic +16%; SK hynix LTSAs >50% of 2027–28 with some floors and no caps `[1×: fund estimate]`; IREN 90% prepay / $20.3B backlog
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]] — Damnang 1 Dec: GlobalFoundries SiGe/SiPh booked through 2027 with ~10% 2027 price rise; TSMC interposer outsourcing to GF from 1H28; Soitec ~71% of GF SOI purchases; field claims of photonics designs moving TSMC→GF `[1×: field]`
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-04 - LRCX AMAT KLAC 000660 DRAM - Semi Doped Why The MATCH Act Could Help Build Chinas ASML - video-transcript]] — Semi Doped 4 Dec (Lithos guest): MATCH Act targets ASML immersion + servicing; immersion-only China raises multi-patterning process intensity (dep/etch/overlay) [inference]; CXMT capped ~18nm on 1980i; servicing ban could seed a Chinese ASML via SMEE
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]] — Semi Doped 7 Dec: Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks
- [[Research/2026-12-08 - 000660 285A NVDA - SK Hynix Drops NY Fab Plans - news]] — Chip Briefing 8 Dec: Arizona $100B is a relabel, not new capex; FT Nvidia-concentration point
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]] — The Inference 8 Dec: Ayar Labs–MediaTek optical-engine tape-out on TSMC COUPE (2 Dec); Marvell $1B optics bundle names no customer
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: TSMC and Samsung pause some Chinese 4/5nm automotive projects after the 19 Nov rule; >100 firms / >300 chips awaiting US review; possible unlicensed wafer-start freeze from Q1 2027; Progate Nov revenue −48.6% y/y [1×: LatePost via CnEVPost; Commercial Times]
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]] — Korea Herald 6 Dec: SK hynix Japan division-head post, US/Japan/Taiwan AI R&D hubs, TSMC logic base die from HBM4; Counterpoint HBM revenue share 50% in Q2 2026 vs 64% a year earlier
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]] — TIKR 11 Dec (KED interview): Amazon in HBM4/4E talks with SK hynix and Samsung for Trainium4 (2H27, 2x Trainium3 memory capacity, TSMC retained); Micron not named; no contract signed; dual-sourcing gives Amazon price leverage
- [[Research/2026-12-21 - 000660 SK Hynix - HBM Triples in 2027 as Sold-Out Micron Leaves Overflow - News]] — TIKR 19 Dec: NVHBM base dies on TSMC 3nm; November revenue +63.5% YoY
- [[Research/2026-12-21 - 000660 SK Hynix - Huawei Targets Over 2 Million AI Chips in 2027 but Memory Shortage Threatens Goal - News]] — Reuters/BusinessWorld 18 Dec: TSMC and other leading-edge foundries suspended some Chinese designs while reviewing export rules
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned
- [[Research/2026-12-29 - 000660 - Nvidia HBM to Take More EUV Capacity Than Logic by Q2 2027 - news]] — Epoch AI estimates of Nvidia logic and HBM EUV consumption.
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]] — Ornn spot and short-term GPU rental rates fall in late December.
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]] — IDC forecasts record 2027 semiconductor revenue driven mainly by memory.
- [[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]] — SK hynix prepares a 2027 memory-on-GPU prototype; the owner of the bonding step is undecided.
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]] — Advanced optical DSP waits extend as far as the end of 2028.

## Log
### 2026-12-24
- Numbers refresh: 0 metrics updated (FMP), 0 material. No mapped cell changes (values already current or unmapped). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Dividend Yield ~1.1%→~1.3% (+0.19pp). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 1 metrics updated (FMP), 0 material. Dividend Yield ~1.0%→~1.1% (+0.13pp). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 0 metrics updated, 0 material. Largest Δ: Dividend Yield ~1.1%→~1.1% (Δ0.02). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Dividend Yield ~1.0%→~1.1% (Δ0.1). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Dividend Yield ~1.1%→~1.0% (Δ-0.1). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Dividend Yield ~1.0%→~1.1% (Δ0.06). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 0 metrics updated, 0 material. Largest Δ: Dividend Yield ~1.0%→~1.0% (Δ-0.01). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 0 metrics updated, 0 material. Largest Δ: Dividend Yield ~1.0%→~1.0% (Δ-0.01). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Dividend Yield ~0.9%→~1.0% (Δ0.06). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Dividend Yield ~1.0%→~0.9% (Δ-0.07). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261008-014025)]]


### 2026-09-30
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Dividend Yield ~0.9%→~1.0% (Δ0.07). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20260930-003642)]]

### 2026-09-02
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20260902-215621)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20260902-214011)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20260902-213343)]]
### 2026-04-19
- Initial thesis created. Conviction: medium — monopoly on leading-edge logic with expanding pricing power (N2 +20% premium, 58.8% gross margin), counterweighted by Taiwan tail risk, 40% customer concentration (AAPL+NVDA), and Arizona margin dilution. Non-consensus angles: CoWoS as separable $10B+ annuity, silicon shield quantified via $165B US co-investment, A16 exclusivity to NVDA Feynman.
- Formatting: consolidated the three Revenue Segmentation sub-tables (by node / platform / geography) into a single unified table with a `Dimension` column. No data changes — structural readability only.
- Stress test [[Research/2026-04-19 - TSM - Stress Test]]: Taiwan invasion/blockade scenario mispriced as -30% position risk when realistic downside is -85-95% permanent impairment (destroy-the-fabs protocol + Arizona is 5-8% of capacity through 2030). 8/9 assumptions rated 🔴 — conviction weakened: reassess medium→low pending Taiwan macro research + Arizona capacity re-quantification.
- Status change: status draft → active — thesis promoted to active coverage post stress-test completion. Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-status 2026-04-19-005847)]]
- Status change: conviction medium → low — per [[Research/2026-04-19 - TSM - Stress Test]] verdict (8/9 bull assumptions 🔴 under Taiwan stress; Taiwan tail mispriced as -30% when realistic -85-95% permanent impairment; Arizona 5-8% through 2030 does not hedge at thesis horizon). Meta-gap: Conviction Triggers framework's LOW conditions (HPC growth <10%, Arizona N2 delay, Intel 18A customer wins) did not capture the geopolitical-tail invalidator that drove this downgrade — Triggers section extension pending. Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-status 2026-04-19-005847)]]

### 2026-04-22
- Sector re-scoped: Semiconductors → Semiconductor Foundries (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: replaced stale `[[Sectors/Semiconductors.md]]` in Related Research with `[[Sectors/Semiconductor Foundries.md]]` per Semiconductor Foundries sector-fill back-propagation. No body-content changes.

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: SemiAnalysis frames TSMC 2028 capex trajectory ~$100B (vs $57.4B 2026 baseline) + "good people" single-digit pricing discipline (vs memory's triple-digit) as signal of both durability AND hidden pricing-rent option — strengthens Bull Case monopoly-rents pillar #1 on pricing power. Conviction unchanged at low (Taiwan tail still dominant).
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Leading-edge PR/BARC supply chain (Shin-Etsu, TOK are primary EUV PR sources for TSMC too); article notes Taiwan/Korean localization farther along than Japanese so TSM less exposed than Samsung/Hynix — but non-zero. Adds a fifth unmodeled supply-chain vector (after TSMC concentration, AAPL+NVDA concentration, Arizona margin drag, Intel 18A threat). Conviction unchanged.

### 2026-05-11 (/sync)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: TSMC HBM base-die foundry win at 2 of 3 HBM IDMs (SK Hynix 3nm custom base + Micron HBM4 12-Hi redesign on TSMC advanced node) adds incremental wafer revenue stream tied to HBM volume — additive to existing CoWoS-S/L share at 4-6% TSMC wafer revenue at HBM4 peak (2027-2028). Vera Rubin HBM4 ~70/30/0 SK Hynix/Samsung/Micron initial allocation implicitly drives CoWoS-S/L mix toward SK Hynix-led supply. JEDEC 720→775→900µm height relaxation extends MR-MUF runway (HBM5 hybrid-bonding mandate at 24-Hi 2029-2030) — neutral for TSMC since interposer + CoWoS demand tracks HBM unit volume not bonding architecture. Conviction unchanged at low (Taiwan tail still dominant); incremental base-die win is a positive non-Taiwan-tail data point.

### 2026-05-12 (/sync)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Intel 18A "**two quarters ahead of plan**" (CFO Zinsner Q1 2026) cost-target landing mid-2026 (vs industry standard 2027) tightens the IFS 2027–2028 credibility window; **EMIB cost arbitrage of "low hundreds" vs $900–1,000 CoWoS Rubin-class** introduces the first quantified packaging-cost gap that could pressure CoWoS-L pricing if the next-cycle marginal AI-ASIC customer (MSFT Maia 2, AWS AI Fabric, AVGO/MRVL custom-silicon) qualifies EMIB-T (H2 2026) in parallel. CoWoS franchise's hidden pricing-rent option (Pillar #1) becomes contingent on Intel packaging yield disclosure. Conviction unchanged at low; introduces a non-Taiwan downside vector to monitor over 2026–2027.
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: **Nova Lake (Intel Core Ultra 4) >90% on TSMC N2** (SemiWiki / Mark Webb) confirms Intel Products' structural N2 dependency through 2027 — incremental N2 wafer revenue stream tied to Intel client CPU volume (positive for AAPL+NVDA-concentrated revenue mix). Apple preliminary 14A deal (WSJ May 8, 2026) is "entry-level M-series only" scope — does NOT threaten Apple's ≥50% N2/N3 allocation through 2027, but signals long-cycle de-risking from Apple if Intel 14A yields validate by 2028. Conviction unchanged — both data points neutral-to-positive near term.

### 2026-05-19 (/sync)
- Cross-thesis propagation from [[Macro & Technology/800VDC Adoption]]: Macro note covers 800VDC rack-architecture transition + new quant-screening framework (AI-DC Rev/OP %, ROIC/EV-EBIT) across ~50 value-chain beneficiaries. TSM listed under §Adjacent exposure: foundry for NVIDIA Rubin/Rubin Ultra under the Kyber 800VDC reference; power-delivery thermal envelope decisions at >2,000A per processor affect CoWoS-L substrate design (the same packaging franchise tracked in §Industry Context — CoWoS scaling 35K→130K WPM 2026-2027). The 800VDC transition does not directly change TSMC wafer or CoWoS economics, but it widens the silicon-vendor concentration to TSMC (all NVIDIA Rubin/Rubin Ultra + most XPU customers) as power-delivery integration becomes another design-in lock-in vector. Conviction unchanged at low — Taiwan tail risk dominates; 800VDC adds an incremental capex-cycle support without altering the structural-impairment binary.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction low→high.

### 2026-05-24 (/sync all)
- [[Research/2026-05-23 - Iran-US Peace Deal Polymarket Signal Deterioration - web-clip]]: Marginal indirect — extended Scenario A leaves leading-edge EUV PR/BARC (Shin-Etsu, TOK) tail open, but Taiwan/Korean localization mitigates relative to Samsung/Hynix exposure. Fifth supply-chain vector framing (Taiwan tail + AAPL+NVDA concentration + Arizona drag + Intel 18A + Japan materials) sustained but unchanged. Conviction unchanged (high).

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags UPSIZE to 12-14% (Tier 1 structural compounder underweighted vs quality; HBM4 base-die win already in thesis) — conviction unchanged (high); sizing call, not a conviction change.

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: COUPE chokepoint strengthened (Insight #4) — Broadcom abandoning own FOWLP→COUPE "start fresh", SoIC bumpless bond 23× density, TSMC won't package 3rd-party SiPho (PIC lock-in); value concentrates at TSMC vs SiPh-foundry dispersion, scale-up CPO is the larger later-decade TAM. Conviction unchanged (high) — non-Taiwan-tail positive.

### 2026-06-01 (/sync)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: TSMC 2026 capex well above expectations (logic-side already pricing the capex cycle); HBM4 base-die/CoWoS demand intact — conviction unchanged (high), marginal.

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: The "CPUs are back" inflection broadens TSMC's leading-edge demand base beyond GPUs — AMD Venice (N2), Graviton5/Cobalt/Axion/Phoenix (3nm), ARM Venom (N2), Florence (A16) all run on TSMC; even Intel keeps mesh/IO on Intel 3 while moving only cores to 18A and >90% of Nova Lake on N2. Reinforces logic-monopoly pillar across the full CPU vendor set. Conviction unchanged (high), marginal/positive.

### 2026-06-03 (/sync)
- [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]]: SemiAnalysis reinforces TSMC pricing-restraint = hidden option value (N3 util >100% H2'26 yet pricing stable; Jensen "TSMC should charge more"; LTA/prepayment path likelier than headline hikes) — corroborates monopoly-rents Bull pillar. Conviction unchanged (high), marginal.

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis quantifies N3 as THE binding AI constraint — AI ~60% of 2026 N3 output → ~86% 2027, effective util >100% H2'26, ~2-yr cleanroom ceiling (cannot add capacity), TSMC "kingmaker" prioritizing higher-ASP AI over saturated mobile/client. Corroborates pricing-power Bull pillar (Insight #5) and the Apple-share Outstanding Q#5 (smartphone squeezed toward N2); "caught flat-footed" reconciles with the deliberate-restraint framing (measured expansion over max short-term rent). Conviction unchanged (high), marginal/positive.

### 2026-07-09
- Mental models pass: batch-3 evidence sweep populated ## Mental Models — HIGH trigger fired on all 3 legs (GM 66.2%, capex $52-56B, Feynman/A16 exclusive) and is now a dead letter needing re-arming; spot $452 exceeds the bull target; Key Metrics a full regime stale (/numbers TSM urgent; watchlist NTM 0.9 = artifact); new watch: CoWoS gap 20→10% by end-26, CoPoS glass 2H28, NVDA now customer #1 — conviction unchanged (high); Jul 16 print = FY guide raise test.

### 2026-07-12
- Numbers refresh: 1 metric updated, 0 material. Dividend Yield ~1.3%→~0.9%. All other rows (Market Cap, EV/Revenue, P/E, Revenue, margins, capex, Net Cash) are custom/derived metrics with no FMP mapping — left untouched; this table remains materially stale per the 2026-07-09 Mental Models flag (spot ~$452 vs thesis's ~$1.10T/April-2026 basis) and still needs a full `/numbers TSM` rebase beyond what this batch's field-mapped rows can fix. Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20260712-173508)]]

### 2026-07-12 (/numbers)
- Numbers refresh (second same-day pass): 0 metrics changed. Dividend Yield (~0.9%) renders identically after rounding. All other rows remain custom/derived-metric with no FMP mapping — table is still materially stale (per repeated Mental Models flags) and needs a full `/numbers TSM` rebase beyond this batch's field-mapped scope. Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20260712-184147)]]

### 2026-07-14 (/sync)
- [[Research/2026-07-14 - Intel Foveros Direct vs CoWoS Advanced Packaging - deep-dive]]: Independently sizes Insight #1 (advanced packaging = separable annuity: ~8%→>10%→low-teens % of TSMC revenue 2024-26) and confirms the Mental Models "Intel 18A/packaging threat — refuted" read (no named external Foveros Direct production; TSMC owns the profit pool; adoption starts low-risk/low-volume). Does NOT fire the LOW trigger ("Intel lands 2+ major external customers"). Conviction unchanged (high) — non-Taiwan-tail corroboration.

### 2026-07-24
- Q2 2026 earnings [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: beat-and-raise on every axis (rev $40.2B +36% YoY, GM 67.7% record, FY26 guide >40%, capex $60-64B, US commitment $265B) yet stock −5% to ~$421 (−11% from high) — conviction unchanged (high): ceiling raised, market didn't pay; forward asymmetry partially restored.
- Rebased Summary/segmentation/Key Metrics to Q2'26 actuals, re-armed the exhausted Conviction Triggers, opened Intel-18A/EMIB reversal-watch in Mental Models. Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-earnings-update 2026-07-24-233324)]]

### 2026-08-12
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]] + board US\$29.4B appropriations: CoWoS near-balance + continued packaging/tech capex — conviction unchanged (high); scarcity premium may moderate even as advanced-node rents hold.
- [[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]: Anthropic long-term DC leases via Theseus = incremental advanced-packaging/foundry demand signal without MW disclosure; conviction unchanged.
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]: Ajinomoto AI electronic-materials guidance raise validates ABF/substrate intensity on advanced packaging; conviction unchanged.
- [[Research/2026-08-12 - AMAT LRCX KLAC AEHR - SpaceX Terafab Off-Grid Power - news]]: SpaceX Terafab abatement plan = potential long-dated leading-edge entrant narrative; treat as aspiration until tool POs; conviction unchanged.
- [[Research/2026-07-21 - TSM NVDA PhotonCap Kimi K3 MoE Memory Load - deep-dive]]: MoE memory load + PhotonCap packaging narrative keeps advanced packaging/foundry intensity elevated; conviction unchanged.

### 2026-08-13
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]: AMD MI455X first N2 GAAFET GPU + CoWoS-class attach — incremental N2/CoWoS demand — conviction unchanged (high).
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]: Spectrum-6 CPO shipping on TSMC COUPE; multi-vendor ecosystem still missing — COUPE productization, not open CPO — conviction unchanged (high).
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon 2026 capex ~$220B, capacity short through 2027 — CoWoS/N2 demand corroboration; sell-the-guide regime — conviction unchanged (high).
- [[Research/2026-08-13 - INTC SMIC TSM - SMIC N+3 vs Intel 18A Metal Pitch Teardown - deep-dive]]: SMIC N+3 density matches TSMC N6-era, not N2 — China-catch-up headline is a pitch cherry-pick — conviction unchanged (high).
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]: packaging constraint splits (size / HBM I/O / cooling); TSMC extends into microfluidics/COUPE while EMIB-T contests the largest packages — CoWoS-monopoly duration, not death — conviction unchanged (high).
### 2026-08-14
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]: Helios/MI455X N2 attach is CoWoS/N2 demand only if software ships — conviction unchanged (high).
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]: efficiency software harvests the frenzy substrate — foundry intensity not cut — conviction unchanged (high).
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]: chiplet remap is packaging/foundry adjacency — conviction unchanged (high).
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]: contracted-rate catch-up — CoWoS/N2 demand corroboration — conviction unchanged (high).
- [[Research/2026-08-07 - GOOGL Gemini Decline GCP Financialization - deep-dive]]: TPU volume still TSMC wafers — Gemini-vs-GCP split is not a CoWoS miss — conviction unchanged (high).
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]: GW energize → CoWoS/HPC pull-through if real — 10GW still aspiration — conviction unchanged (high).
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]: implied CoWoS/wafer; source never names TSMC — conviction unchanged (high).
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]: origin/sourcing rules, not N2 density — conviction unchanged (high).
- [[Research/2026-08-11 - LITE PhotonCap Innolight FCC Ban Optics Chain - deep-dive]]: COUPE/CPO tilt incentive; TSMC still the only COUPE gate — conviction unchanged (high).
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]: deployment-delay → CoWoS/HPC timing only — conviction unchanged (high).
- [[Research/2026-08-13 - TSM SONY TSMC Sony vs China CIS Ecosystem - deep-dive]]: Koshi CIS JV is platform-export / physical-AI durability color, not a 2026 earnings event — 8/12 news note already had the $29.4B + ¥282B; no HIGH/LOW fire — conviction unchanged (high).
- [[Research/2026-08-13 - Superposition Seeing Stack Map US JP KR EU - deep-dive]]: Europe's SPIRIT project treats advanced CMOS-ROIC access as a planned gap — weak second-order foundry adjacency, no IR revenue line — conviction unchanged (high).
- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]: Wccftech/EDN N2 20k→100k wpm YE26; N2 3% of Q3; 4× tape-outs; 50% rumor grade — not IR; HIGH-reaffirm (GM/capex) unfired — conviction unchanged (high).
### 2026-08-15
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM WC / Taiwan bank-group concentration can gate rack shipments below already-allocated CoWoS — new OQ #9 / Risk #10; foundry-capacity thesis unchanged — conviction unchanged (high).
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: $500B MOU is a financing-layer inversion, not a CoWoS-demand print — conviction unchanged (high).
- [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]]: Samsung 2nm base-die send-fab extends its in-house die 4nm→2nm for HBM5/custom (2H28) — node-layer challenge to §Industry Context, does not unwind the SKH/MU TSMC base-die wins; HBM5 base-die duration is the open question — conviction unchanged (high).
- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: Feynman pulled forward onto A16 while Rubin ramps; AP7/AP8 + SoIC ~50k wpm YE27 supports Insight #1/#3; [1×] rumor, exclusivity/2028-volume-commit unconfirmed — conviction unchanged (high).
- [[Research/2026-08-15 - TSM NVDA - Microsoft Maia 300 TSMC - news]]: >300k Maia 300 / 2027 TSMC talks touch OQ #1 (CoWoS remainder after NVDA); opposite of Intel-18A LOW; HIGH-reaffirm unfired — [1×] rumor — conviction unchanged (high).
- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: SPIL $3.1B Douliu CoWoS 2028 supports Insight #1 OSAT-complement; not a named CoWoS-alternative LOW — conviction unchanged (high).
- Metrics synced: 19 figures updated across 10 sections (FMP quote/estimates/balance-sheet + web: TSMC IR July revenue, Meta/Microsoft prints). Price round-tripped the hyperscaler test — $374.67 trough (07-29) to ~$426, −11% off the $479 high — while big-4 2026 capex guides (~$655-685B) and July revenue +44.7% YoY raised estimates, leaving the $380-420 bull target overtaken at spot. Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-18
- [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]]: Taiwan converting TSMC-cluster tax receipts into defence / family / AI-infrastructure spend + NT$10,000 cash — Insight #2 silicon shield now has a Taipei-ledger leg; CLOSE (blockade) unfired, dir=watch — conviction unchanged (high).
- [[Research/2026-08-16 - Macro PJM - SemiAnalysis 12B Modeling Mistake - deep-dive]]: PJM RRS/backstop is US-ISO color, not a CoWoS or N2 print — conviction unchanged (high).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit (Gate 2 fail: conversion premium already in ~24x FY26E); Wei-era functional machine, not Chang hagiography. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]: US-HQ 75.64% + Arizona H1 profit recasts $265B as customer-pull; HQ ≠ wafer share — Arizona N2 / CLOSE mix unfired — conviction unchanged (high).
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: HBC is a named interposer-skip architecture (2027 first silicon, flow undisclosed) — LOW CoWoS-alternative **evidence-touched, not fired** — conviction unchanged (high).
- [[Research/2026-08-19 - TSM AVGO - TSPA Taiwan AI Five Tigers - news]]: product is a package-level system; industrial density is the moat; LOW packaging-constraint observable touched, no EMIB-T win — conviction unchanged (high).
- [[Research/2026-08-20 - TSM - TSPA US vs Taiwan Tech Podcasts - news]]: media-incentive colour only; no N2/CoWoS/GM/capex print — conviction unchanged (high).
- ⚡ Trigger hit: TSM → LOW “named production-scale CoWoS-alternative win” — evidence-touched via HBC + packaging-bottleneck migration, **not fired** (no production win). Flag-only; no /status.

### 2026-08-25
- [[Macro & Technology/AI Supply-Demand Considerations to 2030]]: cross-cutting supply/demand synthesis places packaging outside the binding-constraint set (CoWoS gap 20→10%; bottleneck relocated to HBM bits + energised power) — already in Bear #6 / Risk #9 / the 2026-08-21 CoWoS-alternative trigger-touch; advanced-node rents intact, marginal-negative only to the packaging-scarcity leg — conviction unchanged (high).

### 2026-08-27
- Cross-thesis signal via [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]]: MU/SKH must partner TSMC for logic-node HBM base die while Samsung uses in-house 4nm — supports TSM as the landlord for everyone who is not Samsung; not a CoWoS/GM/Arizona print — conviction unchanged (high).
- Cross-thesis signal via [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]]: Samsung Foundry PDK + 2027 thermocompression optical engines / 2029 turnkey CPO is COUPE competitor colour for Insight #4 — HIGH-reaffirm / LOW / CLOSE no-touch — conviction unchanged (high).

### 2026-09-01
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Global foundry market +29% Q2 on AI silicon; Samsung ~7%; CoWoS talks into 2027 already demand-constrained — share/scarcity corroboration, no GM/capex/Arizona print — conviction unchanged (high).

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Manufacturing layer (leading-edge wafer + advanced packaging) still short into 2027 on shipment clock — packaging slot gates finished accelerators — conviction unchanged (high).
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: Touched as N12 logic-base-die supplier into SKH HBM4 — packaging/foundry annuity unchanged — conviction unchanged (high).

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — Qualcomm + MediaTek Dimensity 9600 Pro + Apple A20 Pro converging on TSMC 2nm; soft leading-edge fill — not CoWoS annuity re-arm — conviction unchanged (high).

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap SiPh foundry — CPO value accrues inside TSM SoIC bonding slots not bare-wafer ASP; merchant PIC + Photonics-SOI scarcity through 2027 — conviction unchanged (high).
- [[Research/2026-10-04 - SPCX - Musk Confirms TSMC Terafab Talks - news]]: Soft — Musk confirms TSMC–Terafab Texas collab talks; Culpan most-likely own/operate colour; no disclosed node/capacity/timeline — soft foundry-ops adjacency only — conviction unchanged (high).
- [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]: Soft — Micron outsourcing HBM4E/NVHBM base die to TSMC (believed 3nm-class) vs HBM4 in-house; foundry logic-base-die wallet colour — conviction unchanged (high).

### 2026-10-05
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]]: Soft — CTS names allied foundries (TSMC/Intel/Samsung) as displaced-demand beneficiaries; SMIC 7nm yields weak spring 2026 — supports Industry #16 parallel-market read; no node/CoWoS print — conviction unchanged (high).

### 2026-10-06
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: Soft — IA ranks N5/N4P PDK best and N3P second (N3E/N3P regressions ~2 years ago mostly fixed); Cerebras parametric-yield issue called inherent to wafer-scale, not a TSMC fault — no node/CoWoS print — conviction unchanged (high).

### 2026-10-07
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]]: Goldman's forecasts line up with all three re-armed HIGH-reaffirm legs (FY26 42.0% >40%, Q3 GM 67.5% ≥66%, 2027 capex $85B ≥$70B) but they are forecasts — nothing fires before the 15 Oct print / Jan 2027 guide; OQ#3 (packaging vs logic capex split) answered differently — raise attributed to inflation + Texas; Risk #4 (US margin drag) lengthens as Texas spend precedes output; Insight #1 CoWoS figures (75k→130k wpm) look stale vs Goldman/UBS; MM Industry-Semis L2/#6 supported with an inflation-vs-volume qualifier — conviction unchanged (high).

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: low-signal — the Intel base-die evaluation is real but early; the PDK-switch cost the expert describes argues against a near-term move off TSMC for HBM4/4E base dies — no trigger — conviction unchanged (high).
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: Terafab two-way read — a TSMC role in a captive Musk fab is optionality (know-how / operations fees, deeper US presence) or a future competitor for Arizona capacity (Risk #4 US margin drag; Goldman's 10-07 "emerging competitor" framing is the counter-read); tape voted optionality (+1.13%); open: equity or know-how only? Watch 15 Oct — conviction unchanged (high).
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]]: context — wafers are one of the inputs repricing up (with DRAM, CCL, power chips) into the 15 Oct call; no trigger touched — conviction unchanged (high).
- [[Research/2026-10-08 - LRCX AMAT KLAC TSM - Morgan Stanley Lam GAA Era Winner PT 385 - analyst-report]]: context — WFE per wafer +~30% at N2 [1×] is the equipment-cost side of the 10-07 "capex raise is price on held wafers" read; nothing changes the capex guide before 15 Oct; no trigger — conviction unchanged (high).
- [[Research/2026-10-08 - SPCX INTC TSM - Musk Rejects TSMC Terafab Takeover Intel 14A Sublease - news]]: supports Goldman's 10-07 "emerging competitor" framing over the 10-05 "optionality" read — Musk demotes TSMC from potential operator to potential sublessee, so a large TSMC role at Terafab looks less likely; LOW leg (Intel 18A customers / CoWoS alternatives) not touched by 14A licensing — conviction unchanged (high).

### 2026-10-10
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]]: TSMC revenue +51% YoY AI-held; muted stock reaction = growth priced; Siemens EDA agentic RTL-to-GDSII on TSMC nodes = design-flow colour — conviction unchanged (high).

### 2026-10-13
- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]]: Intel ≤+20% / Qualcomm ~10% CPU price hikes explicitly tied to TSMC wafer + CoWoS costs (Panther Lake N3E GPU tiles) — pricing-power confirm — conviction unchanged (high).
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: TrendForce — record Q3 revenue guide $44.6–45.8B + 2026 budget $60–64B; Musk Terafab 'sublease if they want, nothing more' colour — conviction unchanged (high).

### 2026-10-14
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]]: TSMC founding seat at AMAT EPIC; Wei frames it as beyond-2nm early access to equipment for new architectures, low-resistance wiring and advanced packaging — conviction unchanged (high): supplier-ecosystem colour.

### 2026-10-16
- [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]]: Q3 GM 66.4% clears the ≥66% leg on N2-ramp dilution, FY26 ~44%, Q4 $52.3–54.3B, extra Tainan N3 fab, N2 >2× in 2027, 5x-reticle CoWoS sole-source + EMIB-T backup, no secondary wafer market; HIGH-reaffirm 2/3 (2027 capex pending) — conviction unchanged (high).
- [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]]: Wei — Texas under evaluation, Terafab capacity "in discussion", "the fab has to be run by TSMC"; optionality on a faster second US site at a wider overseas-margin cost; no trigger — conviction unchanged (high).
- [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]]: TSMC named among five 300 mm SiPh foundries where the Advantest/FormFactor TRITON cell runs volume; COUPE-adjacent colour, no sizing — conviction unchanged (high).

### 2026-10-17
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: Semi Doped recap of Q3 (revenue +51%, net income +69%, FY26 growth raised to 44% → HIGH-reaffirm '>40%' leg stays on track) plus Terafab 'has got to be run by TSMC'; ASML's first-ever EUV price rises are a cost TSMC passes through (October CPU price-wave precedent), so the GM LOW leg is untouched — conviction unchanged (high): confirmatory, low-signal vs the 16 Oct transcript note.

### 2026-10-18
- [[Research/2026-10-16 - TSM AMAT LRCX KLAC NVDA 000660 - Vocus TSMC Q3 Broker Views Capex Band and 2028 EPS Dispersion - deep-dive]]: post-call brokers cut GM while raising revenue; 2028 EPS NT$165–217; overseas dilution 3–4pp → Insight #5 blended-margin half contested, Bear #4 toward base case; HIGH-reaffirm ≥$70B leg not testable (street $80–90B) — conviction unchanged (high).
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: MS Tier-1 compute incl. TSMC (OW NT$3,088); foundry mid-to-late cycle — supportive, low delta — conviction unchanged (high).

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: Arizona Fab 2 construction complete → tool-in; UBS top-of-band $105B 2028 capex (~1.7x 2026's ~$62B, part EUV price) directionally supports but HIGH-reaffirm leg 'First 2027 capex guide (Jan 2027) ≥$70B' stays pending; Taiwan AI-chip export curb touches no LOW leg — conviction unchanged (high).
- [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]]: NVHBM adds a TSMC N3 logic die to every custom HBM stack across Samsung/SK hynix/Micron (Samsung's first HBM-stage work with TSMC), landing on the Fab 18/Arizona F2/Kumamoto F2 N3 adds; Samsung SF2 overflow validation is the competitive check; HIGH-reaffirm and LOW legs untouched — conviction unchanged (high).
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]]: TSMC Q3 cited as demand-side rebuttal to neocloud credit stress — no new TSM data — conviction unchanged (high).
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]: ~1.5 GW Google TPUs financed; foundry not named — read-through only; LOW CoWoS-alternative leg untouched — conviction unchanged (high).

### 2026-10-20
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]]: UBS names CoWoS throughput as the core 2027 HBM risk → CoWoS stays the gate — conviction unchanged (high).
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]]: Terafab volume fab reportedly runs Intel 14A (mid-2030), in tension with Wei's 'TSMC must run it'; operator question left live — conviction unchanged (high).
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]: TPU v9 adopts Intel EMIB-T (45–50% substrate yield), small CoWoS content loss on one program — conviction unchanged (high).

### 2026-10-21
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]]: N3 named co-binding with HBM; CoWoS sized to front-end wafers; 6.6 GW of shells short of silicon raises the 2027 capex incentive → supportive input to HIGH-reaffirm leg 3 (2027 capex ≥$70B in January), not fired — conviction unchanged (high).
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — 3Q26 $46.7B (+41% YoY), 4Q guide $52.3–54.3B, 3 new 3nm fabs, Maia 300 on 2nm [1×: TrendForce]; confirms the 16 Oct note — conviction unchanged (high).

### 2026-10-23
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: Qualcomm evaluating Samsung 2nm and Samsung modems moving to 2nm is the first named high-volume mobile challenge to flagship SoC share — evaluation, not a win, so LOW legs not touched (new Outstanding Question added); Kaohsiung accident is a construction suspension, not a fab delay as reported — conviction unchanged (high).

### 2026-10-25
- [[Research/2026-10-22 - SPCX NVDA TSM - Taiwan Semiconductor Wants In on SpaceX Terafab Only If It Runs the Fab - news]]: Wei insists Terafab 'must be run by TSMC'; Q3 66.4% GM, HPC 68% of revenue; TSM −3.05% 22 Oct — conviction unchanged.

### 2026-10-26
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]: weak match — substrates flagged as a supply chokepoint alongside CoWoS; no TSMC data — conviction unchanged (high).

### 2026-10-28
- [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]]: 'Another round' of 10–20% CoWoS increases reported (unconfirmed); thesis already models the 20% 2026 CoWoS increase — do NOT double count until confirmed incremental; 2027 wafer increase 3–6% vs 5–10% unsettled; no trigger — conviction unchanged (high).

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: CoWoS up to +20% [1×: TrendForce] supports the pricing-power Insight; Vik's condition names EMIB-T yield as the variable that caps it (Anthropic S-1 lists TSMC concentration as a material risk) — HIGH-reaffirm framework untouched — conviction unchanged (high).
- [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]]: weak match — KLA: leading-edge logic investment at 2nm/3nm and first 1.4nm in 2027 (consistent with ASM) — conviction unchanged.

### 2026-10-31
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]]: interposer area grows with total die area (fewer per wafer at 4×+ reticle) vs EMIB panel-scalable → challenges durability of +20% CoWoS pricing at the largest packages, not share (Insight #1 / Risk #6); TSMC CoPoS answers the base-size critique and Mahajan does not address it — conviction unchanged (high).

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: TSMC near buying two used AUO display fabs for CoWoS on top of AP7/AP8 — buying floor space rather than waiting for greenfield; supports the pricing-power insight and the 28 Oct CoWoS price-rise report. LOW leg (CoWoS-alternative win) moves the other way; no trigger fires — conviction unchanged (high).

### 2026-11-07
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: Texas dual-fab / Shalun 1nm Industry Chatter only (TSMC would not comment) — not capex-guide evidence; HIGH-reaffirm/LOW not touched — conviction unchanged.
- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]]: Nvidia-requested 3D DRAM planning (Hsu Kuo-chin) — long-dated foundry-into-DRAM optionality; zero capacity/timeline disclosed — conviction unchanged (high).

### 2026-11-08
- [[Research/2026-11-08 - 000660 NVDA - TSMC Denies Exploring 3D DRAM at Nvidia Request - news]]: Spokesperson: focuses on dedicated IC foundry / trusted logic-IC capacity provider — Tom's Hardware frames this as a denial of The Information's 3D DRAM-at-Nvidia-request leak; 3D DRAM is years from viability and requires planar DRAM TSMC does not have — long-dated optionality marked down; leak not retracted — conviction unchanged (high).
- [[Research/2026-11-08 - LRCX - Lam Research 25 Billion Buyback Authorization - news]]: Lam $25B buyback after Thursday's chip rout (SOX −12.3%) — peer WFE capital-return tape, not a TSMC tool-order or WFE-demand print — conviction unchanged (high).

### 2026-11-09
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]: Avicena builds on TSMC N12 and co-develops silicon PDs and IO-squared with TSMC, a small instance of TSMC sitting under whichever optical-interconnect architecture wins; low materiality — conviction unchanged (high).
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]: TSMC is paid on every HBM base-die path the author draws; named bypasses (Google EMIB-T, SPHBM4, Samsung 2nm I/O die) sit on the non-Nvidia side — supports the base-die foundry expansion paragraph; no trigger touched — conviction unchanged (high).

### 2026-11-11
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]]: October NT$586.89B runs ~2% above the high-end Q4 monthly pace [est.]; 10M +43.3% vs ~44% FY guide. HIGH-reaffirm leg FY26 >40% USD growth tracking (NT$ basis; closes on Jan print), 2027 capex ≥$70B pending — not fired. Rapidus SRAM slip supports the no-second-source insight — conviction unchanged (high).
- [[Research/2026-11-11 - NBIS SPCX NVDA 000660 - Anthropic Sets IPO Price Range 70 to 78 Implied Valuation 1p404 Trillion - news]]: TSMC is one of seven Class N buyers of Anthropic stock at the IPO price — amount now set by the board (up to US$500M) — conviction unchanged (high).
- [[Research/2026-11-11 - TSM AMAT LRCX KLAC NVDA 000660 - TSMC Board 40.9B Capex Appropriations Anthropic OpenAI Investments - news]]: ~US$40.93B appropriation is not a capex guide (includes 2027 R&D/sustaining) — 2027 ≥$70B HIGH-reaffirm leg NOT touched; Q3 NI NT$763.06B, dividend NT$9.0; up to US$1.5B equity program (Anthropic, OpenAI, strategic vehicle) mildly challenges the adversary 'new-venture capital destruction' line — conviction unchanged (high).
- [[Research/2026-11-11 - SPCX 000660 SNDK LRCX - Terafab Targets 1M Wafers Month 700k Memory DRAM HBM - news]]: Terafab restates TSMC talks with Musk keeping operational control — nothing new vs 2026-10-16 — conviction unchanged (high).

### 2026-11-12
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]]: Supports the no-second-source monopoly-rent framing; appropriations are not the 2027 capex guide, so the ≥$70B HIGH-reaffirm leg stays pending to January — conviction unchanged (high).

### 2026-11-13
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]]: Exit 'really bad for Nvidia supply chain' is a question about Nvidia-end demand-pull intensity on Taiwan suppliers; TSMC pricing power and triggers not touched — low signal, conviction unchanged (high).
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]]: Designer share shifts stay inside the advanced-node ecosystem, so TSMC is the most insulated layer; caveat is CoWoS mix/qualification flow; faster diversification lowers the NVDA+AAPL concentration the CLOSE clause tracks; no leg touched — supportive, conviction unchanged (high).

### 2026-11-15
- [[Research/2026-11-14 - NVDA TSM 000660 AMD INTC - SEMIVISION McDonalds Needs a Great Manager NVIDIA Needs a Leader Who Can See the Future - deep-dive]]: TSMC named only as a roadmap-dependent supplier whose capacity plans lean on Nvidia's roadmap credibility, repeating the 12 Nov SEMIVISION / SemiAnalysis framing; no trigger touched, not an independent second source — low signal, conviction unchanged.

### 2026-11-17
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]: Captive CoWoS capacity (Xintec) and ASE's third capex raise support the packaging-shortage view; Kuo EMIB-T chatter re-touches the LOW CoWoS-alternative leg (unconfirmed) — unchanged.
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: Google moving to direct TSMC coordination after 2030 — unchanged (mildly supportive).

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: 2027 price-notice rumour supports pricing power; BIS foundry-path narrowing and Altman's double-booked-capacity warning add a planning risk; Bull + Risks bullets — mixed, conviction unchanged.

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: TSMC credit-limit chatter (unconfirmed) and Kinsus/SPIL Nvidia-funded substrate/packaging expansion (to 2H27 / mid-2029) — low signal, conviction unchanged (high).
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]: If Apple's DC SoC adopts TSMC optical packaging at volume, Apple becomes a validation customer for TSMC's SiPh/CPO platform; undated — unchanged (mildly supportive).
- Cross-thesis signal via [[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]: 'no second at the packaging layer' assumption contradicted at the margin by Nvidia-funded SPIL interposer/assembly capacity (mid-2029) — Risks bullet; LOW-leg touch, not fired. Review §Risks/§Bear Case — weakened (packaging monopoly), conviction unchanged (high).
- [[Research/2026-11-19 - TSM NVDA NBIS 2454 - TSMC Reportedly Setting Credit Limits for AI Customers - news]]: credit limits and prepay show TSMC pushing working-capital risk down the stack — Risks bullet offset — strengthened (pricing power), conviction unchanged.
- [[Research/2026-11-19 - NVDA AVGO AMD MU TSM - Anthropic Sets 70-78 IPO Range Targets 1.02T Valuation - news]]: TSMC $0.5B into Anthropic's IPO placement — Related Research only — unchanged.

### 2026-11-20
- Cross-thesis signal via [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: 'no second at the packaging layer' assumption contradicted at the margin by Microsoft's announced EMIB use for Azure silicon — Risks bullet; LOW legs (CoWoS-alternative, Intel 18A 2+ customers) touched, not fired. Review §Risks/§Bear Case — weakened (mild), conviction unchanged (high).
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]: MS 2027 WFE at TSMC ~$47.9B (+53%) and advanced logic ~$92B in 2028 — context for the pending capex leg (first 2027 guide ≥$70B) — unchanged.
- [[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]]: China ≤16nm halt and KYC sweep; smartphone orders a timing risk, Chinese AI designs lost — Risks bullet — weakened (mild, China); conviction unchanged (high).

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: TSMC/Samsung China shipments wait for licences; Google EMIB-T yield chatter (unconfirmed) touches the CoWoS-alternative LOW leg in TSMC's favour, not fired — Risks bullet — unchanged; conviction unchanged (high).
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]: eligibility-based allocation favours compliance-ready buyers (pricing power) with a reallocation lag at affected nodes; framing, no data — same Risks bullet — strengthened (mild, customer selection); conviction unchanged (high).

### 2026-11-22
- [[Research/2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news]]: rule mechanics confirm bounded direct exposure but add ongoing KYC cost and phone-chip licence timing risk; no LOW leg touched — Risks bullet — weakened (mild, compliance); conviction unchanged (high).

### 2026-11-23
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]]: Vik credits TSMC's capex conservatism and willingness to cede advanced-packaging overflow as the glut-preventer — supports durability but sits in tension with the HIGH-reaffirm leg (Jan 2027 capex ≥$70B) and Insight #1's CoWoS-annuity framing; opinion, no numbers, nothing fired — Related Research only — unchanged; conviction unchanged (high).

### 2026-11-24
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]], [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]], [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]: CPO volume cannot outgrow TSMC/SPIL capacity; no-cancellation comment; Taiwan-centric SiPh qualification — Related Research only — strengthened (mild, monopoly durability); conviction unchanged (high).

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: Texas 2nm filing is an option, not a commitment; +10% limit-up is Nvidia read-through; no trigger touched — Catalysts — unchanged; conviction unchanged (high).
- [[Research/2026-11-25 - NVDA TSM 000660 - SEMIVISION Is Jensen Huang Worth 2 Trillion Trust Is the AI Industrys Most Valuable Asset - deep-dive]]: low-signal mention — Related Research only — unchanged; conviction unchanged (high).
- [[Research/2026-11-25 - NVDA - Nvidia Board Unanimously Reinstates Jensen Huang as CEO After Trump Intervention - news]]: Huang reinstatement removes the Nvidia key-person tail for the AI-capex chain, but governance is now tied to Washington; no TSMC figure — Related Research only — unchanged; conviction unchanged (high).

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: chatter has Nvidia CoWoS demand +57% to ~1.22M wafers in 2027 with its share of TSMC CoWoS falling to 45.6% from 53.4% (customer-mix shift, not a CoWoS alternative); FC-BGA tool lead times ~30 months — Related Research only — unchanged; CoWoS-alternative LOW leg not touched; conviction unchanged (high).

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: TSMC 75% of 3Q26 pure-play foundry revenue [1×: Counterpoint]; GUC cannot cover large customers even with a bigger 2027 N3 allocation (Google Axion, Microsoft ahead of Tesla AI5); Nomura CoWoS +80% 2027 [1×: AASTOCKS] — N3 rationed by margin, supports pricing power — conviction unchanged.
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]]: Cross-thesis signal: "TSMC is the CoWoS gate" assumption contradicted at the margin — Nvidia signed SPIL-direct (not via TSMC) to triple SPIL Taiwan advanced packaging by mid-2029 plus CPO assembly; contracted intent, no wafer figure. Review §Risks (SPIL line) — conviction unchanged (high).

### 2026-11-29
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]]: DIGITIMES 2027 CoWoS demand ~2.165M wafers at 85.8% TSMC share vs Nomura ~1.81M capacity (~355k gap [est.]) — supports CoWoS pricing power (20% hike read, credit-limit rationing); EMIB-M 1H27 / PiFO 2H27 / EMIB-T 1H28 date the marginal erosion of a peak 2027 share — conviction unchanged (high).
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]]: TPU v10t: TSMC keeps the compute die (N2→A14) but cedes packaging to Intel EMIB-T for a second Google generation — mild packaging-share leak; conviction unchanged (high).

### 2026-11-30
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]]: Samsung pitches 2nm as a second source for Graviton 6 / Axion 3 because TSMC leading-edge capacity is 'fully committed' — demand corroboration now, partial share-leak risk ~2028 if Samsung yields ramp — conviction unchanged (high).

### 2026-12-02
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$2.21T→~$1.96T (-11.2%, price $378.32). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 3 locations in 3 sections (all via refreshed Key Metrics table). Largest: Market Cap / Stock Price reconciled across 3 locations. Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: HBM makers reserving TSMC logic for HBM4 base dies, Trainium capped by 3nm supply, Samsung 4nm filled by its own base dies — supports pricing power — conviction unchanged (high).
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]]: Supportive on CPO lead and interposer outsourcing as GM defence vs 3–4pt overseas drag; mild challenge from TSMC→GF photonics design moves `[1×: field]` to default capture of the SiPh foundry layer — conviction unchanged (high).
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: TSMC 3nm as possible NVHBM base-die maker; Samsung pulls Taylor fab 2 to 2030 — supportive — conviction unchanged (high).
- [[Research/2026-12-04 - LRCX AMAT KLAC 000660 DRAM - Semi Doped Why The MATCH Act Could Help Build Chinas ASML - video-transcript]]: SMIC capped ~5nm with a cost penalty at 7/5nm matches the metal-pitch teardown — confirms priors, low signal — conviction unchanged (high).
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Intel 9x-reticle packaging lead challenges the 'TSMC leads every packaging step' assumption; AWS no second foundry and possible TPU move from Intel support wafers — mixed — conviction unchanged (high).
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]]: 'No more wafers' plus possible second 2027 price hike `[chatter]` support pricing; −5.31% day shows TSMC trades on Nvidia governance news — supportive with contagion — conviction unchanged (high).
- [[Research/2026-12-08 - 000660 285A NVDA - SK Hynix Drops NY Fab Plans - news]]: Arizona $100B is a relabel, not new capex; Nvidia concentration applies — low signal — conviction unchanged (high).
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]]: Ayar Labs–MediaTek tape-out on COUPE supports a merchant CPO path on TSMC photonics regardless of vendor — mildly supportive — conviction unchanged (high).

### 2026-12-09
- TSMC Q3 results: repriced ADR earnings and retained the distinction between annual capex guidance and a multi-year commitment — conviction unchanged; see the revised case and catalyst assessment.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: Chinese automotive pause and a possible Q1 2027 unlicensed wafer-start freeze are a small negative falling mostly on design-service partners; supports Industry - Semiconductors #16 rather than any TSM trigger — new Risks bullet — conviction unchanged.
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]]: SK hynix deepens Taiwan R&D around the TSMC HBM4 logic base die — reinforces the base-die revenue stream already in the thesis; low signal — conviction unchanged (high).

### 2026-12-12
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]]: Amazon reportedly keeps Trainium4 (2H27) at TSMC — removes a foundry-switch question and adds to the leading-edge custom-silicon leg — conviction unchanged.

### 2026-12-21
- [[Research/2026-12-21 - 000660 SK Hynix - HBM Triples in 2027 as Sold-Out Micron Leaves Overflow - News]]: NVHBM base-die demand on 3nm adds to the HBM base-die stream; November revenue +63.5% YoY — augmented target — conviction unchanged.
- [[Research/2026-12-21 - 000660 SK Hynix - Huawei Targets Over 2 Million AI Chips in 2027 but Memory Shortage Threatens Goal - News]]: Suspension of some Chinese designs pending export-rule review is a compliance and lost-design consideration, not a demand signal — augmented target — conviction unchanged.

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: CoWoS seen supply-constrained through 2028 even at 260,000 units a month — conviction unchanged.

### 2026-12-29
- Regional re-underwrite: Texas commitments and second packaging routes raise the US$121bn profit hurdle’s execution risk — conviction weakened, high rating referred for review.
- [[Research/2026-12-29 - 000660 - Nvidia HBM to Take More EUV Capacity Than Logic by Q2 2027 - news]]: §Risks HBM constraint adds shared EUV constraint; Epoch AI estimates Nvidia HBM will use more EUV capacity than Nvidia logic by Q2 2027 [1×: tomshardware.com] [est.] — conviction unchanged (high); modelled estimate only.

### 2026-12-30
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]]: §Bear Case: falling GPU rents are an early downstream warning as expanded CoWoS capacity reaches the market. — conviction unchanged: no order cancellations reported (high).
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]]: §Bull Case, §Bear Case: IDC expects TSMC 3nm to remain overloaded through 2028 while OSAT packaging and Intel EMIB-T expand [web: eetasia.com]. — conviction strengthened: advanced-node scarcity supports pricing; alternative packaging remains secondary (high).

### 2026-12-31
- Numbers refresh: 1 metrics updated (1 FMP), 0 material. Largest Δ: Gross Margin 66.4%→65.8% (-0.55pp). Snapshot: [[_Archive/Snapshots/TSM - Taiwan Semiconductor (pre-numbers 20261231-013433)]]
- [[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]]: §Industry Context, §Bull Case: SoIC positions TSMC to capture integration margin on DRAM stacked onto GPUs. — conviction unchanged: SK hynix may instead build its own bonding line (high).

### 2027-01-01
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]: §Bull Case: advanced optical DSP waits extend as far as the end of 2028 — conviction unchanged: the evidence does not change the central investment case (high).
