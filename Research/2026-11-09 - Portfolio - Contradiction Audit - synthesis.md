---
date: 2026-11-09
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

# Portfolio Contradiction Audit — 2026-11-09

**Biweekly** persist run (Vault Boss, Monday evening pass, ~19:20–19:45 AEDT). It follows today's filings: the Avicena email ingest and `sync-2026-11-09-133320` (~13:36 AEDT), the 7–9 Nov Daily Intel triage syncs (thesis edits stamped 16:52–16:58 AEDT), and the weekday `$surface` that wrote [[Research/2026-11-09 - Insight Surface Scan]] (~19:10 AEDT). It re-checks the 67-row table in [[Research/2026-11-02 - Portfolio - Contradiction Audit - synthesis]] and its four carried flip tests. It then pairs the evidence filed since that note: 66 Research notes, plus thesis edits to 13 of the 14 held names that have a thesis (only KLA's edits are WFE peer colour).

Scope: theses with `status: active` (**44** files from `Theses/` frontmatter, re-enumerated ~19:20 AEDT) intersected with the Live Portfolio Holdings table (**15** lines). It also covers the active semis / AI-infra / memory / neocloud / optical / WFE peers that carry cross-thesis industry claims: AVGO, TSM, AMD, LITE, CRWV, META, VRT, AIXA, ASMI, BESI, NOW. MU, IREN, CRDO and ORCL are `draft`, so they count as colour only. The DRAM ETF is a live Low holding with **no thesis**, so it is industry colour only. Method: `.claude/skills/assumptions/SKILL.md` ## Method + `.claude/workflows/vault-contradictions.js` (enumerate → extract → pair → verify → synthesize → persist). Only `industryLevel` assumptions were paired. The false-positive filter is ruthless: `real=true` only if two bull cases **require** the same industry variable to go opposite ways on the same segment and timing, and the clash cannot be reconciled. Rejected classes: framing, timing, segment, growing pie, complementary layer, same ecosystem, natural hedge, correlation, and opposite *sensitivity* without opposite *requirement*.

Prior runs re-verified, not copied: [[Research/2026-11-02 - Portfolio - Contradiction Audit - synthesis]] (0 confirmed; 67 rejected; closest call row 57, the hyperscaler rent ceiling between NVDA and NBIS; row 66 reclassified the WFE-vs-memory "natural hedge" as correlation); monthly [[Research/2026-11-02 - Portfolio - Coherence Contradiction Audit - synthesis]] (rows 1–56); [[Research/2026-10-26 - Portfolio - Contradiction Audit - synthesis]]; [[Research/2026-10-19 - Portfolio - Contradiction Audit - synthesis]]; internal sleeve [[Research/2026-11-03 - Portfolio - Internal Contradictions - sleeve]].

**Book delta vs 11-02:** **none.** The Holdings table (`Live Portfolio.md` TABLE-START…TABLE-END, re-read 2026-11-09 ~19:20 AEDT; file last modified 31 Oct) still lists **PLTR, NBIS, 000660, NVDA, SPCX, SNDK, 285A, DRAM, NET, 6857, LRCX, AMAT, KLAC→KLA, MRVL, AEHR**: 15 lines, 14 companies plus the DRAM ETF. Weight bands are unchanged: PLTR and NBIS Full; 000660 High; NVDA and SPCX Medium; the other ten Low. No conviction or status edits. No thesis-file edits. No `$sync` / `$graph`. No Grok Build queue. No `.vault-lock*` file was present at write time and `.locks/` was empty.

## Thesis Delta

**Confirmed cross-thesis contradictions: 0.**

The week's evidence did one new thing to the book's coherence: **for the first time, two held theses have written opposite readings of the same variable into their own text.** The variable is the HBM price under Nvidia's custom base die (NVHBM). Korea Invest Insights argues that the ~$7.6B NVHBM base die (2.7% of an assumed $282B 2028 HBM market) sets the price of the other 97%, and that a 10% HBM price move on Nvidia volume is worth $10.5–16.4B [author est.] ([[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]). Today's NVDA Log reads this as support for its §Industry Context "unexercised pricing power" lever. Today's 000660 Log reads the same note as contradicting Bull #2 (the HBM4E premium and materials moat through 2028), puts ₩6.3T of 2028 operating profit on every 10% Nvidia cut [author est.], and flags it without rewriting it.

That is the flip condition the last three audits wrote for rows 25 / 47 / 64. It is **still rejected** (row 68, the new closest call). The NVDA lever lives in §Industry Context as an *unmodelled* upside. It is not in the Bull Case, and NVDA has no Conviction Triggers for it to sit in. NVDA's bull already survived HBM4 contract prices of +121% with GM held, so it does not *require* HBM prices to fall. On timing, NVHBM is a Feynman-era (2028) part, while 000660's 2027 HBM pricing is finalised and >50% of 2027–28 output sits in banded LTAs. What has changed is distance: the clash is now **one trigger-writing session away**. The surface scan's recommended `$deepen NVDA` Conviction Triggers includes an "HBM allocation disclosure" leg. If that session writes HBM price capture as a HIGH leg while 000660 keeps Bull #2's 2028 premium, row 68 becomes `real=true` on the next run.

Fourteen new candidate pairs (rows 68–81) were built from the 3–9 Nov stack and failed adversarial verify. Beyond NVHBM, the stack covers:

- Microsoft re-tiering its external GPU providers (NJ DataOne slip with NBIS named, Nscale option declined, IREN Texas redesign, Oracle rental wind-down)
- the prepay-denominator problem ([[Research/2026-11-08 - NBIS - IREN 90pct GPU Capex Prepayment vs Microsoft Filing - deep-dive]])
- GPU-backed debt at 47% of tracked AI-infra debt, and CoreWeave 2031s at 16.33% vs Meta at 5.85%
- 40 of 41 local data-centre ballot measures going restrictive
- the signed Marvell–Lumentum deal and Irrational Analysis's DSP-flight and 6 m reach claims
- the Solidigm / YMTC / Kioxia listing pause against falling November NAND spot
- SK hynix's ~₩100T return ≈ net cash
- Nvidia prepaying OSAT CoWoS
- Huawei's 960DT pitch on Korean HBM

The 67 prior rows were re-checked. None flipped.

The four carried flip tests:

- **Row 57 (rent ceiling, NVDA vs NBIS).** Did not flip, and it moved *away* from real. The "H100 rents −19%" headline is a panel-composition artefact (like-for-like index +1.3% in three weeks; neocloud trimmed mean $4.14→$4.19; Nebius list $4.50 uncut) per [[Research/2026-11-02 - NBIS NVDA SPCX CRWV - H100 Rental Prices Showing Signs of a Decline 19pct Below October Average - news]]. IREN recontracted older H100s at 2× its prior Prince George rate ([[Research/2026-11-08 - NBIS NVDA - IREN Recontracts H100s at Double Original Price - news]]). Microsoft is pruning providers by **spec and delivery date**, not by price ([[Research/2026-11-07 - NBIS - Microsoft Winds Down Oracle AI Capacity Rental - news]]), so the buyer's lever is schedule, not rent. NBIS's Q3 (13 Nov 00:00 AEDT) is still the test.
- **Row 25 / 47 / 64 (HBM rent transfer, 000660 vs NVDA).** Moved *toward* real; superseded by row 68 above.
- **Row 45 / 61 (vendor credit, NVDA vs NBIS).** Did not flip. Google's credit backstop on TeraWulf's Kentucky campus for Anthropic ([[Research/2026-11-06 - NBIS SPCX - Google Credit Backstop TeraWulf Kentucky Anthropic Campus - news]]) widens the backstopped-vs-self-funded split, but the backstopper is Alphabet, not Nvidia. NVDA's bull still does not make guarantee-driven share load-bearing.
- **Row 34 / 59 (GPU-collateral framing, NBIS vs SPCX).** Did not flip; the trigger problem got larger. GPU-backed debt is now 47% of tracked AI-infra debt (8% in 2025) ([[Research/2026-11-07 - NBIS 000660 SPCX NVDA - AI Daily Roundup Lenders Price AI Risk GPU-Backed Debt - news]]). NBIS's CLOSE leg ("primarily GPU-collateralised") is touched-not-fired and still has no numeric threshold. That is NBIS-internal hygiene. SPCX's on-balance-sheet Apollo lease needs GPU-backed money open; NBIS needs it open too. Row 75.

## Summary

- **Count:** 0 confirmed cross-thesis contradictions (`confirmed_cross_thesis_count: 0`).
- **Candidates reviewed:** **81.** The 67 rows of the 11-02 audit were re-verified against 3–9 Nov evidence, plus **14 new** (rows 68–81). **Rejected:** 81. Every cross-thesis audit filed since 2026-09-07, monthly and biweekly, has returned zero confirmed.
- **Closest call:** **row 68, NVHBM pricing pen (NVDA vs 000660).** It replaces row 57. Both theses now carry opposite readings of the same source in their own Logs. It is rejected only because NVDA's side is unmodelled upside, not a bull requirement, and because the timing is 2028 Feynman vs a banded 2027 book.
- **What escalated (not to `real=true`):**
  - **HBM price-setting migrates to the buyer's design.** Under NVHBM all three makers build on a common TSMC N3 base die, so custom-die stickiness (the DRAM sector note's "not priced" #6) is standardised away. The 52% holder bears the give-back. TSMC's denial of 3D DRAM work ([[Research/2026-11-08 - 000660 NVDA - TSMC Denies Exploring 3D DRAM at Nvidia Request - news]]) cuts the fourth-source overhang but leaves TSMC paid on every base-die path (rows 68, 69).
  - **Microsoft as the single provider-tiering authority.** In one week it tightened oversight after construction delays, with NBIS, IREN and Nscale named and ~140 MW of NJ DataOne slipping into 2027 ([[Research/2026-11-06 - NBIS - Microsoft Tightens Neocloud Oversight NJ DataOne Delays - news]]). It declined Nscale's Texas option ([[Research/2026-11-06 - NBIS - Microsoft Declined Nscale Texas Expansion Option - news]]), pushed IREN's >$4B ARR target into Jan/Feb 2027 with a design change ([[Research/2026-11-07 - NBIS - Microsoft Design Change Delays IREN Texas 4B ARR - news]]), and is winding down Oracle rental on older GPUs. This is NBIS-internal and shared in the same direction with NVDA, SPCX and CRWV (rows 73, 76).
  - **Credit priced off the tenant and the collateral at once.** CoreWeave 2031s at 16.33% vs Meta at 5.85% ([[Research/2026-11-07 - NBIS - CoreWeave Bond Yield Tops 16pct AI Credit Stress - news]]). GPU-backed debt is 47% of the tracked stack. IREN's "90% of GPU capex" prepay is ~32.7% of contract value against Microsoft's 20%, and IREN's CEO ties higher prepay to *lower* credit. NBIS Insight #5's "50–60% of capex" sits on the same non-comparable base (rows 74, 75).
  - **Optical-interconnect consolidation and reach.** Marvell–Lumentum is signed at 4.500x all-stock, ~$115B EV, closing 1H CY28 ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]). Irrational Analysis, which is short MRVL, expects module-maker DSP sockets to leave for Broadcom, Credo, Semtech and MACOM ([[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]). It also puts the 1.6T AEC ceiling at ~5 m, with Credo, Broadcom and Marvell all reportedly failing 6 m ([[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]). These are MRVL-internal plus an ex-book competitive axis (rows 70–72).
  - **NAND: a cushion and a crack in one note.** The Solidigm, YMTC/CCSH and Kioxia ADS listings paused while November spot fell and eSSD took >80% of bits ([[Research/2026-11-08 - 000660 SNDK 285A - Solidigm and YMTC IPOs Stall as Enterprise SSD Booms While November NAND Spot Falls - news]]). Same direction for SNDK, 285A and the NAND leg of 000660. Only the *capital-markets* event splits them (row 78).
  - **SK hynix payout ≈ net cash.** ~₩100T FY26 return ≈ 101% of September net cash, ~12.6% of market value ([[Research/2026-11-07 - 000660 - SK Hynix 75B Payout Plan Roughly Equals Its Net Cash - news]]). It is a downside floor for 000660 and a capital-allocation choice that does not reduce the industry capex the WFE theses need (row 79, extends 66).
- **Data conflicts noted (not contradictions):**
  - LRCX's CLOSE "<22x forward" was touched on TIKR's basis (22x at Thursday's close) against 56.0x NTM in the Live Portfolio table (FMP) and ~35x FY27 in the thesis Summary. The trigger is unmeasurable as written ([[Research/2026-11-08 - LRCX - Lam Research 25 Billion Buyback Authorization - news]]).
  - MRVL's Alaska A ">6 m" sampling claim (§Industry Context, 10-15) against IA's "fails 6 m" (single source, conflicted author).
  - NBIS prepay is on a capex base, not a contract-value base.
  - CoreWeave debt is still carried at four bases (11-02 note).
  - The NBIS print date is 13 Nov 00:00 AEDT (Quartr / surface) vs FMP 12 Nov US; same event.
- **Portfolio read:** The book still points one way:
  - AI capex through 2027, deferred rather than cut (Microsoft re-tiers by spec; Hopper re-rents at 2×)
  - HBM/DRAM level through 2027 at finalised prices
  - NAND level, with spot now leading down on the client half
  - CoWoS, substrate and test scarcity, with Nvidia prepaying OSAT capacity
  - WFE content, still trading as memory beta: in the table week, 000660 fell 8.7%, SNDK 8.0%, 285A 9.3% and DRAM 7.4%, against LRCX −8.2%, AMAT −6.1% and KLAC −5.5%. Today's session co-moved up.

  The new pairs fall into four classes: **opposite sensitivity without opposite requirement** (68, 73, 78, 81), **company structure / capital allocation** (74, 75, 79), **same direction / shared risk** (76, 77) and **complementary layer or ex-book competitive axis** (69, 70, 71, 72, 80).
- **Action:** persist this note only. No conviction or status change; no thesis edits. **No `_followups.md` append.** Nothing was confirmed, and every escalation maps to an existing Open line:
  - `$brief NBIS` / `$stress-test NBIS` before 13 Nov (surface 11-09 #1)
  - `$deepen NVDA` Conviction Triggers (surface 11-09 #2). **Caution from this audit: write any HBM leg as allocation or supply, not price capture, or row 68 turns real.**
  - `$stress-test 000660` (15th scan)
  - `$deepen SNDK` / `$deepen 285A` Triggers
  - `$brief AMAT` before 13 Nov 08:30 AEDT
  - `$deepen LRCX` CLOSE basis
  - DRAM ETF still has no thesis

  Open stands at **114** against a soft cap of 50. ⚠️ `_followups.md` has more than 50 open entries: review or resolve the backlog.

## Evidence

### Confirmed cross-thesis

| Topic | Thesis A claim | Thesis B claim | Evidence favors | Pressure-test |
|---|---|---|---|---|
| — | — | — | **None survived verify** | — |

**Confirmed count = 0.**

### Re-verified rows from the 11-02 audit (1–67)

Rows 1–56 ([[Research/2026-11-02 - Portfolio - Coherence Contradiction Audit - synthesis]]; rows 1–31 originate in [[Research/2026-10-19 - Portfolio - Contradiction Audit - synthesis]], rows 32–44 in [[Research/2026-10-26 - Portfolio - Contradiction Audit - synthesis]]) and rows 57–67 ([[Research/2026-11-02 - Portfolio - Contradiction Audit - synthesis]]) were re-checked against 3–9 Nov evidence and current thesis text. None flipped. Only rows with material movement are listed:

| # | Topic | 3–9 Nov movement | Still not real because |
|---|---|---|---|
| 1 / 49 | Memory shortage clock vs NAND rate of change; prepay as the first tell | November NAND spot falling; eSSD >80% of bits; Apple calls memory pricing "unprecedented" ([[Research/2026-11-05 - 000660 285A SNDK - Apple Unprecedented Memory Warning Micron SK Hynix Trade - news]]); Kioxia record Q2 at 80.4% OPM, half of 2028 left open ([[Research/2026-11-02 - 285A SNDK DRAM 000660 - Kioxia Record Q2 Profit 80p4pct Operating Margin 2027 Allocated Half of 2028 Under LTA - earnings]]) | **Same direction on level, shared risk on spot.** The client half of NAND reprices first for SNDK, 285A and Solidigm alike; no book long needs another's NAND price to fall. |
| 8 / 34 / 59 | Neocloud funding quality; GPU-collateral framing (NBIS vs SPCX) | GPU-backed debt 47% of tracked AI-infra debt; CRWV 2031s 16.33%; SPCX record CDS 286.56bp | **Company structure / NBIS trigger wording.** Both need GPU-backed paper to clear. Row 75. |
| 11 / 18 / 26 / 36 / 53 / 66 | WFE vs memory: correlation, not hedge | Same-week co-move persists; SK hynix payout ≈ net cash; Micron Fab11E construction pause ([[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]]); KLAC packaging process control $1.1B, >70% ([[Research/2026-11-05 - KLAC - Q3 CY2026 AI Advanced Packaging Beat Raise - earnings]]) | **Same direction / correlated.** KLAC's packaging beat is the first non-memory diversifier to print. Row 79. |
| 25 / 47 / 64 | HBM rent transfer, stack height, Rubin share (000660 vs NVDA) | NVHBM share arithmetic; NVDA Log 11-09 adopts the lever reading; 000660 Log 11-09 flags Bull #2 contradicted | **Moved toward real; superseded by row 68.** |
| 29 / 33 / 45 / 61 | Lab self-financing; Nvidia credit hub vs NBIS | Google backstops TeraWulf for Anthropic ($19B / 20y); Nvidia prepays SPIL/ASE CoWoS | **Shared risk / opposite sensitivity.** The new backstopper is Alphabet; Nvidia's balance sheet now also buys supply, not only demand. |
| 46 | Anthropic counterparty concentration | Anthropic reported at 34.5% of SpaceX revenue, 90-day exit from early 2027; government work <10% ([[Research/2026-11-08 - SPCX - Musk Says Government Work Under 10pct of Revenue - news]]); amended S-1: Q3 $17B revenue, $895B commitments ([[Research/2026-11-02 - SPCX NVDA NBIS AVGO - Anthropic Amended S-1 Q3 17B Revenue 895B Commitments - news]]) | **Shared risk, SPCX-internal.** Anthropic is not a named NBIS customer; neither bull needs Anthropic to leave the other. |
| 52 / 62 | MRVL–LITE; Crux TPU cloud / AVGO | Deal signed; Epoch: Broadcom TPU shipments ~doubled to ~2M H100e ([[Research/2026-11-06 - NVDA AVGO - Epoch Broadcom TPU Shipments Double to 2M H100eq - news]]) | **Not opposite requirements; growing pie.** NVDA concedes share inside its bull; AVGO is not held. Rows 70, 71. |
| 57 | Rent ceiling (NVDA vs NBIS) | −19% H100 headline is a panel artefact; IREN H100 at 2×; Microsoft prunes by spec/date | **Moved away from real.** Flip test unchanged: NBIS Q3 flat contracted rents against a Rubin price step, plus a thesis rewrite requiring falling GPU cost per token. |
| 58 | Neocloud delivery as the hyperscaler pacing item | Four Microsoft provider actions in a week; SpaceX Cochise 6 GW application, zoning 9 Dec ([[Research/2026-11-07 - SPCX - SpaceXAI Arizona Cochise County 6GW Campus Application - news]]) | **Opposite sensitivity.** Row 73. |
| 9 / 56 / 67 | NET edge vs centralised compute; NET vs PLTR agent governance | NET Q3 $782.5M (+39%), FY26 raised, Act IV revenue still undisclosed ([[Research/2026-11-07 - NET - Cloudflare Q3 2026 Beat Raise 39pct Growth - earnings]]); PLTR Q3 beat-raise, sequential-slowdown sell-off ([[Research/2026-11-06 - PLTR - Q3 2026 Beat Raise Sequential Slowdown Selloff - earnings]]) | **Complementary layers.** Both prints were company-internal. |
| AEHR / 6857 rows | WLBI incumbent entry vs AEHR | AEHR Q1 FY27 bookings $46.7M, backlog $100.9M, FY27 guide $150M ([[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]); Advantest raises FY outlook on SoC ([[Research/2026-11-05 - 6857 - Advantest AI Demand Higher FY2026 Outlook - news]]) | **Segment.** No Advantest WLBI entry implied; 6857's bull does not need it. |

All other rows: no new evidence that changes the verdict.

### New candidates (adversarial verify → real=false)

| # | Topic | Thesis A | Thesis B | Why not real |
|---|---|---|---|---|
| 68 | **NVHBM base die as Nvidia's HBM pricing pen (NEW, closest call; extends 25 / 47 / 64)** | [[Theses/NVDA - Nvidia]] §Industry Context "unexercised pricing power is the unmodeled margin lever"; Log 2026-11-09: NVHBM "supports" it (10% HBM price = $10.5–16.4B [author est.]) | [[Theses/000660 - SK Hynix]] Bull #2: HBM4E 16-Hi premium at 1.5–2x ASP, 65%+ GM, materials moat through 2028; Log 2026-11-09: NVHBM share arithmetic "contradicts Bull #2" (₩6.3T 2028 OP per 10% cut [author est.]) | **Opposite sensitivity, not opposite requirement, on a split timeline.** The NVDA side is an unmodelled lever outside the Bull Case, and NVDA has no Conviction Triggers. Its bull held GM through HBM4 +121% and needs no HBM price cut. NVHBM is Feynman-era (2028). 000660's 2027 price is finalised and >50% of 2027–28 output is in banded LTAs. The only overlap is Bull #2's "through 2028" tail, which 000660's own Log already flags as internally contradicted. **Becomes real** if (a) `$deepen NVDA` writes HBM price capture or NVHBM margin as a HIGH / bull leg, *or* NVDA 18 Nov confirms NVHBM on Rubin Ultra with a price reset, **and** (b) 000660 keeps Bull #2's 2028 premium unrevised. |
| 69 | **TSMC paid on every base-die path (NEW)** | [[Theses/TSM - Taiwan Semiconductor]] (non-book): HBM base-die foundry expansion; N3 base die on every NVHBM stack | 000660: process + materials moat; custom base dies make share sticky | **Complementary layer.** TSM's bull needs base-die volume, not lower HBM prices; 000660 already buys its base die from TSMC (N12 / 3nm). The adverse mechanism is Nvidia's spec (row 68), not TSMC's share. |
| 70 | **Marvell–Lumentum signed: laser neutrality vs vertical integration (NEW, extends 52)** | [[Theses/LITE - Lumentum]] (non-book, high): arms-dealer laser toll depends on module makers buying from a neutral supplier | [[Theses/MRVL - Marvell Technology]] (held, Low): owned electro-optics; the deal buys the CPO-era InP bottleneck | **Same direction after close; the conflict is internal to each file.** LITE holders receive ~33% of the combined company. Both files log neutrality loss / channel conflict as their own Risk. IA expects DSP flight, not laser flight. MRVL's Risk #11 already says the deal "concedes the DSP-erosion bear premise" (an internal flag; see Strongest internals). |
| 71 | **1.6T DSP socket flight (NEW)** | MRVL: 800G DSP franchise transfers into 1.6T share (OQ #8; LOW leg 3) | [[Theses/AVGO - Broadcom]] (non-book): named destination for DSP sockets and Marvell talent | **Ex-book competitive axis, not a requirement.** AVGO's thesis rates AEC/DSP as "not load-bearing"; its bull does not need Marvell to lose. The claims are single-source and conflicted (author short MRVL). Proposed observable: Innolight or Eoptolink qualifies a non-Marvell 1.6T DSP as primary. |
| 72 | **Copper reach ceiling ~5 m at 1.6T (NEW)** | MRVL: Alaska A 1.6T AEC ">6 m" sampling (Bull #5 / Insight #1) | NVDA: NVLink copper scale-up intact through ≥2027 (Arista: no material scale-up Ethernet revenue 2027, [[Research/2026-11-07 - NVDA - Arista Q3 Beat No Material Scale-Up Ethernet Revenue 2027 - earnings]]); LITE: CPO / laser demand | **Segment.** NVLink copper lives inside the ~2 m rack; the 5–10 m band is an AEC-vs-optics contest that neither NVDA nor LITE requires MRVL to lose. The "fails 6 m" claim conflicts with MRVL's own sampling claim, which makes this an MRVL-internal data conflict. |
| 73 | **Microsoft provider re-tiering (NEW, extends 58)** | [[Theses/NBIS - Nebius Group]]: ≥600 MW active at Q3 (HIGH), ~$17.4–19.4B Microsoft book delivered on schedule; DataOne ~140 MW slips into 2027 | [[Theses/SPCX - SpaceX]]: Colossus capacity rented to Anthropic; ≥2 GW YE26 | **Opposite sensitivity, not requirement.** SpaceX may capture overflow, but its bull needs scarce, priced compute, and a neocloud slip only prolongs that. Microsoft is not SPCX's tenant. NVDA is indifferent to which landlord bills first (shipped-not-billing is shared timing risk). |
| 74 | **Prepay on a non-comparable base (NEW)** | NBIS Insight #5: "~70% of Q2 deals prepaid, covering 50–60% of capex" as the cleaner-than-CRWV funding edge | [[Theses/CRWV - CoreWeave]] (non-book): DDTL / "credit leads equity" | **Company structure.** CRWV's bull does not need NBIS's prepay to be weak, and NBIS's does not need CRWV's credit to break. The finding is NBIS-internal: on IREN's own math, 50–60% of capex may be ~20% of contract value [est.], below Microsoft's own IREN deal. |
| 75 | **GPU-backed debt normalises at 47% (NEW, extends 34 / 59)** | NBIS → CLOSE: "capex gap funded primarily by GPU-collateralised debt" (touched, not fired; no numeric threshold) | SPCX: ~$40B Apollo GPU master lease on balance sheet | **Both need the same market open.** No bull needs GPU-collateral values or spreads to move against another held name. The NBIS CLOSE leg reads normal funding as distress. That is a wording problem inside NBIS. |
| 76 | **Hopper residual value: IREN re-rents at 2× (NEW)** | NVDA: Rubin "shipping in volume" ([[Research/2026-11-08 - NVDA - Jensen Huang Rejects Anthropic China Chip Ban Vera Rubin Shipping in Volume - news]]); Risk 11 needs residual values to hold for the financing platform | NBIS / CRWV: installed-GPU re-rent economics (CRWV HIGH leg 2 re-rent >70%) | **Same direction.** NVDA's bull does not need old GPUs to lose value (Temple 8 residual-value doubt is its *risk*). Strong Hopper re-rents support both. |
| 77 | **Local veto: 40 of 41 ballot measures restrictive (NEW)** | NBIS: 800 MW–1 GW YE26 on greenfield + PA/MO campuses | SPCX: Cochise 6 GW, zoning 9 Dec; NVDA: deployment velocity ([[Research/2026-11-08 - NBIS SPCX CRWV - US Voters Favor Data Center Restrictions in 40 of 41 Local Ballot Measures - news]]) | **Shared risk.** Energised MW gains scarcity value and greenfield gains veto risk for every landlord; no book long gains if another's site is vetoed. |
| 78 | **NAND listings pause: Solidigm / YMTC / Kioxia ADS (NEW)** | 000660 Bull #4: Solidigm IPO re-rating ($6–11B) | [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]: less equity-funded NAND capacity | **Opposite sensitivity on a capital-markets event, same direction on NAND.** 000660 owns Solidigm, so its Bull #4 needs strong NAND just as SNDK and 285A do. The pause defers 000660's unlock without SNDK or 285A *requiring* it. |
| 79 | **SK hynix ~₩100T return ≈ net cash vs WFE memory capex (NEW, extends 66)** | 000660: capital-return floor; supply discipline (Bear #6 names Samsung ₩84.4T as the rank-breaker) | [[Theses/LRCX - Lam Research]] / [[Theses/AMAT - Applied Materials]] / [[Theses/KLA - KLA Corporation]]: 2027 WFE >$200B with memory ~60% of KLA's mix | **Capital allocation, not an opposite bet.** The payout comes after capex (MS: SK hynix 2027 capex +40%). The WFE bulls need aggregate DRAM capex, which Samsung, Micron and CXMT lead. 000660 carries Samsung capex as a *risk*, not a bull premise that tool spend falls. Correlated, as in row 66. |
| 80 | **Nvidia prepays OSAT CoWoS (NEW)** | NVDA: supply bought with the balance sheet ([[Research/2026-11-07 - NVDA - Nvidia Financing Billions SPIL ASE CoWoS Capacity - news]]) | TSM (non-book): CoWoS as a separable $10B+ annuity | **Complementary.** TSM's own text routes overflow to OSATs ("restraint-not-erosion"; SPIL as OSAT-complement, not CoWoS-alternative). AMAT logs the same note as packaging-tool demand. |
| 81 | **Huawei Ascend 960DT on Korean HBM (NEW)** | NVDA Risk 5: China buffer assumes controls keep Ascend memory-starved ([[Research/2026-11-05 - 000660 NVDA - Huawei Ascend 960DT Samsung SK Hynix HBM - news]]) | 000660: China/Huawei volume read vs secondary-sanctions risk ([[Research/2026-11-05 - 000660 - Alleged HBM China Packaging Loophole Junk-Chip Strip - news]]) | **Opposite sensitivity, not requirement.** 000660's bull carries no China HBM volume and logs the diversion as compliance risk. NVDA's guide already excludes China DC. Neither bull needs the other's outcome. The H200 dual gate (Beijing import hold on ~600k units; US approval layer under scrutiny) is NVDA-internal. |

(Rows 1–67 re-verify the prior tables. Rows 68–81 are new. **Total reviewed 81; rejected 81.**)

### Strongest internals

Severity is the bull case against its own Bear / Risks / OQs, re-verified against current thesis text and the 3–9 Nov notes. These are not cross-thesis findings.

| Ticker | Bull needs | Contradicted by | Severity |
|---|---|---|---|
| NBIS | ≥600 MW active at Q3; YE26 800 MW–1 GW; funding cleaner than CRWV (Insight #5 prepay); breadth beyond anchors | Microsoft re-tiering with NBIS named (DataOne ~140 MW into 2027); prepay quoted on a capex base that may be ~20% of contract value [est.]; GPU-backed debt at 47% with the CLOSE leg unthresholded; 364-day Citi bridge; no vendor backstop while Google and Nvidia backstop rivals | **High.** Q3 13 Nov 00:00 AEDT is the binary (CRWV reads first, 11 Nov 09:00 AEDT); `$brief` / `$stress-test NBIS` still unrun |
| 000660 | Bull #2 HBM4E premium through 2028; HIGH ≥60% Rubin; Bull #4 Solidigm unlock; Insight #4 CXMT 2028–29 | Own Log 11-09: NVHBM share arithmetic "contradicts Bull #2"; Solidigm IPO paused (Bull #4 slips); CXMT 4F² ES validation (Insight #4 timing); ~half of 2027–28 output unsigned or banded. Cushion: payout ≈ 101% of net cash | **High.** The thesis now rests on the share leg alone; NVDA 18 Nov 09:00 AEDT is the only venue; `$stress-test 000660` unrun for 15 scans |
| SPCX | AI-campus conversion to durable returns; long-duration CSAs; YE26 ≥2 GW | Anthropic reported at 34.5% of revenue on 90-day paper from early 2027; government <10% removes the sticky base; 1.7 GW energised vs ≥13 GW YE27 target; Cochise and local-veto risk | **High** |
| NVDA | Hyperscaler capex through 2028+; CUDA moat; China as option value | Board probe into Huang / Megaspeed with House GOP briefing 18 Nov (no named successor or COO); US-side H200 licence clawback mode beside Beijing's import gate; NVHBM lever deepens TSMC N3 dependence; still no Conviction Triggers | **Medium-High** (up from Medium). No P&L break: the guide excludes China DC |
| SNDK | Structural ~80%+ GM; Insight #5 AI-PC NAND | November spot falling; client-SSD gains limited; ~half of revenue Edge/Consumer ("case narrows to mix"); prepay −~76% QoQ; no Conviction Triggers | **Medium-High** |
| 285A | Structural deficit → pricing power | +0.8% guide and price governor; spot down; ADS listing undated; no Conviction Triggers | **Medium-High** |
| MRVL | DSP franchise + custom second source; Bull #5 AEC reach | Own Risk #11: the signed deal "concedes the DSP-erosion bear premise"; IA's "fails 6 m" vs own ">6 m"; Ara 1.6T fines / DSP-flight claims (single-source, conflicted); 18-month channel-conflict interim | **Medium** |
| LRCX / AMAT / KLA | Content per wafer; 2027 WFE; China glide | LRCX CLOSE "<22x" unmeasurable (22x / 56x / ~35x by basis); LRCX China 35%; AMAT `conviction: high` vs "medium" prose; sleeve trades as memory beta | **Medium.** AMAT 13 Nov 08:30 AEDT |
| NET | Act IV monetisation | Q3 beat-raise (+39%) but Act IV revenue still undisclosed; no Conviction Triggers | **Medium-Low** (core print strong) |
| 6857 | HBM test-time; services annuity | Raised outlook driven by SoC; "right stock, wrong mechanism"; triggers mis-scaled | **Medium** |
| AEHR | FY27 guide survives CLOSE | **Binary cleared:** bookings $46.7M and backlog $100.9M vs CLOSE <$15M / <$40M; HIGH leg (a), a second AI customer >$5M, still unmet | **Low** (down from Medium) |
| PLTR / KLA | Unchanged | PLTR Q3 beat-raise with sequential-slowdown sell-off, NHS FDP extension reported (MEDIUM (d) not fired); KLA packaging beat | **Low–Medium** |

### Quiet / no-clash clusters

| Cluster | Names | Read |
|---|---|---|
| AI compute platform | NVDA, TSM, 6857, AEHR | Same way on Rubin, CoWoS and test scarcity; Nvidia now prepays OSAT packaging |
| Memory | 000660, DRAM, SNDK, 285A | Same way on level through 2027; NAND spot leads down first; NVHBM is the one variable where a non-memory holding (NVDA) now writes the other side |
| WFE / packaging | AMAT, LRCX, KLA, ASMI, BESI | Same way, and **with** memory; AMAT moving to ~20% of Besi ([[Research/2026-11-06 - AMAT BESI - Applied Materials Accelerates Stake Toward 20pct Besi - news]]) |
| Neocloud landlords | NBIS, CRWV, SPCX | Same-way demand; Microsoft tiers by spec and date; credit priced off tenant and collateral |
| Custom silicon + optics | MRVL, AVGO (peer), LITE, CRDO (draft) | MRVL–LITE now one pending company; MRVL vs AVGO / CRDO is the competitive axis, ex-book |
| Enterprise / defence / edge software | PLTR, NOW, NET | Complementary stack; both held names printed beat-raise |

## Contradiction Check

- **Cross-thesis:** none confirmed. Prefer silence over a false-positive list. **SILENT_DELIVERY.**
- **New this run:** fourteen pairs (rows 68–81):
  - opposite sensitivity: 68, 73, 78, 81
  - company structure / capital allocation: 74, 75, 79
  - same direction / shared risk: 76, 77
  - complementary layer: 69, 80
  - ex-book competitive axis or segment: 70, 71, 72
- **Change vs 11-02:**
  - The count is unchanged at 0.
  - The closest call moves from row 57 (rent ceiling, now *further* from real) to **row 68** (NVHBM, *closer* to real than any prior row).
  - The WFE / memory correlation persists (row 79).
  - AEHR's CLOSE binary cleared.
  - NVDA's internal severity rises to Medium-High.
- **Watch for a future `real=true`:**
  - **Row 68 (NVHBM pricing pen).** Flips if NVDA's Triggers or Bull Case make HBM price capture load-bearing while 000660 keeps Bull #2's 2028 premium. **The pending `$deepen NVDA` is the most likely trigger for this flip.**
  - **Row 57 (rent ceiling).** Flips if NBIS Q3 shows flat contracted or renewal rents against a Rubin price step, and the thesis is rewritten to require falling GPU cost per token.
  - **Row 45 / 61 (vendor credit).** Flips if NVDA's bull makes guarantee-driven share load-bearing against named unbackstopped landlords.
  - **Row 34 / 59 / 75.** Flips only if a bull starts requiring GPU collateral values or tenant spreads to move against another held name.
- **Does not change** conviction or status on any thesis; no thesis file edited.
- **Top pressure-tests (not confirmed contradictions):**
  1. CRWV Q3 (11 Nov 09:00 AEDT): Microsoft renewal, DSCR and debt-base reconciliation; delivery-slip language as the NBIS read-across (rows 73–75).
  2. NBIS Q3 (13 Nov 00:00 AEDT): active MW vs 600; Microsoft delivery language ex-DataOne; prepay % with its base stated; GPU-secured share of the raise; rent trajectory (rows 57, 73–75).
  3. AMAT Q4 FY26 (13 Nov 08:30 AEDT): memory share of FY27 bookings; HBM run-rate; China mix; Besi (rows 66, 79).
  4. NVDA FQ3 FY27 (18 Nov 09:00 AEDT) + House briefing (18 Nov US): Rubin revenue mix; HBM vendor mix and NVHBM timing (Rubin Ultra vs Feynman); contingent credit support (rows 68, 45, 81).
  5. 6857 investor day (12 Nov) and SNDK split trading (20 Nov): mechanism and trigger hygiene, not cross-thesis.
  6. FOMC minutes (19 Nov 06:00 AEDT): 000660 Bull #1 multiple leg.
- **Followups:** no append. Nothing confirmed; escalations fold into existing Open lines. Open **114**, soft cap 50.
- **Evidence base:**
  - Live Portfolio Holdings table, re-read ~19:20 AEDT.
  - `Theses/` frontmatter: 44 `status: active`.
  - Thesis text re-read for this run: NVDA Bull / Bear / Risks / §Industry Context / Log; 000660 Bull / Bear / Log; NBIS, SPCX, CRWV, SNDK, 285A, PLTR, AEHR, NET, 6857, LRCX, AMAT, KLA, MRVL, LITE, AVGO, TSM, AIXA and CRDO Logs; TSM base-die and CoWoS text.
  - The 3–9 Nov Research named above and [[Research/2026-11-09 - Insight Surface Scan]].
  - Prior audits named above.
  - Sector notes: [[Sectors/DRAM & HBM Memory]], [[Sectors/NAND Memory & Storage]], [[Sectors/Semiconductor Capital Equipment]], [[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/Optical Networking & Photonics]], [[Sectors/Custom Silicon & Networking Semiconductors]].
