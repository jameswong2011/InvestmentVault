---
date: 2026-11-16
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-11-16 (section-targeted, unscoped, active-book focus, incremental vs 13 Nov)

## Thesis Delta

Thirty-six Research notes have landed since [[Research/2026-11-13 - Insight Surface Scan]]: 27 ingests (Daily Intel triage 14–16 Nov plus the 13–16 Nov research-email batches), the 15 Nov monthly live-book stress test with seven per-name notes, and nothing from `$deepen`, `$brief` or `$transcript`. Five syncs propagated them, the last at 17:00 today (sync-2026-11-16-165935). By filename ticker: NVDA 22, NBIS 12, CRWV 7, 000660 7, AMAT 4, SPCX/AVGO/AMD/6857 3, PLTR/MRVL/DRAM/285A 2, SNDK/LRCX 1. NVDA is at 4/5 headwind drift with no `## Conviction Triggers`. Its Q3 FY27 call (18 Nov 09:00 AEDT) is ~38 hours away.

Five things changed since the last scan.

1. **The book's price data is a month stale, and the 13 Nov scan used it.** [[Research/2026-11-15 - Portfolio - Monthly Stress Test]] found the Live Portfolio Holdings table was last refreshed 2026-10-10. Every 1W figure quoted on 13 Nov (000660 −8.7%, NBIS −9.0%, NVDA −2.0%, PLTR +10.8%) was an October move. Source-stated prices from the new notes: NVDA ~$160–166 (13 Nov) vs 229.28 in the table; 000660 ₩1,216,000 (13 Nov, Yonhap via [[Research/2026-11-13 - 000660 NVDA DRAM - Nvidia CEO Exit Could Give South Korean Chipmakers Greater Leverage in HBM Supply Deals - news]]) vs 1,681,000; NBIS $113.90 (13 Nov close, [[Research/2026-11-14 - NBIS - Economiyaki Calculating Nebius Funding Gap Who Pays for 45B of 2027 Capex - deep-dive]]) vs 221.07; PLTR ~$169 vs 209.05; SPCX $139.94 vs 162.57. The weight labels (Full/High/Medium) were set at October prices. Every multiple in this scan is therefore a source quote, not a table quote.
2. **NBIS funding is not settled; 13 Nov #3 was too generous.** On 13 Nov we read "100% prepay, $25M/MW term" as "funding answered." Economiyaki works it at programme level: $17–20B of 2027 prepayments covers only ~38–50% of $40–45B capex. That leaves ~$10–21B of implied contract-and-GPU-secured debt, 13–27× the single $775M precedent, plus a $6–11B residual with no named source. The September bond was shelved, and the CEO says public debt channels are "effectively closed" ([[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]). Today's sync flagged CLOSE leg 3 as touched. The stress test moved NBIS to sev 4.
3. **The NVDA question has moved from governance to revenue quality.** There is now a named-hardware diversion chain through an official Nvidia Cloud Partner (Aperia: 22 Dell H800 servers; 52 Super Micro H100/H200 systems) ([[Research/2026-11-15 - NVDA - Banned Nvidia Chips Shanghai Data Center Alice Huang Super Micro Dell - news]]). Treasury has wanted Megaspeed on the Entity List "for months." Axios has Bessent asking whether Nvidia "goosed" earnings with suspect China sales (16 Nov brief, score 8, unfiled). DSO is 45→60 days [1×]. Together these make receivables and channel disclosure the load-bearing lines on the call. The guide matters less.
4. **The 000660 price-up lever now has a supply-side and a legal counterweight.** The buyer-mix case for higher prices got its second voice (KSIA plus Morgan Stanley, Nvidia 37.3% of 2027 HBM demand). In the same week, SK hynix pulled HBM4 back-end tool deliveries into Q1/H1 2027 at P&T6 (>20k wpm at full utilisation). A court also let a Sherman Act §1 suit proceed that names supply restraint itself as the plausible plus factor ([[Research/2026-11-15 - 000660 DRAM MU - Judge Denies Motion to Dismiss DRAM Price-Fixing Lawsuit Against Micron Samsung SK hynix - news]]).
5. **The two Full positions are now commercially linked.** "Palantir and Nebius partner to deliver complete sovereign AI stack" (16 Nov brief, score 8, unfiled; MVC had already named Nebius a preferred cloud partner for Palantir sovereign AI). Meanwhile the PLTR stress test found Q3 TCV +6% and US commercial TCV +11% YoY, which no trigger measures.

No conviction or status changes. NVDA drift is flagged only.

## Summary

**ACTIONABLE: yes.** #1 (NVDA revenue-quality legs before the call) is the carry with the hardest deadline. #2 (NBIS programme-level funding gap) reverses 13 Nov #3. #3 (000660 price lever vs the leader's own capacity pull-in plus antitrust) qualifies 13 Nov #1. #4 (PLTR–NBIS sovereign link plus bookings deceleration) is new. #5 (SNDK/285A Kioxia pricing warning, no Triggers) is a carry with a new unfiled datapoint. Book scope comes from the Live Portfolio Holdings table: 15 rows, DRAM ETF has no thesis. Weight labels are unchanged: PLTR and NBIS Full; 000660 High; NVDA and SPCX Medium; the rest Low. Prices are stale (Delta #1). `_followups.md` Open stood at **117** before this run (soft cap 50). Quartr MCP is not available in this run, so the conference census and the coverage screen were skipped.

| # | Opportunity | Book names | Status vs 13-11 | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | NVDA: the print is now a revenue-quality test (partner-programme KYC, DSO 60, "goosed" China sales, Megaspeed listing), and there are still no Triggers | NVDA (+000660, NBIS, SPCX, 6857) | CARRY + **NEW** revenue-quality channel | High | `$deepen NVDA` Triggers → `$transcript NVDA --event 739383` | 18 Nov 09:00 |
| 2 | NBIS: prepay is a deal-level number; the programme needs ~$10–21B of secured debt that has been tried once, at $113.90 not $221 | NBIS (Full), CRWV read, PLTR link | **REVERSED** (13-11 #3 "funding answered") | High | `$deepen NBIS` Triggers (define CLOSE 'primarily', re-key HIGH leg 2, size LOW leg 2 at the current price) | FOMC minutes 19 Nov 06:00; Anthropic debut ~20 Nov |
| 3 | 000660: the relational price lever meets a leader-driven back-end pull-in and an antitrust suit aimed at supply discipline | 000660 (High), DRAM, 6857, NVDA | CARRY (13-11 #1) **qualified** | High | `$deepen 000660` Triggers (buyer-mix/price complement to LOW; litigation-driven capacity branch) | NVDA call 18 Nov 09:00; KCS ~21 Nov |
| 4 | PLTR × NBIS: the two Full positions now share a sovereign-AI channel while PLTR bookings decelerate under revenue-only triggers | PLTR (Full), NBIS (Full) | **NEW** | High | `$ingest` partnership primary → `$deepen PLTR` (TCV/RPO/RDV-rate leg) | None hard; NHS break-clause Feb 2027 |
| 5 | SNDK/285A: Kioxia pricing warning (unfiled) lands on two theses that still have no Triggers, two months after the first flag | SNDK, 285A, DRAM | CARRY + unfiled datapoint | Medium | `$ingest` Kioxia warning primary → `$deepen SNDK` + `$deepen 285A` | SNDK split trading 20 Nov US |

## Opportunities (ranked)

### 1. NVDA: the call is a revenue-quality test, not a guidance test (CARRY + new channel)

- **Topic:** Write NVDA's `## Conviction Triggers` before 18 Nov 09:00 AEDT. The legs should be the ones the next 30 days can score: partner-programme KYC (NCP screening), receivables (DSO, guarantee exposure), BIS action on Megaspeed, and Rubin volume.
- **Why now:** Q3 FY27 prints 17 Nov 22:00 UTC (18 Nov 09:00 AEDT; FMP $2.47 / $108.85B). The House GOP briefing follows on 18 Nov US. Huang's closed-door testimony is due before US Thanksgiving (26 Nov). Lutnick appears before Senate Banking on 10 Dec. Drift is 4/5, the stress test is sev 3, and nothing can fire because no trigger exists.
- **Vault connection:**
  1. [[Research/2026-11-15 - NVDA - Banned Nvidia Chips Shanghai Data Center Alice Huang Super Micro Dell - news]]: the first serial-level chain runs through an official Nvidia Cloud Partner (Aperia; Dell cut it off in Feb 2025). That moves the probe from the ex-CEO to the partner programme.
  2. [[Research/2026-11-13 - NVDA - Bessent Lot of Leakage in Chip Export System Treasury Backed Megaspeed Entity List for Months - news]]: Treasury has backed listing for months; BIS owns the call; "anyone at the company" should be held accountable.
  3. [[Research/2026-11-13 - NVDA MRVL - Nvidia Down 30pct in a Month Bessent Asks Whether Nvidia Knew Its Clients Ives Says Huang Worth 1 Trillion - news]]: DSO 45→60 days [1×]; guarantees capped at $108.5B; the Q3 guide excludes China DC.
  4. [[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]]: the Fed names Nvidia among seven firms carrying >$3tn of off-balance-sheet leases, take-or-pay and RVGs. Vendor credit is now regulator-visible.
  5. Unfiled (16 Nov brief): Axios, Bessent asks whether Nvidia "goosed" earnings with suspect China sales (headline only). 14 Nov brief: Commerce moving to block remote access in seven countries (headline only).
- **Model trigger:** Value Layer Monopoly §2 political ceiling (second fire; this time the channel is enforcement on distribution, not licensing). [MC-6] bureaucratic entropy, with the §4 transition guard applied to dated post-exit behaviour only. Industry #9 (inventory propagates through the chain: rising DSO plus partner diversion is the classic tell of channel stuffing). Three lenses point bearish, which is the cue to disconfirm. The Q3 guide already excludes China DC compute. Bloomberg's 74 systems are immaterial to revenue. Goldman's cut ($300→$220) is all multiple with $10.00 EPS held. And "goosed" is a cabinet question, not a finding.
- **Falsifier:** The call discloses DSO back toward ~45 days, or quantifies partner-programme screening with no revenue restatement, and Q4 is guided at or above consensus. Separately, BIS takes no action on Megaspeed by 10 Dec.
- **Priced-in check:** Partially priced. The key-person discount is priced (stock ~30% off its 6 Oct peak per the 13 Nov sources; Compute heuristic #11: "the derate is multiple"). The receivables-quality channel is not in Compute heuristics #11–12, which cover agency calendars and partner KYC but not DSO or revenue restatement.
- **Expected impact:** High (High conviction, Medium weight, zero falsifiers on file).
- **Suggested approach:** `$deepen NVDA` Conviction Triggers. (a) A BIS Entity List action naming a current NCP, or a DOJ filing naming Nvidia conduct → LOW. (b) DSO ≥60 days for a second quarter with guarantee exposure rising → LOW. (c) CEO appointed with a stated cut to customer financing → watch. (d) Rubin volume vs CoWoS/HBM4 supply → HIGH. Then `$transcript NVDA --event 739383` on the call, and `$ingest` the Axios "goose" piece plus the Commerce remote-access item as primaries.

### 2. NBIS: deal-level prepay vs programme-level funding, now at half the table price (REVERSED vs 13 Nov #3)

- **Topic:** Re-anchor NBIS triggers on programme-level funding: prepay share of total capex, secured-debt multiple of precedent, and dilution per dollar at the current price. Also define the CLOSE leg's "primarily via GPU-collateralised debt."
- **Why now:** Today's sync flagged CLOSE leg 3 as touched and LOW leg 2 as reachable (2027 ATM grid to 16.3%). The stress test moved NBIS to sev 4. FOMC minutes land 19 Nov 06:00 AEDT. Anthropic debuts Thursday US (~20 Nov AEDT), which is the CNBC "financing test" for the AI supply chain.
- **Vault connection:**
  1. [[Research/2026-11-14 - NBIS - Economiyaki Calculating Nebius Funding Gap Who Pays for 45B of 2027 Capex - deep-dive]]: prepay ~38–50% of the 2027 programme; implied ABF ~$10–21B (13–27× the $775M July loan); residual $6–11B; ~$11.6B of Q4 capex left against $7.4B end-Sep cash; dilution of $4B is 10.5% at $130 vs 13.7% at $100.
  2. [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]: September bond shelved; "debt channels effectively closed." Prepay is a necessity, not a choice.
  3. [[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]]: data-centre ABS spreads wider; Nebius spare H100 hours below filed 2y contract rates. The collateral marks behind the ABF are softer than list prices (Neoclouds heuristic #21).
  4. [[Research/2026-11-12 - NBIS IREN CRWV - Nebius Tests the Neocloud Playbook with 40 Billion in Planned Spending - news]]: the Microsoft Vineland contract carries a termination right after a grace period plus late penalties. Microsoft and Meta are the contracts named as ABF collateral.
- **Model trigger:** [G-3] reflexivity (a lower price raises dilution per dollar, which lowers the price), [G-7] ROIIC (the 19-month payback is real only on customer cash, and the marginal dollar is now secured debt). Disconfirm: H200/B200 rentals rose 49%/32% m/m (Ornn), and CRWV is syndicating a Meta-secured loan at ~7.5% vs ~16% unsecured. Contract-backed ABF is clearing for peers on IG paper, so scaling 13× may be a volume question rather than a price question.
- **Falsifier:** A second contract-backed facility of ≥$3B prices at or inside SOFR+2.50% before FY26 results, or 2027 prepay guidance is raised above $20B.
- **Priced-in check:** Partially priced. The tape has priced dilution and the slip (NBIS at $113.90 vs the table's stale $221). Neoclouds heuristics #20–21 already carry "prepay by necessity" and the programme split. The non-consensus part is the collateral loop: the same Microsoft contract that has a termination right on delay is the ABF collateral, so a Vineland slip hits revenue and borrowing base together.
- **Expected impact:** High (Full weight; two of three trigger families are undefined or failed).
- **Suggested approach:** `$deepen NBIS` Conviction Triggers. Define CLOSE 'primarily' as secured debt > prepayments in any fiscal year. Re-key HIGH leg 2 from ARR to energised MW plus prepay share of programme capex (≥50%). Restate LOW leg 2 at a current price. Add a collateral-loop sub-risk (Vineland termination → ABF eligibility). The 15 Nov stress test already ran, so do not stack a second one.

### 3. 000660: the price lever is real, but the leader is adding capacity under a lawsuit that targets restraint (CARRY, qualified)

- **Topic:** Test whether the 13 Nov "2028 Nvidia price points up" read survives two supply-side facts: SK hynix's own back-end pull-in, and a Sherman Act §1 case that makes visible restraint legally costly.
- **Why now:** The NVDA call (18 Nov 09:00 AEDT) is the only scheduled print for HIGH leg 1 (≥60% Rubin). KCS 1–20 Nov exports land ~21 Nov. Antitrust answers are due 7 Dec, with the CMC on 12 Jan 2027.
- **Vault connection:**
  1. [[Research/2026-11-13 - 000660 NVDA DRAM - Nvidia CEO Exit Could Give South Korean Chipmakers Greater Leverage in HBM Supply Deals - news]]: Nvidia's share of HBM demand goes 66% (2025) → 57% (2026e) → 37.3% (2027e, MS). Every point of mix leaving Nvidia lifts blended price under SemiAnalysis's split [est.].
  2. [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]]: bonding, dicing and inspection tools requested for Q1 2027 at P&T6; >20k wpm at full utilisation; ~13% back-end add [est.]. One reported reason is Nvidia lowering the Rubin HBM4 speed target.
  3. [[Research/2026-11-15 - 000660 DRAM MU - Judge Denies Motion to Dismiss DRAM Price-Fixing Lawsuit Against Micron Samsung SK hynix - news]]: the court accepted "failure to expand despite record prices," refused conventional LTAs and HBM lock-ups as plausible plus factors (DRAM heuristic #14).
  4. [[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]]: MI450X cuts HBM4 to 288GB from 432GB (−33% content per GPU), a second instance of buyers trimming HBM when it is the costly input.
- **Model trigger:** Industry #17 (assuming new entrants arrive at tight prices is the anti-pattern; here the incumbent is the supply response) and Industry #3 (capital cycle). L1 (contracted markets favour pricing discipline) is now under legal attack. [G-13]: the mispriced variable remains the 2028 Nvidia price. Disconfirm: back-end tools do not add front-end wafers (the sync's "still front-end constrained"). The LTAs already cover >50% of 2027–28 capacity. A pleading-stage ruling sets no damages.
- **Falsifier:** SK hynix announces front-end HBM wafer adds beyond M15X in its January print, or 2028 LTA pricing is disclosed flat-to-down vs 2027.
- **Priced-in check:** Partially priced. DRAM heuristics #13 (buyer mix as a price lever) and #14 (legal cost of discipline) were both written this week. What is not in any heuristic is the interaction: the lawsuit gives the leader a reason to expand, which is the 2028 supply response the price-up case needs to stay absent. The stock is ₩1,216,000 (13 Nov) vs the stale table's 1,681,000.
- **Expected impact:** High (High weight; the stress test found the LOW leg blind to share-down/price-up and no buyer-mix leg).
- **Suggested approach:** `$deepen 000660` Conviction Triggers. Add a LOW complement (Nvidia share <50% of SKH HBM revenue with blended ASP flat), a buyer-mix HIGH complement, and a capacity-response watch (front-end HBM wafer adds announced while the litigation runs). Score HIGH leg 1 on the 18 Nov call via `$transcript NVDA`.

### 4. PLTR × NBIS: the two Full positions share a sovereign-AI channel while PLTR bookings decelerate (NEW)

- **Topic:** Size the correlation the Palantir–Nebius sovereign stack creates between the book's two Full positions. Test whether PLTR's revenue-only triggers can see the bookings slowdown before revenue does.
- **Why now:** The partnership headline landed 16 Nov (unfiled). PLTR has had zero new research notes since 6 Nov apart from the stress test; `$transcript PLTR` has been open since then.
- **Vault connection:**
  1. [[Research/2026-11-15 - PLTR - Stress Test]]: Q3 TCV +6% YoY (Q2 +49%), US commercial TCV +11% (Q2 +153%), RPO flat, RDV +2% QoQ; some sovereign-AI contracts shorter than usual; ~46× forward revenue [secondary sources; verify vs IR Ex. 99.1].
  2. [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]]: Nebius named preferred AI cloud partner for Palantir's sovereign AI offering [1×].
  3. [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]: Palantir among the first enterprise multiyear deals on Nebius.
  4. Unfiled (16 Nov brief): "Palantir and Nebius partner to deliver complete sovereign AI stack"; "Palantir to deliver eight TITAN systems to the U.S. Army" (score 7).
- **Model trigger:** [G-12] cohorts (TCV and RDV are the cohort-acquisition lead indicators; revenue is the lagging blend). This is its first fire in five scans. [G-9] concentration (two names >50% of the book now share a channel). Disconfirm: the partnership is distribution with no disclosed revenue, Q4 guide $2.65B beat the Street, and TCV is lumpy by quarter.
- **Falsifier:** Q4 US commercial TCV growth recovers above +25% YoY, or the partnership terms show no NBIS capacity commitment tied to PLTR sovereign deals.
- **Priced-in check:** Genuinely non-consensus on the correlation, which no sector note carries. Bookings deceleration is partly priced (~19% off the October high per the stress test).
- **Expected impact:** High (both Full).
- **Suggested approach:** `$ingest` the partnership primary. Then `$deepen PLTR` Conviction Triggers: add a US commercial TCV growth floor and an RDV QoQ rate, and refresh Key Metrics with Q3 IR figures. Run `$transcript PLTR --event 722806` if the sovereign-duration remark needs a quote.

### 5. SNDK/285A: a Kioxia pricing warning hits two trigger-less theses (CARRY + unfiled datapoint)

- **Topic:** Establish what Kioxia warned on (contract vs spot, enterprise vs client, quarter) and write the missing NAND triggers with a price leg that can fire on it.
- **Why now:** 14 Nov brief, score 8, unfiled: "SanDisk shares fall on Kioxia pricing warning" (headline only). SNDK starts 8-for-1 split-adjusted trading on 20 Nov US. Both theses are sev 3 with no Triggers; the first `$deepen` flag dates to 18 Sep.
- **Vault connection:** [[Research/2026-11-15 - SNDK - Stress Test]] and [[Research/2026-11-15 - 285A - Stress Test]] (missing Triggers; YMTC IPO; 332-layer/FAB3 capex ahead of proof) + [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]] + the 10 Nov surface item (Nov NAND spot falling while eSSD >80% of bits; Industry #9 says contract follows spot by 1–2 quarters) + [[Research/2026-11-12 - AMAT LRCX KLAC 000660 285A - Applied Materials Q4 FY26 Record 10p41B DRAM 33pct China 25pct Q1 Guide 11p1B - earnings]] (flash only 9% of AMAT systems, so capex restraint holds on supply).
- **Model trigger:** Industry #9 (inventory propagation: spot first, contract next). Industry #7 (units vs price phase). Disconfirm: restrained NAND capex and eSSD demand; the warning may be client-SSD only.
- **Falsifier:** The primary shows the warning is client/retail only, with enterprise contract prices guided flat-to-up for the March quarter.
- **Priced-in check:** Partially priced (SNDK fell on the headline). The spot-to-contract lag for the Mar-27 quarter is not in the NAND heuristics.
- **Expected impact:** Medium (Low weights).
- **Suggested approach:** `$ingest` the Kioxia warning primary, then `$deepen SNDK` and `$deepen 285A` in one pass with a shared NAND price leg (contract ASP QoQ <0 for one quarter → LOW).

## Blind Spots & Attention

| Gap | Evidence | Why it matters |
|---|---|---|
| Live Portfolio table stale since 10 Oct | Monthly stress test; 13 Nov scan used its 1W column | Weights, multiples and retro inputs all wrong; refresh before any sizing decision |
| Bessent "goosed earnings" (Axios) | 16 Nov brief, score 8, unfiled | Opp #1; revenue-quality channel |
| Commerce remote-access block, seven countries | 14 Nov brief, score 8, unfiled (second scan running) | Opp #1; NBIS/CRWV capacity sold abroad |
| Nvidia $3.5B MediaTek investment | 15 Nov brief, score 9, unfiled, headline only | NVDA vs AVGO custom-silicon positioning; 2454 / MRVL LOW leg 2 read |
| Palantir–Nebius sovereign stack | 16 Nov brief, score 8, unfiled | Opp #4 |
| Kioxia pricing warning | 14 Nov brief, score 8, unfiled | Opp #5 |
| Pax Silica joint list of protected AI technologies | 16 Nov brief, score 9, headline only | Allied tool rules (AMAT/LRCX/KLAC, 6857) ahead of Trump–Xi APEC |
| Anthropic early exit from SpaceX deal (13 Nov) | Still unfiled | SPCX carry |
| CRWV 130k GPUs rolling off in 2027, ~170k in 2028 | 16 Nov brief, prospective demand, not renewals | NBIS residual-value comparison |
| NVDA / SNDK / 285A / NET without Conviction Triggers | Re-confirmed | Opps #1/#5; NET carry |
| `_followups.md` Open > 50 | **117** before this run | ⚠️ Backlog; review, do not auto-drop |

**Research velocity (since 13 Nov scan, by filename ticker):** NVDA 22, NBIS 12, CRWV 7, 000660 7, AMAT 4, SPCX/AVGO/AMD/6857 3, PLTR/MRVL/DRAM/285A 2, SNDK/LRCX 1. Held names with zero new notes: **NET, AEHR, KLAC**. PLTR (Full) has only its stress test plus a Nebius mention.

**Attention vs conviction:** Twenty-two of 36 notes carry NVDA, five of them opinion essays on one event, which the syncs correctly logged as framing-only headwinds. The two Full positions took 12 (NBIS) and 2 (PLTR). The skew toward NBIS is earned (sev 4). The PLTR gap is not (sev 3, Full, and no new primary since the Q3 print).

**Supply-chain correlation (updated):**
1. Founder-mediated terms, now plus enforcement on distribution. The Huang exit runs through NVDA receivables/KYC, 000660 pricing, NBIS/CRWV credit, and 6857/semicap orders.
2. Customer credit as collateral. NBIS ABF, the CRWV Meta loan and SPCX's Atlas lease all borrow on hyperscaler or lab paper. The Fed has now named the stack, and the Anthropic debut is its first public mark.
3. Sovereign-AI channel: PLTR × NBIS (new, opp #4).
4. Memory capex as a shared variable: 000660/SNDK/285A/DRAM revenue and AMAT/LRCX/KLAC/6857 orders. P&T6 back-end tools add to it.
5. Political ceiling: NDAA, Commerce remote access, BIS listing, Pax Silica allied list.

**Macro exposure:** FOMC minutes (19 Nov 06:00 AEDT) set the rate tape for NBIS's residual funding and the CRWV DDTL V hedge question (hedge deadline 16 Nov US). Scenario weights unchanged.

**Contrarian check deferred to `$retro` (after a price refresh):** NBIS at $113.90 vs a funding-quality beat; 000660 at ₩1,216,000 with an upward relational price lever; NVDA ~30% off peak on a multiple-only derate.

## Registry drift

- `.data/news_stories` 14–16 Nov (score ≥8): Huang/Nvidia legal and governance stories recur for a ninth day, Cerebras Q3 for three days, neocloud funding (NBIS, CRWV, Nscale) for three, and SK hynix capacity for two.
- **Proposed rows (user edits `_watchers.md`):**
  - `nvda-legal` (carried from 13 Nov): add Bessent OR "Entity List" OR Megaspeed OR Aperia → NVDA; expires 2027-06-30
  - `remote-access-rule` (carried; story recurred 14 Nov): ("remote access" OR RASA) AND (chips OR GPU) → NVDA / NBIS / CRWV
  - `pax-silica` (new): "Pax Silica" OR (allied AND "AI technologies" AND list) → AMAT / LRCX / KLAC / 6857 / NVDA; expires 2027-06-30
  - `nand-pricing` (new, folds the carried `nand-spot`): (Kioxia OR SanDisk OR NAND) AND (price OR pricing OR contract) → SNDK / 285A
  - `pltr-nbis` (new): Palantir AND Nebius → PLTR / NBIS
  - `anthropic-ipo` (carried; add SpaceX OR "compute deal"); `neocloud-oversight`, `euv-allocation`, `lab-self-provision`, `gpu-collateral-debt` (carried); `net-print` retire (carried)

## Coverage gaps

⚠️ Quartr unavailable. The blind-spot screen was skipped. Story-log proxy: Modine (Samsung reportedly in acquisition talks, scores 8–9) and Vertiv/UIG sit next to the carried AAON/Munters thermal census. Wah Lee ABF is carried from 13 Nov. None clears the ≥2-datapoint bar against a held thesis, so none is promoted.

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| Value Layer Monopoly §2 political ceiling | #1 | Second fire; the channel moved from licensing to distribution enforcement |
| [MC-6] bureaucratic entropy | #1 | Sixth consecutive NVDA fire; borderline decoration, held only to dated post-exit behaviour |
| Industry #9 inventory propagation | #1, #5 | Discriminates: receivables/channel on NVDA, spot→contract on NAND |
| [G-3] reflexivity / [G-7] ROIIC | #2 | Price-to-dilution loop now has a live price ($113.90) |
| Industry #17 / #3, L1 | #3 | The incumbent as the supply response; L1 under legal attack |
| [G-13] expectations | #3 | One use, down from four on 12 Nov |
| [G-12] cohorts | #4 | First fire in five scans; the software sleeve's blind spot finally has a lens |
| [G-9] concentration | #4 | Two Full names sharing a channel |
| Industry #7 | #5 | Units vs price phase |
| Never fired | [G-4] Perez, [G-14] Jevons, Automation & AI Readiness, [G-10] base rates (explicit) | [G-14] belongs on #2's disconfirm (rental prices up 49% m/m says demand is absorbing supply), but it was not load-bearing. NET is silent again |

## Catalyst skim (light; `_catalyst.md` 2026-11-15 + thesis Catalysts + briefs; no rebuild; UTC → AEDT)

| Date (AEDT) | Event | Book relevance |
|---|---|---|
| Passed (~15–16 Nov) | CBRS 180-day lock-up expired (60M+ shares; story log 15 Nov: stock 49% below the $185 IPO price) | Active thesis, not held |
| 18 Nov 03:00 | SNDK AGM (Quartr 766208, 16:00 UTC 17 Nov) | Low signal |
| **18 Nov 09:00** | **NVDA Q3 FY27** (17 Nov 22:00 UTC; Quartr 739383; FMP $2.47 / $108.85B), first call under Kress | Opps #1/#3; 000660 HIGH leg 1; NBIS/SPCX backstop language; 6857 read |
| 18–19 Nov | House GOP Huang/Megaspeed briefing (18 Nov US) | Opp #1 |
| 19 Nov 01:20 | NET at RBC TMT (18 Nov 14:20 UTC fireside) | Low |
| 19 Nov 06:00 | October FOMC minutes (18 Nov 19:00 UTC) | Opp #2 residual funding |
| 19 Nov 08:30 / 09:00 | PANW Q1 FY27 / PSTG Q3 FY27 (not held) | None |
| ~20 Nov (Thu US) | **Anthropic Nasdaq debut** ($70–78 range) | Opp #2; SPCX CSA; NVDA money map |
| 20 Nov 08:30 | INTU Q1 FY27; TTWO GTA VI launch 19 Nov US (not held) | None |
| 20 Nov US | SNDK 8-for-1 split-adjusted trading | Mechanical |
| ~21 Nov | KCS 1–20 Nov export print | 000660 cycle tell |
| By 26 Nov US | Huang closed-door House testimony | Opp #1 |
| Edge (week of 23 Nov) | Google A5X Vera Rubin GA | NVDA |

## Carry-forward (not re-ranked)

- **SPCX:** the Anthropic early-exit report is still unfiled; Colossus 2 filed 430 MW vs 300 MW grid sharpens the YE26 ≥2 GW nameplate definition; Cochise hearing 9 Dec. Fold into `$stress-test SPCX` after the Anthropic debut.
- **6857:** investor day still unfiled; triggers mis-scaled vs the 10k testers/yr target (stress test); `$transcript 6857 --event 782488` → `$deepen 6857`.
- **NET:** Q3 transcript and Triggers open since 6 Nov; zero notes again.
- **AMAT/LRCX/KLAC:** 13 Nov #4 (semicap as a second memory bet) stands; P&T6 back-end orders and Pax Silica are the new inputs; `$stress-test AMAT` still open.
- **CRWV:** DDTL V hedge deadline 16 Nov US and first 1.35x DSCR test ~30 Nov are the sector cost-of-capital tells.
- **MRVL / AEHR:** hold for 2 Dec; MediaTek v10 shortlist approaches MRVL LOW leg 2; AEHR stress test sev 2.

## Vs the 13 Nov scan

| Item | 13 Nov | Today |
|---|---|---|
| Live Portfolio 1W column | Quoted as current | **Withdrawn**: October data (table refreshed 10 Oct) |
| NBIS funding | #3 "answered" (100% prepay) | **Reversed**: deal-level only; programme needs ~$10–21B secured debt; CLOSE leg 3 touched |
| NVDA triggers | #2, drift 5/5, political ceiling | **Repeat** as #1, drift 4/5; channel moved to revenue quality (NCP chain, DSO, "goosed") |
| 000660 price | #1 relational discount points up | **Qualified**: P&T6 pull-in plus antitrust are the counterweights |
| Semicap as memory bet | #4 | Carry-forward |
| SPCX Anthropic exit | #5 | Carry-forward, still unfiled |
| PLTR | Carry, zero notes | **Promoted** to #4 via the NBIS link and the bookings stress test |
