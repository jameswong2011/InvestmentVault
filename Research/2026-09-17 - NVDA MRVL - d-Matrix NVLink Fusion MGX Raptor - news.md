---
date: 2026-09-17
tags: [research, daily-intel-triage, news, NVDA, MRVL]
sector: Compute & AI Accelerators
ticker: NVDA
propagated_to: [NVDA, MRVL]
source: 'https://storagenewsletter.com/2026/09/17/d-matrix-adopts-nvidia-nvlink-fusion-rackscale-infrastructure-for-ultra-low-latency-ai-inference'
source_type: news
---

# d-Matrix Adopts Nvidia NVLink Fusion / MGX Rackscale for Raptor Inference XPUs

## Thesis Delta
Consensus still treats custom inference XPUs (and the broader hyperscaler/merchant ASIC wave) as Nvidia *socket* share erosion, and prices open scale-up (UALink / scale-up Ethernet) as the path that keeps those XPUs outside Nvidia's rack perimeter. This 17 September 2026 StorageNewsletter press release is the opposite perimeter move: d-Matrix — a memory-centric inference XPU vendor with Corsair in production and Raptor designed for Fusion from the ground up — is joining Nvidia's NVLink Fusion + MGX AI-factory stack (Vera CPUs, NVLink switches, BlueField-4, ConnectX-9, Spectrum-X), with Astera Labs as the connectivity partner inside the same Fusion ecosystem. That **expands Fusion attach** (another purpose-built inference accelerator that ships *into* Nvidia rackscale rather than competing at the fabric layer) and is a **fabric-share signal against UALink/Ethernet scale-up** for the custom-silicon cohort: if latency-premium decode XPUs standardise on Fusion/MGX, Nvidia captures the rack and fabric even when the die is not a GPU. Supports [[Theses/NVDA - Nvidia]] Fusion-as-containment / AI-factory lock-in (Medium conviction held); restates [[Theses/MRVL - Marvell Technology]] Insight #3 (Fusion as UALink containment — the contained set widens again after MediaTek; Marvell's Low-held fabric hedge via XConn/ESUN/UALink is the watch, not a repair). No named hyperscaler award, no Fusion licence rate, no MLPerf. No conviction/status change.

## Summary
StorageNewsletter (press release edited 17 September 2026, 2:01 pm) reports that d-Matrix announced a multi-year product roadmap collaboration with Nvidia that puts d-Matrix XPUs into the deployed Nvidia AI-factory ecosystem. The centrepiece is an **NVLink Fusion-enabled rack-level system** aimed at AI labs, hyperscalers, and neoclouds that want ultra-low-latency, premium-token inference services. As an NVLink Fusion partner, d-Matrix will work with Nvidia to incorporate its next-generation inference XPUs — starting with **Raptor** — directly into Nvidia's latest rack reference architecture. The named stack under that rack is the full Nvidia factory under-layer: **Vera CPUs**, **NVLink switches**, **BlueField-4 DPUs**, **ConnectX-9 SuperNICs**, and **Spectrum-X Ethernet**. Separately, d-Matrix is partnering with **Astera Labs**, described as a connectivity leader inside the NVLink Fusion ecosystem, for custom high-throughput data-path solutions across the system. The d-Matrix rack itself is **MGX-enabled**: modular, cable-free trays built on Nvidia's MGX ecosystem and supply chain so deployments can reuse the same mechanical, networking, and logistics path as the rest of the Nvidia platform.

Mechanically, the release frames two distinct attach layers that should not be collapsed. **NVLink Fusion** is the scale-up fabric path: a mature, high-bandwidth, low-latency foundation that connects d-Matrix XPUs into Nvidia rack-scale infrastructure so the XPU does not need its own proprietary scale-up stack to sit beside Nvidia GPUs and CPUs. **MGX** is the modular rack/reference-architecture and supply-chain layer: cable-free trays and proven ecosystem parts that let a third-party XPU ship as an MGX-compatible rack SKU rather than a one-off system design. The first engagement point is explicit — Raptor XPUs plugging into the Nvidia MGX rack — with claimed outcomes of higher performance, greater deployment flexibility, and a scalable path to grow Raptor-based inference clusters. Sid Sheth (d-Matrix founder/CEO) calls the collaboration a defining moment toward "infinite inference" and stresses customers deploying d-Matrix inference XPUs *alongside* the broadly available Nvidia AI-factory platform — XPUs and GPUs working together at rack scale. Jensen Huang (Nvidia) restates the Fusion go-to-market: partners integrate custom silicon with Nvidia's NVLink, advanced packaging, rack-scale systems, and networking; Fusion expands accelerator choice for customers building the next generation of AI factories. Jitendra Mohan (Astera Labs CEO) positions purpose-built connectivity as what turns innovative compute into high-performing AI factories, and ties the d-Matrix partnership to high-throughput, low-latency inference inside the Fusion ecosystem.

The commercial framing is a **premium-token / agentic-inference** story, not a training-FLOPS story. As agentic workloads spike inference demand, service providers want mixed-architecture systems that match economics to phase. The d-Matrix MGX rack targets latency-sensitive applications — AI coding assistants, real-time chatbots, voice agents — where interactivity is paramount and customers will pay a premium for speed. The architectural claim is **heterogeneous disaggregation** across the same Nvidia rack: operators can split a workload between d-Matrix Raptor XPUs and **Nvidia Vera Rubin**, assigning compute-heavy **prefill** to GPUs and latency-sensitive **decode** to d-Matrix inference XPUs. The release's worked example is AI coding — today's popular disaggregated application — where that split is the product pitch. That is the mechanism that makes Fusion attach valuable to Nvidia even when the decode die is not an Nvidia GPU: the rack, NVLink scale-up, BlueField/ConnectX/Spectrum-X under-layer, and MGX logistics stay Nvidia-defined while a specialist XPU owns the token-generation latency envelope.

**Raptor** is positioned as the follow-on to d-Matrix's **Corsair** XPU platform (already in production) and extends a memory-centric architecture. The differentiating hardware claim is a first-of-its-kind **3D DRAM stacking** approach that brings a DRAM memory chip and an SRAM compute chip together into a single "two-story" package — memory physically adjacent to compute rather than hanging off a conventional HBM/interposer path. Technical details were published by IEEE and previewed by co-founder/CTO Sudeep Bhoja at the **2026 Hot Chips** conference; this release does not reprint bandwidth, power, or token/s figures. Raptor is expected to **tape out before year-end** (YE 2026) and was designed from the ground up for NVLink Fusion and the MGX rack-scale ecosystem. It is under active evaluation at AI hyperscalers and frontier labs for the memory-stacking solution and is backed by more than **100 patents**. **Initial availability** of Raptor XPUs integrated into the Nvidia MGX rack is expected **Q4 2027** — a long-dated commercial print (~five quarters from the September 2026 announcement if tape-out lands YE26), so this is a roadmap/ecosystem signal, not a near-term revenue event.

Relative to recent Fusion prints ([[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]] and the late-August NVHBM notes): this is a **third-party inference-XPU attach**, not NVHBM base-die and not MediaTek design-services/$3.5B convertible. MediaTek shepherds *customers'* XPUs into MGX; d-Matrix ships *its own* Raptor die into the same perimeter with Astera Labs on connectivity. Keep the three Fusion families distinct: (1) NVHBM controller, (2) MediaTek channel + convertible, (3) this Raptor rack attach + Q4 2027 availability.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Date / outlet | 17 Sep 2026; StorageNewsletter press-release edit, 2:01 pm | [web: storagenewsletter.com] |
| Collaboration scope | Multi-year product roadmap; d-Matrix XPUs into Nvidia AI-factory ecosystem | [web: storagenewsletter.com] |
| Centrepiece | NVLink Fusion-enabled rack-level system for ultra-low-latency premium token services | [web: storagenewsletter.com] |
| Target buyers named | AI labs, hyperscalers, neoclouds | [web: storagenewsletter.com] |
| First XPU into rack | Raptor (next-gen inference XPU) | [web: storagenewsletter.com] |
| Rack ref-arch stack | Vera CPUs; NVLink switches; BlueField-4 DPUs; ConnectX-9 SuperNICs; Spectrum-X Ethernet | [web: storagenewsletter.com] |
| Connectivity partner | Astera Labs — custom high-throughput solutions inside NVLink Fusion ecosystem | [web: storagenewsletter.com] |
| Rack form factor | MGX platform; modular cable-free trays; Nvidia MGX ecosystem/supply chain | [web: storagenewsletter.com] |
| First engagement point | Raptor XPUs plugging into Nvidia MGX rack | [web: storagenewsletter.com] |
| Workload split | Heterogeneous disaggregation: Raptor XPUs + Nvidia Vera Rubin; GPU prefill / d-Matrix decode | [web: storagenewsletter.com] |
| Example app class | AI coding assistants; also real-time chatbots, voice agents (latency-premium) | [web: storagenewsletter.com] |
| Prior platform | Corsair XPU — currently in production | [web: storagenewsletter.com] |
| Raptor architecture | Memory-centric; 3D DRAM stacking — DRAM chip + SRAM compute chip in one "two-story" package | [web: storagenewsletter.com] |
| Prior technical disclosure | IEEE publication; 2026 Hot Chips preview by CTO Sudeep Bhoja | [web: storagenewsletter.com] |
| Tape-out | Expected before end of year (YE 2026) | [web: storagenewsletter.com] |
| Design intent | Ground-up for NVLink Fusion + MGX rack-scale | [web: storagenewsletter.com] |
| Evaluation / IP | Active eval at AI hyperscalers and frontier labs; >100 patents | [web: storagenewsletter.com] |
| Availability | Initial Raptor-in-MGX availability expected Q4 2027 | [web: storagenewsletter.com] |
| Named customers / deployments / licence $ | None disclosed | [web: storagenewsletter.com] |
| Quotes | Sid Sheth (d-Matrix); Jensen Huang (Nvidia); Jitendra Mohan (Astera Labs) | [web: storagenewsletter.com] |

## Contradiction Check
**Supports** [[Theses/NVDA - Nvidia]] Fusion-as-containment / AI-factory moat (MediaTek Fusion note + late-August NVHBM prints): a merchant inference XPU is pulled *into* NVLink + MGX + BlueField/ConnectX/Spectrum-X rather than used to leave the Nvidia rack. Prefill-on-Vera-Rubin / decode-on-Raptor is thesis-friendly — GPUs keep compute-heavy prefill; Fusion captures specialist decode attach. Huang's "accelerator choice… AI factories" line matches the infrastructure-company framing. Does **not** print bandwidth, power, token economics, a named PO, or a Fusion licence rate — no Outstanding-Q resolution, no conviction-trigger fire (NVDA has none; Medium held). Q4 2027 availability = 2027–2028 factory-mix option, not CY26 revenue.

**Supports / restates** [[Theses/MRVL - Marvell Technology]] Insight #3 (Fusion as UALink containment; Marvell hedged via XConn/ESUN/UALink): d-Matrix widens the Nvidia-side custom-silicon set on the scale-up trichotomy (Ethernet / Fusion / UALink) without a Marvell socket or fabric win. Low-held book read is second-order fabric share — more Fusion/MGX inference XPUs = less open UALink/Ethernet attach for the hedge. First confirming observable still OCP (UALink 1.0 racks vs Fusion; Marvell XConn/ESUN alongside Fusion). CLOSE leg (UALink ≥50% of announced hyperscaler CY28 scale-up + Marvell fabric still NVLink-concentrated) **not** touched — one merchant roadmap, not CY28 share. Does not repair Insight #5 or print T4 co-lead. Astera Labs connectivity partner = Fusion ecosystem colour (Kimball supporter list), not a Marvell UALink hedge payoff.

**Watch / second-order:** prefill/decode disagg is also a memory-bandwidth / KV-cache locality story; Raptor's 3D DRAM+SRAM stack is the pitched decode answer, with no numeric vs HBM-on-GPU decode here. Raptor-in-MGX for premium decode + Vera Rubin for prefill raises Nvidia *rack* attach even if GPU *decode* token share falls — nuance vs models that equate "inference XPU wins" with "Nvidia revenue loses." Soft ecosystem only: Astera Labs role matches MediaTek-note Fusion connectivity colour. No status/conviction change (NVDA Medium; MRVL Low).

Generalist [G-6] · interface/standard control: Fusion remains the proprietary scale-up XPUs must speak inside the Nvidia factory; licensing opaque. Binding layer = scale-up fabric + MGX qualification + decode-latency silicon, not GPU FLOPS. Hunt the bear under "Fusion contains custom silicon": YE tape-out / Q4 2027 slip, unnamed evals, no token/s or $/token vs GPU-only decode, UALink/Ethernet if hyperscalers refuse Nvidia-perimeter lock-in.

## Source Excerpts
> "Being integrated into Nvidia's latest MGX rack-scale infrastructure with NVLink Fusion means our customers can deploy our inference XPUs alongside the broadly available Nvidia AI factory platform." — Sid Sheth, d-Matrix [web: storagenewsletter.com]

> "NVLink Fusion enables partners to integrate custom silicon with Nvidia's deep ecosystem of NVLink, advanced packaging, rack-scale systems and networking technologies." — Jensen Huang, Nvidia [web: storagenewsletter.com]

> "Using heterogeneous disaggregation, operators can split the workload between d-Matrix Raptor XPUs and Nvidia Vera Rubin… GPUs can handle the compute-intensive prefill phase… while d-Matrix inference XPUs speed up the latency-sensitive decode phase." [web: storagenewsletter.com]

> "Through a first-of-its-kind 3D DRAM stacking approach, Raptor brings a DRAM memory chip and an SRAM compute chip together to form a single 'two-story' package." [web: storagenewsletter.com]

> "Initial availability of d-Matrix Raptor XPUs integrated into the Nvidia MGX rack is expected Q4 2027." [web: storagenewsletter.com]
