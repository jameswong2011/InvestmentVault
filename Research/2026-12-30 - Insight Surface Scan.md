---
date: 2026-12-30
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-30 (section-targeted, active-book focus, incremental vs 29 Dec)

## Thesis Delta

The Holdings table in [[Live Portfolio]] is unchanged: `000660`, `NBIS`, `ANT` and the `BTCUSD` short at Full; `NET`, `PANW` and `MRVL` at Medium. Its marks remain those of 8 Dec 09:06 AEDT, 22 days old.

Four developments are new since [[Research/2026-12-29 - Insight Surface Scan]], which was saved at 19:05 AEDT on 29 Dec:

1. **NBIS: closed GPU rental rates now sit below the rents used to underwrite GPU loans.** A newly filed article puts late-December Ornn rates for H100 at $2.66 and B200 at $7.74. The December decline was already known; the cross-section against loan assumptions is new to the vault.
2. **000660: Q1 2027 memory forecasts now diverge by product.** TrendForce expects conventional DRAM contract prices up 3–8% and NAND contract prices down 3–8%, with redirected Greater China DRAM possibly retained as supplier inventory.
3. **ANT: large customers are contracting around data-centre intermediaries.** Dealroom details Fluidstack's partners withdrawing or starting new projects without it, and Anthropic taking direct tenancies.
4. **MRVL: DSP shortages now show up in module prices.** Some 800G transceiver prices rose 10% and some 1.6T modules 25–30%; the DSP shortage itself was recorded in October.

ACTIONABLE: yes, for research only. The items below warrant updates to existing stress tests and deep dives. No conviction trigger fired, and no conviction or status field was changed. [[Daily Intel/2026-12-30 - Trade Report]] records no trade.

## Summary

| Rank | Holding (weight / conviction) | Status vs 29 Dec | Tension | Impact | Next command |
|---:|---|---|---|---|---|
| 1 | **NBIS** (Full / medium) | Existing question, new evidence | Lower spot GPU rents and tighter credit both bear on Nebius renewals and 2027 funding | High | `$deepen NBIS` |
| 2 | **000660** (Full / low) | Existing question, new quantification | DRAM prices rise as volumes weaken; NAND contracts fall | High | `$stress-test 000660` |
| 3 | **ANT** (Full / medium, draft) | NEW detail | Direct leases remove intermediaries but extend fixed commitments, ahead of the 5 Jan unlock | Medium | `$deepen ANT` |
| 4 | **MRVL** (Medium / medium) | NEW | Higher module prices show DSP scarcity; Marvell's share of the gain is undisclosed | Medium | `$brief MRVL` |
| 5 | **MRVL** (Medium / medium) | Carry-over, minor new detail | Lumentum deal remains in regulatory review through the 9 Feb votes | Medium | `$stress-test MRVL` |

## Ranked opportunities

### 1. NBIS: GPU spot rents fall below loan-underwriting levels as buyers gain alternatives (new evidence)

- **Topic**: Whether lower spot and short-term GPU rents reach Nebius renewals and the terms of the debt and prepayments that fund its 2027 capex.
- **Why now**: Three NBIS research notes and the ANT Fluidstack note were filed on 30 Dec. Sixteen of 58 Vineland generators must stop on 1 Jan, and S.6088 becomes law the same day.
- **Vault connection**:
  - [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]]: Dushin published the Ornn data on 28 Dec at 22:09 AEDT, before yesterday's scan, but the vault filed it today. B200 fell 21% month on month to $7.74 and B300 about 31% from its peak to $9.70. H100 and B200 are 24–34% and 14–36% below the rents Dushin says GPU lenders underwrote to.
  - [[Theses/NBIS - Nebius Group]]: Nebius expects 75–85% of $40–45B 2027 capex from customer prepayments and contract-backed borrowing. Its Microsoft contract allows recovery of advances after specified delays, so weaker renewal prices and late delivery reduce funding together.
  - [[Research/2026-12-30 - NBIS - LTN Compute and Zettabyte Launch B300 and Self-Service GPU Clouds - news]]: LTN Compute and Zettabyte launched on 28 Dec, the latter selling hourly and monthly GPU rentals.
  - [[Research/2026-12-30 - NBIS - Cantor Cuts Nebius to Neutral as Delivery Risks Threaten 2027 Funding - news]]: the Cantor downgrade dates from 21 Dec and was already filed on 24 Dec. The addition is SemiAnalysis expecting at least four neocloud acquisitions of $500M or more in 2027.
- **Counter-evidence**: [[Daily Intel/2026-12-30 - Trade Report]] records one-year reserved B300 rates up 11.6% since 5 Nov. B200 is down only 1.7% from the 20 Dec Ornn reading of $7.87, and H100 is about 6% above its early-October level. Signed multi-year contracts delay any pass-through. Distressed sales of energised capacity could also benefit a better-funded buyer.
- **Model trigger**: `Industry #9` spot leads contract by one to two quarters; `[G-4]` installation booms transfer value from infrastructure builders to users; `Lens - Value Layer Monopoly §2` falling switching costs.
- **Disconfirmation**: All four notes weaken the case for scarce, high-priced rented GPUs, which is a reason to check whether they measure the same market. Most of the decline is in spot and short-term transactions, and year-end IT budget exhaustion explains part of it. The outside view from telecom and freight is that capacity prices fall after a build-out, but speculative and contracted capacity reprice at different speeds.
- **Falsifier**: Nebius discloses Q1 2027 renewals or new contracts at or above its late-2026 prices, and closes a 2027 secured facility at or below its previous secured borrowing cost.
- **Priced-in check**: `partially priced`. [[Sectors/Neoclouds & GPU-as-a-Service]] records consensus simultaneously treating neoclouds as contracted infrastructure and as a commodity rental cycle heading into a glut; the link from sub-underwriting spot rents to Nebius's own renewal prices is untested.
- **Expected impact**: High.
- **Suggested approach**: `$deepen NBIS`, mapping 2027 capacity by renewal date, applying spot and reserved rental cases to uncontracted capacity, and linking each case to customer prepayments and lender advances. → Run `$retro` 7d `NBIS` to quantify the market reaction.

### 2. 000660: Q1 DRAM price gains rest on fewer buyers while NAND contracts turn down (new quantification)

- **Topic**: Whether SK hynix holds Q1 and H1 2027 revenue when conventional DRAM prices rise only modestly, shipments weaken and NAND prices fall.
- **Why now**: TrendForce published on 29 Dec at 20:00 AEDT, after yesterday's scan. The Wuxi and Dalian equipment licences expire 31 Dec, and SK hynix reports Q4 results on 28 Jan.
- **Vault connection**:
  - [[Research/2026-12-30 - 000660 - TrendForce Q1 2027 DRAM Contract Prices Rise as NAND Turns to Oversupply - news]]: conventional DRAM Q1 contracts +3–8% q/q, NAND −3–8% q/q. Chinese clouds and overseas neoclouds cut server procurement; North American clouds absorb some of the supply and suppliers may hold the rest. NAND is expected to be oversupplied during 2027, and the decline starts in Q1 rather than the Q2 TrendForce expected in November. Enterprise SSDs are the only stable NAND category.
  - [[Theses/000660 - SK Hynix]]: its Industry Context records the 27 Nov TrendForce survey saying North American clouds had absorbed most server DRAM released by weaker Chinese orders. Today's forecast adds the possibility that suppliers retain some of it, and identifies enterprise SSD and Solidigm prices as the test of contained NAND weakness.
  - [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]: cheaper memory helps NBIS and ANT only if they keep buying servers; if customers defer whole clusters, both SK hynix and Nebius lose demand.
- **Counter-evidence**: [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]] has IDC forecasting 2027 memory revenue up 97% to $2.05T, but that forecast dates from 10 Dec. [[Daily Intel/2026-12-30 - News Brief]] carries a headline-only report that Samsung and SK hynix will skip NAND capacity expansion in 2027. The forecast DRAM increase works against the downside case in yesterday's first opportunity.
- **Model trigger**: `Industry #7` unit versus price growth; `Industry #3` inventory cycle; `Industry #10` anchor customer concentration; `Industry L1` reduced DRAM cyclicality.
- **Disconfirmation**: Yesterday's DRAM-pressure case and today's forecast disagree on the sign of Q1 contract prices. Firm DRAM prices achieved by withholding supply are consistent with either a durable shortage or an early downturn, so inventory is the distinguishing observation.
- **Falsifier**: SK hynix reports on 28 Jan that memory inventories are stable or falling, server DRAM customers have maintained additional orders, and Solidigm expects enterprise SSD prices to remain flat through H1 2027.
- **Priced-in check**: `partially priced`. [[Sectors/DRAM & HBM Memory]] records consensus extending the cycle through 2027 and arguing over a 2028 rollover, while the low forward multiple already reflects an eventual end to the cycle. A Q1 2027 NAND turn and supplier inventory would bring that rollover forward.
- **Expected impact**: High.
- **Suggested approach**: `$stress-test 000660`, updating yesterday's split case with DRAM +3–8%, NAND −3–8%, flat enterprise SSDs and lower bit shipments; retain the existing reconciliation of the two Mirae cash-flow measures and the ₩13.4tn fund.

### 3. ANT: direct data-centre leases shift control and duration onto Anthropic (new detail)

- **Topic**: Whether Anthropic's move to direct landlord contracts lowers its compute cost or mainly lengthens its fixed commitments.
- **Why now**: The Dealroom report was published 29 Dec at 23:55 AEDT. Up to 303M ANT shares become eligible to sell on 5 Jan.
- **Vault connection**:
  - [[Research/2026-12-30 - ANT - Anthropics neocloud Fluidstack loses data-centre partners as deals unravel - news]]: TeraWulf sold its majority stake in Abernathy to Fluidstack and its investors, Hut 8 announced a December project without Fluidstack, and Anthropic is to become the Barber Lake tenant after Fluidstack's lease. Cipher's overrun was nearly $1B. This is a single underlying report from The Information.
  - [[Theses/ANT - Anthropic]]: compute and infrastructure were 56.6% of revenue over nine months of 2026, and the base load is non-cancellable while Nvidia GPUs cover peaks. Its Industry Context records Google backstopping data-centre debt for Anthropic's campus.
  - [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]]: lower spot GPU rents improve Anthropic's position on flexible capacity, while fixed commitments still delay the benefit.
- **Counter-evidence**: None of the three Fluidstack cases is described as terminating a current lease. Fluidstack says it is deliberately becoming an owner and developer, funded partly by more than $2.3B of equity raised in 2026. Nebius owns most of its power pipeline, which fits a shift in value towards owners.
- **Model trigger**: `Lens - Value Layer Monopoly §2` layer-renter versus layer-owner; `[G-7]` return on incremental capital.
- **Disconfirmation**: Cheaper flexible GPUs and direct leases both read as cost improvements for Anthropic. The test is whether total cost falls after adding 10- to 20-year commitments and any premium paid for bridge capacity during delays.
- **Falsifier**: Anthropic discloses direct data-centre leases priced at or above comparable brokered leases, with terms that prevent it from reducing capacity when spot compute gets cheaper.
- **Priced-in check**: `partially priced`. [[Sectors/Frontier AI Model Labs]] records the market reading labs through their losses and commitments, and pricing Anthropic's enterprise lead as durable; no pricing for the new direct leases has been disclosed.
- **Expected impact**: Medium. The carried lock-up supply issue remains High for the position.
- **Suggested approach**: `$deepen ANT` before 5 Jan, adding the direct Kentucky and Barber Lake leases to the commitment schedule and still reconciling each unlock tranche to the 424B4.

### 4. MRVL: optical module price increases test who captures DSP scarcity (NEW)

- **Topic**: Whether higher transceiver prices mean Marvell is raising DSP prices, or instead push buyers towards designs without discrete DSPs.
- **Why now**: TrendForce published on 29 Dec. Marvell has a fireside chat on 7 Jan AEDT.
- **Vault connection**:
  - [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]]: some 800G products rose 10% and some 1.6T modules 25–30%. No DSP selling price was disclosed, and large hyperscalers receive priority.
  - [[Theses/MRVL - Marvell Technology]]: its Industry Context attributes Marvell's leverage to 80%+ share in 800G optical DSPs. Its LPO and CPO risks are alternatives that higher module prices make more attractive.
  - [[Theses/NBIS - Nebius Group]]: Nebius builds its own GPU clusters, and a smaller cloud operator has less priority for scarce components.
- **Counter-evidence**: The increases are uneven and concentrated in urgent spot orders. Changing optical architecture requires qualification. Chinese demand is reported to be accelerating, which supports volumes.
- **Model trigger**: `Industry #1` emerging bottlenecks; `Industry #8` architecture transitions remap bottlenecks.
- **Disconfirmation**: Rising optical prices and IDC's tight-supply forecast both support strong AI component demand. Both measure the upstream component market, while falling GPU rents measure what operators earn from deployed capacity.
- **Falsifier**: Marvell's early-March 2027 report shows interconnect revenue and gross margin flat or lower while large customers disclose wider deployment of LPO or CPO on links previously using Marvell DSPs.
- **Priced-in check**: `partially priced`. [[Sectors/Optical Networking & Photonics]] records the consensus bull case as continued hyperscaler capex and CPO adoption, and the bear case includes architectural substitution away from pluggables.
- **Expected impact**: Medium.
- **Suggested approach**: `$brief MRVL` ahead of the 7 Jan fireside, listing questions on DSP pricing, 1.6T supply and LPO adoption.

### 5. MRVL: Lumentum regulatory review (carry-over, minor new detail)

- **Topic**: The timing and cost of completing the Lumentum acquisition.
- **Why now**: China has threatened countermeasures if the US chip export bill, due to become law on 1 Jan, takes effect.
- **Vault connection**:
  - [[Research/2026-12-30 - MRVL - Lumentum Sets Feb 9 Vote as Marvell Fixed Ratio Offer Shrinks - news]]: adds the burdensome-condition limit on remedies and a cap of about 456M new shares. The fixed ratio of 4.5 Marvell shares leaves existing Marvell holders with about 67%; regulatory failure carries a $3.2B fee.
  - [[Research/2026-12-24 - Insight Surface Scan]] and [[Research/2026-12-29 - Insight Surface Scan]]: both already recorded that the FTC issued its second request. Today's note describes that fact as new to the vault because earlier Research notes had only anticipated it, but it is a carry-over.
  - [[Theses/000660 - SK Hynix]]: Chinese retaliation over S.6088 is a shared exposure through the Wuxi and Dalian fabs.
- **Model trigger**: `[G-8]` capital allocation.
- **Falsifier**: Marvell and Lumentum declare substantial compliance with the FTC and obtain Chinese clearance before the 9 Feb 2027 votes, without burdensome remedies.
- **Priced-in check**: `partially priced`. [[Sectors/Custom Silicon & Networking Semiconductors]] frames Marvell as a vertical integrator; the deal timeline itself is public, and neither regulator has disclosed a decision date.
- **Expected impact**: Medium.
- **Suggested approach**: `$stress-test MRVL` on the existing merger case, adding the remedies limit and a longer interim period.

## Not ranked and carry-overs

- **000660 cash flow**: the Mirae discrepancy and ₩13.4tn fund are carry-overs. [[Daily Intel/2026-12-30 - News Brief]] describes the existing Solidigm entity becoming AI Co., with enterprise SSDs moving to a new Solidigm Inc.; that description differs from the externally managed fund recorded in the thesis. The HBM4E 8-high start on 27 Dec was covered by the 28 Dec scan.
- **ANT unlocks and BTC short**: no new evidence on the unlock schedule. [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] still has no cover rule and still lists Strategy's cost basis as $46.4K. Today's BTC Log entries are all indirect. The Coinbase hack headlines and the Nscale Monarch steel collapse were briefed or filed earlier.
- **AI credit**: the SoftBank CDS figure of about 6% is newly stated in [[Daily Intel/2026-12-30 - News Brief]], but [[Research/2026-12-27 - NBIS NVDA CRWV - SoftBank Pauses SB Energy IPO and Tests the 500 Billion Ohio Campus - news]] already recorded SoftBank CDS at its highest since 2009.
- **Export controls**: S.6088 becoming law on 1 Jan is a carry-over.
- **NET and PANW (Medium / medium)**: today's notes add only indirect effects. The PANW acquisition of Terra Security was filed on 24 Dec. [[Daily Intel/2026-12-30 - News Brief]] reports a Google breach that stole Gemini model code; it gives no evidence of spending with PANW or NET.
- **Repeated figures**: the Bloomberg Intelligence 40% neocloud spending cut is the same 7 Dec revision and is not a second cut.

## Cross-holding exposure and blind spots

- Today's data split the AI chain between what suppliers charge and what compute earns. Optical modules and conventional DRAM are rising in price, while GPU spot rents and NAND prices fall. A decline in GPU rental returns would reach 000660 and MRVL later, through accelerator orders, and would reach NBIS first through renewals.
- ANT benefits from cheaper flexible compute at the expense of NBIS. The two Full positions therefore offset each other only partly, because both depend on credit to build capacity.
- ASML appears in 36 theses and CXMT in 27; Nscale appears in 24 and Fluidstack in 9. None has its own thesis. Fluidstack, TeraWulf, Hut 8 and Cipher are unmonitored links in Anthropic's capacity schedule.
- → Run `$retro` 7d for NBIS and 000660, the two Full positions with the largest change in evidence today.

### Coverage gaps

⚠️ Quartr unavailable — blind-spot screen skipped. No Quartr connector is available in this run. [[Daily Intel/2026-12-30 - Quartr Brief]] reports nothing new for 94 covered names.

### Registry drift

23 story logs from 1 Dec to 30 Dec contain 3,697 stories, all scored 8 or higher. Watcher matches below are approximate tests of each query against saved story text. Proposals only.

| Proposal | Anchor | Evidence |
|---|---|---|
| Extend `gpu-rerent` to B200, B300, Blackwell and Rubin | [[Theses/NBIS - Nebius Group]] | The query names only H100, Hopper and H200, and today's new rental data concern Blackwell |
| Add `ai-credit-cds`: (CDS OR "credit default swaps" OR "debt insurance") AND (Oracle OR CoreWeave OR SpaceX OR Nebius OR Nvidia OR SoftBank), expires 2027-06-30 | [[Theses/NBIS - Nebius Group]] | Carried from 29 Dec; 13 high-score stories on 9 days |
| Add `cxmt-commodity`, expires 2027-06-30 | [[Theses/000660 - SK Hynix]] | Carried from 29 Dec; 32 high-score stories on 12 days, watched only alongside equipment |
| Review `abf-hanwha`, `net-sase`, `net-commoditize`, `saas-seats` for rewrite or pause | existing | Zero matches across all saved stories |
| Renew or pause `mrvl-trainium` (expired 15 Dec); decide on `inferencex`, `sive-listing` and `spcx-supply` (expire 31 Dec) | existing | All four remain active; `mrvl-trainium` still matches 28 stories |

Stories mentioning Nebius fell from 170 on 1–15 Dec to 51 on 16–30 Dec, and Marvell from 78 to 24. SK hynix fell from 116 to 92. Average scores were slightly higher in the second half for these names. Most saved stories have no signal marker, and those markers record catalyst proximity, so no directional sentiment change can be measured.

## Research velocity and freshness

- Titles naming the ticker since 15 Dec, active theses: 000660 32, NBIS 22, NVDA 17, MRVL 9, CRWV 8, NET 6, AVGO 4, AMAT 3, PANW 3. ANT, a draft, had 21. Forty-three of 61 active theses had none.
- Attention follows exposure for 000660, NBIS and ANT. The BTC short is a Full position with one titled research note since 15 Dec, on 15 Dec.
- No active thesis is 30 days without a Log entry. The oldest active Log dates are CATL and STRIPE on 9 Dec; many other active theses last logged on 24 Dec.
- No thesis extraction reported a missing section. The extractor's last-five Log output for [[Theses/000660 - SK Hynix]] returned entries through 24 Dec, although later entries exist; today's content was taken from the current files and git changes. [[Sectors/Agriculture & Industrial Equipment]] lacks Key industry questions; [[Sectors/Precious Metals]] lacks Key industry questions and Competitive dynamics.

## Catalyst skim (read-only, 30 Dec 2026 through 13 Jan 2027)

Sydney dates (AEDT, UTC+11). Sources: [[_catalyst]] dated 27 Dec, thesis Catalysts sections and [[Daily Intel/2026-12-30 - Quartr Brief]].

| Date | Holding | Event |
|---|---|---|
| Thu 31 Dec 2026 | 000660 | US equipment licences for Wuxi and Dalian expire; 16-Hi Kinex qualification window closes |
| Fri 1 Jan 2027 | 000660 / NBIS / MRVL | S.6088 becomes law, extending remote-access and equipment controls |
| Fri 1 Jan 2027 | NBIS | 16 of 58 Vineland generators must stop; absent from the 27 Dec calendar |
| Sat 2 Jan 2027 | NET | Belgium 1.1.1.1 resolver withdrawal; revenue nil |
| Tue 5 Jan 2027 | ANT | Lock-up step, up to 303M shares; still unreconciled to the 424B4 |
| Thu 7 Jan 2027 | MRVL / NVDA | MRVL fireside chat; NVDA CES analyst Q&A at 03:30 AEDT |
| Sun 10 Jan 2027 | STX (not held) | China rare-earth suspension expiry |
| Tue 12 Jan 2027 | GAW (not held) | H1 2027 earnings |
| Wed 13 Jan 2027 | ALAB (not held) | Needham Growth Conference |
| Later: Thu 14 Jan 2027 | TSM (not held) | TSM Q4 results at 17:00 AEDT; Commercial Times reports 2027 capex of $80–85B versus $74.3B consensus |
| Later: Tue 19 Jan 2027 | ANT | Further lock-up step, up to 353M shares |
| Later: Thu 28 Jan 2027 | Book / 000660 | FOMC decision 06:00 AEDT; SK hynix Q4 results |

## Trigger utilisation

| Model | Ranked ideas |
|---|---|
| `Industry #9`, `[G-4]` | 1 |
| `Industry #3`, `#7`, `#10`, `L1` | 2 |
| `[G-7]` | 3 |
| `Industry #1`, `#8` | 4 |
| `Lens - Value Layer Monopoly §2` | 1, 3 |
| `[G-8]` | 5 |

No model fired on every idea. Only `Lens - Value Layer Monopoly §2` fired on more than one. Blind spots this run: `[G-1]`, `[G-2]`, `[G-3]`, `[G-5]`, `[G-6]`, `[G-9]`, `[G-11]`, `[G-12]`, `[G-13]`, `[G-14]` and `Lens - Automation & AI Readiness`. `[G-10]` was used as background for the outside view in idea 1. `[G-14]` would test the opposite case, that cheaper compute raises GPU demand.

## Scope and hygiene

- The shared extractor ran on all 115 theses and 55 sector notes (540K words) with no read errors. Reading prioritised live holdings and files changed since 29 Dec: the eight new research notes, today's News Brief, Trade Report and Quartr Brief, changes to macro and sector notes, summaries from other theses and macro notes, and targeted Business Model and Industry Context reads for NBIS, 000660, ANT and MRVL. The full extracted set, all 14 macro notes and all heavily cited research notes were not read in full.
- Mental Models read: Generalist - Overview, Industry - Semiconductors, Lens - Automation & AI Readiness, Lens - Value Layer Monopoly.
- ⚠️ `_followups.md` over 50 open entries — review/resolve backlog. It has 153 open entries; this run refreshes existing entries and adds none.
- The documented lock helper path `.agents/skills/_shared/vault_lock.py` does not exist. This run used the equivalent `.claude/skills/_shared/vault_lock.py`, acquiring the vault-wide lock for the write phase. No rename markers were present.
- [[Theses/ANT - Anthropic]] Industry Context formatting defects recorded on 29 Dec were not edited by this run.

> **Graph update deferred**: run `$graph last` to register this note.
