---
date: 2026-10-01
tags: [research, daily-intel-triage, news, NVDA, NBIS, CRWV, Semiconductors, Neoclouds]
sector: Neoclouds & GPU-as-a-Service
ticker: NVDA
source: 'https://www.datacenterdynamics.com/en/news/coreweave-makes-nvidia-vera-rubin-nvl72-available-cognition-is-early-customer/'
source_type: news
propagated_to: [NVDA, NBIS, CRWV]
---

# CoreWeave Makes Nvidia Vera Rubin NVL72 Available; Cognition First Production Customer

## Thesis Delta
Consensus treats each Vera Rubin "availability" headline as interchangeable demand theater that extends the NVDA rack-scale cycle without distinguishing bring-up from *paying production* → this 30 Sep 2026 DCD + CoreWeave IR print is the first named customer (Cognition / Devin) running **production** Vera Rubin NVL72 workloads on a neocloud, with customer-executed benchmarks of up to **4.8×** SWE-2 token throughput and **3.8×** RL output-token throughput vs a GB200 NVL72 baseline. For [[Theses/NVDA - Nvidia]] that is a sell-through and generational-ramp signal (rack SKU + software continuity GB200→GB300→Vera Rubin under one operating model), not a new TAM print. For [[Theses/NBIS - Nebius Group]] it is a **competitive residual** — peer neocloud first-mover on Rubin production — that does **not** touch NBIS energization, ARR, or stake-monetization binaries. CRWV is not a Live Portfolio holding; no CRWV conviction/status action.

## Summary
Data Center Dynamics (Georgia Butler, 30 September 2026) reports that CoreWeave is now offering Nvidia Vera Rubin NVL72 on its cloud platform, announced at the company's Fully Connected conference in San Francisco. The piece situates the launch only a couple of months after CoreWeave claimed the first fully working Vera Rubin NVL72 rack in commercial operation; the commercial step that matters here is a named early customer already in production. Cognition — the applied AI lab behind the Devin coding agent — began using Vera Rubin systems in early September, per CoreWeave. Chen Goldberg (EVP product & engineering) frames the speed of bring-up and "performance gains within days" as the payoff from multi-generation platform engineering: agentic workloads (long contexts, repeated model calls, thousands of concurrent tasks) stress compute, networking, and software as one system, and CoreWeave's pitch is that customers should not have to own that complexity themselves.

Hardware and performance claims in the DCD piece track Nvidia's Rubin platform story. The stack is described as six chips — Vera CPU, Rubin GPU, NVLink 6 Switch, ConnectX-9 SuperNIC, BlueField-4 DPU, and Spectrum-6 Ethernet Switch. Vera succeeds Grace; Rubin succeeds Blackwell. Nvidia's claimed generational deltas vs Blackwell are **5× inference** and **3.5× training**. The NVL72 rack itself is 36 CPUs + 72 GPUs, **100% liquid-cooled**, with cable-free modular trays that Nvidia says cut installation from ~two hours to ~five minutes. Separately, CoreWeave plans a **standalone Vera CPU** bare-metal offer (early access already; broader testing "coming weeks" per Corey Sanders, SVP product): up to 128 Vera CPUs / 11,264 cores per rack with BlueField-4 and Spectrum-X, positioned for agentic sandboxes rather than as a GPU substitute. DCD also notes two adjacent Fully Connected announcements — Ennoble Care deploying RTX PRO 6000 Blackwell Server Edition on CoreWeave Kubernetes Service for clinical AI agents, and general availability of CoreWeave Forge (build/improve/evaluate models and agents in one environment) — which are secondary to the Vera Rubin production print for this note's holdings frame.

The CoreWeave Business Wire release mirrored on StockTitan (30 Sep 2026, 09:00 ET) supplies the quantitative customer evidence DCD only partially carries. Cognition is described as the **first customer anywhere** running production workloads on Vera Rubin NVL72, using the **same operating model and tooling** as existing GB200 NVL72 and GB300 NVL72 fleets. Cognition runs training, reinforcement learning, and production inference for Devin on CoreWeave and scaled from bridge capacity to thousands of GPUs in under nine months. Cognition's own engineers stood up a Vera Rubin NVL72 cluster in early September and ran the first customer-executed Vera Rubin inference benchmark against a GB200 NVL72 baseline: up to **4.8×** total token throughput on SWE-2 inference, plus a **3.8×** boost in output token throughput for RL workloads — framed as more concurrent Devin sessions per GPU, faster research loops, and lower cost per session without generation-speed loss. Nvidia's Ian Buck (VP Hyperscale and HPC) endorses CoreWeave's multi-generation bring-up record. The release also restates prior CoreWeave silicon marketing (10× token throughput per megawatt vs GB200 NVL72 on DeepSeek R1 at matched interactivity — a company claim, not a Cognition customer benchmark) and ClusterMAX Platinum / MLPerf positioning. Neither source discloses rack count, total Rubin GPUs in the Cognition cluster, MW, contract dollars, SKU pricing, margins, or utilization — so this is a **capability and generational-ramp** print, not a backlog or unit-economics print.

## Evidence

| Claim / metric | Figure | Tag |
|---|---|---|
| Primary article date / outlet | 30 Sep 2026; Data Center Dynamics (Georgia Butler) | [web: datacenterdynamics.com] |
| IR / wire date | 30 Sep 2026, 09:00 ET; Business Wire via StockTitan | [IR] |
| Venue | CoreWeave Fully Connected conference, San Francisco | [2 sources] |
| Product event | NVIDIA Vera Rubin NVL72 available on CoreWeave Cloud | [2 sources] |
| First production customer | Cognition (Devin); "first customer anywhere" on production Vera Rubin NVL72 | [IR] |
| Customer stand-up timing | Early September 2026 | [2 sources] |
| Continuity claim | Same operating model/tooling as GB200 NVL72 and GB300 NVL72 fleets | [IR] |
| Cognition SWE-2 inference uplift vs GB200 NVL72 | Up to 4.8× total token throughput | [IR] |
| Cognition RL output-token uplift vs GB200 baseline | 3.8× output token throughput | [IR] |
| Benchmark authorship | Cognition engineers; customer-executed; CoreWeave Cloud | [IR] |
| Framed customer benefits | More concurrent Devin sessions/GPU; faster research loops; lower cost/session; no generation-speed loss | [IR] |
| Cognition scale anecdote | Bridge capacity → thousands of GPUs for train+infer in <9 months | [IR] |
| Nvidia gen claim vs Blackwell | 5× inference; 3.5× training | [web: datacenterdynamics.com] |
| NVL72 rack topology | 36 CPUs + 72 GPUs | [2 sources] |
| Cooling | 100% liquid-cooled | [web: datacenterdynamics.com] |
| Install-time claim (Nvidia) | Cable-free modular trays; ~2 hours → ~5 minutes | [web: datacenterdynamics.com] |
| Platform chip set | Vera CPU; Rubin GPU; NVLink 6 Switch; ConnectX-9; BlueField-4; Spectrum-6 | [web: datacenterdynamics.com] |
| Vera CPU standalone | Bare-metal planned; early access live; broader testing "coming weeks" | [web: datacenterdynamics.com] |
| Vera CPU rack density claim | 128 Vera CPUs / 11,264 cores per rack; BlueField-4 + Spectrum-X | [web: datacenterdynamics.com] |
| Prior CoreWeave silicon claim (not Cognition bench) | 10× token throughput per MW vs GB200 NVL72 on DeepSeek R1 @ matched interactivity | [IR] |
| Nvidia executive quote | Ian Buck endorses CoreWeave multi-gen bring-up | [IR] |
| Conference scale (company claim) | >4,500 attendees at Fully Connected | [IR] |
| Adjacent: Ennoble Care | RTX PRO 6000 Blackwell Server Edition on CKS for clinical AI agents | [web: datacenterdynamics.com] |
| Adjacent: CoreWeave Forge | GA — build/improve/evaluate models & agents in one env | [web: datacenterdynamics.com] |
| Absent from both sources | Cognition rack/GPU count; MW; contract $; SKU price/margin; utilization; site IDs; backlog impact | [2 sources] |

## Contradiction Check
**Supports** [[Theses/NVDA - Nvidia]] §Bull Case neocloud/hyperscaler rack-scale sell-through and the systems/agentic half of §Key Non-consensus Insights: a leading neocloud moving from "first working rack" / multi-rack bring-up (see prior [[Research/2026-09-17 - NVDA NBIS - CoreWeave Multi-Rack Vera Rubin NVL72 - news]]) to a **named production customer** with customer-run 4.8× / 3.8× deltas vs GB200 is generational-ramp evidence for the Vera Rubin NVL72 SKU (72 GPU / 36 CPU / liquid-cooled / NVLink 6 stack), not a peeled-GPU or alternate-accelerator print. Continuity of tooling across GB200→GB300→Vera Rubin also supports the CUDA/platform stickiness narrative. **Does not resolve** NVDA §Outstanding Questions on ASIC inference share, tok/$ durability, or Jevons — no volume, ASPs, or margin data here. Nvidia's own 5×/3.5× Blackwell claims remain vendor marketing until more third-party benches accumulate.

**Competitive residual for** [[Theses/NBIS - Nebius Group]]: peer neocloud first-mover on *production* Rubin (Cognition) raises the bar on "who has bleeding-edge rack SKUs live for agentic coding customers," which is relevant to NBIS §Industry Context / neocloud competitive dynamics. **Does not touch** NBIS §Conviction Triggers (active MW, ARR, stake monetization) or the energization binary in §Key Non-consensus Insights — CRWV customer win ≠ NBIS power conversion or booking proof. Frame as watch-item residual only; no conviction/status change.

**CRWV (not held):** capability/ops milestone (production customer + Vera CPU bare-metal path + Forge GA). Does not disclose backlog dollars, GM, Microsoft renewal, or dilution — leave unactioned; holdings framing stays NVDA (medium) + NBIS (full residual).

## Source Excerpts
> "The first customer to adopt the platform is Cognition, which CoreWeave says began using the Vera Rubin systems in early September." — Data Center Dynamics, 30 Sep 2026

> "According to Silas Alberti, SVP research & founding team at Cognition, the company has seen up to a 4.8x increase in total token throughput for its SWE-2 inference workloads on the new generation." — DCD

> "Vera is the successor to Nvidia's Grace CPU, while Rubin will succeed Blackwell GPUs, with Nvidia claiming Rubin will be capable of achieving 5x and 3.5x inference and training performance, respectively, compared to Blackwell." — DCD

> "The NVL72 system - Nvidia's rack-scale offering that comprises 36 CPUs and 72 GPUs - differs from the Vera Rubin generation in that it is 100 percent liquid-cooled and features cable-free modular tray designs…" — DCD

> "CoreWeave Inc. … today announced the availability of NVIDIA Vera Rubin NVL72 on CoreWeave, with Cognition as the first customer anywhere running production workloads on the system." — CoreWeave Business Wire / StockTitan, 30 Sep 2026

> "Cognition worked with CoreWeave to stand up a Vera Rubin NVL72 cluster in early September, and Cognition's own engineers ran the first customer-executed Vera Rubin inference benchmark, measured against a GB200 NVL72 cluster baseline." — CoreWeave IR

> "In independent benchmarks run on CoreWeave Cloud, Cognition measured a 4.8 times increase in total token throughput for its SWE-2 inference workloads on NVIDIA Vera Rubin NVL72 compared to a GB200 NVL72 baseline. Additionally, the team recorded a 3.8 times boost in output token throughput for reinforcement learning workloads." — CoreWeave IR

> "Customers can use the same operating model and tooling as their existing NVIDIA GB200 NVL72 and GB300 NVL72 fleets." — CoreWeave IR

Also reported by: [CoreWeave Business Wire / StockTitan](https://stocktitan.net/news/CRWV/core-weave-delivers-nvidia-vera-rubin-nvl72-performance-at-mt3yd0c2ubzr.html) (floor-helper PR; `source:` remains DCD).
