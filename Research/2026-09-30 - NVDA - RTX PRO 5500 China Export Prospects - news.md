---
date: 2026-09-30
tags: [research, daily-intel-triage, news, Compute & AI, NVDA]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://asiatimes.com/2026/09/after-trump-xi-summit-nvidia-rtx-pro-5500-gains-export-prospects'
source_type: news
propagated_to: [NVDA]

---

# After Trump-Xi Summit, Nvidia RTX PRO 5500 Gains Export Prospects

## Thesis Delta
Consensus still prices Nvidia's China story as structurally closed — Q3 FY2027 guided with **no China DC compute**, Jensen's GTC "China = zero share" line, and the Bear Case that ~$50B of China export revenue never rematerializes once Huawei Ascend/CANN and Beijing's domestic-preference regime are in place. Asia Times (29–30 Sep 2026), amplifying The Information after the Trump–Xi Washington summit (23–25 Sep), implies a narrower but real counter: Beijing's MIIT is surveying ByteDance / Alibaba / Tencent demand for the **RTX PRO 5500** (inference/workstation SKU just under the export-control red line, full CUDA stack, late-Dec China ship plan ~500k/quarter; ByteDance alone ~1M units contemplated). That does **not** reopen Blackwell training silicon; it does challenge the assumption that CUDA lock-in in China is already permanently lost and that every incremental China compute watt must migrate to Ascend. For [[Theses/NVDA - Nvidia]], the live question shifts from "China revenue is zero forever" toward "can a compliant inference SKU keep the software ecosystem warm while Huawei supply remains short?" — optionality, not a guide rewrite.

## Summary
Asia Times reports that China's Ministry of Industry and Information Technology (MIIT) has asked major domestic tech firms — including ByteDance, Alibaba, and Tencent — to disclose purchase plans for Nvidia's RTX PRO 5500 processors, citing The Information and people familiar with the matter (coverage dated around 29 Sep 2026, following the 23–25 Sep Trump–Xi meetings in Washington where Jensen Huang attended the White House state dinner). ByteDance alone is considering about **one million** RTX PRO 5500 chips; Nvidia plans to start shipping to China in **late December** at roughly **500,000 units per quarter**. The piece frames the ask not as an illegal-purchase crackdown but as groundwork for **conditional approval** — fine-tuned control that fills a near-term compute gap without a hard landing, while keeping grip on which technologies and applications get foreign silicon.

The product is the mechanism. Nvidia launched RTX PRO 5500 on **14 Sep 2026**: a GB202-based workstation card with **21,760 cores** (matching GeForce RTX 5090) and **84 GB** GDDR7 with ECC — essentially a top-tier gaming die with memory pushed far enough to host ~70B-class open-source LLMs (Llama 3.3, Qwen2.5-72B) for **inference** on own servers, but not for training frontier models. That is exactly where Washington's line is drawn in the article's reading: Chinese firms can buy chips powerful enough to *run* large models; Blackwell-class training accelerators stay off-limits. An Nvidia spokesperson told Reuters the company still faces a mash-up of outdated US export controls (covering gaming products nearly half a decade old) and China's own import limits.

The strategic stake is CUDA, not unit ASP alone. Chinese commentators (including a CWW.net.cn columnist on an MIIT-managed telecom platform) argue the RTX PRO 5500 keeps the full CUDA stack, so existing training frameworks, inference engines, and toolchains move across with almost no software rewrite — extending CUDA's life just as local chipmakers try to pull developers onto CANN/Ascend. The same voices warn that a bulk ByteDance-scale order could delay domestic-chip switching plans and create path dependence if foreign compute is treated as more than a transitional supplement. Context for why Beijing might bend: Huawei rotating chairman Eric Xu said at Huawei Connect 2026 (17–19 Sep, Shanghai) that Ascend-based AI equipment production still cannot meet domestic demand and that Huawei will not push overseas at scale near-term; Huawei is leaning on supernodes/clusters and interconnects rather than Nvidia-style single-chip process leadership. The H200 tug-of-war since 2025 sits in the background — Trump allowed approved Chinese sales with a **25%** US cut of proceeds, Beijing blocked then drip-fed imports (ByteDance and Tencent each ~10,000 of ~75,000 licensed by August), and steered the rest toward Ascend.

Seoul Economic Daily (28 Sep, enrichment only) adds commercial and policy color consistent with the Asia Times/Information spine: China price band **¥85,000–90,000** (similar to Huawei Ascend 950PR); customers told to order by **30 Sep** to secure supply; some buyers plan **eight** RTX PRO 5500s per server for limited-scale data-center inference (agents, captions, ads, moderation — not B200/GB200 training); Saxo's Charu Chanana reads the survey as pragmatic recognition that domestic performance/supply/ecosystem gaps remain; industry expectation that Washington may not block because the SKU is not cutting-edge AI silicon — tempered by USTR Jamieson Greer's remark that semiconductors were **not** discussed in the U.S.–China talks and by Trump's harder recent line that China benefits from slowing AI. Primary provenance for this note remains the Asia Times URL; Sedaily figures are tagged as secondary enrichment.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Event window | MIIT demand survey reported Sun after Trump–Xi 23–25 Sep 2026; Asia Times 29–30 Sep | [web: asiatimes.com / The Information] |
| Summit adjacency | Jensen Huang among 134 guests at White House state dinner for Xi | [web: asiatimes.com] |
| Product launch | RTX PRO 5500 launched 14 Sep 2026 | [web: asiatimes.com] |
| Silicon / cores | GB202; 21,760 cores (matches RTX 5090) | [web: asiatimes.com] |
| Memory | 84 GB GDDR7 with ECC (vs RTX 5090 32 GB → ~2.6×) | [web: asiatimes.com] |
| Workload fit | Inference / open-source model serving; not frontier training | [web: asiatimes.com] |
| MIIT ask | ByteDance, Alibaba, Tencent (and peers) to disclose purchase plans / use cases | [web: asiatimes.com / The Information] |
| ByteDance interest | ~1M RTX PRO 5500 units contemplated | [1×: The Information via Asia Times] |
| Nvidia China ship plan | Late Dec start; ~500k units/quarter | [1×: The Information via Asia Times] |
| CUDA claim (CWW columnist) | Full CUDA stack retained; seamless toolchain move | [web: asiatimes.com / CWW.net.cn] |
| Policy read (same) | Survey = conditional-approval groundwork, not illegal-purchase raid | [web: asiatimes.com / CWW.net.cn] |
| H200 US terms | Trump allowed approved China sales; 25% of proceeds cut | [web: asiatimes.com] |
| H200 China delivery gap | ByteDance & Tencent ~10k each by Aug vs ~75k licensed each | [web: asiatimes.com] |
| Domestic steer | Beijing steered firms to Huawei Ascend / SMIC / CANN | [web: asiatimes.com] |
| Huawei supply admit | Eric Xu @ Huawei Connect 2026 (17–19 Sep): production cannot yet meet domestic demand; no large overseas push near-term | [web: asiatimes.com] |
| China ASP (enrichment) | ¥85k–90k; similar to Ascend 950PR | [web: en.sedaily.com] |
| Order deadline (enrichment) | Customers told to order by 30 Sep to secure supply | [1×: The Information via Sedaily] |
| Server config (enrichment) | Some buyers plan 8× RTX PRO 5500 per server for limited-scale AI DC inference | [1×: The Information via Sedaily] |
| US policy uncertainty (enrichment) | USTR Greer: semis not discussed in talks; Trump hard line on China/AI; industry still expects non-block for non-frontier SKU | [web: en.sedaily.com] |
| Prior China share (enrichment) | Huang: China high-performance AI chip share 95% → 0 under controls | [web: en.sedaily.com] |
| NVDA Q3 guide backdrop | $108.0B ±2% with **no China DC compute** in outlook | [thesis / IR via vault] |

## Contradiction Check
**Partially challenges** [[Theses/NVDA - Nvidia]] **Bear Case** ("China export revenue never materializes despite policy relaxation") and **Risk #5 / Outstanding Question** on whether the China export framework is a resolved write-off vs an evolving vulnerability: an MIIT-orchestrated demand survey for a CUDA-full, export-compliant inference SKU — with ByteDance-scale interest and a late-Dec / ~500k-per-quarter ship plan — is incremental evidence that Beijing may reopen a **bounded** Nvidia channel when Huawei cannot fill the gap, rather than permanently zeroing merchant CUDA in China. **Supports** Key Non-consensus **CUDA architectural moat** (general-purpose stack lock-in): CWW's "full CUDA / seamless toolchain" framing is exactly the path-dependence the thesis argues Ascend/CANN must overcome; a million-unit ByteDance print would be a living delay to domestic switching. **Does not** reopen Blackwell training exports, rewrite Q3's "no China DC compute" guide, or prove US approval — Sedaily's Greer/Trump hard-line color keeps Washington as a second gate. **Does not falsify** the Ascend supply ramp or ByteDance's prior $5.6B domestic-order signal already in the thesis. [[Theses/NVDA - Nvidia]] still has **no `## Conviction Triggers`** section to fire. Honest read: medium-signal policy/product optionality on China inference CUDA, not a conviction or status event. No conviction or status change.

## Source Excerpts
> "China's Ministry of Industry and Information Technology (MIIT) has asked major domestic companies, including ByteDance, Alibaba and Tencent, to disclose their plans to purchase Nvidia's RTX PRO 5500 processors, The Information reported on Sunday." [web: asiatimes.com]

> "ByteDance alone is considering buying about one million RTX PRO 5500 chips. Nvidia plans to start shipping the chips to China in late December at roughly 500,000 units per quarter." [web: asiatimes.com / The Information]

> "The RTX PRO 5500 is essentially a top-tier gaming card with its memory pushed to the extreme, allowing a company to run open-source AI models on its own servers for inference, but not for training new models." [web: asiatimes.com]

> "The RTX PRO 5500 retains the full CUDA software stack. For Chinese developers, this means existing training frameworks, inference engines and toolchains can be moved across almost seamlessly without adapting the underlying software." — CWW.net.cn columnist [web: asiatimes.com]

> "Officials asked potential buyers directly how many chips they wanted and what they would use them for. This is not a regulator scrutinizing illegal purchases but groundwork for a conditional approval." — CWW.net.cn [web: asiatimes.com]

> "By August, ByteDance and Tencent had each received about 10,000 units, far short of the 75,000 each was licensed to buy." [web: asiatimes.com]

> "Huawei's rotating chairman Eric Xu told the media during the Huawei Connect 2026 conference… that the company's production of AI computing equipment could not yet meet domestic demand." [web: asiatimes.com]

> "What makes the RTX PRO 5500 so special is its 84 gigabytes (GB) of GDDR7 graphics memory with error-correcting code (ECC)… The consumer flagship RTX 5090 has only 32GB, so this is 2.6 times as much." — "Sophisticated Digital" [web: asiatimes.com]

Also reported by: [Seoul Economic Daily](https://en.sedaily.com/international/2026/09/28/china-weighs-approving-nvidia-chip-purchases-as-huawei) — China ASP ¥85k–90k; Sept 30 order deadline; 8-GPU server configs; USTR Greer semis-not-discussed caveat (enrichment only; `source:` remains Asia Times).
