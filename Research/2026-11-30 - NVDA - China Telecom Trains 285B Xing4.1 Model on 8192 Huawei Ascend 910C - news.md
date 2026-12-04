---
date: 2026-11-30
tags: [research, daily-intel-triage, Compute & AI Compute Accelerators, NVDA, Huawei, Ascend, China Telecom, TeleAI, export controls, China substitution]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://chipdispatch.com/articles/china-telecom-says-285b-xing-model-trained-on-8-192-huawei-chips'
source_type: news
propagated_to: ['NVDA']
---

<!-- vault_filename: 2026-11-30 - NVDA - China Telecom Trains 285B Xing4.1 Model on 8192 Huawei Ascend 910C - news.md -->

# China Telecom Says 285B Xing Model Trained on 8,192 Huawei Chips

## Thesis Delta

Consensus, and our own [[Theses/NVDA - Nvidia]] Risks #5 log, has treated Ascend as an inference substitute while frontier-ish training in China stayed 'Nvidia-leaning' (the September DeepSeek cluster read, [[Research/2026-09-05 - NVDA - DeepSeek Plans 160k Huawei Ascend Cluster - news]]) and the DeepSeek V5 Ascend pre-train as a plan rather than proof ([[Research/2026-11-05 - NVDA - DeepSeek V5 Pre-Train 160K Huawei Ascend 950DT - news]]); China Telecom's claim that it pretrained a 285B-total / 17B-active MoE end to end on 8,192 Ascend 910C cards, with no Nvidia hardware in the reported run and with weights released on 23 November under Apache 2.0, is the first completed, published (arXiv technical report plus open weights) mid-scale MoE training run on a domestic stack that we have in the vault, so the 'training still needs CUDA' branch of the China buffer is weaker than priced. The transmission to Nvidia revenue is close to nil, because Q4 guidance already carries zero China data-centre compute ([[Research/2026-11-19 - NVDA - Nvidia Halts China AI Chip Shipments Despite US Approval Excludes Sales From Outlook - news]]), thus the delta bears on the Outstanding Question 'is the China export framework a resolved risk or an evolving vulnerability' and on the size of any China re-opening option, not on the FY28 base; the thesis carries no pre-registered `## Conviction Triggers` section, so no trigger is touched, flag only, conviction and status unchanged.

## Summary

Chip Dispatch (Rebecca Stone, published 29 Nov 2026 13:27 UTC, 30 Nov 00:27 AEDT), rewriting an MLQ.ai report, says China Telecom Artificial Intelligence Technology (Beijing) Co. trained Xing4.1-Preview, a sparse mixture-of-experts model with 285 billion total and about 17 billion active parameters per token and a native 1-million-token context, on 8,192 Huawei Ascend 910C accelerators drawn from a large production cluster, using MindSpore and MindSpore HyperParallel; Xing is the new name for the TeleChat series, and the weights were released on 23 November through Hugging Face, ModelScope and the TeleAI Open Platform. The article's mechanism is that the architecture was designed around the 910C 'rather than simply porting an existing model onto the hardware': the 45-layer model pairs multi-head latent attention with DeepSeek Sparse Attention, and the team rejected hybrid linear attention because it needs strong vector performance that the current 910C software stack handles poorly, while a 'wide-and-shallow' layout was chosen to keep the chip's matrix units busy, which is an explicit admission that the Ascend software stack still constrains model design even as it now completes a training run of this size.

The second half covers benchmarks and the training stack. Every Xing score is a company-run evaluation, rival figures come partly from rival reports or the Artificial Analysis leaderboard, and harnesses differ (Xing ran Terminal-Bench 2.1 under terminus-2 while comparison models ran in Claude Code), so the table below is not apples to apples; on that basis Xing trails DeepSeek-V4.1-Flash on every listed benchmark and sits roughly level with GLM-5.3-Flash, while beating the older DeepSeek-V4-Flash-0731 on SWE-Bench Pro V2 and AutomationBench. The technical report, 'TeleChat to Xing4', posted on arXiv on 17 November and revised 23 November, credits the Xingchen AGI Lab and more than 100 authors, describes the TeleGym agent RL platform, claims prefill and decoding speedups and a training-throughput gain from dropping pipeline parallelism, and says a trillion-parameter model is already in training. The piece closes by framing the release against US export curbs and MLQ.ai's separate report on DeepSeek Ascend 950 kernels, and concedes that no third-party evaluation has been published.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Training hardware | 8,192 Huawei Ascend 910C, no Nvidia hardware in reported run | [1×: web: chipdispatch.com via mlq.ai, TeleAI report] |
| Training software | MindSpore + MindSpore HyperParallel; production cluster | [1×: web: chipdispatch.com, arXiv report] |
| Model size | 285B total, ~17B active per token, sparse MoE, 45 layers | [1×: web: chipdispatch.com, model card] |
| Context | 1M tokens native | [1×: web: chipdispatch.com, model card] |
| Attention | MLA + DeepSeek Sparse Attention; hybrid linear attention rejected (weak 910C vector stack) | [1×: web: chipdispatch.com, GitHub page] |
| Serving footprint | BF16 weights on ~8 × 80 GB GPUs; vLLM-Ascend deployment documented | [1×: web: chipdispatch.com, model card] |
| Release | 23 Nov 2026, Apache 2.0, Hugging Face / ModelScope / TeleAI | [1×: web: chipdispatch.com, GitHub page] |
| Prefill throughput | up to 4.68× vs MLA-only baseline | [1×: web: chipdispatch.com, arXiv report] |
| Decode speed-up | 2.67–3.77× via speculative decoding | [1×: web: chipdispatch.com, arXiv report] |
| Training throughput | +16.1% from removing pipeline parallelism | [1×: web: chipdispatch.com, arXiv report] |
| Next model | trillion-parameter model in training | [1×: web: chipdispatch.com, arXiv report] |
| Prior open model | Xing4.0-29B-A4B, September 2026 | [1×: web: chipdispatch.com] |

Company-run benchmarks (Xing self-evaluated; rival scores partly from rival reports / Artificial Analysis; harnesses differ) [1×: web: chipdispatch.com, model card]:

| Benchmark | Xing4.1-Preview | DeepSeek-V4.1-Flash | GLM-5.3-Flash | GLM-5.3 | Provenance |
|---|---|---|---|---|---|
| SWE-Bench Pro V2 (Hard51) | 74.5 | 88.2 | 72.7 | 84.3 | [1×: web: chipdispatch.com, model card] |
| Terminal-Bench 2.1 | 80.8 | 87.6 | 84.3 | 88.2 | [1×: web: chipdispatch.com, model card] |
| GPQA Diamond | 89.34 | 93.91 | 88.8 | 91.88 | [1×: web: chipdispatch.com, model card] |
| AIME 2026 | 92 | 100 | 88 | 89.3 | [1×: web: chipdispatch.com, model card] |
| AutomationBench | 52.3 | 60.5 | 48.8 | 53.33 | [1×: web: chipdispatch.com, model card] |

Versus DeepSeek-V4-Flash-0731: SWE-Bench Pro V2 74.5 vs 60.8, AutomationBench 52.3 vs 38.8 (Xing ahead); AIME 2026 92 vs 98.5, Agent's Last Exam 20.2 vs 25.2 (Xing behind) [1×: web: chipdispatch.com, model card].

## Contradiction Check

- Challenges the [[Theses/NVDA - Nvidia]] Key Non-consensus Insight that the CUDA integration-cost differential is '100-1000x' and compounds with every workload: China Telecom paid that integration cost once (custom attention choice, wide-and-shallow layout, MindSpore HyperParallel, vLLM-Ascend serving) and still landed a near-GLM-5.3-Flash model, which is what a captive, policy-driven buyer will do when the alternative is no supply at all; outside China the insight is untouched, because the same report shows design being bent around a weak vector stack, which is the integration tax in action rather than its disappearance.
- Extends Bear Case 'China export revenue never materialises' and Risks #5 from 'Ascend shipping at scale' to 'Ascend completing published MoE pretraining at 8k-card scale', and weakens the September DeepSeek read that training remained Nvidia-leaning; it does not prove frontier parity, since 8,192 910C cards is a modest cluster against US 100k-plus GPU builds and the resulting model trails DeepSeek-V4.1-Flash everywhere on the company's own numbers, consistent with the volume gap in [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]].
- Revenue impact is effectively zero against a Q4 guide of $130B that already excludes China data-centre compute; the read is on the value of any future China re-opening (the H200 25%-tariff framework) and on a state-owned carrier publicly signalling domestic-only procurement, which lowers the odds that licensed Hopper demand returns even if Washington and Beijing allow it.
- Low-signal caveats: single outlet relaying MLQ.ai, all benchmarks self-run with mismatched harnesses, no third-party evaluation, and no disclosure of training tokens, wall-clock time or MFU, so the efficiency of the 910C run, which is the number that would actually matter for substitution economics, is unknown.

## Source Excerpts

> China Telecom says it built the architecture around the Ascend 910C 'rather than simply porting an existing model onto the hardware,' a distinction the company makes in the model card.

> The GitHub page says the team chose DeepSeek Sparse Attention over hybrid linear attention because the latter needs strong vector performance that the current 910C software stack handles poorly.

> China Telecom has not published third-party evaluations of Xing4.1-Preview, leaving its coding-agent and long-context claims measured mainly on company-run benchmarks.
