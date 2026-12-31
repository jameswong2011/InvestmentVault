---
publish: true
date: 2026-08-14
tags: [thesis, mlcc, semiconductors, passives, 6976]
status: active
conviction: low
sector: MLCC & Power Semiconductors
ticker: 6976
fmp_symbol: 6976.T
source: Taiyo Yuden IR (FY2026 results 8 May 2026 + Q1 FY2027 5 Aug 2026 guidance raise) + multi-source web research 2026-08-14; vault MLCC coverage
key_metrics_last_refreshed: 2026-12-31
quartr_id: 18711
---
> [!question] 2026-08-14 → Addressed 2026-08-14
> **Prompt:** *What is the reason that Taiyo Yuden leads in automotive / 800VDC segments of this market, why can SEMCO or Murata not challenge their leadership. Can Taiyo Yuden catch up in high end server MLCCs?*
>
> **Response:** The lead is narrower than "automotive" — Murata leads broad auto-grade volume (~50% of EV-grade); Taiyo Yuden is #1 specifically in the extreme-spec tier (X8R/X8L 150°C, 1000V inverter parts), held by decades of dielectric-formulation specialization plus AEC-Q200 platform stickiness, and defended less by an absolute gate than by Murata/SEMCO prioritizing richer frontier/consumer buckets — Murata is #2 there and can contest at design-in windows. Frontal catch-up at volume 008004 is unrealistic (powder is buyable; the tacit yield stack and 6x capex gap are not — TDK's ~15% trickle is the precedent), but the flank is genuine: world-first embeddable MLCCs for AI servers + 800VDC high-V/high-temp sockets. Full analysis: §Industry Context → "The auto-grade / high-V niche — why Taiyo Yuden holds it, why the top two haven't taken it, and whether it converts to servers".

# 6976 - Taiyo Yuden

## Summary

Taiyo Yuden’s [September-quarter AI-server capacitor sales rose 110%](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf) and it expects to more than double that capacity in the year to March 2028, but even including conventional servers management puts all server sales at only 10–15% of this year’s group revenue. At ¥7,499 (FMP, 28 December) we pay 28.8× [March 2027 guided EPS](https://pdf.irpocket.com/C6976/xoA3/DnNg/pZTB/da6Z.pdf), a 21% premium to [[Theses/6981 - Murata Manufacturing]] on the same basis; to earn that premium Taiyo Yuden needs to retain the higher prices and utilisation after the capacity expansion, with repeat orders for embedded capacitors and power inductors a better test than placement in an automotive programme.

## Key Non-consensus Insights

[Operating cash flow rose ¥6.33bn in the six months to September](https://pdf.irpocket.com/C6976/xoA3/DnNg/pZTB/da6Z.pdf#page=10), but the contribution from contract liabilities rose ¥6.39bn. Subtracting that movement in both periods leaves ¥25.59bn against ¥25.65bn a year earlier despite operating profit doubling. [Management confirmed customer receipts](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf#page=2) without naming the buyer, product, pricing or cancellation terms; customers paying before delivery can help fund the ramp, but we cannot assign those funds to AI or assume a guaranteed margin when the orders ship.

- The market is already allowing for a large improvement in mix. [Consensus for March 2028](https://www.marketscreener.com/quote/stock/TAIYO-YUDEN-CO-LTD-6492061/finances/) requires ¥83.6bn of operating profit on ¥502.1bn of sales, implying a 16.7% margin and conversion of 45% of incremental sales into operating profit against the March 2027 company guide. At those estimates Taiyo Yuden and [Murata](https://ca.marketscreener.com/quote/stock/MURATA-MANUFACTURING-CO-L-6491317/finances/) both cost about 16× earnings; the relative discount depends on exceeding the former’s forecast, or on the latter missing its 28.2% margin assumption.
- The [¥34bn guided increase in annual operating profit](https://pdf.irpocket.com/C6976/xoA3/DnNg/lBxc/RJpo.pdf#page=12) includes ¥43bn attributed to utilisation and product mix and ¥7.1bn to currency; prices still detract ¥7.3bn year on year despite adding ¥1bn sequentially in the September quarter. Earlier spot increases are a poor proxy for realised prices on the same item, particularly when the company targets distribution and low-return products for repricing.
- On [[Macro & Technology/800VDC Adoption]], the high-voltage input and the low-voltage rail beside a processor require different parts. The more immediate opportunity is to embed capacitors closer to the load and win inductors on the same design; [management brought expected adoption of AI-server inductors forward](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf) to January–March 2027. Even if the [[Macro & Technology/800VDC Adoption]] timetable slips, demand for memory-module and optical-transceiver inductors can grow on an existing architecture.

[Management’s Q&A, A3 and A8](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf) raises the growth forecast for AI-server capacitor sales from 150% to just under 200% for March 2027, ahead of the September quarter’s 110% growth. That is the strongest argument against a simple cyclical interpretation: a customer could renew at a higher specification rather than return to the old mix. The test is whether those higher-value parts maintain their contribution as output grows, particularly given the planned increase in capacity the following year.

## Outstanding Questions

- How much of the ¥43bn utilisation and mix benefit survives when additional lines come on stream? A disclosed price bridge on comparable parts at lower factory loading would distinguish improved product economics from higher absorption of fixed costs.
- What proportion of the forecast ¥43.6–65.4bn in server revenue is tied to AI rather than general-purpose servers? [The company’s 10–15% estimate](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf#page=2) covers both and includes inductors; treating the entire IT infrastructure and industrial category as AI overstates the sales base.
- What price, refund and minimum-volume provisions attach to customer advances? A prepayment reduces the need to borrow during expansion but need not protect the factory once the first delivery period ends.
- How quickly would the September capacitor book-to-bill of 1.83 fall if customers stopped requesting long delivery schedules? The same orders could back a cloud fleet and a memory-module programme, so we cannot count them as separate confirmation of the demand assumed in [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]].
- Does the new line earn more than it costs once the equipment is depreciating and customer payments no longer lead deliveries? Test returns alongside cash capital expenditure rather than the initial margin during the ramp.
- Which Western accelerator manufacturer, if any, has qualified a high-capacitance miniature part for volume and renewed it on a second design? Automotive experience offers a starting point but no assurance that the redesigned power board uses the same supplier.

## Business Model & Product Description

Capacitors provided 71% of revenue in the year to March 2026, but the [first server-inductor adoption expected in the March 2027 quarter](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf) is a separate way to increase content per board. Management expects the increase in inductor revenue from that quarter to come in roughly equal measures from memory modules, optical transceivers and power supplies, applications that can grow without a change in share of the smallest ceramic capacitors.

| Product, [reported figures](https://pdf.irpocket.com/C6976/xoA3/DnNg/lBxc/RJpo.pdf) | Year to March 2026 | YoY | September 2026 quarter | YoY |
|---|---:|---:|---:|---:|
| Capacitors | ¥251.77bn | +8.5% | ¥83.31bn | +26.4% |
| Inductors | ¥64.32bn | +4.5% | ¥18.82bn | +13.0% |
| Other | ¥39.25bn | −17.9% | ¥10.00bn | −2.4% |
| Group | ¥355.34bn | +4.1% | ¥112.14bn | +20.8% |

IT infrastructure and industrial equipment together accounted for 28% of September-quarter sales, with automotive taking another 28%. The product and application categories overlap, so the increase in AI capacitors cannot be added to the increase in IT infrastructure sales. On the [November order series](https://pdf.irpocket.com/C6976/xoA3/DnNg/lBxc/RJpo.pdf#page=8), capacitors moved from 1.72 orders per yen billed in June to 1.83 in September; the earlier 1.25 was the March quarter’s group figure.

## Industry Context

[Taiyo Yuden describes synthesising its own dielectric materials and controlling particle size](https://www.yuden.co.jp/en/ir/library/pdf/profile_all_EN.pdf#page=3), including [barium titanate production and process development](https://www.yuden.co.jp/en/ir/2020ar/download/pdf/Yuden_AR20-E_all.pdf#page=37). We cannot determine the proportion bought from outside, or the yield achieved at the most demanding specifications, from the gap between its group gross margin and Murata’s.

**The auto-grade / high-V niche:** qualification protects an existing component on a named platform. A new power architecture opens the specification again, which gives the specialist a route in but also lets other qualified suppliers bid. We have no verified ranking of extreme-temperature or high-voltage market shares.

| Route into a server | Evidence | What a customer still has to establish |
|---|---|---|
| Small-case decoupling | [Taiyo Yuden lists a low-loss 008004 part](https://ds.yuden.co.jp/TYCOMPAS/jp/sm/detail?pn=MSART021SCG010BWRA01&u=M); the size itself is attainable. | Useful charge under bias at the required temperature, yield, reliability and cost on a volume accelerator design. A low-capacitance radio-frequency part is not a substitute. |
| Embedded ceramic | [Niigata produces a 100µF part measuring 2.0 × 1.25mm](https://www.yuden.co.jp/en/news/category/taiyo_yuden_commercializes_2012_size_embeddable_multilayer_ceramic_capacitor_with_100_f_capacitance_.html); electrode flatness matters when the connection is inside the substrate. | Repeat orders with acceptable yields after embedding. [Murata also reports shipping embedded substrates](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=30), so the design opportunity is contested. |
| High-voltage input | Automotive experience in temperature stability and electric-field control can help a supplier design for a converter. | Whether a new rack specifies that voltage at the capacitor’s own terminals, which technology is used and who wins the qualification. |
| Power inductors | The issuer now expects AI-server adoption in the quarter to March 2027. | Production revenue and contribution after depreciation, separated from the optical and memory businesses. |

[[Research/2026-06-05 - AI-Grade MLCC Upstream Pricing Power - deep-dive]] identifies powder and release film as possible constraints. Internal synthesis makes sole reliance on merchant powder a poor starting assumption; a disclosed increase in input cost without a corresponding price change on the same qualified part would provide better evidence of lost negotiating power.

Demand for high-end products has encouraged customers to place orders with longer delivery schedules. [Management described signs of precautionary buying easing](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf#page=2) in the September quarter, so the adverse case requires checking subsequent cancellations against shipments rather than assuming the whole order book is inflated.

## Key Metrics

### 28 December 2026 close, trailing accounts to 30 September

Fiscal years below are named for the March closing date. Cash flow includes receipts from customers in advance of delivery.

| Metric | Value | Notes |
|---|---:|---|
| Stock Price | ¥7,694 | FMP [local close](https://finance.yahoo.com/quote/6976.T/history/), 28 December 2026 (6976.T) |
| Market Cap | ~¥1.002tn | ¥7,499 (FMP, 28 Dec) × ~134.35m shares, [September ex-treasury 133.13m plus 1.22m delivered on October conversions](https://pdf.irpocket.com/C6976/xoA3/DnNg/pZTB/da6Z.pdf); later movements excluded. |
| EV/Revenue | 2.67× TTM | Approximate EV ¥1.023tn / ¥383.75bn sales. On ¥436bn annual guidance, 2.35×. |
| Revenue Growth | +4.1% YoY | [Six months to September](https://pdf.irpocket.com/C6976/xoA3/DnNg/pZTB/da6Z.pdf) ¥206.03bn; full-year guidance +22.7%. |
| Gross Margin | 24.6% | TTM to September, ¥94.62bn gross profit; September half 25.4%. |
| FCF Yield | 3.12% | TTM ¥64.45bn CFO less ¥33.03bn fixed-asset purchases, including the benefit of customer advances; [March accounts](https://pdf.irpocket.com/C6976/Kdx3/m9oJ/vIvF.pdf) plus [interim less comparator](https://pdf.irpocket.com/C6976/xoA3/DnNg/pZTB/da6Z.pdf). |
| Operating Margin | 7.5% | TTM ¥29.17bn profit; 11.9% in the September quarter and 12.4% on March 2027 guidance. |
| Trailing / Forward P/E | 57.9× / 28.8× | Equity / TTM attributable profit ¥17.40bn; price / March 2027 issuer EPS ¥260.51, not rolling consensus. |
| Net Debt | ~¥15.9bn | September ¥135.22bn debt including convertible bonds less ¥113.99bn cash and deposits; adjusted only for ¥5.33bn nominal converted in October. |
| ROE / ROIC | 4.5% / 3.0% | [Year to March 2026, issuer definitions](https://pdf.irpocket.com/C6976/xoA3/DnNg/lBxc/RJpo.pdf); no annualisation of the September quarter. |
| Dividend | ¥90 / 1.20% | Annual plan, 34.5% of guided EPS. |
| Analyst estimates | ¥83.62bn EBIT | [March 2028 annual estimate](https://www.marketscreener.com/quote/stock/TAIYO-YUDEN-CO-LTD-6492061/finances/) on ¥502.12bn sales and ¥473.50 EPS. Forecast, not a contracted outcome. |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 is weak (800VDC, embeddable-MLCC and auto high-V optionalities exist, but MLCC is a process-chemistry scale business, not a high-frequency new-venture feed); the premium to Murata on the March 2027 company guides disappears on March 2028 estimates, making the assumed speed of the margin recovery central. Grade on [G-7] and cycle models. [MC-7] Japanese-industrial product-org: capacitor / inductor / composite-device lines plus 経営企画・営業 HQs, 20,604 employees (31 Mar 2026, from 22,312 in 2022). [MC-2] FY2025 rem redesign sets CEO mix ~⅓ basic / ⅓ OPM bonus / ⅓ stock (performance RS 50% ROE / 50% sustainability): duration-positive versus TSR-only, but omits issuer-reported ROIC at 3.0% versus a 10% target; FY25 PSU paid ¥0 on 4.5% ROE; no director ≥¥100M. Sase (1986 lifer, CEO Jun 2023) holds 55,806 shares; 2025 shareholding guidelines exist, levels undisclosed; no clustered open-market buys identified. Sato-foundation residual 1.53%, not control. [MC-6]/[G-10]: parent tenure 16.4 years and work-engagement stuck at 2.28 from FY2022 through FY2025 versus a 2.5 target mean the 20.6k org has not beaten the entropy attractor; FY26 comms prune (¥1.46B restructuring + ¥2.13B impairment) is portfolio cleanup, not a §4 upgrade. Swing: ROIC-linked PSU or a disclosed 800VDC/embedded win this org converts.

## Bull Case

At the [March 2028 revenue estimate](https://www.marketscreener.com/quote/stock/TAIYO-YUDEN-CO-LTD-6492061/finances/) of ¥502.1bn, earning the 19.5% margin achieved in the year to March 2022 would produce ¥97.9bn of operating profit, 17% above the current estimate. The case for sustaining that return rests on a customer renewing an embedded ceramic or power-inductor design once lead times fall, so that the new production line is occupied without surrendering its unit margin.

On [the same 2028 estimates](https://www.marketscreener.com/quote/stock/TAIYO-YUDEN-CO-LTD-6492061/finances/), the business has to convert roughly 45% of incremental revenue into operating profit from the March 2027 company plan. That is high in relation to its own history, but below the 56% required of [[Theses/6981 - Murata Manufacturing]]. A factory running below efficient load can raise profit faster than the market leader as utilisation recovers without having to win its most technically demanding socket.

## Bear Case

Taiyo Yuden needs ¥35.80bn of second-half operating profit on ¥229.97bn of sales to meet the [November forecast](https://pdf.irpocket.com/C6976/xoA3/DnNg/pZTB/da6Z.pdf), a 15.6% margin against the September quarter’s 11.9%. Holding that quarterly margin on the same second-half revenue produces about ¥45.6bn of full-year operating profit, 16% below guidance; the last time the group [earned 19.5% in a full year, in March 2022](https://pdf.irpocket.com/C6976/xoA3/DnNg/lBxc/RJpo.pdf), the next two years delivered 10.0% and 2.8%.

If spending on the fleet considered in [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]] slows after the production equipment is installed, there are two ways to lose money. Even if the March 2027 EPS guide is met, applying 20× to ¥260.51 gives ¥5,210, 31% below the December price; a subsequent drop in loadings would also lower the profit to which that multiple applies.

## Catalysts

The next [quarterly report](https://www.yuden.co.jp/jp/ir/event/) tests expected sales of ¥112.1–116.6bn (flat to +4% sequentially) followed by initial server-inductor deliveries in January–March. Separate the targeted doubling of AI-server capacitor capacity in the year to March 2028 from the [reported ¥25bn Malaysian building planned for Japanese FY2028](https://www.moneydj.com/kmdj/news/newsviewer.aspx?a=ab0e4eb4-38a7-414d-bd11-a9300c116788&c=MB00), a later period. Meeting the first target depends on existing sites and bottleneck equipment.

At the March result separate the reported price contribution on large conventional capacitors from changes in effective charge supplied per board. Increasing capacity through reassignment rather than greenfield construction brings the competing supply forward, so track the first two delivered quarters after conversion and the share of new bookings from customers who did not pay in advance.

## Risks

- A producer adding 10–15% to total capacitor capacity can still more than double output capacity for AI by reassigning equipment. The risk to returns is what happens to the remaining product mix once shortages ease, particularly if alternative sources have qualified during the period of allocation.
- A price rise on formerly low-margin distributor items can protect today’s factories without substantiating a premium on new AI products. Separate the change on a comparable item from the higher average price of a richer mix.
- The [annual sensitivity](https://pdf.irpocket.com/C6976/xoA3/DnNg/lBxc/RJpo.pdf#page=11) of ¥0.9bn in operating profit for each ¥1 move in the dollar rate means a sustained ¥10 appreciation would offset the entire ¥9bn November guidance increase, all else equal.
- **Macro risk: AI-capex digestion** (the [[Macro & Technology/Sustainability of AI Capex]] / neocloud fleet-economics question) cuts MLCC demand growth and hits the highest-beta name hardest.

## Conviction Triggers

### Review at 29 December 2026

[5 February 2027, scheduled](https://www.yuden.co.jp/jp/ir/event/): compare capacitor orders with billings and the price contribution with management’s [¥3.5bn second-half uplift over the first half](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf). The September ratio of 1.83 and 11.9% operating margin establish neither the low-order resilience required for HIGH nor the reversal required for LOW. [March 2028 EBIT estimates of ¥83.6bn](https://www.marketscreener.com/quote/stock/TAIYO-YUDEN-CO-LTD-6492061/finances/) exceed the ¥30bn CLOSE threshold, and both company and published March 2027 EPS imply below 30×; a sustained rolling multiple above 45× is not established.

The tests below use the capacitor order series, not the company-wide series. We keep a low conviction rating distinct from the evidence required to call an actual reversal in orders.
### Registered conditions

- **→ HIGH if**: Taiyo Yuden discloses a volume sub-mm (008004/01005) AI-accelerator design-win at a Western hyperscaler at Murata/SEMCO's expense, AND operating margin holds ≥13% through a book-to-bill <1.05 quarter, proving structural frontier entry plus durable margin rather than shortage rent.
- **→ LOW if**: MLCC book-to-bill falls below 1.0 for two consecutive quarters with spot premiums compressing >30% and OPM reverting below ~8%; the shortage rent is giving back and the thesis is confirmed cyclical.
- **→ CLOSE if**: consensus FY28 OP is revised below ¥30B (the pre-raise base) on capacity-glut normalization, OR forward P/E stays >45x while ROIC remains <7%; i.e. paying a structural multiple for sub-cost-of-capital returns with no frontier moat.

## Mental Models

- **Models applied**: [[Generalist - Overview]] (always) · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]] · [[Lens - Automation & AI Readiness]] · [[Lens - Management and Culture]]
- **Triggers that fired**:
  - Industry - Semiconductors #18 · separating mix from scarcity: if customers paying ahead of delivery receive the previously agreed price after the market tightens, shipments can rise without an equivalent profit contribution. Compare cash generated before contract-liability changes and the same-product price bridge as the backlog unwinds. (29 December 2026)
  - Generalist [G-3] · mean reversion: the 2022–24 margin decline is the relevant comparison for factory utilisation; the operating history can be beaten if repeat qualified business sustains margins at lower loadings.
  - Generalist [G-13] · expectations: test whether nearly half of incremental revenue can convert to operating profit between the March 2027 company guide and March 2028 analyst estimates while expenditure rises.
  - Generalist [G-7] · incremental return: the reduction in debt reflects bond conversion in part. Compare normalised profits with the capital committed to the new lines, not merely a lower debt balance.
  - Industry [#2] · qualification: material synthesis is established; production yield, cost and repeat awards on a particular platform remain the missing evidence of durable bargaining power.
  - Value Layer Monopoly · weak fit: a customer with two viable specifications can remove the premium at redesign even when it retains the same supplier for the current generation.
  - Automation & AI Readiness · data-centre demand can fill a factory without reducing its labour or scrap costs. We assign no operating savings to automation without measured process gains.
  - Management & Culture [MC-1] · optionality: the existing automotive franchise could help with high-reliability components but its relevance depends on winning the new design.
  - Management & Culture [MC-2] · incentive duration: FY25 rem ~⅓ OPM-bonus + ROE/sustainability RS, no ROIC; Sase 55,806 sh; no clustered open-market buys identified.
  - Management & Culture [MC-7] · product vs matrix: 20,604-headcount Japanese product-org (capacitor/inductor/composite + HQs); form aligned, no §4 transition.
  - Management & Culture [MC-6] · bureaucratic entropy: parent tenure 16.4yr, work-engagement stuck 2.28 vs 2.5 from FY2022–FY2025; 20k org is the attractor, not an outlier.
- The strongest challenge to the low-conviction view is that customers are willing to fund orders in advance while adoption extends from capacitors to inductors. A repeat order at the same economics after the new capacity comes online would be harder to explain as temporary scarcity than a second quarter of high utilisation.

## Related Research

- [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]

- [[Research/2026-07-11 - Murata vs MLCC Peers - Process and Yield Moat Comparison]]: head-to-head; classes Taiyo Yuden as auto-grade/high-V "orthogonal" niche, not a volume 008004 player
- [[Research/2026-06-05 - AI-Grade MLCC Upstream Pricing Power - deep-dive]]: the merchant powder/film oligopolies Taiyo Yuden pays rent to
- [[Research/2026-08-12 - 6981 VICR - MLCC AI Demand Price Hikes Premiums - news]]: Murata/SEMCO/Taiyo Yuden hikes, LTAs, spot 2-3x, ~800k MLCC/Rubin rack
- [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]]: MLCC in AI power delivery
- [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]]: AI-capex/demand-durability cross-check (does the GPU-fleet buildout that underwrites MLCC demand clear its hurdle?)
- [[Theses/6981 - Murata Manufacturing]]: the frontier-leader peer; the multiple Taiyo Yuden is priced against
- [[Theses/2802 - Ajinomoto]]: AI passives/materials peer (ABF substrates)
- [[Theses/VICR - Vicor Corporation]]: power-delivery adjacency in the same sector note
- [[Theses/NVDA - Nvidia]]: the demand driver (Rubin/Feynman MLCC content)
- [[Sectors/MLCC & Power Semiconductors]]: sector MOC (prior stance: Taiyo Yuden not a recommended deployment vs Murata/upstream)
- [[Macro & Technology/800VDC Adoption]]: the high-V/high-temp demand-profile shift that is the bull disconfirmer
- [[Macro & Technology/Sustainability of AI Capex]]: the demand-durability macro
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]] — TrendForce (19 Oct): high-performance package-substrate lead times 48–56 wks, MLCC 35 wks vs ~12 balanced; Nvidia ~₩2tn into SEMCO, Sejong MP Sep 2028; Morgan Stanley $14.3B HP-substrate capex tally with SEMCO ~35% and most capacity after 2H28; SEMCO vs LG Innotek profit divergence [CHOSUNBIZ]
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — SEMCO CEO dates MLCC shortage peak to H1 2027

## Log
### 2026-12-24
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ~¥955.03B→~¥976.78B (+2.3%). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ~¥975.35B→~¥955.03B (-2.1%). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 1 metrics updated (FMP), 1 material. Market Cap ~¥765.11B→~¥975.35B (+27.5%). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~¥841.18B→~¥765.11B (Δ-9.0). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~¥973.78B→~¥841.18B (Δ-13.6). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Operating Margin 5.9%→7.5% (Δ1.61). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~¥1.20T→~¥991.24B (Δ-17.4). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~¥1.21T→~¥1.20T (Δ-1.0). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~¥1.37T→~¥1.21T (Δ-12.0). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~¥1.43T→~¥1.37T (Δ-4.0). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~¥1.17T→~¥1.43T (Δ22.6). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261008-014025)]]



### 2026-09-30
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~¥1.2T→~¥1.17T (Δ-2.8). Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 0 metrics updated, 0 material. No cell changes (values already current).. Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~¥1.1T→~¥1.2T. Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 5 metrics updated, 1 material. Largest Δ: Market Cap ~¥1.4T (~$9.5B)→~¥1.1T. Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20260902-221832)]]
### 2026-08-14
- Initial thesis created. Conviction: low — genuine AI-MLCC demand tailwind and #1 auto-grade high-temp/high-V niche, but at ~85x trailing / ~41x fwd the market prices a structural frontier winner Taiyo Yuden is not: the OP spike is substantially 2026-27 shortage rent (ROIC 3.4%, net debt ¥71B, 23% GM), it is locked out of the 008004 chemistry gate anchoring Murata, and follower shortage margins historically give back. Low (not close) because the demand is real and the 800VDC high-V/high-temp niche is a genuine unpriced call option.
- Addressed user callouts: auto/high-V leadership mechanism + server catch-up → new §Industry Context subsection; precision added (Murata leads broad auto-grade ~50%; TY #1 only in extreme-spec X8R/X8L/1000V tier — a defended niche by focus + qual stickiness, not an owned gate) + embedded-MLCC world-first (1005/22µF Niigata) added to insight #3 observable — conviction unchanged (low): the flank path is the bull option already carried, now with a concrete product observable.
### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail; ~85× already prices AI-MLCC pipeline); product-org matched, rem omits ROIC. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — MLCC Tight (35W vs 12W); high-C gap widening on AI servers while low-C prices fall — conviction unchanged (low).

### 2026-10-26
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]: A 35-wk MLCC lead time is the shortage-rent condition the thesis describes; SEMCO vs LG Innotek split (profit follows mix) matches the follower-multiple caution — conviction unchanged (low), status draft.

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: SEMCO 8x AI MLCC demand guide moves the LOW leg (book-to-bill <1.0, spot premiums compressing) further away; SEMCO ABF bundling is a competitive risk — conviction unchanged (low).

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: weak match — SEMCO 8 AI MLCC LTAs >₩5T and 2027 lock-ups ("land-grab") push the LOW leg (book-to-bill <1.0) further away; Murata ¥1T capacity is the long-dated supply response — conviction unchanged (low).

### 2026-11-05
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: weak match — SEMCO's H1 2027 peak dating puts a date on when the shortage rent starts giving back, the setup for the LOW leg (book-to-bill <1.0, spot premiums compressing); touched, not fired — conviction unchanged (low).

### 2026-12-06
- Status change: status draft→active, set by rule (1 callout in the note) — conviction unchanged (status only)

### 2026-12-09
- Underwriting review: November profit raise and lower share price materially reduced the earnings hurdle — conviction unchanged.

### 2026-12-29
- Regional re-underwrite: customer receipts explain all first-half operating cash growth; in-house materials development verified — conviction unchanged, post-expansion margin remains untested.

### 2026-12-31
- Numbers refresh: 5 metrics updated (5 FMP), 1 material. Revenue Growth +16.0% YoY→+4.1% YoY (-11.93pp). Left unchanged (no usable FMP data): FCF Yield. Snapshot: [[_Archive/Snapshots/6976 - Taiyo Yuden (pre-numbers 20261231-013433)]]
