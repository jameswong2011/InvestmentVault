---
date: 2026-11-13
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-11-13 (section-targeted, unscoped, active-book focus, incremental vs 12 Nov)

## Thesis Delta

Twelve Research notes landed after [[Research/2026-11-12 - Insight Surface Scan]], all propagated by sync-2026-11-13-133256 (three Huang deep-dives) and sync-2026-11-13-170111 (nine Daily Intel notes), with `$graph` at 1,047 notes / 4,170 edges. By filename ticker: NVDA 9, 000660 7, NBIS 4, AMAT/LRCX/KLAC/285A/DRAM/CRWV/AMD 3 each, SNDK/AVGO 2. Huang's resignation is now company-confirmed (CEO and director, Kress interim CEO while staying CFO, Harvey C. Jones first independent Chair), NBIS and AMAT have printed, and NVDA sits at 5/5 headwinds at today's sync with still no `## Conviction Triggers`. No `$brief`, `$stress-test`, `$transcript` or `$deepen` output has landed since 9 Nov, so the pre-print windows for NBIS and AMAT closed unrun; the NVDA window (18 Nov 09:00 AEDT) is the last one open.

Four things changed since the last scan.

1. **The 12 Nov 000660 read reverses on price.** Yesterday's #3 said SK hynix had lost both its speed and its yield premium, so the 2027 renewal was a cost negotiation it would lose. SemiAnalysis now puts Nvidia's 2027 HBM4 price at ~$3.0–3.3/Gb against ~$3.7–4.1/Gb for other Tier 1 buyers [1×, est.], a ~19% discount it attributes to Huang's CEO-to-CEO relationship ([[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]]). If the discount was personal, the largest single price lever on SK hynix's book now points up, and the thesis LOW leg (realised HBM price −10% YoY) cannot score it.
2. **The NBIS short-term question got its answer, and the answer moves the risk elsewhere.** The 12 Nov falsifier asked whether NBIS signs ≥2-year terms at ≥$35M/MW. Q3 signed $12B at ~$25M/MW with prepayments covering 100% of capex and a 19-month payback ([[Research/2026-11-12 - NBIS - Nebius Signs 12bn Q3 Deals Prepayments Cover 100pct of Capex Microsoft Vineland Delay - news]]): NBIS is selling term at the top of the term band, not renting the short-term premium, so 12 Nov #1 is falsified as an NBIS risk. What replaces it is the CFO's own statement that the prepay share is a dial turned by capital-market terms, landing in the same week the 'Jensen put' under neocloud credit became founder-dependent.
3. **The political ceiling on NVDA now has three independent channels.** Congress (Mast's NDAA bills, filed), DOJ (Semafor: antitrust plus Megaspeed and Supermicro probes, story log 13 Nov score 9, unfiled) and Commerce (remote-access rule being finalised, story log score 9, unfiled). SemiAnalysis reads the exit as removing the main opponent of the Remote Access Security Act.
4. **AMAT's beat says the semicap sleeve is now a memory bet.** DRAM rose to 33% of Semiconductor Systems (~$2.6B, about double YoY) while China fell to 25%, and the guide implies +6.6% q/q against Q4's ~+14% ([[Research/2026-11-12 - AMAT LRCX KLAC 000660 285A - Applied Materials Q4 FY26 Record 10p41B DRAM 33pct China 25pct Q1 Guide 11p1B - earnings]]).

No conviction or status changes. NVDA drift is flagged only.

## Summary

**ACTIONABLE: yes.** #1 (000660 relationship discount) and #3 (NBIS prepay dial vs a weaker Jensen put) are new connections built from today's notes; #2 (NVDA, drift 5/5, three-channel political ceiling) is the carry with the hardest deadline; #4 (semicap as a second memory bet) and #5 (SPCX, Anthropic early-exit report) are carries with new datapoints. Book scope comes from the Live Portfolio Holdings table: 15 rows (DRAM has no thesis), weights unchanged (PLTR and NBIS Full; 000660 High; NVDA and SPCX Medium; the rest Low). `_followups.md` Open stood at **117** before this run (soft cap 50). Quartr MCP is not available in this run, so the conference census was skipped.

| # | Opportunity | Book names | Status vs 12-11 | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | Nvidia's ~19% HBM4 discount was Huang's; without him the 2028 renewal pressure on SK hynix points up, against Samsung's H1 2027 HBM4E as Nvidia's institutional lever | 000660 (High), DRAM, NVDA | **REVERSED** (12-11 #3 read price down) | High | `$stress-test 000660` with a relationship-discount branch; score at the NVDA call | NVDA 18 Nov 09:00 |
| 2 | NVDA: 5/5 drift, first interim-CEO print, political ceiling on three channels, still no Triggers | NVDA (+000660, NBIS, SPCX) | CARRY + **NEW** DOJ antitrust / Commerce rule (unfiled) | High | `$deepen NVDA` Triggers → `$transcript NVDA --event 739383`; `$ingest` Semafor DOJ | NVDA 18 Nov 09:00 |
| 3 | NBIS: funding answered (100% prepay, $25M/MW term), so the edge is now a dial on capital-market terms while the Jensen put weakens; HIGH ARR leg retired | NBIS (Full), CRWV read, PLTR (customer) | **NEW** connection; 12-11 #1 falsified as an NBIS risk | High | `$deepen NBIS` Triggers (replace the ARR leg) → `$stress-test NBIS` | Before FOMC minutes 19 Nov 06:00 |
| 4 | AMAT growth is memory-led and ex-China while the NDAA legislates the China offset away: the WFE sleeve is a second memory bet | AMAT, LRCX, KLAC, 000660, SNDK, 285A | CARRY (11-02 hedge thread) + print | Medium | `$stress-test AMAT` (memory-capex-pause + statutory-China branches); `$ingest` LRCX $25B buyback | None hard; KCS 1–20 Nov ~21 Nov |
| 5 | SPCX: report that Anthropic may exit the SpaceX compute deal early lands a week before Anthropic prices | SPCX (Medium), NVDA | CARRY (SPCX stress-test) + unfiled datapoint | Medium | `$ingest` primary → `$stress-test SPCX` | Anthropic pricing ~19–20 Nov |

## Opportunities (ranked)

### 1. 000660: the Nvidia discount was relational, so the price question flips (REVERSED vs 12 Nov #3)

- **Topic:** Decompose SK hynix's Nvidia HBM pricing into a structural part (Nvidia's volume and dual-source leverage, which survives Huang) and a relational part (the ~19% gap to other Tier 1 buyers SemiAnalysis attributes to Huang), and test which way the 2028 renewal moves with Samsung's HBM4E pledged for H1 2027.
- **Why now:** Huang's exit is company-confirmed; the 18 Nov AEDT call is the first under Kress (CFO when the existing terms were set) and the only print that can show Rubin HBM allocation (HIGH leg 1, SKH ≥60%) before Q4 results on 28 Jan 2027.
- **Vault connection:**
  1. [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]]: 2027 HBM4 ~$3.0–3.3/Gb to Nvidia vs ~$3.7–4.1/Gb to other Tier 1 [1×, est.]; >70% of 2028 capacity could go non-Nvidia.
  2. [[Theses/000660 - SK Hynix]] Catalysts and the 2026-10-28 earnings line: LTAs cover >50% of 2027–28 capacity and 2027 HBM prices are already finalised, so any relational unwind lands on 2028 pricing and on the unsigned half, not on 2027.
  3. [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]]: Samsung HBM4E mass production pledged for H1 2027; the story log's unfiled 'Samsung advances HBM packaging plant by one year' (score 8) is unreconciled with Onyang's June 2028 start.
  4. [[Sectors/DRAM & HBM Memory]] heuristic #11 ('sold out' is a contract-structure claim; SK ~50% LTA vs Samsung 60–70%) and the 10-26 unverified Samsung ladder ($4.50/Gb ask vs SK's ~$3.60–3.80) carried in `_followups.md`: the non-Nvidia market already clears ~20% above Nvidia's rate.
- **Model trigger:** Industry #10 (the anchor binary, read in reverse: the anchor's bargaining power was a person, not a contract), L1 (contracted markets favour pricing discipline), [G-13] (the mispriced variable is the 2028 Nvidia price, not share). Three lenses agree the price risk is now upward, which is the cue to argue the other side: Kress was CFO when the current terms were set, so the discount may be institutional procurement leverage rather than friendship; Samsung at ~80% golden yield plus an H1 2027 HBM4E pledge gives Nvidia a credible walk-away it did not have in 2024; and SemiAnalysis's own '70% non-Nvidia by 2028' means SK may be bargaining over a shrinking share of the bigger customer.
- **Falsifier:** Nvidia's 18 Nov call or SK hynix's January print shows 2028 Nvidia HBM pricing set flat-to-down vs 2027, or Samsung's Rubin HBM4 allocation is disclosed above 30% (thesis Risk #1).
- **Priced-in check:** Genuinely non-consensus on direction. The sector heuristics carry share loss (consensus since late October) and a margin reset (LS ~80%→~60% 2027 HBM OPM); none carries a relational discount on the Nvidia tranche. 000660 is −8.7% 1W and 4.7x NTM P/E in the Holdings table.
- **Expected impact:** High (High weight; the LOW leg is one-directional and would miss an upward price reset).
- **Suggested approach:** `$stress-test 000660` (open since October) adding branch (m): Nvidia relationship-discount unwind at 2028 renewal vs Samsung HBM4E leverage, alongside the NVHBM, yield-parity and capital-return branches; score it on the 18 Nov call. `$ingest` a primary for the Samsung packaging-plant acceleration to reconcile it with Onyang.

### 2. NVDA: drift 5/5 into the first interim-CEO print, with the political ceiling now on three channels (CARRY + new datapoints)

- **Topic:** Write NVDA's missing `## Conviction Triggers` before 18 Nov 09:00 AEDT, with legs the post-Huang evidence can actually score: political/legal (statute, DOJ scope, remote-access rule), supply priority (HBM/CoWoS terms at renewal), credit-backstop policy (extend vs buy back), Rubin volume.
- **Why now:** NVDA Q3 FY27 at 18 Nov 09:00 AEDT (FMP $2.47 / $108.8B), the House GOP briefing the day after, Anthropic pricing ~19–20 Nov. Today's sync recorded five headwinds and no trigger can fire because none exists.
- **Vault connection:** [[Research/2026-11-12 - NVDA AMAT LRCX KLAC 000660 - House Foreign Affairs Chair Mast Chips Restrictions Defense Bill Likely - news]] (three bills 'very likely' in the NDAA, tied explicitly to the Huang affair) + [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]] (exit clears RASA's main opponent; >70% of 2028 capacity non-Nvidia [1×]) + [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]] ('platform stability' as a procurement diversification reason) + [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]] (China +148% unexplained) + story log 13 Nov, unfiled: Semafor's DOJ antitrust, Megaspeed and Supermicro probes; Commerce's remote-access rule and Chosun's seven-nation widening; Reuters on Chinese AI firms rushing to secure Nvidia capacity before curbs.
- **Model trigger:** Value Layer Monopoly §2 political/geopolitical ceiling (first fire in five scans: the binding limit is political, and antitrust is the first non-China channel), Management & Culture [MC-6] (bureaucratic entropy is the base rate once the founder leaves; Semi Doped's thin-bench read) with the § 4 halo guard applied: Huang's reputation is consensus, so the lens only pays on dated post-exit behaviour. Disconfirm: The Next Platform's '2027 locked' (Rubin/Feynman sold out), the Q3 guide already excludes China DC compute, the DOJ antitrust item is one source and headline-only, and a Reuters-reported rush by Chinese buyers is near-term demand, not a cut.
- **Falsifier:** The call reaffirms the outlook with Rubin volume language, guides Q4 at or above consensus, and states credit-support policy unchanged; and no second source confirms an antitrust probe within two weeks.
- **Priced-in check:** Partially priced. The key-person event is priced (−4%/−6% then rebound; −2.0% 1W; 48.8x NTM on −1.1% CFY revenue growth). Supply-priority loss, backstop withdrawal and antitrust are absent from the compute sector heuristics.
- **Expected impact:** High (Medium weight, High conviction, drift 5/5, zero falsifiers on file).
- **Suggested approach:** `$deepen NVDA` Conviction Triggers: (a) DOJ action naming Nvidia conduct, or NDAA licence review enacted → LOW; (b) 2028 HBM/CoWoS terms disclosed above peers or Nvidia losing CoWoS priority → LOW; (c) credit-support exposure cut while buybacks rise (Risk 11 sign flip) → watch, not LOW; (d) Rubin volume vs CoWoS/HBM4 supply → HIGH. `$ingest` the Semafor DOJ piece as a primary. `$transcript NVDA --event 739383` on the call. `$conviction-audit NVDA` only if the user wants the 5/5 drift scored before the print.

### 3. NBIS: funding is answered, so the edge becomes a dial on capital-market terms just as the Jensen put weakens (NEW)

- **Topic:** Re-anchor NBIS's triggers on what Q3 showed (prepay coverage, $/MW, payback) and on what it did not (energised MW), and test whether a more conservative post-Huang Nvidia strengthens or weakens NBIS's ability to keep demanding 100% prepay.
- **Why now:** NBIS fell ~16% on the print (−9.0% 1W) on capex, not funding; HIGH leg 2 (≥$8B exit ARR) lost its metric when ARR was retired after '>$7B by February'; FOMC minutes (19 Nov 06:00 AEDT) are the next read on the ~$6–11B FY27 residual's cost.
- **Vault connection:**
  1. [[Research/2026-11-12 - NBIS - Nebius Signs 12bn Q3 Deals Prepayments Cover 100pct of Capex Microsoft Vineland Delay - news]]: $12B TCV at ~$25M/MW, 100% prepay (Q2 50–60%), 19-month payback; FY27 $40–45B capex 75–85% via prepay plus ABF; CFO: 'if the terms in the capital market are not attractive, we can allocate more capacity to the long-term contracts'.
  2. [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]: FY26 capex ~$27B vs the thesis's $20–25B; $5.75B debt with no GPU collateral mentioned; first enterprise multiyear deals (Databricks, Datadog, Palantir, Snowflake).
  3. [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]] and [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]]: the 'Jensen put' (~$36B take-or-pay floors under neocloud capacity [1×]) is founder-dependent; a successor favouring buybacks tightens funding for backstopped operators (SEMIVISION names CoreWeave).
  4. [[Sectors/Neoclouds & GPU-as-a-Service]] heuristics #17 (prepay becomes rationed buyer credit) and #19 (prepay >100% moves the risk to delivery), plus the unfiled story-log items 'CoreWeave raised prices 35% in a single quarter' and 'CoreWeave targets $9B in prepayments'.
- **Model trigger:** [G-7] (a 19-month payback on customer cash is the highest ROIIC in the sector only while buyers keep lending), [G-3] reflexivity (a −16% print raises the equity cost of the residual the prepay does not cover). Disconfirm: buyer scarcity that lets NBIS ask for 100% prepay exists independently of Nvidia; CRWV pricing up 35% and B200 rentals up sharply say prompt capacity is short, so the dial may stay where NBIS wants it whatever Nvidia does.
- **Falsifier:** New-deal prepay coverage falls below 75% at Q4 while the residual is filled with GPU-collateralised debt (the CLOSE wording), or energised MW is still undisclosed at FY26 results.
- **Priced-in check:** Partially priced. The tape priced capex and dilution (−16%); the vault's heuristic #19 already says the risk moved to delivery. Whether Nvidia's backstop retreat helps prepay-funded NBIS relative to backstopped peers is not in any heuristic.
- **Expected impact:** High (Full weight; HIGH leg 2 is unmeasurable and HIGH leg 1 untestable without MW).
- **Suggested approach:** `$deepen NBIS` Conviction Triggers: replace the ARR leg with energised MW and new-deal prepay coverage (≥75% HIGH support, <50% LOW), name the residual-funding instrument for the CLOSE leg, and add a remote-access-rule branch (capacity sold to Chinese customers, none disclosed). Then `$stress-test NBIS` with the open branches (i)–(l) plus (m) Nvidia backstop withdrawal.

### 4. Semicap: the hedge is now a second memory bet, and the China offset is being legislated away (CARRY + print)

- **Topic:** Test whether AMAT/LRCX/KLAC still diversify the memory sleeve when AMAT's growth is DRAM-led, ex-China, and decelerating sequentially.
- **Why now:** AMAT printed; LRCX answered a −16% week with a $25B buyback (story log, unfiled); the NDAA conference decides the equipment bill.
- **Vault connection:** [[Research/2026-11-12 - AMAT LRCX KLAC 000660 285A - Applied Materials Q4 FY26 Record 10p41B DRAM 33pct China 25pct Q1 Guide 11p1B - earnings]] (DRAM 33% / ~$2.6B, flash 9%, foundry-logic 58% from 66%, China 25% from 29%, guide +6.6% q/q) + [[Research/2026-11-12 - NVDA AMAT LRCX KLAC 000660 - House Foreign Affairs Chair Mast Chips Restrictions Defense Bill Likely - news]] (allied matching of tool rules; 000660 Wuxi/Dalian exposure if service at foreign-owned China fabs is reached) + [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]] (raise funds mostly domestic tools) + [[Theses/000660 - SK Hynix]] Log 13 Nov (AMAT DRAM tools 'add to the 2028 supply-response risk').
- **Model trigger:** Industry #19 (orders are not demand), Industry #3 (capital cycle), L2 (WFE structurally non-cyclical). L1 and L2 now lean on the same variable, memory capex, so their agreement is the disconfirm cue: if memory makers pause in 2028, both sleeves fall together. Counter: BofA's TSMC 2027 capex ~$90B (story log, unfiled) is an independent logic leg that could pull foundry/logic share back up.
- **Falsifier:** AMAT's Q1 FY27 print shows foundry/logic back above ~62% of systems with DRAM flat, or the NDAA conference strips the equipment bill.
- **Priced-in check:** Partially priced. The semicap heuristics treat China as discounted (~31x AMAT) and the sleeve de-rated 15–16% in a week; memory concentration of semicap growth is not in the heuristics.
- **Expected impact:** Medium (Low weights, High conviction on all three).
- **Suggested approach:** `$stress-test AMAT` with memory-capex-pause (2028) and statutory-China branches; `$ingest` the LRCX buyback release; LRCX CLOSE basis stays flag-only.

### 5. SPCX: an early-exit report on the Anthropic compute deal, one week before Anthropic prices (CARRY + unfiled datapoint)

- **Topic:** Establish whether SpaceX's Anthropic compute paper is take-or-pay or delivery-conditional before the IPO prices.
- **Why now:** Story log 13 Nov (score 8, unfiled): 'Anthropic may exit SpaceX AI compute deal early, Musk says the opposite'; Anthropic prices ~19–20 Nov AEDT.
- **Vault connection:** [[Research/2026-11-11 - NBIS CRWV NVDA - Anthropic 34p9B Lambda Computing Deal Now Open to Termination - news]] (supplier-conditional lab paper becomes terminable on a missed milestone) + [[Sectors/Neoclouds & GPU-as-a-Service]] heuristic #18 (hyperscaler floors are take-or-pay; neocloud paper accrues on delivery) + the 10-21 surface tenant-seniority question resolved 10-27 as 'cancellable' ([[Theses/SPCX - SpaceX]] §Outstanding Questions) + SPCX Log 13 Nov (SpaceX is the one top-seven Nvidia customer not building its own XPU).
- **Model trigger:** Industry #10 (anchor binary). Disconfirm: Anthropic's $58–64B raise improves its ability to honour paper, and Colossus capacity is scarce prompt compute.
- **Falsifier:** The pricing S-1/A shows the SpaceX commitment as a non-cancellable minimum, or an extension is announced.
- **Priced-in check:** Partially priced (SPCX +2.3% 1W; 1806x NTM P/E makes the multiple insensitive to one contract, the cash plan is not).
- **Expected impact:** Medium.
- **Suggested approach:** `$ingest` the primary; fold into the open `$stress-test SPCX` (CSA windows Jan/Mar 2027, Google–TeraWulf backstop contrast).

## Blind Spots & Attention

| Gap | Evidence | Why it matters |
|---|---|---|
| DOJ antitrust + Megaspeed + Supermicro probes (Semafor) | Story log 13 Nov, score 9; zero notes | Opp #2; first non-China legal channel |
| Commerce remote-access rule; seven-nation widening | Story log 13 Nov, scores 9 and 8 | Opps #2/#3; neocloud capacity sold to Chinese firms |
| Chinese AI firms rushing for Nvidia capacity (Reuters) | Story log, score 8 | Opp #2; pull-forward that a rule would cut |
| Samsung HBM packaging plant 'advanced one year' | Story log, score 8; conflicts with Onyang June 2028 | Opp #1; DRAM heuristic #12 clock |
| SK hynix Q4 DRAM bits guided up mid-20% | Story log, score 8 | 000660 volume leg |
| LRCX $25B buyback | Story log, score 8 | Opp #4 |
| Anthropic early exit from SpaceX deal | Story log, score 8 | Opp #5 |
| Anthropic S-1/A Q3 swing (carried) | Unfiled since 12 Nov | Lab demand quality |
| 6857 investor day (12 Nov) | Still unfiled | Carry |
| NVDA / SNDK / 285A / NET without Conviction Triggers | Re-confirmed | Opp #2; carries |
| `_followups.md` Open > 50 | **117** | ⚠️ Backlog; review, do not auto-drop |

**Research velocity (since 12 Nov scan):** NVDA 9, 000660 7, NBIS 4, AMAT/LRCX/KLAC/285A/DRAM/CRWV/AMD 3, SNDK/AVGO 2. Held names with zero new notes: **PLTR (Full)**, NET, 6857, AEHR, MRVL, SPCX. PLTR's only touch is a Nebius customer line; `$transcript PLTR` has been open since 6 Nov.

**Attention vs conviction:** Nine of twelve notes carry NVDA, three of them deep-dives on one event; the six held names with no new note include a Full position. 000660 (High weight) took seven notes as a secondary ticker and has the one genuinely reversed read in this scan.

**Supply-chain correlation (updated):**
1. Founder-mediated terms: the Huang exit touches NVDA supply priority, 000660 pricing, NBIS/CRWV credit and AMD/AVGO supply access through one event. New lead factor.
2. Memory capex as a shared variable: 000660/SNDK/285A/DRAM revenue and AMAT/LRCX/KLAC orders (opp #4).
3. Two-lab demand quality (carried; NBIS's Q3 diversified into enterprise, which weakens this factor for NBIS specifically).
4. Political ceiling: NDAA (NVDA, semicap, 000660 China fabs), remote access (NVDA, neoclouds).

**Macro exposure:** FOMC minutes 19 Nov 06:00 AEDT test the neocloud residual-funding cost (NBIS ~$6–11B FY27). Scenario weights unchanged.

**Contrarian check deferred to `$retro`:** 000660 −8.7% 1W against KCS chip exports +331% YoY (1–10 Nov) and an upward-pointing relational price lever; NBIS −16% on a funding-quality beat; NVDA −2.0% 1W through a CEO exit.

## Registry drift

- `.data/news_stories` 2026-11-13 (score ≥8): Huang/Nvidia governance and legal stories recur for a sixth day; neocloud prints (CRWV, NBIS) recur for a fifth; Samsung HBM/Onyang appears in four headlines with conflicting won figures (46T, 56T, $108.1B envelope).
- **Proposed rows (user edits `_watchers.md`):**
  - `nvda-legal` (new, supersedes the carried `nvda-governance` proposal): Nvidia AND (DOJ OR antitrust OR Megaspeed OR Supermicro OR "board investigation") → NVDA; expires 2027-06-30
  - `remote-access-rule` (new): ("remote access" OR RASA) AND (chips OR GPU OR Commerce) → NVDA / NBIS / CRWV; expires 2027-06-30
  - `anthropic-ipo` (carried): add SpaceX OR "compute deal" → SPCX / NBIS / NVDA
  - `hbm4` / `samsung-hbm`: no new row; the Onyang won-figure split is a dedup issue in the sweep, not a registry gap
  - `neocloud-oversight`, `euv-allocation`, `lab-self-provision`, `gpu-collateral-debt`, `nand-spot` (carried); `net-print` retire (carried)

## Coverage gaps

⚠️ Quartr unavailable. The blind-spot screen was skipped. The story-log proxy surfaced Wah Lee (ABF substrate shortage 'through 2028', score 9) and Munters/Modine (cooling) next to the carried AAON thermal census; none clears the ≥2-datapoint bar against a held thesis, so none is promoted. The ABF item pairs with the 10-26 substrate-lead-time followup and is worth a look under [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]].

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| Industry #10 anchor binary | #1, #5 | Read in reverse on #1: the anchor's leverage was a person |
| L1 / L2 | #1, #4 | Same underlying variable (memory capex) on #4, which is why agreement there is a disconfirm cue |
| [G-13] expectations | #1 | Cut back from four opportunities to one after 12 Nov flagged decoration risk |
| [G-7] ROIIC / [G-3] reflexivity | #3 | 19-month payback on customer cash; price-to-funding feedback |
| Value Layer Monopoly §2 political ceiling | #2 | First fire in five scans; the lens was silent while the ceiling was China-only |
| Management & Culture [MC-6] | #2 | Fifth consecutive NVDA fire; now transition-dated, so the halo guard can be satisfied |
| Industry #19 / #3 | #4 | Orders vs demand; capital cycle |
| Never fired | [G-4] Perez, [G-12] cohorts, [G-14] Jevons, Automation & AI Readiness | [G-14] belongs on #3's disconfirm (cheaper term compute widening enterprise demand: the first four enterprise platforms signed in Q3) but was not load-bearing. PLTR/NET silent again: the software sleeve remains the standing blind spot |

## Catalyst skim (light; `_catalyst.md` 2026-11-08 + thesis Catalysts + story log; no rebuild; UTC → AEDT)

| Date (AEDT) | Event | Book relevance |
|---|---|---|
| ~17 Nov | CBRS lock-up (60M+ shares vs ~33M float; active thesis, not held) | Supply, not fundamental |
| 18 Nov 03:00 | SNDK AGM | Low signal |
| **18 Nov 09:00** | **NVDA Q3 FY27, first call under Kress** (FMP $2.47 / $108.8B) | Opps #1/#2; 000660 HIGH leg 1; NBIS/SPCX backstop language |
| ~19 Nov | House GOP Huang/Megaspeed briefing | Opp #2 |
| 19 Nov 06:00 | October FOMC minutes | Opp #3 residual funding; GLD |
| 19 Nov 08:30 | PANW Q1 FY27 (not held) | None |
| ~19–20 Nov | **Anthropic IPO pricing** | Opps #3/#5; lab paper tenor |
| 20 Nov 08:30 / 19–20 Nov | INTU Q1 FY27; TTWO GTA VI (not held) | None |
| 20 Nov US | SNDK split-adjusted trading | Mechanical |
| ~21 Nov | KCS 1–20 Nov export print | 000660 tell (first slowdown would be an early cycle signal) |
| Week of 23 Nov (edge) | Google A5X Vera Rubin GA | NVDA |

## Carry-forward (not re-ranked)

- **PLTR (Full):** `$transcript PLTR --event 722806` open since 6 Nov; Nebius customer line is the only touch.
- **6857:** investor day still unfiled; `$transcript 6857 --event 782488` → `$numbers 6857` rebase (flag-only).
- **NET:** Q3 transcript and Triggers open since 6 Nov.
- **285A / SNDK:** Triggers open; YMTC IPO (early 2027) and eSSD contract +15–20% Q4 (story log) are the new inputs.
- **CRWV:** `$transcript CRWV` for the Hopper re-rent leg; SEMIVISION names it as the most exposed to backstop withdrawal.
- **MRVL / AEHR:** hold for 2 Dec; AEHR bookings/backlog inversion open.

## Vs the 12 Nov scan

| Item | 12 Nov | Today |
|---|---|---|
| NBIS short-term premium | #1 duration ceiling | **Falsified as an NBIS risk** ($25M/MW term, 100% prepay); replaced by the prepay-dial / Jensen-put connection |
| NVDA triggers | #2, drift 3/5 | **Repeat**, drift 5/5, CEO exit confirmed, DOJ/Commerce unfiled |
| 000660 price | #3 price premium goes | **Reversed**: relational discount points the 2028 price up |
| AMAT guide | #4 pre-print | Printed; folded into the semicap-as-memory-bet carry (#4) |
| 6857 investor day | #5 | Carry-forward, still unfiled |
| Anthropic S-1/A swing | Unfiled | Still unfiled |
