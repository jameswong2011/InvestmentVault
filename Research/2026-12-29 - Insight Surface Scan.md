---
date: 2026-12-29
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-29 (section-targeted, active-book focus, incremental vs 28 Dec)

## Thesis Delta

The Holdings table in [[Live Portfolio]] is unchanged: `000660`, `NBIS`, `ANT` and the `BTCUSD` short at Full; `NET`, `PANW` and `MRVL` at Medium. Its marks are still the 8 Dec 09:06 refresh, 21 days old. Today's Korea review records SK hynix at ₩1,134,000 at the 28 Dec close, against 1,234,000 in the Holdings table.

Five developments are new since [[Research/2026-12-28 - Insight Surface Scan]]:

1. **000660: new pressure on conventional DRAM and NAND, separate from the HBM share contest.** The Pentagon removed CXMT from its Chinese military companies list on 28 Dec. CXMT makes about 300,000 wafers a month, mostly DDR5 and LPDDR5X. At the same time BigGo puts memory at about a third of AI data centre cost and documents inference cache moving to NAND, where BNP Paribas warns of a Q1 2027 price reversal.
2. **000660: the valuation cushion depends on which cash-flow definition is used.** The 29 Dec Korea, Japan and Taiwan review finds ₩66.6tn between two 2027 cash-flow measures in one Mirae report. Epoch AI separately estimates that Nvidia's HBM will take more EUV capacity than its logic, which supports tight supply but adds a capital bill.
3. **AI credit: the cost of insuring debt is at records.** Five-year CDS exceeded 4.2% for Oracle and 3% for SpaceX. Nebius needs external funding for the part of its $40–45B 2027 capex that customer prepayments do not cover.
4. **ANT: the earnings-linked unlocks now have share counts.** Up to 1.7B shares can be released two full trading days after the annual report, followed by five further releases of up to 480M within 69 days. The QuickBooks launch adds evidence of recurring use, with no disclosed revenue.
5. **Counter-evidence on HBM:** Bernstein forecasts 2027 HBM prices at 2–2.2 times the prior level, above the 50–90% range used on 28 Dec. Samsung is reported to have sold all its 2027 HBM.

No conviction or status field was changed. No conviction trigger fired on today's notes.

## Summary

| Rank | Holding (weight / conviction) | Status vs 28 Dec | Tension | Impact | Next command |
|---:|---|---|---|---|---|
| 1 | **000660** (Full / low) | NEW issue | CXMT delisting and NAND substitution meet tight HBM supply; ordinary server DRAM is the profit centre | High | `$stress-test 000660` |
| 2 | **NBIS** (Full / medium) | NEW issue | Record AI credit costs and rising memory costs against a $17–20B prepayment plan on $40–45B capex | High | `$deepen NBIS` |
| 3 | **000660** (Full / low) | NEW issue | 2.10× vs 2.55× cash-flow valuation in the same broker report; EUV purchases consume cash | High | `$stress-test 000660` (same run as #1) |
| 4 | **ANT** (Full / medium, draft) | Carry-over, new detail | Up to 1.7B shares unlock after the first earnings report; QuickBooks repeat use is a partial offset | High | `$deepen ANT` |
| 5 | **BTC short** (Full / medium, long-case file) | Carry-over, unchanged | No cover rule; Strategy cost basis still unreconciled | High | `$deepen BTC-CRYPTO` |

## Ranked opportunities

### 1. 000660: conventional DRAM and NAND pricing now face two new sources of pressure (NEW)

- **Topic**: Whether Q1 2027 contract prices for uncontracted server DRAM and NAND fall, and what that does to SK hynix profit while contracted HBM prices rise.
- **Why now**: Four 29 Dec notes bear on the price of ordinary memory and flash, and SK hynix reports Q4 results on 28 Jan.
- **Vault connection**:
  - [[Research/2026-12-29 - 000660 - CXMT Removed from Pentagon Chinese Military Companies List - news]]: the 28 Dec delisting comes before the June 2027 ban on Pentagon contractors buying products with listed companies' components. CXMT produces about 300,000 wafers a month and is only starting HBM. CXMT memory is reported in systems from Dell, Asus, HP and Lenovo, without volumes. A separate federal purchasing limit remains until December 2027. [[Theses/000660 - SK Hynix]] §Industry Context puts CXMT at 9% of Q3 total DRAM revenue.
  - [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]: MiniMax, Google and others are moving cold KV cache to SSDs. SK hynix has 29% of DRAM revenue and, with Solidigm, 19% of NAND. HBM takes about 30% of wafers and 13% of bits in 2027.
  - [[Research/2026-12-29 - 000660 - Samsung Reportedly Targets 580 Trillion Won Operating Profit in 2027 - news]]: ETNews attributes weaker conventional DRAM spot prices to suppliers prioritising contracts. [[Theses/000660 - SK Hynix]] §Business Model & Product Description estimates Q3 server DRAM revenue at ₩43.8T and PC, mobile and consumer DRAM at ₩22.4T, against ₩12.3T for graphics including HBM.
  - [[Daily Intel/2026-12-29 - News Brief]] (headline only): BNP Paribas warns NAND prices may reverse in Q1 2027, with a worst-case fall of 60–70%.
- **Counter-evidence**: HBM still absorbs wafers and EUV time, which limits conventional supply. IDC expects DRAM prices to stay high through most of 2028. Bernstein's 2–2.2× 2027 HBM price forecast and Samsung's sold-out 2027 HBM book support HBM revenue. Cheaper storage can raise inference usage ([G-14]). DUV export limits can slow CXMT. The history of memory triopolies is that discipline holds for years and then breaks ([[Mental Models/Industry - Semiconductors]] L1); tight supply extends that period without removing the break.
- **Model trigger**: `Industry #7` unit versus price growth; `Industry #9` spot leads contract by one to two quarters; `Industry #16` and `Industry L1` on CXMT and rented pricing power.
- **Disconfirmation**: CXMT, NAND substitution and weaker spot prices all point towards lower marginal prices. That agreement calls for checking supplier inventories and Q1 server contract prices before treating the three as one signal; the spot decline carries no new size in today's notes.
- **Falsifier**: Q1 2027 server DDR5 contract prices rise or hold flat, and SK hynix reports on 28 Jan that customers are still buying server modules above contract minimums.
- **Priced-in check**: `partially priced`. [[Sectors/DRAM & HBM Memory]] records consensus debating whether the cycle rolls over in 2028, while the low multiple already prices an end to the cycle; a 1H 2027 turn in uncontracted server DRAM is earlier than that debate.
- **Expected impact**: High.
- **Suggested approach**: `$stress-test 000660`, adding to the 28 Dec cases a split case: contracted HBM at +50–90%, uncontracted server DRAM down 10% and 20%, and NAND down 20% and 60%. Track Q1 server DDR5 contract prices as the deciding series.

### 2. NBIS: AI credit costs reach records as memory raises the cost per megawatt (NEW)

- **Topic**: Whether Nebius can fund the residual of its 2027 capex without dilutive equity or expensive debt if credit spreads stay at December levels.
- **Why now**: Today's News Brief carries five credit and financing items, several only as headlines, and none is filed as a Research note. The Vineland generator stop is on 1 Jan.
- **Vault connection**:
  - [[Daily Intel/2026-12-29 - News Brief]]: five-year CDS above 4.2% for Oracle, from a previous record of 3.56% on 25 Nov, and above 3% for SpaceX; CDS on Oracle, Meta and Nvidia hit records as AI hedging rose sixfold. CoreWeave is seeking a European bond sale and its quarterly interest is projected above $1B.
  - [[Theses/NBIS - Nebius Group]] expects $17–20B of 2027 customer prepayments against $40–45B of capex. Its funding decomposition leaves a residual of $6–11B. Risk "The funding gap reopens" names the joint case of lower advances and lenders cutting loans against undelivered contracts.
  - [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]: a financed delay hits Nebius between payment to developers and first billing; Microsoft can terminate delayed service and recover advances under some agreements ([[Theses/NBIS - Nebius Group]] Insight 1). [[Daily Intel/2026-12-29 - News Brief]] adds construction halts at Nscale's West Virginia site for Anthropic and Meta's expected miss of a 2026 data centre capacity goal, both headline only.
  - [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]] and the Bernstein HBM forecast raise hardware cost per MW, which adds to the funding need at the moment funding gets dearer.
- **Counter-evidence**: Nebius signed no new debt terms in today's data. CoreWeave's CDS exceeded 14% at the end of November and then eased slightly, so the CDS move is not uniform. Lenders near exposure limits also buy protection. Microsoft and Meta anchor contracts support secured borrowing. Expensive credit removes weaker competitors first ([[Sectors/Neoclouds & GPU-as-a-Service]]). Delays in new capacity can raise utilisation at clusters already operating.
- **Model trigger**: `[G-4]` financing phase of an infrastructure boom; `Industry #5` credit conditions compressing a semiconductor upcycle; `[G-8]` price-dependent financing.
- **Disconfirmation**: the credit headlines and the memory-cost notes agree on a squeeze. Test that by separating Nebius's secured, customer-backed facilities from unsecured CoreWeave debt.
- **Falsifier**: Nebius or a comparable neocloud closes a secured 2027 facility in January 2027 at or below its previous secured borrowing cost, and Nebius keeps its 2027 prepayment expectation at $17–20B.
- **Priced-in check**: `partially priced`. [[Sectors/Neoclouds & GPU-as-a-Service]] records circular financing as the default bear case and short interest near 30%; the wider set of record CDS across Oracle, Meta and Nvidia extends that concern beyond neoclouds.
- **Expected impact**: High.
- **Suggested approach**: `$deepen NBIS` on the 2027 funding stack: map each remaining tranche to a named source and maturity, assume a 100–200 bp increase on unsecured funding and a lower advance rate, and combine with the carried B200 rental-rate leg ($5.5 → $4.17).

### 3. 000660: the cheap-valuation defence narrows after capex (NEW)

- **Topic**: How much 2027 free cash flow remains after equipment and outside investments if customers stop ordering above their reserved volumes.
- **Why now**: [[Theses/000660 - SK Hynix]] was refreshed on 29 Dec and the regional review quantifies the cash-flow discrepancy.
- **Vault connection**:
  - [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]: Mirae uses ₩372.7tn of EBITDA less capex for potential distributions and prints ₩306.1tn of 2027 free cash flow, 2.10× versus 2.55×. The ₩622,000 bear illustration is 45.1% below ₩1,134,000, or 11.3 points of NAV at a 25% weight. The central ₩78tn long-run cash figure falls by ₩10.0tn if server and NAND pricing each retain three points less of Q3 pricing.
  - [[Research/2026-12-29 - 000660 - Nvidia HBM to Take More EUV Capacity Than Logic by Q2 2027 - news]]: Nvidia AI systems take about 8–9% of global EUV output by Q2 2027, mostly for HBM. SK hynix reportedly buys about $8B of EUV equipment, possibly the same order as the $7.9B ASML order already recorded. Micron's current HBM uses DUV, which gives Nvidia a reason to diversify supply.
  - [[Theses/000660 - SK Hynix]] §Risks: the board approved a proposed ₩13.4tn cash contribution on 28 Dec, with mandate and liquidity undisclosed. This confirms the outside fund carried since 25 Dec.
- **Counter-evidence**: Even the lower cash estimate is a low multiple for a profitable company. EUV scarcity delays industry supply and supports prices. Moving from 12-Hi to 8-Hi adds base dies and test work: three 32GB stacks replace two 48GB stacks for the same 96GB, so more packages do not by themselves mean more profit.
- **Model trigger**: `[G-13]` expectations embedded in price; `[G-7]` return on incremental capital; `Industry #1` emerging bottlenecks; `Industry #19` equipment orders as a delayed supply signal.
- **Disconfirmation**: EUV scarcity supports pricing and raises spending in the same company. The historical base rate for peak-margin memory is that abnormal returns fade ([G-10]).
- **Falsifier**: SK hynix's 28 Jan results and 2027 budget show 2027 free cash flow definitions reconciled above ₩370tn after capex, with most 2027 equipment orders cancellable.
- **Priced-in check**: `already consensus` that the shares are cheap on 2027 earnings; `partially priced` on the difference between cash-flow measures. [[Sectors/DRAM & HBM Memory]] says the low multiple prices the end of the cycle.
- **Expected impact**: High.
- **Suggested approach**: Fold into the same `$stress-test 000660`: reconcile the two Mirae measures, deduct the ₩13.4tn contribution and EUV spend without double counting, and show joint losses with NBIS and MRVL under a delay to server installations.

### 4. ANT: the largest unlock starts two trading days after the first earnings report (carry-over, new detail)

- **Topic**: How much Anthropic stock becomes eligible to sell at each release, and how that supply interacts with the first public earnings report.
- **Why now**: The next release is 5 Jan, up to 303M shares.
- **Vault connection**:
  - [[Research/2026-12-29 - ANT - Anthropics January Unlocks Put a Billion Shares on the Calendar - news]]: up to roughly 1B shares across 5 Jan, 19 Jan and 2 Feb, consistent with the 1.009B remaining carried on 28 Dec. New figures: up to 1.7B shares on the second full trading day after the annual report, due by 31 Mar 2027, then five releases of up to 480M within 69 days. The 15 Dec release coincided with analyst initiations and Nasdaq-100 buying before 21 Dec.
  - [[Research/2026-12-28 - ANT AVGO - Barclays Flags Anthropic Growth Slump and Broadcom Backstop - news]]: about 14% q/q Q4 growth, about $19.3B against about $21.5B consensus (carried). Weak results and the largest supply release would arrive together.
  - [[Daily Intel/2026-12-29 - News Brief]]: more than 85,000 businesses used QuickBooks in Claude in beta and 80% returned, an undefined repeat period. [[Research/2026-12-29 - ANT INTU - Intuit and Anthropic Announce QuickBooks in Claude Frontier AI Meets the Trusted Financial Platform Behind Millions of Businesses - news]]: Intuit keeps the ledger, validation and branding; no revenue to Anthropic is disclosed.
  - [[Theses/ANT - Anthropic]] §Conviction Triggers: the first earnings report is also measured against the HIGH test (compute at or below 50% of revenue and adjusted operating margin at or above 20%). No trigger covers share supply.
- **Counter-evidence**: Unlocks permit sales and do not force them. The December release passed without a decline. Recurring bookkeeping inside Claude raises switching costs. Anthropic revenue is primarily consumption-based ([[Theses/ANT - Anthropic]] §Business Model & Product Description), so usage growth can offset supply; paid conversion from the QuickBooks beta is unknown.
- **Model trigger**: `[G-9]` loss asymmetry; `[G-12]` cohort retention; `Lens - Value Layer Monopoly §2` layer-renter versus layer-owner.
- **Falsifier**: Reported insider sales after the 5 Jan and 19 Jan releases are small relative to daily trading volume, and ANT holds above its 4 Jan close through 2 Feb.
- **Priced-in check**: `partially priced`. The dates are public; [[Sectors/Frontier AI Model Labs]] records ANT's multiple as pricing a durable enterprise lead.
- **Expected impact**: High.
- **Suggested approach**: `$deepen ANT` to reconcile every tranche to the 424B4 and add a supply rule before 5 Jan. Track QuickBooks paid conversion separately.

### 5. BTC short: unchanged carry-over

- **Topic**: Cover rules for the Full Bitcoin short.
- **Why now**: Post-quantum upgrade drafts are due around end-January 2027.
- **Vault connection**: [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] still has no cover rule, and the Strategy cost basis on file is $46.4K against $75,340 in the 21 Dec filing. Today's Log entry is the Cloudflare post-quantum follow-up, logged as not independent confirmation and not discussing Bitcoin. [[Research/2026-12-28 - Portfolio - Contradiction Audit - synthesis]] rates this internal contradiction High: the insights still argue the long case.
- **Model trigger**: `[G-9]` loss asymmetry.
- **Falsifier**: A demonstrated break of a live Bitcoin signature, or the draft upgrade stalling past end-January without agreed proposals.
- **Priced-in check**: `partially priced`, as carried from 28 Dec.
- **Expected impact**: High.
- **Suggested approach**: `$deepen BTC-CRYPTO` to add a short-specific section, correct the Strategy row and propose cover rules.

## Not ranked

- **MRVL (Medium / medium)**: carry-over. Log-only entries on ANT unlocks and shared EUV supply. [[Daily Intel/2026-12-29 - News Brief]] has a headline that OpenAI is considering selling its Jalapeño chip to third parties; it is open whether that adds custom-silicon demand for [[Theses/MRVL - Marvell Technology]]. The FTC Second Request, 9 Feb votes and $3.2B fee stand. Carry-over action: `$stress-test MRVL`.
- **000660 policy**: Trump said on 28 Dec he would let S.6088 become law without signing; it becomes law on 1 Jan. The legal outcome is unchanged. SK hynix fell nearly 3% intraday on 28 Dec, with year-end tax selling by Korean individuals also reported ([[Research/2026-12-29 - 000660 - SK Hynix and Samsung Stocks Slide in Asias First Trade on Trumps Chip-Bill Flip - news]]). → Run `$retro` 7d `000660` to quantify the reaction.
- **NET and PANW (Medium / medium)**: the Cloudflare post-quantum note repeats the 8 Dec coverage. Cloudflare gives post-quantum encryption free, with full migration by end-2027, which limits separate pricing for [[Theses/NET - Cloudflare]] and [[Theses/PANW - Palo Alto Networks]]. NET still has no Conviction Triggers.
- **CAMT and BESI (not held)**: [[Daily Intel/2026-12-29 - Trade Report]] records Camtek expecting HBM5 to retain micro-bumps, against the hybrid-bonding assumption in [[Theses/CAMT - Camtek]] and [[Theses/BESI - BE Semiconductor Industries]]. SK hynix's 8-Hi HBM4E also uses MR-MUF. Suggested: `$brief CAMT`.

## Cross-holding exposure and blind spots

- Memory prices affect the holdings in different directions. Lower conventional memory prices hurt 000660 and lower future hardware costs for NBIS and ANT. Delayed installations caused by expensive credit hurt 000660, NBIS, ANT and MRVL together. The BTC short remains the only short position and has no defined cover rule.
- EUV is a shared dependency: 36 theses mention ASML and the vault has no ASML thesis. CXMT appears in 27 theses without its own thesis. Samsung (49) and Nscale (24) also have none. These counts are mentions, not a demand to open four theses; ASML and CXMT carry the most direct exposure for 000660.

### Coverage gaps

⚠️ Quartr unavailable — blind-spot screen skipped. No Quartr connector is available in this run; the saved [[Daily Intel/2026-12-29 - Quartr Brief]] was used for upcoming events only.

### Registry drift

24 story logs from 29 Nov to 29 Dec contain 3,678 stories, all scored 8 or higher in the saved files. Proposals only.

| Proposal | Anchor | Evidence |
|---|---|---|
| Add `ai-credit-cds`: (CDS OR "credit default swaps" OR "debt insurance") AND (Oracle OR CoreWeave OR SpaceX OR Nebius OR Nvidia OR SoftBank), expires 2027-06-30 | [[Theses/NBIS - Nebius Group]] | 13 high-score stories on 9 days, 9 of them since 15 Dec; `crwv-credit` covers CoreWeave only |
| Add `cxmt-commodity`: (CXMT OR ChangXin) AND (DDR5 OR LPDDR5X OR server OR Apple OR Dell), expires 2027-06-30 | [[Theses/000660 - SK Hynix]] | 30 stories on 12 days; `wfe-china` watches CXMT equipment, not its DRAM sales |
| Review `abf-hanwha`, `net-sase`, `net-commoditize`, `saas-seats` for rewrite or pause | existing | Zero matches in saved titles and summaries under an approximate keyword check; short saved text can miss matches |
| Renew or pause `mrvl-trainium` (expired 15 Dec); decide on `inferencex`, `sive-listing` and `spcx-supply` (expire 31 Dec) | existing | All still marked active; `mrvl-trainium` still matches stories, so it can be renewed rather than retired |

Coverage fell in the second half of the window for MRVL (72 stories before 15 Dec, 21 after) and NBIS (55 to 28), and rose for export controls (28 to 89). The last BTC story scored 8 or higher on 23 Dec. No bullish or bearish sentiment markers appear in the saved `sig` fields, so no sentiment shift is recorded.

## Research velocity and freshness

- Titles naming the ticker since 15 Dec: active theses 000660 30, NBIS 19, NVDA 17, CRWV 8, MRVL 7, NET 6, AVGO 4, AMAT 3, PANW 3. ANT (draft) has 20. No dedicated BTC research note was filed since 15 Dec.
- Attention matches exposure for 000660, NBIS and ANT. The BTC short is a Full position with the least dedicated research of the four Full holdings. PANW has three notes since 15 Dec.
- No active thesis meets a 30-day decay test when thesis Log entries and linked research are combined. CATL and STRIPE have neither a Log day nor a titled research note since 15 Dec. The oldest latest research notes titled for active theses include DUOL (22 Sep 2025), CRCL (1 Dec 2025) and NFLX (21 Mar 2026, high conviction, not held).
- No thesis extraction reported a missing section. Two sector notes lack sections: [[Sectors/Agriculture & Industrial Equipment]] lacks Key industry questions; [[Sectors/Precious Metals]] lacks Key industry questions and Competitive dynamics.

## Catalyst skim (read-only, through 12 Jan 2027)

Sydney dates (AEDT, UTC+11).

| Date | Holding | Event |
|---|---|---|
| Thu 31 Dec 2026 | 000660 | US equipment licences for Wuxi and Dalian expire; 16-Hi Kinex qualification window closes |
| Fri 1 Jan 2027 | 000660 / book | S.6088 becomes law without signature |
| Fri 1 Jan 2027 | NBIS | 16 of 58 Vineland generators must stop |
| Sat 2 Jan 2027 | NET | Belgium 1.1.1.1 resolver withdrawal; revenue nil |
| Tue 5 Jan 2027 | ANT | Lock-up step, up to 303M shares; first release after index buying ended |
| Thu 7 Jan 2027 | MRVL / NVDA | MRVL fireside chat; NVDA CES analyst Q&A at 03:30 AEDT |
| Sun 10 Jan 2027 | STX (not held) | China rare-earth suspension expiry |
| Tue 12 Jan 2027 | GAW (not held) | H1 2027 earnings |
| Later: Thu 14 Jan 2027 | TSM (not held) | TSM Q4 results, 17:00 AEDT |
| Later: Tue 19 Jan, Tue 2 Feb 2027 | ANT | Further lock-up steps, up to 353M each |
| Later: Thu 28 Jan 2027 | Book / 000660 | FOMC decision 06:00 AEDT; SK hynix Q4 results |
| Later: Tue 9 Feb 2027 | MRVL | Marvell and Lumentum votes |

## Trigger utilisation

| Model | Ranked ideas |
|---|---|
| `[G-9]` | 4, 5 |
| `Industry #7`, `#9`, `#16`, `L1` | 1 |
| `Industry #5` | 2 |
| `Industry #1`, `#19` | 3 |
| `[G-4]`, `[G-8]` | 2 |
| `[G-7]`, `[G-10]`, `[G-13]` | 3 |
| `[G-14]` | 1 (counter-evidence) |
| `[G-12]`, `Lens - Value Layer Monopoly` | 4 |

`[G-9]` fired on two ideas, down from four on 28 Dec. No model fired on every idea. Blind spots this run: `[G-1]`, `[G-2]`, `[G-3]`, `[G-5]`, `[G-6]`, `[G-11]`, Lens - Automation & AI Readiness, and the remaining semiconductor models (`#2`–`#4`, `#6`, `#8`, `#10`, `#13`–`#15`, `#17`, `#18`).

## Scope and hygiene

- The shared extractor ran on all 115 theses and 55 sector notes (538K words, far above the skill's stated budget), with no read errors. Reading prioritised live holdings and files changed since 28 Dec over the full extracted set: thesis delta and summary sections of the nine 29 Dec research notes with selected evidence and contradiction sections, the 28 Dec contradiction audit, today's News Brief, Trade Report and Quartr Brief, recent changes to macro and sector notes, and targeted Business Model and Industry Context reads for 000660, NBIS and ANT.
- Mental Models read: Generalist - Overview, Industry - Semiconductors, Lens - Automation & AI Readiness, Lens - Value Layer Monopoly.
- ⚠️ `_followups.md` over 50 open entries — review/resolve backlog.
- The documented lock helper path `.agents/skills/_shared/vault_lock.py` does not exist. This run used the equivalent `.claude/skills/_shared/vault_lock.py`. The copy in `.agents/skills/_shared/scripts/` derives its root one directory too deep.
- [[Theses/ANT - Anthropic]] Industry Context has formatting defects from today's sync: the Memory row lost the column separator after the company names and places the new text there, and the Applications row runs the new text into the previous sentence. Not edited by this run.

> **Graph update deferred**: run `$graph last` to register this note.
