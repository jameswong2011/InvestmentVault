---
type: sync-manifest
batch: sync-2026-12-08-170231
mode: default
status: completed
date: 2026-12-08
completed_date: 2026-12-08
---

# Sync Batch Manifest (in-progress)

Manifest written at Step 2.9 before any file modifications. Populated at
phase boundaries (end of Step 3, 4, 5) then flipped to status: completed
at Step 7.5.

If this file persists with status: in-progress, the sync crashed or was
interrupted. Recovery: inspect the sections below, then /rollback to
restore any Tier A snapshots listed.

## Theses with snapshots taken (Tier A)
- none (no Tier A edits this run)

## Theses with Log-only appends (Tier B)
- [[Theses/000660 - SK Hynix]] — 5 Log + 5 RR + 2 Tier B Risks appends (reason: research propagation)
- [[Theses/285A - Kioxia]] — 3 Log + 3 RR (reason: research propagation)
- [[Theses/SNDK - SanDisk]] — 2 Log (1 cross-thesis signal) + 2 RR (reason: research propagation)
- [[Theses/MU - Micron Technology]] — 1 Log + 1 RR (reason: research propagation)
- [[Theses/NVDA - Nvidia]] — 3 Log + 3 RR (reason: research propagation)
- [[Theses/TSM - Taiwan Semiconductor]] — 2 Log + 2 RR (reason: research propagation)
- [[Theses/MOD - Modine]] — 1 Log + 1 RR (reason: research propagation)
- [[Theses/CRWV - CoreWeave]] — 5 Log + 5 RR + Tier B Risks append (reason: research propagation)
- [[Theses/NBIS - Nebius Group]] — 5 Log + 5 RR + Tier B Risks append + Tier B Catalysts append (reason: research propagation)
- [[Theses/IREN - IREN Limited]] — 2 Log + 2 RR (reason: research propagation)
- [[Theses/MRVL - Marvell Technology]] — 2 Log + 2 RR + Tier B Risks append (reason: research propagation)
- [[Theses/LITE - Lumentum]] — 1 Log + 1 RR (reason: research propagation)
- [[Theses/AVGO - Broadcom]] — 1 Log (cross-thesis signal) + 1 RR (reason: research propagation)
- [[Theses/COHR - Coherent]] — 1 Log (cross-thesis signal) + 1 RR (reason: research propagation)
- [[Theses/2454 - MediaTek]] — 1 Log + 1 RR (reason: research propagation)
- [[Theses/ORCL - Oracle Corporation]] — 1 Log (cross-thesis signal) + 1 RR (reason: research propagation)
- [[Theses/AMD - Advanced Micro Devices]] — 1 Log + 1 RR (reason: research propagation)
- [[Theses/ANT - Anthropic]] — 1 Log + 1 RR (reason: research propagation)
- [[Theses/META - Meta]] — 1 Log + 1 RR (reason: research propagation)

## Sector notes touched
- [[Sectors/NAND Memory & Storage]] — Tier B: 3 RR + 3 Log
- [[Sectors/DRAM & HBM Memory]] — Tier B: 4 RR + 4 Log
- [[Sectors/Neoclouds & GPU-as-a-Service]] — Tier B: 5 RR + 5 Log + Investor heuristic #26 appended
- [[Sectors/Data Center Power & Cooling]] — Tier B: 2 RR + 2 Log
- [[Sectors/Custom Silicon & Networking Semiconductors]] — Tier B: 2 RR + 2 Log
- [[Sectors/Optical Networking & Photonics]] — Tier B: 1 RR + 1 Log

## Macro notes touched
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]] — Tier B: 4 RR + 4 Log
- [[Macro & Technology/Sustainability of AI Capex]] — Tier B: 2 RR + 2 Log

## Source research notes processed
- [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]]
- [[Research/2026-12-08 - NBIS CRWV NVDA - Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40pct - news]]
- [[Research/2026-12-08 - NBIS META - Nebius Expects 17-20B Customer Prepayments to Fund 2027 Buildout - news]]
- [[Research/2026-12-08 - 285A 000660 - Kioxia Shares Surge on Buyback US Listing Plans - news]]
- [[Research/2026-12-08 - NBIS CRWV - Nebius Auctions GPUs and Asks for Up to Half the Cash Up Front - news]]
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]]
- [[Research/2026-12-08 - 000660 285A NVDA - SK Hynix Drops NY Fab Plans - news]]
- [[Research/2026-12-08 - CRWV NBIS - CoreWeave Slides After 3B Jane Street Rescue Financing Premium Really Discount - news]]
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]]
- Note: change set supplied explicitly by the caller (9 files); `find -newer .last_sync` not used. Pre-filled propagated_to on 5 notes had no matching thesis Log entries, so they were treated as unverified and propagated; propagated_to then unioned.
