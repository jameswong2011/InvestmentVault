---
date: 2026-10-05
tags: [research, daily-intel-triage, deep-dive, DRAM, HBM, NAND, MU, 000660, SNDK, 285A, NVHBM, valuation, memory-cycle]
sector: DRAM & HBM Memory
ticker: MU
source: 'https://brodoginvestment.substack.com/p/mufq4-fy26'
source_type: deep-dive
propagated_to: [MU, 000660, SNDK, 285A, LRCX, AMAT, KLA, NVDA]
---

# Brodog Investment — Micron (MU) FQ4 FY26 Deep Analysis: DRAM-over-HBM Margin Inversion, 6.1x Peak-Discount Multiple, 1δ EUV and 2H28 Supply Cluster

## Thesis Delta

Consensus (sell-side 45/49 Buy, mean PT ~$1,520) prices Micron's print as "tight-through-2028 scarcity rent" with HBM as the premium layer, yet the tape refuses to pay for it — MU closed 2 Oct only +0.9% vs the pre-print close at **6.1x FY27 consensus EPS**; this Traditional-Chinese free deep-dive (Brodog Investment, posted 4 Oct UTC) reframes both sides of that gap. Its incremental claims over [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]] and [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]] are: (1) **conventional DRAM, not HBM, is now the highest-margin memory** (CDBU/MCBU ~90% GM vs HBM-heavy CMBU 83%), so 2027 HBM repricing is *catch-up to commodity*, not premium expansion — which means the layer most exposed to a commodity roll is now the layer carrying the most margin; (2) the 6.1x multiple back-solves to a market-implied **normalized EPS of ~40–60% of FY27 (≈ FY26's $75.52)**, i.e. the market is pricing "2027 is the peak, ~2029 returns to 2026 earnings"; (3) **FQ1 guide implies blended ASP growth decelerating to single-digit/low-double-digit QoQ** (vs DRAM high-teens / NAND ~30% in FQ4), the second-derivative tell the vault's own cycle dashboard uses as the staged-exit trigger; (4) the risk map is Micron's **own 2H CY28 three-site cluster** (ID2, Japan DRAM, Singapore NAND) plus a **fully EUV-dependent 1δ node in 2H CY27**, pointing to 2029 as the inversion window. For the owned sleeve — [[Theses/000660 - SK Hynix]] (High in the live book), [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]], DRAM ETF — the delta is not "more tightness" (already filed) but "tightness is now *priced as peak*, and margin leadership has migrated from HBM to commodity DRAM," which raises the value of contracted HBM floors relative to commodity torque. Conviction-trigger touches (flag-only, for `/sync`): MU **→ HIGH leg 2 "caps off"** is contradicted (3/4 of SCA revenue sits under floor/ceiling frameworks); **000660 LOW** leg "HBM pricing −10%+ YoY" moves further from firing (2027 HBM repriced "significantly" up); the DRAM-cycle macro "QoQ increments fall to single digits" dashboard row is **approaching** on realized blended ASP (author inference, not a contract print). No conviction or status change.

## Summary

The post's organizing tension is stated in its subtitle: supply cannot catch demand through 2028, yet the market will only pay six times earnings. The author (Brodog Investment) restates Micron's FQ4 FY26 print — $54.23B revenue (+31% QoQ, +379% YoY), 87.0% GM, $33.42 non-GAAP EPS, $43.97B operating cash flow, FY26 revenue $133.19B (3.56x FY25) with DRAM alone above $100B — and FQ1 FY27 guidance of $61.5B ±$1.5B and EPS $38.15 ±$1.00, which the author puts ~7% and ~8% above consensus. Against management's first-ever 2028 call ("supply-demand in 2027 and 2028 will be tighter than 2026; we cannot see when it returns to balance"), the stock went from a $1,065.11 close on 30 Sep to $1,074.89 on 2 Oct (+0.37% after hours, +3.03% on 1 Oct, −2.05% on 2 Oct). The essay is structured in three stages borrowed from Graham's weighing-machine/voting-machine metaphor plus a risk-control stage: what the business is (weighing), what the market is pricing (voting), and how to size it (risk control). Its conclusion is deliberately unheroic: participate lightly (1–2%), expected value ~+14% on a 1.29:1 reward/risk, because the biggest risk is not in the income statement but in Micron's own capacity timetable.

The weighing-machine stage's most original contribution is the decomposition of *where* the growth and margin sit. Growth is almost entirely price: DRAM bits grew only mid-single-digit while DRAM revenue rose 27%; the author computes that the quarter's $12.77B revenue increase carried $12.01B of incremental gross profit — a **~94% incremental gross margin**, price flowing nearly one-for-one to profit. By business unit, HBM-heavy Cloud Memory (CMBU) held 83% GM flat because "higher HBM mix" offset price, while Core Data Center (CDBU, OEM servers) and Mobile & Client (MCBU) both reached ~90%. The author calls this a full reversal of the past two years' structure: HBM used to be the premium product; now conventional DRAM, starved of wafers by HBM's trade ratio, has inflated faster. Micron's "significant" 2027 HBM repricing is therefore framed as closing a gap *against* commodity DRAM, with most 2027 HBM bits already placed. The strongest engine in the quarter was not HBM but CDBU (+56% QoQ vs CMBU +18%), which the author ties to management's claim that agentic AI runs on CPUs and pulls LPDDR, DDR and SSD content, with server units growing in the teens in both 2026 and 2027 — making DRAM, "not logic or power," the data center's first bottleneck. NAND has become a data-center product: data-center SSD revenue near $10B in the quarter, >10x YoY and >2/3 of NAND revenue, driven by KV-cache offload (context-memory storage) and SSD displacing HDD. Two demand caveats are elevated: price is already destroying consumer demand (MCBU bits down two straight quarters; PC/phone units possibly down double digits; management did not deny elasticity when asked), and data-center demand is "suppressed" — 2026 server content growth ran slightly below expectations because customers de-spec memory to maximize compute shipments, which management agreed would be back-filled immediately if supply appeared. The author treats that latent de-spec demand as the most persuasive bull argument: even an upside supply surprise in 2027 would not quickly become surplus.

On supply, the post asks why bit supply decelerates while CapEx surges and gives management's four reasons: HBM's rising wafer share with each generation (HBM3E → HBM4 → HBM4E) carrying a higher trade ratio; diminishing bit gains per node shrink; cleanrooms, not tools, as the true bottleneck; and the lag from fab opening to meaningful output. Industry DRAM bit growth is shown as mid-20s% in CY26 decelerating to low-20s% in CY27 and CY28, NAND low-20s% then mid-20s%; Micron DRAM roughly in line with industry, Micron NAND below. The author then turns Micron's own fab timetable into a risk map: Singapore HBM packaging early 2027 (ahead of plan), Idaho ID1 first wafers mid-2027, Taiwan Tongluo meaningful shipments mid-2027, then **ID2, the Japan DRAM expansion and the new Singapore NAND fab all landing in 2H/late 2028**, New York 2030. If competitors' cleanrooms arrive in the same window, 2029 is the most likely supply-demand flip. On technology, the post asserts the next node 1δ enters volume production in 2H CY27 and is **fully EUV-dependent** (attributed to the call), lists the NVIDIA custom HBM4E (NVHBM) for next-generation GPUs and NVLink Fusion as an industry first, and names weaknesses: Micron's HBM share only roughly equals its overall DRAM share (not a leader), the HBM4E base die moves to a foundry process (narrowing differentiation vs the HBM4 generation), NAND bit growth trails industry, and an **ITC complaint by a patent holder seeking to block imports of Micron HBM** that was not raised on the call. On the SCA debate, the post credits cash prepayment plus take-or-pay as unprecedented in memory but lists three limits: floors and ceilings cut both ways (3/4 of SCA revenue is under pricing frameworks, so realized price lags spot in a rising market), 35% is not 100% (65% of revenue still floats), and long contracts are untested in a downturn — the $32B of prepayments is only about one-fifth of the ~$150B RPO.

The voting-machine stage does the valuation work the 1 Oct note did not. Stripping the $12.3B of SCA prepayments (a liability that unwinds against shipments) from FQ4's $33.2B adjusted FCF leaves ~$20.9B — still huge but ~37% below headline; net cash jumped from $24.4B to $68.3B with a large share from prepayments; inventory days rose 9 to 129, odd in a "severe shortage." FQ1's +13.4% revenue guide on single-digit bit growth implies ASP growth of single-digit to low-double-digit, a visible slowdown; the 75 bp GM dip is a one-off (capitalized FY26 bonus flowing through COGS), and management says FQ1 is FY27's GM trough. FY27 consensus is $274.7B revenue (+106%) and $176.42 EPS (+134%); reaching it from the $61.5B FQ1 base needs ~7.4% average QoQ growth in FQ2–FQ4, while zero growth still yields $246B — the author's FY27 "floor" absent price reversal. At $1,074.89 (~$1.21T market cap, ~$1.14T EV), MU trades 14.5x TTM, 7.0x annualized FQ1 guide, 6.1x FY27 consensus. Back-solving at 10x/12x/15x "normalized" multiples gives implied normalized EPS of $107.5/$89.6/$71.7 — 39–59% below FY27 consensus and roughly FY26's $75.52. The author's history check: in the last supercycle MU peaked in May 2018 while EPS peaked in FQ4 FY18 (Aug 2018), fell ~54% (2018 high ~$61, low ~$28), and the top printed at only ~5x FY18 EPS (~$12). Hence "the market is pricing the peak, not the growth." Positioning confirms the tension: 49 analysts (36 Strong Buy, 9 Buy, 4 Hold, 0 Sell), mean/median PT $1,520/$1,545, but a low of $361; post-print PTs mostly raised into a ~$1,250–1,900 band with one cut to $700; buy-side whisper reportedly above public consensus so a beat-and-raise only cleared the bar. Scenarios: bull FY28 EPS $230 × 7.0 = $1,610 (+49.8%), base FY27 $176.42 × 7.5 = $1,323 (+23.1%), bear FY28 $110 × 6.0 = $660 (−38.6%), probability-weighted (25/50/25) ~$1,229 (+14.3%), Beta 2.22. The author's admitted uncertainty is the precise inverse of the vault's L1 debate: if prepay/take-or-pay genuinely changes memory's bargaining structure, or agentic AI puts CPU-server memory on a multi-year growth path, then "peak discount" itself is the wrong framework — but that can only be verified by living through one demand slowdown.

## Framework / Mental Model

**Framework name:** Weighing machine → Voting machine → Risk control (three-stage cyclical-equity underwriting), with two embedded tools — a *demand-hardness typology* and a *peak-discount back-solve* — and a trigger-gated *sizing ladder*.

**Components:**

1. **Weighing machine (fundamentals):** decompose growth into price vs bits, and margin by business unit, to locate where economic rent sits. Output here: price-led growth, ~94% incremental GM, conventional DRAM GM > HBM GM.
2. **Demand-hardness typology** (author's own hardness ratings applied to company statements):
   - *Hardest* — AI accelerators/HBM: contract-locked, concentrated customers, tied to GPU generations.
   - *Hard but unproven* — CPU servers/agentic AI: emerged in the past year; not yet tested through a full cycle.
   - *Medium-high* — data-center SSD: KV-cache offload plus HDD displacement are technically sound, but SSD-for-HDD substitution is highly price-sensitive.
   - *Softest* — PC/phone: demand destruction already visible.
   - *Long-dated option* — physical AI (L4+ vehicles >200GB memory; humanoids): limited 2027 contribution.
3. **Voting machine (market-implied expectations):** take the current price, apply a range of "normalized" multiples (10x/12x/15x), and back out the normalized EPS the market must be assuming; compare with consensus peak EPS. If implied normalized EPS ≈ prior-year earnings, the market is pricing a round trip, not growth.
4. **Risk control (via negativa + scenarios):** first eliminate the false premise ("memory is no longer cyclical" — rejected because SCAs cover only ~35% of revenue and Micron itself expands heavily in 2028), then ask "how much is earned before the downturn and how much is already discounted." Scenario EPS × scenario multiple → reward/risk and probability-weighted value.
5. **Sizing ladder with observable gates:** light 1–2% at current price; medium 3–5% only if the December FQ1 print shows QoQ growth in the FQ2 guide, GM back above 87%, and a meaningful buyback; heavy >5% only if price falls below ~$900 (~5x FY27 consensus) *and* evidence shows 2028 industry supply growth not exceeding low-20s%. **Reduce signals:** QoQ ASP decline; customers demanding renegotiation of non-HBM SCAs; a major competitor sharply raising 2028 CapEx.

**Methodology for reuse:** apply the same back-solve to [[Theses/000660 - SK Hynix]] (thesis Key Metrics carries P/E TTM ~7.8x after the 30 Sep refresh) and to the DRAM ETF sleeve: compute implied normalized EPS at 10–15x and compare to the prior fiscal year. Where implied normalized earnings ≈ last year's, the multiple is already a peak-discount and further downside must come from earnings falling *below* the prior year, not from de-rating alone.

## Evidence

### Incremental vs vault (what this note adds)
| Item | Already in vault? | This source | Tag |
|---|---|---|---|
| Conventional DRAM GM (CDBU/MCBU ~90%) > HBM-heavy CMBU (83%) stated as a structural inversion | Segment GMs in 1 Oct note; inversion not drawn | Explicit "HBM was premium, now lowest-margin" reading | [1×: brodoginvestment.substack.com] |
| Incremental GM FQ4 | No | ~94% (+$12.77B rev → +$12.01B GP) | [1×: brodog, author calc] |
| FCF ex-SCA prepay | No | ~$20.9B (−37% vs $33.2B adj. FCF) | [1×: brodog, author calc] |
| Prepay as share of RPO | No | $32B / ~$150B ≈ one-fifth | [1×: brodog, author calc] |
| FQ1 implied ASP growth | No | Single-digit to low-double-digit QoQ (vs DRAM high-teens / NAND ~30% in FQ4) | [1×: brodog, author inference] |
| FY27 consensus | No | Rev $274.7B (+106%); EPS $176.42 (+134%) | [1×: brodog, market data] |
| P/E on FY27 consensus | Macro note cites "6–7x forward" (Jul) | 6.1x at $1,074.89 (2 Oct) | [1×: brodog] |
| Implied normalized EPS | No | $107.5 / $89.6 / $71.7 at 10x / 12x / 15x | [1×: brodog, author calc] |
| 1δ node | 1 Oct: "next-gen nodes 2H CY27" | 1δ volume 2H CY27, fully EUV-dependent | [1×: brodog, attributed to call] |
| ITC complaint vs Micron HBM imports | No | Patent-holder complaint seeking exclusion of Micron HBM | [1×: brodog, "industry data"] |
| MU HBM share vs DRAM share | No | HBM share ≈ overall DRAM share; "not a leader" | [1×: brodog] |
| MU FY27 China revenue exposure | No | Falling to single-digit % | [1×: brodog, attributed to call] |
| Sell-side distribution | No | 49 analysts; 36 SB / 9 B / 4 H / 0 S; mean $1,520, median $1,545, high $2,200, low $361 | [1×: brodog, via media/aggregators] |

### FQ4 FY26 P&L (cross-checks the 1 Oct earnings note)
| Metric | FQ4-26 | FQ3-26 | FQ4-25 | QoQ | YoY | Tag |
|---|---|---|---|---|---|---|
| Revenue ($M) | 54,229 | 41,456 | 11,315 | +31% | +379% | [2 sources: brodog + 2026-10-01 transcript note] |
| Gross margin | 87.0% | 84.9% | 45.7% | +210 bps | +4,130 bps | [2 sources] |
| Opex ($M) | 2,568 | 1,518 | 1,214 | +69% | +112% | [1×: brodog] |
| Operating margin | 82.3% | 81.2% | 35.0% | — | — | [2 sources] |
| Net income ($M) | 38,398 | 28,857 | 3,469 | +33% | +1,007% | [1×: brodog] |
| Non-GAAP diluted EPS | $33.42 | $25.11 | $3.03 | +33% | +1,003% | [2 sources] |
| GAAP diluted EPS | $32.87 | $24.67 | $2.83 | — | — | [1×: brodog] |
| GAAP opex one-off | $0.5B patent-licensing charge | | | | | [1×: brodog] |

### Product and BU mix
| Slice | Revenue | QoQ | YoY | Bits / ASP or GM | Tag |
|---|---|---|---|---|---|
| DRAM | $39.77B (73%) | +27% | — | Bits mid-single-digit; ASP high-teens | [2 sources] |
| NAND | $14.10B (26%) | +42% | — | Bits ~10%; ASP ~30% | [2 sources] |
| CMBU (hyperscale: HBM, DRAM, SSD) | $16.28B (30%) | +18% | +258% | GM 83%, flat | [2 sources] |
| CDBU (OEM server / DC) | $18.00B (33%) | +56% | +1,042% | GM 90%, +290 bps | [2 sources] |
| MCBU (mobile / PC) | $13.11B (24%) | +14% | +249% | GM 90%, +260 bps | [2 sources] |
| AEBU (auto / embedded) | $6.82B (13%) | +47% | +376% | GM 84%, +470 bps | [2 sources] |
| Data-center SSD | ~$10B | — | >10x | >2/3 of NAND revenue | [2 sources] |

### Supply and capacity
| Item | Figure | Tag |
|---|---|---|
| Industry DRAM bit growth | CY26 mid-20s% → CY27 low-20s% (decel) → CY28 low-20s% | [1×: brodog, mgmt] |
| Industry NAND bit growth | CY26 low-20s% → CY27 mid-20s% → CY28 mid-20s% | [1×: brodog, mgmt] |
| Micron vs industry | DRAM ≈ industry; NAND below industry | [1×: brodog] |
| Singapore HBM packaging | First output early 2027 (ahead of plan) | [2 sources] |
| ID1 / Tongluo | First wafers mid-2027 / meaningful shipments mid-2027 | [2 sources] |
| ID2 / Japan DRAM / Singapore NAND | Late 2028 / late 2028 / 2H 2028 | [2 sources] |
| New York fab 1 | First wafers 2030 | [2 sources] |
| FY27 CapEx | H1 ~$25B, H2 higher; construction growth ≫ equipment | [2 sources] |

### SCA and cash
| Item | Figure | Tag |
|---|---|---|
| SCAs signed | 26 (+10 this quarter), across all BUs | [2 sources] |
| Revenue coverage to 2030 | >35% (DRAM bits slightly <35%, NAND bits slightly >) | [1×: brodog split] |
| Pricing | 3/4 under frameworks, mostly floor/ceiling; 1/4 periodic market repricing | [2 sources] |
| Customer commitments | $32B, mostly cash prepay; tenor to 2031 | [2 sources] |
| RPO | ~$150B | [2 sources] |
| FY27 output committed | >75% | [2 sources] |
| OCF FQ4 / FY26 | $43.97B (81% of rev) / $89.68B (67%) | [1×: brodog] |
| Net CapEx FQ4 / FY26 | $10.77B / $27.37B | [1×: brodog] |
| Adj. FCF FQ4 / FY26 | $33.20B / $62.31B | [2 sources] |
| SCA prepay in FQ4 OCF | $12.3B | [2 sources] |
| FCF ex-prepay | ~$20.9B | [1×: brodog, author calc] |
| Net cash | $24.4B → $68.3B | [2 sources] |
| Inventory days | 129 (+9 QoQ) | [2 sources] |

### FQ1 FY27 guide and FY27 framing
| Item | FQ1-27 guide | FQ4-26 actual | Change | Tag |
|---|---|---|---|---|
| Revenue | $61.5B ±$1.5B | $54.23B | +13.4% (range +10.6% to +16.2%) | [2 sources; % = author calc] |
| Gross margin | ~86.25% | 87.0% | −75 bps | [2 sources] |
| Opex | ~$2.06B | $2.57B | ~−$0.51B (FQ4 one-off comp rolls off) | [2 sources] |
| EPS | $38.15 ±$1.00 | $33.42 | +14.2% | [2 sources] |
| Tax rate | ~15.5% | — | — | [1×: brodog] |
| Net CapEx | ~$11.5B | $10.77B | — | [2 sources] |
| FY27 opex | +~$2.5B (R&D + comp); R&D ex-comp +>$1B YoY | | | [1×: brodog] |
| Capital return | Step-up from 9 Dec 2026; long-run 100% of excess cash | | | [2 sources] |

### FY27 revenue sensitivity (author model, base = FQ1 midpoint)
| Avg QoQ FQ2–FQ4 | FY27 revenue | vs consensus $274.7B |
|---|---|---|
| 0% | $246.0B | −10.5% |
| 3% | $257.3B | −6.3% |
| 5% | $265.1B | −3.5% |
| 8% | $277.1B | +0.9% |
| 10% | $285.4B | +3.9% |
All rows [1×: brodog, author calc]; ~7.4% avg QoQ needed to hit consensus.

### Valuation and positioning (2 Oct close)
| Metric | Figure | Tag |
|---|---|---|
| Price / mkt cap / EV | $1,074.89 / ~$1.21T / ~$1.14T | [1×: brodog] |
| P/E TTM / FQ1-annualized ($152.6) / FY27 cons ($176.42) | 14.5x / 7.0x / 6.1x | [1×: brodog] |
| FY26 FCF yield | 5.1% (≈4.1% ex-prepay) | [1×: brodog] |
| 52-week range / Beta | $179.61–$1,255.00 / 2.22 | [1×: brodog] |
| Implied normalized EPS @10x / 12x / 15x | $107.5 (−39%) / $89.6 (−49%) / $71.7 (−59%) vs FY27 cons | [1×: brodog, author calc] |
| 2018 analog | Price peak May 2018; EPS peak FQ4 FY18; ~−54% ($61 → $28); ~5x FY18 EPS (~$12) at top | [1×: brodog, historical] |
| Scenarios bull / base / bear | $1,610 (FY28 $230 × 7.0) / $1,323 (FY27 $176.42 × 7.5) / $660 (FY28 $110 × 6.0) | [1×: brodog, bull/bear EPS author-assumed] |
| Reward/risk; prob-weighted value | 1.29:1; ~$1,229 (+14.3%) at 25/50/25 | [1×: brodog, author calc] |
| GM sensitivity at constant unit cost | ASP −35% → GM ~80%; ASP −50% → GM ~74% | [1×: brodog, illustrative] |

## Contradiction Check

**Net: low-to-moderate signal on direction (confirms tightness already logged), high signal on *pricing* and *margin location*. It challenges two load-bearing framings in the owned sleeve and supports the MU do-not-own file; no conviction or status change.**

- **[[Theses/000660 - SK Hynix]] — Key Non-consensus Insight #4 (CXMT legacy-DRAM commoditization) and Risk #6 (commodity DRAM down-cycle compresses blended margin):** the thesis treats commodity DRAM (~40% of SKH DRAM revenue) as the lower-quality layer that CXMT eventually compresses. This source says the margin hierarchy has inverted — at Micron, commodity/OEM-server DRAM (~90%) out-earns HBM-weighted cloud (83%). If the same holds at SK Hynix, Risk #6 is larger than modeled: a commodity roll in 2028–29 hits the *highest*-margin layer, and the blended-margin hit could exceed the thesis's 300–500 bps band. **Challenges** Risk #6 sizing; flag for `/sync` to test against SKH segment disclosure. Conversely, it **supports** Outstanding Q5 (does HBM enter Goldman-style oversupply / −10–15% price?): Micron says 2027 HBM is mostly placed at significantly higher prices, so the LOW trigger leg "realized HBM pricing −10%+ YoY" moves further from firing. HBM becomes the *defensive*, contracted layer rather than the torque layer — consistent with the DRAM-cycle macro's "cut commodity-torque exposure first, HBM-qualified leader last" sequencing. Mental-model fire: Industry #8 (architecture transitions remap the bottleneck — HBM's trade ratio moved scarcity rent onto conventional DRAM).
- **[[Theses/000660 - SK Hynix]] — Insight #1 (share erosion 62% → 45% by 2030):** the source's competitive read ("Micron HBM share ≈ its overall DRAM share, not a leader"; HBM4E base die outsourced, narrowing differentiation) is mildly **supportive** of SKH's lead holding through HBM4E, but the ITC import-exclusion complaint against Micron HBM is a new, unquantified variable that, if it advanced, would shift allocation toward SKH/Samsung. Single-source, not raised on the call — log as a watch item, not evidence.
- **[[Theses/MU - Micron Technology]] — Insight "Queue ≠ rent" and Conviction Trigger → HIGH leg 2 (LTA-cap removal on the SKH 2 Jul pattern):** the source's SCA limit #1 (3/4 of SCA revenue under floor/ceiling frameworks; realized price lags spot) and its reduce signal ("customers demand renegotiation of non-HBM SCAs") directly **support** the variant that MU's paper is capped. New SCA paper is described as signed at higher prices, but inside the same floor/ceiling structure — nothing here resembles the SKH cap-off pattern. Insight "L1 is a hypothesis; the falsifier is 2018 destock": the author independently reaches the same 2018 analog (top at ~5x, −54%) and concludes "cyclicality is delayed, not eliminated" — **supports** the do-not-own hygiene. Outstanding Q "What is HBM % of revenue?" remains unanswered: the BU table is the best proxy, and the post itself only infers HBM's margin position from CMBU. Inventory days 129 (+9) is flagged as anomalous — consistent with the thesis's destock-watch. MU stays draft/low; this is a non-holding thermometer.
- **[[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]] — Monitoring dashboard row "QoQ DRAM contract increments fall to single digits → begin staged exit":** FQ1 guide arithmetic implies *blended realized* ASP growth of single-digit to low-double-digit, down from DRAM high-teens. This is not a contract print and the CFO's "double digit for cost" remark is ambiguous (author's own caveat), so the row has **not fired** but is approaching; the December FQ1 print and FQ2 guide are the test. The source's 6.1x and implied normalized EPS ≈ FY26 directly **support** the note's "equity peak Q4 2026–Q1 2027 at 5–6x peak-forward" base case and its claim that the market pays trough multiples at the peak. It **challenges** the note's supply-side framing only in timing: the author places the inversion in 2029 (Micron's 2H28 cluster), whereas the macro base case has prices rolling H2 2027. Mental-model fires: Industry #7 (units vs price: bits MSD, price high-teens = shortage; consumer units down with price up = demand destruction), #13 (classification — 6.1x says the market classifies MU as true cyclical despite SCA "semi-cyclical" structure), #18 (conflating cycle and structural — author's via negativa), #17 (supply inelasticity — cleanrooms, not tools, bind).
- **[[Theses/SNDK - SanDisk]] — Outstanding Question "Is the ~80%+ GM structure sustainable?" and Insight #2 (margin trajectory is structural):** DC SSD >2/3 of Micron NAND (~$10B/q) and NAND ASP ~+30% support the structural mix shift, but the author rates DC SSD demand only *medium-high* hardness because SSD-for-HDD substitution is price-elastic — a direct **challenge** to treating enterprise NAND as contract-grade demand. The NAND bit outlook (mid-20s% CY27–28, above DRAM's low-20s%) means NAND supply re-accelerates while DRAM decelerates — NAND is the earlier-loosening market in this map. SanDisk's LTA floors (NBM ~50% of FY27 bits) are the hedge; this source does not test them.
- **[[Theses/285A - Kioxia]] — Insight "die-supply model exploits hyperscaler custom controllers":** no issuer-specific content. Sector tape only: KV-cache offload as the DC SSD driver and Micron NAND bit growth below industry (share opportunity for the Flash Ventures JV). Low signal.
- **DRAM ETF sleeve / [[Sectors/DRAM & HBM Memory]]:** the ETF carries commodity-DRAM torque; this source says that torque is currently the highest-margin piece and priced at a peak-discount. Both "most upside if L1 is right" and "first to roll if 2H28 supply lands" — the asymmetry the sector note's Evergreen Reset diagnostic is meant to resolve.
- **Weak transmission:** [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]] — 1δ fully EUV-dependent and FY27 CapEx skewed to construction over equipment mean memory WFE intensity arrives *after* cleanrooms (late 2028+), consistent with Industry #19 (orders are a noisy demand signal). [[Theses/NVDA - Nvidia]] — NVHBM for next-gen GPUs and NVLink Fusion; already filed 4 Oct.

## Source Excerpts

Translated from Traditional Chinese by the ingesting agent; figures verbatim.

> "Memory and storage supply-demand in 2027 and 2028 will be tighter than in 2026; we cannot see when supply and demand return to balance." — management, as quoted in the post [company call]

> "This is the core tension of this piece: the company says 'demand is visible to 2028'; the market says 'I don't believe this is normal.'"

> "This quarter revenue rose $12.77B and gross profit rose $12.01B; incremental gross margin was as high as 94% — price increases flowed almost one-for-one into profit." [author calc]

> "In other words, the gross margin of conventional DRAM (CDBU/MCBU ~90%) is now higher than HBM. This is a complete reversal of the industry structure of the past two years — HBM used to be the premium product; now conventional DRAM, crowded out of capacity by HBM, has risen even more."

> "From 2H28 Micron has ID2, Japan and Singapore NAND — three new capacity sites — opening at the same time; if competitors' cleanrooms arrive in the same window, 2029 is the most likely window for this cycle's supply-demand reversal."

> "(1) 1γ is already the largest production node; the next-generation 1δ is expected to reach volume production in 2H27, fully dependent on EUV."

> "The current price implies the market believes Micron's normalized EPS is only about 40–60% of FY27 — equivalent to FY26 full-year levels ($75.52). In other words, the market is pricing '2027 is the peak, and around 2029 it returns to 2026 earnings levels.'"

> "Via negativa: if the investor's assumption is that 'memory has escaped cyclicality,' that assumption itself should be eliminated — SCAs cover only 35% of revenue and Micron itself expands heavily in 2028; cyclicality has been delayed, not eliminated."

> "If the SCA cash-prepayment and take-or-pay mechanism truly changes the memory industry's bargaining structure, or agentic AI puts CPU-server memory demand into a multi-year growth period, then 'peak discount' is itself the wrong pricing framework, and this article's base case will look conservative. But that judgment requires living through at least one demand slowdown to verify."

Also reported by: single source in the Daily Intel brief. Company figures cross-checked against [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]; base-die detail in [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]; Taiwan EUV fab colour in [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]].
