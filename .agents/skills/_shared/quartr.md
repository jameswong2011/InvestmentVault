---
type: shared-contract
purpose: Single source of truth for Quartr MCP resolution, watchlist taxonomy, cache, and citation. Consumed by $transcript, $filing, $event-sweep, $watchlist-sync, $monitor, $sweep, $catalyst, $ingest, $numbers, $conviction-audit, $assumptions, $exposure, $stress-test, $compare, $thesis, $retro, $surface, $lint #68–#70.
last_reviewed: 2026-12-06
---

# Quartr Contract

Quartr is the **primary-document layer** (speaker-tagged transcripts, slides, 10-K/10-Q/8-K, CMDs, firesides, conferences, filing-sourced P&L with page citations). Financial Modeling Prep remains the **market-data layer** (price, market cap, multiples, consensus estimates). Do not fetch a tape print from Quartr. Do not fetch a 10-K line item from FMP when Quartr `get_financials` is available.

MCP server: `quartr` (`https://mcp.quartr.com/mcp`). Resolve a company with `search_companies` first; never guess a `companyId`. Cite every Quartr figure with the URL the tool returns, as an inline markdown link on the value itself.

## Watchlists (canonical)

| Role | Name | id | Membership |
|---|---|---|---|
| Live research universe | Vault Active | `30182` | every thesis with `status: active` |
| Bench | Vault Monitoring | written to `.data/quartr_watchlists.json` by `$watchlist-sync` | every thesis with `status: monitoring` |
| Personal | Followed companies | `0` | **not vault state** — do not add/remove from skills |

`$watchlist-sync` is the only skill that mutates Quartr watchlists, and `$monitor` the only one that mutates keyword alerts. `$status` / `$prune` / `$thesis` remind the user to run `$watchlist-sync`; they do not call Quartr themselves (a session may lack the MCP server).

## Loading the tools

Quartr tools are deferred: load the ones a step needs with ToolSearch (`select:mcp__quartr__<tool>,…`) before the first call. A skill for which Quartr is the only source (`$filing`, `$sweep`, `$monitor`, `$watchlist-sync`) aborts when the server is absent; every other consumer degrades to the fallback its own spec names.

## Frontmatter `quartr_id:`

Integer, immutable once set (same class as `source:` — provenance, not analysis). Resolver, in order:

1. Thesis frontmatter `quartr_id:` (integer). Use it.
2. Else `.data/quartr_watchlists.json` `ids[TICKER]` (populated by `$watchlist-sync`).
3. Else `search_companies` on the **search query** below. On a unique high-confidence hit, write `quartr_id: N` into the thesis frontmatter (hygiene; not a conviction change). Ambiguous hit → ask; do not guess.

**Search query**: prefer `ticker:` frontmatter with FMP suffix stripped (`000660.KS` → `000660`, `285A.T` → `285A`, `6857.T` → `6857`). Filename ticker if frontmatter missing. Aliases (Quartr ticker ≠ vault ticker):

| Vault ticker / filename | Quartr search |
|---|---|
| `ASMI` | `ASM` (ASM International, NL) |
| `KLA` | `KLAC` |
| `SPCX` | `SpaceX` |
| `CCJ` | `Cameco` (Quartr ticker `CCO`) |
| `EINK` | `E Ink` (Quartr ticker `8069`) |
| `EDEL` | `Edelweiss` (Quartr ticker `EDELWEISS`) |
| `SKM` | `SK Telecom` (Quartr ticker `017670`) |

Do not use `fmp_symbol:` as the Quartr query (exchange suffixes are FMP-only).

## Cache

`.data/quartr/` (gitignored via `.data/`).

| Kind | Path |
|---|---|
| Transcript | `.data/quartr/transcript_{companyId}_{eventId}.json` |
| Document pages | `.data/quartr/doc_{documentId}_p{startPage}.json` |
| Event list (watchlist, dated) | `.data/quartr/events_wl{watchlistId}_{startDate}_{endDate}.json` |
| Daily ledger (every Watchlist name) | `.data/quartr/ledger.json` |

**Ledger first (2026-12-04).** The desk pulls Quartr once a day (n8n, 12:30 Sydney, `desk.py quartr`) for every Watchlist name and writes the result to `.data/quartr/ledger.json`: `generated`, `lastPullOk`, `windowStart`, `companies` (ticker → companyId), `unmatched`, and `events[]` with `id`, `ticker`, `companyId`, `eventType`, `parentEventType`, `title`, `date` (UTC), `sydneyDay`, `url`, `upcoming`, `transcriptAvailable`, `documents[]` and Quartr's `summary` exactly as returned, source links included. Read it before any `list_events` or `get_event_summary` call. When `generated` is under 36 hours old, take events and summaries inside `windowStart..today+30d` from the ledger and do not call Quartr for them; call Quartr only for what the ledger cannot hold: a window that starts before `windowStart`, conferences (`list_conferences`), full transcripts (`read_transcript`), document pages (`read_document`), and any ticker listed in `unmatched`. A ledger older than 36 hours, or absent, means the daily pull has failed: say so in the report and fall back to the MCP calls each skill specifies. The ledger is a scanning surface: its summaries remain pointers, and the citation rule below applies to them unchanged.

Promote to cache only after the payload is non-empty and parseable (same poison-cache rule as `$transcript` FMP cache). Re-runs read cache. Never commit transcript/document bodies.

## Citation and provenance

- Tag vocabulary: `[Quartr]` in `.agents/skills/_shared/provenance-tags.md`. Claim-type tags (`[transcript]`, `[10-K]`, `[IR]`) still apply; `[Quartr]` is the platform.
- MCP rule: do not present a figure as Quartr data without the returned URL as an inline markdown link on the value or phrase.
- Event Sweep Q&A extracts and Quartr-generated summaries are **triage, never evidence**. Any figure destined for a thesis goes through `$transcript` or `$filing`. Auto-`$sync` from an Event Sweep is a regression.

## Tool routing (which skill owns which call)

| Tool | Owner skill | Other consumers (read, do not invent a new skill) |
|---|---|---|
| `search_companies` / `get_company` | resolver (every skill) | — |
| `list_events` / `get_event` / `get_event_summary` | `$event-sweep`, `$catalyst` | `$transcript` (resolve event), `$retro` |
| `read_transcript` | `$transcript` | `$event-sweep` Q&A triage (cap); `$retro` in-window |
| `list_documents` / `read_document` / `get_document_summary` | `$filing` (filings and slide decks) | `$ingest` Mode A when URL is `web.quartr.com`; `$sweep` context verification |
| `get_financials` | `$numbers` Step 4c, `$filing` | `$deepen --sync-metrics` Tier 2.5, `$compare` financials |
| `search_documents` | `$sweep` (corpus adoption curves), `$conviction-audit`, `$assumptions`, `$surface`, falsifier-scan workflow | `$stress-test` Phase 2.5, `$compare` Phase 3.5, `$exposure` (confirming chain nodes) |
| `list_related_companies` | `$compare` (single-ticker expansion), `$exposure` (candidates only) | — |
| `list_conferences` / `get_conference` | `$event-sweep`, `$catalyst` | `$surface` Phase 2 |
| `list_watchlists` / `get_watchlist` / `add_to_watchlist` / `remove_from_watchlist` / `create_watchlist` | `$watchlist-sync` only | `$lint #69` reads the JSON cache, not live MCP |
| `list_keywords` / `create_keyword` / `update_keyword` / `delete_keyword` | `$monitor` only (interactive confirmation; registry at `.data/quartr_keywords.json`) | — |

Live transcripts: `$transcript TICKER --live` uses `read_transcript` `fromTimestamp` / `lastTimestamp`. Not a separate skill.

## Division of labour vs FMP vs n8n

| Need | Source |
|---|---|
| Price, market cap, EV/Revenue, forward P/E, estimates | FMP (`$numbers`) |
| Filing P&L / BS / CF, capex, FCF | Quartr `get_financials` (`$numbers` Step 4c) |
| Earnings / fireside / CMD / keynote transcript | Quartr `read_transcript` (`$transcript`); FMP fallback if Quartr has no transcript |
| 10-K / 10-Q / 8-K / 20-F | Quartr `$filing` |
| Earnings / CMD decks | Quartr `$filing TICKER slides` |
| Event calendar (all types, non-US, private SpaceX) | Quartr `list_events` on watchlists (`$catalyst` Phase 2a, `$event-sweep`) |
| Consensus EPS/revenue estimates on the calendar | FMP (Quartr has none) |
| News headlines, X, RSS | n8n Daily Intel — complementary, not a substitute |
| Quartr Edge editorials | do **not** ingest as thesis evidence (inside-view engine; `_followups.md` 2026-07-15) |

## State file

`$watchlist-sync` writes `.data/quartr_watchlists.json`, the only watchlist/id state file (there is no `quartr_watchlist.json` or `quartr_ids.json`; the companyId for a ticker is `ids[TICKER]`, and the reverse map is that object inverted):

```json
{
  "updated": "YYYY-MM-DD",
  "active_id": 30182,
  "monitoring_id": 0,
  "ids": { "NVDA": 3624, "ASMI": 11356, "KLA": 5111 }
}
```

`$lint #68` flags active/monitoring theses missing `quartr_id:`. `$lint #69` diffs `status: active` against watchlist membership recorded in this file. `$lint #70` flags when the newest `Daily Intel/*Event Sweep.md` is older than 8 days.
