---
date: 2026-11-16
tags: [research, portfolio, contradiction-audit]
status: draft
sector: Portfolio
ticker: PORTFOLIO
tickers: [PLTR, NBIS, 000660, SPCX, NVDA, SNDK, 285A, DRAM, NET, 6857, LRCX, AMAT, KLAC, MRVL, AEHR]
source: vault-contradictions workflow
source_type: synthesis
confirmed_cross_thesis_count: 0
propagated_to: []
---

# Portfolio Contradiction Audit — 2026-11-16

**Biweekly** persist run (Vault Boss, Monday evening pass, ~19:20–19:40 AEDT). It follows the 10–16 Nov filings: the Jensen-resignation email ingest and syncs of 13 Nov, the 13–16 Nov Daily Intel triage syncs, and today's [[Research/2026-11-16 - Insight Surface Scan]]. It re-checks the 81-row table in [[Research/2026-11-09 - Portfolio - Contradiction Audit - synthesis]] and its four carried flip tests, then pairs the evidence filed since (78 Research notes dated 10–16 Nov).

Scope: theses with `status: active` (**44** files, re-enumerated ~19:21 AEDT) intersected with the Live Portfolio Holdings table (**15** lines), plus the active AI-infra / memory / neocloud / WFE / optical peers that carry cross-thesis industry claims (AVGO, TSM, AMD, LITE, CRWV, META, VRT, AIXA, ASMI, BESI, NOW). MU, IREN, CRDO and ORCL remain colour only. The DRAM ETF has **no thesis**. Method: `.claude/skills/assumptions/SKILL.md` ## Method + `.claude/workflows/vault-contradictions.js` (enumerate → extract → pair → verify → synthesize → persist), industry-level assumptions only. Filter unchanged: `real=true` only if two bull cases **require** the same industry variable to move opposite ways on the same segment and timing. Rejected classes: framing, timing, segment, growing pie, complementary layer, same ecosystem, natural hedge, correlation, and opposite *sensitivity* without opposite *requirement*.

**Book delta vs 11-09:** **none.** Holdings table (re-read ~19:21 AEDT; file last modified 31 Oct) still lists PLTR, NBIS, 000660, NVDA, SPCX, SNDK, 285A, DRAM, NET, 6857, LRCX, AMAT, KLAC→KLA, MRVL, AEHR; weight bands unchanged (PLTR, NBIS Full; 000660 High; NVDA, SPCX Medium; ten Low). No conviction or status edits, no thesis-file edits, no Grok Build queue; `.locks/` empty at write time.

## Thesis Delta

**Confirmed cross-thesis contradictions: 0.**

The week's dominant event, Huang's company-confirmed resignation (12 Nov US; Kress interim CEO + CFO; Harvey C. Jones chair; [[Research/2026-11-12 - NVDA - Nvidia Confirms Jensen Huang Resigned Colette Kress Interim CEO - news]]), changed **how** NVDA and 000660 read the HBM price, but not into a contradiction. SemiAnalysis estimates SK hynix 2027 HBM4 at ~$3.0–3.3/Gb to Nvidia vs ~$3.7–4.1/Gb to other Tier 1 buyers [est.], a ~19% discount it frames as founder-relational ([[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]]). NVDA now files that discount as a founder-mediated item **at risk** (Risks "CEO exit realised", Mental Models §4 disconfirmer "Nvidia-tranche HBM price held at renewal"). 000660 files the same fact as **supportive** (renewal pressure upward; [[Research/2026-11-13 - 000660 NVDA DRAM - Nvidia CEO Exit Could Give South Korean Chipmakers Greater Leverage in HBM Supply Deals - news]]).

That is the cleanest opposite *sensitivity* the book has carried, and it is still **not** opposite *requirement* (row 82, new). NVDA's Bull Case has no HBM-price leg and still no `## Conviction Triggers`; its bull already absorbed HBM4 +121% with GM held. The HBM discount sits in NVDA's Risks, not its bull. Notably, the week **moved NVDA away from the row-68 flip**: the NVHBM "pricing pen" lever (buyer sets HBM price) is now overshadowed in NVDA's own text by "the buyer may lose its discount". The pending `$deepen NVDA` has not run, so the row-68 flip condition (HBM price capture written as a HIGH / bull leg) is unmet.

Thirteen new candidate pairs (rows 82–94) were built from the 10–16 Nov stack and failed adversarial verify. The 81 prior rows were re-checked; none flipped.

The four carried flip tests:

- **Row 68 (NVHBM pricing pen, NVDA vs 000660).** Did not flip; moved slightly *away* from real (see row 82). Flip condition unchanged.
- **Row 57 (rent ceiling, NVDA vs NBIS).** Did not flip. NBIS Q3 printed no rent or MW figure ([[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]); spot H200 rose ~49% m/m to ~$7.75 vs Nebius's $5.40 list ([[Research/2026-11-12 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Rise With H200 Up Nearly 49pct in a Month - news]]); the Fed note shows Nebius H100 spare hours below filed 2-year contract rates ([[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]]). Neither thesis requires falling GPU cost per token.
- **Row 45 / 61 (vendor credit, NVDA vs NBIS).** Did not flip; moved further from real. The "Jensen put" ($36B take-or-pay floors [1×]) is now framed as founder-dependent, with sources predicting backstops → buybacks under Kress. NBIS's Q3 funding is customer prepay (>100% of Q3 capex per the company), not Nvidia guarantees ([[Research/2026-11-12 - NBIS - Nebius Signs 12bn Q3 Deals Prepayments Cover 100pct of Capex Microsoft Vineland Delay - news]]). NVDA's bull never made guarantee-driven share load-bearing.
- **Row 34 / 59 / 75 (GPU-collateral framing, NBIS vs SPCX).** Did not flip. NBIS CLOSE leg 3 moved *further* (contract-backed ABF) on the earnings read but was **touched** by Economiyaki's programme split (prepay funds only ~38–50% of 2027 capex; ABF must scale 13–27×; [[Research/2026-11-14 - NBIS - Economiyaki Calculating Nebius Funding Gap Who Pays for 45B of 2027 Capex - deep-dive]]). Still NBIS-internal wording ("primarily" undefined); SPCX needs the same market open.

## Summary

- **Count:** 0 confirmed cross-thesis contradictions (`confirmed_cross_thesis_count: 0`).
- **Candidates reviewed:** **94** (81 re-verified + **13 new**, rows 82–94). **Rejected:** 94. Every cross-thesis audit since 2026-09-07 has returned zero confirmed.
- **Closest call:** **row 82 / 68, HBM price under a post-Huang Nvidia (NVDA vs 000660).** Both files now write opposite readings of the same SemiAnalysis estimate, but on NVDA's side it is a Risk / Mental Models disconfirmer, not a bull requirement.
- **What escalated (not to `real=true`):**
  - **Key-person event realised at NVDA.** Board has no search firm and no formally engaged candidates ([[Research/2026-11-13 - NVDA - Nvidia Board Has Not Selected CEO Search Firm No Candidates Formally Engaged - news]]); the 18 Nov AEDT FQ3 print is an interim CEO-CFO call. Read-across runs through three channels the theses already log: HBM supply pricing (000660), vendor financing (NBIS, CRWV), and allocation priority (SPCX named as the one top-seven customer not building its own XPU). All are NVDA-internal or shared-direction.
  - **Statute risk on China tools and remote GPU access.** HFAC chair Mast's three NDAA-bound bills incl. allied tool matching ([[Research/2026-11-12 - NVDA AMAT LRCX KLAC 000660 - House Foreign Affairs Chair Mast Chips Restrictions Defense Bill Likely - news]]); RASA passed the House 369–22. Same-direction headwind for NVDA, AMAT, LRCX, KLA and (via remote-rental controls) neocloud landlords (row 89).
  - **NBIS funding: prepay by necessity.** Q3 beat but FY26 guide at the low end, capex ~$27B (above the thesis's $20–25B band) and FY27 $40–45B; ARR guidance retired so HIGH leg 2 (≥$8B exit ARR) failed and needs re-spec; Vineland termination right confirmed ([[Research/2026-11-12 - NBIS IREN CRWV - Nebius Tests the Neocloud Playbook with 40 Billion in Planned Spending - news]]); September bond shelved. NBIS-internal (rows 74, 75 extended).
  - **Memory supply vectors dated 2028–2032.** Terafab ~700k memory wpm by 2032 ([[Research/2026-11-11 - SPCX 000660 SNDK LRCX - Terafab Targets 1M Wafers Month 700k Memory DRAM HBM - news]]), Samsung Onyang HBM4E (June 2028), YMTC STAR IPO (early 2027), EUV rationed through 2028 ([[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]]). The only cross-holding wrinkle is Terafab sitting inside a held name (SPCX) while adding supply against held memory longs (row 83).
  - **Demand-quality warning.** Altman's "double-counted" demand warning ([[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]) is shared risk across 000660, SNDK, 285A, 6857 and NBIS (row 91).
- **Data conflicts noted (not contradictions):**
  - Live Portfolio Price column is stale (file last modified 31 Oct): NVDA 229.28 in the table vs ~$160 on 13 Nov in the NVDA Summary; MRVL 275.28 vs $153.56 on 13 Nov in the MRVL Log. Weight bands are unaffected; `$numbers` / snapshot refresh needed before any price-based read.
  - NBIS prepay: ">100% of Q3 capex" (company) vs ~38–50% of 2027 programme capex (Economiyaki) vs 75–85% from prepay + contract financing (company) — three bases.
  - NVDA guarantees: $530B gross / $279B commitments (SemiAnalysis) vs ~$170B investments and credit support (thesis) vs ~$108.5B max guarantees (SEMIVISION) — definitional, unreconciled.
  - 000660 HBM4 yield >70% (Nov, unofficial) vs ~80% (Aug) — non-comparable bases.
  - SpaceX AI1 payload power 175 kW (source) vs 120 kW (thesis).
- **Portfolio read:** the book still points one way — AI capex through 2027 (deferred by power/permits, not cut), HBM/DRAM level through 2027 at finalised prices, NAND level with consumer mix exposed first, test and packaging scarcity (Advantest 10k testers/yr pulled to end-CY2027), WFE content still trading as memory beta (AMAT Q4: DRAM 33%, NAND 9%, China 25%).
- **Action:** persist this note only. No conviction or status change; no thesis edits; **no `_followups.md` append** (every escalation maps to existing Open lines: `$deepen NVDA` Conviction Triggers — **write any HBM leg as allocation / supply, not price capture or discount retention**, or rows 68 / 82 turn real; `$stress-test NBIS` + HIGH leg 2 re-spec; `$stress-test 000660`; `$deepen SNDK` / `$deepen 285A` Triggers; `$deepen LRCX` CLOSE basis; DRAM ETF still has no thesis).

## Evidence

### Confirmed cross-thesis

| Topic | Thesis A claim | Thesis B claim | Evidence favors | Pressure-test |
|---|---|---|---|---|
| — | — | — | **None survived verify** | — |

**Confirmed count = 0.**

### Re-verified rows from the 11-09 audit (1–81)

Rows 1–81 ([[Research/2026-11-09 - Portfolio - Contradiction Audit - synthesis]] and its predecessors) were re-checked against 10–16 Nov evidence and current thesis text. None flipped. Rows with material movement:

| # | Topic | 10–16 Nov movement | Still not real because |
|---|---|---|---|
| 68 | NVHBM pricing pen (NVDA vs 000660) | NVDA text now emphasises losing the HBM discount, not exercising pricing power; no `$deepen NVDA`, no Conviction Triggers | **Moved away.** NVDA lever still unmodelled; superseded as closest call by row 82 |
| 57 | Rent ceiling (NVDA vs NBIS) | NBIS Q3 no rent/MW print; H200 spot +49% m/m; Nebius H100 spare hours below contract | **Unchanged.** No thesis requires falling GPU cost per token |
| 45 / 61 | Vendor credit (NVDA vs NBIS) | "Jensen put" framed as founder-dependent; NBIS Q3 funded by prepay | **Moved away.** NBIS's funding no longer leans on the vendor channel |
| 34 / 59 / 75 | GPU-collateral framing (NBIS vs SPCX) | NBIS CLOSE leg 3 touched by Economiyaki; data-centre ABS spreads wider | **NBIS-internal wording**; both need GPU paper to clear |
| 73 | Microsoft provider re-tiering | Vineland termination right confirmed; handovers into Q2 2027 [1×] | **Opposite sensitivity**, NBIS-internal |
| 74 | Prepay on non-comparable base | Three prepay bases now in vault | **Company structure**; data conflict logged above |
| 76 | Hopper residual value | Nebius H100 spare-hour mark below contract; H200 spot up | **Same direction**; NVDA Risk 11 and NBIS both prefer firm residuals |
| 79 / 66 | WFE vs memory correlation | AMAT Q4 memory-led; EUV race raises memory capex intensity | **Correlated**, not opposed |
| 70–72 | MRVL / LITE / AVGO optics axis | InP coverage 35% of 2026 demand, 2–3 yr catch-up ([[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]]) | **Same direction / ex-book** |
| 78 | NAND listings pause | YMTC targets STAR IPO early 2027; Kioxia TOPIX bid cut to ~¥470B | **Same direction on NAND** |

All other rows: no new evidence that changes the verdict.

### New candidates (adversarial verify → real=false)

| # | Topic | Thesis A | Thesis B | Why not real |
|---|---|---|---|---|
| 82 | **Post-Huang HBM relationship discount (NEW, closest call; extends 68)** | [[Theses/NVDA - Nvidia]] Risks "CEO exit realised" + Mental Models §4: ~19% HBM4 discount [est.] is founder-mediated; disconfirm = Nvidia-tranche price held at renewal | [[Theses/000660 - SK Hynix]] Log 11-12/11-13: renewal pressure upward; buyer-mix diversification (Nvidia 37.3% of 2027 HBM demand per MS) eases the LOW pricing leg | **Opposite sensitivity, not requirement.** NVDA's bull has no HBM-price leg and absorbed HBM4 +121% with GM held; the discount is a Risk. **Becomes real** if `$deepen NVDA` writes HBM discount retention or price capture as a bull/HIGH leg while 000660 keeps upward renewal pricing in its bull |
| 83 | **Terafab memory supply inside a held name (NEW)** | [[Theses/SPCX - SpaceX]]: Terafab ~700k memory wpm by 2032 logged as a capital bill above the ~$119B JETI ladder | 000660 / [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]: memory scarcity through 2027–28 | **Timing + not a bull leg.** SPCX logs Terafab as cost, not as a required revenue line; 000660 reads it as a 2031–32 LTA-tenor overhang; no node, partner or POs |
| 84 | **SpaceX Kessel rack buys Nvidia packages only (NEW)** | SPCX: owned rack/midplane integration ([[Research/2026-11-11 - SPCX NVDA - SpaceX Kessel Rack 72 Rubin GPUs 84-Layer PCB Midplane Replaces NVLink Cables - news]]) | NVDA: full-stack system moat; NVLink | **Complementary layer, single-source.** NVDA still sells Rubin + Vera; SPCX stays an Nvidia-system buyer (SemiAnalysis); neither bull needs the other to lose board content |
| 85 | **Successor buybacks vs neocloud backstops (NEW, extends 45 / 61)** | NVDA: sources predict backstops → buybacks under Kress | [[Theses/NBIS - Nebius Group]]: Insight #5 funding edge | **NBIS funding is prepay, not vendor credit**; NBIS not named in the Jensen-put sources |
| 86 | **Nebius spare-hour mark below contract (NEW, extends 76)** | NBIS: contract-rate durability | NVDA Risk 11: residual values underpin the financing platform | **Same direction.** Both prefer firm residuals |
| 87 | **AMD MEXT flash-for-DRAM (NEW)** | SNDK / 285A: eSSD pull-through (logged positive) ([[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]]) | 000660 Insight #4 commodity-DRAM leg; DRAM ETF (no thesis) | **Opposite sensitivity at immaterial scale.** No SNDK/285A bull needs DRAM demand to fall; 000660 owns Solidigm eSSD, so it is internally hedged |
| 88 | **EUV race: memory capex intensity (NEW, extends 79)** | 000660: FCF-return line (~₩100T payout) | AMAT / LRCX / KLA: memory-led 2027 WFE | **Capital allocation**; 000660 logs it as supporting pricing duration |
| 89 | **Mast NDAA tool matching + RASA remote access (NEW)** | NVDA / AMAT / LRCX / KLA: China exposure | NBIS / SPCX: remote-rental controls | **Shared risk**; no long benefits from another's restriction |
| 90 | **Nvidia Brightspeed central-office inference (NEW)** | NVDA: exploratory ~1 GW across 130+ COs ([[Research/2026-11-11 - NVDA NBIS SPCX - Nvidia Proposes Turning 130-Plus Brightspeed Telephone Buildings Into AI Inference Network - news]]) | NBIS / SPCX: landlord capacity | **Growing pie / exploratory**; Q1 2027 earliest; no landlord bull needs Nvidia not to build |
| 91 | **Altman double-counted demand (NEW)** | 000660 / SNDK / 285A / 6857 | NBIS (intermediary named as where demand double-counts) | **Shared risk**, same direction |
| 92 | **Anthropic Class N: Micron only memory maker (NEW)** | 000660: supply-share preference [hypothesis] | NBIS / SPCX: tenant credit improves | **Ex-book (MU draft) + same direction** on tenant credit |
| 93 | **Samsung HBM4E H1 2027 vs 000660 HIGH leg 2 (NEW)** | 000660: HBM4E sole-source leg touched LOW-direction ([[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]]) | [[Theses/6857 - Advantest]] / [[Theses/KLA - KLA Corporation]]: more test/inspection intensity | **Complementary layer.** Test and metrology gain from any vendor's ramp; 000660 carries Samsung as its own Risk |
| 94 | **SK hynix P&T6 back-end pull-in (NEW)** | 000660: HBM4 capacity H1 2027 | 6857: HBM4 test-time legs | **Same direction** |

(Rows 1–81 re-verified; rows 82–94 new. **Total reviewed 94; rejected 94.**)

### Strongest internals

Bull case against its own Bear / Risks / OQs. Not cross-thesis findings.

| Ticker | Bull needs | Contradicted by | Severity |
|---|---|---|---|
| NVDA | Hyperscaler capex 2028+; CUDA moat; founder-era supply/financing edges | CEO exit realised; interim CEO-CFO with no COO; no search firm; ~19% HBM discount and "Jensen put" framed as founder-mediated; DOJ probes, Megaspeed Entity List decision, KYC framing; still no Conviction Triggers | **High** (up from Medium-High). 18 Nov AEDT print is the first test |
| NBIS | ≥600 MW at Q3; ≥$8B exit ARR; funding cleaner than CRWV | HIGH leg 2 failed (ARR guidance retired); no MW printed; capex $27B above band; Vineland termination right; September bond shelved; prepay bases conflict | **High** |
| 000660 | Bull #2 HBM4E premium through 2028; HIGH ≥60% Rubin | Samsung HBM4E H1 2027 pledge; yield parity at best; NVHBM; offset by post-Huang renewal leverage | **High** (mixed week) |
| SPCX | Campus conversion to durable returns; YE26 ≥2 GW | >$74B planned campus spend with no financing; Terafab capital bill; Colossus 2 filed 430 MW vs 300 MW grid; AI1 power discrepancy | **High** |
| SNDK / 285A | Structural pricing power | Consumer/edge mix exposed first; YMTC funded; Kioxia server-mix blamed for guide miss (ChosunBiz) | **Medium-High** |
| MRVL | DSP franchise; custom second source | −43% in a month [1×]; Cisco 1.6T win with GM pressure; Broadcom supply-lock chatter | **Medium** |
| LRCX / AMAT / KLA | Content per wafer; 2027 WFE | China statute risk (Mast); WFE memory-led; AMAT VeritySEM adjacent to KLA | **Medium** |
| 6857 | HBM test-time | 10k testers/yr pulled to end-CY2027 (supportive); trigger legs still mis-scaled | **Medium-Low** |
| NET / PLTR / AEHR | Unchanged | No new thesis evidence (PLTR: Nebius sovereign partner anecdote) | **Low–Medium** |

### Quiet / no-clash clusters

| Cluster | Names | Read |
|---|---|---|
| AI compute platform | NVDA, TSM, 6857, AEHR | Same way on Rubin and test scarcity; key-person risk now sits on the platform |
| Memory | 000660, DRAM, SNDK, 285A | Same way on level through 2027; HBM price is the one variable a non-memory holding (NVDA) writes the other side of, as risk |
| WFE / packaging | AMAT, LRCX, KLA | Same way, and with memory; shared China-statute headwind |
| Neocloud landlords | NBIS, CRWV, SPCX | Same-way demand; power/permits and funding mix are the binding variables |
| Custom silicon + optics | MRVL, AVGO (peer), LITE | InP scarcity dated; competitive axis ex-book |
| Software / edge | PLTR, NOW, NET | Complementary |

## Contradiction Check

- **Cross-thesis:** none confirmed. Prefer silence over a false-positive list. **SILENT_DELIVERY.**
- **New this run:** thirteen pairs (rows 82–94): opposite sensitivity 82, 87; timing / not-a-bull-leg 83; complementary 84, 93; structure / capital allocation 85, 88; same direction / shared risk 86, 89, 91, 94; growing pie / ex-book 90, 92.
- **Change vs 11-09:** count unchanged at 0; closest call moves from row 68 to **row 82** (same variable, re-framed by the CEO exit); rows 68 and 45/61 moved *away* from real; NVDA internal severity rises to High.
- **Watch for a future `real=true`:**
  - **Rows 68 / 82.** Flip if `$deepen NVDA` makes HBM price capture or discount retention a bull/HIGH leg while 000660 keeps upward renewal pricing.
  - **Row 57.** Flips if a contracted NBIS rent print is flat against a Rubin price step and a thesis is rewritten to require falling GPU cost per token.
  - **Row 34 / 59 / 75.** Flips only if a bull starts requiring GPU collateral values or tenant spreads to move against another held name.
- **Does not change** conviction or status on any thesis; no thesis file edited.
- **Top pressure-tests (not confirmed contradictions):**
  1. NVDA FQ3 FY27 (18 Nov 09:00 AEDT): who presents, reaffirmed outlook, guarantee definitions, HBM vendor terms, capital return vs backstops (rows 82, 85).
  2. FOMC minutes (19 Nov 06:00 AEDT): 000660 Bull #1 multiple leg.
  3. SNDK split trading (20 Nov) and Kioxia TOPIX stage (30 Nov): flow, not cross-thesis.
  4. Cochise zoning (9 Dec) and Lutnick Senate Banking (10 Dec): SPCX permit and NVDA Megaspeed decision.
- **Followups:** no append. Nothing confirmed.
- **Evidence base:** Live Portfolio Holdings table (re-read ~19:21 AEDT); `Theses/` frontmatter (44 active); NVDA Bull / Bear / Risks / Mental Models / Catalysts / Log; 000660, NBIS, SPCX, SNDK, 285A, MRVL, 6857, AMAT, LRCX, KLA, PLTR Logs for 10–16 Nov; the Research notes linked above; [[Research/2026-11-16 - Insight Surface Scan]]; prior audits.
