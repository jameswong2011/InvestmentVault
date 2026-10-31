---
date: 2026-09-13
tags: [research, Memory, HBM, MU, 000660, NVDA, AMD, SNDK, 285A, deep-dive, SemiAnalysis]
sector: Memory & Storage
ticker: MU
source: 'https://newsletter.semianalysis.com/p/long-live-the-short-king-why-4-hi'
source_type: deep-dive
propagated_to: [MU, 000660, NVDA, SNDK, 285A, AMD]
---

## Thesis Delta

Consensus still prices AI-memory dollars as a taller-stack race — 12-hi as today's standard, 16-hi and beyond as the next rent layer, bit-demand per cube as the supplier P&L lever, and per-GPU capacity as the customer must-have — so Samsung/SK Hynix resistance to shipping 4-hi and Micron's willingness to test it read as a MU niche SKU story rather than a mix shift; this SemiAnalysis piece implies the opposite ledger: inference (now the majority of allocated compute) is bandwidth-constrained past a capacity threshold, bandwidth per HBM cube is identical at 4-/8-/12-hi while cost scales with DRAM bits, so 4-hi delivers the best $/bandwidth and tokens-per-scarce-HBM-wafer, Rubin Ultra already cuts to 192GB/8-hi from 288GB (and from earlier 1TB expectations), NVL576 + MoE expert parallelism + KV offload absorb the lost per-GPU capacity, and frontier-lab hardware teams are the loudest 4-hi buyers from HBM4 onward — a win-win only if suppliers take a modeled ~10% $/GB premium on 4-hi. For [[Theses/MU - Micron Technology]] this is the first concrete "list ≠ boards" path that does not wait on a Q3 Rubin board meter: sole current 4-hi tester for ≥2 clients while Koreans push back, touching the Qualified-third / Queue≠rent insights without firing → HIGH (still needs meter ≥10% **and** LTA-cap removal **and** TrendForce prints). For [[Theses/000660 - SK Hynix]] it reinforces the 20 Aug stack-height timing read (8-hi life extending; MR-MUF taller-stack moat less binding near-term) and challenges the bit-maximization / value-per-stack posture that resists 4-hi — a soft touch on Risk #1 share-erosion framing (Samsung/MU mix) rather than the Samsung >35% kill. For [[Theses/NVDA - Nvidia]] it supports Risk #4 HBM-supply easing via shorter stacks and the Memory Model capacity cut already on tape, without a Conviction Trigger (NVDA has none). For [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]] the KV-offload and stranded-capacity argument is second-order supportive of tiered-memory / HBF attach (weights or cold KV off HBM), not a 2026 earnings line. For [[Theses/AMD - Advanced Micro Devices]] Helios/MI450 HBM content is a scale-up-world peer, not a 4-hi SKU call.

## Summary

SemiAnalysis (Myron Xie, Bryan Shan, Harrison Barclay et al., 13 Sep 2026) argues that the multi-year HBM content-per-accelerator climb — more cubes, denser dies, taller stacks — has broken for both supply and architectural reasons, and that the logical next step for inference-heavy fleets is not merely Nvidia's already-announced step-down from 12-hi to 8-hi on Rubin Ultra, but a further move to 4-hi HBM from HBM4/HBM4E onward. The subtitle frames the claim cleanly: same bandwidth, fewer dies; 4-hi cuts inference cost and makes scarce DRAM wafers go further. HBM still wins as the working-memory layer between tiny SRAM and bandwidth-poor DDR, but the industry had been packing more of it into every XPU generation until wafer scarcity, rising HBM BOM, and a workload mix shift toward bandwidth-sensitive inference/RL flipped the optimization.

The supply half of the break is concrete. Next-gen accelerators are standardizing on 8-hi versus today's 12-hi; Nvidia's Rubin Ultra lands at 192GB per GPU versus 288GB on conventional Rubin and Blackwell Ultra — SemiAnalysis flags it was first to cover the cut in its Memory Model — after an earlier street expectation of ~1TB when Rubin Ultra was still a four-compute-die part. Even normalized to two dies, that is 96GB per GPU die versus a prior 256GB framing. There are not enough HBM wafers to supply the 12-hi cube count implied by the N3 logic and CoWoS Nvidia has secured; shorter stacks multiply cubes per wafer and close the gap, even as HBM costs rise into next year (with Nvidia still getting a better deal than other majors). SemiAnalysis stresses Nvidia would not give up capacity if customers needed it for TCO — so the cut is also an architectural admission.

The demand half is the workload tilt. Pre-training is capacity-sensitive (weights + gradients + activations). Inference decode is primarily bandwidth-constrained: each token reads active parameters plus user KV. RL sits closer to inference. Token demand growth and post-training/RL scaling have shrunk pre-training's share of allocated compute, so the fleet is now mostly bandwidth-tilted. Capacity still matters up to a threshold — enough high-bandwidth memory for weights plus KV — beyond which incremental GB buys diminishing returns at full BOM cost. Aggregate memory is a system property, not a chip property: frontier MoE models shard across large scale-up worlds (NVLink rack domains), so expert parallelism can keep only a few experts per GPU while raising batch size. Hopper-era H100 HGX offered 640GB aggregate; Llama 3.1 405B ate ~63%, which is why H200's extra ~61GB/GPU mattered. GB300 NVL72 delivered ~9× scale-up world size plus denser/taller HBM for ~18× aggregate HBM versus H200 HGX, outpacing ~7× growth in the largest open model (Kimi K3 2.8T). At MXFP4, one Kimi K3 replica is ~1,561GB — under 8% of ~21TB on GB300 NVL72. Rubin Ultra's NVL576 is another ~8× scale-up jump that more than offsets the one-third cut in HBM per GPU. In the rack-scale era, capacity headroom for long-context, high-concurrency inference is comfortable enough that per-chip density can relax — a different regime from small deployments where weight footprint dominated the HBM budget.

The core mechanism is that stack height does not buy bandwidth. HBM4/HBM4E expose 2048 data I/Os per cube, split across core dies, with a 512 I/O per-die max — so 4-hi is the shortest stack that still saturates all 2048 I/Os. Pricing is largely per GB; value to customers is often bandwidth. Lower stacks are therefore nearly a free lunch on $/bandwidth. SemiAnalysis then builds a stack-reads-per-token frame: at HBM4E's 3,328 GB/s peak (2048 pins × 13 Gbps) and 32-Gb core dies (16/32/48 GB for 4/8/12-hi), an illustrative 100 tok/s sequence has 33.28 GB of bandwidth per token; dividing by stack capacity yields reads of total stack capacity per token. Above 1, bandwidth is "overprovisioned" relative to capacity (and can be absorbed by higher tok/s); below 1, capacity is stranded because the working set cannot exceed bandwidth-per-token. Higher tok/s pushes the ratio down and raises the odds capacity is wasted — the asymmetry that favors bandwidth over capacity when bits are expensive and scarce.

Batching complicates but does not overturn the asymmetry. Amortizing one weight read across users improves throughput; higher concurrency consumes KV capacity and can make workloads capacity-bound. Taller stacks raise throughput up to a per-user latency SLA, after which curves overlap and extra capacity is redundant. When concurrency is capacity-capped, leftover bandwidth can raise tok/s/user and partially offset lower batch size. On a Rubin Ultra NVL576 + HBM4E roofline for Kimi K3 (16.8GB weights/GPU ≈ 2.1GB/stack), at ≥105 tok/s/user 12-hi adds no throughput vs 8-hi; at ≥213 tok/s/user nothing taller than 4-hi helps. Peak throughput gains are modest — ~8% for 8-hi and ~10% for 12-hi vs 4-hi — while stepping down to 4-hi's max throughput more than doubles interactivity. Real achieved bandwidth below peak shifts breakevens left (toward lower interactivity). Against modeled all-in system cost premiums of +12.1% (8-hi) and +26.3% (12-hi) vs a 4-hi Rubin Ultra NVL576 baseline, those throughput gains undershoot the cost increase — so cost/token favors 4-hi at current memory prices and Nvidia's margin stack, before KV offload.

A restricted-HBM InferenceX run on Kimi K3 (16× GB300, 8+8 disaggregated PD; 85% vs 92% HBM utilization — only ~8% less HBM, but ~20GB/GPU less KV, 36–44% lower KV budgets) showed similar throughput until concurrency >~70, then ~30% drop when GPU KV hit 100%, with >10× more DRAM KV reads on the restricted profile. KV offload to DDR (and agentic pause-friendly workloads) therefore substitutes for tall stacks; DeepSeek v4.1 Flash-class ~75% active-KV cuts push the bound toward compute/network rather than capacity. Future-proofing against 3× larger models improves the case for 8-hi below ~180 tok/s/user on cost-adjusted curves, but 12-hi still never beats its BOM premium vs 8-hi; looped transformers / depth scaling, lab HW/SW co-design preference for 4-hi, and installed-base adaptation all argue against over-building capacity optionality. Tokens/HBM-wafer joins tokens/W and tokens/TCO as a scarce-resource metric: 4-hi roughly doubles bandwidth harvest vs 8-hi wafers and triples vs 12-hi, plus better packaging yield, moving the bottleneck toward logic, substrates, integration, and power — where SemiAnalysis expects faster ramp than DRAM — or freeing wafers for starved conventional/server DRAM that agentic CPU-wait phases also need.

Behind the supplier section: only Micron is complying and testing 4-hi for at least two clients; Samsung and SK Hynix have pushed back, preferring to maximize value per stack and bit demand that made HBM the DRAM profitability engine. SemiAnalysis models a ~10% $/GB premium on 4-hi vs 8-hi to amortize base-die share (offset partly by simpler packaging yield), leaving 4-hi higher-margin for suppliers and still attractive $/bandwidth for customers. If Micron is temporarily sole-source, premium margin accrues there until the Koreans want a cut. Fuller SKU/demand-supply detail sits in the Memory Model.

## Framework / Mental Model

**Short-stack HBM optimization (bandwidth king / tokens-per-HBM-wafer).** SemiAnalysis's reusable frame for choosing HBM stack height under wafer scarcity and inference-heavy fleets:

| Component | Definition | Decision use |
|---|---|---|
| Bandwidth invariance | Peak cube bandwidth is independent of stack height; 4-hi is the minimum that saturates all 2048 HBM4/HBM4E I/Os (512 I/O/die cap) | Never trade stack height for bandwidth; height only buys GB |
| Stack-reads / token | (peak BW / tok/s) / cube_capacity; =1 means matched; <1 means stranded capacity; >1 means spare BW usable as higher tok/s | Detect over-provisioned GB before paying BOM |
| Capacity threshold | Enough HBM for weights + hot KV; beyond that, diminishing returns | Stop buying tall stacks once system aggregate clears the threshold |
| Interactivity–concurrency curves | Throughput vs min tok/s/user SLA for 4/8/12-hi; overlap points mark redundant capacity | Pick shortest stack whose curve meets the SLA |
| Cost/token overlay | System TCO premium of taller stacks vs throughput gain at each SLA | Reject height if throughput % < cost % |
| Tokens / HBM wafer | Same BW from fewer dies → ~2× (vs 8-hi) / ~3× (vs 12-hi) bandwidth per wafer, plus packaging-yield uplift | Align with tokens/W and tokens/TCO under DRAM scarcity |
| Supplier premium | Modeled ~10% $/GB premium on 4-hi vs 8-hi to share base-die cost and keep supplier margins | Convert customer ask into win-win SKU rather than bit-destruction |

**Methodology:** (1) separate training vs inference/RL bandwidth–capacity tilts; (2) measure aggregate HBM in the scale-up world, not per GPU; (3) compute stack-reads/token and batching curves on a representative future system (here Rubin Ultra NVL576 + HBM4E); (4) overlay BOM/TCO premiums; (5) stress with real InferenceX KV-offload runs and future 3× model sizes; (6) translate wafer physics into tokens/HBM-wafer and supplier SKU incentives. Evidence below is the numeric output of applying this frame to Kimi K3 / Rubin Ultra / supplier responses; this section is the frame itself.

## Evidence

All figures single-sourced to this 2026-09-13 SemiAnalysis essay unless a named primary inside the piece is restated. Tags: `[1×: SemiAnalysis]` or `[1×: <primary> via SemiAnalysis]`.

### HBM content trend break (Nvidia SKUs)

| Item | Figure | Tag |
|---|---|---|
| Prior industry direction | 12-hi standard; path toward 16-hi+ anticipated <1 year ago | [1×: SemiAnalysis] |
| Next-gen standard | 8-hi becoming new standard | [1×: SemiAnalysis] |
| Rubin Ultra HBM / GPU | 192GB | [1×: SemiAnalysis] / [Memory Model] |
| Conventional Rubin / B300 HBM / GPU | 288GB | [1×: SemiAnalysis] |
| Earlier Rubin Ultra expectation | ~1TB/GPU when 4 compute dies assumed | [1×: SemiAnalysis] |
| Normalized per GPU die | 96GB vs prior 256GB framing | [1×: SemiAnalysis] / [est.] |
| Primary motive named | HBM wafer scarcity vs N3 + CoWoS secured; 8-hi → more cubes/wafer | [1×: SemiAnalysis] |
| Secondary motives | Rising HBM costs; architectural / workload change | [1×: SemiAnalysis] |

### Bandwidth physics and capacity math

| Item | Figure | Tag |
|---|---|---|
| HBM4/HBM4E data I/Os per cube | 2048 | [1×: SemiAnalysis] |
| Max I/Os per core die | 512 → 4-hi minimum to use full cube BW | [1×: SemiAnalysis] |
| HBM4E peak BW / stack | 3,328 GB/s (2048 pins × 13 Gbps) | [1×: SemiAnalysis] / [est.] |
| HBM4E core die | 32-Gb → 16 / 32 / 48 GB at 4 / 8 / 12-hi | [1×: SemiAnalysis] |
| Illustrative BW per token @ 100 tok/s | 33.28 GB | [1×: SemiAnalysis] / [est.] |
| Pricing driver | Primarily GB per stack | [1×: SemiAnalysis] |
| Customer value driver (often) | Bandwidth | [1×: SemiAnalysis] |

### Scale-up capacity vs model growth

| Item | Figure | Tag |
|---|---|---|
| H100 HGX aggregate HBM | 640GB | [1×: SemiAnalysis] / [Nvidia] |
| Llama 3.1 405B share of that | ~63% | [1×: SemiAnalysis] / [HF] |
| H200 incremental HBM / GPU | ~61GB | [1×: SemiAnalysis] |
| H200 HGX aggregate | 1,128GB | [1×: SemiAnalysis] |
| GB300 NVL72 vs H200 HGX aggregate HBM | ~18× | [1×: SemiAnalysis] / [est.] |
| Scale-up world size uplift (NVL72 vs Hopper HGX) | ~9× | [1×: SemiAnalysis] / [est.] |
| Largest open model growth cited | ~7× to Kimi K3 2.8T | [1×: SemiAnalysis] / [Moonshot] |
| Kimi K3 @ MXFP4 replica size | 1,561GB | [1×: SemiAnalysis] / [Moonshot] |
| Share of ~21TB GB300 NVL72 HBM | <8% | [1×: SemiAnalysis] / [est.] |
| Rubin Ultra scale-up | NVL576 = another ~8× vs NVL72 | [1×: SemiAnalysis] |
| Per-GPU HBM cut offset | NVL576 more than offsets −1/3 HBM/GPU | [1×: SemiAnalysis] |

### Roofline / TCO on Rubin Ultra NVL576 + HBM4E (Kimi K3)

| Item | Figure | Tag |
|---|---|---|
| HBM / GPU at 4 / 8 / 12-hi | 128 / 256 / 384 GB | [1×: SemiAnalysis] / [est.] |
| Weights / GPU on this system | 16.8GB (2.1GB / stack) | [1×: SemiAnalysis] / [Moonshot] |
| 12-hi vs 8-hi throughput | No gain at min SLA ≥105 tok/s/user | [1×: SemiAnalysis] / [est.] |
| >4-hi throughput | No gain at min SLA ≥213 tok/s/user | [1×: SemiAnalysis] / [est.] |
| Max tok/s uplift 8-hi vs 4-hi | ~8% | [1×: SemiAnalysis] / [est.] |
| Max tok/s uplift 12-hi vs 4-hi | ~10% | [1×: SemiAnalysis] / [est.] |
| Interactivity at 4-hi max throughput | >2× vs taller-stack max-throughput point | [1×: SemiAnalysis] / [est.] |
| System cost premium 8-hi vs 4-hi baseline | +12.1% | [1×: SemiAnalysis] / [est.] |
| System cost premium 12-hi vs 4-hi baseline | +26.3% | [1×: SemiAnalysis] / [est.] |
| Cost/token verdict at modeled prices | 8-hi and 12-hi higher $/token than 4-hi | [1×: SemiAnalysis] / [est.] |

### Future 3× model stress + real InferenceX offload

| Item | Figure | Tag |
|---|---|---|
| 3× Kimi-class weights + KV | 12-hi +47% tok/s vs 4-hi; 8-hi +36% (at half speed) | [1×: SemiAnalysis] / [est.] |
| 8-hi cost-adjusted worth | Throughput > TCO increase below ~180 tok/s/user | [1×: SemiAnalysis] / [est.] |
| 12-hi vs 8-hi cost-adjusted | Nowhere on curve is throughput gain > BOM premium | [1×: SemiAnalysis] / [est.] |
| InferenceX setup | 16× GB300; 8 prefill + 8 decode | [1×: SemiAnalysis] |
| HBM utilization | 85% restricted vs 92% normal (~8% less HBM) | [1×: SemiAnalysis] |
| KV budget cut | ~20GB/GPU; aggregate 53→34GB (−36%); disagg pairs 44→24GB (−44%) | [1×: SemiAnalysis] / [est.] |
| Throughput divergence | Similar until concurrency >~70; then ~−30% on restricted | [1×: SemiAnalysis] |
| DRAM KV reads at same concurrency | >10× on restricted profile | [1×: SemiAnalysis] |
| DeepSeek v4.1 Flash active KV vs v4 Flash | ~−75% | [1×: SemiAnalysis] |

### Wafer economics and supplier response

| Item | Figure | Tag |
|---|---|---|
| BW harvest 4-hi vs 12-hi wafer | ~3× (same BW, 1/3 the dies) | [1×: SemiAnalysis] / [est.] |
| BW harvest 4-hi vs 8-hi wafer | ~2× | [1×: SemiAnalysis] / [est.] |
| Cubes harvestable vs 8-hi | Could more than double (incl. packaging yield) | [1×: SemiAnalysis] / [est.] |
| Bottleneck shift | Away from HBM wafers → logic (XPU + HBM base die), substrates, PCBs, integration, power | [1×: SemiAnalysis] |
| Freed wafers | Conventional / server DRAM (agentic CPU-wait phases) | [1×: SemiAnalysis] |
| Micron 4-hi stance | Complying; testing for ≥2 clients | [1×: SemiAnalysis] |
| Samsung / SK Hynix stance | Pushed back; not willing to ship 4-hi yet | [1×: SemiAnalysis] |
| Modeled 4-hi $/GB premium vs 8-hi | ~10% | [1×: SemiAnalysis] / [est.] |
| Supplier margin claim | 4-hi higher margin even after base-die amortization; packaging-yield savings | [1×: SemiAnalysis] / [est.] |
| Sole-source implication | MU enjoys premium until Koreans take a cut | [1×: SemiAnalysis] |

## Contradiction Check

**Supports / sharpens:**
- [[Theses/000660 - SK Hynix]] §Key Non-consensus #2 (MR-MUF / stack-height timing): the 20 Aug Damnang/SemiAnalysis read that main Rubin Ultra SKUs move toward HBM4 8-hi 192GB and that yield/capacity/supply stability outweigh 12-/16-hi qualification near-term is now the explicit customer-ask thesis for going further to 4-hi. Challenges the supplier instinct to maximize bits per stack; does **not** by itself trip → LOW (still needs Samsung >35% Rubin **and** >10% YoY HBM price decline).
- [[Theses/MU - Micron Technology]] Qualified-third ≠ first-wave cubes: 4-hi compliance is a differentiated SKU path that can matter even at 0% first-wave 12-hi Rubin attach — but it is **not** the Q3 board-meter ≥10% leg of → HIGH, and does not remove LTA-cap or TrendForce gates. Soft support for "mix-shift dollars without Rubin cubes."
- [[Theses/NVDA - Nvidia]] Risk #4 HBM supply constraints: shorter stacks are Nvidia's revealed preference to clear wafer scarcity against secured CoWoS/N3 — supports easing the constraint without changing CUDA / financing-layer debates. No Conviction Triggers on file.
- [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]] HBF / tiered-memory sleeve: stranded HBM capacity + KV offload to DDR (and agentic pause patterns) is directionally consistent with mixed HBF(+HBM) / cold-KV tiering; still Google-not-NVIDIA attach and 2027-sample timing per existing insights — not a Conviction Trigger (SNDK has none) and not a Kioxia earnings line.
- [[Theses/AMD - Advanced Micro Devices]]: Helios 31TB HBM4 rack math is a peer scale-up world; piece does not claim MI450 stack-height SKUs. No trigger touch.

**Challenges / low-signal:**
- Challenges any residual vault or tape assumption that "more HBM GB/GPU is always better TCO" post-NVL72 — already partially absorbed in 000660's stack-height timing note, now stated as lab HW-team preference for 4-hi.
- Does **not** challenge 000660's Samsung >35% kill or MU's destock/L1 falsifiers; those remain independent.
- Honest low-signal read if treated only as confirming "HBM is scarce": the non-consensus payload is the **direction** of the mix (shorter stacks, MU sole early 4-hi, Korean pushback), not the scarcity fact itself.

## Source Excerpts

> "For inference workloads where memory bandwidth matters the most, 4-hi HBM provides the best $/bandwidth and therefore lowest cost per token."

> "Bandwidth available per cube of HBM is the same regardless of stack height. … 4-hi is the lowest stack height that can get access to all of the 2048 I/Os and maximize bandwidth."

> "One replica of Kimi K3 at 2.8T stored in MXFP4 only takes up 1,561GB, less than 8% of the almost 21TB of HBM available on GB300 NVL72."

> "The all-in system cost increase … of 8-Hi is 12.1% relative to a base 4-hi system and for 12-hi it becomes a 26.3% premium."

> "While 4-hi has been requested by major customers, so far only Micron is complying and testing it for at least 2 clients. However, Samsung and SK Hynix have pushed back on shipping 4-hi and are not willing to do so yet."

> "We believe that memory suppliers can charge a 10% $/GB premium on HBM 4-Hi cubes vs HBM 8-Hi, which is what we have modeled."
