---
date: 2026-09-02
tags: [research, daily-intel-triage, news, 000660, CXMT, DRAM, HBM]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://www.tomshardware.com/pc-components/dram/cxmt-reportedly-begins-risk-production-of-hbm3e-memory-in-breakthrough-for-chinese-dram-production-company-could-be-in-mass-production-in-2027'
propagated_to: [000660]
source_type: news
---

# CXMT Reportedly Begins Risk Production of HBM3E Memory in Breakthrough for Chinese DRAM Production — Mass Production in 2027

## Thesis Delta
Consensus may over-read any China HBM headline as a near-term leak of Nvidia Rubin HBM4 / NVHBM share away from [[Theses/000660 - SK Hynix]] (and MU / Samsung), treating CXMT as if trailing-gen cubes compete for the same Western accelerator sockets that anchor 000660's 2026–28 earnings. This Anton Shilov Tom's Hardware relay of The Information (published 1 September 2026; vault date 2026-09-02) is a **China self-sufficiency / domestic-soak** print, not a Rubin allocation print: CXMT has started **HBM3E risk production**, remains **one generation behind** SK Hynix / Samsung / Micron who are already mass-producing **HBM4**, CXMT's own HBM3E specs are **undisclosed**, and the named evaluators are **Alibaba T-Head and Cambricon** — Chinese accelerator designers — with possible commercial use **next year** if qualification holds. Market assumes China HBM = HBM4 share threat to the Korean/Micron triopoly → source implies trailing-gen HBM3E that soaks **domestic** accelerator demand under export controls, advancing Outstanding Q3's "does a product exist?" question without firing → CLOSE (needs qualified HBM at a **hyperscaler** by end-2028 **and** Samsung HBM5 hybrid-bonding yield >70% at 16-Hi by mid-2027). No customer volumes, yields, or Western hyperscaler sockets are in the piece — do not invent them. Conviction / status unchanged; 000660 High framing is domestic soak + wfe/export-control angle, not near-term Rubin share loss.

## Summary
Tom's Hardware (Anton Shilov, 1 September 2026), citing The Information, reports that China's DRAM champion ChangXin Memory Technologies (CXMT) has started **risk production** of HBM3E memory. The piece frames the milestone as a breakthrough for Chinese DRAM even while stressing the generation gap: CXMT remains behind the big three memory makers (SK Hynix, Samsung, Micron), which are already in **HBM4 mass production**. Risk production is not mass production; the article says the company **could** be in mass production in **2027**, and that commercial use by Chinese accelerator houses could begin **next year** only if testing and qualification proceed as planned. That is a conditional timeline, not a booked 2027 shipment schedule.

CXMT's own HBM3E product specifications are **unknown**. Shilov notes that risk-production samples may differ from eventual commercial parts. The article therefore anchors to **JEDEC HBM3E** reference specs rather than CXMT-claimed bins: a 1,024-bit-wide interface, data rates up to **9.6 GT/s** per pin, 8- or 12-hi stacks, and up to about **1.228 TB/s** of bandwidth depending on speed bin. Capacity with 24Gb devices is given as **24GB** (8-hi) or **36GB** (12-hi). Those figures describe the JEDEC envelope, not verified CXMT silicon — keep that distinction when the note propagates.

Named Chinese processor developers already evaluating CXMT HBM3E samples include **Alibaba Group's T-Head** and **Cambricon Technologies**. No Western hyperscaler (Nvidia, AMD, Google, Microsoft, Amazon, Meta) appears as an evaluator in this relay. The commercial-use path the article sketches is therefore **domestic China accelerators**, which matches the export-control self-sufficiency angle: if Cambricon / T-Head / other Chinese designers qualify CXMT HBM3E, China becomes less dependent on Micron, Samsung, and SK hynix for high-performance AI hardware built inside the wall. Shilov also notes that many Chinese AI accelerator developers do not necessarily need HBM4/HBM4E to build useful systems — HBM3E bandwidth of several TB/s per package class remains "very capable" for that domestic install base.

The rest of the argument is capability and geopolitics, not unit economics. HBM is substantially harder than commodity DRAM: competitive DRAM dies plus high-yield stacking, TSVs, fine interconnects, thermal management, packaging, and test. Reaching HBM3E risk production is evidence that China's memory ecosystem is advancing past commodity DRAM into usable stacked HBM — the same direction already flagged when Mental Models marked Insight #4's "no HBM product at all" insulation claim as dead after Huawei-path HBM3 samples. Growing HBM output would also consume considerable DRAM die capacity, which is where CXMT's aggressive capacity expansion (already in vault scale notes) becomes relevant — again without this article printing a WSPM, yield, or HBM bit-share number. Export restrictions constrain China's access to advanced AI processors and HBM; a Chinese-designed accelerator + CXMT HBM3E + domestic packaging stack is one more step toward semiconductor self-sufficiency. For 000660 that is a **demand-segmentation** story (domestic soak of trailing-gen HBM) more than a **2026–27 Western share** story.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Report date / byline | Tom's Hardware, Anton Shilov, published 1 September 2026; vault ingest date 2026-09-02 | [1×: tomshardware.com] |
| Primary attribution | The Information (relayed; Tom's is secondary English wrap) | [1×: The Information via Tom's] |
| CXMT status | Started **risk production** of HBM3E | [1×: The Information via Tom's] |
| Mass-production horizon | Company **could** be in mass production in **2027** (conditional, not guided) | [1×: The Information via Tom's] |
| Generation gap | Still one generation behind SK Hynix / Samsung / Micron, who are mass-producing **HBM4** | [1×: The Information via Tom's] |
| CXMT HBM3E specs | **Undisclosed**; risk samples may differ from eventual commercial parts | [1×: The Information via Tom's] |
| JEDEC HBM3E interface (reference, not CXMT claim) | 1,024-bit-wide bus | [1×: JEDEC via Tom's] |
| JEDEC HBM3E pin rate (reference) | Up to 9.6 GT/s per pin | [1×: JEDEC via Tom's] |
| JEDEC HBM3E stack heights (reference) | 8-hi or 12-hi | [1×: JEDEC via Tom's] |
| JEDEC HBM3E bandwidth (reference) | Up to ~1.228 TB/s depending on speed bin | [1×: JEDEC via Tom's] |
| JEDEC capacity w/ 24Gb devices (reference) | 24GB (8-hi) / 36GB (12-hi) | [1×: JEDEC via Tom's] |
| Named evaluators | Alibaba T-Head; Cambricon Technologies | [1×: The Information via Tom's] |
| Commercial-use timing | Possible in commercial products **next year** if testing/qualification proceed as planned | [1×: The Information via Tom's] |
| Western hyperscaler evaluators named | **None** in this piece | [1×: The Information via Tom's] |
| Customer volumes / yields / HBM bit-share | **Not disclosed** — do not invent | [est. absence] |
| Why it matters (article's own framing) | Usable HBM manufacturing ability > the HBM3E generation label itself; domestic self-sufficiency under export controls | [1×: Tom's analysis] |
| Capacity interaction (qualitative) | HBM packages consume multiple large DRAM dies; CXMT capacity expansion useful if HBM output grows | [1×: Tom's] |
| Prior vault CXMT HBM colour (contrast, not this source) | Insight #4 originally "no HBM product"; Mental Models already flagged Huawei-path HBM3 samples / insulation claim dead; 13 Aug deep-dive China-walled HBM3/HBM3E attempt | [N sources: thesis Mental Models; Research 2026-08-13 CXMT deep-dive] |

No WSPM, package yield, ASP, or Western socket allocation appears in the extract. JEDEC rows are standards reference, not CXMT qualification results.

## Contradiction Check
**Advances but does not answer** [[Theses/000660 - SK Hynix]] Outstanding **Q3** ("Does CXMT produce a credible HBM2e or HBM3 by 2028, and at what yield?"): risk production of **HBM3E** with T-Head / Cambricon sampling is a product-existence datapoint one generation above the Q3 wording, but yield is still blank and the evaluators are **Chinese** designers, not the "hyperscaler" qualification path Q3 / → CLOSE require. **Updates** Insight **#4** (CXMT right bear, wrong timing; HBM insulated through 2028 by node gap and "no HBM product") in the same direction Mental Models already moved — the "no HBM product at all" clause is further obsolete — without converting the timing claim: this is still trailing-gen domestic soak, not 2026–27 Nvidia Rubin HBM4 share. **Does not fire** → **CLOSE** (CXMT qualified HBM2e/HBM3 at a hyperscaler by end-2028 **and** Samsung HBM5 hybrid-bonding yield >70% at 16-Hi by mid-2027): no hyperscaler, no yield, no hybrid-bonding print. **Does not fire** → **LOW** (Samsung >35% of first two Rubin quarters **and** HBM pricing −10% YoY H1 2026) or → **HIGH** (Rubin ≥60% + HBM4E sole-source + BESI Kinex 16-Hi + Namics ≥2028). **Does not challenge** the near-term competitive axis in Insight **#1** / Risk **#1** / Risk **#11** (Samsung HBM4 Rubin allocation and golden-yield catch-up) — CXMT HBM3E is not in that SKU contest. **Supports** the non-consensus High-book read that China HBM headlines are primarily an **export-control / domestic self-sufficiency / wfe-China** vector that soaks local accelerator demand on HBM3E rather than a near-term Rubin HBM4 / NVHBM share leak. Adjacent vault colour (not this source): [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]], [[Research/2026-08-15 - 000660 - CXMT Most Valuable China Chipmaker - news]], [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]] (CXMT H1 scale). Single-source The Information via Tom's until a second primary (CXMT IR, equipment-vendor mix, or hyperscaler disclosure). No conviction or status change.

## Source Excerpts
> "China's DRAM champion ChangXin Memory Technologies (CXMT) has started risk production of HBM3E memory, The Information reports. Although CXMT remains a generation behind the big three memory manufacturers, which are mass producing HBM4, it goes without saying that reaching the HBM3E milestone highlights the company's rapid technological progress." [1×: The Information via Tom's]

> "Specifications of CXMT's HBM3E products are unknown, though keeping in mind that we are dealing with risk production, specifications of actual HBM3E products from CXMT may differ from risk production samples." [1×: Tom's]

> "HBM3E modules feature a 1,024-bit-wide memory interface, supports data transfer rates up to 9.6 GT/s per pin, and can stack 8 or 12 memory devices. Depending on the exact speed bins, HBM3E can provide up to 1.228 TB/s of memory bandwidth." [1×: JEDEC via Tom's]

> "HBM3E products can offer 24GB of capacity using an eight-die stack or 36GB using a 12-die stack when built with 24Gb DRAM devices." [1×: JEDEC via Tom's]

> "Several Chinese developers of advanced processors are already evaluating CXMT's HBM3E with their processors, including Alibaba Group's T-Head and Cambricon Technologies, according to the report. If testing and qualification proceed as planned, these companies could begin using CXMT's HBM3E in commercial products as early as next year." [1×: The Information via Tom's]

> "CXMT's manufacturing of HBM3E is important for multiple reasons and arguably the HBM3E generation itself matters less than CXMT's ability to manufacture usable HBM at all." [1×: Tom's]

> "Export restrictions constrain China's access to advanced AI processors and HBM, so a combination of Chinese-designed accelerators, CXMT HBM3E, and advanced domestic packaging indicates that China becomes one step closer to semiconductor self-sufficiency." [1×: Tom's]
