---
date: 2026-11-23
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

# Portfolio Contradiction Audit — 2026-11-23

**Biweekly** persist run (Vault Boss, Monday evening pass, ~19:17–19:30 AEDT). It follows the 16–23 Nov filings: Nvidia's FQ3 FY27 print under interim CEO Kress, the TrendForce HBM and NAND calls, the SpaceX ~$44B Rubin lease financing, the NBIS price reset to $81.31, and today's [[Research/2026-11-23 - Insight Surface Scan]]. It re-checks the 94-row table in [[Research/2026-11-16 - Portfolio - Contradiction Audit - synthesis]] and its four carried flip tests, then pairs the evidence filed since (62 Research notes dated 16–23 Nov, excluding surface scans and audits).

Scope: theses with `status: active` (**44** files, re-enumerated ~19:18 AEDT) intersected with the Live Portfolio Holdings table (**15** lines), plus the active AI-infra / memory / neocloud / WFE / optical peers that carry cross-thesis industry claims (AVGO, TSM, AMD, LITE, CRWV, META, VRT, AIXA, ASMI, BESI, NOW). MU, IREN, CRDO and ORCL remain colour only. The DRAM ETF has **no thesis**. Method: `.claude/skills/assumptions/SKILL.md` ## Method + `.claude/workflows/vault-contradictions.js` (enumerate → extract → pair → verify → synthesize → persist), industry-level assumptions only, run by hand to the file's spec (no Node execution). Filter unchanged: `real=true` only if two bull cases **require** the same industry variable to move opposite ways on the same segment and timing. Rejected classes: framing, timing, segment, growing pie, complementary layer, same ecosystem, natural hedge / risk transfer, correlation, and opposite *sensitivity* without opposite *requirement*.

**Book delta vs 11-16:** **none.** Holdings table (re-read ~19:18 AEDT; file last modified 31 Oct; `Last refreshed: 2026-10-10 14:22`) still lists PLTR, NBIS, 000660, NVDA, SPCX, SNDK, 285A, DRAM, NET, 6857, LRCX, AMAT, KLAC→KLA, MRVL, AEHR; weight bands unchanged (PLTR, NBIS Full; 000660 High; NVDA, SPCX Medium; ten Low). No conviction or status edits, no thesis-file edits, no Grok Build queue; `.locks/` empty at write time.

## Thesis Delta

**Confirmed cross-thesis contradictions: 0.**

The week put the **same TrendForce HBM number on both sides of the book**, which is the closest the NVDA–000660 pair has come. On 000660 it is bull evidence: "Buyer-side confirmation of a multiyear memory lock-up (added 2026-11-19)… TrendForce models average HBM prices +122% in 2027, HBM4 at $3–5.50/Gb" ([[Theses/000660 - SK Hynix]] Bull Case). On NVDA it is a risk: "A slower margin item sits beside it: TrendForce puts 2027 HBM4 at $3–5.5/Gb against $2.05/Gb in 2026… the range midpoint (~$4.25/Gb [est.]) is above the $3.00–3.30 relationship price" ([[Theses/NVDA - Nvidia]] Risks, added 2026-11-20; [[Research/2026-11-20 - 000660 MU NVDA DRAM - TrendForce HBM4 Prices to Jump Up to 2.7-Fold in 2027 HBM4E Above 5 Dollars per Gb - news]]).

It is still **not** opposite *requirement* (row 95, new; extends 82 / 68). NVDA's Bull Case has no HBM-price leg. The only memory line in its bull is a supply claim, Kress's "'we've secured memory, we've secured advanced packaging'" on the FQ3 call ([[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]]). 000660 reads the same $390B commitment stack as volume and duration, so the two bulls point the **same** way on memory supply. The margin side sits in NVDA's Key Metrics ("GM guided 71–72% ('bottom'), 72–73% in FY28"), not in a bull leg. NVDA still has no `## Conviction Triggers`, and the NVDA risk line says so itself: "No Conviction Triggers section exists to test either item." The flip condition is unchanged: `$deepen NVDA` writing HBM price capture or discount retention as a bull / HIGH leg.

Twenty new candidate pairs (rows 95–114) were built from the 16–23 Nov stack and failed adversarial verify. The 94 prior rows were re-checked; none flipped. Two new rows deserve the label "near-miss". **Row 97** sets the SpaceX GPU-lease ABS, now written as bull evidence in two theses, against NBIS's CLOSE leg. **Row 107** has 000660 and LRCX reading the same Korean-capex note in opposite directions.

The four carried flip tests:

- **Row 82 / 68 (HBM price under a post-Huang Nvidia, NVDA vs 000660).** Did not flip; moved **slightly toward** real (row 95). Both files now carry the TrendForce path, but NVDA's copy is in Risks and its bull memory claim is supply security, which 000660 shares. Huang's "open to returning" statement and Trump's call for reinstatement ([[Research/2026-11-20 - NVDA - Former Nvidia CEO Jensen Huang Says He Is Open to Returning - news]]; [[Research/2026-11-21 - NVDA - Trump Urges Nvidia to Reinstate Jensen Huang Amid Congressional Inquiry - news]]) keep the founder-relational discount in play, but the Wired account of "a year of lying" to the board ([[Research/2026-11-21 - NVDA - Huang Lying Alarmed Nvidia Board Ahead of Resignation - news]]) makes a return less likely (row 114).
- **Row 57 (rent ceiling, NVDA vs NBIS).** Did not flip; moved **further away**. NVDA's Bull now carries "Hopper has recontracted at up to 2× its original price on multiyear deals and B300 rental rates are up >60% since launch". NBIS logs the same vendor statement as "first vendor statement that prior-generation rents are rising supports GPU residual value… strengthened (mild)" ([[Research/2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news]]). Rising rents widen the pool both theses draw on. Neither thesis requires falling GPU cost per token (rows 100, 101).
- **Row 45 / 61 / 85 (vendor credit, NVDA vs NBIS).** Did not flip; still moving away. NBIS's 17 Nov Bull addendum cites Wisanggeni: "Nvidia exposure is an equity warrant, not a capacity backstop" ([[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]]). The SEC probe is reportedly about accounting, and California's AG subpoena is about investor disclosure ([[Research/2026-11-22 - NVDA NBIS - Nvidia Being Investigated by the SEC for Accounting Issues California AG Subpoena - news]]). Vendor-financing scrutiny is a shared risk, not opposed bets (row 110).
- **Row 34 / 59 / 75 (GPU-collateral framing, NBIS vs SPCX).** Did not flip, but it now has a **named, priced template** (row 97). NBIS's own reading: "the CLOSE leg (NBIS funding via GPU-collateralised debt) is not touched" (Log, 21 Nov). At $81 NBIS still reads the line as "approached, not crossed", because "Non-prepay funding tilts toward ABF, which the Q3 record shows is contract-backed" (Risks, 22 Nov).

## Summary

- **Count:** 0 confirmed cross-thesis contradictions (`confirmed_cross_thesis_count: 0`).
- **Candidates reviewed:** **114** (94 re-verified + **20 new**, rows 95–114). **Rejected:** 114. Every cross-thesis audit since 2026-09-07 has returned zero confirmed.
- **Closest call:** **row 95 / 82 / 68, the 2027 HBM price (NVDA vs 000660).** The same TrendForce figure sits in 000660's Bull and NVDA's Risks. It still fails on requirement: NVDA's bull memory claim is supply, which 000660 shares.
- **Near-misses added this run:**
  - **Row 97, GPU-lease ABS (NVDA + SPCX bulls vs NBIS CLOSE).** The SpaceX ~$44B Saturn Funding Trust lease is now bull evidence in two theses: NVDA's "Rubin demand funded by third-party credit, not vendor credit" and SPCX's "Capital access for the AI pivot is proven at scale". The same instrument class is NBIS's CLOSE marker ("NBIS funds the capex gap primarily via GPU-collateralized debt"). The pair reconciles on **issuer credit**: an investment-grade, hell-or-high-water lessee with ~$100B of liquidity versus a sub-IG neocloud whose edge is prepay. NBIS also needs this market **open** as a fallback.
  - **Row 107, record Korean memory capex (000660 Bear vs LRCX).** One note, two readings: 000660 says "the Catalysts-table 'supplier-discipline break variable' moving the wrong way"; LRCX says "Korean memory buyers have ₩329T cash to keep spending if pricing softens… strengthened (memory WFE durability)" ([[Research/2026-11-19 - 000660 LRCX AMAT KLAC - Samsung SK Hynix 9M Capex 88T Won Cash 329T Won Net Cash 99T - news]]). The pair reconciles on **timing and mechanism**. 000660 dates its bear to 2028 bit output ("2027 HBM pricing is not where this bear case lives. 2028 is"), while LRCX is paid at tool-in in 2026–27. HBM soaks wafers without adding commodity bits.
- **What escalated (not to `real=true`):**
  - **NBIS price as a funding input.** At $81.31 (20 Nov close; [[Research/2026-11-22 - NBIS NVDA CRWV - Nebius Stock Third-Party Construction Delays 27 Billion Build-Out Shares Close Down 16pct at 81 Citi Cuts Target to 215 - news]]), the converts behave as debt, and equity for the $6–11B 2027 gap costs ~27–50% dilution [est.]. This is NBIS-internal: the LOW leg could trip on one issue. Cross-thesis it sharpens row 97 and nothing else.
  - **NVDA governance has a paper trail.** The licence records rate diversion risk low in every application, including 40,800 H200s to a Megaspeed-linked buyer ([[Research/2026-11-22 - NVDA AMD - The US Approved 879000 Nvidia and AMD Chips for China in 6 Months - news]]). The SEC focus is accounting, and California's AG served a subpoena on 19 Nov. Read-across stays same-direction: semicap China policy tail (rows 89, 108) and neocloud vendor support (row 110).
  - **Memory split by product.** TrendForce pulled the NAND contract turn into Q1'27, flat to −5% ([[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]]). DRAM duration lengthened: Samsung is reportedly booked to 2029 ([[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]]), Micron has 75% of 2027 sold ([[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]]), and Apple added +$33B of obligations. The product split is a **level** difference inside a same-direction sleeve, not opposite bets (rows 102, 103, 105).
  - **SemiAnalysis capex cut lands on Nvidia price.** The 2030 forecast falls to $923B, the Feynman ASP to −29%, and 2028 HBM shipments to −30% ([[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]). NVDA logs it as weakened, LRCX as "relative winner", and 000660 as a contradiction of the TrendForce path. That is opposite sensitivity, and no bull needs lower Nvidia ASPs (row 101).
- **Data conflicts noted (not contradictions):**
  - Live Portfolio prices are stale (`Last refreshed: 2026-10-10 14:22`). NBIS shows $221.07 in the table vs the $81.31 filed close. Weight bands are unaffected; `$numbers` / snapshot refresh needed before any price-based read.
  - Nvidia supply commitments: $390B (Semi Doped / Wccftech headline) vs $309B (NBIS Related Research, KuCoin). Unreconciled.
  - 2027–28 HBM: TrendForce HBM avg +122% 2027 vs SemiAnalysis lower HBM price and 2028 shipments −30% (000660 Log, "contradicts the TrendForce price path").
  - BIS 19 Nov rule: 17 Nov NBIS Risk "the US-HQ carve-out does not cover Amsterdam-headquartered Nebius" vs the 22 Nov TSMC note's "mildly helpful" for NBIS (also flagged in the 23 Nov surface scan).
  - SpaceX lease spread: ~110bp over SpaceX's own 2031s vs ~231bp over the HG average (two bases); the package is quoted as ~$44B, $40B+ and ~$47.3B of NVL72 equipment.
  - SPCX's Bull still says the build is "funded by internal cash ($100B + $47.5B backlog) rather than the sector's strained credit stack" beside the 21 Nov "Capital access… proven" addendum. Its own Log flags the clash ("contradicts 2026-11-02 'on-balance-sheet' bullet (surfaced, not merged)"). SPCX-internal.
- **Portfolio read:** the book still points one way. AI capex runs through 2027 (2028+ now cut on price by SemiAnalysis). DRAM/HBM is contracted through 2027–28 with duration lengthening. NAND carries a dated Q1'27 contract turn. GPU rents are rising, while funding is the binding variable for the neocloud landlords. WFE is supply-capped rather than demand-capped (MS 2028 ~$266–269B), with a statutory China tail.
- **Action:** persist this note only. No conviction or status change; no thesis edits; **no `_followups.md` append**. Every escalation maps to an existing Open line or surface-scan entry:
  - `$deepen NVDA` Conviction Triggers: **write any HBM leg as allocation / supply, not price capture or discount retention**, or rows 95 / 82 / 68 turn real.
  - `$stress-test NBIS` price-reset branch: define "primarily" in CLOSE leg 3 and specify the collateral basis (contract receivables vs GPU residual), or row 97 drifts.
  - `$stress-test SPCX` lease-vs-CSA branch.
  - `$stress-test SNDK`, `$deepen 000660` Triggers (HIGH / LOW legs expired), and the LRCX CLOSE P/E flag (19 Nov). The DRAM ETF still has no thesis.

## Evidence

### Confirmed cross-thesis

| Topic | Thesis A claim | Thesis B claim | Evidence favors | Pressure-test |
|---|---|---|---|---|
| — | — | — | **None survived verify** | — |

**Confirmed count = 0.**

### Re-verified rows from the 11-16 audit (1–94)

Rows 1–94 ([[Research/2026-11-16 - Portfolio - Contradiction Audit - synthesis]], [[Research/2026-11-09 - Portfolio - Contradiction Audit - synthesis]] and predecessors) were re-checked against 16–23 Nov evidence and current thesis text. None flipped. Rows with material movement:

| # | Topic | 16–23 Nov movement | Still not real because |
|---|---|---|---|
| 82 / 68 | HBM price post-Huang (NVDA vs 000660) | TrendForce +122% / $3–5.5/Gb filed in 000660 Bull and NVDA Risks; Kress "secured memory"; Huang open to return | **Moved slightly toward.** Still Risk-vs-Bull; NVDA bull memory claim is supply (row 95) |
| 57 | Rent ceiling (NVDA vs NBIS) | Hopper recontracted up to 2×, B300 +60% (NVDA Bull); NBIS "strengthened (mild)" | **Moved away.** Rising rents are shared upside |
| 45 / 61 / 85 | Vendor credit (NVDA vs NBIS) | SEC accounting focus + CA AG subpoena; NBIS "equity warrant, not a capacity backstop" | **Shared risk**; NBIS funding is prepay / ABF |
| 34 / 59 / 75 | GPU-collateral framing (NBIS vs SPCX) | SpaceX ~$44B hell-or-high-water lease at ~8.26–8.36%; NBIS CLOSE "approached, not crossed" | **Issuer-credit segment** (row 97) |
| 40 / 58 | SpaceX compute vs neocloud | Anthropic wants +10 GW from SpaceX (Musk); NBIS Risk "bypasses independent neoclouds" | **Growing pie, supply-bound** (row 99) |
| 1 / 49 / 38 | Memory shortage clock vs NAND wafer adds | TrendForce NAND Q1'27 flat to −5%; MS 2027 NAND bits +23% demand vs +30% supply | **Same direction** for SNDK / 285A / LRCX NAND (row 102) |
| 66 / 79 / 88 | WFE vs memory capex | ₩88.16T 9M Korean capex; MS DRAM WFE shortfall "mildly good for pricing" (000660) | **Timing + correlation** (row 107) |
| 83 | Terafab memory supply inside SPCX | No node, partner or POs filed; Vik calls TeraFab wafer targets rumour | **Timing + not a bull leg** |
| 87 | Flash-for-DRAM | SanDisk: NAND replaces some DRAM uses at 20–40× lower cost; 000660 Log "challenged" | **Opposite sensitivity at immaterial scale** (row 105) |
| 89 | Export controls | BIS 19 Nov five-country licence rule; TSMC / Samsung suspend some China shipments | **Shared risk** (row 108) |
| 70–72 | MRVL / LITE / AVGO optics | PhotonCap: Lumentum deal = InP light-source grab; TPU 8i cut ~20% (Broadcom-designed) | **Same direction / ex-book** |
| 78 | NAND listings | SK hynix holds Kioxia rather than monetising | **Same direction on NAND** (row 104) |

All other rows: no new evidence that changes the verdict.

### New candidates (adversarial verify → real=false)

| # | Topic | Thesis A | Thesis B | Why not real |
|---|---|---|---|---|
| 95 | **TrendForce 2027 HBM path on both sides (NEW, closest call; extends 82 / 68)** | [[Theses/000660 - SK Hynix]] Bull: "Buyer-side confirmation of a multiyear memory lock-up… average HBM prices +122% in 2027" | [[Theses/NVDA - Nvidia]] Risks (11-20): "TrendForce puts 2027 HBM4 at $3–5.5/Gb… above the $3.00–3.30 relationship price" | **Opposite sensitivity, not requirement.** NVDA's bull memory leg is supply ("we've secured memory"), shared with 000660; GM guide 71–72% bottom / 72–73% FY28 already absorbs it. **Becomes real** if `$deepen NVDA` writes HBM price capture / discount retention as a bull or HIGH leg |
| 96 | **$390B supply commitments, mainly multiyear memory (NEW)** | NVDA Bull: supply secured "through to the end of the decade" | 000660 Bull: buyer-side lock-up confirms duration ([[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]) | **Same direction** on volume and tenor |
| 97 | **GPU-lease ABS as healthy funding (NEW, near-miss; extends 34 / 59 / 75)** | NVDA Bull (11-21): "Rubin demand funded by third-party credit, not vendor credit"; [[Theses/SPCX - SpaceX]] Bull (11-21): "Capital access for the AI pivot is proven at scale" ([[Research/2026-11-21 - SPCX NVDA - SpaceX Lands Record 44B Financing to Buy Nvidia Vera Rubin AI Chips - news]]) | [[Theses/NBIS - Nebius Group]] Bull #2: "keep NBIS off the GPU-collateralized-debt treadmill"; CLOSE: "funds the capex gap primarily via GPU-collateralized debt" | **Segment (issuer credit) + same-direction need.** IG lessee with recourse vs sub-IG neocloud; NBIS needs the market open as fallback and logs CLOSE "not touched". **Becomes real** if NBIS rewrites CLOSE to fire on *any* GPU-ABS market growth, or SPCX / NVDA bull starts requiring neoclouds to fund this way |
| 98 | **Hell-or-high-water risk transfer (NEW)** | NVDA Bull: lease "the opposite of the 'Nvidia funds its own customers' critique" | SPCX Risks: "SpaceX must keep paying even if the GPUs fail"; CLOSE "capital-recovery clock fails" | **Natural hedge / risk transfer.** NVDA does not need SpaceX's AI segment to fail; both prefer Anthropic signing long CSA paper |
| 99 | **Anthropic +10 GW at SpaceX (NEW; extends 40)** | SPCX Bull: named GW-scale offtake ([[Research/2026-11-20 - SPCX NVDA NBIS 000660 - Musk Says Anthropic Wants an Additional 10 GW of Compute From SpaceX, Power Is the Limiting Factor - news]]) | NBIS Risks: "a large block of frontier-lab compute bypasses independent neoclouds" | **Growing pie, supply-bound.** NBIS Bull #1: "Demand is not the question; execution is"; SpaceX terms (3–6 month exit) are NBIS's stated mitigant |
| 100 | **Vendor-side rent hikes (NEW; extends 57 / 76)** | NVDA Bull: Hopper up to 2×, B300 +60% | NBIS: supports residual value, strengthened | **Same direction** |
| 101 | **SemiAnalysis cut on Nvidia price (NEW; extends 57)** | NVDA Log: "Feynman ASP −29%… weakened (2028+ pricing power)" | [[Theses/LRCX - Lam Research]] Log: "lands on price, not wafer area… relative winner"; NBIS capex per GW | **Opposite sensitivity.** No bull requires lower GPU ASPs; NBIS rents track GPU cost |
| 102 | **NAND capex upcycle vs NAND bit discipline (NEW, vault-flagged; extends 1 / 49 / 38)** | LRCX Bull: "NAND restart hits hard in mid-2026: 400-layer ramps"; Log 11-20: "NAND capex upcycle assumption contradicted by Sandisk's mid-to-high-teens bit-growth discipline" | [[Theses/SNDK - SanDisk]] Bull: "sustain pricing through 2027"; MS APAC: mid-to-high-teens bits, "not chasing demand" ([[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]]) | **Mechanism + timing.** LRCX's leg is layer conversion (tool spend without wafer adds), dated mid-2026, and MS says "the restart happened". SanDisk's bit growth comes from the same conversions. The MS evidence (2027 NAND WFE cut to $22.8B **and** NAND oversupply) hurts both: **same direction** ([[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]) |
| 103 | **NAND Q1'27 turn vs DRAM duration (NEW)** | SNDK / [[Theses/285A - Kioxia]]: Bull "through 2027" pricing contradicted (own Logs) | 000660 / DRAM: Samsung booked to 2029; no DRAM decline in 2027 | **Level difference, same direction.** No DRAM bull needs NAND to fall; 000660's Solidigm is exposed with SNDK |
| 104 | **SK hynix converts Kioxia CBs, 14.1% held (NEW)** | 000660 Risks: "held rather than monetised… sits awkwardly with the dated test of Risk #12 (the reported ₩16T special dividend from Kioxia gains)" | 285A: no-sale intent "removing the near-term sale overhang" ([[Research/2026-11-21 - 000660 285A - SK hynix to Convert Kioxia Bonds to Become Largest Indirect Shareholder - news]]) | **Opposite sensitivity in Risks.** 000660's bull pillars (multiple, HBM, HBF, Solidigm) do not require selling Kioxia |
| 105 | **NAND replaces DRAM at 20–40× lower cost (NEW; extends 87)** | SNDK Bull: NAND as AI memory tier; KV-cache / HBF | 000660 Log: "DRAM-led inference memory assumption challenged… weakened (mild, long-run)"; Bull "Demand base widening beyond HBM" | **Growing pie + internal hedge.** SNDK's own Bull names the "SK Hynix partnership" on HBF; 000660 owns Solidigm |
| 106 | **China HBM tooling via Singapore (NEW)** | [[Theses/AMAT - Applied Materials]] Log: "mixed (demand up, policy tail up)"; LRCX "enforcement, not share, is the risk" ([[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]]) | 000660 Log: CXMT HBM3E claim "edges the CLOSE trigger's CXMT leg, not fired" | **Opposite sensitivity.** No semicap bull requires China HBM capacity; AMAT's ICAPS leg is "ex-China incremental spend" |
| 107 | **Record Korean memory capex, same note read both ways (NEW, near-miss; extends 66 / 79 / 88)** | 000660 Bear (11-18): "'supplier-discipline break variable' moving the wrong way"; Log: DRAM WFE shortfall "mildly good for pricing" | LRCX Log (11-19): "₩329T cash to keep spending… strengthened (memory WFE durability)"; AMAT: "flatter, longer plateau" | **Timing + mechanism.** 000660's bear is 2028 bit output; WFE is paid at 2026–27 tool-in, much of it HBM (~30% of 2027 DRAM wafer input) that adds few commodity bits. **Becomes real** if LRCX / AMAT write a bull leg requiring 2028 DRAM wafer adds while 000660 requires none |
| 108 | **BIS five-country licence rule (NEW; extends 89)** | NVDA: revenue geography (Singapore / Malaysia billing) ([[Research/2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news]]) | NBIS Risks: "closing SEA diversion capacity partly supports rental pricing"; carve-out excludes Amsterdam HQ | **Opposite sensitivity at the margin; NBIS files it as compliance risk.** Data conflict logged above |
| 109 | **Google buys HBM direct; TPU 8i cut (NEW)** | 000660 Bull: "Direct hyperscaler buying rewards design-in" ([[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]]) | [[Theses/MRVL - Marvell Technology]]: Google leg (HIGH 1); custom-ASIC partner economics ([[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]) | **Segment / ex-book.** The unbundled turnkey is Broadcom's (AVGO, non-book); MRVL's bull does not rest on HBM pass-through |
| 110 | **SEC / CA AG scrutiny of Nvidia (NEW; extends 45 / 61 / 85)** | NVDA: governance overhang, Medium–High | NBIS: Nvidia link is "an equity warrant, not a capacity backstop" | **Shared risk**, weaker for NBIS |
| 111 | **Commitments +$100B QoQ into memory / substrates / optics (NEW)** | NVDA: supply bought with the balance sheet | 000660, [[Theses/6857 - Advantest]] (Kinsus / SPIL; [[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]), MRVL optics | **Same direction / complementary layer** |
| 112 | **HBM4 concerns over the Rubin ramp, H1 2027 (NEW)** | NVDA / 000660: ramp on time ([[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]]) | 6857: test-time intensity rises with yield difficulty | **Same direction on the ramp**; 6857's bull needs volume, not poor yields |
| 113 | **Anthropic IPO at ~$1.02T (NEW)** | SPCX / NBIS: tenant credit improves ([[Research/2026-11-19 - NVDA AVGO AMD MU TSM - Anthropic Sets 70-78 IPO Range Targets 1.02T Valuation - news]]) | NVDA Bear: frontier inference on non-Nvidia hardware | **Growing pie;** NVDA's ASIC bear predates the IPO and SPCX rents Nvidia systems to the same tenant |
| 114 | **Huang reinstatement pressure (NEW; extends 82)** | NVDA Risks: key-person discount "does not decay on the usual interim-CEO path" | 000660: post-Huang renewal leverage | **Risk-vs-Bull, not requirement.** A return would restore the relationship discount, but NVDA's bull still has no price leg |

(Rows 1–94 re-verified; rows 95–114 new. **Total reviewed 114; rejected 114.**)

### Strongest internals

Bull case against its own Bear / Risks / OQs. Not cross-thesis findings.

| Ticker | Bull needs | Contradicted by | Severity |
|---|---|---|---|
| NBIS | Funding cleaner than CRWV; ≥600 MW at Q3; ≥$8B exit ARR | $81.31 close: converts ~75% OTM, equity gap = ~27–50% dilution [est.], so the LOW leg can trip on one issue; third-party capacity slips to Q2 2027; HIGH leg 2 already failed; CLOSE "approached, not crossed" | **High** (rising; top of book) |
| NVDA | Hyperscaler capex 2028+; CUDA moat; founder-era edges | SEC accounting focus, CA AG subpoena, licence paper trail; SemiAnalysis 2028–30 cut lands on Nvidia; HBM4 cost risk; still no Conviction Triggers (drift 5/5 headwinds) | **High** (unchanged) |
| SPCX | Campus conversion to durable returns; CSA duration | ~$44B five-year hell-or-high-water lease vs CSAs cancellable on 3–6 months; Bull "internal cash" vs "capital access proven" (own Log flags it) | **High** (unchanged) |
| SNDK / 285A | Pricing "through 2027" | TrendForce NAND turn pulled to Q1'27 (two sources; own Logs say "contradicts the Bull Case"); 285A shows no LTA cover. Offset for SNDK: NBM ≥80% GM floor, but in aggregate rather than per contract | **High** (up from Medium-High) |
| 000660 | 2027–28 HBM / DRAM pricing; HIGH ≥60% Rubin | Bear moves to 2028 (P5, Yongin, CXMT); SemiAnalysis 2028 HBM −30%; HIGH / LOW legs date-expired. Offset: three DRAM makers + TrendForce + Apple confirm 2027 | **Medium-High** (down from High) |
| LRCX | NAND restart; 2028 IDay glide | CLOSE "<22x forward P/E" flagged crossed (~23.0x→~21.8x) by `$numbers` on 19 Nov, still Open; MS 2027 NAND WFE cut to $22.8B | **Medium-High** (up from Medium) |
| AMAT / KLA | Content per wafer; 2027–28 WFE | MS 2028 ~$266–269B (supply-capped); China statute / Singapore route | **Medium** |
| MRVL | Custom + optics; Google leg | ~40% derate since the deal; Q3 print 2 Dec 08:30 AEDT; Murphy key-person | **Medium** |
| PLTR | Sovereign / NHS durability | NHS FDP exit dated 2029; LOW leg (d) obsolete, needs re-spec | **Low–Medium → Medium** |
| 6857 / NET / AEHR | Unchanged | No new thesis-grade evidence (AEHR −21.1% 1W in the stale table, no note) | **Low–Medium** |

### Quiet / no-clash clusters

| Cluster | Names | Read |
|---|---|---|
| AI compute platform | NVDA, TSM, 6857, AEHR | Same way on Rubin ramp, test and packaging; governance risk sits on the platform |
| Memory | 000660, DRAM, SNDK, 285A | Same direction, different levels: DRAM / HBM duration up, NAND contract down from Q1'27. HBM price is the one variable a non-memory holding (NVDA) writes as risk |
| WFE / packaging | AMAT, LRCX, KLA | Same way, correlated with memory; supply-capped 2028; shared China-statute tail |
| Neocloud landlords | NBIS, CRWV, SPCX | Same-way demand and rents; funding structure (prepay vs GPU-lease ABS) is the divergent variable, by issuer credit |
| Custom silicon + optics | MRVL, AVGO (peer), LITE | InP light source scarce; Google unbundling hits the Broadcom turnkey first |
| Software / edge | PLTR, NOW, NET | Complementary |

## Contradiction Check

- **Cross-thesis:** none confirmed. Prefer silence over a false-positive list. **SILENT_DELIVERY.**
- **New this run:** twenty pairs (rows 95–114):
  - Opposite sensitivity: 95, 101, 104, 106, 108, 114.
  - Issuer-credit segment: 97.
  - Risk transfer / natural hedge: 98.
  - Growing pie: 99, 105, 113.
  - Same direction: 96, 100, 102, 103, 111, 112.
  - Timing / mechanism: 107.
  - Segment / ex-book: 109.
  - Shared risk: 110.
- **Change vs 11-16:** count unchanged at 0. The closest call stays on the HBM price variable (row 95 extends 82 / 68) and moved slightly toward real. Row 57 moved away. Row 34 / 59 / 75 gained a priced template (row 97). Internal severity: NBIS rising, SNDK / 285A up to High, LRCX up to Medium-High, 000660 down to Medium-High, PLTR up to Medium.
- **Watch for a future `real=true`:**
  - **Rows 95 / 82 / 68.** Flip if `$deepen NVDA` makes HBM price capture or discount retention a bull / HIGH leg while 000660 keeps the TrendForce path in its bull.
  - **Row 97.** Flips if NBIS's CLOSE is re-specified so GPU-lease ABS growth itself is the failure condition, or if an NVDA / SPCX bull starts requiring neoclouds to fund that way.
  - **Row 107.** Flips if a semicap bull is written to need 2028 DRAM wafer adds that 000660's Bear names as its oversupply wave.
  - **Row 57.** Flips if a contracted NBIS rent print is flat against a Rubin price step and a thesis is rewritten to require falling GPU cost per token.
- **Does not change** conviction or status on any thesis; no thesis file edited.
- **Top pressure-tests (not confirmed contradictions):**
  1. ~25–26 Nov [est.] Bessent export-compliance answer; 1–2 Dec testimony (NVDA; rows 108, 110).
  2. ~30 Nov CRWV first 1.35× DSCR test and the first NBIS 2027 financing print, with its collateral language (rows 97, 34 / 59 / 75).
  3. 2 Dec 08:30 AEDT MRVL Q3; 2–3 Dec UBS (NVDA, LRCX, AMAT, SNDK) (rows 102, 107, 109).
  4. 4 Dec SK hynix–Kioxia conversion close; 8 Dec SPCX lock-up; 9–10 Dec Cochise zoning and Senate Banking (rows 104, 98).
- **Followups:** no append. Nothing confirmed.
- **Evidence base:** Live Portfolio Holdings table (re-read ~19:18 AEDT); `Theses/` frontmatter (44 active); NVDA Bull / Bear / Risks / Key Metrics; 000660 Bull / Bear / Risks / Triggers / Log; NBIS Bull / Risks / Triggers / Log; SPCX Bull / Risks / Triggers / Log; SNDK, 285A, LRCX, AMAT, KLA, MRVL, PLTR Logs for 16–23 Nov; the Research notes linked above; [[Research/2026-11-23 - Insight Surface Scan]]; prior audits.
