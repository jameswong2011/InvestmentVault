---
date: 2026-09-23
tags: [research, Neoclouds, AI Infrastructure, NBIS, NVDA, SPCX, CRWV, deep-dive]
sector: Neoclouds
ticker: NBIS
propagated_to: [NBIS, NVDA, SPCX, CRWV, PLTR]
source: 'https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard'
source_type: deep-dive
title: 'ClusterMAX 3.0: The Industry Standard'
publication: SemiAnalysis
---

# ClusterMAX 3.0: The Industry Standard

## Thesis Delta

Consensus still prices [[Theses/NBIS - Nebius Group]] as a second-tier neocloud chasing [[Theses/CRWV - CoreWeave]]'s technical brand, and prices [[Theses/NVDA - Nvidia]] AI-cloud exposure as a pure GPU-unit / FLOPS / HBM-capacity race in which "any neocloud with Blackwell sockets" is roughly interchangeable. This 23 September 2026 SemiAnalysis ClusterMAX 3.0 deep-dive (~30,959 words; 77 providers hands-on; market view 323) implies a different stack: **managed-cluster quality is a scarce, testable product** with only 19 global Medallion ratings after SemiAnalysis raised the bar — and Nebius now **joins CoreWeave in Platinum**, not as a technical peer that merely copies CoreWeave's stack, but as the provider that **commands seller's-price premiums and 100% prepays on 1-year commits** while staying the most active short-term cluster seller to neolabs. For NVDA, the piece reframes the Balance Sheet as the Moat: AICP revenue floors, landlord guarantees, and backstops that let neoclouds and labs raise investment-grade debt without a hyperscaler offtaker — so NVDA earns GPU margin at sale **and** a share of revenue above the AICP floor. Consensus that Hopper-era operational excellence transfers cleanly to Grace-Blackwell NVL72 is challenged: GB/GB300 bring Arm Grace, mandatory DLC, 130kW+ racks, 800G multiplanar CX-8, 72-way NVLink, and BlueField DPUs — a different operating system than 8-way HGX. Vera Rubin migration is framed as **easier** than Hopper→Blackwell (still Arm + liquid + NVL72; main deltas 1.6T CX-9 and ~200kW / 800V DC options), with early VR demand and bring-up described as smoother than expected. For [[Theses/SPCX - SpaceX]], the piece does **not** rate a live SpaceXAI managed cluster (Unavailable / untested; "we love Colossus") but does document Oracle's MRC multiplanar fabric **running at Stargate Abilene** (OpenAI OCP MRC, May 2026) — so SPCX/Stargate exposure is a **bare-metal + power/gas/construction** story more than a ClusterMAX managed-cluster story, while Oracle itself sits Gold on tested GB300 Slurm. CoreWeave remains the technical measuring stick but is described as strategically worse than Nebius on pricing exposure because it locked long-term bare-metal at rates that miss the current upward price trend — a business-vs-cluster split SemiAnalysis explicitly separates from the rating. Conviction/status unchanged (framework + ranking substrate; no named HIGH/LOW/CLOSE print).

## Summary

ClusterMAX 3.0 is SemiAnalysis's third major release of its managed GPU-cloud rating system, published 23 September 2026 after roughly eight months of intensified testing since ClusterMAX 2.0. The scope is deliberate and narrow: **managed clusters** — Slurm, Kubernetes, and SonK-class environments where a lab with seven-to-ten figures of compute budget wants bleeding-edge Blackwell (or MI355X) without owning Ubuntu versions, NAT, health checks, or why GPU 7 in node 19 stalled the job. The piece explicitly excludes bare-metal-only shells, handcrafted images, and token-as-a-service endpoints from the ranking (those move to upcoming BareMetalX / EndpointX / PostTrainingX / SandboX work). The idealized reader is a neolab that will not co-design the Kubernetes control plane the way OpenAI and Anthropic do; those frontier labs are modeled at 56.3% of all lab compute by YE2027 and staff Kubernetes roles whose open salary ranges alone sum to roughly $27.8M–$42.7M — evidence that at frontier scale, managed clusters are the wrong product. SemiAnalysis's counter-claim is that managed clusters are **not washed**: Anthropic/OpenAI take larger slices, but the long tail of multi-hundred-million-dollar deals still grows exponentially, open-source token serving can clear >$100M per MW per year in their Tokenomics model, and any supply-side fracture that makes labs less willing to run infra increases neocloud share.

Methodologically, ClusterMAX 3.0 requested from every provider: 32 GPUs (4×8-way HGX or 8×4-way NVL72), high-bandwidth network (800G RoCE or XDR InfiniBand preferred), ≥10TB high-performance file storage (NFS/POSIX + RWX CSI), ≥10TB S3-compatible object storage, a monitoring dashboard, five days Slurm + five days K8s, and **Blackwell-class** silicon (B200/B300/GB200/GB300 or MI355X) — H100 is called out as over four years old. Testing runs in three phases: (1) Audit via open-source `clustermax` / `{uv} pip install clustermax` yes/no configuration checks; (2) Performance microbenchmarks and real workloads spanning GEMM/Grouped GEMM (BF16 through NVFP4), GEMV/`nvbandwidth`, HPL-MxP, lifecycle (pip/uv/container/HF pull, `import torch`, vLLM serve TTFT), NCCL/RCCL/MPI/RDMA networking, fio/ior/Elbencho/Torch DCP/Skild datagen storage, torchtitan Llama 3.1 8B + GPT-OSS MoE training, and InferenceX AgentX; (3) Reliability — 8-hour simultaneous GPU+network burn-in, fabric loops, storage endurance, K8s churn/PVC lifecycle, and **destructive** tests (full reboot, DCGM/XID/SXID injection, PCIe bridge reset → genuine XID 79, AMD UMC RAS). Hands-on is complemented by >200 end-user interviews and non-testable criteria: scale performance over time, support, pricing, availability, delivery. Upcoming suites (SandboX CPU/agent sandboxes; PostTrainingX RL / RLaaS) are previewed but out of scope for 3.0 rankings.

The executive ranking punchline: **Nebius joins CoreWeave in Platinum**. CoreWeave still sets the technical bar (health checks, GPU straggler detection, idle-node burn-ins 20–30 min/hour, Fleet LifeCycle Controller, first VR200 NVL72 through L11 diags, Racky/Valvey/RLCC liquid-cooling IP). Nebius is established as the provider that **consistently commands premium pricing**, serves an entire class of neolabs at seller's prices, raised 2027 YE contracted power to **5 GW**, holds Nvidia's disclosed **9.3% stake** (plus a $2B March investment), was first to deploy HGX B300s (Dec 2025), is among the first in VR NVL72 bring-up, open-sources SonK **Soperator**, and remains the most active short-term cluster market participant while also holding multi-hundred-MW Meta/Microsoft deals plus smaller Reflection AI and Palantir offtake. Google Cloud joins Oracle in **Gold**; Azure moves to **Silver**; Fluidstack to **Unavailable**; Crusoe drops to **Bronze**; Lambda/Firmus/TensorWave stay Silver; GMI rises Bronze→Silver. Only **19** neoclouds globally earn a Medallion; a new **Participation Ribbon** tier (15 providers) sits between Bronze and Underperforming for bare-minimum operators. Market view expands to **323** providers (from 209 / 169 / 124 across prior editions).

Industry-trend chapters carry the investment substrate. **Financing**: creditworthy customer contracts (IG offtakers) unlock cheaper debt than the neocloud's own rating; lenders need delivery/SLA evidence; parametric insurance now bridges ~one month of termination risk. Correlated counterparty risk appears when GPU lenders and datacenter lenders face different entities but the same lab offtaker. Nvidia backstops (revenue floors, landlord guarantees, transferable leases) are the Balance-Sheet-as-a-Service moat. **Depreciation**: equipment purchase date ≠ in-service date; AICP's 6-year revenue floor does **not** prove 6-year useful life; residual value on 4–6-year-old GB300s remains unowned risk that blocks clean loan schedules. **Blackwell/Grace-Blackwell**: success on Hopper does not imply success on GB — Arm Grace, sm100/sm103 + CUDA 13+, mandatory DLC, 130kW+ 3-phase power, 800G multiplanar scale-out, 72-way NVLink, BF-3/4 DPUs, shuffle boards/cables. SemiAnalysis gives GB providers more leeway on provisioning pain; HGX still expects ~2-minute detection and <1-hour hot-spare replacement, while NVL72 often uses "NVL64+" SLAs (rack down if ≥3 of 18 nodes fail). **Vera Rubin**: fewer architectural surprises than Hopper→GB; 1.6T CX-9 and ~200kW/800V DC are the main facility deltas; early demand and bring-up described as ahead of Blackwell's rocky transition. **Scale-out networks**: the last big design decision providers still own (NVL72 rack is largely Nvidia/OEM-locked); Oracle's 4-plane GB300 + SPCX NCCL plugin + MRC at Stargate Abilene (131,072 GPUs @ full BW, 2 tiers, ≤3 hops) is the worked hyperscaler example; NetworkOperator misconfiguration and ComputeDomain / IMEX placement are first-order job-hang sources. **Reliability**: NVSentinel open-source helps, but XID→action mapping is the product; colo remote-hands vs owned facilities show up in SLA recovery time. **Security**: follow-on to "Most Neoclouds Suck at Security"; structural industry risk. **Agentic coding**: agents magnify skill deltas — they help experts grind configs but cheerfully shoot novices' feet; CoreWeave's NodeBot / fleet-statistics LLMs sit on deep operational data that vibecoded upstarts lack; Nebius/CoreWeave Slurm RBAC/accounting can be wasted when agents bypass it.

The closing valuation note is explicit and useful for the book: **ClusterMAX rates cluster product quality, not equity attractiveness**. CoreWeave can deliver a Platinum experience yet sit in a worse strategic stock position than Nebius if it locked long-term bare metal and missed the upward spot/managed price trend. Nscale can IPO on bare-metal land/power while SemiAnalysis says managed-cluster/endpoint marketing is "clearly not true" — and still be a successful business. That split is the non-consensus frame the vault should carry into NBIS vs CRWV relative positioning and into NVDA's role as financier-of-last-resort for the AI cloud stack.

## Framework / Mental Model

**Name:** ClusterMAX managed-cluster rating system — a three-phase hands-on + interview methodology that scores neoclouds on product quality (compute, network, storage, orchestration, monitoring, reliability/autoremediation, security, support, pricing/availability), then maps them onto Medallion / Participation / Underperforming / Unavailable tiers. Distinct from equity valuation, bare-metal colo quality, or token-endpoint TCO.

**Components.**

| Axis | Definition | How the source applies it |
|---|---|---|
| Managed-cluster scope | Lab rents Slurm/K8s/SonK with health checks, images, monitoring, support amortized over fleet | Excludes bare-metal shell, DIY images, public token endpoints, RLaaS (deferred to EndpointX/PostTrainingX) |
| Ideal customer | Neolab with large compute budget, low infra opinion, zero eng-time for stuck GPUs | Frontier labs (OAI/Anthropic) outgrow it — they co-design scheduler/control plane |
| Audit phase | Yes/no config hygiene via open `clustermax` CLI (~15 min) | Hardware inventory, firmware, GPU access, containers, scheduler, net, storage, health, security |
| Performance phase | Pass/fail thresholds on micro + real workloads | GEMM/Grouped GEMM, GEMV/bandwidth, HPL-MxP, lifecycle, NCCL/RCCL/RDMA, fio suite, torchtitan train, InferenceX |
| Reliability phase | Goodput under sustained + destructive stress | 8h GPU+net burn-in together; fabric loops; storage endurance; K8s churn; reboot; XID/PCIe inject; time-to-detect/drain/return |
| Medallion bar | Raised; only 19 global providers earn medal | Platinum / Gold / Silver / Bronze |
| Participation Ribbon | New tier between Bronze and Underperforming | Bare minimum to get by; 15 providers |
| Underperforming | Critical fixable gaps (old GPUs, missing SOC2/ISO, ACS left on, GPUDirect off, billing during downtime) | Can rise quickly if fixed |
| Unavailable | No spare capacity / refuse test / unlaunched / geo-blocked / too small | Includes Fluidstack exit, SpaceXAI/Nscale/Mistral untested, Alibaba/BytePlus geo |
| GB vs HGX SLA logic | Hot-spare node swap viable on HGX; NVL72 cannot hot-swap into foreign NVLink domain | Expect detect≤2 min both; HGX replace <1h; NVL72 cordon + NVL64+ rack rules |
| Financing filter | IG offtaker + delivery evidence + termination insurance unlock debt | Providers without committed customers pay equity-like cost of capital |
| NVDA Balance-Sheet Moat | AICP floors, guarantees, transferable leases → IG financing without hyperscaler | NVDA earns sale margin + upside above floor; drives own GPU demand |
| Business ≠ cluster rating | Product excellence can diverge from equity/strategic position | Explicit CoreWeave vs Nebius stock/pricing example; Nscale IPO caveat |

**Methodology.** Request a standardized 32-GPU Blackwell-class allocation with storage, fabric, and dual orchestrators. Run Audit → Performance → Reliability (including destructive injection). Overlay >200 customer interviews for scale/support/pricing signals that a one-week allocation cannot capture. Score against published 10-category criteria and public expectation lists for Slurm, K8s, standalone machines, dashboards, and health checks. Place providers into tiers; publish per-provider appendix commentary. Separately analyze financing, GB→VR migration, scale-out design ownership, security, and agentic-coding pressure. Job of `/sync` is to surface Platinum Nebius premium-pricing + short-term cluster share, NVDA AICP/backstop moat, Oracle/Stargate MRC fabric color for SPCX bare-metal read, and CoreWeave technical-bar-but-pricing-lock nuance — not to auto-fire Conviction Triggers.

## Evidence

All figures below are single-sourced to this 2026-09-23 SemiAnalysis paid deep-dive (`https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard`) unless tagged otherwise. Every quantitative claim in the tables — prices, stakes, MW/GW targets, ARR, latency deltas, bandwidth, deal sizes (including Google's Intersect **$4.75B** cash acquisition, Firmus **$10.5B** post-money, CoreWeave **$35B** debt, Nebius Nvidia **9.3%** stake, gIB **99.5 GB/s** all-to-all) — is tagged `[web: SemiAnalysis ClusterMAX 3.0]` at row end. Simulator/model figures are SemiAnalysis Tokenomics / Datacenter Industry Model / Neocloud Dashboard references inside the piece. No second independent source was used for these ClusterMAX-internal measurements; precision is therefore capped to what the single article states.

### Scope, market view, and executive rankings

| Item | Figure / claim | Tag |
|---|---|---|
| Providers hands-on reviewed | 77 | [web: SemiAnalysis ClusterMAX 3.0] |
| Market view coverage | 323 providers (vs 209 in 2.0, 169 in 1.0, 124 in original Playbook) | [web: SemiAnalysis ClusterMAX 3.0] |
| End users interviewed | Well over 200 | [web: SemiAnalysis ClusterMAX 3.0] |
| Criteria categories | 10 (updated); public expectation lists for Slurm/K8s/standalone/monitoring/health checks | [web: SemiAnalysis ClusterMAX 3.0] |
| Platinum | CoreWeave + **Nebius** (Nebius newly joins) | [web: SemiAnalysis ClusterMAX 3.0] |
| Gold | Google Cloud (joins) + Oracle | [web: SemiAnalysis ClusterMAX 3.0] |
| Silver moves | Azure → Silver; Lambda, Firmus, TensorWave remain; GMI Bronze→Silver | [web: SemiAnalysis ClusterMAX 3.0] |
| Downgrades / exits | Fluidstack → Unavailable; Crusoe → Bronze; many Silver/Gold → Bronze or lower | [web: SemiAnalysis ClusterMAX 3.0] |
| Medallion count | Only 19 neoclouds globally | [web: SemiAnalysis ClusterMAX 3.0] |
| Participation Ribbon | New tier; 15 providers | [web: SemiAnalysis ClusterMAX 3.0] |
| Frontier lab compute share YE2027 | OpenAI+Anthropic modeled 56.3% of all lab compute | [1×: SemiAnalysis Tokenomics/DC model] |
| OAI+Anthropic open K8s job salary sum | ~$27.8M–$42.7M (ranges, open roles with "Kubernetes" in description) | [web: SemiAnalysis ClusterMAX 3.0] |
| Open-source token economics | >$100M revenue per MW per year modeled | [1×: SemiAnalysis Tokenomics] |

### Test request and methodology

| Item | Figure / claim | Tag |
|---|---|---|
| GPU allocation request | 32 GPUs (4×8 HGX or 8×4 NVL72) | [web: SemiAnalysis ClusterMAX 3.0] |
| Fabric request | 800G RoCE or XDR InfiniBand (many lacked) | [web: SemiAnalysis ClusterMAX 3.0] |
| Storage request | ≥10TB POSIX/NFS RWX + ≥10TB S3 | [web: SemiAnalysis ClusterMAX 3.0] |
| Orchestrator time | 5 days Slurm + 5 days K8s (parallel or sequential) | [web: SemiAnalysis ClusterMAX 3.0] |
| Acceptable silicon | B200/B300/GB200/GB300 or MI355X; H100 called >4 years old | [web: SemiAnalysis ClusterMAX 3.0] |
| Audit tool | Free GitHub / `{uv} pip install clustermax` | [web: SemiAnalysis ClusterMAX 3.0] |
| GEMM precisions tested | BF16, FP16, TF32, FP32, FP8 E4M3, MXFP8, NVFP4 (chip-dependent); shapes from Kimi K2.5/K3, DeepSeek V3/V4 Pro | [web: SemiAnalysis ClusterMAX 3.0] |
| Burn-in | 8 hours simultaneous tensor-core GEMMs + all-to-all; temp/power/clock/FLOPs/net/dmesg | [web: SemiAnalysis ClusterMAX 3.0] |
| Storage endurance observation | Up to ~40% bandwidth degradation under load vs initial bench (some providers) | [web: SemiAnalysis ClusterMAX 3.0] |
| Object-storage endurance | ~10% differences observed on 15-min mixed PUT/GET/LIST/DELETE | [web: SemiAnalysis ClusterMAX 3.0] |
| Critical reliability test | Detect time, DRAIN duration, return-to-service after XID/PCIe inject | [web: SemiAnalysis ClusterMAX 3.0] |
| NVIDIA XID surface | 172 unique documented GPU failure modes cited in Going Forward | [web: SemiAnalysis ClusterMAX 3.0] |

### Financing, depreciation, NVDA backstops

| Item | Figure / claim | Tag |
|---|---|---|
| Debt access mechanism | Creditworthy customer contract → cheaper debt than provider's own rating | [web: SemiAnalysis ClusterMAX 3.0] |
| Lender requirements | Delivery evidence + SLA capability + TCV + lease termination rights | [web: SemiAnalysis ClusterMAX 3.0] |
| Parametric insurance | ~1-month bridge to find new offtaker on termination | [web: SemiAnalysis ClusterMAX 3.0] |
| Correlated risk example | Anthropic TPU structure: Broadcom equipment financing + Google datacenter rent | [web: SemiAnalysis ClusterMAX 3.0] |
| Nvidia backstop tools | Revenue floors, landlord guarantees, leases planned for third-party transfer | [web: SemiAnalysis ClusterMAX 3.0] |
| Nvidia economics | Earns GPU margin at sale + share of revenue above AICP floor | [web: SemiAnalysis ClusterMAX 3.0] |
| Depreciation modeling | Separate purchase date from in-service date; 6-year assumption needs provider-specific support | [web: SemiAnalysis ClusterMAX 3.0] |
| AICP floor ≠ useful life | 6-year revenue floor does not establish GPU useful life | [web: SemiAnalysis ClusterMAX 3.0] |
| Residual-value gap | No one willingly prices 4–6-year-old GB300 residual → blocks clean loan schedules | [web: SemiAnalysis ClusterMAX 3.0] |

### Blackwell / Vera Rubin / scale-out

| Item | Figure / claim | Tag |
|---|---|---|
| GB stack deltas vs Hopper | Arm Grace; sm100/sm103 + CUDA 13+; mandatory DLC; 130kW+/rack; 800G CX-8; 51.2T/102.4T RoCE or 115.2T XDR; 72-way NVLink; BF-3/4 DPUs; multiplanar shuffle | [web: SemiAnalysis ClusterMAX 3.0] |
| HGX SLA expectation | Detect ~2 min; hot-spare replace <1 hour end-to-end | [web: SemiAnalysis ClusterMAX 3.0] |
| NVL72 remediation | Cannot hot-swap tray into foreign scale-up fabric; cordon + keep unschedulable is the job | [web: SemiAnalysis ClusterMAX 3.0] |
| Common NVL72 SLA pattern | "NVL64+": per-node SLA; rack down if ≥3 of 18 nodes fail | [web: SemiAnalysis ClusterMAX 3.0] |
| VR vs GB change set | Still Arm + liquid + NVL72 + multiplanar + BlueField; main adds 1.6T CX-9, ~200kW/rack, 800V DC options | [web: SemiAnalysis ClusterMAX 3.0] |
| VR demand/bring-up | Early demand more robust than Blackwell transition; many providers on track earlier than expected; bring-up surprisingly smooth | [web: SemiAnalysis ClusterMAX 3.0] |
| Oracle GB300 planes | 16× physical 200G ports per 4-GPU tray → 4 planes/GPU; 4 usable 800G RDMA VFs | [web: SemiAnalysis ClusterMAX 3.0] |
| Oracle MRC scale claim | 51.2T switch → 512 ports; 131,072 GPUs full BW; 2 tiers; max 3 hops; runs at Stargate Abilene | [web: SemiAnalysis ClusterMAX 3.0] |
| OpenAI MRC | Released through OCP May 2026 | [web: SemiAnalysis ClusterMAX 3.0] |
| Google gIB result | 99.5 GB/s on 16-node 16 GiB all-to-all vs 95.3 GB/s other providers after GID fix + gIB | [web: SemiAnalysis ClusterMAX 3.0] |

### Platinum / Gold provider facts (live-book relevant)

| Item | Figure / claim | Tag |
|---|---|---|
| Nebius Nvidia stake | $2B investment March; Nvidia disclosed 9.3% overall stake July | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius B300 first | First provider to deploy HGX B300s Dec 2025 | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius VR timing | Among first VR NVL72 bring-up; expect deploy late this year / early next | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius power target | 2027 YE contracted power raised to 5 GW | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius offtakers named | Meta, Microsoft (large); Reflection AI, Palantir (smaller) | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius market posture | Most active neocloud in short-term cluster market; premium + prepays up to 100% on 1-year commits | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius SonK | Open-source Soperator; VirtioFS `jail` bind-mounted at `/` | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius GB300 autoremediate | Synthetic inject → auto return; 8h40m end-to-end (slow but self-driving); detection immediate | [web: SemiAnalysis ClusterMAX 3.0] |
| Nebius site delays | Béthune and Vineland construction/permitting delays noted | [web: SemiAnalysis ClusterMAX 3.0] |
| CoreWeave technical bar | GPU straggler detection; idle CKS burn-in 20–30 min/hour; FLCC; ~10k GPUs/week provisioning | [web: SemiAnalysis ClusterMAX 3.0] |
| CoreWeave VR | First to announce VR200 NVL72 passing L11 diags; "generation where we bring our own IP" (Racky/Valvey/RLCC) | [web: SemiAnalysis ClusterMAX 3.0] |
| CoreWeave capital / strategy | ~$35B debt cited; focus shifts to long-term bare metal (easier to fund with IG counterparty) vs higher-margin managed | [web: SemiAnalysis ClusterMAX 3.0] |
| CoreWeave customers named | Meta, Microsoft, OpenAI, NVIDIA largest; multi-year Anthropic; HRT, Jane Street; APAC expansion | [web: SemiAnalysis ClusterMAX 3.0] |
| CoreWeave Core Scientific | Merger fell through; no replacement acquisition announced | [web: SemiAnalysis ClusterMAX 3.0] |
| CoreWeave inference | Managed inference platform disclosed $100M ARR; missing Kimi K3 / GLM 5.3; token path via W&B or OpenRouter | [web: SemiAnalysis ClusterMAX 3.0] |
| CoreWeave vs Nebius strategic | ClusterMAX quality ≠ stock/strategic position; Nebius revenue/MW and mcap climbing vs CoreWeave's locked pricing | [web: SemiAnalysis ClusterMAX 3.0] |
| Oracle Stargate | Increasing commitment to bare metal for OpenAI Project Stargate; MRC at Abilene | [web: SemiAnalysis ClusterMAX 3.0] |
| Oracle capacity delivery | Reports "850MW additional datacenter capacity" Jun–Aug | [web: SemiAnalysis ClusterMAX 3.0] |
| Oracle AMD test | Only provider besides TensorWave to offer MI355X; ionic driver wedge fixed with AMD over weekend | [web: SemiAnalysis ClusterMAX 3.0] |
| Oracle CVE posture | Only Silver+ provider with zero installed libraries with applicable CVEs in test | [web: SemiAnalysis ClusterMAX 3.0] |
| Google deals cited | Palo Alto Networks $10B; Thinking Machines multibillion; Wiz $32B; Intersect $4.75B cash; Blackstone $5B → 500 MW TPUaaS target | [web: SemiAnalysis ClusterMAX 3.0] |

### Silver / Bronze / lower (selected color for CRWV peers & risk)

| Item | Figure / claim | Tag |
|---|---|---|
| Lambda | $35B Anthropic deal participation (350 MW Nueces w/ Hut8 + Nvidia); multiple $1B-class debt raises; Silver; reliability improved (synthetic XIDs <15 min) | [web: SemiAnalysis ClusterMAX 3.0] |
| Firmus | $2B @ $10.5B post (Aug) after $505M @ $5.5B; $10B debt Southgate; 900 MW contracted; OpenAI Malaysia anchor; 18,400 GB300 in deploy / 36,800 later Tasmania | [web: SemiAnalysis ClusterMAX 3.0] |
| TensorWave | AMD-only; Fermi 222 MW Texas (to 650 MW rights); $350M Series B → $1.55B post; replace sick node ~43m with button approval | [web: SemiAnalysis ClusterMAX 3.0] |
| GMI | $500M Nvidia Nov + $12B Mar; Silver upgrade; Slack-alerted health checks | [web: SemiAnalysis ClusterMAX 3.0] |
| AWS | Bronze; EFA 59.44 GB/s busbw (~92% line rate) on 4-node 32-GPU 16 GiB all-to-all; ~30–45% latency penalty vs IB at 64 KiB MoE-like sizes; Trainium $25B ARR claim; OpenAI deal +$100B Feb | [web: SemiAnalysis ClusterMAX 3.0] |
| Crusoe | Bronze (downgrade path realized); valuation ~$10B→$30.9B; 900MW/1GW Texas campuses; oldest kernel/drivers in test; CVE-2026-64378 on 5.15 kernel; inference endpoints highly regarded post-Atero | [web: SemiAnalysis ClusterMAX 3.0] |
| Together | Downgraded to Bronze; AS53735 IREN Prince George N+0 called out; $800M Series C; prefers $/token | [web: SemiAnalysis ClusterMAX 3.0] |
| IREN | Underperforming; "\#1 worst site" Prince George/Mackenzie user feedback; Childress/Sweetwater better; $2.1B Nvidia investment noted | [web: SemiAnalysis ClusterMAX 3.0] |
| Nscale | Unavailable for managed-cluster test; $2B Series C; AnyScale acquisition; S-1 filed; SA says managed/endpoint marketing "clearly not true"; bare-metal land/power business still expected successful; IPO Nov expected | [web: SemiAnalysis ClusterMAX 3.0] |
| SpaceXAI | Unavailable / untested; "We love Colossus and can't wait to test the SpaceXAI neocloud offering!" | [web: SemiAnalysis ClusterMAX 3.0] |

### Cross-read to live book (thesis framing — not new operating prints)

| Item | Figure | Tag |
|---|---|---|
| NBIS primary | Platinum upgrade; premium pricing; 5 GW; Nvidia 9.3%; Soperator; short-term cluster leadership; Palantir offtake named | [thesis framing via [[Theses/NBIS - Nebius Group]]] |
| NVDA | AICP/backstop moat; GB→VR migration; CX-8/CX-9 fabric; NVL72 SLA patterns; stake/invest in Nebius; CoreWeave/others as distribution | [thesis framing via [[Theses/NVDA - Nvidia]]] |
| SPCX | SpaceXAI untested; Oracle MRC @ Stargate Abilene; Colossus love — bare-metal/power story | [cross-read [[Theses/SPCX - SpaceX]]] |
| CRWV | Still Platinum technical bar; $35B debt; bare-metal pivot; inference $100M ARR; stock/strategic lag vs Nebius pricing | [cross-read [[Theses/CRWV - CoreWeave]]] |
| PLTR | Named as smaller Nebius offtaker | [cross-read [[Theses/PLTR - Palantir]]] |

## Key Segments

### 1. Testing methodology — what ClusterMAX actually measures

SemiAnalysis opens by insisting the ranking is about **managed clusters**, not datacenter shells or token APIs. The economic argument is amortization: a neocloud spreads health-check engineering, image hygiene, monitoring, and day-two ops across a huge fleet so a neolab pays a markup and spends zero eng-time on stuck ranks. Frontier labs internalize that stack once scale makes off-the-rack Slinky insufficient — OpenAI's public Kubernetes scaling writing and Anthropic's job posts about owning the scheduler/control plane are the exhibits. ClusterMAX exists for everyone not anticipating a trillion-dollar liquidity event who still needs infra good enough to compete.

The 3.0 request packet (32 GPUs, 800G-class fabric, dual 10TB storage tiers, dual orchestrators, Blackwell-not-Hopper) is itself a bar raise. Phase 1 Audit is deliberately open-sourced so providers can self-check; Phase 2 Performance mixes microbenchmarks that "very rarely distinguish providers" on a cold GEMM burst with lifecycle and storage tests that do (LOSF `import torch` 10–20s vs 1–2s; vLLM serve >2 min vs 10–40s). Phase 3 Reliability is where rankings are won: **simultaneous** GPU+network burn-in (providers that burn them separately are called out), fabric sustained collectives, storage endurance (up to ~40% BW degradation observed), K8s pod churn/PVC cycles, and destructive reboot + XID injection with timed detect/drain/return. SemiAnalysis states reliability is the \#1 criterion for many of the biggest customers, cross-referencing their GPU-cluster cost work. Non-testable dimensions — multi-month goodput, support culture, pricing power, delivery — ride on the 200+ customer interview overlay. Upcoming SandboX (CPU/agent sandbox density, cold-start) and PostTrainingX (trainer/inference/sandbox balance, weight sync, KL/staleness) signal the product expanding toward the RL/agentic stack without yet changing 3.0 medals.

### 2. Rankings and provider reviews — Platinum through Unavailable

**Platinum.** CoreWeave remains "the industry's sharpest, sturdiest, most proactive neocloud" — measuring stick for everyone else. Differentiating features since 2.0 include GPU straggler detection on NCCL telemetry (used daily on customer calls), invisible idle-node burn-ins 20–30 minutes of every hour in CKS, FLCC owning power-on→handover across ~10k GPUs/week, factory-floor engagement with OEMs/ODMs, first public VR200 NVL72 L11 pass, and building-as-computer IP (Racky, Valvey programmable per-rack valves, RLCC). Business color is more mixed: strong Meta/MSFT/OAI/NVDA/Anthropic/HRT/Jane Street relationships and APAC expansion sit beside **$35B debt**, rising cost of capital, a failed Core Scientific merger, and a strategic tilt toward **long-term bare metal** (fundable with IG counterparties) over higher-margin managed clusters. Self-service SUNK and a managed inference platform at **$100M ARR** (still missing Kimi K3/GLM 5.3; token UX via W&B/OpenRouter) are diversification moves, not the 3.0 medal drivers.

Nebius's Gold→**Platinum** promotion is the live-book headline. SemiAnalysis says Nebius is "unquestionably an industry leader" with premium pricing power, Nvidia's $2B / 9.3% embrace, first HGX B300s, early VR bring-up, 5 GW 2027 contracted power, Meta/Microsoft plus Reflection/Palantir offtake, and unmatched short-term cluster market activity. Technically, Soperator's VirtioFS `jail` at `/` solves SonK persistence footguns that plague peers; multi-tier storage (`/jail`, `/home` NFS, `/mnt/data`, local NVMe, tmpfs, first-class S3) was retuned after SA feedback on pathological 4KiB writes and `EEXIST` metadata races and then beat median and scaled across two racks; GB300 autoremediation worked end-to-end in 8h40m with immediate detection — rare among GB racks that often only cordon. Construction/permitting delays at Béthune and Vineland remain the bare-metal caveat. SA's synthesis: Nebius still trails CoreWeave on many technical edges and frontier-lab relationships, but **business decisions made it the default neocloud for neolabs**, with revenue/MW and market cap climbing versus CoreWeave's locked pricing.

**Gold.** Google Cloud finally reaches the Gold prediction SemiAnalysis made in 1.0 — solid GKE + now-GA managed Slurm, working health checks (GPUUnhealthy warning, left schedulable by default — customer-preferred), and a networking arc from wrong GID hang → jagged NCCL curve → gIB plugin unlocking 99.5 GB/s all-to-all. UX still feels like "the DMV"; mid-market GPU capacity/pricing posture still loses deals to smaller neoclouds. Oracle stays Gold on vanilla Slurm GB300 multiplanar excellence (scripts for 4-rail NCCL, flawless burn-in, strong managed Lustre, health drain-without-auto-replace on NVL72) while the MI355X OKE path exposed ionic driver teardown wedges and a PCIe-dropping GPU — fixed quickly via AMD relationships. Oracle's zero applicable-CVE image hygiene is unique at Silver+. Strategic gravity is bare metal for OpenAI Stargate, where gas pipelines matter more than RCCL.

**Silver.** Lambda (reliability focus after 2.0 critique; Anthropic 350 MW Nueces participation; bare-metal gravity), Firmus (APAC Nvidia favorite; enormous GB300/VR pipeline; Soft landing after rough Entra/vCluster takeoff and topology/flat clique footguns), TensorWave (best AMD-exclusive; 43m button-approved replace; Helios still future), GMI (Bronze→Silver; storage and dashboard step-up; Kueue vs ComputeDomain claim friction). Azure lands Silver with a comedy-of-bureaucracy onboarding (VPN weeks, bastion paste disabled, control plane in San Antonio for Virginia GPUs) but real burn-in recovery and a heroic custom Grafana — strategically two-to-three bare-metal whales (OAI, MAI, Anthropic diversifying), not the long-tail Satya rhetoric.

**Bronze and below.** AWS is the long Bronze case study: org-chart product zoo, EFA strong large-message throughput but 30–45% small-message latency tax versus InfiniBand on MoE-like 64 KiB collectives, DeepEP/Mooncake friction, storage and health-check circular dependencies, yet enormous Trainium/OpenAI/Anthropic economics — managed clusters are not the priority. Crusoe's fall from prior \#2-recommendation status to lower Bronze is the morality play: valuation and GW pipeline up, managed-cluster hygiene (ancient kernel/drivers, CVE-2026-64378, AutoClusters gaps, Iceland WAN) down, while Atero-driven inference endpoints are "worth their weight in gold." Together drops to Bronze on reliability and IREN Prince George N+0 reputation. Participation Ribbon (Vultr, Vessl, Runpod, Bitdeer, etc.) captures bare-minimum operators. Underperforming includes IREN (managed marketing vs bare-metal reality; Nvidia $2.1B may reduce corner-cutting at Childress/Sweetwater). Unavailable holds Fluidstack's managed exit into TPU bare metal, SpaceXAI/Colossus (untested, eagerly awaited), Nscale (S-1, managed claims disputed), and geo-blocked hyperscalers.

### 3. Financing, depreciation, and the Vera Rubin migration

The financing chapter is the capital-markets twin of the technical ranking. Neoclouds discovered that an **IG offtaker contract** can borrow at the customer's credit, not the provider's — so providers without committed demand pay equity-like costs and accept fatter prepays. Lenders underwrite delivery and SLA performance as much as DSCR; parametric termination insurance (≈one-month bridge) is endorsed as a clean de-risking tool. Correlated counterparty risk is the systemic warning: Broadcom financing TPUs while Google finances the shell for the same Anthropic demand stack means many loans can fail together when construction slips. Nvidia's response — AICP revenue floors, landlord guarantees, transferable leases — is labeled **Balance Sheet Is The Moat**: IG financing without a hyperscaler, GPU pull-through at sale, and upside participation above the floor.

Depreciation is quieter than the Burry fight but unresolved. SemiAnalysis separates purchase from in-service dates; rejects treating AICP's 6-year floor as useful-life proof; notes IRR-sensitive margin swings under depreciation assumptions; and highlights the residual-value vacuum on aging GB300s that prevents lenders from decoupling repayment schedules from accounting lives. For the book, this is a **financing-friction** overlay on NVDA's attach story, not a residual-value short thesis.

Blackwell/Grace-Blackwell is framed as a **regime change**, not a SKU bump. Providers that mastered H100 HGX now face Arm, DLC, 130kW+ racks, multiplanar 800G, rack-scale NVLink, and DPU frontends — with implications for provisioning software, technician training, facility electrical/mechanical, and OEM contracts. SA explicitly premiums GB delivery in rankings and relaxes provisioning/reliability expectations versus HGX hot-spare norms. Vera Rubin, by contrast, reuses the GB operating model; the hard facility deltas are **1.6T CX-9** and **~200kW / 800V DC**. Early VR demand is "more robust" than the Blackwell transition partly because software porting is easier; bring-up is "surprisingly smooth" and physical design "much more mature," with multiple providers tracking ahead of schedule. That is constructive for NVDA's next-gen attach and for Platinum names (CoreWeave first L11; Nebius among first bring-ups) already investing in VR operational IP.

### 4. Scale-out networks, reliability/security, agentic pressure — implications for live holdings

Scale-out is "the last big design decision a provider still owns" once Nvidia/OEM lock the NVL72 rack. Multiplanar CX-8 designs need shuffle boxes or cables; every lane must land on the correct plane. Oracle's four-plane GB300 + SPCX NCCL plugin (16 QPs, adaptive routing) and MRC topology (OpenAI OCP May 2026; production at **Stargate Abilene**) is the hyperscaler existence proof for 100k+ GPU full-bandwidth fabrics. Google's gIB story shows custom NCCL plugins can be the difference between hung jobs and line-rate. NetworkOperator resource patterns (rdma_shared_device, sriov_*, ovs_offload, provider-specific EFA/DRANET) and ComputeDomain/IMEX placement are enumerated because wrong claims produce silent clique hangs when jobs cross racks. For [[Theses/SPCX - SpaceX]], the actionable read is not a ClusterMAX medal (SpaceXAI is Unavailable) but confirmation that Stargate Abilene is where cutting-edge multiplanar MRC is already running under Oracle — reinforcing SPCX as a **power/campus/bare-metal** sleeve adjacent to OpenAI demand, not a managed-cluster peer to Nebius.

Reliability guidance is operational: dashboards must show failed component, affected jobs, scheduler state, and freshness of checks; stale green is not health. Autoremediation (reboot/hot-spare) plus human SOPs for the long XID tail is the product; NVSentinel is "the easy part," XID→action mapping the hard part. Owned facilities beat colo remote-hands on recovery distributions. SemiAnalysis publishes Bronze/Silver/Gold SLA templates (node/rack/cluster/site definitions for HGX vs MGX, downtime, credits, termination rights, acceptance testing via `cmax`) and pitches them to neolabs, neoclouds, lenders, and insurers — a standards play that hardens the moat around operators who can actually pass destructive tests.

Security remains a structural industry risk post their prior exposé; agentic coding is a margin and skill-delta story — agents let sophisticated buyers tolerate worse providers, while CoreWeave's NodeBot/fleet-LLM stack sits on proprietary failure statistics vibecoded rivals lack. Going forward, SemiAnalysis splits the market: frontier labs want ticket-closing bare metal at 100s of MW; startups burning raise proceeds on RL want inference + sandboxes + eventually endpoints. Hence EndpointX and friends — and the claim that **every neocloud needs an endpoints business**.

For the live book the compression is: [[Theses/NBIS - Nebius Group]] gains independent Platinum + pricing-power + short-term share + Nvidia alignment evidence; [[Theses/NVDA - Nvidia]] gains Balance-Sheet-as-Moat and VR-easier-than-GB substrate; [[Theses/SPCX - SpaceX]] gains Stargate Abilene MRC/Oracle fabric color and an explicit "SpaceXAI not yet testable" gap; [[Theses/CRWV - CoreWeave]] keeps the technical crown but absorbs SA's strategic warning on locked bare-metal pricing versus Nebius's seller's market. [[Theses/PLTR - Palantir]] appears only as a named smaller Nebius offtaker — soft color, not a cluster-quality print.


### 5. What this means for NBIS / NVDA / SPCX / CRWV positioning (synthesis)

The portfolio-relevant compression of a 30k-word rating encyclopaedia is not "Nebius good, CoreWeave also good." It is a **relative-positioning matrix** across four names that the vault already holds or tracks.

For [[Theses/NBIS - Nebius Group]] (live Full weight), ClusterMAX 3.0 is the cleanest third-party product endorsement since the 2.0 Gold print. The upgrade to Platinum is not a participation trophy: SemiAnalysis raised the Medallion bar until only nineteen providers worldwide cleared it, then put Nebius beside CoreWeave as the second measuring stick. The commercial color is sharper than the technical color. Nebius is described as the seller that can auction capacity, demand 100% prepays on one-year commits, and still remain the most active short-term cluster counterparty for neolabs — while simultaneously holding multi-hundred-MW Meta and Microsoft bare-metal offtake. That dual posture (hyperscaler MW + startup cluster share) is rare in the appendix; most Platinum/Gold names are drifting toward one pole or the other. Nvidia's disclosed 9.3% stake and the $2B March investment are not new headlines by themselves, but inside a hands-on rating they function as a distribution-channel alignment check: the chip vendor with the Balance-Sheet moat is also an equity holder in the neocloud SemiAnalysis now calls the default for neolabs. The open-source Soperator / VirtioFS `jail` detail matters because it is a **replicable product artifact** other SonK adopters (Gcore this round; Voltage Park and FPT historically) already consume — a soft ecosystem pull distinct from CoreWeave's closed SUNK. Construction delays at Béthune and Vineland remain the falsifier sleeve for the 5 GW 2027 contracted-power target; ClusterMAX does not clear those permits, it only says the managed-cluster product is already Platinum while the largest shells slip.

For [[Theses/NVDA - Nvidia]] (live Medium), the piece's non-consensus is financial as much as architectural. Consensus still debates useful life and HBM capacity; SemiAnalysis argues the scarce NVDA asset in the neocloud layer is the **ability to manufacture investment-grade demand** via AICP floors, landlord guarantees, and transferable leases — then participate above the floor. That framing links ClusterMAX's technical bar to NVDA's attach: providers that cannot pass destructive XID/burn-in tests will struggle to convince lenders even when offtake exists, while Platinum operators become the preferred vehicles for backstopped buildouts. The GB→VR chapter reduces transition risk relative to Hopper→Blackwell: Arm + liquid + NVL72 + multiplanar is already the operating system; CX-9 1.6T and ~200 kW / 800V DC are facility deltas, not a second full stack rewrite. Early VR bring-up commentary (CoreWeave first L11; Nebius among first; "surprisingly smooth") is forward color for 2026–27 attach, not a quarterly print. Scale-out ownership remaining with the provider (while NVL72 is Nvidia/OEM-locked) also explains why NetworkOperator / NCCL plugin quality shows up in rankings — NVDA's software surface extends past the GPU into how tenants actually get line rate.

For [[Theses/SPCX - SpaceX]] (live Medium), ClusterMAX is mostly a **negative space** result with one positive fabric anchor. SpaceXAI is listed Unavailable — untested, not failed — with an explicit "we love Colossus" placeholder. That means the vault should not invent a managed-cluster medal for SPCX from this source. The positive anchor is Oracle's MRC multiplanar design running at **Stargate Abilene**, with OpenAI's OCP MRC release (May 2026) as the public topology substrate and SemiAnalysis's measured four-plane GB300 / SPCX NCCL plugin path as the hands-on corroboration. Combined with Oracle's Gold rating and its strategic admission that Stargate success hinges more on gas-pipeline approvals than RCCL scores, the SPCX read stays a **campus / power / bare-metal offtake** thesis adjacent to OpenAI demand — consistent with treating SpaceXAI SaaS claims as unproven until ClusterMAX can actually log in.

For [[Theses/CRWV - CoreWeave]] (thesis exists; not in the 15-name live book but repeatedly compared), the piece is a split screen. Product: still the sharpest neocloud, still the literal measuring stick, still first on VR L11 and still inventing reliability IP (straggler detection, idle burn-ins, FLCC, Valvey). Business: ~$35B debt, failed Core Scientific merger, deliberate shift toward long-term bare metal that is easier to fund than managed clusters, and an explicit SemiAnalysis verdict that locking prices left CoreWeave strategically behind Nebius on the equity tape even while winning the cluster bake-off. Inference at $100M ARR is real diversification but not yet a ClusterMAX-quality endpoint product (missing Kimi K3 / GLM 5.3; awkward token UX). Anyone updating a CRWV thesis from this note should propagate **technical Platinum + strategic pricing lag**, not a blanket upgrade.

Cross-cutting falsifiers the note should keep visible: (1) if Nebius's premium and 100% prepays compress as GB/VR supply loosens, the "seller's market" commercial half of Platinum weakens even if product stays excellent; (2) if VR bring-up across the median provider is rockier than the early anecdotes, the "easier than Blackwell" migration claim fails; (3) if SpaceXAI launches a managed cluster that fails Audit/Reliability the way Bronze names did, the Colossus goodwill evaporates into a ClusterMAX ding; (4) if CoreWeave's bare-metal IG funding strategy restores pricing optionality faster than Nebius can add GW, the strategic stock divergence SemiAnalysis highlights can close without either losing its medal. None of these are triggered prints in this article — they are the watch items `/sync` should carry as Mental Models / Open follow-up color only.

## Contradiction Check

**Supports (with named targets).** Strongly supports [[Theses/NBIS - Nebius Group]] non-consensus that Nebius is not merely "CoreWeave but cheaper/Russian" — Platinum co-equal on product, **superior on pricing power and short-term neolab share**, Nvidia-aligned (9.3% / $2B), 5 GW contracted-power ambition, Soperator differentiation, and named hyperscaler + Palantir offtake. Supports [[Theses/NVDA - Nvidia]] Key Non-consensus that CUDA/NVLink/rack-scale + **financing backstops** are the owned residual: AICP floors and Balance-Sheet-as-Moat, GB→VR continuity of NVL72 operating model, and distribution through Platinum neoclouds that must clear SA's destructive bar. Supports [[Theses/SPCX - SpaceX]] insofar as Stargate Abilene is named as the production home of Oracle MRC multiplanar fabric and SpaceXAI/Colossus is eagerly awaited — consistent with a campus/power/bare-metal thesis rather than a managed-cluster SaaS thesis. Softly supports [[Theses/CRWV - CoreWeave]] technical excellence (still the measuring stick; VR L11 first; straggler detection; FLCC) and [[Theses/PLTR - Palantir]] as a Nebius demand reference.

**Challenges (with named targets).** Challenges consensus that rates Nebius as structurally second to CoreWeave on all dimensions that matter for equity — SA explicitly says CoreWeave's long-term bare-metal lock and missed upward pricing leave it in a **worse strategic stock position** despite Platinum clusters. Challenges NVDA consensus that treats neocloud GPUs as fungible sockets: only 19 Medallions, GB operational regime ≠ Hopper, and scale-out/NetworkOperator/ComputeDomain footguns destroy goodput even when GEMMs pass. Challenges any SPCX read that assumes SpaceXAI is already a rated managed neocloud — it is Unavailable/untested. Challenges CRWV bulls who equate technical Platinum with best risk/reward: debt load (~$35B), Core Scientific failure, managed-to-bare-metal mix shift, and inference product gaps ($100M ARR but missing frontier models / awkward token UX) are first-class caveats inside the same piece that praises the clusters. Challenges Nscale-as-neocloud marketing (Unavailable; managed/endpoint claims disputed) relevant to recent circular-financing / going-concern color in the vault's NBIS sleeve — SA still expects the **bare-metal business** to work.

**Honest low-signal admission.** This source does not print Nebius quarterly revenue bridges, NVDA data-center guide changes, SPCX valuation marks, or CoreWeave utilization prints. It is a **rating + mechanism** substrate. A note that only says "Nebius and CoreWeave are good clouds" without the consensus contrast (fungible GPU rental vs scarce managed-cluster product; CoreWeave technical crown vs Nebius pricing/strategy crown; NVDA chip vendor vs NVDA balance-sheet moat; SPCX as SpaceXAI SaaS vs Stargate bare-metal fabric) would be low-signal. No conviction or status change implied — unchanged.

## Source Excerpts

> "Nebius joins CoreWeave in the Platinum tier. While CoreWeave still sets the technical bar for others to follow, Nebius is now established as a provider that consistently commands a premium pricing over others. Strong business decisions by Nebius have put them in a position to serve an entire class of neolabs at seller's prices."

> "We raise the bar this round as only 19 neoclouds globally achieve a Medallion rating."

> "Just because a provider was successful in the Hopper generation, does not mean that they will be successful in the Blackwell generation."

> "Interestingly, moving from Grace Blackwell to Vera Rubin requires a lot less changes than moving from Hopper to Blackwell."

> "Since Nvidia supports GPU demand through revenue floors, landlord guarantees, and leases that it plans to transfer to third parties, they are able to help neoclouds and AI labs obtain investment-grade financing without a hyperscaler being involved. … The Balance Sheet Is The Moat."

> "OpenAI released MRC through OCP in May 2026, and Oracle runs it at Stargate Abilene."

> "This all leads to Nebius watching their revenue per MW climb compared to CoreWeave's (and their market cap along with it). … demanding high prices and sizable prepayments that reach 100% on 1 year commits seems like quite a nice business, especially when those prepayments can cover the entire capex of the servers at the current TCV."

> "ClusterMAX is not a ranking of neoclouds' businesses. In other words, when we test CoreWeave, we may have a great experience actually using the cluster, but business decisions that CoreWeave has made to lock into long-term contracts and not be exposed to the upward trend in pricing recently as demand outstrips supply has left them with a worse strategic position than Nebius, as reflected in their stock price."

> "We love Colossus and can't wait to test the SpaceXAI neocloud offering!"

> "It is unbelievable to us that they [Nscale] can have such a big business, and continue to claim in public marketing materials that they offer managed clusters and inference endpoints, when this is clearly not true. Obviously, though, they'll continue to be successful."
