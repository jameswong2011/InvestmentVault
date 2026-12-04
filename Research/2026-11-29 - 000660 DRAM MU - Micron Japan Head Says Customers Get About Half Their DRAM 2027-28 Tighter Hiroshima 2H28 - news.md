---
date: 2026-11-29
tags: [research, memory, dram, MU, 000660, DRAM]
sector: DRAM & HBM Memory
ticker: MU
source: 'https://econotimes.com/Micron-Memory-Japan-President-Says-DRAM-Market-Will-Tighten-Further-in-2027-2028-1781298'
source_type: news
propagated_to: ['MU', '000660']
---

<!-- vault_filename: 2026-11-29 - 000660 DRAM MU - Micron Japan Head Says Customers Get About Half Their DRAM 2027-28 Tighter Hiroshima 2H28 - news.md -->

# Micron Memory Japan President Says DRAM Market Will Tighten Further in 2027-2028 as Customers Get About Half Their DRAM

## Thesis Delta

The debate around memory has moved from "is there a shortage?" to "when does pricing peak?" TrendForce, quoted in the Japanese coverage of this same interview, sees DRAM contract prices flat in 2H27 and falling from early 2028. That is roughly the shape the market is now trading: a shortage that peaks in 2027. Micron Memory Japan's president says the opposite about *supply*. Customers are getting about 50% of the DRAM they ask for in 2026, and 2027–28 will be *tighter* than 2026, not looser. Micron's own greenfield relief in Hiroshima doesn't start moving tools in until 2H28. If that holds, a 2028 price roll needs demand to break, because supply won't be the cause. The non-consensus caveat matters as much as the headline. A 50% fill rate measures *requested* volume, and in an allocation market requests get inflated (`CY-6`, `CY-3`). The Citrini relay also escalated Micron's 2027 book from "~75% sold" (Mehrotra) to "sold out". For [[Theses/MU - Micron Technology]] and [[Theses/000660 - SK Hynix]], this supports the "shortage through 2027" leg and pushes it into 2028. It is still a vendor executive's view, not a contract datapoint. Flag only. No conviction or status change.

## Summary

The story comes from a Nikkei interview (published 28 Nov 2026, 11:00 JST; member-only, free lead read) with Kota Nosaka, president of Micron Memory Japan, the Hiroshima DRAM subsidiary. The brief's version arrived through a chain of relays. Citrini analyst Jukan posted the Nikkei piece on X, Odaily picked it up, and Coinlive and TokenPost reported it as "customers may get only half their DRAM needs in 2026; Micron's 2027 supply sold out." The brief-linked TokenPost page returned an outage page on every attempt today (29 Nov), so this note uses the EconoTimes write-up (28 Nov, 4:19 AM UTC, i.e. 15:19 AEDT) as the primary source, with ChainCatcher's English relay and Coinlive's flash as secondary sources. The Nikkei free lead and a Japanese editorial roundup (shinbun.news) were read as cross-checks and are not counted in source_words.

The core claims are consistent across every version. Nosaka says AI demand will add strain to DRAM supply and demand in 2027 and 2028, and that conditions will be "一段と厳しく" (tighter still) than in 2026. He says customers are currently receiving about 50% of the DRAM volume they request. Micron plans to start moving equipment into its new Hiroshima fab in 2H28 and to ramp capacity in phases after that. EconoTimes adds context that is not from the interview itself. Mehrotra has said about 75% of Micron's 2027 capacity is sold and that 2028 allocations are under discussion. HPE has disclosed lead times above 40 weeks. Some Micron supply contracts run into 2030–2031.

The relays differ on one point. ChainCatcher says Micron's 2027 capacity is "nearly sold out." Coinlive and the Citrini/Odaily chain say "sold out." EconoTimes anchors it at Mehrotra's ~75%. The firm number is ~75%. "Sold out" is relay inflation. The shinbun.news roundup adds three points the English relays drop. First, the shift of production to HBM is what is squeezing commodity DRAM. Second, Mehrotra (18 Nov) cited 26 multi-year customer agreements with about $32B of prepayments and financial commitments. Third, TrendForce is cautious: contract prices flat in 2H27, falling from early 2028 (possibly from 2H27 in a bad case), and Chinese cloud providers are cutting server-memory orders while North American buyers absorb the volume. Volume production from the new Hiroshima building is 2029 or later.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Customer DRAM fill rate, 2026 | ~50% of requested volume | [4 sources, one origin: Nikkei interview with Nosaka] |
| 2027–28 DRAM supply-demand | Tighter than 2026 | [4 sources, one origin: Nikkei/Nosaka] |
| Micron 2027 capacity sold | ~75% | [2 sources: EconoTimes, shinbun.news, citing Mehrotra 18 Nov] |
| Micron 2027 capacity "sold out" / "nearly sold out" | Relay wording, not a company figure | [1×: Coinlive/Odaily; 1×: ChainCatcher] |
| 2028 allocations | Under discussion with customers | [2 sources: EconoTimes, shinbun.news] |
| Hiroshima new fab tool move-in | 2H28, phased ramp after | [4 sources] |
| Hiroshima new building investment | ~¥1.5T; ground broken 4 Jul 2026; volume 2029+ | [1×: shinbun.news] |
| Multi-year customer agreements | 26; ~$32B prepayments/commitments | [1×: shinbun.news, citing Mehrotra] |
| Contract tenor | Some to 2030–2031 | [2 sources: EconoTimes, shinbun.news] |
| HPE lead times | >40 weeks | [2 sources: EconoTimes, shinbun.news] |
| TrendForce DRAM contract price view | Flat 2H27; down from early 2028 | [1×: shinbun.news, citing TrendForce] |
| China CSP server-memory orders | Being cut; absorbed by North American buyers | [1×: shinbun.news, citing TrendForce] |
| Product split (HBM vs commodity DRAM) in the 50% figure | Not disclosed | [all sources] |

## Contradiction Check

- **[[Theses/MU - Micron Technology]], shortage-duration / pricing leg:** **supports** it and lengthens it. A Micron executive puts 2028 as tighter than 2026, which goes against the TrendForce-style 2028 price roll the market is anchoring on. It **challenges** nothing in Micron's disclosed 2027 book. The ~75% figure is unchanged from 18 Nov, so the "2027 sold out" headline is old news inflated by the relays. The genuinely new datapoints are the ~50% fill rate and the explicit "tighter in 2028" call.
- **Fill rate ≠ shortage depth:** when buyers know they will be allocated, they over-request (the same double-ordering risk flagged on the B300 40-week queue in [[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]]). A 50% fill rate on inflated requests may hide much less real unmet demand. The test is whether prepayments and take-or-pay terms keep growing (the $32B), since those are expensive to fake. Request counts are not.
- **[[Theses/000660 - SK Hynix]]:** **supports** the industry-level case. SK Hynix shares the same HBM-led squeeze on commodity DRAM, so a tighter 2027–28 lifts the pricing outlook for both. Micron's Hiroshima timeline (2H28 tools, 2029 volume) also means no new Micron capacity lands before SK Hynix's 2027–28 long-term agreements are priced. Nothing in this source covers SK Hynix's own fill rates.
- **Demand-side elasticity (`CY-6`):** the 26 Nov Commercial Times read flagged weaker PC sales after price rises and brands re-evaluating Q1 2027 memory buys. TrendForce now adds Chinese CSPs cutting server-memory orders. Both are early disposal or elasticity signals that cut against Nosaka's "tighter" call. For now, North American buyers absorbing the volume keeps the shortage intact. Watch whether that absorption holds through 2027 contract talks.
- **Source quality:** the speaker is a Micron subsidiary head, so he is talking his own book. There are no contract prices, no HBM/commodity split, and no customer names. That makes this a directional supply view, not an inflection datapoint. Related: [[Research/2026-11-25 - 000660 AMAT LRCX KLAC MU - Micron Accelerates HBM Expansion in Singapore and Taiwan - news]], [[Research/2026-11-25 - 000660 DRAM SNDK 285A NBIS MU - AI Server Buyers Face Surprise Price Hikes After Signing Contracts - news]], [[Research/2026-11-16 - 000660 DRAM SNDK 285A LRCX AMAT KLAC - Counterpoint Q3 DRAM Revenue Nears 200B Pricing Super-Cycle Not Volume Cycle - news]], [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]].

## Mental-model triggers

- `CY-6` (phase diagnostics): the allocation language (50% fill, 40-week lead times) says shortage phase. The China CSP order cuts and PC-side re-evaluation are the first counter-signatures to watch.
- `CY-3` ("AI demand is forever" error): a vendor projecting tighter conditions three years out is exactly the setup this model warns about. The falsifier is cancellation or push-out language in 2027 contract talks.
- `BM-1` (constrained step): the binding constraint is cleanroom and tool capacity, and Micron's next greenfield DRAM tools don't arrive until 2H28. That pins the supply side through 2028.

## Portfolio Impact

- **MU / [[Sectors/DRAM & HBM Memory]]:** modestly positive on how long the cycle lasts. The new datapoints are the 50% fill rate and "2028 tighter". The 2027 book is unchanged at ~75% sold.
- **000660 / DRAM:** supportive industry read-through. Watch TrendForce's 2H27 price-flattening call against Micron's view in 2027 contract negotiations.

## Source Excerpts

> "Nosaka said current customer fulfillment is about 50% of requested DRAM volumes." (EconoTimes)

> "Micron CEO Sanjay Mehrotra said about 75% of the company's 2027 production capacity had been sold. Micron is discussing allocations for 2028." (EconoTimes)

> "半導体メモリー「DRAM」の2027〜28年の需給について「26年比で一段と厳しくなる」との見通しを示した。" ("He said DRAM supply and demand in 2027–28 will become 'tighter still compared with 2026.'") (Nikkei)

Secondary sources (in source_words): https://www.chaincatcher.com/en/article/2308638, https://www.coinlive.com/news-flash/1180668. Cross-checks (not counted): https://www.nikkei.com/article/DGXZQOUB1637F0W6A111C2000000/, https://shinbun.news/articles/micron-dram-shortage-2027-2028/. The brief link https://tokenpost.com/news/business/63987 was unavailable at fetch time.
