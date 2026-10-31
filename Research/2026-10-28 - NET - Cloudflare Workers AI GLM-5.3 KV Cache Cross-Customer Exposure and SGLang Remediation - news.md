---
date: 2026-10-28
tags: [research, daily-intel-triage, news, Cybersecurity, NET, workers-ai, tenant-isolation, inference-serving, sglang]
sector: Cybersecurity
ticker: NET
source: 'https://blog.cloudflare.com/kv-cache-exposure-remediation/'
source_type: news
propagated_to: ['NET']
---

<!-- vault_filename: 2026-10-28 - NET - Cloudflare Workers AI GLM-5.3 KV Cache Cross-Customer Exposure and SGLang Remediation - news.md -->
<!-- secondary sources used: https://www.lmsys.org/blog/2026-10-26-cf-security/ (SGLang team's coordinated post: mechanism of the related aborted-transfer race, affected version range, performance cost of the fix). Context only; source: is the Cloudflare post. -->
<!-- published: 2026-10-26T22:01 UTC = 2026-10-27 09:01 Sydney (AEDT); brief date 2026-10-28 -->

# Cloudflare KV Cache Exposure Remediation (Workers AI GLM-5.3)

## Thesis Delta

Consensus, and the vault's own framing in [[Theses/NET - Cloudflare]], prices Cloudflare's reliability risk as availability (Risk #10: three multi-hour global outages plus the Aug 7-14 cluster of partial incidents) and treats Workers AI as a gross-margin drag with edge-inference optionality served on the in-house Infire engine, so the market will read a 155-response leak as immaterial and move on; this disclosure implies something the thesis has not modelled, namely that Cloudflare now serves frontier-class open models (GLM-5.3 at a 1,048,576-token context) on the open-source SGLang engine in a disaggregated prefill/decode GPU topology, that the first failure of that stack was a confidentiality failure (one customer's prompts and partial generations surfacing in another customer's response) rather than an outage, and that it was shipped on launch day with a known pool/context mismatch that pre-launch testing checked only for HTTP status codes. As such the reliability risk is changing shape a second time, from rare-and-total to frequent-and-partial in August and now to silent tenant-isolation faults in AI serving, which is the failure mode a security vendor can least afford, although the blast radius was small (one model, 13 days, 155 responses, all to prompts above 681,280 tokens, no evidence of deliberate exploitation) and the remediation and coordinated disclosure were handled well. NET has no `## Conviction Triggers` section, so no named trigger fires; conviction and status are unchanged (Medium thesis).

## Summary

Cloudflare's post, by Kevin Flansburg and Michelle Chen and published 26 Oct 2026 at 22:01 UTC (27 Oct 09:01 Sydney), is a coordinated disclosure with the SGLang maintainers at RadixArk and the researcher, Gadi Evron of Knostic, who reported the issue through Cloudflare's HackerOne programme on 8 September. The model affected was `@cf/zai-org/glm-5.3`, Z.ai's agentic-coding model, which Cloudflare launched on Workers AI on 27 August with a 1,048,576-token context window while the KV cache pool (the GPU memory that holds the model's per-token keys and values) on its prefill GPUs had room for only 681,280 tokens. Cloudflare says it knew of the mismatch before launch but expected the engine to return an error for any prompt it could not hold, and because its long-context tests returned HTTP 200 with a streaming body and no error frames, it concluded the gap was harmless; the post concedes that testing validated response codes and performance, not model output or coherence.

The second cause sat in SGLang itself. When a prompt exceeded the pool, the scheduler marked it rejected and swapped the prompt for a one-token placeholder so it could drain through normal batch machinery, which on a single-node deployment ends with an error to the client. In disaggregated mode the admission queues on both prefill and decode checked whether a request had finished, not whether it had been rejected, so the rejected request was admitted, prefill ran a trivial pass on the placeholder, sent one page of KV to decode and signalled the transfer complete, and decode then attended over all the pages it had reserved for the full prompt, most of which still held earlier requests' data because pages are not zeroed between requests (a common performance choice that leaves ownership tracking to the engine). The client received a coherent HTTP 200 reply, faster than a full prefill should take, containing fragments of other users' GLM-5.3 sessions. The bug had been reported upstream by another user as issue #30233 on 6 July, which Cloudflare only noticed during the investigation, and a fix (#36988) had merged on SGLang `main` on 6 September for a related path but was not yet released.

Remediation came in two layers. The configuration fix aligned GLM-5.3 with the GLM-5.2 configuration, which freed enough GPU memory for the prefill pool to hold about 2.04 million tokens, roughly twice the context length, so a valid request can no longer reach the rejection path; the engine fix retires a rejected request at the disaggregation admission queue with its original error before any bootstrap, allocation or KV transfer, proposed upstream as #38704 and adopted in substance by the maintainers as #38935. Cloudflare took the model private 38 minutes after declaring an incident, rolled corrected prefill nodes 90 minutes after declaring, rebuilt the deployment with its patched engine and restored public access the same evening, then spent 11-19 September hardening every SGLang deployment it runs (deferred page release on both roles, bounded Mooncake transfer batches, a load balancer that no longer aborts requests mid-transfer, and a pre-ship check that KV pool size covers context length).

The post widens from the incident to a class of KV cache memory-safety bugs Cloudflare says it has been chasing for months: pages freed, reused or read while another task (generation, host offload, the transfer receiver, abort paths) or a remote prefill node over RDMA still holds a claim on them, with the result in every case being corrupted output or one user's data in another's response and no error raised. The forward plan is integrity checking at read time, page tags that change on reallocation and are verified before decode reads the cache, which a summer prototype ran at under 1% throughput and tail-latency cost but which Cloudflare disabled shortly after testing it on GLM-5.2 in mid-August for reliability reasons, and further out formal verification of the RDMA KV transfer protocol, borrowing from its DNS and consensus work. The SGLang team's companion post supplies the upstream view: the related aborted-transfer race affected default disaggregated configurations from the v0.4.x line in early 2025 until v0.5.21, the deferred-release fix cost throughput within ±2% (−0.38% in a separate sweep, not significant), and a deployer cannot tell after the fact whether exposure occurred because the corruption leaves no error or log line.

## Evidence

| Data point | Value | Tag |
|---|---|---|
| Model affected | `@cf/zai-org/glm-5.3` (Z.ai GLM-5.3) only; no other Workers AI model | [1×: blog.cloudflare.com] |
| Exposure window | 27 Aug 2026 (launch) to 9 Sep 2026, ~13 days | [2 sources: Cloudflare, LMSYS] |
| Responses affected | 155, all to prompts longer than 681,280 tokens | [1×: blog.cloudflare.com] |
| Evidence of deliberate exploitation | None found; timing and volume consistent with ordinary long-context use | [1×: blog.cloudflare.com] |
| Configured context length | 1,048,576 tokens | [2 sources: Cloudflare, LMSYS] |
| Prefill KV pool at launch | 681,280 tokens, ~65% of context | [2 sources]; ratio [est.] |
| Prefill KV pool after fix | ~2.04M tokens, ~2x context | [1×: blog.cloudflare.com] |
| Report received (HackerOne) | 8 Sep 2026 23:11 UTC (9 Sep 09:11 Sydney) | [1×: blog.cloudflare.com] |
| Verification begins | 9 Sep 08:00 UTC, ~8h49m after report | [est.] from timeline |
| Incident declared / reproduced | 13:22 UTC; leak reproduced on two independent accounts within 25 min | [1×: blog.cloudflare.com] |
| Model set private (HTTP 400) | 14:00 UTC, 38 min after declaration | [1×: blog.cloudflare.com] |
| Root cause identified / prefill nodes rolled | 14:35 / 14:52 UTC | [1×: blog.cloudflare.com] |
| Rebuilt with patched engine / restored | 19:04 / 19:40 UTC; report-to-restore ~20.5h | [1×: blog.cloudflare.com]; duration [est.] |
| Fleet-wide hardening | 11-19 Sep 2026, all production SGLang deployments | [1×: blog.cloudflare.com] |
| Upstream bug first reported | Issue #30233, 6 Jul 2026, ~7 weeks before GLM-5.3 launch | [1×: blog.cloudflare.com] |
| Upstream fix releases | v0.5.20 (#36988); v0.5.21 released 2 Oct; v0.5.22 released 19 Oct; operators told to run ≥ v0.5.22 | [2 sources: Cloudflare, LMSYS] |
| Public disclosure | 26 Oct 2026, 47 days after restore | [est.] from dates |
| Integrity-tag prototype | < 1% throughput and tail-latency cost; tested on GLM-5.2 mid-Aug, then disabled for reliability issues | [1×: blog.cloudflare.com] |
| Checksum/canary coverage gaps | Not yet covering GLM-5.3, GLM-5.3 Flash, DeepSeek V4 | [1×: blog.cloudflare.com] |
| Related race, affected versions (upstream) | Default disaggregated configs from v0.4.x (early 2025) to v0.5.21 (v0.5.22 for MORI) | [1×: lmsys.org] |
| Deferred-release fix cost | Throughput within ±2% over 21 runs on 2×H100; −0.38% (not significant) on 2×H200 | [1×: lmsys.org] |
| Cloudflare-authored or proposed upstream PRs named | #38704, #38961, #30899, #24226, #30937, #31357, #32564 | [web: blog.cloudflare.com, lmsys.org] |
| Customer notification, credits, regulatory filings | Not disclosed | [1×: blog.cloudflare.com] |

## Contradiction Check

- **Business Model §Workers AI ("Custom Infire engine (Rust-based, 80%+ GPU utilization)") is challenged on scope.** The thesis describes Workers AI as running on a proprietary engine, which is part of the 'physics moat plus own stack' argument; this post shows that at least the frontier long-context tier (GLM-5.3, and by implication GLM-5.2, both served in disaggregated prefill/decode with Mooncake RDMA) runs on open-source SGLang, with Cloudflare contributing patches upstream rather than owning the engine. That is a sensible engineering choice, since a community engine tracks new architectures faster than a house engine can, but it means the serving layer for the models customers most want is closer to a commodity that any operator of SGLang can also run, and differentiation in that tier rests on network distribution and bundling rather than engine IP. /sync should qualify the Infire line rather than delete it, since the post says nothing about which models Infire still serves.
- **Industry Context §AI Inference ("Cloudflare targets the latter", lightweight latency-sensitive inference at the edge) and the edge-GPU stranding Outstanding Question are challenged at the margin.** A 1M-token agentic-coding model served across separate prefill and decode GPU pools joined by RDMA is data-centre-style serving, the same pattern centralised providers use, which suggests Cloudflare is competing directly in the centralised open-model API tier as well as at the edge. That cuts both ways for the OQ: it is evidence that Workers AI GPUs are not stranded on small models only, and evidence that the incremental GPU spend is going into the tier where [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]] put open TaaS at sub-$30M/MW economics, which bears on Risk #2 (gross-margin trajectory) and the 70% floor.
- **Risk #10 (reliability / single point of failure) is extended, and the thesis's own wording, "the failure mode is changing shape", is confirmed in a new direction.** The stress test's kill trigger is a fourth multi-hour global outage, and this does not fire it; but the thesis lists only availability failures, and a cross-tenant data exposure in a security vendor's own AI product is a different category that belongs in the Risks list. The root-cause admission (a known pool/context mismatch, tests that checked status codes but not output) is a process gap of the kind the thesis already flags as correlated, not yet causally linked, with the May 2026 ~20% headcount cut; we should log it as a second datapoint for that correlation, not as proof.
- **Insight #2 and §Bull Case "Full-stack AI developer platform" are modestly supported on execution and challenged on trust.** Supported because the response was fast once the incident was declared (38 minutes to private, same-day restore, fleet-wide hardening within ten days), the disclosure is unusually transparent, and Cloudflare is a named, repeat contributor to the inference engine the open-model ecosystem runs on, which is developer-brand capital. Challenged because Firewall for AI and the agent security stack are sold on Cloudflare being the trustworthy intermediary, and the disclosure also reveals that the read-time integrity check which would have caught this class of bug was switched off in August for reliability, that checksum and canary coverage still excludes GLM-5.3, and that the report sat for almost nine hours before verification began.
- **Mental-model triggers for /sync:** Management & Culture [MC-6] bureaucratic entropy, as a hypothesis only, since a launch-day configuration gap caught by an outside researcher rather than internal testing is the type of evidence the lens asks for after a large cut; and Value Layer Monopoly, since the model-serving engine sits below Cloudflare's value layer and is shared with competitors, so the defensible residual in AI inference is distribution, identity and policy, consistent with the Insight #5 'enforcement and neutrality' read rather than a serving-engine moat.
- **Q3 print (5 Nov, after the US close) and Act IV falsifier are untouched.** The post discloses no customer count, notification process, credits or regulatory filing, and 155 responses over 13 days on one model is far below anything that shows up in revenue; the observable is whether management is asked about it on the call and whether enterprise Workers AI or AI Gateway commentary changes tone. Honest signal level: low for numbers, moderate for the thesis's description of how Workers AI is built and what kind of failures it can have.
- **Related vault context:** Workers AI as the host for small inline decision models ([[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]) and the move of embedding/rerank off the Workers AI bill into AI Search pricing ([[Research/2026-10-06 - NET - Cloudflare AI Search Starts Billing November 1 - news]]) both assume tenants trust the shared inference pool; the [[Research/2026-07-10 - NET - Stress Test]] flagged Workers as the gross-margin drag, and this note adds that the high-context tier is also the operational-risk concentration. Sector context sits in [[Sectors/Cybersecurity]], and the agent-security layer in [[Agentic Internet]] is where a trust deficit would bite first.

## Source Excerpts

> "Between August 27 and September 9, a small number of customers using the GLM 5.3 Workers AI model received responses that contained data from other customers' requests made to the same model shortly before theirs. In total, 155 responses were affected, all to prompts longer than 681,280 tokens."

> "We deployed GLM 5.3 with a 1,048,576-token context window, but the KV cache pool on our prefill GPUs only had room for 681,280 tokens. We were aware of this mismatch before launch."

> "This was one critical gap in our testing: we only validated HTTP response codes and engine performance at long contexts, without validating model output and coherence."

> "The client got HTTP 200 instead of HTTP 400. prompt_tokens matched the long prompt and the reply was coherent. It arrived faster than an 8-page prefill should take, and it contained content from other users' KV pages."

> "In our tests it cost under 1% in throughput and tail latency. We tested it on GLM 5.2 in mid-August, but disabled it shortly afterwards due to reliability issues."

> "This bug belongs to a class of KV cache memory-safety bugs that Cloudflare has been working to address for several months."

Also reported by: [SGLang / LMSYS coordinated post](https://www.lmsys.org/blog/2026-10-26-cf-security/) (mechanism of the related aborted-transfer race, affected version range, fix performance cost).
