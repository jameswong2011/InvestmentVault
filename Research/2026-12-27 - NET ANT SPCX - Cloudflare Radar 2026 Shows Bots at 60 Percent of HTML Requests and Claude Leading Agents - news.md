---
date: 2026-12-27
tags: [research, cybersecurity, agentic-ai, NET, ANT, SPCX]
sector: Cybersecurity
ticker: NET
source: 'https://infoq.com/news/2026/12/cloudflare-radar-2026'
source_type: news
propagated_to: [ANT, NET, SPCX]
---

# Cloudflare Radar 2026

## Thesis Delta

Consensus, as carried in [[Theses/NET - Cloudflare]] §Key Non-consensus Insights #2 and [[Macro & Technology/Agentic Internet]] §Why now, reads Cloudflare's non-human traffic share (above 50% in May 2026, ~68% by mid-November) as the agentic internet arriving. This source implies a narrower reading: bots were around 60% of HTML requests in 2026, but real-time AI agents were only 1% of verified bot requests in November, against ~19% for search crawlers and ~18% for AI training crawlers. Claude's lead, 50% of AI agent requests on average in Q4 after overtaking ChatGPT in September, is a share inside that 1% slice, and OpenAI stayed the most-used model provider on AI Gateway. Consensus assumes the bot majority is agent demand that supports NET's agentic premium → this source implies that, among verified bots, crawling is the large category and user-driven agents a small one, and that Claude's lead is requests, not dollars. Verified bots are only the self-identifying part of bot traffic, so 1% is not agents' share of all bots. The NET summary already prices gross profit on the next workload, not the share of internet requests.

## Summary

InfoQ (Olimpiu Pop, Dec 26, 2026) summarises Cloudflare's 2026 Radar Year in Review. Across Cloudflare's network, bot requests "vastly outstripped" human requests, with around 60% of all HTML requests coming from bots. On sites with relatively stable traffic, automated requests rose 94% from January to November, while human requests across all content types still rose 27%. The primary Cloudflare post (Lai Yi Ohlsen, December 16, 2026) puts it directly: "bots became the majority because their ranks grew faster, not because people went away."

The mix of verified bots, the crawlers and agents that identify themselves, shifted from January to November. Search crawlers tripled their share to around 19% by November, and AI training crawlers stood at around 18% after peaking at 25.5% in August. Google stayed the largest source of verified bot traffic, but its share of self-identifying crawler traffic fell from 37% in January to 26% in November. InfoQ attributes that to rising OpenAI and Apple bot traffic; the primary post instead names Meta and Anthropic. Real-time AI agents were 1% of verified bot requests in November, and inside that slice Claude passed ChatGPT in September and averaged 50% of AI agent requests in Q4. OpenAI stayed dominant elsewhere: its models were the most popular on AI Gateway, where `jev` and `gpt-6-luna` saw rapid uptake, and chatgpt.com produced the year's biggest trending-domain spike (210 countries and territories in one day) and, via an OpenAI outage, the second largest (192 locations). On security, 73% of human HTTPS connections to Cloudflare used post-quantum key agreement, up from around 60% at the start of the year; 70% of IPv4 routes had a Route Origin Authorisation, and ASPA deployments rose roughly 50x. On connectivity, 12% of countries saw a new network take the top spot by traffic volume, and Starlink was a top-five provider in 114 countries and territories and the largest in 14. 102 of 137 outages, around three in four, came from power failures, war and government shutdowns. Human traffic rose 4% above normal across the 48 World Cup countries during the final, and fell by as much as 47% in Iceland, 36% in Spain and 29% in Portugal during the total solar eclipse. InfoQ notes the figures describe Cloudflare's network, not the whole internet, that windows differ (January to November for crawler share, the Q4 average for agent requests), and that the "Search" purpose category excludes Googlebot.

## Evidence

InfoQ figures unless a row cites the primary post (blog.cloudflare.com), kept separate from `source:`.

| Item | Figure | Provenance |
|---|---|---|
| Bot share of HTML requests, 2026, Cloudflare network | ~60% | [1×: infoq.com]; primary: "60%" [1×: blog.cloudflare.com] |
| Automated requests, stable-traffic sites, Jan to Nov | +94% | [1×: infoq.com] |
| Human requests, all content types, same sites and window | +27% | [1×: infoq.com] |
| Search crawlers, share of verified bot requests, November | ~19%, up by a factor of three; Search slice excludes Googlebot | [1×: infoq.com] |
| AI training crawlers, share of verified bot requests, November | ~18% | [1×: infoq.com] |
| AI training crawler peak | 25.5%, August | [1×: infoq.com] |
| Google share of self-identifying crawler traffic | 37% (January) → 26% (November) | [1×: infoq.com] |
| Operators behind Google's lost share | OpenAI and Apple (InfoQ) vs Meta and Anthropic (primary) | [1×: infoq.com]; [1×: blog.cloudflare.com] |
| Real-time AI agents, share of verified bot requests, November | 1%, smallest slice | [1×: infoq.com] |
| Claude share of AI agent requests, Q4 average | 50%; overtook ChatGPT in September | [1×: infoq.com]; primary agrees [1×: blog.cloudflare.com] |
| Training crawlers vs Googlebot | Training crawlers out-crawled Googlebot from February; search crawlers moved ahead in November | [1×: blog.cloudflare.com] |
| OpenAI share of AI Gateway requests, 2026 | 41%; Google 29% | [1×: blog.cloudflare.com] |
| Human HTTPS connections with post-quantum key agreement | 73%, from ~60% at the start of 2026 | [1×: infoq.com] |
| IPv4 routes covered by an ROA | 70%; primary: up from under six in 10 at the start of the year | [1×: infoq.com]; [1×: blog.cloudflare.com] |
| ASPA deployments | ~50x over the year; primary: under 100 to about 4,500, October 2025 to October 2026 | [1×: infoq.com]; [1×: blog.cloudflare.com] |
| Countries where a new network took the top traffic spot | 12%; primary: 29 of 234 countries and territories | [1×: infoq.com]; [1×: blog.cloudflare.com] |
| Starlink in top five providers | 114 countries and territories; primary: up from 84 at the start of the year | [1×: infoq.com]; [1×: blog.cloudflare.com] |
| Starlink as largest provider | 14 countries and territories | [1×: infoq.com] |
| Outages from power, war or government orders | 102 of 137, ~three in four | [1×: infoq.com] |

Vault context, kept separate from the article:

| Item | Figure | Provenance |
|---|---|---|
| Non-human traffic share, Cloudflare network | above 50% in May 2026; ~68% by mid-November | [[Theses/NET - Cloudflare]] §Key Non-consensus Insights #2, §Key Metrics |
| Starlink subscribers | 12.0M | [[Theses/SPCX - SpaceX]] §Key Metrics |

The vault's ~68% is a non-human share of network traffic in mid-November; the review's ~60% is a bot share of HTML requests across 2026. The bases and periods differ, so the gap is not a revision [est., inference from the stated scopes].

## What is new versus prior vault coverage

The vault already holds the May crossover above 50% non-human traffic and the CFO's ~68% mid-November reading. New here is the verified-bot split (agents 1%, search crawlers ~19%, training crawlers ~18% in November), Claude's Q4 lead in agent requests, and the training-crawler peak of 25.5% in August. The 73% post-quantum HTTPS share is network adoption, not a test of Cloudflare's end-2027 migration. Starlink's country counts are geographic reach for [[Theses/SPCX - SpaceX]], which tracks 12.0M subscribers and ARPU.

## Contradiction Check

- **[[Theses/NET - Cloudflare]] §Key Non-consensus Insights #2 ("agentic internet" positioning; traffic volumes inflecting)**: qualifies the composition, not the direction. Non-human traffic did become the majority, and automated requests grew 94% against 27% for humans. But within verified bots, user-driven agents were 1% in November, against ~19% for search crawlers and ~18% for training crawlers. That split does not cover unverified bots. Volume shares do not test whether Cloudflare captures agent revenue; neither source gives a revenue figure.
- **[[Theses/NET - Cloudflare]] §Catalysts, "AI agent traffic inflection"**: the catalyst says the traffic leg is validated and that the premium needs conversion of that traffic into revenue outside the core products. The 1% agent slice of verified bots sharpens that point, and the surviving Act IV falsifier (a disclosed Act IV revenue figure by the FY27 guide, §Mental Models disconfirming check) is untouched.
- **[[Theses/NET - Cloudflare]] §Summary**: consistent with paying for gross profit and free cash flow, "not the share of internet requests alone."
- **[[Theses/NET - Cloudflare]] §Risks, company-wide post-quantum migration (added 2026-12-09)**: 73% post-quantum human HTTPS connections is transport adoption on the network, not progress on Cloudflare's own end-2027 migration, so that risk is untested.
- **[[Theses/NET - Cloudflare]] §Conviction Triggers**: NET has no `## Conviction Triggers` section, as the thesis itself records, so no registered trigger can be touched. Flag only; no conviction or status change.
- **[[Theses/ANT - Anthropic]] §Key Non-consensus Insights #3 (reliability premium; open weights win tokens, the frontier keeps dollars)**: Claude's 50% Q4 share of AI agent requests is a usage-share observation in the direction of Claude leading agent work. It is not spend, revenue or price, and the slice is 1% of verified bot requests. It does not measure the long-horizon benchmark gap or list price that the insight's observable and falsifier use.
- **[[Theses/ANT - Anthropic]] §Conviction Triggers**: no touch. The second → CLOSE trigger uses enterprise LLM API spend (Menlo, Ramp) or a hyperscaler de-prioritising Claude, not agent request share on Cloudflare.
- **[[Theses/ANT - Anthropic]] §Bear Case, frontier premium erosion**: OpenAI's 41% of AI Gateway requests (primary post) is developer routing, not a rebuttal of Claude's agent-request lead. Claude's Gateway share is not given.
- **[[Theses/SPCX - SpaceX]] §Key Non-consensus Insights #1 (Connectivity annuity is the proven asset)**: Starlink's rise to a top-five provider in 114 countries and territories, from 84, and largest in 14, supports the reach of the Connectivity pool. The primary post adds that Starlink "is filling gaps, not taking over" and was slower than local networks in all 26 of the fastest-third countries it compared, and that traffic share is not customer share. Not held. No touch to the → HIGH, → LOW or → CLOSE triggers, which run on Connectivity margin, CSA duration and YE26 nameplate.
- **[[Macro & Technology/Agentic Internet]] §Why now**: the note says "AI training is now the majority of crawler requests, up from ~20% in spring 2025." The November verified-bot mix has training crawlers at ~18% and search crawlers at ~19%, and the primary post says search crawlers moved ahead of training crawlers in November. The denominators may differ (crawler requests versus verified bot requests, and the Search slice excludes Googlebot), so this is a tension to reconcile, not a demonstrated error.
- **Mental models**: Generalist [G-13] · embedded expectations — a ~60% bot share is easy to read as agent demand, while agents were 1% of verified bots. Value Layer Monopoly · enforcement residual — crawler growth keeps classification relevant; no monetisation figure is given.

## Source caveats

- InfoQ and the primary post disagree on which operators gained as Google's crawler share fell: OpenAI and Apple versus Meta and Anthropic. Neither gives shares for the operators that gained.
- The 1% agent figure is November; Claude's 50% is a Q4 average. They should not be combined into a Claude share of all bots.
- "Around 60%" of HTML requests is not comparable with the vault's ~68% non-human share of network traffic.
- The Search purpose slice excludes Googlebot, so search crawler share is understated relative to Google's total crawling.

## Source Excerpts

> "In the course of the year across Cloudflare's network, bot requests vastly outstripped human requests with around 60% of all HTML requests being from bots. On a set of websites with relatively stable traffic, automated requests were up 94% from January to November, while human requests across all content types were still up 27%."

> "Google was still the dominant source of verified bot traffic, though its share of self-identifying crawler traffic dropped from 37% in January to 26% in November as the OpenAI and Apple bot traffic increased."

> "Real time AI agents (those that go and fetch a page because someone has just asked a question) were the smallest slice of the verified bot requests at 1% in November. Within that 1% slice, Anthropic's Claude overtook OpenAI's ChatGPT in September and finished the year as the leader with 50% of the AI agent requests on average in Q4."

> "Starlink is now one of the top 5 Internet providers in 114 countries and territories and the largest provider in 14."

> "The various metrics in the Cloudflare Radar Year in Review use different time windows (e.g. Jan to Nov for crawler share and fixed site traffic growth versus Q4 average for AI agent requests) so they should not be mixed up."

Primary source, attributed separately: Cloudflare Blog, Lai Yi Ohlsen, December 16, 2026, [A year in milliseconds: 2026 Radar Year in Review](https://blog.cloudflare.com/radar-2026-year-in-review/).

> "Google still sends the most verified bot traffic, but its share fell from 37% in January to 26% in November, as request volume rose from operators such as Meta and Anthropic."

> "AI training crawlers began out-crawling Googlebot in February, but in November search crawlers moved ahead."

> "Throughout 2026, OpenAI provided the most popular AI models on AI Gateway, with 41% of requests, followed closely by Google at 29%."

> "It is now one of the five biggest Internet providers in 114 countries and territories, up from 84 at the start of the year, and the biggest in 14."

> "What does this tell us? Satellite Internet is filling gaps, not taking over."
