---
date: 2026-12-15
tags: [research, stress-test, NBIS]
sector: Neoclouds & GPU-as-a-Service
source: vault synthesis
source_type: stress-test
ticker: NBIS
tickers: [NBIS]
severity: 4
confirmed_severity: 4
recommended_action: deepen
external_evidence: performed
related_thesis: "[[Theses/NBIS - Nebius Group]]"
portfolio_parent: "[[Research/2026-12-15 - Portfolio - Monthly Stress Test]]"
propagated_to: [NBIS]
---

# NBIS — Stress Test (portfolio sweep, 2026-12-15)

Live book. Weight Full (25%+). Conviction medium. External evidence: performed. Prior severity: 4 (15 Nov).

## Thesis Vulnerability Summary

Full-weight neocloud whose funding gap is now an execution-timing problem across the sector: the week to 11 Dec took the stock −17.1% ($101.65→$84.29, table still shows $93.71) after Nscale halted a campus for Anthropic for lack of financing. The 75–85% prepay-plus-asset-backed coverage plan still leaves $6–11B of 2027 capex unfunded, Microsoft tranches carry end-June 2027 late penalties, and the Nov HIGH/LOW/CLOSE tests lapsed without a clean resolution.

## Evidence Against

1. **[consensus-visible] Funding arithmetic.** 2027 capex $40–45B vs revenue guide $12–13B; prepayments $17–20B + asset-backed $10–15B = 75–85% of capex. Each 5-point shortfall adds ~$2.13B to raise (24/7 Wall St.). Debt ~$14.2B vs cash ~$7.4B at 30 Sep; Q3 capex $7.3B with operating cash flow −$273M.
2. **[consensus-visible] Counterparty contagion.** Nscale paused construction of the West Virginia campus for Anthropic on financing (Bloomberg 9 Dec / Barron's 10 Dec); Wells Fargo: 'credit risk is beginning to translate into project delays'; Bloomberg Intelligence cut 2027–30 neocloud spend by $515B; BNP cut PT $399→$198. Nvidia IR (2 Dec): no guarantees or financial support for Nebius.
3. **[vault-blind-spot] Delivery deadline.** Remaining Microsoft tranches (the $17.4B deal) are due by end-June 2027 with late penalties; the Vineland site now faces a residents' lawsuit (Yahoo 14 Dec). A prepayment that exceeds capex turns a delivery slip into a refund-timing problem, not just lost revenue.
4. **[vault-blind-spot] Trigger lapse.** The Nov Q3 deadline passed with active power, ARR and the ClickHouse/Avride proceeds leg not demonstrated; the LOW dilution leg ('>15% in any 6-month window') still has no agreed definition of convertible counting, and the August dilution model assumed $209, so $22B/$41B primary-issuance estimates cannot be carried to $84.
5. **[idiosyncratic first, then cluster]** ANT is simultaneously a Full holding and a counterparty whose cheaper-discretionary-compute shift could hurt NBIS renewals (thesis Bear Case): the two Full holdings partly have opposing interests.
6. **[mitigant]** CoreWeave closed a $4.3B A-/Baa1 loan at SOFR+300 (~7.4%) on 14 Dec against a customer contract, a template for NBIS's Microsoft/Meta backlog; Meta deal up to $27B over five years; Nasdaq-100 seat retained; 2.8x forward sales vs 10.5x five-year average.

## Verify pass

Skeptic: 'Prepay >100% of new capacity; CRWV A- loan proves contract-backed debt is cheap; 3x sales prices in distress.' Cost-of-funding fear refuted (second consecutive month). Delivery timing, the unfunded $6–11B and the stale triggers unrefuted. Keep 4 (unchanged).

## Kill Trigger

Microsoft Vineland/other tranche slips past end-June 2027 with penalties invoked, OR a primary raise >15% of shares (converts counted at initial share equivalents) before a contract-backed Nebius loan prices, OR an active-MW print >20% below the 800MW–1GW connected target.

## Verdict

Confirmed severity **4** (unchanged). `$deepen NBIS "Conviction Triggers"`: replace the lapsed Nov tests with 2027 delivery-and-funding rules (tranche acceptance dates, funded-capex coverage %, dilution definition). Conviction not changed.

## Section Weakness Map

| Section | Weakness | Severity | What $deepen should fix |
|---|---|---|---|
| Conviction Triggers | Nov deadlines lapsed; dilution leg undefined | 🔴 | 2027 acceptance/funding rules; define convert counting |
| Key Metrics | Price base $209 vs $84 dilution paths | 🔴 | Re-run issuance paths at current price |
| Risks | Counterparty (Nscale/Anthropic) site halt not scored | 🟡 | Add developer-financing risk row |
