---
date: 2026-11-11
tags: [research, Data-Center-Power, 800VDC, inference-accelerators, permitting, NVDA, AMD, VRT, VICR, HPS.A, NVT, AVGO, CBRS]
sector: Data Center Power & Cooling
ticker: NVDA
source: 'https://www.viksnewsletter.com/p/why-ai-data-center-constraints-make'
source_type: deep-dive
propagated_to: [NVDA, AMD, AVGO, VICR, VRT, HPS.A, CBRS, NVT]
---

# Why AI Data Center Constraints Make Efficiency More Valuable (Vik's Newsletter)

## Thesis Delta

Consensus read the post-midterm data-centre selloff as a volume problem: fewer approved sites and slower energisation mean fewer GW, so fewer orders for every AI-infrastructure supplier. The vault's own [[Macro & Technology/800VDC Adoption]] tracker frames 800VDC as a greenfield "compute-capacity unlock, not efficiency arbitrage". Vik Sekar argues the opposite emphasis. When either permits or power bind, value per MW and per square metre rises. The near-term winner is retrofittable rack-level 800VDC conversion (sidecars) in halls that already exist, while the long-dated facility-scale prize (solid-state transformers) is itself gated by the medium-voltage permitting that the constraint tightens. For [[Theses/VRT - Vertiv Holdings]] and [[Theses/VICR - Vicor Corporation]] this means the constraint shifts the mix toward content per watt rather than cutting demand. For [[Theses/NVDA - Nvidia]] it raises the price of the tokens-per-watt gap, where OpenAI's Jalapeño claims 1.5–1.9× (company-reported). It also pushes out the SST risk to [[Theses/HPS.A - Hammond Power Solutions]]'s grey-space franchise, though it does not remove it. Flag only: no conviction or status change, and no registered → HIGH/LOW/CLOSE trigger fires on this source alone.

## Summary

Vik's Newsletter (Vikram Sekar, "physics-first semi research") published this free post (Substack audience "everyone", ~1,700 words) on 10 Nov 2026 (US time; evening of 10 Nov Sydney). The post opens by adding a new constraint to the AI buildout. Component supply and skilled labour were already binding, and since the US midterms opposition to new data-centre construction has gained momentum, especially in Texas. Vik's point is that GW of deployed capacity, the metric the market tracks, says little about useful compute per GW. Once power and approvals both get scarcer, the incentive moves to getting more out of the facilities that already exist. That means higher compute density, more efficient power delivery and accelerators that produce more tokens per watt. He places the opportunity in 2027–28 and beyond.

The first half is a two-scenario framework. If power is the binding constraint, moratoria barely matter, because approved sites cannot be energised anyway. Santa Clara is the example: 13 data centres were approved or under construction in 2023, they had already reserved all of the upgraded grid capacity, and in October 2026 the city dated the upgrades to 2028–2030. If site approval is the binding constraint, contracted power sits idle. Jones Road in Spartanburg, South Carolina, is that case. The developer paid $4M for a 60 MW utility commitment by September 2026, then began renegotiating a later delivery date after the county proposed a 12-month pause on approvals. Vik's conclusion is that the two constraints cannot be separated from each other. Which one binds depends on the region and on local bylaws. In both cases, though, the answer is the same: more tokens per MW where power binds, more compute per square metre where permits bind.

The second half tests the obvious response, rack densification, and finds limits. Scale-up networking and cooling cap density: a single 600 kW–1 MW rack needs advanced liquid cooling, and linking hundreds of GPUs needs huge bandwidth. NVIDIA's NVL576 joins eight Oberon NVL72 racks over optical and copper links instead of packing GPUs into fewer, denser Kyber racks. Kyber holds 144 GPUs per rack, but its deployment has reportedly been delayed by manufacturing problems with its high-speed copper midplane. AMD is also moving to optical scale-up with MI500. Optics allows larger domains across racks but uses more floor space, so the right metric is useful compute per square metre, not GPUs per rack. That brings power architecture in. Today's 48–54 VDC in-rack distribution becomes unmanageable as current rises. 800 VDC supports 600 kW–1 MW rack designs against ~200–250 kW today, and it cuts resistive and conversion losses. Vik expects three stages: rack-level sidecars in existing white space (near term), row-level power centres feeding DC busways from grey space (medium term), and SSTs converting medium-voltage AC straight to 800 VDC (longer term). He cites Envision's Ulanqab Galaxy campus (10 kV MV straight to an 800V DC bus) as the first commercial SST deployment, and calls human safety the main open issue across all 800VDC approaches.

The last section moves from delivery to conversion efficiency. OpenAI's Jalapeño reports 1.5–1.9× inference throughput per watt against the NVIDIA systems it tested on three public models. d-Matrix and Qualcomm take memory-centric approaches, using on-chip memory and stacked compute-memory to cut data-movement energy. Vik calls Taalas HC1, which he describes as bought by AMD and which hardwires a model into silicon, the extreme case: it removes most memory movement but gives up flexibility. Edge inference remains the "holy grail" that would reduce data-centre demand, but it has not yet produced useful results for today's workloads. The conclusion is that 800 VDC plus efficient accelerators can raise output without new grid capacity, alongside networking, cooling, memory and software gains. The investable opportunity shifts from building more toward using what exists, especially if new construction stays hard through 2030.

## Framework / Mental Model

**Binding-constraint → efficiency-lever map (Vik's two-scenario frame).**

| Binding constraint | Example | Objective | Levers that gain value | Levers that lose value |
|---|---|---|---|---|
| Power-limited (sites approved, cannot energise) | Santa Clara: 13 DCs, upgrades 2028–2030 | Useful tokens per MW | Power-conversion efficiency, cooling efficiency, perf/W accelerators | Extra site approvals (moratoria "have little impact") |
| Site-approval-limited (power contracted, cannot build) | Jones Road, Spartanburg: 60 MW contracted, 12-month pause proposed | Compute per square metre in approved halls | Rack power density, 800 VDC, liquid cooling | Contracted but undeliverable power |
| Both (region-dependent) | Texas post-midterms | Output per existing campus | All of the above | New-build GW as the KPI |

**800VDC staging (Vik).** (1) *Rack-level sidecars*: AC to HVDC beside compute racks, no upstream changes, but uses white-space floor. (2) *Row-level power centres*: DC busways, conversion moved to grey space, frees floor area but needs more electrical work. (3) *SSTs*: MV AC straight to 800 VDC, fewest conversion stages, integrates BBU/DC backup, but needs MV connections, protection and permitting. Apply it by asking which stage a facility can reach given its permit status: under tightening approvals, stage 1 is the only one that avoids new facility-level permission.

## Evidence

| Data point | Value | Tag |
|---|---|---|
| Santa Clara DCs approved/under construction (2023) | 13 | [1×: Vik's Newsletter] |
| Santa Clara grid-upgrade online window (city, Oct 2026) | 2028–2030 | [1×: Vik's Newsletter] |
| Jones Road (Spartanburg SC) utility commitment paid | $4M for 60 MW by Sep 2026 | [1×: Vik's Newsletter] |
| Spartanburg County proposed approval pause | 12 months | [1×: Vik's Newsletter] |
| Rack heat load needing advanced liquid cooling | 600 kW–1 MW | [1×: Vik's Newsletter] |
| NVL576 composition | 8 × Oberon NVL72 racks, optical + copper | [1×: Vik's Newsletter] |
| Kyber density | 144 GPUs/rack; deployment reportedly delayed (copper midplane) | [1×: Vik's Newsletter] |
| Today's in-rack distribution | 48–54 VDC | [1×: Vik's Newsletter] |
| Current rack designs vs 800 VDC targets | ~200–250 kW vs 600 kW–1 MW | [1×: Vik's Newsletter] |
| Envision Ulanqab SST | 10 kV MV → 800V DC bus | [1×: Vik's Newsletter] |
| OpenAI Jalapeño inference perf/W vs tested NVIDIA systems | 1.5–1.9× (3 public models, company-reported) | [1×: Vik's Newsletter] |
| Taalas HC1 | Model hardwired in silicon; described as acquired by AMD | [1×: Vik's Newsletter] |
| Post wordcount / audience | ~1,714 / everyone | [web: viksnewsletter.com API] |

## Contradiction Check

- **[[Macro & Technology/800VDC Adoption]], Framework "Compute-capacity unlock, not efficiency arbitrage" and "Bull case: greenfield AI factories, not AC retrofit".** This is a direct challenge. Vik ranks retrofittable sidecars as the near-term demand and treats efficiency as the variable that gains value when building is constrained. If permitting tightens, the tracker's greenfield-first adoption curve (~10–15% of new AI-rack capacity in 2027) could undercount brownfield sidecar demand. The tracker's Mt. Diablo "more retrofittable" row is the part that gains weight. `/sync` should add this as a dissent rather than overwrite the frame, because it is a single source with no volume data.
- **[[Theses/VRT - Vertiv Holdings]], Insight "The real chokepoint is grid interconnect, and Vertiv benefits regardless of direction" and the 800VDC competitive-set paragraph.** Supportive. Both scenarios favour higher-content, density-enabling power and cooling per MW. The open test is still the → LOW clause on organic orders. Vik gives no order data, so this does not move the triggers.
- **[[Theses/NVDA - Nvidia]], 800VDC section (Kyber 660 kW monopolar reference) and the NVL576 roadmap.** This is a timing challenge. If Kyber's copper midplane delay is real, the 600 kW–1 MW density case that justifies 800VDC slips, and NVL576 grows by footprint (multi-rack Oberon) rather than density. That fits [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]]. Separately, a power-bound world makes perf/W the competitive axis, and Jalapeño's 1.5–1.9× claim ([[Research/2026-08-28 - AVGO NVDA - OpenAI Jalapeno InferenceX First Results - news]]) is the number against NVDA there. It is company-reported and not yet a share signal.
- **[[Theses/HPS.A - Hammond Power Solutions]], Insight "800VDC is a content-shift risk for the gray-space franchise".** This confirms the mechanism: SSTs remove intermediate conversion steps, and row-level centres move conversion into grey space. It also adds a timing qualifier: Vik puts SSTs in the long term and gates them on MV permitting. That delays the → LOW falsifier (volume SST specs for 2027 energisation) rather than bringing it forward.
- **[[Theses/VICR - Vicor Corporation]]** gets only an indirect lift: more power reaching the GPU raises the value of efficient last-stage conversion, but Vicor is not named. **[[Theses/AMD - Advanced Micro Devices]]**: MI500 optical scale-up matches the thesis's 2027 MI500 disclosure row. The Taalas HC1 acquisition claim is not yet in the vault and should be verified before `/sync` writes it. **[[Theses/CBRS - Cerebras Systems]]** and **[[Theses/AVGO - Broadcom]]** (Jalapeño builder per vault notes) are weak matches through the purpose-built-inference argument. Cerebras is not named.
- Mental-model trigger (for `/sync`): binding-constraint migration. When the build-out KPI shifts from GW to useful compute per MW, the rent moves from capacity owners to efficiency and density content.
- Honest read: the framework is useful, but the piece is short on numbers and gives no named equity calls beyond architecture direction. It is a medium-signal ingest.

## Source Excerpts

> "The objective is not to maximize GPUs per rack, but useful compute per square meter of data center space."

> "Near-term demand comes from rack-level conversion and distribution equipment that can be installed in existing facilities. Longer term, the opportunity shifts toward high-voltage power electronics and facility-scale conversion architectures."

> "If we are limited by available power to energize the currently approved datacenter campuses, then the proposed moratoriums on datacenters have little impact."

Related: [[Research/2026-06-06 - 800VDC Revolution Part 1 - Datacenter Layout and Equipment Impact - deep-dive]], [[Research/2026-09-17 - NVDA MRVL - d-Matrix NVLink Fusion MGX Raptor - news]], [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]], [[Theses/NVT - nVent Electric]].
