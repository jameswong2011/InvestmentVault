---
date: 2026-12-22
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-22 (section-targeted, active-book focus, incremental vs 21 Dec)

## Thesis Delta

The Holdings table in [[Live Portfolio]] is unchanged: `000660`, `NBIS`, `ANT` and the `BTCUSD` short at Full; `NET`, `PANW` and `MRVL` at Medium. Its marks are still the 8 Dec 09:06 FMP refresh, 14 days old.

Three things changed since the 21 Dec scan:

1. **The SK hynix contract premise is under direct challenge, and the vault still records the opposite.** The Information reported on 17 Dec that Alibaba and Tencent want smaller multiyear commitments with SK hynix, and ByteDance with Samsung; some also want lower prices. The `000660` Risks table still carries KeyBanc's report of the same buyers seeking supply to 2035. The shares closed at ₩1,182,000 on 22 Dec, down 5.21%.
2. **NBIS now has reported numbers on both sides of its return equation.** Blackwell spot fell 7.4% in December, while Nvidia's proposed Rubin split takes roughly the first $5 of each GPU-hour.
3. **ANT's index-flow reversal started on day one.** It closed at $148.50 on 21 Dec, down 4.24%, after a $136.66 low.

No conviction or status field was changed.

## Summary

| Rank | Holding (weight / conviction) | Tension | Impact | Next command |
|---:|---|---|---|---|
| 1 | **000660** (Full / low) | Two reported customers want out of volumes the thesis treats as reserved | High | `$ingest` the renegotiation report → `$stress-test 000660` |
| 2 | **NBIS** (Full / medium) | Nvidia's title model could ease the funding gap by taking 50–70% of a $10 GPU-hour | High | `$stress-test NBIS` |
| 3 | **ANT** (Full / medium, draft) | Up to 1.009B shares unlock by 2 Feb, the month Nscale's financing deadline falls | High | `$deepen ANT` |
| 4 | **NET** (Medium / medium) | About 92% of the $8.6B deal is single-customer hardware, against Insight #2; no Conviction Triggers | Medium–High | `$deepen NET` |
| 5 | **MRVL** (Medium / medium) | HSR waiting period was due to expire 21 Dec; no outcome found | Medium | `$stress-test MRVL` |

## Ranked opportunities

### 1. 000660: customers are asking to shrink the contracts

- **Topic**: Whether SK hynix's long-term agreements hold when a large buyer wants less.
- **Why now**: The request is reported, not agreed. No size, price or revised contract is public, and neither side has commented. [Cloud News](https://cloudnews.tech/alibaba-bytedance-tencent-cut-memory-contracts-samsung-sk-hynix/) and [Tech Times](https://www.techtimes.com/articles/332816/20261221/memory-chip-contracts-under-strain-alibaba-bytedance-tencent-reportedly-seek-cuts.htm) relay The Information, which cites four people in the talks. The original was not read. The 22 Dec Trade Report also marks this as undermining Insight #1.
- **Vault connection**:
  - [[Theses/000660 - SK Hynix]] Insight #1 says a customer can cut purchases without cutting its commitment. This report goes further: the commitment itself is being reopened.
  - The thesis's forward test says a major cloud buyer reopening a binding minimum below the floor, without material compensation, requires revaluing the ordinary DRAM business. A request does not meet that test. An uncompensated concession would.
  - [[Research/2026-12-14 - 000660 - Alibaba Tencent ByteDance Pursuing SK Hynix Memory Deals Into 2035 per KeyBanc - news]] records the opposite direction from the same buyers. China is about 24.6% of revenue in the thesis.
  - [[Research/2026-12-22 - 000660 MU - Samsung to Overtake SK Hynix with 40 Percent HBM Shipment Share - news]] has Samsung at 40% of 2027 HBM shipments against SK hynix at 37%, so HBM is a weaker offset. SK hynix still led Q3 HBM revenue, 44% to 35%.
  - The cushion is thin: the thesis needs about ₩73T of annual free cash flow at ₩1,165,000, against ₩78T in the central case. It says a 6% cut to normalised server DRAM pricing exceeds that gap.
- **Counter-evidence**: TrendForce says North American clouds absorbed much of the freed supply, and its 27 Nov base case had conventional DRAM contracts rising 3–8% in Q1 2027. SK hynix says its agreements use purchase commitments and deposits.
- **Model trigger**: `Industry #3` (inventory-as-commodity cycle), `[G-9]` loss asymmetry.
- **Falsifier**: Alibaba and Tencent take scheduled volumes through 1H27 at or above the agreed floor, or SK hynix discloses compensation for any reduction.
- **Priced-in check**: `partially priced`. The Trade Report shows −15.6% vs SMH over one week, against −10.2% for Micron, and calls the cause unclear.
- **Expected impact**: High.
- **Suggested approach**: `$ingest` the primary report and correct the 2035 row, then `$stress-test 000660` on a China volume cut with and without North American absorption.

### 2. NBIS: the funding fix could take most of the revenue

- **Topic**: NBIS economics if Nvidia keeps title to its Vera Rubin systems.
- **Why now**: Three notes filed today bear on the same question.
  - [[Research/2026-12-22 - NBIS NVDA CRWV - Nvidia Wants First 5 Dollars an Hour From Each Vera Rubin Chip Rental - news]]: Nvidia takes roughly the first $5, the provider the next $3, and they split the rest on undisclosed terms.
  - [[Research/2026-12-22 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Fall in December and Blackwell Payback Cushion - news]]: B300 is 2% above its 12-month payback rate, down from 26% in October; B200 is 10% below.
  - [[Research/2026-12-22 - ANT AVGO MRVL NBIS - OpenAI Lenders Demand Shorter Repayment Periods and Stricter Terms - news]]: some lenders want three-year terms instead of five.
- **Vault connection**: [[Theses/NBIS - Nebius Group]] uses $10 per Rubin hour. Under the proposal the provider keeps $3–5 of that, depending on the split [derived]. Half a gigawatt that adds $11.2B a year in the thesis would leave about $3.4–5.6B [derived], before operating costs. In exchange, much of the roughly $183K per GPU of capex could move to Nvidia. The thesis also puts value destruction on owned Rubin below about $8.22 an hour, close to the proposal's $8 step.
- **Scope limit**: Nebius is not named, "regional cloud provider" is undefined, and terms are still being negotiated. Blackwell spot rates do not reprice contracted or prepaid capacity.
- **Model trigger**: `[G-7]` incremental returns, `Lens - Value Layer Monopoly` (Nvidia capturing the rental layer).
- **Falsifier**: Nebius confirms it can buy Rubin outright, or discloses a contract at or above $10 an hour with no Nvidia revenue share.
- **Priced-in check**: `partially priced`. Spot weakness is public; the trade between lower capex and lower retained revenue is not modelled in the thesis.
- **Expected impact**: High.
- **Suggested approach**: `$stress-test NBIS` with owned and Nvidia-titled cases at $8, $10 and $12, including the effect on the $40–45B 2027 capex plan.

### 3. ANT: supply and capacity deadlines meet in February

- **Topic**: How to handle a Full position through the unlock calendar without a supply trigger.
- **Why now**: [Value Add VC](https://valueaddvc.com/pulse/anthropic-nasdaq-100-debut-drop-148-50-close-below-2-trillion-2026), citing StockAnalysis prices, reports the $148.50 close and 230.1M shares traded. That weakens the main falsifier in [[Research/2026-12-21 - Insight Surface Scan]], which needed ANT to hold above $155.07 through 5 Jan.
- **Vault connection**:
  - The 22 Dec News Brief cites up to 1.009B shares unlocking across three dates through 2 Feb. That equals about 89% of the ~1.13B-share public float recorded in [[Theses/ANT - Anthropic]] [derived].
  - Adding the 303M released on 15 Dec gives about 1.31B, against up to ~1.6B in the thesis. The gap needs reconciling to the 424B4.
  - [[Research/2026-12-22 - ANT NBIS - Nscale Monarch Steel Frame Collapse Before Work Halt - news]] adds a structural investigation to Nscale's February financing deadline. Anthropic can exit if deadlines are missed, so the exposure is capacity timing more than cash.
  - [[Research/2026-12-22 - ANT AMD - OpenAI Wants Partners for GPT-Ada - news]] reports GPT-Ada at 37.1 against 15.6 for Claude Fable 5.2 on a chip-design test. This is largely OpenAI's own evaluation.
- **Model trigger**: `[G-10]` base rate on post-IPO supply, `[G-13]` expectations.
- **Falsifier**: ANT closes above $155.07 after the 5 Jan release and holds it through 2 Feb.
- **Priced-in check**: `partially priced`. Unlock dates are public and widely reported; the overlap with Nscale's deadline is less discussed.
- **Expected impact**: High.
- **Suggested approach**: `$deepen ANT` to reconcile the share count and propose a supply trigger for review.

### 4. NET: the largest deal contradicts the capital-light case

- **Topic**: Whether the $8.6B contract earns software-like or rental-like returns.
- **Why now**: [[Research/2026-12-22 - NET ANT - Cloudflare Overcomes Historic Resistance to Bad Hardware Deals with AI Labs - deep-dive]] shows $7.9B of the contract is dedicated infrastructure on hardware Cloudflare owns. Today's sync flagged a conflict with Insight #2.
- **Vault connection**: [[Research/2026-12-21 - NET Cloudflare - 8.6 Billion AI Deal and Raised 2026 Outlook - News]] gives about $2.3B of capex over four quarters. Against roughly $1.13B a year of infrastructure revenue, that is about two years of gross revenue before any operating cost [derived]. [[Theses/NET - Cloudflare]] has no `## Conviction Triggers` section, so margin dilution has no written consequence.
- **Counter-evidence**: Management says the customer accepted attractive terms because it valued Workers, and the $750M+ software pool opens a new on-premises route.
- **Model trigger**: `[G-8]` capital allocation, `[G-7]` incremental returns.
- **Falsifier**: Cloudflare discloses contract gross margin at or above 70%, or customer prepayment covering most of the capex.
- **Priced-in check**: `partially priced`. The deal is public; the margin on the hardware portion is undisclosed.
- **Expected impact**: Medium–High.
- **Suggested approach**: `$deepen NET` to resolve Insight #2 and propose margin, capex and concentration triggers. The counterparty is still unnamed; press speculation points to OpenAI.

### 5. MRVL: the antitrust date passed without a confirmed outcome

- **Topic**: Downside if the Lumentum deal is delayed or blocked.
- **Why now**: Both companies expected a Second Request before the waiting period expired on 21 Dec. A search on 22 Dec found no report that it was issued or that the period lapsed.
- **Vault connection**: [[Research/2026-12-21 - MRVL Marvell - Lumentum Deal FTC Second Request and 3.2 Billion Break Fee - News]] records the $3.2B fee payable by Marvell. [[Research/2026-12-22 - ANT AVGO MRVL NBIS - OpenAI Lenders Demand Shorter Repayment Periods and Stricter Terms - news]] shows Broadcom reportedly financing most of OpenAI's Jalapeño deployment, a form of customer support that bears on [[Theses/MRVL - Marvell Technology]] Outstanding Question #10.
- **Model trigger**: `[G-9]` loss asymmetry, `[G-8]` capital allocation.
- **Falsifier**: The period expired with no Second Request, and China clears the deal on schedule.
- **Priced-in check**: `partially priced`. The expected request was disclosed on 17 Dec; the Trade Report still shows +14.6% since 5 Dec.
- **Expected impact**: Medium.
- **Suggested approach**: `$stress-test MRVL` on the blocked-deal case once the filing outcome is known.

## Carried forward

- **BTC short (Full)** still has no `## Conviction Triggers` section or cover rule. No new vault evidence today: `$deepen BTC-CRYPTO`.
- **PANW (Medium)** also has no `## Conviction Triggers` section. The News Brief carries headline-only items on a Clutch Security acquisition and a proposed Applied Compute deal; neither was verified.

## Cross-holding exposure

`NBIS`, `ANT`, `MRVL` and `000660` share one AI-infrastructure funding factor. Today's evidence moved the same way in three places: shorter lender terms, lower GPU rents and buyers seeking smaller memory commitments. Agreement across sources is a reason to look for the opposite case. The best one is supply: if North American buyers keep absorbing freed DRAM and prepaying for compute, these are changes in who pays, not in total demand.

## Catalyst skim (read-only)

| Date | Holding | Event |
|---|---|---|
| 31 Dec 2026 | 000660 | 16-Hi Kinex qualification window closes; annual US approvals for China-fab equipment expire at month-end |
| 2 Jan 2027 | NET | Belgium 1.1.1.1 resolver withdrawal |
| 5 Jan, 19 Jan, 2 Feb 2027 | ANT | Reported lock-up steps; sizes not reconciled to the 424B4 |
| 27–28 Jan 2027 | Book / 000660 | FOMC, then SK hynix results |
| February 2027 | ANT | Nscale Monarch financing deadline |

## Trigger utilisation

`[G-9]`, `[G-8]` and `[G-7]` each fired on two ideas. `[G-10]`, `[G-13]`, `Industry #3` and `Lens - Value Layer Monopoly` each fired once. `[G-12]` and `Lens - Automation & AI Readiness` did not fire, so customer-cohort economics at NET and PANW remain a blind spot.

## Scope and hygiene

- Reads covered the seven live theses, all ten 22 Dec Research notes, the 22 Dec Trade Report, targeted News Brief items and the 21 Dec scan. The other theses, sector notes and macro notes were not re-extracted.
- Outside checks were limited to the memory renegotiation, the ANT and SK hynix closes, and the MRVL filing outcome.
- Registry drift: no new proposal. Story logs exist for 21 and 22 Dec only since 15 Dec, below the three-day threshold. The 21 Dec proposals carry.
- Quartr was not available, so the coverage census was skipped.
- The register is over its 50-entry soft cap. Existing entries for the five ranked names were updated in place.

> **Graph update deferred**: run `$graph last` to register this note.
