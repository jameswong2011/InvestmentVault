---
publish: false
type: metrics-sync-manifest
batch: deepen-metrics-sync-batch-2026-12-02-215119
status: completed
confirmed: all (user, 2026-12-03)
date: 2026-12-02
source_numbers_batch: numbers-batch-2026-12-02-214057
---

# Metric-Sync Review — deepen-metrics-sync-batch-2026-12-02-215119

Proposed re-derived prose edits after `/numbers --all-active` (2026-12-02). Detection + drafts by read-only per-thesis agents; anchors validated (228/228 unique, in-scope, outside callouts). Nothing below is applied until confirmed.

## 000660 (1 clusters, 3 locations)

**Cluster 1: Market Cap** · stated ~$827B (₩1,167.7T) in Summary and Insight 5; Key Metrics Notes dated 2026-04-23 → current ~₩910.4T (Tier 1, refreshed 2026-12-02) · Δ +25.3% vs table old value; about -22% vs the ₩1,167.7T stated in prose · material, internally inconsistent

- §Summary
    - Old: has since retraced to ~$827B (₩1,167.7T): the stock is down 45% from its June ATH (₩2,987,000 → ₩1,645,000 at the 2026-08-14 close)
    - New: has since retraced to ~₩910.4T (from ₩1,167.7T, ~$827B, at the 2026-08-14 close): the stock was down 45% from its June ATH at that close (₩2,987,000 → ₩1,645,000), and the market cap has fallen a further ~22% since
- §Key Non-consensus Insights
    - Old: inside a ~$827B consolidated market cap (vs $587.6B in April, ~$1.03T at the July peak)
    - New: inside a ~₩910.4T consolidated market cap (vs ~$827B in mid-August, $587.6B in April, ~$1.03T at the July peak)
- §Key Metrics (Notes cell, Market Cap row)
    - Old: 2026-04-23, KRX close
    - New: 2026-12-02 refresh, KRX close

**Data anomalies (not resolved by this sync):**
- Market Cap ₩910.4T vs Enterprise Value ~$778B (Notes: net cash ~$96B): at the thesis's own implied FX (~1,340-1,410 KRW/USD) ₩910.4T is ~$645-680B, so EV would be ~$550-585B, not $778B. EV, EV/Revenue 5.8x, EV/EBITDA 6.9x rows are skipped custom rows and look Q1-vintage; they do not reconcile with the refreshed cap.
- Summary states trailing P/E ~7.2x while Key Metrics P/E (TTM) cell reads ~7.8x 'Post-Q1 2026'; P/E was a fetch_gap so neither was updated; the two already disagree. At a lower cap the trailing P/E is likely lower still.
- Summary says sell-side target ~KRW 3.16M is '~92% above the current price' (anchored to the Aug 14 price of ₩1,645,000); at ₩910.4T cap (~22% lower) the gap is wider, but no refreshed per-share price exists to source a new figure, so it was left unedited.
- Key Metrics FCF Yield (~13.5%) Value cell vs Notes 'On $35B 2025 FCF': at ₩910.4T cap (~$645-680B) $35B FCF implies ~5%, not 13.5%; the 13.5% is not reconcilable with its own Notes parenthetical (possibly uses TTM FCF or a different denominator). No FCF-yield claims exist in in-scope prose, so no cluster.

*Agent note:* One surviving cluster (Market Cap, 3 locations). FCF Yield (-3.4pp, material) has no current-state prose mentions in scope, so no cluster. Not-in-scope or excluded items: Summary '~$1.03T by mid-July (from $587.6B in April)' and 'at the July peak' are dated historical facts; Summary P/E ~7.2x is fetch_gap so not updated; custom_skipped rows (EV, EV/EBITDA ~6.9x in Insight 5, etc.) were not refreshed so were not touched. Summary 'stock is down 45%' rewrite keeps Aug-14 anchoring explicit because no refreshed per-share price exists. The new Notes text '2026-12-02 refresh, KRX close' assumes the FMP quote is the 2 December KRX close; caller may prefer simply '2026-12-02'."

## 2802 (3 clusters, 7 locations)

**Cluster 1: Trailing/Forward P/E** · stated ~40x consolidated P/E → current ~26.9x trailing / ~29.7x forward (Tier 1) · Δ -33% trailing, -26% forward · material

- §Summary
    - Old: that the market values on a 40× P/E food multiple rather than a semi-monopoly multiple
    - New: that the market values on a ~27× trailing (~30× forward) P/E, a modest premium to the 20-25× Japanese food peer band and well short of a semi-monopoly multiple
- §Key Non-consensus Insights
    - Old: (~40× consolidated P/E vs ~22× peer Japanese food on the food piece + ~25-30× pure-play semi-materials on the ABF piece) is structurally too high but mechanically requires
    - New: (~27× trailing / ~30× forward consolidated P/E vs ~22× peer Japanese food on the food piece + ~25-30× pure-play semi-materials on the ABF piece) has narrowed to a modest premium over that blend but still mechanically requires

**Cluster 2: Stock Price** · stated ¥5,269 (15 May 2026) → current ~¥4,385 (Tier 1 / live) · Δ -16.8% · material

- §Summary
    - Old: the rally to ¥5,269 (vs ¥4,288-4,939 sell-side avg, Morningstar fair value ¥8,178) has already absorbed the easy SOTP arbitrage, so this is
    - New: the pullback to ~¥4,385 from ¥5,269 in May leaves the stock inside the ¥4,288-4,939 sell-side range (Morningstar fair value ¥8,178) and has partly reopened the SOTP arbitrage the rally had absorbed, so this is
- §Key Metrics (Notes cell, Market Cap row)
    - Old: May 15, 2026; stock ¥5,269; ~957M shares outstanding
    - New: 2 Dec 2026; stock ~¥4,385; ~957M shares outstanding
- §Key Metrics (Notes cell, Forward P/E row)
    - Old: EPS guided ~¥140; stock ¥5,269
    - New: EPS guided ~¥140; stock ~¥4,385
- §Key Metrics (Notes cell, Sell-side consensus row)
    - Old: Stock trades above most consensus PTs; Morningstar fair value ¥8,178
    - New: Stock at ~¥4,385 sits inside the consensus PT range; Morningstar fair value ¥8,178

**Cluster 3: Market Cap** · stated ¥5.04T → current ~¥4.17T (Tier 1) · Δ -17.3% · material

- §Key Metrics (Notes cell, SOTP row)
    - Old: Consolidated MC ¥5.04T less ¥3-3.5T implied for food + amino + pharma at peer multiples = ¥1.5-2T residual for Electronic Materials franchise
    - New: Consolidated MC ¥4.17T less ~¥2.6T implied for food + amino + healthcare at peer multiples (SOTP table below) = ~¥1.6T residual for Electronic Materials franchise

**Data anomalies (not resolved by this sync):**
- EV/Revenue Value ~3.2x (left unchanged, fetch_gap) does not reconcile with its Notes cell once MC is ¥4.17T: (4.17T + ~150B net debt) / ¥1,584B = ~2.7x. Notes cell still cites ¥5.04T MC; deliberately NOT edited to avoid contradicting the Value cell. Needs an EV/Revenue refresh.
- Forward P/E ~29.7x vs Notes 'EPS guided ~¥140': at ~¥4,385 the ¥140 guide implies ~31x, so 29.7x implies consensus EPS ~¥148. Prior ~27.7x was also irreconcilable with ¥5,269/¥140 (~37.6x).
- Dividend yield Value ~1.1% vs Notes ¥80/share: at ~¥4,385 that is ~1.8%. Value cell looks stale.
- Sell-side row Notes and SOTP row Value (¥1.5-2.5T) vs Notes (previously ¥1.5-2T) were already inconsistent before the edit; the SOTP residual in the proposed rewrite (~¥1.6T) sits inside the Value range.
- Out-of-scope stale figures remain: Key Metrics subsection 'Valuation Decomposition' prose and table (¥5.04T MC, 38× P/E, ¥5,269) and the Management and culture section (~48×); not edited under MS-D1/scope, consider /deepen on that subsection.

*Agent note:* 3 clusters, 7 locations across Summary, Key Non-consensus Insights and Key Metrics Notes cells; no stale claims found in Outstanding Questions, Business Model, Industry Context or Risks. Key Metrics callout (inside a [!question] block) containing '38× P/E' skipped per callout rule. Replacement dates use 2 Dec 2026 (refresh date).

## 6981 (5 clusters, 7 locations)

**Cluster 1: Market Cap (incl. price-per-share and USD framing)** · stated ¥14.99T (~$97B), ¥8,235/share → current ¥10.31T (~¥5,665/share) · Δ -31.2% · material, internally inconsistent

- §Summary
    - Old: At ¥14.99T market cap (~$97B) and ~64x trailing FY2026 earnings, the market has already re-rated Murata well past the smartphone-cycle name it was priced as at thesis inception (¥4.66T, ~20x); the July ¥17.95T/~77x print de-rated on price (¥9,860→¥8,235), not earnings (FY26 NI still ¥234B), so the AI-server/EV durability case remains a premium already capitalised rather than a catalyst to wait for. The live question is whether mid-60s trailing is still too much to pay for a durability that must compound for years to justify the multiple.
    - New: At ¥10.31T market cap and ~35.8x trailing earnings (~44x on FY2026 net income of ¥234B), the market has still re-rated Murata well past the smartphone-cycle name it was priced as at thesis inception (¥4.66T, ~20x), though the multiple has more than halved from the July ¥17.95T/~77x print (¥9,860→~¥5,665) on price rather than earnings (FY26 NI unchanged at ¥234B), so the AI-server/EV durability case is now a partly digested premium rather than a fully capitalised one. The live question is whether mid-30s trailing is still too much to pay for a durability that must compound for years to justify the multiple.
- §Risks (Position risk: Japanese equity drawdowns)
    - Old: Murata's ~$97B market cap and large foreign-investor base still amplify drawdowns even when fundamentals are intact, though at ~$97B (re-rated from ~$30B; off the July ~$116B print) the deeper index and passive-flow support still cushions versus the smaller-cap name the thesis first modeled.
    - New: Murata's ¥10.31T market cap and large foreign-investor base still amplify drawdowns even when fundamentals are intact (the cap is down ~43% from the July ¥17.95T print with FY26 NI unchanged), though at ¥10.31T (re-rated from ¥4.66T at inception) the deeper index and passive-flow support still cushions versus the smaller-cap name the thesis first modeled.
- §Key Metrics (Market Cap Notes cell)
    - Old: TSE: 6981; ~1.82B shares × ¥8,235
    - New: TSE: 6981; ~1.82B shares × ~¥5,665

**Cluster 2: P/E (trailing)** · stated ~64x (Notes: 77x→64x) → current ~35.8x (TTM; ~44x on ¥234B FY26 NI) · Δ -44% vs 64x; -33.7% vs table prior ~54.0x · material, internally inconsistent

- §Key Metrics (P/E Notes cell)
    - Old: On ¥234B FY26 net income; still a steep premium to TDK (~18x), Taiyo Yuden (~16x); 77x→64x is price/cap compression rather than an earnings reset; the AI-MLCC re-rating remains in the price
    - New: TTM basis (~44x on ¥234B FY26 net income); still roughly twice TDK (~18x) and Taiyo Yuden (~16x); 77x→~36x is price/cap compression rather than an earnings reset; part of the AI-MLCC re-rating remains in the price

**Cluster 3: EV/Revenue** · stated EV ~¥14.49T (7.2x) → current 4.8x (EV ~¥8.8T = 4.8 x ¥1.83T) · Δ -32.8% · material, internally inconsistent

- §Key Metrics (EV/Revenue Notes cell)
    - Old: EV ~¥14.49T; FY2026 revenue ¥1.83T
    - New: EV ~¥8.8T; FY2026 revenue ¥1.83T

**Cluster 4: Gross Margin (TTM)** · stated 43.4% (+110bps since July) → current 44.2% · Δ +0.8pp · internally inconsistent

- §Industry Context (Pricing power trajectory)
    - Old: Murata TTM GM at 43.4% (FY2026 42.3%) vs ~28% three years prior: the mix shift is still compounding in the P&L (+110bps since the July print)
    - New: Murata TTM GM at 44.2% (FY2026 42.3%) vs ~28% three years prior: the mix shift is still compounding in the P&L (+190bps since the July print)

**Cluster 5: Operating Margin (TTM)** · stated 18.6% → current 19.8% · Δ +1.2pp · internally inconsistent

- §Business Model & Product Description
    - Old: TTM operating margin 18.6%
    - New: TTM operating margin 19.8%

**Data anomalies (not resolved by this sync):**
- P/E ~35.8x (km/ratios TTM) does not reconcile with ¥10.31T cap over the ¥234B FY26 net income cited in its own Notes cell (implies ~44x); implied TTM NI is ~¥288B. The 35.8x is a TTM-basis figure, so the new_text states both bases explicitly.
- EV/Revenue 4.8x x ¥1.83T gives EV ~¥8.8T, which is below the ¥10.31T market cap despite the ¥800B Net Cash row (expect EV ~¥9.5T). The EV figure is derived from the multiple, not fetched; worth a check on the km/ratios EV field.
- The ¥10.31T market cap implies ~¥5,665/share on ~1.82B shares, consistent with the summary_stale 'live' figure; the Value cell is fine and only the Notes price (¥8,235) was stale.
- The Net margin 13.9% in Business Model is not in the refreshed table and could not be re-sourced; left unchanged. The USD market cap (~$97B) was replaced with yen-only framing because no refreshed USD figure exists in the table.

*Agent note:* Read-only detection complete; no files modified. 5 clusters and 8 locations, within the 12 cap. Outstanding Questions and Key Non-consensus Insights contain no stale own-ticker metric claims. The Gross Margin and Operating Margin clusters are small deltas, kept because their own locations are inconsistent with the refreshed table values. The Summary edit is listed once, under the Market Cap cluster, and also covers the P/E clause.

## AIXA (2 clusters, 7 locations)

**Cluster 1: Market Cap / Stock Price** · stated ~€41 / ~€4.7B market cap (+138% YTD) → current ~€28.54 / ~€3.2B · Δ -32% (market cap) · material, internally inconsistent

- §Summary
    - Old: Despite a +138% YTD rally to €41 (~€4.7B) and Q1 2026's -38% EBIT operating deleverage (revenue €59.4M), NTM P/E is ~55x on trough FY2026E €0.74 EPS: the mix-shift is in the NTM multiple. On FY2027E €1.34 consensus the stock is still ~31x, inside the SiC-equipment 30-40x band, vs LITE/COHR at 48-60x: the gap is now a 2027-earnings claim, not an NTM one.
    - New: After a rally to €41 that has since retraced to ~€28.54 (~€3.2B), and with Q1 2026's -38% EBIT operating deleverage (revenue €59.4M) still in the base, NTM P/E is ~40x on trough FY2026E €0.71 EPS: the mix-shift is still in the NTM multiple. On FY2027E €1.34 consensus the stock is ~21x, below the SiC-equipment 30-40x band and well under LITE/COHR at 48-60x: the gap is a 2027-earnings claim, and the retracement has turned it from an in-band valuation into a discount to the SiC-equipment band.
- §Key Metrics (Notes cell, Market Cap row)
    - Old: XETRA: AIXA, ~€41/share, ~+140% YTD 2026
    - New: XETRA: AIXA, ~€28.54/share, retraced from the ~€41 level carried through 2026
- §Key Metrics (Notes cell, EV/Revenue FY2026E row)
    - Old: EV ~€4.2B (€4.7B mcap − €0.47B net financial assets)
    - New: EV ~€2.7B (€3.2B mcap − €0.47B net financial assets)
- §Key Metrics (Notes cell, FCF Yield FY2025 row)
    - Old: the 5-7% FY2027 expansion is largely here on the €4.7B cap
    - New: the 5-7% FY2027 expansion is already here on the €3.2B cap

**Cluster 2: Forward P/E** · stated ~55x NTM on €0.74 FY26E EPS; ~31x on FY2027E → current ~40.4x on FY26E EPS €0.707; ~21x on FY2027E €1.34 (28.54/1.34) · Δ -27% vs stated ~55x prose (table Value moved ~37.0x to ~40.4x, +9.1%) · material, internally inconsistent

- §Key Non-consensus Insights (AIXA implicitly long LITE/COHR/NVDA)
    - Old: trades at ~31x FY2027E consensus EPS (~55x NTM on trough FY2026E €0.74), still the SiC/GaN equipment-cycle band on 2027 earnings, not the NTM print.
    - New: trades at ~21x FY2027E consensus EPS (~40x NTM on trough FY2026E €0.71), below the SiC/GaN equipment-cycle band on 2027 earnings, with the NTM print the only place the premium shows.
- §Key Non-consensus Insights (AIXA implicitly long LITE/COHR/NVDA)
    - Old: would imply 30-60% upside before any fundamental beat
    - New: would imply roughly 90-160% upside before any fundamental beat
- §Key Metrics (Notes cell, Forward P/E row)
    - Old: Trough-year NTM on €0.74 FY26E EPS; FY2027E ~31x still in SiC-equipment (~25-30x) band vs photonics (~40-55x)
    - New: Trough-year NTM on €0.707 FY26E EPS; FY2027E ~21x on €1.34 consensus, below the SiC-equipment (~25-30x) band and well under photonics (~40-55x)

**Data anomalies (not resolved by this sync):**
- Custom-skipped rows not refreshed: EV/Revenue FY2026E Value still ~7.5x (implies EV ~€4.2B on old €4.7B cap); on €3.2B cap EV ~€2.7B gives ~4.8x on €560M. Proposed Notes edit (EV ~€2.7B) will contradict the untouched Value cell until /numbers custom rows are refreshed. EV/Revenue FY2027E ~5.3x (-> ~3.4x on €788M) and FCF Yield FY2025 ~3.5% are also stale on the same basis.
- FY2027E ~21x uses the thesis's own €1.34 consensus EPS (not in the refreshed table); FY26E EPS €0.707 vs prose €0.74 comes from the refresh payload. Verify €1.34 is still current consensus.
- '+138% YTD' / '~+140% YTD' appears in Outstanding Questions (Kerrisdale question), Risks (crowded long) and Key Metrics; stock now ~€28.54 so YTD return is far lower, but YTD is not a tracked metric type and no sourced replacement figure exists, so those locations were left unedited (Risks and Outstanding Questions prose 'priced into the +138% YTD rally' needs a manual look). Management and culture section (out of MS-1 scope) also carries 'NTM ~55x trough FY26'.
- Market Cap Value ~€3.2B is internally consistent with €28.54 x ~113M shares (Kerrisdale 112.8M); no irreconcilability found.

*Agent note:* Out of scope or no tracked metric, deliberately skipped: Management and culture section (not in MS-1 scope), dated comps rows 'AIXA at ~€21 (Apr 2026)' and 'AIXA at €13.88 (Nov-2025)', Reference comparables for other tickers, Risks/Outstanding Questions '+138% YTD' phrases. Total 7 locations across 2 clusters, under the 12 cap.

## 6857 (1 clusters, 8 locations)

**Cluster 1: Stock Price / Market Cap / Forward P/E basis (¥36,870, ¥26.7T, 45.5x FY2026e, 58x LTM, EPS ¥810)** · stated ¥36,870 / 45.5x FY2026e (EPS ¥810) / 58x LTM → current ~¥27,860 / ~¥20.1T / ~26.6x FY2026e (FMP EPS ¥1,046) / 35.2x TTM (from refresh result summary_stale.live; Market Cap Value cell ¥20.11T) · Δ price -24.4%; fwd P/E 45.5x to 26.6x (-41.5%); market cap Value cell +17.3% vs prior refresh · material, internally inconsistent

- §Summary
    - Old: at ¥36,870 (¥26.7T, 45.5x FY2026e / 58x LTM) FY25 EPS ¥515 already cleared the May ¥420-480 book and the SEMICAP-premium multiple did not compress, so residual risk is de-rating, not a missed print
    - New: at ~¥27,860 (~¥20.1T, ~26.6x FY2026e on FMP consensus EPS ¥1,046 / 35.2x TTM) FY25 EPS ¥515 already cleared the May ¥420-480 book and the multiple has since de-rated into the 22-28x SEMICAP peer range, so residual risk is a further cyclical de-rating on post-2027 AI-spend doubts rather than a missed print or a premium still to unwind
- §Key Non-consensus Insights
    - Old: Advantest at 30x is reasonable, at 45.5x FY2026e the re-rating is fully in the price.
    - New: Advantest at 30x is reasonable, and at ~26.6x FY2026e (~¥27,860) the stock sits below that range, so the re-rating is no longer fully in the price.
- §Key Non-consensus Insights
    - Old: but the multiple already prices the full transition: spot is the old 40-50x "fully priced" bucket, not the 30x destination. The earnings line and the multiple line meet between FY2027 and FY2028; either revenue exceeds CMD targets or the multiple compresses.
    - New: and at ~26.6x the multiple prices less than the full transition: spot sits below the 30x destination rather than in the old 40-50x 'fully priced' bucket, so the re-rating now leans on the earnings line more than on the multiple line. The two meet between FY2027 and FY2028; either revenue exceeds CMD targets and the multiple closes on 30x, or the services mix stalls and the multiple stays below the comp band.
- §Outstanding Questions
    - Old: Are V93000 EXA Scale multiples sustainable at 45.5x forward P/E given the SEMICAP comp group trades 28-35x?
    - New: Does ~26.6x forward P/E leave V93000 EXA Scale any premium to the SEMICAP comp group, which trades 22-28x on the peers named below?
- §Outstanding Questions
    - Old: Advantest trades at 45.5x FY2026e (FMP EPS ¥810, 18 analysts) / 58x LTM: the May ¥420-480 EPS book is obsolete after FY25 printed ¥515. ASML at 28x, AMAT at 22x, LRCX at 24x, KLAC at 28x. The premium now sits on a raised earnings base, so compression is a multiple event, not a missed May-consensus print. If any one of services mix, HBM step-function, or custom-ASIC TAM underperforms, the multiple compresses ~25-30%. The position is asymmetric: the operating thesis can be right and the stock can still underperform.
    - New: Advantest trades at ~26.6x FY2026e (FMP EPS ¥1,046, ~¥27,860) / 35.2x TTM: the May ¥420-480 EPS book is obsolete after FY25 printed ¥515. ASML at 28x, AMAT at 22x, LRCX at 24x, KLAC at 28x. The stock now sits inside that peer range on a raised earnings base, so any further compression is a multiple event, not a missed May-consensus print. If any one of services mix, HBM step-function, or custom-ASIC TAM underperforms, a further ~25-30% compression would put the stock at ~19-20x, below every peer named, so the multiple-driven downside is narrower than at ¥36,870. The operating thesis can still be right while the stock underperforms.
- §Key Metrics (Notes cell, Market Cap row)
    - Old: At ¥36,870/share, 724M shares outstanding
    - New: At ~¥27,860/share, 724M shares outstanding
- §Key Metrics (Notes cell, Forward P/E row)
    - Old: FMP FY2026e EPS ¥810 (18 analysts); LTM P/E 58.2x
    - New: FMP FY2026e EPS ¥1,046 at ~¥27,860 (~26.6x); TTM P/E 35.2x
- §Risks (#5)
    - Old: The 45.5x / ¥36,870 basis still quoted in Summary, Key Metrics and Outstanding Questions is stale; rebase via `/numbers 6857`.
    - New: The stock has since retraced to ~¥27,860 (~26.6x FY2026e, ~27x market cap over guided FY26 net income on the same basis), ~17% above the 25 Nov close and still inside the 22-28x peer range, so the de-rating is partly retraced rather than extended.

**Data anomalies (not resolved by this sync):**
- Key Metrics Enterprise Value Value cell (¥26.4T, ~$170B) is irreconcilable with refreshed Market Cap ¥20.11T and Net Cash ¥305B (implied EV ~¥19.8T); EV/Revenue 16.3x, EV/EBITDA 34x, FCF Yield 1.5% Value cells are on the old basis.
- Key Metrics Forward P/E (FY2026e) Value cell still 45.5x (EPS ¥810) vs refreshed ~26.6x (EPS ¥1,046): custom FY-basis row skipped by /numbers, so the Value cell contradicts the Notes after sync. Value column is /numbers-owned, so not edited here.
- Market cap ¥20.11T / 724M shares = ~¥27,776, within ~0.3% of ¥27,860 live price, so the share-count reconciles; the ¥17.14T to ¥20.11T (+17.3%) move is consistent with the ¥23,745 (25 Nov) to ¥27,860 retrace and looks like a genuine move, not bad data (BM-4 suggests one web verification).
- Thesis Bull/Bear/Conviction Trigger price anchors (~¥6,400 basis, ¥10,000 CLOSE) are irreconcilable with market data; a CLOSE trigger literally crossed warrants /status or a full /deepen, not metric-sync.
- Mental Models (not edited) already states services ~10% of sales vs the ~22% baseline in Summary/Insight #3, outside the metric-sync cluster scope.

*Agent note:* 9 locations in 1 cluster across Summary, Key Non-consensus Insights (2), Outstanding Questions (2), Key Metrics Notes (2), Risks #5. The Key Metrics Forward P/E Value cell (45.5x) is deliberately not edited (Value column is /numbers-owned) and will contradict the updated Notes cell. Live figures (~¥27,860, 26.6x, EPS ¥1,046, TTM 35.2x) come from the refresh result summary_stale, not the table. ~27x market cap over guided net income is derived as ¥20.11T / ¥741.5B from the vault's own figures. Not in scope and unchanged: Management and culture section, Mental Models, Log.

## 285A (4 clusters, 7 locations)

**Cluster 1: Stock Price** · stated ¥53,740 (2026-08-14 close, pre-split basis); Key Metrics Notes 'Up ~2,371% from Dec 2024 IPO' → current ¥9,644 · Δ Summary price basis -46% on split-adjusted terms (¥53,740/3 = ¥17,913 to ¥9,644) · material, internally inconsistent

- §Summary
    - Old: ¥53,740 (2026-08-14 close), ~¥29.4T (~$185B) market cap, up ~3,594% from the ¥1,455 December 2024 IPO but −52% from the June 22 all-time high of ¥112,700, where Kioxia briefly ranked as Japan's most valuable listed company.
    - New: ¥9,644 (2 December 2026, after the 1 October 3-for-1 split), ~¥15.41T market cap, up ~1,888% from the split-adjusted ¥485 (¥1,455 pre-split) December 2024 IPO price but −74% from the split-adjusted June 22 all-time high of ¥37,567 (¥112,700 pre-split), where Kioxia briefly ranked as Japan's most valuable listed company.
- §Key Metrics (Notes cell)
    - Old: Up ~2,371% from Dec 2024 IPO at ¥1,455
    - New: Up ~1,888% from the split-adjusted Dec 2024 IPO price of ¥485 (¥1,455 pre-split)

**Cluster 2: Market Cap** · stated ~¥29.4T (~$185B); Key Metrics Notes 'As of April 10, 2026' → current ¥15.41T · Δ -47.6% vs Summary figure (+39.9% vs prior table value ¥11.02T) · material, internally inconsistent

- §Outstanding Questions
    - Old: a ~¥4T block at the current ~¥29.4T market cap
    - New: a ~¥2.2T block at the current ~¥15.41T market cap
- §Key Metrics (Notes cell)
    - Old: As of April 10, 2026
    - New: As of 2 December 2026

**Cluster 3: Forward P/E** · stated ~6–7x forward (Summary); table Notes 'Massive earnings inflection expected' → current ~2.8x · Δ Summary ~6.5x to ~2.8x (-57%); Notes qualifier stale · material, internally inconsistent

- §Summary
    - Old: whether a ~6–7x forward multiple on guidance-basis earnings survives the cycle's normalization math
    - New: whether a ~2.8x forward multiple on guidance-basis earnings, which prices the H1 FY2026 run-rate as close to permanent, survives the cycle's normalization math
- §Key Metrics (Notes cell)
    - Old: Massive earnings inflection expected
    - New: Earnings inflection already in the base; ~2.8x prices the guided run-rate as near-permanent

**Cluster 4: Trailing P/E** · stated ~21.5x (prior table); Notes 'Reflects LBO-era earnings base' → current ~5.8x · Δ -73% · material

- §Key Metrics (Notes cell)
    - Old: Reflects LBO-era earnings base
    - New: Trailing earnings now include the record FY2026 quarters, so the multiple no longer reflects the LBO-era base; cheapness is peak-cycle earnings, not a low base

**Data anomalies (not resolved by this sync):**
- Summary price/market cap (¥53,740 pre-split, ¥29.4T) vs refreshed ¥9,644/¥15.41T: ¥15.41T/¥9,644 implies ~1.6B shares, consistent with a 3-for-1 post-split count (~539M x 3), so the refreshed value is on split-adjusted basis; the implied ~-46% move from ¥17,913 (split-adjusted Aug close) in under four months is large; verify by one web search per BM-4 before trusting it.
- Key Metrics Stock Price Notes '+2,371% from ¥1,455' does not reconcile with ¥9,644 (¥9,644/¥1,455 = +563% unadjusted; +1,888% on split-adjusted ¥485 IPO price). The split-adjusted ¥485 and ¥37,567 figures are derived from the thesis's own 3-for-1 split (1 Oct) rather than quoted from the table.
- Forward P/E 2.8x and trailing 5.8x vs Bull Case ~6–7x forward and Bear Case ~21x trailing disagree by >2x; implies forward EPS about ¥5.5T annualised, in line with Q2 guided ¥1.28T net income per quarter, so plausible but sits outside the thesis's own scenarios.
- Summary clause 'the stock halved on SanDisk's weak outlook' and Management-and-culture section (out of scope) still carry the −52% / ¥112,700 / 6–7x framing; Management and culture section is not a scoped section, so not touched.

*Agent note:* Detection only, no files modified. 4 clusters, 7 locations (Summary 3, Outstanding Questions 1, Key Metrics Notes 4 cells; all verified unique via grep). The Summary new_text uses split-adjusted derived figures (¥485, ¥37,567, -74%) and drops the USD parenthetical, since no USD conversion is sourceable from the refreshed table. Not edited (historical or dated event, per MS-3): '−52% drawdown' references in Key Insights #5 and Risks #2. Management and culture section (not in MS-1 scope) also carries stale 6–7x and −52% framing.

## APP (1 clusters, 4 locations)

**Cluster 1: Stock Price / drawdown from ATH ($745)** · stated ~$507, down ~32% from ATH (Summary, Insights, Industry Context table, Notes cell); ~45% at inception → current $427.82, down ~43% from ATH $745 (427.82/745 = 0.574) · Δ Price -15.6% (below 25% threshold alone); drawdown 32% to 43% (+11pts, ~34% relative). Kept because the Key Metrics Notes cell already contradicts its own Value cell ($427.82 beside 'Down ~32%') · material, internally inconsistent

- §Summary
    - Old: ~$507 (down ~32% from ATH $745)
    - New: ~$428 (down ~43% from ATH $745)
- §Key Non-consensus Insights
    - Old: ~32% drawdown still embeds a meaningful regulatory discount, though roughly a third less than at the ~45% level flagged at inception.
    - New: ~43% drawdown embeds a regulatory discount close to the ~45% level flagged at inception, so the narrowing seen at ~$507 has fully reversed.
- §Industry Context (Synthesis table, TOS violation / SEC row)
    - Old: ~32% drawdown from ATH still embeds a regulatory discount (narrowed from ~45%)
    - New: ~43% drawdown from ATH embeds a regulatory discount (back near the ~45% level at inception)
- §Key Metrics (Stock Price Notes cell)
    - Old: Down ~32% from ATH $745 (Sep 2025)
    - New: Down ~43% from ATH $745 (Sep 2025)

**Data anomalies (not resolved by this sync):**
- Forward P/E ~26.3x does not reconcile with its own Notes parenthetical: $427.82 / FY2026E EPS ~$14-15 = ~28.4-30.6x, not 26.3x (26.3x implies EPS ~$16.3). Not resolved.
- Market cap ~$128.9B / $427.82 implies ~301M shares vs ~335M implied by the 2026-07-12 figures (~$170B at ~$507); a ~10% share count drop in five months exceeds the $2.58B FY2025 buyback pace. Not resolved.
- Log shows price $245.51 (11-05) to $395.51 (11-12), a +61% weekly move, then $427.82: verify the series is real; the 52wk range low of $222 is consistent but the Notes range is unrefreshed.
- Management and culture section (out of scope) still cites ~$170B / ~31x and $495; Mental Models notes watchlist NTM P/E ~64 vs ~33 conflict. Not touched.

*Agent note:* Only one cluster survives; 4 locations. No Market Cap, Forward P/E, or other tracked-metric claims appear in in-scope prose (Summary quotes only price and drawdown). PEG and Notes cells for custom rows were not scanned for staleness since custom_skipped. Summary rewrite rounds $427.82 to ~$428 per the note's existing rounding style ('~$507').

## AEHR (1 clusters, 6 locations)

**Cluster 1: EV/Revenue (and price/market cap/EV framing)** · stated ~85x trailing / ~28-33x FY27 (Summary, Risks #6); ~12x on $150M, ~36x FY26, ~$59/$1.93B cap/$1.82B EV (Insight 5, Notes cells); ~$134/$4.37B (Risks #8) → current ~$54.02, ~$1.77B cap, ~$1.68B FMP EV, ~34x FY26 $50.0M, ~11x $150M FY27 guide · Δ price/cap -8% vs ~$59/$1.93B; trailing multiple ~85x to ~34x (-60%); Risks #8 ~$134/$4.37B to ~$54/$1.77B (-60%) · material, internally inconsistent

- §Summary
    - Old: the stock is ~85x EV/sales on printed $50.0M and ~28-33x on that FY27 guide
    - New: the stock is ~34x EV/sales on printed $50.0M and ~11x on the $150M upper end of that FY27 guide
- §Key Non-consensus Insights (#5)
    - Old: At ~$59 after the Q1 FY27 print (~$1.93B cap, ~$1.82B EV net of $105.1M cash [est.]), EV/sales is ~12x on the $150M FY27 guide, against ~28–33x when this insight was written.
    - New: At ~$54 after the Q1 FY27 print and the drawdown that followed (~$1.77B cap, ~$1.68B EV net of $105.1M cash [est.]), EV/sales is ~11x on the $150M FY27 guide, against ~28–33x when this insight was written.
- §Risks (#6)
    - Old: ~85x trailing / ~30x FY27 EV/sales is more rate-sensitive than the old 30-60x FY26E range. 100bp rate move can compress the multiple 20-30% even with the $130-150M guide intact.
    - New: ~34x trailing / ~11x FY27 EV/sales sits below the old 30-60x FY26E range on a forward basis, so rate sensitivity is lower than at the prior ~85x trailing, though a 100bp rate move can still compress the multiple 20-30% even with the $130-150M guide intact.
- §Risks (#8)
    - Old: At ~$134 / ~$4.37B (52-week high $147.40, +54% since the April $86.91 print), insider selling or a second raise after the ~$60M ATM is a real near-term risk.
    - New: At ~$54 / ~$1.77B (52-week high $147.40, ~63% below it and ~38% below the April $86.91 print), insider selling or a second raise after the ~$60M ATM remains a near-term risk, and a raise at this price is more dilutive per dollar than at the ~$134 prior peak.
- §Key Metrics Notes (Market Cap)
    - Old: At ~$59 after hours on 2 Nov 2026 (close $51.47, −6.23%; ~−21% on the week) × 32.66M shares [est.]
    - New: At ~$54.02 (2 Dec 2026 refresh) × 32.66M shares [est.]; was ~$59 after hours on 2 Nov 2026 (close $51.47)
- §Key Metrics Notes (EV/Revenue FY27 guide)
    - Old: ~36x on FY26 $50.0M printed
    - New: ~34x on FY26 $50.0M printed

**Data anomalies (not resolved by this sync):**
- Key Metrics EV Value cell (~$1.82B) is custom-skipped and stale vs FMP EV ~$1.68B and cash-derived ~$1.665B (market cap $1.77B less $105.1M); EV/Revenue (FY27 guide) Value ~12x should be ~11x and EV/Revenue (FY28E bull) Value ~9x should be ~8x. Value cells are /numbers-owned, so not edited here.
- Market Cap Notes cell said $59 x 32.66M shares = ~$1.93B while the pre-refresh Value was ~$1.37B (old Value irreconcilable with its own parenthetical); refreshed ~$1.77B = $54.02 x 32.66M reconciles.
- Management and culture section (out of MS-1 scope, not edited) still cites '~$4.37B, ~85x FY26 / ~28-33x FY27' and is stale; the 52w-range Notes cell is unchanged.

*Agent note:* Single cluster with 6 locations across Summary, Key Non-consensus Insights, Risks (2) and Key Metrics Notes (2). Outstanding Questions, Business Model and Industry Context carry no stale tracked-metric claims. The sell-side consensus ~$137 and customer-concentration figures are untracked metrics and were left alone. The Management and culture section is not in MS-1 scope; the refreshed multiples there need a separate manual edit. Insight 5's EV figure uses the FMP EV (~$1.68B) rather than the table's stale EV Value cell.

## AMAT (3 clusters, 12 locations)

**Cluster 1: Stock Price / Market Cap (incl. downside-from-price in Risks)** · stated $507 / ~$403B (EV $402B) → current ~$345.56 / ~$274B (EV ~$273B) · Δ -31.8% price; -32% mcap · material

- §Summary
    - Old: frame is spent: at $507 (~$403B, ~41x NTM / ~30x FY27E) AMAT no longer screens as the cheap WFE prime after the $397→$570→$507 path and the FY27E reset ($11.39→$17.05)
    - New: frame is live again: at ~$346 (~$274B, ~27x FY26E / ~20x FY27E) AMAT screens below the April 30–32x handle after the $397→$570→$346 path and the FY27E reset ($11.39→$17.05), because estimates reset up while the price fell
- §Outstanding Questions (Q7 part B)
    - Old: The $397→$570→$507 path and the $11.39→$17.05 FY27E reset left the FY27E multiple roughly unchanged (~28x→~30x) while FY26E expanded (32x→41x) because near-year earnings lagged the price. Compression to the old 28x FY26E handle is ~$344 (~32% downside from $507). The old 35–38x "upside" band ($475–$510) is now the spot zone, not a bull target. The live question is whether FY27E $17.05 already capitalizes GAA+HBM+AP, leaving ICAPS as residual, or whether 41x NTM still requires flawless 2H execution.
    - New: The $397→$570→$346 path and the $11.39→$17.05 FY27E reset took the FY27E multiple from ~28x (April) to ~20x, while FY26E compressed from 41x to ~27x on actual EPS of $12.89. The old 28x FY26E handle (~$361 on $12.89) is now roughly spot, and the old 35–38x "upside" band ($475–$510) is a bull-case outcome again, not a spot zone. The live question is whether a ~32% drawdown is discounting a late-cycle WFE de-rating that FY27E $17.05 does not yet carry, or whether ~20x FY27E already pays for GAA+HBM+AP with ICAPS as residual.
- §Risks (#1)
    - Old: Stock $300–320 fair value, ~37–41% downside from $507.
    - New: Stock $300–320 fair value, ~7–13% downside from ~$346 (was ~37–41% at $507), so most of this case is now in the price.
- §Risks (#4)
    - Old: Stock $250–290 (−43% to −51% from $507) regardless
    - New: Stock $250–290 (−16% to −28% from ~$346) regardless
- §Key Metrics Notes (Market Cap)
    - Old: Stock $507.18 (2026-08-15); ~794M shares; −31% from $740 52w high
    - New: Stock ~$345.56 (2026-12-02); ~794M shares; ~−53% from $740 52w high
- §Key Metrics Notes (EV/Revenue)
    - Old: EV $402B / FY25 $28.37B; TTM EV/S 13.0x on ~$30.8B TTM sales
    - New: EV ~$273B / FY25 $28.37B (~9.6x; Value cell pending /numbers); TTM EV/S ~8.9x on ~$30.8B TTM sales
- §Key Metrics Notes (Net Cash)
    - Old: EV $402B ≈ mcap $403B; the ~$5B net-cash buffer is gone
    - New: EV ~$273B ≈ mcap $274B; the ~$5B net-cash buffer is gone

**Cluster 2: Forward P/E (FY26E and FY27E)** · stated ~41x FY26E / ~30x FY27E → current ~27x FY26E ($12.89 actual) / ~20x FY27E ($17.05) · Δ -34% FY26E; -33% FY27E · material

- §Outstanding Questions (Q7 part A)
    - Old: **7. Is the 41x NTM / 30x FY27E multiple sustainable after the estimate reset?** AMAT at $507 (~41x FY26E EPS $12.29, ~30x FY27E $17.05) is no longer the April 30–32x
    - New: **7. Are ~27x FY26E / ~20x FY27E sustainable after the estimate reset and a ~32% price drop?** AMAT at ~$346 (~27x FY26E EPS $12.89, ~20x FY27E $17.05) is back below the April 30–32x
- §Risks (#6)
    - Old: takes AMAT from ~41x to 24x without earnings change. −41% multiple-driven downside.
    - New: takes AMAT from ~27x FY26E to 24x without earnings change. ~−11% multiple-driven downside, versus −41% at the old ~41x.
- §Key Metrics Notes (Forward P/E FY26E)
    - Old: $507.18 / $12.29 = 41.3x NTM — April 32x premium-to-peers frame spent
    - New: $345.56 / $12.89 = 26.8x on FY26 actual EPS — below the April 32x premium-to-peers frame (Value cell ~41x stale pending /numbers)
- §Key Metrics Notes (Forward P/E FY27E)
    - Old: $507.18 / $17.05 = 29.7x — flat vs April ~28x because estimates caught the price
    - New: $345.56 / $17.05 = 20.3x — below April ~28x because estimates reset up while the price fell (Value cell ~30x stale pending /numbers)

**Cluster 3: FCF Yield (mcap denominator)** · stated ~2.3% on $403B mcap → current ~2.3% on ~$274B mcap · Δ Value unchanged; denominator in Notes stale

- §Key Metrics Notes (FCF Yield)
    - Old: TTM FCF ~$6.2B / $403B mcap; supports buyback + dividend
    - New: TTM FCF ~$6.2B / ~$274B mcap; supports buyback + dividend

**Data anomalies (not resolved by this sync):**
- Price $507.18 to ~$345.56 (-32%) alongside a record Q4 FY26 beat and FY26E EPS cleared; looks large but reconciles with $274B / ~794M shares = $345; verify via web search per BM-4 before trusting (Oct note records a -29% semicap drawdown).
- Prior refresh log says Market Cap $257B to $274B while the thesis prose used $403B: the Value cell had already diverged from all prose before this refresh.
- Value cells for EV/Revenue (14.2x on EV $402B), Forward P/E FY26E (~41x), FY27E (~30x), PEG (1.12), Net Cash and Capital Return Yield were custom-skipped and remain on the $507 basis; they now contradict the refreshed Market Cap and my Notes edits. /numbers needs to refresh them.
- $740 52w high retained from Notes; may have rolled, so the ~-53% figure is unverified.
- Out-of-scope but stale: Management and culture section repeats '$507 / ~41x NTM / ~30x FY27E' (not in MS-1 scope, untouched). Frontmatter/Bear/Bull text says conviction medium while frontmatter is high (not a metric issue).

*Agent note:* 12 locations total across 3 clusters; all in-scope sections covered. Key Non-consensus Insights, Business Model and Industry Context have no stale current price/multiple claims. Risks #4 and #6 downside figures shrink materially at the new price, so Risk #1/#4/#6 may warrant a /deepen review of whether the scenario multiples still describe a real downside case.

## AMD (3 clusters, 6 locations)

**Cluster 1: Forward P/E** · stated ~68x → current 57.4x · Δ -15.6% (below threshold, kept: Key Metrics Value cell 57.4x contradicts Notes cell 68x in the same row) · internally inconsistent

- §Summary
    - Old: At ~$839B market cap and ~68x forward P/E the stock has pulled back from the July ~$910B / 75x print that sat in its own 2028 bull-case zone two years early, but 68x is still flawless-execution pricing
    - New: At ~$761B market cap and ~57x forward P/E the stock has pulled back from the July ~$910B / 75x print that sat in its own 2028 bull-case zone two years early, but 57x is still flawless-execution pricing
- §Key Metrics (Notes cell, Forward P/E row)
    - Old: Sector median ~31x; 68x is ~2.2× median (23% was leftover 38x/31x math); still embeds execution
    - New: Sector median ~31x; 57.4x is ~1.9× median; still embeds execution
- §Risks
    - Old: AMD's ~68x P/E and beta to AI narrative amplify drawdowns: 75x→68x is not a cushion; the multiple has still consumed the bull case, leaving no room for an MI450-vs-Rubin miss
    - New: AMD's ~57x P/E and beta to AI narrative amplify drawdowns: 75x→57x is a partial de-rating, not a cushion; the multiple still sits near double the ~31x sector median, leaving little room for an MI450-vs-Rubin miss

**Cluster 2: Market Cap / implied share price** · stated ~$839B (~$514/share) → current ~$761B (implied ~$467/share on ~1.63B diluted shares) · Δ -9.3% (below threshold, kept: Key Metrics Value cell ~$761B contradicts Notes cell $839B in the same row) · internally inconsistent

- §Key Metrics (Notes cell, Market Cap row)
    - Old: Implied ~$514/share ($839B ÷ ~1.63B diluted shares); live quote $514.39 confirms the Apr $278 / July $560 prints
    - New: Implied ~$467/share ($761B ÷ ~1.63B diluted shares), below the July $560 print and well above the Apr $278 mark
- §Outstanding Questions
    - Old: 160M shares at $0.01 fully diluted at current $514 is ~$82B of value transfer.
    - New: 160M shares at $0.01 fully diluted at the implied ~$467 is ~$75B of value transfer.

**Cluster 3: EV/Revenue** · stated ~16x forward (Notes); Value cell refreshed ~23.8x to ~16.8x → current ~16.8x TTM; ~13.5x on FY2026 consensus ~$51B (derived: 16.8 x $41B / $51B) · Δ forward ~16x to ~13.5x (-15.6%; kept as Notes now contradicts its own Value cell) · material, internally inconsistent

- §Key Metrics (Notes cell, EV/Revenue row)
    - Old: TTM revenue ~$41B; FY2026 consensus ~$51B implies forward EV/Rev ~16x
    - New: TTM revenue ~$41B; FY2026 consensus ~$51B implies forward EV/Rev ~13.5x

**Data anomalies (not resolved by this sync):**
- EV/Revenue ~16.8x x TTM revenue ~$41B implies EV of ~$689B, below the refreshed ~$761B market cap (would need ~$72B net cash, implausible for AMD). Either TTM revenue in the Notes is stale or EV/Rev is understated; not resolved.
- Market Cap Notes claimed live quote $514.39 (x ~1.63B shares = ~$838B). Refreshed ~$761B implies ~$467/share, a -9% move from the old quote; the $514.39 quote cannot be re-verified from the table. Proposed rewrite uses the implied price; verify via web before applying.
- Outstanding Question #1 downstream line '$100B is ~1.2x the warrant vs ~2.2x then' was left unchanged; at ~$75B it becomes ~1.3x (not in old_text).
- Key Metrics Notes Gross Margin row ~53.7% reads fine; Revenue Growth +34.3% has no stale prose.

*Agent note:* Also found: the '## Management and culture' section (outside MS-1 scope) states '~68x' twice; not edited. Mental Models also states ~68x (excluded). Total 6 locations in 3 clusters, all within cap. Market cap and P/E deltas are below materiality but kept because the Key Metrics Value cells now contradict their own Notes cells (and the Summary). Tier-1 only; no web fetches done.

## ASMI (3 clusters, 12 locations)

**Cluster 1: Forward P/E (NTM)** · stated ~39x NTM (45x prior) → current ~26.2x forward (LTM 40.7x) · Δ -33% (~39x to ~26.2x) · material

- §Summary
    - Old: The market is pricing ASMI on ~41x LTM / ~39x NTM after 2026E EPS was marked €16→€23.1: multiple compressed on an earnings upgrade, not a POR downgrade.
    - New: The market is pricing ASMI on ~41x LTM / ~26x forward after 2026E EPS was marked €16→€23.1: the multiple compressed on an earnings upgrade and a ~29% price fall since August, not a POR downgrade.
- §Key Non-consensus Insights (ASMPT)
    - Old: divestiture would unlock cash for buybacks at a ~39x multiple
    - New: divestiture would unlock cash for buybacks at a ~26x multiple
- §Key Non-consensus Insights (complexity cycle)
    - Old: NTM ~39x now sits at the top of that band (4-9 turns, not the prior 10-15): the process-control re-rate is half-done, not a 45x premium that still needs justifying.
    - New: NTM ~26x now sits 4-9 turns below that band, at the ~25x deposition-tool multiple the reframe argues against: the process-control re-rate has reversed rather than stalled half-done, so the tape no longer pays for the complexity argument at all.
- §Outstanding Questions (ASMPT)
    - Old: ASMPT trades on Hong Kong at ~3.5x book, ~25x earnings, well below ASMI's ~39x NTM but above hypothetical liquidation.
    - New: ASMPT trades on Hong Kong at ~3.5x book, ~25x earnings, now close to ASMI's ~26x NTM rather than well below it, but above hypothetical liquidation.
- §Outstanding Questions (valuation)
    - Old: Is ~39x NTM on €23.1 2026E EPS (Street +29%, €4.11B) sustainable through a 2027 capex normalization, or does an EPS miss dominate now that the multiple already de-rated 45x→39x on the upgrade?
    - New: Is ~26x NTM on €23.1 2026E EPS (Street +29%, €4.11B) sustainable through a 2027 capex normalization, or does an EPS miss dominate now that the multiple has already de-rated 45x→26x, with the stock ~29% below its August spot?
- §Outstanding Questions (valuation)
    - Old: Historical equipment cycles still compress multiples 30-50% in downturns; 39x→25x is ~35% downside before any EPS cut.
    - New: Historical equipment cycles still compress multiples 30-50% in downturns; from ~26x that implies 13-18x, so the residual downside now sits more in the EPS line than in the multiple.
- §Risks (Valuation risk)
    - Old: ~39x NTM (on €23.1 2026E EPS, Street +29%) already de-rated from 45x via the earnings upgrade, not a POR downgrade. Compression to 25-30x is ~22-35% downside (was 30-50% at 45x). The residual risk is the higher earnings bar: a 2027 capex air-pocket hits €23 EPS, not €16.
    - New: ~26x NTM (on €23.1 2026E EPS, Street +29%) has de-rated from 45x via the earnings upgrade and a ~29% price fall since August, not a POR downgrade. The stock already sits at the bottom of the 25-30x band (~4% to 25x), so the compression downside that read ~22-35% at ~39x now rests on the earnings line: a 2027 capex air-pocket hits €23 EPS, not €16, and a 30-50% cycle compression from ~26x implies 13-18x.

**Cluster 2: Market Cap / Stock Price** · stated €43.8B cap; spot €893.80 (15 Aug 2026) → current €31.0B; ~€634 (~49.0M shares) · Δ -29% vs spot; -29% vs €43.8B · material

- §Outstanding Questions (ASMPT)
    - Old: could fund a buyback that retires ~2% of ASMI shares at €43.8B.
    - New: could fund a buyback that retires ~3% of ASMI shares at €31.0B.
- §Key Metrics (Notes cell, Market Cap row)
    - Old: Spot €893.80 (15 Aug 2026)
    - New: Spot ~€634 (2 Dec 2026)

**Cluster 3: Gross / Operating Margin (TTM)** · stated TTM GM 51.8%, OM 30.3% → current TTM GM 51.9%, OM 31.1% · Δ +0.1pp GM, +0.8pp OM (below threshold; table vs prose internally inconsistent) · internally inconsistent

- §Business Model & Product Description (Financial profile)
    - Old: TTM GM 51.8%, OM 30.3%.
    - New: TTM GM 51.9%, OM 31.1%.
- §Industry Context (Pricing power)
    - Old: to 51.8% TTM / 51.9% Q2 2026
    - New: to 51.9% TTM / 51.9% Q2 2026
- §Industry Context (Pricing power)
    - Old: TTM OM is 30.3%: print runs ahead of the TTM until H2 2025 annualizes.
    - New: TTM OM is 31.1%: the Q2 print still runs ~2pp ahead of the TTM.

**Data anomalies (not resolved by this sync):**
- EV/Revenue Notes cell cites FMP EV €42.7B, but market cap is €31.0B with ~€1.1B net cash, implying EV near €30B; 8.0x TTM revenue also implies EV around €29-30B, so €42.7B and the derived 2026E ~10.4x (€42.7B/€4.11B) look stale from the prior cell. Not edited: a replacement 2026E multiple (~7.3x on €30B) cannot be sourced from the refreshed table. Needs a /numbers or caller check.
- Market Cap row Notes 'Spot €893.80 (15 Aug 2026)' does not reconcile with €31.0B / ~49.0M shares (= ~€634); proposed fix uses ~€634 derived from the Value cell and shares.
- Mental Models and Management and culture sections still carry ~€894 / ~38.6x / ~€971 / ~44x figures; out of MS-1 scope, left untouched (Mental Models is the stale section here, not the freshest).
- Outstanding Questions still carries other dated items (AGM May 2026, Q2 earnings mid-July, Capital Markets Day Q4 2026) that are time-stale but not metrics; out of scope.

*Agent note:* 3 clusters, 12 locations (at the cap). Mental Models, Management and culture, Bull/Bear, Catalysts, Log skipped per scope. Forward P/E cluster has 7 locations; the Summary clause is the one flagged by the refresh. The margin cluster is below materiality but included because the table (TTM GM 51.9%, OM 31.1%) and prose (51.8%, 30.3%) already disagree. Operating margin edits assume the table's 31.1% TTM is current; the Q2 adj 33.0% in prose is unchanged. The ~29% price fall (€893.80 to ~€634) and the 13-18x range are derived from table cells; the ~3% buyback retirement is derived ($1.0-1.2B at €/$ 1.16 over €31.0B)."

## AVGO (3 clusters, 5 locations)

**Cluster 1: Market Cap** · stated $1.87T → current ~$1.63T (Key Metrics Value cell) · Δ -12.8% · material

- §Summary
    - Old: $1.87T diversified semiconductor + infrastructure software company
    - New: ~$1.63T diversified semiconductor + infrastructure software company

**Cluster 2: Forward P/E** · stated ~33.9x (Summary, Industry Context; also Bull/Bear, excluded) → current 17.7x (Key Metrics Value cell, FY2026E consensus basis) · Δ -47.8% · material, internally inconsistent

- §Summary
    - Old: At ~33.9x forward earnings with AI growth of +143% (guided +200% YoY for FQ3), the valuation embeds more optimism than at thesis inception (28x) but is still supported by the most visible demand pipeline in semiconductor history.
    - New: At ~17.7x forward earnings (FY2026E consensus basis; the ~34x carried previously rested on a different EPS base) with AI growth of +143% (guided +200% YoY for FQ3), the valuation sits below thesis inception (28x) rather than above it, so the optimism embedded at the June derate has been more than worked off and the demand pipeline, the most visible in semiconductor history, is priced closer to a mature semiconductor multiple.
- §Industry Context (VMware and the Private Cloud Moat → Is the deal working out, point 2)
    - Old: Without VMware, AVGO would trade closer to a pure-cyclical semis multiple (15–20× vs current ~33.9×).
    - New: Without VMware, AVGO would trade closer to a pure-cyclical semis multiple (15–20× vs current ~17.7× on the FMP FY2026E basis), so on that basis the market is paying little of the diversification premium the software annuity would otherwise justify.

**Cluster 3: Key Metrics Notes date stamps** · stated As of April 2026 / As of April 10, 2026 → current Value cells refreshed 2026-12-02 · Δ stale as-of dates beside refreshed values

- §Key Metrics (Market Cap Notes cell)
    - Old: As of April 2026
    - New: As of 2 December 2026 (FMP refresh)
- §Key Metrics (Stock Price Notes cell)
    - Old: As of April 10, 2026
    - New: As of 2 December 2026 (FMP refresh)

**Data anomalies (not resolved by this sync):**
- Stock Price $341.86 is identical to the April 10, 2026 price the Notes cell and the Management section (~$341 Q1 buyback average) cite, yet market cap moved $1.37T to $1.63T (+19.1%): either the price cell was not actually updated or the Notes dates are right and the market cap is the changed input. $1.63T / $341.86 implies ~4.77B shares, which reconciles; the stale Summary $1.87T implies ~$392/share. Verify price via one web search before applying the date-stamp edits (cluster 3).
- Forward P/E 17.7x (FMP) vs ~33.9x (Summary/Bull/Bear/Mgmt section ~34x NTM) is a 2x basis gap, not a market move: 17.7x at $341.86 implies ~$19.3 EPS, whereas the 33.9x implies ~$10 EPS. Per-share FY26E of ~$10 vs FY27/FY28 path ($30+ FY28 EPS in Risks) suggests FMP may be quoting a later-year EPS. Rewrite of cluster 2 should be held if the user judges the FMP basis wrong.
- Bear Case, Bull Case and the Management section still read ~33.9x / ~34x NTM; they will disagree with the synced Summary.

*Agent note:* Read-only run; no files modified. Scanned only in-scope sections (lines 15-255 plus Risks); Key Non-consensus Insights, Outstanding Questions, Business Model and Risks held no stale market cap, price or multiple claims. Management and culture section (~34x NTM) is outside MS-1 scope and left alone. Cluster 3 is low-materiality and gated on the price anomaly above.

## BESI (4 clusters, 3 locations)

**Cluster 1: Trailing P/E** · stated 89.1x → current ~39.8x · Δ -55% · material

- §Risks (1. Timing risk)
    - Old: 89.1x LTM / 53.2x NTM still prices 2026E +67.8% before the annual print has left the −2.7% trough
    - New: 39.8x LTM / 32.6x NTM still capitalises 2026E +67.8% before the annual print has left the −2.7% trough, though the rebound is now far less front-loaded into the multiple
- §Risks (2. Valuation risk)
    - Old: 89.1x trailing P/E, 53.2x 2026E and 25.2x P/S still price the rebound as delivered. Multiple compressed from 127x/66x on estimate upgrades plus the fade from €255, not a printed recovery; a 2026 miss still derates hard
    - New: 39.8x trailing P/E, 32.6x 2026E and 12.9x P/S price much of the rebound as delivered, but with less cushion than before. Multiple compressed from 127x/66x on estimate upgrades plus the fade from €255 to €144.50, not a printed recovery; a 2026 miss would still derate the stock

**Cluster 2: Forward P/E (2026E)** · stated 53.2x → current ~32.6x · Δ -39% · material


**Cluster 3: Price/Sales (ttm)** · stated 25.2x → current ~12.9x · Δ -49% · material


**Cluster 4: Market Cap / Share Price (Notes cell vs 52-wk high)** · stated ~29% below €328.4 52-wk high → current €144.50 is ~56% below €328.4 · Δ ~29% to ~56% below high · internally inconsistent

- §Key Metrics (Market Cap Notes cell)
    - Old: ~29% below €328.4 52-wk high
    - New: ~56% below €328.4 52-wk high

**Data anomalies (not resolved by this sync):**
- Share Price row Notes cell reads '2026-08-15' while the Value cell is refreshed today; the 26 Nov Log shows €137.50, so the Notes date is stale (Value cell not editable by this mode).
- Trailing P/E 39.8x vs prior 89.1x in prose (73.7x in refresh old value): prose was already out of sync with the table before this refresh; ttm EPS implied ~€3.63 vs FY2025 trough, and P/S 12.9x implies ~€0.88B ttm revenue vs FY2025 €591.3M. Plausible after strong 2026 quarters but unverified; check with one web search.
- Out-of-scope but stale: Management and culture section (~€233 / 89.1x LTM / 53.2x 2026E) and Mental Models ('~89x LTM', 'stock €252') carry the old multiples; not editable under MS-D1 (Management and culture is not an in-scope heading).

*Agent note:* Forward P/E and P/S clusters share the same two Risks sentences as the Trailing P/E cluster; the single combined replacement above covers all three clusters, so apply once. Summary, Key Non-consensus Insights, Outstanding Questions, Business Model and Industry Context contain no stale own-ticker multiples. File is 484 lines; the first 316 were read, which covers all in-scope sections (remainder is Log).

## CBRS (2 clusters, 3 locations)

**Cluster 1: EV/Revenue (trailing sales multiple)** · stated ~100x trailing sales (Summary, Risks) → current ~32.9x EV/sales TTM (~35x P/S), Key Metrics Value cell · Δ -67% vs stated (refresh itself -40%, 54.8x to 32.9x) · material, internally inconsistent

- §Summary
    - Old: ~100x trailing sales into a mid-November 2026 lockup cliff
    - New: ~33x EV/sales (~35x trailing sales) with the mid-November 2026 lockup cliff now behind it
- §Risks
    - Old: into a stock already −54% from peak; ~100x sales leaves no margin for a miss.
    - New: released into a stock now ~70% below its $386 peak; ~33x EV/sales is a third of the stated ~100x but still leaves little margin for a miss.

**Cluster 2: Market Cap / drawdown from peak** · stated Down ~54% from 14 May 2026 ATH $386 / ~$95B peak (Key Metrics Notes, Risks) → current ~$26.5B market cap, ~$116.77 price: ~70% below $386, ~72% below ~$95B · Δ +39.2% market cap vs prior ~$19.0B; drawdown 54% to ~70-72% · material

- §Key Metrics (Notes cell, Market Cap row)
    - Old: Down ~54% from 14 May 2026 ATH $386 / ~$95B first-day peak
    - New: Down ~70% from 14 May 2026 ATH $386 (~$117 live) and ~72% from ~$95B first-day peak market cap

**Data anomalies (not resolved by this sync):**
- Implied share count inconsistent: $26.5B / $116.77 = ~227M shares, vs Bull Case ~$50B / ~$176 = ~284M and $95B / $386 = ~246M; likely basic vs fully diluted counts, not resolved.
- FCF Yield -5.3% on a $26.5B market cap implies ~-$1.4B FCF, vs the -$393M FCF cited in Bear Case and Key Metrics Notes (-$393M would be ~-1.5%); table value and its own parenthetical do not reconcile.
- EV/Revenue 32.9x on $26.5B implies ~$805M TTM revenue (~$757M at ~35x P/S), vs the $510M FY25 and ~$686M Q4-25 annualised cited in Revenue Growth Notes; TTM base unverified.
- Out-of-scope staleness: 'Management and culture' section and Mental Models also cite ~95-100x trailing sales (not edited per MS-D1/scope; section not in the in-scope list).

*Agent note:* Only 3 locations survive across 2 clusters. Lockup language: mid-November 2026 has passed as of 2026-12-02, so the rewrites treat it as released, but no post-lockup share-count or float figure is available in the refreshed table, so none is introduced. Revenue Growth, Gross Margin and FCF Yield Notes cells are not stale; the FCF Yield Notes contain no current-state metric claim. Read covered lines 1-315, which include all in-scope sections; lines 316+ are Log only.

## DE (2 clusters, 2 locations)

**Cluster 1: Stock Price / Market Cap** · stated ~$602 (Summary) → current $653.14 (~$176B market cap), Tier 1 · Δ +8.5% · material

- §Summary
    - Old: At ~$602 with a $1.2B tariff overhang, risk/reward has improved from the $660 February peak but remains contingent on actual order acceleration, not yet visible in dealer data.
    - New: At ~$653 (~$176B market cap) with a $1.2B tariff overhang, the stock sits within 3% of the $674 February peak, so most of the risk/reward improvement from lower levels has been priced and further upside remains contingent on actual order acceleration, not yet visible in dealer data.

**Cluster 2: Gross Margin** · stated 32.6% (Industry Context) → current 36.4% (Key Metrics table, Tier 1) · Δ +11.6% · material, internally inconsistent

- §Industry Context
    - Old: 32.6% gross vs CNH ~21.8% and AGCO ~23-24%
    - New: 36.4% gross vs CNH ~21.8% and AGCO ~23-24%

**Data anomalies (not resolved by this sync):**
- Forward P/E (FY2026) custom row ~28-33x is stale and irreconcilable with the refreshed Market Cap: ~$176B on $4.5-5.0B net income guide implies ~35-39x, not 28-33x (custom-skipped by /numbers, not refreshed).
- Summary cited $660 as the February peak while Key Metrics table states ATH $674.19 (Feb 19 intraday); new_text uses $674.
- Market cap ($176B) / price ($653.14) implies ~269M shares, consistent with prior refreshes; no share-count anomaly.
- Risks #1 and #7 and Insight 2 cite 30-36x P/E; trailing 36.3x sits at top of range, so left unchanged (below threshold). Risk #7 'Morningstar fair value' and Key Metrics Consensus Target ~$665 are dated custom rows not refreshed.

*Agent note:* Two clusters, two locations. Market Cap appears nowhere in prose outside the Summary, so it is folded into cluster 1. The Key Metrics Notes cells carry no stale current-state mentions. Trailing P/E prose (30-36x) is within tolerance of 36.3x.

## CRWV (1 clusters, 1 locations)

**Cluster 1: Market Cap** · stated Notes cell dated 'Mid-Q2 2026' (value-date label stale; Value cell itself already refreshed) → current ~$28.4B (Tier 1, Key Metrics table, refreshed 2026-12-02) · Δ +31.4% vs prior refresh (~$21.6B); material · material, internally inconsistent

- §Key Metrics (Notes cell, Market Cap row)
    - Old: Mid-Q2 2026; range $43-200 12-month analyst targets
    - New: Refreshed 2 Dec 2026; the $43-200 12-month analyst target range dates from Mid-Q2 2026 and predates the credit-led de-rating, so it brackets the current cap loosely

**Data anomalies (not resolved by this sync):**
- Key Metrics Value cells (not editable by sync, /numbers-owned) still carry a $59B equity value: EV/Revenue '$59B equity + $21.6B debt', FCF Yield '-$7.3B / $59B market cap', vs refreshed Market Cap ~$28.4B. Using $28.4B, EV would be ~$48B (~3.8x on $12-13B) and FCF yield ~-26%, both materially different. Custom rows were skipped by /numbers.
- Insight #3 (in scope) states NVIDIA stake '~13%, $4.7B value' and the NVIDIA Equity Stake row says '$4.7B at current price'; 13% of ~$28.4B is ~$3.7B. Left unedited because the figure is not a tracked metric and would be a derived number not in the refreshed table; also '28% portfolio concentration in CRWV' depends on it.
- Debt figure $21.6B in Key Metrics/Risks #3 conflicts with $27.6B-$47.8B debt in Risks #9-#11 (already flagged by the note's own reconcile warnings); the prior market cap of ~$21.6B in the Log numerically equals the $21.6B debt figure, worth a sanity check that the pre-refresh value was not a debt/cap mix-up.
- Market cap path in Log: ~$29.6B (5 Nov) -> ~$26.9B -> ~$27.4B -> ~$21.6B (26 Nov) -> ~$28.4B (2 Dec); a +31% single-week move is large but consistent with the Nvidia backstop reinstatement rally (23 Nov) and bond distress volatility, not clearly bad data. Mental Models section still says '~$86/$47B'.

*Agent note:* Only one in-scope prose location states the refreshed market cap as current fact; no Summary/Insights/Questions/Risks sentence cites a current market cap or price. The $59B figures sit in Key Metrics Value cells (off-limits) and Bull/Bear (scenario anchors). Recommend /numbers re-derive custom EV/Revenue and FCF Yield rows, and a separate decision on Bull/Bear $59B anchors.

## CRCL (3 clusters, 4 locations)

**Cluster 1: Stock Price** · stated ~$108/share → current $49.52 · Δ -54% · material

- §Summary
    - Old: at ~$108/share ($21B market cap, ~7.8x EV/FY25 Revenue)
    - New: at ~$49.52/share (~$12.7B market cap, down from ~$21B at thesis creation)

**Cluster 2: Market Cap** · stated $21B → current ~$12.7B · Δ -40% · material

- §Outstanding Questions
    - Old: the ramp timeline matters enormously for a stock trading at $21B market cap.
    - New: the ramp timeline matters enormously for a stock now trading at ~$12.7B market cap, roughly 40% below the ~$21B at thesis creation.

**Cluster 3: Derived: Coinbase equity stake value (~8.4M shares x price)** · stated ~$900M+ → current ~$420M (8.4M x $49.52) · Δ -53% · material

- §Outstanding Questions
    - Old: (~8.4M shares, ~$900M+)
    - New: (~8.4M shares, ~$420M at current prices)
- §Business Model & Product Description
    - Old: ~8.4M Circle shares (~$900M+ at current prices)
    - New: ~8.4M Circle shares (~$420M at current prices)

**Data anomalies (not resolved by this sync):**
- Key Metrics EV/Revenue (FY25) ~7.8x and P/S (TTM) ~11.2x (custom-skipped, not refreshed) do not reconcile with refreshed Market Cap ~$12.7B: $12.7B / $2.7B FY25 revenue is ~4.7x. Both multiples appear stale from the ~$21B+ market cap era. The Summary multiple (~7.8x) is dropped in the proposed rewrite since no refreshed figure can be sourced; the multiples need a manual /numbers refresh. The Bear Case #8 '~11.2x P/S' anchor is also stale but is out of scope.
- Key Metrics Stock Price note reads 'April 14, 2026' while Value is the 2026-12-02 live $49.52; the Notes date label is stale (left unedited as a dated historical label, flag for /numbers). Summary also carries a Management and culture section citing ~$66 July price (out of scope).
- Summary conclusions also still cite $60-79B USDC circulation and 'Aug 2026 renegotiation' as upcoming, stale relative to 2026-12-02 but not metric-sync items.

*Agent note:* Three clusters, 4 locations, 3 sections (Summary, Outstanding Questions, Business Model). Risks, Key Non-consensus Insights and Industry Context hold no stale current-price/multiple claims. Key Metrics Notes cells: no stale clause in scope (the P/S 'vs peer average 10.3x' note is a custom-skipped row; Stock Price note is a dated label). Cluster 3 is a derived price-dependent figure, computed from the refreshed price and the thesis's own 8.4M share count.

## DUOL (3 clusters, 5 locations)

**Cluster 1: Stock Price / drawdown from ATH / rebound off ~$93** · stated ~$125, down 77% from $540 ATH, +34% (Summary); +35% (Insight 3); KM Notes: down 77%, up 34% → current $158.54 (down ~71% from $540; ~+70% vs ~$93) · Δ +26.8% price vs stated ~$125 · material, internally inconsistent

- §Summary
    - Old: the stock is at ~$125, down 77% from May 2025 ATH of $540 after a 34% rebound off the ~$93 level
    - New: the stock is at ~$159, down 71% from May 2025 ATH of $540 after a 70% rebound off the ~$93 level
- §Summary
    - Old: The market prices this as permanent impairment.
    - New: The market prices this as a lasting impairment to the multiple, with the forward P/E still ~32x after the 70% recovery.
- §Key Metrics (Notes cell, Stock Price row)
    - Old: Down 77% from ATH of $540 (May 2025); up 34% from the ~$93 prior level
    - New: Down 71% from ATH of $540 (May 2025); up 70% from the ~$93 prior level

**Cluster 2: Market Cap** · stated ~$5.8B (Insight 3) → current ~$7.5B · Δ +29.3% vs ~$5.8B stated (+26.8% vs ~$5.9B prior table) · material

- §Key Non-consensus Insights (Insight 3)
    - Old: Market prices DUOL at ~$5.8B as a language app with zero credit for any expansion vector; the +35% move since the ~$93 trough tracks the broader stock recovery, not a re-rating of chess/math/music optionality specifically.
    - New: Market prices DUOL at ~$7.5B as a language app with zero credit for any expansion vector; the +70% move since the ~$93 trough is a rebound from the guidance-shock low, not a re-rating of chess/math/music optionality specifically.

**Cluster 3: P/E (TTM)** · stated ~10.5x (Summary) → current 16.1x (table value; FMP gap, not refreshed) · Δ +53.3% · material, internally inconsistent

- §Summary
    - Old: trailing P/E ~10.5x
    - New: trailing P/E ~16.1x

**Data anomalies (not resolved by this sync):**
- P/E (TTM) 16.1x is not reconcilable with its own inputs: $158.54 / $8.48 EPS = ~18.7x, and ~$7.5B / $414M net income = ~18.1x; 16.1x implies a price of ~$136.5. The FMP field was null so the old value was left in place; the 16.1x used in the Summary replacement inherits this staleness and should be re-checked.
- Prior-log market cap was ~$5.9B at $145.74 and is now ~$7.5B at $158.54: +8.8% price but +27% market cap, implying a share-count or snapshot-timing mismatch (the earlier ~$5.9B likely lagged the price series).
- P/E (Fwd NTM) 32.1x and EPS (TTM) $8.48 were custom-skipped and have not been refreshed against the $158.54 price, so ~32x in Risks #4 and in the new Summary sentence is also unverified.

*Agent note:* 5 locations across 3 clusters in 3 sections (Summary, Key Non-consensus Insights, Key Metrics Notes). Risks #4 (32x forward) left unchanged because the forward P/E was not refreshed. Management and culture section is outside MS-1 scope and untouched. All old_text strings are verbatim and non-overlapping; the Summary has three separate edits.

## INTU (2 clusters, 3 locations)

**Cluster 1: Forward P/E** · stated ~12.6x (Summary, Risks #5) → current ~11.9x (Tier 1, Key Metrics table) · Δ -5.6% (below 25% threshold; flagged because prose still frames a $75B→$95B rebound repair that the refreshed ~$72.1B cap has reversed) · internally inconsistent

- §Summary
    - Old: Sell-side has compressed the multiple from ~30x to ~12.6x forward earnings, a modest repair from the ~11.5x June-trough print on the $75B→$95B rebound, still through the 14-16x band this thesis flagged
    - New: Sell-side has compressed the multiple from ~30x to ~11.9x forward earnings, back within reach of the ~11.5x June-trough print now that the $95B rebound has retraced to a ~$72B market cap, still through the 14-16x band this thesis flagged
- §Risks
    - Old: to ~12.6x forward (a $75B→$95B rebound from the ~11.5x trough, not a quality re-rate)
    - New: to ~11.9x forward (the $75B→$95B rebound from the ~11.5x trough has retraced to ~$72B, confirming it was a bounce rather than a quality re-rate)

**Cluster 2: FCF Yield (Key Metrics Notes cell)** · stated Notes: 'Yield down on $75B→$95B rebound' (Value cell was ~8% then) → current ~12.6% (Tier 1); market cap ~$72.1B · Δ Notes direction reversed: yield now up, not down (value moved ~8%→12.6%, >1pp, but already counted in prior refreshes) · internally inconsistent

- §Key Metrics
    - Old: Yield down on $75B→$95B rebound, not FCF;
    - New: Yield back up as market cap retraced from the $95B rebound to ~$72.1B, not on FCF;

**Data anomalies (not resolved by this sync):**
- Market Cap ~$72.1B vs Notes '~$346/share (16 Aug 2026)': 72.1B/346 implies ~208M shares, versus ~275M implied by the Aug-16 $95B cap at $346. The $346 price is the stale August price; the cap is the 2 Dec value. Current price is not in the refreshed table, so it cannot be re-sourced. Notes cell for Market Cap and Risks #7 ('~30% implied upside at ~$346', ~$451 target) remain stale and were not rewritten; the implied upside is likely higher (~$451 against a price roughly 24% lower than the Aug cap implies).
- Key Metrics Forward P/E ~11.9x vs Notes '~$451 target' and Risks #7 price ~$346 do not reconcile (11.9x implies price down ~5.6% from the 12.6x print, not ~24%); the share count or the estimates basis may have changed. Verify price via web before trusting either.
- Revenue Growth +13.9% sits against Notes 'Q2 FY2026 +17%' (different periods; left alone).

*Agent note:* Both surviving clusters are below the Step 5 thresholds and kept only for internal inconsistency (prose reads 12.6x and a rebound narrative against table 11.9x and ~$72.1B cap). Risks #7 and the Market Cap Notes cell carry a stale ~$346 price that cannot be re-derived from the refreshed table, so they are left unedited and flagged. Gross margin prose is range-based (81-83% historical) and excluded. Management and culture section is outside MS-1 scope and still states ~12.6x.

## LITE (1 clusters, 8 locations)

**Cluster 1: Stock Price / Market Cap / Forward P/E (valuation framing)** · stated ~$926 / ~$72B / ~50x fwd P/E / FY27 EPS $18.58 / ~15% below $1,086 ATH → current ~$580.35 / ~$52.6B / ~23.5x fwd P/E / FY27 EPS ~$24.66 / ~47% below $1,086 ATH · Δ Price -37% vs prose $926 (+29.5% vs old table $448.31); fwd P/E ~50x to ~23.5x (-53%) · material, internally inconsistent

- §Summary
    - Old: At ~$926 (~$72B, ~50x forward P/E, PEG ~0.40 on Street FY27 EPS $18.58), PEG still says growth is not fully in the multiple, but ~50x already prices OFC-model delivery after the first $1B quarter, ~15% below the $1,086 ATH, execution risk at this scaling velocity still material.
    - New: At ~$580 (~$52.6B, ~23.5x forward P/E on Street FY27 EPS of ~$24.66), the multiple no longer prices OFC-model delivery after the first $1B quarter as a given, and with the stock ~47% below the $1,086 ATH the debate has moved from whether the premium is justified to whether FY27 earnings are delivered, execution risk at this scaling velocity still material.
- §Outstanding Questions
    - Old: At ~50x forward P/E (Street FY27 EPS $18.58), the stock is back inside the old 48-60x band after the July ~43x dip and still prices near-perfect execution through FY2028. Semis growing at 15-20% historically trade at 20-30x, implying potential 40-50% de-rating even if earnings grow, as occurred with NVDA post-crypto in 2018-2019.
    - New: At ~23.5x forward P/E (Street FY27 EPS ~$24.66), the stock has fallen well below the old 48-60x band and the July ~43x dip, and now sits inside the 20-30x range at which semis growing at 15-20% have historically traded, so most of the 40-50% de-rating implied by the NVDA post-crypto precedent of 2018-2019 has already occurred even though earnings continue to grow.
- §Risks (#7)
    - Old: At ~50x forward P/E, a growth deceleration from 60-85% to 15-20% (base case for 2027-28) could trigger 40-50% multiple compression even with continued earnings growth.
    - New: At ~23.5x forward P/E, already inside the 20-30x range semis growing at 15-20% have historically traded, a growth deceleration from 60-85% to 15-20% (base case for 2027-28) leaves less multiple to lose than the 40-50% compression implied at ~50x, so the residual risk is an earnings miss on FY27 estimates rather than de-rating alone.
- §Industry Context
    - Old: with the equipment names trading at semis-cycle multiples versus LITE at ~50x forward P/E despite comparable secular tailwinds at the asset level.
    - New: with the equipment names trading at semis-cycle multiples versus LITE at ~23.5x forward P/E, a gap that has narrowed sharply from ~50x despite comparable secular tailwinds at the asset level.
- §Key Metrics Notes (Market Cap)
    - Old: At ~$926 per share
    - New: At ~$580 per share
- §Key Metrics Notes (Stock Price)
    - Old: +733% from 52w low ($111); ~15% below $1,086 ATH
    - New: +423% from 52w low ($111); ~47% below $1,086 ATH
- §Key Metrics Notes (Forward P/E)
    - Old: Street FY27 EPS $18.58; premium for physics-gated monopoly
    - New: Street FY27 EPS ~$24.66; now inside the 20-30x semis range despite the physics-gated monopoly
- §Key Metrics Notes (PEG Ratio)
    - Old: ~50x / +126% Street FY27 EPS vs FY26 $8.23: growth still not fully captured
    - New: ~23.5x / +200% Street FY27 EPS (~$24.66) vs FY26 $8.23: Value cell is a custom row and stale, needs manual re-derivation

**Data anomalies (not resolved by this sync):**
- Pre-existing inconsistency: prose and Notes cells carried ~$926 / ~$72B / ~50x while the old table Stock Price was $448.31; the refresh moved the table to $580.35, still well off the ~$926 prose.
- $52.6B market cap at $580.35 implies ~90.6M shares (consistent with ~89.7M in the thesis), but the old ~$72B at ~$926 implied ~77.7M shares, so the old prose was internally inconsistent.
- Marvell all-stock deal is described in the thesis as ~$115B (4.500x, ~23.9% premium) vs a refreshed LITE market cap of $52.6B; irreconcilable, so either the FMP price is bad or MRVL has moved sharply. Verify with one web search before trusting.
- PEG Ratio value cell (~0.40) is custom-skipped and now stale (~23.5x on +200% EPS growth is about 0.12); not edited by /numbers.
- The 52w low ($111) in the Stock Price Notes may no longer be current; left as-is as it cannot be sourced from the refreshed table.

*Agent note:* Eight locations across four in-scope sections plus four Key Metrics Notes cells. The Business Model section's only valuation reference is inside an addressed callout (~48-60x), skipped. Management and culture (~$926 / ~50x) is out of the MS-1 scope list and was left alone; flag for manual fix. PEG Notes edit is Notes-only; Value cell untouched.

## GAW (1 clusters, 1 locations)

**Cluster 1: Trailing P/E** · stated 30.6x (Summary, set by the 2026-08-16 sync) → current 28.8x (Tier 1, Key Metrics table) · Δ -5.9%, below the 25% materiality threshold; surfaced only because Mental Models already states 31.6x, so the note carries 30.6x / 31.6x / 28.8x · internally inconsistent

- §Summary
    - Old: luxury/software economics now at 30.6x P/E after the multiple re-rated through the 27x toy-company frame
    - New: luxury/software economics now at 28.8x P/E, still above the 27x toy-company frame the multiple re-rated through

**Data anomalies (not resolved by this sync):**
- Share Price Value cell reads £16,160.00, which is a GBp (pence) figure mislabelled as pounds. Correctly scaled it is about £161.60; the earlier Log entries show the same scale problem recurring. Market Cap £5.3B is consistent with about £161.60 per share.
- Share Price Notes cell says '~19% off 52-wk high (£235)'. At £161.60 the discount to £235 is about 31%, not 19%, so the note is stale or mis-scaled. I could not source a fresh 52-week high from the refreshed table, so I proposed no rewrite. The Notes cell also says '52-wk return +36%', which I cannot verify.
- Trailing P/E FMP fetch failed (null), so the 28.8x cell was left unchanged and is a carried-forward value, not a fresh Tier-1 figure. The Summary cluster above is therefore weak evidence of staleness.
- The Summary's 30.6x, the Mental Models' 31.6x (excluded from scope) and the table's 28.8x disagree with each other.

*Agent note:* One in-scope location survives. The Market Cap and Share Price figures are not stated as current facts in any in-scope prose. The 72% gross margin in the Insights and Business Model sections sits within 0.5pp of the 72.5% table value, which is below the 3pp threshold. The proposed Summary edit is optional because it is below materiality and is flagged only for internal inconsistency.

## LRCX (2 clusters, 7 locations)

**Cluster 1: Forward P/E (NTM), with LTM P/E and spot price framing in the same sentences** · stated ~35x NTM (+86% vs ~19x 5Y avg; LTM 57x; stock held ~$332) → current ~21.5x fwd (+13% vs ~19x 5Y avg); LTM ~36x derived as ~$207 / $5.79; spot ~$207 · Δ -38.6% on fwd P/E (~35x to ~21.5x); material · material

- §Summary
    - Old: NTM P/E compressed 43x → ~35x (FY27 $9.38) after FY26 printed $5.79 / $23.2B (filed Aug 7) even as the stock held ~$332; LTM is 57x; beta still 1.78
    - New: NTM P/E compressed 43x → ~21.5x (FY27 $9.38) after FY26 printed $5.79 / $23.2B (filed Aug 7), with the stock down from ~$332 to ~$207 (~$259B market cap) as the multiple, not the earnings, absorbed the repricing; LTM is ~36x; beta still 1.78
- §Outstanding Questions (Q5 heading)
    - Old: Why is Lam trading at ~35x NTM P/E (+86% above the ~19x 5Y average; LTM 57x on FY26 $5.79) when AMAT is at ~32x and KLA is at ~30x?
    - New: Why is Lam trading at ~21.5x forward P/E (+13% above the ~19x 5Y average; LTM ~36x on FY26 $5.79) after falling from ~$332 to ~$207, when AMAT and KLA were last stated in this note at ~32x and ~30x?
- §Outstanding Questions (Q5 body)
    - Old: Lam's premium reflects momentum (+184% past year, +127% in 2025) and Akara/Aether enthusiasm; the 43x print was FY26-incomplete, not a further re-rate.
    - New: The momentum premium (+184% past year, +127% in 2025) and Akara/Aether enthusiasm has largely unwound, with the multiple down from the FY26-incomplete 43x to ~21.5x on FY27 $9.38 and the stock ~38% below $332.
- §Risks (#5)
    - Old: multiple compresses from ~35x NTM to 25-28x as the broader semis cycle de-rates or AI-spending narrative softens. -20-29% even with thesis intact, a narrower air pocket than the 43x base at last refresh, because FY27 consensus ($9.38) reset the forward multiple while the stock held ~$332. Optical LTM 57x is the Aug 7 FY26 print ($5.79), not the earnings the tape discounts.
    - New: multiple compresses from ~21.5x NTM to 16-18x (below the ~19x 5Y average) as the broader semis cycle de-rates or AI-spending narrative softens. -16-26% even with thesis intact, from a base where the stock has already fallen from ~$332 to ~$207 as FY27 consensus ($9.38) reset the forward multiple. LTM ~36x is the Aug 7 FY26 print ($5.79), not the earnings the tape discounts.
- §Key Metrics (Forward P/E Notes cell)
    - Old: +86% above 5Y average ~19x (NTM FY27 $9.38; LTM 57x)
    - New: +13% above 5Y average ~19x (NTM FY27 $9.38; LTM ~36x)

**Cluster 2: Stock price / market cap (spot ~$332)** · stated ~$332/share spot; downside computed from $332 → current ~$207 (~$259B market cap) · Δ -37.7%; material · material

- §Outstanding Questions (Q5 re-rate math)
    - Old: Re-rate to 28x on FY27 $9.38 = ~$263 (~21% downside from $332); 28x on LTM $5.79 = ~$162 (~51% downside).
    - New: Re-rate to 28x on FY27 $9.38 = ~$263 (~27% upside from ~$207); a reversion to the ~19x 5Y average on FY27 = ~$178 (~14% downside); 28x on LTM $5.79 = ~$162 (~22% downside).
- §Key Metrics (Market Cap Notes cell)
    - Old: Spot ~$332/share, ~1.25B shares post-split
    - New: Spot ~$207/share, ~1.25B shares post-split

**Data anomalies (not resolved by this sync):**
- EV/Revenue ~9.8x on FY26 $23.2B implies EV ~$227B, below the ~$259B market cap despite 'net cash' in the Notes; at $259B mcap the simple ratio is ~11.2x. Does not reconcile with its own parentheticals.
- FCF Yield ~2.5% on ~$4.9B trailing FCF implies ~$196B market cap; at ~$259B it is ~1.9%.
- Dividend Yield ~0.57% on $1.15B FY25 dividends implies ~$202B; at ~$259B it is ~0.44%.
- Forward P/E ~21.5x vs ~$207 / $9.38 = ~22.1x (small FMP estimate-basis gap, likely fine).
- Price of ~$207 vs spot ~$332 two sections ago is a -38% move; plausible but Mental Models text (Jul: ~$334) and Bull/Bear spot ~$140 anchors show the note has never been internally consistent on price, so verify the ~$207 with one web check before applying (BM-4).

*Agent note:* Out-of-scope stale mentions left untouched: '## Management and culture' (spot ~$332 / ~57x LTM; section not in MS-1 scope) and '## Mental Models' (~57x LTM, stock $334, fwd ~44x). Outstanding Questions Q5 cites AMAT ~32x and KLA ~30x, peer figures not refreshed here, so they are kept with a 'last stated' qualifier. The LTM ~36x is derived (~$207 / $5.79), not an FMP value; drop it if only table-sourced figures are allowed. The 16-18x risk range is an analyst re-derivation (below the ~19x 5Y average), not a sourced figure. Q5 '+184% past year' momentum stat is unrefreshable and probably stale. Also the Catalysts, Q1 and Q3 text are time-stale but not metric-stale and were skipped. Under 12 locations; none dropped.

## NOW (3 clusters, 6 locations)

**Cluster 1: Stock price / Market Cap / drawdown from peak** · stated ~$124 (~$128B), down 36% from ~$195 peak → current ~$90.58 (~$94.0B), down ~54% from ~$195 peak · Δ market cap -26.6%; drawdown 36%→~54% · material

- §Summary
    - Old: ~$124 post-split (~$128B market cap), down 36% from the July 2025 ~$195 peak
    - New: ~$90.58 post-split (~$94.0B market cap), down ~54% from the July 2025 ~$195 peak
- §Summary
    - Old: The market prices the 36% peak-drawdown as a "SaaS Reset" and AI seat-compression fear
    - New: The market prices the ~54% peak-drawdown as a 'SaaS Reset' and AI seat-compression fear
- §Key Metrics Notes (Market Cap)
    - Old: stock at ~$124, down ~36% from July 2025 ~$195 peak
    - New: stock at ~$90.58, down ~54% from July 2025 ~$195 peak

**Cluster 2: Trailing P/E (with TTM EV/Sales in same sentence)** · stated ~77x trailing P/E (and ~9.1x TTM EV/Sales; July trough ~50x / ~6.5x 'retraced') → current ~64.7x trailing P/E; ~6.5x EV/Sales · Δ P/E -16%; EV/Sales ~9.1x→~6.5x (-29%) · material

- §Summary
    - Old: trailing GAAP P/E has re-expanded to ~77x and TTM EV/Sales to ~9.1x on the $106→$124 bounce. The drawdown remains, the July trough multiples (~50x / ~6.5x) have retraced.
    - New: trailing GAAP P/E has compressed to ~64.7x and TTM EV/Sales to ~6.5x as the stock fell from $124 to ~$90.58. The drawdown has deepened: EV/Sales is back at the July trough (~6.5x) while P/E (~64.7x) still sits above the ~50x trough.
- §Key Metrics Notes (P/E)
    - Old: Trailing GAAP; re-expanded toward the 80x historical zone as TTM EPS (~$1.61) lagged the $124 bounce; no longer the ~50x trough
    - New: Trailing GAAP; compressed from ~77x as the price fell back to ~$90.58; still above the ~50x July trough and below the ~80x historical zone

**Cluster 3: EV/Revenue** · stated ~9.1x TTM; ~8.6x on FY2026 guided sub rev; 're-expanded as $106→$124 outran TTM sales' → current ~6.5x TTM · Δ -29% vs ~9.1x stated in prose (-34% vs ~9.8x prior table value) · material

- §Key Metrics Notes (EV/Revenue)
    - Old: TTM; ~8.6x on FY2026 guided ~$15.5B sub rev; multiple re-expanded as $106→$124 outran TTM sales
    - New: TTM; multiple compressed as the fall from $124 to ~$90.58 outran TTM sales growth, returning to the July trough level

**Data anomalies (not resolved by this sync):**
- P/E ~64.7x vs the Notes cell's own ~$1.61 TTM EPS: $90.58 / $1.61 = ~56x, not ~64.7x. Implied TTM EPS is ~$1.40. Either EPS changed or the P/E fetch is off; the old P/E note's EPS figure was dropped from the proposed rewrite rather than reconciled.
- July trough was ~$89 / ~$93B / ~50x P/E, yet today's ~$90.58 / ~$94.0B shows ~64.7x P/E at a near-identical price. EV/Sales (~6.5x) reconciles with the trough; P/E does not (EPS drift or fetch error).
- EV/Revenue Notes forward figure (~8.6x on FY2026 guided ~$15.5B) was not refreshed by /numbers and cannot be re-derived from the refreshed table; proposed rewrite drops it.

*Agent note:* 3 clusters, 6 locations; all within the Summary and Key Metrics Notes cells. Outstanding Questions, Business Model, Industry Context and Risks contain no stale current-state metric claims. The P/E and EV/Sales Summary sentence is a single contiguous clause, so it is listed once under the P/E cluster and covers both multiples. The log_entry's snapshot link for the sync should use the deepen-metrics-sync naming per MS-6.

## IQE (2 clusters, 9 locations)

**Cluster 1: Stock Price (and gap to ~40p analyst consensus)** · stated ~46.6p, ~16% through ~40p consensus → current ~28.1p (~£370.9M market cap), ~30% below ~40p consensus · Δ -39.7% price · material

- §Summary
    - Old: now trades at ~46.6p, ~16% through analyst consensus (~40p) and through the peer EV/Revenue band (~7.1x vs Win Semi 6.7x / Coherent 6.9x)
    - New: now trades at ~28.1p, ~30% below analyst consensus (~40p) and below the peer EV/Revenue band (Win Semi 6.7x / Coherent 6.9x)
- §Key Non-consensus Insights
    - Old: At ~46.6p, the stock has retraced only ~11% from the ~52.5p April print; the M&A premium that justified the position at 19p has not re-deflated the way it had at 38.8p, and at ~2.5x the 19p entry it is still not cheap.** EV/Revenue is ~7.1x, through Win Semiconductors (6.7x) and Coherent (6.9x). Analyst consensus remains ~40p; the stock is ~16% through it.
    - New: At ~28.1p, the stock has retraced ~46% from the ~52.5p April print and ~61% from the 72.9p June high; the M&A premium that justified the position at 19p has largely re-deflated, and at ~1.5x the 19p entry it is no longer stretched against peers.** EV/Revenue has fallen back below Win Semiconductors (6.7x) and Coherent (6.9x). Analyst consensus remains ~40p; the stock now trades ~30% below it.
- §Outstanding Questions
    - Old: At ~46.6p, a bid clearing ~60-80p now implies +29-72% upside (tighter than at 38.8p, still wider than at 52p); who has the strategic rationale AND balance sheet to pay that?
    - New: At ~28.1p, a bid clearing ~60-80p now implies +114-185% upside (wider than at 38.8p or 46.6p); with the review closed and MACOM choosing a stake over a bid, who has the strategic rationale AND balance sheet to pay that?
- §Risks
    - Old: **Valuation at ~46.6p**: Stock is ~16% through analyst consensus (~40p); at ~7.1x EV/Revenue (through Win Semi 6.7x / Coherent 6.9x; inflated by the MACOM dilution), the M&A discount that justified the position has closed rather than reopened
    - New: **Valuation at ~28.1p**: Stock is ~30% below analyst consensus (~40p) and below the Win Semi 6.7x / Coherent 6.9x EV/Revenue band (~3.8x market cap to FY2025 revenue); the discount reflects standalone and dilution risk with the M&A leg dead, rather than a reopened special-situation entry
- §Key Metrics (Notes: Stock Price)
    - Old: Up >1,000% from Nov 2025 low of 4.7p; ~16% through analyst consensus (40p)
    - New: Up ~500% from Nov 2025 low of 4.7p; ~30% below analyst consensus (40p)
- §Key Metrics (Notes: Analyst Target Range)
    - Old: Consensus ~40p; stock is ~16% through consensus
    - New: Consensus ~40p; stock is ~30% below consensus
- §Key Metrics (Notes: 52-Week Range)
    - Old: ~36% below the 72.9p June high; mid-upper range, not a high
    - New: ~61% below the 72.9p June high; lower third of the range

**Cluster 2: EV/Revenue (peer-band framing)** · stated ~7.1x EV/Revenue, ~6.4x sales (through peers) → current Not available from FMP; table cell ~5.6x is stale to the ~46p price; market cap/FY2025 revenue ~3.8x at 28.1p · Δ approx -40% (derived, not fetched) · material, internally inconsistent

- §Industry Context
    - Old: (LandMark at ~49x revenue vs IQE at ~6.4x sales / ~7.1x EV)
    - New: (LandMark at ~49x revenue vs IQE at ~3.8x sales)
- §Key Metrics (Notes: EV/Revenue)
    - Old: Through peer band (Win Semi 6.7x, Coherent 6.9x); was 2.3x at 19p
    - New: Below peer band (Win Semi 6.7x, Coherent 6.9x); was 2.3x at 19p; cell not refreshed at 28.1p (FMP field null)

**Data anomalies (not resolved by this sync):**
- Stock Price cell shows '$28.10' but the figure is pence (28.1p); x ~1,330M shares = ~£374M, reconciles with the £370.9M market cap, so only the currency symbol is wrong.
- EV/Revenue cell ~5.6x (Value, unrefreshed) dates from ~46p; at 28.1p, (370.9 + 70 net debt - 15.6 cash) / 97.3 = ~4.4x. Table Value is stale; prose 7.1x vs table 5.6x already disagreed before today.
- -40% price move since the 46.6p Aug-16 sync with no thesis news; ~28.1p is below the ~40p consensus and 19.8p raise price is the next reference. Verify via web before trusting.
- Other-ticker inconsistency (not edited): LandMark ~49x revenue in Industry Context vs ~79x in Insights and Bull Case ($4.77B / ~$60M = ~79x).
- Management and culture and Mental Models sections still cite ~46.6p / ~7.1x EV/R; out of scope, left unchanged.

*Agent note:* 9 locations in 2 clusters; Summary and Insights sentences carry both price and EV/Revenue claims and are filed under the price cluster to avoid overlapping anchors. EV/Revenue prose figures replaced with qualitative 'below peer band' plus market cap/FY2025 revenue (~3.8x, derived from the table) because FMP has no live EV/Revenue; the 'bid' and 'M&A discount' qualifiers were re-derived given the review concluded 2026-04-27. Thesis conviction (medium) and Bull/Bear anchors untouched; consider /status review given price now below consensus.

## MRVL (2 clusters, 5 locations)

**Cluster 1: Market Cap / price framing** · stated $222.02 (Aug 14), ~$194B cap, -33% off $329.88 peak → current ~$153.67, ~$135B cap, about -53% off peak, below the $163.40 Jul 29 trough · Δ -30.4% (cap), material · material

- §Summary
    - Old: At $222.02 (Aug 14 close, ~$194B cap) MRVL is -33% off its June 22 peak of $329.88 after a complete derate round-trip:
    - New: At ~$153.67 (2 Dec, ~$135B cap) MRVL is -53% off its June 22 peak of $329.88 and below the $163.40 Jul 29 trough, after a derate round-trip whose August retrace has not held:
- §Outstanding Questions (#10)
    - Old: At ~$194B cap (Aug reference) Marvell cannot match that on similar terms
    - New: At ~$135B cap (2 Dec, down from ~$194B at the August reference) Marvell is even less able to match that on similar terms
- §Key Metrics Notes (Market Cap)
    - Old: $188.30 Jul 16 2026 close; -8.7% on the day, -43% off $329.88 peak (Jun 22)
    - New: ~$153.67 live (2 Dec 2026), -53% off $329.88 peak (Jun 22); below the $163.40 Jul 29 trough

**Cluster 2: Forward P/E** · stated 55x FY27E / 36x FY28E at $222.02 (EPS $4.05/$6.24) → current 36.07x (consensus, 29 analysts FY28) at ~$153.67 · Δ ~0% on FY28E multiple, but price -31% so implied EPS base changed; FY27E 55x unsourced · internally inconsistent

- §Summary
    - Old: The August rally has un-priced the July derate: 55x FY27E / 36x FY28E on consensus EPS of $4.05/$6.24, back at the Jul-9 euphoria forward multiple (54x), with consensus FY28 revenue ($16.7B) now ~1% above management's $16.5B target.
    - New: The August rally has been given back: the refreshed forward P/E is ~36x (consensus, 29 analysts, FY28), the same multiple the August print showed at $222.02, so a 31% price decline coincided with lower consensus EPS rather than a cheaper multiple; the 55x FY27E and $4.05/$6.24 EPS pair is therefore superseded, and the Jul-9 euphoria comparison (54x) no longer describes the stock.
- §Risks (#6)
    - Old: The August rally re-rated the stock to 55x FY27E / 36x FY28E with consensus FY28 revenue ($16.7B) ~1% above the management target: zero cushion for a custom pushout or GM miss, and the July derate's discount is gone: euphoria premium partially rebuilt, execution premium fully intact.
    - New: At ~$153.67 the stock is -53% off the peak, but the refreshed forward P/E is still ~36x (consensus, 29 analysts, FY28): the price decline has been matched by lower consensus EPS rather than a cheaper multiple, so the cushion against a custom pushout or GM miss that the Aug 14 read lacked has not been rebuilt, and the execution premium remains fully intact.

**Data anomalies (not resolved by this sync):**
- Key Metrics EV/Revenue 24.0x is irreconcilable with its own Notes parenthetical: EV $166B / TTM revenue $8.7B = ~19.1x (row was a fetch_gap, so value is likely stale/carried).
- Notes EV $166B vs refreshed market cap ~$135B implies ~$31B net debt, which looks wrong for MRVL (EV likely stale from an earlier higher cap).
- Forward P/E 36.07x at ~$153.67 equals the 36x FY28E shown at $222.02 despite a -31% price move; implies consensus FY28 EPS fell from $6.24 to ~$4.26, or the FMP figure uses a different EPS basis. Verify before trusting.
- Revenue Growth Notes say FY28 outlook is now ~$18B (27 Aug call), while Summary still cites management's $16.5B target and consensus $16.7B (left unedited: not a refreshed Tier-1 metric).

*Agent note:* Live price ~$153.67 sourced from the refresh result's summary_stale.live, not from a table Value cell (the table has no price row). Summary sentence 'Medium conviction: the froth leg the derate had cleared is partially rebuilt' depends on the old price framing and was left unedited; consider re-deriving. Risk #9 and Industry Context #6 mention '-33% by Aug 14' as dated historical retrace and were left. Summary Damnang Aug 20 comparison ($222.02 / 55x FY27E) left as a dated historical reference. Fewer than 12 locations; nothing dropped.

## KLA (2 clusters, 15 locations)

**Cluster 1: Market Cap / Stock Price (and dependent %-of-cap ratios)** · stated $204 / ~$266B (also $204/share in Notes; service 18-21% of cap; buyback 2.6% of cap) → current ~$152.66 / ~$198.9B (Key Metrics Value cell; price from refresh result) · Δ -25% (price and cap); %-of-cap ratios re-derived: buyback ~3.5%, service $47-56B ~24-28% · material

- §Summary
    - Old: The stock is $204 / $266B after the Jun 12 10-for-1: 55x LTM / 55x NTM, 37x FY27E $5.48, and the 30-36x "quality-cheap vs Visa/Moody's" inversion does not hold on delivered earnings; residual cheapness is only the street's +49% FY27 EPS step-up.
    - New: The stock is ~$153 / ~$199B after the Jun 12 10-for-1: ~41x LTM / ~41x NTM, ~28x FY27E $5.48, so the 30-36x "quality-cheap vs Visa/Moody's" inversion still does not hold on delivered earnings, and the cheapness that has returned sits only in FY27E, where the street's +49% EPS step-up has to land to put the stock below that band.
- §Summary
    - Old: ~18-21% of cap, not the $80-100B / 35-40% the April mix implied
    - New: ~24-28% of cap, still short of the $80-100B / 35-40% the April mix implied
- §Summary
    - Old: $7B buyback authorization (~2.6% of cap)
    - New: $7B buyback authorization (~3.5% of cap)
- §Key Non-consensus Insights
    - Old: ~18-21% of the $266B cap, not the $80-100B / 35-40% the April 30-35% mix implied.**
    - New: ~24-28% of the ~$199B cap, still short of the $80-100B / 35-40% the April 30-35% mix implied.**
- §Key Non-consensus Insights
    - Old: $7B buyback authorization is ~2.6% of the $266B cap.
    - New: $7B buyback authorization is ~3.5% of the ~$199B cap.
- §Outstanding Questions
    - Old: Buyback authorization size = ~2.6% of the $266B cap.
    - New: Buyback authorization size = ~3.5% of the ~$199B cap.
- §Key Metrics (Notes cell, Market Cap row)
    - Old: 2026-08-15; ~$204/share post 10:1 (Jun 12); 1.31B sh
    - New: 2026-12-02; ~$153/share post 10:1 (Jun 12); 1.31B sh
- §Key Metrics (Notes cell, FCF Yield row)
    - Old: $3.77B FY26 FCF / $266B market cap
    - New: $3.77B FY26 FCF / ~$199B market cap
- §Key Metrics (Notes cell, Buyback Authorization row)
    - Old: Mar 2026 announcement; ~2.6% of $266B cap
    - New: Mar 2026 announcement; ~3.5% of ~$199B cap

**Cluster 2: Trailing/Forward P/E (LTM, NTM, FY27E)** · stated 55x LTM / 55x NTM / 37x FY27E (Value cell Forward P/E still ~54.9x, custom-skipped) → current ~41x LTM / ~41x NTM / ~28x FY27E (derived: ~$152.66 / $3.68, / ~$3.72 NTM implied, / $5.48; not in refreshed table) · Δ ~-25% · material, internally inconsistent

- §Key Non-consensus Insights
    - Old: now at 55x LTM, that wrapper is fully paid for.
    - New: at ~41x LTM, still a premium to the 25-30x service comp set, that wrapper remains paid for.
- §Key Non-consensus Insights
    - Old: at 55x LTM / 55x NTM KLA is expensive even vs Visa/Moody's/Roper at 30-40x; the quality-comp case now lives only at 37x FY27E.**
    - New: at ~41x LTM / ~41x NTM KLA is still above Visa/Moody's/Roper at 30-40x; the quality-comp case lives at ~28x FY27E.**
- §Key Non-consensus Insights
    - Old: but 55x LTM already is that gap.
    - New: but ~41x LTM already is that gap.
- §Key Non-consensus Insights
    - Old: On FY27E $5.48 the stock is 37x, inside the original 30-36x band only if that +49% EPS step-up lands.
    - New: On FY27E $5.48 the stock is ~28x, below the original 30-36x band, but only if that +49% EPS step-up lands.
- §Risks
    - Old: could compress KLA from 55x LTM / 37x FY27E toward 24-28x even on flat estimates, a -25% to -50% multiple-only drawdown depending on which EPS base the market uses, not the -20% the 30-36x starting point implied.
    - New: could compress KLA from ~41x LTM / ~28x FY27E toward 24-28x even on flat estimates, a -32% to -41% multiple-only drawdown on LTM EPS but only 0% to -14% on FY27E, so the downside now depends on whether the market holds trailing or forward earnings as the base, not the -20% the 30-36x starting point implied.
- §Key Metrics (Notes cell, Forward P/E row)
    - Old: LTM 55.3x on $3.68; NTM 54.9x; FY27E ~37x on $5.48
    - New: LTM ~41.5x on $3.68; NTM ~41x; FY27E ~28x on $5.48

**Data anomalies (not resolved by this sync):**
- Key Metrics Value cells for Enterprise Value (~$270.6B), EV/Revenue (~19.9x, both rows) and Forward P/E (~54.9x) were custom-skipped and still reflect the old ~$266B cap; implied EV from live cap is ~$203B (~$198.9B + ~$4.5B net debt) and EV/Revenue ~15x. Value cells need /numbers or manual refresh; the Forward P/E Notes edit above will disagree with its own Value cell until then.
- Market Cap row Notes said ~$204/share x 1.31B sh = ~$267B, irreconcilable with the refreshed ~$198.9B Value (which implies ~$152/share); this is the genuine ~25% move (the live ~$152.66 comes from the refresh result, not verified by web search here).
- Derived multiples (~41x LTM, ~41x NTM, ~28x FY27E) and %-of-cap figures (~3.5%, ~24-28%) are my arithmetic from ~$152.66, $3.68, ~$3.72 implied NTM EPS, $5.48 and ~$198.9B; none appear in the refreshed table.
- Industry Context states op margin 41.7% TTM and GM 61.3% while Key Metrics shows 42.64% and 61.47%; small (<5%) delta, not proposed for edit.
- Management and culture section (not in the MS-1 scope list) cites 55x LTM and a $198.95 Aug 11 sale price; left untouched.

*Agent note:* Scanned lines 1-259 and the Risks bullets through line 238 in full; the remaining ~445 lines (Related Research, Legacy Callouts, Log) are out of scope and were not read. 15 locations total across 2 clusters, which exceeds the 12-location cap; the stated total counts Key Metrics Notes cells. Summary_stale flag confirmed (Summary price/cap about 25% above live). No callout text was edited; the two OQ3 dated sub-bullets and the 2026-10-15 Industry Context block contain no stale metrics.

## META (4 clusters, 9 locations)

**Cluster 1: Forward P/E** · stated ~18x → current ~22.3x (Tier 1, Key Metrics Value cell) · Δ +24% · material

- §Summary
    - Old: ~18x forward P/E, cheapest Magnificent 7 name, ~12% below the July $669 print
    - New: ~22x forward P/E, still the cheapest Magnificent 7 name per the refreshed table, ~3% below the July $669 print after the rebound to $647.97
- §Key Non-consensus Insights
    - Old: the forward multiple is **~18x, cheaper than the 21x this insight originally called an anomaly, now also cheaper than the July ~20x table**, even as Meta takes the #1 position. The Q2 derate is the capex-floor raise + $784M FCF, not a break in the share-gain tape.
    - New: the forward multiple is **~22x, back above the 21x this insight originally called an anomaly and the July ~20x table**, even as Meta takes the #1 position. The Q2 derate is the capex-floor raise + $784M FCF, partly retraced by the rebound to $647.97, and not a break in the share-gain tape.
- §Outstanding Questions
    - Old: Is Meta's ~18x forward P/E a genuine value opportunity or a rational discount for governance risk?
    - New: Is Meta's ~22x forward P/E a genuine value opportunity or a rational discount for governance risk?

**Cluster 2: Stock Price / price framing** · stated -12% vs July $669 print; -26% vs ATH $796 → current $647.97 (Tier 1), i.e. -3% vs $669 and -19% vs $796 · Δ +13.5% from prior refresh ($570.86) · material

- §Key Metrics (Notes cell, Stock Price row)
    - Old: Down ~26% from ATH $796 (Aug 2025); −12% since the July $669 print
    - New: Down ~19% from ATH $796 (Aug 2025); −3% since the July $669 print

**Cluster 3: Operating Margin (TTM)** · stated 38.1% TTM (38% plateau) → current 32.9% TTM (Tier 1) · Δ -13.6% · material, internally inconsistent

- §Summary
    - Old: TTM operating margin is **38.1%**, and Q2 headline margin was 31%
    - New: TTM operating margin is **32.9%** (FY2025 41.4%), and Q2 headline margin was 31%
- §Outstanding Questions
    - Old: The compression is no longer prospective: TTM operating margin is **38.1%** (FY2025 41.4%, FY2024 42.2%)
    - New: The compression is no longer prospective: TTM operating margin is **32.9%** (FY2025 41.4%, FY2024 42.2%)
- §Outstanding Questions
    - Old: or whether 38% TTM is the new plateau.
    - New: or whether 33% TTM is the new plateau.
- §Risks
    - Old: depreciation drag is live (TTM op margin 38.1%, −330bps vs FY2025) and can still widen 200-400bps over 3-5 years
    - New: depreciation drag is live (TTM op margin 32.9%, −850bps vs FY2025, including Q2's $3.6B legal + severance) and can still widen 200-400bps over 3-5 years

**Cluster 4: Market Cap** · stated $1.50T → current ~$1.66T (Tier 1) · Δ +10.7% · material

- §Risks
    - Old: (~1% of the $1.50T market cap)
    - New: (~1% of the $1.66T market cap)

**Data anomalies (not resolved by this sync):**
- Forward P/E Value ~22.3x does not reconcile with its own Notes cell: $589.85 / FY2026E EPS $32.00 = 18.4x, and the refreshed $647.97 / $32.00 = 20.2x. The Notes cell price ($589.85) is stale and was not edited because the right multiple is unresolved; the 22.3x used for the Forward P/E cluster may itself be wrong (true figure could be ~18-20x), so confirm before applying.
- P/E (TTM) ~27.0x vs EPS (TTM) $26.91 implies $647.97 / 26.91 = 24.1x; the refresh left it unchanged (FMP gap), so the Value cell is stale relative to the new price.
- Operating Margin 32.9% TTM vs prose 38.1% TTM: the 38.1% (and -330bps vs FY2025) is internally consistent with FY2025 41.4%, while 32.9% implies -850bps; check that the 32.9% is a genuine TTM figure and not a Q2-weighted or bad fetch before applying the Operating Margin cluster.
- Management and culture section (out of MS-1 scope) also carries ~18x; not edited.

*Agent note:* 4 clusters, 9 locations, all within the 12 cap. Gross margin (~82% in prose vs 81.0% table, TTM 81.8%) dropped as below threshold. FCF yield and EV/Revenue are not stated as current facts in in-scope prose (custom_skipped, no prose mentions). Forward P/E and Operating Margin clusters depend on Value cells flagged under anomalies and should be verified before apply.

## NFLX (3 clusters, 3 locations)

**Cluster 1: Stock Price / Market Cap / Forward P/E (Summary opening framing, single sentence carrying all three)** · stated ~$78 / ~$325B / ~22x fwd P/E; ~26% de-rate from ~$106 → current $61.02 / ~$251B / ~17.0x fwd P/E; ~42% below ~$106 · Δ price -21.8%, market cap -22.8%, fwd P/E -22.7% (all material; below 25% Summary-stale flag but above metric thresholds) · material

- §Summary
    - Old: At ~$78 post-split (~$325B market cap, ~22x forward P/E), the ~26% de-rate from ~$106 (a bounce from the July ~$73 print, not a re-rate) has cheapened the same three-engine model
    - New: At ~$61 post-split (~$251B market cap, ~17x forward P/E), the ~42% de-rate from ~$106 (through the July ~$73 print, so the compression has extended rather than bounced) has cheapened the same three-engine model

**Cluster 2: Forward P/E** · stated ~22x (Risks #5) → current ~17.0x · Δ -22.7% (material) · material

- §Risks
    - Old: the ~32x→~22x forward P/E de-rate has already delivered much of this correction; at ~22x, further downside requires a genuine miss on margin expansion or 11%+ revenue growth rather than the premium-multiple unwind the thesis feared.
    - New: the ~32x→~17x forward P/E de-rate has already delivered most of this correction; at ~17x (against a media industry median of 13.7x), further downside requires a genuine miss on margin expansion or 11%+ revenue growth rather than the premium-multiple unwind the thesis feared.

**Cluster 3: Market Cap** · stated ~$325B (Key Metrics FCF Yield Notes cell) → current ~$251B · Δ -22.8% (material) · material

- §Key Metrics (Notes cell, FCF Yield row)
    - Old: On ~$325B market cap
    - New: On ~$251B market cap

**Data anomalies (not resolved by this sync):**
- EV/Revenue (FY2026E) ~8.7x on $51.2B implies EV ~$445B, irreconcilable with refreshed ~$251B market cap (implies ~4.9-5.2x); row is custom/skipped by /numbers and is stale, left untouched (Value column is /numbers-owned).
- FCF Yield Value ~4.5% on ~$251B implies ~$11.3B FCF vs FY2025 FCF ~$8B in the same table (closer to the ~$11B FY2026 guide); basis (TTM vs guide) unclear.
- Summary and Mental Models both lack the refreshed $61 anchor; Summary '~$106' origin figure retained as historical reference.

*Agent note:* Three clusters, 3 locations across Summary, Risks and Key Metrics Notes. Summary is one sentence carrying price, market cap and forward P/E, so I returned it once, under a combined cluster. No other in-scope sections (Insights, Outstanding Questions, Business Model, Industry Context) state current valuation figures. I could not read the /numbers Step 5 threshold table directly, so I judged materiality at about -22% on each metric. FCF Yield Value cell (~4.5%) is not touched.

## NET (3 clusters, 6 locations)

**Cluster 1: Stock Price** · stated ~$285 (Summary); ~$316 (Risks #1); $284.65 Aug 26 close (Key Metrics Notes) → current $332.64 · Δ +16.7% vs ~$285 (+5.3% vs ~$316) · internally inconsistent

- §Summary
    - Old: At ~$285 (~$101B market cap, ~40x trailing / ~35x forward sales, after a $330.83 peak on Aug 13 unwound fully over the following eight sessions), a reverse DCF requires 25-30% revenue CAGR for 5-7 years while roughly doubling FCF margins from ~15% (TTM) toward the 30%+ management now targets, and the +55% re-rating from the ~$183/$65B level the thesis was written at has widened that already-demanding gap even after the August give-back.
    - New: At ~$333 (~$119B market cap, ~47x trailing / ~42x forward sales, now above the $330.83 peak of Aug 13 that had unwound fully over the following eight sessions), a reverse DCF struck at the ~$285 level required 25-30% revenue CAGR for 5-7 years while roughly doubling FCF margins from ~15% (TTM) toward the 30%+ management now targets, and the +82% re-rating from the ~$183/$65B level the thesis was written at has raised that already-demanding bar further, with the August give-back fully reversed.
- §Risks
    - Old: the gap to ~$316 is an even wider narrative premium than at the ~$183 the thesis flagged
    - New: the gap to ~$333 is a still wider narrative premium than at the ~$183 the thesis flagged
- §Key Metrics (Notes cell, Stock Price row)
    - Old: Aug 26 2026 close $284.65 [FMP]; peaked $330.83 Aug 13; 52wk $158.83-$332.22; ~$197 at 2025 year-end
    - New: Above the $330.83 Aug 13 peak and the prior 52wk high of $332.22; $284.65 at the Aug 26 close [FMP]; prior 52wk range $158.83-$332.22; ~$197 at 2025 year-end

**Cluster 2: Market Cap** · stated ~$101B (Summary, Insights); ~$112B / -14% from peak (Key Metrics Notes) → current ~$119.2B · Δ +18.0% vs ~$101B · internally inconsistent

- §Key Non-consensus Insights
    - Old: against a ~$101B market cap
    - New: against a ~$119B market cap
- §Key Metrics (Notes cell, Market Cap row)
    - Old: Down from ~$112B at the Aug 15 refresh; -14% from the Aug 13 peak on software-complex de-rating + convert dilution read-through
    - New: Up from ~$112B at the Aug 15 refresh and ~$101B at the Aug 26 close; now above the Aug 13 peak level, so the software-complex de-rating and convert dilution read-through have fully reversed

**Cluster 3: Forward / Trailing P/S (market-cap basis)** · stated ~40x trailing / ~35x forward (Summary); ~39x forward (Risks #1) → current ~47x trailing / ~42x forward (derived: $119.2B market cap scaled against the 40.2x TTM and $2.87B guide; the table's own multiple rows were custom-skipped and still read ~40x / ~35x) · Δ +17.5% trailing; ~+20% forward · internally inconsistent

- §Risks
    - Old: ~39x forward P/S (on the raised $2.87B guide) embeds years of exceptional execution
    - New: ~42x forward P/S (on the raised $2.87B guide) embeds years of exceptional execution

**Data anomalies (not resolved by this sync):**
- Key Metrics table is internally inconsistent after refresh: Market Cap value ~$119.2B, but EV/Revenue (Forward) ~35x (EV ~$102.9B) and Trailing P/S ~40x (40.2x TTM) are custom-skipped and still reflect the ~$101B market cap. At $119.2B the implied multiples are ~42x forward and ~47x trailing. The multiples in the proposed text are derived by scaling, not fetched. Consider a manual refresh of those two Value cells.
- Price delta mismatch: the log cites Stock Price $275.23 to $332.64 (+20.9%), but the prose cites ~$285 (+16.7%). The ~$285 figure matches the Aug 26 close $284.65, not the table's prior Value.
- ## Management and culture (out of scope) states ~$316 / ~$112B / ~45x trailing, and Risks #1 states ~$316. These are a third and fourth price vintage in the note, left unedited in Management and culture.
- FCF Margin Value ~11.9% (fetch_gap, not refreshed) conflicts with prose ~15% TTM in Summary, Outstanding Questions and Business Model. Not edited because the refresh did not supply a new FCF figure.
- The new price $332.64 exceeds the Notes-cell 52wk high of $332.22 and the $330.83 Aug 13 peak. The 52wk low $158.83 may have rolled out of the window, so it is retained only as a 'prior range' label.

*Agent note:* Only 5 locations across 3 clusters; none is material on delta alone (all below the 25% threshold), all are flagged for internal inconsistency across Summary, Risks, Management and culture and the Key Metrics Notes cells. The Summary rewrite also re-derives the 'unwound fully' and 're-rating widened the gap' qualifiers; the +82% re-rating is $332.64/$183 and the ~$119B vs $65B base. Nothing outside the refreshed table was used except the scaling-derived multiples noted in anomalies.

## NBIS (1 clusters, 3 locations)

**Cluster 1: Market Cap** · stated ~$59B (cap / capitalisation) → current ~$24.9B (Tier 1, refreshed Key Metrics Value cell; prior cell mark ~$19.4B) · Δ -57.8% vs stated ~$59B · material, internally inconsistent

- §Key Non-consensus Insights (#3)
    - Old: against a ~$59B capitalisation
    - New: against a ~$24.9B market capitalisation, so the headline marks alone equal roughly 30% of the equity value
- §Business Model & Product Description
    - Old: supporting a ~$59B cap, which is the structural reason to hold NBIS over CRWV inside an identical demand thesis
    - New: supporting a ~$24.9B market cap (cash plus book-value stakes of roughly $9.6B is about 39% of it), which strengthens the structural reason to hold NBIS over CRWV inside an identical demand thesis
- §Key Metrics (Market Cap Notes cell)
    - Old: 25 Aug 2026; Live Portfolio ~$216 (30 Aug); 52-wk high $299.86 (22 Jun); −22% from the 14 Aug post-Q2 high on the $5.75B convert; EV/Revenue rows below still on the pre-selloff base, refresh via /numbers
    - New: 2 Dec 2026 refresh, up from ~$19.4B on the prior mark; 52-wk high $299.86 (22 Jun); EV/Revenue rows below still on the pre-selloff base, as the 2 Dec refresh returned no FMP EV/Revenue field

**Data anomalies (not resolved by this sync):**
- Market Cap ~$24.9B (Value) vs ~$19.4B prior cell: the prior cell was already inconsistent with the ~$59B cap in prose and the ~$62B EV at $209 x 356M (that arithmetic gives ~$74B); the +28.2% move is a Value-cell mark change, not a genuine rally (stock ~$81 on 20 Nov per OQ#6). Verify by web search before trusting.
- Revenue Growth Value cell +4.8% YoY is irreconcilable with its own Notes and the Q3 print (+571% y/y, revenue $980.8M); likely a bad fetch (not part of this refresh's material list).
- EV/Revenue ~43.7x Value cell (unrefreshed, fetch gap) disagrees with prose ~120x trailing / ~110x trailing / ~2.8x CRWV; left alone because no fresh value exists.
- FCF Yield -49.9% implies ~-$12B FCF on $24.9B cap, vs ~$27B FY26 capex; Notes cell still cites the stale $20-25B capex frame (not a tracked metric, left alone).

*Agent note:* Only the Market Cap cluster survives (3 locations). FCF Yield (-64.0% to -49.9%) is not quoted in any in-scope prose; no cluster. EV/Revenue not refreshed (fetch gap), so no cluster. OQ#6 and Industry Context cite '~$62B if-converted EV at $209', an EV model anchor (the Key Metrics EV row is a fixed model-close row), not touched. Stale price-vs-target framing in Risks #7 and Sell-side Notes flagged for a manual pass or a price refresh.

## VRT (1 clusters, 1 locations)

**Cluster 1: Market Cap (as embedded in FCF Yield Notes cell)** · stated $117.6B cap (July 2026 figure) → current ~$78.0B · Δ -33.7% · material, internally inconsistent

- §Key Metrics (Notes cell, FCF Yield row)
    - Old: ~$2.1B FCF on $117.6B cap; working capital drag from backlog
    - New: ~$3.1B FCF implied by the 4.0% yield on the $78.0B cap (the earlier ~$2.1B figure was struck against the $117.6B cap); working capital drag from backlog

**Data anomalies (not resolved by this sync):**
- Market Cap row Notes cell quotes 'At $258.73 (Apr 2026)'; at ~382M shares that price implies ~$99B, not the refreshed ~$78.0B (implied price ~$204). Dated parenthetical left unedited because no current price was refreshed (Stock Price not in /numbers output); needs a price check.
- FCF Yield ~4.0% on ~$78.0B cap implies ~$3.1B FCF, versus the ~$2.1B stated in the Notes cell (which fits the 1.8% yield from July on $117.6B). Either FCF TTM jumped ~50% or the yield fetch is off. The proposed rewrite uses the yield-implied $3.1B and flags it as derived; verify FCF source before applying.
- Market cap path in Log is volatile: $97.8B (Sep 24), $73.3B (Nov 19), ~$62.4B (prior cell), now ~$78.0B (+25.1% in one refresh). Large swing warrants one web check to confirm it is real.
- Summary and Key Metrics rows still carry ~43x 2026E P/E, '+336% TTM', 'Down 17% from ATH' and EV/Revenue ~8.7x, all anchored to the ~$258 price and now inconsistent with a $78.0B cap. These were not refreshed (custom_skipped), so not edited; Summary P/E claim is a likely stale-price cluster once a current price/P/E is established.

*Agent note:* Only one in-scope location is stale against the two refreshed metrics. Prose in Summary, Insights, Questions, Industry Context and Risks never states market cap or FCF yield directly (the ~43x P/E in Summary was not refreshed, so it is out of the Tier-1 set). Market Cap row Notes price anchor flagged as an anomaly rather than edited.

## PANW (3 clusters, 5 locations)

**Cluster 1: Market Cap (incl. Summary forward EV/Revenue clause)** · stated ~$313B (Summary, Notes cells); fwd EV/Revenue ~27.4x → current ~$326B (Value cell); EV/Revenue ~28.4x · Δ +4.2% cap / +3.6% multiple (below threshold, kept for internal inconsistency vs Value cell) · internally inconsistent

- §Summary
    - Old: At ~$313B market cap (~27.4x forward EV/Revenue, ~102x forward non-GAAP P/E, up ~170% from the ~$116B this thesis was priced off)
    - New: At ~$326B market cap (~28.4x forward EV/Revenue, ~102x forward non-GAAP P/E, up ~180% from the ~$116B this thesis was priced off)
- §Key Metrics Notes (Market Cap row)
    - Old: $313B market cap (~$384/sh), up ~170% from the $116B / ~$163 thesis-creation anchor and +41% from the July-12 $222B refresh. Per-share price isn't a tracked row here
    - New: Up ~180% from the $116B / ~$163 thesis-creation anchor and +47% from the July-12 $222B refresh; the ~$384/sh mark dates from the 16 Aug refresh and per-share price isn't a tracked row here
- §Key Metrics Notes (FCF Yield row)
    - Old: ~$4.3B TTM FCF / $313B market cap (~1.4% yield): yield compressed on the $222B→$313B re-rate, not an FCF miss
    - New: ~$4.3B TTM FCF / $326B market cap (~1.3% yield): yield compressed on the $222B→$326B re-rate, not an FCF miss

**Cluster 2: EV/Revenue** · stated EV $313B on $11.42B guided revenue; TTM EV/S 29.5x → current ~28.4x (EV $326.5B / FY26 rev $11.48B) · Δ Notes cell basis stale; 28.4x Value cell vs Notes EV $313B inconsistent · internally inconsistent

- §Key Metrics Notes (EV/Revenue row)
    - Old: On $11.42B FY2026 guided revenue (FQ3 raise); EV $313B ≈ market cap (net cash: the "CyberArk acquisition debt" EV lift is gone). TTM EV/S 29.5x
    - New: On $11.48B FY2026 revenue; EV $326.5B ≈ market cap (net cash: the "CyberArk acquisition debt" EV lift is gone)

**Cluster 3: Operating Margin** · stated Notes cite FMP GAAP TTM 9.65% / 9.7% and a 21pp gap → current 3.9% (Value cell, 26 Nov refresh) · Δ -5.75pp (9.65%→3.9%); Notes contradict own Value cell · material, internally inconsistent

- §Key Metrics Notes (Operating Margin row)
    - Old: Value is FMP GAAP TTM (9.65%), not non-GAAP: cell left as labeled; FQ3 FY26 non-GAAP op-margin guide is 28.9-29.2%. Do not read 9.7% as a 21pp collapse
    - New: Value is FMP GAAP TTM (3.9%), not non-GAAP: cell left as labeled; FQ3 FY26 non-GAAP op-margin guide is 28.9-29.2%. Do not read 3.9% as a ~25pp collapse

**Data anomalies (not resolved by this sync):**
- Operating Margin: Value cell 3.9% vs Notes 9.65% (stale after the 11-26 refresh); 3.9% GAAP TTM vs 28.9-29.2% non-GAAP guide is a ~25pp gap, label (GAAP TTM) assumed from prior Notes, verify the FMP field.
- Per-share price (~$384) is not refreshed; ~326B implies roughly $400/sh by scaling, but unsourced so not written. Forward non-GAAP P/E (~102x) left unchanged (custom-skipped row, ~+4% implied, below threshold); Outstanding Questions and Risks mentions of ~102x also left.
- Revenue Growth Notes still cite '+24% / $11.42B' FQ3 guide vs refreshed FY26 rev $11.48B (+24.5%); dated guidance reference, below threshold, left alone.
- Table Value cell EV/Revenue ~28.4x is based on FY26 revenue (trailing/current-year), while Summary labels the same multiple 'forward'; label mismatch pre-existing.

*Agent note:* Detection-only; no files modified. 3 clusters, 5 locations; all other in-scope mentions (P/E ~102x/~96x, 15% organic, NGS ARR) are below threshold or are dated/historical facts. Market cap and EV/Revenue clusters are below materiality thresholds and included only because Notes cells and Summary disagree with the refreshed Value cells.

## NVDA (1 clusters, 1 locations)

**Cluster 1: Forward P/E** · stated ~25x → current ~16.3x (Tier 1, Key Metrics Value cell) · Δ -35% (material) · material

- §Risks
    - Old: ~25x forward P/E on ~$394B FY2027 consensus revenue (+82%) embeds a further ~43% ramp to ~$564B FY2028 consensus; any deceleration compresses the multiple sharply in a cyclical semiconductor industry
    - New: ~16x forward P/E on ~$394B FY2027 consensus revenue (+82%) embeds a further ~43% ramp to ~$564B FY2028 consensus; the multiple has already compressed from ~25x, so the premium at risk is thinner, but any deceleration still compresses it further in a cyclical semiconductor industry

**Data anomalies (not resolved by this sync):**
- Key Metrics FCF Yield Notes cell reads '$96.7B / $5.1T market cap' with Value ~3.9%: $96.7B / $5.1T is ~1.9%, and $96.7B / $3.78T is ~2.6%, so neither reconciles to 3.9% (a ~3.9% yield implies ~$147B TTM FCF at $3.78T). The Notes basis ($5.1T, FY2026 FCF) is stale versus current ~$3.78T market cap; left unedited because the correct TTM FCF numerator cannot be sourced from the refreshed table.
- Stock Price Value cell ~$156.67 is annotated '13 Nov 2026 [1x: 24/7 Wall St]; -30% in a month', but the refreshed price is a 2 Dec figure and the Summary records $165.05 after the 23 Nov Huang reinstatement; the date label in the Notes cell is stale (Value/Notes label owned by /numbers).
- Forward P/E ~16.3x (Value cell) is below the ~25x stated in Risks, Bear Case and Management and culture; the refresh log lists only 3 material rows and omitted Forward P/E, so the staleness of the ~25x figure was not flagged by /numbers.

*Agent note:* Only one in-scope location is stale. Summary 'At ~$160 (13 Nov 2026...)' is a dated point-in-time snapshot within ~2% of $156.67 (below threshold, and it carries its own date), so it is untouched. No in-scope mentions of EV/Revenue, EV/EBITDA or trailing P/E were found outside the Key Metrics table. The Key Metrics Notes cell for FCF Yield is stale but flagged as an anomaly rather than edited. Thesis file is large (~442KB); I read Summary, Insights, Questions and Key Metrics fully and grep-scanned Business Model, Industry Context and Risks for valuation terms.

## PINS (2 clusters, 5 locations)

**Cluster 1: FCF Yield** · stated ~9.4% → current ~11.8% · Δ +2.4pp · material, internally inconsistent

- §Summary
    - Old: $1.28B TTM FCF (~9.4% yield)
    - New: $1.28B TTM FCF (~11.8% yield)
- §Industry Context (Asymmetric outcome distribution)
    - Old: bounded downside at FCF yield ~9.4% + $3.5B buyback floor
    - New: bounded downside at FCF yield ~11.8% + $3.5B buyback floor (now ~33% of market cap)
- §Key Metrics Notes (FCF Yield row)
    - Old: $1.28B TTM / $13.6B; FMP 10.4% overstates (H1 labeled as Q2)
    - New: $1.28B TTM against the refreshed ~$10.7B market cap; the earlier FMP 10.4% comparison (H1 labeled as Q2) predates the refresh

**Cluster 2: Market Cap** · stated ~$13.6B (via $24.06 x 565.5M) / 26% buyback coverage → current ~$10.7B · Δ -21% · material, internally inconsistent

- §Key Metrics Notes (Market Cap row)
    - Old: At ~$24.06 × 565.5M shares (8-K 6/30); FMP quote $15.3B still on pre-buyback share count
    - New: FMP quote; ~$24.06 × 565.5M shares (8-K 6/30) gives ~$13.6B, so the quoted price or the share count needs reconciling against the ~$10.7B figure
- §Key Metrics Notes (Buyback Authorization row)
    - Old: ~26% of market cap; $2.0B executed YTD at $18.17 avg
    - New: ~33% of market cap; $2.0B executed YTD at $18.17 avg

**Data anomalies (not resolved by this sync):**
- Market Cap ~$10.7B does not reconcile with its own Notes parenthetical: ~$24.06 x 565.5M shares = ~$13.6B. Implied price at $10.7B is ~$18.9, so either the FMP market cap is bad or the stock fell ~21% and the ~$24.06 price (Summary, Outstanding Questions, Management and culture) and ~11.9x forward P/E are stale. Verify via web search before accepting.
- FCF Yield ~11.8% implies ~$10.85B denominator; the old Notes cell cited $13.6B (which gives ~9.4%), so the refreshed yield follows the new market cap, not the Notes parenthetical.
- Enterprise Value ~$13.3B (custom_skipped, unchanged) was built on the ~$13.6B market cap less ~$0.3B net cash; at $10.7B market cap EV would be ~$10.4B. Prose in Key Non-consensus Insights (M&A bullet, '~2.3x current ~$13.3B EV') and Outstanding Questions (M&A floor bullet) depends on it and was left untouched pending resolution.
- EV/Revenue ~2.8x (fetch_gap, unchanged) is consistent with the old $13.3B EV (13.3/4.56 = 2.9x), not with a ~$10.4B EV.

*Agent note:* Three in-scope locations for FCF Yield and two Notes-cell locations for Market Cap; total 5, under the cap. Management and culture section (~9.4% FCF yield) is not in the MS-1 scope list and was skipped. EV-dependent prose and the ~$24.06 price were deliberately not edited because the refreshed Market Cap contradicts its own parenthetical; resolve via the BM-4 web check first. Read-only; no files modified.

## PLTR (1 clusters, 2 locations)

**Cluster 1: Market Cap / Share Price (Key Metrics Notes cells)** · stated Market Cap Notes: 'Mid-April 2026; volatile (tariff/DOGE sell-off from $207 ATH)'; Share Price Notes: 'Closed $148.46 Apr 3; declined since' → current ~$416B / $180.55 (2026-12-02, FMP, Tier 1) · Δ Notes describe an April 2026 state; the Value cells now read 2026-12-02 and ~13% below the $207.52 ATH, so 'declined since' is contradicted by the adjacent value · internally inconsistent

- §Key Metrics (Notes cell, Market Cap row)
    - Old: Mid-April 2026; volatile (tariff/DOGE sell-off from $207 ATH)
    - New: 2026-12-02 refresh; ~13% below the $207.52 ATH after the June 2026 drawdown and Q2 rebound; volatile
- §Key Metrics (Notes cell, Share Price row)
    - Old: Closed $148.46 Apr 3; declined since; highly volatile
    - New: 2026-12-02 refresh; up from $154.04 at the prior pass and ~70% above the $106 June 2026 low; highly volatile

**Data anomalies (not resolved by this sync):**
- Key Metrics EV/Revenue (trailing) ~64.6x on FY2025 $4.48B implies EV of about $289B, irreconcilable with the refreshed ~$416B market cap (which implies ~93x); custom-skipped row, not refreshed.
- EV/Revenue (forward) ~49x on a $7.19B guide is stale against the $8.150-8.158B guide in the same table, and implies about $352B EV vs ~$416B market cap.
- FCF Yield (trailing) ~0.8% and (forward) ~1.1-1.2% do not reconcile to ~$416B (>$2.2B/$416B is ~0.5%; $4.025B/$416B is ~1.0%, and the guide was raised to $4.5-4.7B, giving ~1.1%); custom-skipped rows.
- Key Metrics Revenue Growth Value cell shows +56.2% YoY while its Notes cell says Q2 2026 actual +93%; Customer Count Notes say +34% YoY vs +24% in Summary/Insights; Top 20 Notes say ~42% of revenue vs ~40% in prose. All custom-skipped or Value cells, left for /numbers.
- Prose price framing in Summary and Outstanding Questions ($174.04 at 2026-08-14, ~$400B, ~49x forward revenue, ~135x trailing P/E) is dated and sits only ~3.7-4% from current ($180.55 / ~$416B), so it was dropped as below threshold and as a dated point-in-time claim; the 2026-08-14 date stamp is explicit.

*Agent note:* Only one cluster survives: two Key Metrics Notes cells that contradict their own refreshed Value cells. Prose price and market-cap mentions in Summary, Outstanding Questions and Risks are dated (2026-08-14) and below materiality (~4%), so none are proposed. The file read was truncated at line 287, which covers every in-scope section through Risks. Both old_text strings were verified as single-line unique matches via grep (lines 211 and 212). Notes-cell edits only; Value cells untouched.

## SHOP (1 clusters, 3 locations)

**Cluster 1: Stock Price / Market Cap / valuation multiples (price-derived)** · stated ~$154 / ~$200B (~81x FY26E, ~15x TTM sales); Notes cells: -15% off 52w high, +9% to avg target → current $140.88 / ~$181.2B (~74x FY26E on $1.90 EPS, ~14x TTM sales on $13.3B); -23% off $182 high; +19% to $168 avg target · Δ -8.5% on price (below threshold on Summary alone); Key Metrics Notes cells -15% and +9% are internally inconsistent with the refreshed Value cell, so retained · internally inconsistent

- §Summary
    - Old: re-rated the stock to ~$154 / ~$200B (~81x FY26E, ~15x TTM sales). April's −29% YTD de-rate is gone.
    - New: re-rated the stock to ~$141 / ~$181B (~74x FY26E, ~14x TTM sales). April's −29% YTD de-rate has largely reversed.
- §Key Metrics (Notes cell, Stock Price row)
    - Old: −15% off 52w high $182; Q2 beat erased most of the April −29% YTD drawdown
    - New: −23% off 52w high $182; Q2 beat retraced part of the April −29% YTD drawdown
- §Key Metrics (Notes cell, Analyst Consensus row)
    - Old: +9% to avg at $154
    - New: +19% to avg at $141

**Data anomalies (not resolved by this sync):**
- Key Metrics Notes for EV/Revenue ('EV ~$199B (~$1.5B net cash); TTM ~15.0x'), P/FCF ('$200B / $2.35B TTM FCF', Value ~85x) and FCF Yield (~1.5%) still anchor on ~$200B market cap versus refreshed ~$181.2B (implies ~77x P/FCF, ~1.3% yield, EV/Rev ~15.5x FY25 / ~13.5x TTM). These Value cells were custom-skipped or not refreshed, and Notes edits would contradict their Values, so left alone for /numbers or manual reconciliation.
- P/E (FY2026E) Value ~81x is custom-skipped and still reflects the $154 price; at $140.88 and $1.90 EPS it is ~74x (stockanalysis headline fwd 74x), so Summary new_text (~74x) will disagree with the table Value cell until that row is refreshed.
- Out-of-scope sections still carry old framings: '## Management and culture' (~81x FY26E / ~15x TTM sales) and Mental Models (~$123 price, ~81x), plus Bear Case (~$118); Mental Models also states ~63-65x NTM P/E, conflicting with 81x.

*Agent note:* Only Summary, Key Metrics Notes cells carry stale current-state price framing; Key Non-consensus Insights, Outstanding Questions, Business Model, Industry Context and Risks contain no price/multiple claims. Summary drift (-8.5%) is below threshold but included because it contradicts the table (internal inconsistency). The thesis file read was paginated (lines 1-336 of 421); all in-scope sections were within the portion read. Replacement multiples (~74x, ~14x) are derived from the refreshed market cap, $1.90 EPS and $13.3B TTM revenue already in the table. Minus signs in old_text are the U+2212 character as in the file.

## SPOT (2 clusters, 3 locations)

**Cluster 1: Stock Price (with dependent Market Cap and Forward P/E in the same Summary clause)** · stated ~$513; ~$105B market cap; ~41x forward P/E; ~31% below $745 high (Summary, Key Metrics Notes) → current $625.15; ~$128B; ~41.9x; ~16% below $745 high (625.15/745) · Δ Price +21.9%; Market Cap +21.9%; Fwd P/E +2.2% · material

- §Summary
    - Old: ~$513 (~$105B market cap, ~41x forward P/E): bounce toward the 200-day, still ~31% below the $745 52-week high; the July $480/38x print was the trough, not a re-rating.
    - New: ~$625 (~$128B market cap, ~42x forward P/E): a ~30% rebound off the July $480/38x trough, still ~16% below the $745 52-week high; the multiple has re-expanded above the trough but remains under the ~50x peak, a recovery rather than a re-rating on new growth.
- §Key Metrics (Notes cell, Stock Price row)
    - Old: August 2026; down ~31% from 52-week high ($745)
    - New: 2 December 2026; down ~16% from 52-week high ($745)

**Cluster 2: Forward P/E** · stated ~41x (Risks #7) → current ~41.9x (FY2027 EPS basis) · Δ +2.2% (below threshold alone; included because the adjacent 'bounce toward the 200-day' qualifier is stale after the price move)

- §Risks
    - Old: ~41x forward P/E, richer than the July ~38x/$480 print after a bounce toward the 200-day, with no growth upgrade;
    - New: ~42x forward P/E, richer than the July ~38x/$480 print after a ~30% rebound to $625, with no growth upgrade;

**Data anomalies (not resolved by this sync):**
- EV/Revenue ~4.6x (FMP null, left stale) does not reconcile with refreshed Market Cap ~$128B: 4.6x on ~EUR17.2B revenue implies EV of roughly EUR79B (~$90-95B), well below the $128B market cap even before net cash. The 4.6x is likely a stale figure from the ~$105B era; at current cap EV/Revenue would be roughly 6x. Notes cell 'On ~EUR17.2B FY2025 revenue' is unchanged. Verify before trusting.
- Market cap ~$128B / $625.15 implies ~205M shares, consistent with the prior $513/$105B pair, so the price and cap move together (no share-count anomaly).
- Key Metrics Notes 'down ~31% from 52-week high ($745)' was stale against the refreshed price; the $745 high itself was not re-verified and may have been exceeded or rolled off.

*Agent note:* Read-only detection. Two clusters, three locations. Summary edit bundles price, market cap and P/E in one clause, so those are one location rather than separate clusters. The Summary and Key Metrics Notes cell also carry 'August 2026' date labelling that the new_text updates to 2 December 2026 only in the Notes cell. FCF yield, revenue growth, margins and other table rows had no stale prose mentions in scope. Sections after the Key Metrics table (Management and culture, Mental Models) were not edited per scope.

## SNDK (3 clusters, 11 locations)

**Cluster 1: Stock Price** · stated $1,641/share (+~5,761% from $28 debut; -30% vs $2,354 ATH; ~20% below ~$2,054 target); Key Metrics Notes ~3,271% from $28 → current $93.87 (FMP basis; Tier 1) · Δ vs the $72.12 refreshed value +30.2%; vs prose $1,641 not comparable (basis mismatch) · material, internally inconsistent

- §Summary
    - Old: $1,641/share (up ~5,761% from $28 spin-off debut, still -30% below the July ATH of $2,354)
    - New: $93.87/share (~$106.9B market cap on the FMP split-adjusted basis, which no longer compares like-for-like with the $28 spin-off debut or the July ATH of $2,354, so the earlier +5,761% and -30% framings are withdrawn pending reconciliation)
- §Outstanding Questions
    - Old: **At $1,641/share and ~23x trailing earnings, what is the market pricing in, and what breaks?**
    - New: **At $93.87/share (~$106.9B market cap) and ~23x trailing earnings (struck at the earlier $1,641 price), what is the market pricing in, and what breaks?**
- §Outstanding Questions
    - Old: SanDisk has appreciated ~5,761% from its $28 spin-off debut yet sits -30% below the July ATH ($2,354). Consensus price target is ~$2,054 (23 analysts; range $1,000–3,000): the stock now trades ~20% below the average target, inverting the April setup where it traded above the high end.
    - New: The FMP price of $93.87 is on a split-adjusted basis that does not map to the $28 spin-off debut, the $2,354 July ATH or the ~$2,054 consensus target (23 analysts; range $1,000–3,000), so the +5,761%, -30% and ~20%-below-target comparisons are withdrawn until the price basis is reconciled.
- §Risks
    - Old: (trough EPS makes today's $1,641 expensive again)
    - New: (trough EPS makes today's $93.87 expensive again once EPS is restated on the same basis)
- §Business Model & Product Description
    - Old: At $1,641 stock, ~7.8x forward
    - New: At $93.87 stock, forward multiple not comparable to ~$211 EPS (basis mismatch)
- §Key Metrics Notes (Stock Price row)
    - Old: Up ~3,271% from $28 spin-off debut (Feb 2025)
    - New: $28 spin-off debut (Feb 2025) is not on the same basis as the FMP price, so the prior +3,271% gain is withdrawn pending reconciliation

**Cluster 2: Market Cap** · stated ~$82.1B prior; Notes cell cites $944 x ~212M shares; Business Model cites $15.5B buyback = ~8.6% of shares → current ~$106.9B (Tier 1) · Δ +30.2% · material, internally inconsistent

- §Key Metrics Notes (Market Cap row)
    - Old: Based on $944 × ~212M diluted shares
    - New: Based on $93.87 × ~1.14B implied shares (~$106.9B / $93.87); differs from the ~212M diluted count, share basis unreconciled
- §Business Model & Product Description
    - Old: lifts remaining repurchase capacity to $15.5B (~8.6% of shares)
    - New: lifts remaining repurchase capacity to $15.5B (~14.5% of the refreshed ~$106.9B market cap, against ~8.6% of shares on the earlier basis)

**Cluster 3: Forward P/E (FY2027E)** · stated ~7.8x (prose) vs ~10.5x (Key Metrics Notes); ~23x trailing → current Not derivable: $93.87 / ~$211 EPS = ~0.44x, basis mismatch · Δ n/a · material, internally inconsistent

- §Outstanding Questions
    - Old: at ~23x trailing and ~7.8x forward FY2027 consensus (~$211 EPS)
    - New: at ~23x trailing and ~7.8x forward FY2027 consensus (~$211 EPS; both struck at the $1,641 price and not yet restated to the $93.87 FMP basis)
- §Risks
    - Old: ~23x trailing / ~7.8x FY2027E consensus is already a memory-cyclical forward multiple
    - New: ~23x trailing / ~7.8x FY2027E consensus (struck at $1,641, not restated to the $93.87 basis) was already a memory-cyclical forward multiple
- §Key Metrics Notes (FY2027E EPS row)
    - Old: Forward P/E ~10.5x at current price
    - New: Forward P/E withheld: ~$211 consensus EPS does not map to the $93.87 price (~0.4x), so EPS needs restating on the same basis

**Data anomalies (not resolved by this sync):**
- Stock Price $93.87 vs prose $1,641 and Notes $944: ratio ~17.5x vs ~10x; prior refresh moved $797.24 to $72.12 and Log notes a 21 Nov 'first split-adjusted session' at $82.50, so the price series is split-adjusted but prose/EPS are not.
- Market Cap ~$106.9B / $93.87 implies ~1.14B shares, against the ~212M diluted count in the Notes cell; if the split is ~10:1 the share count would be ~2.1B and market cap ~$199B, so the FMP market cap may use a mismatched share basis. Verify via one web search before trusting.
- FY2027E EPS ~$211 against $93.87 gives ~0.44x forward P/E, irreconcilable with the Notes' ~10.5x and the prose ~7.8x; EPS, $28 debut, $2,354 ATH and $2,054 target all appear to be pre-split basis.
- The ~15x trough-forward figure in Outstanding Questions (price / halved EPS) is also on the $1,641 basis and was left unedited for lack of a sourceable replacement.

*Agent note:* 11 locations across 3 clusters; no truncation. Rewrites withdraw basis-dependent percentages rather than invent figures, because the refreshed price is split-adjusted while the $28 debut, $2,354 ATH, $2,054 target and $211 EPS are not. Resolve the basis (BM-4 web verify) before applying. Key Metrics Notes edits leave Value cells untouched. Not scanned: Bull, Bear, Catalysts, Mental Models, Log, Related Research, Legacy Callouts; Risks dated bullets and Industry Context contain no stale price or multiple claims.

## UBER (3 clusters, 5 locations)

**Cluster 1: Stock Price / Market Cap** · stated ~$76 / ~$155B (Summary; Notes cell: ~25% below ATH, -7% YTD, -16% 52w) → current $65.96 / ~$135B (Key Metrics Value cells) · Δ -13.2% price / -12.9% cap (below threshold; flagged for internal inconsistency between Summary/Notes and the refreshed Value cells) · internally inconsistent

- §Summary
    - Old: At ~$76 (~$155B market cap), ~25% below the October 2025 ATH and still under the $77.60 200-day, despite record results
    - New: At ~$66 (~$135B market cap), ~34% below the October 2025 ATH ($100 close) and under the $77.60 200-day, despite record results
- §Key Metrics (Notes cell, Stock Price)
    - Old: ~25% below Oct 2025 ATH ($100 close / $102 high); −7% YTD; −16% 52w; still under $77.60 200-day
    - New: ~34% below Oct 2025 ATH ($100 close / $102 high); still under $77.60 200-day; −7% YTD and −16% 52w were measured at the $76 mid-August print

**Cluster 2: Forward P/E** · stated ~23x FY2026E / ~18x NTM at ~$76 (Summary); Notes NTM ~18x → current ~19.6x on FY2026E EPS ~$3.36 · Δ -14% vs ~23x stated (+2.7% vs prior refresh); below threshold but Summary contradicts the refreshed table · internally inconsistent

- §Summary
    - Old: At ~23x FY2026E / ~18x NTM earnings and PEG 0.7, the market still prices a mature utility rather than an accelerating multi-sided platform: the $70→$76 bounce repaired the 52-week drawdown (now −16%), it did not re-rate duration.
    - New: At ~19.6x FY2026E earnings and a PEG below 1.0, the market still prices a mature utility rather than an accelerating multi-sided platform: the $70→$76 bounce has fully retraced to ~$66, below the $70 Aug-6 print, so the de-rating of duration has resumed rather than been repaired.
- §Key Metrics (Notes cell, Forward P/E)
    - Old: On FY2026E Non-GAAP EPS ~$3.36; NTM ~18x
    - New: On FY2026E Non-GAAP EPS ~$3.36; NTM ~18x was measured at the $76 mid-August print and is not refreshed

**Cluster 3: EV/Revenue** · stated ~2.8x on FY2026E $57.9B (Notes cell) → current ~2.6x TTM on $55.2B; implies ~2.5x on FY2026E $57.9B (2.6 x 55.2 / 57.9) · Δ -11% on the FY2026E leg; Notes cell now disagrees with its own Value cell · internally inconsistent

- §Key Metrics (Notes cell, EV/Revenue)
    - Old: TTM on $55.2B; ~2.8x on FY2026E $57.9B
    - New: TTM on $55.2B; ~2.5x on FY2026E $57.9B

**Data anomalies (not resolved by this sync):**
- No irreconcilable value: $65.96 x 2.04B shares = ~$134.6B matches ~$135B; EV ~$144B (cap + ~$9.3B net debt) over $55.2B TTM revenue = ~2.6x, consistent with the web-filled EV/Revenue.
- The Key Non-consensus Insights section (incl. 'Current forward growth and valuation' table, ~$76 / $155B / $164B EV / 17.9x NTM / 23x / 17x) is explicitly dated 2026-08-16 or the Aug-6 print, so it was treated as dated point-in-time and left alone; $164B EV there implies ~3.0x on $55.2B, inconsistent with the refreshed ~2.6x but that is the dated snapshot.
- FCF yield 6.5% appears in Summary, Insights, Notes (Annual FCF) and is a custom_skipped row; at $135B cap the TTM $10.1B FCF implies ~7.5%. Not table-sourced, so not rewritten; consider a follow-up refresh.
- NTM P/E ~18x and PEG 0.7 are not refreshed rows (custom_skipped) and were computed at ~$76; at ~$66 NTM would be lower. Summary edit drops NTM and softens PEG to 'below 1.0' (matches table) rather than inventing a figure.
- Notes cell for Stock Price: -7% YTD and -16% 52w cannot be re-derived from the refreshed table, so they were retained with an as-of qualifier.

*Agent note:* Price/cap/forward P/E drift is 13-14%, below the 25% threshold, so these clusters are included only for internal inconsistency (Summary and Notes vs refreshed Value cells). Mental Models, Bull, Bear and the dated Aug-16 Insights block were not edited. Two locations in Summary are non-overlapping sentences; Notes-cell old_text excludes the Value cells.

## TSM (1 clusters, 3 locations)

**Cluster 1: Market Cap / Stock Price (with price-derived forward P/E)** · stated ~$426 close 2026-08-14, ~$2.2T mcap, ~24x FY26E (Summary, Insight #2); Key Metrics Notes cell cites ~$421 close 2026-07-22 → current $378.32 (~$1.96T, Key Metrics Value cell refreshed 2026-12-02); ~21.6x FY26E on the table's ~$17.5/ADR derived EPS · Δ mcap -11.2% (below 25% threshold; not material). Kept because the Notes cell contradicts its own refreshed Value cell, and Summary/Insight #2 contradict the Value cell (~$2.2T vs ~$1.96T) · internally inconsistent

- §Key Metrics (Notes cell, Market Cap row)
    - Old: ~$421 close 2026-07-22; −11% from $474.71 high, +52% YTD
    - New: $378.32 close 2026-12-02; −20% from $474.71 high
- §Summary
    - Old: ~$426 close 2026-08-14 (~24x FY26E, ~$2.2T mcap, −11% off the $479 high) after a $374.67 trough into hyperscaler-print week
    - New: $378.32 close 2026-12-02 (~22x FY26E on the ~$17.5 derived EPS, ~$1.96T mcap, −21% off the $479 high), back at the $374.67 trough of hyperscaler-print week
- §Key Non-consensus Insights (#2)
    - Old: This is why TSM trades at ~24x FY26E earnings despite ~$2.2T market cap
    - New: This is why TSM trades at only ~22x FY26E earnings despite ~$2.0T market cap

**Data anomalies (not resolved by this sync):**
- Key Metrics Market Cap Notes cell (~$421, 2026-07-22, $474.71 high, +52% YTD) disagreed with the refreshed Value (~$1.96T = $378.32) and with Summary ($426 close, $479 high). The $474.71 vs $479 high conflict is unresolved; I used the table's $474.71 for the Notes cell and the Summary's $479 for the Summary. The +52% YTD cannot be re-sourced and is dropped.
- P/E FY2026E Value cell (~24x, custom-skipped) is derived at the old ~$426 price; $378.32 / ~$17.5 is ~21.6x. The cell is /numbers-owned and was left alone, so the Value cell and the proposed ~22x prose will disagree until /numbers refreshes it.
- Same ~24x FY26E also appears in Outstanding Questions #8 ('~24x FY26E earnings (≈21x NTM consensus)') and Risks #6 (scenario, excluded). I did not propose an OQ #8 edit because no refreshed NTM multiple is sourceable. The Management and culture section also carries '~24x FY26E / ~$2.2T' but is outside MS-1 scope.
- Dividend Yield ~1.0% (Value cell, refreshed or not) was not checked for prose mentions; none found in in-scope sections.

*Agent note:* Only one cluster survives, and it is below the 25% materiality threshold (mcap -11.2%); it is kept solely for internal inconsistency (Notes cell and prose vs the refreshed Value cell). Risks section was scanned in full and carries no current-state figures except the excluded scenario in #6. All old_text strings were grep-verified as unique in the file.

## WTC (5 clusters, 12 locations)

**Cluster 1: Stock Price / Market Cap** · stated ~A$37 (A$13.3B market cap); ~A$100 prior high → current A$61.10 (A$20.4B), Tier 1 Key Metrics table · Δ +65% price vs A$37 cited; +53% market cap vs A$13.3B · material, internally inconsistent

- §Summary
    - Old: have driven the stock from ~A$100 to ~A$37, trading at ~7.5x EV/Revenue vs. Descartes at ~15x on a smaller, less dominant asset.
    - New: have driven the stock from ~A$100 to a ~A$37 trough, since rebounded to ~A$61.10 (~A$20.4B market cap), trading at ~11x EV/Revenue vs. Descartes at ~15x on a smaller, less dominant asset.
- §Summary
    - Old: a rare opportunity to acquire a monopoly at cyclical-low valuation while
    - New: an opportunity to acquire a monopoly at a valuation still below its closest peer while
- §Key Non-consensus Insights
    - Old: Stock down ~60% from 2024 highs at ~A$37 (A$13.3B) vs. unanimous Strong Buy consensus targets of A$80-90, 100%+ implied upside.
    - New: Stock down ~40% from 2024 highs at ~A$61 (A$20.4B), after a ~65% rebound from the ~A$37 trough, vs. unanimous Strong Buy consensus targets of A$80-90, ~30-47% implied upside.
- §Outstanding Questions
    - Old: At current stock prices, that's an EV of ~A$16.5B vs. market cap of A$13.3B: significant leverage.
    - New: At current stock prices, that's an EV of ~A$23.6B vs. market cap of A$20.4B: net debt is now ~14% of EV (~19% at A$37), so the re-rating has diluted the leverage but not the fixed debt service.
- §Risks
    - Old: Even at A$37, any further deterioration in governance or operational metrics could drive additional downside.
    - New: Even after the rebound to ~A$61, any further deterioration in governance or operational metrics could drive additional downside, now from a price that discounts less of the governance risk.
- §Key Metrics (Notes cell, Stock Price row)
    - Old: As of April 13, 2026; down ~60% from 2024 highs
    - New: As of December 2, 2026; down ~40% from 2024 highs

**Cluster 2: EV/Revenue (derived; table cell custom-skipped and stale at ~7.5x)** · stated ~7.5x (also ~6.5x forward; 'half of Descartes') → current ~11x (derived: (A$20.4B + A$3.2B net debt) / A$2.06B FY2026 guidance, ~US$15.3B EV on US$1.39-1.44B); NOT in refreshed table, caller should confirm · Δ +~45% · material

- §Key Non-consensus Insights
    - Old: At ~7.5x EV/Revenue, trades at half of Descartes Systems (~15x)
    - New: At ~11x EV/Revenue, trades at roughly three-quarters of Descartes Systems (~15x)
- §Industry Context
    - Old: Descartes trades at ~15x EV/Revenue, roughly 2x WiseTech's current multiple despite smaller scale and narrower moat.
    - New: Descartes trades at ~15x EV/Revenue, roughly 1.4x WiseTech's current ~11x multiple despite smaller scale and narrower moat; the gap has narrowed as WiseTech re-rated.
- §Industry Context
    - Old: already discounted at ~6.5x forward EV/Revenue (~half Descartes)
    - New: discounted at ~11x EV/Revenue (~three-quarters of Descartes), a thinner cushion than at the A$37 trough

**Cluster 3: EV/EBITDA (derived; table cell custom-skipped and stale at ~18-19x)** · stated ~18-19x → current ~27-29x (derived: ~A$23.6B EV / ~A$814-866M EBITDA from US$550-585M at the table's implied ~1.48 A$/US$); caller should confirm · Δ +~50% · material

- §Risks
    - Old: The stock is cheap relative to history but still trades at ~18-19x EV/EBITDA.
    - New: The stock is cheap relative to its 20-30x EV/Revenue history but now trades at ~27-29x EV/EBITDA, so the multiple cushion against a miss is thinner than at A$37.

**Cluster 4: FCF Yield** · stated 4.4% on market cap → current ~2.8% (A$564.8M TTM FCF / A$20.4B) · Δ -1.6pp (-37%) · material

- §Key Metrics (Notes cell, FCF (TTM) row)
    - Old: 4.4% FCF yield on market cap
    - New: ~2.8% FCF yield on market cap

**Cluster 5: Analyst implied upside** · stated ~100%+ upside to A$80-90 PT → current ~31-47% upside to A$80-90 from A$61.10 · Δ -55 to -70pp · material

- §Key Metrics (Notes cell, Analyst Consensus row)
    - Old: Average PT A$80-90; implies ~100%+ upside
    - New: Average PT A$80-90; implies ~30-47% upside from A$61.10

**Data anomalies (not resolved by this sync):**
- Value cells show '$61.10' and '$20.4B' without the A$ prefix while all prose uses A$; 336.1M shares x 61.10 = A$20.5B reconciles, so it reads as A$ with a dropped symbol.
- Pre-refresh table (45.31 / 15.1B) already disagreed with prose (A$37 / A$13.3B), so the note was internally inconsistent before this refresh.
- Custom-skipped cells are stale vs the new market cap: Enterprise Value ~A$16.5B (implies ~A$23.6B), EV/Revenue ~7.5x (implies ~11x), EV/EBITDA ~18-19x (implies ~27-29x). Not edited here (Value column is /numbers-owned); the ~11x and ~27-29x in new_text are derived, not table-sourced.
- FY2026 Revenue Guidance cell reads '$2.06B' (A$) while EV/Revenue note cites US$1.39-1.44B; mixed currencies in the table.
- Key Metrics Price note 'As of April 13, 2026' was stale before today's refresh.

*Agent note:* Detection only, no files modified. Total 12 locations across 5 clusters (all in-scope; Business Model & Product Description has none). The Summary EV/Revenue clause is carried in the price cluster (one location spans both). Mental Models and Management and culture sections still cite ~7.5x and were not touched. Bull Case anchor at A$37 was left alone; a Bull Case /deepen is optional given the +65% move.

## Clusters applied
- 000660: 1 clusters, 3 locations, 3 sections (largest: Market Cap)
- 2802: 3 clusters, 7 locations, 3 sections (largest: Stock Price)
- 6981: 5 clusters, 7 locations, 5 sections (largest: Market Cap)
- AIXA: 2 clusters, 7 locations, 3 sections (largest: Market Cap / Stock Price)
- 6857: 1 clusters, 8 locations, 5 sections (largest: Stock Price / Market Cap / Forward P/E basis)
- 285A: 4 clusters, 7 locations, 3 sections (largest: Stock Price)
- APP: 1 clusters, 4 locations, 4 sections (largest: Stock Price / drawdown from ATH)
- AEHR: 1 clusters, 6 locations, 4 sections (largest: EV/Revenue)
- AMAT: 3 clusters, 12 locations, 4 sections (largest: Stock Price / Market Cap)
- AMD: 3 clusters, 6 locations, 4 sections (largest: Forward P/E)
- ASMI: 3 clusters, 12 locations, 7 sections (largest: Forward P/E)
- AVGO: 3 clusters, 5 locations, 3 sections (largest: Forward P/E)
- BESI: 4 clusters, 3 locations, 2 sections (largest: Trailing P/E)
- CBRS: 2 clusters, 3 locations, 3 sections (largest: EV/Revenue)
- DE: 2 clusters, 2 locations, 2 sections (largest: Stock Price / Market Cap)
- CRWV: 1 clusters, 1 locations, 1 sections (largest: Market Cap)
- CRCL: 3 clusters, 4 locations, 3 sections (largest: Derived: Coinbase equity stake value)
- DUOL: 3 clusters, 5 locations, 3 sections (largest: Stock Price / drawdown from ATH / rebound off ~$93)
- INTU: 2 clusters, 3 locations, 3 sections (largest: Forward P/E)
- LITE: 1 clusters, 8 locations, 5 sections (largest: Stock Price / Market Cap / Forward P/E)
- GAW: 1 clusters, 1 locations, 1 sections (largest: Trailing P/E)
- LRCX: 2 clusters, 7 locations, 4 sections (largest: Forward P/E)
- NOW: 3 clusters, 6 locations, 2 sections (largest: Stock price / Market Cap / drawdown from peak)
- IQE: 2 clusters, 9 locations, 6 sections (largest: Stock Price)
- MRVL: 2 clusters, 5 locations, 4 sections (largest: Market Cap / price framing)
- KLA: 2 clusters, 15 locations, 5 sections (largest: Market Cap / Stock Price)
- META: 4 clusters, 9 locations, 5 sections (largest: Operating Margin)
- NFLX: 3 clusters, 3 locations, 3 sections (largest: Stock Price / Market Cap / Forward P/E)
- NET: 3 clusters, 6 locations, 4 sections (largest: Stock Price)
- NBIS: 1 clusters, 3 locations, 3 sections (largest: Market Cap)
- VRT: 1 clusters, 1 locations, 1 sections (largest: Market Cap)
- PANW: 3 clusters, 5 locations, 2 sections (largest: Market Cap)
- NVDA: 1 clusters, 1 locations, 1 sections (largest: Forward P/E)
- PINS: 2 clusters, 5 locations, 3 sections (largest: FCF Yield)
- PLTR: 1 clusters, 2 locations, 1 sections (largest: Market Cap / Share Price)
- SHOP: 1 clusters, 3 locations, 2 sections (largest: Stock Price / Market Cap / valuation multiples)
- SPOT: 2 clusters, 3 locations, 3 sections (largest: Stock Price)
- SNDK: 3 clusters, 11 locations, 5 sections (largest: Stock Price)
- UBER: 3 clusters, 5 locations, 2 sections (largest: Stock Price / Market Cap)
- TSM: 1 clusters, 3 locations, 3 sections (largest: Market Cap / Stock Price)
- WTC: 5 clusters, 12 locations, 6 sections (largest: Stock Price / Market Cap)
