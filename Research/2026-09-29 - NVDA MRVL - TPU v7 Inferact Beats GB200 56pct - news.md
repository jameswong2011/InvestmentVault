---
date: 2026-09-29
tags: [research, AI Compute, Semiconductors, Custom Silicon, NVDA, MRVL]
sector: AI Compute — Accelerators / Custom Silicon
ticker: NVDA
source: 'https://officechai.com/ai/googles-tpu-v7-now-beats-nvidias-gb200-by-56-on-kimi-k3-and-is-closing-in-on-cerebras-on-qwen-3-8-says-semi-analysis'
source_type: news
propagated_to: [NVDA, MRVL]
---

# Google's TPU v7 Beats Nvidia GB200 by 56% on Kimi K3 via Inferact Megakernels

## Thesis Delta

Consensus still prices the **Nvidia inference moat** as if CUDA / TensorRT / vLLM software maturity permanently keeps custom silicon (Google TPU, Cerebras, etc.) behind on the **low-batch, single-user decode** that agents and coding tools care about — so GB200 / Blackwell Ultra interactivity is treated as the default ceiling until a full NVL72-class software stack arrives elsewhere. This OfficeChai write-up of **Inferact open megakernels** on Google **TPU v7 (Ironwood)**, as framed by SemiAnalysis, implies a **software-unlock datapoint against that assumption**: on Moonshot's open-weight **Kimi K3**, **16 TPU v7** chips delivered **709 tokens/sec** for a single user versus **452 tokens/sec** on **16 GB200** GPUs running **vLLM's published recipe** — roughly **1.6× / 56% better** decode throughput under the reported conditions. Market assumption to watch: that "TPU still loses on interactive inference" remains a settled hardware story; the piece says the gap closed via **Pallas megakernels + large software-managed VMEM**, not a new TPU silicon generation beyond v7. For [[Theses/MRVL - Marvell Technology]], the source is **Google custom-silicon ecosystem color only** — it does **not** name Marvell, ASIC sockets, or any MRVL revenue; do not invent offtake.

## Summary

OfficeChai reports that Inferact — a startup whose team includes **vLLM maintainers** — has released a set of **open-source megakernels** for Google's **TPU v7 / Ironwood**, and that SemiAnalysis highlighted the results as among the most striking inference numbers yet outside Nvidia's ecosystem. On Moonshot AI's **Kimi K3**, **16 TPU v7** chips delivered **709 tokens per second** for a single user, versus **452 tokens per second** for **16 Nvidia GB200** GPUs on vLLM's published recipe — about **1.6×** throughput, or **56% better**, in SemiAnalysis's framing. A second result on Alibaba's **Qwen 3.8 27B**: just **four** TPU v7 chips reached **1,515 tokens per second per user**, versus **695** on four GB200s per Inferact's data. SemiAnalysis's chart put **Cerebras** at roughly **1,850** tokens per second per user on the same model, prompting the firm to say four TPUs had come "**close to**" a single giant Cerebras wafer on interactivity — with the Cerebras figure marked **approximate** and no methodology attached.

The mechanism is software, not a raw FLOPS win. Decoding is memory-bandwidth limited: conventional stacks launch **hundreds of separate kernels** per decode step, each loading, computing, and writing back, leaving idle gaps on the memory pipeline. A **megakernel** folds the whole decoder step into **one program**, so the next layer's weights can start fetching while the current layer still computes. Inferact's Kimi K3 kernel packs all **92** mixture-of-experts layers into a single call, spread across **16 chips with 32 TensorCores**. On paper the parts are close — Inferact lists **2.31 petaflops** BF16 and **7.38 TB/s** memory bandwidth for the TPU versus **2.5 petaflops** and **8 TB/s** for the GB200 — but on-chip memory differs sharply: each TPU TensorCore has **64 MiB** of software-managed **VMEM**, large enough to stage most of a layer's weights ahead of time, while an entire GB200 GPU has around **38 MiB** of comparable tensor memory divided among **152** streaming multiprocessors. Inferact wrote the kernel in **Pallas** (Google's kernel language) and calls it the first open-source inference megakernel built with it; as a side benefit the full kernel compiles from scratch in **under 90 seconds**, versus **over 30 minutes** for large TPU models built from hundreds or thousands of XLA operations.

The headline **709 tok/s** figure relies on **speculative decoding** — Inferact used the **DSpark** method with an acceptance length of **six** (six tokens accepted per step on average). At acceptance length **three**, the gap narrowed to **350 versus 229** tokens per second; each decode step took about **8.5 milliseconds**. Without speculative decoding, Inferact says its kernels for Kimi K3 and Qwen 3.8 27B deliver roughly **1.4× to 2×** the decode throughput of the GB200 baseline at batch sizes from **one to eight**, nearly double at batch size one. Accuracy checks reported: **0.944** on GPQA-Diamond and **0.972** on GSM8K, offered to show the optimisations had not hurt quality. Caveats in the piece matter for thesis use: the GB200 baseline is **vLLM's stock recipe on 16 GPUs**, not a bespoke hand-tuned kernel and **not a full NVL72 rack**; results are for **low-batch, single-user** interactivity (agents / coding), not maximum multi-user throughput; and Cerebras has not responded to the comparison in the material OfficeChai saw. SemiAnalysis frames the release inside Google's broader push to make TPUs usable **beyond its own walls** — "**externalization of software** around TPUs is **full steam ahead**" — and had earlier found Ironwood delivering **up to 50% better performance per dollar** than Nvidia's Blackwell Ultra. Workload choice reinforces the agentic angle: Kimi K3 is a **2.8-trillion-parameter** open-weight model with a **one-million-token** context window that Moonshot says ranks behind only **Claude Fable 5** and **GPT-5.6 Sol** on overall intelligence; public weights mean anyone can serve it and compete on speed. Qwen 3.8 27B is pitched at builders who want strong coding and agentic performance in a compact package. Inferact's roadmap includes higher-concurrency workloads, agentic cases where **KV-cache movement** becomes the bottleneck, and topologies beyond the current **16-chip 2×2×4** layout; code is on GitHub as **inferact/tpu-megakernels**.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Kimi K3 single-user decode (16× TPU v7) | **709** tok/s | [web: officechai.com] (Inferact / SemiAnalysis) |
| Kimi K3 single-user decode (16× GB200, stock vLLM) | **452** tok/s | [web: officechai.com] |
| TPU vs GB200 Kimi K3 gap | ~**1.6×** / **56%** better | [web: officechai.com] (SemiAnalysis framing) |
| Qwen 3.8 27B (4× TPU v7) | **1,515** tok/s per user | [web: officechai.com] (Inferact) |
| Qwen 3.8 27B (4× GB200) | **695** tok/s per user | [web: officechai.com] |
| Cerebras Qwen 3.8 27B (chart, approx) | ~**1,850** tok/s per user | [web: officechai.com] (SemiAnalysis; approximate) |
| TPU v7 BF16 / mem BW (Inferact list) | **2.31** PF / **7.38** TB/s | [web: officechai.com] |
| GB200 BF16 / mem BW (Inferact list) | **2.5** PF / **8** TB/s | [web: officechai.com] |
| TPU TensorCore VMEM | **64 MiB** software-managed per TensorCore | [web: officechai.com] |
| GB200 comparable tensor memory | ~**38 MiB** across **152** SMs | [web: officechai.com] |
| Kimi K3 MoE layers in megakernel | **92** layers; **16** chips / **32** TensorCores | [web: officechai.com] |
| Speculative decoding method | **DSpark**; acceptance length **6** (headline); **3** → 350 vs 229 tok/s | [web: officechai.com] |
| Decode step latency | ~**8.5 ms** | [web: officechai.com] |
| Non-speculative decode vs GB200 | ~**1.4×–2×** at batch **1–8**; ~**2×** at batch 1 | [web: officechai.com] |
| Accuracy checks | **0.944** GPQA-Diamond; **0.972** GSM8K | [web: officechai.com] |
| Pallas compile time | **<90 s** full kernel vs **>30 min** large XLA stacks | [web: officechai.com] |
| SemiAnalysis prior Ironwood vs Blackwell Ultra | Up to **50%** better perf/$ | [web: officechai.com] |
| Kimi K3 model size / context | **2.8T** params; **1M**-token context; open weights | [web: officechai.com] |
| Intelligence ranking (Moonshot claim) | Behind only Claude Fable 5 and GPT-5.6 Sol | [web: officechai.com] |
| Topology / code | **16-chip 2×2×4** current; GitHub **inferact/tpu-megakernels** | [web: officechai.com] |
| GB200 baseline scope | Stock vLLM on **16** GPUs; **not** hand-tuned; **not** NVL72 | [web: officechai.com] |
| Workload scope | Low-batch / single-user interactivity (agents, coding) | [web: officechai.com] |
| Article / triage date | Fetched for Daily Intel triage **2026-09-29** | [web: officechai.com] |

Relevant vault links: [[Theses/NVDA - Nvidia]] (primary book transmission — inference software moat vs custom silicon; GB200 / Blackwell Ultra interactivity assumptions; competitive pressure from TPU externalization). [[Theses/MRVL - Marvell Technology]] is **adjacency only**: Google TPU software going external is ecosystem color for a name with a historical Google custom-silicon / networking seat — this article **does not** quantify Marvell sockets, ASP, or revenue and must not be used to invent them. Sector adjacency: AI Compute — Accelerators / Custom Silicon; Cerebras is competitive color in the chart, not a book ticker here.

## Contradiction Check

**Challenges** the soft read on [[Theses/NVDA - Nvidia]] that **custom silicon remains structurally behind Nvidia on interactive, low-batch decode** once CUDA / vLLM maturity is priced in. Under Inferact's open TPU v7 megakernels, 16 Ironwood chips beat 16 GB200s on stock-vLLM Kimi K3 by ~56%, and four TPUs approached (approximate) Cerebras interactivity on Qwen 3.8 27B. SemiAnalysis's "**externalization of software** … full steam ahead" framing plus the earlier **up to 50% better perf/$** Ironwood-vs-Blackwell-Ultra read reinforce that the competitive surface is shifting from silicon brochure specs toward **open kernel quality and on-chip VMEM programming models**.

**Does not break** Nvidia's training / high-batch throughput story, CUDA ecosystem breadth, or NVL72 rack economics — the article is explicit that the GB200 baseline is **not** a hand-tuned kernel and **not** a full NVL72, and that results are low-batch single-user speed. Speculative decoding (DSpark acceptance 6) is load-bearing for the headline 709 tok/s; at acceptance 3 the absolute gap shrinks even though the ratio stays similar (~350 vs 229).

**MRVL:** supports only a **weak ecosystem-adjacency** read for [[Theses/MRVL - Marvell Technology]] — Google pushing TPU usability outside its walls is consistent with a broadening Google custom-silicon stack, but the source **never names Marvell** and contains **zero** MRVL revenue, socket, or attach figures. Do not invent Google-seat dollars from this piece.

**Caveats:** (1) Cerebras ~1,850 tok/s is SemiAnalysis-chart approximate with no methodology — treat as directional; (2) stock-vLLM-16-GPU baseline understates what a tuned Nvidia stack might achieve; (3) accuracy scores (0.944 / 0.972) are Inferact-reported, not independent; (4) "first open-source Pallas inference megakernel" and "close to Cerebras" are editorial / SemiAnalysis framing. No conviction or status change implied; flag for `/sync` Log/RR only on [[Theses/NVDA - Nvidia]] inference-moat / custom-silicon competitive narrative, with [[Theses/MRVL - Marvell Technology]] as optional weak Google-ecosystem adjacency — not a revenue print.

## Source Excerpts

> "Inferact, a startup whose team includes vLLM maintainers, has released a set of open-source “megakernels” for TPU v7, also known as Ironwood. On Moonshot AI’s Kimi K3, 16 TPU v7 chips delivered 709 tokens per second for a single user, versus 452 tokens per second for 16 Nvidia GB200 GPUs running vLLM’s published recipe. That works out to roughly 1.6x the throughput, or 56% better, as SemiAnalysis put it."

> "On Alibaba’s Qwen 3.8 27B, just four TPU v7 chips reached 1,515 tokens per second per user, compared with 695 on four GB200s, according to Inferact’s data. SemiAnalysis’s chart put Cerebras at roughly 1,850 tokens per second per user on the same model, prompting the firm to say four TPUs had come “close to” a single giant Cerebras wafer on interactivity."

> "A megakernel folds the whole decoder step into one program. That lets the software start fetching the next layer’s weights while the current layer is still computing, keeping the memory pipeline busy throughout. Inferact’s Kimi K3 kernel packs all 92 of the model’s mixture-of-experts layers into a single call, and is spread across 16 chips with 32 TensorCores."

> "Inferact lists 2.31 petaflops of BF16 compute and 7.38 TB/s of memory bandwidth for the TPU, against 2.5 petaflops and 8 TB/s for the Nvidia part. The difference lies in on-chip memory. Each TPU TensorCore has 64 MiB of software-managed on-chip memory called VMEM… An entire GB200 GPU, by comparison, has around 38 MiB of comparable tensor memory, divided among 152 streaming multiprocessors."

> "The headline 709 tokens per second figure relies on speculative decoding… Inferact’s setup used the DSpark method with an acceptance length of six… At an acceptance length of three, the gap was smaller, at 350 versus 229 tokens per second."

> "Without speculative decoding, Inferact says its kernels for Kimi K3 and Qwen 3.8 27B deliver roughly 1.4x to 2x the decode throughput of the GB200 baseline at batch sizes from one to eight, nearly double at batch size one."

> "The GB200 baseline is vLLM’s stock recipe on 16 GPUs, not a bespoke hand-tuned kernel, and not a full NVL72 rack. The results are for low-batch, single-user speed… And the Cerebras figure in SemiAnalysis’s chart is marked approximate, with no methodology attached."

> "SemiAnalysis framed the results as part of a broader push by Google to make its TPUs usable beyond its own walls. The firm said Google’s “externalization of software” around TPUs is “full steam ahead”… SemiAnalysis had earlier found Ironwood delivering up to 50% better performance per dollar than Nvidia’s Blackwell Ultra."

> "Kimi K3 is a 2.8-trillion-parameter open-weight model with a one-million-token context window, and Moonshot has said it ranks behind only Claude Fable 5 and GPT-5.6 Sol on overall intelligence."
