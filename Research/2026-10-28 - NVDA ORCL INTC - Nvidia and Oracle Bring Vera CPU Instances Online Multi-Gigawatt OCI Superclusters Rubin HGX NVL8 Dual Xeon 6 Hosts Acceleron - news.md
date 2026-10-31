---
date: 2026-10-28
tags: [research, daily-intel-triage, news, Compute & AI Compute Accelerators, Custom Silicon & Networking Semiconductors, NVDA, ORCL, INTC, AMD, ARM, Vera, Rubin, OCI, agentic-cpu, Acceleron]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-oracle-bring-vera-cpu-instances-online-in-multi-gigawatt-deployment-oci-superclusters-also-set-to-expand-with-rubin-only-clusters-attached-to-dual-xeon-6-hosts'
source_type: news
propagated_to: ['NVDA', 'ORCL', 'INTC', 'AMD', 'ARM']
---

<!-- secondary source used for deal scale, the Acceleron networking detail and Oracle capex context (clearly tagged below): https://m.economictimes.com/tech/technology/oracle-expands-chip-supply-deal-with-nvidia-adds-google-and-cerebras-offerings/articleshow/135239950.cms (Reuters via The Economic Times, last updated 27 Oct 2026, free full text). The Tom's Hardware Vera benchmarks were run on a local Vera server, not on OCI. -->

# Nvidia and Oracle Bring Vera CPU Instances Online in Multi-Gigawatt Deployment; OCI Superclusters Expand With Rubin, HGX NVL8 Clusters on Dual Xeon 6 Hosts

## Thesis Delta
Consensus treats Oracle's 27 October AI World news as a diversification-away-from-Nvidia story (TPU, Cerebras and SambaNova, already filed as [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]]) and treats Vera as a captive host CPU that only ships bolted to a Rubin GPU; this source says the same event carried a multi-gigawatt Vera Rubin expansion and, more unusually, general availability of standalone Vera CPU instances at a hyperscaler, which Tom's Hardware calls Nvidia's first standalone CPU push into the hyperscale data center. For [[Theses/NVDA - Nvidia]] the read is two-sided and neither side is sized. Positive: the first hyperscaler test of the 2026-10-19 Mental Models hypothesis (Industry - Semiconductors #8, agentic CPU remaps the bottleneck to memory bandwidth and fabric) now has a customer, and the Reuters context of up to $40B of Nvidia revenue per gigawatt applies to a "multi-gigawatt" commitment. Negative: Oracle says even its Nvidia-based systems will skip some Nvidia networking chips in favour of its in-house "Acceleron" networking silicon, and its HGX NVL8 Rubin clusters use dual Intel Xeon 6 hosts rather than Vera, so Nvidia's attach per gigawatt at Oracle is below the full-stack NVL72 assumption. NVDA has no `## Conviction Triggers` section to touch; the source bears on the §Networking (Spectrum-X) narrative, Risk #2's NIC-content hedge and the agentic-CPU Mental Models entry. Flag-only for `$sync`; conviction and status unchanged everywhere.

## Summary
Jake Roach's Tom's Hardware piece (published 28 October 2026) reports that Nvidia and Oracle announced, at Oracle AI World on Tuesday 27 October (US time, which is 28 October Sydney time), general availability of the Vera Rubin NVL72 rack and of Vera CPUs on OCI Superclusters. It places this a week after Google Cloud's own Vera Rubin general-availability announcement, giving Nvidia two hyperscalers, but argues the interesting part is Oracle's explicit call-out of standalone Vera instances. Neoclouds (Nscale, CoreWeave and Nebius among others) have been offering Vera for several weeks, which fits their GPU-first model; a hyperscaler whose CPU fleet is x86-centric, and whose only other Arm option on OCI Superclusters is Ampere Altra, putting Vera on the menu "regardless of the GPU compute" sends a different signal. Roach is careful on scope: citing Nvidia's Ian Buck in March, a single 88-core SKU cannot serve the whole CPU market, AMD and Intel keep the single-socket density lead (AMD's EPYC Venice reaches up to 512 threads per socket), and Vera's case is topology- and workload-specific. The article's framing is that Vera is opening a door at hyperscalers for future CPU generations rather than displacing x86 now.

The mechanism the article proposes is memory movement, not core count. Nvidia claims 1.2 TB/s of memory bandwidth from LPDDR5X-9600, a monolithic die and a distributed cache mesh; Tom's own Stream triad test shows Vera more than doubling the bandwidth of a dual Xeon 6980P system even with 8,800 MT/s MRDIMMs, with similar leads on copy, add and scale, and a large further boost when OpenMP uses the "spread" binding policy that places threads far apart on the mesh. AMD and Intel use centralised memory control and system-level cache; Vera distributes it. Roach then extends the argument from agentic loops (large database queries, long documents, Python-heavy harnesses such as CrewAI and LangGraph, and libraries such as PyTorch and TensorFlow, where Vera beats CPUs that look stronger on paper) to ordinary data-centre work: SQLite queries are bound by data movement, and Nvidia's second-generation Scalable Coherency Fabric shows up there too. His conclusion is that Vera is "not just a CPU to use because you need access to Nvidia's accelerators" and that Oracle's standalone deployment signals some demand not "tied at the hip of a Rubin GPU", while conceding that production usage by hyperscale customers is still unproven and that all benchmarks were run on a local server, not OCI, ahead of a fuller review.

The article closes on Oracle's caution. In parallel with Vera Rubin NVL72, Oracle will offer HGX NVL8 clusters of eight Rubin GPUs attached to a dual 64-core Intel Xeon 6 host with 4 TB of DDR5, which is the "Rubin-only clusters attached to dual Xeon 6 hosts" in the URL. The Reuters report (via The Economic Times) supplies the deal frame Tom's omits: Oracle and Nvidia said OCI will expand to "multi-gigawatt scale" with Vera Rubin, the value was not disclosed, and Jensen Huang has previously said Vera Rubin can generate up to $40B of revenue per gigawatt for Nvidia. Reuters adds that Oracle is diversifying even inside the Nvidia systems, which "will skip some of Nvidia's networking chips" in favour of Oracle's in-house Acceleron networking chips, alongside the Google TPU, Cerebras and SambaNova additions; OCI president Mahesh Thiagarajan frames it as workload-by-workload choice. Oracle did not say how it will finance the chips, said last month that customers are increasingly footing the bill for chips, kept its FY2027 capex target at about $90B to $95B, and holds an investor day this week.

What the sources do not say matters for sizing. Neither gives gigawatts, GPU or CPU counts, pricing, regions, customer names or dates beyond "generally available now" for standalone Vera. Neither names which Nvidia networking parts Acceleron replaces (NICs, DPUs, scale-out switches or none of the NVLink scale-up domain), and neither says whether the HGX NVL8 Xeon clusters are a large or token share of the multi-gigawatt plan.

## Evidence

**Deal and deployment (OCI, announced 27 Oct 2026 US time)**

| Item | Figure / status | Provenance |
|---|---|---|
| Vera Rubin NVL72 on OCI Superclusters | general availability announced | [web: tomshardware.com] |
| Standalone Vera CPU instances on OCI | generally available now | [web: tomshardware.com] |
| OCI Vera Rubin scale | "multi-gigawatt scale"; value undisclosed | [2 sources: tomshardware.com, Reuters via economictimes.com] |
| Nvidia revenue per Vera Rubin GW (Huang, prior statement) | up to $40B | [1×: Reuters via economictimes.com] |
| Implied Nvidia revenue if ≥2 GW at full attach | ≥$80B ceiling, not a disclosed figure | [est.: 2 GW × $40B; overstates given Acceleron and Xeon hosts] |
| HGX NVL8 cluster | 8 Rubin GPUs + dual 64-core Intel Xeon 6 host, 4 TB DDR5 | [web: tomshardware.com] |
| Networking inside Nvidia systems | some Nvidia networking chips skipped for Oracle's in-house Acceleron | [1×: Reuters via economictimes.com] |
| Other Arm option on OCI Superclusters | Ampere Altra | [web: tomshardware.com] |
| Neoclouds already offering Vera | Nscale, CoreWeave, Nebius, among others | [web: tomshardware.com] |
| Google Cloud Vera Rubin GA announcement | the prior week | [web: tomshardware.com] |

**Vera vs x86 (Tom's Hardware local server, not OCI)**

| Metric | Result | Provenance |
|---|---|---|
| Vera cores (single SKU) | 88 | [web: tomshardware.com, citing Nvidia] |
| Vera memory | LPDDR5X-9600; 1.2 TB/s claimed | [web: tomshardware.com, Nvidia claim] |
| Stream triad vs dual Xeon 6980P with MRDIMM-8800 | more than 2× bandwidth; similar lead on copy, add, scale | [1×: tomshardware.com test] |
| OpenMP "spread" policy | "massive boost" to Vera bandwidth (no figure given) | [1×: tomshardware.com test] |
| Python agentic workloads | Vera ahead of CPUs "much more powerful on paper" (no figure given) | [1×: tomshardware.com test] |
| SQLite | Vera strong; queries bound by data movement over second-gen SCF | [1×: tomshardware.com test] |
| AMD EPYC Venice | up to 512 threads per socket | [web: tomshardware.com] |

**Oracle financing context**

| Item | Figure | Provenance |
|---|---|---|
| FY2027 capex target | about $90B to $95B, maintained | [1×: Reuters via economictimes.com] |
| Chip financing | customers increasingly footing the bill; purchase financing undisclosed | [1×: Reuters via economictimes.com] |
| Investor day | this week | [1×: Reuters via economictimes.com] |

## Contradiction Check
**[[Theses/NVDA - Nvidia]], Mental Models entry "Industry Semiconductors #8 · architecture remap (agentic CPU)" (added 2026-10-19 from [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]]).** Supports, partially. That entry named its test as "standalone Vera rack customers/units and any third-party agentic benchmark"; this source delivers the first hyperscaler standalone customer and a third-party (Tom's Hardware) bandwidth, Python and SQLite benchmark. It does not deliver units, and the benchmarks are on a local server, so the disconfirm cue in that entry (sandbox hosting stays a cost-per-sandbox scale-out business where x86 thread density wins) is untouched; Roach himself concedes the density lead to AMD Venice. It also extends the earlier framework in [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]] (Vera 5/2 reasoning-leaning) toward general data-movement-bound database work, which is a broader merchant CPU TAM than the thesis currently models. Mental Models: Industry - Semiconductors #8 fires again (bottleneck remap from cores to memory movement); [[Lens - Value Layer Monopoly]] "platform envelopment" is the second lens, because a CPU sold without the GPU is Nvidia reaching into the x86 layer rather than bundling within its own.

**[[Theses/NVDA - Nvidia]], §Networking (Spectrum-X "largest networking company") and Risk #2 partial-hedge hypothesis (NIC content need not track GPU share).** Challenged at the edges. The thesis networking story leans on Meta adopting Spectrum-6 for its Vera Rubin builds; Oracle, at multi-gigawatt Vera Rubin scale, is doing the opposite for "some" networking chips with its own Acceleron silicon. Risk #2 argued Nvidia NICs could ride inside non-Nvidia fabrics; this is the inverse case, a non-Nvidia NIC/network part inside Nvidia racks. Which parts are replaced is undisclosed, so the size of the content loss is unknown; the falsifiable question is whether OCI Vera Rubin clusters still use Nvidia ConnectX/Spectrum-X for scale-out. Consistent with the 2026-10-28 sister note: Oracle is building bargaining levers against Nvidia-pinned economics both outside (TPU, Cerebras, SambaNova) and inside (Acceleron, Xeon hosts) the Nvidia deployment.

**[[Theses/NVDA - Nvidia]], Outstanding Question on share (~87% → ~75%).** Supports the bull reading on volume, not share. A multi-gigawatt Rubin order on the same day Oracle adds TPUs says the TPU channel is additive at Oracle, not a migration, which matches the sister note's "adding options, not migrating" read. The revenue-per-gigawatt ceiling still applies only to the NVL72 portion; the HGX NVL8 Xeon-hosted clusters carry less Nvidia content per GPU.

**[[Theses/INTC - Intel]] (monitoring, low), Outstanding Question "Is the Nvidia $5B Intel investment principally an x86 supply guarantee?".** Supports the supply-guarantee reading: Rubin GPUs in OCI HGX NVL8 ship on dual Xeon 6 hosts. It also shows the same customer offering standalone Vera that, on Tom's Stream triad test, more than doubles a dual Xeon 6980P's bandwidth, so Intel's host-CPU role is real but contestable in the next generation. No change to the AMD server-share trigger.

**[[Theses/AMD - Advanced Micro Devices]] and [[Theses/ARM - Arm Holdings]].** Weak reads. AMD's Venice density lead is restated, not challenged; Vera's entry into a hyperscaler CPU menu is an additional Arm-based data-centre socket for [[Theses/ARM - Arm Holdings]] royalty exposure, but the source gives no volume.

**[[Theses/ORCL - Oracle Corporation]] (draft, medium), §Industry Context "In GPU cloud, Oracle is a toll-payer".** Partly challenged, again. Acceleron is a second lever, after the TPU/Cerebras/SambaNova menu, by which Oracle keeps some networking dollars it would otherwise pay Nvidia; "customers increasingly footing the bill for chips" is relevant to the thesis's balance-sheet bear case but is a restatement from last month's call, not new financing data. Layer-renter classification unchanged.

Honest read: this is a confirm-the-volume, question-the-attach story. It is low on numbers, and its most novel claim (standalone Vera demand at a hyperscaler) has no units attached.

## What to Watch
- **Oracle investor day (this week):** any gigawatt split between Vera Rubin NVL72 and HGX NVL8 Xeon-hosted clusters, Acceleron scope and supplier, and how Oracle will finance the chips.
- **Acceleron detail:** which Nvidia parts it replaces (ConnectX SuperNIC, BlueField, Spectrum-X switches) and whether NVLink scale-up stays Nvidia.
- **Tom's Hardware full Vera review:** test setup and numerical results for Python and SQLite, and whether OCI-hosted numbers follow.
- **Standalone Vera adoption at a second hyperscaler** (AWS, Google Cloud, Microsoft) or named OCI Vera customers; this is the units test for the agentic-CPU Mental Models entry.
- **Google Cloud A5X Vera Rubin NVL72 GA in November** ([[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]]): compare region and pricing disclosure with OCI's.

## Source Excerpts
> "It's Nvidia's first standalone CPU push into the hyperscale data center, placing Vera alongside the x86 competition regardless of the GPU compute." [web: tomshardware.com]

> "Oracle's standalone deployment is a sign that there's some demand for Vera that isn't exclusively tied at the hip of a Rubin GPU." [web: tomshardware.com]

> "Oracle is also diversifying its offerings, saying that even the Nvidia-based systems will skip some of Nvidia's networking chips in favor of Oracle's own in-house 'Acceleron' networking chips." [1×: Reuters via economictimes.com]

> "Different AI workloads have different compute needs... That choice gives (customers) the flexibility to choose the right infrastructure for the performance, throughput and economics of each AI workload." Mahesh Thiagarajan, president, OCI [1×: Reuters via economictimes.com]
