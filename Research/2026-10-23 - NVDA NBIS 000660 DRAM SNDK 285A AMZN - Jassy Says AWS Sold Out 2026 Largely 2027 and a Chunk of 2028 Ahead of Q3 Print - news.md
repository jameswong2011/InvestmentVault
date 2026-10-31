---
date: 2026-10-23
tags: [research, AI Infrastructure, DRAM & HBM Memory, NVDA, NBIS, 000660, DRAM, SNDK, 285A, AMZN]
sector: AI Infrastructure — Hyperscaler Capex & Memory
ticker: NVDA
source: 'https://tokenpost.com/news/business/39494'
source_type: news
propagated_to: ['NVDA', 'NBIS', '000660']
---

<!-- vault_filename: 2026-10-23 - NVDA NBIS 000660 DRAM SNDK 285A AMZN - Jassy Says AWS Sold Out 2026 Largely 2027 and a Chunk of 2028 Ahead of Q3 Print - news.md -->

# Amazon CEO Says AWS Has Sold Out 2026 Capacity Ahead of Earnings — 2027 Largely Sold, a Good Chunk of 2028 Gone

## Thesis Delta

The tape in the week to 24 October priced the AI build as a financing problem turning into a demand problem: CoreWeave's financing freeze, five pulled IPOs, Musk-capex selloff and Microsoft's reported capex trim all read as "peak capex, demand to be proven". The largest buyer in the chain said the reverse on 23 October. AWS is sold out for 2026, "largely" sold out for 2027 and "a good chunk" of 2028, while spending about $220B this year, and Jassy says it is still "leaving a meaningful amount of demand on the table". The binding constraint he names is supply (power, data-centre shells and memory), not customers, and he expects the memory shortage to last beyond 2027. For the book this means consensus is pricing a 2027 cliff in hyperscaler demand and memory pricing, but the biggest cloud is booking three years forward and rationing its own HBM-versus-DRAM allocation. That supports [[Theses/000660 - SK Hynix]] and [[Sectors/DRAM & HBM Memory]] on duration, and [[Theses/NBIS - Nebius Group]] on overflow demand. The cost is a sharper custom-silicon threat to [[Theses/NVDA - Nvidia]] at AWS (Trainium claimed 30–40% better price-performance, Anthropic multi-GW commitment). Conviction-trigger touch: none of the HIGH, LOW or CLOSE legs on 000660, NBIS or NVDA is touched. The source is a CEO interview with no HBM price print, no Rubin allocation figure and no NBIS collateral detail. This is a flag only; conviction and status are unchanged.

## Summary

TokenPost (John Kim, published 23 October 2026 9:09 PM EDT, 24 October 12:09 PM Sydney time) frames Andy Jassy's interview as a pre-earnings demand signal. In an interview released 23 October, Jassy described AWS capacity for 2026 as sold out, 2027 as largely sold out, and "a good chunk" of 2028 as sold. AWS still holds some capacity back for on-demand use. The article sets that against the numbers the market will test on 29 October. AWS Q2 revenue rose 37% year over year to $42.2B with $16.6B of operating income, and Amazon gives no separate Q3 AWS revenue forecast. In July, Jassy raised 2026 cash capex to about $220B from about $200B, citing higher memory costs. Trailing-twelve-month free cash flow to 30 June was a $7.6B outflow, which Amazon attributes mainly to AI-related property and equipment purchases. Q3 guidance is $197–202B of sales and $22.5–26.5B of operating income, with an ~80bp FX headwind and a ~400bp Prime Day timing distortion. The Street sits at $1.96 EPS on ~$202.2B, just above the top of the guide. TokenPost also warns that Q2's $5.75 diluted EPS included $53.4B of non-operating pretax gains, mainly from the Anthropic stake, so it is not an operating comparison. The results call is Thursday 29 October at 5 p.m. ET (Friday 30 October 8:00 AM Sydney time).

The primary is a short syndicate (336 words), so this note also draws on two free full-text reports of the same a16z Show interview with Ben Horowitz and Erik Torenberg: BigGo Editorial (2,582 words) and Dealroom News (326 words). Dealroom adds three things. AWS's AI business passed a $25B annual run rate within the first three years of the generative-AI wave, against about $60M for AWS itself three years after launch. Jassy said Amazon "could invest a lot more and it wouldn't be a bad use of capital". And he named the bottlenecks: "There's only so much data center and power today. There's only so much memory, and I don't think that that shortage ends in 2027." Dealroom describes this as a trade-off between allocating memory to HBM for AI accelerators and to ordinary DRAM for AWS's non-AI business. Asked whether AWS would move capacity from long-standing customers to AI labs willing to pay almost anything, Jassy said, "We're not going to squeeze our customers." Dealroom notes that a week earlier Horowitz had quoted Jassy as saying Amazon's AI compute was sold out "beyond 2028". Amazon has disclosed no contracted capacity or backlog figure behind the remarks.

BigGo reconstructs Jassy's defence of the spending. Capex has two buckets with very different risk. Data-centre shells take about two years before monetisation and last about 30 years. Servers and networking are ordered only months ahead, last five to six years and pay back in about three years on average. "Most of the deals are about five-year commitments," so if a customer does not show up, Amazon does not buy the gear. The cost is free cash flow in years when many shells are under construction at once. BigGo puts TTM FCF at −$7.6B against +$18.2B a year earlier, driven by a $66.1B year-over-year rise in property and equipment purchases. It cites AWS infrastructure chief Prasad Kalyanaraman calling the AI business "hugely free cash flow negative" for "the next couple of years or so". It also gives an AWS backlog near $496B and repeats the internal-documents report of roughly $5B of Nvidia GB300 racks delivered in August, then about $3B a month, sometimes before power was available. Jassy on duration: "I wish I could tell you that I thought that the supply constraints would be just a 2027 issue. I think we'll see them in different components for several years."

The rest of the BigGo piece covers demand shape and silicon. Jassy describes demand as a barbell. On one end are frontier labs consuming "gobs and gobs of compute" plus runaway apps such as ChatGPT and Claude Code. On the other are enterprises using AI for cost avoidance. The largest eventual pool is the middle, existing enterprise production apps, most of which do not yet use inference. He expects "quite a few, if not most" to do so within five to seven years, gated by inference costs that are still about an order of magnitude too high. That is the case for Annapurna. Graviton runs in 99% of the top 1,000 EC2 customers at about 40% better price-performance than x86, and Trainium is claimed at about 30–40% better price-performance than comparable accelerators, with Anthropic committed for multiple years and multiple gigawatts. Jassy calls Nvidia a deep partner, but says he sees "that same movie" in AI that he saw with Intel in CPUs. BigGo closes on peer context: Microsoft trimmed 2026 capex guidance to about $175B, Meta guides $130–145B, and the five largest hyperscalers will outspend combined operating cash flow in 2026 for the first time. Its watch list is whether 2028 sells out like 2026–27, whether enterprise inference fills the middle before depreciation lands, and whether power hookups arrive before warehoused racks depreciate.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| AWS 2026 capacity | Sold out | [3 sources: tokenpost.com, dealroom.co, finance.biggo.com; Reuters per search] |
| AWS 2027 capacity | "Largely sold out — all the big chunks" (on-demand EC2/Bedrock held back) | [3 sources] |
| AWS 2028 capacity | "A good chunk" sold | [3 sources] |
| Horowitz earlier relay | AI compute sold out "beyond 2028" | [1×: dealroom.co] |
| 2026 cash capex | ~$220B (raised in July from ~$200B, citing memory costs) | [web: tokenpost.com] |
| Capex daily rate | ~$600M/day (Horowitz framing) | [2 sources: dealroom.co, finance.biggo.com] |
| Memory shortage duration | Does not end in 2027 (Jassy); supply constraints "in different components for several years" | [2 sources: dealroom.co, finance.biggo.com] |
| AWS AI run rate | >$25B within ~3 years of gen-AI wave (vs ~$60M AWS at year 3) | [1×: dealroom.co] |
| AWS Q2 2026 revenue | $42.2B, +37% YoY (fastest in 18 quarters per BigGo) | [2 sources: tokenpost.com, finance.biggo.com] |
| AWS Q2 2026 operating income | $16.6B | [web: tokenpost.com] |
| AWS backlog | ~$496B | [1×: finance.biggo.com] |
| Amazon Q2 2026 net sales | $200.6B, +20% YoY | [web: tokenpost.com] |
| Amazon TTM FCF (to 30 Jun 2026) | −$7.6B (vs +$18.2B a year earlier) | [2 sources for −$7.6B; 1×: finance.biggo.com for prior-year] |
| YoY rise in PP&E purchases | $66.1B | [1×: finance.biggo.com] |
| Q3 2026 sales guide | $197–202B; ~80bp FX headwind; ~400bp Prime Day timing effect | [web: tokenpost.com] |
| Q3 2026 operating income guide | $22.5–26.5B | [web: tokenpost.com] |
| Q3 consensus | EPS $1.96; sales ~$202.2B | [1×: tokenpost.com] |
| Q2 2026 diluted EPS | $5.75 incl. $53.4B non-operating pretax gain (mainly Anthropic) | [web: tokenpost.com] |
| Results call | Thu 29 Oct, 5 p.m. ET (Fri 30 Oct 8:00 AM Sydney time) | [web: tokenpost.com] |
| Capex bucket: shells | ~2-yr lead, ~30-yr life | [1×: finance.biggo.com relaying Jassy] |
| Capex bucket: servers/network | Months lead, 5–6-yr life, ~3-yr payback | [1×: finance.biggo.com relaying Jassy] |
| Typical deal tenor | ~5-year commitments | [1×: finance.biggo.com relaying Jassy] |
| GB300 rack deliveries | ~$5B in Aug, then ~$3B/month | [1×: finance.biggo.com, citing internal documents] |
| Graviton | 99% of top 1,000 EC2 customers; ~40% better price-performance vs x86 | [1×: finance.biggo.com, company claim] |
| Trainium | ~30–40% better price-performance vs comparable AI chips; Anthropic multi-year, multi-GW | [1×: finance.biggo.com, company claim] |
| Peer capex | MSFT 2026 trimmed to ~$175B; META $130–145B | [1×: finance.biggo.com] |

Vault links: [[Theses/NVDA - Nvidia]], [[Theses/NBIS - Nebius Group]], [[Theses/000660 - SK Hynix]], [[Sectors/DRAM & HBM Memory]], [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]], [[Sectors/Neoclouds & GPU-as-a-Service]]. Prior AWS context: [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]] (the capex raise itself), [[Research/2026-10-20 - NVDA NBIS - AWS Early Rack Receipt Buys GB300 Racks Then Waits for Power - news]] (the GB300 rack and dark-GPU story, not re-counted here), [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]] (Trainium software path), [[Research/2026-10-04 - NVDA NBIS - Amazon GPU Rental Hike 8B Leaseback - news]] (AWS pricing behaviour). Memory duration context: [[Research/2026-09-29 - DRAM 000660 SNDK - JPM HBM Shortage Through 2028 - analyst-report]]. Capex-versus-cash-flow framing: [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]].

## Contradiction Check

**Supports [[Theses/000660 - SK Hynix]] on cycle duration (Key Non-consensus Insights on HBM/DRAM tightness running past 2027; Mental Model #18, conflating cycle and structural shifts).** This is a buyer, not a seller, saying memory supply does not catch up in 2027. That is the same direction as [[Research/2026-09-29 - DRAM 000660 SNDK - JPM HBM Shortage Through 2028 - analyst-report]] and Samsung's 75–80% booked 2027 LTAs, but it comes from the demand side. Amazon cited memory costs in July as the reason for raising capex by about $20B, which is direct evidence that memory pricing is passing through to hyperscaler budgets. The explicit HBM-versus-conventional-DRAM allocation trade-off supports the [[Sectors/DRAM & HBM Memory]] argument that HBM wafer consumption keeps commodity DRAM tight, which is the transmission into the Roundhill DRAM ETF sleeve. It does not touch the 000660 LOW trigger leg (a), the Samsung-versus-SKH HBM revenue comparison, or its pricing leg. There is no price print, and the 28 October SKH print remains the test. NAND, and so [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]], is not named in any of the three sources, so those links are weak sector matches only.

**Supports [[Theses/NBIS - Nebius Group]] on demand and is silent on its financing risk.** If AWS has sold out 2026–27 and is turning demand away, overflow to neoclouds is structural, which fits [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]]. But "we're not going to squeeze our customers" also means the largest provider is choosing not to charge clearing prices. That caps how far neocloud spot pricing can run above hyperscaler list, so neocloud pricing power comes from scarcity of slots, not from AWS leaving price on the table. The live NBIS issue is the undefined "primarily GPU-collateralised" CLOSE leg on the $3.5B Citi bridge, which this source does not touch. Demand that is visible three years out improves refinancing optics, but it is AWS's demand, not Nebius contract evidence.

**Challenges [[Theses/NVDA - Nvidia]] at the margin at AWS.** Jassy explicitly frames Trainium as a replay of Graviton against Intel ("that same movie"), claiming about 30–40% better price-performance and an Anthropic multi-GW commitment. That is stronger language than the TorchNeuron note implied. The offset is that a sold-out 2028 with ~$5B/month-class GB300 intake (prior note) means Nvidia volume at AWS is not at risk in the forecast window. The challenge is to share of incremental AWS accelerator dollars after 2027, not to near-term units. Treat this as a flag on any NVDA insight that assumes hyperscaler custom silicon stays sub-scale.

**Counter-signal to note.** BigGo reports Microsoft trimmed its 2026 capex guide to about $175B. Amazon's TTM FCF is negative, and the five largest hyperscalers out-spend operating cash flow in 2026. Jassy's sold-out claims are unquantified, with no contracted-capacity figure, and are made by a party with every incentive to sound supply-constrained before a print. The falsifier is the 29 October print. If AWS growth decelerates from 37% while capex holds at $220B, the "sold out" framing describes allocation, not revenue, and the memory-duration read weakens with it. Action for `$sync`: Log entries on NVDA, NBIS, 000660 and Sectors/DRAM & HBM Memory, plus a Recent Research line on Neoclouds. No conviction or status change.

## Source Excerpts

> "Even spending $220 billion this year, we're leaving a meaningful amount of demand on the table." (Jassy, via TokenPost)

> "2027 is largely sold out. We always leave a certain amount for on demand and our inference service bedrock, or EC2, but largely sold out all the big chunks. A good chunk of 2028 is sold out." (Jassy, via Reuters as reported in search results)

> "There's only so much data center and power today. There's only so much memory, and I don't think that that shortage ends in 2027." (Jassy, via Dealroom)

> "I wish I could tell you that I thought that the supply constraints would be just a 2027 issue. I think we'll see them in different components for several years." (Jassy, via BigGo)

> "We're not going to squeeze our customers." (Jassy, via Dealroom)

Also reported by: https://finance.biggo.com/news/ae34aa32c58cdda7 (secondary full text used above), https://dealroom.co/news/165605-andy-jassy-aws-capacity-is-sold-out-for-2026-largely-sold-out-for-2027-a/, https://www.investing.com/news/stock-market-news/amazon-cloud-capacity-sold-out-through-2027-ceo-jassy-says-4970506 (Reuters).
