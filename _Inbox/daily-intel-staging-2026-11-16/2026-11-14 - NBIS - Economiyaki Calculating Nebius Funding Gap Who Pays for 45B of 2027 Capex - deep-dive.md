---
date: 2026-11-14
tags: [research, neoclouds, NBIS, CRWV]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://economiyaki.substack.com/p/calculating-nebius-funding-gap'
source_type: deep-dive
author: 'Economiyaki'
propagated_to: ['NBIS', 'CRWV']
---

<!-- vault_filename: 2026-11-14 - NBIS - Economiyaki Calculating Nebius Funding Gap Who Pays for 45B of 2027 Capex - deep-dive.md -->

# Calculating Nebius Funding Gap — Economiyaki

## Thesis Delta

Consensus after the 12 November print, and the CFO's framing, reads "75–85% of 2027 capex is funded by prepayments and asset-backed financing" as close to self-funding, anchored on the headline that Q3 prepayments covered more than 100% of deal capex. This source's arithmetic says prepayments alone cover only ~38–50% of the $40–45B 2027 programme ($17–20B); the rest of the "funded" 75–85% (~$10–21B) is implied GPU-and-contract-secured debt that has exactly one precedent so far (a $775M July term loan), so it must scale 13–27x. That puts the 2027 plan closer to the [[Theses/NBIS - Nebius Group]] CLOSE leg ("funds the capex gap primarily via GPU-collateralized debt") than the "prepay solved funding" read implies, and the unfunded $6–11B residual makes a further 9–16% ATM dilution in 2027 the base case.

Conviction-trigger touches (flag only; /sync to action, no /status implied): (1) **CLOSE leg 3 (GPU-collateralized debt)**: implied asset-backed debt of ~$10–21B is 25–47% of 2027 capex and at the high end exceeds the $17B prepayment floor. (2) **LOW leg 2 (>15% dilutive raise)**: the author's ATM scenarios run 5.9–32.7% for 2027, with the "half of the gap" high end at 16.3%. That crosses 15% on an annual basis; the thesis's 6-month window is still "definition pending". Mental-model trigger: Reflexivity / cost-of-capital loop. A lower share price raises dilution per dollar raised ($4B is 10.5% at $130 vs 13.7% at $100), so the funding residual worsens exactly when sentiment does.

## Summary

Economiyaki (an independent Substack that first flagged a Nebius funding gap in May 2026) published this free full-text analysis on 14 November 2026, two days after the Q3 print. The question is simple: who pays for $40–45B of 2027 capex when 2027 revenue is guided to only $12–13B? The author starts from CFO Dado Alonso's call statement that 75–85% of the capex range will be funded by "prepayments and asset-backed financing of our current investment-grade contracts", with $17–20B of 2027 customer prepayments that is "not a ceiling". The author then splits that 75–85% into its two parts instead of treating it as one number. The prepayment part looks credible: more than 90% of Q3 new contract value carried a prepayment, prepayments covered more than 100% of the associated capex on those deals (up from 50–60% in Q2), and deferred revenue rose from $1.6B at end-2025 to $9.4B at end-September. That is the balance-sheet evidence the author treats as real.

The disagreement with management sits in the second part. Netting $17–20B of prepayments out of a $30–38B "covered" envelope leaves roughly $10–21B of implied asset-backed debt. To date Nebius has done one such deal: a $775M term loan in July at SOFR + 2.50%, secured on GPUs and an investment-grade customer contract, ring-fenced at the subsidiary and maturing October 2030. The author accepts that the collateral is good (owned purpose-built sites, investment-grade contracts, 53.2% AI Cloud adjusted EBITDA margin in Q3 to service it), and that repeating it against more than $40B of similar contracted revenue is "not unbelievable". But scaling 13–27x at about the same spread is the swing factor. In other words, the >100% Q3 coverage headline applies to the new deals signed, not to the 2027 capex programme. At programme level prepayments cover "up to half", and lenders and shareholders fund the rest.

The residual 15–25% ($6–11B) has no named source. Cash is not the answer: Nebius held $7.4B at end-September, but with full-year 2026 capex raised to ~$27B, about $11.6B remains to be spent in Q4 alone, so most of that cash is likely gone by year-end. 2027 operating cash flow is hard to count on because part of the $12–13B revenue will already have been collected as prepayment. After costs and interest, the author expects OCF to cover only a small part of the gap. That leaves the two familiar channels. One is more convertibles (four deals in 15 months: $1B June 2025, $3.16B September 2025, $4.34B March 2026, $5.75B August 2026). The other is the ATM ($3.9B sold in the first nine months of 2026, $1.06B in Q3, which management calls a flexible tool, not a commitment). The author's conclusion is that more dilution in 2027 is "almost certain", and only its size and timing are open.

The dilution section quantifies both the history and the overhang. Shares outstanding rose 24% in 18 months, from 235.8M (March 2025) to 292.9M (September 2026). The ~57M new shares break down as ~11–12M from the September 2025 offering at $92.50, ~16M from swapping $800M of old converts in August 2026, ~17–18M from 2026 ATM sales, and ~12M from stock comp and other. Nvidia's $2B of pre-funded warrants sit outside the count. Full conversion of the remaining notes would add 68.6M shares (23.4%), but the next tranche only triggers above ~$139 against a $113.90 Friday close. The author treats the converts as a ceiling that only bites in a 3x-from-here world, and treats the ATM as the real near-term risk. The verdict is net constructive on direction: Nebius is in a better funding position than in May, and prepayments may carry the neocloud model to profitability if compute demand stays "off-the-charts". The author names three watch items: 2027 prepayments landing below the $17B floor, the $3.5B Citi bridge due October 2027 being refinanced into more expensive debt, and further delivery slips (the rest of New Jersey has already moved to 2Q27), which matter more when customers have paid upfront.

## Framework / Mental Model

**Funding-stack decomposition (author's method).** (1) Take the guided capex range. (2) Apply management's covered share (75–85%) to get the "funded" envelope. (3) Subtract the guided prepayment range to back out the implied asset-backed debt, and compare that against the size of the only precedent deal (multiple-of-precedent = execution risk). (4) The uncovered residual (15–25%) is tested against period-end cash net of remaining in-year capex, then against OCF net of prepaid revenue, costs and interest. (5) Whatever remains is assigned to converts or ATM, and dilution is sized as scenario rows (one-third / half / all of the gap, plus "keep the 2026 pace") at a fixed share price, with the price sensitivity shown separately. Convertible overhang is treated as a ceiling ranked by conversion price, not as a base case.

## Evidence

| 2027 funding stack | Low | High | Tag |
|---|---|---|---|
| Capex guidance | $40B | $45B | [1×: economiyaki, from Q3 letter/call] |
| Prepay + asset-backed (75–85%) | $30B | $38B | [1×: economiyaki] |
| of which customer prepayments | $17B | $20B | [1×: economiyaki, CFO quote] |
| of which asset-backed debt (implied) | ~$10B | ~$21B | [1×: economiyaki, author's arithmetic] |
| Residual, no named source (15–25%) | $6B | $11B | [1×: economiyaki] |
| Prepayments as % of capex | ~38% (17/45) | ~50% (20/40) | [est.] |
| Implied ABF as multiple of July $775M loan | ~13x | ~27x | [1×: economiyaki] |

| Funding datapoint | Value | Tag |
|---|---|---|
| Q3 new contract value with prepayment | >90% | [1×: economiyaki] |
| Prepay coverage of associated capex, Q3 deals | >100% (Q2: 50–60%) | [1×: economiyaki] |
| Deferred revenue | $1.6B (end-2025) → $9.4B (end-Sep 2026) | [1×: economiyaki] |
| First asset-backed loan | $775M, July 2026, SOFR + 2.50%, matures Oct 2030, subsidiary ring-fenced | [1×: economiyaki] |
| AI Cloud adj. EBITDA margin Q3 | 53.2% | [1×: economiyaki] |
| Cash, end-Sep 2026 | $7.4B | [1×: economiyaki] |
| FY26 capex / remaining for Q4 | ~$27B / ~$11.6B | [1×: economiyaki] |
| 2027 revenue guide | $12–13B | [1×: economiyaki] |
| Citi bridge loan | $3.5B, due Oct 2027 | [1×: economiyaki] |
| New Jersey remainder | slipped to 2Q27 | [1×: economiyaki] |

| Equity / convert issuance | Amount | Tag |
|---|---|---|
| Converts: Jun 2025 / Sep 2025 / Mar 2026 / Aug 2026 | $1B / $3.16B / $4.34B / $5.75B | [1×: economiyaki] |
| ATM sales, 9M 2026 (Q3) | $3.9B ($1.06B) | [1×: economiyaki] |
| Shares outstanding Mar 2025 → Sep 2026 | 235.8M → 292.9M (+24%) | [1×: economiyaki, Fiscal.ai chart] |
| Sources of ~57M new shares | Sep 2025 offering at $92.50 ~11–12M; Aug 2026 convert swap ($800M) ~16M; ATM ~17–18M; SBC/other ~12M | [1×: economiyaki] |
| Nvidia pre-funded warrants (not in share count) | $2B | [1×: economiyaki] |

| Potential dilution (base 292.9M, $115/share for ATM) | Trigger | New shares | Dilution | Tag |
|---|---|---|---|---|
| 2029 2% + 2031 3% notes ($0.2B) | > ~$51 | 3.9M | 1.3% | [1×: economiyaki] |
| 2030 1% + 2032 2.75% notes ($3.2B) | > ~$139 | 22.8M | 7.8% | [1×: economiyaki] |
| 2031 1.25% + 2033 2.625% notes ($4.3B) | > ~$180–183 | 23.8M | 8.1% | [1×: economiyaki] |
| 2030 0.5% + 2034 4.5% notes ($5.75B) | > ~$313–325 | 18.1M | 6.2% | [1×: economiyaki] |
| All convertibles (ceiling) | — | 68.6M | 23.4% | [1×: economiyaki] |
| ATM one-third of gap | $2.0–3.7B | 17.4–31.9M | 5.9–10.9% | [1×: economiyaki] |
| ATM half of gap | $3.0–5.5B | 26.1–47.8M | 8.9–16.3% | [1×: economiyaki] |
| ATM all of gap | $6–11B | 52.2–95.7M | 17.8–32.7% | [1×: economiyaki] |
| ATM at 2026 pace (~$1B/qtr) | $4B | 34.8M | 11.9% | [1×: economiyaki] |
| $4B ATM price sensitivity | $130 vs $100 | — | 10.5% vs 13.7% | [1×: economiyaki] |
| Share price reference | $113.90 (Fri 13 Nov close) | — | — | [1×: economiyaki] |

## Contradiction Check

[[Theses/NBIS - Nebius Group]] **Key Non-consensus Insight #5 (customer prepayment moves NBIS out of the sector's DDTL trap):** partly challenged. The insight holds at the deal level (>90% of Q3 contract value prepaid, deferred revenue $9.4B). But this source shows that at the 2027 programme level prepayments fund at most about half of capex, and the largest single "covered" component may be contract-and-GPU-secured debt, the same collateral structure the vault's DDTL bear angle attacks at [[Theses/CRWV - CoreWeave]]. The ring-fencing and investment-grade offtakers make it cleaner than CRWV's DDTLs, but it is not prepayment.

**Key Non-consensus Insight #2 ("cleaner balance sheet" is conditional on closing the gap without GPU-collateralized debt):** directly engaged, and it leans toward the condition failing. If management delivers the high end of the 75–85% with only $17B of prepayments, ~$21B of asset-backed debt would exceed prepayments, and that edges toward the CLOSE leg wording "primarily via GPU-collateralized debt". This needs a definition before /sync scores it (primarily = >50% of the external stack, or > prepayments?). The [[Research/2026-11-15 - NBIS - Stress Test]] already flagged the trigger set as obsolete after the print. This note supplies the numbers to re-spec it.

**LOW leg (>15% dilutive raise in a 6-month window):** not tripped. The author's realistic case ("one-third to half rows", 5.9–16.3% over 2027) only crosses 15% at the high end and over twelve months. But the 2026 run-rate alone (11.9%) and the price sensitivity mean a sub-$100 stock plus a front-loaded ATM could breach it. Thesis §Risks (dilution / funding) and the "prepay-by-necessity" read in the stress test (shelved September bond, debt channels reported closed in the [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]) are reinforced. The author's assumption that asset-backed lenders keep saying yes at ~SOFR + 250bp sits awkwardly with reports that the September bond was shelved.

**Supports:** the direction of funding quality improving since May, and the dedicated [[Research/2026-11-12 - NBIS - Nebius Signs 12bn Q3 Deals Prepayments Cover 100pct of Capex Microsoft Vineland Delay - news]] / [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]] facts. It overlaps with the $6–11B residual already in [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]]. What is new here: the split of the "covered" envelope into prepay vs implied ABF, the 13–27x precedent multiple, the Q4 cash-burn check ($7.4B cash vs ~$11.6B Q4 capex), the ranked convert overhang, and the ATM scenario grid. Delivery-risk overlap with [[Research/2026-11-16 - NVDA NBIS CRWV - Irrational Analysis Market Memo Guillotines and Gigawatts - deep-dive]] (New Jersey slip to 2Q27). Sector context: [[Sectors/Neoclouds & GPU-as-a-Service]]; the author generalises prepayment as "the new meta for neoclouds", see [[Research/2026-11-11 - NBIS CRWV - CoreWeave Turns to Customer Prepayments Shorter Contracts to Fund AI Growth - news]].

Bias note: the author is not a disclosed holder and is net constructive, but the numbers are single-source author arithmetic built on management guidance. The asset-backed line is explicitly "implied", not disclosed.

## Source Excerpts

> "To fund this ramp, I want to highlight that we expect that 75%-85% of our CapEx range will be funded by prepayments and asset-backed financing of our current investment-grade contracts. We expect that in 2027, customer prepayments will account for $17 billion-$20 billion. This number is not a ceiling." — Dado Alonso, CFO, Q3 2026 call (quoted by the author)

> "But 2027 numbers imply roughly 13-27x that first deal, so whether lenders will keep saying yes, at around the same rates, is the swing factor."

> "At the end of September, Nebius had $7.4B of cash on hand. With full-year capex raised to ~$27B, roughly $11.6B is left to spend in Q4. It is possible that most of this cash will be used before end of year."

> "More dilution is almost certain next year. The amount will depend on the negotiated terms and management's timing."

> "At around today's price ($115), just keeping the 2026 pace would add about 35M shares (12%) in 2027, and the lower the share price goes, the more shares each dollar costs: the same $4B would be 10.5% at $130 but 13.7% at $100."

> "In May, it was only between more debt and dilution. Now and in the future, up to half will be from customer prepayments, with only the rest coming from lenders and shareholders."

> "The Citi bridge. Nebius has a $3.5B Citi bridge loan due October 2027. Worth watching whether it gets rolled into more expensive debt rather than cheap asset-backed or convertible money."
