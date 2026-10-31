---
date: 2026-10-22
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan — 2026-10-22 (section-targeted, unscoped, active-book focus)

## Thesis Delta

Nine Daily Intel notes landed after [[Research/2026-10-21 - Insight Surface Scan]]; sync ran with 0 conviction or status changes. Two things moved. First, the 000660 share-loss argument stopped being non-consensus: JPMorgan has SK hynix at 46% HBM share in 2026 and 41% in 2027, UBS puts Samsung ahead on 2027 bits, and Counterpoint shows the revenue-share gap shrinking from 37 points to 17 in one quarter. The unpriced variable is now **margin**, and LS Securities just put the first number on it (2027 HBM operating margin ~80% → ~60%). Second, the book's demand legs are moving from internally funded to **externally funded** at the same time as compute prices rise: Meta posted −$2.1B FCF, zero buybacks, +$22B debt and created a non-voting Class C share for capital raising, while SpaceX is pre-building 20 GW of power for 10 GW of GPUs on 90-day CSAs and Nebius says auction prices are clearing above plan. Rental strength and funding strain are the same cycle seen from two ends. Lam printed: China did ~$1.1B of the $1.5B sequential increase and the December guide implies a ~15–20% non-China step-up [est.], with CY27 WFE framed above $200B and supply-limited. No conviction or status changes.

## Summary

**ACTIONABLE: yes.** Five ranked opportunities: one NEW, four UPDATED. The most time-sensitive are #1 (000660 Q3 on 28 Oct, `$stress-test 000660` now recommended in five straight scans) and #3 (SPCX lock-up 26 Oct).

| # | Opportunity | Book names | Status | Impact | Next skill |
|---|---|---|---|---|---|
| 1 | Share loss is now on broker models (JPM 46%→41%, UBS Samsung ahead on 2027 bits, Counterpoint 58%→50%); the unpriced leg is margin (LS 2027 HBM OPM ~80%→~60%). Micron calls the 4F² density step "a myth", which weakens the 2028 supply bear. The thesis triggers measure share and price, not margin | 000660, DRAM (+MU read) | UPDATED (10-21 #2) | High | `$stress-test 000660` before 28 Oct with a margin-reset branch; then `$deepen 000660` to add an HBM-margin trigger |
| 2 | Reflexive funding loop: compute prices rise (Nebius auction above plan; Crusoe A100/H100 rents above launch) while the largest buyers shift to external capital (Meta Class C + −$2.1B FCF; SpaceX 20 GW pre-build on 90-day CSAs; CRWV ~15% yields). Rental price is downstream of capital-market access | NBIS, NVDA, SPCX (+000660) | NEW | High | `$brief NBIS` before 10 Nov: add Nebius public spot-price series and prepay share as leading indicators |
| 3 | SPCX: 10 GW 2027 target with 20 GW of power pre-built, funded by near-spot rentals (Google CSA cancellable on 90 days after 31 Dec). Question moves from "can they build it" to "who carries depreciation if $/W rolls over" | SPCX (+NVDA) | UPDATED (10-21 #1) | High | `$stress-test SPCX` before 26 Oct lock-up with a $/W rollover × tenant-exit branch |
| 4 | The WFE-vs-memory hedge is a correlation. CY27 WFE >$200B is led by DRAM, but Micron says 4F² yields less density than the cell arithmetic and trade ratios keep rising, so more WFE dollars buy fewer bits. Both legs sold off together this week (LRCX −8.2%, 000660 −8.7%) | LRCX, AMAT, KLAC, 000660, DRAM, SNDK, 285A | UPDATED (10-21 #5 + followup 10-21 WFE hedge) | Medium | `$transcript LRCX` (22 Oct call) then `$brief KLAC` before 28 Oct; review LRCX LOW trigger quarter-pinning |
| 5 | Nvidia now treats idle GPUs as its own demand risk (DSX Pods; Huang: ~$10B forfeited per GW per 3-month delay). SpaceX gives a named 10 GW Rubin floor; Meta's guide implies Q4 capex ~$49–59B. NVDA still has no Conviction Triggers | NVDA | UPDATED (10-21 #4) | Medium | `$deepen NVDA` to write Conviction Triggers (staged racks, arrival-to-tokens time, lab funding mix) |

## Opportunities (ranked)

### 1. 000660 + DRAM: share is priced, margin is not (UPDATED from 10-21 #2)

- **Topic:** Re-base the 000660 bear from share loss (now consensus) to the HBM margin reset, and re-test the 2028 supply bear after Micron's 4F² comment.
- **Why now:** [[Research/2026-10-21 - 000660 DRAM NVDA - Samsung Narrows SK Hynix HBM Lead as HBM4 Delays Cut Q3 Consensus - news]]: HBM4 shipments missed for a second quarter; Q3 OP consensus −5.6% over three months to ₩76.96T (range ₩70.1–80.1T); Counterpoint HBM revenue share SK 58% → 50% and Samsung 21% → 33% (Q1 → Q2 2026); JPM 60% / 46% / 41% (2025–27); UBS Samsung 41% vs SK 39% of 2027 bits; LS cuts SK 2027 HBM OPM ~80% → ~60%. [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]: capacitor pitch, not cell layout, limits density; 3D DRAM after 1-zeta; trade ratios keep rising. [[Research/2026-10-21 - 000660 DRAM - SK Hynix iHBM Mass Production Supply Chain Talks 30pct Thermal Resistance HBM5 - news]]: iHBM in supplier talks for HBM5 (~2029) on MR-MUF. Q3 print 28 Oct.
- **Vault connection:**
  1. [[Theses/000660 - SK Hynix]] Insight #1 described a price reset as the mechanism behind share loss; LS's 80% → 60% OPM is the first sized version. The LOW trigger requires share loss **and** HBM price −10% YoY. A 20-point margin cut can arrive through mix and contract re-pricing at flat headline price, so the trigger can stay silent while the economics it protects erode.
  2. 10-21 #2 established 2027 volume as contracted (Samsung ~80%, Micron >75%). Contracted volume at a lower margin is a different bear from oversupply, and the thesis has no observable for it.
  3. Insight #4 ("CXMT right bear, wrong timing") gains: if 4F² delivers less than the ~33% cell-area step, the 2028 oversupply path from the 10-17 note shrinks. The near-term bear (margin) strengthens while the far bear (supply) weakens.
  4. iHBM gives the HIGH case a named post-HBM4 moat candidate in the process SK controls (stack and package), not in the base die TSMC and customers now own.
- **Model trigger:** [G-13] (operating variable moves from share to HBM margin) + Industry #18 (cycle vs structural: LTAs swap peak margin for duration) + [G-10] (base rate: a broker margin cut that follows share consensus usually lands before the print, not after). Three sources agree on Samsung's catch-up, which is the **disconfirm** cue: none is a Rubin allocation disclosure.
- **Falsifier:** On 28 Oct SK guides 2027 HBM pricing flat-to-up with HBM operating margin commentary ≥70%, or Nvidia Rubin allocation shows SK ≥55%. Inverse: management concedes 2027 HBM4 contract prices below HBM3E per Gb or mentions mix-driven margin dilution.
- **Priced-in check:** Share loss is consensus (broker models). Margin reset is **partially priced** (one broker; stock −8.7% 1W on a 4.7× NTM P/E). **Non-consensus:** the triggers are blind to the variable now moving, and the 4F² supply bear the tape traded in mid-October is weaker than priced.
- **Expected impact:** High (High weight).
- **Suggested approach:** `$stress-test 000660` before 28 Oct with three branches: (a) margin reset at flat price, (b) 4F² density step below cell arithmetic, (c) iHBM as HBM5 differentiation. Then `$deepen 000660` to add an HBM-OPM trigger and re-key LOW off price-only.

### 2. NBIS + NVDA + SPCX: rental prices rise because buyers borrow (NEW)

- **Topic:** Treat compute pricing and buyer funding as one reflexive loop. The question for the book is whether rising rents survive a tightening of external capital to the buyers paying them.
- **Why now:** [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]]: price per MW ahead of plan; 20 Oct auction cleared higher; 2027 capacity would sell out; prepayments rising; Nebius launched public live GPU spot pricing. Crusoe: A100 and H100 rents above launch-era levels. [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]]: Q3 FCF −$2.1B, zero buybacks YTD, long-term debt +$22B, cash ≈ debt (~$82B vs ~$81B), Class C stock for "capital raising". [[Research/2026-10-21 - NBIS NVDA - HUMAIN DataVolt Nebius Preliminary 50MW NEOM Oxagon Framework - news]]: Gulf developer needed Nebius as anchor (non-binding, ≤50 MW from Q4 2027).
- **Vault connection:**
  1. [[Theses/NBIS - Nebius Group]] Bear Case #3 (Hopper re-rent margin toward the Oracle ~16% floor) loses its mechanism if old-GPU rents are above launch; Insight #5 (prepay instead of DDTL) gains. Both hold only while buyers can fund prepayments.
  2. Meta (largest non-cloud spender) and SpaceX (10 GW on 90-day CSAs) both moved to external capital this week; [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]] already shows the neocloud credit channel repricing. The price leg and credit leg are reading the same capital supply.
  3. HUMAIN chasing Nebius as anchor tenant says powered MW are becoming available to good tenants; with DSX Pods commoditising integration, the scarce input migrates to GPUs and funding, not shells (cuts against 10-21 #3's 2026–1H28 energisation window).
  4. [[Theses/NVDA - Nvidia]] and [[Theses/000660 - SK Hynix]] sit upstream of the same loop: their 2027 volume is contracted, their 2028 volume is funded by whatever this loop clears.
- **Model trigger:** Lens reflexivity (Soros: price → collateral → credit → price; **did not fire in the 10-21 scan**, blind spot now closed) + Industry #5 (credit and power compress the up-cycle) + [G-10] (base rate: 1999–2001 telecom capacity prices rose into the funding peak). Executive pricing claims plus a rising stock is the **disconfirm** cue: no auction figure was disclosed.
- **Falsifier:** Nebius's public spot prices and the next auction keep rising through a period of widening CRWV spreads or a weak Meta Class C reception. Inverse: spot prices flatten within weeks of a funding shock (CRWV CDS widening, failed convert, Class C priced at a discount).
- **Priced-in check:** Partially priced: the market prices neocloud risk as credit (NBIS −9.0% 1W). **Genuinely non-consensus:** the rental strength the bulls cite is itself financed by the credit the bears fear, so they are one variable, not offsetting ones.
- **Expected impact:** High (NBIS Full weight; NVDA Medium; SPCX Medium).
- **Suggested approach:** `$brief NBIS` after CRWV 9 Nov and before 10 Nov: add (a) Nebius public spot-price series (weekly), (b) prepay share of new contracts, (c) customer funding source (equity, debt, internal) for top tenants, (d) HUMAIN offtake status. Add a reflexivity tripwire to [[Macro & Technology/Sustainability of AI Capex]] via `$sync` when evidence lands.

### 3. SPCX: who carries depreciation if $/W rolls over (UPDATED from 10-21 #1)

- **Topic:** Size SPCX's exposure as power pre-built × GPUs on short-tenor rentals, priced off a $/W that is currently above range.
- **Why now:** [[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]]: "highly confident" +10 GW in 2027 vs ~2.5–3 GW end-2026; 20 GW power and cooling pre-built; Google CSA cancellable on 90 days after 31 Dec. CFO: AI pricing slightly above the high end of $30–50/W. Lock-up tranche 26 Oct; FCC 29 Oct.
- **Vault connection:**
  1. [[Theses/SPCX - SpaceX]] variant: $14.1B contracted CSA sales carry 90-day post-ramp exits; 10-21 #1 placed them in the junior tier of Anthropic's liability stack.
  2. Opp #2: $/W above range is the reflexive price; SPCX locks in capex at today's price and rents at tomorrow's.
  3. NVDA DSX Pods cut arrival-to-tokens to ~1 month in 2027, which shortens everyone's deployment lag and adds supply faster, the opposite of what a near-spot renter wants.
- **Model trigger:** [G-13] (variable = $/W on uncontracted GW × tenor) + Industry #5 + [G-10] (short-tenor lessors with long-life assets absorb the cycle; base rate from 2001 colo). The Q3 beat, 10 GW confidence and after-hours rally agree, which is the **disconfirm** cue.
- **Falsifier:** SPCX discloses multi-year take-or-pay on ≥50% of 2027 GW before deployment, or the Q3 10-Q shows CSA tenors extended past server depreciation life.
- **Priced-in check:** Partially priced (lock-up overhang, +2.3% 1W). **Non-consensus:** the risk is the $/W path on unhedged capacity, not demand.
- **Expected impact:** High.
- **Suggested approach:** `$stress-test SPCX` before 26 Oct with a two-axis branch ($/W −20%/−40% × one tenant exits); `$filing SPCX` on the Q3 10-Q for CSA tenor and termination terms.

### 4. LRCX/AMAT/KLAC + memory: the hedge is a correlation (UPDATED from 10-21 #5)

- **Topic:** Replace the vault's "WFE hedges memory" framing with "WFE and memory are both long the same capital intensity per bit".
- **Why now:** [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]]: record $8.22B (+22% QoQ); China 26% → 35% of revenue (~$1.1B of the $1.5B increase); December guide $8.60B with China "significantly lower" implies ~15–20% non-China growth [est.]; CY26 WFE mid-$150B, CY27 >$200B led by DRAM; supply-limited (clean rooms, components); 10 new Tier-1 fabs in 2027; stock −6% after hours.
- **Vault connection:**
  1. Followup 2026-10-21 "WFE vs memory hedge" assumed the 2027 DRAM tool wave is a memory bear. Micron's 4F² and trade-ratio comments (opp #1) mean those tools add fewer bits per dollar, so the wave is a smaller supply bear than assumed.
  2. LRCX −8.2%, AMAT −6.1%, KLAC −5.5%, 000660 −8.7%, DRAM −7.4% 1W: the tape already trades them as one factor.
  3. [[Theses/LRCX - Lam Research]] LOW trigger (China >32%) is pinned to the June quarter, so 35% did not fire. A trigger keyed to one historical quarter cannot fire on new data.
- **Model trigger:** Industry #19 (orders ≠ shipments; "sold out" is a capacity statement) + [G-13] (variable = bits per WFE dollar). No agreement cue: sources disagree on 2028.
- **Falsifier:** 2027 DRAM bit growth guidance from SK/Samsung on 28–29 Oct rises in line with WFE (>20% bits), which would restore the hedge.
- **Priced-in check:** Consensus prices 2028 as digestion for both. **Non-consensus:** they are one bet, so sleeve sizing (6 names, ~Low weights each) understates concentration.
- **Expected impact:** Medium (Low weights ×3, plus correlation to High-weight 000660).
- **Suggested approach:** `$transcript LRCX` (22 Oct call) to score China hand-off, clean-room count and 2028 commentary; `$brief KLAC` before 28 Oct; propose a rolling-quarter key for the LRCX LOW trigger (user decision; no status change).

### 5. NVDA: idle GPUs are now Nvidia's problem; still no triggers (UPDATED from 10-21 #4)

- **Topic:** Write NVDA triggers on deployment speed and buyer funding, not GPU supply.
- **Why now:** [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]]: 1 GW ≈ $50B cost, ~$40B/yr revenue; 3-month delay ≈ $10B; DSX Pod cuts arrival-to-tokens from 4–5 months to ~1 (early 2027, via partners). SpaceX 10 GW 2027 mostly Vera Rubin. Meta Q4 capex implied ~$49–59B.
- **Vault connection:** [[Theses/NVDA - Nvidia]] has no `## Conviction Triggers` (carried since 2026-04-23); AWS Early Rack Receipt (10-21 #4) is the idle inventory DSX targets; opp #2 shows the top buyers' funding moving external.
- **Model trigger:** [G-10] (vendor revenue ahead of deployment precedes digestion) + VLM §2 (toll layer holds while customers fund inventory).
- **Falsifier:** Staged/unpowered rack inventory at AWS and peers falls through 1H27 while DSX ships on time.
- **Priced-in check:** Partially priced (~28.8× LTM, −2.0% 1W). **Non-consensus:** Nvidia's own pitch concedes the idle-inventory risk the bull case ignores.
- **Expected impact:** Medium.
- **Suggested approach:** `$deepen NVDA` "Conviction Triggers": staged racks at named customers, arrival-to-tokens time, share of top-5 buyer capex funded externally, China RTX PRO fill, MLPerf kill trigger.

## Blind Spots & Attention

| Gap | Evidence | Why it matters |
|---|---|---|
| 000660 triggers blind to margin | Opp #1 (LS 80% → 60%) | High weight; the moving variable has no leg |
| No reflexivity observable in NBIS/NVDA/SPCX | Opp #2 | Rental price and buyer credit read as offsetting when they are one variable |
| `$stress-test 000660` still not run | Fifth scan recommending it | 28 Oct print |
| `$stress-test SPCX` not run | Lock-up 26 Oct | Two scans recommending it |
| LRCX LOW trigger pinned to a past quarter | China 35% did not fire | Trigger design can't fire on new data |
| NVDA, SNDK, 285A, LITE missing Conviction Triggers | Carried | |
| `_followups.md` Open > 100 | Soft cap 50 | ⚠️ Backlog; this run updated five entries in place and added none |

**Research velocity (since 21 Oct scan):** 000660/DRAM (4 notes), NBIS (4), NVDA (5), SPCX (2), LRCX/AMAT/KLAC (2), META (1, not held). Dark: PLTR (Full weight), NET, MRVL, AEHR, 6857 (except DSX read).

**Attention vs conviction:** PLTR is Full weight, +10.8% 1W, and has had no new research since the 10-20 NGC2 opportunity; `$stress-test PLTR` before 2 Nov is carried and now the largest attention gap by weight.

**Supply-chain correlation:** opps #1, #2 and #4 tie seven book names to one variable: external capital available to AI buyers in 2027–28. A credit shock hits NBIS (rents), SPCX (tenants), NVDA (orders), 000660/DRAM (2028 volume) and LRCX/AMAT/KLAC (WFE) together.

**Macro exposure:** [[Macro & Technology/Sustainability of AI Capex]] credit tripwire gains Meta as an externally funded buyer. Scenario weights unchanged.

**Registry drift:** `.data/news_stories` not re-mined (lean incremental read); no proposals.

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| [G-13] operating variable | #1, #3, #4 | Discriminating: each names a different variable |
| [G-10] base rate | #1, #2, #3, #5 | Used adversarially on #1 and #2 |
| Reflexivity | #2 | Newly fired (blind spot in 10-21) |
| Industry #5 credit/power | #2, #3 | Discriminating |
| Industry #18 / #19 | #1 / #4 | Discriminating |
| VLM §2 | #5 | Toll layer |
| Never fired | Perez, management/culture | Blind spot carried: no management read on Meta Class C or SPCX governance |

## Catalyst skim (light; `_catalyst.md` + prior scan; no `$catalyst` rebuild)

| Date (US event dates) | Event | Book relevance |
|---|---|---|
| 22 Oct | LRCX call transcript available | Opp #4 |
| **26 Oct** | SPCX lock-up tranche | Opp #3 |
| **28 Oct** | **000660 Q3** + 6857 + KLAC + FOMC | Opps #1, #4 |
| 29 Oct | SNDK; SPCX FCC; Samsung detailed Q3 | Opps #1, #4 |
| 30 Oct | 285A | Opp #4 |
| 2 Nov | PLTR, AEHR | Attention gap |
| 9–10 Nov | CRWV → NBIS | Opp #2 |
| 19 Jan 2027 | Meta Class C effective; Meta 2027 capex guide late Jan | Opp #2 |

## Carry-forward (not re-ranked)

- PLTR government share-of-stack (10-20 #4): `$stress-test PLTR` before 2 Nov stands.
- MRVL TPU v9 / Alaska E/A: `$compare MRVL vs CRDO vs ALAB` stands.
- META (not held): Q3 confirms Muse frontier model; open-weights contradiction still flagged for re-write.
