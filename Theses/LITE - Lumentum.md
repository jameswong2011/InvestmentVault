---
publish: true
date: 2026-04-03
tags: [thesis, lite, semiconductors, photonics, EML, CPO]
status: active
conviction: high
ticker: LITE
sector: Optical Networking & Photonics
source: Multi-source synthesis (Claude, ChatGPT, Gemini, Grok, web research)
key_metrics_last_refreshed: 2026-12-31
quartr_id: 6193
---

# LITE - Lumentum Holdings

## Summary

Lumentum is now two investments at once: an InP supplier on a standalone basis and a contingent claim on 4.5 Marvell shares under the signed all-stock merger. At the 8 December closes, 4.5 × $146.79 = $660.56 against LITE at $557.22, an 18.5% gross spread on the target price before time, borrow, taxes or a break. The consideration is not fixed in dollars, and the registration statement targets closing by end-calendar 2027 subject to approvals. On 22 December the same consideration was worth $727 per Lumentum share [web: theinference.org], and on 23 December Lumentum traded about 13% below the offer [web: theinference.org]; measured as a discount to the offer, the 8 December gap was about 15.6% [est.], so the spread narrowed modestly. The FTC has since issued a second request, freezing the US antitrust clock until both companies substantially comply [web: theinference.org]. [Primary disclosure](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133358/tm2630233-1_s4.htm)

### Earlier underwriting and dated assumptions


Lumentum occupies arguably the single most strategically important chokepoint in the AI infrastructure buildout: a near-monopoly in 200G-per-lane electro-absorption modulated lasers (EMLs) required for every 1.6T transceiver and co-packaged optics module deployed in hyperscale data centers. With an estimated 50-60% share of high-speed EMLs and sole volume production at 200G per lane, Lumentum is sold out through the end of 2027, with demand exceeding supply by 25-30% even as the company executes an 8x capacity expansion from FY2023 levels. The revenue trajectory, $1.65B (FY2025) to $3.01B (FY2026, +83% vs the prior $2.94B guide), with FQ1'27 at $1.225–1.275B / 39.5–40.5% non-GAAP OM (the old late-2027 40% OM target is now the next-quarter guide) and a $2B quarterly run-rate still targeted by late 2027, reflects the extreme operating leverage inherent in a physics-gated monopoly supplier. NVIDIA's $2B strategic investment in March 2026, S&P 500 inclusion, and a $400M+ optical circuit switch backlog validate the structural demand thesis. The core non-consensus insight is that Lumentum functions as an "arms dealer" in the photonics supercycle: even when it loses a module contract, the winner often sources EML chips from Lumentum, creating component-level pricing power that persists through every architectural transition (pluggable, linear drive, and co-packaged optics). At ~$580 (~$52.6B, ~23.5x forward P/E on Street FY27 EPS of ~$24.66), the multiple no longer prices OFC-model delivery after the first $1B quarter as a given, and with the stock ~47% below the $1,086 ATH the debate has moved from whether the premium is justified to whether FY27 earnings are delivered, execution risk at this scaling velocity still material.

## Key Non-consensus Insights

- **The butt-joint regrowth step is the most underappreciated barrier to entry in the semiconductor industry, and no capital expenditure can shortcut it.** Growing two atomically different crystal structures on a single InP die requires sub-100nm alignment: empirical knowledge accumulated over thousands of wafer runs across four decades. At 200G, quantum well thickness control must hit +/-0.1nm and anti-reflection coatings tighten to <2x10^-5 residual reflectivity (vs ~10^-4 for 100G). Coherent, with the world's first 6-inch InP fab claiming yields exceeding legacy 3-inch lines, still purchases EMLs from Lumentum. Wafer diameter confers a cost advantage; epitaxial process mastery confers a performance advantage.

- **Lumentum's "arms dealer" position creates a structural asymmetry where it extracts rent from the entire optical ecosystem regardless of who wins downstream.** Innolight ($5.3B revenue, ~40% global 800G share), Eoptolink, and other Chinese firms hold 7 of the top 10 transceiver positions and 70%+ market share, yet none manufacture their own high-speed InP lasers; BOC International estimates ~3% localization rate at 25G and above. At 200G per lane, only Lumentum has volume production. Lumentum collects a toll on every module shipped, whether by Cloud Light or any competitor.
  - **Neutrality at risk (added 2026-11-02):** under Marvell ownership the toll depends on InnoLight, Eoptolink and other module makers buying lasers from a company that also sells them DSPs and competes with them in modules. Cignal AI declines to forecast customer flight to Coherent and expects Marvell to offer reassurance arrangements, but its own coherent precedent (a module maker exiting rather than buying from a vertically integrated rival) is the erosion path. CloudLight already runs a mild version of this conflict without visible damage ([[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]). Irrational Analysis (3 Nov; long LITE, short MRVL) expects module makers to move their **DSP** business to Broadcom, Credo, Semtech and MACOM because Cloudlight is not spun out, but does not claim they will move **laser** purchases. Laser flight is the test that matters for the toll, and the 200G EML shortage protects it near term in the same way the shortage protects Marvell's DSP [1×: IA] ([[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]).
  - **Signed (added 2026-11-03):** the neutrality risk is now a dated event, not a scenario. If the transaction closes (company target: by end-CY2027) Lumentum becomes a division of its module customers' DSP vendor and a module competitor, and the interim (outside date as late as 1 Aug 2028) gives InnoLight, Eoptolink and others ~18 months to qualify Coherent or other InP sources. The toll survives only if module makers judge that switching EML suppliers costs more than buying from a rival ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]).

- **The silicon photonics foundry buildout is paradoxically bullish for Lumentum's InP laser business, a second-order effect the market has not priced.** Silicon PICs cannot generate their own light: every SiPh transceiver and CPO module requires external InP laser sources. GlobalFoundries acquiring AMF, Tower Semiconductor tripling SiPh capacity by mid-2026, TSMC developing COUPE with NVIDIA and Broadcom, STMicroelectronics re-entering SiPh: all increase demand for InP lasers only Lumentum and a handful of others can supply. Broadcom's bundling of Tomahawk ASICs with integrated optical engines (TH6-Davisson at 102.4 Tbps) forces the market toward CPO, and every CPO module needs InP laser sources.

- **NVIDIA's $2B investment is a capacity lock-out strategy that mirrors NVIDIA's previous monopolization of HBM and advanced packaging supply, rather than a standard supplier relationship.** Multi-year purchase commitments with guaranteed future capacity access rights effectively pre-allocate Lumentum's most advanced fabrication lines, limiting competing hyperscalers' access. The mandate to build a new US fab (Greensboro, NC) de-risks NVIDIA's supply chain from geopolitical disruption (~75% of optical module capacity is in China, indium feedstock ~70% from Chinese zinc smelters) while tying Lumentum's expansion to NVIDIA's Spectrum-X and Quantum-X CPO platform requirements.
  - **Challenged (added 2026-11-02):** Cignal AI treats the ~$2B stake as plain equity with no bearing on a sale, and names Nvidia a potential acquirer of Lumentum. If so, the stake reads as pre-positioning rather than capacity lock-out. The episode gives no evidence on the capacity-reservation terms this insight relies on ([[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]).
  - **Further challenged (added 2026-11-03):** Nvidia let the laser supplier it backed with ~$2B be sold to Marvell at a ~23.9% premium, which fits Cignal's plain-equity read better than strategic control. Open item: identify the holder of Lumentum's Series A Convertible Preferred (holders may elect a mirror Marvell Series B Preferred); if it is Nvidia's instrument, Nvidia keeps a structured position in the combined company [inference, not sourced] ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]).

- **Optical circuit switches represent a more durable revenue stream than transceivers because they are inherently protocol and data-rate agnostic, a property the market has not valued.** MEMS mirrors physically redirect photons without optical-electrical conversion; the array remains functional when edge modules upgrade from 800G to 1.6T to 3.2T. ~100W per OCS vs ~3,000W for traditional electrical switches (95% reduction). Google's Ironwood TPU deploys the Apollo OCS. OCS market revised from $500M to ~$1.5B for 2026, projected $2.5B by 2029. Lumentum's MEMS switches operate in milliseconds vs seconds for Coherent's liquid crystal approach, critical for bursty AI training traffic.
  - **Switching speed may not be the binding constraint (added 2026-11-05):** a practitioner objection from Irrational Analysis is that every OCS reconfiguration forces a full link retrain and bring-up, so the mirror's own switching speed is largely irrelevant. That weakens the MEMS-vs-liquid-crystal comparison unless DSP firmware co-designed with the OCS control plane shortens retraining, the one non-obvious synergy IA credits the Marvell deal with (and doubts Marvell will deliver) [1×: IA] ([[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]).

- **Valuation-bucket update, not tech downgrade (Sep 2026):** Damnang Round Two moves LITE from Aug 13 accumulate-on-dips into Worth-paying-up (confirmed/expensive). ELS/OCS/high-power CW scarcity and named NVDA partner status intact; map-breaker if CPO laser seat weakens quickly. Execution markers: ELS 2H27, OCS $100M+ quarter ([[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]).


## Outstanding Questions

No formal Conviction Triggers section is present. For review, compare the marked exchange spread with independently estimated break value, time to close and the cost of borrowing MRVL; distinguish a spread widened by regulatory risk from one widened by deterioration in standalone orders.

- ~~**Can Lumentum execute a revenue quadrupling without a manufacturing stumble?**~~ → Resolved 2026-08-12 (partial): FQ4'26 printed the first $1B quarter ($1,006.3M, +24.5% QoQ / +109% YoY) and FQ1'27 guides $1.225–1.275B at 39.5–40.5% non-GAAP OM; OFC target model arrived early ([[Research/2026-08-12 - LITE PhotonCap FQ4 2026 First 1B Quarter - deep-dive]]). The path to $2B/qtr remains open (five InP fabs + Greensboro mid-2028); the stumble-risk question is now about sustaining the ramp, not whether the first $1B print was achievable.

- **If Coherent's 6-inch InP yields exceed legacy 3-inch, why does Coherent still buy EMLs from Lumentum?** Coherent's wafer starts quadrupled and production spans three fabs, yet non-GAAP gross margin improved only 77bps YoY and it continues purchasing the same component from its primary competitor. Is the gap yield at parametric tails (top 5-10% of EMLs by extinction ratio), reliability qualification for hyperscaler deployment, or a temporary capacity shortfall that closes within 12-18 months?
  - *2026-08-15 /sync: two same-week COHR recaps now disagree on the mechanism; do not silently merge.* PhotonCap ([[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]]) quotes the CFO: 6-inch already yields higher than 3-inch on EML, CW, and photodiodes ("four times, but at half the cost") [1×: PhotonCap / COHR call]; so the live question is no longer "will 6-inch work" but why a ~10-point GM gap (LITE 50.4% vs COHR 40.2%) persists and what share of COHR InP is already on 6-inch (still undisclosed, second consecutive call). Irrational Analysis ([[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]]) inverts the same print: "the only way the numbers make sense is if yield is bad," wafer-diameter ≠ parametric yield (RIN / PCE / λ-grid / TEC reverse-mode), and 6-inch *wafers* (AXTI still R&D; Sumitomo hypothesis) may be the residual [1×: IA]. Arbiter: COHR publishes the same 50°C four-plots near LITE's RIN < −155 dBc/Hz band, *or* a hyperscaler qualifies COHR 200G EML at volume, *or* FQ1 misses $2.2B / a 6-inch yield problem surfaces.

- **Is the 5+ year Chinese 200G EML lag realistic, or does rapid 100G progress suggest faster catch-up?** Yuanjie has validated 100G PAM4 EMLs; Everbright has 200G samples in validation. China has demonstrated an ability to collapse technology timelines when national strategic priority aligns with commercial incentive (solar, batteries, lower-speed transceivers). If China achieves 200G commercial validation by 2027-2028 rather than 2029-2030, the pricing power underpinning Lumentum's margin expansion erodes earlier than modeled. A sharper version (2026-11-05): Irrational Analysis floats as a possible motive for selling that Chinese suppliers crack a 300+ mW UHP laser (−150 dBc/Hz RIN, <1 MHz linewidth) within 12–18 months, says YJ Semi already has one at small scale with Nvidia taking its supply, and puts Lumentum's highest-margin products at 80–90% GM [1×: IA]. It is a scenario, not a datapoint, but it dates the catch-up risk on the highest-margin tier rather than on 200G EML ([[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]).

- **How does Lumentum's role change under CPO, and does volume offset margin compression?** CPO shifts silicon photonic engine integration to TSMC/Broadcom/NVIDIA; Lumentum primarily supplies external laser sources (CW/SHP), a critical but narrower slice. CW lasers are lower-ASP than EMLs. Does the projected $22B CPO laser TAM by 2030 compensate for the loss of module-level margins (70.5% gross on select Cloud Light products)?

- **What percentage of revenue is concentrated in the top three customers, and what happens if NVIDIA shifts toward Coherent?** NVIDIA invested $2B in both Lumentum and Coherent, an explicit dual-supplier hedge. Customer concentration is undisclosed but NVIDIA + Innolight + hyperscaler OCS customers likely represent 50-60%+ of revenue. If Coherent achieves 200G EML qualification and cost parity, NVIDIA has every incentive to rebalance toward its more vertically integrated supplier.

- **When AI infrastructure growth normalizes from 60-85% to 15-20% annually, what multiple compression occurs?** At ~23.5x forward P/E (Street FY27 EPS ~$24.66), the stock has fallen well below the old 48-60x band and the July ~43x dip, and now sits inside the 20-30x range at which semis growing at 15-20% have historically traded, so most of the 40-50% de-rating implied by the NVDA post-crypto precedent of 2018-2019 has already occurred even though earnings continue to grow. The key variable: whether CPO ramps fill the gap as pluggable growth saturates.

- **What is the probability and impact of a high-profile CPO deployment failure?** Heterogeneous integration yields sit below 70% (vs 80-85% needed for commercial viability). A CPO failure affects 64+ ports (vs one port for pluggable) because the optical engine is bonded to the switch ASIC. A high-profile hyperscaler failure could chill CPO adoption for years, delaying the laser source TAM expansion. Lumentum's dual investment in pluggable (Cloud Light) and CPO (ELSFP) partially hedges this risk.

- **Is Cloud Light's $1.3B FY2027 revenue projection realistic given Innolight's 20-25% price advantage?** Cloud Light's 70.5% gross margin depends on technical differentiation at the bleeding edge (200G EML-based 1.6T modules). As the 1.6T generation matures, it will face the same pricing pressure that compressed 800G ASPs from ~$1,200 to $600-800. Can Cloud Light sustain premium pricing through next-gen products (3.2T), or does it become a lower-margin business diluting overall profitability?

## Business Model & Product Description

Lumentum's business model is best understood through an analogy: if the AI data center is a city, Lumentum manufactures the streetlights, the traffic signals, and the fiber that carries electricity between buildings, the physical infrastructure that enables everything to function but that most residents never think about. More precisely, Lumentum is to optical networking what ASML is to lithography: a company whose products are so technically difficult to manufacture that customer dependency is structural rather than contractual. The difference is that ASML's moat rests on extreme ultraviolet engineering, while Lumentum's rests on indium phosphide crystal growth, a materials science discipline where empirical process knowledge accumulated over four decades is the primary competitive advantage.

The company operates across two reported segments, though the internal product taxonomy reveals a more nuanced revenue architecture:

**Components Segment (~67% of revenue, $443.7M in Q2 FY2026, +68.3% YoY):** This is the crown jewel. It comprises Lumentum's laser chip and optical component businesses: the products that sit deepest in the photonics supply chain and generate the highest margins.

- **200G EML Lasers**: The franchise product. Electro-absorption modulated lasers combine a distributed feedback (DFB) laser source and an electro-absorption modulator on a single indium phosphide die using a butt-joint regrowth process. At 200G per lane, these lasers are the critical enabling component for 1.6T transceivers (8 lanes x 200G) and CPO optical engines. Lumentum holds sole volume production at 200G, with ASPs approximately 2x those of 100G EMLs at only ~15% higher manufacturing cost, creating exceptional unit economics. In Q2 FY2026, 200G-lane-speed devices comprised 10% of datacom laser chip revenue despite only 5% of unit volume, indicating the ASP premium is substantial. At OFC 2026, Lumentum demonstrated a 400G differential EML, a stepping stone to 3.2T modules, extending its technology lead by at least one generation beyond the current commercial frontier. Failure rates in EML manufacturing scale roughly with the fourth power of bandwidth, meaning the 200G transition is roughly 16x harder in yield terms than 100G rather than "twice as hard": a physics-gated advantage that widens with each speed generation.

- **CW and Ultra-High-Power (UHP/SHP) Lasers**: Continuous-wave laser sources required for every silicon photonic integrated circuit and CPO module. Since SiPh cannot generate its own light, these external laser sources are the photonic equivalent of a power supply. Lumentum's 800mW SHP lasers are designed specifically for CPO architectures and are named components in NVIDIA's Spectrum-X and Quantum-X platforms. As CPO scales, CW/SHP laser volume grows proportionally with every silicon photonic transceiver shipped; this is the product line that makes the SiPh foundry buildout bullish rather than threatening.

- **Narrow-Linewidth Tunable Lasers (nano-ITLAs)**: Covering >12.4 THz for coherent optical applications. These serve the telecom and long-haul networking market, providing revenue diversification beyond datacom. While not the growth driver, this product line provides a stable base and leverages the same InP fabrication infrastructure.

- **1060nm VCSELs**: A new scale-up platform for co-packaged UCIe/PCIe optical links operating above 150 degrees C. This positions Lumentum for the emerging chip-to-chip optical interconnect market where the photonic link is measured in centimeters rather than meters, a market that could become enormous if disaggregated computing architectures proliferate.

**Systems Segment (~33% of revenue, $222M in Q2 FY2026, +60% YoY):** This segment combines transceiver modules (Cloud Light) and optical circuit switches into higher-level system products.

- **Cloud Light Transceivers**: Acquired for $750M in 2023, Cloud Light manufactures pluggable transceiver modules (800G, 1.6T) that compete directly with Innolight, Coherent, and Eoptolink. The strategic rationale is vertical integration: Lumentum can now offer both the laser component and the finished module, capturing more of the value chain. Cloud Light revenues increased $50M quarter-over-quarter, with analysts projecting the unit could exceed $1.3B in revenue by FY2027. The extraordinary 70.5% gross margin on select Cloud Light products, far above the optical module industry norm of 30-40%, reflects the pricing power that comes from using Lumentum's own differentiated EML lasers as the core component. Cloud Light began shipping 1.6T transceivers in summer 2026, vertically integrating Lumentum's own 200G EMLs for the first time at this speed tier.

- **Optical Circuit Switches (OCS)**: MEMS-based all-optical switches (R300 at 300x300 ports, R64 at 64 ports) that use microscopic mirrors to redirect light between fiber optic cables without any optical-electrical-optical conversion. OCS backlog exceeds $400M across three major customers, with Lumentum targeting ~$100M/quarter in OCS revenue by end of 2026. The technology leverages over 1 trillion field mirror operating hours and hundreds of patents. OCS addresses a market that analysts revised upward from $500M to nearly $1.5B for 2026, with projections reaching $2.5B by 2029 as deployments expand beyond Google into a broader set of hyperscale operators. A signed multi-year, multi-billion-dollar OCS agreement with a large customer provides extended visibility.

- **PicoBlade Industrial Lasers**: A legacy industrial laser platform providing modest but stable revenue. Not a strategic growth driver but contributes to the installed base and manufacturing scale.

**Revenue Architecture: A Novel Segmentation:** The most useful way to think about Lumentum's revenue is three tiers of strategic value rather than reported segment:

1. **Monopoly/oligopoly products** (~40-50% of revenue, highest margin): 200G EMLs, OCS. Sole or dominant supplier. Pricing power is structural. Growth driven by AI infrastructure scaling.
2. **Essential infrastructure products** (~25-35% of revenue, high margin): CW/SHP lasers, nano-ITLAs, VCSELs. Required components for SiPh and CPO architectures. Growth driven by SiPh foundry buildout.
3. **Competitive market products** (~20-25% of revenue, moderate margin): Cloud Light transceivers. Direct competition with Innolight, Eoptolink, Coherent. Growth driven by 1.6T ramp but margin at risk from Chinese pricing pressure.

**Manufacturing Footprint:** Lumentum operates five InP fabrication facilities, San Jose (HQ), Caswell (UK), and three Japan sites (including Sagamihara and Takao), all currently on 3-4 inch wafers. The April 2026 acquisition of Qorvo's 240,000 sq ft Greensboro, NC facility for $18M (brownfield, with experienced workforce transfer) will become Lumentum's first 6-inch InP site, with production targeted for mid-2028 and "hundreds of millions of dollars" in planned investment. The Greensboro facility is designed to support $5B in annual revenue capacity. NVIDIA is named as a customer of this facility. Lumentum closed two photonic factories in China and is shifting production to Thailand and US sites, aligning with NVIDIA's explicit mandate for domestic, geopolitically resilient supply chains.

> [!question] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *What are the equipment suppliers that go into constructing a InP site like Greensboro. Are any of them listed. What is the equivalent exposure to CPO from an equipment vendor perspective.*
>
> **Response:** The InP fab chokepoint is MOCVD epitaxy — Aixtron (XETRA: AIXA) and Veeco (NASDAQ: VECO) are the listed duopoly and the cleanest pure-play exposure to Greensboro construction not covered by [[Sectors/Semiconductor Capital Equipment]]. CPO assembly compresses to four already-covered SEMICAP names (BESI, AEHR, FORM, KLAC); equipment trades at semis-cycle multiples versus LITE at ~48-60x forward P/E despite shared secular tailwinds. Full equipment-stack table with ten tool categories and listed suppliers in §Industry Context → Equipment Supply Chain Behind InP Fab Construction and CPO Assembly.

## Industry Context

**The EML Laser Oligopoly: Five Players, Decades of Separation.** The competitive landscape for high-end EML lasers is a tight oligopoly with structural barriers that make new entry effectively impossible within a commercially relevant timeframe. Five companies control global EML production: **Lumentum** (50-60% share, sole volume at 200G, strongest yield reputation), **Broadcom** (from the former Bell Labs InP fab in Breinigsville PA, believed primary 200G EML supplier for NVIDIA's 1.6T transceivers, capacity projected at 50M units for 2026), **Coherent** (strongest challenger, 6-inch InP platform, qualifying 200G EMLs while developing DFB-MZ as an alternative modulation architecture), **Mitsubishi Electric** (30+ years of EML development, proprietary hybrid waveguide structure, began 200G mass production April 2024, demonstrated 310 Gbps at OFC 2024), and **Sumitomo Electric** (demonstrated 200G EML at OFC 2023, trails in volume ramp). A credible new entrant would need to master InP crystal growth, develop butt-joint regrowth capability, build a cleanroom, qualify with hyperscalers, and achieve competitive yields, a process that would take a minimum of 7-10 years and billions of dollars in investment, with no guarantee of success. The competitive graveyard in III-V semiconductors (analogous to E Ink's Qualcomm $975M failure) confirms that capital alone cannot shortcut empirical process learning.

**Chinese Transceiver Dominance Masks a Critical Upstream Dependency.** Chinese manufacturers now control more than half the global high-speed transceiver market. Innolight ($5.3B revenue, +60% YoY, ~40% 800G share) and Eoptolink (#3 globally, 33% net margins, 179% growth) lead seven Chinese firms in the top 10 global positions, collectively holding 70%+ of total transceiver market share. This dominance is real and accelerating at the module level: Innolight was the first vendor to complete 1.6T transceiver testing with NVIDIA, and Chinese firms are projected to capture 50-60% of 1.6T module shipments. Yet this dominance masks a critical dependency: Chinese companies do not manufacture their own high-speed InP lasers (BOC International estimates only ~3% localization rate at 25G and above) and are entirely dependent on Western PAM4 DSP chips (Marvell holds 80%+ share at 800G, no Chinese alternative operates at competitive performance). This bifurcation (Chinese dominance at the module level, Western control at the component level) creates the structural asymmetry that defines Lumentum's pricing power. Module-level ASPs have collapsed from ~$1,200 (2023) to $600-800 (2025) for 800G, but component-level pricing is moving in the opposite direction, with double-digit price increases expected on 200G EMLs in 2026 due to sole-source status. By late December 2026 the component shortages had reached module prices: some makers raised 800G prices by 10% and some 1.6T modules by 25–30%, mainly for urgent spot orders, with DSPs short throughout 2026 [1×: China Securities Net via trendforce.com]. This reinforces Western control of the component layer, while also limiting how many modules Chinese customers can ship; DSP scarcity can cap Lumentum's downstream volumes until supply eases.

**The CPO Transition Redistributes Value, but Laser Sources Remain the Chokepoint.** The optical interconnect market is projected to grow from $18B (2025) to $90B (2030), driven by the mandatory transition from copper to optical signaling as AI clusters push beyond 100 Tbps per node. This transition is manifesting in three overlapping waves: (1) the immediate 1.6T pluggable module supercycle, with shipments projected to explode from 2.5M units to 20M units in 2026; (2) the linear pluggable optics (LPO) intermediate step that removes the DSP from the optical module; and (3) the structural shift to co-packaged optics, where the optical engine moves onto the compute package itself. CPO is dominated by vertically integrated semiconductor companies: Broadcom (already shipped 50,000+ Bailly CPO switches, now shipping TH6-Davisson at 102.4 Tbps), NVIDIA (Spectrum-X and Quantum-X CPO switches shipping 2026), and Marvell (acquired Celestial AI for $3.25B for Photonic Fabric technology, expects $1B annualized CPO revenue by Q4 FY2029). TSMC's COUPE platform entered risk production with AMD in February 2026, targeting 6.4T per package in H2 2026, an acceleration that validates the CPO timeline faster than consensus expected. For Lumentum, CPO represents a narrowing but deepening of its role: it transitions from transceiver maker to essential laser foundry, supplying the CW and SHP laser sources that every SiPh CPO module requires. The CPO laser TAM is estimated at $22B by 2030. The critical question is whether this volume compensates for the loss of module-level margins.

**Silicon Photonics Market Share is Surging, and Every SiPh Chip Needs an InP Laser.** SiPh-based transceivers are projected to reach 44% of total transceiver market share by 2028 (up from 24% in 2022), with SiPh penetration in the high-end 1.6T segment reaching 50-70% in 2026. The SiPh foundry landscape is consolidating rapidly: GlobalFoundries acquired AMF to become the world's largest pure-play SiPh foundry (targeting $1B+ photonics revenue by 2030), Tower Semiconductor is tripling capacity by mid-2026 with a $300M investment, and TSMC is positioning COUPE as the advanced packaging standard for CPO. This capacity buildout is unambiguously bullish for InP laser demand. LightCounting projects sales of lasers and photonic integrated circuits for optical transceivers will grow from $2.4B (2023) to $5.9B (2029). The EML market specifically is projected to grow from $1.3B (CY2023) to $3.0B (CY2027) even as SiPh grows from $0.8B to $4.6B; the two technologies are complementary, not substitutional. For 400G-per-lane and 3.2T transceivers, competition among Coherent's differential EML, SiPh Mach-Zehnder modulators, and thin-film lithium niobate (TFLN) modulators will intensify, but the external laser source requirement remains constant regardless of which modulation architecture wins.

**Geopolitical Dynamics Create Mutual Vulnerability.** US trade policy is theoretically severe (145%+ combined tariff rates on Chinese-origin transceivers under Section 301), but the practical impact has been minimal as Chinese manufacturers systematically shifted final assembly to Thailand, Vietnam, and Malaysia. The more meaningful geopolitical dynamic is reciprocal supply chain risk: ~75% of optical module fabrication capacity is in China (per McKinsey), indium feedstock is ~70% sourced from Chinese zinc smelters, and China enacted InP export controls in February 2025. Congressional leadership (Moolenaar, Krishnamoorthi) has urged the Commerce Secretary to restrict China's silicon photonics industry as the "next front" in semiconductor competition, an escalation that could benefit Lumentum's US manufacturing positioning but disrupt raw material supply. The explicit mandate from NVIDIA for domestic US laser fabrication (Greensboro facility) reflects the growing strategic premium placed on geopolitically resilient supply chains. Lumentum's closure of two Chinese photonic factories and the shift to Thailand/US production aligns with this trend.

**The OCS Market Is a Structural Expansion Rather Than a Cyclical One.** Optical circuit switching eliminates the optical-electrical-optical conversion that occurs in traditional electrical switches, reducing power consumption by 95% (100W for OCS vs 3,000W for electrical switches) and removing latency from the signal path. Google's Ironwood TPU architecture pioneered all-optical networking with the Apollo OCS, and the approach is now expanding to other hyperscalers. The OCS market was revised upward from $500M to nearly $1.5B for 2026, with Cignal AI projecting $2.5B by 2029. Lumentum's MEMS technology (millisecond switching) holds a fundamental physics advantage over Coherent's liquid crystal approach (second-scale switching) for AI workloads, where dynamic reconfiguration of the network topology directly impacts GPU utilization during distributed training. The data-rate agnosticism of OCS (the mirror array works at any speed, requiring only edge module upgrades) creates a "deploy once, upgrade edges" economics that reduces total cluster capex over multiple technology generations.

**Emerging Competitive Threats and Technology Risks to Monitor.** Beyond the established oligopoly, several emerging dynamics deserve attention. Ciena acquired Nubis Communications for $270M (September 2025), positioning for intra-data-center CPO with modules delivering up to 6.4 Tbps, a new entrant angle from the telecom side. OpenLight (spun out of Synopsys, backed by HPE/Juniper) offers an InP-on-silicon laser integration platform through Tower Semiconductor that could reduce dependence on external laser packaging. Lightwave Logic is developing electro-optic polymer modulators capable of 100GHz+ that could change the modulator landscape if successfully integrated into standard fab processes. Marvell's $3.25B acquisition of Celestial AI brings Photonic Fabric technology (Optical Multi-Chip Interconnect Bridge delivering 16 Tbps, claiming 25x greater bandwidth than conventional CPO) into the mainstream. Finally, the optical test and characterization bottleneck (testing photonic chips requires full wavelength sweeps and repeated alignment, dramatically slower than electrical probing) represents a systemic constraint on the entire industry's ability to ramp volume, benefiting companies like Aehr Test Systems (FOX-XP platform for wafer-level burn-in of SiPh dies).

**The Equipment Supply Chain Behind InP Fab Construction and CPO Assembly.** A 6-inch InP fab like Greensboro requires a tool stack mostly shared with general compound-semi production but anchored on one InP-specific chokepoint: MOCVD epitaxy. Two public companies dominate MOCVD globally, **Aixtron (XETRA: AIXA, ~40-45% share)** and **Veeco Instruments (NASDAQ: VECO, ~25-30% share)**, making them the closest equivalent to "ASML for InP." Lumentum's butt-joint regrowth process runs on MOCVD reactors; every additional fab line adds 6-15 reactor purchases at $3-8M per tool. Aixtron's G10-AsP platform (dedicated to InP/GaAs/GaP) is the industry standard for production-grade InP epitaxy. The rest of the InP tool stack is less differentiated, supplied by the same companies serving advanced logic: DUV lithography (ASML for i-line/KrF, far below leading-edge requirements), etch (Lam Research; KLA's Plasma-Therm; Oxford Instruments LSE: OXIG), deposition (Applied Materials, Veeco for ion beam, ULVAC TYO: 6728), wafer dicing (Disco TYO: 6146, ~80% share across all semis), and wet processing (SUSS MicroTec XETRA: SMHN; EV Group private). InP substrate feedstock comes from AXT Inc (NASDAQ: AXTI), Sumitomo Electric (TYO: 5802), and JX Nippon (subsidiary of ENEOS), and [[Theses/IQE - IQE]] is the largest III-V epi-wafer foundry, already an active thesis. **The cleanest pure-play public exposure to Greensboro construction specifically is Aixtron and Veeco**, neither captured in [[Sectors/Semiconductor Capital Equipment]], which focuses on leading-edge silicon WFE.

For CPO assembly, the equipment chain compresses to four chokepoints, all already covered as picks-and-shovels names in SEMICAP: **BESI (AMS: BESI)** for hybrid bonding (~80% share, the gating tool for laser-to-photonic-IC integration); **Aehr Test Systems (NASDAQ: AEHR)** for FOX-XP wafer-level burn-in of SiPh dies, the optical-test bottleneck SEMICAP insight #6 identifies as the true CPO mass-production constraint; **FormFactor (NASDAQ: FORM)** for optical metrology probe cards; and **KLA Corporation (NASDAQ: KLAC)** for advanced packaging inspection (70% growth in CY2025 on microbump-based HBM, with CPO microbump inspection running on the same platforms). Tokyo Electron (TYO: 8035), Applied Materials (NASDAQ: AMAT), and Camtek (NASDAQ: CAMT) round out the secondary chain through coater/developer, hybrid bond R&D collaboration, and PIC inspection respectively. Onto Innovation (NYSE: ONTO) has emerging PIC metrology exposure. A long Lumentum position is implicitly long Aixtron/Veeco (MOCVD capacity scales with EML output) and BESI/AEHR/FORM (CPO bonding and test scale with photonic engine volume), with the equipment names trading at semis-cycle multiples versus LITE at ~23.5x forward P/E, a gap that has narrowed sharply from ~50x despite comparable secular tailwinds at the asset level.

| Equipment Category | Tool Function | Public Suppliers | LITE-Specific? |
|--------------------|---------------|------------------|----------------|
| MOCVD epitaxy | InP/GaAs crystal growth: gating step | Aixtron (AIXA), Veeco (VECO) | Yes: InP-specific duopoly |
| InP substrate | 3-6" wafer feedstock | AXT (AXTI), Sumitomo (5802), [[Theses/IQE - IQE]] | Yes: III-V materials |
| DUV lithography | i-line/KrF patterning | ASML, Nikon (7731), Canon (7751) | No: shared with logic |
| Plasma etch | Mesa/waveguide formation | LRCX, KLA's Plasma-Therm, Oxford (OXIG.L) | No |
| PECVD/sputter | Dielectric/metal deposition | AMAT, Veeco, ULVAC (6728) | Partial |
| Wafer dicing | Singulation | Disco (6146) | No: monopoly across semis |
| Hybrid bonding (CPO) | Laser-to-PIC 3D integration | BESI, AMAT, TEL | Yes: CPO-specific |
| Wafer-level optical test | SiPh die burn-in/probe | Aehr Test (AEHR), FormFactor (FORM) | Yes: CPO bottleneck |
| Advanced packaging inspection | CPO/microbump defect detection | KLAC, Onto (ONTO), Camtek (CAMT) | Yes: capacity scaling |
| Coater/developer | Photoresist application | Tokyo Electron (8035) | Partial |

## Key Metrics

**9 December review.** [LITE price history](https://finance.yahoo.com/quote/LITE/history/): USD 557.22 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/LITE/financials/), twelve months to 2026-09-30: operating revenue USD 3.74bn, operating income USD 874m (23.4% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/LITE/cash-flow/) was USD 356m on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$57.2B | At ~$580 per share |
| Stock Price | $631.02 | +423% from 52w low ($111); ~47% below $1,086 ATH |
| Forward P/E | ~25.5x | Street FY27 EPS ~$24.66; now inside the 20-30x semis range despite the physics-gated monopoly |
| PEG Ratio | ~0.40 | ~23.5x / +200% Street FY27 EPS (~$24.66) vs FY26 $8.23: Value cell is a custom row and stale, needs manual re-derivation |
| FY2025 Revenue | $1.65B | FY2026 $3.01B (+83%); Street FY2027E $5.67B |
| Q2 FY2026 Revenue | $665.5M | +65.5% YoY, +24.7% QoQ (then-record; FQ4 $1,006M) |
| Q3 FY2026 Guidance | $780-830M | Printed ~$808M; current guide is FQ1'27 $1.225–1.275B |
| Non-GAAP Gross Margin | 42.5% (Q2) | Q2 print; FQ4 50.4% (first >50%) |
| Non-GAAP Op. Margin | 25.2% (Q2) | Q2 print; FQ4 36.6%; FQ1'27 guided 39.5–40.5% |
| Non-GAAP EPS | $1.67 (Q2) | Q2 print; FQ4 $3.23; FQ1'27 $4.05–$4.35 |
| Revenue Run-Rate Target | $2B/quarter | Late-2027 capacity target; 40% OM is now FQ1'27 guide |
| EML Market Share | 50-60% | Sole volume supplier at 200G per lane |
| EML Output Growth | 8x since FY2023 | Demand still exceeds supply by 25-30% |
| NVIDIA Investment | $2B | Convertible preferred stock + purchase commitments |
| OCS Backlog | >$400M | Targeting $100M/quarter by end-2026 |
| Cloud Light QoQ Growth | +$50M/quarter | Projected >$1.3B by FY2027 |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (CPO / pluggable / OCS feed), Gate 2 fails at ~$926 / ~50× Street FY27 where OFC-model plus CPO/ELS/OCS is already in the multiple. Grade conversion on VLM / Semis / [G-7] existing EML mine, not this lens. [MC-2] Hurlston is a professional serial CEO (Finisar → Synaptics → LITE, 7 Feb 2025), not a founder; 7 Oct 2025 DEF 14A: FY25 AIP 60% adj. organic OI / 40% organic revenue; FY25 PSUs reset Aug 2025 to 67% revenue / 33% rTSR; FY26 PSUs 50% 3-year rTSR / 50% FY26 EPS (3-year cliff): EPS is new, no ROIC. CEO guideline 5× salary (unvested RSUs count). Hurlston 0 shares at 29 Aug 2025; 118,979 after 15 Aug 2026 tax-withhold (~0.13% of 89.7M); no clustered open-market buys (Quiver: 39 insider sales in 6 months). Also sits Flex and Astera Labs boards. [MC-7] manufacturing-heavy product org at 13,757 (27 Jun 2026 10-K vs 10,562; R&D 1,132→1,085). [MC-6] Cloud Light founder Dennis Tong (Mar 2024 Group VP/GM) is off the 2026 leadership page; Dec 2025 $27.5M escrow + $9.8M warranty settlement is a fiefdom-friction print; Glassdoor 3.3 / −4% YoY / 16% CEO approval against a +733% tape. [MC-6]/[G-10] 13.8k JDSU-spin roll-up (Oclaro / NeoPhotonics / Cloud Light / Qorvo Greensboro) has no founder entropy-fighter. Swing: 2026 proxy adding ROIC or product-volume, or Cloud Light originators on P&L.

## Bull Case

If the merger closes at unchanged Marvell prices the contract delivers the stated exchange value. If it does not, a genuine standalone upside case still exists where 200G laser yields, customer qualification and price per good die sustain earnings after new capacity arrives; that outcome should be valued on unconsolidated cash flow.

**Korea optics procurement blank (PhotonCap, Sep 2026):** Every major Korean sovereign AI announcement names GPU + HBM and leaves optical interconnect unspecified; public Korean optics supply chain cannot yet carry certification/capacity/core-parts at AI-factory scale — directing light-source/module/CPO spend toward US names already on NVIDIA capacity locks. Evidence-touch on the $2B NVIDIA lock mechanism (allocation vs residual), not a new PO print. [1×: PhotonCap] *(propagated 2026-09-17)*

- **Physics-gated monopoly**: Sole volume supplier of 200G EML lasers with 50-60% market share. Failure rates scale with 4th power of bandwidth, creating a 12-18 month lead that widens at each speed generation. No capital expenditure shortcuts butt-joint regrowth mastery.
- **"Arms dealer" asymmetry**: Wins regardless of which module maker captures downstream share. Chinese transceiver giants (Innolight, Eoptolink) are structurally dependent on Lumentum's components while competing with its modules.
- **SiPh paradox**: Every silicon photonic transceiver and CPO module shipped increases demand for InP laser sources. The foundry buildout that appears threatening is actually the demand catalyst.
- **NVIDIA strategic alignment**: $2B investment with capacity lock-out rights, named CPO supplier for Spectrum-X/Quantum-X. Mirrors NVIDIA's playbook of monopolizing supply chain chokepoints.
- **OCS structural expansion**: $400M+ backlog, market revised to $1.5B (2026), $2.5B (2029). MEMS switching speed advantage creates a deployment moat that liquid crystal approaches cannot match. Data-rate agnosticism provides generational durability.
  - *2026-12-23 /sync (anonymous P Equity expert call, held 26 Nov 2026, published 11 Dec 2026; unverified channel colour):* the expert's OCS supply stack puts Lumentum at 15,000–20,000 units targeting 40% of Google, against Coherent at least ~5,000 and Decolight 3,000–4,000, with Google's in-house 128-port units at ~10,000/yr rising to ~14,000 before being phased out; last quarter Lumentum shipped ~1,600 OCS and Coherent several hundred, and Google's 2027 OCS demand is put above 50,000 [1×: P Equity expert]. Supportive for this leg in units, not dollars. Offsets: NVIDIA buys only ~2,000 OCS prototypes in 2027, its 200,000-unit 2028 Feynman figure is a master order against ~60,000–70,000 first-year deployment, and Calient/Guangku's 320-port design matches Lumentum's main Google spec though it has not formally entered Google's chain [1×: P Equity expert] ([[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]]).
- **Margin inflection**: Non-GAAP operating margins expanding from ~3% to 30-31% in five quarters, then to **36.6% in FQ4'26** with FQ1'27 guided **39.5–40.5%**; OFC-model margins arriving early ([[Research/2026-08-12 - LITE PhotonCap FQ4 2026 First 1B Quarter - deep-dive]]). Revenue target of $2B/quarter at 40% margins implies $30+ EPS power by 2028; first $1B quarter is now a print, not a guide. Stock still >20% below 52w high on muted reaction: asymmetry if the ramp holds.
- **InP substrate prepay chain**: AXT LTA through YE2031 with $43.5M deposit (+$43.5M in 2028) locks scarce InP wafers against a >30% industry shortage gap ([[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]]); UHP CPO / first ELS module PO / NPO engagements broadening are the 2H27–2028 volume bridges.
- **400G differential EML**: Demonstrated at OFC 2026, extending technology lead toward 3.2T modules, one full generation beyond current commercial frontier.
- **S&P 500 inclusion**: With $7T+ benchmarked to the index, passive flow creates a structural valuation floor through price-insensitive buying.
- **A second, non-hyperscaler pull on CW lasers (added 2026-11-19):** Apple is staffing a product-grade (mass production, BOM, vendor) programme to put silicon photonics and optical I/O at the package level of its own data center SoC, read as scale-up links [1×: PhotonCap job-posting read] ([[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]). Option value only: no supplier, chip or date is named, Apple's FY26 capex fell ~30% to $9.0B, and the first Baltra generation is probably electrical.

## Bear Case

A $20 fall in MRVL mechanically cuts the illustrative consideration by $90 per LITE share, absorbing most of the current dollar spread. Even on a cash-neutral relative-value calculation, a failed deal exposes the standalone mark and the cost of maintaining a hedge. Competing transceiver architectures do not all use the same external laser content.

- **Execution risk at unprecedented scale**: Scaling from ~$2B to $8B+ in two years requires flawless multi-site fab expansion. Any yield regression, contamination, or supply chain failure is catastrophic at this growth rate.
- **Coherent 6-inch InP lead**: Coherent has a 2+ year head start on 6-inch (production mid-2028 for Lumentum vs already ramping for Coherent), 4x devices per wafer, and yields exceeding legacy lines. If cost advantage translates to performance parity at 200G, share loss accelerates. *2026-08-15 contradiction (do not reconcile away):* PhotonCap's operating-yield language (6-inch already > 3-inch on EML/CW/PD; FY27 booked; 2028 POs) supports this bear; IA's "yield is bad / hide the four plots / 80% CPO-laser GM vs 30–40% isolator-FAU" challenges it. Wafer-diameter lead ≠ parametric-yield lead until one of those two sources is falsified.
- **Chinese laser maturation**: Yuanjie/Everbright likely reaching 100G parity by 2027. If 200G timeline compresses to 2028 rather than 2030, the pricing power that underpins margin expansion erodes.
- **CPO margin compression, and a structurally more contestable layer**: Transition from vertically integrated transceiver maker to external-laser-source (ELS) supplier narrows the value capture. CW lasers are lower-ASP than EMLs, and CPO volume must exceed pluggable margins. The sharper risk per [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: the CW DFB lasers Lumentum feeds into CPO ELS modules are "relatively standardized and commoditized", a materially weaker moat than the 200G-EML butt-joint-regrowth monopoly the thesis is anchored on, with Chinese vendors (Yuanjie, Shijia) the named forward commoditization threat and "still somewhat of a moat" surviving only at high power. Lumentum is confirmed sole ELS supplier for Nvidia's first CPO batches (Coherent second in late 2026), so near-term position holds; the structural risk is that CPO migrates value capture from Lumentum's strongest layer (EML) to its most contestable (CW DFB ELS).
- **Valuation leaves no margin for error**: At ~48-60x forward P/E, any execution stumble, growth deceleration, or competitive surprise triggers severe multiple compression. Semiconductors growing at 15-20% historically trade at 20-30x.
- **Customer concentration**: NVIDIA and Innolight represent outsized revenue exposure. NVIDIA's dual-supplier strategy (equal $2B in Coherent) explicitly hedges against Lumentum dependency.
- **Geopolitical reciprocal risk**: ~75% of module fabrication in China, 70% of indium from Chinese smelters. China InP export controls and rare earth restrictions create mutual vulnerability that tariffs on Chinese transceivers do not offset.
- **CPO deployment failure tail risk**: Heterogeneous integration yields below 70%. A single high-profile CPO failure at a hyperscaler could chill adoption for years, delaying the laser source TAM expansion.
- **Takeover at a thin premium caps the standalone case (added 2026-11-01):** Marvell is reported in advanced talks to buy Lumentum all-stock at a "modest premium" (announcement expected ~3–5 Nov; unconfirmed). LITE fell 9.6% to $831.23 on the report — a target falling on a bid implies a thin premium, completion doubt, or acquirer-price drag. If signed, the LITE position converts into MRVL exposure (fabless custom-XPU + DSP, now with fabs) at a fixed ratio, ending the "physics-gated monopoly" equity case at roughly today's price ([[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]). **Signed 2026-11-02 ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]):** 4.500 MRVL per LITE (~$1,132/sh, ~23.9% premium to the 28 Oct unaffected close, ~$115B EV). LITE holders take ~33% of the combined company for ~31% of its pro forma operating income [est.], so the standalone 'physics-gated monopoly' equity case now ends at a fixed ratio unless a rival bid clears the $2.9B Lumentum break fee.
- **Standalone optical upside traded away (added 2026-11-21):** Hurlston concedes the Marvell deal 'took some of your upside off the table'; with the MAC 'very limited', LITE's standalone upside is effectively gone unless the vote or regulators (incl. SAMR) intervene, and the stock trades as a spread on MRVL (both ~−40% since announcement) [1×: Semafor]. The thesis framing (standalone optics compounder) should be re-examined as deal-arbitrage plus combined-entity exposure; that is a user decision ([[Research/2026-11-21 - MRVL LITE - Lumentum CEO on 115 Billion Marvell Deal - news]]).

## Catalysts

Track shareholder and regulatory approvals separately from cleanroom utilisation and signed laser orders; an S-4 filing advances the timetable but does not transfer ownership or prove customer retention.

### Earlier catalyst calendar (past dates retained as forecast history)

- **Q3 FY2026 earnings** (expected May/June 2026): Guided $780-830M revenue, $2.15-2.35 EPS, 30-31% op margins. A beat would validate the hypergrowth trajectory and trigger further analyst upgrades.
- **1.6T transceiver shipments**: Cloud Light begins 1.6T cloud transceiver shipments summer 2026, first time vertically integrating Lumentum's own 200G EMLs at this speed tier.
- **OCS deployment milestones**: $100M/quarter OCS revenue target by end-2026; crossing this threshold proves OCS is a scaled business, not a niche product.
- **CPO volume inflection**: NVIDIA Spectrum-X/Quantum-X CPO switch deployments in H2 2026. TSMC COUPE high-volume 6.4T runs with AMD. Each CPO switch shipped validates laser source demand.
- **Greensboro facility progress**: Construction milestones, equipment installation, first wafer starts: each de-risks the 6-inch InP transition and $5B revenue capacity target.
- **400G EML qualification**: If the 400G differential EML demonstrated at OFC 2026 enters customer qualification, it extends Lumentum's technology lead to 3.2T and resets the competitive clock.
- **Analyst price target upgrades**: JP Morgan at $950 (Street high), Needham at $850. Consensus remains well below if the $2B/quarter revenue target is achievable.
- **Hyperscaler capex announcements**: Every major hyperscaler capex increase (Microsoft, Google, Meta, Amazon) directly increases optical interconnect demand. The optical interconnect market at $18B today is projected at $90B by 2030.
- ~~**Marvell–Lumentum deal announcement (reported for ~3–5 Nov 2026; unconfirmed)** (added 2026-11-01): exchange ratio/premium, regulatory path (strategic InP supply chain), treatment of NVIDIA's $2B convertible preferred, customer reaction (NVIDIA, Innolight) to a laser supplier owned by a DSP/custom-silicon vendor~~ → Resolved 2026-11-02: signed, 4.500x fixed ratio, ~23.9% premium, target close revised to end-CY2027 in the December S-4; Series A preferred holders may elect Marvell Series B Preferred; customer reaction still open ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]). Next: Form 424(b)(3) prospectus (accepted 22 Dec EST / mailed 22 Dec; scoped extract covering cover letter and meeting notices only, excluding Q&A/risks/financials/annexes) sets both virtual special meetings for **9 February 2027 at 10:00 AM PT** (10 Feb 05:00 Sydney; record date 15 Dec 2026) [filing]. LITE's vote threshold is turnout-sensitive — a majority of *outstanding* voting power (unvoted shares count against), whereas MRVL needs only a majority *present or represented*; terms unchanged (fixed 4.500x ratio, ~67/33 pro forma; stale ~$1,132 / ~23.9% implied value calculated off 28 Oct 2026 closes) [filing]; HSR/FTC second request and SAMR approvals remain outside this extract ([[Research/2026-12-24 - MRVL LITE - Marvell Lumentum 424B3 Prospectus Sets February 9 Votes - deep-dive]]; [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]).

## Risks

1. **Execution risk**: Revenue quadrupling across five InP fabs requires flawless expansion, yield maintenance, and supply chain coordination at an unprecedented pace for the InP industry. Historical precedent for fab ramps of this velocity is zero.
2. **Chinese laser catch-up**: Yuanjie/Everbright reaching 100G parity by 2027 and potentially 200G by 2028-2030. If the technology gap compresses faster than expected, pricing power erodes.
3. **SiPh/CPO transition**: CW lasers are lower-ASP products than EMLs. If CPO accelerates and pluggable transceivers decline faster, the per-unit value Lumentum captures may compress before volume compensates.
4. **6-inch InP gap**: Coherent's 2+ year production lead on 6-inch could translate to a structural cost advantage by mid-2027, enabling competitive pricing at 200G. Same-week 2026-08-14 recaps split: PhotonCap says the yield-dip is already behind them; IA says the numbers only work if yield is still bad (parametric / wafer-uniformity, not tool set). Treat as unresolved, not as confirmation of this risk.
5. **Customer concentration**: NVIDIA and Innolight represent outsized exposure. NVIDIA's dual-supplier strategy provides no exclusivity guarantee. Loss of either relationship would be material.
6. **Geopolitical reciprocal risk**: China controls ~70% of indium supply and 75% of module fabrication capacity. InP export controls and rare earth restrictions create a supply chain weapon that could be deployed against Western laser makers. Aug 2026 Reuters FCC/import-ban draft on Chinese DC devices is a two-sided blade: near-term **module share can redirect to LITE/AAOI/COHR** ([[Research/2026-08-05 - AXTI LITE IA Chinese Transceiver Ban Memo - deep-dive]], [[Research/2026-08-11 - LITE PhotonCap Innolight FCC Ban Optics Chain - deep-dive]]), but Innolight already routes US volume via Thailand/TeraHop and any China retaliation hits InP substrates (AXT Beijing Tongmei); watch definition of "Chinese" (nationality vs manufacture).
7. **Valuation compression**: At ~23.5x forward P/E, already inside the 20-30x range semis growing at 15-20% have historically traded, a growth deceleration from 60-85% to 15-20% (base case for 2027-28) leaves less multiple to lose than the 40-50% compression implied at ~50x, so the residual risk is an earnings miss on FY27 estimates rather than de-rating alone.
8. **CPO deployment failure**: Heterogeneous integration yields below 70%. A high-profile CPO field failure at a hyperscaler could set the entire sector back years, delaying the laser source TAM expansion.
9. **NVIDIA convertible dilution**: The $2B investment was structured as convertible preferred stock, creating a dilution overhang that distinguishes it from Coherent's cleaner non-dilutive deal structure.
10. **Emerging technology disruption**: Lightwave Logic polymer modulators (100GHz+), OpenLight InP-on-silicon integration, Marvell/Celestial AI Photonic Fabric (25x bandwidth vs conventional CPO), and Ciena/Nubis CPO modules (6.4 Tbps) all represent longer-duration technology risks that could reshape the competitive landscape beyond 2028.
11. **Change of control (new, 2026-11-01; signed 2026-11-02):** definitive all-stock acquisition by Marvell at 4.500x; outside date 1 Nov 2027, extendable to 1 Aug 2028; $2.9B Lumentum termination fee ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]). Counterpoint names Lumentum's InP laser fabs as the strategic asset (Lumentum + Coherent hold most global InP capacity; new fabs take years) — validating the chokepoint thesis — but an all-stock, modest-premium deal transfers that scarcity value to MRVL holders and exposes LITE to MRVL's multiple and channel-conflict risk (module makers buying Marvell DSPs may push back) ([[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]).
   - *2026-11-05 NAND Research LITE-side economics* ([[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]]): CEO reportedly cannot meet ~70% anticipated demand through 2027; first ELS H2'27; >$5B NPO/CPO purchase commitments; customer-neutrality loss into H1'28 close is the open integration cost against the laser-scarcity thesis [NAND Research].
   - *2026-11-05 NAND Research LITE-side economics* ([[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]]): CEO reportedly cannot meet ~70% anticipated demand through 2027; first ELS H2'27; >$5B NPO/CPO purchase commitments; customer-neutrality loss into H1'28 close is the open integration cost against the laser-scarcity thesis [NAND Research].
- **Switch-CPO laser revenue leans on Nvidia volume (added 2026-11-24):** Broadcom makes its own lasers, so outside laser makers' switch-CPO revenue depends on how many Nvidia CPO switches sell, which challenges the 'regardless of who wins' part of Insight #2 [1×: Damnang]. Two offsets: InP fab capacity is named the key supply-chain constraint (supports Insight #3), and multi-wavelength scale-up sources (8λ OCI) have fewer qualified makers than single-λ CW, so laser pricing power should grow more there. Post-close, Lumentum's Nvidia-chain laser revenue becomes revenue Marvell takes from Nvidia's CPO, which sharpens the neutrality risk ([[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]).

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-10 batch-5 pass, evidence-tested against July-2026 web research; MC lens 2026-08-20): [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- Semis [#2] qualification-gate monopoly (butt-joint regrowth EML): CONFIRMED operationally: Q3 FY26 $808.4M +90% YoY, EPS $2.37 beat, 32.2% OM; EMLs "effectively sold out," undersupply widened to >30% (vs thesis's 25-30%); FQ4 guided to first ~$1B quarter. MIXED on lead durability: Coherent demoed its own 400G differential EML + 6.4T CPO with own ELS at OFC 2026, and is qualifying 200G EML on 6-inch InP; the one-generation-lead claim is now contested.
	- Semis [#8] architecture transition remaps the bottleneck: CONFIRMED directionally: CPO migrates value from the EML monopoly to the contestable CW DFB/ELS layer exactly as the 2026-05-31 deep-dive predicted; Coherent pairing its CPO demos with its own ELS. NVIDIA broke ground with Coherent on a $2B CHIPS-backed Texas laser fab (2026-06-18) while Greensboro is self-funded; the dual-source hedge is armed.
	- Semis [#10] anchor concentration: now quantified: Q3 FY26 10-Q discloses a single customer at 26% of quarterly revenue (thesis had "undisclosed"). New unmodeled variant: LITE's own upstream component supply (pump lasers) is the binding constraint; allocation triage across customers per the May 6 call.
	- VLM §1/§3: 200G EML layer = STRONG FIT infrastructure layer, moat widening; §4 alpha test retesting at better odds: ~25% drawdown from $1,053 ATH to ~$786 (below the ~$815 thesis basis) on zero company-specific bad news, fwd P/E ~50.
	- Generalist [G-13] expectations: REFUTED on timing: the multiple-compression leg the thesis dated to "2027-28 growth normalization" arrived June-July 2026 via narrative (SemiAnalysis CPO-delay Jun 9, Meta Compute Jul 1, hawkish Fed).
	- Semis [#1]/[#14] bottleneck + reclassification: FQ4'26 first $1B quarter + FQ1'27 OM guide into 39–40% band + AXT InP LTA through 2031 strengthen the EML/InP chokepoint read; IA call alpha on mode-hop-free cavity stats is a *hypothesis* that sell-side under-models yield, not proof of durable monopoly vs Coherent 6-inch (per [[Research/2026-08-12 - LITE PhotonCap FQ4 2026 First 1B Quarter - deep-dive]], [[Research/2026-08-12 - LITE Irrational Analysis Q4 FY26 Call Alpha - deep-dive]]).
	- Semis [#2]/[#4] 6-inch yield vs parametric gate (2026-08-15): MIXED / do not merge: PhotonCap operating-yield language (6-inch already > 3-inch on EML/CW/PD; InP production is the named bind) vs IA "yield is bad / hide the four plots / DWDM CPO ±0.17 nm is the moat." Same COHR print, opposite mechanism. Temple 8 is confirmatory on LITE's operating print (47.4% adj GM vs 44.3% Street; CPO/ELSFP/NPO mix) and flags valuation-duration / $167M capex + $59M inventory as the mean-reversion side of the 48–60x question. (per [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]], [[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]], [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]])
	- Management & Culture [MC-1] · gates: Gate 1 pass (CPO/pluggable/OCS feed); Gate 2 fail (~50× already prices OFC-model + CPO/ELS/OCS); lens inert as conviction modifier.
	- Management & Culture [MC-2] · incentive duration: professional serial CEO; FY26 PSUs 50% rTSR / 50% EPS, no ROIC; 0 open-market buys; 5× guideline with unvested RSUs counting.
	- Management & Culture [MC-6] · Cloud Light fiefdom / entropy: founder Tong off 2026 leadership page; Dec 2025 $27.5M escrow fight; Glassdoor 16% CEO approval vs +733% tape.
	- Management & Culture [MC-7] · product org past ceiling: 13,757 (11,916 manufacturing) vs ~5,000 heuristic; R&D 1,132→1,085 YoY.
- **Disconfirming check** (evidence-updated 2026-07-10): single falsifying datapoint = a second hyperscaler capacity-resale announcement after Meta Compute (Jul 1); if excess AI capacity is real, the "every capex dollar flows to optics" chain gets a ceiling and the sold-out backlog becomes a lagging indicator (the memory-complex analog: -20% in two weeks). Second falsifier: Coherent 200G EML volume qualification at a US hyperscaler kills the arms-dealer asymmetry. Base rate: a stock up ~10x in 12 months at ~50x forward that has taken its first -25% narrative drawdown historically does not stop at -25% if the demand-regime question gets a second confirming datapoint (thesis's own NVDA-2018 analog). Framework gap: NO Conviction Triggers section; falsifiers live scattered in Catalysts/Risks and need formalizing; Q3 GM actual 47.9% vs the 49.5-51.5% guide in Key Metrics needs reconciling. MC overlay (2026-08-20): [MC-6]/[G-10] entropy + new-venture-destruction base rate is not beaten: a 13.8k-person JDSU-spin roll-up with a professional CEO and no founder control cannot claim outlier conversion capacity; Gate 2 already closed so the lens cannot raise the [G-7] pipeline coefficient.

## Related Research

- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]

- [[Research/2026-04-15 - LITE COHR - Lumentum vs Coherent Analysis]]: "Great Photonic Divergence": LITE +1,098% vs COHR +328%, pure-play vs integrated, module-level 70.5% gross margin
- [[Research/2026-03-10 - LITE - Gemini Photonics CPO Canvas]]: CPO adoption timeline, NVIDIA $4B intervention, OCS market dynamics, photonics investment outcomes
- [[Research/2025-11-26 - Semis - Gemini Silicon Photonics Canvas]]: Silicon photonics supply chain architecture for post-copper era, tiered investment framework
- [[Research/2025-11-25 - LITE - Silicon Photonics Supply Chain]]: Full SiPh supply chain mapping: design, fabrication, packaging, testing, transceivers, systems
- [[Research/2026-03-09 - Photonics and CPO Investment Outlook]]: X-sourced photonics investment perspectives, CPO yield dynamics, company-level positioning
- [[Research/2026-03-18 - CPO Market Entry for Pluggable Optics]]: LITE/COHR CPO transition: "arms dealer" role, Broadcom/NVIDIA vertical integration advantage
- [[Research/2026-03-02 - Chinese Silicon Photonics Threat]]: Chinese supply chain competitive analysis, structural dependencies, trade policy impact
- [[Sectors/Optical Networking & Photonics]]: Sector Note (LITE + IQE as Active Theses; covers EML oligopoly, CPO inflection, SiPh foundry paradox, Chinese module vs Western component asymmetry, Fabrinet EMS monopoly, AAOI)
- [[AI Bubble Risk and Semiconductor Valuations]]: AI capex timing mismatch, $650B annual revenue requirement
- [[Sectors/Semiconductor Capital Equipment]]: Sector-level WFE thesis: insight #6 identifies optical equipment enabler chain (FORM, AEHR, TSEM, GFS) as true picks-and-shovels of photonics supercycle; optical characterization as CPO mass production bottleneck; TSMC COUPE yield issues as gating factor
- [[Sectors/Photonic Metrology]]: Optical wafer-test / burn-in / metrology sub-cluster (AEHR FOX-XP + FORM optical probe + ficonTEC alignment); LITE listed there as the primary upstream demand source for photonic test equipment via Greensboro 6-inch InP buildout, Cloud Light SiPh modules, and EML reliability-burn-in volume
- [[Research/2026-04-29 - AIXA VECO - MOCVD Revenue Exposure to InP Photonics Cycle - synthesis]]: Aixtron optoelectronics 12% (2024) → 23% (2025) → 65% Q1 2026 order share; MOCVD upstream layer missing from SEMICAP insight #6; AIXA candidate for standalone thesis
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 4 cyclical challenger; TRIM Medium→2-3% (physics-gated 200G EML monopoly genuine, but +1,149% 1Y + 115x P/E + negative ROIC NTM = pricing perfection)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: confirms LITE sole ELS supplier for Nvidia's first CPO batches (Coherent 2nd late 2026), but flags CW DFB ELS as "standardized/commoditized" (Yuanjie, Shijia threat), more contestable than the EML monopoly; scale-up (not scale-out) is the real CPO TAM
- [[Research/2026-08-12 - LITE PhotonCap FQ4 2026 First 1B Quarter - deep-dive]]: FQ4'26 first $1B quarter; FQ1'27 guide $1.225–1.275B / 39.5–40.5% OM; UHP CPO + ELS PO + OCS $100M+ qtr signals
- [[Research/2026-08-12 - LITE Irrational Analysis Q4 FY26 Call Alpha - deep-dive]]: Call alpha: mode-hop-free cavity / UHP laser GM 80–90% BOM model; sell-side miss hypothesis
- [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]]: AXT InP LTA through 2031 + $43.5M×2 prepay; >30% InP shortage gap
- [[Research/2026-07-29 - LITE Aurelion PhotonCap Management Meeting - deep-dive]]: Mgmt IR: Japan EML fabs ~8× in 2.5y; CPO opportunistic today; architecture-agnostic InP-first bet
- [[Research/2026-08-08 - LITE COHR Laser Market Repriced by Scale-Up CPO - deep-dive]]: CPO coexistence; scale-up laser die CAGR up to 61%; corrects TAM-shrink misconception
- [[Research/2026-08-11 - LITE PhotonCap Innolight FCC Ban Optics Chain - deep-dive]]: Innolight US-revenue vs China-manufacture split; ban draft absorption question
- [[Research/2026-08-05 - AXTI LITE IA Chinese Transceiver Ban Memo - deep-dive]]: Ban as industrial policy; active-alignment capacity binds; LITE/COHR/AAOI beneficiaries with InP retaliation risk
- [[Research/2026-07-19 - LITE COHR AEVA Practical SOA for CPO NPO - deep-dive]]: SOA/DFB physics for CPO/NPO; LITE/AVGO shorter-cavity linewidth edge
- [[Research/2026-07-16 - UMC TSEM LITE PhotonCap SiPh Capacity InP Paradox - deep-dive]]: SiPh capacity races shift scarcity to InP light sources; paradox bull for LITE
- [[Research/2026-07-28 - NVDA AMD PhotonCap Rack Split Optics Paypoints - deep-dive]]
- [[Research/2026-07-25 - AEVA AXTI Stranded InP SOA ELSFP Math - deep-dive]]
- [[Research/2026-08-04 - LITE COHR Optical Trade Phase Two Geopolitics - deep-dive]]
- [[Research/2026-08-01 - META MU SKHY IA SALP Unwind Market Memo - deep-dive]]
- [[Research/2026-08-01 - MU SKHY PhotonCap Compute Short Memory Long - deep-dive]]
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]
- [[Research/2026-08-09 - CBRS WOLF HBF AAOI TSEM IA Weekly Mashup - deep-dive]]
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]
- [[Research/2026-08-13 - LITE AAOI - Lumentum Q4 FY26 1.25B Guide - news]]
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]]

- [[Research/2026-08-13 - LITE COHR Optical Investing Round Two Names - deep-dive]]: Damnang round-two screen: L2 lasers first; LITE+COHR core pair; OCS >$400M H2 ship; CPO HV 2H27 / deploy 2028
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: beat-and-raise confirmatory; cycle-timing + GPU-as-financeable-asset inversion is the non-consensus payload
- [[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]]: COHR yield-is-bad / four-plot CPO-laser moat; 6-inch ≠ parametric yield
- [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]]: COHR InP-as-bind; 6-inch already > 3-inch yields; CPO/NPO content-parity; FY27 booked
- [[Research/2026-08-15 - LITE AAOI NVDA - CPO Delay Rumors Crushed - news]]: secondary Wccftech recap: scale-out 2H26 / scale-up 2H27 / deploy 2028 calendar reaffirmed; NVL576 copper-break named; AMD/GFS MI500 CPO 2H27
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: InP/engines amplify as the beyond seat grows; optical disaggregation of capacity is SAM amplification, not a new SAM
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Baker's one connection-layer decision is selling LITE (267,389 / ~$188M / 3.76% → zero). Ciena/COHR/Nokia/Semtech +1.73% cluster is drift, not a scale-across bet
- [[Research/2026-08-15 - LITE - Stress Test]]: missing triggers + unresolved IA vs PhotonCap 6-inch; deepen not cut
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: NVDA/LITE MOPA array excellent flatness/SMSR, unusable RIN (~−137 vs discrete < −155 / −145 CPO spec)
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: CMA trim of LITE is flow, not a DSP downgrade
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Optics layers already covered in archive; no new Lumentum primary number
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: 1.7× fewer Spectrum-X switches is an optics unit headwind on multiplane scale-out
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Light sources/InP tight past 2027 (to 2031 contracts); upstream lasers not module TAM; CPO content risk
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang Optical Round Two — LITE moved to Worth-paying-up (confirmed/expensive upper-right); ELS/OCS/high-power CW scarcity intact; kill if CPO laser seat weakens quickly; OCS $100M+ fiscal Q1 guide
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA Hot Chips — AMS OSRAM 850 nm + OM3 packaging edge vs LITE/COHR 1060 nm fiber/GR-468 (~5k h HTOL, 6–12 mo) schedule tax on slow-and-wide <30 m NPO/CPO; high-power ELS/OCS seats intact
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]
- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: IA — Lumentum UHP parametric winner (IA-measured effective 0.5–1.2 MHz / intrinsic 10–50 kHz); cleaner phase-noise vs Coherent
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: OFC 2026 UHP laser demo ran at 30°C vs ≥40°C production die temp

- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]] — PhotonCap: LITE–COHR optics adjacency only; board/rack optics settle before package-edge HBF; no named SK memory-link
- [[Research/2026-10-14 - NVDA - Meta Spectrum-6 Google Falcon ConnectX-10 OCP Networking - news]] — Multiplane fewer-tier fabrics in production at Meta (optics-count headwind) vs USFP 400G/lane pluggables (4× density)
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]] — 5–50 m pluggable scale-up band can be served by 8-inch GaAs micro-VCSELs rather than scarce InP; LITE hedged via 1060 nm VCSELs
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]] — Marvell reportedly in advanced talks to buy Lumentum (all-stock, modest premium; unconfirmed); Counterpoint: InP laser capacity is the scarce asset CPO needs; LITE −9.6% to $831.23
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]] — Cignal AI on Semi Doped: Marvell–Lumentum is datacom-transceiver vertical integration (optics + PAM4 DSP ≈ all module value; component GM ~25%→~50%), not InP capacity; channel conflict with DSP customers; bidding war "good chance", Nvidia named; IEEE-lottery frame
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]] — Marvell–Lumentum definitive: 4.500x all-stock, ~$1,132/sh (~23.9% premium), ~$115B EV, ~67/33 ownership; LITE 53% GM / 42% OM vs MRVL 58% / 37%; $2.9B LITE break fee; Series A preferred → Marvell Series B election; close 1H CY28 [TechCrunch; PR; deck; 8-K]
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]] — IA (long LITE, short MRVL): module makers move DSP (not yet laser) business away from a Marvell-owned Cloudlight; OCS link-retrain point; Chinese UHP laser in 12–18 months (YJ Semi) [1×]; LITE −18.6% to $684.40 on the day
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — Semi Doped 2 Nov: deal terms restated (4.5x, ~33% LITE ownership, H1 2028 close); Nvidia's $2B Lumentum stake converts to MRVL stock at close
- [[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]] — NAND Research LITE side: demand shortfall ~70% through 2027; ELS H2'27; >$5B NPO/CPO; neutrality risk [NAND Research]
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]] — IA Avicena deep-dive: Lumentum named among competent edge-coupling firms (<1 dB); uLED and micro-VCSEL both bypass InP lasers in 5–20 m [1×: IA]
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] — SEMIVISION (TE-aligned vendor education, TE specs only): external-laser NPO as serviceable, thermally isolated option; TE ELSFP named as the pluggable ELS example
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]] — Yole: Lumentum sold out through 2028; InP 35% usable coverage; Nvidia ~$2B stake as supply hedge [vendor-promo]
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: Marvell–Lumentum deal 'closer to what Google wanted'; optical + OCS capability from 2029
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]] — PhotonCap: four Apple careers postings (Silicon Photonics EPM, Data Center SoC) staff a product-grade programme for package-level SiPh / optical I/O on Apple's own DC SoC, read as scale-up; FY26 capex $9.0B (−~30%); no supplier, chip or date named; first Baltra generation probably electrical.
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]] — PhotonCap: inference competition is moving to domain size (NVL72 72 GPUs on copper vs TPU 8i up to 1,152 chips via OCS, not a like-for-like 10x); Marvell–Lumentum read as a light-source/InP grab (AXT 6-yr reservation) as much as OCS; author puts ~60% (qualitative) on NVL576 not in meaningful customer volume by end-2027; NVL576 absent from 17 Nov call; Coherent InP capacity doubling again by end-2027, Guangzhi ≥$600M InP LOI cancellable on China licence.
- [[Research/2026-11-21 - MRVL LITE - Lumentum CEO on 115 Billion Marvell Deal - news]] — Semafor 19 Nov: Hurlston says Lumentum shopped for a semiconductor asset for months and Marvell proposed combining; ~80% holder overlap; MAC 'very limited'; vote + US/SAMR remain; Nvidia is a Lumentum shareholder and major customer
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]] — Damnang CPO map: Lumentum named as the laser layer in Nvidia's CPO chain; >$5B CPO/NPO commitments; Broadcom self-supplies lasers
- [[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]] — Asymmetrical Bets: Marvell–Lumentum cited as a late-cycle marker
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]] — SEMIVISION ficonTEC/HTSI: production photonic test moving to Taiwan; pluggable 800G/1.6T and ELS test lines
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]] — VLSI.kr deep dive: two Nvidia-direct SPIL tracks — multi-year deal to triple SPIL Taiwan advanced-packaging capacity by mid-2029 (18 Nov) and CPO optical-engine assembly, low volume since Q3 2026, 15X by 2027 (21 Oct); no wafer figure
- [[Research/2026-11-30 - COHR MRVL LITE NVDA AAOI - Damnang If I Have to Pick Only One Optical Company - deep-dive]] — Damnang 30 Nov: Coherent as the one optical pick — PhotonLink >$100M Mar-27 qtr, $250M/qtr by end-27, $20B scale-up contract ramp from early 2028; ~$868M Sep-qtr FCF burn vs $333M contract liabilities; Lumentum-under-Marvell supplier-neutrality risk
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]] — The Inference 8 Dec: Marvell $1B optics claim names no customer; confirms 4.500 ratio, >$1B synergies, close by end CY2027; LITE −4.19% AH 7 Dec
- [[Research/2026-12-10 - MRVL LITE - Marvell CEO Says Combined Company Like 33 Billion for 2027 Up From 26 Billion - news]] — TIKR 10 Dec (UBS conference, 2 Dec): Murphy's pro forma CY27 'like $33B' vs ~$26B three months earlier ≈ consensus MRVL FY Jan-28 $22.0B + LITE FY Jun-28 $10.5B; ≥$4B of the jump is Marvell's own raises; Lumentum lasers running 'more output than expected'; BI sees 2028 capex growth at high single digits
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]] — TIKR 10 Dec: Murphy (UBS, 2 Dec): scale-up optics at a $1B annualised run rate in CY2027 from ~0 in 2026 (May guide ~$300M FY28); <5% of the >$22B FY28 outlook against ~1/3 of the combined company going to Lumentum holders; MRVL −6% on 10 Dec
- [[Research/2026-12-21 - MRVL Marvell - Lumentum Deal FTC Second Request and 3.2 Billion Break Fee - News]] — ad-hoc-news 20 Dec: anticipated FTC second request and outstanding China approval on the Marvell deal; $3.2B regulatory break fee is Marvell's obligation
- [[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]] — P Equity expert call (26 Nov 2026, published 11 Dec; anonymous, single-source channel colour): Lumentum OCS 15,000–20,000 units, 40% Google target; Google 2027 OCS demand >50,000 [1×: P Equity expert]
- [[Research/2026-12-24 - MRVL LITE - Marvell Lumentum 424B3 Prospectus Sets February 9 Votes - deep-dive]] — Form 424(b)(3) (scoped extract, filed 22 Dec EST): sets 9 Feb 2027 virtual special meetings (record date 15 Dec), turnout-sensitive LITE majority-of-outstanding vote vs MRVL majority-present; fixed 4.500x ratio, stale ~$1,132 off 28 Oct close
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned
- [[Research/2026-12-30 - MRVL - Lumentum Sets Feb 9 Vote as Marvell Fixed Ratio Offer Shrinks - news]] — FTC second request issued on the Marvell–Lumentum deal; fixed-ratio offer value falls to $727 per Lumentum share without changing dilution.
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]] — Reported increases in 800G and 1.6T transceiver prices amid DSP shortages.

## Log
### 2026-12-24
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~$53.1B→~$57.4B (+8.1%); Stock Price $585.28→$632.87 (+8.1%); Forward P/E ~23.7x→~25.6x (+7.8%). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~$51.3B→~$53.1B (+3.5%); Stock Price $566.00→$585.28 (+3.4%). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 3 metrics updated (FMP), 0 material. Stock Price $580.35→$566.00 (-2.5%); Market Cap ~$52.6B→~$51.3B (-2.4%). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~23.1x→~18.3x (Δ-20.9). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~24.2x→~23.1x (Δ-4.5). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~28.5x→~24.2x (Δ-15.2). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 1 material. Largest Δ: Forward P/E ~40.6x→~28.5x (Δ-29.8). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261105-012801)]]
- [[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]]: NAND Research deal economics: ~22× ann. FQ1 rev; LITE CEO cannot meet ~70% anticipated demand through 2027; first ELS H2'27; >$5B NPO/CPO commitments; neutrality loss / channel conflict as integration risk into H1'28 close — supports scarcity/laser-control thesis while flagging customer-neutrality cost; conviction unchanged (high).

### 2026-10-29
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Stock Price $851.74→$883.99 (Δ3.8). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Stock Price $952.88→$851.74 (Δ-10.6). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$85.8B→~$74.1B (Δ-13.6). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$73B→~$85.8B (Δ17.6). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~44.4x→~43.7x (Δ-1.7). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260930-003640)]]

### 2026-09-24
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Stock Price ~$898→~$956.82 (+6.6%). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260924-011202)]]

- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: IA — LITE UHP effective 0.5–1.2 MHz clears gate Coherent allegedly fails — conviction impact: unchanged (relative parametric color only; no CPO volume/ASP/NVIDIA lock print)
### 2026-09-17
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~40x→~41.7x. Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260902-215714)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260902-214055)]]
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~50x→~40x. Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260902-213433)]]
### 2026-04-15 (cross-thesis sync)
- [SEMICAP sync]: CPO bottleneck is test/metrology, not laser supply — if CPO slips, pluggable market persists longer but EML demand persists either way — conviction unchanged.

### 2026-04-15
- [Full restructure + web research]: Complete rewrite to Thesis Template. Integrated Q2 FY2026 data, Q3 guidance, TSMC COUPE risk production, OCS market revision to $1.5B, 7 related research notes. Added emerging tech risks (Lightwave Logic, OpenLight, Celestial AI) — conviction unchanged.
- [BESI cross-thesis sync]: RF & optoelectronics is fastest-growing hybrid bonding application at 28% CAGR — reinforces LITE CPO positioning — conviction unchanged.

### 2026-04-14
- [Gemini/ChatGPT integration]: Linked CPO adoption dynamics and SiPh supply chain canvases — conviction unchanged.

### 2026-04-03
- [Claude conversation export]: Initial thesis distilled — non-consensus views on EML monopoly and photonics supercycle.

### 2026-04-22
- Sector re-scoped: Semiconductors & Photonics → Optical Networking & Photonics (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: Replaced stale `[[Sectors/Semiconductors]]` (archived parent) with `[[Sectors/Optical Networking & Photonics]]` in Related Research following sector-note population.

### 2026-04-28
- [Addressed user callouts]: Equipment supply chain — Aixtron/Veeco (MOCVD duopoly, InP-specific, not in SEMICAP) and CPO chain (BESI/AEHR/FORM/KLAC, all in SEMICAP). Added subsection to Industry Context with ten-row tool/supplier table — conviction unchanged.

### 2026-04-29
- [Research note linkage]: Sized AIXA/VECO MOCVD revenue exposure — Aixtron optoelectronics 23% of 2025 revenue (€128M), 65% Q1 2026 order share, tracking 45-55% in 2026; Veeco Compound Semi only 9% (2025) → 12% (2026E). AIXA is becoming a CPO pure play; VECO MOCVD is dilutive within laser-anneal/advanced-packaging story. Added [[Research/2026-04-29 - AIXA VECO - MOCVD Revenue Exposure to InP Photonics Cycle - synthesis]] to Related Research — conviction unchanged.
- [Sector cross-link]: Added [[Sectors/Photonic Metrology]] to Related Research. New sub-cluster (created today) of Semiconductor Capital Equipment covers the optical wafer-test/burn-in/metrology stratum and frames LITE as primary upstream demand source for AEHR/FORM photonic test equipment via Greensboro 6-inch InP fab + Cloud Light SiPh modules. Conviction unchanged — establishes downstream-of-LITE picks-and-shovels visibility in vault graph.

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags TRIM to 2-3% (smaller cut than MRVL — moat genuine; manage anchor-binary + valuation after +1,149% 1Y) — sizing call; conviction unchanged.

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: Sharpened Bear Case — confirms LITE sole ELS supplier for Nvidia first CPO batches (near-term positive) but frames CW DFB ELS as commoditized/contestable (Yuanjie/Shijia) vs the EML monopoly; CPO migrates value to LITE's weakest layer. Conviction unchanged (high) — adds a structural CPO-layer-contestability nuance, not a near-term threat.

### 2026-07-10
- Mental models pass: batch-5 evidence sweep populated ## Mental Models — catalysts nearly all fired positive (Q3 +90%, FQ4 guided ~$1B, undersupply >30%) but multiple compression arrived 12-18 months early (-25% to below thesis basis on zero company news); Meta Compute + Coherent 6-inch/ELS progress are the live falsifiers — conviction unchanged (high); no Conviction Triggers section exists — needs formalizing before FQ4 report (Aug).

### 2026-07-12
- Numbers refresh: 3 metrics updated, 0 material. Market cap ~$55-62B→~$62B; stock price -2% (~$815→~$802); forward P/E -10% (~48-60x→~43x). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260712-180000)]]

### 2026-07-12 (/numbers)
- Numbers refresh: 0 metrics changed (4 mapped rows re-rendered identical post-rounding), 0 material. Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20260712-184039)]]

### 2026-08-12
- [[Research/2026-08-12 - LITE PhotonCap FQ4 2026 First 1B Quarter - deep-dive]] + [[Research/2026-08-12 - LITE Irrational Analysis Q4 FY26 Call Alpha - deep-dive]]: first $1B quarter printed; FQ1'27 OM into 39–40% band; UHP/ELS/NPO backlog building — conviction unchanged (high); multiple still >20% below 52w high vs OFC-model print.
- [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]] / Innolight-ban chain: substrate prepay locks InP; geopolitics is two-sided (module share gain vs China InP retaliation) — conviction unchanged (high).
- [[Research/2026-07-28 - NVDA AMD PhotonCap Rack Split Optics Paypoints - deep-dive]]: Optics paypoints on rack-split architectures enlarge LITE attach surface; conviction unchanged (high).
- [[Research/2026-07-16 - UMC TSEM LITE PhotonCap SiPh Capacity InP Paradox - deep-dive]]: SiPh capacity race shifts scarcity to InP lasers — LITE InP franchise supported; conviction unchanged.
- [[Research/2026-07-19 - LITE COHR AEVA Practical SOA for CPO NPO - deep-dive]]: Practical SOA for CPO/NPO — LITE laser roadmap relevance reinforced; conviction unchanged.
- [[Research/2026-07-25 - AEVA AXTI Stranded InP SOA ELSFP Math - deep-dive]]: Stranded InP/SOA math — capacity discipline and LTA prepay thesis still bind; conviction unchanged.
- [[Research/2026-07-29 - LITE Aurelion PhotonCap Management Meeting - deep-dive]]: Aurelion/management meeting color on PhotonCap demand — operational corroboration; conviction unchanged.
- [[Research/2026-08-04 - LITE COHR Optical Trade Phase Two Geopolitics - deep-dive]]: Optical trade phase-two geopolitics — two-sided (ban helps share / export controls hurt China); conviction unchanged.
- [[Research/2026-08-01 - META MU SKHY IA SALP Unwind Market Memo - deep-dive]]: SALP unwind memo — memory/optics relative preference in risk-off; LITE still demand-tied; conviction unchanged.
- [[Research/2026-08-01 - MU SKHY PhotonCap Compute Short Memory Long - deep-dive]]: Compute-short/memory-long framing — optics still rides memory+cluster build; conviction unchanged.
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]: Hyperscaler GPU repricing into L3/L4 — optics content may lag GPU ASP compression; watch mix; conviction unchanged.
- [[Research/2026-08-09 - CBRS WOLF HBF AAOI TSEM IA Weekly Mashup - deep-dive]]: Weekly mashup optics/SiPho color — incremental competitive context vs AAOI/TSEM; conviction unchanged.
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]: 10GW hardware chain implies optics attach if builds convert; conviction unchanged.
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]: Section 232 upstream security — peripheral to LITE laser thesis; conviction unchanged.
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]: Rubin Ultra 8-Hi HBM despec — cluster optics intensity still scales with GPU count; conviction unchanged.
- [[Research/2026-08-08 - LITE COHR Laser Market Repriced by Scale-Up CPO - deep-dive]]: Scale-up CPO reprices laser TAM (die CAGR up to ~61%); CPO/pluggable coexistence; conviction unchanged (high).
- [[Research/2026-08-11 - LITE PhotonCap Innolight FCC Ban Optics Chain - deep-dive]]: Innolight FCC-ban draft reshapes optics chain share; absorption/qualification still bind; conviction unchanged (high).
- [[Research/2026-08-05 - AXTI LITE IA Chinese Transceiver Ban Memo - deep-dive]]: Ban as industrial policy; active-alignment capacity binds; LITE/COHR/AAOI beneficiaries; conviction unchanged (high).

### 2026-08-13
- [[Research/2026-08-13 - LITE AAOI - Lumentum Q4 FY26 1.25B Guide - news]]: Q4 FY26 $1.01B, non-GAAP GM 50.4%; Q1 FY27 $1.225–$1.275B / OM ~40% — target model >1 quarter early; CPO lasers/ELS/NPO named — conviction unchanged (high).
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]: NVDA Spectrum-6 CPO shipping but ASE test-ecosystem gap + Bechtolsheim one more pluggable gen — near-term EML/pluggable window intact — conviction unchanged (high).
### 2026-08-14
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]]: SerDes plateau / CPO-before-tech primer — EML/UHP CW still the layer — conviction unchanged (high).
- [[Research/2026-08-13 - LITE COHR Optical Investing Round Two Names - deep-dive]]: two-axis screen (form-factor-agnostic content + bottleneck) ranks L2 first; LITE CPO HV 2H27 / deploy 2028 + ELS PO + OCS ~$400M H2 — timing supported, CW-vs-EML mix still open — conviction unchanged (high).
### 2026-08-15
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: FQ4 beat-and-raise confirmatory (47.4% adj GM vs 44.3% Street; CPO/ELSFP/NPO mix); Temple 8's payload is cycle-peak + valuation-duration, not the print — conviction unchanged (high).
- [[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]] / [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]]: same-week COHR recaps **contradict** on 6-inch yield (IA: bad / hide plots; PhotonCap: already > 3-inch) — surfaced in §Outstanding Questions / §Bear / §Risks #4, not merged — conviction unchanged (high).
- [[Research/2026-08-15 - LITE AAOI NVDA - CPO Delay Rumors Crushed - news]]: secondary Wccftech recap reaffirms CPO calendar (scale-up 2H27 / deploy 2028) + NVL576 copper-break forcing function; no new IR print, CW-vs-EML mix still open — conviction unchanged (high).

### 2026-08-16
- Metrics synced: 14 figures across 5 sections. Price ~$802→~$926 / mcap ~$62B→~$72B; fwd P/E ~43x→~50x (48-60x prose reconciled); FY2026 $2.94B E→$3.01B actual. Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-metrics-pass 2026-08-16-000858)]]

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: beyond-seat HBF is an amplification of existing InP/engine SAM — hold memory and optics, not a knockout — conviction unchanged (high).
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Atreides sold the LITE line to zero (the only connection-layer decision); +1.73% optics-cluster deltas are drift — does not corroborate scale-across — conviction unchanged (high).
- [[Research/2026-08-15 - LITE - Stress Test]]: missing triggers + unresolved IA vs PhotonCap 6-inch; print not the break — conviction unchanged (high).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Inert (Gate 2 fail); ~50× already prices OFC-model + CPO/ELS. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: research MOPA is SuperNova-class (IA’s standing hate) with RIN that fails a real link; discrete UHP DFB book remains the live CPO-laser product — conviction unchanged (high).

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Named on layers 7–9 (transceivers / InP / SiPh); archive already has the $1B quarter; no new LITE print — conviction unchanged (high).
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Multiplane 1.7× fewer switches is an optics unit headwind even while CPO on scale-out remains a power argument — conviction unchanged (high).

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Light sources/InP substrate tight past 2027 (contracts to 2031); invest upstream lasers/InP not module TAM; CPO can grow bandwidth while shrinking pluggable $ — conviction unchanged (high).

### 2026-09-06
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang — bucket update Aug13 accumulate-on-dips → Worth-paying-up (confirmed but expensive); execution (ELS 2H27, OCS $100M+ qtr, CPO laser durability) must arrive — conviction unchanged (high).
- Cross-thesis signal via [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: relative-value assumption (LITE as cheaper accumulate-on-dips vs COHR) contradicted by Damnang map — LITE Worth-paying-up / COHR Mispriced — mechanism is expectation-gap screen not tech downgrade. Review §Non-consensus / sizing.

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: AMS 850 nm packaging vs 1060 nm GR-468/OM-fiber tax is schedule/process challenge, not ELS/OCS seat loss — conviction unchanged (high).

### 2026-09-17
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]: Korea sovereign AI third blank layer (optics unnamed) — demand bill for lasers/modules/CPO can land on US names; evidence-touch on NVIDIA $2B capacity locks (whether Korean projects stand behind NVDA/OEM allocation vs residual volume) — conviction unchanged (no trigger fire).
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]: Soft adjacency (Credo uLED physics challenge is CRDO-primary) — conviction unchanged.

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap SiPh foundry map — scarce asset through 2027 is merchant PIC wafer starts + Photonics-SOI; LITE remains laser rationer beside (not inside) foundry/SoIC layer — conviction unchanged (high).
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang CPO/NPO/test — optical-test path-agnostic toll; laser content form-factor-agnostic across pluggable/NPO/CPO; CPO-delay≠duration-break — conviction unchanged (high).

### 2026-10-06
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA demo-conditions caveat — Lumentum's OFC 2026 UHP laser demo ran at 30°C vs a ≥40°C production die-temp norm; no thesis element contradicted — conviction unchanged (high).

### 2026-10-11
- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]: optics-adjacency colour — HBF-in-box + board/rack optics earlier than SoC-adjacent HBF; no LITE named win — conviction unchanged (high).

### 2026-10-14
- Cross-thesis signal via [[Research/2026-10-14 - NVDA - Meta Spectrum-6 Google Falcon ConnectX-10 OCP Networking - news]]: optics-intensity assumption challenged by NVDA evidence — Spectrum-X Multiplane (~1.7× fewer switches, fewer tiers) moves into production at Meta's Vera Rubin builds; offset: Cisco-led USFP keeps 400G/lane pluggables viable at 4× density, weakening a CPO-or-nothing read. Two-sided; review §Risks/§Bear Case. Conviction unchanged (high).

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: Lumentum reportedly cut off small laser customers (Ayar Labs) → supports Insight #2 (arms-dealer rent) and #4 (capacity lock-out) as live allocation behaviour; IA's integrated-laser NPO bearishness keeps economics on ELS — conviction unchanged (high).
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — USFP pluggables coexist with CPO — conviction unchanged (high).

### 2026-10-23
- Cross-thesis signal via [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]: InP-scarcity insight (incremental scale-up optics = InP lasers) contradicted at the margin by CRDO evidence — the 5–50 m pluggable band can be served by 8-inch GaAs micro-VCSELs; LITE is hedged via 1060 nm VCSELs, so the question is mix, not direction. Review §Risks/§Bear Case. Conviction unchanged (high).
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: weak match — CPO engine ramp 15× still needs external laser sources, supporting the laser-content leg; engine packaging value goes to SPIL/ASE — conviction unchanged.

### 2026-11-01
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]: Bear + Catalyst + Risk #11 — reported MRVL all-stock bid validates the InP-chokepoint thesis but would convert LITE into MRVL exposure at a thin premium; unconfirmed, no registered Conviction Triggers — conviction unchanged (high).

### 2026-11-02
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]: arms-dealer + Nvidia lock-out insights annotated — Cignal: deal is module-GM vertical integration, not laser capacity (Lumentum InP ~4× and sized for merchant sale); neutrality toward module makers is what a Marvell owner puts at risk; Nvidia stake = equity, Nvidia a possible rival bidder; OCS "only one supplier shipping in volume" supports the OCS insight; "a lot of debate" on CPO high-power laser lead. No Conviction Triggers section — conviction unchanged (high).

### 2026-11-03
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]: deal signed — Bear + Risk #11 + Catalyst resolved (4.500x, ~23.9% premium, ~33% ownership for ~31% of pro forma op income [est.], close 1H CY28); arms-dealer neutrality risk now dated (~18-month interim for module makers to qualify Coherent); Nvidia lock-out insight further challenged (stake let go at a premium; Series A preferred holder unidentified). No Conviction Triggers section — conviction unchanged (high).

### 2026-11-05
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]: Insight #1 neutrality + OCS insight + OQ Chinese lasers — IA expects DSP-customer flight, not laser flight; retrain-not-mirror-speed weakens the MEMS argument; UHP-laser catch-up is a scenario. No Conviction Triggers section — conviction unchanged (high).
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: low signal — deal terms restated; Nvidia stake converts to MRVL stock at close — conviction unchanged (high).

### 2026-11-06
- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]: Coherent PhotonLink ~$20B LTA + DC&C $1.95B (+79% YoY) — peer volume/LTA bar rises; supports optical cycle, competitive share risk vs COHR — conviction unchanged (high).
- Cross-thesis signal via [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]: COHR PhotonLink LTA contradicts any LITE-exclusive volume-lock assumption — peer share/LTA risk. Review §Competitive. Conviction unchanged (high).

### 2026-11-07
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: PhotonLink restated (COHR independent stack); rival-bid chatter unconfirmed — deal-close mechanics not touched — conviction unchanged.

### 2026-11-09
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]: neutral — Lumentum named among competent edge-coupling firms; uLED and micro-VCSEL both bypass InP lasers in the 5–20 m band, consistent with the sector reach-band frame — conviction unchanged (high).

### 2026-11-11
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]: Restates silicon cannot lase and external-laser NPO as the serviceable option — supports the ELS/CW scarcity leg; but names TE's ELSFP as the module example, a reminder that ELS-module value may sit with connector/cage owners while LITE sells CW die (consistent with the 2026-07-25 ELSFP cost stack). TE-aligned source, low materiality; thesis has no Conviction Triggers section — conviction unchanged (high).

### 2026-11-12
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]]: Sold-out-through-2028 + 35% usable InP coverage support the capacity-as-moat framing; vendor-promo single source, no trigger section — conviction unchanged (high).

### 2026-11-17
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: Google-side read of the Marvell deal; OCS capability dated 2029 — unchanged.

### 2026-11-19
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]: Apple DC SoC optics programme = second non-hyperscaler CW-laser / SiPh pull, undated and unsourced to a supplier; Bull bullet — strengthened (option value, mild), conviction unchanged (high).

### 2026-11-21
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]: InP fabs + AXT reservation framed as the scarce layer in the Marvell deal; second NPO/CPO award >$5B purchase commitments and multi-billion OCS outlook restated; Coherent adding InP capacity as the independent rival — strengthened (mild); conviction unchanged (high).
- [[Research/2026-11-21 - MRVL LITE - Lumentum CEO on 115 Billion Marvell Deal - news]]: CEO concedes standalone upside is traded away; narrow MAC makes LITE a spread on MRVL — Bear Case bullet — weakened (standalone thesis); conviction unchanged (high); re-framing is a user /status question, not applied.

### 2026-11-24
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]: switch-CPO laser revenue tied to Nvidia volume (Broadcom self-supplies) challenges Insight #2's 'regardless of who wins'; InP-as-constraint and multi-wavelength scarcity support #3 — Risks — mixed; conviction unchanged (high).
- [[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]], [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]: late-cycle marker and test-capacity context — Related Research only — unchanged.

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: InP laser/substrate squeeze (Yuanjie, InnoLight ~80% Sumitomo lock, chatter [1×: @aleabitoreddit on X]) supports the "silicon photonics is bullish for InP lasers" insight; ASE ~$500M 2027 CPO says CPO is arriving at packaging scale — conviction unchanged (supports).
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]]: Nvidia CPO engine assembly at SPIL (low volume since Q3 2026, 15X by 2027) — supports the CPO laser-source ramp, yield unproven — strengthened (mild); conviction unchanged (high).

### 2026-12-02
- Numbers refresh: 3 metrics updated, 3 material. Largest Δ: Stock Price $448.31→$580.35 (+29.5%); Market Cap +29.3%, Forward P/E ~18.3x→~23.5x. Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 8 locations in 5 sections (all via refreshed Key Metrics table). Largest: Stock Price / Market Cap / Forward P/E reconciled across 8 locations. Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-08
- [[Research/2026-11-30 - COHR MRVL LITE NVDA AAOI - Damnang If I Have to Pick Only One Optical Company - deep-dive]]: Still one of two high-power CW laser suppliers to CPO (> $5B CPO/NPO commitment); stock framed as a MRVL deal-terms proxy, supplier neutrality favours Coherent — neutral to slightly adverse — conviction unchanged (high).
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Marvell's post-beat drop ties LITE's tape to deal dilution and regulatory risk — conviction unchanged (high).
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]]: Confirms merger terms; Marvell's optics visibility is unattributed and equity-funded, which ties LITE holders' value to an unproven Celestial ramp — neutral to slightly adverse — conviction unchanged (high).

### 2026-12-09
- Underwriting review: signed exchange ratio replaces rumour-based upside; separate deal and standalone exposures — conviction unchanged: regulatory and break-price risks remain material.

### 2026-12-11
- [[Research/2026-12-10 - MRVL LITE - Marvell CEO Says Combined Company Like 33 Billion for 2027 Up From 26 Billion - news]]: Hurlston: every laser line 'firing', more output than expected — supports the supply-chokepoint leg, but the upside accrues mainly via MRVL shares under the 4.5x all-stock exchange; the neutrality risk (Insight #2) is unresolved — low signal — conviction unchanged.

### 2026-12-12
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]]: Murphy's $1B CY2027 scale-up optics run rate supports deal value for Lumentum holders (~1/3 of the combined company) — conviction unchanged.

### 2026-12-21
- [[Research/2026-12-21 - MRVL Marvell - Lumentum Deal FTC Second Request and 3.2 Billion Break Fee - News]]: Anticipated FTC second request and outstanding China approval extend the deal timeline; the $3.2B regulatory break fee is payable by Marvell, while Lumentum holders receive Marvell stock if it closes — deal-timing risk up, asymmetry favours LITE holders on a block — augmented target — conviction unchanged.

### 2026-12-23
- [[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]]: anonymous P Equity expert call, held 26 Nov 2026, published 11 Dec 2026, unverified channel colour: Lumentum one of two vendors able to ship OCS above ten thousand units, 15,000–20,000 units and 40% Google target vs Coherent ≥~5,000; NVIDIA 2027 OCS only ~2,000 prototypes — supports §Bull Case OCS leg (Bull Case); no Conviction Triggers section; conviction unchanged (high).
- [[Research/2026-12-24 - MRVL LITE - Marvell Lumentum 424B3 Prospectus Sets February 9 Votes - deep-dive]]: Form 424(b)(3) (scoped extract) dates LITE/MRVL shareholder votes to 9 Feb 2027 (record date 15 Dec) with turnout-sensitive LITE majority-of-outstanding standard (non-vote = against); terms unchanged (stale ~$1,132 off 28 Oct close) — updated Catalysts bullet; no Conviction Triggers section — conviction unchanged (high).

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: named among optical/networking beneficiaries; no order figure — conviction unchanged.

### 2026-12-30
- [[Research/2026-12-30 - MRVL - Lumentum Sets Feb 9 Vote as Marvell Fixed Ratio Offer Shrinks - news]]: §Summary: offer worth $727 per Lumentum share on 22 December [web: theinference.org]; FTC second request extends reliance on MRVL. — conviction weakened: completion timing is less certain (high).
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]]: §Industry Context: DSP-led transceiver price increases reinforce the upstream component bottleneck but may limit module shipments. — conviction unchanged: no laser-specific data (high).

### 2026-12-31
- Numbers refresh: 3 metrics updated (3 FMP), 0 material. Largest Δ: Forward P/E ~25.6x→~25.5x (-0.4%). Snapshot: [[_Archive/Snapshots/LITE - Lumentum (pre-numbers 20261231-013433)]]
