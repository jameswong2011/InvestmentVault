---
date: 2026-10-12
tags: [research, Semiconductors, NVDA, AMD, NET, NBIS, agentic-AI, server-CPU]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://newsletter.bepresearch.com/p/nvidia-wants-the-computers-behind'
source_type: deep-dive
propagated_to: ['000660', AMD, CRWV, NBIS, NET, NVDA]
publication: 'BEP Research'
series: 'BEP CPU series, Part 1 of 3 (free installment)'
---

# NVIDIA Wants the Computers Behind the Agents — BEP Vera CPU Economics

## Thesis Delta

Consensus prices the Vera CPU in one of two ways. Either it is a host-attach line item inside Vera Rubin NVL72, or it is the Q1 FY27 "$200B brand-new TAM" slogan, sized top-down from agent counts or daily active users. Both views treat agent CPU demand as linear in agent count. BEP implies the investable variable is **cost per accepted task** on a separate, rack-scale *execution fleet*: tool calls, orchestration and sandboxed test runs, with its own utilization and burst profile. That fleet's demand per agent can *fall* as agent software removes unnecessary steps, even while agent counts rise. For [[Theses/NVDA - Nvidia]] the non-consensus read is two-sided. (1) The Vera CPU rack gives the CPU leg a real commercial target outside the GPU rack, and the first vendor-reported data (Daytona: **~17%** throughput lead over EPYC 9755 at 2,000 sandboxes; **~8×** faster startup at 1,000) supports a Vera lead on *action-type* work that the vault's April framework scored as AMD's home turf. (2) The revenue case is unproven until someone shows more accepted work per fully loaded dollar. Workflow efficiency (Jevons vs per-task deflation) is the swing factor, not core count.

**Conviction-trigger touch:** none registered. The NVDA thesis still has no `## Conviction Triggers` section. BEP's own **March 31, 2027** falsifier (independently verified agentic throughput per MW from AMD Venice/Helios ≥ Vera Rubin ⇒ BEP's Vera view wrong) is a dated, named observable. Flag it for `/sync` as a candidate trigger for NVDA and [[Theses/AMD - Advanced Micro Devices]]. Do not auto-register it. **Mental-model triggers fired:** [G-14] Jevons (does cheaper accepted work raise total execution spend?); Industry-Semis #8 (architecture transition remaps the bottleneck from GPU FLOPs to CPU execution fleet); [G-13] priced variable (core count / DAU) vs source variable (cost per accepted task).

## Summary

BEP Research (author long NVDA since 2016; also long NBIS, ALAB, LITE, META) opens a three-part CPU series ahead of GTC Berlin. The published title is "NVIDIA's Next AI Play: The CPUs Behind the Agents." The piece starts from Daytona's 9 October benchmark of 2,000 concurrent agent sandboxes running a coding workflow: work through a broken Python package, apply a patch, run the tests. Vera completed **12.7 jobs/s** vs **10.9** on AMD EPYC 9755 and **8.1** on EPYC 9575F. BEP repeatedly qualifies the result: it is vendor-reported, BEP did not reproduce it, and it covers one workflow. Equal sandbox counts do not prove equal system cost, and the result excludes model calls, error recovery and customer acceptance. The core claim is that "a model can propose a fix. Someone still has to run it." That running happens on CPUs, and NVIDIA's OCP materials now give it its own product: the **Vera CPU rack**, built for tool calling, orchestration and sandboxed execution. It sits alongside **Vera Rubin NVL72**, which handles training and inference.

The mechanism is the agent loop. A coding agent reads a repository, asks the model what to change, edits files and runs tests. The test result determines the next model call, so a failed test sends the agent around the loop again. Some elapsed time sits on accelerators, some on CPU execution, and some waiting on storage, network or external services. Faster hardware only helps the steps the job actually depends on. That creates two separate CPU requirements. Per-job speed matters because spare cores cannot tell an agent whether a still-running test passed. Fleet throughput matters because thousands of independent tests run concurrently, which needs core count, memory capacity per environment and memory bandwidth. BEP also corrects a common accounting shortcut. A second saved on a tool call does not free a full second of idle GPU, because the inference server is serving other agents in the meantime. CPU speed-ups therefore show up as turnaround, fewer resources held by the job, or more fleet throughput. The execution fleet "needs its own measured economics."

The demand-sizing argument is a warning against DAU-to-CPU forecasts. One "active agent" might be a browser waiting on a merchant, or a coding sandbox running tests. Those place very different loads on the fleet, and the same agent alternates between long waits and bursts. A waiting environment still needs its state preserved. The operator can keep it resident in memory, time-share the CPU, or pause it and pay to restore it later. Cloudflare's docs separate execution time from waiting on network calls, while billing for an always-allocated VM works differently. The hard capacity case is correlated wake-up. Memory fills, tests queue, and a fleet that looks cheap on average misses its promised response time. A forecast therefore needs task mix, delegation frequency, environment residency and peak-arrival shape, and "consumer distribution… does not specify the hardware order." Software can beat hardware too: removing an unnecessary test saves more than running it faster. FUNDA's 6 October computer-use test is an example. A *faster* decision model slowed execution because Gmail autosave and page-state changes triggered repeated handoffs. The investment tension is that per-job execution demand can fall while job count rises, and the hardware opportunity depends on which effect wins and whether customers reinvest the savings.

On the platform, BEP reads NVIDIA's OCP contributions (MGX 3rd-gen rack and compute-tray designs, MGX 1.2 liquid cooling and busbar, open-source DSX ops components) as a standard-setting move. Opening the rack layer lets more ODMs and suppliers build compatible equipment in parallel, turning manufacturing capacity into deployable AI capacity faster. NVIDIA keeps differentiated silicon, interconnect and software. BEP is explicit about scope. Open rack specs are not open Vera/Rubin chip IP, and named DSX components do not make CUDA open source. Open interfaces also hand buyers more choice and competitors shared infrastructure. BEP's base case favours NVIDIA's integrated system: custom cores, LPDDR5X and coherent CPU–GPU links tuned together. It concedes that a standalone sandbox gains nothing from a CPU–GPU link it never uses, and that an existing cloud service or a different CPU may be the better purchase. Part 2 covers that. Part 3 combines workload, acceptance test and full bill. BEP keeps its September falsifier unchanged and adds a parallel cost-and-quality test.

## Framework / Mental Model

**Cost per accepted task (BEP, carried from its DevDay analysis through this series).**

Definition: *total attributable cost of the workload ÷ original tasks completed to the required quality and deadline.*

Components and rules:

1. **Numerator: full attributable bill.** Model calls, execution environments, and the resources they use *or retain* (held memory or state while waiting counts). For an owned fleet: depreciation, power, cooling, operations. Customer cloud charges and modeled operator cost are *different views* of the same economics; never double-count bundled components.
2. **Denominator: original tasks, counted once.** Failed attempts and retries stay in the numerator but add nothing to the denominator. Human review or correction is in the bill when delivery requires it, and whether a corrected result counts as accepted is decided *in advance*.
3. **Acceptance standard is fixed.** A system gets no credit for finishing cheaply by skipping hard jobs or lowering the bar.
4. **Comparison protocol.** Same work, same quality, same service-level target. Price what it took to deliver. Higher jobs/s is a reason to investigate. The buyer's willingness to pay for it is a separate question.

**Companion lens: execution-fleet demand decomposition (BEP's sizing checklist).** Before mapping users to CPUs, specify: (a) task mix (waiting-dominated browser or GUI work vs execution-dominated coding or tests); (b) delegation frequency per user; (c) environment residency (kept in memory vs paused and restored); (d) peak-arrival correlation (how many agents wake together). Then decompose the job into required steps, retries and wait time, and ask which steps a different processor actually shortens. Bottlenecks in external services or workflow design (the FUNDA Gmail case) are hardware-invariant.

**How to re-apply.** For any agent-infra claim (CPU vendor, neocloud, serverless sandbox, model price cut), ask whether it lowers cost per accepted task on a named workload at a fixed acceptance bar, or only improves one phase (startup, jobs/s, tokens/$). Phase gains such as 8× startup do not carry over to the whole task.

## Evidence

### Daytona sandbox benchmarks (vendor-reported, 9 Oct 2026)

| Test | NVIDIA Vera | AMD EPYC 9755 | AMD EPYC 9575F | Read | Tag |
|---|---|---|---|---|---|
| Coding workflow, **2,000** concurrent sandboxes (fix broken Python pkg → patch → tests) | **12.7 jobs/s** | 10.9 jobs/s | 8.1 jobs/s | Vera ~**17%** over best AMD; ~57% over 9575F | [1×: Daytona via BEP] |
| Sandbox startup, **1,000** sandboxes | ~**8×** faster | baseline | n/a | Startup phase only; amortizes on long-lived envs | [1×: Daytona via BEP] |

Caveats BEP attaches: not independently reproduced; one workflow; equal sandbox counts ≠ equal system cost; excludes model calls, recovery and acceptance. Context: both EPYC parts are current-gen Zen 5 "Turin" SKUs (9755 = 128-core density part; 9575F = 64-core high-frequency part), not Venice [est.: general SKU knowledge]. The comparison is Vera vs *shipping* AMD, not vs AMD's 2026–27 Venice / Venice Dense.

### NVIDIA OCP Global Summit platform split

| System | Role (per NVIDIA OCP materials) | Tag |
|---|---|---|
| Vera Rubin NVL72 | Large-scale training and inference ("decide what to do") | [1×: NVIDIA OCP via BEP] |
| Vera CPU rack | Tool calling, orchestration, sandboxed execution ("carry out the work") | [1×: NVIDIA OCP via BEP] |
| Shared basis | Vera CPU rack follows 3rd-gen MGX approach to compute, networking, power, cooling. Shared principles ≠ interchangeable systems | [1×: NVIDIA OCP via BEP] |

### MGX / OCP contributions

| Item | Detail | Tag |
|---|---|---|
| MGX rack + compute-tray designs | Contributed through OCP | [1×: NVIDIA via BEP] |
| MGX 1.2 | Blind-mate liquid cooling; fanless liquid-cooled compute trays; liquid-cooled **5,000 A** busbar | [1×: NVIDIA via BEP] |
| Rack power envelope | Architecture supports up to **250 kW** per rack. Spec ceiling, *not* a Vera CPU rack draw | [1×: NVIDIA via BEP] |
| DSX open-source components | Network configuration, cluster readiness checks, rack management, bare-metal provisioning. Ops saving not quantified | [1×: NVIDIA via BEP] |
| Not opened | Vera/Rubin chip IP; CUDA platform | [1×: BEP] |

### Vera design attributes cited

| Attribute | Detail | Tag |
|---|---|---|
| Cores | Custom (NVIDIA-designed Arm) | [1×: BEP] |
| Memory | LPDDR5X | [1×: BEP] |
| CPU–GPU | Coherent connectivity (NVLink-C2C); no benefit to a standalone sandbox | [1×: BEP] |

### Workflow and demand observations

| Observation | Source | Tag |
|---|---|---|
| Execution time billed separately from network wait | Cloudflare docs | [1×: Cloudflare docs via BEP] |
| Faster decision model *slowed* GUI computer-use execution (Gmail autosave/page-state handoffs) | FUNDA, 6 Oct 2026, GUI-only Mac tests; not a CPU benchmark | [1×: FUNDA via BEP] |
| "Five minutes between request and result need not mean five minutes of CPU execution" | BEP | [1×: BEP] |

### Dated checkpoints

| Checkpoint | Date | What it tests | Tag |
|---|---|---|---|
| BEP falsifier (set Sep 2026) | **2027-03-31** | Independently verified agentic throughput/MW from AMD Venice or Helios ≥ Vera Rubin ⇒ BEP's published Vera view wrong. Unchanged by this series | [1×: BEP] |
| Cost-and-quality test (added) | Series Parts 2–3 | Competitor delivering same accepted work, same deadlines, lower fully loaded cost earns BEP's preference *for those jobs* | [1×: BEP] |
| GTC Berlin keynote (Huang) | **2026-10-21** | Industry pitch vs buyer needs; author attending | [1×: BEP] |

Disclosure (author): long NVDA, META, AAPL, LITE, CRDO, TSEM, ALAB, WOLF, NOW, SMCI, BE, NBIS, ORCL (2027 LEAPS), AI-Science Basket. Long NVDA publicly since 2016. [1×: BEP]

## Contradiction Check

**[[Theses/NVDA - Nvidia]] §Bull Case "Hyperscaler capex… agentic AI" and the Q1 FY27 Log "$200B brand-new TAM" Vera line: supports the direction, challenges the sizing.** The Vera CPU rack is evidence that the CPU leg is a separately sold system, not just attach. It extends the "three-computer architecture" read from [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]. But BEP explicitly rejects DAU-to-CPU sizing, and $200B is that kind of number. The note argues per-task execution demand can deflate as agent software matures. Until a cost-per-accepted-task comparison exists, treat the TAM as unvalidated optionality, not as earnings support. It is also a fresh instance of the §Mental Models #18 price-vs-volume tension, applied to CPUs.

**Challenges the vault's 2026-04-24 framework scoring (Vera reasoning 5 / action 2; AMD Venice Dense action 5).** Daytona's workload is the archetypal *action* job: many concurrent sandboxes running tests. Vera beat AMD's 128-core Turin there by ~17%. Two caveats keep this from flipping the framework. It is vendor-reported, and the comparator is Turin, not the 256-core Venice Dense the framework actually scored. Still, it is the first data point against "Vera = reasoning-only head node." Flag for [[Theses/AMD - Advanced Micro Devices]] (server-CPU share Bull Case): the action-workload moat is now *contested*, not assumed. The binding test is BEP's **2027-03-31** falsifier on throughput per MW.

**[[Theses/NVDA - Nvidia]] §Bear Case "Algorithmic efficiency reduces GPU demand per workload" carries over to CPUs.** BEP's "fewer steps beat faster hardware" argument is the same Jevons-vs-deflation fight the thesis frames for GPUs ([G-14]), now on the execution fleet. It neither confirms nor kills. Whether "cheaper work creates enough additional demand to outweigh the reduction in hardware per task" is an open, two-sided question. BEP also flags that a more efficient system can help the customer "without producing the revenue outcome a supplier's valuation requires."

**[[Theses/NVDA - Nvidia]] §Key Non-consensus Insights (open-source "Android strategy" / platform envelopment): supports.** MGX/OCP and DSX extend the open-what-you-don't-sell, keep-what-you-sell pattern from Omniverse/Newton to the rack layer. It fits the earlier MGX notes ([[Research/2026-08-14 - NVDA - 800 VDC AI Factories OCP - news]], [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]). The counter-risk BEP names, that open interfaces also give competitors common infrastructure, matches the open-Ethernet Helios colour in [[Research/2026-10-03 - MRVL NVDA - Vultr HPE Helios Open Ethernet UALoE - news]].

**[[Theses/NET - Cloudflare]] Agent Cloud (Dynamic Workers / Sandboxes): a non-obvious competitive and complementary read.** BEP's demand model says much agent wall-clock time is *waiting*. Cloudflare's CPU-time-not-wall-time billing is cited as the model that charges only for execution. That favours isolate or serverless sandboxes for wait-dominated (browser/GUI) agents, and dedicated Vera racks for execution-dominated, bursty coding fleets. The execution layer may split by task mix rather than go wholesale to one vendor. BEP itself allows that "an existing cloud service could be the better purchase." No NET trigger touched. Use it as sector context for `/sync`.

**[[Theses/NBIS - Nebius Group]] Insight #6 (Rubin-transition ROIC decoupling): indirect.** If neoclouds deploy Vera CPU racks for agent execution, that capital earns on a different utilization curve from GPU rental (bursty, correlated wake-ups, residency-driven memory). Watch whether NBIS / [[Theses/CRWV - CoreWeave]] price execution-fleet capacity per task or per hour. No trigger touched.

**Memory adjacency ([[Theses/000660 - SK Hynix]]): weak.** Vera pairs with LPDDR5X, and BEP's fleet argument stresses memory capacity per resident environment. More resident sandboxes means more server LPDDR5X. This is a qualitative pointer, not a quantified demand claim. Weak-match only.

**Honest low-signal caveat.** The single hard data point is a vendor benchmark (Daytona) relayed by an author long NVDA since 2016. BEP is unusually explicit that its NVIDIA preference "remains a thesis to test" and that the economics are "unproven." The note's main value is the **metric** (cost per accepted task) and the **dated falsifier**, not a conviction move. Conviction and status unchanged.

## Source Excerpts

> "At 2,000 concurrent sandboxes, it reported 12.7 jobs per second on NVIDIA Vera, against 10.9 on AMD EPYC 9755 and 8.1 on EPYC 9575F. Vera's lead was about 17% over the stronger AMD result."

> "A model can propose a fix. Someone still has to run it."

> "A second saved on a tool call does not automatically free an entire second of otherwise idle GPU capacity."

> "Consumer distribution creates an opportunity. It does not specify the hardware order."

> "Cost per accepted task = total attributable cost of the workload divided by original tasks completed to the required quality and deadline."

> "An eightfold startup improvement cannot be carried over to the entire agent task."

> "Open rack and reference specifications do not mean open Vera or Rubin chip IP, and releasing named DSX components does not make the CUDA platform open source."

> "In September we set a March 31, 2027 checkpoint: independently verified agentic throughput per megawatt from AMD's Venice or Helios at or above Vera Rubin's would make our published Vera view wrong. That checkpoint stands."

> "A more efficient system can be good for the customer without producing the revenue outcome a supplier's valuation requires."
