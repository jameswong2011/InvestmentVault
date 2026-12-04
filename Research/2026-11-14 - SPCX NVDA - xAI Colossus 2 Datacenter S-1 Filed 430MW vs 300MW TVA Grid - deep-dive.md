---
date: 2026-11-14
tags: [research, daily-intel-triage, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, SPCX, NVDA, Colossus, Southaven, TVA, power, turbines, HBM]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://vlsi.kr/en/xai-colossus-2-datacenter-en'
source_type: deep-dive
propagated_to: [SPCX, NVDA]
---

<!-- vault_filename: 2026-11-14 - SPCX NVDA - xAI Colossus 2 Datacenter S-1 Filed 430MW vs 300MW TVA Grid - deep-dive.md -->

# xAI Colossus 2 Datacenter: What the S-1 Filing Proves About the Gigawatt Cluster (430 MW filed vs 300 MW TVA grid)

## Thesis Delta

Consensus treats Colossus 2 as the proof point of the "gigawatt-class" SpaceXAI build: Musk's ~1.2M Blackwells by year-end, Epoch AI's ~946 MW, and the 1.7 GW company nameplate printed at 30 September. This independent read of the record by VLSI Korea (Chase Na, 14 Nov 2026) shows that the **filed** Colossus 2 figure is **430 MW across two clusters** (about 110k GB200 at ~210 MW plus 110k GB300 at ~220 MW). The grid ceiling is a **300 MW TVA approval** that comes with 50–80% demand-response curtailment terms. The rest of the campus runs on gas turbines whose legal status is still being contested, and one independent gas-nomination analysis puts **actual chip draw at ~0.55 GW in June 2026**, roughly half of Epoch's figure. So the market is pricing the GW headline, while the observable record supports something closer to half a gigawatt of operating compute plus a permitted but not yet built 1.24 GW plant. For [[Theses/SPCX - SpaceX]] this sharpens the **YE26 nameplate ≥2 GW / <2 GW Conviction Trigger** definition problem. Nameplate is installed GPUs × chip TDP, which by the S-1's own definition excludes cooling and overhead and is not measured load. The note also adds dated items to the "Does the power architecture hold at 2 GW+?" question: the MDEQ permit was upheld on appeal on 10–11 Nov, and the temporary fleet must retire by July 2027. Trigger touch is flag-only, with nothing fired. For [[Theses/NVDA - Nvidia]] it confirms the GB200→GB300 mix shift at one large customer (filed volume, with no new revenue datapoint). Conviction and status are unchanged for both.

## Summary

The article's method is the point. It splits every Colossus 2 number into four grades: **filed** (SpaceX Form S-1, May 2026, and quarterly results), **public record** (TVA board resolutions, MDEQ permit files, Shelby County deeds, MLGW statements), **third-party estimate** (Epoch AI satellite and cooling models), and **social media/company statements** (Musk posts), which it never adds to filed totals. Filed: Colossus 1 brought ~100k H100 and ~130 MW online in 122 days. Colossus 2 brought ~110k GB200 and ~210 MW online in 91 days, then 110k GB300 and 220 MW in 64 days. A next phase of "at least 220,000 more GB300 and over 400 MW more, once fully operational" is a filed *plan*, not a completion. Musk's 440k-GB300 figure for Colossus 2 is graded as a social-media claim. Epoch's ~946 MW of IT power, ~1.112M H100-equivalents and ~$35.8B capital cost are estimates, and Epoch's own error band (about 80% of estimates within a factor of 1.4) puts 946 MW anywhere from ~676 MW to ~1,324 MW. Site-level capex, measured load, utilisation and memory vendor mix are not disclosed anywhere.

The power section is the core of the analysis. Grid supply comes in TVA board-sized 150 MW steps, approved on 7 Nov 2024 and 11 Feb 2026 for 300 MW cumulative, because firm power above 100 MW needs board approval. Each step carries demand-response terms that require cutting 50–80% of demand a few times a year for two to four hours when the grid is stressed, terms the author says most data-centre operators refuse and xAI accepted in exchange for speed. Approval, energisation and measured load are three separate events. The first 150 MW was energised on 1 May 2025 through a substation xAI paid $24M to build, and in July 2025 MLGW said it supplied only ~0.5 MW at Tulane Road (the Colossus 2 site). Most power therefore comes from self-generation across the state line in Southaven, Mississippi. The temporary turbine fleet grew to 69 units with ~1,776 MW of combined nameplate on the July 2026 MDEQ inventory. A permanent 41-turbine, ~1.24 GW plant was permitted in March 2026 (PSD Permit No. 0680-00119) and upheld on appeal on 10–11 Nov 2026. A July 2026 agreed order sets a retirement schedule that ends the temporary fleet in July 2027. The NAACP's April 2026 Clean Air Act suit attacks the legal theory itself, namely that trailer turbines on site for under 12 months are mobile sources outside stationary-source permitting, so the appeal win does not settle whether the running fleet was lawful.

The author explains the build speed by site reuse rather than engineering heroics: 91 and 64 days measure fitting out an existing ~1M sq ft distribution-centre shell (186.13 acres bought for $79.9M in Feb–Mar 2025), with power arranged in parallel and NVL72 racks arriving as integrated, liquid-cooled sets from supplier lines. Read as a supply-chain document, the timeline says "the constraint was never only chips". The cost of that method shows up as permit disputes in two states. The rationale for Memphis (MLGW is TVA's largest customer at ~9% of TVA operating revenue, plus reusable industrial land and a state line that splits load from generation) is labelled as the author's interpretation, not a company explanation.

On memory, the author's own arithmetic, with per-GPU NVIDIA specs applied to filed "processors", gives ~21.1 PB of HBM3e for the GB200 cluster (192 GB/GPU) and ~31.7 PB for the GB300 cluster (288 GB/GPU, 12-high stacks, bandwidth flat at ~8 TB/s). That totals ~52.8 PB against ~8 PB for the first H100 cluster, more than six times as much on twice the chips. The filed next phase would add ~63.4 PB. The author flags that if "processors" means superchips rather than GPUs, the totals change. The author refuses to assign the campus to SK hynix or Samsung because the vendor mix is undisclosed ("any article that assigns this campus to one Korean supplier is writing fiction"), and names only three direct Korean links: HBM, rack-integration flow and power equipment (transformer lead times). The risk section ranks the **nameplate gap** first. The S-1 itself defines nameplate compute draw as installed GPUs × per-chip draw, "not actual power consumption or utilization", excluding cooling and losses. "First gigawatt-scale cluster" is therefore a company claim, and what is filed is 430 MW plus a 1.7 GW company-wide nameplate.

## Framework / Mental Model

**Source-grade ladder for datacenter capacity claims** (the article's explicit methodology, re-usable for any campus):
- **Filed**: figures submitted to a regulator that the company stands behind (S-1 cluster sizes, build days, MW of compute power; quarterly nameplate).
- **Public record**: administrative documents anyone can inspect (utility board approvals, air permits, deeds, utility statements).
- **Third-party estimate**: modelled from imagery, cooling counts or gas nominations, and always carried with its error band (Epoch ±1.4× at ~80% confidence).
- **Social media / company claim**: never summed into filed totals.

**Three-layer power stack**: (1) grid ceiling (approved ≠ energised ≠ measured), (2) self-generation (temporary vs permanent, permitted vs contested), (3) cooling capacity as a cross-check on IT load. **Application**: score each headline MW against the layer and grade it actually belongs to. A GW claim that only exists at the "nameplate × TDP" or "turbine nameplate" level is not operating compute.

## Evidence

| Item | Figure | Grade / Provenance |
|---|---|---|
| Colossus 1 first cluster | ~100k H100, ~130 MW, 122 days | Filed [1×: vlsi.kr citing S-1] |
| Colossus 2 cluster 1 | ~110k GB200, ~210 MW, 91 days | Filed [1×: vlsi.kr citing S-1] |
| Colossus 2 cluster 2 | 110k GB300, 220 MW, 64 days | Filed [1×: vlsi.kr citing S-1] |
| Filed Colossus 2 total | ~220k GPUs, 430 MW | Filed, summed [est.] |
| Next phase (plan) | ≥220k GB300, >400 MW "once fully operational" | Filed plan, not completion [1×: vlsi.kr] |
| Musk claim | 440k GB300 at Colossus 2 | Social media, not filed [1×: vlsi.kr] |
| TVA approvals | 150 MW (7 Nov 2024) + 150 MW (11 Feb 2026) = 300 MW | Public record [1×: vlsi.kr citing TVA] |
| Demand-response terms | Cut 50–80% of demand, 2–4 h, a few times/yr | Public record [1×: vlsi.kr] |
| First grid energisation | 150 MW on 1 May 2025; xAI-funded substation $24M | MLGW [1×: vlsi.kr] |
| MLGW supply at Tulane Rd | ~0.5 MW (July 2025) | MLGW [1×: vlsi.kr] |
| Temporary turbines | 69 units, ~1,776 MW nameplate (July 2026 inventory) | MDEQ [1×: vlsi.kr] |
| Permanent Southaven plant | 41 turbines, ~1.24 GW nameplate; permitted Mar 2026; upheld on appeal 10–11 Nov 2026 | MDEQ PSD 0680-00119 [1×: vlsi.kr; SELC] |
| Temporary fleet retirement | Schedule ends July 2027 (July 2026 agreed order) | Public record [1×: vlsi.kr] |
| Epoch IT power estimate | ~946 MW (range ~676–1,324 MW) | Estimate [1×: Epoch via vlsi.kr] |
| Epoch H100-equivalents / capex | ~1.112M H100e; ~$35.8B | Estimate [1×: Epoch via vlsi.kr] |
| Cooling-imagery estimate | ~350 MW of cooling (Jan 2026 imagery) | Estimate [1×: vlsi.kr] |
| Gas-nomination analysis | ~0.55 GW actual chip draw (June 2026) | Independent estimate [1×: vlsi.kr] |
| Company nameplate | 1.7 GW at 30 Sep 2026, all sites, installed-GPU basis | Filed quarterly [1×: vlsi.kr] |
| Land | 186.13 acres, ~1M sq ft building, $79.9M (Feb–Mar 2025) | Shelby County deeds [1×: vlsi.kr] |
| HBM (author arithmetic) | GB200 ~21.1 PB + GB300 ~31.7 PB = ~52.8 PB; H100 cluster ~8 PB; next phase +~63.4 PB | Calculation [est.] |
| Per-GPU HBM3e | GB200 192 GB; GB300 288 GB (+50%), ~8 TB/s | NVIDIA spec [1×: vlsi.kr] |
| MLGW share of TVA revenue | ~9% (2025) | [1×: vlsi.kr] |

## Contradiction Check

- **[[Theses/SPCX - SpaceX]] → Conviction Triggers (YE26 nameplate ≥2 GW on the 1.4 GW definition / <2 GW → LOW).** This *challenges* how the trigger is read. The S-1's own nameplate definition (installed GPUs × chip draw, excluding cooling and losses, not measured load) means a ≥2 GW YE26 print can arrive while operating draw at the flagship campus is ~0.55 GW [1×] and the grid ceiling is 300 MW. The trigger stays on the same-definition test, but `/sync` should record that "same definition" is still installed-GPU nameplate, not energised load. Flag only; nothing fired.
- **SPCX → Outstanding Question "Does the power architecture hold at 2 GW+?" and Risks (power architecture).** This *supports the bear leg with dated items*: the permanent 1.24 GW plant survived appeal (a positive), but the temporary 69-turbine/~1.78 GW fleet must retire by July 2027 and the NAACP suit contests the mobile-source theory that allowed it. Until the permanent plant is built, the campus depends on generation whose legality is in court. It is consistent with SemiAnalysis's ~300 MW Colossus 2 shortfall ([[Research/2026-11-05 - SPCX NVDA - SpaceX 3p6GW Under Construction SemiAnalysis 13GW YE27 Target - news]]) and with Measured AI's "power is the binding gap" ([[Research/2026-10-26 - SPCX NVDA NBIS - Measured AI SpaceXSI Compute Ramp Highly Confident 13 GW YE2027 - deep-dive]]).
- **SPCX → Non-consensus Insight 2 (capital recovery not printed).** This *supports* it: the article confirms site-level capex, utilisation and measured load appear in no filing. Epoch's $35.8B is an estimate, so the capital-recovery clock still cannot be computed from disclosure. A new wrinkle is that the 50–80% TVA curtailment terms are a utilisation haircut on the grid-fed share, and that haircut is invisible in nameplate.
- **SPCX → Non-consensus Insight 3 (rents every scarce layer).** Partly *challenges* it: SpaceXAI funds its own substation ($24M) and owns the Southaven plant site via MZX Tech, so it owns more of the power layer than "rents turbines" implies, though the legal exposure is its own.
- **Dedupe vs priors.** The 91/64-day bring-ups and Epoch's ~946 MW were already logged ([[Research/2026-09-27 - NVDA SPCX - Musk Colossus 2 1p21M Nvidia GPUs YE - news]]; [[Research/2026-11-08 - SPCX NVDA - xAI Colossus Expansion 2 GW Capacity and 1 Million GPUs - news]]). The $74B Starbase/Arizona plan ([[Research/2026-11-13 - SPCX NVDA - SpaceX Plans to Spend 74 Billion on AI Supercomputers - news]]) and Starbase gas ([[Research/2026-11-09 - SPCX - SpaceX Plans 24B Gas Power Plant Data Center Project Starbase Texas - news]]) are not re-covered. **New here:** filed MW per cluster (430 MW), the TVA 300 MW and demand-response terms, the 0.55 GW gas-nomination draw, the 69-turbine July 2026 inventory, the 10–11 Nov appeal outcome, the July 2027 retirement order and the grading discipline itself. Memphis politics context: [[Research/2026-10-24 - SPCX - Memphis City Council Rejects 18-Month Data Center Pause - news]].
- **[[Theses/NVDA - Nvidia]] → Supply Chain / Catalysts.** Low signal and confirmatory: filed GB200→GB300 progression at one hyperscale-class customer, with the next 220k GB300 phase as a plan only. NVDA has no Conviction Triggers to test. The read-across is that customer power, not chip supply, sets the cadence of the next Colossus tranche.
- **Weak match: [[Theses/000660 - SK Hynix]].** ~52.8 PB of HBM3e demand (author arithmetic) is directionally supportive, but the author explicitly declines any vendor attribution, so this is not evidence for 000660 share. Leave unpropagated unless the user wants it.
- **Mental-model triggers:** Definition-discipline / map-vs-territory (nameplate ≠ load) and the binding-constraint shift from chips to power and permits, under [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]].

## Source Excerpts

> "The grid picture points the other way: TVA approvals total 300 MW, less than the 430 MW filed for the two clusters."

> "An independent analysis of turbine records and gas nominations put actual chip draw at Colossus 2 at about 0.55 GW in June 2026, roughly half the Epoch estimate. The phrase first gigawatt-scale cluster is a company claim."

> "Epoch AI says about 80 percent of its IT power estimates land within a factor of 1.4 of the true value, so 946 MW means somewhere between roughly 676 MW and 1,324 MW, not a meter reading."

> "Read as a supply chain document, the timeline says the constraint was never only chips: a 64-day build means racks were already flowing through supplier integration lines, and the cost of that method arrives as permit disputes in two states."

> "The permanent 41-turbine permit surviving its appeal is a fact. The legality of the temporary fleet already running is not settled by it, and the retirement schedule in the July 2026 agreed order could still reshape how much generation the campus can count on."

What to check next, per the author: whether the S-1 language on the 220k-GB300 phase moves from plan to completion in quarterly filings; whether the second 150 MW is energised and MLGW supply rises above 0.5 MW; compliance with the turbine retirement schedule and any interim Clean Air Act ruling; Epoch cooling-count revisions versus gas-based load analysis; and the NVIDIA GB300 shipment mix.
