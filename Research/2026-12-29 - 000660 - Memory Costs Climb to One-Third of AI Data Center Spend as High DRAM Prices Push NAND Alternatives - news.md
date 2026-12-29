---
date: 2026-12-29
tags: [research, semiconductors, memory, DRAM, NAND, HBM, 000660]
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://finance.biggo.com/news/5501909f-a987-4422-a0a7-0ad5ab20511d'
source_type: news
propagated_to: ['000660', '285A', ANT, MU, NBIS, NVDA, SNDK]
---

# Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives

*BigGo Finance, published 28 December 2026 at 22:25 AEDT. The Daily Intel brief linked it through a Google News redirect, resolved here to the BigGo Finance page. Held exposure: [[Theses/000660 - SK Hynix]] (Full 25%+ in [[Live Portfolio]]). Secondary read-through to the buyers of memory: [[Theses/ANT - Anthropic]] and [[Theses/NBIS - Nebius Group]].*

## Thesis Delta

Consensus in the first half of 2026, as described by BigGo, assumes that wafer starts at Samsung, SK Hynix and Micron determine memory prices → this source implies that inference buyers now also influence those prices by redesigning software to hold cold data on NAND, while HBM consumption of wafers keeps DRAM expensive. For [[Theses/000660 - SK Hynix]], that pairing preserves near-term DRAM pricing power but shifts incremental capacity growth toward a less concentrated NAND market, so rising bit shipments may overstate the durability of profit per system.

**Conviction-trigger touches (flag only):** no registered HIGH, LOW or CLOSE condition is met, and none is proposed for action; the HIGH condition is touched only peripherally because the article reports 8-layer HBM4E mass production without any qualification or Nvidia allocation data (see Contradiction Check). No conviction or status change is proposed.

**Mental-model triggers (hypotheses):** [[Generalist - Overview]] [G-14] Jevons paradox — cheaper SSD storage may lengthen contexts and restore memory demand; [G-6] pricing power — DRAM remains far more concentrated than NAND. [[Industry - Semiconductors]] #7 unit versus price growth — NAND is forecast to move from price increases to volume growth; #8 architecture transitions — inference memory is splitting between a hot DRAM/HBM tier and a colder flash tier.

## Summary

BigGo argues that AI inference has made memory roughly a third of the cost of an AI data center, and that buyers are responding by using NAND flash for data that previously sat in DRAM or HBM. The article covers price movements through 2026, the technical designs released or announced during the year, and the different competitive structures of DRAM and NAND. Its 2027 outlook is that DRAM price increases will narrow and then settle at a high level, whereas NAND will earn its growth from shipments rather than from further price rises.

On demand, each newly generated token needs the key-value (KV) cache, the stored attention data from earlier in the conversation. Keeping this cache avoids recomputing it, but its size grows with context length and with the number of simultaneous sessions. Agent workloads make both worse: a task can last tens of minutes, pausing for tool calls, and context has expanded from thousands of tokens toward hundreds of thousands or millions. After an 80GB H100 loads model weights, only a few long sessions can exhaust the HBM left for the cache. The excess context is then either spilled into server main memory or discarded and recalculated, which is why inference draws on server DRAM as well as HBM.

Supply tightens conventional DRAM further. HBM and DDR5 use the same front-end DRAM wafer process and differ mainly in die size and in stacking and packaging. The extra data paths, through-silicon via areas and power delivery in HBM consume die area, and stacking layers reduces yield, so a wafer moved to HBM yields far fewer bits, and that penalty grows with successive generations.

The substitution began with model developers, who pay for memory directly, and is spreading to chipmakers and driver stacks that could make SSDs a general inference tier. BigGo does not expect this to break DRAM prices. First, the SSD layer is added on top of the existing memory layer and only reduces how much of that memory is used. Second, lower storage costs encourage vendors to run more inference and longer contexts, so total token growth can absorb the memory saved per token. The closing view is that DRAM will keep its high prices for hot data while NAND takes the additional capacity that used to require memory.

## Framework / Mental Model

The article describes an emerging inference memory hierarchy, which can be applied to any inference deployment by asking where each class of data sits:

- **HBM (hot tier):** holds model weights and the most frequently used data. In the most aggressive designs it retains only indexes and hot cache entries.
- **Server DRAM / host memory:** previously received context that overflowed HBM. Several new designs bypass it, transferring data directly between accelerators and SSDs or moving cold pages out of it.
- **NVMe SSD (capacity tier):** stores full historical KV cache or inactive pages, locally or in remote pools, and returns data through prefetching before it is needed.
- **High-bandwidth flash (HBF):** a flash product intended to operate beside HBM, with HBM supplying bandwidth and HBF supplying additional capacity.
- **Discard and recompute:** the alternative to storing overflow, retained as the baseline in vendor performance tests.

To apply it, identify which data each tier holds, who does the prefetching (model-specific software, a separate memory-management layer, or a GPU driver), and whether the original DRAM allocation actually shrinks or merely stops growing as fast.

## Evidence

Figures are from BigGo Finance unless noted. The article does not link to the underlying reports.

| Item | Figure | Provenance |
|---|---|---|
| General-purpose DRAM contract prices, quarter on quarter, 2026 | Q1 +93% to +98% (record); Q2 +58% to +63%; Q3 +13% to +18% | [1×: finance.biggo.com] |
| DDR4 8Gb average contract price | $1.65 in April 2025; $27.50 in October 2026; article states roughly 9.5-fold | [1×: finance.biggo.com] |
| DDR4 8Gb increase calculated from the two quoted prices | 16.7x; inconsistent with the stated 9.5-fold | [est.: 27.50 / 1.65] |
| DDR5 16Gb chip price | $8.70 in October 2025; $48 in September 2026 | [1×: finance.biggo.com] |
| Memory share of total AI data center costs | One-third | [1×: finance.biggo.com] |
| Agent context length | From a few thousand tokens to hundreds of thousands or millions | [1×: finance.biggo.com] |
| HBM3E wafer area versus DDR5, equal capacity | Roughly 3x, rising with each generation | [1×: finance.biggo.com] |
| HBM share of DRAM wafer starts at the three largest makers, 2025 / 2026 / 2027 | 18% / 22% / about 30% | [1×: TrendForce via finance.biggo.com] |
| HBM share of DRAM bit supply, 2025 / 2026 / 2027 | 8% / 9% / about 13% | [1×: TrendForce via finance.biggo.com] |
| MiniMax MFlashKV, 7 December 2026 | Open-sourced under MIT licence with a technical report, accompanying the M4 model; bypasses CPU and host memory | [1×: finance.biggo.com] |
| MiniMax M4 architecture | 68 attention layers; MSA2 sparse attention separates hot and cold KV; full history in local or remote NVMe pools; blocks chosen two layers ahead and prefetched asynchronously in 4KiB units | [1×: finance.biggo.com] |
| MiniMax test results | SSD design matched all-VRAM performance, including time per output token; all-Chinese-made SSD configuration cuts costs by about 99.4% | [1×: MiniMax via finance.biggo.com] |
| Google Gemini API cache upgrade, announced by Patrick Loeber | Cache hit rates up more than 10% in several scenarios; global miss rate roughly halved from 29 November | [1×: Google via finance.biggo.com] |
| Gemini 4 persistent implicit caching | Encrypted SSD; evicted prefixes kept up to 12 hours at no extra storage charge; later hits retain up to 95% cache input discount | [1×: Google via finance.biggo.com] |
| AMD acquisition of MEXT | Announced 15 June 2026; value undisclosed; moves cold pages from DRAM to NAND and prefetches predicted pages | [1×: finance.biggo.com] |
| Nvidia SCADA collaboration with Kioxia | 2 trillion-vector database on one GB200 NVL72 rack with 144 Kioxia XD8 7.68TB E1.S NVMe SSDs; potential for petabyte-scale GPU-accessible storage | [1×: finance.biggo.com] |
| Raw SSD capacity in that rack | About 1.1 PB | [est.: 144 × 7.68TB] |
| Iluvatar CoreX NVMe direct-pass, 8 December 2026 | ixfile driver; direct VRAM–NVMe transfers; integrated with vLLM and LMCache; aimed at large-block KV reuse in prefill | [1×: finance.biggo.com] |
| Iluvatar CoreX official tests | With NVMe cache expanded to 200GiB, KV hit rate 61.9% → 84.1%; throughput 2.1x | [1×: Iluvatar CoreX via finance.biggo.com] |
| Iluvatar CoreX time to first token, 200,000-token input | 184.9 seconds without cache → 8.676 seconds on a cache hit; maximum 21.31x speedup | [1×: Iluvatar CoreX via finance.biggo.com] |
| HBF standard | First specification launched by SanDisk and SK Hynix in June 2026; some unnamed analysts think its market could exceed HBM | [1×: finance.biggo.com] |
| Q3 2026 global DRAM share, including HBM | Samsung 38%; SK Hynix 29%; Micron 21%; combined 88%; CXMT about 9% | [1×: Counterpoint via finance.biggo.com] |
| Q3 2026 global NAND revenue share | Samsung 28%; SK Hynix including Solidigm 19%; Kioxia 15%; Micron 14%; YMTC 13% | [1×: Counterpoint via finance.biggo.com] |
| NAND market structure | Six or seven competitors; leader below 30% | [1×: finance.biggo.com] |
| YMTC Q2 2026 NAND bit shipments | Third globally at 14%, ahead of Micron and Kioxia | [1×: finance.biggo.com] |
| Micron Singapore NAND plant | Ground broken January 2026; about $24 billion over ten years; wafer output expected H2 2028 | [1×: finance.biggo.com] |
| Kioxia and SanDisk Japan investment | Announced August 2026; more than $31 billion through 2032; Kitakami Fab3 production targeted for fiscal 2029 | [1×: finance.biggo.com] |
| SK Hynix M17, Cheongju | Groundbreaking scheduled 2027; production H1 2029 | [1×: finance.biggo.com] |
| Near-term NAND demand and supply pressures | Tighter US export controls reduced server and enterprise SSD buying by some Chinese cloud providers; higher end-product prices weigh on phone and PC shipments; suppliers expanding and YMTC ramping | [1×: finance.biggo.com] |
| SK Hynix HBM4E, 27 December 2026 | Seventh-generation HBM; 8-layer product developed and in mass production ahead of schedule | [1×: SK Hynix via finance.biggo.com] |
| HBM4E demand mix | 12-layer 48GB samples supplied in June; recent customer demand concentrated on 8-layer 32GB products | [1×: finance.biggo.com] |
| SK Hynix October earnings briefing | HBM orders more than twice available supply; some customers considering fewer stacked layers to fit more accelerators within limited memory | [1×: SK Hynix via finance.biggo.com] |
| Nvidia share of global HBM demand, 2025 / 2026 / 2027 | 71% / 57% / 43%, as AMD grows and Google, Amazon and others develop their own chips faster | [1×: Omdia via finance.biggo.com] |
| Q3 2026 global HBM revenue share | SK Hynix 44%; Samsung 35%; Micron 21%; SK Hynix lead over Samsung down from 33 percentage points a year earlier to 9 | [1×: finance.biggo.com] |
| 2027 HBM shipment share forecast | Samsung 40%; SK Hynix 37%; Micron 23% | [1×: Counterpoint via finance.biggo.com] |
| HBM revenue share, 2026 to 2027 forecast | Samsung 34% → 40%; SK Hynix 45% → 32%; attributed partly to slightly lower SK Hynix HBM4 quotes under its long-term Nvidia relationship | [1×: TrendForce via finance.biggo.com] |
| 2027 global HBM market | About $200 billion, nearly three times 2026 | [1×: Micron via finance.biggo.com] |

## What is new versus prior vault coverage

- **New detail on SSD-based inference.** The vault already covers AMD's MEXT approach in [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]]. This article adds the technical description of MiniMax's open-source MFlashKV, Google making persistent SSD caching a default Gemini API behaviour, and Iluvatar CoreX connecting GPU memory directly to NVMe drives. Together these show the same substitution happening at model developers and at Chinese and Western accelerator vendors.
- **Mostly repeated HBM data.** The HBM4E start is covered in [[Research/2026-12-28 - 000660 - SK hynix HBM4E 8-Hi mass production starts early - news]]. The share forecasts repeat [[Research/2026-12-22 - 000660 MU - Samsung to Overtake SK Hynix with 40 Percent HBM Shipment Share - news]] and [[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]], so they should not be counted as independent confirmation.

## Analysis: implications for SK Hynix and memory buyers

*This section is my analysis, not a claim made by the source.*

SK Hynix sells on both sides of this migration. It has 29% of DRAM and, with Solidigm, 19% of NAND revenue, so some of the bytes moved from DRAM to SSD remain SK Hynix sales. Its share is smaller in NAND, and NAND suppliers have stronger reasons to expand. Kioxia and SanDisk ([[Theses/285A - Kioxia]], [[Theses/SNDK - SanDisk]]) have no DRAM or HBM business competing for their capital, and YMTC can raise output from existing fabs by adding layers and using wafer bonding. That makes NAND the weaker place to recover revenue lost in DRAM ([[Sectors/NAND Memory & Storage]], [[Sectors/DRAM & HBM Memory]]).

The new overseas fabs arrive late, between the second half of 2028 and 2029. The nearer-term NAND supply concern in the article is therefore existing suppliers' expansion, YMTC's ramp and weaker Chinese and consumer demand, rather than those new plants.

MiniMax's open licensing matters because it lowers the engineering cost for other developers to copy the design. Google's implementation also changes the incentive for application developers: retaining evicted context for twelve hours without a storage fee makes reuse cheaper. The reported 99.4% cost reduction and the Iluvatar benchmarks come from the companies themselves, and the article does not define the cost baseline for MiniMax's figure. I would not extrapolate that percentage to total data center spending.

For customers, cheaper tiering reduces inference costs at the margin. The article names neither Anthropic nor Nebius; the read-through is indirect. [[Theses/ANT - Anthropic]] is a model developer facing the same long-context and agent workloads, and [[Theses/NBIS - Nebius Group]] buys the systems whose costs are rising. Both would benefit from storing less context in expensive memory, to the extent their own serving stacks adopt similar methods.

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #1 and #4:** supported. The thesis says an existing customer can stop buying incremental server modules without breaking a contract, and that moving inference data to cheaper storage can leave SK Hynix with both DRAM and NAND orders but less gross profit. MiniMax and Google now provide concrete deployment evidence for that substitution. The article gives no data on contract volumes or on SK Hynix's spend per deployed system.
- **§Key Non-consensus Insights #2:** supported by the wafer data. HBM is projected to take about 30% of wafers but only about 13% of bits in 2027, which keeps conventional DRAM tight and supports the focus on ordinary server pricing.
- **§Bear Case and §Risks, "Capacity and efficiency compound":** the customer preference for 8-layer 32GB HBM4E, together with SSD offloading, is evidence for the bear mechanism in which buyers reduce memory per accelerator and put colder data on flash. The thesis distinguishes an adverse case, where lower memory per accelerator lets customers defer servers, from a profitable shift toward bandwidth. This source does not settle which applies.
- **Evidence against this source's DRAM forecast:** the article expects a high DRAM price plateau with no end in sight. Earlier vault notes record [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]] and [[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]]. Spot prices differ from contracts, but these readings weaken the claim that tiering cannot push DRAM prices down. See also [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]].
- **§Risks, "Samsung HBM shipment-share lead forecast for 2027":** consistent with what is already recorded. SK Hynix's early HBM4E production does not offset the forecast loss of share. A shrinking Nvidia share of HBM demand also means SK Hynix needs relationships beyond its long-standing [[Theses/NVDA - Nvidia]] supply arrangement; direct competitors are [[Theses/MU - Micron Technology]] and Samsung.
- **§Bull Case:** the bull valuation assigns no separate value to HBF. The HBF standard offers some offsetting upside, but the article cites only unnamed analysts and no shipments.
- **§Conviction Triggers:** the LOW test requires Samsung HBM4 above 35% of Nvidia Rubin allocation plus a realised HBM price decline; the article reports global shares only. The HIGH test requires specific Nvidia allocation, sole-source qualification, hybrid-bonding and EMC conditions, none of which appear here. No CLOSE evidence is presented.
- **Disconfirming check:** if cloud customers that adopt SSD caching continue to buy incremental server DRAM at unchanged prices, and Solidigm bit growth comes without lower NAND contract prices, the substitution would be additive rather than margin-dilutive.

## Source caveats

- The quoted DDR4 8Gb prices imply a 16.7-fold increase, while the text calls it roughly 9.5-fold. Preserve the two endpoint prices separately from that multiplier.
- YMTC is described as third globally in bit shipments in Q2 2026, but ranks fifth in the Q3 2026 NAND revenue table. The periods and measures differ, so these are not necessarily contradictory.
- The 2027 HBM forecasts use different measures: Counterpoint forecasts shipments and TrendForce forecasts revenue.
- The one-third memory-cost figure is given without a named underlying source.

## Source Excerpts

> "When a wafer is diverted to HBM, the memory capacity it produces is only about one-third that of DDR5, and ordinary memory supply is squeezed out as a result."

> "The NAND story needs to be rewritten from "price increases" to "volume growth""

> "in the second half, inference architectures have grown their own memory tiering, with DRAM defending high prices for hot data and NAND capturing incremental capacity that once belonged only to memory."
