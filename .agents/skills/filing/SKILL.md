---
name: filing
description: Pull a primary document from Quartr — a 10-K, 10-Q, 8-K, 20-F or equivalent filing, or an earnings / CMD / investor-day slide deck — extract thesis-delta signal, and write a research note. Use when user says "pull the 10-K", "ingest the 8-K", "filing TICKER", "pull the deck", "CMD slides", "investor day slides", or points at a Quartr report or slides URL. Not for call transcripts (those are $transcript).
---

**Codex execution:** Read `.agents/skills/_shared/codex-compat.md` first. Treat `SKILL_ARGS` as the arguments supplied with `$filing`, or infer them from the user's request when this skill is invoked implicitly.

**Follow AGENTS.md Writing Standards strictly.** Lead with what the document changes for the thesis: for a filing, the new disclosure; for a deck, the chart or claim the call transcript did not carry.

One skill for every paged Quartr document (`list_documents` / `read_document`), per `.agents/skills/_shared/quartr.md`. Calls are `$transcript`: a different object (speaker turns, not pages), a different note shape and a different length floor. A deck carries the numbers management wanted on a slide and the call carries the hedge, so when both exist for an event, read both.

## Arguments

| Form | Target |
|---|---|
| `TICKER` | latest annual filing (10-K; 20-F / annual report if non-US) |
| `TICKER 10-K` · `10-Q` · `8-K` · `20-F` | latest filing of that form |
| `TICKER slides` | latest slide deck |
| `TICKER slides --event ID` | the deck attached to that Quartr event |
| `TICKER --document ID` | a specific Quartr `documentId` (form inferred from its `documentType`) |
| a `https://web.quartr.com/` report or slides URL | parse the ids, then as above |

Ambiguous → ask. The **mode** is `deck` when the resolved `documentType` is `slide`, otherwise `filing`; the steps below branch on it only where stated.

## Step 0: Pre-flight

1. **Lock** — `ticker:TICKER`, 10 minutes, per `.agents/skills/_shared/preflight.md` Procedure 1: `python3 .agents/skills/_shared/vault_lock.py acquire --scope ticker --tickers TICKER --skill $filing --minutes 10`. Capture the token; `verify` before each later mutating shell block; `release` on every exit path after this point.
2. **Rename marker** — `.rename_incomplete.TICKER` present → hard-block per Procedure 2.
3. **Thesis probe** — `find Theses -maxdepth 1 -name "TICKER - *.md"`. No match → release and abort (`$filing` annotates an existing case; an orphan document goes through `$ingest`). Two or more → release and ask the user to disambiguate.
4. **Quartr** — load the tools via ToolSearch (`select:mcp__quartr__list_documents,mcp__quartr__read_document,mcp__quartr__get_document_summary,mcp__quartr__get_financials,mcp__quartr__list_events,mcp__quartr__search_companies`). Unavailable → release and abort: there is no fallback source for paged documents. Resolve `companyId` per the `quartr_id:` resolver in `.agents/skills/_shared/quartr.md`.

## Step 1: Locate the document

- **Filing** — `list_documents` with `companyId` and the `documentTypes` matching the request: `annual_report_10k`, `quarterly_report_10q`, `earnings_release_8k`, `annual_report_20f`, `annual_report_40f`, `earnings_release_6k`, `interim_report`, `annual_financial_statement`. Newest unless `--document` is set.
- **Deck** — `list_documents` with `documentTypes: ["slide"]`, or `list_events` with `expand: ["documents"]` when `--event` is set. Take the deck attached to the target event, else the newest.

## Step 2: Read

`read_document` paged (`startPage` / `maxPages`), following `nextPage` until the document ends or 80 pages, whichever comes first. Cache each page batch at `.data/quartr/doc_{documentId}_p{startPage}.json` (`mkdir -p .data/quartr`) only after the payload is non-empty and parseable; re-runs read the cache. `get_document_summary` is a pointer to where to read, never the source: still read the pages that feed Thesis Delta. Record `source_words` (total words read) for Step 5.

- **Filing** — also `get_financials` for the matching period (`periodType: quarterly` or `yearly`, `includeReferenceUrls: true`), restricted to the line items the thesis Key Metrics or Bull Case cite. Do not dump the statement.
- **Deck** — for pages that name a Conviction Trigger variable, keep the page's `documentDataId` (needed only if the user later asks to `save_item`; this skill never saves items unprompted). Do not run transcript language-delta analysis on slide text.

## Step 3: Thesis cross-reference

Read the thesis: Bull Case, Bear Case, Conviction Triggers, Outstanding Questions, last 5 Log entries. Mental Models gate: `[[Generalist - Overview]]` plus the Industry / Lens files the thesis's sector puts in play, under the READING PROTOCOL (a document that flatters the thesis is a prompt to look for what it omits).

- **Filing** — extract (a) risk-factor language that is new against the prior filing of the same form, if one is in Related Research or the cache, else state `no prior comparator`; (b) MD&A and segment notes that touch a named trigger or Outstanding Question; (c) reported figures that move a numeric trigger.
- **Deck** — flag (a) charts that quantify a trigger (share, MW, guide, capex); (b) roadmap slides that extend or quietly drop a named product; (c) pages that contradict the `$transcript` note for the same event, if one exists.

A touched trigger is flagged with its direction, never actioned: conviction changes stay with `$status`, and the Key Metrics table stays with `$numbers` (this skill reports the print in the research note; `$numbers` Step 4c may adopt it later).

## Step 4: Research note

| | Filing | Deck |
|---|---|---|
| Path | `Research/YYYY-MM-DD - [TICKER] [FORM] [period] - deep-dive.md` | `Research/YYYY-MM-DD - [TICKER] [event title] slides - deep-dive.md` |
| `tags` | `[research, filing, TICKER]` | `[research, slides, TICKER]` |
| Extra frontmatter | `quartr_document_id: N` | `quartr_document_id: N`, `quartr_event_id: N` |
| Evidence shape | tables, every figure tagged `[Quartr]` with its page URL | page-keyed table: page · claim · `[Quartr]` URL |
| `## Key Segments` (when `source_words` > 15,000) | Risk Factors, MD&A, segment note, subsequent events | rare: most decks are 10–40 pages and fall under the floor, so omit |

Common frontmatter: `date`, `status: active`, `sector` (from thesis), `ticker`, `source: '[Quartr document URL]'`, `source_type: deep-dive`. An 8-K earnings release may use `source_type: earnings` when it carries the quarterly signature `verify_note.py` check #8 requires (period token, two or more currency figures, a ticker-shaped token).

Body, in order: `## Thesis Delta`, `## Summary`, `## Evidence`, `## Contradiction Check`, `## Source Excerpts` (short quotes with page links), plus `## Key Segments` per the table. Wikilink the thesis. An untagged document figure is the failure `.agents/skills/_shared/provenance-tags.md` exists to catch.

## Step 5: Verify

```bash
python3 .agents/skills/ingest/scripts/verify_note.py "Research/<note>.md" --mode url \
  --source-type "<source_type>" --source-words <N> --url "<Quartr document URL>"
```

`BLOCK` (exit 2 or 3) → delete the note, keep the page cache, release the lock, report the failing check. `ADVISORY` → keep the note and surface the flags. `PASS` → continue.

## Step 6: Log and `_hot.md`

Append to the thesis `## Log` under today's `### YYYY-MM-DD` heading:

```
- Filing ingested: [FORM] [period] — [one-sentence thesis delta]. See [[Research/...]].
- Deck ingested: [event title] — [one-sentence delta]. See [[Research/...]].
```

One line, by mode. Both prefixes are deliberately non-skill-origin (`.agents/skills/_shared/log-prefixes.md` § Intentionally not in this registry): a document delta is research, so `$sync` propagates it.

`_hot.md` per `.agents/skills/_shared/hot-md-contract.md`: Active Research Thread only (same-ticker continuation rule), plus one Open Question when a Conviction Trigger was touched. Never Latest Sync, Sync Archive or Recent Conviction Changes.

Graph primer Mode C (`.agents/skills/_shared/graph-primer.md`), advisory: list the theses sharing the sector or a macro note the research note links, for the user to wikilink before `$sync` if propagation there is wanted.

## Step 7: Release and report

`python3 .agents/skills/_shared/vault_lock.py release --token <TOKEN>`, then:

```
✓ $filing [TICKER] [FORM | slides] complete
Research note:    [[Research/...]]
Document:         [title] · documentId [N] · [pages read]/[total] pages · ~[N] words
Thesis delta:     Bull [strengthened|weakened|unchanged] · Bear [strengthened|weakened|unchanged]
Triggers touched: [list with direction, or none]
Top pages:        [the 3 pages that most move the thesis, with URLs]
Thesis Log:       appended ("Filing ingested:" | "Deck ingested:")
Next:             $sync [TICKER] → $graph last
```

Add `→ Consider: $numbers [TICKER]` when a numeric trigger or a Key Metrics line item was touched, and `→ Consider: $transcript [TICKER] --event [ID]` when a deck's event has a transcript not yet ingested.

## Design constraints

1. **A document is not a call.** Speaker-delta analysis is `$transcript`; page-delta analysis is this skill.
2. **Never edits Key Metrics, conviction or status.** Prints land in the research note.
3. **Every figure carries its page URL.**
4. **Never saves items to Quartr folders unprompted.** `save_item` is user-directed.
5. **Summaries are pointers.** No claim enters Evidence from `get_document_summary` alone.
