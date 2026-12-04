---
date: 2026-11-12
tags: [research, semiconductors, Compute & AI Compute Accelerators, AMD, NVDA, '000660', MI455X, MI450X, MI430X, Helios, HBM4, MLPerf]
sector: Compute & AI Compute Accelerators
ticker: AMD
source: 'https://newsroom.amd.com/news/amd-advances-instinct-mi400-series-ai-scientific-computing'
source_type: news
propagated_to: ['AMD', 'NVDA', '000660']
---

# AMD Advances the Instinct MI400 Series for AI & Scientific Computing

## Thesis Delta

Consensus reads this release as AMD claiming a 30% inference lead over Vera Rubin, which would make it a direct competitive hit on [[Theses/NVDA - Nvidia]]. The source supports a narrower claim. The 21,333 tok/s/GPU figure comes from AMD running its own MLPerf-style **Offline** configuration in October 2026. It is not an MLCommons-submitted or peer-reviewed result. AMD set it against Nvidia's *published* MLPerf Inference v6.1 Closed-division Vera Rubin NVL72 entry (6.1-0106, a preview-category submission). Offline is also the batch-heavy scenario where, per the vault's BEP read, AMD's spec lead is widest. AMD gives no Server or Interactive numbers, so the decay toward high interactivity that matters for paid serving is not tested here. The real news is about memory, and it matters more for [[Theses/000660 - SK Hynix]] than for NVDA. **MI450X** keeps MI455X's compute, memory bandwidth and scale-up/scale-out but cuts HBM4 to **288GB** from 432GB. That is a third less HBM4 content per GPU on any Helios slot that goes MI450X. Trigger touches (flag only): AMD **→ LOW** leg 1 (benchmark gap >25% vs Rubin on *published* MLPerf) is directionally defused but not resolved, because the AMD number is not published MLPerf. AMD **→ HIGH** leg 1 needs MLPerf *Training* and is not touched. 000660 **→ LOW** (Samsung >35% of Rubin) is not touched. NVDA: no trigger touched. Mental-model triggers: *vendor benchmark ≠ audited benchmark* (self-selected scenario), and *SKU-down-binning under input scarcity* (a cheaper memory SKU priced off opex when HBM is the binding cost).

## Summary

On 12 November 2026 (08:00 CST; 13 Nov ~01:00 Sydney), AMD's newsroom published a portfolio update for the Instinct MI400 Series. It has three parts. First, AMD shares more detail on the **MI430X**, the HPC and AI-for-science part. Second, it reports new measured inference results for the **MI455X** on the **Helios** rack-scale system. Third, it introduces a new SKU, the **MI450X**. The framing is that scientific simulation, frontier AI and interactive inference place different demands on infrastructure. AMD answers with native FP64 for science, high-capacity memory for large models and more configuration choices. An editor's note says the MI430X material was added after the post first went up. The original release therefore centred on the MI455X benchmark and the MI450X launch. HPCwire's wire copy of the same release adds a quote from Andrew Dieckmann, CVP and GM of AMD's Data Center GPU Business. He calls the series "leadership performance and new capabilities to AI and scientific computing" and stresses "an expanded range of configurations".

On **MI430X**, AMD gives 432GB of HBM4 and up to 23.3 TB/s of memory bandwidth, with native FP64. It also points to new AMD research covering **47 workload configurations across 11 applications and benchmarks**. That research looks at where FP64 *emulation* can help and where scientific codes need native double precision. This reads as a positioning shot at Nvidia's emulation-leaning approach to FP64 on recent parts, though the release does not name Nvidia here. It gives no results from the study.

On **MI455X**, AMD says Helios delivers **21,333 tokens per second per GPU** on DeepSeek-R1 in an MLPerf Inference *Offline* configuration. It says that is "up to 30% higher throughput" than Nvidia Vera Rubin's latest published MLPerf offline result. AMD also claims "up to 20% higher HBM bandwidth" and higher scale-up bandwidth than Vera Rubin, and says these enable the result. The footnotes carry most of the weight. The MI455X run is "testing conducted by AMD Performance Labs in October 2026" on an "AMD-tested MLPerf Inference Offline configuration". The comparison is to "published MLPerf Inference v6.1 results for Nvidia Vera Rubin NVL72, Closed Division", retrieved from mlcommons.org on 11 November 2026, entry 6.1-0106. The bandwidth claim is a November 2026 AMD calculation against "the current memory bandwidth specifications" of a Vera Rubin GPU. That wording fits the vault's record of Nvidia cutting Rubin HBM4 bandwidth (22 → 19.2 TB/s). The scale-up claim is a June 2026 spec-sheet calculation. None of the three is independent testing. All are AMD-run or AMD-calculated.

On **MI450X**, AMD describes a new option for Helios customers: **288GB of HBM4 per GPU** with "the same core compute, memory bandwidth and scale-up and scale-out connectivity capabilities as MI455X". The pitch is opex. For workloads that fit in 288GB, MI450X meets throughput and response-time targets more cheaply. MI455X keeps the headroom for larger models, longer contexts and higher concurrency. Both run in the same open rack architecture on ROCm, and AMD presents the SKU as evidence it "quickly responds to evolving customer requirements". The release gives no price, availability date, customer or volume split for either SKU.

## Evidence

| Item | Figure / fact | Tag |
|---|---|---|
| Publication | 12 Nov 2026, 08:00 CST (14:00 UTC); MI430X section added later | [web: newsroom.amd.com] |
| MI455X DeepSeek-R1 throughput | **21,333 tok/s/GPU**, MLPerf Inference Offline configuration | [1×: AMD Performance Labs, Oct 2026] |
| Basis of MI455X run | AMD-tested, not an MLCommons-published submission | [web: newsroom.amd.com footnote MI400-031a] |
| Comparator | Nvidia Vera Rubin NVL72, MLPerf Inference v6.1 Closed, entry 6.1-0106; retrieved 11 Nov 2026 | [web: newsroom.amd.com] |
| Claimed lead vs Vera Rubin (offline) | up to **30%** throughput | [1×: AMD] |
| Implied Rubin per-GPU offline | ~16,400 tok/s/GPU (21,333 ÷ 1.30) | [est.: analyst arithmetic] |
| HBM bandwidth vs Vera Rubin | up to **20%** higher, vs Rubin "current" spec | [1×: AMD calc, Nov 2026, MI400-004a] |
| Scale-up bandwidth vs Vera Rubin | "higher" (no figure) | [1×: AMD calc, Jun 2026, MI400-013] |
| Vault cross-check: Rubin HBM4 BW | 22 → 19.2 TB/s; MI455X 23.3 TB/s (~+21%) | [2 sources: Damnang; vault 2026-10-26 note] |
| MI430X memory | **432GB HBM4**, up to **23.3 TB/s** | [web: newsroom.amd.com] |
| MI430X FP64 study | 47 workload configs, 11 applications/benchmarks | [web: newsroom.amd.com] |
| MI450X memory | **288GB HBM4** per GPU | [web: newsroom.amd.com] |
| MI450X vs MI455X | same core compute, memory BW, scale-up/scale-out | [web: newsroom.amd.com] |
| MI455X memory (Helios) | 432GB (31TB ÷ 72 GPUs) | [est.: vault AMD thesis Helios spec] |
| HBM4 content cut per GPU, MI450X | −144GB, **−33%** vs MI455X | [est.: analyst arithmetic] |
| Likely MI450X stack config | same bandwidth ⇒ likely same 12 stacks at 24GB (8-Hi) vs 36GB (12-Hi) | [est.: analyst inference, not disclosed] |
| Not disclosed | Server/Interactive scenario results, price, availability, customers, SKU mix, HBM supplier | [web: newsroom.amd.com] |
| Dieckmann quote (CVP/GM DC GPU) | "expanded range of configurations" | [web: hpcwire.com] |

## Contradiction Check

**[[Theses/NVDA - Nvidia]] §Competitive Landscape — "AMD: Credible But Distant Second":** challenged on the hardware spec, not on the platform. The release is the first AMD-attributed per-GPU throughput claim *above* Rubin's audited v6.1 number on DeepSeek-R1, and the bandwidth claim matches the vault's record of Nvidia's own Rubin HBM4 downgrade. That is a real if small erosion of the assumption that Rubin leads on every spec line. Four reasons keep it from changing the NVDA read. (1) The AMD run is unaudited and in Offline mode only. The thesis already notes that "both the ASIC-parity claims and the Rubin curve are vendor / engineering-sample benchmarks", and that the like-for-like test is InferenceX and later MLPerf rounds. (2) Rubin's v6.1 entry was a preview submission. Nvidia's software stack (TensorRT-LLM, Dynamo, NVFP4) usually adds throughput on the same silicon between rounds, so AMD is comparing October software against a September snapshot. (3) The [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]] curve says AMD's lead is widest at low interactivity and narrows as decode latency dominates, and Offline is the point of that curve most favourable to AMD. (4) The NVDA moat claims in §Key Non-consensus Insights (CUDA library inheritance, NVLink any-to-any for dynamic MoE) are not addressed. Read: low-to-moderate signal, a mild headwind on the "Rubin leads every spec" tail. It does not touch the CUDA/platform insights. Watch the next MLPerf round for an AMD-submitted MI455X Server/Interactive DeepSeek-R1 entry.

**[[Theses/AMD - Advanced Micro Devices]] §Outstanding Question 2 (is Helios rack-for-rack competitive with Rubin or one generation behind?)** and **→ LOW leg 1:** both move toward "competitive". The LOW leg is written against *published* MLPerf, though, and this result is not published, so neither the question nor the trigger is resolved. The MI450X SKU also cuts against the clean "more HBM per dollar is a strategic advantage" framing in Insight #5. AMD is now offering *less* HBM per GPU and selling it on opex, which suggests customers or HBM supply (or both) are pushing back on 432GB at current HBM4 prices. **→ HIGH** leg 1 needs MLPerf *Training* and is not touched.

**[[Theses/000660 - SK Hynix]] demand pillar (HBM demand tied to accelerator unit shipments):** a small negative on *content per unit*. Any Helios slot that ships MI450X instead of MI455X carries 33% fewer HBM4 bits. If the 8-Hi inference holds, that is also a lower-value stack mix. It rhymes with the Rubin Ultra 12-Hi → 8-Hi rethink in [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]], a second data point that customers are trimming stack height and capacity when HBM is the scarce, expensive input. Offsets: a cheaper SKU can raise Helios unit volume, and AMD's HBM4 wallet is Samsung-led per [[Research/2026-10-09 - 000660 NVDA - AMD Lisa Su Samsung HBM4 Ask Foundry Leverage - news]], so any SK hynix effect is second-order. Trigger legs are not touched. This is colour for the "no glut through 2029" pricing read, not a thesis change. **DRAM ETF:** same direction, immaterial at this size.

**Low-signal caveat:** this is a company press release built on AMD-run testing and AMD calculations. It confirms priors already in the vault (Rubin's bandwidth cut, Helios's offline strength) more than it adds new independent evidence. The new facts are the MI450X SKU and the specific 21,333 tok/s figure.

## Source Excerpts

> "New AMD testing demonstrates leadership inference performance on MI455X powering AMD Helios delivering 21,333 tokens per second per GPU on DeepSeek-R1 using an MLPerf Inference Offline configuration – resulting in up to 30% higher throughput than the Nvidia Vera Rubin latest published MLPerf offline result."

> "Based on testing conducted by AMD Performance Labs in October 2026, the AMD Instinct™ MI455X GPU achieved DeepSeek-R1 inference throughput of 21,333 tokens per second per GPU on an AMD-tested MLPerf Inference Offline configuration compared to the published MLPerf Inference v6.1 results for Nvidia Vera Rubin NVL72, Closed Division."

> "MI450X offers 288 GB of HBM4 memory per GPU while delivering the same core compute, memory bandwidth and scale-up and scale-out connectivity capabilities as MI455X."

> "For workloads that fit within its memory capacity, MI450X provides another option to meet throughput and response-time targets while optimizing operating expenses."

Also reported by: [HPCwire Off the Wire](https://www.hpcwire.com/off-the-wire/amd-expands-instinct-mi400-gpu-portfolio-for-hpc-and-ai-for-science/) (same release, adds the Dieckmann quote).
