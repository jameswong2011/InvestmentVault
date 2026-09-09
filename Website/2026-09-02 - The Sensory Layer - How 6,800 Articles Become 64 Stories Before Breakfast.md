---
publish: false
date: 2026-09-02
tags:
  - essay
  - research-process
  - automation
  - laniakea-partners
  - n8n
  - consulting
status: draft
audience: general-investor
source_note:
  - "[[Build documents/n8n Automations]]"
  - "[[Website/2026-08-24 - Inside the Vault - What the System Does All Day]]"
source: internal synthesis
---

# The Sensory Layer: How 6,800 Articles Become 64 Stories Before Breakfast

At 07:20 every morning a Mac in Sydney starts reading, and by the time we sit down it has pulled some 14,500 news items from five different corners of the internet, discarded the 7,655 that were older than three days, recognised the 2,429 it had already handled on an earlier morning, scored the 4,375 that remained, folded the 412 relevant headlines into 259 distinct stories, read the full text of each one, and written a brief of 64 stories in which the consequence for our own positions has already been argued and the datapoint that would refute each claim already named; an hour later the same machine reads 935 posts on X and tells us the places where the crowd is arguing something our theses do not carry. The arrangement exists so that sensing becomes constant and cheap while judgement stays scheduled and human. This essay is about how the two workflows work underneath, what the language models inside them are actually asked to do at each stage, and why the whole apparatus costs less per month than a Bloomberg terminal costs per day.

## The problem it solves

A research process built around written theses is pull-based by nature: we read when we sit down to read, and between sessions nothing watches the observables each thesis says would confirm or falsify it. The fire hose does not pause for this: a coverage list of 107 theses across semiconductors, AI infrastructure and the software and industrial names adjacent to them generates several thousand articles on a normal weekday, of which perhaps a hundred contain a genuinely new fact and perhaps ten matter to a position we hold, and those ten will be reported by six outlets each under six different headlines, three of which are the story we read on Tuesday wearing a fresh URL. The conventional answers are an analyst who reads everything (expensive, and the reading crowds out the thinking), a terminal alert list (keyword-matched, with no notion of new versus rehashed), or nothing, which is what most small teams actually run.

X has the same shape with a worse signal-to-noise ratio. It is where pre-consensus argument surfaces first, weeks before the sell side writes it up and days before the press does, and it is also unreadable at scale; the crowd's sentiment on Nvidia is worth nothing to us because we already know it, whereas the one specific argument in 900 posts that contradicts a premise our own thesis rests on is worth a great deal, and no keyword filter can find it, because 'contradicts our thesis' is a relationship between the post and a document the filter has never read.

So the design brief was narrow: a layer that watches everything we care about every day at negligible cost, that knows what we already know so it does not tell us twice, and that has read our own theses well enough to know what would count as news to us. We call it the 'sensory layer', and it is two scheduled workflows in an open-source automation engine.

## The stack

| Layer | Component | Role here |
|---|---|---|
| Orchestration | n8n, open source, self-hosted, running under a process manager on an always-on Mac | Schedules the two workflows, executes their several dozen steps in order, loops and paces the rate-limited calls, routes any hard failure to a watchdog that messages the phone |
| Configuration and output | An Obsidian vault of plain markdown, versioned in git | One registry file holds every query, feed, threshold, model name and prompt; every output is a new dated markdown file in a `Daily Intel/` folder, never an edit to an existing one |
| News acquisition | 89 hand-picked outlet RSS feeds, Google News search-as-RSS, GDELT, Brave News API, and financial news APIs | Five channels, each with a blind spot the other four cover |
| X acquisition | X API | Cashtag and phrase search with server-side engagement floors |
| Article extraction | defuddle, a local command-line tool | Turns a URL into clean markdown body text with the navigation, adverts and cookie banners stripped |
| Language models | OpenRouter, one key, model chosen per stage from a cell in the registry | GLM-5.3-flash on the two scoring seats, routed only to zero-data-retention hosts; Grok 4.6 on the two 'judgement seats' where the output is what we read |
| Embeddings | Voyage `voyage-4-lite` | Converts each headline into a vector so that same-story duplicates can be found by geometry rather than by another model call |
| Delivery | A Telegram bot, email, and direct write to the vault | Top stories and divergence flags pushed to the phone; the full brief and dashboard wait in the vault |

The decision that makes the rest maintainable is that nothing the machines pull is defined inside the machines. Every search query, feed URL, threshold, model name and prompt lives in one markdown file in the vault, re-read on every run, so that 'start tracking Alchip' is a table row typed in the notes application, 'stop tracking it after December' is a date in that row's expiry column, and moving the summariser off Grok onto another model is a one-cell edit that takes effect the next morning; the same file is also the answer to 'what are we watching', a question that otherwise has no single answer.

## Workflow 3: the News Sweep

### One markdown file decides what gets read

The run begins by reading the list of thesis files (107 of them, named `TICKER - Company Name`, so a new thesis is watched from the next morning with no configuration at all), the book's calendar of dated catalysts, the most recent X dashboard from the harvester described below, and the registry, which for the news sweep has two tables: 89 outlet feeds chosen by hand, our own reading list, with the paywalled ones marked so the pipeline knows only the headline will be legible; and 96 standing research questions written as search queries, each tied to the thesis it serves and each carrying an expiry date, so that a windowed question retires itself on the date we set, the `thesis` column forces every watch to justify itself against a live position, and when a thesis closes its orphaned queries surface at the monthly review rather than running quietly forever.

| id | query | thesis | expires | status |
|---|---|---|---|---|
| mrvl-fabric | `"UALink" OR "NVLink Fusion" OR "ESUN"` | Marvell | 2026-10-31 | active |
| rubin-ramp | `Nvidia AND ("Vera Rubin" OR Rubin OR Feynman)` | Nvidia | 2027-06-30 | active |
| openai-xpu | `OpenAI AND (XPU OR Broadcom OR "custom chip")` | Broadcom | 2027-03-31 | active |
| amd-parity | `AMD AND (MI455X OR Helios OR MLPerf OR ROCm)` | AMD | 2027-03-31 | active |

### Fourteen thousand items through five doors

Each channel exists because of what the others cannot see. Google News's search-as-RSS is the breadth backstop, 4,518 of this morning's items, but it returns headlines only; GDELT is a free academic project that indexes the world's news in dozens of languages, and it is the only channel that reliably sees a Korean or Japanese trade-press report on SK Hynix or Advantest the day it appears; Brave's news API is paid and returns fresh results with real article URLs and a snippet; the financial data platform's ticker-news endpoint covers the US-listed names directly; and the outlet feeds are the sources we would open by hand given the time, with the brief's warning line naming any that fails to return, so a dead feed is visible in the brief rather than silently absent from it.

Before any model sees anything the stream is normalised: URLs are canonicalised so that one article shared through three campaigns is one article, anything older than three days is dropped (7,655 this morning), near-duplicate headlines within the run are collapsed, paywalled domains are stamped, and a rolling memory of every URL processed in the past three days removes the 2,429 the machine had already handled on a prior morning.

### Two cheap readers and a geometry lesson

The first language model in the pipeline never reads an article. It reads headlines, 120 at a time, and scores each from 0 to 10 for new information value to this specific coverage, with our ticker list and all 96 standing questions in the prompt so that 'relevant' means relevant to us: 9–10 for a directly material new fact (guidance, capacity, pricing, a regulatory action, a primary technical disclosure), 7–8 for a clearly relevant development, 4–6 for adjacent context, 0–3 for listicles, price-target roundups, 'stocks to buy' pieces, rehash and sponsored content. It is told to judge information content rather than sentiment, to hold paywalled headlines to a stricter bar because nothing behind them can be verified, and, in the same call, to translate any non-English headline into English so that every later stage sees one language. The model is GLM-5.3-flash, chosen because the task is classification rather than reasoning and a 120-item batch costs a tenth of a cent; anything scoring 7 or above (9 if paywalled) is admitted, which this morning meant 412 of 4,375.

An admitted headline is not yet a story, because one event arrives from six outlets under six headlines and, two days later, from three more. Each headline plus its snippet is sent to an embedding model, which returns a vector of numbers positioned so that texts with similar meaning land close together regardless of wording; the pipeline then computes the similarity between every pair of admitted items, and any pair above a set threshold is the same story, joined into one cluster represented by its best-sourced member, with every other member's link retained so the brief can cite all of them. The same call includes the last seven days of stories already briefed, and any new item that sits within a tighter threshold of one of those is follow-up coverage rather than news, diverted to a ♻ section at the foot of the brief as a bare link. The step is deterministic, runs in under a second, and costs nothing at our volume.

Only the 259 representatives proceed to the expensive part, and that ordering is the pipeline's cost structure in one sentence: deduplicate before fetching bodies, so that one article is read per story rather than six. For each representative the machine fetches the full article as clean markdown (a paywall yields nothing, and the item continues as headline-only), and the second cheap reader, the same GLM model, re-scores each story with up to 6,000 characters of body text in hand and the headline score visible, under an instruction to confirm the article delivers substance (new numbers, primary quotes, disclosed specifics), to downgrade rehash and opinion, and to upgrade where the body reveals what the headline undersold. A dull headline over a material disclosure rises, a punchy headline over thin content is cut, and the re-score becomes the final rank.

That final rank then meets a 'presentation gate': stories at 8 or above go on to full analysis, stories at 7 are listed as bare links in a 'Below the bar' section capped at fifty, and anything lower is cut from the brief but kept in the machine-readable log; this morning's 64 briefed from 259 stories is 25%.

### The judgement seat, and what lands on the desk

The third model is the one whose output we actually read, and it is the only stage in the sweep that pays for a frontier-class model, Grok 4.6, because the summary is the product. It receives eight stories per call, each with its merged excerpts, the list of sources that reported it, and a signals field carrying our own live context for the tickers involved: catalyst proximity from the book's calendar and the crowd read from the X harvester (bullish, bearish, mixed, quiet). The instruction is to write two to five sentences of decision-useful analysis that lead with the concrete new facts and the comparison that gives each number meaning (versus prior guidance, versus consensus, versus rivals), name the actors and the mechanism of what changed, state the timelines, and then say what it means for the coverage: which ticker or standing question it touches, the transmission path (pricing power, capacity, share shift, cost curve, regulation, demand signal), and what would confirm or refute that read. Every claim must be grounded in the provided text, inference must be labelled as inference, and a thin or junk body earns one sentence restating the headline rather than an invented paragraph.

This morning's top story shows the shape, verbatim:

> Ming-Chi Kuo's checks say Nvidia has restarted Rubin CPX for 1Q27 production, replacing the original 128 GB GDDR7 with 168 GB HBM4 (vs 288 GB on full Rubin), at roughly full-Rubin compute and a 2,300 W envelope, in a standalone MGX ETL rack (64–256 GPUs) still paired 1:1 with Vera Rubin NVL72 over Ethernet RDMA for prefill then decode. This is not an Nvidia announcement and the part was already shelved once. If 1Q27 and the 1:1 ratio hold, it is a rubin-ramp/hbm4 inflection for NVDA and 000660: CPX now consumes HBM4 wafers the cheap GDDR7 thesis was meant to spare, tightening 2027 HBM allocation vs consumer DRAM. Confirm on an official HBM4 BOM or SK hynix/Samsung allocation comments; refute if CPX slips or reverts to GDDR.

The facts, the caveat on provenance, the connection to two of our positions by name, the mechanism and the falsifier, in 127 words, from a call that cost a fraction of a cent.

Assembly writes three artefacts, of which the brief is the one we read: a markdown file grouped under the registry's own headings (so the taxonomy of the brief is the taxonomy we typed into the configuration), each story carrying its score, a wikilink to the thesis it touches, a 📅 marker if a catalyst falls within ten days, an 𝕏 marker with the crowd read, the summary, and a link to every source article; the header states the day's funnel and the count per channel, so a zero in any channel or a spike in source failures is the first line we read. The second artefact is a dated JSON log of the run, the 'story memory' that the next morning's follow-up detection reads and that a retrospective can overlay against price action. The third is Telegram: the top ten stories, one message each with the full summary and a link, under a two-per-subject cap so that a heavy Nvidia morning cannot occupy all ten slots.

## Workflow 5: the X Harvester

### A ledger rather than a feed

A news article's value is in its content, whereas a post's value is mostly in who is reading it and how hard, which makes the interesting quantity engagement measured over time rather than text measured once. The harvester therefore keeps a ledger: a state file of every post it has decided to track, each with a time series of likes, retweets and views observed on successive mornings, and every run does two things in parallel, re-measuring everything already in the ledger and discovering new candidates.

Discovery has two channels, the first of which derives itself: every thesis file's ticker becomes a cashtag query, so a new thesis is watched from the next morning with no configuration; the second is a table of 23 curated terms in the registry for what cashtags cannot express, meaning foreign listings (`"HBM4" OR "SK Hynix"` themed to our SK Hynix thesis, `"co-packaged optics"` to Lumentum) and thematic phrases (`"hyperscaler capex"`). Each query carries a server-side floor on likes, 100 for the fourteen most-discussed names and 30 for everything else, which is cost control rather than quality control, holding the pull at roughly 900 posts a morning.

### Density beats volume

A discovered post enters the ledger only through gates that are all rows in the registry's tuning table: at least 3,000 views and an author with at least 200 followers, and then any one of three lanes, a like-to-view ratio of 1.5% or better, a retweet-to-view ratio of 0.5% or better, or 300 likes outright. The ratio lanes are where the design earns its keep, because a post read 40,000 times and liked 300 times is being consumed by a wide, casual audience, whereas a post read 4,000 times and liked 300 times is being read closely by a small audience that found it worth marking, and that density is what a pre-consensus argument looks like on its first day, before the reach arrives. Posts whose density clears 3% or 0.7% are flagged as a 'gem' at entry and pushed to Telegram at once.

Once in the ledger a post is re-measured every morning, and the change in likes against the previous observation decides whether it is 'trending' (150 new likes since yesterday, or 60% growth); two consecutive flat readings or four weeks of age retire it to a 90-day archive, and the working set stays at a couple of hundred live posts (227 this morning, 897 archived). Each post is themed to a thesis where it can be, by cashtag or by the curated term it matched (so a Korean-language HBM post lands under our SK Hynix thesis rather than in a general pool), and a post with no thesis attached is tracked and read but never permitted to alert, since it has nothing to diverge from.

### The prompt carries our own thesis

All of the above is arithmetic; the single language-model call, Grok 4.6 once a morning, is where the harvester earns its place, and the decision that makes it useful is what goes into the prompt. For every theme with tracked posts the model receives four blocks: our thesis, meaning six sections extracted from the thesis file that morning (Summary, Key Non-consensus Insights, Bull Case, Bear Case, Risks, Outstanding Questions); its own prior reads on that theme over the past 90 days, dated; the highest-engagement posts from the archive as historical anchors; and the top fifteen live posts with their engagement figures. It returns, under a schema the API enforces field by field, an engagement-weighted summary of the crowd narrative, a sentiment score from −2 to +2, a 'shift' sentence on how the argument has moved against its own prior reads, two to six distinct crowd perspectives each citing the posts it draws from, and the divergence field, which is the reason the harvester exists.

Divergence is defined for the model as a single synthesis across all the posts on a theme of a specific, substantive crowd argument that contradicts, challenges or is unaddressed by our thesis, with the explicit rule that if the crowd is merely echoing a risk or bear point the thesis already carries, the answer is null. That rule is why the Bear Case and Risks sections travel in the prompt; without them the model would flag every bearish post as a challenge, and with them it can only flag what we have not already written down. This morning it returned seven, of which four:

| Theme | What the crowd is arguing | Why it cleared the bar |
|---|---|---|
| SK Hynix (000660) | SK Hynix is considering Intel Foundry for HBM4E base dies, an explicit attempt to uncouple HBM supply from TSMC wafer allocation | Our margin-compression path runs through Samsung qualification and dual-sourcing at parity; a second base-die foundry is a different mechanism that the note does not carry |
| TSMC (TSM) | TSMC's own advanced-packaging VP places the binding constraint on co-packaged optics in merchant lasers, fibre, connectors and test rather than in TSMC-owned CoWoS capacity | The thesis treats packaging as a separable TSMC revenue annuity; if the gate sits outside TSMC's own capacity, the incremental photonics dollars and ship-rate gates accrue elsewhere |
| Nvidia (NVDA) | The $3.5B MediaTek stake is read as Nvidia playing kingmaker inside the custom-ASIC cohort to fend off Broadcom and lock inference standards | The thesis frames ASICs as a workload-specific threat to the CUDA moat; the crowd frames them as a co-opted ecosystem, which is a different competitive model |
| Nebius (NBIS) | Incremental value sits in the Yandex-heritage software (ClickHouse at 200%+ net retention, a path to $1B ARR) | Our case rests on whether ~170MW becomes 800MW–1GW of energised power by year-end; the crowd is weighting a line the case does not |

A divergence is pushed to Telegram as its own ⚠ message ahead of any gem or trending post, and it is a prompt to investigate rather than a finding: the analyst opens the thesis, reads the cited posts, and either writes the argument into the Bear Case (after which the model stops flagging it, because it has become something the thesis carries) or dismisses it. One such flag on Uber turned into a full thesis reassessment within the week; most are dismissed in two minutes, which is the correct ratio for an alarm.

The dashboard the run writes, one dated file per morning, carries the full picture: a table of every theme with post count, summed likes, sentiment, score and an eight-day sparkline of the score history (`▂▂▂▆▆▆▆▆` is a name whose crowd turned constructive five days ago and stayed there), the divergence section, the crowd perspectives with each argument linked to the posts it cites, and the posts flagged this pull. The News Sweep, which runs first, reads the newest of these files to stamp its own stories with the previous day's crowd read.

## What it costs and what it returns

| | News Sweep | X Harvester |
|---|---|---|
| Schedule | daily 07:20, 25–45 minutes | daily 08:30, 1–4 minutes |
| Input per run | ~14,500 items across five channels | ~900 posts plus re-measurement of ~230 tracked |
| Running cost | ~$15–25 a month, of which Brave search is $8–15 and the three model stages together under $7 | ~$7–15 a month |
| Output | one brief (~64 stories in full, ~50 links, follow-ups), one JSON log, ten Telegram messages | one dashboard, one state file, up to eight Telegram messages |
| Maintenance | ~20 minutes a month: prune the dead feeds the brief has named, retire expired rows | calibrate thresholds once, then leave alone |

The software is free and the hardware is whatever always-on machine is to hand. The return is measured in what the morning now consists of: ten Telegram messages on the phone before the desk, then the brief, in which the sixty-odd stories that cleared the bar arrive with the mechanism and the falsifier already argued and every source linked, the fifty just below it as headlines to skim, the follow-ups already labelled as follow-ups so the story from two days ago is not read a third time, and the seven divergences from the X layer as the only part of crowd sentiment that requires a decision, the whole read taking fifteen to forty-five minutes. Coverage is complete in a way no human reading schedule achieves, every one of 107 theses, every one of 96 standing questions, 89 outlets, every day; and the by-product compounds, since the dated logs of scored, summarised newsflow are already deep enough for a Friday retrospective to overlay against price action and ask which of the week's stories the market has and has not priced.

## What a deployment looks like

Everything above is portable, because the knowledge lives in a git repository of markdown and the automation lives in one folder on one machine. A deployment for another team replaces our 107 theses with theirs, our 96 questions and 89 feeds with theirs, and leaves the machinery alone. The system's usefulness scales with how much of the team's own view it can read: at minimum it wants a ticker list and a set of standing questions written as search queries, and at best it wants a structured research book in which each position states its bull case, bear case and risks, because that is the document the divergence flag is measured against and the context that lets the summariser say what a story means for the coverage rather than what it says. The first brief arrives the morning after the registry is filled in, the X layer calibrates for two weeks on the team's own engagement distribution before its thresholds are set, and from then on the analyst's contact with the automation software is nil, since every change is a row in a file they already edit. What stays with the team is everything that matters: the choice of sources, the choice of questions, and every judgement about what the brief means.
