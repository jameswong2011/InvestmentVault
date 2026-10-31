---
date: 2026-09-17
tags: [research, daily-intel-triage, news, NVDA, DSX, MaxLPS, AI-factory]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://wccftech.com/nvidia-dsx-maxlps-drives-more-token-throughput-per-megawatt/'
source_type: news
propagated_to: [NVDA, NBIS, CRWV]
---

# NVIDIA DSX MaxLPS Drives More Token Throughput Per Megawatt

## Thesis Delta
Consensus still prices the AI-factory bottleneck as a **hard megawatt ceiling** — more GPUs require more site power, new substations, and multi-year interconnection — and still treats **tokens-per-watt marketing** as slideware until a named cloud operator publishes a fixed-budget cluster print. WCCFTech (16 Sep 2026) plus Unite.AI (15 Sep; NVIDIA “From Megawatts to Tokens” same day) imply Y: at AI Infra Summit, **DSX MaxLPS** is no longer brochure-only — **Lambda** ran a **five-rack, 19-node** HGX **B200** cluster and, by packing **19 nodes into the power envelope of 16 full-power nodes**, lifted cluster-wide token throughput **~4M → ~5M tok/s (+24%)** and **+23% performance per watt**, while NVIDIA projects **up to +40% more GPU capacity** on **Vera Rubin NVL72** inside the same megawatt budget in suitable deployments. Parallel production colour: Emerald AI **Conductor** at NVIDIA’s **Eos** factory (Silicon Valley Power Flexible Load Interconnect) answered **>200** utility demand signals with **4 MW → 3 MW** shedding in under a minute while protecting priority inference — the pre-DSX-Flex proof that grids can treat AI factories as dispatchable loads. What consensus will over-read: (1) Lambda is a **PoC / first validation**, not a fleet-wide attach or disclosed ASP; (2) the **+40%** Rubin figure is **NVIDIA projection + facility design** (incl. cooling headroom), not a measured Lambda print; (3) grid flex proves **operational optionality**, not incremental GPU revenue this quarter. Primary [[Theses/NVDA - Nvidia]] (High): reinforces GTC 2026 **DSX Blueprint** Non-consensus Insight (full-stack AI-factory construction / lock-in) and the power-as-constraint Industry Context — converts “Jensen one-GW ≠ two-GW” from slogan into a **measured stranded-capacity reclaim** path. Soft adjacency only for May-launch DSX partners named in coverage (**CoreWeave, Nebius, IREN, Firmus…**) — no new contracted MW. **No conviction or status change.**

## Summary
On 15–16 September 2026, timed to the AI Infra Summit in Santa Clara (15–17 Sep; Ian Buck keynote on agentic-AI infrastructure efficiency), NVIDIA and partners published the first **deployment-environment validation** of **DSX MaxLPS** on **HGX B200** servers. The commercial frame is explicit: once a site’s megawatt envelope is fixed, the scarce resource is **tokens (and GPU seats) per megawatt**, not peak FLOPS. MaxLPS monitors GPU- and rack-level draw and **reallocates headroom across nodes by workload type**, reclaiming capacity that static MaxP-style provisioning leaves stranded when training and inference power profiles differ. Lambda — >10,000 customers spanning AI-native startups to hyperscalers — ran the software on a **five-rack, 19-node** cluster. Versus a **16-node full-power** baseline inside the **same facility power budget**, the **19-node / ~85% power-policy** configuration delivered **~24%** more cluster-wide token throughput (**~4M → ~5M tok/s**) and **~23%** better performance per watt. Dave Ward (Lambda cloud services president) framed the PoC as moving “beyond the limitation of fixed power budgets” by converting stranded capacity into usable density. NVIDIA’s forward claim, contingent on suitable site design: MaxLPS can enable **up to 40% more GPU capacity** on next-gen **Vera Rubin NVL72** factories within the same megawatt budget; WCCFTech’s summit wrap also cites **up to 35% higher token throughput** without new power lines and **up to 40% more GPUs** inside the same site-power envelope.

The same release cycle restates the **grid half** of DSX. Emerald AI’s **Conductor** platform — positioned as the early exemplar of what **DSX Flex** generalizes — sits on NVIDIA’s **Eos** AI factory in Santa Clara as a participant in **Silicon Valley Power**’s Flexible Load Interconnect Program (pilot announced 21 Apr 2026; Emerald called it the first commercial DSX Flex-class deployment on 1 Jun 2026 after five prior live demos across two continents). On a hot August evening, SVP signaled load relief; Conductor executed a predefined hierarchy (low-priority jobs yield, high-priority inference continues), cutting draw **4 MW → 3 MW** automatically, no operator. NVIDIA reports **>200** subsequent signals, **100%** success, response **under a minute**. The Santa Clara install **predates** formal DSX Flex; Conductor is integrating as the platform matures. The first **dedicated** DSX Flex commercial deployment named is a **96 MW Vera Rubin** factory at NVIDIA’s AI Factory Research Center in **Manassas, Virginia** (later 2026), with Emerald citing collaboration with **Digital Realty, EPRI, and PJM**.

Platform context matters for what MaxLPS is *not*. DSX launched at **GTC Taipei (31 May 2026)** as a suite — Reference Design, Sim, OS, MaxLPS, Flex, Exchange — spanning validated architectures, pre-build simulation, modular ops software, power management, grid-signal orchestration, and IT/OT data exchange. May-launch cloud deployers of Sim/MaxLPS/OS included **CoreWeave, Crusoe, Firmus, IREN, Lambda, Nebius, Nscale, Yotta**; system builders named included Dell, HPE, Lenovo, Supermicro. The Sep 15 post adds **800 VDC** into DSX reference designs (projected **~3–5%** end-to-end efficiency vs 54 V distribution with Vera Rubin NVL72 into 2027 per NVIDIA’s numbers table) and reminds that **GB200 NVL72** DLC racks still dump **~120 kW** of heat that must be removed before watts reach useful compute. WCCFTech’s broader summit collage (Groq 3 LPX **2,529** output tok/s/user on 100K-context Qwen 3.8 27B; Vera CPU partner benches from Perplexity/ClickHouse/Redpanda/etc.; AgentX / NVLink 6 colour) is adjacent product theatre — the **investment-relevant print** for this note is MaxLPS + Flex production evidence, not the Vera CPU scoreboard.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Event / bylines | AI Infra Summit **15–17 Sep 2026** (Santa Clara); NVIDIA blog **15 Sep**; Unite **15 Sep**; WCCFTech **16 Sep** | [web: wccftech.com]; [web: unite.ai]; [web: blogs.nvidia.com] |
| MaxLPS validation host | **Lambda**; first DSX MaxLPS validation on **HGX B200** | [web: unite.ai]; [web: blogs.nvidia.com] |
| Cluster geometry | **5 racks**, **19 nodes** | [web: wccftech.com]; [web: unite.ai] |
| Fixed-budget compare | **19 nodes** in power envelope of **16 full-power** nodes (~**85%** policy) | [web: blogs.nvidia.com]; [web: unite.ai] |
| Cluster token throughput | **~4M → ~5M tok/s** → **+24%** | [web: wccftech.com]; [web: unite.ai] |
| Perf / watt | **+23%** vs 16-node full-power baseline | [web: wccftech.com]; [web: unite.ai] |
| Rubin projection (NVIDIA) | **Up to +40% more GPU capacity** on **Vera Rubin NVL72** same MW (suitable deployments) | [web: unite.ai]; [web: blogs.nvidia.com] |
| WCCFTech envelope claims | **Up to +40% more GPUs** same site power; **up to +35%** token throughput, no new lines | [web: wccftech.com] |
| Mechanism | Dynamic GPU/rack power monitor + reallocate headroom by workload (train vs infer) | [web: unite.ai]; [web: blogs.nvidia.com] |
| Lambda quote | Ward: reclaim stranded capacity → density in same footprint | [web: unite.ai] |
| DSX launch | **GTC Taipei 31 May 2026**; suite: Ref Design / Sim / OS / MaxLPS / Flex / Exchange | [web: unite.ai] |
| May cloud deployers (named) | CoreWeave, Crusoe, Firmus, IREN, Lambda, Nebius, Nscale, Yotta | [web: unite.ai] |
| Grid PoC site | NVIDIA **Eos**, Santa Clara; Emerald AI **Conductor**; SVP Flexible Load Interconnect | [web: unite.ai]; [web: blogs.nvidia.com] |
| Demand-response print | **4 MW → 3 MW** (~**40%** cut); **>200** signals; **under 1 min**; no operator | [web: unite.ai]; [web: blogs.nvidia.com] |
| Pilot chronology | SVP/Emerald announce **21 Apr 2026**; Emerald “first commercial DSX Flex” **1 Jun 2026**; 5 prior demos / 2 continents | [web: unite.ai] |
| Next Flex site | **96 MW** Vera Rubin, Manassas VA AI Factory Research Center; Digital Realty / EPRI / PJM; later **2026** | [web: unite.ai] |
| 800 VDC | Entering DSX reference designs; projected **~3–5%** e2e vs 54 V (Rubin NVL72 path) | [web: blogs.nvidia.com]; [web: unite.ai] |
| Cooling reminder | GB200 NVL72 DLC **~120 kW** heat/rack before power reaches compute | [web: unite.ai]; [web: blogs.nvidia.com] |
| Jensen frame | “A one-gigawatt factory will never become a two-gigawatt factory.” | [web: unite.ai] |
| Adjacent WCCFTech colour (not MaxLPS core) | Groq 3 LPX **2,529** out tok/s/user (Qwen 3.8 27B, 100K ctx); Vera CPU partner benches (e.g. Perplexity **1.9×** sandbox start; Redpanda **5.5×** lower latency / **+73%** throughput) | [web: wccftech.com] |

**Book / peer transmission:**

| Name | Role | Immediate read |
|---|---|---|
| **NVDA** (Primary, High) | DSX platform owner; MaxLPS/Flex software + Rubin attach | Tokens/MW + grid-dispatchable factory evidence; not a revenue print |
| **CRWV / NBIS** (May DSX partner list; soft) | Named among early Sim/MaxLPS/OS deployers | Platform-perimeter colour only — **no** new MW/tok/s disclosure here |
| **Lambda** (not a book name) | First B200 MaxLPS validation | Neocloud-peer efficiency colour; do not invent book exposure |

## Contradiction Check
**Supports** [[Theses/NVDA - Nvidia]] Key Non-consensus Insight on **Omniverse / OpenUSD / GTC 2026 Blueprints** — specifically the **DSX** Blueprint as AI-factory *construction and operations* lock-in (not just GPU sell-in): MaxLPS + Flex move DSX from reference-architecture slideware into **measured** fixed-budget throughput and **utility-grade** demand response. Also supports Industry Context framing that **site power**, not die performance alone, binds deployable GPU seats — MaxLPS is the software answer to Jensen’s “1 GW ≠ 2 GW” constraint by reclaiming stranded watts rather than waiting for new transmission. **Does not answer** Outstanding Question on **sovereign AI revenue sustainability** or the **ASIC share-erosion / CUDA durability** question — no ASP, no attach rate, no disclosed incremental GPU shipments from the Lambda PoC. **Does not fire** any Conviction Trigger (thesis still has **no `## Conviction Triggers` section**). Over-read risk: treating **+40% Rubin GPU capacity** as a near-term units upgrade; sources label it a **projection** contingent on facility/cooling design, while the only measured cluster print is Lambda’s **+24% tok/s / +23% perf/W** on B200. Grid flex is **reliability / interconnection optionality** for factories willing to shed — supportive of MW conversion in constrained metros, not a substitute for generation. Soft adjacency to May-listed neocloud DSX partners ([[Theses/CRWV - CoreWeave]] / [[Theses/NBIS - Nebius Group]] if present): name-check only. Mental-model flags for `$sync`: Industry power/interconnect as binding constraint; full-stack DSX as path dependence; Perez risk if tokens/MW slides outrun fleet attach. **No conviction or status change** (High).

## Source Excerpts
Also reported by (enrichment; **`source:` remains primary WCCFTech URL**):
- Unite.AI — “NVIDIA Reports Early Production Results for DSX AI Factory Platform” (15 Sep 2026)
- Underlying NVIDIA Blog — “From Megawatts to Tokens…” (15 Sep 2026; Vishal Ganeriwala) — cite below; do not change `source:`

> "by running 19 nodes within the same power budget as 16 nodes at full power, Lambda achieved 24% more cluster-wide token throughput — from roughly 4 million tokens per second to 5 million. Performance per watt improved by 23%." [web: wccftech.com]

> "NVIDIA's DSX MaxLPS drives up to 40% higher token throughput per Megawatt." [web: wccftech.com]

> "Lambda's results are the first validation of DSX MaxLPS on NVIDIA HGX B200 GPU Servers." [web: unite.ai]

> "With our proof of concept, we believe we've moved beyond the limitation of fixed power budgets… reclaiming stranded capacity and converting it into real-world usage, with significantly more compute density in the same footprint." — Dave Ward, Lambda [web: unite.ai]

> "Based on NVIDIA's projections, DSX MaxLPS can enable up to 40% more GPU capacity for next-generation Vera Rubin NVL72 AI factories within the same megawatt power budget in suitable deployment environments." [web: unite.ai]

> "power fell from four megawatts to three, automatically, with no operator involved… Silicon Valley Power has since sent more than 200 demand signals to the factory, and the system worked every time, with Conductor responding in under a minute." [web: unite.ai]

> "The first dedicated DSX Flex commercial deployment will be a 96-megawatt Vera Rubin AI factory at NVIDIA's AI Factory Research Center in Manassas, Virginia." [web: unite.ai]

> "A one-gigawatt factory will never become a two-gigawatt factory." — Jensen Huang [web: unite.ai]

> "As of the May launch, NVIDIA said cloud partners CoreWeave, Crusoe, Firmus, IREN, Lambda, Nebius, Nscale and Yotta Data Services were deploying DSX Sim, DSX MaxLPS and DSX OS." [web: unite.ai]
