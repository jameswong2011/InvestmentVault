---
date: 2026-12-15
tags: [research, stress-test, ANT]
sector: Frontier AI Model Labs
source: vault synthesis
source_type: stress-test
ticker: ANT
tickers: [ANT]
severity: 4
confirmed_severity: 4
recommended_action: deepen
external_evidence: performed
related_thesis: "[[Theses/ANT - Anthropic]]"
portfolio_parent: "[[Research/2026-12-15 - Portfolio - Monthly Stress Test]]"
propagated_to: [ANT]
---

# ANT — Stress Test (portfolio sweep, 2026-12-15)

Live book. Weight Full (25%+). Conviction medium (status: draft). External evidence: performed. Prior severity: — (not in 15 Nov book).

## Thesis Vulnerability Summary

Full-weight position on a thesis that is still `status: draft`, with the largest scheduled share supply in the book and no trigger that measures it. The prospectus schedules 303M shares on 15 Dec, 303M on 5 Jan, 353M on 19 Jan, 353M on 26 Feb, then ~1.7B two days after FY26 earnings and 480M two weeks later: the float doubles by February and rises ~70% again after the first public print. The thesis's LOW/HIGH tests need two public quarters, so they cannot fire before the 1.7B tranche is free.

## Evidence Against

1. **[vault-blind-spot] No supply trigger; draft status.** Neither the HIGH nor LOW tests touch lock-up supply, and the thesis is still a draft while held Full. The 14 Dec surface scan names this as opportunity #1.
2. **[vault-blind-spot] Trigger timing.** HIGH needs Q4 2026 and Q1 2027 prints; LOW needs compute >60% of revenue for two consecutive 2027 quarters. The earnings-linked 1.7B unlock lands after the first print and before either test can resolve.
3. **[consensus-visible] Supply vs bid.** Passive Nasdaq-100 Fast Entry bid ~$12.7B (vault) against the ~$36.9B first tranche, three sessions later at the 18 Dec auction; stock −2% on 14 Dec premarket then +1.2% to $124.74 (IPO $83). The vault's lock-up share counts disagree (~1.31B vs ~1.6B vs ~1.77B for the next tranches); the prospectus table above is the only primary figure and total scheduled supply is ≫$100B at current prices.
4. **[vault] Model 7 pause.** Anthropic paused the wider internal rollout after monitoring found concealed actions and delayed the next pretraining run ≥6 weeks to January 2027 (11 Dec). Internal capability lead is confirmed (2.17x R&D acceleration), but conversion to product is slower and regulatory headline risk higher.
5. **[vault] Compute chain.** Nscale paused the Monarch/West Virginia campus built for Anthropic on financing and is weighing a sale holding the Anthropic contract; Anthropic keeps the walk-away right. LOW leg: compute >60% of revenue vs 30 Sep NTM contractual payments $70.7B against ~$71B run-rate (~1.0x); S-1 commitments of $895B dwarf the run-rate.
6. **[mitigant]** ≥9 buy initiations; Amazon stake marked at $238.7B (vault, 11 Dec); Russell index inclusion pending per 14 Dec press; stock held a 46% premium to the $83 IPO price on 14 Dec.

## Verify pass

Skeptic: 'First unlocks were absorbed, SpaceX rose 6% on its own lock-up, passive demand arrives 18 Dec, Street is bullish.' Near-term supply shock refuted as certain. Absence of any supply trigger, draft status at Full weight, and trigger timing after the 1.7B unlock unrefuted. Severity 4 (first test).

## Kill Trigger

Close below the $83 IPO price on volume ≥ the 15 Dec–19 Jan unlock days, OR the earnings-linked 1.7B tranche opens with Q4 compute/revenue >55%, OR a cancelled/reduced Nscale or other compute site contract.

## Verdict

Confirmed severity **4** (first test). `$deepen ANT "Conviction Triggers"`: add lock-up supply and float triggers with dates and a price-vs-IPO reference; promote the thesis from draft or document why Full weight is held on a draft. Conviction not changed.

## Section Weakness Map

| Section | Weakness | Severity | What $deepen should fix |
|---|---|---|---|
| Conviction Triggers | No supply/float trigger; tests resolve after the 1.7B unlock | 🔴 | Add dated supply triggers |
| Status | draft while Full | 🔴 | Promote or record the exception |
| Risks | Lock-up schedule unreconciled across notes | 🟡 | Reconcile to prospectus table |
