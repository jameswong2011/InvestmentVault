---
date: 2026-10-16
tags: [research, neoclouds, GPU-as-a-Service, AI-infrastructure, NBIS, CRWV, analyst-report]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://exencialrp.substack.com/p/scarce-compute-is-repricing-nebius'
source_type: analyst-report
analyst: 'BNP Paribas Equity Research (Daniel Wang, Stefan Slowinski, Keeler Patton), note dated 24 Sep 2026'
rating: 'Outperform (from Neutral)'
price_target: 'USD 399 (from USD 260)'
propagated_to: [NBIS, CRWV, NVDA]
---

# Scarce Compute Is Repricing Nebius, and BNP Paribas Now Wants In

## Thesis Delta

Bloomberg consensus has about $16.5B of exit-2027 ARR for Nebius. BNP Paribas upgraded to Outperform with a $399 PT (from $260) on $21.8B, 32% above the Street. It gets there on price, not power. The marginal rate is about $20M/MW, which is the thesis's own signed $20–25M/MW band and $10 working Rubin hour (Insight #6). Its volume is lighter than the thesis: about 800 MW added in 2027 against the thesis's 1 GW a year. Back-solving BNP's own ARR-per-GW path implies only about 0.67 GW active at YE2026 [est.], below the 800MW–1GW guide, and 2026 exit ARR of $7.2B, below the ≥$8B leg of the HIGH trigger. So the bull's math confirms the price leg and leaves the volume binary (Outstanding Q#1) exactly where the Q3 print decides it.

The funding read is new on the day CoreWeave credit is distressed. BNP's $399 rests on a 2030 net-debt path of about $56B. That is a debt-funded neocloud at CoreWeave's current scale, valued at a 15.9% discount rate. Today's credit tape (CRWV 2032s near 15%, 5y CDS above 1,000bp) is a direct test of that funding route. The thesis's alternative fills the hole with $22B of equity and 32% dilution. Either way the 2027 FCF hole is the same size: BNP −$16.2B, thesis −$14.2B [est.].

## Summary

BNP initiated at Neutral in June because Nebius looked expensive next to CoreWeave. The 24 September upgrade argues that the economics of new capacity have reset since then, while the shares still trade about 15% below their June high. The mechanism is scarcity pricing. AI labs need the newest NVIDIA systems now, and powered data-centre space is short, so any operator with uncommitted capacity can auction it. BNP estimates Nebius's ARR per GW of power doubled from $6bn (FQ3'25) to $12bn (FQ2'26). Q2 contracts sign at about $20bn/GW. Short-term Q3 burst deals reached $40bn/GW, but BNP deliberately leaves those out of its base case as evidence of pricing power, not recurring revenue. The 2027 outlook, expected by Q4, is named as the catalyst that forces consensus up. The Stocktwits write-up of the same note quotes BNP: guidance could "materially reset" estimates.

The note's distinctive work is a mix bridge. The expanded $12bn, five-year Meta contract (about $2.4bn a year) dilutes average pricing first. BNP models Meta at $12.5M/MW, well below the $20–40M/MW Nebius books elsewhere. It credits $3.0bn of the RPO step from $6.0bn (FQ4'25) to $9.7bn (FQ1'26) to Meta and $0.8bn to Microsoft, with Meta revenue recognised from Q1'27 to Q1'28. Hyperscaler share of active power peaks at 62% in Q1'27, and group ARR/GW barely moves that quarter ($10.8bn to $11.2bn). From Q2'27 the roughly 600 MW of hyperscaler capacity is fully ramped. Every new MW then goes to higher-priced AI Cloud customers, and ARR/GW climbs to $14.4bn by FQ4'27. AI Cloud ARR alone reaches about $15bn while Microsoft and Meta plateau. BNP calls the Meta price its own assumption, not a disclosed figure.

The paradox of the note is that BNP cut volume and still raised the target 53%. It cut 2027 exit ARR 11.6% ($24.7bn to $21.8bn), 2028 revenue 17.4% ($37.5bn to $31.0bn), 2027 power to about 800 MW (from about 900 MW), and 2030 power to 4.5 GW (from 6 GW). Value moved to the steady-state year. The PT is 10× 2030 FCF plus the ~25% ClickHouse stake. The bridge: lower power −$101/share, higher 2030 revenue per GW ($20bn to $22bn) +$134, customer prepayments cutting 2030 net debt from $83bn to $56bn +$52, a share-count fix so converts are not double-counted +$51, and a shorter discount period +$3. A slower build that earns more per unit burns less cash. 2027 capex falls from $47.9bn to $38.6bn and FCF improves from −$24.7bn to −$16.2bn. The 10× multiple sits about 30% below BNP's large-cap software median (13.8× 2027 EV/FCF) to reflect capital intensity. Exencial's caveat: the undiscounted value is $541, and $399 depends on a 15.9% discount rate and a 78% steady-state EBITDA margin four years out.

The risk list is framed as narrative risk ahead of fundamentals. NBIS trades with the AI-hardware complex, and data-centre moratorium, permitting and AI-regulation headlines weighed on the sector ahead of the US midterms. Short interest has fallen from about 29% of float in June to about 20%. A single site, Vineland, New Jersey (the Microsoft contract), underpins about 35% of YE2026 ARR. Falling GPU rents would hit Nebius harder than most. Notably, BNP still prefers CoreWeave over a one-year horizon. It expects both to outperform in a supply-constrained market, and sees CRWV catching up from a discount as its unit economics improve. Three weeks later, the CRWV leg of that relative call is the one under credit stress.

## Framework / Mental Model

**BNP's revenue-per-GW repricing lens.** BNP values neocloud capacity as ARR per GW of power rather than per GPU. It has three parts: (1) the **vintage** of the contract (legacy $6–12bn/GW, Q2'26 new at about $20bn/GW, short-term burst at about $40bn/GW); (2) the **mix** between below-spot hyperscaler anchors (Meta about $12.5bn/GW, Microsoft wholesale) and AI Cloud customers; (3) **unlevered returns by price tier**. The ROIC/payback ladder below makes pricing the dominant variable. It maps straight onto the thesis's $/GPU-hr IRR table (Insight #6): BNP's 6% ROIC at $10bn/GW is the Microsoft-vintage problem, and 26% at $20bn/GW is the working $10 Rubin hour.

| Revenue per GW | Unlevered ROIC | Payback |
|---|---|---|
| $10bn (≈ Nebius a year ago) | 6% | 5.4 yrs |
| $20bn (Q2'26 contracts) | 26% | 2.6 yrs |
| $40bn (recent GB300 burst) | 66% | 1.3 yrs |
| $60m+/MW short-term Vera Rubin | ~1-yr payback | "extreme upside scenario rather than a base case assumption" |

## Evidence

| Item | BNP (24 Sep 2026) | Comparator | Tag |
|---|---|---|---|
| Rating / PT | Outperform from Neutral; $399 from $260 | 76% upside vs $226.6 (23 Sep close); 64% vs post-move price | [web: exencialrp.substack.com], [web: stocktwits.com] |
| Exit-2027 ARR | $21.8bn (was $24.7bn) | Bloomberg cons. ~$16.5bn (+32%) | [1×: BNP via Exencial] |
| 2027 revenue | $14.0bn | +15% vs cons. (~$12.2bn implied) | [1×: BNP via Exencial] |
| 2028 revenue | $31.0bn (was $37.5bn) | +24% vs cons. (~$25bn implied) | [1×: BNP via Exencial] |
| 2026 exit ARR | $7.2bn | −5% vs cons.; guide $7–9bn; thesis HIGH leg ≥$8bn | [1×: BNP via Exencial] |
| ARR per GW | $6bn FQ3'25 → $12bn FQ2'26 → $10.8bn FQ4'26 → $11.2bn FQ1'27 → $14.4bn FQ4'27 | — | [1×: BNP via Exencial] |
| New-contract pricing | Q2 ~$20bn/GW ($20M/MW); Q3 burst ~$40bn/GW (excluded) | Thesis signed band $20–25M/MW | [1×: BNP via Exencial] |
| Meta pricing | $12.5M/MW (BNP assumption) | $12bn / 5 yrs ≈ $2.4bn/yr | [1×: BNP via Exencial] |
| RPO | $6.0bn FQ4'25 → $9.7bn FQ1'26 (Meta $3.0bn, MSFT $0.8bn) | — | [1×: BNP via Exencial] |
| Hyperscaler share of active power | Peaks 62% Q1'27; ~600 MW fully ramped Q2'27 | — | [1×: BNP via Exencial] |
| AI Cloud ARR FQ4'27 | ~$15bn | MSFT + Meta plateau (~$6.8bn residual [est.]) | [1×: BNP via Exencial] |
| 2027 power added | ~800 MW (was ~900 MW); <1 GW, below mgmt commentary | Thesis/mgmt >1 GW/yr from 2027 | [1×: BNP via Exencial] |
| 2030 power | 4.5 GW (was 6 GW) | Thesis 5 GW energised YE2030 (4.5 GW billed 2030) | [1×: BNP via Exencial] |
| 2030 revenue per GW | $22bn (was $20bn) | Thesis $10 path ≈ $19.6bn/GW ($98bn / 5 GW) | [1×: BNP via Exencial] |
| 2030 net debt | $56bn (was $83bn, prepayment-driven) | CRWV ~$50bn debt today | [1×: BNP via Exencial] |
| 2027 capex / FCF | $38.6bn / −$16.2bn (was $47.9bn / −$24.7bn) | Thesis 2027 net build $23.5bn, FCF −$14.2bn | [1×: BNP via Exencial] |
| Valuation | 10× 2030 FCF + ClickHouse ~25%; 15.9% discount; 78% EBITDA margin; undiscounted $541 | Software median 13.8× 2027 EV/FCF | [1×: BNP via Exencial] |
| PT bridge ($/sh) | −101 power; +134 rev/GW; +52 net debt; +51 share count; +3 discount period | Sum +139 = $260 → $399 | [1×: BNP via Exencial] |
| Concentration | Vineland NJ ≈ 35% of YE2026 ARR | — | [1×: BNP via Exencial] |
| Short interest | ~29% (Jun) → ~20% of float | — | [1×: BNP via Exencial] |
| Q2'26 print (context) | Group rev $582M (+454%); AI rev $575M (+514%); ARR $3.0bn end-June | — | [web: stocktwits.com] |
| Day-of tape | +9% on 24 Sep (Stocktwits); TheFly: +$19.75 to $246.36 intraday | — | [web: stocktwits.com], [web: tipranks.com] |
| Street at the time | 7/9 Buy, 1 Hold, 1 Sell; avg PT $283.58 (Koyfin); Truist Buy $355; Northland Outperform $410; Redburn Sell $84 | Thesis Key Metrics consensus PT ~$226 (stale) | [web: stocktwits.com] |
| Pricing actions | Selected NVIDIA GPU instance hikes ~17–21% from 1 Oct | — | [web: stocktwits.com] |
| Implied active power (back-solve) | YE2026 ≈ $7.2bn / $10.8bn ≈ 0.67 GW; YE2027 ≈ $21.8bn / $14.4bn ≈ 1.5 GW | Guide 0.8–1 GW YE26; thesis ~2 GW YE27 | [est.] |
| Thesis exit-2027 ARR at $10 | 2026 vintage ~$8bn + 1 GW new × ~$19.6bn ≈ $27–28bn | BNP $21.8bn; cons. $16.5bn | [est.] |

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] Insight #6 / Key Metrics "Working Rubin hour $10": supports.** BNP independently prices new capacity at about $20M/MW and lifts 2030 revenue/GW to $22bn. That is inside the thesis's signed $20–25M/MW band and slightly above its ~$19.6bn/GW implied at $10. Its ROIC ladder (6% at $10bn/GW, 26% at $20bn/GW) reproduces the thesis's split between the Microsoft-vintage problem and the going-forward vintage. This is sell-side confirmation of the price leg. It names no Rubin cash rate on a Nebius contract, so the Catalysts row "Named Rubin cash rate" stays open.
- **Outstanding Q#1 / Bull Case #1 (power build): challenges the thesis's volume.** BNP haircuts 2027 adds to about 800 MW, explicitly below management commentary, and its ARR/GW path back-solves to about 0.67 GW active at YE2026 [est.], roughly 16% below the 800 MW floor of the guide. BNP's power denominator is not defined in the write-up, so this is an inference, not a BNP statement. If it holds, the bull's base case already embeds a near-miss on the 2026 gigawatt.
- **Conviction Triggers.** HIGH leg 2 (exit ARR tracking ≥$8B) is contextually touched against: the upgrading bull models $7.2B. The LOW leg (Q3 active power misses guidance by >20%) is touched but not fired: the inferred 0.67 GW sits inside a 20% miss of 800 MW. Not falsified, not fired; Q3 is still the read.
- **Insight #2 / #5 and Outstanding Q#2 (funding): mixed, and the day-of read.** BNP credits prepayments with cutting 2030 net debt by $27bn ($83bn to $56bn, +$52/share). That supports the prepay asymmetry. But its terminal structure is still about $56bn of net debt, i.e. a CRWV-scale balance sheet. The thesis's $10 path closes the same-sized 2027 hole (−$14.2B FCF [est.] vs BNP −$16.2bn) with $22B of primary and 32% dilution. Today, CRWV 2032s near 15% and 5y CDS above 1,000bp [brief: Business Insider / Bloomberg] raise the cost of BNP's debt route, and push NBIS either toward the thesis's dilution route (LOW leg) or toward contract-/GPU-secured paper (CLOSE leg: "funds the capex gap primarily via GPU-collateralized debt"). The CLOSE leg is contextually touched, not fired. BNP does not specify secured vs unsecured.
- **Outstanding Q#3 (concentration): new datapoint.** Vineland ≈ 35% of YE2026 ARR. Concentration is single-site, not just two-counterparty. This also sharpens the Vineland gas/protest permitting tail the thesis flags under Mental Models factual corrections.
- **Insight #1 (execution vs credit decorrelation): challenged on the tape, supported on the fundamentals.** BNP itself says NBIS trades with the AI-hardware complex, and NBIS fell about 10–11% in sympathy with CRWV on 14 Oct [brief]. BNP's continuing preference for CRWV over one year is the relative call the credit market is now marking against. Mental models fired: [G-1] reverse-DCF/endgame (single steady-state 2030 year, 10× FCF, $541 undiscounted); [G-13] expectations (consensus $16.5B, 2027-guide catalyst); [G-7] ROIIC × runway (ROIC by $/GW tier); reflexivity (20% short interest, sector-tape beta).
- **Low-signal caveat.** The rating change is three weeks old (24 Sep) and resurfaced in the 14–15 Oct brief. What is new for the book is the model detail and its collision with today's CRWV credit, not the upgrade itself. See also [[Theses/CRWV - CoreWeave]], [[Sectors/Neoclouds & GPU-as-a-Service]], [[Theses/NVDA - Nvidia]] (Vera Rubin scarcity pricing), [[Research/2026-10-07 - SPCX NBIS NVDA - Morgan Stanley 300 TD Cowen 200 AI Leasing Per Watt - analyst-report]], [[Research/2026-10-02 - NBIS - GPU Cloud Sept 2026 Rates Glut Falsified - deep-dive]], [[Research/2026-09-26 - NBIS NVDA - Nebius Token Factory Oct1 Price Hike - news]] and [[Research/2026-10-15 - NBIS - Stress Test]].

## Source Excerpts

> "BNP gets there on price, not on more power. It forecasts Nebius exiting 2027 at $21.8bn of ARR, against Bloomberg consensus of ~$16.5bn."

> "BNP models Meta at only $12.5m per MW, well below the $20m to $40m Nebius now books elsewhere."

> "BNP's 2027 lead rests almost entirely on AI Cloud pricing holding near $20m per MW. If spot GPU rents fall, the gap to consensus narrows fast."

> "BNP estimates a single site, Vineland, New Jersey, which serves the Microsoft contract, underpins ~35% of year end 2026 ARR."

> "BNP upgrades Nebius but still prefers CoreWeave over a one year horizon."

> "The company's 2027 guidance could 'materially reset' estimates even further, BNP Paribas said." (Stocktwits)

Primary source: Exencial Research Partners, "Scarce Compute Is Repricing Nebius, and BNP Paribas Now Wants In" (free, published 1 Oct 2026; a summary of BNP Paribas Equity Research of 24 Sep 2026, which Exencial says it has not independently verified). Second source: Stocktwits, Yuvraj Malik, "Nebius Stock Surges: BNP Paribas Upgrades, Sees $22B ARR By 2027" (25 Sep 2026), https://stocktwits.com/news-articles/markets/equity/nebius-stock-surges-bnp-paribas-upgrades-sees-22-b-arr-by-2027/cZMaMEpRBa4. Also reported by: TipRanks/TheFly (subscriber-gated), aktiencheck.de, and Gate News.
