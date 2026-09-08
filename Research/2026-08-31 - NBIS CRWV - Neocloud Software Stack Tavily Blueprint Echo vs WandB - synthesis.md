---
date: 2026-08-31
tags: [research, neoclouds, software, NBIS, CRWV, IREN]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'vault synthesis — session 2026-08-31; primary: Nebius Tavily 6-K 10 Feb 2026, Calcalist Tavily deal, nebius.com Agents Blueprint 10 Jun 2026 and Echo/Aether 3.6 24 Jun 2026, tavily.com product/pricing, CoreWeave W&B 1B-runs 13 Aug 2026 and platform/inference docs, Bajarin Diligence Stack 4 Jun 2026, IREN Mirantis $625M (Fierce 11 May 2026), Saturn Cloud GPU comparison Jun 2026'
source_type: synthesis
propagated_to: [NBIS]
---

# NBIS CRWV — Neocloud Software Stack: Tavily, Blueprint, Echo vs W&B

## Thesis Delta

Consensus (X tape 28–31 Aug 2026; DrTomsLens) treats Tavily, Agents Blueprint and Echo as the investable binary, a Google-style agentic climb that relocates [[Theses/NBIS - Nebius Group]] from a 2026 power-build to a software multiple. The source implies the opposite split: the three artefacts instantiate Insight #4 (Yandex stack as the one neocloud exception) and they still do not move Q3 active MW, while versus [[Theses/CRWV - CoreWeave]] the software gap is orthogonal rather than a quality ranking. CoreWeave owns the training-lifecycle MLOps layer (Weights & Biases, $1.7B, 1B tracked runs by Aug 2026 [web: coreweave.com]); Nebius owns a serving-lifecycle plus web-gateway stack (Token Factory + Tavily $275–400M [web: calcalistech.com] + Blueprint recipes + Echo console). Both purchased layers remain multi-cloud, so neither has proved GPU-hour attach. Conviction unchanged (medium): HIGH/LOW/CLOSE handles are power, dilution and GPU-collateral, not SDK downloads.

## Summary

The neocloud software race in 2026 is four layers, not one 'stack quality' score, and the public pure-plays bought different ones. Cluster operations (Mission Control, ClusterMAX Platinum, CKS on bare metal) still sit with CoreWeave; experiment tracking, registry, Weave traces, ARIA and ARENA sit with Weights & Biases, which CoreWeave paid $1.7B for in May 2025 and which remains explicitly multi-cloud. Managed inference is now a draw: CoreWeave Dedicated Inference (Dynamo + vLLM, BYO weights on CAIOS) plus W&B Serverless Inference versus Nebius Token Factory (60+ open models, dedicated endpoints, OpenAI-compatible API, Q2 inference '>3×' [1×: Nebius SHLQ226]). The agent-production layer is where Nebius spent 2026: Tavily as the live-web gateway for agents, the Agents Blueprint as a six-component LangChain/Pinecone/Tavily/Token Factory recipe with a Sentinel compliance case study, and Echo as a console agent that speaks natural language to the cloud. IREN bought Kubernetes orchestration (Mirantis, $625M) rather than MLOps or search; Lambda still sells a researcher-friendly CUDA/PyTorch image (Lambda Stack); Crusoe added Command Center plus managed Slurm/Kubeflow; Nscale remains sales-gated on training. Ben Bajarin's June read, that CoreWeave still has the strongest orchestration layer today while Nebius pushes down into owned infrastructure and up into inference and agent software, is the independent confirmation of that split [web: thediligencestack.com].

What the tape is getting wrong is materiality and attach. Tavily at $275M cash / $400M with earnout is a twelfth of the W&B cheque and a rounding error against $20–25B of 2026 capex; even Tavily's later homepage claim of 300M monthly requests at blended ~$0.006/credit is order-of ~$20M ARR if every request were a paid search, which the free tier and caching make it not [est., web: tavily.com / docs.tavily.com]. Software (AI Studio / Token Factory / TractoAI / Tavily) is still embedded in AI-cloud revenue. Echo and the Blueprint have no disclosed ARR. The EBIT-per-gigawatt residual versus hyperscalers in the thesis is exactly this layer, 'what the Yandex inheritance exists to become', and these three are the first named artefacts of that climb; they are not yet the climb. The 2026 binary remains whether ~170 MW becomes 800 MW–1 GW.

## Framework / Mental Model

**Orthogonal-layers map (training-lifecycle vs serving-lifecycle vs cluster-ops vs control-plane).** Score each neocloud on four functional layers rather than a single 'software quality' rank. Training-lifecycle is experiment tracking, artefact lineage, eval, traces and RL loops (W&B Models / Registry / Weave / ARIA). Serving-lifecycle is managed inference, live grounding, agent recipes and token metering (Token Factory, Tavily, Blueprint). Cluster-ops is the runtime of GPUs: Kubernetes on bare metal, Mission Control health, ClusterMAX rating, Slurm. Control-plane is how a human or an agent talks to the cloud (Echo, MCP Server, ARENA, Terraform). A layer is 'owned' only if (i) the product has independent PMF (customers would buy it off-platform) and (ii) it forces or measurably raises GPU-hour attach on the acquirer's metal. Fail (ii) and the purchase is a distribution option, not a toll. Apply [[Lens - Value Layer Monopoly]] §1 interface/standard and the layer-renter disqualifier to (i); apply [[Lens - Automation & AI Readiness]] Lens B (vendor of the context/execution path) to (ii).

## Evidence

### Deal and product facts (NBIS 2026 software programme)

| Artefact | Date | What it is | Economics | Tag |
|---|---|---|---|---|
| **Tavily** (AlphaAI Technologies) | Merger 9 Feb / announced 10 Feb 2026 | Agent-native web API: Search / Extract / Crawl / Map / Research; RAG-ready chunks, not ten blue links | SEC 6-K: value undisclosed, upfront cash, performance earnout in cash or NBIS Class A at Nebius election. Calcalist/Bloomberg: **$275M cash, up to $400M**. $25M raised in ~12 months (Insight + Alpha Wave). Brand retained; Weiss stays on product; ~30 staff Tel Aviv/NY/Abu Dhabi | [filing] / [web: calcalistech.com] |
| Tavily usage (at deal) | Feb 2026 | 3M monthly SDK downloads; 1M+ developer community; named IBM, Cohere, Groq | Company claim | [IR] |
| Tavily usage (current site) | Aug 2026 | 2M+ developers; **300M+ monthly requests**; 180 ms p50 `/search`; 99.99% SLA; logos IBM, Groq, MongoDB, Monday, LangChain, AWS, Mastercard, JetBrains, Databricks MCP, WRITER, BMO | Company claim, unaudited | [web: tavily.com] |
| Tavily pricing | live | Credits: free 1,000/mo; paid $0.005–0.008/credit; basic search 1 credit, advanced 2; x402 Advanced Search **$0.01** USDC on Base, no API key | Public list | [web: docs.tavily.com] |
| Implied Tavily ARR ceiling | [est.] | 300M req × ~$0.006 if all paid search ≈ **~$20M**; actual lower (free tier, cache, failed extracts). Noise vs $3.0B AI-cloud ARR | Derived | [est.] |
| **Agents Blueprint** | 10 Jun 2026 | Open six-layer recipe: Token Factory, LangChain Deep Agents, LangSmith, Pinecone Nexus, Tavily, Snowglobe/Guardrails. Cloneable FastAPI cookbook; TD SYNNEX managed path | No disclosed ARR. Five of six boxes are partners | [web: nebius.com] |
| Sentinel case study | Jun 2026 | Same 200-SOP / 36-framework audit, four generations | Prototype GPT-5.5 $470 / 29.9 min; +Tavily $657; DeepSeek-V4-Pro on Token Factory **$35** (~19× cheaper); Nemotron-Ultra production **$24 / 12.6 min**. 120-task set: 20% higher precision, 72% lower cost vs GPT-5.5 prototype | [1×: nebius.com] |
| **Echo** | 24 Jun 2026 (Aether 3.6) | Console + CLI agent: docs Q&A, live resource inspection, mutations with approval gate. Shares backend with MCP Server (Jul 2025). Runs on Token Factory open models | No disclosed ARR. Roadmap later-2026: infra investigation, native IaC | [web: nebius.com / docs.nebius.com] |
| Token Factory | Q2 2026 | Managed inference; mix shifting to open models | Inference volume **>3×** QoQ; still embedded in AI cloud | [1×: Nebius SHLQ226] |

Roman Chernin at the Tavily close: 'We're not just an IaaS company, we're building the complete platform for anyone who wants to build AI products, agents, or services' [IR]. Nebius TAM slide at announcement: agentic AI ~$7B in 2025 → $140–200B by early 2030s [IR].

### CRWV / W&B (training-lifecycle layer)

| Item | Figure | Tag |
|---|---|---|
| W&B acquisition | **$1.7B**, May 2025 (vault dates Mar 2025 announcement / May close) | [IR] / thesis |
| W&B at purchase | 1,400+ orgs, 1M+ developers; experiment tracking, registry, eval, Weave | thesis |
| W&B revenue | Undisclosed; vault ~1% of CRWV / **likely sub-$200M** | [est.] thesis Insight #5 |
| 1 billion training runs | Hit Aug 2026; ARIA (AI Research and Iteration Agent) launched as the next tool | [web: coreweave.com] |
| Multi-cloud | W&B Weave 'can run anywhere'; CoreWeave product page still lists W&B as an *integration* alongside Run:ai, not a captive runtime | [web: coreweave.com] |
| Inference 2026 | Dedicated Inference (BYO weights, Dynamo+vLLM, GB300 NVL72 Kimi K3 example); Serverless pay-per-token OSS catalogue; W&B Inference powered by CoreWeave | [web: coreweave.com] |
| Cluster-ops | Sole ClusterMAX **Platinum**; Mission Control node health; CKS on bare metal; CAIOS + LOTA local cache; 96% useful compute claim (Signal65) | [web: coreweave.com] |
| Physical AI / ARENA | Wayve/Decart/Neura/Nissan stack (W&B Models/Registry/Weave/ARIA + marimo notebooks, acquired 2025); ARENA as W&B-centred eval/sandbox (Sanders, Aug 2026) | [web: coreweave.com / cio.com] |
| Serverless RL | May 2026: Weave + serverless RL to post-train agents on CoreWeave inference | [web: aibusiness.com] |

Frontier labs (OpenAI, Anthropic, Meta AI) still run proprietary internal MLOps regardless of where they rent GPUs; W&B's 1,400-org base skews mid-market, not the buyers of CRWV's largest clusters. That is the live CRWV Insight #5 and this pass does not retire it.

### Rest of the landscape

| Operator | Software 2026 | Layer owned | vs NBIS / CRWV |
|---|---|---|---|
| **IREN** | **Mirantis $625M** (May 2026): Kubernetes orchestration across bare metal / VMs / K8s; 1,500+ enterprise accounts, decade of production support [web: fierce-network.com]. No MLOps brand, no agent search, no inference PaaS of Token Factory/W&B scale | Cluster-ops / enterprise K8s (bought) | Control-plane catch-up, not a serving or training layer. Thesis still locates durability in owned power |
| **Lambda** | Lambda Stack (pre-configured PyTorch/TensorFlow/CUDA), 100k+ users; community Terraform; researcher self-serve | DX image, not a platform | Weakest named software of the scaled set |
| **Crusoe** | Managed K8s (CMK, Run:ai certified), managed Slurm, Kubeflow, **Command Center** (Feb 2026), native S3 object storage closing a 2025 gap; first major cloud to virtualise AMD MI300X/MI355X | Cluster-ops + AMD option | Energy-first; software is table-stakes orchestration |
| **Nscale** | Self-serve inference only; training clusters sales-gated; community Terraform | Almost none | Price and Nvidia/Dell/Nokia/Aker cap table, not a stack |
| **Hyperscalers** | SageMaker / Azure ML / Vertex plus first-party inference | The disintermediation threat CRWV bought W&B to slow | Both neoclouds are layer-renters underneath this |

Saturn Cloud's Jun 2026 DX table: official Terraform + API + CLI on CoreWeave, Nebius and Crusoe; Lambda and Nscale community/sales-gated [web: saturncloud.io].

### Orthogonal-layers score (hypothesis)

| Layer | Leader | Runner | Rest | Attach to metal? |
|---|---|---|---|---|
| Cluster-ops / reliability | **CRWV** (Platinum, Mission Control) | NBIS (Gold, Yandex infra DNA, Echo) | IREN+Mirantis climbing; Crusoe Command Center | Yes (you are already a tenant) |
| Training-lifecycle MLOps | **CRWV / W&B** (1B runs, category king) | Hyperscaler SageMaker/Vertex | Everyone else *rents* W&B | **No** (explicitly multi-cloud) |
| Managed inference | Draw: Token Factory vs Dedicated+Serverless | — | Lambda/Nscale thinner | Partial (meter is the product) |
| Agent production (grounding + recipes) | **NBIS** (Tavily + Blueprint) | CRWV (Weave traces + ARIA + serverless RL) | IREN none | **No** until Tavily names Token Factory as default runtime |
| Control-plane / NL infra | NBIS Echo (console, approval-gated) | CRWV ARENA (W&B-centred) | MCP Server on both-ish | Stickiness, not a toll |

W&B is a category-defining MLOps product that predates CoreWeave and still sells to people who never touch a CoreWeave GPU. Tavily is a twelve-month-old, narrower layer (web access for agents) with real developer PMF and a tenth the purchase price. TractoAI / AI Studio remain the Yandex-native analog to W&B and are weaker as a named brand; they are stronger as in-fleet managed services because they were built on this metal rather than bolted on. The quality gap is therefore not 'NBIS software > W&B' or the reverse. CRWV is ahead on the thing researchers already pay for (tracking runs, eval, traces). NBIS is ahead on the thing agent-builders need next (live web, open-model inference factory, a cloneable production recipe). IREN is buying the thing a miner-pivot lacked (enterprise Kubernetes). Lambda and Nscale are still selling hours.

## Contradiction Check

**Supports** [[Theses/NBIS - Nebius Group]] Insight #4 (Yandex provenance as the software exception) and the Industry Context claim that the residual EBIT/GW gap versus hyperscalers is the software layer the inheritance exists to become: Tavily/Blueprint/Echo are the 2026 artefacts of that climb, and Bajarin independently groups Nebius as the name pushing *up* the stack. **Does not support** relocating the 2026 binary: Q#1 (800 MW–1 GW), Conviction Triggers (Q3 ≥600 MW / >20% miss / GPU-collateral CLOSE) are unmoved; software is still 'embedded in AI cloud' and Tavily's implied ARR is noise against $3.0B. **Nuances** the 'built rather than bought' sentence in §Business Model and §Industry Context (c): Tavily is a buy, Blueprint is a partnered cookbook, Echo is a console feature; the inherited core (Studio / TractoAI / managed services) remains built. **Does not fire** any registered trigger.

**Supports** [[Theses/CRWV - CoreWeave]] Insight #5 (W&B is a defensive MLOps purchase, not a vertical-integration upside): 1B runs and ARIA/ARENA/Dedicated Inference show product vitality; multi-cloud Weave and the still-undisclosed, likely sub-$200M software line show that vitality has not become GPU-hour capture. The 1B-runs print is a *training-lifecycle* win, not a rebuttal of lab in-house stacks. **No contradiction** requiring a peer Log on CRWV: the new NBIS artefacts sit on a different layer.

**Challenges** the sector line 'no operator has differentiated technology' and 'built rather than bought' as currently written in [[Sectors/Neoclouds & GPU-as-a-Service]] §Competitive dynamics / §Product: the hardware layer remains undifferentiated NVIDIA reference; the software layer is now two bought stacks (W&B, Tavily) plus one inherited stack (Yandex) plus one orchestration buy (Mirantis), not a single Nebius exception. **Does not** make software a sector-wide moat: VLM layer-renter still holds at the GPU-hour; Tavily is a WEAK-FIT candidate on interface/standard (agent search) that fails the attach test until Token Factory is the default runtime.

Falsifier for the attach hypothesis: a Tavily enterprise contract or Token Factory mix disclosure that names Nebius inference as the default runtime, or a W&B-attached cohort growing as a disclosed share of CRWV cluster hours. Falsifier for the 'software is the 2026 binary' crowd claim: Q3 active MW miss >20% while Tavily downloads keep compounding.

## Source Excerpts

> 'We're not just an infrastructure-as-a-service company — we're building the complete platform for anyone who wants to build AI products, agents, or services.' — Roman Chernin, 10 Feb 2026 [IR]

> 'Tavily is solving a critical part of this stack with agentic search and has proven it with strong developer adoption. This acquisition brings the search layer directly into our stack.' — same [IR]

> 'Weights & Biases is a tooling platform. It's actually multi-cloud. You can run your Weave platform anywhere.' — CoreWeave product commentary, May 2026 [web: aibusiness.com]

> 'CoreWeave still has the strongest neocloud software and orchestration layer today. Nebius is pushing in both directions, down into owned infrastructure and up into inference and agent software.' — Ben Bajarin, 4 Jun 2026 [web: thediligencestack.com]
