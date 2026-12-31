---
publish: true
date: 2026-05-16
tags: [thesis, semiconductors, packaging, substrates, materials, japan, 2802]
status: active
conviction: medium
sector: ABF Substrates & Advanced Packaging Supply Chain
ticker: 2802
fmp_symbol: 2802.T
source: https://www.ajinomoto.com/cms_wp_ajnmt_global/wp-content/uploads/pdf/2026_05_07_03E.pdf (Ajinomoto Consolidated Financial Results FY2025) + [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] vault sector primer
key_metrics_last_refreshed: 2026-12-31
quartr_id: 15806
---
> [!question] 2026-05-16 → Addressed 2026-05-16
> **Prompt:** *What is the projected share of the ABF business as a % of total revenues and EBIT by 2030 if the volume of advanced packaging doubles as finished product from 2026 baseline - using substrate-AREA × layer-count × yield-adjusted-throughput logic to estimate total ABF demand given doubling chip level deliveries.*
>
> **Response:** Composite ABF revenue multiplier 2026→2030 under chip-volume 2.0× × substrate-area 2.5× × layer-count 1.20× × yield-throughput 1.10× × AI-mix-premium 1.15× = ~7.6× (central) / ~3.5-5× (execution-discounted), scaling FY2026E ¥130B baseline to ¥450-1,000B by FY2030. ABF share of consolidated revenue rises to ~20-36% (vs ~6% today) and share of EBIT to ~55-76% (vs ~30% today) — the conglomerate-multiple narrative becomes untenable by FY2030 even at 40% bull-case realization. Full derivation with multiplier-by-multiplier sensitivity: §Bull Case → FY2030 segment-share extension scenario.

> [!question] 2026-05-16 → Addressed 2026-05-16
> **Prompt:** *What is the traditional multiple applied to the food business during pre-ABF era, and given growth rates going forward what % of the market today can be attributed to the food business alone.*
>
> **Response:** Pre-ABF era (2010-2019) Ajinomoto traded at ~20-25× P/E in line with Japanese food peer median (Kikkoman ~25×, Nissin ~22×, Yakult ~24×, Suntory Beverage ~20×). Applying peer multiples to FY2025 segment business profit: Food ¥95B × 22× + Amino ¥25B × 14× + Healthcare ¥10B × 18× = ¥2.6T (~52% of current ¥5.04T MC), leaving ~¥2.4T (~48% of MC) implicitly attributed to Electronic Materials at ~44× standalone OP multiple. Full SOTP table + segment-by-segment multiple derivation: §Key Metrics → Valuation Decomposition: SOTP and FCF Bridge.

> [!question] 2026-05-16 → Addressed 2026-05-16
> **Prompt:** *Give me a detailed engineering view on how ABF is applied in advanced packaging processes. Expand this analysis to the entire process step of how interposer, substrates is utilised in the context of an end-to-end advanced packaging process.*
>
> **Response:** ABF arrives at substrate vendors as B-stage (semi-cured) film on release-liner backing and runs through a 7-step build-up cycle (vacuum lamination → thermal cure → laser drilling → desmear → electroless seed → pattern plating → flash etch) repeated 14-20 times per side; cumulative-yield compounding across iterated layers is what makes ABF dielectric uniformity structurally hard to replicate at >50% margin. At the package level, ABF consumption sits in stage 4 of an 8-stage end-to-end flow (front-end wafer → HBM stack → silicon interposer → **organic substrate (ABF here)** → die-to-interposer attach → interposer-to-substrate attach → BGA / underfill → test+ship), where the substrate forms a fan-out hierarchy from interposer-side 40-100μm die-bump pitch down to PCB-side 0.8-1.0mm BGA pitch via the 14-20 ABF dielectric layers. Full substrate fabrication engineering (process steps + chemistry + yield drivers): §Business Model & Product Description → ABF application engineering. Full end-to-end packaging flow + interposer-vs-substrate architectural distinction: §Industry Context → End-to-end advanced packaging process flow.

# 2802 — Ajinomoto

## Summary

Functional Materials contributed ¥19.3bn of Ajinomoto’s ¥21.8bn increase in first-half business profit on less than 9% of group sales, and at the September quarter’s sales rate would clear our ¥150bn annual threshold even though management has budgeted for a substantial sequential decline. We would pay for the additional film consumed each time a chip designer adds a pair of wiring layers, but give no credit to a general 30% price rise; at ¥4,235 the group already costs 31.6× earnings on the March plan excluding the Fine-Techno tax benefit, leaving little protection if customers have stocked film ahead of opening new substrate lines.

## Key Non-consensus Insights

[Ajinomoto’s November forecast](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/02/link/FY26Q2_Forecast_E.pdf) allows just ¥59.6bn of Functional Materials sales and ¥33.5bn of business profit for October–March, against ¥55.8bn and ¥31.0bn a year earlier; a repeat of [July–September](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/01/link/FY26-2Q_Results_E.pdf#page=2) twice would take the full year to ¥153.5bn and ¥90.5bn, ¥14bn above the profit plan. Substrate makers can run short of the glass cloth and lamination equipment needed to process the film even as their film supplier can meet current demand; [management explicitly includes its coating partners in current supply cover](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=22) and plans ¥21.5bn for a new Gunma varnish factory starting volume production in FY2030.

1. [Functional Materials is budgeted to earn ¥76.5bn of business profit in FY2026](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/02/link/FY26Q2_Forecast_E.pdf), compared with ¥54.6bn last year, and accounts for the entire ¥11bn increase in the November Healthcare & Others forecast; Frozen Foods absorbed ¥3bn of the benefit. At 36.4% of group business profit the division already exceeds the 25% threshold we thought would force investors to change their valuation method. We have no evidence the market continues to value the company as a pure seasoning business.

2. [Ajinomoto models the number of devices, package footprint and build-up layers](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=21) together. Even if a custom ASIC moves work away from a GPU, film demand can grow when the customer buys more finished packages or routes more power and signals through each package; an increase in HBM stacks on an unchanged carrier need not have the same effect.

3. [Hanwha described quality improvement and customer verification in June](https://www.thelec.kr/news/articleView.html?idxno=58305), which leaves room for buyers to negotiate a second source well before it displaces an incumbent. A named approved product, the yield it achieves in a production line and repeated purchase orders would tell us more about Ajinomoto’s ability to hold price than the launch date of a chemically similar film.

4. The announced expansion has three different clocks: formulation of the resin, coating a film and customer approval of the resulting grade. The [Gifu timetable](https://news.ajinomoto.co.jp/2026/05/20260507-02.html) puts construction in 2028 and start-up in 2032, so a disruption at Kawasaki next year would depend on usable stock and qualified alternate production at Gunma and the coating partners. We do not have enough information on the split by grade and site to price the outage from an aggregate capacity percentage.

5. [Ajinomoto formulates the dielectric from epoxy, hardener and inorganic filler](https://www.ajinomoto.com/innovation/our_innovation/buildupfilm); the cloth in an organic substrate’s core and its external solder mask are separate purchases for the fabricator. A price increase at Nittobo can raise substrate costs without passing through Ajinomoto’s own accounts, thus we need matched-grade film prices and volumes before attributing higher divisional margins to an increase in like-for-like pricing.

## Outstanding Questions

1. What return does the additional varnish capacity earn? The [Gunma decision](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=22) adds a ¥21.5bn project alongside a prior ¥25bn investment framework, of which about ¥10bn had already gone into the plant operating since 2025. We need the final programme total and commissioning timetable before adding these amounts or estimating the incremental capital required per square metre of qualified film.

2. Who can qualify an alternative dielectric on a high-value carrier? A Korean memory supplier evaluating a competing film does not establish its adoption on a large logic package. We would look for a named substrate fabricator, an end customer and repeat deliveries on the same design before assigning a revenue loss to a qualification announcement.

3. Would a glass core lower film demand? [The 24 December report on Broadcom and Samsung Electro-Mechanics](https://www.thelec.net/news/articleView.html?idxno=16764) advances finished-package reliability testing, but the design still needs build-up layers and the reported supplier target of 2028 leaves product selection and production yields unresolved. We need to identify the dielectric on each face of the core and the number of layers retained.

> [!question] 2026-05-16 → Addressed 2026-05-16
> **Prompt:** *Explain the physics behind glass substrate replacement of ABF organic substrate technology in interposer specifications.*
>
> **Response:** Glass wins on five physical vectors at 120×180mm+ body sizes — CTE match to silicon (3-9 vs organic 12-17 ppm/°C eliminating warpage), TGV precision (5-10μm vs ABF 30-50μm enabling 3-5× I/O density), dielectric loss tangent (0.001 vs 0.005-0.008 cutting >50 GHz signal loss 5×), Young's modulus (70 GPa vs 15-25 GPa improving solder reliability), and thermal conductivity (~1-1.5 vs 0.3-0.5 W/m·K). The Ajinomoto-specific nuance: glass core + organic build-up dielectric is the likely intermediate architecture, preserving ABF demand even when BT-resin cores get displaced — full-glass substrate (which would displace ABF entirely) is 2032-2034+ at earliest. Full physics breakdown with displacement-timeline analysis: §Industry Context → Glass substrate displacement physics.

4. What is the Electronic Materials segment's customer concentration, and what is the contractual visibility on 2027-2029 AI substrate dielectric demand? ABF film flows through ~5 substrate vendors (Ibiden + Unimicron + Nan Ya + Shinko + AT&S) to ~10-15 end customers (Intel, NVIDIA, AMD, Apple, AVGO, Microsoft, AWS, Google, Meta, Apple, etc.). Ajinomoto's customer concentration is therefore through the substrate-vendor layer; if Ibiden + Unimicron together represent ~55-60% of ABF demand, a customer-mix shock (e.g., Intel substrate-share loss to TSMC) propagates upstream to Ajinomoto. The disclosure question: does Ajinomoto report ABF revenue by substrate-vendor customer or only at segment-aggregate level, and how visible is the FY2027-2029 substrate-vendor demand to Ajinomoto's capacity planning?

5. Who captures the increased value of a larger carrier? A wider core can increase demand for BT resin and cloth without any change in the number of build-up layers. We would compare the price paid for core material per finished panel with the price of film per laminated face, allowing for the different quantities lost in processing.

6. Can the group allocate enough capital to film without sacrificing returns elsewhere? The [last full year](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/02/link/FY26Q2_Forecast_E.pdf) left ¥126.5bn of business profit outside Functional Materials after shared costs. The comparison is the after-tax return on expanding varnish and coating capacity against the return on food lines and debt repayment, rather than the proportion of the group’s capital budget won by each division.

## Business Model & Product Description

[Ajinomoto’s reporting lines](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/02/link/FY26Q2_Forecast_E.pdf) place Functional Materials inside Healthcare & Others. Business profit includes equity-accounted earnings and excludes some items included in operating profit; we use the disclosed series for the mix calculation and do not count Functional Materials twice.

| Business (¥bn) | FY3/26 sales | FY3/26 business profit | FY3/27 sales plan | FY3/27 business profit plan |
|---|---:|---:|---:|---:|
| Seasonings and Foods | 936.9 | 143.0 | 1,015.9 | 145.9 |
| Frozen Foods | 290.3 | 8.4 | 316.0 | 9.1 |
| Healthcare and Others | 341.5 | 66.2 | 419.2 | 96.0 |
| Of which Functional Materials | 100.7 | 54.6 | 133.0 | 76.5 |
| Other | 14.9 | 6.0 | 15.7 | 5.1 |
| Shared costs | n/a | −42.5 | n/a | −46.2 |
| Group, issuer totals before rounding | 1,583.7 | 181.1 | 1,767.0 | 210.0 |

The Functional Materials line includes products other than ABF and accounted for 6.4% of FY3/26 sales but 30.1% of business profit.

**Within Electronic Materials, ABF (Ajinomoto Build-up Film) is the dominant product line.** ABF is a thermosetting epoxy-resin-based dielectric film (~40 µm thickness, ~600×400mm sheet format) embedded with proprietary inorganic filler chemistry. It is the dielectric layer between copper redistribution traces on every modern high-end IC substrate. The chemistry:

- **Base resin**: epoxy-novolac proprietary formulation (Ajinomoto-internal IP, trade-secret protected)
- **Inorganic filler**: silica + alumina + proprietary filler-treatment chemistry, particle-size distribution tuned for ±2 µm thickness uniformity and 30-50 µm laser-drillability
- **Manufacturing**: B-stage cure film cast on release-liner backing; vacuum-laminated onto BT-resin core at customer (substrate vendor) site

**Manufacturing and redundancy**
- Kawasaki and Gunma are existing production locations. A second plant is effective redundancy only for grades the customer has qualified there; neither the proportion of output by site nor the number of weeks a particular buyer can cover from inventory has been substantiated.
- [Kani-Mitake, Gifu](https://news.ajinomoto.co.jp/2026/05/20260507-02.html): the company announced an approximately ¥1.2bn land purchase, planned construction in 2028 and operation in 2032. This is separate from the Gunma varnish facility.

**Capacity expansion:** [the new Gunma investment](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=22) concerns varnish, with completion planned for FY2029 and mass production in FY2030; it is separate from the land purchase in Gifu. Varnish, coating capacity and qualified output at customer sites are three different constraints.

**Customer concentration:** the substrate fabricator laminates the film and the end customer helps specify the package. Even if Ibiden, Unimicron, Nan Ya PCB, Shinko and AT&S source equivalent grades, one accelerator redesign could affect several fabricators together; the issuer’s divisional results do not establish a customer-by-customer share of sales.

**Pricing and product mix:** [management reports stronger high-performance demand and an improving mix](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=20), but does not separate like-for-like film price, square metres shipped and income from adjacent products; an assumed contract reset or AI premium belongs in the scenario inputs.

[Ajinomoto Build-up Film](https://www.ajinomoto.com/innovation/our_innovation/buildupfilm) forms the insulating layer separating copper conductors; the fabricator drills selected connections through it and deposits metal to carry signals between layers. Count dielectric applications across both faces once. Copper planes, redistribution layers on a separate interposer and layers of DRAM in a memory stack are three different quantities.

A substrate manufacturer laminates and cures a partly reacted film, forms vias and builds the next copper layer. The following process settings are engineering illustrations; actual film thickness, dimensions and process windows vary by grade, plant and design, and do not establish a customer bill of materials.

| Step | Process | Equipment | Parameters / yield drivers |
|---|---|---|---|
| 1 | **Vacuum lamination** of ABF film onto prepared core / previous build-up layer | Vacuum laminator (Meiki, Nikko-Materials, Apic Yamada) | 100-130°C, 5-15 atm, vacuum 1-10 Pa; air-pocket elimination is binary pass/fail; conformal flow over 15-25μm Cu trace topology |
| 2 | **Thermal cure** (B-stage → C-stage advancement) | Convection oven | 130-180°C × 30-90 min; cure-profile drift compresses Dk uniformity and downstream lithography registration |
| 3 | **Laser drilling** of micro-vias through cured ABF | UV / CO2 laser drill (Mitsubishi Electric, Via Mechanics, Disco) | A 40µm insulating layer drilled to 40µm diameter implies a 1:1 depth-to-diameter ratio; taper and wall roughness affect copper adhesion |
| 4 | **Desmear** + plasma cleaning of via walls | Wet desmear (KMnO4 swell-and-etch) + plasma | Wall roughness 0.5-1μm Ra target; over-etch erodes filler particles, under-etch leaves smooth resin that fails Cu adhesion |
| 5 | **Electroless copper seed** on top surface + via walls | Electroless plating bath (Atotech, Uyemura) | 0.5-1μm uniform Cu seed; thickness uniformity controls flash-etch margin in step 7 |
| 6 | **Photoresist + lithography + electrolytic Cu plating** of trace pattern | Stepper or DI laser writer + Cu plating cell (Atotech, Ebara) | Trace pitch 15-30μm at frontier AI substrate; resist lithography is the geometric throat for downstream layer counts |
| 7 | **Resist strip + flash etch** of seed Cu in non-pattern areas | Wet processing line | Removes seed Cu cleanly without over-etching plated traces |

The cycle repeats for each build-up layer. If a stack has sixteen independent yield-critical steps, 99% success per step leaves 85% cumulative yield whereas 97% leaves 61%. These are sensitivities, not measured yields at a particular fabricator; they explain why a buyer needs more than a lower film quotation to justify changing the dielectric.

**ABF chemistry and B-stage behavior**: the B-stage film is "tacky-flowable": the epoxy-novolac base resin is partially polymerized (~30-50% conversion) such that it deforms under heat and pressure to conform to substrate surface topology (covering 15-25μm-thick Cu traces from the previous build-up layer) without flowing so freely that it migrates off-panel. Inorganic filler loading (~50-70% by weight, silica + alumina + proprietary surface-treated particles) tunes four critical properties:
- **Thermal expansion**: filler reduces CTE from ~60 ppm/°C (pure resin) to 12-17 ppm/°C (filled film), targeted at substrate-core CTE to minimize panel warpage
- **Laser drillability**: filler particle-size distribution (peak at ~3-5μm with controlled tail to <10μm) enables clean 30-50μm via walls; oversized filler grains cause jagged via walls that fail Cu adhesion
- **Dielectric constant**: filler chemistry tunes Dk to ~3.5 for controlled-impedance routing at high-speed signals
- **Mechanical strength**: filler provides post-cure stiffness for downstream handling without crack propagation

The manufacturing advantage we would test is the ability to change filler distribution and surface treatment without narrowing the customer’s lamination and via-processing window. Compare the yield and rework rate after a competing formulation has run a full stack at a second plant; a coupon demonstrating a similar dielectric constant answers a narrower question.

Storage life and upstream order cover vary by grade. What matters in a supply interruption is the inventory already inside its usable window at the qualified coating partner and substrate maker, with no credit for an unqualified substitute.

**Ajinomoto Fine-Techno (AFT)** is the wholly-owned operating subsidiary that produces ABF; established 1998 as the fine-chemicals consolidation entity. AFT's revenue + profit consolidate fully into parent Ajinomoto.

## Industry Context

The ABF substrate supply chain has three functionally distinct layers: **dielectric film** (Ajinomoto monopoly), **substrate fabrication** (Ibiden / Unimicron / Nan Ya / Shinko private / AT&S oligopoly), **end-customer packaging** (TSMC CoWoS / Intel Foveros / Samsung I-Cube), plus several adjacent material monopolies (MGC BT resin, Nittobo glass cloth, Taiyo Ink solder mask). Full sector context: [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]].

**Where Ajinomoto sits in the value chain:** using the illustrative $4–8 of film per accelerator, $400–1,000 substrate and $5,000–40,000 finished package, we get 0.4–2.0% of the substrate price and 0.01–0.16% of finished-package value. A customer therefore saves little on the assembled part by negotiating down film prices if a cheaper dielectric costs even a fraction of a percentage point of substrate yield.

**End-to-end advanced packaging process flow (AI accelerator example)**: ABF consumption sits in the organic-substrate-fabrication stage, which is one of 8 distinct process stages composing an end-to-end advanced AI accelerator package. Using NVIDIA B300 / Intel EMIB-T as reference architectures:

| Stage | Process | Location | Output / key components | ABF involvement |
|---|---|---|---|---|
| 1 | **Front-end wafer fabrication**: compute die, I/O die, chiplet logic | TSMC N3/N4 fab (Hsinchu, Phoenix) | Singulated logic dies | None |
| 2 | **HBM stack fabrication**: DRAM die stacks with TSVs and base-die controller | SK Hynix / Samsung / Micron memory fabs | HBM3E / HBM4 stacks (8-16 dies per cube, 24-36 GB capacity) | None |
| 3 | **Silicon interposer fabrication**: TSV etching, on-wafer RDL, micro-bump formation | TSMC CoWoS line (Longtan / AP6 / AP7) | Silicon interposer with TSVs + 4-6 RDL layers + micro-bumps (40-100μm pitch) | None |
| 4 | Organic substrate fabrication: core, dielectric and plated copper | Ibiden, Unimicron, Nan Ya PCB, Shinko and others | The substrate connects fine interposer wiring to the board through a design-specific number of build-up layers | Measure laminated area divided by panel utilisation and yield; there is no verified mass per accelerator in the evidence here |
| 5 | **Die-to-interposer attach**: compute die + HBM stacks bonded to silicon interposer | TSMC CoWoS line | Compute die + HBM mounted on silicon interposer via micro-bumps (40-100μm pitch) or hybrid bonding (1-9μm pitch at frontier HBM4) | None |
| 6 | **Interposer-to-substrate attach**: silicon-interposer-with-dies assembly bonded to organic substrate | TSMC CoWoS line | Full stack: dies → silicon interposer → organic substrate, via flip-chip bumps (~150-200μm pitch) | ABF already consumed in stage 4 |
| 7 | **BGA ball attach + underfill + overmold**: board-level interconnect + mechanical protection | TSMC CoWoS or OSAT (ASE, Amkor) | Finished package with thousands of BGA balls (B300: ~5,000+ balls at 0.8-1.0mm pitch) | None |
| 8 | **Test + burn-in + ship**: electrical test, thermal cycling, screening | TSMC + OSAT | Tested package shipped to OEM (Foxconn, Quanta, Dell, HPE) for server integration | None |

**Interposer vs substrate distinction** (the architectural reason both layers exist):

| Feature | Silicon interposer (stage 3, TSMC) | Organic substrate (stage 4, Ibiden / Unimicron, ABF-based) |
|---|---|---|
| Base material | Silicon wafer (12") | BT-resin core (from MGC) + ABF build-up dielectric (from Ajinomoto) |
| Fabrication location | TSMC CoWoS line | Substrate-vendor specialized factory |
| Trace pitch | 1-2μm (lithography-defined on silicon) | 15-30μm (laser-drilled vias + photolithography-defined Cu traces) |
| Connection pitch (top side) | 40-100μm micro-bumps to dies | 150-200μm flip-chip bumps to interposer |
| Connection pitch (bottom side) | (Connects to substrate above, not PCB) | 0.8-1.0mm BGA balls to PCB / motherboard |
| RDL / build-up layers | Interposer routing count | Total dielectric laminations on both faces, separately specified; eight on either face would mean sixteen in all |
| Cost per cm² | 10-30× organic (silicon front-end-grade) | Baseline |
| Function in package | High-density die-to-die interconnect with minimum signal loss | Fan-out from interposer-pitch (~100μm) down to board-pitch (~1mm); mechanical support for BGA attachment to PCB |
| ABF presence | No ABF assumed on the silicon routing layer | Organic dielectric may use ABF or another qualified film, independently of the core material |

The substrate spreads densely spaced die connections to the coarser ball pattern used on the circuit board. A tenfold difference in connection pitch does not imply a hundredfold difference in physical area: the arrays need not have the same number of populated positions, and power and ground can share planes. Reticle count refers to lithographic exposure area; neither that count nor ball pitch gives us the laminated area of the finished substrate.

**Where ABF demand growth comes from in this flow**:

1. If the carrier body changes from an illustrative 80 × 100mm to 120 × 180mm, area rises 2.70× before cutting losses. The number of usable carriers per panel changes in whole units, so the amount of film bought per carrier can increase faster than finished area. We would not assign either footprint to a production SKU without a drawing.

2. For a symmetric design changing from eight dielectric layers on each face to ten, the total rises from 16 to 20, a 25% increase at unchanged area and yield. Different layer counts or dielectric choices on the top and bottom require adding the two actual stacks; a bridge does not specify them.

3. **Yield:** if all rejects occur after the final layer is deposited, at 85% yield the vendor buys 1 ÷ 0.85 = 1.176 full stacks of film per good package. Early detection reduces the extra film wasted, and higher yields reduce consumption per finished package at fixed output.

4. **CoWoS-L:** [TSMC describes local silicon interconnects embedded in a redistribution-layer interposer](https://investor.tsmc.com/static/annualReports/2025/english/pdf/2025_tsmc_ar_e_ch5.pdf#page=3). This is distinct from the organic substrate below it, so we need its separate area and build-up specification before assigning extra film demand to the interposer change.

5. Embedding a silicon bridge in the carrier (Intel EMIB) can redistribute routing away from a full silicon interposer, whilst a vertical die stack (Foveros) changes how the dies connect. The net change in film demand is positive only where the resulting area, dielectric count and processing losses per good substrate increase in aggregate.

6. **HBM stacking:** replacing solder connections inside a memory stack changes the bonding process. Counting a separate organic substrate for every additional stack would overstate film demand on a design where multiple stacks share the same interposer and package substrate.

7. A glass core can replace woven reinforcement whilst retaining organic wiring layers on both faces. A supplier that captures those layers can still lose volume if flatter substrates increase final yield faster than customer shipments grow.

Routing more signals through a larger carrier supports the film case when the substrate vendor can laminate the additional layers. If poor yields at the substrate line prevent panel starts or the customer moves connections into the interposer, the same chip roadmap can produce less billable film than a calculation based on delivered computing capacity would imply.

**Pricing and capacity:** a mix shift to larger packages raises demand for film area without proving a rise in the price per square metre. [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]] places the current constraint in build-up lines and T-glass, consistent with management’s [statement on available coating capacity](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=22); we would require a realised, like-for-like invoice comparison before adding a blanket film increase on top of the mix benefit.

**Competitive landscape**: see Sector note for full vendor matrix. Top-level dynamics:

| Competitor | Share | Threat horizon | Likelihood of taking >5% share by 2030 |
|---|---|---|---|
| **Sekisui Chemical** (SAP build-up film, since 2014) | ~5% | Current | Capped at low-end / niche substrate |
| Hanwha E-ssential HBF | Commercial share unverified | Qualification in progress at the [June report](https://www.thelec.kr/news/articleView.html?idxno=58305) | Request a named customer and repeated orders |
| **Sumitomo Bakelite** | <2% | Current | Minimal: has tested but never volume-adopted |
| **Resonac / Hitachi Chemical** | <1% | Current | Minimal at high-end ABF |
| **Thintronics** (US startup) | 0% | 2028+ | Low: no substrate-vendor qualification |
| **Qin Film** (China) | 0-1% | Current Chinese-domestic | Locked out of Western supply chain |
| Samsung Electro-Mechanics glass core | Initial reliability test reported | Supplier targets 2028 | A core can change without displacing the film on either face |

**Adjacent material monopolies in the substrate stack**:
- **Mitsubishi Gas Chemical** (BT resin core, ~70-80% share): second monopoly; pricing power is parallel to Ajinomoto's
- **Nittobo + Asahi Kasei** (glass fiber for BT resin reinforcement): ~3-supplier oligopoly; Nittobo announced 20% price hike 2025
- **Taiyo Ink** (solder mask, ~60% share): adjacent quasi-monopoly

**Supplier concentration:** [Shinko delisted on 6 June 2025](https://www.shinko.co.jp/english/ir/faq/) following the JIC-led transaction. A change of ownership does not establish a change of dielectric; the material exposure changes when a customer moves a qualified part or approves an alternative recipe, and geographic diversification of substrate assembly can still leave the same upstream film supplier in place.

**Glass-core adoption and the outer dielectric**

| Fabricator decision | Potential benefit | Evidence required before assigning the saving |
|---|---|---|
| Match thermal expansion to silicon | Less distortion on reflow as body size rises | Finished-package warpage after temperature cycling at the target dimensions |
| Route through the core | Finer redistribution or more connections | Working through-glass vias after plating and cycling, including failures on a full panel rather than a test coupon |
| Change the insulating material | Lower dielectric loss on a given signal path | Insertion loss for the complete routing geometry including copper, interfaces and connectors |
| Increase stiffness | Easier registration during assembly | Net yield after handling, edge damage and singulation. Greater stiffness alone does not prove reliability |
| Retain or replace the organic build-up | Retain existing process steps where electrical and mechanical tolerances allow | Cross-section of the production carrier, film supplier, layers on each face and number of panels scrapped |

A prototype passes one manufacturing test at a time, whereas the customer buys finished assemblies which must still work after reflow and repeated thermal cycling. The relevant cost comparison includes the price of broken panels and of the good compute dies lost in a failed package. We do not have matched production data on the two alternatives from which to infer a universal yield advantage or cost multiple.

**Customer evidence**

[the reported Broadcom test](https://www.thelec.net/news/articleView.html?idxno=16764) moves first finished-package reliability evidence into 2026, but a passing prototype does not establish production yield at the target package size.

The glass supplier can win the core without supplying a single layer of the build-up dielectric. An announced production date would still require us to revisit the original CLOSE rule; the earnings consequence depends on film placement and process yield on the customer’s production line.

A successful glass core could reduce the woven reinforcement required by [[Theses/3110 - Nitto Boseki]] before it changes demand for the outer dielectric layers. If yields improve, less film will be scrapped per saleable substrate, so the upside also depends on whether larger formats or more wiring layers absorb that saving.

## Key Metrics

### 28 December 2026 close, trailing accounts to 30 September

Group figures combine [March 2026 annual accounts](https://news.ajinomoto.co.jp/2026/05/2026_05_07_03.pdf) and [September half less comparator](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/0/link/FY26Q2_Tanshin_E.pdf). Business profit includes the share of associates and joint ventures and excludes other operating items.

| Metric | Value | Notes |
|---|---:|---|
| Stock Price | ¥4,301 | FMP [local close](https://finance.yahoo.com/quote/2802.T/history/), 28 December 2026 (2802.T) |
| Market Cap | ~¥4.09tn | September 951.316m net shares less 2.388m acquired in [October](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261104/main/0/link/20261104_E.pdf) and [November](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261116/main/0/link/20261116_E.pdf), other movements excluded. The [January cancellation](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261224/main/0/link/20261224_E.pdf) concerns stock already in treasury |
| EV/Revenue | 2.65× | ¥4.29tn over ¥1.676tn trailing sales. September bonds and borrowings ¥421.50bn less ¥159.40bn cash, plus ¥11.44bn spent on the two purchases; before leases and minority interests |
| Revenue Growth | +3.5% YoY | Six months to September, ¥831.16bn. [Full-year plan](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/02/link/FY26Q2_Forecast_E.pdf) ¥1,767bn |
| Gross Margin | 38.1% | ¥639.18bn group gross profit over trailing sales, no standalone film margin inferred |
| Operating Margin | 11.6% | ¥220.05bn IFRS operating profit including gain on the head office property sale; trailing business profit ¥203.01bn, 12.1% |
| Business profit | ¥210bn FY3/27 plan | Functional Materials ¥76.5bn on ¥133bn sales, 36.4% of group business profit. Includes products beyond ABF |
| FCF Yield | 2.92% | ¥220.15bn cash from operations less ¥108.82bn purchases of equipment and intangibles = ¥111.33bn; excludes property sale proceeds |
| Price / guidance | 29.9× | [March 2027 EPS ¥141.78](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/0/link/FY26Q2_Tanshin_E.pdf#page=2), ¥52 annual dividend or 1.23%; 31.6× excluding the tax item described below |

> [!question] 2026-05-16 → Addressed 2026-05-16
> **Prompt:** *What is the reason for the large delta between P/E ratio and FCF yield. Is normalised FCF yield closer to its reported FCF yield today or closer to its P/E ratio.*
>
> **Response:** The ~100-140bps spread (FCF yield 3.5-4% vs P/E-implied earnings yield 2.6%) reflects four drivers — D&A timing lag ahead of capex catch-up, ¥40-60B working capital release from 2023-2025 SCM program, ~100-200bps cash-tax-below-P&L-tax deferred benefit, and equity-method JV dividend overhang above recognized earnings. Normalized FCF yield (post-capex-peak + segment-margin capture) lands ~4-5% near-term and ~6-7% by FY2030 — structurally closer to reported FCF yield than to P/E-implied earnings yield, because the P/E 38× embeds a growth-markup premium on FY2028+ EPS expansion (¥140 → ¥260-300 bull) rather than a fair-value-on-current-earnings signal. Full reconciliation table + normalized-yield trajectory: §Key Metrics → Valuation Decomposition: SOTP and FCF Bridge.

### Valuation Decomposition: SOTP and FCF Bridge

An illustrative 22× multiple on after-tax operating income for the residual businesses gives us a way of testing the price paid for electronics without treating a historical packaged-food multiple as a guaranteed floor.

**Segment valuation:** the original split applied a food peer P/E directly to business profit and deducted the resulting amount from equity value. That overstates the support from food because the denominator precedes financing costs, tax, minority interests and part of the central cost burden. As a cross-check, the [FY3/27 plan](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/02/link/FY26Q2_Forecast_E.pdf) leaves ¥133.5bn of business profit outside Functional Materials after shared costs. At a hypothetical 30% tax rate and 22× after-tax operating profit the residual businesses support about ¥2.06tn of enterprise value before net debt and other claims. We cannot subtract this enterprise value from market capitalisation and call the remainder the value of ABF.

**Cash conversion:** compare operating cash less cash purchases of tangible and intangible assets with parent earnings over a complete investment cycle. The [¥7.5bn Fine-Techno tax accounting effect](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261126/main/00/link/20261126_E.pdf#page=3) increased reported net earnings without a corresponding current cash receipt; inventory investment and the timing of capacity payments can move conversion in the opposite direction. A historical cash yield measured on the previous market capitalisation is a poor basis for projecting cash available to shareholders through the Gunma build.

At ¥4.29tn of simplified enterprise value, allocating ¥2.06tn to the other operations leaves ¥2.23tn, equivalent to 41.7× the ¥53.55bn of after-tax Functional Materials business profit on the same 30% tax convention. Each turn added to or removed from the residual multiple changes that implied valuation by ¥93.45bn, or 1.75 turns of the materials denominator. This is a sensitivity to the value of food and healthcare and does not isolate ABF, allocate corporate debt twice or claim the segment has a separately observable trading multiple.

## Management and culture

Hypothesis: Weak fit on [[Lens - Management and Culture]]: Gate 1 passes (the feed is electronic-materials adjacency, not MSG). The July share price and reports of a broad film increase were historical inputs; the latest disclosure does not separate realised prices by grade. [MC-1b] Shigeo Nakamura (CEO 3 Feb 2025 after Fujie's Dec-2024 illness; first technology-background president) started ABF R&D in 1996, holds 512 patents (company #1 by invention-contribution, end-FY2024), ran Fine-Techno Jun 2019–Jun 2021, then Brazil Foods (Apr 2022); 19 May 2026 AGM notice: 16,616 shares (0.00%). [MC-2] FYE-Mar-2026 CEO pay ¥183M; 19 May 2026 Compensation Committee recast 2026–2029 BIP as ROIC 12.4% 30% + relative TSR vs TOPIX 30% + GHG/engagement/gender/brand 40%; ROIC weight cut from 60% (25 May 2020), no ABF-volume KPI; 30 Jul 2026 continuation disposes 751k shares, no clustered open-market buys. [MC-7] 34,787 employees (31 Mar 2026 yukaisho) in product/functional form: Food at Representative EO (Sakakura), Bio & Fine Chemicals at EO-VP (Arashida), AFT a 473-person Kawasaki subsidiary (¥98.4B sales / ¥53.0B OP). [§4] [The November merger agreement](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261126/main/00/link/20261126_E.pdf#page=1) targets 1 April 2027. [MC-6]/[G-10]: compare engineering staffing, the time taken to authorise a new line and product-level reporting after integration with the earlier standalone operation.

## Bull Case

**FY2030 segment-share extension scenario**

For the packages which do move to a larger format, retain the original assumptions of twice as many finished devices, 2.5× the area, 1.20× the number of layers and 1.15× the realised price per unit of film. A 10% relative gain in final yield divides required starts by 1.10; if every reject consumed all its film, eligible revenue would thus grow 2 × 2.5 × 1.20 × 1.15 ÷ 1.10 = 6.27×, replacing the prior 7.6× illustration.

The share of [FY3/27 Functional Materials sales of ¥133bn](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/02/link/FY26Q2_Forecast_E.pdf) exposed to all four changes matters more than a further turn of the package multiplier. Holding the rest of that division flat, applying a 50% business margin to the division and growing the other businesses’ sales and profit (¥1,634bn and ¥133.5bn after shared costs) by 3% annually for four years gives the following sensitivities.

| Starting sales exposed | FY2030 Functional Materials sales | Division business profit | Share of group sales | Share of group business profit |
|---|---:|---:|---:|---:|
| 10% | ¥203bn | ¥102bn | 9.9% | 40.3% |
| 25% | ¥308bn | ¥154bn | 14.4% | 50.6% |
| 50% | ¥484bn | ¥242bn | 20.8% | 61.7% |

The company does not disclose the exposed fraction or a pure-film margin. At 25% exposure, the division accounts for half the business profit only if it can supply more than twice today’s sales and maintain a 50% margin through the expansion; that is a demanding capacity and qualification assumption even before discounting the earnings to today.

**What has to go right**:
1. The chip designer specifies more carrier area or routing layers on designs accounting for enough of the current film business to matter, with the new lines at substrate manufacturers qualified in time to process them.
2. Higher grade mix and pricing cover the cost of the additional varnish and coating capacity, and a second supplier does not win volume by underwriting the customer’s requalification costs.
3. If glass cores move into production earlier than planned, the substrate fabricator retains enough organic build-up layers to offset the reduction in film wasted on rejected substrates.

## Bear Case

At the 28 December FMP close of ¥4,235 we pay 29.9× [March 2027 guided EPS of ¥141.78](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/0/link/FY26Q2_Tanshin_E.pdf#page=2); removing the [¥7.5bn deferred tax benefit](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261126/main/00/link/20261126_E.pdf#page=3) from ¥135bn of parent earnings at the same share count gives ¥133.90. At an illustrative 25× that figure the shares would be ¥3,348, 21% below the close, without Hanwha ever qualifying a competing film. The [17.98m treasury shares due for cancellation on 25 January](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261224/main/0/link/20261224_E.pdf) have already been repurchased and contribute no further EPS uplift.

A permanent glass core can still carry build-up dielectric. [DNP’s ¥43B Kuki project](https://www.global.dnp/en/news/detail/2026/12/03/) targets FY2030 volume, not 2028; it is neither TSMC’s commercial roadmap nor a rival dielectric qualified at Ibiden.

A competing dielectric or an AI order correction could reduce profit even before the new capacity is depreciated; these mechanisms can coincide and their effects should not be added mechanically.

1. If a substrate fabricator pays to qualify Hanwha and then moves a second design to it, the alternative quote can reduce Ajinomoto’s realised price on the business it keeps. We would compare matched grades before and after the award, rather than assume the rival’s percentage of volume is the full extent of the profit at risk.

2. A 30% reduction in shipments on the exposed designs would reduce divisional sales by 7.5% at the 25% exposure in the bull illustration, or 15% at 50% exposure, holding content and pricing constant. [[AI Bubble Risk and Semiconductor Valuations]] supplies the scenario; we have no disclosed AI-only sales fraction.

3. If a customer loses access to a qualified coating line, the [Gifu project](https://news.ajinomoto.co.jp/2026/05/20260507-02.html) is too late to protect near-term production. The recovery time will depend on the formulation, partner stocks and qualification of a second location, all of which remain open.

**Price sensitivities:** ¥3,400–3,800 is 10–20% below the 28 December close of ¥4,235; a prolonged disruption taking the shares to ¥2,500–3,000 would cost 29–41%. These are stress levels, with no measured probability attached to either outcome.

**What has to go wrong**:
1. Hanwha HBF + glass substrate timeline accelerates faster than the qualification-cycle moat anticipates.
2. AI substrate end-demand collapses on hyperscaler capex digestion (J.P. Morgan $650B threshold not met).
3. Substrate-vendor pricing power compresses (TSMC vertical integration of CoWoS carrier substrate, Intel EMIB-T cost discipline at scale) cascading upstream.
4. ABF segment capex cycle (¥60-100B 2024-2032) compresses segment ROIC faster than the AI-substrate margin tailwind compounds.

The degree to which the Gunma facilities could substitute for a particular Kawasaki process remains the largest uncertainty in quantifying a production outage.

## Catalysts

| Date / window | Event | Direction | Significance |
|---|---|---|---|
| Next nine-month disclosure | Functional Materials revenue and business profit | Both | Compare the December quarter with ¥40.1bn in July–September and recalculate March sales required to cross ¥150bn |
| Year ending 31 March 2027 | Functional Materials annual results | Both | ¥133bn sales and ¥76.5bn business profit guided; reconcile to a film-only operating margin where available |
| 1 April 2027, planned | [Fine-Techno absorption](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261126/main/00/link/20261126_E.pdf#page=3) | Both | Look for continued divisional disclosure and capital approvals; the accounting tax benefit has already been recognised |
| 2027 | Hanwha evaluation at a substrate manufacturer | Adverse on conversion | Require customer approval and recurring orders; no fixed first-qualification date assumed |
| H2 2027 | Package dimensions and dielectric specifications on the next accelerator | Both | Compare area and layer count per accepted substrate, not an assumed body size |
| 2028, planned | Kani-Mitake construction | Both | Check actual start, cost and duplicative versus incremental capacity |
| 2028–29 | Glass-core production decisions | Both | Identify the layer replaced, the coating supplier and the change in panel yields |
| FY2030 | [Gunma varnish production](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=22) | Both | Check coating capacity and qualified sell-through alongside factory completion |
| 2032, planned | Gifu start-up | Positive on qualification | Measure transferable volume at the new plant, not the date of construction alone |

- **FY guidance raise on electronic materials (Aug 6, 2026)**: sales ¥1,723B→¥1,732B; business profit ¥197B→¥202B; entire uplift in Healthcare & Others on strong AI/server/network ABF demand ([[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]); Fine-Techno absorption merger planned Apr 1, 2027.

## Risks

**Thesis risks (investment case is wrong)**:

1. **Hanwha E-ssential HBF qualification faster than the 18-36 month base-case timeline.** Hanwha has Korean memory-ecosystem commercial relationships that may compress qualification cycles at SK Hynix-adjacent substrate vendors (Simmtech). If HBF qualifies at Simmtech + Samsung Electro-Mechanics by 2027 and reaches 8-12% global share by 2029, the monopoly-multiple narrative breaks and segment operating margin compresses to 38-42%.

2. **Glass-core transition:** a TSMC volume roadmap by 2028 would meet the registered review condition. The economic damage to Ajinomoto depends on whether the customer eliminates outer organic layers, changes dielectric supplier, or improves yield enough to reduce scrapped film faster than package area grows.

3. **Substrate-vendor pricing pass-through breaks.** Ibiden + Unimicron consume ABF as a cost of goods sold and pass through to end customers. If TSMC vertically integrates CoWoS carrier substrate at Chunan, Unimicron's substrate-vendor margin compresses and substrate vendor pricing power against Ajinomoto compresses correspondingly. Ajinomoto film ASP could face structural pressure 2027-2028 even at constant AI substrate volume.

4. **AI capex digestion / hyperscaler reset.** Hyperscaler capex compresses through 2027 (per [[AI Bubble Risk and Semiconductor Valuations]]: $650B revenue requirement vs current monetization lag); AI accelerator orders drop 25-40% in a single 6-12 month window. ABF segment growth flattens; multiple compresses.

5. Group investment can improve the growth of food or healthcare while slowing a profitable film expansion. Compare the incremental return and customer-backed volume on each programme before judging the allocation from the size of the budget.

**Position risks (thesis right but stock falls)**:

6. A Kawasaki disruption could also interrupt several substrate customers at once. A second qualified source lowers the interruption cost but can increase competition for the business once production resumes.

7. **Conglomerate-discount sustainability.** Even if Electronic Materials compounds at the bull-case trajectory, management may never proactively spin / list / separate the segment. Equity remains permanently structurally undervalued without a forcing-function catalyst.

8. **JPY appreciation against USD / TWD.** Substrate vendors and end customers price in USD; Ajinomoto reports in JPY. A 10-15% JPY appreciation (e.g., BOJ rate normalization, US Fed cuts) compresses reported ABF revenue + earnings 8-12% without operating-business change. JPY currently ~¥155/USD (favorable); BOJ exit from negative rates already priced in but currency direction uncertain.

9. **Food / amino-acid segment margin compression.** US frozen-food competitive intensity, Asian seasoning input cost inflation, or animal-nutrition cyclicality could compress 70%-of-revenue food segment margin by 100-200bp, compressing consolidated EPS 5-8% even with strong ABF growth. The equity narrative is more vulnerable to food-segment shocks than the underlying ABF franchise warrants.

10. **Crowded long.** Ajinomoto is increasingly being identified by Japanese institutional + Western semi-focused funds as the "hidden Japanese semi-monopoly trade" (alongside [[Theses/6981 - Murata Manufacturing]]). Positioning risk if the trade becomes consensus and faces multi-fund unwind on AI cycle concerns.

## Conviction Triggers

### Review at 29 December 2026

The nine-month result will tell us how much of the >¥76.7bn needed in the second half has shipped. Functional Materials earned 58.5% on first-half sales of ¥73.3bn on a business-profit basis, a proxy that includes other products; neither the full-year Electronic Materials operating margin nor Hanwha’s H2 2027 qualification condition is settled, thus HIGH remains open. [Broadcom’s reported first reliability pass on Samsung’s glass core](https://www.thelec.net/news/articleView.html?idxno=16764) still allows organic build-up film on both faces; TSMC packaging the sample establishes no TSMC volume timetable. Neither the joint margin/qualification LOW test nor either CLOSE condition is evidenced.

### Registered conditions

→ **HIGH if**: Electronic Materials FY2026 segment sales exceed ¥150B (+50% YoY vs current run-rate +31%) AND segment operating margin holds above 50% AND Hanwha HBF fails to qualify at any major substrate vendor by H2 2027. This combination validates the AI-substrate compounding case beyond current model and removes the largest visible competitive threat. Stock target would be ¥9,000-11,000 over 24 months.

→ **LOW if**: Electronic Materials segment quarterly operating margin compresses below 42% for any single quarter (FY2026 or FY2027) AND Hanwha HBF or another competitor qualifies at Ibiden / Unimicron / Nan Ya for AI substrate spec. This combination signals the monopoly-margin franchise is structurally compressing. Reduce position, re-underwrite at ¥4,000-4,500.

→ **CLOSE if**: TSMC announces glass substrate volume production timeline within 24 months (2028 or earlier) on CoWoS or successor packaging, OR Hanwha E-ssential reaches ≥10% global ABF share confirmed by independent industry research within 36 months. Either condition fundamentally compresses the structural monopoly narrative; conviction MEDIUM cannot survive demonstrated competitive displacement.

## Mental Models

<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-10 batch-9 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Automation & AI Readiness]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- Generalist [G-13] · film per good package. If substrate vendors improve yields they use fewer sheets per shipped package; we need evidence on the proportion of today’s sales going to the designs actually getting larger before treating geometry on a single frontier part as an earnings forecast. (29 December 2026)
	- The July price-hike assumption conflicts with the subsequent [capacity disclosure](https://www.ajinomoto.co.jp/company/en/ir/event/presentation/main/011111116/teaserItems1/01/linkList/03/link/FY26Q2_Presentation_E_with%20Script.pdf#page=22) and the distinction between film availability and substrate scarcity in [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]. We use the disclosed divisional forecast until matched prices, equivalent grades and area shipped can be reconciled.
	- Generalist [G-8] · ~~Palliser’s proposal proved a uniform 30% increase in film prices~~ → Retired 2026-12-29: an activist demand and improved divisional disclosure do not identify realised pricing by grade or the quantity repriced.
	- Generalist [G-3] · the July price and 48× earnings comparison described the earlier market enthusiasm. At 31.6× the March plan excluding the tax item, a reversal in pricing still matters even if the food operations grow.
	- Management & Culture [MC-1] · the cash commitment to varnish capacity tests how much demand is incremental to existing production. Validate utilisation on the new formulation before capitalising all of the capacity.
	- Management & Culture [MC-2] · incentive duration: 2026–2029 BIP is 30% ROIC / 30% relative TSR / 40% ESG-engagement-brand; ROIC weight cut from 60% (2020); no ABF-volume metric; CEO 16,616 shares (0.00%), no clustered buys.
	- Management & Culture [MC-3] · originator-to-CEO hop count: Nakamura is the 1996 ABF originator (512 patents, Fine-Techno president 2019–21) seated 3 Feb 2025 via emergency succession after a Brazil-Foods rotation.
	- Management & Culture [MC-7] · product org: 34,787-person Japanese product/functional form; Food outranks Bio & Fine at the EO table; AFT still a 473-person subsidiary.
	- Management & Culture [MC-6] · AFT absorption entropy: 6 Aug 2026 policy to absorb Fine-Techno 1 Apr 2027 is the §4 swing: hop-count collapse vs food-conglomerate process tax.
- [G-10] · [the Fine-Techno merger agreement](https://www.ajinomoto.co.jp/company/en/ir/news/news-20261126/main/00/link/20261126_E.pdf#page=3) gives management the opportunity to move capital towards new dielectric formulations, but buyers facing rising prices also have an incentive to fund a second source. We would reassess if a substrate maker publishes commercial volumes and yield parity on an alternative film at the same layer count, or if the merged business ceases to disclose enough detail to measure incremental returns.

## Related Research

- [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]

- [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]]: sector primer documenting the full ABF substrate stack (Ajinomoto + MGC + substrate vendors + end customers); this thesis is the upstream-monopoly leg of the substrate-stack capital-allocation framework
- [[Sectors/Semiconductor Foundries]]: TSMC CoWoS + Intel Foveros / EMIB / EMIB-T + Samsung I-Cube demand engines that drive substrate body-size growth and ABF consumption
- [[Sectors/Semiconductor Capital Equipment]]: substrate manufacturing equipment + adjacent specialty equipment / materials context
- [[Sectors/Compute & AI Compute Accelerators]]: end-customer demand (NVIDIA / AMD / AVGO / Intel / hyperscaler ASIC) that flows through substrate vendors to ABF
- [[Sectors/DRAM & HBM Memory]]: HBM stack integration; HBM-base-die substrate is the Hanwha HBF qualification entry point
- [[Sectors/MLCC & Power Semiconductors]]: adjacent Japanese specialty monopoly precedent ([[Theses/6981 - Murata Manufacturing]])
- [[Theses/TSM - Taiwan Semiconductor]]: CoWoS demand engine; carrier-substrate franchise that consumes ~40-45% of total ABF for AI; glass-substrate disruption risk to ABF
- [[Theses/INTC - Intel]]: Foveros + EMIB + EMIB-T advanced-packaging franchise; Ibiden / Shinko substrate consumption that drives ABF demand
- [[Theses/NVDA - Nvidia]]: Blackwell + Rubin substrate consumption volumes that drive ABF body-size growth
- [[Theses/AMD - Advanced Micro Devices]]: MI accelerator + EPYC chiplet substrate consumption
- [[Theses/AVGO - Broadcom]]: custom-ASIC substrate consumption via TSMC CoWoS
- [[Theses/BESI - BE Semiconductor Industries]]: hybrid-bonding tooling at die-substrate interface; substrate spec evolution drives BESI throughput requirements
- [[Theses/000660 - SK Hynix]]: additional HBM stacks can require a larger shared package; we should not count one additional organic substrate per stack.
- [[Theses/6981 - Murata Manufacturing]]: analogous Japanese specialty-monopoly-hidden-in-mid-cap precedent; MLCC market position similar to ABF substrate-materials position
- [[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/KLA - KLA Corporation]]: semicap front-end + advanced-packaging equipment cluster that supports the substrate-volume narrative
- [[AI Bubble Risk and Semiconductor Valuations]]: AI capex monetization gap framework; bear-case Mechanism 2 (AI demand reset) source
- [[Research/2026-05-16 - Insight Surface Scan]]: surface scan that flagged Ajinomoto as top-priority initiation candidate (Insight #1)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: adjacent packaging equipment / materials context; cites Ajinomoto ABF 98% IP licensing on substrate dielectric
- [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Ajinomoto vs Advantest on ROIC × valuation × growth; documents the conglomerate-discount asymmetry vs the AI-purity premium, the ~75% shared AI-capex driver correlation, and the segment-vs-group ROIC parity that defines the preference trigger between the two names
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]: Guidance raise; ABF AI demand; Fine-Techno merger plan
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]

- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]] — Thintronics targets ABF with a competing film; no qualification disclosed (matches Insight #3 'Low' threat row)
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]] — TrendForce (19 Oct): high-performance package-substrate lead times 48–56 wks, MLCC 35 wks vs ~12 balanced; Nvidia ~₩2tn into SEMCO, Sejong MP Sep 2028; Morgan Stanley $14.3B HP-substrate capex tally with SEMCO ~35% and most capacity after 2H28; SEMCO vs LG Innotek profit divergence [CHOSUNBIZ]
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]

## Log
### 2026-12-24
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~¥3.94T→~¥4.05T (+2.9%); Forward P/E ~27.7x→~28.4x (+2.7%); Dividend yield ~1.2%→~1.1% (-0.05pp). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 4 metrics updated (FMP), 0 material. Forward P/E ~29.2x→~27.7x (-5.2%); Market Cap ~¥4.12T→~¥3.94T (-4.3%). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Forward P/E ~29.7x→~29.2x (-1.8%); Market Cap ~¥4.17T→~¥4.12T (-1.1%). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261210-013809).md]]

### 2026-12-02
- Numbers refresh: 4 metrics updated, 0 material (EV/Revenue fetch_gap, web search inconclusive). Largest Δ: Forward P/E ~27.7x→~29.7x (+7.1%). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261202-214057)]]

### 2026-11-26
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~28.7x→~27.7x (Δ-3.6). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Dividend yield ~1.1%→~1.2% (Δ0.07). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 6 metrics updated, 0 material. Largest Δ: Market Cap ~¥4.72T→~¥4.06T (Δ-14.1). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~¥4.90T→~¥4.72T (Δ-3.7). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Dividend yield ~0.9%→~1.0% (Δ0.06). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E ~37.5x→~36.3x (Δ-3.1). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~¥5.10T→~¥5.19T (Δ1.8). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Market Cap ~¥4.88T→~¥5.10T (Δ4.6). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Forward P/E ~33.5x→~35.2x (Δ5.0). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E ~33.4x→~33.5x (+0.3%). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 6 metrics updated, 0 material. Largest Δ: EV/Revenue ~3.4x→~3.1x. Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: EV/Revenue ~3.2× consolidated→~3.4x. Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260902-215650)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260902-214044)]]
- Numbers refresh: 5 metrics updated, 0 material. Largest Δ: Forward P/E ~40× FY2026E→~36x. Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260902-213416)]]
### 2026-05-16
- Initial thesis created. Conviction: medium — ~95% ABF film monopoly inside ¥1.6T food + amino-acid conglomerate; Electronic Materials segment ¥101B sales (+31% YoY) / ¥55B OP (+35% YoY) / >50% segment margin / 30% of consolidated business profit despite <7% of revenue. AI substrate body-size growth (50×50mm → 120×180mm) + layer-count growth (8 → 16-20) + AI mix shift (40% → 70% → guided 75-85% by FY2030) compound ABF consumption per package on a steeper curve than substrate-vendor ASP step-up the market has already priced. Three credible competitive entrants (Hanwha E-ssential HBF 2026 launch, Sekisui SAP ~5% share, glass substrates at TSMC R&D) cap conviction at MEDIUM; rally to ¥5,269 (vs ~¥4,288-4,939 sell-side avg, Morningstar fair value ¥8,178) has absorbed easy SOTP arbitrage. Three-to-five year compounder bet on a tightening AI-substrate cycle, not a 12-month re-rate. Stock above most consensus price targets but Morningstar fair value implies ~55% upside; bull case ¥8,000-10,000 on AI substrate compounding through FY2028. Reminder to user: run `/graph last` to register new thesis in vault adjacency map.
- Addressed user callouts: 4 [!question] callouts — FY2030 ABF share projection (composite 7.6× revenue multiplier → 32-36% of revenue / 73-76% of EBIT bull, 16-20% / 45-50% bear-bull; Bull Case → FY2030 extension); pre-ABF food peer multiple 20-25× P/E, SOTP attributes ~¥2.6T (~52% MC) to food+amino+healthcare and ~¥2.4T (~48% MC) to Electronic Materials at ~44× standalone OP multiple (Key Metrics → Valuation Decomposition); glass substrate physics — 5-vector advantage (CTE / TGV precision / loss tangent / Young's modulus / thermal conductivity) but glass-core+organic-build-up intermediate architecture preserves ABF demand through 2032+ (Industry Context → Glass substrate displacement physics); P/E-FCF reconciliation — 100-140bps spread driven by D&A lag + working capital release + cash-tax deferral + JV dividends, normalized FCF yield 4-5% near-term and 6-7% by FY2030 closer to reported FCF than P/E-implied 2.6% (Key Metrics → Valuation Decomposition). Conviction unchanged at MEDIUM — analyses validate existing structural framing; no new disconfirming evidence surfaced.
- Addressed user callout: detailed ABF engineering view + end-to-end advanced packaging process flow — added 7-step ABF build-up engineering subsection (Business Model & Product Description → ABF application engineering) covering vacuum lamination → cure → laser drilling → desmear → electroless seed → pattern plating → flash etch, plus B-stage chemistry / filler tuning / 16-layer compounding-yield math showing why Ajinomoto IP is structurally hard to replicate; added 8-stage end-to-end packaging flow table + interposer-vs-substrate fan-out hierarchy distinction (Industry Context → End-to-end advanced packaging process flow) placing ABF consumption in stage 4 (organic substrate fab) of front-end wafer → HBM stack → silicon interposer → organic substrate → die-to-interposer attach → interposer-to-substrate attach → BGA/underfill → test+ship; added 7 ABF-demand-growth drivers including CoWoS-L localized-silicon-bridge and EMIB embedded-silicon architectures, both of which preserve or grow ABF demand even as silicon-interposer demand softens. Conviction unchanged at MEDIUM — engineering deep-dive strengthens the process-moat framing at >50% segment margin; no new disconfirming evidence.
- Refined ABF function framing: added "ABF function — dielectric insulator, not adhesive" lead-in to ABF application engineering subsection (Business Model & Product Description) pre-empting common reader confusion that the film+lamination+cure application sequence implies adhesive function. Clarifies that primary function is electrical insulation between 14-20 copper RDL layers in build-up stack, with vias as controlled punctures of the dielectric; defining specs are dielectric (Dk ~3.5, Df 0.005-0.008, thickness ±2-3μm, laser drillability 30-50μm) not adhesive; categorical placement alongside FR-4 prepreg / low-k dielectric / BT-resin core, distinct from underfill / DAF / TIM adhesives. No structural thesis change — clarifies existing content; conviction unchanged at MEDIUM.

### 2026-05-22 (manual)
- Status change: portfolio-wide realignment — not in current Live Portfolio holdings; status active→monitoring.

### 2026-05-24
- Comparison [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Advantest wins on consolidated ROIC (~25-28% vs ~10-12%) and headline growth (+26% vs +3% group / +31% Electronic Materials), but Ajinomoto wins on every valuation multiple (EV/Revenue 3.2× vs 5.8×, fwd P/E 38× vs 40-57×, FCF yield 3.5-4% vs 2.1%) and offers a rare conglomerate-discount asymmetry where the ABF segment alone (>50% margin, +31% growth) rivals Advantest's standalone ROIC at a fraction of the implied multiple. The two are NOT diversifying — ~75% AI-capex correlation in shared underlying demand drivers (HBM unit volume + AI accelerator wafer starts) means owning both creates hidden AI-cycle concentration. Conviction unchanged at MEDIUM — comparison validates the conglomerate-discount thesis and underscores that the preference flip depends on whether the investor pays for AI-purity (favor Advantest) or embedded segment-discount (favor Ajinomoto), not on which company is fundamentally superior.

### 2026-05-29
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]: corrected Insight #1 food framing — transcripts (through Q3 FYE-Mar-26) show food improving (seasonings driving growth, frozen recovering, FY food forecast revised up), not "dragged by margin pressure." ABF confirmed strong: full-year guided +28% (actual +31%), growth plan revised up, Gunma online Oct 2025. Conviction unchanged (medium).

### 2026-07-10
- Mental models pass: batch-9 evidence sweep populated ## Mental Models — framework strengthened on every leg (margin >50% into a 30% price hike, ABF back in shortage, TSMC glass-core 2030+ with ABF layers retained, Hanwha still ~0%); Palliser campaign killed the no-forcing-function bear leg — conviction unchanged (medium); evidence supports the thesis's own → HIGH path, verifiable Q1 (~Aug); stock at ATH decoupled from the semis purge — much of the bull range consumed.

### 2026-07-12
- Numbers refresh: 6 metrics updated, 1 material. Dividend yield compressed 1.5%→0.8% (yield diluted by ~9% share-price appreciation). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260712-173752)]]

### 2026-07-12 (/numbers)
- Numbers refresh: 0 metrics changed (6 mapped rows re-rendered identical to current cell text post-rounding — FMP data essentially unchanged in the ~1hr since prior refresh), 0 material. Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20260712-184039)]]

### 2026-08-12
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]: EM/ABF demand drives guidance raise — conviction unchanged (medium); supports Electronic Materials compounding path toward →HIGH sales trigger (still below ¥150B bar).
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]: CoWoS near-balance + high yield eases packaging governor — ABF intensity still rides AI reticle growth; conviction unchanged.

### 2026-08-13
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]: larger packages + cooling/photonics do not retire ABF intensity near-term — conviction unchanged (medium).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit; Gate 2 partial (ABF already in ~48×) and [MC-6] AFT absorption is the entropy tax. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-27
- Status change: monitoring → active — watchlist coverage-tier review; conviction unchanged (medium). Added to [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] Active Theses.

### 2026-09-17
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]: ABF Very Tight (48–56W vs 12W; T-glass + high-layer yields) — direct scarcity corroboration for Ajinomoto Build-up Film — conviction unchanged.

### 2026-10-17
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: Thintronics targets ABF with a competing dielectric film, no substrate-vendor qualification disclosed — consistent with Insight #3's 'Low' threat row; low signal — conviction unchanged (medium).

### 2026-10-26
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]: More FC-BGA lines at SEMCO/LG Innotek = more ABF film demand → supports the volume leg; triggers (segment margins, Hanwha, glass) untouched — conviction unchanged (medium).

### 2026-11-07
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]: ABF film denied hike / plan covers demand through 2030 — today's choke is build-up lines + Nittobo T-glass; film may become next bottleneck ~2030 if area/layers keep rising — conviction unchanged (medium).

### 2026-12-03
- Metrics synced: 3 clusters updated across 7 locations in 3 sections (all via refreshed Key Metrics table). Largest: Stock Price reconciled across 4 locations. Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-09
- Underwriting review: group guide raised; glass-core capex does not demonstrate film replacement — conviction unchanged.

### 2026-12-29
- Regional re-underwrite: September sales pace clears the annual hurdle if sustained; ex-tax P/E 31.6× — conviction unchanged, film mix and pricing remain inseparable.

### 2026-12-31
- Numbers refresh: 6 metrics updated (6 FMP), 0 material. Largest Δ: Revenue Growth +12.5% YoY→+3.5% YoY (-9.03pp). Snapshot: [[_Archive/Snapshots/2802 - Ajinomoto (pre-numbers 20261231-013433)]]
