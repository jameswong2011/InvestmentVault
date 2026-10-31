---
date: 2026-10-13
tags: [research, daily-intel-triage, news, NVDA, Vera, Rubin, OCP, MGX, liquid-cooling, agentic]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.datacenterdynamics.com/en/news/nvidia-opens-up-vera-rubin-rack-and-tray-designs-to-ocp/'
source_type: news
propagated_to: [NVDA, AMD, INTC]

---

# Nvidia Opens Vera Rubin Rack and Tray Designs to OCP Under MGX 1.2; Vera CPU Racks Shipping

## Thesis Delta
Consensus treats [[Theses/NVDA - Nvidia]] CPUs as attach silicon inside the GPU rack (Grace in GB200/GB300, a host role in NVL72) and prices the agentic CPU wave mostly as an AMD/Intel x86 server tailwind. This 12 October 2026 DCD pair implies something else. Nvidia is now shipping Vera as a **separately provisioned MGX rack SKU** (">20,000 cores", a discrete side-cabinet next to NVL72) and is giving away the Vera Rubin rack and tray mechanics (MGX 1.2) so that ODMs and component makers can build to an open spec before any single customer commits. The CPU attach becomes a second rack line item per AI factory, and the open spec is a deployment-velocity tool, not a give-up of control. This is a hypothesis to test, not a print: no revenue, unit, pricing or attach-ratio figures were disclosed. It touches the thesis three-computer and host-CPU assumptions (see Contradiction Check). NVDA has no `## Conviction Triggers` section, so there is nothing to fire. Conviction and status are unchanged.

## Summary
The primary DCD article (Ben Wodecki, 12 October 2026, originally on SDxCentral) reports that Nvidia is contributing its Vera Rubin rack and tray designs to the Open Compute Project, and says the move will foster open standards. The contribution includes cable-free and fan-free liquid-cooled compute trays, interoperable rack-scale interconnect infrastructure, and a liquid-cooled 5,000 amp busbar for higher-power systems. It is tied to version 1.2 of MGX, Nvidia's modular reference design standard. Nvidia did the same with Blackwell, so the act itself is not new. DCD's framing is the useful part: standardization lets manufacturers build around Nvidia's platform while the compute hardware stays "directly intertwined and therefore the center of attention." MGX 1.2 leans further into liquid cooling. Connector solutions inside the trays let cold plates be swapped without spillage. The spec also adds native 19-inch equipment support, higher-density rack designs, and support for rack deployments up to 250 kW.

Joe DeLaere, Nvidia's product lead for AI infrastructure solutions, gave the reasoning at a press briefing: the bottleneck for AI factory buildouts is "how fast we can manufacture and deploy." With an open spec, equipment makers and component developers "can start fabricating right away and build a supply chain instead of waiting for a singular customer with one proprietary spec." A separate spec extends MGX beyond GPUs to cover the new Vera CPU rack, which Nvidia said has started shipping.

The companion DCD piece (same author and date, ahead of the OCP Global Summit in San Jose) adds the CPU detail. Vera is shipping in "multiple form factors," and dedicated Vera racks are "shipping now." The Vera CPU rack is built on MGX and works as a dedicated side-cabinet for agentic workloads. It is a "discrete system" next to an NVL72, kept apart from the core Vera Rubin platform because the CPUs inside an NVL72 are "dealing with other types of orchestration management" and do not have enough spare cores for agentic tasks. DeLaere cited more than 2x agentic performance vs Grace on SPEC CPU 2026 and 1.8x on Terminal Bench, which he described as agent tasks that run real code in real containers. He credits high bandwidth, high single-threaded performance, and the physical separation for those numbers. DCD frames this as Nvidia gearing up against AMD and Intel's CPU dominance as agentic demand reshapes the processor market. It notes that Arm has broken from its licensing-only model to launch physical chips. It also says Nvidia announced a standalone CPU business at the turn of the year. Meta and CoreWeave are early customers, and AWS is "in line," calling Vera an additional compute option for agentic workloads. Vera entered full production in the spring and replaces Grace as Nvidia's flagship processor. Its core design is largely in-house but still uses the Arm v9.2-A architecture. Besides the standalone part and the dedicated rack, Vera will also be the CPU in the Vera Rubin Superchip, due in the second half of this year (2H 2026).

## Evidence

| Item | Figure / fact | Tag |
|---|---|---|
| OCP contribution | Vera Rubin rack + tray designs | [1×: DCD 2026-10-12] |
| Spec version | MGX 1.2 | [1×: DCD] |
| Compute trays | Cable-free and fan-free, liquid-cooled | [1×: DCD] |
| Busbar | Liquid-cooled, 5,000 A | [1×: DCD] |
| Max rack power supported | Up to 250 kW | [1×: DCD] |
| Form factor | Native 19-inch equipment support added | [1×: DCD] |
| Precedent | Blackwell designs also opened earlier | [1×: DCD] |
| Vera CPU rack status | "Shipping now"; "multiple form factors" | [2 sources: DCD ×2, Nvidia briefing] |
| Vera rack cores | >20,000 per rack | [1×: Nvidia via DCD] |
| Agentic perf vs Grace | >2x, SPEC CPU 2026 | [1×: Nvidia via DCD] |
| Terminal Bench vs Grace | 1.8x | [1×: Nvidia via DCD] |
| Deployment topology | Discrete MGX side-cabinet next to NVL72 | [1×: DCD] |
| Early customers | Meta, CoreWeave; AWS "in line" | [1×: DCD] |
| Vera production | Full production spring 2026 | [1×: DCD] |
| ISA | Largely in-house core on Arm v9.2-A | [1×: DCD] |
| Vera Rubin Superchip | Vera as CPU portion; 2H 2026 release | [1×: DCD] |
| Not disclosed | Price, revenue, units, NVL72:Vera attach ratio, TDP | — |

The two benchmark numbers are vendor-supplied and were given in a briefing. The source cites no independent run. "SPEC CPU 2026" and Terminal Bench are named, but the configuration, core counts and Grace baseline SKU are not. Treat both numbers as directional until third-party data appears.

## Contradiction Check
- **[[Theses/NVDA - Nvidia]] §Business Model → The "Three-Computer" Architecture / Log 2026-05-12 host-CPU line.** The thesis Log carries the [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]] claim that the Vera Rubin NVL72 host CPU is Intel Xeon 6. This source says Vera supplies the CPU portion of the Vera Rubin Superchip, and the CPUs inside an NVL72 handle orchestration. These two claims **conflict as written** unless Xeon 6 is an optional x86 host variant. Flag for `/sync` to reconcile, not to overwrite. DCD does not mention Intel.
- **[[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]] risk: Grace Neoverse-V2 branch-predictor bottleneck "until Vera ships."** The sunset condition is now met, at least for discrete Vera racks ("shipping now"). That **supports** retiring the near-term Grace-bottleneck caveat for new agentic deployments. Installed GB200/GB300 fleets still run Grace.
- **§Outstanding Questions (CUDA durability vs ASICs).** This source is **neutral**. Vera competes for x86 CPU sockets ([[Theses/AMD - Advanced Micro Devices]], [[Theses/INTC - Intel]]), not for GPU/ASIC inference share, and gives no evidence on TPU/Trainium/Maia. The AWS "in line" detail is customer breadth, not a GPU-vs-Trainium datapoint.
- **§Bull Case (hyperscaler capex extends on agentic AI).** **Supports** it with a new mechanism: agentic tool calling is cast as CPU-bound, and Nvidia sells the CPU capacity as a separate rack. That raises per-factory silicon content, as the June CPU-landscape note argued. It is not quantified, so it does not move revenue math.
- **Risk #10 / MGX openness.** Opening MGX 1.2 at OCP looks like the same **containment through standardization** pattern as [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: openness at the mechanical, power and cooling layer while compute stays proprietary. It does not challenge Risk #10's scale-up SerDes argument.
- **Rack power framing.** MGX 1.2 supports racks up to 250 kW, well below the thesis's 660 kW Kyber 800V reference (§Supply Chain Dependencies #4; [[Research/2026-08-14 - NVDA - 800 VDC AI Factories OCP - news]]). The source names no voltage. Read MGX 1.2 as the Vera Rubin-generation envelope, not Kyber, and do not infer any 800 VDC change from it.
- Related same-week CPU read: [[Research/2026-10-12 - NVDA - BEP Vera CPU Agentic Execution Economics - deep-dive]] (economics frame). This DCD pair adds the shipping status, the topology and named customers.
- Honest read: mostly **confirmation** of a known roadmap (Vera in production, Vera Rubin 2H 2026). The new parts are the shipping status of the discrete rack and the NVL72 CPU-starvation rationale. No conviction or status change.

## Source Excerpts
> "The bottleneck for AI factory buildouts is how fast we can manufacture and deploy... when the specification is open, the equipment makers and component developers can start fabricating right away and build a supply chain instead of waiting for a singular customer with one proprietary spec... The ecosystem grows, and we grow with them." (Joe DeLaere, Nvidia)

> "If you get a Vera CPU rack, it's got over 20,000 cores available for agents to operate quickly and complete these tasks as fast as possible... having those separate is really how we can achieve these tremendous agentic workload benchmarks." (Joe DeLaere, Nvidia)

> The NVL72 CPUs are "dealing with other types of orchestration management," which leaves too few cores for agentic workflows. (DCD paraphrase with quote)

SECOND SOURCE: 'https://www.datacenterdynamics.com/en/news/nvidia-gears-up-to-smash-cpu-hegemony-as-vera-starts-shipping/' (DCD, 12 October 2026, "Nvidia gears up to smash CPU hegemony as Vera starts shipping").

Also reported by: 'https://wccftech.com/nvidia-contributes-vera-rubin-platform-rack-tray-designs-to-ocp/' (Wccftech, 12 October 2026; headline only captured, so not used for facts).
