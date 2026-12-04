---
date: 2026-11-12
tags: [research, daily-intel-triage, news, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, NBIS, NVDA, CRWV, GPU-rental]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://www.tokenpost.com/news/technology/56079'
source_type: news
propagated_to: ['NBIS', 'NVDA', 'CRWV']
---

# Nvidia GPU Rental Rates Rise, With H200 Up Nearly 49% in a Month

## Thesis Delta

Consensus, and the vault's own neocloud bear frame ([[Sectors/Neoclouds & GPU-as-a-Service]] heuristic #3, [[Theses/CRWV - CoreWeave]] Insight #2, [[Theses/NVDA - Nvidia]] §Mental Models #18), still assumes the marginal GPU-hour deflates as each generation ages and Blackwell supply ramps. The mid-November Ornn Compute Price Index, reported by TokenPost on 12 November 2026, says the opposite for a fourth straight month: all four tracked Nvidia parts rose month on month, with the two-year-old H200 up nearly 49% to about $7.75 per GPU-hour, B200 up 32% to about $9.84, H100 up 8.3% to $3.25 and the six-year-old A100 up 11.58% to $1.06. For [[Theses/NBIS - Nebius Group]] the new number that matters is the H200: at ~$7.75 on completed neocloud transactions it now sits about 1.4× Nebius's own 1 October on-demand list of $5.40, so the list hike filed on 24 October looks under-priced against the transaction tape, not aggressive. This is spot/short-term colour, not a Nebius contract print, and no Conviction Trigger fires. No conviction or status change on any name.

## Summary

TokenPost (Simon Yoon, published Thursday 12 November 2026, 7:05 PM EST) reports the mid-November monthly reading of Ornn's GPU rental index. Every one of the four Nvidia models Ornn tracks got more expensive to rent versus the preceding month's reading. The H200 led with a rise of nearly 49% to about $7.75 per GPU-hour. The B200 rose 32% to about $9.84 and remains the most expensive part in the index. The H100 rose 8.3% to $3.25, and the A100, the oldest and cheapest part, rose 11.58% to $1.06. The piece frames the result simply as higher hourly costs for AI-compute buyers. It also gives two relative-price observations: a B200 hour costs roughly nine times an A100 hour, and an H200 hour costs more than twice an H100 hour.

The article's useful methodological content is about what Ornn actually measures. The index is built from rental transactions completed by neocloud providers, the cloud companies that rent GPU capacity for AI workloads, rather than from prices posted in listings. It weights higher-volume transactions more heavily and settles each day at midnight ET. Ornn also runs a marketplace for GPU capacity and uses the index as the pricing reference there, with customers able to rent spot capacity pay-as-you-go or reserve access for a set period. The hourly rates are the cost of rented compute time, not the price of buying a physical GPU. The author warns that because the index is transaction-based, its readings can differ from advertised rental rates.

The scope is narrow. It is a ~290-word data note. It gives no absolute prior-month levels, no volumes, no split between spot and reserved transactions, no provider names and no explanation of why the H200 moved so much more than the H100. It also does not mention that Ornn is itself a marketplace operator whose index prices its own book, which matters when reading a single month's 49% move. Read it as a direction-of-travel print from one series, consistent with the a16z/Ornn year-to-date data and the B200 trackers already in the vault, not as a standalone rate card.

## Evidence

**Ornn Compute Price Index, mid-November 2026 reading vs preceding month**

| GPU | $/GPU-hour | m/m change | Implied prior-month level | Tag |
|---|---|---|---|---|
| B200 | ~$9.84 | +32% | ~$7.45 | [1×: tokenpost.com]; prior [est.] |
| H200 | ~$7.75 | ~+49% ("nearly") | ~$5.20 | [1×: tokenpost.com]; prior [est.] |
| H100 | $3.25 | +8.3% | ~$3.00 | [1×: tokenpost.com]; prior [est.] |
| A100 | $1.06 | +11.58% | ~$0.95 | [1×: tokenpost.com]; prior [est.] |

**Relative pricing**

| Ratio | Article | Computed from levels | Tag |
|---|---|---|---|
| B200 / A100 | "roughly nine times" | ~9.3× | [1×: tokenpost.com]; [est.] |
| H200 / H100 | "more than twice" | ~2.4× | [1×: tokenpost.com]; [est.] |

**Index methodology**

| Item | Detail | Tag |
|---|---|---|
| Basis | completed neocloud rental transactions, not listings | [web: tokenpost.com] |
| Weighting | higher-volume transactions weighted more | [web: tokenpost.com] |
| Settlement | daily, midnight ET | [web: tokenpost.com] |
| Use | pricing reference for Ornn's own spot / reserved GPU marketplace | [web: tokenpost.com] |

**How this updates prior vault rental marks**

| Prior note | Prior figure | This print | Read |
|---|---|---|---|
| [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]] | H200 ~+160% YTD to mid-Oct (a16z/Ornn); median on-demand H200 ~$4.27–4.94; Nebius H200 list $4.50→$5.40 from 1 Oct | H200 ~$7.75, +~49% m/m | H200 now ~1.6–1.8× the Oct median band and ~1.4× Nebius list [est.]; compounding on +160% YTD implies H200 roughly 3.9× its 1 Jan level [est., mixes series windows] |
| [[Research/2026-11-09 - NVDA NBIS - Nvidia B200 GPU Rental Rates Surge 74pct in Three Months - news]] | Ornn B200 $6.58 → $9.76 (late Jul → late Oct); SemiAnalysis $8.01 end-Sep; Nov medians $6–8.50 | B200 ~$9.84, +32% m/m | Only ~+1% above the late-Oct $9.76 mark [est.], so the B200 step-up happened inside October and has held, not accelerated |
| [[Research/2026-10-25 - NBIS NVDA CRWV - H100 Rental Prices Spiking Even as Wall Street Worries About an AI Bubble - news]] | Silicon Data H100 $2.88 (24 Oct), +44% from Dec | H100 $3.25 | Different index; higher, consistent direction |
| [[Research/2026-11-02 - NBIS NVDA SPCX CRWV - H100 Rental Prices Showing Signs of a Decline 19pct Below October Average - news]] | H100 "−19%" judged a panel artefact | H100 +8.3% m/m on Ornn | Supports the artefact read |

| Not disclosed | absolute prior-month levels; volumes; spot vs reserved split; provider names; any Nebius rate | [est. absence] |
|---|---|---|

## Contradiction Check

**[[Theses/NBIS - Nebius Group]] §valuation table (working Rubin hour $10, "$7 BW spot ≥$15 token-equivalent") and Upstream risk #5.** The H200 at ~$7.75 and B200 at ~$9.84 on completed transactions put Hopper and Blackwell spot at or above the thesis's $7 Blackwell spot reference and close to the $10 working Rubin hour. That supports Insight #6's cash-rate framing on the spot tape, but it does not test it: the $10 working hour is a contracted Rubin rate on multi-year paper, and Ornn measures neocloud spot and short reservations. It also sharpens the tension in risk #5. If the market-clearing hour is rising this fast, Nvidia (and memory suppliers) have room to reprice the chips Nebius buys for 2027 capacity, so the rental tailwind helps NBIS only on already-purchased fleet and on contracts that reset. The more direct read is on the 1 October list hike: Nebius's H200 at $5.40 is now below the transaction index, which says Nebius left price on the table or is deliberately prioritising term commitments. No Conviction Trigger is touched; those resolved on the 12 Nov Q3 print, not on rental indices.

**[[Theses/NVDA - Nvidia]] §Mental Models #18 (price-vs-volume) and the "unexercised pricing power" insight.** A third consecutive source after the 24 Oct a16z/Ornn note and the 9 Nov B200 note shows marginal pricing rising across every generation, now including the A100. That again challenges #18's deflating-marginal-hour leg and supports the under-pricing insight. It says nothing about ASIC share, China (the H200's rental strength is not a China-sales proxy), or Rubin pricing.

**[[Theses/CRWV - CoreWeave]] Insight #2 (DDTL collateral marked against rates that "have fallen 50–70% from peaks").** This is the clearest challenge: transaction-based rates on Hopper and even Ampere are rising, which helps collateral coverage on the existing fleet in the near term. It does not resolve the thesis's credit concern, which is about re-rent rates in 2027–2028 and unsecured spreads, but the "spot has collapsed" premise is now stale on every tracker the vault holds.

**Data-quality caveat.** A 49% one-month move from a single index whose operator also runs the marketplace it prices deserves scepticism. The H200 jump far outruns the H100's +8.3%, and the article offers no mechanism. The prior-month levels in the Evidence table are back-solved from percentages and the two series in the comparison rows use different windows. Treat this as confirmation of direction, not as a precise level to underwrite. The honest overall read is that this print confirms priors already in the vault and challenges nothing new except how far the H200 has run past Nebius's own list price.

## Source Excerpts

> "The H200 rate rose nearly 49% from the preceding month to about $7.75 per GPU-hour. B200 reached about $9.84 per GPU-hour after a 32% increase. H100 was priced at $3.25 per GPU-hour, up 8.3%, while A100 reached $1.06, a rise of 11.58%." [web: tokenpost.com]

> "Ornn's index tracks rental transactions completed by neocloud providers … It gives more weight to transactions with higher volume and settles each day at midnight ET. The resulting rates reflect completed rentals rather than prices posted in listings." [web: tokenpost.com]

> "Because the index is based on completed transactions, its readings can differ from advertised rental rates." [web: tokenpost.com]
