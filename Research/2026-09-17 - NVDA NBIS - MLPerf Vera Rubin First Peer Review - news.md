---
date: 2026-09-17
tags: [research, semiconductors, AI, NVDA, NBIS]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://storagereview.com/news/mlperf-inference-v6-1-5-7x-per-accelerator-gains-a-512-gpu-run-and-vera-rubins-first-peer-reviewed-numbers'
source_type: news
propagated_to: [NVDA, NBIS, CRWV]
---

# MLPerf Inference v6.1 — Vera Rubin First Peer-Reviewed Numbers

## Thesis Delta

Consensus still treats MLPerf rounds as vendor theater and prices Vera Rubin as an unmeasured marketing claim (thesis Summary's "10x lower inference cost vs Blackwell" remains company-framed until third-party tables land) → StorageReview's 16 Sep write-up of MLPerf Inference v6.1 delivers the first peer-reviewed Vera Rubin NVL72 numbers (preview category): NVIDIA cites up to **2.5×** token throughput vs GB300 NVL72 on DeepSeek-R1 and up to **3.7×** on Qwen3-VL, with **Nebius** submitting on VR200 NVL72 — an early fleet-presence signal for [[Theses/NBIS - Nebius Group]]'s Rubin transition, not just another NVIDIA press slide. The same round also shows AMD/Crusoe's 512× MI355X cluster claiming record aggregate tok/s and large software-only gains on identical silicon, so the delta is two-sided: Rubin's first audited gen-on-gen step exists, and competitor scale/software keep aggregate throughput contested even as rack-scale CUDA/NVLink economics remain the vault's non-consensus edge ([[Theses/NVDA - Nvidia]] §Key Non-consensus Insights — Peeled Apple / InferenceX; CUDA systems-velocity moat).

## Summary

MLCommons published MLPerf Inference v6.1 with a participation record — **30** submitting organizations and **486** datacenter and edge results — and added two workloads that matter for how operators actually buy inference: an End-to-End RAG pipeline (multi-model + vector DB) for the datacenter and an Edge Agentic Inference benchmark aimed at coding-assistant trajectories on single-user devices. The headline cadence claims are industry-wide, not NVIDIA-only: the best per-accelerator DeepSeek-R1 server result is **5.7×** better than v5.1 a year earlier, and the best VLM result improved **2.99×** in the six months since v6.0. New silicon debuts in this round include NVIDIA's Vera Rubin NVL72 (preview), AMD's Instinct MI350P, Intel's Arc Pro B70, and AMD's Ryzen AI Max+ 395 on the edge agentic track.

The Vera Rubin appearance is the vault-relevant event. NVIDIA and Nebius both submitted VR NVL72 / VR200 NVL72 preview results. NVIDIA's own gen-on-gen comparisons (against GB300 NVL72) are **up to 2.5×** on DeepSeek-R1 across offline, server, and interactive scenarios using TensorRT-LLM, and **up to 3.7×** on the Qwen3 vision-language model using vLLM with NVIDIA Dynamo. Preview designation means the platform is expected to be commercially available by the next round — so these are audited early numbers, not a final performance ceiling. Secondary coverage (Techtroduce, 17 Sep) adds mechanism detail NVIDIA attributes to the gains: enhanced Tensor Cores / Transformer Engine across prefill and decode, NVFP4 to shrink weights / attention / KV cache, disaggregated serving with large-scale expert parallelism for MoE, and sixth-generation NVLink / NVLink Switch (claimed **10×** higher packet rates and **3×** lower latency vs off-the-shelf Ethernet in the scale-up domain). That same secondary piece also notes GB300 still improving in software (Qwen3-VL up to **1.6×** vs NVIDIA's own v6.0 submission) and a four-rack / **288-GPU** DeepSeek-R1 GB300 run at **99%** offline scaling efficiency — useful context that Blackwell Ultra is not standing still while Rubin preview numbers land.

Competitive and industry structure in the same round keeps the AMD/neocloud narrative alive. Crusoe (first-time submitter) ran what StorageReview calls the largest system in MLPerf Inference history with AMD: **512** Instinct MI355X GPUs across **64** nodes on RoCE Ethernet, with AMD citing **5.75M** tok/s offline and **5.39M** server on gpt-oss-120b, and **2.90M** / **2.41M** on DeepSeek-R1 — framed as highest aggregate token throughput in MLPerf history with near-linear 1→64 node scaling. Software on identical silicon remains a large lever: ROCm v7 on eight-GPU MI355X reportedly lifted GPT-OSS-120B **+28%** offline / **+38%** server and Wan-2.2 SingleStream **+70%** within one MLPerf cycle; a **72-GPU** MI355X cluster in 6.1 beat a prior **94-GPU** 6.0 configuration on aggregate GPT-OSS. Elsewhere, CoreWeave reports **1.16M** tok/s aggregate on GB300 NVL72 with per-GPU offline throughput **+17%** since v6.0; Cisco showed a heterogeneous H200+MI350X pool; MangoBoost/Dell ran a geographically split MI300X (Korea) + MI355X (US) endpoint. Sixteen of thirty submitters used MLPerf's API-centric harness this round, and MLPerf Endpoints is slated to replace Inference as the datacenter benchmark in **2027** with rolling submissions from October 2026 — the measurement surface itself is migrating toward how datacenters actually serve models.

For holdings, the note is primarily an [[Theses/NVDA - Nvidia]] / [[Sectors/Compute & AI Compute Accelerators]] event (first peer-reviewed Rubin rack numbers; software stack named as Dynamo / TRT-LLM / vLLM) with a direct [[Theses/NBIS - Nebius Group]] adjacency (Nebius as VR200 NVL72 submitter) and soft [[Theses/CRWV - CoreWeave]] adjacency (GB300 aggregate print). It does not resolve $/token or Rubin cash-rate questions for neoclouds; it does establish that Rubin is past pure slideware on an MLCommons-audited track and that Nebius is already present on that track.

## Evidence

| Claim | Figure | Tag |
|---|---|---|
| MLPerf Inference v6.1 participation | 30 orgs; 486 datacenter+edge results | [web: storagereview.com] |
| Round published | September 16, 2026 | [web: storagereview.com] |
| DeepSeek-R1 best per-accelerator server vs v5.1 | 5.7× | [web: storagereview.com] |
| Best VLM vs v6.0 (6 months) | 2.99× | [web: storagereview.com] |
| Vera Rubin NVL72 vs GB300 NVL72 — DeepSeek-R1 | up to 2.5× token throughput (offline/server/interactive; TRT-LLM) | [web: storagereview.com] |
| Vera Rubin NVL72 vs GB300 NVL72 — Qwen3-VL | up to 3.7× (vLLM + NVIDIA Dynamo) | [2 sources: storagereview.com, techtroduce.com] |
| Rubin submission status | Preview category; commercial availability expected by next round | [web: storagereview.com] |
| Nebius submission | VR200 NVL72 (with NVIDIA) | [web: storagereview.com] |
| NVLink gen-6 scale-up claims (NVIDIA-framed) | 10× packet rate; 3× lower latency vs commodity Ethernet | [1×: techtroduce.com] |
| GB300 4-rack DeepSeek-R1 scaling | 288 GPUs; 99% offline scaling efficiency | [1×: techtroduce.com] |
| GB300 Qwen3-VL software gain vs NVIDIA v6.0 | up to 1.6× | [1×: techtroduce.com] |
| Crusoe+AMD cluster | 512× MI355X / 64 nodes / RoCE | [web: storagereview.com] |
| AMD aggregate gpt-oss-120b (512-GPU) | 5.75M tok/s offline; 5.39M server | [web: storagereview.com] |
| AMD aggregate DeepSeek-R1 (512-GPU) | 2.90M offline; 2.41M server | [web: storagereview.com] |
| ROCm v7 on identical 8× MI355X — GPT-OSS-120B | +28% offline; +38% server | [web: storagereview.com] |
| ROCm v7 Wan-2.2 SingleStream | +70% | [web: storagereview.com] |
| CoreWeave GB300 NVL72 aggregate | 1.16M tok/s; per-GPU offline +17% since v6.0 | [web: storagereview.com] |
| HPE DeepSeek-R1 per-GPU (2× Compute XD690 / Blackwell Ultra) | 8,500 tok/s per GPU | [web: storagereview.com] |
| gpt-oss-120b submission count | 112 (most of any workload this round) | [web: storagereview.com] |
| E2E RAG reference stack | gpt-oss-120B + gpt-oss-20B + e5-base-v2 + ColBERTv2; 107,484 passages; 824 FRAMES multi-hop tasks; ≤5 retrieval rounds; 97% Llama 3.1-8B judge gate | [web: storagereview.com] |
| Edge Agentic reference | Qwen3.6-27B Q4_K_M GGUF / llama.cpp; 32K context; 20 SWE-bench Verified trajectories / 1,007 turns; BFCL v4 accuracy gate | [web: storagereview.com] |
| Atlas Edge Agentic tok/s | DGX Spark 20.1 tok/s; Strix Halo 19.63 tok/s; full 1,007 turns <64 min on Spark | [web: storagereview.com] |
| MI350P first Closed workloads | leading vs selected RTX PRO 6000 Server / H200 NVL submissions (AMD-framed) | [1×: storagereview.com / AMD] |
| 8× MI350X vs MI355X | ~80% of MI355X benchmark performance; MI355X ~40% higher rated TDP | [web: storagereview.com] |
| Partner MI355X vs AMD reference | 7 partners averaged within 4% of AMD reference | [web: storagereview.com] |
| MangoBoost+Dell split cluster (16× MI300X KR + 16× MI355X US) | 285,454 offline / 253,501 server tok/s on GPT-OSS-120B | [web: storagereview.com] |
| API-centric harness uptake | 16/30 submitters (vs 1 open-division in v6.0) | [web: storagereview.com] |
| MLPerf Endpoints timeline | rolling submissions Oct 2026; replaces Inference for datacenter in 2027 | [web: storagereview.com] |
| First-time submitters named | Atlas Inference, Crusoe, Orrick Industries, ScitiX, VibeHPC, Naeem Khoshnevis (Harvard Kempner) | [web: storagereview.com] |

## Contradiction Check

**Supports** [[Theses/NVDA - Nvidia]] §Summary (Vera Rubin production / inference-cost step) and §Key Non-consensus Insights (Peeled Apple / InferenceX rack economics; CUDA/systems-velocity over day-zero tok/s snapshots): the first MLCommons-audited Rubin NVL72 prints are gen-on-gen **2.5–3.7×** vs GB300 on NVIDIA's own prior platform, with the software stack (TRT-LLM, vLLM, Dynamo, disagg, NVFP4) named as co-equal to silicon — consistent with the vault's "shipped rack config + stack velocity" framing rather than a peeled-accelerator bake-off. Preview status and NVIDIA-chosen baselines mean this does **not** yet prove the thesis Summary's sharper "**10×** lower inference cost vs Blackwell" marketing claim; treat 2.5–3.7× throughput as the peer-reviewed substrate, not a cost-per-token close.

**Partially challenges** a naive reading that AMD has "lost" inference credibility: the 512-GPU Crusoe aggregate records, ROCm v7 software-only lifts on identical MI355X, and MI350P/PCIe form-factor submissions keep AMD visible on gpt-oss and DeepSeek aggregate tok/s. That does not falsify the CUDA decode/prefill / vLLM-backend moat in [[Theses/NVDA - Nvidia]] §Key Non-consensus Insights (AgentX / InferenceXv3), but it keeps the competitive tape from being a one-vendor MLPerf walkover.

**Supports (adjacency, not binary)** [[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights **#6** (Rubin transition is live fleet economics, not a 2027 slide): Nebius submitting VR200 NVL72 in the same preview cohort as NVIDIA is evidence the platform is far enough along for a major customer/neocloud to run audited inference workloads. It does **not** touch Conviction Triggers (active-MW / exit ARR / funding) and does **not** print a Rubin cash $/GPU-hour — so insight #6's rate/ROIC open variables remain open. Soft adjacency to [[Theses/CRWV - CoreWeave]] via the GB300 aggregate +17% software print; no thesis-section falsifier.

**Sector:** [[Sectors/Compute & AI Compute Accelerators]] and [[Sectors/Neoclouds & GPU-as-a-Service]] — measurement is migrating toward RAG/agentic/API-harness workloads (MLPerf Endpoints 2027), which raises the bar on whole-pipeline and multi-rack serving versus single-accelerator leaderboards.

## Source Excerpts

> "NVIDIA's Vera Rubin NVL72 makes its MLPerf debut in the preview category, submitted by NVIDIA and by Nebius on its VR200 NVL72. NVIDIA reports up to 2.5x higher token throughput than the GB300 NVL72 on DeepSeek-R1 across offline, server, and interactive scenarios using TensorRT-LLM, and up to 3.7x on the Qwen3 vision-language model using vLLM with NVIDIA Dynamo." — StorageReview / Harold Fritts, 16 Sep 2026

> "Crusoe, another first-time submitter, ran the largest system in MLPerf Inference history with AMD: 512 Instinct MI355X GPUs across 64 nodes on a standard RoCE Ethernet fabric… AMD reports 5.75 million tokens per second in the offline scenario and 5.39 million in server on gpt-oss-120b from that cluster, and 2.90 million offline and 2.41 million server on DeepSeek-R1." — StorageReview

> "Moving forward, MLPerf Endpoints will replace Inference in our family of benchmarks for the datacenter…" — David Kanter, head of MLPerf, quoted in StorageReview

Also reported by: [Techtroduce — NVIDIA Vera Rubin NVL72 Debuts in MLPerf With 3.7x Gain](https://techtroduce.com/nvidia-vera-rubin-nvl72-mlperf-inference) (mechanism detail: NVFP4, disagg, NVLink gen-6; GB300 99% 4-rack scaling; 1.6× Qwen3-VL software gain).
