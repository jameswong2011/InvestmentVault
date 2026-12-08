---
date: 2026-12-01
tags: [research, Semiconductor Foundries, Optical Networking & Photonics, OSAT - Outsourced Semiconductor Assembly & Test, GFS, MRVL, TSM, TSEM, SOI, AMD, NVDA, silicon-photonics, CPO, SiGe, FD-SOI, RF-SOI, interposer, CoWoS, physical-AI, wafer-ASP]
sector: 'Semiconductor Foundries'
ticker: GFS
source: 'https://www.damnang.com/p/globalfoundries-why-you-should-pay'
source_type: deep-dive
publication: 'Damnang (Substack)'
title: 'GlobalFoundries: why you should pay attention to this company again'
published: '2026-12-01 (US date; email 2026-12-02T00:12:57Z, Gmail 1a23418f958925b4)'
source_words_basis: '5,480 words: full paid post as emailed, article body only (TL;DR, contents, disclaimer and all sections; excludes header lines, the web-view link, the subscribe line and the unsubscribe footer; figures are not in the text)'
---

# GlobalFoundries: Why You Should Pay Attention to This Company Again (Damnang)

*Damnang deep-dive (paid post), published 2026-12-01. The post walks through GlobalFoundries' (GF, ticker GFS) five specialty technologies, compares each with TSMC and Tower, then builds a 2027–28 earnings model around wafer average selling price (ASP). The author's standard disclaimer applies (information only, NFA/DYOR). In this note, **Damnang** marks the author's claims, "field" marks what he says he heard from industry contacts (unverified, single source), and **[VB read]** marks this vault's own inference. There is no GFS thesis in the vault. Related theses: [[Theses/MRVL - Marvell Technology]] (held), [[Theses/NVDA - Nvidia]] (held), [[Theses/TSM - Taiwan Semiconductor]], [[Theses/TSEM - Tower Semiconductor]], [[Theses/SOI - Soitec]], [[Theses/AMD - Advanced Micro Devices]]. Sectors: [[Sectors/Semiconductor Foundries]], [[Sectors/Optical Networking & Photonics]], [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]]. Prior GF notes: [[Research/2026-09-21 - MRVL - GF SiGe Burlington Optical Capacity Expand - news]], [[Research/2026-10-10 - NVDA 000660 AMAT LRCX KLAC - GF TSMC 2B CoWoS Interposer Malta 1H28 - news]], [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]. Same author on CPO: [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]].*

## Thesis Delta

**Consensus:** GF is a legacy-node foundry tied to smartphones and cars, with flat pricing and Chinese mature-node capacity hanging over it. At the 1 Dec close of $40.49 the stock trades at roughly 22× 2027 EPS *if wafer prices stay flat*, which is about the old year-end multiple. In other words, the market is pricing no 2027 ASP gain. **This source implies** GF has quietly become a data-center supplier at the margin. Data center and communications (DC&C) is only 17% of 2026 revenue but supplies more than 90% of the year's growth, and SiGe and silicon photonics capacity is booked through 2027. GF guides about +10% wafer ASP (price plus mix) for 2027. Even half of that ($2.28 EPS) puts the stock at 17.8×, the bottom of its 2022–25 range. The author's edge claim is narrow and time-boxed: the mispricing is **2027 earnings**, not the 2028 margin target. In 2028 rising depreciation eats about 70% of the price effect, and UMC and Tower add capacity.

**What this changes for the book:** no GFS thesis exists, so the question this raises is whether GF deserves one as the "non-TSMC" photonics and SiGe foundry. For [[Theses/MRVL - Marvell Technology]] it confirms GF as a long-standing SiGe partner (more than 10 years, plus the September 2026 capacity-expansion deal). That makes GF's booked-through-2027 capacity a supply constraint on Marvell's optical ramp, and a constraint Marvell has paid to relieve. For [[Theses/NVDA - Nvidia]] the source restates that NVIDIA's CPO switch and optical engine sit at TSMC. GF's CPO opportunity therefore lies *outside* NVIDIA, with AMD the nearest candidate (field read, not confirmed). For [[Theses/TSM - Taiwan Semiconductor]] it frames the $2B GF interposer deal as TSMC outsourcing US-based CoWoS interposer to protect margin. Conviction-trigger touches: flag only, nothing fires. Candidate mental-model hooks for `/sync` to test against the Mental Models files (not read on this box): a qualification gate (GF's interposer revenue only starts after it passes TSMC's quality certification, and GF's 200G modulator is still in qualification) and capex/depreciation lag (2027 capex of about $4B rolls into a 2028 depreciation step-up that offsets price).

## Summary

Damnang opens with what he hears from people in the field. GF comes up often, especially in optics, where some products have moved from TSMC to GF and more designs now target GF from the first tape-out. The Q3 print (4 Nov) supports this: DC&C revenue rose 81% YoY. His framing is that GF chose a different path in 2018, when it stopped 7nm development. Instead of chasing leading-edge logic it put money into fixed-purpose processes. Five specialty platforms came out of that: RF-SOI, FDX (FD-SOI), silicon photonics, SiGe, and interposer/3D packaging. Three of the five run on SOI wafers, a capability GF inherited from AMD (its 2009 spin-out parent) and IBM (whose chip business GF bought in 2015). Soitec supplied about 71% of GF's 2025 SOI wafer purchases by value. Of Soitec's seven SOI wafer types, GF's business overlaps exactly three: RF-SOI, FD-SOI and Photonics-SOI.

The technology argument is that GF's lead is in **integration and production history, not raw speed**. In silicon photonics GF is the only foundry among itself, TSMC and Tower that publicly offers a *monolithic* process on 300mm wafers, with optical parts and 45nm electrical circuits on one die (inherited from IBM, run at Malta). That removes the chip-to-chip link and saves area and power. Lightmatter built an optical transmitter and receiver in 0.006mm² on it. In CPO, GF's SCALE optical engine (May 2026) stacks a separate electrical die on the photonic die through copper pillars and leads on wavelength count (a 16-colour bidirectional demo, beyond the 2026 OCI standard). Damnang concedes that TSMC is ahead where it counts for revenue today. TSMC has the only known CPO mass-production customer (NVIDIA, shipping since June 2026), sub-10µm hybrid bonding versus GF's 45µm pitch, and 200G-per-lane rings versus GF's verified 50G/100G. Engineers tell him GF still has better optical quality (lower loss). That matters more as more wavelengths pass through more rings. But quality alone will not win NVIDIA, which does both switch and optical engine at TSMC. So GF's CPO path runs through AI-chip and optical-module companies outside NVIDIA, and AMD is the most likely. AMD bought Enosemi (photonic IP built on GF), invested in Ayar Labs (a GF-process user) in March 2026, and MI500 in 2027 supports optical connection. In SiGe, Tower publishes a higher fmax (450GHz versus GF's 410GHz on 9HP+). GF's advantage is a long volume history at the IBM-inherited Vermont 200mm fab (automotive grade, more than 10 years with Marvell) and having SiGe and photonics under one roof. In interposers, GF won a 5-year, $2B TSMC contract (announced 8 Oct) without leading-edge logic, because an interposer is wiring, TSVs and capacitors made on mature tools.

On **physical AI**, he argues 22FDX's features (0.4V operation, body bias, automotive eMRAM, easy RF/analog integration) suit robot and car sensors, radar, real-time control and wireless chips. FDX Fusion (revealed 9 Oct) extends the platform without EUV and targets near-N7 power/performance. It was backed by IP purchases (MIPS RISC-V, announced July 2025; Synopsys' ARC processor IP, closed June 2026). First customer production in Dresden is 2028 and volume production 2030, so it is not a 2027 earnings driver.

The **valuation argument** rests on one variable. Wafer ASP drives 2027 EPS more than anything else in his model. Q3 ASP rose about 5% YoY, the first YoY increase since 2023, after revenue per wafer fell 4.9% in 2024 and 8.9% in 2025. GF guides about +10% in 2027 (price plus mix, with mix the bigger gross-margin lever), and UMC guides similarly. He believes more than +5% is likely: Q3 was already about +5%, the 1H26 price rise annualises in 2027, high-ASP SiGe and photonics grow as a share of wafers, and Tower says its BCD ASP is up 20% in 2027. The first hard check is contract liabilities in the February 2027 Q4 print, since prepayment contracts are mostly signed between Q4 and early 2027. The downside sits in 2028. Net capex of about $4B in 2027 lifts depreciation from $1.27B to $1.85B, cutting most of the price gain. Reaching the Q4 2028 40% gross-margin target needs another roughly 10% price increase in 2028, which he doubts while UMC and Tower add capacity. He also flags overhang: Mubadala holds about 73% and sold at the May peak, and the US government's shares are registered for resale. His conclusion is that GF's value is a **2027 earnings-revision story**. CPO, interposer and FDX Fusion reach the financials only after 2028.

## Framework / Mental Model

**Damnang's "SOI map" for reading a specialty foundry.** Classify each process by the wafer it sits on and the physical problem the wafer solves. That tells you where the moat is (material and know-how) and where the competition is (speed specs).

| GF platform | Wafer (per source) | Physical point | End markets | Where GF is stronger / weaker |
|---|---|---|---|---|
| RF-SOI (9SW, 4th gen, Singapore 300mm) | RF-SOI: high-resistivity handle + trap-rich layer | Stops RF signal leaking into the substrate and distorting | Smartphone switches, antenna tuners | Up to 85% of premium phones (GF claim); exposed to the handset cycle |
| FDX / 22FDX → FDX Fusion | FD-SOI: ~10nm silicon on ~20nm oxide | Low leakage; body bias trades speed for power on the fly | Wearables, BT/IoT, car radar (Bosch, Arbe), physical AI | Cheap (28nm-planar cost, ~50% fewer litho layers than FinFET); low density until Fusion |
| Silicon photonics (45nm monolithic, Malta 300mm; AMF 200mm) | Modified Photonics-SOI: ~160nm optical Si, <100nm transistor Si, thick oxide | One die holds optics plus driver/TIA; thick oxide stops light leaking to the substrate | Pluggable optical modules, CPO | Only public 300mm monolithic offer; behind TSMC on bond pitch, lane speed and CPO volume |
| SiGe (9HP+, Vermont 200mm) | Bulk with graded SiGe base | Graded Ge builds a field that speeds electrons; withstands >2V swings | TIA/driver for MZM optical modules | Long volume and automotive history; fmax below Tower |
| Interposer / 3D (Malta; SLATE) | Mature-node silicon | Fine wiring, TSVs, built-in capacitors; no leading-edge transistors needed | CoWoS-type GPU + HBM packages; RF area cut | TSMC contract; revenue gated by TSMC qualification |

**Method:** for each platform ask (1) whether the advantage is in the material or process know-how, which is durable, or in a headline spec such as GHz or lane speed, which a bigger foundry can catch; (2) whether a volume customer is named; and (3) when the revenue lands. Applied here, photonics integration and SiGe production history are know-how edges. CPO lane speed and bond pitch are spec gaps where TSMC leads. Interposer and FDX Fusion revenue lands in 2028 or later.

**The three-path EPS test (how to value a foundry ASP upcycle).** Run 2027 EPS at the company's ASP guide, at half of it, and at flat. Compare each implied P/E with the stock's own year-end multiple range over the last cycle. If today's price already equals the old multiple on the *flat* path, the upcycle is not priced. Then stress the following year with depreciation, because net capex turns into fixed cost whatever prepayments funded it.

## Evidence

**Revenue mix and growth**

| Item | Figure | Tag |
|---|---|---|
| GF 2026 revenue | about $7.32B | [1×: Damnang] |
| 2026 mix | Smartphone 32%, auto 21%, IoT 18%, tech services ~11%, DC&C 17% | [1×: Damnang] |
| 2026 revenue growth | about +8%, about +$530M | [1×: Damnang] |
| DC&C share of 2026 growth | about $490M of $530M (>90%) | [1×: Damnang] |
| DC&C YoY growth by quarter, 2026 | Q1 +32%, Q2 +62%, Q3 +81% | [1×: Damnang] |
| Q3 DC&C YoY change vs smartphone | +$141M vs −$141M | [1×: Damnang] |
| Q3 total revenue | $1.899B, +12.5% YoY | [1×: Damnang] |
| Q3 smartphone revenue | −19% YoY (memory supply shortage) | [1×: Damnang] |
| Implied Q4 DC&C revenue (guide midpoint) | about $410M, about 20% of revenue | [1×: Damnang est.] |
| SiGe and silicon photonics capacity | fully booked until 2027 | [1×: Damnang] |
| Silicon photonics revenue 2026 | about $500M; target $1B annualised by end-2027 | [1×: Damnang citing GF] |

**Technology specifications**

| Item | Figure | Tag |
|---|---|---|
| Soitec share of GF 2025 SOI wafer purchases (by $) | about 71% | [1×: Damnang citing GF annual report] |
| Soitec SOI wafer types / GF overlap | 7 / 3 | [1×: Damnang] |
| RF-SOI share of premium smartphones | up to 85% | [1×: Damnang citing GF] |
| FD-SOI silicon / oxide thickness | about 10nm / about 20nm | [1×: Damnang] |
| 22FDX litho layers vs FinFET; cost | close to 50% fewer; similar to 28nm planar | [1×: Damnang citing GF] |
| 22FDX operating voltage | 0.4V | [1×: Damnang] |
| FDX Fusion vs TSMC N7 (with body bias) | −5% power at same speed, or +4% speed at same power | [1×: Damnang citing GF] |
| FDX Fusion density | 2.2× 22FDX; about 61% of N7 transistor density | [1×: Damnang citing GF] |
| FDX Fusion schedule | first customer production 2028 (Dresden); volume 2030 | [1×: Damnang] |
| Photonics-SOI (Soitec) silicon / oxide | 220 or 340nm / 2–3µm (100–150× FD-SOI) | [1×: Damnang] |
| GF 45nm SiPh optical / transistor silicon | about 160nm / under 100nm | [1×: Damnang] |
| 45RFSOI buried oxide | under 200nm | [1×: Damnang] |
| Lightmatter TX+RX area on GF process | 0.006mm² | [1×: Damnang] |
| GF 45nm transistor gain bandwidth | over 300GHz (module signals tens of GHz) | [1×: Damnang citing GF] |
| AMF acquisition (Nov 2025) | 200mm SiPh line, about 300 customers | [1×: Damnang] |
| SCALE WDM demo | 16 colours per fiber, bidirectional | [1×: Damnang citing GF] |
| Hybrid bond pitch, TSMC vs GF | under 10µm vs 45µm | [1×: Damnang] |
| Ring modulator lane speed, TSMC vs GF | 200G vs 50G/100G verified (GF 200G module part in qualification) | [1×: Damnang] |
| TSMC multi-colour roadmap timing | 2029 | [1×: Damnang] |
| MZM drive swing / ring drive | over 2V / 1–1.5V | [1×: Damnang] |
| SiGe fmax, GF 9HP+ vs Tower | 410GHz vs 450GHz | [1×: Damnang] |
| GF–Marvell SiGe relationship | more than 10 years | [1×: Damnang] |
| Malta packaging-centre investment (Jan 2025) | $575M | [1×: Damnang] |
| SLATE area reduction (first qual on 9SW, June 2026) | up to 45% | [1×: Damnang citing GF] |

**Interposer deal**

| Item | Figure | Tag |
|---|---|---|
| GF–TSMC interposer agreement (8 Oct 2026) | 5 years, $2B (about $400M a year) | [1×: Damnang; see 2026-10-10 note] |
| As share of GF 2025 revenue | 5.9% | [1×: Damnang] |
| Mass production | 1H28, Malta | [1×: Damnang] |
| Gross margin of the business | above GF long-term target | [1×: Damnang] |
| Amkor Arizona packaging / TSMC Arizona packaging | early 2028 / reported 2029 | [1×: Damnang] |
| Overseas-fab drag on TSMC gross margin | 3–4 pts for several years | [1×: Damnang] |

**Pricing, balance sheet and model**

| Item | Figure | Tag |
|---|---|---|
| Q3 2026 wafer ASP YoY | about +5% (first YoY rise since 2023) | [1×: Damnang citing GF] |
| 2027 ASP guide (price + mix) | about +10%; UMC also about +10% | [1×: Damnang citing GF, UMC] |
| Revenue per wafer | 2024 −4.9%; 2025 −8.9% | [1×: Damnang] |
| 2025 revenue vs shipments | +0.6% vs +10.4% | [1×: Damnang] |
| 2026 wafer revenue; 10% uplift | about $6.48B; about $650M | [1×: Damnang est.] |
| Tower BCD 2027 ASP | +20% vs 2026 | [1×: Damnang citing Tower] |
| Contract liabilities | $1.23B end-2025 → $886M end-Sep 2026 | [1×: Damnang citing GF] |
| 2027 net capex | about $4B (~30% above 2022 peak; prepayments about one third) | [1×: Damnang] |
| Depreciation (model) | $1.27B 2026 → $1.85B 2028 | [1×: Damnang est.] |
| Model assumptions | ASP +10% 2027, +4% 2028; shipments +5% 2027, +7% 2028 | [1×: Damnang est.] |
| 2028 GM bridge | price +7.5 pts, depreciation −5.3 pts (~70% offset); 2028 GM 35.5% | [1×: Damnang est.] |
| ASP needed in 2028 for 40% Q4'28 GM target | about +10% | [1×: Damnang est.] |
| 2027 adj. EPS by path | guide $2.76 (+39% vs $1.98 2026); half $2.28; flat $1.81 | [1×: Damnang est.] |
| P/E at $40.49 (1 Dec close) | 14.7× / 17.8× / 22.4× | [1×: Damnang] |
| Year-end P/E range 2022–2025 | 17.3×–27.5× (2022 = 17.3×) | [1×: Damnang] |
| ~6% ASP case | EPS about $2.38; 17.0× | [1×: Damnang est.] |
| 2028 bear case (ASP −5%, flat shipments) | EPS $1.09 | [1×: Damnang est.] |
| Mubadala stake | about 73% (sold some at May peak) | [1×: Damnang] |
| Q4 guide gross margin (bar for Q1 guide) | 31.5% | [1×: Damnang citing GF] |

## Contradiction Check

**No GFS thesis exists: is this a thesis-creation candidate?** **[VB read]** The source makes a falsifiable, dated case. The test is whether 2027 ASP beats +5%, checked in February 2027 (contract liabilities above $886M, Q1 GM guide above 31.5%) and May 2027 (Q1 ASP growth above Q3's ~5%). The case is single-author, and the model is the author's own. It is a reasonable watchlist candidate, not a book change. Neither the brief nor the vault sets conviction here.

**[[Theses/MRVL - Marvell Technology]]: supportive on supply, adds a dependency.** The source confirms the >10-year GF SiGe relationship and the September 2026 capacity-expansion agreement ([[Research/2026-09-21 - MRVL - GF SiGe Burlington Optical Capacity Expand - news]]). It also says GF's SiGe and photonics capacity is booked through 2027. That bears on the thesis's optical-DSP/electro-optics growth assumptions (the §Key Non-consensus Insights / §Risks supply-side lines; `/sync` to confirm the exact section on the iMac). Marvell's TIA/driver supply depends on a sold-out foundry raising prices about 10% in 2027. That is good for Marvell's access, since it pre-reserved capacity, but a possible cost-of-goods headwind on optical components. The source does not quantify Marvell's cost impact. Flag only, no Conviction Trigger touched.

**[[Theses/NVDA - Nvidia]]: neutral to weakly confirming.** NVIDIA's CPO switch (shipping since June 2026) and its optical engine sit at TSMC. Damnang states that quality alone will not move NVIDIA to GF. This restates NVIDIA's TSMC-centred supply chain and does not challenge any NVDA thesis element. The interposer deal is indirectly relevant to US-based CoWoS capacity from 1H28 (cross-ref [[Research/2026-10-10 - NVDA 000660 AMAT LRCX KLAC - GF TSMC 2B CoWoS Interposer Malta 1H28 - news]]). Low-signal for the NVDA thesis.

**[[Theses/TSM - Taiwan Semiconductor]]: two-sided.** Supportive: TSMC leads in CPO volume, bond pitch and lane speed, and "only foundry with a known mass production customer". Mildly challenging: field reports of photonics designs moving *from TSMC to GF*, engineers rating GF optical quality higher, and GF leading TSMC's own multi-wavelength roadmap (2029) all chip at any thesis assumption that TSMC captures the photonics foundry layer by default (cf. [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]). The interposer outsourcing is read as TSMC protecting gross margin against the 3–4 pt overseas-fab drag. That bears on the thesis's margin-dilution risk line, and the source gives TSMC an offset. `/sync` should check whether the thesis §Risks overseas-margin item names a mitigation.

**[[Theses/TSEM - Tower Semiconductor]]: challenges any "Tower = the SiPh/SiGe alternative" framing.** The source says only GF publicly offers monolithic SiPh on 300mm among GF, TSMC and Tower. On SiGe it gives Tower the faster fmax (450 vs 410GHz). It names Tower as a 2028 capacity adder that caps GF pricing, and cites Tower's +20% 2027 BCD ASP. Net for TSEM: a speed edge in SiGe, a 2027 pricing tailwind, and a 2028 capacity add that is bearish for foundry pricing broadly. Cross-ref [[Research/2026-07-16 - UMC TSEM LITE PhotonCap SiPh Capacity InP Paradox - deep-dive]].

**[[Theses/SOI - Soitec]]: supportive on concentration, adds a data point.** About 71% of GF's 2025 SOI wafer purchases by value came from Soitec. GF's growth platforms (photonics and FDX Fusion) are SOI-based. One wrinkle: GF uses a *modified* photonics SOI stack (thicker optical layer and oxide), so whether Soitec's standard 220/340nm Photonics-SOI catalogue captures GF's 45nm SiPh volume is not established by the source.

**[[Theses/AMD - Advanced Micro Devices]]: speculative link.** The Enosemi acquisition, the Ayar Labs investment (March 2026) and MI500 optical support in 2027 point to GF as AMD's likeliest CPO foundry partner. The author says this is "not officially confirmed yet" and based on field stories. Treat it as unverified optionality, not evidence.

**What the source does not settle.** (a) The 2027 EPS paths are the author's own model. No consensus EPS is cited, so "not in the stock price" is inferred from the multiple, not shown against the Street. (b) Contract liabilities *fell* from $1.23B to $886M during 2026. The source treats a Q4 re-build as the signal but does not explain the drawdown. (c) The field claims (products moving TSMC → GF, GF optical quality better, AMD collaboration) are single-source. (d) Supply overhang from Mubadala (~73%) and the US government's registered shares is a real limit on upside that the valuation paths do not model. (e) Smartphone weakness from the memory shortage (Q3 −19%) could offset part of the 2027 price effect. The author names this but does not size it.

**The author's own checkpoints (his list):** mid-Feb 2027 Q4 print (contract liabilities above $886M; Q1 GM guide above 31.5%; 2027 capex and depreciation); early May 2027 Q1 print (ASP growth above about 5%); end-2027 silicon photonics at $1B annualised; 1H28 TSMC interposer mass production and qualification; 2028 Q4 gross margin against the 40% target.

## Source Excerpts

> "Data center and communications is only 17% of GF revenue in 2026, but from the $530M GF revenue grows this year, $490M comes from here, and Q3 growth was 81%."

> "Especially in case of optics side, I hear stories not rarely like some products moved from TSMC to GF, or rather more products start with GF as target from the first design."

> "Among GF, TSMC and Tower Semiconductor, the specialty foundry in Israel, only GF offers this way in public on 300mm wafer."

> "To be honest, in CPO TSMC is ahead now, because TSMC is the only foundry with a known mass production customer."

> "But it is hard to bring NVIDIA as customer only with quality, because NVIDIA makes both switch chip and optical engine at TSMC."

> "I see the TSMC interposer deal as TSMC building a supply chain which finishes CoWoS package inside the US."

> "The average price increase in 2027 and 2028 raises 2028 gross margin by 7.5 points, but the bigger depreciation takes away 5.3 points, offsetting about 70% of the price effect."

> "The stock price now is the level of putting the old multiple on 2027 earnings in case the average price stays flat."

> "If average price increase is confirmed in results, 2027 earnings get newly reflected in stock price, and if not confirmed, in 2028 margin drops first by depreciation increase. CPO, interposer and FDX Fusion, which have many news, get reflected in results after 2028."
