---
date: 2026-12-24
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-24 (section-targeted, active-book focus, incremental vs 22 Dec)

## Thesis Delta

The Holdings table in [[Live Portfolio]] is unchanged: `000660`, `NBIS`, `ANT` and the `BTCUSD` short at Full; `NET`, `PANW` and `MRVL` at Medium. Its marks are still the 8 Dec 09:06 refresh, 16 days old. No scan ran on 23 Dec because the iMac was offline.

Four things changed since the 22 Dec scan:

1. **NBIS has a state-ordered power deadline ahead of its Microsoft deadline.** All 58 temporary generators at Vineland must be off and removed by 16 April 2027. The last Microsoft tranches are due by the end of June.
2. **The BTC short had its first test on its own premise, and price moved against it.** Anthropic's review of Bitcoin's quantum upgrade found design flaws but judged the backup cryptography sound. Bitcoin rose 6.6% that day.
3. **ANT's lock-up count now reconciles.** The five fixed dates total about 1.63B shares, of which 1.009B remain. The larger releases are tied to results.
4. **MRVL's open question closed the wrong way.** The FTC issued a Second Request on 21 Dec, which fails the falsifier in the 22 Dec scan.

No conviction or status field was changed.

## Summary

| Rank | Holding (weight / conviction) | Tension | Impact | Next command |
|---:|---|---|---|---|
| 1 | **NBIS** (Full / medium) | Temporary power ends 75 days before the last Microsoft tranches are due | High | `$deepen NBIS` (Conviction Triggers) |
| 2 | **BTC short** (Full / medium, long-case file) | The premise is being tested with no cover rule, and the Strategy cost basis on file is wrong | High | `$deepen BTC-CRYPTO` |
| 3 | **000660** (Full / low) | Contracts are getting longer while spot server-module prices fall | High | `$stress-test 000660` |
| 4 | **ANT** (Full / medium, draft) | Up to ~8.1B shares become eligible across the fixed, FY2026-results and 180-day steps | High | `$deepen ANT` |
| 5 | **MRVL** (Medium / medium) | Holders vote on 9 Feb with the US review open and no end date | Medium | `$stress-test MRVL` |

## Ranked opportunities

### 1. NBIS: the generators must go before the last Microsoft tranche arrives

- **Topic**: Whether Bloom fuel cells can carry Vineland before the temporary power is removed.
- **Why now**: The [New Jersey governor's release](https://www.nj.gov/governor/news/2026/20261221b.shtml) of 21 Dec sets out a final consent order. DataOne must stop 16 of 58 generators by 1 January and stop and remove all 58 by 16 April. This confirms the dates reported in the 23 Dec News Brief from a primary source.
- **Vault connection**:
  - [[Theses/NBIS - Nebius Group]] Insight #1 says specified delays can let Microsoft terminate the affected service and recover its advance, net of damages already paid. The thesis also carries BNP's estimate that Vineland supports about 35% of year-end 2026 ARR.
  - [[Research/2026-12-15 - NBIS - Stress Test]] sets its kill trigger at a Microsoft tranche slipping past end-June 2027 with penalties. The 16 April date falls 75 days earlier, so it gives a leading test the thesis does not have.
  - [[Research/2026-12-24 - NBIS NVDA - Israel Signs 780 Million Six-Year AI Compute Deal with Nebius - news]] averages about $130M a year from November 2027. It does not offset a Vineland slip.
- **Counter-evidence**: The transition was already planned, and the November guidance reflects the second-quarter date. [Jain's project tracker](https://www.jain.com/analysis/projects/nebius-vineland/) cites Nebius as expecting about 150MW on Bloom by year-end and the full 300MW by end-June. Penalties are small: at most $580K a day for 58 generators after 16 April [derived]. The order still requires removal.
- **Unknowns**: How much load the 16 generators carry, and how much Bloom capacity is running today. Neither is disclosed.
- **Model trigger**: `[G-9]` loss asymmetry, `Industry #10` anchor-customer concentration.
- **Falsifier**: Nebius or Bloom confirms at least 300MW of commissioned fuel-cell capacity at Vineland before 16 April.
- **Priced-in check**: `partially priced`. Cantor's downgrade cites Vineland delays, but the gap between the two deadlines is not discussed in the sources read.
- **Expected impact**: High.
- **Suggested approach**: `$deepen NBIS` on Conviction Triggers. Propose dated rules: 150MW on Bloom by the Q4 print, full replacement by 16 April, final acceptance by 30 June.

### 2. BTC short: the premise is being tested and there is still no exit rule

- **Topic**: What evidence should shrink or close a Full short built on cryptographic weakness.
- **Why now**: Anthropic published 222 cryptography notes on 22 Dec, including a 17-chapter review of Bitcoin's draft quantum upgrade. [CoinDesk](https://www.coindesk.com/tech/2026/12/23/anthropic-s-claude-flags-gaps-in-bitcoin-s-plan-to-guard-against-quantum-computers) reports two flaws: wallets could skip the protection, and worst-case block checks could take 33 seconds instead of three. It also reports that the backup cryptography was judged mathematically sound. No source establishes that the notes caused the rally.
- **Vault connection**:
  - [[Portfolio Snapshot/05-12-2026]] gives the entry rationale as encryption weakness. [[Research/2026-12-15 - BTC-CRYPTO - Stress Test]] warned that orderly migration would weaken the short, with draft proposals due by end-January.
  - [[Research/2026-12-10 - BTC ANT - No Quantum Computer Needed Anthropic Puts Price-Tag on AI-Found Encryption Attack - news]] is the opposing evidence. Both notes trace to Anthropic, so a Full long's research output is now a catalyst for a Full short.
  - Bitcoin traded near $47,758 on 24 Dec, 7.8% above the $44,315 snapshot mark of 5 Dec [derived]. That mark is not a disclosed entry price.
- **Correction needed**: The thesis Risks table gives Strategy's average cost as $46.4K, and earlier surface scans repeated it. [Strategy's 21 Dec filing](https://btcormstr.com/filings/2026-12-21), as relayed, puts it at $75,340 across 855,000 BTC. Bitcoin is therefore about 37% below that basis, and "price near Strategy's cost" is not a usable signal.
- **Counter-evidence**: The flaws are real design problems, and Bitcoin governance is slow. Against that, Strategy raised $629.5M of equity last week, spent $328.3M buying back preferred stock and added $232.9M to cash. That weakens the forced-seller path.
- **Model trigger**: `[G-13]` expectations, `[G-9]` loss asymmetry.
- **Falsifier**: A demonstrated break of a live Bitcoin signature, or the draft upgrade stalling past end-January without agreed proposals. Either would support the short and remove the case for a cover rule tied to migration progress.
- **Priced-in check**: `partially priced`. Quantum risk is widely covered; the effect of an orderly upgrade on this short is not written down in the vault.
- **Expected impact**: High.
- **Suggested approach**: `$deepen BTC-CRYPTO` to add a short-specific section, correct the Strategy row and propose cover rules around the January drafts and the ~$51.8K realised price.

### 3. 000660: longer contracts and weaker marginal buying can both be true

- **Topic**: Whether server DRAM pricing holds if customers honour contracts but stop buying extra modules.
- **Why now**: Three notes filed today point in different directions, and the thesis already explains how they fit together.
- **Vault connection**:
  - [[Research/2026-12-24 - 000660 MU - Samsung and SK Hynix Extend Memory Supply Deals to Seven Years - news]] reports longer terms, with no floors, minimum volumes or forfeiture terms.
  - [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]] relays an unconfirmed Edgewater check that one US cloud provider stopped December DRAM and SSD purchases over price, months into a 4–5 year agreement.
  - [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]] records 32GB DDR5 server modules down 38% in the spot market.
  - [[Theses/000660 - SK Hynix]] Insight #1 says a customer can remove the marginal bid without breaching a contract. Contract length does not test that; extra module purchases do. The thesis needs about ₩73.3T of annual free cash flow from 2029.
- **Dated policy risk**: US tool licences for the China fabs expire on 31 Dec, and no 2027 renewal was found. S.6088 was presented on 21 Dec. [Traverse Intel](https://traverseintel.com/analysis/s-6088-pocket-veto-119th-congress-export-controls-bill) calculates that it most likely becomes law if the president has not acted by 1 January US time. Chinese units earned ₩1.1T of first-half operating profit against ₩92.0T at the parent, so the larger exposure is asset life and NAND supply, not near-term profit.
- **Counter-evidence**: The same Edgewater checks say US hyperscalers have not cut 2027 demand. Spot is a small, volatile market. The shares closed at ₩1,178,000 on 24 Dec, up 0.08%.
- **Model trigger**: `Industry #9` (spot leads contract by one to two quarters), `Industry #3` inventory cycle.
- **Falsifier**: Q1 2027 server DRAM contract prices rise and SK hynix reports module volumes above contracted minimums at its January results.
- **Priced-in check**: `partially priced`. A 2028 downturn is widely modelled; an earlier fade in uncontracted buying is less so.
- **Expected impact**: High.
- **Suggested approach**: `$stress-test 000660` with contracts fully honoured and extra module purchases cut by 25%, 50% and 100%.

### 4. ANT: the largest unlocks follow results, not the January dates

- **Topic**: How to size a Full position through a supply calendar that peaks between results and May.
- **Why now**: [Perpys](https://perpys.com/ipo/anthropic/lock-up/) tabulates all 23 releases from the final prospectus. The fixed dates are 315M, 303M, 303M, 353M and 353M, or about 1.63B. This resolves the gap flagged on 22 Dec: the earlier 1.31B left out the 315M that was free on day one.
- **Vault connection**:
  - [[Theses/ANT - Anthropic]] lists up to ~1.6B by 2 Feb and only names "an earnings-linked lock-up trigger" by end-March. That step is up to 1.7B shares, followed by five of up to 480M each. Up to 3.0B more come after Q1 results or on 17 May, whichever is first.
  - With the 1.009B still due on fixed dates, that totals up to about 8.1B shares, roughly seven times the ~1.13B float on file [derived]. The last FY2026-linked step could fall after 17 May.
  - [[Research/2026-12-21 - ANT - Anthropic Lockup Calendar Every Unlock Date to Nov 2027 - Deep-Dive]] identifies the results release as the largest near-term step but gives it in percentages.
- **Counter-evidence**: Eligible does not mean sold. ANT closed at $152.91 on 23 Dec, up 10.9%, after Opus 5.6 shipped. [[Research/2026-12-24 - ANT - Anthropic Ships Claude Opus 5.6 and Sonnet 5.6 amid Pretraining Block Backlash - news]] notes that its benchmark leads are company-reported.
- **Model trigger**: `[G-10]` base rate on post-IPO supply, `[G-13]` expectations.
- **Falsifier**: ANT holds above $155.07 through the first FY2026-results release with no rise in insider or venture-holder selling.
- **Priced-in check**: `partially priced`. The schedule is public; coverage is concentrated on 5 January.
- **Expected impact**: High.
- **Suggested approach**: `$deepen ANT` to enter the full schedule from the 424B4 and propose a supply rule for review. The table was read from a secondary source, not the filing.

### 5. MRVL: the vote comes before the antitrust answer

- **Topic**: What Marvell holders own between the 9 February vote and an open-ended review.
- **Why now**: [TECHi](https://www.techi.com/marvell-lumentum-ftc-second-request-merger-vote-deal-gap/), citing the proxy, says the FTC sent the Second Request on 21 Dec. A second 30-day period starts only after both companies comply.
- **Vault connection**:
  - [[Research/2026-12-24 - MRVL LITE - Marvell Lumentum 424B3 Prospectus Sets February 9 Votes - deep-dive]] fixes the vote and the ratio of 4.5 shares. At Marvell's $164.58 close, the roughly 456M new shares are worth about $75B [derived].
  - [[Research/2026-12-21 - MRVL Marvell - Lumentum Deal FTC Second Request and 3.2 Billion Break Fee - News]] records the $3.2B fee Marvell owes if regulators stop the deal, about 4.3% of that value [derived].
  - Lumentum trades 13.0% below the offer. That is narrower than the 15.4% median since signing, so the market has not sharply repriced the risk.
- **Rival-bid check**: Today's headline about a proposal to Lumentum from an optical company is history, not a live bid. [GuruFocus](https://www.gurufocus.com/news/9268195/lite-rejects-party-a-merger-proposal-over-standalone-outlook) says it arrived in March 2025 and was rejected that summer. This was not checked against the filing.
- **Model trigger**: `[G-8]` capital allocation, `[G-9]` loss asymmetry.
- **Falsifier**: Both companies certify compliance before the vote and the FTC period ends without a challenge.
- **Priced-in check**: `partially priced`. The 13.0% gap is public; the standalone value of Marvell if the deal fails is not modelled in the thesis.
- **Expected impact**: Medium.
- **Suggested approach**: `$stress-test MRVL` on closing, delay to August 2028 and a blocked deal with the fee paid.

## Carried forward

- **NET (Medium)**: no new evidence on the $8.6B deal's margin or counterparty. The thesis still has no `## Conviction Triggers` section: `$deepen NET`. The Trade Report lists a CFO sale of $4.5M, 11% of the holding.
- **PANW (Medium)**: Terra Security is the third acquisition announced since 18 Nov, with price undisclosed by the company. The thesis also has no `## Conviction Triggers` section: `$deepen PANW`. The Trade Report lists director Aparna Bawa selling $685K, 34% of her holding.
- **Nvidia-titled Rubin systems**: Huang's wording, "wherever there are questions", still does not say whether Nebius is covered.

## Cross-holding exposure

`NBIS`, `ANT`, `MRVL` and `000660` still share one AI-infrastructure funding factor. A second link is now visible: `ANT` publishes research that can move the `BTCUSD` short in either direction. Three of the five ideas above point bearish on Full longs, which is a reason to look harder for the opposite case. The best evidence for it is ANT's 10.9% rebound and hyperscalers keeping 2027 memory demand intact.

## Catalyst skim (read-only)

| Date | Holding | Event |
|---|---|---|
| 31 Dec 2026 | 000660 | China-fab tool licences expire; 16-Hi Kinex qualification window closes |
| 1 Jan 2027 | NBIS | 16 of 58 Vineland generators must stop |
| 1 Jan 2027 (US) | 000660 / book | Last day for presidential action on S.6088 |
| 5 Jan, 19 Jan, 2 Feb 2027 | ANT | Up to 303M, 353M and 353M shares released |
| End-Jan 2027 | BTC short | Draft Bitcoin post-quantum proposals due |
| 27–28 Jan 2027 | Book / 000660 | FOMC, then SK hynix results |
| 9 Feb 2027 | MRVL | Marvell and Lumentum votes |
| 16 Apr 2027 | NBIS | All Vineland generators off and removed |

## Trigger utilisation

`[G-9]` fired on three ideas and `[G-13]` on two. `[G-8]`, `[G-10]`, `Industry #3`, `#9` and `#10` each fired once. `[G-7]` and both lenses did not fire. `[G-9]` firing three times suggests this scan leans towards downside cases.

## Scope and hygiene

- Reads covered selected sections of the live theses, today's ten triage notes and the P Equity chatter note, the 24 Dec Trade Report, holding-specific items in the 23 and 24 Dec News Briefs, the 15 Dec BTC and NBIS stress tests and the 22 Dec scan. NET and PANW were checked for new evidence only. Other theses, sector notes and macro notes were not re-extracted.
- Outside checks covered the Vineland order, ANT releases and close, the Bitcoin review, Strategy's filing, S.6088, the SK hynix close and the MRVL review.
- Registry drift: no proposal. Story logs were not re-scored in this run.
- The Quartr coverage census was skipped.
- `_followups.md` holds 124 open entries, over its 50-entry soft cap. Entries for the five ranked names were updated in place.

> **Graph update deferred**: run `$graph last` to register this note.
