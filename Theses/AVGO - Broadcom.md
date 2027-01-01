---
publish: true
date: 2026-04-14
tags: [thesis, semiconductors, AVGO, AI-infrastructure, custom-ASIC, networking]
status: active
conviction: high
sector: Custom Silicon & Networking Semiconductors
ticker: AVGO
key_metrics_last_refreshed: 2026-12-31
quartr_id: 5734
---

# AVGO — Broadcom

## Summary

9 December 2026. Broadcom’s last reported AI semiconductor revenue was $16.7B in Q3; the $21.7B Q4 figure was its forecast, not a reported result as of this Sydney-morning review. A custom accelerator award and the switching silicon attached to that deployment generate different gross profit, and neither is guaranteed by the cloud customer’s total capex [Company disclosure](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-third-quarter-fiscal-year-2026-financial). Hyperscalers can own architecture and pay Broadcom for high-speed I/O, physical implementation and networking; with Broadcom covering several of those functions, custom-chip share is a poor standalone measure of its bargaining power.

## Key Non-consensus Insights

- **Broadcom is the indispensable substrate beneath both ecosystems, not the "Android to Nvidia's Apple".** Hyperscalers use both Nvidia GPUs AND Broadcom networking/switching silicon in the same clusters. Tomahawk sits in the data path regardless of compute vendor: Nvidia GPUs, custom ASICs, or AMD accelerators. Revenue growth does not require Nvidia to lose share, reducing the zero-sum risk narrative that compresses AVGO's multiple when NVDA sells off.

- **The VMware "revolt" is the Hock Tan playbook working exactly as designed: FY25 results validate the financial thesis even as customer narrative stays negative.** Pre-acquisition VMware operating margin 13–22% → 78% in 24 months (largest software M&A margin expansion ever recorded). 87–90% of top 10,000 enterprise customers migrated to bundled VCF subscription; ARR +19% YoY; FY25 software revenue $27B (+26% YoY) at 78% op margin = ~$21B annualised software operating income. Software segment alone worth ~$250B at 12× multiple, 3.6× the $69B purchase price in 24 months. The 30,000 Nutanix migrations represent <15% of the ~200K addressable base; Tan deliberately shed low-value SMBs to concentrate wallet on Global 2000 accounts at 5–10× ARPU uplift. Same playbook executed faster + larger than CA (2018) and Symantec (2019). Customer sentiment remains "negative" per Nutanix CEO; deal is a financial home run at sustained reputational cost. **EU CISPE complaint (March 2026) and Siemens litigation are the only undiscounted risks**; adverse outcomes could break European pricing model (~25% of revenue base).

- **Custom ASIC in-sourcing risk is structurally overstated because the market underestimates the compound complexity of leading-edge chip design.** Google has built TPUs for over a decade and still relies on Broadcom for advanced SerDes (224G), memory controllers, advanced packaging, and TSMC supply chain orchestration. April 2026 deal extends partnership through 2031. Taping out 3nm/2nm accelerators with HBM4 integration requires decades of silicon IP that only Broadcom and (to a lesser extent) Marvell possess.

- **The Ethernet vs. InfiniBand battle has already tipped, and the market hasn't fully repriced the networking TAM expansion.** Tomahawk 6 (102.4 Tbps) in volume shipments March 2026, two+ quarters ahead of Nvidia's Spectrum-X1600. UEC 1.0 live and natively supported; hyperscalers validating RoCE at scale for AI training. 80-90% merchant switching share creates a chokepoint moat arguably more durable than custom ASICs: zero customer concentration, every AI deployment needs switching silicon.

- **Six confirmed XPU customers represent a structural demand flywheel with unusually strong management alignment.** Step-function from 3 (Google, Meta, ByteDance) to 6 (adding OpenAI, Anthropic, plus a sixth confirmed on the Jun 3 call), each committing multi-year design cycles with escalating volume. Supply chain secured through 2028; $100B+ AI revenue target for 2027 backed by a $73B disclosed AI backlog and committed deployments with quantified gigawatt targets. CEO compensation tied to $60-120B AI revenue milestones by 2028-2030. Tan has never missed a major strategic target in 20 years. SemiAnalysis (Aug 2026) adds a mix channel: if OpenAI + Anthropic outbid for incremental GW (frontier tokens as high as $100M/MW vs sub-$30M/MW open TaaS), custom XPU programs already named as AVGO customers get more, not less, of the closed-lab compute budget [1×: SemiAnalysis]. Orthogonal to VMware and Ethernet. AVGO has no `## Conviction Triggers`.

## Outstanding Questions

- ~~What is the net revenue impact of VMware churn?~~ **Largely answered by FY2025 results**: software revenue +26% YoY to $27B, ARR +19%, op margin 13–22% → 78%. The 30,000-customer-loss vs Global 2000 ARPU-uplift math nets emphatically positive on financial metrics. Remaining open question: **what is VMware net revenue retention (NRR) at granular cohort level on the Global 2000?** Broadcom does not disclose this; if NRR <100% even on strategic accounts, the thesis cracks. Watch metric for FY27/FY28.
- **EU CISPE complaint outcome and Siemens litigation precedent**: how quickly does the EU Commission act on the March 2026 complaint, and what behavioral commitments could be imposed (price ceilings, forced unbundling, VCSP-like channel program restoration in Europe)? Siemens win in US Delaware court would set the legal template for other Global 2000 customers refusing the price hike.
- Can Broadcom sustain 5+ XPU customer relationships simultaneously without design team bandwidth becoming a constraint? Each custom accelerator engagement requires dedicated engineering teams through multi-year design cycles.
- Will Ethernet definitively displace InfiniBand for large-scale AI training (>100K GPU clusters), or will InfiniBand retain a performance niche for the largest frontier model training runs?
- How does Apple's Proxima chip timeline extend beyond Wi-Fi/BT? The RF FBAR business (~$2.7B, 65% of Apple-related revenue) is now contracted under Apple's July 2026 >$30B multiyear agreement through 2031 (15B US-made chips, $1.5B Fort Collins expansion); the residual question is whether Proxima insourcing still proceeds inside that envelope after 2031.
- Is the $100B+ AI revenue 2027 target achievable if hyperscaler capex growth decelerates from current rates? Sensitivity to a capex pause vs. a capex cut matters.
- What is Marvell's competitive trajectory? Their custom ASIC share (~13-15%) and AWS Trainium relationship could narrow the gap if execution improves.
- How does the AI capex timing mismatch ([[AI Bubble Risk and Semiconductor Valuations]]) affect Broadcom's demand curve if enterprise AI monetization lags infrastructure investment?

## Business Model & Product Description

Broadcom's business model is a dual-engine compounder: part "Intel Inside" (indispensable silicon IP embedded in every AI data center) and part "Oracle of infrastructure software" (mission-critical enterprise subscriptions with decade-long switching costs). The ~68/32 semiconductor/software revenue split (software share compressing as AI semis hypergrow) creates uniquely diversified AI exposure: the semiconductor segment rides the hyperscaler capex cycle through custom XPUs and networking silicon, while the software segment (VMware, CA Technologies, Symantec) generates high-margin recurring revenue that decouples Broadcom from semiconductor cyclicality. CEO Hock Tan's acquisition playbook (acquire sticky franchise software, eliminate bloat, convert to subscription, raise prices) has been executed successfully three consecutive times, creating an expanding annuity base that funds semiconductor R&D and customer co-development. The result is 69% adjusted EBITDA margins on ~$22B quarterly revenue.

Broadcom operates through two primary segments:

### Semiconductor Solutions (~68% of revenue)

**Custom AI Accelerators (XPUs):** Co-designed application-specific integrated circuits built in partnership with hyperscale customers. Six custom-chip customers confirmed on the Jun 3 call: Google (TPUs), Meta (MTIA), ByteDance, OpenAI, Anthropic, and a sixth undisclosed. Broadcom provides the hardest IP blocks that hyperscalers cannot replicate internally: advanced SerDes (224G), memory controllers, HBM4 integration, advanced packaging coordination, and supply chain orchestration across TSMC at leading-edge nodes (3nm/2nm). AI revenue reached $10.8B in Q2 FY2026 (+143% YoY), guided to $16.0B for FQ3 (+200%+ YoY) and "in excess of $100B" for 2027 on a $73B disclosed backlog. The Anthropic-Google deal locks Broadcom as Google's primary custom silicon partner through 2031.

**Ethernet Networking Silicon:** Merchant switching and routing chips for data center fabrics. Tomahawk series holds 80-90% of merchant switching silicon market share. Tomahawk 6 (102.4 Tbps) entered volume shipments March 2026, at least two quarters ahead of Nvidia's Spectrum-X1600. Jericho routing silicon complements the switching portfolio. Natively supports UEC 1.0 standard (multipath packet spraying, Link-Layer Retry, Credit-Based Flow Control). Serves as compute-agnostic infrastructure: every AI cluster requires switching silicon regardless of whether the compute is Nvidia GPUs, Google TPUs, or Meta MTIA.

**Broadband:** Cable modem (DOCSIS), DSL, fiber optics, and PON chipsets for service providers and enterprise networking.

**Wireless:** RF front-end components including custom Wi-Fi/Bluetooth chips and FBAR (Film Bulk Acoustic Resonator) filters. Apple is the largest customer, with FBAR-related revenue of ~$2.7B (~65% of Apple-related revenue). July 2026: Apple committed >$30B multiyear through 2031 (FBAR + custom wireless, 15B US-made chips, $1.5B Fort Collins fab expansion), contractually locking the durable half of the relationship; Apple's Proxima chip still in-sources Wi-Fi/BT functions (replacing ~$2.7B in 2026).

**Storage & Server Connectivity:** SAS/SATA controllers, RAID adapters, host bus adapters, and PCIe switches for enterprise storage infrastructure. Mature, cyclically recovering segment.

### Infrastructure Software (~32% of revenue)

**VMware Cloud Foundation (VCF):** Enterprise virtualization and private cloud platform, the dominant on-premise virtualization layer for enterprise data centers. Converted from perpetual licenses to bundled VCF subscriptions under Hock Tan's playbook, deliberately shedding 30,000 low-value customers (migrated to Nutanix) while forcing remaining Global 2000 enterprise accounts into dramatically higher per-customer revenue. VMware is embedded in production workloads with decades of accumulated configuration; migration risk for mission-critical applications is measured in years, not months.

**CA Technologies:** Mainframe software for large enterprises and government, including systems management, security, and DevOps tools. Acquired 2018; converted to a high-margin software annuity following the same "acquire sticky franchise, eliminate bloat, raise prices" playbook.

**Symantec Enterprise:** Enterprise cybersecurity software including endpoint protection, web security, email security, and data loss prevention. Acquired 2019; similarly restructured into a focused, high-margin recurring business.

**Brocade:** Fibre Channel SAN (Storage Area Network) networking switches and directors for enterprise storage infrastructure.

## Industry Context

### The AI Infrastructure Buildout: Structural, Not Cyclical
Hyperscaler capex hit ~$410B in 2025; 2026 guides total ~$700B+ (Alphabet raised to $205B, Amazon ~$220B). This buildout differs from prior semiconductor cycles because demand is contractually committed years forward: Google, Meta, OpenAI, and Anthropic have disclosed multi-year silicon procurement agreements rather than placing speculative orders. The J.P. Morgan framework requiring $650B in annual AI revenue to justify current capex levels remains a macro risk, but the deployment timeline has shifted from speculative to committed with supply chains locked through 2028.

### Custom ASIC vs. GPU: Complementary, Not Competitive
The market persistently frames custom silicon as a threat to Nvidia's GPU dominance. The reality is more nuanced: hyperscalers run mixed fleets of GPUs (for general training and emerging workloads) and custom ASICs (for high-volume inference and workload-specific training). Google runs both Nvidia GPUs and Broadcom-designed TPUs. Meta runs both Nvidia GPUs and Broadcom-designed MTIA chips. This complementary dynamic means Broadcom's XPU growth does not require Nvidia to lose share; both can grow simultaneously as total AI compute demand expands. In optical networking, late-December 2026 DSP shortages pushed some 1.6T transceiver prices up 25–30% [1×: China Securities Net via trendforce.com]; Broadcom is put second to Marvell in high-end DSPs at 20–30% [1×: China Securities Net via trendforce.com], and the FTC second request on Marvell's purchase of Lumentum gives shared module customers more time to qualify an alternative supplier, although no such switch has been reported. Counterpoint adds that custom-ASIC HBM demand could be 35 times larger in 2028 than in 2024, mostly through more deployed accelerators, with HBM3E still 56.3% of those bits [1×: Counterpoint Research]; splitting prompt processing and token generation between accelerators would also raise interconnect traffic, but the forecast assigns no share to Broadcom ([[Research/2026-12-31 - 000660 - AI Chip Memory Demand to Surge 35-Fold, Shifting HBM Race to Capacity - news]]). On 31 December TrendForce said only Broadcom and Marvell can reliably supply the most advanced optical DSPs, with some new orders waiting until the end of 2028 [1×: TrendForce via benzinga.com] ([[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]). Broadcom must reserve TSMC capacity about nine months ahead [web: benzinga.com, citing AAOI CFO Stefan Murry], so it cannot quickly absorb customers Marvell cannot serve; no switching between the two was reported.

### The Ethernet Architectural Transition
AI cluster networking is undergoing a generational shift from proprietary (Nvidia InfiniBand) to open (Ethernet/UEC). The Ultra Ethernet Consortium released UEC 1.0 in 2025, implementing multipath packet spraying, Link-Layer Retry, and Credit-Based Flow Control that closes the performance gap with InfiniBand. Broadcom's Tomahawk 6 (102.4 Tbps, volume shipping March 2026) natively supports UEC 1.0 and is at least two quarters ahead of Nvidia's Spectrum-X1600. The adoption of 800G is accelerating 100x faster than prior generation transitions. This architectural shift benefits Broadcom regardless of which compute silicon (Nvidia GPU, Google TPU, Meta MTIA) customers deploy, because the networking fabric is compute-agnostic.

**Architectural tradeoffs** (full sector-level compare in [[Sectors/Custom Silicon & Networking Semiconductors.md]] §Macro shifts → Ethernet vs InfiniBand: protocol-level compare): Ethernet was historically lossy; UEC 1.0 closes the gap with credit-based flow control + link-layer retry. Latency: Ethernet 250–400 ns scale-out (Tomahawk 6) and 250 ns scale-up (Tomahawk Ultra) vs InfiniBand 90–110 ns. RDMA: RoCEv2 over Ethernet vs InfiniBand native verbs (now near-parity post-UEC). Scaling ceiling: ~1M endpoints with UEC + Jericho 4 scale-across vs ~10K endpoint subnet limit on InfiniBand. TCO at 800G: Ethernet $250–400 per port vs InfiniBand $400–600, 30–40% TCO advantage. Vendor concentration: Ethernet multi-vendor (Broadcom, Marvell, Nvidia, Cisco, Arista) vs InfiniBand 100% Nvidia-controlled post-Mellanox 2019. Why Ethernet wins by 2027 (Dell'Oro): UEC closed the gaps, multi-vendor merchant silicon out-iterates Nvidia's annual cadence, hyperscaler operators have Ethernet skill at scale, 30–40% TCO advantage holds, AI clusters past 100K XPUs exceed InfiniBand subnet design comfort zone. InfiniBand persists in classic HPC (sub-100 ns required for genomics/weather/fusion) and Nvidia-bundled new builds.

**Does Nvidia have an Ethernet solution? Yes: Spectrum-X**. Spectrum-4 switch ASIC + BlueField-3 DPU + ConnectX-7/8 NICs, marketed as Nvidia's AI-optimised Ethernet stack for customers who refuse InfiniBand lock-in. Q1 2025 revenue +760% YoY to $1.46B (~21% of data-center switch share). Spectrum-X1600 (102.4 Tbps) targets the same socket as Tomahawk 6 but slips to H2 2026, 6 months behind. Strategic posture: Spectrum-X exists to defend Nvidia's networking attach rate when GPUs are sold without InfiniBand; the 6-month cadence gap is empirical evidence that Nvidia cannot match merchant-silicon iteration in networking. The implication for the AVGO thesis is the inverse of the implied competitive threat: Spectrum-X validates that Ethernet wins the AI back-end (otherwise Nvidia would not have built it), and Broadcom's Tomahawk 6 + Jericho 4 + Tomahawk Ultra triple-play captures architectural rent across scale-out + scale-across + scale-up tiers without depending on which compute (Nvidia, Google, Meta, OpenAI, Anthropic) wins. Spectrum-X is an Nvidia hedge, not a Broadcom-killer.

> [!question] 2026-04-26 → Addressed 2026-04-26
> **Prompt:** *What are the architectural / performance tradeoffs of Ethernet vs. InfiniBand. Does Nvidia have an Ethernet solution?*
>
> **Response:** Tradeoffs covered in expanded subsection — Ethernet historically lossy (UEC 1.0 closes the gap), 250–400 ns latency vs InfiniBand 90–110 ns, RoCEv2 vs native verbs (near-parity post-UEC), ~1M-endpoint scaling ceiling vs ~10K subnet limit, 30–40% TCO advantage at 800G, multi-vendor vs 100% Nvidia. Ethernet wins back-end AI by 2027 (Dell'Oro); InfiniBand persists in classic HPC + Nvidia-bundled new builds. Yes — Nvidia's Ethernet solution is Spectrum-X (Spectrum-4 ASIC + BlueField-3 DPU + ConnectX-7/8); Q1 2025 revenue +760% YoY to $1.46B but Spectrum-X1600 (102.4 Tbps) slips 6 months behind Tomahawk 6. Spectrum-X validates Ethernet wins (otherwise Nvidia would not have built it) and is an Nvidia hedge, not a Broadcom-killer. Full analysis in §Industry Context → The Ethernet Architectural Transition (expanded with tradeoffs paragraph + Spectrum-X paragraph) and [[Sectors/Custom Silicon & Networking Semiconductors.md]] §Macro shifts → Ethernet vs InfiniBand — protocol-level compare.
### VMware and the Private Cloud Moat — Acquisition Performance Update (April 2026)

**The 30-month verdict: financially the most successful software M&A integration in semiconductor history; operationally the most controversial.** Acquired November 2023 for $69B, VMware anchors an infrastructure-software segment running at 78% operating margin (the largest software margin expansion ever recorded in a public-market integration), now ~32% of revenue ($7.2B in Q2 FY2026, +9% YoY), a shrinking mix share only because AI semis grow faster. The customer narrative remains intensely negative (1,000%+ price increases, 30,000+ Nutanix migrations, EU antitrust complaints, ongoing Siemens litigation), but Broadcom's financial results validate that this is the Hock Tan playbook executing exactly as designed: deliberately shed low-value SMB customers to maximize wallet share on the Global 2000 base.

**Financial transformation: the key data points**:

| Metric | Pre-acquisition (VMware standalone, FY2023) | Q4 FY2025 (Broadcom integrated) | Q1 FY2026 |
|---|---|---|---|
| Operating margin | 13–22% (range over prior 3 years) | 78% (up from 67% Q4 FY2024) | ~78% sustained |
| Software gross margin | ~80% | 93% | 93% |
| Infrastructure software revenue | ~$13B annualised | $6.9B (+19% YoY); $27B FY2025 (+26% YoY) | $6.8B (+1% YoY); VMware-specific revenue +13% |
| ARR growth | flat-to-low single digits | +19% YoY | +19% YoY |
| Total contract value bookings | n/a | $10.4B (Q4 FY25) vs $8.2B prior year | $9.2B |
| % of top 10,000 enterprise on VCF | 0% (perpetual licenses dominant) | 87%+ (Q3 FY25); >90% mentioned management commentary | 90%+ |
| Customers migrated perpetual → subscription | 0 | 300,000+ (cumulative through Q1 FY26) | 300,000+ |

The pre-vs-post operating margin delta of **13–22% → 78% in 24 months** is the largest software-M&A margin expansion ever recorded. This is the empirical answer to whether the Hock Tan playbook works on assets above $50B purchase price (it does, faster than CA or Symantec analogs).

**Customer churn: what's actually leaving**:

| Migration evidence | Detail | Source |
|---|---|---|
| Nutanix total customer count | 29,290 at Q4 FY2025 (+800 in quarter), up from ~26,500 pre-acquisition | Nutanix Q4 FY25 |
| Nutanix new customers FY2025 | 2,700, highest in 4 years; "VMware diaspora" cited as primary driver | Nutanix earnings |
| Nutanix Q4 FY2025 revenue | $653M (+18% YoY); GAAP profit $38.7M (turning $126M loss prior year) | Nutanix Q4 FY25 |
| Nutanix FCF FY2025 | $750M (30% margin) | Nutanix Q4 FY25 |
| Cumulative Nutanix wins from VMware | ~30,000 over multi-year period (Nutanix CEO claim) | Nutanix CEO commentary |
| Total addressable VMware customer base | ~200,000 (Nutanix CEO sizing) | Nutanix CEO commentary |
| Nutanix penetration of TAM | ~15% so far, with explicit goal of "majority" | Nutanix CEO |
| Gartner forecast | 70% of enterprise VMware customers will migrate 50%+ of workloads by 2028 | Gartner 2025 Server Virtualization Market Guide |

**Named migrations**: Western Union (~1,200 applications, ~4,000 cores to Nutanix), Computershare (~24,000 VMs), AT&T (settled Nov 2024 after suing over 1,050% price increase quote), and many SMBs unnamed. The migration pattern is **bimodal**: first wave (immediately after acquisition close) of customers fleeing renewal cost shock; **second wave underway in 2026** of customers who renewed initially but are now reconsidering as VCF 9 forced-upgrade deadline (October 2027) approaches.

**Pricing economics: the playbook in numbers**: Broadcom moved customers from perpetual licenses (one-time + ~20% annual maintenance) to bundled VCF subscriptions (annual recurring). Real-world price quotes for refusal-to-bundle scenarios:
- AT&T: 1,050% annual increase → $50M migration cost estimate
- Computershare: 10–15× renewal quote → migrated 24,000 VMs in <1 year
- Typical SMB: 800–1,500% increases reported across the customer base
- Channel partner network: VCSP (VMware Cloud Service Provider) program terminated in Europe Jan 2026, direct trigger for CISPE EU competition complaint
- Mandatory bundling: products customers don't need bundled into VCF; minimum commitments based on potential not actual usage; upfront payment requirements

**Legal and regulatory landscape (updated August 2026)**:

| Front | Status | Impact if adverse |
|---|---|---|
| **AT&T lawsuit** | **Settled Nov 21, 2024** (terms undisclosed); telco originally suing over 1,050% price increase | Closed; no further exposure |
| **Siemens lawsuit (US District Court Delaware)** | **Active**. VMware filed copyright infringement March 2026 alleging Siemens listed "thousands of unlicensed copies." Magistrate Judge Hatcher recommended denying Siemens' motion to move to German courts (April 2026); no final district-court ruling as of August 2026 | Sets legal template for Global 2000 customers refusing the price hike; Siemens win could trigger broader contract-renegotiation wave |
| **CISPE EU competition complaint (March 2026)** | EU Commission assessing in standard procedure; Broadcom moved to withhold US-counsel correspondence and suspend the Commission's RFI pending its appeal (May 2026). Triggered by Broadcom's January 2026 termination of VMware CSP program in Europe + cumulative 1,000%+ cost increases | EU interim measures or forced unbundling could break the VCF subscription pricing model in Europe (~25% of revenue base) |
| **CISPE General Court annulment action** | Pending; separate appeal seeking to overturn original EU Commission approval of the $69B acquisition | Low probability of full annulment; high probability of behavioral commitments imposed on EU pricing |
| **EU CISPE characterization** | "Death sentence" for European cloud service providers; "blank cheque to raise prices, lock-in, and squeeze customers" | Reputational + ongoing regulatory friction in Europe; precedent for follow-on national competition cases |

**Comparison to prior Hock Tan playbook executions**:

| Metric | CA Technologies (2018, $18.9B) | Symantec Enterprise (2019, $10.7B) | VMware (2023, $69B) |
|---|---|---|---|
| Operating margin pre → 24mo post | ~25% → ~70% | ~28% → ~75% | 13–22% → 78% (faster + larger) |
| Customer base shrinkage | ~30% (mid-market exit) | ~40% (consumer divestiture) | Estimated 15–20% (so far; Gartner forecasts 70% by 2028) |
| Strategic-account ARPU uplift | 3–5× | 4–6× | 5–10× (varies by segment) |
| Time to free cash flow accretion | ~18 months | ~12 months | ~12 months |
| Major litigation events | Limited | Limited | AT&T (settled), Siemens (pending), CISPE EU |
| Margin verdict 24 months out | Playbook worked | Playbook worked | **Playbook working: margins exceed both prior franchises** |

**Is the deal working out for Broadcom? Yes, by the metrics that matter to equity holders**:
1. **Financial: emphatically yes**. $27B FY25 software revenue at 78% op margin = ~$21B annualised software operating income alone. At even a conservative 12× multiple, the software segment is worth ~$250B, 3.6× the $69B purchase price in 24 months.
2. **Strategic: yes**. VMware decouples ~32% of Broadcom revenue (Q2 FY2026 mix, shrinking as AI semis hypergrow) from semiconductor cyclicality, providing the recurring annuity that justifies AVGO's premium multiple to NVDA. Without VMware, AVGO would trade closer to a pure-cyclical semis multiple (15–20× vs current ~17.7× on the FMP FY2026E basis), so on that basis the market is paying little of the diversification premium the software annuity would otherwise justify.
3. **Customer relationship: deliberately bad**. The playbook tolerates negative customer sentiment because the remaining Global 2000 base has switching costs measured in years (mission-critical workloads with decades of accumulated configuration) and the discarded SMBs were structurally unprofitable at the per-customer support cost. The 30,000 Nutanix migrations represent <15% of the addressable base; the remaining 85% are the high-value accounts the playbook targets.

**What could break the thesis from here**:
- **EU CISPE adverse outcome**: forced unbundling, price ceiling, or interim measures in Europe (~25% of software revenue base)
- **Siemens litigation precedent**: a Siemens win establishing a template for Global 2000 refusal of the price hike could trigger contract-renegotiation wave
- **VCF 9 cliff (October 2027)**: forced upgrade creates another customer migration window; second-wave attrition could exceed first-wave
- **Nutanix continued share gain**: at current 2,700 new logos/year, Nutanix penetrates 5–7% of remaining VMware base annually; sustained for 5 years = 25–35% addressable-base loss
- **Net revenue retention disclosure**: Broadcom does not disclose VMware net revenue retention (NRR) at granular cohort level. A disclosure that NRR is below 100% on Global 2000 strategic accounts (despite per-account ARPU uplift) would invalidate the thesis. Bear case watch metric.

**The honest read**: this is a financial home run that came at a sustained reputational cost. The customer narrative will remain negative for years because the playbook depends on it being negative. Tan deliberately makes the 30,000-customer cohort uneconomical to retain because forcing them to leave concentrates wallet on the Global 2000 base. The EU regulatory front is the principal undiscounted risk. The financial and strategic returns are already validated; the question is the durability of the price increases against political and legal pressure over a 3–5 year window.

### Competitive Landscape
- **Nvidia**: Dominant in general-purpose AI compute (70-95% GPU share) and building a proprietary full-stack (NVLink, InfiniBand, CUDA). Complementary to Broadcom in most deployments, competitive only in networking. Nvidia's Spectrum-X Ethernet revenue grew 760% YoY to $1.46B but remains far behind Broadcom's installed base.
- **Marvell**: Closest custom ASIC competitor (~13-15% share). AWS Trainium 2 partnership is the key engagement. Networking silicon (Teralynx) trails Broadcom by 1-2 generations: 12.8 Tbps shipping vs. Broadcom's 102.4 Tbps.
- **Huawei (China-only)**: Self-designed Ascend AI accelerator with full vertically integrated stack: in-house HBM (128GB/1.6 TB/s on 950PR shipping Q1 2026, scaling to 144GB/4 TB/s on 950DT Q4 2026), custom CANN training toolkit, Atlas SuperPoD/SuperCluster systems (up to 520K chips, 524 EFLOPS FP8). Validates the "non-Nvidia, vertically integrated AI compute" architectural pattern at hyperscaler scale, supporting Broadcom's XPU thesis directionally, though Huawei is not a Broadcom customer (China geopolitical isolation), its commercial success demonstrates that custom ASIC-class architectures can capture >$5B annual revenue (ByteDance order alone).
- **AMD**: Acquired Pensando for DPU capability; Pollara 400 is UEC-ready. Lacks merchant switching silicon. ROCm software ecosystem remains immature vs. CUDA.
- **Intel**: Effectively exited merchant networking silicon (Tofino discontinued). Pivoting to ASIC design services but years from competitiveness.
- **Nutanix**: Primary VMware alternative benefiting from Broadcom's aggressive pricing strategy. 30,000 migrated customers, record pipeline growth.

## Key Metrics

**9 December review.** [AVGO price history](https://finance.yahoo.com/quote/AVGO/history/): USD 312.04 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/AVGO/financials/), twelve months to 2026-07-31: operating revenue USD 89.1bn, operating income USD 43.2bn (48.5% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/AVGO/cash-flow/) was USD 39.4bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$1.91T | As of 2 December 2026 (FMP refresh) |
| Stock Price | $399.92 | As of 2 December 2026 (FMP refresh) |
| Forward P/E | 20.2x | FY2026E consensus earnings |
| Trailing P/E | ~41.9x | Inflated by VMware acquisition accounting |
| Q1 FY2026 Revenue | $19.3B | +29% YoY (record quarter) |
| Q1 AI Revenue | $8.4B | +106% YoY; ~44% of total revenue |
| FY2025 Revenue | $63.9B | Based on quarterly run rate |
| FY2024 Revenue | $51.6B | +44% YoY (VMware included full year) |
| Adj. EBITDA Margin | 68% | Q1 FY2026; record $13.1B |
| FCF Conversion | ~43% | Of revenue |
| Non-GAAP Gross Margin | ~77% | Semiconductor segment higher |
| Dividend | $0.65/qtr | ~1.3% yield; 50% of prior-year FCF target |
| Share Buyback | $10B authorized | New program announced Q1 FY2026 |
| XPU Customers | 6 | Google, Meta, ByteDance, OpenAI, Anthropic |
| AI Revenue Guide (2027) | >$100B | "Significantly in excess" per Hock Tan |
| Ethernet Switch Share | 80-90% | Merchant silicon, per Dell'Oro/Linley |
| Custom ASIC Share | ~55-75% | Estimates vary; #1 position undisputed |
| Q2 FY2026 Guide | $22.0B | +68% EBITDA margin expected |
| VMware op margin (pre → current) | 13–22% → 78% | Largest software-M&A margin expansion ever recorded; 24-month transformation |
| Software gross margin | 93% | Q4 FY25; integration complete |
| Infrastructure software FY2025 | $27B (+26% YoY) | $6.9B Q4 (+19% YoY); $6.8B Q1 FY26 (+1% YoY); VMware-specific +13% Q1 FY26 |
| ARR growth | +19% YoY | Q1 FY26 |
| TCV bookings | $9.2B (Q1 FY26); $10.4B (Q4 FY25 vs $8.2B prior) | Forward visibility metric |
| % top 10K enterprise on VCF | 87–90%+ | Subscription conversion progress |
| Customers migrated (perpetual → subscription) | 300,000+ | Cumulative through Q1 FY26 |
| Nutanix migrations from VMware | ~30,000 cumulative; +2,700 in FY25 | Of ~200K addressable VMware base = ~15% penetration; Gartner 70% by 2028 |

## Management and culture

Hypothesis: Weak fit on [[Lens - Management and Culture]]: Gate 1 passes (custom XPU, Ethernet/CPO, subscription redesign); Gate 2 fails because after the 3 Jun 2026 derate the XPU pipeline is still inside ~34x NTM and the $100B-2027 sell-side narrative, not priced at ≤0, so the lens is inert as a conviction modifier and the name is graded on [G-7]/[G-8]. [MC-2] 2 Mar 2026 DEF 14A: 2023 PSU is five-year stock-price (already earned, $3.70B at $369.63 FYE25); 3 Sep 2025 8-K 2025 PSU is AI-revenue ($60B forfeit/$90B target/$120B max through FY30): product-line volume, not ROIC; APB Plan is revenue plus adjusted non-GAAP operating-income % with no ROIC metric. Tan ~886k shares after the 8 Apr 2026 gift (~0.02%); Form 4 2024–26 is sales and gifts, no open-market buys; Q1 FY26 buybacks $7.85B/~23M shares (~$341). [MC-4] mission is franchise extraction, not a pro-social product. [MC-5]/[MC-6] talent gravity negative vs NVDA/GOOG for originators; entropy is fought by firing (the PE operating-system mechanism); VMware ~38k→~16k (Heise/Business Insider, Mar 2025), firmwide 37k FY24→33k FY25, FY25 10-K voluntary attrition 4.1% vs 10.1% industry (survivors stay). [MC-7] 33k product/functional holding-company waterfall past the matrix ceiling. New-optionality conversion is customer-pull XPU (3→6 named; Jalapeño shipped 24 Jun 2026) plus chips-only recognition; VMware 13–22%→78% op. margin is [G-8] extraction, not MC capture. [MC-6]/[G-10] internally originated new-venture destruction is not beaten. Swing variable: FY28–30 AI-revenue PSU converting CPO/next-socket XPUs without NVDA-class talent gravity, versus Google-share migration revealing originator limits.

## Bull Case

At $312.04 on 8 December versus the $341.86 metrics reference, an unchanged forward EPS denominator would reduce the earlier 17.7× to ~16.2×; that is a sensitivity on the note’s estimates, not an independently updated consensus. A lower multiple can be justified if more AI revenue passes through as packaging and memory costs.

- **AI revenue trajectory is parabolic and contractually visible**: $10.8B AI revenue in Q2 (+143% YoY) → $16.0B guided for FQ3 (+200%+ YoY) → line of sight to >$100B in 2027 on a $73B disclosed AI backlog. Six XPU customers with multi-year committed roadmaps and secured supply chain through 2028. The Anthropic-Google deal alone could generate $21B in AI revenue in 2026 and $42B in 2027 per Mizuho estimates.
- **Ethernet is winning the AI networking war, and Broadcom owns the switching silicon layer**: Tomahawk 6 at 102.4 Tbps in volume production 2+ quarters ahead of Nvidia's Spectrum-X1600. UEC 1.0 standard closes the InfiniBand performance gap. Every AI cluster, regardless of compute vendor, needs switching silicon. Broadcom's 80-90% share makes it the "picks and shovels" play on the entire AI buildout.
- **VMware creates a software annuity that decouples Broadcom from semiconductor cyclicality**: Even in a hypothetical AI spending slowdown, the software segment (~32% of revenue) generates high-margin recurring revenue from enterprise customers with decades-long switching costs. This is the insurance policy that makes AVGO a "growth at a reasonable price" story for large-cap mandates.
- **Hock Tan's M&A track record is unmatched: every major acquisition has been margin-accretive within 24 months**: CA Technologies, Symantec, and now VMware all followed the same playbook: acquire sticky franchise assets, eliminate bloat, raise prices, convert to subscription. The pattern is repeatable because Tan targets mission-critical software that customers cannot rip out.
- **Valuation re-rated: the argument is now relative, not absolute**: Forward P/E ~33.9x vs 28x at thesis inception; the cheap-entry case is spent. What remains is complex-relative value: AI revenue growing +143% YoY on a $73B backlog with 69% EBITDA margins, at a post-June-derate multiple that screens near the bottom of large-cap AI names, more attractive than Nvidia's setup only when risk-adjusted for diversification and revenue visibility, not on price alone.
- **Ethernet AI fabric demand confirmed via Arista**: Arista Q2 $3.036B (+38% YoY), FY guide ~$12.6B; multi-year supplier quals + memory secured into 2027; scale-across push and non-NVDA accelerator attach ([[Research/2026-08-12 - AVGO MRVL - Arista Q2 3B Supply Chain - news]]): constructive for Tomahawk/Jericho merchant share.
- **Laser self-supply widens the CPO edge after 2028 (added 2026-11-24):** Broadcom makes the switch chip, the optical engine and its own CW laser, and its Singapore InP fab is expected to reach nearly 10x today's capacity by 2030 [1×: Damnang, experts]. Outside laser makers' switch-CPO revenue therefore depends on Nvidia volume, and non-laser vendors (Nvidia, Marvell until the Lumentum close) face a cost and supply gap. This conflicts with the 2026-05-31 SemiAnalysis read that Broadcom is resetting its engine and packaging process toward TSMC COUPE, so the 'proven process' advantage is contested; keep the two reads separate ([[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]). No Conviction Triggers section exists to test this against.

## Bear Case

The threat from held Marvell is attrition of a high-margin attach socket even where Broadcom retains the accelerator design. VMware cash flow can cushion consolidated margins and mask a fall in incremental semiconductor gross profit.

**InferenceX Peeled Apple (BEP, Sep 2026):** If buyers standardize on best-vs-best tokens/$ (NVL72 as shipped vs TPU7x), the measured ~8–12× NVIDIA rack lead undercuts the narrative that externalized Ironwood already wins the buyer metric — pressuring the *share-of-open-inference* leg for custom TPU programs even while AVGO still collects near-term ASIC build fees. Volume-where-tokens-run remains the open falsifier. [1×: BEP] *(propagated 2026-09-17)*

- **Hyperscaler customer concentration creates binary risk**: Six customers (Google, Meta, ByteDance, OpenAI, Anthropic, one undisclosed) likely represent >60% of AI semiconductor revenue. Loss of any single customer would be material. The "frenemy" dynamic, where Broadcom's largest customers are also the most capable of eventually in-sourcing, is a permanent structural tension.
- **EU CISPE adverse outcome could break European pricing model (~25% of software revenue)**: AT&T settled (Nov 2024), but Siemens litigation in US District Court Delaware remains active (magistrate recommended keeping the case in Delaware April 2026; no final district-court ruling as of August 2026). CISPE filed EU competition complaint March 2026 over VCSP termination + 1,000%+ cumulative price increases; separately appealed General Court to overturn original Commission approval. If EU imposes interim measures, forced unbundling, or price ceilings, or if Siemens wins establishing a legal template for Global 2000 contract refusal, the VCF subscription pricing stretch breaks. The October 2027 forced VCF 9 upgrade deadline creates a second customer migration window that could exceed the first wave (30K Nutanix wins so far → Gartner forecast 70% of enterprise base migrating 50%+ workloads by 2028). If VMware becomes a shrinking asset rather than stable annuity, the diversification premium that justifies AVGO's ~33.9× forward P/E vs sector ~17× evaporates.
- **AI capex deceleration could compress the entire demand curve**: The $100B+ AI revenue target for 2027 requires sustained hyperscaler spending acceleration. If AI monetization disappoints (per the J.P. Morgan $650B annual revenue threshold), capex could plateau or decline, compressing both revenue growth and multiples simultaneously.
- **Apple insourcing is a slow bleed, materially defused July 2026**: Apple committed >$30B multiyear through 2031 (FBAR + custom wireless, Fort Collins expansion), converting the hardest-to-replicate exposure into contracted revenue. Proxima Wi-Fi/BT chips still replace ~$2.7B of revenue in 2026, and any component Apple in-sources outside the agreement removes a revenue stream with no replacement customer of comparable scale.
- **Custom ASIC commoditization risk**: Marvell's AWS relationship, AMD's Pensando DPU, and potential new entrants (Samsung, MediaTek) could gradually erode Broadcom's 55-75% custom ASIC share, compressing pricing power over a 3-5 year horizon.
- **Non-AI semiconductor business remains cyclical**: Broadband, wireless (ex-Apple), and storage silicon are in cyclical recovery but structurally low-growth. These segments mask the true underlying cost of the AI premium in the valuation.
- **Long-end fee compression on the Google relationship (added 2026-11-17).** Damnang's industry accounts say Google plans to coordinate implementation, validation and production directly with TSMC after 2030 and to add Marvell and AMD on programs beyond TPU 10 (~2030), on top of MediaTek [1×: Damnang industry accounts]. The same source defuses the near-term TPU-share bear: the v9/v10 split is still under discussion, Broadcom keeps existing supply, and he ranks Broadcom second only to Nvidia on secured 2028 supply. His scorecard is chip, switch and optical content per customer program (Anthropic, OpenAI Jalapeño), not TPU design share. The FY26 $58B → FY27 ~$115B → FY28 ~$230B AI path is management's, restated, not new ([[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]).

## Catalysts

The 9 December US earnings release is pending; compare actual AI sales against $21.7B, next-year design ramps, semiconductor margin and cash conversion, not percentage growth alone. No standalone conviction-trigger section exists; forecast outperformance is not an automatic rating decision.

- **Q2 FY2026 earnings** (reported June 3): $22.2B revenue (+48%), AI $10.8B (+143%) beat the $22.0B guide, but the $16.0B FQ3 AI guide (consensus $17.2B), chips-only pivot, and unraised 2027 target drove a 12% selloff. Next print: **Q3 FY2026 earnings September 2, 2026**, guided $29.4B total / $16.0B AI; first quarter reported on the chips-only revenue basis
- **Anthropic-Google TPU deployment milestones**: 1GW committed by end of 2026, scaling to 3.5GW by 2027; execution against these targets will validate the demand trajectory
- **OpenAI first-generation XPU initial deliveries**: Expected late 2026; successful ramp-up confirms Broadcom's ability to manage 5+ simultaneous custom programs
- **Tomahawk 6 enterprise adoption data**: Volume shipment metrics and design win announcements through 2026 will quantify the Ethernet vs. InfiniBand market share shift
- **VMware churn stabilization**: Evidence that enterprise customer migration has peaked and remaining base is growing ARPU would de-risk the software segment narrative
- **VMware AI Factory / Private AI Cloud (Explore 31 Aug 2026)**: no-extra-cost VCF packaging (weeks→hours claim); Flexential all-in / building offerings. Watch **Q3 FY2026 (~Sep 2)** for named production deployments or VCF AI attach — Explore is product/marketing, not a bookings print ([[Research/2026-09-01 - AVGO - VMware AI Factory Private AI Cloud Explore - news]])
- **New XPU customer announcements**: Customer 6 or 7 would further diversify the base and validate the platform model
- **Hock Tan AI revenue 2027 guidance update**: Target held (not raised) at the Jun 3 print; any upward revision from "in excess of $100B" at the September 2 earnings would catalyze re-rating
- **14 January 2027 (added 2027-01-01):** TSMC 2027 capex guidance, a read on when advanced optical DSP lead times, now extending as far as the end of 2028, may ease [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]].

## Risks

1. **Hyperscaler in-sourcing**: Google, Meta, or others achieving full chip design self-sufficiency, reducing reliance on Broadcom's IP blocks and design services
2. **VMware regulatory/litigation risk**: (a) EU Commission interim measures or behavioral commitments resulting from CISPE March 2026 competition complaint over VCSP termination + 1,000%+ price increases, could force European pricing rollback (~25% of software revenue); (b) Siemens copyright-infringement litigation in US District Court Delaware (magistrate recommended denying Siemens' German-court motion April 2026; no final district-court ruling as of August 2026); Siemens win would set legal template for Global 2000 customers refusing price hike; (c) October 2027 forced VCF 9 upgrade deadline creates second migration window (Nutanix +2,700 new customers in FY25; Gartner 70% migration forecast by 2028); (d) Net revenue retention at Global 2000 cohort level not disclosed: if NRR <100% even on strategic accounts despite per-account ARPU uplift, the playbook cracks
3. **AI capex cycle reversal**: Macro-driven slowdown, AI monetization disappointment, or "bubble" correction compressing AI revenue expectations
4. **Custom ASIC competition**: Marvell gaining share through AWS Trainium success, or new entrants disrupting Broadcom's design services moat
5. **Key person risk**: Hock Tan succession: the company's strategy, culture, and customer relationships are deeply tied to one executive with no clear successor identified
6. **Apple wireless headwind**: Largely contracted away July 2026: >$30B multiyear FBAR + custom wireless agreement through 2031; residual risk shifts to Proxima Wi-Fi/BT insourcing and post-2031 renewal rather than the ~$5-7B near-term revenue removal previously modeled
7. **China/geopolitical exposure**: FY2024 China revenue ~$10.5B (~20% of total); trade sanctions or Taiwan conflict would disrupt TSMC manufacturing dependency

- **Google in-house TPU cadence overhang (Sep 2026 colour):** Semi Doped names reported fully in-house TPU + ~4× rollout acceleration (part eaten by MediaTek) as the tape’s explanation for selling a bullish FY28 >$30 EPS / $115B→$230B chip-line print; Austin/Vik counter that second-sourcing/CoT are price negotiations and Jalapeño proves design velocity — concentration risk remains live but is not by itself a walk-away falsifier ([[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]).
- **Vendor-financing contingent liability (Oct 2026):** *2026-10-27 update — now company-disclosed:* on the $63B BofA/Blackstone/Citi/Morgan Stanley XPU SPV for Anthropic, Broadcom writes residual value support equal to the ~$43.5B first lien, set at the gap between 72.5% of the outstanding lease balance and rack resale value, peaking at ~$43B and amortising straight-line over five years; deliveries from 2027 `[2×: Broadcom deck, Reuters]` ([[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]]). With the June $29B backstop the contingent book could peak ~$72B [est.] on one BB+ customer, and support is weakest exactly when drawn (Anthropic default and rack-value collapse share the same shock). Prior reported framing: Broadcom reportedly guarantees the ~$42B senior layer of Anthropic's $60B Project North Star TPU financing [2 sources, FT-derived; may be the same money as the up-to-$42B Broadcom facility in Anthropic's IPO filing, so do not add]. That ties custom-silicon revenue quality to a BB+ lab's lease payments and puts a contingent liability against the backlog: the AI-infrastructure circularity worry, now attached to a named ASIC supplier ([[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]). The SEC asked during Anthropic's pre-IPO review whether Broadcom equipment leases of ~$161.2B before interest and the surrounding data centre agreements should be accounted for as one transaction; no outcome was reported, and the question does not imply the SEC rejected Anthropic's accounting [web: stockanalysis.com] ([[Research/2026-12-31 - ANT - SEC questioned Anthropics compute deals in all six comment letters before its IPO - news]]).
- **No HBM base-die answer (added 2026-11-09):** Korea Invest Insights, citing Counterpoint, says Broadcom has no base-die answer and is the last large design house outside Nvidia's NVLink Fusion / NVHBM orbit now that Marvell and MediaTek (Google's second TPU designer) sit inside it. AVGO's custom-ASIC memory path therefore rides on Google keeping TPU memory outside Fusion (author scorecard + / − / −−) [1×: KII]. The author's 55% base case keeps AVGO safe; watch the mid-December FQ4 call for a named base-die partner ([[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]).
- **Google has a quantified motive to move TPU work to MediaTek (added 2026-11-15):** Bernstein estimates that MediaTek winning TPU V8T at ~40% gross margin, with Google buying HBM directly, against Broadcom's ~60% model saves Google ~$50B over 1–2 years; MediaTek lifted its 2026 custom-ASIC target $2.0B → $2.5B and is on the v10 final shortlist [1× each: Bernstein / 456X]. That makes share migration a CFO-level incentive, not a supply-chain hedge. Redburn's ~$43B residual-value-guarantee exposure on the $63B Anthropic lease matches the company-disclosed peak (confirmation, not escalation) ([[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]).
- **TPU 8i 2027 targets reportedly cut ~20% (added 2026-11-22):** supply-chain reports cited by 456X say 2027 shipment targets for the Broadcom-designed TPU 8i series were cut by ~1M units (~20% of plan), mainly the higher-priced 8i Max, as Google shifts deployments toward the MediaTek-designed 8t [1×: supply-chain reports via 456X; unconfirmed]. The 10 and 17 Nov notes left the 8i Max design partner unnamed; this is the first attribution to Broadcom, and with the 21 Nov Google direct-HBM item it is the second Google-specific datapoint in a week moving value away from Broadcom inside TPU. It gives the Disconfirming check's single-threaded bear (Google share migration compounding into the >$100B 2027 target) a dated unit-level datapoint. Offsets in the same brief: J.P. Morgan's $57B external TPU sales and +107% Google Cloud forecast ([[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]).
- **The TPU 8i cut now has a named source and a price reaction (added 2026-11-24):** Ming-Chi Kuo's survey says Google cut 2027 TPU 8i shipments by ~1M units (~20%) and will lean more on MediaTek's TPU 8t; Broadcom fell ~12% on Friday and neither company has commented; TSMC's 'no cancellations' comment did not address TPUs [2 sources: Kuo via Semi Doped; 456X] ([[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]).
- **Barclays puts Anthropic growth deceleration and Broadcom backstop scale in focus (added 2026-12-28):** Barclays estimates Anthropic's Q4 2026 revenue growth slowed to ~14% q/q (~$19.3B vs ~$21.5B consensus) and highlights Broadcom's contingent backstops ($1.5B maximum potential liability on the first backstop at 1 Nov, scheduled to scale to ~$50B by end of FY27; $29B/$43B headline figures, ~1.5x cash) [1×: finance.biggo.com]. Barclays concludes Anthropic is not close to default, so the near-term risk to Broadcom is 2027–2028 GW deployment demand rather than an immediate credit draw ([[Research/2026-12-28 - ANT AVGO - Barclays Flags Anthropic Growth Slump and Broadcom Backstop - news]]).

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-3 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (expectations) · [[Industry - Semiconductors]] (#2, #10) · [[Lens - Value Layer Monopoly]] (envelopment, §4) · [[Lens - Management and Culture]] (2026-08-20 backfill)
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *The Jun 3 print: the thesis's catalyst logic inverted*: record Q2 ($22.2B +48%, AI $10.8B +143%) but the FQ3 AI guide ($16B vs $17.2B consensus) and an unraised >$100B 2027 target triggered -12.6% and a ~$1.3T sector wipeout. Evidence says **timing/mix/optics, not demand**: AI bookings >$30B vs $10.8B shipped (~3x b2b), visibility extended to 2028, "insatiable"; the **"chips-only" pivot** (abandoning full-rack sales) mechanically shrank revenue-per-GW vs consensus system-ASP models: margin-accretive, optics-negative, unmodeled in the thesis. The Log is missing this entire event, the biggest single datapoint since creation.
	- *Insight #5 flywheel*: CONFIRMED and extended: six named XPU customers + two anonymous with $6B booked; Anthropic upgraded to **5GW from 2027** (thesis: 3.5GW); Meta extended through 2029 (3GW through 2028); **Jalapeño shipped on schedule** (Jun 24, 9-month tape-out, end-2026 deployment).
	- *Insight #3 (in-sourcing overstated): WEAKENING at the named anchor*: Google TPU v8 split training (Broadcom) / inference (**MediaTek**), Marvell networking-ASIC entry, Intel Foundry second-source 2028, external TPU sales planned; Macquarie models Broadcom's Google share 95%→65% by 2028. The debate has moved from aggregate demand to Google-share; the thesis needs that share path quantified. Counter: JPM, TPU v9 with Broadcom intact; AVGO still ~70% of custom-ASIC design services.
	- *Bear leg REVERSED: Apple*: multiyear **>$30B** custom wireless + FBAR agreement (Jul 6–8, Fort Collins, to 2031); the "slow bleed" leg materially defused.
	- *VMware annuity (Insight #2)*: MIXED: Q2 software +9% missed after Q1's +1% (deceleration real), ARR +17%; FQ3 guided +31% reacceleration; CISPE and Siemens both unresolved (no data). VLM envelopment note: chips-only + software annuity + Ethernet standard control is the platform-envelopment profile, with the political-visibility flag that comes with it.
	- *#2/#8 networking chokepoint*: CONFIRMED: Tomahawk 6 Davisson (102.4T CPO) shipping, 200T taping out FQ3; networking falling to ~30% of AI mix is XPU-denominator math, not share loss.
	- Management & Culture [MC-1] · gates: Gate 1 pass (XPU/CPO/subscription feed); Gate 2 fail (XPU still in ~34x NTM / $100B-2027 narrative post-Jun-3 derate); lens inert as conviction modifier.
	- Management & Culture [MC-2] · incentive duration: 2025 PSU is AI-revenue product-volume through FY30; 2023 PSU is stock-price; APB is revenue + adj. op. income % (no ROIC); Tan ~0.02%, Form 4 sales-only.
	- Management & Culture [MC-4] · mission alignment: weak; franchise extraction, not a pro-social product mission.
	- Management & Culture [MC-5] · talent gravity: negative vs NVDA/GOOG for new-optionality originators; 4.1% voluntary attrition is survivors-stay, not attract-below-market.
	- Management & Culture [MC-6] · entropy fighting mechanism: PE firing (VMware ~38k→~16k; firmwide 37k→33k), not mission.
	- Management & Culture [MC-7] · org form: 33k product/functional holding-company waterfall past matrix ceiling; conversion is customer-pull XPU, not internally originated.
- **Disconfirming check** (evidence-updated): post-derate AVGO is the cheapest AI-complex name (~33.5x NTM, watchlist-consistent) with the hardest 2027 revenue visibility ($73B backlog, 3x b2b). The quality-but-priced verdict inverted into quality-repriced within five weeks. The surviving bear is single-threaded: Google share migration compounding into the >$100B 2027 target. Single falsifiers, dated: FQ3 print (~early Sep: first chips-only-basis AI number + any 2027 reaffirmation), TPU v9 partner confirmation, MediaTek DC revenue trajectory (~$3.2B 2027E). Maintenance: **no Conviction Triggers section exists**; write one (suggested LOW: Google-attributable AI revenue share disclosed/estimated <70% for 2027; CLOSE: 2027 target cut below $80B); Log the Jun 3 print; refresh Key Metrics (Apr vintage). Management & Culture [MC-6]/[G-10]: PE firing fights deadweight on acquired franchises but does not beat the new-venture-destruction base rate for internally originated optionalities; XPU conversion is customer-pull (existing business), so a Strong-fit claim on this lens would be halo.

## Related Research
- [[Research/2026-11-06 - NVDA AVGO - Epoch Broadcom TPU Shipments Double to 2M H100eq - news]]

- [[Research/2026-09-17 - NVDA - Apple NVLink Fusion M8 Baltra Servers - news]]: Apple NVLink Fusion / M8 Baltra servers
- [[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]]: XPU captures η_hw internally; does not protect the buyer if the served model is 6B-active
- [[Research/2026-08-28 - AVGO NVDA - OpenAI Jalapeno InferenceX First Results - news]]

- [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: T5 vendor-support template: XPV backstop = 5yr customer-lease guarantee, $29B dynamic max EAD (rises with deployment, falls with payments); BofA scaling model → max RVG exposure ~$370B / max loss ~$42B at full 20GW [web, single-source, needs ingest]

- [[Research/2026-04-19 - Huawei Ascend Roadmap - news]]: Huawei Ascend roadmap validates non-Nvidia vertically integrated AI compute architecture at scale (524 EFLOPS supercluster, ByteDance $5.6B order); supports AVGO XPU thesis directionally though Huawei not an AVGO customer
- [[Research/2025-11-29 - AVGO - Gemini Investment Analysis Canvas]]: Foundational "Android of AI" thesis; Hock Tan aggregation strategy; comprehensive product segment analysis
- [[Research/2025-11-27 - Broadcom Data Center Opportunity]]: Custom ASIC market sizing ($60-90B SAM by FY2027); competitive dynamics vs Nvidia, Marvell, AMD; 80-90% Ethernet switching silicon share
- [[Research/2025-11-27 - Broadcom Ethernet Networking Position]]: Ethernet market share analysis; Arista/Cisco competitive positioning; Tomahawk product roadmap; infrastructure layer thesis
- [[Research/2025-11-27 - Broadcom Equity Research Framework]]: Full equity research framework; AI revenue projections (Goldman: $45B FY2026, $77B FY2027); peer valuation comparison; PEG analysis
- [[Theses/NVDA - Nvidia]]: Complementary/competitive dynamics in AI infrastructure; PhysX/Omniverse moat; NVLink vs Ethernet
- [[AI Bubble Risk and Semiconductor Valuations]]: AI capex timing mismatch framework; $650B annual revenue requirement; custom ASIC market share data
- [[Sectors/Custom Silicon & Networking Semiconductors]]: Sector Note with cross-thesis dynamics
- [[Theses/LITE - Lumentum]]: CPO/photonics supply chain overlap; data center optical interconnect
- [[Theses/PSTG - Pure Storage]]: AI data center infrastructure theme
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Samsung HBM3E 8-Hi continues as the lifeline product for non-Nvidia HBM demand (Google TPU v6/v7, Apple custom silicon, OpenAI XPU programs at AVGO); Vera Rubin HBM4 ~70/30/0 split locks SK Hynix into Nvidia tier, leaving Samsung HBM3E/HBM4 as the primary remaining supply for AVGO XPU customers; supports XPU margin durability via secured upstream memory sourcing path independent of SK Hynix Nvidia-priority allocation
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 1 anchor; UPSIZE Medium→7-9% (5 XPU customers + Anthropic-Google through 2031; VMware decouples ~35-40% rev from semis cyclicality)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: Broadcom (50k+ Bailly shipped) abandoning own SPIL FOWLP packaging → TSMC COUPE, "start fresh" on grating + MRM; Google (largest ASIC customer) refuses CPO on reliability grounds; competitive datapoints on Broadcom's CPO packaging self-sufficiency erosion
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: memory supercycle: custom-ASIC HBM content rising (Google TPU / Amazon Trainium 8-Hi→12-Hi) supports the custom-silicon demand leg
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: datacenter CPU landscape: ARM Phoenix/Venom + hyperscaler-CPU buildout expands Broadcom's custom-silicon design-services + SerDes TAM; DPU/networking-CPU convergence (Bluefield-4) tangential to the switching franchise
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis silicon shortage: Google/Broadcom TPU v7 beat NVDA/AWS to N3 (production 2025), TPU v8 stays N3; Tomahawk 6 + Spectrum 6 + Rubin 1.6T scale-out 200G optical DSP on the binding N3 node; custom-ASIC HBM content rising 8-Hi→12-Hi into a crowded HBM market
- [[Research/2026-07-10 - MRVL vs AVGO - Competitive Comparison]]: head-to-head vs Marvell: AVGO owns the switching + ASIC-IP + software layers MRVL must traverse (~75% vs ~60% GM, ~23x vs ~54x fwd P/E); MRVL competes on a different (memory-fabric) layer, not catching AVGO in custom ASIC
- [[Research/2026-08-12 - AVGO MRVL - Arista Q2 3B Supply Chain - news]]: Arista $3B qtr; supply-chain quals; scale-across
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]: Alphabet capex raise demand
- [[Research/2026-08-12 - Macro - Theseus Infrastructure Anthropic GIC Macquarie - news]]: Anthropic Theseus infra JV, custom XPU/DC pull
- [[Research/2026-08-12 - NVDA AVGO MRVL NOW - Damodaran Situational Awareness Blow-up - news]]: Leverage/conviction blow-up framework (sector positioning)
- [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]
- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: scale-up fabric / CPO grows without HBF and more with it: a capacity tier outside the package adds memory-access to East-West traffic
- [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]: US-HQ customer gravity is TSMC colour; AVGO named as demand, not an XPU print
- [[Research/2026-08-19 - TSM AVGO - TSPA Taiwan AI Five Tigers - news]]: custom ASIC incremental-workload market; MediaTek on the design layer; does not need to displace NVIDIA
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: Bailly/Davisson listed in Nature Electronics Table 2
- [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]]: $100M/MW auction concentrates incremental GW at OAI/Anthropic — mix-supportive for XPU, not a VMware/Ethernet print
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: Google 8-K is MRVL attach/inference/near-memory, not a Sunfish training takeaway; Tomahawk deployment-gap vs T100 unchanged

- [[Research/2026-08-27 - AVGO NVDA 000660 - OpenAI Jalapeno ASIC Hot Chips - news]]: OpenAI Jalapeño is Broadcom-built; Tomahawk6 Clos to 2,048 chips; A0 in lab
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: NVLink Fusion NVHBM as attach surface for custom XPUs
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Tomahawk/Ethernet in the data path regardless of compute vendor; archive coverage map
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Thor Ultra NIC + Jalapeño process risk vs in-sourcing Insight; no allocation print
- [[Research/2026-08-29 - AVGO - 70B AI Chip SPV Debt Talks Anthropic - news]]: Talks ~$70–80B Anthropic SPV debt (senior ~$45B / junior ~$35B); not closed
- [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Server-side duty stack raises BOM on TSMC-leading-edge XPU/Ethernet fabrics — second-order, not a Tomahawk print
- [[Research/2026-08-30 - NVDA AVGO SPCX - Anthropic MatX Talks Custom Silicon Hedge - news]]: Anthropic training-chip hedge (MatX) beside OpenAI inference Jalapeno — mix expansion not XPU award change

- [[Research/2026-09-01 - NVDA AVGO MRVL - Meta MTIA 300 Ethernet NIC Accelerator - news]]: Meta MTIA 300 in-package Ethernet NICs; Scale-Up + Scale-Out on one Ethernet pool — architecture evidence for Ethernet + Meta XPU pillars
- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: MediaTek Fusion XPU shepherd is a watch vs Broadcom custom-ASIC seats; Tomahawk still scale-out
- [[Research/2026-09-01 - AVGO - VMware AI Factory Private AI Cloud Explore - news]]: Explore AI Factory / Private AI Cloud; no attach/ARPU; CISPE/Siemens untouched
- [[Research/2026-08-30 - Macro - P Equity Speedrun Events Aug31-Sep4 - news]]

- [[Research/2026-09-02 - AVGO MRVL - Alchip Reportedly Google TPU ASIC Partner - news]]: Alchip reportedly Google TPU ASIC partner (CTEE/TechSoda); unconfirmed; supplier-spread watch vs AVGO/MRVL

- [[Research/2026-09-03 - AVGO - Q3 FY2026 Earnings AI Chip Sales Tripled - earnings]]: Q3 29.59B / AI 16.7B beats company guide; Q4 AI 21.7B vs total 34.8B; software 8.8B +29%
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Scale-out Ethernet vs scale-up lock as data-movement share of AI economics rises through 2028
- [[Research/2026-09-04 - AVGO - Anthropic Largest XPU Customer FY27 FY28 Roadmap - news]]: Anthropic largest XPU customer; FY27/FY28 roadmap; AI demand outstrips Broadcom capacity narrative

- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — Austin defends FY28 >$30 EPS / $115B→$230B chip lines via <½ cost/GW XPU claim; Google 4× in-house TPU + MediaTek overhang explains tape selloff as price-negotiation not walk-away
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA Hot Chips — Thor Ultra keeps Ethernet-NIC seat (+ Meta OCP timing/sync); BlueField-4 small-pkg tput color vs Thor; Meta dual-mandate ASIC stupidity supports XPU flywheel (more merchant GPU) — no Tomahawk share print
- [[Research/2026-09-08 - NVDA AVGO - SemiAnalysis InferenceX TPU Ironwood vs Blackwell - deep-dive]]: SemiAnalysis InferenceX — Ironwood vs Blackwell FP8; up to ~50% better perf/$ @ matched interactivity; TorchTPU software path
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung SF4 50–60% on HBM4 base dies (~15k wpm); Q3 HBM4 rev >3× Q2; captive base-die vs SKH→TSMC
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic $517B / ≥14.8GW decade compute lock; Amazon+Google 11GW majority ASIC; SpaceX ≤$45B; AVGO TPU seat
- [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]]: UBS CoWoS end-2027 capacity →260k wpm; CPO Insertion-2 test bottleneck; CoPoS MP 2028
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — Anthropic $517B nine-corridor / FluidStack $50B / mid-Oct IPO calendar colour

- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]
- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]
- [[Research/2026-09-15 - TSM NVDA AMAT ASML AVGO - Semi Doped Daily Update September 15 - news]]: Semi Doped — Hock Tan AI revenue targets held through pacing selloff
- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: SemiAnalysis — AVGO-class scale-out NIC/switch on weak-link side of MoE hierarchy (KV torrents, pipeline activations)
- [[Research/2026-10-03 - MRVL - 1.6T Optical DSP Yield Power Ramp - news]]
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA reads the 25% Jalapeño A0→B0 perf/watt delta as a catastrophic stepping miss (no Broadcom-vs-OpenAI blame assigned)
- [[Research/2026-10-05 - NVDA SPCX NBIS - SemiAnalysis Anthropic Subscriptions 5x More Value Than OpenAI - deep-dive]] — weak: SemiAnalysis Anthropic blended ~$66.7M revenue/MW (API ~$102.9M, subscriptions ~$16M) — unit-economics backdrop for Anthropic's TPU commitments [1×: SemiAnalysis]
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] — US$60bn financing structure: Broadcom-guaranteed US$42bn sold first, unguaranteed US$18bn later (extends the 2 Oct US$42bn disclosure)
- [[Research/2026-10-14 - NVDA - Meta Spectrum-6 Google Falcon ConnectX-10 OCP Networking - news]] — Meta chose Nvidia Spectrum-6 for Vera Rubin scale-out fabrics; Google Falcon on ConnectX-10; merchant-switching share risk inside Nvidia clusters
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]] — Broadcom named AMAT EPIC innovation partner (systems/packaging requirements)
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]] — Anthropic $60B North Star: ~1.5 GW Google TPUs; Broadcom-guaranteed ~$42B senior; $18B junior at 10%+
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]] — UBS (Aug model): Google 18%→31% of 2027 HBM bits, ~46% of the increment; TPU v8i/v8t ≈88% of 2027 TPU HBM
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]] — GF: MediaTek-side TPU v9 slip to 1Q28 extends Broadcom-led v7/v8 through 2027
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]] — AWS upstream de-CUDA PyTorch patches help every non-Nvidia backend (weak match)
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]] — Anthropic updated S-1 (WSJ via ZeroHedge): 1H26 revenue ~$16.3B vs $80.7B GAAP loss (~$72B convert reval), >$600B contracted compute heading to ~$750B, two customers 20% of revenue [1×: ZeroHedge]
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]] — Noncancelable lab compute floor; Google TorchTPU open-sourced (mildly supportive of the TPU programme)
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-26 - SPCX NVDA NBIS MRVL - Anthropic Files S-1 417B Compute Commitments - news]] — Anthropic S-1: ~$161.2bn five-year Broadcom TPU master equipment leases (finance leases), $42bn convertible-note route — largest line in the book
- [[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]] — $63B XPU SPV: Broadcom RVS at 72.5% of lease balance, ~$43B peak, five-year amortisation
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]] — Meta up to ~$97.5B equity raise (incl. unagreed $60B ATM) with Nvidia $3B / AMD $1B cornerstone checks; Helios racks in test, custom Instinct planned; Vera Rubin / Spectrum-X / BlueField-4 deployment
- [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]] — Oracle to offer Google TPUs in OCI from 2027 ('multi-year, multi-gigawatt', unsized) plus Cerebras CS-4 and SambaNova SN50 (GPU prefill / RDU decode); first non-Google hyperscale TPU channel
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]] — Alphabet Q3 2026: revenue $127.6B (+25%), Cloud backlog $561B, supply-constrained and renting third-party bridging compute from end-Q3; capex $51.4B vs ~$55.1B expected, 2027 capex to 'increase significantly'; TPU merchant-system channel (~100 customers, Oracle, Crux AI/Blackstone JV, customer DCs, TorchTPU with Meta); FCF −$9.1B; −$8.2B OI&E mostly SpaceX mark; GAAP EPS $2.12 vs adjusted $2.67 (LSEG) — sources disagree on basis [Investing.com transcript + CNBC]
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]] — Marvell reportedly near all-stock Lumentum deal; Counterpoint frames it as a 'major challenge to Broadcom' (electrical + optical span); module makers may move DSP sockets to Broadcom/Credo
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]] — Cignal AI on Semi Doped: Marvell–Lumentum is datacom-transceiver vertical integration (optics + PAM4 DSP ≈ all module value; component GM ~25%→~50%), not InP capacity; channel conflict with DSP customers; bidding war "good chance", Nvidia named; IEEE-lottery frame
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]] — Marvell–Lumentum definitive: 4.500x all-stock, ~$115B EV, ~23.9% premium, close 1H CY28; scale-up NPO DSP '(optional)'; $2.9B LITE break fee [TechCrunch; PR; deck; 8-K]
- [[Research/2026-11-02 - SPCX NVDA NBIS AVGO - Anthropic Amended S-1 Q3 17B Revenue 895B Commitments - news]] — Anthropic S-1/A: ~$161.2B five-year Broadcom TPU finance leases, non-cancelable, equipment-secured, Anthropic-guaranteed with cross-defaults; $42B Broadcom NPA [SEC; CNBC]
- [[Research/2026-11-02 - META NVDA NBIS 000660 SPCX - SP Turns Meta AA- Outlook Negative 2027 Capex Above 225B Compute Resale Channel - news]] — S&P cut AVGO outlook to stable from positive on customer concentration (same day as Meta negative) [Reuters via investing.com]
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]] — IA: AVGO named destination for module-maker DSP share and Marvell talent; MatX chose Broadcom
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]] — IA Avicena deep-dive: Broadcom credited for FEC analysis quality; named among 1.6T AEC vendors failing 6 m [1×: IA]
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]] — Korea Invest Insights (citing Counterpoint): Broadcom has no HBM base-die answer; fate tied to Google keeping TPU memory outside Fusion [1×: KII]
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]] — Semi Doped 10 Nov: Google splits TPU gen-8 into four systems; design partners for 8tx/8i Max unnamed; ASIC capacity-freed chatter unconfirmed
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] — SEMIVISION (TE-aligned): 102.4T step (Tomahawk 6 generation); serviceability argument vs switch-level CPO lock-in
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]] — Vik's: power-bound world raises value of perf/W; Jalapeño 1.5–1.9× vs NVIDIA (company-reported)
- [[Research/2026-11-11 - NBIS SPCX NVDA 000660 - Anthropic Sets IPO Price Range 70 to 78 Implied Valuation 1p404 Trillion - news]] — TechCrunch: Anthropic IPO $70–78 ($1.404trn FD at top); $26bn non-voting Class N to seven suppliers (Google, Nvidia $10bn each); $81bn end-Oct run-rate; ~$132bn cash
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]] — SemiAnalysis: Huang exit; founder-mediated Nvidia supply/credit/allocation; SK Hynix 2027 HBM4 ~$3.0–3.3/Gb Nvidia vs ~$3.7–4.1/Gb other Tier 1 [est.]; 'Jensen put' neocloud backstops; RASA House 369–22
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]] — SEMIVISION: three-channel frame (procurement diversification, Nvidia financing withdrawal, cadence slip); TSMC insulated; design wins ≠ shipments
- [[Research/2026-11-12 - NVDA 000660 NBIS - The Nvidia Machine Is Self-Sustaining and Was Already Facing a Tougher Future - news]] — The Next Platform: Nvidia machine self-sustaining near term; custom XPUs aimed at roughly half Nvidia's cost press 2028+ [opinion]
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]] — P Equity (opinion, free post): three-channel key-person read of the Huang exit — regulatory (Megaspeed → tighter export/remote-access controls → guidance risk even on a small DOJ fine), supply-chain relationship discount (restates SemiAnalysis 2027 HBM4 ~$3.0–3.3 vs ~$3.7–4.1/Gb [est.]), vendor financing (Kress questioned backstop deal selection/ROI per WSJ → less neocloud financing → ASIC opening); doubts Culper's >20% grey-channel China share; competitor growth figures [1×: P Equity]
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]] — Semi Doped Daily 13 Nov: DOJ probes incl. an antitrust probe aimed at Nvidia itself [1×: Semafor]; ≥4 export bills (overseas GPU-rental ban, allied tool pressure) aimed at the NDAA; SemiAnalysis >1.5GW restricted Nvidia chips in China [1×]; Huang testimony expected before Thanksgiving; AMAT 2027 WFE >+30% vs bullwhip caveat; Cisco FQ1 $18.5B, hyperscaler AI target $9B; Nebius/Cerebras both blame land/power/construction; Advantest 10,000 testers/yr pulled to end-2027 [Nikkei; Digitimes]; Samsung in talks to buy Modine [1×: Bloomberg]; Marvell adds Lam CFO Bettinger to board
- [[Research/2026-11-14 - Semis - Semi Doped Radio With a Suction Pump Frequency Hopping - deep-dive]] — Semi Doped TIL (historical explainer): Lamarr–Antheil 1942 frequency-hopping patent → Sylvania 1955 → Bluetooth (625 µs slots, ~220 µs PLL settle); in connectivity the rent sits in the silicon implementation, not the concept [1×]
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]] — 456X Morning Brief 14 Nov: Bernstein ~$50B Google savings via MediaTek (~40% vs ~60% GM, direct HBM); MediaTek custom-ASIC 2026 $2.0B → $2.5B; Redburn RVG up to ~$43B [1×]
- [[Research/2026-11-15 - NVDA NBIS AVGO - Anthropic IPO Is Make or Break for the Technology Industry - news]] — CNBC: Anthropic IPO as a financing test; Broadcom among the $26B supplier tranche; $63B bank offer for Broadcom racks with a backstop capped at $43B
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: supply-access + connectivity-attach scorecard (Nvidia > Broadcom > AMD); Google direct-TSMC after 2030 and multi-sourcing beyond TPU 10
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]] — Semi Doped episode: Google turns existing 8T/8i silicon into externally sellable systems (8TX, 8i Max) plus open TPU Sync; design partners not named.
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]] — PhotonCap: four Apple careers postings (Silicon Photonics EPM, Data Center SoC) staff a product-grade programme for package-level SiPh / optical I/O on Apple's own DC SoC, read as scale-up; FY26 capex $9.0B (−~30%); no supplier, chip or date named; first Baltra generation probably electrical.
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]] — SemiAnalysis: Broadcom 2026–30 ASIC revenue cut only 11% (HBM-driven ASP), helped by ability to support customer financing
- [[Research/2026-11-19 - NVDA AVGO AMD MU TSM - Anthropic Sets 70-78 IPO Range Targets 1.02T Valuation - news]] — Anthropic IPO: Broadcom $1B in the $26B private placement
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]] — PhotonCap: inference competition is moving to domain size (NVL72 72 GPUs on copper vs TPU 8i up to 1,152 chips via OCS, not a like-for-like 10x); Marvell–Lumentum read as a light-source/InP grab (AXT 6-yr reservation) as much as OCS; author puts ~60% (qualitative) on NVL576 not in meaningful customer volume by end-2027; NVL576 absent from 17 Nov call; Coherent InP capacity doubling again by end-2027, Guangzhi ≥$600M InP LOI cancellable on China licence.
- [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]] — Google TPU v8t splits the turnkey bundle (Google compute die, MediaTek I/O die, Google buys HBM direct); Bernstein ~$50B saving = Broadcom margin (60% GM on full supply incl. HBM); at Counterpoint's 15–20% markup the HBM-related saving is ~$3.9–5.2B, total ~$16–17.5B
- [[Research/2026-11-22 - AVGO NVDA MRVL - Semi Doped TIL Ethernet Ran at 294 Megabits - deep-dive]] — Semi Doped TIL (historical explainer): ALOHAnet (1971, unpatented) → Metcalfe's retry-interval stability fix → PARC Ethernet at 2.94 Mb/s (borrowed 170 ns Alto clock, two ticks per bit); the open protocol was given away, so rent sits in the switch-silicon implementation [1×]
- [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]] — 456X: TPU 8i (Broadcom-designed) 2027 targets cut ~1M units (~20%), 8i Max weighted, Google leaning to MediaTek 8t; JPM $57B external TPU sales
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]] — Damnang CPO map: Broadcom vertical model (chip + engine + own CW laser), Singapore InP fab ~10x by 2030 [1×]; Davisson 102.4T shipping, 204.8T 400G-lane gen planned 2027
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: Kuo attributes the ~20% TPU 8i cut (Broadcom) with a shift to MediaTek's 8t; AVGO −12% Friday
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov chatter: Google TPU 3.6M (2026) / 8–9M (2027) units split Broadcom/MediaTek, no split given (unconfirmed); custom chips 44% of HBM demand by 2028 (Goldman)
- [[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]] — Cornelis CN6000 interoperates with Broadcom switches; a future UALink/ESUN Cornelis switch would be a small scale-up competitor (vault inference)
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: TPU joins InferenceX; ASIC CoWoS share-gain chatter (Nvidia 53.4%→45.6%, unconfirmed); Trainium3 AgentX cost-per-token win
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]] — DIGITIMES via Taiwan press: 2027 TSMC CoWoS customer demand ~2.165M wafers (~180k/month), TSMC 85.8% of AI-accelerator packaging; Broadcom + MediaTek ~393k ≈ Nvidia's ~400k increment; vs Nomura ~1.81M capacity → ~355k gap [est.]; Marvell not named [1× origin]
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]] — Irrational Analysis 2 Dec: Marvell/Credo 4QCY26 roundup — Lumentum value narrowed to micro-VCSEL/OCS co-design; Cloudlight risks shared transceiver customers (Innolight, Eopto, AAOI, Accelink) moving DSP sockets; Credo DSP > Ara; author short MRVL
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]] — The Inference 8 Dec: Marvell + Lumentum bundle argued to narrow the standalone case for other scale-up optics suppliers; Marvell's $1B claim names no customer
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: Toppan's Broadcom-backed FC-BGA substrate line in Singapore from fiscal 2028; OpenAI says it will sell its chips to others (chatter) [2 sources: PR Times, Nikkei]
- [[Research/2026-12-08 - ANT SPCX - Anthropic Will Pay SpaceX as Much as 3.1 Billion a Month - news]] — TIKR 8 Dec: Faber citing the S-1 — up to ~$3.1B/month to SpaceX from December (~$37.2B annualised [derived]); Anthropic reported as SpaceX's 34.5%-of-Q3-revenue customer [1×: Bloomberg]; cancellable on 90 days after the Jan/Mar 2027 windows
- [[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]] — ad-hoc-news / Tom's Hardware 7 Dec: Marvell stops native UALink switches ('Ethernet always wins'), keeps UALink-over-Ethernet, Teralynx T100 as ESUN base; Q3 FY27 $3.155B (+52%), Q4 guide $3.90B ±5%; BI 2027–30 neocloud capex $1.27T → $754.8B
- [[Research/2026-12-09 - MRVL CRDO - Credo Slips 3pct as Marvell Enters Active Electrical Cable Market - news]] — Tyrian Trade / Marvell PR / Converge Digest 8 Dec: Marvell-branded turnkey 800G/1.6T AECs (Amphenol, Infraeo, Molex), sampling now, GA Q1 2027, no customer named; CRDO −~3%
- [[Research/2026-12-11 - NBIS AVGO - Broadcom Kawwas Neocloud Deals Not Interested Unless 1 of the 5 - news]] — 24/7 Wall St. 11 Dec: Broadcom's Kawwas (Barclays, 10 Dec): top 5 customers ~80% of demand, their neocloud slice 'starting to shrink', no neocloud deal unless 1 of the 5 owns the demand; IREN −8%, NBIS −6%, CRWV −5%
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]] — TIKR 11 Dec (KED interview): Amazon in HBM4/4E talks with SK hynix and Samsung for Trainium4 (2H27, 2x Trainium3 memory capacity, TSMC retained); Micron not named; no contract signed; dual-sourcing gives Amazon price leverage
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned
- [[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]] — BigGo / Omdia 27 Dec: Nvidia's share of total HBM demand projected to fall 71% -> 57% -> 43% in 2027 as AMD/ASICs grow; Goldman/TrendForce/Counterpoint see Samsung overtaking SK hynix in 2027, offset by 2026-27 LTAs and 50-90% higher 2027 HBM prices
- [[Research/2026-12-28 - ANT AVGO - Barclays Flags Anthropic Growth Slump and Broadcom Backstop - news]] — BigGo / Barclays 27 Dec: Barclays estimates Anthropic Q4 2026 revenue growth slowed to ~14% q/q (~$19.3B vs ~$21.5B consensus), highlighting Broadcom's contingent backstops ($1.5B max liability at 1 Nov -> ~$50B FY27) as a 2027-28 GW growth risk rather than near-term default
- [[Research/2026-12-30 - MRVL - Lumentum Sets Feb 9 Vote as Marvell Fixed Ratio Offer Shrinks - news]] — FTC second request issued on the Marvell–Lumentum deal; fixed-ratio offer value falls to $727 per Lumentum share without changing dilution.
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]] — Reported increases in 800G and 1.6T transceiver prices amid DSP shortages.
- [[Research/2026-12-30 - ANT - Anthropics neocloud Fluidstack loses data-centre partners as deals unravel - news]] — Fluidstack data-centre partners withdraw as landlords contract directly with Anthropic.
- [[Research/2026-12-31 - ANT - SEC questioned Anthropics compute deals in all six comment letters before its IPO - news]] — SEC comment letters clarify disclosure behaviour and the terms behind Anthropic's compute commitments.
- [[Research/2026-12-31 - 000660 - AI Chip Memory Demand to Surge 35-Fold, Shifting HBM Race to Capacity - news]] — Counterpoint expects large custom-ASIC HBM growth, still dominated by HBM3E in 2028.
- [[Research/2027-01-01 - NBIS 000660 MRVL ANT - Big Tech 2027 Capex to Outspend Rest of SP 500 - news]] — Forecast 2027 hyperscaler capex of $1.2tn relies increasingly on external financing.
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]] — Advanced optical DSP waits extend as far as the end of 2028.

## Log
### 2026-12-24
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~$1.67T→~$1.86T (+11.4%); Stock Price $349.95→$388.94 (+11.1%); Forward P/E 17.8x→19.7x (+10.5%). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 3 metrics updated (FMP), 0 material. Stock Price $315.94→$349.95 (+10.8%); Market Cap ~$1.51T→~$1.67T (+10.6%). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 3 metrics updated (FMP), 0 material. Stock Price $341.86→$315.94 (-7.6%); Market Cap ~$1.63T→~$1.51T (-7.5%). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$1.63T→~$1.37T (Δ-16.0). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$1.58T→~$1.63T (Δ3.2). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$1.59T→~$1.58T (Δ-0.3). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 1 material. Largest Δ: Forward P/E 29.6x→17.2x (Δ-41.9). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$1.59T→~$1.65T (Δ4.0). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Stock Price $351.94→$333.60 (Δ-5.2). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E 31.9x→30.1x (Δ-5.5). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E 30.3x→31.9x (Δ5.1). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Trailing P/E ~42.5x→~43.9x (Δ3.4). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260930-003639)]]

### 2026-09-24
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$1.63T→~$1.70T (+4.1%). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260924-011202)]]

- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: Scale-out networking color (AVGO-class silicon on amortized links) — conviction impact: unchanged (no AVGO SKU/ASP print)
### 2026-09-17
- Numbers refresh: 4 metrics updated, 1 material. Largest Δ: Trailing P/E ~60x→~42.5x. Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260917-005936).md]]
### 2026-04-19 (TSM stress test sync)
- [[Research/2026-04-19 - TSM - Stress Test]]: TSM Taiwan tail = -85-95% permanent impairment vs thesis-modeled -30%. AVGO AI ASIC volume (Google TPU, Meta MTIA, OpenAI/Anthropic XPU designs) runs on TSMC N3/N2 Kaohsiung — identical foundry-exit shock as NVDA. Joint Sword 2024 blockade rehearsal + "destroy the fabs" US contingency imply 2-4yr customer-transfer window to Samsung/Intel if scenario materializes — XPU revenue tail re-quantified; conviction unchanged (TSMC concentration already directionally priced).

### 2026-04-19 (sync)
- [[Research/2026-04-19 - Huawei Ascend Roadmap - news]]: Added Huawei to Industry Context as architectural-pattern validator (in-house HBM at 128GB/1.6 TB/s, Atlas 524 EFLOPS supercluster, ByteDance $5.6B). Confirms vertically integrated non-Nvidia AI compute is commercially viable at scale — supports XPU thesis directionally. Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-sync 2026-04-19-1354)]] — conviction unchanged (high).

### 2026-04-16
- New research: [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive]] — Jensen Huang confirms ASIC margins ~65% vs Nvidia's ~70%: "what are you really saving?" Validates AVGO margin durability in custom ASIC business. Also calls Anthropic a "unique instance" for TPU/Trainium growth — directionally supports AVGO's XPU demand concentration risk. Conviction unchanged.

### 2026-04-15
- Template restructure: Renamed/repositioned Business Model section. Added framing paragraph — conviction unchanged.

### 2026-04-14
- Major thesis restructure: Consolidated all LLM sources (Gemini, Claude, ChatGPT). Added Industry Context and Outstanding Questions. Q1 FY2026: $19.3B rev, $8.4B AI (+106%), $13.1B EBITDA. Anthropic-Google deal locks partnership through 2031. 30K VMware-to-Nutanix migrations. Forward P/E 28x — conviction upgraded medium → high.

### 2026-05-11 (/sync)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Samsung HBM3E 8-Hi continues as the lifeline product for non-Nvidia HBM demand — TPU v6/v7 (Google), Apple custom silicon, OpenAI XPU programs sourcing through AVGO benefit from Samsung's HBM3E capacity not being allocated to Nvidia Rubin first-cycle. Vera Rubin HBM4 ~70/30/0 SK Hynix/Samsung/Micron supports AVGO XPU supply path independent of SK Hynix Nvidia priority. Conviction unchanged at high — incremental positive on XPU margin durability via secured upstream memory sourcing.

### 2026-05-12 (/sync)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Intel **EMIB-T (H2 2026 launch)** at 120×180mm 24-HBM-stack package vs TSMC CoWoS-L (NVDA Blackwell 100×100mm 8-stack), priced "low hundreds" vs $900–1,000 CoWoS Rubin-class, becomes a credible second-source packaging path for AVGO XPU customers (Google TPU, OpenAI, Meta MTIA, Apple) facing CoWoS allocation squeeze (NVDA 60–65% of 130K WPM 2026). Intel publicly named AVGO as an EMIB engagement target alongside MRVL. Conviction unchanged at high — adds an unmodeled cost-arb optionality on XPU customer migration (positive optionality), but does NOT yet displace TSMC CoWoS as the dominant 2026–2027 architecture.
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Microsoft Maia 2/3 ("Griffin") on Intel 18A/18A-P under $15B contract is the highest-profile non-AVGO custom-silicon hyperscaler deal — competitive concern for AVGO's Microsoft custom-ASIC narrative if Maia roadmap displaces AVGO design-services share at Microsoft. Watch Microsoft custom-silicon roadmap commentary in MSFT FY26 calls. Conviction unchanged — Microsoft is not currently in AVGO's named hyperscaler customer set; structural overlap remains low.

### 2026-04-14 (earlier)
- [Gemini/ChatGPT]: Initial thesis created from Broadcom investment analysis. Hock Tan aggregation strategy, AI positioning, VMware integration — conviction medium.

### 2026-04-22
- Sector re-scoped: Semiconductors & Photonics → Custom Silicon & Networking Semiconductors (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: replaced stale [[Sectors/Semiconductors]] with [[Sectors/Custom Silicon & Networking Semiconductors]] in Related Research (aligned with frontmatter sector field and new sector-note sector fill).

### 2026-04-26
- Addressed user callouts: 1 fresh [!question] in §Industry Context → The Ethernet Architectural Transition. Expanded subsection with two new paragraphs: (i) Ethernet vs InfiniBand tradeoffs (latency, RDMA, scaling ceiling, TCO, vendor concentration) cross-referenced to [[Sectors/Custom Silicon & Networking Semiconductors.md]] sector deep-dive; (ii) Nvidia Spectrum-X treatment — Spectrum-4 + BlueField-3 + ConnectX-7/8 stack, +760% YoY to $1.46B Q1 2025, Spectrum-X1600 6-month slip behind Tomahawk 6, framed as Nvidia hedge validating Ethernet wins (not Broadcom-killer). Conviction unchanged — strengthens existing thesis bull case for compute-agnostic networking franchise.
- Manual edit: VMware acquisition 30-month performance update (web research + synthesis). Restructured §Industry Context → "VMware and the Private Cloud Moat" into comprehensive "Acquisition Performance Update (April 2026)" subsection with: (i) financial transformation table (op margin 13–22% pre → 78% Q4 FY25 — largest software-M&A margin expansion ever; ARR +19% YoY; FY25 software revenue $27B +26%; 87–90% of top 10K enterprise on VCF subscription); (ii) customer churn data (Nutanix +2,700 new logos FY25, ~30K cumulative wins from VMware vs ~200K addressable base = ~15% penetration; Gartner forecast 70% migration by 2028; Western Union 1,200 apps + Computershare 24K VMs as named migrations); (iii) pricing-economics evidence (AT&T 1,050% increase quote, Computershare 10–15× quote, 800–1,500% range across base; VCSP termination Europe Jan 2026); (iv) legal/regulatory landscape (AT&T settled Nov 2024; Siemens active US Delaware court; CISPE EU complaint March 2026 + General Court annulment appeal); (v) Hock Tan playbook comparison vs CA + Symantec (margins exceed both prior franchises); (vi) verdict synthesis (financial home run at sustained reputational cost; software segment alone worth ~$250B at 12× = 3.6× $69B purchase price in 24 months). Updated Key Non-consensus Insight #2 with FY25 outcome data + ~15% Nutanix penetration framing. Updated Outstanding Question to reflect mostly-answered status + new NRR cohort-disclosure ask. Updated Bear Case driver with EU CISPE / Siemens specifics. Updated Risks #2 with four-vector decomposition (EU Commission action / Siemens precedent / VCF 9 cliff / NRR disclosure). Added VMware-specific metrics to Key Metrics table (op margin transformation, software gross margin 93%, ARR growth, TCV bookings $10.4B, VCF migration %, customer-conversion count, Nutanix penetration). Conviction unchanged — strengthens existing software-annuity-decoupling bull case with quantified financial transformation; EU CISPE remains the principal undiscounted regulatory risk.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: TPU capacity tightness (Gemini Enterprise tokens 10B → 16B/min in 3 months, +60% sequential) + "agentic chip design" co-design loop with Broadcom — directly strengthens custom-silicon-partner Bull Case. Anthropic hosted on Google Cloud expands TPU end-customer mix beyond Google-internal. Conviction strengthened — TPU demand acceleration is direct AVGO revenue exposure.
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: 1T-parameter dense models as agent-era entry ticket + research-bucket = 3x pre-train compute support custom-silicon demand floor (TPUs + AWS Trainium tightened concurrently). Conviction unchanged.
- [[Research/2026-04-22 - Marc Andreessen on Internet Media Fragmentation and Outrage Cycles - video-transcript]]: Tangential AI-bubble macro mention; no thesis-moving evidence. Conviction unchanged.

### 2026-05-19 (/sync)
- Cross-thesis propagation from [[Macro & Technology/800VDC Adoption]]: Macro note covers 800VDC rack-architecture transition with NVIDIA Kyber (±400V/800V, March 2026) + OCP Mt. Diablo sidecar (Meta/Google co-authored) as the two parallel hyperscaler paths. The macro now includes a quant-screening framework (AI-DC Rev/OP exposure %, ROIC/EV-EBIT LTM) across ~50 value-chain beneficiaries. AVGO is the dominant custom-ASIC design partner for the Mt. Diablo path (Trainium, MTIA, Maia, TPU) — XPU programs create incremental high-current power-delivery demand parallel to NVIDIA GPUs across the same 800VDC infrastructure. Macro listed under §Adjacent exposure (theses that touch the chain) in the macro's affected-theses table. Conviction unchanged at high — adds an unmodeled exposure vector to AVGO XPU volume (positive optionality on hyperscaler 800VDC capex) without altering core custom-silicon-partner narrative.

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags UPSIZE to 7-9% (second-best structural compounder; VMware decouples ~35-40% of revenue from semis cyclicality) — conviction unchanged (high); sizing call.

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: Broadcom abandoning own SPIL FOWLP packaging → TSMC COUPE roadmap ("start fresh" on grating + MRM); Google refuses CPO on reliability grounds. Datapoint mainly strengthens [[Theses/TSM - Taiwan Semiconductor]] (CPO value concentrates at COUPE); no natural AVGO body home (no CPO section) — retained in Log. Conviction unchanged (high).

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: "CPUs are back" (RL + agentic) expands the merchant/custom CPU set — ARM-as-chip-vendor (Phoenix for Meta/OpenAI/Cloudflare, Venom 2027) plus hyperscaler ARM builds drive incremental Broadcom design-services + high-speed SerDes content; Bluefield-4 DPU/networking-CPU convergence is tangential read-across to the switching franchise. No thesis-level delta. Conviction unchanged (high).

### 2026-06-01 (/sync)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: custom-ASIC HBM content rising (Google TPU v8AX / Amazon Trainium3 8-Hi→12-Hi) supports the custom-silicon demand leg; memoryflation a modest AI-server cost — conviction unchanged (high).

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: Google/Broadcom TPU v7 beat NVDA/AWS to N3 (in production 2025) and TPU v8 stays on N3; Tomahawk 6 / Spectrum 6 networking + Rubin's 1.6T scale-out kicking off 3nm 200G optical DSPs all draw on the binding N3 pool; custom-ASIC HBM content rising 8-Hi→12-Hi. Corroborates the 06-01 custom-ASIC-HBM leg — XPU volume gated by the same N3/HBM squeeze as GPUs, and procurement-as-moat favors the largest pre-committers. Conviction unchanged (high).

### 2026-07-09
- Mental models pass: batch-3 evidence sweep populated ## Mental Models — retro-logs the missing Jun 3 print (record Q2 but FQ3 AI guide $16B vs $17.2B + chips-only pivot → -12.6%, $1.3T sector wipeout; bookings >$30B / 3x b2b say timing-not-demand); Jalapeño shipped, Anthropic → 5GW, Apple $30B deal reversed the insourcing bear; Google TPU ecosystem fragmenting (MediaTek/Marvell/Intel) is the live share question — conviction unchanged (high); no Conviction Triggers section exists — write one; FQ3 print ~early Sep.

### 2026-07-10
- Comparison [[Research/2026-07-10 - MRVL vs AVGO - Competitive Comparison]]: AVGO owns the layers MRVL must traverse (80-90% switching + 224G-SerDes/CoWoS ASIC-IP + VMware annuity) → ~75% vs ~60% GM, ~23x vs ~54x fwd P/E; MRVL competes on a different layer (memory-fabric), not catching AVGO — conviction unchanged (high); Google custom-ASIC share <70% for 2027 is the one crack to watch.

### 2026-07-12
- Numbers refresh: 4 metrics updated, 1 material. FY2025 Revenue ~$69B est.→~$64B est. (-7.4%, material); Market Cap ~$1.80T→~$1.90T (+5.7%); Stock Price ~$371→~$400 (+7.8%); Forward P/E 28.1x→34.6x (+23%, just under materiality threshold). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260712-174510)]]

### 2026-07-12 (/numbers)
- Numbers refresh (second same-day pass): 0 metrics changed — all 6 mapped rows (Market Cap, Stock Price, Forward P/E, FY2025/FY2024 Revenue) round to already-current displayed values. Flag: Summary still opens "At 28x forward earnings..." — live Forward P/E now 34.6x (from the prior refresh); the same 28x figure also recurs in §Industry Context → VMware acquisition analysis ("AVGO would trade closer to... 15-20× vs current 28×"). Consider `/deepen --section "Summary"` (and the Industry Context VMware subsection). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260712-184111)]]

### 2026-07-12 (/deepen --sync-metrics)
- Metrics synced: forward P/E 28x→~34.6x across Summary + Industry Context (sub-threshold, comprehensive sweep). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-deepen-metrics-sync 2026-07-12-203456)]]

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: CoWoS scarcity persists (Wei: "limiting my customers' growth") — allocation risk + packaging-ASP inflation for XPU programs; TSMC openly welcomes EMIB-T overflow (Google TPU v9 reportedly evaluating EMIB) — conviction unchanged (high); a validated second packaging source would ease AVGO's constraint at the cost of TSMC lock-in depth.

### 2026-08-12
- [[Research/2026-08-12 - AVGO MRVL - Arista Q2 3B Supply Chain - news]] + Alphabet/Theseus demand: Ethernet/AI fabric + custom-infra pull — conviction unchanged (high).
- [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]: Calvert siting friction lengthens announced-MW pipelines; dollars rotate to permissive/self-supply sites — conviction unchanged.
- [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]]: ABF demand raise supports custom-ASIC packaging intensity; conviction unchanged.
- [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]]: AI factory underwriting — custom silicon/networking share of factory BOM remains contested; conviction unchanged.

### 2026-08-13
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]: Helios rack-scale around MI455X (Ethernet/UALink fabric) — merchant switching attach option — conviction unchanged.
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon 2026 capex ~$220B + custom-silicon >$25B ARR — XPU/Ethernet demand; Trainium mix is the ASIC seat risk — conviction unchanged.

### 2026-08-14
- [[Research/2026-08-14 - TSM NVDA AVGO - N2 100k Wafers YE26 - news]]: Named N2 customer in EDN/Wccftech rumor — not an XPU/Ethernet print — conviction unchanged (high).

### 2026-08-15
- [[Macro & Technology/AI Datacenter Financing Mechanism Design]]: XPV framed as vendor-financed offtake — $29B backstop retains customer-credit + rack-recovery risk inside "contracted" revenue; BofA $370B/$42B 20GW RVG-scaling model flagged for ingest — conviction unchanged (high).
- Metrics synced: 41 figures updated across 10 sections (FMP quote/ratios/estimates + Q2 FY26 press release, Bloomberg/CNBC/Reuters web). Body re-anchored from Q1 to the Jun 3 Q2 print — AI $10.8B +143% but $16.0B FQ3 AI guide + chips-only pivot = 12% derate, fwd P/E now ~33.9x; Apple >$30B/2031 deal defuses the insourcing bear. Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: optically connected flash is an amplification of CPO/scale-up SAM, not a new SAM — on-package HBF does not kill optics if models keep growing — conviction unchanged (high).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit (Gate 2 fail: XPU still in ~34x NTM); conversion of new optionalities is customer-pull not mission-funded. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-19 - TSM AVGO - TSPA Taiwan AI Five Tigers - news]]: custom ASIC “does not need to displace NVIDIA” is demand-constructive for the complementary-fleet thesis; MediaTek DC trajectory remains the watched share threat — conviction unchanged (high).
- [[Research/2026-08-18 - TSM NVDA AVGO - TSPA TSMC 75pct US Revenue - news]]: TSMC customer-map colour only — conviction unchanged (high).
### 2026-08-22
- [[Research/2026-08-21 - NVDA - SemiAnalysis Open Models Catching Up - deep-dive]]: $100M/MW vs sub-$30M/MW auction is mix-supportive for OAI/Anthropic XPU programs — conviction unchanged (high).
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: Google five-category MRVL agreement is attach, not a BRCM training-TPU close-out; T100 wallet-share does not move Tomahawk 80–90% near term — conviction unchanged (high).

### 2026-08-27
- [[Research/2026-08-27 - AVGO NVDA 000660 - OpenAI Jalapeno ASIC Hot Chips - news]]: OpenAI XPU is silicon-in-lab (700W, HBM4, Tomahawk6), not a backlog-dollar print — no AVGO triggers — conviction unchanged (high).
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: Fusion NVHBM is NVIDIA containment of XPUs; Tomahawk still compute-agnostic — conviction unchanged (high).

### 2026-08-28
- [[Research/2026-08-28 - AVGO NVDA - OpenAI Jalapeno InferenceX First Results - news]]: OpenAI Jalapeño InferenceX 1.5–1.9× work/W vs GB200/300; YE26 deploy; keeps buying NVIDIA — multi-source not swap — conviction unchanged

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Layers 1+6 restates Insight #1/#4 (Tomahawk sits regardless of compute vendor; Ethernet vs IB already tipped); layer 9 CPO is adjacency, not a Tomahawk-6 / 2027-target print — no AVGO triggers — conviction unchanged (high).
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Thor Ultra remains the NIC/transceiver seat on Ethernet scale-out; Jalapeño process/moat (small team + AI-written RTL) is a flag on Insight #3 in-sourcing-overstated, not an AVGO allocation or yield print — conviction unchanged (high).
- [[Research/2026-08-29 - AVGO - 70B AI Chip SPV Debt Talks Anthropic - news]]: CNBC/Yahoo: talks to raise ~$70–80B (Bloomberg path ~$100B; senior ~$45B / junior ~$35B, fluid) via SPV that buys custom chips and leases them to labs including Anthropic; extends June $35B Apollo/Blackstone 20 GW by 2028 package; AVGO guarantees part of the senior paper ('where the risk sits'); terms not final — no registered triggers — conviction unchanged (high).

### 2026-08-30
- [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Server-side duty stack raises BOM on TSMC-leading-edge XPU/Ethernet fabrics — second-order, not a Tomahawk/2027 AI-revenue print — no AVGO triggers — conviction unchanged (high).
- [[Research/2026-08-30 - NVDA AVGO SPCX - Anthropic MatX Talks Custom Silicon Hedge - news]]: Anthropic training-chip hedge (MatX) beside OpenAI inference Jalapeño — mix expansion not XPU award change; mild Insight #3 in-source flag if RTL internalises — conviction unchanged (high).
- [[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]]: custom silicon captures hardware tokens/watt; a 6B-active mix shift still cuts FLOPs per last-year-frontier job on XPUs too — second-order, no AVGO trigger — conviction unchanged (high).

### 2026-09-01
- [[Research/2026-09-01 - NVDA AVGO MRVL - Meta MTIA 300 Ethernet NIC Accelerator - news]]: Package-level Ethernet RDMA for both Scale-Up and Scale-Out is architecture evidence for Insight Ethernet-tipped + Meta among XPU customers; no Tomahawk attach or backlog print. No AVGO triggers — conviction unchanged (high).
- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: MediaTek Fusion/MGX custom-XPU channel is a watch if it contests Broadcom XPU seats; this article names no customer and leaves Tomahawk on scale-out Ethernet. No AVGO triggers — conviction unchanged (high).
- [[Research/2026-09-01 - AVGO - VMware AI Factory Private AI Cloud Explore - news]]: AI Factory is not a separate SKU / does not cost extra; Flexential all-in is directional for Insight #2 remaining-base wallet, while Gartner 76% negative / 55% full-migration-by-2029 keeps the diaspora half intact. CISPE/Siemens/antitrust untouched. Catalyst path opened, not fired — watch Sep 2 for named production / VCF AI attach. No AVGO triggers — conviction unchanged (high).

### 2026-09-02
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Trailing P/E ~63x→~60x. Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260902-215427)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260902-214926)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260902-213850)]]
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E 33.9x→31.9x. Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20260902-213149)]]
- [[Research/2026-08-30 - Macro - P Equity Speedrun Events Aug31-Sep4 - news]]: Calendar confirmation — AVGO still in Aug 31–Sep 4 AI-hardware earnings slate; oil/Hormuz + Sep 4 NFP overlays, not structural AI-networking revise — conviction unchanged.
- [[Research/2026-09-02 - AVGO MRVL - Alchip Reportedly Google TPU ASIC Partner - news]]: Alchip reportedly positioning as further Google TPU ASIC partner (unconfirmed CTEE/TechSoda); supplier-spread / CoWoS-seat dilution watch — not a named award; primary BRCM hard-IP seat intact — conviction unchanged (high).

### 2026-09-03
- [[Research/2026-09-03 - AVGO - Q3 FY2026 Earnings AI Chip Sales Tripled - earnings]]: Q3 29.59B / AI 16.7B (+54% QoQ) beats company 29.4B/16.0B; Q4 AI 21.7B vs total 34.8B; software 8.8B +29%; Google 2031 intact, Marvell dual-source not a contract break; 2027 100B target untested — no trigger fire.

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Scale-out Ethernet vs scale-up platform lock as data-movement share of AI system economics rises through 2028 — conviction unchanged (high).
- [[Research/2026-09-04 - AVGO - Anthropic Largest XPU Customer FY27 FY28 Roadmap - news]]: Anthropic framed as largest XPU customer on FY27/FY28 roadmap; demand still outrunning capacity after Q3 AI $16.7B/$21.7B guide — conviction unchanged (high).

### 2026-09-06
- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — FY28 >$30 EPS path + Austin $115B/$230B chip lines restated; Google 4× TPU/MediaTek is live concentration overhang Austin/Vik push back (price not walk-away) — conviction unchanged (high).

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: Thor Ultra incremental NIC evidence; BlueField competitive color only; Meta dual-mandate supports flywheel — no triggers — conviction unchanged (high).
- [[Research/2026-09-08 - NVDA AVGO - SemiAnalysis InferenceX TPU Ironwood vs Blackwell - deep-dive]]: InferenceX validates external TPU perf/$ vs Blackwell — custom-silicon / Google-ASIC path colour for AVGO — conviction unchanged (high).
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung HBM4 base-die SF4 ramp names Broadcom as socket — memory-attach colour for XPU — conviction unchanged (high).
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic $517B lock — direct TPU via Broadcom/Google + Samsung foundry for Broadcom-designed chips; reinforces largest-XPU-customer arc — conviction unchanged (high).
- [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]]: UBS CoWoS 260k + CPO test bottleneck — switch/XPU packaging cadence constraint, not a design-win print — conviction unchanged (high).

### 2026-09-10
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — Anthropic $517B nine-corridor / FluidStack $50B / mid-October IPO calendar colour (GW/AVGO $ split live in Sep-4/Sep-8 notes, not restated) — conviction unchanged (high).

### 2026-09-17
- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]: Google–Broadcom–Anthropic–Apollo TPU dual-backstop cited as the template Nvidia is weaning investors from (25% RVG, silent on DC backstop) — conviction unchanged.
- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]: Best-vs-best InferenceX squeeze questions custom-accelerator *open-inference share* (not near-term AVGO build fees through 2027–28) — conviction unchanged (weakens measured TPU cost-win narrative).
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]: Korea sovereign AI optics blank — packet-switch / CPO seats (Teralynx etc.) land with US silicon/optics names — conviction unchanged.
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]: Semi Doped 11 Sep cross-check colour (Jalapeno/OpenAI ASIC path already on tape) — conviction unchanged.
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]: Soft adjacency vs CRDO/ALAB networking colour in IA memo — conviction unchanged.
- Cross-thesis signal via [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]: open-inference share / cheap-TPU cost assumption contradicted by NVDA NVL72 tokens/$ evidence (Peeled Apple) — Review §Bear Case.
- [[Research/2026-09-17 - NVDA - Apple NVLink Fusion M8 Baltra Servers - news]]: Cross-thesis — Apple M8 Baltra + NVLink Fusion frames custom silicon as co-existence / interconnect attach, not pure AVGO ASIC displacement of NVIDIA — conviction unchanged.

### 2026-09-18
- [[Research/2026-09-15 - TSM NVDA AMAT ASML AVGO - Semi Doped Daily Update September 15 - news]]: Semi Doped 15 Sep — Hock Tan CNBC: AI revenue targets unchanged despite Anthropic pacing rhetoric that hit NVDA/MU — offtake not rewritten by safety talk — conviction unchanged (high).

### 2026-10-03
- [[Research/2026-10-03 - MRVL - 1.6T Optical DSP Yield Power Ramp - news]]: Asia Tech Research — AVGO 1.6T DSP smoother on TSMC 3nm vs MRVL Samsung lag; elevated share into 2027 40–45M-unit 1.6T wave; soft Tomahawk 6/Helios UALoE adjacency from same-day fabric colour — conviction unchanged (high).

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap — switch engines packaging/optical-probe constrained (SoIC + optical probe) beside laser rationing — conviction unchanged.
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang — scale-out CPO mass-prod colour; path-agnostic optical test supports interconnect attach — conviction unchanged.

### 2026-10-06
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA reads SemiAnalysis' 25% Jalapeño A0→B0 perf/watt delta as a catastrophic stepping miss, contradicting the "Jalapeño proves design velocity" counter (§Risks Google TPU bullet) and Insight #5 "shipped on schedule"; IA assigns no Broadcom-vs-OpenAI blame; single-source — review §Risks — conviction unchanged (high).

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NBIS - SemiAnalysis Anthropic Subscriptions 5x More Value Than OpenAI - deep-dive]]: weak — Anthropic's ~42%-of-compute subscription slice lowers blended revenue/MW to ~$67M [1×: SemiAnalysis]; Broadcom's Anthropic TPU exposure sits on the take-or-pay side of the 10-07 waterfall, so subscription-limit cuts would land on flexible neocloud MW before contracted TPU capacity [inference] — no trigger — conviction unchanged (high).
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]]: the unguaranteed US$18bn tranche's placement speed is the dated test of appetite for model-maker credit without the Broadcom guarantee; the guaranteed first tranche concentrates contingent exposure on AVGO [VB read] — no trigger section — conviction unchanged (high).

### 2026-10-14
- Cross-thesis signal via [[Research/2026-10-14 - NVDA - Meta Spectrum-6 Google Falcon ConnectX-10 OCP Networking - news]]: Insight "Tomahawk sits in the data path regardless of compute vendor" / "Ethernet tipped" read-through contradicted by NVDA evidence — Meta, a primary Arista-on-Broadcom account, is adopting Spectrum-6 + Multiplane as the scale-out fabric for its Vera Rubin builds even though Tomahawk 6 shipped first; Ethernet won, but the winning ASIC inside Nvidia GPU clusters can be Nvidia's (MTIA/non-AI fabrics not addressed). Review §Risks/§Bear Case.
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]]: Broadcom is the only systems company in AMAT's EPIC innovation tier (packaging requirements fed back into process) — conviction unchanged (high): neutral colour.

### 2026-10-17
- Cross-thesis signal via [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: the six-XPU-customer flywheel (ByteDance a named account) contradicted at the margin — ByteDance is reportedly near an AI data-centre chip supply deal with MediaTek (Bloomberg; terms, node, volume undisclosed), a second-source path for a Broadcom XPU customer, though TSMC's ≤7nm China AI halt points to older-node or offshore parts. Review §Risks (customer concentration / frenemy). Conviction unchanged (high).

### 2026-10-19
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]: Anthropic buys ~1.5 GW of TPUs via $60B North Star with Broadcom guaranteeing ~$42B senior → TPU volume widens beyond Google's own capex (supports custom-silicon demand) but adds vendor-financing contingent exposure (new Risk bullet) — conviction unchanged (high).

### 2026-10-20
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]]: Google rises to 31% of 2027 accelerator HBM bits and ~46% of the increment in UBS's model (unchanged since Aug) → validates the TPU-volume leg — conviction unchanged (high).
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]: MediaTek-side TPU v9 slip to 1Q28 extends Broadcom-led v7/v8 through 2027, raising Broadcom's relative share of 2027 Google dollars — conviction unchanged (high).
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]]: weak match — upstream PyTorch de-CUDA patches help TPU and other non-Nvidia backends if merged — conviction unchanged (high).

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: Broadcom/Molex 224G AEC data quality and the Meta + Broadcom CPO trial support technical leadership; the xAI 6 m AEC failure applies to Broadcom too; low signal — conviction unchanged (high).
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]]: S-1 tab splits Broadcom TPU lease >$160B (single-source) plus Google Cloud $111B → Anthropic is a custom-silicon customer first; AVGO gains most from the increase since September — conviction unchanged.

### 2026-10-23
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: weak match — noncancelable compute framing supports the custom-silicon demand floor; TorchTPU (native PyTorch on TPU) is mildly supportive of the Broadcom-built TPU programme — conviction unchanged (high).

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: CASPA: Broadcom supplies Anthropic on installment-payment terms (vendor financing) and is named among design houses whose margins hyperscalers aim to strip (~$20B same-compute claim, base undefined) — conviction unchanged (high).

### 2026-10-27
- [[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]]: ~$42B North Star guarantee now a disclosed RVS formula (72.5% trigger, ~$43B peak) → §Risks vendor-financing bullet updated; combined contingent book ~$72B [est.] on one BB+ lab; Insight #5 supported on demand, complicated on revenue quality — conviction unchanged (high).
- [[Research/2026-10-26 - SPCX NVDA NBIS MRVL - Anthropic Files S-1 417B Compute Commitments - news]]: ~$161.2bn five-year TPU lease is Anthropic's largest commitment line → supports XPU flywheel demand; same counterparty concentration — conviction unchanged (high).

### 2026-10-28
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]]: weak match — custom-silicon competition now a contest of financing capacity (Nvidia/AMD equity checks vs the 26 Oct $63B SPV) — conviction unchanged.
- [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]]: TPU distribution widens via OCI from 2027 → incremental volume for the 8t compute-die seat if it holds; size undisclosed — conviction unchanged (high).

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: Austin frames Broadcom's residual value support on the $63B Anthropic facility as the new element vs CRWV's 2023 GPU-debt precedent; adds Pimco $4B / pension-insurer buyer-base colour and Azure HAMR-SMR qualification with Broadcom HBAs (small storage-connectivity positive) — RVS already carried in §Risks; no Conviction Triggers to test — conviction unchanged (high).
- [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]]: Google confirms the Anthropic TPU relationship runs 'directly and via Broadcom'; merchant TPU-system ramp in 2027 = incremental XPU volume — supports Insight #3 (in-sourcing risk overstated) — conviction unchanged (high).

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: Anthropic XPU RVS loss severity cannot be sized like GPU-backed debt — custom-XPU resale market is a handful of buyers, so stress-case recovery is lower and correlated with the same hyperscalers; proposed Outstanding Questions refinement (resale-market depth for custom XPUs), not rewritten; Digitimes ranks AVGO ahead of MediaTek for Anthropic — conviction unchanged (high).

### 2026-11-01
- Cross-thesis signal via [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]: AVGO's 'only full-stack AI networking vendor' positioning contradicted at the margin by a Marvell that would own InP lasers + CPO optics + DSPs (Counterpoint: 'major challenge to Broadcom'); offset: channel conflict could shift merchant DSP sockets to Broadcom. Rumor, unconfirmed. Review §Risks/§Bear Case. Conviction unchanged (high).

### 2026-11-02
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]: Broadcom's Ethernet-switch kit-pricing playbook is the template a vertically integrated Marvell would copy; Broadcom named an alternative PAM4 DSP source if module makers diversify away from Marvell; its optics run arm's length — no trigger touched — conviction unchanged (high).

### 2026-11-03
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]: Broadcom is a DSP alternative for module makers if a Marvell-owned Lumentum triggers channel flight; deal signed (4.500x, ~$115B EV, close 1H CY28) — conviction unchanged (high).
- [[Research/2026-11-02 - SPCX NVDA NBIS AVGO - Anthropic Amended S-1 Q3 17B Revenue 895B Commitments - news]]: S-1/A confirms ~$161.2B five-year TPU finance leases non-cancelable, equipment-secured, Anthropic-guaranteed with cross-defaults; $42B Broadcom NPA can fund rent; part of the 2026 lease assigned to a financing SPV (matches the $63B SPV note) — supports the TPU-seat leg — conviction unchanged (high).
- [[Research/2026-11-02 - META NVDA NBIS 000660 SPCX - SP Turns Meta AA- Outlook Negative 2027 Capex Above 225B Compute Resale Channel - news]]: S&P cut AVGO's outlook to stable from positive on customer concentration the same day as Meta's negative outlook — agencies now score both sides of the AI capex trade — conviction unchanged (high).

### 2026-11-05
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]: supports — IA names Broadcom the main destination for DSP sockets leaving a Marvell-owned Cloudlight and for Marvell/Innovium engineers, and says MatX moved custom work to Broadcom despite Marvell's strategic stake [1×, conflicted author] — conviction unchanged (high).

### 2026-11-06
- [[Research/2026-11-06 - NVDA AVGO - Epoch Broadcom TPU Shipments Double to 2M H100eq - news]]: Epoch AI: TPU compute shipments ~doubled FQ2→FQ3 to nearly 2M H100e — supports custom XPU ramp / Google-Anthropic demand; reinforces Bull Case custom-silicon — conviction unchanged (high).

### 2026-11-07
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]: locked T-glass + substrates for 2026–2028 — supply-chain management edge on AI/ASIC packages — conviction unchanged (high).

### 2026-11-09
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]: low signal — Broadcom praised for FEC analysis, named among AEC vendors failing 6 m at 1.6T; AEC is not load-bearing for the thesis — conviction unchanged (high).
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]: Counterpoint via KII: Broadcom has no base-die answer and is the last big design house outside Nvidia's orbit after Marvell/MediaTek moved inside — new risk vector for the custom-ASIC franchise (Risks appended); author's 55% base case keeps AVGO safe; watch mid-Dec FQ4 for a named base-die partner — conviction unchanged (high).

### 2026-11-11
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]]: TPU program widens (four gen-8 systems) but 8tx/8i Max design partner is not named, so the Google share-migration bear is untouched; Nvidia-order-slowdown → ASIC capacity chatter unconfirmed — low signal — conviction unchanged (high).
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]: Serviceability case against switch-level CPO lock-in restated with no deployment data — neutral for the Tomahawk 6 CPO roadmap — conviction unchanged (high).
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]]: Efficiency-premium framing (Jalapeño 1.5–1.9× perf/W, company-reported) is weakly supportive of custom inference silicon; thesis has no Conviction Triggers section to score against — conviction unchanged (high).
- [[Research/2026-11-11 - NBIS SPCX NVDA 000660 - Anthropic Sets IPO Price Range 70 to 78 Implied Valuation 1p404 Trillion - news]]: Broadcom is among seven Class N buyers; Google (TPU partner) matching Nvidia's $10bn keeps TPU in Anthropic's mix — vendor-financing colour — conviction unchanged (high).

### 2026-11-13
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]]: Broadcom named among Tier 1 HBM buyers paying ~$3.7–4.1/Gb vs Nvidia's ~$3.0–3.3 [est.]; exit framed as 'really good for all Nvidia competitors', so custom-silicon supply access improves if Nvidia priority fades; no AVGO-specific numbers — supportive, conviction unchanged (high).
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]]: Broadcom-supported ASIC programmes named beneficiaries of inference-driven diversification; no Conviction Triggers section to test; low signal — supportive, conviction unchanged (high).
- [[Research/2026-11-12 - NVDA 000660 NBIS - The Nvidia Machine Is Self-Sustaining and Was Already Facing a Tougher Future - news]]: Opinion-level support for the custom-XPU share-gain leg in 2028+, with the CEO exit removing Nvidia's strongest advocate; no order data — mildly supportive, conviction unchanged (high).

### 2026-11-14
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]]: Opinion support for the share-shift leg: tighter Nvidia vendor financing pushes capital-constrained buyers toward cheaper ASICs; growth comparisons (TPU +103%, Trainium triple-digit) are [1×: P Equity] and not propagated — supportive, conviction unchanged (high).
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]: Chatter that Broadcom has secured 2027–28 supply to use Nvidia's leadership vacuum [1×: Damnang on X, unconfirmed]; Cisco's $9B hyperscaler AI target and Silicon One P200 scale-across wins add a merchant networking rival in scale-out — two-sided, low signal, conviction unchanged (high).

### 2026-11-15
- [[Research/2026-11-14 - Semis - Semi Doped Radio With a Suction Pump Frequency Hopping - deep-dive]]: Historical explainer: hopping was prior art in 1942 and value accrued to whoever implemented hop timing in silicon, a soft reference-class point for the wireless franchise's replication difficulty that cuts both ways on Apple's in-house Wi-Fi/BT (Proxima unresolved) — low signal, conviction unchanged (high).
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]: Bernstein's ~$50B Google savings figure quantifies the incentive to shift TPU share to MediaTek; challenges Insight #3 (in-sourcing overstated) — surfaced, not rewritten; new Risks bullet; RVG ~$43B is confirmation; no Conviction Triggers section to test — headwind, conviction unchanged (high).

### 2026-11-16
- [[Research/2026-11-15 - NVDA NBIS AVGO - Anthropic IPO Is Make or Break for the Technology Industry - news]]: Restates the $63B Broadcom-rack SPV (backstop ≤$43B) and puts Broadcom in the $26B IPO tranche; the article's money map favours ASIC lines, but no new numbers — low signal, supportive, conviction unchanged (high).

### 2026-11-17
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: Near-term TPU-share bear partly defused (split unresolved, existing supply kept, #2 on secured supply); long-end fee-compression risk added to Bear Case — unchanged (2028 path restated, post-2030 headwind).

### 2026-11-18
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]]: Google externalising TPU as a system + software bundle widens third-party TPU demand that design partners ride; no partner named, TPU-share split unresolved — unchanged.

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: unconfirmed report that Google buys HBM directly would unbundle part of Broadcom's TPU memory pass-through (revenue, not margin) — low signal, conviction unchanged (high).
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]: Broadcom is the reported Baltra partner with its own CPO products; how far its role reaches into Apple's optical I/O is not stated — unchanged.
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]: Broadcom's ASIC revenue cut only 11% vs Nvidia's much larger cut; customer-financing capacity cited as an advantage — Related Research — strengthened (relative share), conviction unchanged (high).
- [[Research/2026-11-19 - NVDA AVGO AMD MU TSM - Anthropic Sets 70-78 IPO Range Targets 1.02T Valuation - news]]: Broadcom $1B into Anthropic's IPO placement — Related Research only — unchanged.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: Anthropic's risk factor on providers' third-party chip financing bears on financed rack structures; its $107.3B raise eases near-term counterparty risk — low signal, conviction unchanged (high).

### 2026-11-21
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]: Google's OCS-stitched TPU domains framed as an inference cost edge; second full-stack TPU supplier stays speculative; 9 Dec earnings is the TPU-volume read — neutral to mildly negative on TPU exclusivity; conviction unchanged (high).
- Cross-thesis signal via [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]]: custom-ASIC turnkey economics (procurement margin on TPU HBM) contradicted by 000660/Google evidence — Google buys v8t HBM direct and MediaTek takes the I/O die; size depends on the undisclosed actual markup (~$3.9–5.2B vs ~$39B over the v8t life). Review §Risks/§Bear Case. — weakened (mild, TPU economics); conviction unchanged (high).

### 2026-11-22
- [[Research/2026-11-22 - AVGO NVDA MRVL - Semi Doped TIL Ethernet Ran at 294 Megabits - deep-dive]]: Historical explainer: Ethernet won on cost and shippability, not peak speed, and its hard problem was contention/retry control (UEC congestion management is the modern version); soft reference-class support for the Ethernet-tipped insight, with the moat in merchant silicon rather than the open standard — low signal, conviction unchanged (high).
- [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]: reported ~20% cut to Broadcom-designed TPU 8i 2027 targets (single-sourced) supports the Google-migration bear — Risks bullet — weakened (TPU share); conviction unchanged (high).

### 2026-11-24
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]: in-house InP laser capacity (~10x by 2030, single-sourced) as a post-2028 CPO cost/supply edge; conflicts with SemiAnalysis's process-reset read (not merged) — Bull Case — strengthened (mild); conviction unchanged (high).
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]: TPU 8i cut gets a named originator (Kuo) and a −12% reaction; still unconfirmed by either company — Risks — weakened (TPU share); conviction unchanged (high).

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: TPU volume chatter (8–9M 2027, no split, unconfirmed); 8i/8t mapping conflict unresolved — Related Research only — unchanged; conviction unchanged (high).
- [[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]]: Ethernet-openness read supported; small future scale-up switch entrant — Related Research only — unchanged; conviction unchanged (high).

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: TPU joins InferenceX and Trainium3 posts 2.28x GB300 perf/$, so custom silicon now publishes on Nvidia's chosen metric; unconfirmed Commercial Times chatter has Nvidia's TSMC CoWoS share falling to 45.6% from 53.4% as TPU/ASICs take more (no AVGO split) — Related Research only — strengthened (mild, unconfirmed); conviction unchanged (high).

### 2026-11-28
- Cross-thesis signal via [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Google share durability contradicted by MediaTek-designed custom HBM5 base die/SerDes for TPU v10 (~2029 [1×: Economy Tribune]) — compounds the 9 Nov no-base-die-answer and 24 Nov TPU 8i cut risks. Review §Risks/§Bear Case.

### 2026-11-29
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]]: Independent wafer-level TPU sizing: Broadcom + MediaTek ~393k 2027 CoWoS wafers (not split); TPU v9 on EMIB-T in 1H28 is a packaging-route change, not a design-partner change — strengthened (mild); conviction unchanged (high).

### 2026-12-02
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Market Cap ~$1.37T→~$1.63T (+19.1%); Forward P/E 14.9x→17.7x. Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 3 clusters updated across 5 locations in 3 sections (all via refreshed Key Metrics table). Largest: Forward P/E reconciled across 2 locations. Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: PMC Solutions gets its own currency in PCIe switching/retimers — new competitor at the margin; low signal for AVGO overall — conviction unchanged (high).
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Expected to take share from Marvell once N3 allocation softens (author view) — conviction unchanged (high).
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]]: Possible optical-DSP share gainer if Marvell keeps Cloudlight; slight caution that its 1.6T AEC data was simulation — mildly supportive — conviction unchanged (high).
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Meta as a TPU tenant at Crux scale and ASICs passing GPUs in 2027 `[chatter]` support the custom-silicon shift; partner attribution not given — conviction unchanged (high).
- Cross-thesis signal via [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]]: scale-up optics share assumption contradicted at the margin by a Marvell + Lumentum vertical bundle that shrinks the merchant alternative — hypothesis, AVGO not named; Marvell's own figure is unattributed. Review §Risks — conviction unchanged (high).

### 2026-12-09
- Underwriting review: identified the pending Q4 guide hurdle and separated design from attach margins — conviction unchanged.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: Broadcom-backed Toppan FC-BGA capacity from fiscal 2028 is low-signal supply colour; OpenAI's resale ambition is context for custom-silicon competition — conviction unchanged.
- [[Research/2026-12-08 - ANT SPCX - Anthropic Will Pay SpaceX as Much as 3.1 Billion a Month - news]]: Anthropic expected to be Broadcom's largest custom-chip customer in 2027; the 9 Dec print's FY27 AI outlook (~$115B) is the read on Anthropic spend durability — conviction unchanged.
- [[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]]: Marvell's native-UALink exit means Ethernet scale-up wins the standards contest, favouring Tomahawk Ultra/SUE — supportive, low weight — conviction unchanged.
- [[Research/2026-12-09 - MRVL CRDO - Credo Slips 3pct as Marvell Enters Active Electrical Cable Market - news]]: Marvell turnkey AECs contest the Credo socket; Broadcom is a weak match via DSP supply to the Cisco programme — conviction unchanged.

### 2026-12-12
- [[Research/2026-12-11 - NBIS AVGO - Broadcom Kawwas Neocloud Deals Not Interested Unless 1 of the 5 - news]]: Kawwas (Barclays, 10 Dec): no neocloud deal unless one of the top 5 (~80% of demand) owns it — confirms demand-owner discipline; low signal — conviction unchanged.
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]]: Trainium4 HBM talks; the source names no design partner — no AVGO read — conviction unchanged.

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: named biggest beneficiary; Mizuho sees AI revenue of $125B in FY27 and $230B in FY28 — supportive sell-side view, conviction unchanged.

### 2026-12-28
- [[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]]: Samsung cited as expanding non-Nvidia HBM customers including Broadcom and AMD as custom ASICs lift non-Nvidia HBM share to 57% in 2027 — conviction unchanged (high).
- [[Research/2026-12-28 - ANT AVGO - Barclays Flags Anthropic Growth Slump and Broadcom Backstop - news]]: §Risks bullet added: Barclays puts Broadcom's Anthropic backstops in focus ($1.5B max liability at 1 Nov → ~$50B by end FY27), framing near-term risk as 2027–28 GW demand rather than immediate default — conviction unchanged (high).

### 2026-12-30
- [[Research/2026-12-30 - MRVL - Lumentum Sets Feb 9 Vote as Marvell Fixed Ratio Offer Shrinks - news]]: Log-only; indirect context only; the Lumentum deal's regulatory delay does not change this company's operating case — conviction unchanged (high).
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]]: §Industry Context: DSP shortages support demand for Broadcom as the second high-end DSP supplier to module makers seeking alternatives. — conviction unchanged: no reported customer switching (high).
- [[Research/2026-12-30 - ANT - Anthropics neocloud Fluidstack loses data-centre partners as deals unravel - news]]: Log-only; data-centre delays affect deployment timing for TPU-related demand; no cancelled chip orders reported — conviction unchanged (high).

### 2026-12-31
- Numbers refresh: 4 metrics updated (4 FMP), 0 material. Largest Δ: Market Cap ~$1.86T→~$1.91T (+2.9%). Snapshot: [[_Archive/Snapshots/AVGO - Broadcom (pre-numbers 20261231-013433)]]
- [[Research/2026-12-31 - ANT - SEC questioned Anthropics compute deals in all six comment letters before its IPO - news]]: §Risks: SEC questioned combined accounting for Broadcom equipment leases and surrounding data centre agreements. — conviction unchanged: no outcome reported (high).
- [[Research/2026-12-31 - 000660 - AI Chip Memory Demand to Surge 35-Fold, Shifting HBM Race to Capacity - news]]: §Industry Context: Counterpoint forecasts 35-fold custom-ASIC HBM demand by 2028 relative to 2024. — conviction unchanged: no share attributed to Broadcom (high).

### 2027-01-01
- [[Research/2027-01-01 - NBIS 000660 MRVL ANT - Big Tech 2027 Capex to Outspend Rest of SP 500 - news]]: Log-only; indirect context only: larger hyperscaler budgets expand the order pool for custom silicon — conviction unchanged (high).
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]: §Industry Context, §Catalysts: advanced optical DSP waits extend as far as the end of 2028 — conviction unchanged: the evidence does not change the central investment case (high).
