---
date: 2026-12-28
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-28 (section-targeted, active-book focus, incremental vs 25 Dec)

## Thesis Delta

The Holdings table in [[Live Portfolio]] is unchanged: `000660`, `NBIS`, `ANT` and the `BTCUSD` short at Full; `NET`, `PANW` and `MRVL` at Medium. Its marks are still the 8 Dec 09:06 refresh, 20 days old, and are not used as current prices anywhere below. No scan ran on 26 or 27 Dec (weekend), so this delta covers 25 Dec 19:04 to 28 Dec.

Four things are new since the 25 Dec scan:

1. **000660: the HBM contest now has a product answer and a sharper share case, and the China-fab outcome has a shape.** SK hynix started industry-first 8-Hi HBM4E mass production on 27 Dec, for customer qualification rather than volume. Against that, Omdia puts Nvidia's share of HBM demand at 43% in 2027, three research houses expect Samsung to lead 2027 HBM, and Samsung is reported to plan over ₩20T of HBM4E lines. The no-veto position on S.6088 is unchanged from 25 Dec; what is new is the reading that the best case for Wuxi and Dalian is a freeze at today's technology.
2. **NBIS: the short end of GPU pricing now has a number, and it points down.** The one-year B200 offtake price reportedly fell from a $5.5 peak to $4.17, about 24% lower, while CoreWeave repeats that 2027 demand is 10x its spare supply. A second used-supply channel appeared: US-held exporter inventory that can no longer ship. Steptoe's reading says the remote-access rules that would drive Southeast Asian resale are not operative until BIS writes them.
3. **ANT: a forward growth estimate lands just under a trigger threshold, and the SpaceX bill is priced as a temporary premium.** Barclays estimates Q4 2026 revenue growth of about 14% q/q, just under the 15% leg of the first → LOW trigger. Citi puts the SpaceX rate at up to 3.6x cloud rates, models an exit by Q3 2027 and a compute-margin path of 28% → 13% → 26%.
4. **Demand expectations stepped down again.** TrendForce cut its 2027 AI server shipment growth forecast for the second time in December, to 28–29% from roughly 30% earlier in the month and 36% in October, and J.P. Morgan cut TSMC CoWoS consumption forecasts for the first time since Q1 2025. Neither item has a Research note; both sit in the 27 Dec News Brief.

The BTC short, the MRVL Second Request and the NET and PANW items have no new evidence that changes their 24/25 Dec ranking. MRVL gains one mild negative by omission.

No conviction or status field was changed.

## Summary

| Rank | Holding (weight / conviction) | Status vs 25 Dec | Tension | Impact | Next command |
|---:|---|---|---|---|---|
| 1 | **000660** (Full / low) | Changed, two-sided | Early 8-Hi HBM4E qualification start against a three-house 2027 Samsung crossover, Omdia Nvidia demand share 43%, and a TrendForce server-growth cut; 31 Dec licence and Kinex windows in 3 days | High | `$stress-test 000660` |
| 2 | **NBIS** (Full / medium) | Changed | One-year B200 offtake −24% from peak and a second used-supply channel, against repeated 10x demand claims; 1 Jan Vineland generator stop in 4 days | High | `$deepen NBIS` (Conviction Triggers, rental-rate leg) |
| 3 | **ANT** (Full / medium, draft) | Changed | Barclays ~14% Q4 q/q estimate sits just under the 15% LOW leg; SpaceX premium modelled as temporary; 5 Jan lock-up step in 8 days | High | `$deepen ANT` |
| 4 | **BTC short** (Full / medium, long-case file) | Unchanged carry-over | No cover rule; Strategy cost basis on file still $46.4K | High | `$deepen BTC-CRYPTO` |
| 5 | **MRVL** (Medium / medium) | Carry-over, mild new negative | Mizuho's ASIC roadmap omits Marvell; 9 Feb votes with the FTC review open | Medium | `$stress-test MRVL` |

## Ranked opportunities

### 1. 000660: an early HBM4E start meets a sharper 2027 share case (changed, two-sided)

- **Topic**: Whether early 8-Hi HBM4E production changes the 2027 HBM share path, and whether the AI-server growth cuts reach HBM volume or only commodity DRAM.
- **Why now**: Four 28 Dec notes and three 27 Dec notes touch 000660, and the 31 Dec licence expiry and 16-Hi Kinex window are three days away.
- **Vault connection**:
  - [[Research/2026-12-28 - 000660 - SK hynix HBM4E 8-Hi mass production starts early - news]]: mass production of the 8-Hi, 32 GB stack began on 27 Dec, ahead of the 2027 schedule, because customer demand concentrated on 8-Hi. Over 16 Gbps per pin, about 20% better power efficiency, and theoretically 1.5x as many stacks per DRAM die as 12-Hi. The note says mass production is a qualification step, not evidence of volume deliveries. [[Daily Intel/2026-12-28 - Trade Report]] scores it supportive, materiality 4 of 5, with no primary document, named order or shipment volume.
  - [[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]]: Omdia projects Nvidia's share of HBM demand falling from 71% to 57% to 43% by 2027; Goldman, TrendForce and Counterpoint expect Samsung to overtake SK hynix in 2027. Offsets in the same note: 2026–27 HBM volumes locked under LTAs with prepayment and penalty clauses, and 2027 HBM supply prices set 50–90% above 2026.
  - [[Research/2026-12-27 - 000660 MU NVDA - Samsung Plans 20 Trillion Won HBM4E Build of up to 160,000 Wafers - news]]: a reported plan of over ₩20T and up to 160,000 wafers a month, 30,000–40,000 converted from conventional DRAM; TrendForce's 24 Dec revenue-share path has SK hynix falling from 45% to 32% and Samsung rising from 34% to 40%. The capacity figures are unconfirmed.
  - [[Daily Intel/2026-12-27 - News Brief]] (ticker section, Linkdood relay): TrendForce cut 2027 global AI server shipment growth to 28–29%, from roughly 30% earlier in December and 36% in October, and 2028 to about 8% from 10%, citing export restrictions on overseas compute rentals, US data-centre delays and shortages of HBM and server CPUs. The brief's own read is two-sided: a risk to HBM volume growth, but shortages could sustain pricing.
  - [[Research/2026-12-28 - 000660 - Trump Reportedly Rules Out a Veto on the China Chip Bill SK Hynix China Fabs Just Lost Their Way Out - news]]: the no-veto statement repeats the 24 Dec NBC interview already used on 25 Dec. New is the "frozen fabs" reading: the existing-fab exemption does not restore upgrades, because US licensing since 2025 allows maintenance tools only. The author says the cost shows up over time and is not by itself a reason to sell, with SKHY at 2.4x forward at the 24 Dec close. [[Research/2026-12-27 - 000660 - SK Hynix China Fab Tool Licences Expire 31 December with Renewal Clouded - news]] adds that a missing annual licence would not necessarily stop shipments, because batch approvals remain possible.
- **What is carried, not new**: the DDR5 2Gx8 spot fall of 16% in December, the $10B outside fund, the seven-year LTA extensions and the Alibaba/Tencent report from 21 Dec. No 26–28 Dec note updates the spot series.
- **Lower relevance, new**: [[Research/2026-12-28 - 000660 - SK hynix ADRs Trade 44 Above Seoul Shares Despite Nasdaq Listing - news]] shows the ADRs at a 40.8% December average premium to the Seoul line, with the 177.9M-share conversion cap blocking arbitrage. It weakens the listing-as-re-rating assumption and touches no fundamental. [[Research/2026-12-27 - 000660 FORM - SK Hynix Qualifies Korean HBM Probe Card Makers as FormFactor Lead Times Pass a Year - deep-dive]] adds a schedule risk in HBM test, with no lost output reported.
- **Counter-evidence**: The 8-Hi start is the first product datapoint since 22 Dec that favours SK hynix, and the 1.5x stack yield per die links HBM output to server DRAM supply (Insight #2 in the trade report's reading). Contracted HBM prices for 2027 are set higher, not lower. The TrendForce cut cites component shortages as one cause, which supports pricing. The China-fab profit share is small.
- **Model trigger**: `Industry #4` tech-curve race, on the HBM4E generation; `Industry #10` anchor-customer concentration, as Nvidia's demand share falls; `Industry #9` spot leads contract; `[G-10]` base rate on share erosion in a triopoly (L1).
- **Disconfirmation**: the share forecasts, the server cut and the frozen-fab reading lean cautious, and the early HBM4E start is the one item pointing the other way. The agreement among the cautious items is the reason to test whether contracted HBM volumes and prices hold through the share rotation.
- **Falsifier**: SK hynix's 28 Jan results show 2027 HBM pricing up and HBM4/HBM4E volume guidance that does not concede share, and a named customer qualifies 8-Hi HBM4E for volume in 1H 2027.
- **Priced-in check**: `partially priced`. [[Sectors/DRAM & HBM Memory]] records the sell-side already on the HBM-erosion view; an early 8-Hi qualification start ahead of Samsung's reported March 2027 HBM4E ramp is less discussed.
- **Expected impact**: High.
- **Suggested approach**: `$stress-test 000660` with the 25 Dec cases (extra module purchases cut 25%, 50%, 100%) plus a 2027 HBM share case at TrendForce's 32% revenue share with prices +50–90%, and record the 31 Dec licence and Kinex outcomes.

### 2. NBIS: short-tenor GPU prices fall while demand claims stay high (changed)

- **Topic**: Whether falling short-tenor GPU prices and added used supply compress the short-long spread that funds the 2027 build.
- **Why now**: Four 27 Dec notes and two 28 Dec notes bear on Nebius pricing or funding, and 16 of 58 Vineland generators must stop on 1 Jan.
- **Vault connection**:
  - [[Research/2026-12-27 - NBIS CRWV NVDA - CoreWeave Says 2027 Demand Is 10x Spare Supply as B200 Offtake Falls to 4.17 - news]]: the one-year B200 offtake price fell from a $5.5 peak to $4.17, about 24% lower [est.], with no unit, provider or date given. The 10x demand claim is not new (10 Nov, 8 Dec). [[Theses/NBIS - Nebius Group]] Risks says the 2027 prepayment pool depends on short contracts pricing at about 2.25x long ones.
  - [[Research/2026-12-27 - NBIS NVDA CRWV - Export Curbs Leave Used Nvidia Servers Unsold and Test GPU Collateral - news]]: restrictions on chips leaving the US leave resellers holding "ready to ship" Nvidia servers, a different channel from the Southeast Asian installed base in the 25 Dec SemiAnalysis relay. The resale market trades about $1B a year against holders of $25–50B of chips, so small-lot prices do not test collateral in a forced fleet sale. No price decline is reported.
  - [[Research/2026-12-28 - ANT NBIS - Anthropic Pays SpaceX Up to 3.6x Cloud Rates per Citi - news]]: Citi cites Nebius Q3 pricing above $25M per MW-year on one-to-five-year deals, with short-term clusters above twice the reserved rate. If the premium for speed shrinks, Nebius's short-term pricing is the exposed part; the short-term revenue share is not disclosed.
  - [[Research/2026-12-27 - NBIS NVDA 000660 - Steptoe Maps S.6088 Licensing Remote Access and BIS Rulemaking Gaps - deep-dive]]: BIS must write the remote-access licence within 60 days of enactment, at a compute threshold it has yet to set. The Southeast Asian resale channel from 25 Dec therefore depends on rules not yet written.
  - [[Research/2026-12-27 - NBIS NVDA CRWV - SoftBank Pauses SB Energy IPO and Tests the 500 Billion Ohio Campus - news]]: Nvidia's backstop of up to $105B "hinges on" SB Energy financing and completing the site. Read-through to the sector funding regime, not a Nebius contract.
- **Carried over, unchanged**: the SemiAnalysis Southeast Asian resale estimate (90,000–180,000 GPUs, Q1 2027) and the Vineland deadlines (16 of 58 generators stop 1 Jan; all 58 off and removed by 16 Apr 2027, 75 days before the last Microsoft tranches are due).
- **Counter-evidence**: The 27 Dec News Brief carries a headline-only item, "Nvidia H100 rental price rises 22% to $3.28 an hour", which points the other way; it has no body and no date for the move. CoreWeave's demand claims remain high. Nebius's Microsoft and Meta contracts are not priced off spot. [[Sectors/Neoclouds & GPU-as-a-Service]] heuristic 26 frames funded neoclouds as able to hold 2027 capex while unfunded operators take the cut.
- **Model trigger**: `Industry #10` anchor-customer concentration, applied to the funding chain; `[G-9]` loss asymmetry; `[G-4]` frenzy over-build, where installed capacity becomes cheap substrate.
- **Falsifier**: One-year B200 or H100 contract prices recover toward their peaks through Q1 2027, and Nebius's next disclosure shows short-term pricing at or above twice the reserved rate.
- **Priced-in check**: `partially priced`. Neoclouds are priced as levered GPU-rental cyclicals; a divergence between demand claims and short-tenor prices is less discussed.
- **Expected impact**: High.
- **Suggested approach**: `$deepen NBIS` on Conviction Triggers, adding the B200 offtake series and the H100 headline to the rental-rate leg proposed on 25 Dec, and keep the Vineland dated rules.

### 3. ANT: a growth estimate just under the LOW leg, and a temporary SpaceX premium (changed)

- **Topic**: Whether Q4 growth near 14% q/q starts the path to the first → LOW trigger, and whether exiting the SpaceX premium restores compute margin before the lock-up supply arrives.
- **Why now**: Three 28 Dec notes bear on ANT growth, compute cost and commitments, and the next lock-up step (up to 303M shares) is 5 Jan.
- **Vault connection**:
  - [[Research/2026-12-28 - ANT AVGO - Barclays Flags Anthropic Growth Slump and Broadcom Backstop - news]]: Barclays estimates about 14% q/q Q4 growth, implying about $19.3B against about $21.5B consensus. [[Theses/ANT - Anthropic]] → LOW requires q/q revenue growth below 15% while compute and infrastructure exceeds 60% of revenue in two consecutive 2027 quarters. The estimate is for Q4 2026, not a 2027 print, and gives no compute ratio, so no trigger is touched.
  - [[Research/2026-12-28 - ANT NBIS - Anthropic Pays SpaceX Up to 3.6x Cloud Rates per Citi - news]]: about $40B per GW a year for roughly 1 GW, up to 3.6x Citi's $11–14B cloud range, on 90-day cancellable paper; Citi expects an exit by Q3 2027 and compute margin of 28% (2026) → 13% (2027) → 26% (2028). The → HIGH trigger requires Anthropic to exit or reprice SpaceXAI capacity after the January/March 2027 windows without q/q growth falling below 20%.
  - [[Research/2026-12-28 - ANT SPCX - Anthropic Compute Deal with SpaceX Grows to up to 120.5 Billion Through 2029 - news]]: mostly confirmation of figures held since 8 Dec; the ceiling is on cancellable paper after the January and March 2027 windows.
  - [[Daily Intel/2026-12-28 - News Brief]] headline only: "Anthropic data center construction stalls for funding days after steel beams collapse". Unverified, no site named.
- **Carried over, unchanged**: the lock-up reconciliation from 24 Dec (fixed dates about 1.63B shares, 1.009B remaining; up to about 8.1B eligible across all steps) and the absence of a supply rule.
- **Counter-evidence**: Q3 growth of +47% q/q followed +144%, so deceleration is already in the thesis. The SpaceX exit is an option that lowers cost, which supports the barbell insight. Barclays' estimate basis is undisclosed.
- **Model trigger**: `[G-10]` base rate on growth deceleration and post-IPO supply; `[G-13]` expectations embedded in price; `[G-9]` loss asymmetry into lock-up supply.
- **Falsifier**: Reported Q4 2026 revenue growth at or above 20% q/q, or a disclosed compute ratio at or below 50% of revenue.
- **Priced-in check**: `partially priced`. [[Sectors/Frontier AI Model Labs]] says labs are read as the weakest link in the AI build, while ANT's multiple prices Anthropic's enterprise lead as durable.
- **Expected impact**: High.
- **Suggested approach**: `$deepen ANT` to enter the 424B4 lock-up schedule, add a supply rule, and add the Barclays estimate as a watch item against the 15% LOW leg ahead of the FY2026 10-K.

### 4. BTC short: unchanged carry-over

- **Status**: No 26–28 Dec research note or thesis edit touches the short. The 27 and 28 Dec News Briefs carry below-the-bar links only (a Robinhood 2027 quantum roadmap; bitcoin mining profitability as hashrate falls below 1 ZH/s). The 24 Dec ranking stands: no cover rule, and the Strategy cost basis on file is $46.4K against $75,340 in the 21 Dec filing.
- **Model trigger**: `[G-13]` expectations, `[G-9]` loss asymmetry.
- **Falsifier**: A demonstrated break of a live Bitcoin signature, or the draft upgrade stalling past end-January without agreed proposals.
- **Priced-in check**: `partially priced`, as on 24 Dec.
- **Expected impact**: High.
- **Suggested approach**: `$deepen BTC-CRYPTO` to add a short-specific section, correct the Strategy row and propose cover rules.

### 5. MRVL: carry-over with a mild new negative by omission

- **Status**: [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] forecasts custom ASICs at 54% of AI accelerator units in 2027 and names Broadcom, Credo, Lumentum and possibly MediaTek as beneficiaries, not Marvell. The omission is our inference, not a claim in the source, and repeats the DIGITIMES pattern. [[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]] gives an indirect read-through through custom-ASIC HBM demand and names no Marvell figure. The FTC Second Request of 21 Dec, the 9 Feb votes and the $3.2B fee stand as on 24 Dec.
- **Model trigger**: `[G-8]` capital allocation, `[G-9]` loss asymmetry.
- **Falsifier**: Both companies certify compliance before the vote and the FTC period ends without a challenge.
- **Priced-in check**: `partially priced`.
- **Expected impact**: Medium.
- **Suggested approach**: `$stress-test MRVL` on closing, delay and a blocked deal with the fee paid; the 7 Jan fireside chat is a possible venue for deal timing comments.

## Not ranked

- **NET (Medium / medium)**: [[Research/2026-12-27 - NET ANT SPCX - Cloudflare Radar 2026 Shows Bots at 60 Percent of HTML Requests and Claude Leading Agents - news]] shows real-time AI agents at 1% of verified bot requests in November, against about 19% search crawlers and 18% training crawlers. The thesis qualified its agentic-traffic insight; no revenue figure. Carried: the $8.6B deal question and the missing Conviction Triggers section.
- **PANW (Medium / medium)**: no 26–28 Dec research note. The 27 Dec News Brief repeats the 12th-acquisition and Terra Security items already carried.

## Cross-holding exposure

`NBIS`, `ANT`, `MRVL` and `000660` still share one AI-infrastructure funding factor, and the TrendForce server-growth cut and the J.P. Morgan CoWoS cut add a second downward revision to 2027 volume expectations. ANT and NBIS are linked through compute pricing: Citi's SpaceX premium and Nebius's short-term premium are both prices for speed, and the ANT bear case notes that a utilisation shortfall passed from the lab to rental suppliers lands partly inside the same book. S.6088 links 000660 and NBIS, but Steptoe's reading pushes the NBIS channel out to BIS rulemaking.

## Catalyst skim (read-only)

Sydney times (AEDT, UTC+11). US events converted from ET (UTC−5 in January).

| Date (Sydney) | Holding | Event | Source |
|---|---|---|---|
| Thu 31 Dec 2026 | 000660 | US equipment licences for Wuxi and Dalian expire; 16-Hi Kinex qualification window closes | _catalyst.md; thesis Catalysts (updated 28 Dec) |
| Thu 31 Dec 2026 / Fri 1 Jan 2027 (US) | 000660 / book | S.6088 presidential action; no-veto stated, signature not reported; 27 Dec reports (not ingested) say the bill may become law without signature | 28 Dec no-veto note |
| Fri 1 Jan 2027 | NBIS | 16 of 58 Vineland generators must stop | 24 Dec scan |
| Sat 2 Jan 2027 | NET | Belgium 1.1.1.1 resolver withdrawal (minor; revenue sized at nil) | _catalyst.md |
| Tue 5 Jan 2027 | ANT | Possible lock-up step, up to 303M shares (unreconciled to the 424B4) | _catalyst.md; thesis Catalysts |
| Thu 7 Jan 2027 | MRVL / NVDA | MRVL fireside chat and NVDA CES analyst Q&A (7 Jan 03:30 AEDT for NVDA); not earnings | 28 Dec Event Sweep; _catalyst.md notes |
| Sun 10 Jan 2027 | STX (not held) | China rare-earth suspension expiry | _catalyst.md |
| Just outside window: Thu 14 Jan 2027 | TSM (not held) | TSM Q4, first hard print | _catalyst.md |
| Just outside window: Fri 15 Jan 2027 | NET | Page-insights sharing default-on | thesis Catalysts |
| Later: 19 Jan, 2 Feb | ANT | Further lock-up steps, up to 353M each | _catalyst.md |
| Later: 28 Jan 06:00 | Book / BTC | FOMC 27 Jan 14:00 ET | _catalyst.md |
| Later: 28 Jan | 000660 | SK hynix Q4 results | _catalyst.md |
| Later: 9 Feb | MRVL | Marvell and Lumentum votes | thesis Catalysts |

## Trigger utilisation

`[G-9]` fired on four ranked ideas (NBIS, ANT, BTC, MRVL) and `[G-10]` on three (000660, ANT, and the post-IPO supply base rate). `Industry #10` fired twice (000660, NBIS), `Industry #4`, `#9`, `[G-4]`, `[G-8]` and `[G-13]` once each. `[G-7]` and both lenses did not fire on a ranked idea; the lenses were read for NET, PANW and ANT context only. `[G-9]` firing four times shows the scan still leans towards downside cases, as on 24 and 25 Dec.

## Scope and hygiene

- Reads covered the 25 Dec and 24 Dec scans, the Thesis Delta, Summary and "what is new" sections of all 16 research notes dated 27–28 Dec, the 27 and 28 Dec News Briefs (titles plus holding-relevant bodies), the 26–28 Dec Trade Reports, the 28 Dec Event Sweep, holding thesis frontmatter, Log entries for 27–28 Dec, Catalysts and Conviction Triggers, targeted Business Model reads for 000660, NBIS and ANT, and Investor heuristics for the DRAM, neocloud and frontier-lab sector notes.
- Mental Models read: Generalist - Overview, Industry - Semiconductors, Lens - Automation & AI Readiness, Lens - Value Layer Monopoly.
- No outside web checks were run; the bill-status caveat comes from the 28 Dec note's own dating caveat.
- Registry drift: keyword counts across the last 30 story logs show holding, HBM and export-control stories recurring on most days; BTC stories last scored ≥8 on 23 Dec. The `mrvl-trainium` watcher row is still `active` with expiry 2026-12-15. Proposal only.
- The Quartr coverage census was skipped (no Quartr access in this run).
- `_followups.md` holds more than 50 open entries, over its soft cap.

> **Graph update deferred**: run `$graph last` to register this note.

