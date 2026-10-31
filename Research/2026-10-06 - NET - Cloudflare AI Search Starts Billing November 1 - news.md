---
date: 2026-10-06
tags: [research, daily-intel-triage, news, Cloud Infrastructure, NET]
sector: Cloud Infrastructure
ticker: NET
source: 'https://ppc.land/cloudflare-ai-search-starts-billing-november-1-at-0-75-per-million-tokens/'
source_type: news
propagated_to: [NET, ESTC]
---

# Cloudflare AI Search Starts Billing November 1 at $0.75 per Million Tokens

## Thesis Delta

Consensus reads [[Theses/NET - Cloudflare]]'s AI developer platform two ways. Workers AI is the GPU-hungry gross-margin drag behind the 70% floor, and the Birthday Week agent products are pre-revenue Act IV optionality. The market has priced the cost side of AI on the platform. It has not seen a first-party AI product with Cloudflare's own price list. AI Search is that product. It went GA on October 1, 2026, and starts billing on **November 1, 2026**: $0.75 per 1M ingestion tokens, $2.00 per GB-month of storage, and $0.75 per 1k semantic queries. Unlike yesterday's Web Search API, which passes provider list prices through with no markup, this is Cloudflare's own rate card. It also folds Workers AI embedding and reranking, Browser Run crawling and index storage into one retrieval SKU. So Cloudflare is now selling retrieval, not GPU time, and is pricing indexed storage far above its own R2 object storage list. That is evidence of pricing power in a value-added layer, cutting against the thesis's framing of Cloudflare as a price-cutting wedge. It also means Cloudflare now carries embedding-model cost variance inside a flat per-token rate. The sharper non-consensus read: the first quarter with AI Search revenue is Q4 2026 (two billed months), not the Q3 print due in early November. Because embedding/reranking leaves the Workers AI bill, attribution across product lines gets murkier, not cleaner. NET has no `## Conviction Triggers` section, so there is no named-trigger touch. Conviction and status are unchanged (Medium thesis, Low holding).

## Summary

PPC Land reports that Cloudflare declared AI Search generally available on October 1, 2026, and set November 1, 2026 as the start of charges for the managed retrieval service. The source is a Cloudflare blog post by Gabriel Massadas, Nelson Duarte and Ashish Vinodkumar. AI Search, which launched as AutoRAG in open beta in April 2025, "combines Workers AI, Vectorize, R2, and Browser Run into a fully managed index and retrieval pipeline". Cloudflare uses it for its own blog and developer-docs search. The GA release adds native image embeddings (Qwen3-VL-Embedding, using Matryoshka Representation Learning to keep larger vectors cheap to store and fast to search), OCR for scanned PDFs, and a 10 MiB file cap (up from 4 MiB). Text-only embedding models still accept image queries by captioning them with ToMarkdown. A query is optionally rewritten, then embedded. Vector and keyword search run in parallel, results are fused and optionally reranked, and the top chunks are returned or passed to a generation model. Cloudflare's changelog adds that new instances default to hybrid search. PPC Land notes the post gives no figures on retrieval accuracy, latency or customer deployments, so the case for native image embeddings rests on Cloudflare's own description and a single bird photograph.

The commercial core is the price list. Preview pricing was announced at Agents Week in August 2026. At GA, billing goes live on November 1, with a reminder email promised beforehand (the docs say the week before). There are three charged elements: content ingested, data stored and queries run. Parsing, chunking, embedding with Workers AI models, keyword indexing and reranking are included, with "no instance hours, no capacity units and no monthly minimums". Ingestion is one per-token rate whichever Workers AI embedding model is chosen. Switching to a multimodal model leaves the rate unchanged unless images are processed (+$0.50 per 1M tokens, which also covers OCR). The one change from preview: the free allotment now holds 1,000 semantic plus 1,000 full-text queries, replacing a shared pool of 2,000. PPC Land frames the schedule as making site-search and product-discovery costs computable from content volume and traffic, unlike capacity-based plans. It notes that the post does not say which Workers AI models count as "select" for free embedding and reranking. Cloudflare lists three undated next steps: video and audio ingestion, a keyword-search engine refactor for large data stores "where the current implementation has limits", and simpler ways to index websites already on Cloudflare so AI agents can "discover, explore, and consume content".

## Evidence

| Data point | Value | Provenance |
|---|---|---|
| GA date | October 1, 2026 (Birthday Week day themed "Bringing more of the developer stack to Cloudflare") | [3 sources: ppc.land, blog.cloudflare.com, developers.cloudflare.com] |
| Billing start | November 1, 2026; reminder email the week before | [web: developers.cloudflare.com] |
| Preview pricing first shown | August 2026 Agents Week | [web: blog.cloudflare.com] |
| Base ingestion | $0.75 per 1M tokens | [3 sources] |
| Image processing / OCR add-on | +$0.50 per 1M tokens | [3 sources] |
| Stored data | $2.00 per GB-month | [3 sources] |
| Semantic (vector + hybrid) queries | $0.75 per 1k queries | [3 sources] |
| Full-text queries | $0.10 per 1k queries | [3 sources] |
| Free monthly allotment (all Workers plans) | 5M ingestion tokens (single pool, text + image), 10 GB, 1,000 semantic + 1,000 full-text queries | [web: developers.cloudflare.com] |
| Preview-to-GA change | Shared 2,000-query free pool split into 1,000 + 1,000 | [web: blog.cloudflare.com] |
| Included in price | Parsing, chunking, Workers AI embedding + reranking, keyword indexing, storage, vector indexing, Browser Run crawling | [web: developers.cloudflare.com] |
| Billed elsewhere | Generation, query rewriting, third-party models (via account/AI Gateway) | [web: developers.cloudflare.com] |
| Token counting | cl100k_base on final chunks; chunk overlap counted in every chunk | [web: developers.cloudflare.com] |
| File size caps | 10 MiB text/code and OCR PDFs (from 4 MiB); 4 MiB other formats | [web: developers.cloudflare.com] |
| Instances per account | 100 Free / 5,000 Paid | [web: developers.cloudflare.com] |
| Files per instance | 100,000 Free / 1M Paid (500K with hybrid search) | [web: developers.cloudflare.com] |
| Crawl limit | 500 pages/day Free; unlimited Paid | [web: developers.cloudflare.com] |
| Multimodal embedding models | Qwen3-VL-Embedding-2B; Gemini Embedding 2 | [web: developers.cloudflare.com] |
| 1M semantic queries at list | $750 (full-text: $100), before free allotment | [web: ppc.land] |
| R2 object storage list (thesis) | $0.015 per GB-month | [web: thesis note] |
| AI Search storage vs R2 list | ~133x per GB (indexed vectors + keyword index vs raw objects; not like-for-like) | [est.] |
| Illustrative customer: 1M semantic queries + 100 GB/month | ~$929/month, ~$11.2k/yr after free allotment | [est.] |
| Customers of that size needed for 1% of FY26 guide ($2.87B) | ~2,600 | [est.] |
| Disclosed AI Search revenue, users or accuracy/latency | None | [web: ppc.land] |

## Contradiction Check

**Challenges, at the margin, the thesis's "wedge" framing in Key Non-consensus Insights #1 and #3 of [[Theses/NET - Cloudflare]].** The thesis treats Cloudflare's pricing as a weapon aimed at hyperscaler margins: R2 at $0.015/GB-month with zero egress, and Workers at $0.50 per million requests. AI Search shows the other half of the playbook. Indexed storage sells at $2.00 per GB-month, roughly 133x Cloudflare's own R2 list [est.]. The two are not the same product, because vectors and keyword indexes inflate stored size, but the gap shows Cloudflare is willing to price a bundled, value-added layer at a premium over the commodity storage underneath it. Removing the old R2 bucket from the website-crawl path (pages "now live in built-in storage") moves that storage from a $0.015 SKU into a $2.00 SKU. Read bullishly, Cloudflare can capture a value-added margin on retrieval, which is the "unit economic margin" argument from the [[Research/2026-06-09 - NET - Cloudflare 2026 Investor Day - deep-dive]] working at product level. The bear read is that a premium storage rate invites competition on the retrieval layer, where the thesis has no moat claim.

**Bears on Risk #2 (gross margin) and the GPU-margin Outstanding Question, in both directions.** Embedding and reranking with "select" Workers AI models are included in a single per-token ingestion rate "whichever Workers AI embedding model you pick". The multimodal Qwen3-VL embedder runs on Workers AI (`@cf/qwen/qwen3-vl-embedding-2b`), though the source does not say whether it is on the "select" free list, while Gemini Embedding 2 is a third-party model billed separately. So for in-house models Cloudflare, not the customer, absorbs differences in model cost. If customers pick heavier multimodal embedders, AI Search's GPU cost per token rises while price stays at $0.75. On the other side, token counting on post-chunk text with overlap counted twice is a quiet billing uplift over raw corpus size. The docs also say included embedding/reranking "does not appear on your Workers AI bill", which moves GPU consumption out of Workers AI revenue and into AI Search revenue. For Outstanding Question #1 (revenue mix), this is a new metered line with no disclosure and a reclassification that makes Workers AI harder to read on its own. The question narrows nowhere.

**Fits Risk #7 / AI Inference §Industry Context (bifurcation): light, latency-tolerant inference at the edge.** Embedding and reranking are small-model, high-volume workloads, the "light inference" leg the bifurcation thesis needs. Cloudflare bundles them rather than selling them as GPU time. That is consistent with edge GPUs being monetised through products rather than raw inference, but it is not evidence of scale. No usage figure is given.

**Does not touch the surviving falsifier in §Mental Models "Disconfirming check" (Act IV revenue undisclosed).** AI Search is developer-platform revenue, not crawl or agent-payment revenue. Timing matters for the Catalysts entry "Earnings cadence": the Q3 2026 print expected early November (guided $736–737M) contains zero billed AI Search revenue. Q4 2026 holds two billed months, and the generous free tier means most small projects pay nothing. The illustrative maths (~$11.2k/yr for a 1M-query, 100 GB customer; ~2,600 such customers for 1% of the FY26 guide [est.]) says AI Search alone is not a FY27 revenue swing factor. Its value to the thesis is as a paid-conversion hook for the 7.4M-developer base (Insight #4, self-serve "every feature for everyone"), with no minimums or capacity units to buy.

**Bridges to Act IV via the undated roadmap item.** "Simpler ways to enable AI Search and create indexes for websites already running on Cloudflare" so that "AI agents can discover, explore, and consume content" is a hypothesis-grade link between the supply side (crawl controls and Pay Per Use, [[Research/2026-09-04 - NET - AI Crawler Defaults Block Training Agents Sep15 - news]], [[Research/2026-10-01 - NET - Cloudflare Monetization Gateway Closed Beta - news]]) and a Cloudflare-hosted index of publisher content. PPC Land traces AI Index (private beta, September 2025) to AI Search technology. If Cloudflare indexes the ~20% of the web it fronts and meters agent queries against it, the retrieval rate card becomes an Act IV price list. Nothing in the source dates or sizes that, so it stays a watch item under [[Macro & Technology/Agentic Internet]].

**Weak match: [[Theses/ESTC - Elastic]].** The ESTC thesis holds that greenfield RAG switching costs are low and "the vector specialists still get the greenfield meeting". It also lists Azure AI Search among hyperscaler-native retrieval threats. Cloudflare AI Search adds another free-tier, self-serve hybrid retrieval option aimed at exactly that greenfield slot. The published limits (1M files per instance, 500K with hybrid; keyword engine "has limits" at large data stores) do not contest ESTC's claimed edge in petabyte-scale hybrid search with document-level security. Read for ESTC: more pressure on the low end, none on the core.

**Mental-model triggers (for $sync):** [[Lens - Value Layer Monopoly]]: the retrieval bundle is priced as a value layer (indexed storage at ~133x object storage [est.]), the opposite of the zero-markup choice in the Web Search API. Hypothesis: Cloudflare takes margin where it owns the integrated pipeline and goes to zero where it aggregates third parties. [[Generalist - Overview]] cohort economics: free allotment on all Workers plans → metered usage with no minimums is the land-and-expand mechanism the thesis credits for 80,000+ paying-customer net adds. **Low-signal caveat:** this is a dated monetisation event for a minor product line. It confirms that pricing power exists in a bundled layer and that a first-party AI revenue line starts on a known date, but it brings no volume and does not move the valuation debate. Sector: [[Sectors/Cybersecurity]] (thesis sector); soft-dup distinction vs [[Research/2026-10-05 - NET - Cloudflare Web Search API Agent Pricing - news]] stated above.

## Source Excerpts

> "Cloudflare declared AI Search generally available on October 1, 2026, and set November 1, 2026 as the date on which charges begin for the managed retrieval service." [web: ppc.land]

> "AI Search pricing is designed, so you can estimate your bill before you index a single file. You pay for three things: the content you ingest, the data you store, and the queries you run." [web: blog.cloudflare.com]

> "Ingestion pricing is based on one rate per token with whichever Workers AI embedding model you pick, and tokens are counted the same way for every model." [web: blog.cloudflare.com]

> "Workers AI embedding and reranking usage is included in AI Search usage and does not appear on your Workers AI bill or in your AI Gateway logs." [web: developers.cloudflare.com]

> "Because chunk overlap repeats text between neighboring chunks, overlapping text is counted in each chunk it appears in." [web: developers.cloudflare.com]

> "Arithmetic on the published rates puts one million semantic queries at $750 and one million full-text queries at $100 before any free allotment is applied. The post does not say which Workers AI models count as 'select' for free embedding and reranking." [web: ppc.land]

> "The post gives no figures on retrieval accuracy, latency or customer deployments." [web: ppc.land]

Also reported by: [Cloudflare Blog — AI Search is now generally available](https://blog.cloudflare.com/ai-search-ga/) · [Cloudflare Docs — AI Search limits & pricing](https://developers.cloudflare.com/ai-search/platform/limits-pricing/) · [Cloudflare Changelog — AI Search is generally available](https://developers.cloudflare.com/changelog/post/2026-10-01-ai-search-generally-available/) · [Cloudflare Blog — Everything we launched during Birthday Week 2026](https://blog.cloudflare.com/birthday-week-2026-wrap-up/)
