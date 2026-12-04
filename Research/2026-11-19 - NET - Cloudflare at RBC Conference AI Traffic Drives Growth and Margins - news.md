---
date: 2026-11-19
tags: [research, cybersecurity, edge-cloud, agentic-ai, NET]
sector: Cybersecurity
ticker: NET
source: 'https://www.investing.com/news/transcripts/cloudflare-at-rbc-conference-ai-traffic-drives-growth-and-margins-93CH-5036486'
source_type: news
propagated_to: [NET]
---

<!-- vault_filename: 2026-11-19 - NET - Cloudflare at RBC Conference AI Traffic Drives Growth and Margins - news.md -->

# Cloudflare at RBC conference: AI traffic drives growth and margins

## Thesis Delta

The market reads Cloudflare's Q3 print as a one-off: a 6% revenue beat, the largest in company history, plus a large full-year raise. The consensus question after a beat like that is whether management sandbagged and now has to "copy and paste" it. At RBC's Global TIMT conference on Wednesday 18 November 2026, the CFO, Thomas, answered that directly: do **not** extrapolate 6%. He said the right "close to the pin" calibration is the 10-quarter average beat of "slightly above three" percent. So the beat size itself is guided *down* from here. What should matter more for [[Theses/NET - Cloudflare]] is everything else he said. That is a set of leading indicators that are all at or near records: the biggest ACV quarter ever, CRPO growth of 37%, the highest pipeline ever, rising dollar net retention (DNR) and rising sales productivity. On top of that, he gave a structural claim about operating leverage: GAAP profitability has been pulled forward by "almost two years". He tied this explicitly to the unit-economics frontier on Workers and Workers AI shifting "up and to the right" with scale. The market treats Cloudflare as a security/CDN name with an AI option. Management is now framing it as an **agentic cloud** whose compute bottleneck is CPU, not GPU. On that framing, machine-initiated traffic (about 68% of network traffic, up from just over 50% in May 2026) turns network volume directly into monetizable transactions.

Three things are new versus what the thesis has had to work with. **(1) Coverage share:** Cloudflare now sits in front of about **30% of the internet**. Thomas said it was 29.9% the morning of the talk. That is up from 20% about a year ago, and it took 15 years to reach 20%. He said nearly 5 percentage points were added in a single quarter, and competitors have "single-digit" shares. **(2) Security as an accelerant:** AI-discovered vulnerabilities are shortening sales cycles even in critical infrastructure. The PHP runtime vulnerability (about 70% of websites) was patched by WAF rule nine hours before disclosure and went live network-wide in under 30 seconds. **(3) Act 4 monetization is live, not slideware:** the first Act 4 revenue came in Q3 from the Cloudflare Signals pilot with OpenAI. Monetization Gateway, Wallet and Identity have launched, and management says "Act four will dwarf Act 1 and Act 2 and Act 3." Conviction-trigger touches (flag-only; /sync decides): this is a management conference appearance, not a new filing, so the hard figures (ARR >$3B, CRPO 37%, 6% beat) restate the Q3 print and do not independently test a trigger. The GAAP-profitability pull-in and the coverage-share step-up are the items most likely to bear on any margin or durability trigger in the NET thesis, and /sync should check them against the thesis's current trigger wording. Mental-model triggers: platform unit-economics frontier (scale → margin) and network-effect distribution moat ("if we cannot solve that, who else can?"). Conviction and status unchanged.

## Summary

Investing.com published an AI-assisted, editor-reviewed summary and full transcript (18 November 2026, 09:59 AM) of Cloudflare's fireside chat at the RBC Global Technology, Internet, Media and Telecommunications Conference. The speaker is the company's CFO, labelled only "Thomas" in the transcript, with "Phil" from Cloudflare also introduced. The discussion was led by an RBC moderator. The summary describes a "broad and upbeat update". Strength in sales, security and AI comes alongside a warning that most of the internet is still unprotected and that the next phase depends on keeping up with fast-growing machine traffic. Thomas opened by calling Q3 unusual for its breadth. He said there was "not a single KPI that we tracked that wasn't ahead of expectations", and that it was "not one big deal or one product", though he acknowledged a lot of variable consumption "including pool of funds". He listed: every customer cohort adding the most net new customers ever, DNR at a peak, the highest sales productivity, nearly 5% of the internet added in a quarter, and 10 million developers.

His explanation of "why now" rests on three compounding vectors. First, the **sales transformation** has "reached a point where it's almost become a flywheel in itself". Second, the **architecture**: the isolate architecture behind Workers and Workers AI is, in his words, "the most efficient platform to run agentic workloads", and Workers and agentic-workload growth was a major Q3 contributor. Third, **security demand is exploding** because AI is now finding large, long-dormant vulnerabilities. Being on a single network instead of "stitch[ing] together many single point security solutions" is "really, really paying off". He links the jump in properties on the network directly to this: "You want to be behind a network like ours at times like these." The moderator noted that, unlike many companies at the conference, Cloudflare does not seem to be stuck on forward-deployed-engineer bottlenecks or deal delays. Thomas said it "depends". Some vulnerabilities are shortening cycles, especially in critical infrastructure, which is normally a slow vertical. He also said AI-native customers, LLM labs and frontier labs buy in a "very technical sell" that plays to Cloudflare's engineering strength rather than a classic enterprise motion.

On agentic traffic, Thomas said that in May of this year more than 50% of network traffic was machine-initiated for the first time. He checked radar.cloudflare.com the night before the talk and it showed about 68% ("well above 60%"), varying by time of day. Not all machine traffic is AI or agentic, but agentic is the fastest-growing slice. He recalled Matthew Prince's 1,000x-in-five-years comment and said Prince told the earnings call "we are going to be there a lot faster". He repeated Prince's founding principle, "we never want to discourage a byte of data moving through the network", and argued agentic traffic makes "literally every transaction... an opportunity to monetize". He then made his strongest claim. The company used to say Act 3 and Act 4 with Workers would dwarf Acts 1 and 2 "not only from a revenue but also from a unit economics margin perspective". Now Act 4 alone "will dwarf Act 1 and Act 2 and Act 3", "By far". He described the CPU thesis: agents and workflows need "huge amounts of CPU capacity... to orchestrate, to execute code efficiently and securely", there is "just not enough CPU capacity on the planet" for hundreds of millions or billions of concurrent agents, and Durable Objects let Cloudflare "virtually scale CPU capacity horizontally almost to an infinite degree". The moderator's framing was "you're not a neocloud... not even the fourth public cloud... the agentic cloud". Thomas agreed.

On financial calibration, the moderator asked whether the large Q4 guidance raise means management is now guiding "closer to the pin". Thomas said "closer to the pin is what I would like to see", "I wouldn't copy and paste 6%", and that the ~3% 10-quarter average "would be close to the pin". He also said "we are not unhappy about the momentum". On cost structure: G&A fell from 13% to 7% of revenue "just in this year", with low single digits as the long-run target. R&D is 13–14%, below a 15% target, "despite us burning through a lot of tokens". There is more room in sales and marketing after the Q2 restructuring. Internal AI spend is governed by **Cloudflare OS**, the internal harness/skills/system-of-record layer shown at Investor Day, which "is a product now". It routes tasks to cheaper models where appropriate, tracks token burn down to the employee level, and sets budgets with both incentives and disincentives. He co-runs it with the CTO. "Of the many things I'm nervous about, I'm not nervous about that." On Act 4 payments, he traced the path from Pay Per Crawl, which he called insufficient because "you can crawl a page once, pay for it, and then use it 1,000 times", to pay-for-use and a two-sided marketplace. In that marketplace LLMs signal the content they would pay for (freshness, reputation, fields of interest) and publishers get pricing signals. He sized the engineering problem as follows: about 500 million requests per second today, and even if only 1–2% are monetizable, that is tens of millions and eventually hundreds of millions of micro-transactions per second, against Visa's roughly 80,000 at holiday peak. Hence his question: "who else has that distribution network?" He also teased an Act 5.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Event | RBC Global Technology, Internet, Media and Telecommunications Conference, Wednesday 18 Nov 2026 | [1×: Investing.com] |
| Speakers | CFO "Thomas"; "Phil" (Cloudflare); RBC moderator | [transcript] |
| Q3 ARR | Surpassed $3B | [1×: Investing.com, restates Q3 print] |
| Q3 revenue beat | 6%, largest in company history | [transcript] |
| 10-quarter average beat | "Slightly above three" percent; CFO's "close to the pin" reference | [transcript] |
| Q4 / FY guide | Raised more than expected (moderator); "largest beat and raise" for full year (CFO); figures not given | [transcript] |
| Margins | Highest in company history; percentage not given | [1×: Investing.com] |
| ACV | Largest ACV quarter in company history | [transcript] |
| CRPO | 37% (Investing.com summary glosses CRPO as "customer retention and profitability optimization", which looks like an AI-summary error; standard usage is current remaining performance obligations) | [transcript; gloss flagged] |
| Pipeline | Highest in company history | [transcript] |
| DNR | At peak and still rising; value not given | [transcript] |
| G&A % of revenue | 13% → 7% this year; long-run target low single digits | [transcript] |
| R&D % of revenue | 13–14%, below 15% target | [transcript] |
| Restructuring | Q2 2026 headcount reduction | [transcript] |
| GAAP profitability | Pulled forward by "almost two years" | [transcript] |
| Machine-initiated traffic | ~68% (radar.cloudflare.com, night of 17 Nov); first >50% "in May of this year" per CFO, i.e. May 2026 (Investing.com's AI summary says "May 2024", which contradicts the transcript; transcript preferred) | [transcript; summary conflict flagged] |
| Internet coverage | ~30% (29.9% "this morning"); 20% about a year ago; 15 years to reach 20% | [transcript] |
| Quarterly coverage add | Nearly 5% of internet in Q3 | [transcript] |
| Competitor coverage | "Single-digit" percentages | [transcript] |
| Developers | 10 million; no plateau seen | [transcript] |
| Network throughput | ~500M requests per second | [transcript] |
| Visa comparison | ~80,000 tx/s at holiday peak (CFO's figure) | [transcript] |
| PHP vulnerability | Runtime used by ~70% of websites; existed ~8–10 years; WAF rule 9h before disclosure; live <30s network-wide | [transcript] |
| Cloudflare Signals pilot | With OpenAI; <1% of traffic; >100M previously unseen websites surfaced; first Act 4 monetization in Q3 | [transcript] |
| Act 4 products launched | Monetization Gateway, Wallet, Identity | [transcript] |
| Agentic growth framing | Prince "1,000x in five years"; "a lot faster" per earnings call | [transcript] |

## Contradiction Check

- **[[Theses/NET - Cloudflare]], growth-durability assumption (re-acceleration is real and not deal-driven):** this **supports** the assumption. The CFO says no single deal or product drove Q3, and the forward indicators (ACV record, CRPO 37%, record pipeline, rising DNR, record sales productivity) all point the same way. The caveat is that he names "a lot of variable consumption, including pool of funds" as part of the quarter. Consumption and pool-of-funds revenue is less contracted than subscription, so part of the 6% beat may be usage-driven and less repeatable. That matches his own instruction not to extrapolate 6%. Net: durability supported, beat magnitude normalising to ~3%. /sync should state this so the thesis does not carry "6% beats" as a run-rate.
- **NET thesis, margin / GAAP-profitability path:** this **strengthens** the operating-leverage leg. G&A at 7% (from 13%) and R&D below target while token spend rises shows AI-internal usage is not eating the margin, which is a common bear worry for software names. The GAAP pull-in of "almost two years" is a management qualitative statement with no target date or figure in this source, so record it as a management claim [transcript], not a datapoint. Check whether the thesis carries a dated GAAP-profitability expectation, since this would bring it forward.
- **NET thesis, positioning / TAM framing (security + CDN vs developer platform):** this **extends** the framing. "Agentic cloud", the CPU-not-GPU bottleneck and Durable Objects' horizontal scaling move the platform story from "fourth public cloud" to agent orchestration. That is a different competitive set from GPU neoclouds. It is a positioning claim, not evidence that Workers revenue is now material, and the source gives no Workers revenue split. Open question for the thesis: what share of the Q3 beat came from Workers/Workers AI versus security? The source calls Workers growth "another big contributor" but does not quantify it.
- **NET thesis, Act 4 / AI-crawler monetization (Pay Per Crawl):** this updates the mechanism. The CFO himself calls Pay Per Crawl "not good enough" because of crawl-once/use-many economics, and says the model moves to pay-for-use plus a two-sided marketplace. First Act 4 revenue came in Q3 (Signals pilot with OpenAI), but no revenue size is disclosed. The scale argument (500M req/s, 1–2% monetizable vs Visa's ~80k tx/s) is a TAM illustration, not a forecast. Treat "Act 4 will dwarf Acts 1–3" as management ambition. A falsifier to watch: Act 4 revenue disclosure in future prints.
- **NET thesis, security moat / competitive share:** the 30% coverage figure with "single-digit" competitor shares, and the sub-30-second WAF rollout nine hours ahead of disclosure, support a network-scale-as-moat insight. The "fourth call goes to Cloudflare" vulnerability-disclosure flywheel is a new qualitative mechanism worth recording. Risk side: the PHP patch "leaked a bit too early", and the CFO's "N minus one" comment on limiting who is told about severe vulnerabilities shows that early-notification access depends on trust, which a leak could damage.
- **Cross-book (no propagation proposed):** the moderator's "you're not a neocloud" framing and the CPU-capacity claim are a contrast with the GPU-rental names in the book (NBIS) but do not bear on those theses. No thesis edit is suggested outside NET.

## Source Excerpts

> "There was not a single KPI that we tracked that wasn't ahead of expectations, and it was not one big deal or one product." (Thomas, CFO)

> "I wouldn't copy and paste 6%... The average across the last 10 quarters is slightly above three. That seems like that would be close to the pin." (Thomas, CFO)

> "It took us literally 15 years to get to 20... It took us a year to get to 30, a quarter to get the last. We were 29.9 this morning." (Thomas, CFO)

> "There is just not enough CPU capacity on the planet in order to cater for hundreds of millions or, forget about it, even billions of concurrent agent doing business." (Thomas, CFO)

> "Our ability to pull in GAAP profitability by almost two years now... is a reflection of the frontier, the unit economic frontier on Workers and Workers AI shifting up and to the right." (Thomas, CFO)

> "Act four will dwarf Act 1 and Act 2 and Act 3." (Thomas, CFO)
