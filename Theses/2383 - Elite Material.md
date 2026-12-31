---
publish: true
date: 2026-06-10
tags: [thesis, copper-clad-laminate, 2383]
status: active
conviction: medium
sector: Copper-Clad Laminate & PCB Materials
ticker: 2383
fmp_symbol: 2383.TW
source: Web research 2026-06-10 (Digitimes, TrendForce, TSPA Semiconductor, Tom's Hardware, sell-side via stockanalysis/Simply Wall St); see Related Research
key_metrics_last_refreshed: 2026-12-31
quartr_id: 15776
---
> [!question] 2026-06-10 → Addressed 2026-06-10
> **Prompt:** *What is the engineering / physics capabilities that differentiates EMC's high grade product from its competitors. How easily are competitors able to catch up in this area. Where does the engineering requirement for high grade CCL products come from and how is the intensity rising in high end AI chips and switch boards to date and where is this projected to go.*
>
> **Response:** Three materials levers set the loss spec — proprietary low-loss *halogen-free* resin (the real, hardest-to-copy IP), Nittobo-allocated low-Dk glass, and low-profile copper. Competitors catch up node-by-node, but the resin + process-control + 6-18-month qualification + scarce-glass-allocation stack re-compounds EMC's lead at *each* grade. Engineering intensity is driven by SerDes data rate (112G→224G→448G) × layer count × board size, climbing the M7→M9→beyond ladder roughly per AI generation. Full analysis: §Business Model & Product Description → The engineering moat.

> [!question] 2026-06-10 → Addressed 2026-06-10
> **Prompt:** *How much of the early 2026 price hike comes from passing through input costs from Nittobo vs. genuine pricing power demonstration given shortages.*
>
> **Response:** Mostly pricing power. Glass is ~15-20% of high-end material cost, so a +20-30% Nittobo hike is only ~3-6% of COGS — the 20-40% EMC price increase runs ~15-35 points beyond pass-through, confirmed by gross margin *expanding* (+3.1pp YoY) through the hike (pure pass-through never expands margin). Caveat: part of the capture is cyclical shortage-rent vs structural spec-in pricing; the split is the durability question. Full decomposition: §Industry Context → Decomposing the 2026 price hike.

> [!question] 2026-06-10 → Addressed 2026-06-10
> **Prompt:** *What are the supply / demand dynamics inherent in the CCL market. How difficult is it to turn raw materials into finished product and what is the latent undercapacity in factory footprint (brownfield conversions) that are available to convert lower grade production into high grade production. What are the bottlenecks if any, around equipment supply to build CCL factories and what are the lead times there.*
>
> **Response:** High-end CCL supply is gated simultaneously by equipment (large vacuum lamination presses + treater lines at ~2yr lead times), input allocation (Nittobo glass to mid-2027), and 6-18-month qualification — not by bare factory footprint. Brownfield conversion of commodity lines to high-grade is real but input- and qualification-gated (a relief valve that bleeds, not a switch that flips), which is why ~26-40% CAGR demand meets a slow-flexing supply curve. Full analysis: §Industry Context → CCL manufacturing, brownfield conversion, and the equipment bottleneck.

> [!question] 2026-06-10 → Addressed 2026-06-10
> **Prompt:** *Go sub-step by sub-step and show me how the raw materials turn into end product and explain where EMC's proprietary process / know-how is in producing end products at high yield, acceptable product quality. Compare and quantify this process moat to TSMC or an SK Hynix*
>
> **Response:** ~7-10 stages (varnish compounding → impregnation/B-stage treating → lay-up → vacuum lamination/C-stage cure → QC); proprietary yield/quality know-how concentrates in three — resin-varnish formulation (the Dk/Df IP), treating uniformity (resin-content/cure consistency), and void-free lamination at 28-34 layers. The process moat is real but ~1-2 orders of magnitude shallower than TSMC/SK Hynix on capex (~$0.5B vs $15-30B/fab), step count (~7-10 vs hundreds-to-1,500), R&D and rival count (5-6 vs 2-3) — durability rests on a materials-IP + qualification + first-mover + scarce-glass stack, not irreproducible process physics. Wider than "commodity," narrower than "monopoly" → reinforces MEDIUM conviction. Full step-by-step + quantified comparison table: §Business Model & Product Description → The production process, step by step.

> [!question] 2026-06-10 → Addressed 2026-06-10
> **Prompt:** *What is the supply ramp profile of the industry look like in high grade products, who is actually able to replicate EMC's product quality in the leading edge and what is the % growth in supply in this segment. How quickly, and what is the ROIC of supply response in this market going to be like until 2030.*
>
> **Response:** Industry high-end capacity grows ~25-35% CAGR (~tracking ~26-40% demand), synchronized into a single 2027 vintage by the ~2yr equipment lead. True leading-edge replicators are only ~3 (EMC; Panasonic/Megtron the quality benchmark but capacity-constrained; TUC a half-step behind), with Shengyi the state-backed 2027 China wildcard — far narrower than the 5-6-name matrix. Incremental ROIC is very high now (>25-30% in a sold-out market) but bifurcates to 2030: EMC defends a premium-ROIC core while the industry's *marginal* ROIC compresses toward cost of capital, set by ROIC-insensitive state-backed Chinese supply — the high-ROIC-specialty→mid-ROIC-cyclical mechanism. Full ramp + replicator + ROIC analysis: §Industry Context → The supply ramp, the real leading-edge replicator set, and the ROIC of the 2025–2030 response.

# 2383 - Elite Material

## Summary

Elite Material can reserve its new presses for customers years ahead and still have to finance the roughly four months between shipping a sheet and getting paid. Through September NT$29.7bn of net profit produced NT$12.3bn of operating cash before NT$16.9bn spent on plant, and the board has since authorised NT$98.6bn of investment. We would underwrite the stock at NT$3,185 on how quickly the new lines turn receivables into cash at the agreed price, with 86% of the projected 2027 capacity increase in mainland China and no public evidence that any given customer must take that volume at today’s margin.

## Key Non-consensus Insights

[October and November sales of NT$50.98bn](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Monthly_Revenue/EN/2026_Monthly_revenue_EN11.pdf) already amount to 84% of the September quarter, but [management’s October Q&A, from minute 44](https://statementdog.com/analysis/2383/earnings-calls/1) puts M9 at only 0–5% of third-quarter sales and attributes the sequential gross margin gain roughly equally to pricing and mix. The division that matters next is between customers with signed minimums and customers simply reserving scarce capacity. [The 22 December Zhongshan equipment purchases](https://www.emctw.com/zh-TW/investors_news/detail/2026122201/1) total NT$2.98bn and cite the [28 October board resolution](https://www.emctw.com/zh-TW/investors_news/detail/2026102803/3); adding them to the whole expansion budget would risk counting the same projects twice.

1. A custom accelerator win for [[Theses/AVGO - Broadcom]] or [[Theses/MRVL - Marvell Technology]] can generate a new bill of materials for EMC, but a second laminate can qualify on that board even as shipments rise. The exposure thus overlaps with the portfolio’s custom silicon demand; without supplier allocations by layer there is little basis for assuming it offsets a slowdown in accelerator orders.

2. The [third-quarter income statement](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=4) shows gross margin rising from 30.1% to 37.7% year on year, and operating margin from 19.8% to 30.7%. The additional 3.3 percentage points of operating margin improvement beyond the gross margin gain came from a lower expense ratio, a source of leverage that can work against us as the new sites start up.

3. [Nittobo plans to hold low-dielectric glass pricing steady for competitive reasons](https://ssl4.eir-parts.net/doc/3110/ir_material_for_fiscal_ym3/217524/00.pdf) while negotiating a change on low-expansion T-glass. A shortage in substrate-core cloth therefore tells us little about EMC’s cost on an ordinary server board, and a price rise on commodity E-glass is a third and separate observation.

4. A higher-grade material earns more per square metre only on the layers which actually use it. [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] describes moving the optical conversion closer to the switch ASIC, which shortens the very traces that warrant the lowest-loss laminates even if the board still needs all its power layers.

5. [Management reported initial M9 production for Nvidia in the October Q&A, 38 minutes](https://statementdog.com/analysis/2383/earnings-calls/1). A separate qualification effort targets the core material beneath build-up film on an ASIC package. Each product goes through its own customer approvals; a successful switch board does not confer share of the carrier beneath the processor.

## Outstanding Questions

**Does the 30%+ gross margin survive the 2027 capacity wave?** EMC, TUC, ITEQ, Shengyi, Panasonic and Nan Ya are all expanding high-end CCL capacity simultaneously. The bull case rests on margin durability; the industry's history says high-end specialty premia compress once capacity catches demand. *Answered by:* high-end CCL ASP and EMC gross margin trajectory through 1H–2H 2027 as new lines ramp.

**How fast does Shengyi climb the grade curve, and how much TAM does China wall off?** Shengyi's Synamic9GN is already NVIDIA-qualified for motherboard/OAM/UBB at the lower grade, with state backing and a captive China market (Chinese AI chips were 41% of local AI-server shipments in 2025). If Shengyi reaches qualified M8 by 2027, it both caps EMC's China TAM and creates a credible price anchor at the high end. *Answered by:* Shengyi M8 qualification announcements + Western-hyperscaler ASIC socket wins.

**Does scarce glass help EMC?** [The October call](https://statementdog.com/analysis/2383/earnings-calls/1) distinguishes the shortage of conventional E-glass from the availability of several quartz suppliers for newer materials. We need the price and availability of the cloth in the actual stack, measured against alternative formulations that the board fabricator has already qualified.

**Does CPO / optical / panel-level packaging reduce PCB layer count and CCL content?** Co-packaged optics moves some interconnect off the PCB onto the substrate/optical engine; if 224G electrical routing gives way to optics inside the rack, the layer-count escalation that drives EMC content could plateau. *Answered by:* CPO attach rate on Rubin-class and 1.6T switch platforms 2027–2028 (cross-reference [[Sectors/Optical Networking & Photonics]]).

**How much new production is contracted on acceptable terms?** [Management discusses reservations through 2028 and some verbal commitments for later demand](https://statementdog.com/analysis/2383/earnings-calls/1). The return on the build depends on minimum purchases, repricing rights, deposits and the timing of qualification on each line, none of which can be inferred from a single aggregate booking figure.

**How durable is pricing pass-through given customer concentration?** EMC sells through PCB fabricators (Zhen Ding, GCE, Tripod) to ODMs serving a handful of hyperscalers + NVIDIA. That concentration cuts both ways: it locks in sockets but gives large customers leverage to resist price in a softer demand environment. *Answered by:* whether the early-2026 price hikes stick through the next demand wobble.

## Business Model & Product Description

**What EMC is, by analogy.** EMC is to the AI server *board* what Ajinomoto is to the IC *substrate* (see [[Theses/2802 - Ajinomoto]]): the spec-in dielectric material whose electrical properties define signal integrity, qualified per-customer over many months, and effectively un-substitutable mid-cycle. The difference: ABF substrate carries the chip package (the layer covered in [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]]); CCL is the printed circuit board one layer down: the GPU baseboard, HGX/UBB carrier, switch tray and NIC card onto which the packaged accelerators mount.

**What CCL physically is.** A fabricator receives cured copper-clad cores and partially cured prepreg, then combines patterned cores, prepreg and copper foil to make a multilayer board. The laminate supplier controls the dielectric and copper bonding process, but the 28–34 layers in an example board are not 28–34 layers in a single sheet leaving EMC’s press.

**Products driving the franchise.** The highest grade is not necessarily the source of most earnings. [EMC’s Q3 call](https://statementdog.com/analysis/2383/earnings-calls/1) puts M7 and M8 each at approximately 30–35% of revenue; M9 was only entering commercial volumes. The allocation on subsequent designs remains a separate question.

**The engineering moat: three materials levers, one chemistry secret.** High-speed CCL performance is governed by two dielectric properties: Dk (dielectric constant: sets impedance and signal velocity) and Df (dissipation factor / loss tangent: sets insertion loss per inch of trace). The M-grade ladder (M4→M9) is a loss classification; each step down materially lowers Df at the Nyquist frequency (M8 Df ~0.0015; M9 lower still). Three inputs set the composite loss, in ascending order of difficulty to replicate:

1. **Resin system: the real IP.** The low-loss thermoset chemistry (modified hydrocarbon / PPE polyphenylene-ether / BMI blends) is decades of proprietary formulation and trade secret. Doing it halogen-free, EMC's differentiator since 2013, is materially harder than the halogenated shortcut. This is the hardest layer to copy and where EMC's edge concentrates.
2. **Glass cloth:** low-dielectric reinforcement from suppliers such as [[Theses/3110 - Nitto Boseki]] limits signal losses on the board. The T-glass share cited for low-expansion package cores cannot be carried across to this application; individual customers can select different reinforcement for different layers.
3. **Ultra-low-profile copper foil.** At 112G/224G, conductor loss dominates and skin effect crowds current into the rough copper surface; low-roughness foil is a specialty input that cuts that loss.

A producer can qualify on M8 only to find its customer specifying a new grade. The relevant comparison is the interval between the first qualified sample and repeat high-volume supply against the length of time that grade stays in production. Shengyi, TUC or Panasonic need not lead the next generation if they can gain enough of the previous one to release glass supply or force a lower price on Elite’s installed presses.

**Where the engineering intensity comes from, and where it goes.** The driver is SerDes data rate: 112G PAM4 (Blackwell/GB300 era) → 224G (Rubin) → 448G on the roadmap. Each doubling tightens the insertion-loss budget (dB/inch at Nyquist) over the same or longer trace, while layer count (28–34 on GB300, higher on Rubin) and board size (UBB/midplane/1.6T switch trays) lengthen the routing, so loss compounds on all three axes at once. That is why the grade ladder climbs M7→M8→M8.5→M9→beyond on a roughly per-generation cadence, and why material that was leading-edge two years ago is mid-tier today. At 448G the electrical-routing budget gets tight enough to intersect the CPO/optical-substitution question (§Risks, §Outstanding Questions).

**Revenue segmentation by grade.** [October management commentary, 45:40 onward](https://statementdog.com/analysis/2383/earnings-calls/1), with ranges approximate rather than additive.

| Q3 2026 grade | Estimated share of revenue | Implication |
|---|---:|---|
| M7 | 30–35% | Price retention matters as competitor capacity opens |
| M8 | 30–35% | Track approvals at new sites separately from initial customer approval |
| M9 | 0–5% | Little dependence on M9 for the latest reported quarter |
| M7 and above combined | 65–70% | Product mix, not share of any customer’s purchases |

**Where it sits in the value chain:** EMC buys glass fabric or quartz reinforcement, low-profile copper foil and specialty resin, sells laminate and prepreg to board fabricators and is exposed to the production schedules of their server and switch customers. A customer may specify a laminate without paying EMC directly; the order and the subsequent collection can therefore tell different stories.

**The production process, step by step, and how deep the process moat runs (vs TSMC / SK Hynix).** Raw materials (Nittobo glass cloth, resin, copper foil) become finished CCL across ~7–10 stages; EMC's know-how concentrates in three of them:

1. **Varnish compounding:** resin, curing agents, accelerators, halogen-free flame retardants and silica fillers are blended into a solvent "varnish." This is the core IP step: the formulation and filler dispersion set Dk/Df and processability, and it is the hardest to reverse-engineer.
2. **Impregnation / treating:** glass cloth runs through the varnish bath, then a heated tower that drives off solvent and B-stages (partially cures) the resin into *prepreg*. Yield-critical: holding resin content and degree-of-cure uniform across a wide web at line speed sets Dk/Df consistency, the single biggest high-grade yield lever.
3. **Lay-up:** copper foil + prepreg plies are stacked into the target construction.
4. **Lamination:** a vacuum press cures resin and bonds foil to the reinforced dielectric. EMC needs uniform thickness and adhesion across the panel; the downstream fabricator takes on the separate registration, drilling and repeated lamination risks of constructing a finished high-layer-count board.
5. **Post-cure, trim, cut and QC:** Dk/Df, peel strength, Tg/Td and thermal-reliability testing. (The supply/capacity view of this same flow lives in §Industry Context → CCL manufacturing.)

**Process economics relative to foundry and memory.** These indicative process comparisons illustrate why a new line may be easier to finance than a leading-edge wafer fab. A step count or a quoted node name is not a numerical measure of how long the customer will keep a supplier.

| Moat axis | EMC high-speed CCL | SK Hynix (HBM/DRAM) | TSMC (leading-edge logic) |
|---|---|---|---|
| Plant capex (per line/fab) | ~US$0.4–0.5B (Guanyin NT$12.4B) | ~US$15–20B+ | ~US$20–30B+ |
| Major process steps | ~7–10 | hundreds | ~1,000–1,500 |
| Critical control | Resin content, loss and uniformity across the panel | Cell yield, stack assembly and known-good die | Patterning, overlay and yield at the target node |
| R&D | [NT$2.98bn in nine months to September 2026](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2026/2026Q3.pdf#page=6) | Compare like periods and programme scope | Compare like periods and programme scope |
| Credible leading-edge rivals | ~5–6 (TUC, ITEQ, Panasonic, Shengyi, Nan Ya, Doosan) | ~3 (Samsung, Micron) | ~2 (Samsung; Intel trailing) |
| Lead per node | ~6–18 mo (qualification) | ~1–2 yr (yield + capacity) | ~2–3 yr (node + yield ramp) |
| Primary moat source | resin formulation + qualification + first-mover + scarce-glass allocation | process physics + capital + yield learning + stacking IP | process physics + capital + yield learning + EUV ecosystem |

The relevant comparison with SK Hynix and TSMC is the time it takes a second supplier to demonstrate yield on the customer’s own part. A rival can buy a press without knowing how to maintain uniform loss across a large panel, but the same shortage that rewards EMC can induce customers to fund that rival’s qualification.

## Industry Context

**The layer EMC occupies.** High-speed CCL is a distinct value-chain node from ABF substrate: different customers (PCB fabricators vs. OSAT/foundry), different competitors, different physics (board-level signal integrity vs. package-level interconnect). It is one layer below the substrate cluster and one layer above glass cloth + copper foil.

**Competitive matrix (high-speed / AI CCL):**

| Player | Listing | Position | AI-CCL exposure |
|---|---|---|---|
| Elite Material | 2383.TW | [Issuer’s 2025 revenue shares](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=7): 16.2% overall excluding mass lamination, 38.6% in halogen-free high-speed laminate | The separate 70% HDI figure does not measure qualified M8/M9 designs |
| **Taiwan Union Technology (TUC)** | 6274.TW | #2 Taiwan high-speed; strong in NVIDIA GPU board | ~1/3 of EMC's revenue scale; growing ~28% (10M25) |
| **ITEQ** | 6213.TW | #3 Taiwan; high-speed + RF | TUC+ITEQ together ~18% of global high-frequency/high-speed CCL |
| Panasonic (MEGTRON) | Japan | [¥67bn for Suzhou and Ayutthaya](https://news.panasonic.com/global/press/en261030-4) | Second-phase starts targeted for August 2028 and April 2029 respectively |
| **Shengyi / SYTECH** | 600183.SS | China volume leader; Synamic9GN NVIDIA-qualified | Captive China AI-server CCL; state-backed; climbing grade curve |
| **Nan Ya Plastics / Doosan / Isola / Resonac** | various | Tier-2 high-speed | Secondary AI exposure |

**Pricing power trajectory.** [The October call](https://statementdog.com/analysis/2383/earnings-calls/1) describes higher prices and a richer grade mix at full utilisation. Comparing renewal prices for the same grade at the same customer after a second line qualifies is more informative than comparing blended revenue per sheet as product mix changes.

**Decomposing the 2026 price hike.** Holding a percentage gross margin constant requires a price increase equal to the percentage increase in total unit cost. If cloth represents 15–20% of total cost and rises by 20–30%, that is 3–6% before copper, resin, utilisation or mix, whereas a share of material cost alone would imply a smaller impact. The previous estimate of 15–35 points of pricing power cannot be recovered from these assumptions: [the 30.1% comparator was Q3 2025](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=4), before the 2026 increases, and [[Theses/3110 - Nitto Boseki]] quotes different pricing policies for the two grades of cloth.

**The upstream pinch point.** [ITRI’s review](https://ieknet.iek.org.tw/iekrpt/rpt_more.aspx?rpt_idno=683561016) identifies quartz as a credible reinforcement for M9, consistent with [[Research/2026-06-27 - M9 Quartz vs Low-Dk Glass - deep-dive]] and [[Sectors/Copper-Clad Laminate & PCB Materials]]. A broader pool of approved cloth sources can lower EMC’s own procurement risk and give competing laminate makers access to the same inputs.

**The structural risk to the bull case.** The timing of competitive supply is staggered. [Panasonic’s second phases](https://news.panasonic.com/global/press/en261030-4) would extend the test of pricing beyond 2027, while its first Ayutthaya phase is scheduled for November 2027. A margin that survives the first year of additions does not settle the economics of the later vintages.

**CCL manufacturing, brownfield conversion, and the equipment bottleneck.** [Management’s October Q&A](https://statementdog.com/analysis/2383/earnings-calls/1) distinguishes roughly a year on front-end equipment from 18–24 months on presses. A brownfield conversion can save time on buildings but still requires a suitable treater, qualified inputs and stable yield at operating speed. At Guanyin the company identified labour, construction materials and inspections as reasons to defer the first 0.30m monthly sheets by about six months.

**The supply ramp, the real leading-edge replicator set, and the ROIC of the 2025–2030 response.** [EMC’s plant schedule](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=13) raises monthly sheet capacity from 5.85m in 2026 to 9.00m in 2027, 10.45m in 2028, 11.95m in 2029 and 15.25m in 2030. Kunshan and Zhongshan account for 1.2m each and Huangshi 0.3m of the first 3.15m increase; the 54% rise in year-end capacity is not an estimate of average qualified shipments.

The Doosan exclusivity thesis in [[Research/2026-06-27 - M9 Quartz vs Low-Dk Glass - deep-dive]] now has to contend with EMC’s own account of supplying M9 to Nvidia. Neither report identifies each board and grade allocation, and an approved switch laminate and a different supplier’s accelerator board can coexist on the same rack.

[The expansion approval](https://www.emctw.com/zh-TW/investors_news/detail/2026102803/3) allows internal funding or bank borrowing. Cash invested in receivables and inventory must be included alongside machinery when testing the return. A full order book can coexist with poor project returns if customers control the reset price or pay only well after the supplier has paid for the resin and copper.

## Key Metrics

### 28 December 2026 close, trailing accounts to 30 September

Group figures combine [FY25](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2025/2025Q4.pdf) and [January–September 2026 less the prior period](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2026/2026Q3.pdf).

| Metric | Value | Notes |
|---|---:|---|
| Stock Price | NT$3,415 | FMP [local close](https://finance.yahoo.com/quote/2383.TW/history/), 28 December 2026 (2383.TW) |
| Market Cap | NT$1.224tn | 358.321m issued at September, not the diluted earnings denominator |
| EV/Revenue | 7.46× | NT$1.156tn EV over NT$166.15bn trailing sales. NT$44.28bn September loans less NT$29.68bn cash; before leases |
| Revenue Growth | +46.4% YoY | Nine months NT$141.23bn vs NT$69.33bn; [January–November](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Monthly_Revenue/EN/2026_Monthly_revenue_EN11.pdf) NT$192.21bn |
| Gross Margin | 33.4% | NT$55.81bn trailing gross profit, 37.7% in Q3 |
| Operating Margin | 26.2% | NT$43.48bn trailing operating profit, 30.7% in Q3 |
| FCF Yield | −0.11% | NT$18.63bn operating cash less NT$19.59bn equipment and NT$78m intangible purchases. Nine-month cash after equipment alone was negative NT$4.59bn |
| Receivables | NT$82.82bn gross | [99.5% not yet due](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2026/2026Q3.pdf#page=16); the NT$44.07bn nine-month cash absorption ties up capital; it does not measure interest expense or credit losses |
| Capacity | 5.85m → 9.00m sheets/month | [2026 to 2027 plan](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=13), 2.70m of 3.15m additions at Kunshan, Zhongshan and Huangshi |

[January–September 2026 EPS](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2026/2026Q3.pdf#page=6) was NT$82.92 basic and NT$82.86 diluted. [Yuanta’s 29 October 2026 estimate for 2027](https://research.yuanta-consulting.com.tw/temp/ProductionYT/134334.pdf#page=1) of NT$268.89 implies 11.8× at NT$3,185, but requires 66% more EPS than four repeats of the September quarter’s basic figure. This is one broker’s dated scenario.

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]. The June rating and multiple evidence is historical; a premium for execution depends on new-line yield and cash recovery. Gate 1 is a weak pass (node-cadence grade/plant optionalities, not a high-frequency feed). [MC-2] 2025 年報: 55–80% variable pay on ROE/ROA/EPS; Dong 1.47% + spouse 0.41%; Yu Chang/Yu Sheng 10.72% via Daton West (BVI); 2024–Mar 2026 insiders sold, no clustered buys. [MC-7] headcount 4,405 (2023) → 7,657 (31 Mar 2026), functional plant org. [MC-6]/[G-10] entropy is the default on +74% headcount and dual chair/CEO; grade on Value Layer and Semis-cycle models. Swing: hop-count as Guanyin/SE-Asia ramps.

## Bull Case

At the [October–November average](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Monthly_Revenue/EN/2026_Monthly_revenue_EN11.pdf) of NT$25.49bn a month, a full year would generate NT$305.9bn of sales. Sustaining the [September quarter’s 23.8% net margin](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=4) on those sales with 358.321m shares gives roughly NT$203 per share or NT$4,064 at an illustrative 20×, 28% above the December close. This assumes the new lines qualify without sacrificing the existing price spread and ignores any benefit from new substrate customers or a richer multiple.

## Bear Case

At NT$3,185 (FMP, 28 December), [diluted EPS](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2026/2026Q3.pdf#page=6) of NT$82.86 for nine months or NT$40.44 for Q3 alone implies 28.8× or 19.7× if annualised. Neither is a forecast. Assuming a 20× multiple on [358.321m shares](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2026/2026Q3.pdf#page=29), the business needs NT$57.1bn of annual profit, equivalent to an 18.7% net margin if October and November sales repeat six times. That compares with 23.8% last quarter and 15.8% a year earlier; the lower price has made sustained margins more relevant than another round of exceptional growth.

A customer can qualify a second laminate without reducing overall AI-board orders. We would read two quarters of lower realised high-grade pricing or rising channel stocks alongside slower end shipments as a more direct warning than a weak month of consolidated sales, particularly if raw material costs stay high.

Holding the same annual sales but restoring [Q3 2025’s 15.8% net margin](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=4) gives approximately NT$135 per share. At an illustrative 16× the shares would be worth NT$2,158, 32% below the 28 December close even before a volume decline. Margin compression alone at 20× would imply about NT$2,698, separating the operating shortfall from the loss of multiple.

The [nine-month working capital statement](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Quarterly_Results/Consolidated/EN/2026/2026Q3.pdf#page=8) shows customers absorbing NT$44.07bn and inventory another NT$9.45bn, offset in part by NT$23.80bn from suppliers. At the October–November sales pace, an extra ten collection days would require about NT$8.4bn (NT$305.9bn ÷ 365 × 10) even with no credit losses. At the earlier 15.8% net margin on that same turnover and the illustrative 20× multiple we get NT$2,698 a share, about 15% below the close before any cost of raising that cash.

## Catalysts

| When | Comparison |
|---|---|
| December sales, released in January | NT$9.90bn matches Q3 for the quarter. To sustain November’s NT$26.51bn monthly pace would imply a fourth quarter of NT$77.50bn, 27% above Q3, before any inference about grade |
| Year-end accounts | [Receivable days](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=5) were 111 at September, up from 108 in June but down from 121 a year earlier. Match growth in collections to the age of the invoices and to the terms granted by copper and cloth suppliers |
| First two quarters of new output | Reconcile qualified use of the [9.00m-sheet 2027 plan](https://www.emctw.com/upload/media/New_Investors/Financial_Information/Presentation_Materials/EN/115/Investor%20Conference%20Presentation_20261028%20final%20EN.pdf#page=13) with price per comparable grade, gross margin and deposits. An installed press can sit idle after the customer has reserved a line |
| Next two platform changes | Identify which board and laminate grade the customer actually approved, including whether Shengyi or TUC received repeat production orders on a socket Elite Material held previously |

## Risks

**Thesis risks (the investment case is wrong):**
1. **2027 high-end oversupply** collapses CCL ASP and reverses margin expansion as the synchronized capacity build catches demand.
2. **Shengyi / China grade-curve climb** caps EMC's TAM and anchors high-end pricing, aided by state backing and a captive domestic AI-server market.
3. **Architecture substitution:** CPO/optical interconnect or panel-level packaging reduces PCB layer count and per-server CCL content, plateauing the content-escalation tailwind.
4. **Input costs:** a rise in copper, resin or the actual grade of reinforcement on the customer’s design can absorb the benefit of an announced laminate increase. Reconcile each input on a comparable grade before attributing a margin reduction to a loss of pricing power.

**Position risks (thesis right, stock falls anyway):**
5. **Valuation:** the reduction from NT$3,980 on 8 December to NT$3,185 on 28 December is 20.0%. It reduces the earnings required but says nothing about whether the new laminate lines will earn their cost of capital.
6. **TWD strength** (USD-denominated AI demand, TWD-reporting) and the Taiwan geopolitical tail.
7. **Funding:** customers can stretch payment terms or delay committed purchases as competing capacity arrives. New equipment contracts are payable even if a qualification slips.

## Conviction Triggers

### Review at 29 December 2026

At the December sales release compare the month with NT$9.90bn needed just to match Q3; the more demanding test comes with Q4 collections and gross margin. If 37.7% remains the peak, a margin below 34.7% caused by failed cost pass-through would meet LOW even before two successive 2027 price declines. Q2 and Q3 clear 32% numerically, but two quarters on the new lines and ≥70% M8/M9 design share across Rubin and at least two ASIC platforms remain unverified; neither HIGH nor CLOSE is established. The latter requires a Chinese supplier to qualify M8 at a Western hyperscaler and EMC to lose a flagship ASIC design.

### Registered conditions

→ **HIGH if**: EMC's M8/M9 design-win share on NVIDIA Rubin *plus* ≥2 hyperscaler ASIC platforms is confirmed ≥70%, AND gross margin sustains ≥32% through two quarters of new-capacity ramp (proves pricing power survives the supply additions).

→ **LOW if**: high-end CCL ASP declines QoQ for two consecutive quarters during 2027 as TUC/ITEQ/Shengyi capacity lands, OR gross margin compresses >300bps from peak on a pass-through failure.

→ **CLOSE if**: Shengyi (or another China maker) qualifies M8-grade at a Western hyperscaler ASIC platform AND EMC loses a flagship socket (Meta MTIA / AWS Trainium) — confirmation the moat broke at the leading edge.

## Mental Models

- **Models applied**: [[Mental Models/Generalist - Overview]] (always) · [[Mental Models/Industry - Semiconductors]] · [[Mental Models/Lens - Value Layer Monopoly]] · [[Mental Models/Lens - Automation & AI Readiness]] *(applied 2026-06-27 via /stress-test)* · [[Lens - Management and Culture]] *(applied 2026-08-20 via lens backfill)*
- **Triggers that fired** *(each a hypothesis to test, not a verdict)*:
  - Generalist [G-7] · on [NT$98.6bn of approved capital](https://www.emctw.com/zh-TW/investors_news/detail/2026102803/3), a 15% after-tax return requires NT$92.4bn of incremental annual sales at 20% operating margin and 20% tax, against NT$60.2bn at Q3’s 30.7% margin. Extra working capital raises both hurdles; the aggregate return on older lines cannot answer this question. (29 December 2026)
  - **Value Layer Monopoly §1A · structural-advantage WEAK FIT:** CCL is physical / capex-heavy (~$0.5B/line) / real-incremental-cost, not a non-rivalry software-IP-standard layer, and EMC does not own the M-grade standard (anchored to Panasonic Megtron); the win is qualification + first-mover + materials-IP + scarce-glass allocation, not zero-marginal-cost. *Test:* does per-node qualification stickiness defend price through the 6-player 2027 vintage?
  - Value Layer Monopoly §2 · upstream dependence. The argument in [[Research/2026-06-27 - M9 Quartz vs Low-Dk Glass - deep-dive]] weakens if alternative reinforcement becomes widely available but is still hard to laminate at acceptable yield. Compare the premium EMC keeps with the portion passed to [[Theses/3110 - Nitto Boseki]] on a specified grade.
  - Industry - Semiconductors #3 · the expansion schedule now extends through 2030. A decline in repeat orders or cash collection as additional lines qualify would be stronger evidence of excess capacity than a newspaper report of a competing factory.
  - **Industry-Semis #1/#2 · bottleneck location + qualification gate:** the binding bottleneck is upstream (glass/foil/resin), not at EMC's layer, and EMC's gate is a 3-player leading-edge gate, not a single-vendor monopoly. *Test:* does EMC capture the bottleneck rent or merely pass it through to the layer that owns it?
  - **Industry-Semis #8 · architecture transition cuts both ways:** SerDes 112G→224G→448G drives the grade ladder (bull), but at 448G CPO/optics move routing off the PCB, capping CCL content (bear). *Test:* CPO attach rate on Rubin-class + 1.6T switch 2027–2028.
  - Industry - Semiconductors #10 · the relevant customer concentration is exposure to a qualified design, not the reported percentage of revenue described as high speed. Look for a second supplier receiving repeat volume on the same platform.
  - **Automation & AI Readiness §6 · sector-split, down-weighted:** varnish formulation / treating uniformity / void-free lamination is tacit yield-craft = Anti-fit on operator-automation (a mild replication-moat positive, not a margin-inflection story); AI exposure is indirect demand, so this lens is not the operative one here.
  - Management & Culture [MC-1] · the June multiple is historical. At today’s price the test is whether customers pay for a new grade for long enough to recover plant and receivables investment.
  - Management & Culture [MC-2] · incentive duration: 2025 年報 55–80% variable on ROE/ROA/EPS; Dong 1.47% + spouse 0.41%; 2024–Mar 2026 insiders sold, no clustered buys
  - Management & Culture [MC-7] · product vs matrix: functional plant org; headcount 4,405 (2023) → 7,657 (31 Mar 2026) past the ~5,000 heuristic
- [G-10] · [[Research/2026-06-27 - 2383 - Stress Test]] and [[Sectors/Copper-Clad Laminate & PCB Materials]] question how long pricing holds after the additional capacity arrives. The distinction made by [[Research/2026-06-26 - 3110 - Stress Test]] matters here: weaker pricing for [[Theses/3110 - Nitto Boseki]] could help EMC’s purchasing costs, yet also help another laminator qualify. Track the actual selling spread once both suppliers can deliver.

## Related Research

- [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]

- Sector: [[Sectors/Copper-Clad Laminate & PCB Materials]]
- Adjacent layers: [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] (the substrate above CCL), [[Sectors/Custom Silicon & Networking Semiconductors]], [[Sectors/Optical Networking & Photonics]]
- Demand-driver theses: [[Theses/NVDA - Nvidia]], [[Theses/AVGO - Broadcom]], [[Theses/MRVL - Marvell Technology]], [[Theses/TSM - Taiwan Semiconductor]]
- Materials-monopoly analog: [[Theses/2802 - Ajinomoto]]
- Macro: [[AI Bubble Risk and Semiconductor Valuations]]
- Stress test (adversarial, 2026-06-27): [[Research/2026-06-27 - 2383 - Stress Test]]
- M9 node contest (2026-06-27): [[Research/2026-06-27 - M9 Quartz vs Low-Dk Glass - deep-dive]]: quartz at M9 erodes EMC's scarce-glass allocation moat; EMC's own M9 CCL lead contested (Doosan early leader)
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] — ITEQ CCL ~+30% in 3Q26 with a further +20–30% expected in 4Q26; EMC sold out, more long-term contract requests, seventh straight record; broker frames the ITEQ hike as glass-cloth pass-through
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] — SEMIVISION (TE-aligned): industry shortening the electrical channel rather than extending long PCB traces with better laminates/retimers
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]] — Semi Doped 11 Nov: SemiAnalysis Kessel rack chatter — SpaceX custom Vera Rubin NVL72 with passive 84-layer PCB midplane; single-source
- [[Research/2026-11-11 - SPCX NVDA - SpaceX Kessel Rack 72 Rubin GPUs 84-Layer PCB Midplane Replaces NVLink Cables - news]] — Kessel 84-layer M10 CCL midplane (vs Kyber 156-layer M9) — additional top-grade high-layer CCL demand [1×]

## Log
### 2026-12-24
- Numbers refresh: 0 metrics updated (FMP), 0 material. No mapped cell changes (deliberate leaves/unchanged values). Left unchanged: Gross margin. Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 0 metrics updated (FMP), 0 material. No mapped cell changes (deliberate leaves/unchanged values). Left unchanged: Gross margin. Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261217-013644).md]]

### 2026-11-26
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.24T→~NT$1.20T (Δ-3.1). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.61T→~NT$1.24T (Δ-22.9). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.63T→~NT$1.61T (Δ-1.1). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Gross Margin ~30.8%→~33.4% (Δ2.64). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.79T→~NT$1.80T (Δ0.6). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.98T→~NT$1.79T (Δ-9.7). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$2.13T→~NT$1.98T (Δ-7.1). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.77T→~NT$2.13T (Δ20.5). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: EV/Revenue ~14.0x→~13.6x (Δ-2.8). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.82T→~NT$1.80T (-1.2%). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 5 metrics updated, 1 material. Largest Δ: EV/Revenue ~19x trailing / ~12–13x forward→~14.0x. Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Market Cap ~NT$1.90T (~US$57B)→~NT$1.95T. Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20260902-221310)]]
### 2026-06-10
- Initial thesis created. Conviction: medium — global #1 high-speed CCL (~28% share, dominant on hyperscaler ASIC + 1.6T switch sockets) with expanding margin, but +542% LTM / ~47x forward P/E discounts years of flawless execution into a historically cyclical industry adding capacity industry-wide.
- Addressed user callouts: 3 fresh `[!question]` (2026-06-10) — (1) high-grade CCL engineering/physics moat + competitor catch-up + rising SerDes-driven intensity → new §Business Model "The engineering moat"; (2) 2026 price-hike decomposition (Nittobo pass-through ~3-6% of COGS vs ~15-35pts genuine pricing power, proven by margin expansion) → new §Industry Context "Decomposing the 2026 price hike"; (3) CCL supply/demand, brownfield conversion limits, ~2yr equipment lead times → new §Industry Context "CCL manufacturing... bottleneck". Cross-linked [[Theses/3110 - Nitto Boseki]].
- Addressed user callout: 1 fresh `[!question]` (2026-06-10) — step-by-step CCL production (varnish → treat/B-stage → lay-up → vacuum-laminate/C-stage → QC), where EMC's yield/quality know-how sits (varnish formulation, treating uniformity, void-free lamination), + quantified process-moat comparison to TSMC/SK Hynix → new §Business Model "The production process, step by step". Conclusion: moat ~1-2 orders of magnitude shallower than TSMC/SK Hynix (capex, step-count, R&D, rival-count); materials-IP + qualification based, not process-physics → reinforces MEDIUM conviction (wider than "commodity," narrower than "monopoly").
- Addressed user callout: 1 fresh `[!question]` (2026-06-10) — high-grade CCL supply-ramp profile (~25-35% CAGR, synchronized 2027 vintage on ~2yr equipment lead), the true leading-edge replicator set (~3: EMC / Panasonic / TUC + Shengyi 2027 China wildcard), and the ROIC of the 2025-2030 supply response (>25-30% now, bifurcating — EMC defends premium-ROIC core vs marginal ROIC compressing toward CoC, set by ROIC-insensitive state-backed Chinese supply) → new §Industry Context "The supply ramp... 2025–2030 response". Reinforces the 2027-vintage bear case + MEDIUM conviction.

### 2026-06-27
- Stress test [[Research/2026-06-27 - 2383 - Stress Test]]: prices a semi-cyclical compounder as structural (~47x fwd, negative FCF) into a synchronized 6-player 2027 capacity vintage EMC funds at peak prices — 4/6 bull assumptions 🔴 — conviction weakened: reassess (zero backing research, all 6 OQs unanswered; EMC is the shallower downstream half of the Nittobo toll road, M9 glass already cracking to Asahi quartz per [[Research/2026-06-26 - 3110 - Stress Test]]).
- Mental Models section first-populated (scaffold→filled): Value Layer Monopoly (structural-advantage WEAK FIT, layer-renter disqualifier fires, AI-infra overlay = bull anchor, established-not-emerging), Industry-Semis #1/#2/#3/#8/#10/#13/#17, Generalist mean-rev-vs-trend + base-rate + Perez frenzy-over-builder, Automation lens down-weighted.
- [[Research/2026-06-27 - M9 Quartz vs Low-Dk Glass - deep-dive]]: M9 quartz transition erodes EMC's scarce-glass allocation moat (Insight #3) — quartz cohort adds suppliers for rivals (partial supply-diversification offset). New negative: EMC's own M9 CCL lead contested (Doosan DS-7409 M9Q early leader; EMC reportedly failed a GB300 test, Digitimes Nov-2025) — conviction **weakened** at the leading edge; reinforces the reassess-toward-LOW flag from the 06-27 stress test.

### 2026-07-07
- News (Nvidia Kyber NVL144 rack delayed to 2028 — multi-layer PCB midplane manufacturing difficulty linking 144 GPUs): platform-scale confirmation of the M9/quartz yield wall flagged 06-27 — the 144-package Kyber orthogonal-backplane is the 78-layer M9-class board where EMC is *not* the clear yield winner (Doosan DS-7409 M9Q early lead; EMC GB300 stumble). [[Research/2026-06-27 - M9 Quartz vs Low-Dk Glass - deep-dive]]
- Conviction unchanged MEDIUM — reinforces, not resolves, the 06-27 reassess-toward-LOW flag: sharpens the 2027-vintage timing bear (richest content leg slips *past* the synchronized capacity add) while confirming value concentrates in the CCL/PCB layer; contained vs a pure-Nvidia read (MTIA/Trainium/TPU midplanes ramp on own roadmaps per Insight #1). Swing = fab-side vs material-side cause + EM-896K3 Rubin qual vs Doosan exclusivity. Log-only capture (no Research note / `/sync` / `/graph`).

### 2026-07-12
- Numbers refresh: 2 metrics updated, 0 material. Market Cap ~NT$1.81T→~NT$1.90T (+4.8%, non-material); Gross Margin ~30%→~29% (-0.51pp, non-material). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20260712-174510)]]

### 2026-07-12 (/numbers)
- Numbers refresh (second same-day pass): 0 metrics changed — all 4 mapped rows (Market Cap, Revenue Growth, Gross Margin) round to already-current displayed values; FCF Yield left unedited (qualitative "Minimal / negative" text, format uncertain). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20260712-184111)]]

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: AI substrate/CCL volume follows a raised TSMC packaging buildout (AP 10-20% of $60-64B capex); CommonWealth reports first-gen CoPoS may be glass-free — organic/quartz-cloth runway extends at the margin — conviction unchanged (medium); volume tailwind, the M8/M9 mix question stays the crux, not TSMC allocation.

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2: pipeline already in 14/0 / ~47x narrative); org artifacts do not beat [MC-6] entropy. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-10-08
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]]: supports the "30%+ GM survives" OQ near-term (sold out, LTA requests, seventh straight record) with the 2027 fade risk restated; the CCL step outrunning the T-Glass monopolist's price (Nittobo: no further T-Glass hike) supports "mostly pricing power, not pass-through"; trigger touch: → LOW (high-end CCL ASP down two consecutive quarters in 2027) evidence-touched, dir=away from LOW (window is 2027) — conviction unchanged (medium).

### 2026-11-07
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]: weak adjacency — CCL makers say glass cloth (not own presses) caps output; not an M8/M9 design-win event — conviction unchanged (medium).
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: Panasonic Hukou MEGTRON blast (~20% Panasonic MEGTRON / ~4% global high-end multilayer; months repairs) — qualification-gate test not free ASP gift; EMC/TUC/ITEQ fell risk-off — HIGH/LOW not fired — conviction unchanged (medium).

### 2026-11-11
- Cross-thesis signal via [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]: Insight #4 (content per server compounding on material grade) mildly contradicted — NPO removes the long switch-board ASIC→front-panel trace that justifies M8/M9-grade laminate; bounded (ASIC board, power delivery, rest of rack still high-grade CCL). Review §Risks/§Bear Case — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]]: High-layer-count PCB content of the kind tied to Kyber midplane difficulty (Industry-Semis #8 bottleneck remap); single-source chatter, colour only — conviction unchanged (medium).
- [[Research/2026-11-11 - SPCX NVDA - SpaceX Kessel Rack 72 Rubin GPUs 84-Layer PCB Midplane Replaces NVLink Cables - news]]: 84-layer M10 midplane adds top-grade, high-layer CCL demand beyond Kyber (fewer layers, less area per rack); supports Insight #4 material-grade compounding; single-source colour — conviction unchanged (medium).

### 2026-12-06
- Status change: status draft→active, set by rule (5 callouts in the note) — conviction unchanged (status only)

### 2026-12-09
- EMC monthly revenues through September: replaced the obsolete revenue denominator and separated high-grade share from shipment growth — conviction unchanged; see the revised case and catalyst assessment.

### 2026-12-29
- Regional re-underwrite: NT$98.6bn expansion budget against 41% nine-month cash conversion — conviction unchanged, receivables largely current but capacity returns untested.

### 2026-12-31
- Numbers refresh: 6 metrics updated (6 FMP), 1 material. Revenue Growth +103.7% YoY→+46.4% YoY (-57.28pp). Snapshot: [[_Archive/Snapshots/2383 - Elite Material (pre-numbers 20261231-013433)]]
