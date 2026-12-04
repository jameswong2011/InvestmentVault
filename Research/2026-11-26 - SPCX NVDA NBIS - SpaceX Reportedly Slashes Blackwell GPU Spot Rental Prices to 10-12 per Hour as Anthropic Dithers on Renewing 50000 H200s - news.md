---
date: 2026-11-26
tags: [research, neoclouds, ai-compute, gpu-rental-pricing, SPCX, NVDA, NBIS, CRWV]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://wccftech.com/spacex-reportedly-slashes-blackwell-gpu-spot-rental-prices-to-10-12-hour-as-anthropic-dithers-on-renewing-its-compute-contract-for-50000-h200s/'
source_type: news
propagated_to: [SPCX, NVDA, NBIS, CRWV]
---

<!-- vault_filename: 2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s - news.md -->

# SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices To $10–12/Hour, As Anthropic Dithers On Renewing Its Compute Contract For ~50,000 H200s

## Thesis Delta

Consensus, reinforced by Nvidia's 17 Nov call (Hopper recontracted at up to 2x, B300 rates up more than 60% since introduction) and the Ornn index prints already in the vault, prices GPU rental as a seller's market in which every generation reprices upward and the neocloud collateral question is settled; this source implies that the largest new landlord in the category, [[Theses/SPCX - SpaceX]], is already cutting its small-cluster Blackwell spot quote by 20–35% to $10–12/GPU-hour and pre-marketing a ~50,000 H200 block for early 2027 at ~$5/GPU-hour, roughly a third below the mid-November Ornn H200 print, which is what a landlord does when it expects the tenant to leave and wants the replacement book filled before the asset sits idle. The evidence is a single circulating SemiAnalysis desk note relayed by two outlets, not a disclosed contract or a realised rate, so we read it as the first quoted-price crack in the 'scarcity premium' rather than proof of a pricing break; it touches the SPCX → LOW condition (first CSA termination cascade) and the CLOSE capital-recovery clock as a flag only, and touches NBIS's → LOW margin trigger (AI-cloud adj. EBITDA below 35%) only by read-through, with no NBIS repricing evidence in the source.

## Summary

Wccftech (Rohail Saleem, 25 Nov 2026, 09:12 EST, which is 01:12 on 26 Nov Sydney time, AEDT) reports a brief note from SemiAnalysis's institutional desk that it says is circulating in Chinese- and English-speaking circles, linked via two X posts rather than published by SemiAnalysis directly. The note claims Anthropic might not renew its contract with SpaceX for a cluster of around 50,000 H200 GPUs, that SpaceX has already begun offering that capacity to other customers with availability as soon as early 2027 at about $5 per GPU-hour, and that SpaceX has separately cut its Blackwell spot quote for small clusters from about $15.0–15.5 to $10–12 per GPU-hour, which brings small-cluster spot pricing into line with the large-cluster rates SpaceX already charges Anthropic and Google. Wccftech frames the cut as a sign that the GPU 'scarcity premium' is beginning to fade, while noting the same desk note reiterates SemiAnalysis's valuation baseline of about $50M per IT megawatt per year for GB300 capacity, roughly $12 per GPU-hour, so the new spot quote sits at or below the modelled baseline rather than collapsing through it. It places the move against a glut of compute capacity in Asia after BIS introduced an interim final rule requiring licences for advanced AI chips and servers shipped to Singapore, Malaysia, Indonesia, Thailand and Brazil.

The article sets the cut inside the running dispute over Anthropic's SpaceX relationship. Earlier in November (Wccftech, 11 Nov 2026, the second source used here) Anthropic executives reportedly told a select group of sell-side analysts that the SpaceX compute deal would not be extended beyond Q2 2027; Musk replied that SpaceX "would be happy to take the compute back" but that "the opposite is going to happen", and last week said Anthropic had told him its highest-probability outcome is an incremental 10 GW. The deal economics the outlet repeats are large: from December 2026 Anthropic is slated to pay SpaceX $3.1B per month, Anthropic was nearly a third of SpaceX's Q3 2026 revenue, and the current structure is worth $120.5B cumulatively through FY2029. The 11 Nov piece adds that SpaceX plans to exit 2026 with 2.5–3 GW and add about 13 GW by end-2027 (to ~20 GW), with 2027 compute capex expected at ~$390B ($30B per GW), and that Google pays SpaceX $920M per month for 110,000 Nvidia GPUs plus CPUs, memory and related components; it also cites Chamath Palihapitiya's musing that in a tighter market SpaceX could give Anthropic 90 days' notice and re-rent at two to three times the price, a scenario that this week's quotes run in reverse.

JKN (Lee Gyeo-rye, 25 Nov 2026), the third free source, carries the same SemiAnalysis-attributed cut and quantifies it as a 20–35% fall, while stressing that rental rates vary by tenor, volume and contract type, so a spot cut does not reprice reserved or large-cluster contracts. It adds that November price data still showed some Blackwell-series and high-end Nvidia rates holding or rising, that the SemiAnalysis one-year H100 contract rate rose ~38% from $1.70 (October 2025) to $2.35 per hour (March 2026), and that neoclouds are the businesses most exposed to a supply expansion, since remote-access rules may push chips previously leased to Chinese users back into the US market and Google's in-house accelerator shipments are expected to rise sharply next year. It cites CoreWeave's expectation of ~$10B of additional annual revenue if current prices hold on 300,000 Nvidia chips that can be re-leased as contracts end in 2027–2028, which is precisely the re-leasing assumption a falling quote curve would test.

## Evidence

| Item | Value | Tag |
|---|---|---|
| SpaceX Blackwell small-cluster spot quote, before | ~$15.0–15.50 / GPU-hour | [2 outlets, 1 upstream: wccftech.com, jkn.co.kr citing SemiAnalysis desk note] |
| SpaceX Blackwell small-cluster spot quote, after | $10–12 / GPU-hour | [2 outlets, 1 upstream] |
| Implied cut | −20% to −35% | [1×: jkn.co.kr]; arithmetic matches [est.] |
| Reference point | New spot ≈ SpaceX large-cluster rate to Anthropic, Google | [2 outlets, 1 upstream] |
| H200 cluster at renewal risk | ~50,000 GPUs | [1×: wccftech.com citing SemiAnalysis desk note; unverified] |
| H200 replacement quote | ~$5 / GPU-hour, availability early 2027 | [1×: wccftech.com citing SemiAnalysis desk note; unverified] |
| Ornn H200 index, mid-Nov 2026 (vault) | ~$7.75 / GPU-hour → $5 quote ≈ 35% below | [1×: tokenpost.com via vault note]; gap [est.] |
| H200 block revenue at $5, 100% utilised | ~$2.2B / year (50,000 × $5 × 8,760h) | [est.] |
| SemiAnalysis GB300 baseline | ~$50M / IT MW / year ≈ $12 / GPU-hour | [1×: wccftech.com citing SemiAnalysis] |
| Anthropic payments to SpaceX from Dec 2026 | $3.1B / month (~$37B annualised) | [1×: wccftech.com]; annualised [est.] |
| Anthropic share of SpaceX Q3 2026 revenue | nearly one third | [1×: wccftech.com] |
| Anthropic deal value through FY2029 | $120.5B cumulative | [1×: wccftech.com] |
| Anthropic extension stance (sell-side meeting) | not beyond Q2 2027 | [1×: wccftech.com, 11 Nov] |
| Musk counter-claim | Anthropic wants incremental 10 GW | [1×: wccftech.com, self-interested] |
| Google contract | $920M / month, 110,000 Nvidia GPUs + components | [1×: wccftech.com, 11 Nov] |
| SpaceX capacity plan | 2.5–3 GW YE26; +13 GW by YE27 (~20 GW) | [1×: wccftech.com, 11 Nov; conflicts with 10 GW / ~13 GW in 20 Nov piece] |
| SpaceX 2027 compute capex | ~$390B ($30B per GW) | [1×: wccftech.com] |
| SemiAnalysis 1-yr H100 contract rate | $1.70 (Oct 2025) → $2.35 (Mar 2026), ~+38% | [1×: jkn.co.kr citing SemiAnalysis] |
| CoreWeave re-lease upside | ~$10B annual revenue on 300,000 GPUs, contracts ending 2027–2028 | [1×: jkn.co.kr] |
| BIS interim final rule | licences for AI chips/servers to SG, MY, ID, TH, BR | [1×: wccftech.com] |

## Contradiction Check

- **[[Theses/SPCX - SpaceX]] (Key Non-consensus Insight 'Demand is printed; capital recovery is not, and the landlord competes with its own tenants'; → LOW 'first CSA termination cascade'; → CLOSE capital-recovery clock):** this **supports** the variant view that SPCX carries the shortest-duration paper in the category, because the reported behaviour (re-marketing an H200 block before Anthropic has formally declined, and quoting it at ~$5) is what a landlord does when the 90-day post-ramp exit is treated as live rather than theoretical, and it sharpens the CLOSE condition: if H200s re-let at a third below the current index, the capital-recovery clock on Hopper-era assets stretches unless D&A lives are short. It does **not** meet the → LOW trigger, since no termination has been executed and Musk's 10 GW claim stands against it; the size matters too, because a ~50,000 H200 block worth ~$2.2B a year at full utilisation is roughly 6% of the ~$37B annualised Anthropic run-rate [est.], so the H200 headline is a small slice of the exposure and the material question is whether the larger Blackwell/GB300 contract carries the same Q2 2027 horizon. Flag only.
- **[[Theses/NVDA - Nvidia]] (Bear Case / Key Non-consensus on rental-price durability and residual value; no `## Conviction Triggers` section exists):** this **challenges** the 17 Nov call narrative ([[Research/2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news]]) that rental prices are rising across generations, since the largest single new landlord is quoting Blackwell spot 20–35% lower and Hopper well below index for 2027 delivery; the qualifier is that the cut is a small-cluster spot convergence to an existing large-cluster rate and sits at the SemiAnalysis $12 baseline, so it is a premium fading rather than a price war, and it says nothing about Nvidia's own selling prices.
- **[[Theses/NBIS - Nebius Group]] (→ LOW 'AI-cloud adj EBITDA margin below 35%'; → CLOSE 'GPU-collateralised debt'; prepayment-funding differentiation vs [[Theses/CRWV - CoreWeave]]):** **read-through only**. A cheaper, well-capitalised landlord re-letting Hopper capacity at ~$5 sets a lower marginal clearing price for the neocloud spot book, which pressures margin on uncontracted capacity and the collateral values that GPU-backed lenders underwrite, but the source gives no NBIS or CRWV contract repricing, and JKN itself notes reserved contracts price differently. Relevant context: [[Research/2026-11-12 - NBIS NVDA CRWV - Nvidia GPU Rental Rates Rise With H200 Up Nearly 49pct in a Month - news]] and [[Research/2026-11-25 - NBIS NVDA CRWV - CoreWeave Bonds Hit Record Lows Wiping Out the Nvidia-Driven Rally - news]].
- **Overlap:** [[Research/2026-11-20 - SPCX NVDA NBIS 000660 - Musk Says Anthropic Wants an Additional 10 GW of Compute From SpaceX, Power Is the Limiting Factor - news]] already carries the Musk 10 GW quotes and the $3.1B / $120.5B deal economics; the new content here is the SemiAnalysis desk-note pricing (Blackwell spot cut, H200 ~$5 re-marketing). Mental-model triggers: G-6 pricing power (scarcity premium on a commoditising rental), G-7 ROIIC on Hopper-era capex, G-10 base rate for rental-asset pricing after supply catches up.

## Source Excerpts

> "SpaceX has also reportedly slashed its Blackwell GPU spot quote for small compute clusters from about $15.0–$15.5 per GPU-hour to $10–$12, aligning these rates with its quotes for large-scale clusters already serving major customers such as Anthropic and Google." (Wccftech)

> "The note asserts that SpaceX has already begun offering this compute capacity to other customers, with availability expected as soon as early 2027 and a quoted price of about $5 per GPU-hour." (Wccftech)

> "The note reiterates key assumptions in SemiAnalysis's valuation model, including a baseline of about $50 million per IT megawatt per year for GB300 capacity, equivalent to roughly $12 per GPU-hour." (Wccftech)

> "The price of relatively smaller spot contracts has come down to the level of large, long-term contracts." (JKN)

Second source (included in source_words): https://wccftech.com/anthropic-believes-its-partnership-with-spacex-wont-last-beyond-q2-2027-and-elon-musk-now-says-well-be-happy-to-take-the-compute-back/ (11 Nov 2026, linked in the primary). Third source (included in source_words): https://news.jkn.co.kr/editions/english/post/1122628 (25 Nov 2026). Also reported by: news.futunn.com (JavaScript-rendered, not extracted) and Google News syndications. The underlying SemiAnalysis desk note was not available in full and is cited only as relayed.
