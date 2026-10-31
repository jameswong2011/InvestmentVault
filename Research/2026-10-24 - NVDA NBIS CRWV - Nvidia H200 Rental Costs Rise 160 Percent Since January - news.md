---
date: 2026-10-24
tags: [research, daily-intel-triage, news, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, NVDA, NBIS, CRWV, 000660, GPU-rental]
sector: Neoclouds & GPU-as-a-Service
ticker: NVDA
source: 'https://cryptobriefing.com/nvidia-h200-rental-costs-rise-160-percent/'
source_type: news
propagated_to: [NVDA, NBIS, CRWV, 000660]
---

<!-- vault_filename: 2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news.md -->
<!-- secondary sources used: https://huggingnews.com/ai/nvidia-h200-gpu-rental-rates-rise-160percent-since-start-of-year-d9edc231 ; https://www.a16z.news/p/charts-of-the-week-attention-is-all (section "GPUs, Still Not Obsolete" only) -->

# Nvidia H200 Rental Costs Rise 160 Percent Since January

## Thesis Delta
Consensus, and the vault's own neocloud bear frame, still treats Hopper-class rental as a depreciating asset on a 3–6 year straight line: Blackwell arrives, the prior generation re-rents lower, and the "rental rates fallen 50–70% from peaks" mechanic in [[Sectors/Neoclouds & GPU-as-a-Service]] §Investor heuristics #3 and [[Theses/CRWV - CoreWeave]] Insight #2 drives the second-cycle collateral cliff. This source implies the opposite on the 2026 tape: a16z's Ornn-Data series, reported by Crypto Briefing on 24 October 2026, has the two-year-old H200 up about 160% from 1 January to mid-October, B200 about 120%, RTX PRO 6000 about 65%, H100 about 35%, and even the six-year-old A100 above its January rate, while Nebius lifted on-demand H200 list from $4.50 to $5.40 per GPU-hour (+20%) and H100 by 17% effective 1 October 2026. For [[Theses/NVDA - Nvidia]] that is installed-base pricing power reaching back two generations, which directly contradicts the §Mental Models #18 "marginal GPU-hour is deflating" read; for [[Theses/NBIS - Nebius Group]] it is a named list-price print of the pricing power the thesis's working-hour framing assumes, on the spot tape rather than on contracted paper.

## Summary
Crypto Briefing (edited by Diego Almada Lopez, published 24 October 2026) reports that renting an Nvidia H200 now costs about 160% more than it did at the start of 2026, measured from 1 January through mid-October, and frames the move as demand for AI computing power that supply still cannot match. The article's core claim is breadth, not just the headline: the H200 is not the only Nvidia part getting more expensive to rent, it is simply rising faster than the rest of the lineup. Its year-to-date table runs H200 about +160%, B200 about +120%, RTX PRO 6000 around +65%, and H100 approximately +35%. The data point the piece calls the oddest belongs to the A100, a six-year-old chip that now rents for more than it did in January. The author's explanation for the H200's outsized jump is memory: the part carries 141 GB of HBM3e and 4.8 TB/s of bandwidth, a memory capacity 1.76× that of its predecessor, the H100.

The second half of the article gives the price levels behind the index moves, and they show how wide the market's dispersion is. Median on-demand H200 rental sits around $4.27–$4.94 per GPU-hour across tracked providers; spot marketplaces are cheaper, with H200 as low as about $1.47 and spot pricing ranging up to $3.88; hyperscalers such as AWS and Azure average roughly $7.91 to more than $10.60 per hour. Individual providers are also nudging list prices up, and the named example is Nebius, which raised its on-demand H200 price from $4.50 to $5.40 per GPU-hour, a 20% increase effective 1 October 2026, and in the same adjustment raised H100 rates by 17%.

HuggingNews (24 October 2026) attributes the same 160% H200 figure to a16z data and adds the demand-side mechanism and a framing point. Costs to lease AI processors have climbed across the board, "defying expectations that the hardware would depreciate on a standard schedule," and older A100 and H100 models also remain priced above their scheduled obsolescence. The price increases follow a jump in compute consumption: token demand on OpenRouter rose roughly 27× since last November, from about 6T to 165T tokens per week, and open-weight models now handle about 72% of that traffic, up from 28% a year ago. It also carries a separate data point, a 45% increase in H100 rental cost since December (a Social Capital post), which Chamath Palihapitiya attributed to power being the binding constraint. That H100 figure uses a December base and a different source, so it does not conflict with the a16z +35% January-based figure; the two should not be averaged.

The underlying a16z piece (Moses Sternstein, Charts of the Week, 23 October 2026, section "GPUs, Still Not Obsolete") is the primary that both secondaries trace to, and it is more careful than the headlines. Sternstein says every model in the Ornn Data series, including the oldest A100s, costs more to rent than at the start of the year, which is "just not supposed to happen" for assets meant to depreciate from launch. Comparing a straight-line six-year depreciation against the longer pricing history, prices are 9% to 143% higher than they would be had they depreciated steadily over the supposed six-year life. He then qualifies it himself: over the longer haul the A100 and H100 spent more time below the straight line than above it, so for those two pricing has under-performed straight-line depreciation; the surplus is a post-April 2026 phenomenon, when token demand began its steep inflection. OpenRouter, he notes, captures only a small slice of the picture; token consumption for both open and closed models remains on an exponential path after a brief end-of-summer plateau, with proprietary models making a modest share gain in the latest week. His closing line is that these indexes are not perfect proxies for actual token spending and GPU pricing, but they are "certainly not nothing."

## Evidence

**Year-to-date on-demand rental change, 1 Jan → mid-Oct 2026 (a16z / Ornn Data)**

| GPU | YTD change | Provenance |
|---|---|---|
| H200 | ~+160% | [2 sources: cryptobriefing.com, huggingnews.com; both trace to a16z/Ornn] |
| B200 | ~+120% | [web: cryptobriefing.com] |
| RTX PRO 6000 | ~+65% | [web: cryptobriefing.com] |
| H100 | ~+35% | [web: cryptobriefing.com] |
| A100 (six years old) | above January level (no figure given) | [web: cryptobriefing.com; a16z.news] |
| H100 since December (different base) | +45% | [1×: Social Capital via huggingnews.com] |

**Rental vs straight-line six-year depreciation (a16z)**

| Measure | Figure | Provenance |
|---|---|---|
| Surplus over 6-yr straight line, range across tracked models | +9% to +143% | [web: a16z.news] |
| A100 / H100 over longer history | more time below the line than above | [web: a16z.news] |
| Inflection date | April 2026 | [web: a16z.news] |

**H200 price levels, mid-October 2026 (Crypto Briefing)**

| Channel | $/GPU-hour | Provenance |
|---|---|---|
| Median on-demand, tracked providers | ~$4.27–$4.94 | [web: cryptobriefing.com] |
| Spot marketplace low | ~$1.47 | [web: cryptobriefing.com] |
| Spot range top | ~$3.88 | [web: cryptobriefing.com] |
| Hyperscaler average (AWS, Azure) | ~$7.91 to >$10.60 | [web: cryptobriefing.com] |

**Nebius list-price change, effective 1 October 2026**

| SKU | Change | Provenance |
|---|---|---|
| H200 on-demand | $4.50 → $5.40 (+20%) | [web: cryptobriefing.com] |
| H100 on-demand | +17% | [web: cryptobriefing.com] |

**Chip spec and demand side**

| Item | Figure | Provenance |
|---|---|---|
| H200 memory | 141 GB HBM3e, 4.8 TB/s | [web: cryptobriefing.com] |
| H200 vs H100 memory capacity | 1.76× | [web: cryptobriefing.com] |
| OpenRouter weekly tokens, Nov 2025 → Oct 2026 | ~6T → ~165T (~27×) | [1×: a16z via huggingnews.com] |
| Open-weight share of OpenRouter tokens | ~28% → ~72% | [1×: a16z via huggingnews.com] |

## Contradiction Check
**Challenges [[Sectors/Neoclouds & GPU-as-a-Service]] §Investor heuristics #3 and [[Theses/CRWV - CoreWeave]] Insight #2.** Both still carry "H100/H200 rental rates have fallen 50–70% from peaks" as the live premise for the DDTL re-rent cliff. A two-year-old H200 up ~160% YTD and an A100 above January is the second consecutive dated falsification on the 2026 spot tape, after [[Research/2026-10-02 - NBIS - GPU Cloud Sept 2026 Rates Glut Falsified - deep-dive]] (H100 median +15% YoY, basket +13%). Analysis: the honest limit is the one a16z states itself. Over the full history the A100 and H100 did under-perform straight-line, so the 50–70% peak-to-trough figure can be historically true while being the wrong 2026 input. The heuristic should be dated, not deleted; /sync should flag it for review, not rewrite it.

**Challenges [[Theses/NVDA - Nvidia]] §Mental Models #18 (price-vs-volume decomposition).** That entry reads the marginal GPU-hour as deflating ("B200 rental rates -31% in 3 weeks", "rental deflation toward $2.50–3.00 by Q4") while the contracted average holds. B200 +~120% YTD and H200 +~160% YTD by mid-October point the marginal price the other way, so the price and volume signals that #18 says diverge are, on this data, aligned again. It also supports the §Industry Context "unexercised pricing power" paragraph and the Hopper/A100 useful-life read in [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]. This is rental-market colour, not an NVDA P&L print. Nvidia does not earn rental revenue, and the source says nothing about Nvidia's own pricing, China, Rubin timing or the Q3 FY27 guide. No conviction or status change.

**Supports [[Theses/NBIS - Nebius Group]] Bear Case #3 counter-evidence, without touching the binary.** The ~50% AI-cloud margin normalising toward the Oracle ~16% floor (Bear Case #3) and the LOW trigger at <35% quarterly EBITDA margin both need falling unit prices; a 20% H200 and 17% H100 on-demand list hike is the opposite, and it extends the [[Research/2026-09-26 - NBIS NVDA - Nebius Token Factory Oct1 Price Hike - news]] Token Factory +18.3% PAYG move to the raw GPU-hour. Analysis: the Nebius H200 list ($5.40) sits above the tracked on-demand median ($4.27–$4.94) and well below hyperscaler averages ($7.91–$10.60+), so Nebius is pricing as a premium neocloud, not a discounter. What this source does **not** do: it gives no Nebius contracted rate, no Rubin cash hour, and no active-MW figure, so the thesis's Q3 active-power binary (≥600MW at the November print) is untouched and this is a low-signal input on the decisive variable. Thesis's ~$7 Blackwell-spot and working $10 Rubin hour framing is neither confirmed nor broken here, because the article prices H200, not Blackwell or Rubin.

**Weak read for [[Theses/000660 - SK Hynix]].** Analysis, not a source claim: the source's own explanation for the H200 out-running the H100 is memory (141 GB HBM3e, 1.76× capacity), and the memory-richer generation is the one renting at the highest premium. That is consistent with an HBM-capacity premium in inference serving, but the source offers no HBM pricing or supplier data, so treat it as colour only.

**What would break this read.** (1) Ornn/a16z series reversing through Q4 as Rubin volume lands; (2) the spot channel ($1.47–$3.88 H200) being where marginal volume actually clears, rather than the on-demand median; (3) CoreWeave or Nebius Q3 disclosures showing contracted rates or re-rent pricing on Hopper paper below original rates. Each is a dated check, not an assumption.

## What to Watch
- **Nebius Q3 print (thesis calendar)**: whether management cites on-demand price increases in ARR or margin commentary, and whether any H200/H100 contracted renewal pricing is disclosed. That is the transmission from list price to reported revenue.
- **CoreWeave Q3**: older-generation re-rent pricing; the 2026-10-02 report cites CoreWeave saying older systems command prices at or above earlier levels. A repeat with numbers would retire the 50–70% premise as a live input.
- **Ornn / a16z series into Q4**: whether the H100 and B200 indexes hold their April–October gains as Rubin capacity ships; a16z dates the surplus to April 2026, so the gains are about six months old and not yet tested by a new generation arriving at volume.
- **OpenRouter token run-rate and open-weight share**: the demand mechanism the secondaries cite. a16z itself warns OpenRouter is a small slice, so a plateau there is a soft signal, not a hard one.
- **Hyperscaler-to-neocloud spread**: hyperscaler H200 averages of $7.91–$10.60+ against a $4.27–$4.94 median is the room neoclouds still have to raise list prices before buyers have a reason to move to hyperscalers.

## Source Excerpts
> "Renting an Nvidia H200 now costs about 160% more than it did at the start of the year." — Crypto Briefing, 24 Oct 2026 [web: cryptobriefing.com]

> "Nebius raised its on-demand H200 price from $4.50 to $5.40 per GPU-hour, a 20% increase. The change took effect on October 1, 2026." — Crypto Briefing [web: cryptobriefing.com]

> "Costs to lease AI processors have climbed across the board, defying expectations that the hardware would depreciate on a standard schedule." — HuggingNews, 24 Oct 2026 [web: huggingnews.com]

> "Prices are anywhere from 9% higher to 143% higher than they would have been, if they had depreciated steadily in-line with the supposed 6-year life of the chip." — Moses Sternstein, a16z Charts of the Week, 23 Oct 2026 [web: a16z.news]

> "To be fair, the older A100s and H100s spent more time below the line than above it, so over the longer haul, pricing for those two, at least, has under-performed straight-line depreciation." — Sternstein, a16z [web: a16z.news]

> "Power is the binding constraint. This is why prices continue to climb so ferociously." — Chamath Palihapitiya, as carried by HuggingNews [1×: @chamath via huggingnews.com]
