# Quartr MCP Contract

Consumed by: `/transcript` (**primary transcript source** — FMP is the fallback), `/event-sweep` (weekly digest; **owns the "Vault Active" watchlist** + `.data/quartr_watchlist.json`), `/catalyst` (Phase 2a-bis event enrichment for FMP-miss tickers; Phase 2a-ter conference clustering — reads the watchlist, never mutates it), `/retro` (Phase 3.3 transcript fetches), `/ingest` (web.quartr.com URL routing + document pulls), `/deepen` (primary-source channel for qualitative gap-fill), `/stress-test` (Phase 2.45 sell-side Q&A ammunition), `/compare` (Phase 1.75 same-quarter framing pulls), `/surface` (Phase 2.7 GICS coverage census), `/numbers` (Step 4b-Q standardized-statement tie-break for Revenue Growth / Gross Margin only), `/sweep` (corpus language scan — search_documents adoption curves), `/earnings-sweep` (earnings-season triage over the active-thesis universe), `/monitor` (keyword-alert surveillance; owns `.data/quartr_keywords.json`; mutations gated on explicit interactive confirmation).
Owned by: **shared** — any skill touching Quartr follows this contract instead of re-specifying resolution/fallback logic.
Governs: tool loading, company resolution, availability degradation, large-output handling, caching, and citation conventions for the Quartr MCP server (added 2026-09-09; account: Laniakea Partners, Pro).

## Division of labour (do not re-litigate per skill)

Quartr is the **primary-source layer**: transcripts (earnings AND non-earnings — investor updates, CMDs, firesides, conference appearances), filings/reports/slides, per-company event calendars, page-level citations. FMP remains the **market-data layer**: live quotes, historical prices, valuation ratios, analyst estimates, universe earnings calendar, crypto. `/numbers`, `/deepen --sync-metrics`, Live Portfolio, and `portfolio-move-alerts.py` stay FMP-only — Quartr has no price plane, its `get_company.marketCap` carries no timestamp (observed 8% stale vs live quote on NBIS 2026-09-09), and non-Claude consumers (dataviewjs, cron python) cannot speak MCP. Never mix Quartr marketCap and FMP quote-derived values in the same table.

## 1. Tool loading (every skill, before first Quartr call)

Quartr tools are deferred — schemas must be loaded via ToolSearch before calling:

```
ToolSearch query: "select:mcp__quartr__search_companies,mcp__quartr__list_events,mcp__quartr__read_transcript" (+ whichever others the skill needs)
```

Tools commonly needed: `search_companies` (resolution), `list_events` (quarter/event resolution, calendars), `read_transcript` (full/qna sections, windowed), `list_documents` / `read_document` / `search_documents` (filings), `get_event_summary` / `get_document_summary` (summaries), `get_company` (profile).

## 2. Availability probe + degradation (QUARTR_OK)

If ToolSearch surfaces no `mcp__quartr__*` tools, or the first call errors with a server/auth failure: set `QUARTR_OK=0` and take the skill's documented fallback — `/transcript` → FMP endpoints (legacy path, wholesale tier); `/catalyst` → skip Phase 2a-bis (WebSearch fallback unchanged); `/retro` → defuddle/WebFetch on public transcript pages; `/ingest`, `/deepen` → report the unavailability, proceed without. Never silently skip: emit `⚠️ Quartr MCP unavailable — using [fallback]` once per run. Headless/cron contexts may lack the server entirely; the probe makes that a degraded run, not a crash.

## 3. Company resolution (never guess IDs)

Resolution order per ticker:

1. **`quartr_id:` thesis frontmatter override** — wins unconditionally (mirrors `fmp_symbol:`).
2. **`.data/quartr_ids.json` cache** — `{"TICKER": {"id": N, "name": "...", "country": "XX"}}`. Read with jq; treat absent file as empty map.
3. **`search_companies`** with the company name from the thesis filename (`TICKER - Company Name.md` → "Company Name"), NOT the bare ticker (bare tickers collide across exchanges — the same failure class as FMP's SIVE→Silver Verde May Mining). Verify the match: returned `ticker` equals the vault ticker (or its local-code stem) OR returned `name` fuzzy-matches the filename name; prefer the country implied by the listing suffix (`.T`→JP, `.KS`/`.KQ`→KR, `.TW`/`.TWO`→TW, `.ST`→SE, `.L`→GB, `.NS`→IN, `.AX`→AU, `.TO`→CA). On verified match, write it into `.data/quartr_ids.json` (merge, don't overwrite the map). On no confident match: treat as `QUARTR_MISS` for that ticker and use the skill's fallback — do not take a wrong company.

The cache is gitignored under `.data/` and shared across all Quartr-touching skills; a resolution done once by `/catalyst` is free for `/transcript` forever.

## 4. Large outputs (transcripts especially)

Oversized MCP results do NOT stream into context — the harness persists them to a file and returns the path. **`cp` that persisted file to the destination; never retype or re-Read full transcript content through context.** Small results arrive inline; Write them to the destination file. `read_transcript` may window long calls: a `nextFromTimestamp` in the response means more paragraphs remain — loop with `fromTimestamp: <nextFromTimestamp>` and merge the `paragraphs` arrays (jq) until absent. A ~55-minute call fits one window (~80KB observed); multi-hour CMDs will not.

## 5. Transcript cache format (`.data/transcripts/`)

Quartr transcripts cache as `TICKER_QN-YYYY.quartr.json` (or `TICKER_EVENT<id>.quartr.json` for non-quarterly events) beside legacy FMP `TICKER_QN-YYYY.json` files. Combined-cache schema (built with jq from the full + qna reads):

```json
{"source": "quartr", "symbol": "TICKER", "period": "QN", "year": YYYY,
 "date": "YYYY-MM-DD", "eventId": N, "companyId": N,
 "eventUrl": "https://web.quartr.com/companies/<cid>/events/<eid>/overview",
 "full": [<paragraphs>], "qna": [<paragraphs>]}
```

`extract_transcript_signals.py` auto-detects format per file; mixed Quartr-current/FMP-prior runs are the normal case post-migration (validated 2026-09-09 on NBIS Q2-2026). Cache-first reads check `.quartr.json` first, legacy `.json` second. Legacy caches are never rewritten or deleted.

## 6. Citations + provenance

- Note-level: `source:` frontmatter carries the Quartr **event URL** (`eventUrl` above) — stable, deep-links to the event's documents. Immutable once written (CLAUDE.md).
- Claim-level: quantitative figures sourced from Quartr documents/financials tag `[Quartr]` per `_shared/provenance-tags.md` (structured, high — peer of `[FMP]`).
- Quote-level: each Quartr transcript paragraph carries a timestamped deep-link `url` — attach it to verbatim quotes in `## Source Excerpts` as a markdown link on the speaker attribution. This upgrades quotes from "trust me" to click-to-verify audio.

## 7. Anti-patterns

- **Guessing a companyId or constructing a Quartr URL by hand** — resolve via search, cite URLs the tools return.
- **Using Quartr for market data** (price, market cap, ratios) — no timestamp, no price plane; that is FMP's job.
- **Per-run re-search of already-resolved tickers** — the ID cache exists; use it.
- **Pulling full transcripts into context to summarise** — the signal script reads the cache from disk; Claude reads targeted excerpts (jq paragraph slices) for quotes, not the whole file.
- **Treating Quartr-miss as an error** — smaller/older listings may lack coverage; the fallback chain exists precisely for this.
