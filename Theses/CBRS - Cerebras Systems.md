---
publish: true
date: 2026-07-09
tags: [thesis, semiconductors, ai-compute, CBRS]
status: active
conviction: low
sector: Compute & AI Compute Accelerators
ticker: CBRS
source: Cerebras Systems S-1 / IPO prospectus (Apr–May 2026); Q1 2026 results (23 Jun 2026); web research 2026-07-09
key_metrics_last_refreshed: 2026-12-31
quartr_id: 22515
---

# CBRS - Cerebras Systems

## Summary

Cerebras’ Q3 core gross margin reached 41%, but its definition excludes data-centre pass-through costs and revenue, customer warrant amortisation and stock compensation. The 750MW OpenAI commitment makes the demand case more credible while concentrating the return in delivery to one buyer; the investable question at $96.19 is how much gross profit each accepted MW leaves once sites and financing are paid for. [Primary disclosure](https://investors.cerebras.ai/news-releases/news-release-details/cerebras-systems-delivers-record-revenue-third-quarter-2026)

### Earlier underwriting and dated assumptions


Cerebras is a leveraged, binary bet on one proposition: that the reasoning/agentic era shifts AI value from training FLOPS to decode speed, and that its wafer-scale, SRAM-only architecture is the structurally correct, and, after Nvidia absorbed Groq, the last independent, way to win the fast-inference tier. This is not an "Nvidia-killer" thesis, and Cerebras is not one. The non-consensus angle is that the market lumps CBRS with the dead-challenger pile (Graphcore/Nervana/Habana/SambaNova) and caps it at "<1% share forever," while the competitive field just thinned and the architecture's core liability (SRAM capital inefficiency) is precisely what makes it the latency leader where value is migrating. Against that sits a genuinely ugly cap table of risks: 86% of 2025 revenue from two Abu Dhabi entities, a $24.6B backlog that is ~85% a single customer (OpenAI) backend-loaded to 2028+, no ecosystem moat, cash losses, a 75x R&D disadvantage to Nvidia, and ~33x EV/sales (~35x trailing sales) with the mid-November 2026 lockup cliff now behind it. This is a barbell-convex, venture-stage position in public-market clothing, sized small or not at all; it is not a compounder. SuperNova / CS-4 (August 2026) is a same-silicon clock-and-rack refresh that can double token revenue at similar hardware spend while leaving the 44GB SRAM-capacity wall intact — a manufacturability print, not a WSE-4 capital-efficiency print. Conviction starts **low**.

## Key Non-consensus Insights

**1. The competitive field just cleared, and the market is still pricing CBRS as one of many interchangeable failed challengers.** Nvidia's ~$20B Groq licensing/acquihire (Dec 2025) did two things simultaneously: it validated the thesis (Nvidia paid $20B and cancelled its own Rubin CPX to admit GPUs are architecturally wrong for memory-bandwidth-bound decode) and it removed the single most credible independent fast-inference competitor. That leaves Cerebras as effectively the last merchant pure-play on ultra-low-latency, large-model inference. Consensus caps the whole specialist cohort at <1% share; the variant perception is that a thinned field plus a $20B validation event is not the same setup as 2023. Hold this as a hypothesis, not a verdict. The same event hands Nvidia an SRAM-first LPU (Groq 3: ~150 TB/s, ~35x Blackwell decode efficiency) inside its own platform, so "fastest inference" now has a Nvidia-owned occupant. Per the Value-Layer-Monopoly lens, a performance edge is not a controlled standard; scarcity value ≠ durable monopoly.

**2. "86% UAE concentration" is a lagging snapshot of a business mid-transition, and the transition is the thesis.** The bear headline (MBZUAI 62% + G42 24% of 2025 revenue; MBZUAI ~78% of accounts receivable) describes the 'hardware-to-Abu-Dhabi' era funded by G42's ~$640M of prepayments. The $24.6B RPO (OpenAI-dominated, with AWS/Meta/Mistral/Perplexity/Mayo Clinic layered on) describes the 'tokens-to-the-world' cloud utility Cerebras is trying to become. Reported concentration and backlog composition point in opposite directions; the note is either a fast-inference cloud business or a bespoke supercomputer vendor to one sovereign, and which one depends entirely on RPO conversion. The market struggles to price this precisely because only 15% of the backlog lands inside 24 months: the proof is deferred to 2028+.

**3. Wafer-scale's SRAM-only design, long dismissed as too capital-inefficient, is the architecturally correct bet for the decode bottleneck the reasoning era creates.** In test-time-compute and multi-agent workloads, value shifts from one-shot training to sustained fast token generation, where the binding constraint is memory bandwidth, not FLOPS. WSE-3 runs ~21 PB/s of on-wafer SRAM bandwidth vs. an H100's ~3 TB/s HBM (~7,000x), delivering ~2,100–3,000 tokens/sec on Llama-3.3-70B / gpt-oss-120B (2–6x Groq, ~10–20x GPU). The very SRAM-only choice that makes wafer-scale wasteful for small models or training makes it the latency leader exactly where the industry's value is migrating. Via the Automation/AI-readiness lens (Lens B, compute vendor): Cerebras sells the picks-and-shovels speed that agentic automation increasingly needs, but it owns no context/ontology/execution-path layer, so the edge is raw speed, which better-capitalized rivals can replicate.

**4. OpenAI is simultaneously Cerebras's largest customer, its lender, a ~10% warrant-holder, and Nvidia's largest equity investee: CBRS is partly a financing vehicle for OpenAI's compute diversification.** The >$20B / 750MW commitment (plus options on ~1.25GW more through 2030), a $1B secured loan at 6%, and ~10% warrants make OpenAI less an arm's-length customer than a strategic sponsor hedging its Nvidia dependence. This de-risks demand (a named frontier lab is funding the capacity) but it hands one powerful counterparty, which has publicly discussed building its own inference silicon and which holds Cerebras's debt plus MRA exclusivity clauses, decisive leverage over the equity's single most important value driver.

**5. The CFIUS-forced restructuring converted Cerebras's founding advantage (Gulf sovereign capital) into a standing structural liability.** Cerebras had to withdraw its first IPO attempt after CFIUS scrutinized G42's historical Huawei/China ties; it restructured G42's stake to non-voting and reconstituted the board with former U.S. intelligence officials. The same Abu Dhabi relationship that seeded the company, and still supplies 86% of revenue, is now a geopolitical single point of failure with no company-level mitigant: any tightening of U.S. export policy toward Gulf sovereign-AI programs could impair the majority of revenue overnight.

## Outstanding Questions

**1. Is the $24.6B backlog revenue or optionality?** Is the OpenAI RPO take-or-pay or capacity-contingent, and what are the off-ramps? Only 15% recognizes inside 24 months: what milestones gate the ~85% sitting in 2028+? *Answered by: OpenAI recognition prints across FY26–27; MRA terms in the first 10-K.* *Partly answered 2026-11-15, in the bears' favour:* full deployment of the initial OpenAI cloud capacity slipped from early to mid-2027 (Q4 cloud revenue flat q/q); customers can cancel capacity allocations if delivery delays exceed 90 days; Morgan Stanley estimates delay-related penalty credits cut RPO by a net $600–900M [1×: 456X citing MS] ([[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]]). The backlog is capacity-contingent with off-ramps, not pure take-or-pay.

**2. Are the UAE contracts arm's-length or sovereign-financing arrangements, and do they collect?** MBZUAI is ~78% of AR. What is realized cash-from-customers vs. revenue recognized, and the DSO trend? *Answered by: cash-collection cadence, related-party footnotes.*

**3. Do the unit economics support the valuation?** Cloud gross margin swung 68%→16%→21% across 2025 quarters (buildout ahead of demand); can it hold above ~35%, and does hardware's 43% survive pass-through dilution? What is the steady-state operating model that reaches profitability? *Answered by: cloud-GM trajectory over the next 3–4 prints.*

**4. Does WSE-4 fix wafer-scale's capital-efficiency problem?** WSE-4 (late-2026/2027, likely 3D-stacked SRAM on TSMC N3) needs to restore single-device model fit and improve $/token, or the SRAM-only economics stay confined to the largest models. *Answered by: WSE-4 launch specs + disclosed token economics.* SuperNova / CS-4 (19 August 2026) is **not** that answer: it is a fourth-generation rack around the same third-generation 5nm WSE-3 — 2× clock from power and cooling, 44GB SRAM/wafer unchanged, I/O 1.2→2.4 Tb/s, switched latency 5→3µs, three backpacks, ~2× tok/s/user at similar BOM-per-wafer. IA scores clock-double as a parametric-yield / shmoo print (catastrophic yield already 100%); the 20% compound-yield model is **not updated**; 60%+ hardware GM unanswered. Capacity liability intact; papered over by heterogeneous disagg (AWS Trainium/EFA, AMD, HBM XPUs) — layer-renter, not a qualification-gate. Q4 remains open. Per [[Research/2026-08-19 - CBRS NVDA - SemiAnalysis Cerebras CS-4 - deep-dive]] and [[Research/2026-08-19 - CBRS NVDA VICR - Irrational Cerebras Supernova - news]].

**5. What stops Nvidia or AWS from foreclosing "fast decode"?** Nvidia (Rubin + Groq LPU) and AWS (Trainium prefill + its own decode) both target the niche. AWS is both a Bedrock partner and a Trainium competitor: beachhead or Trojan horse? *Answered by: Rubin-Groq decode benchmarks vs. CS-3 on mainstream open models; AWS decode roadmap.*

**6. Can Cerebras secure TSMC capacity?** Wafer-scale 5nm is bought per-order with no long-term agreement and no fallback foundry, while Nvidia has ~60% of CoWoS booked and Apple/Nvidia sit ahead in the N3/N2 queue. A two-quarter delay directly misses backlog milestones. *Answered by: any TSMC LTA announcement; delivery-milestone slippage.*

**7. When are the internal-control weaknesses remediated?** Two disclosed material weaknesses (revenue recognition, inventory costing, data-center assets, ITGC), and EGC status defers SOX 404(b) auditor attestation up to 5 years. What is the restatement risk in the interim? *Answered by: remediation disclosure in 10-K/10-Q.*

## Business Model & Product Description

Cerebras monetizes wafer-scale AI compute through two lines:

| Segment | 2025 revenue | % of total | YoY growth | 2025 gross margin |
|---|---:|---:|---:|---:|
| **Hardware** (CS-3 systems + CSoft software) | ~$358M | 70% | +69% | 43% |
| **Cloud & Services** (Cerebras Inference / Cloud, support) | ~$152M | 30% | +94% | 30% (volatile) |
| **Total** | **$510M** | 100% | **+76%** | **39%** |

**The product is a low-batch decode appliance, not a universal GPU replacement.** Cerebras is to Nvidia what a monolithic Formula-1 engine is to a fleet of wired-together cars: it turns an entire 300mm wafer into one processor, removing chip-to-chip data movement and putting extreme-bandwidth SRAM beside compute. That configuration maximizes responsiveness when one user is waiting for sequential output tokens; it sacrifices memory density, workload flexibility and high-batch fleet economics.

**WSE-3 / CS-3 configuration.** TSMC 5nm; 46,225 mm²; 4 trillion transistors; 900,000 AI cores; 125 PFLOPS FP16; 44GB on-chip SRAM at 21 PB/s; 214 Pb/s on-wafer fabric; 15U CS-3 system drawing ~23kW with proprietary water cooling. External MemoryX holds up to ~1.5PB of weights and streams layers across the wafer, allowing models larger than the 44GB SRAM pool to run without turning every inter-chip hop into the bottleneck.

### Where WSE has the best price-performance

**The winning workload signature is low batch, long autoregressive output, high value per second, stable model weights and sustained utilization.** “Cheapest token” and “cheapest completed task” produce opposite answers. Independent same-model measurements make the distinction explicit:

| gpt-oss-120b (high), 10k-token prompt / 500-token answer | Blended price / 1M tokens | Output speed | End-to-end response |
|---|---:|---:|---:|
| **Cerebras** | **$0.39** | **1,861 tok/s** | **1.94s** |
| CoreWeave | $0.05 | 67 tok/s | 38.89s |
| Google Vertex | $0.12 | 422 tok/s | 6.32s |
| Groq | $0.14 | 479 tok/s | 5.92s |
| SambaNova | $0.26 | 692 tok/s | 4.64s |

**Cerebras charges 7.8× CoreWeave’s blended token price but generates output 27.8× faster and finishes this standardized response 20.0× faster.** At posted input/output rates, the 10k-input/500-output request costs ~$0.003875 on Cerebras versus ~$0.000470 on CoreWeave; the **$0.003405 premium buys 36.95 seconds, equivalent to only ~$0.33 per hour of user waiting time saved**. That is compelling for a developer, analyst or customer waiting on an answer and uneconomic for an unattended batch job whose completion time has no value. Evidence and derivation: [[Research/2026-07-13 - CBRS - WSE Workload Price-Performance Deep Dive]].

| AI use case | WSE price-performance | Why the mapping works | Binding caveat |
|---|---|---|---|
| **Interactive coding, editing, debugging and codebase search** | **Highest** | Long sequential code output plus tight human feedback loops monetize every second saved. OpenAI’s Codex-Spark and Cognition’s SWE-1.6 validate >~1,000 tok/s as a product feature, not a lab benchmark. | Smaller/faster models must retain frontier coding quality; autonomous hours-long jobs value cheap tokens more than interactivity. |
| **Model-bound research, reasoning and serial agent loops** | **High** | Plan→generate→inspect→revise chains cannot batch across dependent steps; faster decode compounds across calls. AlphaSense uses the latency budget to search more documents and run more tool-enabled work while the analyst remains in flow. | Browser, database, CPU and tool latency can dominate. WSE does not accelerate those stages. |
| **Interactive multimodal document, screenshot, chart and computer-use agents** | **High, emerging** | Gemma 4 31B on Cerebras delivered ~1,974 tok/s and a 1.73s standardized response versus CoreWeave’s 39 tok/s and 57.78s; rapid visual observe→reason→act loops fit low-batch decode. | Cerebras costs $1.04/M blended versus CoreWeave’s $0.12/M and exposes 131k context versus 262k on several GPU services. Bulk document extraction remains a GPU job. |
| **Real-time voice, contact-centre and digital-human dialogue** | **High for the LLM stage** | Turn-taking penalizes dead air; low-batch token generation fits a sub-second conversational budget and high-value calls monetize latency. | The public service has no audio model: speech recognition, synthesis and network latency remain external bottlenecks. |
| **Dedicated latency tier for 100B–1T-parameter reasoning models** | **High** | On-wafer communication and MemoryX reduce scale-out latency; Kimi K2.6 approached 1,000 tok/s at 1T parameters. This supports premium “instant” tiers beside cheaper GPU capacity. | The independent xPU study puts CS-3, H100 and MI300 on the batch-1 Pareto frontier for Llama-405B depending on sequence/model configuration. Cerebras is not universally cheapest. |
| **Best-of-N, self-critique and test-time-compute within a fixed deadline** | **Conditional high** | More serial samples or reasoning tokens fit inside the same wall-clock budget, raising result quality where errors are expensive. | The token-price premium rises with every sample; the use case needs high value per correct answer. |
| **Sparse foundation-model pre-training / specialist fine-tuning** | **Conditional** | Weight Streaming decouples model memory from compute; WSE natively skips unstructured zeros, a pattern GPUs struggle to monetize. This can reduce time-to-model for very large or deliberately sparse networks. | Cerebras’ up-to-8× sparse-training result is vendor evidence; no current standardized $/trained-quality comparison offsets compiler, migration and utilization costs. |
| **Scientific-AI kernels with local communication or irregular sparsity** | **Niche** | Genomics, PDE/stencil, graph and physics workloads can exploit the wafer mesh, SRAM and fine-grained sparsity when data reuse stays on-wafer. | Requires CSL/compiler work and specialist kernels; programmability cost can erase raw hardware gains. |
| **High-batch offline generation, embeddings, classification, ranking and ETL** | **Poor** | These workloads monetize throughput/$, batching and ecosystem breadth, not single-user latency. | The independent xPU study finds Cerebras leaves the energy-latency Pareto frontier as batch size rises; H100, MI300, TPU and SambaNova become preferable. |
| **Long-input / short-output RAG, summarization and prompt ingestion** | **Poor to mixed** | Prefill is compute-bound and parallel; little sequential output exists to amortize the WSE premium. | AWS itself assigns Trainium3 to prefill and CS-3 to decode, exposing the economically optimal split. |
| **Sporadic on-prem workloads, edge AI and frequently changing model portfolios** | **Poor** | A 15U/23kW wafer appliance needs constant demand and a narrow set of compiled models. | CS-3 idles at ~80% of TDP and reaches energy/token parity with a 32-H100 cluster only around a 34% duty cycle; the public API currently exposes just three models, all capped at 131,072 context. |

**End-to-end latency is the falsifier.** If decode is a share \(s\) of workflow latency and WSE accelerates decode by \(k\), total speedup is \(1/[(1-s)+s/k]\). Using the measured 27.8× Cerebras/CoreWeave output-speed ratio, a 90%-decode workflow accelerates **7.6×**; a 50%-decode workflow only **1.9×**; a 10%-decode workflow **1.1×**. The same hardware can therefore be dominant for an IDE completion and irrelevant for an agent waiting on web searches.

> [!question] 2026-07-13 → Addressed 2026-07-13
> **Prompt:** *Does WSE work with GPUs or other ASIC based accelerators alongside it. Does the economics change if the WSE needs to spend compute bandwith across ethernet or PCIe or NVLink to communicate across different types of processors to split a single AI workload across multiple compute engines.*
>
> **Response:** WSE can coexist with GPUs or ASICs at request or prefill/decode boundaries; AWS’s announced design transfers one KV cache from Trainium3 to CS-3 over EFA, while no disclosed PCIe/NVLink peer path supports fine-grained tensor splitting. A one-time handoff can pay on long decode, but repeated off-wafer traffic or long-context/short-output workloads erase the wafer-speed advantage. §Business Model & Product Description → Heterogeneous accelerator compatibility and interconnect economics.

### Heterogeneous accelerator compatibility and interconnect economics

**WSE works alongside GPUs and ASICs when the workload boundary is coarse, not as a conventional peer accelerator.** CS-3 is a rack-scale system with standards-based Ethernet I/O, not a PCIe card. AWS has announced Trainium3 prefill → one-time KV-cache transfer over Elastic Fabric Adapter (EFA) → CS-3 decode; no public deployment exposes WSE as a GPU-direct PCIe or Nvidia NVLink peer.

| Topology | What crosses the boundary | Price-performance read |
|---|---|---|
| **Request-level routing** | Prompt and final response only; each request stays on one engine | **Best.** Route latency-sensitive work to WSE and bulk work to GPUs/ASICs without moving model state mid-request. |
| **Disaggregated prefill/decode** | One KV cache per request, plus control metadata | **Viable when decode is long.** The cheaper ASIC performs parallel prefill; WSE monetizes serial decode. |
| **Fine-grained layer/tensor/token split** | Activations and synchronization repeatedly cross engines | **Structurally poor; no disclosed production support.** Network latency and serialization recur inside the critical path. |
| **Native WSE scale-out** | Cerebras-optimized weight/gradient traffic over SwarmX; local work remains on-wafer | **Preferred for models spanning wafers, but homogeneous.** SwarmX is not a general GPU/WSE coherence fabric. |

**The bandwidth asymmetry makes granularity decisive.** WSE-3 exposes 21 PB/s of on-chip SRAM bandwidth while a CS-3 exposes up to 1.2 Tb/s of system I/O, about **140,000× less bandwidth after converting bits to bytes**. This does not prevent networking; it means the handoff must be infrequent enough that the wafer computes for far longer than it waits.

An illustrative BF16 Llama-3.1-70B KV cache is 320 KiB per prompt token (`2 × 80 layers × 8 KV heads × 128 dimensions × 2 bytes`):

| Prompt length | KV payload | 100 Gb/s lower bound | 400 Gb/s lower bound | 1.2 Tb/s port-limit lower bound |
|---:|---:|---:|---:|---:|
| 10k tokens | ~3.05 GiB | ~0.26s | ~0.066s | ~0.022s |
| 128k tokens | ~39.1 GiB | ~3.36s | ~0.84s | ~0.28s |

These are serialization floors before protocol, copies, queueing and congestion; quantization, GQA/MLA and KV compression can shrink them. Against the measured **36.95s** Cerebras decode-time saving on the prior 10k-input/500-output benchmark, a 0.07–0.26s handoff is immaterial. For a 128k prompt with a short answer, 0.84–3.36s can dominate time-to-first-token and reverse the result.

The hybrid design wins only when:

`T_prefill,other + T_KV-transfer + T_decode,WSE + T_queue < min(T_full,WSE, T_full,other)`

The cost test adds duplicated model-weight residency, network/EFA capacity, orchestration, two fragmented utilization pools and integration amortization. **Long-output reasoning/coding is the positive case; long-context/short-output RAG is the negative case.** Request-level routing is the lowest-risk architecture until AWS publishes production latency, utilization and unit economics. AWS’s control of EFA, routing and Bedrock also makes the interface owner, not Cerebras, the party best placed to swap decode vendors. Evidence and derivation: [[Research/2026-07-13 - CBRS - WSE Interconnect and Software Migration Economics - deep-dive]].

**Utilization is the second falsifier.** An ISPASS 2026 comparison across eight accelerator families found Cerebras Pareto-optimal at low batch for prefill and decode, with the advantage persisting to larger batches in decode than prefill; it falls off as throughput-oriented batch size rises. CS-3 consumes 100% of TDP during both prefill and decode and ~80% at idle, so hosted aggregation or a single high-volume model is structurally better than a lightly used enterprise appliance. The current public catalog (gpt-oss-120b, Gemma 4 31B and preview GLM-4.7) also means model availability can dominate chip speed.

**Revenue recognition nuance.** The OpenAI deal recognizes 15% in the first 24 months, 43% in months 25–48, and the balance after. Reported revenue will lag the headline backlog; near-term prints can understate a successful ramp or overstate economics if capacity is built before utilization.

## Industry Context

**I/O topology confidence (IA, Sep 2026):** Post–Hot Chips, IA raises confidence that Cerebras I/O is a parallel NoC extension on the same doubled clock domain (est. ~200→~400 MHz on CS-3), but shoreline I/O density (~0.0056 Tbps/mm vs ≥1 Tbps/mm SerDes) still requires remediation via SkyeChip custom interface IP — architecture clarity up, packaging/serialize path still open. [1×: Irrational Analysis] *(propagated 2026-09-17)*

Cerebras sits at the **merchant AI-accelerator layer**, one rung above TSMC (fabrication: it rents wafer-scale 5nm with no LTA and no fallback foundry) and against Nvidia (~75% share), AMD (5–8%), hyperscaler ASICs (Google TPU v7, AWS Trainium 3, Meta MTIA, Microsoft Maia), and inference specialists (Groq (now Nvidia), SambaNova, d-Matrix, Etched). Per the vault sector note, Cerebras + all sub-scale specialists together are **<1% of merchant accelerator revenue**, "structurally capped by CUDA ecosystem + hyperscaler ASIC preference."

**The chosen battleground is fast inference / decode**, precisely the sector's open question #4: *does SRAM-first inference silicon fragment the inference market faster than Nvidia's segmentation framing assumes?* The pivotal 2026 datapoint is Nvidia's ~$20B Groq licensing/acquihire (Dec 2025), which both validated wafer-scale-style SRAM-first decode and installed a Nvidia-owned occupant in the niche.

> [!question] 2026-07-13 → Addressed 2026-07-13
> **Prompt:** *How does actual orchestration of the WSE work in practice given it is such a unique hardware design. How much upfront cost is needed to adapt an AI model and existing software stack to get the hardware to be useful. How does this change the economics of deployment.*
>
> **Response:** The application sees an API or PyTorch job while Cerebras’ compiler maps the graph to WSE; migration burden ranges from low for a hosted supported model to high for a novel architecture or custom operator, and Cerebras discloses no typical dollar or elapsed-time figure. Fixed port and qualification cost disappears only at large stable volume; on-prem deployment adds utilization and operations risk. §Industry Context → Orchestration and software migration economics.

### Orchestration and software migration economics

**Developers do not manually schedule 900,000 WSE cores.** CSoft extracts the PyTorch graph, the Cerebras compiler places and routes operations across the wafer, and the runtime coordinates WSE execution with MemoryX weight storage and SwarmX scale-out. The application-facing surface is conventional: an OpenAI-compatible hosted API, a dedicated endpoint/management API, or a PyTorch training job, but the compiler and supported-model boundary remain proprietary.

| Deployment path | Upfront work | Economic consequence |
|---|---|---|
| **Public hosted API, supported model** | Replace endpoint/model ID; revalidate prompts, tool calling, outputs and quality | **Low hardware-specific cost.** Cerebras absorbs compilation and fleet operations, but the customer accepts a narrow catalog and provider pricing. |
| **Dedicated endpoint, supported architecture/custom weights** | Upload weights from S3, select a supported architecture, qualify accuracy/quantization and provision reserved capacity | **Low–medium.** Weight portability is easier than architecture portability; commitment and validation replace chip-level engineering. |
| **On-prem or Model Zoo training/fine-tuning** | Adapt/validate PyTorch model, data loader and YAML configuration; convert checkpoints; compile against supported operations; integrate scheduler, storage and monitoring | **Medium–high.** The customer owns porting, release qualification, cluster operations and utilization. |
| **Novel architecture, unsupported operator or scientific kernel** | Implement/replace operators, reshape the model or write specialist Cerebras code; recompile and benchmark every material configuration | **Highest.** Raw speed must amortize scarce compiler engineering and model-churn risk. |

Cerebras’ own documentation calls a Model Zoo derivative “straightforward” and a new model plus custom preprocessing “moderately complex,” but publishes **no representative engineer-month, dollar cost or time-to-production**. Dedicated endpoints accept custom weights only within supported model architectures; they are not a drop-in destination for arbitrary CUDA kernels. An independent eight-accelerator study found compilation on novel stacks can be up to 5,000× GPU compilation time in tested cases, an upper-bound warning, not a Cerebras median.

The fixed-cost penalty is (F/N) per request. Using the earlier **$0.003405** WSE-vs-CoreWeave token premium as the recurring benchmark, an **illustrative, not observed, $250,000** port and qualification program adds:

| Lifetime requests | Fixed cost per request | Relative to $0.003405 token premium |
|---:|---:|---:|
| 1 million | $0.2500 | 73× |
| 100 million | $0.0025 | 0.73× |
| 1 billion | $0.00025 | 0.07× |

**The product is economically easiest to adopt as a hosted latency tier serving a stable, high-volume model.** It is hardest to justify as a lightly used on-prem box or a fast-changing custom-model fleet: porting recurs, the 80%-of-TDP idle draw persists, and unsupported operations can turn a silicon advantage into an engineering queue. Hosted delivery removes most customer integration burden but strengthens the layer-renter bear case because Cerebras, AWS or another orchestrator owns model qualification and routing while the application can switch providers. Evidence: [[Research/2026-07-13 - CBRS - WSE Interconnect and Software Migration Economics - deep-dive]].

**Value-chain leverage** sits with TSMC (sole wafer-scale foundry; Cerebras has no alternative) and Nvidia (ecosystem + $18B R&D + capital-channel alignment). Cerebras has leverage only over the narrow "fastest large-model inference" niche, and only until a better-capitalized player replicates it. The uncomfortable tell: frontier inference is already fragmenting away from merchant GPUs. The two best 2026 models (Claude 4.5 Opus, Gemini 3) run majority inference on TPU/Trainium, but the beneficiaries so far are **captive hyperscaler ASICs, not merchant startups**. The fragmentation thesis is being validated; the winners named so far are not Cerebras.

## Key Metrics

**9 December review.** [CBRS price history](https://finance.yahoo.com/quote/CBRS/history/): USD 96.19 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/CBRS/financials/), twelve months to 2026-09-30: operating revenue USD 756m, operating income USD -750m (-99.3% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/CBRS/cash-flow/) was USD -1.39bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$27.2B | Down ~70% from 14 May 2026 ATH $386 (~$117 live) and ~72% from ~$95B first-day peak market cap; IPO raised ~$6B (largest semiconductor IPO on record) |
| EV/Revenue | ~33.9x | Net cash ~$700M less $1B OpenAI loan ≈ EV ≈ mkt cap; bulls anchor to backlog-conversion forwards (~10–20x on 2027–28e) |
| Revenue Growth | +75.7% YoY | Q4-25 $171M → ~$686M annualized; real, but off a tiny base |
| Gross Margin | 29.6% | HW 43% / Cloud 30%; cloud GM volatile (68%→16%→21% across 2025 qtrs) on DC buildout ahead of demand; pass-through costs dilutive |
| FCF Yield | -5.1% | R&D $243M = 48% of revenue (+54% YoY); non-GAAP net loss $76M; GAAP "net income" $238M is a non-cash forward-contract gain |

Supplemental: RPO $24.6B (≈48x FY25 revenue; 15% ≤24mo / 43% mo25–48 / 42% post-2029). Cash $701.7M (YE25). Analyst avg 12-mo PT ~$291 (range $209–$340), 10 buy / 0 sell.

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]] as a capture-premium modifier: Gate 1 passes (wafer-scale inference is a high-frequency optionality feed: decode vs GPU, WSE-4, cloud vs hardware), Gate 2 fails because the pipeline is already story-priced (~95–100x trailing sales; 10 buy / 0 sell; $24.6B OpenAI-dominated RPO in the multiple). [MC-2] S-1 (Apr 2026): Class B 20-vote shares hold ~99.2% of votes post-IPO; Feldman 13G (30 Jun 2026) 10.4M Class-A-equivalent / 9.2% economics, no IPO sale; Feb 2026 moonshot PRSUs grant 5.7M to the CEO and 3.3M to the CTO vesting on $75B / $150B / $250B market-cap hurdles (TSR-style, no EPS/ROIC/product-volume metric; Q1 2026 10-Q). Post-IPO Form 4s (25 Jun 2026) are RSU sell-to-cover, not clustered open-market buys. [MC-7] 708 employees at 31 Dec 2025 (S-1/A); five 2016 SeaMicro co-founders still in operating seats; product/founder pole well below the ~5,000 matrix ceiling. [MC-6]/[G-10] entropy and new-venture-destruction base rates are not beaten: two disclosed material weaknesses (revenue recognition, inventory, DC assets, ITGC) plus Feldman’s Dec 2007 Riverstone accounting-controls plea sit next to a $24.6B RPO recognition problem. No DEF 14A yet; Glassdoor 2023→2026 deltas and a public handbook not found. Grade conversion capacity on other models. Swing variable: first proxy pay mix and any open-market founder buys.

## Bull Case

If independently paying inference customers repeatedly choose fast decode at a premium per completed task, Cerebras can grow useful throughput with less reliance on sovereign orders. A rising services mix helps only if directly attributable site costs and financing do not absorb the incremental spread.

If the OpenAI 750MW converts on schedule with options exercised through 2030, and AWS Bedrock + Meta/Mistral/Perplexity scale, revenue compounds ~55–65% and UAE concentration falls below ~30% by 2028. Cloud gross margin stabilizes above ~40% at 70–80% utilization; R&D falls below ~25% of revenue → Nvidia-style operating leverage unlocks. WSE-4 (3D-stacked SRAM) restores single-device model fit and improves $/token, removing the capital-efficiency objection.

In that world Cerebras becomes the **default "fast tier" of the inference market** that every frontier lab and latency-critical enterprise keeps on the menu for reasoning/agentic workloads, and the last independent pure-play commands both scarcity value and strategic-M&A optionality (a Nvidia/AMD/hyperscaler/sovereign acquirer). On ~$3B of 2027–28 revenue at even 8–12x sales, the equity supports a valuation well above today's ~$50B and a credible path toward the ~$291 analyst average (vs. ~$176). Framed in Perez terms: a frenzy-phase infrastructure builder that survives the shakeout becomes foundational substrate for the deployment era.

## Bear Case

Do not capitalise pass-through construction revenue at a software multiple. Nor does 41% consolidated core gross margin prove two quarters of >35% cloud gross margin; the relevant loss is an unremunerated infrastructure commitment if the OpenAI ramp slips.

86% of revenue comes from two Abu Dhabi entities, with ~78% of AR in one (MBZUAI); a single export-control action or a G42/MBZUAI budget shift impairs the majority of revenue with no mitigant. The $24.6B backlog is ~85% one customer (OpenAI), backend-loaded to 2028+, and OpenAI has openly discussed in-house inference silicon: a backlog that is one counterparty's option, not diversification.

The business loses money on a cash basis (FCF −$393M; non-GAAP net loss $76M; the GAAP "profit" is a non-cash warrant gain), gross margin is falling (39% → lower on pass-through), and R&D at 48% of revenue is **75x smaller than Nvidia's $18B**, an unwinnable spec race if Nvidia (Rubin + Groq LPU) narrows the speed gap from ~15–20x to 2–5x. There is no ecosystem moat: no CUDA equivalent, no standard control, SRAM-only capital inefficiency. Value competes on speed alone; the Value-Layer-Monopoly lens scores this a WEAK FIT, with the true toll-collectors (TSMC below, Nvidia above) capturing the durable rent.

At ~100x trailing sales into a mid-November 2026 lockup that releases 60M+ (up to ~171M) shares against a ~33M float, the stock is priced for flawless execution atop a structural supply cliff. The base rate for merchant AI-silicon challengers reaching durable scale against Nvidia is ~zero. If OpenAI revenue disappoints for 2–3 quarters or the stock breaks below $150 into the lockup, the reflexive funding advantage (high stock → cheap capital → build capacity → win deals) inverts.

## Catalysts

Bridge OpenAI-recognised compute revenue, reimbursements, warrant amortisation and capacity accepted across the next two reports; track the geographic concentration of end customers separately.

### Earlier catalyst calendar (past dates retained as forecast history)

- **Q2 2026 earnings (~late Aug / Sep 2026)**: first read on OpenAI ramp, cloud-margin trajectory, and UAE mix (moves both directions).
- **Lockup expirations**: ~2 trading days after Q3 (Sep-30) results, plus a hard 180-day cliff ~mid-Nov 2026 releasing 60M+ (to ~171M) shares vs. ~33M float (supply overhang; negative).
- **AWS Bedrock service GA (H2 2026)**: CS-3 decode + Trainium prefill availability (positive on adoption; negative if it reveals API-layer commoditization).
- **WSE-4 launch (late 2026 / early 2027)**: architecture + $/token step-change (sign depends on specs).
- **OpenAI capacity/datacenter milestones (2026–2030)**: recognition cadence vs. the 15%/24-month schedule (both directions).
- **TSMC long-term-agreement announcement (positive)** or delivery slippage (negative).
- **U.S. export-policy action toward Gulf sovereign AI**: negative tail risk on >80% of revenue.
- **H1 2027 hardware revenue / GM inflection as CS-4 reaches volume (IA's falsifiable timing)**: an inflection supports the yield-relief read; no inflection pushes margin recovery out to WSE-4 sub-wafer voltage/clock domains (both directions) [1×: IA].

## Risks

*Thesis risks (the investment case is wrong):*
- **Customer concentration / related-party**: 86% UAE, ~78% of AR in MBZUAI; export-control action or sovereign budget shift impairs the majority of revenue.
- **OpenAI backlog is optionality, not revenue**: slippage, downward renegotiation, or OpenAI in-house silicon collapses the $24.6B anchor.
  - *2026-11-15 delay mechanics quantified* ([[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]]): OpenAI cloud full deployment early → mid-2027; >90-day delay cancellation right; −$600–900M net RPO from penalty credits [1×: MS via 456X]. Hardware is improving at the same time: Q4 core revenue guide $320M midpoint (+38.6% q/q), core GM 41% → 48%, FY core $940–960M, Oracle shipments begun [1×].
- **No durable moat**: Nvidia/AWS/Google replicate fast decode; 75x R&D disadvantage; the speed edge commoditizes to a price-competitive tier.
- **Margins never inflect**: pass-through revenue inflates the top line without economics; cloud GM fails to stabilize; profitability stays out of reach.
- **TSMC single-source, no LTA**: allocation squeeze behind Apple/Nvidia in the N3/N2 queue directly misses backlog milestones.
- **Parametric yield gates hardware supply and GM, not demand**: every WSE wafer must pass at all 84 reticles with no discard or down-bin lever and no cheap pre-assembly system test, so shippable CS systems and hardware GM are set by product-level yield; CS-4's enclosure (power delivery, cooling) is the first relief valve, while finer voltage/clock domains (DVFS, decoupled clocks, PVT-tolerant cells) can only arrive with WSE-4. IA puts the hardware revenue/GM inflection at H1 2027 [1×: IA, partly the author's guesses] ([[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]).

*Position risks (thesis right, stock still falls):*
- **Lockup supply cliff (Nov 2026)** released into a stock now ~70% below its $386 peak; ~33x EV/sales is a third of the stated ~100x but still leaves little margin for a miss.
- **AI-capex frenzy unwind (Perez turning point)** de-rates all frenzy-phase infrastructure builders regardless of company execution.

*Governance risk:*
- **Two disclosed material weaknesses in internal controls** + EGC SOX-404(b) deferral (up to 5 years) → elevated restatement risk with no independent attestation during the critical early-public window.

## Conviction Triggers

The HIGH conjunction cannot be inferred from a 41% core margin; obtain the cloud-only denominator, sustained margin and qualifying customer mix. A delayed site alone is not the two-quarter recognition miss specified in LOW.

```
→ HIGH if: cumulative OpenAI-recognized revenue ≥ ~$300M by FY2027 AND UAE
  (MBZUAI + G42) concentration falls below 50% of revenue AND cloud gross margin
  holds above 35% for two consecutive quarters.

→ LOW if: OpenAI revenue recognition slips two consecutive quarters vs. the
  15%/24-month schedule, OR a restatement results from the disclosed internal-
  control weaknesses, OR Nvidia Rubin + Groq LPU demonstrates decode within ~3x
  of CS-3 on mainstream open models.

→ CLOSE if: a U.S. export-control action materially restricts MBZUAI/G42
  shipments, OR OpenAI cancels/renegotiates the 750MW commitment downward, OR
  the investment case reduces to a single-customer sovereign-hardware vendor
  (UAE > 70% of revenue with no cloud diversification by end-2027).
```

Conviction starts **low**: pre-chasm, binary-outcome, single-anchor, no identified durable moat, ~100x trailing sales. The triggers above are the falsifiable observables to re-rate against.

## Mental Models

Consulted [[Generalist - Overview]], [[Industry - Semiconductors]], [[Lens - Value Layer Monopoly]], [[Lens - Automation & AI Readiness]], [[Lens - Management and Culture]]. Recorded as hypotheses to test (per the READING PROTOCOL), not verdicts:

- **[[Industry - Semiconductors]] #10: Anchor customer concentration is a binary survival test:** FIRES hard. 86% of revenue from two UAE entities + a backlog ~85% one customer (OpenAI). Hypothesis to test: the correct frame is "what happens if this single anchor fails to renew," and the answer is existential, not "concentration to monitor." Watch UAE-mix decline and OpenAI recognition cadence.
- **#2: Qualification-gate monopoly:** DOES NOT FIRE. Cerebras has a performance edge (speed), not a qualification gate crossed by only one vendor, which is why the sector note caps the specialist cohort at <1% share. Absence of a qualification moat is the core structural weakness.
- **#13 / #17: Classification; "assuming new entrants materialize":** Cerebras is pre-chasm, binary-outcome, a venture-stage bet in public-market clothing, and it is itself the new entrant the anti-pattern warns is too easily assumed into existence. Outside-view base rate for merchant challengers displacing Nvidia at scale ≈ zero (Graphcore/Nervana/Habana/SambaNova). Hold as the anchor against the inside-view narrative.
- **[[Lens - Value Layer Monopoly]]:** Layer = ultra-fast large-model inference (decode sub-layer). Fit = **WEAK**. No near-zero-marginal-cost (each wafer carries real cost), no interface/standard control, no proprietary data loop. It is a **layer-renter** (pays rent to TSMC below; contests Nvidia above). AI overlay = infrastructure (moat-widening for the winner), but Cerebras is a challenger, not the toll-collector; TSMC and Nvidia are the toll-collectors. Kill-criteria to monitor: Nvidia closes the speed gap; TSMC allocation squeeze; an open substitute reaches parity.
- **[[Lens - Automation & AI Readiness]] (Lens B: vendor/compute):** Cerebras sells the compute that runs others' automation, and fast decode is genuinely more valuable in the agentic/reasoning era, a real tailwind. But it owns no context/ontology/execution-path layer, so per the wrapper-risk logic the edge is raw speed, replicable by the better-capitalized. Weak-to-moderate fit; a conviction modifier, not a thesis.
- **[[Generalist - Overview]]: Perez surge / base rates / barbell:** Cerebras is a frenzy-phase infrastructure builder, the archetype that either becomes foundational substrate or "goes bust funding it." Base rates on sustained >20% growth and on challenger survival argue for humility. Position-sizing frame: a barbell convex bet (downside bounded to position size, multiple-bagger optionality), NOT a core compounder; sizing must reflect that. [MC-6]/[G-10] adversary on any founder-halo read: merchant AI-silicon challengers convert new optionalities into durable ROIIC at a ~zero base rate; dual-class plus market-cap PRSUs do not beat that rate, and two ICFR weaknesses plus the 2007 Riverstone plea are the dated entropy evidence.
- Management & Culture [MC-1] · optionality gates: Gate 1 passes (WSE/inference feed); Gate 2 fails at ~95–100x trailing / 10 buy 0 sell: OpenAI RPO already in the multiple, lens inert as capture-premium modifier.
- Management & Culture [MC-2] · founder vote vs TSR PRSUs: Class B ~99.2% vote (S-1 Apr 2026); Feldman 13G 9.2% economics (30 Jun 2026), no IPO sale; Feb 2026 5.7M/3.3M PRSUs on $75B/$150B/$250B market-cap hurdles, not EPS/ROIC/volume; Form 4s sell-to-cover only.
- Management & Culture [MC-7] · org form: 708 employees 31 Dec 2025 (S-1/A); five 2016 co-founders still operate; product/founder pole below the ~5,000 matrix ceiling.
- **[[Industry - Semiconductors]] #8: Architecture transition remaps the bottleneck:** FIRES at the decode boundary. Hypothesis to test: WSE earns its cost as a low-batch, high-utilization decode tier while cheaper parallel silicon handles prefill and batch; AWS’s Trainium3/CS-3 split is the commercial proof. It fails if GPU batching, KV compression or another SRAM accelerator closes the latency gap without the 7.8× token premium.
- **[[Generalist - Overview]] [G-14]: Jevons / latent demand:** FIRES conditionally on latency elasticity, not token elasticity. Sub-$0.01 requests can justify a premium when they remove human waiting and enable more reasoning loops; unattended workloads do not. Track whether faster inference raises useful completed tasks per user rather than merely token volume.
- **Evidence update (2026-07-09 batch-3 pass, same-day web sweep):** two corrections and a scoreboard. (1) Insight #1 ("field just cleared / last independent") is REFUTED at the margin: SambaNova first-closed a $1B Series F at $11B valuation on **Jul 8** (5 months after its Series E; Intel acquisition talks died); a second funded independent inference pure-play exists. (2) The binding constraint moved off the thesis map. Management: "demand is not the constraint, supply is not the constraint, **the constraint is data centers**"; Q2 GM guided down to 36–38% (from 46.5%) on 10–15pp of third-party-DC rental drag; a failure mode (buildout execution Q3'26–Q4'27) the thesis doesn't enumerate, while partially defusing the TSMC-allocation risk (#6). Also: OpenAI's Jalapeño (Jun 24, Broadcom-built, end-2026 deployment) converts the in-house-silicon risk from speculation to shipping hardware. Scoreboard: HIGH 0/3 (UAE mix 86%→74% improving; cloud GM 53% = one of two quarters; OpenAI rev $16.9M of $300M bar), LOW 0/3 (Rubin+Groq 35x/MW claim is the closest, resolves 2H26), CLOSE 0/3 (RPO grew to $25.0B). Cash-fragility bear leg weakened (~$8B+ post-IPO liquidity vs thesis's $701.7M figure; update Key Metrics); reflexivity line: July low $160.81 sits ~7% above the thesis's <$150 lockup-inversion marker, with 60M+ shares unlocking around the ~Sep Q2 print, earlier than the mid-Nov framing.
- **[[Industry - Semiconductors]] #8 · bottleneck remap, supply side (2026-10-06):** FIRES. Hypothesis to test: wafer-scale removes the chip-to-chip interconnect bottleneck but relocates the binding constraint to whole-wafer parametric yield and system-level test (84 reticles, none of the discard / down-bin / pre-assembly-test levers), so hardware GM and unit supply are yield-gated rather than demand-gated. This sits in tension with the 2026-07-09 management line "supply is not the constraint" recorded above. Falsifier: hardware GM inflects in H1 2027 once CS-4 is in volume. Single-source (IA), partly speculative (per [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]).

## Related Research

- Sector: [[Sectors/Compute & AI Compute Accelerators]]
- Competitive-tension theses (graph-primer peers): [[Theses/NVDA - Nvidia]] (the incumbent it challenges), [[Theses/AMD - Advanced Micro Devices]], [[Theses/TSM - Taiwan Semiconductor]] (sole foundry dependency), [[Theses/AVGO - Broadcom]] (custom-ASIC inference), [[Theses/CRWV - CoreWeave]], [[Theses/NBIS - Nebius Group]], [[Theses/ARM - Arm Holdings]]
- Research: [[Research/2026-04-23 - NVDA - Stress Test]], [[Research/2025-06-09 - CRWV - CoreWeave Deep Dive]], [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]], [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]]
- WSE workload economics: [[Research/2026-07-13 - CBRS - WSE Workload Price-Performance Deep Dive]]
- WSE deployment economics: [[Research/2026-07-13 - CBRS - WSE Interconnect and Software Migration Economics - deep-dive]]
- Macro: [[AI Bubble Risk and Semiconductor Valuations]], [[Macro & Technology/Sustainability of AI Capex]]: dates and mechanizes the "AI-capex frenzy unwind" position risk (2028-29 digestion vs. race-to-financing-ceiling); its enterprise-adoption gating (agentic AI <10% of functions, org-readiness on a decade clock) is a demand-side check on the pace of the reasoning-era value shift the CBRS thesis bets on
- [[Research/2026-08-09 - CBRS WOLF HBF AAOI TSEM IA Weekly Mashup - deep-dive]]: WSE4 power/clocks; disagg rumors interrogation guide
- [[Research/2026-07-26 - QCOM NVDA MU PhotonCap Three Memory Wall Routes - deep-dive]]: Memory-wall routes; wafer-scale as bypass path
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]
- [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]
- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: first vault Q2 tape: GAAP rev $180.1M (+74%), cloud $126.0M (+281%); blended GM ~14.2% [est.] vs 35% HIGH leg (adverse touch); >600 MW live+contracted by YE27; Cognition/Lovable
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Atreides 3.11M Class A on the 13F is <30% of a 10.54M / 10.7%-of-SO 13G; AUM $5.0B→$14.3B is listing-visibility of private CBRS/SPCX, not a Q2 buy ticket
- [[Research/2026-08-19 - CBRS NVDA - SemiAnalysis Cerebras CS-4 - deep-dive]]: CS-4 = WSE-3 rack refresh; 2× clock / 2× I/O / 44GB unchanged / ~4,000 tok/s/user
- [[Research/2026-08-19 - CBRS NVDA VICR - Irrational Cerebras Supernova - news]]: parametric-yield / shmoo print; 20% compound-yield model not updated; Vicor current-multiplier colour
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: CS-6 hybrid-bonded DRAM on SRAM wafer as capacity fix for SRAM-only decode

- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]
- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: IA bonus roast — on-wafer integrated laser + thermally biased modulators + Si/SiN waveguide loss as link-budget fantasy

- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Gimlet 100 MW Cerebras inference + CS-4 launch partner
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA parametric-yield framework; 84-reticle pass with no binning lever; CS-4 clock-double read as enclosure moving WSE-3 up the V/F curve; H1 2027 HW GM inflection timing
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct (DCD): General Compute multi-year Cerebras deployment agreement; value undisclosed

- [[Research/2026-10-08 - CBRS FORM - Damnang Cerebras Mass Production Challenges - deep-dive]] — Damnang: marketing 164×/spare-PE util ≠ shipment yield; binding metrics = post-repair wafer pass at target bin + repair/test cost/good wafer; cluster/parametric/Turbo tighten timing
- [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]] — Oracle to offer Google TPUs in OCI from 2027 ('multi-year, multi-gigawatt', unsized) plus Cerebras CS-4 and SambaNova SN50 (GPU prefill / RDU decode); first non-Google hyperscale TPU channel
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-10-28 - CBRS NVDA AMD MRVL - Irrational Culper Research vs Cerebras Neutral Engineering View - news]] — Irrational Analysis on Culper's Cerebras short: reliability physics wrong (power draw cannot yield an electromigration lifetime, so the 1.5–2.5yr figure is unsupported), economics largely right (fixed-price OpenAI contract, dummy load destroys inference COGS, 1.5–3→3–5yr useful-life change pre-IPO, manufacturability unproven); CS-4 hardware GM in ~6 months is the test [1×: Culper via IA]
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]] — Vik's: perf/W becomes the axis when power binds (Jalapeño, d-Matrix, Qualcomm, Taalas); Cerebras not named
- [[Research/2026-11-12 - MU 000660 DRAM LRCX AMAT KLAC ASML - Damnang When Will Next Generation DRAM Make Economic Sense - deep-dive]] — Damnang expert call: wafer-scale SRAM reduces, not removes, external-memory dependence; oversize models still need external memory and cross-system links [1×: Damnang]
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]] — Semi Doped Daily 13 Nov: DOJ probes incl. an antitrust probe aimed at Nvidia itself [1×: Semafor]; ≥4 export bills (overseas GPU-rental ban, allied tool pressure) aimed at the NDAA; SemiAnalysis >1.5GW restricted Nvidia chips in China [1×]; Huang testimony expected before Thanksgiving; AMAT 2027 WFE >+30% vs bullwhip caveat; Cisco FQ1 $18.5B, hyperscaler AI target $9B; Nebius/Cerebras both blame land/power/construction; Advantest 10,000 testers/yr pulled to end-2027 [Nikkei; Digitimes]; Samsung in talks to buy Modine [1×: Bloomberg]; Marvell adds Lam CFO Bettinger to board
- [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]] — 456X Evening Brief 13 Nov: Q4 core revenue guide $320M (+38.6% q/q), core GM 41% → 48%; OpenAI cloud full deployment slipped to mid-2027; >90-day cancel clause; MS −$600–900M RPO penalty credits [1×]
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-01 - NVDA SPCX CBRS CRWD - BEP All Roads Lead to Nvidia GTC DC - deep-dive]] — BEP 1 Dec: GTC DC scorecard — Cerebras decode inside Nvidia's Dynamo stack, 14-day DSX pod, Kyber Galaxy for SpaceX, LPX security partners (CRWD/PANW/NET); every number is an Nvidia claim; six dated tests incl. 2027-03-31 Sentry gate
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]] — SemiAnalysis 3 Dec: Amazon to sell Annapurna silicon — Trn3SR SRAM decode 'no longer needs Cerebras', Graviton vs Vera/x86 cost-per-core, Trainium4 8x HBM4 12-Hi, Astera Scorpio/Leo/Aries content; NVLink Fusion option on Trainium4
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: 32.5 MW Cerebras inference deployment at Scala São Paulo, first in Brazil; no revenue figure [2 sources: PR Newswire, BNamericas]
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$24.7B→~$29.0B (+17.3%); FCF Yield -5.6%→-4.8% (+0.79pp). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$22.5B→~$24.7B (+9.7%); FCF Yield -6.2%→-5.6% (+0.56pp). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$26.5B→~$22.5B (-15.3%); FCF Yield -5.3%→-6.2% (-0.91pp). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$23.6B→~$19.0B (Δ-19.7). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 3 metrics updated, 2 material. Largest Δ: FCF Yield -3.5%→-6.7% (Δ-3.24). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$22.2B→~$21.2B (Δ-4.4). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$26.4B→~$22.2B (Δ-16.1). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$26.8B→~$26.4B (Δ-1.5). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$33.8B→~$26.8B (Δ-20.7). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$41.3B→~$33.8B (Δ-18.2). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield -2.1%→-1.8% (Δ0.28). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$49.3B→~$43.3B (Δ-12.3). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20260930-003639)]]

### 2026-09-24
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$42.4B→~$49.3B (+16.2%). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20260924-011202)]]

- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: IA — wafer-scale optical I/O roast (thermal bias + waveguide loss) adjacent to interconnect questions, not WSE/SRAM print — conviction impact: unchanged
### 2026-09-17
- Numbers refresh: 5 metrics updated, 1 material. Largest Δ: EV/Revenue ~95–100x trailing (FY25 rev $510M); ~63x on Q1-26 annualized (~$770M run-rate)→~53.5x. Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 4 metrics updated, 2 material. Largest Δ: Market Cap ~$48.7B (7 Jul 2026; ~$176/sh)→~$39.1B. Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20260902-220252)]]
### 2026-07-09
- Initial thesis created. Conviction: low — fastest-inference architecture + last independent pure-play after the Nvidia–Groq deal, but 86% UAE concentration, a $24.6B backlog ~85% one customer (OpenAI), no ecosystem moat, ~100x trailing sales, and a Nov-2026 lockup cliff make this a binary, barbell-convex bet, not a compounder.
- Mental models pass: batch-3 evidence sweep appended ## Mental Models update — SambaNova $1B Series F (Jul 8) refutes the "last independent" leg of Insight #1; binding constraint moved to data centers (Q2 GM guide 36-38%, a failure mode the thesis doesn't enumerate); Jalapeño shipped = in-house-silicon risk now hardware; scoreboard 0/3/0/3/0/3; cash-fragility leg weakened (~$8B+ post-IPO) — conviction unchanged (low); reflexivity line $150 vs Jul low $160.81, first unlock ~Sep.

### 2026-07-12
- Numbers refresh: 2 metrics updated, 0 material applied (FCF Yield flagged material but left unedited — format uncertain, old_value_numeric anomalous). Gross Margin 39%→40% FY2025 (minor). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20260712-174116)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 1 metric updated, 1 material. FCF Yield ~-0.8%→~-0.3% (improved, still negative; FCF -$393M figure held constant — no live update available for that sub-figure). Revenue Growth and Gross Margin unchanged after rounding. Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20260712-184120)]]

### 2026-07-13
- Deepened Business Model & Product Description: WSE is optimal as a low-batch, ≥34%-utilized decode tier—interactive coding and model-bound agents beat cheap-token batch workloads; added Industry #8 and [G-14] hypotheses — conviction unchanged (low): product-market fit strengthened, moat and hardware TCO remain unproven. Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-deepen 2026-07-13-190303)]]

- Addressed user callouts: mapped WSE heterogeneous-interconnect and software-port economics — coarse EFA/KV handoffs and hosted API integration can preserve decode value; fine-grained cross-engine traffic or low-volume custom ports erase it — conviction unchanged (low): AWS validates product fit while retaining interface control. Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-callout-address 2026-07-13-194032)]]

### 2026-07-29 (/sync)
- [[Macro & Technology/Sustainability of AI Capex]]: additive macro context linking CBRS's "AI-capex frenzy unwind" position risk to a dated mechanism (2028-29 digestion vs race-to-ceiling) + a demand-side enterprise-adoption check on the reasoning-era value shift — conviction unchanged (low, draft): discoverability wikilink only, no section rewrite (delta trivial per /sync selectivity). Tier B, no snapshot.

### 2026-08-12
- [[Research/2026-08-09 - CBRS WOLF HBF AAOI TSEM IA Weekly Mashup - deep-dive]]: WSE4 as power/clock yield story — conviction unchanged (draft).
### 2026-08-14
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]: CUDA/CI bar Helios missed — wafer-scale still a specialist, not the second source — conviction unchanged.
- [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]: partnership vs Groq license-and-hire — no CBRS volume print — conviction unchanged.

### 2026-08-15
- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: first Q2 tape — cloud +281% ($126.0M), but blended GM ~14.2% [est.] touches (adverse) the → HIGH cloud-GM-≥35% leg; core-vs-GAAP split unreconciled, cloud-only GM not broken out — conviction unchanged (draft/low).

### 2026-08-18
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: 13F 3.11M Class A vs 13G 10.54M — reported-value jump is listing visibility, not a new purchase print — conviction unchanged (low, draft).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail: ~100x already prices WSE/OpenAI optionality); founder dual-class + market-cap PRSUs, no open-market buys. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-19 - CBRS NVDA - SemiAnalysis Cerebras CS-4 - deep-dive]]: same-silicon clock-and-rack refresh doubles tok/s/user; SRAM-capacity liability intact; LOW ~3× GPU decode **dir=away / not fired** (SA 20–40×); HIGH/CLOSE no-touch — conviction unchanged (low, draft).
- [[Research/2026-08-19 - CBRS NVDA VICR - Irrational Cerebras Supernova - news]]: clock-double as parametric-yield tell; 20% compound-yield / 60%+ HW GM unanswered; Q4 WSE-4 still open — conviction unchanged (low, draft).
- ⚡ Trigger hit: CBRS → LOW “Rubin + Groq decode within ~3× of CS-3” — evidence-touched **away from LOW**, not fired. Flag-only; no /status.

### 2026-08-27
- Status change: draft → active — watchlist coverage-tier review; conviction unchanged (low). Added to [[Sectors/Compute & AI Compute Accelerators]] Active Theses.

### 2026-08-29
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: CS-6 hybrid-bonded DRAM on the SRAM wafer is framed as the capacity fix for SRAM-only decode (Insight #3 direction); CS-4 ignored — conviction unchanged (low).

### 2026-09-17
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]: IA — Cerebras I/O confidence pre–Hot Chips 70% → post 100% on parallel NoC extension / shared clock domain; shoreline density still far below SerDes; SkyeChip custom interface IP as remediation — conviction unchanged.

### 2026-10-02
- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Gimlet Cloud × Cerebras 100 MW wafer-scale inference + CS-4 launch-partner into 2027 — Western multisilicon deployment colour vs UAE concentration — conviction unchanged.

### 2026-10-06
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA — parametric (product-level) yield across 84 reticles, with no discard/down-bin lever and no cheap pre-assembly test, is the binding hardware-supply/GM constraint; CS-4 enclosure = first relief, WSE-4 voltage/clock domains = structural fix; H1 2027 HW GM inflection is IA's timing. No Conviction Trigger keyed to HW GM (no touch) — conviction unchanged (low).

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: incremental customer diversification (value undisclosed) — no trigger — conviction unchanged (low).

### 2026-10-11
- [[Research/2026-10-08 - CBRS FORM - Damnang Cerebras Mass Production Challenges - deep-dive]]: Damnang model (not fab yield) — core-count repair ≈ GPU floorsweep at blog D0; cluster bypass + spatial Fmax + Turbo can fail timing after PE count clears; watch post-repair pass + test cost — conviction unchanged (low).

### 2026-10-28
- [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]]: named 2027 hyperscale channel (OCI CS-4) but no customer or volume → consistent with 'conversion unproven' — conviction unchanged (low).

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: OCI channel from 2027 directionally helps the HIGH leg (UAE concentration <50%) but no revenue/capacity disclosed, so not testable; ~10% share move is sentiment — conviction unchanged (low).
- [[Research/2026-10-28 - CBRS NVDA AMD MRVL - Irrational Culper Research vs Cerebras Neutral Engineering View - news]]: IA splits the Culper short: reliability physics wrong (1.5–2.5yr lifetime from power draw is unsupported — NOT propagated as evidence), economics largely right (fixed-price OpenAI contract, dummy-load inference COGS, 1.5–3→3–5yr useful-life change pre-IPO, manufacturability) → challenges the cloud-GM recovery path in → HIGH; supports the parametric-yield Risk. ⚠️ OpenAI warrant/recognition figures conflict: thesis ~10% / 15% in 24mo vs Culper screenshot 33.4M shares (~12% FD) / ~22% in 24mo to 30 Jun 2028 [1×: Culper via IA] — thesis numbers NOT overwritten pending S-1/10-Q check. Proposal: add useful-life restatement/impairment as a candidate → LOW observable — conviction unchanged (low).

### 2026-11-11
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]]: Weak match — the purpose-built-inference / perf-per-watt argument supports the efficiency-premium framing, but Cerebras is not named and no data is given — conviction unchanged (low).

### 2026-11-12
- [[Research/2026-11-12 - MU 000660 DRAM LRCX AMAT KLAC ASML - Damnang When Will Next Generation DRAM Make Economic Sense - deep-dive]]: Contests any HBM-replacement reading of CBRS, consistent with Cerebras's own framing; no trigger touched — conviction unchanged (low).

### 2026-11-14
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]: Q3 core revenue $231M (+70%), a beat; Microsoft added as third hyperscaler (after AWS, Oracle) — directional help for the HIGH UAE-concentration leg (no mix figure). ⚡ Trigger touch (flag only): admits it is behind on OpenAI's first capacity tranches, back on schedule 2H27 → LOW 'OpenAI recognition slips two consecutive quarters' touched, not fired (one admission, no recognition figure) [1×: Cerebras via Semi Doped] — conviction unchanged (low); primary Q3 ingest recommended.

### 2026-11-15
- [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]]: OpenAI cloud deployment slips to mid-2027 with a >90-day cancel clause and a $600–900M RPO haircut (OQ #1 partly answered toward 'optionality'; Risks sub-bullet), while core hardware guidance and margin improve; HIGH leg (≥~$300M OpenAI revenue by FY27) pressured and LOW leg (OpenAI recognition slipping two quarters) evidence-touched — headwind, conviction unchanged (low).

### 2026-11-18
- Cross-thesis signal via [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: the assumption that OpenAI's >$20B / 750 MW commitment is firm, incremental demand is contradicted by NVDA-sector evidence — Altman says several new chip companies are booking the same foundry each assuming they win most OpenAI/Anthropic orders, and SemiAnalysis cut 2028/2030 accelerator spend −28%/−40% on slower frontier-lab revenue growth. Review §Risks/§Bear Case (OpenAI concentration, RPO take-or-pay question).

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: disaggregated inference in production with AMD handling prefill — low signal, conviction unchanged (low).

### 2026-12-02
- Numbers refresh: 3 metrics updated, 3 material. Market cap ~$19.0B→~$26.5B (+39%); EV/Revenue 54.8x→32.9x (-40%); FCF yield -7.3%→-5.3%. Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 2 clusters updated across 3 locations in 3 sections (all via refreshed Key Metrics table). Largest: EV/Revenue reconciled across 2 locations. Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-08
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Neutral pending CS-4 yields (~six months); author critical of management — opinion — conviction unchanged (low).
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Multiyear Nvidia partnership (decode on CS-3, CS-4/CS-5 pairing) adds distribution but casts Cerebras as a component in Nvidia's stack, capping standalone pricing — supportive commercially — conviction unchanged (low).
- [[Research/2026-12-01 - NVDA SPCX CBRS CRWD - BEP All Roads Lead to Nvidia GTC DC - deep-dive]]: Validation + distribution via Nvidia's stack, but dependent on Nvidia prefill hardware and Dynamo; 2027 fast-token split vs LPX is the key unknown — positive — conviction unchanged (low).
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Amazon used Cerebras for Trainium3 decode and now has an in-house SRAM decode chip — challenges the AWS anchor — conviction unchanged (low).
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]]: Amazon 'is or was' a Cerebras customer and Trn3SR 'signals Amazon no longer needs Cerebras for fast decode'; wafer limits (no cross-wafer tensor sharding, ~20 wafers for 1T-class) and Nvidia deal called a 'nothingburger' — directly challenges the AWS anchor leg — conviction unchanged (low).

### 2026-12-09
- Underwriting review: contracted compute demand is real, but pass-through revenue and core margin overstate evidence on cloud profitability — conviction unchanged.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: Brazil deployment is a small step away from UAE concentration — evidence-touches the HIGH leg on UAE concentration below 50% but with no revenue figure, so it does not fire — conviction unchanged.

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: cited as an example of disaggregated inference paired with Nvidia or AMD — conviction unchanged.

### 2026-12-30
- Cross-thesis signal via [[Research/2026-12-30 - NBIS - Cantor Cuts Nebius to Neutral as Delivery Risks Threaten 2027 Funding - news]]: OpenAI 750MW commitment supporting Cerebras demand contradicted by NBIS evidence — the Financial Times reported that OpenAI was behind its internal Q4 targets and burned $13.5B of cash in its latest quarter, while credit for AI infrastructure tightened. Review §Risks/§Bear Case.

### 2026-12-31
- Numbers refresh: 3 metrics updated (3 FMP), 0 material. Largest Δ: FCF Yield -4.8%→-5.1% (-0.31pp). Snapshot: [[_Archive/Snapshots/CBRS - Cerebras Systems (pre-numbers 20261231-013433)]]
