---
date: 2026-11-08
tags: [research, daily-intel-triage, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, SPCX, NVDA, Colossus, Southaven, power, turbines]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://airtrain.ai/ai-news/xai-colossus-expansion-2-gw-capacity-and-1-million-gpus'
source_type: news
propagated_to: [SPCX, NVDA]
---

<!-- vault_filename: 2026-11-08 - SPCX NVDA - xAI Colossus Expansion 2 GW Capacity and 1 Million GPUs - news.md -->

# xAI Colossus Expansion: 2 GW Capacity and 1 Million GPUs

## Thesis Delta

Consensus, set by the 20 October Q3 call and Musk's 31 October cluster map, holds that the Memphis–Southaven campus is a ~1.2M-Blackwell, 2.5–3 GW end-Q4 build, rented about half to Anthropic and Google. This airtrain.ai recap (published 8 November 2026) adds no new primary datapoint that moves that view. Its headline numbers point backwards. "Nearly 2 GW" is *projected* capacity across three sites, below the company's own end-Q4 target. Its own table lists ~555k GPUs against a "1 million" headline. The financing figures ($12B debt for Colossus 2, $10B equity at a $50B valuation) date from before xAI was folded into SpaceX. For [[Theses/SPCX - SpaceX]], the one useful thing is that it restates the **power-permitting** risk (62 turbines described as unpermitted, the EPA closing the portable-turbine loophole in January). That bears on the "Does the power architecture hold at 2 GW+?" open question, not on GW count. For [[Theses/NVDA - Nvidia]] it is a stale volume restatement. Conviction-trigger touch: the SPCX YE26 ≥2 GW / <2 GW nameplate legs are touched only rhetorically, because "~2 GW projected" is neither energised nor on the 1.4 GW definition. Nothing fired. This is flag-only, and conviction and status are unchanged for both theses.

## Summary

The article reports that xAI bought a third facility in Southaven, Mississippi, to take the Colossus complex (the original Memphis site, Colossus 2 and the new Southaven building) to "nearly 2 gigawatts". It says the Greater Memphis Chamber confirmed a target of "at least 1 million GPUs", described as a tenfold increase over previous targets. It quotes xAI engineer Brent Mayo on "accelerating progress at an unprecedented pace" and Megapack grid stabilisation. It also says Nvidia, Dell and Supermicro plan Memphis operations. On power, it says that "as of early March" xAI ran 62 natural-gas turbines, 27 of them in Southaven generating up to 495 MW, many unpermitted. It says the EPA closed the portable-turbine pre-construction-permit loophole in January, and that 168 Tesla Megapacks smooth GPU load spikes. On hardware, it says Colossus 2 houses ~110k GB200 and ~440k GB300, drawing ~946 MW of IT load against a 1 GW company rating, all liquid-cooled. It repeats the 122-day Colossus 1 build, Musk's "19 days" from installation to training, and Jensen Huang's "superhuman" quote. On money, it cites $12B of debt sought for Colossus 2, $10B of equity raised ("$11 billion this year at a valuation of $50 billion", Sequoia and a16z), Anthropic leasing all of Colossus 1 plus part of Colossus 2 for **$1.25B/month through May 2029**, and Google contracting ~110k GPUs at **$920M/month from October**. It closes on water use (13M gal/day planned versus 1.5M today) and asks whether permitting will delay "the full activation of the 1 million GPU target".

**Internal inconsistencies, flagged rather than smoothed.** (1) **GPU count.** The lede and close say "at least 1 million GPUs", but the article's own table says "Planned GPU Count ~555,000 … across sites". That table figure matches its Colossus 2-only split (110k GB200 + 440k GB300 = 550k) and does not cover three sites. Neither number matches Musk's 31 October "around 1.2M Blackwells" for Colossus 2 alone by year-end ([[Research/2026-10-31 - SPCX NVDA - SpaceX Next AI Supercomputers Gun Range and Spam Colossus 2 1p2M Blackwells by Year End - news]]). The ~550k figure is consistent with the vault's late-September installed base ([[Research/2026-09-27 - NVDA SPCX - Musk Colossus 2 1p21M Nvidia GPUs YE - news]]), which suggests the article draws on September-era reports [est.]. (2) **Power.** "~2 GW" is labelled *Projected Total Capacity* and is the sites' "target" power draw. It is not energised load, and the only metered figure is Colossus 2's ~946 MW IT. The company printed 1.7 GW at 30 September and guided 2.5–3 GW for end-Q4 ([[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]]), so the article's 2 GW is *below* the company's own target, not an upside surprise. (3) **Turbines.** The text says "many" turbines are unpermitted, but the table says all 62 are. The count is dated "early March", eight months stale. (4) **Financing.** "$10B equity, bringing total fundraising this year to $11B at a $50B valuation" is an xAI-standalone figure that predates the SpaceX consolidation (SPCX trades at ~$1.9T in total). The $12B Colossus 2 debt is not reconciled to the $40B GPU debt deal already logged ([[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]]). (5) **Tenant economics.** Anthropic at $1.25B/month through May 2029 is the August framing ([[Research/2026-08-30 - NVDA AVGO SPCX - Anthropic MatX Talks Custom Silicon Hedge - news]]). It conflicts with the S-1's later ~$3.1B/month at full delivery, cancellable 90 days after early 2027. "Monthly spending reported near $1 billion" is unattributed and fits neither lease. (6) The "tenfold increase over previous targets" claim has no stated base.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Campus capacity | "nearly 2 GW", *projected*, three facilities | [1×: airtrain.ai] |
| GPU target (narrative) | "at least 1 million" | [1×: airtrain.ai citing Greater Memphis Chamber] |
| GPU count (article table) | ~555,000 | [1×: airtrain.ai] |
| Colossus 2 mix | ~110k GB200 + ~440k GB300 (~550k) | [1×: airtrain.ai, "recent reports"] |
| Colossus 2 YE26 (company) | ~1.2M Blackwells | [vault: 2026-10-31 note, Musk on X] |
| Colossus 2 IT load / rating | ~946 MW / 1 GW | [1×: airtrain.ai] |
| Company nameplate | 1.7 GW at 30 Sep; 2.5–3 GW end-Q4 target | [vault: 2026-10-20 earnings note] |
| Gas turbines | 62 total; 27 in Southaven, up to 495 MW; "as of early March" | [1×: airtrain.ai] |
| Megapacks | 168 | [1×: airtrain.ai] |
| Water | 13M gal/day planned vs 1.5M current | [1×: airtrain.ai] |
| Colossus 2 debt sought | $12B | [1×: airtrain.ai] |
| Equity | $10B raised; $11B YTD at $50B valuation (pre-consolidation) | [1×: airtrain.ai] |
| Anthropic lease | $1.25B/month through May 2029 | [1×: airtrain.ai]; matches [vault: 2026-08-30 note] |
| Anthropic at full delivery (S-1) | ~$3.1B/month; 90-day cancel after early 2027 | [vault: 2026-10-31 note] |
| Google lease | ~110k GPUs, $920M/month from October | [1×: airtrain.ai]; matches [vault: 2026-09-04 note] |
| Colossus 1 build | 122 days; 19 days install-to-training | [1×: airtrain.ai] |
| Implied all-in power per GPU, Colossus 2 | ~1.7 kW (946 MW / ~550k) | [est.] |

## Contradiction Check

**[[Theses/SPCX - SpaceX]] Conviction Triggers (YE26 nameplate ≥2 GW HIGH / <2 GW LOW).** Neither leg is touched in substance. The article's "~2 GW" is projected and site-level. It is not on the energised 1.4 GW definition, and it undershoots the company's own 2.5–3 GW end-Q4 guide, so it neither confirms the HIGH leg nor signals a miss. It should not be logged as a nameplate datapoint.

**SPCX open question: "Does the power architecture hold at 2 GW+?"** This is the only real contribution, and it *challenges* the thesis. The article restates that the campus runs on 62 gas turbines it calls unpermitted, against an EPA rule change in January that removed the portable-turbine exemption. That reinforces the existing Memphis turbine-removal-by-2027 constraint and the ~1.2 GW of temporary Southaven turbines due to retire Mar–Jul 2027 ([[Research/2026-10-26 - SPCX NVDA NBIS - Measured AI SpaceXSI Compute Ramp Highly Confident 13 GW YE2027 - deep-dive]]). Activation risk sits with power permits, not GPU delivery. The data is stale (March), and the Memphis council's rejection of an 18-month pause ([[Research/2026-10-24 - SPCX - Memphis City Council Rejects 18-Month Data Center Pause - news]]) cuts the other way. Net, this is a reminder, not new evidence.

**SPCX Non-consensus Insight #2 (CSA duration vs depreciation; tenant-competitor).** The article supports the consensus read because it presents the Anthropic and Google leases as revenue diversification. It does not mention the 90-day post-ramp termination rights, so it understates the duration risk the thesis is built on. Its Anthropic "through May 2029" term is superseded by the S-1 disclosure (non-cancellable windows ending Jan/Mar 2027, per [[Research/2026-11-02 - SPCX NVDA NBIS AVGO - Anthropic Amended S-1 Q3 17B Revenue 895B Commitments - news]]). `$sync` should not restate the 2029 date as contract duration.

**[[Theses/NVDA - Nvidia]] (Blackwell demand durability).** This is a low-signal confirmation. The ~550k GB200/GB300 Colossus 2 base is already in the vault, and the Nov–Dec GB300 adds (Gun Range, Spam) are not mentioned. Nvidia setting up operations in Memphis is unquantified. There is no pricing, margin or attach data.

Honest read: a low-signal aggregator recap that mixes stale 2025–early-2026 facts with a fresh date. It challenges nothing beyond restating permitting risk. Mental-model trigger (hypothesis for `$sync`): Industry-Semis #1 bottleneck pricing. Power permits, not GPUs, are the binding constraint on activation.

## Source Excerpts

> "The Greater Memphis Chamber confirmed that the project aims to house at least 1 million GPUs, a tenfold increase over previous targets." — airtrain.ai

> "Planned GPU Count | ~555,000 | NVIDIA chips across sites" — airtrain.ai (table)

> "As of early March, xAI operates 62 natural gas turbines across its facilities, including 27 units in Southaven that generate up to 495 MW. However, many of these turbines are currently unpermitted." — airtrain.ai

> "Anthropic leasing all of Colossus 1 and part of Colossus 2 for $1.25 billion per month through May 2029. Google has secured a separate contract for about 110,000 GPUs at $920 million per month starting in October." — airtrain.ai

> "Will the regulatory permitting process ultimately delay the full activation of the 1 million GPU target?" — airtrain.ai
