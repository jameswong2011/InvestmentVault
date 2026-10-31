---
date: 2026-09-17
tags: [research, daily-intel-triage, news, NET, Cybersecurity]
sector: Cybersecurity
ticker: NET
source: 'https://stocktitan.net/news/NET/cloudflare-helps-end-the-search-or-ai-training-w4zkftmnmsyh.html'
source_type: news
propagated_to: [NET]
---

# Cloudflare Helps End the Search or AI Training Tradeoff

## Thesis Delta
Consensus still prices the dated Sep 15 crawler event as either a near-term pay-per-crawl ARPU print or cosmetic defaults PR, and the Sep 4 Content Independence Day note already framed the durable residual as classifier + defaults — not cash. This StockTitan republication of Cloudflare's Business Wire (with mechanism fill from the same-day Cloudflare blog) implies a sharper non-consensus read: the live product is **Disallow AI Training** plus an **Accountable** designation that keeps Apple/Google/Microsoft mixed-use crawlers on search while publishing a robots.txt no-training preference, and that blocks non-Accountable / training-only crawlers (Amazon, Anthropic, Meta, OpenAI training bots named on the blog) without sacrificing discoverability. That strengthens [[Theses/NET - Cloudflare]] Insight #5's enforcement/neutrality claim and retires the Faustian "search vs training" publisher objection that the Sep 4 post itself flagged — while still leaving Outstanding Q#8 and the Act IV-revenue-disclosure falsifier **untouched** ($0 crawl-settlement GMV on the page).

## Summary
Cloudflare announced that new crawl controls and recommended settings go live with the Sep 15 product cutover. The press release's load-bearing claim is that website owners no longer face a binary tradeoff between remaining in search indexes and refusing AI training when the crawler is mixed-use (one bot collecting for both a search index and model training). The mechanism is a new **Disallow AI Training** setting, paired with an **Accountable** designation for crawler operators that meet (or commit on a timeline to meet) four transparency/opt-out criteria. Apple, Google, and Microsoft are labeled Accountable; other mixed-use crawlers that fail the bar are blocked when site owners block training [web: stocktitan.net / Business Wire].

The network statistics that justify the product are explicit in the release: mixed-use crawlers are **36.6%** of verified crawler traffic on Cloudflare — the single largest category — while fewer than **1%** of sites block search crawlers and **17%** already restrict AI training. Until this ship, refusing training from a mixed-use bot meant losing that bot's search crawl. Matthew Prince frames the outcome as preserving search openness while giving publishers control over training use; AI summaries are positioned as the next control surface — Accountable operators must already offer a yes/no summary opt-out per operator, with Cloudflare targeting a single-pane "how much content" control by early next year [web: stocktitan.net].

The same-day Cloudflare blog (Bryan Becker) supplies the operational substrate the wire compresses. Cloudflare replaces the legacy "Block AI Bots" switch with three independent domain-level controls — **Search**, **Training**, and **Agent** — and replaces Managed Robots.txt with **Bot Preference Sync**, which publishes preferences once across supported crawlers. **Disallow AI Training** publishes a robots.txt Disallow-style no-training preference; Accountable mixed-use crawlers (Applebot, Googlebot, Bingbot) remain allowed for search, while every other training crawler is blocked — including training-only crawlers from Amazon, Anthropic, Meta, and OpenAI, whose search/training split lets Cloudflare cut training without touching search. Hard **Block** and **Block on pages with ads** now apply to mixed-use crawlers too, so those settings *do* kill search; the intentional "stop training, keep search" path is Disallow AI Training, not Block [web: blog.cloudflare.com].

Recommended presets split by monetization: ad-carrying new domains get Search on, Training = Disallow AI Training, Agents blocked on ad pages; non-ad sites get Search/Training/Agent all allowed. Legacy Block AI migrations map Disabled → all Allow; Block or Block-on-ads → Search Allow + Training Disallow + Agent Block-on-ads. Per-operator detail matters for falsifiability: Google-Extended and Applebot-Extended already express training opt-outs in robots.txt; Bing currently relies on `NOARCHIVE` / webmaster tools, with robots.txt no-training support targeted for early 2027 — until then Disallow AI Training does **not** auto-convey a Bing robots.txt no-training preference. Radar publishes the Accountable operator list; IETF `ai-prefs` is the portable standards track Cloudflare says today's controls are designed to sit beside. The blog also cites summary-economics color (more than half of consumers read search summaries; those readers are >40% more likely to end the search there; AI-search referrals convert ~3–5× traditional search) as the rationale for finer summary controls next — still no pay-per-crawl GMV, Monetization Gateway attach, or NET Dollar status in either document [web: blog.cloudflare.com].

## Framework / Mental Model
**Accountable AI Crawling** (Cloudflare designation). Four requirements an operator must meet or commit to meet on a stated timeline: (1) clear site-owner opt-out of AI training via robots.txt or comparable standard; (2) site-owner opt-out of AI-generated search summaries; (3) URL-level visibility into how content is used for search and training; (4) public confirmation that training opt-out does not affect traditional search ranking. Operators that qualify (Apple, Google, Microsoft mixed-use; Amazon/Anthropic/Meta/OpenAI via separate search vs training crawlers) stay searchable under Disallow AI Training; non-qualifiers are blocked when Training is disallowed. Orthogonal to the three behavior knobs (Search / Training / Agent) and to the four Training-setting values (Allow / Disallow AI Training / Block on ads / Block).

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Announcement date / cutover | 15 Sep 2026; controls + recommended settings "go live today" | [web: stocktitan.net] |
| Primary product | Disallow AI Training — refuse training, stay in search | [web: stocktitan.net] |
| Designation | Accountable AI crawling (mixed-use eligible) | [web: stocktitan.net] |
| Named Accountable (mixed-use) | Apple, Google, Microsoft | [web: stocktitan.net] |
| Mixed-use share of verified crawler traffic | **36.6%** (largest category) | [web: stocktitan.net] |
| Sites blocking search crawlers | **<1%** | [web: stocktitan.net] |
| Sites restricting AI training | **17%** | [web: stocktitan.net] |
| Prior commitment clock | "Eleven weeks ago" Cloudflare set crawler-access criteria | [web: stocktitan.net] |
| Controls replacing Block AI Bots | Three independent: Search / AI training / AI agents | [web: stocktitan.net] |
| New-domain preset (ads) | Search on; AI training disallowed; AI agents blocked on ad pages | [web: stocktitan.net] |
| New-domain preset (non-ads) | Search, training, agents all allowed | [web: stocktitan.net] |
| Managed Robots.txt successor | Bot Preference Sync (set once → all supported crawlers) | [web: stocktitan.net] |
| Accountable criterion 1 | Training opt-out via robots.txt / comparable | [web: stocktitan.net] |
| Accountable criterion 2 | Opt-out of AI-generated search summaries | [web: stocktitan.net] |
| Accountable criterion 3 | URL-level visibility (search + training use) | [web: stocktitan.net] |
| Accountable criterion 4 | Public confirmation: training opt-out ≠ ranking hit | [web: stocktitan.net] |
| Google example control | Google-Extended (training opt-out without Search opt-out) | [web: stocktitan.net] |
| Split-crawler Accountable set | Leading AI cos with separate search vs training crawlers also Accountable | [web: stocktitan.net] |
| Operator list surface | Cloudflare Radar | [web: stocktitan.net] |
| Standards track | IETF `ai-prefs` | [web: stocktitan.net] |
| Next control surface | AI summaries; per-operator yes/no today; single-pane "how much" by early next year | [web: stocktitan.net] |
| CEO quote frame | Preserve search openness + publisher control over training use | [web: stocktitan.net] |
| Blog: Block now applies to mixed-use | Block / Block-on-ads hit Applebot, Bingbot, Googlebot (search included) | [web: blog.cloudflare.com] |
| Blog: keep-search path | Use Disallow AI Training, not Block | [web: blog.cloudflare.com] |
| Blog: training-only blocked under Disallow | Amazon, Anthropic, Meta, OpenAI training crawlers | [web: blog.cloudflare.com] |
| Blog: Apple training opt-out | robots.txt Disallow `Applebot-Extended`; nosnippet for summaries | [web: blog.cloudflare.com] |
| Blog: Google training opt-out | robots.txt Disallow `Google-Extended`; webmaster generative toggle; URL tools "in weeks" | [web: blog.cloudflare.com] |
| Blog: Bing gap | `NOARCHIVE` today; robots.txt no-training ~early 2027; Disallow does not auto-push Bing robots.txt yet | [web: blog.cloudflare.com] |
| Blog: legacy migration (Block AI on) | → Search Allow + Training Disallow + Agent Block-on-ads | [web: blog.cloudflare.com] |
| Blog: summary traffic color | >50% consumers read search summaries; those readers >40% more likely to end search there | [web: blog.cloudflare.com] |
| Blog: AI-search referral conversion | ~3× to >5× traditional search referral conversion | [web: blog.cloudflare.com] |
| Availability | All customers, all plans; domain Security Settings | [web: blog.cloudflare.com] |
| Monetization print in sources | **None** — no pay-per-crawl GMV, attach, x402 share, NET Dollar | [web: stocktitan.net] |
| Thesis context (enforcement surface) | Free-tier / ~20% web traffic already in Insight #5 | [thesis] |
| Prior related ingest | [[Research/2026-09-04 - NET - AI Crawler Defaults Block Training Agents Sep15 - news]] (taxonomy + defaults; pre-ship) | [vault] |

## Contradiction Check
**Supports** [[Theses/NET - Cloudflare]] Key Non-consensus Insight #5 (enforcement and neutrality as the defensible residual, not the payment rail) and Insight #2 (agentic-traffic interception): shipping Disallow AI Training, Accountable designation with four published criteria, Bot Preference Sync, and Radar operator transparency are classifier/policy middleware on the same ~20% coverage surface — and they specifically solve the publisher Faustian bargain the Sep 4 note flagged when most-restrictive Training blocks would have killed Googlebot/Applebot/Bingbot search. **Updates** the dated Sep 15 enforcement test in the thesis Log / [[Research/2026-09-04 - NET - AI Crawler Defaults Block Training Agents Sep15 - news]]: the cutover is no longer "defaults announced" but "Disallow AI Training + Accountable live," with explicit migration tables and per-operator Bing gap called out. **Does not resolve** Outstanding Q#8 (pay-per-crawl / NET Dollar TAM and timeline) or the surviving Act IV-revenue-disclosure falsifier from [[Research/2026-07-10 - NET - Stress Test]] / thesis Disconfirming check — zero settlement dollars, attach, or facilitator share appear. **Challenges** any tape that still treats Sep 15 as a binary Google-fight catalyst: Accountable status for Apple/Google/Microsoft is cooperation theater *and* enforcement leverage — training opt-out without ranking penalty is the negotiated peace, while hard Block remains the nuclear option that *does* cost search. **Neutral on** SASE/DLP/CASB gaps, Gartner SSE niche status, Workers GM path, G&A 3–5% target, convert stack. Cross-links: [[Macro & Technology/Agentic Internet]]. NET still has **no Conviction Triggers section**; none of the informal stress-test kill switches fire from this product PR. No conviction or status change.

## Source Excerpts
> "Cloudflare launched Disallow AI Training, a setting that lets any website refuse AI training while staying fully in search results." [web: stocktitan.net]

> "Mixed-use crawlers, one crawler collecting content for both a search index and AI training, now make up 36.6% of verified crawler traffic on Cloudflare's network, the single largest category." [web: stocktitan.net]

> "Most website owners still want to be found: fewer than 1% block search crawlers, while 17% restrict AI training." [web: stocktitan.net]

> "Apple, Google, and Microsoft are now labeled as Accountable and have shown that they meet these criteria or have given specific timelines to meet them." [web: stocktitan.net]

> "Disallow AI Training: Bot Preference Sync publishes the applicable no-training preference in robots.txt. Accountable mixed-use crawlers remain allowed for search. Every other training crawler is blocked, including the training-only crawlers run by Amazon, Anthropic, Meta, and OpenAI." [web: blog.cloudflare.com]

> "Block and Block on pages with ads now apply to mixed-use crawlers, including Applebot, Bingbot, and Googlebot, so either setting impacts search as well as training. To stop training and keep search, use Disallow AI Training." [web: blog.cloudflare.com]

> "Until that support launches, selecting Disallow AI Training will not automatically convey a no-training preference to Bing through robots.txt." [web: blog.cloudflare.com]

> "More than half of consumers read summaries in Search, and those consumers are over 40% more likely to end their search after reading one. … consumers referred by AI Search convert at between three times and over five times the rate of those referred by traditional search." [web: blog.cloudflare.com]
