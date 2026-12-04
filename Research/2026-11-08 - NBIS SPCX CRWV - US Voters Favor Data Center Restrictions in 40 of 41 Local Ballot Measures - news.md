---
date: 2026-11-08
tags: [research, daily-intel-triage, Neoclouds & GPU-as-a-Service, Data Center Power & Cooling, NBIS, SPCX, CRWV, midterms, ballot-measures, data-center-moratorium, Ohio, local-zoning]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://wccftech.com/u-s-voters-favor-data-center-restrictions-in-40-of-41-local-ballot-measures-putting-the-ai-boom-under-pressure/'
source_type: news
publication: 'Wccftech (Sebastian Castellanos), citing Ballotpedia''s 6 Nov analysis'
propagated_to: [NBIS, SPCX, CRWV]
---

<!-- vault_filename: 2026-11-08 - NBIS SPCX CRWV - US Voters Favor Data Center Restrictions in 40 of 41 Local Ballot Measures - news.md -->

# U.S. Voters Favor Data Center Restrictions In 40 Of 41 Local Ballot Measures, Putting The AI Boom Under Pressure

## Thesis Delta

Consensus after 3 November reads datacenter political risk top-down: which governors won, whether Texas resumes TCEQ permits after the 10 December ERCOT audit, and whether state statutes change in the 2027 sessions. This source implies the binding layer is also **bottom-up and already enacted**. Local voters sided with restriction in 40 of 41 datacenter ballot measures across ten states, including 5 outright bans, 12 partial bans and 3 six-month moratoriums. These are passed local measures, not campaign platforms. That makes them different in kind from [[Research/2026-11-05 - NBIS SPCX CRWV - Texas Ohio Georgia Data Center Risks After Democratic Election Wins - news]], where the hedge was "campaign ≠ law." The near-unanimous result says the site-level veto now works almost every time it reaches a ballot, whichever party is in the statehouse. That is the ground-level version of the bipartisan backlash SemiAnalysis flagged before the vote in [[Research/2026-11-01 - NBIS SPCX NVDA - SemiAnalysis Datacenter Backlash Goes Bipartisan Midterms 2028 Buildout - deep-dive]].

For the book, the read is **scarcity value for already-energised and already-permitted MW, plus a higher cost and longer timeline for greenfield**. It is not a demand cut. [[Theses/NBIS - Nebius Group]] and [[Theses/SPCX - SpaceX]] are not named, and no Nebius or SpaceX site is identified among the 41 measures. Ohio is the concentration point (21 of 41), and neither holding has a disclosed Ohio campus [analyst inference]. [[Theses/CRWV - CoreWeave]] is context only, as a sector-beta proxy for the post-election selling Reuters reported. Conviction-trigger touch: none fired. Flag-only for `$sync` against the NBIS active-power ramp legs (→ LOW/CLOSE on a >20%/>30% ramp miss) and the SPCX YE26 ≥2 GW nameplate leg, as a watch item for greenfield 2027–2028 phases. Conviction and status unchanged. Mental-model trigger (hypothesis for `$sync`): Industry · bottleneck migration. The constraint keeps moving from GPUs toward **energised-and-permitted MW in jurisdictions where local voters won't veto the site**.

## Summary

Wccftech (Sebastian Castellanos, 8 November 2026, 11:50am EST) reports Ballotpedia's 6 November tally of datacenter-related local ballot measures decided in the 3 November midterms. Voters in ten states approved 27 measures that restrict or formally oppose datacenter development and rejected 13 measures that would have facilitated or supported construction. Restriction therefore won 40 of 41 times. The single exception was Harwood, North Dakota, where residents rejected extra review requirements for certain industrial projects, datacenters included. Ohio alone accounted for 21 of the 41 measures, the most datacenter ballot contests of any state. That fits the Ohio moratorium pledge by Gov.-elect Amy Acton covered in the 5 November note, and it suggests organised local opposition in Ohio was already running ahead of state policy.

The measures differ a lot in force. Five were outright bans, twelve were partial bans and three were six-month moratoriums. The rest dealt with zoning, voter-approval requirements for future projects, financial guarantees (bonding or cost-recovery conditions on developers) or nonbinding statements of opposition. The author is careful about scope. The results "do not constitute a nationwide ban on data centers," and "many measures were narrowly targeted or advisory." The article does not give acreage, MW or named projects for any of the 41 measures, so the capacity actually affected cannot be estimated from this source.

The article ties the vote to electricity and water demand, higher household utility bills and environmental impacts. It cites the International Energy Agency's October 2026 report, which names electricity affordability, energy security and sustainability as the main constraints on continued AI infrastructure growth. It names Microsoft, Amazon, Google, Meta and Oracle as the capex spenders exposed, and NVIDIA and AMD as the accelerator suppliers whose demand depends on that spend. It repeats Altimeter Capital's Brad Gerstner estimate that political opposition could delay 10–15 GW of planned US datacenter capacity in 2027, and notes that this "remains an estimate... rather than a confirmed reduction in construction." It also cites Reuters on renewed selling pressure in AI-infrastructure names after the election.

The second half turns to memory. In a Wccftech interview, Micron acknowledged that datacenter demand has contributed to industry-wide DRAM shortages and that meaningful new manufacturing capacity is not expected until 2028. The author suggests a substantial slowdown in AI buildout could eventually ease memory pricing for consumers. He then hedges straight away: existing supply commitments, fab lead times and continuing AI demand mean cheaper DDR5 or GPUs are "far from guaranteed." His conclusion is that local opposition is now "another obstacle" alongside financial, infrastructure and energy constraints. That is a frictional framing, not a call that demand will collapse.

## Evidence

| Data point | Value | Provenance |
|---|---|---|
| Datacenter local ballot measures decided 3 Nov 2026 | 41, across 10 states | [1×: Ballotpedia via wccftech.com] |
| Measures where voters favoured restriction | 40 of 41 (~98%) | [1×: Ballotpedia via wccftech.com] |
| Restrictive / opposition measures approved | 27 | [1×: Ballotpedia via wccftech.com] |
| Pro-development measures rejected | 13 | [1×: Ballotpedia via wccftech.com] |
| Sole exception | Harwood, ND, rejected added industrial review | [1×: Ballotpedia via wccftech.com] |
| Outright bans | 5 | [1×: Ballotpedia via wccftech.com] |
| Partial bans | 12 | [1×: Ballotpedia via wccftech.com] |
| Six-month moratoriums | 3 | [1×: Ballotpedia via wccftech.com] |
| Ohio share of measures | 21 of 41 (~51%) | [1×: Ballotpedia via wccftech.com] |
| Gerstner estimate of politically delayed US capacity, 2027 | 10–15 GW (estimate, not confirmed) | [1×: wccftech.com, prior report] |
| New DRAM capacity timing (Micron) | meaningful adds not before 2028 | [1×: wccftech.com interview] |
| MW / named projects affected by the 41 measures | not disclosed | [web: wccftech.com] |

| Cross-check vs prior vault notes | Prior figure | This source |
|---|---|---|
| Backlash breadth (pre-vote) | 9 of 20 gubernatorial nominees in 13 states favour a pause [1×: SemiAnalysis] | 40 of 41 local measures go restrictive (post-vote, enacted) |
| 2027 risk sizing | SemiAnalysis: 2027 ~3/4 under construction, locked in; Sept read ~1.5–2.3 GW delayed | Gerstner 10–15 GW 2027 delay [est.], several times the SemiAnalysis figure |
| Ohio | Acton moratorium pledge; ~5% of planned US DC power (Wells Fargo) [Investing.com/247] | Over half of all local measures |

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]], §Conviction Triggers (active-power ramp legs) and the 2026-11-04 Mental Models entry on Pennsylvania as the exposed US site.** Supports the current framing more than it challenges it. The result raises the scarcity value of Nebius's energised and permitted MW and does not touch any disclosed campus. The challenge is to the *future-site optionality* assumption. If 40 of 41 local votes go restrictive, any NBIS greenfield phase not yet zoned (beyond PA/MO/NJ) carries a real local-veto probability, not a tail one. No trigger touch.
- **[[Theses/SPCX - SpaceX]], §Conviction Triggers (YE26 ≥2 GW same-definition nameplate) and the 2026-11-04/05 Mental Models entries on Texas onsite power and the capacity ladder.** Neutral to mildly negative on the 13 GW YE27 ambition. The Memphis pause already failed (see [[Research/2026-10-24 - SPCX - Memphis City Council Rejects 18-Month Data Center Pause - news]]), and the source names no SpaceX site and no Texas measure, so the YE26 leg is untouched. The pattern weakens confidence that later Colossus-style greenfield sites will clear local approval on schedule.
- **[[Theses/CRWV - CoreWeave]] (context, not held).** The Reuters-reported post-election selling is consistent with CRWV trading as the sector-beta proxy. It adds no company-specific evidence.
- **Sizing tension.** Gerstner's 10–15 GW 2027 delay is several times SemiAnalysis's view that 2027 is ~3/4 under construction and largely locked in. The source itself labels Gerstner a non-confirmed estimate. Treat the two as bracketing the range, and give more weight to SemiAnalysis's bottom-up model for 2027. Local ballot measures mostly bite on *future* sites, which strengthens the "2028 is the risk year" read over a 2027 cut.
- **Low-signal caveat.** The article is a Ballotpedia relay with no MW, project or company mapping, so it confirms the direction of the existing backlash thread more than it adds new capacity data. Its new contribution is the 40/41 hit rate and the Ohio concentration.

## Source Excerpts

> "voters across ten U.S. states approved 27 measures restricting or expressing opposition to data center development, while rejecting another 13 that would have facilitated or supported construction."

> "Five measures introduced outright bans, twelve imposed partial bans, and three established six-month moratoriums. Others concerned zoning regulations, voter approval requirements, financial guarantees, or nonbinding expressions of opposition."

> "Altimeter Capital's Brad Gerstner suggested that political opposition could delay between 10 and 15 gigawatts of planned data center capacity in 2027. That remains an estimate, however, rather than a confirmed reduction in construction."

> "these elections do not constitute a nationwide ban on data centers, and many measures were narrowly targeted or advisory."

Also relevant: [[Research/2026-09-15 - SPCX NBIS NVDA - SemiAnalysis Datacenter Moratoriums Mapped - deep-dive]] for the pre-election moratorium map and the September GW-delay sizing.
