---
publish: false
type: thesis-manifest
batch: thesis-LMND-2026-11-24-142153
status: completed
ticker: LMND
proposed_name: Lemonade
proposed_path: Theses/LMND - Lemonade.md
sector: Insurtech & Digital Insurance
date: 2026-11-24
completed_date: 2026-11-24
---

# Thesis Transaction Manifest (in-progress)

Manifest written at Step 3.5 before any file modifications. Intended operations:

## Thesis file creation
- Target path: `Theses/LMND - Lemonade.md`
- Status: `created` (6,812 words, 15 sections, template-order compliant)

## Sector note update
- Sector resolution: `none` (no Sectors/*.md match via exact, normalized, or substring)
- Sector note path: n/a
- Edit applied: `skipped (user confirmed option (b) — proceed without sector note)`

## `_hot.md` updates
- Active Research Thread entry: `appended` (LMND promoted to current thread; prior sync entry demoted to *Previous*)
- Recent Conviction Changes entry: `appended` (initial conviction medium, status draft, no trigger fired)
- Open Questions entries: `3 added` (pet rate-vs-retention; CAC IRR vs Synthetic Agents financing; agentic-distribution timing)

## Orphan research integration
- Orphan research notes touched: `none` (no Research/ note matches LMND on ticker: or tags:)
- Wikilinks added to Related Research: `0` (graph peers declined by user; no prior LMND research exists)

## Graph-primer decision
- Candidate peers surfaced: Agentic Internet (macro); OPEN, HOOD; UBER, HIMS; NET, CRCL
- User decision: `none` — no cross-thesis or macro wikilinks added to Related Research

## Archive-collision decision
- Archived theses found: none (Signals A/B/C/D/E all clear)
- User decision: n/a

## Recovery guidance

If this file persists with `status: in-progress`, /thesis crashed mid-run:
- **Skeleton only**: no thesis file yet; no sector or _hot.md edits. Recovery: `rm` manifest; re-run `/thesis LMND`.
- **Thesis file created, _hot.md incomplete**: thesis exists but disconnected from _hot.md. Recovery: complete remaining steps manually per manifest body OR `rm` thesis file + manifest, then re-run.
- **All steps landed but flip failed** (Step 7.5): manually edit frontmatter to `status: completed` + `completed_date: YYYY-MM-DD`. Manifest ages out via `/lint #49`.

Flipped to `status: completed` at Step 7.5 after all stages succeed.
/lint #49 surfaces in-progress as Important.
