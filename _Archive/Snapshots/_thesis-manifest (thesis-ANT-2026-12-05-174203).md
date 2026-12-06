---
type: thesis-manifest
batch: thesis-ANT-2026-12-05-174203
status: completed
completed_date: 2026-12-05
ticker: ANT
proposed_name: Anthropic
proposed_path: Theses/ANT - Anthropic.md
sector: Frontier AI Model Labs
date: 2026-12-05
---

# Thesis Transaction Manifest (in-progress)

Manifest written at Step 3.5 before any file modifications. Intended operations:

## Thesis file creation
- Target path: `Theses/ANT - Anthropic.md`
- Status: created (2026-12-05; status: draft, conviction: medium, quartr_id 25192)

## Sector note update
- Sector resolution: `none` before creation (no Sectors/*.md matched "Frontier AI Model Labs"); `exact` after option (a) scaffold (literal filename + frontmatter)
- Sector note path: `Sectors/Frontier AI Model Labs.md`
- Edit applied: `new_sector_note_created` (scaffold: 10 template headings with `_pending_`, ANT as first Active Thesis entry, Log entry dated 2026-12-05)
- User decision (pre-write, AskUserQuestion): option (a) — create `Sectors/Frontier AI Model Labs.md` scaffold.

## `_hot.md` updates
- Active Research Thread entry: replaced (different-ticker); outgoing 2026-12-03 numbers thread compressed to *Previous*; two oldest *Previous* lines dropped (cap 5)
- Recent Conviction Changes entry: added (ANT initial medium, draft, sizing flag); 2026-11-02/11-02 eve/11-03 entries roster-compressed (>30d)
- Open Questions entries: 3 added (one merged with surface 2026-11-19 Q3); 2026-11-18/19/20 cohorts pointer-compressed (>14d)
- Word count after edits: 9,844 (over the 8,000 soft cap, under the 10,000 hard cap; step 6 not triggered)

## Orphan research integration
- Orphan research notes touched: none (no Research note carries `ticker: ANT` or an `ANT` tag; Anthropic research is ticker-tagged to counterparties)
- Wikilinks added to Related Research: 52 research/website/snapshot/macro/sector links + 13 thesis links (user accepted the curated 13); all wikilinks resolve

## Archive-collision decision (if Step 1.2 found matches)
- Archived theses found: none (Signals A–E empty; no registry)
- User decision: n/a

## Recovery guidance

If this file persists with `status: in-progress`, /thesis crashed mid-run:
- **Skeleton only**: no thesis file yet; no sector or _hot.md edits. Recovery: `rm` manifest; re-run `/thesis ANT`.
- **Thesis file created, sector/hot.md incomplete**: thesis exists but disconnected from sector + _hot.md. Recovery: complete remaining steps manually per manifest body OR `rm` thesis file + manifest, then re-run.
- **All steps landed but flip failed** (Step 7.5): manually edit frontmatter to `status: completed` + `completed_date: YYYY-MM-DD`. Manifest ages out via `/lint #49`.

Flipped to `status: completed` at Step 7.5 after all stages succeed.
/lint #49 surfaces in-progress as Important.
