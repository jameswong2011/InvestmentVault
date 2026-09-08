---
date: 2026-08-31
tags: [research, deep-dive, BE, data-center-power, catalyst]
sector: Data Center Power & Cooling
ticker: BE
source: vault synthesis + Bloom 10-K/8-K/Q2'26 disclosures + Rystad fuel-cell demand forecast + Hunterbrook second report (late Jul 2026) + web research (2026-08-31)
source_type: deep-dive
propagated_to: [BE]
---

# 2026-08-31 - BE - Capacity Revenue Ramp and Product Inferiority Deep Dive

## Thesis Delta

Three deltas for [[Theses/BE - Bloom Energy]], all landing in `§Business Model & Product Description`, none of which change conviction (low, draft) but all of which change *which variable the thesis should watch*.

- **The 2030 ramp is demand-capped, not capacity-capped, and this inverts Bull Case driver #4.** The thesis has been treating the 1→2 GW capacity doubling as the mechanism that converts backlog into revenue. At Bloom's own guide-implied conversion of ~$3.2B of revenue per GW/yr of nameplate, the 2 GW exit-2026 line is already ~77% of Rystad's entire 10.4 GW cumulative 2026–2030 datacenter fuel-cell demand pool, and the Fremont building's ~5 GW ceiling is roughly twice that pool. Capacity stops being the interesting question; share of a narrow slice becomes the whole question.
- **The factory is not the moat, and the arithmetic says so plainly.** Incremental capacity costs $100–150M and 6–9 months per GW against ~$3.2B of annual revenue per GW, roughly 4% capital-to-revenue. That is an exceptional ROIIC statistic ([G-7]) and simultaneously the strongest single piece of evidence for the Value-Layer-Monopoly WEAK FIT already recorded: a position defended by ~$450M of assembly capex is contestable by any scaled OEM that decides the SOFC layer is worth entering.
- **The "annuity" is currently a 10% gross-margin cost-recovery contract.** Service GM was ~10% in FY25 against −1% in FY24 (+$24.3M), on ~$228M of revenue and a ~1.5 GW installed base. The razor-and-blade framing that supports a platform multiple requires stack life to extend far enough that replacements stop consuming the fee collected to fund them. Not there yet.

Secondary corrections and additions: the thesis's `~850 kW module / ~118 modules per 100 MW` figure is unsupported by any Bloom document and conflicts with the Feb-2026 ES 6.5 datasheet (325 kW net AC → 300-plus cabinets per 100 MW); Hunterbrook's **second** report (late Jul 2026, metered performance) was absent from the vault entirely and is unrebutted on its performance claims; "Power Connect" (19 Aug 2026) is the first direct management attack on the negative-margin installation line.

## Summary

Bloom's revenue is close to a linear function of factory throughput, which makes its ramp to 2030 unusually legible for a company priced as a growth platform, and the legibility is unflattering. Bloom's initial FY2026 guide of $3.1–3.3B was set against roughly one gigawatt of shipped capacity, giving a blended conversion of about $3.2 billion of revenue per gigawatt-year of nameplate, of which some 88% is product at the Q2'26 mix; the raised guide of $3.9–4.2B against that same nominal one gigawatt indicates the line is already running above its stated rating, so the doubling to 2 GW by year-end is a catch-up to demand already booked rather than capacity laid ahead of it. Extending the same conversion, the Fremont building's disclosed ceiling of approximately five gigawatts of annual production capacity implies a revenue ceiling near $16B, reachable for roughly $300–450M of cumulative capex and two to three years of installation at the disclosed $100–150M and six-to-nine-months per incremental gigawatt, which is a capital intensity of about four percent of the revenue that capacity carries.

That arithmetic cuts in two directions at once, and the vault should hold both. It is an extraordinary incremental return on capital while the orders exist, and it is the clearest available evidence that the manufacturing position is not a barrier to entry, since four hundred and fifty million dollars and two years is a rounding error for GE Vernova, Caterpillar, or a Doosan-Ceres partnership should the solid-oxide layer ever prove worth contesting. Against that, the demand pool Bloom is building into is far narrower than the headline power shortage suggests: United States datacenter gross demand growth runs from roughly +21 GW in 2026 to +84 GW in 2030 and announced behind-the-meter gas generation now totals about 101 GW, but Rystad models only 10.4 GW of cumulative datacenter fuel-cell demand across all chemistries for 2026 through 2030, which places the entire fuel-cell slice at roughly four percent of a behind-the-meter equipment TAM that the vault's own grid-constraints work has crossing 50 GW per year by 2029. Consensus modelling of around $8B of revenue by 2029 therefore quietly requires Bloom to absorb close to the whole forecast pool with nothing left for Doosan, Elcogen, Bosch or FuelCell Energy, and with the Rystad forecast itself unrevised. The price embeds a share assumption, not merely a conversion assumption, which sharpens the [G-13] expectations read the thesis already carries.

On the product itself, the honest list of what remains inferior to traditional generation is shorter than a bear would like and more load-bearing than a bull would admit. Bloom's own techno-economic exhibits run gas at $5.00 to $9.50 per MMBtu and benchmark against open-cycle turbines or microturbines rather than combined cycle, two choices that both flatter the result; at the $2.00–2.50 contracted behind-the-meter gas the vault observes and against a GE 7HA-class combined-cycle plant at 54–57% net, Bloom's electrical-efficiency premium stops paying for its capex premium entirely, and its carbon advantage compresses from 34% against a turbine with SCR to 14% against the reciprocating engine it actually loses bids to. The Sep-2025 flagship datasheet quotes 99.9% availability, three nines, which is Tier III, against the 99.995% and N+3-to-N+4 that hyperscale primary power specifies, and the marketing number has moved down over time from the "up to six nines" of the 2018 two-pager. The stack cannot follow load, so 40-to-100% transients are carried by supercapacitor banks the stack subsequently recharges; the Department of Energy's structural SOFC constraint list adds high-temperature corrosion, long start-up, and limited shutdown cycles, which together remove any reserve or peaking optionality a turbine owner holds. Hunterbrook's second report, published late July 2026 and built on fifteen years of metered public generation data, found all thirty-seven NYSERDA-metered Bloom systems below the efficiency benchmark at a median of twenty months with one on pace to last five years, and Bloom's own performance-guarantee shortfall payments of $18M in FY25 and $8.4M in the first quarter of 2026 alone are the disclosed, audited corroboration that the fleet underperforms its warranty. Bloom's 30 July 8-K rebutted the accounting and scandium allegations and said nothing about efficiency, output or lifespan.

What survives as genuine advantage is narrow, real, and entirely about siting and timing rather than operating cost: no combustion permit (the New Mexico Project Jupiter swap was roughly 37 tons per year of NOx against a turbine request of 250–388), 100 MW per acre against about 50 for engines and turbines, no process water, sub-65 dBA, a 12–18 psig gas feed against the 300–500 psig and on-site compression a heavy frame demands, near-flat part-load efficiency, and fifty to ninety days from order to power. Each of those is a reason a specific site chooses Bloom, and none of them is a reason every site does.

## Framework / Mental Model

**Capacity-to-revenue conversion as the ramp constraint.** For a hardware generator whose revenue is throughput-linear, the 2030 revenue ceiling is knowable to within a band from three disclosed numbers: nameplate today, the building's stated expansion ceiling, and revenue per gigawatt-year. Where that ceiling exceeds the third-party-forecast addressable demand pool, the analytical question moves from "can they build it" to "is the pool big enough and what share do they hold", and the capital intensity of capacity becomes a *barrier-to-entry* datapoint rather than a growth-funding one. Applied to BE: ceiling ~$16B, pool ~10.4 GW cumulative to 2030, capacity capex ~4% of the revenue it carries → demand-capped ramp, non-defensible manufacturing position.

Fires **[G-7] ROIIC/runway** (exceptional incremental returns, short runway to the building ceiling), sharpens **[G-13] expectations investing** (price embeds a share assumption), and reinforces **VLM WEAK FIT** (a layer defended by $450M of assembly capex is contestable).

## Evidence

| # | Datapoint | Source |
|---|---|---|
| 1 | Fremont capacity 1 GW → 2 GW by end-2026; ~$100M committed | [10-K] FY2025 |
| 2 | Fremont facility can accommodate additional expansion "up to approximately 5 gigawatts of annual production capacity" | [10-K] FY2025 |
| 3 | ~$100–150M capex and 6–9 months per incremental GW | [web: fool.com] |
| 4 | Initial FY26 guide $3.1–3.3B ≈ "approximately 1 GW of installed power" → **~$3.2B revenue per GW/yr** | [est., derived from guide-to-GW mapping; web: enkiai.com] |
| 5 | FY26 guide raised to $3.9–4.2B; Q2'26 revenue $1,065.4M, product $935.4M (88%), GAAP GM 33.4%, non-GAAP 34.3% | [8-K] Q2 2026 |
| 6 | Service gross margin ~10% in FY25 vs −1% FY24, a $24.3M improvement | [web: multiple] |
| 7 | Installed base ~1.5 GW across 1,200+ sites (Feb-2026) | [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]] |
| 8 | ES 6.5: 325 kW net AC nameplate; 53–65% LHV net electrical; heat rate 5,811–7,127 Btu/kWh HHV → **300+ cabinets per 100 MW** | Feb-2026 datasheet via [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]] |
| 9 | Unit chain 25 W cell → 50 kW power module → 200/250/300 kW Energy Server; thesis's ~850 kW "module" unreconciled in any Bloom document | 2022 *Resilient Microgrids* PDF via [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]] |
| 10 | 8-K (30 Jul 2026): "clear visibility into our supply chain to support production of **25GW of fuel cells per year**"; scandium supply "not dependent on China" | [8-K] |
| 11 | Sridhar on Q2'26 call: visibility on **25 GW of deployments** over "a decade or so", in answer to a scandium question | [transcript] via [web: fool.com] |
| 12 | Rystad: **10.4 GW cumulative datacenter fuel-cell demand 2026–2030**; sector revenue ~$2.8B (2025) → ~$30B (2030) | [web: rystadenergy.com] |
| 13 | ~101 GW of announced on-site (BTM) gas generation; US DC gas demand ~6.1 Bcf/d by 2030 | [web: projectfinance.law] |
| 14 | BTM equipment TAM crosses 50 GW/yr by 2029; US DC gross demand +21 GW (2026) → +84 GW (2030) | [[Research/2026-08-13 - BE VRT - US Grid Constraints 40GW BTM Datacenter 2028 - deep-dive]] |
| 15 | Hunterbrook #2 (late Jul 2026): 15 years of metered public data; **all 37 NYSERDA systems below the efficiency benchmark at a median of 20 months**, one on pace to survive 5 years; 95% output benchmark missed almost universally | [web: hntrbrk.com] |
| 16 | Datasets used: Korea South-East Power Bundang Phase 6 (8.35 MW, Jan-2022→Jun-2026); NYSERDA 37 systems (Sep-2014→Dec-2025); Delaware ~30 MW Delmarva fleet (Jun-2012→May-2025) | [web: hntrbrk.com] |
| 17 | Performance-guarantee shortfall payments: **$18M in FY2025, $8.4M in Q1 2026** | [10-K]/[10-Q] via [web: turbomachinerymag.com] |
| 18 | Bloom quotes efficiency against LHV; government performance data uses HHV, which flatters the percentage by several points | [web: turbomachinerymag.com] |
| 19 | Bloom's own TCO cases run gas at $5.00 / $9.00 / $9.50 per MMBtu and compare to OCGT or microturbines, never CCGT; vault BTM contract-gas comparator is $2.00–2.50 | [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]] |
| 20 | CO₂ lb/MWh: Bloom 818 vs turbine+SCR 1,238 (−34%) vs **gas engine 957 (−14%)** | [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]] |
| 21 | Reliability marketing moved from "up to 6 nines" (2018 two-pager) to 99.9% (Sep-2025 flagship); 99.9% = Tier III; hyperscale spec 99.995% / Tier IV N+3–N+4 | [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]] |
| 22 | Load-follow 40→100% carried by supercapacitor banks, not the stack; DOE structural SOFC constraints include high-temperature corrosion, long start-up, limited shutdown cycles | [[Sectors/Natural Gas Fuel Cells]] |
| 23 | Gas feed 12–18 psig (15 nominal); no process water in normal operation; <65 dBA at 10 ft; thermal capture >36% at >350°C exhaust, >90% combined in CHP mode | [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]] |
| 24 | "Power Connect" launched 19 Aug 2026: pre-connected, pre-wired, pre-tested; targets **>40% reduction in on-site install time** | [IR] via [web: fool.com] |
| 25 | Nebius selected Bloom for BTM power at a 300 MW New Jersey AI datacenter (Aug 2026); MiTAC partnership expanded 6 Aug 2026 | [web: multiple] |
| 26 | Project Jupiter gas pipeline delayed to 2027 per filings (17 Aug 2026) | [web: sourcenm.com] |
| 27 | Total scaled non-Bloom SOFC capacity remains sub-GW: Doosan 50 MW/yr line (Jul-2025), Elcogen 360 MW cell/stack plant (Sep-2025) | [[Sectors/Natural Gas Fuel Cells]] |

## Contradiction Check

- **The $700–800M-per-GW figure in circulation is wrong by roughly 4x, and the error runs against Bloom.** [web: fool.com] states "each gigawatt of commercial product capacity supports $700 million to $800 million of annual revenue at the current mix", which cannot be reconciled with a $3.9–4.2B guide against ~1 GW of nameplate. We use the guide-implied ~$3.2B/GW and flag the discrepancy: at the circulated figure, 25 GW of deployments is $17.5–20B cumulative; at the guide-implied figure it is nearer $80B. Anyone underwriting the "tens of billions" framing is using the wrong denominator.
- **"25 GW" carries two incompatible meanings in Bloom's own disclosure.** The 8-K asserts a supply chain capable of 25 GW of production *per year* against a physical line of 1 GW; the Q2 call cites 25 GW of cumulative *deployments* over a decade. Both were disclosed within three weeks and both answered scandium questions. This is a disclosure-quality observation that belongs alongside the $20B-backlog-versus-$492.6M-RPO gap the thesis already tracks.
- **Rystad's 10.4 GW may be stale in the direction that breaks this note's central claim.** Oracle's 2.8 GW, AEP's 1 GW and Nebius's 300 MW together account for roughly 40% of a five-year pool from three customers, which either means Rystad is materially low or Bloom's named orders are softer than their headline gigawatts. The thesis already distrusts the second; if the first is true, the demand-capped ramp argument weakens substantially and Bloom's 5 GW ceiling becomes the constraint after all. **Monitoring item: a Rystad revision, or a fourth GW-scale named customer.**
- **The efficiency-degradation finding is contested and the contest is asymmetric.** Hunterbrook is short and its NYSERDA fleet skews old (Sep-2014 onward, i.e. pre-ES-6.5 hardware), so the median-20-month figure may not describe current-generation stacks. Against that, Bloom's 8-K declined to rebut the performance claims at all while rebutting the accounting and scandium claims forcefully, and the disclosed shortfall payments accelerated from $18M across FY25 to $8.4M in a single quarter. Silence plus an accelerating payment run-rate is weak evidence for the defence.
- **The permitting channel is the live bull falsifier for this section's conclusion.** If air-permit denials proliferate on the Project Jupiter template, no-combustion becomes a regulatory monopoly rather than an engineering preference and the fuel-cell slice re-rates upward regardless of fuelled cost. The tell is the ratio of permitted to denied combustion megawatts in constrained jurisdictions, not order announcements.

## Source Excerpts

> "The Fremont facility can accommodate additional capacity expansion of up to approximately 5 gigawatts of annual production capacity." — [10-K] FY2025

> "clear visibility into our supply chain to support production of 25GW of fuel cells per year" — [8-K], 30 Jul 2026 (rebuttal to short report)

> "all 37 metered systems dropped below the efficiency benchmark at a median of just 20 months, with only one unit on pace to survive five years" — Hunterbrook, *Do Bloom's Fuel Cells Work as Claimed? Data Says No*, late Jul 2026

## Related

- [[Theses/BE - Bloom Energy]]
- [[Sectors/Natural Gas Fuel Cells]]
- [[Sectors/Data Center Power & Cooling]]
- [[Research/2026-08-16 - Bloom Energy Whitepapers - deep-dive]]
- [[Research/2026-08-13 - BE VRT - US Grid Constraints 40GW BTM Datacenter 2028 - deep-dive]]
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]
- [[Macro & Technology/Sustainability of AI Capex]]
