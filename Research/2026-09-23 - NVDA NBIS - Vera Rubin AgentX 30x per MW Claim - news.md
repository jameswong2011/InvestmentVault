---
date: 2026-09-23
tags: [research, semiconductors, NVDA, NBIS]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://rcrtech.com/semiconductor-news/nvidia-vera-rubin-30x-ai-efficiency'
source_type: news
propagated_to: [NBIS, NVDA]
---

# Nvidia Vera Rubin AgentX — Vendor 30× Agentic Throughput per MW Claim vs GB300

## Thesis Delta

Consensus still prices Vera Rubin as a FLOPS / rack-spec story and treats SemiAnalysis AgentX as another vendor slide until independent tables land → RCR Wireless News (23 Sep 2026) reports Nvidia claiming Vera Rubin NVL72 delivers **up to 30×** higher agentic-AI throughput per megawatt than GB300 NVL72 on SemiAnalysis' AgentX benchmark at **160 tok/s per user** on DeepSeek V4 Pro, with a companion **up to 45×** lower cost per million tokens (updated from an earlier 35× cite). That is a direct datapoint for [[Theses/NVDA - Nvidia]]'s InferenceX / "useful work per MW" framing — but it is explicitly a **vendor claim on an open framework**, with SemiAnalysis independent confirmation still pending, measured at one high-interactivity operating point on a model SemiAnalysis notes is already superseded by DeepSeek V4.1 Flash. Separately, Nvidia says the platform entered production in **July** and is already being deployed by CoreWeave, Google Cloud, Microsoft Azure, Oracle Cloud Infrastructure, and **Nebius** — a named offtaker signal for [[Theses/NBIS - Nebius Group]]'s Rubin transition, not a cash-rate or active-MW print. Treat 30× as a narrow, power-normalized, stack-dependent claim until replicated; do not conflate it with MLPerf's peer-reviewed ~2.5–3.7× Rubin-vs-GB300 throughput ratios on different workloads.

## Summary

The headline is not a general-purpose performance multiplier. Nvidia ties the 30× to a specific configuration: **160 output tokens per second per user** on DeepSeek V4 Pro (a ~1.6-trillion-parameter mixture-of-experts model) running SemiAnalysis' AgentX agentic-coding workload, with the metric defined as AI-factory throughput per megawatt while holding that responsiveness target. Nvidia frames the result as a point on a performance/interactivity curve — it says Vera Rubin improves the full curve, but the published 30× is the best cited point at the high-interactivity end. SemiAnalysis' own caveat, carried in the RCR write-up, matters for vault use: at time of writing DeepSeek V4 Pro had been replaced in favor of DeepSeek V4.1 Flash, so the ratio rides on a model already being phased out. AgentX itself is a new agentic-coding scenario inside SemiAnalysis' open-source InferenceX suite. Unlike fixed-length inference tests (e.g. 8k-in / 1k-out), it replays real recorded coding-agent traffic turn by turn — the v1.0 corpus includes **393 Claude Code sessions** collected 21 Jun 2026, each selected session has at least 20 requests, and the full variant retains contexts up to **one million tokens**. SemiAnalysis says it spent more than **$3 million** assembling the trace dataset; benchmark code and the trace-replay harness are public. AgentX does **not** score model-output quality — it measures the serving system's ability to deliver tokens under a realistic agent-traffic replay. It runs closed-loop (faster systems progress farther through sampled sessions in the same hour), and "concurrency" means live agent clients, not a fixed HTTP batch; a single agent can fan out into sub-agent requests so in-flight model requests can exceed configured concurrency. Methodological limits are baked in: synthetic payloads preserve lengths and cache-prefix structure but not semantic content; model-specific forced-acceptance settings are used for speculative decoding; hidden provider-side transforms (chat templates, tokenizers, encrypted reasoning, server-side tools, multimodal expansion) are not reproducible.

Why this benchmark exists is the mechanism story relevant to both holdings. Traditional InferenceX fixed-length scenarios are in "maintenance mode" at SemiAnalysis because multi-turn, long-context agent workloads better represent production. In agent sessions, prior conversation and tool outputs become part of the next request, so context windows grow continuously. That shifts the binding constraint from raw GPU FLOPS toward **KV-cache reuse** — stored attention state that lets the system avoid reprocessing the entire history on every turn — plus routing that keeps or retrieves the right cache on the GPU that already holds it. Nvidia cites OpenRouter data (company framing, not an AgentX measured outcome) that an agentic request can consume roughly **15×** the tokens of an ordinary chat interaction. On the Vera Rubin NVL72 rack itself, Nvidia lists **72 Rubin GPUs and 36 Vera CPUs**, sixth-generation NVLink switching, **20.7 TB** of HBM4, up to **1,580 TB/s** GPU memory bandwidth per rack, and **3,600 PFLOPS** sparse NVFP4 inference (theoretical FLOPS are not comparable to AgentX's throughput-per-MW). SemiAnalysis cites roughly **2,300 W** thermal design power per compute tray. Nvidia attributes the claimed efficiency gain to full-rack hardware, networking, and software co-design: **disaggregated prefill and decode** (context processing vs token generation on independently scaled worker pools — prefill compute-heavy, decode memory-bandwidth-sensitive); **KV-aware routing** with less-active cache offload to host memory or storage; MoE expert distribution across the 72-GPU domain over NVLink 6; **NVFP4** quantization and fifth-generation Tensor Cores; and the software stack (MegaMoE CUDA kernels, TensorRT-LLM, SGLang, vLLM, Dynamo). Because AgentX is a systems benchmark, routing/caching/runtime choices can move the result as much as silicon. RCR relays SemiAnalysis' own software-sensitivity data on the GB300 side: the generational gap collapses when GB300 runs SGLang instead of TensorRT-LLM — roughly **62.9×** at matched interactivity in one framing, but only about **5.56×** at 170 tok/s and **2.09×** at 100 tok/s — underscoring that "30×" is not a stable silicon-only delta.

Adjacent claims in the same article should stay labeled separately so they are not blended into the AgentX headline. On the same DeepSeek V4 Pro AgentX workload, Nvidia says GB300 NVL72 itself offers up to **15×** higher throughput per MW than an H200 NVL8 system, and on the larger Kimi K3 (~2.8T params) that lead reaches roughly **80×** — both are GB300-vs-Hopper claims, not Rubin-vs-GB300. MLPerf Inference v6.1 separately reported Vera Rubin NVL72 up to **3.7×** more throughput than GB300 NVL72 on Qwen3-VL in NVIDIA's first preview submission; that is peer-reviewed but measures a different workload and metric, which is why the gap to 30× is large. A combined Vera Rubin + Groq 3 LPX claim of up to **35×** token throughput per MW vs older GB200 NVL72 for 2T+ long-context models is yet another configuration. Separately from AgentX, Nvidia's DSX MaxLPS power-management software (Lambda reported +24% aggregate tok/s / +23% perf-per-watt on Blackwell by packing 19 nodes into a 16-node power budget; Nvidia says up to **40%** more GPU capacity in the same site power for suitable Rubin deployments) is a factory-level provisioning claim, not part of the 30×. Production/deployment naming of CoreWeave, GCP, Azure, OCI, and Nebius is the NBIS-relevant sentence: it supports early fleet presence of Rubin NVL72 at major neoclouds/hyperscalers, without printing Nebius active-MW, $/GPU-hour, or exit ARR. Until SemiAnalysis publishes its own confirmed AgentX tables for Vera Rubin, the vault should carry 30× / 45× $/MTok as Nvidia-asserted, open-harness, single-model, single-operating-point evidence — useful for the MW-constrained AI-factory narrative, not a closed cost-curve proof.

## Evidence

| Claim | Figure | Tag |
|---|---|---|
| Vera Rubin NVL72 vs GB300 NVL72 — AgentX throughput/MW | up to 30× (Nvidia claim) | [web: rcrtech.com] |
| Cost per million tokens vs GB300 (same framing) | up to 45× lower (updated from earlier 35× cite) | [web: rcrtech.com] |
| Operating point for headline 30× | 160 tok/s per user on DeepSeek V4 Pro | [web: rcrtech.com] |
| Model caveat | V4 Pro already phased out vs DeepSeek V4.1 Flash (SemiAnalysis note) | [web: rcrtech.com] |
| Independent SemiAnalysis confirmation of 30× | Pending | [web: rcrtech.com] |
| Production start | July (Nvidia) | [web: rcrtech.com] |
| Named cloud deployers | CoreWeave, GCP, Azure, OCI, Nebius | [web: rcrtech.com] |
| Compute-tray TDP (SemiAnalysis cite) | ~2,300 W per tray | [web: rcrtech.com] |
| Vera Rubin NVL72 rack composition | 72 Rubin GPUs + 36 Vera CPUs; NVLink 6 | [web: rcrtech.com] |
| HBM4 / bandwidth per rack | 20.7 TB HBM4; up to 1,580 TB/s | [web: rcrtech.com] |
| Sparse NVFP4 inference (spec) | 3,600 PFLOPS | [web: rcrtech.com] |
| AgentX corpus v1.0 | 393 Claude Code sessions; ≥20 requests/session; contexts to 1M tokens; collected 21 Jun 2026 | [web: rcrtech.com] |
| AgentX dataset cost (SemiAnalysis) | >$3M | [web: rcrtech.com] |
| Mechanism levers named by Nvidia | Disagg prefill/decode; KV-aware routing + cache offload; MoE expert spread; NVFP4; MegaMoE / TRT-LLM / SGLang / vLLM / Dynamo | [web: rcrtech.com] |
| Software sensitivity (GB300 side, SemiAnalysis-framed) | Gap ~62.9× matched interactivity (SGLang vs TRT-LLM framing) → ~5.56× @170 tok/s → ~2.09× @100 tok/s | [web: rcrtech.com] |
| GB300 NVL72 vs H200 NVL8 on same AgentX (DeepSeek V4 Pro) | up to 15× throughput/MW (Nvidia) | [web: rcrtech.com] |
| GB300 vs H200 NVL8 on Kimi K3 | ~80× throughput/MW (Nvidia) | [web: rcrtech.com] |
| MLPerf Inference v6.1 Rubin vs GB300 (Qwen3-VL) | up to 3.7× throughput (preview; not AgentX) | [web: rcrtech.com] |
| Vera Rubin + Groq 3 LPX vs GB200 NVL72 (long-context 2T+) | up to 35× tok/s per MW (separate config) | [web: rcrtech.com] |
| Nvidia OpenRouter framing (not AgentX result) | Agentic request ~15× tokens vs ordinary chat | [web: rcrtech.com] |
| DSX MaxLPS / Lambda Blackwell anecdote | 19 nodes in 16-node power budget; ~4M→5M tok/s (+24%); +23% perf/W; Nvidia up to +40% GPU capacity same site power on suitable Rubin | [web: rcrtech.com] |
| Prior SemiAnalysis AgentX silicon coverage (Aug launch) | GB300/GB200 NVL72, B300, B200, H200, AMD MI355X; hardware+software configs, not silicon alone | [web: rcrtech.com] |

## Contradiction Check

**Supports** [[Theses/NVDA - Nvidia]] InferenceX / rack-economics non-consensus: the binding constraint Nvidia and SemiAnalysis are both leaning into is **useful agentic work per megawatt** under multi-turn KV-cache pressure, not peak FLOPS. Disaggregated prefill/decode, KV-aware routing, NVFP4, and Dynamo/TRT-LLM/SGLang/vLLM as co-equal to silicon match the vault's "shipped rack config + stack velocity" frame. July production plus named hyperscaler/neocloud deployers (including Nebius) is consistent with Rubin leaving slideware.

**Does not close** the thesis's sharper marketing cost claims. The 30× / 45× figures are Nvidia's, on one model (already superseded), at one interactivity point, with SemiAnalysis confirmation pending. Software-stack choice on the GB300 baseline can shrink the apparent generational gap by an order of magnitude (5.56× / 2.09× at other tok/s points). MLPerf's peer-reviewed **3.7×** (Qwen3-VL) and **~2.5×** class DeepSeek-R1 prints from the 17 Sep vault note remain the audited gen-on-gen substrate; do not overwrite them with 30×.

**Supports (adjacency)** [[Theses/NBIS - Nebius Group]] Rubin-transition narrative: Nebius is named among July production deployers alongside CoreWeave/GCP/Azure/OCI. That is fleet-presence evidence, **not** a Conviction Trigger print (active-MW, exit ARR, funding, or Rubin cash $/GPU-hour remain untouched). Soft adjacency to CoreWeave via the same deployer list; no CRWV thesis falsifier.

**Risk / falsifiers to watch:** (1) SemiAnalysis independent AgentX tables that fail to reproduce anything close to 30× at matched interactivity; (2) ratio collapse when both sides run the same open stack (e.g. SGLang); (3) results on DeepSeek V4.1 Flash or non-MoE / short-context workloads that show the gap is workload-idiosyncratic; (4) buyers whose binding constraint is CapEx, rack space, latency, or model quality rather than site MW — for whom throughput/MW is secondary.

**Sector:** [[Sectors/Compute & AI Compute Accelerators]] and [[Sectors/Neoclouds & GPU-as-a-Service]] — measurement surface continues to migrate from fixed-length InferenceX toward agentic, power-normalized, systems-level benchmarks; that raises the bar on whole-rack serving and cache/routing software versus single-accelerator leaderboards.

## Source Excerpts

> "According to Nvidia, the Vera Rubin NVL72 rack system delivers up to a 30× higher agentic-AI throughput per megawatt than the preceding GB300 NVL72 system in SemiAnalysis' AgentX benchmark. The company also says the comparison corresponds to up to 45× lower cost per million tokens, an updated figure from the 35× it cited in earlier materials." — RCR Wireless News / semiconductor coverage, 23 Sep 2026

> "According to Nvidia, the platform entered production in July and is already being deployed by cloud partners including CoreWeave, Google Cloud, Microsoft Azure, Oracle Cloud Infrastructure, and Nebius… For scale, SemiAnalysis cites a roughly 2,300-watt thermal design power per compute tray in these racks." — RCR Wireless News

> "It was measured at 160 output tokens per second per user on DeepSeek V4 Pro… One caveat: SemiAnalysis notes that at the time of writing, DeepSeek V4 Pro had been replaced in favor of DeepSeek V4.1 Flash, so the 30× rides on a model already being phased out." — RCR Wireless News

> "Disaggregated prefill and decode allow context processing and token generation to be assigned to separate worker pools and scaled independently… KV-aware routing directs requests to GPUs that already hold relevant prior context… On the precision side, NVIDIA says 4-bit floating-point quantization (NVFP4) and the Rubin GPU's fifth-generation Tensor Cores reduce model-memory requirements and raise inference throughput." — RCR Wireless News

> "How much depends on the baseline: SemiAnalysis' own data shows the gap collapses when the GB300 side runs SGLang instead of TensorRT-LLM — roughly 62.9× at matched interactivity, but only about 5.56× at 170 tokens per second and 2.09× at 100… That's where independent confirmation from SemiAnalysis will matter most — and until it arrives, the 30× remains a vendor claim, albeit one built on an open and reproducible benchmark framework." — RCR Wireless News

Also reported context (same article, separate from AgentX 30×): MLPerf Inference v6.1 Vera Rubin NVL72 up to 3.7× vs GB300 on Qwen3-VL (preview); GB300 up to 15× vs H200 NVL8 on same AgentX DeepSeek V4 Pro workload; Vera Rubin + Groq 3 LPX up to 35× vs GB200 for large long-context models; DSX MaxLPS / Lambda Blackwell power-packing anecdote.
