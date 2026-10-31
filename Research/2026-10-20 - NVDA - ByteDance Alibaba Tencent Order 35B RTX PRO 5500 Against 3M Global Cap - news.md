---
date: 2026-10-20
tags: [research, Semiconductors, Compute & AI Compute Accelerators, NVDA, export-controls, huawei-ascend, China]
sector: Semiconductors — Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.tomshardware.com/pc-components/gpus/chinas-tech-giants-drop-usd35-billion-on-export-compliant-nvidia-rtx-pro-5500-workstation-gpu-orders-to-power-ai-ambitions-according-to-reports-bytedance-alibaba-and-tencent-order-3-million-cards-despite-warnings-that-only-10-percent-of-orders-are-fulfillable'
source_type: news
propagated_to: ['NVDA']
---

<!-- vault_filename: 2026-10-20 - NVDA - ByteDance Alibaba Tencent Order 35B RTX PRO 5500 Against 3M Global Cap - news.md -->

# China's Tech Giants Drop $35 Billion on Export-Compliant Nvidia RTX PRO 5500 Orders, but Only 5–10% Are Fulfillable

## Thesis Delta

Consensus has treated Nvidia's China business as a binary on Washington: zero while B300 is banned and H200 is licence-only, upside only if BIS loosens, so the 30 September read on the RTX PRO 5500 ([[Research/2026-09-30 - NVDA - RTX PRO 5500 China Export Prospects - news]]) was framed as an export-permission question. This Reuters exclusive, reported on 20 October, moves the binding constraint from Washington and Beijing to Nvidia's own supply: Chinese orders exceed 6 million cards against a stated ceiling of no more than 3 million RTX PRO 5500s globally in 2027, and partners have been told to expect 5–10% of what they asked for. The non-consensus implication is that the China line for 2027 is now a rationed allocation that Nvidia chooses rather than a demand question, which caps upside (roughly $3–7B of card-level sticker value at the indicated fill rate, not $35B) but also means the downside from Huawei share gains is less acute than the "effectively nothing" framing implies, because the largest Chinese buyers are still queuing for CUDA-compatible inference hardware at about $11,400 a card. Conviction-trigger touch: none; this is commentary only, conviction and status of [[Theses/NVDA - Nvidia]] unchanged.

## Summary

Tom's Hardware (Ben Stockton, 20 October 2026), relaying a Reuters exclusive, reports that ByteDance, Alibaba and Tencent have ordered more than 3 million Nvidia RTX PRO 5500 workstation GPUs with a combined sticker price above $35 billion, at about $11,400 per card according to two people familiar with the matter. The card carries the same CUDA-core count as the flagship RTX 5090 but with 84 GB of GDDR7, which makes it usable for AI work while remaining outside current US export restrictions; it is weaker than the H200 and B300, which are respectively licence-restricted and banned for Chinese buyers. Nvidia has told customers and partners that it cannot guarantee delivery because Chinese demand far exceeds planned production. One source said partners may receive only 5% to 10% of requested quantities; another said Nvidia indicated it could build no more than 3 million RTX PRO 5500 cards worldwide in 2027. Neither Nvidia nor the three Chinese companies confirmed the orders on the record, though an Nvidia spokesperson pointed to "unprecedented growth since 2022" among Chinese workstation-card producers and blamed "outdated" US controls covering half-decade-old gaming products plus China's own import limits.

The full Reuters text (syndicated via the Lexington Herald Leader) carries the facts that are new against the September note. Total orders from all Chinese customers exceed 6 million cards, so the three hyperscalers account for roughly half of the queue. Buyers intend to use the cards primarily for inference, not training. The part is comparable in performance to the RTX 6000D that Nvidia launched in mid-2025 as a compliance SKU, which major Chinese firms then largely declined because they judged it overpriced and expected Washington to allow stronger chips; those expectations have faded as restrictions persisted and compute stayed scarce. The RTX 6000D has since been discontinued and its market price in China has doubled. On supply, two sources attribute the shortfall partly to manufacturing priorities: from 2027 Nvidia is expected to devote much of its TSMC capacity to Rubin. Nvidia has guided early samples for December 2026 with commercial deliveries starting in Q1 2027. A small listed buyer, Shenzhen-listed Tansun Technology, disclosed in an October 13 filing a deal for 20,000 cards from an unnamed counterparty and warned of delay or reduced volumes.

Reuters frames the episode against Jensen Huang's statement that restrictions cut Nvidia's share of China's AI data-centre chip market from near-monopoly to effectively nothing, and notes that Huawei has gained share while Chinese chipmakers still trail US products, partly because tool export controls limit their access to leading-edge manufacturing equipment. BIS, China's MIIT and the three buyers did not comment. ZeroHedge's write-up adds the September context that MIIT had directed ByteDance and Alibaba to report RTX PRO 5500 procurement plans, read at the time as a signal of intended Chinese approval, and that ByteDance alone had been weighing about one million units; it gives the specification as a GB202 Blackwell die with roughly 21,760 CUDA cores, 84 GB GDDR7 ECC and about 1,398 GB/s of bandwidth, and stresses that the $35 billion is requested sticker value, not confirmed revenue. Whether Beijing grants approval for the full scale of imports remains open in all three accounts.

What is genuinely new versus the 30 September note is therefore the quantity, price and fill-rate triplet (3 million-plus cards from three buyers, $11,400, 5–10% fill), the 6 million total China queue, the 3 million global 2027 production ceiling, the Rubin-priority explanation, the December sample and Q1 2027 delivery timetable, and the RTX 6000D price doubling as evidence that the demand reversal is real. The September note's question was whether the card would be allowed to ship; this one says the buyers have committed and the limiting factor is Nvidia's own build plan.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Orders, ByteDance + Alibaba + Tencent | **>3 million** RTX PRO 5500 cards | [2 sources: Reuters via kentucky.com, tomshardware.com] |
| Combined sticker value, three buyers | **>$35 billion** | [2 sources; Reuters two people familiar] |
| Card price | **~$11,400** each | [2 sources; Reuters two people familiar] |
| Total China orders, all customers | **>6 million** cards | [1×: Reuters, two people familiar] |
| Nvidia global 2027 production ceiling | **≤3 million** cards | [1×: Reuters, one person familiar] |
| Indicated fill rate to partners | **5–10%** of requested quantities | [1×: Reuters, one person familiar] |
| Samples / commercial deliveries | Early samples Dec 2026; commercial from Q1 2027 | [1×: Reuters sources] |
| Supply priority | Much of Nvidia's 2027 TSMC capacity to Rubin | [1×: Reuters, two people familiar] |
| RTX 6000D | Discontinued; China market price **~2×** | [1×: Reuters, one person familiar] |
| Tansun Technology filing, Oct 13 | **20,000** cards from unidentified counterparty | [web: Reuters via kentucky.com, citing filing] |
| Card spec | GB202 die, ~21,760 CUDA cores, **84 GB GDDR7 ECC**, ~1,398 GB/s | [web: zerohedge.com; 84 GB also tomshardware.com] |
| ByteDance prior consideration (Sept) | ~1 million units | [1×: zerohedge.com citing Reuters/September reports] |
| Implied value of full 2027 global output | 3M × $11,400 ≈ **$34.2B** sticker | [est.] |
| Implied value of total China queue | 6M × $11,400 ≈ **$68B+** sticker | [est.] |
| Implied deliveries at 5–10% fill of 6M queue | **300k–600k** cards ≈ **$3.4–6.8B** sticker | [est.] |
| Same fill applied to the three buyers only | **150k–300k** cards ≈ **$1.7–3.4B** sticker | [est.] |
| China queue vs global 2027 ceiling | Queue ≈ **2×** total global output | [est.] |
| GDDR7 content at full 3M output | 3M × 84 GB ≈ **252 PB** | [est.] |
| Tansun deal at list | 20,000 × $11,400 ≈ **$0.23B** | [est.] |

Note on the estimates: $11,400 is a card-level price to Chinese buyers; Nvidia's recognised revenue sits at the GPU/board sale to partners and is lower by the channel and board-partner margin, which the sources do not quantify. The 5–10% fill and the 3 million ceiling come from different single sources and are only loosely consistent: 5–10% of 6 million (300k–600k) would leave most of the 3 million global ceiling for non-China workstation demand, or imply the ceiling is a plan not a hard limit.

Vault links: [[Theses/NVDA - Nvidia]] (primary), sector [[Sectors/Compute & AI Compute Accelerators]], prior event note [[Research/2026-09-30 - NVDA - RTX PRO 5500 China Export Prospects - news]], Huawei share context [[Research/2026-09-27 - NVDA 000660 - Bernstein Huawei Ascend 50pct China Share - news]], China compute scarcity priced in rents [[Research/2026-10-17 - NBIS - SMM China H100 Five-Year Closed Lease 82k Yuan H200 Near-Spot 127k - news]] and [[Research/2026-10-10 - NBIS NVDA - SMM China H100 H200 Rents Still Rising - news]]. [[Theses/000660 - SK Hynix]] and [[Sectors/DRAM & HBM Memory]] are weak matches only through GDDR7 content; neither source names a memory supplier.

## Contradiction Check

**Supports, with a reframing, the China leg of** [[Theses/NVDA - Nvidia]] **(export-control risk in Risks / Bear Case).** To the extent the thesis treats China as written out of the data-centre numbers after the curbs (consistent with Huang's "effectively nothing" remark; thesis text not re-read for this draft, so `$sync` should confirm the exact section), this source leaves that baseline intact. It does not reopen data-centre Blackwell to China; what it challenges is the implicit assumption that a compliance SKU earns nothing because Chinese buyers prefer Huawei or wait for looser rules. The RTX 6000D episode was the evidence for that assumption, and Reuters now reports the reverse: the same performance tier is oversubscribed roughly twofold against global output and the discontinued part trades at double its price. Read with the SMM rental notes, Chinese inference compute is scarce enough that buyers will pay about $11,400 for a workstation card, which says CUDA lock-in and inference demand are holding up better in China than the Huawei-share narrative in [[Research/2026-09-27 - NVDA 000660 - Bernstein Huawei Ascend 50pct China Share - news]] implies. That is a qualitative support for ecosystem stickiness, not a revenue upgrade.

**Challenges any reading of the $35B as revenue.** At the indicated 5–10% fill, the China contribution is about $3.4–6.8B of card-level sticker value in 2027 [est.], and Nvidia's share of that is smaller after board-partner margins. The binding variable is Nvidia's choice to prioritise Rubin at TSMC; GB202 runs on a different node from Rubin, so the stated priority may be as much about wafer starts, GDDR7 supply and margin mix as about a physical cap (our inference, not a source claim). If Nvidia raises the ceiling, the China line can move quickly; if it holds, the order book mainly signals pricing power on a rationed SKU. Either way it is an allocation lever Nvidia controls, which argues for treating China as small optionality rather than a bear-case driver.

**Unresolved policy risk in both directions.** Beijing's final approval is not confirmed (MIIT asked for procurement plans in September but has not signed off on the record), and BIS could tighten workstation-class thresholds once a $35B order book is public; Nvidia's spokesperson pre-emptively attacked "outdated" controls covering gaming-class parts, which suggests the company sees that risk. Neither leg touches a pre-registered conviction trigger. Low-signal caveats: all order figures are anonymous single- or two-source claims with no confirmation from Nvidia or the buyers; the 5–10% and 3 million figures come from different people. Next checks: Nvidia's Q3 FY2027 commentary on China workstation demand, any BIS move on the RTX PRO class, December sample shipments, and disclosed delivery volumes from buyers such as Tansun. Action for `$sync`: Log entry on NVDA; Recent Research on Compute & AI Compute Accelerators; no conviction or status change.

## Source Excerpts

> "ByteDance, Alibaba and Tencent have ordered more than 3 million of Nvidia's new RTX PRO 5500 graphics cards with a collective sticker price of over $35 billion, two people familiar with the matter said." (Reuters)

> "One source said Nvidia told partners they might receive only 5% to 10% of the quantities requested. Another said the company had indicated it could produce no more than 3 million RTX PRO 5500 cards globally in 2027. Total orders from customers in China have exceeded 6 million, two of the sources said." (Reuters)

> "Starting in 2027, Nvidia is expected to devote much of its capacity at Taiwan Semiconductor Manufacturing Co to Rubin, its next-generation platform for large-scale data centres, rather than products like the RTX PRO 5500." (Reuters)

> "The RTX 6000D has since been discontinued and its market price in China has doubled, one of the sources said." (Reuters)

> "US firms continue to be restricted by a combination of outdated US export controls, which cover gaming products released nearly a half a decade ago, and China's own limit on US imports." (Nvidia spokesperson, via Reuters)

> "The $35 billion figure represents total requested sticker-price value rather than confirmed revenue." (ZeroHedge)

Also reported by: https://kentucky.com/news/business/article317694741.html (Reuters full text, used for most figures above), https://www.zerohedge.com/ai/chinese-tech-giants-order-35-billion-nvidias-latest-compliant-gpus-except-theres-huge-problem (spec and September MIIT context), https://www.ndtvprofit.com/technology/banned-from-top-ai-chips-china-just-dropped-35-billion-on-this-nvidia-gpu-12210396 (not used for figures in this note).
