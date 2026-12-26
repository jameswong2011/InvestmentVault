---
publish: false
date: 2026-10-31
tags: [meta, infrastructure, automation, trading]
status: draft
---

# Divergence Desk

## Current design, from 2026-12-05

Sections 0 onward describe the desk as it ran until 2026-12-05: a shadow book, a standing call on every name, and a scorecard. That design was retired because it produced a recommendation on every name every day. The desk produces two things, in one note per completed pass (`Daily Intel/YYYY-MM-DD - Trade Report.md`) and on the local pane at `127.0.0.1:8787`: the exceptional changes in a name's narrative, whatever the price did, and a shadow assessment of each group of changes it kept, including the cases withheld before a price judgement. The code for the book, the chair's standing call and the scorecard has been removed; their tables remain in `desk.sqlite` as history.

**Model routing (2026-12-08).** The desk and n8n share one local model-server queue. The two trade passes and both Ask stages use GPT 6.2 Astra at xhigh effort; extracts, screens, theme accounts, weekly agents, X sentiment and all three morning-news stages use GPT 6.2 Sol at high effort. Other desk analysis inherits Sol/high. The general JSON client retains `grok-4.7` as fallback. Decision readers and source verification require fresh receipts on their designated Codex routes and do not accept a fallback. Voyage embeddings and non-model feeds are unchanged.

**Private research release, 8 December 2026.** [Research](http://127.0.0.1:8787/research) shows signed holdings, checked-source and expectation cards, due falsifiers, operating-driver links, a blind editorial sample, language delivery, new evidence, tag proposals, prospective evaluation and route health. The Holdings register alone defines positions, including unsupported assets. A missing decisive fact, time window or necessary risk input is not a considered no-trade. New decisions carry a frozen packet and model receipts. Existing records are not rewritten. See `tools/divergence-desk/deployment/private-research-release.md` for the local evidence intake and single-proposal approval commands. The later website approval covers the read-only desk projection; weekly proposals and candidate exhibits remain private. UC3 validates each returned news item; UC7 acknowledges an outbox item only after Telegram returns its message ID. Both changes are active. The distinct UC3 editor draft remains unpublished.

**Private note library.** [Notes](http://127.0.0.1:8787/notes) shows the Markdown in Macro & Technology, Sectors, Theses and Research, with links resolved by Obsidian. The [Research timeline](http://127.0.0.1:8787/notes/research) orders notes by their recorded date, then by filename date where the note has none; undated research comes last. Each macro, sector and thesis page shows its latest linked research and opens the complete dated list. A citation in either direction qualifies, a mutual citation appears once, and an unlinked note stays on the main timeline. The local UI refreshes at startup and at 06:00 Sydney every day, independently of n8n and the 16:00 desk pass. A failed refresh keeps the last verified index visible and retries within ten minutes. Ticker pages link to their source thesis. The approved [website mirror](https://laniakea.partners/desk) includes publishable notes and their links, but not private notes, restricted excerpts or local write controls; see [[Build documents/Desk on the website.md]].

**Withheld trade decisions.** After the report, the private desk checks existing issuer filings and management transcripts for the events it withheld. Sol extracts a quoted operating fact and a separate Sol read checks attribution, scope, period and qualifiers. A missing disclosure time stays missing; the [source verification pane](http://127.0.0.1:8787/research?view=intake) also accepts an owner-checked original and a documented release clock. Once both evidence and paired stock/benchmark closes qualify, the desk can append a dated Astra reassessment without changing the original. A withheld case carries no default conviction and does not imply an active watch.

**Decision board, 12 December 2026.** [Decisions](http://127.0.0.1:8787/decisions) groups one issuer and original decision day, shows which checks ran, what stopped the case, the reference sample, the first common close after the decision and subsequent returns against a unit benchmark hedge. Later versions get a separate date; the historical recommendation is unchanged. The private source queue compares the evidence now on file with the record at the decision. [Timeline](http://127.0.0.1:8787/timeline) maps 1D, 1W or 1M against 3M and shows the median and breadth for each horizon; the periods overlap, and a missing close never counts as a flat return.

**The daily pass** (pm2 `desk-cycle`, 16:00 Sydney, `desk-cycle.sh`):

| Step | What it does | Model |
|---|---|---|
| `transcripts`, `prices`, `extract`, `backfill` | Calendar from the Quartr ledger, prices from FMP, thesis extracts, story labels | Sol/high for extracts, transcript deltas and labels |
| `feeds`, `factors`, `watch` | Insider trades from FMP, the day's price rows, and the re-test of open watches against the new prices | none |
| `screen` | One call per name with new news, X, Quartr or insider items, read against that name's key non-consensus insights, named falsifiers and recent Log. Price is not an input. An editor call then rules on the day's candidates together and keeps at most `events_max_day`; what does not fit is held for the next two passes. Each change kept is carried to the other covered names it bears on (read-through) and screened there to the same bar | Sol/high |
| `recommend` | Check the primary observations, publication times, paired closes and signed book first. The price-blind reader gives a sector-relative range and what would disprove the operating change. The price reader tests what is already reflected. Both reads repeat before a trade, with the second forecast applied to the alternative mark | Astra/xhigh, no fallback |
| `report` | Writes the note and the pass record | none |

**What stands behind a trade.** Under `evidence-clock-v2`, a buy or add needs every tested residual below the lower edge of an upward range; a short needs every residual above the upper edge of a downward range. Each read must clear `trade_min_conviction`. The reference group needs ten observations of the same event kind against the same benchmark, excluding the issuer, repeated source pointers and overlapping five-session windows for one name. A forecast alone needs a cited prior. A short also requires current borrow evidence, `short_min_mcap_usd` and `short_min_adv_usd`; a trim needs a checked allocation purpose, and an exit needs a cited actual meeting a previously registered break condition. Watch, no trade and withheld remain separate. No orders or automatic changes to thesis status or conviction follow.

**Also in the note.** Names that moved hard against their benchmark over a week with nothing kept by the screen, and, for held names with an earnings call in the next few days, the thesis's own confirm and kill conditions.

**Dials** live in `_watchers.md` under `## Divergence Desk`: `events_max_day` and `event_min_mat` set how much reaches the report.

**History before 2026-12-05 (the backfill).** `backfill.py` runs the same screen and the same editor over the stored stories, X reads, Quartr summaries and insider trades of the thirteen weeks from 2026-09-02 to 2026-12-01, so that flagged changes can be scored against what the price then did. It was started on 2026-12-06 as pm2 `desk-backfill` (about 730 screen calls, one at a time, originally Grok, now Sol/high), stands aside while the daily pass runs, and resumes where it stopped: `cd tools/divergence-desk && .venv/bin/python backfill.py` (`--status` for a count, `--plan` for the calls left). Its rows go to `bf_event` and `bf_run`; the report, the pane, the website copy and the recommendations do not read them. Three differences from a live pass, which is why scores built on these rows should be shown apart from the live ones: one call covers a name's week (a busy week is split in two) and the editor then rules day by day with the live cap; the thesis the items are read against is today's extract, with only the Log cut off at the day before each week; and there is no read-through, recommendation or watch.

**Added 2026-12-06 (no model calls).**

| What | Where it shows | How it works |
|---|---|---|
| Insider trades against the holding | Name page, Today, the Trade Report, and the text the screen reads | Shares traded over what the person held before, in the account the filing reports. A sale of `insider_sell_pct` or a purchase adding `insider_buy_pct` is large; large trades reach the screen even under the dollar floor |
| Theme stage | Connections | New, accelerating, steady, peaked or fading, from a theme's stories a day (`lib/themes.py` `stage_of`). The themes step stamps each theme and reports the ones that turn new or accelerating |
| Telegram | The existing n8n chat | The desk queues messages in its `alert` table; the n8n workflow "UC7 - Desk Alerts" runs `desk.py alerts` every five minutes and sends what is unsent. Queued: the day's trades and watch calls, a fired watch, a falsifier read as happened, a theme that turns new or accelerating |
| Search | Pane and website copy (`/search`) | One list built from the database (names, changes, calls, themes, stories, X digests) and filtered in the page, so the static copy has it too |
| Theme accounts | Connections, a theme's page (pane and website copy) | `theme-briefs` step (`lib/theme_brief.py`, `prompts/theme_brief.md`): one coherent written account per theme from all its stories of the last 30 days (where it stands, how it developed, what is contested, what is open, what it means for the covered names), rewritten only when the theme's stories change. Sol/high through the local model server, one at a time; table `theme_brief`. The article list is folded beneath as the sources |
| Ask | Ask | `ui/ask.py`: answered by GPT 6.2 Astra (`model_ask`) from the record of news and X in desk.sqlite (story, themes, the X posts themselves in `x_post`, tracker posts and headlines, daily X reads, Quartr summaries; `x_post` is copied from the X harvester's state file, `.data/x_engagement_state.json`, by the label step of each pass, about 10,400 posts from 1 September 2026 on), then the web, then the model's own knowledge; thesis-derived tables are marked as opinion and left out unless asked for. One xhigh-effort call writes up to four SELECTs (read-only connection, shown with their rows), one xhigh-effort call with optional web search writes the answer and lists its pages; a second look at the record is allowed once. The pane uses the same model-server lock as the daily pass; the timeout includes queue time. Each call adds a line to `.data/desk/llm-usage.jsonl` so Usage counts it |
| Saved questions | Ask | Kept in `.data/desk/ask-saved.json`. Each question asked, with the covered names it mentions, is appended to `.data/desk/ask-log.jsonl` (the model's prompt and answer are not kept) |
| Price chart | Name page | One year of the name and its benchmark in US dollars, both set to 100, with marks for narrative changes, the backfill's findings, recommendations, insider trades and earnings calls (`ui/chart.py`, plain SVG) |
| Valuation against its own history | Name page | EV/Sales, EV/EBITDA and P/E on trailing twelve months, month by month over five years, built from FMP's market value and quarterly statements as published at each date (`lib/valuation.py`); today's value against the median, the range and its percentile. Forward P/E and forward EV/Sales are today's values only until a year of them has been recorded. Each name is refreshed weekly by the `valuation` step of the pass |
| Backfilled changes | Name page, search, the chart | The rows of `bf_event` at the report's bar, listed apart from the live changes |

**Evidence against each point of the case (from the 2026-12-06 pass).** The screen call is now shown the thesis note's key non-consensus insights, its named falsifiers and confirmations, its Outstanding Questions and its sector note's Key industry questions, each with a short reference, and returns a second list beside the narrative changes: what the day's news, X, Quartr and insider items say about each point, whether or not the item cleared the bar for a change. A row is one point on one day: an insight supported or undermined; a falsifier or confirmation that has happened, moves closer or moves away; a question answered or partly answered. Rows are stored in `evidence`, keyed by the point's own words (`lib/points.py`), so they stay with the point when the note is reordered and start afresh when it is reworded. They are shown as a ledger on each name page (sector questions gather evidence from every covered name in the sector), in a section of Today and the Trade Report, and in search. A falsifier read as having happened is queued for Telegram at once. No extra model call is made: it is the same screen call with a longer answer. A question the note has struck through or marked answered is not offered to the screen. The backfill keeps the earlier prompt (`prompts/screen_bf.md`), so it files no evidence.

**Management language, quarter on quarter (from 2026-12-07).** A `language` step after the report compares each name's latest earnings call with the one before (`lib/language.py`, prompt `language_diff.md`): topic, type of shift, a verbatim quote from each call, a one-sentence reading, significance 1 to 5 and the insight or falsifier it bears on. Quotes are checked against the transcript text; labels are not. The report note is written a second time after the step so it carries the day's shifts. `language_max_day` caps the calls.

**Added in the third round (2026-12-06).**

| What | Where it shows | How it works |
|---|---|---|
| Theme tracker | Tracker page, `Daily Intel/YYYY-MM-DD - Theme Tracker.md`, one Telegram message | Keyword rows in `_watchers.md` under `## Theme Tracker`. The n8n workflow "UC8 - Theme Tracker" (07:45) asks the desk for the day's X searches (`desk.py tracker --plan`), runs them through Sorsa v3 with n8n’s domain-restricted Header Auth credential, writes `.data/desk/tracker/x-latest.json` and calls `desk.py tracker`, which adds Google News for the same keywords and keeps two kinds of post by counts alone: very high reach, and many likes and reposts per view (`lib/tracker.py`). No model |
| Why a name moved | Today and the Trade Report under "Moved without flagged news", name page | `explain` step: one call per name, given its sector's and themes' moves and the week's items; every driver must cite an item shown (`lib/explain.py`) |
| Consensus shift | Today, the Trade Report, name page | `consensus` step: a detector with no model flags names whose X or story numbers moved between two windows; one call per flagged name says whether the market's view moved and whether it is converging on the thesis or diverging from it (`lib/consensus_shift.py`) |
| Companies not covered | Foot of the Connections page, the Sunday digest | `uncovered` step: a few calls a day read new stories for companies named in them that have no thesis, archived note or Watchlist row; ranked by persistence (`lib/uncovered.py`) |
| Weekly themes digest | `Daily Intel/YYYY-MM-DD - Themes Weekly.md`, Connections page, one Telegram message | `themes-weekly` step on Sundays: births, stage changes, risers and fallers, new relationships, top uncovered companies, and a short reading by the model (`lib/themes_weekly.py`) |
| Status and conviction proposals | Private Research page | Rules suggest a change. Approval is journalled separately and application requires a second single-note confirmation against the unchanged source and evidence. No batch edits. |
| Weekly research proposals | Private review mirror | Saturday 05:00. One guarded Sol/high edit per eligible name and sector; review proposals outside the published vault. |

X Canary (n8n UC4) was retired the same day: switched off in n8n and taken off the pane's health list.

**The screen and the thesis Log.** Until 2026-12-06 the screen was shown an empty Log for every name, because the thesis extract does not carry that section. It is now read from the note, ordered by its dates whichever way the note keeps it, with metric-refresh lines left out.

## 0. TL;DR of the retired design (kept for history)

**The question.** For each of the 96 names we cover, has the share price over the last quarter moved away from what that thesis's load-bearing claim is actually doing, and if it has, in which direction and on whose evidence. That is narrower than 'is this a buy', deliberately: a lagging price on a name whose claim is intact is a candidate, a lagging price fully explained by a story the note itself says is not the variable that matters is noise carrying a wide spread, and a claim that has quietly deteriorated while the price has held is the sell side of the same question. Three streams carry the fundamental half, being the news corpus Workflow 3 assembles, the crowd log Workflow 5 writes, and earnings-call deltas from Quartr; one stream carries the price half, being a shrunk-beta residual against a sector proxy and an equal-weight peer basket. Every other mechanism in this document exists to stop those two halves lying to each other, and the most expensive of them, the chair, exists because the comparison is a judgement about mechanism rather than an arithmetic operation on two numbers.

**The division of labour.** n8n is the sensory layer and holds no opinion about the book: it harvests, dedupes, scores for information content, and writes JSON and markdown. The desk is a Python process that reads the vault read-only, copies the rows it needs into its own SQLite, and keeps all judgement on its side of that boundary, which is why n8n's `0-10` information score never reaches a weight. Inside the desk the boundary runs again, this time between arithmetic and analysis: prices, residuals, betas, the shadow book's streak and exit machinery, outcome resolution and the whole backtest harness are deterministic Python with no model in them and no cost attached, while five model calls do the reading. Of those five, three are indexing jobs on `x-ai/grok-4.7` and two are the chair on `openai/gpt-6.1-sol` at reasoning effort max, and the chair alone is 94% of the bill.

```
  VAULT, read only                                    MARKET AND FILINGS
  Watchlist Universe table ──┐                        FMP dividend-adjusted closes + FX ──┐
  Theses/*.md, 7 sections  ──┤                        Quartr calendar and transcripts   ──┤
  Sectors/*.md             ──┤                                                            │
  Live Portfolio, _watchers──┘                                                            │
             │                                                                            │
  ┌──────────┴─────── n8n, the sensory layer, daily, no judgement ────────────────┐        │
  │ 07:20  W3 News Sweep   outlet RSS + FMP + GN/GDELT/Brave over every ticker    │        │
  │                        → embedding dedupe .............. voyage-4-lite        │        │
  │                        → headline triage 0-10 ........... glm-5.3-flash low   │        │
  │                        → defuddle body fetch ............ no model            │        │
  │                        → body re-score, final rank ...... glm-5.3-flash low   │        │
  │                        → cluster, brief_min gate ........ no model            │        │
  │                        → daily intel brief .............. gpt-6.1-sol max     │        │
  │ 07:30  W2 Catalyst Reminders .............................. no model          │        │
  │ 07:35  W1 Price Tripwires ................................. no model          │        │
  │ 08:00  W4 X Canary, account health ........................ no model          │        │
  │ 08:30  W5 X Harvester  cashtag + curated pull → engagement delta              │        │
  │                        → sentiment and divergence ....... gpt-6.1-sol max     │        │
  └──────────┬────────────────────────────────────────────────────────────────────┘        │
             │  .data/news_stories/*.json   ·   .data/x_engagement_state.json              │
             ▼                                                                             ▼
  ┌─── desk transcripts · 08:50 weekdays ──────────────────────────────────────────────────┐
  │  new Quartr events → one delta per new call, with a verified quote  grok-4.7 max        │
  └────────────────────────────────────────────────────────────────────────────────────────┘
  ┌─── desk compute · 09:40 weekdays, and again 19:30 Sunday ──────────────────────────────┐
  │  1  reload the Universe table, join theses on ticker ............ no model             │
  │  2  insert new stories and crowd rows, date-stable ids .......... no model             │
  │  3  sync prices and FX, write the price audit, abstain on stale .. no model            │
  │  4  re-extract any thesis whose content hash changed ............ grok-4.7 low         │
  │  5  sync the Quartr calendar and the earnings blackout .......... no model             │
  │  6  label up to 300 unlabelled stories, ticker attribution ...... grok-4.7 low         │
  │  7  shadow_score, price-only: shrunk beta, R_21, R_126, peers ... no model             │
  │  8  book machinery: streaks, exit, tier freeze, forced review .... no model            │
  │  9  action list from the newest chair memo under memo_max_age_d .. no model            │
  │ 10  resolve every forward outcome whose window has elapsed ....... no model            │
  │ 11  render Divergence and Shadow Book into Daily Intel/ .......... no model            │
  └────────────────────────────────────────────────────────────────────────────────────────┘
  ┌─── desk scorecard · 09:45 weekdays ────────────────────────────────────────────────────┐
  │  hit rates and forward residuals by horizon, on-claim coverage per name   no model     │
  └────────────────────────────────────────────────────────────────────────────────────────┘
  ┌─── desk synthesize · 20:00 Sunday, the only expensive job ─────────────────────────────┐
  │  dossier_ready gate: bars fresh, <150 unlabelled, audit run, 90% extracted  no model   │
  │  build dossier per name, 220-290k chars, prices scrubbed from every block   no model   │
  │  PASS 1  price-blind analysis, pre-registers expected_tape ......... gpt-6.1-sol max   │
  │  PASS 2  same conversation, now shown the tape, reconciles ......... gpt-6.1-sol max   │
  │  apply_caps: side 40, kill_pending 70, primary_unread 50, disagree 45  no model        │
  └────────────────────────────┬───────────────────────────────────────────────────────────┘
                               ▼
     Daily Intel/YYYY-MM-DD - Divergence.md      ranked BUY / SELL / AVOID, 5 sentences each
     Daily Intel/YYYY-MM-DD - Shadow Book.md     90-day holds, tier, entry date, review date
     Daily Intel/Desk Scorecard.md               the forward record that has to earn the book
```

### 0.1 Every model call, what it is for, and what it costs

| # | Call | Where | Model | Effort | Fires | Measured unit | $/mo |
|---|---|---|---|---|---|---|---|
| 1 | Headline triage, 0-10 information value | W3 | `z-ai/glm-5.3-flash` | low | daily, every admitted item | $0.00027 per 40 items | in W3 |
| 2 | Body-informed re-score, final rank | W3 | `z-ai/glm-5.3-flash` | low | daily, survivors only | ~6k chars x 10 per batch | in W3 |
| 3 | Semantic dedupe embedding | W3 | `voyage-4-lite` | n/a | daily, before any body fetch | $0.02/M, 200M free | ~$0 |
| 4 | Daily intel brief | W3 | `openai/gpt-6.1-sol` | max | daily, post-gate | reads merged excerpts | in W3 |
| 5 | Crowd sentiment and divergence | W5 | `openai/gpt-6.1-sol` | max | daily, ~165k-token payload | per theme window | in W5 |
| 6 | `extract`, mechanical thesis fields | desk | `x-ai/grok-4.7` | low | only on a content-hash change | $0.032 a name | $0.70 |
| 7 | `exposure`, ticker attribution | desk | `x-ai/grok-4.7` | low | weekdays, 300 stories a run | $0.059 per 30 stories | $2.99 |
| 8 | `transcript`, call delta | desk | `x-ai/grok-4.7` | max | per new transcript | ~$0.09 a call | $0.00 |
| 9 | `chair`, two passes over the dossier | desk | `openai/gpt-6.1-sol` | max | Sunday, 64 names | $0.363 + $0.095 | $62.83 |

Calls 6 to 8 are indexing rather than analysis, and that split is load-bearing. `extract` supplies only `regime` for the chase penalty, `direction` and `conviction` for the gates, and the falsifiers for the 37 theses whose Conviction Triggers section does not parse deterministically in Python. `exposure` answers only which covered tickers a story implicates, which is needed because 90% of briefed stories carry no ticker-level feed attribution and no chair can read 4,453 stories to find its own; its polarity and materiality fields are carried into the dossier as metadata and feed no number. Both run at low effort because a token-overlap rule independently vetoes any claim or kill label afterwards, and the overlap can only veto, never create.

| Layer | $/mo |
|---|---|
| W3 News Sweep, four stages | ~$16-33 |
| W5 X Harvester, sentiment | ~$8-17 |
| W1, W2, W4, Error Watchdog | $0 |
| Desk chair, 2 passes x 64 names, Sunday | $62.83 |
| Desk exposure labelling, weekdays and Sunday | $2.99 |
| Desk extract, on a thesis edit | $0.70 |
| Desk transcript deltas | $0.00 while the Quartr client is unregistered |
| Desk prices, FX, score, book, outcomes, scorecard, backtest | $0.00 |
| **All in** | **~$91-117** |

### 0.2 What actually happens on a given day

| Clock, AEDT | Day | Job | What changes |
|---|---|---|---|
| 07:20 | every day | W3 News Sweep | the news corpus and the brief |
| 07:30, 07:35, 08:00 | every day | W2, W1, W4 | catalyst and price alerts, account health |
| 08:30 | every day | W5 X Harvester | the crowd log and the X Intel dashboard |
| 08:50 | Mon-Fri | `desk transcripts` | the calendar, any new call delta |
| 09:40 | Mon-Fri | `desk compute` | prices, labels, score, book, both Daily Intel files |
| 09:45 | Mon-Fri | `desk scorecard` | the forward record |
| 19:30 | Sunday | `desk compute` | the same refresh, so the chair reads the week it is in |
| 20:00 | Sunday | `desk synthesize` | up to 64 fresh chair memos, two passes each |

The weekday files are therefore published off a chair memo up to six days old while every quantitative input under them is same-day, and three properties make that safe rather than merely cheap: the book is governed daily, because `shadow_score` is price-only and recomputed every weekday so the three-morning entry streak, the five-morning exit, the seven-day tier freeze and the ninety-day forced review all keep their daily cadence; a mid-week event still acts on the day, because `compute` re-applies every cap to the chair's raw side against today's weight, status, blackout, direction and claim state, and a Live name that loses `active` status, leaves the book, or takes a document-confirmed kill emits a sell with no fresh memo; and the chair refuses a stale dossier, because `dossier_ready` blocks a run costing tens of dollars when the benchmark series is more than four days old, more than 150 stories are unlabelled, the price audit has not run, or under 90% of theses have an extract. The pm2 jobs rest in `stopped` state between fires, which is the normal condition of a `--no-autorestart` cron app.

The Sunday chair is the only step doing analysis, and it does it in one seat rather than four. Pass one receives the dossier uncompressed, meaning all seven thesis sections as written rather than a cached sentence, the sector note's binding questions and competitive dynamics as written, the deterministically parsed kills and confirms, every attributed story in the ninety-day window at full summary length with its information score and provenance, every crowd row with its divergence flag and the distributional caveat that the score sits at 0 or +1 about 96% of the time, every stored call delta, and the calendar; prices are scrubbed from all of it, because 37% of story summaries and 59% of crowd rows carry a percentage or a share-price verb. It then works the causal chain, maps each dated finding to the link it touches, names the strongest contrary evidence including anything the note's own bear case already anticipated, judges how much of its own dossier bears on the claim rather than on the sector, and pre-registers what the tape should have done. Pass two is a follow-up turn in that same conversation, which both halves the bill through prefix caching and is the only shape in which the fundamental read is genuinely on the record before the chart; it sees the tape, its own prediction and the price-only prior, and must either name the dated item that explains a disagreement or state that nothing in the file explains it. On the Marvell test it predicted up five to fifteen per cent, found the stock down 18.4%, identified the unconfirmed 30 October Lumentum talks as the best explanation for the final leg, concluded this was a deal overhang it had under-weighted rather than a falsification of the Trainium or 1.6T variables, and published flat at low conviction. Four agreeing sub-processes cannot produce that sentence, which is why they were deleted.

### 0.3 What this system can do, measured rather than claimed

| Property | Status as of 2026-10-31 |
|---|---|
| Price axis | works: one-month reversal residual carries cross-sectional IC **+0.163** after the Dimson-beta correction, right-signed on 93% of 14 dates, Q5-Q1 **+5.72%**, and **+0.120 on eight independent dates** at the five-session horizon |
| Published composite | **+0.159** with the news term off and the price layer corrected, against -0.004 when news was on; every quantity of news the formula ingested made it worse. Not a point-in-time figure: the whole gap to the standalone reversal term is the hindsight regime label |
| Fundamental axis | unevaluated. All 91 chair memos are dated today, so the model layer has no forward record at all |
| Sample behind every number above | 14 overlapping formation dates, **2 non-overlapping**, one drawdown quarter, nothing at 63 sessions |
| Shadow book | **shut.** `signal_validated = 0` blocks new entries; existing holds are governed normally and can still exit, so the book drains rather than freezing |
| Coverage | 96 instruments, 4,453 of 4,455 stories labelled, 8,185 exposures, 54 of 89 names clearing the old coverage floor |
| Known structural limits | §8.1, five of them, including that the 1-6 month horizon is the most competitive one and that the news corpus is salience-matched by construction |

### 0.4 How this compares to an institutional system

The useful comparison is not a multi-strategy quant platform, which this does not resemble in breadth, data depth or risk machinery, but the research-management layer of a fundamental long/short pod, which is what the desk is actually automating: the part of the process where an analyst's written claim, its named falsifiers, the newsflow against it and the tape are reconciled on a cadence instead of in a PM's memory.

| Dimension | Divergence Desk | Top-tier institutional baseline | Read |
|---|---|---|---|
| Universe breadth | 96 names, roughly half levered to one AI-capex cycle | 2,000-8,000 names, factor-neutralised, sector-balanced | the gap that matters most; cross-sectional breadth is the engine of a quant return and 96 correlated names does not have it |
| Risk model | one traded ETF proxy per sector plus an equal-weight peer basket, Vasicek-shrunk beta | Barra or Axioma multi-factor covariance, style, country and crowding decomposition | the residual still carries sub-factor exposure, stated in §11.8 rather than designed around |
| Data depth | 3 months of news, 6 months of price, no transcript corpus yet | decades of point-in-time fundamentals and revisions plus card, web, satellite and payroll panels | no alternative data, no expert networks, no corporate access |
| Point-in-time hygiene | enforced, after a lookahead defect that had inverted a reported result was found and fixed | institutionalised, vendored as PIT snapshots, independently audited | the discipline is present; the audit function is one operator |
| Evaluation method | within-date Spearman IC, quintile spreads, non-overlapping subsamples, an unconditional baseline row | the same methods, over decades and multiple regimes with an out-of-sample holdout | method is institutional grade, sample is not |
| Falsifier discipline | kill and confirm conditions parsed out of the note and machine-checked every weekday | pre-registered kill criteria exist at most pods and are enforced by memory and a monthly review | the desk is ahead here |
| Pre-registration of the fundamental read | pass one writes `expected_tape` before any price is visible, and pass two is scored against it | rare, usually only in a formal research-integrity process | the desk is ahead here |
| Execution realism | none. `mode = shadow`, no borrow, no costs, no capacity, no optimiser | TCA, borrow availability, capacity curves, portfolio construction | nothing here survives contact with a real book yet |
| Validation gate | the book cannot open a position until the live `outcome` table earns it | risk committee plus a paper-then-live progression | the same instinct, implemented as one integer |
| Cost | ~$91-117 a month | $5m-50m a year of data and platform spend per pod | the interesting number: the research-management layer is cheap, the data moat is what the money buys |

Two capabilities here are genuinely unusual at any size. The first is that the falsifiers are read out of the analyst's own note and checked mechanically, so a thesis whose LOW or CLOSE condition has quietly occurred cannot keep its weight through inattention; most funds rely on the analyst remembering what they wrote. The second is the price-blind pass, which removes the single most common failure in discretionary research, being a fundamental story assembled to explain a chart that has already moved, and it does so in a way that leaves an auditable prediction behind. Against that, three deficits are structural rather than a matter of tuning: the universe is too narrow and too correlated for cross-sectional ranking to be the right tool on it, the fundamental corpus starts in July 2026 so a six-month residual has no fundamental record behind half its window, and there is one regime of outcomes in the table, which is why `signal_validated` is still zero and should stay there until the forward record, rather than the backtest, has earned it. The ranked file is a research surface with a recorded prediction attached, and that is the only claim this build currently supports.

The product is two files each morning, both about names we already cover, neither of them an order.

1. A ranked list of buy, sell, and avoid actions on the [[Watchlist]] Universe, each with a strength score and a rationale that has to survive contact with the thesis and the sector note.
2. A shadow book: the set of those names we would hold for the coming quarter, with a tier (High, Medium, Low), a date it entered, and a review date ninety days out.

Newsflow against the price is the urgency. The thesis and the sector note are what the urgency is about. A story that does not touch the claim the thesis says the multiple depends on does not move the list, however large the price gap. Interactive Brokers is a later, optional follower of the top action on that list. It is not the output.

n8n stays the sensory layer. The desk is a Python process that reads the vault and does not write it, except for new files in `Daily Intel/` and rows in `.data/desk/`. No thesis edit, no conviction change, no `_Inbox/` deposit.

A model with no prior conversation implements this from §10 only, after reading §1–§9 as the spec and §11 as the record of what the first build got wrong. §10 does not reopen the design. If the two disagree, §10 wins on build steps and §2–§5 win on the signal. §11 is newer than all of them and wins on anything it names. §0 is orientation for a reader and carries no authority over any of them.

## 1. What is wrong with scoring the brief alone

Workflow 3's `0–10` is information value. The triage prompt in [[_watchers]] says to judge information content, not sentiment, and `brief_min` 8 is the gate that decides which stories receive a Grok summary. On 31 Oct that score is a `9` on Intel guiding down and the stock falling about 30%. Treated as 'positive news' it is a buy of the print itself. The same morning's SK Hynix tape (sold-out HBM, stock `−8.9%` over three months) is the shape the original request wanted, and it is also the shape of Sandisk (`−5.5%`), Kioxia (`−21.7%`) and the memory ETF (`−0.2%`). A raw three-month price is the complex.

The thesis file is what stops both errors, and Workflow 5 already proved the read is feasible. Its Summaries node shells out over `Theses/` and keeps six sections per name: Summary, Key Non-consensus Insights, Bull Case, Bear Case, Risks, Outstanding Questions, capped at 20,000 characters, then asks Grok whether the crowd is arguing the claim those sections actually make. The 31 Oct X Intel line on Marvell is the pattern: the crowd is pricing a Lumentum takeout, and the thesis's unresolved variance is rented custom-ASIC seat-churn. A news-versus-price buy on the takeout headline would be long the variable the note says is not the variable. The desk generalises that comparison from the X tape to the whole news log, and adds the sector note, which W5 does not read.

Sector join is already clean enough to automate. Thesis frontmatter `sector:` matches a filename in `Sectors/` for almost every name (`Custom Silicon & Networking Semiconductors` is both a frontmatter value and `Sectors/Custom Silicon & Networking Semiconductors.md`). A handful of thesis sectors have no file (Cloud Infrastructure, Retail Brokerage & Fintech Platforms, Live Entertainment & Ticketing, Precision Oncology & Molecular Diagnostics, CPaaS & Customer Engagement). Those names run with thesis text only, and the rationale says the sector note is missing rather than borrowing a neighbour.

Two generalist questions constrain the horizon, as questions rather than as a score bonus. The 1–6 month window is where the generalist note says traditional long/short is most competitive, and the vault's stated edge is the 3–5 year datapoint the flow ignores. A shadow book reviewed every ninety days is therefore a review cycle for claims already written down, not a quarterly trading book. Separately, buying a dip is a mean-reversion bet, and applying that bet to a compounder is the expensive mistake; applying trend-continuation to a cyclical is the other one. The extractor below has to label which of those the note itself is, with a quotation, or the label is `unknown` and neither penalty is relaxed.

## 2. The two outputs

Both are new files, one per morning, never rewritten. A second run the same day appends `-HHMM`. They are scanning surfaces, the same class as the news brief. `/clean daily-intel` does not currently match `* - Divergence.md` or `* - Shadow Book.md`, so the implementation adds those two patterns to that skill's filename list or the files accumulate. The skill file is protected and is not edited as part of this spec.

### 2.1 Actions — `Daily Intel/YYYY-MM-DD - Divergence.md`

Universe is the rendered Universe table in [[Watchlist]], the rows between `<!--TABLE-START-->` and `<!--TABLE-END-->`. That table is the contract the watchlist already uses: delete a row and the name leaves this desk on the next compute; a ticker typed into the table joins it. Closed theses and BTC-CRYPTO are already absent. The Ticker column is the FMP symbol (`000660.KS`, `IQE.L`, `KLAC`), which is the symbol the desk requests. Thesis files join on frontmatter `ticker` equal to that symbol or to its stem. [[Live Portfolio]] is not the membership list. Its holdings table is read only to refresh the Live flag when the watchlist file is stale, and to print the current weight on a Live row so a Full name is not recommended as an add.

Three sides, one list, strongest first. A name already in the shadow book, with no tier change and no new kill, does not appear. It is a hold, and the shadow file is where it lives.

| Side | Who | What it means |
|---|---|---|
| BUY | `Status: active` on the watchlist, thesis direction long | Own it for the quarter. Live `N` is a name we do not hold. Live `Y` is an add, and a Full weight cannot be an add |
| SELL | Live `Y`, and the name has left the shadow book, been downgraded, or taken a kill | Trim or exit a name we hold |
| AVOID | Live `N`, same evidence as a sell | Do not own it. Monitoring and draft names can print here. They cannot print a buy |

| Rank | Ticker | Side | Str | Chair | Formula | Status | Live | Wt | Shadow | Claim | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | AMD | BUY | 74 | 74 | 70 | active | N | — | pending | on-claim | |
| 2 | INTC | AVOID | 88 | 92 | 61 | monitoring | N | — | out | kill | kill-confirmed |
| 3 | 000660.KS | SELL | 64 | 71 | 64 | active | Y | High | out | on-claim | gap-averaged |

The chair's raw number and the formula's are both printed, and the `Flags` column names every cap that bound the published figure, so a reader can take any number back to the rule that produced it. A name with no publishable side is not silently dropped: it appears in an `## Abstained` table with the reason, which is usually a missing chair memo, a price series that cannot support the window, or a flat call.

Strength is 0–100, comparable across sides, and is the only sort. The Claim column is `on-claim`, `side`, or `kill`. `side` means the news was real and the thesis says it is not the load-bearing point, which caps strength at 40 so a side-issue cannot outrank a claim. A one-morning buy that has not yet survived the three-morning enter rule carries Shadow `pending`. It is on the list. It is not yet in the book.

Each rationale is five sentences, in this order, and a block that cannot fill a sentence drops the row to the bottom with `thin` rather than improvising:

1. News, then the primary document if one exists. The two or three stories inside the slow window whose exposures are `on-claim`, dated, with sign. If a Quartr event summary or a `search_documents` quote covers the same claim, that sentence ends with the quote's date and the URL the tool returned, and it says whether the document confirms the wires, contradicts them, or is only a Quartr-generated summary (triage, not evidence). No document in the window: say that, rather than leaving it out.
2. Price. The past month and the past six months, as residuals versus the named benchmark, the last week only if it is a shock, and the watchlist's own one-month and three-month figures beside them so a complex move is visible.
3. Thesis. The cached load-bearing sentence, whether these stories touched it, and, on every buy, the cached bear-case sentence. Agreement of news, lag and bull case is not extra strength. It is the place the bear sentence is mandatory.
4. Sector. The one binding question taken from that sector note's Key industry questions, and whether this print answers it, contradicts it, or does not speak to it. Missing sector file: that fact, in this sentence.
5. Reverse. The conviction-trigger line, or the outstanding question, that would flip the side. A buy with no reverse condition is not published.

Telegram gets the top five rows and the path of the file. The file is the product.

### 2.2 Shadow book — `Daily Intel/YYYY-MM-DD - Shadow Book.md`

Recommended holds from today through the review date ninety calendar days ahead, drawn from the same Universe table. Columns: ticker, watchlist status, Live flag, shadow tier, in the book since, review date, score, why it is held (the load-bearing sentence plus one line on what has happened to that claim in the window). Under the table, three short lists: entered today, exited today, tier changed today. A name that was in yesterday's book and is in today's does not get a new essay.

Eligibility, all required:

- Watchlist `Status` is `active`. `monitoring` and `draft` are scored, and they can appear as AVOID, and they do not enter the book. A Live `Y` name whose status is no longer `active` is a sell the same morning.
- No `kill_hit` in the last ten days (section 4).
- Not `contested`. A fresh callout, header `> [!type] YYYY-MM-DD` with no `Addressed`, inside Summary, Key Non-consensus Insights, Bull, Bear, Risks, or Conviction Triggers, sets the flag. The surrounding claim is unresolved. The name cannot enter or be upgraded, and the line says the note is contested.
- Starting tier comes from conviction, not from the live book. `high` starts at High, `medium` at Medium, `low` at Low and cannot be a new entry. Full is never assigned. A Live `Y` name that is already Full is not a buy.

Stickiness, so the quarter is a hold period and not a daily reconstitution:

| Event | Rule |
|---|---|
| Enter | `shadow_score ≥ +1.5` on three consecutive mornings, whether or not we already hold it, plus the eligibility rules and at least eight on-claim stories in the slow window |
| Exit | A document-confirmed `kill_hit` the same morning, or watchlist status leaves `active`, or `shadow_score ≤ −1.0` on five consecutive mornings. A kill that exists only in news is `kill_pending`: it prints on the action list and does not exit the book until a primary hit lands or the five mornings elapse |
| Tier change | At most one tier per seven days. Upgrade only if `shadow_score ≥ +3`, the one-month residual is `≤ −8%`, the news is on-claim, conviction allows the destination tier, and the name is not contested. Downgrade one level if `shadow_score ≤ −1.5` |
| Forced review | On the review date the name must re-qualify under the enter rule or it leaves. The ninety days do not roll forward silently |

Both streaks are state, carried on the row: `good_streak` and `weak_streak` increment or reset each morning. Recomputing eligibility from scratch and setting the tier to `out` whenever this morning's score is below the *entry* bar makes exit a one-morning rule on the wrong threshold, which removes the stickiness the whole section exists to create: entry takes three mornings and exit takes one. `tier_since` is what the freeze window is measured from, and `review` is written once on entry and copied forward unchanged — recomputing it as today plus ninety on every morning a name is held is exactly the silent roll §9 forbids, and it is the behaviour that makes a ninety-day review date mean nothing. The previous row is looked up per ticker, not from one global previous date, or a name absent on that date loses its `since` and never reports as having entered.

Starting tier follows conviction: `high` starts at High, `medium` at Medium, `low` cannot enter at all. A table that hands a high-conviction name Medium and lets a low-conviction name in at `tier_mid_score` inverts both halves of the rule.

The action list is not a reprint of the book. A buy is an entry, a pending entry, or an upgrade. A sell is a Live name that left or was downgraded. An avoid is the same evidence on a name we do not hold. A name sitting quietly in the book is in the shadow file only.

## 3. How a thesis and a sector note enter the number

Read-only. `desk extract` walks `Theses/*.md` and `Sectors/*.md` every morning before synthesis. It does not re-call the model because a file was opened or because a Log line was appended. It hashes the text the prompt actually receives: for a thesis, `status`, `conviction`, `sector`, and the seven body sections in the table below; for a sector file, Key industry questions plus the first 1,500 characters of Competitive dynamics and of Investor heuristics. The hash is stored on the row. A changed hash is one `meta/muse-wonder` call with `reasoning.effort` set to `max`, and the prompt lives in `tools/divergence-desk/prompts/extract.md`, not in the thesis and not in n8n. Workflow 3 and Workflow 5 are not retargeted. An unchanged hash keeps the row, including across a `$numbers` edit to Key Metrics or a Log append, neither of which is in the hash. A sector-file hash change re-extracts every thesis whose `sector:` matches that filename, because `sector_binding` is an input to each of those rows, and it marks every one of those names dirty for the chair. A thesis hash change marks that name dirty and recomputes `claim` and `kill` on its stored `exposure` rows by token overlap against the new load-bearing sentence and the new kill lines. That relabel is not a model call. The next chair then reads the new cache rather than an eight-day-old memo written against the previous claim.

Inputs per name, concatenated, with section headings retained:

| Source | What is passed | What is left out |
|---|---|---|
| Thesis frontmatter | `status`, `conviction`, `sector`, `ticker` | Nothing else in the header is required |
| Thesis body | Summary, Key Non-consensus Insights, Bull Case, Bear Case, Risks, Outstanding Questions, Conviction Triggers | Business model, industry context, key metrics, log, legacy callouts, related research. The industry-context essay belongs to the sector note |
| Callouts inside those sections | A flag only: fresh versus addressed | Addressed callouts are history. The extractor does not re-litigate them and does not treat a fresh one as the author's conclusion |
| Sector file `Sectors/{sector}.md` | Active Theses line that links this thesis, the whole Key industry questions section, the first 1,500 characters of Competitive dynamics, the first 1,500 of Investor heuristics | Industry history, product dumps, the log |

Return shape, JSON, one object:

```json
{
  "load_bearing": "one sentence: the claim the note says the multiple depends on",
  "bear_line": "one sentence from the bear case, the single hardest objection",
  "regime": "compounder | cyclical | binary | unknown",
  "regime_quote": "a short quotation from the thesis that forced the label, or empty if unknown",
  "kills": ["falsifier copied from a CLOSE or LOW trigger, or from an outstanding question"],
  "sector_binding": "the one key-industry question this name is a bet on, or empty",
  "direction": "long | avoid"
}
```

`regime` is `unknown` unless `regime_quote` is a substring of the supplied text. `direction` is `avoid` when the note's own summary says not to own the name (the SK Hynix neighbour in the 31 Oct brief, SanDisk's 'don't own' framing, is the kind of sentence that qualifies) and `long` otherwise. The desk does not infer a short book from `avoid`. It refuses to put the name in the shadow book and, if we hold it, emits a sell.

Daily scoring then uses the cache. No second reading of the thesis on a quiet morning.

News exposures are written by the desk, not by Workflow 3. The model decides and the token check can only veto; it can never create a label. The desk asks `meta/muse-wonder` at effort `max` for `{tk, pol, mat, role, claim, kill, px}` on each briefed summary, at most four tickers, and then applies the veto: a model `claim: 1` that shares fewer than two significant tokens with the claim bag is stored `side` with the veto recorded, and a model `kill: 1` that fails the same test against a single kill line is stored `side`. Overlap on its own promotes nothing. A kill the news alone asserts is `kill_pending`; only a primary document makes it `kill`.

The claim bag is built from `load_bearing` **plus the whole Key Non-consensus Insights block**, not from one sentence. One sentence is the part of a thesis a generic model would have written anyway; [[Research/2026-09-11 - LLM vs Vault Divergence Battery - synthesis]] scored 41% of the vault's insights absent from a naive seat's read and 15% contradicted, so the mechanism is the asset and a two-token test against a single line is why a name can return zero on-claim stories out of a quarter's news. The extract prompt also receives the insight block as its own labelled section and is told not to put a price level inside `load_bearing`.

Kills are not a model output when the note has a Conviction Triggers section. Python splits that section on the `→ HIGH` / `→ LOW` / `→ CLOSE` markers, takes LOW and CLOSE as falsifiers and HIGH as confirmations, and skips any block whose sub-heading retires it. 73 of 110 theses parse this way. The model is asked for kills only for the other 37, and the row records `kills_source` as `triggers` or `inferred` so the chair and the caps can treat an inferred kill as weaker. Asking a model to copy falsifiers out of a section containing both directions is how a HIGH trigger ("wins a primary socket on merit") ends up in the kill list and a positive read-through then registers as a confirmed kill.

Weights inside the impulse, as a single lookup rather than a product of two factors:

| Exposure | Multiplier |
|---|---|
| `on-claim`, `role = pri` | 1.0 |
| `on-claim`, `role = thru` | 0.4 |
| `side` or `kill_pending`, any role | 0.25, and it cannot clear the story-count floor or earn the lag reward |
| `px = 1` (the story is the price move) | ×0.25 again |
| no body returned on any cluster member | ×`w_headline_only` (0.5); the news workflow calls these items unverified by definition |
| multi-source cluster | ×(1 + 0.1 per extra source), capped at 1.5 |
| news dated within `event_shadow_d` sessions of a transcript-bearing event | ×0.25, because the call has replaced the wires |
| `kill_hit` | impulse ignored, `kill_hit` set on the name, shadow exit, sell if held |

`F_fast` is `pol × mat × score_n × multiplier × 2^(−age/7)` over 21 days and `F_slow` the same on a 45-day half-life over 100 days. The decay is a true half-life: `exp(−age/7)` leaves 0.368 at seven days, not 0.5, while every dial and every table calls the parameter a half-life. A negative age is clamped to zero, since a brief dated in the future would otherwise make the weight exceed 1 and grow without bound.

`score_n` is the 0–10 score normalised by triage-model era. GLM-5.2 scored about a point looser than Sonnet-5 and GLM-5.3-flash about 0.6 points stricter than 5.2, and `brief_min` was moved 8 → 9 → 8 to compensate, so a score of 8 does not mean the same thing across the window the impulse integrates over.

The scored sum is the **on-claim-only** sum, `F_slow_on_claim`, which is what §3 has always specified. A single blended figure that mixes side news into the same number lets four side stories buy the full lag reward on a name with no on-claim coverage at all. The blended sums are kept in `factor` for diagnosis and are not scored. Eight on-claim stories in the slow window are required before a buy can cite the impulse; below that the row is `thin` and a buy caps at `side_cap` unless the `transcript-led` path opens it. The row can still be a sell on `kill_hit`, `avoid`, or loss of `active`.

Transcript deltas enter the same two sums at the event date, multiplied by the type weight (earnings and CMD 1.0, fireside and investor update 0.7, conference and AGM 0.4). Storing a delta and never scoring it leaves the primary document outside the number the book is built on.

Price residual is computed in Python from FMP dividend-adjusted closes and handed to the synthesis as numbers. The model does not calculate a return. Five things about the price block earn their own rules, because each of them was wrong in a way that moved a published number.

- **Endpoint.** `stable/historical-price-eod/dividend-adjusted`. The `/full` endpoint carries no `adjClose` field at all, so a client written to prefer `adjClose` and fall back to `close` stores raw closes for every symbol and silently drops dividends. MediaTek's adjusted and raw series differ by 4.5% over sixteen months.
- **Currency.** Local closes are converted to USD before any return is taken, using the matching `XXXUSD` pair; London lines are scaled from pence first. Subtracting a USD benchmark return from a KRW or JPY local return leaves the whole currency move inside the residual, and 28 of 96 names are non-USD.
- **Benchmark.** One traded proxy per sector, by exact name (`lib/bench.py`), with a keyword fallback for a sector note the map has not seen. A substring rule over the sector string put `AVGO` against SMH and `AMD` against QQQ, and benchmarked three data-centre-power names and a uranium miner against the Nasdaq-100. Correcting the map moved Vertiv's six-month residual from −34.5% to −2.1%, Cameco's from −40.4% to −0.4%, and flipped Cloudflare's from +25.9% against QQQ to −51.6% against CIBR. A cohort-peer basket is computed alongside, from universe members sharing the sector, and the memory names use the explicit memory basket; where the basket and the benchmark disagree in sign the write-up uses the basket, because a move the whole complex made is not idiosyncratic.
- **Beta.** Estimated per horizon on the `beta_sessions` window immediately preceding that horizon's return window, and shrunk toward 1.0 in proportion to its own standard error. Lagging every horizon by the beta length instead fits `R_21`'s beta on sessions 126 to 252 days old, and an unshrunk slope on a thin cross-market sample is how SK Hynix carried a beta of 0.27 against a full-sample 0.71 — which made its one-month residual read −15.5% when the right figure is −5.2%.
- **Alignment.** Both legs of every return are taken over the same intersected trading dates. Indexing each series independently makes 126 Korean sessions span a different calendar period from 126 SMH sessions.

A name whose series is stale, too short for the window, or missing an FX rate abstains: `R_21` and `R_126` come back null, the formula returns flat, `shadow_score` is not computed, and the name prints in the `## Abstained` table with the reason. Coercing a missing residual to zero scores the name as having moved exactly with its benchmark, which is an opinion, not an absence of one.

The windows match the question: `R_21` is the past month, `R_126` is the past six months, `R_5` is the last week and is a shock flag rather than part of the rank. The past month carries twice the weight of the rest of the six-month tape. Note that the fundamental record on disk begins 21 July 2026 for news and 2 August for X, so a six-month residual is being compared against roughly three months of fundamentals; a residual driven by events in months four to six has no fundamental record behind it and will read as unexplained divergence. Until the transcript corpus exists that asymmetry is a known source of false positives and belongs in the rationale, not in the score.

`shadow_score`, the number the stickiness rules read:

```
lag_m   = max(−R_21, 0)
lag_6   = max(−R_126, 0)
chase_m = max(R_21, 0)
chase_6 = max(R_126, 0)
pen  = 1.0                 # unknown, and binary
pen  = 0.5  if regime == compounder
pen  = 1.0  if regime == semi_cyclical
pen  = 2.0  if regime == cyclical
shadow_score = F_slow_on_claim
             + 6 × lag_m + 3 × lag_6     if F_slow_on_claim > 0
             − pen × (6 × chase_m + 3 × chase_6)
```

`regime` is a four-way classification plus `unknown`, and `semi_cyclical` is the one that matters most because it is the one most names actually occupy. [[Mental Models/Industry - Semiconductors]] #13 calls the compounder / semi-cyclical / true-cyclical call the most expensive in the sector and names WFE primes, HBM at a qualified leader, advanced packaging, test and custom silicon as the middle category — roughly 22 of the universe. A two-value enum forces those names into a 0.5 or a 2.0 chase penalty, a factor of four, on a label a model inferred from one note. Marvell reads `semi_cyclical`, not `compounder`, under the four-way scheme.

A negative on-claim impulse does not become a buy because the stock fell. That path is `confirmed` down, and if we hold it the sell rules above still apply once the score stays negative for five mornings. A cyclical with `R_126 > +25%` cannot newly enter, whatever the news. A compounder is not ejected for being up over six months. Both of those are the mean-reversion question written as a penalty, and `unknown` keeps the penalty at 1.0 so an unquoted label cannot bless a dip-buy. The quote test is what makes `unknown` meaningful: a regime claimed without a quotation that survives a whitespace-normalised substring check against the supplied text is downgraded, and an empty quote is not a pass. Around a third of the book lands on `unknown`, which is the conservative outcome the rule was written for.

The formula strength is the baseline the chair has to beat, not the sentence the file prints:

```
on_term = 0.25 + 0.75 × min(n_on / min_stories, 1)
base = 40 × min(|F_slow_on_claim| / 4, 1)
     + 20 × min(|R_21| / 0.12, 1)
     + 10 × min(|R_126| / 0.20, 1)
     + 20 × on_term
     + 10 × (1 if the story tokens hit sector_binding else 0)
formula_strength = round(min(base, 100))
```

`on_term` is graded rather than a cliff at `min_stories`: seven on-claim stories previously scored the same 0.25 as none at all. The `sector_binding` term is actually evaluated, by overlap of the story corpus against the binding question; passing a hard-coded false made the formula's ceiling 90 and put the chair on a different scale from the number it was being compared with.

The caps are applied by the publisher, in order: side-forcing gates first (status, `Full` weight, earnings blackout, `direction: avoid`, confirmed kill), then the formula brakes, then the evidence caps, then the floors. A `side` or `thin` claim state caps at 40. A news-only `kill_pending` caps at 70. A buy whose last earnings call has no stored delta caps at 50 (`primary_unread`). A document-confirmed `kill_hit` is 90 and forces a sell when held, an avoid when not. An `avoid` direction floors at 80. Confirmed kills outrank ordinary disagreement, which is the point of having read the note.

A gate forcing the side is not the chair disagreeing with the formula. The disagreement cap is evaluated against the side the chair actually returned, before the gates moved it, or every blacked-out buy is also tagged `chair-disagrees` and capped twice for one fact. Every cap that bound a row is written to `action.caps` and printed in the file beside the chair's raw number and the formula's, so a published figure can be read back to the rule that produced it.

W5's `sentiment_log` score stays a size comment inside sentence 1 of the rationale (`crowd −2 / +1 this week`), not a term in the strength. The crowd being bullish on the wrong variable is the Marvell case, and adding it to the rank would reward it.

### 3.1 Primary documents, Quartr

What Quartr adds today is a calendar with no documents behind it. The 26 Oct event sweep failed MCP auth (`invalid_client`, stored token dated 11 Oct). `.data/quartr/` holds nine event-list caches and zero transcript bodies. The only 90-day active-watchlist file that actually lists events (`events_wl30182_2026-09-13_2026-12-13.json`) is 46 upcoming rows across 41 companies: 41 earnings calls, 3 investor days, 1 AGM, 1 conference, none with `transcript.available`. The sweep scored SpaceX, Lam, Meta and the rest from research notes and the news brief, then pointed at `$transcript` without pulling the call. Until the token is re-registered, Quartr changes no score.

What it is for, once the token works, is the record of what management said, which the wires only paraphrase. The forward cache is the volume: about one event per covered name per quarter, almost all earnings, with conferences a remainder rather than a firehose. Pulling every transcript-bearing event is the right corpus. Pasting those transcripts into the morning prompt is not. Sixty calls at roughly ten thousand words is a book. The synthesis reads a delta written once, when the transcript appears, and never the raw file again.

`list_events` on `30182` and `30271` is the discovery call, window the last 24 months on the transcript backfill and yesterday-through-ten-days on the morning run, `expand: ["documents", "transcript"]`. A conference, fireside, or CMD does not block a buy; an earnings event inside `blackout_d` does. `_catalyst.md` remains the fallback only where no `quartr_id` exists, and the desk's own parser takes every link in a dated row and prefers the alias text, so aliased multi-ticker rows are not skipped the way Workflow 2's deployed regex skips them. Company id comes from thesis frontmatter, else `.data/quartr_watchlists.json`. The cron does not call `search_companies`.

Two facts about the event feed that the blackout depends on. Quartr labels quarterly earnings `q_1` … `q_4`, not `earnings_call`, so a filter on `event_type = 'earnings_call'` matches nothing. And `primary_doc` has to be written from the cached event lists before any of this can fire: the calendar is already on disk, 59 distinct events across 40 companies, and syncing it populates the blackout without a token. On 31 October that calendar blocks a buy on sixteen names inside T−1 to T+10, Palantir at T+2 among them. A helper that is never called and a table that is never written is a gate that does not exist, however carefully it is specified.

When `transcript.available` flips true, `read_transcript` with `section: full` runs once and caches to `.data/quartr/transcript_{companyId}_{eventId}.json`, which is the path `$transcript` already uses. A second run reads the file. One `meta/muse-wonder` call at effort `max` per new transcript receives the cached load-bearing sentence, the kill lines, the bear line, the prior delta for that ticker if one exists, and the transcript. It returns a delta, not a summary of the call:

```json
{
  "pol": 1, "mat": 3, "claim": 1, "kill": 0,
  "moved": "one sentence: what changed in the load-bearing claim versus the prior call",
  "quote": "the shortest management or Q&A span that carries the change",
  "unchanged": "the claim the call did not address"
}
```

That delta is an exposure dated on the event, `role` from the event type, URL from the tool. It enters `F_fast` and `F_slow` on the same decay as a news story, with a type weight: earnings call and CMD `1.0`, fireside and investor update `0.7`, conference and AGM `0.4`. A conference remark that repeats the last print does not outrank the print. News exposures on the same ticker dated within two sessions of the event drop to `0.25`, because the call has replaced them. `get_event_summary` is only the bridge on the morning the transcript exists but has not been read yet, labelled triage in the file, and it does not survive once the delta is stored.

Backfill is a batch, not a morning. Over the 100-day window that is on the order of the forward cache, a few dozen transcripts for the active book plus the monitoring book, earnings first, then CMD, then conference. The morning cap is eight new transcripts, same order. The rest wait until the next run. `search_documents` still runs on names that would print an action, cap 15, and a quote plus URL is what confirms a kill a conference aside might only have hinted at. No quote, no kill.

The desk still does not write a Research note, does not `$sync`, and does not call `get_financials` or `read_document`. A figure in the file carries the Quartr URL. `$transcript TICKER --event ID` remains the path that turns a delta into a thesis log entry, and the rationale names that command when the delta touched the claim. Quartr Edge stays out.

A buy whose latest earnings call has no delta is `primary_unread` and caps at 50. The shadow book does not enter a name that had a transcript-bearing event in the window and no delta. A name with no event can still enter on news. A kill that is only a headline overlap stays `kill_pending` and does not exit the book until a delta or a `search_documents` hit says the number, or five mornings pass.

Auth sits outside the vault. If the token is missing, `compute` uses the cache and, past three days, caps every new buy at 50 and prints `quartr: stale`. Re-registering the client is the first step. Nothing in this section runs on the cache as it sits tonight.

### 3.2 The chair reads the file itself

The rank the file publishes comes from the chair, and from 2026-10-31 the chair does the analysis rather than signing three narrow readers' memos. The old design ran four calls per name: a news reader that saw sixty truncated summaries and a one-line claim, an X reader, a transcript reader, none of which saw each other or the mechanism, and then a chair that saw only their JSON output. That is a compression of a compression, and the measured result was a fundamental term whose cross-sectional information coefficient sat between −0.056 and +0.018 depending on how it was scaled, against +0.159 for the price term alone. The compression was where the analysis was being lost, so it is gone.

What the chair now receives, per name, uncompressed:

| Block | Content |
|---|---|
| Thesis | All seven scored sections **as written**, not a cached sentence. 17k to 48k characters |
| Sector note | Key industry questions plus competitive dynamics and investor heuristics, as written |
| Falsifiers | Kills and confirms, parsed deterministically from Conviction Triggers, labelled by source |
| News | **Every** attributed story in the window at full summary length, dated, with information score, on-claim/side tag, whether a body was retrieved, and the outlet count. 285 stories for Marvell, 839 for SK Hynix |
| Crowd | Every `sentiment_log` row in the window with its divergence flag, plus the distributional caveat that the score is 0 or +1 about 96% of the time |
| Calls | Every stored transcript delta with its quote, or an explicit statement that the call record is absent rather than quiet |
| Calendar | Quartr events either side of today and the blackout state |

Dossiers run 220k to 290k characters, roughly 78k input tokens. `dossier_char_budget` caps the story tail, and the ordering is on-claim before side, body-verified before headline-only, recent before old, so the cap cuts the least relevant material rather than the oldest.

Two passes of the same seat, not two specialists. **Pass one is price-blind** and does the work: the causal chain the multiple depends on, what in the window bears on which link, the strongest contrary evidence including anything the note's own bear case anticipated, whether any named falsifier has moved, an honest assessment of how much of the dossier is claim evidence rather than sector context, and a **pre-registered prediction of what the tape should have done** if the read is right. Prices are scrubbed from every block it sees, because 37% of story summaries and 59% of crowd rows carry a percentage or a share-price verb. **Pass two shows it the tape, its own prediction, the price-only prior, and the entire dossier again**, and asks it to reconcile. Where the two disagree it must name the dated item in the file that best explains the move or state that nothing in the file explains it.

That reconciliation is the capability the four-call design could not have, because the fundamental read was never on the record before the chart. On the Marvell test it predicted up five to fifteen per cent over the quarter, found the stock down 18.4%, identified the 30 to 31 October unconfirmed Lumentum talks as the best explanation for the final leg, and concluded that this was a deal overhang it had under-weighted rather than evidence that the Trainium, Celestial or 1.6T variables had falsified. It published flat at low conviction. Three sub-processes agreeing on a number cannot produce that sentence.

The quantitative prior is now **price-only**. Measured on the labelled corpus over fourteen formation dates, the composite scores a cross-sectional IC of −0.037 with the raw news sum, +0.122 with it divided per story, and **+0.154 with the news removed entirely, right-signed on thirteen of the fourteen dates**, against +0.159 for the one-month residual on its own. Every quantity of news the formula ingested made it worse. So `news_norm = off`, the formula is a reversal prior, and the fundamental judgement sits entirely with the chair. The prior is shown to the chair as an outside view with its track record and its weakness stated: two of the fourteen dates are independent and all sit inside one drawdown quarter.

What is left in a sub-process is indexing, not analysis. The exposure call still attributes a story to tickers, because 90% of briefed stories carry no ticker-level feed attribution and no chair can read 4,453 stories per name to find its own. Its `pol`, `mat` and `role` fields are retained as dossier metadata and **feed no number**. `extract` still runs, because Python needs `regime` for the chase penalty, `direction` and `conviction` for the gates, and the parsed kills; it no longer carries the analytical weight it did when the chair saw only its one-sentence output.

What does not get a chair: a name with no thesis cache, a name whose price block cannot be computed, and a name whose last memo is under `fresh_d` days old with no new on-claim story, no new delta, no re-extract and no crowd move. The cap is `synthesize_cap`.

**Cost, and the two things that set it.** $0.23 a name on the largest dossier in the book, against $1.02 when the same architecture ran on `meta/muse-wonder`. A 77% reduction from two changes, both measured rather than assumed.

The model. `x-ai/grok-4.7` is $2/$6 per million against Muse Wonder's $4/$20, and on the same 287k-character Marvell dossier it produced eight dated findings against six, including the 2026-10-21 Meta Tahan rack running Broadcom Tomahawk 5 Ethernet, which Muse Wonder missed and which bears directly on the second-seat claim. It also called the falsifier state `partial` where Muse Wonder said `none`. Grok 4.7 and 4.6 are identically priced and the provider lists 4.6 as superseded, so 4.7 is a free upgrade over the model n8n already uses.

The conversation shape. Pass two is a **follow-up turn in the same conversation**, not a fresh prompt. xAI does automatic prefix caching, so the dossier it already read bills at $0.50/M instead of $2/M. Re-sending the dossier as new text with the price block in front of it shares no prefix and caches nothing: that version cost $0.449 a name, the continuation costs $0.230 on more tokens. Note that `prompt_tokens_details.cached_tokens` comes back zero on multi-turn even when the discount is plainly applied, so the billed cost is the only reliable evidence that caching fired.

Mind the cliff. Grok doubles to $4/$12 on **every** token once a prompt reaches 200k tokens, and the cached rate doubles with it. The largest dossier is 320k characters, about 89k tokens, so there is 2.3x headroom; `token_cliff` warns at 90% of the threshold because the step is not marginal.

## 4. Store

One new database, and it is not the one n8n already runs. `~/.n8n/database.sqlite` is n8n's own execution log and credential store (multi-gigabyte, its own WAL). The desk never opens it. News, X state, and Quartr downloads stay as JSON files where their writers already put them. The desk copies the rows it needs into `.data/desk/desk.sqlite` and keeps its own decisions there. `.data/` is gitignored. The code and `config.toml` live in `tools/divergence-desk/`, which is in git, and contain no keys.

| Path | Who writes it | What it is | Desk |
|---|---|---|---|
| `.data/news_stories/*.json` | Workflow 3, one new file per run | The news corpus. Immutable. `/clean` does not touch it. `/retro` reads it | Reads, then insert-ignore into `story` and `exposure` |
| `.data/x_engagement_state.json` → `sentiment_log` | Workflow 5 | Crowd score, summary, divergence, by theme and date. The X Intel markdown is a rendering of this | Reads, then upserts `x_read` |
| `Daily Intel/*News Brief*` and `*X Intel*` | The same workflows | Human scanning surfaces. Pruned. Not a source | Does not read them |
| `.data/quartr/events_wl*.json` | `$event-sweep`, and `desk transcripts` when the token works | Event calendar cache | Reads |
| `.data/quartr/transcript_{companyId}_{eventId}.json` | `desk transcripts`, same path `$transcript` already uses | Raw transcript, written once | Reads once, to produce a delta. Does not re-read on later mornings |
| `.data/quartr_watchlists.json` | `$watchlist-sync` | `quartr_id` by ticker. Not a database | Reads |
| `Theses/`, `Sectors/`, [[Watchlist]], [[Live Portfolio]], `_catalyst.md` | The vault | Membership, claims, kills, the Live flag | Reads. Never writes |
| `.data/config.json` | Hand | FMP key | Reads |
| `.data/desk/desk.sqlite` | The desk only | Derived rows plus the book, the memos, and any orders | The only database it writes |
| `Daily Intel/*Divergence*` and `*Shadow Book*` | `desk compute` | The morning product. A rendering of `action` and `shadow`. Safe to prune once the rows exist | Writes, does not read back |
| `.data/desk/HALT` | `desk halt`, or a failed submit | Empty file. Presence stops orders. Not a table | Checks |
| `tools/divergence-desk/` | Git | Code and `config.toml` | Runs |
| `/Users/alexcohen/ibc/config.ini`, mode `600` | Hand | Broker password. Outside the vault | `submit` only, and only after mode leaves `shadow` |
| `OPENROUTER_API_KEY`, Quartr token | The environment | Model and document access | Not stored |

Nothing in the desk is reconstructed by opening n8n. Deleting `desk.sqlite` loses the shadow-book history, the chair memos, and any order ledger. The news JSON, the X state, and the transcript files can rebuild `story`, `exposure`, `x_read`, `transcript_delta`, and `bar`. They cannot rebuild a judgement that was never written down anywhere else.

The three morning jobs share this one file and must not overlap. `08:50` finishes before `09:10`, which finishes before `09:40`. WAL with `busy_timeout` 5000 covers a stray overlap. A second writer on `~/.n8n/database.sqlite` is how an n8n run gets corrupted, which is why the scores do not go there.

`.data/desk/desk.sqlite` schema:

```sql
CREATE TABLE thesis_cache (
  tk TEXT PRIMARY KEY,
  content_hash TEXT NOT NULL,
  status TEXT, conviction TEXT, sector TEXT,
  direction TEXT, regime TEXT, regime_quote TEXT,
  load_bearing TEXT, bear_line TEXT, sector_binding TEXT,
  kills_json TEXT, contested INTEGER NOT NULL DEFAULT 0,
  extracted_at TEXT
);
CREATE TABLE story (
  story_id TEXT PRIMARY KEY,          -- sha1 of date + title
  asof TEXT NOT NULL, src TEXT NOT NULL,
  score REAL, px INTEGER NOT NULL DEFAULT 0,
  title TEXT, sum TEXT
);
CREATE TABLE exposure (
  story_id TEXT NOT NULL, tk TEXT NOT NULL,
  pol INTEGER NOT NULL, mat INTEGER NOT NULL,
  role TEXT NOT NULL,                  -- pri | thru
  claim TEXT NOT NULL,                 -- on | side | kill | kill_pending
  PRIMARY KEY (story_id, tk)
);
CREATE TABLE primary_doc (
  event_id INTEGER NOT NULL, tk TEXT NOT NULL,
  company_id INTEGER, event_type TEXT, event_date TEXT,
  role TEXT NOT NULL,                  -- blackout | confirms | contradicts | kill | color | unread
  url TEXT, quote TEXT,
  fetched_at TEXT,
  PRIMARY KEY (event_id, tk)
);
CREATE TABLE synthesis (
  tk TEXT NOT NULL, d TEXT NOT NULL,
  side TEXT, strength INTEGER,
  news_memo TEXT, x_memo TEXT, transcript_memo TEXT, chair TEXT,
  formula_side TEXT, formula_strength INTEGER,
  tag TEXT,                                -- null | chair-disagrees | transcript-led | transcript_gap
  PRIMARY KEY (tk, d)
);
CREATE TABLE shadow (
  tk TEXT NOT NULL, d TEXT NOT NULL,
  tier TEXT NOT NULL,                  -- High | Medium | Low | out
  watch_status TEXT, live INTEGER,
  since TEXT, review TEXT,
  score REAL, reason TEXT,
  PRIMARY KEY (tk, d)
);
CREATE TABLE action (
  d TEXT NOT NULL, tk TEXT NOT NULL,
  side TEXT NOT NULL,                  -- buy | sell | avoid
  strength INTEGER NOT NULL,
  watch_status TEXT, live INTEGER, shadow_tier TEXT,
  claim TEXT, rationale TEXT,
  PRIMARY KEY (d, tk, side)
);
```

Five tables exist that the first draft of this spec did not name, and the most important is `outcome`. Without it, running the desk for a year produces a year of files and no evidence, and the one claim the whole design rests on — that a gap between the fundamental record and the tape predicts a forward residual — is unfalsifiable by construction.

```sql
CREATE TABLE outcome (                 -- the record. every published row, scored forward
  d TEXT NOT NULL, tk TEXT NOT NULL, side TEXT NOT NULL,
  horizon INTEGER NOT NULL,            -- sessions forward: 5 | 21 | 63
  strength INTEGER, shadow_tier TEXT, claim TEXT,
  f_slow_on REAL, r21_at REAL, r126_at REAL,
  fwd_stock REAL, fwd_bench REAL, fwd_resid REAL,
  bench TEXT, resolved_at TEXT,
  PRIMARY KEY (d, tk, side, horizon)
);
CREATE TABLE fx (                      -- XXXUSD daily rates, for the USD conversion
  pair TEXT NOT NULL, d TEXT NOT NULL, rate REAL NOT NULL,
  PRIMARY KEY (pair, d)
);
CREATE TABLE price_audit (             -- per-symbol staleness and depth, written every sync
  d TEXT NOT NULL, symbol TEXT NOT NULL,
  last_bar TEXT, n_bars INTEGER, stale_days INTEGER,
  ok INTEGER NOT NULL DEFAULT 1, reason TEXT,
  PRIMARY KEY (d, symbol)
);
CREATE TABLE llm_call (                -- cost and failure ledger, one row per attempt
  ts TEXT NOT NULL, kind TEXT NOT NULL, tk TEXT,
  model TEXT, prompt_tok INTEGER, completion_tok INTEGER,
  reasoning_tok INTEGER, cost REAL, ok INTEGER, err TEXT, attempt INTEGER
);
```

`bar` gains a `usd` column, `story` gains `body_ok`, `n_sources`, `n_runs`, `last_seen`, `score_era` and `labelled`, `exposure` gains `model_claim`, `model_kill`, the two overlap counts and the `veto` reason, `factor` gains the on-claim sums, the benchmark, the raw beta and the peer residuals, `shadow` gains both streaks, `tier_since` and the kill state, `action` gains the chair and formula numbers plus the caps that bound it, and `thesis_cache` gains the mechanism block, the claim-token bag, the confirms list and `kills_source`. Migrations are applied in place, so an existing database is altered rather than dropped.

`story_id` is the SHA1 of a normalised, **date-independent** title key. Keying on the run date plus the title mints a fresh story every morning Workflow 3 re-briefs a rolling item: 283 stories in the current window appear on more than one run and one appears on fifty, each previously carrying its own exposure row, its own decay term and its own contribution to the `min_stories` floor. `asof` is the first date the story was briefed, so a story that ran for nine days decays from when it broke.

```sql
CREATE TABLE transcript_delta (
  event_id INTEGER NOT NULL, tk TEXT NOT NULL,
  event_date TEXT, event_type TEXT,
  pol INTEGER, mat INTEGER, claim INTEGER, kill INTEGER,
  moved TEXT, quote TEXT, url TEXT,
  PRIMARY KEY (event_id, tk)
);
CREATE TABLE x_read (
  d TEXT NOT NULL, name TEXT NOT NULL,
  sentiment TEXT, score INTEGER, summary TEXT, divergence TEXT,
  PRIMARY KEY (d, name)
);
CREATE TABLE bar (
  symbol TEXT NOT NULL, d TEXT NOT NULL,
  adj_close REAL NOT NULL,
  PRIMARY KEY (symbol, d)
);
CREATE TABLE factor (
  d TEXT NOT NULL, tk TEXT NOT NULL,
  f_fast REAL, f_slow REAL, r5 REAL, r21 REAL, r126 REAL, beta REAL,
  PRIMARY KEY (d, tk)
);
CREATE TABLE signal (
  signal_id TEXT PRIMARY KEY,         -- d + tk + side, one ticket forever
  d TEXT, tk TEXT, side TEXT, status TEXT
);
CREATE TABLE ord (
  signal_id TEXT PRIMARY KEY,
  ib_order_id INTEGER, state TEXT, submitted_at TEXT
);
```

`transcript_delta` is the 24-month object the transcript agent reads. `primary_doc` is the calendar and the kill-search hit, which is a different fact from what management changed. `x_read` is the slice of `sentiment_log` the X agent reads, so a later edit to the 7 MB state file does not change a morning already scored. `bar` is the FMP close history. `factor` is that morning's formula. `synthesis` is the four memos. `shadow` and `action` are the book and the list. `signal` and `ord` stay empty while mode is `shadow`. They are the only tables `submit` writes.

`story_id` is insert-ignore. A manual second run of Workflow 3 the same morning, and the seven-day follow-up memory that already refuses to re-summarise, do not double-count. A transcript file already on disk is not sent to the model again. The delta row is the record that it was done.

## 5. Existing workflows stay

Workflow 3 and Workflow 5 are not edited. No change to [[_watchers]], the digest prompt, the Assemble node, `brief_min`, or the Telegram ranking. The 0–10 score remains information value, and the news JSON continues to store `sum` only. The Assemble paste discussed earlier is not part of this build.

The desk reads that JSON and `sentiment_log` as they are written today. It takes more than `sum` from each story: `bodyOk` decides whether the item is weighed as verified, the distinct `members[].source` count scales a multi-source cluster, and `cluster` is kept for context. Carrying only the summary makes a single unverified headline weigh the same as a twelve-source body-confirmed cluster, and the n8n document calls headline-only items unverified by definition.

`sentiment_log` stays the crowd series (`d`, `name`, `score` −2..2). The desk strips a leading `$` and collapses the three malformed `THEMATIC (…)` header echoes onto `THEMATIC`, because `name` is the join key and those rows are otherwise orphaned from their theme's history. Two properties of that series are passed to the reader as context rather than treated as signal: 96% of rows sit at 0 or +1 and only 3% are bearish, so a one-point move is weak evidence; and `divergence` is non-null on 62% of rows against a prompt that says to return null unless the tension is genuine.

Signed exposures, transcript deltas, the thesis cache, and the four synthesis memos are `meta/muse-wonder` at effort `max`, called from `tools/divergence-desk/`, not from n8n. OpenRouter slug `meta/muse-wonder`, body `reasoning: {effort: "max"}` and an explicit `max_tokens`. That is Muse Wonder (Max). It is not Muse Wonder Full, which has no public token API. List price is $4 per million tokens in and $20 out, and reasoning is billed as output, so at effort `max` the thinking is most of the bill.

Backfill of `ex` on the existing corpus, score ≥ 8 only, is the same model, written into `story` and `exposure`, never back into the JSON. The JSON remains the `/retro` record. Token overlap against `thesis_cache` is what keeps a `claim` or `kill` label. A label that fails the overlap is stored as `side`.

## 6. Split cadence

The data fires daily and the chair fires weekly, because the two jobs have different economics and different half-lives. Prices, labels, the calendar and the book's streak machinery are worthless if they are a week old. The chair costs about a dollar a name over an uncompressed dossier, and a dossier does not change enough in a day to justify re-reading it.

| Clock (AEDT) | Job | Reads | Writes |
|---|---|---|---|
| 07:20 daily | Workflow 3, existing | Watchers, thesis filenames | News brief, `news_stories` JSON |
| W5's slot, daily | Workflow 5, existing | Theses' six sections, X | `sentiment_log`, X Intel |
| 08:50 weekdays | `desk transcripts` | Cached event lists; any new `transcript.available` event | `primary_doc` calendar, transcript cache, `transcript_delta` |
| 09:40 weekdays | `desk compute` | Universe, FMP prices, thesis hashes, Quartr calendar, unlabelled stories, the newest chair memo under `memo_max_age_d` | `bar`, `fx`, `price_audit`, `thesis_cache`, `exposure`, `primary_doc`, `factor`, `shadow`, `action`, `outcome`, the two Daily Intel files |
| 09:45 weekdays | `desk scorecard` | `outcome`, `exposure` | Desk Scorecard |
| 19:30 Sunday | `desk compute` | as above; this is the data refresh the chair depends on | as above |
| 20:00 Sunday | `desk synthesize` | Up to `synthesize_cap` dirty names, two chair passes each over the full dossier | `synthesis`, `factor` |

`compute` is the daily engine and it does the work the chair depends on: reload the Universe, ingest new stories, sync prices and write the price audit, re-extract any thesis whose content hash changed, sync the Quartr calendar, label up to `backfill_run_cap` unlabelled stories, score `shadow` from the price-only formula, write `action` from the newest chair memo under `memo_max_age_d`, resolve any forward outcome whose window has elapsed, and render.

Three properties make the weekly chair safe rather than merely cheaper.

- **The book is governed daily, not weekly.** `shadow_score` is price-only and recomputed every weekday, so the entry streak, the weak-morning exit, the tier freeze and the forced review all keep their daily cadence. The chair supplies the published side and the five sentences; it does not drive the book.
- **A mid-week event still acts on the day.** From 2026-11-01 this is true of every gate rather than three of them. `apply_caps` had a single call site inside `synthesize`, so a weight reaching Full, an earnings date entering the blackout, a status going `active` to `monitoring` on a name we do not hold, a thesis direction flipping to `avoid` and a new `kill_pending` all failed to re-gate until the following Sunday, and four of §8's "must not do" rows were reachable through that window. `compute` now re-applies the caps to the chair's own raw side against today's state (`_regate`), on top of the three forced cases that were already daily: a Live name leaving the book, losing `active` status, or taking a document-confirmed kill.
- **The chair refuses a stale dossier.** `dossier_ready` blocks the run if the benchmark series ends more than `max_bar_age_d` days ago, if more than `max_unlabelled` score ≥ 8 stories are unlabelled, if the price audit has not run, or if under 90% of theses have an extract. A run that costs tens of dollars reading a dossier that does not describe the week is worse than no run. `--force` overrides and says so in the log.

Queue apportionment matters once the chair is weekly. Nearly every name is dirty by Sunday, and the order is re-extracted first, then active before monitoring before draft, then oldest memo. With a cap equal to the active-plus-monitoring count the drafts would never be read at all, so `rotate_slots` reserves a slice for the oldest memos regardless of band and cycles the drafts through over about four weeks. The cap is the entire cost dial: 41 names is roughly $42 a week, 64 covers every active and monitoring name for about $65, and 96 covers the book for about $98.

Earnings blackout applies to buys, from the Quartr event date within `blackout_d`, with the `_catalyst.md` parser as the fallback. A `px = 1` exposure in the last two sessions also blocks a buy. Neither blocks a document-confirmed kill sell.

## 7. Optional broker follow

Default `mode` is `shadow`. The morning files are identical in all three modes. `submit` is a separate command, the only one that imports `ib_async`, and in `shadow` it exits before connecting.

When it is later armed, it may send only the single highest-strength action on a Live `Y` name: a buy that adds to a name we already hold below Full, or a sell that trims one. A BUY or AVOID on a Live `N` watchlist name is a recommendation in the file and never a ticket. It does not open a new name. It does not raise anyone into Full. It does not open a short. Notional is `0.0025 ×` net liquidation, capped at `$5,000`, day limit at the prior close minus 30 bp for a buy and plus 30 bp for a trim, unfilled orders cancelled the same US session. A trim is at most 25% of the position. One ticket a day in `live`. `paper` may send the whole action list so the record accumulates, on Gateway port 4002, and `live` on 4001 refuses to start until twenty paper sessions are in the `ord` table and `live_armed` has been set by hand.

The account id returned by the session must equal `ib_account` or the process writes `.data/desk/HALT` and sends nothing. Presence of that file stops every submit. Compute still publishes the list. IBC and the Gateway ini live in `/Users/alexcohen/ibc/` mode `600`, not in the vault. The 23:15 AEDT job is the US open at 23:30. The Mac cannot system-sleep on AC, or the job meets a dead socket and halts rather than chasing.

None of that is required for the list or the shadow book. Build sections 5 and 6 first. Leave `mode` at `shadow` until the action list has been read for a month and the Intel guide-cut has been seen to come out as a sell or as silence, not as a buy.

## 8. Setup that produces the files

```bash
mkdir -p /Users/alexcohen/InvestmentVault/tools/divergence-desk
cd /Users/alexcohen/InvestmentVault/tools/divergence-desk
python3.12 -m venv .venv
. .venv/bin/activate
pip install ib_async
```

`ib_async` is unused until `submit` exists. `config.toml` carries the paths, the half-lives (7 and 45), the news window (90 days), the transcript window (24 months), the price windows (21 and 126 sessions), `min_stories = 8`, the residual bands, `mode = "shadow"`, and `model = "meta/muse-wonder"` with `reasoning_effort = "max"`. The FMP key stays in `.data/config.json`. The OpenRouter key is an environment variable, used by `extract`, `transcripts`, and `synthesize`, and is not written into the vault.

Commands, in this order: `init`, `prices`, `extract`, `backfill`, `transcripts` (syncs the calendar and processes local transcript files; cannot fetch without a Quartr token), `synthesize`, `compute`, `outcomes`, `scorecard`. `audit` is read-only and prints the price-audit failures and the on-claim coverage per name. `submit` exists and exits before any broker call while `mode` is `shadow`. Cron lines are in §10. Do not add the submit cron.

Cutover check, by eye, on the first `Divergence` file, using the 31 Oct book as the standard:

| Name | What the file must not do |
|---|---|
| Intel | A buy. Status on the watchlist is monitoring, so the guide-cut is an AVOID, or silence inside the earnings blackout. It is not a shadow entry |
| AMD, TSM, or any other active Live `N` name | Being dropped for lack of a holding. The watchlist is the universe. A qualifying name is a BUY with Shadow `pending`, then a holding in the book after three mornings |
| A memory name down with the basket | A buy sourced from the watchlist's raw three-month figure. The basket residual has to be in sentence 2, and if the basket is the whole move the side is silence |
| Marvell on a takeout headline | An on-claim buy. The load-bearing sentence is the custom-ASIC seat, and a takeout story that does not share those tokens is `side`, strength capped |
| Palantir, Nebius | A BUY. Both are Live `Y` at Full. Full is not an add. They stay in the shadow book only while eligible |
| A draft row | A BUY or a shadow entry. Drafts are scored and can be AVOID. They are not holds |
| A name whose thesis says avoid | A shadow hold |
| Palantir on 31 Oct | A BUY on any ground. It is Full, and its earnings call is T+2, so the blackout blocks it independently. If the file shows a PLTR buy, `primary_doc` is empty and the calendar never synced |
| Pure Storage, Cerebras, SpaceX | A residual of any kind. FMP's own series for PSTG stops in April and the other two listed too recently for a 126-session window. They must appear in `## Abstained` with the reason, not carry a one-month figure computed off a six-month-old window |
| Cloudflare, Vertiv, Cameco | A residual against QQQ. Benchmarked against CIBR, GRID and URA the six-month figures are −51.6%, −2.1% and −0.4%; against QQQ they were +25.9%, −34.5% and −40.4%. A sign flip here is a side flip |
| Any name | A `kill` claim sourced from news alone. News gives `kill_pending`, capped at 70. Only a document quote gives `kill` at 90 |
| Any name | A published `claim` column derived from the news memo's prose. It is read from the stored exposure labels; a memo reading "not a confirmed kill" must not produce a `kill` |

### 8.1 Known limitations, stated rather than designed around

Five of these cannot be fixed in code and belong in the reading of every file the desk writes.

- **The horizon is the competitive one.** [[Mental Models/Generalist - Overview]] [G-2] holds that the one-to-six month window is where traditional long/short is most competitive and that the vault's edge is the three-to-five year datapoint the flow ignores. A ninety-day book scored on a one-month residual sits squarely in the competitive window. The shadow book is defensible as a review cycle for claims already written down; it is not defensible as evidence that we can trade the quarter.
- **The specific edge has a documented decay rate.** [[Research/2026-09-11 - LLM vs Vault Divergence Battery - synthesis]] cites Lu, Vulicevic and Xu finding LLM availability eliminates 46–61% of next-day post-news drift, and Lopez-Lira et al. finding a GPT-4 headline strategy's Sharpe falling from 6.54 to 1.22 as adoption rose. The desk trades the half of the edge that paper says has decayed. The `outcome` table exists so that claim can be tested here rather than assumed either way.
- **Three months of fundamentals against six months of price.** The news corpus begins 21 July 2026 and the X log 2 August. A `R_126` driven by events in months four to six has no fundamental record behind it and will present as unexplained divergence. Only the transcript backfill fixes this, and it needs a Quartr client.
- **All of the measured signal is the tape, and the news term subtracts.** On the clean panel in §11.10 the one-month reversal term carries a cross-sectional IC of +0.159 and the on-claim news impulse carries **−0.056**, with positive news predicting a lower forward residual inside every tape tercile. The desk is therefore not a fundamentals-versus-price divergence engine whatever the name on the file; it is a mean-reversion signal with a news term bolted on backwards, and because that term outweighs the price term four to one at the median the published composite scores an IC of zero. The part of the machinery that cost the most to build is the part destroying the edge.
- **The news corpus is not a neutral sample.** Workflow 3's admission rule is ticker- and standing-question-matched; the 11 September brief dropped a Morgan Stanley / Evercore product launch and the n8n document diagnoses market-structure stories as working-as-designed exclusions. The vault's stated edge is finding connections between optically insignificant datapoints, and the pipeline feeding this desk discards the optically insignificant by construction. A quiet corpus on a name is evidence of nothing.

## 9. What this does not do

It does not coerce a missing price into a zero residual, does not publish a residual off a stale or short series, does not let a token overlap create a label the model did not assign, does not treat a news-only kill as confirmed, does not derive a published field from a model's prose, and does not drop a name from the product because one call failed. It does not let the 0–10 score, the X sentiment score, or a price gap publish a buy on their own. It does not rewrite a thesis, a sector note, a weight cell, or a conviction. It does not treat an addressed callout as live and does not treat a fresh one as settled. It does not hold a name for ninety days by rolling the review date forward. It does not treat the holdings table as the universe, and it does not open names, shorts, or Full weights from the broker path. A watchlist buy in a name we do not hold stays in the file. It does not re-read a transcript it has already reduced to a delta, and it does not treat a Quartr-generated summary as evidence once that delta exists. A figure from Quartr appears in the file only as the URL the tool returned. The delta is not a Research note and does not enter a thesis. It does not run the judgement inside n8n, which still has no business placing a weight on the book.

## 10. One-shot build

Read this section and §1–§9. Do not read a chat transcript. Do not edit [[_watchers]], anything under `.agents/skills/` or `.claude/skills/`, any file in `.obsidian/`, any thesis, any sector note, [[Watchlist]], [[Live Portfolio]], or any n8n workflow. The Assemble paste is withdrawn. Workflow 3 keeps storing `sum` only. The desk labels exposures itself.

### 10.1 Locked decisions

| Decision | Value |
|---|---|
| Universe | Rendered Universe table in `Watchlist.md`, between `<!--TABLE-START-->` and `<!--TABLE-END-->`. Not the holdings table. Header labels are validated by name, not by column position |
| Live book | Read only, to set Live `Y`/`N` and to block a BUY on weight `Full` |
| Model | `x-ai/grok-4.7` with `reasoning.effort` = `max` for the chair, `low` for the mechanical jobs (`extract`, `exposure`). Replaced `meta/muse-wonder` on 2026-10-31: measured same-or-better analysis at $2/$6 against $4/$20, and it honours prompt caching where Muse Wonder returns zero cached tokens on an identical repeat. `model_<kind>` overrides the global per call type |
| LLM transport | `max_tokens` is always sent, default 24,000. The model spends its budget on reasoning first and returns **empty `content`** when it runs out, so a client with no token budget reads the answer out of the reasoning trace instead. Every call declares the keys its answer must carry; a response missing them, or echoing the prompt's own all-default schema, is a failure and is retried, never stored |
| Existing workflows | Unchanged. Their models stay `x-ai/grok-4.6` and `z-ai/glm-5.3-flash` |
| OpenRouter body | `provider.data_collection` = `deny` on every call |
| Price | FMP `stable/historical-price-eod/dividend-adjusted`, **not** `/full`. The `/full` endpoint returns no `adjClose` field at all, so a client that falls through to `close` silently stores unadjusted prices. FX pairs use `/full` and `close`, since forex has no adjusted series. Python computes `R_5`, `R_21`, `R_126`; the model does not |
| Currency | Non-USD closes are converted to USD with the matching `XXXUSD` pair before any return is taken. London lines quote in pence and are scaled by 1/100 first. 28 of 96 names are non-USD |
| Benchmark | One traded proxy per vault sector, mapped by exact sector name in `lib/bench.py`, with a keyword fallback. Not a substring guess over the sector string. A peer-basket residual is also computed from universe members sharing the sector, and the chair uses the basket when it and the benchmark residual disagree in sign |
| Beta | Estimated on the `beta_sessions` window immediately preceding each return window, separately per horizon, and shrunk toward 1.0 in proportion to its own standard error |
| News window | 90 days, last 14 days weighted as the decision inside the news-reader prompt |
| X window | 90 days of `sentiment_log` |
| Transcript window | 24 months of deltas. Raw transcript read once. Deltas enter the same decayed impulse as news, at the type weight |
| Shadow review | 90 calendar days, set on entry, never rolled forward |
| Mode | `shadow`. No IBKR, no IBC, no orders |
| Scorekeeping | Every published action and every shadow hold is scored forward at 5, 21 and 63 sessions into `outcome`, against the benchmark and beta the chair was shown. `desk scorecard` renders it. Nothing about the signal is believable without this table |
| Secrets | `~/.config/divergence-desk/env` holds `OPENROUTER_API_KEY`. That file already exists, mode `600`. Never print it, never copy it into the vault, never commit it. If a Quartr token is added later it goes in the same file as `QUARTR_API_KEY`. It is not there now. Missing Quartr token means `transcript_gap`, not a failed build |

### 10.2 What is already on disk

| Path | State |
|---|---|
| `/Users/alexcohen/InvestmentVault` | Vault root |
| `.data/config.json` | `{"fmp_api_key": "..."}` |
| `.data/news_stories/*.json` | Workflow 3 corpus from 2026-07-21. Field `stories[].sum` is the summary. No `ex` |
| `.data/x_engagement_state.json` | Key `sentiment_log`, list of `{d, name, sentiment, score, summary, divergence}` |
| `.data/quartr_watchlists.json` | `quartr_id` lookup. `30182` Vault Active, `30271` Vault Monitoring |
| `.data/quartr/events_wl*.json` | Event lists. No transcript bodies. Do not assume `transcript.available` |
| `~/.n8n/database.sqlite` | Do not open |
| `~/.config/divergence-desk/env` | OpenRouter key. Present |
| Python | `python3` is 3.9.6. Write 3.9-compatible code. No `match`, no `tomllib`, no `list[str]` on older runtimes required: `from __future__ import annotations` is enough on 3.9 |
| pm2 | Installed. Process `n8n` is already online. Do not restart it |
| IBC | Not installed. Leave it |

### 10.3 Package

Create `tools/divergence-desk/` with this layout. Dependencies in `requirements.txt`: `tomli` only. Do not install `ib_async`.

```
tools/divergence-desk/
  desk.py
  config.toml
  requirements.txt
  prompts/extract.md
  prompts/exposure.md
  prompts/transcript_delta.md
  prompts/chair_fundamental.md   -- pass one: price-blind analysis over the whole dossier
  prompts/chair_verdict.md       -- pass two: the tape, the prior, the dossier again, reconcile
  lib/llm.py
  lib/db.py
  lib/watchlist.py
  lib/thesis.py
  lib/triggers.py      -- deterministic Conviction Triggers parser: LOW/CLOSE are kills, HIGH are confirms
  lib/bench.py         -- sector -> benchmark map, currency and FX-pair map
  lib/news.py
  lib/prices.py
  lib/quartr.py
  lib/score.py
  lib/outcome.py       -- forward residuals, hit rates, on-claim coverage
  lib/render.py
```

`config.toml`, committed, no secrets:

```toml
mode = "shadow"
live_armed = false
model = "meta/muse-wonder"
reasoning_effort = "max"
vault = "/Users/alexcohen/InvestmentVault"
env_file = "/Users/alexcohen/.config/divergence-desk/env"
fmp_config = "/Users/alexcohen/InvestmentVault/.data/config.json"
db = "/Users/alexcohen/InvestmentVault/.data/desk/desk.sqlite"
halt = "/Users/alexcohen/InvestmentVault/.data/desk/HALT"
telegram_chat = "1779654963"

half_life_fast_d = 7
half_life_slow_d = 45
fast_window_d = 21
slow_window_d = 100
news_window_d = 90
transcript_window_d = 730
min_stories = 8
f_fast_min = 1.5
f_slow_min = 2.0
r21_band = 0.08
r126_upgrade = 0.08

beta_sessions = 126
residual_month = 21
residual_six = 126
shock_sessions = 5

notional_nav = 0.0025
notional_cap_usd = 5000
synthesize_cap = 8
transcript_cap = 8
paper_sessions_required = 20
```

`desk.py` loads `env_file` into the process environment if the variable is unset, without printing values. Subcommands: `init`, `extract`, `backfill`, `prices`, `transcripts`, `synthesize`, `compute`, `submit`. Each subcommand is idempotent. `submit` while `mode` is `shadow` prints `shadow` and exits 0. It does not import a broker library.

### 10.4 LLM client

`lib/llm.py` POSTs `https://openrouter.ai/api/v1/chat/completions`.

```json
{
  "model": "meta/muse-wonder",
  "messages": [{"role": "user", "content": "<prompt>"}],
  "reasoning": {"effort": "max"},
  "provider": {"data_collection": "deny"},
  "max_tokens": 24000
}
```

`max_tokens` is not optional. This model spends its budget on reasoning before it writes anything, and when the budget runs out it returns a **200 with empty `content`** and the whole answer sitting in `reasoning`. A client without a token budget therefore appears to work while actually reading its answers out of a chain of thought. Verified directly: at `max_tokens` 200 the content is `None`; at 4,000 the content is the JSON and the reasoning field is empty.

Do not parse the first JSON value in the response. Every prompt in §10.7 contains its own schema inline and every one of those templates is all-neutral (`pol 0, mat 1, claim 0, kill 0`, `strength 0`, empty strings), so a model that restates the shape before answering produces an echo that parses perfectly and stores neutral zeros as a real answer. Instead: enumerate every balanced JSON value in the content, require the answer to carry the keys that call declares, reject any candidate whose strings are all empty and whose lists are all empty, and take the **last** surviving candidate so an echo followed by an answer resolves to the answer. Treat `finish_reason: length` as a failure even when a value parsed.

Retry only on transport, rate-limit and parse failures, with exponential backoff and jitter. A 400, 401, 402 or 404 is a build or billing error and must surface on the first attempt: a 402 retried three times is three more requests against an account that has already said no. Record one `llm_call` row per attempt with the token counts, the reported cost and the error, so spend is attributable per job and a silent degradation is visible. Never log the Authorization header. A call that sends thesis text or a transcript uses this client and no other host.

Reasoning effort is per job. `effort_<kind>` in `config.toml` overrides the global `reasoning_effort` for one call type; only `effort_exposure` is set, to `low`. That is the one call whose answer Python independently re-checks by token overlap afterwards, so a weaker thinking pass is caught by the veto rather than trusted, and it costs $0.16 a batch against $0.37 and fifteen seconds against thirteen minutes. Every call that produces prose a human will read runs at `max`.

### 10.5 Schema

`init` creates `.data/desk/` and `desk.sqlite` in WAL mode with `busy_timeout` 5000, then the tables in §4. Add `content_hash` on `thesis_cache` as already specified. Seed `instrument` with one row per Universe ticker. Columns used: `tk` (FMP symbol, primary key), `fmp` (same string), `bench` (from the sector map in `lib/bench.py`), `bench_peer` (comma-joined cohort members for the peer basket), `memory_basket` (1 for `000660.KS`, `SNDK`, `285A.T`), `tradable` (1 only for a USD listing; non-USD stays 0), `currency` and `fx_pair` (from the exchange suffix), `priceable` (set from the price audit), `held`, `weight`. An instrument no longer in the Universe table is deleted on `seed`, so a row removed from the watchlist leaves the desk. `held` and `weight` are refreshed from [[Live Portfolio]] on every `compute`, not frozen at init.

### 10.6 Parsers

Watchlist. Read `Watchlist.md`. Take the markdown table between `<!--TABLE-START-->` and `<!--TABLE-END-->`. Columns are `#`, `Name`, `Ticker`, `Status`, `Live`, `1W`, `1M`, `3M`, `1Y`, `NTM P/E`. `Ticker` is the FMP symbol. `Status` is `active`, `monitoring`, or `draft`. `Live` is `Y` or `N`. Keep the raw `1M` and `3M` strings for the chair's price block. Skip a row with an empty ticker.

Live weights. Read `Live Portfolio.md` between the same HTML comments. Map ticker stem and full symbol onto weight `Full`, `High`, `Medium`, `Low`. If the watchlist says Live `N` and the holdings table contains the ticker, trust the holdings table and set Live `Y`. The reverse is also true: a holdings row sets Live `Y` even when the watchlist cell is stale.

Thesis join. For each ticker, find `Theses/*.md` whose frontmatter `ticker:` equals the symbol or the stem before the first dot. No match: the name can still be priced, and it cannot enter the shadow book. Sector file is `Sectors/{sector}.md` after stripping one leading `@`. Missing file: `sector_binding` empty, the rationale says so.

Hash. SHA256 of the exact strings passed to the extract prompt, not of the whole file. Thesis: frontmatter `status`, `conviction`, `sector`, plus the bodies of Summary, Key Non-consensus Insights, Bull Case, Bear Case, Risks, Outstanding Questions, Conviction Triggers. Sector: Key industry questions, first 1,500 characters of Competitive dynamics, first 1,500 of Investor heuristics. A Log append or a Key Metrics edit does not change the hash.

News. Walk `.data/news_stories/*.json`. A story id is the SHA1 of `date + title`. Insert-ignore into `story`. `sum` is the summary. `score` is the existing 0–10. Do not invent `ex` from the file. `tail` and `cut` are ignored.

X. Upsert `sentiment_log` into `x_read`. Strip a leading `$` from `name`.

### 10.7 Prompts

Write these files verbatim. Each ends by demanding a single JSON value and no preamble.

`prompts/extract.md`. Input placeholders `{ticker}`, `{body}`, `{sector_body}`.

```
You extract a cache for one covered company. Text between the markers is the only source. Do not use knowledge of the company beyond that text.

TICKER: {ticker}

THESIS:
{body}

SECTOR:
{sector_body}

Return one JSON object:
{"load_bearing":"","bear_line":"","regime":"compounder|cyclical|binary|unknown","regime_quote":"","kills":[],"sector_binding":"","direction":"long|avoid"}

load_bearing is one sentence: the claim the note says the multiple depends on. bear_line is the single hardest objection in the bear case. regime is unknown unless regime_quote is a contiguous substring of THESIS. kills are falsifiers copied from a CLOSE or LOW trigger or from an outstanding question, each a short phrase that appears in the text. sector_binding is the one key-industry question this name is a bet on, or empty. direction is avoid only when the thesis text itself says not to own the name, else long.
```

`prompts/exposure.md`. One call may batch up to 20 stories. Placeholders `{tickers}`, `{claims}` (ticker, load_bearing, kills), `{stories}` (id, date, score, sum).

```
Label each story for the covered book. Tickers: {tickers}.
Claims:
{claims}
Stories:
{stories}

For each story return exposures, at most four, only tickers the summary actually implicates. pol is -2..2. mat is 1, 2, or 3 (3 = guidance, capacity, pricing, a primary technical disclosure, a named contract). role is pri for the name the fact is about and thru for a named read-through. claim is 1 only when the fact bears on that ticker's load_bearing. kill is 1 only when the fact is one of that ticker's kills. px is 1 only when the event is itself the share-price reaction.

Return a JSON array: [{"id":"","px":0,"ex":[{"tk":"","pol":0,"mat":1,"role":"pri","claim":0,"kill":0}]}]
```

After the call, override `claim` and `kill` with the token rule in §3. A model flag that fails the overlap is stored as `side`.

`prompts/transcript_delta.md`. Placeholders `{ticker}`, `{event_type}`, `{event_date}`, `{load_bearing}`, `{kills}`, `{bear_line}`, `{prior}`, `{transcript}`, `{url}`.

```
What changed in the load-bearing claim on this call, versus the prior delta. Quote only a contiguous span of the transcript.

TICKER: {ticker}
EVENT: {event_type} {event_date}
URL: {url}
LOAD-BEARING: {load_bearing}
KILLS: {kills}
BEAR: {bear_line}
PRIOR DELTA: {prior}

TRANSCRIPT:
{transcript}

Return {"pol":0,"mat":1,"claim":0,"kill":0,"moved":"","quote":"","unchanged":""}.
quote must be a contiguous substring of TRANSCRIPT or empty. If quote is empty, claim and kill are 0.
```

Drop the row if `quote` is non-empty and not a substring. Type weights when the delta later enters the impulse: earnings call and CMD 1.0, fireside and investor update 0.7, conference and AGM 0.4.

`prompts/chair_fundamental.md`. The price-blind analysis pass. Receives the dossier described in §3.2 with every block scrubbed of price text, and returns `{"mechanism":"","at_issue":[],"against":"","falsifier_state":"","crowd_variable":"","fundamental_direction":"","confidence":"","evidence_quality":"","expected_tape":"","would_change_my_mind":""}`. `expected_tape` is a pre-registered prediction of what the share price should have done if the read is right, and it is what makes the second pass a reconciliation rather than a rationalisation. `evidence_quality` is where the model states how much of its own dossier is claim evidence rather than sector context, and it is the most useful single field for judging whether to believe the row.

`prompts/chair_verdict.md`. The only prompt containing `R_5`, `R_21`, `R_126`, beta, the benchmark, the peer-cohort residual, the watchlist figures and the price-only prior. It also receives pass one's output verbatim **and the whole dossier again**, so a verdict that contradicts the fundamental read can be checked against the source rather than against a summary of it, and where the two disagree the model must name the dated item that best explains the move or say that nothing in the file explains it. Returns `{"reconciliation":"","side":"buy|sell|avoid|flat","strength":0,"conviction_in_call":"","disagrees_with_prior":false,"sentences":["","","","",""]}`. Five sentences in the order in §2.1. The publisher, not the model, applies the caps in §3.

### 10.8 Build order

Run from `tools/divergence-desk` with `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt`.

1. `python desk.py init`. Acceptance: `desk.sqlite` exists, `instrument` count equals the Universe row count, no row has a null `tk`, and **`without a matched thesis` prints 0**. A ticker whose thesis frontmatter differs from the FMP symbol needs a row in `thesis.ALIAS` (`KLAC` → `KLA`, `ASM.AS` → `ASMI`, `8069.TW` → `EINK`, and every dotted Asian line). An unmatched name silently loses its sector, and therefore its benchmark, and defaults to QQQ.
2. `python desk.py extract --ticker MRVL`. Acceptance: one `thesis_cache` row, `load_bearing` non-empty, `regime` is `unknown` or `regime_quote` is a substring of the thesis. Then `python desk.py extract` for every changed hash. A sector hash change rewrites every thesis on that sector and marks those names dirty.
3. `python desk.py backfill --limit 5`. Acceptance: five `exposure` rows, each `claim` consistent with the overlap rule. Then `python desk.py backfill` for score ≥ 8 stories inside `news_window_d`. Do not rewrite the JSON files.
4. `python desk.py prices`. Acceptance: `bar` has every benchmark the sector map can emit, at least one USD name and one dotted name (`000660.KS` or `285A.T`), and a `usd` value on every non-USD bar. Second run inserts only new dates **unless** the stored series is shallower than `beta_sessions + residual_six`, in which case it refetches from the start: an incremental cursor can never deepen a short history, which is how a name whose source data stops mid-year keeps publishing a stale window as "the past month". `python desk.py audit` then lists every symbol whose series is stale, short, or missing an FX rate; those names abstain from a side rather than scoring a residual off bad bars.
5. `python desk.py transcripts`. With no `QUARTR_API_KEY`, exit 0 and write nothing. Do not call `search_companies`. Do not read `~/.n8n`. When a token exists later: `list_events` on watchlists `30182` and `30271` for the last 24 months and for yesterday through ten days ahead, cache under `.data/quartr/`, `read_transcript` only when `transcript.available` is true, one delta call, cap 8 per run, earnings before conferences.
6. `python desk.py synthesize --limit 1`. Acceptance: one `synthesis` row with four non-empty memos, `tag` set when the gates in §3.2 require it, and the news memo does not contain a return percentage that was not in the stories. Then `python desk.py synthesize` for up to `synthesize_cap` dirty names. Dirty means a thesis or sector hash change, a new transcript delta, a score ≥ 8 story in seven days, or an X score move of at least 1 point, and the last synthesis is missing or eight days old or the hash changed. Hash changes go first. A name with no transcript delta and at least one transcript-available event in the cache is not synthesised. It is `transcript_gap`. If the cache shows no transcript-available events at all, which is the state of the files today, do not block the chair: pass an empty transcript memo that says no transcript body is on disk, and tag `transcript_gap`. The chair may still run on news and X.
7. `python desk.py compute`. Acceptance: two new files, `Daily Intel/<today> - Divergence.md` and `Daily Intel/<today> - Shadow Book.md`, neither of which overwrites a same-day file. A second run the same day uses `-HHMMSS`. Intel is not a BUY. A draft is not a BUY and is not in the shadow book. A Live `Y` Full name is not a BUY. The shadow file's review date is today plus 90 days on entry and is unchanged on later mornings. Every name with no publishable side appears in the `## Abstained` table with the reason. `submit` is not invoked.
8. `python desk.py outcomes` then `python desk.py scorecard`. Acceptance: a `Daily Intel/<today> - Desk Scorecard.md` with a forward-residual table per horizon and the on-claim coverage table. On the first run the horizons are empty because no window has elapsed; the coverage table is the part that matters immediately, because it says whether `min_stories` is a gate any name can clear.

`compute` itself runs `prices`, `extract`, the Quartr calendar sync, and a capped `backfill` before it renders, so the scheduled job keeps the signal layer current. Without that the cron inserts stories forever and never labels one.

Stop conditions. Do not continue to a full backfill if the five-story smoke returns a stored `claim: on` on a summary that shares no tokens with the claim bag. Do not cron anything until step 7 has passed the cutover table in §8 and step 8 shows a median on-claim count that makes `min_stories` reachable.

### 10.9 Score and files

`compute` loads the latest `synthesis` row under eight days. It still computes `factor` from §3 so the chair's number can be capped. `shadow` uses the stickiness table in §2.2. `action` is the tier difference plus kills and avoids, as in §2.1. Render the five sentences from the chair when the row is fresh. A stale or gapped name prints the tag and no fresh side.

Telegram. The bot token is already inside n8n. Do not extract it. Step 7 writes the files even if Telegram is skipped. A later edit may post the top five rows to chat `1779654963` only after the operator puts `TELEGRAM_BOT_TOKEN` in the env file. Until then, log that Telegram was skipped.

### 10.10 Cron

Only after step 7 passes. pm2, no autorestart, so a crash cannot double-run. Do not restart the `n8n` process.

```bash
D=/Users/alexcohen/InvestmentVault/tools/divergence-desk
PY=$D/.venv/bin/python

# daily, weekdays: keep the dossier the chair reads current
pm2 start "$PY" --name desk-transcripts --cron "50 8 * * 1-5" --no-autorestart --time -- "$D/desk.py" transcripts
pm2 start "$PY" --name desk-compute     --cron "40 9 * * 1-5" --no-autorestart --time -- "$D/desk.py" compute
pm2 start "$PY" --name desk-scorecard   --cron "45 9 * * 1-5" --no-autorestart --time -- "$D/desk.py" scorecard

# Sunday evening: refresh the data, then the one expensive chair run
pm2 start "$PY" --name desk-sunday-data --cron "30 19 * * 0" --no-autorestart --time -- "$D/desk.py" compute
pm2 start "$PY" --name desk-chair       --cron "0 20 * * 0"  --no-autorestart --time -- "$D/desk.py" synthesize

pm2 save
```

`pm2 start` runs the job immediately as well as on the schedule, so stop each one after arming or the first fire is unscheduled and unbudgeted. A `stopped` app is the normal resting state for a `--no-autorestart` cron job and its cron still fires; that was verified directly on 2026-10-31 with a two-minute test schedule. `compute` refuses to start when `.vault-lock*` exists at the vault root. The Sunday pair is ordered 19:30 then 20:00 so the chair reads a dossier refreshed the same evening. `extract` and `backfill` of new stories run inside `compute` before the render, using the hash rule, so a thesis edited overnight is queued at the front of the next synthesis rather than scored on yesterday's memo.

Do not add a `desk-submit` cron.

### 10.11 Done

The build is done when `compute` has written both Daily Intel files, `mode` is still `shadow`, no n8n workflow was saved, no thesis file changed, and `git status` shows new files only under `tools/divergence-desk/` plus the two Daily Intel notes. `.data/` is gitignored. The OpenRouter key does not appear in `git grep` or in any vault file.

## 11. Rebuild record, 2026-10-31

The package described in §1–§10 was built and then audited against this spec. Roughly half the specified rules were absent from the code, the price layer was wrong in five independent ways, and the component that was meant to make this an LLM judgement rather than a keyword score was a keyword score. What follows is what changed and why, so a later session does not reintroduce any of it. Where this section and §1–§10 disagree, this section is the newer reading and §1–§10 have been edited to match.

### 11.1 The signal layer could not populate itself

`compute` ran neither `extract` nor `backfill`, though §10.10 required both. New stories were inserted and never labelled, so the scheduled job would have accumulated a corpus forever and produced no exposures: 7,427 stories had yielded five. Three further throughput defects compounded it. `compute` read only the current day's synthesis rather than the latest under `fresh_d`, so a name synthesised yesterday produced no row and `synthesis_stale` never printed. Every name carried the `transcript_gap` tag, and the freshness test treated that tag as perpetually dirty, so the queue re-ran the same names every morning. The queue sorted `held DESC, tk`, alphabetically, and never advanced past the first eight held tickers. `synthesize` selected `status = 'active'` only, which made the AVOID side unreachable and excluded Intel, the spec's own worked example.

### 11.2 The gates were specified and not built

`_watchers` listed fourteen dials as "Ignored". The earnings blackout was unreachable twice over: the helper had no call site, and `primary_doc` had no rows, and the filter looked for `event_type = 'earnings_call'` when Quartr emits `q_1` … `q_4`. The five strength caps (`side` 40, `kill_pending` 70, `primary_unread` 50, `kill_hit` 90, `transcript_led`) did not exist. Shadow exit, tier freeze, the forced review and the downgrade rule did not exist, and the tier was recomputed each morning against the *entry* threshold, so entry took three mornings and exit took one. The review date was rewritten to today plus ninety on every morning a name was held, which is the silent roll §9 forbids and the one behaviour that makes a ninety-day review meaningless. All of them are now implemented, and every cap that bound a published figure is recorded on the row and printed in the file.

The formula's two brakes were unreachable for a different reason: with `f_slow` near zero across the book, `formula_side` was `flat` universally, and both brakes required it not to be. The spec calls the formula the veto; it vetoed nothing. The formula now scores the on-claim-only sum, which is a number that moves, and the disagreement test is evaluated against the side the chair returned rather than the side a gate forced.

### 11.3 The judgement was a keyword test

`relabel` computed the token overlap independently of the model's answer and used it as the arbiter. On-claim was set by overlap alone, with the model's flag logically inert; worse, the kill branch was inverted, so a pure news overlap produced a hard `kill` while a model-flagged kill without overlap produced the softer `kill_pending`. The result on the one name that had been run: a positive-polarity Amazon read-through was stored as Marvell's confirmed kill, because it shared two words with a trigger line, and `impulse` then discarded it. The spec is the other way round and the code now follows it: the model decides, the overlap only vetoes, a veto is recorded with its reason, and news alone never confirms a kill.

The kill set itself was worse. The model was asked to copy falsifiers out of a section that contains HIGH, LOW and CLOSE triggers together, and it took them indiscriminately: Marvell's cached kills included "Marvell wins a primary socket against Broadcom/Alchip on merit" and "T4 co-lead awarded to Marvell", both bull conditions. Python now parses the section on the direction markers, 73 of 110 theses parse cleanly, and the model is asked only for the other 37 with the row marked `inferred`.

The claim bag was one sentence, which is both too narrow and the wrong thing. [[Research/2026-09-11 - LLM vs Vault Divergence Battery - synthesis]] measured 41% of this vault's Key Non-consensus Insights as absent from a naive model's read and 15% as contradicted; the one sentence a model will write is the part of a thesis it would have produced anyway. The cache now carries the insight block, the extract prompt presents it as the substance of the claim, and the veto is two-tier: a tight hit on the sentence, or a looser hit on the mechanism that still touches the sentence at least once. Measured on the corpus, the on-claim rate moved from zero of five under the old rule, through 79% with an undiscriminating single-tier wide bag, to 57% with visible vetoes. That number is now observable per name in `desk audit` and tunable from `_watchers`, which matters more than its current value.

### 11.4 The price layer was wrong in five ways

Measured across 92 names against the previous run: **12 names had their one-month residual change sign and 12 their six-month residual**, median absolute correction 4.7 and 6.7 percentage points, median beta correction 0.43, largest single correction 77.5 points. A sign flip is a side flip.

| Defect | Example |
|---|---|
| `/full` endpoint carries no `adjClose`, so every bar was an unadjusted close | MediaTek's adjusted and raw series differ 4.5% over sixteen months |
| No FX conversion on 28 non-USD names | SK Hynix's one-month residual read −15.5%; it is −5.2% |
| Benchmark chosen by substring over the sector string | Cloudflare +25.9% against QQQ, −51.6% against CIBR; Vertiv −34.5% against QQQ, −2.1% against GRID; Cameco −40.4% against QQQ, −0.4% against URA |
| Beta lagged by its own length for every horizon, and unshrunk | SK Hynix 0.27 against a full-sample 0.71; Marvell 0.96 against 1.62, which is why the published 31 October row claimed a −11.9% one-month residual where the figure is −1.8% |
| Each leg of a return indexed on its own series | 126 Korean sessions span a different calendar period from 126 SMH sessions |

A missing or stale series now abstains. Coercing it to a zero residual scores the name as having moved exactly with its benchmark, which is an opinion. Four names abstain today on source data: Pure Storage, whose FMP series stops on 17 April and was publishing that window as "the past month"; Cerebras and SpaceX, listed too recently for 126 sessions; and two symbols FMP does not resolve at all.

### 11.5 The readers were not blind

The split exists, in the spec's own words, to stop a fundamental story being fitted to a chart that has already moved. Measured on the corpus: 37% of score ≥ 8 news summaries and 59% of `sentiment_log` rows contain a percentage or a share-price verb, the X summaries quote chart setups in so many words, and the cached load-bearing sentence began "At $222.02 the multiple depends on…" while the stock traded at 275. The corpora and the claim text are now scrubbed before the call and the substitution count is stored. The queue no longer ranks by `|R_21|`, which selected which names got a price-blind read using the price.

### 11.6 Silent failures that reached a published number

The client accepted the first JSON value in the response and fell back to the reasoning trace. Because every prompt carries its own all-neutral schema inline, an echoed template parsed as a successful answer and wrote `pol 0, mat 1, claim 0, kill 0` or `strength 0`. The underlying cause was no `max_tokens`: this model spends its budget on reasoning and returns empty `content` when it runs out. Every call now declares the keys its answer must carry, rejects an all-default echo, sends an explicit token budget, retries only on transport, rate and parse failures with backoff, and records cost and failure per attempt in `llm_call`.

The published `claim` column was a substring match on the news reader's prose: `"kill" in oc` fired on a memo reading "not a confirmed kill", which is how the 31 October row was labelled `kill` while printing FLAT 36. It is now read from the stored exposure labels. A failed reader or chair call used to `continue`, removing the name from the product with no trace; it now writes an abstain row with the reason, and every abstention prints in the file.

A story's id was the SHA1 of the run date plus the title, so a rolling story minted a fresh row every morning: 283 stories in the window appear on more than one run and one appears on fifty, each previously carrying its own decay term and its own contribution to the `min_stories` floor. The id is now a normalised, date-independent title key and `asof` is the first appearance.

### 11.7 What is now measurable

There was no outcome, forward-return, hit-rate or backtest table anywhere in the package, so running it for a year would have produced a year of files and no evidence. `outcome` scores every published action and every shadow hold forward at 5, 21 and 63 sessions against the benchmark and beta the chair saw; `desk scorecard` renders it next to the on-claim coverage per name. Until that table has a year in it, the correct posture toward every number this desk prints is that it is a hypothesis with a recorded prediction attached, which is the only form in which it can earn trust.

### 11.8 Still open

- **The transcript corpus does not exist.** Three of 59 cached events advertise a transcript and none are earnings; the two transcript bodies on disk are both partial and both Marvell. `desk transcripts` syncs the calendar and processes local files, and cannot fetch: there is no `QUARTR_API_KEY`, and the stored MCP token failed on 26 October with `invalid_client`. Re-registering that client is the single highest-value unblock, because it is the only source that can carry a 24-month fundamental record against a six-month residual.
- **Benchmarks are single traded proxies, not a factor model.** A one-factor residual on a book where roughly half the names are levered to the same AI-capex cycle leaves sub-factor exposure in the residual. The peer basket is a partial answer; most vault sectors have too few active members to form one.
- **`regime` lands on `unknown` for about 40% of the book**, because the quotation test is strict and models paraphrase. That is the conservative failure, and it keeps the chase penalty at 1.0, but it also means the mean-reversion-versus-trend call is unmade on those names.
- **No concentration gate.** Nothing stops the shadow book filling with ten names that are one trade. The vault already computes dependency fingerprints; the book should read them.
- **Cost.** A full corpus label is the dominant one-off expense and reasoning at `max` is most of it. The dial exists; the decision to keep every desk call on Muse Wonder at `max` is the operator's, not the code's.

### 11.9 First run on the rebuilt package, 2026-10-31

| Step | Result |
|---|---|
| `init` | 96 instruments, every one matched to a thesis once the ticker aliases were added, 22 distinct benchmarks |
| `prices` | 39,088 adjusted bars across 115 symbols plus 4,170 FX rows; 6 symbols flagged unusable and now abstain |
| `extract` | 96 names, 0 failures, $8.86. Kills parsed deterministically for 60, inferred for 36. Regimes: 27 compounder, 18 semi-cyclical, 7 cyclical, 4 binary, 40 unknown. 8 names read `direction: avoid`, all of them draft notes |
| `backfill` | **4,453 of 4,455** score ≥ 8 stories labelled, 8,185 exposures, 3,764 of them on-claim. The overlap veto rejected **1,080** model labels, each with the reason stored. Only **2 kill-pendings across 4,453 stories** |
| `transcripts` | 43 calendar events written to `primary_doc`, 2 Marvell deltas from the partial transcripts on disk. The blackout now blocks 25 names, 16 of them via the `_catalyst.md` fallback |
| `synthesize` | 8 names, 32 calls, $2.87. The formula produced a non-flat side for the first time, so its veto is live |
| `compute` | 2 actions, 0 holds, 94 abstentions each with a stated reason |
| `scorecard` | Written. All three horizons empty, correctly: nothing has been published long enough to score |

**The reachability answer.** **54 of the 89 names with any exposure clear `min_stories` = 8, median 19 on-claim stories per name.** Under the old rule the gate was unreachable: Marvell returned zero on-claim stories out of five labelled, and `n_on` was zero for all 96 names. The gate is a gate rather than a wall, and the binding constraint on a buy has moved from the story count to the impulse and the residual, which is where it belongs.

Two results worth keeping in view. The first is that **only two news stories in 4,453 asserted a kill**, and neither is document-confirmed. Falsifiers written as specific events ("Trainium 4 socket goes exclusively to Alchip") are not what wires report, so the kill machinery will fire from transcripts or not at all, which is what §3.1 intends and another reason the Quartr unblock is the priority. The second is that `min_stories` is now trivially met for well-covered names and unreachable for thin ones, so it discriminates by coverage rather than by evidence; the dial is in `_watchers` and the scorecard is the thing to tune it against.

Three gates fired on real names on the first run, none of which existed before: SK Hynix went flat on an earnings blackout at T−3, Lam Research's buy was cut from the chair's 78 to 50 by `primary_unread` because its latest call has no stored delta, and Palantir was blocked at T+2 exactly as the §8 cutover table requires.

**Budget.** The OpenRouter account has $175 of lifetime credit and $165.41 of it was already consumed, so the rebuild ran into a hard 402 part-way through the corpus label. Labelling at `reasoning.effort: max` cost $0.37 a batch and took thirteen minutes; at `low` it costs $0.16 and takes fifteen seconds, with the overlap veto still checking the answer afterwards. That is now a per-job dial (`effort_exposure`), and it is the only call that does not run at `max`. A full weekday with the crons armed is roughly $6: twelve chair sets at $0.36 a name plus a 300-story label top-up. The remaining 3,126 unlabelled stories drain at 300 a day inside `compute`, so the corpus completes in about ten weekdays without a separate batch.

### 11.10 What the record says so far

**The figures first written into this section were wrong and are superseded by [[Research/2026-10-31 - Divergence Desk Signal Strength Backtest - synthesis]].** They were produced before we found that `score.impulse` clamped a negative story age to zero instead of excluding the story. Live, a story is never dated after today and the clamp never fires; in a backtest `today` is a past formation date, so every observation was fed news published *after* it, at full weight. The target cell read +2.39% against its base rate on the contaminated panel and −0.44% once future news is removed. The fix is a `s.asof <= ?` filter in the impulse query and a `continue` in place of the clamp, and the lesson is that the plausible-looking number and the correct one were indistinguishable by inspection.

What the clean panel says, measured cross-sectionally within each formation date, which is the only way to read a universe where half the names are the same AI-capex trade:

| Signal | mean IC, 21 sessions | right sign on | Q5 − Q1 |
|---|---|---|---|
| `−R_21`, one-month reversal | **+0.159** | 93% of 14 dates | **+5.79%** |
| `−R_126`, six-month | −0.004 | 50% | — |
| **`shadow_score`, published** | **−0.004** | 43% | **−1.78%** |
| `F_slow_on`, news impulse | **−0.056** | 36% | −4.99% |
| `n_on`, on-claim story count | −0.053 | **7%** | **−6.34%** |

Three conclusions follow, and none of them flatter the design.

The price axis works and the fundamental axis does not. Ranking by how far a name has lagged its sector benchmark over a month predicts the next month's residual with an IC of +0.159, broad across every cohort large enough to measure, and strengthening from +0.084 at five sessions. The on-claim news impulse has the wrong sign, and not weakly: inside every tape tercile, positive on-claim news predicts a lower forward residual than negative news, by 3.5 points among names that have lagged and 4.8 among names that have run. The best cell in the table is a name that has lagged with **no** on-claim news (+1.96%); the cell the desk is built to buy is −1.84%.

The composite nets to nothing because of the scaling defect, not in spite of it. `F_slow_on` is an unnormalised sum over on-claim stories, median absolute value 2.0 against a median lag-and-chase reward of 0.54, so a term with negative predictive value outweighs a term with positive predictive value four to one at the median and sixty to one in the tail. That is the whole explanation for `shadow_score` scoring −0.004 while one of its inputs scores +0.159. Normalising the news term per story moves its IC to +0.018 and its date consistency to 64%, which shows the scaling inverts the sign of the contribution rather than merely muting it, but the normalised term's quintile spread is still negative, so normalising stops the harm without creating value.

`min_stories` selects toward the names that did worse. The story count is the most reliably wrong variable in the set, with the wrong sign on thirteen of fourteen dates. The likely mechanism is that on-claim volume is a disguised crowding factor: Workflow 3's admission rule is salience-matched, so the names with the most on-claim stories are the names already most discussed, which over this window were the crowded AI trades that gave back most. One regime cannot separate that from a genuinely inverted fundamental signal, and the distinction decides whether the term is repaired or deleted.

The regime penalties are contradicted twice, from independent tests. Reversal IC by regime: compounder **+0.214**, unknown +0.109, semi-cyclical **+0.087**. Mean reversion is strongest where `pen_compounder = 0.5` discounts the chase penalty most. The multipliers are deliberately unchanged; see the sample constraint below.

**Analytical weight.** Fourteen formation dates at the twenty-one session horizon and **two non-overlapping** ones. Nothing at sixty-three sessions, so the horizon the shadow book is actually held over is untested. Overlap inflates the reported t-statistics by roughly √(21/2), so t = 4.58 reads nearer 1.4. One regime: formation August to September 2026, outcomes into an October semiconductor drawdown. Claim definitions are as of today applied to past news, so there is hindsight in what counted as on-claim though none in the price. The universe is today's Watchlist, so anything dropped earlier is absent. And the chair cannot be evaluated at all: all 91 memos are dated 31 October, so the model layer has no record yet.

**Remediation applied 2026-10-31.** Five changes, each removing an unsupported term rather than adding a fitted one, which is the only kind of change two independent draws can justify.

| Change | Dial | Why |
|---|---|---|
| Divide the on-claim impulse by the on-claim count | `news_norm = per_story` | The raw sum outweighed the price term four to one at the median and sixty to one in the tail; dividing also moved the news IC from −0.056 to +0.018 |
| Drop the six-month residual from the score | `str_r126`, `w_lag_6`, `w_chase_6` → 0 | IC −0.004. Still computed, still shown to the chair, still gates a cyclical |
| Stop rewarding coverage | `str_on_claim` → 0 | Coverage had the worst record of any variable, wrong-signed on 13 of 14 dates |
| Stop requiring coverage | `min_stories` 8 → 1 | The floor selected toward the names that did worse |
| Rescale the formula bars | `f_slow_min` 2.0 → 0.75, `f_fast_min` 1.5 → 0.5 | The impulse is now an average story, median 0.39 and p90 1.62, not a sum |

Result, same panel and same method: **`shadow_score` IC −0.004 → +0.122**, right-signed on 93% of dates against 43%, quintile spread −1.78% → **+4.05%** right-signed on 86%, and on the two independent dates −0.023 → +0.150. The composite now captures roughly three quarters of the standalone reversal term (+0.122 against +0.159) and does not beat it, which is the honest summary: the news component has stopped destroying the price signal and has not yet been shown to add anything to it. The regime penalties are deliberately untouched.

**The shadow book stays shut.** `signal_validated = 0` blocks new entries while existing holds are governed normally and can still exit, so the book drains rather than freezing, and every published row carries an `unvalidated` tag with the measured IC in the file header. Two independent draws from one drawdown quarter is not a mandate, however much better the number looks. The gate opens when the live `outcome` table earns it, and that is the only thing in this build that can.

### 11.11 Judgement pass, 2026-11-01

A four-way audit of the rebuilt package, run against the code rather than against the record: the statistical layer, the control flow against §1-§9, the prompt layer, and the three configuration sources reconciled against each other. The governing finding was that the operative dial set is `_watchers`, not `config.toml`, and that nothing stored carried a fingerprint, so a published figure could not be reproduced. The proof was that two independent audits measured different attainable ranges for `shadow_score` on the same database, and that re-running `score.formula` under `news_norm = "raw"` reproduces the stored 2026-10-31 side distribution exactly (14 buy / 1 sell / 76 flat) while the dials now read `off`. Every row the desk writes now carries `cfg_hash`, resolvable through the new `run_config` table.

**The price layer was wrong in two further ways, both systematic.** `_aligned` pairs series on calendar date, so a 15:30 KST close sat beside a 16:00 EST close that had not happened yet, and the contemporaneous slope therefore understated every non-US beta by roughly half: 000660.KS loads 0.766 on contemporaneous SMH and 0.893 on the lagged session, against 0.014 on the lag for NVDA as a control. Beta is now the Dimson sum of both coefficients. Separately the Vasicek prior was centred on 1.0 for every name, against cohort medians of GRID 2.85, CIBR 1.52, SMH 1.39 and XLY 0.51, and now shrinks toward the leave-one-out median of the other names on the same benchmark, computed as of the formation date.

| Measured across 91 priceable names | |
|---|---|
| Sign flips in `R_21` | **8** |
| Median absolute change | 1.05pp |
| Largest change | 12.19pp (000660.KS, -5.20% to +6.99%) |
| The eleven largest movers | all Asian listings |
| US controls | AMD +0.09pp, TSM -0.03pp |
| Reversal IC, 21 sessions | +0.1588 → **+0.1629** |

That last row is the part worth keeping. The defect displaced individual names hard enough to flip eight sides, and it did **not** manufacture the edge: the claim that the measured +0.159 was contaminated by a time-zone artefact was wrong, and the corrected panel reads marginally stronger. A within-date rank was not enough protection against an error common to a group, and measuring the correction was the only way to find out which it was.

**The published file was not what §2 describes.** `desk.py` truncated the abstain table at sixty rows, so nine universe members, one of them held, appeared nowhere in the file at all. `apply_caps` had one call site inside `synthesize`, so every gate was frozen for up to `memo_max_age_d` days. `price_ok` was consulted only on the no-memo branch, so a name whose feed broke mid-week kept publishing Sunday's side off a residual nobody had recomputed. `_store_gap`'s abstain row outranked a valid memo on `ORDER BY d DESC`, so one transport failure removed a name for a week. A chair SELL on a name we do not hold published as SELL rather than AVOID. All five are fixed; the first is a one-character change that had been losing a quarter of the universe.

**The book could not do the thing it exists to do.** With news off, `shadow_score` reduces to `w_lag·max(-R_21,0) - pen·w_chase·max(R_21,0)`, which is non-negative for every name that has fallen, so a negative `exit_score` was reachable only by a name that had **run** and the five-morning exit was structurally incapable of draining a hold whose claim had deteriorated on a falling price. A weak morning is now also recorded when the chair's own side is sell or avoid, which is the channel that was missing. The four score thresholds were never rescaled when the news term was switched off and implied residuals of -25% to enter and -50% to upgrade against a book minimum of -38%, so no tier upgrade of any kind could occur; they are now derived from dials already in the file (`w_lag_m × r21_upgrade` to enter, `w_lag_m × r21_full_at` to upgrade) rather than fitted to a cross-section. `_claim_label` had no date predicate at all, so a kill was permanent: a ninety-day-old wire story emitted a forced sell every morning forever and locked the name out of the book for good. The kill-pending patience counted calendar days where the spec says mornings, evicting a Friday kill two mornings early. A previous shadow row of any age could carry a streak forward, so a ticker removed from the Watchlist and re-added weeks later entered on one good morning.

**The formula's brakes were dead again, in exactly the shape §11.2 records.** `news_norm = off` zeroes the on-claim impulse inside `impulse` itself, and `formula`'s buy and sell gates both read it, so `formula_side` was permanently `flat`, `disagree_cap` was unreachable, and `formula_strength` collapsed to `20 × min(|R_21|/0.12, 1)`: a 0-to-20 quantity printed beside a 0-to-100 chair number, with `str_slow` at 40 multiplying zero and `str_sector` at 10 multiplying a hardcoded `False`. The prior shown to the chair is now the **within-date decile rank of `R_21`**, which is the construction the +0.163 IC was measured on, and `str_slow` and `str_sector` are set to 0 so the dials are honest rather than silently inert. `disagree_cap` is tagged but not applied while `signal_validated = 0`: a chair fighting the prior is the product, capping it at 45 guarantees a strong divergence call can never be published, and suppressing the magnitude destroys the data needed to learn whether the disagreement is informative.

**The price-blind pass was not price-blind.** `redact_prices` filtered percentages adjacent to a direction verb, not prices. Measured over all 110 theses on the exact seven sections the chair receives, after redaction: 57 still carried a bare `$NNN.NN` share level, 95 an `Nx` valuation multiple, 29 an analyst target or rating. Conviction Triggers were never redacted at all, so 131 of 528 falsifier lines walked in carrying price language, including Advantest's `Stock trades above ¥10,000 (~55-60x forward P/E)` to a pass then asked whether a falsifier had moved. The marker made it worse by announcing where a number had been: `At $222.02 ... MRVL is[price redacted] off its June 22 peak of $329.88` leaves both endpoints, so the return is recoverable by division. The model had told us, and we had not read it: its `expected_tape` opened `"Counterfactual, fundamentals-only expectation"`, which is a model flagging that it knows the path and is being asked to perform ignorance of it.

The scrub now also catches share levels with and without cents, price ranges, spelled-out percentages, valuation multiples in either order, targets and ratings, and admits a bare ticker as the subject of a price verb. It deliberately **keeps** fundamental percentages, which the old pattern destroyed: a gross margin, a growth rate and a share of volume are the quantities the pass is paid to reason about, and removing every percentage to prevent reconstruction of a return was buying blindness at the price of the analysis. After: **0 share levels, 0 targets or ratings, and 0 valuation multiples in the falsifier lines** across the book.

| Residual leak after the rewrite | |
|---|---|
| Theses carrying a share level | 57 → **0** |
| Carrying a target or rating | 29 → **0** |
| Valuation multiples in falsifiers | 9 → **0** |
| Fundamental percentages preserved | all tested cases, 0 redactions |

**The chair is now gradeable, which it was not.** `expected_tape` was prose and came back as `"modestly to moderately positive"`, so the second pass's reconciliation could not be compared to anything and the entire two-pass architecture was unfalsifiable. It is now a typed object carrying `sign`, a two-element `band_pct` in percentage points, an explicit basis of residual-versus-sector-benchmark, a 21-session horizon and a `conditional_on` pointer to the dated finding the band rests on, rejected and retried when the band is absent, and stored as columns. Nine of twelve chair fields were write-only, including `at_issue` (the densest reasoning in the memo) and `reconciliation` (which the prompt itself calls the most important field); `at_issue`, `reconciliation`, `falsifier_state`, `would_change_my_mind`, `confidence`, `fundamental_direction` and the chair's raw side are now persisted. `falsifier_state` indexes the enumerated kill list so it joins to our own kill record. 65 of 96 verdicts were flat, flat rows wrote no `action` row, and `outcome.resolve` reads only `action` and `shadow`, so two thirds of the chair's output could never be graded; a flat verdict now writes a recorded-not-published row. `outcome` carries the chair's side and strength, the prior's, the band and the confidence, so chair-versus-prior can be scored head to head.

First run on the new path, MRVL, $0.54:

| | |
|---|---|
| Pre-registered, price-blind | `sign: down`, band **-8.0 to 0.0** pp, 21 sessions, conditional on the 2026-10-31 Lumentum finding |
| Realised `R_21` | **-3.78%** |
| Verdict | **INSIDE**, 0.0pp miss, stated numerically in the first clause of `reconciliation` |
| `at_issue` | **14** structured dated findings, each naming the link it touches |
| `side_preprior` | flat 24, identical to the published call, so no prior adoption |
| Redactions in the dossier | 1,027 |

A twelve-week-old memo is now graded by one join: `SELECT tk, et_sign, et_lo, et_hi, r21 FROM synthesis JOIN factor USING (d, tk) WHERE r21*100 NOT BETWEEN et_lo AND et_hi`. That query is the difference between a chair that is expensive and a chair that is accountable.

**What the chair reads changed too.** The desk referenced `/Mental Models` nowhere, across `desk.py`, `lib/` and all five prompts, while `CLAUDE.md` makes that read mandatory before any investment analysis and the desk is the largest producer of investment judgement in the vault. The generalist file, the industry file matching the sector, and any lens the thesis itself cites are now the **first** block in the chair prompt, framed adversarially per the library's own reading protocol, which makes agreement a trigger to disconfirm rather than to commit. Loading all of them was 30,415 tokens of generic framework in front of a specific dossier, so the lens files are scoped to what the note cites, bringing it to 13,626. The sector note's Competitive dynamics and Investor heuristics were hard-capped at 1,500 characters each against medians of 8,669 and 6,212, discarding 785,630 characters across 53 notes, and now pass whole. The thesis `## Mental Models` and a bounded tail of `## Log` are included, which is what lets the chair answer where the claim sits versus where the note **assumes** it is with a date attached.

The prompt is ordered general to specific, models then sector then name, and the queue is sorted by sector, so consecutive names share that prefix and it bills at the cached rate. On the twelve Semiconductor Capital Equipment names the full sector note costs $0.043 this way against $0.336 unsorted, which is less than the $0.061 the truncated version cost. Fuller analysis for less money, which is the only kind of change that needs no trade-off argument.

**Two reliability fixes and a throughput one.** Two of the four pass-two calls that had ever run died on `HTTP 400 "Input must have at least 1 token."`, which is absent from `RETRYABLE_STATUS`, so the name abstained unretried; `llm.complete` now rejects an empty turn as a caller error and the chair falls back to a single fresh prompt rather than losing the name. A present-but-unparseable `_watchers` value left a raw string in the config, which depending on the read path reverted to a hardcoded default, raised an uncaught `ValueError`, or (for `story_min`, bound straight into SQL) matched no rows and made the unlabelled count read zero, so the staleness gate passed because the check had broken; a bad cell now reverts to `config.toml` loudly. `synthesize_cap` moves 64 → 72, because `active` plus `monitoring` is exactly 64 and `rotate_slots` is carved out of the cap rather than added to it, so eight covered names were bumped every Sunday and went dark for about four days under `memo_max_age_d`. `_apportion` sorted its reserved tail by the human-readable reason string, so a never-chaired name was the last thing the reserve would ever pick; it now sorts on the memo date parsed out of it.

**Still open after this pass.** The 96 pre-remediation memos are archived to `synthesis_archive` and cleared from the publish path, because they were written under `news_norm = raw` and carry caps the current dials cannot reproduce; the file is therefore all abstentions until the chair runs again. `outcome` is still empty, so nothing here is yet validated by a forward number. `panel` no longer filters on `priceable`, which removed a survivorship hole, but the universe is still today's Watchlist. Story metadata is rolled up onto a first-appearance timestamp, so 273 of 6,992 stories carry later `body_ok` and `n_sources` against an earlier `asof`, which is a mild lookahead that is inert while `news_norm = off` and would need fixing before news is ever switched back on. `non_overlapping` still approximates sessions with calendar days. The chair named outlets in `at_issue` that the dossier does not carry, which is a confabulation the prompt now forbids in the published sentences but not in that field. `telegram_chat` has no reader and §2.1's Telegram line is unbuilt. 21 of the 89 `_watchers` rows were inert; `str_slow`, `str_sector` and the four thresholds are now honest, but `w_pri`, `w_thru`, `w_px` and the rest of the impulse weights remain dead for as long as the news term is off, and the file's claim that every row reaches a decision is still too strong.

### 11.12 The book opened, 2026-11-16

`signal_validated` 0 -> 1 on an explicit decision by the operator, recorded here because it is the one switch in this build that turns a research surface into a position-taking rule, and because the evidence did not earn it: the nine-month portfolio simulation in §11.13 found the entry rule returned +45.9% against +46.6% for equal-weighting the same universe, at 45.5% volatility against 34.4% and a 27.7% drawdown against 21.8%. It is open as a paid experiment to generate the forward record the backtest could not supply, with `mode` still `shadow` so no order is ever sent.

Two decisions were separated at the same time. Capping the chair when it disagrees with the price prior had been gated on `signal_validated`, which conflated "the rule may take positions" with "the rule's direction may overrule a considered read". The nine-month panel answers the second question no, so `prior_veto` is now its own dial, default 0: every disagreement is still tagged on the row, and none of them caps the chair. Set it only if the forward record shows the chair is the worse of the two when they conflict.

**A defect surfaced in the first six entries and was fixed before the book accumulated any history.** The shadow loop ran `ORDER BY tk` and made the entry decision inside the same pass that computed the score, so when `max_per_bench` bound it allocated the cohort's slots alphabetically. The first run handed the four SMH slots to 285A.T (0.71), 2802.T (0.82), 6981.T (0.61) and MRVL (0.97), displacing SNDK at 0.71 and leaving NVDA at 0.99 out on ticker spelling. §11.1 records the identical alphabetical-ordering failure in the synthesis queue; this was the concentration gate's version of it. The loop is now two passes: score everything, then decide in descending score order, with incumbents sorted ahead of new candidates so a full cohort cannot evict a holding for a marginally better score.

Opening book, all entered 2026-11-16, review 2027-02-14:

| Ticker | Bench | Tier | Score | Qualifying mornings |
|---|---|---|---|---|
| NBIS | SKYY | Medium | 1.69 | 15 |
| NOW | IGV | High | 1.18 | 7 |
| MRVL | SMH | Medium | 0.97 | 12 |
| 2802.T | SMH | Medium | 0.82 | 4 |
| SNDK | SMH | Medium | 0.71 | 3 |
| 285A.T | SMH | Medium | 0.71 | 6 |

Two names cleared the score bar and were correctly refused. NVDA at 0.99 is `contested`: a `[!question]` callout dated 2026-04-27 sits unresolved in its note, and §2.2 bars a contested name from entering or being upgraded, which is the rule deferring to the author's own open question rather than overriding it. 6981.T at 0.61 is the fifth-best SMH name against a cohort cap of four, and the file now states that as its blocking reason.

Tier follows conviction rather than score, as §2.2 requires: NOW enters High on high conviction despite ranking second, and NBIS enters Medium on medium conviction despite the highest score in the book.
