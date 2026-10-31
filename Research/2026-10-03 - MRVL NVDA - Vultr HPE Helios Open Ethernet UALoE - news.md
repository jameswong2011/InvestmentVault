---
date: 2026-10-03
tags: [research, daily-intel-triage, news, MRVL, NVDA, NBIS, Semiconductors, Compute & AI, Networking, Neoclouds]
sector: Compute & AI Compute Accelerators
ticker: MRVL
source: 'https://hyperframeresearch.com/2026/10/01/will-open-ethernet-challenge-nvidias-grip-on-ai-data-centers'
source_type: news
propagated_to: [MRVL, NBIS, NVDA]
---

# Will Open Ethernet Challenge Nvidias Grip on AI Data Centers — Vultr $1.2B HPE Helios UALoE

## Thesis Delta
Consensus still prices scale-up interconnect as a **binary NVLink-vs-UALink silicon fight**, with Ethernet framed as the slower scale-*out* tier and Marvell's hedge (NVLink Fusion + XConn UALink/CXL + T100 ESUN) as insurance that pays only after standards settle. HyperFRAME (1 Oct 2026) plus same-day HPE Networking Investor Day color implies a sharper near-term print: a **named $1.2B non-Nvidia rack-scale offtake** (Vultr → HPE AMD Helios) that puts **UALink-over-Ethernet (UALoE)** — merchant Ethernet switch trays carrying AMD load/store GPU traffic — into a production buyer roadmap for **2027–2028**, while NVIDIA Vera Rubin NVL72 is **already shipping**. For [[Theses/MRVL - Marvell Technology]], this is adjacency evidence on Outstanding Question #4 / Insight #3 (NVLink Fusion containment vs UALink/ESUN hedge), **not** a Marvell socket win: the announced switch is HPE Juniper QFX5252 / Broadcom Tomahawk-class silicon, not XConn or Celestial. For [[Theses/NVDA - Nvidia]], the source **reinforces** the CUDA software-moat half of §Key Non-consensus Insights more than it falsifies NVLink: HyperFRAME's own punchline is that ROCm/CUDA depth — not the Ethernet tray — decides whether Helios becomes a blueprint or a one-off AMD-invested customer. Soft [[Theses/NBIS - Nebius Group]] residual only: independent-cloud second-source timing vs an installed Rubin base.

## Summary
HyperFRAME Research (Stephen Sopko / Steven Dickens framing, 1 October 2026) covers Hewlett Packard Enterprise's **$1.2 billion** order from Vultr for AMD Helios AI Rack systems across Vultr's US cloud footprint — HPE's **first** Helios order, with Vultr planning Helios deployments across **2027 and 2028**. Each rack packages **72 AMD Instinct MI455X** GPUs with AMD EPYC "Venice" CPUs, AMD ROCm, HPE direct liquid cooling, and a dual-fabric network split: **UALink over Ethernet (UALoE)** for GPU-to-GPU scale-up, and AMD Pensando **Vulcano** AI NICs for inter-rack scale-out. Six HPE Juniper Networking **QFX5252** scale-up Ethernet switch trays are designated to interconnect the 72-GPU domain. HPE announced the order alongside its networking investor day, pitching Helios against enterprise training/inference capacity shortages and as a Juniper-attached full-stack alternative to proprietary end-to-end racks.

HyperFRAME's analyst take deliberately demotes the GPU headline. The network is the story: cloud providers outside the hyperscaler tier want credible second sources because NVIDIA allocation and pricing still set who gets capacity and when. Vultr is not a pure arms-length buyer — **AMD Ventures co-led Vultr's December 2024 funding round** — so silicon supplier and customer both have equity skin in Helios succeeding. For HPE, first Helios offtake doubles as a proof point for attaching Juniper switching to AI compute, landing the same day HPE raised its networking revenue outlook to a **high-teens CAGR through fiscal 2029**. The bull case — Juniper scale-up switching + AMD accelerators + HPE DLC as a full-stack answer to proprietary systems — "has merit," but HyperFRAME flags the Ethernet scale-up fabric as **both the least field-tested layer in the rack and the layer where HPE has staked the most differentiation**. If UALoE underperforms, the GPU story stalls with it.

The technical distinction that matters for open-standards buyers is that UALoE is **not** native UALink with a dedicated UALink switch. AMD engineering descriptions, as HyperFRAME reads them, have UALoE bridging Infinity Fabric load/store traffic **across merchant Ethernet silicon** — "closer to an AMD protocol running on Ethernet than to native UALink." That weakens any buyer assumption of multi-vendor UALink-switch interoperability out of the box. HyperFRAME also refuses a simple "Ethernet vs NVIDIA" frame: Broadcom Tomahawk Ultra targets the same scale-up Ethernet role, Arista sells AI back-end fabrics, and NVIDIA itself ships Ethernet via Spectrum-X. The genuinely open scale-up workstream named is **ESUN** (Open Compute Project), whose members include AMD, Arista, Broadcom, HPE, **and NVIDIA**. How closely UALoE converges with ESUN may decide how open the stack ultimately proves.

Software readiness is framed as the central variable over hardware paper specs. ROCm has advanced, but trillion-parameter multi-rack jobs stress memory management and compiler efficiency; CUDA's moat is "less the compiler than a decade of tuned libraries and kernels, and the engineers who learned on it." Vultr enterprise customers will expect PyTorch/TensorFlow pipelines to port without rework, putting migration support burden on HPE and AMD. Timing cuts against Helios commercially: Vera Rubin NVL72 racks are already shipping (Supermicro deliveries begun; CoreWeave multi-rack cluster running) while Vultr's Helios rollout is **2027–2028** — Helios will be measured against an **installed Rubin base**, not a roadmap slide. Looking ahead, HyperFRAME says benchmarks — independent latency and utilization under full cluster load — settle the open-fabric question, not press releases; watch ROCm heterogeneous distribution, Vultr delivery timelines, whether a **second customer outside AMD's investment orbit** follows, and whether modular accelerator/fabric decoupling benefits merchant switch vendors including HPE.

Same-day Network World coverage of HPE Networking Investor Day (Michael Cooney / Rami Rahim, 1 Oct 2026) supplies the commercial networking envelope around the Vultr print and is cited here as secondary color only (`source:` remains HyperFRAME). Rahim cast networking as the strategic utilization gate for GPU spend ("you can invest billions into GPUs, but if the network can't keep up… those resources are not fully utilized") and said HPE is taking standards-based Ethernet to a new layer of the data-center stack, unlocking scale-up TAM where capacity needs are "orders of magnitude" above scale-out. He pointed to the integrated AMD Helios package — purpose-built Juniper scale-up switch on Broadcom **Tomahawk 6 (102.4 Tbps)** silicon employing UALoE — and framed Helios as **>$1 billion networking opportunity over the next two years**, with **networking tray orders already exceeding $200 million**. HPE also guided cumulative AI network orders for fiscal 2026 to **top $3 billion**, and estimated data-center networking revenue growth at roughly **50% CAGR through fiscal 2029** (broader networking revenue high-teens to low-20s into FY27). Those figures corroborate HyperFRAME's "network is the story" read without independently verifying Vultr's $1.2B system order economics.

## Evidence

| Claim / metric | Figure | Tag |
|---|---|---|
| Primary outlet / date | HyperFRAME Research, 1 Oct 2026 | [web: hyperframeresearch.com] |
| Secondary same-story color | Network World / HPE Networking Investor Day, 1 Oct 2026 | [web: networkworld.com] |
| Buyer / seller | Vultr ↔ HPE (AMD Helios AI Rack) | [web: hyperframeresearch.com] |
| Order value | $1.2 billion | [web: hyperframeresearch.com]; [web: networkworld.com] |
| First Helios order for HPE | Yes (explicit) | [2 sources] |
| Delivery window | Helios orders planned across 2027 and 2028 | [web: hyperframeresearch.com] |
| GPUs per rack | 72× AMD Instinct MI455X | [web: hyperframeresearch.com] |
| Host CPUs | AMD EPYC "Venice" | [web: hyperframeresearch.com] |
| Scale-up fabric | UALink over Ethernet (UALoE) — merchant Ethernet, not dedicated UALink switch | [web: hyperframeresearch.com] |
| Scale-up switch trays per rack | 6× HPE Juniper Networking QFX5252 | [web: hyperframeresearch.com] |
| Switch silicon (Rahim / NW) | Purpose-built Juniper switch on Broadcom Tomahawk 6, 102.4 Tbps | [web: networkworld.com] |
| Scale-out NICs | AMD Pensando Vulcano AI NICs (inter-rack) | [web: hyperframeresearch.com] |
| Cooling / deployment | HPE direct liquid cooling + HPE Services end-to-end | [web: hyperframeresearch.com] |
| Software stack named | AMD ROCm; enterprise expect PyTorch/TensorFlow portability | [web: hyperframeresearch.com] |
| Buyer–supplier equity link | AMD Ventures co-led Vultr Dec 2024 funding | [web: hyperframeresearch.com] |
| HPE networking outlook (HyperFRAME) | High-teens CAGR through FY2029 (raised same day) | [web: hyperframeresearch.com] |
| Cumulative AI network orders FY26 (Rahim) | Expected to top $3B | [web: networkworld.com] |
| DC networking growth (Rahim) | ~50% CAGR through FY2029 | [web: networkworld.com] |
| Helios networking opportunity (Rahim) | >$1B over next two years; tray orders already >$200M | [web: networkworld.com] |
| Competitive Ethernet peers named | Broadcom Tomahawk Ultra; Arista AI back-end; NVIDIA Spectrum-X | [web: hyperframeresearch.com] |
| Open scale-up workstream | OCP ESUN — members AMD, Arista, Broadcom, HPE, NVIDIA | [web: hyperframeresearch.com] |
| Timing vs NVIDIA rack-scale | Vera Rubin NVL72 already shipping; Supermicro deliveries begun; CoreWeave multi-rack running | [web: hyperframeresearch.com] |
| Least-proven Helios layer (analyst) | Ethernet scale-up fabric | [web: hyperframeresearch.com] |
| Main adoption obstacle (analyst) | CUDA software depth vs ROCm migration cost | [web: hyperframeresearch.com] |
| Second-customer test (analyst) | Whether a buyer outside AMD's investment orbit follows | [web: hyperframeresearch.com] |
| Marvell named in announcement | No — Juniper/Broadcom switch path; MRVL thesis adjacency only | [synthesis] |

## Contradiction Check
**Supports with named-anchor adjacency** [[Theses/MRVL - Marvell Technology]] **Outstanding Question #4** ("Does NVLink Fusion win vs UALink, and does the XConn/ESUN hedge actually pay?") and **Insight #3** (NVLink Fusion as UALink containment; XConn + T100 ESUN as the open-fabric counter-hedge): a **first commercial Helios offtake** that chooses **UALoE + merchant Ethernet trays** is exactly the class of resolution signal OQ4 lists ("first UALink 1.0 commercial racks" / OCP deployment commitments), except the announced path is **UALoE-on-Juniper/Tomahawk**, not a Marvell XConn or Celestial Photonic Fabric win. Honest read: **category proof for open Ethernet scale-up demand**, not a MRVL revenue print. Bull Case driver #4 ("fabric-agnostic scale-up positioning pays regardless of standard") is **directionally supported** as a market structure call — buyers are funding non-NVLink scale-up — while Bear Case driver #5 ("UALink wins scale-up while Marvell's fabric revenue stays NVLink-concentrated; hedged-everywhere proves sub-scale-in-each") remains the live risk: Helios monetizes **HPE/Juniper/Broadcom**, so Marvell's multi-fabric hedge can still be **sub-scale in the winning Ethernet tray**. **Does not fire** MRVL `## Conviction Triggers` CLOSE #4 (needs UALink ≥50% of announced hyperscaler CY28 scale-up commitments **and** XConn/ESUN failure to convert) — this is one neocloud/independent-cloud order, not a hyperscaler standard-share print. Celestial Insight #2 (memory-disaggregation Photonic Fabric) is **not directly touched**; Helios is GPU scale-up Ethernet, not merchant memory-pool photonics.

**Supports** [[Theses/NVDA - Nvidia]] **§Key Non-consensus Insights** (CUDA as general-purpose / library-depth moat) and the Outstanding Question framing that ROCm/ASIC catch-up is workload-conditional: HyperFRAME explicitly elevates CUDA's decade of tuned kernels and engineer habit over Helios hardware specs, and flags 2027–2028 Helios delivery against an **already-shipping Rubin NVL72** installed base (CoreWeave named). **Does not** falsify NVLink/NVL72 rack-scale leadership on the evidence here — Spectrum-X membership in the Ethernet story and ESUN co-membership further blur "open Ethernet = anti-NVIDIA." Bear Case share-erosion / ROCm-improvement language gets a **named offtake datapoint** ($1.2B AMD Helios) but still lacks production latency/utilization parity vs NVLink. NVDA has **no `## Conviction Triggers`** section to fire.

**Soft / non-triggering** for [[Theses/NBIS - Nebius Group]]: HyperFRAME's independent-cloud second-source window is the same demand pool neoclouds monetize, and the CoreWeave-already-on-Rubin contrast is timing color for non-NVIDIA competitive buildouts. **Does not touch** NBIS Conviction Triggers (active MW, ARR, stake monetization). No conviction or status change implied for MRVL, NVDA, or NBIS.

## Source Excerpts
> "Vultr has placed a $1.2 billion order for HPE systems built on the AMD Helios AI Rack architecture for its US cloud data centers." — HyperFRAME, 1 Oct 2026

> "Each rack packages 72 AMD Instinct MI455X GPUs and EPYC 'Venice' CPUs on AMD's UALink over Ethernet (UALoE) scale-up fabric. Pensando Vulcano AI NICs handle scale-out networking between racks." — HyperFRAME Key Highlights

> "Our read is that this makes UALoE closer to an AMD protocol running on Ethernet than to native UALink, and the distinction matters for buyers who are counting on multi-vendor interoperability." — HyperFRAME

> "The fabric is the least field-tested component in the rack, and it is the layer where HPE has staked the most differentiation. If the fabric underperforms, the GPU story stalls with it." — HyperFRAME Analyst Take

> "Broadcom's Tomahawk Ultra targets the same scale-up Ethernet role, Arista sells into AI back-end fabrics, and NVIDIA itself ships Ethernet through Spectrum-X, which weakens any framing of this deal as Ethernet versus NVIDIA. The genuinely open scale-up effort is ESUN… members include AMD, Arista, Broadcom, HPE, and NVIDIA." — HyperFRAME

> "CUDA's moat is less the compiler than a decade of tuned libraries and kernels, and the engineers who learned on it, and enterprise teams rarely budget for retraining." — HyperFRAME

> "NVIDIA's Vera Rubin NVL72 racks are already shipping, Supermicro has begun deliveries, and CoreWeave has a multi-rack cluster running, while Vultr's Helios rollout is planned for 2027 and 2028." — HyperFRAME Market Analysis

> "AMD Ventures co-led Vultr's December 2024 funding round, so the buyer and the silicon supplier both have a stake in this order succeeding." — HyperFRAME

> "We are taking standards-based Ethernet to a new layer of the data center stack for the first time, so it's unlocking a massive TAM… scale-up is orders of magnitude greater than scale-out." — Rami Rahim, HPE Networking Investor Day, via Network World, 1 Oct 2026

> "We believe Helios represents more than $1 billion networking opportunity over the next two years with networking trade orders having already exceeded $200 million." — Rahim via Network World

> "It's HPE's first order for the new integrated AMD Helios system, which features our new purpose-built HPE networking scale-up switch and software." — Rahim on the Vultr $1.2B order, via Network World

Also reported by: [Network World — HPE Rahim Investor Day](https://www.networkworld.com/article/4229791/hpes-rahim-pace-of-change-in-the-data-center-is-extraordinary.html) — same-story commercial/networking envelope; `source:` remains HyperFRAME.
