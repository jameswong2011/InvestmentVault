---
name: event-sweep
description: Triage Quartr events for the book into a Daily Intel scanning note. Default mode sweeps every event type for active and monitoring theses over the past and coming week (the Monday sweep). `--earnings [N]` is earnings-season triage across all active theses over the last N days — coverage dedupe against existing research plus a ranked deep-read queue for $transcript. Use when user says "event sweep", "what's on the calendar this week", "Monday sweep", "earnings sweep", "who reported", "triage earnings", or after a conference or earnings-heavy stretch. Triage only — figures destined for a thesis go through $transcript or $filing.
---

**Codex execution:** Read `.agents/skills/_shared/codex-compat.md` first. Treat `SKILL_ARGS` as the arguments supplied with `$event-sweep`, or infer them from the user's request when this skill is invoked implicitly.

**Follow AGENTS.md Writing Standards strictly.** Lead with the count and the thesis-touching flags.

A sweep is a scanning surface in `Daily Intel/` (regenerated, pruned by `$clean daily-intel`), never a Research note. It creates no Research notes, appends no thesis Logs and never runs `$sync`: the paper trail starts when a recommended `$transcript` or `$filing` runs. Per `.agents/skills/_shared/quartr.md`, Quartr-generated summaries and Q&A extracts are pointers and triage, never evidence.

## Modes

| Invocation | Mode | Window | Universe | Output |
|---|---|---|---|---|
| `$event-sweep` · `week` | **calendar** | 7 days back + 7 days forward | active + monitoring | `Daily Intel/YYYY-MM-DD - Event Sweep.md` |
| `--from YYYY-MM-DD --to YYYY-MM-DD` | calendar | explicit | active + monitoring | same |
| `--conference` (modifier) | calendar | as above | adds `list_conferences` for the window, expanding conferences that intersect the book | same |
| `--earnings [N]` | **earnings** | last N days (default 14, clamp 1–120; a season is ~90) | **active theses only**, earnings calls only | `Daily Intel/YYYY-MM-DD - Earnings Sweep.md` |

Calendar mode is the scheduled weekly surveillance of all event types (`com.investmentvault.event-sweep`, Monday 07:30, headless). Earnings mode is on demand: during a season the weekly sweep says which names reported, and earnings mode says in what order to read them and which are already covered. The earnings universe is every `status: active` thesis, not the Live Portfolio holdings table, since a thesis under research deserves earnings triage before it is owned.

## Step 0: Pre-flight

1. **Lock** — `vault-wide`, 10 minutes, per `.agents/skills/_shared/preflight.md` Procedure 1: `python3 .agents/skills/_shared/vault_lock.py acquire --scope vault-wide --skill $event-sweep --minutes 10`. Capture the token; release on every exit path.
2. **Rename markers** — glob `.rename_incomplete.*`: warn only (no thesis is edited).
3. **Quartr** — load tools via ToolSearch (`select:mcp__quartr__list_events,mcp__quartr__get_event_summary,mcp__quartr__read_transcript,mcp__quartr__list_conferences`). Unavailable **and** the ledger (Step 1) cannot cover the window → release and abort; there is no other source for event summaries.
4. **State** — read `.data/quartr_watchlists.json` (`active_id` = Vault Active 30182, `monitoring_id`, `ids` = filename ticker → companyId). Missing file → derive the universe from thesis frontmatter (`grep -l '^status: active' Theses/*.md`, and `monitoring` in calendar mode), resolve ids from each thesis's `quartr_id:`, and open the report with `ℹ️ Quartr watchlist state missing — run $watchlist-sync`. `monitoring_id` 0 or absent → calendar mode sweeps Vault Active only and reports `ℹ️ Vault Monitoring watchlist not seeded — run $watchlist-sync --seed`.
5. **Mental models** — calendar mode: none (mechanical triage). Earnings mode: `[[Generalist - Overview]]` only, because it ranks attention; touches are hypotheses under the READING PROTOCOL, and the words "confirms" and "fires" are banned from the digest.

## Step 1: Universe of events

**Ledger first.** Read `.data/quartr/ledger.json` per `.agents/skills/_shared/quartr.md` § Cache. When `generated` is under 36 hours old and the window starts on or after `windowStart`, take events from the ledger's `events[]` filtered to the window and universe, with no `list_events` call, and use each event's `summary` in place of `get_event_summary`. The ledger covers every Watchlist name including drafts: keep draft-status names out of highlights unless they cross-reference a covered thesis, and report its `unmatched` tickers in the hygiene line.

Otherwise, or for the part of the window before `windowStart`: `list_events` on watchlist `active_id` (plus `monitoring_id` in calendar mode), `startDate` = window start − 1 day, `endDate` = window end + 1 day, `order: desc`, `limit: 200`, `expand: ["documents", "expectedContent", "transcript"]`. On hitting `limit`, page by date and say so; never drop events silently. Cache at `.data/quartr/events_wl{watchlistId}_{startDate}_{endDate}.json`. Open the report with `⚠️ Quartr ledger stale (generated …)` when this branch ran because the ledger was stale or absent.

Classify each event: **transcript-bearing** (a transcript document exists), **happened-no-transcript** (date ≤ today, none yet), **upcoming** (date > today). Earnings mode keeps only `parentEventType: "earnings_call"` (`q_1`…`q_4`, `h_1`, `h_2`) with date ≤ today.

## Step 2: Coverage dedupe (earnings mode only, before any summary call)

Per reporter, check whether the print is already ingested: glob `Research/*[TICKER]*` for notes dated on or after the event date with `source_type: earnings` or a `transcript_quarter` matching the event's quarter, and grep the thesis `## Log` for `Transcript ingested: [QN-YYYY]`. Covered reporters go to **Already ingested** with the note's wikilink and leave the queue, so a season-length re-run costs close to nothing and recommends nothing already read.

## Step 3: Summaries and thesis cross-reference

For each transcript-bearing event still in play, take the ledger `summary`, else `get_event_summary`. Then read the matching thesis's `## Conviction Triggers`, `## Outstanding Questions` and last 5 Log entries (earnings mode: also the Key Metrics rows a guided figure maps to), and flag every summary point that names a variable those sections already wrote, with the direction it appears to point and the deep link.

`read_transcript section: qna` is the expensive call and is capped: **calendar mode 8 events per run**, only for events that produce a highlight; **earnings mode 3 per run**, only when the summary is null, tagging the remainder `summary pending — deep-read directly`.

## Step 4: Rank

**Calendar mode — up to 6 highlights.** Order: live-book Full/High names, then named trigger or Outstanding-Question hits, then cross-thesis signals (one event naming another vault ticker; name both). Each highlight is 2–4 sentences ending `→ $transcript TICKER --event ID`, or `→ $filing TICKER slides --event ID` / `→ $filing TICKER --document ID` when the payload is a deck or a filing.

**Earnings mode — a scored deep-read queue.** Per uncovered reporter: +3 per trigger-variable touch, +2 per Outstanding-Question touch, +1 for a guidance change against what the thesis carries, +1 if `conviction: high`, −1 if the summary is an in-line quarter with no framing change. Sort descending; ties break by conviction, then recency. The queue is an ordered list of `$transcript TICKER --event ID` commands for the user or a later session to run; this skill never runs them, and the score is an attention ranking, the only opinion the digest carries.

## Step 5: Write the note

Overwrite a same-day file of the same kind. No `publish:` key.

**Calendar** — `Daily Intel/YYYY-MM-DD - Event Sweep.md`, frontmatter `date`, `tags: [meta, daily-intel, event-sweep]`, `window: YYYY-MM-DD..YYYY-MM-DD`:

1. Count line: `N events across M names · T transcript-bearing · H happened-no-transcript · U upcoming · watchlist drift: +X/−Y`
2. The triage disclaimer, verbatim: summaries are Quartr-generated pointers and Q&A extracts are triage, never evidence; any figure destined for a thesis goes through `$transcript`.
3. `## Thesis-touching highlights` — numbered, each ending in its command
4. `## By company` — one `### TICKER — event title (date)` per transcript-bearing event: event URL, then 3–8 Q&A bullets citing paragraph URLs, or the summary when no Q&A was pulled
5. `## Appearances without transcripts` — bullets; the next Monday sweep picks up late conference transcripts
6. `## Upcoming week` — day by day, live-book names in bold
7. `## Coverage gaps` — `status: active` vs watchlist set-diff (none after `$watchlist-sync`); monitoring names missing from the Monitoring list

**Earnings** — `Daily Intel/YYYY-MM-DD - Earnings Sweep.md`, frontmatter `date`, `tags: [meta, daily-intel, earnings-sweep]`, `window`:

```markdown
# Earnings Sweep — [window]

[M active names · R reported in window · C already ingested · U triaged · Q queued for deep reads]

## Deep-read queue (ranked)
[1. $transcript TICKER --event ID — score N — the strongest touch in one line · event link]

## Trigger/question touches
[table: TICKER · summary point · trigger or question touched · apparent direction · deep link]

## By reporter (full summaries)
### TICKER — QN FYYY (date) — [event URL]
[the full summary, every substantive point, legal boilerplate cut · guidance-vs-thesis note · queue position or "no thesis touch — skim only"]

## Already ingested
[TICKER · quarter · [[existing research note]]]

## Pending transcripts
[TICKER · reported date · "re-run in a few days"]
```

## Step 6: `_hot.md` (calendar mode only)

Per `.agents/skills/_shared/hot-md-contract.md`: one dated Active Research Thread line, `YYYY-MM-DD: event sweep — [N] highlights, top flag [TICKER]`, and an Open Question only for a highlight that touches a Conviction Trigger (dedupe on ticker + `event sweep`). Earnings mode writes nothing outside its digest.

## Step 7: Release and report

`python3 .agents/skills/_shared/vault_lock.py release --token <TOKEN>`, then:

```
✓ $event-sweep [--earnings N] complete
Window:     [start] → [end]
Events:     [N] ([T] transcript-bearing)            # earnings: Reported [R] · already ingested [C] · queued [Q]
Highlights: [TICKER — one-liner, …]                 # earnings: top 3 of the queue with their one-line reasons
Note:       [[Daily Intel/YYYY-MM-DD - Event Sweep]] | [[Daily Intel/YYYY-MM-DD - Earnings Sweep]]
Next:       $ingest --from-sweep, or run the printed $transcript --event commands
```

## Design constraints

1. **Triage, never evidence.** Extracts and summaries stay in Daily Intel; the thesis spine is written by `$transcript` and `$filing`.
2. **No sync, no thesis writes.** A sweep that propagated would launder Quartr summaries into sector notes.
3. **Flag, never conclude.** The earnings queue score is the only ranking; no touch is described as confirming or firing a trigger.
4. **Dedupe before spend** (earnings mode): Step 2 runs before any summary call.
5. **Bounded cost.** One events source, one summary per event in play, and the Q&A caps in Step 3.
6. **Quartr Edge editorials are never ingested** (inside-view engine).
7. **Headless-safe.** Calendar mode takes no input and asks no question; the Monday launchd job depends on that.
