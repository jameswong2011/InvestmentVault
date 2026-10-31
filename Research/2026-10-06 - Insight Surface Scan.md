---
date: 2026-10-06
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---
# Insight Surface Scan: 2026-10-06

## Thesis Delta

Active book: the 15-row Holdings table in [[Live Portfolio]], unchanged since yesterday (PLTR Full, NBIS Full, 000660 High, SPCX and NVDA Medium, then Low weights in SNDK, 285A, DRAM ETF, NET, 6857, LRCX, AMAT, KLAC→[[Theses/KLA - KLA Corporation]], MRVL, AEHR). TSM is not a holding; the DRAM ETF is the fifteenth row and still has no thesis. Since the 10-05 scan the vault filed nine notes: seven Daily Intel pieces (NBIS Inferize, PLTR Pentagon cessation, Solidigm listing block, AMI Rubin order, Cognition Rubin curve, China memory testers, NET AI Search billing), the CBRS parametric-yield deep-dive, and the monthly [[Research/2026-10-06 - Portfolio - Internal Contradictions - sleeve]] (8 material weakens, 0 breaks). No conviction or status moved anywhere in the book. Prices since yesterday's scan: NBIS $247.31 (+17.4% 1W), MRVL $240.69 (+15.3% 1W), AEHR $99.25 (+30.1% 1W), PLTR $168.98 (−7.4% 1W).

## Summary

Five opportunities, one carried forward with new evidence and four new. The strongest is NBIS: spot and short-tenor GPU-hour prices rose at four operators in a fortnight, yet the only forward price for B200 sits below spot, and with CME rental-index futures now listed the vault for the first time has a market-implied decay rate for the Blackwell vintage that NBIS bought at replacement cost and that Insight #6 still models off a 55% roll step. The second is a legal question nobody in the vault has sized: whether the Anthropic supply-chain-risk designation, upheld 2-1 by the D.C. Circuit on 25 Sep, reaches SpaceX, a top DoD contractor that leases all of Colossus 1 to Anthropic at $1.25B/month. Third, three NAND producers (YMTC, Kioxia, Solidigm) are raising equity explicitly for capacity at a 75–80% margin peak, which bypasses the HBM capital-opportunity-cost brake the NAND sector note relies on. Fourth, China localisation now shows up in the commodity tier of three holdings at once (DRAM test, mature etch/dep, commodity DRAM itself) while every gated tier holds. Fifth, NET's first first-party AI rate card starts billing on 1 Nov, so the Act IV test belongs to the Q4 print, not 29 Oct. ACTIONABLE: yes.

## Opportunities (ranked)

### 1. NBIS / NVDA / SPCX: the Blackwell vintage now has a forward curve, and it slopes down (CARRY-FORWARD, materially updated from 10-05 #2)

- **Topic:** re-mark NBIS Insight #6 (useful life and swap-gain) on the Blackwell vintage against the Silicon Data B200 term curve and CME rental-index futures, using the Cognition per-GPU Rubin curve as the replacement step.
- **Why now:** NBIS on-demand +17–21% from 1 Oct (B200 $7.15→$8.50, reserved untouched), Token Factory PAYG +18.3% from 1 Oct, AWS Capacity Blocks +15% effective 7 Oct, and a CoreWeave ~35% GPU price step per UBS (story log, 5 Oct, Q3 short-duration deals ~$40M annualised revenue per MW) all landed inside 14 days, while [[Research/2026-10-02 - NBIS - GPU Cloud Sept 2026 Rates Glut Falsified - deep-dive]] recorded that B200 term pricing sits below spot and that CME futures (1 GPU × 1 month, cash-settled on Silicon Data daily indices) list from 5 Oct. Rubin supply now has dates: CoreWeave 'hundreds' of GPUs with limited availability today, AMI 20k Rubin GPUs for Q2 2027 delivery.
- **Vault connection:** [[Research/2026-10-06 - NVDA NBIS - Cognition Vera Rubin 4.8x GB200 V100 Useful Life - news]] puts Rubin at ~3.2×→7.2× per GPU over GB200 across the interactivity band (RL 3.1×→6.8×), and calls 4.8× a mid-curve point; NBIS Insight #6 carries a Rubin rack at ~2× GB300 cost, a swap-gain that falls from +$4.6/W (H100→B300) to +$3.3/W at the Rubin hurdle and −$7.0/W at held rents, and a Blackwell fleet bought at ~$70,000 per GPU that it already calls a 'failing return' at replacement cost; [[Research/2026-10-06 - NVDA NBIS - AM Intelligence 20B Capex 20k Rubin GPUs India Malaysia - news]] prices the next buyer at ~$200K per Rubin GPU [1×] and $60–67M/MW against Foxconn's $47M; [[Macro & Technology/AI Datacenter Financing Mechanism Design]] states that no GPU- or compute-backed ABS has ever priced because nobody holds a residual price, and lists first Hopper re-rent prints as the residual leg's first number.
- **Derived step:** a 3.2–7.2× per-GPU gain at roughly 2× the rack cost is at most ~1.6–3.6× per dollar over GB200 [derived, upper bound because GB300 already costs more than GB200], and where energised MW is the binding constraint, as it is for NBIS, the per-watt gain is the larger number, which argues for evicting Blackwell from scarce power earlier than the sweat-the-fleet branch of Insight #6 assumes. The hikes and the curve disagree in a useful way: spot is the trend, the term curve is the mean-reversion forecast, and the gap between them is a daily, public, Blackwell-specific decay estimate.
- **Model trigger:** [G-7] ROIIC (return on the incremental Blackwell dollar against the Rubin alternative), [G-3] mean-reversion vs trend (spot hikes against a downward term curve), Industry #7 cycle phase from units against price (units up and spot price up reads as shortage, a forward curve below spot says the market expects the phase to turn), [G-13] expectations (the curve is the expectation the market already embeds, so the single variable to isolate is the vintage-specific decay against the thesis's roll step). Four operators raising prices in the same fortnight is agreement, so we tested the other side: every hike is on spot or short-tenor product, reserved books are untouched, and none of the hikes speaks to what a two-year-old B200 earns in 2028.
- **Falsifier:** the B200 6–12-month forward (Silicon Data index or CME settles) trades within ~10% of spot through Q4 2026, which would mean the market prices no Blackwell decay beyond the thesis's own roll step and the vintage is not the mispriced variable.
- **Priced-in check:** [[Sectors/Neoclouds & GPU-as-a-Service]] Investor heuristics give consensus as a 'commodity GPU-rental cycle heading into glut' with a 50–70% spot decline; the Sept rates deep-dive already falsified the near-term glut on the index. The term curve below spot is that consensus partly made explicit, but NBIS +17.4% in a week on spot hikes says the tape is pricing the spot leg. Partially priced; the vintage-specific mark is not.
- **Expected impact:** High (NBIS Full; NVDA and SPCX Medium through rental economics and the Colossus lease).
- **Suggested approach:** `$deepen NBIS Key Non-consensus Insights` (add a Blackwell-vintage row to Insight #6 keyed to the B200 term curve; re-run swap-gain with the Cognition band at a ~2× rack), then `$ingest` the CME/Silicon Data contract notice and the UBS CoreWeave note. The Broadcom–Anthropic $42B financing (story log, 6 Oct, score 9) joins yesterday's pending `$ingest` on vendor residual support. Test date: NBIS Q3, 10 Nov (depreciation lives, any Blackwell impairment language).

### 2. SPCX × PLTR: the Anthropic designation has appellate cover, and the book sits on both sides of it (NEW)

- **Topic:** establish whether the §4713 supply-chain-risk designation and Hegseth's 3 March bar on Anthropic dealing with any military contractor, supplier or partner reach commercial compute leases, which decides whether SpaceX (Starshield >$6B in multi-year awards) can keep Anthropic as the sole Colossus 1 tenant.
- **Why now:** DoD confirmed cessation of Anthropic use on 5 Oct, about seven months after a six-month deadline; the D.C. Circuit upheld the designation 2-1 on 25 Sep; Anthropic's IPO investor meetings start 14 Oct with marketing the week of 9 Nov (story log, 3 Oct, 1×), so the public S-1 has to describe the designation's reach; Trump and Amodei met twice in the week before 5 Oct, which keeps a settlement path open.
- **Vault connection:** [[Research/2026-10-06 - PLTR - Pentagon Ceases Anthropic Claude Use Maven DC Circuit - news]] records the 3 March bar and states that neither source addresses cloud or compute leases; [[Research/2026-08-30 - NVDA AVGO SPCX - Anthropic MatX Talks Custom Silicon Hedge - news]] and SPCX Business Model carry the full Colossus 1 buyout at $1.25B/month through May 2029; [[Research/2026-09-30 - SPCX NBIS NVDA - Anthropic IPO 518B Compute SpaceX 845B - news]] has up to ~$84.5B of SpaceX compute commitments, mostly 90-day cancellable; SPCX Q2 AI solutions and infrastructure revenue was $2.194B of $2.561B AI revenue. [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]] is the district-court leg the appellate ruling now partly overrides.
- **Derived step:** $1.25B/month is $3.75B/quarter, ~1.7× SPCX's whole Q2 AI solutions and infrastructure line [derived, 1× inputs], so at full run-rate Anthropic is most of that segment, and a 90-day cancel right means a tenant forced out by a legal bar leaves cheaply. SpaceX expanded with Anthropic after 3 March, so either the bar was read as not reaching compute leases or the district-court injunction was the cover; the appellate ruling on the §4713 track weakens the second reading. For PLTR the same event is defensive: Maven swapped the model in ~7 months and kept the platform, which is [[Sectors/Enterprise Workflow AI & Automation]] heuristic #4 (program-of-record durability) in action, and the residual exposure is Karp's claim that most of Anthropic's public-sector projects run on Palantir (June, 1×), which is unsized.
- **Model trigger:** VLM §2 political ceiling (SPCX Mental Models already flag Starshield government entanglement), Industry #10 anchor-customer binary (SPCX Mental Models name Anthropic as the anchor whose loss is existential to the AI segment), Automation Lens B for PLTR (switching cost survived a forced model swap). Disconfirm: broad secondary bars announced outside the rulemaking process are usually narrowed in implementation, and enforcement against a Musk company in this administration is improbable; we weight this as a low-probability, high-severity leg, not a base case.
- **Falsifier:** Anthropic's public S-1 describes the designation as limited to DoD procurement of Anthropic products with no restriction on counterparties' commercial dealings, or the designation is withdrawn after the Trump–Amodei talks.
- **Priced-in check:** non-consensus by absence. The Neoclouds Investor heuristics treat counterparty concentration as a credit question (cancellability, tenor), not a legal one; the SPCX Consensus line reads Anthropic on Colossus as covered offtake; no note in the vault sizes the bar's reach. For PLTR, the Enterprise Workflow heuristics already price the 'defense-tech premium', so the PLTR read adds little.
- **Expected impact:** Medium for SPCX (Medium weight, binary, low probability); Low for PLTR.
- **Suggested approach:** `$ingest` the D.C. Circuit opinion (scope of the designation and of the 3 March bar, Henderson dissent) and, once public, the Anthropic S-1 risk factors; then `$deepen SPCX Risks` with a 'designated tenant' leg beside the 90-day cancellability already in Capital recovery.

### 3. SNDK / 285A / 000660: NAND is raising equity for capacity at the margin peak (NEW)

- **Topic:** test whether equity raised by single-product NAND issuers funds the 2028 supply wave the SNDK thesis already flags, bypassing the parent-level HBM capital rationing the NAND sector note relies on for its deficit call.
- **Why now:** the Act minority campaign (5 Oct) forces SK hynix to explain Solidigm's listing structure, likely at Q3 on 28 Oct; YMTC says the shortage lasts three more years (story log, 6 Oct), a forecast that conveniently justifies its own expansion; Kioxia's CEO is 'tapping the brakes' on NAND pricing 'as Wall Street beckons' (story log, 25 Sep, headline only); SNDK and 285A report 29–30 Oct.
- **Vault connection:** [[Research/2026-10-06 - 000660 SNDK 285A - Solidigm Nasdaq Listing Minority Shareholder Block - news]] (pre-IPO near final at up to $150B; proceeds for 'new production facilities and R&D'); [[Research/2026-09-19 - 285A SNDK - Kioxia 10B US ADR Placement Prep - news]] (≥$10B ADR to fund a >¥5T, six-year joint Japan plan with SanDisk, Kitakami ¥1.8T); [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]] (~$3.1B of proceeds to production upgrades, GM 76.8%, Wuhan ~200k wpm near full); [[Research/2026-08-12 - 000660 SNDK - SK hynix Solidigm Dalian NAND Expansion - news]] (+50k WSPM) and [[Research/2026-09-19 - 000660 SNDK - Solidigm US NAND Fab Study New York - news]]; the SNDK supply table already shows 2028 rising (P5, Micron Fab 10B, both H2'28, YMTC Wuhan-3) into surplus risk; [[Sectors/NAND Memory & Storage]] says the deficit is 'mathematically protected' while HBM margins exceed ~35%, because HBM ROIC is ~2× NAND at the parent.
- **Derived step:** the sector's discipline argument runs through the parent's capex committee: Samsung and SK hynix starve NAND because each won earns more in HBM. A listed Solidigm, like Kioxia and YMTC, has no HBM alternative, so its marginal dollar goes to NAND by construction. Three NAND equity raises in twelve months, each earmarked for capacity, is the capital-cycle signal that the HBM-margin indicator cannot see. For SNDK the effect is double-edged: Kioxia-led expansion of Flash Ventures pulls SNDK's half of the capex forward and adds to the fixed costs it pays regardless of output, which is the JV deleverage risk the thesis already names.
- **Model trigger:** [G-1] antimatching capital cycle (capital floods in when the asset is most expensive), Industry #3 capital cycle (sprees calibrated to inflated prices), Industry #13 (NAND classified true cyclical). The internal-contradictions sleeve already marks the SNDK ~80% GM floor as weakened by 'NAND loosening first', so this agrees with an existing view, and we disconfirmed: greenfield NAND takes two-plus years, Samsung is not share-seeking in NAND ($2B of $73.2B), and LTA floors (~50% of SNDK FY27 bits under 10 agreements) pre-sell the window. The 2027 leg holds; the 2028–29 leg is what weakens.
- **Falsifier:** Solidigm's filing or SK hynix's Q3 disclosure shows the listing as a parent monetisation with Solidigm capex flat, and no new NAND wafer capacity (Dalian expansion, New York) reaches FID before Kioxia's spring 2027 ADR.
- **Priced-in check:** the NAND Investor heuristics list YMTC capacity as a priced 2027–28 bear case and 'no greenfield until H2 2028' as the non-consensus support; what is not in either list is non-YMTC capacity financed outside the parents' HBM rationing. SNDK −9.1% and 285A −29.8% over three months (but +41.6% and +18.7% over one month) say the tape has begun to discount a peak without naming the supply source. Partially priced.
- **Expected impact:** Medium (SNDK and 285A Low weights; 000660 Bull #4 SOTP; DRAM ETF exposure indirect).
- **Suggested approach:** `$stress-test SNDK` with an 'equity-funded NAND capacity' supply leg against the ~80% GM floor, then `$deepen SNDK Conviction Triggers` (still missing) with a NAND-FID leg; the 09-18 followups for SNDK and 285A Triggers stay open and fold in here.

### 4. 6857 / 000660 / LRCX: China localisation is a commodity-tier phenomenon across three holdings (NEW)

- **Topic:** re-specify 6857 Risk #7 from a BIS binary (~$500M of revenue) to a share bleed in commodity DRAM test, and read the same pattern into LRCX's domestic China revenue and 000660's commodity DRAM profit centre.
- **Why now:** TBSTest's TM8000 has run DRAM CP and FT in volume since 2024 (300+ systems, ~15% of China memory ATE 2026E); Advantest, KLA and SK hynix all report on 28 Oct and LRCX on 21 Oct; the October BIS update cycle is a dated 6857 catalyst.
- **Vault connection:** [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]] (China memory ATE >80% imported; Advantest 61% of a $2.1B 2025 market by its own figure; $2.5–3B in 2026; Seichi RMB1,576M contract; no Chinese HBM FT adoption); 6857 thesis geographic mix (China 14% FY2024) and Risk #7; [[Sectors/Semiconductor Test Equipment]] Key industry question #5 (parametric and wafer test 'likely lost to domestic by 2030'), which this note puts two to six years early for memory; yesterday's Lam June quarter (China 26% from 34%, domestic customers down) in [[Research/2026-10-05 - Insight Surface Scan]]; [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]] and [[Research/2026-09-10 - 000660 - CXMT HBM3E Yield Stuck Near 25pct - news]]; [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]] (commodity DRAM GM now above HBM).
- **Derived step:** Industry #16 says treat China as a parallel market, but the book's exposure is asymmetric by tier: every gated tier (HBM FT, leading-edge inspection, EUV-dependent nodes) holds, and every commodity tier (DRAM CP/FT, DDR burn-in, mature etch and deposition) is already being substituted. 000660 has the most at stake: the layer it now earns most on is the layer CXMT can expand without Western back-end tools, from ~10% global DRAM share, while CXMT's HBM3E yield near 25% keeps the gated tier safe.
- **Model trigger:** Industry #16 (parallel China market), Industry #2 (qualification gate; share loss starts at the ungated periphery), Industry #14 (reclassification of the commodity tier), L1 (contracted DRAM vs China spot). Disconfirm: test intensity per bit is rising faster than bits, so China memory test spend can grow even as Advantest's share falls, and Advantest's 61% of a market growing to $2.5–3B is still growing.
- **Falsifier:** Advantest's 28 Oct print shows China revenue share flat or higher year on year with China memory test growing; for LRCX, yesterday's falsifier stands (China mix back above 30% with domestic customers growing on 21 Oct).
- **Priced-in check:** the Semiconductor Test Investor heuristics state that 'China export controls help, don't hurt, Western ATE' and dismiss Chinese ATE as too far behind, so commodity-tier substitution in volume is non-consensus; the counterweight is that the 6857 thesis rests on HBM test time, where nothing has moved.
- **Expected impact:** Medium-Low (6857 Low weight; 000660 High weight but indirect through CXMT supply).
- **Suggested approach:** `$deepen 6857 Risks` (China channel as share bleed, alongside the open price-level rebase from the 10-02 conviction audit), fold a CXMT back-end leg into the memory-sleeve `$stress-test`, and `$transcript 6857` on 28 Oct.

### 5. NET: the first first-party AI rate card dates Act IV to Q4 (NEW; updates the 10-01 NET carry)

- **Topic:** create NET Conviction Triggers (none exist) with a dated Q4 2026 leg keyed to the first two billed months of AI Search, using 'margin where Cloudflare owns the pipeline, zero where it aggregates' as the testable split.
- **Why now:** AI Search went GA on 1 Oct and bills from 1 Nov ($0.75 per 1M tokens ingested, $2.00 per GB-month stored, $0.75 per 1k queries); the 29 Oct Q3 print contains zero billed AI Search; the 2 Oct Web Search API resells providers at $0.25–7 per 1k with no markup.
- **Vault connection:** [[Research/2026-10-06 - NET - Cloudflare AI Search Starts Billing November 1 - news]] ($2.00/GB-month is ~133× R2's $0.015 [est.]; embedding and reranking moved off the Workers AI bill); [[Research/2026-10-05 - NET - Cloudflare Web Search API Agent Pricing - news]]; the internal-contradictions NET row (Act IV $0 disclosed, G&A 10%→11% vs a 3–5% target); NET's 70% GM floor against 71.8% in Q2; FY26 guide $2.864–2.870B.
- **Derived step:** the two launches split NET's AI monetisation into the two forms a value-layer platform can take: an aggregated pipe at zero margin and an owned pipeline priced at a storage multiple two orders of magnitude above its own object store. Insights #1 and #3 call these a 'wedge' without a dated observable; billing from 1 Nov gives Q4 two months of revenue, which is the first point at which the owned-pipeline margin can appear in reported numbers.
- **Model trigger:** VLM §1B pricing-power evidence, [G-12] cohort economics (free allotment converting to metered usage with no minimums), Automation Lens B (execution-path control). Disconfirm: AI Search is small; even generous adoption is ~1% of the FY26 guide [est.], so the test is of pricing structure, not of the revenue line.
- **Falsifier:** the Q4 2026 print (Feb 2027) still discloses no first-party AI-platform revenue or usage figure and GM falls below 71%.
- **Priced-in check:** the [[Sectors/Cybersecurity]] Investor heuristics price platform displacement and AI-threat TAM and are silent on NET's developer-platform monetisation, so the check falls back to the thesis: Act IV contributes $0 to a guide the market already holds. Unpriced, and small.
- **Expected impact:** Low-Medium (NET Low weight).
- **Suggested approach:** `$deepen NET Conviction Triggers` (create, with a Q4 AI Search leg and the 70% GM floor), updating the 10-01 Monetization Gateway followup.

## Carry-forward items (not re-ranked)

| From | Item | Change since 10-05 | Status |
|---|---|---|---|
| 10-05 #1 | 000660 commodity-DRAM floors vs HBM-keyed triggers | Solidigm structure and the extra Q3 return package now also land on 28 Oct; CXMT commodity supply joins as Opp 4 | Open; test 28 Oct |
| 10-05 #3 | PLTR NHS December + sub-national substitution | Maven shows the defence side keeps the platform when the model changes; the civilian side is where platform substitution appears | Open; `$deepen PLTR Conviction Triggers` still owed |
| 10-05 #4 | MRVL 1.6T DSP Samsung-fab exposure | The CBRS deep-dive notes the MRVL DSP demo ran under aggressive cooling, which supports the 'power above air-cool band' caveat | Investor Day 6 Oct US (7 Oct Sydney); `$transcript MRVL` |
| 10-05 #5 | LRCX China 26% unrecorded | Folds into Opp 4's tier pattern | Open; test 21 Oct |
| 10-02 | AEHR Q1 FY27 first live print | Story log carries headline-only items (24 Sep 'pops 40% after-hours on earnings beat'; 25 Sep '160–200% revenue growth' guide) and the vault has no earnings note; AEHR +30.1% in a week | Verify print status before scoring the CLOSE leg; `$transcript AEHR` |

## Evidence

| Datapoint | Value | Source | Confidence |
|---|---|---|---|
| NBIS B200 on-demand | $7.15→$8.50/hr from 1 Oct; reserved untouched | [[Research/2026-09-17 - NBIS - Nebius Oct1 On-Demand GPU Price Hike - news]] | 1× vendor page |
| B200 term vs spot | term below spot; CME futures list from 5 Oct | [[Research/2026-10-02 - NBIS - GPU Cloud Sept 2026 Rates Glut Falsified - deep-dive]] | 2× |
| CoreWeave GPU price step | ~35%; Q3 short-duration ~$40M/MW annualised | story log 5 Oct (UBS), no vault note | 1×, unfiled |
| Rubin vs GB200 per GPU | 3.2×→7.2× (interactivity), RL 3.1×→6.8× | [[Research/2026-10-06 - NVDA NBIS - Cognition Vera Rubin 4.8x GB200 V100 Useful Life - news]] | vendor/customer |
| AMI Rubin order | 20k GPUs, ~70MW, Q2 2027; ~$200K/GPU [1×] | [[Research/2026-10-06 - NVDA NBIS - AM Intelligence 20B Capex 20k Rubin GPUs India Malaysia - news]] | 1× |
| Anthropic Colossus 1 | $1.25B/month to May 2029; up to ~$84.5B mostly 90-day | SPCX thesis; [[Research/2026-09-30 - SPCX NBIS NVDA - Anthropic IPO 518B Compute SpaceX 845B - news]] | S-1 / press |
| Designation | upheld 2-1, D.C. Circuit, 25 Sep; DoD ceased 5 Oct | [[Research/2026-10-06 - PLTR - Pentagon Ceases Anthropic Claude Use Maven DC Circuit - news]] | BBC primary |
| NAND equity raises | Solidigm up to $150B val.; Kioxia ≥$10B ADR; YMTC ~$3.1B to production | Opp 3 notes | 1–2× each |
| China memory ATE | Advantest 61% of $2.1B; TBSTest ~15% of China 2026E | [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]] | TrendForce / company |
| NET AI Search | $2.00/GB-month ≈133× R2 [est.]; bills from 1 Nov | [[Research/2026-10-06 - NET - Cloudflare AI Search Starts Billing November 1 - news]] | vendor docs |

## Contradiction Check

- **Opp 1 vs NBIS Insight #6:** the insight's Blackwell row assumes a 55% roll step and a −5%/yr plateau; the term curve is the first external number that can confirm or break it. Not yet a contradiction, because the curve's depth beyond six months is unrecorded.
- **Opp 2 vs SPCX Insight #2 Consensus line:** the thesis treats Anthropic as covered offtake; the 3 March bar plus the appellate ruling make that coverage legally contingent. Weakens, does not break.
- **Opp 3 vs the NAND sector heuristic:** 'deficit protected while HBM margins >35%' holds for Samsung and SK hynix and fails for listed single-product NAND issuers. Weakens the heuristic's scope.
- **Opp 4 vs the Semi Test heuristic:** 'China controls help Western ATE' fails in commodity memory test. Contradicts for that tier only.
- **No break-level contradiction** in any held thesis; no trigger fired.

## Portfolio scan

**Blind spots.** The DRAM ETF is a live holding with no thesis (open since 09-18). NVDA, SNDK and NET still have no Conviction Triggers, and all three appear in today's ranking. No vault note covers the CoreWeave 35% step, the Broadcom–Anthropic $42B financing, or the CME contract spec, although all three are in the story log.

**Supply chain.** Rubin arrival (CoreWeave now, AMI Q2 2027) is the common input to Opp 1 (Blackwell residual), NVDA (mix) and 000660 (HBM4 share, 28 Oct). Opp 3 and Opp 4 meet in 000660: Solidigm NAND capacity and CXMT commodity DRAM both press on the non-HBM half of its P&L.

**Macro.** [[Macro & Technology/AI Datacenter Financing Mechanism Design]] read for the residual sections: compute has no priced residual and no ABS, so a listed GPU rental future is the missing hedge instrument that would let lenders price Blackwell collateral; if CME volume builds, the DDTL zero-residual convention becomes a market choice rather than a default. The other 14 macro notes were not re-read today (see warnings).

**Catalysts (next ~2 weeks, Sydney dates).**

| Date | Event | Book link |
|---|---|---|
| 7 Oct | MRVL Investor Day (6 Oct US); AWS Capacity Blocks +15% effective | MRVL; NBIS/NVDA Opp 1 |
| 9 Oct | SPCX Group-1 lock-up, ~7% | SPCX |
| 13 Oct | AMAT at SEMICON West | AMAT |
| 14 Oct | Anthropic IPO investor meetings begin (story log, 1×) | SPCX Opp 2, NBIS |
| 15 Oct | TSM Q3 (FMP $4.40 / $45.3B) | WFE sleeve, NVDA, 000660 |
| 21–22 Oct | LRCX Q1 FY27; NVDA GTC Berlin; VRT | LRCX Opp 4; NVDA |
| 24 Oct | SPCX second 7% lock-up window | SPCX |
| 28 Oct (stretch) | 000660, KLA, 6857 Q3; META | Opps 3–4; carry #1 |
| Unconfirmed | AEHR Q1 FY27 status | AEHR |

### Freshness, decay and attention

| Held thesis | Research-linked log lines since 06 Sep | Weight | Read |
|---|---|---|---|
| NBIS | 56 | Full | proportionate |
| NVDA | 40 | Medium | over-attended relative to weight |
| 000660 | 31 | High | proportionate |
| AMAT | 31 | Low | over-attended |
| LRCX | 27 | Low | over-attended |
| MRVL | 26 | Low | over-attended (Investor Day) |
| KLA | 22 | Low | over-attended |
| SNDK | 15 | Low | proportionate |
| PLTR | 14 | Full | under-attended for a Full weight |
| 285A | 13 | Low | proportionate |
| SPCX | 10 | Medium | under-attended given Opp 2 |
| NET, 6857 | 7 each | Low | thin |
| AEHR | 5 | Low | thin, with an unverified print |

Decay alerts (active theses with no research-linked log line since 06 Sep), unchanged from 10-05 at 19: AIXA, DE, DUOL, TTWO (none ever), NFLX, APP, PINS, NOW, PANW, VRT, IQE, SHOP, INTU, WTC, SPOT, GAW, UBER, VICR, CRCL. None is held. NFLX, VICR and VRT have prints inside the window (20–21 Oct), which is the cheapest moment to refresh them.

Sentiment trajectory: story-log `sig` markers are too sparse on held tickers to read a directional shift; no claim made.

### Registry drift

- **Missing watcher, `anthropic-designation`:** query `Anthropic AND ("supply chain risk" OR "supply-chain risk" OR designation OR Hegseth OR "D.C. Circuit" OR Pentagon)`, thesis SPCX (PLTR secondary), expires 2027-06-30. Only 2 stories ≥8 in 30 days hit it; the 25 Sep ruling and the 5 Oct cessation reached the vault through the Daily Intel brief, not the sweep.
- **Missing watcher, `gpu-rate-index`:** query `"Silicon Data" OR "GPU rental index" OR "compute futures" OR "Capacity Blocks" OR ((B200 OR B300 OR Blackwell) AND ("per hour" OR "rental rate" OR "price increase"))`, thesis NBIS, expires 2027-06-30. The existing `gpu-rerent` row is Hopper-only; 12 stories ≥8 in 11 days matched this probe incidentally.
- **Missing watcher, `china-memory-ate`:** query `TBSTest OR Seichi OR SEICHITECH OR MaxOneSemi OR ChangChuan OR (China AND ("memory tester" OR "memory test") AND (DRAM OR HBM))`, thesis 6857, expires 2027-06-30. `hbm-test` requires Advantest or Teradyne in the text and cannot see domestic entrants.
- **Re-proposed, `vendor-rvg`:** the Broadcom–Anthropic $42B financing (6 Oct, score 9) is the second vendor-financing story in two days with no row.
- **Dead rows (0 hits in 30 days, title+summary evaluator):** gaw-licensing, saas-seats, tor-selection, wtc-asic; pause or rewrite. One hit each: abf-hanwha, hbf-flash, nbis-stakes, net-sase, spot-ads. Today's evaluator does not reproduce yesterday's zero for lpo-share; treat both audits as keyword heuristics.
- **Expiring:** `mrvl-fabric` on 2026-10-31; renew or rewrite after Investor Day.

## Trigger-utilization rollup

| Model ID | Fired on | Count |
|---|---|---|
| [G-1] antimatching capital cycle | Opp 3 | 1 |
| [G-3] mean-reversion vs trend | Opp 1 | 1 |
| [G-7] ROIIC | Opp 1 | 1 |
| [G-10] base rate | Opp 1 disconfirm, Opp 2 disconfirm | 2 |
| [G-12] cohort economics | Opp 5 | 1 |
| [G-13] expectations | Opp 1 | 1 |
| Industry #2 qualification gate | Opp 4 | 1 |
| Industry #3 capital cycle | Opp 3 | 1 |
| Industry #7 cycle phase (units vs price) | Opp 1 | 1 |
| Industry #10 anchor customer | Opp 2 | 1 |
| Industry #13 / #14 classification | Opp 3, Opp 4 | 2 |
| Industry #16 parallel China market | Opp 4 | 1 |
| L1 contracted vs spot | Opp 4 | 1 |
| VLM §1B pricing power | Opp 5 | 1 |
| VLM §2 political ceiling | Opp 2 | 1 |
| Automation Lens B | Opp 2 (PLTR), Opp 5 | 2 |

Unused today: [G-4] Perez, [G-14] Jevons, L2, L3, VLM §3, Lens A and C. [G-14] has fired on the compute leg in most recent scans and was deliberately held back today so it does not become decoration; Opp 1's per-dollar step is where it would apply next.

## Suggested next skills

1. `$deepen NBIS Key Non-consensus Insights` (Opp 1), then `$ingest` CME/Silicon Data contract notice and the UBS CoreWeave note.
2. `$ingest` the D.C. Circuit opinion → `$deepen SPCX Risks` (Opp 2).
3. `$stress-test SNDK` with the equity-funded supply leg → `$deepen SNDK Conviction Triggers` (Opp 3).
4. `$deepen 6857 Risks` and `$transcript 6857` on 28 Oct (Opp 4).
5. `$deepen NET Conviction Triggers` (Opp 5).
6. `$graph last` after this scan.
