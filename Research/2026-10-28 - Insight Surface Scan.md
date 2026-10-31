---
date: 2026-10-28
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-10-28 (section-targeted, unscoped, active-book focus, incremental vs 27 Oct)

## Thesis Delta

Nine Daily Intel notes landed after [[Research/2026-10-27 - Insight Surface Scan]] and sync-2026-10-28-170435 propagated them into 21 theses with zero conviction or status changes. Yesterday's scan said GPU credit clears only above a floor. Today's print from SK hynix says memory has built its own floor: 14 customers on typically five-year LTAs cover more than 50% of 2027–28 capacity inside agreed price ranges backed by deposits, and 2027 HBM volume and price are already finalised. That changes what the 000660 thesis is actually betting on. Every Conviction Trigger is written on HBM share and HBM price, but management now expects the HBM-to-conventional margin gap to "narrow meaningfully", Samsung is reported at ~40% of Q4 HBM revenue, and Rubin Ultra's move to 8-Hi sends the 2027 share contest to a new qualification gate where neither incumbent leads. The LOW trigger can no longer fire (it needs HBM price −10% YoY against a finalised 2027 price), while the share it was meant to guard can still erode. The triggers point at the wrong variable on the morning the thesis looks strongest. The second new link is in the back end: TSMC reportedly paying list price for tools with 6–8 month lead times, Rubin test time up to ~7× Hopper, and SK hynix saying lower stacks need more cubes, more base dies and more back-end work. All three point at test hours, the bottleneck [[Theses/6857 - Advantest]] is built on, and Advantest reports today with no vault note in 30 days. No conviction or status changes.

## Summary

**ACTIONABLE: yes.** Two NEW opportunities (#4 the NAND prints with SK hynix now a seller of Kioxia; #5 Cloudflare serving frontier long-context models it was not built for), three UPDATED with new cross-note links from today's notes. The execution backlog still binds: `$stress-test 000660` has been recommended on eight straight scans and the print has now passed, so the job changes from pre-print branching to re-aiming the triggers. `$stress-test SPCX` is two days past its 26 Oct deadline and carried unranked. No holding has had a stress test since 15 Oct.

| # | Opportunity | Book names | Status | Impact | Next skill | Deadline |
|---|---|---|---|---|---|---|
| 1 | 000660: the LTA floor moves the earnings engine to conventional DRAM while every trigger still watches HBM share and price. LOW can't fire against finalised 2027 HBM prices; share can still slip (Samsung ~40% Q4 HBM revenue reported; 8-Hi requalification from 2Q27). LTA buyers are the same funding-constrained names from yesterday's credit thread | 000660, DRAM (+NVDA) | UPDATED (10-27 #1) | High | `$stress-test 000660` (LTA-renegotiation branch + share-without-price branch), then propose re-aimed triggers for user decision | Before NVDA 18 Nov (Rubin allocation) |
| 2 | Back-end test hours are the next binding constraint: Rubin test ~7× Hopper, tools 6–8 months, TSMC forgoing discounts, and 8-Hi stacks add cubes and base dies per bit. 6857 prints today with zero research | 6857, AEHR (+KLAC) | UPDATED (10-23 #4 / 10-16) | Medium-High | `$brief 6857` on today's print, then `$transcript 6857` for HBM/SoC test-time language | 6857 today; AEHR 2 Nov |
| 3 | NVDA is squeezed from both sides of its bill of materials: inputs reprice up (CoWoS +10–20% reported, HBM 2027 finalised higher, wafers +3–10% 2027) while buyers add priced alternatives (OCI TPU from 2027, Meta Helios in test at a 3:1 cornerstone ratio). No Conviction Triggers to test either side | NVDA (+MRVL, 000660) | UPDATED (10-27 #4) | Medium | `$deepen NVDA` Conviction Triggers (gross-margin vs input-cost leg; non-Nvidia accelerator share at a named Nvidia-pinned cloud) | 18 Nov |
| 4 | 285A/SNDK: SK hynix paid the Kioxia gain out as a special, so it now treats its residual ~14% convertible position as a financial asset to harvest, while Kioxia's ¥800B buyback support ends on 30 Oct, print day. SK's NAND numbers (bits down, ASP +mid-20%) put NAND in the shortage quadrant the 29–30 Oct prints must confirm | 285A, SNDK (+DRAM) | NEW | Medium | `$brief 285A` before 30 Oct (supply-of-stock overhang + LTA cover vs SK hynix's) | 29–30 Oct |
| 5 | NET: Workers AI now serves 1M-token frontier models on SGLang in disaggregated prefill/decode pools, the centralised-inference tier the thesis says Cloudflare does not target. Its first failure was confidentiality, not availability, for a security vendor whose GM floor was already cut to 70% for GPU spend | NET | NEW | Medium-Low | `$brief NET` before 5 Nov, then `$deepen NET` Conviction Triggers (none exist) | 5 Nov |

## Opportunities (ranked)

### 1. 000660: the LTA floor moves the engine, the triggers stay on HBM (UPDATED from 10-27 #1)

- **Topic:** Re-aim the 000660 decision rules now that the business has contracted price floors on conventional DRAM and a finalised 2027 HBM price.
- **Why now:** [[Research/2026-10-28 - 000660 285A DRAM SNDK - SK hynix 3Q26 Business Results Record 104.6T Won Revenue 80pct Margin LTAs Over Half of 2027-28 Capacity - earnings]]: OP ₩83.3T at 80% vs ₩77.2–80.1T expected, beat in price (DRAM ASP +high-20% for a second quarter on ~+10% bits); 14 LTAs, typically five years, >50% of 2027 and 2028 capacity, market-linked within a range, with deposits; 2027 HBM volume and price finalised; DRAM and HBM "effectively sold out" through 2029; management expects the HBM vs conventional profitability gap to narrow meaningfully. ~₩100T FY26 return, Q3 ₩20,000 dividend (half Kioxia special), ₩20T buyback of which ~₩10T goes to employee and executive compensation.
- **Vault connection:**
  1. Earnings note + [[Theses/000660 - SK Hynix]] Conviction Triggers: LOW needs Samsung >35% of first-two-quarter Rubin allocation AND realised HBM price −10% YoY. With 2027 HBM price fixed, the price leg cannot trip in 2027, so LOW is inert even if the share leg is crossed. Yesterday's "share vs price" tension resolves to "price is locked, share is open".
  2. [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]]: Rubin Ultra moves to 8-Hi HBM4/HBM4E with a separate Nvidia qualification from 2Q27, which defers the 12-Hi HBM4E premium HIGH leg 2 leans on; today's News Brief also carries a bloomingbit report of Samsung at ~40% of Q4 HBM revenue. Share is the variable moving, and no trigger is written to catch it on its own.
  3. [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]] + [[Research/2026-10-27 - Insight Surface Scan]] #2: the LTA book's counterparties include hyperscalers now funding 2027 capex from equity (Meta up to ~$97.5B, ATM unagreed) and buyers the credit market is rationing. An LTA with deposits is a floor only as strong as the buyer's next funding round. The base rate ([G-10], Industry #3) is that memory LTAs and prepayments get signed at peak tightness and renegotiated at the turn.
  4. Earnings note: management says the HBM-to-conventional gap narrows and Nanya printed ~80% OM as a pure commodity name. Insight #4 and Risk #6 treat conventional DRAM as the cyclical part; under LTAs it is now the contracted part. The thesis hierarchy is inverting.
- **Model trigger:** Industry #3 (capital-cycle, LTAs at the peak) + Industry #7 (units vs price: shortage quadrant) + Industry L1 (DRAM less cyclical) + [G-10] base rate, applied adversarially to L1 + [G-8] (~₩10T of buyback to compensation). L1, Industry #7 and the LTA disclosure all point the same way, which is the **disconfirm** cue.
- **Falsifier:** LTA terms show a floor with no upper band, or deposits large enough (≥1 quarter of contracted revenue) that renegotiation is costly for the buyer; or Nvidia's 18 Nov allocation shows SK ≥60% of Rubin.
- **Priced-in check:** Partially priced. 000660 trades at ~4.7× NTM P/E (Live Portfolio table), so the market prices peak-margin cyclicality and does not credit LTA duration; it also still reads HBM share as the swing factor. **Non-consensus:** the swing factor is now LTA durability on conventional DRAM, and the thesis's own triggers can't register a share loss.
- **Expected impact:** High (High weight in Live Portfolio; triggers are the decision rule).
- **Suggested approach:** `$stress-test 000660` with two branches: (a) LTA renegotiation at the turn (price range lower bound, deposit size, buyer funding), (b) share loss with prices held (8-Hi qual outcome 2Q27, Samsung Q4 ~40%). Then propose replacement LOW wording that fires on share alone, plus an LTA-floor leg. User decides any trigger change.

### 2. Back-end test hours become the binding constraint (UPDATED from 10-23 #4 and 10-16)

- **Topic:** Test capacity (tester-hours per GPU and per HBM bit), not wafers or CoWoS slots, as the 2027 constraint, and who gets paid for it.
- **Why now:** [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]]: Blackwell 3–4× Hopper test time (Nomura: final test ~4×), Rubin up to 7×; tool lead times 3–6 → 6–8 months; TSMC placed 2026 tool orders at existing prices with no discounts sought; TSMC's equipment needs 1.9× the original estimate by July. Advantest reports today (28 Oct); no 6857 research note in the last 30 days.
- **Vault connection:**
  1. CoWoS note + SK hynix earnings note: SK says lowering stack height means more cubes, more base dies and more back-end work per bit. The Rubin Ultra 8-Hi note puts that at up to ~1.63× stacking-count sensitivity. More cubes means more KGSD final-test insertions, where [[Theses/6857 - Advantest]] holds ~95% share and SK hynix is single-sourced on V93000.
  2. [[Research/2026-10-23 - Insight Surface Scan]] #4: Nvidia test demand 2× CY26→27 vs Advantest ~5,000 systems a year (+67%). Today's 7× Rubin multiple makes the gap wider than the unit figures alone imply: a capacity shortfall in tester hours is either pricing power for 6857 (Business Model: ASP +15–20% expected on EXA Scale) or share leakage to Teradyne/SLT ([[Theses/AEHR - Aehr Test Systems]] LOW trigger on an Advantest WLBI roadmap).
  3. Live Portfolio: 6857 +7.7% 1W and +44.4% 3M while LRCX −8.2% and AMAT −6.1% 1W. The tape is already rotating toward back end; 6857 is Low weight with Conviction Triggers that have headers and no thresholds (`_catalyst.md` 2026-10-25).
- **Model trigger:** Industry #8 (architecture moves the bottleneck: 8-Hi and larger packages move scarcity into test) + Industry #1 (inelastic supply: 6–8 month tool lead times) + Industry #19 caution (TSMC paying list to secure delivery is order pull-forward, not utilisation).
- **Falsifier:** Advantest's print guides SoC/memory test orders flat or cites customer digestion; or Nvidia/TSMC disclose test-time reduction (BIST/SLT shift) that caps tester-hour growth below unit growth.
- **Priced-in check:** Partially priced (6857 P/E NTM 89.8, +133% 1Y). **Non-consensus:** the market prices AI test as unit growth; the 7× test-time multiple and 8-Hi cube count make it hours growth, which compounds on top.
- **Expected impact:** Medium-High for 6857 (could justify threshold triggers and a sizing discussion), read-across to AEHR (2 Nov) and KLAC AP inspection (Insight #4).
- **Suggested approach:** `$brief 6857` on today's print (orders, HBM vs SoC split, capacity plan vs 5,000/yr, ASP), then `$transcript 6857` for test-time language; draft threshold lines for the empty triggers for user decision.

### 3. NVDA: input costs up, buyer alternatives widening (UPDATED from 10-27 #4)

- **Topic:** Nvidia's gross margin is now pressed from both ends: suppliers are repricing (packaging, memory, wafers) while the largest buyers are building priced alternatives.
- **Why now:** CoWoS note (TSMC weighing +10–20% CoWoS, 2027 wafers +3–6% finalised per Liberty Times or +5–10% considered); SK hynix note (2027 HBM price finalised at terms that "faithfully reflect" HBM4's value); [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]] (Google TPUs inside OCI from 2027, the first hyperscale environment other than Google's, plus SambaNova on decode); Meta note (Nvidia $3B vs AMD $1B cornerstone checks as Helios racks enter test).
- **Vault connection:**
  1. CoWoS note + [[Theses/NVDA - Nvidia]] Industry Context: the thesis credits TSMC with deliberately under-pricing through the AI step-change. A CoWoS increase means the integrator is taking a larger share of the package budget, and the HBM in that package now has a finalised higher 2027 price.
  2. Oracle note + Meta note: Oracle's OCI margin is set by what it pays Nvidia; a second credible supplier on the same menu gives Oracle price discovery. Meta's 3:1 check ratio on the day Helios goes into test reads as Nvidia paying for allocation. Both are buyer-side alternatives arriving in the same 2027 window as supplier-side price rises.
  3. [[Research/2026-10-27 - Insight Surface Scan]] #4: Nvidia capacity sits on the shortest-duration paper in the Anthropic book. Shorter duration plus rising input cost plus a priced alternative is the setup in which gross margin, not units, is the first variable to move.
- **Model trigger:** [G-13] (the single mispriced operating variable is gross margin, not units) + Industry #1 (bottleneck pricing power migrating up-chain to TSMC and memory) + [[Lens - Value Layer Monopoly]] (which layer keeps the margin when inputs reprice). Disconfirm: Nvidia has passed cost through every generation since Hopper.
- **Falsifier:** NVDA's 18 Nov guide holds gross margin at or above the prior range with Rubin mix rising; or OCI's first TPU tenant is a lab already on TPU (neutral) rather than an Nvidia-only tenant moving.
- **Priced-in check:** Partially priced (NVDA −2.0% 1W, P/E NTM 48.8, CFY EPS growth −4.8% in the table). **Non-consensus:** the market debates units and financing; the margin squeeze from both sides isn't written into any vault trigger.
- **Expected impact:** Medium (Medium weight; no triggers to test against).
- **Suggested approach:** `$deepen NVDA` Conviction Triggers before 18 Nov: (a) gross margin vs input-cost pass-through, (b) non-Nvidia accelerator share at a named Nvidia-pinned cloud (OCI), plus the 10-27 duration and guarantee legs. User decides wording.

### 4. 285A/SNDK: SK hynix is now a seller of Kioxia, and the NAND prints test the shortage quadrant (NEW)

- **Topic:** Supply-of-stock overhang on 285A and NAND price confirmation into the 29–30 Oct prints.
- **Why now:** SK hynix earnings note: the Kioxia gain is paid out as a ₩10,000/share special inside the Q3 dividend with the rest at year-end, and a ₩22.9T investment-valuation loss sits in Q3 non-operating lines (unattributed). SK's NAND bits fell slightly with ASP +mid-20%; 321-layer >50% of domestic capacity. SNDK reports 29 Oct, 285A on 30 Oct, the same day Kioxia's ¥800B buyback support ends.
- **Vault connection:**
  1. SK hynix earnings note + [[Research/2026-10-25 - 000660 285A - SK Hynix Reportedly Weighs 16T Won Special Dividend From Kioxia Gains - news]]: distributing the gain marks the residual ~14% convertible position as a financial asset to harvest, which is a future seller in [[Theses/285A - Kioxia]].
  2. [[Theses/285A - Kioxia]] Industry Context: Kioxia targets ~50% of 2028 shipments under LTAs. SK hynix just disclosed >50% of 2027–28 DRAM capacity under LTAs with deposits. If Kioxia's print shows a weaker LTA structure than SK's, the NAND floor is thinner than the DRAM floor priced into the same sleeve.
  3. Today's News Brief (YMTC calls the shortage through 2029; enterprise SSD +23–28% Q4) + 10-19 memory-sleeve China branch: a Chinese producer calling tightness to 2029 is either confirmation or the share-over-price setup L1 warns about (YMTC #3 in bits).
- **Model trigger:** Industry #7 (units down, prices up = shortage) + Industry #16 (YMTC parallel market) + [G-8] (SK treating Kioxia as financial capital).
- **Falsifier:** 285A guides LTA cover ≥ SK's (>50% of 2027) with buyback replaced by new support, or SK hynix states it will hold the convertible to conversion.
- **Priced-in check:** Partially priced: 285A −9.3% 1W, −21.7% 3M and SNDK −8.0% 1W, so the tape already discounts something; neither 285A nor SNDK has Conviction Triggers to tell the user what.
- **Expected impact:** Medium (two Low-weight names plus DRAM sleeve; the overhang matters most if the print disappoints).
- **Suggested approach:** `$brief 285A` before 30 Oct: convertible terms and lock-up, buyback replacement, LTA cover vs SK. Fold the SNDK read into the same brief or the open `$brief SNDK` follow-up.

### 5. NET: frontier long-context inference is a tier the thesis says Cloudflare doesn't serve (NEW)

- **Topic:** Whether Workers AI has drifted from edge inference into centralised frontier serving, and what that does to gross margin and the security brand.
- **Why now:** [[Research/2026-10-28 - NET - Cloudflare Workers AI GLM-5.3 KV Cache Cross-Customer Exposure and SGLang Remediation - news]]: GLM-5.3 at a 1,048,576-token context served on open-source SGLang in disaggregated prefill/decode pools; a pool/context mismatch shipped at launch exposed one customer's prompts and partial generations to another (155 responses, 13 days, prompts >681,280 tokens). NET reports 5 Nov.
- **Vault connection:**
  1. KV-cache note + [[Theses/NET - Cloudflare]] Industry Context ("heavy training and frontier model inference remain with centralized hyperscaler GPU clusters ... Cloudflare targets the latter" — lightweight, latency-sensitive). Serving 1M-token frontier contexts is the centralised tier, and it runs on SGLang rather than the in-house Infire engine the thesis credits with 80%+ GPU utilisation.
  2. NET Business Model: GAAP GM 77.7% (Q4 2024) → 71.8% (Q2 2026) with the long-term floor cut to 70% for Workers AI GPU spend. Frontier long-context serving is the most memory-heavy and least utilisation-friendly inference there is; the SK hynix call lists KV-cache tiering eSSD as a new memory product category, i.e. the cost of holding KV state is rising.
  3. NET Risk #10 (outages, Aug 7–14 partial incidents): the failure mode has moved from total to partial to silent tenant-isolation faults, the one a security vendor can least afford.
- **Model trigger:** Lens - Automation & AI Readiness (AI serving as a capability vs a cost centre) + [G-6] (moat type: traffic-interception position vs commodity GPU serving) + [G-10] (base rate for security vendors after a confidentiality incident). First firing for Automation & AI Readiness in recent scans.
- **Falsifier:** Q3 (5 Nov) shows GM stable at ≥72% with Workers AI usage up, or management states frontier long-context models are a small, capped catalogue tier.
- **Priced-in check:** Not priced as far as the vault can see: NET +3.4% 1W, +16.0% 1M, P/E NTM 286; the market reads Workers AI as optionality. **Non-consensus:** it may be a margin and trust liability on the expensive tier.
- **Expected impact:** Medium-Low (Low weight; no Conviction Triggers).
- **Suggested approach:** `$brief NET` before 5 Nov (Workers AI GM drag, frontier-model catalogue share, incident disclosure), then `$deepen NET` to write first Conviction Triggers.

## Blind Spots & Attention

| Gap | Evidence | Why it matters |
|---|---|---|
| `$stress-test 000660` not run | Ninth scan; print has passed | Triggers now inert on price (opp #1) |
| `$stress-test SPCX` overdue | Sixth scan; 26 Oct passed | H1-2027 stacked window untested (carry) |
| 6857 research-dark into its print | 0 notes / 30d; Triggers have no thresholds | Opp #2; today is the print |
| NVDA, 285A, SNDK, NET missing Conviction Triggers | Extractor and `_catalyst.md` | 285A and SNDK print in 1–2 days with nothing to score |
| PLTR (Full weight) dark | No note since 25 Oct Log; prints 2 Nov | `$stress-test PLTR` follow-up still open |
| `_followups.md` Open > 100 | 107 open before this run, soft cap 50 | ⚠️ Backlog; this run updated four entries (000660, 6857, NVDA, 285A) and added one (NET): 108 open after |

**Research velocity (today's 9 notes, filename tickers):** 000660 6, NVDA 4, AMAT 3, LRCX 2, KLAC 2, NBIS 2, DRAM 2, 285A 1, SNDK 1, NET 1, MRVL 1, SPCX 1; plus non-held ASMI, BESI, META, AMD, ORCL, CBRS, CRWV, TSM. Held and dark today: PLTR, 6857 (only via propagation), AEHR.

**Attention vs conviction:** today's flow centres on 000660 (six notes) on print day, which is aligned with its High weight. The mismatch is 6857: the thesis's central claim (HBM test-time elongation) got its strongest datapoint today in a note filed under other tickers, and the name prints today unbriefed. PLTR remains Full weight with no new research into 2 Nov.

**Supply-chain correlation:** opps #1, #2 and #3 share one mechanism. Suppliers of scarce inputs (SK hynix, TSMC packaging, testers) are converting scarcity into contracted price (LTAs with deposits, CoWoS increases, list-price tool orders). Holders on the supplier side (000660, 6857, LRCX/AMAT/KLAC) gain; NVDA pays. The single event that breaks the pattern is a buyer funding failure: the LTA deposits and list-price orders were signed by the same buyers the 27 Oct scan showed being rationed by credit.

**Macro exposure:** [[Macro & Technology/Sustainability of AI Capex]] gains a supplier-side datapoint (memory capacity contracted to 2028 against buyer capex increasingly equity-funded). [[Macro & Technology/AI Datacenter Financing Mechanism Design]] should treat LTA deposits as buyer prepayment, the mirror of the neocloud customer-advance point. FOMC lands today (28 Oct, no SEP). Scenario weights unchanged.

**Registry drift:** `.data/news_stories` not re-mined (lean incremental read); no proposals.

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| Industry #1 (bottlenecks) | #2, #3 | Discriminating: test hours (6857 gains) vs up-chain repricing (NVDA pays) |
| Industry #3 / #7 / L1 | #1 / #1, #4 / #1 | Memory cycle lenses; L1 used adversarially against the LTA claim |
| Industry #8 / #16 / #19 | #2 / #4 / #2 | Architecture moves the bottleneck; YMTC parallel market; order pull-forward caution |
| [G-8] capital allocation | #1, #4 | Comp-allocated buyback; Kioxia stake as financial capital |
| [G-10] base rate | #1, #5 | LTA renegotiation at the turn; security-vendor incident base rate |
| [G-13] / [G-6] | #3 / #5 | Gross margin as the mispriced variable; moat type for NET |
| Value Layer Monopoly | #3 | Which layer keeps margin as inputs reprice |
| Automation & AI Readiness | #5 | First firing in recent scans |
| Never fired | [G-3] reflexivity, [G-4] Perez, [G-14] Jevons, Management & Culture | [G-3] fired on four of five yesterday and none today: the credit loop is still live but today's flow is supplier-side. Management & Culture should fire on SK hynix's ~₩10T comp buyback; Jevons on KV-cache tiering demand |

## Catalyst skim (light; `_catalyst.md` 2026-10-25 plus thesis Catalysts, no `$catalyst` rebuild)

| Date (Sydney) | Event | Book relevance |
|---|---|---|
| **28 Oct** | 6857 Q2 FY26; FOMC (no SEP); 000660 printed | Opp #2; opp #1 now post-print |
| **29 Oct (~01:00)** | ASMI Q3 call | Number for 1.4nm SAM/share: AMAT LOW (ASMI >55% ALD at 2nm) touched, not fired |
| **29 Oct** | KLAC Q1 FY27 (US 28 Oct after close); SNDK; Samsung Q3; AIXA | Opp #2 KLAC AP read; opp #4; Samsung HBM share for opp #1 |
| **30 Oct** | 285A Q2 FY26 + end of ¥800B buyback support; 6981 Murata | Opp #4; 10-26 substrate/MLCC falsifier |
| 2–3 Nov | PLTR, AEHR (2 Nov); AMD (3 Nov) | PLTR attention gap; AEHR test read for opp #2; Helios read for opp #3 |
| 5 Nov | NET; LITE | Opp #5 |
| 9–10 Nov | CRWV → NBIS Q3; US CPI (10 Nov) | 10-27 #2 falsifier (funding path, Béthune 60 MW Dec) |
| 12 Nov (just outside) | AMAT Q4 FY26 | ALD share vs ASMI; Besi ~20% accounting |
| 18 Nov | NVDA Q3 FY27 | Opps #1, #3 |

## Carry-forward (not re-ranked)

- NBIS funding path (10-27 #2): [[Research/2026-10-28 - NBIS CRWV SPCX - Nebius Raises 250M Euros for Bethune Lille Data Centre First 60MW in December Stock Up 11pct - news]] is a sentiment print (~1.1–1.4% of 2026 capex, structure unknown). The December 60 MW Béthune phase is a dated OQ #1 test on a site already flagged for delays. `$stress-test NBIS` before 10 Nov stands.
- SPCX H1-2027 stacked window (10-27 #3): unchanged; `$stress-test SPCX` overdue.
- MRVL capital axis (10-27 #5): Oracle TPU volume flows to Google's compute-die partners, not Marvell; unchanged.
- ASMI vs AMAT ALD: [[Research/2026-10-27 - ASMI AMAT LRCX KLAC 000660 - ASM Reports Third Quarter 2026 Record 1p16B Revenue 2027 Above 5p7B First 1p4nm Sales - earnings]] moves AMAT toward its LOW leg and the supply-capped 2027 WFE read pushes the cycle peak out a year. Tonight's ASM call gives the number. Score at AMAT 12 Nov.
- Besi orders: [[Research/2026-10-27 - BESI AMAT 000660 - Besi Q3 2026 Orders EUR342.6M Up 96pct Hybrid Bonding Orders YTD Over 2x 2025 - earnings]] supports the "not an HBM play" insight; memory is one of three order legs, so the 8-Hi rethink is not a Besi demand cut.
- Substrate/passives (10-26 #4) and memory-sleeve China branch (10-19): unchanged; Murata 30 Oct and YMTC's shortage-to-2029 call are the next reads.
