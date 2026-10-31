---
date: 2026-10-03
tags: [research, semiconductors, Compute & AI, NVDA, NBIS, 000660, Vera Rubin, AgentX]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://fourweekmba.com/ai-semianalysis-vera-rubin-67x-vs-3x-speed-target'
source_type: news
propagated_to: [000660, NBIS, NVDA]
---

# SemiAnalysis Vera Rubin 67x vs 3x Speed Target: Serving Band 1.4×–3× at 60–100 TPS

## Thesis Delta

Consensus and NVIDIA marketing still treat SemiAnalysis AgentX as a **30×–67×** Vera Rubin vs GB300 leap in agentic tokens-per-MW / tokens-per-TCO (vendor blog + peak-interactivity chart points) → FourWeekMBA (2 Oct 2026), reading SemiAnalysis's free 14 Sep 2026 AgentX post, shows the **same** benchmark answers a different question at the band where providers would actually serve: **1.4×–3×** throughput-per-TCO at **60–100 TPS**, and ~**2.09×** tokens/s per MW at **100 TPS** vs the stronger GB300 SGLang engine. That falsifies treating the headline multiple as the deployable TCO story for [[Theses/NVDA - Nvidia]] (Rubin AI-factory ROI / InferenceX), softens the near-term capex-step-up narrative for [[Theses/NBIS - Nebius Group]] Rubin fleet economics (still constructive ~2× per MW, not 30×), and **tempers** immediate HBM4 / CoWoS pull-through intensity for [[Theses/000660 - SK Hynix]] versus a world that priced a 30–67× silicon leap. Still constructive for Rubin ship-through — not a kill on the Rubin cycle.

## Summary

FourWeekMBA's 2 October 2026 brief is a secondary read of SemiAnalysis's free-portion AgentX results (SemiAnalysis newsletter 14 Sep 2026: "Vera Rubin NVL72 Agentic Inference: 67x better Performance per Dollar"), cross-checked against NVIDIA's 1 Oct 2026 AI-factories ROI blog and a SemiAnalysis Episode 034 podcast clip. The publication is explicit about limits: it read only the free portion, ran no benchmarks, did not open the gated lifecycle-revenue remainder, and found no independent replication. Every quantitative claim below is therefore SemiAnalysis-via-FourWeekMBA (or NVIDIA-via-FourWeekMBA / NVIDIA blog), not a vault-run print.

The analytical move is to stop treating "67×" and "1.4×–3×" as a contradiction. Both sit on the same AgentX DeepSeek V4 Pro agentic curve. The Y-axis SemiAnalysis charts is **total tokens per $1 of TCO** under an owning-cost assumption (hyperscaler-volume capex + colocation + power + cost of capital). At **170 TPS** — a high-interactivity point near GB300 TRTLLM's fastest measured endpoint — Vera Rubin NVL72 delivers about **67×** total throughput per TCO vs GB300 Dynamo TRTLLM. At **60–100 TPS**, the band SemiAnalysis says most providers would actually serve this model, the gain collapses to **1.4×–3×** against the latest GB300 TRTLLM configuration. Engine label is load-bearing at the high-interactivity end: the same Rubin result is **62.9×** vs GB300 TRTLLM or **5.56×** vs GB300 SGLang at exactly 170 TPS. Cam Quilici on SemiAnalysis Ep. 034, speaking to the serving-band range for DeepSeek V4 Pro, calls Rubin "just like 3× better" — no metric or engine named in the clip, so FourWeekMBA does not map it to a table row.

Per-megawatt tokens at fixed interactivity make the same point without the TCO model. At **100 TPS**, SemiAnalysis gives Rubin ~**59.4M** total tokens/s per MW vs **28.5M** (GB300 Dynamo SGLang) and **21.1M** (GB300 Dynamo TRTLLM) → **2.09×** over the stronger GB300 engine. At **150 TPS**, Rubin ~**37M**, about **7.2×** GB300 SGLang. At **170 TPS**, again **62.9×** / **5.56×** depending on TRTLLM vs SGLang. Values are interpolated between measured points; software is early pre-release, produced with NVIDIA help on bring-up/verification, and SemiAnalysis says performance should improve on mature stacks. Maximum P90 interactivity: Rubin **276.24** vs GB300 Dynamo TRTLLM **171.53** (~**61%** higher); with open-source SGLang, GB300 can reach similar interactivity to Vera Rubin.

NVIDIA's 1 Oct 2026 blog ("Productive, Durable, Fungible…") cites SemiAnalysis AgentX as **over 30×** higher throughput per MW and **up to 45×** lower cost per million tokens on DeepSeek V4 Pro vs GB300 NVL72 — with **no interactivity target or serving engine** stated. FourWeekMBA correctly refuses to map that sentence to a SemiAnalysis table row. The vault already carried the vendor 30× claim as open-harness / single-operating-point evidence in [[Research/2026-09-23 - NVDA NBIS - Vera Rubin AgentX 30x per MW Claim - news]]; this note's contribution is the free SemiAnalysis curve-point discipline that makes 30×–67× marketing non-transferable to the 60–100 TPS serving band.

Modelled factory economics (SemiAnalysis assumptions: **75 TPS**, **60%** utilization, no model-license fee) still favor Rubin on a per all-in utility GW basis: ~**$159.5B** annual revenue / ~**$149.9B** modeled profit for Rubin vs ~**$114.9B** / ~**$105.3B** for strongest GB300 Dynamo SGLang — about **+39%** revenue and **+42%** modeled profit. That is a mid-teens-to-low-forties percent economic step, not a 30–67× one — consistent with the serving-band multiples and inconsistent with treating the peak chart point as TCO reality.

Not established (and therefore not claimed here): independent replication; mature-software results; the gated lifecycle-revenue analysis; which SemiAnalysis row NVIDIA's 30× / 45× maps to; any NVIDIA comment beyond the blog sentence.

## Framework / Mental Model

**Serving-band vs peak-interactivity TCO multiple (AgentX curve-point discipline).** SemiAnalysis AgentX plots tokens-per-$TCO (and tokens/s per MW) against an interactivity / TPS axis for a fixed agentic workload (DeepSeek V4 Pro). The ratio Vera Rubin / GB300 is **not a single scalar** — it is a function of (1) the chosen TPS operating point and (2) the GB300 serving engine (TRTLLM vs SGLang). Marketing headlines harvest the peak-ratio point (high TPS, weaker GB300 engine); deployable economics sit where providers set SLOs (SemiAnalysis: ~60–100 TPS for this model), where the ratio compresses to low-single-digits and engine choice on the incumbent stack matters as much as silicon. Re-apply: before propagating any AgentX "N×" into a thesis Log or factory TCO model, record **TPS target + engine label + metric (tokens/$TCO vs tokens/s/MW vs $/MTok)**; refuse unanchored 30×/67× claims.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Primary brief | FourWeekMBA, 2 Oct 2026 — free-portion SemiAnalysis AgentX read | [web: fourweekmba.com] |
| Underlying SemiAnalysis post | 14 Sep 2026 — Vera Rubin NVL72 Agentic Inference (free portion; gated remainder unread) | [1×: SemiAnalysis via fourweekmba] |
| Workload / benchmark | AgentX on DeepSeek V4 Pro (agentic); early pre-release SW; NVIDIA help on bring-up/verification | [1×: SemiAnalysis via fourweekmba] |
| TCO chart Y-axis | Total tokens per $1 TCO (owning: capex + colo + power + cost of capital, hyperscaler volume) | [1×: SemiAnalysis via fourweekmba] |
| Peak-interactivity TCO multiple | ~**67×** Vera Rubin NVL72 vs GB300 Dynamo TRTLLM at **170 TPS** | [1×: SemiAnalysis via fourweekmba] |
| Serving-band TCO multiple | **1.4×–3×** vs latest GB300 TRTLLM at **60–100 TPS** (band providers would serve) | [1×: SemiAnalysis via fourweekmba] |
| Engine sensitivity @ 170 TPS | Same Rubin result: **62.9×** vs GB300 TRTLLM / **5.56×** vs GB300 SGLang | [1×: SemiAnalysis via fourweekmba] |
| Tokens/s per MW @ 100 TPS | Rubin **59.4M**; GB300 SGLang **28.5M**; GB300 TRTLLM **21.1M** → **2.09×** vs stronger GB300 | [1×: SemiAnalysis via fourweekmba] |
| Tokens/s per MW @ 150 TPS | Rubin ~**37M** → ~**7.2×** GB300 SGLang | [1×: SemiAnalysis via fourweekmba] |
| Tokens/s per MW @ 170 TPS | **62.9×** vs TRTLLM / **5.56×** vs SGLang (interpolated) | [1×: SemiAnalysis via fourweekmba] |
| Max P90 interactivity | Rubin **276.24** vs GB300 Dynamo TRTLLM **171.53** (~**+61%**); SGLang can close GB300 interactivity gap | [1×: SemiAnalysis via fourweekmba] |
| Podcast colour (Ep. 034) | Quilici: serving-band range Rubin "just like 3× better" (no metric/engine named) | [1×: SemiAnalysis podcast via fourweekmba] |
| NVIDIA blog (1 Oct 2026) | AgentX: **>30×** throughput/MW and **up to 45×** lower $/MTok vs GB300 on DeepSeek V4 Pro — **no TPS / engine stated** | [web: blogs.nvidia.com] |
| Modelled rev / profit per all-in utility GW | Assumptions: **75 TPS**, **60%** util, no model-license fee → Rubin **$159.5B** rev / **$149.9B** profit vs GB300 SGLang **$114.9B** / **$105.3B** (~**+39%** / **+42%**) | [1×: SemiAnalysis via fourweekmba] |
| Explicit non-claims | No independent replication; mature-SW uplift expected; subscriber gateed lifecycle unread; NVIDIA 30× row unmapped | [web: fourweekmba.com] |

## Contradiction Check

- **Supports (with narrower magnitude) [[Theses/NVDA - Nvidia]] InferenceX / tokens-per-MW factory framing and the 2026-09-23 AgentX research note:** Rubin still beats GB300 on AgentX at serving-band points (~1.4–3× TCO; ~2× tokens/s per MW at 100 TPS; ~+39–42% modelled GW economics at 75 TPS). Does **not** support treating NVIDIA's unanchored **>30×** / **45×** blog sentence — or the **67×** peak chart point — as the deployable multiple. Challenges any Log entry or bull narrative that imports 30–67× as near-term TCO without TPS + engine labels. Soft touch on NVDA Risks "algorithmic efficiency / tokens-per-watt already in the factory line": software engine choice on GB300 already moves the ratio by an order of magnitude at high TPS — silicon is not the whole story.
- **[[Theses/NBIS - Nebius Group]]:** Constructive for Rubin fleet usefulness per MW (still ~2× at 100 TPS vs best GB300 engine) and consistent with named Rubin deployer colour from prior notes; **does not** justify a 30× step-change in neocloud unit economics or ARR-per-MW assumptions. No touch on NBIS Conviction Triggers (active-MW / ARR / funding binaries).
- **[[Theses/000660 - SK Hynix]]:** Tempers the most aggressive reading of Rubin-driven HBM4 / CoWoS intensity that assumed a 30–67× agentic efficiency cliff would force an immediate, outsized memory/advanced-packaging pull-through wave. Serving-band ~2× still implies denser useful work per MW and continued Rubin ship-through — share / Samsung-allocation risks (Conviction Triggers) are unchanged by this note; only the *urgency* of a cliff-sized demand pulse is softened. Adjacent: [[Macro & Technology/Compute & AI]] / Neoclouds tokens-per-MW framing should prefer serving-band multiples over marketing peaks.

**No conviction or status change.**

## Source Excerpts

> "At 170 TPS, SemiAnalysis says Vera Rubin NVL72 delivers about 67x the total throughput per TCO of GB300 Dynamo TRTLLM. At the part of the frontier where it says most providers would actually serve the model, 60 to 100 TPS, the gain is between 1.4x and 3x against the latest GB300 TRTLLM configuration." — FourWeekMBA (2 Oct 2026), citing SemiAnalysis free portion

> "At 100 TPS it gives Rubin about 59.4 million total tokens per second per megawatt, against 28.5 million for GB300 Dynamo SGLang and 21.1 million for GB300 Dynamo TRTLLM. That is 2.09x over the stronger GB300 engine." — FourWeekMBA

> "The same Rubin result is 5.56x or 62.9x at 170 TPS depending on which GB300 engine is the comparison. SemiAnalysis's own line: the engine label is essential when quoting the high-interactivity gain." — FourWeekMBA

> "NVIDIA's blog of 1 October 2026 says SemiAnalysis AgentX data shows Vera Rubin NVL72 delivers over 30x higher throughput per megawatt than GB300 NVL72, and up to 45x lower cost per million tokens on DeepSeek V4 Pro. That sentence states no interactivity target or serving engine." — FourWeekMBA

> "SemiAnalysis AgentX data shows NVIDIA Vera Rubin NVL72 systems deliver over 30x higher throughput per megawatt than NVIDIA GB300 NVL72, and up to 45x lower cost per million tokens on the DeepSeek V4 Pro model." — NVIDIA blog, 1 Oct 2026 (Productive, Durable, Fungible…)

> "At 75 TPS, 60% utilization and no model-license fee, it gives Vera Rubin $159.5 billion in annual revenue and $149.9 billion in modeled profit per all-in utility GW… about 39% more revenue and 42% more modeled profit [vs strongest GB300 SGLang]." — FourWeekMBA citing SemiAnalysis modelled economics

Also reported by / second source (free full text): https://blogs.nvidia.com/blog/productive-durable-fungible-ai-factories/ (1 Oct 2026) — marketing 30× / 45× sentence only; no TPS or engine. Underlying free SemiAnalysis portion: newsletter.semianalysis.com (14 Sep 2026); gated remainder not read.
