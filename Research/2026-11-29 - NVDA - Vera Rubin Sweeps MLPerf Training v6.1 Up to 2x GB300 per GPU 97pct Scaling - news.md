---
date: 2026-11-29
tags: [research, ai-compute, mlperf, vera-rubin, NVDA]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://themondonews.com/technology/nvidia-vera-rubin-debuts-with-strong-performance-dominating-mlperf-training-and-inference-benchmarks'
source_type: news
propagated_to: ['NVDA', 'NBIS', 'CRWV', 'AMD']
---

<!-- vault_filename: 2026-11-29 - NVDA - Vera Rubin Sweeps MLPerf Training v6.1 Up to 2x GB300 per GPU 97pct Scaling - news.md -->

# NVIDIA Vera Rubin Debuts with Strong Performance, Dominating MLPerf Training and Inference Benchmarks

## Thesis Delta

Consensus has moved on from "can Rubin ship?" to two worries. Neocloud GPU rental prices are softening, and the installed Blackwell base may lose value faster than its depreciation schedule assumes (see [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]]). Rubin's first MLPerf Training round (v6.1, results released 16 Nov 2026 US) cuts both ways on that debate. The headline "up to 2x GB300 per GPU" holds only for the largest MoE workload, DeepSeek-V3 671B. The median gain across the seven benchmarks is about 1.5x. That is a normal generational step, not a cliff that strands GB300 overnight. The less-noticed result works against the useful-life bears. Nvidia's own unverified reruns show the newer software stack cutting GB300 time-to-train by roughly 20–28% on the same hardware. So the installed base keeps getting cheaper per unit of work, which supports Blackwell's productive life. It also pushes down the rental price per unit of output. For [[Theses/NVDA - Nvidia]] this confirms the Rubin performance roadmap without moving revenue quality. The live question is still earnings quality, not product leadership. Flag only; no conviction change.

## Summary

This is a new round, not the September material already in Research ("MLPerf Vera Rubin First Peer Review", 2026-09-17). The sources call MLPerf Training v6.1 Vera Rubin's *training* debut. They also cover a separate first submission to the new MLPerf Endpoints v1.0 agentic-inference benchmark (published 9 Nov 2026 US). The primary source is a Mondo News rewrite (28 Nov 2026) of Nvidia's corporate blog (16 Nov), with garbled partner names ("Nevius" for Nebius, "Cry", "azur"). It is a single-origin vendor narrative. The training numbers are MLCommons-verified submissions. The Endpoints Vera Rubin figures are explicitly preliminary, pending MLCommons validation and peer review. Mondo's argument is breadth plus generational pace. Nvidia was the only platform to submit across every benchmark category: LLM pre-training, image generation, recommender and RL post-training. Rubin NVL72 delivered up to 2x GB300 NVL72 per GPU at debut. CUDA software optimisation is expected to keep raising that number, which Nvidia frames as "increasing the value of infrastructure customers invest in today over time."

The second source is Nvidia's technical blog (Ghodsian and Eryilmaz, 16 Nov), which Mondo cites. It gives the per-benchmark detail. Rubin NVL72 had the fastest time on six of seven benchmarks. On the seventh, DeepSeek-V3, the absolute record went to a 10,240-GPU GB300 NVL72 cluster (1.38 minutes across 160 racks). Nvidia's stated mechanism is the network. DeepSeek-V3 is a dropless MoE where expert parallelism turns each iteration into all-to-all traffic. Rubin's copper NVLink 6 spine (3.6 TB/s per GPU, 260 TB/s per rack) keeps expert dispatch off the critical path, and ConnectX-9 SuperNICs over Quantum-X800 InfiniBand or Spectrum-X Ethernet scale it out with adaptive routing and congestion control. Nvidia argues that this is why the biggest generational gain lands on the most communication-heavy model.

The blog adds three things Mondo drops. (1) A new agentic RL post-training benchmark, Qwen 3.5 397B GRPO. Rubin's lead here is narrower, about 1.3x at 1,024 GPUs. Nvidia stresses that the CPU-bound environment simulation runs on Vera CPUs: more than 22,500 concurrent RL environments across 256 CPUs in one Vera CPU rack. (2) Unverified post-submission reruns on a newer software build, showing gains for *both* GB300 and Rubin. (3) Ecosystem breadth: 80% of all closed-division submissions ran on Nvidia platforms across 20 partner organisations. Rubin systems are described as generally available through cloud partners. Neither source gives competing-accelerator results, prices, or perf-per-dollar.

On inference, Mondo relays the Endpoints claim that Rubin NVL72 delivered more than 10x GB300 NVL72 throughput per watt on Kimi K3 agentic workloads "at the same response speed." The footnote shows the two runs used very different operating points. That matters for how much weight the 10x deserves (see Contradiction Check).

## Evidence

**MLPerf Training v6.1, per-GPU Vera Rubin NVL72 vs GB300 NVL72 (closed division)**

| Benchmark | Type | GPUs | Rubin vs GB300 | Tag |
|---|---|---|---|---|
| DeepSeek-V3 671B | MoE pre-train | 1,024 | 2x (4.14 vs 8.03 min) | [web: developer.nvidia.com; MLCommons 6.1-0116/0030] |
| Qwen3.5 397B GRPO (RL) | MoE post-train | 64 | 1.4x | [web: developer.nvidia.com] |
| Qwen3.5 397B GRPO (RL) | MoE post-train | 1,024 | 10.44 vs 13.78 min (~1.32x [est.]) | [web: developer.nvidia.com; 6.1-0117/0031] |
| gpt-oss 20B | MoE | 64 | 1.6x | [web: developer.nvidia.com] |
| Llama 2 70B LoRA | Dense fine-tune | 72 | 1.5x | [web: developer.nvidia.com] |
| Llama 3.1 8B | Dense | 72 | 1.6x | [web: developer.nvidia.com] |
| FLUX.1 | Diffusion | 72 | 1.5x | [web: developer.nvidia.com] |
| DLRMv4 | Recommender | 128 | 1.4x | [web: developer.nvidia.com] |

**Scale and fabric**

| Item | Value | Tag |
|---|---|---|
| Rubin DeepSeek-V3 scaling, 256→1,024 GPUs (4→16 racks) | >97% efficiency; ~16 min → ~4 min | [2 sources, one origin: Nvidia] |
| Largest clusters of the round | Nvidia 10,240-GPU GB300 NVL72; Azure 10,240-GPU GB200 NVL72 (2,560 nodes) | [2 sources, one origin: Nvidia] |
| Fastest absolute DeepSeek-V3 | 1.38 min, GB300 NVL72, 10,240 GPUs / 160 racks | [web: developer.nvidia.com] |
| NVLink 6 (copper spine) | 3.6 TB/s per GPU; 260 TB/s per rack; 72 GPUs + 36 CPUs | [web: developer.nvidia.com] |
| GRPO inference backends | TensorRT-LLM 10.44 min; vLLM 10.94 min | [web: developer.nvidia.com] |
| Vera CPU rack | >22,500 concurrent RL environments across 256 CPUs | [1×: Nvidia] |
| Nvidia share of closed-division submissions | 80%, 20 partner organisations | [1×: Nvidia] |

**Unverified Nov 2026 software reruns (same hardware/config; not MLCommons-reviewed)**

| Benchmark (GPUs) | GB300 v6.1 → rerun | Rubin v6.1 → rerun | Rubin/GB300 gap verified → rerun | Tag |
|---|---|---|---|---|
| Llama 3.1 8B (72) | 11.541 → 9.211 min | 7.162 → 6.140 min | ~1.61x → ~1.50x [est.] | [1×: Nvidia] |
| gpt-oss 20B (64) | 18.24 → 13.151 min | 11.213 → 8.080 min | ~1.63x → ~1.63x [est.] | [1×: Nvidia] |
| DLRMv4 (128) | 3.871 → 2.940 min | 2.829 → 1.628 min | ~1.37x → ~1.81x [est.] | [1×: Nvidia] |
| Rubin 8-GPU Llama 3.1 8B / gpt-oss / DLRMv4 | — | 36.242→31.737 / 37.521→32.553 / 12.646→9.140 min | — | [1×: Nvidia] |

**MLPerf Endpoints v1.0, Kimi K3 agentic (Rubin preliminary, GB300 verified)**

| Item | Rubin NVL72 | GB300 NVL72 | Tag |
|---|---|---|---|
| Accelerators | 32 | 48 | [1×: Nvidia footnote via Mondo] |
| Concurrency | 1,024 queries | 48 queries | [1×: Nvidia footnote] |
| System throughput | ~41,414 tok/s | ~2,210 tok/s | [1×: Nvidia footnote] |
| Per-user interactivity | ~50.4 tok/s | ~56.2 tok/s | [1×: Nvidia footnote] |
| TTFT P90 | ~4.67 s | ~2.31 s | [1×: Nvidia footnote] |
| Operating power | ~100.9 kW | 60 kW | [1×: Nvidia footnote] |
| Throughput per kW | ~410 [est.] | ~37 [est.] | ratio ~11x, the ">10x" claim |

Other: Thinking Machines Lab's NVFP4/MXFP8 recipe on GB300 sped up pre-training and fine-tuning by 8% and RL by 20% vs full MXFP8 [1×: Nvidia]. Firmus posted the fastest GB300 8-GPU results (gpt-oss 20B 52.90 min; Llama 3.1 8B 52.40 min) using AI-generated kernels [1×: Nvidia].

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Summary ("demand half settled") and §Risks ("earnings quality replaces demand as the live risk"), as quoted in [[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]]:** this **supports** the product-leadership assumption underneath the thesis. Rubin passed every training benchmark on its first try, ran on shipping software (NeMo 26.09, NeMo RL, PyTorch) and was the only full-suite submitter. It does **not** touch the live risk. Nothing here speaks to gross margin, the ~$390B supply commitments, or the SEC disclosure probe. A sweep is the expected outcome for Nvidia, so this is a low-signal confirmation, not new evidence. The thesis has no `## Conviction Triggers` section to test.
- **"Up to 2x" vs the median:** the 2x figure appears only on DeepSeek-V3 at 1,024 GPUs. Five of seven benchmarks sit at 1.4–1.6x per GPU, and the new RL benchmark is about 1.3x at scale. Per-GPU comparisons also ignore Rubin's higher unit price and power. Neither source gives perf-per-dollar or training perf-per-watt. Anyone modelling Rubin ASP uplift against a "2x" value claim is over-reading the benchmark.
- **Useful-life / neocloud depreciation debate ([[Theses/NBIS - Nebius Group]], [[Theses/CRWV - CoreWeave]], and [[Research/2026-10-06 - NVDA NBIS - Cognition Vera Rubin 4.8x GB200 V100 Useful Life - news]]):** two-sided. A ~1.5x per-GPU step means new Rubin capacity undercuts GB300 rentals per unit of work, which fits the softening Blackwell spot prices in [[Research/2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s - news]]. But Nvidia's reruns show GB300 time-to-train falling 20–28% on software alone [est.], so a GB300 keeps earning longer than a static hardware view implies. On Llama 3.1 8B the Rubin/GB300 gap *narrowed* after the reruns, from ~1.61x to ~1.50x. On DLRMv4 it widened. The net is more output per installed GPU at a lower price per unit of output. That is good for Nvidia's installed-base narrative and neutral to negative for neocloud pricing power.
- **Nvidia's "up to 2.4x" rerun chart compares unlike stacks:** the chart sets Rubin on the *new* software against GB300 on the *old* verified submission. That is how DLRMv4 gets to 3.871 / 1.628 ≈ 2.38x. Like-for-like on the same rerun stack the DLRMv4 gap is about 1.8x. Treat 2.4x as marketing.
- **Endpoints ">10x per watt" is not like-for-like:** Rubin ran 32 accelerators at 1,024 concurrency drawing ~100.9 kW. GB300 ran 48 accelerators at 48 concurrency drawing 60 kW. Rubin's TTFT was about twice as long, and GB300's per-user speed was slightly higher. Per accelerator, Rubin shows ~1,294 tok/s against ~46 tok/s for GB300 (~28x) and ~3.2 kW against ~1.25 kW [est.]. That gap is too large to be silicon alone. It reflects different submitted operating points and an unvalidated Rubin run. The direction (better tokens per watt at a matched ~50 tok/s per-user floor) fits [[Research/2026-10-03 - NVDA NBIS 000660 - Vera Rubin AgentX Serving Band - news]]. The magnitude should not anchor any power-limited revenue model until MLCommons validates it.
- **Competition ([[Theses/AMD - Advanced Micro Devices]]):** the sources show only that Nvidia was the sole full-suite submitter and held 80% of closed-division entries. They give no AMD, TPU or other accelerator times, so nothing here says competitors are behind on specific workloads. Absence from a benchmark is not evidence of inferiority. No change.
- **Scale-up stays copper:** the NVLink 6 spine inside the rack is copper. Scale-out runs on Nvidia's own InfiniBand/Ethernet and ConnectX-9. This adds nothing new for optical scale-up timing.

## Mental-model triggers

- `CY-3` ("AI demand is forever" error): steady ~1.5x generational steps plus software uplift on the installed base raise the effective supply of compute per GPU shipped. That is the supply-side half of an overbuild if demand growth slows. Watch for rental-price softness spreading from Hopper and Blackwell spot rates into term contracts.
- `BM-1` (two conditions forecast together): the binding observable for Rubin economics is per-GPU price and power vs the ~1.5x median gain, not the 2x peak. Neither is disclosed.

## Portfolio Impact

- **NVDA (held):** confirms roadmap execution and software-moat breadth. No change to the revenue-quality and governance debate that drives the multiple. Next tests are MLCommons validation of the Endpoints Rubin figures and Rubin pricing disclosures.
- **NBIS / CRWV:** both appear in the partner ecosystem. The read for them is mixed. Software uplift extends GB300 productive life, but a ~1.5x Rubin step adds pressure on Blackwell rental pricing per unit of work.

## Source Excerpts

> "At its debut, the Vera Rubin NVL72 delivered up to twice the performance per GPU of the highly optimized NVIDIA GB300 NVL72 system." (Mondo News, relaying Nvidia)

> "Vera Rubin NVL72 trained the benchmark in 4.14 minutes using 1,024 GPUs across 16 racks. GB300 NVL72 ran the identical 1,024-GPU configuration in 8.03 minutes." (NVIDIA Technical Blog)

> "These are unverified results rather than MLCommons submissions, and we are sharing them because they show how continuous optimizations make NVIDIA infrastructure highly productive, durable, and fungible." (NVIDIA Technical Blog)

> "Vera Rubin's preliminary results are pending MLCommons Association validation and peer review, so results are subject to change." (Mondo News, Endpoints footnote)

Second source (included in source_words): https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-achieves-up-to-2x-blackwell-ultra-performance-in-mlperf-training-v6-1/. Origin of both: Nvidia corporate blog, https://blogs.nvidia.com/blog/mlperf-training-endpoints-vera-rubin/ (16 Nov 2026 US).
