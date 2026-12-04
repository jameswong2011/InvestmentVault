---
date: 2026-11-15
tags: [research, deep-dive, daily-intel-triage, Neoclouds & GPU-as-a-Service, NBIS, NVDA, CRWV, ORCL, off-balance-sheet, take-or-pay, residual-value-guarantee, data-center-ABS, private-credit, GPU-pricing, Nscale, Fed-FSR]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://nodiligence.substack.com/p/day-58-the-fed-found-over-3tn-of'
source_type: deep-dive
propagated_to: [NBIS, NVDA, CRWV, ORCL]
title: 'DAY 58: The Fed found over $3tn of AI obligations off balance sheet'
subtitle: 'The Fed’s survey put AI at the top of the risk list, Nscale’s notes get pricier the longer it stays private, and spare H100 hours at Nebius went for less than 2y contracts.'
publication: 'No Diligence (author: Haircut)'
post_date_utc: '2026-11-15T10:30:58Z'
source_words_basis: '3,633 words on the full free post body (Substack audience everyone, no paywall cut), title through disclaimer; images excluded'
supplementary_source: 'https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf (Box 2.2, used for cross-check only)'
---

<!-- vault_filename: 2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive.md -->

# DAY 58: The Fed Found Over $3tn of AI Obligations Off Balance Sheet (No Diligence)

## Thesis Delta

The consensus read of the AI credit tape is that stress is concentrated in CoreWeave's high-yield paper (~15%) and is a CRWV-specific problem, while the hyperscaler-backed build is funded on investment-grade names and safe. This post, anchored on the Fed's 13 Nov Financial Stability Report, argues the risk has migrated rather than shrunk: more than $3tn of undiscounted leases, take-or-pay contracts and residual value guarantees sit off the balance sheets of seven firms (including [[Theses/NVDA - Nvidia]] and [[Theses/ORCL - Oracle Corporation]]), first losses likely sit with the subordinated and equity buyers furthest from the tenant, and lenders are now visibly funding only signed-customer paper. For [[Theses/NBIS - Nebius Group]] the new datapoint is less flattering than the market assumes: Nebius's own interruptible H100 hours averaged $1.14 in 1–14 Nov, below the $1.40 filed 2y H100 contract average and at the $0.79 floor about a third of the time, while B300 spare hours held 68% of list. That supports the thesis's prepay-over-GPU-collateral framing (Insight #5) but sharpens the older-vintage residual risk the thesis assigns mainly to CRWV. No conviction trigger fires; the → CLOSE leg (capex gap funded primarily by GPU-collateralised debt) is context-touched only.

## Summary

The author (Haircut, a daily independent tracker on day 58 of an "AI infrastructure board" of 21 risk rows) opens with a split in the market: equity buyers put in orders for about six times the Anthropic shares on offer by day three of its roadshow, while the companies building the data centres Anthropic rents are paying more to borrow or still looking for lenders. The Fed's 13 Nov Financial Stability Report (data to 28 Oct) is the anchor. Its Box 2.2 on leverage in the data-centre build counts more than $680bn of advanced-computing debt issued by October, about 5.2 times the $130bn in all of 2023 and about 31% of nonfinancial investment-grade issuance (from under 6% in 2023), with more than $1.1tn of related public debt outstanding. For Amazon, Alphabet, Broadcom, Meta, Microsoft, NVIDIA and Oracle, not-yet-commenced leases exceed $1tn undiscounted and take-or-pay contracts plus residual value guarantees exceed $2tn. The author stresses these are not comparable with debt because nobody has discounted them, but argues they show where the risk has moved: a take-or-pay contract is rent owed whether the capacity is used or not, and a residual value guarantee covers the lender if the asset is worth less at lease end. Much of it runs through special purpose entities issuing senior and subordinated debt; the senior piece leans on the big tech name, while high-yield funds, life insurers, BDCs and private-debt vehicles hold the subordinated and equity pieces, so the first losses on a late or impaired building probably sit with the buyers furthest from the tenant. The largest US bank holding companies have close to $1tn of exposure across big tech, developers, AI SPEs, private credit and utilities (covered by the annual stress test), and Japanese and French banks hold about $95bn of US-dollar data-centre loans on balance sheet. Securitised data-centre debt is small (CREFC: $21.9bn of ABS/CMBS through 6 Nov, about 3% of the $680bn), but 5y single-A data-centre ABS spreads widened to T+257bp over the latest three months from T+195bp in Q1, consistent with CoreWeave's own junk bonds near 15%. The Fed's survey of 23 contacts put AI at the top of the risk list (87% by one reading of the chart, from 50% of 20 in spring), citing stretched valuations, AI-enabled cyberattacks and complex AI-related financing including "circular financing arrangements"; mentions of higher long-term rates rose sharply, and the 10y has since climbed to about 5.14% with a December hike fully priced.

The second section is the Nscale case study of what the Fed calls complex financing. Nscale still has about $26bn of the Monarch build to fund. Its convertible notes (per the 12 Nov S-1/A) pay 2% initially, 3% from 30 Jun 2027 and 5.5% from 30 Dec 2027, mature 15 Jun 2028, and convert automatically at listing. On the full $3.36bn, if NVIDIA's ~16 Nov $1bn tranche comes in as notes, annual cost steps from about $67m to $101m to $185m (2.75x). The step-up to 5.5% lands just as Anthropic's 460MW at Monarch is reportedly due online in late 2027, and if Nscale has not listed, the whole amount matures in June 2028 mid-build; $3.36bn is about 94% of Nscale's $3.58bn cash at 30 Sep. NVIDIA would hold $2bn, about 59.5%, of an unsecured pre-listing convert in a customer buying its chips, ranking behind project lenders, with no obligation to give Nscale allocation priority or pricing. Meanwhile Nscale has non-cancellable GPU and equipment orders, no binding commitments for Anthropic-build financing, and Anthropic can end a late tranche without liability (GPU-shortage delays excused only up to a limit). The author's conclusion: most Monarch timing risk sits with Nscale and its unsecured noteholders, which is the NVDA exposure.

The third section reads CoreWeave's $3.1bn fifth delayed-draw term loan (DDTL V). It requires interest-rate hedges covering at least 95% of expected outstanding loans to start within 45 days of the draw period ending 30 Sep, which by the business-day rule falls on Monday 16 Nov; a miss is a general covenant breach with a 30-day cure, not an immediate default, and nothing public confirmed the swaps by 14 Nov. The hedge covers SOFR only: on about $2.75bn carried at a 9% effective rate, a 1pt SOFR rise costs about $27.5m a year unhedged versus about $1.4m at 95% hedged, but the 4.50% margin stays, giving roughly 8.4% at 3.90% SOFR. CoreWeave's CFO reportedly expects 7–7.5% on a new Meta-backed loan; the gap is what lenders charge for CoreWeave's own customers against Meta's credit. The same preference showed elsewhere: Citi is in talks to lead a $2bn take-or-pay-backed financing for Argentum AI, and Firmus shelved a $3–5bn bond and loan. A swap struck now likely locks in a rate that already includes the December hike, and nothing in the agreement sets what GPUs earn after the first contract or what they resell for, so renewal and residual risk stay with CoreWeave through 15 Nov 2031.

The fourth and fifth sections are the GPU-pricing evidence that bears most directly on NBIS. Nebius moved interruptible capacity to floating prices on 8 Oct (floors $0.99 Blackwell, $0.79 Hopper) and removed the ceiling on 2 Nov. A public hourly dashboard for 1–14 Nov shows newest-generation scarcity and oldest-generation slack: B300 spot averaged 68% of list and above list in about 9% of region-hours (to $15), while H100 spot sat at 25% of list, under the filed 2y average. Executed on-demand indices (Ornn H100 $3.29, Silicon Data $3.13 up 10.6% w/w) clear far above Nebius spare hours, so the author cautions that a single-region H100 floor says more about idle H100s there than the market. Comparing CCIR filed 2y averages with seller listings and posted ladders, every source puts signed deals well under asking, with the gap widest for the oldest chips. On a $537,196 eight-GPU B300 server (~$67,150/GPU), a 2y contract at the filed $4.16 returns about 1.09x the hardware before power, hosting, networking and interest; at Avian's $5.05, 1.32x; at posted $6.97, 1.82x. A lender sizing on posted prices would therefore be working from a much larger revenue line than contracts support, and the owner's profit depends on post-contract rent or resale. The author closes with a fair counter-case (the seven obligors are top credits, amounts are undiscounted, most guarantees are never called, Nscale's project debt amortises within contracts with ~20% average prepayment) and names falsifiers: Nscale lists before year-end, data-centre ABS spreads tighten back toward Q1, or spare H100 prices recover above the filed 2y average.

## Evidence

**Fed Financial Stability Report, 13 Nov 2026 (data to 28 Oct)**

| Metric | Value | Tag |
|---|---|---|
| Advanced-computing debt issuance, 2026 to Oct | >$680bn (~5.2x $130bn in 2023) | [2 sources: Haircut; Fed FSR Box 2.2] |
| Share of nonfinancial IG corporate issuance | ~31% (2026) vs <6% (2023) | [2 sources] |
| Public advanced-computing debt outstanding | >$1.1tn | [2 sources] |
| Not-yet-commenced leases, 7 firms (AMZN, GOOGL, AVGO, META, MSFT, NVDA, ORCL), undiscounted | >$1tn | [2 sources] |
| Take-or-pay + residual value guarantees, same firms, undiscounted | >$2tn | [2 sources] |
| Largest US BHCs exposure to big tech/developers/AI SPEs/private credit/utilities | ~$1tn | [1×: Haircut citing Fed] |
| Japanese + French bank US-dollar data-centre loans | ~$95bn | [1×: Haircut] |
| Survey contacts naming AI as top risk | ~87% of 23 (spring: 50% of 20) | [1×: Haircut chart reading] |
| US 10y at week end | ~5.14%; Dec hike fully priced | [1×: Haircut citing CNBC] |

**Credit pricing**

| Instrument | Value | Tag |
|---|---|---|
| US data-centre ABS + CMBS issued 2026 to 6 Nov | $21.9bn (~3% of $680bn) | [1×: CREFC via Haircut] |
| 5y single-A data-centre ABS spread, latest 3 months | T+257bp vs T+195bp Q1 (+62bp, different deals) | [1×: Haircut] |
| CoreWeave junk bond yield | ~15% | [1×: TheStreet via Haircut] |
| CRWV DDTL V | $3.1bn; ~$2.75bn carried 30 Sep; 9% effective; SOFR + 4.50% (~8.4% at 3.90% SOFR) | [1×: credit agreement, Q3 10-Q via Haircut] |
| DDTL V hedge deadline | 16 Nov 2026 (≥95% hedged); 30-day cure; 1.35x DSCR test; matures 15 Nov 2031 | [1×: Haircut] |
| SOFR +1pt cost on DDTL V | ~$27.5m/yr unhedged; ~$1.4m/yr at 95% hedged | [est.] |
| CRWV Meta-backed new loan | 7–7.5% expected | [1×: TheStreet via Haircut] |
| Firmus planned bond + loan | $3–5bn, shelved | [1×: Octus via Haircut] |

**Nscale convertible notes (S-1/A, 12 Nov)**

| Item | Value | Tag |
|---|---|---|
| Notes outstanding if NVDA 16 Nov tranche is notes | $3.36bn; NVDA $2bn (~59.5%) | [1×: Nscale S-1/A via Haircut] |
| Coupon ladder | 2% → 3% (30 Jun 2027) → 5.5% (30 Dec 2027); maturity 15 Jun 2028 | [1×] |
| Annual cost on $3.36bn | ~$67m → ~$101m → ~$185m | [est.] |
| Nscale cash 30 Sep (preliminary) | $3.58bn; notes ~94% of it | [1×] |
| Monarch left to fund | ~$26bn | [1×] |

**Nebius spot vs contract pricing, 1–14 Nov ($/GPU-hr)**

| GPU | Spot avg | % of list | List | Filed 2y avg (CCIR) | Spot / filed |
|---|---|---|---|---|---|
| B300 | 6.48 | 68% | 9.50 | 4.16 | 1.6x |
| B200 | 3.85 | 45% | 8.50 | 3.48 | 1.1x |
| H200 | 1.88 | 35% | 5.40 | 1.90 | ~1.0x |
| H100 | 1.14 | 25% | 4.50 | 1.40 | 0.8x |

All rows [1×: public compute dashboard + Nebius price list + CCIR via Haircut]. H100 at the $0.79 floor ~1/3 of hours; B300 above list in ~9% of region-hours (max $15). Executed indices: Ornn H100 $3.29, H200 $6.73, B200 $9.72 (13 Nov); Silicon Data H100 $3.13 (14 Nov, +10.6% w/w) [1×: via Haircut].

**Filed vs listed (reserved median) vs posted 2y**

| GPU | Filed | Listed median | Posted 2y | Filed discount to listed |
|---|---|---|---|---|
| B300 | 4.16 | 5.80 (116 setups) | 6.97 | −28% |
| B200 | 3.48 | 5.56 | n/a | −37% |
| H200 | 1.90 | 3.28 | 3.75 | −42% |
| H100 | 1.40 | 3.17 | 2.68 | −56% |

**B300 hardware payback (2y, per GPU, before power/hosting/networking/interest)**

| Price basis | 2y revenue | Multiple of ~$67,150 GPU cost | Tag |
|---|---|---|---|
| Filed $4.16 | ~$72,900 | 1.09x | [est.] |
| Avian $5.05 | ~$88,500 | 1.32x | [est.] |
| Posted $6.97 | ~$122,100 | 1.82x | [est.] |

## Contradiction Check

**[[Theses/NBIS - Nebius Group]] (Live Portfolio Full weight; thesis conviction medium, unchanged).** Supports Insight #5 (customer prepayment moves NBIS out of the DDTL trap) and Insight #2's conditional balance-sheet edge: lenders are pricing signed-customer credit tightly and everything else wide (Argentum vs Firmus; Meta-backed CRWV debt at 7–7.5% vs DDTL V ~8.4–9%), which is the relative-funding advantage NBIS gets from 100%-prepaid Q3 deals ([[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]). It challenges two things. First, Insight #1's execution-vs-credit decorrelation from CRWV: wider data-centre ABS spreads and a rising 10y are sector-wide funding-cost beta, and the 3.5bn 364-day Citi facility matures in Oct 2027 into that regime ([[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]]). Second, Insight #6 and the §Key Metrics working-rate table: Nebius's own H100 interruptible hours at $1.14 (floor a third of the time) put a live, Nebius-specific mark on the older-vintage residual the thesis mostly attributes to CRWV, while B300 spare hours near list support the scarcity premium on new capacity. Outstanding Question #11 (funding mix off GPU collateral) gains a reason to check: if lenders size on filed rather than posted prices, any GPU-collateralised tranche carries far less revenue cover than headline rates imply. The → CLOSE leg (capex gap funded primarily by GPU-collateralised debt) is context-touched, not fired; → LOW dilution clause not touched.

**[[Theses/NVDA - Nvidia]] (Live Portfolio Medium).** Directly bears on the 2026-11-13 Outstanding Question on which guarantee/supply-commitment definition is right: the Fed names NVIDIA among the seven firms whose undiscounted leases, take-or-pay and RVGs exceed $3tn combined, and its text notes GPU makers "often provide a guaranteed residual value of the GPU collateral". Nscale adds a concrete instance: NVIDIA would hold ~59.5% of an unsecured, step-up, pre-listing convert in a chip customer, behind project lenders, alongside the reported RVG talks on Nscale's West Virginia build ([[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]]). This challenges the §Risks framing that vendor credit is a manageable sales lubricant; it is now on the regulator's list. Catalyst: 18 Nov AEDT FQ3 call (first under interim CEO Kress) for any guarantee disclosure.

**[[Theses/CRWV - CoreWeave]] (not held; context).** DDTL V hedge deadline 16 Nov with a 30-day cure sits outside the → CLOSE "DDTL covenant breach disclosed" clause unless the cure lapses; watch the next filing. The filed-vs-posted gap and H100 spot under filed 2y average touch the → HIGH "Hopper re-rent >70% of original contracted rate" leg adversely. Builds on, not duplicates, [[Research/2026-11-07 - NBIS - CoreWeave Bond Yield Tops 16pct AI Credit Stress - news]], [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]] and [[Research/2026-11-11 - NBIS CRWV - CoreWeave Turns to Customer Prepayments Shorter Contracts to Fund AI Growth - news]].

**[[Theses/ORCL - Oracle Corporation]] (context).** One of the seven named obligors; extends [[Research/2026-11-02 - NBIS ORCL NVDA SPCX CRWV - Oracle Files to Sell 20 Billion in New Stock Bonds to Finance AI Buildout - news]].

**Off-balance-sheet mechanics.** The firm-level backstop figures (Alphabet $91.9bn, Meta $41.5bn RVGs) are already in [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]]; what is new here is the Fed's aggregate (>$3tn across seven firms), the bank-exposure sizing, and the ABS spread move. Template context: [[Macro & Technology/AI Datacenter Financing Mechanism Design]], [[Macro & Technology/Sustainability of AI Capex]], [[Sectors/Neoclouds & GPU-as-a-Service]]. Nscale background: [[Research/2026-10-07 - NBIS NVDA - Nscale Anthropic Compute Financing Monarch IPO - deep-dive]].

**Mental-model touch.** Perez frenzy-phase financing (debt and contingent claims outgrowing equity, regulator naming circular financing) and the residual-value problem (the hardware-payback table shows a 2y filed contract barely covers the GPU) both fire for the neocloud sector; /sync to decide placement.

## Source Excerpts

> "Those off-balance-sheet amounts aren’t directly comparable with debt, because nobody has discounted them. Even so, they point to where the risk in this build has moved."

> "The senior debt most likely leans on the big tech firm’s name. The first losses, if a building comes in late or worth less, probably sit with the buyers furthest from the tenant."

> "So Nscale’s orders are fixed, its customer can walk away from a late tranche, and its notes cost more every half-year the listing slips."

> "Odds are a swap struck now locks in a rate that already includes the December hike, so it takes away the risk of further rises without making the loan any cheaper."

> "Nebius offers spare H100s in only one region, so its floor price probably says more about idle H100s there than about the H100 market."

> "A lender sizing a loan on posted prices would be working from a much bigger revenue line than the one in the contracts."

> "The view weakens if Nscale lists before the end of the year, if data-centre ABS spreads tighten back toward the first quarter’s, or if spare H100 prices climb back above the filed 2y average."

Coming up per the author: CRWV hedge deadline 16 Nov; NVIDIA's further $1bn into Nscale around 16 Nov; banks could start selling CoreWeave's chip-backed loan the week of 16 Nov; NVIDIA Q3 on 17 Nov US; Anthropic pricing 18–19 Nov; Monarch second-building term window ends around 28 Nov; FOMC 8–9 Dec.
