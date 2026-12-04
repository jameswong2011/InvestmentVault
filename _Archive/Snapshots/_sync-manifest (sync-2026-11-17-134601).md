---
publish: false
type: sync-manifest
batch: sync-2026-11-17-134601
mode: default
status: completed
date: 2026-11-17
completed_date: 2026-11-17
---

# Sync Batch Manifest (completed)

Manifest written at Step 2.9 before any file modifications. Populated at
phase boundaries (end of Step 3, 4, 5) then flipped to status: completed
at Step 7.5.

Scope: default /sync over 21 Research files newer than the 2026-11-15 17:06 watermark. 3 new notes from the 17 Nov Research email ingest propagated in full; the 7 Daily Intel notes of 14–15 Nov and the 16 Nov Irrational Analysis note were idempotent (already in thesis Logs, sync-2026-11-16-133833 / sync-2026-11-16-165935); 2 notes carry propagated_to: [] (terminal skip); the 8 queued 2026-11-15 stress tests were idempotent at thesis level and propagated to their sector notes here.

If this file persists with status: in-progress, the sync crashed or was
interrupted. Recovery: inspect the sections below, then /rollback to
restore any Tier A snapshots listed.

## Theses with snapshots taken (Tier A)
- [[Theses/NVDA - Nvidia]] → [[_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-11-17-134601)]]
- [[Theses/AVGO - Broadcom]] → [[_Archive/Snapshots/AVGO - Broadcom (pre-sync 2026-11-17-134601)]]
- [[Theses/MRVL - Marvell Technology]] → [[_Archive/Snapshots/MRVL - Marvell Technology (pre-sync 2026-11-17-134601)]]
- [[Theses/AMD - Advanced Micro Devices]] → [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-sync 2026-11-17-134601)]]
- [[Theses/2454 - MediaTek]] → [[_Archive/Snapshots/2454 - MediaTek (pre-sync 2026-11-17-134601)]]

## Theses with Log-only appends (Tier B)
- [[Theses/000660 - SK Hynix]] — Risks bullet + Related Research + Log (other)
- [[Theses/TSM - Taiwan Semiconductor]] — Risks bullet + Related Research + Log (other)
- [[Theses/INTC - Intel]] — Risks bullet + Related Research + Log (other)
- [[Theses/NBIS - Nebius Group]] — Risks bullet + Related Research + Log (other)
- [[Theses/CRWV - CoreWeave]] — Risks bullet + Related Research + Log (other)
- [[Theses/STNG - Scorpio Tankers]] — Risks bullet + Related Research + Log (other)
- [[Theses/6857 - Advantest]] — Related Research + Log (other)
- [[Theses/AMAT - Applied Materials]] — Related Research + Log (other)
- [[Theses/LRCX - Lam Research]] — Related Research + Log (other)
- [[Theses/KLA - KLA Corporation]] — Related Research + Log (other)
- [[Theses/ORCL - Oracle Corporation]] — Related Research + Log (other)
- [[Theses/META - Meta]] — Related Research + Log (other)
- [[Theses/LITE - Lumentum]] — Related Research + Log (other)
- [[Theses/COHR - Coherent]] — Related Research + Log (other)
- [[Theses/LNG - Cheniere Energy]] — Related Research + Log (other)
- [[Theses/PLTR - Palantir]] — Related Research + Log (other)
- [[Theses/OPEN - Opendoor]] — Related Research + Log (other)

## Sector notes touched
- [[Sectors/Custom Silicon & Networking Semiconductors]] — Tier B (Investor heuristic appended + Related Research + Log)
- [[Sectors/Compute & AI Compute Accelerators]] — Tier B (Investor heuristic #13 + Related Research incl. NVDA stress test + Log)
- [[Sectors/Neoclouds & GPU-as-a-Service]] — Tier B (Investor heuristic #23 + Related Research incl. NBIS stress test + Log)
- [[Sectors/DRAM & HBM Memory]] — Tier B (Related Research incl. 000660 stress test + Log)
- [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] — Tier B (Related Research + Log)
- [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] — Tier B (Related Research + Log)
- [[Sectors/Semiconductor Foundries]] — Tier B (Related Research + Log)
- [[Sectors/@Product Tankers & Maritime Shipping]] — Tier B (Related Research + Log)
- [[Sectors/NAND Memory & Storage]] — Tier B (285A + SNDK stress tests linked + Log)
- [[Sectors/Semiconductor Test Equipment]] — Tier B (6857 stress test linked + Log)
- [[Sectors/Enterprise Workflow AI & Automation]] — Tier B (PLTR stress test linked + Log)

## Macro notes touched
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]] — Tier B (Catalysts & observables bullet + Related Research + Log)
- [[Macro & Technology/Sustainability of AI Capex]] — Tier B (Related Research + Log)
- [[Macro & Technology/Iran War Trading Playbook]] — Tier B (Related Research + Log)

## Source research notes processed
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]
- [[Research/2026-11-16 - Macro - Shanaka World and Your Wallet 01 Heating Oil Fell 22 Cents Contracts and ARM Resets - deep-dive]]
- [[Research/2026-11-15 - 000660 - Stress Test]]
- [[Research/2026-11-15 - 285A - Stress Test]]
- [[Research/2026-11-15 - 6857 - Stress Test]]
- [[Research/2026-11-15 - NBIS - Stress Test]]
- [[Research/2026-11-15 - NVDA - Stress Test]]
- [[Research/2026-11-15 - PLTR - Stress Test]]
- [[Research/2026-11-15 - SNDK - Stress Test]]
- [[Research/2026-11-15 - Portfolio - Monthly Stress Test]]

Idempotent / skipped: 7 Daily Intel notes (14–15 Nov) + Irrational Analysis (16 Nov) already in thesis Logs, sector/macro already propagated 16 Nov; Insight Surface Scan and Contradiction Audit (16 Nov) carry propagated_to: [] (Case 2c terminal skip).

propagated_to backfilled (Case 2a) on the 3 new notes and the 8 stress-test notes.


## Watermark
.last_sync touched at end of run (default mode). All 21 Research files newer than the 2026-11-15 17:06 watermark were resolved this run (propagated, idempotent or terminal-skip), including the queued 15 Nov stress tests.

## Flags
- NVDA ⚠️ conviction drift 5/5 headwinds (threshold 4/5, post-stress-test suppression yes; no reaffirm anchor). No Conviction Triggers section.
- Touched, not tripped: TSM LOW leg (CoWoS-alternative; Kuo TPU v9+ EMIB-T, unconfirmed); 2454 LOW share leg; MRVL LOW leg 2 counter-evidence; NBIS CLOSE leg 3 context.
- Missing trigger: AMD AECG custom-ASIC claim; NVDA ASIC-share claim.
- Conviction/status untouched on all theses.
