---
date: 2026-09-21
tags: [research, Semiconductors, AI, NVDA, TSM, AVGO, deep-dive]
sector: Semiconductors
ticker: NVDA
source: 'https://newsletter.semianalysis.com/p/computation-and-data-movement-for'
source_type: deep-dive
title: 'Computation and Data Movement for Inference'
publication: SemiAnalysis
propagated_to: [NVDA, 000660, MRVL, AMAT, LRCX, TSM, AVGO]

---

# Computation and Data Movement for Inference

## Thesis Delta

Consensus still prices [[Theses/NVDA - Nvidia]] inference upside primarily as a monolithic GPU FLOPS / HBM-capacity race — more Blackwell/Rubin sockets, thicker HBM stacks, bigger NVL domains — and treats Mixture-of-Experts (MoE) serving as “same transformer, just sparse weights.” This 21 September 2026 SemiAnalysis deep-dive implies a different bottleneck stack: useful inference is a four-regime token factory (prefill, midfill, decode attention, decode experts) whose binding constraints flip between compute, KV-cache bandwidth, expert all-to-all fabric, and orchestrated KV-blob movement — so the scarce assets are memory *bandwidth* and tightly synchronized scale-up domains (NVL72-class), not idle HBM *capacity*, and HBM supply (touching [[Theses/000660 - SK Hynix]]) earns revenue only while holding the active working set. Consensus that “disaggregate everything” or “one all-around GPU for every stage” is a universal answer is challenged: aggregation vs disaggregation is a machine-design bet under stranded-capacity economics, and Vera Rubin NVL72 is projected to crush midfill arithmetic intensity while under-exercising compute on memory-bound long-context decode. Networking (scale-up NVLink vs scale-out NIC/switch fabric where [[Theses/MRVL - Marvell Technology]] and AVGO-class silicon sit) becomes a first-order placement variable, not a residual. Hybrid-bonded / 3D RAM and advanced packaging paths that [[Theses/AMAT - Applied Materials]] and [[Theses/LRCX - Lam Research]] enable matter insofar as they raise bytes/s per watt without stranding capacity. Conviction/status unchanged (no named HIGH/LOW/CLOSE print; framework substrate for NVDA inference + HBM bandwidth thesis).

## Summary

SemiAnalysis opens with a service-level claim rather than a chip claim: Mixture of Experts did more than raise parameter counts. It changed which tensors are active per token, which transfers need strong local bandwidth, which can tolerate weaker links, and how memory movement, storage, and scheduling contribute to useful throughput. Inference is framed as a cluster coordinated by an orchestration layer (NVIDIA Dynamo, Mooncake, or custom) feeding inference servers (vLLM, SGLang) that themselves carry orchestration features. A user or agent conversation proceeds in turns; tool intercepts and agent loops can produce thousands of turns per hour; context (KV cache) is the distillation that lets each new request make forward progress; conversations can pause and resume hours or days later. When a request arrives, the orchestrator queues it into an input-fill worker (with system prompts and prior-turn context), converts the query into new context, then moves that state to a decode worker that repeatedly reads accumulated state and emits tokens. Prefill, midfill, decode attention, and decode experts are four distinct operating regimes with different arithmetic intensity, reuse patterns, and natural hardware mappings — treating them as one “memory-bound vs compute-bound” blob gives away MoE’s structural advantages.

The essay’s backbone is a progression from global service → layer-group crêpes → accelerator peer-set nodes → racks → parallelism (pipeline / tensor / expert) → KV-cache memory limits → regime-specific batching → scheduling in a many-rack token factory. KV state is modeled as immutable blobs in a shared scale-out memory/storage pool (network-attached DRAM, then SSD), not as a file glued to one machine; HBM is the expensive hot working tier that should hold only active prefixes/suffixes earning revenue. Prefill starts with little reusable KV and processes a large new-token block at high arithmetic intensity (often compute-constrained). Midfill appends hundreds-to-thousands of new tokens onto a long cached prefix (AgentX traces show contexts racing toward 250k–1M tokens with compaction), mixing high weight reuse with tens-of-GB KV reads. Decode attention advances one or a few tokens per pass and is dominated by private KV scans — batching queries does not raise attention’s arithmetic intensity. Decode experts are context-free given the activation: routers select a few experts per token from banks that may hold hundreds per layer and ~15,000 layer-experts model-wide; sharing expert weight loads across coincident tokens is why NVIDIA invests in tightly connecting 72 GPUs so experts can be divided (e.g., 256 experts / 72 GPUs → ~3–4 experts per GPU per layer) at the cost of heavy all-to-all traffic. An SRAM-resident expert / disaggregated attention-FFN extreme can turn single-token energy toward the efficiency of a ~100-token HBM queue, but may spend more money and power on the network than on the experts.

Parallelism is three decisions, not one: pipeline follows the vertical layer stack (compact activations between stages); tensor parallelism belongs where one operation is intrinsically broad (attention heads, context ranges, large dense transforms) and should not auto-spread into small expert tensors; expert parallelism distributes the independent, context-free expert bank widely. The placement rule is to put throughput boundaries where the flow is smallest — frequent, latency-sensitive attention partials and expert routing inside the strongest scale-up fabric; thinner pipeline activations and amortized KV blobs on weaker scale-out links. Pipeline depth ends at a KV-cache crossover: deeper pipelining divides weights by P but multiplies live streams, so once weights per stage fall to the same order as KV + working state, further depth adds latency without capacity benefit. A 2027-ish design target sketched from ~70 kB KV/token × 2M aggregate live tokens ≈ 140 GB, doubled for buffering toward ~280 GB, plus weights/buffers/margin → roughly 400–500 GB local fast memory per stage.

Economically, capacity and bandwidth are not independent scalars to maximize. Data earns revenue when it moves and incurs cost while idle; past the fit point for active weights + KV + slack, extra local HBM can raise cost without revenue and tempt operators into large slow batches of inferior interactive value. Aggregation (one all-around worker that owns a whole turn) avoids schedule gaps and KV network hops but requires a magic all-around star on both compute and memory throughput with nowhere to hide stranded functions; disaggregation lets prefill invest in compute and decode invest in memory, at the price of orchestration complexity and oscillation risk from delayed feedback loops (retirement-gated admission). Scheduling — ready buffers, smoothed backlog admission, hysteresis on reconfiguration, reserved interactive capacity, separated microsecond-to-day control loops — is what makes disaggregation useful at cloud scale.

The worked example projects Kimi K3 on B200 / B300 / GB200 from 16–64 GPUs per rack (SemiAnalysis Inference Simulator; not measured benchmarks). Decode frontiers at 8k/32k contexts show GB200 strong across much of the Pareto set; midfill (127k cache + 1k append) has GB200 leading low-TTFT without pipeline parallelism (TP=4 or 2), while B200/B300 lean on PP=4 with stage-local expert all-to-all; prefills (8k/32k) converge across GPU types on PP=4 with TP=4/2. Energy is dominated by decode (~1,000 output tokens → ~1,000 model passes). Peak HBM residency on most projected frontiers stays below ~80 GB/GPU once practical KV-transfer buffers are allowed — supporting the bandwidth-over-max-capacity read. Prefill/midfill network peaks are expert-parallel heavy; GB200 NVL72’s rack-wide scale-up lets more GPUs participate in one synchronized layer without crossing a weaker boundary. Closing claim: the useful unit of analysis is active flow joined to the machine’s memory/communication/timing hierarchy, not total parameter count alone.

For the live [[Theses/NVDA - Nvidia]] book, the useful compression is not a new data-center revenue bridge. It is a reclassification of what “inference exposure” means. The thesis already treats CUDA/NVLink/software orchestration and rack-scale domains as the owned residual that commodity FLOPS peers cannot easily copy. SemiAnalysis pushes that residual from a feature checklist into a falsifiable placement method: if MoE decode-expert sharing requires synchronized 72-GPU domains, then NVL72 is not optional packaging — it is the condition under which sparse experts become economically interactive. If HBM only earns while holding the active batch, then capacity-max silicon that strands idle gigabytes is a margin tax, and the memory sleeve ([[Theses/000660 - SK Hynix]]) is a bandwidth story first. If prefill/midfill and decode want different parallelism and different investment mixes, then “one SKU wins all inference” is the wrong planning assumption — whether the operator answers with disaggregated pools or with an aggregated all-around worker that must not be “meh” on either axis. Hybrid-bonded and 3D memory paths matter as the projected way to raise midfill and long-context decode efficiency at ~500k caches without multiplying chip count into networking waste — a packaging/equipment color for [[Theses/AMAT - Applied Materials]] and [[Theses/LRCX - Lam Research]], not a near-term orders print. Scale-out NIC and switch silicon (AVGO-class and [[Theses/MRVL - Marvell Technology]] sleeve) sit on the weak-link side of the hierarchy by design: they carry pipeline activations, KV torrents, and inter-worker traffic, while the innermost expert all-to-all stays on NVLink-class fabric whenever practical.

The essay is also explicit about what it will not do. It surveys process and reasons for features rather than prescribing which orchestrator to buy. It treats aggregation as a special case of always making the current node available when a prior stage finishes, then returns with a full section arguing that aggregation still has advocates once midfill-centered machines exist. It labels simulator charts as projections with Pareto frontiers, not bake-off winners. That restraint is why the note should propagate as Mental Models substrate — four regimes, smallest-flow boundaries, KV-pipeline crossover, bandwidth-over-capacity — and not as a conviction-status event.


## Framework / Mental Model

**Name:** Four-regime MoE token factory (prefill / midfill / decode-attention / decode-experts) mapped onto a hierarchical machine (peer-set node → rack → shared KV storage → orchestrator), with communication placed where flows are smallest and pipeline depth stopped at the KV-memory crossover.

**Components.**

| Axis | Definition | How the source applies it |
|---|---|---|
| Prefill | Large new-token block, little/no prior KV; high arithmetic intensity; often compute-bound | Classic chatbot one-shot; weight reuse across many tokens; expert route-sorting into dense buckets |
| Midfill | Append hundreds–thousands of new tokens onto long cached prefix; mixed intensity | Agent/tool turns; AgentX traces to 250k–1M with compaction; more KV traffic than equal-size prefill |
| Decode attention | 1–few new tokens; private KV scan dominates; batching does not raise attention AI | Long-context agent decode; attention can exceed weight tensor ops despite experts holding most params |
| Decode experts | Context-free expert tensors selected by router; sharing needs coincident tokens + sync | ~8–16 routed experts/token; banks of hundreds/layer, ~15k layer-experts; NVL72 sync to divide experts |
| Immutable KV blobs | Forward-only context as shared object-store objects, not machine-local files | System prompts, turns, tool output as separate blobs; rebuild from text if discarded; radix-cache class systems |
| Hot vs cold memory | HBM = active earning set; DDR/SSD = staging and durable pool | HBM too expensive/supply-constrained for idle KV; RDMA into accelerator memory; CPU DRAM staging |
| Layer-group crêpe | Wide, shallow repeating algorithmic unit (attention + transforms + experts) | Maps onto wide accelerator surface; plan once, reuse across depth |
| Peer-set node | Logical ~16-accelerator ring on scale-up fabric + CPU + NIC | Not literal ring topology; bounded low-latency peer set (SGX-8 or NVL72 rack-wide) |
| Pipeline / tensor / expert PP | Vertical stack / broad indivisible ops / independent experts | PP for compact inter-layer activations; TP for attention; EP for expert bank; do not conflate |
| Smallest-flow boundaries | Put weak links where traffic is compact or amortized | Attention partials + expert A2A inside scale-up; pipeline activations + KV on scale-out |
| KV-pipeline crossover | Deeper PP cuts W/P but multiplies live streams’ KV | Stop when stage weights ≈ KV + working; ~400–500 GB/stage 2027 target at ~70 kB/token × 2M |
| Bandwidth vs capacity | Revenue when data moves; cost when idle | Fit-point then flatten; excess capacity can justify inferior large batches |
| Aggregation vs disaggregation | One worker owns whole turn vs specialized pools + movable KV | Agg: no handoff gap, shared experts, needs all-around silicon; Disagg: stage-tuned machines + oscillation risk |
| Control timescales | Separate µs arithmetic from ms tokens, s buffers, min reconfig, day demand | Do not chase slow noise with fast loops; ready buffers + hysteresis |
| Mapping method | Measure regimes → describe layer group → active state → natural parallel dims → map broadest first → place experts → stop at crossover → design storage/scheduler with worker | Repeatable placement procedure; no universal topology |

**Methodology.** Separate the four regimes and measure each (optionally by workload class: agents, coding, media). Describe the repeating layer group and active state (stage weights, active experts, live activations, KV, buffers) rather than total parameter count. Choose the natural parallel dimension per operation. Map the broadest operation (often long-context attention) first for memory striping and minimum scale-up participation. Place expert weights in regular local destinations (~15k layer-experts placed for even bandwidth use). Keep high-frequency cooperation inside the strongest fabric; stop pipeline depth at the KV crossover; sort prefill/midfill routes into expert batches while preserving small-batch decode interactivity; design KV movement, admission, ready buffers, and reconfiguration as part of the same system. Apply the method to a named frontier model (worked example: Kimi K3 on Blackwell family) and read Pareto frontiers for interactivity, energy, HBM residency, and network peaks — not a single “best GPU” ranking. When comparing accelerators, normalize throughput per GPU so 16- vs 64-GPU racks are commensurable, and separate decode time-per-output-token from prefill/midfill time-to-first-token. Treat network charts as distinguishing instantaneous NVLink burst rate from interval-averaged traffic so fabric sizing is not misread from smoothed utilization. Job of `/sync` is to surface bandwidth-over-capacity, four-regime serving, and NVL-domain sync as Mental Models / Key Non-consensus color on [[Theses/NVDA - Nvidia]] and HBM-bandwidth color on [[Theses/000660 - SK Hynix]], with secondary fabric/packaging color for networking and WFE names only where the hierarchy actually places them — not to auto-fire Conviction Triggers.

## Evidence

All figures below are single-sourced to this 2026-09-21 SemiAnalysis paid deep-dive (`https://newsletter.semianalysis.com/p/computation-and-data-movement-for`) unless tagged otherwise. Quantitative claims carry `[1×: SemiAnalysis]`. Simulator charts are labeled as projections, not measured silicon.

### Service structure and operating regimes

| Item | Figure / claim | Tag |
|---|---|---|
| Orchestration examples named | NVIDIA Dynamo, Mooncake, custom; servers vLLM / SGLang | [1×: SemiAnalysis] |
| Turn / agent intensity | Thousands of turns per hour possible on long-running agent tasks; pause/resume hours–days | [1×: SemiAnalysis] |
| Four regimes | Prefill; midfill; decode attention; decode experts | [1×: SemiAnalysis] |
| Prefill character | High arithmetic intensity; often compute-constrained; long initial contexts rarely to 100k tokens | [1×: SemiAnalysis] |
| Midfill character | Hundreds–thousands new tokens on long prefix; AI can reach thousands of ops/byte; KV tens of GB | [1×: SemiAnalysis] |
| Decode attention | 1–few tokens; AI low; KV movement dominates; batching does not change attention AI | [1×: SemiAnalysis] |
| Decode expert routing | Typically 8–16 routed experts per pass; layer may contain hundreds of experts | [1×: SemiAnalysis] |
| Model-wide expert count (order) | ~15,000 layer-experts across layers | [1×: SemiAnalysis] |
| NVL72 sync rationale | 72 GPUs in sync; e.g. 256 experts/layer → ~3–4 experts/GPU; enables fast expert cycling + heavy A2A | [1×: SemiAnalysis] |
| SRAM-expert energy claim | Energy/byte load up to ~100× better than HBM; single-token efficiency ≈ prior ~100-token queue | [1×: SemiAnalysis] |
| DAF caveat | Network may absorb more money/power than the experts connected | [1×: SemiAnalysis] |

### AgentX / context behavior (SemiAnalysis AgentX)

| Item | Figure / claim | Tag |
|---|---|---|
| Dataset cited | “CC Traces Weka” → AgentX release 34 | [1×: SemiAnalysis] |
| Context dynamics | Rapid growth + large fluctuations from compaction / proprietary model behavior | [1×: SemiAnalysis] |
| Practical context limits (examples) | ~250k tokens Opus 4.8; ~1M tokens Fable | [1×: SemiAnalysis] |
| Midfill incremental input range | Typically ~50–5,000 new input tokens on much larger cache | [1×: SemiAnalysis] |
| Agent compaction | Frontier experts repeatedly compress to stay under ~1M-token limit | [1×: SemiAnalysis] |
| Orchestration as edge | Inference-context orchestration framed as competitive advantage for AI companies | [1×: SemiAnalysis] |

### Memory hierarchy and KV blobs

| Item | Figure / claim | Tag |
|---|---|---|
| KV as immutable blobs | Shared object-store; append-only; branch on change rather than rewrite | [1×: SemiAnalysis] |
| Tiering path | Idle blobs → network-attached DRAM (node-CPU + memory appliances) → SSD; discard/rebuild from text possible | [1×: SemiAnalysis] |
| HBM role | Hot working tier only; too expensive / supply-constrained for passive context | [1×: SemiAnalysis] |
| HBM vs DDR cost stance | HBM several× more expensive and more supply-constrained than DDR | [1×: SemiAnalysis] |
| Incoming path | RDMA may place directly into accelerator memory; stripe across multi-GPU destinations | [1×: SemiAnalysis] |
| Read vs write asymmetry | Midfill/decode: large repeated reads, small once-written appends | [1×: SemiAnalysis] |
| Recommended external read | LMSYS Unified Radix Cache (2026-08-11) for blob/tree management | [1×: SemiAnalysis] |

### Parallelism, stage memory, timing

| Item | Figure / claim | Tag |
|---|---|---|
| Free-memory inequality | \(M_{free,node} > W/P + M_{batch} + M_{working}\) | [1×: SemiAnalysis] |
| Stage memory estimate | \(M_{stage} \approx W/P + M_{KV,stage} + M_{working} + M_{slack}\) | [1×: SemiAnalysis] |
| KV/token references | Classical full-attn: hundreds of kB/token; MLA-like: tens of kB; hybrids can be lower; ~25 kB working avg for some hybrids; ~70 kB conservative compressed-attn reference | [1×: SemiAnalysis] |
| 2027 stage target sketch | 70 kB/token × 2M live tokens ≈ 140 GB; double-buffer → ~280 GB; + weights/buffers/margin → ~400–500 GB local fast memory/stage | [1×: SemiAnalysis] |
| MoE weight concentration | >95% of weight memory in routed experts (large MoE) | [1×: SemiAnalysis] |
| Expert AI expression | \(AI_{expert} \approx 2nW / (B_W + n B_A + B_O)\); gains flatten as activation/output/routing dominate | [1×: SemiAnalysis] |
| Prefill batching example | 128 new tokens × 8 experts = 1,024 assignments across 256-expert bank | [1×: SemiAnalysis] |
| Decode batch economics | Optimum may be nearer 1–5 than large throughput batches; interactive tokens more valuable than delayed bulk | [1×: SemiAnalysis] |
| Layer timing budget | ~50 µs–1 ms per layer → ~15–300 tok/s across ~60-layer model | [1×: SemiAnalysis] |
| Control timescales | µs arithmetic/links; 50 µs–1 ms layers; ms tokens; 0.1–10 s buffers; s–min reconfig; min–days KV lifecycle; hours–days demand | [1×: SemiAnalysis] |
| Modern single-socket prefill | Large model, small batch, ~around a second (author qualitative) | [1×: SemiAnalysis] |

### Aggregation, bandwidth economics, Rubin color

| Item | Figure / claim | Tag |
|---|---|---|
| Aggregation case | One midfill-centered design owns prefill→midfill→decode; no handoff gap; shared experts; no fill→decode KV network hop | [1×: SemiAnalysis] |
| Aggregation requirement | Needs standout compute *and* memory throughput; weaker section → overall “meh” | [1×: SemiAnalysis] |
| Disaggregation investment split | Prefill machines → compute; decode machines → memory (and network as used) | [1×: SemiAnalysis] |
| Oscillation mechanism | Retirement-gated fill admission → delayed feedback → empty/full alternation | [1×: SemiAnalysis] |
| Mitigations listed | Ready-work buffers; smoothed backlog admission; separated fast/slow controls; hysteresis; reserved interactive capacity; avoid batch-size thrash | [1×: SemiAnalysis] |
| Bandwidth thesis | High-throughput memory can out-earn higher-capacity lower-bandwidth configs once fit is met | [1×: SemiAnalysis] |
| Vera Rubin NVL72 (projected) | Crushes midfill (arithmetic-intense); less effective on memory-intense long-context decode; favors keeping decode with midfill on same node vs shipping context across network | [1×: SemiAnalysis] |
| Future memory | Hybrid-bonded DRAM / super-fast 3D RAM projected decisive for midfill+decode at ~500k context | [1×: SemiAnalysis] |

### Worked example: Kimi K3 on Blackwell (projections)

| Item | Figure / claim | Tag |
|---|---|---|
| Systems compared | B200, B300, GB200; configs 16–64 GPUs/rack | [1×: SemiAnalysis] |
| Nature of results | Workload-and-hardware projections via SemiAnalysis Inference Simulator; not measured benchmarks; Pareto frontiers plotted | [1×: SemiAnalysis] |
| Decode frontier (8k/32k) | Feasible on all three; GB200 strong across much of frontier; lowest-latency mixes PP+TP; highest tok/s/GPU often 1 attention instance/GPU + wide EP | [1×: SemiAnalysis] |
| Midfill setup | 127k cached + 1k append before decode | [1×: SemiAnalysis] |
| Midfill frontier | GB200 leads low-TTFT without PP (TP=4 or 2); B300 catches throughput end; B200/B300 generally PP=4 with EP bounded inside node | [1×: SemiAnalysis] |
| Prefill (8k/32k) | All three converge: PP=4, TP=4 or 2 for lower TTFT; reflects shared Blackwell compute + compute-limited prefill | [1×: SemiAnalysis] |
| Energy ordering | Decode largest (modeled 1,000 output tokens ≈ 1,000 passes); midfill least; full 8k/32k prefills successively more | [1×: SemiAnalysis] |
| Attention structure modeled | Includes Kimi K3 localized-attention layers (not treating every layer as full attention) | [1×: SemiAnalysis] |
| Peak HBM residency | Most frontiers below ~80 GB/GPU even after practical KV-transfer buffers | [1×: SemiAnalysis] |
| Network peaks | Prefill/midfill expert-parallel intensive; PP useful on B200/B300 to keep A2A on local NVLink; GB200 NVL72 extends scale-up across rack | [1×: SemiAnalysis] |
| Decode network plot caveat | Interval-averaged peaks lower; instantaneous transfers still burst at physical NVLink rate | [1×: SemiAnalysis] |
| Cross-frontier punchline | Best config changes with regime and latency–throughput point; capacity less restrictive than network placement, memory bandwidth, and orchestration | [1×: SemiAnalysis] |

### Cross-read to live book (thesis figures — not from this essay)

| Item | Figure | Tag |
|---|---|---|
| NVDA primary touch | Dynamo, NVLink, NVL72, GB200/B200/B300, Vera Rubin midfill/decode asymmetry | [thesis framing via [[Theses/NVDA - Nvidia]]] |
| HBM bandwidth scarcity | Active-set-only HBM; supply constraint; bandwidth > idle capacity | [cross-read [[Theses/000660 - SK Hynix]]] |
| Scale-out NIC / switch stack | Scale-out networking joins workers to storage; A2A and fabric placement first-order | [cross-read networking sleeve [[Theses/MRVL - Marvell Technology]] / AVGO-class] |
| Advanced memory packaging | Hybrid-bonded DRAM, 3D RAM, IGZO BEOL memory cells named as future accelerator memory options | [cross-read equipment [[Theses/AMAT - Applied Materials]] / [[Theses/LRCX - Lam Research]]] |

## Contradiction Check

**Supports (with named targets).** Strengthens [[Theses/NVDA - Nvidia]] non-consensus that the inference moat is system software + scale-up fabric + memory hierarchy (Dynamo/orchestration, NVLink/NVL72 sync for expert division, CUDA/ecosystem scheduling), not raw FLOPS alone — the essay’s entire method is “active flow + communication hierarchy,” which is the owned-stack framing. Supports the view that NVL72-class domains are load-bearing for MoE decode-expert sharing (~15k layer-experts; 72-way division), not a marketing SKU. Supports [[Theses/000660 - SK Hynix]] (and HBM sleeve generally) insofar as the scarce, revenue-earning resource is HBM *bandwidth* on the active working set under long-context midfill/decode, with idle capacity explicitly framed as cost — aligning with a bandwidth-constrained, supply-tight HBM bull case rather than “just sell more GB.” Softly supports networking names in the book ([[Theses/MRVL - Marvell Technology]], AVGO-tagged sleeve) because scale-out NIC/switch fabric and expert all-to-all placement are first-order in the mapping method, even though the essay does not print MRVL/AVGO tickers. Softly supports advanced packaging/memory-equipment exposure ([[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]]) via hybrid-bonded DRAM / 3D RAM / BEOL memory paths as the projected way to raise midfill+decode efficiency at ~500k contexts without drowning in chip swarms.

**Challenges (with named targets).** Challenges any NVDA consensus that equates inference TAM with “more HBM capacity per GPU” or “bigger batches always better”: frontiers cluster toward lower HBM residency (~<80 GB/GPU projected) and decode optima nearer small batches (1–5), with interactive token value prioritized over bulk delayed throughput. Challenges a pure “disaggregate by default” hyperscaler narrative: aggregation of a whole turn onto one midfill-capable all-around worker is presented as a coherent alternative that eliminates handoff gaps and KV hops — but only if the silicon is a genuine compute+bandwidth star (Rubin’s midfill strength vs decode memory intensity is the caution). Challenges treating MoE as “free sparsity”: expert parallelism demands synchronized scale-up and can make the network the dominant cost/power center (SRAM-DAF extreme). Challenges equipment bulls who read every “3D RAM / hybrid bond” mention as near-term billings: the essay uses those as projected accelerator memory options inside a 2027-ish stage-memory design target, not as a named tool or WFE order print.

**Honest low-signal admission.** This source does not move NVDA quarterly data-center revenue, Rubin ASP/attach, HBM ASP/bit growth, CoWoS allocation, or any Conviction Trigger that requires an operating print. It is mechanism substrate. A note that only restates “inference needs memory and networking” without the consensus contrast (FLOPS/capacity race vs four-regime bandwidth + fabric placement race) would be low-signal; the contrast is the ingestable edge. No conviction or status change implied — unchanged.

## Source Excerpts

> "Mixture of Experts, now widely used in frontier models, has changed both the structure of serving and the economics of useful inference. It did more than increase parameter count. It changed which tensors are active for each token, what must remain close together, which transfers need strong local bandwidth, which can tolerate a weaker network link, and how memory movement, storage, and scheduling contribute to useful throughput."

> "Treating all four mode as the same workload gives away much of the structural advantages that MoE models offer in terms of different intensity and different sharing patterns."

> "If you have ever wondered why Nvidia makes such an effort to connect 72 GPUs so closely, this is a big part of why. In a large token factory it is feasible to have those 72 machines all running in sync, allowing the experts in one layer to be divided up to 72 ways."

> "Accelerator HBM is the “hot” working tier. It is too expensive and supply-constrained to be a good default for passive context storage… HBM’s best use is for data in an active batch currently earning revenue."

> "Data earns revenue when it moves; it incurs cost while sitting idle… A design with just enough capacity and exceptional bandwidth may serve interactive inference at higher margins than one that maximizes capacity per accelerator with idle excess."

> "While Vera Rubin 72 can crush at the mid-fill layer, which is arithmetic intense, it is not so effective at the switch to memory intensive decode where the Rubin cannot fully exercise its computational prowess."

> "Most frontier configurations remain below approximately 80 GB per GPU even after allowing for practical KV-transfer buffers. This supports the earlier conclusion that bandwidth can be more valuable than maximizing HBM capacity on every accelerator, provided the broader storage and orchestration system moves idle state promptly."

> "The useful unit of analysis for inference is not total parameter count alone. It is the active flow of the model joined to the memory, communication, and timing hierarchy of the machine."
