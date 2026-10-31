---
date: 2026-09-23
tags: [research, semiconductors, NVDA, 000660, MRVL]
sector: Semiconductors
ticker: NVDA
source: 'https://finance.biggo.com/news/a29d8fdd-77c2-4094-88ce-22f871e86daf'
source_type: news
propagated_to: [000660, AMAT, KLA, LRCX, MRVL, NVDA]
---

# UBS Raises 2027 CoWoS Demand to 2.63M Wafer-Eq (~2× 2026); Nvidia Share 60%→49% as ASIC + Venice CPU Co-Set the Bottleneck

## Thesis Delta

Consensus still prices CoWoS as a **GPU-only scarcity** story — NVIDIA (NVDA) as near-monopoly buyer, capacity tight because Blackwell/Rubin fill the line, and relief arriving via EMIB-T / CoPoS diversion after 2028. The new UBS print (via BigGo Finance; Chinese original at *Commercial Times* / CTEE, cite-only) reframes 2027–28 as an **ASIC + CPU co-set**: total CoWoS demand nearly doubles to **2.63 million wafer equivalents** from **1.321 million** in 2026; Nvidia remains the largest buyer at **1.29 million** wafers but share falls **60% → 49%**; ASIC share rises **30% → 33%**; AMD jumps **10% → 18%** on Venice server-CPU ramp. That is a volume-and-mix print, not a process-path print — distinct from [[Research/2026-09-20 - 000660 MRVL NVDA - TrendForce CoWoS-L Mainstream Through 2028 - news]] (CoWoS-L vs CoWoS-S / EMIB-T maturity through 2028). For Live Portfolio: NVDA still largest CoWoS buyer but no longer a 60% monopsony; 000660 HBM-cube attach rides absolute wafer-eq expansion; MRVL gets custom/ASIC and Trainium packaging colour; LRCX / AMAT / KLAC get packaging-WFE colour only. No conviction or status change.

## Summary

UBS raised its end-2027 global CoWoS capacity forecast to **270,000 wafers per month** (from a prior **260k** in the same research cycle), a ~**69%** step-up from the **160,000 wpm** end-2026 estimate. The driver is not a further Nvidia-only pull-in but a structural rise in **ASIC and CPU** CoWoS demand that UBS argues will stay on CoWoS through **2028–2029** rather than migrating early to Intel EMIB-T or TSMC CoPoS. Package-size expansion and heterogeneous integration consume incremental interposer area on top of unit growth, so absolute wafer-equivalents rise faster than chip units alone would imply.

Customer mix diversifies fast. Nvidia's 2027 CoWoS wafer demand is **1.29 million** (still #1) but share compresses from **60% (2026) to 49% (2027)**. ASIC-type chips move from **30% to 33%** (~**870k** wafer-eq applied to the 2.63M total — UBS did not itemize ASIC absolute; BigGo derives it). AMD moves from **10% to 18%** (~**470k** wafer-eq, same derivation), driven by Venice server CPU. UBS raised AMD's 2027 CoWoS demand forecast by **11%** and lifted Venice CPU shipments from **4 million to 5 million** units. For Nvidia, UBS raised 2027 AI GPU production from **8.2 million to 8.8 million** units and added a new **~200,000 Rubin CPX** forecast; Rubin Ultra is expected to ramp more smoothly from mid-2027 on similar packaging architecture and adjusted HBM specs.

Custom-chip commercialization is the second engine. Microsoft Maia **200 / 300** shipments in 2027 are pegged at **50,000 / 350,000** units versus ~**100,000** total Maia in 2026. OpenAI Jalapeño grows from **150,000 (2026) to 600,000–700,000 (2027)**. Meta MTIA targets ~**450,000** units with low visibility. Google TPU packaging volumes: **9 million** in 2027 (from **4.1 million** in 2026); Amazon Trainium: **3.2 million** (from **2.5 million**). Those CSP prints feed the ASIC share line and the wafer-eq doubling — the bridge from "GPU CoWoS scarcity" to "multi-buyer CoWoS cycle."

On supply, ASE's CoW capacity is the surprise: **20,000 → 70,000 wpm** end-2026 to end-2027, far above prior expectations. TSMC and Amkor CoW at end-2027 are **180,000** and **20,000 wpm** (270k industry total). UBS notes TSMC may add a new OSAT partner for WoS volume in **2028** beyond ASE. TSMC advanced-packaging sales are modeled at ~**50% CAGR 2026–2030**, with backend rising from ~**12% of TSMC revenue in 2026 to ~16% in 2027**. EMIB-T and CoPoS begin providing large-AI-accelerator capacity in **2028–2029**, yet visibility still requires further CoWoS expansion in **2028** — alternatives absorb overflow later; they do not cancel the 2027–28 CoWoS build.

Holdings transmission: absolute CoWoS wafer-eq ~2× is HBM-cube attach positive for [[Theses/000660 - SK Hynix]]; Nvidia share dilution is **not** a volume cut (1.29M wafers still enormous) but a power-narrative shift for [[Theses/NVDA - Nvidia]]; ASIC/Trainium/Venice packaging colour supports [[Theses/MRVL - Marvell Technology]] custom/optics adjacency without being an optics-share print; packaging capacity build (ASE +70k, TSMC 180k, Amkor 20k) is timing colour for [[Theses/LRCX - Lam Research]] / [[Theses/AMAT - Applied Materials]] / [[Theses/KLA - KLA Corporation]], not a tool-order forecast from this piece alone.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| 2027 CoWoS total demand | **2.63M** wafer-eq (~2×) | [web: finance.biggo.com] |
| 2026 CoWoS total demand | **1.321M** wafer-eq | [web: finance.biggo.com] |
| YE27 industry CoWoS capacity | **270k wpm** (prior UBS **260k**; ~**+69%** vs YE26 **160k**) | [web: finance.biggo.com] |
| Nvidia 2027 CoWoS wafers / share | **1.29M** wafers; share **60% → 49%** | [web: finance.biggo.com] |
| ASIC share / derived wafers | **30% → 33%**; ~**87** (×10k) ≈ **870k** WE (derived; UBS did not itemize) | [web: finance.biggo.com] |
| AMD share / derived wafers | **10% → 18%**; ~**47** (×10k) ≈ **470k** WE (derived); CoWoS demand **+11%** | [web: finance.biggo.com] |
| AMD Venice CPU shipments | **5M** units 2027 (from prior **4M**) | [web: finance.biggo.com] |
| Nvidia AI GPU production 2027 | **8.2M → 8.8M** units; new **~200k Rubin CPX**; Rubin Ultra mid-2027 | [web: finance.biggo.com] |
| Microsoft Maia | 2026 ~**100k** total; 2027 Maia 200 **50k** / Maia 300 **350k** | [web: finance.biggo.com] |
| OpenAI Jalapeño | **150k (2026) → 600–700k (2027)** | [web: finance.biggo.com] |
| Meta MTIA | ~**450k** target; low visibility | [web: finance.biggo.com] |
| Google TPU packaging units | **4.1M (2026) → 9M (2027)** | [web: finance.biggo.com] |
| Amazon Trainium packaging units | **2.5M (2026) → 3.2M (2027)** | [web: finance.biggo.com] |
| ASE CoW capacity | **20k → 70k wpm** (YE26 → YE27) | [web: finance.biggo.com] |
| TSMC / Amkor CoW YE27 | TSMC **180k wpm**; Amkor **20k wpm** | [web: finance.biggo.com] |
| TSMC backend / adv. pkg | Adv. pkg ~**50% CAGR 2026–2030**; backend share of TSMC rev **~12% (2026) → ~16% (2027)** | [web: finance.biggo.com] |
| Platform stickiness | ASIC+CPU stay on CoWoS through **2028–2029**; EMIB-T / CoPoS for large AI accelerators from **2028–2029**; further CoWoS expansion still needed in **2028** | [web: finance.biggo.com] |
| WoS supply broadening | TSMC may add new OSAT partner for WoS volume in **2028** (beyond ASE) | [web: finance.biggo.com] |

## Contradiction Check

**Supports with mix caveat (NVDA)** [[Theses/NVDA - Nvidia]]: Absolute 2027 CoWoS wafers at **1.29M** and AI GPU production raise to **8.8M** (plus **~200k Rubin CPX**) support continued CoWoS intensity into Rubin. Soft contradiction to any "Nvidia still takes ~60% of CoWoS forever" framing — share falls to **49%** as ASIC+AMD co-set the line. Soft adjacency to [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]] (260k YE27) — this print lifts YE27 to **270k** and adds the **2.63M** demand doubling plus mix table. Distinct from the 20 Sep TrendForce CoWoS-L-through-2028 note (process path, not UBS unit demand). No conviction/status change.

**Supports (000660 HBM cube attach)** [[Theses/000660 - SK Hynix]]: Wafer-eq demand ~**2×** and package-size / heterogeneous-integration consumption imply more HBM cubes attached per year even as Nvidia's *share* of CoWoS falls — ASICs and Venice CPUs are also HBM customers. Does **not** publish stack count, bit shipments, or ASP; attach-direction and absolute-volume colour only. Soft check against any Bear that EMIB-T/CoPoS relief in 2027 would cut HBM packaging intensity — UBS keeps ASICs/CPUs on CoWoS through **2028–2029**.

**Supports with caveat (MRVL custom / ASIC colour)** [[Theses/MRVL - Marvell Technology]]: ASIC share **30%→33%**, Trainium packaging **2.5M→3.2M**, and CSP custom ramp are supportive packaging-scale colour for custom-silicon adjacency — **not** an optics revenue-share or CPO attach print. Dual-path risk: EMIB-T/CoPoS post-2028 could divert some CSP packages later. No conviction/status change.

**Adjacent WFE colour only** [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]]: ASE **20k→70k**, TSMC **180k**, Amkor **20k**, and UBS's equipment/materials/OSAT order comment are timing colour for packaging WFE — not a disclosed tool-order forecast. No status change. (KLAC ticker → **KLA** thesis file.)

Conviction/status unchanged across NVDA (Medium), 000660 (High sleeve), MRVL / LRCX / AMAT / KLAC (Low).

## Source Excerpts

Primary: BigGo Finance English wire of UBS CoWoS industry survey / Taiwan summit update — "UBS sharply raises CoWoS capacity forecast; 2027 demand nearly doubles from this year."

Also reported by (cite only — Chinese original; not fetched for this draft):
- [Commercial Times / CTEE](https://www.ctee.com.tw/news/20260922700869-430704) — Chinese original of the UBS CoWoS capacity / demand raise

> "UBS has raised its forecast for global CoWoS industry capacity at end-2027 from 260,000 wafers per month to 270,000 wafers per month, representing a substantial increase of roughly 69% from the 160,000 wafers per month projected for end-2026. The core driver behind this upward revision is the strong rise in demand for ASICs … and CPUs." — BigGo / UBS, Sep 2026

> "global CoWoS total demand will reach approximately 2.63 million wafer equivalents in 2027, nearly double the 1.321 million wafers projected for 2026. … Nvidia … 1.29 million wafers, but its share … from 60% in 2026 to 49% … ASIC-type … from 30% … to 33% … AMD's share jumps from 10% to 18%, driven primarily by … Venice server CPU." — BigGo / UBS, Sep 2026

> "ASE … from 20,000 wafers per month at end-2026 to 70,000 … TSMC and Amkor's CoW capacity … 180,000 and 20,000 wafers per month respectively." — BigGo / UBS, Sep 2026
