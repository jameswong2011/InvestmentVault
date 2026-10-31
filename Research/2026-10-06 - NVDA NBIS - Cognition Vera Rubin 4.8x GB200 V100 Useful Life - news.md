---
date: 2026-10-06
tags: [research, daily-intel-triage, news, Semiconductors, Neoclouds, NVDA, NBIS, CRWV, Vera Rubin]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://mixed-news.com/en/coreweave-nvidia-vera-rubin-nvl72-cognition-4-8x-token-throughput/'
source_type: news
propagated_to: [NVDA, NBIS, CRWV]
---

# CoreWeave Nvidia Vera Rubin NVL72: Cognition 4.8x Token Throughput, and the V100 Useful-Life Argument

## Thesis Delta
Consensus reads the Cognition "4.8×" as either a clean Rubin generational multiple or (per this MIXED piece) a one-workload *ceiling*. The CoreWeave chart behind it shows neither: 4.8× is the reading at one undisclosed "matched interactivity" point on a per-GPU curve. That curve runs from about 3.2× at low interactivity to about 7.2× at high interactivity against **GB200**, not GB300. So the number is a curve point against an older baseline. It does not show deployable TCO, and the rule from [[Research/2026-10-03 - NVDA NBIS 000660 - Vera Rubin AgentX Serving Band - news]] applies: record TPS, engine and metric before you propagate any "N×". The newer element is what Nvidia's 30 Sep post bolts onto the benchmark. Ian Buck says CoreWeave's **V100s still run customer workloads nearly a decade after Volta launched**. That is the vendor's first explicit useful-life argument tied to a named neocloud fleet, and it speaks to the GPU-life and residual-value questions in [[Theses/NBIS - Nebius Group]] Insight #6 and [[Theses/CRWV - CoreWeave]] Outstanding Q#6. The same post that advertises a 3–7× per-GPU generation gap also says old silicon "keeps earning for years." Both claims can hold only where slots or power, not demand, set the limit, and that conditional is the variable to watch. No Conviction Trigger fires for NVDA (the thesis has no `## Conviction Triggers` section) or for NBIS (active MW, ARR and stake monetization are all untouched).

## Summary
MIXED (Chris Steven, 5 Oct 2026) reworks Nvidia's 30 Sep 2026 blog post on CoreWeave's Vera Rubin launch into a skeptical audit. Cognition, the lab behind the Devin coding agent, reported "up to a 4.8x increase in total token throughput for SWE-2 inference workloads over GB200 NVL72" in early tests. CoreWeave announced Vera Rubin NVL72 availability with Spectrum-X 102.4T Ethernet at its Fully Connected event in San Francisco. It named Cognition "the first customer running production workloads on Vera Rubin" and said it received its first production racks in September. MIXED's main point is about scope. The test sampled a subset of FrontierCode tasks, had agents solve them, and measured SWE-2 inference against the GB200 NVL72 baseline Cognition already runs. The number is the customer's own early reading, and no one outside the two companies has checked it. MIXED then lists what is missing: no rack price, no installed count, no general-availability date beyond the announcement, no independent benchmark, no power figure and no cost-matched comparison. Its conclusion is that 4.8× stays "one lab's early reading on one coding workload" until a second customer publishes numbers.

The piece points out that the CPU side carries the rack-level numbers. Nvidia says CoreWeave's Vera deployment puts 128 CPUs and 11,264 cores in one rack, "enough for more than 11,000 concurrent environments at one core each." MIXED correctly calls that arithmetic on core count, not a measured concurrency result. Two measured claims sit alongside it: more than 3× faster agentic sandbox startups on Vera, and a 1.7× Terminal-Bench gain "across all passing tasks." Neither names the hardware it is compared against. MIXED explains why sandbox startup matters. It is the cost paid every time an isolated agent environment spins up, and those sandboxes run beside the training jobs they feed. The second argument is Nvidia's. Buck uses CoreWeave's oldest fleet (V100s still earning nearly ten years after Volta) to make a "productive, durable and fungible" AI-factory case across five GPU generations. Cognition's Silas Alberti puts the purchase decision in cost terms: "cost per token decides what we can ship." MIXED also cites its own 4 Oct report that OpenAI says its models optimised Astra Ultrafast inference on Nvidia GPUs of the Blackwell generation, the same generation as Cognition's baseline.

The primary sources add detail MIXED leaves out, and in two places they correct it. CoreWeave's own blog calls the platform **limited availability** and says CoreWeave has "hundreds of NVIDIA Rubin GPUs deployed across multiple regions." That is a loose installed-base figure, but it is not the "no count" MIXED reports. It points to a fleet of single- to low-double-digit NVL72 racks (at 72 GPUs per rack) as of late September [est.]. The blog's charts show that 4.8× (inference) and 3.8× (RL output tokens) are per-GPU ratios "at matched interactivity." Read across the interactivity axis, the inference ratio sits near 3.2× at the low end, stays roughly flat, then climbs to about 7.2× at high interactivity. The RL ratio climbs from about 3.1× to about 6.8×. So 4.8× is not a ceiling. It is a mid-curve point at a TPS target nobody discloses. The blog also restates vendor rack specs (72 Rubin GPUs and 36 Vera CPUs on NVLink 6, 1,400 TB/s of HBM4 bandwidth, 216 TB/s of NVLink bandwidth) and the claim of a "45x lower token cost vs Blackwell" for rollouts. Like the 45× figure examined in the AgentX notes, that claim names no operating point.

Nvidia's post carries the Forge and scale claims. Forge combines Weights & Biases, OpenPipe post-training and marimo. ARIA and Sandboxes are now generally available. Agent Lens is said to improve failure detection by 20% and fix issues at half the cost. Serverless RL is said to train 1.4× faster at 40% lower cost than a self-managed setup. Dynamo powers CoreWeave's managed inference and an RL Rollouts private preview. Canva, Capital One and MasterClass are named as early Forge builders, and Ennoble Care (about 50,000 Medicare patients in 15 states) takes reserved RTX PRO 6000 capacity. CoreWeave restates that it holds ClusterMAX Platinum in 1.0, 2.0 and 3.0 and serves nine of the ten leading AI labs. Every number in this note is company-reported or customer-reported. None is independent.

## Evidence

| Claim / metric | Figure | Tag |
|---|---|---|
| Primary article | MIXED, Chris Steven, 5 Oct 2026 | [web: mixed-news.com] |
| Underlying posts | Nvidia blog + CoreWeave blog, 30 Sep 2026 | [web: blogs.nvidia.com; coreweave.com] |
| Headline Cognition SWE-2 inference uplift vs GB200 NVL72 | up to 4.8× total token throughput, per GPU, "at matched interactivity" | [1×: Cognition via CoreWeave/Nvidia] |
| Inference ratio across interactivity axis | ~3.2× (low) → flat → ~7.2× (high) | [1×: CoreWeave chart, approx.] |
| RL output-token uplift vs GB200 NVL72 | 3.8× at matched interactivity; ~3.1× → ~6.8× across axis | [1×: CoreWeave chart, approx.] |
| TPS of "matched interactivity" point | not disclosed | [3 sources] |
| Benchmark workload | subset of FrontierCode tasks solved by agents; SWE-2 model | [2 sources] |
| Production racks received | September 2026 | [2 sources] |
| Availability status | "limited availability"; "select customers" | [web: coreweave.com] |
| Installed Rubin base | "hundreds" of Rubin GPUs, multiple regions | [1×: CoreWeave blog] |
| Implied NVL72 racks | single- to low-double-digit racks | [est.] |
| Cognition time to production | "within days of rack handover"; no custom bring-up | [2 sources] |
| Cognition CoreWeave scale | bridge capacity → thousands of GPUs in ~9 months | [2 sources] |
| Rack spec (vendor) | 72 Rubin GPUs + 36 Vera CPUs; NVLink 6 | [web: coreweave.com] |
| HBM4 bandwidth / NVLink bandwidth (vendor) | 1,400 TB/s / 216 TB/s | [web: coreweave.com] |
| Rollout token cost vs Blackwell (vendor) | "45x lower" — no operating point | [1×: CoreWeave blog] |
| Networking | Spectrum-X 102.4T Ethernet; BlueField-4 DPUs | [2 sources] |
| Vera CPU rack density | 128 CPUs / 11,264 cores; >11,000 one-core environments (arithmetic) | [2 sources] |
| Vera sandbox startup | >3× faster; baseline unnamed | [2 sources] |
| Vera Terminal-Bench | 1.7× across all passing tasks; baseline unnamed | [2 sources] |
| Oldest CoreWeave fleet still earning | V100 (Volta), "nearly a decade" after launch | [1×: Ian Buck, Nvidia] |
| Forge Agent Lens | +20% failure detection; fixes at half the cost | [1×: Nvidia blog] |
| Serverless RL vs self-managed | 1.4× faster; 40% lower cost | [1×: Nvidia blog] |
| Ennoble Care | ~50,000 Medicare patients, 15 states; reserved RTX PRO 6000 on CKS | [1×: Nvidia blog] |
| Lab coverage claim | 9 of 10 leading AI labs; ClusterMAX Platinum 1.0/2.0/3.0 | [1×: Nvidia blog] |
| Astra Ultrafast hardware | OpenAI-optimised inference on Nvidia Blackwell GPUs (MIXED 4 Oct report) | [1×: mixed-news.com] |
| Undisclosed | rack price, rack count, MW/power, cost-matched comparison, independent benchmark, GA date | [web: mixed-news.com] |

## Contradiction Check
**[[Theses/NVDA - Nvidia]]: supports §Catalysts "Vera Rubin cloud availability (H2 2026)" as a dated, customer-named print. It does not resolve Outstanding Q#1 (CUDA durability vs inference ASICs).** The Cognition curve is a GB200 baseline on Cognition's own SWE-2 model, on a stack where CoreWeave performance engineers co-tune Cognition's KV cache, serving parameters and runtime configs. That is exactly the vendor-assisted, single-operating-point evidence Q#1 says resolves only on the apples-to-apples InferenceX / MLPerf print (the §Catalysts InferenceX line). Read against [[Research/2026-10-03 - NVDA NBIS 000660 - Vera Rubin AgentX Serving Band - news]], the two are consistent rather than contradictory. A ~3.2× per-GPU floor against **GB200** at low interactivity sits plausibly above SemiAnalysis's 1.4×–3× **per-TCO** band against the newer **GB300** at 60–100 TPS, because the baseline is older and the metric omits Rubin's higher rack cost. Neither source supports the 30×–67× marketing band ([[Research/2026-09-23 - NVDA NBIS - Vera Rubin AgentX 30x per MW Claim - news]]). The 45× rollout-cost line in the CoreWeave blog belongs in that same unanchored bucket. The §Mental Models Temple 8 inversion warns that the "vendor promoting residual-value durability is the vendor whose ASP depends on lenders believing it." Buck's V100 line is that self-interest case in its plainest form. Log it as vendor framing, not evidence. Low-signal for NVDA conviction overall. It is ramp confirmation, not volume, ASP or share data.

**[[Theses/NBIS - Nebius Group]]: Insight #6 (Rubin ROIC as a cash-rate / coverage / vintage problem) and its scrap-threshold refinement both say useful life lengthens on economic logic, and that "at held rents operators rationally sweat old fleets."** A decade-old V100 fleet still billing at CoreWeave supports the useful-life leg of that model. It sits with the seller notices in [[Research/2026-09-25 - NBIS NVDA - Cape Fear CoreWeave Second Contract Credit - deep-dive]] (Microsoft retired V100 NCv3 about 7–9 years after launch) and the aged-GPU re-rent premium in [[Research/2026-09-13 - SPCX NBIS NVDA - Oracle GPU Renewals 20pct Premium - news]]. Cape Fear's break condition is "retirement inside 4–5 years of launch." This print points the other way, though it is a vendor anecdote with no rate, utilisation or revenue attached. The tension is the slot-opportunity test. A 3–7× per-GPU generation gap raises the swap-gain from evicting Blackwell wherever power is binding. That pushes against the sweat-old-fleet branch for GB200-vintage capacity, and it is the variable the thesis's useful-life sensitivity is most exposed to. Outstanding Q#9 says GPU-hours per job = tokens-per-task × FLOPs-per-token / GPU-throughput. A ~4.8× per-GPU throughput gain is that last term moving. It raises the completed-job growth Rubin capacity needs to stay full, which is the Q#9 utilisation hurdle, and does not by itself prove demand. The token-equivalent ceiling in Insight #6 uses a 2.3–3× FP8 Rubin-over-Blackwell multiple. Cognition's per-GPU ratios are higher, but against GB200 and on one workload, so do not re-mark the $10 working Rubin hour. No §Conviction Trigger is touched (active MW, ARR, ClickHouse/Avride proceeds, GPU-collateral funding). Competitively, a peer neocloud running hundreds of production Rubin GPUs with a named lab customer is a residual for the neocloud ranking in [[Sectors/Neoclouds & GPU-as-a-Service]].

**[[Theses/CRWV - CoreWeave]] (not held): Outstanding Q#6 (5–6 year GPU depreciation, "is it aggressive enough?") and Bull #1 (rates hold through second-cycle re-rents).** A V100 fleet still earning is the most direct support yet for CoreWeave's depreciation life being conservative rather than aggressive, and it arrives without rate or margin data. MIXED's skepticism also applies here: no rack price, count or power figure means there is no unit-economics evidence. No action is taken, as CRWV is not on the Live Portfolio book.

**Not supported:** the brief's suggestion that this proves Rubin "in production agentic inference rather than slideware" at scale. "Limited availability" and "hundreds of GPUs" describe an early-access fleet, not a volume ramp. The refutation path stands. If no second customer replicates a ≥3× SWE-class ratio, or if Rubin volume slips past the Q3 prints, the Catalyst read weakens. Mental-model trigger: [G-7] ROIIC, where per-GPU throughput uplift ≠ per-$ uplift while the Rubin rack sits at ~2× the GB300 (Insight #6). Flag for `/sync` only. No conviction or status change.

## Source Excerpts
> "The 4.8x is a ceiling on one workload, not a general speed-up." — MIXED, 5 Oct 2026 (the CoreWeave chart shows it is a mid-curve point instead; see Summary)

> "Nvidia gives no price for a Vera Rubin NVL72 rack, no count of how many CoreWeave has installed, and no general availability date beyond the announcement itself. There is no independent benchmark, no power figure and no comparison at matched cost rather than matched rack." — MIXED

> "CoreWeave's NVIDIA V100 GPUs are still running customer workloads nearly a decade after Volta launched, even as CoreWeave brings Vera Rubin NVL72 into production. That's the strength of the NVIDIA platform: infrastructure that keeps earning for years, and the flexibility to put the right GPU on the right workload." — Ian Buck, Nvidia, 30 Sep 2026

> "Agentic coding is a complex workload: long contexts, high concurrency and token volumes where cost per token decides what we can ship." — Silas Alberti, Cognition, via Nvidia blog

> "With hundreds of NVIDIA Rubin GPUs deployed across multiple regions, CoreWeave has started onboarding customer workloads in production, including Cognition." — CoreWeave blog, 30 Sep 2026

> "For inference, NVIDIA Vera Rubin NVL72 delivers up to 4.8x the total token throughput per GPU of NVIDIA GB200 NVL72 at matched interactivity." — CoreWeave blog

> "On Terminal-Bench, CoreWeave saw a 1.7x performance gain on Vera CPU across all passing tasks." — Nvidia blog

Prior coverage of the same 30 Sep event: [[Research/2026-10-01 - NVDA NBIS - CoreWeave Vera Rubin Cognition Production - news]] (DCD + Business Wire). This note adds the interactivity curve, the installed-base wording, the Vera CPU measured deltas, the Buck V100 useful-life claim and MIXED's omissions audit. It does not re-file the production-customer event.

Also reported by: [Nvidia blog](https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/) · [CoreWeave blog](https://www.coreweave.com/blog/cognition-becomes-first-customer-for-nvidia-vera-rubin-nvl72-on-coreweave-cloud) · [StorageReview](https://www.storagereview.com/news/coreweave-vera-rubin-nvl72-production-cognition-4-8x-vera-cpu-forge)
