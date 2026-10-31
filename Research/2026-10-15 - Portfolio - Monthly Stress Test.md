---
date: 2026-10-15
tags: [research, stress-test, portfolio]
source: vault synthesis
source_type: stress-test
scope: live-book
verify_threshold: 3
tested: 14
at_risk: 6
external_evidence: performed-high + vault-only-med
live_holdings: 15
theses_tested: 14
dram_etf_skipped: true
---

# Portfolio Stress Test — 2026-10-15 (live book)

Monthly live-book sweep of **14 theses** (Holdings table; DRAM Roundhill ETF skipped — no thesis). Modeled on [[Research/2026-08-15 - Portfolio - Monthly Stress Test]]. Prefer vault notes dated ≥2026-09 over Aug stress text where they conflict. Conviction/status frontmatter **not** touched.

**6 live theses at confirmed severity ≥3.** Worst name is High-weight **000660**: HBM4 share evidence conflicts (Damnang ~38% vs industry 60–70%) and the LOW trigger cannot fire on share-loss-at-rising-price (+121% HBM4 contracts). Memory sleeve **SNDK / 285A** still lack Conviction Triggers while YMTC/CXMT print global share. Full-weight **NBIS** carries an unresolved Nov power/funding binary. **AEHR** Insight #2 (WLBI non-substitutable) is narrowed to wafer-stage by Teradyne Titan HP + Sonoma≠WLBI. **6857** Risk #1 covers test-time compression, not HBM4 volume deferral from the backend-tool slip.

## At-risk scoreboard (confirmed severity)

| Rank | Ticker | Status | Conv | Live | Sev | Verified | Action | Top weakness |
|---|---|---|---|---|---|---|---|---|
| 1 | 000660 | active | medium | High | 4 | 1/3 refute (share print contested; trigger gap unrefuted) | deepen | LOW trigger needs Samsung >35% **AND** HBM −10% YoY — Damnang path (share↓, price↑) fires neither; Risk #1 at >30% inconsistent |
| 2 | SNDK | active | medium | Low | 3 | 1/3 refute (YMTC #5 rev / eSSD unqual) | deepen | No Conviction Triggers; YMTC #3 bits + S&P BBB landed with nowhere to fire; HBF samples still 2027 |
| 3 | 285A | active | medium | Low | 3 | 1/3 refute | deepen | No Conviction Triggers; YMTC overtook Kioxia on Q2 bits; Industry #16 walls under test |
| 4 | NBIS | active | medium | Full | 3 | 0/3 refute | monitor | Full sleeve priced for >4× power build with no active-MW disclosure; funding gap / CRWV-style leverage is the Nov binary |
| 5 | AEHR | active | medium | Low | 3 | 1/3 refute (LOW WLBI unfired) | monitor | Insight #2 "incumbents cannot do high-power stress" fails at package (Titan HP); Sonoma follow-on is PLBI≠WLBI |
| 6 | 6857 | active | medium | Low | 3 | 1/3 refute | deepen | Risk #1 = test-time compression; HBM4 backend slip → volume deferral unmodelled; FORM–TER HBM collab live |

## Rest of book (one line)

| Ticker | Sev | Action | Note |
|---|---|---|---|
| PLTR | 2 | hold | High; NHS MEDIUM (d) evidence-touched Oct 5; US commercial +149% intact; multiple is the residual — external: UBS Buy / known Databricks Genie Ontology bear already in thesis |
| NVDA | 2 | hold / deepen Triggers | High; Rubin HBM mix is supply risk not demand break; industry still SK 60–70% / Samsung 25–30%; **no Conviction Triggers section** |
| LRCX | 2 | brief pre-21 Oct | High; DB WFE $154/$217/$270 vs vault heuristic $135/$156 — bullish for install wave, stale priced-in table |
| AMAT | 2 | hold | High; EPIC founding + HBM packaging share claim vs Lam; same WFE heuristic refresh |
| KLA | 2 | brief pre-28 Oct | High; Camtek >$800M AP peer colour; Catalysts still keyed to $156B CY27 |
| MRVL | 2 | compare / deepen | Medium; Alaska E/A is a copper scale-up **hedge** vs CRDO/ALAB, not a break; custom/Celestial binaries unchanged |
| NET | 2 | hold | Medium; AI Search billing + Web Search API — residual known |
| SPCX | 2 | hold | Medium; Terafab/JETI optional; Group-1 lock ~24 Oct calendar |
| DRAM | — | out of scope | Roundhill Memory ETF — no thesis; possible in-sleeve Samsung/MU hedge if basket confirmed |

## Cluster-peer stress

**Memory / HBM cluster (000660, SNDK, 285A, DRAM, NVDA attach):** cluster-wide. CXMT ~10% DRAM + 4F² server end-2026 and YMTC #3 NAND bits challenge Industry #16 "walled parallel market." HBM4 share conflict + backend slip couple 000660 → 6857 (test volume) → NVDA (Rubin mix). Idiosyncratic first: 000660 LOW-trigger design gap. Cluster-wide second: China share + 2028 supply response (Nanya Fab 5A + CXMT).

**WFE / test vs memory (LRCX, AMAT, KLA, 6857 vs 000660, DRAM):** portfolio construction. Book is long both sides of the 2027 DRAM tool-install wave (DB $217B). Not an idiosyncratic thesis break for any single WFE name; it is a book-level hedge gap.

**Neocloud (NBIS, SPCX):** idiosyncratic. NBIS Full-weight power/funding binary; SPCX residual known. CRWV ~15% yields is peer read-across into the NBIS Nov print, not a SPCX break.

**AEHR vs 6857/TER:** idiosyncratic. Package-level burn-in substitutes (Titan HP) narrow AEHR Insight #2 without firing the LOW (native multi-wafer WLBI) trigger.

## External evidence summary

| Bucket | Tickers | Mode |
|---|---|---|
| high conviction | PLTR, NVDA, LRCX, AMAT, KLA | performed (one WebSearch batch each theme) |
| medium / fragile | 000660, SNDK, 285A, AEHR, NBIS, 6857, MRVL, NET, SPCX | vault-only (`skipped-med-low`); 000660/memory also covered by the NVDA/HBM external batch |

External corroboration: industry still prints SK Rubin HBM4 ~60–70% / Samsung ~25–30% (Korea Herald / TechTimes Jun–Oct colour) — **Damnang 38% remains a vault-blind-spot hypothesis, not Street consensus**. DB WFE $154/$217/$270 confirms the vault's 2026-10-15 intel note. PLTR bears remain multiple + Genie Ontology / DeployCo — already inside the thesis.

## Verify pass (severity ≥3)

| Ticker | Skeptic attempt | Outcome |
|---|---|---|
| 000660 | "Industry 60–70% falsifies Damnang; DieBrief = timing not yield" | Share loss **contested** (1 refute). Trigger design gap **unrefuted**. Keep **4**. |
| SNDK | "YMTC #5 revenue + no eSSD qual = Industry #16 holds; BBB strengthens solvency" | China-as-enterprise conflation partly refuted. Missing Triggers + HBF 2027 unrefuted. Keep **3**. |
| 285A | Same China refute | Keep **3**. |
| NBIS | "Sold-out + prepay stack; no miss printed yet" | No miss printed, but Full-weight with undisclosed active MW into Nov is the fragility. 0/3 hard refute. Keep **3**. |
| AEHR | "LOW WLBI unfired; Sonoma re-order supports demand" | Moat narrowed not killed (1 refute). Keep **3**. |
| 6857 | "Backend slip is DRAM-first capital allocation; EPIC seat positive" | Volume-deferral timing uncertain (1 partial). Risk-map gap unrefuted. Keep **3**. |

## What this sweep did not do

- Did **not** change conviction or status frontmatter on any thesis.
- Did **not** invent prices, share prints, or fire triggers not in-file.
- Did **not** expand scope beyond the Live Portfolio Holdings table.
- **DRAM** Roundhill ETF skipped (no thesis) — noted as out-of-scope ETF sleeve.
- Did **not** queue Grok Build / `_Inbox/grok-build-queue/`.
- Per-thesis stress notes + Tier-B Log entries only for confirmed severity ≥3 (6 names). Followups deduped against 2026-10-15 surface Open rows (no new Open rows where surface already covers deepen/brief).
- Did not run full Phase 4 manifests per name (batch noted here).
