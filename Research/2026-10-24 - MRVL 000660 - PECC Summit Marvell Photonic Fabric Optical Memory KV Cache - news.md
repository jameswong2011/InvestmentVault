---
date: 2026-10-24
tags: [research, custom-silicon, optical-networking, memory, MRVL, 000660, photonic-fabric, kv-cache, cxl]
sector: Custom Silicon & Networking Semiconductors
ticker: MRVL
source: 'https://convergedigest.com/pecc-summit-marvell-optical-memory-kv-cache'
source_type: news
propagated_to: ['000660', MRVL]
---

# PECC Summit: Marvell Optical Memory Targets KV Cache Bottleneck (Photonic Fabric Memory Appliance)

## Thesis Delta

Consensus treats Celestial AI Photonic Fabric as either a co-packaged-optics add-on or, after the July CXL update, a KV-cache socket that Nvidia has already handed to Ethernet-attached NAND (CMX / BlueField-4). This source gives the first concrete product shape: the Photonic Fabric Memory Appliance (PFMA) pools 16–32 TB of DDR5 behind about 1 TB of HBM3e across up to 16 hosts. Marvell is not going after the scale-up link at all here. It is going after the **G2.5 / G1.5 tier between host DRAM and storage**, the same capacity tier CMX and HBF are chasing. That supports [[Theses/MRVL - Marvell Technology]] Non-consensus Insight #2 (memory disaggregation, not a CPO re-skin) on product definition. It does nothing for validation. The headline "~6× concurrent conversations at comparable TTFT" is **simulation-only**: a Llama-405B workload model on compute traces from an eight-H200 system. The latency figures are **pre-silicon estimates subject to change**. There is still no customer, PO, tape-out date or working-silicon disclosure. MRVL HIGH leg 3 is evidence-touched, not fired. LOW leg 4 is not touched.

For [[Theses/000660 - SK Hynix]], the read is DRAM-positive at the margin, and it is my inference, not the source's claim. If the KV-cache capacity tier lands on optically pooled DDR5 (128 DIMMs per appliance) with an HBM3e cache in front, rather than on NAND/HBF, the pooled-memory tier becomes commodity-server DRAM plus HBM3e. Those are the two products the thesis says SK Hynix is harvesting at peak margin. This is not a Rubin-allocation datapoint. 000660 HIGH/LOW/CLOSE are not touched.

## Summary

Converge Digest reported (published 22 Oct 2026 US time, 23 Oct 07:11 Sydney) on a talk at this week's PECC Summit. In it, Ravi Mahatme, Senior Director of Product in Marvell's Photonic Fabric Business Unit, presented the PFMA as Marvell's answer to an inference bottleneck: keeping the key-value (KV) cache resident so models can reuse earlier context instead of recomputing prefill. His argument is that reasoning models and agentic applications hold longer conversations, so memory has to become a cluster-managed resource rather than a per-accelerator component ("The time has come to stop thinking of memory as a component"). The appliance is rack-mountable. It combines 128 standard DDR5 DIMM slots (16 TB with 128 GB DIMMs, 32 TB with 256 GB DIMMs) with about 1 TB of HBM3e that acts as a cache for the DDR5 pool. Sixteen Photonic Fabric Memory Modules sit behind a passive fiber shuffle, and attached systems see one unified shared address space. There are two attach paths. A PF-NIC card (PCIe Gen6 x16 / CXL 3.x, 2 Tbps, ~300 ns average loaded latency at 1 m of fiber including CXL) goes through a server slot. A PF-Chiplet (>16 Tbps, ~230 ns) is integrated into the XPU package. Marvell places the chiplet-attached variant as a "G1.5" tier just below local GPU HBM, and the server-attached variant as a "G2.5" tier between system DRAM and storage. Mahatme gave ~25–30 m as the practical reach for memory sharing across racks, with roughly 10 ns added per extra metre round trip.

The source's own analysis keeps the claims narrow. The benefit (avoiding repeated prefill, and decoupling a workload from the GPU that generated its cache) depends on serving software being able to find, manage and safely reuse compatible cache entries. Neither attach path makes DDR5 behave like local HBM. Realised performance depends on cache hit rate, DDR bandwidth, access patterns, fiber length and simultaneous demand. The adoption paths also differ in friction. The PCIe/CXL card needs only an expansion slot. The chiplet needs Marvell inside the XPU package design, which is the custom-silicon seat question the MRVL thesis already tracks. Converge Digest places Photonic Fabric (acquired with Celestial AI, closed 2 Feb 2026) as an extension of Marvell's memory strategy beyond Structera CXL expansion and Bravera storage controllers, into optically shared memory across racks.

For depth, I also read two earlier free full-text Converge Digest pieces that the article cites as related coverage. The first is the 22 Aug 2026 write-up of Mahatme's Hot Interconnects talk (20 Aug), `convergedigest.com/marvell-photonic-fabric-shared-memory-kv-cache-ai/`. It gives the simulation method behind the 6× claim and the module-level build. The second is the 20 Aug 2026 FMS interview with Uday Poosarla, `convergedigest.com/marvell-photonic-fabric-32tb-optical-memory-ai/`, which says working silicon was not yet shown publicly and that Marvell expected to "see some working silicon pretty soon." The PECC talk is substantively a re-presentation of the August architecture. The new elements are the G1.5/G2.5 tier framing, the 25–30 m cross-rack reach emphasis and the ~10 ns/m latency slope. No new commercial milestone was disclosed.

## Evidence

| Item | Figure | Status / provenance |
|---|---|---|
| Shared DDR5 capacity per PFMA | 16 TB (128 GB DIMMs) or 32 TB (256 GB DIMMs), 128 DIMM slots | Design spec [1×: convergedigest.com] |
| HBM3e per PFMA | ~1 TB (16 modules × 72 GB = 1,152 GB), write-through cache for DDR5 | Design spec; per-module 72 GB from 22 Aug piece [1×: convergedigest.com] |
| Hosts per appliance | Up to 16 servers, XPUs or a mix, one shared address space | Design spec [1×: convergedigest.com] |
| Memory modules | 16 Photonic Fabric Memory Modules; each ≤8 DDR5 DIMMs (≤2 TB), 7.2 Tbps optical I/O (16 Tx + 16 Rx lanes at 224 Gbps) | Design spec, Aug coverage [1×: convergedigest.com] |
| PF-NIC | PCIe Gen6 x16 / CXL 3.x (3.1 per Aug), 2 Tbps, ~300 ns avg loaded latency at 1 m incl. CXL | **Pre-silicon estimate** [1×: convergedigest.com] |
| PF-Chiplet | >16 Tbps, ~230 ns avg loaded latency at 1 m; requires XPU package integration | **Pre-silicon estimate** [1×: convergedigest.com] |
| Reach | ~25–30 m practical for memory; technology qualified to ~50 m (Aug); ~+10 ns per extra metre round trip | Vendor guidance [1×: convergedigest.com] |
| Optical assembly | Passive fiber shuffle; 32 external laser sources (16 local, 16 remote) | Design spec [1×: convergedigest.com] |
| Tier placement | Chiplet-attached = "G1.5" (below local HBM); server-attached = "G2.5" (between system DRAM and storage) | Marvell positioning [1×: convergedigest.com] |
| Concurrency claim | ~6× concurrent conversations at comparable TTFT, same compute | **Simulation only**, workload-specific, not a measured production benchmark [1×: convergedigest.com] |
| Simulation setup (Aug detail) | Llama-405B; compute traces from 8× H200; baseline 2 TB CPU DRAM vs PFMA 32 TB; parity at 50 conversations; PFMA flat TTFT to ~300 conversations; ~82% KV-cache hit rate | **Simulation only** [1×: convergedigest.com, 22 Aug] |
| Working silicon | Not publicly demonstrated as of Aug; "pretty soon" (Poosarla) | Management comment [1×: convergedigest.com, 20 Aug] |
| Celestial AI deal | Closed 2 Feb 2026; ~$3.25B upfront, up to ~$5.5B with earn-outs | [2 sources: convergedigest.com; vault MRVL thesis] |
| Customer / PO / tape-out date | None disclosed | Absence noted |

## Contradiction Check

- **[[Theses/MRVL - Marvell Technology]] §Key Non-consensus Insights #2 (Celestial = memory disaggregation, not CPO re-skin): supports, on product definition only.** This is the clearest public statement yet that the Celestial product roadmap includes a standalone memory-pool appliance with a CXL card path, not only a scale-up chiplet. The card path matters because it opens a route into existing servers that does not depend on winning an XPU package seat. Marvell's Trainium 3 history makes the package seat the thesis's weakest hand-off.
- **MRVL §Conviction Triggers HIGH leg 3 (disclosed PO or on-schedule end-2026 tape-out): evidence-touched, not fired.** No PO, no named customer and no tape-out date. The latency numbers are still labelled pre-silicon in late October, two months after Poosarla said working silicon would come "pretty soon." That is not a disclosed delay, so **LOW leg 4 is not touched**, but it is the variable to press at the Q3 FY27 print (Nov–Dec 2026). If management cannot show working PFMA or chiplet silicon by then, the "end-2026 tape-out" framing in the Catalysts section should be treated as at risk.
- **MRVL §Bear Case #3 / Risks #2 (July CXL update: NVLink + Ethernet-attached NAND capture the KV-cache socket): partially challenged, not refuted.** The PFMA is aimed squarely at the tier CMX/BlueField-4 NAND and HBF want, and claims hundreds-of-nanoseconds access against storage-class latency. But the only head-to-head offered is against a 2 TB CPU-DRAM baseline, not against an Ethernet-NAND KV tier, and it is simulated. The bear leg stands until a hyperscaler deploys it.
- **[[Macro & Technology/CXL Memory Disaggregation Framework]] latency/reach table: needs a numbers refresh at `/sync`.** The framework lists photonic-fabric reach at 1–10 m and latency at 250–500 ns. The vendor now says 25–30 m practical (50 m qualified) and ~230–300 ns at 1 m plus ~10 ns per metre, so ~480–590 ns at 25–30 m on the PF-NIC path is my arithmetic. At cross-rack distances that sits at or just past the top of the framework's "Photonic Fabric works" band. That is a sharper constraint than the framework currently states.
- **[[Theses/000660 - SK Hynix]] demand mix: mild support for the DDR5-harvest role reversal noted in §Mental Models; no trigger touched.** A pooled-DDR5-plus-HBM3e tier is DRAM content, not NAND content. If it wins the KV tier over HBF/CMX, it adds server-DRAM and HBM3e demand. Against that, a pooled tier that raises utilisation could reduce per-host DRAM over-provisioning [inference]. Net direction is unproven, and nothing here bears on Rubin HBM4 allocation, Samsung share or CXMT. HIGH/LOW/CLOSE not touched.
- **Low-signal flag:** this is largely a re-presentation of the August Hot Interconnects/FMS material at a new venue. The incremental content is framing (G1.5/G2.5) and reach guidance, not commercial progress. It confirms priors and resolves no open question, and `/sync` should weight it that way.

Mental-model triggers: *VLM layer-renter test* (MRVL §Mental Models). The PF-NIC path is an attempt to own a memory layer without renting an XPU seat. It counts as an owned layer only once a customer deploys it. Related sectors: [[Sectors/Custom Silicon & Networking Semiconductors]], [[Sectors/Optical Networking & Photonics]], [[Sectors/DRAM & HBM Memory]]. Related research: [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]] (32 TB / 50 m vendor targets), [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]] (Structera CXL-PNM context), [[Research/2026-09-13 - 000660 SNDK 285A - DeepSeek V4.1 Flash KV Cache HBM Cut - news]] (KV-cache demand elasticity).

## Source Excerpts

- "The time has come to stop thinking of memory as a component." (Ravi Mahatme, Marvell, PECC Summit)
- "Mahatme presented simulation-based analysis suggesting approximately six times as many concurrent conversations at a comparable time-to-first-token using the shared-memory configuration and the same compute resources. The result is workload-specific modeling, rather than a measured production-system benchmark; the presentation also labels its first-word latency targets as pre-silicon estimates subject to change."
- "Neither path makes every DDR5 access behave like local HBM: cache hit rate, DDR bandwidth, access patterns, fiber length and simultaneous demand all affect realized performance."
- "The biggest value from having a shared memory tier is you can have a cross-node KV cache." (Mahatme, Hot Interconnects, per Converge Digest 22 Aug 2026)
- "We will see some working silicon pretty soon." (Uday Poosarla, Marvell, FMS, per Converge Digest 20 Aug 2026)
