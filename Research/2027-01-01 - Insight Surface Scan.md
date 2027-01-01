---
date: 2027-01-01
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2027-01-01 (section-targeted, active-book focus, incremental vs 31 Dec)

## Thesis Delta

The Holdings table in [[Live Portfolio]] is unchanged: 000660, NBIS, ANT and the BTCUSD short at Full, and NET, PANW and MRVL at Medium. The table was last refreshed on 8 Dec 2026 at 09:06 AEDT, 24 days ago.

Eight Research notes were filed after [[Research/2026-12-31 - Insight Surface Scan]], seven of them from today's Daily Intel. Despite the US market holiday, they show memory contract prices splitting in two directions and put numbers on how far the 2027 AI build depends on outside capital. Lenders are still funding capacity backed by investment-grade customers.

ACTIONABLE: yes, for research only. No conviction trigger fired, and no conviction or status was changed. [[Daily Intel/2027-01-01 - Trade Report]] records no trade.

## Summary

| Rank | Holding (weight / conviction) | Status vs 31 Dec | Tension | Impact | Next command |
|---:|---|---|---|---|---|
| 1 | **000660** (Full / low) | NEW | PC DDR5 contract prices fall 9.8% and NAND 20.8% in two months, while Apple accepts about 30% more for Samsung mobile DRAM | High | $stress-test 000660 |
| 2 | **NBIS** (Full / medium) | Carry-over question, new evidence | CoreWeave credit recovers for Meta-backed loans; long-term Malaysian GPU quotes sit at $5.20–5.60 | High | $deepen NBIS |
| 3 | **ANT**, **NBIS** (Full / medium) | NEW connection | $1.2tn of 2027 hyperscaler capex needs external financing, and 40% of four clouds' signed orders come from OpenAI and Anthropic | High | $stress-test ANT |
| 4 | **MRVL** (Medium / medium) | Carry-over question, new detail | Advanced DSP waits extend to as late as end-2028 | Medium | $brief MRVL |
| 5 | **NBIS** (Full / medium) | NEW, headline only | Sharon AI reportedly ends $3.2B of contracts over a US chip rule on the day the new export law takes effect | Medium | $ingest |

## Ranked opportunities

### 1. 000660: memory weakness reaches PC and NAND contracts while mobile DRAM buyers pay premiums (NEW)

- **Topic**: Whether the consumer memory correction reaches the unreserved server DRAM that sets most of SK hynix's value.
- **Why now**: The 31 Dec 23:45 AEDT report is the first filed evidence of December declines in completed chip contracts. SK hynix reports Q4 on 28 Jan.
- **Vault connection**:
  - [[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]]: 16 Gb DDR5 chip contracts fell from $51 to $46 in December, −9.8%, because module makers bought less. PC vendors' DRAM inventory rose from 7–10 weeks to 12–15 weeks. NAND contracts fell 20.8% in two months. TrendForce cut its Q1 2027 PC DRAM forecast to 0–5% from 3–8%.
  - [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]: Sigmaintell reports Apple accepted roughly 30% more for Samsung mobile DRAM, and forecasts Q1 mobile increases of 13–21%. SK hynix's own mobile contracts are still being negotiated.
  - [[Theses/000660 - SK Hynix]]: Q3 server DRAM was ₩43.8tn, PC, mobile and consumer DRAM ₩22.4tn, and NAND including Solidigm ₩25.1tn of ₩104.6tn revenue. The valuation needs ₩69.8tn a year from 2029 against a central ₩78.0tn; three percentage points less retained pricing on both server DRAM and NAND exhausts that gap.
  - [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]] and yesterday's ASML order: new supply arrives years after equipment is ordered.
- **Counter-evidence**: Finished 16 GB DDR5 modules ($280) and DDR4 chips ($28) were flat. The Apple increase shows scarcity remains where suppliers divert wafers. A headline today says Samsung and SK hynix favour NAND upgrades over new capacity in 2027.
- **Model trigger**: Industry #9, inventory propagating from spot to contracts; Industry #7, price and unit divergence; Industry L1, rented pricing power in DRAM.
- **Disconfirmation**: Three weak readings, DDR5 chips, PC inventory and NAND, all concern consumer products, so counting them as separate confirmation would double count one channel. After a shortage, the first price declines often stay inside the segment where buyers hold the most inventory.
- **Falsifier**: Server DDR5 and enterprise SSD contract prices rise or hold through Q1 2027, and SK hynix reports on 28 Jan stable or rising overall realised DRAM prices per bit.
- **Priced-in check**: partially priced. [[Sectors/DRAM & HBM Memory]] records consensus expecting the cycle through 2027 with a possible 2028 rollover; yesterday's entry recorded December weakness as largely thin-volume spot trading.
- **Expected impact**: High.
- **Suggested approach**: $stress-test 000660 by product, keeping signed Q1 mobile increases separate from PC DRAM, server DRAM, HBM and NAND. Add the case where PC vendors defer purchases for a quarter and suppliers redirect PC output to servers, alongside yesterday's ASML and China licensing cases.

### 2. NBIS: lenders fund customer-backed GPU debt, while long-term rental quotes plateau (carry-over question, new evidence)

- **Topic**: How much of Nebius's 2027 capex can be financed, and at what rental rate and contract tenor.
- **Why now**: AWS B200 Capacity Blocks rise to $15.63 on 7 Jan, and 16 of 58 Vineland generators were due to stop today.
- **Vault connection**:
  - [[Research/2027-01-01 - NBIS CRWV - CoreWeave Bond Spread Falls to 928 Basis Points From 2026 Peak - news]]: CoreWeave's spread fell from above 1,200bp to 928bp. Its $4.35B project loan at about 7.4%, backed by a Meta contract, drew more than $10B of orders. Meta's own spread is 99bp.
  - [[Research/2027-01-01 - NBIS CRWV - Malaysian GPU Intermediary Holds Elevated Rental Rates - news]]: B300 quotes are $5.60 an hour for three years and $5.20 for five, bandwidth included, with no further increase planned. Jefferies put the B300 rate at which payback exceeds 24 months at $5.68, on a different product.
  - [[Theses/NBIS - Nebius Group]]: the July loan at SOFR +250bp used an investment-grade customer contract. It plans $40–45B of 2027 capex, 75–85% from prepayments and contract-backed financing, leaving $6–11B. Its Microsoft Blackwell rate is estimated at $3.35.
- **Counter-evidence**: [[Sectors/Frontier AI Model Labs]] notes that a financed delay before capacity goes live can support utilisation at clusters already operating. Lower memory prices, if they spread to servers, would reduce Nebius's equipment cost. The Malaysian figures are quotes from one intermediary, not signed transactions.
- **Model trigger**: [G-3], reflexive financing in which the same customer contract supports repayment and borrowing; [G-7], return on incremental capital.
- **Disconfirmation**: Better credit and stable long-term quotes point in the same direction, but the credit improvement followed about $3B of CoreWeave share and warrant issuance, which transferred risk to shareholders. CoreWeave still has $11B maturing in 2027 on the figure reported today.
- **Falsifier**: Nebius prices a Q1 2027 financing at or below SOFR +250bp and signs comparable multi-year renewals above $9 an hour without giving more than a small discount for longer terms.
- **Priced-in check**: partially priced. [[Sectors/Neoclouds & GPU-as-a-Service]] records investors treating neoclouds both as contracted infrastructure and as commodity rental. Today's Trade Report records NBIS down 10.6% against SKYY over one week, with no new company-specific news.
- **Expected impact**: High.
- **Suggested approach**: $deepen NBIS by splitting 2027 funding into investment-grade customer-backed projects and the $6–11B residual, and price multi-year contracts from long-term quotes rather than AWS list prices. → Run $retro 7d NBIS.

### 3. ANT and the AI holdings: hyperscaler growth now competes with Nebius for capital and depends on two labs (NEW connection)

- **Topic**: How the shift from internally funded to debt- and equity-funded hyperscaler spending changes Anthropic's contract terms and Nebius's funding.
- **Why now**: Up to 303M ANT shares may become eligible for sale on 5 Jan, ahead of Alphabet's and Meta's fourth-quarter capex details later in January.
- **Vault connection**:
  - [[Research/2027-01-01 - NBIS 000660 MRVL ANT - Big Tech 2027 Capex to Outspend Rest of SP 500 - news]]: Visible Alpha expects Amazon, Alphabet, Meta, Microsoft and Oracle to spend $1.2tn in 2027, above their internally generated cash through 2028. Morgan Stanley expects AI-related debt issuance to rise from about $670B to $940B. OpenAI and Anthropic account for 40% of $2.5tn of signed orders at four of these clouds.
  - [[Research/2027-01-01 - NBIS CRWV - CoreWeave Bond Spread Falls to 928 Basis Points From 2026 Peak - news]]: lenders gave investment-grade terms to a project backed by Meta, a stronger credit than either lab.
  - [[Theses/ANT - Anthropic]]: the variant depends on flexible GPU capacity absorbing a demand shortfall; converting that capacity into long-dated or prepaid commitments is a LOW trigger.
  - [[Daily Intel/2027-01-01 - News Brief]]: a report that Broadcom will lend Oracle up to $15.7B at 5.5% for OpenAI chips shows suppliers also financing that demand.
- **Counter-evidence**: None of the five companies has given a 2027 figure; the total is an analyst forecast. Larger capex supports orders at 000660 and MRVL, and Anthropic's existing SpaceX agreements still allow cancellation on 90 days' notice after their initial periods.
- **Model trigger**: Industry #10, anchor customer concentration; [G-4], transition to externally financed infrastructure build-out.
- **Disconfirmation**: Capex concentration, debt growth and lab concentration are three views of the same forecast chain. Hyperscalers still borrow at spreads of 23–99bp, and Oracle says it is fully funded to 2030.
- **Falsifier**: Anthropic signs new 2027 capacity on cancellable terms without prepayments, and Nebius raises its residual funding without more than 15% dilution while the five hyperscalers confirm higher 2027 spending.
- **Priced-in check**: partially priced. [[Sectors/Frontier AI Model Labs]] records the market treating labs as the weakest link in the build, visible in suppliers' credit spreads, while valuing Anthropic at about $1.68T basic.
- **Expected impact**: High.
- **Suggested approach**: $stress-test ANT before 5 Jan, adding to yesterday's SpaceX cases a case in which cash-constrained clouds require prepayments or firmer terms on replacement capacity. Use the same case in $deepen NBIS for competition for debt.

### 4. MRVL: DSP scarcity extends revenue visibility and gives buyers time to qualify alternatives (carry-over question, new detail)

- **Topic**: Whether longer DSP lead times raise Marvell's pricing or shift short-reach links to LPO and co-packaged optics.
- **Why now**: MRVL has a fireside chat on 7 Jan AEDT, and TSMC gives 2027 guidance on 14 Jan.
- **Vault connection**:
  - [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]: TrendForce says customers already wait more than a year and some new orders may arrive only at end-2028. Only Broadcom and Marvell reliably supply the most advanced DSPs.
  - [[Research/2026-10-03 - MRVL - 1.6T Optical DSP Yield Power Ramp - news]]: an earlier channel check put roughly two-thirds of Marvell's DSP production at Samsung, which conflicts with today's TSMC-centred account.
  - [[Theses/MRVL - Marvell Technology]]: LOW leg 3 requires OFC 2027 evidence that DSP lost more than 35% of 1.6T short-reach share to LPO. Marvell also sells its own LPO products at lower margin.
  - [[Daily Intel/2027-01-01 - Trade Report]]: TrendForce reported about a 10% rise in 1.6T DSP prices in 2026.
- **Counter-evidence**: AAOI's CFO attributed a refused order to TSMC's nine-month booking requirement and said its first-half 2027 supply is assured. No DSP allocation between Broadcom and Marvell was disclosed.
- **Model trigger**: Industry #1, emerging bottlenecks; Lens - Value Layer Monopoly §1B, realised pricing power.
- **Disconfirmation**: Today's note, the 30 Dec transceiver-price report and the DSP price increase all trace largely to TrendForce. Long lead times in semiconductor cycles often include duplicate orders that disappear when demand slows.
- **Falsifier**: Marvell reports in March 2027 flat or lower interconnect gross margin, or DSP lead times shorten to under six months before mid-2027.
- **Priced-in check**: partially priced. [[Sectors/Custom Silicon & Networking Semiconductors]] records Marvell as the second custom-silicon source beside Broadcom and as an optical DSP supplier whose attach revenue is contested.
- **Expected impact**: Medium.
- **Suggested approach**: $brief MRVL before 7 Jan with questions on firm versus cancellable backlog, the split of DSP production between TSMC and Samsung, DSP pricing, and LPO adoption.

### 5. NBIS: US chip rules reportedly cancel $3.2B of GPU cloud contracts (NEW, headline only)

- **Topic**: Whether the export law effective today removes overseas GPU tenants and adds capacity to the rental market.
- **Why now**: The US Export Controls Modernization Act took effect today, and yesterday's SK hynix China licensing question remains unresolved.
- **Vault connection**:
  - [[Daily Intel/2027-01-01 - News Brief]]: a score-9 headline-only item says Nvidia partner Sharon AI ended $3.2B of contracts over a US chip rule. Another item says forthcoming BIS rules on remote access will determine how far restrictions extend overseas.
  - [[Research/2027-01-01 - NBIS CRWV - Malaysian GPU Intermediary Holds Elevated Rental Rates - news]]: SMM expects Southeast Asian rents to weaken if BIS policy reduces Chinese companies' rentals and suppliers cannot find replacement tenants.
  - [[Research/2026-12-25 - NBIS 000660 NVDA - SemiAnalysis Sees Southeast Asia GPUs Forced to Market under Export Bill - news]]: SemiAnalysis estimated 25–50% of about 362,000 Nvidia GPUs at 13 Southeast Asian sites could reach the open market in Q1 2027, at quotes 15–30% below new builds.
- **Counter-evidence**: The Sharon AI item has no body, and no vault note connects Sharon AI to a Nebius customer. The new law largely writes existing restrictions into statute, and Nvidia's H200 reportedly remains eligible for sale.
- **Model trigger**: Industry #16, geopolitical bifurcation creating separate regional markets.
- **Disconfirmation**: Yesterday's export-control risk concerned SK hynix's Chinese factories; treating both as one event would merge equipment licensing with restrictions on GPU customers.
- **Falsifier**: The full report shows Sharon AI's contracts concerned hardware deliveries that do not release GPUs into the rental market, and BIS excludes existing overseas rental contracts from remote-access restrictions.
- **Priced-in check**: partially priced. [[Sectors/Neoclouds & GPU-as-a-Service]] records consensus divided between contracted infrastructure and a rental glut; the 1 Jan effective date has been on the vault calendar since December, but this cancellation has not been filed.
- **Expected impact**: Medium.
- **Suggested approach**: $ingest the full Sharon AI report, identify the affected GPUs and locations, and add any released capacity to the pricing cases in $deepen NBIS.

## Not ranked and carry-overs

### Other new items, not ranked
- **NET and ANT**: [[Research/2027-01-01 - NET ANT - AI Crawler Blocking Statistics - news]] relays StackScan's attribution of 84% of GPTBot blocks to Cloudflare-served sites. Only 6.88% of 90.8M sites block GPTBot in that crawl, and no payments are reported. Cloudflare's 15 Jan page-insights default remains the next test.
- **MRVL and optical inputs**: [[Daily Intel/2027-01-01 - Trade Report]] records Coherent's reported $601M indium phosphide framework with Guangzhi, including $165M of prepayments. It shows optical suppliers paying upfront for materials; direct exposure for Marvell is unverified.
- **PANW**: [[Research/2027-01-01 - NOW Cybersecurity and the Armis-Veza acquisition hurdle - synthesis]] examines ServiceNow's $8.874bn security acquisitions. It is competitive context only.
- **000660 HBM4E**: reports of early 8-high HBM4E production repeat news already in the vault from late December.

### Carry-overs
- **ANT and NBIS**: Anthropic's January–March cancellation windows on up to $3.1B a month of SpaceX compute remain open. A headline today says the $120.5B contract remains in force. The $278.5B headline on Anthropic's usage-independent commitments repeats the Google, Amazon and Microsoft total recorded on 31 Dec. A headline-only item adds that Google can soon exit its $920M-a-month SpaceX deal on 90 days' notice; the Google contract itself was already recorded. $stress-test ANT remains the first step.
- **ANT unlock**: the 5 Jan unlock of up to 303M shares is still unreconciled to the 424B4.
- **000660 China licences**: today's brief repeats that permits for China operations are delayed. It reports the ASML DUV order is for Yongin and M15X in South Korea, which partly answers yesterday's open question on destinations. $ingest and $stress-test 000660 remain open.
- **MRVL–Lumentum**: FTC second request, 9 Feb votes, 4.5 fixed exchange ratio and $3.2B termination fee. $stress-test MRVL remains open.
- **BTC short**: no material new evidence. The thesis still records no cover rule and still lists Strategy's cost basis at $46.4K; an open follow-up from 24 Dec puts it at $75,340. $deepen BTC-CRYPTO.

## Cross-holding exposure and blind spots

- Today's memory split affects the book through both revenue and cost. Lower PC and NAND prices reduce 000660 revenue first; only a decline in server memory would cut 000660's central valuation and, at the same time, lower hardware costs for NBIS and compute costs for ANT.
- 000660, MRVL, NBIS and ANT all depend on the same five hyperscalers' spending. ANT, with OpenAI, supplies 40% of the signed orders behind part of that spending. NET and PANW are less directly exposed to that spending, and the BTC short sits outside it with no recorded rule for covering it.
- Industry context in [[Theses/ANT - Anthropic]] records Google as Anthropic's largest compute supplier, a 13.7% holder and a competitor. The same cloud companies lend their credit quality to the project debt that funds neoclouds.
- ASML appears in 38 theses, CXMT in 27, Nscale in 24, Lambda in 14 and Fluidstack in 9; none has its own thesis. Indium phosphide (InP) appears in 29 theses; the optical substrate layer is spread across COHR, LITE, SIVE and IQE notes without a single view of supply available to MRVL.
- → Run $retro 7d 000660 and $retro 7d NBIS to quantify the market reaction.

### Coverage gaps

⚠️ Quartr unavailable — blind-spot screen skipped. No Quartr connector is available in this run. Semiconductor Capital Equipment remains the densest sector, with 9 active or monitoring theses. [[Daily Intel/2027-01-01 - Quartr Brief]] reports nothing new for 94 covered names.

### Registry drift

23 story logs covering 22 days from 3 Dec to 1 Jan contain 3,816 stories, all scored 8 or higher. Matching is approximate: each of 95 active queries was tested against saved story titles and summaries. Proposals only.

| Proposal | Anchor | Evidence |
|---|---|---|
| Add (remote access OR Sharon AI) AND (GPU OR BIS) to the GPU rental coverage | [[Theses/NBIS - Nebius Group]] | NEW: Sharon AI appears in 2 stories; below the three-day threshold for a dedicated watcher |
| Add sHBM, zHBM and "3D DRAM" to nvhbm-custom | [[Theses/000660 - SK Hynix]] | Carry-over; 8 high-score stories on 7 days |
| Extend spcx-csa to SpaceX and SpaceXAI combined with Anthropic or Google and (cancel OR terminate OR renew OR exit) | [[Theses/ANT - Anthropic]] | Carry-over, widened today to Google |
| Extend gpu-rerent to B200, B300, Blackwell and Rubin | [[Theses/NBIS - Nebius Group]] | Carry-over; 37 high-score Blackwell rental stories on 22 days under today's broader match |
| Add cxmt-commodity, expires 2027-06-30 | [[Theses/000660 - SK Hynix]] | Carry-over; 34 high-score CXMT stories on 13 days |
| Add ai-credit-cds, expires 2027-06-30 | [[Theses/NBIS - Nebius Group]] | Carry-over; 13 high-score stories on 8 days |
| Review abf-hanwha, net-sase, net-commoditize, saas-seats for rewrite or pause | existing | Zero matches across all saved stories |
| Renew or pause mrvl-trainium (expired 15 Dec), inferencex, sive-listing and spcx-supply (expired 31 Dec) | existing | All remain marked active; respective matches 24, 22, 1 and 24 |

Saved markers are empty in 3,723 of 3,816 stories; the most frequent remaining markers record catalyst proximity, which does not support a directional sentiment reading. SK hynix appeared in 103 stories on 3–16 Dec and 115 on 17 Dec–1 Jan; Marvell fell from 73 to 28.

## Research velocity and freshness

- Research notes whose titles name the ticker from 16 Dec to 1 Jan, active theses: 000660 37, NBIS 25, NVDA 17, MRVL 11, CRWV 10, NET 6, AVGO 5, AMAT 3, SPCX 3. ANT, a draft, had 24. Forty-three of 61 active theses had none.
- PANW has 2 titled Research notes in that window, and none names BTC-CRYPTO; the Full BTC short continues to receive little research.
- 000660, a Full position with low conviction, is the most researched name; that attention matches the size of the position. High-conviction unheld theses with no titled notes in the window include ASMI, GAW, KLA, TSM and others.
- Excluding numbers-refresh entries, no active thesis is 30 days without a substantive Log entry. The oldest substantive entries are from 9 Dec, including AEHR, AIXA, ALAB, APP, ASMI and GAW.
- The extractor reported no missing sections in any thesis. [[Sectors/Agriculture & Industrial Equipment]] lacks Key industry questions; [[Sectors/Precious Metals]] lacks Key industry questions and Competitive dynamics.

## Catalyst skim (read-only, 1–15 Jan 2027)

Sydney dates (AEDT). Sources: [[_catalyst]] dated 27 Dec, thesis Catalysts and [[Daily Intel/2027-01-01 - Quartr Brief]].

| Date | Holding | Event |
|---|---|---|
| Fri 1 Jan 2027 | 000660 / NBIS | US export law effective; 16 of 58 Vineland generators due to stop; US markets closed |
| Sat 2 Jan 2027 | NET | Belgium 1.1.1.1 resolver withdrawal; revenue nil |
| Tue 5 Jan 2027 | ANT | Possible lock-up step, up to 303M shares, unreconciled to the 424B4 |
| Thu 7 Jan 2027 | NBIS / MRVL | AWS B200 Capacity Blocks rise to $15.63; MRVL fireside chat; NVDA CES Q&A |
| Sun 10 Jan 2027 | STX (not held) | China rare-earth suspension expiry |
| Thu 14 Jan 2027 | MRVL / TSM (not held) | TSM Q4 results and 2027 capex guidance, now added to MRVL Catalysts |
| Fri 15 Jan 2027 | NET | Page-insights sharing becomes default-on for existing sites; MU AGM (not held) |
| January and March 2027 | ANT / NBIS | End of initial periods on Anthropic–SpaceXAI agreements |
| Later | Book | ANT possible further unlock 19 Jan; FOMC 27 Jan; SK hynix Q4 28 Jan |

## Trigger utilisation

| Model | Ranked ideas |
|---|---|
| Industry #9, Industry #7, Industry L1 | 1 |
| [G-3], [G-7] | 2 |
| Industry #10, [G-4] | 3 |
| Industry #1, Lens - Value Layer Monopoly §1B | 4 |
| Industry #16 | 5 |

No model fired on every idea. Where sources agreed, each ranked idea records a disconfirming check. [G-10] supplied the outside-view checks and was not counted separately. Blind spots this run: [G-1], [G-2], [G-5], [G-6], [G-8], [G-9], [G-11], [G-12], [G-13], [G-14], Industry L2 and L3. [G-14] remains the main test of whether cheaper compute increases total GPU demand.

## Scope and hygiene

- The shared extractor ran on all 115 theses and 55 sector notes (543K words) with no read errors. Reading covered the main sections of seven of today's Research notes and openings of the eighth, today's Trade Report and Quartr Brief, relevant parts of today's News Brief, selected parts of the holdings' theses, investor heuristics for five sectors, openings of all 14 macro notes, and targeted Business Model and Industry Context reads for 000660, NBIS, ANT and MRVL. The full extracted set, all macro notes and all heavily cited research notes were not read in full.
- Mental Models read: Generalist - Overview, Industry - Semiconductors and Lens - Value Layer Monopoly.
- ⚠️ _followups.md over 50 open entries — review/resolve backlog.
- No rename markers were present.

> **Graph update deferred**: run $graph last to register this note.
