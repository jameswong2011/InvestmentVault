---
date: 2026-09-15
tags: [research, Compute-AI, Neoclouds, Power-BtM, SPCX, NBIS, NVDA, CRWV, META, BE, datacenter-moratoriums]
sector: Compute & AI
ticker: SPCX
source: 'https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums'
source_type: deep-dive
propagated_to: [SPCX, NBIS, NVDA]
---

# Everyone Says Datacenter Moratoriums Are Killing the US Buildout. We Mapped All 300 of Them

## Thesis Delta
Consensus is pricing the 2026 wave of local and state datacenter moratoriums as a binding brake on the US AI-capacity buildout — headline counts of 300+ townships plus New York / Texas / Pennsylvania / Oregon executive actions read as “legislated halt,” with knock-on fear for GPU offtake, neocloud COD dates, and Texas-heavy campus pipelines → SemiAnalysis’s parcel-level Moratoriums Tab against the Datacenter Industry Model implies the opposite near-term read: only ~2.3 GW of planned capacity is genuinely delayed (local ~1,525 MW + NY EO ~0.8 GW), the +38 GW US IT-capacity 2027 forecast barely moves, and the Texas ERCOT audit is net bullish for behind-the-meter (BtM) operators and generation suppliers. For the live book that maps to [[Theses/SPCX - SpaceX]] (Brownsville de-annexation as jurisdictional exit), [[Theses/NBIS - Nebius]] / [[Theses/CRWV - CoreWeave]] (BtM / already-powered campuses gain relative to queue-bound greenfield), and [[Theses/NVDA - Nvidia]] (2026–27 delivery substrate intact). Conviction/status unchanged — this reframes which §Power / §Permitting / §COD assumptions `/sync` should touch.

## Summary
SemiAnalysis’s September 15, 2026 deep-dive is the third consecutive debunk in a series that first dismantled the “datacenters take all the water” narrative (January) and then the “half of 2026 US capacity is cancelled” claim (June). The new claim under attack is that moratoriums are killing the US buildout. Methodologically the piece refuses to treat ordinance *counts* as capacity *impact*: the team built a Datacenter Moratoriums database covering 400+ local instruments across 17 states (proposal → enactment → expiration / lift / replacement / rejection), then matched every active restriction to the project-level pipeline that underpins the Datacenter Industry Model — 6,000+ facilities tracked via property records, permits, power-usage data, FOIA, and real-time / historical satellite imagery. Research analysts plus research agents tested each instrument against parcels: does the boundary reach the campus, is the ordinance still in force, does the project still need the frozen approval, can the developer redesign / relocate / litigate around it, and is something else already gating the schedule? Only when every filter fires simultaneously does SemiAnalysis book megawatts as *delayed* rather than merely *exposed*.

The quantitative headline is stark. Model forecast: +38 GW of US datacenter IT capacity delivered in 2027 — more than double 2026 — of which 22 GW is already under vertical construction and the remaining 16 GW “planned” is mostly financed, in siteworks, or preparing vertical. Against that pipeline, roughly 2.3 GW of planned capacity is genuinely delayed by local moratoriums plus New York’s Executive Order 62. At the local level, ~20 GW sits inside a restricted boundary but only 1,525 MW is delayed — three projects (an AWS Ohio campus, a powered-land developer campus in Pennsylvania, and a Colorado site) account for essentially all of it. New York’s EO touches ~1.4 GW of planned ≥50 MW campuses needing discretionary DEC permits, but only ~0.8 GW faces a meaningful order-attributable delay (Stream ~340 MW and Urbacon ~135 MW at ~six months each; Blockfusion ~300 MW at eight to ten months), all of it 2028-or-later delivery. Texas Governor Abbott’s August 3 directive pausing new ERCOT large-load interconnection approvals until a statewide audit completes is framed as “all hat and no cattle” for base-load projects (≤~four months administrative delay) and as a structural *acceleration* of BtM demand: the pause gates grid interconnection without touching islanded or already-powered campuses, and SemiAnalysis’s June BtM work already had behind-the-meter powering more than half of new US capacity from 2028, with 75 GW of firm BtM equipment orders — more bound for Texas than any other state.

Politically the piece treats the 2026 restriction wave as election-year signaling more than durable statewide policy. Both Hochul and Abbott bypassed legislatures to impose pauses they control and can revoke ahead of the November 2026 elections; Oregon’s September 8 pause applies only to state-owned land (pre-pipeline by SemiAnalysis’s site-control bar) and Pennsylvania’s EO 2026-05 is a conditional GRID diligence regime, not a hard stop. Thirteen statewide bills died in 2026 with almost none reaching a floor vote — evidence that the statewide channel plateaus rather than compounds. Locally, Michigan (45 enacted) and Ohio (40) lead ordinance counts yet Michigan carries effectively zero pipeline exposure because sequencing and by-right industrial zoning let large campuses (Cannoli/Google, Project Flex, Related Digital via consent judgment) proceed. Developer responses are relocation, redesign (Meta-linked Randee LLC withdrawing rezoning in Howell Township pending a new ordinance), litigation, and jurisdictional exit — the last illustrated by SpaceX / Brownsville, where the city de-annexed 444 acres under contract days before a proposed moratorium vote, tied to a $220M regional water commitment. Net: moratoriums *could* delay the buildout at greater scale, but they are not yet at that scale; the live investment implication is compositional — where MW gets built, which projects move, and how they are powered — not a near-term cancellation of the US capacity stack that feeds NVDA offtake and neocloud CODs.

## Framework / Mental Model
**Exposed MW vs delayed MW (Moratoriums Tab filter stack).** A project is *exposed* if it sits inside a restricted geographic boundary. It is *delayed* only if every one of the following is simultaneously true: (1) the moratorium reaches the parcel (county instruments typically stop at city lines — AWS Atlanta, STACK Lithia Springs, T5 Fairburn, Microsoft Tyrone sit on land county pauses cannot touch); (2) the instrument is enacted and still in force (not merely proposed, lapsed, lifted, or replaced); (3) timeline overlap — the project still needs the frozen approval and is not so far out (2028+) that a 3–6 month pause expires years before the critical permit; (4) use coverage — most instruments hit hyperscale above a MW / sqft threshold or crypto only; (5) no redesign around the gate (e.g., BtM generation if the freeze is meter energization); (6) project still active (cancelled / withdrawn / downsized MW is not “moratorium-delayed”); (7) no vested rights, development agreements, grandfathering, federal pathway, public-utility carve-out, consent judgment, or state preemption. Miss any one filter and the ordinance is irrelevant to the forecast. Cumulative effect SemiAnalysis prints: 300+ local instruments → ~1,525 MW actual delay.

**Counting ordinances ≠ counting megawatts.** Ordinance proliferation is a leading indicator of *political* temperature (organized opposition, Gallup / Tokenomics sentiment, election-year candidate pledges) but a poor proxy for *capacity* risk. Michigan’s top national ordinance count with ~zero pipeline exposure is the worked counterexample; New York’s thinner local wave with a binding statewide EO is the reverse. Analytical rule: measure project-by-project at the MW-tranche level; never infer state risk from jurisdiction counts.

**Election-year pause playbook (governor-controlled, legislature-bypassing).** Fast executive instruments (NY EO 62; TX PUCT/ERCOT audit directive; OR state-land pause; PA GRID conditional permitting) let incumbents facing November 2026 re-election signal oversight to anti-datacenter voters while denying the pro-moratorium camp a stronger statutory instrument. Trade-off axes: legislation (slow, broad, veto-exposed — Maine veto of 18-month bill); executive order (fast, narrow, reversible); ballot initiative (slowest, broadest, veto-immune — Ohio needed >413k signatures). Dead-bill evidence (13 bills dying in committee / tabled / sine die / vetoed) is SemiAnalysis’s strongest signal that the statewide channel plateaus.

**Restriction → BtM / by-right / incumbent reallocation.** Instruments that gate *grid interconnection* without touching on-site generation widen the option value of not needing the queue. Beneficiaries: operators with power already secured, fully islanded campuses, turbine / genset / fuel-cell OEMs and gas midstream (Energy Model tracks 30+ suppliers plus every BtM DC power order), and land with existing entitlements or by-right data-processing zoning. Losers relative: speculative greenfield needing rezoning + queue position in politically hot townships. This is compositional, not a net US MW cancel.

## Evidence

| US capacity forecast (Datacenter Industry Model) | Figure | Tag |
|---|---|---|
| US DC IT capacity delivered 2027 | +38 GW (more than double 2026) | [web: SemiAnalysis DIM] |
| Of which under vertical construction | 22 GW | [web: SemiAnalysis DIM] |
| Of which “planned” (mostly financed / siteworks / prep vertical) | 16 GW | [web: SemiAnalysis DIM] |
| Facilities tracked in model | 6,000+ | [web: SemiAnalysis] |
| Forecast stability | Barely moved over last 12 months despite bi-weekly client updates | [web: SemiAnalysis] |
| Total genuinely delayed (local + NY EO) | ~2.3 GW planned | [web: SemiAnalysis Moratoriums Tab] |

| Local moratoriums — exposure vs delay | Figure | Tag |
|---|---|---|
| Local moratoriums / bans enacted nationwide | 300+ (as of Sep 2026) | [web: SemiAnalysis] |
| Broader database (full lifecycle instruments) | 400+ across 17 states | [web: SemiAnalysis] |
| Capacity inside a restricted local boundary | ~20 GW | [web: SemiAnalysis] |
| Actually delayed by local instruments | 1,525 MW (7.6% of exposed) | [web: SemiAnalysis] |
| Projects accounting for delayed MW | 3 (AWS Ohio; PA powered-land campus; Colorado site) | [web: SemiAnalysis] |
| Live restrictions with no modelled planned capacity | ~80% (pre-emptive) | [web: SemiAnalysis] |
| Top-4 states share of local instruments | ~half (MI, OH, NC, GA) | [web: SemiAnalysis] |
| Michigan enacted / proposed | 45 / 7 | [web: SemiAnalysis] |
| Ohio enacted (83% in 2026 alone) | 40 | [web: SemiAnalysis] |
| Ohio residential bill shock (mid-2025, PJM capacity) | +25.7% YoY average | [web: SemiAnalysis] |
| Michigan pipeline exposure despite top ordinance count | Effectively zero | [web: SemiAnalysis DIM] |

| Binding local case — NorthPoint near Scranton, PA | Figure | Tag |
|---|---|---|
| Township resolution | Unanimous, June 2026 | [web: SemiAnalysis] |
| First buildings previously scheduled | Q4 2026 start | [web: SemiAnalysis] |
| Special exception / land-development status at freeze | Not yet obtained or filed | [web: SemiAnalysis] |
| Community benefits package still pursued | $165M proposed | [web: SemiAnalysis] |
| Effect | Entitlement delayed into 2027; moratorium is binding constraint | [web: SemiAnalysis] |

| Developer responses / carve-outs | Figure | Tag |
|---|---|---|
| SpaceX Brownsville de-annexation | 444 acres pulled from city zoning days before proposed moratorium | [web: SemiAnalysis] |
| SpaceX water-infrastructure commitment tied to vote | $220M regional | [web: SemiAnalysis] |
| Meta-linked Randee LLC (Howell Twp, MI) | Withdrew rezoning; intends reapply after ordinance finalized | [web: SemiAnalysis] |
| Related Digital (Saline Twp, MI) | Sued over exclusionary zoning → consent judgment Oct 2025 | [web: SemiAnalysis] |
| Cannoli / Google (MI) | Industrial land; data processing already permitted use; site plan predated pause | [web: SemiAnalysis] |
| Lyon Twp Project Flex | Already approved; 180-day pause cannot affect | [web: SemiAnalysis] |
| Howell Twp moratorium | 6 months Nov 2025; extended +6 months May 2026 | [web: SemiAnalysis] |
| Sunbury, OH moratorium | Apr 15, 2026 → Jan 2027 | [web: SemiAnalysis] |

| New York EO 62 (Jul 14, 2026) | Figure | Tag |
|---|---|---|
| Threshold | New DCs ≥50 MW; discretionary state environmental permits paused | [web: SemiAnalysis] |
| NYISO queue datacenter requests by mid-2026 | ~12 GW | [web: SemiAnalysis] |
| Planned capacity touched | ~1.4 GW (all 2028-or-later) | [web: SemiAnalysis] |
| Meaningfully delayed by EO | ~0.8 GW | [web: SemiAnalysis] |
| Stream Data Centers campus (pending DEC apps) | ~340 MW; ~6 months delay max attributable | [web: SemiAnalysis] |
| Urbacon, Niagara Falls | 135 MW; ~6 months likely | [web: SemiAnalysis] |
| Blockfusion, Niagara Falls | 300 MW (AI customer prelim); construction not before late 2029; 8–10 months cost | [web: SemiAnalysis] |
| TeraWulf, Ithaca | 300–400 MW; construction Q1 2028; company says plans unchanged | [web: SemiAnalysis] |
| Riverview near Buffalo | 200 MW; shelved on local opposition; EO unlikely binding | [web: SemiAnalysis] |
| RDCD Act (legislature) vs EO | Broader 20 MW / 1-year statutory pause declined; EO narrower; RDCD veto highly likely | [web: SemiAnalysis] |
| 2026–27 SemiAnalysis forecast impact | Intact (at-risk MW disproportionately out-year) | [web: SemiAnalysis] |

| Texas Abbott audit directive (Aug 3, 2026) | Figure | Tag |
|---|---|---|
| Instrument | Pause new grid-connection approvals for DCs in ERCOT interconnect until audit / verification | [web: SemiAnalysis] |
| Batch Zero backlog context | ~205 GW across 326 Large Load applicants | [web: SemiAnalysis] |
| ERCOT provisional Batch Zero classifications issued | Sep 3, 2026 (slipped from Aug 7 / Aug 31) | [web: SemiAnalysis] |
| Categories | Base Load (preserved, modeled not re-evaluated); Studied Load (MW via system study); Excluded | [web: SemiAnalysis] |
| Facilities cleared other ERCOT gates now in audit | 17 facilities; 6.6 GW | [web: SemiAnalysis] |
| Audit → verification report / PUCT review | Dec 10 / Dec 17 target | [web: SemiAnalysis] |
| Base-load administrative delay estimate | ≤~4 months | [web: SemiAnalysis] |
| Batch Zero study original window | Sep 2, 2026 – Apr 9, 2027 — remains paused; Seely: will not meet Apr 9 | [web: SemiAnalysis] |
| SemiAnalysis political read | Election-year move ahead of Nov 3, 2026 gubernatorial; “all hat no cattle” (Miller) | [web: SemiAnalysis] |
| BtM implication | Bullish — gates ERCOT interconnect only; islanded / power-secured projects outside scope | [web: SemiAnalysis] |

| Pennsylvania / Oregon / statewide channel | Figure | Tag |
|---|---|---|
| PA EO 2026-05 (Shapiro, Aug 18) | GRID requirements + local approval before DEP; pull from Fast Track; ban NDAs | [web: SemiAnalysis] |
| PA counted as statewide pause? | No — conditional diligence, not expiring hard stop | [web: SemiAnalysis] |
| OR Kotek pause (Sep 8) | State-owned property easements / leases / sales through Jul 1, 2027 | [web: SemiAnalysis] |
| OR forecast impact | None — pre site-control; not in DIM pipeline | [web: SemiAnalysis] |
| States weighing moratoriums / comparable 2026 | 17 | [web: SemiAnalysis] |
| Dead statewide bills 2026 | 13; almost none reached floor vote | [web: SemiAnalysis] |
| Maine | 18-month bill vetoed; failed override (only bill to reach governor) | [web: SemiAnalysis] |
| Ohio ballot signature threshold cited | >413,000 by Jul 1, 2026 | [web: SemiAnalysis] |

| Sentiment / BtM / who benefits | Figure | Tag |
|---|---|---|
| US voters unfavorable on datacenters (Aug poll, Tokenomics) | 46% unfavorable (24% very); 29% favorable | [web: SemiAnalysis Tokenomics] |
| Oppose new DC in own city/town | 46% (30% strongly) | [web: SemiAnalysis Tokenomics] |
| AI favorable / unfavorable (same poll) | 46% / 34% | [web: SemiAnalysis Tokenomics] |
| BtM share of new US DC capacity from 2028 (prior SA) | >half | [web: SemiAnalysis Jun 2026] |
| Firm BtM equipment orders counted | 75 GW (more bound for TX than any other state) | [web: SemiAnalysis prior week] |
| Chevron Project Kilby (Permian) off-grid for MSFT campus | 2.67 GW plant ≈ 2 GW Microsoft campus | [web: SemiAnalysis] |
| Ramaswamy OH gubernatorial pledge (Aug) | No new DC unless eliminates nearby electricity bills + full property tax + water/farmland rules | [web: SemiAnalysis / X] |

## Contradiction Check
- **Challenges the consensus “moratoriums kill the US buildout” narrative that would haircut [[Theses/NVDA - Nvidia]] near-term offtake and neocloud COD visibility.** SemiAnalysis’s own DIM still prints +38 GW US IT capacity in 2027 with 22 GW already vertical; delayed MW (~2.3 GW) is rounding-error vs that stack and almost entirely 2028+ / pre-construction. Supports the thesis reading that power / permitting *composition* (BtM vs grid, by-right vs rezoning) matters more than ordinance headlines for GPU delivery. Does **not** fire any NVDA → HIGH/LOW trigger; conviction/status unchanged. Mental-model touch: scarcity / bottleneck walks from GPUs → power → *politics of power*, but the politics are not yet canceling MW at scale.
- **Supports [[Theses/SPCX - SpaceX]] §permitting / jurisdictional-arbitrage color via the Brownsville worked example.** De-annexation of 444 acres + $220M water commitment days before a proposed city moratorium is exactly the “jurisdictional exit / carve-out” response class SemiAnalysis catalogs — constructive for the claim that well-capitalized developers with leverage navigate local pauses rather than abandon campuses. Maps to Live Portfolio SPCX without implying a conviction change; watch whether similar tools appear at other Starlink / xAI-adjacent Texas parcels as ERCOT audit politics heat into November.
- **Supports [[Theses/NBIS - Nebius]] and watch [[Theses/CRWV - CoreWeave]] on the BtM / already-powered relative-winner frame.** Texas audit gates ERCOT interconnection applicants; operators with power secured or islanded sit outside the instrument. SemiAnalysis explicitly calls the audit bullish for BtM development and for turbine / genset / fuel-cell suppliers (watch [[Theses/BE - Bloom Energy]] on the equipment-supplier sleeve). Aligns with prior vault BtM work (75 GW firm orders; BtM >half of new US capacity from 2028). Contradiction vs any residual thesis assumption that “Texas pause = Texas COD slippage for everyone”: base-load with paper trail ≤~4 months admin; Studied Load waits on an open-ended study; BtM / islanded may *accelerate*.
- **Touches [[Theses/META - Meta]] only as developer-response color (Randee LLC Howell Twp withdraw-and-reapply), not as a campus-COD shock.** Useful as evidence that hyperscalers treat local moratoriums as redesign / sequencing problems, consistent with Meta’s broader US campus program continuing through ordinance waves. No META conviction trigger fired.
- **Does not overturn Live Portfolio power-constraint bear case — it relocates it.** SemiAnalysis is explicit that moratoriums *could* delay the buildout if they become materially more widespread and restrictive; Gallup / Tokenomics already show datacenters more unpopular than AI; Ramaswamy-style campaign pledges raise the political cost of approvals; open-ended Texas process is the real risk (political, not procedural). Honest low-signal slice for the book: Oregon and most of Michigan’s ordinance stack are noise to modelled MW; the three binding local projects + NY ~0.8 GW are the only near-evidence of schedule move. Flag for `/sync`: update power / permitting Log lines on SPCX, NBIS, NVDA, CRWV, META, BE — do **not** change conviction or status.

## Source Excerpts
> “Today, we estimate that roughly 2.3 GW of planned capacity is genuinely delayed because of local moratoriums and New York’s executive order, the two categories of policy intervention for which we can establish a direct project-level impact.”

> “At the local level (i.e., cities, townships, counties), of the roughly 20 GW sitting inside a restricted boundary, only 1,525 MW is delayed. Three projects account for the delayed MW: an AWS campus in Ohio, a powered land developer campus in Pennsylvania, and a site in Colorado.”

> “New York’s moratorium touches roughly 1.4 GW, but we estimate only about 0.8 GW faces a meaningful delay directly attributable to the order.”

> “Texas adds perhaps three-four months of administrative delay for base-load projects in the ERCOT interconnection queue, but is offset by an acceleration of behind-the-meter demand. For projects that never needed the grid, it means nothing at all, making it a net positive for BtM developers and on-site generation suppliers.”

> “In June (US Grid Constraints: Towards 40GW+ of Behind-The-Meter Datacenter by 2028?), we showed BtM powering more than half of new US datacenter capacity from 2028. Last week… we counted 75 GW of firm BtM equipment orders, more of them bound for Texas than any other state.”

> “A moratorium only matters to our forecast if it applies to a specific project, covers the project’s parcel, and blocks an approval that the developer still needs. Therefore, determining the actual MW impact requires a parcel-level, project-by-project analysis.”

> “Capacity already under construction, or fully permitted and about to start, is out of reach altogether, since these instruments freeze new applications rather than revoke approvals already granted. That covers all of 2026 and most of 2027.”

> “Just days before a proposed datacenter moratorium was up for consideration, the city voted to de-annex 444 acres that SpaceX was under contract to purchase, taking the land outside the city’s zoning authority. SpaceX tied the deal to a $220 million commitment for regional water infrastructure…”

> “Beyond the political noise, we view the Texas audit as bullish for BtM development. The directive applies only to datacenters seeking interconnection through ERCOT, so the main beneficiaries are operators with power already secured and the suppliers of on-site generation equipment.”

> “Almost none of the thirteen dead bills were defeated on a floor vote. … We think this is the strongest single piece of evidence that the statewide channel plateaus rather than compounds, because the constraint is not opposition to the bills so much as the reluctance of anyone with agenda-setting power to own them.”

> “Our Datacenter Industry Model forecasts +38GW of Datacenter IT capacity delivered in the US in 2027, more than double that of 2026. Of that total, 22GW is under vertical construction, while the remaining 16GW ‘planned’ is, in majority, already financed, doing siteworks and preparing for vertical construction.”
