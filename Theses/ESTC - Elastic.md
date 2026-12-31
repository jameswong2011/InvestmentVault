---
publish: true
date: 2026-08-29
tags: [thesis, cybersecurity, ESTC]
status: draft
conviction: low
sector: Cybersecurity
ticker: ESTC
source: Elastic Q1 FY27 earnings (27 Aug 2026), https://ir.elastic.co/News--Events/news/news-details/2026/Elastic-Reports-First-Quarter-Fiscal-2027-Financial-Results/default.aspx
key_metrics_last_refreshed: 2026-12-31
---

# ESTC — Elastic

## Summary

9 December 2026. Elastic’s Q2 FY27 sales-led subscription revenue was $415M, up 19% constant currency, against $496M of total revenue and ~111% net expansion. Enterprise selling is working; the evidence is weaker that cheaper retrieval per query makes customers expand fast enough to create a proprietary AI profit pool [Company disclosure](https://ir.elastic.co/News--Events/news/news-details/2026/Elastic-Reports-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx). Hybrid retrieval and security analytics can retain customers with complex production data, but a technically competitive search engine is not a monopoly if cloud-native substitutes can meet the same latency and relevance specifications at lower total cost.

## Key Non-consensus Insights

- **Agentic applications pay the retrieval layer, and Elasticsearch is already the production store, not a demo vector database.**
  - **Consensus:** Elastic is a mid-teens observability also-ran whose AI attach is a feature story Datadog, Snowflake, and specialist vector databases (Pinecone, Weaviate, Qdrant, MongoDB Atlas) will win as enterprises standardise on RAG; the $100 print after a 60-basis-point guide raise is the market correctly capitalising that attach.
  - **Variant:** Ash Kulkarni's formulation on the Q1 call is the mechanism, not the marketing: the focus has moved from token-maxing to agentic applications that have to reason over proprietary data, which requires the highest retrieval accuracy at the lowest cost, because the data is too large and too sensitive to take to the model. Elasticsearch already unifies inverted-index lexical search, dense vectors, and (as of 9.5 technical preview) a columnar time-series mode under one ES|QL surface, with document-level security that pure-play vector stores do not ship as a production control. The confirming customer geometry is the Global 2000 semiconductor seven-figure serverless new logo that chose Elastic over pure-play vector databases as the context layer for a product-catalogue agent, plus 670+ of the $100k+ cohort now on AI use cases (70 net in the quarter). The installed base, not the embedding model, is the scarce asset.
  - **First confirming observable [2026-11]:** Q2 FY27 (ends 31 Oct, prints late November) shows monthly Elastic Cloud re-accelerating out of the +1% stall AND sales-led subscription holding ≥17% constant-currency with NER turning up from 111%; the 22 Sep metrics webinar is an earlier product check on whether Columnar Mode and VectorDB index-mode are being sold as production, not preview.
  - **Falsifier:** monthly Elastic Cloud stays ~0–5% through Q4 FY27 while AI attach is still narrated as 37%+ of the $100k cohort, which would mean the attach is feature-flag, not consumption. Same condition as → LOW.

- **Cost-at-scale SIEM is the actual security product, and ingest-priced incumbents become uneconomic as agent telemetry explodes.**
  - **Consensus:** Elastic Security is a cheap Splunk substitute that loses bake-offs to [[Theses/PANW - Palo Alto Networks|PANW]] XSIAM, [[Theses/CRWD - CrowdStrike Holdings|CRWD]] LogScale/Falcon, and Microsoft Sentinel on detection content, and the vault's own PANW note already treats Elastic as the budget alternative that cannot justify $1M+ autonomous-SOC deals.
  - **Variant:** at 2–10 TB/day the pricing models diverge by seven figures: Splunk still meters ingest, Datadog Cloud SIEM charges ingest plus a per-million-events 'analysed' layer, Elastic meters resources the customer controls (self-managed, serverless, or air-gapped) and stores logs/traces at the company's claimed ~4× efficiency versus standard indexing. That is a structural cost advantage as agentic apps and AI-SOC pipelines multiply log volume, not a discounting tactic. CISA's SIEM-as-a-service (a $26M/12-month commitment disclosed on the FY26 Q4 call, still adding civilian agencies) plus FedRAMP High and AV-Comparatives' 14 consecutive months of 100% detection are the public-sector and endpoint proofs that the stack is not 'good enough Splunk'. The PANW thesis naming Elastic as the cheaper XSIAM alternative is the competitive tension, not a dismissal: it is the price umbrella Elastic sells under.
  - **First confirming observable [2026-11]:** Q2 commentary keeps security as the fastest of the three pillars (Q1 rank: security, then Search & AI, then observability) with another named public-sector or Fortune-50 SIEM displacement; CISA agency-add count is the leading indicator.
  - **Falsifier:** PANW, CRWD, or Microsoft bundle SIEM to effectively zero at the accounts Elastic is winning, or Elastic's next two quarters stop calling security the lead growth vector. Same condition as → LOW.

- **The AI narrative is being sold on annual commits; the consumption canary is dead.**
  - **Consensus:** 37% AI attach plus annual Elastic Cloud +27% equals AI converting to usage, and cRPO/RPO acceleration (20%/27%) is the leading indicator that consumption will follow.
  - **Variant:** Elastic Cloud splits into two meters with opposite information content. Annual Elastic Cloud ($185M, +27%, 39% of revenue) is pre-committed consumption against multi-year deals, which is exactly what a sales-capacity ramp plus FY26 commitment conversion produces. Monthly Elastic Cloud ($50M, +1%, 10% of revenue) is the uncommitted, SMB-and-self-serve meter that would inflect first if developers were standing up RAG and agent workloads on Elasticsearch without a six-month enterprise cycle. Management told Citi the monthly line 'remained roughly flat' and that they 'expected it to remain flat'. Net expansion at 111% (four-quarter trailing, down a point) is the cohort scoreboard that elite cloud software (Datadog historically >120%, Snowflake >130%) does not print. Multi-year RPO can be duration, or it can be pull-forward of dollars that would have been spent anyway; monthly cloud is the discriminant.
  - **First confirming observable [2027-02]:** Q3/Q4 FY27 monthly Elastic Cloud prints mid-teens or better and NER prints ≥114%, which would mean the FY26 commitments are being consumed rather than merely booked. H2 is when management has already said total and sales-led growth trough-to-peak inside the year.
  - **Falsifier:** monthly Elastic Cloud stays ~flat through FY27 Q4 and NER stays in the 110–112% band while sales-led still 'accelerates' on mix. Same condition as → CLOSE.

- **'Search AI Company' is a three-front war Elastic does not win on any single front, and the +19% print did not repeal that.**
  - **Consensus post-print:** Gartner Leader in Observability (third year), IDC MarketScape Leader in SIEM, Forrester Strong Performer in XDR, Columnar Mode plus native Prometheus/PromQL closing the metrics gap, Deductive AI ($85M, ~$1M ARR) buying an AI-SRE harness, so the platform story is now complete.
  - **Variant:** Datadog still grows roughly twice as fast in observability with a cleaner cloud-native UX; OpenSearch is AWS's fork of Elasticsearch 7.10, sitting on the same distribution Elastic cannot tax; greenfield vector is being won by specialists and by databases that added an index (MongoDB Atlas, pgvector); Columnar Mode is technical preview catching up to a metrics market Prometheus and Datadog already own, and Deductive is a $1M-ARR tuck-in against Resolve AI-class natives. 111% NER versus that peer set is the outside view: land-and-expand is working in the $100k+ cohort (now 90% of sales-led subscription) but not at compounder rates. Jack-of-all-trades is not a moral failing, it is the industrial organisation of a datastore that can be pointed at three TAMs and is pointed at all three because none of them, alone, pays a $10B software multiple at 15% growth.
  - **First confirming observable [2027-05]:** FY27 exit with NER ≥115% and observability commentary that Columnar Mode GA is taking share in metrics (not just logs) against a named incumbent, which would be the first evidence the third pillar is more than a slide.
  - **Falsifier:** FY27 total growth stays ~15% and NER stays ~110–112% with observability still the laggard of the three. Same condition as → CLOSE.

## Outstanding Questions

- **Does monthly Elastic Cloud stay a rounding error, or is it the lagging print of a consumption cycle that annual commits have already prepaid?** Management's own split says annual cloud +27% and monthly +1% in the same quarter, with monthly 'expected to remain flat'. If RAG and agent workloads were converting, the uncommitted meter should move before, or at least with, the committed one. The answer is in the Q2–Q4 FY27 cloud mix table, not in the AI-attach percentage. A monthly line that is still ~$50–55M by Q4 FY27 while 40%+ of the $100k cohort is 'using AI' is the cleanest tell that attach ≠ usage.

- **What is security as a percentage of revenue, and is the CISA channel a one-contract story or a federal distribution system?** Elastic will not disclose solution mix. Q1 ranking was security, then Search & AI, then observability; CISA SIEM-as-a-service was $26M over twelve months as of the Q4 FY26 call and is still adding civilian agencies; FedRAMP High unlocked a large public-sector displacement that migrated in under a month. Without mix, we cannot size whether security is 20% of the company growing 30%, or 40% of the company growing 20%, and those two geometries are different stocks. Agency-add count on CISA plus any second named civilian or DoD SIEM displacement in FY27 H1 would answer it; silence through two more prints would keep it as colour.

- **Is OpenSearch a contained fork or a permanent ceiling on Elastic Cloud take-rate inside AWS?** The 2021 SSPL/Elastic License change forced AWS to fork Elasticsearch 7.10 into OpenSearch (now a Linux Foundation project); Elastic added AGPLv3 in September 2024 and can again call itself open source. Five years on, Amazon OpenSearch Service is the default 'search and log analytics' checkbox on AWS, Elastic Cloud is a marketplace alternative AWS has every incentive not to promote, and the core inverted-index technology is no longer proprietary. The question is whether proprietary layers (ES|QL, ELSER/Jina first-party models, Attack Discovery, document-level security, serverless, air-gap) recreate a paid moat on top of a forked core, or whether AWS keeps winning the 'good enough, already on the bill' buyer. A disclosed AWS-marketplace attach rate, or management commentary that OpenSearch is losing bake-offs on hybrid retrieval, would move this; continued silence plus monthly-cloud flatness would not.

- **Does Columnar Mode actually take metrics share, or is it a logs company adding a storage format?** Elastic's observability franchise is log analytics; metrics and traces have historically sat in Datadog, Dynatrace, Prometheus, and (inside PANW) Chronosphere. Columnar Mode claims ~3 bytes per metric sample versus 'double-digit bytes' previously, native Prometheus/PromQL, and a seven-figure insurance-company expansion that consolidated metrics/traces onto an existing Elastic security deployment. Technical preview is not a revenue line. GA timing, a named metrics displacement versus Datadog or Prometheus-at-scale, and any observability growth-rate comment that is no longer 'third of three' are the tests; a year of preview-plus-migration-tooling commentary without mix inflection is the fail.

- **Can a 7% June restructuring plus $500M of buybacks plus a sales-capacity ramp all be true at once without the growth-to-margin pivot being the real strategy?** Q1 took $20M of restructuring charges (another $2–5M guided), paid $13M of that in cash, bought back $40M at a $49.71 average (well), and is still adding ramped sellers into the largest sales-capacity year in recent history, aiming at 20%+ sales-led and ~25% non-GAAP operating margin by FY29. That mix is either disciplined (cut the unproductive layer, fund the enterprise motion, retire shares below intrinsic) or an admission that the TAM at 15% is what it is and the stock is now a margin story. Rule of 40 on the FY27 guide is ~37 (15.2% growth + 21.5% adj. FCF margin), not yet 40. Two more quarters of sales-led ≥17% with operating margin moving toward 19.4% would support the 'both' reading; sales-led stalling while margin overshoots would confirm the pivot.

- **Is 111% NER a trailing artefact of slower FY26 or the new run-rate of a three-product company that cannot expand like a single-product leader?** Management says the four-quarter trailing construction means NER will inflect within four quarters as constant-currency growth accelerates through FY27, and that the AI-using slice of the $100k cohort has 'higher growth propensity'. Elite software at this scale that is actually cross-selling three products prints 120%+. The $100k cohort is now 90% of sales-led subscription (from 87%), so the expansion math is concentrated in accounts that should be the easiest to land-and-expand. NER still at 110–112% by Q4 FY27, after a year of 37%→higher AI attach, would mean the attach is not expanding wallets.

- **Where does Elastic sit in the vault's security-platform race, and does a live PANW holding want this as a complement or a price-umbrella leak?** [[Theses/PANW - Palo Alto Networks]] already lists Elastic next to Microsoft Sentinel and CrowdStrike LogScale as the cheaper alternative that makes XSIAM's $1M+ autonomous-SOC pricing hard to defend if ROI on analyst-headcount is not proven. [[Theses/CRWD - CrowdStrike Holdings]] LogScale is the ingest-side competitor with a single-agent distribution Elastic does not have. Elastic's counter is self-managed/air-gap/FedRAMP High plus resource-based pricing at high TB/day, which is a different buyer (sovereign, public sector, regulated, cost-sensitive logs) than the Fortune 500 CISO running both PANW and CRWD. The IC question is whether Elastic's SIEM wins are incremental TAM or a ceiling on PANW/CRWD SIEM ASPs in the accounts that look at both. A year of CISA-plus-regulated wins that never show up in PANW or CRWD commentary is complement; a year of bake-off losses disclosed on PANW/CRWD calls is leak.

- **Deductive AI at ~$1M ARR for up to $85M: is this how Elastic buys agentic SRE, or is it how it admits it could not build the investigation loop?** Keep Alerting (alert correlation) plus Deductive (RL harness over code, telemetry, Slack/PagerDuty/ServiceNow) is two acquisitions in fourteen months assembling an AI-SRE rather than shipping one. Resolve AI-class natives are capitalised at >$1B. Integration into Elastic Observability is promised, not dated. If Deductive's investigation engine is not in a GA observability SKU with a disclosed attach by FY27 Q3, it is a press-release option on a category Elastic does not own.

## Business Model & Product Description

Elastic sells subscriptions to a datastore and to three solutions built on it. The datastore is Elasticsearch: a distributed inverted index, originally Apache-licensed, that Shay Banon built so his wife could search recipes, which then became the default engine under a generation of logs, clickstreams, and application search because it made unstructured text queryable at interactive latency without a schema-first warehouse. The company went public in 2018, relicensed the core from Apache 2.0 to SSPL plus Elastic License in January 2021 to stop AWS selling 'Amazon Elasticsearch Service' on the Apache code, watched AWS fork 7.10 into OpenSearch, and in September 2024 added AGPLv3 so it could again call the project open source. Paid differentiation now lives in the layers above the fork point: ES|QL, first-party embedding and reranker models (ELSER, Jina On-Prem), VectorDB index mode and auto-calibration, Attack Discovery, document-level security, serverless, and the air-gapped/self-managed distribution that SaaS-only observability and SIEM vendors cannot serve.

Think of Elasticsearch as a library catalogue that also stores the books, the CCTV footage of who read them, and the alarm log of who tried the fire door, and that answers a single question spanning all three without an ETL job. Datadog is a purpose-built control room for cloud metrics; Splunk was a specialised log warehouse with a tax on every extra box of paper; Pinecone is a specialist card catalogue for vectors only. Elastic's bet is that the catalogue, the books, and the alarms should share an index, because the investigation (SRE or SOC) and the agent (RAG) both fail when the joins are someone else's problem.

**Revenue architecture (Q1 FY27, quarter ended 31 July 2026):**

| Line | $m | % of revenue | YoY |
|---|---|---|---|
| Annual Elastic Cloud | 185 | 39% | +27% |
| Monthly Elastic Cloud | 50 | 10% | +1% |
| Total Elastic Cloud | 235 | 49% | +20% |
| Other subscription (self-managed / annual) | 214 | 45% | +11% |
| Total subscription | 449 | 94% | +15% |
| Services | 29 | 6% | +10% |
| **Total** | **478** | **100%** | **+15%** |
| *Sales-led subscription (subscription minus monthly cloud)* | *399* | *83%* | *+18% / +17% CC* |

Sales-led subscription is the internal operating metric: it strips the monthly cloud self-serve tail so the number tracks the enterprise motion Elastic has been restaffing for two years after a segmentation change. The $100k+ ACV cohort is now 90% of that sales-led line (from 87% a year ago), 1,800+ customers versus 1,720 in Q4 FY26 and 1,550 in Q1 FY26, with the quarter the largest sequential net-add on record (>80). FY26 closed with 240+ customers above $1M ACV and ~24,000 total customers. Net expansion 111%. cRPO $1.153B (+21% / +20% CC); RPO $1.854B (+27%); deferred revenue $884M (+17%).

**Three solutions, one store (mix undisclosed; Q1 growth rank security > Search & AI > observability):**

1. **Search & AI.** Hybrid lexical-plus-vector retrieval, first-party models, Agent Builder (agents on data in Elasticsearch with human-in-the-loop approvals and agent observability), document-level security. This is the 'context layer' pitch: pre-compute retrieval so the LLM is not sifting petabytes per call. Competes with Algolia/Coveo in classical search, with Pinecone/Weaviate/Qdrant/MongoDB Atlas in vectors, with Azure AI Search and Google's agent platform in hyperscaler-native retrieval.

2. **Observability.** Historically logs; now logs plus a metrics catch-up (Columnar Mode technical preview, native Prometheus/PromQL, Kubernetes agentic investigations) plus Deductive AI (closed 24 Aug 2026) for RL-based root-cause investigation that pulls code, Elastic alerts, Slack, PagerDuty, and [[Theses/NOW - ServiceNow|ServiceNow]]. Competes with Datadog, Dynatrace, New Relic, Cisco/Splunk, and PANW's Chronosphere. Gartner Leader for observability platforms, third consecutive year.

3. **Security.** SIEM + XDR + Attack Discovery (autonomous alert-to-attack triage, 'Alert Zero') + endpoint (AV-Comparatives 14 months at 100% detection). Resource-based pricing rather than ingest tax. Self-managed, serverless, FedRAMP High, CISA SIEM-as-a-service. Competes with Splunk Enterprise Security, Microsoft Sentinel, PANW XSIAM, CrowdStrike LogScale/Falcon, Google SecOps. IDC MarketScape Leader for worldwide SIEM 2026; Forrester Strong Performer for XDR.

Deployment is the unfashionable moat: commercial cloud, customer-managed, air-gapped, Google Distributed Cloud OEM, NVIDIA/Dell AI Factory, OpenAI collaboration for governed enterprise context. Kulkarni's point on the call is that regulated and sovereign buyers (banking, telco, international, federal) want operational sovereignty, not only data residency, and that very few of the cloud-native observability and SIEM vendors can put the same product in an enclave. That is a real distribution fact; it is also the reason the company will never look as 'clean SaaS' as Datadog on mix or gross margin.

**Unit economics and capital.** Non-GAAP subscription gross margin 81%, total 77% (GAAP total 74.5%, down from 76.7%: subscription COGS +32% against revenue +15%, the cloud-mix tax). Non-GAAP operating margin 16.2% in Q1 against ~19.4% FY27 and a ~25% FY29 target. Stock-based compensation $75M in the quarter (~16% of revenue), which is why GAAP operating margin is −5% and why non-GAAP earnings of $0.70 on $478M of sales is not a GAAP profit. Adjusted FCF $143M in Q1 (30% margin) after adding back $12M of interest and despite $13M of restructuring cash; FY27 adj. FCF margin guided 21.5% (~$430M). Cash, cash equivalents and marketable securities $1.461B; long-term debt $571M; $500M buyback (Oct 2025) is $380M used, 5.2M shares, Q1 slice $40M at $49.71. Ash Kulkarni has been CEO since January 2022 (ex-Google, Citrix); Shay Banon is founder-CTO; Navam Welihinda is CFO. Julia Liuson (former President, Microsoft Developer Tools) nominated to the board as Karen Marquez/Moroney steps off.

## Industry Context

The industry Elastic actually occupies is not 'cybersecurity' or 'observability' or 'search'; it is the contest for which store sits under the agent's context window and under the SOC/SRE investigation. Three adjacent industries are consolidating onto that store, and each has a specialist incumbent Elastic has to displace rather than a greenfield it owns.

**Search / retrieval.** Pre-LLM, Elasticsearch won application search and log search because inverted indexes beat relational `LIKE` and beat Hadoop for interactive latency; Solr was the open-source peer, Algolia the SaaS specialist. Post-LLM, the contested object is the retrieval layer for RAG and agents: dense vectors plus sparse/lexical hybrid plus metadata filters plus access control. Pure-play vector databases won 2023–24 mindshare (Pinecone the category brand); every operational database then added an index (MongoDB Atlas, pgvector, Redis, OpenSearch k-NN). Elastic's claim is that hybrid search at petabyte scale with production security is a different product from a managed HNSW index, and that the customer who already has logs and security events in Elasticsearch will not stand up a second store for embeddings. Bake-off evidence in Q1 (semiconductor knowledge agent versus pure-play vectors) supports the claim in accounts that already know Elastic; it does not speak to greenfield.

**Observability.** Datadog defined cloud-native metrics/APM/logs as a single product with a superior UX and has grown through the mid-20s while Elastic grew through the mid-teens. Splunk (Cisco) remains the legacy log standard in a large installed base that is being shopped. Dynatrace holds high-end APM. PANW's Chronosphere purchase is the security-platform attempt to occupy the same telemetry. Elastic's historical position is 'best logs, late on metrics'; Columnar Mode plus PromQL is the explicit attempt to stop losing the metrics-led RFP. OpenTelemetry is the interoperability solvent: it lowers switching costs in both directions, which helps Elastic enter Datadog accounts and helps Datadog enter Elastic log accounts.

**Security / SIEM.** The vault's sector map is a three-way platform race ([[Theses/PANW - Palo Alto Networks|PANW]] telemetry-breadth, [[Theses/CRWD - CrowdStrike Holdings|CRWD]] single-agent purity, Microsoft E3/E5 bundle) plus best-of-breed niches (Wiz, Zscaler, SentinelOne) and a dying ingest-tax SIEM class (Splunk, QRadar). Elastic sits in the last of those as the cost-and-sovereignty disruptor: resource-based pricing, self-managed parity, open detection rules, AI-SOC features (Attack Discovery) that are earlier than the 'cheap Splunk' reputation. [[Sectors/Cybersecurity]] already asks whether SecOps and ITOps observability converge; Elastic is the vendor for whom that convergence is not a $3.35B acquisition (Chronosphere) but the original architecture. The buyer Elastic wins is the public-sector, regulated, or cost-sensitive logs customer who will not pay Splunk ingest or Datadog's dual meter and who cannot put a SaaS-only SIEM in an air gap. The buyer Elastic loses is the Fortune 500 CISO already running PANW+CRWD who is consolidating toward a platform, not toward a datastore.

**Hyperscalers.** AWS OpenSearch is the structural disqualifier on the search layer: a fork of Elastic's core, native on the largest cloud, 'good enough' for a large fraction of log-and-search workloads, promoted by a vendor that also resells Elastic Cloud in the marketplace and has every reason to prefer the native SKU. Azure AI Search and Microsoft Sentinel are the bundle threat on retrieval and SIEM. Google Distributed Cloud OEM-ing Elastic is the counter-hyperscaler distribution, useful, not symmetric to AWS's fork.

**Pricing power.** Realised, not narrated: 111% NER is pricing-plus-volume expansion that is positive and not elite; GAAP gross margin is compressing as cloud mix rises; sales-led 18% with monthly cloud flat is mix, not a take-rate story. The $100k cohort taking 90% of sales-led is concentration of the motion that works, and a warning that SMB/self-serve (the historical open-source funnel) is no longer the growth engine. Switching costs on an Elasticsearch cluster at scale are high (re-index, re-instrument, retrain the SOC/SRE muscle memory); switching costs on a new RAG app are low, which is why the vector specialists still get the greenfield meeting.

Live-book transmission: PANW is a holding, and Elastic is already named in that thesis as the cheaper XSIAM alternative. A year of Elastic SIEM wins in public sector and regulated enterprise is not automatically PANW-negative (different buyer), but a year of Elastic showing up in PANW bake-off commentary as the cost lever on SIEM ASPs would be. CRWD LogScale is the closer ingest competitor; NET is same-sector adjacency (SASE/edge, not SIEM) with a weak competitive overlap. NOW is a Deductive integration surface (PagerDuty/ServiceNow in the investigation loop) and a CMDB-as-enterprise-memory rival to 'the index is the memory'. PLTR's Ontology is the other 'context layer' claim, scoped to operational decision objects rather than retrieval over unstructured estates.

## Key Metrics

**9 December review.** [ESTC price history](https://finance.yahoo.com/quote/ESTC/history/): USD 84.84 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/ESTC/financials/), twelve months to 2026-10-31: operating revenue USD 1.87bn, operating income USD 4.99m (0.3% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/ESTC/cash-flow/) was USD 367m on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | $8.5B | $99.91 close 28 Aug 2026 (+19.3% on the Q1 print); ~105.1M shares out; 52-week $42.05–$108 |
| EV / Revenue | 4.45 | EV $9.64B (cash $1.46B, debt $571M); TTM revenue ~$1.80B; FY27 midpoint $2.004B |
| Revenue Growth | +17.3% | Q1 FY27 $478M; FY27 guide 15.2% total, 17.4% sales-led; FY26 was $1.739B +17% |
| Gross Margin | 75.5% | Subscription nGAAP ~81%; GAAP GM −220 bps YoY on cloud mix (subscription COGS +32% vs revenue +15%) |
| FCF Yield | ~4.3% | Q1 adj. FCF $143M (30% margin, includes $13M restructuring cash); FY27 adj. FCF margin 21.5% ≈ $430M |
| nGAAP op. margin | 16.2% Q1 → ~19.4% FY27 | FY29 target ~25%; GAAP OM −5% Q1, guided positive from Q2 |
| NER | 111% | Four-quarter trailing; 112% prior quarter; $100k+ cohort is 90% of sales-led |
| cRPO / RPO | $1.15B / $1.85B | +21% / +27% YoY; second consecutive quarter of ~20% CC cRPO |
| nGAAP EPS | $0.70 Q1 / $3.29–3.37 FY27 | Beat $0.58; Street target $100.89 (31 analysts, Buy) now equals the price |
| SBC | $75M in Q1 (~16% of rev) | The GAAP/non-GAAP bridge; diluted nGAAP share count guided 108.5–109.5M for FY27 |

## Bull Case

At $84.84 on 8 December versus $99.91 at the August print, unchanged per-share earnings would reduce the multiple by ~15%. The FY27 $3.29–3.37 EPS range in the historical table is not a current estimate; using its midpoint solely as a sensitivity gives ~25.5×.

H2 FY27 does what management has been signalling since the October 2025 analyst day: sales-led subscription compounds through 18% toward the 20%+ medium-term target as FY26 multi-year commitments convert, the $100k cohort (90% of sales-led) keeps adding at the Q1 record pace, and NER inflects off 111% as the four-quarter window rolls over the slower FY26 prints. Monthly Elastic Cloud breaks out of the +1% stall as RAG and agent workloads that were committed in FY26 are actually consumed, which is the print that turns '37% using AI' from a feature-flag into a usage cycle. Security stays the fastest pillar on CISA agency-adds plus a second regulated-industry SIEM displacement, and Columnar Mode plus Deductive move observability off 'third of three' by taking a named metrics or AI-SRE bake-off from Datadog or a Prometheus estate. Non-GAAP operating margin prints through 19.4% toward the FY29 ~25% with Rule of 40 crossing 40 on 18%+ growth and 22%+ FCF margin. In that world the $10.5B / 4.8× FY27 sales box is the mid-teens-SaaS derating of a company that is no longer mid-teens, and a re-rating toward 7–8× forward sales on a $2.4–2.6B FY28 would be $16–20B of equity, roughly 50–90% upside, with the retrieval-layer narrative providing the duration the multiple needs. Buybacks at $50 against a $100 stock are already a completed capital-allocation win; remaining $120M of the $500M authorisation is optional.

What has to go right: (1) monthly cloud inflects, (2) NER ≥115% by FY27 exit, (3) security mix stays the lead vector without a hyperscaler bundle response, (4) Columnar Mode is GA and sold, (5) OpenSearch does not take the AWS-native retrieval default as agents scale.

## Bear Case

A buyer can run more searches but spend the savings from better indexing elsewhere, particularly when the cloud platform also sells the data store. A security contract signed upfront is not equivalent to organic expansion in monthly cloud consumption.

The +19% print was a duration re-rate on a 60-basis-point raise, and the stock at $100 is the consensus target for a 15% grower with 111% NER and a forked core. Monthly Elastic Cloud at +1% is the tell that AI attach is not usage; annual cloud +27% and RPO +27% are the tell that a restaffed enterprise sales force is pulling multi-year dollars forward, which is what Salesforce and every other sales-led software company have always been able to do in a good Q1 and which creates an FY28 air pocket if consumption does not follow. OpenSearch remains the AWS default, Datadog remains the observability default, PANW/CRWD/Microsoft remain the security-platform default, and Elastic remains the datastore you already have that can also do the other two jobs 'well enough' until a specialist or a bundle makes 'well enough' look expensive on a bake-off. GAAP gross margin is already compressing on cloud mix; SBC at 16% of revenue means the non-GAAP 19.4% operating margin is not a GAAP profit engine; the 7% June cut plus a sales-capacity ramp is the classic late-SaaS shape of a company managing to a Rule of 40 it has not yet earned. [G-10] base rates: few firms hold 20% revenue CAGR once they are past $1.5B, and the inside view ('this time the retrieval layer is different') is exactly the story every mid-cap software name is telling in 2026. In that world the stock is a 3–4× sales mid-teens compounder, which on $2.0B of FY27 revenue is $6–8B of equity, 25–40% downside from $10.5B, with a path to the $42 52-week low if NER rolls over and the H2 acceleration the guide embeds does not show up. The single most expensive error is treating three contestable product lines as a layer monopoly because they share an index.

## Catalysts

HIGH was not met on the latest print: 19% sales-led growth versus ≥20% and ~111% expansion versus ≥115%. The ≤5% monthly cloud branch of LOW needs evidence through Q3 and the four-quarter NER branch has its own timing; current total growth of 17% is above the ≤13% CLOSE threshold. Monitor actual drawdown of contracted spend.

- **22 Sep 2026: metrics / observability webinar.** Product check on Columnar Mode, PromQL, Kubernetes investigations. Marketing if no customer metrics; material if a named metrics displacement is shown.
- **16 Oct 2026: Q2 quiet period starts.**
- **Late Nov / early Dec 2026: Q2 FY27 earnings (quarter ends 31 Oct).** First test of whether sales-led holds ≥17% CC, whether monthly cloud is still ~flat, whether NER has stopped going down, whether the H2 acceleration story is still intact. Highest-leverage print of the year after Q1's re-rate.
- **Q3 FY27 (ends 31 Jan 2027) / Q4 (ends 30 Apr 2027).** Management has already said Q4 is the highest YoY growth quarter in the year; that is the acceleration the $100 price embeds. A Q3 that does not step up makes Q4 a binary.
- **Deductive AI GA inside Elastic Observability (undated, watch FY27 H1 commentary).** Integration of the RL investigation harness; absence through Q3 is a negative.
- **CISA / public-sector follow-through.** Agency-add count and any second named federal SIEM displacement; FedRAMP High is already used as a win condition.
- **Negative:** any OpenSearch feature-parity claim on hybrid retrieval from AWS, a Datadog or PANW SIEM bundle move aimed at Elastic's cost buyers, or a guide that does not raise sales-led after a beat (the Q1 pattern was a small raise on a large beat; repeating that at $100 is a sell-the-news setup).

## Risks

**Thesis risks (the case is wrong):**
- Retrieval is not a durable layer: models get cheaper long-context, hyperscalers ship 'good enough' RAG on OpenSearch/Azure AI Search, and Elastic's 37% AI attach never becomes consumption (monthly cloud stays flat, NER stays ~111%).
- Security is a feature of a logs company, not a SIEM franchise: PANW XSIAM, CRWD LogScale, and Microsoft Sentinel take the accounts Elastic is winning on cost once those vendors decide to price for it.
- Observability metrics never attach: Columnar Mode stays preview, Deductive stays a $1M tuck-in, Datadog's lead does not narrow.
- OpenSearch plus the 2021 licence scar permanently caps Elastic Cloud take-rate on AWS, which is still where most new workloads start.

**Position risks (the case can be right and the stock still falls):**
- Multiple already at Street target after +19% in a day; 4.8× FY27 sales is not a distressed entry on 15% growth, so a miss versus the embedded H2 acceleration derates hard.
- SBC ~16% of revenue and a $571M notes stack: GAAP profitability is guided, not demonstrated as a cash-earnings story independent of buybacks.
- Software factor / rates / 'SaaS reset' beta: ESTC traded $42 in the last twelve months on the same business; the 52-week range is the position-risk distribution.
- Live-book correlation: a PANW or CRWD platform-win cycle that includes SIEM consolidation is optically negative for ESTC even if Elastic's sovereign/cost buyer is untouched.

## Conviction Triggers

- **→ HIGH if:** FY27 sales-led subscription growth exits ≥20% constant currency AND monthly Elastic Cloud is growing ≥15% YoY AND NER prints ≥115%, with security still the lead pillar. That would be consumption plus expansion plus mix, not just a sales-capacity beat, and would put the retrieval-layer claim on the P&L rather than the call.
- **→ LOW if:** monthly Elastic Cloud remains ≤5% YoY through Q3 FY27 while AI-attach commentary continues, OR NER prints ≤110% on a four-quarter basis after two more quarters of 'acceleration', OR management stops ranking security as the fastest solution. Any one is enough: the first is the consumption falsifier, the second is the expansion falsifier, the third is the mix falsifier.
- **→ CLOSE if:** FY27 total revenue growth is guided or printed ≤13%, OR monthly Elastic Cloud is still ~flat at FY27 year-end with NER still in the 110–112% band, OR AWS OpenSearch (or Azure AI Search) is cited by management as winning hybrid-retrieval bake-offs Elastic used to win. That combination is the jack-of-all-trades endgame: a 15%-to-low-teens fade on a forked core, at which point the $10.5B box is a mid-teens software residual and we do not need a draft to track it.

## Mental Models

- **Models applied:** [[Mental Models/Generalist - Overview]] · [[Mental Models/Lens - Automation & AI Readiness]] · [[Mental Models/Lens - Value Layer Monopoly]] · [[Mental Models/Lens - Management and Culture]] (no matching `Industry -` file for software/cyber; [[Sectors/Cybersecurity]] used as the industry map)
- **Triggers that fired:**
  - Generalist [G-6] · software-like monopoly characteristics — hypothesis: Elasticsearch has low marginal cost and high switching costs at cluster scale, but the 2021 fork plus three-front competition mean this is oligopoly-contestable, not monopoly; pricing power (111% NER, compressing GAAP GM) does not yet match the 'infinite ROIC' shape the model describes.
  - Generalist [G-7] · ROIIC × runway — hypothesis: the new-mine pipeline is retrieval-for-agents plus cost-at-scale SIEM plus metrics; the existing mine (logs/search) still funds the company; the question is whether incremental sales capacity and Deductive/Jina/Columnar spend earn above cost of capital, which 111% NER and +1% monthly cloud currently argue they have not, yet.
  - Generalist [G-10] · base rates / outside view — hypothesis: sustained 20%+ revenue CAGR at $1.8B+ is rare; the 15% print with a promise of H2 acceleration is the inside view that has to beat this distribution, not the default.
  - Generalist [G-12] · cohort economics — hypothesis: the $100k+ cohort (90% of sales-led, record net-adds, 37% AI attach) is the value-determinative slice; NER 111% on that slice is the retention-curve read, and it is closer to 'leaky expansion' than to negative churn.
  - Generalist [G-13] · expectations investing — hypothesis: $99.91 versus $100.89 PT after a ~$12M FY raise means the price embeds the 20% sales-led / AI-context endgame; the mispriced variable at $84 was duration, at $100 it is whether H2 acceleration is real.
  - Automation & AI Readiness · Lens B (vendor of the context/retrieval layer) — hypothesis: Strong-to-weak fit. Execution-path presence is real for search and SIEM (queries and detections run on the store); the semantic layer is an index plus models, not an ontology of decisions (contrast [[Theses/PLTR - Palantir|PLTR]] / [[Theses/NOW - ServiceNow|NOW]] CMDB). Wrapper-risk is the vector-DB and long-context-model threat. Evidence quality is mixed: 37% attach is a number, monthly cloud is the contradictory number.
  - Automation & AI Readiness · Lens C (moat / data flywheel) — hypothesis: Weak fit. Usage does improve relevance (search) and detections (security), but the same data can sit in OpenSearch or a warehouse; the flywheel is not proprietary in the way a Threat Graph or a CMDB is.
  - Value Layer Monopoly §1 · layer identified — hypothesis: the candidate layer is 'production retrieval / investigation store for unstructured + vector + telemetry data'. Non-rivalry: yes (software). Network effects: weak (no two-sided market; more users do not make the next user's index better except via generic model training). Interface/standard control: no (OpenSearch, OpenTelemetry, PromQL, AGPL). Switching costs: high for existing clusters, low for new RAG apps. Fit: WEAK, not STRONG.
  - Value Layer Monopoly §2 · disqualifiers — hypothesis: falling switching costs / commoditising layer (open-source fork + open standards) is the live disqualifier; jack-of-all-trades is the diversification anti-signal (three functions, none dominated). Layer-renter risk versus AWS on the OpenSearch path.
  - Value Layer Monopoly §3 · AI overlay — hypothesis: mixed. Retrieval infrastructure should concentrate as agents scale (moat-widening if Elastic owns it); application-layer search/SIEM/observability SKUs are dissolving (moat-narrowing). Elastic is trying to be the toll-collector and is currently still one of the challengers.
  - Management & Culture [MC-1]/[MC-8] · optionality feed vs psychosis gate — hypothesis: the feed exists (retrieval-for-agents, columnar metrics, AI-SOC). The psychosis gate fails post-print: the market just paid $100, not $42, for that pipeline, so culture-as-optionality-capture is not a mispricing edge here. Revealed behaviour (7% restructure, buybacks at $50, sales-capacity add, Shay as CTO / Ash as operator CEO) is competent capital allocation [G-8], not a regime-change alpha event.
- **Disconfirming check:** the models that agree (Lens B 'context vendor', [G-6] software characteristics, VLM 'retrieval layer') are exactly the bullish cluster the READING PROTOCOL says to distrust. The adversarial outside view is [G-10] fade-at-scale plus VLM §2 (fork + no standard control) plus [G-12] 111% NER plus [G-13] price-already-embeds-it plus the single falsifying datapoint of monthly Elastic Cloud at +1%. That datapoint is already on the table; HIGH requires it to invert.

## Related Research

- [[Sectors/Cybersecurity]]
- [[Sectors/Enterprise Workflow AI & Automation]]
- [[Macro & Technology/Agentic Internet]]
- [[Theses/PANW - Palo Alto Networks]]: XSIAM vs cheaper SIEM (Elastic named); Chronosphere observability adjacency
- [[Theses/CRWD - CrowdStrike Holdings]]: LogScale / Falcon SIEM-and-XDR competitor; single-agent distribution Elastic lacks
- [[Theses/NET - Cloudflare]]: same-sector adjacency (edge/SASE), weak product overlap; agentic-traffic context
- [[Theses/NOW - ServiceNow]]: CMDB as enterprise memory versus the index as memory; Deductive investigation loop lands in ServiceNow
- [[Theses/PLTR - Palantir]]: Ontology as the other context-layer claim, scoped to operational objects rather than unstructured retrieval
- [[Research/2026-10-06 - NET - Cloudflare AI Search Starts Billing November 1 - news]] — Cloudflare AI Search: free-tier, self-serve hybrid retrieval aimed at greenfield RAG; 1M files/instance (500K hybrid); keyword engine "has limits" at large stores

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap $8.1B→$8.3B (+2.9%); FCF Yield ~4.5%→~4.4% (-0.10pp). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap $8.5B→$8.1B (-4.2%); FCF Yield ~4.3%→~4.5% (+0.20pp). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261217-013644).md]]

### 2026-11-26
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: FCF Yield ~4.1%→~4.3% (Δ0.22). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield ~3.8%→~4.1% (Δ0.3). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap $9.5B→$9.2B (Δ-3.6). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap $11.2B→$9.5B (Δ-15.2). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap $10.3B→$11.2B (Δ8.7). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield ~3.6%→~3.4% (Δ-0.21). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap $9.7B→$9.8B (Δ0.6). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: FCF Yield ~3.7%→~3.6% (Δ-0.1). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261008-014025)]]



### 2026-09-30
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap $8.9B→$9.5B (Δ7.1). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20260930-003639)]]

### 2026-09-17
- Numbers refresh: 5 metrics updated, 0 material. Largest Δ: Market Cap $10.5B→$8.9B. Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20260917-005936).md]]
### 2026-08-29
- Initial thesis created. Conviction: low — retrieval-layer and cost-at-scale-SIEM mechanisms are real (37% AI attach, CISA, FedRAMP High, hybrid-search bake-off wins) but do not survive the bear: monthly Elastic Cloud +1% is the consumption falsifier already blinking, 111% NER is not compounder-grade, OpenSearch/DDOG/PANW-CRWD-MSFT contest every front, and the +19% print put the stock on the $101 Street target so [G-13] duration is no longer the mispriced variable.

### 2026-10-06
- [[Research/2026-10-06 - NET - Cloudflare AI Search Starts Billing November 1 - news]]: weak — another free-tier, self-serve hybrid retrieval option aimed at the greenfield RAG slot ("vector specialists still get the greenfield meeting"); published limits (1M files/instance, 500K with hybrid; keyword engine limits at large stores) do not contest the petabyte-scale hybrid search + document-level security edge — low-end pressure, none on the core — conviction unchanged (low).

### 2026-12-09
- Underwriting review: enterprise bookings support sales execution, not yet the stated expansion/retrieval trigger — conviction unchanged.

### 2026-12-31
- Numbers refresh: 3 metrics updated (3 FMP), 0 material. Largest Δ: EV / Revenue 5.14→4.45 (-13.5%). Snapshot: [[_Archive/Snapshots/ESTC - Elastic (pre-numbers 20261231-013433)]]
