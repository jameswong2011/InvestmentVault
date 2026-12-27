---
date: 2026-12-27
tags: [research, semiconductors, memory, 000660, FORM]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://www.vlsi.kr/en/sk-hynix-hbm-probe-card-localization-en/'
source_type: deep-dive
propagated_to: ['000660', FORM]
---

# SK Hynix HBM Probe Card Localization

## Thesis Delta

Consensus in this vault, as written in [[Theses/FORM - FormFactor]] §Industry Context "Structural force #1", holds that the three HBM suppliers "cannot afford supply-chain risk in test, so they pay full price for FORM's qualified cards rather than push for second-source", and FORM §Key Non-consensus Insights #2 adds that customers cannot substitute because "the probe-card design is co-engineered with the stack design at the architecture stage". This source implies SK hynix is now doing what that framing rules out: it is qualifying three Korean probe card makers, TSE, Micro2Nano and PMT, for HBM, because overseas delivery lead times moved beyond one year and concentration in one main supplier became a production-disruption risk. FormFactor still supplies more than 80 percent of SK hynix HBM probe card volume by an industry estimate, much HBM4 probe card volume is already ordered overseas, and industry sources expect meaningful Korean mass-production volume in 2028 at the earliest. Consensus assumes HBM customers will not push for a second probe-card source → this source implies SK hynix is opening one for schedule insurance, with any effect on FormFactor's share deferred to 2028 and dependent on follow-on orders that have not been reported.

For the held name, [[Theses/000660 - SK Hynix]], the delta is narrower. The source identifies a supply-side gate the thesis does not track: probe cards screen DRAM dies before stacking, so a missing card can idle test capacity even when wafers are ready. That is a schedule risk on HBM output, not a demand or pricing signal. No conviction or status change is proposed.

## Summary

VLSI Korea's explainer (status line December 26, 2026) relays Dealsite (December 23, 2026), DigiTimes via Crypto Briefing (December 24, 2026) and FormFactor's Q3 fiscal 2026 SEC release (October 28, 2026). Its central claim is that SK hynix is qualifying TSE, Micro2Nano and PMT for HBM production after overseas delivery lead times moved beyond one year, with shortages of PCB materials and components adding to the delay. Industry sources told Dealsite that SK hynix had previously preferred proven overseas products even at a higher price, because HBM yield and mass-production stability carried more weight than card cost. The article reads a lead time beyond one year as changing that calculation, and says the trigger is "schedule risk first and localization policy second".

The mechanism runs through known-good-die economics. A probe card electrically connects chips on a wafer to a tester, so defective dies can be screened out before stacking. Each HBM stack combines several DRAM dies that must all work, and one bad die can scrap the good dies stacked with it; higher stack counts raise the cost of a screening miss. DigiTimes reports that HBM needs roughly three times as many probe cards as standard DRAM, so HBM test capacity consumes cards faster than conventional DRAM lines. The article concludes that "test supply now sits directly on the path between HBM wafer output and shippable HBM stacks".

The dependency is mutual. FormFactor supplies more than 80 percent of SK hynix HBM probe card volume, by an industry estimate reported by Dealsite, and MJC (Micronics Japan) supplies some of the remainder. In the other direction, SK hynix accounted for 20.7 percent of FormFactor revenue in the latest quarter. FormFactor reported third-quarter fiscal 2026 revenue of $280.5 million for the quarter ended September 26, 2026, up 38.4 percent year over year and 8.6 percent quarter over quarter; the article's arithmetic puts SK hynix at about $58 million of that quarter. FormFactor co-developed probe cards with SK hynix from the HBM development stage, process knowledge the article says a new entrant must reproduce.

The candidates sit at different points on the roadmap. TSE has been qualifying an HBM4E probe card, for the seventh HBM generation, since the second quarter of 2026. Micro2Nano is in the final stage of HBM4 qualification, for the sixth generation, and its evaluation has taken longer than expected; its April 22, 2025 company notice says its HBM EDS probe card passed a qualification test, which the article labels a company claim. PMT is also in HBM qualification. Samsung localized earlier through Korea Instrument.

On timing, industry sources expect Korean makers to complement volumes overseas suppliers cannot deliver on time through 2027, with meaningful mass-production volume in 2028 at the earliest. Extra verification follows qualification, adding time between a pass and production orders. SK hynix has not publicly confirmed a timeline, and no confirmed production orders to the three are reported. The article argues that qualification can change bargaining power before volume, because a qualified second source gives SK hynix a credible alternative in delivery negotiations even at small share. Its counter-argument is that qualification is not order share, that the proven-supplier preference had a sound basis, and that lead times could normalize as overseas capacity expands, leaving Korean makers with only overflow orders.

## Framework

The source names no framework, but applies two reusable structures.

**Five-link causal chain.** (1) The AI-driven HBM expansion race pushed overseas probe card lead times beyond one year. (2) That delay repriced single-supplier risk, because test capacity became a schedule bottleneck. (3) SK hynix opened qualification to TSE, Micro2Nano and PMT. (4) Qualification plus extra verification takes time, and much HBM4 card volume was already ordered overseas. (5) Meaningful Korean share therefore lands in 2028 at the earliest, about one to two years after the December 2026 news. The source's verification calendar then checks qualification passes, conversion into production order share, SK hynix's share of FormFactor revenue moving from 20.7 percent, Korean overflow volume through 2027, and meaningful Korean mass-production volume in 2028, treating a pass as necessary but not sufficient.

## Evidence

All figures are from the VLSI Korea article unless marked as vault context.

| Item | Figure | Provenance |
|---|---|---|
| Overseas probe card delivery lead time | beyond one year | [1×: Dealsite via vlsi.kr] |
| FormFactor share of SK hynix HBM probe card volume | more than 80 percent (industry estimate) | [1×: Dealsite via vlsi.kr, industry estimate] |
| SK hynix share of FormFactor revenue, latest quarter | 20.7 percent | [1×: DigiTimes via Crypto Briefing via vlsi.kr] |
| FormFactor Q3 FY2026 revenue (quarter ended September 26, 2026) | $280.5 million; +38.4 percent YoY; +8.6 percent QoQ | [web: FormFactor SEC filing via vlsi.kr] |
| SK hynix revenue at FormFactor, one quarter | about $58 million [est.: 280.5 × 0.207 = 58.06] | [est.] |
| HBM probe card need vs standard DRAM | roughly three times | [1×: DigiTimes via Crypto Briefing via vlsi.kr] |
| TSE HBM4E qualification start | since Q2 2026 | [1×: Dealsite via vlsi.kr] |
| Micro2Nano earlier pass | HBM EDS probe card passed, notice April 22, 2025 (company claim) | [1×: Micro2Nano notice via vlsi.kr] |
| TSE supply to Samsung HBM | since Q1 2026 | [1×: Dealsite via vlsi.kr] |
| Korean complement role / meaningful volume | through 2027 / 2028 at the earliest | [1×: Dealsite via vlsi.kr, industry view] |
| Confirmed production orders to the three | none reported | [1×: vlsi.kr disclosure] |

Vault context, kept separate from the article:

| Item | Figure | Provenance |
|---|---|---|
| 000660.KS in [[Live Portfolio]] | Full (25%+) holding | [[Live Portfolio]] Holdings table |
| 000660 conviction / status | low / active | [[Theses/000660 - SK Hynix]] frontmatter |
| FORM conviction / status | medium / monitoring; not held | [[Theses/FORM - FormFactor]] frontmatter |
| SK hynix share of FORM revenue, Q1 2026 | 29.5 percent | [[Theses/FORM - FormFactor]] §Mental Models |
| SK hynix share of FORM revenue, Q2 (quarter ended Jun 27) | 24.3 percent | [[Research/2026-07-30 - FORM PhotonCap July 29 HBM CPO Probe Cards - deep-dive]] |
| Decline Q1 to latest-quarter 20.7 percent | 8.8 percentage points [est.: 29.5 − 20.7] | [est.] |
| FORM switching cost per stack design | 12–18 month requalification cycles | [[Theses/FORM - FormFactor]] §Key Non-consensus Insights #2 |

The vault's 29.5 and 24.3 percent readings and the article's 20.7 percent are all shares of FormFactor revenue, but the vault does not state whether its figures are quarterly or trailing, and the article's figure is attributed to DigiTimes. The downward sequence is suggestive, not a verified series, and a falling SK hynix share can come from faster growth at other FormFactor customers, so it is not evidence of Korean substitution.

## What is new versus prior vault coverage

No Research note covers SK hynix probe card localization. The closest prior coverage concerns testers: [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]] records Korean insurgents Digital Frontier and UniTest winning SK hynix HBM4 wafer-tester orders. What is new is SK hynix, the customer FormFactor co-developed HBM cards with, opening qualification to three Korean makers, for delivery reasons rather than price. FORM §Industry Context lists "TSE-Korea" among captive probe-card divisions; the article does not say whether its TSE is that company, so the identification is unconfirmed.

## Contradiction Check

- **[[Theses/FORM - FormFactor]] §Industry Context, "Structural force #1: HBM oligopoly tightens vendor leverage upstream"**: challenges. The claim that HBM suppliers "pay full price for FORM's qualified cards rather than push for second-source" is contradicted in direction by SK hynix opening qualification to three Korean makers. The motive is delivery time, not price, so the pricing half is not directly tested. The source's counter-argument that lead times could normalize limits the challenge.
- **[[Theses/FORM - FormFactor]] §Key Non-consensus Insights #2, "Customer concentration in HBM is a moat rather than a risk"**: challenges the claim that customers cannot substitute, but not the switching-cost mechanism. The insight puts requalification at 12–18 months per stack design, and the article is consistent with slow qualification: Micro2Nano's HBM4 evaluation "has taken longer than expected", and extra verification follows a pass. A moat that slows substitution fits; one that prevents it does not.
- **[[Theses/FORM - FormFactor]] §Conviction Triggers**: not touched. The CLOSE leg "FORM loses >2 of 3 HBM4 sockets at SK Hynix/Samsung/Micron to Technoprobe or MJC" requires a lost socket, and none is reported; as written it would not capture share lost to TSE, Micro2Nano or PMT, a wording gap rather than a trigger event. The LOW leg on management acknowledging HBM4 probe-card pricing pushback is not touched, since the article frames the trigger as schedule risk. Flag only.
- **[[Theses/000660 - SK Hynix]] §Outstanding Questions, "How much additional supply can reach customers without a new fab opening?"**: relevant. That question separates good bits from packaging yields and installed tools from new clean rooms. Probe card availability is a further constraint of the same kind, since a missing card can idle test capacity even when wafers are ready. The article does not size the lost output.
- **[[Sectors/DRAM & HBM Memory]] yield-driver table, "Test capacity & KGD methodology"**: supports the mechanism. That row says known-good-die screening matters because "test escape sets stack rebuild cost"; the article adds the roughly three-times probe card intensity of HBM.
- **[[Theses/000660 - SK Hynix]] §Conviction Triggers**: no touch. The HIGH condition's "equivalent qualified Korean/Japanese second source" belongs to the Namics EMC materials leg, not probe cards. The LOW and CLOSE conditions and the forward review tests concern Samsung's Rubin allocation, HBM pricing, CXMT, hybrid-bonding yield, contract quantities and position size. None is scored here. No conviction or status change is proposed.
- **Mental models**: [[Mental Models/Industry - Semiconductors]] #2 · qualification-gate — a gate held by co-engineering is being opened by the customer because delivery, not performance, failed; the gate slows entrants without keeping them out.

## Source caveats

- The more-than-80-percent FormFactor share is an industry estimate, and the 20.7 percent figure is attributed to DigiTimes through a relay; neither is a company disclosure quoted in the extract.
- The 2028 timing is an industry view; SK hynix has not publicly confirmed a timeline.
- "Qualifying" is not "qualified". The only pass described is Micro2Nano's April 22, 2025 company claim about an earlier generation.
- The causal chain and counter-argument are VLSI Korea analysis, not reported facts.

## Source Excerpts

> "SK hynix is qualifying three Korean probe card makers, TSE, Micro2Nano and PMT, for HBM production after overseas delivery lead times moved beyond one year, according to Korean reporting published on December 23, 2026."

> "FormFactor supplies more than 80 percent of SK hynix HBM probe card volume, according to an industry estimate reported by Dealsite. MJC, also known as Micronics Japan, supplies some of the remainder."

> "SK hynix accounted for 20.7 percent of FormFactor revenue in the latest quarter, DigiTimes reported through the December 24 Crypto Briefing relay."

> "HBM also needs roughly three times as many probe cards as standard DRAM, DigiTimes reported through Crypto Briefing on December 24"

> "Meaningful mass-production volume for Korean makers comes in 2028 at the earliest, in the industry view reported by Dealsite. SK hynix has not publicly confirmed a timeline, Crypto Briefing noted on December 24."

> "Analysis: qualification is not order share, and the proven-supplier preference had a sound basis, because a screening error costs stacked good dies."

> "No confirmed production orders to TSE, Micro2Nano or PMT are reported here."
