---
date: 2026-10-21
tags: [research, AI Infrastructure, Data Center Power & Cooling, Compute & AI Compute Accelerators, SPCX, NVDA]
sector: Compute & AI Compute Accelerators
ticker: SPCX
source: 'https://blockspace.media/insight/spacex-targets-compute-expansion-2027'
source_type: news
propagated_to: ['SPCX', 'NVDA']
---

<!-- vault_filename: 2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news.md -->

# SpaceX Targets Compute Expansion in 2027: 10 GW Incremental, 440k Rubin Cluster

## Thesis Delta

Consensus, anchored on Morgan Stanley's 17 October call that hyperscaler capex growth is peaking ([[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]), treats 2027 as the year AI build growth slows. On the 20 October Q3 call, SpaceX alone set a "highly confident" target of +10 GW in 2027, against roughly 2.5–3 GW at the end of 2026. That is about a 4–5x step in one year from one buyer, and most of it is Vera Rubin. For [[Theses/NVDA - Nvidia]] this is a named 2027 Rubin demand floor that the peaking-capex narrative does not price. For [[Theses/SPCX - SpaceX]] the new point is not the size but the mismatch the call made explicit. SpaceX is pre-building 20 GW of power and cooling to reach 10 GW of GPUs, and it is funding the build with near-spot, short-tenor rentals (Google's CSA can be cancelled on 90 days' notice after 31 December). The thesis question therefore moves from "can they build it?" to "who carries the depreciation if $/W pricing rolls over?" Conviction-trigger touch: this is a flag only, and no thesis conviction or status changes.

## Summary

Blockspace's William Foxley (21 October 2026) reports the forward-looking part of SpaceX's third-quarter call, which was broadcast from the Starlink factory in Bastrop, Texas. The core claim is Musk's: SpaceX expects to bring 10 GW of incremental AI compute online in 2027, and he "would be surprised" if it ended 2027 with less than 13 GW. The plan includes a 440,000-unit Vera Rubin training cluster targeted for the end of Q2 2027, which Musk says will make Grok "potentially the best model, but certainly … extremely competitive." These targets are new. The results themselves (1.7 GW nameplate at 30 September, Q3 capex $19.6B, the Q1'27 revenue guide) were already filed in [[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]]. This note covers only what the call added on 2027 scale, the binding constraint, and how SpaceX intends to get past it.

The mechanism Musk describes is that power and cooling equipment, not chips, sets the pace. To keep the GPU rollout from being gated, SpaceX will aim for 20 GW of incremental power and cooling infrastructure in 2027, so that capacity runs "far in excess of what is needed to turn the GPUs on." He then walked that back in Q&A. "If everything goes right" the plan reaches about 23 GW in total, but he does not expect everything to go right, and so commits only to "highly confident of 10." He called the power plan "highly proprietary" and disclosed one lever: SpaceX is casting turbine blades and vanes in its rocket-engine foundry. Suppliers have told SpaceX these parts arrive 12–18 months behind the rest of a turbine, so making them in-house pulls power forward by that much. Solar, wind and factory-built modular inference clusters with integrated power and cooling are also under consideration.

The financing and commercial framing comes from CFO Bret Johnsen and Musk. Johnsen says new deployments pay back in under a year at current pricing, which is running slightly above the top of the $30–50 per watt range discussed in Q2. The investment-grade rating gives SpaceX access to "a number of available pools of debt capital" alongside operating cash flow. Super Intelligence posted about $7.6B of Q3 revenue and $5B of adjusted EBITDA. Musk says compute is split about 50/50 between internal use and third-party rental, and SpaceX deliberately rents at near-spot rates rather than locking in long-term prices. The largest disclosed customer, Google, pays $920M a month from October 2026 through June 2029 for about 110,000 Nvidia GPUs, terminable by either side on 90 days' notice after 31 December.

The call transcript (Motley Fool) and TSN's write-up add qualifiers that Blockspace compresses. Musk first said he was "fairly confident" of 10 GW and only later "highly confident." He put a >20 GW compute outcome at "a non-zero possibility, maybe … a small possibility." He said the 50/50 split could move 60/40 either way. He argued that short contracts are a bet that "the value of compute per watt will increase over time," citing renewals that are pricing at higher $/W and H100s renting above their launch rates, and he floated a possible six-month payback in 2027. Johnsen put end-October nameplate at "nearly 2.2" GW, which differs from Blockspace's "nearly 2 GW." The transcript is also inconsistent on deployment pace. The prepared remarks say ~200,000 GB300s a month, while a Q&A line and the Fool's data box say 20,000. TSN quotes a later 220,000.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| 2027 incremental compute target | **+10 GW** ("highly confident"; first said "fairly confident") | [2 sources: blockspace.media, transcript] |
| End-2027 total compute | **≥13 GW** ("surprised if less") | [2 sources: blockspace.media, transcript] |
| Stretch case | >20 GW compute online in 2027 = "small", "non-zero" possibility | [transcript] |
| 2027 power & cooling build plan | **+20 GW** incremental (~23 GW total "if everything goes right") | [2 sources: blockspace.media, transcript] |
| Vera Rubin training cluster | **440,000** units by end-Q2 2027 | [3 sources: blockspace.media, transcript, tsnmedia.org] |
| Nameplate compute, 30 Sep 2026 | 1.7 GW (Q2: 1.4 GW, Colossus II build) | [transcript; IR] |
| Nameplate, end-Oct 2026 | "nearly 2.2 GW" (Johnsen); Blockspace says "nearly 2 GW" | [conflict: transcript vs blockspace.media] |
| Nameplate, end-2026 | 2.5–3 GW (Memphis + Southaven) | [2 sources: blockspace.media, transcript] |
| GPU deployment pace | ~200,000 GB300/month through 2026, held in 2027 (mostly Rubin); transcript also shows 20,000, TSN 220,000 | [conflict: 3 sources] |
| Q3 capex / Q4 capex guide | $19.6B / **$35–40B** | [2 sources: blockspace.media, transcript] |
| Q4 guide annualised | ~$140–160B run-rate | [est.] |
| Compute pricing | Slightly above top of $30–50 per watt range (Q2 framing) | [2 sources: blockspace.media, transcript] |
| Payback on new deployments | <1 year now; "not impossible" 6 months in 2027 | [transcript] |
| Super Intelligence Q3 | ~$7.6B revenue, ~$5B adj. EBITDA (~66% margin) | [blockspace.media; margin est.] |
| Internal vs rented compute | ~50/50, could shift 60/40 either way | [2 sources: blockspace.media, transcript] |
| Google CSA | $920M/month, Oct 2026–Jun 2029, ~110k Nvidia GPUs; 90-day termination after 31 Dec 2026 | [web: blockspace.media] |
| Google CSA implied rate | ~$8.4k per GPU-month (~$11.5/GPU-hour) | [est.] |
| Turbine blade/vane lag | 12–18 months behind rest of turbine (supplier claim) | [transcript] |
| Implied 2027 GPU adds at 200k/month | ~2.4M GPUs ≈ 5–6 GW at ~2–2.5 kW facility power per GPU | [est.] |
| 440k Rubin cluster power | ~1 GW at ~2–2.5 kW per GPU | [est.] |

Arithmetic cross-check [est.]. Q3 added ~0.3 GW (1.4 to 1.7 GW). The Q4 guide adds ~0.8–1.3 GW, which matches ~600k GPUs over three months at the 200k pace and does not match 20k. So 200k is the coherent figure. Holding that pace through 2027 delivers only about half of the 10 GW, so the "highly confident" target needs the monthly rate to roughly double in 2027, or else counts power-ready halls as "compute." That is exactly the energised-vs-nameplate definition gap already open on the thesis.

Vault links: [[Theses/SPCX - SpaceX]] (primary), [[Theses/NVDA - Nvidia]], [[Sectors/Data Center Power & Cooling]], [[Sectors/Compute & AI Compute Accelerators]], [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]], [[Macro & Technology/Sustainability of AI Capex]], [[Macro & Technology/AI Datacenter Financing Mechanism Design]]. Prior notes: [[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]] (results), [[Research/2026-09-27 - NVDA SPCX - Musk Colossus 2 1p21M Nvidia GPUs YE - news]], [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]], [[Research/2026-10-07 - SPCX NBIS NVDA - Morgan Stanley 300 TD Cowen 200 AI Leasing Per Watt - analyst-report]], [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]], [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]], [[Research/2026-10-21 - Insight Surface Scan]].

## Contradiction Check

**[[Theses/SPCX - SpaceX]]: challenges the nameplate definition and the CSA-duration assumption, and supports the speed-of-build edge.** The 1.4 GW figure carried in the thesis (spcx-nameplate) is confirmed as the Q2 Colossus II nameplate, not energised load. Going from 1.4 to 2.5–3 GW in two quarters is a genuine inflection that the thesis treated as an unproven option on 13 August. The 2027 target is the first time management has quantified the AI campus at a scale (13 GW) that would dominate group value, so the "AI is an option, Connectivity/Falcon is the residual" framing behind the High→Medium sleeve pressure is now stale in the bull direction. Against that, the call makes the funding structure more fragile, not less. Spot-rate renting plus a 90-day-terminable Google CSA means SpaceX keeps 100% of the $/W price risk on a ~$150B+/yr build [est.]. Musk explicitly bets that $/W rises with model quality. This is the 21 October Surface Scan's #1 issue (Anthropic's non-cancellable $450B S-1 commitments versus SPCX's 90-day CSAs), and the call strengthens it, so it belongs in the pre-26 October $stress-test. A refuting print would be energised capacity well below 2.5 GW at year-end, or a renewal at lower $/W.

**[[Theses/NVDA - Nvidia]]: supports the Rubin-ramp leg.** A 440k Rubin cluster by mid-2027, plus a 2027 deployment run "primarily Vera Rubin" at ≥200k GPUs a month, is about 2.4M+ Rubin-class GPUs from one customer [est.]. That directly counters the 17 October Morgan Stanley capex-peaking read, but only to the extent SpaceX can energise them. Musk's own framing (power, not chips, is the limit) is a reminder that Nvidia's 2027 shipments to SpaceX are bounded by turbines and cooling, not by allocation. The Rubin-delay risk is unchanged, because nothing on the call addresses Rubin timing.

**Power supply chain: supports [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]].** The supplier claim that blades and vanes run 12–18 months behind the rest of the turbine is a specific, citable bottleneck. SpaceX's in-house casting answer is credible but unverified, and the 20 GW plan is explicitly not a commitment. One timing inconsistency should be logged. The call aims for volume production at Terafab Gibbons Creek around Q3 2028 (TSN, transcript), while the 19 October Terafab note carries a mid-2030 volume fab. The Terafab note should record both dates rather than pick one.

This is not a low-signal confirmation. It moves the SPCX debate from build capacity to contract tenor and depreciation. Action for $sync: Log on SPCX and NVDA, plus a Recent Research line on Data Center Power & Cooling. No conviction or status change.

## Source Excerpts

> "I'm not saying we'll have 20 gigawatts of power. I'm saying we have a plan where, if everything goes right, we'll have 20 gigawatts of incremental power, I should say, next year. So 23 gigawatts roughly in total. Now, I don't expect everything to go right. That's why I said I'm confident of 10, highly confident of 10 next year." (Musk, via Blockspace)

> "At current pricing, new compute deployments are generating a payback of less than a year." (Johnsen, via Blockspace)

> "Our belief is that the value of compute per watt will increase over time, not decrease." (Musk, transcript)

> "We're also planning to have the most powerful training cluster online by the end of Q2, which will be 440,000 Vera Rubin computers deployed for optimal training." (Musk, transcript)

Also reported by: https://tsnmedia.org/musk-spacex-compute-terafab-targets/ and https://www.fool.com/earnings/call-transcripts/2026/10/20/spacex-spcx-q3-2026-earnings-call-transcript/ (both used above for the qualifiers and the pace discrepancy).
