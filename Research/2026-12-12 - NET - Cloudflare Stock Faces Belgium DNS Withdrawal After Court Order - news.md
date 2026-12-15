---
date: 2026-12-12
tags: [research, cybersecurity, connectivity-cloud, NET, NBIS]
sector: Cybersecurity
ticker: NET
source: 'https://www.ad-hoc-news.de/boerse/news/corporate-news/cloudflare-stock-faces-belgium-dns-withdrawal-after-court-order/70667339'
source_type: news
title: 'Cloudflare stock faces Belgium DNS withdrawal after court order'
propagated_to: [NET, NBIS]
---

# Cloudflare stock faces Belgium DNS withdrawal after court order

## Thesis Delta

Consensus treats Cloudflare's legal and regulatory exposure as a governance and headline matter: the vault's most recent legal item is the Delaware ruling on the share restructuring ([[Research/2026-12-09 - NET - Delaware Court Blocks Cloudflare Stock Restructuring Plan - news]]), and the market prices NET on AI traffic, security attach and growth ([[Research/2026-11-07 - NET - Cloudflare Q3 2026 Beat Raise 39pct Growth - earnings]]). This source shows a different risk. European rightsholders can now get courts to force country-by-country changes to the free 1.1.1.1 resolver, which is a brand and top-of-funnel asset. Cloudflare's answer is to leave the market, not to filter, because withdrawing a country is cheaper than rebuilding an unfiltered resolver. The direct revenue at stake is close to zero, since 1.1.1.1 is free and the paid Zero Trust and WARP products are explicitly unaffected. The real question is the precedent: a second European exit after Quad9's exit from France, with more lawsuits each asking an unfamiliar court to decide the issue again. The same article also carries a modest positive for both held names: a native Cloudflare security and delivery integration inside Nebius Cloud, announced 8 December, which links [[Theses/NET - Cloudflare]] and [[Theses/NBIS - Nebius Group]] commercially.

Conviction-trigger touch (flag only, for `/sync`): NET — any trigger tied to regulatory or legal constraints on the network, or to enterprise or public-sector trust in Cloudflare's reliability. NBIS — any trigger tied to the enterprise inference / production-workload ecosystem. No `/status` change implied; NET stays Medium and NBIS stays Full.

## Summary

Ad-hoc-news.de (published 12 December 2026) reports that Cloudflare said on 10 December it will stop offering its public 1.1.1.1 DNS resolver to users in Belgium on January 2, 2027. The French-speaking Commercial Court of Brussels directed Cloudflare, Google and Cisco to block access to allegedly infringing websites through their public resolvers, with penalties of €100,000 per day of noncompliance. Cloudflare has appealed the underlying order and expects the Belgian withdrawal to be temporary while the case proceeds. The article is thin and adds no market data or analyst comment. Its second half covers the Cloudflare–Nebius partnership announced on 8 December. It closes with the generic observation that US technology shares remain sensitive to expectations for AI spending, security demand and the pace of enterprise adoption.

The primary source cited by the article, Cloudflare's 10 December blog post (by Patrick Nemeroff and Steve Goldsmith), lays out the mechanism. The rightsholders behind the case are DAZN and The 12th Player. The case began in March 2025 with an *ex parte* order issued without Cloudflare's involvement, and Cloudflare was notified weeks later, in April. For more than a year Cloudflare challenged the mandate with expert reports and other evidence. It also tried to negotiate a suspension of penalties directly with the rightsholders. It initially kept the penalties at bay, but fines are now set to start accruing in January, before its appeal can be heard. Cloudflare argues that blocking through a public resolver is "both ineffective and wildly disproportionate," does little to prevent piracy, and distracts from urgent cybersecurity work. Its engineering argument is the key one for investors. Withdrawing a global resolver from one country takes technical changes that are "not simple," but they are "nowhere near as complex, onerous, or problematic" as rearchitecting an unfiltered resolver to support country-specific blocklists of individual websites. Cloudflare chose exit over a product change it views as unworkable.

The blog also explains the operational fallout and why it creates reputational risk even though no revenue is lost. 1.1.1.1 is built not to know who its users are, so Cloudflare cannot notify them directly. Its network-level data shows the resolver is used across Belgium, by home users on every major Internet provider and on networks of government bodies, hospitals, universities, rail and energy operators, banks and EU institutions. From January 2, queries from Belgian-geolocated IP addresses will get a DNS error. Most users will never see the error itself; websites and apps will simply fail to load. Devices with 1.1.1.1 hardcoded, such as routers, thermostats and sensors, may stop working until they are updated or replaced, as happened when Quad9 pulled out of France. Because IP geolocation is imperfect, users in northern France or the southern Netherlands may also be affected. Cloudflare Zero Trust and WARP are separate from the public resolver and will keep working. Cloudflare has asked the Centre for Cybersecurity Belgium (CCB) to help spread the warning.

Cloudflare's record on similar cases is mixed. A German court rejected DNS-blocking demands. A Portuguese court dismissed a request on procedural grounds. A French court held that Cloudflare had complied with its order through means other than 1.1.1.1. Belgium is the first jurisdiction in this list where Cloudflare has been forced to withdraw. The blog's broader warning is that "every new lawsuit asks a court that is unfamiliar with the underlying technology and considerations to decide the issue anew."

On the second story, the joint press release of 8 December says Cloudflare and Nebius will deliver a native integration. It will make Cloudflare's application security and delivery services available directly through the Nebius API and console. The integration covers global load balancing with traffic routing and health checks, application-layer DDoS protection, web application firewall and API security. The pitch is fewer separate services for enterprises taking AI applications from testing into production. Nebius already uses Cloudflare to protect its own platform. No pricing, revenue-share or customer-count figures were disclosed.

## Evidence

| Item | Figure / fact | Tag |
|---|---|---|
| 1.1.1.1 stops serving Belgian-geolocated IPs | January 2, 2027 | [2 sources] |
| Announcement date | December 10, 2026 (Cloudflare blog) | [2 sources] |
| ad-hoc-news.de article publish date | December 12, 2026 | [web: ad-hoc-news.de] |
| Court | French-speaking Commercial Court of Brussels | [2 sources] |
| Respondents ordered to block via public resolvers | Cloudflare, Google, Cisco | [2 sources] |
| Rightsholders / claimants | DAZN, The 12th Player | [web: blog.cloudflare.com] |
| Penalty for noncompliance | €100,000 per day | [2 sources] |
| Original order | March 2025, *ex parte*; Cloudflare notified April 2025 | [web: blog.cloudflare.com] |
| Appeal status | Appeal filed; not expected to be heard before fines start in January | [2 sources] |
| Products unaffected | Cloudflare Zero Trust, WARP | [web: blog.cloudflare.com] |
| Belgian user base (qualitative) | Home users on every major ISP, government, hospitals, universities, rail, energy, banks, EU institutions | [web: blog.cloudflare.com] |
| Spillover geography | Northern France, southern Netherlands (IP-geolocation error) | [web: blog.cloudflare.com] |
| Prior outcomes | Germany rejected blocking; Portugal dismissed (procedural); France: complied via other means | [web: blog.cloudflare.com] |
| Peer precedent | Quad9 exited France | [web: blog.cloudflare.com] |
| Authority notified | Centre for Cybersecurity Belgium (CCB) | [web: blog.cloudflare.com] |
| Cloudflare–Nebius partnership announced | December 8, 2026 | [2 sources] |
| Integration scope | Global load balancing, L7 DDoS, WAF, API security via Nebius API/console | [2 sources] |
| Nebius as existing Cloudflare customer | Yes (protects own platform) | [web: cloudflare.com] |
| Disclosed financial terms of partnership | None | [web: cloudflare.com] |
| NET identifiers | NYSE: NET; Xetra: 8CF; ISIN US18915M1071 | [web: ad-hoc-news.de] |

## Contradiction Check

- **[[Theses/NET - Cloudflare]] — legal/regulatory risk and the free-network moat (held, Medium).** This challenges any part of the NET case that treats regulatory risk as limited to data-sovereignty compliance, which Cloudflare sells as a product. Here a court is reaching into how the network itself is built. The direct financial hit is negligible: 1.1.1.1 is free, the penalty is avoided by exiting, and the paid Zero Trust and WARP lines are unaffected. The source gives no revenue figure for Belgium, and none should be inferred. The second-order risk is what matters. First, the precedent count is rising (Quad9 in France, Cloudflare in Belgium), and each new suit is decided from scratch. Second, the January 2 outage will hit hospitals, banks and government networks. Cloudflare will be blamed for the breakage in the short term, even though it gave notice. Third, the free resolver feeds the brand and acquisition funnel that the thesis credits for low-cost customer acquisition. This is a risk flag, not a thesis break. It sits beside the Delaware restructuring ruling as a second legal headline in one week, but the two are unrelated in mechanism. Honest read: low-to-moderate signal for NET fundamentals, higher signal for European regulatory trajectory.
- **Mental-model trigger (for `/sync`): *optionality of exit vs compliance cost*.** Cloudflare's stated choice shows that when a mandate requires re-architecting a global product, it will give up a country rather than fragment the product. That protects margins and product integrity, but it caps the addressable market in hostile jurisdictions. Watch whether this spreads from the free resolver to paid CDN or security products. Neither source suggests it will; the order is limited to public resolvers.
- **[[Theses/NBIS - Nebius Group]] — enterprise production-workload ecosystem (held, Full).** Mildly supportive. A native Cloudflare security and delivery layer in the Nebius console strengthens Nebius's offer for production inference against hyperscalers that bundle these services. It is a partnership announcement with no disclosed economics, so it changes no NBIS numbers. For NET it is another AI-cloud distribution channel, in line with the AI-traffic growth story in [[Research/2026-11-19 - NET - Cloudflare at RBC Conference AI Traffic Drives Growth and Margins - news]]. The two names already appear together in [[Research/2026-11-30 - NET NBIS CRWD PANW - SemiAnalysis Cybersecurity Monday The COVID Moment Is Here - deep-dive]].
- **Peers named in the order (Google, Cisco)** face the same Belgian mandate; neither source says how they will respond. If both comply by filtering while Cloudflare exits, Cloudflare's position looks principled to privacy-minded users and isolated to regulators. There is no GOOGL or CSCO thesis in the vault, so this is context only.

What would falsify the risk read: a successful appeal or suspension of penalties that restores 1.1.1.1 in Belgium, and no new resolver-blocking orders elsewhere in the EU in 2027. What would confirm it: further national orders aimed at Cloudflare resolvers or extending to paid services, or a reported customer or public-sector backlash after January 2.

## Source Excerpts

- "removing 1.1.1.1 from Belgium is our only viable option for avoiding substantial court-ordered penalties." (Cloudflare blog, 10 Dec 2026)
- "We have appealed the underlying court order in this case and will continue to fight against these sorts of blocking efforts. But we unfortunately do not expect to be able to avoid at least temporary removal of 1.1.1.1 from Belgium while we challenge the order."
- "1.1.1.1 is used across Belgium: by home users on every major Internet provider, and on the networks of government bodies, hospitals, universities, rail and energy operators, banks, and EU institutions."
- "every new lawsuit asks a court that is unfamiliar with the underlying technology and considerations to decide the issue anew."
- "Having security built-in is what speeds innovation up instead of slowing it down." (Stephanie Cohen, Chief Strategy Officer, Cloudflare, 8 Dec 2026 press release)
- "Enterprises are moving AI into production and need it to be fast, available, and secure for users everywhere, and that's why we're partnering with Cloudflare." (Marc Boroditsky, Chief Revenue Officer, Nebius)

Also reported by: https://blog.cloudflare.com/1111-withdrawal-from-belgium (primary statement, used as second full-text source); https://www.cloudflare.com/press/press-releases/2026/cloudflare-and-nebius-partner-to-simplify-and-secure-ai-production-for-enterprises/ (partnership release cited by the article); https://www.scworld.com/brief/cloudflare-to-withdraw-1-1-1-1-dns-resolver-from-belgium ; https://www.bleepingcomputer.com/news/security/cloudflare-to-stop-its-1111-dns-service-in-belgium-on-january-2/
