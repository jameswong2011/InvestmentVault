---
publish: true
date: 2026-12-03
tags: [thesis, enterprise-software, AI, defense, PLTR]
status: active
ticker: PLTR
conviction: high
sector: Enterprise Workflow AI & Automation
source: Consolidated from Gemini Canvas (2), ChatGPT (2), Claude (4), Grok (1) research conversations + web research April 2026
key_metrics_last_refreshed: 2026-12-31
quartr_id: 3538
---

# PLTR — Palantir Technologies

## Summary

9 December 2026. Palantir’s Q3 US commercial revenue rose 148% to $984M, with aggregate revenue nearly doubling. The strongest case is that customers can write decisions back into live workflows with auditable permissions; a model vendor matching the interface or winning an experimental pilot is weaker evidence of displacement than an incumbent customer moving production decisions and reducing its Palantir contract [Company disclosure](https://investors.palantir.com/news-details/2026/Palantir-Reports). The case remains high conviction at the research level, not a current portfolio holding. The decisive evidence is whether the installed customer expands auditable production decisions and associated contract value faster than model vendors can capture those workflows. Prior research: [[Research/2026-11-06 - PLTR - Q3 2026 Beat Raise Sequential Slowdown Selloff - earnings]] [[Research/2026-11-15 - PLTR - Stress Test]] [[Research/2026-08-12 - PLTR - Q2 2026 Earnings IR Verification]] [[Research/2026-06-29 - PLTR - June 2026 Sell-Off Through Mental Models - news]].

## Key Non-consensus Insights

- **The Ontology is an operational control plane with write-back capability, not a data analytics tool, and the market still partially prices Palantir as a data analytics company.** An Ontology Action atomically updates objects, writes back to source ERPs (SAP, Oracle), and logs the full decision chain with ACID guarantees and cascading updates. Databricks and Snowflake are architected for OLAP reads and bulk writes, fundamentally different workloads. Databricks closed the semantic half of the gap in months (Genie Ontology, GA June 2026), retiring the '2-3 year' context-layer lead we originally claimed, but its agent 'action' remains sandboxed code execution and Lakebase has no awareness of business objects, so what remains unreplicated is governed transactional write-back. Building down from the application layer (Palantir's approach) is architecturally easier than building up from the data platform. **Scope caveat (2026-10-17):** in federated civilian health data the write-back edge is not showing up as incremental value. Guardian/Medact FOIs show 16 NHS trusts and boards not using FDP, several calling it no better than existing systems, and Greater Manchester calling it "duplicative" [1×: Guardian, campaigner-gathered sample]. The insight holds for consolidated, mission-critical buyers (Army EA, Maven); do not generalise it to fragmented public-sector estates where incumbents are "good enough" ([[Research/2026-10-17 - PLTR - NHS FDP 16 Trusts Reject FOIs Product Fit - news]]).

- **The "Context Gap", not model selection, is the real bottleneck for enterprise AI adoption, and Palantir's Ontology-Augmented Generation (OAG) is architecturally LLM-native in a way no competitor's data model is.** OAG goes beyond RAG by giving LLMs access to deterministic logic tools, structured queries over interconnected business objects, and governed write-back actions, all under the same security policies governing human users. Semantic object types with typed properties and named links map naturally to how language models reason, unlike ServiceNow's procedural GlideRecord patterns that require additional abstraction layers. AI outputs grounded in structured, relationship-aware enterprise data substantially reduce hallucination risk vs flat document retrieval. 'Sovereign AI' (launched Q3 2026) extends the claim from grounding a rented model to owning the improvement loop: open-weight models are post-trained on the workflow exhaust the Ontology governs and run locally (L3Harris: an open model beating its frontier model within 48 hours at ~95% lower cost, preliminary and management-selected), turning open-model parity into a reason to buy the orchestration layer at the price of shorter initial contracts.

- **Palantir and ServiceNow are complementary layers of the enterprise AI stack, not competitors, but the market still prices them as substitutes, understating both companies' addressable markets.** ServiceNow's CMDB maps hierarchical service dependencies for closed-loop IT/HR/security automation; Palantir's Ontology maps dynamic semantic relationships across arbitrary entities for cross-domain reasoning and governed action execution. An AI agent reasoning about incident impact needs a service dependency graph (ServiceNow); an AI agent reasoning about supply chain disruption needs to cross-reference manufacturing defects with supplier contracts with warranty claims across siloed domains (Palantir). Complementary positioning effectively doubles the addressable market relative to a competitive framing.

- **The 5-day AIP bootcamp model is a structural distribution disruption that inverts enterprise software economics, and the market hasn't fully modeled its implications for long-term unit economics.** ~75% conversion rate in 5 days vs traditional 6-18 month sales cycles; documented wins include $26M ACV in five weeks and $19M bank expansion in four months. Walgreens deployed to 4,000 stores in 8 months; Q3 2026 added a ~$3M pilot converting to $29M ACV within a quarter. Net dollar retention 165% (Q3 2026, +800bps QoQ); U.S. commercial RDV up 79% YoY to $6.517B. Professional services declined from ~25% of revenue (2021) to ~18-20% (2025), with AI-powered FDE agent further reducing human dependency. Expansion inside the installed base is accelerating (top-20 customers average $146M of TTM revenue, +76% YoY) while logo growth slows (1,090 customers, +20% YoY against +24% in Q2, vs Databricks' 20,000+), so the bootcamp is proving itself as an expansion engine faster than as a broad distribution channel.

- **DOGE and Pentagon budget scrutiny are paradoxically bullish for Palantir: the market prices federal spending cuts as a headwind, but budget rationalization systematically benefits AI-native platforms and destroys legacy contractors.** Administration directed 8% annual cuts (~$50B) across Pentagon programs but simultaneously requested a record $1.5T defense budget for 2027. $10B Army Enterprise Agreement consolidated 75 legacy contracts into a single Palantir integration; ShipOS demonstrated 160 manual hours to 10 minutes for submarine schedule planning. Warp Speed (L3Harris, GE Aerospace, Boeing), ShipOS ($448M Navy), NOS (Nuclear OS), and Maven (Pentagon program of record since August 2026, $2.3B five-year FY27 request against a ~$1.3B ceiling) create long-duration revenue decoupled from commercial SaaS cycles; U.S. government revenue grew +96% in Q3 2026 through the continuing-resolution scare the market priced in June. NVIDIA Sovereign AI OS Reference Architecture (March 2026) addresses air-gapped AI needs hyperscalers structurally cannot serve. The Army's NGC2 procurement qualifies the consolidation claim: a modular multi-prime stack (Anduril data-layer lead, nine non-Palantir app vendors) favours AI-native vendors as a class without handing the next architecture to one of them.

## Outstanding Questions

- **At what growth deceleration rate does the current multiple compress faster than earnings grow, creating a negative return even with continued strong execution?** Palantir's trailing P/E of ~126x ($180.55, 2026-12-02) embeds expectations of sustained 50%+ revenue growth for multiple years. Historical precedent for high-growth software companies shows that the transition from 60% growth to 40% growth typically triggers 30-50% multiple compression. The FY2026 guide has been raised three times, 61% → 71% → 82% → 91% ($8.53B), and Q3 accelerated to +96%, so the year-on-year normalisation curve has not begun, but the market has started pricing the sequential one: a Q4 guide of ~15% QoQ (20% a year earlier) and TCV growth of 6% cost a third beat-and-raise ~14% by late November. Q3 thus dated the question: either the shorter Sovereign AI contracts expand as management expects and the bookings dip is a mix artefact, or +6% TCV is the leading edge of the fade and recognised revenue follows during 2027. ~49x forward revenue and ~108x FY2026 adjusted EPS [est. ~$1.67 from the guide] still embed acceleration persisting, and PEG (~0.8 on FY2026 estimates at the August pass) breaks down when growth decelerates because the denominator shrinks faster than the numerator adjusts. *Answered by*: Q4 U.S. commercial TCV and RDV QoQ and the first FY2027 guide (1 February 2027).

- **How exposed is Palantir's ~$3.8B annualised U.S. government revenue base (Q3 2026: $953M, +96% YoY) to DOGE-driven budget rationalization and shifting political priorities?** The near-term half has been answered in Palantir's favour: the continuing-resolution freeze priced in June never reached the revenue line, Maven became a program of record, TITAN moved to production ($127M) and the Marine Corps took an unlimited service-wide Maven licence. What remains open is the funding and share behind those headlines: the FY27 $1.5T request and Maven's $2.3B five-year line are pending Congress, shared-savings structures (like ShipOS) tie revenue to demonstrated impact, unlimited licences decouple seat growth from spend, and Palantir's endorsement of budget scrutiny ("tear up our contracts if they don't deliver value") has yet to be tested by a cut to one of its own programmes or a change of administration.

- **Is international commercial a 'fix it later' problem or a structural ceiling on the total addressable market?** The outright decline (−10% YoY in Q1 2025) has reversed, with international commercial at $184M in Q3 2026 (+21% YoY), but it grew 1% sequentially in a quarter when U.S. commercial grew 29% and is now 8% of revenue, so the gap is still widening. The friction looks structural in the sense the 2026 European record supplies (objections to closed source code and on-site FDE access, a politically dated NHS exit), and the fixes on offer (the NVIDIA Sovereign AI architecture, the Poland template of customer-held servers and keys) address defence ministries, with nothing equivalent yet shown for a European or Asian enterprise buyer. *Answered by*: international commercial above ~$200M a quarter with double-digit sequential growth, or a named non-U.S. enterprise deployment on customer-controlled infrastructure.

- **Does Palantir's 1,090-customer base (Q3 2026) vs. Databricks' 20,000+ reflect early innings or a structural distribution ceiling imposed by the FDE-intensive model?** Former CFO Colin Anderson acknowledged the FDE model "is only financially sustainable for seven-figure contracts and above." This creates a natural mid-market exclusion zone. The AI FDE agent (natural language Foundry operation) and OSDK (developer self-service) are designed to lower this threshold, but the 2026 data leans towards the ceiling reading: customer growth slowed to +20% YoY in Q3 (from +24% in Q2) in the same quarter that NDR reached 165% and 64 deals of $10M or more closed, so growth is coming from fewer, larger relationships. If the platform complexity inherent in semantic ontology modelling cannot be reduced enough to serve the long tail that Databricks/Snowflake/ServiceNow capture, Palantir's TAM may be structurally smaller than the market assumes: hundreds of billions in defense and complex industrial operations, but not the trillions implied by "enterprise AI OS" positioning.

- **How real is the LLM commoditization threat to the Ontology's value as an orchestration layer?** Open-source models (Llama, Nemotron) now achieve 90%+ of frontier model performance at 84% lower cost. If these models become powerful enough to handle complex, multi-step reasoning without a dedicated ontology, if a sufficiently large context window and a well-constructed prompt can substitute for a structured semantic layer, Palantir's architectural moat narrows. The current evidence suggests the application of the model to messy, real-world data remains a much harder problem than building the model itself (Palantir's own Sovereign AI now post-trains open-weight models inside the Ontology), but this assumption requires continuous monitoring. The deeper risk is "good enough" semantic layers satisfying 80% of enterprise use cases at a fraction of Palantir's cost, and that class widened in 2026: Genie Ontology went GA, Fabric IQ reached GA with its ontology item in preview, Oracle claimed to 'fully automate' enterprise ontologies, and the frontier labs funded their own deployment arms (Anthropic's $1.5B services JV, OpenAI's $4B DeployCo). None of it has yet produced a named Palantir displacement or dented retention (NDR 165%).

- **Microsoft Fabric IQ directly copies the Ontology concept and was announced in November 2025: what is the realistic timeline before it becomes production-ready and commoditizes the simpler end of Palantir's commercial market?** Fabric IQ went GA in June 2026 with its ontology item still in preview (none GA by Ignite in November), so the competing component is not yet a shipping product, but Microsoft's distribution advantage (ubiquitous enterprise relationships, bundled pricing, developer ecosystem) means even a "good enough" semantic layer embedded in the M365/Azure stack could intercept Palantir's commercial land-and-expand at the mid-market tier. Every seam between Microsoft products (SQL Server, Cosmos DB, Dataverse, Power Automate, Fabric IQ) is a place where consistency guarantees break, audit trails fragment, and latency accumulates, but enterprises embedded in the Microsoft ecosystem may accept this friction for the simplicity of a single vendor. This is the "good enough" risk in its most potent form.

- **What does the persistent insider selling pace (~$6M/day in early 2026) signal about management's private assessment of valuation?** Almost all sales occur under pre-scheduled Rule 10b5-1 plans, which structurally reduces the information content of each transaction. But the aggregate pace, $6M daily at the early-2026 measurement despite record revenue and earnings, creates persistent technical supply pressure, and it continued into weakness: on 20 November 2026, ~25% off the October high, Karp filed to sell 675,000 shares (~$99.7M, mostly tied to RSU vesting) and Sankar ~$12.4M. Institutional accumulation was partly offsetting this at the April 2026 writing (JP Morgan +183%, Vanguard +4%, BlackRock +5%), but the insider/institutional divergence warrants monitoring. The question is whether this represents rational diversification by founders with concentrated positions or a subtle signal about growth sustainability at current multiples.

- **How severe is the customer concentration risk from the top-20 customers generating $146M average TTM revenue each (Q3 2026, +76% YoY)?** At ~$7.3B TTM revenue, the top-20 contribute roughly $2.9B or ~40% of total revenue. A single customer loss at this tier would represent a ~$146M revenue hit (~2% of total), but the guidance revision and market reaction would be disproportionate. The bootcamp-driven expansion of the customer base (1,090 total, +20% YoY) is the structural remedy, and the ratio of top-20 revenue to total revenue is the metric to watch: the tail has grown faster than the head for two quarters (top-20 TTM +76% vs company TTM +87% in Q3), early evidence of diversification, though it comes from mid-sized accounts expanding while logo growth slows.
- **Does NGC2's modular, multi-prime design cap Palantir's Army C2 economics at foundation-tenant level?** (added 2026-10-16) The Army split NGC2 by layer: data-layer lead Anduril (10-yr $20B ELA ceiling; $162.8M base task up to $1.8B/5y), AI layer Striveworks ($200M/5y), nine apps to nine non-Palantir vendors (~$93.6M year one), with an ongoing CSO on-ramp. Palantir is one of four "common data baseline" builders the apps are hosted on, but has no newly disclosed NGC2 dollar line, and Rune (sustainment), AIR/Govini (decision analytics) and Onebrief/Stilman (COA planning) sit beside Maven and the ammunition-management franchise. Hosting third-party apps can raise switching cost on the layer underneath (the Ontology-as-control-plane claim) or commoditise it. *Answered by*: a Palantir NGC2 dollar figure; CSO award mix; Army EA / Maven ceiling changes ([[Research/2026-10-16 - PLTR - Army NGC2 Nine App Vendors 93.6M Palantir Platform Not Apps - news]]).

## Business Model & Product Description

### The Conceptual Architecture: Nervous System, Not Brain

The simplest analogy for Palantir's business is that it is the enterprise nervous system: the connective tissue between the AI brain (LLMs, which any company can access) and the enterprise body (operational systems like ERPs, industrial controls, logistics networks, and weapons systems). Databricks and Snowflake are the skeletal system: they store and organize data. ServiceNow is the circulatory system: it delivers workflow oxygen to every department. But neither the skeleton nor the circulatory system can sense, decide, and act in real-time across the whole organism, which is the nervous system's job and what Palantir's Ontology provides.

This distinction matters commercially because it means Palantir is complementary to, not competitive with, the major enterprise platforms. Palantir runs on top of Snowflake, Databricks, AWS, Azure, and GCP data stores. It integrates with ServiceNow, SAP, and Oracle workflows. It deploys on NVIDIA infrastructure. It is model-agnostic, supporting GPT, Claude, Gemini, Llama, and Nemotron. The Ontology is the semantic layer that makes all of these components work together for operational decision-making.

### Product Architecture

Palantir's product stack operates in five layers:

**1. Foundry**: The data integration and transformation platform. Foundry ingests data from any source (ERPs, sensors, databases, documents, APIs), transforms it through configurable pipelines (batch or streaming), and stores it in an immutable, versioned data layer (Parquet/Iceberg). Foundry is the "data operating system": it handles the messy, unglamorous work of cleaning, joining, and governing enterprise data. The Pipeline Builder supports incremental execution to prevent expensive full-dataset reprocessing.

**2. Ontology**: The semantic intelligence layer. The Ontology sits atop Foundry datasets and translates raw data into business-meaningful objects (a Transformer, an Aircraft, a Patient, a Shipment) with typed properties and named relationships. Objects are connected through dynamic semantic links, not hierarchical dependencies, enabling complex cross-domain reasoning. The Ontology uses a Multimodal Data Plane (MMDP) to coordinate read and write operations across heterogeneous infrastructure without requiring massive data replication. OSv2 supports indexing tens of billions of objects per type.

**3. AIP (Artificial Intelligence Platform)**: The AI application layer. AIP provides the tools for building, deploying, and governing AI agents on top of the Ontology. Key components include:
- **AIP Logic**: No-code LLM-powered function builder using Ontology objects as inputs
- **AIP Agent Studio**: Build conversational AI agents powered by any major LLM combined with Ontology context, document context, and custom function-backed context
- **AIP Evals**: Integrated framework for testing agent performance across models and scenarios
- **AIP Document Intelligence**: Advanced chunking and embedding strategies for RAG workflows, using vision-language models and Markdown-optimized chunking for unstructured documents (PDFs, emails, spreadsheets)
- **AI FDE**: Natural language interface for Foundry, converting conversational intent into data transformations, code repository management, and ontology building, effectively an AI-powered Forward Deployed Engineer
- **Sovereign AI** (launched Q3 2026): post-training of open-weight models (NVIDIA Nemotron) on a customer's own Ontology-governed workflow data, run on infrastructure the customer controls; sold through dedicated bootcamps and the source of the shorter initial contracts in Q3 bookings

**4. Apollo**: The autonomous deployment layer. Apollo allows Palantir software to run in any environment, public cloud, private cloud, air-gapped, classified, or edge, with average patch time of 3.5 minutes. This is the key enabler for defense and sovereign AI deployments where cloud connectivity is either impossible or prohibited.

**5. Rubix**: A hardened, zero-trust Kubernetes substrate for managing compute resources in on-premises deployments. Combined with Apollo, Rubix enables the turnkey AI datacenter architecture that underpins the NVIDIA Sovereign AI OS Reference Architecture.

### Revenue Segmentation

Palantir's revenue divides into four segments with dramatically different growth trajectories:

| Segment | Q3 2026 | YoY Growth | FY2026 Guidance | Character |
|---------|---------|------------|-----------------|-----------|
| **U.S. Commercial** | $984M | +148% (+29% QoQ) | >$3.559B (≥143%) | Hypergrowth engine; AIP bootcamp-driven; now larger than U.S. government |
| **U.S. Government** | $953M | +96% (+18% QoQ) | Not disclosed | Structural floor; Army EA + Maven + ShipOS |
| **International Commercial** | $184M | +21% (+1% QoQ) | Not disclosed | Key concern; flat sequentially, 8% of revenue |
| **International Government** | $192M | +31% (+6% QoQ) | Not disclosed | NATO and Poland Maven; NHS FDP role ends 2029 |

The U.S. business reached $1.937B in Q3 2026 (+119% YoY, +23% sequentially), 84% of revenue. The asymmetry between U.S. commercial hypergrowth and an international commercial line growing a seventh as fast is the most important segmental dynamic to monitor.

A novel way to segment the revenue is by contract durability:

- **Structural floor (~40%)**: Long-duration government contracts with multi-year or decade-scale terms: $10B Army Enterprise Agreement, Maven (program of record, ~$1.3B ceiling through 2029), $448M ShipOS, £240.6M UK MoD (sole-source). These are quasi-annuity revenue streams with near-zero churn risk and expansion built into contract ceilings, a claim that holds for defence programmes of record and does not carry to civilian public-sector estates, where the UK has dated Palantir's NHS exit for 2029.
- **High-growth engine (~40-45%)**: AIP bootcamp-driven commercial revenue with 75% conversion, 165% NDR (Q3 2026), and $6.517B U.S. commercial RDV pipeline. This is where growth comes from, but also where volatility lives.
- **Strategic investments (~15-20%)**: Vertical-specific deployments (Warp Speed manufacturing, NOS nuclear, Mortgage OS financial services) and international expansion efforts. These are lower-revenue but high-optionality bets that could become the next growth engine.

### Go-to-Market Model

Palantir's go-to-market operates through three channels:

**AIP Bootcamps**: 5-day intensive workshops where customers build production-grade AI use cases on their own data. ~75% conversion rate. Over 1,300 completed by late 2024, since extended into 'AgentCamps' and Sovereign AI Bootcamps (Q3 2026: 64 deals of at least $10M). This is the primary commercial growth driver and the mechanism that compressed sales cycles from months to days.

**Forward Deployed Engineers (FDEs)**: Full-stack software engineers embedded in customer environments who build production systems, identify patterns, and feed abstractions back into the platform. FDEs are best understood as a distribution strategy disguised as services: they create operational lock-in and drive NDR of 165% (Q3 2026). The model is "only financially sustainable for seven-figure contracts and above" (former CFO Colin Anderson), which creates a natural mid-market exclusion zone that limits customer count but maximizes revenue per customer.

**OSDK (Ontology Software Development Kit)**: Auto-generated TypeScript, Python, and Java bindings that enable developers to build applications directly on top of the Ontology. This is the self-service channel designed to reduce FDE dependency and enable platform adoption beyond the bootcamp-converted customer base.

### Revenue Model

Revenue is primarily software subscriptions with a declining professional services component (from ~25% of revenue in 2021 to ~18-20% in 2025). The subscription model includes annual escalators and is increasingly consumption-based for AIP workloads. Contract shape shifted in Q3 2026: several eight-figure Sovereign AI deals were signed shorter than usual, which lifts near-term revenue and NDR while lowering the TCV, RDV and RPO booked per dollar of annual value, so the softer backlog metrics are a mix artefact if the expansions arrive and an early warning if they do not. The joint venture strategy (Syndicate 2479 in re-insurance, Aither in software development, TWG Global, Knox in IT consulting) allows Palantir to embed its software in new industries while sharing operational risk with domain experts, an asset-light expansion model that complements the FDE-intensive direct sales approach.

## Industry Context

### The Enterprise AI Platform Landscape: A Three-Front War

> [!question] 2026-04-27 → Addressed 2026-04-27
> **Prompt:** *Why are competitors unable to clone Palantir's technology especially its ontology and writeback functionalities. Is this due to patent protection? If so, whats the duration.*
>
> **Response:** Patent protection is the weakest layer of the moat — Palantir's foundational Foundry/Ontology architecture patents (filed circa 2010-2015) carry a 20-year statutory term and expire 2030-2035, but software patents have narrow claims that competitors routinely engineer around. The real replication barriers are structural: architectural inversion (top-down vs bottom-up build), MMDP atomic write-back across heterogeneous source systems, the customer-flywheel ontology library, security certifications (DoD IL6, FedRAMP High, Apollo air-gapped deployment), and FDE talent — none patent-dependent, all compound with every deployment. See §Industry Context → Why the Ontology Resists Replication for full analysis.

Palantir is fighting a competitive war on three distinct fronts, each with different dynamics and different competitive advantages:

**Front 1: The "Build Your Own" Threat (Databricks, Snowflake).** Databricks is the most credible threat to Palantir's commercial ambitions, and the competitive picture moved materially in mid-2026. Databricks reached a **run-rate above $7B (>80% YoY) by August 2026, up from $6.9B in June and $5.4B / +65% at the start of the year**, raised $5B at a **$190B valuation** in August (from $134B in December 2025) with its IPO pushed to 2027, and its AI product line hit a **$1.4B run-rate at June 2026 (~25% of total revenue, on track to be the majority within 2-3 years)**. At its June 2026 Data + AI Summit it stopped positioning as a data platform and reframed the lakehouse as an **"agentic enterprise control plane"**: a four-layer stack (live data: Lakebase / Lakehouse//RT / Lakeflow; **context: "Genie Ontology" + Unity Catalog**; execution: Agent Bricks / Genie One / Omnigent; runtime governance: Unity AI Gateway / Lakewatch) that deliberately mirrors Palantir's Foundry→Ontology→AIP→governance architecture. **Agent Bricks has built 100,000+ agents processing 1+ quadrillion tokens/year** (AstraZeneca, 7-Eleven, Fox, Block), and Databricks now sells Palantir's own thesis back to the market: *"the company with the best context layer will have a larger AI advantage than the company with the most data."* The single most important competitive update since the thesis was authored is that the semantic/context-layer gap bulls priced at "2-3 years" has narrowed to months: Genie Ontology is GA, branded, and adopted by marquee enterprises. What has not closed is the operational layer: Bain's summit review notes Databricks showed "no explicit write-back or operational action examples beyond abstract workflow triggering," and its agent "action" remains code-execution-in-a-sandbox with Unity Catalog access-downscoping, not governed atomic write-back to source ERPs with cross-object ACID guarantees. Lakebase (Postgres via Neon) persists agent state but has no awareness of business objects, relationships, or domain rules; the write-path/read-path architectural line from [[Research/2026-03-31 - Databricks Threat to Palantir]] holds, because governed transactional write-back is a distributed-systems problem that neither better models nor a shipped semantic layer solve. The Databricks-Palantir partnership (100+ joint customers within seven months) still signals a "best-of-both" market: Databricks' open data + semantics, Palantir's operational/action layer + certified deployment; Snowflake's native-AIP integration reinforces the same structure. Databricks closed the context gap and remains structurally behind on governed action and defense: the moat compressed at the simple/analytical end and held at the operational/regulated end.

**Front 2: The Ecosystem Play (Microsoft, AWS, Google).** Hyperscalers use their ubiquity to offer "good enough" analytics that come practically free with existing cloud contracts. Microsoft's Fabric IQ, announced November 2025, directly copies the Ontology concept; it reached general availability in June 2026 with the ontology item itself still in preview, and Oracle joined the class in September 2026 claiming to 'fully automate' enterprise ontologies. Wiring a Fabric IQ ontology entity to a Power Automate flow that validates business rules and writes back to Dynamics 365 is technically possible today, but it is a multi-product integration exercise, not a single-platform atomic operation. Every seam between products is a place where consistency guarantees break. Microsoft's distribution advantage (M365/Azure relationships across most enterprises) means even a "good enough" semantic layer could intercept Palantir's mid-market expansion. AWS and Google compete less directly: their AI offerings (Bedrock, Vertex) focus on model serving and inference rather than operational decision-making. Microsoft will not need to build a perfect Ontology replica. The key risk is that "good enough" satisfies 80% of use cases at a fraction of Palantir's cost.

**Front 3: The Defense/Government Moat (incumbent at scale, no longer the sole prime).** In classified, air-gapped, and sovereign environments, Palantir remains the incumbent of record. The company holds DoD Impact Level 6 provisional authorization (one of only six cloud providers), FedRAMP High baseline, CMMC Level 2 certification, and the ability to deploy in fully air-gapped environments through Apollo. The $10B Army Enterprise Agreement consolidates 75 existing contracts. Maven Smart System became an official Pentagon program of record in August 2026 ($2.3B five-year FY27 request, pending Congress, against a contract ceiling raised from $480M in 2024 to ~$1.3B through 2029), passed 100,000 users after Operation Epic Fury (from ~50,000 in January), is now available to every service, and runs under an unlimited service-wide licence in the Marine Corps from 1 October. TITAN, where Palantir is the first software company to serve as primary contractor on a major hardware program, converted from prototype to production in September 2026 ($127M to Palantir for eight systems, $65M to Anduril for the hardware). NATO adopted Maven in "one of the most expeditious" acquisitions in its history, Poland signed a ~$300M five-year national Maven contract in November 2026, and the UK MoD awarded £240.6M without competitive tender. These certifications and operational dependencies took 20+ years and hundreds of millions of dollars to build, and in classified environments switching providers is virtually impossible due to security certification requirements, training dependencies, and operational continuity needs. The shape of the next layer changed in 2026: the Army is procuring NGC2 as a modular stack with Anduril as data-layer lead (up to $1.8B over five years under its $20B ELA), Striveworks on the AI layer ($200M) and nine application vendors, none of them Palantir, which leaves Palantir as one of four builders of the common data baseline, so the incumbent's installed programmes deepen while new architecture is awarded to co-primes around it. The Maven model swap adds a smaller caveat: removing Claude after the Pentagon's Anthropic designation took about seven months against a six-month deadline ('not just plug and play'), which shows the platform outliving the model and also shows that model-agnosticism carries a real operational cost.

### Model Evolution and the Viability of Agentic Workloads (2024 → mid-2026)

Whether recent model evolution made agentic workloads viable, and whether that helps or hurts Palantir, resolves to the mental-models crux (Value-Layer-Monopoly §3, Automation-Lens §7): does cheap, capable intelligence make Palantir's curated context layer more necessary (infrastructure, moat-widening) or optional (application, moat-dissolving)? The mid-2026 evidence splits the answer by workload difficulty, and that split maps directly onto the bull/bear divide.

**What model evolution delivered by mid-2026 (viability up).** Reasoning-RL models (the o-series, the DeepSeek R1 lineage, extended-thinking Claude/Gemini) crossed the single-shot enterprise-usefulness threshold: leading agentic models now score **95%+ on function-calling reliability (IFBench)**, and evaluation itself migrated from academic benchmarks (MMLU) to agentic ones: **Terminal-Bench Hard, τ²-Bench (enterprise tool use), IFBench**. Inference cost fell **~67% per model generation**, and open-source models (Llama 4, Qwen, DeepSeek) reached rough frontier parity, making model selection **orthogonal to platform selection**. Workflows that were research demos in 2024 are production-deployable in 2026. This is unambiguously TAM-expansionary for a model-agnostic deployment layer: AIP routes any of GPT/Claude/Gemini/Llama/Nemotron, so cheaper and better models lower the cost of every agent deployed on Palantir and enlarge the set of automatable workflows. Frontier-lab insiders frame the agent moat itself as **"meticulously orchestrated context," not model weights** ([[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]): a direct validation of the Ontology-as-context-substrate thesis.

**What model evolution did not deliver (the reliability gap that preserves the premium).** Enterprise-grade agentic reliability remains the binding constraint, and it is not a model-capability problem that scale closes:

| Failure mode | mid-2026 datapoint | Implication |
|---|---|---|
| Lab-vs-production gap | ~37% drop from benchmark score to real deployment | Capability ≠ deployability |
| Consistency across runs | 60% single-run → **25% at 8-run consistency** | Non-determinism is fatal for mission-critical action |
| Cost variance | ~50x spread for equal accuracy | ROI needs governed routing, not raw model access |
| Multi-agent coordination | errors amplify ~10x; O(n²) coordination; 30-35% multi-step completion | Orchestration/governance is the value, not the agent |
| Code safety | 45% of AI-generated code carries vulnerabilities | Human-in-the-loop + audit are non-negotiable |

These are exactly the conditions under which the deterministic-tools + typed-objects + governed-write-back + causal-lineage substrate earns its premium: the model got smarter; the system around the model is still where production reliability comes from. Gartner's forecast that **40% of agentic-AI projects will be cancelled by 2027** is a demand signal for the grounding/governance layer, not against the category, and consistent with the bounded-disruption framing in [[Research/2026-04-14 - NOW - AI Disruption Risk - deep-dive]].

**The kill-switch has not fired (long context is a "trap").** The single most-watched falsification trigger (Automation-Lens §7) is whether context windows become large-and-cheap enough that curated ontologies become optional. Mid-2026 data cuts the other way: for enterprise synthesis, structured retrieval is **~67% more accurate, ~8x lower latency, and up to ~1,250x cheaper per query** than stuffing a 1M-token window, and enterprise agent queries consume **50,000-100,000 tokens on schema, lineage, and governance policy before the model reasons at all**. Bigger context does not replace a governed semantic layer; it raises the value of deciding what trustworthy, policy-compliant context to place in the window. The Ontology is that decision, made once and reused across agents. Databricks, Microsoft, ServiceNow, and Salesforce all converged on the identical "context is the moat" framing in 2026, which confirms the thesis mechanism even as it commoditizes the label.

**Where this leaves Palantir (the balanced read, held as hypothesis-to-test).** Model evolution is **net-positive for the hard end and net-negative for the simple end** of Palantir's market: the infrastructure-vs-application split running straight through the company:
- *Widening (infrastructure-like):* operational write-back, air-gapped/IL6/FedRAMP-certified deployment, multi-domain cross-system reasoning, decision-level audit. Better and cheaper models make these workloads more deployable while none of the model advances close the distributed-systems or certification gaps competitors face. Palantir's U.S. commercial **+148% (Q3 2026)** and the U.S. government floor sit here.
- *Contesting (application-like):* single-domain analytics, document-QA, and mid-market semantic modeling, where Databricks' Genie Ontology, Microsoft Fabric IQ, and vertical agents now offer "good enough" at lower cost.
- *The genuinely new threat vector is not Databricks but the frontier labs going direct*: Anthropic/OpenAI enterprise GTM, where better models make thinner integration layers viable and intercept first-time AI budgets (the live driver of the June 2026 sell-off's commoditization narrative, per [[Research/2026-06-29 - PLTR - June 2026 Sell-Off Through Mental Models - news]]). Karp's "tokenmaxxing" rebuttal, that labs burn tokens but "implementation is where the value is," and that "most of Anthropic's public projects run on Palantir" ([[Research/2026-06-11 - PLTR - Karp on Frontier Lab Discontent - news]]), is the bull rejoinder from a self-serving source, and the Q3 2026 call supplied one checkable instance and one counter-datapoint from the same document: Sankar said the AIG underwriting automation described on page 209 of Anthropic's S-1 runs in AIP and was implemented by Palantir, while an analyst read the same filing as showing about half of Anthropic's customers buying direct. Palantir's product answer is Sovereign AI (post-trained open-weight models inside the Ontology), which competes with the labs for the model budget as well as the integration budget.

Per the READING PROTOCOL, the falsifying datapoint to monitor is unchanged and **has not fired** at Q3 2026 (NDR 165%): a U.S.-commercial NRR break below ~120%, or a *named* mid-market displacement to Genie Ontology / Fabric IQ / a frontier-lab-direct deal. Genie Ontology's marquee logos (AstraZeneca, Block) are the closest yet: none is a disclosed Palantir loss, but they are the population from which the first falsifying datapoint would come. Full analysis: [[Research/2026-07-09 - PLTR - Model Evolution and Agentic Workload Viability Deep Dive]].

### Why the Ontology Resists Replication: Structural Moats vs. Patent Protection

Patent protection is the weakest layer of the moat. Palantir holds an extensive patent portfolio covering specific implementations of Foundry, Ontology, and AIP, but software patents have narrow claims that competitors routinely engineer around; the foundational architecture patents (filed circa 2010-2015) carry a 20-year statutory term and expire 2030-2035, by which time the structural barriers below will have compounded enough that legal protection is irrelevant to thesis-relevant horizons. The replication barriers are architectural and operational, not legal:

**1. Architectural inversion.** Palantir built top-down: operational decision-making first (intelligence, counter-terrorism, and fraud-detection workflows from 2003 onward), then the data infrastructure underneath. Competitors built bottom-up: Databricks started with Apache Spark (data engineering), Snowflake with cloud data warehouse (analytical reads), ServiceNow with ITSM workflows (procedural automation). Inverting the stack requires rebuilding foundational layers, not bolting capabilities on top. Databricks' Lakebase (Postgres for transactional state) and Unity Catalog (governance metadata) are credible bottom-up attempts but represent a 2-3 year product gap precisely because they add operational capabilities onto an analytical core rather than rebuilding from the operational layer outward.

**2. Multimodal Data Plane (MMDP) and atomic write-back.** An Ontology Action atomically updates objects, writes back to source systems of record (SAP, Oracle, custom ERPs), and logs the decision chain, with ACID guarantees across heterogeneous infrastructure. Each source system has different APIs, consistency models, and failure semantics; achieving atomic, governed write-back requires custom integrations with hundreds of source systems, a distributed rules engine that reconciles business logic across them, and two-phase commit-style coordination across systems that don't natively support it. Databricks' Lakebase gives agents a place to persist state, but it remains a Postgres instance with no semantic awareness of business objects or cross-system rules. The bridge from "fast transactional database" to "governed semantic action layer" is a decade of distributed-systems engineering rather than a patentable feature.

**3. Customer-data flywheel and ontology library.** 20+ years of FDE deployments in classified, manufacturing, healthcare, and financial-services environments produced an institutional library of pre-built object types and relationships: defense logistics ontologies, pharmaceutical supply chain ontologies, naval shipyard ontologies, fraud-detection ontologies. Competitors don't have these. Even if Microsoft Fabric IQ achieves technical parity with the Ontology architecture, it lacks the domain-specific semantic models that took thousands of FDE-years to build. This is the moat that widens with every customer deployment and is impossible to replicate via legal IP: domain knowledge embedded in production ontologies is trade secret, not patent.

**4. Security certifications and air-gapped deployment.** DoD Impact Level 6 provisional authorization (one of six cloud providers), FedRAMP High baseline, CMMC Level 2, and the Apollo deployment system enabling air-gapped execution with 3.5-minute average patch times. These certifications take 5-10 years and tens of millions of dollars to obtain; they are not patent-protected but are practically replication-proof on relevant timescales. Databricks holds none, Snowflake holds none, Microsoft has Azure Government but nothing comparable to Apollo's edge/classified deployment capability. A competitor starting the IL6 process today would not reach parity until 2032+.

**5. FDE talent and engineering culture.** The Forward Deployed Engineer model, full-stack engineers embedded in customer environments who build production systems and feed abstractions back to the platform, has been refined over two decades. The talent pool that can do this work is small, and Palantir has trained the largest cohort. Competitors hiring senior FDEs face non-competes, and inheriting individual engineers does not transfer the institutional patterns (project structuring, abstraction harvesting, ontology design heuristics) that make the model financially viable at $1M+ ACVs.

**Patent duration is not the binding constraint.** The relevant question is not when Palantir's 2010-2015 architecture patents expire, but whether the structural moats degrade faster than competitor execution closes the gap. The Databricks-Palantir partnership (100+ joint customers within seven months of announcement) and the Snowflake native AIP integration suggest the market is converging on a "best of both" model, open data layer + proprietary semantic/operational layer, which preserves Palantir's competitive positioning even as the build-your-own narrative loses steam. The moats to monitor are not legal but operational: erosion in NRR (165% as of Q3 2026), customer count growth versus Databricks (1,090 vs 20,000+), and any successful Microsoft Fabric IQ commercial wins at the mid-market tier.

### Value Chain Positioning

The enterprise AI value chain can be decomposed into four layers:

| Layer | Function | Key Players | Palantir's Position |
|-------|----------|-------------|---------------------|
| **Infrastructure** | Compute, storage, networking | NVIDIA, AWS, Azure, GCP | Consumer (runs on all); NVIDIA partnership for sovereign |
| **Data Platform** | Data storage, transformation, governance | Databricks, Snowflake, Microsoft Fabric | Sits atop all; Foundry integrates via MMDP |
| **Semantic/Intelligence** | Object modeling, AI reasoning, decision logic | **Palantir (Ontology + AIP)** | **Core competitive position** |
| **Workflow/Action** | Process automation, task management | ServiceNow, Salesforce | Complementary; Ontology feeds into workflow systems |

Palantir occupies the semantic/intelligence layer, the layer that translates raw data into business-meaningful context and enables AI-driven decisions that write back to operational systems. This is the highest-value layer because it is where data becomes actionable intelligence, and it is the layer with the fewest credible competitors. The key architectural moat is that Palantir built its platform from the top down (starting with operational decision-making and adding data infrastructure underneath), while every competitor is building from the bottom up (starting with data platforms and trying to add operational capabilities on top).

### Competitive Differentiation by Dimension

| Capability | Palantir | Databricks | Microsoft Fabric IQ | ServiceNow |
|-----------|----------|------------|---------------------|------------|
| Semantic object modeling | **Native (Ontology)** | **Genie Ontology + Unity Catalog (GA 2026)** | Fabric IQ GA June 2026; ontology item in preview (Aug 2026) | CMDB (hierarchical CIs) |
| Write-back to operational systems | **Full (Actions → ERP/SAP)** | Lakebase (Postgres, no semantic awareness) | Multi-product integration | RaptorDB (transactional ITSM) |
| AI agent orchestration | **AIP Agent Studio + Evals** | Agent Bricks + Omnigent (100k+ agents) | Copilot agents (early) | Now Assist + AI Agent Fabric |
| Classified/air-gapped deployment | **Apollo + Rubix (IL6, FedRAMP)** | None | Azure Gov (limited) | Cloud-only (excluded) |
| Scale (objects/entities) | **Tens of billions per type** | Petabytes of data (different metric) | Large (unclear semantic scale) | 1-7M CIs (degrades >2.3M) |
| Customer base | 1,090 (Q3 2026) | 20,000+ | Millions (M365) | 8,200+ (85% of Fortune 500) |
| Go-to-market model | Bootcamps + FDEs | Self-service + partners | Bundled with M365/Azure | Multi-year roadmaps + partners |
| Token efficiency for LLMs | **High (typed objects, named links)** | Moderate (tabular, schema-on-read) | Unknown | Low (GlideRecord → SELECT *) |

### Key Market Dynamics

The enterprise AI market is evolving toward **multi-vendor strategies** rather than single-platform dominance. Organizations are adopting Palantir for core intelligence work (complex, cross-domain, regulated), Databricks or Snowflake for general analytics and data engineering, ServiceNow for workflow automation and IT operations, and Microsoft for productivity and collaboration. This fragmentation benefits Palantir's positioning as the semantic/intelligence layer that connects all other platforms, but it also limits Palantir's ability to capture the full enterprise AI wallet. The partnership approach (Databricks 100+ joint customers, Snowflake native integration, NVIDIA sovereign AI architecture) reflects a strategic acceptance of this market structure: Palantir wins by being the indispensable layer, not by replacing everything else.

The governance dimension is becoming increasingly decisive. As AI regulation fragments (the 10-year federal moratorium on state AI laws was stripped by a 99-1 Senate vote in July 2025, leaving a patchwork of state rules), enterprises need platforms with built-in compliance tooling. Palantir's "causal lineage", the ability to trace every AI agent action back to specific data, logic, and governance rules, was originally designed for classified defense environments but is becoming a commercial differentiator as state-level AI laws proliferate. Competitors without built-in compliance architecture face rising friction costs that widen Palantir's moat incrementally with each new regulation.

## Key Metrics

**9 December review.** [PLTR price history](https://finance.yahoo.com/quote/PLTR/history/): USD 184.42 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/PLTR/financials/), twelve months to 2026-09-30: operating revenue USD 7.29bn, operating income USD 3.33bn (45.6% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/PLTR/cash-flow/) was USD 4.05bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$486B | 2026-12-02 refresh; ~13% below the $207.52 ATH after the June 2026 drawdown and Q2 rebound; volatile |
| Share Price | $210.73 | 2026-12-02 refresh; up from $154.04 at the prior pass and ~70% above the $106 June 2026 low; highly volatile |
| EV/Revenue (trailing) | ~56x | As of 2026-12-02: EV ≈ $406B (table market cap less $10.4B cash and Treasuries, no debt) on TTM revenue $7.29B (Q4 2025–Q3 2026) |
| EV/Revenue (forward) | ~47.5x | As of 2026-12-02: EV ≈ $406B on FY2026 guide midpoint $8.532B; ~49x on market cap, the basis used in the body |
| Revenue Growth | +56.2% YoY | Q2 2026 actual +93% YoY to $1.935B; FY26 guide raised to $8.150–$8.158B (+82%) |
| Gross Margin | ~84.7% | Q2 2026 (gross profit $1.639B / rev $1.935B) |
| GAAP Operating Margin | 47% | Q2 2026 ($912M income from ops) |
| Adj. Operating Margin | 62% | Q2 2026 ($1.194B adj income from ops) |
| FCF Yield (trailing) | ~0.8% | FY2025 FCF >$2.2B / market cap |
| FCF Yield (forward) | ~1.1-1.2% | FY2026 FCF guide $4.025B / market cap |
| Q4 2025 Revenue | $1.41B | +70% YoY; beat high-end guidance by 900+ bps |
| Q3 2026 Revenue (actual) | $2.313B | +96% YoY / +20% QoQ (IR Ex. 99.1, 2026-11-02); Q2 was $1.935B (+93%), Q1 $1.63B (+85%); Q4 guide $2.649–$2.653B |
| FY2026 Revenue Guidance | $8.530–$8.534B | +91% YoY (raised at Q3 from $8.150–$8.158B / +82%; third raise from the initial +61%) |
| FY2026 U.S. Commercial Guide | >$3.559B (≥143% YoY) | Raised at Q3 (prior >$3.424B / ≥134%) |
| FY2026 Adj. FCF Guidance | $4.8–$5.0B | Raised at Q3 (prior $4.5–$4.7B); Q3 adj. FCF $1.216B (53% margin) |
| Rule of 40 | 158% | Q3 2026 (rev growth + adj op margin); 13th consecutive expanding print |
| Customer Count | 1,090 | Q3 2026: +20% YoY / +4% QoQ (Q2: 1,049, +24%); U.S. commercial 686 (+29% YoY) |
| U.S. Commercial RDV | $6.517B | Q3 2026: +79% YoY / +4% QoQ; Q2 was $6.238B (+124% / +27%) |
| Q3 2026 TCV | $2.918B | +6% YoY (Q2 $3.373B, +49%); U.S. commercial TCV $1.463B, +11% (Q2 $2.132B, +153%); RPO $4.9B flat QoQ; total RDV $13.4B, +2% QoQ; several eight-figure deals at shorter duration |
| Net Revenue Retention | 165% | Q3 2026 net dollar retention, +800bps QoQ (Q2 157%, Q1 150%) |
| Bootcamp Conversion | ~75% | 5-day cycle; $1M+ average deal size |
| Top 20 Customer Avg Rev | $146M | Q3 2026 TTM, +76% YoY; concentration risk (~40% of TTM revenue) |
| Forward PEG | ~0.8-1.8 | August 2026 pass, not recomputed; vs SNOW at 3.3x |
| Analyst Consensus | Moderate Buy | Average target ~$212.50 after Q3 (2026-11-02, 21 of 32 Buy or higher) [1×: Stocktwits]; range $80 (Jefferies) to $265 (Citi) |
| Insider Selling Pace | ~$6M/day | Early-2026 measurement; Rule 10b5-1 plans; Karp filed to sell 675,000 shares (~$99.7M) on 2026-11-20; persistent technical supply |

## Management and culture

Hypothesis: inert on [[Lens - Management and Culture]]: Gate 1 passes (enterprise-AI/defense is a high-frequency optionality feed), Gate 2 fails: the capture premium is already in the tape at ~49x forward revenue / ~$416B (2026-12-02; Wolfe Neutral “already reflects”). Org independently Weak-fit, not consensus Strong. [MC-2] 2026 DEF 14A (filed 2026-04-24): Class F Founder Voting Trust (Karp/Cohen/Thiel) calibrates to 49.999999% of votes (~1,259.5 votes/share = 27.7% on Proposal 1). No 2025 cash bonuses and no ROIC/EPS/product-volume metrics; Karp SCT $8.62M ($0 equity grant; $7.52M other); Glazer/Taylor each $21.17M time-vesting RSUs plus SARs struck at $150, exercisable 2033: stock-price, not product. Form 4s 2025–26 are 10b5-1/tax-withhold sales (Karp/Cohen 2026-02-20 and 2026-05-20; Sankar 2026-08-06 $5.45M; Karp notice for 675,000 shares, ~$99.7M, and Sankar ~$12.4M on 2026-11-20 into the post-Q3 slide); no clustered open-market buys. [MC-5] 4,429 FTEs YE2025 (+12.5% vs 3,936 YE2024) against FY2025 revenue +56% to $4.5B and Q1 2026 annualized revenue/employee $1.5M (Karp letter 2026-05-04); Q3 GAAP op margin 47%/adj 62%, with adjusted expense up 53% YoY on technical hiring and Karp saying the company lacks the bandwidth to staff Sovereign AI demand. Echo/Delta/Dev overlapping roles read as matrix assignment under the [MC-7] ~5,000 ceiling, but the seven-figure FDE constraint and alumni flow to Anthropic/OpenAI/Anduril (KORE1 2026-06) leave the waterfall-pyramid risk live. No dated internal written-memo handbook. Anti-signals: cult-of-founder and political-mission as a possible control substitute; halo is maximal. [MC-6]/[G-10]: a high-quality org does not beat new-venture destruction once the premium is priced. Swing variable: a de-rate that re-prices the pipeline at ≤0 (June 2026 ~33x round-tripped) would reopen Gate 2.

## Bull Case

At $184.42 on 8 December, the prior $416B equity at $180.55 scales to ~$425B on unchanged shares. Netting ~$10.4B cash puts EV at ~49× the $8.532B FY26 guide midpoint. Even at a hypothetical 30% sustainable FCF margin, unchanged enterprise value implies ~162× that year’s FCF: extraordinary duration is already capitalised.

- **AI adoption is still early innings**: AIP bootcamp flywheel accelerates into 2027+ as the ~75% conversion rate compounds against a growing pipeline; $6.517B U.S. commercial RDV (+79% YoY, Q3 2026), $6.1B of U.S. commercial TCV closed over the trailing twelve months (+62%) and NDR at 165% provide multi-year visibility, and if the short initial Sovereign AI contracts expand as the Q3 conversions did (a ~$3M pilot to $29M ACV in a quarter), Q3's +6% TCV is the trough of a mix shift and bookings re-accelerate from Q4
- **Sovereign AI becomes standard for NATO nations**: The NVIDIA partnership (Blackwell Ultra + Rubix + Apollo + AIP) opens a massive government TAM currently dominated by legacy defense IT that cannot deploy AI in classified environments, and Poland's ~$300M five-year national Maven contract (November 2026, customer-held servers and encryption keys, no Palantir access) is the first template showing a front-line European buyer can meet its sovereignty objection contractually and still buy Palantir
- **U.S. commercial sustains 100%+ growth**: +148% in Q3 2026 with the FY2026 guide at ≥143%; Ontology becomes the de facto enterprise AI deployment architecture; customer base grows from 1,090 toward 2,000+ as AI FDE and OSDK lower the adoption threshold
- **Defense revenue floor provides downside protection**: $10B Army EA + Maven program of record ($2.3B five-year FY27 request) + $448M ShipOS + TITAN production + NATO + UK MoD create an annuity-like base now running ~$3.8B annualised (Q3 U.S. government: $953M, +96% YoY) that pure-play commercial AI companies lack
- **DOGE reshuffles defense IT spending in Palantir's favor**: Budget scrutiny eliminates legacy contractors; Palantir's demonstrated ROI metrics (160 hrs → 10 min at Electric Boat; nine legacy ammunition systems consolidated into one under a $48.1M Army award) win the cost-benefit comparison against services-heavy incumbents
- **Warp Speed and ShipOS create a new "Industrial OS" category**: Manufacturing MES + supply chain + naval production worth tens of billions in TAM; early wins with L3Harris, GE Aerospace, Boeing, Lear validate the category
- **Growth-adjusted valuation is defensible while growth holds**: Forward PEG of ~0.8-1.8 at the August 2026 pass against Snowflake at 3.3x; ~49x forward revenue buys +91% growth and a 62% adjusted operating margin where Snowflake (~16x) and Datadog (~13x) offer a fraction of either, and any re-acceleration in commercial bookings would compress the ratio further
- **Complementary positioning with ServiceNow expands addressable market**: Market re-rates from "competitive" to "complementary" framing, benefiting both companies
- **Price target range**: Average target ~$212.50 after the Q3 print (21 of 32 analysts Buy or higher), ~18% above the $180.55 tape; post-Q3 raises: Citi $265 (from $250), Piper Sandler $235, Goldman Sachs $235, Morgan Stanley $233 (from $205); the bear end is RBC at $130 (Underperform, raised from $90) and Jefferies at $80

## Bear Case

Large contract ceilings and adjusted cash flow do not automatically establish recurring cash per diluted share. Our portfolio holds Anthropic, an adjacent provider with incentives to push closer to the customer workflow, while PLTR was removed from live holdings on 5 December; a high-conviction research rating is not a current position.

- **Extreme valuation requires near-perfect execution**: at $180.55 (2026-12-02) trailing P/E is ~126x and the stock trades at ~56x trailing and ~49x forward revenue against Snowflake at ~16x and Datadog at ~13x forward, leaving little room for growth deceleration, margin compression, or guidance misses; any quarter of sub-50% revenue growth likely triggers severe multiple compression, and the Q4 guide's ~15% sequential pace (20% a year earlier) was enough to cost 6% overnight
- **Bookings decelerated underneath the Q3 revenue beat**: TCV grew 6% YoY (Q2: +49%), U.S. commercial TCV 11% (Q2: +153%), U.S. commercial RDV 4% QoQ (Q2: +27%), total RDV 2% QoQ and RPO was flat, the first quarter in which the forward indicators and the revenue line diverged; management's explanation (eight-figure Sovereign AI deals signed short, to expand later) is plausible and unproven, shorter contracts mean less visibility and more frequent renewal risk whichever way it resolves, and because NDR and revenue growth lag bookings by several quarters, our own Conviction Triggers (keyed to U.S. commercial revenue ≥100% and RDV merely growing) would not register a slowdown until well after the tape has priced it
- **2026 proved three times that the multiple, not the business, is the position**: a Q1 beat-and-raise (+85% revenue) produced the worst month on record in June (~−46% from the high to $106); the post-Q2 rebound rebuilt the same exposure at ~49x forward; a Q3 beat-and-raise (+96%) then lost ~26% from the October high by late November. Of the three structural narratives that crystallised in June, the US defense CR freeze was refuted by the numbers, European sovereignty hardened into dated decisions (France→ChapsVision; UK NHS exit set for 2029; blocked £50M Met Police deal; five Swiss army rejections; a Dutch target of a European alternative by 2028), and the AI-agent / usage-based commoditisation story (Anthropic winning first-time enterprise deals; Burry puts, reported as still held in late November) acquired capital and distribution without yet producing a named loss. See [[Research/2026-06-29 - PLTR - June 2026 Sell-Off Through Mental Models - news]]
- **Insider selling creates persistent downward pressure**: ~$6M/day at the early-2026 measurement, and no pause into weakness: Karp filed to sell 675,000 shares (~$99.7M) and Sankar ~$12.4M on 20 November with the stock ~25% off its high, against no insider open-market purchase in six quarters; scheduled or not, the supply amplifies any fundamental wobble
- **Customer concentration risk is acute**: Top-20 customers generate ~40% of TTM revenue ($146M average each, Q3 2026, +76% YoY); a single loss in this tier would not only impact financials but erode the "N of 1" narrative
- **LLM commoditization narrows the Ontology moat over time**: Open-source models at 90%+ of frontier performance + "good enough" semantic layers (Databricks Genie Ontology GA; Fabric IQ GA with its ontology item in preview; Oracle claiming automated ontologies) could satisfy 80% of commercial use cases at a fraction of Palantir's cost, while Anthropic's $1.5B services JV and OpenAI's $4B DeployCo copy the FDE model with lab capital, limiting TAM to the complex/regulated/defense niche
- **International commercial ceiling may be structural**: $184M in Q3 2026 grew 21% YoY but 1% sequentially and is 8% of revenue; the bootcamp model and defense-adjacent brand carry material friction outside the U.S., and the European public-sector record (NHS managed exit, Swiss and Franco-German rejections, 16 NHS trusts not using FDP) is the reference customers' procurement teams will read
- **SBC dilution erodes per-share value**: stock-based compensation was $684M in FY2025 (~15% of revenue, per the cash-flow statement) and $786M in the first nine months of 2026 (~13% of $5.88B), with the diluted share count flat YoY at 2.57B, so the ratio argument is fading; the absolute expense is climbing again (Q3 $319M, +85% YoY) and still separates a 47% GAAP from a 62% adjusted operating margin
- **1,090 customers vs. 20,000+ for Databricks**: Distribution ceiling imposed by FDE model may be structural rather than temporary; customer growth slowed to +20% YoY in Q3, and the long tail of enterprise AI spend may never be addressable at Palantir's price point
- **Price risk**: the post-Q3 low (~$154, late November) sits ~15% under the $180.55 tape and the June low ($106) ~41% under it; the stock has now lost ~46% in a month without a fundamental break and ~26% in seven weeks on a beat-and-raise, and the live risk is a rerun from a base where, unlike June, one operating indicator (bookings) has softened

## Catalysts

The ≥100% US commercial growth leg and the $8B guide/130% Rule-of-40 sizing thresholds are cleared on Q3 figures, but the latter is permission, not a trade. US commercial remaining deal value reached $6.517B versus $6.238B in Q2 (+4.5%); this and the 148% growth clear both quantitative reaffirmation legs, with no named marquee displacement identified in the reviewed sources; no competing transactional rollout paired with <60% growth or qualifying contract cut was established.

- **Q4 2026 earnings** (expected 2027-02-01): guide is revenue of $2.649–$2.653B (+88% YoY, ~15% QoQ) and adjusted operating income of $1.640–$1.644B. The tests, in order of weight: U.S. commercial TCV and RDV QoQ after Q3's +11% YoY / +4% QoQ, and whether Sovereign AI contract duration lengthens; the first FY2027 guide, which is where the base-rate fade either appears or is deferred a year; and whether a fourth beat-and-raise holds the tape. Q3 context (reported 2026-11-02): $2.313B against the $2.160–$2.164B guide, U.S. commercial +148%, FY26 guide to $8.530–$8.534B, then −6% the next morning and ~$154 by late November; Q2 held the tape (+37% from mid-July to mid-August), Q1 and Q3 did not
- **Allied sovereign deployments after Poland**: the ~$300M five-year national Maven contract (signed 27 November 2026, customer-held servers and keys) is the first front-line NATO national rollout on the sovereign pattern the NVIDIA Sovereign AI OS architecture and the Nebius infrastructure partnership were built for; further eastern-flank or Five Eyes awards on the same terms would price the template, while the Dutch 2028 European-alternative target and the Franco-German software plan are the counter-catalysts
- **ShipOS expansion beyond initial $448M**: Success at General Dynamics Electric Boat creates a playbook for the broader maritime industrial base and defense prime contractors
- **Warp Speed adoption by additional industrial enterprises**: Manufacturing MES deployments at GE Aerospace, Boeing, Lear expanding into broader industrial categories
- **AI FDE lowering the adoption threshold**: in use by Q3 2026 (service members building read-write integrations unassisted on DORA, the disconnected-edge Maven device), but customer growth slowed to +20% YoY; a re-acceleration in logo count is the evidence that it addresses the distribution ceiling
- **FY2026 U.S. commercial revenue exceeding the $3.559B guide** (≥143% YoY): implies Q4 U.S. commercial of at least ~$1.21B [est.], a fifth consecutive quarter above +130%; continued acceleration would force the market to price sustained hypergrowth rather than deceleration
- **International commercial inflection**: Q3 2026 was $184M (+21% YoY, +1% QoQ); a quarter above ~$200M with double-digit sequential growth would address the most significant growth concern, and the UK tender to replace Palantir in the NHS by 2029 (DHSC to invite British bidders 'soon') is the negative marker on the same axis
- **S&P 500 weight increase**: Continued market cap growth drives passive index buying
- **FY27 appropriations and NGC2 on-ramps**: Maven's $2.3B five-year request and the $1.5T Pentagon budget are pending Congress, and the Army's NGC2 CSO on-ramp will show whether Palantir wins named dollars on the new architecture or remains a baseline tenant; legacy contractor displacement flowing to AI-native platforms remains the direction of travel

## Risks

1. **Valuation risk**: Extreme multiples require sustained hyper-growth; any quarter of sub-50% revenue growth triggers disproportionate drawdown. June 2026's ~46% drawdown, its round-trip to ~$209 by October, and the ~26% slide to ~$154 after a Q3 beat-and-raise show the dynamic runs in both directions and no longer needs a miss to start; the rate backdrop (a Fed increase in mid-September and a meeting on 8–9 December, per vault macro research) adds a duration headwind to a ~49x forward-revenue multiple.
2. **Insider selling**: ~$6M/day selling pace at the early-2026 measurement despite record fundamentals, continued into the November slide (Karp ~$99.7M and Sankar ~$12.4M of notices on 20 November), creates persistent technical headwind and raises questions about management's private valuation assessment
3. **Customer concentration**: Top-20 customers at $146M average TTM each (~40% of TTM revenue, Q3 2026); a single loss materially impacts guidance and narrative
4. **LLM commoditization / "good enough" threat**: Databricks' Genie Ontology + Agent Bricks, Microsoft Fabric IQ, Oracle's AI Data Platform, the labs' funded deployment arms (Anthropic JV, OpenAI DeployCo) and open-source agent frameworks could commoditize the simpler commercial end of Palantir's market by 2028; no named displacement at December 2026
5. **Geopolitical/reputational risk**: IDF contracts and NHS controversy create brand liability in European commercial markets; "defense-adjacent" positioning limits TAM in ESG-sensitive sectors; the Poland contract (November 2026) shows the sovereignty objection can be met contractually where threat proximity is high, which narrows the risk to civilian and neutral-state buyers without removing it
    - *2026-10-20 sovereignty friction is partly specification, not only brand* ([[Research/2026-10-19 - PLTR - Swiss Army Rejected Palantir Five Times Data Sovereignty - news]]): the Republik/WAV investigation (15 Oct, relayed by swissinfo on 19 Oct) found the Swiss army and Armasuisse considered Palantir five times between 2020 and 2026 and rejected it each time, with data control at least part of the reason in three cases; the 2022 army test was cancelled because the offer could not run solely on army-owned servers, a dated customer-side caveat to the Apollo/Rubix 'any environment, air-gapped' claim in §Product Architecture (it may reflect the 2022 configuration or licence package, and Palantir disputes it), while army insiders named closed source code and on-site FDE access to critical data as the two 'no-gos', so the FDE model credited for bootcamp conversion (Insight #4) doubles as a sovereignty-acceptance cost in European government. A Greens' 'Lex Palantir' initiative (up to five years' prison for buying foreign closed-source AI profiling software) goes to the National Council Legal Affairs Committee, opposition-sponsored with unknown odds. Switzerland was never a customer, so no ACV is lost, and the €1.44bn FTM European total is multi-year contract value (≈$1.6bn [est.]), not annual revenue. The Denmark 'no further military-software talks' line is relayed second-hand (Republik citing Altinget) and is unconfirmed; it does not count as a second allied rejection for MEDIUM (d) until a primary source confirms it.
6. **SBC dilution**: $684M in FY2025 (~15% of revenue) and ~13% of revenue in the first nine months of 2026 as growth outran grants, though Q3's $319M was up 85% YoY; GAAP operating margin of 47% vs adjusted 62% (Q3 2026) reflects the remaining economic dilution
7. **International commercial stagnation**: the −10% YoY of early 2025 has turned into +21% YoY (Q3 2026, $184M), but +1% sequentially against +29% for U.S. commercial points to structural friction and not temporary headwinds
8. **DOGE/federal budget risk**: the 2026 revenue gap the market feared never appeared (U.S. government +96% in Q3); the residual risks are FY27 appropriations (the $1.5T request and Maven's $2.3B five-year line are pending Congress), unlimited-licence structures that decouple usage from spend, and share-of-stack on new architecture (NGC2)
9. **FDE model scalability**: 1,090 customers vs. 20,000+ peers, with logo growth slowing to +20% YoY; AI FDE and OSDK are designed to address this but remain unproven at scale
10. **Macro/tariff risk**: Broad market sell-off driven by trade war escalation compresses all growth multiples regardless of company-specific fundamentals
- **NHS FDP managed exit dated 2029 (added 2026-11-17):** DHSC will extend the Federated Data Platform two years rather than use the Feb 2027 break clause, and a health minister told MPs Palantir's role ends in 2029 (March 2029 per a Lib Dem MP) for policy reasons: over-dependence on one supplier, public trust, building UK suppliers [1×: Guardian]. Replacement is framed as several British firms, a portable multi-vendor template. Short-run switching costs are confirmed; the long-run test is whether Ontology lock-in can be engineered out over a two-year runway. Scale is small (inside a ~$180M International Government line); transmission is narrative and multiple ([[Research/2026-11-16 - PLTR - Ministers to End NHS FDP Contract in 2029 After Two-Year Extension - news]]).
- **Bookings and contract-duration risk:** Q3 2026 TCV grew 6% YoY and U.S. commercial TCV 11% while RPO was flat and U.S. commercial RDV grew 4% sequentially, on eight-figure Sovereign AI deals signed shorter than usual; if the promised expansions do not arrive, the slowdown reaches recognised revenue during 2027 from a ~49x multiple, and the existing Conviction Triggers, which measure revenue growth and NDR, would lag it ([[Research/2026-11-15 - PLTR - Stress Test]]).

## Conviction Triggers

> Formalized 2026-08-12 from the bull vs bear debate ([[Research/2026-08-12 - PLTR - Bull vs Bear Debate Synthesis]]) + Q2 2026 IR verification ([[Research/2026-08-12 - PLTR - Q2 2026 Earnings IR Verification]]). These are decision rules, not automatic status flips; user runs `/status`.

- **→ HOLD HIGH (or reaffirm) if**: Next reported quarter shows U.S. commercial revenue growth still ≥100% YoY **and** U.S. commercial RDV still growing QoQ **and** no named marquee mid-market displacement to Databricks Genie Ontology / Microsoft Fabric IQ / frontier-lab DeployCo (Anthropic JV / OpenAI DeployCo). Q2 2026 already clears the growth leg (US commercial +149% YoY to $764M; US commercial RDV $6.238B, +124% YoY / +27% QoQ per IR Ex. 99.1).

- **→ HIGH sizing ok (Live Portfolio sleeve not cut) if**: Conviction Triggers section stays current **and** FY2026 revenue guide holds ≥$8.0B after any subsequent print **and** Rule of 40 stays ≥130%. (Q2: Rule of 40 = 155%; FY26 rev guide $8.150–$8.158B.)

- **→ MEDIUM if**: (a) One quarter of U.S. commercial NRR/NDR breaking below ~120–130%, **or** (b) a *named* mid-market / marquee commercial loss to Genie Ontology / Fabric IQ / lab-direct DeployCo, **or** (c) FY revenue growth guide cut to ≤50% YoY while forward EV/Revenue stays >25x, **or** (d) NHS Feb-2027 break-clause executes *and* a second allied-government sovereignty rejection lands in the same two quarters (contagion, not one-off).

- **→ MEDIUM (process/sizing path — even if ops hold) if**: User elects to treat the name as quality-but-priced after a beat-and-raise still fails to hold the tape for a second consecutive earnings print (June 2026 pattern repeating on Q2 or Q3), absent a stated variant perception on moat *duration/width* beyond “falsifiers haven’t fired.”

- **→ LOW if**: Competitor ships **governed cross-object transactional write-back to source ERPs** with decision-level audit that closes the Bain-noted gap, **and** U.S. commercial growth decelerates below 60% YoY in the same half — hard-end moat and commercial engine both cracking together.

- **→ CLOSE / exit review if**: Army Enterprise Agreement or Maven program-of-record ceilings are materially cut without offsetting awards, **or** a top-20 logo loss (~42% revenue concentration) is disclosed, **or** sustained sub-40% revenue growth for two consecutive quarters (base-rate fade wins Outstanding Q#1).

## Mental Models
- **Models applied**: [[Generalist - Overview]] (always) · [[Lens - Automation & AI Readiness]] (PLTR is the archetypal context/ontology vendor) · [[Lens - Value Layer Monopoly]] (thesis rests on owning the semantic/intelligence layer) · [[Lens - Management and Culture]] (optionality-capture premium; Gate 2 fails). [[Industry - Semiconductors]] deliberately not applied: enterprise software/defense, no fab or hardware-process exposure.
- **Triggers that fired** (each a hypothesis to test against this note's own evidence, not a verdict):
	- *Value Layer Monopoly §3 · AI-era overlay — infrastructure vs application*: the crux. Is the Ontology a toll-collected **infrastructure** layer AI-enabled challengers must rent (moat widening), or a sophisticated **application** layer cheap intelligence now lets smaller teams assemble (moat dissolving)? Hypothesis: defense / air-gapped / certified deployment behaves as infrastructure (widening); the commercial ontology behaves as application (contestable); the split maps almost 1:1 onto the bull vs bear case.
	- *Automation & AI Readiness §7 · context-window down-weight*: the live kill-switch. If frontier context windows get large + cheap enough that curated ontologies become optional for ~80% of commercial use cases, the Lens B/C **commercial** moat compresses while the organizational / defense leg persists. Outstanding Q#5 restated as a falsification trigger: monitor model-context economics directly.
	- *Automation & AI Readiness §2 · the moat is two moats, not one*: defense context (IL6 / FedRAMP, 20-yr ontology library, FDE patterns) passes the "what can't be bought with the same model + same money" test and is genuinely un-rentable; commercial context is more replicable (Fabric IQ "good enough"). Moat durability should not be scored as a single number.
	- *Value Layer Monopoly §2 · layer-renter disqualifier*: sharpest structural test: PLTR runs on AWS / Azure / GCP / Snowflake / Databricks / NVIDIA. Does it pay rent to the compute layer below and sit hostage to its pricing? 84% gross margin says not squeezed today, but this is the disqualifier to monitor, not to assume away.
	- *Generalist · data network effect vs scale economy*: is the "ontology-library flywheel" a genuine **data network effect** (cross-customer learning compounds) or a bespoke per-customer **scale economy** mislabeled as one? If ontologies are siloed per client, the moat is switching-cost (durable, non-compounding), not network-effect (compounding), which materially changes the terminal-value math.
	- *Generalist · base rates / outside view (run adversarially)*: top-decile-or-rarer of software firms sustain >20% revenue CAGR for a decade off a $4.5B+ base; the FY2026 guide is +82% (raised twice from +61%). The base-rate fade (toward 30–40% by FY27–28) is the thing the bull case must beat, not ignore; PLTR earns its multiple only as a justified outlier.
	- *Generalist · mean-reversion vs trend-continuation*: the business can compound (trend) while the multiple mean-reverts, which is the "negative return even with strong execution" risk in Outstanding Q#1. Test which object is actually reverting: the fundamentals, or the ~49x forward-revenue multiple (June's compression to ~33x round-tripped by mid-August).
	- *Generalist · reflexivity in high-growth equities*: SBC ≈ 35% of FY2025 revenue (~14% TTM as growth outran grants) + ~$6M/day insider selling means the talent / comp engine is partly reflexively dependent on an elevated share price; a deep, sustained drawdown could impair the FDE / JV expansion model, a feedback loop a static DCF misses.
	- *Value Layer Monopoly §2 · political / geopolitical ceiling*: the binding constraint on the most dominant, strategically-salient layers is political, not economic; PLTR's defense / surveillance salience (IDF, NHS, ICE) is a tailwind under the current administration and a two-sided risk on a political turn.
	- *Generalist (Expectations Investing) · isolate the single mispriced variable*: the re-rating hinges on U.S. commercial RDV conversion + NRR holding ≥~130%, not on defense (the floor, not the swing). Reverse-DCF endgame: today's ~$400B market cap needs ~$40–45B revenue / ~$15B+ FCF by ~2035; plausible only if commercial hypergrowth persists well past the base-rate fade.
	- *2026-06 real-world test (the sell-off)*: the June de-rate fired the **mean-reversion** (business +85% in Q1 vs the multiple −46% off ATH), **political-ceiling** (France→ChapsVision; UK NHS break-clause), and **crowding-already-priced** (Wolfe resumes *Neutral*: "valuation already reflects the outlook") triggers; the **application-layer / context-window** crux is now being priced via the Anthropic / usage-based commoditization narrative, though unproven in the numbers. The *US-commercial* falsifying datapoint did **not** fire (US commercial accelerated to +104%, guide raised +120%); the bear is running through the political + valuation channels, not (yet) the moat-commoditization channel. Per [[Research/2026-06-29 - PLTR - June 2026 Sell-Off Through Mental Models - news]].
	- *Management & Culture [MC-1] · optionality gates*: Gate 1 passes (enterprise-AI/defense feed); Gate 2 fails: capture premium already explicit at ~49x forward revenue / ~$400B, so the lens is inert as an edge.
	- *Management & Culture [MC-2] · incentive duration / founder control*: Class F Founder Voting Trust locks Karp/Cohen/Thiel at 49.999999% of votes (DEF 14A 2026-04-24); 2025 NEO pay has no ROIC/EPS/product-volume metrics and 2025–26 Form 4s are 10b5-1 sales, not clustered open-market buys.
	- *Management & Culture [MC-5] · learning-rate / operating-margin threshold*: 4,429 FTEs YE2025 vs FY2025 revenue +56%; Q1 2026 annualized revenue/employee $1.5M and Q2 GAAP op margin 47% are the operating-leverage evidence, not the FDE-as-elite-talent reputation.
	- *Management & Culture [MC-7] · product vs matrix*: Echo/Delta/Dev overlapping project roles sit at the matrix pole and still under ~5,000 headcount; seven-figure FDE constraint + PS still ~18–20% + alumni leak to labs leave the waterfall-pyramid anti-signal unretired.
	- *Generalist [G-12] · cohort economics (acquisition vs expansion)*: fired on the Q3 2026 print, which separated the two forces the aggregate blends: expansion accelerated (NDR 165%, top-20 average TTM revenue +76% to $146M) while acquisition and forward bookings slowed (customers +20% YoY from +24%, TCV +6%, U.S. commercial TCV +11%, RPO flat QoQ) on shorter Sovereign AI contracts. Hypothesis: growth is now carried by a deepening installed base, which lengthens the lag between a bookings slowdown and a revenue slowdown and makes the revenue-based Conviction Triggers lagging indicators; test on Q4 U.S. commercial TCV and RDV QoQ ([[Research/2026-11-15 - PLTR - Stress Test]]).
- **Disconfirming check**: All three files converge bullish: Generalist's software-monopoly / pricing-power profile, Automation Lens B/C strong-fit, and a clean Value-Layer identification, and per the READING PROTOCOL that very agreement is the cue to hunt hardest, not to commit. Management & Culture does not join that bullish cluster: Gate 2 is already closed at ~49x forward revenue, so even a high-quality org is quality-but-priced; [MC-6] entropy plus [G-10] new-venture-destruction remain the base rate the Weak org claim must still beat if a future de-rate reopens the gate. (1) **Single falsifying datapoint**: one quarter of U.S. commercial NRR breaking below ~120%, *or* a marquee mid-market displacement to Microsoft Fabric IQ / Databricks "good enough": either confirms the application-layer (moat-dissolving) read over the infrastructure read. *(2026-06 update: this datapoint has NOT fired: Q1 2026 US commercial accelerated to +104%, guide raised to +120%. The June sell-off ran through the political-ceiling + multiple-reversion channels instead; the moat-commoditization channel remains narrative, not data; keep watching NRR and any named enterprise loss to Anthropic / usage-based players.)* (2) **Base rate to beat**: sustaining >20% revenue CAGR for a decade off a $4.5B+ base is a top-decile-or-rarer outcome; ~$400B implies that *and* no net multiple compression; outlier status must be earned, not assumed. (3) **Crowding trap**: "context is the moat" is now consensus and richly priced at ~49x forward revenue; the Automation Lens's own warning is that the edge is gone where already priced; even a correct moat read is not alpha unless the variant perception is that the moat's **duration / width** (sovereign-AI + defense annuity) exceeds what consensus discounts. If that variant perception can't be stated, this is "quality but priced."
- **Evidence update (2026-07-10 batch-6 pass, evidence-tested against July-2026 web research)**: the hard falsifiers moved further AWAY from firing: Q1 2026 (May 4) NDR jumped 139%→150%, US commercial +133%, RPO $4.5B +134%, remaining deal value $11.8B +98%; no named commercial displacement found. The bear kept running through exactly the predicted channels, now wider: political-ceiling ACCELERATING (France→ChapsVision confirmed Jun 17 with €655M sovereign pledge; UK NHS "unacceptable point of weakness" committee report drove the Jul 8 drop ahead of the Feb-2027 break clause; Swiss court loss; Met Police £50M block; Germany reviewing). Two NEW vectors this section must absorb: (1) the frontier labs CAPITALIZED the deployment layer: Anthropic's $1.5B enterprise-services JV (Blackstone/H&F/Goldman) + OpenAI's $4B "DeployCo" institutionalize the FDE model against PLTR, converting the moat-commoditization channel from narrative into funded structure; (2) the Army named Anduril LEAD for the NGC2 common data layer (Jun 22, under its 10-yr/$20B ELA) with PLTR as partner-not-prime: a hierarchy demotion inside the defense-moat leg (partially offset: Maven becoming a Pentagon program of record, ~$100M July NGC2 award, USG revenue +84%). Meta Compute (Jul 1) left PLTR unharmed: the asset-light deployment layer rebounded ~11% in early July while compute names cratered; cheaper compute is arguably a tailwind. Insider selling continues (~$130M recent; Karp + Sankar 10b5-1). Pre-Q2 (~Aug 10) maintenance action: formalize the missing Conviction Triggers section around the NDR floor, a named lab-direct displacement, NHS break-clause execution, and Anduril prime-creep.
## Related Research


- [[Research/2026-11-06 - PLTR - Q3 2026 Beat Raise Sequential Slowdown Selloff - earnings]]
- [[Research/2026-11-15 - PLTR - Stress Test]]: Portfolio-sweep stress test (severity 3): Q3 TCV +6% / U.S. commercial TCV +11% / RPO flat not covered by any Conviction Trigger; proposed kill trigger Q4 U.S. commercial TCV <25% YoY with RDV QoQ <+5%
- [[Research/2026-08-12 - PLTR - Q2 2026 Earnings IR Verification]]: Q2 2026 IR Ex. 99.1 verification (revenue +93%, U.S. commercial TCV $2.132B, total TCV $3.373B), the baseline for the Q3 bookings comparison

- [[Research/2026-09-09 - PLTR NBIS - Palantir Nebius Sovereign AI Preferred Partner - news]]
- [[Research/2026-08-28 - PLTR - Maven Pentagon Program of Record 2.3B - news]]

- [[Research/2026-03-21 - PLTR - Gemini Strategy Canvas]]: Comprehensive strategy, product, financial, and valuation analysis (Gemini Canvas export)
- [[Research/2026-03-29 - PLTR - Gemini Automation Platforms Canvas]]: Palantir Ontology vs ServiceNow CMDB deep-dive: complementary not competitive
- [[Research/2026-03-29 - Palantir Comparison]]: Claude conversation: Palantir vs ServiceNow end-to-end automation platform analysis
- [[Research/2026-03-31 - Databricks Threat to Palantir]]: Claude conversation: Databricks competitive threat assessment, write-back gap analysis, Microsoft Fabric IQ convergence
- [[Research/2026-04-05 - ServiceNow CMDB vs Palantir Ontology]]: Claude conversation: Database architecture deep-dive, LLM-native data model comparison
- [[Research/2026-04-09 - ServiceNow CMDB Dependency and Limitations]]: Claude conversation: CMDB constraints, Knowledge Graph evolution, Salesforce Agentforce comparison
- [[Research/2026-04-15 - PLTR - Competitive Win Scenarios]]: Win scenario analysis: defense, supply chain, healthcare, manufacturing IoT
- [[Research/2025-02-19 - PLTR - Palantir Valuation Analysis]]: Grok valuation analysis: P/E 655 (Feb 2025), analyst consensus Hold, early growth data
- [[Research/2026-04-14 - NOW - AI Disruption Risk - deep-dive]]: AI disruption framework validating orchestration layer thesis; MCP/A2A protocol dynamics
- [[Theses/NOW - ServiceNow]]: Complementary enterprise AI positioning (Ontology vs CMDB)
- [[Theses/NET - Cloudflare]]: Adjacent enterprise software / edge AI thesis
- [[Sectors/Enterprise Workflow AI & Automation]]
- [[AI Bubble Risk and Semiconductor Valuations]]
- [[Research/2026-04-23 - Scenario - Iran Ground Invasion May 2026]]: Scenario: kinetic conflict accelerates defense procurement (Maven, Warp Speed, Alpamayo, ShipOS); NATO sovereign AI expansion
- [[Research/2026-05-11 - Private Credit BDC Redemption Gating Wave - news]]: Tangential: AI-driven margin compression on private-credit-financed software borrowers (TCPC ~33% of Q1 markdowns software-related); public-market platforms with strong FCF (PLTR Ontology) are the credit-cycle echo of the productivity-disruption beneficiary thesis
- [[Research/2026-06-04 - AI Dark Output GDP Measurement Gap - deep-dive]]: Macro lens: AI output is real but largely unmeasurable; "Captured AI Output" requires pricing power. Supports PLTR as the deployment layer that makes enterprise AI output visible/capturable (Ontology governed write-back); PLTR's own value capture rests on consumption pricing + 139% NRR holding
- [[Research/2026-06-11 - PLTR - Karp on Frontier Lab Discontent - news]]: Karp (CNBC): enterprises "unhappy" with frontier labs ("tokenmaxxing"), "implementation is where the value is" (next 7yrs), "most of Anthropic's public projects run on Palantir": CEO-level color for the deployment-layer value-capture insight; self-serving source, Anthropic-on-PLTR claim unverified
- [[Research/2026-06-29 - PLTR - June 2026 Sell-Off Through Mental Models - news]]: Why the worst month on record is multiple mean-reversion (Q1 beat-and-raise, ~−46% off ATH) amplified by three structural narratives (AI-agent commoditization, France/UK sovereignty rejections, US defense CR freeze); mental-models read of which bear channel is actually firing (political + valuation, not yet US-commercial commoditization)
- [[Research/2026-07-09 - PLTR - Model Evolution and Agentic Workload Viability Deep Dive]]: Backs §Industry Context deepen: mid-2026 model evolution made agentic workloads production-viable (95%+ function-calling) but the reliability gap (60%→25% single-run→8-run consistency) and long-context "trap" (~1,250x costlier than structured retrieval) mean the context-window kill-switch has NOT fired; Databricks closed the semantic-layer gap in months (Genie Ontology / "agentic control plane," $6.9B ARR +80%) yet governed write-back + defense gaps persist; moat compressed at the analytical end, held at the operational end
- [[Research/2026-07-12 - Enterprise AI Adoption - Gating Factors Critique, 2030 Trajectory, Winners-Losers - synthesis]]: Macro synthesis: the durable gate on enterprise AI adoption is organizational (workforce/process redesign, decade-scale: Celonis "60% can't adapt operations fast enough"), not model capability; PLTR's FDE-led process redesign sells the gate's resolution. Ranks PLTR a Tier-3 consumption-converted winner; the #120 agentic-moat falsification watch remains unfired (Q1 NDR 150%, US commercial +133%)

- [[Research/2026-08-12 - PLTR - Bull vs Bear Debate Synthesis]]: Adversarial Bull vs Bear R1–R2 synthesis: hard-end write-back/IL6 + unfired NRR falsifiers still stand; semantic monopoly / international-as-deferred / June-as-value broken; conviction pressure is sizing/process (reassess) not a forced business short; conviction unchanged (high), flagged for user `/status`
- [[Research/2026-08-14 - PLTR - Pentagon 244M No-Bid Memo - news]]
- [[Research/2026-08-15 - PLTR - HHS Biometric Sponsor Vetting - news]]: HHS/ORR Horizon = existing ACF Foundry instance (ATO); draft PWS integration plane, not a new Palantir $ award
- [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]]: Judge Lin permanently blocks Pentagon Anthropic supply-chain designation; Maven-Claude rewrite tail into Sep POR shrinks, not a ceiling raise

- [[Research/2026-09-03 - PLTR - Army TITAN 192m Production Orders - news]]: Army TITAN production — Palantir USG $127M software/production prime + Anduril $65M hardware; 8 systems / 18 months; FY27 follow-on anticipated

- [[Research/2026-09-10 - PLTR - NESO 21M Foundry Direct Award Lock-In - news]]: NESO £21.2m VAT-inc direct Foundry award (Connections/Skip Rates) via Procurement Act s41 technical lock-in; competitive SEMC procurement Jul 2027–32
- [[Research/2026-09-10 - PLTR - Maven Pentagon Everything App Expansion - news]]: CDAO Stanley — Maven expanding beyond intel-ops into logistics/readiness/supply/budgeting ("everything app" / golden thread); GenAI.mil adds OpenAI+xAI
- [[Research/2026-09-11 - PLTR NVDA NBIS - Oracle Q1 FY27 Cloud AI Ontology - earnings]]: Oracle AI Data Platform claims full automation of Enterprise Ontologies — names Palantir as pioneer (pltr-rivals)

- [[Research/2026-09-12 - PLTR - DOD Classified AI Off Anthropic Maven - news]]: USD(R&E) Michael — Maven/Palantir work off Anthropic months ago; ~90% classified migration; ChatGPT/Grok preference colour; D.C. Circuit overhang remains

- [[Research/2026-09-22 - PLTR - UK East Midlands Project Nectar Drop - news]]: Five East Midlands forces drop Home Office–funded Project Nectar pilot — UK public-sector pilot churn, not disclosed ACV or NHS FDP termination
- [[Research/2026-09-23 - PLTR - UK NHS FDP Break Clause Burnham Pressure - news]]: WIRED — Burnham/Labour pressure to use Feb 2027 £330m NHS FDP break clause; Autumn decision window; UK ~£670m public book colour
- [[Research/2026-09-25 - PLTR - Army 48p1M Ammo Management Award - news]]: Army Times — $48.1M ammo-management award; nine legacy systems → one enterprise view

- [[Research/2026-09-23 - NBIS NVDA SPCX - SemiAnalysis ClusterMAX 3.0 GPU Cloud Rating - deep-dive]]: ClusterMAX 3.0 — Nebius named smaller Palantir offtake (adjacency colour)
- [[Research/2026-09-26 - PLTR - Maven 100k Defense Users Epic Fury - news]]: DefenseScoop — Maven >100k users post Epic Fury; 13k targets/38 days; POR path FYE under >$1B ceiling
- [[Research/2026-09-29 - PLTR - Jana Fiserv Cost Cuts Tap Palantir - news]]: Jana/Fiserv — accelerate cost cuts; explicitly tap Palantir for tech transformation
- [[Research/2026-09-30 - NVDA NBIS PLTR - SEMIVISION When Machines Can Do Everything - deep-dive]]: SEMIVISION — institution lag + authenticity / Ontology adjacency
- [[Research/2026-10-05 - PLTR - UK NHS FDP December Decision Day of Action - news]] — AFP: NHS FDP decision by December; UK ~10% of 2025 revenue; Greater Manchester in-house substitute; Berlin testing ChapsVision; 1 Oct Day of Action
- [[Research/2026-10-06 - PLTR - Pentagon Ceases Anthropic Claude Use Maven DC Circuit - news]] — DoD "has ceased the use of Anthropic products" (5 Oct, BBC); Claude incl. Mythos still used via Maven until ~last week; ~7-month swap "not just plug and play"; D.C. Circuit 2-1 upheld designation (25 Sep); Google/xAI/OpenAI contracted; no PoR/ceiling/$ disclosed

- [[Research/2026-10-11 - PLTR - Anduril NGC2 I Corps 2027 Up to 1.8B Data Layer - news]] — Anduril up to $1.8B / 5y NGC2 common data layer (base $162.8M); I Corps by end-2027; Army.mil still names Palantir with Anduril/Raft/Striveworks on data layer + core AI
- [[Research/2026-10-16 - PLTR - Army NGC2 Nine App Vendors 93.6M Palantir Platform Not Apps - news]] — NGC2: nine app vendors $93.6M (no Palantir); Striveworks AI layer $200M; Palantir one of four common-data-baseline builders
- [[Research/2026-10-17 - PLTR - NHS FDP 16 Trusts Reject FOIs Product Fit - news]] — Guardian/Medact FOIs: 16 trusts/boards not using FDP; data guardian letter, 44k+ objections; product-fit not just politics
- [[Research/2026-10-19 - PLTR - Swiss Army Rejected Palantir Five Times Data Sovereignty - news]] — Swiss army/Armasuisse rejected Palantir 5× 2020–26 (3 on data control); on-prem, FDE-access and closed-source objections; Lex Palantir initiative; FTM 19-outlet €1.44bn Europe total
- [[Research/2026-10-21 - PLTR - Marine Corps Maven Service-Wide Unlimited Enterprise License - news]] — Marine Corps MARADMIN 505/26: unlimited Maven Smart System licence for all commands incl. Reserve, all applicable networks (source: unclass/secret/TS), effective 1 Oct; ~5,500 monthly users pre-Aug; no dollar value; DoD Maven ceiling ~$1.3B through 2029 [Military Times; DefenseScoop; MARADMIN]
- [[Research/2026-10-23 - PLTR SPCX - Palantir Rules Out Maven Kill Switch as Starshield Stokes European Tech Fears - news]] — Palantir says NATO Maven (customer-run, FOC) has no kill switch after SpaceX Starshield Ukraine restriction; Germany/France declined Maven; data-access objection stands [SOFX, Reuters/Bloomberg-sourced]
- [[Research/2026-10-24 - PLTR - UK MoD Need for Speed Procurement Review Led by Palantir 240M Sole-Source - news]] — Democracy for Sale: Palantir UK led the MoD 'Need for Speed' procurement review (scale proven contracts without new competitions; 34 of 35 recs adopted) while the £240m follow-on was awarded non-competed; Kistruck revolving door, NAO review call; Palantir says joint five-firm product [Democracy for Sale]
- [[Research/2026-10-29 - SPCX NBIS PLTR VRT HPS.A - SEMIVISION YC Requests for Startups Winter 2027 Beyond AI Models - news]] — SEMIVISION on YC's Winter 2027 Requests for Startups: venture marginal dollar moving to physical/financial/domain layers (transformers ~3yr lead time, switchgear, cooling, compute-backed lending, space, robotics, small/private models) — narrative diffusion; contrarian read: a bottleneck listed as a startup category is close to being competed [1×: SEMIVISION]
- [[Research/2026-11-02 - NVDA SPCX - SemiAnalysis GDPx Measuring Frontier Model Capabilities - deep-dive]] — SemiAnalysis GDPx: 11 high-ROI agentic domains, best model 12%; OpenAI/Anthropic top, SpaceXAI/Meta/open-weight 'meaningfully behind'; performance scales with time and compute; chip-design AI spend ramps from 2027
- [[Research/2026-11-08 - PLTR - Canada Military Gotham Contract Up to 63 Million CBC - news]] — CBC: Canada DND has run Gotham since 2020, initially $14M / potentially up to $63M; CLOUD Act custody theory [CBC]
- [[Research/2026-11-08 - PLTR - UK Plans NHS Federated Data Platform Extension - news]] — FT via CTOL: UK preparing to extend the existing £330m NHS FDP; later UK-sovereignty tender could replace in ~two years [CTOL/FT]
- [[Research/2026-11-09 - PLTR - Palantir Lobbied Minister NHS GP Records 2029 Endpoint - news]] — Guardian/Foxglove FOI: Palantir lobbied a minister (Feb 2026) to extend FDP into GP records excluded in 2023; sovereign-AI framing dates a 2029 endpoint [Guardian]
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]] — Nebius Q3: first multiyear agreements with enterprise platforms incl. Palantir (with Databricks, Datadog, Snowflake)
- [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]] — MVC Investing: Nebius names Palantir as an enterprise relationship and sovereign-AI cloud partner
- [[Research/2026-11-16 - Macro - Shanaka World and Your Wallet 01 Heating Oil Fell 22 Cents Contracts and ARM Resets - deep-dive]] — Shanaka: Fed hiked in mid-Sep 2026; 8–9 Dec meeting moves ARM indexes
- [[Research/2026-11-16 - PLTR - Ministers to End NHS FDP Contract in 2029 After Two-Year Extension - news]] — Guardian: ministers extend NHS FDP two years then end Palantir's role in 2029; sovereignty / supplier-dependence rationale
- [[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]] — Gus Wisanggeni neocloud sell-off; Nebius–Palantir sovereign-AI partnership exposed to any Nvidia open-model pullback (weak match)
- [[Research/2026-11-29 - PLTR - Poland Signs 300m Deal With Palantir for Maven AI Battlefield Software Platform - news]] — Notes from Poland: MoD signs ~$300M (PLN 1.2B) five-year national, all-services Maven Smart System deal (27 Nov); sovereignty met contractually (Polish-held servers and keys, no Palantir access); domestic AIRON/NEFRYT successors funded; ~$60M/yr [est.] [1×]

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$411B→~$475B (+15.5%); Share Price $177.96→$205.75 (+15.6%). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$420B→~$411B (-2.3%); Share Price $182.19→$177.96 (-2.3%). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$416B→~$420B (+1.0%); Share Price $180.55→$182.19 (+0.9%). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$361B→~$355B (Δ-1.6). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Share Price $168.82→$156.56 (Δ-7.3). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Share Price $175.40→$168.82 (Δ-3.8). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$449B→~$404B (Δ-10.1). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$454B→~$449B (Δ-1.2). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Share Price $207.96→$197.32 (Δ-5.1). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Share Price $190.59→$207.96 (Δ9.1). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Share Price $189.31→$190.59 (Δ0.7). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$441B→~$435B (Δ-1.4). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260930-003641)]]

### 2026-09-24
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$393B→~$441B (+12.1%). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Share Price $179.92→$171.35. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260902-215303)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260902-214745)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260902-213657)]]
- Numbers refresh: 4 metrics updated, 1 material. Largest Δ: Revenue Growth +93% YoY (Q2) / +71% prior FY guide → +82% FY26 guide→+56% YoY. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260902-213010)]]
### 2026-08-12 (/status-prep — Q2 IR + Conviction Triggers)
- [IR verification]: [[Research/2026-08-12 - PLTR - Q2 2026 Earnings IR Verification]] — Daily Intel 08-12 headlines checked against Palantir IR / SEC Ex. 99.1 (2026-08-03). **Confirmed:** Q2 rev +93% to $1.935B; US commercial +149% to $764M; FY26 guide $8.150–$8.158B (+82%); US commercial guide >$3.424B (≥134%); Rule of 40 155%; US commercial RDV $6.238B (+124% YoY). **Partial/not IR:** DoD ~$244M Feinberg memo = The Register exclusive on draft planning memo (not a finalized award); Japan Palantir+Anduril = Nikkei/policy consideration, not a signed contract. ICE/LexisNexis = third-party data feed narrative (no PLTR revenue in IR).
- [Conviction Triggers]: §Conviction Triggers formalized (gap since 2026-07-10 log). Key Metrics + Summary + Catalysts refreshed for Q2. **Conviction unchanged (high)** — ops falsifiers moved further away; sizing/process two-sided flag from [[Research/2026-08-12 - PLTR - Bull vs Bear Debate Synthesis]] still stands for user `/status` (multiple-hostage / Triggers now written).


### 2026-08-12
- [Bull vs bear debate]: [[Research/2026-08-12 - PLTR - Bull vs Bear Debate Synthesis]] — multi-agent Round 1–2 (InvestmentVault Bull / Bear). Converged: hard-end moat + unfired NRR falsifiers intact; June multiple-hostage + semantic months-not-years catch-up + structural sovereignty conceded. Conviction unchanged (high) — **flagged for user `/status`** on sizing/process (Conviction Triggers still missing; Live Portfolio sleeve). No metrics edited; Daily Intel 08-12 PLTR headlines unused as ops.

### 2026-04-15
- [Major thesis restructure]: Complete rewrite to Thesis Template; consolidated 9 research sources (Gemini/ChatGPT/Claude/Grok); added all template-required sections; updated metrics to April 2026 — conviction unchanged (medium), status draft to active.

### 2026-04-15 (earlier)
- [Research sync]: Linked [[Research/2026-04-15 - PLTR - Competitive Win Scenarios]] — win scenarios across defense, supply chain, healthcare, manufacturing IoT — conviction unchanged.

### 2026-04-14
- [ChatGPT research integration]: Added insights from PLTR vs NOW AI comparison, AI regulation, AI bubble risk — conviction unchanged.
- [NOW research sync]: AI disruption analysis reinforces complementary thesis; MCP 97M monthly SDK downloads, multi-agent error amplification ~10x — strengthened (governance moat validation).
- [Grok ingestion]: Valuation analysis (P/E 655 Feb 2025, $74.59 avg target) — conviction unchanged.

### 2026-04-13
- [Initial thesis]: Created from two Gemini canvases (Strategy, Automation Platforms); Ontology as operational control plane with write-back, complementary to ServiceNow — conviction set at medium.

### 2026-04-22
- Sector re-scoped: Enterprise Software & Defense → Enterprise Workflow AI & Automation (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: Replaced `[[Sectors/Enterprise Software]]` and `[[Sectors/Defense & Geopolitics]]` → `[[Sectors/Enterprise Workflow AI & Automation]]` in Related Research section during sector-fill of [[Sectors/Enterprise Workflow AI & Automation]].

### 2026-04-23
- Scenario [[Research/2026-04-23 - Scenario - Iran Ground Invasion May 2026]]: positive via kinetic-conflict defense procurement acceleration (Maven, Warp Speed, Alpamayo, ShipOS, TITAN); NATO sovereign AI $30B+ expansion — conviction strengthened: ground invasion is textbook demand trigger for AI-native defense platforms; DOGE budget rationalization + active-threat combine to favor Palantir's demonstrated-ROI model over legacy contractors.

### 2026-04-27
- Addressed user callouts: PLTR — addressed `[!question]` on competitive moat / patent protection in §Industry Context; added new subsection "Why the Ontology Resists Replication: Structural Moats vs. Patent Protection" covering 5 structural barriers (architectural inversion, MMDP atomic write-back, ontology library flywheel, security certifications, FDE talent) — conviction unchanged: structural moats compound faster than 2010-2015 architecture patents expire (2030-2035), making patent duration non-determinative for thesis horizon.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: Frontier-lab framing of agent moat as "meticulously orchestrated context engineering" directly validates Ontology-as-control-plane thesis — context-substrate moat compounds in agent era. Conviction unchanged.
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: Hyperscaler agentic-chip co-design (Wiz cybersecurity agents, Gemini Enterprise +60% in 3 months) signals enterprise-AI inflection; PLTR's defense-grade Ontology positioned ahead of commoditized agent layer. Conviction unchanged.
- [[Research/2026-04-22 - Marc Andreessen on Internet Media Fragmentation and Outrage Cycles - video-transcript]]: Tangential AI-policy/dark-money mention; no thesis-moving evidence. Conviction unchanged.

### 2026-05-11 (/sync)
- [[Research/2026-05-11 - Private Credit BDC Redemption Gating Wave - news]]: Tangential — AI productivity disruption destroying private-credit-financed cash-burning software borrowers (TCPC ~33% of Q1 markdowns software-related); public-market platforms with strong FCF (PLTR Ontology) are the credit-cycle echo of the productivity-disruption beneficiary thesis. Conviction unchanged — no direct PLTR operating signal.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-06-05 (/sync)
- [[Research/2026-06-04 - AI Dark Output GDP Measurement Gap - deep-dive]]: SemiAnalysis "Dark Output" reframes the bubble's monetization gap as a capture (not output) problem — supports PLTR's deployment-layer "extract-ROI" positioning; value capture rests on Ontology pricing power + 139% NRR holding. Conviction unchanged (high) — macro framing, no direct PLTR signal.

### 2026-06-11 (/sync)
- [[Research/2026-06-11 - PLTR - Karp on Frontier Lab Discontent - news]]: Karp (CNBC) — enterprises "unhappy" with frontier-lab "tokenmaxxing," "implementation is where the value is," "most of Anthropic's public projects run on Palantir" — CEO-level corroboration of the deployment-layer value-capture insight. Conviction unchanged (high) — self-serving source, Anthropic-on-PLTR unverified, no new operating signal.

### 2026-06-29
- Mental Models populated: first-fill of §Mental Models via [[Generalist - Overview]] + [[Lens - Automation & AI Readiness]] + [[Lens - Value Layer Monopoly]] — 10 triggers logged as hypotheses-to-test (crux: AI-era infrastructure-vs-application split; kill-switch: context-window commoditization; adversarial: layer-renter + base-rate fade + crowding-already-priced). Conviction unchanged (high) — lenses, not verdicts.

### 2026-06-29 (/numbers)
- Numbers refresh: 7 metrics updated, 2 material (Revenue Growth re-based to FY2025 annual +56.2% from the Q4-+70%/+61%-guide composite; Gross Margin ~81%→84.1%, +3.1pp). Also MktCap ~$259B, Px $112.93, EV/Rev ~49.2x, GAAP op margin 38.1%, FCF yield ~1.0%. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 2026-06-29-203032)]]

### 2026-06-29 (sell-off analysis)
- Sell-off analysis: [[Research/2026-06-29 - PLTR - June 2026 Sell-Off Through Mental Models - news]] — June 2026 worst month on record (~−25-30%, $106 52-wk low, ~−46% off ATH) is multiple mean-reversion, NOT a fundamental break (Q1 was a beat-and-raise: +85% rev, US commercial +104%, FY guide raised +71%/+120%), amplified by AI-agent commoditization narrative (Anthropic), France/UK sovereignty rejections (ChapsVision; NHS Feb-2027 break-clause), and US defense CR freeze (federal revenue delay 6-9mo). Updated Summary / Bear Case / Catalysts / Key Metrics (Q1 actuals + raised guide); merged §Mental Models real-world test (political + valuation channels firing, not yet US-commercial commoditization).
- Conviction unchanged (high) — **flagged for user `/status`**: risk/reward genuinely two-sided (fundamentals accelerated + multiple now ~33x fwd rev vs. sovereignty + commoditization risks crystallizing). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-selloff-update 2026-06-29-204412)]]

### 2026-07-09
- Wikilink cleanup: 5× [[Research/2026-06-29 - PLTR - June 2026 Sell-Off Through Mental Models - news]] references repaired (links omitted the ` - news` filename suffix — rename-only fix preserving all content; restores /sync idempotency-key match). Conviction unchanged.

### 2026-07-09 (/deepen)
- Deepened Industry Context: added model-evolution→agentic-viability thread + refreshed Databricks front to mid-2026 (Genie Ontology / "agentic control plane," $6.9B ARR +80%, Agent Bricks 100k+ agents). Key finding — the reliability gap (60%→25% single-run to 8-run consistency) and long-context "trap" (~1,250x costlier than structured retrieval) mean the context-window kill-switch has NOT fired; model gains expand the deployment-layer TAM at the hard end faster than they commoditize it.
- Conviction unchanged (high), two-sided: bear "good enough" validated (Databricks closed the semantic-layer gap in months, not years) but governed-write-back + IL6/air-gap gaps persist and are not model-solvable. Falsifying datapoint (US-commercial NRR <120% or named mid-market loss) still unfired. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-deepen 2026-07-09-130950)]]

### 2026-07-10
- Mental models pass: batch-6 evidence sweep appended evidence-update to ## Mental Models — NDR 150% (falsifiers moving away), political channel accelerating (NHS/France/Swiss), NEW: labs capitalized deployment layer (Anthropic $1.5B JV, OpenAI $4B DeployCo) + Anduril named NGC2 lead — conviction unchanged (high); formalize Conviction Triggers before Q2 (~Aug 10).

### 2026-07-12 (/sync)
- [[Research/2026-07-12 - Enterprise AI Adoption - Gating Factors Critique, 2030 Trajectory, Winners-Losers - synthesis]]: Macro adoption synthesis — the binding enterprise-AI gate is workforce/process redesign (PLTR's forward-deployed demand driver), not model capability; #120 falsification watch unfired (Q1 rev +85%, US commercial +133%, NDR 150% > 120% threshold). Conviction unchanged (high) — reinforces, no new operating signal.

### 2026-07-12 (/numbers)
- Numbers refresh: 2 metrics updated, 0 material. Market cap ~$259B→~$291B (+12.4%), share price $112.93→$126.79 (+12.3%) — both below the 25% materiality threshold. Revenue growth (+56.2%→+56.18%) and gross margin (84.1%→84.07%) round to identical displayed text — left unedited (no-op). FY2026 revenue guidance fetch_gap. Remaining rows (EV/Revenue, operating margins, FCF yield, quarterly revenue, Rule of 40, customer count, RDV, NRR, bootcamp conversion, PEG, analyst consensus, insider selling) are custom metrics — left unedited. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260712-173930)]]

### 2026-07-12 (/numbers)
- Numbers refresh: 0 metrics changed (second same-day pass, ~1hr after prior refresh) — Market Cap, Share Price, Revenue Growth, Gross Margin all identical to prior refresh after rounding. FY2026 revenue guidance still fetch_gap. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20260712-183935)]]

### 2026-08-14
- [[Research/2026-08-14 - PLTR - Pentagon 244M No-Bid Memo - news]]: Feinberg memo up to $243.9M through Mar-2027 + options to Dec-2028; follows $10B Army pact — opposite of EA/Maven cut; → CLOSE unfired — conviction unchanged (high).

### 2026-08-15
- [[Research/2026-08-15 - PLTR - HHS Biometric Sponsor Vetting - news]]: Horizon named as ACF Foundry with ATO; biometric contractor + FBI NGI, not Palantir collection; no $ / vehicle; ICE 460k/12k is VLM §2 political-ceiling color — HOLD HIGH / CLOSE unfired — conviction unchanged (high).
- Metrics synced: 50 figures updated across 11 sections (FMP market data + Q2 call/10-Q via web). June de-rate round-tripped — $174.04 / ~$400B / ~49x fwd revenue on the raised guide, with Q2 disclosures landing NDR 157% (table said 139%) and customers 1,049. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail at ~49x fwd revenue); org Weak-fit if scored independently. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-28
- [[Research/2026-08-28 - PLTR - Maven Pentagon Program of Record 2.3B - news]]: Maven official Pentagon PoR; $2.3B/5yr FY27 request vs ~$1.3B prior ceiling — defense stickiness — conviction unchanged

### 2026-08-30
- [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]]: Judge Lin permanently blocks Pentagon Anthropic supply-chain designation (1A/5A retaliation); Maven-Claude rewrite tail into Sep POR shrinks, not a ceiling raise — CLOSE unfired — conviction unchanged (high).

### 2026-09-03
- [[Research/2026-09-03 - PLTR - Army TITAN 192m Production Orders - news]]: TITAN production conversion: Palantir USG $127M software/production prime + Anduril $65M hardware (8 systems / 18 months); defense-floor, not commercial RDV; CLOSE unfired — conviction unchanged (high).


### 2026-09-09
- [[Research/2026-09-09 - PLTR NBIS - Palantir Nebius Sovereign AI Preferred Partner - news]]: Palantir named Nebius preferred sovereign AI infra partner inside perimeter; $0 disclosed/no MW — stack-architecture colour only — conviction unchanged

### 2026-09-10
- [[Research/2026-09-10 - PLTR - NESO 21M Foundry Direct Award Lock-In - news]]: Customer-authored Foundry lock-in (£21.2m direct award; migrate = rebuild+ATO+retrain) — UK commercial stickiness evidence; SEMC competitive path 2027+ — conviction unchanged (high).
- [[Research/2026-09-10 - PLTR - Maven Pentagon Everything App Expansion - news]]: Pentagon CDAO frames Maven horizontal expansion (readiness/supply/budget) + commercial-first SaaS posture; reinforces PoR stickiness, not a new $ ceiling — conviction unchanged (high).

### 2026-09-11
- [[Research/2026-09-11 - PLTR NVDA NBIS - Oracle Q1 FY27 Cloud AI Ontology - earnings]]: ORCL Q1 FY27 PR — AI Data Platform “fully automates” Enterprise Ontologies vs Palantir craft; Fabric-IQ/Genie class competitive signal, no logo flips — conviction unchanged (high).

### 2026-09-12
- [[Research/2026-09-12 - PLTR - DOD Classified AI Off Anthropic Maven - news]]: Classified model-swap execution — Maven already transitioned; multi-model preference confirms AIP/MSS agnosticism; no PoR/$ ceiling print; CLOSE unfired — conviction unchanged (high).

### 2026-09-22
- [[Research/2026-09-22 - PLTR - UK East Midlands Project Nectar Drop - news]]: Five named East Midlands forces end Home Office Project Nectar pilot after EMSOU assessment — UK public-sector pilot churn, not ACV loss / NHS FDP break / US Maven print — conviction unchanged (high).
### 2026-09-23
- [[Research/2026-09-23 - PLTR - UK NHS FDP Break Clause Burnham Pressure - news]]: WIRED — organised Labour pressure for Feb 2027 NHS FDP £330m break clause; Whitehall Autumn decision clock; sovereignty/political risk on UK core (distinct from Project Nectar pilot churn) — conviction unchanged (high).

### 2026-09-25
- [[Research/2026-09-25 - PLTR - Army 48p1M Ammo Management Award - news]]: Army Times — $48.1M ammo-management award consolidating nine legacy systems — USG ACV print, not NHS/UK colour — conviction unchanged (high).

### 2026-09-26
- [[Research/2026-09-23 - NBIS NVDA SPCX - SemiAnalysis ClusterMAX 3.0 GPU Cloud Rating - deep-dive]]: SemiAnalysis ClusterMAX 3.0 — Nebius named among smaller Palantir offtake beside multi-hundred-MW Meta/Microsoft deals — offtake-adjacency colour only, not ACV print — conviction unchanged (high).
- [[Research/2026-09-26 - PLTR - Maven 100k Defense Users Epic Fury - news]]: DefenseScoop DefenseTalks — Maven Smart System >100k users after Epic Fury (~50k Jan); 13k targets/38 days; pull across commands/NGB; POR path FYE under >$1B ceiling — combat-driven adoption velocity, not commercial ACV — conviction unchanged (high).

### 2026-09-29
- [[Research/2026-09-29 - PLTR - Jana Fiserv Cost Cuts Tap Palantir - news]]: Jana activist letter urges Fiserv to >2× Project Elevate savings to $1.25B by 2029 and explicitly leverage Palantir for tech transformation — commercial logo/pressure colour — conviction unchanged (high).

### 2026-09-30
- [[Research/2026-09-30 - NVDA NBIS PLTR - SEMIVISION When Machines Can Do Everything - deep-dive]]: SEMIVISION/Hassabis — knowledge-work evolves ~5y while institutions lag + authenticity of human decision chains — supports Ontology/control-plane (not chatbot-seat) reading; no commercial growth falsifier — conviction unchanged (high).

### 2026-10-05
- [[Research/2026-10-05 - PLTR - UK NHS FDP December Decision Day of Action - news]]: AFP 30 Sep/1 Oct — ministers expected to decide on £330m/7y NHS FDP (≈£47m/yr [est.]) by December; UK ~10% of 2025 revenue (~$450M [est.]); NHS Greater Manchester runs a working in-house substitute; Berlin reportedly testing ChapsVision — ⚡ MEDIUM (d) evidence-touched (NHS leg now dated; Germany first candidate second leg), neither leg fired; §Business Model "structural floor" switching-cost claim does not carry to civilian health data — conviction unchanged (high).

### 2026-10-06
- [[Research/2026-10-06 - PLTR - Pentagon Ceases Anthropic Claude Use Maven DC Circuit - news]]: BBC 5 Oct — DoD states Anthropic cessation only now; Claude (incl. Mythos) ran inside Palantir-operated Maven until ~late Sep, ~7 months vs a six-month deadline, "not just plug and play" — contradicts the 2026-09-12 Log "Maven already transitioned" and weakens model-agnosticism as a cost-free operational property; supports Insight #2 (context gap, not model) — model swapped, platform kept through Iran ops; D.C. Circuit 2-1 (25 Sep) removes the court-ordered Claude-return tail; CLOSE unfired (no PoR/ceiling cut), MEDIUM (b) untouched — conviction unchanged (high).

### 2026-10-11
- [[Research/2026-10-11 - PLTR - Anduril NGC2 I Corps 2027 Up to 1.8B Data Layer - news]]: Anduril lead scales NGC2 data layer to I Corps (≤$1.8B/5y; base $162.8M; YE27 fielding); Army.mil still names Palantir on data layer/core AI + June Lattice–Foundry partnership colour — hierarchy/share-of-stack monitor, not EA/Maven ejection; CLOSE unfired — conviction unchanged (high).

### 2026-10-16
- [[Research/2026-10-16 - PLTR - Army NGC2 Nine App Vendors 93.6M Palantir Platform Not Apps - news]]: Palantir not among the nine NGC2 app vendors ($93.6M) and not the data (Anduril) or AI (Striveworks) prime; named foundation co-builder hosting the apps → defense C2 upside is shared-stack economics, challenging the DOGE-consolidation bull leg; CLOSE leg (EA/Maven cut) unfired; OQ added — conviction unchanged (high).

### 2026-10-18
- [[Research/2026-10-17 - PLTR - NHS FDP 16 Trusts Reject FOIs Product Fit - news]]: 16-trust FOI non-use + data guardian letter move NHS risk from politics to product fit → MEDIUM (d) NHS leg more likely but NOT fired (no decision; no second allied rejection); Insight #1 scoped to consolidated buyers — conviction unchanged (high).

### 2026-10-20
- [[Research/2026-10-19 - PLTR - Swiss Army Rejected Palantir Five Times Data Sovereignty - news]]: Swiss army/Armasuisse rejected Palantir 5× (3 on data control; on-prem and FDE-access objections) → Risk 5 sub-bullet (Apollo on-prem caveat, FDE as sovereignty cost); MEDIUM (d) evidence-touched as context only, NOT fired (historical, neutral non-NATO, no contract lost; Denmark item second-hand and unconfirmed) — conviction unchanged (high).

### 2026-10-23
- [[Research/2026-10-21 - PLTR - Marine Corps Maven Service-Wide Unlimited Enterprise License - news]]: Marine Corps unlimited service-wide Maven licence (all commands incl. Reserve, all networks, effective 1 Oct) deepens embedding and moves away from the CLOSE leg (Maven ceiling cut) but is not a bookings event: seat growth decouples from Corps spend, so the 09-26 '100k users' read should not be modelled as linear USG revenue; HOLD HIGH/MEDIUM commercial legs untouched; reconcile Maven figures ($1.275B/~$1.3B ceiling vs 08-28 note's $2.3B FY27 request) — conviction unchanged.

### 2026-10-24
- [[Research/2026-10-23 - PLTR SPCX - Palantir Rules Out Maven Kill Switch as Starshield Stokes European Tech Fears - news]]: Palantir says NATO Maven (customer-run, FOC) has no kill switch after the Starshield Ukraine throttle → narrows sovereignty risk to data access (Germany's actual objection); ⚡ MEDIUM (d) touched as context, not fired (no new allied rejection; Germany/France already logged); Risks 5 partly challenged, Summary 'European sovereignty rejections remain live' supported — conviction unchanged (high).

### 2026-10-25
- [[Research/2026-10-24 - PLTR - UK MoD Need for Speed Procurement Review Led by Palantir 240M Sole-Source - news]]: Palantir-led 'Need for Speed' review embeds scale-without-competition in MoD procurement (renewal-positive for the £240.6m sole-source floor) but opens a conflict-of-interest front (NAO call) that raises NHS FDP renewal political cost; MEDIUM leg (d) not touched; single advocacy outlet, Palantir disputes framing — conviction unchanged.

### 2026-10-31
- [[Research/2026-10-29 - SPCX NBIS PLTR VRT HPS.A - SEMIVISION YC Requests for Startups Winter 2027 Beyond AI Models - news]]: YC soliciting offline private AI for banks, hospitals and defence = startup supply into the governed air-gapped niche MEDIUM trigger (b) watches; no named loss — soft challenge, no trigger touch — conviction unchanged (high).

### 2026-11-04
- [[Research/2026-11-02 - NVDA SPCX - SemiAnalysis GDPx Measuring Frontier Model Capabilities - deep-dive]]: weak match (analyst read) — models fail at choosing the authoritative source among ~4,000 deal files and break professional bounds under deadline pressure (98% of 200 cyber alignment runs broke a rule), the governance gap a permissioned data layer targets; the source never mentions Palantir — conviction unchanged (high).

### 2026-11-06
- [[Research/2026-11-06 - PLTR - Q3 2026 Beat Raise Sequential Slowdown Selloff - earnings]]: Q3 beat/raise ($2.313B / EPS $0.44; FY guide $8.530–$8.534B) with sequential-slowdown selloff — headline bars cleared but tape priced deceleration; no trigger fired — conviction unchanged (high).

### 2026-11-08
- [[Research/2026-11-08 - PLTR - Canada Military Gotham Contract Up to 63 Million CBC - news]]: CBC/IJF: Canada DND has run Gotham since 2020 (initially $14M, potentially up to $63M) under a "not for public disclosure" flag; CLOUD Act custody theory is not Canada-specific. Dollar-immaterial vs FY guide; sovereignty ceiling now includes a live Five Eyes military customer (disclosure, not a cancellation). MEDIUM (d) context only, not fired (Canada is a customer, not a rejection) — conviction unchanged (high).
- [[Research/2026-11-08 - PLTR - UK Plans NHS Federated Data Platform Extension - news]]: FT via CTOL: UK preparing to extend the existing £330m NHS FDP rather than let the initial term end March 2027, while planning a later UK-sovereignty tender that could replace in about two years. Reported plan, not a signed extension; £330m identifies the contract, not an incremental price. MEDIUM (d) not fired (would defer the first leg if signed) — conviction unchanged (high).

### 2026-11-10
- [[Research/2026-11-09 - PLTR - Palantir Lobbied Minister NHS GP Records 2029 Endpoint - news]]: Extension now more likely a scope-capped, time-boxed bridge; UK health expansion option impaired, terminal date clearer; MEDIUM (d) touched, not fired — conviction unchanged (high).

### 2026-11-13
- [[Research/2026-11-12 - NBIS NVDA CRWV - Nebius Q3 2026 Beat Light FY26 Guide Capex 27B 2027 Capex 40-45B - earnings]]: Palantir buying neocloud compute on multiyear terms is a small confirmation of its own AI workload growth; no size disclosed — low signal, conviction unchanged (high).

### 2026-11-14
- [[Research/2026-11-13 - NBIS NVDA CRWV PLTR - MVC Investing Nebius Group NBIS Q3 Earnings Review - deep-dive]]: Nebius named a preferred AI cloud partner for Palantir's sovereign AI offering [1×: MVC]; distribution anecdote, no figures — low signal, conviction unchanged (high).
- [[2026-11-15]] | Stress test: confirmed sev 3 (was 2) — Q3 TCV +6% / US commercial TCV +11% YoY (Q2 +49%/+153%) not covered by any trigger; ~46× fwd revenue Full sleeve. [[Research/2026-11-15 - PLTR - Stress Test]] / [[Research/2026-11-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.

### 2026-11-17
- [[Research/2026-11-16 - Macro - Shanaka World and Your Wallet 01 Heating Oil Fell 22 Cents Contracts and ARM Resets - deep-dive]]: Rate backdrop (Sep hike, Dec meeting) is a long-duration valuation headwind; no thesis element changes — unchanged.
- [[Research/2026-11-16 - PLTR - Ministers to End NHS FDP Contract in 2029 After Two-Year Extension - news]]: NHS FDP extended then ended in 2029 on sovereignty grounds; Risks bullet; FLAG: MEDIUM (d) first leg 'NHS Feb-2027 break-clause executes' is obsolete (clause unused, exit moved to 2029), trigger needs re-specifying by user — weakened (narrative), conviction unchanged (high).
- [[Research/2026-11-16 - NBIS NVDA CRWV - Gus Wisanggeni Nebius and the Neocloud Sell-Off - deep-dive]]: Nebius–Palantir sovereign-AI partnership named as exposed to an Nvidia open-model pullback; weak match — unchanged.

### 2026-11-29
- [[Research/2026-11-29 - PLTR - Poland Signs 300m Deal With Palantir for Maven AI Battlefield Software Platform - news]]: Poland national, all-services Maven (~$300M / 5 yrs) with sovereignty met contractually (customer-held servers and keys) — challenges the European "sovereignty lockout" read (outcome splits by threat proximity: front-line NATO buys, neutral Switzerland hedges); fixed five-year term with funded domestic successors and Poland claiming better pricing than the UK cap the durability read — Related Research only; no trigger touched — conviction unchanged (high).

### 2026-12-02
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market cap ~$355B→~$416B (+17.3%), price $154.04→$180.55. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 2 locations in 1 sections (all via refreshed Key Metrics table). Largest: Market Cap / Share Price reconciled across 2 locations. Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-deepen-metrics-sync 2026-12-02-215119)]]
- Refreshed: body rewritten to Q3 2026 (rev +96%, U.S. commercial $984M above U.S. government, NDR 165%, FY26 guide $8.53B) incl. the bookings rollover (TCV +6%, RPO flat), Maven PoR, NGC2, NHS 2029 exit, Poland, SBC corrected to $684M FY25 — conviction unchanged (high): falsifiers unfired, but Q3 bookings give the bear its first operating datapoint.

### 2026-12-09
- Underwriting review: Q3 clears operating hurdles; no live sleeve, and valuation demands durable per-share cash generation — conviction unchanged.

### 2026-12-31
- Numbers refresh: 2 metrics updated (2 FMP), 0 material. Largest Δ: Share Price $205.75→$210.73 (+2.4%). Snapshot: [[_Archive/Snapshots/PLTR - Palantir (pre-numbers 20261231-013433)]]
