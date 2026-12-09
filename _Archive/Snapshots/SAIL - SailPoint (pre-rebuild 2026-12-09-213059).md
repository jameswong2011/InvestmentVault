---
snapshot_of: Theses/SAIL - SailPoint.md
snapshot_date: 2026-12-09
publish: true
date: 2026-12-09
tags: [thesis, sector/cybersecurity, SAIL]
status: draft
conviction: medium
sector: Cybersecurity
ticker: SAIL
source: https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm
---

# SAIL - SailPoint

## Summary

The asset we would pay for is the record of who authorised access, for what business purpose and when it should expire: Microsoft can see an identity in Entra and Palo Alto can control its privileged session, but neither observation tells an auditor why a procurement agent may read supplier records in SAP and who must revoke that permission when its sponsor changes jobs. SailPoint already sells that decision process for employees; extending it to agents could widen the budget available to an independent governance vendor, but at 11.5× guided FY27 revenue the market already pays for sustained expansion, and the first quarter of sales of the new suites tells us much more about initial pricing than about renewal.

## Key Non-consensus Insights

- **The second invoice matters more than the agent count.**
  - **Consensus:** BMO's question on the December call captured the expectation behind the earnings-day rally: if AI is incremental, why has total annual recurring revenue (ARR) growth stayed near 25% for three quarters?
  - **Variant:** An upgrade can move an existing contract into the AI category while increasing the invoice by only a fraction of its value. Management reported close to 30% higher pricing on a like-for-like upgrade; the investment question is whether the customer pays that premium again when the first contract renews, independent of user growth or a cloud migration.
  - **First confirming observable [2027-03]:** In the FY27 results, look for expansion by existing cloud customers and net retention above October's 113%, rather than relying on a rise in AI-classified ARR.
  - **Falsifier:** Net retention below 110% for two quarters while AI-classified ARR rises would suggest the category is growing faster than customers' willingness to spend.

- **A governance vendor can lose the session and still win the contract.**
  - **Consensus:** SailPoint names Palo Alto Networks (CyberArk) and Microsoft as competitors in its annual filing; the portfolio's PANW thesis assumes customers can consolidate identity with security operations.
  - **Variant:** A regulated buyer may deliberately keep approval separate from enforcement, particularly where one employee or agent touches several vendors' applications. The valuable evidence is a paid standalone renewal at an enterprise already buying a rival platform, not a competitive feature checklist.
  - **First confirming observable [2027-03]:** Seek two buyer references in which a Microsoft or CyberArk customer renewed SailPoint for cross-application governance after evaluating bundled controls; ask what the auditor actually required.
  - **Falsifier:** Three independently documented large-account replacements where the incumbent platform passes the same audit without a standalone governance renewal.

- **Cloud conversions explain less of current growth than the SaaS label suggests.**
  - **Consensus:** Analysts explicitly test management's assumption that roughly 10% of the remaining on-premises ARR base migrates each year; existing contracts moving to cloud make SaaS growth a poor proxy for new demand.
  - **Variant:** The CFO attributed fewer than four points of total ARR growth to migrations and reported over 30% SaaS ARR growth excluding converted on-premises ARR. That narrows the conversion objection, though it does not separate new logos from repricing, upsells or acquired capabilities.
  - **First confirming observable [2027-03]:** Request the same ex-conversion bridge on the restated currency basis, alongside net-new ARR and expansion from customers already on SaaS.
  - **Falsifier:** Ex-conversion SaaS ARR growth below 20% for two consecutive quarters, particularly if the headline rate stays strong.

## Outstanding Questions

- When a customer moves to the AI suite, how much spend is a new module, how much is the old contract under a new classification and how much is increased identity coverage? Ask for prior and current invoices for customers already on Identity Security Cloud, holding the population constant.
- Who actually signs off on retaining a separate governance platform at a Microsoft-heavy bank? Interview the identity architect and the audit owner separately; the first can identify technical overlap, the second can establish whether independent evidence was a purchasing requirement or merely a preference.
- Does an acquired discovery capability produce new paid policies or a longer inventory of unmanaged accounts? Ask an Entro customer for the proportion of discovered nonhuman identities with a named owner, an enforced expiry and a renewal price; inventory alone establishes neither control nor pricing power.
- What share of cash generation accrues to existing shareholders once grants are included? Reconcile annual diluted share growth, repurchases and equity compensation against free cash flow before treating adjusted operating margin as a shareholder return.

## Business Model & Product Description

IdentityIQ is the customer-managed governance product; Identity Security Cloud is the SaaS offering. In a typical deployment the HR record supplies a worker's role, application connectors collect the permissions that role actually holds, and the governance team assigns business owners to approve, periodically certify or revoke access. A promotion from procurement into accounts payable illustrates why customers pay: the old permissions must be removed before the new ones can allow the same person to create a supplier and approve payment, and the decision must remain reproducible at audit.

Agentic Fabric extends that process to identities without a personnel record, where discovery must first resolve which human owns a service account or agent; conditional, time-limited provisioning then gives SailPoint a possible role in enforcement as well as approval. The economic distinction is between finding another identity at little incremental price, selling an enterprise a higher suite tier and charging repeatedly as coverage expands. The company sells an integrated human and agent offering, so its AI-driven ARR cannot be added to total ARR or used as a stand-alone agent revenue figure. [Product and financial release](https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm) · [Management Q&A](https://www.fool.com/earnings/call-transcripts/2026/12/08/sailpoint-sail-q3-2027-earnings-call-transcript/)

| October 2026 quarter | Economics |
|---|---|
| Subscription: $313.2m, 95% of revenue | Includes cloud and term subscriptions; term licence revenue can be recognised earlier, so the shift to SaaS can depress recognised revenue even when contract value holds. |
| Services and other: $15.3m | $18.9m cost of revenue; implementation work can help secure a subscription but did not itself generate gross profit this quarter. |
| $916m SaaS ARR / $1.30bn total | About 70% SaaS; the roughly $384m residual is a migration opportunity, not a pool of wholly incremental future sales. |

## Industry Context

Microsoft owns distribution through the directory; CyberArk controls privileged credentials and sessions; Okta handles access and also sells governance. SailPoint's advantage is greatest where none of them sees all the applications or owns all the approval decisions. Its weakest account is the enterprise standardised on one identity stack, where a bundled access review can satisfy the auditor at lower incremental cost and the cost of operating another platform outweighs its extra coverage. No comparable market-share series is established here; the competitive test is which supplier displaces which at renewal. [SailPoint annual filing](https://www.sec.gov/Archives/edgar/data/2030781/000119312526177332/d145250dars.pdf)

For the live PANW position the distinction is material: a customer buying both platforms validates CyberArk's enforcement franchise but limits the governance spend we can assign to Palo Alto's consolidation case. CrowdStrike can consume identity signals in detection and Cloudflare can enforce access at the network edge; neither activity by itself recreates the business owner's decision record, which makes both useful comparisons but weaker direct substitutes.

## Key Metrics

| Metric | Value | Notes |
|---|---:|---|
| Market cap | $14.95bn | 8 Dec 2026 US close, $26.19/share; up 11.1% on results. |
| EV/revenue | 11.5× | $14.62bn EV / $1.270bn FY27 revenue guidance midpoint; forward fiscal-year basis. |
| Revenue growth | 16.5% YoY | Q3 FY27 ended 31 Oct: $328.6m vs $281.9m; nine-month growth 18.1%. |
| Gross margin | 67.6% | Q3 GAAP, vs 66.3% prior year; adjusted margin unchanged at 77.9%. |
| FCF yield | 1.17% | FY27 guided FCF of ~$175m / equity value; includes ~$25m Entro IP-transfer tax payment; before dilution. |
| Retention and AI mix | 113% net retention; >$120m AI-driven ARR | Company-wide retention; AI metric overlaps suite contracts and does not measure incremental agent spend. |
| Operating profit | $(58.2)m GAAP; $62.2m adjusted | $69.8m equity compensation alone exceeded adjusted operating income; acquired-intangible amortisation also contributes to the difference. |

[Quarterly accounts](https://www.sec.gov/Archives/edgar/data/2030781/000162828026077803/sailpointinc-20261031x991x.htm) · [Closing valuation](https://stockanalysis.com/stocks/sail/statistics/) · [Guidance and retention](https://www.fool.com/earnings/call-transcripts/2026/12/08/sailpoint-sail-q3-2027-earnings-call-transcript/)

## Management and culture

Founder Mark McClain's decision to combine acquired Entro discovery with the existing approval workflow has a testable commercial logic: the same identity owner can govern the machine once it is found. Management's willingness to quantify migration and like-for-like pricing is useful; its answer to KeyBanc on the split between new customers, migrations and upsells described pipeline rather than booked dollars. We have evidence of product integration, insufficient evidence of disciplined acquisition returns, and no reason yet to pay a separate founder premium.

## Bull Case

If customers renew the higher-priced suite and expand the applications governed, SailPoint could maintain 25% annual revenue growth for two years, taking the FY27 guidance midpoint to ~$1.98bn in FY29; at an illustrative 10× sales that gives ~$19.8bn EV, 36% above today's EV despite multiple compression. Management's ≥$2.1bn FY29 ARR target offers a cross-check, not a revenue forecast. Holding today's multiple would produce more upside, but would require the next buyer to underwrite further years of growth.

## Bear Case

An enterprise can adopt the integrated package once, let the audit team continue using the legacy workflows and assign subsequent agent-security budgets to Microsoft or CyberArk. AI-classified ARR could then rise even as spend on the installed base decelerates. Two years at 12% revenue growth and a 6× FY29 sales multiple imply ~$9.6bn EV, 35% below today's level; these are scenarios, not price targets, and neither adjusts for future cash accumulation or dilution. A milder outcome still disappoints: at 8× sales, FY29 revenue must exceed $1.83bn (about 20% annual growth) just to preserve current EV.

## Catalysts

| Window | What changes the case |
|---|---|
| FY27 year-end, 31 Jan 2027; results expected around March, date unconfirmed | First quarter on transaction-date FX for ARR. Rebuild both periods on the same basis before interpreting growth; compare with Q4 revenue guidance of $350.5–354.5m and test ex-conversion demand. |
| FY28 first-half reports, approximately June and September 2027 | Look for persistence in net retention and net-new ARR as comparisons begin to include suite launches; prioritise booked renewal economics over pipeline descriptions. |
| FY29 target horizon, January 2029 | Compare management's ≥$800m AI-driven ARR ambition with ≥$2.1bn total ARR; watch whether the former grows mainly through relabelling the latter. |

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

### 2026-12-09
- Initial thesis created. Conviction: medium — ex-conversion SaaS growth supports standalone demand, but first-time suite repricing has yet to demonstrate renewal durability at 11.5× FY27 sales.
