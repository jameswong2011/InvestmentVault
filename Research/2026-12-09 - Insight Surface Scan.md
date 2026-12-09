---
date: 2026-12-09
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-09 (section-targeted, unscoped, active-book focus, incremental vs 8 Dec)

## Thesis Delta

The book did not change. The Holdings table (refreshed 2026-12-08 09:06) still holds seven rows: 000660, NBIS, ANT and the BTC short at Full; NET, PANW and MRVL at Medium. The vault around it changed a lot. Two synthesis notes landed today, [[Research/2026-12-09 - Full Book Thesis Underwriting Review - synthesis]] (114 theses revised, no conviction or status changes) and [[Research/2026-12-09 - Portfolio Sector Review and Evidence Register - synthesis]]. Seven news notes were also filed, and two syncs ran (13:44 and 17:07 AEDT). Three of yesterday's five flags moved, and none closed:

1. **BTC short: half-fixed.** The BTC-CRYPTO Summary now states the manager's short as a *confidence thesis*: reported cryptographic weakness induces gradual selling ([[Portfolio Snapshot/05-12-2026]]). It sets out discriminating observables: custody/insurance terms, net creations in coins, and migration uptake. Three gaps remain. Frontmatter is still `active / medium` on a file whose body keeps the long adoption case. There is still no `## Conviction Triggers` section. The `x-btc` watcher is still paused, and only 3 of the last 30 story-log days scored a Bitcoin story ≥8. The new Summary also quantifies squeeze exposure: the old $120–150K bull range implies +151% to +214% from the $47,748 mark.
2. **MRVL Q3: data in, note still missing.** The thesis now carries primary Q3 FY27 figures: revenue $3.155bn (+52%), data-centre +75%, GM 52.8% GAAP / 58.4% adjusted, Q4 guide $3.90bn ±5%, a ~$22bn FY28 outlook, and 878.2m shares (10-Q). The UALink switch exit and the Marvell-branded AEC (GA Q1 2027) also arrived as two new news notes. There is still no `earnings` Research note for the print and no transcript pass on Quartr 740045.
3. **PANW: AGM held, still no earnings note.** The thesis now uses FQ1 FY27 (18 Nov) figures: NGS ARR $9.73bn (+66%, acquisition-inclusive) and ~27× forward equity/sales at $471.11. Per the Quartr AGM summary (event 790069, unverified), the AGM recapped FY26 (revenue $11.5B +24%, NGS ARR $9.1B +63%, RPO $21.2B +34%). Shareholders approved an equity-plan amendment that increases reserved shares, and the proponent cited equity spending at ~16% of revenue. The Trade Report flags director Goetz selling $38.2M, 30% of the holding (filed 2 Dec). No PANW earnings note has ever been filed, and there is still no Triggers section.

New since 8 Dec: neocloud **list** prices went *up*. Crusoe's on-demand rates rose 10–26% effective 1 Dec (H100 $4.50, H200 $5.40, B300 $9.90; [[Research/2026-12-09 - NBIS CRWV - Crusoe Cloud GPU Price Increase - news]]). That runs against yesterday's SemiAnalysis read of B300/GB300 **contract** prices −10% in November. NBIS fell 16.0% on the week against a 17.5% sector median, and 36.9% on the month against a 12.0% median (Trade Report). Cloudflare raised R2 Standard storage prices 23% (Trade Report, 9 Dec), which undermines one of its "asymmetric wedge" insights. No conviction or status was changed by this scan.

## Summary

**ACTIONABLE: yes, narrower than yesterday.** The cluster around the FOMC (10 Dec 06:00 AEDT) is unchanged. The BTC short is still the one Full position without written rules, and the fix is now a `$deepen` (Triggers + frontmatter framing) on a Summary that already holds the reasoning, not a rewrite. The NBIS/ANT pair has new and contradictory pricing evidence, and both names have supply events inside 7 days (ANT index announcements 11–12 Dec, ORCL 15 Dec 09:00, ANT lock-up 15 Dec). MRVL and PANW each need one filing step to make their print data auditable.

| # | Opportunity | Book names | Status vs 8 Dec | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | BTC short: reasoning written, rules not | BTC short (Full) | **CARRY, half-addressed** | High | `$deepen BTC-CRYPTO` (Triggers; long/short framing) | FOMC + SEP Thu 10 Dec 06:00 |
| 2 | List up, contract down: neocloud pricing is splitting by tenor, and NBIS/ANT sit on opposite sides | NBIS (Full), ANT (Full) | **CARRY, new evidence** | High | `$stress-test NBIS` (short-long spread with list vs contract) | ANT index news Sat 12 Dec; ORCL Tue 15 Dec 09:00; ANT lock-up 15 Dec |
| 3 | MRVL Q3 figures in the thesis with no source note | MRVL (Medium) | **CARRY, data partly absorbed** | Medium | `$ingest` MRVL Q3 FY27 → `$transcript MRVL --event 740045` | AVGO call Thu 10 Dec 09:00; MRVL Barclays (US 10 Dec) |
| 4 | PANW: AGM confirms dilution lever, no print on file | PANW (Medium) | **CARRY, new AGM facts** | Medium | `$transcript PANW --event 790069` + `$ingest` FQ1 FY27 → `$deepen PANW` | PANW Barclays Fri 11 Dec 07:15 |
| 5 | NET raised a price: the cost-wedge insight now has a counter-datapoint | NET (Medium) | **NEW** | Medium-Low | `$ingest` the R2 price change → `$deepen NET` (Triggers) | NET Barclays Thu 10 Dec 04:20 |
| 6 | 000660: price up now, peak called within 12 months | 000660 (Full) | **CARRY, reframed** | Medium | `$stress-test 000660` | MU FQ1 17 Dec US AMC (18 Dec AEDT) |

## Opportunities

### 1. The BTC short has its reasoning but still no rules

- **Topic:** Write `## Conviction Triggers` for the short as held. Reconcile the frontmatter and opening framing (still the April long case at `active / medium`) with a Full short.
- **Why now:** FOMC + SEP lands Thu 10 Dec 06:00 AEDT. [[_catalyst]] lists it as BTC's only catalyst in the window, and it is "untested-no-trigger": the vault cannot score it. The 9 Dec Summary already names the observables (custody/insurance terms, net creations in coins, migration uptake), so the Triggers write-up is mechanical.
- **Vault connection:** (a) [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] 9 Dec Summary: no entry price disclosed; $44,315 and $47,748 are marks; the old $120–150K range implies +151% to +214% against the short. (b) [[Research/2026-12-09 - Full Book Thesis Underwriting Review - synthesis]] lists BTC-CRYPTO among 37 theses with no Triggers section, and says the review "does not write a manager-approved exit policy". (c) `_watchers.md` row `x-btc` is still `paused` (since 2026-07-26). (d) Story logs show Bitcoin scoring ≥8 on 3 of 30 days, against 27 for Anthropic. The sweep is close to blind on a Full position.
- **Model trigger:** [G-10] base rate (a Full short opened after −47% YoY must survive +20–40% counter-rallies); [G-9] asymmetric loss (a short's loss is unbounded and the squeeze range is already quantified); [G-3] reflexivity (treasury-company financing as the forced-seller channel).
- **Falsifier:** Sustained net ETF creations measured in coins alongside orderly custody terms through the FOMC window, or a dated, adopted migration path. Either one means the confidence mechanism is not what drives price.
- **Priced-in check:** partially priced. [[Sectors/Blockchain & Stablecoins]] heuristics already record ETF outflows >$2.5B and failed CLARITY cloture. The cryptographic-confidence leg is non-consensus and unverified: the 5 Dec joint lab statement names no Bitcoin signature failure.
- **Expected impact:** High. It governs a Full position.
- **Suggested approach:** `$deepen BTC-CRYPTO`. Write a HIGH/LOW/CLOSE for the short, keyed to custody/insurance changes, coin-denominated net creations and the squeeze threshold. Propose re-enabling `x-btc` (user edits the registry).

### 2. GPU-hour pricing is splitting by tenor, and the two Full longs sit on opposite sides

- **Topic:** Test the NBIS short-long contract spread now that public list prices moved up while reported contract prices moved down.
- **Why now:** Crusoe list rates rose 10–26% effective 1 Dec, but the article itself warns that list ≠ contract and that a 7 Dec tracker capture still showed H100 at $3.90. Yesterday's note had B300/GB300 contract prices −10% m/m. NBIS fell 36.9% on the month against a 12.0% sector median. ANT index announcements (Nasdaq-100 fast entry, Russell 1000) come after the US close Fri 11 Dec. ORCL reports Tue 15 Dec 09:00, and the ANT lock-up (303M shares) opens 15 Dec.
- **Vault connection:** (a) [[Theses/NBIS - Nebius Group]] Risks (8 Dec): the short-long spread funds the build ($17–20B prepayments + >$10B contract-backed debt + $7.4B cash vs $40–45B capex). Its 9 Dec Log reads Crusoe B300 $9.90 / B200 $8.50 as inside the $9–11 signed Rubin band. (b) [[Research/2026-12-09 - Portfolio Sector Review and Evidence Register - synthesis]] Thesis Delta: NBIS and ANT "can have opposing interests in what happens to the price of an available GPU hour". (c) [[Theses/ANT - Anthropic]] Risks: SpaceXAI bill ~$9.3B/quarter, ~55% of Q3 revenue [derived], and cancellable after the Jan/Mar 2027 windows. That gives the buyer a cost lever. (d) [[Research/2026-12-08 - NBIS CRWV - Nebius Auctions GPUs and Asks for Up to Half the Cash Up Front - news]]: ~$45M/MW short vs ~$20M/MW long.
- **Model trigger:** Industry #9 inventory/spot (list vs contract as separate markets); [G-13] expectations (NBIS's −36.9% month prices the contract leg, not the list leg); Value Layer §2 layer-renter.
- **Falsifier:** A second neocloud (CoreWeave or Nebius itself) prints **contract** renewals at or above prior rates in the same window. That would collapse the tenor split and make the pair one factor again.
- **Priced-in check:** partially priced. The tape has the funding scare (sector −17.5% week). The vault's non-consensus element is the ANT-as-price-setter mechanism, which no sector heuristic names.
- **Expected impact:** High. Two Full names.
- **Suggested approach:** `$stress-test NBIS`. Rebuild the spread on contract-only datapoints, tag every list figure, and test whether ANT's cancellation windows (Jan/Mar 2027) line up with NBIS 2027 site acceptances (Missouri, Alabama, Finland, Pennsylvania; first revenue 2028 per News Brief).

### 3. MRVL Q3 figures sit in the thesis without a source note

- **Topic:** File the Q3 FY27 earnings note so trigger scoring cites one source rather than scattered secondary notes.
- **Why now:** The AVGO Q4 call (Thu 10 Dec 09:00 AEDT) is the read-through for MRVL's "→ LOW if Google signs BRCM-exclusive" leg. MRVL also presents at Barclays (US 10 Dec, per the Quartr Brief). The thesis Summary is already re-priced ($146.79, ~5.9× equity/FY28 sales).
- **Vault connection:** (a) [[Theses/MRVL - Marvell Technology]] Key Metrics now carry Q3 revenue $3.155bn (+52%), GM 52.8%/58.4% and the 10-Q share count with no earnings note behind them. (b) [[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]]: native UALink exit; XConn's ~$540M rationale "a potential write-down flag". (c) [[Research/2026-12-09 - MRVL CRDO - Credo Slips 3pct as Marvell Enters Active Electrical Cable Market - news]]: AEC GA Q1 2027, no customer named. (d) The underwriting review says the Google agreement "establishes commercial access but not the named MPU/TPU production scope required by HIGH".
- **Model trigger:** [G-13] expectations; Industry #10 anchor (unchanged from 8 Dec).
- **Falsifier:** The transcript names a Celestial PO or a dated tape-out. That would make the "no named customer" read wrong and move HIGH leg 3.
- **Priced-in check:** partially priced (stock −37.6% over 3M per the Holdings table).
- **Expected impact:** Medium.
- **Suggested approach:** `$ingest` the Q3 FY27 release and deck → `$transcript MRVL --event 740045`. Run it after the AVGO call so the Google read-through goes in one pass.

### 4. PANW: the AGM confirmed the dilution lever; the print is still unfiled

- **Topic:** File FQ1 FY27 and the AGM transcript, then write Triggers on organic NGS ARR net of acquisitions.
- **Why now:** PANW at Barclays Fri 11 Dec 07:15 AEDT. The AGM approved more reserved equity, and the proposal record cites equity spending at ~16% of revenue. The thesis already prices ~27× forward equity/sales and a pending $4.5bn all-stock Applied Compute deal.
- **Vault connection:** (a) [[Theses/PANW - Palo Alto Networks]] 9 Dec Summary: NGS ARR $9.73bn includes acquisitions; "No registered conviction-trigger section exists". (b) [[Daily Intel/2026-12-09 - Quartr Brief]] AGM: FY26 revenue $11.5B (+24%), RPO $21.2B (+34%), FY30 target $20B NGS ARR, equity-plan amendment approved. (c) [[Daily Intel/2026-12-09 - Trade Report]]: director Goetz sold $38.2M, 30% of holding (filed 2 Dec). (d) [[Research/2026-12-08 - NET - Cloudflare to Accelerate Post-Quantum Transition to 2027 - news]]: free PQ SASE on-ramps set a zero-price anchor for quantum-safe networking.
- **Model trigger:** [G-8] capital allocation (serial all-stock M&A + equity comp); [G-13] expectations.
- **Falsifier:** Disclosed organic NGS ARR growth ≥20% with acquisitions stripped out at the next print (16 Feb).
- **Priced-in check:** consensus. The stock is +37.6% over 1M, and the hedge rationale (cyber event) is the market's own story.
- **Expected impact:** Medium.
- **Suggested approach:** `$transcript PANW --event 790069` + `$ingest` FQ1 FY27 → `$deepen PANW` (Triggers on organic ARR, dilution per share and gross-margin recovery).

### 5. Cloudflare raised a price, which cuts against its own cost-wedge insight

- **Topic:** Whether NET's cost advantage is a strategy or a subsidy now being withdrawn.
- **Why now:** R2 Standard storage +23% (announced 9 Dec, Trade Report), with free egress retained. NET presents at Barclays Thu 10 Dec 04:20 AEDT. The 8 Dec close of $376 is ~45× FY26 guided sales of $2.96B (thesis 9 Dec).
- **Vault connection:** (a) [[Daily Intel/2026-12-09 - Trade Report]] marks the "three asymmetric economic wedges" insight as **undermined**. (b) [[Theses/NET - Cloudflare]] 9 Dec Summary: "faster consumption can raise revenue while paid traffic, inference infrastructure and network capex absorb the incremental cash". (c) The PQC pull-forward to end-2027 is free ([[Research/2026-12-08 - NET - Cloudflare to Accelerate Post-Quantum Transition to 2027 - news]]), so the new revenue lever is price, not PQC.
- **Model trigger:** [G-6] pricing power (first fire across the last two scans; this tests it in reverse); Value Layer §3 AI-era overlay.
- **Falsifier:** R2 volume or net retention holds at or above 122% through Q4 despite the increase. That would mean the price rise is pricing power, not lost subsidy.
- **Priced-in check:** genuinely unexamined. One Trade Report row, no Research note.
- **Expected impact:** Medium-Low.
- **Suggested approach:** `$ingest` the R2 pricing announcement → `$deepen NET` (first Triggers section; retention and cash-margin legs).

### 6. 000660: price support now, a dated peak call, and an ADR gap

- **Topic:** Weigh the near-term pricing evidence against the first dated "peak" call for a Full, low-conviction position.
- **Why now:** MU FQ1 on 17 Dec US after close (18 Dec AEDT; `_catalyst.md` still lists FMP 23 Dec) is the HBM/DRAM pricing read.
- **Vault connection:** (a) [[Theses/000660 - SK Hynix]] Risks (9 Dec): Bernstein puts the DRAM contract peak within 12 months and NAND within six (chatter). (b) [[Daily Intel/2026-12-09 - News Brief]]: Samsung Q4 DRAM +~20%, its fourth straight hike; DDR5 16Gb $48 in Sept vs $8.70 Oct 2025. (c) [[Research/2026-12-09 - 000660 - CXMT Begins HBM3E Mass Production at 40pct Initial Yield Morgan Stanley - news]]: ~40% yield, but China's 2027 supply covers only ~800,000 accelerators. (d) Underwriting review: at ₩1.27M the implied forward P/E is ~3.5×, and halving EPS gives ~7.0×. (e) News Brief: KRX shares trade at a ~27–40% discount to the US ADR (not ingested).
- **Model trigger:** Industry #3 cycle asymmetry; Industry #18 cycle vs structure; [G-10] base rate on peak-margin multiples.
- **Falsifier:** Q1 2027 DRAM contract increases hold near Q4's ~20% rather than "materially below" it (the News Brief's own cooling test).
- **Priced-in check:** partially priced. The stock is −33.5% over 3M at a 3.4× NTM P/E, so the market already prices a peak.
- **Expected impact:** Medium.
- **Suggested approach:** `$stress-test 000660`. Weigh rather than count, and `$ingest` the ADR-discount piece (a KRX Full holding with a 27–40% listing gap is a structure question the thesis does not address).

## Unchanged since 8 Dec

- Holdings table: same 7 rows, same weights, same 8 Dec 09:06 marks.
- No conviction or status change on any book thesis. ANT is still `draft / medium` at Full, and 000660 is still `active / low` at Full.
- NET, PANW and BTC-CRYPTO still have no `## Conviction Triggers` (extractor: "missing sections: Conviction Triggers" on all three).
- Cryptanalytic factor: ANT long, BTC short, NET and PANW still trade on one headline factor. The sector review states it plainly: "A security announcement that moves all four prices is one common exposure".
- Implied but unwritten: the PQC hardware-replacement layer (Infineon, NXP, Lattice, Aspeed) is still uncovered.
- `_catalyst.md` still dated 2026-12-06 and still lists MU on 23 Dec (FMP).
- Registry drift proposals from 8 Dec (`x-btc` re-enable, `btc-ecc-pqc`, `ant-supply`, `gpu-contract-price`) are not actioned.

## Attention (book only, 8–9 Dec)

| Name | New Research notes 8 Dec 17:00 → 9 Dec | Story-log days ≥8 (30d) | Read |
|---|---|---|---|
| 000660 | 3 (CXMT, custom HBM, YMTC) | 29 | High attention, low conviction, Full: mismatch persists |
| MRVL | 2 (UALink exit, AEC) | 18 | Secondary reads again; print still unfiled |
| NBIS | 1 (Crusoe) | 26 | Proportionate |
| ANT | 1 (SpaceX bill) | 27 | Proportionate; draft at Full |
| NET | 1 (PQC) | 13 | Proportionate |
| PANW | 0 (AGM only in Quartr Brief) | 14 | Decay continues |
| BTC short | 0 | 3 | **Blind spot on a Full position** |

## Catalyst skim (light; `_catalyst.md` 2026-12-06 + thesis Catalysts + 9 Dec Quartr Brief; no rebuild)

| Date (AEDT) | Event | Book relevance |
|---|---|---|
| Thu 10 Dec 04:20 | NET at Barclays | #5 |
| Thu 10 Dec 06:00 | FOMC decision + SEP | #1; multiple event for NET, PANW, NBIS, ANT |
| Thu 10 Dec 09:00 | AVGO Q4 call (Quartr 742996) | #3 (MRVL LOW Google leg) |
| US Thu 10 Dec (time not in vault) | MRVL at Barclays | #3 |
| Fri 11 Dec 07:15 | PANW at Barclays | #4 |
| Sat 12 Dec (after US close Fri 11) | ANT Nasdaq-100 fast entry / Russell 1000 announcements | #2 |
| Tue 15 Dec 09:00 | ORCL call | #2 (NBIS read-through) |
| 15 Dec | ANT first lock-up, 303M shares | #2 |
| 18 Dec (17 Dec US AMC) | MU FQ1 (company-confirmed; FMP 23 Dec) | #6 |
| Mon 21 Dec (before US open) | ANT Nasdaq-100 inclusion | #2 |

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| [G-10] base rate | #1, #6 | Adversarial on a fresh Full short and a peak-margin multiple |
| [G-13] expectations | #2, #3, #4 | Broad, and close to decoration; it fires on every Medium name |
| [G-3] reflexivity | #1 | Forced-seller channel only |
| [G-6] pricing power | #5 | **First fire** after being listed as never-fired on 8 Dec |
| [G-8] capital allocation | #4 | First fire; serial all-stock M&A |
| [G-9] loss asymmetry | #1 | Short squeeze maths |
| Industry #3 / #18 / #9 | #6, #2 | Cycle and list-vs-contract markets |
| Value Layer §2/§3 | #2, #5 | Layer-renter / AI-era overlay |
| Never fired | [G-4] Perez, [G-7], Management & Culture, Automation & AI Readiness | [G-4] is still the blind spot: the "black swan" rebalance is an unexamined turning-point call |

## Registry drift

Story logs 11 Nov–9 Dec (30 files), days with a ≥8 story: SK hynix 29, Anthropic 27, Nebius 26, Marvell 18, Palo Alto 14, Cloudflare 13, Bitcoin 3. The 8 Dec proposals still stand; there are no new ones. `x-btc` remains `paused`.

## Coverage gaps

⚠️ Quartr not available to this run; the GICS blind-spot census was skipped.

## Hygiene

- Vault-wide lock acquired via `vault_lock.py` for the write phase only and released at the end; no stale lock found (`NO_LOCKS` at start); no `.rename_incomplete.*` markers.
- The 114-thesis underwriting edits from today are uncommitted in git (last commit: Vault sync 2026-12-08 22:00).
- `_followups.md` Open is at 122 entries, far above the 50 soft cap.
- `_hot.md` is at ~9,960 words against a 10,000 hard cap.
- No conviction or status changes. No Grok Build queue items.

> **Graph update deferred**: run `$graph last` to register this note.
