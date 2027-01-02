---
publish: true
date: 2026-12-09
tags: [macro, technology, artificial-intelligence, datacenters, capex, semiconductors]
status: active
source: "Independent synthesis of company filings, official statistics, primary research, and vault evidence"
---

# Sustainability of AI Capex

## Executive judgment

The weakest part of the 2027–30 build is capacity whose sponsor must raise capital before it can deliver the first billable rack. Visible Alpha's forecast of $1.2tn for 2027 capex at five large technology companies assumes those companies also need external capital [web: thenextweb.com, citing Visible Alpha via FT], increasing competition for funding ([[Research/2027-01-01 - NBIS 000660 MRVL ANT - Big Tech 2027 Capex to Outspend Rest of SP 500 - news]]). At year-end, CoreWeave's oversubscribed $4.35B Meta-backed project loan showed that contracted capacity could still attract lenders, while its corporate bond spread of 928bp remained far above hyperscaler spreads [2 sources: econotimes.com, stocktwits.com; underlying spread data: Carson] ([[Research/2027-01-01 - NBIS CRWV - CoreWeave Bond Spread Falls to 928 Basis Points From 2026 Peak - news]]). Bloomberg Intelligence cut its cumulative neocloud spending estimate from $1.27tn to $754.8bn; the $515.2bn difference is a revision to one forecast, with no disclosed company or annual split, so we give less weight to the externally financed expansion case without subtracting that sum from hyperscaler guidance or treating it as cancelled orders. [DCD’s report of the BI revision](https://www.datacenterdynamics.com/en/news/bloomberg-intelligence-revises-neocloud-spending-forecasts-down-by-40/); [[Research/2026-12-08 - NBIS CRWV NVDA - Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40pct - news]].

The last days of December 2026 widened that split. North American cloud buyers continued to absorb memory, and IDC forecasts 2027 semiconductor revenue of $2.9T (+65%), with memory up 97% [web: eetasia.com], while some 1.6T optical modules rose 25–30% in price on scarce DSPs [1×: China Securities Net via trendforce.com]. TrendForce also reported that advanced optical DSP waits could extend to the end of 2028 [1×: TrendForce via benzinga.com] ([[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]). Against that, Chinese clouds and overseas neoclouds cut server procurement, TrendForce expects NAND contract prices to fall 3–8% in Q1 2027 [web: trendforce.com], and late-December spot GPU rents fell sharply [1×: ilyadushin.substack.com, citing Ornn]. NAND contract prices had fallen 20.8% over two months and PC DDR5 chip contracts fell 9.8% in December [1×: TrendForce DRAMeXchange via Yonhap and wccftech.com] ([[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]]), although mobile DRAM prices moved higher [1×: Sigmaintell via Seoul Economic Daily, invezz.com] ([[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]). Nebius plans to fund 75–85% of its $40–45B 2027 capex from customer prepayments and contract-backed borrowing [3 sources], receipts that depend on sites being delivered on time. Industrial groups backed by small Nvidia stakes are adding regional capacity even as specialised neocloud financing tightens [1×: linkdood.com], and large labs are contracting directly with data-centre landlords [web: dealroom.co]. Rising component costs alongside falling rental rates squeeze the returns on newly financed capacity from both sides; we retain the digestion base case, now with weaker support from the pricing of delivered compute.

**The mid-2026 demand ledger put $850–900B of annual ecosystem capex against $150–180B of annualised end-buyer revenue (roughly 5–6×); this is a dated spending-to-revenue comparison, not a debt-service coverage ratio. Aggregate spot pre-tax ROIC on the estimated $1.0–1.2T of AI-incremental capital invested through 2026 is only 5–7%, below an 8–10% cost of capital, before the full depreciation wave reaches earnings.** None of that makes AI demand false. Workload growth, revenue capture, and asset-owner returns are different variables.

**The 5–7% headline is a spot estimate of near-term returns built on a backward-looking method: today's attributable operating profit divided by capital invested to date, not a forecast of what the build will ultimately earn.** It mechanically penalizes cohorts still ramping toward monetization. True long-run ROIC is impossible to estimate today and will not cluster near its mean: the distribution is power-law: exceptionally high for the few AI winners that convert compute into durable revenue capture, exceptionally negative for losers holding stranded or refinanced capacity, but the capital-weighted average can still fall below the cost of capital if the unsuccessful cohorts absorb most of the investment. That asymmetry is what participants are underwriting: a seat at the table is an option on AI-winner economics, and every company holding one is racing to capture them rather than pricing capex off the spot return. The spot measure's role in this note is a clock, not a verdict: it dates how much monetization must arrive before the depreciation wave lands, and it prices the cost of owning the wrong cohort.

The build is four cycles sharing one label:

| Tranche | Approx. 2026 share | Funding durability | Return character |
|---|---:|---|---|
| Core-franchise defense and internal use | 30–35% | Operating cash flow; cut last | Strategically mandatory, financially hard to attribute |
| Merchant enterprise cloud | ~25% | Mostly operating cash flow | Proven demand pool, but adoption-depth and price/volume risk remain |
| Frontier-lab-serving capacity | 25–30% | Debt, SPVs, prepays, vendor finance | High counterparty, utilization, and residual-value risk |
| Lab/sovereign self-build | 10–15% | Equity or state capital | Highest elasticity to funding conditions; financial hurdle may be secondary |

Roughly **55–60% of spend sits in cash-funded franchise defense and enterprise cloud**, while state or equity capital funds part of the remainder. The most cyclically fragile 30–35% is lab-committed and leveraged merchant capacity: tranche C plus the equity-funded share of D; state-funded self-build answers to politics, not financing. SemiAnalysis (Aug 2026) adds an *inside-tranche* allocator: selling frontier tokens at API prices reaches as high as $100M per MW per year vs sub $30M per MW for open TaaS / colo / RecSys / legacy cloud, so Anthropic+OpenAI (27% of 2026 net new GW today, including Bedrock/Foundry/Gemini Enterprise Agent) should outbid overflow and open serving for incremental megawatts [1×: SemiAnalysis]. That reallocates mix inside tranche C; it does not close the $850–900B vs $150–180B coverage gap. This funding mix makes a telecom-style systemic collapse unlikely. The base case is therefore **digestion, not crash**: capex reaches roughly **$1.0–1.1T in 2027**, slows to **$1.1–1.25T in 2028**, then runs flat to down in 2029 as depreciation and financing discipline expose weak cohorts. The correction is concentrated in contestable capacity rather than the qualification-gated silicon, networking, memory, and power bottlenecks. The Q3 2026 prints (21 October to 17 November) leave the 2026 anchor inside its range but tilt the January 2027 branch point toward the §XI race path: no hyperscaler has signalled a sub-20% 2027 guide (Alphabet 'increase significantly', Amazon 'meaningfully more' than ~$220B, S&P's Meta base case above $225B), while the financing crossover has arrived (Alphabet and Meta free cash flow negative in Q3, Oracle and the neoclouds raising equity or prepay-backed secured debt) and rental pricing shows the first cracks at the top of the curve (§X).

Demand has two opposite shapes. Corporate automation is deep but rate-limited by organizational redesign: documented processes, governed context, decision rights, liability, and change capacity mature on a decade clock that suppliers cannot accelerate with more compute. Consumer and prosumer adoption is fast but shallow: free substitutes, an $8–20 mass-market price band, 5–6% current paid conversion, high churn, and power-law output monetization cap revenue. The conservative 2031 ranges are **$250–400B of corporate AI software/agents/API revenue**, **$20–40B of government applications**, and **$85–135B of consumer/prosumer revenue**.

Those direct pools sum to **$355–575B by 2031**. A broader de-circularized monetization path can reach roughly **$850B by 2030** only by also counting end-customer cloud/model consumption, advertising and commerce uplift, and internal cost savings once, never lab revenue, cloud revenue, and chip revenue for the same dollar. Even that broader path does not support an uninterrupted consensus glide to $1.4T of capex in 2028 without unusually high usage elasticity and financing appetite.

The return dispersion matters more than the average. Chokepoint suppliers can retain monopoly-like returns while integrated hyperscalers earn acceptable blended returns through cloud, advertising, applications, and internal savings. Leveraged merchant capacity and frontier-lab commitments can destroy equity value even if every accelerator remains useful. The industry can be **functionally underbuilt and financially overbuilt at the same time**.

### Forecast snapshot

| Question | Conservative view |
|---|---:|
| 2026 ecosystem capex | **$850–900B** |
| 2026 annualized priced end demand (mid-2026 run-rate; Q3 lab prints point to the top of range or above, §II) | **$150–180B** |
| 2026 ecosystem capex / mid-2026 annualised end-buyer revenue | **5–6x** |
| AI-incremental capital invested through 2026 | **$1.0–1.2T** |
| Current aggregate pre-tax ROIC | **5–7% vs. 8–10% WACC** |
| 2031 corporate AI software/agents/API | **$250–400B** |
| 2031 government applications | **$20–40B** |
| 2031 consumer/prosumer | **$85–135B** |
| 2027–2031 base cumulative capex | **$5.5–6.5T** |
| Base capex shape | **2028–29 digestion; re-acceleration from 2030** |
| Binding base-case gate | **Organizational readiness, then financing discipline** |

## Scope and method

### What is being measured

| Term | Definition used here | Exclusions |
|---|---|---|
| **Ecosystem capex** | Reported or estimated physical capital expenditure by hyperscalers, Oracle, neoclouds, labs, Chinese platforms, and sovereign asset owners | Frontier-lab commitments already financed on another asset owner’s balance sheet; adding commitments to the owner’s capex would double-count |
| **AI hardware capex** | Accelerators, host CPUs, memory, networking/optics, storage, racks, and power electronics bought for AI clusters | Land, buildings, grid interconnects, long-lived power generation, and non-datacenter Amazon logistics/satellite assets |
| **Priced end demand** | Dollars paid by consumers, enterprises, and governments for AI functionality, counted once at the ultimate end buyer | A lab’s API revenue counted again as hyperscaler cloud revenue and again as hardware revenue |
| **Direct application/agent revenue** | Copilots, agents, creative/building tools, vertical AI, governance, and application-level usage/outcome fees | Infrastructure revenue and indirect advertising, commerce, or internal-cost value |
| **Datacenter ROIC** | After-tax operating profit attributable to a datacenter cohort divided by the full capital invested in that cohort | Reported by none of the five companies; the note therefore uses bounded proxies |
| **Projection window** | 2026 current-year anchor plus calendar 2027E through 2031E | Longer-run deployment upside after organizational redesign |

Company filings, official adoption surveys, current vendor pricing, productivity experiments, and a de-circularized demand ledger provide the anchors. Third-party capex forecasts are used as outside-view checks, not as the answer.

### Why exact datacenter ROIC is unknowable from public accounts

Each company mixes several economic engines inside the same facilities:

1. **External rental:** Azure, AWS, Google Cloud, and OCI sell compute, storage, database, and model access.
2. **First-party applications:** Microsoft 365 Copilot, GitHub Copilot, Gemini, advertising systems, recommendation models, and internal agents consume the same hardware.
3. **Indirect revenue uplift:** better ad targeting, search retention, conversion, content ranking, and marketplace efficiency raise revenue without an “AI revenue” line.
4. **Cost avoidance:** coding, customer service, moderation, security, and infrastructure optimization can generate a return without external revenue.
5. **Strategic capacity:** sovereign, research, and competitive-option capacity may be rational even below a normal financial hurdle.

Reported PP&E is also the wrong denominator. Net PP&E subtracts accounting depreciation; true invested capital should include construction in progress, finance leases, datacenter operating leases, networking, working capital, and retired or impaired assets. Segment operating income is the wrong numerator because cloud segments bundle software and support, while advertising segments contain decades of accumulated data and distribution.

The analysis therefore uses three layers:

- **direct-monetization signal:** segment operating income / total company net PP&E;
- **whole-company return ceiling:** total operating income / total company net PP&E;
- **cohort profit-conversion ceiling:** change in after-tax company operating income / cumulative capex over the same period.
- **aggregate spot-return estimate:** attributable current AI operating profit / estimated AI-incremental capital invested.

None is labelled datacenter ROIC. Agreement across all four raises confidence; divergence reveals where attribution is doing the work.

## I. What the last six years of capex produced

### The capital step-up

Reported capex rose at a **32% compound rate from 2020 to 2025**, then approximately doubled again in the 2026 plans. The forward column mixes cash capex, lease-inclusive guidance, and fiscal years, so it defines the capital envelope rather than a clean accounting subtotal.

| $B | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 plan / run-rate (post-Q3 prints) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Microsoft | 15.4 | 20.6 | 23.9 | 28.1 | 44.5 | 64.6 | **~170–190 (trimmed from 190; sources differ on basis)** |
| Alphabet | 22.3 | 24.6 | 31.5 | 32.3 | 52.5 | 91.4 | **195–205 (held at Q3)** |
| Amazon | 40.1 | 61.1 | 63.6 | 52.7 | 83.0 | 131.8 | **~220 (raised from ~200 in August; held at Q3)** |
| Meta | 15.1 | 18.6 | 31.4 | 27.3 | 37.3 | 69.7 | **135–145 (narrowed at Q3)** |
| Oracle | 1.6 | 2.1 | 4.5 | 8.7 | 6.9 | 21.2 | **~70 net / $90–95 gross FY27 plan (unchanged at FQ1)** |
| **Core five envelope** | **94.5** | **127.0** | **155.0** | **149.1** | **224.1** | **378.7** | **~$790–830** |

**Comparability limits:** Microsoft and Oracle use June/May fiscal years; the other rows are calendar-year reporters. Amazon’s reported asset purchases include fulfillment and other non-datacenter assets. Meta’s guide includes leases. Oracle’s plan distinguishes roughly $70B of net capex from $90–95B gross before $20–25B of customer prepays. It is an asset-owner envelope, not pure AI spend.

Alphabet’s H1 2026 capex reached **$80.6B** and Q3 added **$51.4B** (against ~$55.1B expected, because TPU systems sold to third parties are built through inventory and operating cash flow rather than the capex line), holding the plan at **$195–205B**, above the $175–185B disclosed in the [FY2025 release](https://abc.xyz/investor/events/event-details/2026/2025-Q4-Earnings-Call-2026-Dr_C033hS6/default.aspx). [Microsoft’s FY2026 Q3 call](https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3) implied approximately **$190B** of calendar-2026 capex, including $25B of component inflation; two-thirds of Q3 capex was short-lived GPUs and CPUs. Its fiscal Q1 2027 print (29 October) then showed capex including finance leases of **$45.2B** against ~$50.7B expected, with the shortfall attributed to delayed third-party (GPU-as-a-service) deliveries, short-lived assets up to ~75% of spend, a fiscal Q2 guide of 'over $50B', and a calendar-2026 figure reported nearer **$170B** (secondary sources conflict on the basis). [Amazon’s FY2025 release](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/) guided to roughly **$200B** across Amazon; the plan was lifted to ~**$220B** in August and held at the Q3 print. [Meta’s Q1 2026 release](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-First-Quarter-2026-Results/) raised its range to **$125–145B**, narrowed at Q3 to **$135–145B**, which implies a Q4 of roughly $49–59B against $34.9B in Q3. [Oracle’s FY2026 10-K](https://www.sec.gov/Archives/edgar/data/1341439/000119312526277521/orcl-20260531.htm) reported **$55.7B** of capex against $32.0B of operating cash flow before the larger FY2027 plan; FQ1 FY27 capex was **$28.5B** (from $8.5B a year earlier, ~$11.4B covered by customer prepays) with the plan unchanged.

Adding CoreWeave’s **$31–35B** guide, Nebius, xAI, Chinese platforms, and sovereign builds, while excluding contracts already financed on a hyperscaler balance sheet, produces the conservative **$850–900B 2026 ecosystem anchor**. The lower figure versus a simple sum of announced commitments reflects netting, timing, lease treatment, and double-count removal. Post-Q3 outside tallies sit around it: $803–828B for Amazon, Alphabet, Meta, Microsoft and SpaceX combined, and $917B for the wider ecosystem in Morgan Stanley's count.

### Cash-flow coverage has already separated

| Company | Latest capex | Operating cash flow | Capex / OCF | Interpretation |
|---|---:|---:|---:|---|
| Microsoft FY25 | $64.6B | $136.2B | **47%** | Legacy software and cloud fund the build with room to spare |
| Alphabet FY25 | $91.4B | $164.7B | **56%** | Search advertising remains the financing engine |
| Amazon FY25 | $131.8B | $139.5B | **95%** | Build consumed almost all operating cash flow before leases and other uses |
| Meta FY25 | $69.7B | $115.8B | **60%** | Advertising funds AI despite Reality Labs losses |
| Oracle FY26 | $55.7B | $32.0B | **174%** | External financing and contracted customer economics are load-bearing |

The funding hierarchy matters. Microsoft, Alphabet, and Meta can tolerate a weak AI cohort because high-margin incumbency cash flows absorb it. Amazon can fund the build but has little free-cash-flow cushion at the current cadence. Oracle raised debt and equity while scaling OCI; its return depends more directly on contract duration, customer credit, financing cost, and residual hardware value.

### The funding crossover changes the base rate

The marginal dollar is moving from internally funded strategic investment toward credit, prepays, SPVs, and supplier finance:

- Alphabet’s Q2 2026 capex was **$44.9B against $39.1B of operating cash flow**, an early quarterly crossover; Q3 confirmed it with free cash flow of **negative $9.1B**, long-term debt of **$125.1B** (from $21.6B a year earlier), and purchase commitments of **$924B**;
- Oracle’s FY2026 free cash flow was approximately **negative $24B**, FQ1 FY27 free cash flow was about negative $5B, debt sits near $125B, a $20B at-the-market equity sale completed in the quarter, and a further ~$20B stock-and-bond sale was filed on 2 November;
- Meta paused buybacks in Q1 2026 (no repurchases; authorization retained) while free cash flow fell to $12.4B, then turned to **negative $2.1B** in Q3 with cash roughly equal to long-term debt ($82.5B vs $80.9B), a new non-voting Class C share (effective 19 January 2027) created explicitly to finance growth, a reported $25B equity raise plus $60B ATM, and an S&P outlook change to negative on AA- that counts leases against a 1.0x leverage threshold;
- Amazon’s trailing free cash flow reached **negative $42.4B** at Q3, while Microsoft remained free-cash-flow positive ($18.6B, down 27%) and said it will tap debt 'when it's attractive';
- Man Group's 2027 outlook (added 2026-12-25) says expectations for hyperscaler capex 'appear to have peaked' and look biased to the downside, with guidance pointing to slightly negative collective free cash flow in 2026 and 2028 and a significant cash outlay in 2027. This is a view on expectations, and Man concedes an earlier peak call was wrong [1×: man.com] ([[Research/2026-12-25 - 000660 NBIS NVDA - Man Group Sees Hyperscaler Capex Expectations Peaking in 2027 - deep-dive]]);
- the capex/operating-cash-flow crossover projected for Q3 2026 has therefore arrived for Alphabet, Meta and Amazon, and HB Capital's tally puts the debt share of hyperscaler capex at 32% (from 9%), with a Big Four 2026–28 shortfall of roughly $600B that already uses the bottom of the $200–300B of annual no-stress external capacity allowed in §VII;
- obligations are migrating off balance sheet: Alphabet discloses **$91.9B** of data-centre backstops and power-equipment guarantees and Meta **$41.5B** of residual value guarantees ($133.4B combined at 30 September 2026), and Goldman credit puts off-balance-sheet leases and purchase commitments at the top five hyperscalers near $2.8T.

The outside-view warning is that railway, electrification, telecom, and shale booms became less tolerant of demand disappointment within roughly two years of the marginal dollar shifting from cash generation to credit, not that every >30%-growth capital cycle must collapse. Integrated hyperscalers are better businesses than the median historical builder, but that exception applies mainly to cash-funded franchise capacity, not to every contract they sponsor.

The frontier-lab commitment stack intensifies the risk. OpenAI’s announced commitments total roughly **$1.4T** across Broadcom, Oracle, Microsoft, Nvidia, AMD, AWS, and CoreWeave, against approximately **$25–30B of annualized revenue** at mid-2026 (the company now tells investors ~$50B for calendar 2026, down from a $70B framing that Axios attributes largely to a gross-up reversal, with its IPO pushed to 2027) and a projected 2027 cash burn near **$63B**. Anthropic's amended S-1 (2 November) puts its own commitments at **$895.4B**, of which ~$213.8B (24%) carries termination rights or conditions such as the counterparty's ability to finance, against Q3 revenue of ~$17.0B (+47% q/q after +144% in Q2, with price cuts costing ~$0.6B) and a $567M operating loss; it still priced the largest IPO on record at $83 on 19 November (~$81B raised, ~$1.5T valuation). Some figures are non-binding, multi-year, or overlapping, so $1.4T is not near-term capex. The economic issue is the circular chain: suppliers or infrastructure owners finance the customer whose commitment then supports their own revenue. Backlog protects volume only if the counterparty remains financeable.

### Direct monetization signals

| Company | 2025/FY26 monetization evidence | Operating-profit / PP&E signal | What the ratio says | What it does not say |
|---|---|---:|---|---|
| Microsoft | Intelligent Cloud revenue **$106.3B**, operating income **$44.6B**; Azure exceeded $75B | **21.8%** pre-tax on $205.0B total net PP&E | The installed cloud estate already produces strong direct profit | Intelligent Cloud includes software; total PP&E includes non-cloud assets; current capex is not fully productive |
| Alphabet | Google Cloud revenue **$58.7B**, operating income **$13.9B** | **5.6%** on $246.6B total net PP&E | Direct cloud profit has crossed scale but does not yet cover the full asset base at a high return | Search/YouTube AI uplift is outside Cloud; the denominator includes first-party infrastructure |
| Amazon | AWS revenue **$128.7B**, operating income **$45.6B** | **12.8%** on $357.0B total net PP&E | AWS is a proven profit pool | Fulfillment and logistics make the denominator much too large for AWS; capex includes non-AWS assets |
| Meta | Family of Apps revenue **$198.8B**, operating income **$102.5B** | **58.1%** on $176.4B total net PP&E | The ad platform has abundant profit capacity to fund compute | Almost none of the numerator can be causally assigned to marginal AI capex |
| Oracle | Total operating income **$20.6B**; OCI revenue **$18.1B** | **20.6% company OI / $100.0B PP&E** | Legacy software provides some earnings coverage | OCI profit is undisclosed; the 20.6% is an upper bound, not a cloud return |

The ratios support three conclusions:

1. **The legacy cloud cohort was good capital allocation.** AWS and Azure have direct profit at a scale that would be impossible without datacenters.
2. **Integrated platforms hide the best and worst returns.** Meta and Alphabet can earn exceptional returns from recommendation and advertising models while underpricing internal compute; external cloud segment margins miss that value.
3. **A profitable installed base does not validate the marginal cohort.** The 2026 spend is much larger, more accelerator-heavy, and enters a market with more suppliers, custom silicon, and price competition.

### Aggregate spot ROIC is below WACC; the layer distribution is the result

Capex above a pre-AI 2022 baseline growing at 12% annually implies roughly **$630B of AI-incremental Big Four capital in 2024–2026**. Adding Oracle’s above-trend spend, neoclouds, labs, and sovereign self-builds produces **$1.0–1.2T of cumulative AI-incremental capital by end-2026**. Current attributable operating profit is approximately **$50–70B**: frontier labs are near breakeven in aggregate, while hyperscaler AI cloud/software revenue of roughly $100–120B generates perhaps 50–60% gross margins before allocated operating expense.

That implies **5–7% aggregate pre-tax spot ROIC versus an 8–10% WACC**. The estimate is coarse (the numerator is a gross-margin proxy before allocated opex and tax, so the true operating figure is lower) but directionally more honest than assigning all platform profit growth to AI capex. Return on incremental capital is a forward cohort question, so the decisive decomposition is where the dollar sits:

| Layer | Current return evidence | Capital-cycle interpretation |
|---|---|---|
| Silicon, leading-edge fabrication, and qualified HBM/networking tolls | **35–60%+ ROIC** at leaders | Scarcity plus qualification gates preserve pricing until the bottleneck moves |
| Frontier model layer | Inflecting from loss toward positive unit economics | Anthropic’s reported inference gross-margin expansion and first operating profit are proof of possible capture, not a sector average |
| Integrated hyperscaler cloud | Accretive but undisclosed | Internal demand, distribution, and custom silicon improve utilization; transfer pricing prevents clean attribution |
| Merchant GPU rental | Mid-teens unlevered gross IRR; negative equity FCF when levered; CoreWeave interest reached **25.8% of revenue** | Contestable capacity absorbs rental-price, refinancing, and residual-value risk |
| Internal ads/search/feed defense | Unmeasurable but strategically mandatory | Return is partly avoided franchise decay, not incremental revenue |

The value-layer test cuts against treating all infrastructure as a moat. A qualified silicon or workflow chokepoint can tax the stack; a financed building full of interchangeable accelerators is capacity, not a monopoly. The aggregate can destroy value while the toll layers earn exceptional returns.

### Same-period corporate profit-conversion ceiling

The following proxy asks a narrow question: how much after-tax operating-profit growth appeared while the company spent each dollar of capex? It uses:

`(2025 operating income – 2023 operating income) × normalized after-tax factor ÷ 2023–2025 cumulative capex`

Oracle uses FY2024–FY2026. The result is an upper bound because it attributes all profit improvement to all capex without a lag.

| Company | Three-year cumulative capex | Approx. after-tax operating-profit increase | Profit-conversion ceiling |
|---|---:|---:|---:|
| Microsoft | $137.1B | $32.8B | **23.9%** |
| Alphabet | $176.2B | $36.7B | **20.8%** |
| Amazon | $267.5B | $34.5B | **12.9%** |
| Meta | $134.2B | $31.0B | **23.1%** |
| Oracle | $83.7B | $4.5B | **5.3%** |

The proxy overstates causal return for four reasons:

- 2023 was a depressed cost base for some platforms, so layoffs and expense discipline inflate the numerator;
- much of 2025 capex had not entered service and therefore depresses the denominator’s apparent return only later;
- advertising recovery and pricing contribute without requiring the measured capex;
- gross capex includes maintenance and replacement, while operating-profit growth should be compared with incremental capital.

It still identifies the direction of travel. Microsoft, Alphabet, and Meta entered the 2026 build with high-return incumbent engines. Amazon’s asset intensity already reduced the conversion rate. Oracle’s profit growth did not keep pace with its build before the next, larger cohort arrived. These are **financing-capacity and attribution ceilings**, not evidence that the marginal AI cohort earns double-digit returns.

### Company-by-company marginal return judgment

#### Microsoft — strongest direct bridge, but the 2026 denominator changes the answer

Microsoft combines three monetization routes: Azure consumption, paid application seats, and internal productivity. FY2025 Microsoft Cloud revenue reached **$168.9B**, Azure exceeded **$75B**, and Intelligent Cloud operating income reached **$44.6B**. By FY2026 Q3, Microsoft reported **more than 20M paid Microsoft 365 Copilot seats**, 250% year-over-year seat-add growth, nearly **140,000 organizations** using GitHub Copilot, and a shift toward usage-based GitHub pricing. Fiscal Q1 2027 (September quarter) added a first dollar disclosure of Azure at **$33.2B** (+48% cc, Q2 guide 49–50%) and M365 Copilot users +50% q/q, but also commercial bookings **down 12%** y/y, commercial RPO flat at ~$677–678B (+73–84% y/y depending on source), M365 commercial seat growth slowing to 5% from 7%, and free cash flow down 27% to $18.6B.

The return case is stronger than a seat count suggests because the same cluster can sell Azure tokens, power GitHub/M365, and improve Microsoft’s own engineering. The risk is the denominator: calendar-2026 capex of $190B is approximately three times FY2025 cash capex. The existing segment profit cannot be treated as the return on the new cohort. Microsoft needs either Azure revenue acceleration on a very large base or Copilot to move from low-single-digit installed-base attachment toward mass deployment while preserving user-plus-usage pricing.

**Judgment:** Microsoft has the strongest direct bridge, and the Q3 print (Azure acceleration, backlog converting faster than it refills) shifts the question from near-term demand to 2027–28 durability; there is not yet enough disclosure to underwrite a double-digit return on the 2026 cohort. Copilot and agent consumption must become a second material consumption engine rather than a feature bundled into existing licenses merely to offset the larger depreciation denominator.

#### Alphabet — direct cloud returns are catching up, indirect search returns still dominate

Google Cloud moved from **$1.7B operating income in 2023 to $13.9B in 2025**, while FY2025 Cloud revenue reached **$58.7B**. The Q4 2025 call disclosed **$240B of Cloud backlog**, more than 8M paid Gemini Enterprise seats, and rapid model-product growth. Q3 2026 moved the direct bridge materially: Cloud revenue **$30.7B (+103%)**, operating income **$11.1B** (margin 36.2% from 23.7%), backlog **$561B** (just over 55% converting within 24 months), and TPU systems now sold to third parties through an inventory-and-cash-flow cycle that the capex line understates. The same quarter printed an operating-income miss, negative free cash flow of $9.1B and a ~10% share-price fall, so the direct return is visible while the funding cost of reaching it is also visible. Search and YouTube remain the much larger profit pools.

Alphabet’s capex supports external Cloud, Gemini, Search quality, ad conversion, YouTube recommendations, and internal model development. This makes the true return wider than Cloud operating income. It also permits weak transfer pricing: first-party products may receive compute below an arm’s-length price, making Cloud margins look lower and Services margins higher.

The bear case is that AI answers substitute higher-margin search clicks, model/API prices fall faster than workload volume rises, and the company spends to defend a legacy profit pool rather than create an incremental one, not that “Gemini has no revenue.”

**Judgment:** Alphabet has the widest measurement range, narrowing at the cloud end after Q3. Search monetization can make the blended strategic return acceptable even if direct Cloud asset returns remain below WACC; a defense of legacy search economics should not be counted as wholly incremental AI profit.

#### Amazon — proven cloud economics, highest near-term cash absorption among the integrated three

AWS generated **$128.7B of FY2025 revenue and $45.6B of operating income**. Amazon’s PP&E denominator is dominated by a mix of AWS and fulfillment, so AWS-specific installed-base returns are higher than the 12.8% signal. Trainium, Graviton, Nitro, and large customer commitments improve asset utilization and reduce reliance on merchant GPU pricing.

Amazon’s FY2025 capital purchases approached operating cash flow, and trailing free cash flow fell sharply as AI capex accelerated, to roughly negative $42B by Q3 2026. That quarter AWS revenue grew about **39%** to ~$46B (the fastest in nearly five years) with operating income of ~$17.8B and a reported backlog of ~$578B; management called capacity sold out for 2026, largely for 2027 and a chunk of 2028, and said 2027 capex will be 'meaningfully more' than ~$220B. Contracted capacity reduces demand risk but can introduce:

- customer concentration;
- minimum-price commitments that become unattractive if hardware economics improve faster than expected;
- power and delivery penalties;
- a mismatch between five-year contracts and shorter economic hardware lives.

**Judgment:** AWS has proven installed-base economics, but current cash absorption and contract/hardware-life mismatch prevent assuming the new cohort repeats them. The marginal return is unproven until free cash flow and AWS profit grow through the depreciation step-up.

#### Meta — strongest indirect economics, weakest causal proof

Meta generated **$196.2B of advertising revenue and $102.5B of Family of Apps operating income in 2025**. AI can lift ad ranking, recommendation engagement, creative generation, advertiser conversion, moderation, and engineering productivity. These are high-margin benefits on an enormous revenue base: a 2% durable uplift to ad revenue would equal almost $4B before knock-on engagement effects.

The same scale creates a misleading inference. Family of Apps profitability proves Meta can fund AI, not that the next $135B capex cohort earns a high return, and Q3 2026 shows the funding loop tightening: ad revenue $63.1B (+26% total revenue growth) but free cash flow of negative $2.1B, a ~$22B rise in long-term debt year to date, and Meta Superintelligence Labs spending that management says 'will take longer to generate returns than those in our core business'. Diminishing returns in recommendation quality, cannibalization from AI-generated content, and large foundation-model research costs can absorb capital without a discrete revenue line.

Meta also extended the useful life of most servers and network equipment to 5.5 years, reducing 2025 depreciation by **$2.92B** and increasing net income by **$2.59B**, according to its [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/meta-20251231.htm). The accounting change raises current earnings while the technology cadence is accelerating.

**Judgment:** Meta’s franchise can finance the build and may earn a high strategic return, but causal ROIC remains unknowable. Ad auction, conversion, and engagement disclosures, not platform margin alone, must validate the cohort.

#### Oracle — contracted demand does not eliminate financing and residual-value risk

OCI revenue rose from **$6.8B in FY2024 to $10.2B in FY2025 and $18.1B in FY2026**, while FY2026 capex reached **$55.7B** and operating cash flow reached **$32.0B**. FQ1 FY27 (September quarter) OCI revenue reached **$7.4B (+121%)** with RPO of **$664B** and more than $30B of new AI contracts booked, most through prepay or bring-your-own-hardware mechanics. Oracle does not disclose OCI operating profit. It raised substantial debt and equity ($20B of ATM equity completed in the quarter, a further ~$20B stock-and-bond sale filed on 2 November) and expects further external financing for customer capacity; Bloomberg's November report that Microsoft declined to renew an Oracle AI-capacity rental because the older-generation Nvidia chips no longer fit its specifications shows the largest tenant turning off rented vintages, not only delaying new campuses.

Oracle can earn acceptable returns if contracts are take-or-pay, pricing includes financing and power risk, customers remain creditworthy, and the hardware can be redeployed after the initial term. Backlog is not enough: a low-margin, debt-funded contract can be value destructive despite guaranteed revenue.

**Judgment:** Oracle carries the clearest below-WACC equity-return tail even if the contracted asset earns a positive unlevered return. Customer solvency, financing cost, contract repricing, and residual hardware value are all load-bearing.

### Economic depreciation is the hidden swing factor

Accounting useful life and economic useful life are different:

- Amazon shortened the useful life of a subset of servers and networking equipment from six to five years because of faster AI/ML technology development in its [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm).
- Meta extended most server/network lives to 5.5 years.
- Microsoft describes equipment lives of roughly 2–6 years and disclosed that two-thirds of FY2026 Q3 capex was short-lived GPUs and CPUs.

Big Four depreciation and amortization is already running near **$170B annually** and growing 30–40%. The roughly **$1.09T 2025–2026 capex cohort**, at a blended depreciation rate near 13% (about 60% IT equipment at five-to-six-year lives and 40% shells/power at 15–25 years), adds approximately **$140B of annual D&A** as it enters service. Big Four D&A can therefore reach **$260–300B by 2028**. At a 50% incremental margin before the new depreciation, neutralizing the step-up, measured against the ~$110–120B pre-wave 2025 D&A base, requires roughly **$300–360B of incremental AI revenue by 2028**.

Useful-life extensions can shift perhaps $40–60B of annual depreciation to later periods, flattering near-term earnings, but that is smaller than the cohort wave itself. The bear claim becomes decisive only if older accelerators lose utilization and price faster than their accounting lives assume. Mid-2026 market evidence put four-year-old H100 rentals near **$2.29–3.12 per hour** with $12–22K resale values; Amazon shortened some AI-server lives to five years. Through October the evidence ran the other way: Nvidia and neocloud disclosures showed Hopper recontracting at up to 2x, B300 rates up more than 60% since launch, and CoreWeave re-contracting paid-off GPUs, with used H100 servers at $24,400–29,400 per GPU paying back in 12–14 months of billed rent (BuySellRam, 25–26 November). The first top-of-curve cut then arrived in late November (a SpaceX Blackwell spot quote falling from ~$15 to $10–12 per GPU-hour, H100 rates ~19% below the October average in early November, Anthropic returning ~50,000 H200s quoted near $5), so the 'old fleets re-price upward' reading holds for contracted capacity while the uncontracted marginal hour is deflating. Microsoft also extended the estimated life of datacentre and office buildings from 15 to 25 years from fiscal 2027 (reported). Watch rental price, utilization, and revenue per watt rather than treating every life extension as either proof of fraud or proof of durability.

For an illustrative fully deployed **$500B annual AI-hardware cohort**:

| Economic life | Annual straight-line economic depreciation | Difference vs. five years |
|---|---:|---:|
| 5 years | $100B | — |
| 4 years | $125B | +$25B |
| 3 years | $167B | +$67B |

A new architecture does not make the old fleet worthless. Older accelerators can migrate from frontier training to fine-tuning, batch inference, smaller models, or lower service tiers. The relevant variable is **revenue per watt and per occupied rack after migration**, not benchmark leadership. Economic impairment occurs when the rental or internal transfer price falls faster than the decline in operating cost and the asset cannot stay utilized.

The best capex disclosure would therefore be vintage-level:

- installed MW and hardware cost;
- revenue-ready date;
- utilization by workload;
- realized revenue per accelerator-hour;
- power and networking cost;
- economic depreciation and resale value;
- customer concentration and contracted term.

No hyperscaler provides that full set.

### The cloud J-curve is a valid precedent only for the cash-funded tranches

The 2015–2019 cloud build looked overcapitalized before delayed utilization produced extraordinary returns. Two disanalogies limit the comparison:

1. cloud largely migrated existing, budgeted enterprise workloads onto assets with slow functional obsolescence;
2. AI must create or reprice demand while accelerators face rapid generational price-tier migration.

The cloud analogy is strongest for internally funded franchise defense and diversified enterprise cloud, where the same fleet serves multiple workloads. It is weakest for take-or-pay lab capacity and leveraged merchant fleets, where one counterparty and one hardware vintage carry the return. A flattering precedent applied across all four tranches conceals the exact cohort most likely to fail.

## II. Where AI-application revenue comes from

### The de-circularized 2026 demand ledger

Most industry revenue stacks count the same dollar three times: an enterprise pays a lab for API usage, the lab pays a hyperscaler for compute, and the hyperscaler buys accelerators. Only the enterprise dollar is end demand; the other two are transfers and capital formation inside the stack.

| Priced end-demand bucket | Mid-2026 annualized run-rate | Current anchors |
|---|---:|---|
| Consumer/prosumer subscriptions and app spend | **$25–35B** | 50M paid ChatGPT subscribers, mobile in-app purchases, Google One AI, Grok, and Perplexity |
| Coding and agent tools, net of model-lab pass-through | **$8–12B** | Cursor, Copilot, Cognition, Lovable, Replit, and adjacent builders |
| Enterprise API and AI-software attach | **$85–110B** | Frontier APIs, Microsoft AI, Agentforce, Now Assist, Palantir, and vertical tools |
| Government/sovereign services, excluding infrastructure purchases | **$3–6B** | Defense awards, procurement frameworks, and citizen-service deployments |
| Unitemized vertical services, governance/data tooling, and direct end-buyer cloud consumption | **$25–30B** | Top-down allowance for spend not cleanly assigned to the named vendors above |
| **Total priced end demand** | **$150–180B** | More than 100% year-over-year growth from a smaller base |

The component ranges are correlated and should not be summed at every independent high or low; the allowance reconciles the named-vendor build to the $150–180B top-down ledger. The resulting end-demand/capex ratio is only **0.18–0.20x**. Mature cloud economics typically carry capex at roughly 35–45% of revenue, so sustaining $850B of annual capex ultimately requires a **$2.0–2.5T revenue pool** or a structurally lower return hurdle. That is a coverage requirement, not a forecast.

The ledger is a mid-2026 snapshot and Q3 lab and cloud prints sit at or above its top end: Anthropic's Q3 revenue of ~$17.0B annualises near $68B (partly sold through hyperscaler channels, which the ledger counts once), OpenAI tells investors ~$50B for calendar 2026, Azure printed $33.2B in a quarter (+48%), Google Cloud $30.7B (+103%) and AWS ~$46B (+39%). A de-circularised rebuild at Q4 would likely land above $180B annualised, which narrows the 5–6x coverage gap toward the 4–5x area without changing its order of magnitude; the ranges above are held at their mid-2026 values until that rebuild is done. The same Anthropic filing shows growth decelerating (+47% q/q against +144%) as price cuts took ~$0.6B off the quarter, which is the Jevons mechanism below working through a frontier provider's own revenue line.

### Five revenue mechanisms

| Mechanism | Buyer | Pricing unit | Pricing power | Revenue visibility |
|---|---|---|---|---|
| **Broad copilot** | Enterprise or consumer | Seat / month | Moderate; free alternatives cap price | High once seats are contracted; utilization may be low |
| **Agent / workflow execution** | Corporate and government process owner | Action, token, workflow, resolved case, or outcome | High when embedded in a governed system of record | Medium; usage is variable |
| **Creative and builder tools** | Consumer, prosumer, freelancer, agency | Subscription plus credits | Low for hobbyists; high for monetizing power users | Low-to-medium due bursty churn |
| **Vertical embedded AI** | Industry software buyer | Module, transaction, or premium bundle | High where data, liability, or distribution is proprietary | High after deployment; slow sales cycle |
| **Governance and control plane** | Enterprise, regulated buyer, government | Managed endpoint, agent, model, or usage | High because failure cost exceeds license cost | High; becomes mandatory as autonomous scope expands |

Three non-application return pools sit beside this table:

1. model/API and cloud infrastructure revenue;
2. advertising, commerce, and engagement uplift;
3. internal labor and infrastructure savings.

Model/API revenue already embedded in an application price would double-count the same buyer dollar. Advertising uplift and internal savings are distinct return pools, not application revenue. Each channel belongs once in a specific hyperscaler’s P&L bridge.

Falling inference prices reconcile exploding usage with slow revenue capture. Fixed-capability token prices have fallen by orders of magnitude while volume compounds several-fold annually. This is the Jevons mechanism: cheaper compute unlocks a much larger pool of previously uneconomic work. It guarantees neither provider revenue nor ROIC. Flat-rate subscriptions and free tiers pass the gain to users; consumption pricing, advertising, and outcome fees capture it. The sustainability question is therefore not whether demand is real, but whether volume elasticity exceeds price deflation on surfaces that can charge.

### Two demand engines, opposite shapes

| | Corporate/government automation | Consumer/prosumer creation |
|---|---|---|
| Ceiling | Deep: measurable digital work and service budgets | Shallow: household utility/entertainment budgets plus a thin professional tail |
| Speed | Slow: workflow and organization redesign | Fast: viral adoption in weeks |
| Pricing power | At execution, governance, and outcome layers | Weak at chat/generation; stronger only when output earns income |
| Durability | High after integration and audit trails | Low at the mass tier because switching and cancellation are easy |
| 2026 run-rate | **~$90–120B** | **~$40–50B** |
| 2031 direct revenue | **$270–440B including government** | **$85–135B** |

The capex bridge is a race: slow corporate depth must arrive before shallow consumer economics, frontier-lab burn, and credit markets exhaust the financing chain.

## III. Corporate and government process automation

### Current adoption is broad but shallow

Official surveys reject both extremes: enterprise AI is neither a demo-only category nor a fully scaled replacement cycle.

- The [US Census Bureau’s 2026 AI supplement](https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html) found **18% of firms** using AI in a business function and **32% on an employment-weighted basis**. Among adopters, **57% used AI in three or fewer functions**.
- Census data through May 2026 put overall firm use near **17–20%**, versus **37% for firms with at least 250 employees**. Information reached 39.7% and finance/insurance 33.9%.
- [Eurostat](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2) found **20.0% of EU enterprises with 10+ employees** using AI in 2025, versus 55% of large enterprises.
- The [UK Department for Science, Innovation and Technology](https://www.gov.uk/government/publications/ai-adoption-research/ai-adoption-research) found 16% adoption, but only **7% of adopters used agentic AI**. Existing adopters reported 30% of staff using AI on average, while most firms reported productivity improvement without a revenue change.
- The same UK survey found **54% of existing adopters ready to scale**, versus **34% of firms planning adoption** ready to implement.

“Any use” measures access. Capex returns require paid, repeated, production use with enough autonomy to consume tokens and enough value to support price.

### The readiness funnel

The $15T-plus knowledge-work wage pool is not a five-year software TAM. The addressable-now pool is the **externalizable, measurable, digitized** slice of work: BPO at roughly $300B, IT services near $1.5T, customer operations, software development, finance and accounting, procurement, and repeatable back-office workflows. Physical work, relationship judgment, ambiguous management decisions, and processes without observable inputs or outputs do not become vendor revenue merely because a model can discuss them.

| Gate | Mid-2026 state | Likely resolution | Investment read |
|---|---|---|---|
| Workforce/process redesign | 60% report they cannot adapt operations fast enough; agents scale in ≤10% of functions | **~2032+** for the median firm | **Binding** |
| Data/context readiness | Decision rationale, permissions, and exceptions are not machine-readable | Firm-specific; culture-dependent | **Binding for depth** |
| Runtime governance/security | High incident rates; formal safety frameworks are emerging | 2027–2029 in regulated buyers | Resolving |
| Identity and audit plumbing | Agent identity products entered general availability in 2026 | 2027–2028 procurement cycles | Resolving |
| Model capability | Benchmarks have moved from fragile suggestion toward high reliability in bounded tasks | Continuous | No longer the median bottleneck |
| Legal liability | Strict-liability and precedent regimes remain incomplete | 2030+ for external acts | Slow; less binding for internal assistance |
| Government procurement | Long median cycles, partly offset by AI fast lanes | Structurally slow | Caps pace, not direction |

The central asymmetry is temporal: **supply is installed on financing clocks measured in quarters while demand matures on organizational clocks measured in years**. No supplier can capex its way through an enterprise’s unclear decision rights or fragmented data. This is why a task-level productivity result does not automatically become financial return.

Pilot failure statistics describe a power-law distribution, not zero demand. High abandonment can coexist with token growth and rapidly expanding agent revenue because successful deployments scale while the median pilot dies. The same evidence cuts against seller narratives: “accretive AI returns” without disclosed utilization, unit economics, or workflow depth is context theater until the 2028 depreciation test is passed.

### Organizational constraints that determine the 2031 range

| Constraint | Observable anti-signal | Economic effect | Likely 2026–2030 resolution |
|---|---|---|---|
| **Culture and incentives** | Managers rewarded for headcount; employees hide workarounds; errors punished more than experimentation | Pilots stay optional; savings never convert to fewer hours or more output | Slow. Requires role redesign, not a model upgrade |
| **Tribal process knowledge** | “Ask Sarah” is the workflow; exceptions live in email and memory | Context acquisition and verification consume the labor saved | Slow-to-medium. Process mining and documentation help |
| **Data silos** | Customer, product, permissions, and transaction history disagree across systems | Retrieval improves fluency but not truth; write-back becomes dangerous | Medium. Integration is technically solvable but politically owned |
| **Decision rights** | No rule for what an agent may approve, spend, change, or disclose | Human-in-the-loop remains at every step; token volume rises without labor removal | Medium. Policy and audit layers can codify authority |
| **Governance software** | No model inventory, evaluation set, prompt/version log, kill switch, or incident owner | Regulated workflows cannot move from assistive to autonomous | Medium-fast for large firms; slow for SMEs |
| **Liability and regulation** | Output can harm a patient, borrower, employee, citizen, or physical asset | Verification, documentation, and insurance become part of COGS | Slow in high-stakes sectors |
| **Legacy workflow architecture** | Screen scraping, brittle APIs, inconsistent identifiers, batch updates | Agent errors compound across tools; integration costs dominate model cost | Medium; incumbent workflow vendors capture the budget |
| **Measurement** | No baseline cycle time, quality, revenue, or error cost | CFO cannot distinguish real ROI from perceived convenience | Fast technically; hard culturally |
| **Change capacity** | Too many concurrent ERP, cloud, security, and restructuring programs | AI waits for scarce data, security, and operations staff | Persistent portfolio constraint |
| **Workforce redeployment** | Saved minutes do not change staffing, throughput, or service level | Productivity exists but financial ROIC does not | Slow; value appears first as quality/capacity, later as margin |

The UK survey supports the data and governance gates: 71% of non-adopters cited no identified need, 60% limited skills, 29% integration/scale complexity, and 21% data complexity. Large firms were more likely to rate data complexity as a material barrier. The [UK Business Data Survey 2026](https://www.gov.uk/government/statistics/uk-business-data-survey-2026/uk-business-data-survey-2026) found only 17% of AI-using businesses had formal or informal AI policy/guidance, although 56% of large users had a formal written policy.

### Which workflows monetize inside five years

| Workflow class | 2030 readiness | Why | Monetization model |
|---|---|---|---|
| Drafting, summarization, search, meeting and document assistance | High | Reversible output; human review already exists | Low-price seat bundle |
| Coding in greenfield/small repositories, testing, migration, documentation | High | Digital feedback loops; value measurable | Seat plus usage |
| Customer-service triage and resolution | Medium-high | Large volume and clear outcomes; permissions and exceptions remain | Per resolved case / usage |
| Sales research, lead preparation, campaign content | Medium-high | Data already digital; attribution is noisy | Seat, usage, or revenue-linked |
| Finance close, invoice, procurement, HR service workflows | Medium | Structured cores with many policy exceptions | Workflow/action pricing |
| Cybersecurity investigation and remediation | Medium | Machine-speed need supports price; false positives and authority constrain autonomy | Endpoint plus usage/outcome |
| Legal, healthcare, lending, insurance claims | Medium-low | High value but liability, evidence, and audit burdens | Premium vertical pricing with human review |
| Physical operations, field service, manufacturing control | Low-to-medium | Requires sensors, real-time state, safety cases, and hardware integration | Platform plus equipment/usage |
| Executive allocation, hiring/firing, high-value procurement | Low | Ambiguous objective and accountability cannot be delegated cleanly | Decision support, not autonomous outcome fee |

Productivity evidence is task- and context-dependent. The [NBER customer-support study](https://www.nber.org/papers/w31161) found roughly 14% productivity improvement across 5,179 agents, with larger gains for less-experienced workers. The [Harvard/BCG jagged-frontier experiment](https://www.hbs.edu/ris/download.aspx?name=24-013.pdf) found faster, higher-quality work inside the model frontier and worse accuracy outside it. [METR’s early-2025 randomized developer study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) found experienced open-source developers 19% slower on familiar repositories while believing they were faster; its [late-2025 update](https://metr.org/blog/2026-02-24-uplift-update/) pointed toward positive speedups but with selection effects and wide confidence intervals.

The combined read is not an average productivity percentage. AI raises the return to **novice transfer, bounded digital tasks, and measurable feedback**; it can lower productivity where tacit context, review burden, or expert baseline speed dominates.

### Government demand: large budgets, low financial-ROIC comparability

Government demand divides into four pools:

1. **Administrative copilots:** drafting, translation, records search, grants, procurement, tax, benefits, and case management.
2. **Citizen service:** contact centers, forms, eligibility navigation, fraud detection, and scheduling.
3. **Mission systems:** intelligence, defense, cyber, logistics, scientific analysis, and emergency response.
4. **Governance infrastructure:** model inventories, evaluation, audit, security, data lineage, and procurement controls.

The [US GAO](https://www.gao.gov/products/gao-25-107653) found reported AI use cases across 11 selected agencies nearly doubled from **571 in 2023 to 1,110 in 2024**, while generative-AI cases increased ninefold. Another GAO review identified **94 government-wide AI-related requirements** as of July 2025. Demand therefore grows together with compliance overhead.

Government will accept returns that a listed company would reject when the payoff is capability, resilience, intelligence advantage, or service quality. That makes sovereign demand a real capacity buyer but a poor proof of private-sector ROIC. Procurement cycles, accreditation, data classification, and budget appropriations also move revenue several years behind announced programs.

The conservative 2031 government application range is **$20–40B**. Sovereign infrastructure purchases are capex demand, not application end demand: they add supply and may accept sub-commercial returns, but they should not be used as proof of private-sector software ROIC.

### Corporate and government revenue range, 2031

Applying a decelerating adoption path to the current **$90–120B corporate run-rate** supports **$250–400B of corporate AI software, agents, and API revenue by 2031**, plus **$20–40B of government applications**. A wage-pool cross-check, 5% of relevant work automated with 30% vendor capture, lands near $225B, consistent with the low end once new tasks and governance spend are added.

The midpoint is **$355B of corporate/government revenue in 2031**. Organizational redesign is the binding variable. Hardening audit, provenance, and agent-identity rules can shift value toward execution-path incumbents with governed context, but it changes **where** the dollars land faster than **when** they arrive.

## IV. Consumer, prosumer, DIY, and vibe-coded demand

### Adoption is much larger than paid demand

[OpenAI reported](https://openai.com/index/scaling-ai-for-everyone/) more than **900M weekly ChatGPT users and 50M consumer subscribers** in February 2026: a paid conversion near 5–6% before adjusting for account overlap and plan mix. [Eurostat](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251216-3) found 32.7% of EU residents aged 16–74 used generative AI in 2025, mostly for personal use.

Free usage is economically valuable because it:

- creates habit and distribution;
- provides a conversion funnel for work and education;
- seeds prosumer projects;
- generates demand for advertising, commerce, or platform distribution;
- expands token volume and therefore infrastructure utilization.

It is not subscription TAM. Consumer revenue depends on paid conversion, retained usage, and the number of people willing to maintain multiple AI subscriptions.

### The current price ladder reveals willingness to pay

| User | Current market anchor | Buyer economics | Price sensitivity |
|---|---:|---|---|
| Curiosity / occasional consumer | Free or ad-supported | Substitutes are abundant; value is episodic | Very high |
| Regular individual | **$8–20/month** | Comparable to media/productivity subscription; median willingness to pay is below $20 | High |
| Serious creator or developer | ~$39–100/month | Saves several hours or replaces multiple tools | Medium |
| Heavy professional | ~$100–200/month | Tool directly supports income or billable output | Low if utilization is high |
| Small team / production builder | $100–4,000+ credits/month | Spend scales with projects, traffic, and revenue | Low on successful projects; high before product-market proof |
| Enterprise | Seat plus API/usage | Governance, security, support, and context justify premium | Low to price; high to unmeasured utilization and liability |

The ladder is visible in primary pricing:

- ChatGPT added an **$8 Go tier** and began testing ads on Free/Go; Gemini cut its top consumer tier from roughly $250 to $100.
- [Claude](https://claude.com/pricing) offers a $17 annualized/$20 monthly Pro plan, $100+ Max plans, $20 enterprise seats plus API usage, and higher-priced premium team seats.
- [GitHub Copilot](https://github.com/features/copilot/plans) spans free, $10 Pro, $39 Pro+, and $100 Max, then sells additional usage credits.
- [Replit](https://replit.com/blog/pro-plan) cut Core from $25 to $20 while launching a $100 Pro plan and $100–$4,000 pooled credit tiers.
- [Lovable](https://lovable.dev/pricing) offers free building credits, pooled usage rather than per-seat pricing, and credits for building, hosting, and AI features inside deployed apps.

Conversion and retention cap the mass tier:

- paid conversion is currently **5–6%** at OpenAI and only a small minority of payers hold more than one AI subscription;
- one cited distribution of what users would need to be paid to give up AI for a month (willingness-to-accept; willingness-to-pay runs lower) has a **$11.40 median** despite a $124.50 mean, exposing a thin high-value tail;
- AI apps retain roughly **21% at 12 months versus 31% for non-AI apps**, and many users cancel and restart around projects;
- the $100–200 tier is a professional-income segment, not evidence that the median consumer price can rise.

The $20 price is therefore an anchor under pressure, not durable model-layer pricing power. Pricing power reappears only when a tool owns deployment, collaboration, proprietary context, transactions, or a live production workflow.

### Vibe-coded output has a power-law revenue distribution

AI reduces the cost of producing software, websites, designs, video, analysis, and automations. It does not reduce the cost of attention, distribution, trust, customer acquisition, support, compliance, or selecting a useful problem by the same amount.

The tools can grow violently while their users’ output remains poorly monetized. Cursor, Lovable, Replit, and Copilot show real willingness to pay for creation; the missing disclosure is the share of generated projects that deploy, attach a custom domain or payments, retain users, and earn revenue. Uniform silence on those conversion metrics is negative evidence.

Available outcome signals point to a widening power law:

- high-vibe-score GitHub projects were reported as **3.2x more likely to be abandoned** within 18 months;
- security studies find high vulnerability rates in AI-generated code, creating a commercial-life and remediation burden;
- generic generative-AI freelance contract volume rose while per-contract earnings fell, indicating output-price deflation;
- solo-company formation increased while median early revenue fell and the top-decile/median gap widened.

The precise vendor estimates are noisy and several are aggregator-derived. The mechanism is sturdier than any single number: creation supply rises faster than attention, distribution, and trust, so a thin professional tail supports high usage while the median project remains a hobby.

Tool economics leak down the stack as well. Some individual coding subscriptions ran at negative gross margin before usage repricing, while repricing triggered customer backlash and model owners absorbed or displaced independent tools. Cheap intelligence makes the application layer easier to enter and harder to defend; the wrapper’s surplus accrues to the model, compute, deployment, or distribution owner unless the tool controls a production workflow.

My planning distribution for 1,000 consumer/prosumer projects is:

| Outcome by 24 months | Projects | Likely tool-spend behavior |
|---|---:|---|
| Prototype never published | 650 | Free tier or one paid month |
| Published, less than $100 lifetime revenue/value | 230 | $0–20/month; high churn |
| $100–10,000 cumulative revenue or measured savings | 90 | $20–100/month while active |
| $10,000–100,000 | 25 | $100–500/month plus hosting |
| More than $100,000 | 5 | $500–4,000+/month, team, governance, and infrastructure |

This is an explicit scenario, not observed industry data. Its purpose is to prevent a false inference: a tenfold increase in projects does not create a tenfold increase in subscription revenue. Most projects have zero monetization; a small tail pays for most usage.

The rational budget is tied to expected output:

| Project economics | Sustainable AI-tool budget | Buyer behavior |
|---|---:|---|
| Hobby / learning, no revenue | $0–20/month | Substitutes between free tools; cancels after build burst |
| Side project earning/saving $50–500/month | $20–50/month | Pays for convenience; sensitive to hosting and credit overages |
| Micro-SaaS / design practice earning $1,000–10,000/month | $50–300/month | Pays for iteration speed and deployment reliability |
| Agency / high-output operator above $10,000/month | $100–4,000+/month | Buys capacity, collaboration, governance, and support |

Tool vendors should therefore price the funnel in three steps:

1. **Free creation** to maximize projects and find the tail.
2. **Credit-based iteration** to monetize bursty work without forcing a high fixed subscription.
3. **Hosting, inference, payments, distribution, and governance** to participate in projects that become businesses.

Pure generation has weak pricing power. Production runtime has better retention because switching threatens a live application, customer data, and revenue. A builder platform that charges only for prompts subsidizes experimentation and misses the successful tail; a platform that owns deployment can let creation prices fall while revenue per successful project rises.

### 2031 consumer/prosumer range

| Revenue pool | Conservative driver | 2031 revenue |
|---|---|---:|
| General chat/assistant subscriptions | 2.5–3B weekly users × 6–8% blended conversion × $12–15 mass-tier ARPU, plus premium-tier and multi-subscription uplift (strict base multiplication alone gives $22–43B) | **$35–55B** |
| Coding, design, video, and other creation tools | Mass $8–25 tiers plus a thin $100–500 professional tail | **$40–60B** |
| App-store, companion, and miscellaneous monetization | Ads, distribution, and specialist products | **$15–25B** |
| **Consumer + prosumer total after overlap/rounding** | — | **$85–135B** |

This is roughly 2.2–2.7x the mid-2026 run-rate, or 17–22% annual growth, the slowest major AI demand pool because conversion, churn, and price deflation bind together.

Capped consumer revenue does not imply capped compute. Free tiers, ads, and persistent agents can multiply tokens per user by 10–100x. That demand is underwritten mainly by advertising economics, which concentrates sustainable consumer-serving capex in owners with distribution and ad monetization. Merchant capacity cannot infer a durable consumer revenue pool from token volume alone.

## V. Independent demand range

### Direct application and agent revenue, 2031

| Annual vendor revenue | Conservative range | Binding assumptions |
|---|---:|---|
| Corporate software, agents, and APIs | **$250–400B** | 25–35% decelerating growth; depth expands beyond copilots into measured workflows |
| Government applications | **$20–40B** | Procurement and authorization cap pace despite strategic willingness to pay |
| Consumer/prosumer | **$85–135B** | 6–8% paid conversion, $12–15 blended mass ARPU, thin professional tail |
| **Total direct application/agent revenue** | **$355–575B** | Revenue counted once; excludes internal stack transfers |

The **$465B midpoint** rests on observable adoption, price, churn, and deployment constraints rather than top-down wage-pool capture.

### Broader monetization bridge used for capex coverage

The direct table is not the whole hyperscaler return pool. A broader, still de-circularized path adds:

1. cloud/model runtime purchased directly by end enterprises or governments rather than embedded in an application price;
2. advertising and commerce revenue generated from free consumer usage;
3. internal engineering, support, moderation, search, and recommendation savings;
4. non-AI cloud workloads sharing the same power, networking, and shells.

The coverage path is **$150–180B in 2026 → ~$285B in 2027 → ~$450B in 2028 → ~$640B in 2029 → ~$850B in 2030**. The growth rates, roughly 80%, 60%, 45%, then 35%, are demanding but below the current small-base rate. Treat $850B as the **broader monetization bridge the capex case needs**, not as direct application TAM and not as a social-productivity estimate.

### What the ranges do and do not imply

- **Customers retain most value.** Labor savings and new output do not become vendor revenue one-for-one.
- **Cannibalization matters.** AI modules replace some software seats, services, search clicks, design work, and development spend.
- **Volume grows faster than dollars.** Falling unit cost expands tasks while compressing revenue per token.
- **Application winners may not be hyperscalers.** Workflow and vertical vendors can capture revenue while infrastructure owners bear the capital.
- **The $850B bridge is not enough by itself to validate $1.4T of 2028 capex.** Funding durability, margins, depreciation, utilization, and the share captured by asset owners still decide returns.

## VI. Pricing power by layer

### Where price survives model deflation

| Layer | Competitive structure | Price direction | Durable source of pricing power |
|---|---|---|---|
| Accelerator / scarce hardware | Concentrated, supply-constrained | High until capacity catches demand | Performance/watt, software ecosystem, networking, qualification |
| Cloud/model API | Several scaled suppliers plus open models | Down per unit; dollars depend on volume | Capacity, latency, reliability, distribution, data residency |
| General assistant | Low switching cost, free alternatives | Consumer anchor near $20; bundle pressure | Memory, default distribution, ecosystem, trusted identity |
| Specialist creation/build tool | Fragmented, fast feature copying | Entry price down; power tier stable | Workflow depth, deployment, collaboration, proprietary context |
| Enterprise system of record/action | Concentrated incumbent platforms | User-plus-usage and outcome pricing | Data, permissions, audit, write-back, change cost |
| Governance/control plane | Early but structurally required | Premium expands with autonomous scope | Cross-model visibility, policy, evidence, incident control |
| Transaction/distribution | Winner-take-most in successful niches | Share of outcome | Demand aggregation, payments, customer ownership |

The value-layer test points to a barbell:

- qualified infrastructure chokepoints can collect a toll while compute is scarce;
- application wrappers lose price as generation becomes abundant;
- context, governance, workflow execution, and distribution become the durable application-layer tolls.

This does not guarantee returns for every infrastructure owner. A scarce interface or qualified component is a toll; interchangeable financed capacity is a melting asset once scarcity clears. Too many toll roads built ahead of traffic can destroy builder returns while making every application cheaper. Counterpoint's forecast that custom-ASIC HBM demand grows 35-fold from 2024 to 2028, with HBM3E still 56.3% of those 2028 bits, shows how a memory layer can retain volume while becoming more interchangeable [1×: Counterpoint Research] ([[Research/2026-12-31 - 000660 - AI Chip Memory Demand to Surge 35-Fold, Shifting HBM Race to Capacity - news]]).

### Price sensitivity differs by who captures the output

**Consumer:** pays from discretionary income. Free substitutes and low switching costs make demand elastic. Better model quality often increases usage without increasing willingness to pay.

**Prosumer:** pays from expected project income or avoided freelance labor. Demand is bimodal: a non-monetized builder behaves like a consumer; a successful operator behaves like a small enterprise. The same person can move from $20 to $500 per month when a project gains customers.

**Corporate:** the sticker price is small relative to wages, but total cost includes integration, security, evaluation, data work, review, change management, and duplicate software. Enterprises are less price-sensitive to a validated workflow and more sensitive to unused seats and unbounded consumption.

**Government:** contract price can be secondary to mission and sovereignty, but procurement, authorization, audit, and appropriations create extreme time sensitivity. High willingness to pay does not mean fast revenue recognition.

## VII. Capex projection, 2027–2031

### 2026 anchor

The conservative ecosystem anchor is **$850–900B** after netting customer prepays, overlapping lab commitments, lease treatment, and equipment already owned by a hyperscaler. [NVIDIA’s Q1 FY2027 results](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx) remain a hardware cross-check: quarterly Data Center revenue reached **$75.2B**, a $300B annualized rate before AMD, custom ASICs, CPUs, memory, networking, storage, racks, and system margins. By Q3 FY2027 (reported 17 November) Nvidia's revenue was **$115.8B** (Data Center ~$107.6B, a ~$430B annualized rate) with a Q4 guide of $130B, FY2028 growth raised to ~75%, and cloud-industry backlog cited at $2.5T; the same week SemiAnalysis cut its 2030 accelerator capex forecast to $923B (§X). Gartner, as cited by ETNews, forecasts global AI infrastructure investment of $2,397.0 billion in 2027, up about 53% from $1,563.0 billion in 2026 [1×: Gartner via etnews.com companion]; its broader scope is not directly comparable with the ecosystem anchor here. Samsung's reported, unconfirmed target of about ₩580 trillion in 2027 operating profit [1×: etnews.com] likewise assumes that spending and memory prices hold, which would transfer a larger share of infrastructure budgets to memory suppliers ([[Research/2026-12-29 - 000660 - Samsung Reportedly Targets 580 Trillion Won Operating Profit in 2027 - news]]).

### Three constraints triangulate the path

1. **Funding:** Big Four operating cash flow is roughly $600B in 2026 and can reach about $780B by 2028 at 12–15% growth. With distributions reduced, internally fundable capex is approximately **$600–650B annually**. Adding a realistic $200–300B of annual debt, SPV, private-credit, and lab-equity capacity gives the core US financing chain a **$900B–1.0T 2028 ceiling without credit stress**; Chinese and sovereign balance sheets sit outside it. The §XI maximum-drawdown case relaxes exactly this no-stress assumption. A $1.4T global consensus outcome still assumes the credit channel expands for three more years after the crossover, and the crossover is now observed rather than projected (§I): lenders have cut neocloud loan-to-value from 80% to 50–60%, CoreWeave's unsecured bonds yield 15–16% against ~7–7.5% for asset-level secured paper, and five data-centre IPOs were reportedly pulled in October.
2. **Revenue coverage:** The broader monetization bridge rises from $150–180B in 2026 to roughly $450B in 2028 and $850B in 2030. Market tolerance requires capex/end demand to compress from 5–6x toward 2–2.5x. That supports about **$1.0–1.1T in 2027, $1.1–1.2T in 2028, and $1.3–1.5T by 2029–2031** only if demand compounds near the bridge.
3. **Physical delivery:** US datacenter power can expand from roughly 76GW in 2026 to 134GW in 2030, but turbine slots, transformers, and interconnections are constrained; global additions run roughly twice the US pace. At $45–55B per delivered GW, the global physical ceiling is around **$1.5–2.0T annually by 2028–2029**. Power binds the bull case, not the base. CoreWeave had energized only about 29% of 3.5GW contracted power and Nebius roughly 5–6% in the mid-2026 evidence: capital is queuing rather than earning revenue. The Q3 prints added delivery as a binding constraint on the hyperscalers themselves: Microsoft and Alphabet both attributed capex shortfalls to late third-party capacity, Microsoft cancelled the Nscale Loughton campus on a UK grid delay, Norway halted new grid-connection applications, and local ballot measures favoured data-centre restrictions in 40 of 41 cases. Power scarcity is also **locational and temporal, not a single national number** ([[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]): delivered cost turns on the node, the binding transmission constraint, the marginal generator by hour, and market design, so "gigawatts secured" masks wide dispersion in what a megawatt actually earns. The deeper point sharpens the maturity mismatch this note already carries: a nine-figure power project needs years of contracted cash flow, yet some labs' highest willingness-to-pay is concentrated in the next 6–12 months (a 90-day-cancellation deal at ~$5,000/MWh vs a 20-year take-or-pay at ~$271/MWh), so near-term compute scarcity can produce extraordinary prices without financing a durable long-duration asset. Contract duration and firmness, not headline dollar backlog, decide whether the queued capital becomes financeable.

The [US Department of Energy/LBNL](https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers) estimated datacenters at 4.4% of US electricity in 2023 and 6.7–12% by 2028. The [IEA’s 2026 update](https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions) projects global datacenter electricity use to double by 2030 and AI-focused use to triple.

### Tranche model: what corrects and what does not

Nebius illustrates why cancelling a project and changing its financier have different implications for the book. On [Nebius’s Q3 shareholder letter filed with the SEC](https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-2.htm), expected advances plus secured financing cover 75–85% of planned 2027 spending; actual collections and site acceptance would protect near-term hardware demand even if the remainder cost shareholders more to finance. We would move the downside case into the base only when contracted projects slip or shrink across operators and the hyperscalers do not replace those MW themselves; cash collections, accepted capacity and revised customer guides are the tests, not a share-price decline.

| Tranche | Approx. share | Funding | Elasticity to disappointment |
|---|---:|---|---|
| A. Core-franchise defense and internal use | 30–35% | Operating cash flow | Near-zero; cuts last |
| B. Merchant enterprise cloud, excluding labs | ~25% | Mostly operating cash flow | Low-to-moderate; follows enterprise depth |
| C. Lab-serving hyperscaler/neocloud capacity | 25–30% | Debt, SPVs, prepays, vendor finance | **High; counterparty and refinancing dependent** |
| D. Lab/sovereign self-build | 10–15% | Narrative-priced equity or state capital | **Highest; first to freeze when funding reprices** |

The split avoids the most expensive classification error in the semiconductor cycle: treating structural workload growth and cyclical capacity as the same variable. A and B are early deployment backed by existing franchises; C and D carry late-installation financing behavior. A 2028 pause can coexist with rising tokens, inference units, and enterprise adoption.

### Scenarios

| Scenario | 2027 | 2028 | 2029 | 2030 | 2031 | Path logic |
|---|---:|---:|---:|---:|---:|---|
| **Base: digestion, not crash** | $1.00–1.10T | $1.10–1.25T | $1.05–1.20T | $1.20–1.35T | $1.30–1.50T | D&A and financing discipline stop C/D growth; A/B continue; deployment depth supports re-acceleration |
| **Bull: max-leverage race** | $1.20–1.30T | $1.50–1.70T | $1.80–2.00T | $2.00–2.20T | ~$2.0–2.2T | Every tranche races to the financing ceiling (§XI): distributions suspended, platforms lever to 2.0–2.5x, fragile tranches refinanced; power binds before financing; the $5.6–7.0T stack exhausts by 2030–31 |

The base path delivers **$1.30–1.50T in 2031 and $5.5–6.5T cumulative from 2027 through 2031**; the race path spends more in four years than the base does in five and exhausts the stack by 2030–31. The non-consensus feature is the shape: a 2028–2029 growth pause concentrated in merchant and lab-committed capacity, rather than a straight line or a systemic collapse, unless the §XI race defers the pause to the financing ceiling.

AI-hardware revenue can still rise from roughly **$450–500B in 2026 to $650–750B in 2028**, then flatten through 2029 as power and shells absorb a larger share of the envelope and custom ASICs lower cost per unit of compute. Qualification-gated suppliers can retain structurally higher troughs even while contestable capacity corrects.

### What would change the projection

The highest-information window is **hyperscaler calendar-2027 guidance in January–February 2027**. The first sub-20% guide from Microsoft, Alphabet, or Meta confirms digestion on schedule; uniform 30%+ guides move the path toward the max-leverage race case (§XI). A credit-spread shock pulls either scenario roughly one year earlier.

The Q3 2026 prints pre-position that test toward the upper branch. Alphabet says 2027 capex will 'increase significantly' (Street ~$310–360B against $195–205B), Amazon 'meaningfully more' than ~$220B, S&P's Meta base case is above $225B for 2027 and $252B for 2028, and Microsoft's calendar-2026 trim was a delivery delay with spend pushed into H2. Street 2027 totals run from ~$1.0T for the four US hyperscalers (FactSet) to $1.47T for Morgan Stanley's wider ecosystem count, against the base-case $1.00–1.10T ecosystem figure and the race-path $1.20–1.30T. The counter-signal is the increment: Morgan Stanley has the supplier-relevant year-on-year add peaking near $550B in 2027 and falling to ~$169B in 2028, and SemiAnalysis cut 2029 and 2030 accelerator capex by ~40% on slower lab ARR and financing, so the base-case 2028–29 pause survives as a statement about the increment even while 2027 levels run above base. Probability-weighted paths are left unchanged until January guides arrive.

## VIII. The capex-to-profit bridge

### Three hurdles must be cleared

| Hurdle | Current/base-case arithmetic | Why it matters |
|---|---|---|
| **Spot return** | $50–70B attributable operating profit / $1.0–1.2T AI-incremental capital = **5–7% pre-tax** | The invested build is below an 8–10% WACC today |
| **Depreciation** | Big Four D&A **$170B → $260–300B by 2028** | Roughly $300–360B of incremental AI revenue at 50% margin is needed merely to neutralize the P&L step-up |
| **Steady-state coverage** | $850B annual capex / 35–45% capex-to-revenue = **$2.0–2.5T required revenue pool** | Current $150–180B end demand must compound by more than an order of magnitude or annual capex must settle lower |

Historical 13–24% corporate profit-conversion ceilings are not a credible forecast for the marginal cohort. They combine legacy cloud, advertising recovery, cost cuts, and capital not yet in service. The spot estimate is deliberately harsher because it asks what attributable profit exists against AI-incremental capital now.

### How integrated hyperscalers can still clear the hurdle

Direct applications alone, **$355–575B by 2031**, cannot support the whole build. An acceptable blended return requires several channels:

| Return channel | Economic role | Attribution risk |
|---|---|---|
| External cloud/model consumption | Direct utilization and revenue | Price per unit can fall faster than volume expands |
| First-party copilots, agents, and vertical products | Higher-margin application capture | Bundling can hide weak standalone willingness to pay |
| Non-AI cloud sharing the estate | Raises shell, network, and power utilization | Should not be labeled AI revenue |
| Advertising, commerce, search, and recommendation uplift | Monetizes free consumer usage and internal inference | Defense of a legacy pool is not wholly incremental |
| Internal engineering/support savings | Converts compute into avoided labor or faster output | Saved minutes do not become profit without role redesign |
| Sovereign/strategic capacity | Pays for resilience and option value | May rationally accept sub-commercial financial returns |

The most favorable case for Microsoft, Alphabet, Amazon, and Meta is that vertical integration lets one weak layer be subsidized by distribution, internal demand, advertising, and custom silicon, not that every AI project earns a high standalone return. Oracle and neoclouds have fewer offsets and more financing exposure.

The base case is **useful infrastructure with mediocre aggregate asset-owner returns and extreme layer dispersion**. It fails if low paid conversion, shallow enterprise autonomy, rapid API deflation, underutilization, power delay, and shorter economic lives occur together. It strengthens if broad enterprise write-back arrives before capex decelerates and old hardware retains utilization through price-tier migration.

## IX. Capital-cycle interpretation

### Structural demand and cyclical spend can coexist

The semiconductor-cycle discipline separates the economic, capital/inventory, and technology clocks:

| Clock | Current signal | 2026–2030 implication |
|---|---|---|
| **Economic demand** | AI users, tokens, enterprise seats, and cloud backlog rising | Workload volume remains structural |
| **Capital/inventory** | Capex doubles before the 2025 cohort is fully revenue-ready | 2028–2030 utilization and order correction risk rises |
| **Technology** | New accelerator, networking, memory, rack-power, and cooling generations arrive quickly | Old hardware migrates down the price curve; dollar capex can peak while compute units grow |

The likely cycle is a **unit/dollar divergence**, not a collapse in AI use:

- accelerator-hours, tokens, and agent actions continue rising;
- price per unit falls through better chips, quantization, distillation, caching, routing, and competition;
- suppliers and asset owners discover that demand growth does not guarantee revenue growth at the same rate;
- orders correct when installed capacity and contracted power finally catch demand.

The semiconductor bear case should therefore be timed to **utilization, rental pricing, order lead times, customer prepayments, and capex/OCF**, not to slower model improvement or a headline saying “AI adoption is high.”

### Functional overbuild versus financial overbuild

AI infrastructure can be:

- **functionally underbuilt** because demand, power, and strategic urgency remain large;
- **financially overbuilt** because several asset owners construct competing capacity and pass efficiency gains to customers.

Fiber, railroads, electricity, and cloud all created social value beyond the return earned by every builder. AI capex can follow the same pattern. The social and application surplus may accrue to enterprises, consumers, and new software businesses while a marginal datacenter cohort earns below its cost of capital.

The surge-cycle interpretation is tranche-specific rather than binary. Vendor-financed demand loops, the capex/OCF crossover, and narrative-priced equity are late-installation/frenzy signals. Cash-funded franchise defense and consumption-priced enterprise deployments are early deployment signals. Both phases can coexist because different owners and workloads sit on different clocks. The likely turning point is therefore a selective C/D pause, not proof that AI adoption failed.

The second-order bull case begins after that pause. Stranded merchant and lab capacity becomes cheap substrate for application and workflow businesses, as dark fiber did after 2000. The infrastructure builder can lose while the platform it installed increases economy-wide productivity.

### Positioning implications without collapsing the stack

- **Durable through digestion:** qualification-gated silicon, fabrication, HBM, networking, WFE service, and power/thermal bottlenecks where customers cannot rapidly qualify substitutes.
- **Fragile:** leveraged merchant capacity, single-lab exposure, short-duration funding against faster-obsolescing hardware, and sovereign projects whose capital is politically reversible.
- **Potential beneficiaries after digestion:** workflow, governance, distribution, and transaction layers that convert cheaper inference into measured outcomes.
- **Single expectations variable:** the market is under-testing the 2028 race between **$260–300B of Big Four D&A and the $300–360B of incremental AI revenue needed to offset it**.

The outside-view bear case is the repeated history of credit-funded capacity overshooting demand. The disconfirming bull evidence would be fleet utilization above 80%, enterprise workflow depth rising before capex slows, and provider gross profit compounding even as price per token falls.

## X. Leading indicators and falsifiers

### Dated observables

| When | Observable | Interpretation |
|---|---|---|
| Jul 30–Oct 29, 2026 (resolved) | Amazon, Meta, Alphabet and Microsoft capex updates | The $850–900B anchor held: Amazon ~$220B, Alphabet $195–205B, Meta $135–145B (Q4 implied $49–59B), Microsoft trimmed on delayed third-party capacity; exit rate rising into Q4 |
| Q3 2026 (resolved Oct 21–29) | Hyperscaler capex/OCF crossover and net debt issuance | Crossed for Alphabet (FCF −$9.1B), Meta (−$2.1B) and Amazon (TTM −$42.4B); Microsoft still FCF positive; Alphabet and Meta backstops/RVGs $133.4B; funding structure has shifted from strategic cash to credit |
| H2 2026 | Frontier-lab profitability and financing versus commitment stack | Tranche C/D counterparty health: Anthropic IPO priced 19 Nov at $83 (~$81B raised) with $895.4B of commitments, ~24% terminable or conditional; OpenAI ~$50B 2026 revenue, IPO pushed to 2027 |
| H2 2026–2027 | H100/B200 rental pricing and merchant gross IRR | Utilization, residual value, and depreciation validity; sustained merchant IRR above 25% weakens the toll-layer-only return thesis. Oct–Nov: Hopper/B300 rents rose, then the first Blackwell spot cut ($15 to $10–12 per GPU-hour, 24–26 Nov) AWS reserved B200 rate rises to $15.63/hr on 7 January 2027 [web: newsable.asianetnews.com]. |
| Jan–Feb 2027 | **Hyperscaler calendar-2027 capex guides** | Highest-information base/bull branch point |
| 2027 | Neocloud refinancing costs or restructuring | Credit-event trigger before hyperscaler earnings weaken |
| 2027–2028 | Functions per enterprise adopter and agents scaled per function | Whether organizational depth arrives before capex digestion |
| Through 2028 | Big Four D&A versus disclosed AI revenue and savings | The $260–300B D&A / $300–360B revenue race |
| Quarterly | Token growth, provider gross profit, and effective price per task | Whether Jevons volume elasticity produces revenue capture |
| Quarterly | Weighted-average term and cancellation rights of AI power/colo contracts, not just dollar backlog ([[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]) | Whether "gigawatts secured" is financeable long-duration cash flow or short-duration willingness-to-pay; a sustained rise in 10–20-year take-or-pay from creditworthy buyers weakens the maturity-mismatch thesis, while 90-day-cancellation deals confirm it |
| January–March 2027 (added 2026-12-31) | End of Anthropic's initial SpaceXAI periods; FY2026 10-K disclosure of variable compute payments | Either side can cancel SpaceXAI agreements on 90 days' notice; cancellation would pass demand risk to suppliers. Anthropic's final prospectus reports ~$900.9B of obligations, ~$186.2B of them terminable or conditional, plus an estimated $150B–$175B of delivery-dependent payments [web: stockanalysis.com] ([[Research/2026-12-31 - ANT - SEC questioned Anthropics compute deals in all six comment letters before its IPO - news]]). |

### Operating thresholds

| Indicator | Base-case requirement | Bull falsifier of the pause | Correction confirmation |
|---|---|---|---|
| Accelerator utilization | >70% on revenue-ready fleet | >80% despite rapid additions | <60–65% for two quarters |
| Enterprise depth | Median adopter moves beyond three functions | Audited write-back scales before capex slows | “Any use” rises but workflow depth does not |
| Consumer conversion | 6–8% with $12–15 blended ARPU | >10% without subsidy or churn deterioration | ≤5–6% as free/ads dominate |
| Provider price/volume | Gross profit rises despite unit deflation | >30% gross-profit growth through falling prices | Price decline exceeds volume and cost gains |
| Token volume | Remains above ~2x year-over-year while efficiency improves | Machine-to-machine demand sustains several-fold growth | A quarter below ~2x while unit cost keeps falling breaks the demand floor |
| Capex funding | A/B remain cash-funded; C/D growth stops | OCF catches capex without weaker distributions | Credit-funded share rises into weaker demand or A is cut >15% |
| Economic life | Four-to-five-year blended life | Old fleets retain high inference utilization | Three-year life, impairments, or rental-price break |

### Falsification

**The financial base case breaks downward if, by end-2028, Big Four D&A reaches $260–300B while incremental AI revenue and realized savings remain below $180B and fleet utilization falls below 65%.** Backlog, token volume, and user counts would not rescue cohort returns.

**The digestion thesis breaks upward if utilization stays above 80%, enterprise write-back scales across functions, and provider gross profit compounds while effective inference price keeps falling.** That combination would show usage elasticity and workflow capture strong enough to make this cycle structurally different from the credit-funded infrastructure base rate.
- **2026-11-19 reading — the two strongest indicators now point in opposite directions.** Supplier side: Nvidia printed $115.8B for FQ3 FY27, guided $130B, raised FY28 growth to ~75%, and reported cloud-industry backlog of $2.5T (from $2T three months earlier) with Hopper recontracting at up to 2× and B300 rental rates +60% ([[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]]). Independent model: SemiAnalysis cut 2029/2030 accelerator capex 41%/40% ($1.531T → $923B for 2030; ~$1.6T less over 2027–30), naming slower frontier-lab net-new ARR and tighter financing ahead of 5.8 GW of grid/regulatory delays ([[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]). The reconciliation this note should use: the cut is mostly price (wafer area −15%, HBM bits −12%), so it is a falsifier for the pricing-power-by-layer assumptions in §VI more than for unit demand in §VII. Korean memory makers' ₩329T of cash after ₩88T of 9M capex ([[Research/2026-11-19 - 000660 LRCX AMAT KLAC - Samsung SK Hynix 9M Capex 88T Won Cash 329T Won Net Cash 99T - news]]) means supply can keep growing into a softer price path. Falsifier to watch: 2028 neocloud and frontier-lab financing (Nvidia guarantees now conditional on counterparty funding).
- **2026-11-24 reading — financing stress shows up in terms, not volumes.** Lenders cut neocloud LTV from 80% to 50–60% and CoreWeave's unsecured debt trades ~16% while asset-level loans price ~7–7.5% ([[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]]); Nvidia's neocloud commitments fell $36B→$32B with acceptance conditions and its no-default commitments run to $23B through FY2028 ([[Research/2026-11-23 - NVDA CRWV - Shanaka Who Pays First Nvidia Guarantee Loss Waterfall - deep-dive]]); memory makers report no LTA cuts while server OEMs reprice signed contracts 25–45% and buyers trim memory per unit ([[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]). Volumes hold; price, spec and credit terms are where the strain is visible.

## XI. The game-theoretic offset: racing to the financing ceiling

The bearish lens of this note (sub-WACC spot returns, a 5–6x coverage gap, a 2028–29 digestion) carries one structural counterweight strong enough to equalise it. If terminal returns are power-law distributed (per the Executive judgment), the rational strategy for every participant with a seat at the table is to spend to its financing limit: the player that under-invests is close to guaranteed exclusion from the winner set, while the over-investor risks bad-but-survivable returns on a marginal cohort, for franchise owners at least; the deeply negative outcomes concentrate in the leveraged vehicles. No one's expected value is maximized by unilaterally slowing while rivals continue. The equilibrium is capitulation-by-exhaustion rather than capitulation-by-discipline: parties stop when they cannot finance the next cohort, not when spot returns disappoint.

The near-term implication is bullish for capex volume: there may be no meaningful digestion on the 2028 schedule. The financing chain is not yet exhausted: $600–650B of internally fundable capex after distribution cuts, plus $200–300B of annual debt/SPV/prepay/lab-equity capacity before credit stress (Section VII). If every tranche races to that ceiling, 2027–2028 capex prints at or above the base path on game theory alone, without requiring the enterprise-depth arrival the rest of this note treats as the binding gate. Under this reading the bull scenario's spending path needs no demand confirmation, only unwillingness to be the first to blink. The no-stress ceiling is not the limit: the leverage ledger below measures the full-drawdown capacity.

Observables that confirm the race is running: uniform 30%+ calendar-2027 guides despite the capex/OCF crossover; buybacks and dividends cut to fund capex (Meta's Q1 2026 suspension is the prototype, extended in Q3 to a Class C equity currency and an ATM programme, with Oracle running the same playbook through $20B tranches of stock); credit issuance accelerating into flat spot returns; lab commitments expanding faster than lab revenue. The same observables mark the offset's limit: a race run to financing exhaustion defers the correction and sharpens it, because exhaustion-capitulation is an air pocket where discipline-capitulation is a digestion. The bull case for near-term volume and the bear case for eventual cohort returns are the same mechanism observed at different dates.

### The leverage ledger: how much race remains

Converting the race into a capacity question means measuring every debt-like claim (reported debt, finance and operating leases, SPV structures, vendor financing, customer prepays) against the cash flow of the complex. The figures below are order-of-magnitude estimates assembled from the coverage data above, not a filing-by-filing build; the ceilings are calibrated to ratings behavior and the historical tripwires in the next subsection.

| Segment | Debt-like claims (est.) | Cash-flow anchor | Current multiple | Ceiling before credit stress | Capacity drawn |
|---|---|---|---|---|---:|
| Big Four platforms | $400–500B gross incl. leases; ~$100–200B net of cash | ~$700–750B EBITDA (on ~$600B OCF) | ~0.6x gross / 0–0.3x net | 2.0–2.5x net for A/AA franchise cash flows | **~5–15% net** |
| Oracle | ~$110–130B and rising | ~$30–35B EBITDA | ~3.5x | ~4.5x (IG cusp) | **~75–85%** |
| Neoclouds | ~$60–100B, largely asset-backed/prepay-secured | CoreWeave interest already 25.8% of revenue | n/m: negative levered FCF | Interest ~20–25% of revenue is the historical break line | **~90–100%** |
| Labs / sovereign | ~$1.4T of commitments vs $25–30B revenue (OpenAI, mid-2026; ~$50B 2026 guide since); Anthropic $895.4B vs ~$68B run-rate | Equity and state capital, not debt service | n/m | No historical builder survived commitments at ~50x revenue | **Undefinable; narrative-priced** |
| **Complex blended** | **~$0.8–1.1T** (listed segments plus ~$200–350B of complex-level SPV/vendor-finance/prepay structures) | **~$800–850B EBITDA** | **~1.0–1.3x** | **~3–4x historical terminal tolerance** | **~30–35%** |

The distribution is the finding, not the blended number: roughly two-thirds of the complex's unused leverage capacity sits on the four platform balance sheets, the owners of tranches A/B, the parties least likely to blink. The fragile tranches are already at or beyond their ceilings; the strong tranches have barely started drawing theirs. The blended row is a scale gauge against history, not a claim of fungibility: no entity here cross-guarantees another.

### Historical leverage ceilings

| Boom | Financing form | Peak intensity | Terminal tripwire | Resolution |
|---|---|---|---|---|
| UK canals, 1790s | Equity only | ~⅓ of projects never paid a dividend | Equity repricing; no credit chain | Slow fade; assets ran for a century |
| UK railway mania, 1840s | Partly-paid shares (contingent capital calls) | ~5–7% of GDP invested at the 1847 peak | Capital calls forced holder liquidation | 1847 crisis; the network kept operating |
| US railroads, 1880s–93 | Bonds | Fixed charges exceeded earnings for ~⅓ of mileage | Interest coverage <1x at the marginal road | ~30% of mileage in receivership; Morganization: assets migrated to strong balance sheets, fixed charges cut |
| Electric utilities, 1920s | Holding-company pyramids | ~8–10x effective leverage at apex layers | Refinancing of stacked, hidden debt | 1932 Insull collapse; PUHCA forced simplification |
| Telecom, 1996–2002 | ~$1.6T of debt and equity raised | Sector ~25–30% of the high-yield market; capex >100% of OCF for ~3 years | Marginal builders' interest >20–25% of revenue | ~35% cumulative HY default; capex −50–60%; traffic never stopped growing |
| Shale, 2010s | High-yield debt + serial equity | 2.5–4x debt/EBITDA with negative FCF for a decade | Equity window closed 2015–16 | ~$175B+ of debt through bankruptcy; discipline only at exhaustion |

Three tripwires generalize across the set: **(1)** the marginal builder's interest bill crossing ~20–25% of revenue; **(2)** the boom's paper saturating the credit market that funds it (telecom reached ~25–30% of high-yield in 2000); **(3)** the complex spending >100% of operating cash flow for two-to-three consecutive years. AI's mid-2026 position against them: tripwire 1 is already breached at the neoclouds (25.8%); tripwire 2 is approaching: $200–300B of annual AI-complex issuance would be 15–20%+ of investment-grade supply by 2028, before counting private credit; tripwire 3's clock started with the Q3 2026 capex/OCF crossover (Alphabet, Meta and Amazon free cash flow all negative in or by the quarter), and two-to-three years lands on 2028–2029, the same date the depreciation wave and the digestion base case already occupy. Scale check: $850–900B is ~0.8% of gross world product and ~3% of US GDP; a $2T run-rate by 2030 approaches railway-mania intensity (5–7% of UK GDP in 1847) relative to the host economy.

### Max-leverage bull path to 2035

If the race runs to full drawdown (distributions suspended, platforms levered to 2.0–2.5x against ~$1.1T of 2030 EBITDA, fragile tranches refinanced to their ceilings, lab and sovereign equity staying open), the fundable stack for 2027–2030 is approximately:

| Funding source, cumulative 2027–2030 | Capacity |
|---|---:|
| Retained operating cash flow (full suspension, incl. Oracle; before non-AI maintenance capex) | ~$3.0–3.4T |
| Platform net issuance to 2.0–2.5x | ~$1.8–2.3T |
| Oracle + neocloud secured/ABS/prepay structures (net of prepays already in OCF) | ~$0.3–0.5T |
| Lab + sovereign equity | ~$0.5–0.8T |
| **Total fundable** | **~$5.6–7.0T** |

That stack finances an annual path of roughly **$1.2–1.3T (2027) → $1.5–1.7T (2028) → $1.8–2.0T (2029) → $2.0–2.2T (2030)**, carried as the §VII bull scenario, at which point the physical delivery ceiling ($1.5–2.0T annually by 2028–29, drifting higher as contracted power delivers) binds before the financial one and the stack is effectively exhausted. Three implications. First, the $1.4T consensus 2028 figure that the demand ledger cannot justify is comfortably financeable: financing cannot falsify the bull case before 2029; only demand, or a tranche-C/D tripwire, can. Second, the path ends power-bound (~$2.0–2.2T by 2030) with the platforms exiting at 2.0–2.5x net leverage and interest near 10–12% of EBITDA and ~5% of revenue: the platforms never hit the historical tripwires; the binding constraints are the fragile tranches and the credit market's absorption capacity. Third, the exit asymmetry: if organizational depth has arrived by the ceiling, the leverage amortizes into the deployment phase; if it has not, the correction lands on a complex at 85–100% of capacity, telecom-shaped rather than digestion-shaped, and, per every precedent from Morganization to MCI, the stranded assets migrate at cents on the dollar to the strongest owners. Historically the consolidation, not the construction, is where the returns were made.

Extending the clock to 2035 dates the maximum-leverage point and the shape beyond it. The stack draws down through 2030; the final borrowing completes in **2031**, with platforms at the 2.0–2.5x ceiling and interest near 10–12% of EBITDA. Beyond the ceiling the constraint inverts (no net new borrowing, capex capped at internal funding) and leverage deflates passively at ~0.2–0.3x per year on ~12% EBITDA growth, or through forced cuts if demand lagged:

| Race path | AI capex | Platform net leverage vs 2.0–2.5x ceiling | Financing state |
|---|---:|---:|---|
| 2027 | $1.20–1.30T | ~0.4–0.6x (≈20% drawn) | Distributions suspended; issuance begins |
| 2028 | $1.50–1.70T | ~0.9–1.0x (≈40%) | Above the $1.4T consensus; AI paper 15–20%+ of IG supply |
| 2029 | $1.80–2.00T | ~1.4–1.5x (≈60%) | Credit-market appetite becomes the swing variable |
| 2030 | $2.00–2.20T | ~1.9–2.0x (≈85%) | Power-bound; stack near exhaustion |
| **2031: maximum leverage** | ~$2.0–2.2T | **~2.0–2.5x (fully drawn)** | Final draw completes; capex capped at internal funding |
| 2032–33 | $1.4–1.9T | ~1.8–2.1x, deflating | Plateau-to-cut: EBITDA growth deleverages if demand arrived; forced cuts if it has not |
| 2034–35 | $1.9–2.6T | ~1.5–1.7x | Headroom reopens; a second borrowing leg becomes possible |

Base-path comparison: digestion's organic re-acceleration compounds from the §VII base 2031 exit ($1.30–1.50T) at ~8–12% to roughly **$1.8–2.2T by 2035**, so the two scenarios converge in the low-$2T range mid-decade. The race pulls ~$3T of spending forward into 2027–2031 (cumulative 2027–2035 ≈ $15–17T vs ≈ $12.5–14T base) and pays for it with a harder 2031–33; the base defers it and pays with the 2028–29 pause. Date and depth differ; the destination does not, by construction, since both paths share the same terminal demand.
**Benchmark rate tightening into 2027 (added 2027-01-02):** US 10-year Treasury yields closing 2026 at 5.2% with 10Y TIPS real yields near 3%, record $220B January Treasury issuance ([1×: Bloomberg]), and >=2 more 25bp Fed hikes priced by mid-2027 ([web: arcamax.com]) tighten the financing ceiling on externally funded AI infrastructure builds and raise the hurdle rate on long-duration AI capex returns ([[Research/2027-01-02 - NBIS BTC ANT NET - US Treasury Benchmark Ends the Year at Highest Level Since 1999 - news]]).

## Addendum — 2026-08-12: Financing platforms, siting friction, and announced-MW conversion

Dated overlay on §§VII / X / XI. Log already cites the source notes; this section merges them into the framework (Tier A; snapshot `[[_Archive/Snapshots/Sustainability of AI Capex (pre-sync sync-2026-08-12-213539)]]`).

### What changed in the evidence set (Aug 10–12)

1. **Third-party compute financing institutionalized.** Nvidia’s MOUs with Apollo / BlackRock / Blackstone / Brookfield / Goldman / KKR target **>$500B** of third-party capital for AI infrastructure, with Nvidia optionally backstopping up to **25% (~$125B)** residual-value financing ([[Research/2026-08-12 - NVDA - Nvidia 500B AI Infrastructure Financing Platforms - news]]; Stratechery residual-value / 1873 framing in [[Research/2026-08-12 - NVDA - Risky Business Stratechery AI Financing - news]]). This is the §XI “fragile tranche / off-balance-sheet wave” mechanism named at platform scale: socializing refinancing/residual risk into pension/insurance AUM rather than hyperscaler IG alone.
    - *2026-08-15 Temple 8 inversion* ([[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]): GPUs fail the toll-road / energy / CRE underwriting triad: useful life debated, residual value untested in a downcycle, cash-flow counterparties mostly unprofitable. The $500B is a design target, not a committed fund and not NVDA revenue; even full execution covers less than one year of ~$570B 2026 AI debt / ~$850B DC capex [1×: Temple 8]. Self-interest qualifier: the vendor promoting residual-value durability is the vendor whose ASP depends on lenders believing it.
    - *2026-08-15 TSPA fifth tranche* ([[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]): Foxconn–Quanta–Wistron–Wiwynn working capital + Taiwan bank group concentration sits below the factory SPV. Consignment vs ODM-owned GPU is the swing: an already-allocated GPU can miss a shipped-rack quarter if bank caps bind. Challenges treating announced-MW / reserved-CoWoS as delivered capacity.
2. **Sovereign / infra-GP ownership of purpose-built DCs.** Theseus Infrastructure (Anthropic × Macquarie Asset Management × GIC): Macquarie funds + GIC own the platform and fund majority equity; Anthropic anchors under long-term leases (US-first; Anthropic covers consumer electricity-price increases). No MW/capex disclosed ([[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]).
3. **Announced-MW conversion risk ≠ demand destruction.** AWS withdrew a ≤**500MW** / 2.5M sq ft Calvert County (MD) campus adjacent to Calvert Cliffs after a local political flip and an Aug 18 moratorium hearing; QTS’s ~$30B Digital Gateway was abandoned in July; Data Center Watch cites **75 projects / >$130B** delayed/canceled in 1Q26 partly from opposition ([1×: Data Center Watch via [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]]). Primary source attributes AWS’s move to development timelines / deliverability: **siting and politics, not CapEx cooling**. Dollars can still rise while announced-MW pipelines slip toward permissive / behind-the-meter / self-supply sites.
4. **Hyperscaler dollar demand still rising into a sell-the-guide regime.** Alphabet lifted 2026 capex to **$195–205B** (from $180–190B) with Q2 capex $44.9B (+100% YoY) and Cloud +82%; the stock sold ~7% on the print ([[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]). Order-book bullish for the silicon/memory/networking complex; multiple risk is now the default market response to the same headlines.
5. **1873 analogy sharpens financing-as-margin-defense.** Stratechery maps hyperscaler debt acceleration ($194B YTD by Jul 7 vs $108B all of 2025; interest cover <2x from ~5x) and Nvidia’s residual-value puts onto a Jay Cooke / Northern Pacific financing-overbuild template: financing innovation can be **margin defense and risk socialization**, not independent demand proof.

### Framework implications (no scenario rewrite)

| Framework hook | Read after this evidence | What would falsify the read |
|---|---|---|
| §VII physical-delivery / power | Siting/politics joins interconnect + turbine lead times as a **binding conversion filter** on announced MW. Track delivered MW and weighted-avg contract term/cancellation rights, not press-release MW. | Hyperscalers convert nuclear-adjacent / contested sites on schedule despite moratoria; announced→energized lag compresses. |
| §VII / §XI funding stack | Vendor platforms + sovereign/infra-GP SPVs are live **non-IG** capacity in the ~$5.6–7.0T fundable stack, and they pull residual-value / lease risk back onto the silicon vendor and into safety-seeking AUM. | First closed platform tickets remain tiny vs $500B headline, or residual-value puts are never drawn / marked. |
| §X observables | Add: (a) first disclosed closed ticket size under Nvidia’s platforms; (b) county/state moratorium count and MW stranded in hearing queues; (c) share of new MW behind-the-meter / self-supply vs grid-interconnect; (d) sell-the-guide persistence on further hyperscaler raises. | Capex guides cut and financing platforms stall and MW conversion accelerates: classic digestion, not delayed-MW. |
| Positioning without collapsing the stack | Separate **order-book** (still up: Alphabet, Theseus, Nvidia platforms) from **multiple / credit** (sell-the-guide + cover compression + residual-value socialization). Delayed MW is bearish for near-term GPU/networking units only if CapEx dollars also roll over; so far the evidence is rotation, not cancellation of intent. | CapEx guides roll over in dollars (not just MW slips) into 2H26/2027. |

### Executive-judgment touch (unchanged direction)

The note’s core split (structural demand vs cyclical spend; functional vs financial overbuild) is **reinforced, not rewritten**. New information thickens the §XI race-to-the-financing-ceiling path (named $500B platforms + Theseus) while adding a physical/political conversion haircut to announced MW (Calvert / QTS / DC Watch). Probability-weighted 2031 / cumulative paths in §VII are left intact pending a closed-platform ticket or a dollar CapEx guide cut.


## Related research
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: deal-level mechanism-design companion: six financing templates (corporate / site-SPV+RVG / GPU-DDTL / prepay / vendor-support / infra-wrap) + shell-ABS (T7) + 8-axis permutation grid; the §XI leverage ledger here is its macro companion

- [[Research/2026-07-12 - Enterprise AI Adoption - Gating Factors Critique, 2030 Trajectory, Winners-Losers - synthesis]]
- [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]]
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]: nodal/LMP power-market framework; the "demand is now (6–12mo WTP) vs multi-year plant underwriting" maturity mismatch sharpens the funding-duration logic (§VII physical delivery, §I funding crossover); track contract term / cancellation rights, not just dollar backlog
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]

- [[Research/2026-10-12 - Macro - Shanaka Geopolitics Monthly Issue 01 - deep-dive]] — Shanaka Issue 01 geo/tariff/diesel policy contests — soft AI CapEx external-shock adjacency (capital availability / trade friction)
- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]] — Broadcom CEO capital-availability constraint + Tencent $5B AI CapEx debt — financing-ceiling colour
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — CSP server-DRAM reallocation + ABF price spiral — BOM/capex intensity into 2027
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]] — PhotonCap: four Apple careers postings (Silicon Photonics EPM, Data Center SoC) staff a product-grade programme for package-level SiPh / optical I/O on Apple's own DC SoC, read as scale-up; FY26 capex $9.0B (−~30%); no supplier, chip or date named; first Baltra generation probably electrical.
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]] — Meta Q3: capex $135–145B implies Q4 $49–59B; FCF −$2.1B; Class C share for capital raising.
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]] — Microsoft FQ1 FY27: Azure $33.2B +48%, capex $45.2B below plan on delayed third-party capacity, bookings −12%, RPO flat.
- [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]] — Alphabet Q3: Cloud +103%, backlog $561B, FCF −$9.1B, TPU systems bypass the capex line, 2027 capex 'increase significantly'.
- [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]] — debt share of hyperscaler capex 9% to 32%; ~$600B 2026–28 Big Four shortfall against the §VII external-capacity allowance.
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — suppliers are paid on the increment: ~$550B add in 2027, ~$169B in 2028.
- [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]] — $133.4B of backstops and RVGs; risk transfer, not risk removal.
- [[Research/2026-11-02 - META NVDA NBIS 000660 SPCX - SP Turns Meta AA- Outlook Negative 2027 Capex Above 225B Compute Resale Channel - news]] — S&P base case Meta 2027 capex above $225B, outlook negative.
- [[Research/2026-11-02 - SPCX NVDA NBIS AVGO - Anthropic Amended S-1 Q3 17B Revenue 895B Commitments - news]] — Anthropic commitments $895.4B, ~24% terminable or conditional; Q3 growth slowing, price cuts ~$0.6B.
- [[Research/2026-11-10 - NBIS NVDA CRWV - CoreWeave Q3 Beat Raise 1p1B Quarterly Interest Bill Debt 47B - earnings]] — CoreWeave Q3: prepay plus IG-secured DDTL funding stack, debt $47B, Q4 interest ~1.4x adjusted operating income.
- [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]] — first top-of-curve Blackwell spot cut; scarcity premium fading, contracted rates intact.
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]] — P Equity 'Industry Chatter' roundup (17 Dec; second-hand, unverified): BofA Cloud/AI capex +56% to $1.62T (2027E) and +9% to $1.78T (2028E), below its stated consensus; Piper Sandler 2028 capex ~+40% y/y; UBS hyperscaler capex $1,743.0B (2027E)

## Primary-source register

### Company financials and capex

- [Alphabet FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000018/goog-20251231.htm) and [Q4 2025 earnings call](https://abc.xyz/investor/events/event-details/2026/2025-Q4-Earnings-Call-2026-Dr_C033hS6/default.aspx)
- [Microsoft FY2025 annual report](https://www.microsoft.com/investor/reports/ar25/index.html) and [FY2026 Q3 earnings call](https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3)
- [Amazon FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm), [Q4 2025 release](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/), and [Q1 2026 release](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-First-Quarter-Results/default.aspx)
- [Meta FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/meta-20251231.htm), [Q4/FY2025 release](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/), and [Q1 2026 release](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-First-Quarter-2026-Results/)
- [Oracle FY2026 10-K](https://www.sec.gov/Archives/edgar/data/1341439/000119312526277521/orcl-20260531.htm) and [FY2026 results](https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Record-Q4-and-FY-2026-Results-Driven-by-Cloud-Infrastructure--Cloud-Applications/)
- [NVIDIA Q1 FY2027 results](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx)
- [Anthropic S-1/A (2 November 2026)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm)

### Adoption, readiness, governance, and productivity

- [US Census — Microstructure of AI Diffusion](https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html)
- [US Census — Large Firms With at Least 20 Employees Biggest AI Users](https://www.census.gov/library/stories/2026/05/ai-use-businesses.html)
- [Eurostat — 20% of EU enterprises use AI](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2)
- [UK DSIT — AI Adoption Research](https://www.gov.uk/government/publications/ai-adoption-research/ai-adoption-research)
- [UK Business Data Survey 2026](https://www.gov.uk/government/statistics/uk-business-data-survey-2026/uk-business-data-survey-2026)
- [US GAO — Generative AI Use and Management at Federal Agencies](https://www.gao.gov/products/gao-25-107653)
- [NIST AI Risk Management Framework and Generative AI Profile](https://www.nist.gov/itl/ai-risk-management-framework)
- [NBER — Generative AI at Work](https://www.nber.org/papers/w31161)
- [Harvard Business School — Navigating the Jagged Technological Frontier](https://www.hbs.edu/ris/download.aspx?name=24-013.pdf)
- [METR — Early-2025 developer productivity RCT](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) and [late-2025 update](https://metr.org/blog/2026-02-24-uplift-update/)

### User scale and pricing

- [OpenAI — Next phase of enterprise AI](https://openai.com/index/next-phase-of-enterprise-ai/)
- [OpenAI — Scaling AI for everyone](https://openai.com/index/scaling-ai-for-everyone/)
- [Claude pricing](https://claude.com/pricing)
- [GitHub Copilot pricing](https://github.com/features/copilot/plans)
- [Replit Pro/Core pricing change](https://replit.com/blog/pro-plan)
- [Lovable credit and workspace pricing](https://lovable.dev/pricing)

### Power and physical capacity

- [US DOE/LBNL — 2024 US Data Center Energy Usage Report release](https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers)
- [IEA — Energy and AI](https://www.iea.org/reports/energy-and-ai/)
- [IEA — 2026 datacenter electricity and bottleneck update](https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions)

- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: $500B MOU as GPU-as-financeable-asset inversion
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM WC / Taiwan bank concentration as delivery choke

- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: $500B third-party capital mixed reviews (cycle extension vs depreciating-GPU residual)

- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: CRWV $9.4B Q2 / $35–39B FY capex vs $626M net loss; A100-into-2029 residual print

## Log

### 2026-07-28
- Created: independent AI-capex sustainability model — historical capex/return proxies, 2030 application TAM, organizational-readiness funnel, pricing segmentation, and 2026–2030 hyperscaler/hardware capex scenarios.

### 2026-07-29
- Manual merge: incorporated the conservative capex, ROIC, and demand case from Sustainability of AI Capex — $850–900B 2026 capex vs $150–180B end demand, 5–7% spot pre-tax ROIC, 2028–29 tranche-selective digestion, and lower 2031 direct-demand ranges; mental-model analysis moved into the body and vault references reduced.
- Manual edit: added spot-vs-terminal ROIC clarification to Executive judgment (5–7% is backward-looking; terminal returns power-law with capital-weighted mean above WACC) and new §XI game-theoretic offset (all players race to the financing ceiling before any blinks) — bull-case counterweight implying digestion may defer until financing exhaustion.
- Manual edit: extended §XI with leverage-capacity scenario analysis — complex at ~30–35% of historical terminal leverage (platforms ~10–20%, Oracle ~75–85%, neoclouds ~90–100%); three boom tripwires (interest/revenue, credit-market saturation, capex>OCF 2–3yrs) vs canal/railway/utilities/telecom/shale; max-drawdown stack ~$5.5–6.7T funding $2.0–2.2T by 2030 — financing cannot falsify the bull before 2029.
- Manual edit: replaced §VII bull scenario (power-bound boom) with the §XI max-leverage race path ($1.5–1.7T 2028 → $2.0–2.2T 2030); probability-weighted 2031 now $1.4–1.5T, cumulative 2027–31 $6.0–6.5T. Website essay scenario table now presents base + max-leverage bull only (bear row removed from essay; retained here).
- Manual edit: stripped the bear scenario from the note per user direction — §VII row deleted, probability labels dropped (base + max-leverage race presented as the two paths), branch-point and threshold-table labels updated (Bear confirmation → Correction confirmation). Downside falsifiers in §X retained; argument-level bear-case discussions (Alphabet, depreciation, outside view) untouched.
- Manual edit: consistency pass across note + website essay — race-path funding reconciled (retained OCF $3.0–3.4T full-suspension, stack $5.5–6.7T → $5.5–7.0T so the path no longer outruns its stack); complex-level SPV/vendor/prepay claims (~$200–350B) itemized in the leverage ledger; no-stress ceiling vs race-case bridge added in §VII; D&A neutralization arithmetic anchored to the ~$110–120B pre-wave 2025 base.
- Manual edit: extended §XI race scenario to 2035 in note + essay — maximum-leverage point dated to 2031 (2.0–2.5x fully drawn), 2032–33 plateau-to-cut at $1.4–1.9T as leverage deflates ~0.2–0.3x/yr, 2034–35 headroom reopens ($1.9–2.6T); base and race converge in the low-$2T range by 2035 (~$15–17T vs ~$12.5–14T cumulative 2027–35).
- Addressed audit findings: applied Tier-1 fixes from [[_Archive/Docs/2026-07-29 - Sustainability of AI Capex - Audit Report]] to essay + note — profit-proxy relabel, invested-through-2026 wording, Meta paused (not suspended), crossover as projection, WTP→WTA, platform leverage on net basis (~5–15% drawn), stack total $5.6–7.0T with prepay/maintenance qualifiers, global power scope, world+US GDP framing, METR update, tranche C+D reconciliation, composition/convergence caveats, essay Sources footer; note subs-row drivers annotated. Rejected: range-pairing and Alphabet-staleness findings (methodology inconsistent/misread); bear scenario stays removed per user direction.

### 2026-08-06 (/sync)
- [[Research/2026-08-05 - AI Data Center Power Markets and Electricity Pricing - deep-dive]]: power-markets deep-dive supports and sharpens the funding-duration logic — added nodal+temporal scarcity + the 6–12mo-WTP-vs-multi-year-underwriting maturity mismatch to §VII physical-delivery, and a §X observable (weighted-avg AI power/colo contract term + cancellation rights, not dollar backlog; a rise in creditworthy 10–20yr take-or-pay weakens the mismatch). Tier A (snapshot). Executive judgment unchanged. Snapshot: [[_Archive/Snapshots/Sustainability of AI Capex (pre-sync 2026-08-06-184125)]]

### 2026-08-12
- [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]: AWS Calvert 500MW withdrawal = siting/politics friction (moratorium risk), not demand destruction — raises announced-MW conversion risk while CapEx dollars rotate to permissive/self-supply sites.
- [[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]: Theseus (Anthropic×Macquarie×GIC) shows sovereign/infra-GP capital owning purpose-built DCs under long-term leases — extends off-balance-sheet financing wave alongside NVDA $500B platforms.
- [[Research/2026-08-12 - NVDA - Risky Business Stratechery AI Financing - news]]: Stratechery maps vendor/infra financing + residual-value backstops onto 1873-style overbuild risk — financing innovation is margin defense as much as demand proof.
- [[Research/2026-08-12 - NVDA - Nvidia 500B AI Infrastructure Financing Platforms - news]]: Nvidia >$500B third-party financing platforms institutionalize GPU/infra funding outside hyperscaler IG debt alone.
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]: Alphabet 2026 capex $195–205B + sell-the-guide — order-book up, multiple risk default.

### 2026-08-13
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon lifts 2026 capex to ~$220B (from ~$200B), citing memory costs; AWS backlog $496B, constrained through 2027 into 2028 — complements Alphabet $195–205B; sell-the-guide overlay.
- [[Research/2026-08-13 - Datacenter Capacity Cancellation Myth - deep-dive]]: SemiAnalysis YE26 NA hyperscaler self-build moved ~1% vs media "half canceled" — announcement-layer overcount, not demand destruction; supports the structural-demand vs cyclical-spend split.
- [[Research/2026-08-13 - BE VRT - US Grid Constraints 40GW BTM Datacenter 2028 - deep-dive]]: accredited grid headroom turns negative 2027; BTM forced for >half of new US DCs from 2028 — physical conversion constraint, not a capex-dollar cut.
- [[Research/2026-08-13 - NBIS CRWV - Economics of a Neocloud Unit Model - deep-dive]]: $11.6/hr neocloud payback is a shortage-vintage retail outlier; Rubin 2× capex keeps the renter below the layer owner.

### 2026-08-14
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]: $500B platforms are uncommitted MOUs; residual-value / first-loss is the credit variable — financing innovation ≠ funded WACC cut.
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]: tape prices FCF burn; source prices contracted-rate catch-up — race-to-ceiling intact, L3/L4 rent hypothesized.
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]: 90-day CSA underwrites less power-project debt than 20-yr take-or-pay — duration mismatch live.

- [[Research/2026-08-14 - SPCX NVDA - xAI 10GW 2027 Compute Target - news]]: Musk $30–50/W → $300–500B at 10GW by end-2027 — revenue claim, not a CSA/duration print; does not close the capex-to-profit bridge.
### 2026-08-22
- [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]]: $100M/MW vs sub-$30M/MW auction is a reallocation inside lab-serving capacity, not a coverage-gap close and not a digestion print.

### 2026-08-27
- [[Research/2026-08-27 - NVDA - Q2 FY27 Earnings Vera Rubin Production - earnings]]: NVDA Q3 $108B ±2% ex-China DC; >$500B financing platforms still subject to definitive agreements.
- [[Research/2026-08-27 - NVDA NBIS - Nscale 45B Vera Rubin Anthropic - news]]: $45B / 460 MW Anthropic-Nscale is a 2027 Rubin offtake, not 2026 energized MW.
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: memory becoming 68% of CSP capex is a BOM inversion that forces either more capex or less memory per system.

### 2026-10-13
- [[Research/2026-10-12 - Macro - Shanaka Geopolitics Monthly Issue 01 - deep-dive]]: Shanaka Issue 01 geo/tariff/diesel policy contests — soft AI CapEx external-shock adjacency (capital availability / trade friction)
- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]]: Broadcom CEO capital-availability constraint + Tencent $5B AI CapEx debt — financing-ceiling colour
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: CSP server-DRAM reallocation + ABF price spiral — BOM/capex intensity into 2027

### 2026-10-18
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: MS increment math (2028 +12%) dates the second-derivative peak to 2027 — bears on §VII projection and §X falsifiers; financing-above-FCF is MS's swing variable (§XI).
- [[Research/2026-10-17 - NVDA NBIS 000660 - Microsoft Maia 300 Google Route Margin Shift Not Spend Cut - news]]: in-housing lowers cost per token without lowering capex — capex-to-profit bridge (§VIII) shifts margin from Nvidia to hyperscalers.

### 2026-10-19
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]]: Gartner ~$8.5T revenue need through 2030 vs ~$3.6T reaching data centres (>$4T write-down risk to 2032); CoreWeave ~15% unsecured yield and the Firmus/Nscale private-public gaps → the §XI financing ceiling is binding through credit cost before demand.
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]: AI-lab first-loss compute debt repriced 8.5% → 10%+ in four months — the marginal cost of AI compute capital is rising, consistent with §XI racing to the financing ceiling.

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: neocloud convert trading hearsay as a credit-channel sentiment datapoint (Industry #5 / #18).
- [[Research/2026-10-18 - META AAPL - Semi Doped From the Editor Zucks Week Sams Week - news]]: OpenAI IPO pushed out of 2026 and slowdown-pact talk soften the most levered compute buyer; Meta open weights shift inference cost to users' hardware — colour, no financing figures.
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]]: Anthropic 1H26 $80.7B GAAP loss, >$600B→~$750B compute tab, 20% revenue from two customers.
- [[Research/2026-10-20 - NVDA NBIS - AWS Early Rack Receipt Buys GB300 Racks Then Waits for Power - news]]: AWS prepaying GB300 racks it cannot power, after its first negative FCF since 2023.
- [[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]]: SpaceX AI capex ~2.2x AI revenue [est.].

### 2026-10-22
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]]: Meta capex range implies Q4 ~$49–59B [est.], FCF −$2.1B, external funding.
- [[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]]: SpaceX +10 GW 2027 target.
- [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]]: Lam prelim 2027 WFE >$200B.

### 2026-10-23
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: Nvidia pre-funding 2028 substrate/test/optics capacity — duration signal vs 'capex peaking'.
- [[Research/2026-10-22 - NBIS NVDA CRWV - Jensen Huang Neocloud Demand Off the Charts but Capital Is Scarce - news]]: Huang: demand exceeds available capital.

### 2026-10-24
- [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]: Tripwire 2 incrementally supported — SpaceX >100bp through its own curve in the same week as Meta record CDS and CRWV distress.
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: weak match — OpenAI round cut $1.4T→$1.25T ('funding fatigue'), single-source.
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: MS $1.6T 2027 AI capex intact; shock is oil/Fed/funding, not demand.
- [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]: Bernstein 9–12% unlevered IRR / HSBC 8.9% ROIC below 15% unsecured money — growth-destroys-value case for the most-levered neocloud.

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: CASPA: 1 GW >$60B vs ~$40B (2024); ~15% neocloud yields; Rasgon: Meta/Google 'may eventually need equity financing'; capital-rationed installation vs dark-fibre overbuild.
- [[Research/2026-10-24 - SPCX LRCX AMAT KLAC SNDK 285A - Citi SpaceX 90-Day Catalyst Watch Mizuho Buy Lam Pullback SLC NAND Terafab WFE - news]]: Tesla quantifies Terafab WFE ('10s of $B' early 2028, $100B LT) via Mizuho; Citi SpaceX catalyst watch — aspiration until tool POs.

### 2026-10-27
- [[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]] + [[Research/2026-10-26 - NBIS CRWV SPCX NVDA - Nebius CEO Admits Neocloud Financing Has Tightened Says Company Has Enough to Build Its Gigawatt - news]]: racing to the financing ceiling — SpaceX's $40B lease covers ~one quarter of Q4 capex guide; Nebius shifts risk to Microsoft/Meta via prepayments (debt-like claims on the leverage ledger).

### 2026-10-28
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]]: Meta funds capex from equity, not FCF: demand leg now reflexive to the customer's share price.

### 2026-10-29
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]]: Microsoft FCF −27% on revenue +19%, cash −$12.3B q/q, buybacks cut, 'other options' for funding; bookings −12%, RPO flat — last self-funding hyperscaler edging toward external financing (supports concern, not a break).
- [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]]: Alphabet TTM FCF $19.7B on $179.6B OCF, LT debt +~$103B YoY, $924B purchase commitments; 2027 capex 'increase significantly' — cycle now debt- and working-capital-funded (G-7 perceived vs real ROIC).

### 2026-11-01
- [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]]: AWS +39.3% with inference >½ of AI revenue and custom-chip commitments >20× = demand-side support; merchant chip sales shift some capex return from cloud rent to upfront chip revenue.
- [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]]: vendor guarantees on construction debt = financing ceiling being pushed by suppliers (§XI racing to the financing ceiling); Perez frenzy-phase signal [G-4], hypothesis.
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]: Intel spends through negative FCF on supply-gated DC demand; memory costs crowd out PC budgets — AI capex crowding consumer electronics.

### 2026-11-02
- [[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]] / [[Research/2026-10-31 - NBIS CRWV ORCL NVDA - Satya Nadella Bashes Neoclouds Renting AI Capacity Not a Business - news]]: capex shortfalls are deferral (third-party delivery), not demand retreat; the financing-ceiling game (§XI) now shows up as neocloud delivery/financing pacing hyperscaler spend, while the self-funding hyperscaler says it will be 'patient' on price — margin pressure lands on the levered renters.

### 2026-11-08
- [[Research/2026-11-08 - SPCX - Musk Says Government Work Under 10pct of Revenue - news]]: SpaceX government revenue under 10% as the AI unit (Anthropic-concentrated; 90-day cancellable from early 2027) becomes the larger / newly profitable mix — capex-quality shift toward cancellable GPU rental paper versus government-launch duration.

### 2026-11-12
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]]: Confirms existing financing-ceiling bear vector with a date; no new mechanism.
- [[Research/2026-11-12 - GLD CCJ - TSCSW Are Commodities The Buy Of The Decade - deep-dive]]: Second-order cost-of-capital spillover from AI capex into resources; partly offset by self-funded hyperscalers.
- [[Research/2026-11-10 - NBIS NVDA CRWV - CoreWeave Q3 Beat Raise 1p1B Quarterly Interest Bill Debt 47B - earnings]]: Funding route shifts from 15% unsecured to prepay + IG DDTL — prepayments belong in the leverage ledger as debt-like claims; ‘committed-only’ flat 2027 capex at the largest neocloud is a slope signal against Street capex.
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]: Largest buyer says the sum of announced demand double-counts the same two labs — supports the circularity/financing-ceiling framing (§XI); falsifier is lab revenue, not supplier backlog.

### 2026-11-13
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]: Neocloud capex step-up (2027 $40–45B) adds to the spend stack while delivery (power) is the binding constraint — supports duration, raises the overshoot base rate.
- [[Research/2026-11-12 - NVDA 000660 NBIS - The Nvidia Machine Is Self-Sustaining and Was Already Facing a Tougher Future - news]]: Opinion support for a 2029–30 ceiling (power/backlash) on hyperscale spend; no data.

### 2026-11-14
- [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]]: Nebius makes the neocloud financing stack explicit for 2027: $17–20B of customer prepayments plus contract-backed ABF fund 75–85% of $40–45B capex, leaving ~$6–11B to equity/debt [1×: MVC]; customer cash is the marginal funder (prepayments belong in the leverage ledger as debt-like claims, per the 13 Nov entry).
- [[Research/2026-11-12 - NBIS IREN CRWV - Nebius Tests the Neocloud Playbook with 40 Billion in Planned Spending - news]]: The ABF collateral is the Microsoft/Meta contracts themselves, and Microsoft holds a missed-date termination right at Vineland — reflexive collateral: delivery delay hits revenue and borrowing capacity together, which ties the §XI financing ceiling to power delivery rather than demand.

### 2026-11-15
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]], [[Research/2026-11-14 - NBIS AMAT ONTO RKLB ASTS - Analytical Edge Earnings Review November 9-13 2026 11 Watchlist Tickers Q3 - earnings]]: >$3T Fed-tracked AI infra debt/off-B/S figure and NBIS ~3.4x 2027 capex/revenue add to the financing-ceiling (§XI) evidence; neocloud public bond market reported closed — wikilinks + Log only, no change to the executive judgment.

### 2026-11-16
- [[Research/2026-11-16 - NVDA NBIS CRWV - Irrational Analysis Market Memo Guillotines and Gigawatts - deep-dive]]: Adds political tolerance as a candidate §X falsifier for the 2027–2031 capex path: if federal legislation lands against datacentres or open-weight AI, the slip is multi-year rather than one year. Opinion, no counter-model; outside view (railways, nuclear, fibre) favours a cost-and-timing read unless statute lands.
- [[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]], [[Research/2026-11-15 - NVDA NBIS AVGO - Anthropic IPO Is Make or Break for the Technology Industry - news]]: Financing-ceiling evidence (Section XI): debt and contingent claims outgrowing equity, the regulator naming circular financing, and the buildout's largest buyer testing public equity appetite — consistent with Perez frenzy-phase financing [G-4]; no change to the executive judgment.

### 2026-11-17
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]], [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]: Financing-ceiling path thickened (Nvidia stepping back as financier; QTS repricing). The SemiAnalysis −28% 2028 revision is logged as single-source via Damnang and not adopted until the primary report is seen.
- [[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]]: Live case of the financing-ceiling / reflexive-financing mechanism: NBIS fell ~27% in two days as capex guidance rose, and CRWV's interest bill is ~4× operating income at a 5.15% 10-year. Supports §XI (racing to the financing ceiling); no scenario reweighting.

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: SemiAnalysis cut now quantified ($758B 2028, $923B 2030) with drivers named (frontier-lab revenue growth, non-hyperscaler financing); Altman's double-counting is the financing-ceiling mechanism in §XI seen from the buyer side.

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]], [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]: Nvidia FQ3 $115.8B with FY28 growth raised to ~75% (demand side intact) but the vendor-financing channel tightens; Apple, the low-capex outlier (FY26 capex $9.0B, −~30%), is still staffing DC SoC optics — capex efficiency, not capex scale, as the Apple route.
- [[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]], [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]], [[Research/2026-11-19 - 000660 LRCX AMAT KLAC - Samsung SK Hynix 9M Capex 88T Won Cash 329T Won Net Cash 99T - news]]: Supplier print and backlog vs SemiAnalysis −40% 2030 cut; reconciled as a price/markup cut more than a unit cut; Korean cash funds continued supply — §X leading-indicator reading added.

### 2026-11-23
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]]: investor-side corroboration of the 'functionally underbuilt, financially overbuilt' judgment — Druckenmiller's use-cases-over-infrastructure call and Vik's railroad/big-box analogy; cited ~40% SemiAnalysis cut already in the register (vault figure $1.531T → $923B). No scenario reweighting.

### 2026-11-24
- [[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]], [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]], [[Research/2026-11-23 - NVDA CRWV - Shanaka Who Pays First Nvidia Guarantee Loss Waterfall - deep-dive]]: leading-indicator reading added (stress in terms, not volumes) — X + Related Research.

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]], [[Research/2026-11-25 - NVDA TSM 000660 - SEMIVISION Is Jensen Huang Worth 2 Trillion Trust Is the AI Industrys Most Valuable Asset - deep-dive]], [[Research/2026-11-24 - GLD LNG - Doomberg Everything is Awesome - deep-dive]]: Related Research — HPE AI orders and margin compression; key-person reflexivity framing (opinion); no change to Executive judgment.

### 2026-11-26
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]: Related Research only — Dell backlog supports near-term capex demand; its capital/power vetting matches §XI (financing ceiling) rather than changing it.
- [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]] (with [[Research/2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s - news]], one SemiAnalysis desk note) and [[Research/2026-11-26 - 6857 - Advantest Stocks Crash 12p94pct in Tokyo Despite Raised Profit Forecast - news]]: the first quoted GPU spot-price cut and a 25 Nov Asian semicap rout on post-2027 AI-spend doubt sit alongside ODM lead times of 14–40 weeks ([[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]]) — near-term supply-gated, marginal-hour pricing softening. Consistent with the frame that the capex question has moved from 2027 volume to 2028+ returns on the rented asset; no scenario weighting change.

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: Related Research — the SEA build-out (China-tenant offshore compute) pauses on both chips and credit; a geography-specific capex air pocket, not a demand signal.

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Related Research — ASE no cancellations (downturn leading indicator green) against China CSP DRAM order cuts and buyer caution on Nvidia neocloud financing.

### 2026-11-30
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]]: memory ~40% of $1.2–1.3T 2028 hyperscaler capex; Goldman's volume floor needs capex growth >10% in 2028, stress cases flat to −20%.
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]]: MS WFE +38% 2027 with advanced logic +57%.

### 2026-12-03
- Refreshed: Q3 2026 hyperscaler prints folded into §§I, II, VII, X, XI (2026 envelope held at ~$790–830B core five; Alphabet and Meta FCF negative, Amazon TTM −$42.4B; Anthropic IPO $83 / $895.4B commitments; first Blackwell spot cut) — 2027 guides tilt toward the §XI race path while base 2028–29 pause survives on the increment; unchanged, no scenario rewrite pending January guides.

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: Related Research + Log. Macro framework unchanged. SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Related Research + Log. Macro framework unchanged. DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Related Research + Log. Macro framework unchanged. Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Related Research + Log. Macro framework unchanged. Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-02 - SPCX NBIS NVDA ORCL META - TrendForce Data Center Tracker 003 AWS Breaks Ground in Indiana 69 GW Left to Build - news]]: Related Research + Log. Macro framework unchanged. 69 GW left to build, ~54 GW under construction; newly permitted capacity falling; SpaceX Starbase ~750 MW air permit (16 Nov); Oracle Jupiter delayed; Meta Hyperion ~3.3 GW of 5 GW by 2030
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Related Research + Log. Macro framework unchanged. GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Related Research + Log. Macro framework unchanged. three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-08 - NBIS CRWV NVDA - Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40pct - news]]: Related Research + Log. Macro framework unchanged. Supply-side ceiling (financing/permitting) binds before demand on the neocloud channel.
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]]: Related Research + Log. Macro framework unchanged. Growth-rate trim, not a break: hyperscaler capex +55% offsets a modest server-unit cut.

### 2026-12-09
- Bloomberg Intelligence revision and Nebius filing: lowered confidence in unfunded expansion, separated financing costs from cancelled demand — aggregate scenario retained pending operator guidance and site acceptance.

### 2026-12-24
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]]: Related Research + Log. Macro framework unchanged. Unverified second-hand capex forecasts that differ by source and definition (BofA below its consensus for 2027–28E; Piper ~+40% in 2028E).

### 2026-12-25
- [[Research/2026-12-25 - 000660 NBIS NVDA - Man Group Sees Hyperscaler Capex Expectations Peaking in 2027 - deep-dive]]: §Funding crossover updated — Man Group sees capex expectations peaking.

### 2026-12-27
- [[Research/2026-12-27 - NBIS CRWV NVDA - CoreWeave Says 2027 Demand Is 10x Spare Supply as B200 Offtake Falls to 4.17 - news]]: context on supplier-funded AI capacity; no new capex figure.

### 2026-12-29
- [[Research/2026-12-29 - 000660 - Samsung Reportedly Targets 580 Trillion Won Operating Profit in 2027 - news]]: Samsung reportedly targets about ₩580 trillion of 2027 operating profit [1×: etnews.com] (unconfirmed), while some conventional DRAM spot prices weaken.

### 2026-12-30
- [[Research/2026-12-30 - MRVL - Lumentum Sets Feb 9 Vote as Marvell Fixed Ratio Offer Shrinks - news]]: FTC second request issued on the Marvell–Lumentum deal; fixed-ratio offer value falls to $727 per Lumentum share without changing dilution. Updated §Executive judgment.
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]]: Reported increases in 800G and 1.6T transceiver prices amid DSP shortages. Updated §Executive judgment.
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]]: Ornn spot and short-term GPU rental rates fall in late December. Updated §Executive judgment.
- [[Research/2026-12-30 - NBIS - LTN Compute and Zettabyte Launch B300 and Self-Service GPU Clouds - news]]: LTN Compute and Zettabyte launch regional and self-service GPU clouds. Updated §Executive judgment.
- [[Research/2026-12-30 - 000660 - TrendForce Q1 2027 DRAM Contract Prices Rise as NAND Turns to Oversupply - news]]: TrendForce expects Q1 2027 DRAM contract prices to rise and NAND contract prices to fall. Updated §Executive judgment.
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]]: IDC forecasts record 2027 semiconductor revenue driven mainly by memory. Updated §Executive judgment.
- [[Research/2026-12-30 - NBIS - Cantor Cuts Nebius to Neutral as Delivery Risks Threaten 2027 Funding - news]]: Cantor downgrade details and tighter credit for neoclouds. Updated §Executive judgment.
- [[Research/2026-12-30 - ANT - Anthropics neocloud Fluidstack loses data-centre partners as deals unravel - news]]: Fluidstack data-centre partners withdraw as landlords contract directly with Anthropic. Updated §Executive judgment.

### 2026-12-31
- [[Research/2026-12-31 - ANT - SEC questioned Anthropics compute deals in all six comment letters before its IPO - news]]: SEC comment letters clarify disclosure behaviour and the terms behind Anthropic's compute commitments. Updated §X. Leading indicators and falsifiers.
- [[Research/2026-12-31 - 000660 - AI Chip Memory Demand to Surge 35-Fold, Shifting HBM Race to Capacity - news]]: Counterpoint expects large custom-ASIC HBM growth, still dominated by HBM3E in 2028. Updated §VI. Pricing power by layer.

### 2027-01-01
- [[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]]: PC DDR5 chip contracts and NAND fell as PC inventory rose. Updated §Executive judgment.
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]: Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens. Updated §Executive judgment.
- [[Research/2027-01-01 - NBIS 000660 MRVL ANT - Big Tech 2027 Capex to Outspend Rest of SP 500 - news]]: Forecast 2027 hyperscaler capex of $1.2tn relies increasingly on external financing. Updated §Executive judgment.
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]: Advanced optical DSP waits extend as far as the end of 2028. Updated §Executive judgment.
- [[Research/2027-01-01 - NBIS CRWV - CoreWeave Bond Spread Falls to 928 Basis Points From 2026 Peak - news]]: CoreWeave's bond spread narrowed and its Meta-backed project loan closed. Updated §Executive judgment.

### 2027-01-02
- [[Research/2027-01-02 - NBIS BTC ANT NET - US Treasury Benchmark Ends the Year at Highest Level Since 1999 - news]]: §XI: 5.2% year-end 10Y Treasury and ~3% real yields tighten the financing ceiling and hurdle rate for externally funded AI capex.
## Related Research
- [[Research/2026-12-25 - 000660 NBIS NVDA - Man Group Sees Hyperscaler Capex Expectations Peaking in 2027 - deep-dive]] — Man Group 2027 outlook (early Dec, undated): hyperscaler capex expectations 'appear to have peaked' and look biased to the downside in 2027; an expectations call, not a forecast that spending falls
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]
- [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]
- [[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]
- [[Research/2026-08-12 - NVDA - Risky Business Stratechery AI Financing - news]]
- [[Research/2026-08-12 - NVDA - Nvidia 500B AI Infrastructure Financing Platforms - news]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]
- [[Research/2026-08-13 - Datacenter Capacity Cancellation Myth - deep-dive]]
- [[Research/2026-08-13 - BE VRT - US Grid Constraints 40GW BTM Datacenter 2028 - deep-dive]]
- [[Research/2026-08-13 - NBIS CRWV - Economics of a Neocloud Unit Model - deep-dive]]
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]
- [[Research/2026-08-07 - SpaceX 10GW 2027 Microsoft Offtake - deep-dive]]
- [[Research/2026-07-29 - LEGO Modular Datacenter Construction - deep-dive]]
- [[Research/2026-08-14 - SPCX NVDA - xAI 10GW 2027 Compute Target - news]]
- [[Research/2026-08-25 - NBIS - ClickHouse and Avride Private Stakes - synthesis]]: NBIS converts (Mar $4.34B + Aug $5.75B) as equity-linked claims in the neocloud tranche; stakes booked ~$1.6B, unsold
- [[Research/2026-10-07 - MRVL - Investor Day FY31 70-90B FY28 20B Raise - news]] — Marvell FY31 $70–90B plan assumes ~$3T CY30 data-centre capex at a decelerating ~35% CAGR; Murphy: "we are all exposed if the world turns upside down"
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]] — Goldman TSMC capex $85B/$98B 2027/28; raise = equipment-cost inflation + Texas (post-2032); cycle "much longer than previously anticipated"
- [[Research/2026-10-05 - NVDA SPCX NBIS - SemiAnalysis Anthropic Subscriptions 5x More Value Than OpenAI - deep-dive]] — SemiAnalysis: Anthropic subscriptions ~41.7% of inference compute for ~10% of revenue; blended ~$66.7M/MW vs API ~$102.9M/MW; OpenAI halved Pro 200 tokens 29 Sep
- [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]] — SpaceX plans a ~$30B single-issuer IG tranche inside ~$40B GPU financing; Naro: "larger than the railroads"
- [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]] — HB Capital: hyperscaler capex > operating cash flow from Q3 2026; debt share of capex 9%→32%; Big Four 2026–28 ~$1.8T capex vs ~$1.2T internal cash
### 2026-08-15
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: $500B MOU inverted as residual-value experiment that fails the toll-road triad; design target, not committed fund.
- [[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]: ODM WC / bank-group concentration is a fifth financing tranche below the factory SPV.
- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: $500B residual-value debate restated — financing innovation ≠ funded WACC cut; race-to-ceiling intact.
- [[Research/2026-08-15 - NBIS CRWV - Neocloud Q2 CoreWeave Nebius Cerebras - news]]: CRWV capex/loss tape + A100-2029 residual is the credit/residual-value variable already in Superposition / Temple 8 — no new tranche.
- Companion note created: [[Macro & Technology/AI Datacenter Financing Mechanism Design]] — deal-mechanics layer (templates T1-T7, waterfall grammar, 8-axis permutation grid) to this note's §XI macro leverage ledger; web-verified deltas (El Paso Sopaipilla 7.534%, CRWV ~$35.6B, BofA $370B XPV RVG).
- [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]] — Taiwan converting AI-boom tax receipts into a balanced-budget cash transfer + defence/tech spend; live test is whether the windfall finances the next growth cycle before capex slows
- [[Research/2026-08-16 - Macro PJM - SemiAnalysis 12B Modeling Mistake - deep-dive]] — US-ISO color: $12B ratepayer overcharge as RRS error does not accelerate the queue and does not add accredited MW

### 2026-08-18
- [[Research/2026-08-17 - TSM - TSPA Taiwan AI Fiscal Dividend - news]]: Taipei fiscalizes the AI boom (NT$10k cheque, defence >3% GDP, NT$40.6B AI infrastructure) — same durability question as this note's capex-to-profit bridge; not a WACC or residual-value print.
- [[Research/2026-08-16 - Macro PJM - SemiAnalysis 12B Modeling Mistake - deep-dive]]: PJM $12B overcharge is a modeling error locking 11–15y contracts — financing/siting friction, not new accredited supply.
- [[Research/2026-08-18 - SPCX - 10GW Datacenter Pipeline Feasibility - deep-dive]]: SPCX 10GW-compute needs ~5–6× the historical build rate (no org has energized >3GW IT/yr) + ~½ global Blackwell + $320–440B — a vivid §IX functional-underbuild / power-binds instance; orbital Starmind = the terrestrial-ceiling escape hatch, 2029+ — framework unchanged.
- [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]]: $100M/MW frontier-token API vs sub-$30M/MW open TaaS reallocates incremental GW toward labs (today 27% of 2026 net new GW) — mix inside tranche C, not a capex-dollar cut

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-26 (/sync all)
- [[Research/2026-08-25 - NBIS - ClickHouse and Avride Private Stakes - synthesis]]: NBIS's March $4.34B + August $5.75B converts add ~$10B of equity-linked claims to the neocloud tranche and the ClickHouse/Avride 'reserve' is ~$1.6B at book, unsold — the ~90–100% drawn read for the tranche stands; leverage ledger and scenarios unchanged (Tier B, no snapshot).
- [[Research/2026-08-27 - NVDA - Q2 FY27 Earnings Vera Rubin Production - earnings]]
- [[Research/2026-08-27 - NVDA NBIS - Nscale 45B Vera Rubin Anthropic - news]]
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]

### 2026-09-30
- [[Research/2026-09-30 - NVDA NBIS PLTR - SEMIVISION When Machines Can Do Everything - deep-dive]]: SEMIVISION/Hassabis — abundance / “what should we do when we can” overhang on why-capex; near-term investable claim is leverage dispersion not mass unemployment — long-dated demand-quality colour.
- [[Research/2026-09-30 - SPCX NBIS NVDA - Anthropic IPO 518B Compute SpaceX 845B - news]]: InvestmentNews/Reuters — Anthropic confidential IPO: $518B compute bill + SpaceX Colossus offtake mostly 90-day cancellable (~$84.5B Nvidia-based through 2029 colour) — duration/cancel risk vs covered campus narrative — conviction unchanged.
- [[Research/2026-09-30 - NET - Akamai 116B Anthropic CPU Inference - news]]: TechTimes — Akamai SEC-backed $11.6B Anthropic CPU inference expansion (from $1.8B MSA); memory-bandwidth/CPU path vs GPU-only consensus — peer distributed-cloud offtake colour for NET edge frame — conviction unchanged (medium).
- [[Research/2026-10-02 - SPCX NBIS NVDA - TrendForce Data Center Tracker Google AWS GW - news]]

### 2026-10-07
- [[Research/2026-10-07 - MRVL - Investor Day FY31 70-90B FY28 20B Raise - news]]: a supplier underwriting a five-year plan on ~$3T CY30 data-centre capex (~35% CAGR, decelerating) with five-year supplier forecasts is another layer of the race-to-the-ceiling commitment stack; Murphy calls FY31 "a three-year kind of a pick" — the plan's multiple still rests on this note's capex regime.
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]]: Goldman extends the TSMC spend cycle (2028 $98B, Texas output after 2032) but attributes the raise partly to equipment-cost inflation — capex dollars rising faster than wafer capacity is a cost-of-capacity signal, not a demand print.

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NBIS - SemiAnalysis Anthropic Subscriptions 5x More Value Than OpenAI - deep-dive]]: a large share of measured inference demand is subsidised customer acquisition (~42% of Anthropic inference compute for ~10% of revenue, ~$16M/MW) [1×: SemiAnalysis] — capex underwritten on token growth should net out a tranche labs can withdraw by meter change; lab subscription-limit cuts (OpenAI 29 Sep) are a candidate §X leading indicator of margin repair vs capacity rationing.
- [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]]: incrementally supports Tripwire 2 (AI paper saturating IG supply) — a $30B single-issuer IG tranche on top of hyperscaler issuance with buyers demanding higher yields; [G-3] reflexivity: wider SpaceX spreads raise the cost of the very GPU purchase that props up demand.
- [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]]: confirms the dated Q3 2026 crossover observable and starts the §XI tripwire 3 clock (capex >100% of OCF for 2–3 years) — ~1.5× internal cash across 2026–28 [est.] points to a 2028–29 trip, the same date as the digestion base case; the Big Four's ~$200B/yr shortfall [est.] alone uses the bottom of §VII's $200–300B/yr no-stress external capacity; the 48% liabilities-to-assets comfort metric is a Q3 2025 stock figure that excludes uncommenced leases — weaker than it reads.
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: hyperscaler capex $917B 2026 → $1.467T 2027 → $1.636T 2028; increment peaks ~$550B 2027 then ~$169B 2028 — suppliers paid on the increment; debt-financing above FCF named as swing variable [1×: MS via 404K]
- [[Research/2026-10-17 - NVDA NBIS 000660 - Microsoft Maia 300 Google Route Margin Shift Not Spend Cut - news]]: Maia 300 margin-transfer not spend cut; Gartner ~$1T 2026 AI infra, revenue not covering until ≥2032; ~$8.5T needed 2026–30 vs ≤$3.6T expected
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]]: Gartner ~$8.5T revenue need through 2030 vs ~$3.6T reaching data centres (>$4T write-down risk to 2032); CoreWeave ~15% unsecured; Firmus/Nscale private-public gap
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]: AI-lab first-loss compute debt 8.5% → 10%+ in four months (Project North Star, $60B / ~1.5 GW TPUs)
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-18 - META AAPL - Semi Doped From the Editor Zucks Week Sams Week - news]] — Semi Doped editorial: Meta ships Muse Wonder (top-two) and releases Muse Spark Open weights (816B MoE, runs on two Mac Studios with Apple); OpenAI defends device program, IPO pushed out of 2026 [1×: Semi Doped]
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]] — Anthropic updated S-1 (WSJ via ZeroHedge): 1H26 revenue ~$16.3B vs $80.7B GAAP loss (~$72B convert reval), >$600B contracted compute heading to ~$750B, two customers 20% of revenue [1×: ZeroHedge]
- [[Research/2026-10-20 - NVDA NBIS - AWS Early Rack Receipt Buys GB300 Racks Then Waits for Power - news]] — AWS 'Early Rack Receipt': takes ownership of ~$5B GB300 racks pre-install, ~$3B/month projected, some sit dark awaiting power [1×: Business Insider]
- [[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]] — SpaceX Q3: revenue $14.58B vs $12.72B LSEG (+161% y/y), AI $7.56B (>Starlink $5.25B) with $431M OI, capex $19.6B (>$16.4B AI), Q1'27 guide $33–37B vs $22.2B Street [1×: CNBC]
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]] — Meta Q3: revenue $64.6B (+26%), OI −37% incl $9.89B legal charge; capex range narrowed to $135–145B → implied Q4 ~$49–59B [est.] vs Q3 $34.9B; FCF −$2.1B, LTD +$22B, new non-voting Class C for fundraising [Meta IR + CNBC]
- [[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]] — SpaceX call: 'highly confident' +10 GW compute in 2027 (≥13 GW total YE27), 440k Vera Rubin training cluster by end-Q2'27, power/cooling the constraint, payback <1 yr, Google contract cancellable on 90 days after 31 Dec [Blockspace + TSN/Fool transcript]
- [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]] — Lam Sep-Q: revenue $8.22B (+54% y/y) vs ~$8.13B, non-GAAP GM 52.4%; Dec guide $8.6B ±$0.4B vs ~$9B whisper (−~6% AH); CY26 WFE mid-$150B, prelim 2027 >$200B DRAM-led; China 26%→35% of revenue [Lam press release + MarketBeat/Investing.com]
- [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]] — Nebius CRO: compute prices rising ahead of plan despite neocloud debt fears
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-22 - NBIS NVDA CRWV - Jensen Huang Neocloud Demand Off the Charts but Capital Is Scarce - news]] — Huang at GTC Berlin: neocloud demand 'off the charts' but 'scarcity of capital' is the gap; Nvidia working to make its GPUs a 'financeable asset' (residual value), ties to Aug $500B financing platforms; Nebius/Mistral named for European power priority; 'no market is closed forever' on CXMT [CNBC; Stocktwits/Yahoo]
- [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]: SpaceX $40B chip financing restructured into Apollo-backed Atlas SP off-balance-sheet SPV, three 144A tranches: junior $25–30B ~8.3%, chip-secured senior ~7.75%, >100bp wide of SpaceX bonds; SPV to protect ratings [Benzinga/Semafor; Bloomberg via Mint]
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: SpaceX in talks for ~80,000 US cell sites (Crown Castle et al.) toward a fourth national carrier; big three down, towers up; OpenAI round cut $1.4T→$1.25T line [BigGo Finance, 1× wrap]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]: Bernstein CoreWeave $76B funding gap vs Goldman $23B (deducts ~$15.7B 20%-TCV prepay) vs HSBC Reduce (8.9% ROIC); CRWV −10%, NBIS −7%; first DDTL 5.0 1.35x DSCR test ~30 Nov [Crypto Briefing]
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-24 - SPCX LRCX AMAT KLAC SNDK 285A - Citi SpaceX 90-Day Catalyst Watch Mizuho Buy Lam Pullback SLC NAND Terafab WFE - news]] — Citi opens positive 90-day Catalyst Watch on SpaceX (six catalysts incl. $/W 'above consensus', Flight 15, mobile, Grok cadence); Mizuho buy-the-pullback on LRCX (PT $360 from $365): 2027 revenue +37% vs ~30% consensus, ~90% NAND share claim (market undefined, 1×), Tesla Terafab WFE '10s of $B' early 2028 / $100B long-term [Investing.com]
- [[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]] — SpaceX $40B Apollo deal is a ~5–5.25-yr sale-to-lessor GPU lease (SpaceX lessee); Musk 'guppy-level death' for 200+ neoclouds
- [[Research/2026-10-26 - NBIS CRWV SPCX NVDA - Nebius CEO Admits Neocloud Financing Has Tightened Says Company Has Enough to Build Its Gigawatt - news]] — Volozh: neocloud asset-backed/debt channel 'temporarily dried up'; customer advances fund 'this gigawatt at least'
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]] — Meta up to ~$97.5B equity raise (incl. unagreed $60B ATM) with Nvidia $3B / AMD $1B cornerstone checks; Helios racks in test, custom Instinct planned; Vera Rubin / Spectrum-X / BlueField-4 deployment
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]] — Microsoft FQ1 FY27: Azure +48% cc, Q2 Azure guide 49–50%; capex incl. finance leases $45.2B vs $50.67B expected (delayed GPU-as-a-service deliveries pushed to H2), ~75% short-lived GPU/CPU; commercial bookings −12% y/y, commercial RPO flat at $677B; FCF −27%; CNBC forward-capex figures internally inconsistent [CNBC + ZeroHedge]
- [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]] — Alphabet Q3 2026: revenue $127.6B (+25%), Cloud backlog $561B, supply-constrained and renting third-party bridging compute from end-Q3; capex $51.4B vs ~$55.1B expected, 2027 capex to 'increase significantly'; TPU merchant-system channel (~100 customers, Oracle, Crux AI/Blackstone JV, customer DCs, TorchTPU with Meta); FCF −$9.1B; −$8.2B OI&E mostly SpaceX mark; GAAP EPS $2.12 vs adjusted $2.67 (LSEG) — sources disagree on basis [Investing.com transcript + CNBC]
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] — Intel: DC demand exceeds supply through 2027 into 2028; capex up strongly 2027 with negative FCF; memory pricing destroys PC demand
- [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]] — Nvidia RVG on Nscale construction debt: supplier credit replacing third-party capital (late-cycle financing signal)
- [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]] — Amazon custom chips $25B run rate, AWS +39.3% (6th straight acceleration), inference >½ of AWS AI revenue; Alphabet TPU revenue ramp 2027
- [[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]] — Microsoft capex $175B→$170B, Alphabet $195–205B held; deferral to H1 2027 on late third-party capacity, not retreat; >$1T large-cloud capex next year
- [[Research/2026-10-31 - NBIS CRWV ORCL NVDA - Satya Nadella Bashes Neoclouds Renting AI Capacity Not a Business - news]] — Nadella: breadth business vs concentrated rental; MSFT FY26 OCF $182.9B covers $115.9B capex; Foundry revenue >3×
- [[Research/2026-11-08 - SPCX - Musk Says Government Work Under 10pct of Revenue - news]] — Musk: SpaceX government work <10% of revenue; AI unit larger than Starlink; Anthropic reported at 34.5% with 90-day exit from early 2027 [TNW]
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]] — Temple 8: private-credit landmine dated Q2 2027; neocloud resell call; 'boom's paper saturating the credit market that funds it' tripwire in generic form
- [[Research/2026-11-12 - GLD CCJ - TSCSW Are Commodities The Buy Of The Decade - deep-dive]] — TSCSW: AI-related borrowing (>$228B hyperscaler bonds YTD) pricing junior resource issuers out of capital; reflexive capital-cycle inversion
- [[Research/2026-11-10 - NBIS NVDA CRWV - CoreWeave Q3 Beat Raise 1p1B Quarterly Interest Bill Debt 47B - earnings]] — CRWV Q3: ~$9B prepay in 3 months (debt-like claims in the leverage ledger); debt +$11.8B vs revenue +$1.1B; 2027 capex ‘flat if committed-only’ vs Street up to $66B
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]] — Altman: AI demand double-counted across layers; only two labs drive large-scale growth
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]] — Nebius 2027 capex $40–45B, mostly GPU/system; FY26 guide at the low end on power timing
- [[Research/2026-11-12 - NVDA 000660 NBIS - The Nvidia Machine Is Self-Sustaining and Was Already Facing a Tougher Future - news]] — The Next Platform: 2029–30 spend faces power, supply and voter-backlash ceilings [opinion]
- [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]]
- [[Research/2026-11-12 - NBIS IREN CRWV - Nebius Tests the Neocloud Playbook with 40 Billion in Planned Spending - news]]
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]] — 456X Morning 14 Nov: Fed-tracked AI infrastructure debt + off-balance-sheet commitments >$3T; IREN development lead times 7+ yrs [1×]
- [[Research/2026-11-14 - NBIS AMAT ONTO RKLB ASTS - Analytical Edge Earnings Review November 9-13 2026 11 Watchlist Tickers Q3 - earnings]] — The Analytical Edge: NBIS 2027 capex $40–45B vs revenue $12–13B (~3.4x [est.]); 'credibility discount' on repeated milestone slips [1×]
- [[Research/2026-11-16 - NVDA NBIS CRWV - Irrational Analysis Market Memo Guillotines and Gigawatts - deep-dive]] — Irrational Analysis: political tolerance for AI capex as the mispriced variable; sell-side ~4–5 GW 2028→2029 slip called optimistic [1×, opinion]
- [[Research/2026-11-15 - NBIS NVDA CRWV - Fed Found Over 3tn of AI Obligations Off Balance Sheet - deep-dive]] — Fed FSR via No Diligence: AI debt ~31% of IG issuance; >$3tn off-balance-sheet obligations; AI top of the Fed survey risk list; 10y ~5.14%
- [[Research/2026-11-15 - NVDA NBIS AVGO - Anthropic IPO Is Make or Break for the Technology Industry - news]] — CNBC: Anthropic IPO as make-or-break for the AI buildout; >$900B commitments vs ~$222B cash; duration scepticism on decade-long contracts
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: relays a SemiAnalysis 2028 AI-accelerator capex cut of 28% (2030 still >2x 2026) [1×: single-source, primary report not seen; not a vault fact]; ASIC share inflects in 2028
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: Nvidia financing pullback ($50B+ UBS), QTS debt cut — financing-ceiling colour
- [[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]] — Gus Wisanggeni: neocloud sell-off as reflexive financing (equity price → cost of capital → build pace); NBIS ~27% two-day drawdown while capex rises; 10-year +29bp
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: SemiAnalysis −28%/−40% accelerator cut, Altman double-counting, AWS–Blackstone $5B shell sale-leaseback.
- [[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]] — Nvidia FQ3 FY27: $115.8B, Q4 $130B, FY28 ~75%; cloud backlog $2.5T; conditional guarantees
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]] — SemiAnalysis 2030 accelerator capex $1.531T → $923B; cut mostly price
- [[Research/2026-11-19 - 000660 LRCX AMAT KLAC - Samsung SK Hynix 9M Capex 88T Won Cash 329T Won Net Cash 99T - news]] — Samsung + SK hynix 9M capex ₩88.16T; cash ₩329.2T
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]] — Vik's Newsletter (22 Nov, post-TomorrowX): Druckenmiller 'least 12-month clarity in ~50 years', infrastructure a tactical trade on washed-out positioning but no longer the engine, 'tasks, not tokens'; Vik calls bottleneck hunting over and favours TSMC (capex conservatism), WFE and perf-per-watt; cites SemiAnalysis 2030 capex ~$1.5T → ~$900B [1×].
- [[Research/2026-11-23 - NBIS NVDA CRWV - Asymmetrical Bets We Asked CoreWeave Co-Founder About Bonds Nvidia Elon Musk - deep-dive]] — Asymmetrical Bets / CoreWeave: LTV cuts, asset-level funding, SemiAnalysis 2028 −28%
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: no LTA cuts; OEM server repricing 25–45%; overseas data-center tax threat
- [[Research/2026-11-23 - NVDA CRWV - Shanaka Who Pays First Nvidia Guarantee Loss Waterfall - deep-dive]] — Shanaka 'Who Pays First': vendor-finance stack sizing ($118B guarantees, $23B no-default commitments)
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov: HPE AI orders $4.5B (+130%), FY27 growth 27–35%, Cloud & AI margin to ~14%; Huang reinstated
- [[Research/2026-11-25 - NVDA TSM 000660 - SEMIVISION Is Jensen Huang Worth 2 Trillion Trust Is the AI Industrys Most Valuable Asset - deep-dive]] — SEMIVISION 25 Nov: AI capex as a confidence loop gated by one founder's credibility (~$2T Nasdaq repricing)
- [[Research/2026-11-24 - GLD LNG - Doomberg Everything is Awesome - deep-dive]] — Doomberg 24 Nov: Riemann capability anecdote (no economics)
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]] — Semi Doped 25 Nov: Dell FY guide $202B, AI backlog $132.3B, $25B buyback add; orders vetted for capital/land/power; Nscale $35B IPO shelved
- [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]] — first quoted cut at the top of the GPU rental curve (SpaceX Blackwell spot $15→$10–12) and neocloud selloff on oversupply fears [1×: SemiAnalysis]
- [[Research/2026-11-26 - 6857 - Advantest Stocks Crash 12p94pct in Tokyo Despite Raised Profit Forecast - news]] — 25 Nov Asian AI-supply-chain rout; Futurum: doubts about AI spending beyond 2027, WFE at risk from 2028
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: Nvidia halts server shipments to MY/SG/TH/ID; $104B Singapore-booked 2025 revenue; SEA DC loans paused
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]] — memory ~40% of $1.2–1.3T 2028 hyperscaler capex; Goldman's volume floor needs capex growth >10% in 2028, stress cases flat to −20%
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]] — MS WFE +38% 2027 with advanced logic +57%
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-02 - SPCX NBIS NVDA ORCL META - TrendForce Data Center Tracker 003 AWS Breaks Ground in Indiana 69 GW Left to Build - news]] — TrendForce DC Tracker 003: 69 GW left to build, ~54 GW under construction; newly permitted capacity falling; SpaceX Starbase ~750 MW air permit (16 Nov); Oracle Jupiter delayed; Meta Hyperion ~3.3 GW of 5 GW by 2030
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-08 - NBIS CRWV NVDA - Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40pct - news]] — DCD 8 Dec: BI cuts 2027–30 neocloud spend from $1.27tn to $754.8bn (~−40%) on financing, permitting, construction; Gartner 80% neocloud consolidation
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]] — TrendForce 8 Dec: 2027 AI server growth cut to ~30% (from 36%) on export controls; top-9 CSP capex still +55%; ASIC +85%
- [[Research/2026-12-27 - NBIS CRWV NVDA - CoreWeave Says 2027 Demand Is 10x Spare Supply as B200 Offtake Falls to 4.17 - news]] — 456X Evening Brief 25 Dec: CoreWeave cites 10x demand for spare 2027 capacity (remark dates from its Q3 call) while a one-year B200 offtake price fell from a $5.5 peak to $4.17 [1×, unnamed supply-chain source, unit not given]
- [[Research/2026-12-29 - 000660 - Samsung Reportedly Targets 580 Trillion Won Operating Profit in 2027 - news]] — Reported Samsung 2027 profit target and diverging DRAM spot prices.
- [[Research/2026-12-30 - MRVL - Lumentum Sets Feb 9 Vote as Marvell Fixed Ratio Offer Shrinks - news]] — FTC second request issued on the Marvell–Lumentum deal; fixed-ratio offer value falls to $727 per Lumentum share without changing dilution.
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]] — Reported increases in 800G and 1.6T transceiver prices amid DSP shortages.
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]] — Ornn spot and short-term GPU rental rates fall in late December.
- [[Research/2026-12-30 - NBIS - LTN Compute and Zettabyte Launch B300 and Self-Service GPU Clouds - news]] — LTN Compute and Zettabyte launch regional and self-service GPU clouds.
- [[Research/2026-12-30 - 000660 - TrendForce Q1 2027 DRAM Contract Prices Rise as NAND Turns to Oversupply - news]] — TrendForce expects Q1 2027 DRAM contract prices to rise and NAND contract prices to fall.
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]] — IDC forecasts record 2027 semiconductor revenue driven mainly by memory.
- [[Research/2026-12-30 - NBIS - Cantor Cuts Nebius to Neutral as Delivery Risks Threaten 2027 Funding - news]] — Cantor downgrade details and tighter credit for neoclouds.
- [[Research/2026-12-30 - ANT - Anthropics neocloud Fluidstack loses data-centre partners as deals unravel - news]] — Fluidstack data-centre partners withdraw as landlords contract directly with Anthropic.
- [[Research/2026-12-31 - ANT - SEC questioned Anthropics compute deals in all six comment letters before its IPO - news]] — SEC comment letters clarify disclosure behaviour and the terms behind Anthropic's compute commitments.
- [[Research/2026-12-31 - 000660 - AI Chip Memory Demand to Surge 35-Fold, Shifting HBM Race to Capacity - news]] — Counterpoint expects large custom-ASIC HBM growth, still dominated by HBM3E in 2028.
- [[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]] — PC DDR5 chip contracts and NAND fell as PC inventory rose.
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]] — Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens.
- [[Research/2027-01-01 - NBIS 000660 MRVL ANT - Big Tech 2027 Capex to Outspend Rest of SP 500 - news]] — Forecast 2027 hyperscaler capex of $1.2tn relies increasingly on external financing.
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]] — Advanced optical DSP waits extend as far as the end of 2028.
- [[Research/2027-01-01 - NBIS CRWV - CoreWeave Bond Spread Falls to 928 Basis Points From 2026 Peak - news]] — CoreWeave's bond spread narrowed and its Meta-backed project loan closed.
- [[Research/2027-01-02 - NBIS BTC ANT NET - US Treasury Benchmark Ends the Year at Highest Level Since 1999 - news]] — US 10Y at 5.2% and ~3% real yields tighten the external financing ceiling for 2027 AI capex.

