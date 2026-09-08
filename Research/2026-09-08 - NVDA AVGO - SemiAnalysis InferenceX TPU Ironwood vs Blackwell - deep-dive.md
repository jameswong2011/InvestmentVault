---
date: 2026-09-08
tags: [research, Custom Silicon, NVDA, AVGO]
sector: Custom Silicon
ticker: NVDA
source: 'https://newsletter.semianalysis.com/p/tpu-inferencex-full-steam'
propagated_to: [NVDA, AVGO]
source_type: deep-dive
---

# 2026-09-08 - NVDA AVGO - SemiAnalysis InferenceX TPU Ironwood vs Blackwell

## Thesis Delta

**Consensus:** NVIDIA's CUDA + vLLM/SGLang day-0 ecosystem, plus Blackwell/Blackwell Ultra (B200/B300) and GB200/GB300 NVL72 disaggregated serving, remains the only production-grade path for open-weight inference at scale. Custom silicon (Google TPU, Broadcom-partnered ASICs) is framed as captive to hyperscaler internal workloads or as a training-side Anthropic/Google story that does not yet threaten CUDA's inference moat on economics that external buyers can actually buy. AVGO custom-silicon upside is treated as incremental networking/ASIC attach, not as a credible third-party inference stack that shifts spend away from NVDA GPUs.

**Source (non-consensus):** SemiAnalysis's first third-party InferenceX Official Preview print on TPUv7 Ironwood shows Ironwood delivering **up to ~50% better performance per dollar** versus B200/B300 in apples-to-apples FP8 aggregated serving on Qwen3.5-397B, with Anthropic already committed to **>1M TPUs** (~400k+ purchased + ~600k+ GCP rental). The decisive delta is software externalization: native **TorchTPU** (PyTorch-first, private beta → mid-October open source) is replacing the fragile TorchAX/JAX translation path, with Inferact/RadixArk/Red Hat pushing first-class vLLM and SGLang backends. That is a direct attack on the "CUDA is the only usable open stack" consensus. For [[Theses/NVDA - CUDA Inference Moat]], the note compresses the software-gap argument and elevates TCO/$token as the battleground; for [[Theses/AVGO - Custom Silicon / Networking]], Google's TPU sell-through and Broadcom's role in custom silicon / networking attach become a co-traveler to TPU externalization rather than a pure NVDA-only story. The non-consensus claim is not "TPU wins raw FLOPs" — SemiAnalysis explicitly says TPU often loses raw throughput — but that **perf/$ and system co-design** already beat Blackwell on much of the Pareto for external buyers, and the remaining gaps (disagg, MTP, AgentX, FP4 on v8i) are roadmap items measured in months, not years.

## Summary

SemiAnalysis (Alec Ibarra, Cam Quilici, Bryan Shan et al., 7 Sep 2026) publishes the first third-party InferenceX preview of Google TPUv7 Ironwood versus NVIDIA Blackwell (B200) and Blackwell Ultra (B300), using Qwen3.5-397B FP8 as the bring-up model on the new native TorchTPU vLLM path. Headline: Ironwood delivers up to ~50% better performance per dollar in aggregated FP8 single-token serving versus B200/B300, with cost/token advantages that widen further under Google's internal TCO ($1.03/chip-hour). At 100 tok/s/user interactivity, modeled external TCO puts Ironwood at ~$0.181 per million total tokens versus $0.222 (B200) and $0.276 (B300) — ~19% and ~34% cheaper at matched per-user speed. At 20 tok/s/user, Ironwood even leads raw throughput (~9,364 tok/s/chip vs ~8,903/8,925) and posts +50.4% / +96.0% tokens per dollar versus B200/B300. End-to-end latency Pareto at 20s median response still favors TPU on $/MTok (~$0.098 vs $0.106 / $0.132). Caveats are explicit: B200 still wins a slice of the curve (~30s median); NVIDIA keeps the lead when FP4 quality is accepted (Ironwood has no native FP4); and GB300 NVL72 *disaggregated* serving beats TPUv7 *aggregated* by ~30% perf/$ in the mid-latency band — an "apples-to-bananas" comparison SemiAnalysis expects to close once external TPU disagg lands.

The software story is the real strategic payload. Google is abandoning TorchAX (PyTorch→JAX translation) for TorchTPU: native `device="tpu"` via PrivateUse1, eager + `torch.compile` → StableHLO/XLA, reusable Pallas kernels, and first-class collaboration with Inferact, RadixArk, and Red Hat on vLLM/SGLang. TorchTPU remains private beta with open-source targeted around the mid-October PyTorch Conference; day-0 model coverage is still NVIDIA-centric today, with AMD "passable," but SemiAnalysis expects TPUs to join that list once TorchTPU stabilizes. Bring-up sequencing starts with Qwen3.5-397B, then Kimi K3, GLM5.3, Gemma4, and AgentX multi-turn workloads. Anthropic remains the demand anchor (>1M TPU commitment; SA expects Anthropic TPU use to surpass DeepMind's by 2029). Hardware co-design sections (Ironwood dual-die, 256×256 MXU, SparseCore collectives, 3D ICI torus to 9,216-chip superpods, TPUv8i Boardfly + native FP4) explain *why* perf/$ can persist even when raw chip throughput does not lead — and why shape-sensitive models (head dim 64/192) remain expensive to bring up on TPU relative to GPU.

For the Live Portfolio, this is a **CUDA-moat stress print** on NVDA and a **custom-silicon path validation** for AVGO-linked Google/ASIC narratives: the first independent InferenceX numbers make "external TPU is real and cheap" falsifiable rather than narrative. It does **not** say NVDA loses share tomorrow — disagg, speculative decoding (MTP), KV offload, and AgentX are still incomplete on the external stack, and FP4/Rubin competitiveness is deferred to TPUv8i Boardfly. It does say the consensus "CUDA software moat permanently prices TPU out of third-party inference" is now under measurable pressure on the metric buyers care about: tokens per dollar.

## Evidence

### Headline InferenceX prints (Ironwood vs B200/B300, FP8 agg, Qwen3.5-397B)

| Metric | Ironwood (TPUv7) | B200 | B300 | Delta vs B200 / B300 | Provenance |
|---|---|---|---|---|---|
| Perf/$ headline (agg FP8, STP) | — | — | — | **Up to ~50% better** than B200/B300 | [web: semianalysis.com] |
| Cost @ 100 tok/s/user ($/MTok) | **$0.181** | $0.222 | $0.276 | −19% / −34% | [web: semianalysis.com] |
| Throughput @ 20 tok/s/user (tok/s/chip) | **9,364** | 8,903 | 8,925 | +~5% raw | [web: semianalysis.com] |
| Tokens/$ @ 20 tok/s/user | — | — | — | **+50.4% / +96.0%** | [web: semianalysis.com] |
| Internal TCO tokens/$ @ conc. 256 ($1.03/chip-hr) | — | — | — | **+76.7% / +130.2%** | [web: semianalysis.com] |
| Mean TTFT @ conc. 256 | 5.41s | 3.75s | 2.40s | Latency trade-off | [web: semianalysis.com] |
| $/MTok @ 20s median e2e | **$0.098** | $0.106 | $0.132 | −8% / −25% | [web: semianalysis.com] |
| GB300 NVL72 disagg vs TPUv7 agg (mid e2e) | agg | — | disagg | GB300 **~+30% perf/$** in mid band | [web: semianalysis.com] |

Notes on protocol: apples-to-apples uses aggregated serving, FP8, single-token prediction, primarily 8k1k bring-up; external TPU TCO vs hyperscaler-lab B200/B300 TCO; SemiAnalysis TCO/BoM model supplies hourly cost assumptions. Raw-performance curve mostly still favors NVIDIA; the economic inversion comes from lower TPU hourly cost. B200 can still win a portion of the Pareto (~30s median response). FP4 on NVIDIA (with quality loss vs FP8) still beats Ironwood because TPUv7 lacks native FP4; SA expects TPUv8i Boardfly to be competitive with Rubin NVL72 once FP4 is native. [web: semianalysis.com]

### Demand / volume anchors

| Item | Figure | Provenance |
|---|---|---|
| Anthropic TPU commitment | **>1M TPUs** (~400k+ direct purchase + ~600k+ GCP rental); training-primary, also inference | [web: semianalysis.com] |
| Anthropic vs DeepMind TPU use | Anthropic expected to surpass DeepMind by **2029** | [web: semianalysis.com] |
| Ironwood commercial posture | First TPU gen sold outright *and* rented for *others'* inference workloads | [web: semianalysis.com] |
| TorchTPU open source | Private beta as of early Sep 2026; **~mid-October** (PyTorch Conference) | [web: semianalysis.com] |
| Next models after Qwen3.5-397B | Kimi K3, GLM5.3, Gemma4; AgentX multi-turn later | [web: semianalysis.com] |

### Software stack: TorchAX → TorchTPU (CUDA-moat attack surface)

1. **Stage 1 — PyTorch/XLA:** lazy graph collection; awkward fit to vLLM worker model. [web: semianalysis.com]
2. **Stage 2 — tpu-inference / TorchAX:** JAX-native kernels when available; else TorchAX translates ATen ops via `__torch_dispatch__` into JAX; functionalization of KV cache for `jax.jit`; bypasses `torch.compile`. Translation friction is the failure mode SemiAnalysis and Google are exiting. [web: semianalysis.com]
3. **Stage 3 — TorchTPU (incoming default):** PrivateUse1 native `torch.Tensor` on `device="tpu"`; eager or `torch.compile` → TorchDynamo/AOTAutograd FX → StableHLO → XLA (explicitly *not* Inductor/Triton); Pallas/JAX custom kernels retained; DDP/FSDP2/DTensor/MPMD/SPMD documented. Goal: reuse upstream vLLM/SGLang model code, schedulers, continuous batching, and APIs instead of rebuilding across a PyTorch↔JAX boundary. [web: semianalysis.com]
4. **Ecosystem:** Inferact (vLLM), RadixArk (SGLang / SGL-torchtpu), Red Hat collaborating with Google TPU team; SGLang-JAX remains the current public SGLang path. SemiAnalysis will move InferenceX/AgentX TPU benches from fork → public repo once open-sourced. [web: semianalysis.com]

### Kernel / serving optimizations that produced the preview numbers

These are the engineering content behind the "full steam" claim — transferable Pallas work into TorchTPU, measured mostly on Qwen3.5-397B / DeepSeek-V3 microbenches:

| Area | Mechanism | Reported gain | Provenance |
|---|---|---|---|
| DP attention / DEP8 | DP8 attention + EP8 experts; fix KV replication when TP > KV heads | Enables high-concurrency MoE mapping | [web: semianalysis.com] |
| Comm fusion | Merge expert-ID + routing-weight all-gather | ~80 µs/layer; ~4.64 ms/fwd on DS-V3 (58 layers) | [web: semianalysis.com] |
| SparseCore ReduceScatter | Offload + die-to-die combine + double-buffer | +4.1–14.2% 8k1k (conc 64–512); +26.1% 1k8k @512 | [web: semianalysis.com] |
| SparseCore thresholding | Keep small AR/AG on TensorCore when VMEM-fit | +2.7% / +5.7% 8k1k @64/128 | [web: semianalysis.com] |
| GroupedGEMM v2 + SparseCore rearrange | Triple-buffer weights; SC gather / TC matmul | +12% 8k1k vs prior SC kernels | [web: semianalysis.com] |
| Top-k gather on SparseCore | Overlap TC/SC | TC overhead 29→14 µs; op 146→137 µs (DS-V3, b2k, EP16) | [web: semianalysis.com] |
| Small-batch MoE permute | One-hot matmul path | +7.3% / +5.1% 8k1k @64/128 | [web: semianalysis.com] |
| Packed sort key | Simpler XLA sort; enables FP8 all-gather | Sort 106.6→21.7 µs; +0.6–8.5% 8k1k | [web: semianalysis.com] |
| GDN algebra overlap | MXU Sq ∥ VPU state update | +2.79% / +4.48% 8k1k @64/512 | [web: semianalysis.com] |
| GDN async DMA double-buffer | Scratch reuse after VMEM regression | +11.3% 8k1k @512 | [web: semianalysis.com] |
| GDN v3 fused Conv1D+GDN | Kernel-only | 1.41× decode / 1.60× prefill / 2.14× mixed | [web: semianalysis.com] |
| Compact recurrent state | ~1 slot/request | Reclaims ~76 GiB HBM; +71% attn block pool; +18% 1k8k @64 | [web: semianalysis.com] |
| BF16 recurrent state | FP32 arith in VMEM | +15% 1k8k @512 | [web: semianalysis.com] |
| Page size / KV layout | 256-tok pages; head-count-aware reshape | +7% / +4.1% relevant 8k1k/1k8k points | [web: semianalysis.com] |
| Low-concurrency buckets | Metadata by active reqs; pad→expert0 | e.g. GDN sched 283→97 µs; +13–23% at conc 4 | [web: semianalysis.com] |
| Sequence-on-lane KV | Fix FP8 packing waste | KV pages 5,141→10,283; +16.5% thruput / −95% med TTFT @128 | [web: semianalysis.com] |
| RPA v3 split fetch/compute | Prefetch depth | Decode 64.9k→96.3k tok/s (**+49%**) on Qwen3-0.6B | [web: semianalysis.com] |
| Hybrid prefix caching | Separate GDN checkpoint vs live state | Required for agentic/multi-turn reuse | [web: semianalysis.com] |

### System co-design (why perf/$ is structural, not a kernel fluke)

- **Ironwood chip:** Breaks MegaCore (v4/v5p fused dual-core) → two independent dies per chip (2 TensorCores + 4 SparseCores gen-3), high-BW die-to-die; ~6× Trillium HBM; **first TPU with native FP8**. [web: semianalysis.com]
- **MXU:** 256×256 systolic (from 128×128 through v5) → 65,536 MACs/cycle (4× prior). Shape tax is severe: head dim 128 → ≤50% MXU util on attention matmuls; head dim 64 → ≤25%; DeepSeek MLA 192 is awkward. GPUs forgive these shapes; TPUs do not — bring-up cost correlates with tile fit, not model popularity. [web: semianalysis.com]
- **ICI 3D torus:** 4×4×4 = 64-chip cube/rack; twisted-torus wraparound; OCS stitch to **9,216-chip** Ironwood superpod (**42.5 FP8 EFLOPS**). NVLink-class BW across pod enables wide TP/EP/FSDP without pipeline stages that pre-NVL72 GPU clusters required. SA claims upcoming CollectiveX data show TPU torus often *lower latency than single-hop NVSwitch* for small EP messages despite more hops. [web: semianalysis.com]
- **TPUv8i Boardfly:** First train/infer split (8t torus vs 8i Boardfly high-radix). Diameter cut >50% (~16→~7 hops at ~1k–1.1k chip scale); **19.2 Tb/s** ICI (2×); **384 MB** on-chip SRAM (3×) sized for reasoning/agentic KV on-die; **native FP4**. Networking attachment capex per chip changes with Boardfly. Software still gates the hardware headroom. [web: semianalysis.com]

### Roadmap items SemiAnalysis flags as still unfinished (external stack)

- Speculative decoding / MTP (decode is bandwidth-bound; MTP amortizes weight reads — lossless). [web: semianalysis.com]
- Prefill–decode disaggregation externalization (Google has run PD disagg internally for Gemini for years; external work only ~months old): llm-d TPU support, open-source **TPU-Sync** (ex TPU-raiden) zero-copy KV transfer via PJRTBuffer; SA believes optimized disagg makes TPUv7 competitive with / better than GB200/300 on perf/$. [web: semianalysis.com]
- KV-cache DRAM offload + Mooncake Store / P2P pooling / NVMe pool (agentic multi-turn hit rates). [web: semianalysis.com]
- AgentX TPU benches (customer demand already); FP4-vs-FP4 deferred to v8i. [web: semianalysis.com]

### Holdings mapping

| Holding | How this note bites | Directional pressure |
|---|---|---|
| **NVDA** | First independent InferenceX print shows Ironwood beating B200/B300 on $/token across much of the agg FP8 Pareto; TorchTPU + vLLM/SGLang day-0 trajectory attacks CUDA software exclusivity; Anthropic >1M TPU is volume that is *not* Hopper/Blackwell. Counter: NVL72 disagg still wins mid-band vs TPU agg; FP4/quality path still NVIDIA's; Rubin vs Boardfly not yet printed. | Softens "CUDA moat is absolute" consensus; reinforces need for Triggers around external TPU adoption / InferenceX follow-ups / disagg parity rather than raw GPU shipments alone. |
| **AVGO** | Custom silicon / Google TPU ecosystem externalization raises the option value of non-NVIDIA accelerator + networking attach; Boardfly topology and OCS/pod networking are adjacent to Broadcom's custom silicon & networking franchise even when the die is Google's. Not a direct AVGO revenue print in this article — a path/optionality print. | Supports monitoring thesis that custom-silicon inference externalization is accelerating; watch Google TPU sell-through and networking attach, not only ASIC design wins. |

## Contradiction Check

1. **Raw throughput ≠ economic win.** Across most of the raw-performance curve, TPU does *not* outperform NVIDIA; the headline is TCO-adjusted tokens/$. Anyone quoting "TPU is faster" without the $/token frame is misreading the piece. [web: semianalysis.com]
2. **Disagg gap is real today.** GB300 NVL72 disagg holds ~30% perf/$ advantage vs TPUv7 *aggregated* in the mid e2e-latency band. SemiAnalysis's "gap closes in months" is a forecast, not a measured result; the follow-up disagg-vs-disagg article is promised, not delivered. Until then, production NVIDIA NVL72 disagg remains the stronger *like-for-like* serving topology print. [web: semianalysis.com]
3. **FP4 / quality asymmetry.** NVIDIA can run FP4 (with quality loss vs FP8) and still lead on that axis; Ironwood has no native FP4. Fair FP8-vs-FP8 favors TPU on $/token; marketing that ignores precision/quality is incomplete. TPUv8i is the claimed fix vs Rubin NVL72 — unproven here. [web: semianalysis.com]
4. **Latency at high concurrency.** At concurrency 256, TPU mean TTFT (5.41s) is worse than B200 (3.75s) and B300 (2.40s). High tokens/$ at extreme concurrency is not free latency. Interactive products may still prefer NVIDIA on TTFT even when $/MTok favors TPU. [web: semianalysis.com]
5. **Shape tax / model coverage.** TPU MXU geometry punishes head dims 64/192; bring-up cost is uneven. Day-0 vLLM/SGLang coverage remains NVIDIA-first. TorchTPU open source is still ahead (mid-October target). "Full steam" is directionally strong but not equivalent to CUDA parity across the open-model zoo. [web: semianalysis.com]
6. **B200 still wins a slice.** Around ~30s median response, B200 can still be cheaper on the apples-to-apples curve. The Pareto is not uniformly TPU-dominated. [web: semianalysis.com]
7. **Anthropic volume ≠ broad third-party adoption.** >1M TPU is enormous but concentrated; InferenceX preview is one model (Qwen3.5-397B) on a private-beta stack. Extrapolating to general CUDA displacement requires more models, AgentX prints, and disagg parity. [web: semianalysis.com]
8. **AVGO linkage is indirect.** This article does not size Broadcom revenue from TPU externalization; treating it as an AVGO earnings catalyst without a separate attach model would overreach. Use it as thesis-path evidence, not as a print. [web: semianalysis.com]

## Framework

**Perf/$ over peak FLOPs; software externalization as the CUDA-moat falsifier.** Google's decade of internal TPU success was never the open question — *transferability* was. InferenceX is the first independent transferability print: same open-weight model, familiar serving engines (vLLM path), third-party bench, published $/token Pareto. The framework for portfolio work is: (a) track InferenceX/AgentX follow-ups (disagg, MTP, multi-model, FP4/v8i) as scheduled falsifiers for [[Theses/NVDA - CUDA Inference Moat]]; (b) treat TorchTPU open-source and day-0 vLLM/SGLang listing as binary software milestones; (c) keep Anthropic TPU shipment tracking in the Accelerator Model as the demand pulse; (d) map AVGO as co-traveler to custom-silicon networking/attach, not as the Ironwood die vendor. Co-design (MXU + SparseCore + ICI torus/Boardfly + compiler) is why Google can lose raw chip races and still win buyer economics — that is the mental model to carry into Blackwell Ultra / Rubin comparisons.

## Source Excerpts

> "Today, we are publishing the first third-party inference results for TPUv7 Ironwood on InferenceX Official Preview. In our apples-to-apples comparisons against B200/B300, Ironwood delivers up to 50% better performance per dollar." [web: semianalysis.com]

> "At an interactivity of 100 tokens/s/user, Ironwood costs approximately $0.181 per million total tokens, compared with $0.222 for B200 and $0.276 for B300." [web: semianalysis.com]

> "Combined with the lower modeled hourly cost, Ironwood delivers 50.4% more tokens per dollar than B200 and 96.0% more than B300." [web: semianalysis.com]

> "Anthropic loves TPUs and committed to over one million of them (around 400k+ in direct purchases and 600k+ rented through GCP)." [web: semianalysis.com]

> "When looking at it GB300 NVL72 disagg versus TPUv7 agg … in the middle, there is about an 30% perf per dollar advantage of GB300 against TPUv7 agg. We strongly believe once disaggregated serving on TPUv7 is optimized, it would be competitive across the full pareto against GB300 NVL72." [web: semianalysis.com]

> "As of early September, TorchTPU remains in private beta and will be open-sourced around mid-October during the PyTorch Conference." [web: semianalysis.com]

> "TPUv7 does not have native FP4 computation thus on FP4, NVIDIA GPUs still maintains the lead. This will change with TPUv8i which has native FP4 support thus we strongly believe TPUv8i Boardfly will be competitive to Rubin NVL72." [web: semianalysis.com]

> "Rome wasn't built on day 0, so we shouldn't expect the externalization of TPUs to happen instantly. But we strongly believe that it is happening at an extremely rapid pace." [web: semianalysis.com]
