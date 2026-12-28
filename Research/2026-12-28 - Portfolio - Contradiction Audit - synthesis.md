---
date: 2026-12-28
tags: [research, portfolio, contradiction-audit]
status: draft
sector: Portfolio
ticker: PORTFOLIO
tickers: [000660, NBIS, BTC-CRYPTO, ANT, NET, PANW, MRVL, SPCX, NVDA, CRWV, AVGO, LITE, SNDK, 285A, LRCX, MU, FORM]
source: vault-contradictions workflow
source_type: synthesis
confirmed_cross_thesis_count: 0
propagated_to: []
---

# Portfolio Contradiction Audit — 2026-12-28

**Biweekly** persist run (Monday pass, 28 December 2026, Alexs iMac). It re-checks the 145-row table in [[Research/2026-12-21 - Portfolio - Contradiction Audit - synthesis]], which carries rows 1–138 from the 12-14 and earlier audits. It then pairs the substantive evidence filed after the 21 Dec 22:00 vault sync: **47 primary Research notes** (10 dated 22 Dec, 1 dated 11 Dec but synced 23 Dec, 11 synced 24 Dec including one dated 17 Dec, 9 dated 25 Dec, 9 dated 27 Dec, and 7 dated 28 Dec and still uncommitted) plus **4 Insight Surface Scans** ([[Research/2026-12-22 - Insight Surface Scan]], [[Research/2026-12-24 - Insight Surface Scan]], [[Research/2026-12-25 - Insight Surface Scan]], [[Research/2026-12-28 - Insight Surface Scan]]). Method: `.claude/skills/assumptions/SKILL.md` ## Method, fanned out per `.claude/workflows/vault-contradictions.js` (enumerate → extract → pair → verify → synthesize).

**Book delta vs 12-21: none.** The Holdings table in [[Live Portfolio]] (between `<!--TABLE-START-->` and `<!--TABLE-END-->`) still lists seven rows: **000660 (Full), NBIS (Full), Bitcoin short (Full - Short), ANT (Full), NET (Medium), PANW (Medium) and MRVL (Medium)**. The file is unchanged since the 8 Dec 22:00 sync, and its marks remain the **8 Dec 09:06 FMP refresh** (20 days stale). In-scope theses: **62** (61 `status: active` plus 1 `status: draft` live holding, [[Theses/ANT - Anthropic]]). Substantive thesis edits after 21 Dec landed in five passes: **5 theses** on 22 Dec (`99bca0f37`), **5 theses** on 23 Dec (`5e76da322`, the 11 Dec optical expert call), **13 theses** on 24 Dec (`ea8f9ebd1`), **12 theses** on 25 Dec (`e58ae5967`), **18 theses** on 27 Dec (`c182e0f65`), and **8 theses** in the 28 Dec working tree (uncommitted `/sync`). The 24 Dec commit touched all 113 theses, but for most of them the change was only the FMP `key_metrics` price/market-cap refresh plus a "Numbers refresh" log line; [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] changed only in its Price and Market Cap rows. No `status:` or `conviction:` line changed in any thesis since 21 Dec. No Grok Build queue; zero conviction or status edits.

## Thesis Delta

**Confirmed cross-thesis contradictions: 0.**

The vault absorbed 47 primary Research notes and four surface scans since 21 Dec, sharpening the two carried closest calls and adding eight new candidate pairs (rows 146–153). None survived adversarial verify:

- **Row 127 (ANT ↔ SPCX, SpaceXAI contract) remains the #1 near-miss — sharpened by price, still `real=false`.** [[Research/2026-12-28 - ANT SPCX - Anthropic Compute Deal with SpaceX Grows to up to 120.5 Billion Through 2029 - news]] confirms the ceiling grew from ~$45B to up to **$120.5B** through 2029 (~$3.1B/month at full delivery; Anthropic **34.5%** of SpaceX Q3 revenue), cancellable on 90 days after the January/March 2027 windows. [[Research/2026-12-28 - ANT NBIS - Anthropic Pays SpaceX Up to 3.6x Cloud Rates per Citi - news]] puts the rate at ~**$40B/GW/yr**, up to **3.6x** Citi's $11–14B cloud range, and models an exit by Q3 2027. The pair still fails on the same three grounds: (1) ANT's `→ HIGH` trigger keeps the **"exits or reprices"** disjunction, and Citi's modelled exit is the exit branch, not a forced SPCX loss; (2) SPCX's `→ LOW` trigger is written on the **CSA book** ("first CSA termination cascade"), not Anthropic by name; and (3) **scope** — ANT is still `status: draft` and SPCX is off-book.
- **Row 128 (soft-tier GPU rent, ANT Bull vs NBIS) is the closest held-vs-held pair and got sharper, still `real=false`.** ANT's Bull Case says "GPU rental deflation ... lowers the cost of the flexible tier". NBIS Risks says its 2027 prepayment pool "depend[s] on short contracts pricing at ~2.25× long ones". Since 21 Dec the short end fell: December five-model GPU spot **−7.4%** ([[Research/2026-12-22 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Fall in December and Blackwell Payback Cushion - news]]) and the one-year B200 offtake **$5.5 → $4.17** ([[Research/2026-12-27 - NBIS CRWV NVDA - CoreWeave Says 2027 Demand Is 10x Spare Supply as B200 Offtake Falls to 4.17 - news]]). It still fails because NBIS's Summary does not require rent inflation ("right that a Rubin GPU-hour is worth $10 and still be early"), its Microsoft/Meta contracts are take-or-pay and not priced off spot, and the two sides sit on different tenors (ANT's cancellable peaking tier vs NBIS's contracted 1–5 year book). ANT's own Bear Case already names the portfolio link.
- **New held-vs-held pairs fail on tenor, segment or scope:**
  1. **Row 146 (ANT vs NBIS — SpaceX re-let supply).** If Anthropic exits SpaceX's ~1 GW by Q3 2027 and SpaceX re-lets it, NBIS logs a possible supply-side repricing of short-term GPU benchmarks. The re-let is a scenario, NBIS is not named, and NBIS's long contracts are not priced off spot.
  2. **Row 147 (NET vs ANT — $8.6B deal structure).** ~92% of the $8.6B is dedicated single-customer infrastructure on Cloudflare-owned hardware ([[Research/2026-12-22 - NET ANT - Cloudflare Overcomes Historic Resistance to Bad Hardware Deals with AI Labs - deep-dive]]). The counterparty is still unnamed, and the author's "smart money" points to OpenAI. Edge CPU capacity for agents is not flexible GPU capacity.
- **Memory share vs price (rows 95/82/68/141 and new row 148).** Three houses now forecast Samsung leading 2027 HBM, and Omdia puts Nvidia's share of HBM demand at **43%** in 2027, while the same note has 2027 HBM supply prices **50–90%** above 2026 and SK hynix started 8-Hi HBM4E mass production early on 27 Dec. Share rotation with rising prices is not a price contradiction.
- **Internal contradictions — not cross-thesis clashes — remain the live-book risk.** [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] is **unchanged** at **High**: no substantive edit since 21 Dec, Key Non-consensus Insights still argue the long, Bull Case still carries "Fed cuts 100bps", and there is still no `## Conviction Triggers`. [[Theses/000660 - SK Hynix]] stays **High** and is **sharpened, two-sided**: held Full at `conviction: low`, with the 2027 Samsung-crossover forecasts now joined by DDR5 spot −16% and a $10B outside fund, against the early 8-Hi HBM4E start and 50–90% higher 2027 HBM prices.

## Summary

- **Count:** 0 confirmed cross-thesis contradictions (`confirmed_cross_thesis_count: 0`).
- **Candidates reviewed:** **153** (145 re-verified + **8 new**, rows 146–153). **Rejected:** 153. Every cross-thesis audit since 2026-09-07 has returned zero confirmed.
- **Scope-gated flag:** row 127 (ANT ↔ SPCX trigger mirror) remains the closest pair, now priced at up to 3.6x cloud rates, and still fails on the "or reprices" disjunction, CSA-book wording and scope (ANT `draft`, SPCX off-book).
- **Closest calls:**
  1. **Row 127, Anthropic's SpaceXAI contract (ANT ↔ SPCX) (carried; sharpened).** Up to $120.5B on 90-day paper after Jan/Mar 2027; Citi models an exit by Q3 2027. Fails on disjunction, CSA-book wording and scope.
  2. **Row 128, soft-tier GPU rent (ANT Bull vs NBIS) (carried; sharpened; held vs held).** ANT benefits from GPU rental deflation; NBIS's prepayment pool depends on short contracts at ~2.25× long ones, and short-tenor prices fell. Fails because NBIS does not require rent inflation and its anchor contracts are take-or-pay.
  3. **Row 146, SpaceX re-let of exited Anthropic capacity vs NBIS short-term pricing (NEW; held vs held).** Scenario only; NBIS not named; tenor split.
  4. **Rows 95 / 82 / 68 / 141 / 148, 2027 HBM share and price (NVDA vs 000660).** Samsung-crossover forecasts and Omdia 43% against 50–90% higher 2027 HBM prices; NVDA off-book with no `## Conviction Triggers`.
- **Near-misses carried:** rows 97 / 123 / 133 / 142 (Nvidia vendor guarantees vs NBIS backlog-to-revenue), row 102 (NAND discipline), row 107 (WFE vs memory capex timing), rows 136 / 143 (MRVL–LITE deal-block asymmetry), row 139 (NET $8.6B counterparty), row 140 (PANW Applied Compute).
- **Watch for a future `real=true`:**
  - **Row 127:** flips if ANT is promoted to `active` and SPCX's `→ LOW` trigger is re-specified on Anthropic by name ahead of the Jan/Mar 2027 windows.
  - **Row 128 / 146:** flips if NBIS's Summary or triggers come to depend on short-tenor or uncontracted re-rent pricing, and a disclosed Anthropic exit is shown to reset that price.
  - **Row 147:** flips only if NET's unnamed $8.6B counterparty is disclosed as Anthropic *and* the contract converts flexible GPU capacity into long-dated non-cancellable obligations.
  - **Rows 95 / 82 / 68 / 141 / 148:** flips if `$deepen NVDA` writes HBM price capture as a bull / HIGH leg while 000660 keeps its pricing leg.
- **Does not change** conviction or status on any thesis; no thesis file or Live Portfolio edited.
- **Top pressure-tests (not confirmed contradictions):**
  1. **000660 on 31 Dec:** Wuxi/Dalian US tool-licence expiry and the 16-Hi Kinex window, with Trump reportedly ruling out a veto and the best case read as two fabs frozen at current technology; then the late-January Q4 print.
  2. **NBIS short-long spread into the 1 Jan Vineland generator stop** (16 of 58 generators) and the 2027 funding gap.
  3. **ANT into the 5 Jan lock-up step:** Barclays' ~14% Q4 q/q estimate sits just under the 15% leg of the first `→ LOW`, which needs two consecutive 2027 quarters; still no supply trigger.
  4. **BTC short cover rules ahead of end-January 2027 PQ BIP drafts**, with the Strategy cost basis on file still $46.4K against $75,340 in the 21 Dec filing per [[Research/2026-12-28 - Insight Surface Scan]].
- **Followups:** no append. Nothing confirmed.
- **Evidence base:** Live Portfolio Holdings table; `Theses/` frontmatter (61 active + ANT draft = 62 in-scope); git diffs `99bca0f37`, `5e76da322`, `ea8f9ebd1`, `e58ae5967`, `c182e0f65` and the 28 Dec working tree, with FMP refreshes excluded; key sections and `## Conviction Triggers` of 000660, NBIS, BTC-CRYPTO, ANT, NET, PANW, MRVL and SPCX; the 47 primary Research notes and 4 scans.

## Evidence

### Confirmed cross-thesis

| Topic | Thesis A claim | Thesis B claim | Evidence favors | Pressure-test |
|---|---|---|---|---|
| — | — | — | **None survived verify** | — |

**Confirmed count = 0.**

### Re-verified rows (1–145)

Rows 1–145 were re-checked against the 22–28 Dec evidence and current thesis text. None flipped. Rows with material movement:

| # | Topic | 22–28 Dec movement | Still not real because |
|---|---|---|---|
| 127 | Anthropic's SpaceXAI contract (ANT ↔ SPCX) | Ceiling up to $120.5B through 2029, ~$3.1B/month, 34.5% of SpaceX Q3 revenue, 90-day cancellable after Jan/Mar 2027 ([[Research/2026-12-28 - ANT SPCX - Anthropic Compute Deal with SpaceX Grows to up to 120.5 Billion Through 2029 - news]]); Citi ~$40B/GW/yr, up to 3.6x cloud, exit modelled by Q3 2027 ([[Research/2026-12-28 - ANT NBIS - Anthropic Pays SpaceX Up to 3.6x Cloud Rates per Citi - news]]) | **Unchanged on all three grounds:** "or reprices" disjunction, CSA-book wording, scope (ANT `draft`, SPCX off-book). Citi's exit is the exit branch of ANT's disjunction |
| 128 | Soft-tier GPU rent (ANT Bull vs NBIS) | December GPU spot −7.4%; one-year B200 offtake $5.5 → $4.17; Citi cites Nebius Q3 1–5 yr pricing >$25B/GW and short-term clusters >2x reserved | **Opposite sensitivity, one-sided requirement.** NBIS Summary does not require rent inflation; anchor contracts take-or-pay; tenor split (extended in row 146) |
| 95 / 82 / 68 / 141 | 2027 HBM price and share (NVDA vs 000660) | Counterpoint 2027 shipment share Samsung 40% vs SK hynix 37% ([[Research/2026-12-22 - 000660 MU - Samsung to Overtake SK Hynix with 40 Percent HBM Shipment Share - news]]); TrendForce revenue share SK hynix 45% → 32% ([[Research/2026-12-27 - 000660 MU NVDA - Samsung Plans 20 Trillion Won HBM4E Build of up to 160,000 Wafers - news]]); Omdia Nvidia HBM demand share 43% in 2027, 2027 HBM prices +50–90% ([[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]]) | **Risk-vs-Bull; share vs price; NVDA off-book with no Triggers** (extended in row 148) |
| 97 / 123 / 133 / 142 | Nvidia vendor leverage and neocloud credit (NVDA vs NBIS / CRWV) | Nvidia halted its CoreWeave unsold-capacity pledge ([[Research/2026-12-24 - CRWV NBIS NVDA - Nvidia Halts Its Pledge to Buy CoreWeave Unsold Capacity - news]]); rent-not-sell narrowed to "wherever there are questions" ([[Research/2026-12-24 - NVDA NBIS CRWV - Nvidia Plan to Own and Rent AI Systems Where End Use Is in Doubt - news]]); SB Energy IPO paused, up-to-$105B backstop hinges on financing ([[Research/2026-12-27 - NBIS NVDA CRWV - SoftBank Pauses SB Energy IPO and Tests the 500 Billion Ohio Campus - news]]) | **Vendor credit support / consistent roles.** NBIS reads the CoreWeave halt as a relative positive |
| 102 / 126 | NAND capex vs NAND bit discipline (LRCX vs SNDK / 285A) | TrendForce sees mild 2027 NAND oversupply and 1H27 NAND contract drops ([[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]]) | **SNDK/285A internal + same-direction weakening; all off-book** |
| 131 | Cryptanalytic factor (BTC short, ANT, NET, PANW) | No new BTC research note or substantive BTC thesis edit since 21 Dec | **Correlation / same direction; sizing and internal-rule gap** |
| 136 / 143 | MRVL–LITE deal-block asymmetry | 424(b)(3) sets 9 Feb 2027 votes; LITE vote needs a majority of outstanding shares ([[Research/2026-12-24 - MRVL LITE - Marvell Lumentum 424B3 Prospectus Sets February 9 Votes - deep-dive]]) | **Deal-structure asymmetry on one transaction; LITE off-book** |
| 139 | NET $8.6B frontier-AI deal vs ANT | ~92% dedicated single-customer infrastructure; counterparty unnamed, "smart money" points to OpenAI ([[Research/2026-12-22 - NET ANT - Cloudflare Overcomes Historic Resistance to Bad Hardware Deals with AI Labs - deep-dive]]) | **Counterparty unconfirmed + segment** (extended in row 147) |
| 140 / 145 | PANW open-weight / AI security vs ANT | Terra Security, third deal since 18 Nov ([[Research/2026-12-24 - PANW - Palo Alto Networks Agrees to Buy Terra Security - news]]); Anthropic OSS Scanner free, no paid tier ([[Research/2026-12-25 - ANT PANW - Anthropic OSS Scanner Early Results and Patch Rates - deep-dive]]) | **Growing pie / hybrid mix; ANT-internal monetisation question** |
| 144 | China export rules vs 000660 / NVDA | S.6088 passed House 331–0; Trump said he will sign; no-veto report; 31 Dec Wuxi/Dalian licence expiry ([[Research/2026-12-28 - 000660 - Trump Reportedly Rules Out a Veto on the China Chip Bill SK Hynix China Fabs Just Lost Their Way Out - news]]) | **Shared policy risk / same direction** (extended in row 151) |

All other rows: no new evidence that changes the verdict.

### New candidates (adversarial verify → real=false)

| # | Topic | Thesis A | Thesis B | Why not real |
|---|---|---|---|---|
| 146 | **SpaceX re-let of exited Anthropic capacity vs NBIS short-term pricing (NEW; held vs held; extends 128)** | [[Theses/ANT - Anthropic]] Bull "barbell pays twice": GPU rental deflation lowers the flexible-tier cost; Citi models a SpaceX exit by Q3 2027 ([[Research/2026-12-28 - ANT NBIS - Anthropic Pays SpaceX Up to 3.6x Cloud Rates per Citi - news]]) | [[Theses/NBIS - Nebius Group]] Risks (28 Dec): if SpaceX re-lets exited capacity at lower rates, short-term GPU benchmarks could face repricing; short-long spread ~2.25× funds the 2027 prepayment pool | **Scenario + tenor split.** The re-let is hypothetical, NBIS is not named, and NBIS's 1–5 year contracts (>2x reserved on short-term clusters per Citi) are not priced off spot |
| 147 | **NET $8.6B dedicated-hardware deal vs ANT flexible-GPU rule (NEW; held vs held; extends 139)** | [[Theses/NET - Cloudflare]]: ~92% of $8.6B is dedicated single-customer infrastructure on Cloudflare-owned hardware, raising a capital-intensity question | [[Theses/ANT - Anthropic]] `→ LOW`: converts flexible GPU capacity into long-dated non-cancellable or prepaid commitments | **Counterparty unconfirmed + segment.** Lab unnamed and "smart money" points to OpenAI; agent edge CPU capacity, not flexible GPU clusters; NET's internal margin question is not an ANT bet |
| 148 | **2027 HBM share crossover vs HBM price and 8-Hi HBM4E (NEW; extends 141)** | [[Theses/000660 - SK Hynix]] Risks (28 Dec): three houses see Samsung overtaking SK hynix in 2027; Omdia Nvidia HBM demand share 43% | [[Theses/NVDA - Nvidia]] reads broader HBM supply as Rubin pricing leverage; [[Theses/MRVL - Marvell Technology]] gets an indirect non-Nvidia HBM read-through; offsets: 2027 HBM prices +50–90%, early 8-Hi HBM4E mass production ([[Research/2026-12-28 - 000660 - SK hynix HBM4E 8-Hi mass production starts early - news]]) | **Share vs price / volume.** Supplier share rotation with rising contract prices is compatible; NVDA and MU off-book; MRVL not named |
| 149 | **Mizuho custom ASIC units pass GPUs in 2027 vs NVDA / MRVL (NEW)** | [[Theses/MRVL - Marvell Technology]] Bull: "custom-silicon category outruns seat churn"; Mizuho sees ASICs at 54% of 2027 AI accelerator units but does not name Marvell ([[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]) | [[Theses/NVDA - Nvidia]] logs GPU unit share below half in 2027; units are not revenue | **Category growth vs vendor mix; MRVL omission is internal.** No opposite industry requirement; NVDA off-book |
| 150 | **Man Group capex-expectations peak and TrendForce AI-server growth cut vs AI-infrastructure holdings (NEW)** | [[Research/2026-12-25 - 000660 NBIS NVDA - Man Group Sees Hyperscaler Capex Expectations Peaking in 2027 - deep-dive]]: expectations "biased to the downside" in 2027; [[Research/2026-12-28 - Insight Surface Scan]]: TrendForce 2027 AI server growth cut to 28–29% (News Brief only) | 000660, NBIS, ANT, MRVL all share the AI-capex factor | **Same direction.** A shared demand factor hits the book together; no thesis needs capex to fall |
| 151 | **S.6088 no-veto, China-fab freeze and remote-access rulemaking vs 000660 / NBIS (NEW; extends 144)** | 000660 Catalysts (28 Dec): maintenance-only licensing leaves Wuxi/Dalian frozen at current technology | NBIS Risks (27 Dec): remote-access licensing waits on BIS rules and an unset compute threshold ([[Research/2026-12-27 - NBIS NVDA 000660 - Steptoe Maps S.6088 Licensing Remote Access and BIS Rulemaking Gaps - deep-dive]]) | **Shared policy risk / same direction.** Both log it as a risk; timing differs |
| 152 | **Cloudflare Radar agents at 1% of verified bot requests vs NET agentic insight and ANT agent usage (NEW)** | [[Theses/NET - Cloudflare]] qualified its agentic-traffic insight: real-time AI agents were 1% of verified bot requests in November ([[Research/2026-12-27 - NET ANT SPCX - Cloudflare Radar 2026 Shows Bots at 60 Percent of HTML Requests and Claude Leading Agents - news]]) | ANT logs Claude averaged 50% of that agent slice in Q4; requests are not spend | **NET-internal qualification + segment.** No opposite bet; usage share is not revenue |
| 153 | **Seven-year memory LTAs vs spot/contract softening (NEW; 000660 internal, MU off-book)** | [[Research/2026-12-24 - 000660 MU - Samsung and SK Hynix Extend Memory Supply Deals to Seven Years - news]]: LTAs extended to seven years at Big Tech request | DDR5 2Gx8 spot −16% in December ([[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]]); TrendForce improving 2027 DRAM supply | **Single-thesis internal tension, not cross-thesis.** Longer contracts and weaker marginal buying can both hold, as 000660 Insight #1 says |

### Strongest internals

Bull case (or live position) against its own Bear / Risks / OQs / Summary. Not cross-thesis findings.

| Ticker | Bull / Position needs | Contradicted by | Severity | vs 12-21 |
|---|---|---|---|---|
| **BTC-CRYPTO** (Full short) | **Summary** (9 Dec) underwrites a Full short on cryptographic weaknesses undermining holder confidence | Key Non-consensus Insights still argue the long (2.7:1 ETF absorption; Insight #3 quantum "feature rather than a bug"; Insight #4 sovereign bid). Bull Case still lists "Fed cuts 100bps", falsified by the 9 Dec hike. Still no `## Conviction Triggers` or cover rule. Risks table still gives Strategy's cost basis as $46.4K, against $75,340 in the 21 Dec filing per [[Research/2026-12-24 - Insight Surface Scan]]. [[Research/2026-12-15 - BTC-CRYPTO - Stress Test]] confirmed severity 4 | **High** | **Unchanged.** No substantive edit since 21 Dec; the stale Strategy basis was already on file before 21 Dec but not listed in that audit |
| **000660** (Full, conviction low) | 2027–28 server-DRAM and HBM pricing and leadership | Held Full at `conviction: low`. New negatives: Counterpoint 2027 shipment share Samsung 40% vs 37%; TrendForce 2027 revenue share 45% → 32%; Omdia Nvidia HBM demand share 43%; DDR5 spot −16%; $10B outside fund (~14% of ₩98.7T Q3 net cash); China fabs best case frozen at current technology. Offsets: early 8-Hi HBM4E mass production on 27 Dec, seven-year LTAs, 2027 HBM prices +50–90%. LOW leg is allocation-based and not met | **High** | **Sharpened, two-sided; not materially worse.** Forecasts, not prints; product offset is new |
| **NBIS** (Full) | Funding cleaner than CRWV; contracted pricing holds | Short-tenor prices fell (December spot −7.4%; one-year B200 $5.5 → $4.17) against the ~2.25× short-long spread; used-supply channels (Southeast Asia, US export-stranded servers); SB Energy IPO pause tests vendor backstops; Nov HIGH triggers lapsed; 1 Jan Vineland generator stop | **High** | **Sharpened, still High.** Price evidence is new; triggers unchanged |
| **ANT** (draft, Full) | Barbell pays twice; compute share falls; growth holds | Still `status: draft` at Full. Barclays ~14% Q4 q/q estimate (~$19.3B vs ~$21.5B consensus) just under the 15% LOW leg, but it is a 2026 estimate with no compute ratio. Q3 compute 58% of revenue. GPT-Ada capability signal against Insight #3. Lock-up wall with no supply trigger | **Medium-High** | **Sharpened, unchanged severity** |
| **MRVL** (Medium) | Custom-silicon category outruns seat churn; Lumentum deal | Mizuho ASIC roadmap omits Marvell (mild negative by omission); 9 Feb 2027 votes with FTC review open; $3.2B break fee | **Medium** | **Unchanged; mild new negative** |
| **NET** (Medium) | Agentic toll layer; capital-light edge | Still no `## Conviction Triggers`; $8.6B deal ~92% dedicated single-customer hardware; agents 1% of verified bot requests | **Medium** | **Sharpened, unchanged severity** |
| **PANW** (Medium) | Platform consolidation | Still no `## Conviction Triggers`; Terra Security third deal since 18 Nov, price undisclosed | **Low–Medium** | **Unchanged** |
| **SNDK / 285A / SPCX / NVDA / FORM** (off-book) | Carried | TrendForce mild 2027 NAND oversupply hits SNDK/285A; SPCX customer concentration (Anthropic 34.5% of Q3 revenue); FORM Insight #2 contradicted in direction by SK hynix qualifying Korean probe-card makers (FORM `monitoring`) | Carried | — |

### Quiet / no-clash clusters

| Cluster | Names | Read |
|---|---|---|
| Lab ↔ landlords & edge | ANT, NBIS, NET; SPCX, CRWV (off-book) | Flexible-GPU tenor and price (rows 127, 128, 146) and NET's unnamed counterparty (rows 139, 147); no irreconcilable bet |
| Cryptanalytic / security | BTC short, ANT, NET, PANW | Same-direction factor (row 131); no new BTC evidence |
| Memory & WFE | 000660 (held); SNDK, 285A, LRCX, MU (off-book) | Share rotation with rising HBM prices (row 148); NAND softening same direction |
| Custom silicon + optics | MRVL (held); LITE, AVGO (off-book) | Mizuho ASIC mix (row 149) and Barclays backstop read are category or vendor-credit items, not clashes |
| Export policy | 000660, NBIS (held); NVDA (off-book) | Shared policy risk (rows 144, 151) |

## Contradiction Check

- **Data conflicts noted (not contradictions):**
  - **Live Portfolio marks:** still 8 Dec 09:06 (20 days stale).
  - **BTC Strategy cost basis:** Risks table $46.4K vs $75,340 in the 21 Dec filing, per [[Research/2026-12-24 - Insight Surface Scan]].
  - **ANT lock-up schedule:** carried unreconciled (~1.31B vs ~1.6B vs ~1.77B); [[Research/2026-12-28 - Insight Surface Scan]] carries the 24 Dec reconciliation (fixed dates about 1.63B).
  - **000660 HBM share:** shipment share (Counterpoint 40/37) vs revenue share (TrendForce 45% → 32%); bases differ.
  - **NBIS GPU prices:** one-year B200 offtake $4.17 has no unit, provider or date, so it is not comparable with Jefferies spot rates; a headline-only H100 rental rise of 22% points the other way.
  - **ANT Google Cloud figure:** an unsourced $200B Google Cloud figure is noted in the ANT 28 Dec log.
- **Portfolio read:** The 7-position book remains cross-thesis coherent (`confirmed_cross_thesis_count: 0` across 153 candidates). The live variables are flexible-GPU tenor and price (ANT vs SPCX/NBIS) and 2027 HBM share vs price, and both reconcile on tenor, contract wrapper or share-vs-price. The real vulnerability is internal: a long-framed BTC file on a Full short with no cover rule, a Full 000660 at low conviction facing 2027 share-crossover forecasts, NBIS short-tenor price weakness, and a draft ANT file with a growth estimate near its LOW leg and no supply trigger.
- **Action:** persist this note only. No conviction or status change; no thesis edits; no `_followups.md` append.
