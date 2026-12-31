---
publish: true
date: 2026-04-21
tags: [thesis, semiconductors, VRT]
status: active
conviction: medium
sector: Data Center Power & Cooling
ticker: VRT
source: https://investors.vertiv.com/news/news-details/2025/Vertiv-Reports-Strong-Third-Quarter-Results-including-Organic-Orders-60-Diluted-EPS-122-Adjusted-EPS-63-Raises-2025-Guidance/default.aspx
key_metrics_last_refreshed: 2026-12-31
quartr_id: 10744
---

# VRT — Vertiv Holdings

## Summary

Vertiv’s Q3 sales rose 61% and organic orders more than doubled. FY26 guidance now centres on $7.15 adjusted diluted EPS and $6.29 GAAP; the $178.85 close implies 25.0× and 28.4× respectively, materially below the April 43× framing. Backlog validates purchasing intent, but the earnings yield depends on what Vertiv earns after installation, warranty and working capital, and on how many orders represent repeat deployments rather than a queue for scarce equipment. [Primary disclosure](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/)

### Earlier underwriting and dated assumptions


Vertiv is the dominant pure-play on AI-era data center critical infrastructure (power, thermal, IT management), carrying a $15B backlog at 2.9x book-to-bill and guiding 27-29% organic growth in 2026 on 22-23% operating margin. The market already recognizes the AI tailwind: 22 of 26 analysts rate Buy, the stock is up 336% in 12 months, and trades ~43x 2026 EPS. Consensus is underwriting capacity/backlog, not the physics-derived moat. At >100kW/rack, liquid cooling becomes a thermodynamic and co-design problem; Vertiv's NVIDIA/Intel integration loop and OCP committee authorship (with Meta) create a standards-insider position that generalist competitors (Schneider, Eaton) cannot replicate by bolt-on M&A. The asymmetry is cycle timing vs. durability: bulls and bears agree the AI capex cycle will peak; disagreement is when, and whether Vertiv's moat survives the reset. Medium conviction reflects high thesis quality priced against near-cycle-peak sentiment.

## Key Non-consensus Insights

**Physics-limited moat, not capacity-limited.** Street modeling treats Vertiv as a capacity-constrained manufacturer riding AI capex, where incremental competitors (Schneider, Eaton, CoolIT, Delta, hyperscaler insourcing) gradually erode share as they add lines. This frames it as a commodity-industrial cycle. The reality at >100kW/rack (the density NVIDIA Blackwell and successors demand) is that air cooling hits thermodynamic limits and liquid cooling becomes a co-engineered system: manifold topology, coolant chemistry, secondary-side plumbing, leak detection, CDU (coolant distribution unit) sizing. Vertiv's decade-long NVIDIA/Intel collaboration has generated integration IP that is not documented in spec sheets. Competitors can buy manufacturing capacity in 12-18 months; they cannot buy a design history with the reference-platform vendor. This is closer to an ASML-TSMC dynamic than a Carrier-Trane dynamic.

**OCP standards authorship is a structural asset the market treats as marketing.** Vertiv co-authored the Open Compute Project DC Power Shelf v3 specification and immersion cooling guidelines with Meta, and sits on OCP committees setting 2026-2028 standards. This is underwritten as a logo-slide partnership. In practice, standards authors know the spec evolution 12-18 months before the market, design products against the draft rather than reverse-engineering the final, and are first-preferred by hyperscalers running procurement against those standards. The embedded information asymmetry compounds with each OCP release and is invisible in revenue composition until two years later when RFPs ask for products meeting specs only standards authors anticipated.

**Backlog duration is being underpriced as demand volume.** Consensus reads the $15B backlog as near-term revenue visibility: at ~$13.5B 2026 guide, backlog covers roughly 13-14 months of revenue. The non-obvious read is that orders in Q4 2025 surged 252% year-over-year because hyperscalers are locking delivery slots 18-30 months out, not because near-term demand stepped up. If correct, book-to-bill of 2.9x is a multi-year demand normalization, not a spike. Cycle-bear narratives that anchor on "AI capex will peak in 2027" underweight that multi-year hyperscaler POs are signed with delivery curves that span 2026-2028. Backlog cancellation rates during 2000-2001 telecom bust were 30-40%; hyperscaler POs today are signed by Meta, Microsoft, Google with balance-sheet backing that makes cancellation economically harder.

**Margin expansion hits a hyperscaler-negotiation ceiling around 23-25%, not 30%.** Consensus models 22-23% operating margin in 2026 stepping to 25%+ through mix shift and scale leverage. The bear case insight: as hyperscaler share of backlog rises (currently ~65-70%), scale purchasing negotiates margins down faster than operational leverage adds them. Vertiv's 2026 guide at 22-23% op margin is already at a historical ceiling for capital-goods companies selling to three oligopsony buyers (Microsoft, Google, Amazon/Meta as a fourth). Margin expansion narratives extrapolating industrial-peer operating leverage ignore the customer concentration. Terminal operating margin likely 23-25%, not 28-30%, compressing the NPV of growth by ~15-20% in bull scenarios.

**The real chokepoint is grid interconnect, and Vertiv benefits regardless of direction.** Current bear case focuses on AI capex slowdown; actual capex constraint through 2028 is U.S. grid interconnect (PJM queue >200GW, 3-5 year timelines) and power availability, not chip supply or data center construction. This creates dispersed deployment (smaller sites near stranded generation, modular/prefab buildouts, liquid cooling everywhere for density): exactly Vertiv's 1MW+/day prefabricated offering. The chokepoint is bullish for Vertiv even in scenarios where total AI capex disappoints expectations, because density per site must rise to compensate for inability to scale square footage. Consensus treats "AI capex" as the input variable; grid capacity is the actual binding constraint and is already Vertiv-favorable. **Caution (per [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]):** the source corroborates the physical grid bottleneck but not the "benefits regardless of direction" leap: flexible/interruptible load, fixed-network-cost sharing, and nodal price effects can redistribute the constraint (siting, demand-response, monetizing curtailability) rather than uniformly forcing more Vertiv content per site. The "regardless of direction" claim holds for the physical-scarcity leg, not for guaranteed backlog conversion or realized margin; separate equipment scarcity from supplier-specific pricing power (the source carries no evidence on Vertiv share, OCP advantage, or order conversion).

**Power+cooling vertical integration premium is the binding margin driver, not a product-breadth slogan.** Street models Vertiv as a portfolio of independent product lines summing to revenue; the reality is ~35-40% of FY26E revenue uplift over 2024 baseline traces to bundled / integrated revenue (360AI + SmartMod + MegaMod prefab) rather than line-item growth. Integrated bundles command 8-15% pricing premium because at 100-300 kW/rack the thermal-power coupling is tight enough that single-vendor systems certify joint failure modes (CDU pump current ↔ UPS load-shedding, 800VDC ground-fault ↔ cooling pressure interlock) that multi-vendor stacks force the customer or a third-party SI to certify themselves. The SI charges 8-15% margin and adds 6-12 months of deployment time. Schneider's $850M Motivair acquisition (Feb 2025) and Eaton's $9.5B Boyd acquisition (April 2026) are the M&A validation: if integration weren't structurally premium-priced, both diversified industrials would have competed organically on price-per-product against Vertiv rather than paying 6-9x revenue scarcity multiples for thermal-IP catch-up. Only Vertiv has organically scaled integration today (Schneider catches up 2027 post-Motivair; Eaton 2028 post-Boyd integration), and the moat re-prices upward each NVIDIA generation that demands tighter co-engineering: Vera Rubin (300+ kW/rack, 2H 2026) and Rubin Ultra (600 kW/rack, 2H 2027) extend the lead. Counter-pressure: Meta's OCP disaggregation push (OAI System Liquid Cooling Guidelines codify modular procurement) is the explicit lever to break integration lock-in; if hyperscalers collectively re-disaggregate post-2028, integration premium compresses from ~20% to ~5-10%. Watch OCP 2027-2028 RFPs for "integrated bundle" vs "best-of-breed disaggregated" hyperscaler procurement language shift.

## Outstanding Questions

**What is the true hyperscaler revenue concentration, and how does pricing behave as that concentration rises?** Vertiv does not disclose customer concentration at the segment level. Industry estimates put top-5 hyperscaler share at 60-70% of data center cooling & power revenue, up from ~40% in 2023. If Microsoft alone is >15% of revenue, the negotiating asymmetry in 2026-2027 contract renewals could compress margins even as volumes rise. A single 10-Q disclosure of customer concentration would move the thesis materially. Need to monitor: segment commentary on earnings calls, especially any language around "strategic customer partnerships" (euphemism for margin concessions). **Partially answered 2026-04-26** (cf. §Industry Context → Customer channel mix): hyperscaler share triangulates to ~60-65% FY26E with ~80% NVIDIA-linked within the channel; pricing-power asymmetry is by SKU not by customer (commodity SKUs -5-15% vs colo, differentiated SKUs +premium); blended hyperscaler gross margin ~35%, parity with colo. Per-customer concentration (single-customer >15%?) and forward 2027-2028 renewal-cycle margin trajectory as hyperscaler share rises 60-65% → 68-72% remain unresolved.

**Does the $15B backlog have cancellation clauses meaningful enough to create a cliff risk if hyperscaler capex disappoints in 2027?** Vertiv has not publicly disclosed cancellation terms. Management has been asked on earnings calls and given non-answers. Historical precedent from telecom equipment (Nortel, Lucent 2000-2002) shows 30-40% backlog evaporation is possible if demand assumptions reverse. Hyperscaler balance sheets make this less likely than the telecom episode, but the question is unresolved and would determine downside in a capex-peak scenario. Resolution: likely through a recession or capex slowdown that tests it; not answerable until then.

**Can Vertiv's liquid cooling IP lead survive a hyperscaler insourcing push?** Meta, Google, and Microsoft all have internal cooling teams and are increasingly specifying custom solutions. Today they buy Vertiv for speed-to-deploy (1MW+/day); the open question is whether they buy for speed OR for irreplaceable IP. If it's just speed, insourcing scales with hyperscaler cooling headcount and compresses Vertiv's share from ~35% to 20-25% over 3-5 years. If it's IP (specifically the NVIDIA co-design loop), insourcing is harder because hyperscalers don't have that direct integration. The answer lies in who writes the next OCP liquid cooling standard for post-Blackwell density classes: Vertiv, or a hyperscaler cooling team.

**How sustainable is the 2.9x book-to-bill as an industry norm, versus a 12-month pull-forward artifact?** Orders surging 252% in Q4 2025 alone is the largest single-quarter jump in Vertiv's history. Two readings: (a) structural demand normalization to multi-year planning, or (b) customers racing to lock delivery slots before competitors, creating 2027-2028 air pocket when slots already filled. Historical capital goods precedent (semi equipment 2022-2023) shows pulled-forward orders can reverse hard. Need: Q2-Q3 2026 order growth rate as the first honest signal. If 252% decelerates to 50-80% growth, that's healthy; if orders turn negative YoY, the pull-forward thesis is confirmed.

**What is the operating leverage left in the business, and does the 2026 guide already capture most of it?** Guided 2026 op margin of 22-23% is up from ~20% in 2025 and ~17% in 2024. Management language suggests room for further expansion via mix shift to higher-margin liquid cooling and prefab modules. Skeptical read: 22-23% already incorporates the easy mix shift, and further expansion requires SG&A leverage against rapidly rising R&D spend as NVIDIA's roadmap demands co-investment. If R&D runs faster than revenue in 2027-2028, op margin could plateau or compress even as revenue grows.

**Is there a credible threat from Chinese competitors (Huawei, Sugon) outside Five Eyes markets, and does that cap international TAM?** Huawei already dominates Chinese data center cooling and has won deals in Middle East (Saudi, UAE), Southeast Asia, and parts of Africa. Sanctions limit Huawei from U.S./Europe, but unchain it in the Global South where AI data center buildout is just starting. Vertiv's international revenue is ~40% today; if Huawei captures 50%+ of Global South deployments through 2028-2030, international revenue growth caps out faster than consensus assumes. Need: segmented international growth commentary, particularly Middle East and Asia-Pacific ex-China.

**What happens to Vertiv's NVIDIA co-design relationship if NVIDIA begins vertical integration of thermal management?** NVIDIA has hired cooling engineers and filed patents in liquid cooling architectures. Current posture is collaborative, but NVIDIA's DGX systems increasingly ship with integrated thermal solutions. If NVIDIA acquires or builds an internal cooling capability by 2028, Vertiv's most important IP moat contracts. The offsetting force is NVIDIA's strategic preference for ecosystem partners over in-house, and the engineering cost of operating a cooling division. Resolution: watch NVIDIA acquisitions and hiring in cooling engineering, plus CUDA/DGX thermal integration announcements at GTC 2026-2027.

## Business Model & Product Description

Vertiv sells capital goods that sit between the utility grid and the data center rack: power transformers, UPS systems, battery backup, switchgear, air and liquid cooling systems, CDUs, rack PDUs, and DCIM (data center infrastructure management) software. The closest analogy is ASML + TSMC for data centers: ASML-like in that Vertiv sells complex capital equipment with long design-in cycles and high switching costs; TSMC-like in that the equipment is only deployed by a handful of massive customers whose roadmaps dictate Vertiv's product pipeline. Unlike either, Vertiv's product is a system integration discipline: the value is less in any single box than in the thermal + power + software stack working together at scale.

**Revenue segmentation (FY2025 estimate)**:

| Segment | % Revenue | Growth | Notes |
|---------|-----------|--------|-------|
| Americas | ~60% | +35% | Hyperscaler-driven; liquid cooling + prefab modules inflecting |
| APAC | ~20% | +15% | Growth capped by Huawei in China; AUS/JPN/IND expanding |
| EMEA | ~20% | +12% | Regulatory + grid constraints; UK/Ireland/Nordics datacenters leading |
| **Product mix** | | | |
| Thermal Management | ~35% | +40% | Liquid cooling fastest; transitioning from air to liquid |
| Critical Power | ~40% | +25% | UPS, switchgear, battery: AI density drives upgrades |
| Integrated Solutions | ~15% | +50% | Prefab modular DC (1MW+/day): strategic margin driver |
| Services & Software | ~10% | +20% | Recurring; DCIM + maintenance contracts |

**Flagship products**:
- **Vertiv 360AI**: reference architecture for >100kW/rack liquid-cooled AI deployments, co-engineered with NVIDIA. Integrates CDUs, manifolds, rack-level cooling, and DCIM in a single specified bundle. Competitive differentiation is the NVIDIA validation, not the parts list.
- **Liebert XDU/XD Series**: CDUs for direct-to-chip liquid cooling. Market-leading thermal capacity per footprint; Meta OCP-spec-authoring partner.
- **Vertiv Trinergy / EXL / APM UPS**: three-phase uninterruptible power at 1kW-5MW. Critical for AI where a millisecond power interruption kills a training run worth $100M+.
- **Prefabricated Modular Solutions (SmartMod)**: factory-built data center modules deployable at 1MW+/day. 85% faster than stick-built, critical for hyperscaler expansion at grid-constrained sites.

**Unit economics**: Gross margin ~36-37%, operating margin ~22-23% (2026 guide), ~15-16% net margin. FCF conversion ~85-90% of net income in steady state, currently lower (~70-75%) due to working capital build against backlog delivery. Working capital intensity rises with backlog: each $1B of backlog absorbs ~$150M of working capital through inventory and receivables buildup.

**Moat summary**:
1. Decade-long NVIDIA/Intel co-design relationships (standards-insider)
2. OCP committee authorship on liquid cooling + DC power with Meta
3. 23 manufacturing facilities across 40+ countries (scale + local delivery)
4. 31,000 employees, 60%+ with direct data center domain experience
5. 1MW+/day prefabricated deployment capability (speed moat at grid-constrained sites)
6. Regulatory/certification barriers (UL, CE, regional data center codes)

## Industry Context

**Value chain position**: Vertiv sits between the utility/grid (upstream) and the NVIDIA/AMD/Intel silicon (downstream), the "plumbing" layer. Upstream leverage is weak (utilities are monopoly providers, grid constraints bind); downstream leverage is strong because the chips require specific thermal envelopes and Vertiv's products are validated to match. Competitors positioned higher in the stack (direct NVIDIA partners) have similar leverage; those lower (generic HVAC) have almost none. Vertiv's seat is between these: specialized enough to benefit from silicon roadmaps, diversified enough to serve the full power+cooling stack.

**Competitive landscape**:

| Player | Positioning | AI Data Center Exposure | Threat to Vertiv |
|--------|-------------|-------------------------|------------------|
| **Schneider Electric** | Generalist industrial automation + power | ~20% of revenue | High: broader scope, deeper services, EcoStruxure platform |
| **Eaton** | Power management (UPS, switchgear) | ~15% | Medium: power-focused, weak in thermal |
| **Huawei** | Integrated telecom/DC | ~25-30% in China, ~10% Middle East | Regional: locked out of U.S./Europe |
| **Delta Electronics** | Power electronics, cooling components | ~25% | Low-medium: component supplier, less system integration |
| **Carrier / Trane / JCI** | HVAC generalists | <10% each | Low: lack data-center specialization |
| **CoolIT Systems** | Pure-play liquid cooling | ~90% | Medium: small scale, IP-rich, acquisition target |
| **Munters** | Air cooling, indirect evap | ~30% | Low: air cooling is declining share of market |
| **Hyperscaler insourcing** (Meta, Google, Microsoft) | In-house cooling teams | n/a | Structural: rising slowly, not overnight |

**Market share dynamics**: In high-density (>50kW/rack) liquid cooling, Vertiv holds ~35-40% share, up from ~25% in 2023. Schneider and Eaton combined share is ~25-30%. CoolIT, Delta, and specialist liquid cooling vendors take the balance. Share gains have come from (a) NVIDIA reference design wins, (b) OCP spec authorship driving hyperscaler preference, (c) 1MW/day prefab speed advantage at grid-constrained sites. Share losses have come from price-sensitive colocation deployments where generic solutions suffice.

**Pricing power trajectory**: Historically, Vertiv had limited pricing power (industrial capital goods with 3-4 competing bidders per RFP). AI-era pricing power has risen because (a) time-to-deploy premium at grid-constrained sites, (b) thermal performance validated against specific silicon, (c) system integration reduces customer risk. Forward pricing power depends on whether hyperscaler concentration (currently 60-70% of revenue) compresses margins as top customers negotiate enterprise-wide agreements. Base case: pricing power declines slightly from 2025 peak but stays structurally above pre-AI-era levels.

**Structural forces reshaping industry**:
1. **Grid interconnect constraints** (PJM queue 200+GW, 3-5yr timelines) pushing density up per site
2. **Liquid cooling transition** from optional to mandatory above 50kW/rack
3. **Hyperscaler capex oligopsony** (MSFT, GOOG, AMZN, META) setting terms
4. **Modular/prefab deployment** replacing stick-built for speed. SemiAnalysis's LEGO-datacenter map ([[Research/2026-07-29 - LEGO Modular Datacenter Construction - deep-dive]]) relocates the scarce slot from electricians to factory throughput + heavy-haul + L5 IST: OneCore content/MW cited $3.5M→$7M, sold-out factory slots, DSX/BMarko/Air twins as the attach stack. Consensus underwriting $15B backlog still misses whether Vertiv captures the factory-slot rent or just rides operator prefab.
5. **AI silicon roadmap acceleration** (NVIDIA generational cadence compressed to 12 months) forcing faster co-design cycles
6. **Geopolitical bifurcation** (Huawei/Sugon in China + Global South, Vertiv/Schneider/Eaton in Five Eyes)

**Customer channel mix (FY26E, vs. FY22 baseline)**: ~60-65% hyperscaler (MSFT/AMZN/GOOG/META + ORCL; ~80% NVIDIA-linked within channel; 33-37% GM on liquid+prefab, 28-32% on commodity UPS/switchgear), 8-12% neocloud (CoreWeave/Lambda/Crusoe/Nebius; ~95% NVIDIA-linked; 38-42% GM), 15-18% colocation (Equinix/Digital Realty/QTS/NTT/Stack; 30-40% NVIDIA-linked; 35-37% GM on liquid, 33-35% on power), 10-15% traditional enterprise (banks/CSPs/government/healthcare; <10% NVIDIA-linked; 38-40% GM). Maps to ~55-60% AI/NVIDIA-density / ~25-30% AI-adjacent dual-use / ~15-20% legacy precision-air + standard UPS, vs. approximately 25% / 40% / 35% in 2022 (AI segment quadrupled in three years; legacy held flat in absolute dollars). **Pricing-power asymmetry is by SKU, not by customer**: hyperscalers extract 5-15% lower per-kW pricing on commodity SKUs (rack PDUs, generic 3-phase UPS, basic CRAC) but pay premium on differentiated SKUs (liquid CDUs, prefab modular, 360AI bundles, 800VDC roadmap) where validation premium dominates. Blended hyperscaler gross margin ~35%, parity with colo. Forward risk: hyperscaler share rising to 68-72% by 2028 compresses blended GM ~100-150bp; mitigant is 800VDC + Rubin Ultra pulling integration content per GW from ~$2.0B to ~$3.0B (40% absolute gross-profit-per-GW growth even at 100bp margin compression). Source: [[Sectors/Data Center Power & Cooling]] → §Competitive dynamics → Customer mix economics by channel.

**800VDC architecture transition, competitive set compression (2026-2028)**: NVIDIA's March 2026 reference architecture names 30 ecosystem partners; the credible Tier 1 system-vendor set compresses to ~6 (Vertiv lead, Schneider, Eaton, Delta as component supplier, plus Asian Tier 2 outside Five Eyes). Stripped-out by capability gap: HVAC generalists (Carrier/Trane/JCI/Munters: no power-electronics franchise, ~$2-3B annual TAM forfeited to integrated vendors over 2027-2030), ABB (surprising absentee from NVIDIA partner list: risks share loss in DC switchgear above 1 MW rack unless joins ecosystem), mid-tier UPS specialists, immersion-pure-plays. Vertiv addressable share in >100 kW/rack 800VDC RFPs rises from ~35% (today's liquid cooling baseline) toward 40-45% in 2027-2028 as bidder count per RFP compresses 4-5 → 3-4. Vertiv 800VDC portfolio releases 2H 2026, ahead of Vera Rubin Ultra 2H 2027: first-mover lock-in for 2028-2030 hyperscaler specs. **Execution risk** (the actual 2027 bear case, not "AI capex peak"): early SiC inverter ramp issues 2021-2022 are precedent for product-transition reliability stumbles; if Vertiv's 800VDC launch misses field-reliability bar, share losses to Schneider or Eaton are plausible during 2027-2028 RFPs. Source: [[Sectors/Data Center Power & Cooling]] → §Macro shifts #4. Full architecture roadmap (Kyber row-rectified vs OCP Mt. Diablo sidecar), six-layer value chain map, and adoption forecast (10-15% of new AI racks 2027 → 65-75% by 2032) in [[Macro & Technology/800VDC Adoption]]: the 2H 2026 Vertiv portfolio launch sits at the early-adopter inflection point of the forecast S-curve, ahead of Rubin Ultra volume shipments.

## Key Metrics

**9 December review.** [VRT price history](https://finance.yahoo.com/quote/VRT/history/): USD 178.85 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/VRT/financials/), twelve months to 2026-09-30: operating revenue USD 13.1bn, operating income USD 2.67bn (20.4% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/VRT/cash-flow/) was USD 3.14bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$71.3B | At $258.73 (Apr 2026), 52wk range $59.34-$312.46 |
| Stock Performance | +336% TTM, +59.7% YTD | Down 17% from ATH of $312.46 (Apr 14, 2026) |
| P/E on FY26 guidance | ~28.4× GAAP / 25.0× adjusted | $178.85 close / $6.29 GAAP or $7.15 adjusted midpoint; historical sales multiples below use earlier capital structures. |
| P/E (2026E) | ~43x | On $6.02 midpoint adj EPS guide |
| Revenue Growth (2026 guide) | 27-29% organic | Total ~22-24% (FX drag); 2025 was ~19% |
| Gross Margin | ~38.1% | Stable; liquid cooling mix-accretive |
| Operating Margin (2026 guide) | 22.0-23.0% | Up from ~20% in 2025, ~17% in 2024 |
| FCF Yield | ~4.4% | ~$3.1B FCF implied by the 4.0% yield on the $78.0B cap (the earlier ~$2.1B figure was struck against the $117.6B cap); working capital drag from backlog |
| Backlog | $15.0B | +109% YoY; book-to-bill ~2.9x Q4 |
| Organic Order Growth (Q4 2025) | +252% YoY | Largest single quarter in company history |
| Adjusted EPS (2026 guide) | $5.97-$6.07 | +42-45% YoY |
| Analyst Consensus | Buy (22 of 26) | Zero sells; PT median $271-280; range $155-$370 |
| Sector | Semiconductors (AI infra cross-coverage) | Sector note Watchlist entry pre-dates thesis |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (liquid cooling / 800VDC / prefab / NVIDIA co-design feed); Gate 2 fails after the AI-infra re-rate (~43× 2026E / ~49× NTM vs Schneider ~30×) because the pipeline is already in the multiple. Grade on physics-moat and cycle timing. [MC-2] Apr 24 2026 DEF 14A: Albertazzi FY25 SCT $18.3M (VIP $4.0M on AOP+Adj FCF at 135% corporate, options $13.04M; no ROIC); 2022 SPA 120/160/220% of AOP 2023–25; 2026 SPA EPS $6.25/$8.15/$10.55 cliff-vest Jan 1 2030; 166,101 common (0.043%) plus 1.46M near-term options; Jun 17 2026 say-on-pay 88.4%; Form 4s are grants, not clustered buys. [MC-6] Platinum bought ENP Dec 2016, sold last shares Feb 27 2024; Kotzubei and Louie remain NYSE-"independent" with options-only: the PE firing is finished. Albertazzi is a 1998 Emerson lifer (CEO Jan 1 2023), not a founder; Cote/VOS is Honeywell harvest, not mission-funded on-edge [MC-4]. [MC-7] ~34,000 employees YE2025 (31k/27k prior; ~41% manufacturing): product/functional industrial org, ~7× the 5,000 matrix heuristic. §4: Fallon retired as CFO Nov 9 2025; Chamberlin (Wabtec/GE) Nov 10; Armul (2009 intern) CPTO Jan 1 2026. VIP 135% and SPA 220% postdate the run. [MC-6]/[G-10] not beaten: a 34k-person PE-exit industrial converting NVIDIA-roadmap demand is the existing mine. Swing: clustered CEO open-market buys, or a multiple reset that reopens Gate 2.

## Bull Case

Customers can pay an integrator for accepting responsibility for power and cooling together where a failed commissioning date delays revenue on the entire site. Compare service attachment, installed-system reliability and gross profit as the same campus adds a second hall.

Liquid cooling IP moat compounds faster than insourcing can catch up. AI capex cycle extends through 2028-2029 (not peaking 2026-2027 as some fear) as inference workloads join training in driving density. Vertiv retains >35% liquid cooling share through 2028, with hyperscaler concentration growing volume without proportionally compressing margins because of the integration moat. Revenue compounds at 25%+ through 2028, reaching $22-25B. Operating margin expands to 24-25% as liquid cooling + prefab mix hits 50%+ of revenue. Adjusted EPS reaches $10-11 by 2028, translating to $300-$350 stock price at 30-35x (35% upside from $258). Bull case requires: (a) no hyperscaler insourcing breakthrough, (b) AI capex cycle extension beyond 2027, (c) NVIDIA roadmap maintains Blackwell-class density and beyond. Valuation framework: 30-35x on 2028 EPS of $10, discounted two years at 10% = $270-310.

## Bear Case

A standard interface makes it easier to qualify competing components; a sidecar that converts existing AC does not contain the equipment stack of a native 800VDC hall. Counting both orders at a native-hall content assumption would overstate the economic benefit to Vertiv even if overall deployments meet forecasts.

AI capex peaks 2H 2026 as hyperscaler ROI concerns surface (training returns diminishing, inference economics harsher than expected). $15B backlog delivers through 2027 but orders fall 40-60% in 2027, creating 2028 revenue decline of 15-25%. Multiple compresses from 43x forward EPS to 20-25x as growth reverses. Meanwhile, margin compression hits: top-3 hyperscaler customers (now >50% of revenue) renegotiate terms in 2027 contract cycle, pushing op margin to 19-20%. 2028 EPS reaches only $5.50-6.50 vs current $6.02 guide: flat to slightly up. Multiple at 22x = $120-140 stock (40-50% downside from $258). Bear case triggers: (a) two consecutive quarters of order decline, (b) hyperscaler capex guidance cut by 15%+ for forward year, (c) margin compression below 21% with explicit customer-mix rationale. Put adversarially, Vertiv looks like Cisco/Juniper in 1999: best-positioned beneficiary of an unstoppable infrastructure buildout, until the buildout stops.

## Catalysts

Reconcile Q4 orders with shipped sales, cancellations, project acceptance and working capital. Check exposure to operator financing and deferred halls rather than using aggregate hyperscaler capex as a substitute for Vertiv’s product mix.

### Earlier catalyst calendar (past dates retained as forecast history)

- **Q1 2026 earnings (late April 2026):** first read on whether Q4 2025 order surge is durable; guide is $2.5-2.7B revenue, $0.95-1.01 EPS. Organic order growth rate (vs. 252% prior quarter) is the key tell.
- **NVIDIA GTC 2026 / Blackwell Ultra availability (mid-2026):** new thermal envelopes released; Vertiv reference designs against Blackwell Ultra establish 2027-2028 product positioning.
- **OCP Summit 2026 (October):** next-generation liquid cooling standards published; Vertiv committee authorship maps to 2027-2028 product pipeline visibility.
- **Q2 2026 earnings (July 2026):** critical order-growth read; 252% Q4 decelerating to 50-80% would be healthy normalization, negative YoY orders would confirm pull-forward bear case.
- **Hyperscaler FY2027 capex guides (Oct-Dec 2026):** MSFT, GOOG, AMZN, META will signal 2027 capex; directional tell on Vertiv's 2027-2028 revenue trajectory.
- **Potential Huawei geopolitical expansion (ongoing):** Saudi/UAE hyperscale contracts, India data center buildouts; Vertiv market share in these regions reads as canary for Global South TAM.
- **FED rate cycle / industrial capex recession signals (2026-2027):** broader capital goods cycle matters because hyperscaler capex, while structural, correlates with overall corporate willingness to commit multi-year capex.
- **AI chip supply constraints resolving (2026-2027):** if NVIDIA supply finally catches demand, pace of deployment (Vertiv's revenue) could accelerate; if demand rolls over first, bear case activates.

## Risks

**Thesis risks (investment case is wrong):**
1. **Hyperscaler insourcing accelerates faster than expected**, eroding Vertiv's cooling IP moat. Meta, Google, Microsoft all have internal cooling teams; if one of them publishes a proprietary liquid cooling reference that bypasses Vertiv, share loss accelerates from gradual to step-function.
2. **NVIDIA vertical integration into thermal management** (via acquisition or internal build) compresses the co-design moat. NVIDIA has patents and hiring in cooling; if DGX systems ship with NVIDIA-branded thermal solutions by 2027, Vertiv's most defensible relationship is contractualized down.
3. **Liquid cooling standardization commoditizes the advantage**. If OCP specs become detailed enough that any Tier 2 manufacturer can produce spec-compliant CDUs, Vertiv's integration lead narrows to manufacturing-only, which is capacity-catchable in 18-24 months.
4. **Geopolitical bifurcation caps international growth**. Huawei's Global South expansion could cap Vertiv's international revenue growth by 2027-2028, reducing the multi-year revenue runway.

**Position risks (thesis is right but stock goes down anyway):**
1. **AI capex cycle peak sentiment reverses the multiple** before fundamentals confirm. Stock trades on narrative; if "AI bubble" becomes consensus framing in 2026-2027, multiple compression can happen 6-12 months before earnings actually disappoint. Down 30-40% on sentiment even with earnings meeting guide.
2. **Working capital drag from $15B backlog** compresses FCF conversion below 70%, creating near-term "growth without cash" concerns that cap multiple expansion even as revenue grows.
3. **Index-weight concentration.** As Vertiv has entered S&P 500 and is now a large-cap AI infra name, passive flows amplify both up and down moves. A generalized "AI sell-off" hits Vertiv harder than fundamentals justify.
4. **Insider selling / secondary offerings.** Platinum Equity's prior ownership legacy and management equity compensation create overhang; large sales could trigger price dislocation even on good results.
5. **Supply chain shock** (semiconductor or rare earth component) disrupting CDU/power module production, delaying backlog conversion and triggering guide reduction.
- **Chip-level interface substitution in small rooms (added 2026-12-09):** Akash Systems claims diamond thermal interfaces let small inference rooms run at 120°F with capped fans and no liquid plumbing. Heat still has to be rejected and Akash also sells into liquid-cooled stacks, so the hyperscale read is complementary; substitution pressure is confined to small enterprise and on-premise rooms, and the evidence is self-reported by a private vendor. If the interface layer proves valuable, Nvidia, TSMC packaging or OEMs absorbing the spec is the CLOSE-trigger logic one layer closer to the die. [1×: vendor founder, via [[Research/2026-12-08 - NVDA AMD VRT 000660 NBIS SPCX - Semi Doped Why Akash Systems Uses Diamonds to Cool GPUs - video-transcript]]]

## Conviction Triggers

Q3 order growth does not retrospectively satisfy a Q2 HIGH test requiring cooling share and hyperscaler guidance as well as orders. It does contradict a two-quarter negative-order sequence ending in Q3. Neither a competing prototype nor an architecture announcement alone proves a co-design moat has been eliminated.

→ **HIGH if**: Q2 2026 organic orders grow >50% YoY AND Q2 liquid cooling share metric (disclosed or inferred from commentary) holds above 35% AND hyperscaler capex guides for FY2027 raise by 10%+ vs. FY2026 run-rate. This combination confirms demand durability + moat durability + cycle extension.

→ **LOW if**: Two consecutive quarters (any Q2-Q4 2026) show organic orders negative YoY OR operating margin drops below 21% with explicit "customer mix" commentary OR hyperscaler (Meta/Google/Microsoft) announces proprietary liquid cooling reference architecture in competition with Vertiv 360AI. Any of these signals a structural break in the thesis.

→ **CLOSE if**: NVIDIA acquires a liquid cooling company OR announces DGX-integrated thermal management for post-Blackwell systems, eliminating the co-design moat. Alternative trigger: AI capex guides from top-3 hyperscalers collectively cut by >15% for FY2027 relative to FY2026 (indicating a genuine cycle peak, not a pause). Stock would likely be down 40%+ before these trigger cleanly, but the analytical case breaks regardless of price action.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-10 batch-4 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (expectations) · [[Industry - Semiconductors]] (#2, #8, #19) · [[Lens - Value Layer Monopoly]] (interface/standard control) · [[Lens - Management and Culture]] (optionality-capture; 2026-08-20 backfill)
- **Triggers + evidence status:** hypotheses tested, not verdicts:
	- The trigger instrumentation is broken, the single most thesis-relevant change: Vertiv stopped disclosing quarterly orders/book-to-bill at Q1 2026 ("to limit volatility"); both the HIGH and LOW triggers key off metrics the company no longer reports. Per #19, disclosure withdrawal is itself a signal (accelerating metrics rarely get hidden), and the one visible datapoint cuts bearish: backlog $12.45B at Mar 31 vs $15.0B at Dec 31, a sequential decline implying Q1 book-to-bill possibly <1 (vs 2.9x Q4), though a definitional discrepancy (call language "over $15B") needs a 10-Q read before writing it in. The triggers need re-instrumenting now (proxies: 10-Q RPO, hyperscaler capex, Eaton/Schneider orders, which still disclose).
	- Insight #2 (OCP standards authorship): the thesis's own diagnostic tipped against it. Outstanding Q #3 asked "who writes the next OCP liquid-cooling standard"; the answer arrived: Google (Project Deschutes CDU spec), with Boyd/CoolerMaster/Delta/Nidec/nVent AND Vertiv all shipping compliant units. Standardization-commoditizes-the-CDU (Risk #3) is the live path, not insourcing. Corroborating: third-party CDU share data puts Vertiv at ~11.3%, irreconcilable with the thesis's "35–40% high-density share" without a market-definition audit.
	- Insight #6 (vendor compression to ~6 Tier-1s), partially refuted: NVIDIA's 800VDC ecosystem now lists NINE power partners (ABB, the thesis's "surprising absentee", plus GE Vernova, Siemens, Hitachi, Mitsubishi in); the set widened. Eaton closed Boyd Thermal ($9.5B) two years ahead of the thesis's "catches up 2028"; Schneider+Motivair shipped a joint portfolio. Vertiv's counter, Strategic Thermal Labs (cold plates, into the chip) + PurgeRite (coolant services), is a real chip-to-grid+services stack the competitors lack.
	- #8 Kyber slip = the 800VDC timing risk, net survivable: Rubin Ultra/Kyber reportedly to 2028 (NVIDIA denies), pushing the 800VDC volume inflection ~12 months, but VR200 NVL72 (2H26, fanless, 100% liquid, ~2x coolant flow) ships undelayed and fills the same power envelopes with current Vertiv product; VRT rose +5.8% the day the Kyber news broke. New sovereign demand leg: **South Korea $576B+ AI buildout** (VRT +9%, Jun 29), also why VRT held up through the July rout (+5.7% 1W): it trades as a shortage-beneficiary/high-beta AI proxy.
	- Insight #4 (margin ceiling 23–25%): management now guides above it. FY26 adj OM raised to 22.8–23.8% and investor-conference long-term targets (two conflicting reported versions, 25% by 2029 or 27%+ by 2030; pull the deck) exceed the thesis's hyperscaler-negotiation ceiling. A falsifiable divergence in the thesis's favor to resolve: either the ceiling insight is wrong, or management is over-promising at cycle peak.
	- Fundamentals: Q1 beat-and-raise (sales +30%, adj EPS +83%, FY raised to $13.5–14.0B), EMEA -29% organic air pocket, price/cost positive incl. tariffs. Thesis Key Metrics stale.
	- Management & Culture [MC-1] · optionality gates: Gate 1 passes (liquid cooling/800VDC/prefab/NVIDIA co-design feed); Gate 2 fails: AI-infra re-rate already prices the pipeline at ~43× 2026E / ~49× NTM.
	- Management & Culture [MC-2] · incentive duration: 2026 DEF 14A: VIP AOP+FCF (no ROIC), LTI options, 2026 SPA on EPS $6.25/$8.15/$10.55; CEO 166k common (0.043%); Form 4s are grants not clustered buys.
	- Management & Culture [MC-4] · PE firing vs mission: Platinum exit Feb 2024 complete; Albertazzi 1998 Emerson lifer + Cote/VOS Honeywell harvest, not mission-funded on-edge.
	- Management & Culture [MC-6] · bureaucratic entropy: 27k→34k headcount 2023–25; PE firing already done; 34k industrial is the entropy attractor, not an outlier fighter.
	- Management & Culture [MC-7] · product vs matrix: product/functional org at ~34,000 (~41% manufacturing), ~7× the 5,000 matrix heuristic.
- **Disconfirming check** (evidence-updated): the thesis's physics-moat framing survives, but its two structural-differentiation insights (#2 standards, #6 compression) both took direct evidential hits while the multiple sits at 49x NTM vs Schneider ~30x / Eaton ~33x: the premium now rests mostly on pure-play scarcity + the backlog whose growth is no longer observable. Single falsifiers, dated: **Jul 29 Q2 print**, first quarter under the new disclosure regime (watch RPO in the 10-Q, EMEA "coiled spring," organic decel to 20–24% guided); hyperscaler FY27 capex guides (Oct–Dec, the CLOSE trigger's real test); Meta Compute pressure on the neocloud channel (8–12% of revenue at 38–42% GM). Base rate: infrastructure suppliers that stop disclosing orders at the top of a capex cycle underperform the next 12 months more often than not, the disconfirming datapoint the tape hasn't priced. [MC-6]/[G-10] on the org: a PE-exit 34k-person industrial converting a priced NVIDIA roadmap is existing-mine harvest; the new-venture destruction base rate is not beaten because the optionalities the market is paying ~49× for already sit in the backlog, not in unpriced pipeline.

## Related Research

- [[Research/2025-04-28 - VRT - Vertiv Role in Data Center Infrastructure.md]]: 322-line deep dive covering business history (Liebert 1946 → Emerson 1987 → Platinum/Vertiv rebrand 2016 → IPO 2020), competitive moat analysis, AI-era positioning
- [[Research/2025-04-29 - META VRT - Open Compute Project and Vertiv Collaboration.md]]: OCP DC Power Shelf v3, immersion cooling guidelines co-authorship, committee participation
- [[Research/2025-07-15 - Data Center Liquid Cooling.md]]: Industry-wide liquid cooling transition, Vertiv/NVIDIA deployments showing 10-15% PUE improvement, ORC waste heat recovery
- [[Sectors/Data Center Power & Cooling]]: Sector note where VRT is the sole Active Thesis; covers liquid cooling transition, OCP standards authorship, 800VDC architecture, hyperscaler oligopsony dynamics
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]: nodal/LMP power-market framework; corroborates grid/turbine scarcity directionally but cautions against equating equipment scarcity with vendor pricing power (§Non-consensus #5 caution)
- [[Theses/NVDA - Nvidia]]: NVIDIA thesis references Vertiv as reference-design cooling partner
- [[Theses/META - Meta.md]]: Meta thesis references OCP collaboration with Vertiv
- [[Research/2026-08-13 - BE VRT - US Grid Constraints 40GW BTM Datacenter 2028 - deep-dive]]
- [[Research/2026-08-13 - Datacenter Capacity Cancellation Myth - deep-dive]]
- [[Research/2026-07-17 - Power 10x Musk Turbine Bet AI Bottleneck - deep-dive]]
- [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]]
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]
- [[Research/2026-08-08 - META Shanaka Clocks on One Building DC Finance - deep-dive]]
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]
- [[Research/2026-08-18 - SPCX - 10GW Datacenter Pipeline Feasibility - deep-dive]]: orbital compute (radiative-cooled, solar) is a long-dated structural bypass of Vertiv's thermal/power TAM, but launch-gated to 2029+; terrestrial 4–6GW base case still needs conventional attach
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct: Schneider Electric to buy PTC for $22.6B (power hardware + PLM/IIoT software for AI data centres); Schneider shares fell
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — Schneider raises 2026 targets a second time; order visibility into 2027–28; record DC backlog; shares −1.53%
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]] — SemiAnalysis DC Industry Model: +51.2 GW ex-China IT capacity in 2027 (39.4 GW operational/under construction), ~$1.36T leases 1Q–3Q26, −6.6 GW Q1'27 deficit flipping to ~9.7 GW shell surplus by Q4'28; HBM bits +27% 2027 [1×: SemiAnalysis]
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-24 - SPCX - Memphis City Council Rejects 18-Month Data Center Pause - news]] — Memphis council 18-month data-centre moratorium fails 6–6 (one absent) on 20 Oct; mayoral 90-day regulation study; Southaven turbine Clean Air Act suit; sessions to 10 Nov [Yahoo News]
- [[Research/2026-10-29 - SPCX NBIS PLTR VRT HPS.A - SEMIVISION YC Requests for Startups Winter 2027 Beyond AI Models - news]] — SEMIVISION on YC's Winter 2027 Requests for Startups: venture marginal dollar moving to physical/financial/domain layers (transformers ~3yr lead time, switchgear, cooling, compute-backed lending, space, robotics, small/private models) — narrative diffusion; contrarian read: a bottleneck listed as a startup category is close to being competed [1×: SEMIVISION]
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]] — Vik's: power- vs permit-bound scenarios; near-term 800VDC demand is retrofittable rack-level sidecars; useful compute per m²
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]] — Semi Doped Daily 13 Nov: DOJ probes incl. an antitrust probe aimed at Nvidia itself [1×: Semafor]; ≥4 export bills (overseas GPU-rental ban, allied tool pressure) aimed at the NDAA; SemiAnalysis >1.5GW restricted Nvidia chips in China [1×]; Huang testimony expected before Thanksgiving; AMAT 2027 WFE >+30% vs bullwhip caveat; Cisco FQ1 $18.5B, hyperscaler AI target $9B; Nebius/Cerebras both blame land/power/construction; Advantest 10,000 testers/yr pulled to end-2027 [Nikkei; Digitimes]; Samsung in talks to buy Modine [1×: Bloomberg]; Marvell adds Lam CFO Bettinger to board
- [[Research/2026-11-20 - SPCX NVDA NBIS 000660 - Musk Says Anthropic Wants an Additional 10 GW of Compute From SpaceX, Power Is the Limiting Factor - news]] — Musk (DealBook/TomorrowX, 18 Nov): Anthropic 'extremely likely' to keep renting and wants an incremental 10 GW, against last week's report of no extension past Q2 2027; exit still on 3–6 months' notice; SpaceX adds ~0.5 GW/month (~220k GB300s), targets ~13 GW by end-2027 at ~$30B/GW; plant-level power is the binding constraint [1×: Musk via Wccftech/Benzinga]
- [[Research/2026-12-08 - NVDA AMD VRT 000660 NBIS SPCX - Semi Doped Why Akash Systems Uses Diamonds to Cool GPUs - video-transcript]] — Akash Systems: diamond chip-to-cold-plate interface claims ~10°C junction delta, 120°F rooms with capped fans and no liquid plumbing for small inference deployments; OEM retrofit route (MiTAC, Supermicro), not Nvidia; vendor-reported
- [[Research/2026-12-10 - NBIS ANT - Nscale and Anyscale End Acquisition Talks Construction Paused at Anthropic Monarch Campus - news]] — DCD 10 Dec: Nscale drops the $1.65bn Anyscale deal and begins a 'managed ramp-down' at Anthropic's Monarch campus until project financing closes (expected Q1 2027); IPO pushed to 2027; Bloomberg: ≥$30bn needed, contract terminable on a funding or delivery slip; the Nvidia guarantee was never finalised

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$64.8B→~$70.0B (+8.0%); FCF Yield ~4.8%→~4.5% (-0.35pp). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$69.7B→~$64.8B (-7.1%); FCF Yield ~4.5%→~4.8% (+0.31pp). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$78.0B→~$69.7B (-10.6%); FCF Yield ~4.0%→~4.5% (+0.48pp). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield ~4.2%→~5.0% (Δ0.79). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$74.8B→~$73.3B (Δ-2.0). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield ~3.4%→~4.2% (Δ0.77). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~$91.6B→~$90.9B (Δ-0.8). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$82.2B→~$91.6B (Δ11.4). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield ~3.3%→~3.6% (Δ0.26). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$92.5B→~$87.7B (Δ-5.2). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$93.9B→~$92.5B (Δ-1.5). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$97.8B→~$93.9B (Δ-4.0). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20260930-003642)]]

### 2026-09-24
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$93.3B→~$97.8B (+4.9%). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$98.5B→~$93.3B. Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 3 metrics updated, 1 material. Largest Δ: Market Cap ~$122.5B→~$98.5B. Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20260902-221027)]]
### 2026-04-21
- Initial thesis created. Conviction: medium — strong AI infra structural position priced against near-cycle-peak sentiment; non-consensus angle is moat quality (physics + standards authorship) vs. consensus capacity framing.
- Status change: status draft → active — promoted to active portfolio consideration. Thesis snapshot skipped per draft→active exception; sector snapshot: [[_Archive/Snapshots/Semiconductors (pre-status 2026-04-21-125747)]].

### 2026-04-22
- Sector re-scoped: Semiconductors → Data Center Power & Cooling (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: replaced stale [[Sectors/Semiconductors.md]] in Related Research with [[Sectors/Data Center Power & Cooling]] following sector note fill.

### 2026-04-23 (/sync all — historical back-propagation)
- [[Research/2025-04-28 - VRT - Vertiv Role in Data Center Infrastructure]] + [[Research/2025-04-29 - META VRT - Open Compute Project and Vertiv Collaboration]]: Grok pre-thesis ingests (original Apr 2025 conversations, imported Apr 2026) formalize the OCP standards-authorship moat framing and NVIDIA co-design history anchoring the physics-limited-moat + OCP-authorship non-consensus insights — conviction unchanged, Log anchored for audit continuity.

### 2026-04-26
- Cross-thesis sync from [[Sectors/Data Center Power & Cooling]] callout addressing: 3 substantive thesis updates. (1) Added §Key Non-consensus Insights #6 — power+cooling vertical integration premium as binding margin driver, ~35-40% of FY26E revenue uplift over 2024 baseline traces to bundled revenue, Schneider $850M Motivair + Eaton $9.5B Boyd M&A as validation; counter-pressure flagged via Meta OCP disaggregation push. (2) Added §Industry Context "Customer channel mix (FY26E)" + "800VDC architecture transition — competitive set compression" subsections — channel breakdown (60-65% hyperscaler / 8-12% neocloud / 15-18% colo / 10-15% enterprise), AI-vs-legacy split (55-60% / 25-30% / 15-20%), pricing-power asymmetry by SKU not customer (commodity -5-15%, differentiated +premium, blended hyperscaler GM ~35% parity with colo), 800VDC vendor compression to ~6 Tier 1 system vendors, Vertiv addressable share in >100 kW/rack rising 35% → 40-45%. (3) Updated §Outstanding Questions #1 with partial-answer note on hyperscaler concentration triangulation (60-65% per sector analysis); per-customer concentration + 2027-2028 renewal-cycle margins remain open. Conviction unchanged at medium — analysis strengthens existing physics-limited-moat + OCP-authorship + grid-chokepoint non-consensus insights with a sixth integration-moat angle that explicitly reframes Schneider/Eaton M&A as moat-validation rather than competitive threat.

### 2026-05-19 (/sync)
- Cross-thesis propagation from [[Macro & Technology/800VDC Adoption]]: Macro note created 2026-05-18 + enhanced 2026-05-19 with two new financial columns (AI-DC Rev/OP exposure %, ROIC/EV-EBIT LTM) across all six Layer tables in §Value chain map and named beneficiaries. Vertiv is listed as Tier 1 lead at Layer 2 (Solid-state transformer / industrial rectifier) AND Layer 3 (DC distribution, busways, BBU/supercap) — only vendor appearing twice — with ~65% / ~75% AI-DC Rev/OP (highest concentration alongside VICR) and ~25% / ~28x ROIC / EV-EBIT (best-in-class on quality × concentration). Quantitative anchor for the existing "physics-limited moat" + "800VDC vendor compression to ~6 Tier 1 partners" subsections in §Industry Context; H2 2026 portfolio launch sits at the early-adopter inflection of the synthesized adoption forecast (10-15% of new AI racks 2027 → 65-75% by 2032). Conviction unchanged at medium — strengthens existing first-mover lock-in narrative; AI-capex-peak and product-transition-execution risks unchanged.

### 2026-05-22 (manual)
- Status change: portfolio-wide realignment — not in current Live Portfolio holdings; status active→monitoring.

### 2026-06-03 (/sync)
- [[Research/2026-06-03 - Neoclouds NBIS vs CRWV - deep-dive]]: Neocloud buildout = direct Vertiv demand — NBIS scaling ~170MW→800MW-1GW by YE2026 + CRWV >1GW are power/cooling pull; corroborates the 8-12% of FY26E revenue at 38-42% GM neocloud exposure. Conviction unchanged (medium), demand-corroborating.

### 2026-07-10
- Mental models pass: batch-4 evidence sweep populated ## Mental Models — trigger instrumentation BROKEN (orders/book-to-bill disclosure withdrawn at Q1; backlog $12.45B Mar vs $15B Dec = possible sub-1 book-to-bill, verify 10-Q); Google wrote the next OCP CDU standard (Deschutes) — Insight #2's own diagnostic tipped against it; NVIDIA 800VDC set widened to 9 partners (Insight #6 partially refuted); Kyber slip survivable (VR200 undelayed, Korea $576B leg) — conviction unchanged (medium); re-instrument triggers before the Jul 29 print.

### 2026-07-12
- Numbers refresh: 3 metrics updated, 0 material. Market cap +4% (~$117.6B→~$122.5B); gross margin ~36-37%→~36%; FCF yield ~1.8%→~1.9%. Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20260712-180000)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass, fmp_symbol VRT verified): 0 rows edited — Market Cap, Gross Margin, FCF Yield all re-render identical to current cell text; no material change since last-hour refresh. Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20260712-184025)]]

### 2026-08-06
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]: power-markets framework corroborates the grid-interconnect bottleneck but cautions the "benefits regardless of AI-capex direction" leap (§Non-consensus #5) — demand flexibility / fixed-cost sharing / nodal price effects can redistribute the constraint without guaranteeing vendor return; no evidence on VRT share or backlog conversion. Conviction unchanged (medium, monitoring).

### 2026-08-13
- [[Research/2026-08-13 - BE VRT - US Grid Constraints 40GW BTM Datacenter 2028 - deep-dive]]: grid headroom negative 2027; BTM/on-site generation is the chokepoint — corroborates interconnect bottleneck — conviction unchanged (medium).
- [[Research/2026-08-13 - Datacenter Capacity Cancellation Myth - deep-dive]]: YE26 NA self-build moved ~1%; equipment-ordered pipeline progressing — weakens a 2026 order-cliff bear — conviction unchanged (medium).
### 2026-08-14
- [[Research/2026-07-17 - Power 10x Musk Turbine Bet AI Bottleneck - deep-dive]]: power/siting > GPUs — demand corroboration, not a pricing-power print — conviction unchanged (medium).
- [[Research/2026-07-29 - LEGO Modular Datacenter Construction - deep-dive]]: OneCore $3.5M→$7M/MW + sold-out factory slots — backlog vs factory-throughput ask — conviction unchanged (medium).
- [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]]: last-mm VPD is board-level, not CDU/thermal — adjacency only — conviction unchanged (medium).
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]: speed playbook vs 15–20yr quality plants — GW print ≠ Vertiv attach — conviction unchanged (medium).
- [[Research/2026-08-08 - META Shanaka Clocks on One Building DC Finance - deep-dive]]: interconnection/succession can bind before equipment — conviction unchanged (medium).
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]: power/permitting binds before GPUs — demand direction, not vendor share — conviction unchanged (medium).
- [[Research/2026-08-18 - SPCX - 10GW Datacenter Pipeline Feasibility - deep-dive]]: SPCX orbital Starmind (radiative-cooled/solar) is a long-dated structural bypass of Vertiv thermal/power TAM — but 2029+, launch-gated; terrestrial 4–6GW YE27 base case still conventional attach — conviction unchanged (medium).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert; Gate 2 fail after AI-infra re-rate (43x/49x prices the pipeline). Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-27
- Status change: monitoring → active — watchlist coverage-tier review; conviction unchanged (medium).

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: peer read — Schneider buying PTC bundles power distribution with management software for AI data centres, a software-attach move Siemens and Rockwell lack an obvious answer to; no direct Vertiv content — conviction unchanged (medium).

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: peer read — Schneider raised 2026 targets a second time with order visibility into 2027–28 and a record DC backlog, shares −1.53% (priced near highs); power/cooling as the binding capacity constraint supports demand duration; no Vertiv-specific content — conviction unchanged (medium).

### 2026-10-21
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]]: Trigger touch: forecast slowdown in new datacenter and power orders from late 2027 is the precondition for → LOW (two consecutive quarters of negative organic orders) — approached, not fired (not held) — conviction unchanged (medium).
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: Nvidia's OCP 800V DC talk ('nothing locked down') challenges the H2 2026 800 VDC timing read; Google already runs ±400V on Ironwood — conviction unchanged (medium).

### 2026-10-24
- [[Research/2026-10-24 - SPCX - Memphis City Council Rejects 18-Month Data Center Pause - news]]: weak match — Memphis moratorium failed 6–6; regulate-not-pause path keeps hyperscale build demand intact — conviction unchanged.

### 2026-10-31
- [[Research/2026-10-29 - SPCX NBIS PLTR VRT HPS.A - SEMIVISION YC Requests for Startups Winter 2027 Beyond AI Models - news]]: ~3yr large-transformer lead time [1×: SEMIVISION citing YC] consistent with vault quotes; YC funding switchgear/cooling/electrical entrants is a new-entrant signal against 'multi-year annuity' multiples over 2–4 years; no named trigger touched — conviction unchanged (medium).

### 2026-11-11
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]]: Both binding-constraint scenarios favour higher density-enabling power/cooling content per MW, and near-term 800VDC demand is framed as retrofittable sidecars in existing halls — supports the 'grid interconnect chokepoint, Vertiv benefits regardless' insight; no order data, so HIGH/LOW (organic orders) untouched — conviction unchanged (medium).

### 2026-11-14
- Cross-thesis signal via [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]: thermal-competitor landscape assumption challenged — Samsung (bought FläktGroup for €1.5B last year) reportedly in talks to buy Modine [1×: Bloomberg], which would create a capital-rich North American + European cooling rival; unconfirmed. Review §Risks/§Bear Case — conviction unchanged (medium).

### 2026-11-20
- [[Research/2026-11-20 - SPCX NVDA NBIS 000660 - Musk Says Anthropic Wants an Additional 10 GW of Compute From SpaceX, Power Is the Limiting Factor - news]]: SpaceX's ~0.5 GW/month build and plant-level power/cooling constraint — thermal and power-train context, no Vertiv mention — unchanged; conviction unchanged (medium).

### 2026-12-02
- Numbers refresh: 3 metrics checked, 2 updated (FMP), 2 material. Market cap ~$62.4B→~$78.0B (+25.1%), FCF yield 5.0%→4.0% (-1.0pp). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 1 locations in 1 sections (all via refreshed Key Metrics table). Largest: Market Cap reconciled across 1 locations. Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-09
- Underwriting review: current guidance and price materially reduce the multiple; realised project economics still decide duration — conviction unchanged.
- [[Research/2026-12-08 - NVDA AMD VRT 000660 NBIS SPCX - Semi Doped Why Akash Systems Uses Diamonds to Cool GPUs - video-transcript]]: Akash's no-liquid-plumbing claim cuts against the power-plus-cooling integration premise only in small inference/enterprise rooms; at hyperscale the read is complementary; CLOSE trigger (Nvidia DGX-integrated thermal) untouched — new Risks bullet — conviction unchanged.

### 2026-12-11
- [[Research/2026-12-10 - NBIS ANT - Nscale and Anyscale End Acquisition Talks Construction Paused at Anthropic Monarch Campus - news]]: linked via the brief, but neither source names Vertiv — no direct evidence; neocloud build pauses are a demand-timing watch — conviction unchanged.

### 2026-12-31
- Numbers refresh: 2 metrics updated (2 FMP), 0 material. Largest Δ: FCF Yield ~4.5%→~4.4% (-0.13pp). Snapshot: [[_Archive/Snapshots/VRT - Vertiv Holdings (pre-numbers 20261231-013433)]]
