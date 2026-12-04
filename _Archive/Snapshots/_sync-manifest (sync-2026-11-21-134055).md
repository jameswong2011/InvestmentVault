---
publish: false
type: sync-manifest
batch: sync-2026-11-21-134055
mode: default
status: completed
date: 2026-11-21
completed_date: 2026-11-21
---

# Sync Batch Manifest (completed)

Scope: default /sync over everything newer than .last_sync (2026-11-20 17:09 AEDT): the 3 Research notes filed 2026-11-21 from the research-email ingest plus the 2026-11-20 Insight Surface Scan (propagated_to: [] → Case 2c terminal skip). Graph had no adjacency for the new notes, so targets came from the file-direct fallback (ticker:, [[Theses/...]] body links, tag tokens) unioned with the Semi Doped note's ingest-written propagated_to: list (no thesis Log referenced any of the 3 notes, so it was treated as a target hint, matching the 2026-11-20 runs).

Manifest written at Step 2.9 before any file modifications. Populated at
phase boundaries (end of Step 3, 4, 5) then flipped to status: completed
at Step 7.5.

If this file persists with status: in-progress, the sync crashed or was
interrupted. Recovery: inspect the sections below, then /rollback to
restore any Tier A snapshots listed.

## Theses with snapshots taken (Tier A)
- None. All thesis edits were additive (new Risks / Catalysts bullets, Related Research, Log); no existing analytical text was rewritten, so no Tier A snapshot was required.

## Theses with Log-only appends (Tier B)
- [[Theses/285A - Kioxia]] — Risks + Catalysts bullets + Related Research + Log — other
- [[Theses/000660 - SK Hynix]] — Risks + Catalysts bullets + Related Research + 2 Log — other
- [[Theses/SNDK - SanDisk]] — Risks bullet + Related Research + Log — other
- [[Theses/SPCX - SpaceX]] — Risks bullet + Related Research + Log (on/off-balance-sheet contradiction surfaced) — other
- [[Theses/NVDA - Nvidia]] — Risks + Catalysts bullets + Related Research + 3 Log — other
- [[Theses/AMD - Advanced Micro Devices]] — Risks bullet + Related Research + 2 Log — other
- [[Theses/TSM - Taiwan Semiconductor]] — Risks bullet + Related Research + 2 Log — other
- [[Theses/INTC - Intel]] — Risks bullet + Related Research + Log — other
- [[Theses/MU - Micron Technology]] — Catalysts bullet + Related Research + Log — other
- [[Theses/BESI - BE Semiconductor Industries]] — Catalysts bullet + Related Research + Log — other
- [[Theses/AMAT - Applied Materials]] — Risks bullet + Related Research + 2 Log — other
- [[Theses/LRCX - Lam Research]] — Related Research + Log — other
- [[Theses/KLA - KLA Corporation]] — Related Research + Log — other
- [[Theses/COHR - Coherent]] — Risks + Catalysts bullets + Related Research + 2 Log — other
- [[Theses/NBIS - Nebius Group]] — Risks bullet + Related Research + 2 Log — other
- [[Theses/CRWV - CoreWeave]] — Related Research + Log — augmented target
- [[Theses/6857 - Advantest]] — Related Research + Log — other
- [[Theses/AEHR - Aehr Test Systems]] — Related Research + Log — augmented target
- [[Theses/MRVL - Marvell Technology]] — Risks + Catalysts bullets + Related Research + Log — other
- [[Theses/LITE - Lumentum]] — Related Research + Log — other
- [[Theses/AVGO - Broadcom]] — Related Research + Log — other
- [[Theses/ORCL - Oracle Corporation]] — Related Research + Log — other

## Sector notes touched
- [[Sectors/NAND Memory & Storage]] (Tier B — Related Research, Log)
- [[Sectors/DRAM & HBM Memory]] (Tier B — Related Research, Log)
- [[Sectors/Compute & AI Compute Accelerators]] (Tier B — Related Research, Log)
- [[Sectors/Neoclouds & GPU-as-a-Service]] (Tier B — Related Research, Log)
- [[Sectors/Semiconductor Foundries]] (Tier B — Related Research, Log)
- [[Sectors/Semiconductor Capital Equipment]] (Tier B — Related Research, Log)
- [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] (Tier B — Related Research, Log)
- [[Sectors/Optical Networking & Photonics]] (Tier B — Related Research, Log)
- [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] (Tier B — Related Research, Log)
- [[Sectors/Semiconductor Test Equipment]] (Tier B — Related Research, Log)
- [[Sectors/Custom Silicon & Networking Semiconductors]] (Tier B — Related Research, Log)

## Macro notes touched
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]] (Tier B — Catalysts & observables bullet, Related Research, Log). Eligible via Step 5.-1 condition (i): research-driven changed theses NBIS/CRWV/NVDA wikilink it; no note carried a Macro wikilink.

## Source research notes processed
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]
- [[Research/2026-11-20 - Insight Surface Scan]] — Case 2c terminal skip (propagated_to: []).
- propagated_to: Semi Doped note unioned with augmented CRWV; SEMIVISION and PhotonCap notes given propagated_to for the first time (all Log appends landed).

