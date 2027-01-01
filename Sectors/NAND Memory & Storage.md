---
publish: true
date: 2026-12-09
tags: [sector, moc, semiconductors, NAND, flash, storage, memory]
status: active
sector: Semiconductors / Memory
---
> [!question] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *What realistically, if any, are the product level differences between each of the NAND vendors today. Both in terms of raw specs/$ and also reliability.*
>
> **Response:** Within western producers, raw spec deltas are <10% on PCIe 5.0 consumer SSDs and <5% on enterprise SSDs at the 245TB tier — all 5 hit identical UBER (<1×10⁻¹⁸) and DWPD targets. The meaningful differentiator is qualification track record, not specs: Samsung/Kioxia/SK Hynix have 15+ years of hyperscaler fleet failure data; SanDisk has <3 years post-spinoff; YMTC has zero western enterprise data. YMTC offers 30–35% Cost/TB discount on consumer but with half the endurance and zero enterprise penetration. See §Product-Level Analysis → Per-Vendor Specs/$ and Reliability Matrix.

> [!question] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *What are the yield and production cost delta across each of the players in this industry. Are there clear winners and losers.*
>
> **Response:** Cost-per-bit deltas are material (~25% spread from low to high) but masked by reporting opacity. Clear winner: Flash Ventures JV (Kioxia + SanDisk) at $0.060–0.065/GB via shared capex and CBA architecture density. Subsidy-distorted "winner": YMTC at apparent $0.055–0.062/GB but unsustainable without state subsidies and dragged by 75–80% yields vs 85–92% for incumbents. Clear loser: Micron NAND at $0.072–0.077/GB — sub-scale, no JV partner, residual to its HBM-focused capital allocation. See §Competitive Dynamics → Yield and Production Cost Differential.

# NAND Memory & Storage

## Active Theses
- [[Theses/SNDK - SanDisk]]: Pure-play NAND, HBF inventor, AI storage supercycle (conviction: medium)
- [[Theses/285A - Kioxia]]: NAND pioneer, BiCS/CBA architecture leader, Flash Ventures JV (conviction: medium)

## Key Industry Questions

- **Chinese NAND disruption** *(status: base case confirmed, enterprise gap widening)*: YMTC launched PC550 (first PCIe 5.0 SSD, Xtacking 4.0, Mar 2026) targeting AI PCs and commercial clients, not enterprise. Phase III fast-tracked to H2 2026 (1 year ahead), two additional fabs planned (total ~400K WSPM at full scale). Pentagon briefly removed YMTC from 1260H list (Feb 2026, then withdrawn); Entity List remains the binding constraint. Enterprise product gap now **16x**: western producers ship 245TB PCIe 5.0 SSDs vs YMTC's 15.36TB PCIe 4.0. YMTC is a confirmed consumer price disruptor; enterprise barrier is widening, not narrowing. See [[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]]. By December 2026 the volume side of the question has moved faster than the enterprise side, since YMTC ranked #3 in Q2 2026 NAND shipments at ~14% (Counterpoint) and 38.5% of China (Omdia) while still sitting outside TrendForce's revenue top five, Fab 4 is planned at 60–70% domestic tools, a ~33B yuan STAR Market IPO is targeted for early 2027, and Samsung and SK hynix have both reportedly licensed parts of Xtacking (Nikkei), so the threat is now a financed 2027–28 consumer and China-eSSD supply pool rather than a qualification breach in western hyperscalers ([[Research/2026-10-15 - SNDK 285A - YMTC Q2 2026 Third Global NAND Shipments Counterpoint - news]], [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]]).
- **HBF as a new memory tier** *(status: probability increasing, sample window slipped)*: first SanDisk HBF memory die taped out; **customer samples moved to 2027** (H2 2026 sample window has slipped) [1×: Asymmetrical Bets / IR]. META joined the consortium (with SKHY / GOOG / Tencent). SK Hynix H3 simulation (8x HBM3E + 8x HBF + B200 GPU): 2.69x perf/watt, 18.8x batch, 32→2 GPU reduction; Samsung confirmed researching since early 2020s + actively securing patents; Kioxia GP Series (10M+ IOPS flash module) announced at GTC 2026; OCP standardization workstream launched. SNDK FY30 model still has **$0 HBF revenue**: free upside, not a loaded estimate. Key risk: NVIDIA Rubin (shipping from H2 2026; Google Cloud's A5X Vera Rubin NVL72 went GA in November with planned tiered KV-cache offload beyond HBM, none of it via HBF) does not natively support HBF; ICMS/GIDS is the route-around; first GPU integration likely late 2027/early 2028. Write endurance (~100K cycles) limits Gen1 to read-intensive workloads. Not the next Optane: NAND-based scalability, multi-vendor OCP standard, and concrete $/inference ROI differentiate from Optane's proprietary, unscalable, vague-value-prop failure. See [[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]].
- **Product differentiation at scale** *(status: five durable moats identified; roadmap dates updated 2026-12-03)*: Samsung V10 BV-NAND (400+ layers, ~58% denser than V9) was unveiled at FMS in August 2026 with YMTC hybrid bonding IP, the first external technology dependency, but volume status is contested, with one July report having it in mass production for NVIDIA and TrendForce placing V10 eSSDs in early 2027 ([TrendForce](https://www.trendforce.com/news/2026/08/05/news-samsung-unveils-industry-first-400-layer-v10-bv-nand-memory-density-up-58-vs-v9/)); Micron's 245TB 6600 ION has shipped since May 2026 and its G11 400+ layer node is guided to 2H27. SK Hynix/Solidigm 321L QLC in mass production, 51% QLC market, 244TB SSD on track. Kioxia BiCS10 (332L) expedited to 2026: **59% density increase to 29 Gb/mm²**, 4μs latency improvement, 29% power reduction; CBA now quantifiably superior. Micron: PCIe 6.0 SSD first-mover (28 GB/s), 245TB 6600 ION in H1 2026 qual. Real moats: Samsung vertical integration (eroding via YMTC IP dependency), SK Hynix QLC+HBM diversification, Kioxia CBA density+die-supply, Micron IO speed, SanDisk HBF invention. See [[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]].

- **Has the NAND price level peaked, or only its rate of change?** *(status: second derivative peaked 2026-11-01; contract decline dated to Q1–Q2 2027 by TrendForce, 2026-12-03)*: Kioxia's Oct–Dec guide is flat in yen (+0.8% revenue, +0.0% OP) but mostly on FX (¥161→¥157, ≈ −¥55B OP) and data-center shipments slipping into Jan–Mar; like-for-like ASP rose low-30% in Jul–Sep vs mid-20% mix-inclusive, and TrendForce had Q4 contracts +15–20% ([[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]). SanDisk guided GM flat at ~85% and fell 13.5% on a beat ([[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]). Falsifiers: Kioxia Oct–Dec like-for-like ASP, the Jan–Mar shipment rebound, any LTA price-term disclosure; demand-side, SanDisk Edge vs Consumer (−29% QoQ) and Intel's PC units −12%/−10% ([[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]). Three weeks later the rate-of-change answer arrived from the contract side: TrendForce cut Q4 2026 contracts to +8–13%, has Q1 2027 at 0 to −5% with every product category declining from Q2 2027, and puts 2027 bit supply growth at 25–30%, ahead of demand ([TrendForce, 19 Nov 2026](https://www.trendforce.com/presscenter/news/20261119-13314.html)), so the open question is no longer whether the level peaks but how much of the decline the contracted pool (SanDisk NBM floors, Kioxia's 2027 allocation, Apple's +$33B purchase obligations) can keep away from the uncontracted client, China and channel pool (see Investor Heuristics #8–#11).

---

## Industry History

### Origins and Consolidation (1987–2017)

Toshiba invented NAND flash in 1987. The technology spawned an industry that peaked at ~12 competitors in the 2000s and consolidated to 6 by 2020 through relentless capital intensity and cyclical margin destruction.

| Period | Key Event | Structural Impact |
|:-------|:----------|:------------------|
| 1987 | Toshiba invents NAND flash | Created the category |
| 2000s | Samsung enters aggressively, passes Toshiba in revenue | Established the "Samsung countercyclical investment" playbook: invest during downturns, bankrupt weaker players |
| 2006 | Intel + Micron form IM Flash JV | Scale economics force JV structures |
| 2009 | Elpida bankruptcy (DRAM, but froze memory investment appetite broadly) | Accelerated consolidation mentality |
| 2013–14 | Transition to 3D NAND begins (Samsung V-NAND 1st) | Samsung's 18-month head start in 3D crystallized its #1 position |
| 2016 | Toshiba accounting scandal → fire sale of memory unit | Created Kioxia (via Bain-led consortium) and structural governance overhang |
| 2017 | WDC/SanDisk JV partner structure formalized | Flash Ventures JV extended, creating the unique cost-plus wafer supply model |

### The Modern Era (2018–2026)

| Period | Key Event | Structural Impact |
|:-------|:----------|:------------------|
| 2018–19 | Worst NAND downcycle: prices fell 50%+, all players posted losses | Forced capex discipline that persists today |
| 2020 | YMTC achieves 128-layer Xtacking 2.0 | First Chinese NAND competitive at trailing edge |
| 2021 | SK Hynix acquires Intel NAND/SSD (→ Solidigm) for $9B | SK Group became #2 in NAND + gained QLC enterprise SSD leadership |
| 2022 | YMTC placed on US Entity List; US bans tool exports >128 layers to China | Created a bifurcated NAND equipment market; YMTC pivoted to domestic tooling |
| 2023–24 | Severe NAND downcycle: Samsung, Kioxia post operating losses | All producers cut wafer starts 20–30%; set stage for current supply deficit |
| 2025 Feb | WDC completes SanDisk spin-off → SanDisk trades as pure-play NAND | First NAND pure-play since Spansion; stock +3,271% in 14 months (at April 2026; share basis since flagged as unreconciled in the SNDK thesis) |
| 2025 Aug | SanDisk + SK Hynix announce HBF MOU | Created the HBF category with standardization backing |
| 2025 Dec | Kioxia IPOs at ¥1,455 → rises to ¥35,950 (Apr 2026) | Second pure-play NAND equity; market cap ~¥17T ($107B) |
| 2026 Feb | SK Hynix + SanDisk kick off OCP HBF standardization | Industry-wide HBF specification effort launched |
| 2026 Apr | SanDisk accelerates HBF pilot line 6 months ahead | Japan-based production, prototype engagement with materials/components/equipment ecosystem |
| 2026 Q2 | Top-five NAND revenue +77% QoQ to $68.9B; Micron passes Kioxia and SanDisk to #3 | Peak-velocity quarter; SanDisk's share fell 13.9% → 11.4% on the slowest growth in the top five (TrendForce) |
| 2026 Aug | SanDisk Investor Day: NBM book $93.9B at floor prices, 10 agreements / 8 customers; HBF customer samples moved to 2027; Samsung unveils 400+ layer V10 at FMS | Contract structure becomes the margin debate; HBF sample window slips |
| 2026 Nov | TrendForce cuts Q4 contracts to +8–13% and calls Q1 2027 flat to −5%; consumer spot −20% in a month; SNDK −12.5% on 20 Nov | First product repriced in this upcycle is NAND, not DRAM |

**The defining structural feature of NAND history is cyclicality-driven consolidation.** From ~12 producers to 6 (7 including YMTC) in two decades. Each downcycle killed or merged the weakest player. The current upcycle is the first where structural supply constraints (HBM capacity diversion, no greenfield NAND fabs until Micron's Singapore NAND fab in H2 2028, SK hynix M17 in Cheongju from December 2028 and Samsung P5 Phase 2 around mid-2028) may extend pricing power beyond historical precedent, although by December 2026 the counter-evidence is that layer migration and brownfield conversion inside existing shells (Samsung Xi'an to 50–60K wpm of V9 by November 2027, SK hynix Dalian 192L to 240L+, YMTC Phase III) deliver 25–30% bit growth in 2027 without a single new greenfield fab, which is the variable the 'no new fabs until 2028' framing understated.

---

## Memory Cycle Mechanics

The current cycle is the first NAND supercycle where peak-margin profits are NOT being recycled into next-cycle capacity. Understanding why requires decomposing the four-stage capital feedback loop that has governed every prior NAND cycle. Cross-reference [[Sectors/DRAM & HBM Memory]] for the parallel DRAM cycle framework; the two diverge in this cycle for the first time in the industry's history.

### Cycle Anatomy

| Stage | Mechanism | Lag to next stage | State at April 2026 | State at December 2026 |
|:------|:----------|:-------------------|:--------------|:--------------|
| 1. Capex commitment | Producer board approves wafer/layer additions | 12–18 mo (brownfield), 24–36 mo (greenfield) | Underinvested: Samsung NAND capex flat at ~$2B; no greenfield until H2 2028 | Re-entry signals without POs at scale: Samsung P5 Phase 2 V10 line (~mid-2028), SK hynix M17 Cheongju NAND (Dec 2028), Kioxia K3 (FY2029), Solidigm’s proposed $45B New York NAND complex subsequently dropped, not included in capacity; Morgan Stanley cut 2027 NAND WFE |
| 2. Bit supply growth | Layer adds + new wafers ramp | 1–2 quarters to ASP impact | 15–17% YoY vs 20–22% demand growth (deficit widening) | 2027E supply +25–30% (TrendForce) vs demand +23% (Morgan Stanley), driven by conversions not greenfield |
| 3. Contract ASP reset | LTAs renegotiate, spot reprices | 1–2 quarter lag to margins | Q2 2026: +70–75% QoQ spot, +30–40% QoQ LTA | Q4 2026 +8–13%, Q1 2027E 0 to −5%; consumer spot −20%+ in a month (Nov 2026) |
| 4. Margin realization | Operating leverage flows through | Feeds Stage 1 within 1–3 quarters | Peak GMs (50–65%); historically funded next Stage 1; broken this cycle | GMs far above the April frame: SanDisk ~85% GM (Sep quarter, guided flat), Kioxia 80.4% OPM (Jul–Sep); plateau, not yet rollover |

**The historical reflexive loop**: Stage 4 peak profits funded Stage 1 next-cycle capex, creating Stage 2 oversupply 12–24 months later that crashed Stage 3 ASPs. Every prior NAND cycle ended this way (2008, 2012, 2015, 2018, 2023).

**This cycle's broken feedback**: Samsung is allocating 90%+ of $73.2B capex to DRAM/HBM/foundry, leaving NAND structurally underinvested despite peak margins. HBM diversion replaces the historical reflexive overinvestment risk with a structural underinvestment trap. Our April projection of an industry deficit through 2028 no longer holds on the supply side rather than the demand side, since the peak margins were not recycled into greenfield fabs as the template predicted but were recycled into cheaper per-bit routes (layer migration at Xi'an and Dalian, YMTC's Phase III, Samsung's P5 Phase 2 re-entry) that arrive inside 12 months, and it is these, together with Chinese CSP eSSD order cuts and phone/PC unit declines, that TrendForce and Morgan Stanley use to move NAND into surplus during 2027 while HPE and Samsung still describe constraints into 2028.

### NAND vs DRAM Cycle Structure

| Dimension | NAND | DRAM |
|:----------|:-----|:-----|
| Bit growth driver | Layer count (vertical scaling) | Lithography node (horizontal scaling) |
| Capex per incremental bit | Lower (reuse fab shell, add layers) | Higher (new tooling per node) |
| Cycle amplitude | Higher (50%+ ASP swings) | Moderate (3-player oligopoly) |
| Producer count | 6 (incl. YMTC) | 3 (Samsung, SK Hynix, Micron) |
| Peak inventory weeks | 4–6 | 8–12 |
| HBM diversion option | None | Yes: 60%+ GM substitute for DRAM capacity |

NAND has historically shown poorer pricing discipline than DRAM. The current cycle inverts this: the DRAM oligopoly's HBM diversion creates a positive externality for NAND by absorbing the diversified players' incremental investment.

### LTA vs Spot Pricing Asymmetry

LTAs (Long-Term Agreements) cover ~60–70% of enterprise NAND volume; spot covers 30–40% plus all consumer/channel.

| Volume bucket | Q2 2026 ASP move | Coverage |
|:--------------|:------------------|:---------|
| Spot (1Tb TLC die, 30TB SSD) | +70–75% QoQ | 30–40% enterprise + 100% consumer/channel |
| LTA (annual reset, quarterly true-up) | +30–40% QoQ | 60–70% enterprise |
| Blended realized ASP | +50–60% QoQ | Producer-mix dependent |

The 2027 LTA cycle (Q3–Q4 2026) was framed in April as the next critical pricing inflection, and it has now largely closed with volume locked and price left open: Kioxia has 2027 essentially allocated and more than half of 2028 under LTA but with undisclosed price terms and no bands or deposits, SanDisk's NBM covers ~half of FY27 bits at floor prices, KB estimates Samsung booked ~80% of 2027 memory output including conventional NAND, and Apple added $33B of purchase obligations, yet TrendForce still has blended contracts turning down in Q1 2027, which says the LTAs fixed allocation far more firmly than they fixed 2026-level pricing.

### Capacity Addition Lead Times

| Path | Lead time | 2026–2027 contribution | 2028 contribution |
|:-----|:----------|:------------------------|:-------------------|
| Layer-count upgrade (existing fab) | 6–12 mo | +10–15% bit growth | +10–15% bit growth |
| Brownfield expansion (existing shell) | 12–18 mo | Modest (Phase III YMTC, Kioxia K2) | Material |
| Greenfield (new fab construction) | 24–36 mo | Zero | Micron Fab 10B (H2 2028) |
| Mothballed line restart | 6–9 mo | ~5–10K WSPM industry-wide | Limited |

Even if every western producer announced new greenfield capex today, no new bits hit the market before late 2028. The supply mathematics are deterministic, not forecasted.

---
- **Goldman's 2028 NAND roll-over vs HPE's 2H28 constraint call (added 2026-11-25):** Goldman's HBM-led PT cuts rest on conventional DRAM and NAND prices rolling over in 2028; NAND has no HBM offset, so the read-across is sharpest here. HPE says NAND constraints last through at least 2H28 [1×: Goldman via Semi Doped; 1×: HPE via Semi Doped] ([[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]).

## Competitive Dynamics

9 December 2026. The first reversal is upstream: [TrendForce’s November wafer survey](https://www.trendforce.com/research/download/RP261130ZI) reported contract declines across its NAND wafer lines, with mid-capacity TLC hit hardest given limited exposure to enterprise SSDs. A raw wafer sold to a module maker with excess inventory clears in a different market from a qualified enterprise drive with an approved controller, firmware and service commitment; the former can fall before the latter reprices.

### Market Share (Q2 2026 Revenue)

| Rank | Company | Q2 2026 revenue ($B) | Q2 2026 share | QoQ growth | Q3 2025 share (rank) | Enterprise SSD share (est., April 2026) | Key Advantage |
|:-----|:--------|:-------------|:----------|:-----------|:---------------------|:---------------------|:--------------|
| 1 | Samsung | 23.06 | 29.3% (from 31.6% in Q1) | +70.7% | 32.3% (#1) | ~35% | Vertical integration (fab + controller + firmware + SSD), V-NAND scale |
| 2 | SK Group (Hynix + Solidigm) | 14.27 | ~18% [derived] | +89.5% | 19.3% (#2) | ~30% | QLC enterprise leadership (51% QLC market), Solidigm Intel NAND heritage |
| 3 | Micron | 11.85 | 15.1% (from 13.9%) | +99.2% | 13.0% (#4) | ~16% | Fastest IO speed, 245TB 6600 ION shipping, HBM cross-sell |
| 4 | Kioxia | 10.72 | 13.6% | +79.9% | 15.3% (#3) | ~14% | CBA architecture density, Flash Ventures JV capital efficiency, LC9 product |
| 5 | SanDisk | 8.97 | 11.4% (from 13.9%) | +50.7% | 12.4% (#5) | ~4% | HBF inventor, consumer brand, Flash Ventures cost-plus wafer access |
| 6 | YMTC | Outside top five | — | — | ~13%* | <1% (est.) | Price advantage (>15% vs peers), Xtacking architecture, domestic China; #3 by Q2 2026 shipments at ~14% (Counterpoint) |

Source: TrendForce 2Q26 ranking ([press release, 18 Aug 2026](https://www.trendforce.com/presscenter/news/20260818-13186.html)); top five combined $68.87B, +77% QoQ. SK Group share derived from its revenue against the ~$78.7B market implied by Samsung's 29.3%. *YMTC Q3 2025 share is based on shipment volume (Digitimes), not revenue share; the persistent gap between YMTC's shipment rank and its revenue rank is the ASP-mix discount of a consumer-weighted producer.

The Q3 2025 to Q2 2026 reshuffle tracks mix rather than capacity: Micron, with DC SSD at more than two-thirds of NAND, grew fastest and moved from #4 to #3, while SanDisk, the most consumer-weighted of the five, grew slowest and lost 2.5 points of share in a single quarter, which is the share-table expression of the same two-speed market (eSSD bits +80% YoY against shrinking client and phone units) that is now driving the 2027 contract turn.

> [!question] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *What are YMTC's challenges in growing their market share including issues with yield. Who is most vulnerable from YMTC's growth, presumably Sandisk since overlap in consumer is meaningful.*
>
> **Response:** YMTC faces 5 structural challenges (yield gap, equipment ecosystem, enterprise qualification, layer-count ceiling, talent ceiling) — yield and qualification are the binding constraints. Vulnerability hierarchy: SanDisk (highest, 86% Edge/Consumer) > Micron-Crucial > Samsung > Kioxia > SK Hynix/Solidigm (lowest). Counter-intuitive insight: YMTC growth is more bullish for Kioxia than SanDisk despite the JV — Kioxia's die-supply model bypasses retail entirely while SanDisk's consumer brand directly competes. See §Chinese NAND → YMTC Scaling Challenges and Vulnerability Mapping.
### Structural Competitive Advantages by Player

**Samsung**: The only fully vertically integrated player: NAND die fabrication + SSD controller design (in-house Elpis/Pablo controllers) + firmware + enterprise SSD assembly. This vertical integration enables margin capture across the stack and fastest time-to-qualification with hyperscalers. V10 (420–430 layers, 5.6 GT/s, W2W hybrid bonding) production line construction began March 2026 against an October 2026 mass-production target; the part was unveiled as V10 BV-NAND at FMS in August 2026 (400+ layers, ~58% denser than V9) but volume timing remains unconfirmed by Samsung, with TrendForce placing V10 eSSDs in early 2027. **V10's hybrid bonding uses YMTC-licensed patent**, an unprecedented external technology dependency for Samsung's NAND division, and Nikkei reported in November 2026 that SK hynix has licensed parts of Xtacking as well. Samsung's $73.2B total semi capex (2026) dwarfs competitors, but only ~$2B (~10%, unchanged from 2025) was allocated to NAND at the start of 2026; the restraint has since loosened at the margin, with the Xi'an V9 conversion to 50–60K wpm by November 2027 and a likely V10 line in P5 Phase 2 around mid-2028, while parts of the Pyeongtaek and Hwaseong NAND lines are reportedly being converted to DRAM, so the net is a newer-node NAND base rather than a larger one.

**SK Hynix/Solidigm**: Acquired Intel NAND for $9B (2021), gaining Solidigm's QLC enterprise SSD leadership. Combined 51% QLC market share. 321-layer QLC NAND in mass production (world's first); consumer shipping began H1 2026. PS1012 U.2 SSD (13 GB/s sequential read, 244TB on track for 2026). Liquid-cooled D7-PS1010 E1.S, first thermal-optimized SSD for fanless GPU servers, creating differentiated product category no competitor has matched. SK Hynix now ramping QLC at headquarters alongside Solidigm for "greater synergy." SK Hynix's HBM dominance (~50% market share) provides cross-sell leverage with hyperscalers. HBF co-developer: H3 architecture simulation (8x HBM3E + 8x HBF + B200) demonstrated 2.69x perf/watt, 18.8x batch, 32→2 GPU reduction.

**Kioxia**: CBA (CMOS directly Bonded to Array) architecture delivers 15–20% higher density per layer than competitors' charge-trap approaches. BiCS10 (332-layer) now quantified: **29 Gb/mm² bit density (+59% vs BiCS8), 4μs read latency improvement, 29% read power reduction**, with 4.8 GT/s Toggle DDR 6.0, expedited from H2 2027 to 2026. At 332L with CBA, Kioxia matches or exceeds density that competitors need 400+ layers to achieve. LC9 enterprise SSD: 245.76TB, 32-die stack, FMS 2025 Best of Show. Die-supply model sells bare die directly to hyperscalers building custom storage controllers, with no SSD sales team or controller R&D required. **GP Series** (announced GTC 2026): flash module targeting 10M+ IOPS, pairing XL-Flash with new controller as HBM overflow tier, an HBF-adjacent product. Flash Ventures JV (8 fabs in Japan, extended to 2034) is the most capital-efficient manufacturing structure in memory. Jul–Sep 2026 printed a record 80.4% operating margin with 2027 essentially allocated and more than half of 2028 under LTA, but the president has told sales not to push another ~70% increase on data-center customers and the LTAs carry no disclosed price bands or deposits, so Kioxia's contract book protects volume more than price; capacity response is dated to K3 in FY2029, and SK hynix became its largest single holder (~14.1% votable, 15% cap to 2028) via bond conversion in November 2026.

**Micron**: Gen 9 276-layer NAND with industry-fastest shipping IO at 3.6 GBps and up to 73% higher density vs competitors. 6600 ION: 122TB (E3.S) samples shipped Q3 2025, 245TB (U.2 and E3.L) shipping since May 2026; 14,000 MB/s sequential read, 2M random read IOPS, 4.9 TB/watt. **Industry-first PCIe Gen 6 SSD announced**: 28,000 MB/s sequential reads, positioning Micron as IO speed leader for next-generation interface. Key differentiator: Micron and SK hynix are the only NAND producers with meaningful HBM revenue (Micron ~$8B annualised at April 2026), creating bundling opportunities. NAND is the smaller part of Micron (~25% of total at April 2026) and investment is maintenance-level, yet the April read of Micron as the cost-per-bit laggard has not translated into a share laggard: with DC SSD above two-thirds of NAND, Micron's NAND revenue nearly doubled in Q2 2026 to $11.85B and it moved to #3, and its G11 400+ layer node is guided to 2H27, which makes Micron one of the 2027–28 bit-supply contributors rather than a passive bystander.

**SanDisk**: Pure-play NAND since Feb 2025 spin-off. Flash Ventures JV with Kioxia provides cost-plus wafer access at ~30% combined market share. HBF inventor and technology leader, pilot line accelerated 6 months, but customer samples moved from H2 2026 to 2027 at the August 2026 Investor Day. Consumer brand (Edge/Consumer segments = 86% of revenue at April 2026) is the strongest in NAND but enterprise SSD share was only 4.1%; two hyperscaler qualifications were active with 5 more in pipeline at April 2026. Margin trajectory ran 22.7% → 29.9% → 51.1% → ~85% GM in the September 2026 quarter on $11B revenue, guided flat, with the NBM book ($93.9B at floor prices, ~half of FY27 bits) as the claimed floor; Consumer fell 29% QoQ in that quarter, the first printed consumer demand destruction, and SanDisk lost 2.5 points of revenue share in Q2 2026.

**YMTC**: China's sole NAND producer. Xtacking 4.0 architecture (wafer-to-wafer bonding of CMOS + NAND array wafers) was architecturally ahead of Samsung/Kioxia when introduced but now industry converging on similar approaches. Currently at 270–294 layers. Phase III Wuhan fab ($3B, >50% domestic tooling including AMEC etch platforms) fast-tracked to H2 2026 mass production, one year ahead of original schedule. Two additional fabs planned, which would more than double capacity to ~400K+ WSPM (portion may be allocated to DRAM). PC550 PCIe 5.0 SSD launched March 2026: X4-9070 Xtacking 4.0 NAND, 4-channel design (deliberately trades peak speed for thermal/power efficiency), 10,500 MB/s read, targeting AI PCs and commercial client systems. PE310 enterprise SSD (PCIe 4.0, U.2, 15.36TB max); no enterprise PCIe 5.0 product announced; 16x capacity gap vs western producers. QLC endurance: 4,000 P/E cycles (X3-6070) lab-validated at CFMS 2024 but yield-dependent at production scale. Price advantage >15% on same-spec consumer products. By Q2 2026 YMTC was #3 in global NAND shipments (~14%, Counterpoint) and held 38.5% of China (Omdia); Phase III is reported at 50K wpm by 2027 rising to 100K, with roughly half possibly allocated to DRAM, Fab 4 targets 60–70% domestic tools, and the ~33B yuan STAR Market IPO targeted for early 2027 would finance the 2027–28 ramp.

### Pricing Power Assessment

| Segment | Pricing Power Trend | Key Driver |
|:--------|:-------------------|:-----------|
| Enterprise SSD (AI/datacenter) | **Strong but decelerating**: +70–75% QoQ in Q2 2026, +20–25% in Q3 (TrendForce eSSD), Q4 first round capped ~30%; flat to slightly up expected into 2027 | LTA allocation, eSSD bits >80% YoY; Chinese CSP eSSD order cuts are the first crack |
| Consumer SSD (PC/mobile) | **Weakening now**: phone/PC NAND contracts −5 to −10% in Q1 2027E (BofA) | Unit destruction (PC −21% Q3 / −27% Q4E per Counterpoint), entry-phone storage cuts, module-maker destocking, 20–30% of capacity on legacy lines that cannot move to eSSD, plus YMTC additions |
| NAND die/wafer (spot) | **Rolled over**: 512Gb wafer $14.30, −32% QoQ (18 Nov 2026); after 1Tb TLC die $4.80 → $10.70 in H1 2026 | Spot leads contract by 1–2 quarters; channel inventory clearing |
| Enterprise SSD controllers | **Stable-to-strengthening** | Hyperscaler shift to custom controllers reduces controller vendor pricing power but increases die supplier leverage |

### Capital Allocation Framework (FY2026)

Figures below are the early-2026 plan; the dated December 2026 changes sit in the Cycle Anatomy table (Stage 1) and the Samsung paragraph above.

| Producer | Total semi capex ($B) | NAND capex ($B) | NAND % of total | Strategic priority |
|:---------|:-----------------------|:-----------------|:-----------------|:-------------------|
| Samsung | 73.2 | ~2.0 | ~3% | HBM, foundry; NAND is residual |
| SK Hynix | 22.0 | ~3.5 | ~16% | HBM (lead), QLC NAND |
| Micron | 14.0 | ~3.5 | ~25% | HBM (catch-up), NAND maintenance |
| Kioxia | ~5.5 | 5.5 | 100% | NAND only: pure-play |
| SanDisk | ~1.5 (Flash Ventures share) | 1.5 | 100% | NAND only: pure-play |
| YMTC | ~6.0 | 6.0 | 100% | NAND only: domestic substitution |

**Pure-play vs diversified capex tells the strategic story.** Samsung's 3% NAND share, despite being the #1 producer, confirms NAND is a residual business inside Samsung Semiconductors. Kioxia and SanDisk allocate 100% of capex to NAND through the shared Flash Ventures JV, which extracts higher capex efficiency (cost per incremental bit) than any standalone fab structure.

**Implication for thesis selection**: NAND capex underinvestment by the diversified players (Samsung, SK Hynix, Micron) shifts incremental supply growth toward the pure-plays (Kioxia, SanDisk). The pure-plays simultaneously benefit from (a) tight industry supply driven by Samsung underinvestment, (b) their own counter-cyclical investment driving share gains, and (c) absence of internal HBM/DRAM cannibalization on capex committee. The pure-play premium is structural, not speculative.

#### Why HBM and NAND Capex Compete (Despite Both Being in Shortage)

The intuition that two simultaneous shortages should justify capex on both is correct in theory and wrong in practice. The reason decomposes into 5 binding constraints, of which only 1 is "management attention."

| Constraint | Mechanism | Resolvability | Time to relax |
|:-----------|:-----------|:---------------|:----------------|
| **1. Cleanroom space** | NAND and DRAM/HBM use the same fab cleanroom shells; existing fabs at >90% utilization. Adding a wafer line displaces another | Hard: requires new fab construction | 24–36 mo greenfield |
| **2. EUV scanner allocation** | DRAM/HBM logic process requires EUV (ASML 5000-series); NAND does not. ASML produces ~50 EUV scanners/year industry-wide | Hard: supply-constrained at ASML | 2–3 yr to scale |
| **3. Equipment lead times** | Etch (LAM Selis), deposition (AMAT Endura), bonding (BESI) tools have 12–18 mo order-to-delivery; bonders constrained at 2 vendors | Medium: improving but tight | 12–18 mo |
| **4. Engineering talent** | Memory process integration engineers concentrated in Korea/Japan/Taiwan; total industry pool ~80K. Each new fab needs 1,500–2,500 | Medium: slow but possible | 3–5 yr to retrain |
| **5. Capital opportunity cost** | $1B in NAND fab capex generates ~$200M annual gross profit at peak cycle; $1B in HBM fab capex generates ~$400M+. Companies allocate to highest IRR first | Self-imposed economic discipline | Quarterly capex committee |

**The dominant binding constraint is capital opportunity cost (#5), not physical limitations.** Samsung's $73B annual capex easily covers both NAND and HBM expansion; the reason it doesn't is that HBM ROIC is ~2x NAND ROIC at current cycle pricing. Allocating to NAND when HBM has higher returns is value-destructive at the corporate level even if value-accretive at the NAND-segment level.

**Why this is structurally durable**: Even if HBM margins compressed from 60% to 50%, HBM ROIC would still exceed NAND ROIC because (a) HBM cycle amplitude is lower, (b) HBM has 3-player oligopoly pricing discipline vs NAND's 6-player fragmentation, and (c) HBM has near-monopolistic customer lock-in (each GPU SKU pre-qualifies specific HBM SKUs). The capex discrimination is rational at every plausible HBM margin scenario above ~35%.

**Practical implication for NAND thesis**: The April model treated ~35% HBM gross margin as a floor under the NAND shortage; December invalidates that mechanical threshold: HBM margins are still far above the ~35% threshold (TrendForce has HBM prices doubling in 2027), yet NAND moves into 2027 surplus anyway, because the capex the diversified players withheld from greenfield NAND was never the only supply lever, and node migration inside existing NAND shells (Xi'an, Dalian) adds bits at a fraction of greenfield cost without competing for HBM capital at all; the HBM-margin indicator governs greenfield timing, while the leading indicator for 2027 bit supply is conversion tooling and China export licences.

### Yield and Production Cost Differential

Production cost in NAND decomposes into 5 components: wafer cost, lithography, deposition/etch (highest at high layer counts), test/sort yield, and packaging. The 6-vendor delta on cost-per-bit is meaningful but masked by reporting opacity.

| Vendor | Est. cost/GB (2026) | Yield (good die %) | Cost driver / advantage |
|:-------|:---------------------|:--------------------|:-------------------------|
| Kioxia + SanDisk (Flash Ventures JV) | $0.060–0.065 | 88–92% (BiCS8 mature) | Shared JV scale; CBA density; capex amortization across 2 partners |
| SK Hynix/Solidigm | $0.065–0.070 | 85–88% (321L QLC ramping) | QLC density; vertical integration via Solidigm |
| Samsung | $0.068–0.073 | 82–86% (V9 mature, V10 ramping) | Vertical integration but high overhead allocation; V10 hybrid bonding ramp risk |
| Micron | $0.072–0.077 | 84–87% (Gen 9 mature) | Replacement Gate process; smaller scale than top 3 |
| YMTC | $0.055–0.062 | 75–80% (Xtacking 4.0 ramping) | State subsidies + low labor cost; offset by lower yield, domestic-tool inefficiency |

**Cost-per-bit winners and losers:**

- **Clear winner: Flash Ventures JV (Kioxia + SanDisk)**: the only structure where 2 producers share a single capex base. Capital efficiency per incremental bit is ~25% better than standalone fabs because JV partners co-fund the same fab build-out. CBA architecture compounds this with 15–20% higher density per layer.
- **Subsidy-distorted "winner": YMTC**: apparent lowest cost/GB but unsustainable without state subsidies (~$24B cumulative). Strip subsidies and YMTC's true cost is comparable to Micron. The yield gap (75–80% vs 85–92% for incumbents) is the structural drag, not labor cost or scale.
- **Clear loser: Micron NAND**: sub-scale relative to top 3, no JV partner, and NAND is residual to Micron's HBM-focused capital allocation. Cost-per-bit 12–18% above Flash Ventures. Micron NAND survives on the strength of its DRAM/HBM franchise rather than competing on its own economics.

**Yield gap mechanics**: Mature 200L+ NAND yields run 85–92% at the leaders. Each new generation drops yield 8–15 points before recovering over 12–18 months. YMTC is the perpetual laggard because trailing-edge tooling (50%+ domestic, including AMEC etch) cannot match ASML/LAM HAR-etch precision for high-aspect-ratio holes. **The yield gap is the technical reason YMTC's cost advantage is smaller than its labor/subsidy advantage suggests.**

---

## Product-Level Analysis

### 3D NAND Technology Comparison (April 2026 base, roadmap rows updated December 2026)

| Attribute | Samsung V9/V10 | SK Hynix 321L | Kioxia BiCS8/10 | Micron Gen 9 | YMTC Xtacking 4/5 |
|:----------|:---------------|:--------------|:-----------------|:-------------|:-------------------|
| **Current production layers** | 286 (V9) | 321 (QLC, mass prod began) | 218 (BiCS8) | 276 | 270–294 |
| **Next-gen layers** | V10 BV-NAND 400+L unveiled FMS Aug 2026 (~58% denser than V9); volume timing unconfirmed, eSSDs early 2027 per TrendForce | 321 QLC consumer shipping H1 2026 | 332 (BiCS10, expedited to 2026; mass-production date not yet confirmed in vault sources) | G11 400+L guided 2H27; **PCIe 6.0 SSD first-mover** | ~300+ |
| **Architecture** | Charge Trap → W2W hybrid bonding (V10, **using YMTC IP**) | Charge Trap | CBA (CMOS Bonded to Array) | Replacement Gate | Xtacking 4.0 (W2W bonding) |
| **IO speed** | 3.2 Gbps (V9); 5.6 GT/s (V10) | — | 4.8 GT/s (Toggle DDR 6.0) | 3.6 GBps shipping; **28 GB/s (PCIe 6.0)** | 2,400 MT/s (4-channel design) |
| **Die density** | High (layer count leader) | Highest QLC density | **29 Gb/mm² (BiCS10, +59% vs BiCS8)**; CBA 15–20% more efficient/layer | 73% denser claimed vs peers | Competitive via Xtacking; 4-channel trades speed for efficiency |
| **TLC endurance** | Standard (~3,000 P/E) | Standard | Standard | Standard | Standard |
| **QLC endurance** | Standard (~1,000 P/E) | Standard | Standard | Standard | 4,000 P/E (lab-validated X3-6070; yield-dependent at production scale) |
| **Max enterprise SSD capacity** | 128TB (PM9D3) | 244TB (PS1012, on track 2026) | 245.76TB (LC9) | 245TB (6600 ION, shipping since May 2026) | 15.36TB (PE310, PCIe 4.0); **16x gap vs peers** |
| **Differentiated features** | Vertical integration, in-house controller; **V10 YMTC IP dependency is new vulnerability** | Liquid-cooled SSD (D7-PS1010), 51% QLC market, HBM cross-sell | Die-supply model, CBA density quantified, **GP Series 10M+ IOPS (GTC 2026)**, JV efficiency | Fastest IO shipping, **PCIe 6.0 first-mover**, HBM bundling | Price >15%, domestic China; PC550 PCIe 5.0 consumer launched Mar 2026 |

### NAND Scaling: The Physics Wall

3D NAND scaling beyond ~200 layers per tier hits a high-aspect-ratio (HAR) etching constraint. Channel hole etch, the vertical hole drilled through the entire stack to create the memory cell column, must maintain dimensional uniformity through the full stack height. Aspect ratios above 80:1 cause profile bowing, cell-to-cell variability, and yield collapse. This is a physics constraint, not an engineering one.

**All producers above ~250 layers now use multi-tier construction**: building 2–3 independent stacks separately, then bonding them. Hybrid bonding (wafer-to-wafer or chip-to-wafer) became competitively necessary, not optional, in this regime. Cross-reference [[Research/2026-04-10 - Hybrid Bonding and BESI Revenue Impact]] for the equipment-side implications.

| Producer | Architecture | Tier count | Layers per tier | Bonding approach |
|:---------|:-------------|:------------|:-----------------|:------------------|
| Samsung V9 (286L) | Single tier | 1 | 286 | Charge trap, no bonding |
| Samsung V10 (420–430L) | Multi-tier | 2 | ~215 each | **W2W hybrid bonding (YMTC IP licensed)** |
| SK Hynix 321L | Multi-tier | 2 | ~160 each | Charge trap + periphery bonding |
| Kioxia BiCS8 (218L) | Single tier | 1 | 218 | CBA (CMOS Bonded to Array) |
| Kioxia BiCS10 (332L) | Multi-tier | 2 | ~166 each | CBA + multi-tier |
| Micron Gen 9 (276L) | Multi-tier | 2 | ~138 each | Replacement Gate + periphery bonding |
| YMTC Xtacking 4.0 (270–294L) | Multi-tier | 2 | ~135–147 each | W2W bonding (original innovator) |

**The hybrid bonding moat collapsed in 2025.** YMTC's Xtacking 4.0 (W2W bonding of CMOS + memory wafers) reached production yields first, generating the foundational patent estate. Samsung's V10 licensing arrangement (March 2026) confirms YMTC's IP holds, an unprecedented technology dependency for the #1 producer and a quantifiable risk factor for V10's 2026–2027 ramp.

**Scaling beyond 500L will require:**
1. Three-tier stacking (current is two-tier): multiplicative yield risk; each bonding step compounds defect density
2. Cell pitch shrink within layer (current ~30nm): runs into charge trap reliability limits below 25nm
3. PLC (5-bit-per-cell) at scale: endurance becomes the binding constraint (~300 P/E cycles)
4. New cell architectures (FeNAND, ferroelectric NAND): research-stage only

The combination of HAR etching physics + multi-tier yield + cell shrink limits sets a soft ceiling around 700–1,000 layers within current architectural paradigms. Reaching that ceiling takes 5–7 years of incremental progress, not 2–3. **The implication for supply modeling**: the headline "Samsung targeting 1,000-layer NAND by 2030" is plausible but does not collapse the supply-demand gap before 2028 because each tier adds yield risk, not bit growth multiplication.

### CBA Architecture: Cost-Per-Bit Economics and Tradeoffs

Kioxia/SanDisk's CBA (CMOS Bonded to Array) architecture is the only structurally differentiated 3D NAND approach in commercial production. The density advantage (15–20% higher per layer) does translate to real $/bit savings, but with specific tradeoffs.

**How CBA achieves density advantage:** In conventional 3D NAND, peripheral CMOS logic (sense amps, decoders, voltage pumps) sits ON the same die as the memory array, wasting ~25% of die area on peripherals. CBA fabricates the CMOS on a separate wafer and bonds it UNDER the memory wafer, making 100% of die area memory cells.

| Metric | Charge-trap (Samsung/SK Hynix) | CBA (Kioxia/SanDisk) | Delta |
|:--------|:--------------------------------|:----------------------|:-------|
| Die area utilized for cells | ~75% | ~100% | +33% effective density |
| Layers needed for given GB | 100% baseline | 80–85% of baseline | -15–20% layers |
| Wafers needed for given GB | 100% baseline | 85–88% of baseline | -12–15% wafers |
| **Effective $/bit savings** | **Baseline** | **~12–15% lower** | **Material** |

**The tradeoffs are real, not negligible:**

| Tradeoff | Mechanism | Mitigation |
|:----------|:-----------|:------------|
| Bonding yield risk | Each W2W bond step adds defect probability; misalignment >50nm scraps the wafer | Kioxia 10+ years CBA experience; yield now matches charge-trap mature process |
| Higher capex per wafer | Two fabrication paths (CMOS + memory) instead of one monolithic | Offset by lower wafer count needed for given GB output |
| Process integration complexity | Two different process technologies must be co-developed and aligned | Constrains IP licensing: competitors can't replicate without yield curve buy-in |
| Cell isolation thermal effects | Peripheral CMOS heating during operation can affect cell retention | Solved at Kioxia BiCS3+; requires thermal modeling expertise |

**Net cost-per-bit verdict**: CBA delivers 12–15% structural cost-per-bit advantage on mature production. The advantage is partially offset by 2-fab capex but on net positive across the production lifecycle. The Flash Ventures JV structure further amplifies this: Kioxia and SanDisk share both CMOS and memory wafer fabs, eliminating duplicate capex that would erode the JV partners' individual position.

**Why competitors haven't copied CBA**: Samsung's V10 hybrid bonding (W2W via YMTC IP) is the first non-Kioxia commercial implementation, and it's a cautious half-step (uses W2W for periphery bonding but retains charge-trap memory cells). Charge-trap incumbents have 30+ years of process maturity; full CBA migration means abandoning that learning curve over a multi-generation transition. Neither Samsung nor SK Hynix has signaled intent to make this move.

**Implication for SanDisk thesis**: SanDisk gets cost-plus access to Kioxia's CBA-produced wafers via Flash Ventures. SanDisk's COGS structurally tracks 12–15% below Samsung/Micron at the wafer level, without SanDisk having to invent or operate CBA itself. The economic benefit flows to SanDisk's gross margin as a Flash Ventures JV externality, which is the technical reason SanDisk's 65–67% guided gross margin is supportable rather than transient peak-cycle.

### Enterprise SSD Product Hierarchy

| Product | Company | Capacity | Interface | Form Factor | Target Market | Status (April 2026 unless dated) |
|:--------|:--------|:---------|:----------|:------------|:--------------|:-------|
| LC9 | Kioxia | 245.76TB | PCIe 5.0 | E3.S | Hyperscaler AI inference | Sampling / qual |
| 6600 ION | Micron | 122–245TB | PCIe 5.0 | E3.S / U.2 / E3.L | Hyperscaler AI inference | 245TB shipping since May 2026 (Dell first) |
| PS1012 | SK Hynix | 244TB (roadmap) | PCIe 5.0 | U.2 | AI data centers | Development |
| D7-PS1010 | Solidigm | 61.44TB | PCIe 4.0 | E1.S | Liquid-cooled GPU servers | Late 2025 launch |
| PM9D3 | Samsung | 128TB | PCIe 5.0 | E3.S | Enterprise datacenter | Production |
| PE310 | YMTC | Up to 15.36TB | PCIe 4.0 | U.2 | General-purpose server | Limited availability |

### Per-Vendor Specs/$ and Reliability Matrix

The product-level differences between vendors are real but specific to segment and workload. Headline NAND specs converge within a generation; the meaningful deltas are in $/TB economics, reliability tail risk, and qualification track record.

**Consumer SSD (PCIe 5.0, 2TB class, direct comparison):**

| Vendor   | Flagship product | Sequential read | Random read IOPS | Endurance (TBW) | Street $/TB | Warranty |
| :------- | :--------------- | :-------------- | :--------------- | :-------------- | :---------- | :------- |
| Samsung  | 9100 Pro         | 14,900 MB/s     | 2.2M             | 1,200 (2TB)     | $90–105     | 5 yr     |
| SK Hynix | Platinum P51     | 14,700 MB/s     | 2.0M             | 1,200           | $85–95      | 5 yr     |
| Kioxia   | Exceria Pro      | 14,000 MB/s     | 1.9M             | 1,000           | $80–90      | 5 yr     |
| Micron   | Crucial T710     | 14,500 MB/s     | 2.1M             | 1,200           | $80–90      | 5 yr     |
| SanDisk  | WD_BLACK SN8100  | 14,900 MB/s     | 2.3M             | 1,200           | $85–95      | 5 yr     |
| YMTC     | PC550            | 10,500 MB/s     | 1.3M             | 600             | $55–65      | 3 yr     |
|          |                  |                 |                  |                 |             |          |

**Spec/$ takeaway**: Within western producers, deltas are <10% on raw performance and 5–15% on Cost/TB at retail. YMTC offers 30–35% cost/TB discount but with 30% lower performance ceiling and half the endurance rating. The "raw spec/$" winner depends on workload: gaming/creator (Samsung/SanDisk for sustained throughput), value (YMTC for cost-sensitive consumer), enterprise-adjacent (Kioxia/Micron for endurance per dollar).

**Enterprise SSD (PCIe 5.0, 245TB class):**

| Vendor | Product | Sequential read | Endurance (DWPD) | UBER | Field failure rate | Qualified hyperscalers |
|:-------|:---------|:-----------------|:------------------|:------|:--------------------|:-------------------------|
| Kioxia | LC9 (245.76TB) | 14,000 MB/s | 0.3 | <1×10⁻¹⁸ | <0.4% AFR | AWS, Azure, GCP, Meta |
| Micron | 6600 ION (245TB) | 14,000 MB/s | 0.3 | <1×10⁻¹⁸ | <0.5% AFR | AWS, Azure, GCP |
| SK Hynix/Solidigm | PS1012 (244TB) | 13,000 MB/s | 0.3 | <1×10⁻¹⁸ | <0.5% AFR | AWS, Azure, Meta |
| Samsung | PM9D3 (128TB) | 13,500 MB/s | 0.3 | <1×10⁻¹⁸ | <0.4% AFR | AWS, Azure, GCP, Meta, Oracle |
| SanDisk | DC SN670 (Stargate, 122TB) | 13,000 MB/s | 0.3 | <1×10⁻¹⁸ | TBD (qual phase) | 2 active, 3 in pipeline |
| YMTC | PE310 (15.36TB) | 7,000 MB/s | 0.3 | <1×10⁻¹⁸ | TBD | 0 western hyperscalers |

**Reliability takeaway**: At enterprise scale, all 6 vendors hit the same UBER target (<1 bit error per 10¹⁸ bits read) and DWPD endurance. The meaningful reliability deltas are in (a) field failure rate accumulated over multi-year deployments and (b) firmware maturity for handling edge cases. Samsung/Kioxia/SK Hynix have multi-decade hyperscaler track records; SanDisk's enterprise track record is sub-3-years post-spin-off; YMTC has effectively no western hyperscaler reliability data.

**The "reliability moat" is qualification history, not specs.** Two hyperscalers can read identical UBER datasheets from Kioxia and YMTC and reach opposite procurement decisions because the supplier track record asymmetry is 15+ years for Kioxia vs <5 years for YMTC, with no western fleet failure data. **Within western producers, the specs/$ deltas are too small to drive procurement decisions**; purchasing is determined by qualification status, LTA terms, and service relationships, not headline spec gaps.

### HBF (High Bandwidth Flash) — Emerging Product Category

| Attribute | Gen 1 (2027) | Gen 2 (2028E) | Gen 3 (2029E+) |
|:----------|:-------------|:--------------|:---------------|
| Read bandwidth | 1.6 TB/s | >2 TB/s | 3.2 TB/s |
| Stack capacity | 512 GB | 1 TB | 1.5 TB |
| Cost per GB | ~$1 | Declining | Declining |
| Primary use case | AI inference model weights | KV cache + weights | Multi-modal AI |

**HBF fills a $12B+ unserved gap** between HBM ($8–10/GB, 24–144GB capacity, volatile) and SSDs ($0.10–0.20/GB, high latency, high capacity). SK Hynix H3 architecture simulation: pairing HBF + HBM with Blackwell GPU reduced GPU requirements from 32 to 2 for equivalent inference workloads. SanDisk's CBA architecture + TSVs (16-layer stack) + PolarQuant error correction form the technology stack.

#### HBF Technical Architecture

| Component | Specification | Rationale |
|:----------|:--------------|:----------|
| Stack | 16 layers of NAND die, TSV-bonded | TSV (through-silicon via) reuses HBM packaging infrastructure |
| Die architecture | CBA (CMOS Bonded to Array) | Same as Kioxia BiCS; JV partner technology shared with SanDisk |
| Error correction | PolarQuant ECC | NAND-tier ECC adapted to HBM-tier latency budget |
| Controller | Shared with HBM (controller IP extension) | Standardized through OCP workstream; single controller manages both HBM and HBF tiers |
| Interface | HBM-compatible PHY, 1.6 TB/s read (Gen 1) | Plug-compatible with HBM3E sockets initially |
| Endurance | ~100K P/E cycles (read-optimized) | NAND-derived; sufficient for read-mostly workloads |
| Persistence | Non-volatile (flash-based) | Survives power cycles vs DRAM-based HBM |

#### Workload-Specific Economics

| Workload | Read/write profile | HBF advantage | HBM advantage |
|:---------|:--------------------|:---------------|:---------------|
| LLM weight serving | Read-mostly, ~hourly refresh | 100x capacity at 1/10th $/GB | None (capacity-bound) |
| KV cache (short context) | Read-write, sub-second | Limited (write endurance) | Native fit |
| KV cache (long context) | Read-mostly past first pass | Strong (with controller hierarchy) | Capacity-limited |
| Training checkpoints | Write-heavy, sequential | Poor (write endurance) | Adequate |
| Embedding tables (RAG) | Read-mostly | Strong | Capacity-limited |
| Activation storage (training) | Write-heavy, transient | Poor | Native fit |

**The 20% write tolerance threshold**: HBF Gen 1's ~100K P/E endurance handles ~20% of memory traffic being writes if amortized over a 3-year deployment lifecycle. Workloads exceeding this stay in HBM; workloads below move to HBF. The boundary is workload-architectural, not technology-limiting, making HBF a tier addition, not a replacement.

**Kioxia GP Series as parallel path**: GP Series (announced GTC 2026, 10M+ IOPS flash module pairing XL-Flash with custom controller) targets the same HBM-overflow workload via PCIe-attached packaging instead of GPU-package integration. If HBF GPU integration slips beyond NVIDIA Rubin (likely late 2027/early 2028 on post-Rubin platforms), GP Series becomes the bridge product with 12–18 months earlier availability. **Kioxia is positioned to win whether HBF succeeds (CBA architecture + Flash Ventures JV with HBF inventor SanDisk) or HBF slips (GP Series captures the workload).**

**Hot Chips Day 1 realism (2026-08-24, do not flatten into Investor Day HBM-equivalent):** OXMIQ/PRAXMATI put HBF at 8–16× HBM capacity and **25× worse** bandwidth/latency vs HBM-G2 (~13× vs G3 on α). Useful attach is low-batch, personal/private box, and expert-parallelism — **off** the high-batch / high-interactivity Pareto. Author left "slightly less bullish" after SanDisk's pumped Investor Day. The 9× SLC+stack NAND-bit conversion is a bull case *if* the category works, not a 2026 earnings line. Sample window (2027) untouched. Per [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]].

**HBF probability assessment**: Higher than consensus and increasing. Five signals now de-risk the "next Optane" concern:
1. **Standardization**: OCP workstream launched Feb 2026 with SK Hynix + Samsung + SanDisk backing; Optane was Intel-proprietary
2. **Timing**: Inference is now 60%+ of AI compute spend; the use case exists today; Optane arrived before its market
3. **GPU economics**: SK Hynix H3 simulation (8x HBM3E + 8x HBF + B200): 2.69x perf/watt, 18.8x batch size, 32→2 GPU reduction; direct $/inference savings (~$900K per deployment)
4. **Samsung validation**: Samsung confirmed researching HBF since early 2020s, "actively securing patents"; Samsung doesn't invest in lost causes
5. **SanDisk pilot acceleration**: Pilot line moved forward 6 months to H2 2026 (Japan), engaging materials/components/equipment ecosystem, signaling engineering milestones met ahead of schedule

**HBF vs Optane: structural differences**: Optane couldn't scale (stuck at 2 layers, unique 3D XPoint process, single fab in Dalian). HBF is NAND-based, the most scalable memory technology in existence, and reuses HBM packaging infrastructure (TSVs, bonding). Optane's value prop was "persistent memory" with unclear ROI; HBF delivers 32→2 GPU reduction with quantifiable $/inference savings.

**Risks**: Write endurance (~100K cycles) limits Gen1 to read-intensive workloads (model weights, pre-computed cache); write-heavy KV cache generation stays in HBM. **NVIDIA Rubin (H2 2026) does not natively support HBF**; first GPU integration likely late 2027/early 2028 on post-Rubin platforms. Commercial volume unlikely before 2028. Kioxia GP Series (GTC 2026, 10M+ IOPS flash module) represents a parallel HBF-adjacent approach that may compete or complement. KAIST Prof. Joungho Kim ("Father of HBM") projects HBF in NVIDIA GPUs by 2027–28, market could surpass HBM by 2038, aggressive but directionally meaningful.

---

## Acquisitions and New Entrants

### Major Acquisitions

| Year | Acquirer | Target | Price | Strategic Rationale | Outcome |
|:-----|:---------|:-------|:------|:--------------------|:--------|
| 2016 | WDC | SanDisk | $19B | NAND vertical integration for HDD company | Created NAND/HDD conglomerate; separated in 2025 |
| 2018 | Bain consortium | Toshiba Memory (→ Kioxia) | $18B | LBO of distressed asset | IPO'd Dec 2024; Bain unwinding ~51% stake |
| 2021 | SK Hynix | Intel NAND/SSD (→ Solidigm) | $9B | QLC enterprise SSD leadership + capacity | SK Group became #2 NAND; Solidigm IPO uncertain |
| 2025 | WDC | SanDisk spin-off | — | Unlock pure-play NAND valuation | SNDK +3,271% since Feb 2025 spin-off |
| 2026 | Samsung | YMTC W2W hybrid bonding patent license | Undisclosed | V10 NAND (420–430L) requires YMTC's wafer-to-wafer bonding IP | Samsung licensing from Entity List company: geopolitical complexity |

### New Entrants and Disruptors

**YMTC (disruptive new entrant):**
- Founded 2016 with state backing (~$24B in cumulative subsidies)
- Achieved technical parity at 232L in ~6 years (vs 15+ years for incumbents)
- Entity List placement (Dec 2022) blocked access to ASML, LAM, AMAT, TEL equipment for >128L production
- Response: >50% domestic tooling in Phase III fab, piloting fully China-made NAND production line
- If Phase III + two additional fabs reach full scale, YMTC capacity would exceed SK Hynix NAND output
- **Structural limitation**: Entity List blocks sales to western hyperscalers (AWS, Azure, GCP, Meta). Enterprise SSD qualification cycles are 12–18 months. YMTC's addressable market is effectively China domestic + non-aligned markets

**Hyperscaler custom storage controllers:**
- Google, Meta, Microsoft increasingly design custom SSD controllers and purchase bare NAND die
- This benefits Kioxia (die-supply model) and commoditizes integrated SSD vendors
- Phison (~20% SSD controller market) faces margin pressure as hyperscalers insource

---

## Customer & Channel Dynamics

NAND demand has concentrated dramatically toward hyperscalers, transforming customer dynamics, qualification economics, and supply chain leverage in ways the market underweights.

### Hyperscaler Concentration

| Customer category | % of 2026 NAND demand | Growth (YoY) | Pricing power |
|:------------------|:----------------------|:--------------|:--------------|
| Top 5 US hyperscalers (AWS, Azure, GCP, Meta, Oracle) | ~32% | +50–60% | Buyer (negotiating leverage) |
| Top 4 Chinese hyperscalers (Alibaba, Tencent, Baidu, ByteDance) | ~14% | +35–40% | Buyer (limited to YMTC + western LTAs) |
| Enterprise OEMs (Dell, HPE, Lenovo, Cisco) | ~18% | +15–20% | Pass-through |
| Consumer SSD (PC, mobile, gaming) | ~22% | +5–10% | Seller (constrained supply) |
| Mobile/embedded | ~10% | +3–5% | Seller |
| Other (industrial, automotive) | ~4% | +8–12% | Seller |

The top 9 hyperscalers consume ~46% of global NAND bits in 2026, up from ~28% in 2022. AWS alone is ~10% of global NAND demand. This is the strongest pricing signal in NAND: in prior cycles, no customer had >5% individual share. Concentration both gives buyers structural negotiating leverage and creates massive volume commitments via LTAs that lock in producer revenue visibility.

### Qualification Economics

Enterprise SSD qualification cycles are the single most underappreciated moat in NAND.

| Phase | Duration | Activities |
|:------|:---------|:-----------|
| 1. Initial sample evaluation | 1–3 months | Functional testing, basic benchmarks |
| 2. Reliability characterization | 3–6 months | Accelerated lifetime testing, error rate measurement |
| 3. System-level integration | 2–4 months | Server platform integration, firmware tuning |
| 4. Field qualification (pilot fleet) | 6–12 months | Limited deployment, real workload telemetry |
| 5. Volume ramp approval | 1–3 months | Pricing agreement, capacity commitment |
| **Total (first-time qualification)** | **12–18 months** | New supplier minimum |
| **Total (renewal/refresh)** | **4–8 months** | Existing supplier refresh |

YMTC's zero confirmed western hyperscaler qualifications represents a 12–18 month delay even if Entity List restrictions hypothetically lifted tomorrow. The qualification gate is the structural reason geopolitical thaw scenarios cannot deliver near-term enterprise share to YMTC.

### LTA Term-Length Inflection

Hyperscalers increasingly prefer multi-year LTAs to lock in supply. The shift to 24–36 month terms is the structural inflection.

| LTA term length | Pre-2024 norm | 2025 contracts | 2026 contracts |
|:----------------|:---------------|:----------------|:----------------|
| Single quarter | Common | Rare | Discontinued |
| 6 months | Standard | Common | Rare |
| 12 months | Reserved for large customers | Standard | Common |
| 24 months | Rare | Increasing | Standard for hyperscalers |
| 36 months | Never | Pilot | Multiple confirmed deals |

SNDK Investor Day (13 Aug 2026) stepped the **New Business Model** from the prior ~$42B / 5-agreement book to **$93.9B minimum at floor prices across 10 agreements / 8 customers (3 hyperscalers), ~50% of FY27 bits and ~two-thirds of FY28 bits, average ~4-year tenor, bank-backed guarantees** [1×: Asymmetrical Bets / IR]. Visoso: even the lowest floor is an ~80% GM company every year through FY28–30: the explicit bet against the "no NAND vendor has held >70% GM for more than 3 consecutive quarters" base rate. Floors have **not faced a test**; historical LTA walk-aways and SK Hynix / peer capacity from 2027 remain live. (per [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]])

Three-year LTAs at 2026 pricing levels lock in $50–100B+ of revenue visibility for the supplier producers and forward-deploy supercycle pricing into 2027–2028. The 2027 LTA cycle (negotiated Q3–Q4 2026) was framed as the highest-conviction non-consensus catalyst across the sector; it has resolved into a split outcome, where SanDisk's floors and deposits (~2/3 of FY28 revenue under contracts structured for ≥80% GM) and Samsung's reported 80% 2027 booking lock volume, but TrendForce's Q1 2027 contract decline shows the price leg was not forward-deployed for the market as a whole, so the catalyst has turned into a test of enforceability the first time spot sits below an 80%-GM contract price (Investor Heuristic #8), and S&P has already noted the LTAs are untested in a downturn.

### Custom Controller Channel Shift

Hyperscalers increasingly design proprietary SSD controllers and purchase bare NAND die.

| Channel | 2024 share | 2026E share | Direction |
|:--------|:------------|:-------------|:-----------|
| Branded SSD (Samsung PM, SK Hynix PE, Kioxia LC) | ~70% | ~55% | Down |
| Bare die to hyperscaler (custom controller) | ~15% | ~30% | Up |
| Module/component (Phison, Silicon Motion + die) | ~15% | ~15% | Flat |

**Winners**: Kioxia (die-supply model native to its strategy), SanDisk (Flash Ventures cost-plus die access via Kioxia), Samsung (vertical integration adapts; bare die is incremental TAM). **Losers**: Phison, Silicon Motion (margin compression as hyperscalers insource controllers), Micron (less integrated than Samsung; depends on branded SSD distribution channel for ~70% of NAND revenue).

### Channel Concentration Risk

The flip side of hyperscaler concentration is customer concentration risk. **A single hyperscaler reducing 2027 LTA volume by 20% would absorb 6–8 weeks of industry inventory.** The 2018–19 NAND downcycle was triggered when AWS, Azure, and GCP simultaneously paused capacity additions in response to Crypto/cloud capex digestion. Hyperscaler capex commentary on quarterly calls is the leading indicator producers must monitor, 2–3 quarters ahead of NAND ASP inflections.

---

## Chinese NAND: Will YMTC Disrupt Western Pricing Power?

### Current State (Updated December 2026)

| Metric | YMTC (2026E) | Western Producers Combined |
|:-------|:-------------|:---------------------------|
| Shipment share | ~14% in Q2 2026, #3 globally (Counterpoint), ahead of Yole's 15%-by-2028 path; 38.5% of China (Omdia Q2) | ~85–87% |
| Wafer capacity (WSPM) | ~200K across two fabs; Phase III 50K by 2027 → 100K full, with ~half possibly to DRAM; Fab 4 targets 60–70% domestic tools; Morgan Stanley frames a 310K → 470K wpm path | ~1.2M+ combined |
| Layer count | 270–294 (Xtacking 4.0) | 218–400+ (Samsung V10 BV-NAND unveiled Aug 2026) |
| Enterprise SSD (PCIe gen / max capacity) | PCIe 4.0 / 15.36TB (PE310) | PCIe 5.0 / 245TB (Kioxia LC9, Micron 6600 ION); **16x capacity gap** |
| Enterprise SSD quals (western hyperscalers) | 0 confirmed; Entity List blocks | Samsung/SK/Micron/Kioxia: all qualified |
| Consumer SSD (latest) | PC550 PCIe 5.0, 10,500 MB/s, Xtacking 4.0 (Mar 2026) | Samsung 9100 Pro: 14,900 MB/s |
| Price advantage (same spec) | >15% | Baseline |
| Domestic tooling | >50% (Phase III); AMEC etch platforms qualified | <5% Chinese tools |
| Geopolitical status | Entity List (binding); 1260H removal (briefly published Feb 2026, then withdrawn); Micron v. YMTC litigation adds legal pressure | No restrictions, but Samsung Xi'an and SK hynix Dalian upgrades depend on US export licences (no approval secured for the Dalian expansion linked to the abandoned New York NAND proposal; this does not imply all existing operations were prohibited) |
| Funding | ~33B yuan STAR Market IPO targeted early 2027 | Public / JV-funded |
| IP position | Xtacking licensed by Samsung (V10) and reportedly SK hynix (Nikkei, Nov 2026); 12,000+ patents | Bonded-CMOS designs (including CBA) sit in the same patent family |

### Scenario Analysis: YMTC Market Impact

**Base case (60% probability): Consumer price disruptor, enterprise outsider**
- YMTC reaches 15–17% shipment share by 2027 via consumer/PC/mobile and Chinese domestic server
- Western hyperscalers remain off-limits due to Entity List + qualification barriers
- Consumer SSD ASPs compress 10–20% relative to supply-constrained pricing, but enterprise ASPs hold
- Western producers' enterprise gross margins are protected; consumer margins compress moderately
- Net impact on Samsung/Kioxia/Micron enterprise business: **minimal**

**Bull case for YMTC (25% probability): Enterprise breakthrough via China domestic + non-aligned markets**
- Chinese hyperscalers (Alibaba, Tencent, Baidu, ByteDance) fully qualify YMTC enterprise SSDs
- Non-aligned markets (Middle East, Southeast Asia, parts of LatAm) adopt YMTC for cost
- YMTC captures 20%+ share, primarily from consumer segment but 5–8% from enterprise
- Samsung and Micron lose 2–4% market share each in enterprise
- Enterprise SSD pricing power weakens moderately as a second supply pool emerges

**Bear case for western producers (15% probability): Sanctions relaxation or circumvention**
- Geopolitical thaw leads to Entity List revision or YMTC gains indirect access to advanced tooling
- YMTC achieves 300+ layer production at scale with full western tool access
- Combined with Phase III + two new fabs, YMTC reaches 25%+ global share
- Enterprise pricing power collapses as excess supply enters the market
- This scenario would compress Samsung/SK Hynix NAND margins to 2023 trough levels

### Assessment

**YMTC will remain predominantly a consumer/PC/mobile disruptor through 2028.** Three structural barriers keep western enterprise/AI markets protected:

1. **Entity List**: US hyperscalers cannot procure from YMTC without Commerce Dept. license (unlikely under current policy). This is a legal ban, not a competitive gap.
2. **Enterprise qualification**: 12–18 month cycles requiring sustained reliability data, field failure rate history, and firmware maturity. YMTC's enterprise track record is <3 years.
3. **AI-specific requirements**: 245TB+ capacity SSDs, PCIe 5.0, NVMe 2.0, CXL readiness, liquid cooling compatibility; YMTC's PE310 (PCIe 4.0, 15.36TB max) is 1–2 generations behind.

The real risk is YMTC absorbing all incremental consumer NAND demand growth in China (smartphones, PCs, consumer electronics), forcing Samsung/Kioxia/Micron to compete for a smaller consumer TAM while enterprise becomes the only margin-accretive segment, not YMTC displacing Samsung in Microsoft Azure.

### YMTC Scaling Challenges and Vulnerability Mapping

YMTC's path to 25%+ global share faces five structural challenges, each independently capable of capping the trajectory.

| Challenge | Mechanism | Severity |
|:-----------|:-----------|:---------|
| **Yield gap** | Domestic tooling (AMEC etch, NAURA deposition) cannot match ASML/LAM HAR-etch precision; yields run 75–80% vs 85–92% for incumbents | High: narrows cost advantage to ~5–10% from headline ~25% |
| **Equipment ecosystem** | Entity List blocks LAM Selis etch, AMAT Producer Endura PVD, advanced bonding tools; >50% domestic tooling means 5–10% lower throughput per fab | Medium: costs absolute capacity not unit economics |
| **Enterprise qualification** | Zero western hyperscaler quals; 12–18 month minimum qualification cycle even if Entity List lifted | High: locks YMTC out of highest-margin segment |
| **Layer-count ceiling** | 270–294L production capability; scaling beyond 350L requires hybrid bonding tools subject to Entity List licensing | High: caps density advantage by 2027–2028 |
| **Talent ceiling** | Memory engineering depth concentrated in Korea, Japan, Taiwan; YMTC poaching has slowed since 2023 as Korean/Japanese governments tightened export controls | Medium: limits R&D pace, not production |

**Vulnerability Mapping by Producer:**

| Producer | Consumer overlap with YMTC | Enterprise overlap | Net YMTC vulnerability |
|:---------|:----------------------------|:--------------------|:------------------------|
| **SanDisk** | High: Edge/Consumer = 86% of revenue; same SKU competition in NAND-flash, USB drives, SD cards, retail SSDs | None (4% enterprise share, limited overlap) | **Highest**: base case ASP compression in 60–70% of business |
| **Samsung** | High: strong consumer brand but mostly premium-tier where YMTC competes less | Low (Samsung has strongest enterprise mix) | Moderate: premium consumer pricing partially insulates |
| **Micron / Crucial** | Moderate: Crucial brand competes value tier with YMTC | Low (~25% NAND revenue) | Moderate: Crucial brand directly exposed to YMTC value-tier pressure |
| **SK Hynix/Solidigm** | Low: minimal consumer brand presence | Low (mostly hyperscaler enterprise) | **Lowest**: structurally insulated from YMTC consumer push |
| **Kioxia** | Moderate: Kioxia retail brand exists but smaller than SanDisk; die-supply model is direct-to-hyperscaler | Low (die-supply bypasses retail entirely) | Low: JV partnership with SanDisk shares some downside but die-supply business is YMTC-immune |

**The vulnerability hierarchy is: SanDisk > Micron-Crucial > Samsung > Kioxia > SK Hynix/Solidigm.** Within the SanDisk thesis, YMTC consumer pressure is a moderate medium-term headwind (10–15% consumer ASP compression risk through 2028) that partially offsets the enterprise/HBF mix shift narrative. The mix shift toward enterprise actually accelerates because of YMTC, not despite it: Edge/Consumer becomes a less attractive segment to defend, freeing capital for enterprise/HBF.

YMTC's growth is more bullish for Kioxia than SanDisk despite the JV partnership. Kioxia's die-supply model bypasses the consumer retail channel entirely (sells directly to hyperscalers building custom controllers), while SanDisk's Edge/Consumer revenue concentration creates direct YMTC competition. **The Flash Ventures JV makes Kioxia and SanDisk strategic partners but YMTC-exposure asymmetric**: Kioxia captures the JV's enterprise upside while being less vulnerable to YMTC's consumer push.

*2026-11-13 update — YMTC funding path dated:* YMTC is targeting a ~33B yuan Shanghai STAR Market IPO in early 2027 while the shortage persists [1×: Bloomberg via Startup Fortune] ([[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]]). A listed, funded YMTC turns the Scenario Analysis capacity case into a financed one for 2027–28 bit supply; the Entity-List tool ceiling (and the NDAA allied-matching bill, [[Research/2026-11-12 - NVDA AMAT LRCX KLAC 000660 - House Foreign Affairs Chair Mast Chips Restrictions Defense Bill Likely - news]]) is the offset. Vulnerability hierarchy unchanged; the clock is now dated.

*2026-12-09 update — YMTC wafer input to pass SK hynix by Q4 2027:* Omdia projects YMTC at 666k wafers a quarter by Q4 2027 (from 345k in Q1 2026), ~48% above SK hynix plus Solidigm held flat at ~450k, driven by Wuhan Fab 3 (90k → 575k wafers a year, 2026 → 2027); Fab 4 targets up to 70% domestic tools [1×: Omdia / Reuters via Korea Herald]. Counterpoint has YMTC at 16% of Q3 bits but 13% of revenue (fifth), the gap being enterprise-SSD controller weakness, and calls the Fab 3 plus 300-plus-layer ramp NAND pricing's 'first major test', with 2027 bit output +~20%, still short of demand. Read: the 2027 marginal bit comes from the one unconstrained supplier, so the contested price is the uncontracted consumer/client tier first and enterprise only if YMTC qualifies; SNDK's NBM renewals and 285A's enterprise mix are the exposure map ([[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]]).

---

## Macro Shifts

### 1. HBM Capacity Diversion (Current, Structural)
Samsung and SK Hynix are reallocating up to 40% of advanced wafer capacity from NAND to HBM production. NAND capex in 2026: $22.2B (+5% YoY) vs DRAM capex $61.3B (+14%). Samsung allocated only ~$2B of $73.2B total capex to NAND. This diversion is structural, HBM margins (60%+) exceed NAND margins, and creates a durable supply deficit that is not voluntary discipline (which can reverse) but economic prioritization (which persists until HBM margins compress).

### 2. AI Inference Storage Demand (Current, Accelerating)
By 2026, 1 in 5 NAND bits goes to AI applications, contributing 34% of total NAND market value. Enterprise SSD is now the leading NAND application segment by revenue. Hyperscaler capex exceeds $600B in 2026 (+36% YoY). Key demand vectors:
- Model weight storage: Llama 3.1 405B requires ~810GB in FP16; thousands of replicas across inference fleet
- Training checkpoints: 105GB–18TB per save, every 1–4 hours
- Data pipeline staging: pre-processed training data requires high-bandwidth read-optimized storage
- Jevons Paradox: TurboQuant-style inference efficiency → more concurrent users → more aggregate storage

#### NAND-in-AI Architectural Framework

The intuition that NAND is a small share of AI silicon is correct: in a 2026 GPU server, BOM is roughly $200K of GPUs (8x B200), $40K of HBM (already on-package), $20K of DRAM, and $5–15K of NAND SSDs. **NAND is currently 2–6% of AI server BOM.** The question is what shifts that share upward over the inference era.

**Three architectural inflections drive NAND share growth in AI BOM:**

1. **Inference storage scale-out (current).** Training scales by GPU count; inference scales by storage capacity. Each LLM serving instance loads model weights from NAND into HBM at startup. A 1,000-GPU inference cluster running mixture-of-experts (MoE) needs 50–200TB of NAND just for weight checkpoints, and the next generation needs 2–5x more. Inference deployments are 60%+ of AI compute spend in 2026 and growing, directly inflecting NAND demand.

2. **HBF tier (2027+).** The architectural shift that changes NAND share from "small percentage" to "structural memory tier" is HBF. HBF moves NAND onto the GPU package at HBM-class bandwidth, blurring the boundary between memory and storage. A B200-class GPU with 192GB HBM today might pair with 1.5TB HBF in a Rubin-successor system: that's 8x the on-package memory budget at 1/10th the cost. Per-server NAND content jumps from 2–6% of BOM to potentially 15–20% as HBF capacity displaces some HBM and replaces some DRAM tier.

3. **KV cache offload + RAG context (2026–2028).** Long-context inference (1M+ tokens) generates KV caches measured in TB. Storing these in HBM is economically prohibitive; storing in standard SSD is latency-prohibitive. The intermediate tier (HBF or PCIe-attached flash modules like Kioxia GP Series) becomes the natural home, and NAND consumption per inference query grows from MB-scale (model weight share) to GB-scale (full KV cache + RAG context window).

**Quantification of NAND share in AI memory spend:**

| Era | Total AI memory spend | NAND share | NAND $ in AI |
|:----|:------------------------|:------------|:--------------|
| 2024 (training-dominated) | ~$30B (HBM-dominated) | ~12% | ~$3.5B |
| 2026 (inference-shifting) | ~$80B | ~22% | ~$17.5B |
| 2028E (HBF Gen 1 + inference) | ~$130B | ~30% | ~$39B |
| 2030E (HBF Gen 2 + multi-modal) | ~$180B | ~38% | ~$68B |

**NAND share doubles from 2024 to 2030 in AI memory.** The inflection tracks (a) inference workload share growth, (b) HBF productization, and (c) per-query memory consumption growth from text-only to multi-modal. Most sell-side AI memory models forecast HBM TAM but treat NAND as a fixed-share residual. The HBF integration is what changes the structural ratio, and consensus models do not yet incorporate HBF as a real product.

> [!question] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *What is the use case for NAND in AI workloads, conceptually this should be a small share of silicon vs. other types of processors/memory. What is the architectural changes if any that inflects NAND as a share of total AI processor/memory spending.*
>
> **Response:** NAND is currently 2–6% of AI server BOM (~$5–15K of $300K+ servers). Three architectural inflections drive share growth: inference scale-out (current — 60%+ of AI compute spend), HBF tier (2027+, brings NAND onto GPU package at HBM-class bandwidth), and KV cache offload + RAG context (long-context inference creates TB-scale KV caches). NAND share of AI memory spend doubles from 12% (2024) to ~38% (2030E). The HBF integration is what changes the structural ratio — sell-side AI memory models do not yet incorporate HBF as a real product. See §Macro Shifts → 2. AI Inference Storage Demand → NAND-in-AI Architectural Framework.

### 3. QLC Transition (Accelerating)
QLC (4 bits/cell) delivers ~33% higher density than TLC (3 bits/cell) at lower cost per bit, but historically suffered endurance limitations. SK Hynix/Solidigm's 51% QLC market share reflects enterprise acceptance inflection. SK Hynix 321L QLC NAND is now in mass production (world's first at this layer count), with consumer shipping in H1 2026 and 244TB enterprise SSD on track for 2026. QLC share of client SSDs forecast to grow from 22% (2025) to 61% (2027). YMTC's 4,000 P/E QLC claim (matching TLC endurance, X3-6070 at CFMS 2024) is lab-validated but yield-dependent at production scale, not a guaranteed production-wide specification. SK Hynix is now ramping QLC at headquarters alongside Solidigm, driving organizational synergy for the enterprise QLC push.

### 4. NAND Pricing Supercycle (Rate peaked Q2 2026; contract decline dated to 2027)
| Quarter | NAND Contract Price Change (QoQ) | Key Driver |
|:--------|:--------------------------------|:-----------|
| Q3 2025 | +20–25% | AI enterprise SSD demand ramp |
| Q4 2025 | +30–40% | Supply cuts + year-end hyperscaler procurement |
| Q1 2026 | +55–60% (enterprise SSDs +53–58%) | All 2026 production sold out; LTA negotiation; client SSDs +40% QoQ (largest rise among NAND products) |
| Q2 2026 | +70–75% (TrendForce) | Peak pricing; 2027 allocations being negotiated |
| Q3 2026 | +10–15% forecast (eSSD +20–25%) | Consumer buyers at affordability limit; capacity shifted to eSSD |
| Q4 2026 | +8–13% (cut from +15–20%) | Chinese CSP eSSD order cuts; consumer device downgrades |
| Q1 2027E | 0 to −5% (phone/PC −5 to −10% per BofA) | Spot −20%+ in Nov 2026; module-maker destocking |
| Q2 2027E+ | All categories declining, widening through 2027 | 2027 bit supply +25–30% vs demand growth below it |

Sources for the 2026 H2 and 2027 rows: [TrendForce 3Q26 forecast](https://www.trendforce.com/presscenter/news/20260703-13134.html), [TrendForce 19 Nov 2026](https://www.trendforce.com/presscenter/news/20261119-13314.html), [[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]]. Enterprise SSD contracts are not expected to fall in step with the blended figure, which is why the cycle now reads as a server-mix variable rather than one price.

1Tb TLC die: $4.80 → $10.70 (+123%) in 6 months (H1 2026). 30TB enterprise TLC SSD: $3,062 → $10,950 (+258%) in 9 months. NAND demand growth 2026: 20–22% YoY vs supply growth 15–17%, a widening deficit. No meaningful new NAND fab capacity until Micron Fab 10B (Singapore, H2 2028). Phison CEO: NAND prices "more than doubled" and all 2026 production sold out; "supply will remain deficient for a few years." Kioxia exec: sold out for 2026, likely through 2027; LTAs extending into 2027–2028 scope. Cloud hyperscalers (Microsoft, Google, AWS) have locked in long-term NAND contracts, some already negotiating 2027 supply allocations, leaving less available for consumer market. These were the April 2026 supports; by December 2026 the demand half has been revised (SK hynix's CFO puts 2027 NAND bit demand at high-teens %, Morgan Stanley at +23% against +30% supply, Goldman deepened its 2028 NAND price decline to −21% from −14%) while HPE and Samsung still describe constraints into 2028, so the disagreement is about how far enterprise contracts insulate producers from a consumer-led glut rather than about whether a glut forms.

### 5. Geopolitical Bifurcation (Structural)
The NAND market is splitting into two supply pools:
- **Western pool**: Samsung, SK Hynix/Solidigm, Kioxia, Micron, SanDisk: serves global enterprise + western consumer
- **Chinese pool**: YMTC: serves China domestic + non-aligned markets
- These pools have different pricing dynamics, qualification requirements, and regulatory constraints
- Samsung licensing YMTC's hybrid bonding IP for V10 NAND creates a technology flow (YMTC → Samsung) that complicates the bifurcation narrative

### 6. HBF Category Creation (Emerging, 2027–2030+)
If HBF succeeds, it creates a third memory tier (HBM → HBF → SSD) worth $12B+ by 2030 and potentially surpassing HBM by 2038 (per KAIST Prof. Joungho Kim). This would structurally increase NAND demand as HBF consumes NAND die at premium ASPs. Every HBF stack requires 16 layers of NAND die: net new demand, not cannibalization of existing SSD volume.

### 7. Adjacent Technology Threats and Substitution Risk

Memory tier architecture is contested by multiple emerging technologies. Most fail to scale, but each warrants tracking for substitution risk against NAND's enterprise SSD and HBF positioning.

| Technology | Tier position | NAND threat | Status |
|:-----------|:---------------|:-------------|:-------|
| **CXL memory pooling** | Below HBF, above SSD | Adjacent (different tier) | Microsoft Azure first deployment Nov 2025; CXL 3.0 disaggregation 2027+. See [[Research/2026-03-14 - CXL Technology Adoption]] |
| **Computational storage** | At-storage compute | Reduces inference compute, not capacity | Samsung SmartSSD, ScaleFlux, Pliops shipping; niche workloads |
| **MRAM / STT-RAM** | DRAM-replacement aspirations | None at scale (>100x capacity gap vs NAND) | Embedded only; commercial scale unlikely before 2030 |
| **3D XPoint (Optane)** | Discontinued 2022 | None | Failed; Intel/Micron exited |
| **FeRAM (Ferroelectric)** | Embedded niche | None at scale | Industrial/automotive sub-256MB only |
| **Holographic / DNA storage** | Cold archival | None for hot/warm data | Research stage; 10+ years from commercial scale |
| **Phase-Change Memory (post-Optane)** | Storage-class memory | Marginal | Stuck at small scale; no scaling path identified |
| **PIM/PNM (Samsung HBM-PIM, SK Hynix AiM)** | In-memory compute | Could compress total memory traffic | Limited to specific kernels currently |

**The substitution threat that matters: CXL memory pooling.** CXL is positioned BELOW HBF and ABOVE SSD; it does not substitute for NAND but does substitute for some near-memory cache applications. Microsoft Azure launched the first public cloud CXL-attached memory instances Nov 2025; 25% of Azure DRAM is stranded at any moment, and CXL pooling could cut server costs 4–5%. **Net impact on NAND demand: neutral to mildly positive**: CXL deployments require backing storage and memory hierarchy expansion increases total memory spend rather than redistributing it.

**The "next Optane" red herring**: Three structural conditions distinguished Optane's failure: (1) Intel-proprietary technology, (2) single-fab production constraint at the Dalian plant, (3) vague value proposition vs existing tiers. HBF inverts all three: multi-vendor OCP-standardized, NAND-fab-scalable, concrete $/inference savings. Computational storage and MRAM share Optane's failure pattern (proprietary, niche, vague ROI); HBF does not.

**The tail risk: in-memory compute (PIM/PNM)**. Processing-in-memory and processing-near-memory move compute closer to data, potentially reducing memory traffic 10–100x for specific workloads. If PIM/PNM scales to general-purpose inference (currently kernel-limited), HBM and HBF demand could compress. Probability of material impact before 2030: low, but the engineering scaling path is unclear, not blocked, making this the most consequential medium-term tail risk to monitor for the broader memory thesis.

---

## Investor Heuristics

For SK hynix the read-through runs through Solidigm’s enterprise mix, not the spot price alone. The reported cancellation of its New York NAND plan removes prospective capacity, not installed bits this quarter. A wafer correction spreading into lower like-for-like enterprise drive contract prices and delayed customer take-downs would weaken the margin case; a Kioxia buyback or a new listing would not establish that change.

### What Is Priced In

1. **NAND upcycle through 2026, and since November a 2027 contract turn**: at April 2026 SanDisk (~$944, 10.5x FY2027E EPS) and Kioxia (~¥35,950, 7.3x forward P/E) priced a multi-quarter pricing supercycle. By early December 2026 the tape has started pricing the curve rather than the demand, with SanDisk at ~$1,582 (−5.5% over three months, after −12.5% on the 20 November TrendForce cut) and Kioxia at ¥17,505 (−21.7% over three months, ~¥15.4T market cap) per the Live Portfolio and 285A thesis, so the consensus debate has moved from 'how long does the shortage last' to 'how much of the 2027 decline do contracts absorb'; the per-share bases across these dates are not reconciled in the vault, so the comparison is directional only.
2. **Enterprise SSD demand from AI**: Consensus recognizes that AI inference drives SSD demand. This is not a differentiating insight.
3. **YMTC as a risk factor**: Most analyst models include YMTC capacity additions as a 2027–2028 bear case.

### What Is Not Priced In (Non-Consensus)

1. **HBF as a real category, not a science project.** The market treats HBF as speculative optionality (similar to Intel Optane pre-launch skepticism). But Optane was Intel-proprietary; HBF has OCP standardization backing from SK Hynix + Samsung + SanDisk. SK Hynix's H3 simulation data (2.69x perf/watt, 18.8x batch size) is the kind of concrete improvement GPU buyers optimize for. If HBF delivers even half its projected economics, it creates $5–15B in net-new NAND demand at premium ASPs by 2030. The market assigns near-zero probability to this scenario in SanDisk's valuation; it's a free call option at current prices.

2. **YMTC is a consumer price threat, not an enterprise disruptor, and the market conflates the two.** Sell-side reports lump "Chinese NAND supply risk" into a single bear case without distinguishing consumer vs. enterprise exposure. Enterprise SSD qualification barriers + Entity List + AI-specific product requirements create a 3+ year moat around western producers' highest-margin segment. YMTC's incremental supply primarily compresses consumer ASPs, which is actually bullish for SanDisk/Kioxia's mix shift toward enterprise.

3. **The NAND supply deficit is structurally different from prior cycles.** Historical NAND shortages were resolved within 12–18 months as producers added wafer starts. This shortage is driven by HBM diversion (structural, not cyclical) + no greenfield fabs until H2 2028 + all 2026 production sold out + 2027 allocations already being negotiated. The April forecast of a market-wide gap through 2028 no longer survives: TrendForce has contracts declining from Q1 2027 on 25–30% bit growth delivered through conversions, which leaves the surviving form of the claim as an enterprise-only one (contracted eSSD prices holding while blended prices fall) rather than an industry-wide deficit through 2028.

> [!question] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *Why does memory companies not just increase both HBM/DRAM spending alongside NAND since both are in shortage. Why is investment in either mutually exclusive, is this due to management attention, building space shortage, or equipment/labour shortage.*
>
> **Response:** Five constraints — cleanroom space, EUV scanner allocation, equipment lead times, engineering talent, and capital opportunity cost. The dominant binding constraint is capital opportunity cost (#5): HBM ROIC is ~2x NAND ROIC at current pricing, so allocating to NAND is value-destructive at the corporate level even if accretive at the segment level. The NAND supply deficit is mathematically protected as long as HBM margins exceed ~35% — making HBM gross margin trajectory the single best leading indicator of NAND cycle exit timing. See §Competitive Dynamics → Capital Allocation Framework → Why HBM and NAND Capex Compete.

4. **Kioxia's CBA architecture advantage is systematically undervalued because investors use layer count as the primary comparison metric.** CBA delivers 15–20% higher density per layer, meaning Kioxia's 218L BiCS8 is density-competitive with Samsung's 286L V9. When BiCS10 (332L) enters production in 2026, Kioxia will have both the density and layer count advantage. The die-supply model further amplifies margins by eliminating SSD assembly costs.

> [!question] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *Does Kioxia (and in turn Sandisk)'s density advantages translate to cost per bit advantages also given they use less wafers and layers to achieve the same storage amount. Whats the tradeoffs of their architecture to achieve this benefit.*
>
> **Response:** Yes — CBA delivers ~12–15% structural cost-per-bit advantage by putting peripheral CMOS UNDER the array (100% of die area becomes memory cells vs ~75% for charge-trap). Tradeoffs: bonding yield risk, higher capex per wafer (offset by lower wafer count needed), process integration complexity, and cell-isolation thermal effects (solved at BiCS3+). Net positive across production lifecycle, amplified by Flash Ventures JV cost-sharing. The advantage flows to SanDisk's gross margin via cost-plus wafer access without SanDisk having to operate CBA itself — making 65–67% guided GM supportable rather than transient peak-cycle. See §Product-Level Analysis → CBA Architecture: Cost-Per-Bit Economics and Tradeoffs.

5. **Samsung's NAND underinvestment is a feature, not a bug, for the industry.** Samsung allocated only $2B of $73.2B capex to NAND (~10%, unchanged from 2025), prioritizing HBM and foundry. Samsung has historically used countercyclical NAND investment to crush competitors' margins. The fact that Samsung is not doing this, despite having the balance sheet, signals that HBM returns are sustainably higher than NAND returns. This is the strongest signal that NAND pricing discipline is structural.

6. **Samsung's V10 dependency on YMTC hybrid bonding IP is an unprecedented vulnerability the market hasn't processed.** Samsung, historically fully self-reliant in NAND technology, is licensing wafer-to-wafer hybrid bonding patents from an Entity List company for its V10 (420-430 layer) next-generation NAND. V10 production line construction begins March 2026, mass production targeting October 2026. If geopolitical tensions escalate or licensing is disrupted, Samsung's V10 timeline is at risk. No prior Samsung NAND generation has depended on external IP. This creates a novel risk for the #1 producer and a novel advantage for Kioxia (CBA, no external IP dependency) and SanDisk (shared CBA architecture through JV).

7. **NAND now has a supplier-set price governor, and the equities sell the second derivative before the level.** (added 2026-11-01) Kioxia's president told sales not to push another ~70% increase on data-center customers ("even hyperscalers have limited budgets"), and its LTAs (2027 ~fully allocated, 2028 >50%) carry undisclosed price terms; SanDisk's NBM book (~half FY27 bits [1×]) comes with a flat margin guide. Consensus reads flat guides as "the peak"; the better read is that deficit and pricing have decoupled — the deficit can persist through 2027 while earnings plateau because suppliers are trading price velocity for contract duration. SK hynix's CFO puts 2027 NAND bit demand at high-teens % vs mid-20s % for DRAM, so NAND's durability rests on enterprise/DC NAND carrying weak phones and PCs ([[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]], [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]], [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]).

8. **The NAND margin debate has moved from price to contract enforceability, and the sell side disagrees on volume.** (added 2026-11-20) Sandisk says ~2/3 of FY28 revenue will sit under hyperscaler contracts structured for ≥80% GM, with deposits out to 2029–31 [2 sources] ([[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]]); Morgan Stanley models 2027 NAND bits at +23% demand against +30% supply and cut 2027 NAND WFE [1×] ([[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]). Both can be true: contracted volume protects the contract holders while the uncontracted pool (client, China, smaller buyers) takes the glut. Consensus prices the equities on spot; the edge is pricing contract coverage and the counterparty's incentive to renegotiate when spot falls below an 80%-GM contract price.
9. **The NAND contract turn is now dated to Q1 2027, and the marginal buyer is Chinese cloud.** (added 2026-11-21) TrendForce cut Q4'26 NAND contract growth to +8–13% (from +15–20%) and sees Q1'27 flat to −5% with declines widening through 2027, a quarter earlier than its 19 Nov call; consumer spot fell ~20% in a month first (Industry - Semiconductors #9: spot leads contract). NAND contract prices had already fallen 20.8% over two months by the end of December 2026, the sharpest drop of the year [1×: TrendForce DRAMeXchange via Yonhap and wccftech.com] ([[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]]). Sigmaintell likewise described general-purpose NAND as showing signs of oversupply while mobile DRAM prices rose [1×: Sigmaintell via Seoul Economic Daily, invezz.com] ([[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]); it is not disclosed whether enterprise SSDs, the category TrendForce still considers stable, shared the decline. Consensus still prices NAND as a straight-line AI-storage beneficiary; the tape (SNDK −12.5% on 20 Nov) says the market has started to price the curve, not the demand. The counter-signal is Apple locking supply with +$33B of purchase obligations and longer contracts, which argues the 2027 reset is shallower than a classic consumer-led glut ([[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]]; [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]]).
10. **Samsung's Xi'an conversion is the 2028 supply variable.** (added 2026-11-24) Seoul Economic Daily reports Samsung will lift ninth-generation NAND at Xi'an X2 to 50,000–60,000 wpm from ~10,000, tools arriving around February 2027 and conversion done by November 2027 [1×: via Semi Doped], above the 40k wpm by December 2027 logged from Reuters in October. Combined with the Q1 2027 contract-turn call, it shifts the duration debate toward 2028 supply rather than 2027 demand. Cross-thesis sweep: contradicts SNDK and 285A supply-discipline assumptions (both direct targets, Log entries landed); validates NAND conversion tooling (LRCX) ([[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]).
11. **NAND turns first: TrendForce has prices falling in 2027, and Xtacking IP is now licensed by both Korean majors.** (added 2026-11-26) TrendForce cut 2027 NAND revenue after Chinese cloud order cuts and sees NAND prices falling as supply grows; consumer device cuts (PC, phone) remove demand on top [1×: Semi Doped citing TrendForce]. Nikkei reports Samsung and SK hynix licensed parts of YMTC's Xtacking wafer bonding to avoid disputes, which says YMTC's 12,000+ patents are hard to design around in the bonded-CMOS architecture family that includes CBA [1×]. The market still prices NAND margins off 2026; the 2027 price path and any CBA licensing exposure are the variables ([[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]).

**2027 mild oversupply pulled forward (2026-12-24):** TrendForce (secondary report via Tom's Hardware; no absolute prices or percentage forecasts) now sees mild NAND oversupply in 2027, NAND contract prices dropping by 1H 2027, and slowing eSSD demand growth as US BIS remote-access rules squeeze CSP cash flows, alongside spot prints showing 512Gb TLC wafers down >20% and Japanese consumer Buffalo SSDs down 60% [1×: TrendForce via Tom's Hardware] ([[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]]). This pulls the oversupply call forward from 2028 and tests both [[Theses/SNDK - SanDisk]]'s NBM floor durability on unfloored bits and [[Theses/285A - Kioxia]]'s client/consumer exposure.

**Wafer spot decline slows (2026-12-25):** 512Gb TLC averaged $9.236 in TrendForce's 23 Dec survey, down 1.48% on the week. Sellers are holding firmer, but bids remain below what they accept and volume is weak, so this is an early sign of a floor, not a recovery [web: trendforce.com, finance.biggo.com] ([[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]]).

---

## Memory Tier Architecture (2026–2030)

```
    ┌───────────────────────────────────────────────────┐
    │              AI INFERENCE SERVER                   │
    │                                                   │
    │  ┌─────────┐  ┌─────────┐  ┌──────────────────┐  │
    │  │   GPU   │──│   HBM   │──│   HBF (2027+)    │  │
    │  │(Compute)│  │(Hot Data)│  │(Warm Data / Model│  │
    │  │         │  │ 24-144GB │  │  Weights)        │  │
    │  │         │  │$8-10/GB  │  │  512GB-1.5TB     │  │
    │  │         │  │~2 TB/s   │  │  ~$1/GB          │  │
    │  └─────────┘  └─────────┘  │  1.6-3.2 TB/s    │  │
    │                            └──────────────────┘  │
    │                                                   │
    │  ┌──────────────────────────────────────────────┐ │
    │  │          Enterprise SSD (Cold/Bulk)           │ │
    │  │          61-245TB per drive                   │ │
    │  │          $0.10-0.20/GB                        │ │
    │  │          14-28 GB/s sequential                │ │
    │  └──────────────────────────────────────────────┘ │
    └───────────────────────────────────────────────────┘
```

HBF's value proposition is architectural: it enables model weights (which are read-mostly) to sit on the GPU package at 100x the capacity of HBM and 10x the bandwidth of SSDs, at 1/10th HBM's cost. The inference economics are compelling: fewer GPUs per deployment, lower power, higher batch sizes. Plain NVMe is already taking part of the inference-cache workload: MiniMax open-sourced MFlashKV on 7 December 2026, Google retains Gemini API cache on encrypted SSDs, and Nvidia worked with Kioxia on a rack with 144 Kioxia SSDs [1×: finance.biggo.com]. With memory estimated at one-third of AI data center costs [1×: finance.biggo.com], this tiering adds NAND bit demand, but BigGo expects 2027 NAND growth from shipments rather than price increases; six or seven NAND competitors, with no leader above 30% of revenue, make it unlikely that displaced DRAM revenue carries its margin into flash ([[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]).

---
PhotonCap (16 Aug 2026) splits the same diagram on two axes. **Process:** layer-count and wafer-bonding are still cost (SSD + PCIe); only TSV/package stacking (HBF, 8-Hi/16-Hi on a logic base, UCIe, HBM4 footprint) changes the interface to a parallel memory bus. **Placement:** beside = on-package HBF (wall: beachfront: one HBF seat is one HBM seat dropped); above = Samsung zHBM (wall: heat: DRAM in the ~1 kW path); beyond = the same HBF stack across an optical link (wall: energy-per-bit, and the only wall time/technology can lower). NAND microseconds are why beyond is physically allowed (~1/100 of access time for 2 m + conversion). End-state is tiering, not a knockout: hot on HBM + a small on-package HBF allocation; warm on rack-distance optical capacity. The increment accumulates on optics. Micron is not in the consortium but two Tokyo NVEG TSV/HBM-like postings are circumstances of preparing the same physical structure outside the standard. Per [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]].
## Related Theses
- [[Theses/PSTG - Pure Storage]]: Enterprise storage platform dependent on NAND supply/pricing
- [[Sectors/Semiconductor Capital Equipment]]: Equipment demand from 3D NAND scaling (LRCX etch, AMAT deposition)

## Watchlist
- **Samsung Electronics (005930.KS)**: NAND market leader (29.3% Q2 2026) but NAND is <15% of revenue. HBF late entrant. Monitor V10 volume confirmation (unveiled Aug 2026), the Xi'an V9 conversion (tools ~Feb 2027, done ~Nov 2027) and whether P5 Phase 2 receives a NAND purchase order.
- **Micron (MU)**: NAND is ~25% of revenue; HBM is the investment thesis. Now #3 in NAND revenue (15.1%, Q2 2026) with the 245TB 6600 ION shipping since May 2026; monitor G11 400+L timing (2H27) and Singapore NAND fab (2H28) as 2028 supply inputs.
- **Solidigm (SK Hynix subsidiary)**: QLC enterprise SSD leader. US IPO halted in October 2026 on dual-listing pressure; the proposed $45B New York NAND fab was dropped after US approval for the China expansion failed to materialise; this was not a DRAM fab. Monitor 321L QLC ramp, the Taiwan DC SSD ODM site (shipping from Dec 2026) and SK hynix's ~14% Kioxia stake.
- **YMTC (private)**: Monitor Phase III ramp (and its DRAM split), Fab 4, the early-2027 STAR Market IPO and any Entity List status changes. Key proxy for consumer NAND pricing pressure.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this sector. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the sector evidence above, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]]
- **Triggers that fired**:
  - Industry Semiconductors #8 · architecture remap: hypothesis: “stacking NAND” is three processes (layer-count, wafer bonding, TSV/package) × three seats (beside/above/beyond); only TSV-HBF changes the interface, and the increment of capacity once beachfront fills sits on optically connected flash (per [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]).
  - VLM §1 interface/standard: hypothesis: OCP HBF + UCIe is a standard others can implement (SNDK+SKH co-lead, not own); the layer is the memory-bus seat, not the NAND brand.
  - Generalist [G-3] mean-reversion vs trend: hypothesis: NBM/enterprise LTAs can look structural while HBF remains a 2027 sample / FY30 $0 line; do not reclassify NAND as a compounder on the OCP spec alone.
  - Industry Semiconductors #9 · spot leads contract: hypothesis (added 2026-12-03): consumer spot fell ~20% in a month and 512Gb wafers −32% QoQ in November 2026 before TrendForce moved contracts to 0 to −5% for Q1 2027, so the sequence is running to template and the sell-side capitulation point would fall around Q1–Q2 2027; test is whether enterprise contracts break the propagation chain or merely lag it.
  - Industry Semiconductors #17 · supply inelasticity, challenged: hypothesis (added 2026-12-03): the April note leaned on 'no greenfield until 2028', but 2027 bit growth of 25–30% arrives through layer migration and brownfield conversion inside existing shells, so in NAND the elastic supply lever is node migration, not new fabs; the model holds for greenfield timing and fails for bit timing.
- **Disconfirming check**: Models agree HBF is a real category and a free-ish call at cycle-peak NAND multiples; hunt the bear: first-gen on-package HBF absorbs KV-cache so the increment never leaves the package, or CPO energy-per-bit stalls (OFC next March). Single falsifier: 2027 customer samples slip again and optically connected flash appliances do not appear in a hyperscaler BOM.

## Related Research

- [[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]]

- [[Research/2026-10-17 - 000660 AMAT LRCX KLAC - SK Hynix US Factory Dalian Equipment Export Approval - news]]: SK Hynix US fab ↔ Dalian Mod B tool-export approval

- [[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]]

**2026-10-15 sync delta.** Counterpoint: **YMTC #3 global NAND shipments Q2 2026 at 14%** (Samsung 25%, SK hynix 22%; #2 if Solidigm separate), still **#5 by revenue** on consumer mix — volume challenger arrived before ASP/mix parity; eSSD ~39% of YMTC revenue by 2028 is the forward mix test. Soft spill from CXMT DRAM rout into NAND names is perception-only. Cross-thesis: validates volume-pressure on [[Theses/285A - Kioxia]] / [[Theses/SNDK - SanDisk]] incumbent ranking assumptions. Per [[Research/2026-10-15 - SNDK 285A - YMTC Q2 2026 Third Global NAND Shipments Counterpoint - news]].

- [[Research/2026-09-17 - SNDK 285A - YMTC Wuhan Fab3 Final Pre-Production - news]]: YMTC Wuhan Fab3 final pre-production
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]

- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]

- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]
- [[Research/2026-08-28 - SNDK 285A - HBF Capacity Tier Not HBM Replacement Hot Chips - news]]
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]

- [[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]]: Deep research on 3 key industry questions: YMTC enterprise disruption (widening gap), HBF viability (5 de-risking signals), product moats (5 identified)
- [[Research/2026-04-15 - SNDK - Investment Evaluation]]: Post-separation pure-play NAND analysis, HBM exclusion as limitation
- [[Research/2026-03-31 - SanDisk Valuation Assessment]]: Supply-demand structural analysis, NAND pricing dynamics
- [[Research/2026-01-18 - SNDK - Gemini AI Investment Canvas]]: HBF technology deep dive, SanDisk AI storage thesis
- [[Research/2026-01-17 - SanDisk HBM and NAND in AI]]: SanDisk peer comparison, WDC HDD separation analysis
- [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]]: TurboQuant NAND demand impact (category error analysis)
- [[Research/2026-03-27 - Semis - Gemini TurboQuant Memory Canvas]]: Technical deep-dive on inference efficiency and memory markets
- [[Research/2026-03-14 - CXL Technology Adoption]]: CXL memory tiering above SSD layer
- [[Research/2025-11-27 - HBM4 Breakthroughs and Yields]]: HBM vendor dynamics, YMTC hybrid bonding patents
- [[Research/2025-11-01 - DRAM HBM Competitive Dynamics]]: Samsung/SK Hynix/Micron memory competitive analysis
- [[Research/2026-01-15 - AI Compute and Memory Demands - HBM Shortage]]: HBM shortage and NAND demand implications
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Iran War naphtha disruption → Japanese PR/BARC supply risk at Yokkaichi/Kitakami (Flash Ventures JV) and Japanese Kioxia/SanDisk fabs specifically; PCN requalification cycle ~1 year
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: NAND capacity growth <DRAM (low double digits vs 20-30%); supply deficit durability through 2027+; die-supply positioning reinforced for Kioxia

- [[Research/2026-08-13 - SNDK 285A - Kioxia SanDisk 2Tb QLC BiCS9 - news]]
- [[Research/2026-08-14 - SNDK - Investor Day 2026 FY28-30 Model - news]]
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]: NBM $93.9B / 10 agreements / 80% floor-GM; HBF tape-out, samples 2027, $0 in FY30 model
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: beside/above/beyond × three meanings of stacking; OCP spec + Meta; increment of capacity is optical
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Aschenbrenner 55.6% SNDK+MU unhedged after put-strip; crowded tape, not a product confirmation
- [[Research/2026-08-15 - SNDK - Stress Test]]: Insight #1 HBF date 2027; Insight #2 vs 80% NBM; deepen Insights
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: mixed HBF(+HBM) base; Google ~89% of $0.95B; Rubin not the swing customer
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: SNDK 5.5% still sampling-stage HBF, not storage revenue

- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: HBF 25× α gap; attach off high-batch Pareto; 9× NAND conversion if category works
- [[Research/2026-08-27 - 285A SNDK - Kioxia Kitakami 1T Yen Fab - news]]
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]]
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: 19-layer AI-infra coverage map; NVIDIA guidance as spreading bottlenecks
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Hot Chips Day 3: Spectrum-X multiplane, BlueField-4, Jalapeño process/moat, MX1 CXL
- [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]]: SK Hynix largest Kioxia holder; Solidigm IPO not withdrawn
- [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]: TrendForce Q1 NAND forecast lift to +55-60% on DC/eSSD — demand-signal
- [[Research/2026-08-30 - 285A SNDK - 31B Japan NAND Kitakami Fab3 FY2029 - news]]: Flash Ventures Y5T/~$31B through 2032; Kitakami Fab3 FY2029 + Y243B METI

- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: S5 foundry→memory conversion (logic, not NAND-tool-to-DRAM); HBM LTA colour not a SanDisk NBM print

- [[Research/2026-09-02 - 000660 285A - SK Hynix Japan Memory JV Feasibility - news]]: SK Hynix Japan memory JV feasibility study only (Chey power/water); no fab/partner/bits; Kioxia stake open
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: $31B Kioxia–SanDisk Japan NAND gov-contingent

- [[Research/2026-09-05 - 000660 SNDK 285A - TrendForce Enterprise SSD Revenue Doubles 37B 2Q26 - news]]: Top-5 eSSD $37.59B (+103.6% QoQ); SKH/Solidigm, SanDisk QLC ramp, Kioxia 218L NA-CSP qualify

- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — Phison worst-ever 2027 NAND shortage messaging + Chey Asahi Kioxia "one option"; Vik wait-and-see

- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: CCSH (YMTC parent) SSE first-round STAR inquiry ~¥33.3B/~$4.9B; Xtacking 4.0 267L; ~14% bits #3 / revenue #5; enterprise+1260H overhang
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA — HBF niche = long-context multi-turn KV; hard to size; not a 2026 EPS line for SNDK/285A
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: KB Securities — Samsung/SKH finished memory inventory <10 days; HBM4 ~3× wafer vs DDR; 2027 bit gap >10pp
- [[Research/2026-09-08 - 285A SNDK - Apple NAND LTA Kioxia 3-5yr No Cap - news]]: Apple→Kioxia NAND LTA 3–5yr no price cap (unconfirmed); allocation-over-ASP; foldable iPhone supply colour
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — Kioxia XL1 CXL flash-for-DRAM + CMX; Apple LTA colour

- [[Research/2026-09-10 - 000660 - CXMT HBM3E Yield Stuck Near 25pct - news]]: CXMT HBM stuck ~25% — NAND sleeve still exposed to China planar DRAM pricing intensity
- [[Research/2026-09-11 - 285A - Kioxia ASP Ceiling Denies SKH Tie-Up - news]]: Kioxia Ota ASP ceiling after +70% QoQ; rejects SKH three-way Flash Ventures fab tie-up
- [[Research/2026-09-11 - 000660 - SKH HBF San Jose R&D Team - news]]: SKH San Jose HBF productization vs joint OCP HBF spec — SanDisk co-author adjacency

- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: Kioxia 75%→79.5% OM path + SanDisk $93.9B NBM floor — NAND converting shortage into excess profit

- [[Research/2026-09-13 - 000660 SNDK 285A - DeepSeek V4.1 Flash KV Cache HBM Cut - news]]: DeepSeek V4.1 Flash SSD KV to 12.5% — Kioxia −6.99% epicenter; inference-NAND scare vs ≥72h persistent SSD context

- [[Research/2026-09-13 - MU 000660 NVDA - SemiAnalysis Long Live Short King 4hi HBM - deep-dive]]
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]
- [[Research/2026-09-19 - 285A SNDK - Kioxia 10B US ADR Placement Prep - news.md]]: Kioxia ≥$10B US ADR prep funding Japan NAND envelope
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — Kioxia halts further NAND ASP hikes (customer resistance)
- [[Research/2026-09-21 - 000660 - Samsung HBM4 80pct Yield Double Output - news]]: Samsung HBM wafer divert → commodity DRAM tightness (soft adjacency for NAND/eSSD tape; not named NAND print)
- [[Research/2026-09-26 - 000660 SNDK - Solidigm 150B IPO Bake Off - news]]: Solidigm bank bake-off / possible 2027 US IPO up to $150B — NAND capital-markets scale colour (sector: Memory & Storage → NAND Memory & Storage substring)
- [[Research/2026-09-26 - NET SNDK - Akamai 11p6B Anthropic Cloud Deal - news]]: Akamai CapEx raise incl. memory prepurchase for Anthropic CPU-cloud — non-hyperscaler NAND/memory demand colour
- [[Research/2026-09-27 - 000660 SNDK DRAM - Micron HBM Sold Out 22B Backlog Preview - news]]: MU preview — Munich YMTC 3D-NAND injunction (MU); server vs consumer memory bifurcation — soft NAND-cycle colour
- [[Research/2026-09-25 - NVDA 000660 MU - Semi Doped Daily Update September 25 - news]]: Semi Doped 25 Sep — YMTC vs MU patent NAND-cycle colour
- [[Research/2026-09-29 - DRAM 000660 SNDK - JPM HBM Shortage Through 2028 - analyst-report]]: JPM NAND/eSSD tightness + LTA floor vs oversupply-fade

- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 — NAND ASP/scarcity duration

- [[Research/2026-10-02 - AMAT 285A - Kioxia Joins Applied EPIC AI Memory - news]]: Kioxia–Applied EPIC AI-memory co-dev — stacking/materials partnership
- [[Research/2026-10-02 - 000660 DRAM - HBM ASP Double TrendForce 121pct - news]]: TrendForce HBM ASP double — assertive memory pricing soft support for NAND LTAs
- [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]]
- [[Research/2026-10-01 - Semis - P Equity WF6 Tungsten Lifecycle Chip Gas - deep-dive]]
- [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]] — MU DC SSD ~$10B/q (>2/3 NAND); DC SSD medium-high hardness; NAND bits mid-20s% CY27–28 (re-accel vs DRAM)
- [[Research/2026-10-06 - 000660 SNDK 285A - Solidigm Nasdaq Listing Minority Shareholder Block - news]] — Solidigm Nasdaq listing: Act minority block + planned KRX inquiry; proceeds for Solidigm facilities/R&D; would compete with Kioxia's spring 2027 listing
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]] — CXMT evaluating a Beijing NAND R&D/production line (market sources)
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]] — Big Three NAND greenfield 2H28+ (Micron Singapore NAND 2H28, SK hynix M17 Dec 2028); Samsung P5 Ph2 likely V10 NAND, no PO
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: W2W bonding easier than HBM die stacking because NAND industrialised it; SK hynix future forum proposing an HBF tier between DRAM and NAND
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct: BiCS Gen 10 1Tb TLC die close-up; Micron sues YMTC over 3D NAND technology
- [[Research/2026-10-09 - 000660 SNDK - Solidigm Taiwan DC SSD ODM Site Dec Shipments - news]] — Solidigm Taiwan DC SSD ODM site; Dec 2026 shipments
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]] — Micron Taoyuan strike auth; low NAND spillover colour
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]] — Damnang Micron Taiwan PI: MU Taiwan labor/strike-auth peer continuity watch under memory tightness
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]] — Semi Doped 8 Oct: SK Hynix NAND unit banks for 2027 US IPO — peer flash capital-markets read

- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]] — PhotonCap: Sandisk–SK HBF co-standard; samples→2027; zero named buyers; Oct 29 falsifier

- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]] — Broadcom capital-vs-memory scarcity-narrative touch only
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — NAND/eSSD + HDD CSP supply locks through 2027
- [[Research/2026-10-13 - 285A SNDK - Kioxia Sold-Out NAND Through 2027 TOPIX Reweight - news]] — Kioxia sold-out thru 2027; TOPIX FF step-up; BiCS8 LD4
- [[Research/2026-10-14 - 285A SNDK - SP Upgrades Kioxia to BBB Positive Outlook AI NAND - news]] — S&P Kioxia BBB-→BBB/Positive; EBITDA ¥7–8T FY3/27, ~¥9T FY3/28; ~50% LTA coverage rating-relevant
- [[Research/2026-10-14 - SNDK 285A - SP Upgrades SanDisk BBB From BB Plus 23B FCF FY27 - news]] — S&P SanDisk BB+→BBB/Stable; FY27 ~80% EBITDA, FCF >$23B; FV lease guarantees as debt, still net cash
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]] — Kioxia in AMAT EPIC innovation tier; SK hynix/Micron founding (HBM/DRAM/NAND scope)
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — MS: NAND equities −49% since 30 Jun; Kioxia+SanDisk 2027 capex flat vs YMTC +67%; tactical
- [[Research/2026-10-18 - 000660 SNDK 285A - Solidigm IPO Leads Goldman MS Lobbying Dilution Debate - news]] — Goldman/Morgan Stanley named Solidigm IPO leads; Bloomberg $10–15B raise / $100–150B value on ₩12.25T 1H26 revenue; "five-tier" governance critique
- [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]] — KeyBanc: NAND ~+20% QoQ Q4 2026; SanDisk LTAs with 8 customers; PC/phone memory supply −20–30% 2027
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]] — KB Securities: ~80% of Samsung 2027 memory output booked (100% HBM), HBM ASP +100–150% 2027, HBM4 to 80% of HBM revenue, 2027 OP ₩555T [EconoTimes/Korea Herald]
- [[Research/2026-10-20 - 000660 SNDK 285A - SK Hynix Drops 30pct Solidigm IPO Doubts FSS Dual Listing NPS Trim - news]] — SK Hynix −30% in a month: FSS says Solidigm US listing breaches dual-listing rules, Governance Forum demands halt, NPS trims to 7.32% [Benzinga/Edaily]
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]] — Micron CTO DeBoer: 4F² density edge 'a bit of a myth', 3D DRAM after 1-zeta; 2H27 roadmap 1-delta DRAM, 400+ layer G11 NAND, vertical HBM; supply tight ≥2 years [Stocktwits; vlsi.kr]
- [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]] — Lam Sep-Q: revenue $8.22B (+54% y/y) vs ~$8.13B, non-GAAP GM 52.4%; Dec guide $8.6B ±$0.4B vs ~$9B whisper (−~6% AH); CY26 WFE mid-$150B, prelim 2027 >$200B DRAM-led; China 26%→35% of revenue [Lam press release + MarketBeat/Investing.com]
- [[Research/2026-10-21 - 000660 SNDK 285A LRCX AMAT KLAC DRAM - Samsung SK Hynix Upgrading China Plants Xian 286L Dalian 240L NAND - news]] — Reuters: Samsung Xi'an 'Monami' ~200L→286L V9 NAND (5k wpm Dec 2026 → 40k wpm Dec 2027), SK hynix Dalian/Solidigm 192L→240L+ (possible 300L+ R&D), 'in close consultation with Washington'; licence status unknown; Omdia China NAND YMTC 38.5% vs Samsung 33.5%, SKH 17% [CNBC/Reuters; Investing.com]
- [[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]: SK hynix halts Solidigm pre-IPO round and US IPO review (23 Oct) under FSS/dual-listing pressure; SKHY ADR +~4% to $136.58 vs MU/SNDK +1–2% [24/7 Wall St; Korea Times]
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: SpaceX in talks for ~80,000 US cell sites (Crown Castle et al.) toward a fourth national carrier; big three down, towers up; OpenAI round cut $1.4T→$1.25T line [BigGo Finance, 1× wrap]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-24 - SPCX LRCX AMAT KLAC SNDK 285A - Citi SpaceX 90-Day Catalyst Watch Mizuho Buy Lam Pullback SLC NAND Terafab WFE - news]] — Citi opens positive 90-day Catalyst Watch on SpaceX (six catalysts incl. $/W 'above consensus', Flight 15, mobile, Grok cadence); Mizuho buy-the-pullback on LRCX (PT $360 from $365): 2027 revenue +37% vs ~30% consensus, ~90% NAND share claim (market undefined, 1×), Tesla Terafab WFE '10s of $B' early 2028 / $100B long-term [Investing.com]
- [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]] — Counterpoint preliminary: Q3 2026 global PC shipments 57M, −21% YoY / −13.8% QoQ; Q4 forecast −27% YoY, 2027 flat; memory prices named as the cause; despec and DDR4 revival [BigGo; Counterpoint; The Verge]
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]] — Google Cloud A5X bare-metal Vera Rubin NVL72 GA 'coming' November 2026: Virgo scale-out fabric, Managed Lustre with GPUDirect Storage, planned tiered KV-cache offload beyond HBM, sovereign EMEA regions, planned ceiling 960k Rubin GPUs, first customer Ineffable Intelligence [Converge Digest; Google Cloud blog]
- [[Research/2026-10-25 - 000660 285A - SK Hynix Reportedly Weighs 16T Won Special Dividend From Kioxia Gains - news]] — SK Hynix reportedly weighs ₩16T special dividend from Kioxia gain (~₩3.2T to SK Square); Kioxia −3.7%
- [[Research/2026-10-29 - 000660 SNDK 285A DRAM LRCX AMAT - Solidigm Plotting 45B US Flash Memory Factory Wants China Equipment Export Go-Ahead - news]] — Solidigm reportedly plotting a $45B first US NAND fab (up to $100B US total), funded via Dalian cash flow and conditional on a US Commerce licence to export upgrade equipment to Dalian (current licence expires 31 Dec 2026) [Bloomberg via Tom's Hardware / SEDaily]
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]] — SK hynix CFO: 2027 NAND bit demand high-teens % (DRAM mid-20s %); PC/mobile shipments to fall on memory cost
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] — Intel Q3: industry PC units −12% 2026 / −10% 2027 on DRAM/NAND price — client SSD volume headwind
- [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]] — Kioxia Q2 FY2026: flat ¥ guide (FX + DC shipment timing); mix-ASP mid-20% vs like-for-like low-30%; price restraint; 2027 allocated, 2028 >50% contracted, terms undisclosed
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]] — SanDisk Q1 FY27: $11.03B, 85.1% GM, Datacenter +61% QoQ, Consumer −29%; flat Q2 margin guide; NBM ~half FY27 [1×]; −13.5%
- [[Research/2026-11-02 - 285A SNDK DRAM 000660 - Kioxia Record Q2 Profit 80p4pct Operating Margin 2027 Allocated Half of 2028 Under LTA - earnings]] — Kioxia Q2 FY26: 80.4% GAAP OM (non-GAAP 80.2%, ~93% incremental), Oct–Dec ~80% plateau on FX; 2027 allocated, ~50% of 2028 LTA with remainder open, no price bands; K3 FY2029 phased
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]] — Micron Fab11E construction pause — peer capacity-slip adjacency for NAND/enterprise SSD
- [[Research/2026-11-08 - 000660 SNDK 285A - Solidigm and YMTC IPOs Stall as Enterprise SSD Booms While November NAND Spot Falls - news]] — NAND splits: eSSD >80% bits vs falling November spot; Solidigm/YMTC/Kioxia ADS listings stall
- [[Research/2026-11-08 - 000660 SNDK 285A LRCX AMAT KLAC - YMTC Fourth Wuhan Factory Targets 60-70pct Homegrown Tools - news]] — YMTC Fab 4 >300L DC/AI NAND, ≥60–70% domestic tools; Fabs 3–5 >2× capacity (2028+ bits)
- [[Research/2026-11-10 - 285A 000660 SNDK DRAM - AI Server Demand Reshapes NAND Market as Samsung SK hynix Kioxia Diverge - news]] — NAND splits by end market: eSSD 48% of Q2 bits; server mix (SKH ~70%) vs Kioxia ~30%+
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]] — Wccftech/AMD slide: MEXT AI page-tiering to NVMe cuts DRAM per server 20–75% at ~80–99% of all-DRAM perf (vendor, illustrative); Phase 1 EPYC + NVMe only, AMD IT 145→2,000 servers
- [[Research/2026-11-11 - 285A SNDK - Kioxia Locked-In Capacity Meets Shrinking TOPIX Tailwind 470B Yen - news]] — Ad-hoc News citing Nikkei: 30 Nov TOPIX-stage passive bid ~¥470B (from ~¥1T expected) on lower price; flat ¥1.995T Oct–Dec OP guide restated; '¥600B capex' unverified (vault ¥470B stands)
- [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]] — YMTC ~33B yuan STAR IPO targeted early 2027 amid the shortage [1×]
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]] — KCS 1–10 Nov: Korean chip exports +331% YoY; no NAND split [1×]
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]] — 456X Morning 14 Nov: Kioxia BiCS 10 332 layers (FAB2 2027), FAB3 2029; MS legacy deficits narrow by 2028 [1×]
- [[Research/2026-11-15 - 285A - Stress Test]] — Stress test: confirmed severity 3; write Conviction Triggers
- [[Research/2026-11-15 - SNDK - Stress Test]] — Stress test: confirmed severity 3; /deepen SNDK carried from 15 Oct
- [[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]] — BofA 13 Nov: NAND spot −20%; Q1 2027 blended NAND ASP seen down low-single digits (IT NAND −5% to −10%, enterprise flat/up) vs consensus ~+10%; DRAM holds +8%/+5%
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov Sector Watch: NAND spot −~20% in two weeks on weak consumer demand and rising YMTC supply (TrendForce).
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]] — Micron +6.63% on 19 Nov: 75% of 2027 capacity sold and $32B of multiyear agreements (TomorrowX, 18 Nov), but no product mix, price or cancellation terms; Investing.com attributes the move 'primarily' to Anthropic's $83 IPO ($1B Micron placement); Hynix and SanDisk >+5% premarket, so sector beta [2 sources: GuruFocus/Yahoo, Investing.com]
- [[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]] — Sandisk at the MS APAC Summit (19 Nov): data-center NAND +1,700% YoY to ~half of revenue; 8 hyperscaler NBM contracts with volume commitments structured for ≥80% GM each year, ~2/3 of FY28 revenue; deposits for 2029–31; mid-to-high-teens bit growth (not chasing demand); NAND replaces some DRAM uses at 20–40x lower cost; Kioxia JV ~30% more capital-efficient [2 sources: ad-hoc-news, Investing.com]
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]] — TrendForce: Q4'26 NAND contract +8–13% (from +15–20%), Q1'27 flat to −5%, widening 2027 declines on Chinese cloud eSSD cuts; SNDK −12.5% to $82.50; consumer spot −20%/month; 20–30% of capacity on legacy consumer-bound lines [2 sources]
- [[Research/2026-11-21 - 000660 285A - SK hynix to Convert Kioxia Bonds to Become Largest Indirect Shareholder - news]] — primary: SK hynix's 14.1% indirect Kioxia stake via SPC2 CB conversion; no buying/selling planned
- [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]] — Apple +$33B manufacturing purchase obligations ($89.7B) to secure DRAM/NAND; LTAs replacing short contracts (IDC)
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]] — Samsung DRAM/HBM booked through 2029 vs TrendForce Q1'27 NAND contract decline restated (echo); DRAM/HBM-over-NAND read
- [[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]] — SoftBank's dropped ~$1T SK hynix idea (sector: Memory & Storage); SK hynix's indirect Kioxia stake unaffected
- [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]] — Phison: NAND procurement bottleneck through H2 2027; NAND tool demand slipping to 2028
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: Samsung Xi'an X2 9th-gen NAND 10k → 50–60k wpm by Nov 2027; memory LTAs hold
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov: 2028 NAND roll-over (Goldman) vs constraints through 2H28 (HPE)
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]] — Semi Doped 25 Nov: TrendForce NAND prices fall in 2027; Samsung/SK hynix license YMTC Xtacking; consumer unit cuts
- [[Research/2026-11-26 - 000660 285A SNDK - SK Hynix Push to Expand Production Cooperation With Kioxia Hits Roadblock SanDisk 2034 Contract - news]] — Flash Ventures bars third-party production through 2034; SanDisk consent needed for any SK hynix–Kioxia tie-up; Kioxia outside HBF; 15% voting cap lapses 2028
- [[Research/2026-11-26 - SNDK 285A DRAM - Sandisk Investor Update NAND Has No Downside Risk Three AI Storage Opportunities Show Healthy Growth China Can Absorb Supply - news]] — SanDisk call via Citi: 'no downside risk', SLC ~4% effective-supply removal, China absorbs its own supply (contested), HBF samples early 2027
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: Kioxia/Nvidia SCADA SSD-as-GPU-memory (144 SSDs, ~1.1 PB); GP2 XL-FLASH samples end-2027
- [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]] — Nikkei: Samsung and SK hynix cross-license parts of YMTC Xtacking wafer-bonding patents for 3D NAND; YMTC ~14% share; SNDK +11.07%, Hynix +5.41% on the day [1×: Nikkei via Investing.com]
- [[Research/2026-11-27 - 285A SNDK - Kioxias 3rd-gen XL-Flash Hits Optane-class 3us Read Latency with 70pct Higher Density - news]] — Tom's Hardware: Kioxia XL-Flash Gen 3 — 3 µs SLC read, ~70% higher density, samples end-Q1 2027; GP2 'Super High IOPS' SSD >18M IOPS, up to 50 DWPD, eval samples end-2027 [1×]
- [[Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news]] — USTR Section 301 Korea report; Japan 15% proposal, Kioxia not targeted
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]] — Goldman 2028 NAND −21% (from −14%), Sandisk named among hardest hit — cross-thesis: SNDK 'no downside' line contradicted
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: 30 Nov report of SK hynix Ohio DRAM fab ahead of 31 Dec credit deadline (subsequently denied; distinct from Solidigm’s dropped New York NAND project); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]] — Semi Doped 7 Dec: Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks
- [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]] — Tom's Hardware / Economy Tribune 8 Dec: China draft export rule would require approval to export bonded 3D NAND design tech (bonding, ≥1.5 Gbps, ≥8 Gb/mm²), threatening Samsung/SK hynix YMTC Xtacking cross-licences
- [[Research/2026-12-08 - 000660 285A NVDA - SK Hynix Drops NY Fab Plans - news]] — Chip Briefing 8 Dec: Solidigm drops $45B NY fab after US denies China tool licence; Trump 300% tariff threat
- [[Research/2026-12-08 - 285A 000660 - Kioxia Shares Surge on Buyback US Listing Plans - news]] — Investing.com 8 Dec: Kioxia ¥2.2T buyback (≈13% of float est.) partly feeding a US ADS; SK hynix biggest shareholder
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: Bernstein (chatter) expects NAND prices to peak within six months and DRAM within twelve, gradual decline from 2028; Micron downgraded [1×: Seoul Economic Daily]
- [[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]] — Korea Herald 8 Dec: Omdia — YMTC wafer input 345k → 666k/quarter by Q4 2027 vs SK hynix+Solidigm flat ~450k; Solidigm drops two Marcy NY fabs (~$45B); M17 output H1 2029; Counterpoint 'first major test' for NAND prices
- [[Research/2026-12-14 - 000660 SNDK 285A MU - JPMorgan Memory Prices to Peak in First Half of 2027 NAND to Plunge 23pct in 2028 - news]] — BigGo Finance/JPMorgan 12 Dec report: memory prices peak in 1H27; 2028 conventional DRAM −10%, NAND −23%, HBM ASP +15%; LTAs covering >50% of DRAM bits and >40% of NAND bits act as a floor — far shallower than the ≥50% 2028 bust implied by <3x 2027E P/Es.
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]] — P Equity 'Industry Chatter' roundup (17 Dec; second-hand, unverified): Goldman tour sees NAND contract prices up YoY throughout 2027 despite spot dips; UBS models blended NAND contract pricing +1%/flat/−3%/−7% Q/Q C1Q–C4Q27E; Edgewater: YMTC CY27 NAND bit growth 35–40%
- [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]] — Tom's Hardware 23 Dec (TrendForce secondary report): mild 2027 NAND oversupply, 1H27 NAND contract drop, slowing eSSD demand growth, 512Gb TLC >−20% spot, Buffalo retail −60%
- [[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]] — BigGo 23 Dec, cross-checked to TrendForce: DDR5 2Gx8 spot −16% from early December to 22 Dec, 16Gb −4.44% w/w to $50.17; 512Gb TLC −1.48% w/w to $9.236; spot only, thin volume
- [[Research/2026-12-27 - 000660 - SK Hynix China Fab Tool Licences Expire 31 December with Renewal Clouded - news]] — Korea JoongAng Daily 22 Dec: annual US tool licences for Samsung and SK hynix China fabs expire 31 Dec; bill text exempts existing non-Chinese-owned fabs, batch approvals remain possible, last year's approval came on 30 Dec
- [[Research/2026-12-28 - 000660 - Trump Reportedly Rules Out a Veto on the China Chip Bill SK Hynix China Fabs Just Lost Their Way Out - news]] — TIKR 27 Dec: Trump reportedly ruled out vetoing the China chip bill; even if Wuxi DRAM and Dalian NAND qualify for the existing-fab exemption, maintenance-only US licensing leaves best case as two fabs frozen at current technology (small profit share; 2.4x fwd P/E)
- [[Research/2026-12-29 - 000660 - SK Hynix and Samsung Stocks Slide in Asias First Trade on Trumps Chip-Bill Flip - news]] — Trump lets China chip bill become law unsigned; mixed first-session selling.
- [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]] — High memory costs push inference cache toward NAND.
- [[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]] — PC DDR5 chip contracts and NAND fell as PC inventory rose.
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]] — Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens.

## Log

### 2026-09-28
- [[Research/2026-09-25 - NVDA 000660 MU - Semi Doped Daily Update September 25 - news]]: Semi Doped 25 Sep — YMTC vs MU patent / China NAND friction as NAND-cycle peer colour.
### 2026-04-16
- Initial NAND sector document created. Synthesized vault research (SNDK, Kioxia, PSTG theses + 10 research notes) with web research on YMTC market position, HBF standardization progress, and product-level differentiation across all 6 producers. Key findings: (1) YMTC is a consumer disruptor, not enterprise — Entity List + qualification barriers create 3+ year enterprise moat; (2) HBF probability higher than consensus due to OCP standardization + Samsung entry + SanDisk pilot line acceleration; (3) CBA architecture density advantage is systematically undervalued vs headline layer counts.
- Deep research on 3 key industry questions → [[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]]. Updated Key Industry Questions, 3D NAND comparison table, Chinese NAND state table, HBF risk assessment, and Non-Consensus section. New findings: (1) YMTC enterprise gap now 16x (15.36TB PCIe 4.0 vs 245TB PCIe 5.0) and widening despite PC550 PCIe 5.0 consumer launch; (2) HBF de-risking accelerates with 5 signals including SanDisk pilot line pull-forward + SK Hynix H3 32→2 GPU benchmark + Samsung patent activity; (3) Samsung V10 YMTC hybrid bonding IP dependency is a new non-consensus vulnerability for #1 producer; (4) Kioxia BiCS10 density advantage now quantified at 59%/29 Gb/mm²; (5) Micron PCIe 6.0 first-mover adds IO speed moat. SNDK/285A conviction directions: strengthened on HBF + supply/pricing, unchanged on enterprise execution risks.
### 2026-04-22
- Reordered sections: Active Theses moved to first position per Sector Template / CLAUDE.md §Sector Notes (MOC navigation goes first).

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Japan-centric NAND fab exposure (Yokkaichi + Kitakami for Kioxia/SanDisk JV) to PGME/PGMEA solvent disruption. Challenges the "Japan moat" framing for NAND-pure-play producers; adds unpriced 2026 supply risk. Sector-level implication: Japan-located NAND supply (~30% of global NAND bits via Flash Ventures) has new material-input dependency.
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: NAND capacity growth lags DRAM; reinforces structural supply deficit durability through 2027+. Aligns with sector's Key Industry Question on Chinese NAND disruption bounded to consumer segment.

### 2026-04-28
- Manual edit: deepened sector analysis with 6 new structural sections. (1) **Memory Cycle Mechanics** — capital feedback loop decomposition (4 stages with current state), NAND vs DRAM cycle structure comparison, LTA vs spot pricing asymmetry table, and capacity addition lead-time mathematics; cross-references [[Sectors/DRAM & HBM Memory]] cycle template. (2) **Capital Allocation Framework (FY2026)** — capex-by-producer table showing Samsung at 3% NAND-share-of-capex despite #1 position, contrasted with Kioxia/SanDisk 100% pure-play allocation; thesis-selection implication for pure-play premium. (3) **NAND Scaling: The Physics Wall** — HAR etching constraint above 80:1, multi-tier construction table by producer, hybrid bonding moat collapse via YMTC IP, soft 700–1,000 layer ceiling. (4) **HBF Technical Architecture & Workload Economics** — TSV/CBA/PolarQuant/controller spec table, workload-by-workload HBF vs HBM advantage matrix, 20% write-tolerance threshold, Kioxia GP Series as parallel-path positioning. (5) **Customer & Channel Dynamics** — hyperscaler concentration at 46% of NAND demand (vs 28% in 2022), 5-phase qualification timeline, LTA term-length inflection to 24–36mo, custom controller channel shift, channel concentration risk. (6) **Adjacent Technology Threats** (Macro Shift #7) — CXL/MRAM/computational storage/PIM substitution matrix, "next Optane" red herring deconstruction, PIM/PNM as the medium-term tail risk. No conviction or status changes; analytical depth additions only — non-skill-origin prefix per CLAUDE.md Rule 6 to ensure /sync propagates if needed.
- Addressed user callouts: 6 fresh `[!question]` callouts (all dated 2026-04-28) addressed with full body integrations + ledger pointers per CLAUDE.md callout-is-ledger contract. New body subsections added: (1) **§Product-Level Analysis → Per-Vendor Specs/$ and Reliability Matrix** — consumer + enterprise SKU comparison tables across all 6 vendors; conclusion that "reliability moat is qualification history, not specs"; within-western deltas <10% on raw performance and 5–15% on $/TB. (2) **§Competitive Dynamics → Yield and Production Cost Differential** — cost/GB by producer ($0.055–0.077 spread), yield analysis (75–80% YMTC vs 85–92% incumbents); winners: Flash Ventures JV (Kioxia+SanDisk); subsidy-distorted YMTC; clear loser: Micron NAND. (3) **§Competitive Dynamics → Capital Allocation → Why HBM and NAND Capex Compete** — 5 binding constraints (cleanroom, EUV, equipment lead times, talent, capital opportunity cost); capital opportunity cost is dominant (HBM ROIC ~2x NAND); HBM gross margin trajectory is single best leading indicator of NAND cycle exit timing. (4) **§Product-Level Analysis → CBA Architecture: Cost-Per-Bit Economics** — 12–15% structural $/bit advantage from putting CMOS UNDER array; tradeoffs (bonding yield risk, capex/wafer, integration complexity, thermal effects); explains why SanDisk's 65–67% guided GM is supportable rather than transient peak-cycle. (5) **§Macro Shifts → 2. AI Inference Storage Demand → NAND-in-AI Architectural Framework** — NAND currently 2–6% of AI server BOM; three architectural inflections (inference scale-out, HBF tier, KV cache offload) drive doubling of NAND share to ~38% by 2030E; HBF integration is what changes the structural ratio and consensus models do not yet incorporate it. (6) **§Chinese NAND → YMTC Scaling Challenges and Vulnerability Mapping** — 5 structural challenges (yield, equipment, qualification, layer ceiling, talent); vulnerability hierarchy SanDisk > Micron-Crucial > Samsung > Kioxia > SK Hynix/Solidigm; counter-intuitive: YMTC growth is more bullish for Kioxia than SanDisk despite the JV. Non-skill-origin Log prefix per CLAUDE.md Rule 7 — `/sync` will propagate sector-level deltas to SNDK, 285A theses on next run.

### 2026-08-13
- [[Research/2026-08-13 - SNDK 285A - Kioxia SanDisk 2Tb QLC BiCS9 - news]]: Kioxia/SanDisk 9th-gen 2Tb QLC CBA 4.8 Gb/s — capital-efficient AI-eSSD scaling, not HBF.

### 2026-08-14
- [[Research/2026-08-14 - SNDK - Investor Day 2026 FY28-30 Model - news]]: SNDK FY28–30 model ~80/75/50 + 8 NBM customers ~2/3 FY28 bits — structural-margin claim; still a slide.
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]: First HBF die taped out; 512GB / 1.6 TB/s gen-1; 2027 samples.
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]: YMTC #3 NAND shipments 14% Q2, still behind on revenue (consumer mix); 15% Hwang capex-floor; Dalian restart recap.
### 2026-08-15
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]: NBM $93.9B / 10 agreements / ~50% FY27 bits; Visoso 80% GM even at the floor; HBF samples slipped to 2027 (FY30 HBF still $0).

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: process ≠ placement. Only TSV-HBF changes the interface; the increment once beachfront fills is optically connected flash. OCP spec + Meta. First-populated §Mental Models (empty scaffold + qualifying HBF content).
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: SA 13F concentrates reported value in SNDK+MU — crowded/forced-liq setup, not a surviving compute-short/memory-long.
- [[Research/2026-08-15 - SNDK - Stress Test]]: SNDK portfolio stress-test filed — Insight #1 HBF samples 2027 not H2'26; Insight #2 vs 80% NBM; deepen Insights — conviction unchanged (medium).

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: HBF-only fails KV write/thermal/endurance; attach is Google/Meta ASIC operators, not merchant GPU.

### 2026-08-27
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: HBF is capacity at a bandwidth/latency haircut, not an HBM substitute in a dense rack — closer to the mix-HBF / Google-not-NVIDIA sleeve than Investor Day "within 2.2% of HBM." Cross-thesis: SNDK Insight #1 wording challenged; 285A shares the 9× conversion option via Flash Ventures.
- [[Research/2026-08-27 - 285A SNDK - Kioxia Kitakami 1T Yen Fab - news]]: Kioxia Kitakami third building >¥1T inside ¥470B/yr — Flash Ventures bit-add.
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]] / [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: NAND take-or-pay + eSSD +235% 2026; 68% CSP-capex share is DRAM+NAND combined.

### 2026-08-28
- Daily Intel triage: linked new research (AWS 2M / NVHBM / Jalapeño / HBM packaging / memory hike / HBF / Maven / Starbase as applicable).

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]], [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: PhotonCap layer-19 HBF + Day 3 MX1 CXL NAND-bullish read — no conviction/status change.

### 2026-08-30
- [[Research/2026-08-30 - 285A SNDK - 31B Japan NAND Kitakami Fab3 FY2029 - news]], [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]], [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]: Kitakami Fab3 FY2029 + ¥5T envelope is a dated 2028-29 bit-add (subsidy moat intact); SK Hynix largest Kioxia holder / Solidigm IPO live; NAND +55-60% Q1 forecast is demand-signal not LTA — no conviction/status change.

### 2026-09-01
- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: S5 is a foundry (logic) line studied for memory — incremental DRAM/HBM wafers would not have to come out of NAND. Samsung 70%/2031 is HBM/DRAM, not SNDK NBM. No conviction/status change.

### 2026-09-02
- [[Research/2026-09-02 - 000660 285A - SK Hynix Japan Memory JV Feasibility - news]]: Japan memory JV feasibility nests customer/supplier deepening + open Kioxia stake; no NAND fab commitment or stake print. No conviction/status change.

### 2026-09-04
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: Kioxia–SanDisk $31B Japan NAND expand gov-contingent; Iwate site prep only — not near-term wafer start — no conviction/status change.

### 2026-09-05
- [[Research/2026-09-05 - 000660 SNDK 285A - TrendForce Enterprise SSD Revenue Doubles 37B 2Q26 - news]]: TrendForce top-5 enterprise SSD revenue doubles to $37.59B in 2Q26 (+103.6% QoQ) on volume+ASP; 3Q26 still elevated (agents/CSP/GB racks); China supply reshape named caveat — no conviction/status change.

### 2026-09-06
- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — Phison 2027 shortage messaging (not bit-gap print) + Chey Asahi "one option" keeps Japan JV optionality open. No conviction/status change.

### 2026-09-07
- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: TechTimes — YMTC parent STAR IPO review advancing (~$4.9B, list ~2027); bit-share #3 with consumer-heavy mix; enterprise security/1260H friction. No conviction/status change.

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: HBF economic niche restated, unsized — optionality only — no conviction/status change.
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: Simultaneous DRAM+NAND inventory drain; 2027 bit-demand > supply by >10pp — cycle colour for eSSD/QLC — no conviction/status change.
- [[Research/2026-09-08 - 285A SNDK - Apple NAND LTA Kioxia 3-5yr No Cap - news]]: Apple–Kioxia NAND LTA 3–5yr no-cap (unconfirmed) — OEM allocation race under HBM reallocation — no conviction/status change.

### 2026-09-09
- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]: CXMT 10% DRAM / Big-3 <90% — China share displacement colour for commodity memory pricing (SNDK/285A secondary)

### 2026-09-10
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — Kioxia XL1 NAND-backed CXL flash-for-DRAM with Nvidia CMX ties; first major-NAND production-AI framing; Apple LTA fab backstop colour — no conviction/status change.
- [[Research/2026-09-10 - 000660 - CXMT HBM3E Yield Stuck Near 25pct - news]]: Cross-sleeve: CXMT HBM delayed but planar DRAM aggression remains a commodity pricing vector for SNDK/285A — conviction unchanged.

### 2026-09-11
- [[Research/2026-09-11 - 285A - Kioxia ASP Ceiling Denies SKH Tie-Up - news]]: Ota instructs no large DC NAND hike (“prices have already risen enough”); Flash Ventures + antitrust bar SKH–Kioxia–SanDisk manufacturing JV — ASP hold + structural JV wall.
- [[Research/2026-09-11 - 000660 - SKH HBF San Jose R&D Team - news]]: SKH HBF San Jose team productizing against SanDisk-coauthored OCP HBF spec — NAND/HBF category demand-side pull, pre-revenue.

### 2026-09-12
- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]: Kioxia CEO rejects SKH production tie-up + NAND price-restraint vow; Apple multiyear NAND LTA frontrunner colour — peer supply coordination assumption weakened.
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]: PhotonCap Quantum Map does not score NAND sleeve (SNDK/285A) — adjacency null for quantum cycle.
- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: NAND margin + multi-year NBM/LTA corroboration; HBF contribution still framed post-2028.

### 2026-09-13
- [[Research/2026-09-13 - 000660 SNDK 285A - DeepSeek V4.1 Flash KV Cache HBM Cut - news]]: DeepSeek Flash 1/8 SSD claim drove pure-play NAND drawdown; inference-cache vector stressed not deleted — no conviction/status change.

### 2026-09-17
- [[Research/2026-09-13 - MU 000660 NVDA - SemiAnalysis Long Live Short King 4hi HBM - deep-dive]]: KV-offload / stranded HBM capacity second-order supportive of tiered-memory / HBF attach.
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]: NAND (eSSD) Tight into 2027.
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]: Semi Doped NAND/memory colour.
- [[Research/2026-09-17 - SNDK 285A - YMTC Wuhan Fab3 Final Pre-Production - news]]: ChainCatcher — YMTC Wuhan Fab3 final pre-prod / equip connect; YE2026 initial; ~100k wpm design — conviction unchanged (earlier overhang clock vs 2027+ consensus).

### 2026-09-19
- [[Research/2026-09-19 - 285A SNDK - Kioxia 10B US ADR Placement Prep - news]]: Kioxia ≥$10B US ADR placement prep (possible 2027) to fund Flash Ventures Japan NAND envelope — sector funding-path colour. (sector: NAND Flash → NAND Memory & Storage substring)

### 2026-09-20
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — Kioxia halts further NAND ASP hikes after customer resistance — ASP-ceiling / demand-protection colour for 285A/SNDK; no LTA rewrite.

### 2026-09-21
- [[Research/2026-09-21 - 000660 - Samsung HBM4 80pct Yield Double Output - news]]: Samsung HBM wafer divert / capacity plan framed as commodity DRAM squeeze — soft adjacency for NAND/eSSD pricing tape (SNDK/285A); not a named NAND shipment or LTA — no conviction/status change.

### 2026-09-26
- [[Research/2026-09-26 - 000660 SNDK - Solidigm 150B IPO Bake Off - news]]: Traders Agency/Reuters — Solidigm bank bake-off for possible 2027 US IPO valuing NAND/SSD unit up to $150B — sector capital-markets / AI-enterprise NAND capitalization colour — conviction/status unchanged on active theses.
- [[Research/2026-09-26 - NET SNDK - Akamai 11p6B Anthropic Cloud Deal - news]]: Akamai $11.6B Anthropic deal + CapEx to prepurchase supply-chain incl. memory — non-hyperscaler memory-demand sleeve — conviction/status unchanged on active theses.

### 2026-09-27
- [[Research/2026-09-27 - 000660 SNDK DRAM - Micron HBM Sold Out 22B Backlog Preview - news]]: ad-hoc-news MU preview — Munich YMTC 3D-NAND DE injunction + server-hot/consumer-soft memory tape — soft NAND-cycle / China-comp colour for SNDK/285A sleeve; not LTA print — conviction/status unchanged on active theses.

### 2026-09-29
- [[Research/2026-09-29 - DRAM 000660 SNDK - JPM HBM Shortage Through 2028 - analyst-report]]: JPM — NAND ~+20% / eSSD tightness / LTA floor vs oversupply fade — sector pricing-power colour into MU print — conviction/status unchanged on active theses.

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — prior-q NAND ASP mid-80% + Micron FQ4 confirmation + Kioxia CBA ~60% density claim at 3D IC — NAND cycle/roadmap colour — conviction/status unchanged on active theses.

### 2026-10-01
- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 — NAND scarcity + ASP transmission via industry printer — conviction/status unchanged on active theses.

### 2026-10-02
- [[Research/2026-10-02 - AMAT 285A - Kioxia Joins Applied EPIC AI Memory - news]]: Kioxia joins AMAT EPIC for AI memory stacking/materials — process optionality deepen without PO/LTA print — conviction/status unchanged on active theses.
- [[Research/2026-10-02 - 000660 DRAM - HBM ASP Double TrendForce 121pct - news]]: TrendForce HBM ASP +121% — advanced-wafer competition / memory pricing tape supportive for NAND scarcity narrative — conviction/status unchanged on active theses.

### 2026-10-03
- [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]]: Taipei Times Micron Taiwan CapEx acceleration — soft industry-tightness adjacency for NAND LTAs; no NAND ASP print — conviction/status unchanged on active theses.

### 2026-10-04
- [[Research/2026-10-01 - Semis - P Equity WF6 Tungsten Lifecycle Chip Gas - deep-dive]]: P Equity WF6 — NAND fab qualified-WF6 concentration + feedstock adaptation colour — no conviction/status change.

### 2026-10-05
- [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]]: Micron DC SSD ~$10B/q, >2/3 of NAND, NAND ASP ~+30% (KV-cache offload + HDD displacement) — but DC SSD rated medium-high demand hardness and NAND bits re-accelerate to mid-20s% CY27–28 vs DRAM low-20s%: NAND is the earlier-loosening market — cross-thesis: SNDK Insight #2 partly contradicted — no conviction/status change.

### 2026-10-06
- [[Research/2026-10-06 - 000660 SNDK 285A - Solidigm Nasdaq Listing Minority Shareholder Block - news]]: the Solidigm listing now faces an organised SK hynix minority campaign and a planned KRX inquiry (pressure, not veto); proceeds would fund Solidigm production/R&D (externally funded NAND capex — supply-side watch for SNDK) and compete with Kioxia's spring 2027 US listing for AI-storage capital; no bit or fab numbers — no conviction/status change.

### 2026-10-07
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]: CXMT evaluating a Beijing NAND line (market sources) — a possible second China NAND entrant beside YMTC; evaluation-stage watch item — no conviction/status change.
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]]: new Big Three NAND wafers are a 2H28+ event (Micron Singapore NAND 2H28, SK hynix M17 Dec 2028); Samsung P5 Phase 2 likely V10 NAND with no PO is the first dated Samsung NAND greenfield re-entry signal — no conviction/status change.

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: bonded-NAND know-how (CBA, Xtacking) is the precedent the DRAM side now borrows for POC; SK hynix keeps the HBF tier vector alive internally — adoption falsifier is whether customers change OS/system behaviour for a new tier — no conviction/status change.
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: BiCS Gen 10 die is technical (no pricing); Micron v. YMTC adds legal pressure on China NAND — no conviction/status change.
### 2026-10-09
- [[Research/2026-10-09 - 000660 SNDK - Solidigm Taiwan DC SSD ODM Site Dec Shipments - news]]: Solidigm Taiwan ODM for all DC SSDs from Dec 2026 — channel co-location with AI-server ODMs; competitive clock vs SNDK eSSD share.
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]]: Low NAND spillover if Micron DRAM stoppage materialises (complex ASP), not primary transmission path — base case settlement.

### 2026-10-10
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]]: peer labor continuity watch at MU Taiwan under memory tightness — no direct NAND bit/pricing print.
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]]: SKH NAND IPO-bank selection = peer capital-markets colour for flash complex.

### 2026-10-11
- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]: HBF standardization continues but schedule/buyers soft; OXMIQ map = HBM rack / HBF box — no conviction/status change.

### 2026-10-13
- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]]: Broadcom capital-vs-memory scarcity-narrative touch only
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: NAND/eSSD + HDD CSP supply locks through 2027
- [[Research/2026-10-13 - 285A SNDK - Kioxia Sold-Out NAND Through 2027 TOPIX Reweight - news]]: Kioxia sold-out NAND thru 2027; TOPIX FF 15→32.5→50%; demand-destruction caution on further ASP hikes; BiCS8 LD4 E1.L at OCP — oligopoly tightness + flow catalyst.

### 2026-10-14
- [[Research/2026-10-14 - SNDK 285A - SP Upgrades SanDisk BBB From BB Plus 23B FCF FY27 - news]] / [[Research/2026-10-14 - 285A SNDK - SP Upgrades Kioxia to BBB Positive Outlook AI NAND - news]]: both Flash Ventures partners upgraded to BBB a day apart (SNDK Stable 12 Oct, Kioxia Positive 13 Oct); S&P credits multi-year LTAs with volume/price protections for lower earnings volatility but names 2028 competitor capacity / Chinese state-backed adds and hyperscaler capex cuts as risks, and says LTAs are untested in a downturn. Credit and equity reads diverge (285A −13%, SNDK sell-off 14 Oct on CXMT/YMTC). Cross-thesis sweep: 285A/SNDK solvency legs validated; no peer contradicted (MU/Solidigm credit colour only).
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]]: Kioxia's EPIC seat is innovation-tier vs SK hynix/Micron founding — slight second-tier signal, no order book.

### 2026-10-15
- [[Research/2026-10-15 - SNDK 285A - YMTC Q2 2026 Third Global NAND Shipments Counterpoint - news]]: YMTC Q2’26 #3 NAND shipments 14% (#2 ex-Solidigm); revenue still #5 — volume vs mix gap is the sector hinge.
- [[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]]: CXMT DRAM rout spilled to NAND names — perception adjacency.

### 2026-10-17
- [[Research/2026-10-17 - 000660 AMAT LRCX KLAC - SK Hynix US Factory Dalian Equipment Export Approval - news]]: Solidigm Dalian Mod B unused-tool fill + US NAND fab investment bargain via Commerce export licence — NAND capacity/China-license colour.

### 2026-10-18
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: Western capex discipline supports margins but sets up YMTC share gain if it ramps past 310k toward 470k wpm.

### 2026-10-19
- [[Research/2026-10-18 - 000660 SNDK 285A - Solidigm IPO Leads Goldman MS Lobbying Dilution Debate - news]]: Solidigm IPO leads named (Goldman, Morgan Stanley), Bloomberg $10–15B raise / $100–150B value on ₩12.25T 1H26 revenue (~5.4–8.2× annualised sales [est.]) → a public eSSD multiple for the sector if it prints. Cross-thesis sweep: SNDK/285A comp read (validates if priced as a franchise, contradicts if discounted), 000660 Insight #5 re-based; five-tier governance discount is the brake.

### 2026-10-20
- [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]]: NAND ~+20% QoQ in Q4 2026 and SanDisk's 8 LTA customers support the contract-floor framing for SNDK and 285A; one-line forecast, low signal. No peer contradicted.

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: HDD shortage expected into 2028 after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ → duration up, slope flattening (Industry #7).
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: Alibaba CXL phase-change memory for warm KV cache contests the HBF/CMX tier.
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]]: KB five-year deals cover conventional NAND too.
- [[Research/2026-10-20 - 000660 SNDK 285A - SK Hynix Drops 30pct Solidigm IPO Doubts FSS Dual Listing NPS Trim - news]]: Solidigm IPO now under regulatory doubt (FSS dual-listing view).

### 2026-10-22
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]: Micron G11 400+ layer NAND 2H27 doubles bit density — 2028 supply watch.
- [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]]: Lam NAND upgrade/storage-tier commentary.

### 2026-10-23
- [[Research/2026-10-21 - 000660 SNDK 285A LRCX AMAT KLAC DRAM - Samsung SK Hynix Upgrading China Plants Xian 286L Dalian 240L NAND - news]]: Samsung Xi'an 286L V9 (5k→40k wpm Dec 2026→Dec 2027), SK hynix Dalian 192L→240L+; YMTC 38.5% China NAND (Omdia Q2).

### 2026-10-24
- [[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]: Solidigm US IPO halted — removes an eSSD multiple reference and competing listing ahead of Kioxia's 2027 US listing.
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: weak match — WDC beat, HDD visibility to 2030–31; NAND rebound one-session.
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: weak match — 22 Oct macro sell-off.

### 2026-10-26
- [[Research/2026-10-24 - SPCX LRCX AMAT KLAC SNDK 285A - Citi SpaceX 90-Day Catalyst Watch Mizuho Buy Lam Pullback SLC NAND Terafab WFE - news]]: Citi SpaceX 90-day Catalyst Watch; Mizuho LRCX 2027 +37% vs ~30% consensus, ~90% NAND share claim (1×), Terafab WFE '10s of $B' early 2028.
- [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]]: Counterpoint: PC shipments −21% Q3 / −27% Q4E, flat 2027, memory prices the cause — units down, prices up (rationed-shortage clearing, not demand collapse).
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]]: Google Cloud A5X Vera Rubin NVL72 GA in November; planned tiered KV-cache offload beyond HBM.

### 2026-10-27
- [[Research/2026-10-25 - 000660 285A - SK Hynix Reportedly Weighs 16T Won Special Dividend From Kioxia Gains - news]]: SK Hynix distributing the Kioxia gain reads as a financial holder; Kioxia buyback support ends 30 Oct — weak sector link.

### 2026-10-29
- [[Research/2026-10-29 - 000660 SNDK 285A DRAM LRCX AMAT - Solidigm Plotting 45B US Flash Memory Factory Wants China Equipment Export Go-Ahead - news]]: Solidigm $45B US NAND fab (up to $100B) gated on a Commerce Dalian licence; Dalian layer migration + US fab = supply response into/after the 2028–29 window if approved.

### 2026-11-01
- [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]: Key Question (level vs rate of change) + Investor Heuristic #7 (supplier price governor; deficit and pricing decoupled).
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]: SanDisk beat-and-flat-margin, Consumer −29% = first printed consumer demand destruction; Datacenter carries growth.
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]: NAND 2027 bit demand high-teens (below DRAM) — mix-shift warning for consumer/mobile NAND.
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]: Intel PC units −12%/−10% — client-SSD unit headwind; AI-PC capacity uplift must beat a shrinking base.
- Cross-thesis sweep: SNDK Insight #5 (Edge AI/AI-PC demand vector) contradicted by Intel PC frame (Tier B Log on SNDK); 285A pricing-power leg challenged by management restraint (thesis Bear/Risk updated).

### 2026-11-03
- [[Research/2026-11-02 - 285A SNDK DRAM 000660 - Kioxia Record Q2 Profit 80p4pct Operating Margin 2027 Allocated Half of 2028 Under LTA - earnings]]: margin plateau (~80%), not rollover; LTA book less structured than SK hynix's (no bands/deposits) and 2028 deliberately part-open; capacity response dated to K3 FY2029. Cross-thesis sweep: 285A 'LTA = floor' framing contradicted (on 285A Bear/Risk #9); SNDK contract design validated relative to Kioxia; 000660 banded-LTA protection validated.


### 2026-11-06
- [[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]]: Solidigm NY NAND fab complicated by Dalian licence hold — US NAND capacity timeline risk.

### 2026-11-07
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]]: Micron Taoyuan Fab11E construction pause — peer incremental-bit slip colour for NAND adjacency; not a SNDK demand print.

### 2026-11-09
- [[Research/2026-11-08 - 000660 SNDK 285A - Solidigm and YMTC IPOs Stall as Enterprise SSD Booms While November NAND Spot Falls - news]]: Two-speed NAND: eSSD bits >80% YoY while client/consumer weakens and November spot falls; three issuer IPOs stall together — cycle-peak tell (flag only); SNDK case narrows to Datacenter mix.

### 2026-11-10
- [[Research/2026-11-08 - 000660 SNDK 285A LRCX AMAT KLAC - YMTC Fourth Wuhan Factory Targets 60-70pct Homegrown Tools - news]]: YMTC Fab 4 moves Chinese supply into DC/AI NAND for 2028+ while Samsung Xi'an/SK Dalian stay capped by US licences; YMTC China share 38.5% — supply-response dated, no near-term pricing break.
- [[Research/2026-11-10 - 285A 000660 SNDK DRAM - AI Server Demand Reshapes NAND Market as Samsung SK hynix Kioxia Diverge - news]]: Cycle is now a server-mix variable, not one blended price; Xi'an 40k wpm by Dec 2027 and Dalian-2 1H27 date when consumer-NAND pricing comes under pressure first. Cross-thesis: contradicts 285A §Industry-Semis #7 read (logged on 285A).

### 2026-11-11
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]]: MEXT pulls NVMe into the memory domain — directionally positive for eSSD, immaterial at Phase 1 scale.
- [[Research/2026-11-11 - 285A SNDK - Kioxia Locked-In Capacity Meets Shrinking TOPIX Tailwind 470B Yen - news]]: Kioxia's 30 Nov TOPIX passive bid cut to ~¥470B (Nikkei) from ~¥1T expected — index flow support is endogenous to price.

### 2026-11-13
- [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]]: YMTC IPO dates the funding of Chinese NAND capacity for 2027–28; YMTC section updated — headwind (dated) for SNDK/285A pricing power.
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]]: Country-level confirmation that the memory backdrop held into November; no NAND split — low signal.

### 2026-11-15
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]: Kioxia 332-layer roadmap and MS legacy-deficit narrowing logged on 285A; wikilink only.

### 2026-11-17
- [[Research/2026-11-15 - 285A - Stress Test]], [[Research/2026-11-15 - SNDK - Stress Test]]: Queued 15 Nov stress tests linked; both severity 3 with conviction unchanged. No sector-level change; both ask for trigger work on the thesis side.
- [[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]]: NAND is the first product repriced in this upcycle; the memory trade splits DRAM vs NAND. Cross-thesis: SNDK and 285A contradicted on the blended-price leg (285A more exposed via client mix), 000660 validated on DRAM (Solidigm carries the NAND headwind).

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: Corroborates the 17 Nov BofA NAND-repricing read; no sector-level change. Sweep: SNDK/285A near-term ASP assumptions challenged (direct targets, Log only).

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: TrendForce NAND contract decline from Q2 2027 on China eSSD cuts = second source after BofA; DRAM/HBM and NAND now separate trades. Sweep: SNDK/285A Bull 'through 2027' pricing contradicted (Bear bullets + Log on both).

### 2026-11-20
- [[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]], [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]], [[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]]: Sandisk says ~2/3 of FY28 revenue will sit under ≥80%-GM hyperscaler contracts; MS models 2027 NAND supply +30% vs demand +23% and cuts 2027 NAND WFE — Investor Heuristic #8 added. Sweep: SNDK Bull Case + Outstanding Question (enforceability); 285A JV premise supported, MS contradiction logged; LRCX NAND WFE contradicted (cross-thesis Log); Micron's sold-out 2027 not shown to include NAND.

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: SK hynix (owner of Solidigm) becomes Kioxia's largest single holder (~14.1% votable after 4 Dec, ahead of Toshiba ~10.46%; 15% voting cap to 2028). Consolidation optionality in the NAND tier (Industry model #14) without a tie-up; sweep: 285A and SNDK both carry the 2028 cap expiry as a dated watch item, no peer contradiction.
- [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]], [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]], [[Research/2026-11-21 - 000660 285A - SK hynix to Convert Kioxia Bonds to Become Largest Indirect Shareholder - news]]: NAND contract turn pulled to Q1'27 (TrendForce) vs Apple locking supply with longer contracts; SK hynix's Kioxia stake confirmed as held. Investor Heuristics #9 added. Sweep: SNDK Bear Case + Catalysts (Bull 'pricing through 2027' leg contradicted, surfaced not merged); 285A Bear Case (by analogy, no visible LTA cover); 000660 cushioned (DRAM contracts still +8%/+5%); PSTG/Enterprise Storage: falling NAND input cost validates the flash-array margin assumption (not logged; no thesis claim at risk).

### 2026-11-22
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]], [[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]], [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]: Related Research only; NAND contract-turn restated against DRAM tightness (echo), Phison offset; SNDK/285A Risks updated directly. No peer contradiction beyond the direct targets.

### 2026-11-24
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]: Investor Heuristic #10 (Xi'an conversion as the 2028 supply variable); SNDK/285A contradicted, LRCX validated — Investor Heuristics + Related Research.

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: Memory Cycle Mechanics — 2028 roll-over vs shortage. Cross-thesis: contradicts (mild) SNDK duration (Tier B logged on SNDK).

### 2026-11-26
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]: Investor Heuristic #11 (2027 NAND price decline; Xtacking licensing). Cross-thesis: SNDK and 285A contradicted (NAND price leg pulled into 2027; possible CBA IP exposure) — both direct targets with own Log entries.
- [[Research/2026-11-26 - 000660 285A SNDK - SK Hynix Push to Expand Production Cooperation With Kioxia Hits Roadblock SanDisk 2034 Contract - news]], [[Research/2026-11-26 - SNDK 285A DRAM - Sandisk Investor Update NAND Has No Downside Risk Three AI Storage Opportunities Show Healthy Growth China Can Absorb Supply - news]]: Flash Ventures lock-in to 2034 makes SanDisk the gatekeeper on any SK hynix–Kioxia production cooperation, and Kioxia sits outside the HBF standard SanDisk and SK hynix are setting; SanDisk's SLC arithmetic (~4% effective supply removed) is a testable offset to TrendForce's 25–30% 2027 bit growth, while its 'China absorbs its own supply' line runs against TrendForce's Chinese-CSP order cuts. Cross-thesis: 285A — Korea–Japan synergy re-rating and JV-routed HBF upside contradicted, consumer/spot leak exposure above SNDK's (Risks bullet + OQ update on 285A); SNDK — JV leverage validated. Overlap with the 2026-11-21 Kioxia bond-conversion note not re-counted.

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: Related Research. Cross-thesis: 285A validated (mild, optionality); SNDK relative position contradicted (mild; XL-FLASH is Kioxia-only, a competing route to HBF) — logged on SNDK directly; PSTG not touched.

### 2026-11-28
- [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]]: Related Research. Cross-thesis: SNDK/285A bonded-array differentiation contradicted (mild) by leaders licensing YMTC Xtacking; 000660 validated (freedom to operate).
- [[Research/2026-11-27 - 285A SNDK - Kioxias 3rd-gen XL-Flash Hits Optane-class 3us Read Latency with 70pct Higher Density - news]]: Related Research. Kioxia XL-Flash Gen 3 revives a latency-priced SCM tier; 285A validated (2028+ option), SNDK relative gap.

### 2026-11-30
- [[Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news]]: Related Research + Log. USTR Section 301 Korea report; Japan 15% proposal, Kioxia not targeted.
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]]: Related Research + Log. Goldman 2028 NAND −21% (from −14%), Sandisk named among hardest hit — cross-thesis: SNDK 'no downside' line contradicted.

### 2026-12-03
- Refreshed: Q2 2026 TrendForce share table (Micron #3, SanDisk 11.4%), Q4 +8–13% / Q1 2027 0 to −5% contract path, V10 / 6600 ION / YMTC status, LTA-cycle outcome, December prices — weakened: 25–30% 2027 bit growth via conversions breaks the 'deficit through 2028' frame outside contracted eSSD.

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: Related Research + Log. SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Related Research + Log. DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Related Research + Log. Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Related Research + Log. Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Related Research + Log. GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Related Research + Log. three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]]: Related Research + Log. Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks
- [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]]: Related Research + Log. Beijing draft rule makes bonded-NAND design IP (YMTC Xtacking) an export-licensing lever just as the industry moves to bonding at 300–400+ layers; only Samsung/SK hynix named as licensees; draft, terms and grandfathering unknown.
- [[Research/2026-12-08 - 000660 285A NVDA - SK Hynix Drops NY Fab Plans - news]]: Related Research + Log. Export control beat onshoring: Solidigm's NY fab is off, leaving no Korean US NAND front-end project as tariff threats rise; Japan-based JV capacity's relative value up at the margin.
- [[Research/2026-12-08 - 285A 000660 - Kioxia Shares Surge on Buyback US Listing Plans - news]]: Related Research + Log. Kioxia converts the NAND windfall into capped buybacks and a US listing, not capacity; a second US-listed NAND name could split US flows with SanDisk (hypothesis).

### 2026-12-09
- Sector review: November wafer contract declines are observed; enterprise contract repricing remains the transmission test.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: Bernstein's six-month NAND peak call added as a forecast; the observed-contract transmission test is unchanged.
- [[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]]: YMTC wafer input to pass SK hynix by Q4 2027 — Chinese NAND section updated (Tier A, snapshot). Cross-thesis: SNDK 'structural margin' contradicted on timing (Log appended); 285A enterprise insulation validated for now.
### 2026-12-15
- [[Research/2026-12-14 - 000660 SNDK 285A MU - JPMorgan Memory Prices to Peak in First Half of 2027 NAND to Plunge 23pct in 2028 - news]]: JPMorgan forecasts NAND −23% in 2028 after a 1H27 peak, with only >40% of NAND bits under LTA. Cross-thesis: contradicts SNDK's 'no downside risk' framing and 285A's LTA-pricing durability (Tier B peer Log entries appended).

### 2026-12-24
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]]: Related Research + Log. Unverified second-hand chatter: Goldman (NAND contract up YoY throughout 2027) and UBS (NAND contract negative Q/Q from C3Q27E) disagree on the 2027 NAND path — check against contract data. Sector analysis unchanged.
- [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]]: Updated §Investor Heuristics — TrendForce (via Tom's Hardware) pulls mild NAND oversupply into 2027 with 1H27 contract drops, slowing eSSD growth, and >−20% TLC spot / −60% Japanese retail SSD prints.

### 2026-12-25
- [[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]]: §Investor Heuristics updated — wafer spot decline slowing, no volume recovery.

### 2026-12-27
- [[Research/2026-12-27 - 000660 - SK Hynix China Fab Tool Licences Expire 31 December with Renewal Clouded - news]]: Dalian and Xi'an tool licences expire 31 Dec; renewal undecided.

### 2026-12-28
- [[Research/2026-12-28 - 000660 - Trump Reportedly Rules Out a Veto on the China Chip Bill SK Hynix China Fabs Just Lost Their Way Out - news]]: No-veto signal on S.6088 leaves SK hynix Dalian NAND facing a maintenance-only licensing ceiling (frozen at current technology even if exempted).

### 2026-12-29
- [[Research/2026-12-29 - 000660 - SK Hynix and Samsung Stocks Slide in Asias First Trade on Trumps Chip-Bill Flip - news]]: Trump will let the China chip bill become law on 1 January 2027 without signing; first Korean session also reflected retail tax selling.
- [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]: memory estimated at one-third of AI data center costs [1×: finance.biggo.com]; inference builders are moving cold KV cache to NAND.

### 2027-01-01
- [[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]]: PC DDR5 chip contracts and NAND fell as PC inventory rose. Updated §Investor Heuristics.
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]: Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens. Updated §Investor Heuristics.
