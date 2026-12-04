---
date: 2026-11-15
tags: [research, stress-test, NBIS]
sector: Neoclouds & GPU-as-a-Service
source: vault synthesis
source_type: stress-test
ticker: NBIS
tickers: [NBIS]
severity: 4
confirmed_severity: 4
recommended_action: deepen
external_evidence: skipped-med-low
related_thesis: "[[Theses/NBIS - Nebius Group]]"
portfolio_parent: "[[Research/2026-11-15 - Portfolio - Monthly Stress Test]]"
propagated_to: [NBIS]
---

**⚠️ External evidence: none performed — vault-only run (conviction med/low, skipped).** This short case rests entirely on vault content — the same confirmation set that built the thesis. Treat its non-consensus claims as unverified against current market data.

# NBIS — Stress Test (portfolio sweep, 2026-11-15)

Live book. Conviction medium. External evidence: skipped-med-low.

## Thesis Vulnerability Summary

Full-weight sleeve. The 12 Nov Q3 print answered the funding question (prepay >100% of Q3-deal capex, $5.75B debt raised) and left the energisation question open: active MW is still undisclosed, FY26 revenue is guided to the low end of $3.0–3.4B against ~$27B capex, FY27 capex is $40–45B against $12–13B revenue (~3.4×), and the HIGH leg 2 (≥$8B exit ARR) has effectively failed with ARR guidance retired.

## Evidence Against

1. **[vault-blind-spot] Trigger set is obsolete after the print.** HIGH leg 2 (ARR ≥$8B) cannot be scored (guidance retired; >$7B only by Feb 2027); LOW leg references a '6-month >15% dilution' window the vault itself marks 'definition pending'. The registered handles do not measure the real variable: time-to-energise.
2. **[vault-blind-spot] Prepay-by-necessity.** Shelved September bond + 'debt channels closed' (14 Nov brief) recast Insight #5 as a constraint, not a choice. Customer prepay of $17–20B for 2027 transfers delivery risk to Nebius: a Vineland-style slip (Microsoft handovers into Q2 2027) turns a funding edge into a refund/penalty exposure.
3. **[consensus] Capital intensity.** Capex/revenue ~9× FY26; stock −16% on the print.
4. **[consensus] Peer credit.** CRWV bonds >16% yield; Meta-backed loan ~7.5% narrows Insight #2 (edge is leverage stock, not marginal funding cost).

## Verify pass

Skeptic: 'prepay >100% and $/MW >$25M ACV prove the funding model works.' Partly refuted (1 refute): it settles Q2-style funding gap, not delivery. Energisation/active-MW and trigger obsolescence unrefuted. Keep 4 (up from 3: the Nov binary printed and the open half is the one the thesis cannot score).

## Kill Trigger

Active power at YE26 misses guide by >30% (existing CLOSE leg), or a prepay customer invokes delay remedies on a 2027 site.

## Verdict

Confirmed severity **4**. `/deepen NBIS`: re-spec HIGH leg 2 and the LOW dilution window; add an explicit energisation / prepay-remedy trigger. Conviction unchanged.

## Section Weakness Map

| Section | Weakness | Severity | What $deepen should fix |
|---|---|---|---|
| Conviction Triggers | HIGH leg 2 failed/unscorable; LOW window undefined; no energisation handle | 🔴 | Re-spec ARR leg, define dilution window, add MW-delivery + prepay-remedy trigger |
| Risks | Prepay-refund exposure on slipped sites unmodelled | 🟡 | Add Risk sub-bullet with Vineland/Microsoft Q2-2027 timing |
