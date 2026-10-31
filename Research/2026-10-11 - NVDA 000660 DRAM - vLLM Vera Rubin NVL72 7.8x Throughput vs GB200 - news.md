---
date: 2026-10-11
tags: [research, semiconductors, NVDA, 000660, DRAM, HBM4, Vera Rubin, vLLM]
sector: semiconductors
ticker: NVDA
source: 'https://vllm.ai/blog/2026-10-09-vera-rubin-preview'
source_type: news
propagated_to: [NVDA, 000660]
---

<!-- vault_filename: 2026-10-11 - NVDA 000660 DRAM - vLLM Vera Rubin NVL72 7.8x Throughput vs GB200 - news.md -->

## Thesis Delta

Consensus will file this as another Rubin hardware-spec post and an open-source serving win. The non-consensus read for the live book is software-stack timing, not silicon BOM: day-0 vLLM on Vera Rubin NVL72 (daily CUDA 13.4 containers; DeepSeek / Kimi / GLM / MiniMax already serving) compresses the “weeks of stack improvement” lag that [[Theses/NVDA - Nvidia]]’s AgentX / InferenceXv3 CUDA-moat insight treats as the customer-relevant ranking variable — not a day-zero tok/s snapshot alone. Separately, the published hardware deltas (≈2.4× HBM bandwidth via HBM3e→HBM4, 5× NVFP4 FLOPS, 1.7× NVLink) raise per-GPU memory-bandwidth intensity versus GB200, which supports [[Theses/000660 - SK Hynix]]’s HBM4 attach / bandwidth thesis without changing the 12-Hi vs 8-Hi stack-height debate already covered in [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]. This is early collaborative software result (Inferact / NVIDIA / Red Hat / vLLM), not a shipment, ASP, or allocation print.

## Summary

The vLLM project blog (9 Oct 2026) reports that vLLM now runs on NVIDIA Vera Rubin NVL72 with day-0 enablement: Rubin sits in the Blackwell architecture family so existing Blackwell kernels (sm100f) run on the new sm107 compile target; daily Docker builds (`vllm/vllm-openai:cu134-nightly`, CUDA 13.4 / PyTorch 2.15) are already published; and models from DeepSeek, Moonshot AI (Kimi), Z.ai (GLM), and MiniMax are supported. Hardware framing versus GB200 NVL72 cites 5× NVFP4 inference FLOPS, about 2.4× HBM bandwidth (HBM upgraded from HBM3e to HBM4), and 1.7× bidirectional NVLink bandwidth, plus 2× FP32 / 4× BF16/FP16 exponential throughput that helps softmax keep pace with faster matrix ops. Rubin-tuned kernels arrive via FlashInfer 0.7.0 (attention, GEMM, MoE) and a MiniMax Sparse Attention (MSA) prefill kernel retuned for Rubin. A new CUDA 13.4 locality-domain path shards MoE weights so SMs read nearest HBM — early MiniMax M3 MoE FC1+FC2 numbers show ~1.2× average speedups in small-token decode even when default mode uses only 200 of 212 SMs.

On performance, the post’s AgentX result is the headline for inference economics: vLLM serving MiniMax M3 on Vera Rubin NVL72 delivers up to 7.84× throughput per GPU versus GB200 at matched interactivity (also stated as 7.8× in the highlights), and 5.18× higher throughput under a 150 TPS constraint. Separately, MLPerf Inference v6.1 — framed as the first peer-reviewed bring-up of vLLM on Rubin — shows up to 3.7× higher VLM throughput than GB300 NVL72 on Qwen3-VL-235B-A22B (vLLM backend, Dynamo frontend) across offline, server, and interactive scenarios. The authors repeatedly label these as early results with more gains expected as locality domains, FlashInfer MegaMoE, MSA decode, and DeepSeek/Kimi-specific kernels land. Collaboration credit goes to Inferact, NVIDIA (early NVL72 access), and Red Hat (daily Docker path) plus the broader vLLM community — useful context that this is ecosystem enablement, not a standalone Nvidia product launch or revenue disclosure.

## Evidence

### Hardware deltas (Vera Rubin NVL72 vs GB200 NVL72)

| Metric | Claimed delta | Notes | Provenance |
|--------|---------------|-------|------------|
| NVFP4 inference FLOPS | 5× | Per-GPU / rack framing vs GB200 NVL72 | [web: vllm.ai] |
| HBM bandwidth | ≈2.4× | HBM3e → HBM4 upgrade | [web: vllm.ai] |
| Bidirectional NVLink BW | 1.7× | 6th-gen NVLink vs Blackwell | [web: vllm.ai] |
| Softmax exponentials | 2× FP32; 4× BF16/FP16 | Helps softmax keep pace with GEMM | [web: vllm.ai] |
| Platform co-design | Five rack-scale systems named | Vera Rubin NVL72, Vera CPU rack, Groq 3 LPX, Spectrum-6 SPX, BlueField-4 STX Storage | [web: vllm.ai] |

### Day-0 software / usability

| Item | Detail | Provenance |
|------|--------|------------|
| Architecture family | Rubin builds on Blackwell; sm107 target; sm100f Blackwell kernels run unmodified | [web: vllm.ai] |
| Nightly image | `vllm/vllm-openai:cu134-nightly` (CUDA 13.4, PyTorch 2.15) | [web: vllm.ai] |
| Daily builds | Enabled via PR path #55953 / #53443 / #54640 / #56545 / #59288 | [web: vllm.ai] |
| Models named | DeepSeek, Kimi (Moonshot AI), GLM (Z.ai), MiniMax | [web: vllm.ai] |
| Kernel stack | FlashInfer 0.7.0 Rubin-tuned attention / GEMM / MoE; MSA prefill retuned | [web: vllm.ai] |
| Collaborators | Inferact, NVIDIA, Red Hat, vLLM community | [web: vllm.ai] |

### Locality-aware MoE (CUDA 13.4)

| Item | Detail | Provenance |
|------|--------|------------|
| Mechanism | Split-N weight sharding into locality domains; SMs read local HBM shard | [web: vllm.ai] |
| Workload | MoE decode weight-load bound; MiniMax M3 MoE shapes | [web: vllm.ai] |
| Speedup | ≈1.2× average FC1+FC2 latency reduction in small-token forward (localized vs not) | [web: vllm.ai] |
| SM modes | Default: 200/212 SMs; backfill: all 212 SMs — similar gain either way | [web: vllm.ai] |
| Status | “Active design and development”; early results, further tuning expected | [web: vllm.ai] |

### Benchmark results (early)

| Bench | Config | Result vs prior gen | Provenance |
|-------|--------|---------------------|------------|
| SemiAnalysis AgentX | MiniMax M3 on Vera Rubin NVL72 via vLLM | Up to **7.84×** throughput/GPU vs GB200 at matched interactivity (highlights also say **7.8×**); **5.18×** under 150 TPS constraint | [web: vllm.ai] |
| MLPerf Inference v6.1 VLM | Qwen3-VL-235B-A22B; vLLM backend + Dynamo frontend | Up to **3.7×** higher throughput vs GB300 NVL72 (offline / server / interactive) | [web: vllm.ai] |
| Framing | First MLPerf bring-up of vLLM on Rubin; “just the beginning” | Optimization roadmap listed (MegaMoE, full locality MoE, MSA decode, Kimi K3 / DeepSeek-V4.1 kernels, etc.) | [web: vllm.ai] |

### Live-book transmission

| Holding / sleeve | Mechanism | Read (no conviction change) |
|------------------|-----------|------------------------------|
| [[Theses/NVDA - Nvidia]] | Day-0 open serving stack + AgentX / MLPerf deltas show Rubin inference software arriving with hardware, not months later | Supports software/systems-velocity half of CUDA / AgentX moat; does **not** prove ASP, shipment mix, or China DC recovery |
| [[Theses/000660 - SK Hynix]] | Rubin HBM4 bandwidth intensity (≈2.4× vs GB200) raises per-GPU HBM value-of-bandwidth; MoE locality work explicitly motivated by higher HBM BW | Supports HBM4 attach / bandwidth demand; orthogonal to 12-Hi vs 8-Hi Counterpoint note |
| DRAM | Higher HBM BW / FLOPS intensity keeps AI memory content elevated vs commodity divert narratives | Soft support for continued HBM wafer pull; no bit-price or contract print here |
| [[Theses/6857 - Advantest]] (soft) | No stack-height, tester, or hybrid-bond claim | No direct 6857 catalyst; do not map AgentX throughput to test-equipment orders |

### What this is not

- Not a Nvidia earnings, guide, or ASP disclosure.
- Not a confirmed HBM supplier allocation or 12-Hi / 8-Hi / 16-Hi BOM change (see Counterpoint 10-10 note for that axis).
- Not a finished locality-domain / MegaMoE product claim — authors flag early results and a long next-steps list.
- Not independent third-party AgentX replication outside the vLLM / NVIDIA collaboration framing.

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] — Key Non-consensus Insight on AgentX / InferenceXv3 (systems velocity vs day-zero tok/s):** Source **supports** the half that says customer ranking is upstream engine readiness + continuous stack improvement. Day-0 vLLM + daily containers + AgentX 7.8× / 7.84× and MLPerf 3.7× are exactly the “stack ships with silicon” pattern. It does **not** falsify ASIC economics on stable short-context decode, and it does **not** prove a permanent tok/s lead on every model (the thesis already notes ATOM/MI355X win identifiable bands). Treat as supporting evidence for Rubin inference software readiness, not as a conviction-trigger fire.
- **[[Theses/NVDA - Nvidia]] — Outstanding Q on algorithmic efficiency / Jevons:** Higher per-GPU throughput can cut GPUs-per-job *or* expand jobs-per-watt. This post does not resolve which dominates; it only shows Rubin+vLLM delivering more tokens per GPU under AgentX / VLM benches. Do not read 7.8× as automatic fleet-size demand destruction without workload and interactivity context.
- **[[Theses/000660 - SK Hynix]] — HBM4 Rubin intensity / share thesis:** ≈2.4× HBM BW and MoE locality work that exists *because* HBM BW rose **support** the bandwidth-intensity / attach narrative. They do **not** speak to Samsung vs SK Hynix Rubin allocation %, MR-MUF vs TC-NCF process, or 12-Hi vs 8-Hi — those remain on the Counterpoint 10-10 and prior Samsung-qual notes. Do not double-count this as a stack-height confirmation.
- **Distinct from [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]:** That note adjudicates layer count and DRAM wafer divert. This note adjudicates **serving-stack day-0** and published **throughput / BW / FLOPS** deltas. Same platform (Rubin), different investment variable.
- **Honest limits:** Early software collaboration results; NVIDIA early-access hardware; Inferact/Red Hat co-authors. No shipment volumes, no HBM ASP, no live-book conviction or status change implied.

## Source Excerpts

> "vLLM now supports Vera Rubin NVL72! … Inferact, NVIDIA, Red Hat, and the vLLM community have been bringing vLLM up on Vera Rubin NVL72 since it was announced, and vLLM runs on Vera Rubin NVL72 today with daily container builds and support for models from DeepSeek, Moonshot AI, Z.ai, and MiniMax." — vLLM blog, 9 Oct 2026 [web: vllm.ai]

> "Vera Rubin NVL72 hardware: 5x the NVFP4 FLOPS, about 2.4x the HBM bandwidth and 1.7x the bidirectional NVLink bandwidth of GB200 NVL72, with 2-4x faster exponentials for softmax." — vLLM blog [web: vllm.ai]

> "Early results already show impressive gains with vLLM: 7.8x the throughput per GPU versus GB200 NVL72 on AgentX at matched interactivity and up to 3.7x higher VLM throughput versus GB300 NVL72 in MLPerf. This is just the beginning; we expect to see more performance as optimizations continue." — vLLM blog [web: vllm.ai]

> "On AgentX, vLLM running MiniMax M3 on Vera Rubin NVL72 delivers up to 7.84x the throughput per NVIDIA GB200 at matched interactivity, and 5.18x higher throughput under a 150 TPS constraint." — vLLM blog [web: vllm.ai]

> "The HBM in Rubin has been upgraded from HBM3e to HBM4, delivering up to 2.4x higher bandwidth compared to GB200 NVL72." — vLLM blog [web: vllm.ai]

> "With locality domain enabled, we can consistently get on average 1.2x speedups in small token forward settings." — vLLM blog (MiniMax M3 MoE FC1+FC2) [web: vllm.ai]

> "On the Vision Language Model (VLM) benchmark, deploying the Qwen3-VL-235B-A22B model via vLLM as the backend inference engine and Dynamo as the frontend router, Vera Rubin NVL72 delivers up to 3.7x higher throughput than GB300 NVL72 across offline, server and interactive scenarios." — vLLM blog [web: vllm.ai]

> "Rubin builds on Blackwell’s architecture family… kernels built for the Blackwell family target (sm100f) can also run on it… Daily container builds for Rubin are already available… users can pull … vllm/vllm-openai:cu134-nightly" — vLLM blog [web: vllm.ai]
