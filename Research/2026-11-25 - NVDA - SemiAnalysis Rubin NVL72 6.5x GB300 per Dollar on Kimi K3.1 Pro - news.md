---
date: 2026-11-25
tags: [research, ai-compute, inference-economics, inferencex, NVDA]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://inferencex.semianalysis.com/compare-per-dollar/kimi-k31-pro-gb300-vs-vr200'
source_type: news
propagated_to: [NVDA, '000660', NBIS]
---

<!-- vault_filename: 2026-11-25 - NVDA - SemiAnalysis Rubin NVL72 6.5x GB300 per Dollar on Kimi K3.1 Pro - news.md -->

# SemiAnalysis Kimi K3.1 Pro Compare per Dollar - SGLang Rubin NVL72 6.5x GB300 NVL72

## Thesis Delta

The headline being passed around, and what the News Brief picked up, is that Vera Rubin NVL72 gives **6.5x the performance per dollar** of GB300 NVL72, which would make GB300 obsolete overnight and make Rubin a step-change in deflation for buyers. SemiAnalysis's own InferenceX data says something narrower. The 6.5x (6.67x on the chart) is the **peak ratio at about 220 tok/s/user, measured against GB300 running the same SGLang engine only**. On 24 Nov, two days after the post, GB300 runs on Dynamo vLLM were added. Against the strongest GB300 line, the dashboard now shows Rubin **only ~1.16–1.28x cheaper per token at 201–332 tok/s/user and ~18% *more expensive* at 464 tok/s/user**. At peak throughput, GB300 vLLM is roughly level with Rubin per dollar. Consensus treats Rubin as a multiple-x cost-per-token reset. The data suggests Nvidia priced Rubin (a modelled ~1.56x TCO per GPU-hour) to capture most of the silicon gain itself rather than pass it on. That supports gross margin, and it means the GB300 installed base keeps its economic life through the reported Rubin volume slip to H1 2027. For [[Theses/NVDA - Nvidia]], this **supports** pricing power and the software-velocity insight, and it **trims** any bull argument that rests on a 6.5x per-dollar gap. The NVDA thesis has no Conviction Triggers section, so no pre-registered trigger is touched. Flag only.

## Summary

The story starts with an X post from @SemiAnalysis_ on 22 Nov 2026 (US time; 23 Nov ~09:54 Sydney). It says a "new SGLang Rubin NVL72 submission delivers 6.5x better performance per dollar than GB300 NVL72". The test model is Kimi K3.1 Pro, an open-weights model released less than three weeks earlier with "over 2.8 trillion parameters", which the post compares in size to Anthropic's Fable 5. The attached chart, stamped "Updated Nov 20, 2026", plots total tokens per $1 TCO against P90 interactivity (tok/s/user) on the AgentX agentic benchmark. It compares two lines: Vera Rubin NVL72 (Dynamo SGLang) and **GB300 NVL72 (Dynamo SGLang)**. The callouts mark Rubin's lead at **1.82x** at peak throughput, rising to **3.33x** around 155 tok/s/user, peaking at **6.67x** around 220 tok/s/user, then falling to **5.32x** around 320 and **3.08x** around 420 tok/s/user. Prices are SemiAnalysis's "owning at large hyperscaler volume" TCO: **$3.61/chip/hr for VR200 and $2.31 for GB300**. Aggregators (Digg, AGI Hunt, Tiwen ChipsDaily, MindPattern) repeated the 6.5x. MindPattern added that it is "one benchmark submission from one analyst firm", and Tiwen noted that the lead "narrows markedly" at the low-interactivity end.

The primary source for this note is SemiAnalysis's free InferenceX comparison page for exactly this pair: Kimi K3.1 Pro, GB300 NVL72 vs Vera Rubin NVL72, per dollar. It was published 18 Nov and modified 24 Nov. The page is a live dashboard, not prose. It interpolates "from real benchmark data" at three default operating points (201, 332 and 464 tok/s/user) and, unlike the tweet's chart, uses the **strongest GB300 line at each point**. After the 24 Nov update, cost per million tokens is **$0.037 (GB300) vs $0.032 (Rubin)** at 201 tok/s/user, **$0.077 vs $0.060** at 332, and **$0.17 vs $0.20** at 464, where GB300 is cheaper. Throughput per chip still favours Rubin (17,559 vs 31,189 tok/s at 201; 8,374 vs 16,697 at 332; 3,884 vs 5,029 at 464), but the 1.56x TCO premium absorbs most of that. The same is true per megawatt: Rubin leads at 201 and 332 tok/s/user and trails at 464 (1.83M vs 1.52M tok/s/MW). This note pulled the dashboard's open JSON benchmark feed to rebuild both frontiers. The **GB300 SGLang runs are dated 18 Nov, the Rubin SGLang runs 20 Nov, and the GB300 Dynamo vLLM runs 24 Nov**. Measured against the SGLang-only GB300 frontier, the rebuilt ratios reproduce the tweet's ~1.8x to ~6.6–7x shape. Measured against the best GB300 line, they fall to about **1.0x–1.25x below ~400 tok/s/user and below 1x above it** [est.].

The second source explains why the two readings differ. It is SemiAnalysis's free InferenceX article "Vera Rubin NVL72 vs GB300 NVL72: AgentX Results" (19 Oct 2026), which sets out the method for this exact comparison on four other models. AgentX replays 393 real Claude Code sessions. The median request has **142,016 input tokens and 444 output tokens**, so input is ~99% of total tokens, and each run is profiled for an hour. Matched-interactivity values are interpolated along each system's Pareto frontier with no extrapolation, and "at each target the comparison uses the strongest GB300 NVL72 line at that point, whichever engine that is". That is the convention the tweet's chart **did not** follow. The article also says outright that the largest ratios occur where a curve has a coverage gap: "a ratio there measures the gap as well as the hardware". It cites this as the main reason for the 6.9x–8.3x DeepSeek-V4-Pro figures. On those four models, the per-dollar lead at 100–120 tok/s/user is **1.81x–2.03x**. The headline peaks (up to ~10.2x on MiniMax-M3) all sit at interactivity points where GB300 is serving one to four agents. Where both systems use one GPU per server at peak throughput (Qwen3.8-Flash-Next), Rubin delivers 1.64x the throughput per GPU at 1.56x the cost, so only **1.05x** per dollar.

The article's caveats carry over directly to the Kimi result. Engines differ between lines, and some GB300 lines use a draft model for speculative decoding where Rubin uses MTP. Rubin software is early: the dashboard labels Rubin results an "official preview", and Rubin's DeepSeek curve moved 43% in under four weeks. Cost and power are **modelled**, not taken from billing or telemetry, so a different Rubin TCO assumption scales every Rubin ratio by the same factor. On the Kimi K3.1 Pro run specifically, the Rubin SGLang image is identified only by a hash, while GB300 uses a public `lmsysorg/sglang:dev-kimi-k31-pro` build. Both use a DFlash draft model, and most configurations offload KV cache to DRAM. The newer GB300 vLLM line uses MTP-style speculation. Under that convention, GB300's per-dollar curve on this model moved materially in six days from software alone.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Headline claim | Rubin NVL72 SGLang 6.5x GB300 NVL72 perf per $ on Kimi K3.1 Pro | [1×: @SemiAnalysis_ X, 22 Nov] |
| Model | Kimi K3.1 Pro, >2.8T params, <3 weeks old | [1×: @SemiAnalysis_] |
| Chart callouts (vs GB300 **SGLang only**, updated 20 Nov) | 1.82x (peak) / 3.33x / 6.67x / 5.32x / 3.08x | [1×: SemiAnalysis chart; tok/s/user positions est.] |
| Approx. interactivity of callouts | ~70 / ~155 / ~220 / ~320 / ~420 tok/s/user | [est. from chart] |
| TCO, owning at hyperscaler volume | VR200 $3.61/GPU-hr; GB300 $2.31/GPU-hr (1.56x) | [2 sources: chart, inferencex.semianalysis.com] |
| $/M tokens @201 tok/s/user (best GB300 line, 24 Nov) | GB300 $0.037 vs Rubin $0.032 (~1.16x Rubin) | [web: inferencex.semianalysis.com] |
| $/M tokens @332 tok/s/user | GB300 $0.077 vs Rubin $0.060 (~1.28x Rubin) | [web: inferencex.semianalysis.com] |
| $/M tokens @464 tok/s/user | GB300 $0.17 vs Rubin $0.20 (GB300 ~18% cheaper) | [web: inferencex.semianalysis.com] |
| Throughput/chip @201 / 332 / 464 | GB300 17,559 / 8,374 / 3,884 vs Rubin 31,189 / 16,697 / 5,029 tok/s | [web: inferencex.semianalysis.com] |
| tok/s/MW @201 / 332 / 464 | GB300 8.28M / 3.95M / 1.83M vs Rubin 9.45M / 5.06M / 1.52M | [web: inferencex.semianalysis.com] |
| Concurrency @201 / 332 / 464 | GB300 ~130 / ~55 / ~20 vs Rubin ~179 / ~60 / ~17 | [web: inferencex.semianalysis.com] |
| Best throughput per chip | Rubin 85,364 tok/s (at ~69 tok/s/user) vs GB300 57,826 (vLLM, ~64 tok/s/user): ~1.48x per GPU | [web: InferenceX API; ratio est.] |
| Peak tokens per $ | Rubin ~85M vs GB300 vLLM ~90M vs GB300 SGLang ~55M | [est. from InferenceX API × TCO] |
| Run dates | GB300 SGLang 18 Nov; Rubin SGLang 20 Nov; GB300 Dynamo vLLM 24 Nov | [web: InferenceX API] |
| Rebuilt per-$ ratio vs best GB300 line | ~1.0x–1.25x at 70–365 tok/s/user; ~0.64–0.95x at 400–595 | [est.: linear frontier interpolation, InferenceX API] |
| AgentX corpus | 393 sessions; median request 142,016 input / 444 output tokens; input ~99% of tokens | [web: inferencex.semianalysis.com, 19 Oct] |
| Other-model per-$ leads @100–120 tok/s/user | DeepSeek-V4-Pro 1.90x; MiniMax-M3 1.93x; Qwen3.8-Flash-Next 2.03x; GLM-5.2 1.81x | [web: inferencex.semianalysis.com, 19 Oct] |
| Other-model peak ratios | ~8.3x (~183); ~10.2x (~337); ~4.2x (~176); ~3.9x (~322 tok/s/user) | [web: inferencex.semianalysis.com, 19 Oct] |
| Per-GPU silicon ratios | HBM BW 2.40x (19.2 vs 8 TB/s); dense NVFP4 2.33x; dense FP8 3.50x; NVLink 1.67x; HBM capacity 1.00x (288 GB) | [web: inferencex.semianalysis.com, 19 Oct] |
| Per-$ silicon ratios | HBM BW 1.54x; NVFP4 1.49x; FP8 2.24x | [web: inferencex.semianalysis.com, 19 Oct] |
| Provisioned power | Rubin 3.3 kW vs GB300 2.12 kW per GPU, all-in | [web: inferencex.semianalysis.com, 19 Oct] |
| Rubin software drift | DeepSeek-V4-Pro curve +43% at 100 tok/s/user in <4 weeks | [web: inferencex.semianalysis.com, 19 Oct] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Industry Context, TCO-by-workload-envelope table, row "Same workloads vs Rubin: 1.5–3x behind on $/token @ 100–250 tok/s/user":** this **challenges the size of the Rubin step** as measured against *live* Blackwell. With the best GB300 engine, Rubin's Kimi K3.1 Pro per-dollar lead is ~1.2x, below the table's 1.5–3x band. On the four October models it was 1.8–2.0x at 100–120 tok/s/user. The table's "Unservable >300 tok/s/user except Rubin" cell is also **contradicted** here: GB300 vLLM serves Kimi K3.1 Pro at 370–595 tok/s/user and is cheaper than Rubin at 464. The thesis should treat "6.5x" as an engine-and-coverage-gap artefact, not a hardware number.
- **[[Theses/NVDA - Nvidia]] §Catalysts "InferenceX / MLPerf apples-to-apples benchmark (Q3 CY2026)" and Outstanding Question #1 (CUDA moat vs ASIC inference):** this is **neutral to mildly supportive**. It is a same-convention Nvidia-vs-Nvidia print, not the ASIC comparison the catalyst is waiting for. It does strengthen the Mental Models AgentX hypothesis (Generalist [G-6]/[G-13]/[G-11] + Industry #8, added 2026-08-27) that the mispriced variable is open-source stack velocity. A GB300 Dynamo vLLM recipe published six days after the SGLang runs moved the comparison by up to ~5x at matched interactivity, on the same silicon. No new mental-model trigger fires; this reinforces the existing entry.
- **[[Theses/NVDA - Nvidia]] §Business Model / "Unexercised pricing power is the unmodeled margin lever" (Value Chain Position):** this **supports** it. A ~1.56x TCO-per-GPU-hour step for ~1.5–2x throughput per GPU means Nvidia keeps most of the generational gain instead of handing customers a 6x cost-per-token cut. The TCO figure is SemiAnalysis's model, not Nvidia's price list, so this is directional only.
- **[[Theses/NVDA - Nvidia]] §Risks "Rubin volume ramp may slip to H1 2027 on HBM4 supply (added 2026-11-17)":** this **eases the Osborne side** of that risk. If GB300 is within ~20% of Rubin per dollar on the best engine, customers lose little by keeping GB300 as the main shipping product while Rubin slips. It does not address the HBM4 supply claim itself.
- **[[Research/2026-10-03 - NVDA NBIS 000660 - Vera Rubin AgentX Serving Band - news]]:** this **confirms** that note's "curve-point discipline" finding (1.4x–3x serving band vs 30–67x marketing peaks). Kimi K3.1 Pro is a fresh, larger-model instance of the same pattern. It also overlaps [[Research/2026-10-11 - NVDA 000660 DRAM - vLLM Vera Rubin NVL72 7.8x Throughput vs GB200 - news]], which compared Rubin to GB200 rather than GB300.
- **[[Theses/NBIS - Nebius Group]] (GPU residual value / neocloud fleet economics):** indirect, but **supportive** of GB300 residual value. A narrow best-engine gap means GB300 fleets bought in 2026 are not immediately repriced by Rubin on agentic workloads. The source says nothing about rental pricing, so this is a watch item, not evidence.
- **[[Theses/000660 - SK Hynix]] (HBM4):** Rubin's 2.40x HBM bandwidth at the same 288 GB capacity is the silicon behind the lead. The source does not tie HBM supply or pricing to the result, so any read-through is second-order and not linked as evidence.
- **Low-signal flags:** this is one analyst firm's dashboard. The Rubin image is unpublished, the TCO is modelled, and the post's tone ("SGLANG IS NOT A CAR!") is promotional. None of it is a customer, billing or Nvidia-disclosed figure.

## Portfolio Impact

- **NVDA:** a modest positive on gross-margin and pricing-power framing, and a modest negative for anyone underwriting Rubin demand on a 6.5x cost-per-token gap. The variable to watch is the best-engine Rubin vs GB300 per-dollar ratio at 100–300 tok/s/user as Rubin software matures. The October article showed Rubin curves moving ~43% in four weeks, so a 1.2x gap today can widen.
- **NBIS:** watch item. A narrow GB300-to-Rubin gap supports the useful life of GB300 fleets.
- **000660 and other memory names:** no direct read from this source.

## Source Excerpts

> "BREAKING NEWS🚨: New SGLang Rubin NVL72 submission delivers 6.5x better performance per dollar than GB300 NVL72🚨. SGLANG IS NOT A CAR! 🚨 This is done on the new OSS Kimi K3.1 Pro model architecture, which is less than 3 weeks old and has over 2.8 trillion parameters (similar in parameter count to Anthropic Fable 5)." (@SemiAnalysis_, X, 22 Nov 2026)

> "Interpolated from real benchmark data. Edit target interactivity values below to compare at different operating points." (InferenceX Kimi K3.1 Pro per-dollar comparison page)

> "At each target the comparison uses the strongest GB300 NVL72 line at that point, whichever engine that is." (InferenceX AgentX Results article, 19 Oct)

> "Where a curve has no measured config across a wide span of interactivity, values inside that span are interpolated, and a ratio there measures the gap as well as the hardware." (InferenceX AgentX Results article)

> "Vera Rubin delivers 1.64x the throughput per GPU but costs 1.56x as much per GPU-hour, so its lead per dollar is 1.05x." (InferenceX AgentX Results article, Qwen3.8-Flash-Next at peak throughput)

Second source (cited above, included in source_words): https://inferencex.semianalysis.com/hardware/vera-rubin-nvl72-vs-gb300-nvl72-agentx-results (SemiAnalysis InferenceX, 19 Oct 2026). Origin of the headline: https://x.com/SemiAnalysis_/status/2124637709176016998 (Google News item resolved via https://digg.com/ai/05g1klmo). The run dates and frontier rebuild come from the dashboard's public JSON feed at https://inferencex.semianalysis.com/api/v1/benchmarks?model=Kimi-K3.1-Pro. The aggregator write-ups (agihunt.info, tiwen.com, mindpattern.ai) are single-paragraph restatements and are not used as evidence.
