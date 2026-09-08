---
date: 2026-09-08
tags: [research, synthesis, NAND, HDD, migration, supply]
status: active
sector: NAND Memory & Storage
source: "https://micron.gcs-web.com/static-files/1c3a7e13-18c8-416d-ae04-97f4cf43054a"
source_type: synthesis
---
# NAND and HDD: historical conversion base rates

## Thesis Delta

Central 2030 supply rises to 2.238 ZB NAND and 3.492 ZB HDD once migration is calibrated against historical adoption rather than leaving almost the entire starting production base unchanged, covering moderated demand with 8.3% and 2.0% headroom while remaining 11.2% and 17.9% short of the existing strong-demand baseline. [est.] This changes the interpretation of [[Macro & Technology/AI Generated Media and Storage.md]], not the media-demand assumptions, and weakens reliance on persistent aggregate scarcity for [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]] without changing conviction, status or holdings.

## Summary

Supplier histories establish relatively rapid changes in output mix after commercial production begins, with Micron's 176-layer generation reaching majority bit production in approximately thirteen months and Seagate's PMR platform exceeding 71% of drive shipments within approximately eighteen months; the slower Toshiba planar-to-3D and WD helium examples show that larger manufacturing changes and different vendor rollouts can take several years, while none provides a direct annual conversion rate for the world's original wafer or platter production lines. [IR; 10-K; 1×: TrendForce; elapsed time est.]

We therefore select annual migration of 20–30% of the remaining 2026-old NAND throughput and 15–25% for nearline HDD, with central rates of 25% and 20%, and separate full-year-average conversion from year-end run rates; final cohort densities and net-throughput additions remain unchanged so that the calculation isolates the adoption assumption, rather than disguising additional wafer capacity, repeated node-density gains or a new demand forecast inside the update. [est.] These are historically informed planning sensitivities, not statistical estimates of future industry conversion.

## Evidence

### Historical migration sets the planning case

Micron's 176-layer NAND moved from volume shipments in November 2020 to a majority of bit production by December 2021, approximately thirteen months, while its 96-layer generation was already 62% of bit output within roughly two years of initial shipments; these observations challenge the premise that almost all existing production stays unchanged for four years, but they do not measure the fraction of original wafer lines physically retrofitted. [IR; 1×: Omdia; elapsed time est.]

| Historical transition | Commercial start | Observed milestone | What the denominator permits |
|---|---|---|---|
| Micron 176-layer | November 2020 volume shipments [IR] | Majority of NAND bit production by December 2021, approximately 13 months [IR; est.] | Bit output, not wafer capacity. [Launch](https://investors.micron.com/news/press-release/2020/Micron-Ships-Worlds-First-176-Layer-NAND-Delivering-A-Breakthrough-in-Flash-Memory-Performance-and-Density-11-09-2020/default.aspx) · [Production milestone, p.6](https://micron.gcs-web.com/static-files/1c3a7e13-18c8-416d-ae04-97f4cf43054a) |
| Micron 96-layer | September–November 2018 initial shipments [IR] | 62% of bit output in Q2 2020; majority within approximately 1.5–2 years [1×: Omdia; est.] | The exact 50% crossover may have occurred earlier. [Initial shipments](https://micron.gcs-web.com/static-files/3e1529eb-9b8b-4b95-b77c-2cefcea165b0) · [Omdia, p.35](https://omdia.tech.informa.com/-/media/tech/omdia/legacy-ihs/asset-families/nand-memory-market-tracker-q2-2020.pdf?hash=4B47F3BA7DB7B3FA52F109DDFD2A047C&rev=b4d3fc46654f423f8f1be9a6e3cd9182) |
| Toshiba/Kioxia planar to 3D | BiCS commercialised in 2015 [IR] | Over 50% of production capacity devoted to 3D by late 2018 [1×: TrendForce] | Approximately three years, but new capacity and conversions both enter the denominator. [Commercialisation](https://www.kioxia.com/en-jp/business/topics/bics-cba-202407.html) · [Capacity survey](https://www.trendforce.com/presscenter/news/20181119-10072.html) |

At a yield-adjusted density advantage of 1.5–2.0×, a new node needs only 33–40% of wafer output to deliver half the bits; half the wafer output would instead deliver 60–67% of bits, so we apply a slower physical-throughput calibration than the fastest observed bit crossover and retain a separate process-yield sensitivity. [est.] Neither bit share nor current wafer share identifies how much of the original capacity was retrofitted rather than replaced by additional lines.

The planning range converts 20–30% of the remaining 2026-old throughput each year, with 25% as the central assumption; this is an analyst calibration informed by the history, not a measured global annual conversion rate, and it tracks whether starting throughput has moved into a higher-intensity cohort at least once rather than whether every wafer uses the newest named generation. [est.] Subsequent generations and TLC/QLC changes are represented inside the cohort's final good-bit density, not added as repeated annual density multipliers.

`r_exit[k] = 1 − (1 − a)^k`, for `k = year − 2026`; `r_average[k] = (r_exit[k−1] + r_exit[k]) / 2`.

The annual average assumes approximately linear conversion within each year, with migration beginning after the 2026 calibration; the 2030 supply equation uses that average, while the +20% net wafer endpoint remains an assumed full-year-average throughput level, not December nameplate. [est.] The conversion schedule alone does not specify annual wafer additions, density or good-bit output before 2030.

| NAND planning input [est.] | Lower case | Central | Upper case |
|---|---:|---:|---:|
| Annual conversion of remaining old throughput | 20% | 25% | 30% |
| Starting throughput converted at end-2030 | 59.0% | 68.4% | 76.0% |
| Converted share averaged through 2030 | 53.9% | 63.1% | 70.8% |
| Good bits per new/converted wafer versus 2026 blend | 1.6× | 1.8× | 2.0× |
| Annual NAND supply | 1.972 ZB | 2.238 ZB | 2.530 ZB |

The central result comprises 443 EB from unchanged starting throughput, 1,363 EB from converted throughput and 432 EB from net additional wafers; conversion adds 606 EB relative to leaving that same starting throughput unchanged, while the final industry-average good bits per wafer are 55% above 2026 after allowing for the enlarged wafer base. [est.] Holding the central migration rate but varying only final density gives 2.038–2.437 ZB, separating uncertainty about how much is converted from uncertainty about what each converted wafer produces.



### Historical disk transitions and the revised migration path

Seagate's perpendicular-recording transition reached more than 71% of its drive unit shipments roughly 15–18 months after early-2006 revenue shipments, whereas HGST/WD helium reached more than 70% of capacity-enterprise exabytes within four years of its November 2013 commercial launch; these are different changes and different denominators, so neither establishes a universal HDD retrofit rate or an industry-wide HAMR timetable. [10-K; IR; elapsed time est.]

| Historical transition | Observed adoption | Measurement limit |
|---|---|---|
| Seagate longitudinal to PMR | Over 28m PMR drives of 39.2m total in the June 2007 quarter, over 71% [10-K; IR; est.] | Seagate units, approximately 15–18 months from early-2006 revenue shipments. [Start](https://www.sec.gov/Archives/edgar/data/1137789/000119312506093163/d10q.htm) · [PMR count](https://www.sec.gov/Archives/edgar/data/1137789/000095013407018993/f32884e10vk.htm) · [Total units](https://investors.seagate.com/news/news-details/2007/Seagate-Technology-Reports-Fiscal-Fourth-Quarter-And-Year-End-2007-Results/default.aspx) |
| HGST/WD air to helium | Over 70% of capacity-enterprise exabytes by October 2017 following November 2013 first shipments [IR] | Under four years to an observed majority; not units or a recording-method conversion. [Launch](https://www.ironsystems.com/company/news/hgst-ships-6tb-ultrastar-he6-helium-filled) · [WD milestone](https://www.streetinsider.com/Press%2BReleases/Western%2BDigital%E2%80%99s%2BWorld%E2%80%99s%2BFirst%2B14TB%2BEnterprise%2BHard%2BDisk%2BDrives%2BProvide%2BCloud%2Band%2BHyperscale%2BData%2BCenters%2BBig%2BData%2BCapacity/13352945.html) |

We use 15–25% annual migration of remaining 2026-old nearline throughput, with 20% central, recognising that HAMR requires head/media changes and qualification while ePMR, MAMR and additional platters provide other routes into the higher-capacity cohort; the central timing is slower than the NAND calibration, and these rates remain planning assumptions rather than observed global conversion percentages. [est.] The metric is neither HAMR penetration nor installed-fleet replacement, because the starting blend already contains HAMR and other enhanced recording.

| HDD planning input [est.] | Lower case | Central | Upper case |
|---|---:|---:|---:|
| Annual conversion of remaining old throughput | 15% | 20% | 25% |
| Starting throughput converted at end-2030 | 47.8% | 59.0% | 68.4% |
| Converted share averaged through 2030 | 43.2% | 53.9% | 63.1% |
| New/converted cohort average capacity | 40 TB | 45 TB | 50 TB |
| Annual all-HDD supply, including declining legacy output | 3.029 ZB | 3.492 ZB | 4.010 ZB |

The central path reaches a shipment-weighted nearline average of 34.8 TB, not 45 TB across every drive; it comprises 876 EB from unchanged production, 2,184 EB from converted production, 334 EB from additional drive throughput and 98 EB of legacy HDD. [est.] Migration adds 1,159 EB relative to leaving the converted starting throughput at its old capacity, while holding the central migration rate and varying only cohort capacity gives 3.212–3.771 ZB of total HDD output.

The averaging convention above gives 53.9% conversion through the 2030 year versus 59.0% at its end, so substituting the latter would overstate central annual HDD supply by 110 EB even before any averaging adjustment to net drive production. [est.] Net 97.4m nearline drives remains a full-year-average assumption; the historical record does not prove the component throughput needed to deliver it.



### Demand and accounting checks

| 2030 demand case [est.] | NAND demand | NAND central balance | HDD demand | HDD central balance |
|---|---:|---:|---:|---:|
| Segmented moderation | 2.066 ZB | +8.3% | 3.422 ZB | +2.0% |
| Strong baseline | 2.520 ZB | -11.2% | 4.251 ZB | -17.9% |
| Strong + central media | 2.562 ZB | -12.7% | 4.397 ZB | -20.6% |
| Strong + mass media | 2.838 ZB | -21.2% | 5.045 ZB | -30.8% |

The full low/high supply envelope is 1.972–2.530 ZB NAND and 3.029–4.010 ZB HDD; the most supply-favourable NAND corner clears strong baseline demand by 0.4% but remains below the central-media overlay, while HDD remains 5.7% below strong demand even at its upper corner. [est.] The moderated path has no independently specified media allowance and consequently receives no separate media overlay; all strong-path media increments are inherited unchanged from the frozen predecessor model.

The calculation keeps 1,200 EB starting NAND output, 2,050 EB total HDD, 90m nearline units and 150 EB legacy HDD; NAND's opening desired demand remains 1,200/0.955 EB, net NAND wafers grow 20% in total rather than annually, nearline throughput reaches 97.419m units and legacy output falls to 98.415 EB. [est.] All net-throughput endpoints denote full-year-average 2030 production; the annual migration paths cannot generate an installed-fleet forecast without separate annual throughput, density, stock and retirement assumptions.

## Contradiction Check

| Claim tested | Contrary evidence or limitation | Treatment |
|---|---|---|
| Majority bits means most old wafers were converted | Denser wafers can reach half the bits at only 33–40% wafer share under the illustrative 1.5–2× ratio [est.] | Historical bit crossover is evidence for adoption, not a direct physical-conversion observation |
| Historical fast PMR proves the same HAMR timeline | HAMR introduces different head/media processes; WD and Toshiba have alternative recording paths and later ramps | Slower HDD planning rate; no conversion percentage labelled as HAMR penetration |
| A new generation compounds output across all wafers annually | Only converted and genuinely additional throughput receive the endpoint density | No repeated density, QLC or project-addition multiplier |
| Four years of 25% conversion means 100% migration | The rate applies to the remaining old cohort | 68.4% at end-2030 and 63.1% averaged through that year [est.] |
| Central moderation surplus ends present shortages | Results are conditional 2030 aggregate endpoints, not current qualified enterprise availability | Retain current supply/qualification questions and do not change investment decisions |
| Historical conversion guarantees abundance | Yield, longer tool cycles, power, component bottlenecks and customer qualification can delay saleable output | Retain low-migration stresses and independent density/net-throughput sensitivities |

The strongest case against the update is that bonded NAND and denser head/media processes consume sufficient tool time, space or qualification effort to make past output transitions poor analogues; the planning prior would need to slow if supplier-weighted qualified production persistently lagged the selected path, while broad migration that achieves less good-bit uplift than assumed would invalidate the density calibration even if nominal node adoption met the schedule. The central end-2028 migration checkpoints are 43.8% NAND and 36.0% HDD of the starting throughput, both analyst assumptions to test rather than supplier commitments. [est.]

## Framework / Mental Model

[[Mental Models/Generalist - Overview]] [G-10] supplies an adversarial outside view against both near-frozen-capacity scarcity and automatic whole-base density compounding; [[Mental Models/Industry - Semiconductors]] #4 tests competitive pressure to migrate, #3 tests margin normalisation when delayed supply arrives, and #19 requires operating throughput and qualified output rather than capex alone. These are hypotheses and monitoring questions, not conclusions about portfolio conviction.

## Model and provenance

- [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/historical-conversion-model.py]] reproduces the calculation from a SHA-256-locked predecessor; [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/model-results.json]] retains all assumptions, unrounded cases, preserved fixed-share sensitivities and reverse requirements.
- [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/annual-conversion-paths.csv]], [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/supply-scenarios.csv]] and [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/2030-balance.csv]] contain 24 annual migration rows, 18 supply combinations and 72 demand balances. [est.]
- [[Research/2026-09-07 - NAND HDD Fab and Retrofit Reconciliation - synthesis]] and [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/model-results.json]] remain unchanged historical source records; their fixed-share cases are retained, but their lack of a selected planning case is superseded for the live macro analysis by this note.
