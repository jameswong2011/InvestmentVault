---
publish: true
date: 2026-12-09
tags: [thesis, sector/cybersecurity, SAIL]
status: draft
conviction: medium
sector: Cybersecurity
ticker: SAIL
source: https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm
key_metrics_last_refreshed: 2026-12-31
---

# SAIL - SailPoint

## Summary

SailPoint retained Nelnet through a cloud migration and lost Microsoft through one. Both customers wanted to stop maintaining IdentityIQ; one moved its access policies onto SailPoint's cloud, the other rebuilt those policies in Entra and reported more than $1.5m in annual savings. The installed base thus has two opposing economic properties: the application roles, exceptions and audit history are expensive to reconstruct while the system is running, but once the customer has budgeted for a migration the incremental cost of considering another supplier falls. We would underwrite the independent franchise where one business process crosses several vendors and a named owner must reconcile permissions across them; we would give little credit for employee provisioning, a Microsoft-heavy directory or a privileged-account inventory in isolation. Cloud demand is real ($170m of the $175m increase in total ARR from January to October appeared in SaaS), but at 11.5× guided FY27 sales we need to earn a return on the price paid today. The outstanding evidence is how much a customer spends after it is free to decline the new agent suite: the typical contract lasts three years, whereas the first full quarter of the new suites ended in October. [Nelnet](https://www.sailpoint.com/customers/nelnet) · [Microsoft's replacement account](https://www.microsoft.com/en/customers/story/1805346232767723893-microsoft-microsoft-entra-id-governance-other-en-united-states) · [10-K, customer contracts](https://www.sec.gov/Archives/edgar/data/2030781/000203078126000003/sail-20260131.htm)

## Key Non-consensus Insights

- **The second invoice matters more than the agent count.**
  - **Consensus:** BMO's question on the December call captured the expectation behind the earnings-day rally: if AI is incremental, why has total annual recurring revenue (ARR) growth stayed near 25% for three quarters?
  - **Variant:** An upgrade can move an existing contract into the AI category while increasing the invoice by only a fraction of its value. Management reported close to 30% higher pricing on a like-for-like upgrade; the investment question is whether the customer pays that premium again when the first contract renews, independent of user growth or a cloud migration.
  - **First confirming observable [2027-03]:** In the FY27 results, look for expansion by existing cloud customers and net retention above October's 113%, rather than relying on a rise in AI-classified ARR.
  - **Falsifier:** Net retention below 110% for two quarters while AI-classified ARR rises would suggest the category is growing faster than customers' willingness to spend.

- **A governance vendor can lose the session and still win the contract.**
  - **Consensus:** SailPoint names Palo Alto Networks (CyberArk) and Microsoft as competitors in its annual filing; the portfolio's PANW thesis assumes customers can consolidate identity with security operations.
  - **Variant:** Palo Alto already sells Idira IGA, so a customer can separate the people who approve and enforce access without buying two vendors. SailPoint must win on the cost and quality of reproducing cross-application policies, not on an assumed regulatory requirement for supplier independence. The valuable evidence is a paid standalone renewal at an enterprise already buying a rival platform, not a competitive feature checklist.
  - **First confirming observable [2027-03]:** Seek two buyer references in which a Microsoft or CyberArk customer renewed SailPoint for cross-application governance after evaluating bundled controls; ask what the auditor actually required.
  - **Falsifier:** Three independently documented large-account replacements where the incumbent platform passes the same audit without a standalone governance renewal.

- **Cloud conversions explain less of current growth than the SaaS label suggests.**
  - **Consensus:** Analysts explicitly test management's assumption that roughly 10% of the remaining on-premises ARR base migrates each year; existing contracts moving to cloud make SaaS growth a poor proxy for new demand.
  - **Variant:** The CFO attributed fewer than four points of total ARR growth to migrations and reported over 30% SaaS ARR growth excluding converted on-premises ARR. That narrows the conversion objection, though it does not separate new logos from repricing, upsells or acquired capabilities.
  - **First confirming observable [2027-03]:** Request the same ex-conversion bridge on the restated currency basis, alongside net-new ARR and expansion from customers already on SaaS.
  - **Falsifier:** Ex-conversion SaaS ARR growth below 20% for two consecutive quarters, particularly if the headline rate stays strong.

- **The forced reimplementation is the competitive event.**
  - **Consensus:** Cantor Fitzgerald's December call question framed the remaining on-premises base as a migration-rate variable; management assumes roughly a tenth migrates annually. That framing asks how quickly contracts convert, before asking who gets to keep them.
  - **Variant:** Once the customer must remap custom rules, recertify ownership and run parallel controls, part of the switching cost that protects IdentityIQ has already been committed. Nelnet's 2024 decision and Microsoft's opposite decision identify a plausible dividing line: retention should be better where the enterprise values reusable cross-system policy more than it values eliminating custom work.
  - **First confirming observable [2027-03]:** For the next disclosed migration cohort, seek the denominator of all contracts opened for cloud review, including competitive losses, and compare decisions at heterogeneous versus predominantly Microsoft estates.
  - **Falsifier:** Similar conversion win rates and comparable net price increases across both groups would weaken the proposed segmentation; management's observed uplift on successful conversions alone cannot settle it.

## Outstanding Questions

- When a customer moves to the AI suite, how much spend is a new module, how much is the old contract under a new classification and how much is increased identity coverage? Ask for prior and current invoices for customers already on Identity Security Cloud, holding the population constant.
- Who actually signs off on retaining a separate governance platform at a Microsoft-heavy bank? Interview the identity architect and the audit owner separately; the first can identify technical overlap, the second can establish whether independent evidence was a purchasing requirement or merely a preference.
- Does an acquired discovery capability produce new paid policies or a longer inventory of unmanaged accounts? Ask an Entro customer for the proportion of discovered nonhuman identities with a named owner, an enforced expiry and a renewal price; inventory alone establishes neither control nor pricing power.
- What share of cash generation accrues to existing shareholders once grants are included? Reconcile annual diluted share growth, repurchases and equity compensation against free cash flow before treating adjusted operating margin as a shareholder return.

- Of IdentityIQ customers that actively considered cloud migration, how many chose Identity Security Cloud, another specialist, Entra or a deferral? Ask partners for completed and lost projects, including migration labour, repeat audit work and the number of custom policies actually reused. A win rate conditional on successful SailPoint conversions omits the denominator that matters.
- For a customer running both Idira and SailPoint, which product was funded on the last incremental purchase order: a vault, independent certification, discovery, or just-in-time authorisation? Ask procurement rather than the vendor salesperson; a second product logo in the account tells us nothing about who won the next dollar.

## Business Model & Product Description

IdentityIQ is the customer-managed governance product; Identity Security Cloud is the SaaS offering. In a typical deployment the HR record supplies a worker's role, application connectors collect the permissions that role actually holds, and the governance team assigns business owners to approve, periodically certify or revoke access. A promotion from procurement into accounts payable illustrates why customers pay: the old permissions must be removed before the new ones can allow the same person to create a supplier and approve payment, and the decision must remain reproducible at audit.

Agentic Fabric extends that process to identities without a personnel record, where discovery must first resolve which human owns a service account or agent; conditional, time-limited provisioning then gives SailPoint a possible role in enforcement as well as approval. The economic distinction is between finding another identity at little incremental price, selling an enterprise a higher suite tier and charging repeatedly as coverage expands. The company sells an integrated human and agent offering, so its AI-driven ARR cannot be added to total ARR or used as a stand-alone agent revenue figure. [Product and financial release](https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm) · [Management Q&A](https://www.fool.com/earnings/call-transcripts/2026/12/08/sailpoint-sail-q3-2027-earnings-call-transcript/)

| October 2026 quarter | Economics |
|---|---|
| Subscription: $313.2m, 95% of revenue | Includes cloud and term subscriptions; term licence revenue can be recognised earlier, so the shift to SaaS can depress recognised revenue even when contract value holds. |
| Services and other: $15.3m | $18.9m cost of revenue; implementation work can help secure a subscription but did not itself generate gross profit this quarter. |
| $916m SaaS ARR / $1.30bn total | About 70% SaaS; the roughly $384m residual is a migration opportunity, not a pool of wholly incremental future sales. |

### Follow one access decision from request to audit

Consider an accounts-payable employee who previously administered supplier master data and now sponsors an automated invoice-matching service. Payroll correctly records the employee's move, but that says nothing about a supplier-editing right granted by exception last year, or whether the service can approve the invoices it matches. This is an illustrative deployment; it separates functions buyers sometimes procure together and makes explicit what a competing vendor would actually have to replace.

| Decision in the buying enterprise | Where the decision is made and what has to survive a migration |
|---|---|
| Establish the subject and sponsor | HR can establish the employee; a contractor or service account may have no HR row. The buyer has to assign a sponsor, reconcile aliases and decide which source wins a disagreement. Absa bought a separate workflow for precisely this upstream problem. |
| Translate a role into effective access | A group named ‘AP analyst’ is only a starting point. A direct assignment in the ERP can leave rights that group removal misses. The valuable implementation work is the mapping from accounts and entitlements to the business activity they permit; counting connected applications says little about how deep each mapping goes. |
| Request, check conflicts and approve | The manager can attest business need while the finance control owner evaluates whether the old supplier-edit right conflicts with payment approval. The system must retain the reason, approver and expiry of an exception. Entra can already route approvals; a single request screen is a weak basis for specialist pricing. |
| Provision and enforce | The target application grants the business role; a privileged-access product can time-limit a session. A governance decision may be sound even if the downstream change fails, so evidence that the request was accepted is weaker than evidence that the effective privilege changed. |
| Change role, revoke and reconcile | When sponsorship changes, the employee's own rights and the agent's continuing authority are separate decisions. A business owner may transfer sponsorship rather than disable a live invoice process; the proof of completion is the state in each affected system after the change, including exceptions outside the normal request path. |
| Certify and produce evidence | The control owner needs the population reviewed, the exceptions approved and the disposition of rejected access. Existing policies become valuable when replacing them would require finance, IT and audit to agree the meaning again. They become a liability if those same teams view the old rules as inaccurate and intend to rebuild anyway. |

Microsoft's November SAP Access Control integration illustrates how narrow the specialist's advantage can be. In preview, Entra can present SAP roles for request, SAP retains its own approval and provisioning, and the result flows back to the request. Microsoft documents that cross-system separation-of-duties analysis and access-drift reconciliation are not available in that integration. A group running most controls inside SAP may therefore have little reason for a third platform; a group whose vendor master sits in one application and payment release in another still needs to join those decisions somewhere. That gap is specific, testable and vulnerable to the next Microsoft release. [Microsoft product documentation, including preview limitations](https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-sap-ac-integration)

### Who captures the implementation economics?

The annual subscription goes to SailPoint; the people who map inherited exceptions, identify application owners and reconcile failed changes may be customer employees or a systems integrator. Q3 services ran at a $3.6m gross loss while subscription gross margin was 72.1%. A difficult deployment therefore cuts both ways: once the work is finished the customer faces a costly replacement, but before go-live much of the spend can go to the implementation partner and the buyer can defer adding the next application. A connector that reduces implementation hours is valuable to shareholders only if it improves conversion, renewal, time to expansion or support cost; hours saved by a buyer do not automatically become subscription dollars.

For nonhuman identities the same distinction becomes more acute. An insurer can discover 200,000 accounts without paying 200,000 human-seat equivalents, and the purchasing unit could be a package upgrade rather than a per-account fee. Management described a multinational insurance deployment of up to that scale but did not disclose the invoice or the number of accounts under actively enforced policy. We would model no per-agent revenue from that disclosure; the meaningful operating series would be discovery → named sponsor → governed entitlement → paid expansion, measured within the same customer. [December call](https://www.fool.com/earnings/call-transcripts/2026/12/08/sailpoint-sail-q3-2027-earnings-call-transcript/)

## Industry Context

Microsoft owns distribution through the directory; CyberArk controls privileged credentials and sessions; Okta handles access and also sells governance. SailPoint's advantage is greatest where none of them sees all the applications or owns all the approval decisions. Its weakest account is the enterprise standardised on one identity stack, where a bundled access review can satisfy the auditor at lower incremental cost and the cost of operating another platform outweighs its extra coverage. No comparable market-share series is established here; the competitive test is which supplier displaces which at renewal. [SailPoint annual filing](https://www.sec.gov/Archives/edgar/data/2030781/000119312526177332/d145250dars.pdf)

For the live PANW position the distinction is material: a customer buying both platforms validates CyberArk's enforcement franchise but limits the governance spend we can assign to Palo Alto's consolidation case. CrowdStrike can consume identity signals in detection and Cloudflare can enforce access at the network edge; neither activity by itself recreates the business owner's decision record, which makes both useful comparisons but weaker direct substitutes.

### Where the competing product is good enough

| Alternative | What the buyer can buy today | Where SailPoint can still win; evidence that would reverse the conclusion |
|---|---|---|
| Microsoft Entra ID Governance + SAP Access Control | Request policies and multi-stage approval in Entra, with SAP retaining its own business controls. Some functions require a governance or suite licence; Microsoft's incremental cost need not be zero. | A fragmented enterprise can pay for one mapping across several ERP and non-ERP systems. Ask whether Entra plus existing SAP tooling can produce the same cross-system exception population, at the same implementation cost, before assigning SailPoint a premium. |
| Palo Alto Idira IGA + privileged access | The former Zilla product already provides lifecycle governance, access certifications and entitlement governance alongside CyberArk's privileged-access products. This is direct product overlap, not merely two vendors bidding for a common security budget. | A global enterprise may keep SailPoint for mature cross-system policy while deploying Idira for privileged sessions. A competitive win in which the buyer retires SailPoint certification, rather than adding a vault, would move governance revenue towards PANW in our portfolio model. |
| Saviynt | An independent governance supplier can win even where Microsoft's bundle is unsuitable. American Express Global Business Travel publicly described switching away from SailPoint in 2020, citing cost and usability in the reporting. | The older case predates today's SailPoint cloud suite and cannot establish current win rates. It does establish that a requirement for independent IGA does not imply a requirement for SailPoint. |
| Customer-built workflows and existing application controls | A small number of access packages and target-system approval procedures may satisfy the buyer without another enterprise-wide implementation. | Compare the all-in cost of reconciling exceptions and evidence each audit cycle with the full specialist cost, including the partner and internal team; compare neither on licence price alone. |

[Palo Alto Idira IGA product](https://www.paloaltonetworks.com/resources/datasheets/identity-governance-and-administration) · [Palo Alto product mapping to Zilla](https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA1hj0000001EVaCAM&lang=en_US) · [Microsoft deployment options](https://learn.microsoft.com/entra/identity/app-provisioning/migrate-from-sap-idm) · [American Express GBT buyer account, 2020](https://tollbit.forbes.com/sites/petercohan/2020/12/03/growing-at-495-saviynt-says-it-prevails-over-sailpoint-in-20b-market/)

### What named buyers actually did

| Buyer and source | Observed decision | What we can underwrite |
|---|---|---|
| [Nelnet, SailPoint-hosted customer account](https://www.sailpoint.com/customers/nelnet) | Used IdentityIQ from 2016, evaluated migration and moved to Identity Security Cloud in 2024. The IT manager identified maintenance burden as a reason to move; the organisation serves several distinct businesses. | An installed customer chose SailPoint again through a platform change. No competing bid, contract price or agent-suite renewal was disclosed. |
| [Microsoft Digital Security and Resilience, buyer's own account](https://www.microsoft.com/en/customers/story/1805346232767723893-microsoft-microsoft-entra-id-governance-other-en-united-states) | Phased out IdentityIQ, migrated entitlement objects and groups, then identities; reports reaching over 200,000 entities in six months and saving over $1.5m annually. | Scale alone did not protect SailPoint. Microsoft owned its replacement technology, so its cost structure and incentive to migrate are unusually favourable; we should neither dismiss this loss nor use it as the enterprise base rate. |
| [Absa Bank, named enterprise architect in vendor case study](https://www.sailpoint.com/customers/absa-bank) | HR-centred provisioning did not establish third-party identities adequately. Absa reports 12,000 non-employees covered, 15 days removed from onboarding and savings above $300 per identity onboarded. | There is a budget outside the employee directory for establishing third-party identity. These are reported operational outcomes, not audited subscription uplift; contractors are a closer analogy for assigning an agent sponsor than for pricing one. |
| [Leicestershire police procurement decision](https://www.leics.pcc.police.uk/SysSiteAssets/documents/finance-and-transparency/public-information/decisions/2025/exe0020-25---sailpoint-renewal.pdf) | The public renewal decision records £237,168 ex-VAT in total contract value for continuation of SailPoint services. | Direct evidence of repeat procurement, stronger than a testimonial for willingness to continue. Contract total is not annual software revenue, and the notice does not isolate price per identity, AI modules or rival bids. |
| [Student Loans Company award record](https://opencontracts.uk/contract/sailpoint-renewal-3d749251-177c-45da-9796-e305847a58f9) | The published record identifies a £51,755 award to Computacenter when SailPoint support needed renewal in August 2026. | A second identifiable renewal, but support continuity is a lower bar than voluntarily paying a 30% AI-suite premium. It is not evidence for the HIGH trigger. |

These buyers answer three different questions. Absa demonstrates the operational problem; the public awards demonstrate that some buyers pay to continue; Microsoft and Nelnet show what can happen when the incumbent must be reimplemented. None discloses matched before-and-after prices for an AI suite at a competitive renewal. For portfolio construction, PANW and NET are both live holdings: a SAIL position adds a third exposure to enterprise security spending, but it also introduces a direct bet against part of PANW's governance cross-sell. NET's edge enforcement can expand alongside either vendor and is the less direct offset. We should not count the same enterprise's governance contract as incremental revenue in both the PANW and SAIL bull cases.

## Key Metrics

| Metric | Value | Notes |
|---|---:|---|
| Market cap | $16.80bn | 8 Dec 2026 US close, $26.19/share; up 11.1% on results. |
| EV/revenue | 13.6× | $14.62bn EV / $1.270bn FY27 revenue guidance midpoint; forward fiscal-year basis. |
| Revenue growth | 24.4% YoY | Q3 FY27 ended 31 Oct: $328.6m vs $281.9m; nine-month growth 18.1%. |
| Gross margin | 66.6% | Q3 GAAP, vs 66.3% prior year; adjusted margin unchanged at 77.9%. |
| FCF yield | 1.12% | FY27 guided FCF of ~$175m / equity value; includes ~$25m Entro IP-transfer tax payment; before dilution. |
| Retention and AI mix | 113% net retention; >$120m AI-driven ARR | Company-wide retention; AI metric overlaps suite contracts and does not measure incremental agent spend. |
| Operating profit | $(58.2)m GAAP; $62.2m adjusted | $69.8m equity compensation alone exceeded adjusted operating income; acquired-intangible amortisation also contributes to the difference. |

[Quarterly accounts](https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm) · [Closing valuation](https://stockanalysis.com/stocks/sail/statistics/) · [Guidance and retention](https://www.fool.com/earnings/call-transcripts/2026/12/08/sailpoint-sail-q3-2027-earnings-call-transcript/)

### Four quarters on a consistent reported basis

USD millions, rounded. ARR is the closing stock of annualised contracts; revenue is the flow recognised during the quarter. The residual and changes below are calculated from rounded reported balances; neither is a company-disclosed attribution of bookings.

| Fiscal quarter ended | Revenue | Total ARR (YoY) | SaaS ARR (YoY) | Non-SaaS residual | SaaS mix | Sequential change: total / SaaS |
|---|---:|---:|---:|---:|---:|---:|
| [Jan 2026, Q4 FY26](https://www.sec.gov/Archives/edgar/data/2030781/000162828026019034/sailpointinc-20260131x991x.htm) | 295 | 1,125 (+28%) | 746 (+38%) | 379 | 66.3% | base |
| [Apr 2026, Q1 FY27](https://investor.sailpoint.com/static-files/7d43cd44-b25a-468c-bd8a-d5c80e9837a8) | 280 | 1,163 (+26%) | 781 (+36%) | 382 | 67.2% | +38 / +35 |
| [Jul 2026, Q2 FY27](https://www.sec.gov/Archives/edgar/data/2030781/000162828026061015/sailpointinc-20260731x991x.htm) | 309 | 1,231 (+25%) | 847 (+36%) | 384 | 68.8% | +68 / +66 |
| [Oct 2026, Q3 FY27](https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm) | 329 | 1,300 (+25%) | 916 (+37%) | 384 | 70.5% | +69 / +69 |

SaaS supplied 97% of the change in the reported ARR balance from January to October, but a customer moving $1 from on-premises to SaaS adds $1 to SaaS ARR and nothing to the total unless the contract also expands. The non-SaaS balance actually rose ~$5m, so it would be equally wrong to infer that migration was immaterial: new term sales or expansions can replenish the pool while other customers leave it. The CFO's October ex-conversion SaaS growth figure (>30%) is the strongest evidence against a pure conversion story; the path from 28% to 25% total growth is the strongest objection to a group-wide AI acceleration. The first and fourth quarters also have different procurement seasonality, so extrapolating October's sequential gain four times is not a bookings forecast.

July gives a second way to examine growth: SaaS customer count rose 16% YoY and ARR per SaaS customer rose 17%. Multiplying those two changes gives 35.7%, close to reported 36% SaaS growth. Growth therefore came from both a larger customer population and greater average spend, but a migrating IdentityIQ customer is new to the SaaS population, and average spend changes when the mix of large and small customers changes. It is not a like-for-like price series. The same filing records 22% more customers above $250k ARR and 27% more above $1m; those thresholds show where dollars are concentrating, not how much came from new logos versus repricing. [July results](https://www.sec.gov/Archives/edgar/data/2030781/000162828026061015/sailpointinc-20260731x991x.htm) · [July 10-Q, definitions and account tiers](https://www.sec.gov/Archives/edgar/data/2030781/000203078126000021/sail-20260731.htm)

### What an AI upgrade does to the reported numbers

The company defines AI-driven ARR using the annualised value of eligible Agentic Suites, Agentic Fabric and add-ons. Consider an existing customer paying $100 for a conventional contract who changes to a qualifying suite at $130, with no change in identity count. If the full new contract qualifies and the prior contract did not, AI-driven ARR goes up $130, total ARR goes up $30, customer count is unchanged and cash collected depends on the billing schedule. If a second customer buys a $30 standalone module, both measures go up $30. Reporting $160 more AI-driven ARR across the two accounts is consistent with only $60 of additional annual spend. The illustration is not an estimate of SailPoint's actual mix; it shows why adding the $120m category to an organic-growth forecast double counts contracts. [Company definition](https://investor.sailpoint.com/static-files/fa5a835c-44c0-4a16-8604-9eca6a516c1b)

The other tempting shortcut is to subtract 113% net retention from 125% total ARR growth and call the difference new-logo contribution. SailPoint reports net retention as a weighted average of four trailing quarterly cohort ratios, while the growth figure compares two point-in-time totals; their subtraction does not yield a valid bookings bridge. The July filing also permits an expired contract still under active negotiation to remain in SaaS ARR until the customer gives notice of non-renewal. For the FY28 reports we can track comparable-currency net additions, cohort spend and customer count, but a defensible attribution still needs new-logo ARR, uplift on converted dollars, expansion among existing cloud customers, churn and FX reconciled for the same period. Management has supplied pieces, not all five. [Metric definitions in 10-Q](https://www.sec.gov/Archives/edgar/data/2030781/000203078126000021/sail-20260731.htm)

Typical IdentityIQ and cloud contracts run three years with annual advance billing. An annual cash receipt can thus be a scheduled instalment with no renewal decision attached. New three-year contracts signed in the first full quarter of the agent suites would generally reach term around 2029; amendments co-terminating with older contracts can come up earlier. A March 2027 report can test adoption and incremental spend, but a claim that the first full cohort has proved renewal durability in six months would mistake a billing event for an economic choice. [FY26 10-K, customer arrangements](https://www.sec.gov/Archives/edgar/data/2030781/000203078126000003/sail-20260131.htm)

## Management and culture

The subscription transition was well underway before Thoma Bravo took SailPoint private in 2022: January ARR rose from $374.6m in 2022 to $520.1m in 2023 and $681.8m in 2024, then reached $1.125bn in January 2026. Founder Mark McClain deserves credit for maintaining the shift across two changes of ownership, but recurring maintenance and term licences are included in subscriptions, so we cannot attribute the full increase either to sponsor ownership or to SaaS adoption. The financing record is more concrete: Thoma Bravo invested $600m in December 2024, $575m of which went to term and revolving debt; in February 2025 the IPO sold 57.5m primary shares and 2.5m secondary shares at $23, the term loans were repaid in full, the advisory agreement ended with $9.3m of fees settled, and the sponsor controlled 86.2% of votes immediately after listing (historical, not a current ownership estimate). Public capital relieved the balance sheet and enabled acquisitions; the return on that capital now matters more than the improvement in interest expense. June 2026's $122.6m cash purchase of Entro included preliminary goodwill of $98.7m, about 81% of consideration, against $15.8m of developed technology and $5m of customer relationships. That allocation is consistent with buying a capability for distribution through SailPoint rather than a large standalone customer book, but the observable test is paid cross-sell net of support and acquired staff costs; goodwill is neither evidence of overpayment nor a return. Until we see that contribution and fully diluted cash generation, founder continuity is useful operational context rather than a reason to increase conviction. [Pre-IPO operating history](https://investor.sailpoint.com/static-files/e03bb804-9401-42a9-b3e2-822e7902ffe5) · [Sponsor recapitalisation](https://www.sec.gov/Archives/edgar/data/2030781/000119312525008417/d885522ds1.htm) · [IPO details and control](https://www.sec.gov/Archives/edgar/data/2030781/000203078125000051/sail-20251031.htm) · [Entro purchase accounting](https://www.sec.gov/Archives/edgar/data/2030781/000203078126000021/sail-20260731.htm)

## Bull Case

If customers renew the higher-priced suite and expand the applications governed, SailPoint could maintain 25% annual revenue growth for two years, taking the FY27 guidance midpoint to ~$1.98bn in FY29; at an illustrative 10× sales that gives ~$19.8bn EV, 36% above today's EV despite multiple compression. Management's ≥$2.1bn FY29 ARR target offers a cross-check, not a revenue forecast. Holding today's multiple would produce more upside, but would require the next buyer to underwrite further years of growth.

### What the price requires of the product

The table holds the FY27 revenue base at $1.270bn and compares an illustrative FY29 EV with $14.62bn on 8 December 2026. Percentages are two-year changes in enterprise value, not annualised stock returns; the exit multiples are assumptions, not observed peer valuations.

| FY27–29 revenue CAGR | FY29 sales | 6× exit | 8× exit | 10× exit |
|---|---:|---:|---:|---:|
| 12% | $1.59bn | −35% | −13% | +9% |
| 20% | $1.83bn | −25% | ~0% | +25% |
| 25% | $1.98bn | −19% | +9% | +36% |

The middle row describes a perfectly plausible commercial success: enterprise buyers continue to adopt cloud governance, but buy enough enforcement and machine discovery from their existing platforms that SAIL's growth settles at 20%. If the exit multiple is 8×, shareholders get virtually no enterprise-value appreciation for having identified that growth correctly. A 10% annual EV return at the same exit multiple instead needs ~$2.21bn of FY29 sales ($14.62bn × 1.10² / 8), roughly 32% annual growth off guidance. Management's $2.1bn FY29 ARR objective is an end-period contracted stock; reaching it does not imply recognising $2.21bn in sales during the same year. The distinction puts the burden of proof on recurring expansion rather than on management hitting an ARR headline.

## Bear Case

An enterprise can adopt the integrated package once, let the audit team continue using the legacy workflows and assign subsequent agent-security budgets to Microsoft or CyberArk. AI-classified ARR could then rise even as spend on the installed base decelerates. Two years at 12% revenue growth and a 6× FY29 sales multiple imply ~$9.6bn EV, 35% below today's level; these are scenarios, not price targets, and neither adjusts for future cash accumulation or dilution. A milder outcome still disappoints: at 8× sales, FY29 revenue must exceed $1.83bn (about 20% annual growth) just to preserve current EV.

The least favourable sequence for a shareholder does not require customers to cancel. A buyer keeps the existing governance installation to preserve its audit record, purchases its next set of machine controls from Idira, and negotiates a flat SailPoint renewal because it can now show a live alternative. Gross retention could stay attractive while expansion subsides. The installed base that supports today's revenue then supplies little evidence for tomorrow's incremental margin, and the valuation falls before any cohort reaches the CLOSE threshold. Evidence to seek is the scope excluded from a renewal or awarded on a separate purchase order; published churn alone would miss the economics.

Cash conversion offers a separate check. FY27 guided FCF of ~$175m is about 13.8% of guided revenue; excluding the identified $25m tax payment would lift that illustrative ratio to 15.7%, but equating either number with owner earnings ignores the share grants used to pay staff. Q3 equity compensation of $69.8m was 21% of sales and exceeded Q3 FCF of ~$47m. Subtracting one quarter's grant expense from a full year's cash flow would mix periods and grant-date values are not a cash bill; the better sequence is to follow annual FCF per diluted share, then determine how much cash would be required to offset net issuance at the prevailing share price. A company can meet its FCF guide and still transfer much of the economic gain to new shares. [Q3 GAAP and cash reconciliations](https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm)

## Catalysts

| Window | What changes the case |
|---|---|
| FY27 year-end, 31 Jan 2027; results expected around March, date unconfirmed | First quarter on transaction-date FX for ARR. Rebuild both periods on the same basis before interpreting growth; compare with Q4 revenue guidance of $350.5–354.5m and test ex-conversion demand. |
| FY28 first-half reports, approximately June and September 2027 | Look for persistence in net retention and net-new ARR as comparisons begin to include suite launches; prioritise booked renewal economics over pipeline descriptions. |
| FY29 target horizon, January 2029 | Compare management's ≥$800m AI-driven ARR ambition with ≥$2.1bn total ARR; watch whether the former grows mainly through relabelling the latter. |

For the first FY28 read-through, record separately (1) contracts newly priced at the premium, (2) co-terminating amendments where the customer could decline and (3) existing multi-year contracts merely billed for another year. Only the second category can provide early renewal evidence for the newer suites. Through FY29, request the competitive alternative and before/after scope for each such account; the £237k police renewal and Microsoft's historical displacement remain useful baselines for ordinary governance, not members of this new cohort.

## Risks

- **Thesis, distribution:** Microsoft or PANW can price governance at marginal cost to win a larger security renewal, and an auditor who accepts a common approval and enforcement vendor removes the procurement reason for paying SailPoint separately.
- **Thesis, deployment:** Mapping an owner to each machine identity can require customer work that software cannot automate. A larger discovery inventory may increase remediation labour faster than it increases governed identities, limiting paid expansion.
- **Measurement:** Upgrades, cloud migrations and FX translation can change different ARR series in different directions. Mixing historical period-end FX with transaction-date FX could manufacture a conviction trigger.
- **Position, valuation and dilution:** A forward FCF yield near 1.2% offers little protection against a lower sales multiple; equity grants transfer value even in quarters when adjusted margins and operating cash generation improve.

## Conviction Triggers

- **→ HIGH if:** Two consecutive quarters deliver ≥115% net retention and >25% ex-conversion SaaS ARR growth on consistent currency definitions, supported by at least two independently verified paid governance renewals at enterprises already using Microsoft or CyberArk.
- **→ LOW if:** Net retention falls below 110% for two quarters while AI-driven ARR grows, or management reports two quarters of ex-conversion SaaS ARR growth below 20%. Non-disclosure leaves the test unresolved.
- **→ CLOSE if:** Three independently verified enterprise replacements pass the same multi-application audit using a bundled alternative and cancel SailPoint, alongside net retention at or below 100% for two quarters.

## Mental Models

- **Models applied:** [[Generalist - Overview]], [[Lens - Automation & AI Readiness]], [[Lens - Value Layer Monopoly]], [[Lens - Management and Culture]].
- **Triggers that fired:** Generalist [G-13], the reverse valuation requires ~20% growth merely to hold EV at an 8× exit; Automation lens B, recording why access was approved may preserve decision history other systems cannot infer; Value Layer, the approval record only carries pricing power where customers cannot bypass it. Management [MC-8], the price already credits expansion, leaving no clear unpriced premium for acquisition-led product development.
- **Disconfirming check:** The relevant outside view is the specialist displaced by an adequate suite at renewal. Audit acceptance of a platform-only replacement at a complex multi-vendor customer is stronger contrary evidence than a vendor feature release; interview buyers who left as well as reference customers who expanded.

## Related Research

- [[Sectors/Cybersecurity]] and [[Research/2026-04-21 - CRWD vs PANW - Competitive Comparison]]: portfolio context for platform consolidation and where discounts can outweigh specialist depth.
- [[Theses/PANW - Palo Alto Networks]]: privileged access control and the most direct test of whether the governance budget remains separate.
- [[Theses/NET - Cloudflare]]: network-edge access enforcement, useful for identifying where the record of business approval is absent.
- [[Theses/CRWD - CrowdStrike Holdings]]: identity telemetry and detection, potentially complementary unless the platform takes over the approval workflow.

## Log
### 2026-12-24
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market cap $13.83bn→$15.90bn (+15.0%). Left unchanged: Revenue growth, Gross margin, FCF yield. Snapshot: [[_Archive/Snapshots/SAIL - SailPoint (pre-numbers 20261224-012515).md]]


### 2026-12-09
- Initial thesis created. Conviction: medium — ex-conversion SaaS growth supports standalone demand, but first-time suite repricing has yet to demonstrate renewal durability at 11.5× FY27 sales.
- Thesis rebuild: documented competitive replacements, renewal awards and the four-quarter ARR bridge — conviction unchanged (medium); cloud demand is demonstrated, optional AI-suite renewals are not.

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market cap $14.95bn→$13.83bn (-7.5%). Left unchanged: Revenue growth, Gross margin, FCF yield. Snapshot: [[_Archive/Snapshots/SAIL - SailPoint (pre-numbers 20261217-013644).md]]

### 2026-12-31
- Numbers refresh: 5 metrics updated (5 FMP), 0 material. Largest Δ: Revenue growth 16.5% YoY→24.4% YoY (+7.85pp). Snapshot: [[_Archive/Snapshots/SAIL - SailPoint (pre-numbers 20261231-013433)]]
