---
date: 2026-10-05
tags: [research, daily-intel-triage, news, Cloud Infrastructure, NET]
sector: Cloud Infrastructure
ticker: NET
source: 'https://ppc.land/cloudflare-web-search-for-ai-agents-costs-0-25-to-7-per-1-000-requests/'
source_type: news
propagated_to: [NET]
---

# Cloudflare Web Search for AI Agents Costs $0.25 to $7 per 1,000 Requests

## Thesis Delta

Consensus reads every Act IV launch on [[Theses/NET - Cloudflare]] from the publisher side: crawlers get blocked, crawls get priced, and the bear case is that disclosed Act IV revenue is still $0. The headline "$0.25 to $7 per 1,000 requests" will be read as a new Cloudflare price. It is not. These are the three providers' own list prices, which Cloudflare passes through **with no markup**. What the Web Search API (launched October 2, 2026, Birthday Week) actually adds is a **buy-side choke point**. Agent developers now buy live-web grounding through AI Gateway credits, logs and access controls. In return, every search supplier must meet Cloudflare's Verified-bot rules and attach a source link to each result. That is the thesis's Insight #5 claim, that "the defensible residual is enforcement and neutrality, not the rail", extended from the sell side (publishers) to the demand side (agents buying search). The cost is that this launch defers monetization rather than delivering it: no take-rate, no volume, no beta/GA status and no plan eligibility are disclosed. So the sole surviving falsifier, Act IV revenue still undisclosed, is untouched. NET has no `## Conviction Triggers` section, so there is no named-trigger touch. Conviction and status are unchanged (Medium thesis, Low holding).

## Summary

On October 2, 2026, Cloudflare published a Birthday Week post by Michelle Chen, Sam Else and Gabriel Massadas introducing a **Web Search API inside AI Gateway**. It routes AI-agent queries to three launch partners: **Ceramic.ai** (the default), **Exa** and **Linkup**. The pitch starts from a concrete failure mode. An agent that needs a live page usually guesses the URL and curls it, so fetches often come back as 404 errors. Models are also frozen at a training cutoff. Search-first grounding (the retrieval half of RAG) injects fresh, structured web snippets into context. PPC Land's write-up (the source here) adds the documentation detail, last updated October 2, 2026. Calls go through a REST POST to `/ai/websearch/` or a Workers binding `env.AI.websearch()`. Queries are 1–1,024 characters, with 1–10 results (default 10). Each provider's output is normalized to one result shape, so switching suppliers means changing a single parameter. Billing has two paths. Searches can draw down **AI Gateway credits at each provider's list API price, with no Cloudflare markup**, or run under **BYOK**, where the provider bills the customer directly and Cloudflare credits drop out. Partners that support Zero Data Retention are flagged.

The second half of the argument is policy, not plumbing. Inclusion is conditional. Each provider's crawler must meet Cloudflare's published **Verified bots** requirements (identify itself, respect robots.txt), and every result must link to the crawled content's location. PPC Land places this inside Cloudflare's longer enforcement arc: Robotcop in Dec 2024, pay per crawl and Web Bot Auth in Jul 2025, the July 2026 narrowing of the Verified label, Bot Preference Sync in Aug 2026, and the Sep 15, 2026 default blocking of training and agent crawlers on ad-carrying pages. It also notes that Cloudflare is **not building an index**. It is putting a billing, logging and policy layer over three third-party indexes, in contrast with Microsoft's Web IQ (built on Bing's index) and Brave's $5 per 1,000 Search API. The article lists what the post leaves open: beta vs GA, plans and regions, latency or quality figures, how crawler compliance is checked or enforced after a lapse, which Search/Agent/Training category the providers' crawlers fall into, and any date for the promised native **Server Tools** (web search as a built-in AI Gateway tool). Cloudflare's post says nothing about publisher payments, even though Ceramic.ai is already a pay-per-query publisher-payment partner from July 1, 2026.

## Evidence

| Data point | Value | Provenance |
|---|---|---|
| Launch date | October 2, 2026 (Birthday Week) | [web: ppc.land] |
| Launch providers | Ceramic.ai (default), Exa, Linkup | [web: blog.cloudflare.com] |
| Ceramic.ai list price | $0.25 per 1,000 requests | [web: developers.cloudflare.com] |
| Linkup list price | $5.00 per 1,000 requests (`fast` depth, raw results) | [web: developers.cloudflare.com] |
| Exa list price | $7.00 per 1,000 requests (`auto` search, highlights) | [web: developers.cloudflare.com] |
| Cheapest-to-dearest spread | 28-fold (products not like-for-like) | [web: ppc.land] |
| Cloudflare markup on credits | None (provider list price) | [web: developers.cloudflare.com] |
| Zero Data Retention | Ceramic.ai yes, Linkup yes, Exa no | [web: developers.cloudflare.com] |
| Ceramic.ai index size | >40 billion pages; descriptions up to 8,000 characters | [web: developers.cloudflare.com] |
| Query length / result cap | 1–1,024 characters / 1–10 results (default 10) | [web: ppc.land] |
| 20-search agent task cost at list | ~$0.005 to ~$0.14 (excludes tokens, volume terms) | [web: ppc.land] |
| Per-search unit cost at list | $0.00025 (Ceramic) to $0.007 (Exa) | [est.] |
| Brave Search API comparator | $5 per 1,000 requests | [web: ppc.land] |
| Microsoft Bing Search API retirement | August 11, 2025; replacement priced 40%–483% higher | [web: ppc.land] |
| Microsoft Web IQ launch | June 2, 2026 | [web: ppc.land] |
| Bots share of HTML requests (early Jun 2026) | 57.4%; training crawlers 50.6%, search crawlers 10.7% | [1×: ppc.land citing Cloudflare] |
| Perplexity undeclared crawler (2025) | 3–6M daily requests vs 20–25M declared | [1×: ppc.land citing Cloudflare] |
| Crawl-to-referral ratio range (Jul 2026 dashboard) | 118 to nearly 50,000 fetches per visit | [1×: ppc.land citing Cloudflare] |
| AI Gateway spend limits | Public beta June 5, 2026 | [web: ppc.land] |
| Supplier conditions | Verified-bot compliance + source link on every result | [web: blog.cloudflare.com] |
| Server Tools (built-in web search) | "Coming soon", undated | [web: blog.cloudflare.com] |
| Disclosed Cloudflare take-rate / volume / GA status | None | [web: ppc.land] |

## Contradiction Check

**Supports [[Theses/NET - Cloudflare]] Key Non-consensus Insight #5 (enforcement and neutrality as the defensible residual), and extends it to a new lever.** Until now, the vault's evidence for the enforcement residual has been supply-side. Crawler defaults ([[Research/2026-09-04 - NET - AI Crawler Defaults Block Training Agents Sep15 - news]]), the Disallow AI Training / accountable mixed-use path ([[Research/2026-09-17 - NET - Cloudflare Search vs AI Training Crawl Controls - news]]) and Monetization Gateway sellers ([[Research/2026-10-01 - NET - Cloudflare Monetization Gateway Closed Beta - news]]) are all Cloudflare acting on behalf of origins. This launch is the first time Cloudflare uses **its distribution to agent developers** to set conduct terms for search suppliers. To get AI Gateway traffic, a search index must run a Verified-bot crawler and attribute sources. If that scales, the classifier-plus-standard position becomes a two-sided gate: publishers set rules at the edge, and agent builders buy only from compliant suppliers. That is more defensible than the x402 rail, which AWS cloned in CloudFront per the thesis's Value Layer Monopoly §2 falsifier.

**Does not touch, and slightly sharpens, the surviving falsifier in §Mental Models "Disconfirming check" (Act IV revenue still undisclosed).** The pricing is pass-through at list with no markup, so Cloudflare's direct economics from this product are not visible. At most it gets AI Gateway credit balances and stickiness, which the source does not quantify. The unit math also bounds the Outstanding Question on novel-revenue TAM in the same direction as the x402 sizing (~$41.2M lifetime, ~26c average). A search at list costs $0.00025–$0.007 [est.], and a 20-search agent task costs half a cent to 14 cents. Even if Cloudflare later took a margin, grounding spend per agent task is tiny. Materiality needs agent volume orders of magnitude above today's, which is the thesis's existing timing risk (Risk #8, novel revenue streams), not a new one.

**Partner concentration supports the [[Research/2026-07-10 - NET - Stress Test]] critique of non-marquee counterparties.** Ceramic.ai is now (1) a July 1 pay-per-use / pay-per-query publisher partner (with You.com), (2) one of four production sellers in the Sep 30 Monetization Gateway closed beta, and (3) the default Web Search provider. The recurring name is a startup index, not OpenAI, Anthropic or Google. Read bullishly, Cloudflare is assembling a closed loop: agent spend arrives through AI Gateway credits, goes to Ceramic search, and Ceramic pays publishers per cited result. But the October 2 post explicitly says nothing about publisher payments, so the loop is a hypothesis, not a disclosed flow.

**Risk #4 (hyperscaler response) and Risk #11 (Google retaliation) are both live here.** Cloudflare owns no index, so the product is an aggregation and policy layer that Microsoft (Web IQ on Bing) or AWS could match commercially. The differentiator is the Verified-bot standard, not the search. On Risk #11, the post does not say whether the providers' crawlers are classified as Search, Agent or Training. That classification decides whether they are admitted by default on newly onboarded ad-carrying domains under the Sep 15 regime, the dated observable in §Value Chain Position. A Cloudflare-sold search product whose own suppliers were blocked by Cloudflare defaults would be an awkward conflict. Watch for that disclosure.

**Mental-model triggers (for $sync):** Value Layer Monopoly §4, layer economics. Cloudflare chose zero markup on the search layer and placed the residual in control-plane position (credits, logs, supplier standards), consistent with the existing hypothesis that "the protocol itself is worth ~zero to own". Generalist, platform aggregation: normalizing three indexes to one schema makes suppliers interchangeable on a parameter, which shifts bargaining power to the gateway. **Low-signal caveat:** for the book this is incremental product evidence for an already-logged thesis leg, not a revenue or adoption datapoint. It confirms direction and challenges nothing new on valuation. Macro link: [[Macro & Technology/Agentic Internet]] (layer 1 interception / layer 5 payments; search grounding is a new agent-demand surface). Sector: [[Sectors/Cybersecurity]].

## Source Excerpts

> "Cloudflare on October 2, 2026 released a Web Search API inside AI Gateway, sending queries from AI agents to Ceramic.ai, Exa or Linkup and obliging each provider's crawler to meet the company's verified-bot rules." [web: ppc.land]

> "When you pay with AI Gateway credits, each search is billed at the provider's list API price, with no additional markup. If you bring your own key, the provider bills you directly under your own agreement with them." [web: developers.cloudflare.com]

> "The crawler used by the web search provider must comply with Cloudflare's publicly stated requirements for 'Verified bots' … and web search responses must include a link to the location of crawled content." [web: blog.cloudflare.com]

> "Cloudflare is not building an index for this product. It is placing a billing, logging and policy layer over three third-party indexes." [web: ppc.land]

> "For scale, an agent task that runs 20 searches would cost between half a US cent and 14 cents at list prices." [web: ppc.land]

> "The post does not say whether the product is in beta or generally available, which plans can use it or where." [web: ppc.land]

Also reported by: [Cloudflare Blog — Introducing Web Search API via AI Gateway](https://blog.cloudflare.com/introducing-web-search-api/) · [Cloudflare Docs — Web Search API providers](https://developers.cloudflare.com/web-search/providers/)
