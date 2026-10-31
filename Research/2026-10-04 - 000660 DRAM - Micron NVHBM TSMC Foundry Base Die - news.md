---
date: 2026-10-04
tags: [research, daily-intel-triage, news, 000660, DRAM, MU, NVDA, HBM, NVHBM, HBM4E, TSMC, base-die]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://www.thelec.net/news/articleView.html?idxno=14372'
source_type: news
propagated_to: [000660, MU, NVDA]
---

<!-- vault_filename: 2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news.md -->
# Micron NVHBM / HBM4E — TSMC Foundry Base Die (3nm-class); Customization Lifts ASP/Margin vs In-House HBM4

## Thesis Delta

Consensus already has Micron's **Q4 FY26 scarcity / SCA / HBM-sold print** from [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]] (that note only mentions NV-HBM lightly as "working with NVIDIA on first custom HBM4E") and already has the **NVIDIA NVHBM product architecture** from [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]] (+30% BW / −15% HBM power / controller-in-base-die). What the market still under-specifies is **Micron's manufacturing path for that custom stack**: The Elec (Jeong Il Joo; DigiTimes-originating headline window ~2 Oct 2026) reports DeBoer stating that **both NVHBM and JEDEC HBM4E** use **foundry-process base dies** — **TSMC, believed 3nm-class** — whereas Micron's **HBM4 base die was developed in-house**, and Bhatia saying customization still **improves ASP and margin / ROI** versus a standard premium HBM even when the base die is outsourced. Consensus assumes "Micron + TSMC base die" as a vague peer fact (some prior vault colour even framed Micron HBM4 as already on TSMC); this source implies a sharper **generation split** — **in-house HBM4 → foundry HBM4E/NVHBM** — and a **profitability claim for custom-HBM** that is not in the 1 Oct P&L note. For held **[[Theses/000660 - SK Hynix]]** and the **DRAM sleeve**, the load-bearing edge is **competitive custom-HBM / base-die foundry path** (Micron joining the same advanced-logic base-die contest SKH already runs via TSMC 3nm-custom and Samsung via in-house/foundry logic), not another pass through MU earnings. Soft **[[Theses/NVDA - Nvidia]]** (NVHBM as Fusion memory control). **Do not rehash Q4 P&L / SCA / bit guides.** Distinct from Aug NVLink Fusion / NVHBM vault notes. No conviction or status change.

## Summary

The Elec (Jeong Il Joo) reports that Micron will use an **externally manufactured base die** for **NVHBM**, the custom HBM co-designed with NVIDIA, and still expects the product to generate **higher profitability** despite outsourcing that layer. Originating headline / subscriber-gated DigiTimes piece in the same window: *"Micron eyes NVHBM profits with TSMC custom HBM push"* (`https://www.digitimes.com/news/a20261002PD216/micron-hbm-dram-bandwidth-design.html`) — DigiTimes full article was not available on fetch (subscribe / members-only gate); frontmatter `source:` is therefore **The Elec** free full text, with DigiTimes treated honestly as the **originating headline / teaser**, not as a verified second full article. DigiTimes' public teaser aligns on the same mechanism: externally manufactured base die in NVHBM, customization unlocking added value even when manufacturing is outsourced, and HBM competition expanding "beyond memory stacks into logic circuitry and system integration."

At Micron's **30 Sept** Q4 FY26 earnings event, **Scott J. DeBoer** (President & CTPO) said both the **custom NVHBM** co-designed with NVIDIA and the **JEDEC-standard HBM4E** family are being developed with base dies made on a **foundry process**, differing from Micron's **HBM4** process that used an **in-house** base die. The Elec identifies the foundry as **TSMC** and states the die is **believed to be 3nm-class** — more advanced than the legacy node Micron previously used for its own base dies, with claimed **PPA** (power / performance / area) advantages. The **NVHBM base die based on HBM4E uses the same foundry approach**. Core-die roadmap in the same piece: HBM4 core dies on Micron **1β** (10nm-class 5th-gen) with the internal base die; HBM4E core dies on **1γ** (10nm-class 6th-gen), which The Elec equates to the **1c** generation used by Samsung and SK Hynix.

**Manish Bhatia** (COO; President & COO per the 1 Oct earnings leadership note — title colour only, not P&L) is quoted that HBM is already premium, but **NVHBM's customized features create even greater value**, and successful commercialization would deliver a **strong ROI**. DeBoer added that even with an external-foundry base die, Micron expects to **maintain advantages in power efficiency, optimized speed performance, and operating margin** as in prior HBM generations, and to create greater **system-level** value with customers. The Elec's editorial read: NVIDIA may have **required a TSMC-manufactured base die** to hit the same performance level — treat as reporter inference, not a Micron/NVIDIA primary quote.

Product colour for NVHBM (needed to locate *what* is being customized; already vaulted from NVIDIA's Aug blog, restated here from The Elec so the manufacturing claim has a product anchor): NVHBM uses **NVLink Fusion**; partly follows JEDEC HBM4E but improves via a **customized base die**; moves the **memory controller** from the main compute die into the base die; claims **−15% power**, **up to +30% memory bandwidth**, and a customized I/O **PHY** that cuts package area for the I/O PHY by **as much as 67%** versus prior placement — NVIDIA framing of up to **+30% BW / −15% HBM power vs standard HBM4E**. Optional Aug Tom's Hardware product colour (Kampman, 26 Aug 2026) matches the BW/power band and adds Fusion-partner / Annapurna framing already filed in [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]] / [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]] — used only as corroboration of product claims, **not** as this note's load-bearing source.

Net for the live book: **[[Theses/000660 - SK Hynix]] (High)** gets a **peer competitive-path** print on Insight #2 (architecture vs process) and Insight #1 (share-erosion / dual-source contest). Micron is now explicitly on the **foundry advanced-logic base-die** path for **HBM4E + NVHBM**, with management claiming **customization still expands ASP/margin** even after outsourcing the control layer — i.e., the competitive axis keeps shifting toward who can ship NVIDIA-specified controller-in-stack silicon on leading-edge logic, not only who wins MR-MUF / cube yield. That is adjacent to prior vault colour that SKH already pairs with **TSMC 3nm-custom** for Rubin-era HBM4 base dies and that Samsung contests via in-house logic / possible 2nm HBM5 base-die capacity ([[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]], [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]). It also **clarifies** earlier "Micron HBM4 on TSMC" shorthand: DeBoer's split puts foundry at **HBM4E/NVHBM**, with **HBM4 in-house**. Soft **DRAM sleeve** (Roundhill Memory ETF): shared custom-HBM / base-die logic bottleneck and ASP-premium durability colour. Soft **[[Theses/NVDA - Nvidia]]**: reinforces NVHBM as NVIDIA-defined memory architecture that pulls memory vendors onto a common foundry-logic base-die spec. **MU is not a Live Portfolio holding** ([[Theses/MU - Micron Technology]] draft/low) — industry thermometer / competitor path only. Do not invent SKH NVHBM socket awards, Rubin %, Micron foundry wafer starts, or settled 3nm node SKU from "believed 3nm-class." No conviction or status change.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Primary full text | The Elec — Jeong Il Joo; Micron NVHBM profitability with outsourced base die | [web: thelec.net] |
| Originating headline (subscribe/members gate) | DigiTimes — *"Micron eyes NVHBM profits with TSMC custom HBM push"* (a20261002PD216); full body not fetched (subscribe/members gate) | [web: digitimes.com] (headline/teaser only) |
| DigiTimes public teaser | Externally manufactured base die in NVHBM; customization unlocks value even when outsourced; competition expands into logic / system integration | [1×: digitimes.com teaser] |
| DeBoer (CTPO) claim | NVHBM **and** JEDEC **HBM4E** base dies on **foundry process**; differs from **HBM4 in-house** base die | [web: thelec.net] via 30 Sep Q4 FY26 earnings event |
| Foundry / node | Outsourcing HBM4E base die to **TSMC**; **believed 3nm-class** | [1×: thelec.net] ("believed") |
| NVHBM base-die path | Same foundry approach as HBM4E | [web: thelec.net] |
| HBM4 core / base | Core: Micron **1β**; base: **in-house** | [web: thelec.net] |
| HBM4E core | Micron **1γ** (equated to Samsung / SK Hynix **1c**) | [web: thelec.net] |
| Bhatia (COO) ASP/margin | HBM already premium; NVHBM customized features → **greater value**; successful commercialization → **strong ROI** | [web: thelec.net] |
| DeBoer margin stance | Even with external-foundry base die, expect to keep power-efficiency / speed / **operating-margin** advantages; system-level value with customers | [web: thelec.net] |
| Reporter inference | NVIDIA may have required TSMC base die for performance parity | [1×: thelec.net editorial] — not a primary quote |
| NVHBM vs HBM4E (NVIDIA claims restated) | Controller into base die; up to **+30% BW**; **−15%** HBM power; I/O PHY package area cut **up to 67%** | [web: thelec.net]; product band also in Aug NVIDIA blog vault notes |
| Interconnect framing | NVLink Fusion open interconnect; custom base die + memory controller designed by NVIDIA, validated with leading memory providers | [web: thelec.net] |
| Soft-dup guard vs 1 Oct earnings | That note = Q4 P&L, SCA/RPO, HBM sold, bit guides; light "NV-HBM with NVIDIA" mention only — **no** TSMC / 3nm / in-house-vs-foundry split / Bhatia ASP-ROI quotes | [vault delta] |
| Soft-dup guard vs Aug NVHBM notes | Aug notes = NVIDIA product architecture / Annapurna / Samsung 8-Hi ask — **not** Micron DeBoer/Bhatia foundry-path + profitability confirmation | [vault delta] |
| Clarifies prior "MU HBM4 on TSMC" shorthand | DeBoer: HBM4 base **in-house**; foundry starts at **HBM4E/NVHBM** | [web: thelec.net] vs prior vault colour in [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]] |

**Holdings transmission (evidence only).** **000660 (High):** Micron confirming **TSMC foundry 3nm-class-believed** base dies for **HBM4E + NVHBM**, with management claiming **customization still expands ASP/margin**, is a **peer competitive-path** print on SK Hynix Insight #2 (architecture / base-die logic vs process moat) and Insight #1 (dual-source / share contest) — Micron is explicitly in the same advanced-logic base-die race SKH already runs with TSMC. Does **not** print SKH NVHBM award, Rubin share, or HBM ASP. Soft **DRAM sleeve (Low):** custom-HBM / base-die logic as shared industry bottleneck and ASP-premium durability colour. Soft **NVDA (Medium):** NVHBM remains NVIDIA-specified controller-in-stack pulling vendors onto a common foundry-logic base. MU = competitor thermometer only (not held). No conviction or status change.

## Contradiction Check

**Supports / pressures** [[Theses/000660 - SK Hynix]] **Insight #2** (MR-MUF is a process moat, architecture wins long-cycle battles) and **Insight #1** (share erosion / Samsung-Micron dual-source path): a peer that is moving **HBM4E and NVHBM** onto **TSMC advanced-logic base dies** while claiming **customization still improves ASP/margin** is consistent with the thesis that the competitive axis is shifting toward **NVIDIA-specified base-die logic + stack integration**, not only cube chemistry. Soft adjacency to prior Samsung NVHBM / base-die notes ([[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]], [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]]). Soft support for **§Bull Case #2** only insofar as custom-HBM ASP premiums can coexist with multi-vendor foundry base dies — **not** a sole-source print.

**Does not fire** → **HIGH** (needs Rubin ≥60% + HBM4E sole-source + Kinex 16-Hi + Namics ≥2028 — none present), → **LOW** (Samsung >35% first two Rubin quarters + HBM price −10% YoY H1 2026 — allocation and pricing unprinted), or → **CLOSE**. Soft **[[Theses/NVDA - Nvidia]]** Fusion / custom-memory containment (untested-no-trigger on this path). Soft **DRAM sleeve** / [[Sectors/DRAM & HBM Memory]] / [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]: custom-HBM as a longer ASP-premium layer inside the scarcity window.

**Distinct from** — do not soft-dup — [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]] (Q4 P&L / SCA / HBM sold; NV-HBM name-drop only), [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]] (Taiwan site map), [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]] / [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]] / [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]] (Aug product / power-contest colour). Confirm: Micron/TSMC public confirmation of **which** TSMC node SKU (N3 / N3E / other) beyond "believed 3nm-class"; first NVHBM commercial ASP/margin vs JEDEC HBM4E in a primary; whether SKH / Samsung ship the same NVIDIA controller-in-base-die on equivalent foundry nodes. Refute: Micron walks foundry-base-die path back to in-house for HBM4E; Bhatia ROI claim fails on first commercial mix; NVIDIA opens a non-TSMC base-die path that re-opens in-house logic for MU. No conviction or status change.

## Source Excerpts

Primary (free full text): [The Elec — Micron Says NVHBM to Improve Profitability Even With Outsourced Base Die](https://www.thelec.net/news/articleView.html?idxno=14372) — Jeong Il Joo.

Originating headline (subscribe/members gate; teaser only — do **not** replace `source:`):

- [DigiTimes — Micron eyes NVHBM profits with TSMC custom HBM push](https://www.digitimes.com/news/a20261002PD216/micron-hbm-dram-bandwidth-design.html) — full article not retrieved (subscribe / members-only gate).

Optional product-colour corroboration (Aug; already vaulted; body depth only):

- [Tom's Hardware — Nvidia custom NVHBM +30% BW / −15% power vs HBM4e](https://www.tomshardware.com/pc-components/dram/nvidia-custom-nvhbm-promises-30-percent-higher-bandwidth-15-percent-lower-power-than-commodity-hbm4e-custom-base-die-and-phy-will-be-available-to-nvlink-fusion-partners) — Jeffrey Kampman, 26 Aug 2026.

> "Scott J. DeBoer … said … both the custom NVHBM co-designed with NVIDIA and the … HBM4E product family are being developed with base dies made using a foundry process. He said this differs from Micron's HBM4 process, which used a base die developed in-house." [web: thelec.net]

> "Micron is outsourcing production of the HBM4E base die to Taiwan Semiconductor Manufacturing Co. (TSMC). The die is believed to be based on a 3-nanometer-class process." [1×: thelec.net]

> "Manish Bhatia … said HBM is already a premium product category, but NVHBM adds customized features that create even greater value. He said successful commercialization of NVHBM would deliver a strong return on investment (ROI)." [web: thelec.net]

> "DeBoer said that even with a base die manufactured by an external foundry, Micron would maintain its advantages in power efficiency, optimized speed performance and operating margin…" [web: thelec.net]

> DigiTimes teaser: "Micron is using an externally manufactured base die in NVHBM… as the company bets that customization can unlock added value even when manufacturing is outsourced. The move underscores how HBM competition is expanding beyond memory stacks into logic circuitry and system integration." [1×: digitimes.com teaser]
