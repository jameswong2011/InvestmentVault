---
date: 2026-10-26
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

# Portfolio Contradiction Audit — 2026-10-26

**Biweekly** persist run (Vault Boss, Monday evening pass after the 2026-10-26 Daily Intel filings, the 2026-10-26 `$sync`, and the weekday `$surface` that wrote [[Research/2026-10-26 - Insight Surface Scan]]). Scope: theses with `status: active` (**44** files) intersected with the Live Portfolio Holdings table (**15**), plus the active semis / AI-infra / memory / neocloud / optical / WFE peers that carry cross-thesis industry claims (AVGO peer-only, TSM, AMD, LITE, CRWV, VRT, ASMI, BESI, NOW; MU draft colour; DRAM ETF is a live Low holding with **no thesis**, so industry colour only). Method: `.claude/skills/assumptions/SKILL.md` ## Method + `.claude/workflows/vault-contradictions.js` (enumerate → extract → pair → verify → synthesize → persist). Ruthless false-positive filter: `real=true` only if two bull cases **require** the same industry variable to go opposite ways and the clash is irreconcilable; reject framing / timing / segment / growing-pie / complementary-layer / same-ecosystem / natural-hedge / opposite-*sensitivity*-without-opposite-*requirement*.

Prior runs re-verified, not copied: biweekly [[Research/2026-10-19 - Portfolio - Contradiction Audit - synthesis]] (confirmed_cross_thesis_count=0; 31 rejected), [[Research/2026-10-12 - Portfolio - Contradiction Audit - synthesis]] (0; 24 rejected), monthly [[Research/2026-10-05 - Portfolio - Coherence Contradiction Audit - synthesis]] (0), internal sleeve [[Research/2026-10-06 - Portfolio - Internal Contradictions - sleeve]].

**Post-10-19 evidence folded** (Research notes dated 2026-10-20 through 2026-10-26). Load-bearing cluster: [[Research/2026-10-26 - Insight Surface Scan]]; [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]; [[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]]; [[Research/2026-10-25 - 285A 000660 DRAM SNDK LRCX - YMTC Enters DRAM With 9600 MTs LPDDR and 4F2 VCT Cell Fab 3 Contingent - news]]; [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]; [[Research/2026-10-25 - NBIS BE - Bloom First Fuel-Cell Power Block Ready at Nebius Vineland 300MW Microsoft Campus - news]]; [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]]; [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia AI Guarantees 108.5B Gross Exposure SB Energy OpenAI Backstop - news]]; [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]]; [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]; [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]]; [[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]]; [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]]; [[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]; [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]]; [[Research/2026-10-23 - NVDA NBIS 000660 DRAM SNDK 285A AMZN - Jassy Says AWS Sold Out 2026 Largely 2027 and a Chunk of 2028 Ahead of Q3 Print - news]]; [[Research/2026-10-23 - PLTR SPCX - Palantir Rules Out Maven Kill Switch as Starshield Stokes European Tech Fears - news]]; [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]; [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]; [[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]]; [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]; [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]; [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]]; [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]]; [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]; [[Research/2026-10-21 - 000660 SNDK 285A LRCX AMAT KLAC DRAM - Samsung SK Hynix Upgrading China Plants Xian 286L Dalian 240L NAND - news]]; [[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]]; [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]]; [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]]; [[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]]; plus the 10-20..10-23 Insight Surface Scans and the remaining 10-20..10-26 Research in the vault listing.

**Book delta vs 10-19:** **none.** The Holdings table (`Live Portfolio.md` TABLE-START…TABLE-END, re-read 2026-10-26 ~19:25 AEDT) still lists **PLTR, NBIS, 000660, NVDA, SPCX, SNDK, 285A, DRAM, NET, 6857, LRCX, AMAT, KLAC→KLA, MRVL, AEHR** (15). AVGO remains peer-only; DRAM ETF still has no thesis. No conviction or status edits. No `$sync` / `$graph`. No Grok Build queue.

## Thesis Delta

**Confirmed cross-thesis contradictions: 0.**

The 10-20..10-26 tape split the AI build into two prices moving opposite ways: the price of the compute asset is rising (H200 rents +~160% YTD; Nebius H200 list $4.50→$5.40; Nebius CRO says compute prices are rising ahead of plan) while the price of unsecured money to the owners of that asset is rising faster (neocloud unsecured ~15%, >$60B per GW, five data-centre IPOs pulled; SpaceX chip SPV secured ~7.75%). Memory moved from a share story to a price-ladder story (Bernstein: Samsung overtook SK hynix in 3Q26 HBM revenue; unverified Samsung ~25% premium; KB: Samsung booked ~80% of 2027 output; Huang: no glut through 2029). The physical bottleneck moved upstream to substrates and MLCCs (48–56 and ~35 week lead times). Solidigm's US IPO was halted.

Thirteen new candidate pairs were built from that stack and the four 10-20..10-26 surface scans. All thirteen failed adversarial verify. The 10-19 table's 31 rejected rows were re-checked against the new evidence; none flipped to `real=true`.

The **row-25 watch** (NVHBM rent transfer, 000660 vs NVDA) was the explicit flip test carried from 10-19. It did not flip. The NVDA thesis now logs Damnang's read that NVHBM shifts HBM price-setting power toward Nvidia over HBM4E/HBM5 (Log 2026-10-21), but the NVDA **Bull Case** still contains no memory-vendor margin-capture leg; its unmodeled-margin lever is GPU pricing and SOCAMM, not HBM price suppression. 000660's bull window still ends at the 2027 renewal. The two theses therefore disagree about a 2028+ variable that only one of them needs, which is a hedge, not a contradiction. The 28 Oct transcript remains the live test.

The closest new call is **row 34 (GPU-collateralised funding)**: the NBIS CLOSE leg treats GPU-secured debt as the convergence-on-CRWV distress signal, while the SPCX thesis records a ~$40B GPU-collateral SPV at ~7.75% senior as the rational funding route. That is two theses **framing** one instrument opposite ways, not two bulls requiring one industry variable to go opposite ways: both benefit from rising GPU collateral values and a reopening credit market. It is an NBIS trigger-definition problem (surface 10-26 #2), held internal.

## Summary

- **Count:** 0 confirmed cross-thesis contradictions (`confirmed_cross_thesis_count: 0`).
- **Candidates reviewed:** **44.** The 10-19 biweekly's 31 rejected rows re-verified against 10-20..10-26 evidence, plus **13 new** (rows 32–44). **Rejected:** 44.
- **What escalated (not to `real=true`):**
  - **HBM price ladder.** Bernstein has Samsung ahead of SK hynix in 3Q26 HBM revenue ([[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]); an unverified expert ladder has Samsung ~$4.50, Micron ~$4.00, SK hynix $3.60–3.80 ([[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]]); Damnang argues NVHBM adds downward pressure on HBM prices ([[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]]). All of this sits inside 000660 (share vs price vs renewal headroom). No second Live thesis is long Samsung or short HBM price.
  - **Memory scarcity, same-way.** Huang says no memory glut through 2029 ([[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]]); KB says Samsung has booked ~80% of 2027 output ([[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]]); AWS is sold out 2026, largely 2027 and a chunk of 2028 ([[Research/2026-10-23 - NVDA NBIS 000660 DRAM SNDK 285A AMZN - Jassy Says AWS Sold Out 2026 Largely 2027 and a Chunk of 2028 Ahead of Q3 Print - news]]). Demand destruction shows up only in PCs (−21% Q3, −27% Q4E, per [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]]), a segment no book long needs.
  - **China supply response.** YMTC enters DRAM on a 4F² vertical-channel cell ([[Research/2026-10-25 - 285A 000660 DRAM SNDK LRCX - YMTC Enters DRAM With 9600 MTs LPDDR and 4F2 VCT Cell Fab 3 Contingent - news]]); Samsung and SK hynix upgrade Xi'an 286L and Dalian 240L NAND ([[Research/2026-10-21 - 000660 SNDK 285A LRCX AMAT KLAC DRAM - Samsung SK Hynix Upgrading China Plants Xian 286L Dalian 240L NAND - news]]). Shared memory risk and WFE China-mix hedge, as in the 10-19 CXMT rows.
  - **Financing.** Neocloud unsecured ~15% ([[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]); data-centre financing freeze ([[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]]); SpaceX chip SPV secured ~7.75% ([[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]); Nebius $3.5B Citi 364-day secured facility with 20% short interest ([[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]]); Nvidia's up-to-$108.5B guarantee stack, ~97% on OpenAI and SB Energy ([[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia AI Guarantees 108.5B Gross Exposure SB Energy OpenAI Backstop - news]]). Shared cost-of-capital risk across NBIS / SPCX / NVDA; rising rents ([[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]]) are the same-way offset.
  - **Upstream bottleneck.** Substrates 48–56 weeks, MLCC ~35 weeks, SEMCO Sejong only from September 2028 ([[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]); Nvidia's six-partner prepay push (substrates 2.5×, test 2×, CPO optics 15×) ([[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]). A shared volume cap on NVDA and on 000660 bit-to-revenue conversion; the book is short the bottleneck twice and long it nowhere (surface 10-26 #4), which is a coverage gap, not a contradiction.
  - **WFE.** Lam Q1 FY27 Dec guide $8.6B and 2027 WFE >$200B ([[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]]) confirms 2027; 2028 remains two broker paths. Micron's CTO calls the 4F² density edge "a bit of a myth" and points to 3D DRAM ([[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]), which softens the 2028 bit-density step against memory while keeping dep/etch intensity for WFE.
  - **Solidigm.** SK hynix halted the Solidigm US IPO and pre-IPO round ([[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]). Row 27's shared NAND-capacity risk eases; 000660 Bull #4 (sum-of-parts crystallisation) weakens internally.
- **Portfolio read:** same-way on AI capex through 2027, HBM/DRAM and NAND tightness through 2027, compute rents, CoWoS/N3/substrate scarcity, and WFE content. The new pairs are **framing differences** (GPU-collateral), **shared risks** (credit, substrates, China capacity, guarantee concentration), **natural hedges** (YMTC DRAM, China NAND upgrades vs WFE), or **growing-pie / complementary tiers** (SpaceX compute vs neocloud, KV-cache tiers beyond HBM).
- **Action:** persist this note only. No conviction/status change. **No `_followups.md` append.** Every escalation already has an Open line from the 10-20..10-26 `$surface` runs (000660 `$stress-test` pre-28 Oct; NBIS CLOSE-definition `$stress-test`; NVDA Conviction Triggers; SPCX `$stress-test`; 6981 `$brief`).

## Evidence

### Confirmed cross-thesis

| Topic | Thesis A claim | Thesis B claim | Evidence favors | Pressure-test |
|---|---|---|---|---|
| — | — | — | **None survived verify** | — |

**Confirmed count = 0.**

### Re-verified rows from 10-19 (1–31)

Rows 1–31 of [[Research/2026-10-19 - Portfolio - Contradiction Audit - synthesis]] were re-checked against the 10-20..10-26 evidence. None flipped. Material movement only:

| # | Topic | 10-26 movement | Still not real because |
|---|---|---|---|
| 1 | Memory shortage clock vs NAND wafer adds | Huang no glut to 2029; KB Samsung 80% of 2027 booked; AWS sold out into 2028 | **Same-direction.** More scarcity on both sides. |
| 2 | Samsung HBM supply elasticity vs SKH premium | Bernstein 3Q26 revenue crossover; unverified Samsung ~25% premium | **Internal share/price fight.** No Live long on Samsung. |
| 6 | Custom XPU vs CUDA moat | OpenAI first-gen chip ahead of Blackwell on one InferenceX run (CASPA) | **Growing pie / workload split.** No NVDA bull premise needs zero ASIC share; becomes an NVDA trigger item (row 33). |
| 8 | Neocloud funding quality NBIS vs SPCX | SPCX SPV secured ~7.75%; NBIS Citi secured bridge | **Company structure.** See row 34. |
| 25 | NVHBM rent transfer 000660 vs NVDA | Damnang NVHBM price-pressure note logged on both theses | **Timing + requirement.** NVDA Bull Case still has no memory-margin-capture leg; 000660 bull ends at 2027 renewal. Flip conditions unchanged. |
| 26 | 4F² 2028 WFE vs memory | Micron CTO "4F² edge a myth"; YMTC 4F² VCT | **Natural hedge.** Density step softer; WFE still gets 3D DRAM / VCT tool intensity. |
| 27 | Solidigm IPO vs SNDK/285A | IPO and pre-IPO round halted | **Shared risk, now smaller.** 000660 pillar weakens internally. |
| 28 | 2028 capex air-pocket vs WFE path | Lam: 2027 WFE >$200B; Musk cuts Tesla capex guide on the global selloff | **Two forecasts, not two theses.** 2027 confirmed; 2028 unchanged. |
| 29 | Lab self-financing + credit repricing | Neocloud unsecured ~15%; financing freeze; rents +160% | **Shared risk, same direction.** |

All other rows (3–5, 7, 9–24, 30–31): no new evidence that changes the verdict.

### New candidates (adversarial verify → real=false)

| # | Topic | Thesis A | Thesis B | Why not real |
|---|---|---|---|---|
| 32 | **HBM price ladder (NEW)** | [[Theses/000660 - SK Hynix]]: 2027 renewal headroom; pricing power under share erosion | — (no Live long needs Samsung to win price or share) | **Internal.** Bernstein crossover, unverified Samsung premium and KB 80%-booked all test 000660's own Insight #1 and LOW leg. No second thesis takes the other side. |
| 33 | **Nvidia guarantee concentration vs neocloud demand (NEW)** | [[Theses/NVDA - Nvidia]]: financed demand; up-to-$108.5B guarantees ~97% on OpenAI / SB Energy | [[Theses/NBIS - Nebius Group]]: lab and hyperscaler overflow demand | **Same direction.** Both need lab demand to stay financed; Nvidia's backstops support the same customer pool NBIS rents to. Concentration on OpenAI (whose own chip beat Blackwell on one test) is an NVDA-internal trigger gap (surface 10-26 #3). |
| 34 | **GPU-collateralised funding (NEW, closest call)** | NBIS: CLOSE leg fires if the capex gap is funded primarily by GPU-collateralised debt | [[Theses/SPCX - SpaceX]]: ~$40B Atlas chip SPV, senior ~7.75%, junior ~8.3%, as the efficient route | **Framing, not opposite requirement.** Both bulls benefit from rising GPU collateral values (rents +160% YTD) and a reopening credit market; neither needs the other's funding to fail. The inconsistency is how two triggers label one instrument. Fix belongs in NBIS CLOSE wording (a user `/status` decision), not a cross-thesis flag. |
| 35 | **Substrate / MLCC bottleneck (NEW)** | NVDA: 2027 Rubin volume | 000660: HBM bit-to-revenue conversion | **Shared risk, same direction.** Package scarcity caps both; neither gains if the other is gated. Coverage gap (book owns no substrate/MLCC name), already surface 10-26 #4. |
| 36 | **YMTC enters DRAM (NEW)** | 000660 / DRAM ETF: bit-supply discipline into 2027 | [[Theses/LRCX - Lam Research]] / [[Theses/AMAT - Applied Materials]]: China tool demand | **Natural hedge.** Extends the CXMT rows. YMTC's DRAM fab is contingent (Fab 3) and LPDDR-first; WFE bulls need tool dollars, not a DRAM glut. |
| 37 | **Micron "4F² is a myth" / 3D DRAM 2027 (NEW)** | LRCX / AMAT: dep/etch intensity on DRAM architecture change | 000660: 2027 scarcity | **Same direction.** A softer 4F² density step reduces bit-supply risk for memory while 3D DRAM keeps tool intensity for WFE. Lowers, not raises, row 26's tension. |
| 38 | **China NAND upgrades Xi'an 286L / Dalian 240L (NEW)** | [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]: NAND supply discipline | 000660 (Dalian owner); LRCX / AMAT / KLA (licensed upgrade tools) | **Shared risk + natural hedge.** 000660's bull does not need NAND bit growth; WFE gets tool dollars either way. Same structure as row 27. |
| 39 | **Memory-price demand destruction (NEW)** | 000660 / DRAM / SNDK / 285A: high contract prices | — (no book long needs PC or phone units) | **Segment.** PC −21% / −27% releases bits to server and HBM; no opposite bull. |
| 40 | **SpaceX 10GW 2027 compute vs neocloud pricing (NEW)** | SPCX: AI campus conversion, 440k Vera Rubin cluster ([[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]]) | NBIS: scarce-compute repricing ([[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]]) | **Growing pie.** Both need compute scarcity and rising rents; SpaceX's capacity is mostly captive (xAI) and its CFO payback math needs high rents too. |
| 41 | **KV cache beyond HBM (NEW)** | SNDK / 285A: NAND / SSD KV-cache tier ([[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]]); [[Theses/MRVL - Marvell Technology]] Photonic Fabric optical memory | 000660: HBM content per GPU | **Complementary tiers.** Offload extends context beyond HBM; HBM remains sold out and is not displaced at the stack. |
| 42 | **Lam 2027 WFE >$200B vs MS 2028 air-pocket (NEW detail on row 28)** | LRCX / AMAT / KLA | Shared 2028 risk to NVDA / 000660 / NBIS | **Two forecasts.** No book thesis is long a 2028 capex decline. |
| 43 | **SpaceX–Tesla merger committees / Tesla capex cut (NEW)** | SPCX: $40B single-quarter spend, CFO payback under a year | — (TSLA not held) | **Internal.** Governance and capital-allocation risk inside SPCX only. |
| 44 | **Starshield / Maven European sovereignty fears (NEW detail on 10-05 row)** | [[Theses/PLTR - Palantir]]: UK MoD sole-source; Maven kill-switch denial ([[Research/2026-10-23 - PLTR SPCX - Palantir Rules Out Maven Kill Switch as Starshield Stokes European Tech Fears - news]]) | NBIS: European roots; US-heavy capacity | **Opposite sensitivity, not opposite requirement.** PLTR's bull is US-led; NBIS's bull is Vineland / Microsoft / US capacity, not EU sovereignty demand. |

(Rows 1–31 re-verify the 10-19 table. Rows 32–44 are new. **Total reviewed 44; rejected 44.**)

### Strongest internals

Severity is the bull case against its own Bear/Risks/OQs. Not cross-thesis.

| Ticker | Bull needs | Contradicted by | Severity |
|---|---|---|---|
| 000660 | 2027 HBM4 renewal reprices up; pricing power survives share loss | Bernstein 3Q26 revenue crossover; KB Samsung 80% of 2027 booked; NVHBM makes vendors substitutable; Solidigm IPO halted (Bull #4 gone for now). Renewal-headroom reading rests on an unverified ladder. | **High.** 28 Oct is the binary; `$stress-test` recommended seven scans running. |
| NBIS | Active MW + exit ARR into 10 Nov on cleaner funding than CRWV | 364-day Citi secured bridge; 20% short interest; neocloud unsecured ~15%; CLOSE leg labels the cheapest dollar as distress. Rents +160% and Vineland power ready are the counterweight. | **High.** Trigger mis-specified for this regime. |
| SPCX | AI campus conversion + Connectivity EBITDA | $40B quarter funded around the balance sheet (recourse undisclosed); largest post-IPO unlock; Tesla merger committees; spot $/W is the single swing variable. | **High.** `$stress-test SPCX` missed 26 Oct. |
| NVDA | Financed demand + CUDA moat | Guarantee stack ~1.9× cash, concentrated on the customer building a substitute; substrates cap 2027 volume; still no Conviction Triggers. Google A5X GA and rent tape offset. | **Medium.** Unfalsifiable at register level. |
| SNDK / 285A | Structural NAND margins | China NAND upgrades; YMTC; no Conviction Triggers. Solidigm halt helps. Prints 29 / 30 Oct. | **Medium-High.** |
| LRCX / AMAT / KLA | Content per wafer; 2027 WFE | Lam confirmed 2027 >$200B; AMAT slid on 2030 plan multiple; 2028 path open. | **Medium.** |
| AEHR | FY27 guide survives CLOSE | −21% 1W; 2 Nov bookings / backlog thresholds; Nvidia prepay push names test 2×. | **Medium.** |
| PLTR / NET / MRVL / 6857 | Unchanged | No new internal break this week. | **Medium.** |

### Quiet / no-clash clusters

| Cluster | Names | Read |
|---|---|---|
| AI compute platform | NVDA, TSM, 6857 | Same-way on Rubin / N3 / CoWoS / substrate scarcity |
| Memory | 000660, DRAM, SNDK, 285A | Same-way scarcity through 2027; Samsung ladder and NVHBM are internal to 000660 |
| WFE / packaging | AMAT, LRCX, KLA | Same-way; China capacity response is a hedge vs memory |
| Neocloud landlords | NBIS, CRWV, SPCX | Same-way demand and rents; cost of capital rising for all |
| Enterprise / defence software | PLTR, NOW, NET | Complementary stack |
| Test adjacency | 6857, AEHR | Different layers; both on Nvidia's prepay list |

## Contradiction Check

- **Cross-thesis:** none confirmed. Prefer silence over a false-positive list. **SILENT_DELIVERY.**
- **New this run:** thirteen pairs (rows 32–44): framing differences, shared risks, natural hedges, growing-pie, complementary tiers.
- **Watch for a future `real=true`:** row 25 (NVHBM rent transfer) and row 34 (GPU-collateral framing). Row 25 flips if the NVDA Bull Case adds HBM price-setting power as a load-bearing claim, or if 000660 extends its bull past 2028 on base-die lock-in. Row 34 flips only if a thesis bull starts **requiring** GPU collateral values to fall (none does).
- **Does not change** conviction or status on any thesis.
- **Top pressure-tests:**
  1. 000660 28 Oct: 2027 HBM4 pricing language, NVHBM participation, Solidigm capex vs buyback (rows 25, 32).
  2. KLAC 28 Oct and FOMC 28 Oct: 2028 path (rows 28, 42).
  3. SNDK 29 Oct / 285A 30 Oct: supply leg vs China upgrades and YMTC (rows 36, 38).
  4. AEHR 2 Nov CLOSE thresholds; PLTR 2 Nov.
  5. NET 5 Nov first Act IV dollars.
  6. NBIS 10 Nov: funding mix vs CLOSE wording (row 34).
  7. NVDA 18 Nov: guarantee concentration and Conviction Triggers (row 33).
- **Followups:** no append. Nothing confirmed. Escalations fold into existing Open lines from the 10-20..10-26 `$surface` runs.
- **Evidence base:** Live Portfolio Holdings table; `Theses/` frontmatter (44 `status: active`); NVDA and 000660 Bull Case text re-read for the row-25 flip test; [[Research/2026-10-26 - Insight Surface Scan]]; prior audits named above; post-10-19 Research named above; [[Sectors/DRAM & HBM Memory]], [[Sectors/NAND Memory & Storage]], [[Sectors/Semiconductor Capital Equipment]], [[Sectors/Neoclouds & GPU-as-a-Service]].
