---
date: 2026-10-26
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-10-26 (section-targeted, unscoped, active-book focus, incremental vs 23 Oct)

## Thesis Delta

Twenty-five notes landed after [[Research/2026-10-23 - Insight Surface Scan]] (Daily Intel triage on 24, 25 and 26 Oct plus one Substack deep-dive), and the three syncs ran with zero conviction or status changes. The week's evidence splits the AI build into two prices that are now moving in opposite directions: the price of the compute asset is rising (a16z/Ornn H200 rental +~160% from 1 January to mid-October, B200 +~120%, Nebius on-demand H200 list $4.50 → $5.40 from 1 October, per [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]]) while the price of unsecured money to the people who own it is rising faster (neocloud unsecured paper close to 15% and >$60B per GW, per [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]; five data-centre IPOs pulled, per [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]]). The gap between the two is the secured spread, and the cheapest secured print in the category is SpaceX's chip SPV at ~7.75% senior ([[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]), which means GPU-collateralised paper is now the rational funding instrument for any neocloud, and that runs directly into the NBIS CLOSE leg, written when GPU collateral was the distress signal. The second shift is physical: TrendForce puts high-performance substrate lead times at 48–56 weeks and MLCCs at 35 weeks against ~12 in balance, Morgan Stanley puts most new substrate capacity after 2H28, and Patel ranks substrates the worst bottleneck after memory, so the binding constraint on Nvidia's 2027 shipment ambition moves to a layer the book does not own (Ajinomoto, Nittobo, Murata are all theses, none is held). On 000660, the unverified Samsung 'up to 25% premium' ladder probably compares Samsung's 2027 HBM4 ask with SK hynix's current contract rate, which reads as a peer floor for SK's 2027 renewal two days before the 28 Oct print. No conviction or status changes.

## Summary

**ACTIONABLE: yes.** One NEW opportunity (#4, the substrate and passives layer as the 2027–28 volume gate that the book does not own, dated by Murata's 30 Oct print); four UPDATED from 23 Oct, each with a new cross-note link. The execution backlog is the binding constraint: `$stress-test 000660` is recommended for the seventh straight scan and has two days left, `$stress-test SPCX` missed its 26 Oct deadline, and no stress test has run on any holding since 15 Oct.

| # | Opportunity | Book names | Status | Impact | Next skill | Deadline |
|---|---|---|---|---|---|---|
| 1 | 000660: Samsung's '$4.50' is most likely its 2027 HBM4 ask per Gb set against SK hynix's current Nvidia-anchored rate, so SK sits at the bottom of the ladder on contract vintage and its 2027 renewal has the most repricing headroom of the three; the 28 Oct call decides whether that headroom is captured or ceded to NVHBM | 000660, DRAM (+NVDA, MU) | UPDATED (10-23 #3) | High | `$stress-test 000660` (renewal-reset branch) then `$transcript 000660` | 28 Oct |
| 2 | NBIS: rising GPU rents raise collateral value while unsecured neocloud money sits near 15%, so secured GPU paper becomes the cheapest dollar, and the CLOSE leg as written penalises the rational funding choice; Vineland power is energised, leaving funding mix as the residual risk | NBIS (+CRWV, SPCX, BE) | UPDATED (10-23 #1) | High | `$stress-test NBIS` CLOSE-definition branch; propose trigger wording for user decision | 9–10 Nov |
| 3 | NVDA: 97% of the up-to-$108.5B guarantee stack sits on OpenAI, the customer whose first-generation chip beat Blackwell on SemiAnalysis's InferenceX test; Nvidia is underwriting the credit of the buyer most motivated to leave, and still has no Conviction Triggers | NVDA | UPDATED (10-23 #5) | Medium | `$deepen NVDA` Conviction Triggers (guarantee concentration, prepay ÷ revenue) | 18 Nov |
| 4 | Substrates and MLCCs gate Nvidia's 2027 volume through 2H28 while the MLCC names de-rated on the 3M tape (Murata −21.7%, Taiyo Yuden −45.6% on the Watchlist table); the book owns the buyer that prepays the layer, not the layer | 6981, 2802, 3110, 6976 (+NVDA, 000660) | NEW | Medium | `$brief 6981` before 30 Oct; then `$deepen 2802` ABF capacity vs 2H28 | 30 Oct |
| 5 | SPCX: spot $/W is now the single swing variable for both the CFO's <1-year payback and FCF, the marginal $40B is funded around the balance sheet with recourse undisclosed, and Q3 Connectivity OP ~45% does not print the HIGH band | SPCX (+NVDA) | UPDATED (10-23 #2) | Medium | `$stress-test SPCX` (spot-$/W × SPV-recourse × tenant-exit) | 29 Oct FCC vote; 8 Dec unlock |

## Opportunities (ranked)

### 1. 000660: the cheapest HBM on the ladder is the one with the most repricing headroom (UPDATED from 10-23 #3)

- **Topic:** Reframe the 28 Oct print from a share-loss test into a renewal-price test, using Samsung's reported ask as the peer floor SK hynix negotiates its 2027 contracts against.
- **Why now:** [[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]] relays an unverified ladder (Samsung ~$4.50, Micron ~$4.00, SK hynix $3.60–3.80), generation and unit unstated; the note's own analysis traces the '$4.50' to Samsung's 2027 HBM4 annual ask in [[Research/2026-10-03 - 000660 DRAM - Samsung HBM4 3x Bit Price Ask - news]] (mid-to-high ~$4 per Gb vs ~$1.5/Gb HBM3E), and shows that per-GB pricing would imply ~$162 per 36 GB stack, below HBM3E-era levels, so the unit is per Gb. [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: Rasgon says HBM needs three to four times the wafers of DDR5 and new cleanrooms arrive only from 2027 (more 2028–29). [[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]]: the largest buyer says no glut through 2029.
- **Vault connection:**
  1. [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]] put SK hynix's Nvidia HBM4 'sweetheart' rate at ~$3.0–3.3/Gb; set against Samsung's mid-to-high $4 ask, the ladder reads as contract vintage (largest, earliest, Nvidia-anchored volume) rather than product weakness, which is the same mechanism the 10-23 scan found inside Bernstein's crossover (SK hit forecast, Samsung missed by 10%, SK value-per-weight flat since 3Q25, per [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]).
  2. [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]]: PC units −21% Q3 and −27% Q4E fall into the client tier suppliers already starve, so a PC not built releases bits to server and HBM rather than creating a glut (Industry #7 'units down, prices up'); combined with Rasgon's 3–4x wafer intensity, the 2027 bit pool for HBM is supply-capped, which strengthens SK's hand at renewal.
  3. [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]] is the counter-mechanism: a common Nvidia base die makes vendors substitutable, so Nvidia, not Samsung, may set the 2027 price, and the reliability premium Samsung claims is exactly what NVHBM is designed to erase.
- **Model trigger:** Industry #1 (pricing power at the newest bottleneck) + Industry #2 (qualification-gate monopoly hidden behind share data) + L1 (contracted HBM vs rented commodity discipline) + [G-13] (the single variable is SK's 2027 HBM4 contract price per Gb). The bullish reading now rests on three sources agreeing (Samsung ask, Rasgon wafer intensity, Huang), which is the **disconfirm** cue: NVHBM is the falsifying mechanism and the source ladder is unverified.
- **Falsifier:** On 28 Oct SK hynix declines to guide 2027 HBM pricing up, or describes 2027 HBM4 volume as fixed at prior-negotiated rates with Nvidia (rate ≲$3.3/Gb); or a second source confirms the Samsung premium is same-generation, same-vintage current pricing, which would mean SK is cheapest because it is losing the pricing argument.
- **Priced-in check:** Share loss is consensus (−8.7% 1W at 4.7x NTM P/E on the Live Portfolio table, last refreshed ~22 Oct); margin reset partially priced. **Non-consensus:** SK's low current rate is renewal headroom, and the variable is who captures the 2027 reset (SK vs Nvidia via NVHBM), which no Conviction Trigger measures; the LOW leg still needs share loss AND price −10% YoY and cannot fire while price rises.
- **Expected impact:** High (High weight; seventh consecutive scan; two days to the print).
- **Suggested approach:** `$stress-test 000660` before 28 Oct with branches (a) 2027 renewal reprices toward Samsung's ask (SK captures), (b) Nvidia sets price via NVHBM (reset ceded), (c) Samsung reliability premium is real (SK loses pricing power); then `$transcript 000660` on the call, scoring 2027 HBM4 pricing language, LTA cover and Solidigm capex vs buyback ([[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]). Trigger rewrite stays a `/status` decision for the user.

### 2. NBIS: the CLOSE leg now punishes the cheapest dollar (UPDATED from 10-23 #1)

- **Topic:** Test whether the NBIS CLOSE trigger ('funds the capex gap primarily via GPU-collateralised debt') still identifies distress when GPU rents are rising and unsecured neocloud paper sits near 15%, and define 'primarily' before the Q3 print forces the call.
- **Why now:** Unsecured neocloud bonds ~15% (12% coupon at 95) and >$60B per GW, with Patel saying project finance is 'very difficult' without hyperscaler or lab offtake ([[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]); IFR shows Nvidia-backed deals (SB Energy, Firmus) failing to clear and a September 8.875% DC bond near 90 ([[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]]); SpaceX's chip SPV prices secured at ~7.75% and junior at ~8.3% ([[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]); H200 rent +~160% YTD and Nebius H200 list +20% ([[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]]).
- **Vault connection:**
  1. [[Theses/NBIS - Nebius Group]] CLOSE leg treats GPU-collateralised funding as the point where NBIS converges on [[Theses/CRWV - CoreWeave]]; the leg was written when the collateral was a depreciating asset ([[Sectors/Neoclouds & GPU-as-a-Service]] Investor heuristic #3, rental rates −50–70% from peaks). The 2026 tape has two-year-old H200s re-renting above January, so the collateral is appreciating, and a ~700bp gap between the best secured print (~7.75%) and unsecured neocloud paper (~15%) makes secured GPU debt the cheapest dollar available to NBIS, cheaper than a convert that trips the LOW leg.
  2. The two legs therefore remain one funding gap with two exits (10-23 #1), but the exits are no longer symmetric: the LOW leg (>15% dilutive raise in six months) is priced off an equity that fell 15.5% in the week to 22 Oct with 20% short interest, while the CLOSE leg is priced off a collateral pool whose rental value is rising; the trigger set steers management toward the more expensive exit.
  3. [[Research/2026-10-25 - NBIS BE - Bloom First Fuel-Cell Power Block Ready at Nebius Vineland 300MW Microsoft Campus - news]]: the Vineland fuel-cell block (~250 MW guaranteed, up to $2.6B fees) was ready ~5 months after signing, so at the site BNP credits with ~35% of YE26 ARR the binding risk moves from power to hall and GPU commissioning, and power bought as an off-balance-sheet service is opex against AI-cloud margin (LOW leg, adj. EBITDA <35%).
  4. [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]: Goldman's $23B vs Bernstein's $76B gap turns almost entirely on whether customers keep prepaying into 15% credit; Insight #5 (prepay as cheap money) is the same assumption, and CASPA confirms prepay is the only money cheaper than secured GPU paper.
- **Model trigger:** [G-3] reflexivity (equity drawdown raises the cost of the LOW exit, pushing to secured debt, which feeds the credit narrative) + Industry #5 (credit compresses the up-cycle) + [G-10] adversarially (asset-backed lending against rising collateral is the classic late-cycle structure, and GPU rents rose into 2023 before halving). The rent print and the secured-spread print both argue that GPU-secured funding is benign, which is the **disconfirm** cue: H200 rents are a spot series, and Bernstein's case is that prepay disappears exactly when spot turns.
- **Falsifier:** H100/H200 rental indices (a16z/Ornn, CME rental futures) roll over below their 1 January levels before the 10 Nov print, or Nebius terms out the Citi bridge with unsecured or equity-linked paper at ≤10% (which would show the unsecured market is open to NBIS and the CLOSE wording costs nothing).
- **Priced-in check:** Partially priced: generic neocloud credit stress is in the tape (−9.0% 1W on the table, 20% short interest). **Non-consensus:** the market reads 'GPU-collateralised' as distress by analogy to CRWV; on this week's prices it is the cheapest dollar, and the trigger that would force a re-underwrite is mis-specified for that regime.
- **Expected impact:** High (Full weight on medium conviction; open conviction-audit follow-up).
- **Suggested approach:** `$stress-test NBIS` before 9–10 Nov with branches (a) bridge termed out secured at ≤8.5% against rising rents, (b) bridge rolled at SOFR +350bp, (c) convert/ATM that trips LOW; draft a numeric definition of 'primarily' (share of 2026–27 capex funded by GPU-secured debt, plus an LTV or rent-coverage test) for the user to accept or reject via `/status`. No status change.

### 3. NVDA: second-loss lender to the customer building the substitute (UPDATED from 10-23 #5)

- **Topic:** Write NVDA Conviction Triggers that measure guarantee concentration on customers with in-house silicon programmes, not just aggregate vendor-financing exposure.
- **Why now:** Up to $108.5B of gross guarantees (~1.9x Nvidia's $56.6B cash and marketable securities [est.]), 97% on OpenAI and SB Energy, plus $36B of cloud commitments and a $6.3B CRWV backstop ([[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia AI Guarantees 108.5B Gross Exposure SB Energy OpenAI Backstop - news]]); Patel discloses SemiAnalysis's InferenceX run showing OpenAI's first-generation chip ahead of Blackwell, and that Nvidia took a ~10% revenue share on the Lambda–Anthropic cluster ([[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]); ~₩2tn SEMCO substrate prepay ([[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]).
- **Vault connection:**
  1. [[Theses/NVDA - Nvidia]] carries the vendor-financing risk generically; the guarantee note concentrates it on one name, and the CASPA note names that same name as the customer whose own silicon has just beaten Blackwell on one inference benchmark. The guarantee and the substitution threat are the same counterparty, so a successful OpenAI chip ramp lowers Nvidia's share of OpenAI's wallet while Nvidia's credit exposure to OpenAI stays fixed.
  2. Counter-evidence in the same week: [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]] has Google, the ASIC share-taker in UBS's 2027 HBM split, building Vera Rubin into a first-party product with November GA and a 960,000-GPU planned ceiling, and the H200 rent print shows installed-base pricing power two generations back, which contradicts the thesis's own §Mental Models #18 'marginal GPU-hour deflating' read.
- **Model trigger:** [G-3] reflexivity (vendor guarantees support the demand they are meant to finance) + [G-10] (vendor-financed booms: Lucent/Nortel customer financing 1999–2001, where the largest financed customers were also the first to cut orders) + Industry #10 (anchor-customer concentration as a binary survival test, here applied in reverse to the vendor's credit book). Google and the rent tape point bullish while guarantees point bearish; no agreement to disconfirm, so the trigger set is the gap.
- **Falsifier:** Q3 FY27 (18 Nov) discloses guarantee exposure falling or diversifying away from OpenAI, or OpenAI confirms its in-house chip is inference-only at <10% of its 2027 compute plan.
- **Priced-in check:** Partially priced (Rasgon: NVDA vs SOX relative valuation at a historic low). **Non-consensus:** the market discounts demand durability and pricing power; the specific exposure is credit concentration on the customer with the strongest substitution incentive.
- **Expected impact:** Medium.
- **Suggested approach:** `$deepen NVDA` Conviction Triggers before 18 Nov: guarantees ÷ cash and share on any single counterparty, prepaid supply + commitments ÷ revenue, Rubin staged-rack disclosure, MLPerf/InferenceX kill trigger. Then `/status` reaffirm or re-rate is the user's call (open conviction-audit since 16 Oct).

### 4. The substrate and passives layer gates 2027 volume, and the book owns only the buyer (NEW)

- **Topic:** Decide whether the vault should hold a position in the layer that now binds Nvidia's 2027–28 volume (ABF film, T-glass, FC-BGA substrates, small-case MLCC), given that the book's exposure today is the buyer that prepays it.
- **Why now:** [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]: substrate lead times 48–56 weeks, MLCC 35 weeks (vs ~12 balanced); $14.3B of planned substrate investment, much of it after 2H28; SEMCO Sejong mass production September 2028; SEMCO MLCC ASP +13.9% and substrate ASP +18.7% YoY with Q3 OP consensus +148%, while LG Innotek's mobile-camera mix leaves its OP flat. [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: Patel ranks substrates and PCB materials the most severe bottleneck after memory 'because Japanese materials suppliers expand conservatively', constraining accelerators and CPUs for two years.
- **Vault connection:**
  1. [[Theses/2802 - Ajinomoto]] (~95% ABF film share, active, medium, not held) and [[Theses/3110 - Nitto Boseki]] (~90% T-glass, draft, medium, not held) are the 'Japanese materials suppliers' Patel describes; Nittobo already held T-glass price while CCL makers raised 20–30% (10-08 Log), which is allocation over price at the top of a shortage, so the rent may be accruing at the converter (SEMCO, IBIDEN) rather than the monopolist, a variance the Ajinomoto HIGH leg (segment sales >¥150B at >50% margin) will measure.
  2. [[Theses/6981 - Murata Manufacturing]] (active, medium, not held) reports 30 Oct; its HIGH leg needs 5,000+ MLCC per Rubin accelerator and 008004 utilisation ≥95%, and its LOW leg needs lead times below 10 weeks, which the 35-week print moves away from. The Watchlist table shows Murata −21.7% and [[Theses/6976 - Taiyo Yuden]] −45.6% over three months while lead times sit at three times balance, so the tape is pricing smartphone 'chipflation' (the LG Innotek mechanism) over AI-server content.
  3. [[Theses/NVDA - Nvidia]] gained substrates/passives as a fourth 2027 supply chokepoint in §Risks on 26 Oct, and the 000660 Log reads the same constraint as a cap on HBM bit-to-revenue conversion speed; the book is therefore short the bottleneck twice (NVDA pays the prepay, 000660 waits on packages) and long it nowhere. The 10-23 #4 back-end rotation covered test and interposers; this layer sits one step further upstream.
- **Model trigger:** Industry #1 (pricing power migrates to the newest bottleneck) + Industry #8 (architecture transitions remap the bottleneck) + Lens - Value Layer Monopoly §1A (Ajinomoto/Nittobo as layer owners) + Industry #3 and [G-10] adversarially (35-week MLCC lead times are the precondition for 2018-style double-ordering, and the 2018–19 MLCC cycle round-tripped within four quarters once distributors destocked).
- **Falsifier:** Murata on 30 Oct reports AI-server MLCC demand flat QoQ or guides lead-time normalisation, or distributor MLCC inventory rises while lead times stay long (double-ordering rather than consumption).
- **Priced-in check:** Partially priced for SEMCO (Q3 OP +148% consensus); not priced for the Japanese layer owners on the 3M tape. **Non-consensus:** the market reads the AI build as late-cycle and HBM as the only component gate; on this week's lead times the gate is a layer with post-2H28 capacity, which dates pricing power beyond the memory window.
- **Expected impact:** Medium (no current weight; potential new position, and an NVDA volume constraint).
- **Suggested approach:** `$brief 6981` before 30 Oct (AI-server MLCC content per rack, 008004 utilisation, LTA vs distributor inventory, the SEMCO-vs-Murata AI mix); then `$deepen 2802` ABF capacity plan vs the 2H28 substrate wave and Hanwha qualification. Any sizing is a user decision.

### 5. SPCX: one swing variable and one undisclosed recourse term (UPDATED from 10-23 #2)

- **Topic:** Reduce the SPCX stress test to its two binding unknowns: spot $/W (which drives both revenue upside and the CFO's payback) and recourse on the $40B SPV.
- **Why now:** [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX Will Spend 40B in a Single Quarter CFO Payback Less Than a Year - news]]: Q4 capex $35–40B; payback <1 year rests on spot GPU pricing slightly above the $30–50/W range, with no long-term compute contracts; only ~$42B of the $63B backlog converts in 12 months. [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]: off-balance-sheet Atlas SP SPV, junior $25–30B at ~8.3%, ratings 'a few notches from junk'. The 26 Oct event sweep (`_hot.md` Open Questions) records Q3 Connectivity OP ~45% on $5.25B, not the HIGH leg's ~60% adj. EBITDA band, and 'six months of visibility' on CSA tenor. Day-135 unlock (up to 328.4M shares) is today.
- **Vault connection:**
  1. SPCX is the book's long on spot GPU rent and NBIS is its long on contracted rent; the H200 +~160% print in [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia H200 Rental Costs Rise 160 Percent Since January - news]] flatters SPCX first, and the same series rolling over hits SPCX first, so the two Full/Medium weights carry opposite exposure to one variable, which is a hedge only if the rent tape and the credit tape do not turn together.
  2. [[Theses/SPCX - SpaceX]] CLOSE leg (capital-recovery clock fails while Connectivity margin degrades) now has both halves in view: six-month CSA visibility against multi-year D&A, and a Connectivity print below the HIGH band; the SPV moves the capital-recovery question off-balance-sheet, where the 10-Q may not show it, and the xAI 'failed sale-leaseback' precedent says auditors can push it back on.
  3. [[Research/2026-10-24 - SPCX LRCX AMAT KLAC SNDK 285A - Citi SpaceX 90-Day Catalyst Watch Mizuho Buy Lam Pullback SLC NAND Terafab WFE - news]]: Citi's six catalysts are narrative events (Flight 15, Grok cadence, power and mobile detail), none a trigger variable, except '$/W trending above consensus', which is the same spot variable.
- **Model trigger:** [G-8] capital allocation (who funds $35–40B per quarter, and on whose balance sheet) + [G-13] (single operating variable = spot $/W) + Lens - Management and Culture §6 (related-party flows under the Tesla merger committees, carried from 10-23) + [G-10] (large sell-side catalyst lists after unlocks are a haircut cue). Citi and the CFO agree on $/W, which is the **disconfirm** cue.
- **Falsifier:** The Q3 10-Q discloses a non-recourse SPV with no SpaceX guarantee or leaseback, and a CSA amendment with ≥3-year non-cancellable tenor; inverse, any SpaceX guarantee on the SPV junior tranche.
- **Priced-in check:** Partially priced (unlock overhang and funding cost are visible). **Non-consensus:** consensus revenue looks conservative and FCF looks optimistic, and both turn on one spot series the triggers do not name.
- **Expected impact:** Medium (Medium weight; HIGH leg's margin half now unlikely on the Q3 print).
- **Suggested approach:** `$stress-test SPCX` with branches spot $/W −30% from current, SPV consolidated on balance sheet, Google/Anthropic 90-day exit; then `$filing SPCX` 10-Q for SPV recourse and CSA tenor. The 26 Oct deadline passed; next dated tests are the 29 Oct FCC vote and the 8 Dec unlock.

## Blind Spots & Attention

| Gap | Evidence | Why it matters |
|---|---|---|
| NBIS CLOSE leg mis-specified for a rising-collateral regime | Opp #2 | Full weight; the trigger favours the dearer exit |
| `$stress-test 000660` not run | Seventh scan; 28 Oct | High weight; renewal-reset branch untested |
| `$stress-test SPCX` deadline missed | Fourth scan; 26 Oct passed | Spot $/W and SPV recourse untested |
| Book owns no substrate/passives layer | Opp #4 | NVDA and 000660 both wait on it through 2H28 |
| NVDA, SNDK, 285A missing Conviction Triggers | Carried | NVDA now carries concentrated guarantee exposure |
| 6857 and AEHR: zero notes since 23 Oct | Velocity | Both print soon (28 Oct, 2 Nov) with the test-capacity gap unresolved |
| NET research-dark | 0 notes since 23 Oct | Prints 5 Nov; AI Search rate card bills from 1 Nov (10-06 follow-up) |
| `_followups.md` Open > 100 | Soft cap 50 | ⚠️ Backlog; this run updated four entries and added one |

**Research velocity (since 23 Oct scan, filename tickers):** NVDA 16, 000660 13, NBIS 12, SPCX 9, SNDK 8, 285A 6, DRAM 6, LRCX 4, AMAT 3, KLAC 3, PLTR 2, MRVL 2, 6981 1; dark: NET, 6857, AEHR.

**Attention vs conviction:** PLTR is Full weight on high conviction and got two notes (NATO Maven 'no kill switch', UK MoD 'Need for Speed' sole-source lock-in with a conflict-of-interest front), both renewal-positive and politically costlier; `$stress-test PLTR` before 2 Nov is carried. The two Full weights (PLTR, NBIS) have no stress test since 15 Oct.

**Supply-chain correlation:** opps #2, #3 and #5 share one variable, the spread between rising GPU rents and rising unsecured funding cost, with Nvidia as guarantor, SpaceX as the spot renter and Nebius as the contracted renter. Opp #4 is the physical cap under all three: if substrates pace 2027 shipments, rents stay high (supports #2 and #5) and Nvidia's volume is capped (pressures #3).

**Macro exposure:** [[Macro & Technology/AI Datacenter Financing Mechanism Design]] gains a secured-vs-unsecured spread observable (~7.75% SPV vs ~15% neocloud) and [[Macro & Technology/Sustainability of AI Capex]] a guarantee-concentration tripwire. FOMC on 28 Oct (US 10-year >5% per CASPA) lands on the same day as 000660, 6857 and KLAC; October CPI lands with NBIS on 10 Nov. Scenario weights unchanged.

**Registry drift:** `.data/news_stories` not re-mined (lean incremental read); no proposals.

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| [G-3] reflexivity | #2, #3 | Discriminating: funding-mix steering (NBIS) vs vendor guarantees (NVDA) |
| [G-10] base rate | #2, #3, #4, #5 | Used adversarially each time (GPU rent round-trip 2023–24, Lucent/Nortel, 2018 MLCC, post-unlock catalyst lists) |
| [G-13] operating variable | #1, #5 | Contract price per Gb; spot $/W |
| [G-8] capital allocation | #5 | Who funds SPCX capex, and off whose balance sheet |
| Industry #1 / #2 / #3 / #5 / #7 / #8 / #10 / L1 | #1, #4 / #1 / #4 / #2 / #1 / #4 / #3 / #1 | Discriminating |
| Value Layer Monopoly | #4 | Ajinomoto/Nittobo layer test |
| Management & Culture | #5 | Related-party flows, carried |
| Never fired | [G-4] Perez, [G-14] Jevons, Automation & AI Readiness | The rent print (#2) is where Jevons should fire next (H200 demand rising as cost per token falls); PLTR remains where Automation should fire |

## Catalyst skim (light; `_catalyst.md` 2026-10-25, no `$catalyst` rebuild)

| Date | Event | Book relevance |
|---|---|---|
| **26 Oct** | SPCX Day-135 unlock (up to 328.4M shares) | Opp #5 |
| **28 Oct** | 000660 Q3, 6857, KLAC; FOMC (no SEP) | Opp #1; test-capacity gap (10-23 #4) |
| 29 Oct | SNDK; SPCX FCC SCS vote | PC −21% client-SSD exposure; SPCX D2D |
| **30 Oct** | 285A; 6981 Murata | Opp #4 falsifier; YMTC share reconciliation |
| 2 Nov | PLTR, AEHR | Attention gap; WLBI leg |
| 5 Nov | NET | Research-dark |
| 9–10 Nov | CRWV → NBIS Q3; October CPI | Opp #2 falsifier |
| 12 Nov | AMAT Q4 | Cleanroom timing (Rasgon 2027 shells) |
| 18 Nov | NVDA Q3 FY27; FOMC minutes | Opps #1 (Rubin HBM share), #3 |

## Carry-forward (not re-ranked)

- Back-end vs front-end rotation (10-23 #4): Rasgon's ~$155B 2026 WFE with new cleanrooms only from 2027 dates front-end tool shipments to shell completion, and Mizuho's LRCX Buy (PT $360, 2027 revenue +37% vs ~30% consensus) argues the de-rate overshot; `$brief 6857` and `$brief KLAC` before 28 Oct stand.
- NAND sleeve: PC −21%/−27% hurts client-SSD mix at SNDK and 285A more than 000660; YMTC's DRAM programme contests some Fab 3 capacity the vault had booked as NAND overhang; Counterpoint's 16.5% YMTC shipment share vs the theses' 14% (revenue basis) needs reconciling before the 29–30 Oct prints; fold into the open memory-sleeve China `$stress-test`.
- PLTR government share-of-stack (10-20 #4) plus UK MoD procurement lock-in: `$stress-test PLTR` before 2 Nov stands.
