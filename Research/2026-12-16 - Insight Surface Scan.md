---
date: 2026-12-16
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-16 (section-targeted, unscoped, active-book focus, incremental vs 15 Dec)

## Thesis Delta

The book has not changed. The Holdings table in [[Live Portfolio]] (re-read 16 Dec ~19:00 AEDT) still has seven rows: 000660, NBIS, ANT and the BTC short at Full, and NET, PANW and MRVL at Medium. Its marks are the 8 Dec 09:06 FMP refresh, now **eight days old**. The 15 Dec stress test records the gap: ANT closed $124.74 on 14 Dec against a $115.68 mark (+7.8%), NBIS $84.29 on 11 Dec against $93.71 (−10.1%).

Since the 15 Dec scan (~19:05) the vault added the **monthly live-book stress test** ([[Research/2026-12-15 - Portfolio - Monthly Stress Test]]) with six per-thesis notes, and four 16 Dec Daily Intel notes (Quartr Brief, Trade Report, Theme Tracker, X Intel). There is **no 16 Dec News Brief** and no news-story log since 15 Dec 07:16. Every Log entry kept conviction unchanged.

Three facts are new and material:

1. **The stress test put all four Full positions at severity 4**, and the reason is the same in each: missing or lapsed rules, not a broken print. 000660 went 3→4. ANT and the BTC short were tested for the first time at 4. NBIS stayed at 4. NET went 2→3 and PANW starts at 3.
2. **The stress test reconciled ANT's lock-up schedule from the prospectus**: 303M on 15 Dec, 303M on 5 Jan, 353M on 19 Jan, 353M on 26 Feb, ~1.7B two days after FY26 earnings, then 480M two weeks later (~3.49B in total) ([[Research/2026-12-15 - ANT - Stress Test]]). The thesis Risks row still carries the unreconciled 1.31B / 1.6B / 1.77B.
3. **ClickHouse raised $500M at a $25B valuation** (Bloomberg, cited in [[Daily Intel/2026-12-16 - X Intel]]; unfiled, X relay only). At NBIS's ~25% that is ~$6.25B, or ~$5.5B after dilution. The thesis carries a $15B Series D, a $3.75–4.2B headline stake and ~$1.5B at book.

Market tape (Trade Report, 16 Dec): **MU +16.3% vs SMH over one week while 000660 fell 5.9%**. MRVL is +17.4% since its 5 Dec call, above the +2 to +7% expected move. NET's $8.6B deal is "deteriorating for the case" at materiality 5/5, with the assessment withheld pending a primary passage.

No conviction or status field was changed by this scan.

## Summary

**ACTIONABLE: yes.** The stress test sets the agenda: each Full position needs written rules before its next dated event. (a) ANT's supply calendar is now known through February. The next tranche is 5 Jan, and the 1.7B earnings-linked tranche lands before either conviction test can resolve, yet the thesis is a draft with no supply trigger. The first post-unlock session (16 Dec US) is not recorded anywhere in the vault. (b) MU reports in ~37 hours after a 22-point weekly divergence from 000660, so the print reads as a share test, not a price test. (c) A $25B ClickHouse mark makes NBIS's stake roughly equal to the low end of its $6–11B unfunded 2027 capex. That is the first non-dilutive offset the vault has priced, and the thesis says it cannot be monetised before 2028. (d) NET's severity 3 was scored without the $8.6B deal.

| # | Opportunity | Book names | Status vs 15 Dec | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | ANT supply rules: schedule reconciled (303M 5 Jan → 1.7B post-earnings); draft at Full with no supply trigger; first post-unlock session unrecorded | ANT (Full) | **CARRY, new evidence** (stress test sev 4, schedule fixed) | High | `$deepen ANT` (supply triggers from stress-test draft) | Sat 19 Dec 08:00 (auction); Tue 6 Jan 01:30 (2nd tranche) |
| 2 | 000660 vs MU: MU +16.3% vs SMH, 000660 −5.9% the same week; crowd flipped on CXMT HBM3e and NAND capex cuts; sev 3→4 | 000660 (Full) | **CARRY, new evidence** | High | `$deepen 000660` (Triggers) → `$transcript MU --event 832670` | Fri 18 Dec ~08:30 |
| 3 | NBIS: ClickHouse $25B mark → stake ~$5.5–6.25B vs $6–11B unfunded 2027 capex; Nov triggers lapsed | NBIS (Full) | **NEW** (supersedes 15 Dec ORCL-only framing; ORCL leg carried) | High | `$ingest` ClickHouse round (full text) → `$deepen NBIS` (funding trigger) | Before NBIS's next financing print |
| 4 | NET: sev 3 scored without the $8.6B deal; Trade Report: FCF falsifier "moves closer" | NET (Medium) | **CARRY, new evidence** | Medium-High | `$transcript NET --event 837534` → `$deepen NET` | Before Q4 print (~11 Feb, unconfirmed) |
| 5 | BTC short: sev 4, no short thesis or cover rule; stress test supplies the inputs (realised $51.8k, PQ BIPs end-Jan, FOMC 27 Jan) | BTC short (Full) | **CARRY, new evidence** (inputs now exist) | Medium | `$deepen BTC-CRYPTO` (Triggers; reframe as short) | Before 27 Jan FOMC |
| — | MRVL: +17.4% since 5 Dec vs +2 to +7% expected ("paid for"; re-test below +2). Q3 FY27 still unfiled. Sev 2 | MRVL (Medium) | CARRY | Medium-Low | `$transcript MRVL --event 740045` | AVGO Q1 3 Mar / MRVL 4 Mar |
| — | PANW: PAN-OS patches today; sev 3, no Triggers; NGS ARR includes M&A | PANW (Medium) | CARRY | Medium-Low | `$transcript PANW --event 807348` | Wed 16 Dec |

## Opportunities

### 1. ANT: the supply calendar is now known, and the rules are still missing

- **Topic:** Write supply and float triggers into the thesis, using the reconciled prospectus schedule.
- **Why now:** The first 303M tranche became eligible on 15 Dec US (Wed 16 Dec 01:30 AEDT). The vault has no record of that session: no 16 Dec News Brief, and X Intel did not read $ANT. Most of the ~$12.7B passive bid prints at the 18 Dec closing auction (Sat 19 Dec 08:00 AEDT). The next 303M tranche follows on 5 Jan.
- **Vault connection:** (a) [[Research/2026-12-15 - ANT - Stress Test]] fixes the schedule (303M / 303M / 353M / 353M / ~1.7B / 480M) and shows the float doubling by February. The thesis Risks row still lists 1.31B / 1.6B / 1.77B (Latest Sync, 15 Dec). (b) The same note's blind spot: HIGH needs the Q4 2026 and Q1 2027 prints, and LOW needs compute above 60% of revenue for two 2027 quarters. **The 1.7B tranche opens two days after the first print, before either test can resolve.** (c) The stress note drafts a trigger: "close below the $83 IPO price on volume ≥ the 15 Dec–19 Jan unlock days, OR the 1.7B tranche opens with Q4 compute/revenue >55%, OR a cancelled or reduced Nscale or other compute-site contract." (d) The Nscale halt hit NBIS −10% in a day while ANT is the tenant ([[Research/2026-12-15 - Portfolio - Monthly Stress Test]], cluster section), so one counterparty failure sits inside two Full holdings. (e) The 15 Dec FT $98B Broadcom-arranged chip debt vs the thesis's $63B SPV is still unreconciled.
- **Model trigger:** [G-3] reflexivity (index flow vs supply) · [G-10] base rate on post-IPO lock-up tranches, applied adversarially · [G-13] expectations.
- **Falsifier:** ANT closes the 18 Dec auction at or above $124.74 (the 14 Dec close) with the first tranche absorbed. That would show supply cleared before the passive bid was spent and would weaken the case for a size trigger before 5 Jan.
- **Priced-in check:** partially priced. The dates are public. [[Sectors/Frontier AI Model Labs]] Investor heuristics treat "Anthropic is winning" as consensus. What the market has not been shown is the timing mismatch between the 1.7B tranche and the first test window, which comes from the vault's own trigger design.
- **Expected impact:** High (sizing rule on a Full draft position).
- **Suggested approach:** `$ingest` a full-text account of the 15 and 16 Dec US sessions. Then `$deepen ANT`: replace the Risks schedule with the prospectus figures and propose dated supply triggers (5 Jan, 19 Jan, 26 Feb, post-earnings) for user approval. Leave status at draft.

### 2. 000660: MU has already been bid as the share winner

- **Topic:** Read MU FQ1 as a share print for 000660, not a pricing print.
- **Why now:** MU reports Fri 18 Dec ~08:30 AEDT (Quartr 832670). Over the week, MU rose 16.3% vs SMH (+19.5% over a month) while SK hynix fell 5.9% ([[Daily Intel/2026-12-16 - Trade Report]], "Moved without flagged news").
- **Vault connection:** (a) [[Research/2026-12-15 - 000660 - Stress Test]]: severity 3→4 on Counterpoint Q3 HBM share of 44/35/21, a 9-point gap, with Samsung at the 35% LOW line and Full weight against low conviction. (b) The Trade Report narrative-shift line: the X crowd turned on SK hynix after CXMT began HBM3e mass production (6 Dec) and SK hynix cut NAND equipment orders (13 Dec). (c) X Intel (16 Dec) frames MU around buybacks: ~$35B authorised against ~$130B estimated FY27 FCF, and Mizuho's $47B 2027 MU HBM revenue estimate. Headline-only items cite $61.5B MU guidance and Samsung HBM4E pulled forward to March 2027. (d) The 13 Dec refresh carries a ~₩5T cushion (₩73T required vs ₩78T central), which a 6% server-DRAM cut would erase. Taken together, a strong MU print helps 000660 only if it comes from price. A print driven by HBM share gains is the LOW leg moving.
- **Model trigger:** Industry #10 (anchor-customer binary for follower HBM vendors) · Industry #9 (contract follows spot) · [G-9] loss asymmetry at Full size · [G-3] mean reversion vs trend.
- **Falsifier:** MU FQ1 shows server DRAM contract prices up QoQ and HBM share commentary flat, and 000660 closes at least half the weekly gap in the next KRX session.
- **Priced-in check:** partially priced. The relative move already discounts MU-specific gains. [[Sectors/DRAM & HBM Memory]] heuristic #4 (DDR5/HBM inversion right in direction, wrong in magnitude) covers price, not share.
- **Expected impact:** High.
- **Suggested approach:** Before Fri 08:30, run `$deepen 000660`: turn the stress test's forward-review rows into firing rules (Samsung ≥35% Rubin allocation; MU HBM4 first-wave share; a server-DRAM contract-price floor). Then `$transcript MU --event 832670` and score the share legs first.

### 3. NBIS: a $25B ClickHouse mark against a $6–11B hole

- **Topic:** Test whether the ClickHouse stake can be counted against 2027 funding, and write the funding trigger the Nov set lacked.
- **Why now:** ClickHouse raised $500M at $25B (Bloomberg via X Intel, 16 Dec, unfiled). At ~25% the stake is worth ~$6.25B, or ~$5.5B after dilution. One holder puts that near 20% of NBIS's market cap.
- **Vault connection:** (a) [[Research/2026-12-15 - NBIS - Stress Test]]: 75–85% prepayment-plus-asset-backed coverage leaves **$6–11B of 2027 capex unfunded**. The Nov triggers lapsed with "the ClickHouse/Avride proceeds leg not demonstrated". (b) [[Theses/NBIS - Nebius Group]] Insight #3 says the stakes are "long-dated venture optionality, pro-cyclical to the core, not a self-funding reserve". Outstanding Question 5 dates proceeds to 2027 at the earliest plus lock-up, and Nebius has said it will wait for a liquidity event. The thesis table carries a $15B Series D with ~$1.5B at book. (c) The 15 Dec ORCL debt ladder (5.5% equipment-secured, TeraWulf 8.6%, CRWV >15%) prices the alternative. A secondary sale or a margin facility on a $25B mark would be the cheapest dollar NBIS can raise. (d) The bear frame on X (NBIS as Washington Mutual, −70% drawdown) treats the stub as all-core.
- **Model trigger:** [G-8] capital allocation (monetise vs dilute) · [G-4] Perez (financial capital still marking private AI-adjacent assets up while public neocloud credit reprices) · [G-10] base rate on venture-stake monetisation timing, applied adversarially.
- **Falsifier:** The round is primary-only, with no secondary for existing holders, and Nebius restates that it will not sell or borrow against the stake before an IPO. Insight #3 then stands and the mark funds nothing in 2027.
- **Priced-in check:** genuinely non-consensus on the funding read. [[Sectors/Neoclouds & GPU-as-a-Service]] heuristics read prepayments as differentiation. The X crowd prices the stake as sum-of-parts value, not as a funding source.
- **Expected impact:** High (a Full position whose LOW case is dilution).
- **Suggested approach:** `$ingest` the Bloomberg ClickHouse report if full text exists, covering round structure, secondary component and lock-up. Then `$deepen NBIS` to write dated funding triggers: the unfunded gap closed by contract-backed debt within ~150 bp of ORCL's 5.5%, or by stake monetisation, versus primary issuance above 15% in six months. The ORCL `$transcript --event 749603` leg from 15 Dec carries.

### 4. NET: the severity score predates the deal that changed the position

- **Topic:** Re-score NET with the $8.6B, seven-year frontier-lab agreement.
- **Why now:** The 15 Dec stress test raised NET to severity 3 on missing triggers, the Delaware injunction, the Belgium DNS order and ~268x NTM. It makes **no reference to the $8.6B deal** disclosed the same day. The 16 Dec Trade Report rates the deal materiality 5/5, deteriorating, and says the FCF-margin falsifier "moves closer" on ~$1.15B of Q4 capex.
- **Vault connection:** (a) [[Research/2026-12-15 - NET - Stress Test]] (deal absent) vs [[Daily Intel/2026-12-16 - Trade Report]] narrative change #1 (take-or-pay, $7.9B dedicated CPU, $2.3B capex, first compute revenue Q3 2027). (b) The 15 Dec cluster finding: NET's cyber-hedge role now carries AI-capex beta. The Trade Report comparator is Akamai's $11.6B seven-year CPU commitment from Anthropic (Sep 2026), so ANT is a plausible counterparty, which would add a second shared factor with ANT. (c) The open 15 Dec followup on R2 Standard +23% and no Conviction Triggers.
- **Model trigger:** [G-7] ROIIC × runway · [G-8] capital allocation · [G-10] base rate on single-customer, capex-first contracts.
- **Falsifier:** The 8-K or transcript shows prepayment covering most of the $2.3B, and the counterparty is not ANT.
- **Priced-in check:** genuinely non-consensus until the primary is read. The [[Sectors/Cybersecurity]] heuristic is security plus developer platform, not compute landlord.
- **Expected impact:** Medium-High (changes what the Medium position is).
- **Suggested approach:** `$transcript NET --event 837534`, then `$deepen NET` to write first Conviction Triggers (FCF-margin floor through 2027, counterparty concentration, retention ≥122%).

### 5. BTC short: the cover rule can now be written

- **Topic:** Reframe the April long thesis as a short and write cover rules.
- **Why now:** The stress test scored severity 4 on its first test: no short thesis, no cover rule, price below realised price. It also names a dated cover catalyst, the post-quantum signature BIP proposals due end-January, alongside the 27 Jan FOMC.
- **Vault connection:** [[Research/2026-12-15 - BTC-CRYPTO - Stress Test]] (realised price $51.8k; momentum and macro legs refuted by the skeptic) · [[Research/2026-12-14 - Portfolio - Contradiction Audit - synthesis]] row 131 (one cryptanalytic factor across the BTC short, ANT and NET; the stress test confirms that the short's cover catalyst is independent of ANT) · [[_catalyst]] (the BTC dated list is past and the live test is the 27 Jan FOMC).
- **Model trigger:** [G-9] loss asymmetry (short-squeeze arithmetic) · [G-10] base rate.
- **Falsifier:** A written cover rule exists and BTC trades through it.
- **Priced-in check:** partially priced (−47.3% 1Y on stale marks).
- **Expected impact:** Medium.
- **Suggested approach:** `$deepen BTC-CRYPTO`: cover above realised ($51.8k) on a weekly close, cover on credible PQ-migration BIP progress, and review at the 27 Jan FOMC.

## Catalyst outcomes since 15 Dec

| Event (AEDT) | Landed in vault? | Where | Read for the book |
|---|---|---|---|
| ANT first post-unlock session, Wed 16 Dec 01:30–08:00 | **No.** No News Brief today; X Intel did not read $ANT | — | Gap → #1 |
| Monthly live-book stress test, 15 Dec | Yes (7 notes, Logs on 6 theses) | [[Research/2026-12-15 - Portfolio - Monthly Stress Test]] | 4 Full at sev 4 → #1, #2, #3, #5 |
| ORCL $20B raise complete (~$10B equity + $10B notes) | Trade Report (supportive for ORCL) | Trade Report #3 | Carries into #3 debt ladder |
| PANW PAN-OS patches, Wed 16 Dec | Pending | [[_catalyst]] | Carry |

## Portfolio blind spots and correlations

- **Rules, not prints.** The stress test's thesis is this scan's thesis. All four Full positions lack firing rules on their next dated event: ANT on 5 Jan, 000660 on 18 Dec, NBIS on its next financing, BTC on 27 Jan. The highest-value work this week is `$deepen`, not more reading.
- **One counterparty inside two Full positions.** A financing failure at an Anthropic campus (Nscale) hits NBIS directly and ANT as tenant. If NET's counterparty is ANT, a third position joins.
- **Private marks vs public credit.** ClickHouse at $25B and the SpaceX Rubin notes ($44B, ~40% of principal outstanding after year three; Trade Report #2) show private capital still marking AI assets up while neocloud equity and credit reprice down. NBIS sits on both sides.

## Research freshness and attention

| Holding | Size | Last vault touch | Read |
|---|---|---|---|
| 000660 | Full | 15 Dec stress Log | Sev 4; conviction low on a Full position; no firing rules |
| NBIS | Full | 15 Dec stress Log | Sev 4; Nov triggers lapsed; ClickHouse mark unfiled |
| ANT | Full | 15 Dec stress Log | Sev 4; `status: draft` while held; Risks schedule stale |
| BTC short | Full | 15 Dec stress Log | Sev 4; no short thesis |
| NET | Medium | 15 Dec stress Log | Sev 3 scored without the $8.6B deal |
| PANW | Medium | 15 Dec stress Log | Sev 3; no earnings note ever filed |
| MRVL | Medium | 12 Dec Log | Sev 2; Q3 FY27 unfiled; "paid for" watch open |

No active book thesis is in decay (>30 days untouched).

## Catalyst Calendar (next ~7 days)

| Date (AEDT) | Event | Opportunity |
|---|---|---|
| Wed 16 Dec | PAN-OS patches for older trains (CVE-2026-0342) | PANW carry |
| Fri 18 Dec ~08:30 | MU FQ1 2027 (Quartr 832670; US after close Thu 17 Dec) | #2 |
| Fri 18 Dec | ONTO investor day | Off-book |
| Sat 19 Dec 08:00 | Nasdaq-100 closing auction / quarterly expiry (ANT passive bid) | #1 |
| Tue 22 Dec 01:30 | ANT Nasdaq-100 entry effective (Mon 21 Dec US open) | #1 |
| Just outside: Sat 2 Jan / Tue 6 Jan 01:30 | NET Belgium 1.1.1.1 withdrawal / ANT second 303M tranche (5 Jan US) | #4 / #1 |

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| [G-10] base rate | #1, #3, #4, #5 | Adversarial on every idea; same pattern as 15 Dec, so watch for decoration |
| [G-9] loss asymmetry | #2, #5 | |
| [G-8] capital allocation | #3, #4 | First fire on NBIS |
| [G-3] reflexivity / mean reversion | #1, #2 | |
| [G-4] Perez | #3 | Fourth consecutive fire |
| [G-7] ROIIC | #4 | |
| [G-13] expectations | #1 | |
| Industry #9 / #10 | #2 | |
| Never fired | [G-12], [G-14], Value Layer, Automation & AI Readiness, Management & Culture | [G-14] unused for a fifth scan |

## Registry drift

No new story log since 15 Dec 07:16, so the 15 Dec table carries: `ant-supply` (priority), `ai-rvg`, `orcl-funding` (new on 15 Dec), and re-enabling `x-btc`. One addition is proposed: a `clickhouse-mark` thematic row anchored to [[Theses/NBIS - Nebius Group]] (round, secondary, IPO filing). Proposals only. `_watchers.md` untouched.

## Coverage gaps

⚠️ Quartr unavailable to this run; the GICS blind-spot census was skipped.

## Hygiene

- Vault-wide lock taken through `vault_lock.py` for the write phase only and released at the end. No `.rename_incomplete.*` markers.
- Holdings marks are from 8 Dec 09:06 (FMP), eight days stale.
- The 16 Dec News Brief is missing and there is no story log since 15 Dec 07:16. Check the n8n sweep.
- Unfiled: the ANT post-unlock tape, the ClickHouse $25B round, the NET $8.6B primary, ORCL Q2 primary, MRVL Q3 FY27, and the Samsung HBM4E pull-forward.
- `_followups.md` Open: 124 entries before this run (above the 50 soft cap). This run updated five existing `surface ·` entries in place and added none.
- `_hot.md` is ~9,500 words, above the 8,000 soft cap and under the 10,000 hard cap.
- No conviction or status changes. No Grok Build queue items.

> **Graph update deferred**: run `$graph last` to register this note.
