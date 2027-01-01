---
date: 2027-01-01
tags: [research, neoclouds, GPU-as-a-Service, NBIS, CRWV, NVDA, ANT, '000660']
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://news.metal.com/newscontent/3USJ2FPF7UX37FG6QM4RZODX2BDU3C3DJE43YGA-malaysian-gpu-rental-intermediary-reports-elevated-rental-rates-amid-tight-supply-no-further-price-increases-planned'
source_type: news
propagated_to: ['000660', ANT, CRWV, MRVL, NBIS, NET, NVDA, PANW]
---

# Malaysian GPU Rental Intermediary Reports Elevated Rental Rates Amid Tight Supply, No Further Price Increases Planned

*Shanghai Metals Market (SMM), by Brian Ooi Say Yew, published 31 December 2026 at 18:07 AEDT. Supplemented by [SMM's longer analysis](https://news.smm.cn/news/VJS7T5EMBEFV5AYUUBM3QHSDJOCLZV7CVHGP6YI), published in Chinese later the same day at 19:02 AEDT. Both come from SMM and are not independent confirmation of each other. Primary holding: [[Theses/NBIS - Nebius Group]] (Full in [[Live Portfolio]]); comparator: [[Theses/CRWV - CoreWeave]].*

## Thesis Delta

Consensus treats the December fall in GPU spot prices as a decline across all GPU rental markets → this source implies that Malaysian multi-year asking prices have so far held above their levels of six to twelve months earlier, but the intermediary plans no further increase and SMM sees export-control risk to Southeast Asian rental demand, so this supports a near-term floor under long-term contract quotes without restoring pricing power for Nebius.

## Summary

SMM reported on 31 December 2026 that an unnamed Malaysian GPU rental intermediary had no current plans to raise its prices. The intermediary said its rental rates were higher than six to twelve months earlier because GPU supply was limited. All three quotations, for Nvidia B300 over three and five years and H200 over one year, include bandwidth charges, which matters when comparing them with rates that bill networking separately. SMM gives neither the previous prices nor signed transactions, and names neither Nebius nor CoreWeave.

The longer analysis sets these Malaysian B300 quotes beside December inquiries made to an Indian computing-power provider. In both cases the supplier gave a discount for committing two additional years, and each pair of quotes came from the same supplier for the same quantity. SMM's explanation for the discount is on the supplier's side: a long contract tells the provider in advance how much equipment will be rented and for how long, making rental income easier to forecast, which helps it recover hardware investment and schedule loan repayments. That predictability gives the provider room to concede on price.

For customers, SMM argues that a long contract pays off when demand is stable and the hardware remains adequate; large AI companies running continuous training and inference also gain supply assurance and easier budgeting. Smaller companies with changing demand, and customers running separate projects, may prefer shorter terms because they pay for idle equipment under a fixed rental and may want to move to newer GPUs.

SMM's outlook makes the plateau conditional. Over the next three months, it notes that a Vietnamese provider is still having difficulty importing equipment, rents out only previously purchased machines, and has no price changes planned for 2027. If US Bureau of Industry and Security (BIS) policy causes Chinese companies to rent less computing capacity in Southeast Asia and suppliers cannot quickly find replacement tenants, SMM expects local rents to come under pressure, with less room to fall in markets that have fewer rentable machines. Over six to twelve months, more Blackwell capacity and new commercial GPU generations could affect B300 rents, and a sharp fall in short-term prices would reduce the advantage of locking in a multi-year rate.

## Evidence

### Malaysian intermediary quotations

| Item | Figure | Provenance |
|---|---|---|
| B300, three-year contract | $5.60 per GPU per hour, bandwidth included | [1×: SMM via news.metal.com] |
| B300, five-year contract | $5.20 per GPU per hour, bandwidth included; $0.40 or 7.1% below the three-year quote | [1×: SMM via news.metal.com and news.smm.cn] |
| H200, one-year contract | $3.20 per GPU per hour, bandwidth included | [1×: SMM via news.metal.com] |
| B300 premium to H200 | 75% for the three-year B300 quote; 62.5% for the five-year quote; contract lengths differ | [est.] |
| Size of the Malaysian B300 inquiry | 8 servers with 8 GPUs each, 64 GPUs in total | [1×: SMM via news.smm.cn] |
| Annual cost of one GPU at 8,760 billed hours | B300 three-year $49,056; B300 five-year $45,552; H200 one-year $28,032 | [est.] |
| Annual cost, 64 B300 GPUs | About $3.14 million on three years; about $2.92 million on five years | [1×: SMM via news.smm.cn] |
| Total contract value, 64 B300 GPUs | About $9.42 million for three years; about $14.58 million for five years | [1×: SMM via news.smm.cn] |
| Annual saving from the five-year rate | $3,504 per GPU; $28,032 per server; $224,256 for 8 servers; $897,024 for 32 servers; $3,588,096 for 128 servers, assuming unchanged unit prices beyond the original inquiry | [1×: SMM via news.smm.cn] |

### Indian comparison quotations

| Item | Figure | Provenance |
|---|---|---|
| Indian provider B300, one server | $7.60 per GPU per hour for one year; $6.50 for three years, 14.5% lower | [1×: SMM via news.smm.cn] |
| Malaysian versus Indian three-year B300 | $5.60 versus $6.50, Malaysian quote 13.8% lower; 8 servers versus 1 server | [est.] |
| Indian provider H100 SXM listed prices, 1 December 2026 | On-demand $3.46; monthly $3.12 (−9.8%); six months $2.77 (−19.9%); one year $2.31 (−33.2%) per GPU per hour | [1×: SMM via news.smm.cn] |
| Utilisation at which the annual H100 price equals on-demand cost | 2.31 ÷ 3.46, about 67% of billed hours | [est.] |

### Five-year renewal scenarios for the same Malaysian B300 cluster

SMM compares signing five years immediately at $5.20 with signing three years at $5.60 and renewing for two years at the prevailing market price. The calculation assumes continuous use of identical equipment and excludes financing costs.

| Average renewal rate in years four and five | Five-year average rate under the three-plus-two option | Cheaper option | Provenance |
|---|---|---|---|
| $5.60 | $5.60 | Sign five years immediately | [1×: SMM via news.smm.cn] |
| $5.00 | $5.36 | Sign five years immediately | [1×: SMM via news.smm.cn] |
| $4.60 | $5.20 | Equal | [1×: SMM via news.smm.cn] |
| $4.00 | $4.96 | Sign three years, then renew | [1×: SMM via news.smm.cn] |
| $3.50 | $4.76 | Sign three years, then renew | [1×: SMM via news.smm.cn] |

The break-even renewal rate is (5 × $5.20 − 3 × $5.60) ÷ 2 = $4.60, which is 17.9% below the initial $5.60 quote [1×: SMM via news.smm.cn].

### Prior vault evidence for comparison

| Item | Figure | Provenance |
|---|---|---|
| Jefferies December B300 spot rate | $10.89, down 6% in December; five-model average spot rate down 7.4% | [1×: Mint/Jefferies] via [[Research/2026-12-22 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Fall in December and Blackwell Payback Cushion - news]] |
| Jefferies B300 level at which payback passes 24 months | $5.68, close numerically to the Malaysian $5.60 three-year quote, though the products differ | [1×: Mint/Jefferies] |
| AWS P6-B200 Capacity Blocks from 7 January 2027 | $15.63 per hour, from $14.21 | [web: newsable.asianetnews.com] via [[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]] |
| Nebius estimated Microsoft Blackwell rate | $3.35 per hour | [est.] via [[Theses/NBIS - Nebius Group]] |
| SemiAnalysis estimate relayed on 25 December 2026 | 25–50% of about 362,000 Nvidia GPUs at 13 Southeast Asian sites may reach the open market in Q1 2027, with related quotes 15–30% below new builds | [1×: SemiAnalysis via Longbridge/Wallstreetcn] via [[Research/2026-12-25 - NBIS 000660 NVDA - SemiAnalysis Sees Southeast Asia GPUs Forced to Market under Export Bill - news]] |

## Portfolio Implications

**NBIS (Full).** For Nebius, the Malaysian quotes are a reference for multi-year Blackwell contracts, and they sit between the estimated $3.35 Microsoft rate and the far higher December B300 spot and AWS reserved prices. SMM does not disclose the intermediary's margin, so the quote should not be applied directly to Nebius revenue. It is also a B300 price rather than the Rubin price behind the $10 central sensitivity in [[Theses/NBIS - Nebius Group]]. Since a long-term customer is now quoted a flat price despite tight supply, Nebius would need its software, service or delivery timing to justify charging more on comparable new contracts. [[Sectors/Neoclouds & GPU-as-a-Service]] covers the distinction between these multi-year contracts and shorter rentals.

**CRWV (comparator).** CoreWeave depends more heavily on contracted rentals to support debt, as set out in [[Theses/CRWV - CoreWeave]]. SMM's description of long contracts helping providers schedule loan repayments fits that model. In exchange, the provider gives up some hourly revenue and locks the same hardware into a longer term.

**ANT (Full).** Anthropic, [[Theses/ANT - Anthropic]], is a buyer of compute. A pause in price increases is mildly favourable to its compute costs, while the small 7.1% discount for adding two years makes flexible shorter commitments relatively more attractive if Anthropic expects newer chips or lower prices.

**000660 and other holdings.** Tight GPU supply and stable Blackwell rents are mildly supportive of continued accelerator purchases and therefore HBM demand at [[Theses/000660 - SK Hynix]] and the GPUs of [[Theses/NVDA - Nvidia]]. There is no direct read-through to [[Theses/MRVL - Marvell Technology]], [[Theses/NET - Cloudflare]], [[Theses/PANW - Palo Alto Networks]] or the BTC short.

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] §Risks, "Short-long contract spread is the variable that funds the build":** a mixed signal. The prepayment model depends on short contracts pricing well above long ones, and SemiAnalysis recorded a 10% November fall in B300/GB300 contract prices. A Malaysian intermediary holding long-term quotes flat suggests that decline has not spread uniformly, but the Indian H100 ladder shows customers still pay a substantial premium for flexibility.
- **[[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights #5** (the second sale of the same machine can be the cheapest capacity to finance): the $4.60 break-even gives a concrete way to think about renewal risk. The supplier earns a predictable amount over five years by discounting from day one; under the shorter contract it keeps the exposure to whatever the market pays in years four and five. The H200 price of $3.20 shows that older-generation GPUs still command a meaningful rental price, but without earlier quotes it says nothing about the rate of decline.
- **[[Theses/NBIS - Nebius Group]] §Summary and §Key Non-consensus Insights #4** (renewal due to switching costs or scarcity): unresolved. SMM presents long commitments as large customers' purchase of supply assurance and says nothing about software-driven retention.
- **[[Theses/NBIS - Nebius Group]] §Risks, "Export-control demand squeeze on cloud/neocloud cash flow", and [[Theses/NVDA - Nvidia]] §Risks, Southeast Asia shipment halt:** supports the possibility that regional scarcity is partly caused by restricted equipment supply. SMM adds a separate demand risk if Chinese tenants withdraw. This is consistent with the 25 December SemiAnalysis concern about Southeast Asian GPUs reaching the open market, although the current Malaysian quote shows that any such oversupply has not yet changed this intermediary's asking prices. See also [[Macro & Technology/AI Supply-Demand Considerations to 2030]].
- **[[Theses/NBIS - Nebius Group]] §Bear Case #3 and §Key Non-consensus Insights #6:** mildly qualifies the case for continuing rental declines, since one seller has stopped short of cutting prices. The quote does not reveal the net price per occupied hour that this bear case treats as the more important margin measure.
- **[[Theses/CRWV - CoreWeave]] §Key Non-consensus Insights #2 and #6** (debt cover rests on contracted rates; the contract wrapper matters at the 2028–2029 roll): supports the financing value of longer contracts. The relatively modest discount may indicate that the seller is unwilling to give away much more revenue for an additional two years, but a single inquiry cannot establish the norm.
- **[[Theses/NBIS - Nebius Group#Conviction Triggers|NBIS Conviction Triggers]]:** no trigger is met. The reports contain no Nebius margin, active-power or funding data. No change to conviction or status is proposed.
- **What would settle it:** disclosed Nebius or CoreWeave prices on new three- to five-year Blackwell contracts in Q1 2027 would show whether this level carries into signed deals. A cut in Malaysian quotes as Southeast Asian capacity is released, or a further decline in short-term B300 prices, would indicate that the current stability was temporary.

## Source Excerpts

> "The intermediary attributed higher rental rates compared with six to twelve months ago to limited GPU supply."

Also reported by: [SMM, 【SMM分析】英伟达B300长租报价最高优惠14.5%](https://news.smm.cn/news/VJS7T5EMBEFV5AYUUBM3QHSDJOCLZV7CVHGP6YI) (same publisher; analysis and outlook translated from Chinese).
