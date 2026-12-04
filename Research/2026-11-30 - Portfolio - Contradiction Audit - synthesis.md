---
date: 2026-11-30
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

# Portfolio Contradiction Audit — 2026-11-30

**Biweekly** persist run (Vault Boss, Monday evening pass, ~19:25–19:45 AEDT). It follows the 24–30 Nov filings: the SemiAnalysis note on SpaceX cutting Blackwell spot, Nvidia's reinstatement of Huang (23 Nov) and its aftermath, the S&P CreditWatch on Nvidia's AA, the MATCH Act, Goldman's 2028 conventional-DRAM cut, the Trainium3 / custom-HBM5 notes, and [[Research/2026-11-30 - Insight Surface Scan]]. It re-checks the 114-row table in [[Research/2026-11-23 - Portfolio - Contradiction Audit - synthesis]] (which carries rows 1–94 from [[Research/2026-11-16 - Portfolio - Contradiction Audit - synthesis]]) and its flip tests, then pairs the evidence filed since (58 Research notes dated 24–30 Nov, excluding surface scans and audits).

Scope: theses with `status: active` (**44** files, re-counted ~19:25 AEDT) intersected with the Live Portfolio Holdings table (**15** lines), plus the active AI-infra / memory / neocloud / WFE / optical peers that carry cross-thesis industry claims (AVGO, TSM, AMD, LITE, CRWV, META, MU, VRT, ASMI, BESI, NOW). The DRAM ETF has **no thesis**. Method: `.claude/skills/assumptions/SKILL.md` ## Method + `.claude/workflows/vault-contradictions.js` (enumerate → extract → pair → verify → synthesize → persist), industry-level assumptions only, run by hand to the file's spec (no Node execution). Filter unchanged: `real=true` only if two bull cases **require** the same industry variable to move opposite ways on the same segment and timing. Rejected classes: framing, timing, segment, growing pie, complementary layer, same ecosystem, natural hedge / risk transfer, correlation, and opposite *sensitivity* without opposite *requirement*.

**Book delta vs 11-23:** **none.** Holdings table (re-read ~19:25 AEDT; file last modified 31 Oct) still lists PLTR, NBIS, 000660, NVDA, SPCX, SNDK, 285A, DRAM, NET, 6857, LRCX, AMAT, KLAC→KLA, MRVL, AEHR. Weight bands unchanged. Thesis mtimes: most files were touched on 26 Nov (numbers refresh) and 28–30 Nov (sync Log / Risks / Related Research lines). The edits that matter to prior rows are listed below; no thesis gained a Bull-case leg, a Conviction Trigger or a status change on a disputed variable. No Grok Build queue; `.locks/` empty at write time.

## Thesis Delta

**Confirmed cross-thesis contradictions: 0.**

The week's most important new input is not an HBM number. It is **GPU rent on one side and a landlord's own re-let on the other**. On 26 Nov the SemiAnalysis desk note (relayed once, counted once) put SpaceX's small-cluster Blackwell spot down from ~$15 to $10–12/GPU-hr and a ~50,000 H200 block at ~$5 for early 2027 ([[Research/2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s - news]]; [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]]). [[Theses/SPCX - SpaceX]] Risks reads it as "how a landlord behaves when it treats the 90-day post-ramp exit as live". [[Theses/NBIS - Nebius Group]] logs it as "weakened (mild, uncontracted 2028+ re-rent)… not a break of the signed band". Meanwhile Nvidia's own vendor claim, Hopper recontracted "at up to 2× its original price" and B300 rentals up >60% ([[Research/2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news]]), and the 30 Nov used-market note ("Hopper rents near year highs", [[Research/2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive]]) point the other way.

It is **not** an opposite *requirement* (row 115, new). No bull case needs GPU rents to fall. SPCX's cut sits in its Risks and Insights as evidence for its own failure marker (CLOSE: capital-recovery clock fails; LOW: first CSA termination cascade, "evidence-touched, not fired"). NVDA's Bull Case carries no rent leg (the Hopper 2× / B300 +60% facts live in Related Research and Logs, not in Bull; the 11-23 note's "Bull now carries" wording was loose). NBIS's HIGH / LOW / CLOSE legs are power, ARR and funding mix, and its Log says all three are untouched. Three landlords/vendors reading one spot market differently is a **data conflict by tier**: small-cluster Blackwell spot versus signed multiyear Hopper and large-block rates (Musk: sub-~5k-GPU rentals get cheaper while large coherent blocks tighten, [[Research/2026-11-29 - SPCX NVDA - Musk Says Google Wants to Rent More SpaceX Compute on Top of 920M-a-Month 110k-GPU Deal - news]]). The pair flips only if SPCX is rewritten to *require* undercutting neocloud rents to win tenants, or NBIS's bull is rewritten to need rent *inflation* on the soft tier.

**HBM price (rows 95 / 82 / 68): did not flip.** [[Theses/NVDA - Nvidia]] still has no HBM price or discount-retention leg in its Bull Case and still has no `## Conviction Triggers`. [[Theses/000660 - SK Hynix]] keeps the TrendForce path in Bull and logged its 11-25 read that Huang's return "weakens the 13–16 Nov HBM renewal-leverage read". Huang was reinstated on 23 Nov (unanimous board, [[Research/2026-11-25 - NVDA - Nvidia Board Unanimously Reinstates Jensen Huang as CEO After Trump Intervention - news]]), so the 11-23 note's premise for row 114 ("a return is less likely") is superseded. The key-person fork resolved the opposite way, and NVDA's own Risks now carry "Reinstatement resolves the key-person fork, not the compliance discount" (added 2026-11-25). A restored relationship discount makes NVDA *more* able to hold the $3.00–3.30 relationship price, which is a bearish input to 000660's pricing leg only if 000660's bull requires Nvidia to pay above that. It does not: 000660 reads HBM price from three suppliers' LTAs, TrendForce and Apple, and its Log states the HBM-price LOW trigger is untouched.

Twelve new candidate pairs (rows 115–126) were built from the 24–30 Nov stack and failed adversarial verify. The 114 prior rows were re-checked; none flipped. Moves: row 102 moved slightly toward (second NAND-conversion event), rows 97 and 34 / 59 / 75 gained a third issuer (CRWV) on the same instrument, row 114 is superseded by the Huang reinstatement, and rows 57 / 100 are now contested by the spot cut but remain same-direction at the thesis level.

The carried flip tests:

- **Rows 95 / 82 / 68 (HBM price, NVDA vs 000660).** Unchanged. NVDA Risks still carries the TrendForce HBM4 line ("range midpoint ~$4.25/Gb [est.]… above the $3.00–3.30 relationship price") with "No Conviction Triggers section exists to test either item." Flip condition unchanged: `$deepen NVDA` writes HBM price capture or discount retention as a bull / HIGH leg while 000660 keeps the TrendForce path in its bull.
- **Row 97 (GPU-lease ABS, NVDA / SPCX bulls vs NBIS CLOSE).** Did not flip; the template widened. CRWV's Log now carries "banks plan to sell a $4.5B loan backed by GPUs for the Meta contract as early as next week, so the asset-backed GPU market is still open" ([[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]), beside CRWV bonds at lifetime lows ([[Research/2026-11-25 - NBIS NVDA CRWV - CoreWeave Bonds Hit Record Lows Wiping Out the Nvidia-Driven Rally - news]]). That is the issuer-credit split in one week: collateral-backed paper clears for the IG-lessee and the Meta-backed contract, unsecured sub-IG paper does not. NBIS's CLOSE (funding "primarily via GPU-collateralized debt") is untouched in its Log on 24–30 Nov.
- **Row 107 (record Korean capex, 000660 Bear vs LRCX).** Did not flip. Morgan Stanley's 29 Nov split (advanced-logic tool growth 42%→57% in 2027E, memory flat at 40%; [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]]) reinforces the timing reconciliation: memory WFE paid in 2026–27, 000660's bear dated to 2028 bit output.
- **Row 57 (rent ceiling, NVDA vs NBIS).** Moved **toward** neither: rising contracted Hopper rents and falling small-cluster Blackwell spot are both logged, but only NBIS and SPCX carry the second as a risk, and neither requires it (row 115).

## Summary

- **Count:** 0 confirmed cross-thesis contradictions (`confirmed_cross_thesis_count: 0`).
- **Candidates reviewed:** **126** (114 re-verified + **12 new**, rows 115–126). **Rejected:** 126. Every cross-thesis audit since 2026-09-07 has returned zero confirmed.
- **Closest calls:**
  1. **Row 95 / 82 / 68, 2027 HBM price (NVDA vs 000660).** Unchanged; fails on requirement (NVDA bull has no HBM price leg).
  2. **Row 115, GPU rent on the soft tier (SPCX / NBIS / NVDA vendor claim) (NEW).** One spot market, opposite *readings*, but no bull requires falling rents.
  3. **Row 102, NAND conversion capex vs NAND bit discipline (LRCX vs SNDK / 285A).** Same Samsung Xi'an event logged "strengthened (mild)" by LRCX and "weakened (supply)" by SNDK / 285A on 24 Nov (rows 102 and 120). It fails on mechanism and date: conversion tools arrive ~Feb 2027 onward, LRCX's HIGH leg is paid at tool-in, SNDK's pricing is dated to 2027, and the extra bits land after that.
- **Near-misses carried:** row 97 (now three issuers), row 107 (timing).
- **What escalated (not to `real=true`):**
  - **Rent tiers.** Spot Blackwell $10–12 (SpaceX, one desk note), B300 index $7.72→$7.19 over end-Oct to 24 Nov (`[1×]`, [[Research/2026-11-27 - NVDA - Nvidia B300 Chip Exporters Have to Find New Buyers as US Curbs AI Computing Rentals to China - news]]) and Goldman's 0.5–0.75 GW of China-tied capacity to re-lease within 90 days (chatter, [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]) all add soft-tier supply. NBIS, CRWV and SPCX each log it as mild weakening. This is a shared risk across the landlords (rows 116, 117), and the strongest unreconciled cross-thesis *data* conflict in the book.
  - **NVDA governance and credit.** S&P put the AA on CreditWatch Negative over board oversight ([[Research/2026-11-26 - NVDA - Nvidia AA Rating on SP CreditWatch Negative Over Board Oversight - news]]), with three remediation asks that collide with Huang's rejection of a succession plan. NVDA-internal; it sharpens the "vendor credit" rows (45 / 61 / 85) only as a shared risk.
  - **Nvidia allocation gate.** NBIS logs that Nvidia reportedly requires neoclouds to disclose client lists and per-client GPU needs and keeps a right to reclaim hardware if a data-center project slips ([[Research/2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news]], `[1×]`). It is a new route to NBIS's LOW leg and a vendor-leverage point, not an opposite bet (row 123).
  - **Memory duration is now split inside 000660's own file.** Goldman's 2028 conventional DRAM −19% (from −5%) ([[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]]) against Micron Japan's "tighter 2H28" and Samsung booked to 2029 ([[Research/2026-11-29 - 000660 DRAM MU - Micron Japan Head Says Customers Get About Half Their DRAM 2027-28 Tighter Hiroshima 2H28 - news]]). 000660 logs both and leaves the HBM leg and the HBM-price LOW trigger untouched. Internal, not cross-thesis (row 119).
- **Watch for a future `real=true`:**
  - **Rows 95 / 82 / 68.** Flip if `$deepen NVDA` makes HBM price capture or discount retention a bull / HIGH leg while 000660 keeps the TrendForce path in its bull.
  - **Row 115.** Flips if SPCX is rewritten to require undercutting neocloud rents to fill capacity (a price-war bull), or NBIS is rewritten to require soft-tier rent inflation.
  - **Row 97.** Flips if NBIS's CLOSE is re-specified so GPU-lease ABS growth itself is the failure condition, or if an NVDA / SPCX / CRWV bull starts requiring neoclouds to fund that way.
  - **Row 107.** Flips if a semicap bull is written to need 2028 DRAM wafer adds that 000660's Bear names as its oversupply wave.
  - **Row 102.** Flips if LRCX's HIGH leg is dated to NAND *bit* growth in 2027 while SNDK / 285A keep pricing "through 2027" as a bull leg.
- **Does not change** conviction or status on any thesis; no thesis file edited.
- **Top pressure-tests (not confirmed contradictions):**
  1. 1 Dec (US) closed-door House interview of Huang, 2 Dec Teter interview, **3 Dec** public Senate Banking hearing; BIS decision on a Megaspeed designation (NVDA Catalysts, added 2026-11-25 / 2026-11-15; rows 108, 110, 118).
  2. 2 Dec 08:30 AEDT MRVL Q3, with CoWoS and Trainium commentary after DIGITIMES named Broadcom and MediaTek, not Marvell, as 2027 ASIC CoWoS consumers (rows 121, 122); 2–3 Dec UBS (NVDA, LRCX, AMAT, SNDK) carried from 11-23.
  3. 4 Dec Nvidia 10-Q (US ET): receivables, guarantee and commitments notes (rows 97, 110); the CRWV first DSCR test and any NBIS 2027 financing print with its collateral language; the CRWV $4.5B GPU-backed loan sale "as early as next week" (rows 97, 124).
  4. 4 Dec SK hynix–Kioxia conversion close; 8 Dec SPCX lock-up; 9–10 Dec Cochise zoning and Senate Banking (rows 104, 98, carried); MATCH Act December defence-bill rider (row 120).
- **Followups:** no append. Nothing confirmed.
- **Evidence base:** Live Portfolio Holdings table (re-read ~19:25 AEDT); `Theses/` frontmatter (44 active); NVDA Bull / Risks / Catalysts / Log; 000660 Risks / Log; NBIS Risks / Log; SPCX Risks / Log; CRWV, SNDK, 285A, LRCX, AMAT, KLA, 6857, MRVL Logs for 24–30 Nov; the Research notes linked above; [[Research/2026-11-30 - Insight Surface Scan]]; prior audits.

## Evidence

### Confirmed cross-thesis

| Topic | Thesis A claim | Thesis B claim | Evidence favors | Pressure-test |
|---|---|---|---|---|
| — | — | — | **None survived verify** | — |

**Confirmed count = 0.**

### Re-verified rows (1–114)

Rows 1–114 were re-checked against 24–30 Nov evidence and current thesis text. None flipped. Rows with material movement:

| # | Topic | 24–30 Nov movement | Still not real because |
|---|---|---|---|
| 95 / 82 / 68 | HBM price (NVDA vs 000660) | Huang reinstated 23 Nov; 000660 logs "Huang back weakens the 13–16 Nov HBM renewal-leverage read" (weakened, mild); NVDA still has no HBM bull leg or Triggers | **Unchanged.** Risk-vs-Bull; no price leg in NVDA's bull |
| 114 | Huang reinstatement | **Superseded.** The return happened ([[Research/2026-11-25 - NVDA - Nvidia Board Unanimously Reinstates Jensen Huang as CEO After Trump Intervention - news]]); NVDA Risks: "resolves the key-person fork, not the compliance discount" | Opposite sensitivity only; the 11-23 premise (return less likely) is stale |
| 57 / 100 | Rent ceiling (NVDA vs NBIS) | Contracted Hopper / B300 rents up (Nvidia, 30 Nov used-market note) vs SpaceX small-cluster spot cut and B300 index drift | **Same direction at thesis level**; no bull requires falling rent (row 115) |
| 97 | GPU-lease ABS (NVDA + SPCX vs NBIS CLOSE) | CRWV Log: $4.5B GPU-backed loan for the Meta contract to be sold; CRWV unsecured bonds at lifetime lows | **Issuer-credit segment**, now three issuers |
| 34 / 59 / 75 | GPU-collateral framing (NBIS vs SPCX) | NBIS CLOSE untouched on 24–30 Nov; SPCX Risks: spot cut "stretches the CLOSE capital-recovery clock on Hopper-era assets unless D&A lives are short" | **Framing / segment** |
| 102 | NAND capex upcycle vs NAND bit discipline (LRCX vs SNDK / 285A) | Samsung Xi'an conversion (~10k → 50–60k wpm by Nov 2027): LRCX "strengthened (mild)", SNDK and 285A "weakened (supply)" (24 Nov); TrendForce 2027 NAND decline; Samsung / SK hynix Xtacking licence | **Moved slightly toward.** Mechanism and date: tools arrive ~Feb 2027+, bits after; LRCX is paid at tool-in |
| 107 | WFE vs memory capex | MS: advanced-logic WFE +57% (2027E) vs memory flat at 40%; DRAM front-end shipments +58% YTD | **Timing + correlation** |
| 109 | Google buys HBM direct; TPU 8i cut (000660 vs MRVL) | Google TPU v10t custom HBM5, MediaTek base die, no DRAM vendor named | **Same direction** (row 122) |
| 89 / 108 | Export controls | 25 Nov Schumer names tool controls; MATCH Act S.4281 | **Shared risk**; semicap bulls and NVDA both exposed (rows 118, 120) |
| 1 / 49 / 38 | Memory shortage clock vs NAND wafer adds | TrendForce DRAM turn dated 1Q28 base (4Q27 bear) | **Same direction**; DRAM and NAND levels differ |

All other rows: no new evidence that changes the verdict.

### New candidates (adversarial verify → real=false)

| # | Topic | Thesis A | Thesis B | Why not real |
|---|---|---|---|---|
| 115 | **Soft-tier GPU rent: SpaceX spot cut vs rent-up claims (NEW, closest new call; extends 57 / 100)** | [[Theses/SPCX - SpaceX]] Risks (11-26): Blackwell small-cluster spot ~$15 → $10–12, ~50,000 H200 at ~$5 early 2027; "→ LOW (first CSA termination cascade) is evidence-touched, not fired" | [[Theses/NBIS - Nebius Group]] Log (11-26): "weakened (mild, uncontracted 2028+ re-rent)… not a break of the signed band"; [[Theses/NVDA - Nvidia]] Related Research: Hopper up to 2×, B300 +60% | **Opposite readings, not opposite requirements.** SPCX records the cut as its own risk; NVDA's Bull has no rent leg; NBIS's legs are power / ARR / funding. Tier difference (small-cluster spot vs signed blocks) |
| 116 | **Hopper strong vs Blackwell soft inside NBIS (NEW)** | NBIS Log (11-30): used H100 above 2024, "supports the older-vintage cash rate (Insight #6)" | NBIS Log (11-28 / 29): B300 index $7.72→$7.19; soft tier "where NBIS fleets lean" | **NBIS-internal.** "Says nothing about Rubin-tranche ROIC": different vintage, same thesis |
| 117 | **China-tied capacity re-leased to the US (NEW)** | NBIS / [[Theses/CRWV - CoreWeave]] Logs: Goldman 0.5–0.75 GW, ~263k–395k Blackwell-class GPUs, "challenges rental-price assumptions" | NVDA: remote-access rule is a BIS / revenue-geography risk, not a bull leg | **Shared risk.** CRWV adds that clean-book US operators gain relative chip access |
| 118 | **Huang reinstated; S&P CreditWatch (NEW; extends 114)** | NVDA Risks (11-25): key-person fork resolved, compliance discount open; (11-26) AA on CreditWatch Negative | 000660 Log (11-25): reinstatement "Related Research only (market beta)"; renewal leverage "weakened (mild)" | **Opposite sensitivity.** 000660's bull does not need Nvidia to pay more; NVDA's bull has no HBM price leg |
| 119 | **Goldman 2028 DRAM −19% vs Micron Japan / Samsung "tight to 2H28" (NEW; extends 107)** | 000660 Log (11-30): Goldman "quantifies Bear Case #6's commodity roll-over" | 000660 Log (11-29): Micron Japan "~50% fill, 2027–28 tighter, no Micron greenfield tools before 2H28"; LRCX / AMAT memory WFE | **000660-internal and timing.** HBM leg and HBM-price LOW untouched; semicap paid at tool-in |
| 120 | **MATCH Act S.4281 (NEW; extends 89 / 106)** | 000660 Log (11-29): MATCH "would cap YMTC / CXMT greenfield… supply-discipline support" | LRCX / AMAT / KLA Logs: "relative-share positive, total China WFE negative"; LRCX China ~+19% to ~$6B (MS); KLA "weakened (mild, event risk)" | **Opposite sensitivity.** No semicap bull requires Chinese memory greenfield; 000660 does not require a servicing ban. Shared statute tail |
| 121 | **Trainium3 perf/$ (NEW; extends 113)** | NVDA OQ (11-27): Trainium3 2.28× GB300 NVL72 per dollar on AgentX, ~4% higher per-chip throughput, modeled $1.05 vs $2.31 chip-hour; Rubin 3.3× Trainium3 | [[Theses/MRVL - Marvell Technology]] HIGH #2 (≥400K Marvell-packaged Trainium3) untouched; "post does not name Trainium3 design / packaging partner" ([[Research/2026-11-27 - NVDA ALAB AMZN 000660 MRVL - SemiAnalysis AWS Challenger Trainium3 Inference and Microarchitecture Deep Dive - deep-dive]]) | **Growing pie; benchmark-engine conflict.** NVDA's Insight #1 concedes stable at-scale ASIC economics; MRVL needs ASIC units, not NVDA losing share |
| 122 | **Custom HBM5 / base-die via MediaTek (NEW; extends 109)** | 000660 Risks (11-29): MediaTek-designed Google-owned base die makes stacked-DRAM suppliers "more interchangeable" | MRVL Log (11-29): MediaTek named for SerDes + base die + EMIB-T, "no lost socket reported"; DIGITIMES omits Marvell from ASIC CoWoS ([[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]]) | **Same direction.** Both log it as a mild weakening; neither bull needs the other to lose |
| 123 | **Nvidia neocloud allocation gate (NEW; extends 45 / 61 / 85)** | NBIS Risks (11-30): disclose client lists, right to reclaim if a project slips | NVDA Bull (11-21): Rubin demand funded by third-party credit, "not vendor credit" | **Vendor leverage, shared risk.** NVDA is not betting on neocloud slippage; the gate rewards named offtake (NBIS Insights #1 / #5) |
| 124 | **CRWV GPU-backed loan open vs NBIS CLOSE (NEW; extends 97)** | CRWV Log (11-26): asset-backed GPU market still open; $4.5B loan on the Meta contract | NBIS CLOSE: GPU-collateralised debt as the primary gap-funding route | **Issuer credit and contract backing.** Both want the market open; NBIS's edge is prepay |
| 125 | **Apple LTAs: SK hynix signed, Samsung market-linked (NEW; extends 96)** | 000660 Log (11-25): Apple–SK hynix LTA reportedly signed | 000660 Log: Samsung–Apple terms "market-linked, no floor… volume certainty, not price protection" | **000660-internal / same direction.** Level, not sign |
| 126 | **SNDK "NAND has no downside risk" vs TrendForce 2027 NAND decline (NEW; extends 103)** | SNDK OQ (11-26): investor update, China absorbs its own supply | SNDK Risks (11-25): TrendForce 2027 NAND price decline; 285A Logs: "weakened" | **SNDK-internal.** Management claim vs vault's own sourced risk; 285A is same direction |

### Strongest internals

Bull case against its own Bear / Risks / OQs. Not cross-thesis findings.

| Ticker | Bull needs | Contradicted by | Severity |
|---|---|---|---|
| NBIS | Funding cleaner than CRWV; ≥600 MW at Q3; ≥$8B exit ARR | BofA 560 MW YE2026 below the 600 MW HIGH leg (Log 11-24, "approaching a miss, not fired"); soft-tier spot cut and Goldman re-lease supply; new Nvidia reclaim clause adds a GPU-allocation penalty to power slips (DataOne NJ ~140 MW into 2027); Key Metrics "$7 BW spot" unreconciled with the source's ~$15 | **High** (rising; top of book) |
| SPCX | Campus conversion to durable returns; CSA duration | Its own Risks now read a spot cut as the landlord treating a 90-day exit as live; ~$44B five-year hell-or-high-water lease vs CSAs cancellable on 3–6 months; Bull "internal cash" vs "capital access proven" (flagged by its own Log); December child-account primary issuance (~70M new shares at ~$127 [est.], below the $135 IPO price) | **High** (unchanged) |
| NVDA | Hyperscaler capex 2028+; CUDA moat; founder-era edges | S&P AA on CreditWatch Negative; SEC accounting / customer-financing scope that "a Huang return does not de-risk"; stale Risks lines still say the board "will not reinstate Huang" beside the 25 Nov reinstatement bullet; HBM4 cost risk; Trainium3 per-dollar challenge; no Conviction Triggers | **High** (unchanged) |
| SNDK / 285A | Pricing "through 2027" | TrendForce NAND price decline pulled into 2027, Samsung Xi'an conversion, Xtacking licence narrowing CBA differentiation (SNDK "weakened, mild"); SNDK's "margin partly contracted" is "contradicted by analogy" with signed AI-server contracts bending at delivery; 285A has no LTA cover | **High** |
| 000660 | 2027–28 HBM / DRAM pricing; HIGH ≥60% Rubin | Goldman 2028 conventional DRAM −19% and TrendForce DRAM turn from 1Q28 vs Micron Japan / Samsung tight to 2H28 inside one Log; Micron doubling HBM wafer input; custom base-die interchangeability; USTR Section 301 levers (capex mix) | **Medium-High** (unchanged) |
| LRCX | NAND restart; 2028 IDay glide | MATCH servicing ban would land on a ~$6B China base; memory WFE flat at 40% in 2027 vs logic +57% (MS); CLOSE "<22x forward P/E" still Open | **Medium-High** |
| AMAT / KLA | Content per wafer; 2027–28 WFE | MATCH / FDPR reach to installed fleets (KLA inferred, not named); Micron's bigger WFE wave after late 2028 | **Medium** |
| MRVL | Custom + optics; Google leg | MediaTek wins base-die / SerDes on Google v9t / v10t; absent from DIGITIMES ASIC CoWoS list; Q3 print 2 Dec 08:30 AEDT | **Medium** |
| PLTR | Sovereign / NHS durability | No new thesis-grade evidence this window; carried NHS FDP exit dating and obsolete LOW leg (d) | **Medium** |
| 6857 / NET / AEHR | Unchanged | 6857 −12.94% on 25 Nov with the FY26 guide intact (de-rating risk realised, no operating miss); no new thesis-grade evidence for NET or AEHR | **Low–Medium** |

### Quiet / no-clash clusters

| Cluster | Names | Read |
|---|---|---|
| AI compute platform | NVDA, TSM, 6857, AEHR | Same way on Rubin ramp, test and packaging; governance risk sits on the platform |
| Memory | 000660, DRAM, SNDK, 285A | Same direction, different levels: DRAM / HBM duration up, NAND contract down from Q1'27. HBM price is the one variable a non-memory holding (NVDA) writes as risk |
| WFE / packaging | AMAT, LRCX, KLA | Same way, correlated with memory; supply-capped 2028; shared China-statute tail (MATCH) |
| Neocloud landlords | NBIS, CRWV, SPCX | Same-way demand; soft-tier rent and funding structure (prepay vs GPU-lease ABS) are the divergent variables, by issuer credit |
| Custom silicon + optics | MRVL, AVGO (peer), LITE | Google unbundling and MediaTek base die hit the Broadcom / Marvell turnkey first |
| Software / edge | PLTR, NOW, NET | Complementary |

## Contradiction Check

- **Cross-thesis:** none confirmed. Prefer silence over a false-positive list. **SILENT_DELIVERY.**
- **New this run:** twelve pairs (rows 115–126):
  - Opposite readings without opposite requirement: 115, 118, 120, 121.
  - Same direction: 117, 122, 124, 125.
  - Thesis-internal: 116, 119, 126.
  - Shared risk / vendor leverage: 123.
- **Change vs 11-23:** count unchanged at 0. The closest call stays the HBM price (rows 95 / 82 / 68). A new near-call on soft-tier GPU rent (row 115) and a slight move toward on row 102. Row 114 is superseded by the Huang reinstatement. Internal severity: NBIS and SPCX top the book; SNDK / 285A stay High; 000660 unchanged at Medium-High; LRCX unchanged at Medium-High.
- **Data conflicts noted (not contradictions):**
  - Live Portfolio prices are stale (last file edit 31 Oct; `Last refreshed: 2026-10-10 14:22`). The table shows NBIS 221.07 and NVDA 229.28 against sharply lower prints in the vault since; weight bands unaffected. `$numbers` / snapshot refresh needed before any price-based read.
  - Huang status: NVDA Risks lines dated 17–21 Nov ("board will not reinstate Huang", "founder in exile") remain beside the 25 Nov reinstatement bullet; append-only history, not reconciled.
  - GPU spot unit basis: NBIS Key Metrics "$7 BW spot" vs the SemiAnalysis note's ~$15 small-cluster Blackwell spot, flagged unreconciled in NBIS's own Log.
  - NVDA Bull Case does not contain the Hopper 2× / B300 +60% rent facts the 11-23 note attributed to it; they are in Related Research and Logs.
  - HBM share: 000660 §Summary 57% vs ~50% in the 28 Nov Damnang note (000660 Log flags "reconcile, not overwritten").
  - Rubin HBM4 split: LRCX's "~70/30/0" framing vs 60–70 / 25–30 / Micron remainder (LRCX Log 25 Nov).
- **Portfolio read:** the book still points one way. AI capex runs through 2027 and the thesis files now carry the reinstated founder. DRAM / HBM is contracted through 2027–28, with Goldman and TrendForce dating a conventional-DRAM roll-over from 1Q28. NAND carries a dated Q1'27 contract turn. GPU rent is the contested variable: contracted Hopper and large blocks hold, small-cluster Blackwell spot is falling, and funding remains the binding variable for the neocloud landlords. WFE is memory-heavy in 2026, logic-heavy in 2027E, with a statutory China tail.
- **Action:** persist this note only. No conviction or status change; no thesis edits; **no `_followups.md` append**. Every escalation maps to an existing Open line or surface-scan entry.
