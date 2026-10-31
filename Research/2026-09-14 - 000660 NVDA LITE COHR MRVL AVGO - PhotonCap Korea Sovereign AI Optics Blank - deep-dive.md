---
date: 2026-09-14
tags: [research, Optical-Networking-Photonics, DRAM-HBM-Memory, Compute-AI-Accelerators, 000660, NVDA, LITE, COHR, MRVL, AVGO, AAOI, CIEN, sovereign-AI, CPO, Korea]
sector: Optical Networking & Photonics
ticker: 000660
source: 'https://photoncap.net/p/memory-made-at-home-gpus-imported'
source_type: deep-dive
title: 'Memory Made at Home, GPUs Imported, Optics Blank: The Third Layer of Korea''s Sovereign AI Procurement'
publication: PhotonCap
author: PhotonCap
propagated_to: [000660, NVDA, LITE, COHR, MRVL, AVGO, MU, SNDK, 285A, AAOI]
---

# Memory Made at Home, GPUs Imported, Optics Blank — PhotonCap Korea Sovereign AI Optics

## Thesis Delta

Consensus (and the Sep 1 SemiAnalysis frame the piece answers) prices Korea's sovereign AI build as a two-layer story — accelerators win for [[Theses/NVDA - Nvidia]], HBM is a transfer from [[Theses/000660 - SK Hynix]]'s P&L into SK Group's data-center LOI — and treats "sovereign" as mostly settled once Vera Rubin and HBM4 are named. This 14 Sep 2026 PhotonCap deep-dive implies a third blank layer: every Korean announcement names the GPU and the memory and leaves optical interconnect unnamed, and the public Korean optics supply chain cannot yet carry certification, capacity, and core-parts sourcing at AI-factory scale. The bill for light sources, modules, packet-switch silicon, CPO/NPO engines, and optional OCS therefore lands primarily with US names already in the vault's optics sleeve — [[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]], [[Theses/AVGO - Broadcom]], [[Theses/MRVL - Marvell Technology]] — plus China-exposed module capacity that an unsettled FCC transceiver draft can still reshape. Trigger touch: **no-touch** on [[Theses/000660 - SK Hynix]] HIGH/LOW/CLOSE (Rubin share, Namics, CXMT, Kinex) — the piece restates HBM4 as the domestic named layer and does not print a new Rubin allocation; **evidence-touch, not fire** on [[Theses/LITE - Lumentum]] / [[Theses/COHR - Coherent]] NVIDIA $2B capacity locks (Mar 2026) as the mechanism that decides whether Korean projects stand behind NVIDIA/OEM allocation or compete for residual laser/module volume; **no-touch** on [[Theses/MRVL - Marvell Technology]] Celestial HIGH (PO / end-2026 tape-out) — COLORZ 800 / Orion and Teralynx appear as DCI and packet-switch seats, not Photonic Fabric POs; [[Theses/NVDA - Nvidia]] and [[Theses/AVGO - Broadcom]] have no registered Conviction Triggers. Conviction/status unchanged. [[Theses/MU - Micron Technology]], [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]] are competitive/NAND colour only — not the procurement blank the piece opens.

## Summary

PhotonCap's argument is a procurement audit of Korea's sovereign AI program, not another HBM share fight. The government structure announced in late June is catalytic private capital rather than direct fiscal spend: 550 trillion KRW aimed at 8.4 GW by 2029, then another 10 GW by 2035 for 18.4 GW and over 1,000 trillion KRW of investment drawn in. Site owners are named — SK Telecom targeting 2 GW+ across Gyeongsang from Ulsan, GS 2.4 GW at Donghae, NAVER toward 1 GW at Sejong — and so are the compute and memory layers: SK Group and NVIDIA announced a >$500B partnership centered on a 2 GW Vera Rubin DSX AI factory LOI with SK hynix HBM4 (first unit 2027), while NAVER's Sejong plan moves 55 MW in 1H 2027 → 200 MW in 2028 (~100,000 GPUs at the disclosed ratio) → 1 GW, with NVIDIA investing $1B conditional on NAVER securing ≥$9B committed financing and Brookfield on a nonbinding term sheet up to $9B. SemiAnalysis wrote the multi-year plan up as ~$919B; at the Sep 7 USDKRW of 1,341.88, 1,000 trillion KRW is ~$745B — PhotonCap treats KRW as primary and flags the FX mismatch rather than restating the dollar headline.

What the releases do not name is the interconnect that links rack to rack. The SK-NVIDIA and NAVER releases contain none of the words networking, transceiver, optics, or CPO. PhotonCap treats bare absence as a weak argument on its own and then supplies the missing audit: Korea's listed transceiver standard-bearer OE Solutions (138080) did 57.38 billion KRW of FY2025 revenue with 283 employees and a net loss, against Coherent's $7.12B FY ended Jun 2026 and 51,480 people (~166× revenue, ~182× headcount). Opticore (380540) holds four DART-filed 400G/800G AI transceiver contracts totaling ~19.1 billion KRW, all Korea-region, all marked outsourced production applicable / in-house not applicable, and the company has been trading-suspended since 23 Mar 2026 after an auditor refusal with delisting review ongoing. Light-source top lists for AI-datacenter EML and CW-DFB carry no Korean name; OE Solutions' 23 dBm cooled ELSFP (CPO external laser, 1.6T-aimed, Q3 2026 sampling) is the first domestic attempt at that layer. The piece's load-bearing distinction is three questions that the market often collapses into one: whether a Korean company is party to the supply contract, whether it makes the product in a Korean factory, and whether core parts (lasers, DSPs) come from a Korean chain. On the public record, Korea answers yes only to the first with any regularity.

The Ministry of Science and ICT's 3.85 trillion KRW GPU-server budget for 140 Vera Rubin NVL72 racks (~10,080 GPUs) puts a 27.5 billion KRW per-rack allocation on the page — 2.2–2.6× Bernstein's $9.1M / Morgan Stanley's $7.8M rack estimates (~12.2B / ~10.5B KRW at the same FX). NVIDIA's explanation in the same reporting stream is that the budget line includes networking, cooling, and storage (NVLink 6, ConnectX-9, liquid cooling) as a custom OEM configuration, so the delta is not a clean "optics premium." PhotonCap still reads it as evidence that infrastructure beyond the GPU is a substantial budget item, then builds an 800G-equivalent optical-endpoint range from the preliminary DGX Vera Rubin NVL72 spec (144 single-port 800G ConnectX-9 OSFPs on 72 GPUs = two NIC ports per GPU): ~4 / ~8 / ~12 endpoints per GPU across copper-to-leaf / two-tier / three-tier optical cases → ~40k–120k endpoints on the 140-rack pilot, and an order-of-magnitude ten-million to fifty-million endpoint feel if 8.4 GW ever filled at 300k–500k GPUs per GW. The point is weight class, not a precise BOM forecast.

The second half of the piece splits "optics" into five intra-campus layers plus a sixth scale-across DCI layer forced by Korea's dispersed-site policy, then overlays the FCC Covered List component rule (effective 13 Oct 2026) and the still-unpublished Chinese transceiver restriction draft. Localization progress is thin: SK hynix's Nature Electronics CPO review (accepted 2026-07-08) is roadmap/review stage, not a 2027 production schedule; domestic accelerator aspirants (Rebellions, FuriosaAI) do not fill interconnect; OE Solutions' ELSFP is sampling, not certified shipping. Base case: the optics bill ends with vendors outside Korea, but layer-by-layer winners split among US lasers/OCS (LITE/COHR), US switch ASICs (AVGO/MRVL/NVDA), China-competitive modules (Innolight/Eoptolink/AAOI/Fabrinet CM), and one Korean coherent-DCI production precedent at 100G that does not yet equal 800G ZR+ AI-factory wins. Watch items through late 2026 / 1H 2027 are the budget vote, final award scope, Nov optics earnings design-win language, ELSFP samples, FCC draft text, and NAVER Sejong 55 MW vendor disclosure.

## Framework / Mental Model

**Name:** Sovereign AI procurement stack — count the layers, don't trust the press-release nouns. "Made at home / imported / blank" is a three-way split; a supply contract ≠ in-house production ≠ domestic core parts.

**Components.**

| Axis | Definition | How the source applies it |
|---|---|---|
| Layer 0 — Power / land / operator | Who owns the MW and the site | SKT Ulsan/Gyeongsang 2 GW+; GS Donghae 2.4 GW; NAVER Sejong → 1 GW |
| Layer A — Accelerators | Named GPU/CPU rack | Vera Rubin NVL72 / DSX; imported (NVIDIA) |
| Layer B — Memory | Named HBM | SK hynix HBM4; domestic |
| Layer C — Optical interconnect (blank) | Rack-to-rack and campus fabric | Unnamed in SK/NAVER releases; Korean scale unconfirmed |
| Optics-1 Light sources | InP epi, EML, CW-DFB | LITE / AVGO / Mitsubishi EML top-3 >70%; CW-DFB Broadcom + Sumitomo lead; no Korean name |
| Optics-2 Transceiver modules | 800G / 1.6T pluggables | Innolight / Eoptolink vs COHR / LITE / AAOI; Fabrinet CM |
| Optics-3 Packet switch silicon | Tomahawk / Spectrum-X / Quantum / Teralynx | AVGO, NVDA, MRVL; no Korean candidate |
| Optics-4 CPO / NPO | Engines + foundry/packaging | AVGO / MRVL / NVDA Photonics + COHR/LITE engines + TSMC COUPE |
| Optics-5 Optical circuit switch | Port-level light-path switch (optional) | COHR LC OCS; LITE MEMS R300/R64 |
| Optics-6 Scale-across DCI | Inter-site coherent transport | CIEN / Nokia(+Infinera); COHR / MRVL COLORZ; OE Solutions+Coweaver 100G coherent precedent |
| Three-question audit | Contract party / factory / core parts | Opticore: yes / no (outsourced) / no; OE Solutions: tech yes, weight class no |
| Queue vs allocation | Who locked laser capacity first | NVIDIA $2B each into COHR and LITE (Mar 2026) multiyear capacity/access rights; Korean place in that queue unresolved |
| Sovereignty count | Layers where Korea holds parts + production + certification | Currently one (memory); optics not yet two |

**Methodology.** Start from SemiAnalysis's two-layer accelerator+memory map and ask what is empty outside the rack. Re-read government and LOI releases as procurement line items. Audit Korean listed names on DART production-method rows, not product-page marketing. Split "optics" into independent bills so LITE/COHR (lasers/OCS) are not conflated with AVGO/MRVL/NVDA (switch ASICs) or Innolight (modules). Treat dispersed Korean sites as a conditional DCI trigger (same-operator pooling), not automatic traffic. Keep the FCC final Covered List rule separate from the unpublished transceiver draft. Hold 27.5B KRW/rack as a budget allocation observation indicator, not a contract price or NVIDIA pricing-power proof.

## Evidence

All figures below are single-sourced to this 2026-09-14 PhotonCap subscriber essay unless a primary named in the piece is restated. Tags are `[1×: PhotonCap]` or `[1×: <named primary> via PhotonCap]`. FX anchor used in the piece: USDKRW 1,341.88 on 2026-09-07.

### Plan, LOIs, and the unnamed layer

| Item | Figure | Tag |
|---|---|---|
| Private investment catalysed | 550 trillion KRW toward 8.4 GW by 2029 | [1×: korea.kr via PhotonCap] |
| Longer plan | +10 GW by 2035 → 18.4 GW; >1,000 trillion KRW investment drawn in | [1×: ZDNet / korea.kr via PhotonCap] |
| SemiAnalysis dollar headline | ~$919B | [1×: SemiAnalysis 2026-09-01 via PhotonCap] |
| 1,000T KRW at Sep 7 FX | ~$745B at 1,341.88 | [1×: PhotonCap / TradingView USDKRW] |
| SK–NVIDIA partnership headline | >$500B; 2 GW Vera Rubin DSX; first unit 2027; SK hynix HBM4 | [1×: NVIDIA IR  via PhotonCap] |
| Document form | LOI — not binding committed capex | [1×: PhotonCap] |
| NAVER Sejong path | 55 MW 1H 2027 → 200 MW 2028 → 1 GW aim | [1×: NAVER / DCD via PhotonCap] |
| 200 MW GPU ratio disclosed | ~100,000 GPUs | [1×: DCD via PhotonCap] |
| NVIDIA → NAVER | $1B investment; condition ≥$9B committed financing | [1×: NVIDIA IR via PhotonCap] |
| Brookfield | Nonbinding term sheet up to $9B | [1×: NVIDIA IR via PhotonCap] |
| SK / NAVER release optics words | networking / transceiver / optics / CPO — none | [1×: PhotonCap text search] |
| Site map | SKT Gyeongsang from Ulsan 2 GW+ (toward 15 GW multi-region); GS Donghae 1.2 GW 2028 / 2.4 GW 2029; NAVER Sejong | [1×: SKT / ZDNet / NAVER via PhotonCap] |

### Korean optics audit vs global weight class

| Item | Figure | Tag |
|---|---|---|
| OE Solutions FY2025 revenue | 57.38 billion KRW | [1×: TradingView/KRX via PhotonCap] |
| OE Solutions FY2025 net loss | 27.04 billion KRW | [1×: TradingView via PhotonCap] |
| OE Solutions employees | 283 | [1×: TradingView via PhotonCap] |
| OE Solutions mkt cap (Sep 7) | 251.9 billion KRW at 21,400 KRW/share | [1×: TradingView via PhotonCap] |
| OE Solutions 1Y / YTD return | +125.5% / +63.5% | [1×: TradingView via PhotonCap] |
| Coherent FY ended Jun 2026 sales | $7.12B (~9.554T KRW) | [1×: TradingView via PhotonCap] |
| Coherent net income / employees | $805M / 51,480 | [1×: TradingView via PhotonCap] |
| Revenue / headcount gap vs OE | ~166× / ~182× | [1×: PhotonCap] |
| Lumentum revenue / employees | $3.01B / 13,760 | [1×: TradingView via PhotonCap] |
| Innolight 2025 optical interconnect share | 21.2% (prospectus market def.) | [1×: HKEX prospectus via PhotonCap] |
| Opticore DART 400G/800G contracts | 6.68 + 6.01 + 4.01 + 2.42B KRW; all Korea region | [1×: DART via PhotonCap] |
| Opticore production method | in-house N/A; outsourced applicable | [1×: DART via PhotonCap] |
| Opticore trading status | Suspended since 2026-03-23; auditor refusal; delisting review | [1×: DART via PhotonCap] |
| OE Solutions ELSFP | 23 dBm cooled ELSFP; 1.6T-aimed; Q3 2026 sampling | [1×: OE Solutions via PhotonCap] |
| TrendForce 2026 EML+CW-DFB monthly capacity | 50.7 million units combined | [1×: Semiconductor Today / TrendForce via PhotonCap] |
| EML top-3 share 2026 | LITE + AVGO + Mitsubishi Electric ≳70% | [1×: TrendForce via PhotonCap] |
| CW-DFB capacity leaders | Broadcom, Sumitomo; then COHR, LandMark/LuxNet | [1×: TrendForce via PhotonCap] |
| Korean name on EML/CW-DFB top list | none | [1×: PhotonCap] |

### 27.5B KRW/rack budget and optical endpoint range

| Item | Figure | Tag |
|---|---|---|
| MSIT GPU-server budget | 3.85 trillion KRW for 140 NVL72 racks | [1×: MoneyToday via PhotonCap] |
| Per-rack budget allocation | 27.5 billion KRW | [1×: MoneyToday via PhotonCap] |
| GPUs in 140 racks | 10,080 (72 Rubin + 36 Vera CPU per rack) | [1×: MoneyToday / NVDA spec via PhotonCap] |
| Bernstein / MS NVL72 rack cost | $9.1M / $7.8M → ~12.2B / ~10.5B KRW | [1×: MoneyToday citing sell-side via PhotonCap] |
| Budget vs analyst multiple | 2.2–2.6× | [1×: PhotonCap] |
| NVIDIA explanation of budget line | Includes networking, cooling, storage; NVLink 6, ConnectX-9, liquid cooling; custom OEM config | [1×: MoneyToday / NVIDIA via PhotonCap] |
| DGX Vera Rubin NVL72 NIC ports | 144× single-port 800G ConnectX-9 OSFP on 72 GPUs (= 2 ports/GPU); +36× 400G BlueField-4 (storage/mgmt, excluded) | [1×: NVIDIA DGX page via PhotonCap] |
| Optical endpoints / GPU (author cases) | ~4 (leaf-spine only) / ~8 (two tiers) / ~12 (three tiers) | [1×: PhotonCap est.] |
| Pilot endpoints on 140 racks | ~40,000–120,000 | [1×: PhotonCap est.] |
| Nameplate if 8.4 GW at 300k–500k GPU/GW | ~2.5M–4.2M GPUs; endpoints ~10M–50M order-of-magnitude | [1×: PhotonCap est.] |

### Five optics bills + scale-across + capacity locks

| Layer | Who takes the bill (per piece) | Korean candidate | Tag |
|---|---|---|---|
| Light sources | LITE, AVGO, COHR (+ Mitsubishi / Sumitomo) | OE Solutions ELSFP sampling only | [1×: PhotonCap] |
| Modules | Innolight, Eoptolink, COHR, LITE, AAOI; FN CM | Opticore contracts (outsourced); OE widening to datacom | [1×: PhotonCap] |
| Packet switch Si | AVGO Tomahawk; NVDA Spectrum-X/Quantum; MRVL Teralynx 10 (51.2T in volume) | none | [1×: MRVL IR / PhotonCap] |
| CPO/NPO | AVGO / MRVL / NVDA Photonics + COHR/LITE engines + TSMC COUPE | SKHY Nature Electronics review only — no 2027 production roadmap | [1×: Nature Electronics / PhotonCap] |
| OCS (optional) | COHR LC 64×64–512×512; LITE MEMS R300 (300×300), R64 | none | [1×: company product pages via PhotonCap] |
| DCI / scale-across | CIEN WaveLogic 6 Nano; Nokia(+Infinera); COHR / MRVL COLORZ 800 (Orion DSP) | OE Solutions + Coweaver 100G coherent QSFP28 mass production from Mar 2024 (120 km; >600 km with amps); 400G coherent progress unconfirmed | [1×: ETNews / PhotonCap] |
| LITE mkt cap / 1Y (Sep 4 close) | $79.05B / +543.3% at $881.26 | [1×: TradingView via PhotonCap] |
| COHR mkt cap / 1Y | $55.20B / +211.5% | [1×: TradingView via PhotonCap] |
| AVGO AI semi Q3 FY26 | $16.7B AI semi rev (+221% YoY); Q4 AI guide $21.7B (+236% YoY) | [1×: AVGO IR via PhotonCap] |
| MRVL qtrly rev (Aug 27) | $2.74B; mkt cap $196.03B; 1Y +259.8% | [1×: TradingView via PhotonCap] |
| AAOI / FN snapshots | AAOI $8.96B mkt cap, $456M last FY rev, 1Y +352.1%; FN $14.60B mkt cap, $4.64B rev, 21,520 emp, 1Y +17.1% | [1×: TradingView via PhotonCap] |
| CIEN last FY rev | $4.77B | [1×: TradingView via PhotonCap] |
| NVIDIA–COHR / NVIDIA–LITE | $2B each (Mar 2026); nonexclusive; capacity/access rights for lasers / optical networking | [1×: COHR / NVIDIA IR via PhotonCap] |
| COLORZ 800 reach | 500 km full-rate at 2023 launch → 1,000 km at 800G after PCS 2024; 1,200 km reduced rate | [1×: MRVL / PR Newswire via PhotonCap] |
| OIF 800ZR single-span | ~80–120 km | [1×: OIF-800ZR-01.0 via PhotonCap] |
| Inter-site spans (author) | Sejong–Ulsan / Ulsan–Donghae / Sejong–Donghae ≳200 km; Sejong–Chuncheon ~160 km | [1×: PhotonCap est.] |
| Fiber delay | ~1 ms one-way per ~200 km | [1×: PhotonCap] |

### FCC cross-constraint and watch list

| Item | Figure | Tag |
|---|---|---|
| FCC final Covered List component rule | Published Federal Register 2026-09-11; effective 2026-10-13; blocks new equipment authorization for devices with logic-bearing components from Covered List entities | [1×: Federal Register 91 FR 57798 via PhotonCap] |
| Foreign-adversary ownership widening | Proposed; not adopted this round | [1×: FCC 26-50 via PhotonCap] |
| Chinese transceiver import-restriction draft | Reported ~2026-08-04; no published text/docket yet | [1×: PhotonCap] |
| Direct Korea targeting | No — risk is NVIDIA/OEM approved-vendor narrowing on DSX projects | [1×: PhotonCap] |
| COHR / LITE 1M return since early-Aug FCC draft note | COHR −11.8%; LITE +6.9% | [1×: TradingView via PhotonCap] |
| Watch: 3.85T KRW budget pass | Late 2026 National Assembly | [1×: PhotonCap] |
| Watch: AAOI / FN / LITE earnings | Est. Nov 5 / 9 / 10 (provider estimates as of Sep 10 — confirm notices) | [1×: TradingView via PhotonCap] |
| Watch: OE ELSFP samples | Q3 2026 | [1×: OE Solutions via PhotonCap] |
| Watch: NAVER Sejong 55 MW vendor list | 1H 2027 | [1×: PhotonCap] |
| Watch: SKHY CPO production schedule | Undetermined — Nature Electronics review is not one | [1×: SK hynix Newsroom / Nature via PhotonCap] |

## Contradiction Check

**Supports, with a sharper procurement cut, the vault's optics-sleeve non-consensus — does not fire 000660 HBM triggers.**

- [[Theses/000660 - SK Hynix]] §Key Non-consensus #1–#2 (share erosion / MR-MUF vs hybrid bonding) and Conviction Triggers HIGH/LOW/CLOSE: **no-touch**. The piece accepts HBM4 as the one fully named domestic layer and reads the SemiAnalysis "Hynix loses" HBM4 discount as affiliate value transfer into SK Group's DC LOI — governance colour, not a new Rubin board-meter print. Insight #3's CPO/Avicena carve-out stays intact: Nature Electronics remains review/roadmap, explicitly "not something going into the first unit in 2027," consistent with [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]].
- [[Theses/LITE - Lumentum]] non-consensus on arms-dealer InP rent, SiPh-as-laser-demand, NVIDIA $2B capacity lock-out, and OCS durability: **supports**. TrendForce EML top-3 share, absence of Korean laser names, ELSFP still at sampling, and the Mar 2026 $2B capacity/access rights are exactly the mechanism PhotonCap uses to ask whether Korean DSX projects stand behind NVIDIA allocation or compete for residual volume. No LITE Conviction Triggers section was present to score HIGH/LOW/CLOSE against.
- [[Theses/COHR - Coherent]] non-consensus on vertical scale-across capture, NVIDIA stake as cleaner common (vs LITE convert), and CPO/NPO content-parity: **supports as demand-path colour**. COHR spans light sources, modules, OCS, and DCI in the six-layer map; Conviction Triggers (GM→44%, hyperscaler CPO laser loss, NVIDIA rebalance to LITE) are **no-touch** — no new GM, qual, or rebalance disclosure.
- [[Theses/MRVL - Marvell Technology]] Celestial Photonic Fabric HIGH (disclosed PO / end-2026 tape-out): **no-touch / not fired**. COLORZ 800 + Orion and Teralynx 10 appear as DCI coherent and packet-switch seats for Korea's dispersed-site and scale-out fabrics — different TAM bucket from memory-disaggregation Photonic Fabric.
- [[Theses/AVGO - Broadcom]] "indispensable substrate" networking insight: **supports**. Tomahawk as Optics-3 packet-switch bill, plus EML share in Optics-1, matches the piece's refusal to lump all optics into LITE/COHR. No AVGO Conviction Triggers.
- [[Theses/NVDA - Nvidia]]: **supports** full-stack DSX as the sovereignty irony — Korean operators cannot set optics procurement terms alone once the architecture is NVIDIA DSX with partner technologies. NVDA has no registered Conviction Triggers. The ConnectX-9 / NVLink 6 inclusion in the 27.5B KRW line is configuration colour, not a CUDA-moat falsifier.
- [[Theses/AAOI - Applied Optoelectronics]] (draft): Nov earnings + design-win watch is the piece's preferred module-side tell; Asia-Pacific revenue alone cannot be pinned to Korean volume.
- [[Theses/MU - Micron Technology]], [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]]: **peripheral**. No HBM board-meter, HBF, or NAND procurement claim. Memory-made-at-home means SK hynix HBM4 in this article's frame.

**Honest low-signal risk if misread:** treating "optics blank" as an automatic LITE/COHR volume print for Korea, or as a bear on 000660 HBM. PhotonCap's own base case is foreign vendors take the bill; the open question is layer split and queue position, not whether Korea somehow skips interconnect.

## Source Excerpts

> "Every announcement names an accelerator and a memory company, but not one line says who supplies the optical interconnect that links rack to rack."

> "A supply contract, in-house production, and domestic sourcing of core parts are three different things."

> "27.5 billion KRW isn't a GPU and CPU price but a price that includes networking equipment, cooling systems and storage."

> "In March NVIDIA put 2 billion dollars each into Coherent and Lumentum and locked in multiyear purchase commitments… What these commitments show is who grabbed access to optical component capacity first. But whether a Korean project stands in the position of competing with that volume, or receives that volume through NVIDIA and OEM systems, appears in neither announcement."

> "When using the word sovereignty, I think it's better to count how many layers it actually covers. Count now, and the layer where Korea holds parts, production and certification is one."

> "And the moment that one layer becomes two, this piece has to be rewritten."
