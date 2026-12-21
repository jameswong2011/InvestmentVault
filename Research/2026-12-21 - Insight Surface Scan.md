---
date: 2026-12-21
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-21 (section-targeted, unscoped, active-book focus, incremental vs 18 Dec)

## Thesis Delta

The book has not changed. The Holdings table in [[Live Portfolio]] (re-read 21 Dec ~19:07 AEDT) still has seven rows: `000660`, `NBIS`, `ANT`, and the `BTCUSD` short at Full (25%+); `NET`, `PANW`, and `MRVL` at Medium (3.5–10%). Its marks remain the **8 Dec 09:06 FMP refresh**, now **13 days stale**.

Since the 18 Dec scan (~19:05 AEDT), the vault absorbed its largest single-day evidence influx of the month:
- **10 new Research notes filed and synced today (21 Dec 17:06–17:08 AEDT)** across 12 theses and 9 sectors (`_graph.md` and `_hot.md` updated at 17:08), clearing several carries from the 18 Dec scan (NET $8.6B AI deal, ANT lockup calendar, ANT GPU offtaker deep-dive, 000660 buyback close).
- **Daily Intel resumed full cadence**: 19–21 Dec X Intel, Theme Tracker, Quartr Brief, Trade Report, plus 20 Dec Themes Weekly and Vault Health lint, and **21 Dec News Brief + `.data/news_stories/2026-12-21-0633.json`** (first sweep since 15 Dec).
- **`_catalyst.md` rebuilt on 20 Dec 09:50 AEDT**.

Five material developments arrived since 18 Dec:

1. **ANT passive index bid likely spent at Friday's close ahead of the 5 Jan–2 Feb lockup wall.** ANT surged **+12.78%** on Friday 18 Dec US close to a record **$155.07** on 564.6M shares (vs 135.7M prior session; move alert fired 19 Dec 09:02 AEDT / 06:02 +08:00), likely absorbing JPMorgan's estimated **~$19B (~153M shares)** Nasdaq-100 passive buying before Monday's open. Today's 424B4 lockup deep-dive confirms 15 Dec (up to 303M / 6.0%) has passed, **5 Jan 2027** (up to 6.0% for other holders) is next, followed by 19 Jan (+7.0%) and 2 Feb (+7.0%, ~1.3B–1.63B cumulative), with the largest release (up to 35% certain parties / 12.5% others) tied to undated FY2026 results. Separately, American Compute's deep-dive confirms **$186.2B of $900.9B** commitments are terminable/conditional and KBRA rates Anthropic **BB+**.
2. **MRVL–LITE $115B stock swap faces an anticipated FTC Second Request and a $3.2B break fee.** Updated takeover filings lodged Thursday (filed today at 17:07) show both companies expect an FTC Second Request before the initial HSR waiting period expires **today, 21 Dec**, with China approval also still outstanding. Marvell alone owes the **$3.2B regulatory break fee** if blocked, and Lumentum is a prerequisite for Marvell's 2031 combined targets ($115B rev, >$35 adj. EPS).
3. **000660 lagged SMH by −13.0% over 1W as its ₩20.01T buyback ended and 2027 estimates split.** Trade Report (21 Dec) attributes the drop to a memory-wide selloff (MU −8.4% vs SMH; 18 Dec MU −6.22%, SNDK −8.30%, DRAM −5.50%), leaving **4.6pp of SK Hynix underperformance unexplained**. SK Hynix's second buyback closed Thursday (16.3M shares / ₩20.01T; half cancelled, half employee comp), removing the corporate bid as Citi cut 2027 OP by 5.6% and JPM cut both price targets on 15 Dec (vs Mirae Asset ₩420.9T / top bull ₩481T). Meanwhile Micron's CEO said 2027 HBM TAM triples YoY toward $200B and Micron is sold out for CY27, leaving overflow to SK Hynix. The **31 Dec 2026** 16-Hi Kinex qualification deadline is 10 days away.
4. **NBIS and NET linked operationally while financing and insider-supply tensions widen.** NBIS cleared Spartanburg County permits for **CLT1 (50 MW)** and signed a **Cloudflare tie-up**, yet Baird cut NBIS Outperform → Neutral (PT $200 → $110) on DC delays and 2027 funding needs. NBIS still rallied **+12.9% vs SKYY over 1W** on theme-wide Nvidia financing talk (CRWV +23.3%, ORCL +12.5%) with zero new NBIS funding disclosure. NET's **$8.6B / 7-year** frontier-AI deal (~$1.2B/yr from Q2 FY27, ~$2.3B capex) is now filed as Research, sitting alongside officer sales (CFO Seifert $4.5M / 11%; Zatlyn $35.6M / 26%) at ~40× sales and the unresolved question of whether the unnamed counterparty is ANT.
5. **BTC short (Full) and PANW (Medium) carry unmanaged risk/coverage gaps into year-end.** BTC (~$43,264 on 17 Dec refresh, below Strategy's $46.4K basis) still lacks `## Conviction Triggers` / cover rules; PANW (+5.82% move alert 19 Dec) still has zero earnings notes filed after EVP/CPTO Lee Klarich's $20.7M (14%) sale.

No conviction or status field was changed by this scan.

## Summary

| Rank | Ticker (Weight / Conv.) | Core opportunity / tension | Expected impact | Next command |
|---:|---|---|---|---|
| 1 | **ANT** (Full / medium, draft) | ~$19B Nasdaq-100 passive bid likely spent at $155.07 (+12.78% Fri close, >$148.57 avg PT) ahead of 5 Jan–2 Feb lockup (~1.3B–1.63B sh) & BB+ offtake reality | High | `$deepen ANT` → `$retro 1w ANT` |
| 2 | **MRVL** (Medium / medium) | Anticipated FTC Second Request (HSR expires 21 Dec) + China pending puts $3.2B MRVL-borne break fee & 2031 plan in focus; tape still +13.1% since 5 Dec | High | `$stress-test MRVL` + `$transcript MRVL --event 740045` |
| 3 | **000660** (Full / low) | −13.0% vs SMH (−4.6pp vs MU unexplained) as ₩20.01T buyback closes, Citi/JPM split from Mirae ₩420.9T, and 31 Dec 16-Hi Kinex window closes in 10d | High | `$retro 1w 000660` + `$transcript MU --event 832670` |
| 4 | **NBIS × NET** (Full / Medium) | NBIS +12.9% vs SKYY on unverified Nvidia financing chatter despite Baird $200→$110 cut; NET $8.6B deal filed amid officer sales + ANT counterparty concentration risk | Medium–High | `$deepen NBIS` + `$transcript NET --event 837534` |
| 5 | **BTC short & PANW** (Full / Medium) | BTC short below $46.4K Strategy basis with no cover/Conviction Triggers into holiday liquidity; PANW +5.82% after $20.7M EVP sale with zero earnings notes filed | Medium | `$deepen BTC-CRYPTO` + `$transcript PANW` |

## Ranked opportunities

### 1. ANT: post-index-rebalance air pocket meets the 5 Jan–FY26-results lockup calendar and BB+ offtake terms

- **What's new vs 18 Dec**: Friday's +12.78% close at **$155.07** on 564.6M shares (4.2× prior volume) likely front-loaded JPMorgan's estimated ~$19B (~153M shares) Nasdaq-100 passive demand before Monday's 21 Dec open, pushing ANT above the $148.57 average analyst target ([[Research/2026-12-21 - ANT - JPMorgan 19 Billion Index Buying Nasdaq-100 Monday - News]]). Today's staged lockup deep-dive ([[Research/2026-12-21 - ANT - Anthropic Lockup Calendar Every Unlock Date to Nov 2027 - Deep-Dive]]) confirms 15 Dec (up to 303M / 6.0%) has passed, **5 Jan 2027** (up to 6.0% for other holders) is next, followed by 19 Jan (+7.0%) and 2 Feb (+7.0%, ~1.3B–1.63B cumulative), with the largest release (up to 35% certain parties / 12.5% others) triggered at undated FY2026 results. American Compute's deep-dive ([[Research/2026-12-21 - ANT - Anthropic as a GPU Offtaker - Deep-Dive]]) documents **$186.2B of $900.9B** commitments as terminable/conditional (SpaceXAI $120.5B cancellable on 90d after Jan/Mar 2027; Nscale $44.6B financing/delivery-contingent; Lambda $34.9B of $41.3B terminable) and KBRA's **BB+** speculative-grade rating. Pretraining-research blocks on the next Opus drew developer/policy backlash ([[Research/2026-12-21 - ANT - Anthropic Restricting AI Research Safety or Kneecap Competitors - News]]). The $17B Nvidia debt talks (LOW #2 recourse test) remain unfiled.
- **Model trigger**: `[G-13]` expectations (price >$148.57 target embeds sustained momentum after forced buying ends), `[G-8]` capital allocation / `[G-10]` base rate (staged post-IPO supply + BB+ off-balance-sheet barbell), `[G-3]` reflexivity (index-flow spike creating post-reconstitution asymmetry).
- **Falsifier**: ANT holds above $155.07 through the 5 Jan 2027 unlock with <5% realized secondary sales across Dec/Jan tranches, AND Q4/Q1 prints confirm compute ≤50% of revenue and ≥$28B Q1 revenue.
- **Priced-in check**: `genuinely non-consensus on flow reversal` — `Sectors/Frontier AI Model Labs` Investor Heuristics emphasize realized revenue per compute dollar over headline commitments; near-term consensus treats Monday's Nasdaq-100 entry as an ongoing bid rather than a spent flow event entering a multi-tranche unlock.
- **Expected impact**: High (Full position, still `status: draft`, no supply trigger).
- **Suggested approach**: Run `$deepen ANT` to reconcile 424B4 exact share counts and test the $17B Nvidia debt talks against LOW #2, then `$retro 1w ANT` after Monday's post-reconstitution tape.

### 2. MRVL: anticipated FTC Second Request and $3.2B break fee on the $115B Lumentum swap

- **What's new vs 18 Dec**: Updated takeover filings lodged Thursday ([[Research/2026-12-21 - MRVL Marvell - Lumentum Deal FTC Second Request and 3.2 Billion Break Fee - News]]) state both Marvell and Lumentum anticipate an **FTC Second Request** before the initial HSR waiting period expires **today, 21 Dec**, with **China approval also outstanding**. The $115B stock swap (4.5 MRVL per LITE) imposes a **$3.2B regulatory break fee payable by Marvell** if blocked, and Lumentum is a prerequisite for Marvell's 2031 combined targets ($115B rev, >$35 adj. EPS). Meanwhile the desk's "paid for" watch still reads **+13.1% since 5 Dec** (above the +2% to +7% expected band), and Q3 FY27 (2 Dec, Quartr `740045`) remains unfiled in Research while HIGH leg 3 / LOW leg 4 wait on it.
- **Model trigger**: `[G-9]` loss asymmetry ($3.2B cash break fee + 2031 plan reset borne solely by MRVL on a block, whereas LITE receives MRVL stock or $3.2B), `[G-8]` capital allocation (mega-M&A regulatory tail risk), `[G-13]` expectations (tape +13.1% + BofA $200 Buy pricing smooth close).
- **Falsifier**: FTC lets HSR expire without a Second Request (or clears via narrow remedy) AND China/SAMR approves on schedule without threatening the end-2027 close.
- **Priced-in check**: `genuinely non-consensus` — Trade Report (21 Dec) flags the crowd shifted toward valuing scarce laser-supply bargaining power; `Sectors/Custom Silicon & Networking Semiconductors` Investor Heuristics focus on disclosed production economics and attach retention, not multi-continent antitrust break-fee risk.
- **Expected impact**: High (Medium live holding with asymmetric $3.2B cash downside).
- **Suggested approach**: Run `$stress-test MRVL` to price the antitrust-block / $3.2B break-fee scenario against standalone custom silicon, and `$transcript MRVL --event 740045` to file Q3 FY27.

### 3. 000660: −13.0% relative selloff collides with buyback end, 2027 analyst split, and 31 Dec Kinex deadline

- **What's new vs 18 Dec**: Three Research notes filed today (17:07) sharpen the cycle tension: (a) MU's CEO projected 2027 HBM TAM tripling YoY toward $200B with Micron sold out for CY27, leaving overflow to SK Hynix ([[Research/2026-12-21 - 000660 SK Hynix - HBM Triples in 2027 as Sold-Out Micron Leaves Overflow - News]]); (b) yet MU fell −6.22% post-print, SNDK −8.30%, DRAM −5.50%, and Trade Report (21 Dec) flags **000660 −13.0% vs SMH over 1W** (−4.6pp worse than MU's −8.4%, unexplained); (c) SK Hynix's **second buyback closed Thursday** (16.3M shares / **₩20.01T**, half cancelled, half employee comp) just as sell-side 2027 OP estimates split violently — Mirae Asset ₩420.9T / top bull ₩481T vs **Citi −5.6% cut** on weaker 1H demand and **JPM cutting both targets** on 15 Dec expecting lower 2027–28 OP ([[Research/2026-12-21 - 000660 SK Hynix - Second Buyback Closes as Analysts Split on 2027 Earnings - News]]); (d) **10 days remain until 31 Dec 2026**, when the written 16-Hi BESI Kinex qualification window closes (missing kills that HIGH conjunction leg); (e) MU FQ1 transcript (`.data/desk/transcripts/832670.txt`) is still unfiled. Sizing mismatch persists: **Full (25%+)** weight on a **low-conviction** thesis.
- **Model trigger**: `[G-13]` expectations (tape pricing 2028 commodity-DRAM downturn — Omdia −12% 2028 / −30% 2029 — despite 2027 HBM sellout), `Industry #7 / #9` (Semiconductors: spot-to-contract pass-through and cycle-peak multiple compression), `[G-9]` loss asymmetry (Full weight + low conviction + corporate buyback bid now gone).
- **Falsifier**: Q1 2027 server-DRAM contract resets clear flat-to-up QoQ (refuting Citi/JPM 1H27 softness) AND 16-Hi Kinex qualification passes before 31 Dec 2026.
- **Priced-in check**: `partially priced` — `Sectors/DRAM & HBM Memory` Investor Heuristics weight committed bits taken at reset price over multi-year headlines; the −13% relative selloff prices peak-margin skepticism, but the 4.6pp lag vs MU and ended buyback bid require `$retro` attribution.
- **Expected impact**: High (Full live holding, low conviction).
- **Suggested approach**: Run `$retro 1w 000660` to decompose the −13.0% vs SMH / −4.6pp vs MU lag, and `$transcript MU --event 832670` to file the cached MU FQ1 call.

### 4. NBIS × NET × ANT: cross-holding AI-infrastructure concentration and financing-form divergence

- **What's new vs 18 Dec**: Two Research notes filed today (17:07) tie NBIS and NET directly: (a) **NBIS** cleared Spartanburg County permits for **CLT1 (50 MW)** and signed a **Cloudflare tie-up**, yet Baird downgraded NBIS Outperform → Neutral (PT $200 → $110) on DC delays and 2027 funding needs ([[Research/2026-12-21 - NBIS - CLT1 Permits Cleared and Cloudflare Tie-Up - News]]). Despite that cut, NBIS rallied **+12.9% vs SKYY over 1W** alongside CRWV (+23.3%) and ORCL (+12.5%) on unverified Nvidia financing talk, with zero change to NBIS's own funding terms (Trade Report 21 Dec); (b) **NET's $8.6B / 7-year** frontier-AI deal (~$1.2B/yr, ~40% of current ~$3B sales, ramping Q2 FY27, ~$2.3B capex) is now filed as Research ([[Research/2026-12-21 - NET Cloudflare - 8.6 Billion AI Deal and Raised 2026 Outlook - News]]), sitting beside officer sales (CFO Seifert $4.5M / 11% filed 17 Dec + Zatlyn $35.6M / 26%) at ~40× sales; (c) ANT's GPU Offtaker deep-dive highlights conditional/terminable neocloud contracts — raising both a read-across to NBIS's $40–45B 2027 capex funding (`Neoclouds` Investor Heuristics: $17–20B advances) and the unresolved concentration check on whether **NET's unnamed $8.6B counterparty is ANT** (stacking three live holdings onto one BB+ counterparty).
- **Model trigger**: `[G-3]` reflexivity (theme-wide +12.9% NBIS / +23.3% CRWV rally on unverified Nvidia financing talk), `[G-8]` capital allocation (NBIS 2027 funding gap + NET ~$2.3B capex vs insider supply), `[G-5]` governance / `Lens - Management & Culture §4` (NET CFO + co-founder selling into 40× sales deal), `[G-14]` Jevons paradox / `Value Layer Monopoly` (edge CPU monetization for AI agents at NET).
- **Falsifier**: NBIS closes contract-backed debt below ~7.0% (beating CRWV's 7.4% IG loan) with binding prepayments, AND NET confirms its $8.6B counterparty is an IG hyperscaler/lab other than ANT at >60% incremental gross margin.
- **Priced-in check**: `partially priced` — NBIS's +12.9% relative move prices financing relief ahead of terms; NET at ~40× sales prices the $8.6B ramp as durable while underweighting counterparty concentration and officer selling.
- **Expected impact**: Medium–High (Full NBIS + Medium NET + Full ANT cross-exposure).
- **Suggested approach**: Run `$deepen NBIS` (stress-test 2027 funding vs CRWV 7.4% and ANT offtake contingencies) and `$transcript NET --event 837534` (verify $8.6B deal terms/capex/counterparty).

### 5. BTC short & PANW: unmanaged exit rules on a winning Full short + unscored Medium holding

- **What's new vs 18 Dec**: Carry-over risk/hygiene gap entering thin holiday markets: (a) **BTC short (Full 25%+)** sits at ~$43,264 (17 Dec numbers refresh; −13% since 10 Dec, below Strategy's $46.4K basis and $51.8K realised price) with **no `## Conviction Triggers` section** and no pre-committed cover/take-profit rule; (b) **PANW (Medium 3.5–10%)** triggered a **+5.82% move alert** (19 Dec europe-close) immediately after EVP/CPTO Lee Klarich sold **$20.7M (14%)** (filed 17 Dec), yet remains held Medium since 5 Dec with **zero PANW earnings notes ever filed** and its named falsifier (FY27 organic guide at Q4, Aug 2026) unscored.
- **Model trigger**: `[G-9]` loss asymmetry (short convexity in holiday-thin crypto tape without a cover rule), `[G-5]` governance (PANW $20.7M officer sale + zero-transcript blind spot).
- **Falsifier**: Explicit cover/stop triggers added to `BTC-CRYPTO` and latest PANW earnings transcript filed to baseline organic growth.
- **Priced-in check**: `already consensus` on BTC drawdown; `unverified` on PANW organic deceleration (no primary transcript in vault).
- **Expected impact**: Medium (Full short + Medium long).
- **Suggested approach**: Run `$deepen BTC-CRYPTO` to add explicit Conviction Triggers / cover levels, and `$transcript PANW` to eliminate the earnings-note blind spot.

## Cross-holding supply chain & macro exposure

- **Shared frontier-lab counterparty cluster (`ANT` Full + `NBIS` Full + `NET` Medium)**: ANT's BB+ rating and terminable neocloud contracts ($186.2B of $900.9B) directly frame NBIS's 2027 financing hurdle; if NET's unnamed $8.6B counterparty is ANT, three live positions share one credit/demand bottleneck.
- **Shared AI-hardware & memory cycle (`000660` Full + `MRVL` Medium)**: Today's News Brief also flagged JPM cutting Nvidia's 2028 CoWoS demand forecast by 11% (and TSMC CoWoS −5% 2027 / −6% 2028 per Trade Report) and Nvidia proposing to take the first $5/hr of overseas GPU rental revenue — a macro read-across to both memory multiples (`000660`) and neocloud unit economics (`NBIS`).
- **Natural hedge**: `BTCUSD` Full short remains the book's primary liquidity/risk-off offset, but lacks a mechanical cover rule.

## Catalyst skim (next ~2 weeks, read-only from `_catalyst.md` 2026-12-20)

| Date | Ticker (Book) | Event | Original TZ / Source | Impact / Thesis test |
|---|---|---|---|---|
| **Mon 21 Dec 2026** | **ANT** (Full) / CRWV | Nasdaq-100 inclusion (ANT) & deletion (CRWV) before US open | US market open (`_catalyst.md` 20 Dec; Reuters) | Major — ~$19B passive bid likely front-loaded at 18 Dec close; watch post-open air pocket |
| **Mon 21 Dec 2026** | **MRVL** (Medium) / LITE | Initial HSR waiting period expires; both anticipate FTC Second Request | US filing date (21 Dec Research note) | Major — confirms prolonged US + China antitrust path; $3.2B MRVL break fee |
| **Thu 31 Dec 2026** | **000660** (Full) | 16-Hi BESI Kinex qualification window closes | Calendar Q4 2026 (`_catalyst.md` 20 Dec) | Major — missing kills one leg of written HIGH conjunction |
| **Thu 31 Dec 2026** | AEHR (Active) / SKM (Mon.) | AEHR $10M+ SiPh order window closes; SKM Korean Sovereign AI final award | Calendar CY2026 (`_catalyst.md` 20 Dec) | Minor — AEHR miss closes HIGH path |
| **Sat 2 Jan 2027** | **NET** (Medium) | Belgium 1.1.1.1 resolver withdrawal (court order, €100k/day, appeal pending) | CET / EU (`_catalyst.md` 20 Dec) | Minor — revenue nil, first forced exit |
| *Just outside: Mon 5 Jan 2027* | **ANT** (Full) | Next dated lockup release (day 48: up to 6.0% for other holders; Invezz cites ~303M) | US trading date (`_catalyst.md` + 21 Dec Deep-Dive) | Major — next supply test after 15 Dec |
| *Just outside: 12–15 Jan 2027* | GAW (12 Jan 07:00 UTC), TSM (14 Jan 06:00 UTC), NET page-insights default-on (15 Jan), RELIANCE (15 Jan 14:30 UTC) | Earnings & product milestone cluster | Quartr UTC (`_catalyst.md` 20 Dec) | TSM FY27 capex ≥$70B tests HIGH-reaffirm; book-moving week is 27–28 Jan (FOMC + 000660) |

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| `[G-13]` expectations | #1, #2, #3 | Core — discriminating price vs catalyst timing |
| `[G-8]` capital allocation | #1, #2, #4 | Carry — M&A break fee, lockup supply, 2027 DC capex |
| `[G-9]` loss asymmetry | #2, #3, #5 | Core — $3.2B break fee, Full/low mismatch, unhedged short |
| `[G-3]` reflexivity | #1, #4 | Narrowed vs 18 Dec (2 of 5 ideas; no longer blanket) |
| `[G-5]` governance, `Lens - Management & Culture §4` | #4, #5 | NET + PANW officer sales |
| `[G-10]` base rate | #1 | Post-IPO staged lockup supply |
| `Industry #7 / #9` (Semiconductors) | #3 | DRAM spot-to-contract pass-through |
| `[G-14]` Jevons paradox, `Value Layer Monopoly` | #4 | **First `[G-14]` fire in 8 scans** (NET edge CPU monetization for AI agents) |
| Never fired | `[G-12]` cohort economics, `Lens - Automation & AI Readiness` | Monitor `[G-12]` blind spot on SaaS/cyber (`NET`, `PANW`) |

## Registry drift

The news sweep resumed today (`2026-12-21-0633.json`: 207 stories, all score ≥8, first log since `2026-12-15-0716.json`). Single-day resumption does not yet clear the ≥3-distinct-day threshold for new proposals, so the 15–18 Dec proposals carry (`ant-supply`, `ai-rvg`, `orcl-funding`, `clickhouse-mark`, `ant-gpu-debt`, and re-enabling `x-btc`), with **two new high-score themes to watch** across the next 2–3 sweeps: `mrvl-lite-antitrust` (FTC Second Request / SAMR) and `nvda-overseas-rental-split` (Nvidia $5/hr overseas GPU revenue share). Proposals only; `_watchers.md` untouched.

## Coverage gaps

⚠️ Quartr MCP unavailable to this run; the Phase 2.7 GICS blind-spot census was skipped.

## Hygiene

- Vault-wide lock acquired through `vault_lock.py` (reclaiming expired 20 Dec `$event-sweep` lock), verified before writes, and released on exit. No `.rename_incomplete.*` markers.
- `Live Portfolio.md` marks remain from **8 Dec 09:06 (FMP)** — **13 days stale**; thesis numbers are from 17 Dec.
- Section extraction over all **115 theses** reported **0 missing sections**; extraction over **55 sector notes** reported **2 missing-section notices** (`Key industry questions` / `Competitive dynamics` — template drift to note for `$lint`).
- News sweep resumed 21 Dec 06:34 AEDT (`2026-12-21 - News Brief.md`, `.data/news_stories/2026-12-21-0633.json`).
- Unfiled carry reduced (NET $8.6B deal, ANT lockup calendar, ANT GPU offtaker, 000660 buyback all filed today); remaining unfiled carries: **MU FQ1 transcript** (cached at `.data/desk/transcripts/832670.txt`), **MRVL Q3 FY27** (Quartr `740045`), **PANW earnings** (zero notes filed), **ANT $17B Nvidia debt talks**, **CRWV $4.3B IG loan**, **ClickHouse $25B round**, **32GB DDR5 spot series**.
- ⚠️ `_followups.md` over 50 open entries (**124 open entries**) — review/resolve backlog. Active-book `surface ·` entries updated in place (no duplicates stacked).
- No conviction or status changes. No Grok Build queue items.

> **Graph update deferred**: run `$graph last` to register this note.
