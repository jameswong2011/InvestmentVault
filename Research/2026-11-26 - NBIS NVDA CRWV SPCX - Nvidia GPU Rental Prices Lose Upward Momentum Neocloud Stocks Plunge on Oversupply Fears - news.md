---
date: 2026-11-26
tags: [research, neoclouds, gpu-rental, gpu-oversupply, export-controls, NBIS, NVDA, CRWV, SPCX]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://finance.biggo.com/news/3650fded-d702-46d1-83c2-ddf952b8e749'
source_type: news
propagated_to: [NBIS, NVDA, CRWV, SPCX]
---

<!-- vault_filename: 2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news.md -->

# Nvidia GPU Rental Prices Lose Upward Momentum; Neocloud Stocks Plunge on Oversupply Fears

## Thesis Delta

Consensus, after Kress's 17 Nov call line that Hopper recontracted at up to 2x and B300 rates rose more than 60% since launch, priced GPU-hours as an appreciating asset across generations; this source shows the first observable price cut at the top of the curve, with SpaceX taking its small-cluster Blackwell spot quote from ~$15.0–15.5 to $10–12 per GPU-hour (SemiAnalysis via The Information), and the tape sold NVDA −5.9%, CRWV −11.9% and NBIS −10.7% on 24 Nov (US) as if the whole rental curve had turned. The detail implies something narrower: the cut collapses the small-cluster spot premium onto the large-cluster contract rate SpaceX already charges Anthropic and Google, it lands almost exactly on SemiAnalysis's own ~$12 per GPU-hour GB300 model baseline, and CoreWeave raised contract prices ~25% in July and ~10% late in Q3, so what is fading is the 'scarcity premium', not the contracted rate. For [[Theses/NBIS - Nebius Group]] the variable is which of the thesis's three GPU-hour prices the next halls earn: $10–12 spot on Blackwell sits at the working $10 going-forward rate, not below it, so this is a sentiment hit on a Full position rather than a break in the signed band, although the new supply sources the article names (Commerce-displaced China-linked capacity, Anthropic's returned ~50,000 H200s quoted at ~$5, and in-house hyperscaler silicon from 2027) all compete for exactly the uncontracted marginal hour that NBIS's post-2027 build must re-rent. For [[Theses/NVDA - Nvidia]] it is the first datapoint behind the thesis's #18 price-vs-volume split, the marginal GPU-hour deflating while the average stays contracted. Conviction-trigger touch (flag only, no `/status`): NBIS → LOW 'AI-cloud adj EBITDA margin below 35%' is the exposed trigger if spot re-rent pricing propagates to contract renewals; nothing in this source shows that yet.

## Summary

The primary source is a BigGo Finance editorial (25 Nov 2026, ~20:55 Sydney time), apparently a translation of an Asian wire summary, that relays a SemiAnalysis institutional note dated 25 Nov as reported by The Information. Its argument is that the year-long rise in GPU rental prices, which had acted as the market's real-time barometer of AI compute demand, is 'showing signs of stalling', and that neoclouds are the segment most exposed if supply growth now outruns demand. The trigger datapoint is SpaceX (which absorbed xAI in February and has been building a third-party compute business) cutting its Blackwell spot rate by 20–35%. BigGo immediately qualifies its own headline: the new level matches the large-cluster rates SpaceX offers Anthropic and Google, so 'small spot contract prices have fallen to the level of large contracts', and some analysts say it is too early to call a broad downturn, given that the H100 one-year contract rate rose ~38% from $1.70 (Oct 2025) to $2.35 (Mar 2026) on SemiAnalysis data.

The article names two supply mechanisms. First, the Commerce Department's 16 Nov remote-access rule requires a licence for any operator supplying advanced chips to a data centre that remotely provides more than 12 million TPP (roughly 760 H100s) of compute to restricted entities in China, Macau and elsewhere, regardless of location, with existing non-US operators needing a licence by 17 Feb 2027, which could push chips previously rented to Chinese tenants back onto the open market. Second, Big Tech in-house accelerators (Google named) are expected to ship sharply higher from 2027. The concrete casualty is Japan's DataSection (3905), which on 16 Nov cut its FY3/2027 revenue forecast by 89.3% to ¥17.3bn from ¥162.2bn and swung its net forecast to a ¥1.5bn loss from ¥8.7bn profit after Tencent cancelled a ~¥80bn AI infrastructure contract built on ~15,000 imported Blackwell GPUs around Osaka; the stock went limit-down on 17 Nov and delivery and collection risk is spreading to server suppliers Inventec and Gigabyte.

On the neocloud side, BigGo sets the spot signal against CoreWeave's contract book: Q3 revenue $3.661bn (+168% YoY), FY26 guide raised to $13.0–13.3bn, $132.5bn backlog at end-September with most capacity through 2027 sold, and contract price rises of ~25% in July plus ~10% late in Q3. The exposure it identifies is CoreWeave's claim that re-renting ~300,000 Nvidia chips whose contracts expire in 2027–28 at current prices adds ~$10bn of annual revenue, roughly this year's whole revenue, a calculation that breaks if rental prices turn down. Intrator's line that compute demand is 'growing faster than the pace at which we can supply' is quoted, and the article notes the 24 Nov sell-off followed a 31.5% NVDA jump on 23 Nov on Huang's return, while NBIS had already fallen 17.7% on 12 Nov after its Q3 print.

We cross-checked against Wccftech (Rohail Saleem), which reads the same SemiAnalysis note directly and adds the parts BigGo omits: the $15.0–15.5 to $10–12 move applies specifically to SpaceX's small-cluster Blackwell quote; the note keeps SemiAnalysis's valuation baseline of ~$50m per IT megawatt per year for GB300, equivalent to ~$12 per GPU-hour; Anthropic may not renew a ~50,000-GPU H200 cluster with SpaceX, which SpaceX is already offering to other customers from early 2027 at ~$5 per GPU-hour; and the glut is concentrated in Asia after the BIS interim final rule requiring licences for advanced AI chips and servers into Singapore, Malaysia, Indonesia, Thailand and Brazil. Wccftech also restates that Anthropic is slated to pay SpaceX $3.1bn a month from December 2026 and that Anthropic was nearly a third of SpaceX's Q3 2026 revenue, figures we have not verified.

## Evidence

| Item | Value | Tag |
|---|---|---|
| SpaceX Blackwell spot, small clusters | ~$15.0–15.5 → $10–12 per GPU-hour (−20–35%) | [2 sources: biggo.com, wccftech.com; both citing SemiAnalysis note via The Information] |
| New spot vs SpaceX large-cluster rate (Anthropic, Google) | Roughly equal | [2 sources] |
| SemiAnalysis GB300 model baseline | ~$50m per IT MW per year ≈ ~$12 per GPU-hour | [1×: wccftech.com] |
| H100 one-year contract rate | $1.70 (Oct 2025) → $2.35 (Mar 2026), ~+38% | [1×: SemiAnalysis via biggo.com] |
| Anthropic H200 cluster at SpaceX | ~50,000 GPUs, renewal in doubt; re-offered from early 2027 at ~$5 per GPU-hour | [1×: SemiAnalysis via wccftech.com] |
| Anthropic payments to SpaceX | $3.1bn per month from Dec 2026; ~1/3 of SpaceX Q3 2026 revenue | [1×: wccftech.com; unverified] |
| Share moves, 24 Nov (US) | NVDA −5.9%, CRWV −11.9%, NBIS −10.7% | [1×: biggo.com] |
| Prior moves | NVDA +31.5% on 23 Nov (Huang return); NBIS −17.7% on 12 Nov (Q3) | [1×: biggo.com; unverified] |
| Remote-access rule threshold | >12m TPP (≈760 H100s) to restricted entities; announced 16 Nov; existing non-US operators licence by 17 Feb 2027 | [1×: biggo.com] |
| BIS interim final rule | Licences for advanced chips/servers into Singapore, Malaysia, Indonesia, Thailand, Brazil | [1×: wccftech.com] |
| DataSection FY3/2027 revenue guide | ¥162.2bn → ¥17.3bn (−89.3%) | [1×: biggo.com] |
| DataSection FY3/2027 net guide | ¥8.7bn profit → ¥1.5bn loss | [1×: biggo.com] |
| Cancelled contract | ~¥80bn (~$0.5bn), customer Tencent, ~15,000 Blackwell GPUs, Osaka | [1×: biggo.com] |
| CoreWeave Q3 2026 revenue | $3.661bn, +168% YoY | [1×: biggo.com] |
| CoreWeave FY26 revenue guide | Raised to $13.0–13.3bn | [1×: biggo.com] |
| CoreWeave backlog, end-Sep | $132.5bn; most capacity through 2027 sold | [1×: biggo.com] |
| CoreWeave contract price rises | ~+25% July; ~+10% late Q3 | [1×: biggo.com] |
| CoreWeave re-rent upside | ~$10bn per year from ~300,000 GPUs expiring 2027–28 at current prices | [1×: biggo.com] |
| SpaceX–Apollo GPU lease | 'About $40bn', dated October by BigGo (vault 21 Nov note: ~$44bn priced 20 Nov) | [1×: biggo.com; conflicts with vault] |

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] (§Summary 'three prices for a GPU-hour' and the $10 working going-forward rate; Insight #6 Rubin vintage ROIC; Conviction Trigger → LOW on AI-cloud adj EBITDA margin <35%):** this **challenges at the margin and supports on the level**. The $10–12 spot print sits on top of the thesis's $10 working rate and below its $9–11 Rubin-density contract band only at the low end, so the signed band is not broken, but the thesis's own Summary quotes 'prevailing Blackwell spot of about $7 an hour' while this source puts small-cluster Blackwell spot at $15 before the cut; either the units differ (per-GPU-hour on GB300 systems with full stack versus bare B200) or the thesis's spot anchor is stale, and that needs reconciling before `/sync` writes any price into the thesis. The new supply channels (Asian capacity displaced by the remote-access and BIS rules, Anthropic's returned H200s at ~$5, hyperscaler ASICs from 2027) bear on uncontracted 2028+ re-rent rather than on the prepaid Q3 book, which is why Insight #5 (customer prepayment covering >100% of Q3-signed capex) is the part of the thesis this source leaves intact. The 17.7% fall on 12 Nov is described by BigGo as a cut to the annual revenue forecast, whereas the vault's 12 Nov earnings note records FY26 guided to the low end; treat BigGo's wording as loose.
- **[[Theses/NVDA - Nvidia]] (§Mental Models #18 price-vs-volume decomposition; §Industry Context 'unexercised pricing power'; Bear Case on hyperscaler ASICs):** this **supports** the #18 reading that the marginal GPU-hour deflates while contracted volume holds, and it **challenges** the cleanest version of Kress's 17 Nov rental-inflation claim ([[Research/2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news]]), since a large SpaceX fleet is now cutting Blackwell spot rather than lifting it. The China remote-access rule turning chips back onto the US market is a demand-timing headwind for new Nvidia orders from the long tail, consistent with the thesis's existing remote-access and vendor-financing-withdrawal Risks lines; the source gives no Nvidia order or shipment figure, so the read stays qualitative. The 31.5% one-day NVDA move on Huang's return is single-sourced here; the reinstatement itself is covered in [[Research/2026-11-25 - NVDA - Nvidia Board Unanimously Reinstates Jensen Huang as CEO After Trump Intervention - news]].
- **[[Theses/CRWV - CoreWeave]] (second-cycle re-rent / DDTL collateral mechanic):** the ~$10bn re-rent claim on ~300,000 GPUs expiring 2027–28 is the exact assumption the vault's CRWV bear case attacks, and a spot cut to contract level is the first input that would test it; contract price rises (+25%, +10%) argue the other way for now. Context only; not in the live book. See also [[Research/2026-11-25 - NBIS NVDA CRWV - CoreWeave Bonds Hit Record Lows Wiping Out the Nvidia-Driven Rally - news]].
- **[[Theses/SPCX - SpaceX]]:** the price cut and the possible Anthropic H200 non-renewal put SpaceX's third-party compute business on the supply side of the glut it is being blamed for; the $3.1bn-a-month Anthropic figure and Q3 revenue share are unverified and should not be filed as thesis evidence. BigGo's '$40bn in October' Apollo lease conflicts with [[Research/2026-11-21 - SPCX NVDA - SpaceX Lands Record 44B Financing to Buy Nvidia Vera Rubin AI Chips - news]] (~$44bn priced 20 Nov).
- **Memory (000660, SNDK, 285A, DRAM) and semicap (LRCX, AMAT, KLAC, AEHR, 6857):** no mention; any HBM read-through from rental deflation is second-order and unsupported here. PLTR, NET, MRVL: no transmission. See [[Sectors/Neoclouds & GPU-as-a-Service]].

## Source Excerpts

> "Because small spot contract prices have fallen to the level of large contracts, some analysts say it is too early to conclude the entire market is weakening." (BigGo)

> "CoreWeave said it raised service prices by about 25% in July and by another 10% in the latter part of the third quarter. That means prices are rising in the long-term contract market even as spot market prices decline." (BigGo)

> "If the rental price uptrend reverses and supply-side factors come to the fore, neocloud companies that have expanded capital spending on the assumption of high-priced contracts could face growing pressure to revalue their valuations, some observers say." (BigGo)

> "The note reiterates key assumptions in SemiAnalysis's valuation model, including a baseline of about $50 million per IT megawatt per year for GB300 capacity, equivalent to roughly $12 per GPU-hour." (Wccftech, paraphrasing SemiAnalysis)

> "The note asserts that SpaceX has already begun offering this compute capacity to other customers, with availability expected as soon as early 2027 and a quoted price of about $5 per GPU-hour." (Wccftech, on the ~50,000 H200 Anthropic cluster)

Second source (included in source_words): https://wccftech.com/spacex-reportedly-slashes-blackwell-gpu-spot-rental-prices-to-10-12-hour-as-anthropic-dithers-on-renewing-its-compute-contract-for-50000-h200s/. The underlying SemiAnalysis institutional note and The Information report sit behind subscriptions and were not read; every rental figure here is second-hand from those two relays.
