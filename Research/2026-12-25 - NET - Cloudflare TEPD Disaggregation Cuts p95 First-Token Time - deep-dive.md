---
date: 2026-12-25
tags: [research, cybersecurity, edge-computing, NET]
sector: Cybersecurity
ticker: NET
source: 'https://blog.cloudflare.com/tepd-disaggregation/'
source_type: deep-dive
propagated_to: [NET]
---

# Cloudflare TEPD Disaggregation Cuts p95 First-Token Time

## Thesis Delta

Consensus, and the vault's own framing in [[Theses/NET - Cloudflare]], tends to read Workers AI through two lenses: a gross-margin drag from GPU infrastructure (Risk #2, the Outstanding Question on GPU-intensive inference margins) and an edge-inference optionality story served on the in-house Infire engine, with the frontier long-context tier already known to run on open-source engines in disaggregated prefill/decode pools. This Cloudflare engineering post implies a third, cost-side variable that neither lens captures: serving efficiency per GPU on frontier open-weight multimodal models, which Cloudflare says it raised on its DeepSeek-V4.1-Flash-1214 deployment by splitting tokenization and vision encoding out of prefill. In production, p95 time to first token fell 51.9%, from 10.31 seconds to 4.96 seconds, while the deployment processed 24.2% more prompt tokens per second, and four single-GPU encoder replicas support the entire production deployment. Consensus assumes GPU inference cost scales roughly with traffic and model size → this source implies that how the serving pipeline is split, routed and cached can move throughput per GPU and tail latency materially, which bears on whether Workers AI inference is a structurally worsening margin drag. The post gives no cost, price, revenue or margin figure, so the margin read is an inference, and the production comparison carries Cloudflare's own caveat that traffic mix and fleet size varied between the two windows.

## Summary

Cloudflare's blog post "Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation", by Kaushik Chatterjee and Kevin Flansburg and dated December 23, 2026, describes a serving architecture for Workers AI, which hosts serverless endpoints for frontier open-weight LLMs including GLM 5.3, Inkling 2 Small, Gemma 4 26B and DeepSeek-V4.1-Flash-1214. Cloudflare had previously described prefill-decode (PD) disaggregation, which lets it scale compute-bound prefill and memory-bound decode independently with real-time traffic. The new post argues that the pipeline has stages before prefill that PD leaves coupled to it. Tokenization typically happens on the CPU and "can contribute significantly" to time to first token (TTFT), particularly when large requests compete for tokenization resources. And as frontier models increasingly take multimodal inputs natively (the post names Inkling 2 Small, Gemma 4, DeepSeek-V4.1-Flash-1214 and GLM 5.4), multimodal preprocessing and vision encoders compete with the language model for GPU resources, reducing memory available for the KV cache and potentially causing out-of-memory errors on large inputs. Cloudflare's answer, tokenize-encode-prefill-decode (TEPD) disaggregation, separates tokenization and vision encoding into independently scalable services. It says it will apply the architecture to all models on the service, and initially implemented and benchmarked it on DeepSeek-V4.1-Flash-1214.

The mechanism has four parts. A tokenizer service, running entirely on CPUs and built on vLLM's `launch render` entrypoint, produces the full token sequence before a prefill GPU is chosen. A custom Rust load balancer then uses that exact sequence to compute KV cache page hashes and asks a new Rust service, KV Lookup, for the longest cached prefix on each prefill GPU (L1/L2) and in Mooncake, the distributed KV cache (L3). Because the load balancer can reproduce DeepSeek's image sizing from the image header alone, it can decide the KV cache hit before calling the encoder, and skip re-encoding images fully covered by a reusable prefix. The encoder service runs vLLM in `--mm-encoder-only` mode on dedicated GPUs and transfers vision embeddings directly into the selected prefill pod's GPU memory over Mooncake RDMA, while a metadata-only request goes to prefill and decode so those pods neither re-tokenize nor re-preprocess images. The post frames the gains as parallelism across pods, independent scaling of each pool, precise KV cache-aware routing without session affinity hints, and skipped redundant image work on cached requests.

The results come in three benchmark settings and one production comparison, all on DeepSeek-V4.1-Flash-1214. Tokenizer throughput on CPUs scaled nearly linearly, from 5.25 million input tokens per second on one replica to 29.13 million on six, but disaggregated tokenization was not free on very long prompts: for million-token prompts at 4.5 requests per second, p50 TTFT rose from 1.01 seconds with local tokenization to 1.43 seconds with two renderers. In the encoder benchmark, with a warm KV cache, TEPD delivered 2.3x the request throughput of PD at four concurrent requests and 4.2x at 32 (3.1x per active GPU), and p90 TTFT fell 84%, from 3.16 seconds to 0.49 seconds. KV cache-aware routing on the QuALITY benchmark raised the GPU cache hit rate from 58.2% to 87.3% and cut engine queue time by 84%, while p50 TTFT was unchanged. In production, after DeepSeek-V4.1-Flash-1214 traffic moved to TEPD, p50 TTFT dropped below one second, p95 TTFT fell 51.9%, prompt tokens per second rose 24.2%, and p99 prefill-queue wait fell from 4.43 to 2.20 seconds; Cloudflare skipped 92.36% of encodings for multimodal requests whose prefixes were already cached. The production windows are December 9-10, TEPD handled 0.8% of requests before cutover and about 89% after, and "Traffic mix and fleet size varied between the two windows."

Cloudflare says it will disaggregate tokenization and encoding, where applicable, for the rest of its catalog "over the coming weeks". It is working on upstream vLLM patches for scheduling and Mooncake L3 cache loading, working with the SGLang team to upstream the changes needed for TEPD in that engine, and plans to write about further load-balancing changes inspired by DeepInfer. The post is a first-party engineering account; none of its benchmarks is independently verified in the source, and it reports no financial metric.

## Framework / Mental Model

**Name.** Tokenize-encode-prefill-decode (TEPD) disaggregation: an extension of prefill-decode (PD) disaggregation that pulls tokenization and vision encoding out of the prefill pod into separately scalable services.

**Components.**
- **Tokenizer service (CPU only).** Runs vLLM's `launch render` entrypoint, which does chat templating and tokenization without loading model weights or starting an inference engine, so tokenization stays consistent with vLLM as it evolves. Returns the complete token-ID sequence plus the positions and lengths of image placeholders. For DeepSeek-V4.1-Flash-1214, image grid dimensions come from the image header via the model's sizing algorithm reproduced in the load balancer, without decoding pixels.
- **Encoder service (dedicated GPUs).** Runs vLLM in `--mm-encoder-only` mode. DeepSeek's vision transformer is self-contained, so it can run without loading the language model. Embeddings go directly to the chosen prefill pod's GPU memory through vLLM's Encoder Cache (EC) Connector and Mooncake RDMA, keyed by a unique transfer ID per image.
- **Prefill and decode pools.** Unchanged in role from PD, but they receive a metadata-only request (token IDs, image positions, image transfer information), so they do not repeat tokenization or image preprocessing, and prefill can start loading cached KV pages and processing the prompt before every image has finished encoding.
- **Load balancer (Rust).** Orchestrates all four stages, computes image grid sizes, reproduces vLLM's page-hashing algorithm, and chooses the prefill GPU.
- **KV Lookup (Rust).** An eventually consistent index of cached pages, built by subscribing to ZeroMQ events that vLLM and Mooncake publish as pages are added and removed. Returns the cached-prefix length on each GPU and in Mooncake.
- **Cache tiers.** L1 and L2 are GPU memory and host DRAM on individual prefill pods, reusable only by routing to the pod that holds the pages. L3 is Mooncake, retrievable by any prefill pod but copied over the network into GPU memory. Separately, an image metadata cache avoids re-resizing and re-normalizing an image, and an image embeddings cache avoids re-running the vision encoder.

**Methodology: how a request is routed.** Estimate prefill time on each pod from the exact prompt length and the predicted cache hits for each GPU. Inspired by DeepInfer, the estimate accounts for cached tokens to load from Mooncake, uncached tokens, the quadratic cost of attention over the context length, scheduler step overhead based on batch size, and requests already in the prefill queue. Comparing these costs is meant to minimize per-request TTFT, distribute work evenly and avoid queues building inside individual prefill pods. Images fully covered by a reusable KV prefix are not re-encoded; the rest are dispatched to the encoder in parallel. If KV Lookup's eventually consistent view wrongly predicted a hit (for example a prefix evicted after the decision to skip encoding), the prefill pod detects the missing embedding and fails fast, and the load balancer retries with a more up-to-date view.

**Problems the design targets in monolithic inference.** Request queueing behind a single tokenizer worker, the default in most open-source engines such as vLLM; GPU memory reserved for an encoder that is mostly idle on average because large multimodal requests arrive sporadically; failure isolation, since a fatal image-processing failure can take a whole prefill pod out of service and restarting prefill pods "can take several minutes"; and scaling, since scaling one stage in a coupled pod means scaling all of them, including expensive prefill GPUs.

## Evidence

All figures are Cloudflare's own, from the blog post, unless tagged otherwise. Benchmarks and production figures are for DeepSeek-V4.1-Flash-1214 only.

**Architecture and rollout**

| Item | Figure | Provenance |
|---|---|---|
| Models named as hosted on Workers AI | GLM 5.3, Inkling 2 Small, Gemma 4 26B, DeepSeek-V4.1-Flash-1214, "among others" | [1×: blog.cloudflare.com] |
| Models named as natively multimodal | Inkling 2 Small, Gemma 4, DeepSeek-V4.1-Flash-1214, GLM 5.4 | [1×: blog.cloudflare.com] |
| First model implemented and benchmarked | DeepSeek-V4.1-Flash-1214; TEPD to be applied to all models on the service | [1×: blog.cloudflare.com] |
| Tokenizer service hardware | entirely CPUs | [1×: blog.cloudflare.com] |
| Encoder replicas for the entire production deployment | four single-GPU replicas | [1×: blog.cloudflare.com] |
| Example image sizing | 1024 × 768 image → 19 × 25 visual-feature grid → 496 token positions including row separators and image delimiters | [1×: blog.cloudflare.com] |
| KV Lookup index per replica during rollout | ~745 million Mooncake cache keys in ~10 GiB of RAM, compact 64-bit hashes | [1×: blog.cloudflare.com] |
| KV Lookup p95 lookup latency | 5 ms | [1×: blog.cloudflare.com] |
| Vision-embedding buffer per prefill GPU | 4 GiB | [1×: blog.cloudflare.com] |
| Catalog rollout timing | rest of catalog "over the coming weeks" | [1×: blog.cloudflare.com] |

**Mooncake L3 reads and scheduler latency (early staging test)**

| Item | Figure | Provenance |
|---|---|---|
| Median Mooncake read | 8 ms | [1×: blog.cloudflare.com] |
| Median arrival-to-scheduling, requests needing a Mooncake read | 486 ms | [1×: blog.cloudflare.com] |
| Median arrival-to-scheduling, local hits | 11 ms | [1×: blog.cloudflare.com] |
| Scheduler steps waited, Mooncake read vs local hit (old vLLM behaviour) | four to five vs one | [1×: blog.cloudflare.com] |
| Arrival-to-scheduling gap, remote vs local | ~44x [est.: 486 / 11], against a read that itself took 8 ms | [est.] |

Cloudflare has since patched the Mooncake connector to start the read as soon as vLLM allocates the destination pages, and the worker reports completion directly to the scheduler, so short reads can finish within the same step.

**Tokenizer disaggregation benchmark**

| Item | Figure | Provenance |
|---|---|---|
| CPU replica configuration | one vLLM renderer worker, three vCPUs, fastokens 0.3.5 (Rust-backed BPE tokenizer) | [1×: blog.cloudflare.com] |
| Prompt set | 64K-token prompts curated from 16 public-domain books | [1×: blog.cloudflare.com] |
| Trials | three 60-second trials at a rate below where the queue began to grow | [1×: blog.cloudflare.com] |
| Tokenizer throughput, one replica | 5.25 million input tokens per second | [1×: blog.cloudflare.com] |
| Tokenizer throughput, six replicas | 29.13 million input tokens per second, "nearly linearly" | [1×: blog.cloudflare.com] |
| Six-replica scaling vs perfect linear | ~5.55x vs 6x; ~92% of linear [est.: 29.13 / 5.25; 5.55 / 6] | [est.] |
| Full-API setup | four H200s prefill, eight H200s decode; cache-aware routing disabled; caches primed so only ~64 tokens per prompt needed prefill; eight generated tokens per request | [1×: blog.cloudflare.com] |
| 64K prompts, two renderers vs local tokenization | matched at 104 requests per second; p95 wait for a renderer worker under 1 ms; no further throughput gain from more replicas | [1×: blog.cloudflare.com] |
| Million-token prompts at 4.5 requests per second, p50 TTFT | 1.01 s local tokenization → 1.43 s with two renderers | [1×: blog.cloudflare.com] |
| p50 TTFT increase on million-token prompts | ~+42% [est.: 1.43 / 1.01 − 1] | [est.] |
| Single renderer, million-token prompt | average 10 ms tokenizing; 73 ms converting token IDs to JSON | [1×: blog.cloudflare.com] |

**Encoder disaggregation benchmark (PD vs TEPD, warm KV cache)**

| Item | Figure | Provenance |
|---|---|---|
| Shared configuration | single 4xH200 prefill pod and single 8xH200 decode pod | [1×: blog.cloudflare.com] |
| TEPD additions | four 1xH200 encoder replicas and four CPU-only tokenizer replicas | [1×: blog.cloudflare.com] |
| Workload | 512 MP-DocVQA questions, each with four to six document pages; three trials at concurrency 4, 16 and 32; eight output tokens per request | [1×: blog.cloudflare.com] |
| Chart basis | each point covers three runs and 7,758 submitted images; p90 TTFT averaged across runs | [1×: blog.cloudflare.com] |
| Request throughput, TEPD vs PD, concurrency 4 | 2.3x | [1×: blog.cloudflare.com] |
| Request throughput, TEPD vs PD, concurrency 32 | 4.2x, or 3.1x per active GPU | [1×: blog.cloudflare.com] |
| p90 TTFT | −84%, from 3.16 s to 0.49 s | [1×: blog.cloudflare.com] |
| Prompt tokens reused, both configurations | 99.36% | [1×: blog.cloudflare.com] |
| Images encoded at concurrency 32 | 278 (TEPD) vs 1,485 (PD), an 81% reduction | [1×: blog.cloudflare.com] |
| Extra GPUs in TEPD configuration | +4 H200 encoders on a 12-H200 PD base (4 prefill + 8 decode), ~+33% GPUs [est.] | [est.] |
| Throughput per GPU vs raw throughput at concurrency 32 | 3.1x per active GPU vs 4.2x raw, consistent with added encoder GPUs [inference] | [inference] |

**KV cache-aware routing benchmark (QuALITY)**

| Item | Figure | Provenance |
|---|---|---|
| Benchmark size | 2,086 questions across 115 articles, multiple questions per document; article precedes question so same-article requests share an exact prefix | [1×: blog.cloudflare.com] |
| Runs | full validation set five times at 48 concurrent requests | [1×: blog.cloudflare.com] |
| GPU cache hit rate | 58.2% → 87.3% | [1×: blog.cloudflare.com] |
| Prompt tokens fetched from Mooncake (L3) | 33.2% → 5.0% | [1×: blog.cloudflare.com] |
| Engine queue time | −84% | [1×: blog.cloudflare.com] |
| p50 TTFT | unchanged | [1×: blog.cloudflare.com] |

**Production (Workers AI, DeepSeek-V4.1-Flash-1214, December 9-10)**

| Item | Figure | Provenance |
|---|---|---|
| p50 TTFT | dropped below one second | [1×: blog.cloudflare.com] |
| p95 TTFT | −51.9%, from 10.31 s to 4.96 s | [1×: blog.cloudflare.com] |
| Prompt tokens per second | +24.2% | [1×: blog.cloudflare.com] |
| p99 prefill-queue wait | halved, from 4.43 s to 2.20 s | [1×: blog.cloudflare.com] |
| TEPD share of requests | 0.8% before cutover, about 89% after | [1×: blog.cloudflare.com] |
| Comparability | "Traffic mix and fleet size varied between the two windows." | [1×: blog.cloudflare.com] |
| Prompt tokens found in prefill GPU local cache (L1) | 51%, up from 34% | [1×: blog.cloudflare.com] |
| L1 misses reused from Mooncake (L3) | 86%, up from 76% | [1×: blog.cloudflare.com] |
| Encodings skipped for multimodal requests with cached prefixes | 92.36% | [1×: blog.cloudflare.com] |

## What is new versus prior vault coverage

The vault already records that Workers AI serves frontier long-context models in disaggregated prefill/decode pools joined by Mooncake RDMA. [[Research/2026-10-28 - NET - Cloudflare Workers AI GLM-5.3 KV Cache Cross-Customer Exposure and SGLang Remediation - news]] established that the GLM-5.3 / GLM-5.2 tier runs on open-source SGLang, and [[Theses/NET - Cloudflare]] §Business Model & Product Description, Workers AI, says so, adding that in that tier "the moat is distribution and bundling, not engine IP." This post adds the next layer of that same disaggregation path: tokenization and vision encoding split out as their own services, a KV cache index (KV Lookup) that lets the router place requests by actual cached prefix rather than by an approximate token count and historical hit rate, and encoder skipping on cached multimodal prefixes. It also shows this deployment using vLLM components (the `launch render` tokenizer entrypoint, `--mm-encoder-only` encoding, the Mooncake connector and EC Connector), with SGLang named only as a future upstream target. The post does not say which engine serves DeepSeek-V4.1-Flash-1214 end to end, so it neither confirms nor changes the thesis statement about SGLang on the GLM tier.

What is new in numbers is a production before-and-after on tail latency and throughput per second of prompt tokens, plus the statement that four single-GPU encoder replicas support the entire production deployment. This draft did not exhaustively search the vault for earlier Workers AI TTFT or throughput-per-GPU figures, so no prior baseline is cited beyond the post's own PD baseline.

## Contradiction Check

- **[[Theses/NET - Cloudflare]] Outstanding Question, "How does gross margin trajectory evolve as GPU-intensive inference workloads grow as a proportion of revenue?" and Risk #2 (gross margin trajectory).** The question treats GPU infrastructure as a structural headwind to the 70% gross-margin floor. A 24.2% rise in prompt tokens per second in production, and 3.1x request throughput per active GPU at 32 concurrent requests in the encoder benchmark, point to more inference work per GPU on this model, which would ease cost per token if the gain holds [inference]. Against that, the post discloses no GPU count for the production fleet, no cost, no price and no utilisation, the benchmark's TEPD setup adds four encoder GPUs, and the production windows differed in traffic mix and fleet size. Directionally supportive of unit economics, not evidence on margin.
- **[[Theses/NET - Cloudflare]] §Business Model & Product Description, Workers AI ("the moat is distribution and bundling, not engine IP").** Consistent, and arguably reinforced: the gains are built on vLLM entrypoints and connectors, Mooncake, and patches submitted upstream, with SGLang support planned upstream. The engineering is real, but much of it is shared with open-source engines, so it is not obviously proprietary. The custom Rust load balancer and KV Lookup are Cloudflare's own by the post's description.
- **[[Theses/NET - Cloudflare]] §Industry Context, AI Inference ("Cloudflare targets the latter", lightweight latency-sensitive inference) and the Outstanding Question on whether edge GPU investment becomes stranded if inference re-centralizes.** The deployment described is frontier open-weight multimodal serving with H200 prefill and decode pods, Mooncake RDMA and million-token prompt tests, which reads as data-centre-style serving rather than small edge models [inference]. As the Oct 28 note observed, this cuts both ways: it shows Workers AI competing for heavier open-model workloads, and it does not settle whether those workloads need edge placement.
- **[[Theses/NET - Cloudflare]] Risk #10 (reliability) and Risk #12 (AI-serving tenant isolation).** The post describes failure isolation as a design goal: a fatal image-processing failure in a monolithic pod "can take an entire prefill pod out of service", observed "when deploying new encoder implementations when novel model architectures are first released", and prefill restarts take several minutes. Separating the encoder is presented as containing that. It also describes a leak in vLLM's Mooncake EC Connector, where embeddings from a request that timed out could remain in the 4 GiB buffer indefinitely until the GPU could not accept new image requests, fixed by an upstream submission. Neither is reported as a customer-facing incident, and the post says nothing about tenant isolation or KV cache confidentiality, so Risk #12 is untouched.
- **[[Theses/NET - Cloudflare]] §Bear Case, "Large customers can route traffic to Cloudflare for reliability while keeping expensive inference on another provider".** Lower tail latency and higher throughput could make Workers AI more competitive for inference that customers might otherwise keep elsewhere [inference], but the post gives no customer, usage or pricing evidence, so the bear point is neither confirmed nor challenged.
- **Conviction triggers.** The thesis states that NET has no `## Conviction Triggers`. No conviction or status change is proposed.
- **Other book names.** No material read-through to NBIS, PANW, MRVL, 000660 or ANT. The H200 GPUs named in the benchmarks are hardware used in tests, not a vendor disclosure.
- **Mental models.** Not assessed against the vault's mental-model files in this draft.

## Source caveats

- First-party Cloudflare engineering blog; benchmarks and production figures are self-reported and not independently verified in the source.
- Production comparison covers December 9-10 only. TEPD handled 0.8% of requests before cutover and about 89% after, and Cloudflare states that traffic mix and fleet size varied between the two windows, so the 51.9% and 24.2% changes are not a controlled comparison.
- All results are for DeepSeek-V4.1-Flash-1214. Rollout to the rest of the catalog is planned, not done.
- The encoder benchmark used a warm KV cache, and both configurations reused 99.36% of prompt tokens; results under cold-cache traffic could differ [inference].
- Disaggregated tokenization raised p50 TTFT for million-token prompts, from 1.01 to 1.43 seconds, and the JSON conversion of token IDs (73 ms) cost more than tokenization itself (10 ms) in the separate single-renderer test.
- On QuALITY, p50 TTFT was unchanged even as cache hits rose and queue time fell.
- Cloudflare's statement that "just four single-GPU encoder replicas support our entire production deployment" does not specify whether "production deployment" means the DeepSeek deployment or all of Workers AI.
- Chart images are not in the extracted text; figures above are taken from the prose and chart captions.
- No cost, pricing, revenue, margin or customer data is given.

## Source Excerpts

> "TEPD disaggregation resulted in significant performance gains: in production, we reduced p95 TTFT by 51.9% while serving 24.2% more prompt tokens per second."

> "Our tokenizer service runs entirely on CPUs, while just four single-GPU encoder replicas support our entire production deployment."

> "For million-token prompts at 4.5 requests per second, p50 time to first token rose from 1.01 seconds with local tokenization to 1.43 seconds with two renderers."

> "At four concurrent requests, TEPD delivered 2.3x the request throughput of PD. At 32, that grew to 4.2x, or 3.1x per active GPU. The p90 time to first token fell by 84%, from 3.16 seconds to 0.49 seconds."

> "KV cache-aware routing raised the GPU cache hit rate from 58.2% to 87.3%. Because more prompt tokens were already in GPU memory (L1), we fetched only 5.0% of them from Mooncake (L3), down from 33.2%. Engine queue time fell by 84%."

> "After we shifted DeepSeek-V4.1-Flash-1214’s production traffic to TEPD, p50 time to first token dropped below one second and p95 TTFT dropped 51.9% from 10.31 seconds to 4.96 seconds. We processed 24.2% more prompt tokens per second while p99 wait time in the prefill queue fell by half, from 4.43 to 2.20 seconds."

> "Workers AI production traffic, December 9-10. TEPD handled 0.8% of requests before cutover and about 89% after. Traffic mix and fleet size varied between the two windows."

> "Furthermore, we were able to circumvent redundant encoder calls for multimodal requests whose prefixes were already cached, skipping 92.36% of encodings."

> "We will be working to disaggregate tokenization and encoding (where applicable) for the rest of our catalog over the coming weeks."
