---
date: 2026-11-30
tags: [research, daily-intel-triage, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, SPCX, NVDA, Colossus, TVA, Southaven, power, grid]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://cryptobriefing.com/spacex-colossus-2-tva-grid-power'
source_type: news
propagated_to: ['NVDA', 'SPCX']
---

<!-- vault_filename: 2026-11-30 - SPCX NVDA - Musk Colossus 2 TVA 500kV Grid Link Nearly 1GW - news.md -->

# SpaceX Colossus 2 Plugs Into TVA Grid Power for Nearly 1 GW

## Thesis Delta

Consensus reads Colossus 2 power as a turbine story that the grid had capped at ~300 MW of TVA approvals with 50–80% demand-response curtailment ([[Research/2026-11-14 - SPCX NVDA - xAI Colossus 2 Datacenter S-1 Filed 430MW vs 300MW TVA Grid - deep-dive]]), so the 1.2M-Blackwell YE26 target looked power-short; a 500 kV TVA tie-in announced on 29 November 2026, which Musk says adds 'almost a gigawatt', would roughly double the campus's deliverable power envelope (≈1.24 GW turbines plus ≈1 GW grid ≈ 2.2 GW [est.]) and is the first datapoint that closes the gap between filed load (430 MW) and the GPU target. The source grade matters, however: the ~1 GW is a Musk post, not a TVA board approval, and the only firm-power figure the article cites is >100 MW, so for [[Theses/SPCX - SpaceX]] this touches the Conviction Trigger 'YE26 nameplate ≥2 GW same-definition' as an enabling input only (energised transmission capacity is not installed-GPU nameplate), flag only, nothing fired.

## Summary

Crypto Briefing (Diego Almada Lopez, published 29 Nov 2026 20:26 UTC, 30 Nov 07:26 AEDT) reports that Musk announced on X on 29 November that SpaceX's Colossus 2 in the Memphis–Southaven area is now connected to the Tennessee Valley Authority grid through a 500 kV link that will add nearly one gigawatt of power to the cluster. Until now the site generated much of its own electricity with on-site natural gas turbines of up to about 1.24 GW, supplemented by smaller grid connections through TVA and Memphis Light, Gas and Water (MLGW); the article's mechanism is simply that a 500 kV line sits at the high-voltage end of the transmission system and is a much bigger pipe than the earlier feeds, and it stresses that the turbines are not being retired, the site still depends on a dedicated gas plant in Southaven, so the grid connection adds to the mix rather than replacing it. TVA separately approved new service agreements in 2026 totalling more than 100 MW of 'firm' power for specific buildings, which the article defines as supply the utility commits to deliver consistently rather than supply that can be cut when demand spikes elsewhere.

The second half restates the GPU arithmetic behind the power demand, with Nvidia GB200 and GB300 Blackwell parts as the installed base: about 110,000 GB200 at roughly 210 MW brought online in 91 days, then about 110,000 GB300 at about 220 MW in 64 days, for ~220,000 GPUs pulling ~430 MW, against a target of roughly 1.2 million Blackwells by the end of 2026, with current IT power estimates spanning 946 MW to 1.2 GW, which the article says places Colossus 2 among the first gigawatt-scale AI data centres. It frames the model as private capital paired with a utility, SpaceX funding the build and TVA supplying the transmission backbone and firm power agreements. The piece is a short news rewrite of the post with no new filing, no energisation date beyond the announcement, no firm-versus-interruptible split for the new ~1 GW and no cost.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| New TVA interconnection | 500 kV, 'almost a gigawatt of additional power' (Musk, 29 Nov 2026 18:32 UTC / 30 Nov 05:32 AEDT) | [1×: Musk X post via cryptobriefing.com] |
| TVA confirmation | 'Colossus 2 is now connected to the TVA grid', cites large-scale on-site battery storage; no MW figure in visible text (29 Nov 23:29 UTC / 30 Nov 10:29 AEDT) | [1×: X @TVAnews, outside source] |
| On-site gas turbines | up to ~1.24 GW; Southaven plant retained | [1×: cryptobriefing.com] |
| TVA firm power approved in 2026 | >100 MW for specific buildings | [1×: cryptobriefing.com] |
| GB200 cluster | ~110k GPUs, ~210 MW, 91 days | [1×: cryptobriefing.com] |
| GB300 cluster | ~110k GPUs, ~220 MW, 64 days | [1×: cryptobriefing.com] |
| Combined installed | ~220k GPUs, ~430 MW (~1.95 kW/GPU [est.]) | [1×: cryptobriefing.com] |
| YE26 target | ~1.2M Blackwell GPUs | [1×: cryptobriefing.com] |
| Implied power for 1.2M at same ratio | ~2.3 GW IT [est.] | vault arithmetic |
| Current IT power estimates | 946 MW – 1.2 GW | [1×: cryptobriefing.com] |
| Turbine + new grid envelope | ~2.2 GW gross [est.] | vault arithmetic |

## Contradiction Check

- **[[Theses/SPCX - SpaceX]] → Outstanding Question 'Does the power architecture hold at 2 GW+?' and Risks (power architecture).** This partly challenges the bear leg logged on 14 Nov: that note anchored the grid ceiling at 300 MW of TVA approvals and the remainder on turbines whose temporary fleet must retire by July 2027, whereas a 500 kV link of ~1 GW, if it is energised at that size, gives the campus a non-turbine path that survives the temporary-fleet retirement. As such it is the confirming observable the 14 Nov note asked for ('whether the second 150 MW is energised and MLGW supply rises'), but at a 'social media / company claim' grade: TVA's public record in this article supports only >100 MW of firm power, and the TVA post's emphasis on on-site batteries and 'keeping the grid reliable' is consistent with curtailable rather than firm supply, so the vault should not add ~1 GW to filed totals until a TVA board resolution or quarterly filing prints it.
- **SPCX → Non-consensus Insight 2 (capital recovery not printed).** Unchanged: more power raises the ceiling on deployable GPUs, but nothing here touches CSA duration, utilisation or the 90-day termination windows, so the capital-recovery clock still cannot be computed; low signal for that insight.
- **SPCX → Conviction Trigger (YE26 nameplate ≥2 GW / <2 GW → LOW).** Enabling, not confirming: the ~2.2 GW gross envelope [est.] only just covers the ~2.3 GW [est.] that 1.2M Blackwells would draw at the filed ~1.95 kW/GPU ratio, before cooling and losses, with one month left and 430 MW filed, so the 1.2M target still reads as a stretch on power alone.
- **[[Theses/NVDA - Nvidia]] → Supply Chain / Catalysts.** Low signal and confirmatory: customer power, not Blackwell supply, sets the pace of the next Colossus tranche, and a ~1 GW grid addition is the gating input for the next ~500k GPUs [est.]; NVDA has no Conviction Triggers to test.
- **Dedupe vs priors.** The 91/64-day bring-ups, 430 MW and 946 MW figures repeat [[Research/2026-09-27 - NVDA SPCX - Musk Colossus 2 1p21M Nvidia GPUs YE - news]], [[Research/2026-11-08 - SPCX NVDA - xAI Colossus Expansion 2 GW Capacity and 1 Million GPUs - news]] and the 14 Nov deep-dive. New here: the 500 kV / ~1 GW tie-in, the TVA confirmation, and the >100 MW 2026 firm-power figure.
- **Mental-model triggers:** binding constraint shifting from chips to power, and definition discipline (connected ≠ firm ≠ measured load), under [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]].

## Source Excerpts

> "The turbines are not being retired. The site still depends on a dedicated natural gas plant in Southaven, so the grid connection adds to the power mix rather than replacing the existing setup."

> "In 2026, the utility approved new service agreements totaling more than 100 MW of firm power for specific buildings at the Colossus 2 site."

> "Connecting @SpaceX Colossus 2 to TVA at half a megavolt! This will provide almost a gigawatt of additional power." (Musk, X, 29 Nov 2026)
