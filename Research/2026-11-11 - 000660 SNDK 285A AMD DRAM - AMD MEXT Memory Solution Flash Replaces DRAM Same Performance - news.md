---
date: 2026-11-11
tags: [research, dram-memory, 000660, SNDK, 285A, AMD, DRAM, MU]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://wccftech.com/amd-mext-memory-solution-flash-repaces-dram-same-performance/'
source_type: news
propagated_to: [000660, 285A, AMD, MU, SNDK]
---

# AMD MEXT Memory Solution: Flash Replaces DRAM at Same Performance

## Thesis Delta

Consensus prices conventional server DRAM as a pure volume shortage: "sold out through 2027", with bits per server rising alongside agentic-AI CPU memory. On that view, demand is limited only by what suppliers can build. AMD's MEXT launch (Wccftech, announced 10 Nov 2026 EST, which is 11 Nov AEDT) names the first vendor-backed software lever that works the other way. It is an AI-driven page-tiering layer that moves cold DRAM pages to NVMe flash. AMD claims it cuts DRAM per server by 20–75% while holding about 80–99% of all-DRAM performance on its own benchmarks. For [[Theses/000660 - SK Hynix]] this is not a 2026–27 bit-demand event. Phase 1 is EPYC-only, needs servers with dedicated NVMe and covers a first internal deployment of 145 servers scaling to 2,000 in 2027. It is better read as a dated price-elasticity ceiling: the first sign that at about $10+/GB, hyperscaler and enterprise buyers can engineer around commodity DDR5 instead of queueing for it. HBM is untouched. For [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]], the flash pull-through is real in direction but immaterial in size at Phase 1 scale.

## Summary

Wccftech's Hassan Mujtaba reports from AMD's "In Depth 2026: AMD EPYC 'Venice' CPUs" slide deck (footer on the slide reviewed) that AMD is launching MEXT. MEXT began as an effort AMD founded in 2022. It is now a software product meant to ease DRAM cost and supply pressure on EPYC servers. AMD frames the problem in three parts. First, DRAM is now about 75% of total server cost. Second, after a 6,000,000x fall from about $50M/GB in the 1970s to about $8/GB in the 2010s, DRAM prices have risen back above about $10/GB and are still climbing. Third, much of that DRAM is wasted. Citing Microsoft Azure and Meta, AMD says 50% of DRAM is overprovisioned (VMs never touch half their memory), 25% is stranded, and 50–80% is underutilized because pages "go cold".

The mechanism is to treat flash as memory. AMD's case is that flash is much cheaper and 30x lower-power than DRAM, but 500x slower. MEXT hides that latency with an AI engine: cold pages go to NVMe, and pages the model predicts will be "soon-to-be-needed" are pulled back into DRAM ahead of use, "making Flash appear as DRAM". The stack has three parts. A lightweight Linux kernel driver works with any Linux OS. An AI engine combines an ensemble of models, including transformer-based LLMs, that trains in under 1 second, trains and infers continuously, and runs on a single EPYC core with no GPU. RAM View provides real-time memory-utilization observability. AMD pitches two uses. One is cost-down, cutting physical DRAM by 20–75% at similar performance. The other is capacity-up, delivering 3x effective capacity per unit of physical DRAM for much less than adding DRAM. Target workloads are agentic AI, EDA/chip design, database and analytics, and media and entertainment.

On availability, MEXT is in Phase 1: ready to deploy on EPYC servers with many cores and dedicated NVMe drives or bays. In Phase 2 it becomes licensable, with RAM View pre-installed. AMD's own IT deployment is the reference case: 83% savings against an all-DRAM alternative and $4.9M of avoided DRAM cost, on 145 initial servers scaling to 2,000 in 2027. HPE is shown as an on-prem "MEXT Ready" partner, and AMD hinted at client (consumer PC) use later. The article closes as uncritical launch coverage that repeats vendor figures. It gives no independent benchmarks, no pricing and no customer names beyond AMD IT.

**Flash-cost inconsistency (verified, do not paper over).** The article's prose says flash is "50% less costly to procure" than DRAM. The AMD slide it embeds ("How We Set Out to Revolutionize Memory", reviewed directly) says "50x cheaper and 30x lower-power than DRAM… but Flash is 500x Slower". The article's own closing line ("far cheaper Flash") and AMD's 83% savings figure only fit the slide's 50x. At 50% cheaper, a 50/50 DRAM/flash split would cut memory cost by only 25%, and even a 25/75 split by about 37.5% [est.]. Treat 50x (per GB, list-price basis) as AMD's claim and "50%" as a Wccftech transcription error. The slide also carries the caveat "Figures are for illustrative purposes only."

**What "perf/$" means here.** AMD's perf/$ multiples are measured per *DRAM* dollar and exclude the cost of the NVMe flash added. The EDA numbers reconcile exactly as performance retained ÷ DRAM fraction: 95%/0.50 = 1.9x and 80%/0.25 = 3.2x [est.]. So the headline multiples overstate total-system TCO gains, and the agentic-AI figures imply about 85–95% performance retention rather than a speed-up [est.].

## Evidence

| Item | Figure | Tag |
|---|---|---|
| DRAM share of total server cost | ~75% | [1×: AMD via web: wccftech.com] |
| DRAM $/GB history | ~$50M (1970s) → ~$8 (2010s), 6,000,000x | [1×: AMD slide] |
| DRAM $/GB now | above ~$10 and rising | [1×: wccftech.com] |
| DRAM overprovisioned / stranded (Azure, Meta) | 50% / 25% | [1×: AMD slide] |
| DRAM underutilized (cold pages) | 50–80% | [1×: AMD slide, Meta study] |
| Flash vs DRAM cost | slide: 50x cheaper; prose: "50% less costly" (conflict) | [1×: AMD slide vs wccftech.com] |
| Flash vs DRAM power / latency | 30x lower power / 500x slower | [1×: AMD slide] |
| AI engine footprint | trains <1 s; 1 EPYC core; no GPU | [1×: AMD slide] |
| DRAM usage reduction at similar performance | 20–75% | [1×: AMD slide] |
| Effective capacity uplift | up to 3x | [1×: AMD slide] |
| Agentic AI, 50% DRAM + 50% MEXT, perf/DRAM-$ | 1.9x (5-agent); 1.7x (memory-hungry agent) | [1×: AMD slide] |
| Agentic AI, 25% DRAM + 75% MEXT, perf/DRAM-$ | 3.4x (5-agent); 3.5x (memory-hungry agent) | [1×: AMD slide] |
| EDA (Synopsys PrimeTime, 6th Gen EPYC), 50% DRAM cut | 95% performance; 1.9x perf/DRAM-$ | [1×: AMD slide] |
| EDA, 62.5% / 75% DRAM cut | 2.4x / 3.2x perf/DRAM-$ (75% cut: 80% performance) | [1×: AMD slide] |
| EDA on Azure HX-Series with MEXT | 1.4x throughput/hour | [1×: AMD slide caption] |
| Spark TPC-DS, Azure 5th Gen EPYC, 3-node, 50/50 split | up to 99% performance | [1×: AMD slide] |
| RAM View example | 1.5TB system, actual use ~768GB | [1×: AMD slide caption] |
| AMD IT deployment | 83% savings; $4.9M DRAM avoided; 145 → 2,000 servers (2027) | [1×: AMD slide] |
| Implied avoided DRAM per initial server | ~$34k | [est.] |
| Availability | Phase 1 deployable (EPYC, dedicated NVMe); Phase 2 licensable | [1×: wccftech.com] |

## Contradiction Check

- [[Theses/000660 - SK Hynix]] (High weight in the book): this challenges, at the margin, the commodity-DRAM leg of Insight #4. That leg treats commodity server DRAM as a co-equal profit engine with HBM at about 80%+ margins (Nanya 85.7% GM). MEXT is a vendor-productised path to fewer DDR5 bits per server at peak prices. It joins Damnang's "software tiering absorbs lost per-GPU capacity" point in Insight #2 as a second software-substitution vector, now on the CPU side. It is not yet a bit-demand print. Phase 1 scale is 145→2,000 AMD-internal servers, it is EPYC-only and needs NVMe bays, and every performance number is vendor-run and "illustrative". The Conviction Triggers (Rubin HBM share, Namics, Kinex 16-Hi, CXMT HBM + Samsung HBM5) are **not touched**: MEXT does not address HBM. Watch for a named hyperscaler (Azure and Meta are cited only as sources of the waste data) running MEXT or a Linux-native equivalent in production, which would turn this into a server-DRAM elasticity observable for 2027 contract pricing. See [[Sectors/DRAM & HBM Memory]] and [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]].
- DRAM (Roundhill Memory ETF, held, no thesis file): same read as 000660 plus [[Theses/MU - Micron Technology]] (draft). The "L1 is a hypothesis; falsifier is 2018 destock" insight gains a demand-side mechanism: buyers can engineer around peak prices, not only destock. This is low-signal now and dated by Phase 2 licensing.
- [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]: direction supports enterprise-SSD pull-through, because each MEXT server needs dedicated NVMe sized to absorb 20–75% of its former DRAM footprint. Magnitude is immaterial at 2,000 servers. It also parallels the SNDK insight that the March 2026 TurboQuant sell-off was a category error: DRAM-thrift software hurts DRAM bits but is neutral-to-positive for NAND. Paging traffic may raise SSD endurance requirements, but that is inference and not in the source. No Conviction Triggers exist on either thesis to test. See [[Sectors/NAND Memory & Storage]].
- [[Theses/AMD - Advanced Micro Devices]]: this is a mild support for the platform-stack framing in Insight #2. MEXT is an EPYC-locked TCO lever that Intel and Arm hosts do not get. It bears on the CLOSE leg (EPYC share <35% through 2027) only indirectly, and no trigger is touched.
- [[Macro & Technology/CXL Memory Disaggregation Framework]]: MEXT competes with CXL memory expansion as a cheaper cold tier, using NVMe instead of pooled DRAM. That is a modest challenge to the "SAN-for-DRAM" pooling thesis for cold capacity, without affecting hot-tier or KV-cache CXL use cases.
- Mental-model trigger: substitution at peak price. A shortage calls forth engineering workarounds on the demand side, and this one is dated (Phase 1 now, Phase 2 licensing, 2,000 servers in 2027).

## Source Excerpts

- "Physical DRAM paired with AMD MEXT (Flash) can cut DRAM usage by 20-75% and maintain similar performance even when running Flash storage as system memory."
- "…aims to bring Flash into the memory domain, as it is 50% less costly to procure and offers 30x lower power than DRAM. The main hurdle with using Flash, though, was that it is 500x slower than DRAM." (prose; the embedded AMD slide reads "50x cheaper")
- "With MEXT, AMD aims to offer 83% savings vs. an all-DRAM alternative, avoiding $4.9M of DRAM costs (on initial 145 server deployments scaling to 2000 servers in 2027)."
- "The cold pages will be offloaded to Flash storage, while AI algorithms will push 'soon-to-be-needed' pages to DRAM. Essentially, MEXT will make Flash appear as DRAM."
