---
date: 2026-09-04
tags: [research, daily-intel-triage, news, semiconductors, custom-silicon, AVGO, MRVL, NVDA, Anthropic]
sector: Custom Silicon & Networking Semiconductors
ticker: AVGO
propagated_to: [AVGO, MRVL, NVDA]
source: 'https://www.techtimes.com/articles/326472/20260903/broadcom-ai-revenue-tripled-167b-demand-outstrips-its-own-230b-roadmap.htm'
source_type: news
---

# Broadcom AI Revenue Tripled to $16.7B as Demand Outstrips Its Own $230B Roadmap

## Thesis Delta
Consensus after the 2 September 2026 press-release print (and yesterday's Fool/24/7 earnings note [[Research/2026-09-03 - AVGO - Q3 FY2026 Earnings AI Chip Sales Tripled - earnings]]) is still pricing Broadcom's AI story as a Google-anchored custom-ASIC flywheel with a reiterated ">$100B" FY2027 AI target, a Q4 total-revenue guide $0.23B light of LSEG, and **zero** call-only color on which customer becomes the largest XPU buyer or what the FY2028 AI line of sight is. TechTimes' 3 September 2026 call-follow-up (citing Benzinga / Investing.com / Alphastreet transcripts) instead shows Hock Tan naming **Anthropic on track to become Broadcom's largest XPU customer in 2027 and sustain that through 2028** — overtaking Google as the revenue anchor — while raising FY2026 AI to **$58B** (from $56B), FY2027 AI to **~$115B**, and disclosing a first-ever FY2028 AI line of sight near **~$230B**, with demand already exceeding the $115B supply-backed number. Non-consensus overlay versus [[Theses/AVGO - Broadcom]]: the Google-concentration risk that drove Macquarie's June Neutral cut is being diluted by a frontier-lab customer ramp (1 GW Ironwood 2026 → +5 GW TPU v8i 2027 → +10 GW 2028), not by a 2031 contract break; versus [[Theses/MRVL - Marvell Technology]] the raise is Broadcom-side order/supply confirmation, not a Marvell Google-seat award; versus [[Theses/NVDA - Nvidia]] Tan's Jalapeño-vs-Grace-Blackwell and v8i-vs-Vera-Rubin inference claims are workload-specific ASIC marketing, not a merchant-GPU TAM collapse. No conviction or status change — this is the call delta the Sep-3 earnings stub explicitly said it could not test.

## Summary
TechTimes frames Wednesday's earnings call — not the press release — as the structurally important disclosure. The Q3 print itself is restated for context only: AI semiconductor revenue $16.7B (+221% YoY, now ~56% of company sales), total revenue $29.59B (+86%), non-GAAP EPS $3.32, Q4 total guided ~$34.8B (~$230M light of ~$35.03B consensus) with Q4 AI $21.7B (+236% YoY). Those figures were already covered in [[Research/2026-09-03 - AVGO - Q3 FY2026 Earnings AI Chip Sales Tripled - earnings]]; what that note lacked, and what this piece is for, is the customer-rank and multi-year roadmap language from prepared remarks.

The load-bearing call claim is Anthropic. Per TechTimes citing the Benzinga transcript, Tan said Anthropic "is on track to become our largest XPU customer in 2027 and sustain that in 2028," with a deployment path of 1 GW of Ironwood capacity in 2026, an additional 5 GW of next-gen TPU v8i in 2027, and clear line of sight to another 10 GW in 2028. Ironwood TPU v7 shipped in high volume in Q3 to **both** Google and Anthropic; production shipments of inference-oriented TPU v8i (more memory/bandwidth than Ironwood) have begun, and Tan called v8i "comparable to, if not surpasses" Nvidia's Vera Rubin — a generation TechTimes notes will not reach volume until 2027 at earliest. OpenAI's first-gen Jalapeño began shipping in Q3 and is tracked as the **second-largest** XPU customer in 2027; Tan claimed Jalapeño outperforms Nvidia Grace Blackwell on OpenAI's inference workloads, with gen-2 and gen-3 already in development/outline. Meta's latest MTIA enters production shipments in Q4. "Four of our six customers will grow to enormous scale," Tan said (Investing.com via TechTimes). For Live Portfolio [[Theses/AVGO - Broadcom]] (Medium) this is the Insight #5 flywheel upgrading from "six named customers + >$100B 2027" to a named #1/#2 rank order plus a two-year doubling path; for [[Theses/MRVL - Marvell Technology]] (Medium) it is Broadcom-side demand confirmation on the same custom-silicon TAM, not a substitute for a Marvell-disclosed Google contract; for [[Theses/NVDA - Nvidia]] (Medium) it is more evidence that frontier labs and hyperscalers are co-designing ASICs for high-volume inference while still buying merchant GPUs for general training — complementary fleets, not a zero-sum print.

The financial roadmap is prepared-remarks, not Q&A hedging. FY2026 AI is raised to $58B (+186% YoY) from prior $56B. FY2027 AI is ~$115B with **supply secured** to double; FY2028 is ~$230B ("double again") with supply characterized as secured for that target as well. The crucial qualifier — also call-only — is that **demand for FY2027 already exceeds the $115B outlook**; Broadcom is not sandbagging a bullish number for optics, it is capping the public target at what packaging/fab/power can deliver. Aggregate forward demand across six XPU customers is framed at ~30 GW of compute capacity, mapping to revenue above the disclosed targets (TheStreet via TechTimes). Binding constraints named by Tan: 3nm leading-edge wafers, CoWoS (TSMC ~90% AI-scale capacity; sold out through 2026 into 2027; 52–78 week lead times; ~35k→130k units/month late-2024 to end-2026 still short), HBM (~90% of 2025 global supply consumed by AI chips per Epoch AI via TechTimes), plus power, land, and system components. Q4 capex rises to $1.4B toward Singapore substrate capacity and indium-phosphide for co-packaged optics. AI networking (Tomahawk 6 / Ultra, PCIe, optical DSPs/lasers/CPO) grew >2.5× YoY. After-hours tape still sold the ~$230M Q4 total miss — StoneX's Cody Acree: beat-and-raise magnitude "not quite enough" for a name this AI-levered — which is the same expectations-trap the earnings stub already mapped, not a rejection of the out-year roadmap.

## Evidence

### Call-only disclosures (the reason this note exists)

| Item | Figure | Tag |
|---|---|---|
| Anthropic rank | On track to become Broadcom's **largest XPU customer in 2027** and sustain that in **2028** (overtaking Google) | [web: techtimes.com / Benzinga transcript] |
| Anthropic GW path | 1 GW Ironwood in 2026; +5 GW TPU v8i in 2027; +10 GW line of sight in 2028 | [web: techtimes.com] |
| OpenAI rank | On track as **second-largest** XPU customer in 2027; Jalapeño shipping in Q3 | [web: techtimes.com / Benzinga] |
| Jalapeño vs NVDA | Tan: Jalapeño outperforms Nvidia Grace Blackwell for OpenAI inference; gen-2 in development, gen-3 outlined | [web: techtimes.com] |
| Meta MTIA | Production shipments of latest MTIA begin Q4; inference + recommendation | [web: techtimes.com] |
| Six-customer scale | "Four of our six customers will grow to enormous scale" — Tan | [1×: Investing.com via techtimes.com] |
| FY2026 AI | Raised to **$58B** (from $56B); +186% YoY | [web: techtimes.com / Benzinga] |
| FY2027 AI | **~$115B**; supply secured to double; demand already **exceeds** this outlook | [web: techtimes.com / Investing.com] |
| FY2028 AI | First public line of sight **~$230B** ("double again"); supply characterized as secured | [web: techtimes.com] |
| Aggregate XPU demand | ~30 GW across six customers — maps above disclosed $ targets | [1×: TheStreet via techtimes.com] |
| Remarks vs Q&A | $115B / $230B delivered in **prepared remarks**, not analyst Q&A | [web: techtimes.com] |
| Google still large | Long-term Google TPU deal covers "multi-tens of billions of dollars" annually for several years; primary-partner lock not broken | [web: techtimes.com / FAQ] |

### Technical / supply-chain color from the same call wrap

| Item | Figure | Tag |
|---|---|---|
| Ironwood v7 | High-volume Q3 deliveries to **Google and Anthropic simultaneously** | [web: techtimes.com] |
| TPU v8i | Production shipments begun; more memory/bandwidth than Ironwood; inference-designed | [web: techtimes.com / Alphastreet] |
| v8i vs Vera Rubin | Tan: "comparable to, if not surpasses" Nvidia Vera Rubin (volume ~2027+) | [web: techtimes.com] |
| v8i vs MediaTek v8T | Broadcom ramping v8i ahead of MediaTek's competing v8T (initiated earlier) | [1×: Benzinga via techtimes.com] |
| Binding constraints | 3nm wafers, CoWoS, HBM, power, land, system components | [web: techtimes.com / Yahoo Finance] |
| CoWoS | ~90% TSMC AI-scale share; sold out through 2026 into 2027; lead times 52–78 weeks; 35k→130k wpm still short of demand | [web: Epoch AI via techtimes.com] |
| HBM | AI designers consumed ~90% of 2025 global HBM supply | [web: Epoch AI via techtimes.com] |
| Q4 capex | $1.4B — Singapore substrates + InP for co-packaged optics | [web: Benzinga via techtimes.com] |
| AI networking | Tomahawk 6 / Ultra ramping; AI networking revenue >2.5× YoY | [web: techtimes.com] |
| XPU switching cost | 1–2 chip generations / 3–5 years of roadmap continuity to change design partner | [web: techtimes.com] |
| Inference cost claim | Midjourney: Nvidia GPU inference ~$2.1M/mo → Google TPU v7 ~$700k/mo (−65%) | [1×: TechTimes prior analysis cited] |
| Bookings color | >$30B AI-chip bookings from prior quarter alone (annualized > FY2025 AI revenue) | [1×: Reuters/KELO via techtimes.com] |
| AI semi TAM (RBC) | Could exceed $550B by 2028; $230B would be ~40% if it prints | [1×: RBC via techtimes.com] |

### Press-release context already in vault (not re-litigated)

| Item | Figure | Tag |
|---|---|---|
| Q3 AI / total / EPS | $16.7B AI; $29.59B total; $3.32 adj. EPS; AI ~56% of sales | [web: techtimes.com; vault: 2026-09-03 earnings note] |
| Q4 guide | Total ~$34.8B (~$230M light of ~$35.03B); AI $21.7B (+236% YoY) | [web: techtimes.com] |
| Software | Infrastructure software ~$8.75B (+29%); slight miss vs ~$8.82B | [web: techtimes.com] |
| FCF / cash | FCF $13.7B (46% of revenue); cash $24.0B after $5.6B debt paydown + $3.1B dividends | [web: techtimes.com] |
| After-hours | Down as much as ~6% AH on guide; StoneX Acree: beat/raise "not quite enough" | [web: techtimes.com / Yahoo Finance] |
| Prior earnings note gap | [[Research/2026-09-03 - AVGO - Q3 FY2026 Earnings AI Chip Sales Tripled - earnings]] had **zero** Anthropic mentions and **zero** $115B/$230B roadmap | [vault] |

## Contradiction Check
**Supports and upgrades** [[Theses/AVGO - Broadcom]] Insight #5 (six XPU customers / demand flywheel) and the Outstanding Q on whether the ">$100B" 2027 AI target is achievable: the call converts the floor into a specific **~$115B** with supply secured, adds a first **~$230B** FY2028 line of sight, and names Anthropic as the coming #1 XPU customer with a quantified GW ramp. That is the catalyst half yesterday's earnings stub explicitly said it **could not test**. It also **narrows Google-concentration risk** (the Macquarie June downgrade path the thesis still carries): Anthropic + OpenAI as #1/#2 in 2027 means forward AI revenue is less Google-single-threaded even while the multi-tens-of-billions Google TPU agreement and 2031 primary-partner lock remain intact. Binding-constraint language (CoWoS/HBM/power) **supports** the thesis framing that the 2027 number is supply-capped, not demand-capped — demand already exceeds $115B — which is bullish for durability and bearish for near-term beat-magnitude versus a Street that wants unconstrained upside every quarter.

**Does not break** Insight #3 (in-sourcing overstated): Google still co-designs Ironwood/v8i with Broadcom; Anthropic is consuming the **same** Google TPU architecture family via Broadcom, not standing up an independent foundry/IP stack. The Midjourney −65% inference-cost anecdote is single-source marketing color for the XPU-vs-GPU economics claim, not a thesis falsifier. **Does not** resolve Outstanding Q on Marvell competitive trajectory or Global 2000 VMware NRR; software +29% / VMware Private AI Cloud are restated color already partly in the Sep-1 Explore note and Sep-3 earnings stub. No AVGO `## Conviction Triggers` section exists, so nothing trips. Live Portfolio AVGO Medium sizing stays appropriate until a subsequent print shows Anthropic GW actually converting to recognized revenue at the stated cadence.

**Supports competitive geometry, does not award** [[Theses/MRVL - Marvell Technology]]: a Broadcom $115B→$230B AI roadmap is positive for the custom-silicon TAM MRVL rents seats in, and Tan's six-customer / four-at-enormous-scale language is consistent with Insight #1 (hyperscalers multi-source). It is **not** a Marvell Google MPU/TPU confirming disclosure and does **not** trip MRVL → HIGH (needs Marvell earnings / 8-K quality on a signed Google commercial seat). Dual-source Google risk to AVGO share (MediaTek v8T; Alchip "reportedly"; Marvell July commercial agreement) remains the Medium overlay — TechTimes even notes v8i shipping ahead of MediaTek's earlier-started v8T, which is Broadcom execution color, not a Marvell close-out.

**Challenges the zero-sum NVDA narrative, not the NVDA thesis.** [[Theses/NVDA - Nvidia]] already holds that custom ASICs and merchant GPUs are complementary fleets. Tan's Jalapeño > Grace Blackwell (OpenAI inference) and v8i ≥ Vera Rubin claims are Broadcom-call marketing on **customer-specific** inference ASICs; they do not print NVDA training share loss, data-center revenue miss, or CUDA moat break. Treat as more evidence that frontier labs (Anthropic, OpenAI) are verticalizing inference silicon while the merchant GPU stack still attaches networking and general training — consistent with AVGO Insight #1 (indispensable substrate, not Android-to-Nvidia's-Apple). Vera Rubin volume timing (~2027+) means the v8i comparison is aspirational until both ship at scale.

**Process / provenance caveats.** FourWeekMBA's same-day call read (optional second source) corroborates Anthropic-as-largest and the $115B/$230B raise, but **deliberately excludes** the GW capacity figures citing conflict with prior-call language and sourcing ambiguity — so the 1/5/10 GW path stays tagged to TechTimes/Benzinga and should be treated as call-color pending transcript confirmation, not as audited MW. Gigawatt ≠ revenue; conversion still runs through CoWoS/HBM/power. After-hours selloff on the $34.8B Q4 guide is the expectations trap already analyzed in the Sep-3 earnings note — not new demand destruction. No conviction or status change on AVGO, MRVL, or NVDA.

## Source Excerpts

> "The single most structurally significant statement from Wednesday's earnings call was not about the $230 billion fiscal 2028 target, striking as that figure is. It was that Anthropic is on track to become Broadcom's largest XPU customer in 2027, surpassing Google — and to hold that position through 2028, according to the Benzinga Q3 2026 earnings call transcript." [web: techtimes.com]

> "Hock Tan said Anthropic will deploy an additional 5 gigawatts of next-generation TPU v8i capacity in 2027 and that Broadcom has clear line of sight to deliver another 10 gigawatts in 2028. That progression — 1 gigawatt of Ironwood in 2026, 5 gigawatts of v8i in 2027, 10 more gigawatts in 2028…" [web: techtimes.com]

> "Full-year fiscal 2026 AI semiconductor revenue is now projected at $58 billion, up from the prior $56 billion guidance… For fiscal 2027, Broadcom has secured the supply to double AI revenue to approximately $115 billion. For fiscal 2028, the company has line of sight to double again to $230 billion — with supply secured for that target as well." [web: techtimes.com]

> "The crucial qualifier, stated plainly by Tan: demand for fiscal 2027 already exceeds the $115 billion outlook… Broadcom is not holding back a bullish forecast to be conservative. It is holding back a larger number because it has not yet secured all the supply chain capacity needed to deliver it." [web: techtimes.com / Investing.com]

> "OpenAI, whose first-generation Jalapeño accelerator Broadcom shipped during the third quarter, is on track to rank as the second-largest XPU customer in 2027… Tan said Jalapeño outperforms Nvidia's Grace Blackwell GPU for inference workloads… Broadcom and OpenAI are already in development on a second-generation chip and outlining a third." [web: techtimes.com]

> "Tan said it is \"comparable to, if not surpasses\" Nvidia's Vera Rubin GPU — the generation of Nvidia hardware that will not reach volume production until 2027 at the earliest." [web: techtimes.com / Alphastreet]

> "Anthropic is on track to become our largest XPU customer in 2027 and sustain that in 2028." — Hock Tan [2 sources: benzinga.com call recap; fourweekmba.com]

> "Broadcom is deploying 1 gigawatt of Ironwood capacity for Anthropic in 2026 and expects the AI company to deploy another 5 gigawatts of TPU v8i in 2027. The company sees an additional 10 gigawatts of potential Anthropic deployments in 2028." [web: benzinga.com]

> "He said two things that did not appear in the press release: first, that Anthropic is on track to become Broadcom's largest XPU customer in 2027 and to sustain that position in 2028… Second, that Broadcom now sees fiscal 2027 AI-semiconductor revenue of approximately $115 billion… and — for the first time on any call — a fiscal 2028 line of sight near $230 billion." [web: fourweekmba.com]

> "What is deliberately excluded from this analysis: the gigawatt capacity figures circulating from the transcript. The 2027 numbers match June's call language, other reporting conflicts on them, and they cannot be cleanly sourced to tonight's call alone." [web: fourweekmba.com]

Also reported by: [Benzinga — Hock Tan on Anthropic as largest XPU customer](https://www.benzinga.com/markets/tech/26/09/61594615/broadcom-ceo-hock-tan-anthropic-largest-xpu-customer-google-tpu-orders); [FourWeekMBA — Anthropic / $115B / $230B call follow-up](https://fourweekmba.com/ai-anthropic-broadcom-xpu-largest-customer-fy27-fy28/).
