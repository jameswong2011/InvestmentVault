---
date: 2026-11-21
tags: [research, semiconductors, hbm, memory, custom-silicon, tpu, '000660', DRAM, AVGO, MU, '2454']
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://xenospectrum.com/en/google-hbm-direct-broadcom-markup/'
source_type: news
propagated_to: ['000660', AVGO, MU, '2454', NVDA]
---

<!-- vault_filename: 2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news.md -->

# Google Direct HBM Buying Bypasses Broadcom Markup

## Thesis Delta

The headline consensus, carried by the brief's "Google bypasses Broadcom, pressures memory margins" framing, treats Bernstein's ~$50B TPU savings figure as money coming out of HBM makers' pockets. This source shows that reading is a category error. Bernstein holds the HBM purchase price **identical** under both routes, so the entire saving is margin that Broadcom would no longer earn, not price that SK hynix, Samsung or Micron would give up. Even that figure depends on one undisclosed assumption: if Broadcom's actual HBM markup is the 15–20% Counterpoint observes rather than the ~150% implied by Bernstein's 60% gross margin, the HBM-related saving drops from ~$39B to ~$3.9–5.2B. For [[Theses/000660 - SK Hynix]] the direct read is therefore **neutral to mildly positive**: Google dealing directly with memory makers rewards whoever is involved at the design stage, and SK hynix has reportedly proposed co-designing custom HBM for TPUs. The real memory-margin risk in the article sits elsewhere, in the spread of long-term contracts with **price caps** and in SemiAnalysis's ~30% cut to its 2028 HBM shipment forecast. The pressure point named by the story falls on [[Theses/AVGO - Broadcom]] (not held). No conviction trigger is touched; flag only, and conviction/status stay unchanged.

## Summary

XenoSpectrum (Y Kobayashi, published 19 Nov 2026) relays a Chosun Biz report that Google will procure HBM for its TPUs directly rather than through Broadcom. Until now Google handed Broadcom a turnkey bundle covering TPU design, packaging and HBM procurement. The new arrangement splits that bundle. Per Counterpoint Research, for the TPU v8t (codename "Zebrafish") Google designs the compute chip, MediaTek supplies the I/O chip, and Google buys the HBM itself. Counterpoint's David Wu names HBM procurement cost as the main motive. Under a turnkey model, the ASIC design house adds a 15–20% profit on top of the HBM purchase price, and that markup grows in dollar terms as HBM takes a larger share of an AI chip's bill of materials. Counterpoint expects TPU v8t and successor v8e shipments to grow from ~400,000 units in 2026 to nearly 5 million in 2028.

The core of the article is a reconstruction of Bernstein's ~$50B savings estimate. Bernstein assumes 6 million TPU v8t units over a one-to-two-year product life, at a per-unit cost of $8,434 on the MediaTek route versus $16,996 on the Broadcom route. The $8,562 gap times 6 million gives ~$51.4B. The gap comes entirely from margin assumptions. On the MediaTek route Bernstein applies a 40% gross margin to logic and packaging only and lets Google buy HBM at cost. On the Broadcom route it applies a 60% gross margin to the whole supply, HBM included. The author stresses that a 60% gross margin equals a **150% markup on cost**, meaning the HBM is resold at 2.5 times what it cost. Back-solving the reported totals (the author's calculation, not a Bernstein disclosure) gives an HBM cost of ~$4,345 per unit and logic/packaging of ~$2,453. The HBM markup then accounts for ~$6,518 per unit, about 76% of the gap and ~$39.1B over 6 million units. The other ~$2,044 per unit (~$12.3B) comes from the 60% vs 40% margin on logic and packaging.

Swapping in Counterpoint's 15–20% markup cuts the HBM-related saving to ~$652–869 per unit, or ~$3.9–5.2B, a gap of roughly 7.5–10x versus Bernstein. Keeping Bernstein's logic/packaging assumption, the total falls to ~$16.2–17.5B. The author notes the Broadcom–Google contract terms are not disclosed, so neither figure can be confirmed; the only clear conclusion is that the headline is a function of the assumed Broadcom margin.

The article then separates this from memory pricing. A Chosun Biz industry source says suppliers currently hold the advantage because of HBM shortages and existing contracts, but some long-term contracts already carry **price caps**, and buyer bargaining power could grow over time. Demand forecasts are softening at the edges: SemiAnalysis cut its 2028 HBM shipment forecast ~30% (9.0 EB to 6.4 EB) and its 2028 AI accelerator spend forecast 28% ($1.054T to $758B), partly on the possibility of falling HBM prices. Morgan Stanley sees capex at eight major companies rising ~75% in 2027 and only ~7% in 2028. Supply stays tight near term: SK hynix said in October that contracts with 14 major customers cover more than half of its 2027–2028 capacity, and Korea Herald sources say HBM shipments cannot be raised quickly even with new customers. The author concludes that the near-term competition is shifting from discounting to **design-stage involvement**, because HBM4 and HBM4E allow custom designs tailored to a customer's chip. SK hynix has proposed co-designing custom HBM with Google, while Samsung has a July memorandum with Broadcom pointing to more than $200B of cooperation through 2030, which is not a confirmed HBM order. Neither Korean maker has a confirmed TPU HBM order.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Original report | Chosun Biz, relayed by XenoSpectrum on 19 Nov 2026 | [1× web: xenospectrum.com] |
| New TPU v8t ("Zebrafish") split | Google compute die; MediaTek I/O die; Google buys HBM direct | [1×: Counterpoint via XenoSpectrum] |
| Turnkey HBM markup (Counterpoint) | 15–20% on HBM purchase price | [1×: Counterpoint] |
| TPU v8t + v8e shipments | ~400k (2026) to nearly 5M (2028) | [1×: Counterpoint] |
| Bernstein unit assumption | 6M TPU v8t over ~1–2 year product life | [1×: Bernstein via Chosun Biz] |
| Per-unit cost, MediaTek route | $8,434 | [1×: Bernstein via Chosun Biz] |
| Per-unit cost, Broadcom route | $16,996 | [1×: Bernstein via Chosun Biz] |
| Per-unit gap / total | $8,562 / ~$51.4B (reported as ~$50B; ~¥8.2T at ¥159) | [1×: Bernstein; arithmetic by author] |
| Margin assumptions | 40% GM on logic+packaging (MediaTek) vs 60% GM on full supply incl. HBM (Broadcom) | [1×: Bernstein] |
| 60% GM as markup | ~150% on cost (2.5x resale) | [est.: author arithmetic] |
| Back-solved HBM cost / logic+pkg cost | ~$4,345 / ~$2,453 per unit | [est.: author back-calc, not Bernstein] |
| HBM-related saving, Bernstein | ~$6,518/unit, ~76% of gap, ~$39.1B | [est.: author] |
| HBM-related saving, Counterpoint markup | ~$652–869/unit, ~$3.9–5.2B | [est.: author] |
| Logic/packaging saving | ~$2,044/unit, ~$12.3B | [est.: author] |
| Total saving, Counterpoint markup | ~$16.2–17.5B | [est.: author] |
| SemiAnalysis 2028 HBM shipments | 9.0 EB to 6.4 EB (~−30%) | [1×: SemiAnalysis via XenoSpectrum] |
| SemiAnalysis 2028 AI accelerator spend | $1.054T to $758B (−28%) | [1×: SemiAnalysis via XenoSpectrum] |
| Morgan Stanley capex, 8 majors | ~+75% 2027; ~+7% 2028 | [1×: Morgan Stanley via XenoSpectrum] |
| SK hynix contract cover | 14 major customers > half of 2027–28 capacity (Oct) | [1×: SK hynix via XenoSpectrum] |
| Samsung–Broadcom MOU (July) | >$200B cooperation through 2030; not confirmed HBM orders | [1× web: xenospectrum.com] |
| Long-term HBM contracts | Some already include price caps | [1×: Chosun Biz industry source] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] (HBM pricing power / sold-out 2027–28 assumption):** this **does not challenge** the pricing-power leg on the evidence given, because Bernstein's model keeps HBM purchase cost flat and SK hynix says over half of 2027–28 capacity is under contract with 14 customers. It **adds two watch items**. First, buyer leverage: as hyperscalers buy HBM directly, the article flags the spread of price-capped long-term contracts as the indicator to track in SK hynix, Samsung and Micron earnings disclosures. Second, the 2028 demand slope: SemiAnalysis's ~30% cut to 2028 HBM bits is the most direct bear input in the piece. On the positive side, the shift to direct, design-stage relationships plays to SK hynix's reported proposal to co-design custom HBM for Google TPUs. The mental-model point is a **value-layer shift**: the intermediary (Broadcom) margin layer is being removed, and the memory layer's relative position improves if it wins design-in. Flag only; conviction unchanged.
- **[[Theses/MU - Micron Technology]] (HBM share and pricing):** same mechanism as SK hynix and no Micron-specific facts. Context only.
- **[[Theses/AVGO - Broadcom]] (custom-ASIC turnkey economics):** this **challenges** the assumption that Broadcom keeps procurement margin on TPU HBM. How large the hit is depends on the undisclosed actual markup (~$39B vs ~$3.9–5.2B of HBM-related saving over the v8t life). Not held.
- **[[Theses/2454 - MediaTek]] (Google TPU I/O die):** **supports** MediaTek's role as the second TPU design partner on v8t. Not held.
- **[[Theses/NVDA - Nvidia]] (GPU vs custom-ASIC cost competitiveness):** the source does not mention Nvidia. My inference only: a lower all-in TPU cost, whether by ~$16B or ~$50B, narrows the cost gap between Google's own silicon and merchant GPUs. Low-signal; no trigger touched.
- **Low-signal for this source:** [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]] (NAND, not discussed), [[Theses/NBIS - Nebius Group]], [[Theses/PLTR - Palantir]], [[Theses/NET - Cloudflare]], [[Theses/SPCX - SpaceX]], [[Theses/AEHR - Aehr Test Systems]]. No supported transmission.

## Portfolio Impact

- **000660 SK Hynix (High):** the headline is worse than the substance. The $50B is Broadcom margin, not HBM price. The live risks for the position are price caps in long-term contracts and the SemiAnalysis 2028 bit cut, not this procurement change. If a sell-off follows the "pressures memory margins" framing, the article argues it misreads the arithmetic. Direct Google relationships favour the supplier that co-designs custom HBM4/HBM4E, which is where SK hynix is positioned.
- **DRAM ETF (Low):** exposure to the same memory-pricing debate. The article's indicators (price caps, 2028 HBM bit forecasts, Morgan Stanley's 2028 capex slowdown to ~+7%) matter more for the basket than Google's sourcing route.
- **NVDA (Medium):** indirect at most (see above).
- **MRVL (Low):** not in the source. My inference only: Google unbundling design and procurement from its ASIC partner is a template other hyperscalers could apply to custom-silicon houses, which would cap pass-through margin across the group.
- **6857 Advantest (Low):** not in the source. Counterpoint's TPU volume path (~400k to nearly 5M units by 2028) is a unit-volume tailwind for accelerator test regardless of who buys the HBM; inference only.
- **LRCX / AMAT / KLAC (Low):** not in the source. A ~30% lower 2028 HBM bit forecast, if it holds, would weigh on memory capex intensity; inference only.
- **PLTR, NBIS, SPCX, NET, SNDK, 285A, AEHR:** no transmission.

## Source Excerpts

> "the estimate assumes the purchase cost of HBM is the same under both approaches, so the HBM-related savings correspond to the profit Broadcom adds on top. It does not factor in any drop in the selling prices of Samsung Electronics, SK hynix, or Micron." (XenoSpectrum)

> "under Bernstein's assumptions the HBM-related savings are about $39 billion, whereas using Counterpoint's markup they shrink to about $3.9 billion–$5.2 billion." (XenoSpectrum)

> "for now the makers hold the advantage because of HBM supply shortages and existing contracts, but ... some long-term contracts already include price caps, and buyers' bargaining power could grow over time." (industry source via Chosun Biz, paraphrased by XenoSpectrum)

> "Memory makers that join Google's TPU development early may therefore be able to win long-term supply contracts while helping shape product specifications." (XenoSpectrum)

The source's simultaneous-equation block rendered as images and did not extract; the back-solved values ($4,345 HBM, $2,453 logic and packaging) are stated in its text and table.

Also reported by: https://www.trendforce.com/news/2026/11/18/news-google-reportedly-eyes-direct-hbm-purchases-for-tpus-reducing-broadcom-related-costs/ (shorter Chosun Biz relay with no margin breakdown; adds Anthropic's "Anthropic Direct" leasing strategy and TrendForce's CSP capex projection of $957B in 2026). Also: https://www.vlsi.kr/en/google-hbm-direct-sourcing-en/ (same decomposition) and https://www.digitimes.com/news/a20261119VL217/google-hbm-broadcom-mediatek-2027.html (headline only, not read).
