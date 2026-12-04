---
publish: false
type: sync-manifest
batch: sync-2026-11-20-170240
mode: default
status: completed
completed_date: 2026-11-20
date: 2026-11-20
---

# Sync Batch Manifest (completed)

Scope: default /sync in file-list mode over the 10 Research notes filed by the 2026-11-20 Daily Intel portfolio triage (explicit list; no find -newer). Graph had no adjacency for the new notes, so targets came from the file-direct fallback (ticker:, [[Theses/...]] body links, tag tokens) unioned with each note's producer propagated_to: list.

Manifest written at Step 2.9 before any file modifications. Populated at
phase boundaries (end of Step 3, 4, 5) then flipped to status: completed
at Step 7.5.

If this file persists with status: in-progress, the sync crashed or was
interrupted. Recovery: inspect the sections below, then /rollback to
restore any Tier A snapshots listed.

## Theses with snapshots taken (Tier A)
- [[Theses/000660 - SK Hynix]] → [[_Archive/Snapshots/000660 - SK Hynix (pre-sync 2026-11-20-170240)]] (Bear Case bullet + Risks bullet + Related Research + Log)
- [[Theses/MU - Micron Technology]] → [[_Archive/Snapshots/MU - Micron Technology (pre-sync 2026-11-20-170240)]] (Outstanding Question + Related Research + Log)
- [[Theses/SNDK - SanDisk]] → [[_Archive/Snapshots/SNDK - SanDisk (pre-sync 2026-11-20-170240)]] (Bull Case bullet + Outstanding Question + Related Research + Log, incl. cross-thesis signal)

## Theses with Log-only appends (Tier B)
- [[Theses/NVDA - Nvidia]] — Log + Related Research (Risks bullet) — other
- [[Theses/NBIS - Nebius Group]] — Log + Related Research (Risks bullet) — other
- [[Theses/SPCX - SpaceX]] — Log + Related Research (Catalysts + Risks bullets) — other
- [[Theses/TSM - Taiwan Semiconductor]] — Log + Related Research (Risks bullet) — other
- [[Theses/AMAT - Applied Materials]] — Log + Related Research (Risks bullet) — other
- [[Theses/LRCX - Lam Research]] — Log + Related Research (Risks bullet + cross-thesis signal Log) — cross-thesis propagation
- [[Theses/KLA - KLA Corporation]] — Log + Related Research (Risks bullet) — other
- [[Theses/CRWV - CoreWeave]] — Log + Related Research (Log only) — other
- [[Theses/2454 - MediaTek]] — Log + Related Research (Log only) — other
- [[Theses/285A - Kioxia]] — Log + Related Research (cross-thesis signal Log) — cross-thesis propagation
- [[Theses/6857 - Advantest]] — Log + Related Research (Log only) — other
- [[Theses/AEHR - Aehr Test Systems]] — Log + Related Research (Log only) — augmented target
- [[Theses/INTC - Intel]] — Log + Related Research (Log only) — augmented target
- [[Theses/BE - Bloom Energy]] — Log + Related Research (Log only) — augmented target
- [[Theses/VRT - Vertiv Holdings]] — Log + Related Research (Log only) — augmented target

## Sector notes touched
- [[Sectors/NAND Memory & Storage]] → [[_Archive/Snapshots/NAND Memory & Storage (pre-sync 2026-11-20-170240)]] (Tier A — Investor Heuristic #8, Related Research, Log)
- [[Sectors/Semiconductor Capital Equipment]] (Tier B — Related Research, Log)
- [[Sectors/DRAM & HBM Memory]] (Tier B — Related Research, Log)
- [[Sectors/Neoclouds & GPU-as-a-Service]] (Tier B — Related Research, Log)
- [[Sectors/Compute & AI Compute Accelerators]] (Tier B — Related Research, Log)
- [[Sectors/Data Center Power & Cooling]] (Tier B — Related Research, Log)

## Macro notes touched
- None. No note carries a [[Macro & Technology/...]] wikilink, a macro tag or source_type: scenario, so Step 1.2.5 resolved an empty macro target set for all 10 notes.

## Source research notes processed
- [[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]]
- [[Research/2026-11-20 - 000660 MU NVDA DRAM - TrendForce HBM4 Prices to Jump Up to 2.7-Fold in 2027 HBM4E Above 5 Dollars per Gb - news]]
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]
- [[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]]
- [[Research/2026-11-20 - NVDA - Former Nvidia CEO Jensen Huang Says He Is Open to Returning - news]]
- [[Research/2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news]]
- [[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]]
- [[Research/2026-11-20 - SPCX - SpaceX December Lock-Up Frees Another 17pct of Its Shares - news]]
- [[Research/2026-11-20 - SPCX NVDA NBIS 000660 - Musk Says Anthropic Wants an Additional 10 GW of Compute From SpaceX, Power Is the Limiting Factor - news]]
- [[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]]
- propagated_to: updated on 3 notes (China HBM equipment: field added; Morgan Stanley WFE and Musk/Anthropic: augmented tickers unioned). Augmented candidates skipped where the note itself says 'no transmission claimed' or 'context only' (Jensen note → 000660/NBIS/TSM/ARM; TrendForce → semicap; Micron → semicap; GPU rentals → 000660 kept as RR/Log, SPCX skipped; Sandisk → NBIS). 285A is in the Micron note's propagated_to but the note says Kioxia is not mentioned, so no entry was written.
