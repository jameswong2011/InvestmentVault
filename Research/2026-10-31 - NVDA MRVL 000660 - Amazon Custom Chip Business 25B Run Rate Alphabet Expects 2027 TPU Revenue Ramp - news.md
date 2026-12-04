---
date: 2026-10-31
tags: [research, daily-intel-triage, Semiconductors, AI Accelerators, NVDA, MRVL, '000660', AMZN, GOOGL, Trainium, Graviton, TPU, custom-silicon, HBM]
sector: Custom Silicon & Networking Semiconductors
ticker: NVDA
source: 'https://tokenpost.com/news/business/45482'
source_type: news
secondary_source: 'https://www.aboutamazon.com/news/company-news/amazon-custom-chips-demand-q3-2026-earnings'
propagated_to: ['NVDA', 'MRVL', '000660']
---

<!-- vault_filename: 2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news.md -->

# Amazon Reaches $25 Billion Chip Run Rate as Alphabet Expects a 2027 TPU Revenue Ramp

## Thesis Delta

Consensus treats hyperscaler custom silicon as an internal cost lever that slowly erodes [[Theses/NVDA - Nvidia]] share inside each cloud. This source implies something different and more specific: the two largest in-house accelerator programmes are turning into **merchant chip businesses**, with Trainium sold outside AWS from **late 2027** and Alphabet guiding a meaningful **TPU revenue ramp in 2027** from roughly 100 customers. That makes 2027–28 the first period where Nvidia faces custom silicon competing for *third-party* demand, not just hyperscaler wallet share. Both companies still rely heavily on Nvidia GPUs today, so this is a slope change for the out-years, not a near-term share loss. For [[Theses/MRVL - Marvell Technology]] it validates the custom-ASIC TAM but does not say who captures it. Neither source names a design partner, and the TPU franchise is generally associated with other ASIC houses [est.; not in source], so the read for MRVL is "TAM up, share unproven". For [[Theses/000660 - SK Hynix]] it is incremental support: a broader accelerator base beyond Nvidia widens HBM demand. Conviction-trigger touch: none confirmed for NVDA, MRVL or 000660. This is flag-only and no conviction or status changes. Mental-model trigger (hypothesis for `/sync`): platform vs. merchant transition, where a captive supplier starts selling to the open market and competes with its own vendor.

## Summary

TokenPost (John Kim, published 31 October 2026, 8:11 AM EDT) reported on Amazon's and Alphabet's third-quarter disclosures. Amazon said the annualised revenue pace of its custom-chip business has reached **$25 billion**, with chip-related revenue growing at a triple-digit percentage rate year over year. Commitments for Graviton (general-purpose CPU) and Trainium (AI accelerator) each rose more than 20-fold, and Amazon plans to offer Trainium to customers outside its own operations. Alphabet described strong demand for its Tensor Processing Units from nearly 100 customers, announced partnerships with Oracle and Crux AI, and said it expects TPU revenue to ramp meaningfully in 2027.

The article's central frame is a trade-off both companies face. Selling chips directly brings revenue earlier. Using them in cloud services can produce more revenue and free cash flow over a five- to six-year life. Amazon says its approach to balancing those options differs from Alphabet's. The article closes by noting that both companies still rely heavily on Nvidia GPUs while they build their own chip businesses.

Amazon's own Q3 earnings-call excerpt, published on aboutamazon.com and used here as the secondary source, adds the operating detail. CEO Andy Jassy said the chips business grows triple digits and that Graviton and Trainium revenue commitments each rose more than 20x year over year. He said AI is a tailwind for Graviton because post-training, reinforcement learning and agent tool use run mostly on CPUs rather than accelerators, and he claimed 30–40% better price-performance than alternatives. Customers using Amazon custom silicon saved more than $2 billion in Q3 alone. Amazon open-sourced TorchNeuron so existing PyTorch code runs on Trainium without rewrites. Demand for older generations is holding: after Graviton5 launched, backlog for prior-generation Graviton instances more than doubled quarter over quarter, and short-term capacity for prior-generation Trainium instances sells at a premium to 1H. Jassy put a date on external Trainium sales, **late 2027**. AWS grew 39.3% year over year, its sixth straight quarter of acceleration, and inference is already well over half of AWS AI revenue.

The mechanism for the book has three parts. First, merchant Trainium and TPU revenue in 2027 adds a second and third accelerator supply line to the open market. Second, TorchNeuron targets Nvidia's software moat directly by removing PyTorch porting cost. Third, every incremental accelerator, GPU or ASIC, consumes HBM. The source gives no unit volumes, no HBM content and no foundry or packaging detail, so the magnitude for each name is unquantified.

## Evidence

| Item | Figure / fact | Provenance |
|---|---|---|
| Amazon custom-chip annualised revenue run rate | **$25B** | [1×: tokenpost.com] |
| Amazon chip revenue growth | triple-digit % YoY | [2 sources: tokenpost.com, aboutamazon.com] |
| Graviton and Trainium revenue commitments | each >20x YoY | [2 sources] |
| Customer savings from custom silicon | >$2B in Q3 | [1×: aboutamazon.com] |
| Graviton price-performance claim | up to 30–40% better than alternatives | [1×: aboutamazon.com, company claim] |
| Prior-gen Graviton backlog after Graviton5 | more than doubled QoQ | [1×: aboutamazon.com] |
| Prior-gen Trainium short-term capacity | sells at a premium vs 1H 2026 | [1×: aboutamazon.com] |
| External Trainium sales | late 2027 | [1×: aboutamazon.com; tokenpost.com gives no date] |
| AWS growth | 39.3% YoY, sixth straight quarter of acceleration | [1×: aboutamazon.com] |
| Inference share of AWS AI revenue | well over half | [1×: aboutamazon.com] |
| Alphabet TPU customers | nearly 100 | [1×: tokenpost.com] |
| Alphabet TPU partnerships | Oracle, Crux AI | [1×: tokenpost.com] |
| Alphabet TPU revenue | meaningful ramp expected in 2027 | [1×: tokenpost.com] |
| Internal-use economics | revenue and FCF over a 5–6 year chip life vs upfront sale | [1×: tokenpost.com] |
| Nvidia dependence | both still rely heavily on Nvidia GPUs | [1×: tokenpost.com] |

## Contradiction Check

**[[Theses/NVDA - Nvidia]] (custom-silicon risk).** This challenges the assumption that custom ASICs stay captive to their own clouds. The new fact is a date: merchant Trainium in late 2027 and a TPU revenue ramp in 2027. Until then, both companies are still large Nvidia buyers, so the near-term demand leg is unchanged. The risk is a 2027–28 pricing and share question in the third-party market, plus TorchNeuron eroding CUDA lock-in at the margin. No magnitude is given, so no trigger fires. Log it as an out-year risk to watch.

**[[Theses/MRVL - Marvell Technology]] (custom ASIC growth).** This supports the TAM leg, since hyperscaler ASIC demand is clearly compounding. It is silent on the share leg. Neither source names Marvell or any design partner, so it does not confirm MRVL content in current or next-gen Trainium. If the thesis assumes AWS programme continuity, this note does not test it. Honest read: low-signal for MRVL specifically.

**[[Theses/000660 - SK Hynix]] (HBM demand breadth).** This supports the view that HBM demand does not depend on Nvidia alone. More accelerator programmes reaching merchant scale in 2027 widen the customer base. The source carries no HBM supplier, content or volume data, so it is directional support only and no trigger is touched.

## Source Excerpts

> "Selling chips directly can bring revenue earlier; using them in cloud services can produce more revenue and free cash flow across a five- to six-year period." — TokenPost

> "With Trainium demand so strong, customers continue encouraging us to make it available outside of AWS. We intend to do so late in 2027." — Andy Jassy, Q3 call, via aboutamazon.com

> "Customers using our custom silicon saved more than $2 billion in Q3 alone, and we just open-sourced TorchNeuron so developers can run existing PyTorch code (which most already use) on Trainium without rewriting a thing." — Andy Jassy, via aboutamazon.com
