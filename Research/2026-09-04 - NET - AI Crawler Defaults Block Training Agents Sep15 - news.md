---
publish: false
date: 2026-09-04
tags: [research, daily-intel-triage, news, NET]
sector: Cybersecurity
ticker: NET
source: 'https://blog.cloudflare.com/content-independence-day-ai-options/'
source_type: news
propagated_to: [NET]
---

# Cloudflare Content Independence Day: AI Search / Agent / Training Controls and Sep 15 Defaults

## Thesis Delta
Consensus still splits [[Theses/NET - Cloudflare]] Act IV into two cartoon reads — either Sep 15 is the near-term pay-per-crawl ARPU inflection that converts crawl blocks into cash, or it is cosmetic default-tweak PR with no P&L path — while the tape's pre-event drift (1W retro flow-bear on the Sep 15 crawler) prices binary "will Google fight Cloudflare" noise. This Cloudflare blog (Content Independence Day anniversary product post) implies a third mechanism: the durable residual is the **classifier + default + Verified redesign** (Search / Agent / Training taxonomy live for Free tier; Training+Agent blocked by default on ad pages for *new* domains from 15 September 2026; Search allowed; multi-purpose Googlebot / Applebot / BingBot now inherit Training blocks under most-restrictive rules; BotBase catalogue; Content Signals `use=reference`; Verified no longer means default-allow), not a disclosed monetization print. That strengthens Insight #5's enforcement/neutrality claim and the dated Sep 15 enforcement test already in the thesis Log, while leaving Outstanding Q#8 (pay-per-crawl / x402 TAM and timeline) and the Act IV-revenue-disclosure falsifier **untouched** — still $0 of crawl-settlement revenue on the page.

## Summary
Cloudflare's blog frames the anniversary of Content Independence Day as a shift from last year's binary "Block AI Bots" + Pay-Per-Crawl marketplace to a behavior taxonomy. The load-bearing claim is that "AI" as a bot label is obsolete once search itself is an answer engine: the right questions are what the bot is doing, what it stores, and how it reshares content. The three customer-managed AI use cases are **Search** (proactive index for later query response; publishers should expect referrals or equitable compensation), **Agent** (real-time, human-directed fetch — ChatGPT-User, Gemini/Claude driving a browser), and **Training** (content permanently absorbed into model weights). Operators that combine purposes are told to split crawlers; multi-purpose bots will be tracked with *all* purposes rather than a single primary tag. The new Search / Agent / Training controls ship to **all customers including Free**, replacing the old single-purpose training-centric "Block AI bots" preset with finer allow/block knobs [web: blog.cloudflare.com].

The dated product event is **15 September 2026**. For all *new* domains onboarding to Cloudflare, Training and Agent are blocked by default on pages that display ads; Search stays allowed. Ads are treated as a human-attention / monetization signal, so bots that siphon attention (Training, Agent) are kept off those surfaces while Search — the traffic that can still send referrals — remains open. The same date flips multi-purpose Search+Training crawlers to most-restrictive enforcement: customers who block Training (via the new options *or* legacy Block AI bots) will also block **Googlebot, Applebot, and BingBot**. Existing customers can opt out of the Training-on-Search-crawler default change in Security settings before Sep 15; Cloudflare says it will keep notifying ahead of the flip. Separately, **BotBase** launches as an Enterprise Bot Management visibility plane — searchable catalogue of Verified bots/agents with taxonomy tags and copyable detection IDs for Security rules — with a later-2026 control-center expansion promised. Behavior classes beyond the three AI knobs (Transact, Data Collection, Security Testing, SEO, Ads Verification, Social/Link Preview, Feed Fetching, Monitoring) are enumerated for BotBase even though only Search/Agent/Training are the new Free-tier configurable AI options [web: blog.cloudflare.com].

Content-use policy is the second axis. Bot Management customers will be able to select `immediate` (interact, store nothing), `reference` (default — index, excerpt, link back), or `full` (summarize and reproduce), combinable with bot class (e.g. allow Search/SEO/Ads Verification only up to `reference`). A fourth Content Signals field, `use=…`, is being tested in robots.txt; managed robots.txt customers who already publish `search=yes,ai-train=no` now also get `use=reference`. Preference signals are not themselves hard blocks; bots that abuse them lose Verified status, and bots that reproduce in full cannot be Verified today. **Verified** is redefined: non-Verified remain default-blocked, but Verified no longer means default-allowed — it only makes a bot *allowable within* the categories the site owner has opened. Transitive trust via RFC 7239 `Forwarded` (e.g. `Forwarded: for="openai";use="reference"`) is proposed so site-owner allowlists survive Developer Platform / intermediary hops, with loss of trust across "more than 20% of web domains" behind Cloudflare framed as the deterrent. The post closes by restating direction, not dollars: controls are live in zone Settings; Pay-Per-Crawl / Content Independence remain the monetization narrative wrapper, but this article is a **defaults and taxonomy ship**, not an ARR, attach-rate, or pay-per-crawl GMV print [web: blog.cloudflare.com].

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Post / franchise | Content Independence Day anniversary blog; prior year launched one-click Block AI Bots + Pay-Per-Crawl marketplace | [web: blog.cloudflare.com] |
| New AI taxonomy (customer-managed) | Search / Agent / Training | [web: blog.cloudflare.com] |
| Search definition | Proactive index for later Q&A; expect referral traffic or equitable compensation | [web: blog.cloudflare.com] |
| Agent definition | Real-time human-directed automation (ChatGPT-User; Gemini/Claude browser-use) | [web: blog.cloudflare.com] |
| Training definition | Crawl to train/fine-tune; content permanently absorbed into model | [web: blog.cloudflare.com] |
| Availability | New Search/Agent/Training controls for **all** customers incl. Free tier | [web: blog.cloudflare.com] |
| Default flip date | 15 September 2026 | [web: blog.cloudflare.com] |
| New-domain defaults (ad pages) | Training + Agent **blocked**; Search **allowed** | [web: blog.cloudflare.com] |
| Ad-page rationale | Ad = human-attention / monetizable surface; keep Training/Agent off | [web: blog.cloudflare.com] |
| Multi-purpose crawler rule | Allowed/blocked on **all** behaviors; most-restrictive wins | [web: blog.cloudflare.com] |
| Named multi-purpose bots | Googlebot, Applebot, BingBot blocked when customer blocks Training (new options **or** legacy Block AI bots) | [web: blog.cloudflare.com] |
| Opt-out | Security settings before Sep 15 — no change to Training crawlers that also Search | [web: blog.cloudflare.com] |
| BotBase | Enterprise Bot Management searchable bot directory; Verified bots/agents + taxonomy; detection ID copy into Security rules; control center "later this year" | [web: blog.cloudflare.com] |
| BotBase behavior classes | Search, Agent, Training, Transact, Data Collection, Security Testing, SEO, Ads Verification, Social/Link Preview, Feed Fetching, Monitoring & Operations | [web: blog.cloudflare.com] |
| Content-use levels | `immediate` / `reference` (default) / `full` | [web: blog.cloudflare.com] |
| Content Signals extension | robots.txt `use=immediate\|reference\|full`; managed robots.txt appends `use=reference` beside `search=yes,ai-train=no` | [web: blog.cloudflare.com] |
| Verified redefine | Verified ≠ default-allow; allowable only inside opened categories; non-Verified still default-blocked | [web: blog.cloudflare.com] |
| Full-reproduce Verified ban | Bots that reproduce in full cannot hold Verified status today; signal abuse → lose Verified | [web: blog.cloudflare.com] |
| Transitive trust | RFC 7239 `Forwarded: for="…";use="…"` across intermediary hops | [web: blog.cloudflare.com] |
| Coverage claim (deterrent) | Losing trusted status across **>20%** of web domains behind Cloudflare | [web: blog.cloudflare.com] |
| Monetization named (no $) | Pay-Per-Crawl marketplace (prior year); Content Independence framing; no ARR / GMV / attach in this post | [web: blog.cloudflare.com] |
| Thesis coverage context | Free tier proxies ~20% of web traffic (enforcement surface already in thesis) | [thesis] |
| Thesis Act IV dated test | Sep 15 crawler ultimatum already logged in thesis Log / stress-test half-test | [thesis] |
| Protocol-wide settlement floor (context) | x402 ~$41.2M lifetime protocol-wide (not this post) | [1×: thesis / Agent Economy tracker] |

## Contradiction Check
**Supports** [[Theses/NET - Cloudflare]] Key Non-consensus Insight #5 (enforcement and neutrality as the defensible residual, not the payment rail) and Insight #2 (agentic-traffic interception): shipping Search/Agent/Training knobs to Free, redefining Verified, BotBase catalogue visibility, Content Signals `use=reference`, and most-restrictive multi-purpose enforcement are exactly the classifier/policy layer the thesis says hyperscalers cannot replicate from a standing start — and they run on the same ~20% web-coverage surface the thesis already cites. **Supports** the dated Sep 15 enforcement test already in the thesis Log (default-block Jul 1 → Sep 15 crawler ultimatum) with new mechanism detail: Training+Agent blocked on ad pages for *new* domains; Googlebot/Applebot/BingBot collide with Training blocks under most-restrictive rules unless publishers opt out. That is a real policy event, not a bookings event. **Does not resolve** Outstanding Q#8 (pay-per-crawl / NET Dollar TAM and timeline) or the surviving Act IV-revenue-disclosure falsifier from [[Research/2026-07-10 - NET - Stress Test]] / thesis Disconfirming check: this post prints **zero** pay-per-crawl GMV, Monetization Gateway attach, x402 facilitator share, or NET Dollar status — it only thickens the enforcement substrate that *could* later price access. **Challenges** any consensus that Sep 15 is a clean bull catalyst without publisher/discoverability cost: Cloudflare itself flags the Faustian bargain for small sites (search vs training) and explicitly states multi-purpose search crawlers will be blocked when Training is blocked — a Google/Bing/Apple conflict surface that can read as SEO risk to publishers even as it raises tollgate leverage for Cloudflare. **Neutral on** SASE/DLP/CASB gaps, Gartner SSE niche-player status, Workers gross-margin path, G&A 3–5% target, and convert-stack fortress math — none appear. Cross-links: [[Macro & Technology/Agentic Internet]] (layer-1 interception + policy middleware); Pay-Per-Crawl / Content Signals already in Insight #5. NET has **no Conviction Triggers section**; none of the informal stress-test kill switches (Act IV revenue still undisclosed by FY2027 guide while P/S >25x; NGR <115%; Gartner niche; multi-hour outage) fire from this product blog. No conviction or status change.

## Source Excerpts
> "On September 15, 2026, we'll be setting new defaults for each of these three classifications. For all new domains onboarding to Cloudflare, the categories of Training and Agent will be blocked by default on the pages that display ads, while Search will remain allowed by default." [web: blog.cloudflare.com]

> "Since the defaults will be enforced by the most restrictive applicable rules, multi-purpose crawlers such as Googlebot, Applebot, and BingBot will be blocked by customers who have selected to block Training (either through the new options to manage AI traffic, or through the legacy Block AI bots service)." [web: blog.cloudflare.com]

> "So, we're launching the ability to manage AI traffic based on three major use cases: Search, Agent, and Training crawlers. With these new options, our customers can more finely tune how they manage AI bot traffic — including customers on our Free tier." [web: blog.cloudflare.com]

> "Starting today, we're adjusting this to add nuance: non-verified bots are still default blocked, but we are no longer viewing Verified as \"default allowed.\" Now, the Verified label makes a bot allowable with its relevant category…" [web: blog.cloudflare.com]

> "all customers who have already enabled managed robots.txt — which prepends the preference to robots.txt that crawling for search is okay, but that crawling for training is not — will now have the additional preference of use=reference added to their robots.txt." [web: blog.cloudflare.com]

> "Losing trusted status across the more than 20% of web domains that sit behind Cloudflare is a deterrent with teeth." [web: blog.cloudflare.com]
