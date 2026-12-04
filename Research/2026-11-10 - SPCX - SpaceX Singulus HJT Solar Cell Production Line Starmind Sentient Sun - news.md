---
date: 2026-11-10
tags: [research, neoclouds, space, SPCX]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://interestingengineering.com/energy/spacex-singulus-hjt-solar-cell-production-line'
source_type: news
propagated_to: [SPCX]
---
<!-- vault_filename: 2026-11-10 - SPCX - SpaceX Singulus HJT Solar Cell Production Line Starmind Sentient Sun - news.md -->

# SpaceX Singulus HJT Solar Cell Production Line for Starmind Sentient Sun

## Thesis Delta

Consensus reads Musk's "100 GW/year of HJT solar manufacturing equipment ordered" post of 10 November as a sign that orbital compute (Starmind) is becoming an industrial program now. The source implies something narrower. The only priced, dated commitment is one turnkey Singulus heterojunction cell line worth more than €60M (~$69M), due in H1 2027. "More than 100 GW" is a scaling ambition with no line capacity, efficiency, or schedule attached. So this is a small, real step toward vertical integration of the solar leg of [[Theses/SPCX - SpaceX]]'s orbital option. It does not pull orbital GW forward, which stays launch-cadence-gated to 2028+. It touches no Conviction Trigger (Connectivity margin, CSA duration, YE26 ≥2 GW nameplate).

## Summary

On November 10, German equipment maker SINGULUS TECHNOLOGIES disclosed a supply contract with SpaceX for a turnkey production line for high-efficiency heterojunction (HJT) solar cells. The deal sits under a wider strategic partnership in which Singulus plans to deliver multiple additional lines as SpaceX accelerates satellite manufacturing at Bastrop, Texas. The partnership covers developing both the cells and the equipment that makes them. Singulus said production would scale to support more than 100 GW of production equipment, but it did not give the first line's output capacity. Musk then posted that SpaceX "has ordered 100 GW/year of HJT solar manufacturing equipment from Singulus", tying it to Starmind's ambition to "create a sentient sun". Starlink SVP Mike Nicolls framed the deal as a manufacturing path for Starmind satellite cells. Musk's wording, an annual rate described as already ordered, goes further than the company disclosure: one confirmed line plus planned lines.

The mechanism is in-housing. HJT puts thin amorphous-silicon layers on a crystalline wafer to cut surface charge losses and lift conversion efficiency. Making the cells takes wafer cleaning, thin-film deposition and thermal treatment. Singulus combines wet-chemical processing with PVD and PECVD vacuum coating, and its platforms also support TOPCon and interdigitated back-contact cells. SpaceX gets Singulus's process know-how and a route to make cells inside its own Texas facility instead of buying them finished. Neither company disclosed target efficiency or initial-line capacity. The financial tie predates this order: SpaceX funded Singulus in March 2026 and again in October through a subordinated secured loan. That makes this a captive-supplier arrangement, not an arm's-length tool purchase.

The article also restates Starmind scale. AI1 specs are 30 m deployed height, 75 m wingspan, and a compute payload of 250 kW peak / 175 kW average, in sun-synchronous orbit with laser downlinks into Starlink. SpaceX's 2026 securities filing sets a long-term ambition of up to 100 GW of power to orbit per year. It says that would need thousands of launches a year, but that a commercially viable business is possible at much lower deployment rates. The 100 GW solar figure therefore matches the orbital power ambition, not any near-term terrestrial need. It is separate from the gas-fired Starbase campus in [[Research/2026-11-09 - SPCX - SpaceX Plans 24B Gas Power Plant Data Center Project Starbase Texas - news]].

## Evidence

| Item | Figure | Tag |
|---|---|---|
| First Singulus line order value | >€60M (~$69M) | [web: interestingengineering.com] |
| First line delivery | H1 2027 | [web: interestingengineering.com] |
| Stated scale (Singulus) | ">100 GW of production equipment"; no date, no first-line capacity | [web: interestingengineering.com] |
| Musk claim (X, 10 Nov 2026) | "100 GW/year … ordered" | [1×: Musk X post] |
| Partnership start / funding | Mar 2026; SpaceX funding Mar + Oct 2026 (subordinated secured loan) | [web: interestingengineering.com] |
| Site | Bastrop, Texas satellite factory | [web: interestingengineering.com] |
| AI1 payload power | 250 kW peak / 175 kW avg | [web: interestingengineering.com] |
| AI1 dimensions | 30 m height, 75 m wingspan | [web: interestingengineering.com] |
| Thesis-recorded AI1 spec (June reveal) | 150 kW peak / 120 kW avg | [vault: SPCX thesis] |
| Orbital ambition (2026 filing) | up to 100 GW/yr to orbit; "thousands of launches" | [web: interestingengineering.com] |
| Implied AI1 count per 100 GW at 175 kW avg | ~570,000 satellites | [est.] |
| Cell efficiency / line capacity | not disclosed | [web: interestingengineering.com] |

## Contradiction Check

- **[[Theses/SPCX - SpaceX]] §Industry Context, "Orbital datacenters (Starmind AI1): option value, not 2027 pipeline"**: mildly supports the "owning launch + satellite + solar + laser backhaul end-to-end" moat-widening read (VLM §3 orbital extension). The solar layer now has a named captive supplier and an in-house fab route, with SpaceX loans tying Singulus to it. It does not challenge the timing call. One line lands H1 2027, Gigasat AI1 production still starts end-2027, and the filing itself says 100 GW/yr needs thousands of launches.
- **Outstanding Question "Is orbital compute priced as near-term revenue or a 2029+ option?"**: this is the kind of headline that can lead the market to price the option as pipeline. Musk's "100 GW/year ordered" against Singulus's one €60M line is a definition gap, the same discipline the thesis applies to "10 GW" and to energized vs under-construction GW ([[Research/2026-11-05 - SPCX NVDA - SpaceX 3p6GW Under Construction SemiAnalysis 13GW YE27 Target - news]]).
- **Spec drift**: AI1 average payload power is now quoted at 175 kW vs the 120 kW in the thesis. That cuts the satellites needed per orbital GW by roughly 30% [est.], so the "~8,300 units / 165–275 Starship flights per GW" math in §Industry Context needs refreshing at /sync. Flag only; no trigger touched.
- **Capital-recovery clock (CLOSE mechanism)**: the cost is immaterial (~$69M plus loans vs Q4 capex guided at $35–40B per [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX Will Spend 40B in a Single Quarter CFO Payback Less Than a Year - news]]), but it is one more pre-revenue program on the same balance sheet. Low-signal for conviction overall. Conviction unchanged (medium).

## Source Excerpts

- "The company said production would scale to support more than 100 gigawatts (GW) of production equipment, although it did not specify the output capacity of the first line."
- "SpaceX has ordered 100 GW/year of HJT solar manufacturing equipment from Singulus in Germany. This is for Starmind to create a sentient sun." (Elon Musk, X, November 10, 2026)
- "Neither company has disclosed the planned efficiency of the cells or the production capacity of the initial line."
- "In its 2026 securities filing, SpaceX outlined a long-term ambition to deploy up to 100 GW of power to orbit annually. The company said reaching that level would require thousands of launches each year, while noting that it could build a commercially viable business at considerably lower deployment rates."
- "SpaceX provided significant funding to the German company that month and again in October through a subordinated secured loan."
