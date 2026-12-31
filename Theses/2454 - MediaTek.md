---
publish: true
date: 2026-08-04
tags: [thesis, semiconductors, custom-silicon, mobile-soc, 2454]
status: draft
conviction: medium
sector: Custom Silicon & Networking Semiconductors
ticker: 2454
source: MediaTek Q2 2026 earnings (2026-07-31) + web research (TrendForce, SemiAnalysis, Digitimes, companiesmarketcap); internal synthesis with [[Macro & Technology/Sustainability of AI Capex]]
key_metrics_last_refreshed: 2026-12-31
---

# 2454 - MediaTek

## Summary

MediaTek has [confirmed a second ASIC customer outside China](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=8), with design work under way and first revenue expected in 2028, separately from a second generation at the lead account. The profitability question has shifted: management expects the new business to dilute gross margin while lifting operating margin, but [NT$71.2bn of additional work in progress since December 2025](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=24) shows how much capital a fabless designer can absorb before the customer pays. At NT$3,475 (FMP, 28 December), 22.4× [2027 forecast EPS](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/finances/), we need both the first programme to convert into cash and the rest of the business to recover.

## Key Non-consensus Insights

[Google’s 8tx uses 8t silicon for confidential inference, whereas 8i Max combines two 8i chips](https://cloud.google.com/blog/topics/ai-infrastructure/tpu-8tx-and-tpu-8i-max). [Counterpoint](https://counterpointresearch.com/en/insights/MediaTek-to-Contribute-1-in-4-AI-ASIC-Server-Compute-Shipments-in-2028) and [ToAlpha’s supplier checks](https://toalpha.tw/reports/toalpha-ai-chip-roadmaps-20261116-en.pdf#page=6) favour MediaTek supplying the 8t input/output die (‘Zebrafish’), reversing the earlier 8i attribution; Google has not named the design partners. Thus a shift to inference can help MediaTek on 8tx and bypass it on 8i Max, which makes each platform’s component allocation more useful than the proportion of total AI spending devoted to inference.

- A buyer commissioning its own compute die can procure memory directly and pay the implementation partner for a much narrower service. [KGI’s account](https://www.kgi.com.hk/zh-cn/-/media/files/kgishk/research-reports/tw-reports/semiconductor-sector_20261110_tc.pdf#page=15) assigns MediaTek the I/O die, packaging integration and production management. If that split holds, revenue leaving [[Theses/AVGO - Broadcom]] need not reappear at MediaTek; bypassing the reseller’s markup also need not lower what [[Theses/000660 - SK Hynix]] receives for a stack of memory.
- On the [Q4 planning assumptions](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=4), US$2.5bn of accelerator sales equates to NT$79.25bn, 36.7% of the NT$215.95bn group midpoint. Holding the rest of the business at 46.3% gross margin implies 42.8% for the accelerator at 45% group margin. If the rest earns 45% or 48%, the same calculation gives 45.0% or 39.8%; management also flagged price changes outside data centres, so the residual cannot establish a programme margin.
- At the same midpoints, a 26% expense ratio implies NT$41.0bn operating profit and a 19% margin, up from 16.1% in Q3 despite lower gross margin. [David Ku’s expectation of above 20% group operating margin in 2027](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=12) is plausible if the engineering work is reusable; the [current estimate](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/finances/) of 22.5% needs another 2½ points over that threshold.
- A buyer looking to reduce the cost of each deployed chip can favour a second supplier during the slowdown considered in [[Macro & Technology/Sustainability of AI Capex]], but the economics depend on whether the supplier also has to fund that buyer’s purchase. [Ku said he would consider vendor financing](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=12); we assign no existing customer loan from that remark.

## Outstanding Questions

1. How much work belongs to the second customer? [Ku separately confirmed a new buyer](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=8) and a 2028 revenue window, while the lead account’s second generation targets volume in Q1 2028. We need the identity or customer class, order commitments, manufacturing timetable and exposure to cancellation before counting the programme as a signed hyperscaler anchor.
2. Does a second production ramp reuse the high-speed interfaces, optical engines and packaging work paid for by the first, or require the next set of customer-specific engineering costs and supplier deposits? Compare R&D, operating cash and delivery times with each successive programme.
3. Which party buys high-bandwidth memory, reserves packaging capacity and bears the cost of failed units? Only a consistent bill of materials and contract scope permit a gross-margin comparison with a turnkey vendor.
4. Does a weaker mobile market conceal lost customer share? Compare flagship launches and units shipped by the same OEM with MediaTek’s own revenue before attributing a revenue decline to in-house designs.
5. What is a TPU unit for the 15% test? Record packaged accelerator shipments and underlying compute dies separately. [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]] describes two 8i chips on one package; the extra die is not evidence of additional MediaTek content.

## Business Model & Product Description

MediaTek sells standard processors into many phones and connected devices and also supplies customer-specific chips. The former can spread development costs over a broad set of models, whereas for a bespoke accelerator one customer’s delivery date determines when completed silicon becomes an invoice. [September accounts, note 9](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=67) confirm that several suppliers require prepayments to reserve capacity; the filing does not allocate these commitments to individual customers.

| [Q3 revenue group](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=3) | Share | YoY | What changed |
|---|---:|---:|---|
| Mobile Phone | 37% | −17% | Down 1% sequentially; flagship parts including the first 2nm Dimensity 9600 Pro outperformed. |
| Smart Edge Platforms | 58% | +63% | New 5G thin modem, AI tablets, PCs and automotive cockpits; TV revenue benefited from higher DRAM content. |
| Power IC | 5% | +18% | Data-centre component share gains. |

The three groups exhaust reported sales. Management [started shipping its first accelerator in September](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=2) without providing a standalone Q3 margin, so we neither add it as a fourth revenue stream nor attribute the entire Smart Edge increase to custom chips. The [N1X-based RTX Spark became available in October](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=3) and Samsung selected Dimensity for a third tablet generation, giving the non-accelerator business two identifiable sources of growth to test against the mobile decline.

[Work in progress](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=24) rose from NT$46.9bn at December 2025 to NT$118.1bn at September 2026, representing 83% of the NT$86.3bn increase in total inventory. Finished goods rose by NT$9.7bn. This distinction matters: most of the build was still moving through production, so an adverse read needs evidence of stalled completion, rejected packages or a failure to collect after delivery.

## Industry Context

The contest in [[Sectors/Custom Silicon & Networking Semiconductors]] is partly over which tasks customers still buy together. Designing an input/output die gives MediaTek access to the programme; controlling a reusable high-speed link or qualified package would give it a stronger claim on the next generation. Quoted prices per chip are of little use when one supplier invoices the memory and the other does not.

| Evidence | What it supports | What remains open |
|---|---|---|
| [MediaTek and Ayar Labs, 2 December](https://www.mediatek.com/press-room/ayar-labs-and-mediatek-collaborate-to-tape-out-portfolio-of-optical-engines-on-tsmcs-coupe-platform) | Joint optical-engine designs released to manufacturing on TSMC’s COUPE platform | Customer evaluation, production volume and revenue; a credible competitor in the optical integration work pursued by [[Theses/MRVL - Marvell Technology]], without evidence of a lost Marvell order |
| [Nvidia, 31 August](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-MediaTek-Deepen-Long-Standing-Partnership-to-Build-AI-Edge-to-Cloud-Computing-Platforms/) | NVLink Fusion and rack integration partnership; US$3.5bn invested in convertible bonds | A route to market rather than identification of the second buyer |
| [September filing, pp. 39–40](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=39) | US$3.9bn zero-coupon issue with [Nvidia and Alphabet participating](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=2), NT$123.41bn principal, original conversion price NT$4,513.75 | About 27.3m shares, or 1.7% of the September ex-treasury count, at original terms if fully converted; no automatic dilution at today’s price |

## Key Metrics

### 28 December 2026 close, trailing accounts to 30 September

The gross margin below covers mobile, smart edge, power management and data centre work together. There is no separately disclosed accelerator gross margin.

| Metric | Value | Notes |
|---|---:|---|
| Stock Price | NT$3,720 | FMP [local close](https://finance.yahoo.com/quote/2454.TW/history/), 28 December 2026 (2454.TW) |
| Market Cap | ~NT$5.94tn | NT$3,475 ([28 December close](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/quotes/)) × ~1.597bn shares after deducting the subsidiary’s 7.794m [treasury shares](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=43) from the 1.605bn issued at September. |
| EV/Revenue | 9.42× TTM | ~NT$5.44tn EV including [September](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=5) borrowings and carrying value of bonds of NT$153.3bn, NT$8.8bn non-controlling interests, less NT$269.1bn cash; excludes leases and investment holdings. |
| Revenue Growth | +12.3% YoY | [Q3](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Financial%20Statements.pdf) sales NT$168.06bn, +10.4% QoQ; nine months +5.3%. [November](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Monthly%20Reports/2026/Monthly%20Sales%20Revenue%20November%2c%202026.pdf) +52.48% YoY, January–November +9.40%. |
| Gross Margin | 46.3% Q3 | TTM 46.2%, on NT$286.5bn gross profit / NT$619.6bn sales. Q4 group guidance 45% ±1.5pp. |
| Operating Margin | 16.1% Q3 | TTM 15.3%, NT$94.7bn operating profit; nine months to September operating profit −10.7% YoY. |
| FCF Yield | 0.66% TTM | NT$66.86bn CFO less NT$26.49bn equipment and NT$13.12bn intangible purchases. [FY25](https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/Quarterly%20Earnings%20Release/2025/Quarterly%20Earnings%20Release-2025Q4/Financial%20Statements.pdf#page=4) plus [9M26 less 9M25](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Financial%20Statements.pdf#page=4). |
| P/E | 55.9× TTM / 22.4× 2027E | Equity / NT$99.30bn TTM attributable profit; NT$3,475 / [NT$155.4 forecast EPS](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/finances/), an analyst estimate. |

[The first nine months](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=8) already absorbed NT$21.85bn of equipment purchases, more than the NT$20.26bn calendar 2026 capex estimate on the [valuation service](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/finances/). We would reconcile the definition and date before using a forecast cash yield from the same series. At a given operating margin, a buyer funding the wafer deposit can raise the designer’s return on capital even if the designer recognises less pass-through revenue.

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]. Gate 1 passes (custom silicon, Dimensity, AI PCs, automotive is a high-frequency optionality feed); Gate 2 fails: ~56× trailing attributable earnings already reflects substantial growth. Conversion capacity is not the mispriced variable; grade the name on [G-13]/[G-7]. [MC-2] 114 AR (print 2026-02-28): founder-chairman Ming-Kai Tsai 2.61% plus spouse 2.45%; CEO Rick Tsai 0.05%; Board-adopted 2022 exec ownership guidelines; 2025 named-manager pay NT$2.20B (2.09% of NI) with RSA vesting on TW50 relative TSR (25–40%), revenue growth 7–12%, operating margin 15–18%: operating metrics, not ROIC or ASIC product-volume; 2025–26 share-count increases coincide with RSA vesting, not clustered open-market buys. [MC-7] 22,869 employees YE2025 (R&D 20,123), product/functional at ~4× the matrix scaling heuristic; 1 Aug 2026 VPs Mingxi Fan (ex-Qualcomm) and Ankireddy Nalamalpu (ex-Intel DC/AI Fellow) are talent import into data-center, not a §4 org-regime pivot. [MC-6]/[G-10]: 7.5-year average tenure and 5.2% 2024 global turnover do not beat the entropy / new-venture-destruction base rate on a second-source ASIC book the price already owns. Swing variable: RSA adding ASIC-GM or product-volume metrics, and P&L ownership for the 2026 ASIC hires, only if the multiple compresses and Gate 2 re-opens.

## Bull Case

If the [2027 analyst estimate of NT$155.4 EPS](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/finances/) proves attainable and a second buyer commits to production, 30× that figure gives NT$4,662, 34% above the December close before discounting. The operating case is that serial interface and packaging engineering from the first programme can serve the next buyer at little additional cost; cash receipts have to follow deliveries for the return on that work to warrant the assumed multiple.

## Bear Case

At [2027 sales estimates of NT$1,198bn](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/finances/), even US$16bn from the first accelerator programme at the [Q4 planning rate of NT$31.7](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=4) leaves NT$690bn for everything else. Deducting just the US$2.5bn Q4 programme target from the NT$686.5bn 2026 group analyst estimate leaves at most NT$607.3bn for the rest, so meeting both programme targets still requires at least 13.7% growth elsewhere at constant assumed exchange rates. Smart Edge can supply that growth, but a strong December quarter in accelerators cannot by itself establish it.

By September the group had [generated NT$2.34bn of operating cash in nine months versus NT$98.27bn a year earlier](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=8), with inventory absorbing NT$86.41bn. Net bond proceeds of NT$122.80bn sit in financing cash flow. If the deployment slowdown considered in [[Macro & Technology/Sustainability of AI Capex]] leaves MediaTek financing finished stock and customer receivables as well, even a higher reported operating margin can coincide with poor returns.

At 30× earnings, NT$3,475 requires NT$115.83 EPS; if the market instead pays 20× and earnings reach only that level, the implied NT$2,317 is 33% below the December close. Both are sensitivities to earnings and the multiple rather than forecasts.
- **'Sole TPU v9/v10 partner' is not settled, and the partner's scope shrinks over time (added 2026-11-17).** Damnang's accounts say the v9/v10 design split is still under discussion and Broadcom keeps existing supply, contradicting Kuo's sole-partner read. Google also plans to coordinate directly with TSMC after 2030 and to add Marvell and AMD beyond TPU 10 [1×: Damnang industry accounts]. He restates the ~$16B 2027 first-program figure and a 1Q28 second project, but warns that reported ASIC revenue can be inflated by HBM pass-through. Touches the LOW leg (MediaTek share of 2027 TPU units below ~15%) without tripping it ([[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]).

## Catalysts

- January 2027 monthly release: [October NT$55.026bn](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Monthly%20Reports/2026/Monthly%20Sales%20Revenue%20October%2C%202026.pdf) plus [November NT$71.505bn](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Monthly%20Reports/2026/Monthly%20Sales%20Revenue%20November%2c%202026.pdf) leaves NT$83.57–95.27bn required in December to reach Q4 guidance, a 16.9–33.2% sequential increase even after November sales rose 52.5% year on year. The [NT$686.5bn year-end analyst estimate](https://www.marketscreener.com/quote/stock/MEDIATEK-INC-6495333/finances/) would require about NT$90.6bn, 27% more than November. Meeting the group range would not establish what the accelerator contributed.
- At the Q4 results, compare gross margin with 43.5–46.5%, the expense ratio with 24–28%, and cash receipts with the drawdown in unfinished inventory. Ask whether customer commitments cover the next allocation of packaging capacity.
- The [CFO excluded China as the origin of the new customer](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=10). Keep the earlier ByteDance report separate unless independently confirmed; contracted volume at the new account would matter more than the first programme’s next chip announcement.
- **2027–28 (Bernstein, single broker):** Google custom-silicon revenue $16B in 2027 and $44B in 2028 (65% of total); 2026 custom-ASIC target lifted $2.0B → $2.5B; TPU v10 final vendor shortlist; Bernstein PT NT$6,520 ([[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]). (+)

## Risks

- An accelerator sold at a lower gross margin can still contribute more operating profit per sales dollar if MediaTek has already incurred the design costs. The impairment risk is additional engineering and working capital that are specific to a single buyer.
- A second confirmed development customer does little to diversify the 2027 revenue base if that customer begins paying in 2028. A delay at the first account would lower shipments while the company still incurs costs on both.
- Handset unit pressure, the cost of memory and an OEM deciding to design its own processor are separate risks. Each lost high-end design spreads fixed mobile R&D over fewer units and can leave MediaTek funding more custom-chip work from external capital.
- Arm royalties and advanced packaging allocations compete with the designer for the economic benefit of a cost reduction. The relevant terms are those on each programme; neither broad licensing estimates nor the leading customer’s wafer reservation tells us the cost MediaTek actually pays.
- **Geopolitical:** Taiwan concentration; US-China chip policy affecting Chinese-OEM customers and potential export constraints on advanced-node ASIC.
- The November estimate of roughly 40% gross margin on 8t assumes Google buys HBM directly. That would change both the bill of materials and the revenue MediaTek reports; neither it nor the reported EMIB-T difficulties represents a disclosed programme margin or a change of production supplier. [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]
- A November supplier model reduced expected lifetime volumes on Humufish and Triggerfish. Neither that revision nor a reported prepayment threshold at TSMC gives a 2027 share of comparable units. [MediaTek’s US$3.9bn convertible](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=2) increases the resources available to procure capacity, but neither the financing nor [group work in progress](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Financial%20Reports/2026/Q3%20Consolidated%20Report.pdf#page=24) is assigned to a specific programme. Reconcile sales to customer advances, inventory and cash receipts before attributing the funding requirement to Google. [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]] · [[Research/2026-11-19 - TSM NVDA NBIS 2454 - TSMC Reportedly Setting Credit Limits for AI Customers - news]]
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] reported a proposed 8i cut and substitution towards 8t. Under the better-supported supplier mapping it would favour MediaTek, but projected changes in one variant cannot establish share of total 2027 shipments. Keep this as a supplier report until the allocation and unit convention are verified.

## Conviction Triggers

### Review at 29 December 2026

The [Q2](https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q2/Transcript.pdf#page=3) and [Q3](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=3) mobile declines of 20% and 17% satisfy the size and duration of the LOW test; Q2 handset cost pressure and Q3 flagship outperformance leave the required attribution to in-house designs unproved. The US$16bn target exceeds the HIGH revenue hurdle on guidance only; the second customer’s type, contract terms and ≥45% ASIC gross margin are unresolved. Neither sub-43% group margin, a like-for-like 2027 TPU share below 15%, nor the paired losses required for CLOSE have been established.

Use separately reported mobile revenue for the handset condition, consolidated gross margin for the 43% condition and an attributable programme margin for the 45% condition. The [Q4 guide](https://www.mediatek.com/hubfs/MediaTek-Assets/Pdfs/Quarterly%20Earnings%20Release/2026/Quarterly%20Earnings%20Release-2026Q3/Transcript.pdf#page=4) straddles 45% for the whole group, which cannot settle the last test.

### Registered conditions

- **→ HIGH if:** data-center ASIC gross margin is disclosed/inferable at ≥45% AND a second hyperscaler ASIC anchor beyond Google is signed AND 2027 data-center revenue tracks ≥$8B — the franchise is durable, margin-respectable, and diversified.
- **→ LOW if:** group gross margin drifts below 43% as ASIC mix rises (turnkey-dilution confirmed), OR MediaTek's share of 2027 TPU units lands below ~15% (Broadcom re-consolidation), OR mobile revenue declines >15% YoY for two consecutive quarters on OEM in-sourcing.
- **→ CLOSE if:** Google materially re-consolidates TPU design to Broadcom or in-house and cuts MediaTek's data-center guidance, AND the mobile franchise loses a top-3 Chinese OEM's flagship socket to in-house silicon — both legs break together.

## Mental Models

- **Models applied:** [[Mental Models/Generalist - Overview]] ([G-13] expectations-investing, [G-7] ROIIC × runway, [G-3] mean-reversion vs trend, [G-10] base rates, [G-9] barbell/convexity, [G-4] Perez); [[Mental Models/Industry - Semiconductors]] (#2 qualification-gate monopoly, #10 anchor-customer concentration, #13/#14 classification, L3 second-source equilibrium, #15 subsidized-oligopoly margin dilution); [[Mental Models/Lens - Value Layer Monopoly]]; [[Mental Models/Lens - Automation & AI Readiness]] (Lens B: vendor of compute for the automation buildout); [[Lens - Management and Culture]].
- **Triggers that fired (hypotheses to test, not verdicts):**
  - Generalist [G-7] · incremental return: a customer that owns the compute design can leave the supplier financing unfinished packages even as engineering expense is spread over more chips. Compare operating cash with profit through the first two delivery quarters; a persistent build in work in progress and receivables after shipments accelerate would weaken the capital-light case. (29 December 2026)
  - Industry [#10] · anchor concentration: revenue exposure changes on acceptance and delivery at a different buyer. A second design project changes engineering exposure earlier, initially in the opposite direction.
  - Industry [#13] · classification: the move from merchant handset processors to bespoke accelerators can increase customer concentration while lowering the development expense ratio. A durable premium requires evidence of repeatable engineering and recovered cash across buyers.
  - Value Layer Monopoly · weak fit: the customer can retain the compute design and buy memory directly, so the designer must demonstrate switching costs in the interface, package or integration work it controls.
  - Generalist [G-13] · expectations: the residual revenue outside the lead programme and the operating expense per incremental chip determine whether the first programme alone can support the published earnings path.
  - Management & Culture [MC-1] · optionality: a larger set of engineering opportunities only earns a premium if a reusable design generates a second customer order on comparable or better terms.
  - Management & Culture [MC-2] · incentive duration: 2025 RSA vests on TW50 relative TSR + revenue growth + operating margin, not ROIC or ASIC volume; founder ~5% residual, CEO 0.05%; no clustered open-market buys.
  - Management & Culture [MC-7] · product vs matrix: 22.9k employees YE2025, product/functional; Aug-2026 Intel/Qualcomm VP hires are talent import, not a matrix/product regime shift.
  - Management & Culture [MC-6] · bureaucratic entropy: 7.5-year tenure / 5.2% 2024 turnover at ~23k scale is the attractor, not evidence of fighting it.
- The adverse outcome can arrive while sales are rising: inventory turns into invoices, but invoice collection takes longer than the interval before the next wafer and substrate prepayment. Compare the inventory mix, receivable days and customer advances over successive ramps before concluding that the higher operating margin translates into a higher incremental return.

## Related Research

- [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]

- [[Sectors/Custom Silicon & Networking Semiconductors]]: sector MOC; MediaTek framed as Google's third XPU partner / NVLink Fusion partner
- [[Theses/AVGO - Broadcom]]: incumbent turnkey partner, exposed to direct memory procurement and division of work by component.
- [[Theses/MRVL - Marvell Technology]]: the other second-source design-services peer; second-seat margin template
- [[Theses/ARM - Arm Holdings]]: MediaTek's ISA licensor; royalty economics + up-stack competition risk
- [[Theses/TSM - Taiwan Semiconductor]]: foundry + CoWoS/advanced-packaging dependency for both mobile and ASIC
- [[Theses/NVDA - Nvidia]]: partner (N1X PC, GB10, Dimensity Auto, NVLink Fusion) and the GPU incumbent TPUs contest
- [[Macro & Technology/Sustainability of AI Capex]]: whether a customer splitting design and procurement still funds production when budgets tighten.
- [[Research/2026-07-10 - MRVL vs AVGO - Competitive Comparison]]: custom-ASIC competitive set
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: MediaTek's exact foundry + memory-cost pressure
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: scale-up fabric / NVLink Fusion context
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: Google TPU strategy + agentic chip design
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: Arm PC / server-CPU context for N1X

- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: Nvidia $3.5B MediaTek convertible + Fusion/MGX custom-XPU channel; no named DC customer; OQ#2/#3 unanswered

- [[Research/2026-09-02 - AVGO MRVL - Alchip Reportedly Google TPU ASIC Partner - news]]: Alchip reportedly Google TPU ASIC partner (CTEE/TechSoda); unconfirmed; supplier-spread watch vs AVGO/MRVL
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]] — ByteDance near an AI DC chip supply deal (Bloomberg; terms/node/volume undisclosed); TSMC ≤7nm China AI shipment halt caps the node
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]] — GF: TPU v9 Core A redesign forces MediaTek Core B/I-O changes; shipments possibly 1Q28 on EMIB-T 45–50% yield; 'unfavourable for MediaTek' near term (cross-thesis signal)
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]] — Microsoft + MediaTek (Mosaic) named as a microLED program
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — MediaTek Q3 beat, +18% sales, first AI cloud chip, CEO targets 20% AI chip share
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]] — Korea Invest Insights: MediaTek has Nvidia money and Fusion access while designing Google TPUs ("Icefish") [1×: KII]
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]] — Semi Doped 10 Nov: TPU 8tx/8i Max launched, design partners unnamed; MediaTek only in unconfirmed capacity-freed chatter
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]] — SEMIVISION: three-channel frame (procurement diversification, Nvidia financing withdrawal, cadence slip); TSMC insulated; design wins ≠ shipments
- [[Research/2026-11-14 - Semis - Semi Doped Radio With a Suction Pump Frequency Hopping - deep-dive]] — Semi Doped TIL (historical explainer): frequency hopping from the 1942 Lamarr–Antheil patent to Bluetooth; connectivity value sits in implementation/integration [1×]
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]] — 456X Morning Brief 14 Nov: MediaTek custom ASIC 2026 $2.0B → $2.5B; Bernstein V8T ~40% GM, ~$50B Google savings, $16B / $44B Google revenue 2027/28, NT$6,520; v9 EMIB-T substrate-yield constraint; v10 shortlist [1×]
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: v9/v10 split unresolved vs Kuo sole-partner; ~$16B 2027 program restated, 1Q28 second project; HBM pass-through caveat
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]] — Semi Doped episode: TPU 8i Max = two 8i dies per package; design partner not named.
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]] — SemiAnalysis: Humufish −~470k lifetime units (EMIB-T yield), Triggerfish −42% (Anthropic financing)
- [[Research/2026-11-19 - TSM NVDA NBIS 2454 - TSMC Reportedly Setting Credit Limits for AI Customers - news]] — TSMC credit limits for ASIC customers; MediaTek $3.9B convertible, $3.5B taken by Nvidia
- [[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]] — Reuters (19–20 Nov): after the BIS rule effective 19 Nov, TSMC halts affected Chinese ≤16nm orders without a licence and limits them to 28/40nm with no HBM or advanced packaging; self-verification and third-party packaging/test certification routes closed; smartphone exemption removed; KYC on parents, shareholders, intermediaries and shipping routes; Samsung also paused some China orders (ByteDance, Kunlun) [2 sources: Reuters, FT via TradingView]
- [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]] — Counterpoint: on TPU v8t ('Zebrafish') Google designs the compute die and MediaTek supplies the I/O die; Bernstein per-unit cost $8,434 on the MediaTek route vs $16,996 via Broadcom; v8t/v8e ~400k (2026) → ~5M (2028)
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: Kuo — Google TPU 8i (Broadcom) cut ~20%, shift to MediaTek's 8t; mapping conflicts with the thesis
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov chatter: Google TPU 3.6M (2026) / 8–9M (2027) split Broadcom/MediaTek, no split given (unconfirmed)
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]] — DIGITIMES via Taiwan press: 2027 TSMC CoWoS customer demand ~2.165M wafers (~180k/month), TSMC 85.8% of AI-accelerator packaging; Broadcom + MediaTek ~393k ≈ Nvidia's ~400k increment; vs Nomura ~1.81M capacity → ~355k gap [est.]; Marvell not named [1× origin]
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]] — KGI (10 Nov) + Korean exclusive via PBX Science: Google TPU v10t (2028/29) custom HBM5 up to 512GB (~2.7× Ironwood), MediaTek candidate for base die + SerDes, TSMC A14 compute die, Intel EMIB-T packaging; no stacked-DRAM vendor named [1× broker origin]
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]] — The Inference 8 Dec: Ayar Labs–MediaTek optical-engine tape-out on TSMC COUPE (2 Dec)
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned

## Log
### 2026-12-24
- Numbers refresh: 0 metrics updated (FMP), 0 material. No mapped cell changes (values already current or unmapped). Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ~NT$5.8tn→~NT$5.6tn (-3.3%). Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 3 metrics updated (FMP), 0 material. Revenue Growth +18% YoY→+12% YoY (-5.68pp); Market Cap ~NT$6.0tn→~NT$5.8tn (-4.0%). Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$6293B→~$5822B (Δ-7.5). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$6373B→~$6293B (Δ-1.3). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield ~1.5%→~0.6% (Δ-0.89). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$6764B→~$5933B (Δ-12.3). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$6612B→~$6764B (Δ2.3). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$7143B→~$6612B (Δ-7.4). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$7717B→~$7143B (Δ-7.4). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$7853B→~$7717B (Δ-1.7). Native-unit refresh, cell currency symbol kept as written: Market Cap. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: EV/Revenue ~11.9x→~13.0x (Δ9.1). Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$7230.36B→~$8276B (+14.5%). Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 5 metrics updated, 3 material. Largest Δ: Market Cap ~US$190B (NT$5.85T), Aug 2026→~$7230.36B. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20260917-005936).md]]
### 2026-08-04
- Initial thesis created. Conviction: medium — Google TPU v8i→v9 scope escalation + cost-down mandate is a credible multi-$B convex option funded by a cash-generative mobile base, but the ~2.7x re-rate to ~55x already prices ASIC success while ASIC margin/mix is unproven and likely dilutive, revenue is single-customer-concentrated on Google, and the mobile funding base is eroding (Xiaomi XRing + memory squeeze) — does not clear the high bar.

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail); 55x already prices ASIC pipeline. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-01
- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: Nvidia takes $3.5B of MediaTek convertibles and expands Fusion/MGX custom-XPU design/packaging — names Nvidia as the $5B-financing taker the bear case lacked; does not print a second hyperscaler ASIC anchor (OQ#2) or defensible packaging IP (OQ#3); HIGH/LOW/CLOSE no-touch — conviction unchanged (medium). Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-sync 2026-09-01-131302)]]

### 2026-09-02
- [[Research/2026-09-02 - AVGO MRVL - Alchip Reportedly Google TPU ASIC Partner - news]]: Google TPU supplier-set reportedly adds Alchip beside MediaTek/Marvell/Broadcom — second-seat competition colour, not a MediaTek award change — conviction unchanged (medium).

### 2026-10-17
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: ByteDance reportedly near an AI DC chip supply deal (Bloomberg; terms/node/volume undisclosed) — touches HIGH leg 2 (second anchor beyond Google) but does not fire it: TSMC's ≤7nm China AI halt implies older-node or offshore parts at lower value per unit, so it diversifies the Semi #10 single-anchor read more than it supports ~55x; Catalyst added — conviction unchanged (medium, draft).

### 2026-10-20
- Cross-thesis signal via [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]: Bull Case 'TPU scope escalates v8i → v9' contradicted by MRVL-sourced evidence — GF has the v9 Core A redesign forcing changes to MediaTek's Core B and I/O, tape-out Jan 2027 and shipments possibly 1Q28 on 45–50% EMIB-T substrate yield, near-term unfavourable for MediaTek. Review §Risks/§Bear Case.

### 2026-10-23
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]: weak match — Microsoft–MediaTek Mosaic sits on the microLED side the market just marked down; interconnect optionality read-through only, no trigger touched — conviction unchanged (medium).

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: MediaTek roadmap pushed into AI infrastructure compute (Jon Peddie) — directionally consistent; no margin/revenue figure against HIGH/LOW legs; low signal — conviction unchanged (medium).

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: Digitimes ranks Broadcom ahead of MediaTek as Anthropic custom-silicon beneficiary → mildly negative for the Anthropic upside — conviction unchanged (medium).

### 2026-11-05
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: weak match — sector-watch link: Q3 beat with +18% sales and first AI cloud chip shipped; 20% AI-chip-share target is aspiration, not evidence [1×: Telecompaper] — conviction unchanged (medium).

### 2026-11-09
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]: MediaTek inside Fusion with Nvidia money while also Google's second TPU designer — double-edged trust management; watch whether Icefish connects over Fusion or Google's network — conviction unchanged (medium).

### 2026-11-11
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]]: Design partners for TPU 8tx / 8i Max not named, so the LOW leg (<~15% of 2027 TPU units) is not touched; MediaTek appears only in unconfirmed chatter — conviction unchanged (medium).

### 2026-11-13
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]]: ASIC design houses (GUC, Alchip, MediaTek) gain design opportunities from diversification, but the author warns design wins 'should not be mistaken for immediate revenue', echoing the thesis's own caution; HIGH clause not touched — supportive of the cautious framing, conviction unchanged (medium).

### 2026-11-15
- [[Research/2026-11-14 - Semis - Semi Doped Radio With a Suction Pump Frequency Hopping - deep-dive]]: Historical colour that Wi-Fi/BT connectivity value sits in implementation and integration; no change to insights or Conviction Triggers — low signal, conviction unchanged (medium).
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]: Custom-ASIC target to $2.5B and Bernstein's $16B 2027 Google revenue far exceed the HIGH '2027 DC revenue ≥$8B' leg (one broker), but ~40% V8T GM sits below the HIGH ≥45% margin bar; direct HBM procurement makes the LOW turnkey-dilution leg less likely; v9 substrate yields added to Risks — supportive, conviction unchanged (medium).

### 2026-11-17
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: Volume story restated but the sole-partner bull case is challenged and post-2030 direct-TSMC plan compresses scope; Bear Case bullet added — unchanged (LOW share leg touched, not tripped).

### 2026-11-18
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]]: Direction supportive (inference SKU doubles 8i dies per package) but attribution unconfirmed; Outstanding Question added on per-die vs per-package counting — unchanged, LOW leg not touched.

### 2026-11-19
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]: SemiAnalysis cuts MediaTek TPU programmes (Humufish, Triggerfish); LOW-leg touch, not fired — Risks bullet — weakened (2027–28 TPU volume), conviction unchanged (medium).
- [[Research/2026-11-19 - TSM NVDA NBIS 2454 - TSMC Reportedly Setting Credit Limits for AI Customers - news]]: TSMC prepay pressure on ASIC designers; MediaTek's Nvidia-funded convertible covers the gap — Risks bullet — weakened (working capital), conviction unchanged.

### 2026-11-20
- [[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]]: MediaTek is on the US approved-designer list while Chinese in-house SoCs at TSMC face licence friction; a merchant-SoC stopgap is inference, not a reported shift — unchanged (possible support); conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]]: confirms MediaTek as the second TPU design partner (I/O die) on v8t with Google buying HBM direct — Related Research only — strengthened (mild); conviction unchanged (medium).

### 2026-11-24
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]: TPU 8i/8t mapping conflict surfaced (sources vs thesis); LOW/CLOSE direction depends on it — Risks — unresolved; conviction unchanged (medium).

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: TPU unit chatter with no Broadcom/MediaTek split; LOW leg (<~15% of 2027 TPU units) not touched — Related Research only — unchanged; conviction unchanged (medium).

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Google pursuing custom HBM5 for TPU v10 with MediaTek lead candidate for base die + SerDes (~512GB/chip, volume ~2029 [1×: Economy Tribune]) — supports Insight #1, partly answers Q3 (SerDes IP); design-win signal, not revenue — conviction unchanged (draft).

### 2026-11-29
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]]: Named next to Broadcom as a 2027 CoWoS wafer consumer (~393k combined) — supports the custom-ASIC ramp — strengthened (mild); conviction unchanged (medium).
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]]: Role grows from I/O and packaging on TPU 8t to base-die + SerDes candidate on v10t (KGI, single broker origin) — entrenching at Google across generations — strengthened (mild); conviction unchanged (medium).

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: MediaTek NT$45B loan funds the custom-ASIC push already in the thesis — side note — conviction unchanged (medium).
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]]: Ayar Labs–MediaTek optical-engine tape-out on COUPE is a merchant CPO foothold — mildly supportive side note — conviction unchanged (medium).

### 2026-12-09
- Underwriting review: first accelerator in volume, gross-margin and customer-diversity tests remain open — conviction unchanged.

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: may win some Google TPU orders and use EMIB-T for TPU v9 — conviction unchanged.

### 2026-12-29
- Regional re-underwrite: a second customer outside China is confirmed — conviction strengthened on breadth, still limited by inventory funding and undisclosed ASIC margins.

### 2026-12-31
- Numbers refresh: 5 metrics updated (5 FMP), 0 material. Largest Δ: Revenue Growth +18.3% YoY→+12.3% YoY (-5.98pp). Used FMP symbol 2454.TW because 2454 returned no data or a different company; fmp_symbol: may need a manual override. Snapshot: [[_Archive/Snapshots/2454 - MediaTek (pre-numbers 20261231-013433)]]
