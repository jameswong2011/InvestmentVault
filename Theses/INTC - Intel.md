---
publish: true
date: 2026-04-27
tags: [thesis, semiconductors, INTC]
status: active
conviction: low
sector: Compute & AI Compute Accelerators
ticker: INTC
source: Intel Q1 2026 earnings (April 23, 2026), Lip-Bu Tan turnaround strategy + Tesla 14A customer (April 2026), US government 10% equity stake (Aug 2025), Nvidia $5B investment (Sept 2025 / closed Dec 2025), SoftBank $2B investment (Aug 2025), web research April 2026
key_metrics_last_refreshed: 2026-12-31
quartr_id: 4689
---
> [!question] 2026-04-27 → Addressed 2026-04-27
> **Prompt:** *What are the likely yield achievements for 18A and 14A. Will Intel be at a structural disadvantage vs. TSMC 2nm and be a second source supplier when TSMC is unable to fulfil orders due to capacity issues.*
>
> **Response:** 18A entered HVM at ~65–75% — at the survival threshold, ~10pts behind mature TSMC N2 (~90%+) — and 14A is a 2028–2029 binary parallel to TSMC A14, conditional on customers beyond Tesla committing by H1 2027. The TSMC-overflow framing fails empirically: MSFT/AWS/Tesla anchor Intel for geopolitical and capacity-hedge reasons (CHIPS Act + 10% gov stake + Secure Enclave), not because TSMC is full — Apple owns ≥50% of N2 and NVDA owns A16 exclusively, but the marginal ASIC customer still has 20–30% TSMC allocation room. Intel is structurally a second-source whose margin ceiling (Samsung SF2 -33% wafer pricing, GloFo exited leading-edge 2018, Samsung Foundry sub-$20B EV) is locked in by the CHIPS 50.1% IFS ownership rule preventing the GloFo-style pure-play spin. Full analysis: §Industry Context → Yield trajectory and the structural second-source role.

> [!question] 2026-04-27 → Addressed 2026-04-27
> **Prompt:** *What is Intel's advanced packaging capabilities/prowess with Foverous and similar technologies - both in terms of yield and also in terms of product specs. Can they simply be an advanced packaging foundry if their primary die manufacturing yield is unable to be competitive.*
>
> **Response:** Foveros + EMIB are architecturally competitive with CoWoS (BESI hybrid bonding tooling, capacity scaling +150%/+30% in New Mexico through 2027, some external CoWoS designs port to Foveros without modification, Meteor Lake was the first high-volume hybrid-bonded client product), but no public Foveros step-yield data exists. The pure-packaging-foundry pivot is foreclosed by three structural constraints: (i) no external customer publicly uses Intel for packaging-only without die manufacturing — TSMC bundles wafer + packaging contractually; (ii) the CHIPS-Act 50.1% IFS rule prevents standalone packaging spinout for 5+ years; (iii) the customer-trust constraint — anyone willing to ship primary IP to Intel for packaging is willing to fab there, and vice versa. Foveros functions as a competitive moat for Intel-fabbed silicon, not a standalone external-revenue stream; pure-packaging revenue stays <$1B/year through 2028. Full analysis: §Industry Context → Advanced packaging: Foveros as competitive moat, not standalone differentiator.

# INTC: Intel

## Summary


Intel Foundry reported $6.7bn of Q3 segment revenue, up 58%, while Intel also reported its strongest datacentre revenue growth in 15 years. Much foundry activity is supplied to Intel’s own product groups; strong Xeon demand can improve fab utilisation without showing that an external customer will entrust its main production design to Intel rather than TSMC. [Intel Q3 results](https://www.intc.com/news-events/press-releases/detail/1786/intel-reports-third-quarter-2026-financial-results).

### Earlier underwriting and evidence

Intel under Lip-Bu Tan (CEO since March 2025) is the most consequential turnaround story in semiconductors, and the market has rerated another 30–60% on top of the earlier rally. The stock closed ~$109 May 9 inside a 52-week range of $18.97–$133.48 against a $585–628B market cap (data-provider variance post Nvidia/SoftBank/USG issuance), trading at ~117x forward P/E vs TSMC 22x and AMD 45x. Q1 2026 printed $13.58B revenue (sixth consecutive beat, +7% YoY) and $0.29 non-GAAP EPS (+123% YoY) on 41.0% non-GAAP gross margin (+180bps) and 12.3% non-GAAP operating margin (+690bps); GAAP EPS was $(0.73) after a $4.07B Mobileye goodwill impairment. Q2 2026 guidance bracketed $13.8–14.8B revenue (consensus $13.06B) with $0.20 EPS vs consensus $0.06: magnitude of the beats is the principal sentiment-positive datapoint. CFO Zinsner disclosed at Q1 that 18A yields are tracking to hit the year-end-2026 cost target by mid-2026 (two quarters ahead of plan, ~7%/month gain per Pitzer RBC TMT Nov 2025); revised EMIB external packaging revenue guidance from "a few hundred million" to >$1B annually per customer ("close to closing some deals that are in the billions", Morgan Stanley TMT, March 2026). Apple preliminary multi-year 14A deal reported by WSJ May 8 catalyzed a 14% single-day rally. The bull narrative is now comprehensive: 18A entered HVM Oct 2025 with Microsoft Maia 2/3 ("Griffin") on 18A/18A-P under a $15B contract + AWS AI Fabric; Tesla committed to 14A in April 2026 (Terafab, 2029 first volume); Nvidia took a $5B equity stake (4.4%) in December 2025 for Xeon-6-as-Vera-Rubin-NVL72-host-CPU; SoftBank took $2B at $23 (Aug 2025); the US government holds 10% (433.3M shares at $20.47, $8.9B basis) plus a 5-year warrant for 5% additional shares at $20; agentic-AI CPU TAM expansion + ASIC revenue >$1B run-rate (doubled YoY Q1 2026) reframe DCAI as AI infrastructure; Intel closed the $14.2B buyback of Apollo's 49% Fab 34 (Ireland) minority on April 1, 2026 funded $7.7B cash + $6.5B new debt. The non-consensus tension intensifies as the rally extends. The Jaykihn leak (April 2026) shows Diamond Rapids slipped from 2026 to mid-2027, ceding another full P-core server cycle to AMD Venice (Zen 6, TSMC N2, on track 2026) while Intel's first competitive SMT-restored P-core Xeon (Coral Rapids) does not arrive until mid-2028; AMD took record Q4 2025 server share at 28.8% units / 41.3% revenue (Mercury), first quarter ever above 40% with a 12.5-point unit-vs-revenue gap signalling AMD wins the highest-margin SKUs. >90% of Intel's own Nova Lake (2027 client) is on TSMC N2 per SemiWiki/Mark Webb, confirming Zinsner's prior Citi admission that Intel "will be putting products on TSMC, you know, forever, really"; External Foundry Q1 2026 was $174M (up from $31M Q1 2025) vs internal $5.2B, so external is still 3.2% of segment revenue. A new shareholder lawsuit (Paisner, filed March 2025, Bloomberg Law coverage, names Lutnick + Yeary) seeks to void the USG 10% stake on fiduciary-breach grounds tied to Trump's August 7, 2025 demand for Tan's resignation: remote but discrete legal overhang. Sell-side consensus target sits at ~$66 (range $25–$118); HSBC's $95 (the most bullish target) is ~15% below the May 9 close; SOTP arithmetic yields $43–73/share, lower-bound 60%+ below current. The 117x forward multiple at ~$110–130 implies $1.20–1.50 2028 EPS, requiring DCAI 15–20% sustained growth + foundry op-margin breakeven + 35%+ gross margin: a near-perfect outcome path. Conviction medium with bearish lean strengthening: government backstop still bounds downside but the additional 30–60% rally has pushed the valuation gap to its widest of the cycle; the first execution stumble (18A yield disappointment, an IFS customer slip, Diamond Rapids further delay) now compresses the multiple from a 117x base, with the AMD 50% server-share trigger likely arriving sooner given the 41.3% Q4 2025 print.

---

## Key Non-consensus Insights

- **The US government's 10% stake is a structural constraint disguised as a backstop, and the constraints are more binding than the implicit-put is valuable.** Market consensus reads the Aug 2025 stake (433.3M shares at $20.47 = $8.9B, funded by $5.7B unpaid CHIPS grants + $3.2B Secure Enclave) as a strategic floor: Intel cannot fail because the US needs a domestic leading-edge fab. This is partly true, but the conditions attached eliminate the highest-value capital-allocation option: a 5-year warrant for an additional 5% of shares at $20 if Intel sells majority control of its foundry, plus a contractual requirement that Intel maintain at least 50.1% ownership of Intel Foundry if it spins it off into a private company (no third party can hold 35%+ unless Intel stays largest shareholder if IFS goes public). The optimal capital structure for Intel, a pure-play foundry spin-off à la GlobalFoundries (2009), is foreclosed for the next 5 years. The market is paying a "synergy premium" of $130–180B (current EV ~$414B vs SOTP ~$230B at peer multiples) for an integration that the structural design conflict (Intel Products competing with Intel Foundry's external customers like Nvidia, AMD, Apple) actively destroys. The implicit put protects against zero; it does not add value above survival.

- **Intel's "AI CPU inflection" narrative is directionally correct but Intel is the structurally weakest x86 vendor at the inflection it's celebrating.** Lip-Bu Tan's framing on the Q1 2026 call, "the CPU is reinserting itself as the indispensable foundation of the AI era", is supported by independent evidence (Georgia Tech/Intel paper Nov 2025 v2: tool processing on CPUs accounts for 50–90% of total agentic workflow latency; Dylan Patel April 2026: CPUs "completely sold out" via RL environments + AI-generated code deployment). The market is buying the narrative without inspecting the product. Intel's response, Diamond Rapids, removed SMT, leaving 192 cores = 192 threads, a regression versus the older Granite Rapids' 128c/256t. AMD Venice Dense ships 256 Zen6c cores with SMT for 512 threads, a 2.7x thread-density advantage on the precise workload (agentic action: parallel sub-agent execution + tool-call throughput) the inflection rewards. Per Vik Sekar's 9-metric scoring framework (April 2026), Diamond Rapids scores 3/3 (mediocre at both reasoning and action) versus Vera 5/2 (reasoning) and Venice Dense 3/5 (action). Intel cancelled the 8-channel Diamond Rapids-SP, stranding mainstream Xeon on Granite Rapids until Coral Rapids restores SMT (no disclosed date; 2027+ at earliest, more likely 2028). Intel benefits quantitatively least from CPU TAM expansion among x86 vendors; the market is pricing Intel as if it benefits most.

- **The marquee foundry customer wins are loss-leaders, and the highest-profile cap-table partner (Nvidia) is buying x86 supply rather than foundry capacity.** IFS Q1 2026: $5.4B revenue, $2.4B operating loss = -44% operating margin; most revenue is internal Intel Products consuming Intel Foundry capacity at transfer pricing. External revenue is sub-billion at quarterly cadence. The disclosed external "lifetime deal value" of $15B+ is a multi-year cumulative number, not a 2026 revenue commitment. Decomposing the marquee wins: (i) Nvidia tested 18A for primary GPU dies and explicitly stopped; only Feynman 2028 supporting silicon (I/O dies) is committed to 18A or 14A; the $5B Nvidia equity stake (Dec 2025, 4.4%) is principally a guaranteed x86 supply agreement under which Intel builds Nvidia-custom x86 CPUs for NVIDIA AI infrastructure, hedging Nvidia's Vera ARM CPU and freeing it from Apple-controlled M-series; (ii) Apple is considering 14A only for entry-level M-series; A-series and Pro/Max/Ultra remain TSMC; (iii) Microsoft Maia 2 and AWS AI Fabric are the legitimate 18A wins, but contribution to 2026-2027 IFS revenue is fractional relative to the loss base; (iv) Tesla "Terafab" 14A win (April 2026) is the first true external 14A customer but is a single-anchor commitment with 2028 first-revenue. The market reads the customer roster as TSMC-style validation; it is closer to Samsung Foundry's single-anchor structural risk profile (Samsung's Tesla AI6 $16.5B is a 2028 event with $20B Foundry standalone EV). IFS is years from breakeven and one major customer slip from credibility collapse.

- **IDM 2.0 is structurally broken, neither pure-foundry (TSMC) nor pure-fabless (NVDA/AMD), and the half-pivot creates worst-of-both economics that the market still values as a single business.** Morris Chang's 1987 founding insight at TSMC was that fabless companies wouldn't trust IDMs with their designs because IDMs compete for the same end markets, so the pure-play foundry exists to eliminate that conflict. Intel under Lip-Bu Tan retains the IDM structure (Intel Products + Intel Foundry under one corporate umbrella) while attempting to win external foundry customers (Nvidia, Microsoft, AWS, Google, Apple, Tesla) who simultaneously compete with Intel Products in their own product lines. Each external customer must trust Intel not to (a) prioritize Intel Products' wafer allocation under capacity constraint, (b) leak IP across the IFS / Products firewall, or (c) intentionally degrade their product roadmap to favor Intel's own. This trust constraint is what kept IBM Microelectronics, GlobalFoundries pre-spinoff, and Samsung Foundry sub-scale, and there is no historical example of a leading-edge IDM successfully running a credible external foundry while competing with foundry customers. The CHIPS Act 50.1% ownership rule prevents the structural fix. The market values Intel as one integrated business at ~$414B EV; pure-play SOTP arithmetic suggests IFS standalone is worth <$30B (Samsung Foundry standalone is <$20B EV per the foundry sector note; Intel has more 18A external commitment than Samsung but more legacy losses) and Intel Products at peer multiples (~$200–250B at AMD-style 25–30x forward earnings on stable cycle). The implied $130–180B "synergy premium" is the market's bet that the structural conflict resolves itself, a bet contradicted by 30+ years of foundry-industry history.

- **The 74% YTD rally + Q1 +24% reflects sentiment normalization from oversold conditions and a decisive narrative shift rather than earnings inflection, and a 145x forward P/E embeds execution that the structural product positioning won't deliver.** Intel exited 2025 at depressed levels reflecting balance-sheet stress, foundry losses, AI-narrative absence, and management transition. The 2026 rerating layered five sentiment-positive events: (1) US government 10% stake (Aug 2025) eliminated insolvency tail; (2) SoftBank $2B + Nvidia $5B private placements provided cap-table validation; (3) Lip-Bu Tan's $10B cost-reduction program + Altera 51% sale to Silver Lake ($4.46B) + Mobileye stake drawdowns ($1B+) restored balance-sheet narrative; (4) 18A entered HVM Oct 2025 with Microsoft + AWS anchors; (5) Q1 2026 earnings beat (revenue +900bps above guide; gross margin 41% vs guidance ~35%; sixth consecutive beat). Each event is real and incrementally positive. But the compound move (~145x forward P/E, ~$414B market cap) requires the next layer: 18A reaching profitable yield by end-2026, 14A external customer scale by 2028, AI CPU competitive return via Coral Rapids by 2028. The compound probability of all three landing on schedule is materially below market-implied. The first execution stumble (18A Q4 2026 yield disappointment, an IFS customer slip, or AMD EPYC crossing 50% server share) triggers a 30–40% multiple compression because the rerating wasn't earned by current cash flow but by forward-looking execution narratives that compound across 24+ months.

## Outstanding Questions

- **Does 18A reach profitable yield by end-2026, or does foundry remain a $5–10B annual operating-loss drag through 2027?** 18A entered HVM Oct 2025 with yields below profitable thresholds. Q1 2026 management commentary: "tracking better than earlier expectations" but no specific yield numbers disclosed. Reference points from the foundry sector note: TSMC N2 90%+ mature / 65–80% ramp; Samsung SF2 55–60% (below 65–70% survival threshold per industry consensus); SMIC N+2 15–46%. Intel 18A reportedly entered 2026 at 65–75% per a Nov 2025 report, improving ~7%/month. To deliver IFS breakeven in 2027 (CFO Zinsner Q1 2026: "meaningful improvement in margins for 2026" but breakeven not committed), 18A needs to reach 75%+ by mid-2026 and 80%+ by end-2026. A miss extends foundry losses into 2028, deferring the SOTP-justifying narrative by 12–18 months and likely triggering the multi-billion goodwill-write down that Wall Street has not yet modeled.

- **Does the Tesla 14A "Terafab" customer commitment convert to material 2027–2028 revenue, or is it a single-customer wager comparable to Samsung's Tesla AI6 dependency?** Tesla committed to 14A in April 2026 per Trendforce reporting; Lip-Bu Tan indicated firm supplier decisions for 14A "in the second half of this year… extending into the first half of 2027." But Intel has explicitly stated it may slow or cancel 14A development if it fails to land additional major external customers, meaning a Tesla single-anchor scenario does not save 14A. Samsung's Tesla AI6 deal (Taylor TX, $16.5B through 2033) is the closest comparable; Samsung Foundry standalone EV is <$20B despite that anchor. What is the take-or-pay structure of the Intel-Tesla deal? What 2027 IFS revenue is contractually firm under the partnership? If <$1.5B, IFS scale economics don't work even with 14A ramping.

- **Is the Nvidia $5B Intel investment principally an x86 supply guarantee (benefiting Intel Products) or a foundry capacity reservation (benefiting IFS)?** The Sept 2025 announcement and Dec 2025 closing structured the partnership around (a) Intel building NVIDIA-custom x86 CPUs for AI infrastructure platforms (Intel Products revenue) and (b) Intel building x86 SoCs with NVIDIA RTX chiplets for personal computing (Intel Products revenue). Nvidia's Feynman 2028 GPU primary dies remain at TSMC; only supporting I/O silicon may go to Intel 18A or 14A (IFS revenue). The cap-table position grants strategic validation but unclear foundry capacity commitment. Quantifying: under what 2027–2028 IFS-revenue range is the Nvidia partnership a transformational foundry win versus a customer-contract dressed up as equity?

- **Can Lip-Bu Tan complete the strategic divestiture sequence (further Mobileye reduction, possible additional Altera reduction, possible further non-core asset sales) without revealing strategic weakness that triggers customer flight?** Altera 51% sale (~$4.46B to Silver Lake) and Mobileye stake reductions (88% → ~80%, ~$2B realized) are demonstrable cost-discipline moves. Mobileye remaining stake is ~$12B at current ~$15B Mobileye market cap; further monetization is plausible but each divestiture also signals capital constraint. At what point does "right-sizing" become "fire sale" in customer perception? IFS customers (Microsoft, AWS, Tesla, Google in pipeline) need confidence Intel will fund 14A development through 2028+ to commit; visible balance-sheet stress could trigger customer hedging back to TSMC/Samsung.

- **How exposed is Intel to AI-cycle deceleration risk?** Per [[AI Bubble Risk and Semiconductor Valuations]]: J.P. Morgan estimates AI revenue must reach $650B annually "into perpetuity" by 2030 to justify current capex; Bain identifies a $2T revenue gap; 60% of enterprise GenAI spending still comes from "innovation budgets" (experimental, not permanent); 95% of organizations report zero return on $30–40B collective enterprise GenAI investment. Intel's CPU-as-AI-infrastructure narrative depends on agentic workloads scaling fast enough to inflect server CPU TAM in 2026–2027. If AI capex moderates 20–30% in 2027 (Bain/JPM tail scenarios), Intel's primary product roadmap (Clearwater Forest, Diamond Rapids, Jaguar Shores) all face deferred demand AND foundry external customers (Microsoft Maia 2, AWS AI Fabric) reduce wafer commitments. Intel is structurally more exposed to this scenario than TSMC (which has Apple as anchor) or NVDA (which has the dominant AI workload regardless of capex scale).

- **Does the agentic-AI CPU TAM expansion benefit Intel given Diamond Rapids' SMT removal regression AND the Apr 2026 Jaykihn leak slipping Diamond Rapids to mid-2027?** Per [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]: AMD Venice Dense scores 5/5 on action workloads (256c, 512 SMT threads, 1GB L3, x86 ISA), Nvidia Vera scores 5/2 (reasoning), Intel Diamond Rapids scores 3/3 (mediocre at both ends). The Diamond Rapids slip (2026 → mid-2027) leaves Clearwater Forest E-cores as Intel's only new high-end socket in 2026 versus AMD Venice (Zen 6, TSMC N2) shipping on schedule; Coral Rapids SMT restoration moves to mid-2028, a ~24-month gap with no competitive Intel P-core response. AMD already printed **41.3% Q4 2025 server revenue / 28.8% units (Mercury, first quarter ever above 40%, 12.5-pt quality-of-share gap)**; 50% by mid-2026 is now a base case, not a 2026 year-end tail. If AMD compounds past 50% before Coral Rapids ships in mid-2028, the share-loss compounds for ~20 quarters and becomes structural rather than cyclical. What's the concrete product roadmap (Coral Rapids architectural disclosure, firm ship date, SMT/threading restoration commitment) that Intel can credibly communicate to halt the share trajectory before 2028?

- **What is the realistic SOTP value of Intel after IDM 2.0 stabilizes, and does the CHIPS-Act 50.1% IFS ownership rule destroy the SOTP optionality the market is implicitly pricing?** Pure-play arithmetic: IFS standalone <$30B (anchored against Samsung Foundry <$20B with similar yield trajectory and stronger anchor). Intel Products at peer multiples (AMD-style 25–30x forward) on $40B 2027 revenue at 30%+ operating margin: ~$200–250B. Mobileye stake (~80% of $15B market cap) ~$12B. Other (Altera residual 49% stake, IP, real estate): ~$10–15B. Sum: ~$250–305B. Current EV ~$414B implies $110–165B "synergy premium." The CHIPS-Act 50.1% rule prevents the optimal restructuring (IFS pure-play spin) for the next 5 years minimum. If the synergy premium does not deliver, multiple compression to SOTP equilibrium implies 25–35% downside.

- **Does the Falcon Shores cancellation + Jaguar Shores rack-scale pivot represent strategic clarity (focus on what works) or strategic abandonment (giving up on AI accelerator merchant market)?** Gaudi 3 was the final Gaudi accelerator; Falcon Shores cancelled (became internal test chip per January 2025 announcement); Jaguar Shores 2026 is Intel's only forward AI accelerator path: a rack-scale design with silicon photonics interconnects, HBM4 from SK Hynix, carrying the Gaudi brand. Compare to AMD's MI400/MI450/MI500 roadmap with explicit OpenAI 6GW + Meta 6GW commitments (12GW signed in 5 months). Intel's AI accelerator TAM participation is now bounded entirely by Jaguar Shores execution. If Jaguar Shores ships in 2026 and captures even 1–2% of merchant AI accelerator share by 2028, that is incremental upside to current expectations (which model zero). If Jaguar Shores slips or underperforms, Intel is structurally absent from the merchant AI accelerator market, leaving Intel's AI exposure entirely through (a) CPU expansion (Diamond Rapids/Coral Rapids, structurally weakest) and (b) IFS wafer share (largest single dollar opportunity but via subsidized losses through 2027).

## Business Model & Product Description

### The conceptual architecture: a pivot from monopolistic IDM to a hybrid IDM-foundry that is structurally novel and structurally fragile

For 50 years Intel was the canonical Integrated Device Manufacturer: design, manufacture, and sell its own chips, captive process technology, vertically integrated end-to-end. The model worked because (a) CPU manufacturing was the dominant value-chain bottleneck, (b) Intel's process leadership through 22nm gave the company a 1–2 node lead vs all competitors, and (c) x86 ISA + IBM PC standardization locked in distribution. From 2015 onward each pillar eroded: Intel missed 10nm HVM (originally 2016, shipping 2019); Apple silicon proved ARM could deliver superior perf/watt at TSMC; AMD's Zen architecture on TSMC N7/N5/N3 broke Intel's process moat; hyperscalers shifted from CPU-centric to GPU-centric compute architecture. By 2024 Intel had simultaneously fallen behind in process (TSMC N3/N2), fallen behind in design (AMD Zen 5/6 + Apple M-series + Nvidia Grace), and become structurally absent from the AI accelerator market (Falcon Shores cancelled).

The Lip-Bu Tan IDM 2.0 strategy (consolidating Pat Gelsinger's earlier framework) is to bifurcate the company internally: Intel Products designs CPUs and Jaguar Shores accelerators; Intel Foundry (IFS) operates the fabs and serves both Intel Products as a captive customer and external customers (Microsoft, AWS, Tesla, Apple, Nvidia) as a merchant foundry. The structural innovation is internal transfer pricing: Intel Products pays Intel Foundry market-equivalent rates for wafers, exposing the true economics of each segment. The structural fragility is that Intel Products competes with Intel Foundry's external customers in their own product categories: Nvidia (GPUs/CPUs), AMD (CPUs), Apple (CPUs/SoCs), Microsoft (Maia AI accelerators competing with Jaguar Shores), AWS (Trainium/Graviton).

The closest analogy is Samsung, which has run an IDM-foundry hybrid for 20 years and earns a sub-foundry valuation (Foundry standalone EV <$20B) precisely because external customers cannot fully trust an IDM. The market values Intel as if it can solve a structural conflict that Samsung never solved.

### Product architecture

Intel's portfolio operates in five layers post the Lip-Bu Tan rationalization:

**1. Client Computing Group (CCG): x86 PC processors.** Panther Lake (Core Ultra Series 3, the first 18A client product) shipping at scale Q1 2026 with broad availability January 2026; positions Intel for the AI PC category against Apple silicon and AMD Ryzen AI. Nova Lake 2027 follow-on. Revenue: ~$8B/quarter, declining low-single-digit on PC TAM normalization, partially offset by AI PC ASP uplift.

**2. Data Center & AI (DCAI): server CPUs and the cancelled AI accelerator program.** Granite Rapids (current generation, P-cores) shipping; Clearwater Forest (Xeon 6+ E-cores, 18A-based, 288 cores, 17% IPC uplift) launching H1 2026; Diamond Rapids (P-cores, 192 cores, SMT removed, a regression vs Granite Rapids on thread density) **slipped from 2026 to mid-2027 per Apr 2026 Jaykihn leak (not officially confirmed by Intel)**. Coral Rapids (SMT restored) targeted mid-2028. Falcon Shores GPU/AI accelerator cancelled (became internal test chip Jan 2025); Jaguar Shores rack-scale architecture (silicon photonics interconnects, SK Hynix HBM4, Gaudi brand) replacing it for 2026 launch. Revenue: $5.1B Q1 2026 (+22% YoY) at 30.5% op margin, with ASIC revenue crossing **$1B run-rate (doubled YoY; +30% sequential)** for the first time. AMD EPYC server share now **41.3% Q4 2025 revenue / 28.8% units (Mercury, first quarter ever above 40%)**, on track to cross 50% in 2026 with no Intel P-core counter shipping until Coral Rapids mid-2028.

**3. Intel Foundry (IFS): external + internal foundry services.** 18A on Fab 52 Arizona (HVM Oct 2025, yields below profitable thresholds, "tracking better than earlier expectations" per Q1 2026). 18A-P (performance variant) launching 2026; 18A-PT scheduled 2028. 14A targeted 2028–2029 HVM with Tesla as first true external customer (April 2026 commitment); Lip-Bu Tan stated 14A could be slowed or cancelled if additional external customers don't commit by H1 2027. External customer roster: Microsoft (Maia 2 AI accelerator on 18A/18A-P), AWS (AI Fabric on 18A, multi-billion lifetime deal value), Google ("likely to follow"), Tesla (14A first customer), Apple (considering 14A for entry-level M-series only), Nvidia (Feynman 2028 supporting silicon only; primary GPU dies remain TSMC). Q1 2026: $5.4B revenue, $2.4B operating loss = -44% operating margin; majority of revenue is internal Intel Products at transfer pricing.

**4. Network & Edge (NEX): Altera (post-divestiture residual) + IoT + edge CPU.** Altera 51% sold to Silver Lake (April 2025) for $4.46B; Intel retains 49% with potential further reduction. NEX is positioned as Lip-Bu Tan's "edge AI" play, moving intelligence closer to end-user, leveraging x86 for industrial/automotive/telecom. Revenue: ~$2B/quarter, mid-single-digit growth.

**5. Mobileye (~80% stake remaining post Q1 2026 sales, market cap ~$15B → ~$12B Intel-attributable equity).** Autonomous-driving silicon and software. Strategic non-core asset; further stake reduction expected. Spun off via 2022 IPO; Intel has reduced from 88% → ~80% in 2025; further sales likely 2026–2027.

### Revenue segmentation by durability and growth profile

| Segment | Q1 2026 / TTM | YoY trajectory | Character | 5-year outlook |
|---------|---------------|----------------|-----------|-----------------|
| **Client Computing (CCG)** | ~$8B Q1 | Mid-single-digit +/- | Cyclical PC TAM with AI PC uplift | Low-single-digit growth, margin stable |
| **Data Center & AI (DCAI): CPU** | $5.1B Q1 (+22% YoY) | Recovering from trough | EPYC share-loss tail vs Clearwater Forest stabilization | Mid-single-digit growth if SMT restored 2028+ |
| **Data Center & AI (DCAI): Jaguar Shores** | $0 (2026 launch) | n/a | Single-product AI accelerator merchant share | $1–3B by 2028 if shipping; $0 if delayed |
| **Intel Foundry (IFS)** | $5.4B Q1 / $2.4B loss | -44% op margin | External customer scale-up; internal transfer-priced | Breakeven 2027 best-case, 2028–2029 base; standalone <$30B EV |
| **Network & Edge (NEX), incl. Altera 49%** | ~$2B Q1 | Mid-single-digit | Industrial/auto/telecom edge AI | Mid-single-digit growth at peer multiples |
| **Mobileye 80% stake** | n/a (equity) | Independent | Non-core monetization | Further stake reduction; ~$12B Intel-attributable |

**By durability of cash flow**:

- **Structural floor (~25–30% of EV)**: Government 10% stake ($8.9B at $20.47, ~$32B at current $82.73) + Mobileye stake (~$12B) + Altera 49% residual (~$5B) + real estate / IP. Asset-value bedrock irrespective of operational outcome.
- **Cyclical core (~50–55% of EV)**: CCG + DCAI CPU at peer multiples on stabilized cycle. ~$200–250B at AMD-style 25–30x forward earnings on $10–14B operating income.
- **Optionality (~15–25% of EV, currently overpriced)**: IFS external scale + Jaguar Shores AI accelerator + 14A wins. Each is a binary 2027–2028 outcome with execution risk; market values the bundle at $80–130B implied; pure-play arithmetic suggests $40–60B fair value.

### Go-to-market and competitive model

Intel sells through three channels:

**OEM channel**: Dell, HP, Lenovo, Asus, Acer for client; Dell, HPE, Supermicro, Lenovo, Inspur for server. The traditional Wintel + server-OEM stack. Margin-stable but share-eroding to AMD in server (**41.3% Q4 2025 revenue / 28.8% units, Mercury, first quarter ever above 40%; 50% baseline 2026** with no Intel P-core response until Coral Rapids mid-2028) and Apple in premium client.

**Hyperscaler direct**: Custom chip designs at scale: Nvidia x86 CPU partnership ($5B equity-linked supply agreement Dec 2025), AWS AI Fabric, Microsoft Maia 2 advanced packaging. The IFS-enabled channel that doesn't yet exist at material scale but could unlock $5–10B annual external foundry revenue by 2028 if 18A/14A yields and customer commitments compound.

**Government / sovereign**: US Department of Defense, intelligence community, allied governments (Five Eyes, NATO). Secure Enclave program ($3.2B) anchors classified-environment compute. Lower volume but strategic moat: only US-domiciled leading-edge fab.

The commercial innovation Lip-Bu Tan introduced is 'cap-table-linked supply commitments': Nvidia's $5B equity stake (Dec 2025) and SoftBank's $2B (Aug 2025) are converted-to-equity supply guarantees rather than mere capital injections. The structural predecessor is AMD's OpenAI 160M-share warrant; both vendors are converting customer commitments into equity alignment to lock in long-duration demand. Intel's version is more conservative (no warrant structure, straight common stock at fixed prices) but conceptually identical: trade equity for commercial commitment when the customer needs assurance and the issuer needs capital.

## Industry Context

### Intel's competitive position by product line

The competitive structure looks different in each of Intel's product lines, and the narrative-blending tendency of bull commentary obscures that Intel is winning in zero of them on a relative basis:

| Battle | Intel position | Competitive structure | Trajectory |
|---|---|---|---|
| **Server CPU (x86)** | #2 declining | Duopoly with AMD on track to cross 50% in 2026 | AMD EPYC **41.3% Q4 2025 revenue / 28.8% units** (Mercury, first quarter >40%); Diamond Rapids slipped to mid-2027 + SMT removal compounds AMD Venice Dense agentic-AI advantage; Coral Rapids mid-2028 = no competitive Intel P-core response for ~20 quarters |
| **Client CPU (x86)** | #1 declining | Triopoly with Apple silicon + AMD Ryzen | Apple ~25% premium PC; AMD 25%+ desktop/mobile; Intel ~50% but ASP-eroding |
| **AI accelerator merchant** | Absent | NVDA 75% + AMD 5–8% + ASICs 15–20% | Falcon Shores cancelled; Jaguar Shores 2026 launch is the only forward path |
| **Data Center GPU (general compute)** | Absent | NVDA monopoly; AMD secondary | Ceded entirely; no roadmap |
| **Leading-edge foundry** | #3 distant | TSMC 92% / Samsung 5% / Intel 2% of ≤7nm | 18A is first credible counter; needs Microsoft + AWS + Tesla + Google to materialize 14A breakeven |
| **Advanced packaging** | #2 emerging | TSMC monopoly at advanced; Foveros + EMIB at scale | Some customer designs ported CoWoS → Foveros without modification (positive signal); volume sub-scale vs CoWoS |
| **AI PC client** | Co-leader | Intel + AMD x86 vs Apple silicon vs Qualcomm Snapdragon X | Panther Lake (18A) is the first credible AI PC platform; competitive vs Ryzen AI but uncertain vs Apple M-series |
| **Edge AI / industrial** | Strong | Fragmented vs ARM / Nvidia Jetson / specialty SoCs | Lip-Bu Tan emphasis; smaller TAM; mid-single-digit growth |

### Value-chain leverage

| Layer | Who has leverage | Intel position |
|---|---|---|
| Fab capacity (leading-edge) | TSMC monopoly + Samsung secondary + Intel 18A emerging | Building leading-edge capability; 18A HVM 2025; 14A 2028 |
| Advanced packaging (CoWoS / Foveros / I-Cube) | TSMC monopoly + Intel Foveros emerging | Foveros is a credible secondary; capacity scaling +30–150% New Mexico |
| HBM supply | SK Hynix 57% + Samsung + Micron | Jaguar Shores using SK Hynix HBM4; subordinate to NVDA / AMD allocation |
| Process technology IP (EUV / High-NA / GAA / RibbonFET) | ASML monopoly upstream + IBM (Rapidus license) + Intel + TSMC + Samsung | First leading-edge foundry to deploy High-NA EUV (Twinscan EXE:5200B Dec 2024 for 14A); ahead of TSMC's multi-patterning posture |
| Software stack / x86 ISA | Intel + AMD cross-license (1980s IBM second-source) | Owns base x86 ISA; AMD owns AMD64 extension; mutual cross-license is foundation of x86 duopoly |
| Customer relationships (hyperscalers) | NVDA / AMD locked in via product; Intel building IFS via Microsoft + AWS + Google | Behind in product, building in foundry; cap-table-linked deals are the bridging mechanism |
| Government / sovereign | Intel uniquely positioned (US-domiciled leading-edge) | Strongest competitive moat; CHIPS Act + 10% gov't stake + Secure Enclave |
| Talent / engineering | NVDA + Apple + AMD have stronger CPU/GPU design talent magnet; Intel rebuilt foundry talent | Design talent flight 2018–2024; foundry talent rebuilt under Tan |

### Yield trajectory and the structural second-source role

**18A enters HVM at the survival threshold rather than the leadership threshold.** Intel 18A entered HVM October 2025 at ~65–75% yield per November 2025 industry reporting, improving roughly 7%/month. The entry point sits at or slightly above the 65–70% "viable for production" threshold the foundry industry uses; [[Sectors/Semiconductor Foundries|Samsung SF2]] at 55–60% sits below it and lost NVIDIA HBM qualification on the same gap; TSMC N2 entered ramp at 65–80% and reaches 90%+ at maturity. Intel Q1 2026 management commentary ("tracking better than earlier expectations") declined to disclose specific numbers, itself a signal that 18A is viable but not category-leading. To deliver IFS breakeven in 2027, 18A needs 75%+ by mid-2026 and 80%+ by end-2026. Even successful execution leaves Intel ~10 percentage points behind mature TSMC N2: higher per-wafer cost, higher ASP needed to break even, and a structural margin gap that compounds every node. TSMC has four years of compounded D0 reduction across N5 → N3 → N2; Intel restarted leading-edge yield learning at 18A after the 10nm/7nm decade-long stumble, and the gap to mature TSMC will not close on a single node.

**14A is parallel to TSMC A14 rather than a fast-follow.** TSMC A16 with Super Power Rail backside power targets late-2026 HVM with NVDA Feynman exclusive; TSMC A14/A14P targets 2028–2029. Intel 14A targets 2028–2029 HVM, parallel to TSMC A14 rather than behind it. Intel deployed High-NA EUV (Twinscan EXE:5200B in December 2024) ahead of TSMC's multi-patterning posture, giving 14A an architectural credibility advantage that 18A never had. But 14A is conditional: Lip-Bu Tan publicly stated 14A could be slowed or cancelled if additional external customers beyond Tesla do not commit by H1 2027. Base case: no yield disclosure for 14A before late 2027; bull case requires Apple, Nvidia, or Google committing to drive customer-funded process learning. The unpriced upside per the [[Sectors/Semiconductor Foundries|foundry sector note]] is asymmetric: if Intel/Samsung achieve cost-competitive 14A/SF1.4 ahead of TSMC A14, the 8-year TSMC node-leadership window compresses for the first time since 2018.

| Node | Status | Yield (entry) | Yield (mature target) | HVM date |
|---|---|---|---|---|
| [[Theses/TSM - Taiwan Semiconductor\|TSMC N2]] | HVM | 65–80% (ramp) | 90%+ | Q4 2025 |
| Intel 18A | HVM | 65–75% | 80%+ target end-2026 | Oct 2025 |
| Samsung SF2 | HVM | 55–60% | <65–70% threshold | 2024 |
| TSMC A16 | Targeted | n/d | n/d | Late 2026 (NVDA Feynman) |
| Intel 14A | Targeted | n/d | n/d | 2028–2029 (Tesla anchor) |
| TSMC A14 / A14P | Targeted | n/d | n/d | 2028–2029 |
| Samsung SF1.4 | Development | n/d | n/d | TBD |

**The "TSMC overflow second-source" framing does not describe the commits that actually landed.** Microsoft Maia 2, AWS AI Fabric, and Tesla 14A did not commit to Intel because TSMC was full. Apple holds ≥50% of 2026–2027 N2 allocation contractually; NVDA pre-booked A16 exclusively; the marginal hyperscaler ASIC customer at TSMC has 20–30% allocation room. The MSFT/AWS commits to Intel are geopolitical/capacity-hedge driven (CHIPS Act + 10% government stake + $3.2B Secure Enclave program) rather than pure overflow demand. Tesla 14A is a single-anchor commitment, the Samsung Tesla AI6 analogue, rather than a TSMC-can't-supply migration. The distinction matters because the second-source margin compromise becomes the structural ceiling on IFS economics: Samsung SF2 priced wafers at ~$20K vs TSMC N2 at ~$30K (33% discount) to buy re-qualification trials, the exact margin-destructive dynamic that produces IFS Q1 2026 -44% operating margin ($5.4B revenue / -$2.4B operating loss). Historical analogues are unambiguous: GlobalFoundries exited leading-edge in August 2018 (canceled 7nm); Samsung Foundry trades at sub-$20B EV despite the Tesla AI6 anchor; IBM Microelectronics consolidated into GlobalFoundries in 2014. None converted second-source positioning into primary-anchor economics. The CHIPS-mandated 50.1% IFS ownership rule for 5+ years prevents the GloFo-style pure-play spin that would unlock standalone foundry pricing power, leaving second-source positioning as a structural ceiling rather than a transitional state.

### Advanced packaging: Foveros as competitive moat, not standalone differentiator

**Foveros + EMIB capacity is scaling 30–150% in New Mexico and is architecturally competitive with CoWoS.** TSMC CoWoS scales 35K → 75K → 130K wpm (2024 → 2026 → 2027; research note carries a parallel 100K end-2026 figure with NVDA pre-booking 60–65% and AMD ~11%). NVDA pre-booked >50% of 2026 CoWoS at +20% pricing; the marginal AI customer is increasingly priced out. Intel Foveros (3D stacking) and EMIB (2.5D bridge) scale +150% and +30% respectively in New Mexico through 2027. Foveros Direct uses hybrid bonding ([[Theses/BESI - BE Semiconductor Industries|BESI]]-supplied tooling, same fundamental physics as TSMC SoIC); Intel deployed it earlier than TSMC at Meteor Lake, the first high-volume hybrid-bonded client product. Some external customer designs have reportedly ported from CoWoS to Foveros without modification, meaning Intel's packaging interface is functionally interchangeable for at least some workloads. BESI ships its hybrid bonding installed base across all major foundries (TSMC, Intel, Samsung, SK Hynix: 150+ systems across 18 customers), confirming Intel is a credible logic-foundry packaging participant at the architectural level.

**The "be a packaging-only foundry" pivot is not a real strategic option for Intel as currently structured.** Three reasons:

1. **No external customer publicly uses Intel for packaging-only without primary die manufacturing.** Design portability ≠ packaging-only contracts. CoWoS economics work because TSMC owns the wafer + packaging stack and prices the bundle; charging packaging-only economics at Foveros would require customers to bring TSMC-fab dies to Intel for assembly, which TSMC contractually discourages and fits poorly with TSMC's pre-booked 2026–2027 N2/A16 allocation pattern.
2. **The CHIPS-Act 50.1% IFS ownership rule prevents the cleanest version of this pivot**, carving out advanced packaging as a standalone subsidiary. For 5+ years Intel cannot let a third party hold >35% of IFS unless Intel remains the largest shareholder, meaning packaging-as-business-unit cannot be spun out to attract pure-packaging external customers under non-Intel-conflicted terms.
3. **Foveros yield is not publicly disclosed.** No vault source carries a Foveros step yield percentage. Hybrid bonding generally has lower step yield than 2.5D interposer, with queue-time contamination as the primary defect mechanism (per BESI hybrid-bonding research). Without published yield, hyperscaler RFP-grade commitments to use Foveros at scale require intensive customer-funded qualification cycles, exactly what limits sub-scale foundries from converting architectural credibility into anchor wins.

**Foveros is a competitive moat for Intel-fabbed silicon rather than a standalone external-revenue stream.** Microsoft Maia 2 and AWS AI Fabric use Foveros packaging on 18A because they are already on Intel for the wafer; the packaging is bundled, not separately competed. Pure-packaging external revenue is constrained to <$1B/year through 2028 in the base case, less than 10% of IFS revenue, and structurally bounded by the IDM 2.0 conflict (Intel Products' x86 SoCs consume Foveros capacity first under contention). The fallback narrative "Intel can be a packaging-only foundry if 18A yield disappoints" does not survive contact with the customer-trust problem: a customer willing to send dies to Intel for packaging-only assembly is structurally a customer willing to fab on Intel, and one not willing to fab on Intel is structurally not willing to send primary IP to Intel for packaging either. The packaging-only pivot is a hypothesis the market sometimes uses to justify IFS valuation in a yield-miss scenario; the structural plumbing forecloses it.

### Structural forces reshaping the industry

1. **AI workload bifurcation into reasoning vs action CPUs.** The Vik Sekar 9-metric framework (April 2026) revealed that agentic AI optimal CPU diverges along reasoning (Vera 5/2) vs action (Venice Dense 3/5) axes. Intel Diamond Rapids' 3/3 score positions it weakest at the inflection it claims to lead.

2. **Hyperscaler-enforced supplier diversification.** OpenAI 6GW + Meta 6GW + AMD warrant alignment ($44.5B cost-of-capital trade for $100B cumulative AI revenue) is the canonical example. Intel's analogous play is the Nvidia $5B + SoftBank $2B equity-linked supply commitment, a lower-magnitude version of the same structural shift.

3. **Geopolitical geography is now first-order.** CHIPS Act $52B + EU Chips Act €43B + Japan Rapidus ¥267.6B + Trump 2025 tariff regime have made US-domiciled silicon a strategic asset. Intel is uniquely positioned (only US-HQ leading-edge IDM); TSMC Arizona is 5–8% of capacity through 2030; Samsung Taylor delayed; Rapidus 2027–2028 pilot. The "silicon shield" of Taiwan has become a thesis-meaningful vulnerability per [[Research/2026-04-19 - TSM - Stress Test]].

4. **Foundry winners are anchor-customer-driven rather than technology-leader-driven.** Apple takes ≥50% of TSMC N2 allocation 2026–2027; NVDA pre-booked A16 exclusively; Tesla AI6 anchors Samsung; Microsoft + AWS + Tesla anchor Intel 18A/14A. Each non-TSMC foundry survives on 1–2 anchors; any single anchor loss is existential. Intel's Microsoft Maia 2 + AWS AI Fabric + Tesla 14A is roughly 3 anchors, comparable to Samsung but with less per-anchor commitment than Samsung's Tesla AI6 $16.5B.

5. **AI capex is the demand cycle for foundry.** Hyperscaler 2026 aggregate capex ~$400–450B with majority on AI silicon. Intel is structurally exposed to this cycle in two directions: (a) IFS revenue depends on hyperscaler external foundry commits (Maia, AI Fabric); (b) Intel Products DCAI revenue depends on agentic-AI CPU TAM expansion. AI cycle deceleration hits Intel doubly.

### Where consensus is wrong (the non-consensus competitive frame)

The market frames Intel as a turnaround with AI optionality. The competitive reality is that Intel is behind on every front: server CPU vs AMD, client CPU vs Apple+AMD, AI accelerator vs NVDA+AMD, foundry vs TSMC. The thesis case is that the combination of being on every front with a credible 18A foundry process, government backing, and a competent CEO produces a recovery, but the recovery is from a deep hole and the market is pricing it as if the recovery is already complete.

The structural conflict (IDM running merchant foundry while competing with foundry customers) has no historical precedent of working at scale; Samsung is the canonical failure case. Intel is now executing the playbook better than at any point in the last decade, and that still only defers the structural conflict rather than eliminating it.

## Key Metrics

**9 December review.** [INTC price history](https://finance.yahoo.com/quote/INTC/history/): USD 55.35 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/INTC/financials/), twelve months to 2026-09-30: operating revenue USD 59.9bn, operating income USD 6.03bn (10.1% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/INTC/cash-flow/) was USD 3.77bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$309B | Post NVDA/SoftBank/USG issuance; May 2026 |
| Share Price (May 9, 2026 close) | ~$109 | 52-wk range $18.97–$133.48; +30–60% above thesis-date $82.73 |
| Shares Outstanding | ~5.03B | Diluted; ~5.16B fully-diluted incl. warrants |
| EV/Revenue (TTM) | ~5.6x | TTM revenue ~$55B; EV ~$555–600B |
| EV/EBITDA NTM | ~25.8x | vs TSMC 13.1x |
| Forward P/E | ~32.8x | vs TSMC 22x, AMD 45x |
| Sell-side consensus target | ~$66 (range $25–$118) | ~50% below current; HSBC $95 (most bullish) still ~15% below May 9 close |
| SOTP fair value (illustrative) | $43–73 / share | Products 4–6x 2027E ($180–270B) + Foundry 2–5x + asset value ($40–100B) + Altera 49% (~$4B) + Mobileye residual (~$1B) − net debt; 60%+ below current at lower bound |
| Q1 2026 Revenue | $13.58B (+7% YoY) | Sixth consecutive beat |
| Q1 2026 non-GAAP Gross Margin | 41.0% | +180bps YoY |
| Q1 2026 non-GAAP Op Margin | 12.3% | +690bps YoY |
| Q1 2026 non-GAAP EPS | $0.29 | +123% YoY (vs $0.13) |
| Q1 2026 GAAP EPS | $(0.73) | Incl. $4.07B Mobileye goodwill impairment |
| Q2 2026 Guidance | Rev $13.8–14.8B (cons $13.06B); GM 39%; EPS $0.20 (cons $0.06) | Magnitude of beat is principal sentiment-positive datapoint |
| Data Center & AI Q1 2026 | $5.1B (+22% YoY) at 30.5% op margin | ASIC revenue >$1B run-rate (doubled YoY; +30% sequential) |
| Intel Foundry Q1 2026 | $5.4B rev / -$2.4B op loss / -45% op margin | Narrowed $72M QoQ |
| External Foundry Q1 2026 | $174M | Up from $31M Q1 2025; still 3.2% of segment revenue |
| External IFS lifetime deal value | $15B+ disclosed; ">$1B per customer annually" per CFO | Cumulative multi-year; CFO Zinsner Mar 2026 "close to closing some deals that are in the billions" |
| 18A yield trajectory | ~7%/month gain; cost-target by mid-2026 (2 qtrs early); industry-standard 2027 | CFO Zinsner Q1 2026 |
| Capex | $20B (2024) → $18B (2025); 2026 guided lower | Ohio delayed to 2030; Germany/Poland cancelled |
| Workforce | -~15% (~25,000 jobs); ~85,100 May 2026 | Management layers halved |
| 2026 OpEx target | $16B (vs $17B 2025); risk of slight miss on memory inflation + variable comp | -~30% below 2024 |
| Cash & ST investments | $37.4B YE2025; total debt $45B Q1 2026 (down from $50B mid-2025); net debt ~$7–9B | vs $13.5B trailing EBITDA |
| EMIB cost vs CoWoS | "Low hundreds of dollars" vs $900–1,000 for Rubin-class | Bernstein cited in Tom's Hardware |
| EMIB package roadmap | 120×120mm 12 HBM stacks → 120×180mm 24 HBM stacks by 2028; EMIB-T H2 2026 | vs industry 100×100mm 8 stacks (NVDA Blackwell) |
| TSMC CoWoS capacity | 35K → 80K → 130K WPM (end-2024/2025/2026); CoWoS-L/S fully booked through 2027 | NVDA >50–60% of allocation |
| Hyperscaler 2026 capex | ~$750B (CreditSights), +67% YoY | Demand pillar for IFS external + DCAI CPU |
| Diamond Rapids (Xeon 7) | **Slipped 2026 → mid-2027** | Jaykihn leak Apr 2026; Intel hasn't officially confirmed |
| Coral Rapids (P-core SMT return) | Mid-2028 | First competitive P-core SMT Xeon |
| Nova Lake | >90% on TSMC N2 | SemiWiki / Mark Webb: confirms structural TSMC dependency |
| Fab 34 (Ireland) buyback | $14.2B for 49% Apollo minority (announced Apr 1, 2026) | Funded with cash + ~$6.5B new debt |
| US Government Stake | 10% (433.3M shares) | $8.9B at $20.47 basis (Aug 22, 2025); ~$47B at current $109 |
| US Government Warrant | 5% additional at $20 | 5-year, exercisable if Intel sells majority of foundry |
| Paisner shareholder lawsuit | Filed March 2025 (Bloomberg Law) | Seeks to void USG 10% stake; names Lutnick + Yeary |
| Nvidia Stake | 4.4% (~214M shares) | $5B at $23.28 (closed Dec 26, 2025) |
| SoftBank Stake | <2% (~$2B at $23, Aug 2025) | |
| Apple 14A deal | "Preliminary multi-year" (WSJ May 8, 2026) | Catalyzed +14% single-day rally; products/volumes undisclosed |
| Microsoft Maia 2/3 ("Griffin") | 18A/18A-P under $15B contract | |
| Tesla Terafab 14A | Committed April 22, 2026 earnings call | Volume 2029; $25B+ build (Musk aspiration $5–13T) |
| NVDA Vera-Rubin NVL72 | Xeon 6 selected as host CPU under Sept 2025 collab | Intel builds custom x86 plugging into NVLink-72 |
| Mobileye Stake | ~80% (50M shares remain after ~63.7M sold $1.02B at $16.05 July 2025) | ~$12B Intel-attributable; Q1 2026 $4.07B goodwill impairment |
| Altera Residual Stake | 49% | 51% sold to Silver Lake $4.46B (closed Sept 12, 2025) at $8.75B valuation; Intel paid $16.7B in 2015 |
| Server CPU Market Share | Eroding to AMD | AMD EPYC at **41.3% Q4 2025 revenue / 28.8% units** (Mercury), first quarter ever above 40%; 12.5-point unit-vs-revenue quality-of-share gap |
| Insider Selling | Limited | Lip-Bu Tan stock-aligned; gov't stake locked in |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]; Gate 1 passes (18A/14A + EMIB/Foveros optionality feed); Gate 2 fails because the turnaround is already priced as option value (~102× fwd P/E, $552B vs SOTP $43–73, $20B secondary at $95 on 11 Aug 2026). [MC-8] is the live organisational read: a professional-manager IDM whose x86 franchise is being disrupted (AMD server-revenue share 41.3% Q4 2025 → 46.2% Q1 2026) while the market capitalises foundry conversion as if it has already happened. §4 calibration under Lip-Bu Tan (CEO 18 Mar 2025, succeeding Pat Gelsinger 1 Dec 2024) is the PE playbook, not a matrix pivot: layers −50%, ~15% headcount cut to 85,100 YE 2025 (10-K), 4-day RTO from Sep 2025, CEO tape-out review, 14A "no blank checks." Gelsinger, Products CEO Michelle Johnston Holthaus (out 8 Sep 2025), and chair Frank Yeary (not standing May 2026) were removed; CTO/AI Sachin Katti left for OpenAI Nov 2025 after ~6 months. [MC-2] 2026 DEF 14A: CEO $93.0M SCT; LTI is three-year relative TSR vs S&P 500 only (no ROIC or foundry-volume metric); mandated $25M buy 21 Mar 2025 plus $10.0M in the Aug 2026 offering at $95; say-on-pay 72%. [MC-7] 85k product/functional IDM, delayered rather than matrix. [MC-6]/[G-10]: Gelsinger is the IDM 2.0 reference-class prior; IFS still −44% op margin / $174M external. Swing variable: whether Tan converts 18A/external foundry before the x86 ice cube (AMD 50% server, Coral Rapids mid-2028) finishes melting.

## Bull Case


At [USD 55.35 on 08 December](https://finance.yahoo.com/quote/INTC/history/) the earlier May $109 reference substantially overstates the valuation hurdle. The first leg of the recovery can come from better utilisation and product margins on internally supplied wafers; the more valuable merchant foundry case needs a non-Intel design, volume qualification and a disclosed economic commitment rather than a discussion about customer financing.

- **18A reaches profitable yield by end-2026** as guided. CFO Zinsner Q1 2026 disclosed 18A yield is "**two quarters ahead of plan**" with the cost-target landing mid-2026 vs the industry-standard 2027: a tangible credibility datapoint rather than a generic "tracking" statement. Enables IFS breakeven in 2027 and turns the foundry from -$2.4B/quarter operating drag into a positive contributor. Cumulative IFS losses through 2026 (~$10B+) become non-recurring; 2027 IFS revenue scales to $30B+ at 5–10% operating margin = $1.5–3B operating income reversal. External Foundry revenue ($174M Q1 2026, up 5.6x from $31M Q1 2025; CFO "close to closing deals in the billions") is the trailing indicator of conversion.
- **External foundry customer scale materializes**: Microsoft Maia 2 + AWS AI Fabric ramp through 2026; Google "follows" by H2 2026; Tesla 14A launches 2028 with anchor-customer revenue; Apple commits to 14A entry-level M-series; Nvidia expands beyond Feynman supporting silicon. Cumulative external lifetime deal value >$30B by end-2027; external IFS revenue ~$10–15B annually by 2028.
- **Coral Rapids restores SMT and recovers Intel's agentic-AI competitive position** by 2028, with thread density returning to 256+ threads on a 192-core configuration. Stops AMD EPYC share advance at ~50% (rather than 60%+); Intel server CPU share stabilizes at parity by 2028–2029 rather than continuing to decline.
- **Jaguar Shores AI accelerator captures 1–3% merchant share by 2028**, contributing $1–3B annual revenue at 50%+ gross margin. Validates Intel as a credible AI accelerator participant beyond x86 CPUs and reopens the strategic optionality the Falcon Shores cancellation foreclosed.
- **AI PC adoption accelerates with Panther Lake + Nova Lake** as the first credible 18A-based platforms competing against Apple silicon premium and AMD Ryzen AI. CCG ASP uplift +10–15% on AI PC mix shift; CCG operating margin stable despite cyclical PC TAM headwinds.
- **Mobileye + Altera residual + Network & Edge divestitures generate $10–15B incremental cash through 2027**, funding 14A capex without dilution. Lip-Bu Tan's discipline maintains balance-sheet flexibility through the foundry losses.
- **US government implicit put + sovereign AI demand** anchors a structural floor at $50B+ market cap regardless of execution outcome. Geopolitical regime change (escalating US-China decoupling, Taiwan tail risk materializing) drives a strategic premium for the only US-domiciled leading-edge IDM.
- **Compound rerating**: combining the above scenarios at 30–35x forward earnings on $5–7 EPS in 2028 implies $150–245 share price, 1.8x–3.0x upside on 2-year horizon. Wedbush / HSBC bull-case targets in the $95–115 range understate the compound scenario.

## Bear Case


A customer prepayment would fund equipment but might carry priority capacity or price concessions. If next-generation process investment rises before externally billed wafers do, new depreciation can absorb the product recovery. Do not add internal transfer revenue to consolidated sales or value an unpaid design memorandum as secured backlog.

- **18A yield disappoints at end-2026 review.** Yields plateau at 70–75% rather than reaching 80%+ profitable threshold; foundry losses persist at $2–3B/quarter through 2027; Lip-Bu Tan extends the breakeven timeline to 2028. Microsoft Maia 2 + AWS AI Fabric customers reduce wafer commitments; Tesla "Terafab" 14A commitment slips. IFS standalone revaluation drags blended multiple from 145x forward to 50x as growth rerates to single digits.
- **Diamond Rapids slip + SMT regression compounds AMD share gains**. The Jaykihn leak (April 2026) slipped Diamond Rapids from 2026 to mid-2027, leaving Clearwater Forest E-cores as Intel's only new high-end socket in 2026 vs AMD Venice (Zen 6, TSMC N2) shipping on schedule. AMD already printed 41.3% Q4 2025 server revenue share (Mercury, first quarter ever above 40%) with a 12.5-point unit-vs-revenue quality gap; 50% by mid-2026 is now a realistic baseline, not a 2026 year-end terminal scenario. The Coral Rapids SMT-restored Xeon does not arrive until mid-2028; there is no competitive Intel P-core response available in 2026 or 2027. DCAI growth flattens or reverses; "AI CPU inflection" thesis breaks publicly.
- **Nvidia partnership de-emphasizes IFS in favor of x86 supply only**. Nvidia commits no Feynman primary GPU dies to 18A or 14A; supporting silicon is the ceiling of foundry contribution. The market re-reads the $5B equity stake as a customer hedge, not foundry validation; IFS narrative fragments.
- **Jaguar Shores AI accelerator slips or underperforms**. 2026 launch delayed into 2027; performance benchmarks underwhelm vs Nvidia Rubin and AMD MI455X; merchant AI share stays at zero. Intel's AI exposure is bounded entirely by CPU expansion (structurally weakest) and IFS subsidies (chronic loss-maker).
- **AI capex deceleration** per the timing-mismatch scenario in [[AI Bubble Risk and Semiconductor Valuations]] (J.P. Morgan $650B annual revenue requirement, Bain $2T gap, 95% of organizations reporting zero return on enterprise GenAI). 2027 hyperscaler capex moderates 20–30%; Intel's CPU + foundry double exposure compounds.
- **CHIPS-Act 50.1% IFS ownership rule** prevents the optimal capital structure response to extended foundry losses. Cannot pure-play spin to remove margin drag; cannot fully monetize the foundry asset; the implicit-put becomes a structural ceiling rather than a floor.
- **Lip-Bu Tan strategic credibility erodes if 18A yield + IFS customer wins miss in 2026.** Customer flight from IFS as visible balance-sheet stress signals capital constraint; Microsoft / AWS hedge back to TSMC for Maia 3 / next-gen AI Fabric; Tesla pulls back from 14A commitment.
- **Multiple compression scenario**: AT 30x forward earnings on $1.50 EPS (no Coral Rapids recovery, foundry loss extending), share price = $45, ~45% downside from current. 24/7 Wall St. bear case framing of "$60–80B market cap" implies $12–16/share, 80%+ downside in extreme execution-failure scenario.
- **Paisner shareholder lawsuit (filed March 2025) succeeds in voiding the USG 10% stake** on fiduciary-breach grounds tied to Trump's August 7, 2025 demand for Tan's resignation. Removes the structural floor and forces the equity buyer set to re-underwrite Intel as a foundry-execution bet rather than a sovereign-backed entity. Remote but discrete legal-overhang risk; Bloomberg Law tracking ongoing.
- **Triggering event window**: Q4 2026 yield disclosure + 14A external customer commitments by H1 2027 are the binary tests. The Apollo Fab 34 buyback ($14.2B announced April 1, 2026, funded with cash + ~$6.5B new debt) consolidates control of the most advanced EUV-capable fab under Tan's "no blank checks" doctrine but tightens the cash cushion; any combination of a yield miss + IFS customer slip + DCAI deceleration now lands with less balance-sheet runway than the August 2025 starting point.
- **Revenue now capped from both ends (added 2026-11-01):** servers are supply-gated (Intel 3 yields, advanced organic substrates for EMIB, Fab 28) "throughout 2027 and into 2028", while client is demand-gated by memory prices (industry PC units −12% 2026 / −10% 2027; client revenue down >20% QoQ in Q4). Capex keeps rising (~$20B FY26, "up strongly" 2027) and the CFO does not expect positive FCF in 2027 — the turnaround is being financed through both constraints. STH channel colour has demand shifting toward AMD 192-core Turin with no direct Intel answer ([[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]).

## Catalysts


Watch external wafer and packaging revenue separately at the next filing. The original four-part HIGH test requires the specified yield, Maia commercial launch, additional named 14A customer and both $500m revenue legs; Q3 segment revenue does not establish them. The Q4 foundry-loss CLOSE cutoff is period-specific and remains a future test.

Earlier catalyst calendar (dates and expectations as originally recorded):

| Date | Catalyst | Direction |
|---|---|---|
| ~~**April 1, 2026**~~ | ~~Fab 34 Apollo 49% buyback close ($14.2B; cash + $6.5B new debt)~~ → Resolved 2026-04-01: closed; consolidates EUV-fab control but reduces cash cushion | resolved |
| ~~**Q4 2025**~~ | ~~AMD EPYC server share, Mercury Q4 2025: crosses 40% revenue~~ → Resolved 2026-02 (Mercury data): 28.8% units / 41.3% revenue, first quarter ever above 40% with 12.5-pt unit-vs-revenue quality gap | bear validated |
| ~~**May 8, 2026**~~ | ~~Apple preliminary multi-year 14A deal (WSJ)~~ → Resolved 2026-05-08: +14% single-day rally; products/volumes undisclosed | bull validated, scale TBD |
| **Mid-2026** | **18A yield cost-target landing 2 quarters ahead of plan** (per CFO Zinsner Q1 2026) | + on credibility; binary test |
| **Late July 2026** | Q2 2026 earnings: consensus $13.06B rev / $0.06 EPS vs guide $13.8–14.8B / $0.20 | ±10% on DC + IFS execution |
| **H2 2026** | EMIB-T launches (120×180mm 24-HBM-stack packaging at $1B+ per customer revenue trajectory) | + on EMIB external $1B+ per customer materializing |
| **Q3 2026** | Jaguar Shores launch (AI accelerator rack-scale) | + on shipping; - on delay |
| **Q3 2026** | Clearwater Forest (Xeon 6+ E-core) commercial availability | + on competitive vs AMD Bergamo |
| ~~**Late Oct 2026**~~ | ~~Q3 2026 earnings + 18A yield commentary (full-yield disclosure window)~~ → Resolved 2026-10-29/30: revenue $16.5B (+21%), DCAI $7.3B (+78%, 41.5% OM), CCPG $8.1B (−5%), Foundry loss −$1.9B (narrower); Q4 guide $15–16B / $0.25 vs $17.1B / $0.43 consensus incl. ~$300M Fab 28 hit; stock −25% premarket. No 18A yield figure in the sources (18A steered to DC pending substrates) ([[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]) | test deferred to Q4 print |
| **H2 2026** | Google IFS commitment confirmation | + on validation; quiet on absence |
| **Late Jan 2027** | Q4 2026 earnings + 18A yield disclosure for FY2026 | Binary credibility test |
| **H1 2027** | Lip-Bu Tan 14A external customer firm decision (per Tan) | Binary 14A continuation test |
| **Mid-2027** | **Diamond Rapids commercial launch (slipped from 2026 per Jaykihn leak Apr 2026)** + agentic-AI benchmarks | - on slip already realized; further slip is bear-confirming |
| **Mid-2028** | **Coral Rapids: first competitive SMT-restored P-core Xeon** (slipped from 2027) | + on credibility; - on further slip beyond 2028 |
| **2028+** | 14A HVM + Tesla "Terafab" launch (volume 2029); Microsoft Maia 3 ("Griffin") on 18A-P | Major IFS scale event |
| **TBD** | Paisner shareholder lawsuit progression (filed March 2025; seeks to void USG 10% stake) | - on adverse outcome (removes structural floor) |
| **Ongoing** | US-China tariff regime + Taiwan tail | + on geopolitical premium for US-domiciled IDM |
| **Ongoing** | Mobileye + Altera further divestitures (~$12B Mobileye / ~$4B Altera 49% residual still monetizable) | + on cash; - on capital-constraint signaling |
| **Ongoing** | AMD EPYC server share trajectory: **41.3% Q4 2025 confirmed** | - if crosses 50% in any quarter through 2026 (now a 2026 base case, not tail) |
- **Naming the first 18A-P customer (added 2026-11-20):** Lip-Bu Tan says Intel 'just signed the first customer' for 18A; CTO Pushkar Ranade says it is on 18A-P. The customer is unnamed, and Socionext already announced 18A-P design work in August. Microsoft is the first company to announce Intel EMIB packaging for its first-party Azure silicon, under a long-term deal that includes multiyear Xeon supply with Diamond Rapids. TrendForce chatter puts 18A yields at about 70% [1×: Semi Doped; yield unconfirmed] ([[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]). The customer's name and volume are the next test.

## Risks

**Thesis risks (investment case is wrong)**:

1. **18A yield never reaches profitable threshold**, leaving IFS as a perpetual subsidiary subsidized by Intel Products. The CHIPS-Act 50.1% rule prevents the structural fix. Foundry losses extend through 2028+; SOTP discount widens as market reprices IFS at scrap value.
2. **Diamond Rapids' SMT regression is followed by Coral Rapids' delay or further architectural mistakes**. AMD compounds server share past 60% before Intel's competitive return; the share loss becomes structural rather than cyclical.
3. **External foundry customers do not convert to material 2027–2028 revenue**. Microsoft / AWS / Google / Tesla / Apple / Nvidia each commit fractional volumes; none reach the scale required for IFS independence from Intel Products' captive demand. IFS standalone revaluation triggers significant goodwill write-down.
4. **AI capex deceleration in 2027** removes the demand pillar for both CPU TAM expansion (DCAI revenue) and foundry external commits (IFS revenue). Compound exposure to AI cycle is uniquely concentrated at Intel among large-cap semis.
5. **IDM 2.0 conflict-of-interest catches up structurally**. External foundry customers withdraw or hedge as Intel Products visibly competes with their products in the same period. Nvidia, Apple, AMD use IFS only for non-strategic silicon, capping IFS's TAM at sub-leading-edge volume.

**Position risks (thesis is right but stock goes down anyway)**:

6. **Multiple compression on growth normalization**. Even if 18A yield + IFS scale + Coral Rapids all execute, the 145x forward P/E rerates to sector median 30–40x as growth normalizes, implying 60–70% multiple compression on absolute level; only EPS growth offsets.
7. **CHIPS-Act constraint becomes binding before benefit**. Lip-Bu Tan needs strategic flexibility to monetize the foundry; the 5-year warrant + 50.1% rule force suboptimal capital allocation.
8. **Geopolitical tail materialization changes the entire cycle**. Taiwan invasion / blockade per [[Research/2026-04-19 - TSM - Stress Test]] would benefit Intel's positioning eventually but cause 30–50% drawdown in the near-term as all semiconductors derate.
9. **Tariff regime escalation** (Trump 2025 + ongoing) creates input-cost disruption that Intel partially absorbs.
10. **Insider / cap-table dynamics**. Government 10% + Nvidia 4.4% + SoftBank ~2% are passive holders; if any signals exit (Nvidia post-Feynman 2028, government post-2030 if 18A succeeds), market reads as confidence loss.
- **EMIB-T TPU chatter vs a shareholder suit (added 2026-11-17):** Kuo says OpenAI and Anthropic orders extend Google TPU visibility to 2029 and that TPU v9 onward uses Intel EMIB-T packaging [1×: Kuo, unconfirmed], a positive for the Foundry packaging leg. The offset is a shareholder suit filed after Intel's 29% one-day drop. No trigger touched ([[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]).
- **Passed over for the TPU 8TX confidential-compute host (added 2026-11-18):** Google chose AMD EPYC/SEV over Intel TDX for the secure TPU head node; the hosts guess security history (Vik) or supply doubts (Austin) [1×: Semi Doped hosts, speculative]. Austin's 'come on, Intel, EMIB, get in the game' implies EMIB is not in TPU packaging today, which sits against the 17 Nov EMIB-T TPU chatter. Adverse colour for the server-share leg; no share print, nothing fires. See [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]].
- **EMIB-T yield chatter goes the other way (unconfirmed, added 2026-11-21):** Industry Chatter says Google tested Intel's EMIB-T packaging for its next TPUs, found yields short of target, and asked TSMC for help again [1×: MoneyDJ / Newsquawk; unconfirmed] ([[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]). This contradicts the 16 Nov EMIB-T TPU chatter logged as support for the packaging leg and the Insight that Foveros + EMIB are architecturally competitive with CoWoS (surfaced, not merged). No 18A yield or customer-commitment trigger is touched.

## Conviction Triggers

- **→ HIGH if**: **Mid-2026 (Q2 earnings) discloses 18A yield cost-target hit per CFO Zinsner guide** (yield ≥75% confirmed) AND Microsoft Maia 2 commercial launch on 18A confirmed AND Q1 2027 14A external customer roster expands beyond Tesla (any of Apple Pro/Max/Ultra, Nvidia primary GPU dies, or Google formally committing) AND external Foundry quarterly revenue exceeds $500M wafer + $500M packaging: all four required, not any. The Apple preliminary multi-year deal (WSJ May 8, 2026) is preliminary; HIGH conviction requires firm volume + node confirmation, not the announcement itself.

- **→ LOW if**: Q4 2026 earnings disclose 18A yield <70% by end-2026 OR Microsoft / AWS reduces 18A wafer commitments OR **AMD EPYC server share crosses 50% in any quarter through 2026 (now a 2026 base case given 41.3% Q4 2025 print, not a tail outcome)** OR external Foundry revenue stalls below $200M/qtr (vs $174M Q1 2026 trajectory).

- **→ CLOSE if**: 14A development is publicly slowed or cancelled by H1 2027 (per Lip-Bu Tan's own conditional framing) OR Coral Rapids architectural disclosure slips beyond 2028 OR IFS Q4 2026 quarterly loss exceeds $3B (margin deterioration despite revenue scaling) OR Paisner shareholder lawsuit succeeds in voiding the USG 10% stake (removes structural floor).

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-3 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (reflexivity, expectations) · [[Industry - Semiconductors]] (#4, #13, #14) · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *The thesis's central mechanism FIRED*: "first execution stumble compresses the multiple from a 117x base"; INTC **-21% in the first July week** (-25% from the $133.99 Jun 18 ATH) on exactly the two named stumble candidates: 18A-profitability-timeline doubt AND the AMD data-center crossover (AMD DC revenue $5.8B > Intel DCAI $5.1B, first time ever). Insight #5 (rally = foundry-option repricing on preliminary deals + AI-CPU narrative) validated by the re-rate anatomy: Apple/Google/Tesla headlines each worth +9–14% single days, one announced by Trump on Truth Social with neither company confirming.
	- *LOW trigger closing fast*: AMD server-revenue share 41.3% → **46.2%** in one quarter (Mercury Q1); at that slope the 50% LOW trigger plausibly fires at Q2/Q3 Mercury data. Mercury's attribution, the AI-agent boom shifting DC spend GPU→CPU, simultaneously confirms the thesis's agentic-CPU macro call AND Insight #2 (Intel structurally weakest at the inflection it needs).
	- *HIGH trigger: 0 of 4 legs; external foundry revenue $174M/qtr vs the $1B bar, an order-of-magnitude gap.* 18A yield: contested (Zinsner "pulling in milestones" + BlueFin "solved" vs Tom's "industry-standard early 2027," Fab 52 partly idle, ~60% datapoint); resolution Jul 23. Maia 2: formal agreement (Jan), not commercial launch. 14A roster: Tesla anchored, Apple preliminary+Trump-announced-unconfirmed, two prospects deciding H2 2026–H1 2027; caveat: **capex plan does not fund 14A external capacity**, so a whale win forces re-acceleration and delays IFS breakeven.
	- *Insight #3 partially CUT AGAINST by new evidence*: Google booked Intel for packaging **>3M TPUs in 2028** (~half of Google's 2028 output; JPM: "storm in a teacup," wafers stay TSMC) + EMIB ~90% yields + Amkor scale partnership + SK Hynix EMIB testing; the packaging-only-at-scale path the thesis called foreclosed is materializing via EMIB. First public packaging-yield datapoint (thesis flagged none existed).
	- *CLOSE legs all REFUTED*: 14A reaffirmed (PDK 0.9 Oct 2026, equipment orders +50%), Coral Rapids officially 2028 (SMT restored; Diamond Rapids 2027 slip now official), IFS loss narrowing ($2.4B Q1), Paisner suit alive but removed to federal court. Data error: thesis dates the suit March 2025; actual filing **March 5, 2026**.
	- *Timing compression*: nearly every trigger resolution has pulled forward ~1–2 quarters into **Jul 23** (Q2 print: 18A yield claim, external foundry run-rate, DCAI vs AMD) and H2 2026 (14A commitments, packaging deals, Jaguar Shores validation).
	- Management & Culture [MC-1] · gates: Gate 1 pass (process/foundry optionality feed); Gate 2 fail (102× fwd / $20B secondary at $95 prices the turnaround as option value, not ≤0).
	- Management & Culture [MC-2] · incentive duration: 2026 DEF 14A LTI is 3-year relative TSR vs S&P 500 only (no ROIC / foundry-volume); $25M mandated buy 21 Mar 2025 + $10M offering buy 11 Aug 2026; 10× ownership met; say-on-pay 72%.
	- Management & Culture [MC-6] · bureaucratic entropy: 85,100 YE 2025 / layers −50% is PE delayering against an 80k+ IDM attractor, not evidence the attractor is beaten.
	- Management & Culture [MC-7] · org form: product/functional IDM at 85k, far past the ~5,000 matrix heuristic; Tan re-jig is delayering, not a matrix pivot.
	- Management & Culture [MC-8] · melting ice cube: live read: professional-manager IDM facing AMD/TSMC disruption; x86 franchise melting while foundry conversion is already in the multiple.
	- Management & Culture §4 · turnaround re-jig: Gelsinger exit 1 Dec 2024 / Tan 18 Mar 2025 / Holthaus out 8 Sep 2025 / Katti→OpenAI Nov 2025; calibration incomplete vs the Gelsinger reference class of the same IDM 2.0 strategy.
- **Disconfirming check** (evidence-updated): the bearish-lean framing is winning on its own terms. Six consecutive beats and real cost discipline (35.5K jobs, opex ~$16B) could not hold a 904x-trailing multiple against one week of timeline doubt, and INTC still trades ~8% ABOVE consensus PT (the complex's only such outlier) with HSBC at $200 street-high, maximum dispersion. The models say: #13 misclassification risk is now double-sided (market flip-flopping between "broken cyclical" and "foundry compounder" quarter by quarter); the VLM read stays layer-aspirant-not-owner until external foundry revenue crosses $500M/qtr. The single falsifying datapoint is the **Jul 23 print**: 18A yield disclosure + external foundry $ + DCAI trajectory in one event. Watch SoftBank/424B7 holder-exit signals (Risk #10 live). The [MC-6] entropy + [G-10] new-venture-destruction base rate this turnaround must beat is the Gelsinger IDM 2.0 prior plus the Samsung/GloFo/IBM Micro foundry-hybrid class; organisational evidence after 17 months of Tan does not yet show the outlier.

## Related Research

- [[Compute & AI Compute Accelerators]]: sector MOC; AMD direct competitor sharing the same sector frame; Intel competes across CPU, AI accelerator dimensions
- [[Sectors/Semiconductor Foundries]]: TSM monopoly, Samsung second-source, Intel third-source competitive frame; foundry economics + anchor-customer dynamics directly relevant to IFS strategy
- [[Sectors/Semiconductor Capital Equipment]]: WFE sector hub: ASML High-NA EUV deployment for Intel 14A is the leading-edge process bet
- [[Sectors/Custom Silicon & Networking Semiconductors]]: adjacent custom-silicon foundry demand (AVGO, MRVL ASIC) exposing Intel Foundry's external customer TAM
- [[Theses/AMD - Advanced Micro Devices]]: direct CPU + AI accelerator competitor; EPYC server share trajectory is the binary test on Intel CPU competitive position; agentic-AI workload analysis directly relevant
- [[Theses/NVDA - Nvidia]]: $5B Intel investor; Feynman 2028 supporting silicon on 18A or 14A; x86 CPU partnership; Vera ARM CPU direct competitor to Diamond Rapids/Coral Rapids
- [[Theses/TSM - Taiwan Semiconductor]]: leading-edge foundry monopoly; Intel 18A is the principal credible counter; Taiwan tail risk is Intel's geopolitical opportunity
- [[Theses/AVGO - Broadcom]]: custom silicon design adjacency; networking/switching dynamics relevant to Jaguar Shores rack-scale architecture
- [[Theses/MRVL - Marvell Technology]]: hyperscaler ASIC second-source competitor; Intel Foundry external customer overlap
- [[Sectors/Semiconductor Capital Equipment]]: High-NA EUV + advanced packaging capex exposure
- [[Theses/BESI - BE Semiconductor Industries]]: hybrid bonding for Intel Foveros advanced packaging
- [[AI Bubble Risk and Semiconductor Valuations]]: AI capex demand cycle is the demand pillar for both Intel DCAI CPU revenue + IFS external customer commits
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: institutional bull/bear synthesis post-Apple 14A rally: Q1 2026 beat detail, 18A 2 quarters ahead, EMIB cost arbitrage ($900–1,000 CoWoS Rubin vs "low hundreds" EMIB), Diamond Rapids slip to mid-2027, AMD 41.3% Q4 2025 server share, SOTP $43–73 vs $109 current, Paisner USG-stake lawsuit overhang
- [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]: Vik Sekar 9-metric framework scoring Diamond Rapids 3/3 vs Venice Dense 5/5 (action) vs Vera 5/2 (reasoning); SMT-removal regression validation
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: CPUs "completely sold out" via RL environments + AI-generated code deployment; volume tailwind for x86 CPU TAM
- [[Research/2026-04-19 - TSM - Stress Test]]: Taiwan tail risk quantified at -85–95% permanent impairment under invasion; Intel's geopolitical opportunity (only US-domiciled leading-edge IDM)
- [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]]: Jensen's CEO testimony on supply-chain depth as primary moat; relevant to Intel Foundry's structural challenge to recreate CEO-level allocation across 20+ upstream suppliers
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: enumerates Intel's 4-stage CPO roadmap (OCI chiplet 4T bidir → glass optical bridge → 3D vertical coupling 2027); roadmap context, no thesis-level delta
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: SemiAnalysis CPU landscape corroborates the structural-second-source frame and adds two new datapoints: 8-channel Diamond Rapids-SP cancelled (cedes highest-volume server market to AMD Venice SP8 until 2028); Clearwater Forest only +17% vs Sierra Forest on a low-yield Foveros-Direct stack ("yield-learning vehicle, not volume"); the SMT-removal causal chain (Spectre/Meltdown 2018 → Lion Cove → Diamond Rapids) made explicit
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis silicon shortage: capacity scarcity frames the foundry-diversification tailwind (Samsung Tesla AI5/AI6 dual-track, Samsung into Nvidia DC supply chain, admin backing) + EMIB as a 2.5D-easing alternative, but the article reads diversification as TSMC-capacity-driven, in tension with the thesis's "Intel wins are geopolitical/hedge not overflow" Insight #3; Intel also an N3 client customer (Lunar/Arrow/Nova Lake)
- [[Research/2026-07-14 - Intel Foveros Direct vs CoWoS Advanced Packaging - deep-dive]]: TheValueist synthesis: Foveros-Direct yield-economics parity framework (D0/stack-yield vs CoWoS-L) + the EMIB-2.5D-external vs Foveros-Direct-3D-internal-only split; corroborates the structural-second-source / layer-aspirant frame, tempers EMIB-cost-arbitrage optimism
- [[Research/2026-08-13 - INTC - Intel Should Raise Capital - deep-dive]]
- [[Research/2026-08-13 - INTC SMIC TSM - SMIC N+3 vs Intel 18A Metal Pitch Teardown - deep-dive]]
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: SiPho group alive enough to publish; 8-λ / fake-16-λ BER garbage vs NVDA clock-forwarded bathtub (C+/B- vs A+)
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce Radar 003 — Server CPU lead-time colour
- [[Research/2026-10-04 - SPCX - Musk Confirms TSMC Terafab Talks - news]]
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]] — soft: Intel named among allied foundries gaining displaced demand if China DUVi banned
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: SK hynix base-die team requested an Intel-process evaluation for the HBM base die (feasibility, no decision)
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct: Musk confirms TSMC early Terafab talks; Intel the only other named partner; Intel fell on the news
- [[Research/2026-10-08 - SPCX INTC TSM - Musk Rejects TSMC Terafab Takeover Intel 14A Sublease - news]] — Tan (Bloomberg, 7 Oct): Intel stays in Terafab on 14A; Musk: "we will build and run the fab"; unclear whether Intel helps ramp
- [[Research/2026-10-13 - NVDA - Vera Rubin OCP MGX 1.2 and Vera CPU Racks Shipping - news]] — peer NVDA Vera Rubin OCP + Vera CPU racks shipping
- [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]] — TSMC Terafab condition vs Intel 14A on site
- [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]] — TSMC Q3: EMIB-T backup offer; IDM capacity factored into plans
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]] — Nvidia Vera team: chiplet x86 traded single-thread for cores; standalone Vera agentic racks vs Xeon/EPYC
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]] — Terafab reportedly runs Intel 14A (volume mid-2030; Intel 14A risk 2H27 / HVM 2H28)
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]] — TPU v9 on Intel EMIB-T at 45–50% substrate yield (root cause reportedly found)
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-25 - NVDA 000660 MU ISRG DE - Damnang Physical AI Explained Eight Layers - deep-dive]] — Damnang names Intel among L3 device-compute suppliers; no share data
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-28 - NVDA ORCL INTC - Nvidia and Oracle Bring Vera CPU Instances Online Multi-Gigawatt OCI Superclusters Rubin HGX NVL8 Dual Xeon 6 Hosts Acceleron - news]] — Oracle AI World: multi-gigawatt OCI Vera Rubin superclusters plus GA of standalone Vera CPU instances (first hyperscaler standalone Vera); HGX NVL8 Rubin clusters on dual Xeon 6 hosts; in-house Acceleron networking replaces 'some' Nvidia networking chips; no units [Tom's Hardware]
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]] — Semi Doped podcast with EMIB inventor Ravi Mahajan (Intel Foundry): EMIB's hard yield step is thin-bridge embedding plus mixed-pitch thermo-compression attach (substrate/assembly), not bridge silicon; foreign-foundry dies 'conceptually very similar'; interposer area scales with die area vs EMIB panel-scalable (16–20 bridges per package); EMIB-T 'will take a lot more work'; no yield/cost/capacity numbers, sponsored + inventor bias
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] — Intel Q3 2026: $16.5B (+21%), DCAI +78%, CCPG −5%, Foundry −$1.9B; Q4 guide $15–16B vs $17.1B; PC units −12%/−10% on memory; server CPU +30% 2026/2027 supply-gated into 2028; capex $20B → up strongly 2027; no positive FCF 2027; Fab 28 ~$300M
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]] — Semi Doped 10 Nov: EPYC host in TPU 8tx and at >10 hyperscalers; Rapidus 2nm SRAM slip
- [[Research/2026-11-11 - SPCX 000660 SNDK LRCX - Terafab Targets 1M Wafers Month 700k Memory DRAM HBM - news]] — El Chapuzas/TrendForce via Nikkei: Terafab targets ~1M wpm by 2032, ~700k for memory; Musk-stated mass production Q3/H2 2028 (conflicts with 2026-10-19 mid-2030 volume-fab read); no partner, node or POs
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]] — Semi Doped 11 Nov: AMD claims Zen 6 EPYC 2.2× a Xeon 6980P system on a standard integer benchmark; Meta lead customer
- [[Research/2026-11-12 - NVDA AMD ARM INTC - Semi Doped Jensen Huang Resigns - video-transcript]] — Semi Doped podcast: Huang resigns, Kress interim; near-term demand intact, medium-term entropy risk; succession list (Buck, Haas; Su/Tan/Cook ruled out) [opinion]
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]] — Semi Doped Daily 13 Nov: DOJ probes incl. an antitrust probe aimed at Nvidia itself [1×: Semafor]; ≥4 export bills (overseas GPU-rental ban, allied tool pressure) aimed at the NDAA; SemiAnalysis >1.5GW restricted Nvidia chips in China [1×]; Huang testimony expected before Thanksgiving; AMAT 2027 WFE >+30% vs bullwhip caveat; Cisco FQ1 $18.5B, hyperscaler AI target $9B; Nebius/Cerebras both blame land/power/construction; Advantest 10,000 testers/yr pulled to end-2027 [Nikkei; Digitimes]; Samsung in talks to buy Modine [1×: Bloomberg]; Marvell adds Lam CFO Bettinger to board
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: Kuo TPU v9+ on EMIB-T to 2029 (unconfirmed); shareholder suit after −29% day
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]] — Semi Doped episode: Intel TDX passed over for TPU 8TX host; EMIB not yet in TPU packaging per the hosts.
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]] — Vik's Newsletter (22 Nov, post-TomorrowX): Druckenmiller 'least 12-month clarity in ~50 years', infrastructure a tactical trade on washed-out positioning but no longer the engine, 'tasks, not tokens'; Vik calls bottleneck hunting over and favours TSMC (capex conservatism), WFE and perf-per-watt; cites SemiAnalysis 2030 capex ~$1.5T → ~$900B [1×]; Vik: Intel lacks durable moat, sustained demand and execution today (opinion).
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]] — DIGITIMES via Taiwan press: 2027 TSMC CoWoS customer demand ~2.165M wafers (~180k/month), TSMC 85.8% of AI-accelerator packaging; Broadcom + MediaTek ~393k ≈ Nvidia's ~400k increment; vs Nomura ~1.81M capacity → ~355k gap [est.]; Marvell not named [1× origin]
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]] — KGI (10 Nov) + Korean exclusive via PBX Science: Google TPU v10t (2028/29) custom HBM5 up to 512GB (~2.7× Ironwood), MediaTek candidate for base die + SerDes, TSMC A14 compute die, Intel EMIB-T packaging; no stacked-DRAM vendor named [1× broker origin]
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]] — SemiAnalysis 3 Dec: Amazon to sell Annapurna silicon — Trn3SR SRAM decode 'no longer needs Cerebras', Graviton vs Vera/x86 cost-per-core, Trainium4 8x HBM4 12-Hi, Astera Scorpio/Leo/Aries content; NVLink Fusion option on Trainium4
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned
- [[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]] — SK hynix prepares a 2027 memory-on-GPU prototype; the owner of the bonding step is undecided.

## Legacy Callouts

<!-- Auto-managed by /archive-callouts. Addressed callouts older than the sweep threshold (default 180 days) are moved here from their original sections as plain bulleted entries: `- **<addressed-date>** · <type> · <section> · raised <fresh-date> → <body>` with a `**Response:**` sub-bullet. Sorted descending (newest first). Do NOT hand-edit. To exempt a callout from sweeping, add `[[pinned]]` to its header in-place. -->

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$273B→~$302B (+10.7%); Forward P/E ~34.3x→~38.0x (+10.8%). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$297B→~$273B (-8.2%); Forward P/E ~37.3x→~34.3x (-8.1%). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Forward P/E ~34.5x→~37.3x (+8.0%); Market Cap ~$275B→~$297B (+7.8%). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$293B→~$275B (Δ-6.2). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$309B→~$293B (Δ-5.1). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$322B→~$309B (Δ-4.0). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 2 material. Largest Δ: Market Cap ~$494B→~$322B (Δ-34.9). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$485B→~$494B (Δ1.9). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E ~64.7x→~58.9x (Δ-8.9). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E ~73.8x→~64.7x (Δ-12.3). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E ~77.1x→~73.8x (Δ-4.3). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261008-014025)]]


### 2026-09-30
- Numbers refresh: 3 metrics updated, 2 material. Largest Δ: Market Cap ~$449B→~$597B (Δ33.0). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20260930-003640)]]

### 2026-09-02
- Numbers refresh: 3 metrics updated, 1 material. Largest Δ: Forward P/E ~102x→~59x. Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20260902-220539)]]
### 2026-04-27
- Initial thesis created. Conviction: medium — Intel under Lip-Bu Tan is a real turnaround with government backstop limiting downside, but the 100%+ rally has captured the easy upside and the next leg requires compound execution across 18A profitable yield (end-2026), 14A external customer scale (2028), and Coral Rapids agentic-AI competitive return (2028+) — each individually plausible, the combination tight; non-consensus angle is that Diamond Rapids SMT regression makes Intel structurally weakest x86 vendor at the agentic-AI inflection it claims to lead, and the CHIPS-Act 50.1% IFS ownership rule forecloses the optimal capital structure (pure-play foundry spin) for 5+ years.
- Linked to [[Compute & AI Compute Accelerators]] sector note (renamed from `GPU & AI Compute Accelerators` to `Compute & AI Accelerators` per H1). Frontmatter `sector:` updated to `Compute & AI Accelerators`. Intel added to sector Active Theses + Recent Research; CPU-layer competitive analysis (Sekar 9-metric framework, latency advantage of CPU-heavy mix, three-way price/perf/watt positioning across NVDA Vera Olympus ARM / AMD Venice Dense x86 / hyperscaler-captive ARM Graviton5+Cobalt+Axion / merchant ARM Ampere+Phoenix / Intel Diamond Rapids+Granite Rapids+Clearwater Forest) integrated into sector Competitive Dynamics + Product Level Analysis + Investor Heuristics non-consensus insight #7. Wikilinks added at all Intel mentions in sector note.
- Addressed user callouts: yield + advanced-packaging questions — added two §Industry Context subsections detailing 18A's ~10pt structural yield gap vs mature TSMC N2, 14A's parallel-to-A14 timing, MSFT/AWS/Tesla as geopolitical anchors (not TSMC overflow), and Foveros as Intel-fabbed-silicon moat with the pure-packaging-foundry pivot foreclosed by CHIPS 50.1% rule + customer-trust constraint. Conviction unchanged: confirms and substantiates the structural-second-source framing already in non-consensus Insight #3.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: 3:1:1 research:pre-train:post-train allocation favors flexible/general-purpose compute (NVIDIA H200/B200/Rubin) over fixed-function inference silicon — neutral-to-negative for Intel's Gaudi inference positioning; reinforces structural-second-source framing of x86 server CPU thesis. Conviction unchanged.
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: Hyperscaler custom-silicon (TPU 8T 9,600 chips, 8I 1,152 chips) outscaling Intel's Gaudi/inference roadmap; "agentic chip design" co-design tightening between Broadcom and Google further forecloses Intel-as-fab+design path. Reinforces Bear Case driver. Conviction unchanged.

### 2026-05-12 (/sync)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Q1 2026 sixth-consecutive-beat ($13.58B rev, $0.29 non-GAAP EPS +123% YoY, $(0.73) GAAP on $4.07B Mobileye impairment), 18A "**two quarters ahead of plan**" cost-target landing mid-2026 (CFO Zinsner), EMIB cost arbitrage ($900–1,000 CoWoS Rubin vs "low hundreds" EMIB), Diamond Rapids slipped 2026 → mid-2027 (Jaykihn Apr 2026), AMD EPYC **41.3% Q4 2025 / 28.8% units** (Mercury — first quarter >40%), Apple preliminary 14A deal (WSJ May 8, +14% rally), Fab 34 Apollo $14.2B buyback closed Apr 1, Paisner shareholder lawsuit seeking to void USG 10% stake. Sell-side consensus $66 vs $109 share / $585–628B market cap / 117x forward; SOTP $43–73 illustrates 35–60% downside if synergy premium fails. Conviction **unchanged at medium** — Q1 beat + 18A 2-qtrs-ahead are structural credibility positives, offset by Diamond Rapids slip + AMD 41.3% Q4 2025 compounding the x86 server share-loss into 2026 base case and EMIB cost-arbitrage as material new IFS upside lever. Updated Summary, Bear Case, Catalysts, Conviction Triggers, Key Metrics, Outstanding Questions Q6, Industry Context, Business Model DCAI/OEM-channel, Bull Case bullet 1.

### 2026-05-19 (/sync)
- Cross-thesis propagation from [[Macro & Technology/800VDC Adoption]]: Macro note covers 800VDC rack-architecture transition + new quant-screening framework (AI-DC Rev/OP %, ROIC/EV-EBIT) across ~50 value-chain beneficiaries. INTC listed under §Adjacent exposure: Intel Foundry / CPUs are downstream consumers of any power architecture (Xeon 6 is the host CPU for Vera Rubin NVL72 per the Sept 2025 Nvidia/Intel collaboration); lower direct exposure than power-electronics or capital-equipment names. The macro's 800VDC adoption forecast does not materially change INTC's foundry-recovery or DCAI volume trajectory — the bottleneck cascade puts the binding constraints upstream (transformer/SST supply) and downstream (VPD modules), not at the silicon-host-CPU layer Intel competes in. Conviction unchanged at medium — neutral signal; macro is informational for understanding the rack-power context that Xeon 6 host CPUs ship into.

### 2026-05-22 (manual)
- Status change: portfolio-wide realignment — not in current Live Portfolio holdings; status active→monitoring.

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis enumerates Intel's 4-stage CPO roadmap (OCI chiplet 4T bidir @ ~5pJ/bit 2024 → glass optical bridge 2025 → 3D vertical coupling 2027) — roadmap-context datapoint, no thesis-level delta. Conviction unchanged (medium).

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: SemiAnalysis CPU landscape corroborates the §Insight #2 structural-second-source frame and adds two new adverse datapoints — (1) **8-channel Diamond Rapids-SP cancelled**, stranding the highest-volume server market on Granite Rapids while AMD's *new* 8-channel **Venice SP8** (128 Zen6c) attacks the enterprise stronghold exactly as Intel exits it; (2) **Clearwater Forest only +17% vs Sierra Forest** on a low-yield Foveros-Direct stack — read as a "yield-learning vehicle, not volume" (consistent with Intel barely mentioning it on the Q4'25 call). Reinforces existing Bear Case (no competitive P-core response ~20 quarters); no body edit (thesis already deeply covers the agentic-CPU frame). Conviction unchanged (medium, bearish lean).

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: Double-edged read on the silicon shortage. (+) Capacity scarcity at TSMC is building foundry-diversification momentum (Samsung Tesla AI5/AI6 dual-track + Samsung into Nvidia's DC supply chain, admin backing for Intel) and EMIB as a CoWoS-easing 2.5D alternative. (−) The article frames diversification as TSMC-*capacity*-driven, in direct tension with the thesis's non-consensus Insight #3 (Intel wins are geopolitical/hedge, NOT TSMC-overflow); and Intel-the-customer (Lunar/Arrow/Nova Lake on N3) is exposed to the same squeeze. Net neutral; conviction unchanged (medium, bearish lean).

### 2026-07-09
- Sector re-scoped: frontmatter `sector:` aligned to [[Sectors/Compute & AI Compute Accelerators]] (prior value resolved to no sector note, so sector propagation was silently skipped) — conviction unchanged; metadata hygiene per [[_Archive/Docs/2026-07-09 - Skills Audit Report]].
- Mental models pass: batch-3 evidence sweep populated ## Mental Models — the thesis's central mechanism FIRED (-21%/week from 904x trailing on 18A timeline doubt + AMD DC crossover, the two named stumble candidates); LOW trigger (AMD 50% server share) closing fast (46.2% Q1); HIGH 0/4 (external foundry $174M vs $1B bar); Google 3M-TPU packaging deal cuts against Insight #3's foreclosed-packaging claim; Paisner suit date error corrected (Mar 2026 not 2025) — conviction unchanged (medium); everything resolves Jul 23.

### 2026-07-11
- Status change: conviction medium → low — vault-wide multi-agent valuation scoreboard: 110x fwd P/E embeds compound perfection (18A yield, external foundry scale, Coral Rapids recovery) while external foundry revenue runs at $174M/qtr against the $1B/qtr bar, and AMD's Q1 server-revenue crossover (46.2%) confirms Intel is structurally weakest at the agentic-CPU inflection it claims to lead. Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-status 2026-07-11-063211)]]

### 2026-07-12
- Numbers refresh: 2 metrics updated, 0 material. Market cap ~$585-628B→~$552B (-5.6%), forward P/E ~117x→~102x (-13.2%); both below the 25% materiality threshold. EV/Revenue (TTM) fetch_gap (no FMP data). All other rows (share price, shares outstanding, EV/EBITDA, SOTP, quarterly financials, foundry metrics, capex, workforce, stakes, roadmap items) are custom metrics — left unedited. Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20260712-173930)]]

### 2026-07-12 (/numbers)
- Numbers refresh: 0 metrics changed (second same-day pass, ~1hr after prior refresh) — Market Cap and Forward P/E both identical to prior refresh after rounding. EV/Revenue (TTM) still fetch_gap. Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20260712-183935)]]

### 2026-07-14 (/sync)
- [[Research/2026-07-14 - Intel Foveros Direct vs CoWoS Advanced Packaging - deep-dive]]: Corroborates §Industry Context → Advanced packaging (Foveros = Intel-fabbed-silicon moat, not standalone external revenue) and adds a Foveros-Direct **yield-economics parity framework** the thesis lacked — CoWoS-L parity needs D0 <0.1/cm² (early Foveros ~0.2-0.25, mid 0.15, 18-24mo window), bond yield >98%, stack yield >75%; distinct from EMIB-2.5D's ~90% yields, sharpening the EMIB-external-path (Google-TPU deal) vs Foveros-Direct-3D-internal-only (Clearwater Forest) split. Tempers the ">$1B/customer" EMIB-cost read ("edge real but not sufficient"). Conviction unchanged (low).

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: TSMC "welcomes" EMIB-T amid CoWoS overflow (Google TPU v9 reportedly evaluating EMIB); TrendForce: up to 90% of Nova Lake compute tiles may move to 18A (reversing the >90%-on-N2 read); reported 18A yield ~85% + NVDA/OpenAI orders (weak sourcing) — conviction unchanged (low); first external-validation cluster in years, all unconfirmed — verify before any re-rate.

### 2026-08-13
- [[Research/2026-08-13 - INTC - Intel Should Raise Capital - deep-dive]]: SemiAnalysis $40B equity-issue hypo inverts Insight #5 (multiple as compression vs currency); not a disclosed action — conviction unchanged (low).
- [[Research/2026-08-13 - INTC SMIC TSM - SMIC N+3 vs Intel 18A Metal Pitch Teardown - deep-dive]]: SMIC 32.5 nm pitch ≠ leading-edge catch-up; 18A 36 nm M0 is PowerVia DTCO — conviction unchanged (low).
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]: EMIB-T now a credible CoWoS substitute at 2× reticle — supports the overflow/foundry option, not an 18A yield print — conviction unchanged (low).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Inert (Gate 2 fail); turnaround already priced as option value, [MC-8] melting-ice-cube overlay on the x86 IDM. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: papers reopen the CPO file without reopening the grade — shared-SOA FWM + no clock-forwarding — conviction unchanged (low).

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — Server CPU scarcity + Muse CPU wave colour only; monitoring adjacency — no 18A/foundry trigger — conviction unchanged (low).

### 2026-10-04
- [[Research/2026-10-04 - SPCX - Musk Confirms TSMC Terafab Talks - news]]: Soft — TSMC Terafab talks do not equal Intel exit; Apr Intel strategic-partner disclosure still on record; process split undisclosed — competitive colour only — conviction unchanged.

### 2026-10-05
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]]: Soft — Intel named among allied logic foundries gaining displaced demand under a China DUVi ban; policy advocacy, not enacted; no 18A/foundry trigger — conviction unchanged (low).

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: monitoring — an SK hynix base-die evaluation of Intel process is a first memory-customer feasibility look for IFS; the PDK-switch cost makes it a 2028+ option at best — no trigger — conviction unchanged (low).
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: challenges the "Terafab anchors Intel Foundry" leg of OQ#2 (Tesla 14A Terafab conversion) — TSMC in early talks dilutes, does not break, Intel's role (still the only other named partner); Intel fell on the news; no 14A roster change, HIGH/CLOSE untouched — conviction unchanged (low).
- [[Research/2026-10-08 - SPCX INTC TSM - Musk Rejects TSMC Terafab Takeover Intel 14A Sublease - news]]: FLAG trigger touch — → CLOSE "14A development is publicly slowed or cancelled by H1 2027": Tan's reaffirmation is evidence pointing away from CLOSE; HIGH (14A roster beyond Tesla) not touched (no new customer); but Musk's build-and-run makes Intel a licensor to a customer-operated fab, so the OQ "does the Tesla 14A Terafab commitment convert to material 2027–28 revenue?" stays open and arguably harder (licence ≠ IFS wafer revenue); reverses the 10-05 "TSMC dilutes Intel's role" read at the announced-structure level — conviction unchanged (low).

### 2026-10-13
- [[Research/2026-10-13 - NVDA - Vera Rubin OCP MGX 1.2 and Vera CPU Racks Shipping - news]]: NVDA Vera Rubin/MGX 1.2 open-rack + Vera CPU ship — competitive colour for x86/AI factory rack standards; monitoring only — conviction unchanged (low).

### 2026-10-16
- [[Research/2026-10-16 - SPCX TSM - TSMC Confirms Terafab Talks Insists It Must Run Texas Fab - news]] + [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]]: TSMC will only join Terafab as operator of its own lines; Tom's Hardware calls a TSMC presence beside on-site 14A "extremely complicated, if possible at all" → fork between 14A-only Terafab and TSMC lines displacing 14A volume; TSMC says Intel's internal capacity is in its plans; CLOSE leg (14A slowed/cancelled by H1 2027) not touched — conviction unchanged (low).

### 2026-10-19
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]]: Nvidia claims the high single-thread ground Intel held in the Haswell era and up to 2x vs the leading x86 part on agentic workloads (vendor benchmark); the Xeon 6 host slot under the Nvidia/Intel collaboration is a separate contest from standalone agentic racks — LOW/CLOSE untouched — conviction unchanged (low).

### 2026-10-20
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]]: Terafab reportedly copies Intel 14A in a captive fab → external 14A validation, licensing economics undisclosed; CLOSE (14A slowed/cancelled) not touched — conviction unchanged (low).
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]: TPU v9 adopts Intel EMIB-T at 45–50% substrate yield, a live test of Intel foundry packaging; yield is the near-term slip driver — conviction unchanged (low).

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — CPU Tight (25–30W lead times); Xeon racks at 46,000 cores at OCP — conviction unchanged (low).

### 2026-10-25 (/sync)
- [[Research/2026-10-25 - NVDA 000660 MU ISRG DE - Damnang Physical AI Explained Eight Layers - deep-dive]]: neutral, named-only — 18A/foundry triggers untouched — conviction unchanged.

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: Vik/Austin: TSMC prices CoWoS at will only while EMIB-T is yield-uncompetitive; +20% CoWoS widens the EMIB cost gap → lands on the advanced-packaging row (#2 emerging, sub-scale); Classiq quantum-software deal colour — 18A / Maia 2 / 14A / foundry triggers untouched — conviction unchanged (low).
- [[Research/2026-10-28 - NVDA ORCL INTC - Nvidia and Oracle Bring Vera CPU Instances Online Multi-Gigawatt OCI Superclusters Rubin HGX NVL8 Dual Xeon 6 Hosts Acceleron - news]]: OCI HGX NVL8 Rubin clusters on dual Xeon 6 hosts support the 'Nvidia $5B = x86 supply guarantee' reading; standalone Vera >2x dual Xeon 6980P Stream bandwidth makes the host role contestable next generation — conviction unchanged (low).

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: host-CPU attach argument only; Maia 300 demo is adjacent to the Maia trigger family — checked, not fired — conviction unchanged (low).
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]]: EMIB inventor places the hard yield step in bridge embedding + mixed-pitch attach (substrate/assembly), independent of Intel wafer yield; foreign-foundry dies 'conceptually very similar' → challenges §Industry Context 'packaging-only foundry pivot is not a real strategic option' (reason 1). PROPOSAL only, not rewritten: move 'foreclosed' to 'materialising, yield-gated' alongside the Google TPU packaging bookings; reason 2 (CHIPS 50.1%) untouched. Soft schedule-risk flag on Catalysts 'H2 2026 EMIB-T launches' ('will take a lot more work', ambiguous). Sponsored, inventor bias, no numbers — conviction unchanged (low).

### 2026-11-01
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]: Q3 catalyst resolved + Bear bullet — DC demand > supply into 2028, client crushed by memory, guide miss partly Fab 28; trigger check: CLOSE 'IFS Q4 loss >$3B' not touched (Q3 −$1.9B, narrowing); LOW 'AMD >50% share' touched qualitatively by STH Turin colour, not fired (no share number); 18A yield untested — conviction unchanged (low).

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: restates Q3 print (−23% AH on guide); Austin flags server CPU supply shortfall for many quarters. LOW leg (AMD EPYC share >50%) touched, not fired — no share figure; CLOSE legs untouched — conviction unchanged (low).

### 2026-11-07
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]: EMIB substrate short persists despite Ibiden prepay; industry est. ~45% EMIB substrate yield; ~40% capacity add mostly H2'27 — binds server CPU shipment growth — conviction unchanged (low).

### 2026-11-11
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]]: EPYC as TPU 8tx host and across >10 hyperscalers is another adverse datapoint for the LOW leg (AMD EPYC share >50%) — no share print, not fired; Rapidus slip restates how hard leading-edge ramps are (mild support for US-HQ alternative, cuts against 18A/14A timeline optimism) — conviction unchanged (low).
- [[Research/2026-11-11 - SPCX 000660 SNDK LRCX - Terafab Targets 1M Wafers Month 700k Memory DRAM HBM - news]]: Terafab restates Intel 14A (plus 2nm via Jiji) logic participation; no new terms — conviction unchanged (low).

### 2026-11-12
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]]: Adverse context for the LOW leg (AMD EPYC share >50%); no share print, leg not fired — conviction unchanged (low).

### 2026-11-13
- [[Research/2026-11-12 - NVDA AMD ARM INTC - Semi Doped Jensen Huang Resigns - video-transcript]]: Lip-Bu Tan named and dismissed as an Nvidia candidate; 'Intel just had a terrible quarter' and 'AMD crushing x86' are unquantified asides (EPYC-share LOW leg not tested) — weak, conviction unchanged (low).

### 2026-11-14
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]: Weak, unconfirmed chatter: Lip-Bu Tan cites ~'2 billion' of Crescent Island purchases (currency unspecified) and sell-side counts seven EMIB-T engagements [1×: X posts]; no 18A-yield, foundry-revenue or EPYC-share datapoint, so no trigger leg moves — conviction unchanged (low).

### 2026-11-17
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]: EMIB-T TPU chatter supports the packaging leg; shareholder suit after the 29% drop added to Risks — unchanged.

### 2026-11-18
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]]: Lost 8TX host socket (speculative reasons) and EMIB 'not in the game' remark are adverse colour; Risks bullet — weakened (mild), no trigger fired.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: First (unnamed) 18A-P customer and the Microsoft EMIB/Xeon deal support the foundry leg; ~70% 18A-yield chatter sits at the LOW threshold (<70%) and below HIGH (≥75% confirmed), so neither fires; the Microsoft deal is packaging, not Maia-on-18A — Catalyst — strengthened (mild), conviction unchanged (low).
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]: MS puts 2027 Intel WFE at ~$20.2B (+55%), one of the bank's upside scenarios that came true — context (capex intensity), no trigger touched — unchanged; conviction unchanged (low).

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: Google EMIB-T yields short of target, back to TSMC (unconfirmed) — Risks bullet; contradicts 16 Nov EMIB-T support (surfaced); no trigger touched — weakened (mild); conviction unchanged (low).

### 2026-11-23
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]]: Vik's verdict that Intel lacks durable moat, sustained demand and execution today is opinion and adds no evidence — Related Research only — unchanged; conviction unchanged (low).

### 2026-11-29
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]]: Dated EMIB-M (Trainium 3, 1H27) and EMIB-T (TPU v9, 1H28) customer roadmaps — stronger than "evaluating"; a packaging release valve from CoWoS — strengthened (mild); conviction unchanged (low).
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]]: Second-generation Google EMIB-T commitment (v9t→v10t) supports the foundry-packaging leg (2028+, single broker origin) — conviction unchanged (low).

### 2026-12-06
- Status change: status monitoring→active, set by rule (2 callouts in the note) — conviction unchanged (status only)

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: SK hynix Ohio plan would monetise stranded New Albany site work (later denied, see 1 Dec issue); memory allocation benefit is speculation — conviction unchanged (low).
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Author calls INTC a buy under 2x P/B — opinion — conviction unchanged (low).
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Ibiden moving capacity to Intel EMIB is a packaging win — supportive — conviction unchanged (low).
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Supply-limited into 2027; 14A still has no named customer — mixed — conviction unchanged (low).
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]]: Graviton cost-per-core pressure on x86 in cloud-native — challenges server-CPU share — conviction unchanged (low).
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Terafab leaning on Intel's 14A licence and engineers — constructive for INTC as process licensor — conviction unchanged (low).
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Claimed 9x-reticle packaging lead vs TSMC (still in development) supportive; sub-20% yields on a Google/MediaTek TPU `[chatter]` and AWS 'no second foundry' — packaging and wafers are two different stories — conviction unchanged (low).

### 2026-12-09
- Intel Q3 results: separated product-driven factory absorption from externally contracted foundry demand — conviction unchanged; see the revised case and catalyst assessment.

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: EMIB-T named as a packaging alternative with yield challenges — conviction unchanged.

### 2026-12-31
- Numbers refresh: 3 metrics updated (3 FMP), 1 material. EV/Revenue (TTM) ~11.1x→~5.6x (-49.3%). Snapshot: [[_Archive/Snapshots/INTC - Intel (pre-numbers 20261231-013433)]]
- [[Research/2026-12-31 - 000660 - SK hynix installs validation equipment for a 2027 DRAM on GPU prototype - news]]: Log-only; indirect context only: only evidence of Intel involvement is a job posting naming it as a possible collaborator. — conviction unchanged (low).
