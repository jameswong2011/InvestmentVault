---
date: 2026-12-08
tags: [research, Neoclouds & GPU-as-a-Service, NBIS, CRWV, MSFT, META, prepayments, GPU-auction, preemptible-capacity, GPU-pricing, B300, GB300, asset-backed-debt, 2027-capex]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://theinference.org/article/nebius-auctions-its-gpus-and-asks-for-up-to-half-the-cash-up-front'
source_type: news
publication: 'The Inference (free full text)'
authors: 'Vincent Jiang'
title: 'Nebius auctions its GPUs and asks for up to half the cash up front'
source_words_basis: '887 words: headline through the Business takeaway, excluding the ticker-quote strip, the reader poll and the numbered Sources list. Chart data tables were kept as stated in the article.'
capture_note: 'Single-source WebFetch of the free page, published 7 Dec 2026 11:13 AM ET (about 03:13 on 8 Dec Sydney time). The piece says it was drafted with AI from its cited sources (Dealroom, StockAnalysis BofA and UBS conference transcripts, StockTwits/Yahoo, Bloomberg via Yahoo) and then edited and fact-checked by the byline. Every figure here is as the article states it. None was checked against the underlying transcripts.'
propagated_to: ['NBIS', 'CRWV']
---

# Nebius Auctions Its GPUs and Asks for Up to Half the Cash Up Front

*The Inference, Vincent Jiang, published December 7, 2026 (11:13 AM ET; 2026-12-08 03:13 Sydney). This article puts together Arkady Volozh's comments (via Dealroom), Nebius management remarks at the BofA Leveraged Finance Conference (1 Dec) and UBS Global Technology and AI Conference (2 Dec), Wells Fargo per-MW pricing estimates, SemiAnalysis GPU contract pricing and the Bloomberg Intelligence neocloud forecast cut. It affects [[Theses/NBIS - Nebius Group]] (live book, Full). It also reads through to [[Theses/CRWV - CoreWeave]] (not held). The Microsoft and Meta contracts are the credit anchor. Sector: [[Sectors/Neoclouds & GPU-as-a-Service]].*

## Thesis Delta

Consensus assumes the neocloud build is now a financing problem: Bloomberg Intelligence cut its 2027–2030 neocloud spend forecast by 40% on 7 Dec, and NBIS fell 7.29% that day while CRWV fell 5.10%. This source implies a different risk for [[Theses/NBIS - Nebius Group]]. Funding does not look like the binding constraint: prepayments ($17–20B), contract-backed debt (>$10B) and cash ($7.4B) cover 75–85% of the $40–45B 2027 capex before any new bond is sold. The real exposure is the **spread between short and long contract prices**. Wells Fargo puts the short end at about $45M/MW and the long end at about $20M/MW. The new auction, and up to 50% cash up front, only work while capacity is scarce. SemiAnalysis just logged the first monthly fall in B300/GB300 contract prices (−10% in November). If the short end slides toward the long end, the prepayment pool that funds the build shrinks, so the risk that matters is the spread, not the backlog or bond-market access. There is also an execution flag. The New Jersey site booked by Microsoft slipped to Q2 2027, and the $7B annualized revenue target moved from December 2026 to February 2027. That is a dated, observable milestone for any revenue/ARR-run-rate Conviction Trigger on the thesis. This note flags it only. `/sync` should check the thesis's exact trigger wording. No conviction or status change.

## Summary

The news hook is a new sales mechanism. A few weeks ago Nebius opened an auction for its **preemptible capacity**, meaning power and GPUs that can be pulled back if the primary tenant wants them. Volozh says some buyers are asked to pay **up to half the money up front**. He says that cash roughly covers the capital cost of the capacity they take. He describes the sales job as having moved from selling to "distributing", because customers now take his team to lunch. The scale behind it: more than **5 GW contracted**, mostly in North America. Nebius is selling compute into late 2027, and 2028 deals are under discussion. Volozh's industry arithmetic is 10–15 GW built a year, possibly 20, at roughly $50B per GW, or trillions in total. Nebius's own 2027 share is **$40–45B of capex**, of which about $30–35B serves the gigawatt coming online next year. The article's chart shows how steep the ramp is. Quarterly capex rose from $0.42B in Q4 '24 to $7.3B in Q3 '26, while revenue rose from $0.04B to $0.98B. Capex ran at 7.4× quarterly revenue.

The second part is the financing stack, which management set out at the BofA conference on 1 Dec. Customer prepayments of $17–20B, more than $10B of asset-backed debt against the Microsoft and Meta contracts, and $7.4B of cash on hand cover 75–85% of the build before any new bond. The Meta deal splits into **$12B of dedicated capacity** and **up to $15B of purchase commitments**. Both carry investment-grade credit, and the article says that is what makes the borrowing work. The article's framing is that "the cash arrives before the chips do". Customers and contract-backed lenders fund the build, not equity or unsecured bond investors.

The third part is the complication. Auctions and heavy prepayment work only while capacity stays scarce, and the scarcity is being repriced. Wells Fargo estimates Nebius's 3–6-month contracts at about **$45M per MW annualized**, more than double the **$20M per MW** on 1–3-year deals. CoreWeave's short-term rate is about $40M per MW. Against that, SemiAnalysis recorded B300 and GB300 contract prices **falling 10% in November**, the first monthly decline it had seen. Buyers could also negotiate for 20,000 GB300s starting February 2027. On 7 Dec Bloomberg Intelligence cut its 2027–2030 neocloud spending forecast by 40%, to **$754.8B from $1.27T**, citing financing, permitting and construction. Nebius's own delivery record adds to the concern. The New Jersey site that Microsoft booked slipped to Q2 2027, and the **$7B annualized revenue target** moved from December 2026 to February.

The bull rebuttal is demand. Payback on the core 1–3-year book fell from two to three years to **one year and seven months in Q3**. Five-year contracts have just opened to all customers. Enterprise names including Datadog, Snowflake and Databricks have signed multi-year deals. The article cites CoreWeave's 130,000-plus GPUs up for renewal at November rates as evidence that short capacity stays valuable. The author's conclusion is conditional. If the short end keeps sliding toward the long end, the prepayments funding the build shrink faster than new megawatts arrive. The auction then turns from a rationing tool into a discount tool. Two dated readings settle it: the February 2027 revenue milestone and the next monthly B300 contract-price print. In the article's words, "the whole financing stack priced" scarce megawatts that clear at a premium.

## Evidence

| Data point | Value | Provenance |
|---|---|---|
| Max cash up front asked of some auction buyers | up to 50% (said to roughly cover capital cost) | [1×: Volozh via Dealroom, via The Inference] |
| Contracted capacity | >5 GW, mostly North America | [1×: Volozh via Dealroom] |
| Selling horizon | into late 2027; 2028 deals under discussion | [1×: Volozh via Dealroom] |
| Industry build rate (Volozh) | 10–15 GW/yr, possibly 20, at ~$50B/GW | [1×: Volozh via Dealroom] |
| Nebius 2027 capex | $40–45B (of which ~$30–35B for the GW coming online next year) | [2 sources: BofA transcript, press, via The Inference] |
| Customer prepayments (2027) | $17–20B | [2 sources: BofA transcript, StockTwits/Yahoo] |
| Asset-backed debt vs MSFT and META contracts | >$10B | [2 sources: BofA transcript, StockTwits/Yahoo] |
| Cash on hand | $7.4B | [2 sources: BofA transcript, StockTwits/Yahoo] |
| Share of build covered before new bonds | 75–85% | [2 sources: BofA transcript, StockTwits/Yahoo] |
| Meta deal split | $12B dedicated + up to $15B purchase commitments (IG credit) | [1×: BofA transcript] |
| Quarterly capex / revenue, Q4 '24 | $0.42B / $0.04B | [1×: Nebius SEC filings via The Inference] |
| Quarterly capex / revenue, Q4 '25 | $2.06B / $0.23B | [1×: Nebius SEC filings via The Inference] |
| Quarterly capex / revenue, Q1 '26 | $2.47B / $0.4B | [1×: Nebius SEC filings via The Inference] |
| Quarterly capex / revenue, Q2 '26 | $5.65B / $0.58B | [1×: Nebius SEC filings via The Inference] |
| Quarterly capex / revenue, Q3 '26 | $7.3B / $0.98B (7.4×) | [1×: Nebius SEC filings via The Inference] |
| Nebius 3–6-month contract price | ~$45M/MW annualized | [1×: Wells Fargo est., via StockTwits/Yahoo] |
| Nebius 1–3-year contract price | ~$20M/MW annualized | [1×: Wells Fargo est.] |
| CoreWeave short-term contract price | ~$40M/MW annualized | [1×: Wells Fargo est. / press] |
| B300/GB300 contract price change, Nov 2026 | −10% (first monthly decline recorded) | [1×: SemiAnalysis via StockTwits/Yahoo] |
| GB300 block negotiable | 20,000 GPUs starting Feb 2027 | [1×: SemiAnalysis via StockTwits/Yahoo] |
| BI 2027–2030 neocloud spend forecast | $754.8B (from $1.27T, −40%), cut 7 Dec 2026 | [2 sources: Bloomberg via Yahoo, StockTwits/Yahoo] |
| Microsoft-booked New Jersey site | slipped to Q2 2027 | [1×: StockTwits/Yahoo] |
| $7B annualized revenue target | moved from Dec 2026 to Feb 2027 | [1×: StockTwits/Yahoo] |
| Payback, core 1–3-year book | 2–3 years → 1 year 7 months (Q3) | [1×: BofA/UBS transcripts] |
| CoreWeave GPUs up for renewal | 130,000+ at November rates | [1×: StockTwits/Yahoo] |
| Share moves 7 Dec (after hours, 7:47 PM EST) | NBIS −7.29%, CRWV −5.10%, MSFT +2.01%, META +4.17% | [1×: The Inference quote strip] |

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]], financing / dilution risk:** this pushes back on the bear view that Nebius needs repeated equity or high-yield raises to fund 2027. On management's numbers, customer cash plus contract-backed debt plus balance-sheet cash covers 75–85% of the $40–45B plan. The 50% auction prepayment is a new, customer-funded source on top of that. It supports the capital-light-growth framing, provided the prepayments arrive.
- **Same thesis, pricing / demand durability:** this is a challenge. The prepayment-heavy model depends on the ~2.25× premium of short contracts over long ones. SemiAnalysis's first monthly B300/GB300 decline (−10%) and the BI forecast cut are the first hard data showing that spread can compress. That would shrink the prepayment pool at the same time capex peaks. The honest read: the 1y7m payback on the 1–3-year book is the bull's best number, and it was measured at prices that may now be past their peak.
- **Same thesis, execution / revenue-milestone trigger:** the New Jersey slip to Q2 2027 and the $7B annualized revenue target moving to February 2027 are new delivery slippage. The vault's Q3 watch items included a 2026-exit revenue/ARR leg. `/sync` should check whether the thesis's Conviction Triggers name a run-rate or delivery date that this touches. Flag only, no auto `/status`.
- **[[Theses/CRWV - CoreWeave]] (not held):** same mechanics. Its ~$40M/MW short-term rate and 130,000+ GPUs renewing at November rates make it the most direct test of whether short-term pricing holds. A weak CRWV renewal print would read across to NBIS's auction economics.
- **Non-consensus framing:** the 7 Dec sell-off read the BI cut as "funding is drying up". For Nebius the funding is largely pre-arranged and customer-sourced. The variable the market is under-watching is the monthly GPU contract-price print and the short-long spread, not bond spreads or backlog size.
- **Live-book read-through:** none of 000660, NET, PANW, MRVL, ANT or the BTC short is named in the source. If neocloud capex is cut industry-wide, the GPU build slows, which is an indirect second-order input for HBM demand ([[Theses/000660 - SK Hynix]]). The source gives no memory figures, so treat this as a hypothesis only.
- **Mental-model triggers (for `/sync`, hypotheses):** scarcity-pricing / capital-cycle peak (auction premia persist only while supply lags), and customer-funded capex (prepayments as working-capital float) as a check on dilution. Sector for `/sync`: [[Sectors/Neoclouds & GPU-as-a-Service]].

## Source Excerpts

> "Buyers now bid for Nebius's preemptible capacity, the power that can be pulled back if the primary tenant wants it, and Arkady Volozh says some customers are asked for up to half the money up front, cash he says roughly covers the capital cost of what they take."

> "Customer prepayments of $17 billion to $20 billion, more than $10 billion of asset-backed debt against the Microsoft and Meta contracts, and $7.4 billion of cash on hand. That covers 75% to 85% of the build before a single new bond is sold."

> "But if the short end keeps sliding toward the long end, the prepayments funding the build shrink faster than new megawatts arrive, and the auction becomes a discount mechanism instead of a rationing one."

> "Two dated readings settle it: the February 2027 revenue milestone, and the next monthly print on B300 contract prices."

Underlying sources cited by the article: Dealroom News (7 Dec), StockAnalysis transcripts of the BofA Leveraged Finance (1 Dec) and UBS Global Technology and AI (2 Dec) conferences, StockTwits/Yahoo Finance on Morgan Stanley's CRWV/NBIS scenarios (7 Dec) and on SpaceX GPU rental offers (6 Dec), and Bloomberg via Yahoo Finance on the neocloud spend cut (7 Dec).
