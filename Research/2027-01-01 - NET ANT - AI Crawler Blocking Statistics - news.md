---
date: 2027-01-01
tags: [research, cybersecurity, agentic-ai, NET, ANT]
sector: Cybersecurity
ticker: NET
source: 'https://growthfixy.com/blog/ai-crawler-blocking-statistics'
source_type: news
propagated_to: [ANT, NET]
---

# AI Crawler Blocking Statistics

*GrowthFixy research, published 30 December 2026. Primary holding: [[Theses/NET - Cloudflare]] (Medium in [[Live Portfolio]]); secondary holding: [[Theses/ANT - Anthropic]] (Full).*

## Thesis Delta

Consensus treats Cloudflare's dominance of AI crawler blocking as bargaining power that it can convert into crawl fees → this source implies that Cloudflare does host most declared GPTBot blocks, but blocking itself remains a minority practice concentrated among larger sites, and many sites that restrict training still admit AI search crawlers in exchange for citations. We therefore read the data as support for Cloudflare's distribution of AI crawl controls in [[Theses/NET - Cloudflare]], with no new evidence for pay-per-crawl revenue, and as a broadly symmetrical access constraint for OpenAI and [[Theses/ANT - Anthropic]].

**Conviction-trigger touches (flag only):** none directly. [[Theses/NET - Cloudflare]] still has no registered `## Conviction Triggers` section; its live disconfirming check under §Mental Models is whether Act IV revenue remains undisclosed by the 2027 guidance. Nothing in the article bears quantitatively on the compute, revenue or licensing conditions in [[Theses/ANT - Anthropic#Conviction Triggers|ANT Conviction Triggers]]. We propose no change to conviction or status.

## Summary

GrowthFixy argues that websites increasingly distinguish between AI crawlers that collect training data and those that send visibility back to the site, and that published estimates of AI blocking differ mainly because each study uses a different denominator. In its own check of 100 well-known SaaS, marketplace and consumer-technology domains on 30 December 2026, including HubSpot, Stripe, Shopify, Notion, GitHub and Coinbase, OpenAI's GPTBot and Anthropic's ClaudeBot were the most frequently blocked crawlers, while OAI-SearchBot, which finds pages cited in ChatGPT search answers, was blocked less often. The article advises most small businesses to block training crawlers if they care about content reuse and to keep allowing OAI-SearchBot and PerplexityBot so that AI answer engines can still cite them. It points out that blocking GPTBot only opts a site out of training crawls and does not remove it from ChatGPT search.

GrowthFixy attributes the spread between studies to website popularity: large, popular sites block far more than the long tail, where a survey of random small businesses found very few sites blocking GPTBot by name. It adds Cloudflare as a second explanation, because Cloudflare's managed robots.txt writes blocks for many sites at once, and cites StackScan as attributing 84% of GPTBot blocks to Cloudflare-served sites. That sentence is the article's only mention of Cloudflare. It does not say how many of those blocks were actually written by the managed feature, how many Cloudflare-served sites it scanned, or what share of its own SaaS blocks occurred on Cloudflare. The article reports no payments, licensing terms or prices. GrowthFixy discloses that it wrote the piece with AI help, and the page promotes its own AI crawler checker and subscription; the StackScan, InfraRabbit, nfw.run and SpiderHead findings are relayed without links in the body text.

## Evidence

### GrowthFixy sample, 30 December 2026

| Crawler | Job | Named in robots.txt | Blocks whole site | Provenance |
|---|---|---|---|---|
| GPTBot | OpenAI training | 27% | 16% (16 of 100 domains) | [web: growthfixy.com] |
| ClaudeBot | Anthropic training | 25% | 16% (16 of 100 domains) | [web: growthfixy.com] |
| Google-Extended | Gemini training | 22% | 13% | [web: growthfixy.com] |
| PerplexityBot | Perplexity search | 21% | 13% | [web: growthfixy.com] |
| OAI-SearchBot | ChatGPT search | 21% | 12% | [web: growthfixy.com] |
| ChatGPT-User | User-triggered fetch | 19% | 11% | [web: growthfixy.com] |
| CCBot | Common Crawl | 16% | 10% | [web: growthfixy.com] |
| All domains | Readable robots.txt served | — | 92 of 100 domains | [web: growthfixy.com] |
| Domains naming GPTBot or ClaudeBot without a site-wide block | Difference between named and whole-site columns | 11 domains for GPTBot; 9 for ClaudeBot | — | [est.] |
| Blocking rates among domains with readable robots.txt | 16 and 12 divided by 92 | — | 17.4% for GPTBot and ClaudeBot; 13.0% for OAI-SearchBot | [est.] |

### Third-party studies cited by GrowthFixy

| Study | Denominator | GPTBot blocking | Provenance |
|---|---|---|---|
| StackScan, web-wide crawl, date not given | 90.8M sites with a robots.txt | 6.88% | [1×: StackScan via growthfixy.com] |
| InfraRabbit, daily scan 27 December 2026 | Readable top-10,000 sites | 16.4% | [1×: InfraRabbit via growthfixy.com] |
| nfw.run, date not given | 1,321 random small business sites | 1.5% block GPTBot by name | [1×: nfw.run via growthfixy.com] |
| StackScan, Cloudflare attribution | Sites blocking GPTBot | 84% attributed to Cloudflare-served sites | [1×: StackScan via growthfixy.com] |
| SpiderHead, date not given | Sites blocking GPTBot | 65.6% still allow OAI-SearchBot | [1×: SpiderHead via growthfixy.com] |
| Implied web-wide counts | 6.88% of 90.8M | ~6.2M sites block GPTBot; ~5.2M on Cloudflare-served sites, if StackScan's attribution uses the same population | [est.] |

### Methodology

| Item | Detail |
|---|---|
| Collection | One HTTPS request per domain for each of /llms.txt and /robots.txt, plus DNS-over-HTTPS lookups for SPF, DMARC, MX and DKIM on 8 common selectors; no llms.txt or DNS results reported in this article [web: growthfixy.com] |
| Blocking definition | The named bot's robots.txt group contained `Disallow: /` [web: growthfixy.com] |
| Sample and refresh | SaaS-heavy convenience sample of 100 named domains; authors expected higher rates than top-10,000 studies; per-domain data retained for monthly refreshes [web: growthfixy.com] |

### Comparison with prior vault evidence

| Item | Figure | Provenance |
|---|---|---|
| Cloudflare figures around 15 September 2026 defaults | 17% of sites restrict AI training; fewer than 1% block search crawlers; mixed-use crawlers 36.6% of verified crawler traffic | [web: blog.cloudflare.com, via [[Theses/NET - Cloudflare]] §Industry Context] |
| Cloudflare footprint | More than 20% of the internet per Q3 10-Q; CFO cited ~30% | [web: Cloudflare 10-Q via [[Theses/NET - Cloudflare]] §Key Non-consensus Insights] |
| Cloudflare Radar, November 2026 | Search crawlers ~19% and training crawlers ~18% of verified bot requests; real-time AI agents only 1% | [web: blog.cloudflare.com] via [[Research/2026-12-27 - NET ANT SPCX - Cloudflare Radar 2026 Shows Bots at 60 Percent of HTML Requests and Claude Leading Agents - news]] |
| Act IV monetisation | First revenue in Q3 2026, undisclosed size, from OpenAI paying for Cloudflare Signals; nothing disclosed for pay-per-crawl or x402 | [web: Cloudflare Q3 2026 results, via [[Theses/NET - Cloudflare]] §Catalysts] |

## Portfolio Implications

**NET (Medium).** Cloudflare hosts a far larger share of GPTBot blocks than its own estimate of its share of the internet, which fits the thesis view that many publishers leave crawler policy to Cloudflare. A provider that can change robots.txt across many sites can create scarcity for AI labs without negotiating with each publisher, and that is the strongest positive reading for [[Macro & Technology/Agentic Internet]]. The same mechanism weakens the inference from blocking counts to publisher demand: if many restrictions come from a managed setting, the 84% figure measures Cloudflare's adoption and defaults as much as publishers' willingness to sell access. The article cannot separate those cases.

The content that sites continue to leave open limits how much of the web Cloudflare can turn into a paid toll. Most of the popular domains GrowthFixy checked did not block either major training crawler, and the random small business sites in the nfw.run sample rarely blocked GPTBot, which matters for the long tail on Cloudflare's free tier, part of the context in [[Sectors/Cybersecurity]]. Sites that want AI citations have a reason to keep search crawlers free, which pushes any charge toward training access, as Cloudflare's September 2026 split into Search, Training and Agent controls already assumes. The February 2027 Q4 print and FY27 guidance remain the test, and the evidence we would need is a sized Act IV revenue line, a second paying lab beyond OpenAI, and publisher adoption of paid terms.

**ANT (Full).** Anthropic is on the buying side of this relationship. ClaudeBot and GPTBot were each blocked by 16 domains in the SaaS sample, so the article shows no particular hostility toward Anthropic relative to OpenAI, although it does not reveal whether the same domains blocked both. Declared restrictions are concentrated on popular sites, while the long tail remains largely open. OpenAI has an additional route through Cloudflare Signals, which it has paid for since Q3 2026, and Cloudflare's page-insights sharing becomes default-on for existing sites on 15 January 2027 with OpenAI as the only named recipient. Anthropic may therefore have to pay Cloudflare for comparable discovery data, a possible incremental cost within [[Sectors/Frontier AI Model Labs]].

**Measurement limits.** GrowthFixy counted only site-wide disallows in the group named for a specific bot, so firewall blocks, partial path restrictions and wildcard rules could be missed, and a crawler can ignore a published disallow. None of the cited studies gives a time series, so the article cannot show whether blocking rose after Cloudflare's September defaults.

## Contradiction Check

- **[[Theses/NET - Cloudflare]] §Key Non-consensus Insights #5** (the defensible residual is enforcement and neutrality, not the payment rail): supports the enforcement premise. StackScan places 84% of GPTBot blocks on Cloudflare-served sites, well above Cloudflare's stated share of the internet. It does not address monetisation, and the robots.txt entries measured here are declared preferences rather than proof that Cloudflare stopped any request.
- **[[Theses/NET - Cloudflare]] §Bear Case, novel revenue streams, and §Risks #8** (agentic traffic has arrived faster than revenue): slightly strengthens the bear case's caution. The headline concentration applies to a web-wide GPTBot blocking rate of 6.88%, and GrowthFixy itself recommends leaving search crawlers open. Publishers appear to value citation traffic, which reduces the share of AI access that Cloudflare can make scarce.
- **[[Theses/NET - Cloudflare]] §Industry Context → Value Chain Position and §Catalysts** (17% of sites restricted AI training at the September 2026 launch): consistent in direction but not comparable as a trend. GrowthFixy's 16% and InfraRabbit's 16.4% are close to Cloudflare's September figure, while StackScan's 6.88% is much lower. Because the denominators differ, we should not record any of these as evidence that adoption of training restrictions stalled or grew.
- **[[Theses/NET - Cloudflare]] §Outstanding Questions** (is Cloudflare's discovery-signal feed neutral across AI search engines?): adds modest context. Some 65.6% of GPTBot-blocking sites in SpiderHead's data still allow OAI-SearchBot, consistent with the recorded assumption that search-lane crawling stays open and that paid access, if any, sits in training and agent lanes. The article says nothing about whether Cloudflare offers Anthropic the same discovery data as OpenAI.
- **[[Theses/ANT - Anthropic]] §Key Non-consensus Insights #2** (margins depend on revenue per model generation relative to the training bill): no material change. Wider blocking could raise training-content costs, but the identical GPTBot and ClaudeBot rates do not show Anthropic losing ground to OpenAI.
- **Mental models (hypotheses):** [[Lens - Value Layer Monopoly]] §2, the layer-ownership question left open after the first Act IV revenue: declared training restrictions are concentrated on Cloudflare, yet the only disclosed payer remains a lab buying crawl efficiency. [[Macro & Technology/Agentic Internet]]: protocol value accrues to the network rather than the protocol author, and Cloudflare derives influence here by setting defaults within the open robots.txt convention.
- **What would settle it:** evidence would favour the bullish monetisation case if Cloudflare discloses paid crawl or per-use revenue, or a second paying lab, with its February 2027 results, and if GrowthFixy's next monthly scans show rising training blocks. It would weaken that case if blocks remain confined to a small minority of sites, or if Cloudflare's 15 January 2027 expansion of free page-insights sharing spreads access further without a paid tier.

## Source Excerpts

> "Cloudflare's managed robots.txt also writes blocks for many sites at once — StackScan attributes 84% of GPTBot blocks to Cloudflare-served sites."

> "This is a SaaS-heavy convenience sample, not the whole web: rates will run higher than top-10,000 studies."
