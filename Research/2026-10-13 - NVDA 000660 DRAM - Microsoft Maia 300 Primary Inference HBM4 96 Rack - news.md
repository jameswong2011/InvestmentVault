---
date: 2026-10-13
tags: [research, daily-intel-triage, news, semiconductors, custom-silicon, NVDA, 000660, DRAM, Maia, Microsoft, HBM4, inference]
sector: Semiconductors & AI Infrastructure
ticker: NVDA
source: 'https://storagereview.com/news/microsoft-maia-300-hbm4-n2p-chiplet-96-accelerator-rack'
source_type: news
propagated_to: []
---

# Microsoft Maia 300: HBM4 N2P Chiplet 96-Accelerator Rack Becomes Primary Inference from 2027

*Microsoft announced at OCP that Maia becomes "the primary inference system for Microsoft products and services" at multi-gigawatt scale from 2027. That lowers the GPU ceiling inside one of the biggest owned inference workloads, but the part is built around memory bandwidth and keeps eight HBM4 stacks (288GB) on every accelerator.*

## Thesis Delta
Consensus still files Microsoft Maia as the weakest of the hyperscaler ASICs. In that view the custom-silicon threat to [[Theses/NVDA - Nvidia]] is mostly a TPU/Trainium question, and NVDA share loss gets priced as a straight loss for the whole AI-semis complex. This source implies two things that cut against that. **(1) For NVDA:** Microsoft has now committed in writing (Guthrie, announcing Maia 300 at OCP) to making Maia its *primary* first-party inference platform at multi-gigawatt scale from 2027. That is the "owned, static, at-scale" envelope from the thesis's workload-conditional frame, but much bigger than the frame assumed. It is the clearest named inference-share falsifier the thesis has received from a top-tier GPU buyer, though it is limited to first-party inference: training and rentable Azure capacity stay on NVIDIA/AMD. **(2) For [[Theses/000660 - SK Hynix]] / DRAM:** the shift away from GPUs does not shrink HBM. Maia 300 raises per-accelerator memory bandwidth 2.5x while FP4 compute rises only 37%. Rack HBM capacity per kW stays flat, and rack HBM bandwidth per kW roughly doubles. Each inference gigawatt moved off GPUs still carries the same Rubin-class 288GB HBM4 load. The memory BOM is vendor-agnostic between GPU and ASIC. The open question is which vendor supplies Maia's stacks, and the source does not say. No conviction trigger fires. NVDA has no registered `## Conviction Triggers` to test, and 000660's triggers are keyed to Nvidia Rubin allocation and Samsung share, not ASIC demand.

## Summary
StorageReview reports that Microsoft unveiled Azure Maia 300 today at the OCP Global Summit. It is the third generation of Microsoft's in-house inference accelerator and its first multi-chiplet design. The architecture separates compute from I/O and memory control: a main compute die on TSMC N2P, two I/O dies and four memory dies, attached to eight HBM4 stacks for 288GB at 18TB/s within a 950W TDP. Compute is organised as four clusters of 12 tiles. Each tile has a tensor unit, a vector processor, a reshaper, a DMA engine and local SRAM, with shared cluster SRAM and a network-on-chip above them. Microsoft calls this a "software-defined dataflow architecture", in which software decides where data sits across local memories, DMA engines and the network. The SoC exposes PCIe Gen6 x16 to the host and 32 × 400Gb/s Ethernet ports through an on-die AI network controller that serves as the scale-up fabric. SiliconANGLE adds that a device-control chiplet handles power, telemetry and support tasks, and that two auxiliary chiplets move data in and out.

The article's central point is that this is a memory-bound decode part, not a FLOPS part. From Maia 200 (monolithic N3P, six HBM3E stacks) to Maia 300, capacity rises from 216GB to 288GB and bandwidth from 7.1TB/s to 18TB/s, while FP4/FP8 peak compute only moves from 10.1/5.1 to 13.8/6.9 POPS. The memory system also changes from uniform access to a NUMA layout across chiplets, so data can sit next to the compute that uses it. Enhanced MXFP4 and hardware data-type conversion cut the bytes moved per token for both compute and KV cache. Kernels can use on-die SRAM as a software-managed scratchpad to keep traffic off HBM. Microsoft credits these changes for a claimed >2.5x performance-per-watt gain even though TDP rises from 750W to 950W. StorageReview's reading is that the chip targets the decode phase of long-context and agentic inference, where the bottleneck is keeping the arithmetic units fed. It also shows how a hyperscaler sizes an inference part when it owns the workload end to end.

At rack scale, accelerator count doubles to 96 and rack power rises from 64kW to 167kW, about 1.74kW per slot including networking, cooling and power conversion. Per rack, that is 27.6TB of HBM, 1,728TB/s of aggregate bandwidth and 1,324 POPS of FP4, against 10.4TB, 341TB/s and 485 POPS for Maia 200. Two-tier Ethernet scale-up with Microsoft's custom AI transport reaches a 12,288-accelerator superpod, double the roughly 6,000 of the prior generation. The same communication semantics apply whether a job uses 16 accelerators or four racks. The rack diagram shows expert-parallel traffic between shards, the pattern large mixture-of-experts models create at serving time. SiliconANGLE says this unified in-rack/inter-rack model removes the need for extra host CPUs or standalone network chips and reduces stranded accelerators. Its quote from Borkar and Dighe: jobs can "use capacity across rack boundaries".

The deployment signal matters more than the specs. Maia 200 is already in production behind Microsoft Copilot and the MAI model team. GitHub Copilot and Microsoft Foundry move onto it by year-end, with deployments in the US, Europe and Australia. Microsoft claims up to 1.7x more tokens per watt than its GPU infrastructure for built-in features in Teams, Copilot and Cowork. Maia 300 production deployments start in 2027. StorageReview adds the qualifiers. NVIDIA and AMD remain in Microsoft's training fleet. Maia is not offered as a rentable Azure instance. The headline claim of 40% more tokens per megawatt than "leading GPU-based systems" names no GPU, model or serving configuration, and nobody outside Microsoft can test it. SiliconANGLE reads the comparison as "likely a reference to Nvidia products". It also notes that Maia 300's 288GB matches Nvidia's flagship Rubin, while its memory bandwidth is about 20% lower. More detail is promised at Ignite in November.

## Evidence

**Accelerator: Maia 200 → Maia 300**

| Metric | Maia 200 | Maia 300 | Change | Tag |
|---|---|---|---|---|
| Process / packaging | N3P monolithic | N2P compute die + 2 I/O + 4 memory dies | chiplet | [web: storagereview.com] |
| HBM stacks / generation | 6 × HBM3E | 8 × HBM4 | +2 stacks | [web: storagereview.com] |
| HBM capacity | 216GB | 288GB | +33% | [web: storagereview.com] |
| HBM bandwidth | 7.1TB/s | 18TB/s | ~2.5x | [web: storagereview.com] |
| FP4 / FP8 peak | 10.1 / 5.1 POPS | 13.8 / 6.9 POPS | +37% FP4 | [web: storagereview.com] |
| TDP | 750W | 950W | +27% | [web: storagereview.com] |
| Perf per watt | — | >2.5x vs Maia 200 | Microsoft claim | [1×: Microsoft via storagereview.com] |
| HBM bandwidth per watt | — | ~2x vs Maia 200 | Microsoft claim | [1×: Microsoft via storagereview.com] |
| Scale-up BW per accelerator (bidir.) | 2.8TB/s | 3.2TB/s | +14% | [web: storagereview.com] |
| Host / fabric I/O | — | PCIe Gen6 x16; 32 × 400Gb/s Ethernet | — | [web: storagereview.com] |
| Capacity vs Nvidia Rubin | — | 288GB (same as Rubin) | parity | [1×: siliconangle.com] |
| Bandwidth vs Nvidia Rubin | — | ~20% lower | deficit | [1×: siliconangle.com] |

**Rack and pod**

| Metric | Maia 200 rack | Maia 300 rack | Change | Tag |
|---|---|---|---|---|
| Accelerators / rack | 48 (implied, "doubles") | 96 | 2x | [web: storagereview.com] |
| Rack power | 64kW | 167kW | 2.6x | [web: storagereview.com] |
| Power per slot (all-in) | — | ~1.74kW | — | [web: storagereview.com] |
| Rack HBM capacity | 10.4TB | 27.6TB | 2.7x | [web: storagereview.com] |
| Rack HBM bandwidth | 341TB/s | 1,728TB/s | 5.1x | [web: storagereview.com] |
| Rack FP4 | 485 POPS | 1,324 POPS | 2.7x | [web: storagereview.com] |
| Rack token throughput | 1x | up to 7x | Microsoft claim | [1×: Microsoft via storagereview.com] |
| Superpod size | ~6,000 | 12,288 | ~2x | [2 sources] |
| Tokens per MW vs "leading GPU-based systems" | — | +40% (GPU, model and config unnamed) | unverifiable | [1×: Microsoft via storagereview.com] |

**Derived intensity (per kW of rack power)**: our arithmetic from the figures above

| Ratio | Maia 200 | Maia 300 | Read | Tag |
|---|---|---|---|---|
| HBM capacity per rack-kW | ~0.16TB | ~0.17TB | flat (+2%) | [est.] |
| HBM bandwidth per rack-kW | ~5.3TB/s | ~10.3TB/s | ~1.9x | [est.] |
| FP4 per rack-kW | ~7.6 POPS | ~7.9 POPS | flat (+5%) | [est.] |
| HBM4 stacks per GW of rack power | — | ~4.6M (≈6,000 racks × 96 × 8) | upper bound; excludes facility overhead | [est.] |
| HBM capacity per GW of rack power | — | ~165PB | upper bound | [est.] |

**Deployment and positioning**

| Item | Detail | Tag |
|---|---|---|
| Maia 300 production start | 2027, "multi-gigawatt" Maia deployments | [2 sources] |
| Strategic role | "primary inference system for Microsoft products and services" (Guthrie) | [web: storagereview.com] |
| Maia 200 status | In production: Copilot, MAI; GitHub Copilot + Foundry by year-end; US/EU/Australia | [web: storagereview.com] |
| Maia 200 vs own GPU fleet | up to 1.7x tokens per watt (Teams/Copilot/Cowork built-ins) | [1×: Microsoft via storagereview.com] |
| Training fleet | NVIDIA and AMD remain | [web: storagereview.com] |
| External availability | Not offered as an Azure instance type | [web: storagereview.com] |
| Tray / cooling | 4 accelerators per tray; liquid-cooled 96-accelerator rack | [1×: siliconangle.com] |
| Next disclosure | Ignite, November | [web: storagereview.com] |

## Contradiction Check
- **[[Theses/NVDA - Nvidia]] §Outstanding Questions (CUDA durability as hyperscaler ASICs mature for inference; share 87%→75% vs →60% by 2028).** This **challenges** the base path. The thesis asks whether hyperscalers are moving *away* from Nvidia for inference or adding ASICs for incremental workloads. For Microsoft's first-party products, the answer is now "away": Maia becomes *primary*, not incremental, from 2027. It does **not** settle the share number. Training stays on NVIDIA/AMD, Azure's rentable fleet is untouched, and the 40% tokens/MW claim cannot be verified. The InferenceX Q3 CY2026 apples-to-apples read remains the cleaner falsifier. This is the strongest direct evidence yet for the bear-leaning "toll is workload-conditional" refinement in §Mental Models (Industry-Semis #8 / VLM §3).
- **§Key Non-consensus Insights #1 (CUDA general-purpose vs ASIC frozen-architecture bet).** This is **partly challenged**. Maia 300 is clearly designed around today's MoE/agentic decode pattern: expert-parallel traffic, KV-cache compression, MXFP4. That is the frozen-architecture bet the Insight says fails on an ~18-month cadence. But Microsoft is placing it inside a closed loop it fully controls, where re-spin risk falls on Microsoft, not on merchant buyers. The Insight's protective argument works less well when the ASIC owner is also the workload owner.
- **§Industry Context ("Microsoft's Maia chips are ramping").** Upgrade from "ramping" to "committed primary inference, multi-GW 2027". Consistent with, and stronger than, [[Research/2026-08-15 - TSM NVDA - Microsoft Maia 300 TSMC - news]] (which framed NVDA as reserved for paying Azure customers).
- **[[Theses/000660 - SK Hynix]] §Conviction Triggers.** Neither the HIGH nor the LOW trigger is touched, because both are keyed to Nvidia Rubin HBM allocation and Samsung HBM4 share. The read is **mildly supportive** of the HBM-demand leg: a GPU→ASIC shift keeps 8 × HBM4 per accelerator and doubles bandwidth intensity per watt. Two unresolved points: (a) Maia's HBM vendor is not named, so this is demand for the HBM pool, not attributable 000660 share; (b) SRAM scratchpad, NUMA placement and MXFP4 explicitly aim to *cut* HBM bytes per token, which is a per-token efficiency headwind against the per-GW content tailwind. DRAM sleeve: same read, through HBM's pull on wafer capacity.
- **Mental-model triggers fired:** Industry-Semis #8 (architecture transition remaps the bottleneck from FLOPS to memory bandwidth); VLM §3 (toll is workload-conditional: owned, static, at-scale inference leaves CUDA). Neither implies a conviction or status change.

## Risks / What Would Change This
- **Claim verifiability:** the 40% tokens/MW and 7x rack throughput figures are Microsoft-only and unauditable. If Ignite discloses the baseline as Hopper or early Blackwell rather than GB300/Rubin, the NVDA falsifier weakens materially.
- **Execution slip:** first chiplet generation, new N2P node, HBM4 and a 167kW liquid-cooled rack all land at once. A 2027 slip would hand the interim inference capacity back to GPUs.
- **Scope creep the other way:** if Microsoft later offers Maia as a rentable Azure instance, or extends it into post-training/RL, the NVDA read worsens beyond first-party inference.
- **HBM efficiency:** if software-managed SRAM and MXFP4 cut HBM traffic faster than token demand grows, HBM content per accelerator could plateau in the next Maia generation even while bandwidth per stack rises.

## Source Excerpts
> "We will scale our Azure Maia family to multi-gigawatt deployments starting in 2027, making Maia the primary inference system for Microsoft products and services." (Scott Guthrie, EVP Cloud + AI)

> "Jobs can use capacity across rack boundaries, reducing stranded accelerators when workload sizes do not align with the physical rack configuration." (Borkar and Dighe, via SiliconANGLE)

Also reported by: SiliconANGLE (Maria Deutscher).

## Open Questions
- Which HBM4 vendor(s) supply Maia 300, and at what split between SK hynix, Samsung and Micron?
- What GPU, model and serving configuration sit behind "40% more tokens per megawatt", and will Ignite in November disclose them?
- How much of Microsoft's 2027 inference gigawatts does "multi-gigawatt" Maia represent? Is the remaining GPU inference fleet only the rentable Azure capacity?
