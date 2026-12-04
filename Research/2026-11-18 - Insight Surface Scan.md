---
date: 2026-11-18
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-11-18 (section-targeted, unscoped, active-book focus, incremental vs 17 Nov)

## Thesis Delta

Two Research notes have been filed since [[Research/2026-11-17 - Insight Surface Scan]] (19:08 AEDT 17 Nov): the Semi Doped 17 Nov daily update and the Google TPU 8i/8TX episode, both propagated in sync-2026-11-18-134005 (NVDA drift 4/5). **The NVDA Q3 FY27 print is not in the vault.** The call was 18 Nov 09:00 AEDT. No Research note covers it, and [[Daily Intel/2026-11-18 - News Brief]] (built 10:16 AEDT from pre-print sources) still tags it "T+1". This scan therefore scores nothing against Q3 numbers and quotes none. The 18 Nov Daily Intel triage has not run, so every brief item below is **unfiled** and carries the brief's own sourcing caveats.

Three things changed since yesterday's scan.

1. **The PLTR contagion leg has its second allied rejection.** The brief reports Germany left Palantir off the shortlist for a military AI integration platform deploying from 2027. An unnamed source says alternatives cover ~80% of required functionality within a year. The Netherlands, already a user, wants a European alternative within two years; France targets first Arcadia contracts before year-end. MEDIUM (d) asks for "a second allied-government sovereignty rejection … in the same two quarters" as the UK exit. The UK exit was decided 16 Nov ([[Research/2026-11-16 - PLTR - Ministers to End NHS FDP Contract in 2029 After Two-Year Extension - news]]). Two days later, the second leg has a candidate. The first leg ("NHS Feb-2027 break-clause executes") is obsolete per the 17 Nov sync flag, so the trigger cannot fire as written even though its substance has.
2. **NVDA's "where is revenue booked" question now has a size.** The FT reports Nvidia stopped disclosing its Singapore unit in 2025, when revenue booked there rose 72% to **$104B, nearly half of global revenue**. The same brief reports the first financing casualty of the remote-access IFR: a **$480M loan to Aolani Cloud** (Nvidia chips, Malaysian site, ByteDance remote access) stalled, with five lenders discussing withdrawal. The 17 Nov Semi Doped note says SemiAnalysis cut 2028 accelerator spend 28% and 2030 40%, citing "tighter financing for projects without a hyperscaler", and put most of the cut on Nvidia ([[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]). The IFR ([[Research/2026-11-16 - NVDA NBIS 000660 MRVL - US Commerce Rule Restricts Remote Access to Advanced AI Chips Five Diversion Hubs - news]]) now runs through lenders, not only licences.
3. **The Rubin-slip premise behind 17 Nov #1 is contested.** DigiTimes cites ODMs saying the Vera Rubin rollout is **on track for 1Q27**, and ASUS says it is ramping NVL72 shipments **in Q4** (both headline-only). Rubin NVL72 took six of seven MLPerf Training v6.1 benchmarks. LS Securities has SK hynix HBM4 revenue passing HBM3E **in Q4**, LTAs with **14 customers covering more than half of 2027–28 capacity**, and requested volume at ~2× supply (analyst estimates). Against that, an X post attributes to SemiAnalysis a **30% cut to 2028 HBM demand** (unverified). The 000660 re-dating action stands; the "SK's own HBM4 output is the shortfall" reading loses ground.

No conviction or status changes. Drift is flagged only.

## Summary

**ACTIONABLE: yes, narrowly.** #1 is genuinely new and touches a Full position. #2 is a carry with a new sized datapoint and a new transmission channel. #3 partly reverses yesterday's 000660 premise. #4–#5 are carries. Book scope comes from the Live Portfolio Holdings table: 15 rows. PLTR and NBIS are Full; 000660 High; NVDA and SPCX Medium; the rest Low. DRAM ETF has no thesis. **Prices are still stale**: `Last refreshed: 2026-10-10 14:22`. The brief puts NVDA at $155.46–156.14 (16–17 Nov close) against $229.28 in the table, about −32%, so table multiples and weights are unusable. `_followups.md` Open stood at **117** before this run (soft cap 50); this run updated three existing entries and added none. Quartr MCP is not available in this run, so the conference census and coverage screen were skipped.

| # | Opportunity | Book names | Status vs 17-11 | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | PLTR: Germany shortlist exclusion + Dutch replacement goal = the second allied rejection MEDIUM (d) waits for, but (d) is unfireable as written | PLTR (Full), NBIS (Full) | **NEW** (17-11 #4 named this exact falsifier) | High | `$ingest` the Germany report (verify) → `$deepen PLTR` Triggers (re-key MEDIUM (d) to 16 Nov UK decision + this) | France Arcadia awards "before year-end" |
| 2 | NVDA: the print is unfiled; Singapore $104B booking (~50% of revenue) + Aolani loan freeze turn the revenue-quality checklist into a lender test | NVDA (Medium), NBIS, SPCX | CARRY, **new size + channel** | High | `$ingest` Q3 primary → `$transcript NVDA --event 739383`; then `$deepen NVDA` Triggers (still absent) | Now; Bessent window ~25–26 Nov; House 1–2 Dec |
| 3 | 000660: Rubin "on track 1Q27" + LS LTA cover weaken the "SK's own HBM4 is short" reading; re-dating still needed | 000660, DRAM, 6857, NVDA | **Partial reversal** of 17-11 #1 | Medium | `$deepen 000660` Triggers (re-date to Rubin 1Q27 shipping; keep supplier-attribution leg) | KCS 1–20 Nov print ~21 Nov |
| 4 | SNDK/285A: NAND wafer spot $14.30 (−12% w/w, −32% QoQ) attributed to BofA; still no Triggers | SNDK, 285A | CARRY (strengthened, not new) | Medium | `$deepen SNDK` + `$deepen 285A` Triggers | SNDK split-adjusted trading 20 Nov US |
| 5 | Neocloud financing splits by sponsor: CRWV $8.5B debt closes while Aolani freezes and Oracle-linked loans quote ~85c (unverified) | NBIS (Full), SPCX | CARRY + new contrast | Medium | Fold into `$stress-test NBIS` (prepay-funded vs unsponsored) | CRWV DSCR test ~30 Nov |

## Opportunities (ranked)

| # | Topic | Why now | Vault connection (≥2 notes) | Model trigger | Falsifier | Priced-in check | Expected impact | Suggested approach |
|---|---|---|---|---|---|---|---|---|
| 1 | PLTR European sovereignty contagion | Brief 18 Nov: Germany shortlist excludes PLTR; Netherlands wants alternative in two years; France Arcadia awards before year-end | NHS 2029 exit note (16 Nov: over-dependence, UK suppliers, multi-vendor template) + PLTR thesis Conviction Triggers MEDIUM (d) (two-quarter contagion test) + PLTR Log 17 Nov (sync flag: (d) first leg obsolete) + 2026-10-23 Maven note (Germany/France declined Maven on data access) + 15 Nov stress test (sev 3; TCV +6%) | Value Layer Monopoly §2 political/geopolitical ceiling; [G-12] cohorts (logo-level retention) | Germany's shortlist is published with Palantir on it, or the report is denied; or Netherlands renews on a multi-year term | Partially priced: market prices US commercial growth (+148% Q3), treats Europe as small. ~131× NTM per the stale table, so the multiple is not a cushion | High (Full position; process trigger) | Ingest the IBTimes report and a second outlet; quantify Europe government revenue from the Q3 filing; re-key MEDIUM (d) so a second exit can fire without the dead NHS-clause leg |
| 2 | NVDA booking geography and lender transmission | FT Singapore $104B; Aolani $480M freeze; DOJ confirms Megaspeed criminal lead; print unfiled | Semi Doped 17 Nov (SemiAnalysis −28%/−40%, financing-driven, Nvidia-weighted; >1.5 GW restricted GPUs in China, unconfirmed) + IFR note 16 Nov (five diversion hubs) + 51% non-China floor note (6 Nov) + $530B guarantees note (16 Nov) | Industry #16 bifurcation; [G-13] expectations; Value Layer Monopoly §2 | Q3 filing shows APAC/Singapore billings flat or up with no deferrals, and Aolani financing closes compliant | Partially priced: stock ~−35% from 6 Oct record (brief); market prices governance, not lender-side demand conversion | High | Ingest the 10-Q/CFO commentary first; extract billing-by-location, purchase obligations, H200 inventory, guarantees; then write Triggers |
| 3 | 000660 Rubin timing vs supplier attribution | DigiTimes ODMs 1Q27; ASUS Q4 ramp; LS LTA cover | 16 Nov Rubin-slip note (H1 2027, HBM4 bottleneck) + Counterpoint 16 Nov (Samsung HBM4 well received, 2027 lead) + Semi Doped 17 Nov (record KRW 88.16T Korean capex) + 000660 Triggers (HIGH leg 1 Q3 2026; LOW Q3–Q4 2026 windows) | Industry #8 bottleneck migration; Industry #10 anchor customer; [G-10] base rates | Nvidia names Samsung as primary Rubin HBM4 supplier, or Rubin first shipments slip past 1Q27 | Partially priced: KRW 1.68M in table is stale; brief notes SK −4.3% into the print | Medium | Re-date legs to Rubin shipping quarters; keep an attribution leg; drop the "slip = SK supply failure" inference unless a second source names SK yield |
| 4 | NAND repricing | BofA 512Gb spot $14.30, Q1 −5–10% (X attribution) | BofA 16 Nov note + Semi Doped 17 Nov (spot −20% two weeks, YMTC supply) + SNDK/285A theses (no Triggers) | Industry #9 inventory propagation | SNDK or Kioxia guides Q1 contract ASP flat-to-up | Partially priced: SNDK −8% / 285A −9.3% 1W in stale table | Medium | Shared contract-ASP trigger for both names |
| 5 | Sponsor-split neocloud credit | CRWV $8.5B debt; Aolani; Oracle loans ~85c | Semi Doped 17 Nov (financing for non-hyperscaler projects) + 15 Nov Fed $3tn off-B/S note + NBIS Q3 prepay model (13 Nov triage) | Industry #10 anchor customer | NBIS raises next tranche at or inside CRWV's spread without prepay | Consensus on "AI credit tightening"; non-consensus on which neoclouds sit on the right side | Medium | Add a sponsor-quality branch to the next NBIS stress test |

## Supply chain and correlation

| Shock | Names hit | Direction |
|---|---|---|
| IFR enforced through lenders (Aolani pattern repeats) | NVDA, NBIS (SEA capacity), SPCX, 000660 | Negative demand conversion |
| Second European sovereignty exit confirmed | PLTR, NBIS (sovereign stack) | Negative PLTR / ambiguous NBIS |
| Rubin ships 1Q27 on time | NVDA, 000660, 6857, MRVL | Positive; restores 000660 trigger windows |
| NAND contract follows spot | SNDK, 285A, DRAM ETF, LRCX NAND WFE | Negative |

## Macro exposure

Trump–Xi meeting Thursday (brief) sits on the NVDA China-sales question; the White House distinguished Hopper H200 sales from Blackwell/Rubin remote access. FOMC October minutes (19 Nov 06:00 AEDT) hit NBIS and PLTR duration. No new macro note filed today.

## Research freshness and attention

| Signal | Read |
|---|---|
| Most attention (7d) | NVDA, NBIS, 000660 |
| Under-attended Full position | PLTR: one news note since the 15 Nov stress test, now carrying the only new trigger-relevant item |
| Decay | NET, AEHR, KLAC: no new linked research this week; AEHR −21.1% 1W (stale table) unexplained in vault |
| Missing Triggers | NVDA, SNDK, 285A |

`→ Run $retro 1W` for the price-vs-narrative gap; the stale table makes this scan's attention ranking the only price-free view.

## Registry drift

Story log `.data/news_stories/2026-11-18-1016.json` exists; full 30-day aggregation not run this pass. Candidate missing watcher: **pltr-eu-sovereignty** (Germany/Netherlands/France defence AI platforms → [[Theses/PLTR - Palantir]]). Proposal only.

## Coverage gaps

⚠️ Quartr unavailable. The blind-spot screen was skipped.

## Catalyst skim (light; `_catalyst.md` 2026-11-15 + 18 Nov brief; no rebuild; UTC → AEDT)

| Date (AEDT) | Event | Book relevance |
|---|---|---|
| 18 Nov 09:00 (done) | NVDA Q3 FY27, first call under Kress | **Unfiled**; Opps #2, #3 |
| 19 Nov 06:00 | October FOMC minutes | NBIS, PLTR duration |
| 19 Nov 01:20 | NET at RBC TMT | Low |
| ~20 Nov | Trump–Xi meeting ("Thursday" per brief) | NVDA China, H200 |
| 20 Nov US | SNDK 8-for-1 split-adjusted trading | Mechanical; Opp #4 |
| ~21 Nov | KCS 1–20 Nov export print | 000660 / DRAM |
| ~25–26 Nov | Bessent 10-day export-compliance window | Opp #2 |
| ~30 Nov | CRWV first 1.35× DSCR test | NBIS, SPCX cost of capital; Opp #5 |
| 2 Dec 06:00 / 08:30 | NVDA GTC Washington; MRVL Q3 (1 Dec US) | NVDA product; MRVL custom-silicon leg |
| 1–2 Dec US | Huang before three House committees; Teter 2 Dec (brief) | Opp #2 |

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| Value Layer Monopoly §2 political | #1, #2 | Third consecutive scan on both a software and a hardware name; still discriminating because the mechanisms differ (procurement vs export law) |
| Industry #16 bifurcation | #2 | First fire in recent scans; the IFR is building a parallel SEA market |
| Industry #10 anchor customer | #3, #5 | Discriminates (supplier vs neocloud sponsor) |
| Industry #8 / #9 | #3 / #4 | Unchanged |
| [G-12] cohorts | #1 | Logo-level retention, second fire |
| [G-10] / [G-13] | #3 / #2 | Base-rate check on ramp-slip rumours; expectations read |
| Never fired | [G-4] Perez, [G-14] Jevons, [G-7] ROIIC, Automation & AI Readiness, Management & Culture | Management & Culture should be load-bearing on NVDA's interim-CEO regime and was not; flag for the post-print `$deepen NVDA` |

**Disconfirming check (READING PROTOCOL).** #1, #2 and #5 lean bearish. Arguing the other side: the Germany report is single-outlet with an unnamed source, and Palantir's thesis already held Germany as a non-customer on Maven, so the revenue at risk may be nil; the Netherlands goal is two years out. On NVDA, the FT says nothing about where chips were used, and Aolani says it is working toward compliant delivery. On 000660, #3 is the bullish counterweight to yesterday's bearish read; treat both as timing hygiene, not a share call.

## Vs the 17 Nov scan

| Item | 17 Nov | Today |
|---|---|---|
| PLTR | #4, "second allied rejection inside two quarters" named as falsifier | **Promoted to #1**: candidate second rejection (Germany) |
| NVDA | #2, pre-call checklist | Carry; print unfiled; Singapore $104B + Aolani added |
| 000660 | #1, triggers unscoreable; HBM4 shortfall maybe SK's | **Partly reversed**: Rubin 1Q27 on track (ODMs), LS LTA cover |
| SNDK/285A | #3 | Carry; spot $14.30 |
| NBIS | #5, IFR operator KYC | Carry; sponsor-split credit contrast |
| Live Portfolio staleness | Flagged | **Still stale** (10 Oct); NVDA table price ~32% above brief close |
