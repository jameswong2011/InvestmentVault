---
publish: false
date: 2026-09-01
tags: [research, daily-intel-triage, news, NVDA, MRVL, AVGO]
sector: Custom Silicon & Networking Semiconductors
ticker: NVDA
source: 'https://www.datacenterknowledge.com/data-center-hardware/nvidia-mediatek-bring-custom-chips-to-ai-racks'
propagated_to: [NVDA, MRVL, AVGO, 2454]
source_type: news
---

# Nvidia and MediaTek Bring Custom XPUs onto NVLink Fusion and MGX Racks

## Thesis Delta
Consensus still prices custom XPUs (AWS Trainium/Inferentia, Google TPU, Microsoft Maia) as Nvidia share erosion, and the 26-29 August tape treated NVLink Fusion as an NVHBM story (controller-in-base-die versus HBM4E, Annapurna/Trainium4, Samsung 8-Hi ask). Shane Snider's 31 August 2026 Data Center Knowledge write-up of Nvidia's Monday media Q&A is a different perimeter move: an expanded MediaTek partnership putting custom XPUs on pre-validated NVLink Fusion into MGX AI-factory racks, plus a $3.5B convertible-bond take-up, so Nvidia is capitalising the SoC/packaging partner that keeps heterogeneous silicon inside an Nvidia-defined factory rather than competing with it at the accelerator socket. That supports [[Theses/NVDA - Nvidia]] Fusion-as-containment; restates [[Theses/MRVL - Marvell Technology]] Insight #3 (Fusion as UALink containment; MediaTek now on the same custom-silicon supporter list as Marvell); and is a watch for [[Theses/AVGO - Broadcom]] if MediaTek's Fusion XPU franchise contests Broadcom custom-ASIC seats. No named customers or deployments; licensing undisclosed. No conviction-trigger fire.

## Summary
Nvidia is opening rack-scale AI infrastructure to custom accelerators from hyperscalers and other AI developers, expanding NVLink beyond its own processors, and the vehicle here is an expanded partnership with MediaTek rather than a new memory product. Customers can design their own AI accelerators (XPUs) on a pre-validated NVLink Fusion platform and integrate them into Nvidia-connected AI-factory infrastructure built around the Modular GPU Accelerated (MGX) ecosystem; Nvidia also invested $3.5 billion in convertible bonds issued by MediaTek. Dion Harris (senior director, HPC and AI hyperscale infrastructure solutions at Nvidia) put the customer-facing claim as more freedom to innovate without rebuilding the entire AI factory around custom silicon. Distinct from the 26-29 August NVHBM / NVLink Fusion notes ([[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]], [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]], [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]): those moved Nvidia's memory controller into the HBM base die and named Annapurna/Trainium4 plus an unverified Samsung 8-Hi ask; this note is MediaTek as the design-and-packaging channel for custom XPUs into MGX/NVLink Fusion, plus the $3.5B convertible take-up. Do not collapse the two into one Fusion print.

The announcement sits in the hyperscaler-builds-its-own-processor cycle the vault already models (AWS Trainium/Inferentia, Google TPU, Microsoft Maia), and Nvidia's stated strategy is to make that custom silicon interoperable with its rack-scale stack rather than to stop it. NVLink Fusion is framed as a pre-validated foundation combining Fusion connectivity with NVLink-C2C, HBM, and chiplet technologies, so customers keep accelerator design while using Nvidia IP for other system elements (Harris: customers can focus on differentiated compute). MGX is the modular server and rack reference architecture Harris says customers can tap so they do not reinvent the wheel. MediaTek provides SoC design and packaging for custom XPU customers; Nvidia provides connectivity and rack-scale infrastructure. Harris's production list is packaging, HBM, I/O, and networking, plus qualification and certification of rack-scale systems at data-centre scale. The companies did not identify customers developing XPUs through the MediaTek relationship and did not announce any specific data-centre deployments. Harris said the offer will be available to all of MediaTek's custom XPU partners; the licensing model has not been disclosed beyond 'some licensing elements in place'.

Matt Kimball (vice president and principal analyst, Moor Insights & Strategy) supplies the competitive frame: heterogeneity is the future of AI, those processors need high-speed scale-up inside large systems, and there are three options (scale-up Ethernet, NVLink Fusion, UALink), each requiring broad ecosystem support to be meaningful. He places MediaTek onto the Fusion custom-silicon supporter list already occupied by Astera Labs, Marvell, Samsung, and AIchip, with Arm, Intel, Qualcomm, and SiFive on the CPU side. Nvidia announced NVLink Fusion in May 2025. Harris added that AWS plans to use a mix of its own processors and Nvidia infrastructure, including NVLink-C2C and NVLink switch, the same coexistence pattern already logged via Annapurna/Trainium4 rather than a new AWS award. UALink is the open-standard alternative; AMD is incorporating it into Helios (72 MI455X with Epyc and Pensando), UALink for scale-up and Ethernet for scale-out. Harris recast Nvidia as an AI infrastructure company whose customers need different architectures for different workloads, and declined the ownership framing when asked whether the longer-term objective is to control the architecture regardless of which accelerator sits in the rack. The MediaTek partnership also continues on local AI (future RTX Spark and DGX PC) and automotive, mapping onto N1X / GB10 and Dimensity Auto already on [[Theses/2454 - MediaTek]] rather than a new PC or auto print; for data centres the immediate expansion is NVLink Fusion support for custom accelerators from MediaTek's customers.

## Framework / Mental Model
Kimball's scale-up trichotomy is the source's named typology: (1) scale-up Ethernet, the established data-centre networking approach now being asked to do intra-rack accelerator connectivity as well as scale-out; (2) NVLink Fusion, Nvidia's proprietary scale-up fabric, now being licensed (terms undisclosed) so custom XPUs can sit inside an Nvidia-connected MGX factory; (3) UALink, an open standard with AMD among its supporters, instantiated here as Helios scale-up with Ethernet scale-out. All three 'require broad ecosystem support to be meaningful'. Apply it by asking which fabric a given custom XPU actually ships on, and whether the design partner (MediaTek, Marvell, Broadcom, Alchip) is being pulled inside Nvidia's perimeter or kept on the open/UALink/Ethernet side.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Date / byline | 31 Aug 2026; Shane Snider, Data Center Knowledge; Nvidia media Q&A on Monday | [web: datacenterknowledge.com] |
| Partnership | Expanded Nvidia-MediaTek; custom XPUs on pre-validated NVLink Fusion into MGX AI-factory racks | [web: datacenterknowledge.com] |
| Nvidia investment | $3.5B convertible bonds issued by MediaTek | [web: datacenterknowledge.com] |
| Fusion announced | May 2025 | [web: datacenterknowledge.com] |
| Fusion stack named | Fusion + NVLink-C2C + HBM + chiplets; customer keeps accelerator design | [web: datacenterknowledge.com] |
| Rack under-layer | MGX modular server and rack reference architecture | [web: datacenterknowledge.com] |
| MediaTek role | SoC design and packaging for custom XPU customers | [web: datacenterknowledge.com] |
| Nvidia role | Connectivity and rack-scale infrastructure | [web: datacenterknowledge.com] |
| Production requirements named | Packaging, HBM, I/O, networking; rack-scale qualify/certify at data-centre scale | [1×: Harris via DCK] |
| Named XPU customers / deployments | None | [web: datacenterknowledge.com] |
| Availability claim | Available to all of MediaTek's custom XPU partners | [1×: Harris via DCK] |
| Licensing | Undisclosed; some licensing elements in place | [1×: Harris via DCK] |
| AWS posture (this piece) | Mix of own processors + Nvidia infra, including NVLink-C2C and NVLink switch | [1×: Harris via DCK] |
| Hyperscaler custom named | AWS Trainium/Inferentia; Google TPU; Microsoft Maia | [web: datacenterknowledge.com] |
| Fusion custom-silicon supporters (Kimball) | MediaTek joins Astera Labs, Marvell, Samsung, AIchip | [1×: Kimball / Moor Insights via DCK] |
| Fusion CPU-side supporters (Kimball) | Arm, Intel, Qualcomm, SiFive | [1×: Kimball / Moor Insights via DCK] |
| Scale-up trichotomy | Scale-up Ethernet; NVLink Fusion; UALink | [1×: Kimball / Moor Insights via DCK] |
| UALink rack example | AMD Helios: 72 MI455X + Epyc + Pensando; UALink scale-up, Ethernet scale-out | [web: datacenterknowledge.com] |
| Scale-out stack (Nvidia) | Spectrum-X Ethernet and InfiniBand, complementary to NVLink scale-up | [web: datacenterknowledge.com] |
| Chip-level attach | NVLink-C2C connects CPUs and GPUs | [web: datacenterknowledge.com] |
| Non-DC continuation | RTX Spark and DGX PC; automotive (MediaTek + Nvidia AI/graphics) | [web: datacenterknowledge.com] |

## Contradiction Check
**Supports** [[Theses/NVDA - Nvidia]] §Industry Context custom-ASIC coexistence (hyperscalers run mixed fleets; ASICs win inside a co-designed static envelope and still buy Nvidia for dynamic-comms / factory infrastructure) and the Fusion-as-containment read already logged from the 27-28 August NVHBM notes: this piece does not add a bandwidth/power slide or a Trainium4 controller location, it adds the MediaTek design/packaging channel and a $3.5B convertible that puts Nvidia capital on the partner that shepherds third-party XPUs into MGX. Harris's 'AI infrastructure company' line is the same systems-moat claim as CUDA/NVLink, now spoken as a go-to-market for other people's silicon. Does not print a named XPU customer, a Fusion licensing rate, or an InferenceX/MLPerf datapoint, so it does not resolve Outstanding Q on CUDA durability versus ASIC maturation and does not fire anything (NVDA has no Conviction Triggers section). AWS mixed-fleet colour here is consistent with Annapurna/Trainium4 Fusion already in vault, not a second AWS award.

**Supports / restates** [[Theses/MRVL - Marvell Technology]] Insight #3 (Nvidia's Fusion investment is a UALink containment move; Marvell is the contained party, hedged via XConn/ESUN): Kimball now lists MediaTek alongside Marvell, Astera Labs, Samsung, and AIchip as Fusion custom-silicon supporters, which widens the contained set rather than privileging Marvell's $2B seat. First confirming observable remains OCP Global Summit October 2026 (UALink 1.0 rack commitments versus Fusion deployments; whether Marvell shows XConn/ESUN silicon alongside Fusion). CLOSE trigger leg 4 (UALink wins 50% or more of announced hyperscaler CY28 scale-up commitments AND Marvell fabric revenue still NVLink-concentrated) is not touched: Helios is one AMD rack architecture, not a hyperscaler CY28 commitment share. Does not repair Insight #5 (Trainium 3 lost to Alchip) or print a T4 co-lead. Second-order: MediaTek as Fusion XPU shepherd is a new design-services competitor inside the same Nvidia perimeter Marvell already occupies.

**Watch / second-order** [[Theses/AVGO - Broadcom]] complementary-fleet thesis (Tomahawk sits in the data path regardless of compute vendor; XPU growth does not require Nvidia to lose share) and the MediaTek-as-Google-cost-down-vehicle watch already on [[Theses/2454 - MediaTek]] Insight #1. If MediaTek's Fusion XPU book is mostly non-Google, Nvidia-attached inference XPUs, it is incremental design-services TAM that does not need to take a Broadcom TPU socket; if it is a path for an AVGO XPU customer to run custom silicon inside NVLink Fusion / MGX, it is a fabric-attach choice that still leaves Tomahawk on scale-out Ethernet and does not, on this article, move a named XPU award. AVGO has no Conviction Triggers. No status or conviction change on NVDA, MRVL, or AVGO.

**Related, not a holding:** [[Theses/2454 - MediaTek]] already lists NVLink Fusion as a partner adjacency and owns N1X / GB10 / Dimensity Auto; the $3.5B Nvidia convertible is new versus that thesis (which flags a $5B financing in the bear case without naming Nvidia as taker). Outstanding Q#2 (second hyperscaler ASIC anchor beyond Google) and Q#3 (defensible packaging/interconnect IP versus turnkey) are the live questions this partnership could answer, and this article answers neither: no second named DC customer, no IP split beyond 'SoC design and packaging'. RTX Spark / DGX PC / automotive continuation is colour on OQ#8, not a materiality print. Named Fusion peers [[Theses/ALAB - Astera Labs]] and UALink/Helios [[Theses/AMD - Advanced Micro Devices]] are ecosystem context, not book impact.

Generalist [G-6] · interface/standard control: Fusion is the proprietary scale-up standard Nvidia is now offering to other people's XPUs, with licensing still a black box, so pricing power is asserted not evidenced. Industry #8 · architecture transitions remap the bottleneck: the binding layer here is scale-up fabric plus rack qualification, not the GPU die. VLM · layer-renter: MediaTek still rents Arm above, TSMC below, now Nvidia fabric beside ([[Theses/2454 - MediaTek]] Insight #3). Cross-model agreement on 'Fusion contains custom silicon' is the cue to hunt the bear: unnamed customers, undisclosed licence, UALink/Helios as the open alternative, and a $3.5B convertible that could be a containment payment rather than a demand print.

## Source Excerpts
> "Ultimately, this gives customers more freedom to innovate without having to rebuild the entire AI factory around custom silicon." Dion Harris, Nvidia [web: datacenterknowledge.com]

> "There are effectively three options. Scale-up Ethernet, NVLink Fusion, and UALink." Matt Kimball, Moor Insights & Strategy [web: datacenterknowledge.com]

> "This will be available to all of MediaTek's custom XPU partners." Harris [web: datacenterknowledge.com]

> "Nvidia is an AI infrastructure company. Customers need different architectures for different workloads." Harris [web: datacenterknowledge.com]
