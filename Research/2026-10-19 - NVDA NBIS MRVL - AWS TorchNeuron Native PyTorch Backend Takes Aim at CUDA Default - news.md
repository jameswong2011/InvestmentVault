---
date: 2026-10-19
tags: [research, Semiconductors, Compute & AI Compute Accelerators, Custom Silicon & Networking Semiconductors, Neoclouds & GPU-as-a-Service, NVDA, NBIS, MRVL, AMZN, Trainium]
sector: Semiconductors — Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://techcrunch.com/2026/10/19/amazon-is-taking-its-biggest-shot-at-nvidia-yet-with-new-torchneuron-dev-tool/'
source_type: news
propagated_to: [NVDA, NBIS, MRVL, CRWV, AMD, AVGO]
---

<!-- vault_filename: 2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news.md -->

# Amazon Is Taking Its Biggest Shot at Nvidia Yet With New TorchNeuron Dev Tool

## Thesis Delta

Consensus treats Nvidia's software moat as CUDA itself and therefore as safe for as long as rivals need hand-written kernels; this launch shows the moat is now being attacked one layer up, in PyTorch's own device plumbing, where AWS has registered Trainium as a first-class PyTorch device and is upstreaming patches that strip hard-coded CUDA assumptions out of the framework. The non-consensus correction for the book runs in both directions: the 'one line, no rewrite' headline overstates portability today (Amazon's own Deepgram case was a multi-month, AWS-engineer-assisted port with hand-tuned kernels, and the published gain is a range of 11–70%, not a flat 70%), so this is a slow erosion of [[Theses/NVDA - Nvidia]]'s default seat in PyTorch rather than a near-term volume event, while the more immediate competitive target is the Nvidia-tied neocloud pitch to start-ups that underpins [[Theses/NBIS - Nebius Group]].

## Summary

TechCrunch (Julie Bort, published 19 October 2026, 20:09 UTC, i.e. 07:09 AEDT on 20 October) reports that Amazon Web Services on Monday released TorchNeuron, a tool that lets AI applications written in PyTorch run on Amazon's in-house Trainium chips by changing one line of configuration, with no code rewrite according to Amazon. The article frames it as Amazon's most direct attack yet on the software advantage that made Nvidia the default AI hardware. Amazon says about 85% of AI apps are written in PyTorch, the open-source toolkit Meta created and which has sat under the Linux Foundation since 2022. Nvidia spent years making CUDA support PyTorch seamlessly, so its hardware is now embedded in the toolkit essentially by default. TechCrunch notes the move is not unique (PyTorch code can already be pointed at AMD GPUs and Apple silicon with a configuration change), so Amazon's differentiation is the bundle: porting to Trainium also lands the start-up inside AWS's full cloud.

That bundle is aimed explicitly at neoclouds. AWS told TechCrunch Trainium is a better choice for start-ups than neoclouds 'tied to Nvidia and its hardware', naming CoreWeave, Nebius and Firmus. Colin Brace, VP of Technology Software at AWS Annapurna Labs, argued that founders on AWS are 'not betting on a single-purpose compute provider and scrambling to build everything else around it'. AWS concedes it may not offer the cheapest per-token price, but claims the same chip handling both training and inference, plus integration with the rest of the cloud, lowers total workload cost. Brace cited Deepgram, the voice-AI provider, as processing '70% more audio per dollar at production-grade accuracy' after moving to Trainium on native PyTorch.

The second, larger claim is upstream. Amazon says it is contributing changes to the main PyTorch project to remove code that ties the framework to specific chips, so that PyTorch becomes hardware-agnostic for everyone, not just Trainium users. TechCrunch's caveat is that PyTorch exists to hide hardware complexity, so pushing Nvidia further out of the defaults may deliver either more choice and lower prices, as Amazon promises, or simply more configuration headaches. Its conclusion: if Amazon deeply decouples PyTorch from Nvidia, the consequence for the GPU leader is bigger than ordinary chip competition. Brace's line is that 'the real story is removing the lock-in that kept developers from having a real choice at all.'

The primary announcements, published the same day, add the technical scope that the TechCrunch piece compresses. The PyTorch Foundation blog post (19 October, 12:45 UTC) says TorchNeuron registers Trainium through PrivateUse1, PyTorch's official extension point for custom hardware, alongside the torch.accelerator APIs, so code that targets `.to('neuron')` or device-agnostic APIs runs as written. It supports eager execution (including a new experimental 'adaptive eager' mode), torch.compile lowered via Torch-MLIR and StableHLO to the Neuron compiler, and the Neuron Kernel Interface (NKI) for custom kernels, on Trainium2 and Trainium3. It goes to public beta as open source under Apache 2.0 at PyTorch Conference North America on 20 October. The post is unusually candid about gaps: of about 154K upstream test outcomes in an August 2026 run, roughly 69K were skipped, including about 39K deliberate Neuron skips, the largest group (~22K) being operators with no native Neuron lowering yet; FP8 and TorchAO are still private beta; sparse tensors, NestedTensor and dynamic shapes are unsupported in the first release. Amazon's own blog (aboutamazon.com) adds that it tests against hundreds of thousands of models per build and that Hugging Face has added native Trainium support in its libraries. AWS's Deepgram case study puts the price-performance gain at 11–70% more audio per dollar on offline batch work, after a months-long port by AWS forward-deployed engineers with hand-tuned FFN and convolution kernels, and the PyTorch blog's Deepgram CTO quote says 'about 60%' more input audio seconds per dollar against Deepgram's GPU baselines.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Launch date | Monday **19 Oct 2026** (TechCrunch 20:09 UTC; PyTorch blog 12:45 UTC; Amazon blog 13:00 UTC) | [3 sources: techcrunch.com, pytorch.org, aboutamazon.com] |
| Open-source public beta | **20 Oct 2026**, Apache 2.0, PyTorch Conference North America | [2 sources: pytorch.org, aboutamazon.com] |
| Switch cost claimed | One configuration line, e.g. `.to('neuron')`; no rewrite | [3 sources; company claim] |
| PyTorch share of AI code | About **85%** of AI apps / developers | [1×: Amazon claim, relayed by techcrunch.com] |
| Hardware supported | Trainium2 and Trainium3 | [2 sources: pytorch.org, aboutamazon.com] |
| Deepgram gain (TechCrunch, Brace) | **70%** more audio per dollar | [web: techcrunch.com] |
| Deepgram gain (AWS case study) | **11–70%** more audio per dollar, offline batch, trn2.3xlarge, 8 replicas | [web: aws.amazon.com] |
| Deepgram gain (Deepgram CTO quote) | About **60%** more input audio seconds per dollar vs GPU baselines | [web: pytorch.org] |
| Deepgram port effort | Multi-month, AWS forward-deployed engineers; hand-tuned kernels (FFN 2.0x lower latency, conv 1.5x speed-up vs reference) | [web: aws.amazon.com] |
| Upstream tests, Aug 2026 run | ~**154K** outcomes; ~**69K** skipped (~30K PyTorch eligibility, ~**39K** Neuron skips, ~**22K** of those unlowered ops) | [1×: pytorch.org] |
| Model sweep | 100K Hugging Face models (99.9% of downloads) run continuously; pass rate shown only as a chart | [1×: pytorch.org] |
| Not yet supported | FP8/TorchAO (private beta), sparse, NestedTensor, dynamic shapes, forward-mode autograd | [1×: pytorch.org] |
| Upstream PRs listed | 21 pytorch/pytorch + 5 torchtitan PRs removing CUDA assumptions / test fixes | [1×: pytorch.org] |
| Neoclouds named as the alternative AWS is targeting | CoreWeave, Nebius, Firmus | [web: techcrunch.com] |
| Feedback partners named | Anthropic, Meta, Databricks, ByteDance, poolside, Salesforce, SemiAnalysis, others | [1×: pytorch.org] |

Vault links: [[Theses/NVDA - Nvidia]] (primary: CUDA/PyTorch default seat), [[Theses/NBIS - Nebius Group]] (named neocloud AWS is selling against), [[Theses/MRVL - Marvell Technology]] (Trainium custom-silicon path), [[Theses/CRWV - CoreWeave]] (named), [[Theses/AMD - Advanced Micro Devices]] and [[Theses/AVGO - Broadcom]] (other non-CUDA PyTorch beneficiaries; weak), [[Sectors/Compute & AI Compute Accelerators]], [[Sectors/Custom Silicon & Networking Semiconductors]], [[Sectors/Neoclouds & GPU-as-a-Service]]. Related neocloud cost-of-capital context: [[Research/2026-10-16 - NBIS CRWV - CoreWeave Bonds Turn Distressed Neocloud Cost of Capital - news]].

## Contradiction Check

**Challenges, mildly and slowly, the software-moat leg of** [[Theses/NVDA - Nvidia]] **(Bull Case / moat assumption that CUDA lock-in keeps Nvidia the default PyTorch target).** What is new is not a rival chip with a PyTorch port (AMD and Apple already have that) but a hyperscaler doing the framework-level work through PrivateUse1 and upstream patches, and giving away the kernels (NKI-lib, vLLM plugins) to shorten the long tail. If those patches land in mainline PyTorch, every non-Nvidia backend benefits, not just Trainium, which is how a moat erodes. Against that, the evidence says the erosion is early: ~22K upstream tests still skip for missing operators, FP8 is not GA, and the flagship customer needed months of AWS engineering and custom kernels to reach its best result. Mental-model read: this is a switching-cost attack aimed at lowering the cost of leaving, not a better-product attack, so it bites first on price-sensitive inference at start-ups and least on frontier training clusters. There is no figure here for Trainium deployment volume, megawatts or Nvidia share, so no conviction trigger is touched; NVDA stays Medium.

**Challenges** [[Theses/NBIS - Nebius Group]] **on start-up demand mix (customer-concentration and demand-durability assumptions).** AWS is now selling directly against Nebius by name, with the pitch 'one platform, train and infer, plus the whole cloud'. For NBIS, which sits at Full weight in the book, the risk is not hyperscale anchor contracts but the long tail of AI-native start-ups that choose a neocloud for faster access to Nvidia GPUs; if Trainium becomes a credible PyTorch target, AWS can bundle credits and capacity to keep those start-ups inside AWS. Offsetting this, neocloud demand today is still supply-constrained Nvidia capacity, and AWS conceding it may not be the cheapest per token leaves Nebius's price lever intact. Flag for `$sync` as a watch item, not a thesis change.

**Supports, weakly, the Trainium leg of** [[Theses/MRVL - Marvell Technology]] **(custom-silicon pull-through).** Easier developer adoption raises the utilisation and follow-on volume case for Trainium generations, which helps whichever design partner holds the socket. The source does not mention Marvell, Alchip or Trainium3 volumes, and MRVL's share of Trainium3 versus later generations is the open question in the vault, so the read-through is directional only (MRVL Low).

**Honest signal level:** this is a credible, well-documented software launch with the vendor's numbers, not a demand print. The confirm/refute markers are external: a merge of the CUDA-assumption patches into mainline PyTorch, independent Trainium results on MLPerf or InferenceX, and any AWS disclosure of Trainium utilisation or megawatts. Refute if developers still report needing CUDA-class kernel work to reach parity.

## Source Excerpts

> "It lets AI apps written with PyTorch run on Trainium by changing just one line of configuration, according to Amazon — no code rewrite required." (TechCrunch)

> "You're building on AWS. You're not betting on a single-purpose compute provider and scrambling to build everything else around it." (Colin Brace, AWS Annapurna Labs, to TechCrunch)

> "Trainium's value is price-performance plus the fact that it's one platform for both training and inference, which improves the economics across a full workload." (Brace)

> "The company is contributing changes upstream to PyTorch itself, working with the PyTorch community to remove code that ties the framework to specific chips." (Amazon blog, quoted by TechCrunch)

> "The real story is removing the lock-in that kept developers from having a real choice at all." (Brace)

> "On Deepgram's offline, throughput-oriented batch workloads, the single-device Trainium2 setup (trn2.3xlarge) processed 11–70 percent more audio per dollar than the compute options Deepgram had been running." (AWS Machine Learning blog)

Also reported by: https://www.aboutamazon.com/news/innovation-at-amazon/torchneuron-pytorch-aws-trainium-chips-ai (Amazon announcement), https://pytorch.org/blog/introducing-torchneuron-native-pytorch-backend-for-aws-trainium/ (PyTorch Foundation technical post), https://aws.amazon.com/blogs/machine-learning/how-deepgram-optimized-voice-ai-at-scale-with-aws-trainium/ (Deepgram case study).
