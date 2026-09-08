---
date: 2026-09-07
tags: [research, synthesis, NAND, HDD, supply-demand, semiconductors]
status: active
sector: NAND Memory & Storage
tickers: [SNDK, 285A, 000660]
source: https://www.sec.gov/Archives/edgar/data/2023554/000162828026057406/sndk-20260703.htm
source_type: synthesis
propagated_to: []
---
# NAND/HDD Conversion and Supply–Demand: Correction Record

## Thesis Delta

The original forecast applied approximately 84% growth in good bits per NAND wafer and 94% in average nearline HDD capacity without a supplier-weighted conversion schedule; replacing those assumptions with the user's limited-conversion exercise reduces 2030 annual supply to 1.62–1.80 ZB for NAND and 2.38–2.63 ZB for all HDD, leaving demand/supply gaps even before further AI-media upside. [est.] The updated analysis is integrated into [[Macro & Technology/AI Generated Media and Storage]], while the original [[Research/2026-09-06 - NAND HDD and AI Media to 2030 - synthesis]] and its model files remain immutable.

For [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]] and [[Theses/000660 - SK Hynix]], this strengthens the conditional scarcity case if technology migration is genuinely restricted, but it does not establish the probability of that restriction or warrant a conviction change; the next research input is production converted, transferred and retired, rather than a count of new factory buildings, and individual-thesis/sector propagation remains pending.

## Summary

The accounting improvement is to separate unchanged production, upgraded or replacement production, and net additional throughput, then give the higher storage intensity only to the last two cohorts; the original formula of units multiplied by weighted capacity remains correct, but the weighted capacity increase must emerge from migration assumptions rather than be inserted as an unexplained industry-wide growth rate. New buildings can house replacement NAND throughput, and HDD assembly can deliver more exabytes without more finished drives, so low net unit growth does not itself identify a low technology-conversion share.

Holding demand and AI-media assumptions unchanged exposes the economic consequence of the constrained supply case, with large desired-purchase shortfalls requiring some combination of faster conversion, additional throughput, storage efficiency, demand moderation or price adjustment; because the model has no fitted market-clearing response, the resulting gaps measure incompatible operating assumptions rather than a forecast that all desired purchases remain outstanding indefinitely. The production-cohort arithmetic is high confidence, whereas both the old broad-conversion outcome and the new restricted-conversion endpoints have low confidence as precise industry forecasts until supplier mix and qualification schedules are reconciled.

## Evidence

### Operating evidence changes the interpretation of factory additions

| Disclosure | Source and scope | Consequence |
|---|---|---|
| Sandisk identifies K1, Y7 and K2 primarily as cleanroom space for transitioning existing wafer capacity to newer nodes [10-K] | [FY2026 filing, Note 10](https://www.sec.gov/Archives/edgar/data/2023554/000162828026057406/sndk-20260703.htm) | Gross output in a new building cannot all be added to retained output from the production it replaces |
| BiCS9 combines the BiCS8 array with BiCS10-based CMOS; BiCS10 QLC has 60% higher density than BiCS8 [IR] | [Sandisk Investor Day](https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026) | Generation labels are not a global layer-count series; the density comparison has a specific product baseline |
| Seagate targets HAMR at 70% of its nearline exabytes by end-FY2027, while describing flat units and longer HAMR cycle time [transcript] | [April 2026 call, pp.15–16](https://s24.q4cdn.com/101481333/files/doc_financials/2026/q3/CORRECTED-TRANSCRIPT_-Seagate-Technology-Holdings-Plc-STX-US-Q3-2026-Earnings-Call-28-April-2026-5_00-PM-ET.pdf) | Flat drive units are compatible with substantial conversion; an exabyte share is not a global unit share |
| WD plans 40 TB ePMR volume output in H2 2026 and HAMR ramp in 2027, using a common architecture [IR] | [WD roadmap](https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-02-03-western-digital-accelerates-storage-innovation-for-ai-era) | Capacity growth does not require all production to move to HAMR or to new assembly factories |

### Explicit supply cohorts

For NAND, let `g` be net wafer-throughput growth, `r` the share of starting throughput converted and `d` the new cohort's good bits relative to the starting industry average; supply becomes `S₀ × [(1−r) + r×d + g×d]`, with conversion including replacement production transferred to a new building and net wafer growth measured after retirements and process-time constraints.

For HDD, nearline output becomes `U₀×(1−r)×T₀ + U₀×r×Tnew + (U₁−U₀)×Tnew`, with the separate legacy category added afterwards; this definition freezes the remaining production mix rather than asserting that it contains no existing HAMR/ePMR products, and the conversion share concerns annual manufacturing throughput rather than the installed fleet.

| Input or output [est.] | NAND | HDD |
|---|---|---|
| Starting annual output | 1,200 EB | 1,900 EB nearline + 150 EB legacy |
| Net physical throughput addition | 20% more array wafers; exact user assumption versus the original 20.3% | 90m → 97.4m nearline units, +8.2% |
| Existing throughput converted | 5–10% | 5–10% |
| New/converted cohort intensity | 1.6–2.0× 2026 industry-average good bits/wafer | 40–50 TB versus the starting 21.1 TB average |
| Unconverted production | Fixed starting good bits/wafer | Fixed starting average TB/drive |
| Legacy category | Not separate | 10% annual bit decline, reaching 98.4 EB |
| Annual supply in 2030 | 1,620–1,800 EB, +35–50% | 2,380–2,629 EB all-HDD, +16–28% |
| Supply CAGR over four years | 7.8–10.7% | 3.8–6.4% |

The new NAND cohort's multiplier already includes its yield and logical mix, and the HDD capacity is a shipment-weighted average for that cohort rather than a maximum product specification; no separate industry-wide density uplift is layered on top, and no new annual conversion timing is invented from the endpoint assumptions.

### Demand held fixed; incremental media counted once

| 2030 desired annual purchases [est.] | NAND demand | NAND shortfall under limited conversion | HDD demand | HDD shortfall under limited conversion |
|---|---:|---:|---:|---:|
| Baseline, including embedded AI media | 2,520 EB | 720–900 EB; 28.6–35.7% | 4,251 EB | 1,622–1,871 EB; 38.1–44.0% |
| Central media, net of embedded allowance | 2,562 EB | 762–942 EB; 29.7–36.8% | 4,397 EB | 1,767–2,017 EB; 40.2–45.9% |
| Mass adoption, net of embedded allowance | 2,838 EB | 1,038–1,218 EB; 36.6–42.9% | 5,045 EB | 2,415–2,665 EB; 47.9–52.8% |

Shortfall percentage is `(demand−supply)/demand`, not the percentage by which supply must increase; the central increments remain approximately 42 EB NAND and 146 EB HDD, versus 319 EB and 794 EB in mass adoption, with the original 50 EB NAND embedded-media allowance and corresponding HDD allowance unchanged. [est.] Both industries are already short under the restricted supply assumptions, so an HDD-to-flash substitution would compete for scarce NAND rather than absorb an available NAND surplus.

With the higher-intensity endpoints held fixed, covering baseline demand requires approximately 70% of starting NAND throughput to convert to 2.0× good bits and approximately 72% of starting HDD throughput to move to a 50 TB average, versus approximately 73% and 78% respectively with central media; these are reverse-engineered requirements and do not establish that either migration will occur. [est.]

### Reproducibility and scope

- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/conversion-model.py]] computes supply cohorts, demand balances, absorption CAGRs and required conversion shares, using only the Python standard library and refusing to overwrite generated output files.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/model-results.json]] records the original source hash, exact inputs, unrounded outputs and tests; [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/supply-cohorts.csv]] separates unchanged, converted and additional production, while [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/2030-balance.csv]] crosses those cases with every original media-demand scenario.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/demand-paths.csv]] preserves original annual demand and media increments exactly, checked against [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]]; original source SHA-256 is `12fadb2a358a16adc03a8e122cb46cfde3970a72a81847c06a4cb23189e4ef6c`.

To reproduce without overwriting this immutable bundle, pass a new absolute output directory to the script's `--output` argument; tests cover cohort reconciliation, no-conversion and full-conversion limits, demand preservation, source-file integrity and inversion of conversion requirements, but do not validate the economics or assign probabilities to scenarios.

## Contradiction Check

The strongest objection to the revised shortage case is the assumption that most existing production holds its starting storage intensity throughout the period, since new cleanroom capacity can replace older NAND lines and HDD roadmaps explicitly anticipate capacity migration at stable drive units; Sandisk's and Seagate's disclosures therefore challenge interpreting limited in-place retrofits as limited economic conversion, although neither provides a complete global migration schedule.

The demand side is also conditional: public industry outlooks already contain AI, the specific NAND bit-growth CAGR remains an analyst modelling choice, and higher prices can suppress consumer storage content or encourage colder libraries and better occupancy; retaining all original demand assumptions isolates the supply change but does not make those desired-purchase quantities achievable under restricted output. Future corrections belong in a new research record, with no automatic change to thesis conviction, status or portfolio weights.

## Framework / Mental Model

[[Mental Models/Industry - Semiconductors]] #19 (operating throughput rather than equipment orders) and #4 (technology competition) challenge a forecast that equates factory construction with net output, while [[Mental Models/Generalist - Overview]] [G-10] requires the conservative supply case to beat normal product migration rather than win by appearing cautious; the existing [[Mental Models/Lens - Automation & AI Readiness]] retention hypothesis remains conditional on actual purchased bytes and storage placement, not the usefulness of persistent AI context.
