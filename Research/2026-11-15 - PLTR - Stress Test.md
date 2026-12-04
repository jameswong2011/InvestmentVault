---
date: 2026-11-15
tags: [research, stress-test, PLTR]
sector: Enterprise Workflow AI & Automation
source: vault synthesis
source_type: stress-test
ticker: PLTR
tickers: [PLTR]
severity: 3
confirmed_severity: 3
recommended_action: deepen
external_evidence: performed
related_thesis: "[[Theses/PLTR - Palantir]]"
portfolio_parent: "[[Research/2026-11-15 - Portfolio - Monthly Stress Test]]"
propagated_to: [PLTR]
---

# PLTR — Stress Test (portfolio sweep, 2026-11-15)

Live book. Conviction high. External evidence: performed.

## Thesis Vulnerability Summary

Full-weight, high-conviction. Q3 beat on revenue (+96%, US commercial +148%) but the forward indicators the Conviction Triggers do not measure rolled over: total TCV +6% YoY (Q2 +49%), US commercial TCV +11% (Q2 +153%), RPO flat, total RDV +2% QoQ. Shares sit ~19% below the 9 Oct high at ~46× forward revenue (Jefferies Underperform $80, RBC $130).

## Evidence Against

1. **[vault-blind-spot] Triggers measure the lagging variable.** HOLD-HIGH keys on US commercial revenue ≥100% and RDV growing QoQ (+4.5% QoQ passes trivially); the thesis Key Metrics carry no Q3 TCV/RDV line (last TCV datapoint is Q2). Revenue can stay >90% for two more quarters while bookings already decelerated.
2. **[vault-blind-spot] Sovereign contract duration.** Management says some sovereign-AI contracts are shorter than usual — lowers RPO/TCV conversion and bears on NHS (d) leg.
3. **[consensus] Multiple.** ~46× forward revenue vs Snowflake ~16×, Datadog ~13×; Q4 guide implies ~14.6% sequential vs 20%.
4. **[consensus] Insider selling / tape.** No insider buys for six quarters; stock correlates with semis.

## Verify pass

Skeptic: 'US commercial RDV +79% YoY, TCV lumpy, Q4 guide $2.65B beats Street $2.46B.' Partly refuted (1 refute): bookings are lumpy and guide is strong. Trigger-gap and missing Q3 bookings metrics unrefuted. Keep 3 (up from 2); single secondary source (GuruFocus/TipRanks) for TCV figures — verify against IR Ex. 99.1.

## Kill Trigger

Q4 US commercial TCV growth <25% YoY with RDV QoQ <+5% while guide holds; or any named Genie Ontology/DeployCo displacement.

## Verdict

Confirmed severity **3** (up from 2). `/deepen PLTR`: add TCV/RPO/RDV-QoQ rate-of-change leg; refresh Key Metrics with Q3 IR figures. Conviction unchanged.

## Section Weakness Map

| Section | Weakness | Severity | What $deepen should fix |
|---|---|---|---|
| Conviction Triggers | No bookings-rate (TCV/RPO) leg; RDV QoQ>0 is a trivial bar | 🔴 | Add US commercial TCV growth floor and RDV QoQ rate |
| Key Metrics | No Q3 TCV/RDV/RPO line | 🟡 | Add Q3 from IR Ex. 99.1 |
