---
publish: false
date: 2026-04-15
tags: [thesis, semiconductors, AI, physical-AI, NVDA]
status: active
ticker: NVDA
conviction: high
sector: Compute & AI Compute Accelerators
source: Consolidated — Gemini Canvas (Omniverse/PhysX, AI Ecosystem, TurboQuant), ChatGPT (CES 2026, HBM4, AI Bubble, Silicon Photonics), Claude (PhysX competitive dynamics), Grok (Omniverse deep-dive, interconnects), web research (FY2026 earnings, GTC 2026, sovereign AI, ASIC competition, export controls)
key_metrics_last_refreshed: 2026-09-17
quartr_id: 3624
snapshot_of: "[[Theses/NVDA - Nvidia]]"
snapshot_date: 2026-09-24
snapshot_trigger: numbers
snapshot_batch: numbers-batch-2026-09-24-011202

---

# NVDA — Nvidia

## Summary
Vertically integrated operating system for the AI era spanning training (DGX), simulation (Omniverse/OVX), and edge inference (Jetson/Thor). FY2026: $215.9B revenue (+65% YoY), Data Center 89.7% ($193.7B), 71.1% gross margins, $96.7B FCF; Q1 FY2027 $81.6B (+85% YoY, GAAP GM 74.9%), Q2 FY2027 **$96.2B** (+106% YoY, GAAP and non-GAAP GM 75.0%, Data Center $89.0B) vs the $91B guide, Q3 guided **$108.0B ±2% with no China DC compute** (newsroom 26 Aug; [[Research/2026-08-27 - NVDA - Q2 FY27 Earnings Vera Rubin Production - earnings]]). The market prices GPU hardware sales and hyperscaler capex; the deeper moat is the software simulation stack: PhysX 5, Warp (8x-669x faster than JAX in differentiable physics), Omniverse (82+ connectors, OpenUSD), Cosmos world foundation models, locking customers into Nvidia silicon from training through physical-world deployment. This converts potential competitors into platform partners: Siemens, Dassault, Ansys, and Google DeepMind co-develop on Nvidia's infrastructure rather than competing. Vera Rubin entered production H1 2026 (10x lower inference cost vs Blackwell), sovereign AI tripled to $30B. Key risks: custom ASIC maturation (TPU v7 ~70% cost reduction, Trainium 30-40% better price-performance), TSMC concentration, and algorithmic efficiency potentially outrunning Jevons Paradox. At ~$225 (~$5.5T market cap, ~25x forward P/E, off the ~23x July trough, ~5% below the high), the tape has started answering the over-punishment question: a +7% one-month re-rate means the debate is no longer whether the market has over-punished NVDA, but whether ~25x on ~$394B FY2027 consensus revenue (+82%) still under-prices the software/Physical AI moat as share moderates from 87% peak toward ~75%.

---

## Key Non-consensus Insights

**Peeled Apple / InferenceX (BEP, Sep 2026):** SemiAnalysis's own Optimal-Only dashboard, when NVL72 is run as NVIDIA ships it (MTP, FP4, rack-scale disagg) vs TPU7x preview configs, shows ~9.7–11.9× tokens per dollar for the NVIDIA rack at interactive speeds — even Google's internal ~$1.03 chip-hour only compresses to ~8.2×. The "TPU king on perf/$" headline used a peeled Blackwell config. This challenges the measured cost leg of Cheap Chip Trap share-loss without closing the *volume* leg (where Claude/Gemini tokens actually run). [1×: BEP / InferenceX] *(propagated 2026-09-17)*

- **CUDA is general-purpose; TPU and Trainium are workload-specific, and AI architecture has shifted four times in three years (diffusion → MoE → world foundation models → agentic → Physical AI).** The market frames CUDA as a developer-switching-cost moat (rewriting code is expensive); the architectural moat is deeper. General-purpose programmability means every new workload inherits the existing silicon and library stack without re-design; ASICs optimize for a frozen architecture and must be re-spun, or left stranded, when the paradigm shifts. Anthropic's Claude 4.5 Opus and Google's Gemini 3 running majority inference on Trainium/TPU validates ASIC economics for *stable, at-scale transformer inference* only: a narrow slice of the workload surface. The long tail of production compute runs on CUDA: Parabricks (genomics), Modulus (CFD), cuQuantum (quantum simulation), RAPIDS (data science), Clara (medical imaging), Isaac (robotics). **400+ CUDA-X libraries and 3,000+ GPU-accelerated applications** inherit silicon changes automatically. The annual cadence (Blackwell → Rubin → Feynman) compounds this: each generation preserves the CUDA ABI from Pascal (2016) forward, so decade-old code runs on Rubin without porting, while each ASIC generation routinely requires bespoke kernel rewrites. ASIC adoption is a bet that AI architecture stops evolving: a bet that has failed on ~18-month cadence since 2017. **AgentX / InferenceXv3 (24 Aug) remaps the same Insight from rewrite-cost onto systems velocity.** Production inferencing is now multi-turn / ~142k median ISL / ~99% theoretical prefix reuse / sub-agent bursts / KV offload — a distributed-systems workload (routers, pluggable KV managers, DCP/PCP). SemiAnalysis names **decode/prefill context parallelism as "part of CUDA moat"** because every AMD backend in the vLLM support matrix is unsupported [1×: SemiAnalysis]. The customer-relevant ranking is upstream vLLM/SGLang/TRT-LLM + weeks of stack improvement, not a day-zero tok/s snapshot: B200's Feb readiness + plateau accumulated **53.8B** tokens/GPU vs MI355X **35.2B** on Kimi K2.5 despite ATOM's July 4,081 peak [1×: SemiAnalysis]. This **supports** the general-purpose architectural half and **challenges** a naive "CUDA = permanent tok/s lead on every model" reading (ATOM/MI355X win identifiable bands; MiniMax M3 single-node can beat untuned NVL72 on TCO). Does **not** falsify ASIC economics for stable short-context decode; TPUs/Rubin/MI455X still "later" on the bench. Per [[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]].

- **The integration-cost differential between CUDA and application-specific silicon is 100-1000x in Nvidia's favor and compounds with every new workload.** Deploying a novel workload on Nvidia inherits 20 years of pre-built, GPU-tuned libraries with near-zero marginal engineering. The same workload on TPU requires Pallas kernels plus XLA compiler tuning; on Trainium requires NKI (Neuron Kernel Interface) plus C++ custom operators; on Huawei Ascend requires CANN Next porting. **Amazon's own positioning ("Anthropic's engineers help build the software library base for broader Trainium adoption") is an explicit admission that hyperscalers fund model-company engineering to do work CUDA gives away across 6M developers (disclosed at GTC 2026, up from 1.8M in 2020: 233% growth in five years).** The LiGen drug discovery pipeline's mandatory SYCL rewrite before it could run on AMD is the empirical proof: CUDA code does not port for free, and the cost of running elsewhere is a per-workload, per-generation human-capital tax.

| Dimension | CUDA (new workload) | TPU (new workload) | Trainium (new workload) |
|---|---|---|---|
| Kernel stack | 400+ CUDA-X libraries pre-written | Pallas hardware-aware kernels required | NKI + C++ custom operators required |
| Compiler | NVCC + framework-native PyTorch/JAX | XLA tuning per model architecture | Neuron compiler tuning per model architecture |
| Hardware portability | Pascal (2016) → Rubin (2026) same ABI | TPU v4 → v5 → v7 routinely require rewrites | Trainium 1 → 2 → 3 routinely require rewrites |
| Developer base | 6M (GTC 2026) | ~10-20K TPU-proficient engineers | Anthropic-concentrated |
| Library inheritance on deploy | 3,000+ GPU-accelerated apps inherit automatically | Must be re-authored per workload | Must be re-authored per workload |

- **Warp's 8x-669x performance advantage in differentiable physics is the most underappreciated competitive moat in AI infrastructure, and the gap widens with each hardware generation.** Autodesk: 8x over JAX on A100 with 2.5-3x less memory. DeepMind MuJoCo Warp: 252x (locomotion) and 475x (manipulation) vs JAX. C-Infinity AutoAssembler: 669x over optimized CPU. PhysX 5's GPU-only features (FEM, PBD particles, cloth, SDF collision) require CUDA SM6.0+. Blackwell Ultra doubled SFU throughput; Rubin's 50 petaFLOPS Transformer Engine extends the lead. AMD's FEMFX (2019) is CPU-only and abandoned: no merchant GPU alternative exists.

> [!question] 2026-04-27
> What does this mean exactly?

- **The open-source strategy (Newton, Alpamayo, GR00T, Cosmos, PhysX 5 since April 2025) is an "Android strategy" that converts every potential challenger into a platform participant.** DeepMind co-developed Newton on Warp. Siemens integrated Omniverse into Teamcenter/Simcenter. Dassault Systèmes announced a long-term Industry World Models partnership (February 2026). Ansys adopted Omniverse Cloud APIs for AVxcelerate and Fluent. Microsoft Azure is a primary Omniverse host. Alpamayo 1 (10B-parameter AV model) is free; Mercedes-Benz 2026 CLA ships Nvidia's full AV stack. **GR00T N1.6 at GTC 2026 was adopted by ABB, AGIBOT, Agility, CMR Surgical, FANUC, Figure, Hexagon, KUKA, Medtronic, Skild AI, Universal Robots, World Labs, and Yaskawa**, spanning industrial, surgical, and humanoid robotics simultaneously. 6M CUDA developers + 2M+ robotics developers + Hugging Face partnership's 13M AI researchers: the deeper the ecosystem, the less swappable the hardware.

- **Omniverse + OpenUSD is an unpriced call option on the ~$600B industrial software TAM currently held by Siemens, Dassault, Ansys, Autodesk, and PTC, all of whom now run on top of Omniverse rather than competing.** Market prices NVDA as a GPU + data-center company with software optionality; Omniverse Enterprise revenue sits inside ProViz ($3.2B FY2026) and the 10-year optionality is unmodeled. **OpenUSD Core Specification 1.0 released December 2025 under Linux Foundation governance** locks the 3D industrial data model as a permanent open standard, analogous to PDF for documents or HTML for hypertext, controlled by no single vendor but with reference implementations dominated by Omniverse libraries. **AOUSD Core Spec 1.1 lands in 2026** with animation, massive-scene scaling, and conformance testing. **At GTC 2026, five industrial software incumbents (Cadence, Dassault Systèmes, PTC, Siemens, Synopsys) formally committed to CUDA-X + Omniverse integration**, alongside customers FANUC, HD Hyundai, Honda, JLR, KION, Mercedes-Benz, MediaTek, PepsiCo, Samsung, SK Hynix, and TSMC. **Siemens Digital Twin Composer launched on Omniverse at GTC 2026** with Foxconn, HD Hyundai, PepsiCo, and KION as named customers. KION + Accenture + Siemens built warehouse digital twins for GXO, the world's largest pure-play contract logistics provider. Mercedes-Benz simulates Apptronik Apollo humanoids on assembly lines. Three new GTC 2026 Blueprints deepen lock-in: **DSX** (AI-factory construction itself), **Mega** (multi-robot fleet testing), and **Physical AI Data Factory** (compute-to-training-data conversion). Installed base that compounds as Omniverse adoption scales: 330M+ enterprise workstations, 280M+ vehicles/year, 4M+ industrial robots. If OpenUSD becomes the industrial-world standard as PDF became for documents, Nvidia monetizes a slice of that layer alongside GPU sales: a revenue stream uncorrelated to training/inference ASP compression and orthogonal to the ASIC share-erosion narrative that dominates current NVDA valuation debates.

- **Hugging Face as developer-distribution layer (Sep 2026):** Semi Doped (Austin/Vik) frames the confirmed $12.93B HF deal as a Microsoft+GitHub-style buy of open-model distribution — tinkering feeds compute demand back into Nvidia — complementary to the TechTimes definitive-agreement primary ([[Research/2026-09-04 - NVDA - Hugging Face 12.93B Acquisition Agreement - news]]; colour in [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]). Not a merchant-GPU substitute; regulatory review still open.


## Outstanding Questions

- **How durable is the CUDA moat as hyperscaler ASICs mature for inference?** TPU v7 at ~70% cost reduction, Trainium at 30-40% better price-performance. The two best frontier models (Claude 4.5 Opus, Gemini 3) run majority inference on TPU/Trainium. ASICs grow at 44.6% CAGR. Key question: are hyperscalers migrating *away* from Nvidia for inference, or deploying ASICs for incremental workloads? The distinction determines share erosion vs TAM expansion. Sharpened (2026-08-16): the answer is workload-conditional: ASICs win *inside* the owned, static, at-scale envelope (TCO at parity-to-better) and cede dynamic-comms / paradigm-flexible workloads to CUDA+NVLink; the frame resolves not on a single share number but on the first apples-to-apples benchmark, InferenceX Q3 CY2026 (Rubin + TPU v7 + MI455X, same convention). See §Industry Context → ASIC rack catch-up + workload-envelope table. **AgentX 1.0 (2026-08-24) is that InferenceX shift shipping** for the agentic slice: the variable to watch is time-to-first-inference + weeks of upstream stack improvement under AgentX, not a single Pareto point. Next tell: whether AMD closes DCP/PCP + lab-adopted engine parity before the promised 3–4 week AgentX update; whether GB300 AgentX recipes catch the article's own under-tuned rack-scale critique. No `## Conviction Triggers` to test.

- **Can Physical AI demonstrate commercial ROI at enterprise scale within 18 months?** GTC 2026 demos were impressive (ABB, FANUC, Mercedes-Benz), but manufacturing digital twins and Level 2++ are fundamentally different from Level 4 autonomy and general-purpose humanoid robots. If Physical AI ROI disappoints (regulatory hurdles, "physical hallucination" problems, slow enterprise deployment), the TAM expansion narrative delays by years while valuation embeds it today.

- **What are the implications of the Groq LPX deal for Nvidia's inference positioning?** Nvidia cancelled Rubin CPX and instead announced a $20B licensing deal with Groq for SRAM-based inference architecture. This is a strategic admission: GPU architecture may not be optimal for dedicated inference at lowest cost-per-token. Does this validate the bear thesis that GPUs are "training chips," or is it a shrewd move to control inference through licensing rather than cede it to competitors?

- **At what point does algorithmic efficiency overwhelm Jevons Paradox and reduce aggregate GPU demand?** Muon halves GPU cost per model; TurboQuant compresses KV cache 6x; trillion-parameter models now run on Apple Silicon. DeepSeek trained at 1/20th Western cost, suggesting efficiency gains create new adoption layers, but what if marginal adopters generate less compute demand than efficiency gains subtract? SemiAnalysis (Aug 2026) does not close this: open catch-up half-life is itself an efficiency channel (distillation on a shrinking clock), offset by (a) each new era re-opening a closed-lab compute binge and (b) the $100M/MW vs sub-$30M/MW auction reallocating MW toward frontier-token sellers rather than shrinking the pool [1×: SemiAnalysis]. Fireworks >40T tokens/day (2× OpenAI API at end-March) is the current Jevons-sign volume print. The 2026-08-30 identity splits the question: hardware tokens/watt (1.7–2.0×/yr) × active-params at a frozen bar (~2.5–3×/yr, Qwen Flash Next 6B-active vendor-claiming Opus 4.6 SWE-bench Pro) × output-tokens-per-task (Opus 4.5 −76% vs Sonnet 4.5) implies **~6–9× completed jobs a year** to keep a growing fleet full, and a verified 6B-active = Opus-class-on-long-horizon mix shift is 25×+ in that year [est.]. Training of the next teacher still wants scale; the lever is inference serving of last-year-frontier. Next-era initial gap failing to re-widen, open TaaS ROI converging on $100M/MW, or independent Flash Next long-horizon within ~20% of Opus 4.6, is the falsifier. ([[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]])

- **How sustainable is the $30B sovereign AI revenue stream?** Sovereign AI tripled YoY across UK, Germany, France, UAE, and others. But it depends on continued political will to fund national AI infrastructure; shifts in government priorities, economic downturns, or diplomatic realignments could freeze procurement. Are these multi-year contractual commitments or annual appropriations subject to cancellation?

- **Does the China export control framework represent a resolved risk or an evolving vulnerability?** Case-by-case H200 review with 25% tariff and 50% volume cap appears to re-open ~$50B market, but Nvidia took a $4.5B charge and China instructed customs to block H200 imports. The "if Huawei achieves domestic alternatives" conditional has graduated to substantively confirmed: Ascend 950PR shipping Q1 2026 with 750K-unit volume target, in-house HBM (128GB/1.6 TB/s) bypassing the SK Hynix/Samsung supply chokepoint, ByteDance committing $5.6B in orders, CUDA-compatible software stack lowering migration barriers. Open question is no longer whether the alternative exists but whether HBM yield ramp (undisclosed manufacturing path) supports the 1.6M-die 2026 plan and whether 950DT (4 TB/s, Q4 2026) closes the bandwidth gap to H200 (4.8 TB/s).

- **Is the share decline from ~87% to ~75% an acceleration risk or natural market maturation?** Bulls: absolute revenue grows even as share moderates (healthy TAM expansion). Bears: if share declines from 75% to 60% by 2028 as ASIC software ecosystems mature, revenue growth decelerates even with TAM expansion. The trajectory matters more than the level: which path is likelier given ASIC software maturation pace?

## Business Model & Product Description

Nvidia operates as the "Apple of AI": a full-stack platform company that designs silicon, builds systems, develops software frameworks, trains foundation models, and provides cloud services, all co-optimized to extract maximum performance from its proprietary hardware. The closest historical analogy is a combined Microsoft + Intel for the AI era: Nvidia owns both the processor architecture (like Intel's x86 dominance) and the operating system/developer ecosystem (like Microsoft's Windows/developer tools), creating compound lock-in at both the hardware and software layers.

### Revenue Segmentation

**FY2026 Revenue: $215.9B (+65% YoY)**

| Segment | Revenue | % of Total | YoY Growth | Description |
|---------|---------|------------|------------|-------------|
| **Data Center** | $193.7B | 89.7% | +68% | AI training/inference GPUs (H100, H200, B200, GB200), networking (InfiniBand, Spectrum-X Ethernet), DGX systems, Omniverse Enterprise, sovereign AI |
| **Gaming** | $16.0B | 7.4% | +41% | GeForce RTX GPUs (RTX 5090/5080), DLSS 4.5, GeForce NOW cloud gaming |
| **Professional Visualization** | $3.2B | 1.5% | +70% | RTX workstation GPUs, Omniverse for design/simulation, NVIDIA RTX Enterprise |
| **Automotive** | $2.4B | 1.1% | +39% | DRIVE Hyperion/Orin platforms, Alpamayo AV stack, in-vehicle computing |
| **OEM & Other** | $0.6B | 0.3% | — | Legacy OEM, CMP |

### The "Three-Computer" Architecture

Nvidia's strategic framework dictates that intelligent machines require a vertically integrated pipeline across three distinct computing environments, and Nvidia is the only company that provides all three:

1. **Computer 1 — Training (DGX / AI Factory):** Large-scale training of world models and reinforcement learning policies. DGX systems scale from single nodes to full AI factories (NVL72 rack-scale, NVL576 multi-rack). Blackwell architecture (208B transistors, 15 PetaFLOPS) transitioning to Vera Rubin (50 petaFLOPS Transformer Engine, NVLink 6.0 at 3,600 GB/s). Vera Rubin delivers 10x lower inference cost per token and 4x fewer GPUs to train large models vs Blackwell. Production commenced H1 2026 with adoption by AWS, Microsoft, CoreWeave, Meta, OpenAI, Google Cloud, Oracle.

2. **Computer 2 — Simulation (Omniverse / OVX):** Physics-accurate digital twin generation, synthetic data creation, and sim-to-real validation. Built on Pixar's OpenUSD with 82+ application connectors (Siemens, Autodesk, Dassault, Bentley, Adobe). Omniverse "Mega" Blueprints enable factory-scale multi-robot fleet testing. Cosmos world foundation models (Transfer 2.5 for photorealistic grounding, Predict 2.5 for 30-second future-state simulation, Reason 2 for physics-aware plan generation) are unique: no competitor has an equivalent platform.

3. **Computer 3 — Edge Inference (Jetson / Thor):** Real-time execution of vision-language-action models on autonomous machines. Jetson T4000 (Blackwell-based, 1,200 FP4 teraOPS, 64GB memory, 40–70W, ~$1,999). Jetson AGX Thor for humanoid robots requiring high-end vision and motion planning. DRIVE Hyperion reference platform for Level 4 autonomous vehicles (expanded ecosystem: Bosch, Magna, Sony, Aeva).

### Software & Platform Stack

The software ecosystem is Nvidia's *strategic* moat, distinct from its *financial* moat (GPU margins):

- **CUDA:** 20 years of development, 6M developers (GTC 2026), 40M+ toolkit downloads, hundreds of thousands of public projects. Integrated into every ML framework (PyTorch, TensorFlow, JAX). Rewriting a CUDA codebase for an alternative platform costs years of engineering effort: this is the primary switching cost.
- **PhysX 5:** Multi-physics SDK unifying rigid body, soft body, cloth, and fluid simulation under a single constrained particle framework. FEM for deformable objects, PBD for fluids/granular materials, SDF for non-convex collision. Direct-GPU API exposes simulation state as PyTorch/JAX tensors. Open-source (BSD-3) since April 2025: the confidence move that proved the moat is ecosystem integration, not proprietary code.
- **Warp:** Python-based GPU-native differentiable simulation framework enabling gradient propagation through physics. Critical for robot design optimization and policy learning.
- **Omniverse:** Cloud-native platform for building physically accurate digital twins. 82+ application connectors. Blueprint reference architectures for industrial deployment.
- **Cosmos:** World foundation model platform, the only production system that combines photorealistic rendering (Transfer), future-state prediction (Predict), and physics-aware reasoning (Reason).
- **Isaac Lab / GR00T / Alpamayo:** Open frameworks and foundation models for robotics (Isaac Lab for simulation, GR00T for humanoid VLA, Alpamayo for autonomous driving). All free/open-source to maximize developer adoption.
- **AI Enterprise:** Production software stack optimized for Rubin, developed with Red Hat for enterprise deployment.

### Networking

Nvidia claims to be "the largest networking company in the world" with Ethernet revenue now "roughly on par" with InfiniBand:

- **NVLink 6.0:** 3,600 GB/s per GPU, 7x PCIe bandwidth, enabling rack-scale GPU memory sharing. Proprietary interconnect lock-in that no open standard (CXL, PCIe) can match for AI-scale bandwidth.
- **InfiniBand:** Lossless fabric dominating low-latency HPC/AI cluster networking. Revenue nearly doubled sequentially in FY2026.
- **Spectrum-X Ethernet:** Brings InfiniBand innovations to Ethernet, enabling scale-out to hundreds of thousands of GPUs. Co-packaged optics (CPO) platforms shipping H2 2026.
- **ConnectX-9 SuperNIC / BlueField-4 DPU:** Network offload, security, and inference context memory acceleration.

## Industry Context

### Competitive Landscape — AI Accelerators

The AI accelerator market exceeds $200B in TAM and is projected to reach $500B+ by 2030. Nvidia dominates with ~75% market share (declining from ~87% peak in 2024), but the competitive dynamics are nuanced:

**Custom ASICs: The Most Credible Long-Term Threat:**
Nvidia's largest customers are also its emerging competitors. Google's TPU v7 achieved a ~70% cost-per-token reduction from TPU v6, approaching parity with GB200 NVL72 on absolute cost. The two most capable frontier models in 2026, Anthropic's Claude 4.5 Opus and Google's Gemini 3, train and run majority inference on Google TPUs and Amazon Trainium, not Nvidia GPUs. Amazon Trainium claims 30–40% better price-performance vs Nvidia in AWS benchmarks. Microsoft's Maia chips are ramping. Broadcom is the de facto custom ASIC design partner, with five XPU customers in volume production (Google, Meta, ByteDance, OpenAI, Anthropic); its AI semiconductor revenue is guided to $56B for FY2026 (+180% YoY; Q2 FY2026 printed $10.8B +143% with >$30B bookings and a >$100B FY2027 target), a steepening of the ASIC ramp versus the $20B/+65% run-rate this thesis originally cited. Custom ASICs grow at 44.6% CAGR, targeting inference workloads where known model architectures make cost-per-token the dominant purchasing criterion. The structural limitation: each ASIC optimizes for a specific model architecture and cannot pivot when paradigms shift (e.g., from transformers to state-space models), while Nvidia GPUs provide general-purpose flexibility. Jensen Huang claims ASIC margins run ~65% vs Nvidia's ~70%, implying the cost-savings motivation for ASIC adoption is marginal (~5pp) and the real driver is strategic independence and workload optimization, not economics. Nvidia also contributes to OpenAI's Triton backend, meaning Triton is built on CUDA infrastructure rather than replacing it: OpenAI's custom kernel stack does not eliminate CUDA dependency. Jensen challenges all competitors to submit to InferenceMax and MLPerf benchmarks; none have, though absence of competing submissions is not proof of Nvidia superiority.

**How the ASIC racks catch up despite NVLink: they delete the requirement rather than match it:**
NVLink 6.0 (3,600 GB/s/GPU) leads any 2026 merchant fabric by ~5–10× on per-XPU bandwidth, so the ASIC route does not win by matching it; it reshapes the problem so the switched any-to-any bandwidth NVLink sells stops being the binding constraint. Four mechanisms. (i) *NVLink's lead is bandwidth-shaped, not uniform*: the vault's own Rubin TCO note records Blackwell NVLink latency as "multiple times" TPU/Trainium [1×: SemiAnalysis], i.e. the ASIC fabrics are latency-better, bandwidth-worse; NVLink's durable edge is dynamic, runtime-routed communication (MoE all-to-all, RL loops), not the static comms a compiler can pre-schedule. (ii) *Compiler + topology co-design substitutes for the switch*: Google TPU's ICI is a 3D torus (each chip talks to 6 neighbours, no NVSwitch hop) with XLA statically scheduling every transfer at compile time; when communication is predictable, a lower-latency torus ≈ a higher-bandwidth switched fabric. (iii) *The unit of competition is the pod, not the rack*: Google's answer to NVL72 is the Ironwood (TPU v7) superpod: 9,216 chips / 144 cubes stitched by ICI + reconfigurable optical circuit switches into 1.77 PB shared HBM and 42.5 FP8 ExaFLOPS [1×: Google/TrendForce], trading per-link bandwidth for domain scale + OCS fault-routing (goodput, the metric that gates frontier runs); Trainium's version is the 32/72-XPU rack on Astera Scorpio X ([[Theses/ALAB - Astera Labs]]). (iv) *Owning chip + compiler + model closes a co-design loop merchant buyers can't*: arithmetic intensity, sharding, and precision get tuned to the fabric the hyperscaler has; the revealed-preference proof is that the two most capable 2026 frontier models already serve majority inference on TPU/Trainium. The catch-up already happened at the system-plus-workload level while the component-level NVLink gap persisted. The limits that hold Nvidia at ~75%: an ASIC tuned to one architecture can't pivot a paradigm shift, dynamic-communication workloads still want the switch, and the co-design loop only closes at frontier-lab scale (Jensen's "unique instance" framing).

**TCO-adjusted degradation is workload-conditional: negative inside the co-designed envelope, unbounded outside it:**

| Workload envelope | Non-Nvidia rack vs current Nvidia fleet | Basis |
|---|---|---|
| Owned frontier train + inference (dense, static-shardable, hyperscaler scale) | ≈0 to **−30/40%** (an *advantage*, not degradation) | TPU v7 ~70% cost/token vs v6, ~parity w/ GB200 NVL72 absolute [1×]; Trainium 30–40% better price-perf [1×: AWS]; two frontier models' revealed preference |
| Same workloads vs **Rubin** (if CoreWeave ES verifies) | **1.5–3×** behind on $/token @ 100–250 tok/s/user | Rubin op-ownership TCO $3.57/GPU-hr vs GB200 $1.84 / GB300 $2.36; 1.5–3× cheaper/output-token vs *live* Blackwell (the 10× is a 2025 baseline) [1×: SemiAnalysis, unverified ES] |
| High-interactivity serving (>300 tok/s/user) | **Unservable** — infinite; Rubin the only SKU on the curve @350 ($4.18/M out-tok) | InferenceX renormalized [1×] |
| Dynamic MoE all-to-all, RL post-train, research iteration | Large, unquantified — the band that keeps hyperscalers buying Nvidia *alongside* their ASICs | NVLink any-to-any + CUDA kernel ecosystem |
| Hidden lines | kernel-eng tax (amortises only at scale); external residual value ≈$0 (GPUs resalable, ASICs not); paradigm-shift option cost | Superposition underwriting: CUDA lock-in = versatility, not bankable redeployability |

Both the ASIC-parity claims and the Rubin curve are vendor / engineering-sample benchmarks: zero TPU/Trainium MLPerf or InferenceX submissions exist yet. The apples-to-apples resolution is dated: **InferenceX Q3 CY2026**, with Rubin, TPU v7, and MI455X UALoE72 all committed to the same measurement convention.

**AMD: Credible But Distant Second:**
AMD's MI355X (touted as 4x faster than MI300X) is gaining traction as the leading merchant GPU alternative, with 5–8% market share. AMD lacks a software ecosystem remotely comparable to CUDA: the ROCm stack is improving but years behind in library depth, developer tools, and enterprise support. SemiAnalysis's Advancing AI 2026 read ([[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]) is colder than the keynote tape: planned ConnectX-7 / llm-d Kubernetes inference nightly parity was missed (0% first-party Pollara NIC testing cited), CI capacity remains under-built, and Helios/MI455X production ramp is described as hellish. The ~105% equity-rebate financing structures to Meta/OpenAI can make tokens look "negative cost" without proving CUDA displacement. BEP's Helios "+15%" slide ([[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]) decays at high interactivity and is not a 25% training-gap close (AMD → LOW trigger still unfired). Superposition's factory-underwriting pass ([[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]) adds a separate residual-value point: CUDA lock-in is technical versatility, not bankable GPU redeployability: the $500B "financing platform" tape is uncommitted MOUs, and AVGO's $29B XPV is a five-year lease backstop, not a clean offtake transfer. AMD has no physics engine, no simulation platform, and no world model framework. The competitive surface is limited to raw compute-per-dollar for inference workloads *if* software composability lands.

**The Structural Gap That Persists:**
No competitor, ASIC or GPU, has replicated Nvidia's vertically integrated stack spanning hardware, physics engines, simulation platforms, foundation models, and edge compute. Replicating this would require a consortium approach (e.g., Google Cloud + MuJoCo + Unreal Engine + industrial PLM vendor), but coordination challenges make this improbable. The competitive dynamics resemble the smartphone era: ARM-based chips could match Apple's silicon on benchmarks, but the integrated hardware-software co-optimization creates a premium experience and ecosystem lock-in that benchmarks alone don't capture.

### Competitive Landscape — Physics Simulation

Nvidia's simulation moat faces specialized competition but no equivalent full-stack challenger:

- **MuJoCo (Google DeepMind):** Most cited physics engine in ML literature, gold standard for dexterous manipulation research. MJX-JAX achieves ~950K steps/sec on A100. Primary weakness: cannot handle factory-scale scenarios with many disconnected bodies. Critically, DeepMind chose to collaborate with Nvidia (MuJoCo Warp achieves 70x+ acceleration over MJX) rather than compete.
- **Newton (Linux Foundation):** Open-source differentiable physics co-developed by Nvidia, DeepMind, and Disney. Built on Nvidia Warp: strengthens the Nvidia ecosystem whether enterprises use Newton or proprietary PhysX.
- **Genesis:** Taichi-based, claims 43M FPS on RTX 4090 for rapid prototyping. Startup-focused, lacks industrial scale.
- **Havok (Microsoft):** Premier gaming physics engine (600+ games) but CPU-only with zero AI/robotics presence.
- **Bullet/PyBullet:** Effectively inactive since 2021. Researchers have migrated to MuJoCo.
- **Tesla:** Builds proprietary simulation internally using fleet data from millions of vehicles, the one competitor with a unique data advantage Nvidia cannot replicate. But Tesla's simulation is closed and non-transferable.

### Supply Chain Dependencies

Nvidia's supply chain has three critical chokepoints:

1. **TSMC Fabrication:** Single-foundry dependency on geopolitically exposed Taiwan. Nvidia cannot diversify to Samsung or Intel Foundry without multi-year qualification cycles and potential performance degradation. TSMC Arizona fabs (N4/N3) provide partial geographic diversification but limited near-term capacity.
2. **HBM Memory (SK Hynix / Samsung / Micron):** SK Hynix leads with ~60% HBM share, ~80% HBM3E yields, and first-to-market HBM4 status. Samsung's HBM4 golden yield reached ~80% in Aug 2026 (from ~50%), moving Rubin-generation HBM4 from single-source toward credible dual-sourcing. A 16-Hi stack with 95% per-die yield drops to ~44% final yield: supply constraints sustain Nvidia's pricing power but also constrain production volume. Rubin Ultra's 8-Hi HBM4 despec ([[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]) cuts local attach ~384GB→~192GB; bit-supply unlock is ≤1.63× layers, not a 2× stack-count windfall, and relocates the binding constraint from local HBM density to NVL576 interconnect + software (TileRT/Helix/Dynamo). HBM TAM projected $100B by 2028 (pulled forward 2 years).
3. **Optical Interconnects (Fabrinet, Lumentum, Coherent):** Nvidia relies heavily on Fabrinet for optical module assembly and has made strategic investments in Ayar Labs (optical chiplets) and Lumentum ($2B investment with capacity lock-out rights). Silicon photonics is as strategic as the GPUs themselves for scaling AI clusters: the industry is "ripping out old 400G modules" to secure 800G/1600G optics for AI supercomputer rollouts. Spectrum-X/Quantum-X CPO platforms ship H2 2026.
4. **800VDC Rack Power Architecture (Vertiv, Schneider, Vicor, Delta, Infineon, AIXA epi-tools):** Nvidia's March 2026 Kyber reference is **monopolar (single-ended) 800V at 660kW (one 800V rail referenced to return plus PE) and sits outside OCP Diablo 400**, whose default is bipolar ±400V (two symmetric 400V rails around a grounded midpoint). The distinction is a supply-chain fork, not a labelling detail: Google's stated ±400V rationale is reuse of the mature EV 400V chain (650V GaN FETs, 400V-class caps/connectors/fuses) at the cost of a third conductor routed and protected at every rack, while Nvidia's monopolar rail takes standard high-voltage devices and a simpler bus with no midpoint to sense or regulate, consistent with the 1200V-class SiC die-count scaling below. Diablo 400 permits both. This reference is the gating architectural choice for Rubin Ultra (300+ kW/rack 2H 2026) and post-Rubin (600+ kW/rack 2H 2027). At those power densities, 48V/54V distribution becomes physically infeasible (per-processor currents >2,000A); the 800VDC transition is therefore mandatory, not optional. Nvidia's reference partner list compresses the credible Tier 1 system-vendor set to ~6 (Vertiv lead with 800VDC portfolio launching 2H 2026, Schneider, Eaton, Delta as component supplier). Wide-bandgap silicon (SiC MOSFET 1200V) per-rack die count scales +5-8× generationally (40 in Hopper → 200+ in Rubin Ultra); GaN-on-Si epi capacity at AIXA-served fab partners (TSMC, GlobalFoundries 200mm, Innoscience) becomes a parallel ramp dependency. The competing OCP Mt. Diablo sidecar 800VDC architecture (Meta/Google co-authored) ensures the standard is hyperscaler-aligned regardless of Nvidia's specific implementation winning out: both paths funnel through the same component supplier base. Full architecture roadmap, six-layer value chain (grid/MV → SST → DC distribution → wide-bandgap silicon → VPD → passives), and adoption forecast (10-15% of new AI racks 2027 → 65-75% by 2032) in [[Macro & Technology/800VDC Adoption]].

**Supply Chain Depth as Independent Moat:** Jensen Huang claims ~$100B+ in upstream purchase commitments (explicit POs plus implicit CEO-to-CEO agreements with TSMC and Micron, where Nvidia provided demand forecasts years in advance to justify upstream investment). He argues no bottleneck lasts >2–3 years, citing CoWoS as resolved through coordinated "swarming." This supply chain orchestration capability (convincing upstream suppliers to invest based on Nvidia's downstream demand visibility) functions as a moat independent of hardware or software advantages. Nvidia also invested strategically in neo-clouds (CoreWeave, Nscale, Nebius) and AI labs ($30B OpenAI, $10B Anthropic) to ensure downstream demand channels exist.

### Sovereign AI — A New Demand Category

Sovereign AI has emerged as a structurally significant revenue category, tripling to ~$30B in FY2026 across NATO allies and strategic partners. This represents government-backed demand floors insulated from corporate capex cycles:

- **United Kingdom:** Stargate U.K. (Nscale + OpenAI + Nvidia) with Blackwell Ultra GPUs
- **Germany:** Deutsche Telekom "Industrial AI Cloud": world's first sovereign industrial AI cloud with 10,000 Blackwell GPUs
- **France:** 18,000 Grace Blackwell system deployment with Mistral AI
- **UAE:** 8,640–16,000 Blackwell Ultra GPUs for sovereign AI infrastructure
- **20 AI factories** across Europe including five gigafactory-scale operations

The Palantir joint "Sovereign AI OS Reference Architecture" adds a software governance layer on top of Nvidia hardware, creating a defense-grade platform stack for NATO-aligned governments.

### Value Chain Position

Nvidia occupies the most strategically advantaged position in the AI value chain: the "picks and shovels" provider that benefits regardless of which downstream AI company captures end-user revenue. The more model providers that compete (OpenAI, Anthropic, Google, Meta, Mistral, open-source), the more aggregate compute they consume. Open-source model proliferation (Kimi K2.5 achieving 50.2% on HLE-Full vs GPT-5.2 at 45.5%, at 1/9th cost; GLM 5.3 / Kimi K3 now doing economically useful coding/agentic work [1×: SemiAnalysis]) accelerates enterprise AI deployment volume, a net positive for infrastructure demand. That does **not** mean the intelligence premium is already competed away: SemiAnalysis dates the open-vs-closed gap as cyclic (catch-up half-life ~8.5 mo → 4.8–6 mo → default <3 mo next era) and puts ARR in the model+harness product (Claude Code, $65B+ since May 2025), not the public-bench composite [1×: SemiAnalysis]. The $100M/MW frontier-token auction vs sub-$30M/MW open TaaS reallocates incremental megawatts toward the highest-ROI token seller rather than shrinking the MW pool. The "AI bubble" framing actually strengthens the infrastructure provider thesis: even bubble skeptics concede infrastructure providers are the "picks and shovels" winners, and data centers report demand exceeding capacity with vacancy rates at record lows (2.8% per CBRE).

**Unexercised pricing power is the unmodeled margin lever.** Per [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]] (SemiAnalysis/Nishball), Nvidia and TSMC have *deliberately under-priced* through the agentic-AI value step-change, anchoring to cost-based frameworks while the AI labs captured the value (Anthropic inference gross margin 38%→>70%, ARR $9B→$44B+). The "central bank of AI" restraint (avoid antitrust scrutiny, preserve ecosystem health, slow customer diversification: the TSMC playbook of pricing below scarcity) leaves an explicit lever: Vera Rubin's value-based GPU-rental ceiling (~$9.63–12.25/hr/GPU) sits ~2x the cost-based floor (~$4.92/hr), and capex/watt barely rose GB300→VR NVL72 ($37.4→$38.1/W) despite TDP nearly doubling (1,400→2,300W), implying ~40% theoretical Rubin server-price headroom before crossing the neocloud return hurdle. The cleanest sub-lever is **SOCAMM**: because Vera Rubin's LPDDR is socketed (not soldered like GB300), Nvidia can disaggregate and reprice memory independently at ~60% margin, and memory, unlike the GPU, is not an antitrust concern, making it the preferred price-discrimination vector. The ceiling on this lever is the same custom-silicon competition the thesis already tracks (Anthropic's Trainium/TPU diversification, Mythos was not trained on Nvidia, caps how far value-based pricing can push). Net: consensus likely under-models a forward margin step-up as pricing migrates from cost- toward value-based, a counter-weight to the ASIC-share-erosion narrative.

- **Optical dollars moving, not shrinking (Sep 2026):** Damnang Optical Round Two maps Spectrum-X Ethernet Photonics full-production partners (TSMC/SPIL/TFC/Foxconn + Lumentum) and reframes the sleeve’s −42% avg drawdown as multiple compression; inside the AI system budget, dollars continue shifting from local HBM density toward interconnect/optics ([[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]], continuous with [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]).
- **ODM demand + memory-expansion stack colour (7 Sep 2026):** Foxconn August sales **$29.14B** (+52% YoY), an all-time monthly record driven almost entirely by Nvidia AI-server assembly, with Europe orders broadening the book beyond NA hyperscalers [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]] [1×: Semi Doped]. Anthropic corridor-nine framing puts Nvidia closer to **landlord** than pure silicon supplier inside the $517B nine-corridor book (GW/AVGO detail remains in Sep-8/Sep-4 primaries). Kioxia **XL1** NAND-backed CXL with confirmed **CMX** ties extends the platform/memory-expansion stack under DRAM — sampling colour, no ASP/volume. AMD's Threadripper **Halo Station** (96-core + 2–4× MI350P) is an explicit DGX Station naming/form-factor answer at workstation SKU, not a rack-share loss print.

PhotonCap’s September 2026 Quantum Investment Map ranks NVDA #2 (weight 24.5) on real-time decoding / NVQLink / CUDA-Q — modality-neutral control/decode axis, not a rational quantum-stock overlay at mega-cap scale; Semi Doped same-week print adds Blackwell Ultra demand-through-neocloud (CRWV Exemplar/MLPerf) and OpenAI–Samsung custom-silicon / Luna inference-pricing colour ([[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]; [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]).

## Key Metrics
| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$5.2T | World's most valuable company (Apr 2026) |
| Stock Price | ~$215 | Apr 2026 |
| EV/Revenue (TTM) | 17.3x |  |
| Forward P/E | ~23.3x | Down from 45x+ in 2024 |
| Trailing P/E | ~27.1x |  |
| EV/EBITDA | ~22.4x |  |
| FY2026 Revenue | $215.9B | +65% YoY |
| Q1 FY2027 actual | $81.6B | +85% YoY; GAAP GM 74.9% |
| Q2 FY2027 actual | $96.2B | +106% YoY; DC $89.0B; GM 75.0% GAAP/non-GAAP [IR] |
| Q3 FY2027 Guidance | $108.0B ± 2% | No China DC compute in outlook [IR] |
| Data Center Revenue | $193.7B | 89.7% of total, +68% YoY |
| Gross Margin (GAAP) | 74.7% |  |
| Operating Margin | 65.2% |  |
| Net Income | $120.1B | |
| Free Cash Flow | $96.7B | +59% YoY |
| FCF Yield | ~2.4% | $96.7B / $5.1T market cap |
| AI Accelerator Market Share | ~75% | Declining from 87% peak; absolute revenue still growing |
| CUDA Developers | 6M | 20-year ecosystem |
| Sovereign AI Revenue | ~$30B | 3x YoY; UK, Germany, France, UAE, others |
| Hyperscaler Capex (Top 4) | $45B+/quarter | All committed to Vera Rubin |
| Warp vs JAX (Physics) | 8x–669x faster | Differentiable physics moat |
| Vera Rubin | 50 petaFLOPS | In production H1 2026; 10x lower inference cost vs Blackwell |
| HBM TAM | $100B by 2028 | Pulled forward 2 years |

## Management and culture
Hypothesis: Weak fit on [[Lens - Management and Culture]]: Gate 1 passes (18-month architecture shifts; Physical AI, CPO, sovereign); Gate 2 is partial at ~$5.5T / ~25x: sell-side still models GPU units, not Omniverse ARR (inside $3.2B ProViz), but Physical AI is GTC-consensus so the psychosis gap is narrative-closed. [MC-2] FY2026 DEF 14A (2026-05-12): Huang $36.3M (−27%): $1.5M salary, $6.0M cash, $24.8M equity; 100% CEO equity as PSUs on revenue / non-GAAP operating income / 3-year rTSR vs S&P 500, no CUDA-X or Omniverse volume metric; say-on-pay 93% (8-K 2026-06-24). Single-class; Huang ~3.5% is cultural, not vote-control. Zero open-market insider buys in 18 months vs 15 sellers and ~$2.9B Huang 10b5-1 sales. [MC-7] FY2026 10-K: 42,000 employees (31,000 R&D), 3.7% turnover, 40%+ referral hires, $5.14M revenue/employee vs $3.62M FY2025: functional/product org 8× the ~5,000 matrix ceiling, no COO. Oct 2025 internal list: 36 Huang direct reports, not the "50–60 / no org chart" lore restated 2026-03-26. [MC-5] talent gravity is consensus (Glassdoor CEO #1, 99% approval, Aug 2026: halo); NVIDIA open-sources physics/robotics to protect 70%+ GPU GM rather than attack low-margin P&L. Anti-signals: meetings-as-I/O is current ("I don't have one-on-ones because it's impossible"), key-person (Huang 63; Puri and Shoquist 71), Huang-legend sycophancy. [MC-6]/[G-10]: 42k-head entropy is the default; cadence and 3.7% turnover are the fighting mechanism, not reputation. Swing: Feynman cadence without Huang as hop-zero, and whether Omniverse becomes a modeled software line.

## Bull Case
- **Physical AI becomes a multi-trillion-dollar market; Nvidia owns the full stack from training → simulation → edge inference.** No competitor spans all three compute environments. ABB, FANUC, KUKA, Yaskawa (2M+ installed robots) already integrating Nvidia silicon and software.
- **Software margins expand as Omniverse Enterprise, Cosmos platform licensing, and sovereign AI contracts scale.** The transition from hardware-only to hardware+software revenue structurally improves margin profile and revenue durability.
- **Sovereign AI creates government-backed demand floors across NATO nations and strategic partners.** $30B already, 3x YoY growth, insulated from corporate capex cycles. 20+ AI factories across Europe.
- **Hyperscaler capex cycle extends through 2028+ on agentic AI, Physical AI, and inference scaling demand.** Q1 FY2027 printed $81.6B (+85% YoY) vs the $78B guide; Q2 guided to $91B (street $93–95B). Top-4 CY2026 capex plans total ~$725B+ (+77% YoY): Microsoft Q2 $41B (+70%), Meta $42B, Alphabet raised to $195–205B, Amazon ~$220B. Every major cloud provider committed to Vera Rubin adoption. Named-partner add (27 Aug cluster): Kress listed SpaceXAI with Oracle and AWS as Vera lead partners already shipping; Munster's outside ~5% of $96.2B (~$4.8–5B) ACIE→Hyperscalers reclass is estimate-only customer-mix colour on a print already in vault — CUDA volume, not an ASIC-share answer ([[Research/2026-08-31 - SPCX NVDA - Munster 5pct NVDA Revenue Hyperscaler Reclass - news]]).
- **Warp/PhysX performance gap widens with each hardware generation due to hardware-software co-optimization.** Annual cadence (Blackwell → Rubin → Feynman) creates compound advantage ASIC programs on 2–3 year cycles cannot match.
- **Open-source model proliferation increases infrastructure demand via Jevons Paradox.** The more AI becomes commoditized at the model layer, the more compute the ecosystem consumes in aggregate. Nvidia wins on volume regardless of which model company captures end-user revenue. SemiAnalysis (Aug 2026) confirms the sign: Fireworks >40T tokens/day and "good models being open source is good for AI infrastructure," with a new concentration mechanism — Anthropic+OpenAI are only 27% of 2026 net new GW today but should outbid open TaaS / colo / RecSys at $100M vs sub-$30M per MW [1×: SemiAnalysis]. That is *less* bearish frontier labs than the FUD tape and *more* two-sided for neocloud overflow; it does not reduce GPU demand.
- **The Groq LPX licensing deal secures Nvidia's position in SRAM-based inference**, preventing a potential competitive blind spot from becoming a vulnerability while monetizing inference through licensing rather than silicon.
- **Valuation compressed from 45x+ (2024) to ~23x forward P/E at the July trough; the market has since re-rated it to ~25x**, still pricing sustained dominance rather than perfection, but the cheap-multiple leg of the case is partly spent after the +7% one-month move. Any acceleration in Physical AI deployment or sovereign AI contracts creates upside to estimates.
- **Software keeps closing the inference gap**: TileRT persistent-kernel decode (InferenceX) and Dynamo/MLPerf v6.0 gains show same silicon delivering multi-fold tok/s/user via software, reinforcing CUDA/system moat vs specialist inference ASICs ([[Research/2026-08-10 - NVDA TileRT Ultra-High Interactivity InferenceX - deep-dive]], [[Research/2026-08-05 - NVDA BEP Inference Specialists vs System Moat - deep-dive]]).

## Bear Case
- **Hyperscaler custom ASICs (Google TPU v7, Amazon Trainium, Microsoft Maia) mature enough to break GPU dominance for inference workloads.** TPU v7 at ~70% cost reduction, Trainium at 30–40% better price-performance. The two best frontier models already run majority inference on non-Nvidia hardware. ASIC growth at 44.6% CAGR outpaces GPU growth.
- **TSMC fabrication concentration (Taiwan Strait geopolitical risk) creates existential supply vulnerability.** A military conflict or severe natural disaster in Taiwan would cripple GPU production for 12–24+ months with no viable alternative foundry at scale.
- **Algorithmic efficiency (Muon, TurboQuant, quantization) reduces GPU demand per workload faster than workload proliferation.** Trillion-parameter models now run on Apple Silicon hardware. If local/edge compute achieves state-of-the-art inference, cloud GPU demand erodes.
- **Physical AI ROI disappoints near-term**: "ChatGPT moment for robotics" stalls due to regulatory hurdles, "physical hallucination" problems, slow enterprise deployment timelines. The TAM expansion narrative delays by years while valuation embeds it today.
- **China export revenue never materializes despite policy relaxation.** $4.5B charge already taken. Huawei Ascend roadmap (950PR shipping Q1 2026, 950DT Q4 2026, 960 in 2027, 970 in 2028) with in-house HBM and 750K-unit 2026 volume now provides a concrete domestic alternative: ByteDance $5.6B order proves enterprise willingness to migrate. Atlas 950DT SuperCluster (520K chips, 524 EFLOPS FP8, Q4 2026) targets hyperscaler-scale deployments. ~$50B addressable market increasingly likely permanently lost regardless of US policy.
- **Market share erosion accelerates from 75% toward 60%** as ASIC software ecosystems mature and AMD's ROCm improves. Revenue growth decelerates even with TAM expansion.
- **The Groq LPX deal signals that GPUs are structurally suboptimal for dedicated inference**: Nvidia cancelled Rubin CPX and licensed Groq's SRAM architecture instead. Jensen frames this as inference market segmentation (premium-priced, low-latency tokens for high-value use cases like software engineering copilots vs throughput-optimized batch inference) rather than GPU inferiority. But cancelling a planned inference silicon product in favor of third-party licensing validates that GPU architecture alone cannot serve all inference market segments.

## Catalysts
- **Q2 FY2027 earnings (Aug 26, 2026):** Q1 delivered $81.6B (+85% YoY) vs the $78B guide with GAAP GM 74.9%; Q2 guided $91B, street $93–95B: a guide-only print would be the first deceleration evidence
- **Vera Rubin cloud availability (H2 2026):** AWS, Google Cloud, Microsoft, OCI, CoreWeave, Lambda, Nebius deployments
- **Cosmos world model enterprise adoption:** BMW, Mercedes-Benz, Hyundai production deployments, new OEM announcements
- **Mercedes-Benz 2026 CLA launch:** First production car shipping Nvidia's full Alpamayo AV stack: proof-of-concept for automotive Physical AI
- **Sovereign AI deal expansion:** Additional NATO/allied government commitments beyond current $30B base
- **Spectrum-X/Quantum-X CPO platforms ship H2 2026:** Validates networking as a material growth vector
- **Newton/Isaac Lab-Arena adoption metrics:** Developer traction data for open-source robotics frameworks
- **Feynman platform roadmap (expected late 2026/2027 announcement):** Next-generation architecture maintaining annual cadence
- **TSMC CoWoS near-balance signal (2026-08-11)**: 5.5×-reticle CoWoS HVM with ~98–99% yields; capacity "very close" to demand: first supplier-side near-balance print ([[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]). Eases (does not eliminate) packaging as sole growth governor; watch whether Rubin Ultra / Kyber re-tightens it.
- **InferenceX / MLPerf apples-to-apples benchmark (Q3 CY2026):** first independent same-convention print of the ASIC-vs-GPU TCO gap: Nvidia committed verifiable Rubin numbers, Google TPU v7 and AMD MI455X UALoE72 submissions expected; resolves the bull/bear ASIC-parity debate currently argued on vendor benchmarks, and is the dated falsifier for the workload-envelope framing in §Industry Context. (±)

## Risks
**Financing-layer OBS (Sep 2026 SemiAnalysis):** Nvidia disclosed ~$530B gross off-balance-sheet guarantees (from ~$184B prior quarter) across supply/capacity commitments (~$279B, primarily memory), LPS/guarantees (~$108.5B incl. SB Energy PORTS-Pike / OpenAI campus), debut AI cloud agreements (~$36B AICP take-or-pay floors), and ~$20B datacenter leases signed for third-party reassignment. Consensus reads Cisco-PTSD circular financing; the source ledger is asymmetric credit-anchor manufacturing so Neoclouds can raise without Gigascaler IG offtake — heads: full-margin GPU sale plus revenue share above the floor; tails: floors keep operators solvent unless a correlated collapse overwhelms Nvidia cash generation. Current ~6.5 GW backstops remain a small share of planned AI IT additions; binding risk named is leadership loss to competing chips hitting both sides of the coverage ratio, not a cyclical air pocket alone. [1×: SemiAnalysis Backstop Universe] *(propagated 2026-09-17)*

1. **TSMC concentration:** Single foundry dependency on geopolitically exposed Taiwan; no viable alternative at equivalent process node for 2+ years
2. **Custom ASIC competition:** Google TPU v7, Amazon Trainium, Microsoft Maia closing inference cost gap; ASIC software ecosystems improving faster than consensus expects
3. **Algorithmic efficiency overshoot:** Compound efficiency gains (Muon 35% + TurboQuant 6x + quantization) could eventually overwhelm Jevons Paradox, reducing aggregate GPU demand. The 2026-08-30 split: hardware tokens/watt is already in the factory 3× line; active-param collapse at a frozen bar and tokens-per-completed-task are not. Inference serving of last-year-frontier is where a 6B-active mix shift hits; training of the next teacher is where it does not.
4. **HBM supply constraints:** SK Hynix (~60% share); Samsung HBM4 golden yield ~80% (Aug 2026, from ~50%) eases the single-source risk and opens Rubin Ultra dual-sourcing; 16-Hi stack yields of ~44% still constrain production volume
5. **China export uncertainty:** $4.5B charge taken; H200 at 25% tariff/50% volume cap; China may reject imports; ~$50B market at risk. Domestic alternatives (Huawei Ascend) shipping at scale: 950PR Q1 2026 (750K units planned), in-house HBM, ByteDance $5.6B committed, full roadmap through 2028 (970 targeting 4 ZettaFLOPS FP4)
6. **Physical AI timeline risk:** If robotics/AV deployment is slower than the simulation layer suggests, the TAM thesis delays while valuation embeds it
7. **Inference architecture disruption:** Groq LPX deal signals GPUs may not be optimal for dedicated inference; SRAM-based and TPU-based architectures could capture inference revenue
8. **Valuation requires sustained execution:** ~25x forward P/E on ~$394B FY2027 consensus revenue (+82%) embeds a further ~43% ramp to ~$564B FY2028 consensus; any deceleration compresses the multiple sharply in a cyclical semiconductor industry
9. **Tariff/trade policy uncertainty:** Broader US trade policy volatility (145% China tariffs on other goods) could disrupt supply chains and customer purchasing behavior
10. **NVLink scale-up moat erosion via the SerDes plateau:** Per [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]], NVLink's 11× scale-up bandwidth gain (NVLink 1.0→5.0) came almost entirely from 10× SerDes speed (20G→200G), not lane count, and SerDes is plateauing (224G was hard; true 448G uni-directional uncertain, Rubin resorts to a bi-directional workaround). Copper scale-up hits a ~2-meter reach wall capping world size to 1-2 racks. CPO removes that constraint and gives hyperscaler / AMD scale-up fabrics four independent bandwidth-scaling vectors (fiber × baud × modulation × WDM) versus copper's single grinding lever: a structural opening to close the NVLink gap later-decade. Partially offset by Nvidia's own scale-up CPO lead (Quantum-X 200G-MRM in production disproves the NRZ-only notion) and Kyber rack density (144 GPU packages). The risk is to NVLink's *durability* as the scale-up moat, not near-term positioning. Sharpening (2026-08-16): the hyperscaler ASIC fabrics (TPU ICI/OCS, Trainium) are already *latency*-competitive with NVLink [1×: SemiAnalysis] and contest the scale-up layer at pod scale (Ironwood 9,216-chip superpod) by trading per-link bandwidth for domain scale + reconfigurable routing, so NVLink's durable edge narrows to switched any-to-any bandwidth for *dynamic* (MoE/RL) communication, not a uniform lead (§Industry Context → ASIC rack catch-up). InferenceX Q3 CY2026 is the falsifier.
11. **Third-party AI infrastructure financing cycle**: Aug 2026 MOUs with Apollo/BlackRock/Blackstone/Brookfield/GS/KKR target >$500B third-party capital (optional ~$125B Nvidia backstop) ([[Research/2026-08-12 - NVDA - Nvidia 500B AI Infrastructure Financing Platforms - news]], [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]). Constructive for deployment velocity *if* underwriting standards hold; Stratechery/Damodaran frames map railway-style leverage and Situational Awareness blow-up as path-dependent ruin risks when conviction is funded with maximal leverage ([[Research/2026-08-12 - NVDA - Risky Business Stratechery AI Financing - news]], [[Research/2026-08-12 - NVDA AVGO MRVL NOW - Damodaran Situational Awareness Blow-up - news]]). Watch utilization, residual value, and non-CUDA inference offtake share.
    - *2026-08-15 Temple 8 inversion* ([[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]): GPUs fail the toll-road / energy / CRE underwriting triad: useful life debated, residual value untested in a downcycle, cash-flow counterparties mostly unprofitable. The $500B is a design target, not a committed fund and not NVDA revenue; even full execution covers less than one year of ~$570B 2026 AI debt / ~$850B DC capex [1×: Temple 8]. Self-interest qualifier: the vendor promoting residual-value durability is the vendor whose ASP depends on lenders believing it. This is a *financing-layer* challenge rather than a CUDA/Omniverse challenge. NVDA has **no `## Conviction Triggers`** to touch-check.
    - *2026-08-15 TSPA ODM-money bottleneck* ([[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]): a fifth financing tranche sits on Foxconn–Quanta–Wistron–Wiwynn working capital + Taiwan bank *group concentration*. Consignment vs ODM-owned GPU is the swing: if ODMs buy GPUs, bank caps can gate shipment velocity of an already-allocated GPU. Challenges treating an order booked / CoWoS reserved as a delivered rack [1×: TSPA].

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-3 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (reflexivity, expectations, Perez) · [[Industry - Semiconductors]] (#2, #14, #18) · [[Lens - Value Layer Monopoly]] · [[Lens - Automation & AI Readiness]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *The defining paradox: every fundamental print confirmed the bull while every marginal signal moved bear.* Confirms: Q1 FY27 $81.6B (+85%), Q2 guide $91B, Rubin VR200 on schedule (Q3 ship/Q4 volume), CPO switches on schedule, all-three-vendor HBM4 qualified, sovereign +80%, hyperscale now only ~50% of DC mix. Bears: **China = zero share** (Jensen, GTC: Bear Case #5 realized; >2M latent H200 orders = unpriced optionality), OpenAI Jalapeño shipped (Jun 24) + DeepSeek designing its own chip (Jul 7) = two customers-turned-designers in two weeks, **B200 rental rates -31% in 3 weeks**, Meta excess-compute admission, DeepSeek V4 trained on Huawei+Cambricon (first frontier-class non-CUDA training run: dual falsifier hit on Insight #1), Kyber/Rubin-Ultra 2028-delay report (denied). Result: worst major chip stock YTD (+3.65%) at ~20–22x fwd, the cheapest name in the AI complex.
	- *VLM infrastructure-toll vs #14 reverse-reclassification*: the CUDA toll layer holds for training; the inference layer is fragmenting to ASICs (custom ASIC sales +45% 2026 vs GPU +16%). Hypothesis: NVDA's countermove is buying the adjacent layers: ≥$6.5B photonics stakes (LITE/COHR/MRVL/Corning/Ayar) locking laser supply through 2027, $20B Groq absorption segmenting inference, platform envelopment as defense. Test: share path 87%→75% (thesis) vs →60% (bear) reads at each quarter's DC print.
	- *#18 price-vs-volume decomposition*: volume signals (sold out, $91B guide) and price signals (rental deflation toward $2.50–3.00 by Q4) now point opposite ways; the marginal GPU-hour is deflating while the average is contracted. The thesis's unexercised-pricing-power insight weakens first at the margin.
	- *Industry-Semis #8 · architecture transition remaps the bottleneck + VLM §3 · toll is workload-conditional [added 2026-08-16]*: the ASIC "catch-up" deletes the NVLink requirement rather than matching it: rack→pod as the unit (Ironwood 9,216-chip superpod on ICI+OCS [1×: Google/TrendForce]), a compiler-scheduled torus substitutes for switched any-to-any when comms are static, and chip+compiler+model co-design closes a loop merchant buyers can't. Hypothesis to test (not verdict): the CUDA/NVLink toll holds *inside* dynamic-comms + paradigm-flexible workloads and is bypassed *outside* them (owned, static, at-scale); TCO degradation negative inside the co-designed envelope, unbounded at high interactivity. Disconfirm cue: this is a bear-leaning refinement that cuts against the house bull, so weight it. Single falsifier: InferenceX Q3 CY2026 (Rubin + TPU v7 + MI455X, same convention).
	- *Governance/process flags (from this pass, not the models)*: thesis has **no Conviction Triggers section** (stress-test flagged the gap); the 2026-04-23 stress-test "reassess medium→low" flag was overridden by the 2026-05-22 portfolio-alignment upgrade **without being resolved**; a fresh `[!question] 2026-04-27` callout on Insight #3 (Warp) remains unaddressed; Key Metrics stale ($217/$5.3T vs ~$197/$4.8T).
	- Management & Culture [MC-1] · gates: Gate 1 pass (AI optionality feed intact); Gate 2 partial at ~25x: GPU units priced, Omniverse ARR still unmodeled, Physical AI slogan already consensus.
	- Management & Culture [MC-2] · incentive duration: Huang ~3.5% single-class, 100% PSU CEO on rev/OI/rTSR not product volumes; zero 18-month open-market buys vs ~$2.9B 10b5-1 sales.
	- Management & Culture [MC-3] · information-hop count: 36 documented DRs (Oct 2025 internal list) not the 50–60 lore; hop-zero is Huang-personal, meetings-as-I/O is the current OS.
	- Management & Culture [MC-5] · operating-margin threshold: talent gravity consensus (3.7% turnover, 40% referral); they give away software to protect 70%+ GPU GM rather than attack low-margin P&L.
	- Management & Culture [MC-6] · bureaucratic entropy: 42k heads is the attractor; cadence + turnover are the fighting mechanism, unproven as a durability claim past Huang.
	- Management & Culture [MC-7] · product vs matrix: functional/product form 8× the ~5,000 matrix ceiling; 55→36 DR compression is not a §4 matrix→product pivot (never matrix); AI-era $5.14M rev/employee is the ceiling-raising hypothesis.
	- *Generalist [G-14] · Jevons / cheap compute unlocks workload Y [added 2026-08-22]*: Fireworks >40T tokens/day plus economically-used open models (GLM 5.3 / Kimi K3) is the volume channel; hypothesis still consistent with infrastructure demand, not a conviction move (per [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]]). 2026-08-30: the product of η_hw × η_size × η_tok is the job-count hurdle (~6–9×/yr); mix-shift onto 6B-active hits inference serving of last-year-frontier, not training of the next teacher (per [[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]]).
	- Generalist [G-6]/[G-13]/[G-11] + Industry #8 [added 2026-08-27]: AgentX stresses software-like monopoly characteristics and the mispriced variable as agentic systems-software velocity / TTFI, not FLOPs; KV/routing/offload remaps the bottleneck vs raw GEMM. Hypothesis: the toll holds inside CUDA-upstream agentic serving and is contested on ATOM-only peaks and still-unbenchmarked TPUs. Per [[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]].
- *Generalist [G-3] · cyclic gap vs secular commoditization [added 2026-08-22]*: do not apply mean-reversion to a step-function era clock. Next era (multi-day / multi-copy autonomy) should re-widen the closed-lab gap; falsify if that initial gap does not re-widen or open TaaS ROI converges on $100M/MW.
- **Disconfirming check** (evidence-updated): the models split: toll-layer/VLM says the training moat is intact and now cheaply priced; reflexivity/#18 says the inference-fragmentation trend is compounding (Jalapeño → DeepSeek → Google 4-partner chain) faster than consensus models. Single falsifiers, dated: **MLPerf Training v5.0 (Fall 2026)**, the stress test's own kill trigger, with adverse leading indicators (Helios on track, OpenAI 1GW MI450 2H26); B200 rental path through Q4; Meta's late-July capex guide. The outside view: no company has held >80% of a $400B+ market through a customer-verticalization wave: the thesis must beat that base rate with CUDA's workload-generality, which is exactly what DeepSeek V4-on-Ascend just dented. Action item: write a Conviction Triggers section and resolve the stress-test flag before the next print. The [MC-6] entropy / [G-10] new-venture-destruction base rate is not beaten by Huang-legend reputation: 42k-person functional form plus meetings-as-I/O and key-person concentration must show dated cadence-hold (Rubin→Feynman) and a modeled software line, or the optionality-capture premium is consensus quality already in the 25x.

## Related Research
- [[Research/2026-09-17 - NVDA - Apple NVLink Fusion M8 Baltra Servers - news]]: Apple NVLink Fusion / M8 Baltra servers
- [[Research/2026-09-17 - NVDA - NVIDIA DSX MaxLPS Tokens Per MW - news]]: DSX MaxLPS tokens-per-MW framing
- [[Research/2026-09-17 - NVDA NBIS - CoreWeave Multi-Rack Vera Rubin NVL72 - news]]: CoreWeave multi-rack Vera Rubin NVL72 bring-up
- [[Research/2026-09-17 - NVDA NBIS - MLPerf Vera Rubin First Peer Review - news]]: MLPerf Inference v6.1 — Vera Rubin first peer-reviewed numbers
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]

- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]

- [[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]]: utilisation hurdle ~6–9× jobs/yr; mix-shift is inference-serving, not training
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]

- [[Research/2026-08-28 - AVGO NVDA - OpenAI Jalapeno InferenceX First Results - news]]

- [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]

- [[Research/2026-08-28 - NVDA NBIS MRVL 000660 - AWS 2M GPUs NVHBM Vera Expansion - news]]

- [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: deal-mechanics companion to [[Macro & Technology/Sustainability of AI Capex]]; maps NVDA's 5 concurrent financing seats (OpenAI equity $30B, CRWV ~13%, Valor GPU-fund anchor LP ~$1.9B, Crusoe capacity option ~$150M, $500B platform MOUs) + $3.5B site guarantees + offered-not-entered "up to 25%" RV support; ~$250B Piketon lease-guarantee talks [web, unconfirmed]
- [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]]: SemiAnalysis/Nishball: Nvidia deliberately under-prices (cost- not value-based); SOCAMM 60%-margin memory lever (socketed LPDDR, non-antitrust vector); ~40% Rubin server-price headroom (capex/watt flat $37.4→$38.1/W despite ~2x TDP); value-based GPU-rental ceiling ~$9.63-12.25/hr vs ~$4.92 cost floor; "central bank of AI" restraint; ceiling = Trainium/TPU diversification (Mythos not on Nvidia)
- [[Research/2026-04-19 - Huawei Ascend Roadmap - news]]: Huawei three-year Ascend roadmap (950PR Q1 2026 with in-house 128GB/1.6 TB/s HBM, 950DT Q4 2026 at 144GB/4 TB/s, 960 in 2027, 970 in 2028 targeting 4 ZettaFLOPS FP4), 1.6M dies in 2026, ByteDance $5.6B order, Atlas 950DT SuperCluster 524 EFLOPS FP8, CUDA-compatible stack: China bear case strengthens from "developing" to "shipping at scale"
- [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]]: CEO interview: ASIC margins ~65% vs NVDA ~70%, $100B+ upstream supply commitments, Triton built on CUDA, Groq as market segmentation, China 7nm sufficiency argument, $30B OpenAI + $10B Anthropic investments
- [[Research/2026-03-28 - NVDA - Gemini Omniverse Canvas]]: Comprehensive Physical AI analysis: Omniverse architecture, PhysX 5 SDK, Warp benchmarks (8x–669x), Cosmos platform, competitive landscape, hardware-software co-optimization
- [[Research/2026-03-28 - Nvidia PhyX and Physical AI]]: Claude deep-dive: PhysX competitive dynamics, full-stack vertical integration thesis, partnership conversion strategy, Havok/MuJoCo/Drake/Brax/Genesis comparative analysis
- [[Research/2026-03-28 - NVDA - Omniverse and PhysX in Physical AI]]: Grok analysis: PhysX evolution from gaming to industrial simulation, Newton differentiable physics
- [[Research/2026-01-07 - NVDA - Nvidia CES 2026 Summary]]: CES 2026: Vera Rubin platform, Alpamayo AV stack, GR00T robotics, Jetson T4000, DLSS 4.5, Mercedes-Benz 2026 CLA
- [[Research/2026-03-28 - AI - Gemini AI Ecosystem Canvas]]: AI ecosystem: Muon optimizer (35% training acceleration), TurboQuant, open-source model parity, agentic AI TAM ($5.4B→$236B)
- [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]]: Full TurboQuant deep-dive: ≥6× KV cache compression at zero accuracy loss; 70B/128K context: ~200GB → ~45GB (~78% reduction, 3× H100s → 1× H100); Morgan Stanley/JPM/Wells Fargo invoke Jevons Paradox; 12× serving capacity scaling validates Risk #3 compound-efficiency bear case
- [[Research/2025-11-27 - HBM4 Breakthroughs and Yields]]: HBM4 vendor yields; SK Hynix ~80% HBM3E yields; Samsung ~50% HBM4; stack yield mathematics
- [[Research/2025-11-01 - DRAM HBM Competitive Dynamics]]: TurboQuant KV cache compression; memory triopoly pricing power; Jevons Paradox in compute demand
- [[Research/2025-08-09 - Performance vs Standardization]]: NVLink 7x PCIe bandwidth; CXL limitations for AI; silicon photonics role
- [[Research/2025-07-15 - Data Center Liquid Cooling]]: Liquid cooling transition from optional to mandatory as GPU power density increases
- [[Research/2026-01-17 - Semis - Gemini AI Compute HBM Canvas]]: HBM shortage, inference economics, Jevons Paradox in compute demand
- [[Research/2025-11-27 - Semis - Gemini HBM4 Market Canvas]]: HBM4 architecture roadmap and manufacturing trajectory
- [[Theses/SNDK - SanDisk]]: HBF technology for Nvidia Rubin; AI storage demand thesis
- [[Theses/285A - Kioxia]]: NAND supply linked to AI infrastructure buildout
- [[Theses/PLTR - Palantir]]: Joint Sovereign AI OS Reference Architecture
- [[Theses/AVGO - Broadcom]]: Custom ASIC design partner for hyperscalers; complementary not competitive positioning
- [[Theses/LITE - Lumentum]]: EML laser and CPO supplier; Nvidia $2B investment with capacity lock-out rights
- [[Theses/IQE - IQE]]: III-V epitaxy chokepoint beneath silicon photonics supply chain
- [[AI Bubble Risk and Semiconductor Valuations]]: Nvidia valuations; custom silicon erosion risk (TPU, Trainium, Maia); CUDA moat analysis; $650B annual revenue requirement
- [[Sectors/Semiconductor Capital Equipment]]: Sector-level WFE thesis: CoWoS capacity 35K→130K wafers/month driving advanced packaging equipment TAM ($17.5B by 2028), complexity-driven supercycle (equipment revenue per wafer start structurally increasing)
- [[Compute & AI Compute Accelerators]]: Sector Note with cross-thesis dynamics
- [[Research/2026-04-23 - NVDA - Stress Test]]: 6/10 Bull assumptions 🔴: share erosion on Bear trajectory, Taiwan tail 3x consensus, $50B China loss structural, Jevons vs compound efficiency contested, valuation prices flawless execution, no Conviction Triggers section
- [[Research/2026-04-23 - NVDA - CUDA Moat and Omniverse Upside - deep-dive]]: General-purpose CUDA vs. application-specific ASICs (AI architecture has shifted 4x in 3yr; ASIC re-spin every cycle, CUDA absorbs workloads via preserved ABI Pascal 2016 → Rubin 2026); integration-cost differential 100-1000x (400+ CUDA-X libraries, 6M developers at GTC 2026, LiGen SYCL-port empirical evidence, Amazon explicitly funds Anthropic engineers to replicate what CUDA gives away); Omniverse + OpenUSD as unpriced call option on ~$600B industrial software TAM (Core Spec 1.0 Dec 2025 Linux Foundation, GTC 2026 Cadence/Dassault/PTC/Siemens/Synopsys coalition, Siemens Digital Twin Composer on Omniverse, DSX/Mega/Physical AI Data Factory Blueprints)
- [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]: Vera standalone CPU validates three-computer architecture CPU extension; reasoning-flagship 5/5 scoring on 9-metric framework; un-modeled merchant CPU TAM expansion
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: Hopper/A100 useful-life extending to 7-8yr (installed-base ASP durability); Anthropic 72% gross margin floor; partial rebuttal on stress test's Jevons-vs-efficiency 🔴 assumption
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: indirect Rubin 2026 volume-ramp risk via Samsung/Hynix HBM Japanese PR/BARC supply disruption
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Vera Rubin HBM4 split ~70% SK Hynix / ~30% Samsung / 0% Micron initial; HBM supply risk corroboration (single-supplier dependency for Rubin first-shipment quarters); JEDEC 720→775→900µm height relaxation pushes hybrid bonding to HBM5+ 24-Hi (2029-2030): HBM4/4E remains MR-MUF; Rubin Ultra HBM allocation likely shifts toward dual-source parity if Samsung 1c yield clears 70%
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 1 anchor; UPSIZE Medium→12-14% (highest-ROIC compounder 60%; cohort laggard +64% 1Y; CUDA + Omniverse $600B option)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: SerDes plateau frames a structural risk to NVLink's scale-up moat (added Risk #10); offset by Nvidia's own Quantum-X 200G-MRM CPO lead + Kyber density. Scale-up CPO is the real later-decade TAM; opening for AMD/hyperscaler scale-up fabrics
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: SemiAnalysis memory supercycle: HBM content step-ups (Blackwell→Rubin +~50%, Rubin Ultra 288GB→~1TB) validate platform memory scaling; "memoryflation" a modest AI-server BoM cost
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: Vera (2x Grace, custom SMT Olympus core) + Bluefield-4 (Grace+ConnectX-9, KV-cache→NAND "third network") expand per-rack silicon content; risk: Grace Neoverse-V2 branch-predictor bottleneck currently slows AI workloads on GB200/GB300 until Vera ships
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis "Nvidia the most prepared": procurement-as-moat (pre-locked majority of N3 logic + HBM + components; Jensen 2025 Korea trip secured DRAM): with power available but silicon scarce, secured supply = deployed-compute share; corroborates Supply-Chain-Depth-as-independent-moat
- [[Research/2026-08-12 - NVDA - Nvidia 500B AI Infrastructure Financing Platforms - news]]: >\$500B third-party compute financing platforms; optional 25% backstop
- [[Research/2026-08-12 - NVDA - Risky Business Stratechery AI Financing - news]]: Railway/1873 analogy for AI financing leverage path-risk
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]: AI-factory financeability / residual-value underwriting framework
- [[Research/2026-08-11 - NVDA Superposition Open Weights Execution Share - deep-dive]]: Open weights expand deployers; CUDA as accumulated production cost not syntax
- [[Research/2026-08-10 - NVDA TileRT Ultra-High Interactivity InferenceX - deep-dive]]: TileRT ~3× tok/s/user vs traditional engines on B200 decode path
- [[Research/2026-08-05 - NVDA BEP Inference Specialists vs System Moat - deep-dive]]: Inference specialists vs system moat; Dynamo software compounding
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]: Rubin vs GB200 inference TCO / software readiness checklist
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]: SpaceXAI GW ramp + Microsoft offtake as new demand stack entrant
- [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]]: Kyber rack memory economics: HBM \$/GB vs LPDDR share shift
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]: GOOGL 2026 capex \$195–205B demand confirmation
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]: Rubin Ultra HBM despec toward 8-Hi / capacity coordination
- [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]
- [[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]
- [[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]
- [[Research/2026-08-12 - 6981 VICR - MLCC AI Demand Price Hikes Premiums - news]]
- [[Research/2026-08-12 - NVDA AVGO MRVL NOW - Damodaran Situational Awareness Blow-up - news]]
- [[Research/2026-07-21 - TSM NVDA PhotonCap Kimi K3 MoE Memory Load - deep-dive]]
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]
- [[Research/2026-07-26 - QCOM NVDA MU PhotonCap Three Memory Wall Routes - deep-dive]]
- [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]
- [[Research/2026-07-28 - NVDA AMD PhotonCap Rack Split Optics Paypoints - deep-dive]]
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]]
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]
- [[Research/2026-08-07 - GOOGL Gemini Decline GCP Financialization - deep-dive]]
- [[Research/2026-08-10 - BRKR TMO BEP AI Science Lab Measurement Moat - deep-dive]]
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]
- [[Research/2026-08-13 - NVDA NBIS - CoreWeave Q2 104B Backlog - news]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]
- [[Research/2026-08-13 - NBIS NVDA - Nebius Q2 5GW Power Target - news]]
- [[Research/2026-08-13 - NBIS CRWV - Economics of a Neocloud Unit Model - deep-dive]]
- [[Research/2026-08-13 - Unitree Humanoid Robotics China Trajectory - deep-dive]]
- [[Research/2026-07-22 - META Infrastructure Culture Reset - deep-dive]]
- [[Research/2026-07-29 - LEGO Modular Datacenter Construction - deep-dive]]
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]
- [[Research/2026-08-06 - ALAB Astera Labs Switch Company Scorpio X - deep-dive]]
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]
- [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]]
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]

- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]
- [[Research/2026-08-14 - SPCX NVDA - xAI 10GW 2027 Compute Target - news]]
- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]
- [[Research/2026-08-14 - NVDA - 800 VDC AI Factories OCP - news]]
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: $500B MOU as GPU-as-financeable-asset inversion; residual-value untested
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM WC / Taiwan bank concentration as delivery choke below the factory SPV
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]: HBF 4-vs-8 GPU benchmark; ICMS/GIDS still the route-around
- [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]]: NVDA–COHR partnership restated as capacity lock-in; FY27 booked / 2028 POs
- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: Feynman pull-forward while Rubin in MP; NVLink→1 PB/s; A16 + SoIC/CoWoS-L/CoPoS; [1×] Digitimes-via-Benzinga rumor

- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: CRWV A100-into-2029 residual-value print; older-gen demand because installed/energized

- [[Research/2026-08-15 - LITE AAOI NVDA - CPO Delay Rumors Crushed - news]]: NVL576 copper-break forcing function; LITE/COHR CPO calendar scale-out 2H26 / scale-up 2027 / deploy 2028

- [[Research/2026-08-15 - TSM NVDA - Microsoft Maia 300 TSMC - news]]: Maia 300 >300k/2027 talks; 30–40% cheaper-to-operate internal; fallback reserves NVDA for paying Azure

- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: $500B financing mixed reviews restated; OCP SiPh-ready + CPO-to-ATE
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: scale-up optical fabric sits on the beyond seat; HBF does not fire any NVDA trigger (none registered for this path)
- [[Research/2026-08-16 - Macro PJM - SemiAnalysis 12B Modeling Mistake - deep-dive]]: PJM $12B overcharge framed as Reserve Requirement Study error, not physical AI-load cost; any NVDA campus still needing PJM interconnection faces overpay/no-queue-acceleration
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: no registered Conviction Triggers; 13F is positioning, not a product print
- [[Research/2026-08-18 - SPCX - 10GW Datacenter Pipeline Feasibility - deep-dive]]: SPCX 10GW feasibility: orbital Starmind AI1 extends the Nvidia demand stack to space (Rubin / "Space-1" exclusive); terrestrial base case 4–6GW YE27 ≈ ~40–50% of global Blackwell output to one customer, vendor-finance-gated
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: Intel SiPho papers reopen the file (A+ vs C+/B- bathtub); NVDA/LITE monolithic DFB+per-λ-SOA MOPA has unusable RIN (~−137 dBc/Hz) vs LITE discrete < −155
- [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]: TSMC H1 US-HQ 75.64% is customer map, not wafer map; Arizona H1 profit is existing fab
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: HBC is a named interposer-skip / near-memory-compute detour; headlines unproven; CoWoS still sold out
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: HBF early form is mixed (+HBM); Google not Rubin is the attach path
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: unnamed large-cap core; no NVDA weight print
- [[Research/2026-08-19 - CBRS NVDA - SemiAnalysis Cerebras CS-4 - deep-dive]]: CS-4 same-silicon decode refresh; SRAM-first niche analogized to Groq LPU, not a ~3× GPU catch-up
- [[Research/2026-08-19 - CBRS NVDA VICR - Irrational Cerebras Supernova - news]]: SuperNova recap is CBRS parametric-yield colour, not an NVDA handle
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: Rubin Ultra 8-Hi 192GB working spec; value migrating to NPO/CPO/CXL/Celestial fabric
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: Quantum-X Photonics listed in Nature Electronics Table 2; not a 2026 product print
- [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]]: cyclic open-vs-closed gap + $100M/MW frontier-token auction confirms Jevons / picks-and-shovels; does not fire a trigger (no `## Conviction Triggers`)
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: NVLink Fusion + $2B as system-content (custom XPU + scale-up + SiPh); no three-party NVIDIA–SK hynix–Marvell program; no NVDA triggers to test

- [[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]]: AgentX 1.0 / InferenceXv3 — CUDA moat as DCP/PCP + upstream recipe velocity + lifecycle integral, not rewrite cost; no NVDA triggers to test
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: Vera Rubin ~20 TB/s HBM4 beachfront ceiling; customer of the memory talks, not a trigger
- [[Research/2026-08-27 - NVDA - Q2 FY27 Earnings Vera Rubin Production - earnings]]: Q2 FY27 $96.2B / DC $89.0B / GM 75% / Q3 $108B ±2% no China DC; Rubin full production, NBIS named
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: NVHBM controller-in-base-die vs HBM4E; Trainium4 Fusion
- [[Research/2026-08-27 - AVGO NVDA 000660 - OpenAI Jalapeno ASIC Hot Chips - news]]: OpenAI Jalapeño Broadcom inference ASIC; InferenceX vs GB200/300 with STP/MTP qualifier
- [[Research/2026-08-27 - NVDA NBIS - Nscale 45B Vera Rubin Anthropic - news]]: Nscale $45B / 6-yr Anthropic Vera Rubin offtake, late 2027
- [[Research/2026-08-27 - 000660 - SK hynix HBM4 12-Hi MP 16-Hi Qual - news]]: SK hynix HBM4 12-Hi MP / 16-Hi qual (memory supply for Rubin)
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: TrendForce memory 47%→68% of CSP capex 2026–27
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: 19-layer AI-infra map: NVIDIA guidance as spreading bottlenecks, not GPU units
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Hot Chips Day 3: Spectrum-X multiplane 1.7× fewer switches; BlueField-4 7.2 Tbps; Jalapeño process/moat
- [[Research/2026-08-29 - NVDA NBIS - Denies Pausing AI Compute Partnership - news]]: Denies ACP pause; July model still in place; $36B commitments as of 26 Jul
- [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]: SEDaily via SammyFans: 8-Hi HBM4E ask at 17–18 Gbps for NVHBM (unverified)
- [[Research/2026-08-29 - NVDA NBIS - AI Rack Density Power Cooling Limits - news]]: Rack-density ceiling is power/failure planning (GB300 142 kW; Rubin 190–230 kW; Kyber ~600 kW)
- [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]]: Nemotron Ultra inside AIP beat frontier on 5 production tasks — AIP-surface colour, not CUDA/Physical-AI
- [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Phase 2 may drop DC carve-outs and tax servers; Risk #9 live as US-DC BOM, not an enacted-rate event
- [[Research/2026-08-30 - NVDA AVGO SPCX - Anthropic MatX Talks Custom Silicon Hedge - news]]: Anthropic-MatX talks shifted to partnership; hedge vs 2027 supply tightness, not a cancelled GPU book
- [[Research/2026-08-31 - SPCX NVDA - Munster 5pct NVDA Revenue Hyperscaler Reclass - news]]: Munster ~5% SPCX of NVDA rev (estimate); Kress Vera lead-partner SpaceXAI w/ Oracle/AWS — mix colour, not CUDA/ASIC answer
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: ACP pause relay + memory GM pressure; Jalapeño efficiency restated
- [[Research/2026-08-31 - NBIS CRWV NVDA - SemiAnalysis Neocloud Security ClusterMAX - deep-dive]]: Neocloud security ClusterMAX adjacency — CUDA/allocation unchanged

- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Nvidia named on Samsung memory LTAs to 2031; 5× spot/LTA is BOM colour for contracted buyers
- [[Research/2026-09-01 - NVDA AVGO MRVL - Meta MTIA 300 Ethernet NIC Accelerator - news]]: MTIA 300 package-integrated 12×800G Ethernet NICs; recsys not a general GPU replacement
- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: MediaTek Fusion/MGX custom-XPU channel + $3.5B convertible; unnamed customers; Fusion-as-containment
- [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]]

- [[Research/2026-09-02 - NVDA 000660 - Rubin CPX Revived With HBM4 - news]]: Kuo — Rubin CPX revived 1Q27 with 168 GB HBM4 (not GDDR7); standalone MGX ETL 1:1 with NVL72
- [[Research/2026-09-02 - NBIS - Nscale 3B IG Debt Package - news]]: Nscale ~$3B IG delayed-draw (JPM/GS) for Ward Co / Madison Co; Rubin inside bank paper; backlog→cash falsifier
- [[Research/2026-09-02 - NVDA NBIS - Anthropic Lambda 35B Nvidia Lease - news]]: WSJ-via-DCD ~$35B / ~350MW Anthropic–Lambda at Hut 8 Beacon Point; Nvidia reported leaseholder (IG landlord + GPU supply)


- [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]]: Feynman-era (~2028) HBM5 planning ceiling; HBM4E already sampling; not a Vera Rubin supplier-mix print
- [[Research/2026-09-03 - 000660 - Hybrid Bonding Roadmap Examined - news]]: HBM still on CoWoS beside SoIC vertical block (3.5D); HBM4 cubes remaining microbump is package-neutral for Rubin mix
- [[Research/2026-09-03 - MRVL - Optics Still Driving AI Business More Than Custom Chips - news]]: MRVL custom ~425M/qtr is not a 2026 ASIC share-erosion event; nearer attach is FY28 NVSwitch/UALink/Celestial ~300M bucket
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Six-layer response-time stack; data-movement share ↑ through 2028; CPO architecture risk on optics BOM
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: Sector-watch Anthropic–Lambda/$35B + Nscale IG; CXMT not near-term HBM4 leak
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: Korea sovereign AI $919B/GW; SK ~2GW Rubin + Naver ~200MW; commoditize-complements read
- [[Research/2026-09-04 - NVDA - Hugging Face 12.93B Acquisition Agreement - news]]: Reported $12.93B Hugging Face acquisition agreement — model-hub / open-source distribution seat beside CUDA stack
- [[Research/2026-09-04 - AVGO - Anthropic Largest XPU Customer FY27 FY28 Roadmap - news]]: Anthropic named largest Broadcom XPU customer on FY27/FY28 roadmap; custom-silicon demand still outstripping supply
- [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]]: Samsung HBM share to 33% Q2 — supplier-mix watch for Rubin/HBM4 qualification path

- [[Research/2026-09-05 - NVDA - DeepSeek Plans 160k Huawei Ascend Cluster - news]]: DeepSeek ≥160k Ascend 950DT inference cluster (GW Inner Mongolia); training still Nvidia-leaning; Huawei capacity bottleneck

- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped Austin/Vik — HF $12.93B as Microsoft+GitHub developer-distribution buy (+$1B retention; $14B→$12.93B step-down); open-model tinkering → compute flywheel colour beside TechTimes primary
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang Optical Round Two factor map — optical −42% avg drawdown is multiple compression not demand break; Spectrum-X Ethernet Photonics partner chain (TSMC/SPIL/TFC/Foxconn + LITE); memory→optics BOM reallocation inside AI system budget
- [[Research/2026-09-06 - NBIS NVDA - H100 Rental Halves to 3.38 Median Specialist Tier - news]]: Three-tier H100 rental; AIMultiple median ~$3.38/hr; Kress bottleneck through FY28 + HBM scarcity marking newest chips — demand-side sold-out tape, not H100 list recovery
- [[Research/2026-09-06 - NBIS - Nscale Seeks 3.5B PreIPO on 103B Book at 30B Cap Peer - news]]: Nscale ~$2B Nvidia strategic into ~194k Vera Rubin contracted GPUs / $30B convert cap — customer-finance flywheel colour, not a Q-print revenue line

- [[Research/2026-09-07 - NVDA NBIS SPCX MRVL - Equity Portfolio Hits 99bn Flywheel - news]]: Equity investments $99bn as of 26 Jul (~14× YoY); flywheel + circular financing / private-mark risk — second correlated AI-cycle exposure

- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA Hot Chips — Spectrum-X multiplane SerDes-lane mapping + BlueField-4 neocloud NIC deepen fabric; Groq+Rubin rack in <1yr answers LPX Outstanding Q toward vertical absorb; Dark Silicon / multi-vendor-disagg-temporary supports Insight #1 co-designed stack; CUDA-on-VLIW skepticism flagged — HIGH/LOW/CLOSE no-touch
- [[Research/2026-09-08 - NVDA AVGO - SemiAnalysis InferenceX TPU Ironwood vs Blackwell - deep-dive]]: SemiAnalysis InferenceX — Ironwood vs Blackwell FP8; up to ~50% better perf/$ @ matched interactivity; TorchTPU software path
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung SF4 50–60% on HBM4 base dies (~15k wpm); Q3 HBM4 rev >3× Q2; captive base-die vs SKH→TSMC
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic $517B / ≥14.8GW decade compute lock; Amazon+Google 11GW majority ASIC; SpaceX ≤$45B; AVGO TPU seat
- [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]]: UBS CoWoS end-2027 capacity →260k wpm; CPO Insertion-2 test bottleneck; CoPoS MP 2028
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — Foxconn $29.14B Aug AI-server record; Anthropic landlord/CMX; Halo Station competitive form-factor

- [[Research/2026-09-10 - 000660 - OpenAI Samsung Next-Gen Chip Joint Production - news]]: OpenAI–Samsung next-gen chip joint production colour; TSMC booked by AMD/Nvidia cited as double-source motive — custom-silicon share context only
- [[Research/2026-09-11 - 000660 - China Ascend HBM Shortage Price Hike - news]]: China Ascend/Cambricon ASP hikes — domestic sub getting more expensive, not a cheap Nvidia substitute
- [[Research/2026-09-11 - NVDA - Australia 2GW Sovereign AI Partners - news]]: Australia sovereign AI program up to 2GW/2027 (8 partners) on DSX — aggregation not fresh order; power binds
- [[Research/2026-09-11 - PLTR NVDA NBIS - Oracle Q1 FY27 Cloud AI Ontology - earnings]]: Oracle Q1 — >300k GPUs delivered (~3×), 850MW adds, RPO $664B / >$30B AI contracts — hyperscaler-cloud offtake

- [[Research/2026-09-12 - SPCX - Mystery CSA 1.11B Month ARR - news]]: SpaceX Communacopia — NVIDIA exclusive relationship + power-as-constraint colour on new ~$1.11B/mo CSA; allocation/partner adjacency only

- [[Research/2026-09-13 - 000660 NVDA - Positron 875M LPDDR vs HBM Inference - news]]: Positron $875M/$5B LPDDR inference ASIC — Atlas >50 racks @ OCI; Register peak-BW still favours Rubin; Asimov pre-tapeout / unverified
- [[Research/2026-09-13 - SPCX NBIS NVDA - Oracle GPU Renewals 20pct Premium - news]]: Oracle Magouyrk — renewing GPUs +20% vs prior contracts; majority 4+ years old; 97.9% util — older-gen re-rent / installed-base duration colour

- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]
- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]
- [[Research/2026-09-13 - MU 000660 NVDA - SemiAnalysis Long Live Short King 4hi HBM - deep-dive]]
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]
- [[Research/2026-09-14 - NVDA CRWV NBIS - Viks AI Buildout Will Continue - news]]
- [[Research/2026-09-15 - SPCX NBIS NVDA - SemiAnalysis Datacenter Moratoriums Mapped - deep-dive]]: SemiAnalysis — US DC moratoriums ~2.3 GW delay; 2026–27 stack intact
- [[Research/2026-09-15 - TSM NVDA AMAT ASML AVGO - Semi Doped Daily Update September 15 - news]]: Semi Doped — AI offtake targets held; advanced-node/CoWoS no-slack through 2027

- [[Research/2026-09-17 - NBIS - Nebius Oct1 On-Demand GPU Price Hike - news]]: Nebius on-demand Nvidia GPU list hike (demand/scarcity colour)
- [[Research/2026-09-17 - NVDA 000660 - Huawei Ascend 960 SuperPoD NPO Roadmap - news]]: Huawei Ascend 960 SuperPoD / NPO roadmap
- [[Research/2026-09-17 - NVDA MRVL - d-Matrix NVLink Fusion MGX Raptor - news]]: d-Matrix NVLink Fusion / MGX Raptor attach
- [[Research/2026-09-19 - NVDA NBIS - NVIDIA B200 Residual Value 158pct - news.md]]: B200 residual value ~158% — installed-base scarcity colour
- [[Research/2026-09-17 - AMAT 000660 - PhotonCap Hybrid Bonding 22 Company Map - deep-dive]]: PhotonCap HB map — Rubin Ultra lower-stack eval + Feynman-2028 SoIC (late logic HB)
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — Ascend 960DT/NPO China colour; CRWV Rubin live; CXL topology soft
- [[Research/2026-09-20 - 000660 MRVL NVDA - TrendForce CoWoS-L Mainstream Through 2028 - news]]: TrendForce CoWoS-L through 2028 — already on CoWoS-L; ~30% high-end GPU units 2026
- [[Research/2026-09-21 - 000660 - Samsung HBM4 80pct Yield Double Output - news]]: Samsung May 12-Hi HBM4E samples to Nvidia; reliability >70% — qualification-queue colour only
- [[Research/2026-09-21 - MRVL - GF SiGe Burlington Optical Capacity Expand - news]]: GF–Marvell Burlington SiGe expand; Register notes NVDA CPO on Spectrum/Quantum + $2B Lumentum/Coherent — ecosystem optics supply

- [[Research/2026-09-22 - DRAM 000660 - CXMT G5 Mass Production 24Gb LPDDR5X - news]]: CXMT G5 LPDDR5X MP — commodity DRAM supply colour; not HBM/Rubin attach
- [[Research/2026-09-22 - MRVL - ECOC 2nm Optical Demos 3.2T CPO - news]]: Marvell ECOC 2nm/CPO demos — denser optical fabric ecosystem backdrop for AI scale-out; not an MRVL BOM share print
- [[Research/2026-09-22 - SPCX - Grok 4.7 Launch Token Pricing - news]]: xAI Grok 4.7 pricing continuity ($2/$6) — inference-demand colour only; not NVDA guide
- [[Research/2026-09-22 - NVDA NBIS - SMM H100 87k Lease Tightness - news]]: SMM East China H100 annual LT ¥87k + ¥100k short-term fail on resource availability — China rerent scarcity colour vs Hopper-glut; not Q3 FY27 China guide add-back

- [[Research/2026-09-20 - NVDA MU 000660 - IA Calm Before Anthropic IPO Storm - news]]: IA Calm — Astra coding share obliterates Anthropic Fabel; second-order GPU FLOPs demand colour; Anthropic IPO desperation tape (leverage colour only)
- [[Research/2026-09-19 - Semis - Semi Doped MPC79 Conway Foundry Origins - deep-dive]]: Semi Doped MPC79/Conway — fabless–foundry wall as deliberate invention (Mead-Conway/MOSIS); industry-structure memory for fabless consumers of TSMC OS
- [[Research/2026-09-23 - NVDA NBIS - Vera Rubin AgentX 30x per MW Claim - news]]: RCR — Nvidia claims Vera Rubin NVL72 up to 30× AgentX tok/s-per-MW vs GB300 (vendor; SemiAnalysis confirm pending); named Nebius deployer
- [[Research/2026-09-23 - NBIS SPCX - Texas TCEQ Data Center Permit Halt - news]]: Texas Tribune — Abbott TCEQ DC permit freeze closes BtM loophole; Texas DC delivery-substrate colour (not GPU cancel)
- [[Research/2026-09-23 - NVDA - Alibaba Zhenwu V900 Q1 2027 Mass Production - news]]: ZeroHedge/TechNode — Alibaba T-Head Zhenwu V900 claims 3× M890; Q1 2027 MP pull-in; independent benches absent; China substitute colour
- [[Research/2026-09-23 - NVDA LRCX - ABF Substrate CPU GPU ASIC Bottleneck - news]]: AllWeather — CPUs join GPU/ASIC for scarce high-end ABF; Rubin board ASP ~$350 / Ultra ~$450 colour; laminator LT→2031
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS via BigGo — 2027 CoWoS demand 2.63M WE (~2×); NVDA 1.29M still #1 but share 60%→49%; YE27 capacity 270k wpm

## Log

### 2026-09-17
- Numbers refresh: 6 metrics updated, 1 material. Largest Δ: EV/Revenue (TTM) 24.5x→17.3x. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260917-005936).md]]
### 2026-04-19 (TSM stress test sync)
- [[Research/2026-04-19 - TSM - Stress Test]]: Taiwan invasion/blockade scenario quantifies -85-95% TSM permanent impairment (not thesis-modeled -30%). NVDA's 100% leading-edge TSMC dependency (Blackwell N3, Rubin N2, Feynman A16) implies 2-4yr Samsung/Intel re-qualification window + permanent customer-share transfer to surviving foundries during outage. Arizona 5-8% of capacity through 2030 does not hedge the tail at AI roadmap horizon — conviction unchanged but NVDA-specific Taiwan tail magnitude re-quantified, binary hedge question (LMT/NOC pair) raised for consideration.

### 2026-04-19 (sync)
- [[Research/2026-04-19 - Huawei Ascend Roadmap - news]]: Propagated to Outstanding Questions (China conditional graduates to confirmed), Bear Case (added 750K-unit 2026 volume, ByteDance $5.6B, Atlas SuperCluster 524 EFLOPS), Risks #5 ("developing" → "shipping at scale"). Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-04-19-1354)]] — conviction unchanged (medium); China $50B revenue line increasingly likely permanently lost.

### 2026-04-16 (sync)
- [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]]: Propagated to Industry Context (ASIC margins ~65%, Triton built on CUDA), Supply Chain (added $100B+ commitment depth + $30B/$10B AI lab investments), Bear Case (Groq reframed as segmentation not inferiority). Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-04-16)]] — conviction unchanged.

### 2026-05-11 (/sync)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Vera Rubin HBM4 ~70/30/0 SK Hynix/Samsung/Micron initial split corroborates HBM single-supplier-dependency Risk; first-shipment quarters disproportionately exposed to SK Hynix Namics EMC contract renewal + Korean photo-materials supply chain. JEDEC 720→775→900µm relaxation keeps HBM4/4E on MR-MUF (pushes hybrid bonding to HBM5+ 24-Hi 2029-2030) — neutral for Rubin/Rubin Ultra cycles. Conviction unchanged — Rubin HBM4 supply concentration risk re-emphasized, no thesis pillar moved.

### 2026-05-12 (/sync)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: **Vera-Rubin NVL72 host CPU is Intel Xeon 6** under the Sept 2025 Nvidia/Intel collaboration (custom x86 plugging into NVLink-72) — first-party validation that Nvidia three-computer architecture has a near-term x86 host path beyond Grace ARM. Strengthens Bull Case three-computer architecture pillar by removing the "ARM-only host" execution dependency for 2026–2027 rack-scale shipments. The $5B Intel equity stake (Dec 2025) becomes a vertical-supply guarantee, not a passive financial position. Conviction unchanged — strengthens host-CPU optionality without re-rating GPU monopoly.
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: **Hyperscaler 2026 capex ~$750B (CreditSights, +67% YoY)** is the demand-pillar datapoint underwriting NVDA's $400–500B revenue trajectory through 2026; NVDA's 60–65% allocation on TSMC CoWoS 35K→130K WPM (2024 → 2026) confirms structural demand-side absorption. Intel EMIB cost arb ($900–1,000 CoWoS Rubin vs "low hundreds" EMIB) introduces marginal-customer packaging-cost competition that affects ASIC peers (AMD MI400, AVGO/MRVL custom) more than NVDA Rubin (locked into TSMC CoWoS-L exclusivity through Feynman 2028). Conviction unchanged — demand pillar and packaging franchise both reaffirmed.

### 2026-04-16
- New research: [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]] — Jensen Huang interview (Dwarkesh Patel): dismisses ASIC threat as "unique instance" (Anthropic), claims no competitor matches Nvidia TCO on benchmarks, ASIC margins ~65% vs NVDA ~70%, $100B+ upstream supply commitments, $30B OpenAI / $10B Anthropic investments confirmed. China bear case strengthened by Jensen's own arguments (7nm sufficiency, energy advantage, Huawei record year). Groq reframed as inference market segmentation, not GPU inferiority. Conviction unchanged.

### 2026-04-16 (NAND sector sync)
- [[Sectors/NAND Memory & Storage]]: SK Hynix H3 architecture (HBF+HBM hybrid with Blackwell) shows 2.69x perf/watt, 18.8x batch size improvement; reduces GPU requirements from 32→2 for equivalent inference — validates Rubin HBF integration path. SanDisk HBF pilot line accelerated 6 months — conviction unchanged, monitor Rubin HBF confirmation.

### 2026-04-15 (cross-thesis sync)
- [SEMICAP sync]: NVDA is primary demand driver for semicap supercycle — TSMC CoWoS 35K->130K wafers/month. Equipment bottleneck widening — conviction unchanged.
- [BESI sync]: HBM4 hybrid bonding yields at ~10% vs >60% needed — supply chain validation but yield risk to HBM4 ramp — conviction unchanged.

### 2026-04-15
- [Full restructure + web research]: Aligned to Thesis Template. FY2026 results ($215.9B, +65%), Vera Rubin in production, sovereign AI $30B (3x YoY), Groq LPX $20B licensing deal (Rubin CPX cancelled), TPU v7 ~70% cost reduction. Share declining from 87% to ~75% — conviction unchanged at medium.

### 2026-04-14
- [ChatGPT/Gemini integration]: CES 2026, HBM4 yields, AI bubble risk, SiPh supply chain added — conviction unchanged.

### 2026-04-13
- [Initial thesis creation]: Synthesized from 3 Gemini canvases + Grok PhysX deep-dive. Cross-thesis links to CoreWeave, Vertiv, BESI confirmed — conviction set at medium.

### 2026-04-22
- Sector re-scoped: Semiconductors & AI Infrastructure → GPU & AI Compute Accelerators (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: replaced stale [[Sectors/Semiconductors]] with [[Compute & AI Compute Accelerators]] in Related Research (aligned with frontmatter sector field and new sector-note sector fill). Conviction unchanged; pure wikilink hygiene.

### 2026-04-23
- Wikilink cleanup: 2026-04-16 NAND sync log entry: `[[Sectors/NAND Flash & Storage]]` → `[[Sectors/NAND Memory & Storage]]` (sector file renamed; rename-only fix preserving log data). Conviction unchanged.

### 2026-04-23 (/sync — orphan linking)
- [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]]: Quantifies the Risk #3 / Bear Case bullet — 78% inference memory reduction on 70B/128K is genuine but analyst consensus (MS/JPM/Wells Fargo) sees Jevons absorbing it via 12× concurrency scaling + context inflation; Cloudflare's "Google DeepSeek moment" framing overstated. Conviction unchanged (medium).

### 2026-04-23 (/stress-test)
- Stress test [[Research/2026-04-23 - NVDA - Stress Test]]: share erosion on Bear trajectory (87%→75% in 2yr, 6pp/yr to 60% by 2028) + Taiwan tail 3x consensus (-85-95% per TSM stress test) + no Conviction Triggers section = structural meta-gap; 6/10 Bull assumptions 🔴, 4/10 🟡, 0 🟢 — conviction weakened: reassess medium→low pending MLPerf Training v5.0 (Fall 2026) kill trigger on AMD MI455X MoE training parity.

### 2026-04-23 (/deepen)
- Deepened Key Non-consensus Insights: reframed CUDA moat around general-purpose programmability vs. application-specific ASICs (AI architecture has shifted 4x in 3 years; ASIC re-spins forced each time while CUDA inherits every new workload); added integration-cost differential insight with CUDA vs TPU vs Trainium comparison table (6M CUDA devs from GTC 2026, Pallas/NKI/C++ required on ASICs per workload, LiGen SYCL port as empirical portability-tax proof); new Omniverse + OpenUSD insight frames Physical AI upside as unpriced call option on ~$600B industrial software TAM (OpenUSD Core Spec 1.0 Dec 2025, GTC 2026 Cadence/Dassault/PTC/Siemens/Synopsys coalition, Siemens Digital Twin Composer launch, DSX/Mega/Physical AI Data Factory Blueprints). Conviction unchanged (medium, flagged M→L per stress test) — the deepen strengthens the bull architecture/Omniverse-upside component but does not resolve the share-erosion/Taiwan/Jevons 🔴 assumptions that drove the flag. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-deepen 2026-04-23-184632)]]

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]: Vera standalone CPU is un-modeled CPU TAM expansion orthogonal to GPU revenue; scores 5/5 reasoning on 9-metric framework — strengthens three-computer architecture Bull Case. Conviction unchanged.
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: GPU useful life extending to 7-8yr (Hopper/A100 cluster re-signs at higher prices) + Anthropic 72% gross margin floor + token-value gap growing faster than efficiency gains — partial counter-ammunition to stress test's 🔴 Jevons-vs-efficiency assumption. Does not resolve Taiwan tail or ASIC share erosion 🔴s. Conviction unchanged (medium, M→L flag remains).
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Indirect 2026 Rubin ramp risk via Samsung/Hynix HBM supply exposure to Japanese PR/BARC. Risk-adjacent, not primary — thesis unchanged; monitor Samsung/Hynix guidance for HBM volume slippage attributed to materials.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: Frontier-lab insider asserts research:pre-train:post-train = 3:1:1 compute allocation — direct empirical refutation of pre-training-is-dead bear case; 1T-parameter "entry ticket" raises GPU-cluster minimum scale 2-3x. Research-bucket compute (3x pre-train) favors flexible CUDA over fixed-function ASICs. Conviction unchanged — strengthens demand-floor and CUDA flexibility insights without resolving Taiwan/share-erosion 🔴s.
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: Gemini Enterprise tokens 10B/min Jan 2026 → 16B/min Apr 2026 (+60% in 3mo); Kurian explicit "more demand than we can possibly meet from all the other AI labs" — supports 2026-2028 GPU under-supply thesis. Anthropic-on-Google-Cloud reframes hyperscaler-customer concentration as multi-cloud reality. Conviction unchanged.
- [[Research/2026-04-22 - Marc Andreessen on Internet Media Fragmentation and Outrage Cycles - video-transcript]]: Tangential AI-bubble macro mention in AyA-influencer/AI-policy framing; no thesis-moving evidence. Conviction unchanged.

### 2026-05-18 (/sync)
- Cross-thesis propagation from [[Macro & Technology/800VDC Adoption]]: New macro report on AI-rack power-architecture transition. NVIDIA is the dominant pull-side actor — Kyber row-rectified ±400V/800V reference (March 2026) sets the spec for Rubin Ultra (300+ kW/rack 2H 2026, 600+ kW/rack 2H 2027); OCP Mt. Diablo sidecar architecture (Meta/Google co-authored) operates as the parallel hyperscaler-aligned standard. Added new chokepoint #4 to §Industry Context Supply Chain Dependencies covering 800VDC rack power architecture — at Rubin Ultra power densities (>2,000A per processor), 48V/54V distribution becomes physically infeasible, making 800VDC mandatory rather than optional. The full six-layer value-chain map and adoption forecast (10-15% of new AI racks 2027 → 65-75% by 2032) is now linked from the thesis. Conviction unchanged (medium, M→L flag from 2026-04-23 stress test stands; architecture transition is supply-chain reality, not Bull-Case acceleration).

### 2026-05-19 (/sync)
- [[Macro & Technology/800VDC Adoption]] amendment: Macro note enhanced 2026-05-19 with two new financial columns (AI-DC Rev/OP exposure %, ROIC/EV-EBIT LTM) across all six Layer tables in §Value chain map and named beneficiaries — provides a quant-screening framework for the ~50 named ecosystem beneficiaries downstream of NVIDIA's Rubin/Rubin Ultra power-roadmap pull. NVIDIA itself is the cause, not an exposure line in the value chain table. Conviction unchanged — quant framework strengthens the §Industry Context Supply Chain chokepoint #4 framing (Tier 1 system-vendor compression to ~6 partners) without altering core demand/share thesis.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-05-22 (/numbers)
- Numbers refresh: 9 metrics updated, 2 material. OpMargin +60.4%→64.0% (+3.6pp); GM +71.1%→74.1% (+3.0pp). Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260522-231058)]]

### 2026-05-22 (/transcript)
- Transcript ingested: Q1 FY2027 — $82B rev (+85% YoY, +20% seq) beat prior Q1 guide $78B by $4B; Q2 guide $91B (+11% seq); GAAP GM recovered 71.1%→74.9%; sovereign +80% YoY across 40 countries / $50T GDP; Vera CPU `$200B brand-new TAM` opens platform-expansion bull driver beyond GPU; $1T Blackwell+Rubin visibility 2025–2027; $80B buyback + dividend 20x to $0.20.
- Signal scan: hedging −30%, specificity +48%, Q&A skepticism = 0 (sell-side capitulation — watch for re-pricing risk). Bull case strengthened across sovereign / software-margins / hyperscaler-capex / valuation-compression drivers. Bear case partially weakened on algorithmic-efficiency reframing to Jevons ("lowest token cost"). Hyperscaler-ASIC + China bear-case risks NOT addressed — gaps. New segmentation (Hyperscale / ACIE / Edge Computing) makes Vera CPU + sovereign visible as discrete growth lines. [[Research/2026-05-22 - NVDA Q1-2027 - earnings]]

### 2026-05-24
- Retro insight: 1w retrospective — Q1 monster beat ($82B vs $78B guide, GM 74.9% recovery, $80B buyback) drew only +1.37% AH then went flat; unreactive-good (×2.0 gap weighting) — sell-side capitulation marker (Q&A skeptical-keyword density = 0) means consensus has fully priced the beat, leaving no immediate flow asymmetry. Next NVDA-direct catalyst is Q2 Aug 26 (post-FMP window per /catalyst 5-23); bridge signals are AVGO Jun 3 (custom-silicon TAM commentary), TSM Jul 16 (wafer allocation), 000660 SK Hynix Jul 29 (HBM4 allocation = single highest-information cross-thesis read). Position attention should rotate to read-across triangulation pre-Q2. [[Research/2026-05-24 - Retrospective 1w - Synthesis]] [[Research/2026-05-22 - NVDA Q1-2027 - earnings]]

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags UPSIZE to 12-14% (highest-ROIC compounder + cohort laggard; relative-strength entry post Q1 FY27 beat) — conviction unchanged (high); sizing call.

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: Added Risk #10 — SerDes plateau (NVLink's 11× gain was 10× SerDes speed, not lanes; 448G uncertain) opens scale-up-fabric competition for AMD/hyperscalers; copper 2m reach wall. Offset by Nvidia's own Quantum-X 200G-MRM CPO lead + Kyber. Conviction unchanged (high) — durability risk to NVLink scale-up moat, not near-term.

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: Vera (2x Grace, custom SMT Olympus core, 1.8TB/s C2C) + Bluefield-4 (Grace+ConnectX-9 co-packaged; KV-cache offload to high-speed NAND = "third network") expand per-rack silicon content — reinforces Vera $200B-TAM bull driver. New concrete risk: Grace's Neoverse-V2 branch-predictor bottleneck (BTB flush >32 regions) is *currently slowing AI workloads on GB200/GB300* until Vera ships. Conviction unchanged (high).

### 2026-06-01 (/sync)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: HBM content step-up (Blackwell→Rubin +~50%, Rubin Ultra 288GB→~1TB) validates platform memory scaling; memoryflation a modest AI-server BoM cost (largely passed through) — conviction unchanged (high).

### 2026-06-03 (/sync)
- [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]]: Propagated to §Industry Context → Value Chain Position — Nvidia's *deliberate* under-pricing (cost- not value-based) is an unmodeled margin lever (SOCAMM ~60% margin, ~40% Rubin server headroom, value-based rental ceiling ~2x cost floor); a counter-weight to the ASIC-share-erosion bear, ceilinged by Trainium/TPU diversification. Conviction unchanged (high).

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: "Nvidia the most prepared" is the article's punchline — pre-locked the majority of N3 logic + HBM + components; Jensen's 2025 Korea memory deal secured cheaper DRAM and offloaded customer procurement pressure. With DC power now in excess but silicon scarce, secured supply (not spec) is the binding near-term differentiator for deployed-compute share — corroborates the existing Supply-Chain-Depth-as-independent-moat insight; Rubin 3NP sits on the binding N3 node. Conviction unchanged (high), marginal.

### 2026-07-09
- Sector re-scoped: frontmatter `sector:` aligned to [[Sectors/Compute & AI Compute Accelerators]] (prior value resolved to no sector note, so sector propagation was silently skipped) — conviction unchanged; metadata hygiene per [[_Archive/Docs/2026-07-09 - Skills Audit Report]].
- Mental models pass: batch-3 evidence sweep populated ## Mental Models — the paradox is the finding: every fundamental print confirms the bull (Q1 +85%, $91B guide, Rubin on time) while every marginal signal moved bear (China ZERO, Jalapeño + DeepSeek chip = 2 customers-turned-designers, B200 rentals -31%/3wks, Meta excess compute); now the CHEAPEST AI name at ~20-22x. Flags: no Conviction Triggers section, unresolved 04-23 stress M→L flag, fresh 04-27 callout unaddressed — conviction unchanged; MLPerf v5.0 (fall) is the kill trigger.

### 2026-07-12
- Numbers refresh: 4 metrics updated, 0 material. Market cap ~$5.3T→~$5.1T (-3.6%); stock price ~$217→~$211; forward P/E ~25x→~23x; gross margin 74.1%→74.2%. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260712-173508)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 0 metrics changed — Market Cap, Stock Price, Forward P/E, FY2026 Revenue, Gross Margin, Operating Margin, and FCF Yield all render identical to prior refresh after rounding; data confirmed stable intraday. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260712-184120)]]

### 2026-07-12 (/deepen --sync-metrics)
- Metrics synced: fwd P/E ~30x→~23x + market cap $4.6T→$5.1T across Summary, Risks #8, FCF-Yield Notes — de-rate below its own growth rate reframed as opportunity. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-deepen-metrics-sync 2026-07-12-203456)]]

### 2026-07-15
- [[Research/2026-06-06 - 800VDC Revolution Part 1 - Datacenter Layout and Equipment Impact - deep-dive]]: Corrected §Industry Context chokepoint #4 — Nvidia's Kyber reference is monopolar 800V (660kW) sitting OUTSIDE Diablo 400, not "±400V/800V"; ±400V is Diablo's default, adopted by Google to reuse the EV 400V chain (650V GaN). The error was introduced by the 2026-05-19 /sync propagating from a macro note that has had it right since 2026-05-18 — a correct source degraded in transit — and self-flagged by contradicting this thesis's own 1200V SiC die-count claim in the same paragraph.
- Conviction unchanged (high): factual correction; Nvidia is the architect of 800VDC, not an exposure to it. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-07-15-173001)]]

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: TSMC Q2'26 beat-and-raise; Wei: packaging capacity "so tight that now it's limiting my customers' growth" + AI demand "multi-year" through 2029-30 — conviction unchanged (high); NVDA's binding growth limit is CoWoS/SoIC allocation, not wafers or demand — watch Rubin-generation packaging-allocation disclosures.

### 2026-08-12
- [[Research/2026-08-12 - NVDA - Nvidia 500B AI Infrastructure Financing Platforms - news]] / Superposition underwriting / Stratechery: financing platforms expand deployable capital but raise leverage/residual-value path-risk — conviction unchanged (high); underwriting standards are the swing variable.
- [[Research/2026-08-10 - NVDA TileRT Ultra-High Interactivity InferenceX - deep-dive]] + inference-specialist panel: software/system compounding still the CUDA defense — conviction unchanged (high).
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]: CoWoS near-balance signal eases packaging governor — conviction unchanged (high); Kyber/Rubin Ultra can re-tighten.
- [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]: AWS 500MW Calvert withdrawal = siting/politics friction not demand destruction — MW conversion risk rises; conviction unchanged (high).
- [[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]: Theseus (Anthropic×Macquarie×GIC) extends sovereign/infra GP off-BS DC financing wave — demand durable, financing structure evolving; conviction unchanged.
- [[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]: Samsung HBM4 ~80% golden yield + AMD MI400 already on Samsung — dual-source optionality into Rubin Ultra; conviction unchanged (high).
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]: ABF materials guidance raise is packaging-content corroboration for AI GPU/ASIC build; conviction unchanged.
- [[Research/2026-08-12 - 6981 VICR - MLCC AI Demand Price Hikes Premiums - news]]: AI MLCC price hikes/LTAs signal power-delivery passives as co-bottleneck with compute — system ASP supportive; conviction unchanged.
- [[Research/2026-08-12 - NVDA AVGO MRVL NOW - Damodaran Situational Awareness Blow-up - news]]: Damodaran SA blow-up is leverage/conviction hygiene lesson — no direct product thesis delta; conviction unchanged.
- [[Research/2026-07-21 - TSM NVDA PhotonCap Kimi K3 MoE Memory Load - deep-dive]]: Kimi K3 MoE memory-load path raises HBM/memory intensity per token — system/memory attach supportive; conviction unchanged.
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]: Rubin vs GB200 inference TCO comparison — system-level TCO still the CUDA/rack moat arena; conviction unchanged.
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]: Helios/composability analysis — software stack remains the displacement gate vs AMD; conviction unchanged (strengthened software framing).
- [[Research/2026-07-26 - QCOM NVDA MU PhotonCap Three Memory Wall Routes - deep-dive]]: Three memory-wall routes (HBM/LPDDR/near-memory) diversify attach — not a CUDA break; conviction unchanged.
- [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]: BEP Helios ~15% spec-lead decay framing — lead must be resupplied by software/system; conviction unchanged.
- [[Research/2026-07-28 - NVDA AMD PhotonCap Rack Split Optics Paypoints - deep-dive]]: Rack-split optics paypoints map NVLink/CPO economics — system ASP supportive; conviction unchanged.
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]]: SerDes-before-CPO tech path — NVLink/optics timing optionality preserved; conviction unchanged.
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]: SPCX 10GW hardware-chain earnings color — incremental neocloud/cluster demand signal; conviction unchanged.
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]: Section 232 polysilicon upstream security — supply-chain policy overlay, not near-term CUDA thesis; conviction unchanged.
- [[Research/2026-08-07 - GOOGL Gemini Decline GCP Financialization - deep-dive]]: GCP financialization / Gemini narrative — hyperscaler mix shift risk, not demand collapse; conviction unchanged.
- [[Research/2026-08-10 - BRKR TMO BEP AI Science Lab Measurement Moat - deep-dive]]: AI science-lab measurement moat panel — adjacent end-market, limited direct NVDA delta; conviction unchanged.
- [[Research/2026-08-12 - NVDA - Risky Business Stratechery AI Financing - news]]: Stratechery 1873/financing map — residual-value puts as margin defense; conviction unchanged (high).
- [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]]: Kyber rack economics — LPDDR bill can exceed HBM; memory mix governor; conviction unchanged (high).
- [[Research/2026-08-11 - NVDA Superposition Open Weights Execution Share - deep-dive]]: Open-weights expand deployers; CUDA as accumulated production cost; conviction unchanged (high).

### 2026-08-13
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]: Spectrum-6 CPO in production/shipping (COUPE); proprietary not multi-vendor — interconnect lock-in — conviction unchanged (high).
- [[Research/2026-08-13 - NVDA NBIS - CoreWeave Q2 104B Backlog - news]]: CoreWeave Q2 $2.58B, $104B backlog, FY raise, $35B debt — neocloud GPU sell-through confirmed; credit/execution residual — conviction unchanged (high).
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon 2026 capex ~$220B (memory-cost driven), AWS constrained through 2027 — demand corroboration; sell-the-guide overlay — conviction unchanged (high).
- [[Research/2026-08-13 - NBIS NVDA - Nebius Q2 5GW Power Target - news]]: NBIS 5 GW contracted / ARR $3.0B — incremental neocloud GPU demand — conviction unchanged (high).
- [[Research/2026-08-13 - NBIS CRWV - Economics of a Neocloud Unit Model - deep-dive]]: source's own wholesale + Rubin-2× put surplus at the layer owner — corroborates VLM, not a new NVDA print — conviction unchanged (high).
- [[Research/2026-08-13 - Unitree Humanoid Robotics China Trajectory - deep-dive]]: Unitree cost-curve playbook is physical-AI demand color, not a CUDA/HBM datapoint — conviction unchanged (high).
### 2026-08-14
- [[Research/2026-07-22 - META Infrastructure Culture Reset - deep-dive]]: Meta tokens/$ + tribal SKUs; custom MI450X can nuke AMD volume — CUDA still default until CI parity — conviction unchanged (high).
- [[Research/2026-07-29 - LEGO Modular Datacenter Construction - deep-dive]]: DSX/Omniverse as factory twin, not a CUDA print — conviction unchanged (high).
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]: KDA/MLA + leftover-HBM DRAM tier — efficiency ≠ less silicon ([G-14]) — conviction unchanged (high).
- [[Research/2026-08-06 - ALAB Astera Labs Switch Company Scorpio X - deep-dive]]: Scorpio-X is intra-rack PCIe switch optionality, not an NVLink kill — conviction unchanged (high).
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]: chiplet NoC IP is a UCIe-layer renter — no CUDA implication — conviction unchanged (high).
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]: PhotonCap L3/L4 rent vs L1/L2 insourceable — contracted-rate catch-up, not FCF-burn — conviction unchanged (high).
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]: exclusive-NVDA declaration + vendor-finance closer — GW print ≠ duration — conviction unchanged (high).
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]: $500B MOUs uncommitted; XPV $29B is AVGO lease backstop; CUDA ≠ bankable residual — conviction unchanged (high).
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]: 8-Hi ~192GB vs 12-Hi ~384GB; bit-supply ≤1.63×; bottleneck → NVL576 interconnect — conviction unchanged (high).
- [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]]: last-mm VPD/MLCC as board-current bottleneck — Kyber/800V path, not GPU share — conviction unchanged (high).
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]: nodal deliverability/contract term is the priced power variable — GPU demand floor intact — conviction unchanged (high).
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]: MI455X first N2 GAAFET GPU — hardware roadmap, software gating still binds — conviction unchanged (high).
- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]: Nvidia “stable HBM supply” + next-gen co-dev inside $500B SK Group deal — supply security, not CUDA — conviction unchanged (high).
- [[Research/2026-08-14 - SPCX NVDA - xAI 10GW 2027 Compute Target - news]]: Musk 1.4GW→10GW end-2027 on Vera Rubin; $30–50/W → $300–500B claim — GW ≠ CSA duration — conviction unchanged (high).
- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]: EDN/Wccftech N2 20k→100k wpm YE26 (50% rumor) — not TSMC IR — conviction unchanged (high).
- [[Research/2026-08-14 - NVDA - 800 VDC AI Factories OCP - news]]: 800 VDC OCP with MSFT/GOOGL + 80 firms; Rubin MGX production 2H26 — path confirmation — conviction unchanged (high).
- [[Macro & Technology/Humanoid Robotics Supply Chain]]: physical-AI pillar confirmed as an OPTION, not earnings — Thor design wins (Agility/BD/Figure/Amazon) + Isaac/Cosmos/GR00T sim moat intact, but $48M 2028 humanoid-chip TAM (TrendForce) vs $5T-2050 narratives and 97% of units on non-NVDA silicon — conviction unchanged (high).
### 2026-08-15
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: $500B MOU is a non-binding attempt to recast GPUs as a financeable asset class; Temple 8 inverts the toll-road triad — financing-layer challenge, not CUDA — conviction unchanged (high).
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM WC / bank-group concentration can gate rack shipments below CoWoS/GPU allocation — conviction unchanged (high).
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]] / [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]]: HBF tape-out + COHR capacity lock-in are adjacency, not a software-moat delta — conviction unchanged (high).
- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: Feynman R&D/supply-chain pull-forward onto A16 while Rubin in mass production; NVLink >1 PB/s cluster-scale; [1×] rumor, no CUDA/ASIC delta — conviction unchanged (high).
- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: CRWV A100-into-2029 at an “attractive price” is residual-value / second-cycle color, not CUDA — no Conviction Triggers section — conviction unchanged (high).
- [[Research/2026-08-15 - LITE AAOI NVDA - CPO Delay Rumors Crushed - news]]: NVL576 must break copper across multi-rack reach; supplier CPO calendar on-track — corroborates Spectrum-X H2 2026 catalyst, not a new ship-event — conviction unchanged (high).
- [[Research/2026-08-15 - TSM NVDA - Microsoft Maia 300 TSMC - news]]: Maia 300 scale-intent (tens of k → >300k/2027) touches Bear ASIC / OQ incremental-vs-migration; fallback keeps scarce GPUs for paying Azure — no trigger section — conviction unchanged (high).
- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: $500B residual-value debate + OCP SiPh-ready restated; no CUDA/ASIC share print — conviction unchanged (high).
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: T5 vendor-finance template maps NVDA's 5 concurrent financing seats + escalating instrument ladder; enriches Risk #11 but adds no funded-WACC delta — conviction unchanged (high). Flag: no Conviction Triggers section exists to register the financing-cycle risk.
- Metrics synced: 20 figures updated across 7 sections (FMP primary; web for hyperscaler capex, AVGO AI guide, Q2 date/street). Stock re-rated ~$211→~$225 (~$5.5T, ~25x fwd) since mid-July, partly retiring the over-punishment framing. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-16
- Synthesis (ASIC rack catch-up + TCO-by-workload-envelope; anchor [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]] + web-verified Ironwood 9,216-chip superpod): deepened §Industry Context — ASICs *delete* the NVLink requirement (pod-not-rack + compiler-scheduled ICI/OCS + chip-compiler-model co-design), not match it; TCO negative inside the co-designed envelope, 1.5–3× behind Rubin same-workload, unservable at high interactivity. Sharpened OQ + Risk #10, added InferenceX Q3 CY2026 catalyst + Mental Models (#8 / VLM workload-conditional toll) — conviction unchanged (high): bounds the ASIC threat and concedes the static-workload catch-up at once; still no `## Conviction Triggers` section to register it. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-08-16-163059)]]

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: beyond-seat HBF adds memory-access traffic to optical scale-up — SAM amplification, not a Rubin/board print — conviction unchanged (high).
- [[Research/2026-08-16 - Macro PJM - SemiAnalysis 12B Modeling Mistake - deep-dive]]: 2025–27 $12B PJM overcharge attributed to summer-only thermal ratings + Storm Elliott clustering, not AI MW; interconnection still unaccelerated — conviction unchanged (high).
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: 13F positioning around memory/SpaceX/Cerebras — no NVDA trigger registered — conviction unchanged (high).
- [[Research/2026-08-18 - SPCX - 10GW Datacenter Pipeline Feasibility - deep-dive]]: SPCX terrestrial 10GW ≈ ~4M GB300 (~40–50% of global Blackwell to one customer) on Nvidia vendor finance — frenzy demand-concentration tell [G-4]; orbital "Space-1" extends exclusivity but is 2029+ — demand-positive, financing-quality watch, conviction unchanged (high).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit; Gate 2 partial at ~25x and meetings/key-person anti-signals block Strong. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: Intel CPO papers are alive and still a C+/B- vs NVDA A+ clock-forwarded bathtub; NVDA/LITE MOPA RIN unusable — conviction unchanged (high).
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: Qualcomm HBC is a named CoWoS/HBM-interposer detour (AI250 2027); BEP will not underwrite the 133 TB/s headlines — CUDA/software tax stays with the platform — conviction unchanged (high).
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: HBF-only is low-applicability; Google/Meta attach, not Rubin baseline — conviction unchanged (high).
- [[Research/2026-08-19 - CBRS NVDA - SemiAnalysis Cerebras CS-4 - deep-dive]]: CS-4 doubles tok/s/user on WSE-3; GPU decode still 20–40× behind on SA stack, not ~3× — Groq OQ analogized, not answered — conviction unchanged (high).
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: 8-Hi + NVL576 absorb density cut; binding constraint is already data movement — conviction unchanged (high).
- ⚡ Trigger hit: none registered (NVDA has no `## Conviction Triggers` section). Flag-only.
### 2026-08-22
- [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]]: Fireworks >40T tokens/day and $100M/MW vs sub-$30M/MW auction confirm Jevons / picks-and-shovels; public-bench catch-up is cyclic, not secular commoditization of the intelligence premium — conviction unchanged (high).
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: Fusion + $2B is system-content attach, not a CUDA/trigger print; no three-party program — conviction unchanged (high).

### 2026-08-25
- [[Macro & Technology/AI Supply-Demand Considerations to 2030]]: NVDA owns the configuration valve between the HBM and power gates (GB/kW per package ~doubles at Rubin Ultra 1TB when watts bind); token-supply cap ~3x/yr vs ~5-9x demand keeps the shortage into 2028; watch HBM4 cost pass-through + inventory-days as the energised-vs-shipped tell — conviction unchanged (high).

### 2026-08-27
- [[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]]: agentic production traffic expands the systems surface (KV lifecycle, routing, DCP/PCP) where CUDA-adjacent upstream stacks iterate weekly; GB300 lifecycle revenue/MW leadership when wide-EP/disagg is live — supports Insight #1, does not prove permanent tok/s monopoly — no triggers registered — conviction unchanged (high).
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: beachfront-limited HBM + decode-bound inference support the system-budget shift already in the 8-Hi / NVL576 research — conviction unchanged (high).
- [[Research/2026-08-27 - NVDA - Q2 FY27 Earnings Vera Rubin Production - earnings]]: Q2 $96.2B beats $91B guide; Rubin full production with NBIS named; Q3 $108B ±2% ex-China DC — conviction unchanged (high).
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: Fusion NVHBM moves controller into HBM base die — containment of custom XPUs, not a CUDA trigger — conviction unchanged (high).
- [[Research/2026-08-27 - AVGO NVDA 000660 - OpenAI Jalapeno ASIC Hot Chips - news]]: OpenAI inference ASIC is Broadcom-built 700W HBM4; Pareto not an apples-to-apples CUDA-kill (STP vs MTP) — conviction unchanged (high).
- [[Research/2026-08-27 - NVDA NBIS - Nscale 45B Vera Rubin Anthropic - news]]: $45B Anthropic/Nscale Rubin offtake from late 2027 — demand print, not Q2 revenue — conviction unchanged (high).

### 2026-08-28
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]: TrendForce 68% memory CSP HW capex + Bloomberg NVIDIA >15% early-2027 server hike (memory-driven) — ASP pass-through — conviction unchanged
- [[Research/2026-08-28 - AVGO NVDA - OpenAI Jalapeno InferenceX First Results - news]]: OpenAI Jalapeño InferenceX 1.5–1.9× work/W vs GB200/300; YE26 deploy; keeps buying NVIDIA — multi-source not swap — conviction unchanged
- [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]: NVHBM moves controller into HBM base die; Annapurna first collaborator / Trainium4 Fusion — Fusion lock-in around XPUs — conviction unchanged
- [[Research/2026-08-28 - NVDA NBIS MRVL 000660 - AWS 2M GPUs NVHBM Vera Expansion - news]]: AWS plans 2M additional NVIDIA GPUs 2027–28 (Rubin/Blackwell Ultra) plus NVHBM on Trainium4 / Vera / 100k IL6 gov — demand expand not substitute — conviction unchanged

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: PhotonCap 19-layer map inverts NVIDIA guidance as a system-level tell (memory/packaging/optics/power/grid/construction), not a GPU-unit or SiPh-adoption print; dedicated gaps at layers 13–15 and 17 — no registered triggers — conviction unchanged (high).
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Spectrum-X multiplane (512×200G / 8 planes vs 64×1.6T = 102.4 Tbps) trades reliability + 1.7× fewer switches (optics TAM headwind) and 1.9× multi-tenancy; BlueField-4 7.2 Tbps is scale-in; Jalapeño is process/moat (9-month tapeout, Rust-like HDL, 128/rack >1 PB ≈ VR200 NVL72), not a CUDA-kill — no triggers registered — conviction unchanged (high).
- [[Research/2026-08-29 - NVDA NBIS - Denies Pausing AI Compute Partnership - news]]: Spokesperson: July ACP model 'still in place and continues to evolve due to high demand'; $36B typically 6-yr take-or-pay / revenue-share as of 26 Jul; Kress 'paid twice' (hardware + rental share) intact; WSJ tenant-approval / antitrust-worry claims remain unverified — no registered triggers — conviction unchanged (high).
- [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]: Unverified SEDaily: Nvidia asked Samsung for 8-Hi HBM4E at 17–18 Gbps for NVHBM instead of 12-/16-Hi; controller-in-base-die claims ~+30% BW / ~−15% power; NVL72→NVL576 cluster-scale rationale — supports Fusion custom-memory control, not a trigger — conviction unchanged (high).
- [[Research/2026-08-29 - NVDA NBIS - AI Rack Density Power Cooling Limits - news]]: DCK: ceiling is electrical engineering + failure planning, not chip count; modal enterprise 11 kW vs GB300 NVL72 142 kW, Rubin NVL72 unofficial 190–230 kW, Kyber ~600 kW 2H27; air impractical >~50 kW; 54 VDC copper wall ~200 kW; Rubin already ships 800 VDC, Vertiv/Schneider/Eaton/Delta commercial 2H26 — no triggers — conviction unchanged (high).

### 2026-08-30
- [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]]: Nemotron Ultra inside AIP beat frontier on 5 production tasks in 24h — AIP-surface colour, not CUDA/Physical-AI — no NVDA triggers — conviction unchanged (high).
- [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Commerce weighing Phase 2 that drops DC carve-outs and taxes servers; Risk #9 live as US-DC BOM, not a China-export or enacted-rate event (25% Phase 1 remains the only cited rate) — no registered triggers — conviction unchanged (high).
- [[Research/2026-08-30 - NVDA AVGO SPCX - Anthropic MatX Talks Custom Silicon Hedge - news]]: Anthropic-MatX talks shifted to partnership; multi-chip (Nvidia+Google) kept; hedge vs 2027 supply tightness, not a cancelled GPU book; Colossus 1 >220k Nvidia — CUDA-vs-ASIC Q live — conviction unchanged (high).
- [[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]]: 6–9× job hurdle to fill the fleet; Qwen 6B-active is an inference-mix risk, training still wants the teacher — Jevons OQ live, no registered triggers — conviction unchanged (high). Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-sync 2026-08-30-151400)]]

### 2026-08-31
- [[Research/2026-08-31 - SPCX NVDA - Munster 5pct NVDA Revenue Hyperscaler Reclass - news]]: Munster ~5% SPCX / Hyperscaler reclass is estimate; Kress Vera lead-partner SpaceXAI is company colour — no NVDA triggers — conviction unchanged (high)

### 2026-09-01
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Relays WSJ/Reuters ACP pause + memory-driven GM cut / growth-trails-demand; vault denial note still stands ([[Research/2026-08-29 - NVDA NBIS - Denies Pausing AI Compute Partnership - news]]); Jalapeño 1.5–1.9× work/W restated — conviction unchanged (high).

### 2026-09-01
- [[Research/2026-08-31 - NBIS CRWV NVDA - SemiAnalysis Neocloud Security ClusterMAX - deep-dive]]: SemiAnalysis neocloud-security ClusterMAX — tenant trust colour, not CUDA/HBM — conviction unchanged (high).
- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Nvidia named as a Samsung LTA customer through 2031 — Risk #4 HBM-supply insurance, not a Rubin mix; 5× spot/LTA is a BOM advantage vs uncontracted buyers [1×: SEDaily]. No NVDA triggers — conviction unchanged (high).
- [[Research/2026-09-01 - NVDA AVGO MRVL - Meta MTIA 300 Ethernet NIC Accelerator - news]]: Meta MTIA 300 puts 12×800G Ethernet RDMA NICs in-package (1.2 TB/s, no PCIe); <0.5% GEMM hit vs >20% claimed on conventional GPU; 3.9× faster comms on 150B recsys / 40 accelerators [1×: Meta via Converge Digest]. Supports ASIC-envelope / recsys static-comms read; article itself: not a general GPU replacement. CUDA/AgentX / InferenceX Q unmoved. No NVDA triggers — conviction unchanged (high).
- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: Expanded MediaTek partnership puts custom XPUs on pre-validated NVLink Fusion into MGX; Nvidia takes $3.5B MediaTek convertibles [web: datacenterknowledge.com]. Fusion-as-containment / AI-infrastructure GTM; no named XPU customer, licence undisclosed. Distinct from 26–29 Aug NVHBM notes. No NVDA triggers — conviction unchanged (high).

### 2026-09-02
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Trailing P/E ~34.3x→~27.4x. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260902-215358)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260902-214900)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260902-213824)]]
- Numbers refresh: 6 metrics updated, 0 material. Largest Δ: Forward P/E ~25x→~23x. Snapshot: [[_Archive/Snapshots/NVDA - Nvidia (pre-numbers 20260902-213115)]]
- [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]]: Platform-defined cHBM (controller/interface as common multi-supplier spec) moves design premium toward NVDA while MoL can rebuild switching cost — mechanism on 26 Aug disclosure, not new demand; no triggers — conviction unchanged (high).
- [[Research/2026-09-02 - NVDA 000660 - Rubin CPX Revived With HBM4 - news]]: Kuo supply-chain — CPX revived 1Q27 with 168 GB HBM4 / ~full Rubin compute / 2,300 W; GDDR7 HBM-sparing thesis retired; Groq/CPX OQ still open on confirmation — conviction unchanged (high).
- [[Research/2026-09-02 - NBIS - Nscale 3B IG Debt Package - news]]: Ward County IG package explicitly finances GB300 + VR200 Vera Rubin (~275MW IT) — Rubin already inside bank paper, not only offtake math — conviction unchanged (high).
- [[Research/2026-09-02 - NVDA NBIS - Anthropic Lambda 35B Nvidia Lease - news]]: WSJ-via-DCD ~$35B / ~350MW Anthropic–Lambda at Hut 8 Beacon Point with Nvidia as reported leaseholder (IG landlord + GPU supply); extends ACP/financing seat, not chip-sale-only — conviction unchanged (high).

### 2026-09-03
- [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]]: HBM5 numbered targets are Feynman-era planning, not a Rubin mix print.
- [[Research/2026-09-03 - 000660 - Hybrid Bonding Roadmap Examined - news]]: HBM4 cubes remaining microbump; 3.5D CoWoS+SoIC package-neutral for Rubin.
- [[Research/2026-09-03 - MRVL - Optics Still Driving AI Business More Than Custom Chips - news]]: MRVL custom ~425M/qtr not a 2026 NVDA share event.

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Bottlenecks stack (shipment vs deployment clocks); data-movement share of system economics rises through 2028 — interconnect/optics BOM + CPO architecture risk, not GPU-shortage residual — conviction unchanged (high).
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: Sector-watch restates Anthropic–Lambda ~$35B + Nscale IG package; CXMT not a near-term HBM4 supply leak — conviction unchanged (high).
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: Korea $919B / GW sovereign program + SK ~2 GW Rubin / Naver ~200 MW; open-source = commoditize complements — multi-year infrastructure, not budget-whim — conviction unchanged (high).
- [[Research/2026-09-04 - NVDA - Hugging Face 12.93B Acquisition Agreement - news]]: TechTimes — Nvidia reported $12.93B Hugging Face acquisition agreement after OpenAI-prompted CEO sell narrative; ecosystem distribution seat, not a chip-sale print — conviction unchanged (high).
- [[Research/2026-09-04 - AVGO - Anthropic Largest XPU Customer FY27 FY28 Roadmap - news]]: Anthropic largest AVGO XPU customer; FY27/FY28 roadmap demand still ahead of capacity — custom hedge beside CUDA, not 2026 GPU share loss — conviction unchanged (high).
- [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]]: Samsung HBM share jumps to 33% Q2 (SEDaily) narrowing vs SK Hynix — multi-supplier HBM4 path watch, not a qualification flip — conviction unchanged (high).

### 2026-09-05
- [[Research/2026-09-05 - NVDA - DeepSeek Plans 160k Huawei Ascend Cluster - news]]: Bloomberg via MC — DeepSeek plans ≥160k Huawei Ascend 950DT for inference at GW Inner Mongolia DC; still Nvidia for training; fulfilment >1yr on memory/capacity caps — China substitute real but split-stack; no NVDA triggers — conviction unchanged (high).

### 2026-09-06
- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — Hugging Face confirmed $12.93B framed as GitHub-style developer access / open-model→compute flywheel; $1B retention + $14B→$12.93B step-down colour — conviction unchanged (high).
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang — optical sleeve −42% is rates/cash-burn/layer-local headlines not demand break; Spectrum-X CPO partner chain named; HBM Density Peak → interconnect/optics budget shift — conviction unchanged (high).
- [[Research/2026-09-06 - NBIS NVDA - H100 Rental Halves to 3.38 Median Specialist Tier - news]]: H100 rental split marketplace/specialist/hyperscaler; median ~$3.38/hr; Huang/Kress sold-out through FY28 reinforced on demand, price signal is HBM scarcity on H200/B200 — no NVDA triggers — conviction unchanged (high).
- [[Research/2026-09-06 - NBIS - Nscale Seeks 3.5B PreIPO on 103B Book at 30B Cap Peer - news]]: Reported ~$2B Nvidia strategic in Nscale ~$3.5B pre-IPO at $30B convert cap vs ~103B Anthropic-heavy book / ~194k Vera Rubin GPUs — systems financing colour — conviction unchanged (high).

### 2026-09-07
- [[Research/2026-09-07 - NVDA NBIS SPCX MRVL - Equity Portfolio Hits 99bn Flywheel - news]]: TNW/CNBC — NVDA equity book $99bn (26 Jul); ~$48bn public/~$48bn private; SPCX ~$21bn, NBIS $2bn, MRVL $2bn photonics sleeve; flywheel vs Burry/Cuban circularity — conviction unchanged (high).

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: Spectrum-X multiplane + BlueField-4 deepen fabric; Groq+Rubin <1yr vertical absorb vs parasite disagg; Dark Silicon supports co-designed stack — conviction unchanged (high).
- [[Research/2026-09-08 - NVDA AVGO - SemiAnalysis InferenceX TPU Ironwood vs Blackwell - deep-dive]]: InferenceX Ironwood vs B200/B300 — up to ~50% better FP8 perf/$; TorchTPU external path; CUDA-moat stress but disagg/FP4 still NVDA — conviction unchanged (high).
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung SF4 50–60% on HBM4 base dies for Rubin/AVGO/AMD sockets — base-die supply colour, not a GPU share print — conviction unchanged (high).
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic $517B/14.8GW lock — majority GW Amazon+Google ASIC; NVDA residual via neocloud/HBM — demand confirm with share-mix dilution — conviction unchanged (high).
- [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]]: UBS CoWoS →260k wpm end-2027; CPO test Insertion-2 bottleneck; packaging/tool lead times bind GPU attach timing — conviction unchanged (high).

### 2026-09-10
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — Foxconn Aug sales $29.14B (+52% YoY) on Nvidia AI-server assembly + Europe orders; Anthropic corridor-nine landlord + Kioxia XL1 CMX ties; AMD Halo Station workstation form-factor answer (not rack-share) — conviction unchanged (high).
- [[Research/2026-09-10 - 000660 - OpenAI Samsung Next-Gen Chip Joint Production - news]]: OpenAI exploring Samsung as next-gen accelerator source beside TSMC (speculative) — share/capacity colour, not a CUDA or data-center print — conviction unchanged.

### 2026-09-11
- [[Research/2026-09-11 - 000660 - China Ascend HBM Shortage Price Hike - news]]: China AI silicon cost crisis (950DT >¥250k; grey HBM several×) weakens cheap-China-sub narrative — no NVDA triggers — conviction unchanged (high).
- [[Research/2026-09-11 - NVDA - Australia 2GW Sovereign AI Partners - news]]: TechTimes/TNW — AU named coordinated sovereign program ≤2GW/2027 (Firmus/Sharon/IREN/CDC et al.) on DSX; “up to” aggregates priors; AEMO queues 2–5yr — platform colour, no programme capex — conviction unchanged (high).
- [[Research/2026-09-11 - PLTR NVDA NBIS - Oracle Q1 FY27 Cloud AI Ontology - earnings]]: ORCL Q1 FY27 — 300k+ GPUs (~3× Q4), 850MW, Cloud IaaS +121%, RPO $664B / >$30B AI (prepay/BYOH) — demand/offtake colour — conviction unchanged (high).

### 2026-09-12
- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]: CoreWeave $5B + GB300 NVL72 / Exemplar Cloud / MLPerf Blackwell Ultra stack validates demand-through-neocloud; OpenAI–Samsung custom silicon + Luna undercuts DeepSeek pricing = inference competitive colour — conviction unchanged.
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]: PhotonCap Quantum Map ranks NVDA #2 (24.5) on real-time decoding / NVQLink / CUDA-Q — investable quantum is component/decode layer not pure-play QPU; buying NVDA *for* quantum not rational at ~$5.6T — conviction unchanged (flag: still no Conviction Triggers).
- [[Research/2026-09-12 - SPCX - Mystery CSA 1.11B Month ARR - news]]: SPCX mystery CSA session notes NVIDIA exclusive + power constraint — GPU-allocation/partner colour only; no NVDA revenue-mix or Rubin print — conviction unchanged (high).

### 2026-09-13
- [[Research/2026-09-13 - 000660 NVDA - Positron 875M LPDDR vs HBM Inference - news]]: Positron LPDDR inference raise + Atlas@OCI — Bear #7 / ASIC-inference colour; Register math still Rubin-favourable; Asimov unverified — conviction unchanged (high).
- [[Research/2026-09-13 - SPCX NBIS NVDA - Oracle GPU Renewals 20pct Premium - news]]: ORCL Magouyrk +20% re-rent on majority-4y+ GPUs @ 97.9% util — older-gen duration/re-rent demand overlay — conviction unchanged (high).

### 2026-09-17
- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]: OBS guarantees $184B→$530B (AICP $36B / LPS $108.5B / leases $20B) framed as asymmetric credit-anchor manufacturing for Neoclouds, not Cisco-PTSD circular financing — conviction unchanged (strengthens financing-layer Risk framing; no NVDA trigger).
- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]: Same InferenceX dashboard best-vs-best puts GB300 NVL72 ~9.7–11.9× tokens/$ vs TPU7x at interactive speeds (Peeled Apple config critique) — conviction unchanged (strengthens system-moat / Cheap Chip Trap cost leg; volume leg still open).
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]: Semi Doped 11 Sep — ORCL OCI hyperscaler peer print + Positron/Ayar funding pulse + MSFT 38 GW/2032 demand floor; supply-chain bottleneck colour — conviction unchanged.
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]: Korea sovereign AI leaves optical interconnect unnamed (GPU+HBM named); bill lands on US optics/CPO stack behind NVIDIA allocation — conviction unchanged.
- [[Research/2026-09-13 - MU 000660 NVDA - SemiAnalysis Long Live Short King 4hi HBM - deep-dive]]: SemiAnalysis 4-hi HBM as best $/bandwidth for inference once capacity threshold met; Rubin Ultra already 192GB/8-hi; supplier ~10% $/GB premium needed — conviction unchanged (supports HBM-supply easing / Memory Model).
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]: TrendForce Weekly Radar — GPU Balanced while DRAM/HDD/ABF Very Tight; bottleneck migrating off GPU lead-time — conviction unchanged.
- [[Research/2026-09-14 - NVDA CRWV NBIS - Viks AI Buildout Will Continue - news]]: Amodei frontier-pacing essay ≠ medium-term hardware/capex short (competitive/China/inference long-tail filters) — conviction unchanged.
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]: Soft adjacency only (QCOM/AMZN/CRDO/CBRS memo); no NVDA trigger — conviction unchanged.
- [[Research/2026-09-17 - NVDA NBIS - MLPerf Vera Rubin First Peer Review - news]]: StorageReview MLPerf v6.1 — Vera Rubin first peer-reviewed inference tables (vs company-framed 10x) — conviction unchanged.
- [[Research/2026-09-17 - NVDA NBIS - CoreWeave Multi-Rack Vera Rubin NVL72 - news]]: CoreWeave IR — multi-rack Vera Rubin NVL72 operational bring-up (narrower than demand-print) — conviction unchanged.
- [[Research/2026-09-17 - NVDA - NVIDIA DSX MaxLPS Tokens Per MW - news]]: Wccftech — DSX MaxLPS as tokens/MW lever vs hard MW ceiling — conviction unchanged (marketing until operator fixed-budget print).
- [[Research/2026-09-17 - NVDA - Apple NVLink Fusion M8 Baltra Servers - news]]: Wccftech — Apple eyes NVLink Fusion for M8 Baltra enterprise servers (not pure ASIC share-erosion) — conviction unchanged.

### 2026-09-18
- [[Research/2026-09-15 - SPCX NBIS NVDA - SemiAnalysis Datacenter Moratoriums Mapped - deep-dive]]: SemiAnalysis Moratoriums Tab — US 2026–27 delivery substrate intact (+38 GW 2027 barely moves; delayed MW out-year-skewed) — offtake/capacity-stack fear de-rated — conviction unchanged (high).
- [[Research/2026-09-15 - TSM NVDA AMAT ASML AVGO - Semi Doped Daily Update September 15 - news]]: Semi Doped 15 Sep — Hock Tan AI revenue targets unchanged through Anthropic-pacing selloff; AWS/MediaTek/Google TPU contest TSMC 3nm/2nm/CoWoS with no slack through 2027 — offtake/foundry-floor colour — conviction unchanged (high).
- [[Research/2026-09-17 - NBIS - Nebius Oct1 On-Demand GPU Price Hike - news]]: Nebius on-demand Nvidia GPU list +17–21% Oct 1 — installed-base scarcity / Hopper–Blackwell still clearing higher list — conviction unchanged (high).
- [[Research/2026-09-17 - NVDA 000660 - Huawei Ascend 960 SuperPoD NPO Roadmap - news]]: Huawei Ascend 960DT pulled to Q1'27 + NPO SuperPoD (~288 GB HBM/chip; ~1 PB SuperPoD) — China system bet / HBM-content colour, not Nvidia-parity print — conviction unchanged (high).
- [[Research/2026-09-17 - NVDA MRVL - d-Matrix NVLink Fusion MGX Raptor - news]]: d-Matrix Raptor joins NVLink Fusion + MGX (Astera connectivity) — Fusion attach expands for inference XPUs; fabric-share signal vs UALink/Ethernet scale-up — conviction unchanged (high).

### 2026-09-19
- [[Research/2026-09-19 - NVDA NBIS - NVIDIA B200 Residual Value 158pct - news]]: B200 residual value ~158% print — installed-base scarcity / residual-value colour supporting neocloud GPU financing collateral; not a new offtake or CUDA moat print — conviction unchanged (high).

### 2026-09-20
- [[Research/2026-09-17 - AMAT 000660 - PhotonCap Hybrid Bonding 22 Company Map - deep-dive]]: PhotonCap HB map — demand-side delay amplifier (Rubin Ultra eval toward lower stacks) + late SoIC adopter (Feynman 2028); not an HB-equipment proxy — conviction unchanged (high).
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — Huawei Ascend 960DT Q1’27 + Hi-ONE NPO = China substitute/optical colour (not CUDA break); CoreWeave $3B convertibles as Vera Rubin clusters live; Morris CXL dismissal = soft platform-memory topology colour — conviction unchanged (high).
- [[Research/2026-09-20 - 000660 MRVL NVDA - TrendForce CoWoS-L Mainstream Through 2028 - news]]: TrendForce — NVDA already on CoWoS-L; ~30% high-end GPU unit growth 2026; CoWoS-L holds mainstream vs EMIB-T through 2028 (scarcity reframed as duration, not EMIB displacement) — conviction unchanged (high).

### 2026-09-21
- [[Research/2026-09-21 - 000660 - Samsung HBM4 80pct Yield Double Output - news]]: Samsung provided 12-Hi HBM4E samples to Nvidia (May); reliability-eval yields >70% — HBM4E customer-qualification queue colour only; no Rubin/SKU allocation — conviction unchanged (high).
- [[Research/2026-09-21 - MRVL - GF SiGe Burlington Optical Capacity Expand - news]]: GF–Marvell Burlington SiGe expand for pluggable/NPO/CPO; Register notes NVDA already ships CPO on some Spectrum/Quantum + $2B each into Lumentum/Coherent — optics ecosystem supply build, not an MRVL switch BOM print — conviction unchanged (high).

### 2026-09-22
- [[Research/2026-09-22 - DRAM 000660 - CXMT G5 Mass Production 24Gb LPDDR5X - news]]: CXMT G5 LPDDR5X MP — commodity DRAM supply colour; not HBM/Rubin attach or guide — conviction unchanged (high).
- [[Research/2026-09-22 - MRVL - ECOC 2nm Optical Demos 3.2T CPO - news]]: Marvell ECOC 2nm/CPO slate — denser optical fabric / copper-reach ecosystem backdrop; not MRVL switch BOM or Rubin interconnect print — conviction unchanged (high).
- [[Research/2026-09-22 - SPCX - Grok 4.7 Launch Token Pricing - news]]: xAI Grok 4.7 pricing continuity — inference-demand colour only; not an NVDA China/guide print — conviction unchanged (high).
- [[Research/2026-09-22 - NVDA NBIS - SMM H100 87k Lease Tightness - news]]: SMM East China H100 annual LT ¥87k (first at/above ¥75–85k band) + ¥100k short-term fail on resource availability — China rerent scarcity colour vs Hopper-glut; not Q3 FY27 China DC guide add-back — conviction unchanged (high).


### 2026-09-23
- [[Research/2026-09-20 - NVDA MU 000660 - IA Calm Before Anthropic IPO Storm - news]]: Astra coding share vs Anthropic Fabel + Anthropic IPO delay/desperation frame — second-order bullish coding-driven GPU demand colour; not a guide/China print — conviction unchanged (high).
- [[Research/2026-09-19 - Semis - Semi Doped MPC79 Conway Foundry Origins - deep-dive]]: MPC79/Mead-Conway origin of dimensionless design rules + MOSIS — soft foundry-separation memory for fabless NVDA; no node/CoWoS print — conviction unchanged (high).
- [[Research/2026-09-23 - NVDA NBIS - Vera Rubin AgentX 30x per MW Claim - news]]: RCR — Nvidia AgentX claim Vera Rubin NVL72 up to 30× throughput/MW vs GB300 at 160 tok/s/user on DeepSeek V4 Pro (vendor; confirm pending); July production; Nebius named deployer — InferenceX/MW colour only — conviction unchanged (high).
- [[Research/2026-09-23 - NBIS SPCX - Texas TCEQ Data Center Permit Halt - news]]: Texas Tribune — TCEQ whole-of-government DC permit halt until ERCOT review; Texas ~disproportionate US DC IT-power pipeline — demand-substrate timing colour, not unit cancel — conviction unchanged (high).
- [[Research/2026-09-23 - NVDA - Alibaba Zhenwu V900 Q1 2027 Mass Production - news]]: ZeroHedge/TechNode — Alibaba Zhenwu V900 (3× M890 claim; 216GB; Q1’27 MP pull-in from late’27); independent benches unpublished — China full-stack substitution timeline colour, not China-guide add-back — conviction unchanged (high).
- [[Research/2026-09-23 - NVDA LRCX - ABF Substrate CPU GPU ASIC Bottleneck - news]]: AllWeather — agentic/inference pulls CPUs into same high-end ABF pool as GPU/ASIC; Rubin ~$350 / Ultra ~$450 board ASP colour; effective-capacity/yield bind — allocation/ASP risk into Rubin ramp — conviction unchanged (high).
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS — 2027 CoWoS demand ~2.63M WE (~2× 2026); NVDA 1.29M wafers still #1 but share 60%→49% as ASIC/AMD CPU mix rises; YE27 270k wpm — volume intact, monopsony narrative softens — conviction unchanged (high).

