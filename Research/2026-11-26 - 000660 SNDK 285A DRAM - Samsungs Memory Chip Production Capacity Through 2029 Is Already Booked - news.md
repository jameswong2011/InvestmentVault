---
date: 2026-11-26
tags: [research, memory, dram, nand, hbm, lta, '000660', SNDK, 285A, DRAM, MU]
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://sammobile.com/news/samsungs-memory-chip-production-capacity-through-2029-already-booked'
source_type: news
propagated_to: ['000660', 'SNDK', '285A', 'MU']
---


# Samsung's Memory Chip Production Capacity Through 2029 Is Already Booked

## Thesis Delta

Consensus still treats the memory upcycle as a 2026–27 shortage that ends the usual way: with the largest, most aggressive supplier adding bits and breaking price in 2028. This report says that supplier, Samsung, has already contracted most of its 2027–2029 memory capacity. Customers want more volume than they have signed and are asking for terms out to 2031. Samsung's signed long-term agreements (LTAs) carry price floors. If that holds, the swing producer the bear case relies on is mostly sold forward, and the price floors turn 2028–29 into a range-bound contract regime rather than a spot-price cliff. That is the non-consensus read for [[Theses/000660 - SK Hynix]] and the memory book ([[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]], DRAM). The caveat is that most of the headline is old: the 10 signed and 10 negotiating LTAs and the 60–70%-by-2030 target were disclosed on Samsung's 29 Oct Q3 call. The only new claim is the "2027–29 mostly booked / 2031 asks" line, and it rests on one unnamed person familiar with the matter. Floors cut both ways. A contract that sets a floor usually also comes with a ceiling or price range, and the Korean original says ceilings are under discussion, which caps the upside the market may be pricing for 2027 contract resets. This flags a conviction-trigger touch on any "shortage through 2027" or "LTA coverage" leg for `/sync` to check. Flag only; no status change implied.

## Summary

The source is a short SamMobile news write-up (Abid Iqbal Shaik, last updated 26 Nov 2026, 08:09 CET, about 18:09 Sydney time) relaying a Korean Economy Tribune report. Its argument is that AI-infrastructure demand keeps outpacing memory supply, so Samsung has secured orders for most of its memory production capacity through 2029. The article says some customers are seeking LTAs that run as far as 2031. Samsung has signed LTAs with 10 major customers and is negotiating with 10 more. Samsung aims to put 60–70% of its memory capacity under such agreements by 2030. The contracts reportedly include price-floor conditions, and talks may extend to advance payments and price ceilings. On the market, SamMobile says the shortage is expected to get worse in 2027. Industry sources put current supply at only 60–70% of demand, and general-purpose DRAM wafer capacity for 2027 is described as virtually sold out. Because makers favour higher-margin HBM, conventional DRAM output is constrained. Enterprise NAND and SSD supply is still tight, while consumer NAND fulfilment has reportedly improved to 70%.

The Economy Tribune original (Kim Yong-hyun, 21 Nov 2026 KST) was read in Korean as a cross-check and is not counted in source_words. It sharpens the provenance in three ways. (1) The "2027–2029 capacity mostly contracted" claim comes from a single person familiar with the matter, cited 21 Nov. The 10+10 LTA count and the 60–70% target are Samsung's own words from the 29 Oct Q3 earnings call. The relay merges the two, so the article reads as more new than it is. (2) Samsung said on the call that its *signed* LTAs carry a price floor. Advance payments and both upper and lower price limits are only described as possibilities "left open" for longer contracts. SamMobile's wording is close but slightly flattens the difference between signed and discussed terms. (3) The original carries numbers SamMobile drops: DRAM bit-supply growth capped at roughly 20–25% a year at most; HBM eating more wafer capacity per bit than standard DRAM; enterprise SSD fulfilment only "above 50%" against 70% for consumer NAND; contract-market NAND demand rising even as spot cools; and Kioxia having raised its 2027 NAND demand forecast. Korea JoongAng Daily (2 Nov) adds the SK Hynix comparison from its 28 Oct call: 14 LTA customers, contracts typically five years, more than half of 2027–28 capacity under LTA, and DRAM/HBM effectively sold out through 2029 including deals still in negotiation. SK Hynix described its LTAs as tracking market prices "within a price range agreed upon with customers".

So the scope of the claim is narrow but important. It is not a new disclosure of volumes, prices or customers. It is a sourcing report that Samsung's forward book has filled faster than its stated 2030 target implies, and that buyers, not Samsung, are pushing tenor out to 2031. No customer names, contract values or floor levels are disclosed anywhere in the chain.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Samsung 2027–2029 memory capacity | "Most" already booked under contract | [1×: Economy Tribune, unnamed source; relayed by SamMobile] |
| Requested LTA tenor | Some customers seeking terms to 2031 | [1×: Economy Tribune via SamMobile] |
| Samsung LTAs signed / negotiating | 10 major customers / 10 more | [2 sources: Samsung Q3 call 29 Oct via Economy Tribune, JoongAng Daily] |
| Samsung LTA capacity target | 60–70% of memory capacity by 2030 | [2 sources: Samsung Q3 call via Economy Tribune, JoongAng Daily] |
| Signed LTA pricing terms | Price floor included | [1×: Samsung Q3 call via Economy Tribune] |
| Terms under discussion | Advance payments; price ceilings (upper/lower limits) | [1×: Economy Tribune, industry sources] |
| Industry supply fulfilment | ~60–70% of demand | [1×: Economy Tribune, industry sources] |
| 2027 general-purpose DRAM wafer capacity | Virtually sold out | [1×: Economy Tribune, industry sources] |
| DRAM bit-supply growth | Capped at ~20–25% a year at most | [1×: Economy Tribune, not in SamMobile] |
| Consumer NAND fulfilment | ~70%, recently improved | [1×: Economy Tribune via SamMobile] |
| Enterprise SSD fulfilment | "Above 50%" | [1×: Economy Tribune, not in SamMobile] |
| Kioxia 2027 NAND demand outlook | Raised | [1×: Economy Tribune, industry source] |
| SK Hynix LTAs | 14 customers; typically 5-year; >50% of 2027–28 capacity | [1×: JoongAng Daily, SK Hynix Q3 call] |
| SK Hynix DRAM/HBM | Effectively sold out through 2029 incl. negotiations | [1×: JoongAng Daily] |
| Samsung extension requests | Requested volumes "far exceeded expectations" | [1×: JoongAng Daily, Samsung Q3 call] |
| Customer names, contract values, floor levels | Not disclosed | [all sources] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]], the "shortage through 2027" leg and any LTA-coverage conviction trigger:** this **supports** both, and pushes the window out. The usual bear case for SK Hynix is that Samsung, with the largest capacity, brings back price competition once its HBM qualification and capacity catch up. A Samsung book that is mostly contracted through 2029, with price floors, makes that less likely before 2029 without breaking contracts. It also **challenges** the upside part of the thesis, if it assumes contract prices reset freely upward each year in a shortage. SK Hynix's own LTAs track the market "within a price range", and Samsung is discussing ceilings. The regime that follows is lower volatility with a capped upside: higher earnings quality, less operating leverage to spot spikes. The note cannot say whether the vault's numbers assume spot-linked or range-bound pricing, so `/sync` should check the thesis §Valuation or §Bull Case wording.
- **[[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]], enterprise NAND leg:** **supports.** Enterprise SSD fulfilment of only "above 50%" means enterprise buyers are served well below the 70% consumer rate. Kioxia reportedly raised its 2027 NAND demand forecast, and contract-market NAND demand is rising even as spot cools. The **challenge** is the consumer side: consumer NAND fulfilment has improved to 70%. That is the first loosening at the consumer edge and fits the PC-demand softening already flagged in [[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]]. If consumer NAND keeps easing while enterprise stays tight, the NAND thesis depends on enterprise mix, not on blended ASPs.
- **[[Theses/MU - Micron Technology]] and [[Sectors/DRAM & HBM Memory]], HBM crowd-out:** **supports** the mechanism that HBM wafer intensity limits commodity DRAM bit growth, now with a number attached (bit supply growth capped at ~20–25% a year, single-sourced). This is the cleanest datapoint in the chain because it is a supply-side constraint, not a demand claim.
- **What this does not settle:** LTAs with floors protect price, but the 2031 tenor is something buyers are asking for, not something they have signed. A long-dated booking is only as good as the buyer's credit and willingness to honour it in a downturn. Past memory downturns saw contract terms renegotiated when spot fell below contract [est.: general cycle history, not in source] (`CY-3`, "AI demand is forever"). The test is whether any LTA customer asks for volume relief or a price reopener in 2027.
- **Low-signal honesty:** the incremental fact is one anonymous source in one Korean outlet, relayed by a consumer-tech site. Most of the content repeats Samsung's 29 Oct disclosures. Treat it as confirmation that the forward book is filling, not as new quantitative evidence.

## Mental-model triggers

- `CY-6` (phase diagnostics): buyers chasing tenor (2031), advance payments and floors is late-shortage allocation behaviour. Consumer NAND fulfilment rising to 70% while enterprise stays above 50% is an early split signature, with the consumer edge loosening first.
- `CY-3` ("AI demand is forever" error): price floors and multi-year bookings are what make a cycle look structural. Their failure mode is renegotiation when spot falls through contract, not cancellation.

## Portfolio Impact

- **000660 (held):** supportive of 2028–29 pricing durability, because the competitor most likely to flood supply is mostly booked. Watch whether contract ceilings cap upside in 2027 resets.
- **SNDK / 285A (held):** enterprise SSD tightness and Kioxia's raised 2027 demand view support the enterprise NAND leg. Consumer NAND easing to 70% fulfilment is a watch item.
- **DRAM (held):** supply-side support for the commodity DRAM price regime through 2027 (wafers sold out, bit growth capped).

## Source Excerpts

> "The South Korean tech giant has already signed LTAs with 10 major customers and is negotiating with another 10." (SamMobile, citing Economy Tribune)

> "These contracts reportedly include price-floor conditions, and discussions may also include advance payments and price ceilings." (SamMobile)

> "Industry sources estimate that manufacturers are currently meeting only 60–70% of demand, while general-purpose DRAM wafer capacity for 2027 is virtually sold out." (SamMobile)

> "소비자용 낸드의 공급 충족률은 70%로 최근 많이 올라왔지만 기업용 SSD의 공급 충족률은 50%를 웃돌고 있다" ("Consumer NAND supply fulfilment has risen a lot recently to 70%, but enterprise SSD fulfilment is above 50%.") (Economy Tribune, industry official)

> "Current LTAs are structured to reflect market price fluctuations within a price range agreed upon with customers." (SK Hynix Q3 call, via JoongAng Daily)

Original cross-check (Korean, not counted in source_words): https://www.economytribune.co.kr/news/articleView.html?idxno=3904497. Context (not counted): https://www.koreajoongangdaily.com/business/samsung-sk-hynix-build-longterm-order-pipelines-on-back-of-continued-ai-chip-demand/12949893. Also reported by SemiMedia and MA-NO (21 Nov), both relaying Economy Tribune.
