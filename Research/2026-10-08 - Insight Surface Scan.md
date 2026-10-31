---
date: 2026-10-08
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---
# 2026-10-08 - Insight Surface Scan

Scope: default (unscoped, section-targeted, active book). Inputs: 15 live holdings from [[Live Portfolio]] Holdings table, held-thesis Summary / Key Non-consensus Insights / Conviction Triggers / Risks / Catalysts, today's 11 filed notes (8 Daily Intel, 3 Substack), the 10-08 News Brief, 30 story-log files (6 Sep to 8 Oct, 1,549 stories at score ≥8), `_watchers.md` (96 active rows), `_catalyst.md` (rebuilt 4 Oct), and the 10-07 scan. Mental Models read before ranking: [[Mental Models/Generalist - Overview]], [[Mental Models/Industry - Semiconductors]], [[Mental Models/Lens - Value Layer Monopoly]]. Models are used as questions; where three models agreed, we went looking for the disconfirming case first.

## Thesis Delta

| Ticker | Weight | Today's evidence | Trigger touched | Direction |
|---|---|---|---|---|
| 000660 | High | Samsung 12-Hi HBM4E reportedly passes Nvidia qual (unconfirmed, no volumes); TrendForce 4Q26 standard DRAM +10–15% QoQ; Damnang: SK hynix has no HB HBM samples yet; UBS cuts BESI to Sell (PT €370→€159) and BofA to Neutral on hybrid-bonding timing (story log) | HIGH leg 2 (HBM4E sole-source); HIGH leg 3 (BESI Kinex 16-Hi by Q4 2026); CLOSE leg 2 (Samsung HB ≥70% at 16-Hi) | HIGH legs away; CLOSE leg 2 away from firing; LOW not touched |
| SPCX | Medium | ~$40B Apollo-led GPU-collateral financing (close 2027); FCC 15k D2D licence; Musk rejects TSMC Terafab operator role | none fired; Bull Case "internal cash" flagged by `$sync` | towards LOW framing, no trigger |
| NBIS | Full | HB Capital: lenders tier neocloud-tenant deals highest-risk; $60B bank package for Anthropic TPU rentals | CLOSE (gap funded by GPU-collateral debt) contextually touched | none fired |
| NVDA | Medium | Nvidia chips as collateral at SPCX; Samsung HBM4E second source lowers BOM pressure | none | neutral to positive |
| LRCX | Low | MS PT $367→$385; Lam spend per wafer +50% (3nm→2nm) vs WFE +30%; Dec-qtr ~$9B vs $8.5B consensus | HIGH mix leg tests 21 Oct | Insight #2 confirmed |
| AEHR | Low | ~$6M follow-on Sonoma (package-level) order from the lead hyperscaler; FOX-XP WLBI "in discussion" | CLOSE volume conjunct touched away | Insight #2 (WLBI) weakened |
| SNDK | Low | "Q1 FY27 outlook miss" after-hours headline, no numbers; `_catalyst.md` dates Q1 FY27 to 29 Oct | none | untested (likely recirculated headline) |
| AMAT, KLAC, 6857 | Low | Besi partnership widened (AMAT); memory wallet shift to 3D metrology (KLA, Damnang) | none | soft only |
| PLTR, NET, MRVL, 285A | Full/Low | no new trigger evidence | none | — |
| DRAM ETF | Low | no thesis | n/a | — |

## Summary

**ACTIONABLE: yes.** We have five opportunities: one new framing, three updates and one reversal of yesterday's call.

1. **000660 (+DRAM ETF), NEW.** Two of the three HIGH legs and one of the two CLOSE legs depend on hybrid bonding. Samsung is catching up through conventional TC-NCF HBM4E on a 4nm in-house base die, while the Street pushes the hybrid-bonding curve out. LOW needs HBM pricing −10% YoY, but the 2027 tape is rising. So on the most likely erosion path, no trigger fires.
2. **SPCX, UPDATED.** Six capital claims land in 2027 against $100B of cash and $39.4B of debt and leases. Credit is pricing them: 5Y CDS ~197bp, a record, and the 2056s at ~84.7c. Equity is not: the shares are +59% since early August. Issuer equity-linked supply is missing from Risks.
3. **NBIS / SPCX / NVDA, UPDATED.** Anthropic's capacity waterfall now has visible seniority. The TPU leg carries a Broadcom guarantee or a Broadcom convert (the sources conflict). The Nvidia neocloud leg carries only a GPU lien. The ~42% subscription tranche is the first demand Anthropic would ration.
4. **LRCX / AMAT / KLA, UPDATED.** The 21 Oct print now separates three mechanisms: share capture (mix ≥59%), price pass-through (GM >49–50%), and pull-ahead (a Dec guide beat with the WFE year flat).
5. **AEHR (+6857), UPDATED and reversing 10-07 #5.** The lead hyperscaler's AI dollars went to package-level Sonoma, which is contestable, not to wafer-level burn-in. The Q1 FY27 print is about three days out.

## Opportunities

### 1. 000660 (+DRAM ETF): the triggers watch hybrid bonding while the erosion runs through conventional process (NEW)

- **Topic:** The 000660 Conviction Triggers price the moat as a hybrid-bonding race. Samsung's re-entry is happening a generation earlier, through qualification on conventional stacking.
- **Why now:** On 8 Oct Samsung's 12-Hi HBM4E was reported to pass Nvidia qualification. It is built on 1c DRAM with a 4nm in-house base die and conventional TC-NCF, 9–12 months before the 2H27 volume window. In the same week the Street pushed hybrid-bonding adoption out: UBS cut BESI to Sell with the PT going from €370 to €159, and BofA cut to Neutral because ASML may enter hybrid bonding. Damnang's SK hynix expert says SK hynix has not produced HB HBM samples. JEDEC's 900µm height spec already lets non-HB stacking carry HBM4E 16-Hi (thesis Industry Context).
- **Vault connection:** [[Theses/000660 - SK Hynix]] (HIGH: Rubin ≥60% AND HBM4E sole-source AND BESI Kinex 16-Hi by Q4 2026 AND Namics; LOW: Samsung >35% of Rubin AND HBM price −10% YoY; CLOSE: CXMT HBM by 2028 AND Samsung HB ≥70% at 16-Hi by mid-2027). Also [[Sectors/DRAM & HBM Memory]] (consensus #2 assumes HBM4E sole-source re-extends the lead into late 2027; 1.3–1.5× sole-source premium), [[Research/2026-10-08 - 000660 NVDA DRAM - Samsung 12-Hi HBM4E Reportedly Passes Nvidia Qual - news]], [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]], [[Theses/BESI - BE Semiconductor Industries]], and [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]].
- **Trigger audit:**

| Trigger leg | Needs | Today | Can it fire in 2027 on the likely path? |
|---|---|---|---|
| HIGH leg 2 | HBM4E sole-source | Samsung qual reported | no |
| HIGH leg 3 | BESI Kinex 16-Hi pass by Q4 2026 | HB curve cut by UBS and BofA | unlikely |
| LOW leg 1 | Samsung >35% of Rubin | Nvidia does not disclose allocation; vault has ~70/30 from a deep-dive | rarely observable |
| LOW leg 2 | HBM price −10% YoY | TrendForce 2027 HBM ASP +121%; HBM4 ~3× in 2027 (Digitimes headline) | no |
| CLOSE leg 2 | Samsung HB ≥70% at 16-Hi by mid-2027 | HB pushed out | further away |

- **Model trigger:** Industry #2. The qualification gate is now crossed by two vendors, so pricing power moves from flavour (ii), qualification-gate exclusivity, to flavour (i), capacity scarcity that depends on the cycle. Industry #14: losing qualification exclusivity is the reclassification trigger from compounder to semi-cyclical. Industry #7: the commodity second derivative runs +58–63% → +13–18% → +10–15% QoQ, and the low end is one point above the macro note's 'single digits, begin staged exit' row. [G-13]: the sector consensus prices re-extension.
- **Disconfirm (outside view, [G-10]):** Samsung declined to confirm. Reported Samsung Nvidia qualifications in the HBM3E cycle ran 2–3 quarters ahead of volume. SK hynix's 2027 supply already sits under LTAs and presale deposits (10-05 note), and Samsung says the shortage worsens through 2028. All three models above key off the same unconfirmed report, which is why we read the agreement as a reason to disconfirm.
- **Falsifier:** At SK hynix's Q3 on 28 Oct (FMP 27 Oct), management confirms first or sole HBM4E supply into Rubin Ultra and says the 2027 HBM premium over Samsung is held. Or TrendForce's 1Q27 standard DRAM guide (~late Dec) comes in at ≥+10% QoQ.
- **Priced-in check:** ₩1,856,000, +30.2% over 1M. The run prices the shortage tape (Samsung 'through 2028', HBM4 ~3×, Amazon and Apple cost comments). It does not price a dual-source HBM4E premium. Partially priced.
- **Expected impact:** High. This is a High-weight position, and the 28 Oct print will be read against triggers that cannot register the likely erosion.
- **Suggested approach:** First, `$deepen 000660 Conviction Triggers`. Re-key the legs to observables, user to confirm: the HBM4E 2027 contract premium versus Samsung, Samsung's share of Rubin Ultra HBM4E bits, and the TrendForce contract step. This is trigger wording only, with no conviction change. Then fold this into the open 10-07 `$stress-test 000660` before 28 Oct. Then `$transcript 000660 --event 717350`.

### 2. SPCX: six 2027 capital claims on one balance sheet, priced by credit and not by equity (UPDATED, extends 10-07 #4)

- **Topic:** The bull leg says SPCX is the one neocloud funded by internal cash. Its 2027 claims stack faster than that cash.
- **Why now:** The ~$40B Apollo-led GPU-collateral financing (~$10B of loans plus ~$30B of IG, closing 2027) arrived the same day as the FCC D2D licence (EchoStar $19.6B close in 2027) and Musk's statement that Terafab is self-built and self-run. The Group-1 7% window opens tomorrow, 9 Oct.

| 2027 claim | Size | Source |
|---|---|---|
| GPU-collateral financing | ~$40B | [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]] |
| EchoStar spectrum close | $19.6B | [[Research/2026-10-08 - SPCX - FCC Approves SpaceX 15000 Direct-to-Device Satellites - news]] |
| Terafab, self-run on Intel 14A | $16.8B initial, up to $119B | [[Research/2026-10-08 - SPCX INTC TSM - Musk Rejects TSMC Terafab Takeover Intel 14A Sublease - news]] |
| AI build debt (TD Cowen) | ~$225B 2027–29, FCF negative to 2030 | [[Research/2026-10-07 - SPCX NBIS NVDA - Morgan Stanley 300 TD Cowen 200 AI Leasing Per Watt - analyst-report]] |
| V2 D2D constellation | Starship-dependent from late 2027 | FCC note |
| Memphis turbine removal | by 2027 | thesis Industry Context |
| Against | $100.0B cash and marketable; $39.4B debt and leases (Q2) | [[Theses/SPCX - SpaceX]] |

- **Vault connection:** [[Theses/SPCX - SpaceX]]. Its Supply rows list only Group-1 unlock windows (9 and 24 Oct at 7% each, post-Q3 28%, 8 Dec) and Cursor's 389.3M shares, with no issuer-issuance row; CLOSE assumes a Connectivity residual. Also [[Macro & Technology/AI Datacenter Financing Mechanism Design]] (still places SpaceX as the 'zero debt' anti-template, flagged by `$sync`), [[Sectors/Neoclouds & GPU-as-a-Service]], and the four notes above.
- **Model trigger:**
  - [G-3] reflexivity. With 5Y CDS at a record ~197bp and the 2056s at ~84.7c (issued at 98.83 on 26 Jun) while the equity is +59% since early August, equity is the cheaper marginal capital. Supply could come from the issuer, not only from unlocking holders.
  - [G-8]: capital allocation is the management test.
  - VLM §2: the claims trace back to two cores, the compute fleet and spectrum, not one dominated layer. That reads as platform envelopment drifting towards conglomeration.
- **Disconfirm:** $100B of cash covers the first two claims ($59.6B) with no new money. A non-recourse GPU SPV ring-fences Connectivity. The CDS level may reflect new-issue supply rather than distress.
- **Falsifier:** The $40B closes as non-recourse SPV debt with amortisation inside CSA tenor, and no equity, convert or follow-on is announced before the 3 Nov Q3 print. Or 5Y CDS retraces below ~150bp [threshold est.].
- **Priced-in check:** $151.09, +13.4% over 1M. Equity is not pricing the stack and credit is. The divergence is the signal.
- **Expected impact:** Medium-High.
- **Suggested approach:** First, `$stress-test SPCX` on the 2027 funding stack: recourse, LTV, an issuance branch and cross-default to Connectivity. Then `$deepen SPCX Risks` to add an issuer-supply row next to the unlock calendar. Then resolve the `$sync` Bull Case 'internal cash' flag with the user. This merges into the 10-07 SPCX followup.

### 3. NBIS / SPCX / NVDA (+AVGO, not held): Anthropic's waterfall now has visible seniority (UPDATED, carry 10-07 #1)

- **Topic:** Yesterday we placed Anthropic's take-or-pay with the hyperscalers and AVGO, and the Nvidia neoclouds in the flex tier. Today the financing behind each tier shows the same ordering.
- **Why now:**

| Leg | Financing | Enforcement | Source |
|---|---|---|---|
| TPU (Google rentals 2027) | $60B bank package: $42B Broadcom-guaranteed senior secured plus $18B unguaranteed sub (Blackstone ~$9B) | vendor guarantee | [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] |
| TPU (alternative read) | Broadcom loans Anthropic up to $42B in convertibles, about a third of a $125.2B 5-yr TPU lease | vendor credit | 10-08 News Brief (story log); conflict with the row above, unresolved |
| Nvidia neocloud (SPCX) | ~$40B GPU-collateral debt at record CDS; Colossus $84.5B on 90-day paper | GPU lien only | SPCX 10-08 note |
| Nvidia neocloud (Nscale) | 0% prefund, no credit support, termination rights | none | [[Research/2026-10-07 - NBIS NVDA - Nscale Anthropic Compute Financing Monarch IPO - deep-dive]] |
| Lenders' view | neocloud-tenant deals tiered highest-risk; hyperscaler capex > OCF from Q3 2026 | — | [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]] |
| Demand tranche | subscriptions 41.7% of inference compute for ~10% of revenue (~$16M/MW vs API $102.9M/MW) | policy-elastic | [[Research/2026-10-05 - NVDA SPCX NBIS - SemiAnalysis Anthropic Subscriptions 5x More Value Than OpenAI - deep-dive]] |

- **Vault connection:** [[Theses/NBIS - Nebius Group]] (CLOSE if the capex gap is funded primarily by GPU-collateralised debt), [[Theses/SPCX - SpaceX]], [[Theses/NVDA - Nvidia]], [[Sectors/Neoclouds & GPU-as-a-Service]] (investor heuristic #1 concentrates on MSFT/Meta/OpenAI with Anthropic absent), and [[Research/2026-10-07 - Insight Surface Scan]].
- **Model trigger:** VLM §2 layer-renter: the neoclouds rent Nvidia supply and Anthropic demand. Industry #10: an anchor customer is a binary survival test. [G-10]: in prior capacity gluts, the lessee with the weakest enforcement was idled first.
- **Derived step:** Defaulting on the TPU lease runs into vendor-guaranteed senior debt. Idling an Nvidia neocloud CSA costs only a GPU lien. If Anthropic is squeezed, it rations the cheapest enforcement first and the cheapest demand first (subscriptions), and both land on the flex tier. NBIS at Full weight is where the book concentrates this.
- **Disconfirm:** NBIS's lab paper is multi-year and prepayment-funded, so it is not Nscale. Anthropic's run-rate growth may absorb every tier. Cutting subscription limits frees compute for the API at ~6× $/MW, which raises the value of capacity rather than idling it.
- **Falsifier (carried):** Prepay or credit support is disclosed on an Nvidia-neocloud Anthropic contract, in the Nscale amended S-1 (mid-Oct) or the Anthropic S-1 (meetings from 14 Oct). Or NBIS's next >$1B lab TCV is ≥30% prefunded.
- **Priced-in check:** NBIS $247.31, +17.4% over 1W. Not priced.
- **Expected impact:** High.
- **Suggested approach:** `$stress-test NBIS` using the waterfall across NBIS, SPCX and NVDA (the 10-07 followup, re-dated). Then `$ingest` the Nscale amended S-1 and the AVGO lease filing to settle convert versus guarantee.

### 4. LRCX / AMAT / KLA: 21 Oct now separates three mechanisms (UPDATED, carry 10-07 #3)

- **Topic:** Yesterday's 'price not wafers' frame has a third rival in the evidence: share.
- **Why now:** Morgan Stanley (8 Oct, PT $385) says Lam's spend per wafer rises +50% from 3nm to 2nm against WFE +30%. It puts Lam's TSMC share +130bp by 2027, the Dec-quarter at ~$9B versus $8.5B consensus, and the WFE run-rate above $200B annualised (+60% YoY). The vault carries WFE at $135B (2026) and $156B (2027).

| Mechanism | Source | What the 21 Oct print shows if it is true |
|---|---|---|
| Share capture | MS (Lam +50% per wafer, +130bp TSMC share) | Foundry/Logic mix ≥59% and Akara/GAA commentary |
| Price pass-through | Goldman TSMC capex $98B 2028; 09-19 parts lead times | GM above 49–50% citing pricing |
| Pull-ahead | MS >$200B run-rate vs $135–140B vault base | Dec guide beat with calendar WFE commentary flat |

- **Vault connection:** [[Theses/LRCX - Lam Research]] (HIGH: the 59% Foundry/Logic mix holds through Q1 FY27; GM 49–50% through cycle per Business Model), [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]], [[Sectors/Semiconductor Capital Equipment]] (base $135.2B, stale), [[Research/2026-10-08 - LRCX AMAT KLAC TSM - Morgan Stanley Lam GAA Era Winner PT 385 - analyst-report]], and [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]]. Damnang adds that the memory wallet is moving to W2W bonding, lateral etch and 3D metrology, which favours KLA and LRCX in DRAM.
- **Model trigger:** Industry #19 (orders are not demand), #6 (peak margins in qualification-gated WFE), #4 (tech-curve race).
- **Disconfirm:** All three can be true at once. MS's run-rate is a quarterly annualisation and is not like-for-like with a calendar-year base.
- **Falsifier:** GM above 50% citing pricing and a Dec guide above $9B attributed to N2 share would settle it for share plus price over pull-ahead. A guide beat with the WFE-year outlook flat would mean pull-ahead.
- **Priced-in check:** LRCX $316.80, −13.6% over 3M, against MS's $385. The market is discounting pull-ahead.
- **Expected impact:** Medium (three Low positions combined).
- **Suggested approach:** `$brief LRCX` before 21 Oct, then `$transcript LRCX --event 718719`, then `$deepen Sectors/Semiconductor Capital Equipment` to rebase WFE.

### 5. AEHR (+6857): the AI dollars went to the contestable layer (UPDATED, reverses 10-07 #5)

- **Topic:** Yesterday we argued that dearer HBM tilts burn-in towards the wafer level. The lead hyperscaler's follow-on order went the other way.
- **Why now:** On 8 Oct Aehr took a ~$6M follow-on Sonoma (package-level) order covering systems, BIMs, sockets and software for a second-generation AI processor. It ships over six months to a Taiwan OSAT for a 2027 ramp. FOX-XP WLBI remains "in discussion". Teradyne's Titan HP (10-07) markets the same per-site thermal control. The Q1 FY27 print is about three days out (story-log tag "AEHR catalyst T+3" plus an 8 Oct earnings preview). `_catalyst.md` still dates it 5 Oct, which is stale.
- **Vault connection:** [[Theses/AEHR - Aehr Test Systems]]. The thesis is WLBI-centric (ASML analogy; VLM layer = WLBI, WEAK fit). Its Business Model and Industry Context sections carry no Sonoma or package-level economics (grep, zero hits). CLOSE leg 2: Q1 FY27 bookings <$15M AND backlog <$40M. Also [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]], [[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]], and [[Theses/TER - Teradyne]].
- **Model trigger:** VLM §1B: package-level burn-in is installed at OSATs and sourced from several vendors, so switching costs are low. Industry #10: concentration in one hyperscaler deepens.
- **Disconfirm:** Re-selection the day after Titan HP launched is a competitive win. Sonoma may out-book WLBI in near-term dollars. SiC/GaN WLBI is separate.
- **Falsifier:** Q1 FY27 bookings of at least $15M that include a named WLBI AI or HBM order.
- **Priced-in check:** $99.25, +30.1% over 1W into the print. The market is pricing the follow-on order, not the layer.
- **Expected impact:** Low-Medium.
- **Suggested approach:** `$ingest` the AEHR Q1 FY27 release and call. Then `$deepen AEHR Key Non-consensus Insights` to retire the wafer-migration framing in Insight #2 and add Sonoma economics to Business Model. Then refresh the AEHR date with `$catalyst`.

## Carry-forward (10-07 scan)

| 10-07 # | Item | Today |
|---|---|---|
| 1 | Anthropic utilisation waterfall | updated → #3 (financing seniority) |
| 2 | CXMT yield as H2'27 swing supply | carry; no new evidence; followup stays open |
| 3 | WFE: price, not wafers | updated → #4 (one of three mechanisms) |
| 4 | SPCX $/W re-mark, funding leg | updated → #2 (2027 claim stack) |
| 5 | Burn-in tilts to wafer level | reversed → #5 |

## Evidence

| Claim | Source | Confidence |
|---|---|---|
| Samsung 12-Hi HBM4E passes Nvidia qual | 10-08 Samsung note | unconfirmed, [1×] |
| 4Q26 DRAM contract +10–15% QoQ | TrendForce via Foxconn note | confirmed |
| BESI UBS Sell PT €159; BofA Neutral (ASML HB entry) | 10-08 News Brief, story log | [1×], no vault note |
| SK hynix HB samples not produced | Damnang expert call (10-06) | single expert |
| $40B GPU-collateral financing; CDS ~197bp; 2056s ~84.7c | SPCX 10-08 note | [1×] on credit prints |
| $60B Anthropic TPU package vs $42B Broadcom convert | Foxconn note vs News Brief | conflicting |
| Subscriptions 41.7% of Anthropic compute | SemiAnalysis (10-05) | modelled |
| Lam +50% per wafer, >$200B run-rate | MS (10-08 analyst-report) | sell-side, [1×] |
| Aehr ~$6M Sonoma follow-on | 10-08 AEHR note | company release |

## Contradiction Check

| Conflict | Side A | Side B | Status |
|---|---|---|---|
| Broadcom $42B | guaranteed senior secured in a $60B bank package | convertible loan to Anthropic, about 1/3 of a $125.2B lease | unresolved; settle from the S-1 or lease filing |
| Nscale Nvidia funding | $3.1B "incl. $1B from Nvidia" (HB Capital) | Nvidia funds the full $3.1B (09-25 note) | unresolved; NSCL amended S-1 |
| Terafab operator | TSMC operator read (10-04/10-05) | Musk: self-run on Intel 14A, TSMC at most a sublessee (10-08) | newer source wins; INTC licence ≠ IFS revenue |
| SPCX funding | Bull Case "internal cash" | ~$40B GPU-collateral debt | `$sync` flag; user to resolve |
| AEHR insertion | 10-07 surface #5 (wafer-level tilt) | 10-08 Sonoma order | 10-07 reversed here |
| SNDK miss | after-hours headline (News Brief) | Q1 FY27 dated 29 Oct in `_catalyst.md` | likely recirculated FQ4 headline; not actioned |
| AEHR date | `_catalyst.md` 5 Oct | story log T+3 from 8 Oct, preview published 8 Oct | `_catalyst.md` stale |
| WFE base | sector $135.2B (2026) | MS >$200B annualised run-rate | not like-for-like; rebase via `$deepen` |

## Portfolio scan

- **Blind spots:** The DRAM ETF is still without a thesis (followup open since 09-18). PLTR, NET and MRVL had no new trigger evidence. SNDK and 285A were headline-only today. mrvl-fabric expires 31 Oct.
- **Supply chain:** A second HBM4E source lowers Nvidia's BOM pressure (NVDA mildly positive). BESI's hybrid-bonding curve cut lands on AMAT through the widened Besi partnership. CCL hikes outrun T-Glass (2383/3110, not held).
- **Macro:** Hyperscaler capex exceeds operating cash flow from Q3 2026 (HB Capital), with the debt share of funding going from 9% to 32%. MS puts the US power shortfall at 32GW to 2028, with memory, optical and power suppliers holding the most inventory exposure if deliveries slip. The DRAM single-digit row is approaching but has not fired.
- **Catalysts, 8–22 Oct** (local date; Sydney date for US after-close events is the next morning):

| Local date | Ticker | Event | Tests |
|---|---|---|---|
| 9 Oct | SPCX | Group-1 lock-up, 7% (~320M shares) | supply, #2 |
| ~11 Oct (T+3 tag) | AEHR | Q1 FY27 | CLOSE leg 2, #5 |
| 13 Oct | AMAT | SEMICON West | N2 ALD POR, Besi colour |
| from 14 Oct | Anthropic | S-1 meetings | #3 falsifier |
| mid-Oct | Nscale | amended S-1 | #3 falsifier, $1B vs $3.1B |
| 15 Oct | TSM | Q3 | $60–64B capex hold, #4 |
| 20 Oct | VICR (active, not held) | Q3 | >$186M guide verification |
| 21 Oct | NVDA | GTC Berlin | Rubin references, 000660 read |
| 21 Oct | LRCX, VRT | Q1 FY27 / Q3 | #4 |
| 22 Oct | BESI, SPOT, INTC | Q3 | Kinex and HB curve, #1 |
| 22 Oct | GAW | ex-div 70p | minor |
| next | SPCX 24 Oct 7%; 000660 28 Oct; FCC SCS vote 29 Oct; SPCX Q3 3 Nov | | #1, #2 |

- **Freshness:** `_catalyst.md` was rebuilt 4 Oct and is fresh apart from the AEHR row. The 10-07 surface proposals for watcher rows were not adopted.

## Registry drift (story log, 30 days, score ≥8)

| Proposal | Query | Evidence | Theses |
|---|---|---|---|
| ADD `ai-credit` (absorbs `spcx-credit`) | (SpaceX OR xAI OR Oracle OR CoreWeave OR Nebius OR "data center" OR datacenter) AND (CDS OR "credit default" OR bond OR bonds OR spreads OR "GPU-backed" OR collateral OR Apollo OR Pimco OR "private credit") | ai-credit 5 stories, 3 uncovered; spcx-credit 3, caught only incidentally (amd-commit, meta-capex, nbis-power) | SPCX, NBIS, NVDA |
| ADD `dram-contract` | (DRAM OR DDR5 OR DDR4) AND ("contract price" OR "contract prices" OR TrendForce OR "spot price" OR Nanya OR Winbond) | 16 stories on 11 days, 3 uncovered, the rest incidental to samsung-hbm / hbm4 | 000660, DRAM ETF, SNDK |
| RE-PROPOSE `anthropic-offtake` (with financing terms) | Anthropic AND (Broadcom OR TPU OR Blackstone OR Nscale OR Lambda OR Colossus) AND (lease OR loan OR financing OR convertible OR prefund OR "take-or-pay") | 20 financing stories on 11 days, 4 uncovered; avgo-demand catches 12 | NBIS, SPCX, NVDA |
| WITHDRAW `burn-in-slt` (10-07) | — | 8/8 burn-in stories already hit wlbi-test | AEHR |
| NO ACTION on Terafab | — | 21 stories, 0 uncovered (spcx-nameplate 17) | SPCX |
| REWRITE or PAUSE zero-hit rows | tor-selection, wtc-asic, gaw-licensing | 0 stories at ≥8 in 30 days | — |
| REVIEW 1–2-hit rows | abf-hanwha, hbf-flash, besi-ma, sive-listing, net-sase, intu-agentic, saas-seats, spot-ads, duol-platform, deere-autonomy, nbis-stakes | logs keep only ≥8 stories, so low counts may be scoring, not query | — |
| EXPIRY | mrvl-fabric, 31 Oct | — | MRVL |

Sentiment trajectory: SPCX appears on 30/30 days at an average ~8.0–8.2. 000660 appears on 30 days and rises to 8.3–8.8 late in the window. AEHR appears on 10 days. No 𝕏 sig flips (sigs are mostly catalyst markers).

## Trigger-utilisation rollup

| Model | Opps | Count |
|---|---|---|
| [G-10] base rates / outside view | 1, 2, 3 | 3 |
| [G-13] priced expectations | 1 | 1 |
| [G-3] reflexivity | 2 | 1 |
| [G-8] capital allocation | 2 | 1 |
| Industry #2 qualification gate | 1 | 1 |
| Industry #4, #6, #19 | 4 | 3 |
| Industry #7 second derivative | 1 | 1 |
| Industry #10 anchor binary | 3, 5 | 2 |
| Industry #14 reclassification | 1 | 1 |
| VLM §1B switching costs | 5 | 1 |
| VLM §2 disqualifiers | 2, 3 | 2 |

Unused this run: [G-1], [G-2], [G-4]–[G-7], [G-9], [G-11], [G-12], [G-14]; Industry #1, #3, #5, #8, #9, #13, #15–#18; VLM §3–§4; the Automation lens.

## Suggested next skills

1. `$deepen 000660 Conviction Triggers`, then `$stress-test 000660` before 28 Oct.
2. `$stress-test SPCX` (2027 funding stack), then `$deepen SPCX Risks`.
3. `$stress-test NBIS` (Anthropic waterfall), then `$ingest` the Nscale amended S-1 and AVGO lease filing.
4. `$brief LRCX` before 21 Oct.
5. `$ingest` AEHR Q1 FY27, then `$deepen AEHR Key Non-consensus Insights`.
6. Watcher rows (user approves): add `ai-credit` and `dram-contract`, re-propose `anthropic-offtake`, withdraw `burn-in-slt`.

Run `$graph last`.
