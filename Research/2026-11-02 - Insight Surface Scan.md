---
date: 2026-11-02
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-11-02 (section-targeted, unscoped, active-book focus, incremental vs 28 Oct)

## Thesis Delta

Thirty research notes were filed after [[Research/2026-10-28 - Insight Surface Scan]] (Advantest, Teradyne, KLA, Microsoft, Alphabet, Intel, SanDisk and Kioxia prints, plus the neocloud financing cluster and the Marvell–Lumentum rumour), and the syncs propagated all of them with zero conviction or status changes. Read together they move the book's risk from the supply side, where the 28 Oct scan left it (suppliers converting scarcity into contracted price), to the buyer side, where the first measurable cracks are cash-flow lines rather than price lines: Microsoft's commercial bookings fell 12% y/y with RPO flat at $677B while it blamed late third-party GPU capacity for a capex shortfall, SanDisk's NBM prepayment inflow fell about 76% QoQ while its gross margin held at 85%, and Intel now plans industry PC units −12% in 2026 and −10% in 2027 because of memory cost. The market has already started trading this as one factor: seven memory and WFE lines in the [[Live Portfolio]] Holdings table fell 5.5–9.3% over the week (000660 −8.7%, SNDK −8.0%, 285A −9.3%, DRAM −7.4%, LRCX −8.2%, AMAT −6.1%, KLAC −5.5%), while 6857, the one semicap line whose upside last quarter came from SoC rather than memory test, rose 7.7%. The vault still files WFE as the hedge on the memory sleeve, and none of the four memory lines carries a trigger on buyer prepayment or deposit flow, which is the variable that moved first. No conviction or status changes.

## Summary

**ACTIONABLE: yes.** One NEW opportunity (#2, buyer prepayment flow as the memory turn's leading indicator) and three UPDATED with new cross-note links (#1 NBIS delivery-as-constraint, #3 WFE as memory beta, #4 NVDA merchant ASICs against Nvidia-as-underwriter). The execution backlog still binds: `$stress-test 000660` has now been recommended on ten straight scans without being run, `$stress-test NBIS` (10-27) has eleven days to the print, and no held name has had a stress test since 15 Oct. PLTR, the other Full-weight line, reports tomorrow morning (3 Nov 09:00 AEDT) with its `$stress-test PLTR` follow-up from 20 Oct still open.

| # | Opportunity | Book names | Status | Impact | Next skill | Deadline (Sydney) |
|---|---|---|---|---|---|---|
| 1 | NBIS: neocloud delivery is now a binding constraint on hyperscaler capex, and the anchor buyer that is waiting on deliveries has just said concentrated rental is 'not a business' and that it sells capacity only 'as long as the pricing is right'. A delivery slip at Nebius becomes counterparty leverage, not just timing | NBIS (+NVDA, SPCX) | UPDATED (10-27 #2) | High | `$stress-test NBIS` (delivery-slip branch: active MW vs 600MW, Microsoft contract renegotiation, backstop-less financing at ~9% vs ~6%) | Before NBIS Q3, 13 Nov 00:00 AEDT (FMP 10 Nov) |
| 2 | Memory sleeve: buyer prepayment and deposit flow is turning before price. SanDisk NBM prepay inflow ~−76% QoQ and DSO up while GM holds; SK hynix's LTA deposits are undisclosed in size; nothing in the four memory theses watches this line | 000660, SNDK, 285A, DRAM | NEW | Medium-High | `$stress-test SNDK` (prepay/deposit branch, then read across to 000660), then `$deepen SNDK` Conviction Triggers | Before NVDA 18 Nov; SNDK Q2 FY27 late Jan |
| 3 | WFE sleeve is memory beta, not a memory hedge: KLA guides memory to ~60% of its 2027 business, DRAM now needs logic-class process control, and the tape moved LRCX/AMAT/KLAC with the memory names. Only 6857 diverged | LRCX, AMAT, KLAC (+000660, 6857) | UPDATED (10-22 portfolio) | Medium | `$brief AMAT` before its Q4 FY26 print (memory share of FY27 orders, China DRAM, ICAPS) | AMAT 13 Nov 08:30 AEDT |
| 4 | NVDA: the two largest captive accelerators go merchant in 2027 (Trainium outside AWS from late 2027; TPU systems to ~100 customers funded through inventory, not capex) at the same time as Nvidia moves its own support down the capital stack into construction and power risk (Nscale RVG). Third-party demand is where both compete, one on price and one on credit | NVDA (+MRVL, 000660, NBIS) | UPDATED (10-28 #3) | Medium | `$deepen NVDA` Conviction Triggers (credit-support exposure vs DC revenue; non-Nvidia share at third-party buyers) | NVDA Q3 FY27, 18 Nov 09:00 AEDT |

## Opportunities (ranked)

### 1. NBIS: delivery is the constraint, and the anchor buyer has the leverage (UPDATED from 10-27 #2)

- **Topic:** Whether Nebius is one of the late third-party providers, and what a delivery slip does to a Microsoft contract whose counterparty now publicly prices concentrated rental as a non-business.
- **Why now:** [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]]: capex including finance leases $45.2B vs $50.67B expected, with Hood attributing the gap to delayed GPU-as-a-service deliveries; commercial bookings −12% y/y; commercial RPO $677B vs $678B in June. [[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]]: both CFOs blame late third-party capacity; Microsoft's FY capex $175B → $170B; Microsoft's named external providers include CoreWeave, IREN and Nebius, so attribution is open. Nebius reports 13 Nov 00:00 AEDT per Quartr (FMP 10 Nov).
- **Vault connection:**
  1. Microsoft earnings note + Tekedia note: Microsoft is converting backlog faster than it refills it, and the capacity it is waiting for sits at the neoclouds. The [[Theses/NBIS - Nebius Group]] LOW leg (active power >20% below guide) and HIGH leg (≥600MW) are the same binary seen from the buyer's side.
  2. [[Research/2026-10-31 - NBIS CRWV ORCL NVDA - Satya Nadella Bashes Neoclouds Renting AI Capacity Not a Business - news]]: Nadella calls 'like 4 customers who buy a lot of capacity' 'not a business' and says Microsoft sells big blocks only 'as long as the pricing is right'. Combined with flat RPO, the buyer has both the motive and, after a late delivery, the contractual cause to reprice. The 10-20 open question (Microsoft walked Nscale Loughton on a grid date) is the precedent.
  3. [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]] + [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]]: lenders price campuses at ~6% with Microsoft or Meta as tenant and ~9% without, and the financing regime is splitting into vendor-backstopped and not; the NBIS Log (2 Nov) records that Nebius has disclosed no vendor backstop. A delivery slip that weakens the Microsoft tenancy pushes Nebius's next dollar from the 6% column towards the 9% column, on top of the Oct 2027 Citi bridge maturity.
- **Model trigger:** Industry #1 (bottleneck migrates to energised, financed capacity) + [G-3] reflexivity (funding cost → delivery → revenue → funding cost) + [G-10] base rate (Neoclouds heuristic #1, Lucent/Nortel capex-proxy dependence) + Lens - Value Layer Monopoly §2 (layer-renter: the renter carries refinancing risk, the software owner keeps the customer). Three lenses agree, which is the cue to disconfirm: demand is not the question (Alphabet is renting third-party 'bridging' compute and Azure guides 49–50%), so the bear case must rest on delivery and terms only.
- **Falsifier:** the Q3 print shows active power on the guided path to ≥600MW and management confirms no delivery-related amendment to the Microsoft contract; or Microsoft names providers other than Nebius as late.
- **Priced-in check:** Partially priced. NBIS −9.0% 1W and −3.1% 1M (Live Portfolio) after the sector sell-off; [[Sectors/Neoclouds & GPU-as-a-Service]] consensus still treats contracted revenue as 'validated by hyperscaler counterparties'. **Non-consensus:** the validation runs the other way now; the counterparty is the one waiting on Nebius and is signalling it will reprice concentrated capacity.
- **Expected impact:** High (Full weight; the print is the pre-registered binary).
- **Suggested approach:** `$stress-test NBIS` with three branches: (a) active MW at Q3 vs 600MW and the December Béthune 60MW phase; (b) Microsoft contract terms on late delivery (termination, price step-down, MW deferral); (c) next-dollar cost if the tenancy weakens (6% vs 9% column, Citi bridge take-out). Run it before 13 Nov.

### 2. Memory sleeve: buyer prepayment flow turns before price (NEW)

- **Topic:** Track buyer prepayment and deposit inflows as the contract-market equivalent of spot price, and write it into the memory theses as a trigger.
- **Why now:** [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]: NBM prepayment impact −$465M in Q1 vs −$1,938M in Q4 (inflow down ~76% QoQ), DSO ~48 → ~54 days [est.], Q2 GM guide flat at 84.5–85.5%, Consumer −29% QoQ; the stock fell 13.5% on a beat.
- **Vault connection:**
  1. SanDisk note: prepayments fell while about half of FY27 bits and about two-thirds of FY28 bits are already under NBM agreements. The price line has not moved; the cash line has.
  2. [[Research/2026-10-28 - 000660 285A DRAM SNDK - SK hynix 3Q26 Business Results Record 104.6T Won Revenue 80pct Margin LTAs Over Half of 2027-28 Capacity - earnings]] + [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]: SK hynix LTAs carry deposits and float within market-linked bands, more than 50% of 2027–28 capacity is signed, and the rest of 'sold out' is demand under discussion. Deposit size is undisclosed, which was the 28 Oct falsifier; the SanDisk print shows what the same metric does first.
  3. [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]: Kioxia's LTA price terms 'cannot be judged' while coverage is nearly all of 2027; [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]: PC units −12% / −10%; Microsoft builds 'higher memory and storage costs' into H2 capex. Buyers are absorbing price and cutting volume at the margin, which is the setup in which they stop pre-funding supply.
- **Model trigger:** Industry #9 (inventory and terms propagate with lag: the leading tell tightens or loosens first, contract follows 1–2 quarters later) + Industry #7 (units down, price up: shortage quadrant, but at the consumer margin units are now falling) + Industry L1 applied adversarially (contracts make DRAM less cyclical only if buyers keep funding them) + [G-10]. **Disconfirm:** prepay may be falling because coverage is complete, not because buyers are less anxious; FY27 is already half contracted, so lower new prepay is the expected run-off. The test separates the two: run-off shows falling prepay with stable renewal pricing; a turn shows falling prepay with renewals priced lower.
- **Falsifier:** SanDisk Q2 FY27 NBM prepay inflow recovers towards the Q4 FY26 level, or SK hynix discloses rising LTA deposit balances at Q4 (28 Jan 2027).
- **Priced-in check:** Partially priced. The tape sells the second derivative ([[Sectors/NAND Memory & Storage]] heuristic 'share prices reflect peak-cycle earnings'; SNDK −13.5% on a beat; four memory lines −7.4% to −9.3% 1W). **Non-consensus:** the first datapoint of a turn would be a cash-flow line the vault does not track; SNDK and 285A still have no Conviction Triggers at all.
- **Expected impact:** Medium-High (000660 is High weight; SNDK, 285A, DRAM are three further lines on the same factor).
- **Suggested approach:** `$stress-test SNDK` with a prepay/deposit branch (run-off vs turn, FY28 renewal pricing, DSO), read across to 000660 deposits by analogy, then `$deepen SNDK` to write first Conviction Triggers including a prepay-flow leg. Fold 285A into the same pass if the user wants one memory-sleeve test instead of three.

### 3. WFE sleeve is memory beta, not a hedge (UPDATED from the 10-22 portfolio follow-up)

- **Topic:** Reclassify LRCX/AMAT/KLAC exposure: with memory at ~60% of KLA's 2027 business, the 'WFE hedges memory' read in the 10-22 follow-up no longer holds for the 2027 order book.
- **Why now:** [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]]: CFO expects memory at about 60% of the business in 2027; DRAM systems revenue up roughly $450M into December; some DRAM products now need process-control intensity 'similar to leading-edge logic'. AMAT reports 13 Nov 08:30 AEDT.
- **Vault connection:**
  1. KLA note + Live Portfolio: LRCX −8.2%, AMAT −6.1%, KLAC −5.5% 1W alongside 000660 −8.7%, SNDK −8.0%, 285A −9.3%. 6857 +7.7% is the only semicap line that diverged, and [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]] shows its upside came from SoC test (top of ~$11.5B range) while memory test held at the midpoint. The tape is sorting the book by memory content.
  2. [[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]] + [[Theses/LRCX - Lam Research]] Log (China 35% in the Sep quarter, above the 32% LOW line): CXMT's 4F² moves China DRAM intensity towards etch, deposition and bonding, but its domestic-tool push (93% tools in in-house test) caps US capture. That is bearish 000660 and only partly bullish WFE, so the one China branch is negative for both sleeves.
  3. [[Theses/000660 - SK Hynix]] Risk #14 (Samsung KRW 84.4T capex as the discipline-break variable) + the Intel note (FY26 ~$20B gross capex, 2027 'up strongly'): the hedge survives in two places only, a Samsung capacity break (bearish memory price, bullish tools) and Intel/TSMC logic spend. Both are a minority of the 2027 tool book on KLA's mix.
- **Model trigger:** Industry #13 (semi-cyclical classification, the most misread category) + Industry L2 applied adversarially (WFE re-rates as non-cyclical only if end markets are) + Industry #19 (orders pull forward; 6–8 month lead times can inflate 2027 bookings) + [G-9] (correlated drawdown across 7 of 15 lines).
- **Falsifier:** AMAT's Q4 FY26 shows memory a minority of FY27 bookings with foundry/logic and ICAPS carrying the guide, or the next week of tape decouples LRCX/AMAT/KLAC from the memory names.
- **Priced-in check:** Partially priced. [[Sectors/Semiconductor Capital Equipment]] consensus still prices 'AI supercycle is real and durable' at ~31x AMAT and ~33–35x KLAC with 'stable process-control share'; the 1W tape already prices the correlation. **Non-consensus:** the vault's own portfolio construction assumes a hedge the order book no longer supplies.
- **Expected impact:** Medium (three Low-weight lines; the cost is concentration, not a single thesis break).
- **Suggested approach:** `$brief AMAT` before 13 Nov: memory share of FY27 orders, DRAM vs NAND split, China DRAM mix, ICAPS. Then decide at portfolio level whether the WFE sleeve is sized as a hedge or as a second memory position.

### 4. NVDA: merchant ASICs against Nvidia-as-underwriter (UPDATED from 10-28 #3)

- **Topic:** Revenue quality on the third-party slice of Nvidia demand as custom silicon goes merchant and Nvidia answers with balance-sheet support.
- **Why now:** [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]]: Trainium sold outside AWS from late 2027; Alphabet guides a TPU revenue ramp in 2027 from roughly 100 customers. NVDA reports 18 Nov 09:00 AEDT with no Conviction Triggers.
- **Vault connection:**
  1. [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]]: TPU systems (Oracle, Crux AI/Blackstone, customer data centres) are funded through inventory and operating cash flow, not capex, so capex-based share trackers undercount TPU volume.
  2. [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]] + the off-balance-sheet note: Nvidia's support moves from equity and chip-purchase backstops to an RVG on the shell and power build (~$170B of investments and credit support; SB Energy cap $105B). Both competitors and Nvidia are now bidding for the same third-party buyers, one with a cheaper chip and one with a cheaper cost of capital.
  3. Microsoft note (bookings −12%, RPO flat) + [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]] (Nvidia $3B vs AMD $1B cornerstone): the price of keeping allocation is rising in both credit and equity form, while the largest first-party buyer's forward bookings are not growing.
- **Model trigger:** Lens - Value Layer Monopoly §3 (infrastructure layer widening) vs §2 (platform envelopment into credit attracts its own risk) + Industry #10 (anchor customers) + Industry #14 (a captive supplier going merchant is a reclassification trigger for the incumbent) + [G-8] (capital allocation: balance sheet used as a sales tool).
- **Falsifier:** the 18 Nov print shows guarantees and credit support flat or falling vs the $108.5B gross figure the vault carries while the DC revenue guide holds, or Nvidia discloses third-party demand growth without new support commitments.
- **Priced-in check:** Partially priced. NVDA −2.0% 1W, +5.0% 1M; the Nscale note records the market reading the support as 'demand insurance' sized against free cash flow. **Non-consensus:** the support is concentrated exactly where custom silicon is about to compete, so its growth rate is a share-defence metric, not a footnote.
- **Expected impact:** Medium (Medium weight; no triggers to register a change today).
- **Suggested approach:** `$deepen NVDA` Conviction Triggers before 18 Nov: one leg on credit-support exposure relative to DC revenue, one on non-Nvidia accelerator share at a named third-party buyer (Oracle, Crux AI), keeping the 10-28 gross-margin vs input-cost leg.

## Blind Spots & Attention

| Gap | Evidence | Why it matters |
|---|---|---|
| `$stress-test 000660` not run | Tenth straight scan; print passed 28 Oct | Triggers still inert on price; NVDA 18 Nov is the next scorable event |
| `$stress-test NBIS` not run | Recommended 10-27; print 13 Nov AEDT | Opp #1; Full weight |
| PLTR prints with stress test open | `$stress-test PLTR` (10-20) open; Q3 3 Nov 09:00 AEDT; no new research since 25 Oct | Full weight; triggers exist, so score the print against HOLD HIGH / MEDIUM legs |
| NVDA, 285A, SNDK, NET still without Conviction Triggers | Extractor: four of 14 held theses report missing section | NET prints 6 Nov and SNDK/285A sit on opp #2 with nothing pre-registered |
| 6857 triggers mis-scaled into investor day | 10-29 Log: >900 / <700 V93000 legs vs >5,000/yr capacity; CLOSE price leg flagged as unusable pending `/numbers 6857` | 12 Nov investor day cannot be scored against the current wording |
| `.last_sync` stuck at 25 Oct | Today's lint (pending_sync 199) | Downstream skills read stale sync state |
| CoreWeave debt figures conflict | CRWV Risk #9 vs #10 flagged at today's sync | CRWV 11 Nov print is the read-across for opp #1 |
| `_followups.md` Open > 100 | 108 before this run, soft cap 50 | ⚠️ Backlog; this run updated three entries and added one: 109 open after |

**Research velocity (30 notes filed since the 28 Oct scan, filename tickers):** NVDA 16, 000660 15, DRAM 8, NBIS 7, MRVL 7, SPCX 6, AMAT 5, SNDK 5, LRCX 4, KLAC 3, 285A 3, 6857 2, AEHR 2, NET 1, PLTR 1; plus non-held INTC 4, AVGO 4, ORCL 3, TSM 3. Held and nearly dark: PLTR (one YC note), NET (one note, which is an August article filed today).

**Attention vs conviction:** flow tracks the AI-infrastructure core, which matches weights for 000660 and NBIS. The mismatch is PLTR, Full weight and highest conviction in the book, with one tangential note in nine days going into a print.

**Supply-chain correlation:** the 28 Oct scan's single-event breaker was a buyer funding failure. Today's notes show the softer version of the same event already in the data on three sides at once: hyperscaler bookings (Microsoft), memory buyer prepayments (SanDisk) and consumer device units (Intel). The book's exposure to that one variable spans NBIS, NVDA, SPCX (buyer financing), 000660/SNDK/285A/DRAM (buyer prepayment) and LRCX/AMAT/KLAC (2027 memory capex), i.e. 10 of 15 lines. PLTR, NET, MRVL, 6857 and AEHR are the only lines with a different primary driver.

**Macro exposure:** [[Macro & Technology/AI Datacenter Financing Mechanism Design]] gains filed numbers (Alphabet $91.9B backstops, Meta $41.5B RVGs, ~6% vs ~9% tenant spread). [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]] should carry the SanDisk prepay line as a dated second-derivative datapoint. No FOMC meeting in November; minutes 19 Nov AEDT; scenario weights unchanged.

## Registry drift

- `.data/news_stories` mined lightly (last 30 files, score ≥8, keyword match): Nvidia, SpaceX, Micron, Anthropic, TSMC, Samsung, SK hynix on 27–30 of 30 days; CXMT 19, Nebius 17, Marvell 17, Lumentum 16, Nscale 9, Kioxia 9, Palantir 8, Advantest 6, KLA 3. Sentiment markers were not parsed this run.
- **Expired-but-active row:** `mrvl-fabric` ("UALink" OR "NVLink Fusion" OR "ESUN") expired 2026-10-31 and is still `active`. Proposal: renew to 2027-03-31 (MRVL CLOSE leg 4 keys on CY28 UALink commitments) or mark `paused`.
- **Possible missing watcher:** Nscale appears on 9 high-score days and now carries the Nvidia RVG that defines the backstopped/not split in opp #1; no row anchors it to [[Theses/NBIS - Nebius Group]]. Proposal: `neocloud-backstop` = (Nscale OR Nebius OR CoreWeave) AND (guarantee OR "residual value" OR cosign OR backstop) → NBIS, expires 2027-06-30. Proposal only; the user edits `_watchers.md`.

## Coverage gaps

⚠️ Quartr unavailable in this run: blind-spot screen skipped.

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| Industry #1 (bottlenecks) | #1 | Constraint now energised, financed capacity |
| Industry #7 / #9 / L1 | #2 / #2 / #2 | Memory cycle lenses; L1 used adversarially (contracts hold only if buyers fund them) |
| Industry #13 / #14 / L2 / #19 | #3 / #4 / #3 / #3 | Classification and reclassification; L2 adversarial |
| Industry #10 | #4 | Anchor buyers |
| [G-3] reflexivity | #1 | Funding → delivery → revenue loop |
| [G-8] capital allocation | #4 | Balance sheet as a sales tool |
| [G-9] drawdown | #3 | 7 of 15 lines on one factor |
| [G-10] base rate | #1, #2 | Lucent capex-proxy; LTAs renegotiated at the turn |
| Value Layer Monopoly | #1, #4 | Layer-renter (NBIS); platform envelopment into credit (NVDA) |
| Never fired | [G-4] Perez, [G-14] Jevons, Automation & AI Readiness, Management & Culture | Automation & AI Readiness fired once on 28 Oct (NET) and not today, because NET and PLTR carried no new primary research; Jevons should fire on the Intel PC elasticity read in reverse (price up, units down) and was left out because the consumer slice is small for the book |

## Catalyst skim (light; `_catalyst.md` rebuilt 2026-11-01 plus thesis Catalysts, no `$catalyst` rebuild; times AEDT)

| Date (Sydney) | Event | Book relevance |
|---|---|---|
| **3 Nov 09:00** | PLTR Q3 2026; AEHR Q1 FY27 | PLTR HOLD HIGH / MEDIUM legs (US commercial ≥100% YoY, FY26 guide ≥$8.0B); AEHR FY27 guide ≥$80M (HIGH leg c) |
| 3–5 Nov (unconfirmed) | Marvell–Lumentum announcement window | MRVL CLOSE leg 1 only if the deal resets the FY28 custom path below $3.6B; Cignal flags a possible Nvidia counter-bid |
| 4 Nov 09:00 | AMD Q3 2026 | Helios / third-party share read for opp #4 |
| 6 Nov 09:00 | NET Q3 2026; LITE Q1 FY27 | NET has no triggers (10-28 opp #5: Workers AI GM drag); LITE deal context |
| 11 Nov 09:00 | CRWV Q3 2026 | Read-across for opp #1 (Microsoft renewal, delivery, debt) |
| 12 Nov 18:30 | 6857 Investor Day | Triggers mis-scaled; SoC vs memory test mix for opp #3 |
| 13 Nov 00:00 (Quartr; FMP 10 Nov) | NBIS Q3 2026 | Opp #1: ≥600MW HIGH / >20% miss LOW |
| 13 Nov 08:30 | AMAT Q4 FY26 | Opp #3: memory share of FY27 orders, ICAPS, China |
| 18 Nov 09:00 (just outside) | NVDA Q3 FY27 | 000660 HIGH (Rubin ≥60%); opp #4 credit support |

## Carry-forward (not re-ranked)

- 000660 LTA/trigger re-aim (10-28 #1): unchanged; CXMT 4F² ES validation ([[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]]) moves the commodity-server CXMT risk towards 2027 qualification, which adds a third branch to the open `$stress-test 000660`.
- Test hours (10-28 #2): Advantest's print answered it the other way for now; upside came from SoC, memory test held at midpoint, Teradyne plateaued at ~$1.28–1.33B for three quarters. The HBM test-time pillar is still not visible in numbers; carry to 12 Nov.
- MRVL–LITE: [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]] reframes the deal as module gross-margin integration with channel conflict against Marvell's own DSP customers; score when (if) it prints.
- SPCX H1-2027 window (10-27 #3) and `$stress-test SPCX`: unchanged and overdue; Colossus 2 Gun Range (end-Nov) and Spam (Dec) are cluster counts, not the ≥2 GW nameplate print.
- 285A/SNDK (10-28 #4): Kioxia's flat guide is mostly FX and DC shipment timing; the like-for-like ASP still rose low-30%. Folded into opp #2.
- Divergence Desk ([[Research/2026-10-31 - Divergence Desk Signal Strength Backtest - synthesis]]): one-month reversal IC +0.159 works, the news term is inverted. Machinery finding, no ticker action.
