---
date: 2026-10-23
tags: [research, AI Infrastructure, Neoclouds & GPU-as-a-Service, NBIS, NVDA, ORCL, CRWV, TikTok]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://www.cnbc.com/2026/10/23/tiktok-us-compute-capacity.html'
source_type: news
propagated_to: ['NVDA', 'NBIS', 'CRWV', 'ORCL']
---

<!-- vault_filename: 2026-10-23 - NBIS NVDA ORCL CRWV - TikTok US Hunts 4GW Compute Capacity Oracle Stays Primary - news.md -->

# TikTok U.S. Seeks Compute Capacity

## Thesis Delta

The tape in the week of 19 October priced AI compute as a financing problem with a shrinking buyer list (CoreWeave rout, five data-centre IPOs pulled, Jensen Huang saying neocloud capital is scarce), whereas CNBC reported on Friday 23 October that a brand-new, non-hyperscaler buyer, TikTok USDS Joint Venture, is sounding out multiple gigawatts of capacity, with one source putting it at **4 GW by the early 2030s**; that is a demand-side datapoint the "who is left to sign offtake" bear case has not absorbed, and it widens the tenant base beyond the frontier labs and Meta that [[Theses/NBIS - Nebius Group]] currently leans on. The non-consensus residual is narrower than the headline: TikTok says Oracle stays its primary cloud, Oracle is also a 15% owner and security partner of the venture, and no counterparty, site, price or schedule is disclosed, so the realistic base case is Oracle-routed capacity (ORCL backlog, Nvidia silicon) with neoclouds competing only for the overflow the word "primary" leaves open. Conviction-trigger touch: none on NBIS or NVDA (no signed contract, no pricing print, no financing term); flag only, conviction and status unchanged.

## Summary

CNBC's Kai Nicol-Schwarz reported on Friday 23 October 2026 (15:35 UTC, 02:35 Saturday Sydney time) that TikTok's U.S. entity, formally TikTok USDS Joint Venture, has sounded out opportunities to secure multiple gigawatts of computing capacity over the coming years, citing two people familiar with the discussions who were not authorised to speak. Only one of the two gave a number: four gigawatts by the early 2030s. CNBC frames the story as part of the global scramble for digital infrastructure as AI workloads grow. The company's only on-record response was defensive of its existing supplier: it "runs primarily on Oracle Cloud Infrastructure in the U.S. and Oracle will continue to be our primary cloud infrastructure provider." CNBC notes that OCI typically runs in facilities Oracle leases rather than owns, and that Oracle had not replied by publication.

The article's evidence that TikTok U.S. needs more compute is circumstantial rather than contractual. The venture has numerous machine-learning roles posted, and one job advert says TikTok is "shipping a flagship B2B AI product at the frontier of large-model inference and creative automation", which implies an inference-heavy enterprise product beyond the consumer feed. The structural driver is the divestiture itself: the joint venture was set up in 2026 under President Trump's executive order requiring TikTok's U.S. operations to be separated from ByteDance, and in January it said it would "retrain, test, and update" its recommendation algorithm on U.S. user data, with the algorithm "secured in Oracle's U.S. cloud environment". Retraining a recommender at TikTok scale on domestic data, plus a new generative B2B product, is a plausible reason for a step-change in onshore compute that previously could have been served from ByteDance's global footprint.

CNBC closes with the cap table: Silver Lake, Oracle and MGX are the three managing investors at 15% each, the Dell Family Office is also an investor, and ByteDance retained 19.9%. Two of the three managing investors are themselves AI infrastructure players (Oracle as cloud provider, MGX as the Abu Dhabi AI investment vehicle), which matters for where the capacity is likely to be sourced.

The CNBC piece is thin (about 310 words), so this note also draws on CTOL Digital's 24 October follow-up, which does the arithmetic CNBC does not. CTOL scales the 4 GW against Oracle's own fiscal Q1 2027 release (quarter to 31 August 2026): Oracle delivered 850 MW of new data-centre capacity to all customers in that quarter, so 4 GW equals about 4.7 quarters of Oracle's entire delivery at its newest pace, or 13 to 14 quarters at the earlier ~280–300 MW pace implied by Oracle's "almost triple" comment. Using Oracle's quarterly capex of $28.5B, CTOL derives about $33.5M per MW delivered, or roughly $134B for 4 GW; netting out $11.4B of customer prepayments gives about $21M per MW, or roughly $85B. Both figures assume Oracle buys the chips as well as the buildings. CTOL also notes the power draw (about 35 TWh a year at full load, roughly 0.8% of 2025 U.S. utility-scale generation) and frames the open question as who signs the contract: an Oracle tenant load that adds to Oracle's backlog, a venture load where TikTok supplies its own chips, or a third-party lease. CTOL points to Oracle's Investor Day at Oracle AI World on Wednesday 28 October as the next place a TikTok allocation could surface.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Report date | 23 Oct 2026, 15:35 UTC (24 Oct 02:35 Sydney time) | [web: cnbc.com] |
| Sources behind the report | 2 people familiar; only 1 gave the GW number | [web: cnbc.com] |
| Capacity sought | "Multiple gigawatts"; **4 GW by early 2030s** | [1×: cnbc.com, single unnamed source] |
| Primary cloud | Oracle Cloud Infrastructure, "will continue" as primary | [web: cnbc.com, company statement] |
| OCI facility model | Typically leased facilities | [web: cnbc.com] |
| New workload signal | "Flagship B2B AI product", large-model inference and creative automation | [web: cnbc.com, job advert] |
| Algorithm | Retrain/test/update on U.S. data, secured in Oracle U.S. cloud (Jan 2026) | [2 sources: cnbc.com, ctol.digital] |
| Managing investors | Silver Lake, Oracle, MGX at **15%** each; Dell Family Office also invested | [2 sources: cnbc.com, ctol.digital] |
| ByteDance retained stake | **19.9%** | [2 sources: cnbc.com, ctol.digital] |
| Oracle capacity delivered, FQ1 FY27 | **850 MW** (all customers) | [1×: ctol.digital citing Oracle release] |
| 4 GW vs Oracle delivery pace | ~4.7 quarters at 850 MW; ~13–14 quarters at ~280–300 MW | [est.: ctol.digital arithmetic] |
| Oracle capex, FQ1 FY27 | **$28.5B** (yr-ago $8.5B; FY26 total $55.7B) | [1×: ctol.digital citing Oracle release] |
| Capex per MW delivered | ~$33.5M gross; ~$21M net of $11.4B prepayments | [est.: ctol.digital arithmetic] |
| Implied cost of 4 GW | ~$85B–$134B (Oracle buys chips + buildings) | [est.: ctol.digital arithmetic] |
| Oracle revenue / OCI revenue, FQ1 | $19.3B (+30%) / $7.4B (+121%) | [1×: ctol.digital citing Oracle release] |
| Oracle OCF / FCF / equity sold | $23.1B / −$5.4B / $20B | [1×: ctol.digital citing Oracle release] |
| Oracle net PP&E | $100.0B → $127.8B in one quarter | [1×: ctol.digital citing Oracle release] |
| Oracle non-current notes / cash | $117.7B / $36.4B | [1×: ctol.digital citing Oracle release] |
| Oracle RPO | **$664B**; >$30B new AI cloud contracts in quarter | [1×: ctol.digital citing Oracle release] |
| Oracle guidance | FY27 revenue ≥$90B; FQ2 growth 30–34% | [1×: ctol.digital citing Oracle release] |
| Power at 4 GW full load | ~35 TWh/yr, ~0.8% of 4,425 TWh U.S. utility-scale 2025 generation | [est.: ctol.digital arithmetic] |
| Next catalyst | Oracle Investor Day, Wed 28 Oct, 10:55 CT (29 Oct 02:55 Sydney time) | [web: ctol.digital] |

Vault links: [[Theses/NBIS - Nebius Group]] and [[Theses/NVDA - Nvidia]] (held, demand side), [[Theses/ORCL - Oracle Corporation]] (most likely supplier), [[Theses/CRWV - CoreWeave]] (overflow neocloud candidate), sectors [[Sectors/Neoclouds & GPU-as-a-Service]] and [[Sectors/Data Center Power & Cooling]]. Prior context: [[Research/2026-10-22 - NBIS NVDA CRWV - Jensen Huang Neocloud Demand Off the Charts but Capital Is Scarce - news]], [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]], [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]].

## Contradiction Check

**Supports the demand leg of** [[Theses/NBIS - Nebius Group]] **and challenges the "buyer concentration" bear.** The week's filed notes (CoreWeave financing freeze, Bernstein's $76B CoreWeave funding gap, Huang on scarce capital) all locate the stress on the supply-and-financing side, and the implicit bear claim is that the offtake universe is a handful of labs plus Meta. A consumer platform with more than 200M U.S. users (per the venture's January announcement, as relayed by Magica) seeking 4 GW is an incremental buyer outside that set, which is consistent with Nebius's CRO saying compute prices are rising ahead of plan. It does not, however, help Nebius directly: TikTok named Oracle as primary, Oracle sits on the cap table and holds the algorithm-security role, so the most likely routing is Oracle-leased capacity. Neoclouds only benefit if "primary" leaves a meaningful overflow, or if Oracle subleases neocloud capacity as it has done with other tenants. That is an inference, not a source claim. No NBIS conviction trigger is touched, including the financing/collateral CLOSE leg, which this story says nothing about.

**Neutral-to-supportive on** [[Theses/NVDA - Nvidia]] **end-demand durability.** The 4 GW is dated "early 2030s", which pushes demand visibility past the 2027–28 window where the market is debating an AI capex air pocket. At roughly $85B–$134B all-in on CTOL's arithmetic, a large share of which would be accelerators, it is a meaningful but single-sourced and uncontracted addition; it should not be counted in any Nvidia supply-chain or backlog estimate until a contract appears. The B2B large-model inference product points to inference-weighted silicon, but the article names no vendor, so a custom-ASIC or AMD share cannot be ruled out.

**Challenges, at the margin, the Oracle financing read in** [[Theses/ORCL - Oracle Corporation]]. If the load lands at Oracle, it adds to a balance sheet already showing negative $5.4B FCF, $117.7B of non-current notes and $20B of equity sold in one quarter, and it would absorb about five quarters of Oracle's entire current delivery pace. That reinforces the vault view that Oracle's constraint is capital and delivery, not demand, and it is a reason the "primary" language may in practice leave overflow to third parties, which is the one channel back to NBIS and CRWV. Mental-model flags for `$sync`: demand broadening beyond the frontier labs (customer concentration easing) and the "who bears the risk" counterparty question familiar from GPU-collateralised financing. Caveats: one anonymous source for the 4 GW number; whether 4 GW is incremental or a total footprint is undisclosed; all Oracle-cost figures are CTOL arithmetic on Oracle's release, not company guidance for TikTok. Action for `$sync`: Log entries on NBIS, NVDA and ORCL, Recent Research on the Neoclouds sector; no conviction or status change.

## Source Excerpts

> "TikTok U.S. is looking for four gigawatts of compute power by the early 2030s, one source said." (CNBC)

> "The company 'runs primarily on Oracle Cloud Infrastructure in the U.S. and Oracle will continue to be our primary cloud infrastructure provider.'" (CNBC, TikTok U.S. spokesperson)

> "A job advert posted by TikTok states that the company is 'shipping a flagship B2B AI product at the frontier of large-model inference and creative automation.'" (CNBC)

> "At Oracle's own capex per megawatt, the bill is $85bn to $134bn if Oracle buys the chips and builds the capacity. Who would sign that contract remains unknown." (CTOL Digital, 24 October)

> "Any capacity it names for a TikTok contract will have to come out of the same 850 megawatts a quarter." (CTOL Digital, 24 October)

Also reported by: https://www.ctol.digital/news/tiktok-us-4-gigawatt-compute-oracle-capacity/ (secondary full text used above for Oracle arithmetic), https://magica.com/news/tiktok-us-seeks-four-gigawatts-computing-capacity (used only for the 200M-user figure), https://seekingalpha.com/news/4656692-tiktoks-us-entity-seeking-four-gigawatts-of-compute-power---cnbc (teaser, not used).
