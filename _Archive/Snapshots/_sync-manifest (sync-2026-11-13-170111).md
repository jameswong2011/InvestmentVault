---
publish: false
type: sync-manifest
batch: sync-2026-11-13-170111
mode: default
status: completed
completed_date: 2026-11-13
date: 2026-11-13
---

# Sync Batch Manifest (completed)

Manifest written at Step 2.9 before any file modifications. Populated at
phase boundaries (end of Step 3, 4, 5) then flipped to status: completed
at Step 7.5.

If this file persists with status: in-progress, the sync crashed or was
interrupted. Recovery: inspect the sections below, then /rollback to
restore any Tier A snapshots listed.

Scope: FILE-SPECIFIED (9 research notes named by the caller; no find -newer watermark scan used for target selection).

## Theses with snapshots taken (Tier A)
- [[Theses/AMAT - Applied Materials]] → [[_Archive/Snapshots/AMAT - Applied Materials (pre-sync 2026-11-13-170111)]]
- [[Theses/NBIS - Nebius Group]] → [[_Archive/Snapshots/NBIS - Nebius Group (pre-sync 2026-11-13-170111)]]
- [[Theses/NVDA - Nvidia]] → [[_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-11-13-170111)]]
- [[Theses/000660 - SK Hynix]] → [[_Archive/Snapshots/000660 - SK Hynix (pre-sync 2026-11-13-170111)]]

## Theses with Log-only appends (Tier B)
- [[Theses/LRCX - Lam Research]]
- [[Theses/KLA - KLA Corporation]]
- [[Theses/SNDK - SanDisk]]
- [[Theses/285A - Kioxia]]
- [[Theses/CRWV - CoreWeave]]
- [[Theses/PLTR - Palantir]]
- [[Theses/BE - Bloom Energy]]
- [[Theses/IREN - IREN Limited]]
- [[Theses/AVGO - Broadcom]]
- [[Theses/MRVL - Marvell Technology]]
- [[Theses/6857 - Advantest]]
- [[Theses/BESI - BE Semiconductor Industries]]

## Sector notes touched
- [[Sectors/NAND Memory & Storage]] (snapshot)
- [[Sectors/DRAM & HBM Memory]] (snapshot)
- [[Sectors/Neoclouds & GPU-as-a-Service]] (snapshot)
- [[Sectors/Semiconductor Capital Equipment]] (snapshot; routed via primary thesis sector — note frontmatter `sector: Semiconductors` ambiguous)
- [[Sectors/Compute & AI Compute Accelerators]] (Log/RR only; routed via primary thesis sector — note frontmatter `sector: AI Accelerators` unmatched)

## Macro notes touched
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]] (snapshot; catalyst row + RR + Log)
- [[Macro & Technology/Sustainability of AI Capex]] (RR + Log only)

## Source research notes processed
- [[Research/2026-11-12 - AMAT LRCX KLAC 000660 285A - Applied Materials Q4 FY26 Record 10p41B DRAM 33pct China 25pct Q1 Guide 11p1B - earnings]]
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]
- [[Research/2026-11-12 - NBIS - Nebius Signs 12bn Q3 Deals Prepayments Cover 100pct of Capex Microsoft Vineland Delay - news]]
- [[Research/2026-11-12 - NVDA - Nvidia Confirms Jensen Huang Resigned Colette Kress Interim CEO - news]]
- [[Research/2026-11-12 - NVDA 000660 NBIS - The Nvidia Machine Is Self-Sustaining and Was Already Facing a Tougher Future - news]]
- [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]]
- [[Research/2026-11-12 - NVDA AMAT LRCX KLAC 000660 - House Foreign Affairs Chair Mast Chips Restrictions Defense Bill Likely - news]]
- [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]]
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]]

## Flagged recommendations (NOT applied — conviction/status untouched)
- NBIS: HIGH leg 2 (exit ARR ≥$8B) pressured by '>$7B by February' guidance; recommend re-keying to contracted power delivered / revenue run-rate. HIGH leg 1 untestable (no active MW printed). LOW margin leg not fired (~47%); CLOSE leg further away; LOW dilution leg live into 2027. Body conflicts flagged: capex $20–25B assumption vs ~$27B; dilution table 50→10 prefund vs Q3 >100%; Summary 'Q3 active-power print decides' vs no MW printed; duplicate Oracle–Tencent sub-bullet (pre-existing).
- AMAT: LOW China leg touched, not fired; HIGH EPIC leg not met (Mental Models says 'met' — conflict flagged); HIGH HBM $2B leg untested; Summary/Bear say 'medium' vs frontmatter high (pre-existing conflict).
- 000660: HIGH leg 2 (HBM4E sole-source) touched in LOW direction; LOW leg not touched. Samsung Q3 HBM share vs Bernstein 22 Oct: conflict flagged, not merged. Onyang 46T won kept single-source; 56T unreconciled.
- NVDA: no Conviction Triggers section. Headwind drift flag from sync-2026-11-13-133256 stands (strict last-5 window now 2/5; 6 of 9 entries today headwinds); recommend `/status NVDA reaffirm` (not applied).
- Process deviation: lock timeout_at extended once under ownership check (to 2026-11-13T06:31:11Z) to cover the batch.
