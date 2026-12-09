---
publish: false
date: 2026-12-06
tags: [meta, infrastructure, automation]
status: draft
---

# Desk on the website

## Current operation (9 December 2026)

[Laniakea Research Desk](https://laniakea.partners/desk) retains the site's admin-approval flow. The owner approved the [direct GitHub Pages URL](https://jameswong2011.github.io/InvestmentVault/) remaining public. There is no authentication at that second URL.

The Mac builds a read-only snapshot at **22:30 Sydney** via the user LaunchAgent `com.investmentvault.desk-website`. The hourly check and login run catch up a missed slot; a running desk cycle defers the scheduled release. Publication is independent of whether that day's trading pass succeeds. Today defaults to the last completed report, and the footer distinguishes the website build time from the report date.

The snapshot includes the reports, history, both chart scales, timelines, connections, tracker, search, read-only research workspace, and linked note and research library. Usage, Ask, Dials, local health diagnostics, n8n, write controls, restricted exhibits and source transcripts are not shipped. Explicit `publish: false` or private notes are omitted from pages, search and the published link graph. Research notes without a publication flag contribute their analytical sections, not their source-excerpt archives. The private vault is not modified to make it publishable.

The publisher builds in a temporary directory, audits internal links, allowed files, source restrictions and credentials, then replaces only the dedicated `desk-data` branch using a lease. A failed build does not push. A successful push is checked against the release ID actually served by Pages. The locally recorded result is in `.data/desk/last-publish` and `.data/desk/web-release-state.json`; the public `release.json` gives the build time, report date, included counts and artifact hashes.

To pause, set `site_publish` to `0` in the website dials. To preview without a push, set `DESK_SITE_OUT` to an empty scratch directory and run the desk virtualenv's `publish_site.py --no-push`. To refresh immediately, run `publish_site.py` from the live desk without test or path overrides. The 16:00 cycle no longer pushes the website.

## Original setup record (6 December; superseded by the operation above)

The desk pane runs at `127.0.0.1:8787` on the iMac and no website can reach it. After each daily pass the desk saves the pane's own pages as plain files (Today, History, Timeline, Connections and every name page, without Dials, Ask or the health section) and pushes them to a branch of the vault's GitHub repository that holds nothing else. GitHub Pages serves that branch as a small website, and the Laniakea site (Lovable, Supabase login) shows it inside one page of its login section. Lovable builds nothing: the portal looks the same there as it does on the iMac.

## What to know first

- **The copy is public.** `jameswong2011/InvestmentVault` is a public repository and GitHub Pages sites are public, so anyone with the address can read the copy, whatever login the website puts in front of its Desk page. That was chosen on 2026-12-06. Holdings and weights are included.
- **The branch is the desk's own.** `desk-data` is replaced by a single commit on every publish, so it has no history and does not grow. The vault's `main` branch, its index and its working tree are never touched.
- **It is at most a day old.** The publish step runs at the end of the 16:00 pass, and the copy is a snapshot: the date picker, the 7/14/30-day Connections windows and the trades-only switch work, because each is its own saved page; the ticker search, the timeline filters and the per-story Connections list do not exist in the copy.
- **Off switch.** `site_publish` in `_watchers.md` (0 stops it). The pane's health line "Website copy" says when the last copy went out, or why it failed.

## Setup, once

### 1. GitHub sign-in on the iMac (done 2026-12-06)

Command-line git needed its own stored sign-in (GitHub Desktop keeps a separate one). A fine-grained token for `InvestmentVault` with Contents read and write was stored in the macOS keychain by one manual `git push origin +desk-data`. The daily publish has worked unattended since.

### 2. Turn on GitHub Pages

1. Open `https://github.com/jameswong2011/InvestmentVault/settings/pages` while signed in as the repository owner.
2. Under "Build and deployment", set Source to "Deploy from a branch".
3. Set Branch to `desk-data` and the folder to `/ (root)`, then press Save.
4. Wait about a minute and open `https://jameswong2011.github.io/InvestmentVault/`. The Trade report should appear.

GitHub rebuilds the site by itself after every daily push; a new copy shows within a minute or two.

### 3. One page in Lovable

Paste this into the Lovable project:

> Add a page at `/desk`, linked in the navigation as "Desk", that only signed-in users can open, using the site's existing Supabase login (send anyone not signed in to the login page). The page keeps the site's normal header and shows nothing else but an iframe that fills the rest of the window: `src="https://jameswong2011.github.io/InvestmentVault/"`, width 100%, height `calc(100vh - <header height>)`, no border, `title="Desk"`. No padding or max-width container around it. Add `noindex` to this route. Do not rebuild or restyle the content; it is a finished site.

## What is in the copy

| Page on the iMac | File in the copy |
|---|---|
| Today | `index.html` |
| Today for an earlier date | `day-YYYY-MM-DD.html` (the last `site_days` days, 30 by default) |
| History, trades only and with no-trade | `history.html`, `history-all.html` |
| Connections, 14, 7 and 30 days | `links.html`, `links-7.html`, `links-30.html` |
| A theme opened from Connections | `theme-ID.html`, `theme-ID-7.html`, `theme-ID-30.html` (its stories and the relationships it is in) |
| Timeline, the list of companies | `timeline.html` |
| Timeline for a company | `timeline-TICKER.html` (90 days, newest 400 items) |
| A name | `name-TICKER.html` |
| Search | `search.html`, with its index `search.json` (about 5 MB; filtered in the page) |

About 430 files and 29 MB on 2026-12-06. A link to something the copy does not have (a timeline for a topic or an X account, the per-story Connections view) is shown as plain text.

## Tracker keywords

The copy on the website shows the tracker's keywords as pills and cannot change them. They are switched on the iMac only: the pills and the form on the pane's Tracker page, or the table under `## Theme Tracker` in `_watchers.md`.

## Files

`tools/divergence-desk/publish_site.py` asks the running pane for each page with the header `X-Desk-Public: 1`, which switches the pane's templates to the public rendering, rewrites the links between pages to file names, and pushes the result. The pane therefore has to be running (`desk-ui` under pm2) when the publish step runs. `desk-cycle.sh` runs it as the last step of the pass; a failure there is reported on the pane and does not fail the pass. To publish by hand: `cd tools/divergence-desk && .venv/bin/python publish_site.py` (add `--no-push` to build the files in `.data/desk/site` without sending them).
