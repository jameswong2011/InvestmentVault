---
date: 2026-12-10
tags: [research, software, internet-infrastructure, NET, AI-search]
sector: Software / Internet Infrastructure
ticker: NET
source: 'https://www.searchenginejournal.com/cloudflare-will-extend-page-data-sharing-for-ai-to-every-site/601028/'
source_type: news
title: 'Cloudflare Will Extend Page Data Sharing For AI To Every Site'
author: 'Matt G Southern (Search Engine Journal)'
propagated_to: [ANT, NET]
---

# Cloudflare Will Extend Page Data Sharing For AI To Every Site

## Thesis Delta

Consensus mostly prices [[Theses/NET - Cloudflare]] as a security, CDN and developer-platform compounder, and sees its AI-crawler work (AI Crawl Control, pay-per-crawl) as a defensive, publisher-side toll booth whose value depends on blocking bots. This announcement implies something different. Cloudflare is turning on the supply side of AI discovery by default across its whole network. Its traffic telemetry becomes a URL-discovery and freshness feed for participating AI and search services, and the pilot showed real value: OpenAI found and indexed hundreds of millions of previously unseen pages from only about 1% of the network. That makes NET an intermediary that both sides of the AI-web market need. Today it is a moat-and-positioning signal, not a revenue line. No pricing, no named recipients beyond OpenAI and no monetisation are disclosed. Conviction-trigger touch (flag only, for `/sync` to assess): this bears on the NET thesis's AI-agent/crawler "Act IV" leg. Watch for named recipients beyond the pilot, publisher opt-out rates after Jan. 15, 2027, and any evidence that discovery leads to paid crawler access. No conviction or status change is implied.

## Summary

Search Engine Journal (Matt G Southern, published December 10, 2026) reports, citing a Cloudflare blog post and the product docs, that Cloudflare will enable its "Share site and page insights" setting by default on Jan. 15, 2027 for existing sites on all plans. New sites added since Dec. 8 are already opted in at signup, and pilot sites have already been sharing. The setting shares metadata about pages, not their contents: which URLs Cloudflare sees being served, whether a page has been modified, request estimates, status codes and some coarse labels. Recipients are participating search and AI services whose crawlers follow Cloudflare's responsible AI bot principles. The rollout extends an October pilot in which OpenAI used insights from sites making up about 1% of Cloudflare's network to discover and index hundreds of millions of web pages it had not seen before.

The mechanism is discovery, not access. The article stresses that sharing insights does not change crawler access to a site. WAF rules, bot management and AI Crawl Control stay in force, and per the docs no service can use insights to get around robots.txt. In effect, Cloudflare tells AI services that a page exists and has changed. Whether they can then fetch it is still governed by the site's existing crawler rules, which in Cloudflare's ecosystem can include paid or blocked access. Cloudflare also plans a "Cloudflare-Verifier" agent. It will check whether pages Cloudflare has seen can be fetched and whether they have changed. It will visit only sharing sites and fetch only known URLs, not follow links. It is not a web crawler, and it will not honour wildcard robots.txt disallows when sharing is enabled. A site that blocks it by user agent or WAF rule drops out of the insights.

On scope and caveats, the post and docs do not name the services that will receive the insights. OpenAI appears only as the pilot partner. Cloudflare's own documentation says that a service knowing about a page does not mean the page will be crawled, indexed, ranked or cited, and that sampling can miss low-activity pages. Opting out before Jan. 15 means no sharing for existing sites. Opting out later stops new sharing but does not recall insights already sent. Cloudflare says it will also study whether insights reduce redundant crawler requests: in November, more than 30% of named crawler requests it saw were redundant. The verifier's timing is described only as "soon."

## Evidence

| Data point | Value | Tag |
|---|---|---|
| Default-on date for existing sites (all plans) | Jan. 15, 2027 | [web: searchenginejournal.com] |
| New sites opted in at signup since | Dec. 8, 2026 | [web: searchenginejournal.com] |
| Pilot partner | OpenAI (only named recipient) | [web: searchenginejournal.com] |
| Pilot footprint | ~1% of Cloudflare's network | [1×: SEJ citing Cloudflare blog] |
| Pilot outcome | Hundreds of millions of previously unseen pages discovered and indexed | [1×: SEJ citing Cloudflare blog] |
| Pilot coverage start | October 2026 | [web: searchenginejournal.com] |
| Redundant named-crawler requests, November | >30% of named crawler requests | [1×: SEJ citing Cloudflare blog] |
| Insight batch cadence | Batches, each summarising 24 hours | [web: searchenginejournal.com] |
| Content-change windows tracked | 1 hour to 30 days | [web: searchenginejournal.com] |
| Recipients named beyond pilot | None disclosed | [web: searchenginejournal.com] |
| Verifier availability | "Soon" (no date) | [web: searchenginejournal.com] |

| Shared (page level, sampled) | Shared (domain level) | Not shared |
|---|---|---|
| URL without query string | Total requests | Page contents (images, files, text) |
| Estimated request count, HTTP status codes | % of scored requests likely automated | Individual visitor data (cookies, IPs, accounts) |
| Country and device type (if enough data) | Security and content categories | Personal-looking URLs (password reset, unsubscribe), on a best-effort basis |
| Labels (login, checkout, RSS feed) | Domain registration date | Non-aggregate traffic data |
| For a sample: content hash, word/number counts, change flags | | |

| Control | Detail |
|---|---|
| Toggle location | Dashboard → Agent Readiness → Overview; API and Terraform options also documented |
| Scope of toggle | Covers all recipients and all insights, per domain |
| Opt out before Jan. 15 | No sharing for existing non-pilot sites |
| Opt out after | Stops new sharing; past insights not recalled |
| Crawler access | Unchanged: WAF, bot management, AI Crawl Control and robots.txt still apply |
| Verifier user agent | `Cloudflare-Verifier`; blocking it removes the page/site from insights |

## Contradiction Check

**Supports** the [[Theses/NET - Cloudflare]] AI-era positioning leg (the "Act IV" agent/crawler intermediary framing referenced in the Daily Intel brief). Cloudflare is showing it can create value for AI platforms, not only defend publishers against them. Using metadata from 1% of the network to surface hundreds of millions of new pages for OpenAI is a concrete proof point for the network-telemetry data asset. A competing CDN or WAF would need comparable traffic share to replicate it. This is the strongest read for the thesis: the same network that meters crawler access can now also route discovery, which raises NET's leverage in any future crawl-pricing negotiation.

**Challenges / open questions**, anchored to the same thesis element:
- *Monetisation is absent.* The article mentions no fee, revenue share or link to pay-per-crawl. If the Act IV leg assumes paid crawler access becomes material, this source is neutral to slightly negative: Cloudflare is giving AI services a discovery feed for free and by default. The bull case needs evidence that wider discovery leads to paid fetches, and that evidence does not yet exist.
- *Publisher trust risk.* A default-on, opt-out data share, plus a verifier that ignores wildcard robots.txt disallows when sharing is on, could cause friction with publisher customers, the same group whose trust underpins the crawler-control positioning. Opt-out rates after Jan. 15, 2027 are the measurable test. A high opt-out rate would weaken the "neutral intermediary" claim.
- *Counterparty concentration.* OpenAI is the only named recipient. The thesis's claim that NET becomes a distribution channel for AI discovery generally, not a feeder to one lab, needs named recipients beyond the pilot.
- *Efficiency claim unproven.* The >30% redundant-crawl figure suggests insights could cut crawl load for both sides, but Cloudflare has only committed to study this and report back.

Mental-model triggers (for `/sync` to evaluate): two-sided-network/aggregator positioning, since telemetry becomes a supply-side asset for AI demand; and default-setting power, since opt-out defaults drive participation. Cross-read: AI-platform demand for fresh-web discovery is relevant to [[Theses/ANT - Anthropic]] as a potential recipient, though Anthropic is not named in the source. Honest overall read: a positioning-positive, revenue-neutral data point with no near-term financial impact. It adds trackable markers rather than changing the thesis.

## Source Excerpts

- "In that pilot, OpenAI used insights from sites that made up about 1% of Cloudflare's network to discover and index hundreds of millions of web pages it hadn't seen before."
- "Cloudflare's sharing of insights does not affect access to the site from crawlers… no service can use insights to bypass robots.txt."
- "The post and the docs do not mention which services will be receiving the insights. OpenAI is mentioned in the post only as the pilot partner."
- "[The verifier] is not a web crawler, and… will not respect wildcard disallows in robots.txt if sharing is enabled."
- "Turning it off later stops new sharing, but insights already sent aren't recalled."
- "In November more than 30% of named crawler requests Cloudflare saw were redundant."
- Cloudflare's examples of hard-to-find pages: "an independent bookshop's events calendar and a local pool's weekly timetable."
