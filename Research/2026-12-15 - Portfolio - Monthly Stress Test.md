---
date: 2026-12-15
tags: [research, stress-test, portfolio]
source: vault synthesis
source_type: stress-test
scope: live-book
verify_threshold: 3
tested: 7
at_risk: 6
external_evidence: performed-full + vault-only-med
live_holdings: 7
theses_tested: 7
propagated_to: [000660, NBIS, BTC-CRYPTO, ANT, NET, PANW]
---

# Portfolio Stress Test — 2026-12-15 (live book)

Monthly live-book sweep of **7 theses** (every line of the Holdings table has a thesis file; no ETFs). Modeled on [[Research/2026-11-15 - Portfolio - Monthly Stress Test]]. Conviction/status frontmatter **not** touched.

**The book is not the 15 Nov book.** After the 5 Dec rebalance the Holdings table lists 000660, NBIS, BTC short, ANT (all Full), NET, PANW, MRVL (Medium). PLTR, NVDA, SPCX, SNDK, 285A, DRAM, 6857, LRCX, AMAT, KLA and AEHR left; BTC short, ANT and PANW are new. Severity deltas below are against the 15 Nov note where the name was tested, otherwise "first test".

**6 of 7 live theses at confirmed severity ≥3 (15 Nov: 7 of 14), and all four Full-weight names are at 4.** The common thread is that the four Full positions fail on **missing or lapsed rules, not on a broken print**: SK hynix is Full at recorded low conviction with the HBM share gap down to 9 points; NBIS's Nov triggers lapsed and 2027 delivery/funding is unruled; ANT is a draft thesis with ~3.5B shares scheduled to unlock and no supply trigger; the BTC short has no short thesis or cover rule ahead of end-January proposals. NET and PANW at 3 share the pattern of no Conviction Triggers after large rallies.

**Data-freshness flag:** `Live Portfolio.md` was last refreshed **2026-12-08 09:06** (7/7 tickers, FMP), seven days old at this run. Examples: NBIS table $93.71 vs $84.29 close on 11 Dec; ANT $115.68 vs $124.74 close 14 Dec; BTC $47,748 vs ~$40.8k low on 5 Dec and ~$46–47.7k since. 1W/1M columns are a week stale. Weights (bands) are used as-is; no severity relies on a table price.

## At-risk scoreboard (confirmed severity)

| Rank | Ticker | Weight | Conv | Sev | Δ vs 15 Nov | Verified | Action | Top weakness |
|---|---|---|---|---|---|---|---|---|
| 1 | NBIS | Full | medium | 4 | = 4 | cost-of-funding refuted; delivery/funding gap not | deepen | $40–45B 2027 capex, 75–85% covered; Nscale halt for Anthropic; end-June 2027 Microsoft deadline; Nov triggers lapsed |
| 2 | 000660 | Full | low | 4 | ↑ 3→4 | near-term earnings refuted; share loss and sizing not | deepen | HBM share 44/35/21 (gap 33→9 pts); LOW leg at 35%; Full weight vs low conviction; stress case ≈ −50% |
| 3 | ANT | Full | medium (draft) | 4 | first test | near-term supply partly refuted; trigger gap not | deepen | 303M unlock today, then 303M/353M/353M/1.7B/480M; no supply trigger; draft at Full |
| 4 | BTC short | Full-Short | medium (long thesis) | 4 | first test | momentum/macro refuted; no cover rule and end-Jan BIPs not | deepen | No short thesis; price below realized $51.8k; PQ proposals end-Jan |
| 5 | NET | Medium | medium | 3 | ↑ 2→3 | growth refuted; triggers/governance not | deepen | No Conviction Triggers; Delaware injunction; Belgium DNS order; ~268x NTM |
| 6 | PANW | Medium | medium | 3 | first test | demand refuted; organic/acquired blur not | deepen | No Conviction Triggers; NGS ARR includes M&A; $4.5B all-stock deal; PAN-OS CVE |

## Rest of book

| Ticker | Sev | Action | Note |
|---|---|---|---|
| MRVL | 2 | watch | Δ = 2. Medium. Triggers exist but the HIGH legs (Google MPU/TPU contract, ≥400k Trainium units, Celestial PO) remain undisclosed; Marvell dropped UALink switch work (9 Dec); Credo AEC overlap; ~5.9x equity/sales; LITE all-stock deal at 4.5 MRVL per LITE share (18.5% gross spread) adds integration/goodwill exposure. Vault-only. |

## What changed vs 15 Nov

- **000660:** 3→4. Samsung at 35% (from 31% Q2, 21% Q1); manager cut conviction to low on 7 Dec while holding Full.
- **NBIS:** funding fear has moved from cost (CRWV loan at 7.4%) to timing (Nscale halt; Wells Fargo); price −17.1% in the week to 11 Dec.
- **NET:** 2→3 on the Delaware ruling and Belgium order; **PLTR/NVDA/SNDK/285A/6857/AEHR/LRCX/AMAT/KLA/SPCX** are off-book and not retested (their Nov findings remain open).
- **New to the book:** ANT, BTC short, PANW.

## Cluster-peer stress

**Idiosyncratic first:** NBIS delivery dates, 000660 sizing/trigger design, ANT supply schedule, BTC short rules, NET governance, PANW organic quality.

**AI-capex and funding cluster (NBIS, ANT, 000660, MRVL; PANW/NET through valuation):** the only genuine book-level correlation. One event, Nscale's financing halt on an Anthropic campus, hit NBIS −10% in a day while ANT is the tenant, so one counterparty failure sits inside two Full holdings. A neocloud credit squeeze, an AI funding scare, or a memory-price peak (JPM: 1H27) hit NBIS, ANT sentiment, 000660 and MRVL together; no thesis carries a trigger on the shared funding variable.

**Cryptography narrative (BTC short, ANT, NET):** the Anthropic/NSA statements that drove the BTC fall also involve ANT and NET as signatories; success of the short and of ANT's capability case are correlated, but the short's cover catalyst (BIP drafts, end-Jan) is independent of ANT.

**Valuation regime:** NET (~268x NTM), PANW (~120x NTM, ~27x fwd sales), MRVL (~52x NTM) are multiple-hostage names after a 1M run (NET +23%, PANW +38%).

## External evidence summary

| Bucket | Tickers | Mode |
|---|---|---|
| Full weight | 000660, NBIS, ANT, BTC | performed (WebSearch: Counterpoint/KED/Korea Times HBM share; Stocknewsroom/Yahoo/Investing.com NBIS 11–14 Dec; CNA/Economic Times/Motley Fool/IPOsight ANT lock-ups; CNBC/CoinDesk/The Block BTC 3–10 Dec) |
| medium | NET, PANW, MRVL | vault-only (`skipped-med-low`) |

## Verify pass (severity ≥3)

| Ticker | Skeptic attempt | Outcome |
|---|---|---|
| NBIS | "Prepay >100%; CRWV A- loan proves cheap debt" | Funding cost refuted; delivery and unfunded $6–11B unrefuted. 4 |
| 000660 | "2035 deals, 79.7% margin, buyback" | Near-term refuted; share-loss and sizing unrefuted. 4 |
| ANT | "First unlock absorbed; passive bid 18 Dec; bullish Street" | Not certain pressure; trigger/draft gap unrefuted. 4 |
| BTC | "AI attacks real; Fed hike; momentum" | Momentum refuted; no cover rule/BIP catalyst unrefuted. 4 |
| NET | "Q3 +39%, FY raise" | Growth refuted; triggers/governance unrefuted. 3 |
| PANW | "AI-found CVEs lift demand" | Demand refuted; organic quality unrefuted. 3 |

## What this sweep did not do

- Did **not** change conviction or status frontmatter on any thesis.
- Did **not** refresh `Live Portfolio.md` (last refreshed 2026-12-08) or rely on its prices.
- Did **not** expand scope beyond the Holdings table; off-book Nov names not retested.
- Did **not** queue Grok Build / `_Inbox/grok-build-queue/`.
- Per-thesis stress notes + Log lines only for confirmed severity ≥3 (6 names); no `_followups.md` entry (no conviction change recommended), no `_hot.md` edit, no Phase 4 manifests, no `$sync`/`$graph` run; Phase 2.45 Quartr and 2.4 graph primer not run (read-only scope by hand, same as 15 Nov).
- Housekeeping: `.agents/skills/_shared/vault_lock.py` named by the skill is absent; the helper at `.agents/skills/_shared/scripts/vault_lock.py` was used instead.
