---
date: 2026-11-27
tags: [research, Compute & AI Compute Accelerators, Custom Silicon & Networking Semiconductors, NVDA, ALAB, AMZN, '000660', MRVL, Trainium3, Trainium3n, InferenceX, AgentX, UBenchX, NKI, Scorpio-X, HBM, Short-King, inference-TCO]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://newsletter.semianalysis.com/p/trainium3-inferencex'
source_type: deep-dive
publication: 'SemiAnalysis (paid subscription; full post delivered by email)'
title: 'AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive'
published: 2026-11-27
source_words_basis: '6,098 words: full email body from the H1 through the final UltraServer topology paragraph, excluding frontmatter, the web-view line and the Unsubscribe footer'
capture_note: 'Captured from the full subscriber email (Gmail id 1a21dbb20c07fcd9) with links stripped. The post leans heavily on charts (InferenceX Pareto curves, UBenchX bandwidth sweeps, chip-to-chip latency heatmaps) that did not come through as text. Only figures stated in prose are recorded; chart values are not reconstructed.'
propagated_to: [NVDA, ALAB, MRVL, NBIS, '000660', MU, IREN]
---

# AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive

> Capture note: built from the full paid post as delivered by email. The Pareto frontiers, the end-to-end latency curves, and every bandwidth and latency heatmap were images, so the only numbers recorded here are those SemiAnalysis restates in prose. The authors thank Annapurna Labs (Nafea Bshara, Ron Diamant and team) for teaching them the architecture and validating the benchmark experiments, which matters for how much weight the headline economics can bear.

## Thesis Delta

Consensus, and [[Theses/NVDA - Nvidia]] Key Non-consensus Insights #1 and #2 in particular, still frames Trainium as a cheap-supply-chain ASIC whose economics hold only for Anthropic's frozen transformer workloads, sitting on a software stack (NKI plus the Neuron compiler) that is rewritten each generation and whose developer base is 'Anthropic-concentrated'; SemiAnalysis's InferenceX and AgentX data now puts Trainium3 running vLLM, an open-source serving engine rather than a bespoke Anthropic stack, above every accelerator except Vera Rubin across the entire perf-per-TCO versus p90 interactivity curve, with a modelled 73.5% gross margin at 135 tok/s/user against 53% for the runner-up GB300 on SGLang, and the authors state outright that software 'in the past … was a humongous challenge, but now no longer'. The mechanism the market is underweighting is that the inference contest on agentic workloads is decided by HBM bandwidth per TCO dollar on memory-bound decode rather than by flops, and on that metric Trainium3 carries only 17% of GB300's FP4 flops but 61% of its bandwidth at roughly 30% of its TCO, so the chip that loses the spec-sheet comparison wins the gross-margin comparison wherever tokens are generated rather than prompts ingested.

We should not take the 20-point margin spread at face value. It is measured against GB300 on SGLang, not against GB300 on Dynamo vLLM, and the 25 November Rubin note ([[Research/2026-11-25 - NVDA - SemiAnalysis Rubin NVL72 6.5x GB300 per Dollar on Kimi K3.1 Pro - news]]) showed how quickly InferenceX ratios compress once the strongest engine line for the incumbent is added; it also rests on Z.ai list pricing for GLM-5.3, a 60% fleet utilisation factor and three-year rental prices, and the hardware vendor helped validate the tests. The defensible delta is therefore directional and qualitative: Trainium3 is now at or near frontier inference economics on an open serving stack, which removes the 'software moat' leg of the NVDA bull case for steady-state decode and leaves the general-purpose workload-churn leg (new architectures land on CUDA first) as the load-bearing defence.

Two second-order deltas sit underneath. For [[Theses/000660 - SK Hynix]], consensus prices HBM bit growth as content-per-accelerator rising monotonically with stack height (12-Hi to 16-Hi, HBM4 contract pricing +121% YoY into 2027), whereas Trainium3 earns its margin on 144GB per chip, half of GB300's capacity, and SemiAnalysis's 'Short King' framing says extra HBM capacity has to buy enough throughput at the target latency to justify its cost, which is why 4-Hi is attractive industry-wide and next-generation accelerators are 'primarily using 8-Hi'; on the ASIC share of the market HBM growth is thus more unit-driven than height-driven. For [[Theses/ALAB - Astera Labs]], consensus treats the 320-lane Scorpio X scale-up switch as a plan with a diversification narrative attached; the post confirms it is a deployed AWS SKU (Trainium3n, eight 320-lane Scorpio X per rack forming a single switch plane, all-to-all bandwidth 2.8x gen1), which strengthens the content leg and deepens the single-anchor leg at the same time.

Conviction-trigger touches (flag only, for $sync; nothing here changes conviction or status): ALAB → CLOSE trigger (Amazon shifts Scorpio-class content on a Trainium generation) moves further away for the Trainium3 generation, while the → LOW concentration condition is reinforced rather than relieved. MRVL → HIGH trigger #2 (Marvell-packaged Trainium3 allocation ≥400K) and → CLOSE trigger #3 (Trainium4 socket exclusively to Alchip) are untouched: the post does not name the design or packaging partner. NVDA has no Conviction Triggers section, so this lands against Insight #1/#2 and the §Mental Models disconfirming check. Mental-model triggers fired: Industry-Semis #8 (architecture transitions remap the bottleneck: decode economics move the scarce resource from flops to bandwidth per dollar), Industry-Semis #10 (anchor concentration at ALAB), Generalist G-13 (the single mispriced operating variable is decode bandwidth per TCO dollar, not peak flops) and the Value Layer Monopoly disqualifier 'falling switching costs / commoditising layer' as applied to CUDA on inference.

## Summary

SemiAnalysis's argument opens from architecture history: the Nvidia GPU was built to shade pixels, and every generation since Volta has bolted on another AI-specific unit to fix the bottleneck the previous one exposed (Tensor Cores in Volta, TMA for tile movement between HBM and SRAM in Hopper, Tensor Memory for accumulation in Blackwell), while stripping graphics hardware out of the datacenter parts. Trainium, by contrast, was designed ground-up with tiles as a first-class primitive rather than a sea of threads with tile engines attached, and the authors' claim is that Trainium3 'behaves the way the physics says it should'. The post's method follows from that claim: for every unit they build a first-principles model (systolic-array fill, stream and drain; PSUM lane bandwidth; descriptor generation overhead) and then measure it with UBenchX, their open-source microbenchmark suite, so deviations from the model become the findings. Seven months after the previous Trainium3 article, Trainium3 and TPUs are now live on InferenceX, and the authors say both are 'trading blows or even winning' against GB300 on cost to generate tokens at TCO, an advantage they attribute not only to Amazon's ultra-low-cost supply chain but to specific microarchitectural decisions.

The first section is the economics. AgentX replays real coding-agent sessions against a Trainium3 server to approximate production agentic inference, and on InferenceX Trainium3 with vLLM (on 'PDS', the post's prefill-decode split) sits ahead of every accelerator other than Vera Rubin across the full TCO-versus-p90-interactivity frontier, and is competitive on end-to-end latency across the curve. Where it lags is time-to-first-token, which the authors attribute to prefill being compute-bound (Trainium3 has 2,517 FP4 TFLOPS against 15,000 for Blackwell Ultra) and to Trainium's reliance on pipelined prefill, which trades latency for throughput; decode, being memory-bound, is where 4.9 TB/s per chip against GB300's 8.0 TB/s at roughly 30% of the TCO converts into the margin lead. The 73.5% versus 53% gross-margin comparison at 135 tok/s/user (a typical OpenRouter speed) is presented as the headline result, and it is achieved with 144GB of HBM per chip, which the authors use to reinforce their 'Short King' view of HBM capacity.

The second argument is that the serving software now mirrors the hardware topology, and that this is the reason the economics land. A prefill node is a 16-stage pipeline, one chip per stage, with the chip's 8 NeuronCores splitting each chunk so that all tensor and expert parallelism stays on-chip, because the collective benchmarks show chip-level exchanges well ahead of any wider group and all-to-all (the MoE pattern) degrading once it leaves the chip; the binding constraint per stage then becomes TensorE, where the new MXFP4 matmul modes do the work. Decode inverts this: one copy of the model is spread across all 128 NeuronCores of a 16-chip node at LNC=1, each core its own rank with local HBM, two routed experts per core for multi-user GLM-5.3, with nested core groups (half-chip, chip, tray, two trays, half-node, node) so that dense and shared-expert exchanges stay inside a chip or tray, while activations are gathered and expert outputs reduced across all 128 cores on every layer, which does cross the switch. The authors note that Nvidia added locality domains in CUDA 13.4 to pin Rubin kernels to one die's memory in the same way, i.e. the incumbent is converging on Trainium's memory-domain model rather than the reverse. They also assert that Trainium's profiler is the industry state of the art, cite Anthropic's head of performance saying performance analysis on Trainium is 'way better' than on Nvidia GPUs, and demonstrate the profiler's granularity by rendering a figure-skating routine out of a real hardware trace.

The second half of the post is the microbenchmark record, and its scope is narrower than the headline: these are single-core, single-chip and rack-level measurements on one cluster type (NL32x2 Switched, gen1 switch trays, with a gen2 comparison), not a fleet study. Within that scope the findings cut both ways. Descriptor generation lets static and hardware-DGE DMA reach high HBM utilisation at small message sizes (which SemiAnalysis says is not possible on Nvidia GPUs), PSUM reads hit theoretical bandwidth with near-zero penalty for parallel engine access, and TensorE latency is independent of the M dimension, which helps small-batch decode. Against that, gather and scatter must fall back to software DGE, which performs 'significantly worse', so indirect-access patterns suffer; FP8 double-row mode only beats BF16 at larger N and throttles more often; MXFP8 runs at 68.6% MFU at full chip because of power throttling; SBUF-to-SBUF collectives flatten above about 2 MiB; and EFA cross-rack links deliver roughly 1.65x less bandwidth than NeuronLink, with all-to-all across racks barely supported. The gen2 'Trainium3n' rack, built on 320-lane Astera Scorpio X switches in a single plane, removes the dual-plane checkerboard of gen1 and lifts all-to-all bandwidth 2.8x, making rack-level collectives cost almost the same as node-level ones.

## Framework / Mental Model

**1. First-principles systolic-array performance model (SemiAnalysis UBenchX method).** Components: (a) instruction latency for a 128×128 processing-element grid as fill (R−1 cycles, the staggered input edge filling) + stream (N cycles for the last row of the moving matrix to enter) + drain (C−1 cycles for the last element to reach the bottom-right PE), giving (127 + N + 127) = N+254 cycles; (b) initiation interval of roughly N cycles in steady state, because consecutive moving matrices can be streamed back to back once fill and drain are amortised; (c) M (the stationary free dimension) has no effect on either metric. Methodology: derive the expected cycle count from the array geometry, measure it, and attribute the residual to named overheads. Applied here, measured latency fits N+393 (a ~140-cycle overhead, plausibly the PSUM write), the initiation interval fits N plus a 6-cycle constant for N ≥ 64 and M = 128, and the model breaks below N ≈ 64 (30 cycles at N = 8). The same approach is applied to PSUM bandwidth (4 bytes per cycle per lane × 128 lanes = 512 bytes per cycle) and to transcendental throughput (1 element per cycle per lane on ScalarE, 2 FP32 or 4 BF16 on VectorE). The value for us is reusable: any accelerator claim can be tested by asking whether measured throughput follows the geometry, and where it does not, which overhead the vendor is hiding.

**2. 'Short King' HBM capacity test.** Component: additional HBM capacity per accelerator is only worth buying if it delivers enough extra throughput at the target latency to cover its cost. Methodology: hold the latency target (here p90 interactivity), compare throughput per TCO dollar across capacity points, and size the stack height to the knee. Output in this post: Trainium3 reaches the top margin result with 144GB per chip, half of GB300; 4-Hi is described as attractive industry-wide; next-generation accelerators are 'primarily using 8-Hi'. This is a direct lens on [[Sectors/DRAM & HBM Memory]] content-per-accelerator assumptions.

**3. Topology-mirrored parallelism.** Component: place the heaviest exchange (expert all-to-all in prefill, activation gather and expert reduce in decode) at the smallest topology level that can contain it, because bandwidth falls in steps at each boundary (core pair sharing an HBM stack, chip, tray direct link, in-rack switch hop, cross-rack cable, EFA). Methodology: map the latency/bandwidth matrix first, then choose pipeline versus expert parallelism per phase. Output: prefill keeps tensor and expert parallelism on one chip and pipelines across 16 chips; decode spreads experts across 128 cores but nests the dense and shared-expert collectives inside a chip or tray.

## Evidence

**Inference economics (InferenceX / AgentX)**

| Metric | Trainium3 | Comparator | Tag |
|---|---|---|---|
| FP4 dense compute per chip | 2,517 TFLOPS | Blackwell Ultra 15,000 TFLOPS (Trainium3 ≈ 17%) | [1×: SemiAnalysis] |
| HBM bandwidth per chip | 4.9 TB/s | GB300 8.0 TB/s (≈ 61%) | [1×: SemiAnalysis] |
| TCO relative to GB300 | ~30% | 100% | [1×: SemiAnalysis] |
| HBM capacity per chip | 144GB | ~half of GB300 per GPU | [1×: SemiAnalysis] |
| Gross margin at 135 tok/s/user p90 | 73.5% (vLLM) | GB300 + SGLang 53% (runner-up) | [1×: SemiAnalysis] |
| Margin assumptions | Z.ai list token price, 60% fleet utilisation, 3-year rental prices | same basis for all | [1×: SemiAnalysis] |
| Perf/TCO frontier rank | Best of all accelerators except Vera Rubin across the full p90 interactivity curve | Vera Rubin ahead | [1×: SemiAnalysis] |
| Weak spot | p90 TTFT lags GB300 in some cases (prefill compute-bound, pipelined prefill) | GB300 | [1×: SemiAnalysis] |
| Model used for decode layout | GLM-5.3, two routed experts per NeuronCore, LNC=1 | n/a | [1×: SemiAnalysis] |

**Chip organisation**

| Item | Value | Tag |
|---|---|---|
| NeuronCores per chip | 8 (NeuronCore-v4), 2 dies × 2 SENGs × 2 cores | [1×: SemiAnalysis] |
| HBM stacks per chip | 4, each private to one core pair (four separate HBM domains) | [1×: SemiAnalysis] |
| Default logical core | LNC=2 (two cores sharing a stack, SPMD) | [1×: SemiAnalysis] |
| Chips per node / per rack / per UltraServer | 16 / 32 / 64 (4 nodes in 2 racks) | [1×: SemiAnalysis] |
| SBUF / PSUM per core | 128 lanes × 256 KiB (32 MiB) / 128 lanes × 16 KiB | [1×: SemiAnalysis] |
| Main DMA engines per core | 16, plus 8 GpsimdE-integrated DMA engines, 2 DGEs | [1×: SemiAnalysis] |
| Boost clock | 2.4 GHz (clock-limited profile 2 GHz) | [1×: SemiAnalysis] |

**HBM and on-chip memory bandwidth (single NeuronCore unless stated)**

| Test | Result | Tag |
|---|---|---|
| Static descriptors, 64 KiB load / store | 492 GB/s (80%) / 544 GB/s (88.8%); near peak by ~256 KiB | [1×: SemiAnalysis] |
| Hardware DGE, 64 KiB load / store | 398 GB/s (65%) / 476 GB/s (77.7%); matches static after 256 KiB | [1×: SemiAnalysis] |
| Software DGE | 'significantly worse'; indirect access (gather/scatter) forced onto swdge | [1×: SemiAnalysis] |
| 8 cores concurrently | utilisation drops only ~3% at large messages | [1×: SemiAnalysis] |
| PSUM→SBUF read, 32 KiB | ScalarE 453.9 B/cycle, VectorE 413.9 B/cycle | [1×: SemiAnalysis] |
| PSUM→SBUF read, ~256 KiB | near 512 B/cycle theoretical = 614.4 GB/s per engine; 1,024 B/cycle with both in parallel | [1×: SemiAnalysis] |
| Instruction issue overhead | ScalarE ~8 cycles, VectorE ~16 cycles | [1×: SemiAnalysis] |

**TensorE**

| Test | Result | Tag |
|---|---|---|
| Matmul latency model vs measured | N+254 modelled; N+393 measured (~140-cycle overhead) | [1×: SemiAnalysis] |
| Initiation interval | N + 6 cycles for N ≥ 64, M = 128; 30 cycles at N = 8 | [1×: SemiAnalysis] |
| Dependence on M | none at N = 512 (helps small-M decode) | [1×: SemiAnalysis] |
| Alternating LoadStationary / MovingMultiply | >90% utilisation at N = 64; near theoretical above N = 128 | [1×: SemiAnalysis] |
| FP8 double-row (K = 256) | same latency as BF16; under-performs BF16 until N ≈ 96, 2x only after N ≈ 256; throttles more | [1×: SemiAnalysis] |
| Quad-MXFP8 (K = 512 packed to 128) | similar latency to BF16; 4x throughput only for N > 128; quantisation offloaded to user | [1×: SemiAnalysis] |
| Row tiling (tiles 32×128, 64×128) | near 2x / 4x boost for N ≥ 128; ~90% of full-array throughput, gap closes at N = 512 | [1×: SemiAnalysis] |

**Full-chip power throttling at (M, N) = (128, 512), 8 kernels on 8 cores**

| Precision | MFU at 2.4 GHz boost | Under 2 GHz clock-limited profile | Tag |
|---|---|---|---|
| BF16 | near max | near max of 2 GHz rate (~80% of original MFU) | [1×: SemiAnalysis] |
| FP8 double-row | ~90% | near max of 2 GHz rate | [1×: SemiAnalysis] |
| MXFP4 | ~90% | near max of 2 GHz rate | [1×: SemiAnalysis] |
| MXFP8 | 68.6% | 84.5% of 2 GHz rate (true MFU +1.9pp) | [1×: SemiAnalysis] |

**Transcendentals**

| Test | Result | Tag |
|---|---|---|
| Exponential, ScalarE | 1 element/cycle/lane theoretical; near peak by fdim = 256; latency saturates at fdim = 16 | [1×: SemiAnalysis] |
| Exponential, VectorE (new nisa.exponential) | 2 FP32 or 4 BF16 elements/cycle/lane; BF16 needs fdim = 1,024 to near 512 elements/cycle | [1×: SemiAnalysis] |
| Common LLM activations | all identical, near 128 elements/cycle at fdim = 256 | [1×: SemiAnalysis] |

**Intra-chip and collective communication**

| Test | Result | Tag |
|---|---|---|
| sendrecv via GpSIMD DMA vs main DMA | up to 2.6x lower latency at 512 B; crossover at 32 KiB | [1×: SemiAnalysis] |
| sendrecv main DMA saturation | ~572 GB/s at 14 MiB | [1×: SemiAnalysis] |
| Core barrier semaphore overhead | 10–20% latency | [1×: SemiAnalysis] |
| Inferred HBM write burst | 32 bytes (latency drops 2–3x from 16 B to 32 B partitions) | [1×: SemiAnalysis] |
| Chip-level vs node/rack/UltraServer collectives, <16 MiB | 1.5x–3x bandwidth; all-to-all 9x–10x | [1×: SemiAnalysis] |
| NeuronLink vs cross-rack EFA, 2 nodes | ~1.65x bandwidth; all-to-all 31 GB/s intra-rack vs 8 GB/s EFA | [1×: SemiAnalysis] |
| sb2sb collectives | run to 24 MiB (all-reduce 16 MiB); on par with HBM-to-HBM up to ~2 MiB, then flatten except all-to-all | [1×: SemiAnalysis] |

**Trainium3n (gen2 switch tray) vs gen1**

| Item | Gen1 | Gen2 / Trainium3n | Tag |
|---|---|---|---|
| Rack switch | 160-lane Astera Scorpio X, dual switch plane | 320-lane Astera Scorpio X, 8 switches form one plane | [1×: SemiAnalysis] |
| Max in-rack hops | 2 (switch + tray link) | 1 switch hop | [1×: SemiAnalysis] |
| All-to-all bandwidth (large messages) | baseline | 2.8x | [1×: SemiAnalysis] |
| All-reduce / reduce-scatter, UltraServer, small messages | baseline | ~20–25% faster | [1×: SemiAnalysis] |
| Chip-to-chip: tray partner | n/a | ~800 GB/s | [1×: SemiAnalysis] |
| Chip-to-chip: any in-rack chip | checkerboard by parity | ~500 GB/s, ~4,250 cycles small-message | [1×: SemiAnalysis] |
| Cross-rack peer (direct cable) | n/a | ~200 GB/s, in-rack latency | [1×: SemiAnalysis] |
| Cross-rack non-peer | n/a | ~160 GB/s, ~2x latency; up to a fifth lower when all 16 pairs run | [1×: SemiAnalysis] |

## Contradiction Check

**[[Theses/NVDA - Nvidia]], Key Non-consensus Insights #1 and #2 and the integration-cost table (challenged).** The thesis table lists Trainium's new-workload path as 'NKI + C++ custom operators required', 'Neuron compiler tuning per model architecture' and a developer base that is 'Anthropic-concentrated', and Insight #2 reads Amazon funding Anthropic engineers as an admission that hyperscalers pay for work CUDA gives away. This post weakens the inference half of that argument on three counts: the frontier economics are achieved on vLLM rather than a private stack; the decode layout runs GLM-5.3, a non-Anthropic open-weights model; and the profiler, the tool that determines how quickly performance engineers can close the gap on a new model, is judged better than Nvidia's by the people who use both. What survives is the general-purpose workload-churn argument in Insight #1: the post measures one stable MoE inference workload, it shows real gaps exactly where new workloads would hit first (gather/scatter on software DGE, MXFP8 throttling, prefill compute deficit, thin cross-rack all-to-all), and nothing here addresses training or non-transformer workloads. The honest read for the thesis is that the moat is narrowing to 'new and irregular workloads plus training', which is a smaller revenue base than the thesis currently assumes, and that the §Mental Models disconfirming check (which already names inference fragmentation compounding faster than consensus) now has a concrete datapoint. This should also be read beside [[Research/2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news]]: if model-written kernels compress porting time and an open engine already runs well on Trainium3, the CUDA switching-cost leg erodes from two directions at once. The thesis still lacks a Conviction Triggers section, so there is no pre-registered falsifier for this to hit; the gap is worth closing at the next $sync.

**[[Theses/NVDA - Nvidia]], Vera Rubin (supports).** Trainium3 is beaten only by Vera Rubin on the frontier, which fits the 25 November InferenceX read that Rubin's lead over GB300 is real but much smaller than the 6.5x headline once the strongest GB300 engine is added. The competitive pressure is therefore on the installed and still-shipping GB300 fleet's pricing rather than on Rubin's order book, which bears on GPU rental prices and so on [[Theses/NBIS - Nebius Group]] (see [[Research/2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s]]): a Trainium3 token produced at a materially lower TCO is a ceiling on what a GB300 hour can earn for inference.

**[[Theses/ALAB - Astera Labs]], Insight #1 and #2, → LOW and → CLOSE triggers (supports #1, reinforces the #2 risk).** Insight #1's claim that Scorpio is a scale-up fabric switch and not a retimer adjunct is confirmed at the anchor: Trainium3n uses eight 320-lane Scorpio X per rack as the only switch plane, gen1 used 160-lane parts, and the gen2 rack's 2.8x all-to-all gain is precisely what MoE inference needs, so AWS has an engineering reason to keep migrating to the higher-content SKU. That makes the → CLOSE condition (Amazon shifting Scorpio-class content away on a Trainium generation) less likely for Trainium3. It does nothing for Insight #2's diversification test and arguably worsens it: the better Trainium3 performs, the more Scorpio X revenue concentrates on one customer, so the → LOW condition (top customer >70% through FY2026) becomes more likely, not less. The Trainium4 socket, where the NVHBM and Annapurna controller work ([[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]) and NVLink Fusion are in play, is the generation that decides CLOSE, and this post is silent on it.

**[[Theses/MRVL - Marvell Technology]], Insight #1 and Conviction Triggers (low signal).** The post does not identify Trainium3's design or packaging partner, so → HIGH trigger #2 (Marvell-packaged Trainium3 ≥400K units) and → CLOSE trigger #3 (Trainium4 exclusively to Alchip) are untouched; the [[Sectors/Custom Silicon & Networking Semiconductors]] note records Trainium3 back-end and package design as an Alchip win. The only read-through is indirect: a more competitive Trainium raises the value of whichever Trainium4 seat Marvell holds (Photonic Fabric via the Amazon warrant), but this is a supply-side inference, not evidence.

**[[Theses/000660 - SK Hynix]], §Industry Context HBM pricing and content assumptions (challenges, modestly).** The thesis carries HBM4 12-Hi to 16-Hi as the value path and +121% YoY HBM4 pricing into 2027. SemiAnalysis's Short King result says the best inference margin in the dataset was earned with half the HBM capacity of the incumbent GPU and that 4-Hi and 8-Hi, not 12-Hi and 16-Hi, are where next-generation accelerators are landing. If ASICs keep taking inference share (see [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]]), HBM demand grows with accelerator units and bandwidth rather than with capacity per socket, which favours whichever supplier wins the volume ASIC sockets on cost and yield over the one that wins the tallest stacks on Rubin. This does not break the share or MR-MUF insights, but it trims the content-per-accelerator component of the bull case and should be weighed against the HBM shortage evidence rather than dismissed.

**Live Portfolio exposure.** NVDA (Medium), NBIS (Full) and 000660 (High) are the held names this touches; ALAB is a draft thesis, not held; MRVL is held Low and is not materially affected. Net for the book: modestly negative for the GPU-inference pricing assumptions embedded in NVDA and NBIS, modestly negative for HBM content-per-socket, neutral for MRVL.

## Source Excerpts

- 'In comparison, the Trainium microarchitecture is built ground-up specifically for ML workloads, with tiles as a first-class primitive instead of having a sea of threads and then bolting on tensor/tile compute and data movement engines.'
- 'This advantage is not purely due to Amazon's ultra low cost supply chain. It's also due to microarchitectural decisions.'
- 'Trainium3 has only 17% the theoretical FP4 flops as Blackwell Ultra (2,517 TFLOPS versus 15,000 TFLOPS). It has more competitive interactivity since decode is memory bound and Trainium3 has 4.9 TB/s per chip against 8.0 TB/s for GB300, 61% of the bandwidth at about 30% the TCO.'
- 'At a p90 interactivity of 135 tok/s/user … Trainium3 with vLLM yields the highest profit margin at 73.5%, compared to runner up GB300 + SGLang at 53% (at 3 year rental prices). This assumes Z.ai list price for token pricing and a 60% hardware fleet utilization factor.'
- 'Additional HBM capacity must deliver enough extra throughput at the target latency to justify its cost. This is also why 4-Hi is attractive industry wide option and next generation accelerators are primarily using 8-Hi.'
- 'While TMA is able to perform gather and scatter operations, not even the latest NeuronCore DGE can do so. As a result, NKI constrains DMA copy mode to swdge when performing indirect memory accesses.'
- 'This shows power throttling is a critical issue for the MXFP8 matrix multiplication using TensorE.'
- 'Gen1 uses 160-lane Astera Scorpio X switches … gen2, labeled as Trainium3n (trn3n) in AWS documentation, employs 320-lane Astera Scorpio X switches, and 8 switches form a single switch plane to connect all chips in a rack.'
- 'Nvidia added locality domains in CUDA 13.4 to pin Rubin kernels to one die's memory in the same way.'
- SemiAnalysis flags CollectiveX, a more realistic collective-pattern benchmark, as launching publicly 'in a few weeks', which is the next test of whether the cross-rack all-to-all weakness constrains larger MoE deployments.
