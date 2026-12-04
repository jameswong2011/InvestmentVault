---
date: 2026-11-25
tags: [research, Semiconductors, ALAB, NVDA, AMD, AVGO]
sector: Custom Silicon & Networking Semiconductors
ticker: ALAB
source: 'https://daily.semidoped.com/p/new-episode-corneliss-next-fabric'
source_type: video-transcript
title: '🎙️ NEW EPISODE: Cornelis’s Next Fabric Will Accelerate KV Cache and MoE in the Network'
publication: Semi Doped
speakers: 'Lisa Spelman (CEO, Cornelis Networks); Austin (Semi Doped host)'
propagated_to: [ALAB, NVDA, AMD, AVGO]
---

# Cornelis’s Next Fabric Will Accelerate KV Cache and MoE in the Network

## Thesis Delta

Consensus treats the answer to idle AI accelerators as more network bandwidth, and treats in-network compute as either a closed Nvidia feature (SHARP on InfiniBand/NVLink) or a niche collectives offload that merchant scale-up vendors will commoditise. Cornelis Networks CEO Lisa Spelman argues the opposite on both counts: bandwidth growth has not closed the compute-to-network gap ("if anything, it’s widened"), so the fix is a fully programmable compute layer inside the NIC and switch that runs KV cache acceleration, MoE work and collectives as data moves, sold into the non-Nvidia, standards-based (Ethernet, UALink, ESUN) scale-up and scale-out market. For the vault this is a new private entrant on exactly the question [[Theses/ALAB - Astera Labs]] leaves open (is COSMOS in-network compute a moat or a replicable feature?), a third-party fabric option that strengthens the open-rack story in [[Theses/AMD - Advanced Micro Devices]], and an explicit admission that the integrated [[Theses/NVDA - Nvidia]] DGX-style buyer sits outside Cornelis's serviceable market today. No price call, no conviction or status change; no Conviction Trigger variable is directly observed (ALAB CLOSE leg names Broadcom Atlas / Marvell, not Cornelis).

Mental-model triggers for a later `/sync` (ingest does not write thesis or sector bodies): [[Lens - Value Layer Monopoly]] — if in-network compute becomes programmable and multi-vendor across open standards, the value layer for utilisation gains shifts from the protocol owner (SHARP inside NVLink/InfiniBand) toward whoever ships the most usable software on top of the cores, which is where Spelman says Cornelis is putting its effort; Generalist [G-10] base rates — the reference class of "first instantiation is directionally right but fails on flexibility" (Spelman's own read of SHARP) is a prior for judging whether COSMOS-style in-network compute keeps value; [[Industry - Semiconductors]] timing/qualification gate — a 250-person vendor routing through 50+ OEM design wins is a qualification story, not a share story, until named AI deployments appear.

## Summary

Semi Doped host Austin interviews Lisa Spelman, CEO of Cornelis Networks, a roughly 250-person high-performance networking company that designs SuperNICs and switches for AI and HPC. Spelman's starting claim is that AI infrastructure spending has outrun its productivity: of all the data-centre capacity being built, only about half is utilised at any given time, and she stresses this is not because demand is missing but because of inefficiency in the system. She frames a 100,000-GPU cluster as delivering roughly 50,000 GPUs of effective capacity, wasting more than $1.5B a year and large amounts of power, and argues the waste compounds into capacity, power and fab-supply problems. Her second premise is that workloads keep changing shape (training gave way to inference as the dominant workload, and inference models themselves keep shifting), so hardware has to become more flexible to keep up with software. Austin adds that the waste extends beyond GPUs to the HBM customers are paying for, and that hyperscaler free cash flow is being squeezed by the spend.

The company's product is a full stack: self-designed NIC and switch silicon manufactured in a semiconductor fab, the boards and top-of-rack ("pizza box") switches built around them, and open-source software that is meant to deliver the acceleration without application changes. Cornelis came out of Intel: one founder helped write the InfiniBand specification, Intel brought in parts of the team from QLogic and from Cray to build a new architecture for highly parallel compute, and in 2020 the team spun out and acquired the IP it had developed inside Intel. Spelman says the spin-out let Cornelis support a broader set of compute partners (Intel CPUs, Nvidia GPUs, Arm, and a recently announced, strengthening partnership with AMD). The native architecture, Omni-Path, is pitched as the lowest-latency, highest-message-rate HPC fabric, and the first generation (CN5000) has been available through OEMs since around mid-2025. The second generation, CN6000, launched the week of recording and is Cornelis's first Ethernet-based SuperNIC: it carries some Omni-Path performance characteristics but is fully interoperable with, for example, a Broadcom switch. A third generation is coming. Across current and next-generation products the company claims more than 50 OEM design wins, with Dell, Lenovo, Supermicro, NEC, Fujitsu and Quanta named.

The core of the episode is the "Active Compute Fabric", which Spelman presents as a new category rather than a feature. A conventional network is passive: it moves packets from A to B as fast as possible. Over the last decade the industry has added bandwidth at a pace she calls phenomenal, yet the gap between compute capability and what the network can keep up with has not closed. Her phrase is that adding bandwidth alone is "bringing a knife to a gunfight"; instead "you have to support compute with compute". The next-generation fabric puts real AI-capable compute cores in the NIC and a large number of them in the switch, forming a new compute layer distributed across the network. She distinguishes this from a DPU (a small amount of compute mostly for network offload) and says the cores run active work on the AI workload: KV cache acceleration as data moves, MoE work, HPC accelerations and in-network collectives. She credits Nvidia's SHARP as directionally right but says its lack of flexibility and programmability probably hurt adoption; Cornelis's cores are fully programmable and user-accessible, so hyperscale customers with large network-software teams can run their own algorithms (or security and telemetry), while Cornelis builds standard KV-cache and MoE software for everyone else. The next-generation switches will support both UALink and ESUN for at least the first two generations, with scale-up treated as semi-custom work (same base silicon, different board, platform, software and feature enablement per customer), and Cornelis expects to narrow if the market narrows to one standard.

The go-to-market argument is explicitly not aimed at the Nvidia turnkey buyer. Spelman says a customer whose only competitive metric is how many Nvidia GPUs it can sell is "probably not a perfect customer fit", and that the fully integrated DGX-style system is "just not part of our SAM right now". The target is the solution builder (neoclouds, AI labs, mixed-use HPC/AI sites and, increasingly, enterprises) that will combine, say, a different CPU, an Nvidia or AMD GPU and a Cornelis network to get differentiated inference or training economics, sold through OEM-validated reference architectures so the integration burden does not fall on the customer. Cornelis wins by benchmarking the customer's own workload on its fabric versus another network; the advantage applies to network-bound workloads, not compute-bound ones. HPC wins at Lawrence Livermore and the Texas Advanced Computing Center have opened AI conversations over the past 18 months or so as buyers recognised the overlap between HPC and AI requirements. On enterprises, Spelman expects an on-prem (largely colo and private-cloud) inference wave driven by data control and cost, cites an IDC October prediction that enterprises will move 60% of AI workloads from proprietary to open-source models by 2028, and says OEMs such as Dell can sell Cornelis inside a box without even naming it. The scope of the claims is a single vendor's CEO describing her own roadmap: there are no revenue, share, pricing or benchmark figures for the Active Compute Fabric, no named AI customer, and no ship date for the third generation.

Two further threads frame the commercial case. First, Spelman leans on her Intel background as an operating advantage: startups that land one or two customers often hit a wall when trying to scale, because selling globally through OEMs requires regulatory approval in around 60 countries, an operations and customer-support function, and patience with how large partners qualify suppliers. She says coordinating 250 people lets Cornelis move fast while the Intel years taught it how to fit into the OEM system; Austin calls this a "cheat code" relative to a young founder who has never operated at scale. Second, she sets out a sales motion that does not depend on Cornelis's brand. The enterprise wave is expected to arrive through OEM boxes (she is "fine if Dell doesn’t even say" Cornelis is inside), through compute partners such as AMD presenting a joint compute-plus-network solution, and through existing HPC relationships in industries (automotive, oil and gas, genomics, government labs) where Cornelis already sits close to how the customer derives value. Her own history as an enterprise infrastructure engineer, helping a company operating in more than 70 countries build its own private cloud because the bundled economics worked, is her analogy for an "inference renaissance": public cloud remains a productivity tool for general workloads, but inference and fine-tuning touch an enterprise's most important data, and the desire to control cost, data, model behaviour and outputs favours distilled and open-weight models on infrastructure the enterprise controls. Austin adds the caveat that the whole thesis is predicated on open models, and probably competitive American open models, continuing to exist.

## Framework / Mental Model

**Passive-to-active fabric taxonomy (Spelman's framing).** The episode advances a classification of where compute sits relative to the network, used to argue that Cornelis is creating a new category rather than a faster NIC.

| Tier | Definition (per speaker) | What it does for utilisation |
|---|---|---|
| Passive network | NICs and switches move packets point A to point B as fast as possible; the industry's answer has been ever more bandwidth | Bandwidth grew "phenomenally" but the compute-to-network gap stayed open or widened |
| DPU | A NIC with a small amount of compute, primarily for network offload | Offloads networking tasks, not workload compute |
| Fixed in-network compute (SHARP-style) | Collectives executed in the switch, tied to one vendor's fabric | Directionally right; limited by lack of flexibility and programmability |
| Active Compute Fabric | AI-capable compute cores in every NIC and many in every switch, forming a distributed compute layer that is fully programmable | Accelerates the workload itself as data moves: KV cache, MoE, HPC kernels, collectives, plus customer-specific security/telemetry/algorithms |

**How it is applied.** Spelman's test for whether a buyer benefits is whether the workload is network-bound: compute-bound workloads simply need more compute, while data-movement-bound workloads gain from both faster networking and in-network compute. The buyer is then segmented by software sophistication: hyperscale teams program the cores directly, while everyone else consumes Cornelis-built standard functions (KV cache acceleration, MoE) packaged so that "enterprise accessible" deployments need no application changes. The roadmap is described as "crawl, walk, swing for the fences": Gen 1 Omni-Path (CN5000), Gen 2 Ethernet SuperNIC (CN6000), and Gen 3 active compute with UALink/ESUN scale-up switches. The published transcript is visibly cut at the point where she begins describing CN5000 in that roadmap answer, so the per-generation detail of the crawl/walk steps is not in the source.

**Fabric terminology.** Spelman notes "fabric" is used two ways: narrowly for switch-to-switch communication and its acceleration features, and broadly as the whole NIC-to-switch-to-switch-to-NIC path. Cornelis owning NIC, switch and software is what lets it, in Austin's words, "tweak knobs" across the whole system rather than at one hop.

## Evidence

All figures are Lisa Spelman's (or host Austin's) statements in a single Semi Doped episode; no independent corroboration. Derived arithmetic is tagged `[est.]`.

**Utilisation problem (speaker claims)** `[1×: Semi Doped / Spelman]`

| Item | Figure / detail |
|---|---|
| Share of AI data-centre capacity utilised at any given time | ~50% |
| Effective capacity of a 100,000-GPU system | ~50,000 GPUs |
| Annual capacity waste, 100,000-GPU system | >$1.5B per year |
| Power wasted | "multiple hundreds of gigawatts" (as spoken; magnitude looks implausible for one cluster, treat as misstatement or industry-wide figure) |
| Cause per speaker | System inefficiency, network-bound data movement; not lack of demand |
| Implied waste per GPU per year | ~$15,000 ($1.5B ÷ 100,000) `[est.]` |

**Company and product facts** `[1×: Semi Doped / Spelman]`

| Item | Figure / detail |
|---|---|
| Products | SuperNICs, switches (own silicon design, fab-manufactured), boards / top-of-rack switches, open-source software |
| Origin | Team from QLogic and Cray assembled inside Intel; spun out of Intel in 2020 with acquired IP |
| Founder pedigree | One founder helped write the InfiniBand spec |
| Headcount | ~250 people (vs ~100,000 at Intel) |
| Native architecture | Omni-Path (low latency, high message rate) |
| Gen 1 | CN5000; in production via OEMs since ~mid-2025 |
| Gen 2 | CN6000; launched week of recording; first Ethernet-based SuperNIC; interoperable with Broadcom switches |
| Gen 3 | "Coming"; Active Compute Fabric; switches to support UALink and ESUN |
| Standards support plan | Both UALink and ESUN for at least first two generations |
| Ethernet variants named | RoCE v2, Ultra Ethernet Consortium, MRC |
| OEM design wins (current + next gen) | >50 |
| OEMs/ODMs named | Dell, Lenovo, Supermicro, NEC, Fujitsu, Quanta |
| Compute partners | AMD (recently announced, strengthening partnership), Intel CPUs, Nvidia GPUs, Arm |
| Public HPC wins | Lawrence Livermore, Texas Advanced Computing Center |
| Regulatory footprint | Must pass regulatory in ~60 countries for global sale |

**Active Compute Fabric workloads (speaker claims)** `[1×: Semi Doped / Spelman]`

| Workload in the network | Who uses it |
|---|---|
| KV cache acceleration (as data moves) | Standard capability offered by Cornelis |
| MoE work | Standard capability offered by Cornelis |
| HPC accelerations | Offered |
| In-network collectives | Offered |
| Security, telemetry, custom algorithms | Sophisticated / hyperscale customers on programmable cores |
| Compared with | DPU (small compute, network offload); Nvidia SHARP (less flexible / programmable) |

**Customer segmentation** `[1×: Semi Doped / Spelman]`

| Segment | Status |
|---|---|
| Government labs, automotive, oil & gas, genomics (HPC) | Installed base, Gen 1 |
| AI labs, neoclouds, mixed-use | Gen 2 target |
| Enterprise AI (via OEMs, colo, private cloud) | Next wave |
| Fully integrated Nvidia DGX-style buyers | "Not part of our SAM right now" |

**Enterprise datapoint cited** `[1×: Semi Doped citing IDC]`

| Item | Figure |
|---|---|
| IDC prediction (October) | Enterprises move 60% of AI workloads from proprietary to open-source models by 2028 |

## Contradiction Check

**Supports / sharpens (named targets):**

- [[Theses/ALAB - Astera Labs]] §Outstanding Questions ("Is COSMOS a genuine switching-cost moat or a replicable feature?") and §Business Model → "Where the moat question resolves: the performance plane": the thesis treats in-network collectives as table stakes across protocols (SHARP, Tomahawk Ultra) and COSMOS as differentiated only inside PCIe. Cornelis's Active Compute Fabric pushes the same utilisation pitch further (KV cache, MoE, programmable cores) on UALink/ESUN, which reads as a mild **challenge**: the performance plane is attracting more merchant entrants, so the "utilisation gains benchmark independently" condition becomes harder to own. It also bears on the Outstanding Question on whether the scale-up standard war strands a PCIe-native fabric: a NIC/switch vendor committing to both UALink and ESUN is one more data point that scale-up converges on Ethernet-adjacent standards. Not a Conviction Trigger touch (the CLOSE leg names Broadcom Atlas / Marvell, not a startup).
- [[Theses/AMD - Advanced Micro Devices]] §Key Non-consensus Insights #2 (AMD as the only complete rack-level stack outside Nvidia): supportive at the margin. An OEM-validated AMD CPU + AMD GPU + Cornelis network reference design and a "strengthening partnership" add a third-party fabric option to the open ecosystem, and Spelman's customer profile (solution builders, not turnkey Nvidia buyers) is AMD's natural buyer set. It also mildly cuts against Pensando Pollara capturing all NIC attach in AMD-based builds. No AMD Conviction Trigger variable is touched.
- [[Theses/NVDA - Nvidia]] §Business Model → Networking and §Outstanding Questions on the CUDA/NVLink moat: Spelman's own admission that the DGX-style integrated buyer is outside Cornelis's SAM supports the vault read that the integrated Nvidia system is not contested by merchant fabrics today. Her critique that SHARP's inflexibility "probably hurt some of the SHARP adoption" is a competitor's opinion, not evidence; treat as a weak challenge to any assumption that in-network compute stays an Nvidia-owned feature.
- [[Theses/AVGO - Broadcom]] §Industry Context → The Ethernet Architectural Transition: CN6000's interoperability with Broadcom switches is consistent with Ethernet winning on openness; a third-generation Cornelis switch with UALink/ESUN support would, if it ships, be a small scale-up competitor to Broadcom's switch silicon (vault inference, not a source claim).

**Does not challenge:**

- No holding's conviction or status is affected, and no pre-registered Conviction Trigger is observed. The 50% utilisation and $1.5B figures are a vendor's marketing frame with no methodology given; do not propagate them as industry data. Honest read: medium-low signal. The value is a named, programmable in-network compute entrant to watch on the ALAB moat question and the AMD open-rack ecosystem, not a cash-flow input. If `/sync` propagates, prefer Related Research links on ALAB and AMD and a line in [[Sectors/Custom Silicon & Networking Semiconductors]] on in-network compute entrants, not Bull/Bear edits.

## Source Excerpts

> "You have to support compute with compute. So, in this active compute fabric era... we’re building out a distribution of compute that goes across the entire network." (Spelman) `[1×: Semi Doped]`

> "Only about half of the capacity is being utilized at any given time. Again, that’s not because there’s a demand problem on the other side." (Spelman) `[1×: Semi Doped]`

> "You see 100,000 GPU system can waste over one and a half billion dollars a year in capacity." (Spelman) `[1×: Semi Doped]`

> "Your NIC has real AI capable compute cores added into it. Your switch has a tremendous amount of AI capable compute cores put in it... So, it’s not like a DPU, with a small amount of compute that’s primarily network offloading." (Spelman) `[1×: Semi Doped]`

> "The lack of flexibility and the lack of programmability, I think in the end, probably hurt some of the SHARP adoption." (Spelman) `[1×: Semi Doped]`

> "We look at that fully integrated Nvidia, DGX style system and customers that are on that and say, that’s it’s just not part of our SAM right now." (Spelman) `[1×: Semi Doped]`

> "We’re going to support both, at least for the first two generations is our plan." (Spelman, on UALink and ESUN) `[1×: Semi Doped]`

> "With our current shipping product and our next generation product, we have over 50 OEM design wins." (Spelman) `[1×: Semi Doped]`

> "Networking has been on this race to more bandwidth, the entire time... And yet despite all of that, the gap between compute capability and what the network can keep up with has not closed, if anything, it’s widened." (Spelman) `[1×: Semi Doped]`

> "We’ve built a a Ethernet SuperNIC that has some of the performance characteristics of Omni-Path... but is fully interoperable with say like a Broadcom switch." (Spelman) `[1×: Semi Doped]`

> "By 2028, they expect enterprises to move 60% of their AI workloads off of proprietary models and onto open source ones." (Spelman, citing IDC) `[1×: Semi Doped]`

> "If I move on this first and I drive my GPU utilization up by a couple points, that can change the entire economics of someone’s servicing business." (Spelman) `[1×: Semi Doped]`
