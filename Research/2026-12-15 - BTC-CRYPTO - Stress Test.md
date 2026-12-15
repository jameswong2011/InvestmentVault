---
date: 2026-12-15
tags: [research, stress-test, BTC-CRYPTO]
sector: Blockchain & Stablecoins
source: vault synthesis
source_type: stress-test
ticker: BTC-CRYPTO
tickers: [BTC-CRYPTO]
severity: 4
confirmed_severity: 4
recommended_action: deepen
external_evidence: performed
related_thesis: "[[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]]"
portfolio_parent: "[[Research/2026-12-15 - Portfolio - Monthly Stress Test]]"
propagated_to: [BTC-CRYPTO]
---

# BTC-CRYPTO — Stress Test (portfolio sweep, 2026-12-15)

Live book. Weight Full - Short (25%+). Conviction medium (long-adoption thesis). External evidence: performed. Prior severity: — (not in 15 Nov book).

## Thesis Vulnerability Summary

The Full short has no thesis of its own: the only BTC thesis is the long-adoption case at medium conviction, with no Conviction Triggers and no cover rule, and the manager's short rationale ('gradual loss of cryptographic confidence') lives in a 9 Dec review. Most of the move is already banked (−50% from 4 Nov to the 5 Dec low of ~$40.8k) and the next dated catalyst, Bitcoin Core's post-quantum signature proposals due by end-January 2027, is a squeeze catalyst for a Full-size short.

## Evidence Against

1. **[vault-blind-spot] Direction mismatch.** The thesis file argues long adoption; no section defines short entry basis, size, borrow/funding, stop or cover. Position-defining rules are absent for a 25%+ short.
2. **[consensus-visible] Premise is unproven.** No demonstrated attack on secp256k1 (CoinDesk, CryptoQuant, CoinShares, NCSC); NSA advisory and the 5 Dec joint statement are narrower than a custody failure. Saylor: 'voluntary quantum transition'; Strategy (853k BTC) and Strive call the selloff an overreaction.
3. **[consensus-visible] Squeeze setup.** Price fell below the realized price (~$51.8k) for the first time since Jan 2023 (CryptoQuant); BTC bounced from ~$40.8k (5 Dec) to ~$47.7k (10 Dec), +17% in five days; the table shows 1W −19.9% / 1M −36.1% against the short. Devs promise draft BIPs (PQ signature, Script integration, new output type) by end-Jan 2027; Strategy expects migration by end-Q2 2027. Orderly migration weakens the short without any price catalyst.
4. **[vault] Macro leg flipped.** Fed hiked ~25bp to ~4.1% (9 Dec), falsifying the Catalysts 'cuts through 2026' row and supporting the short; Standard Chartered cut its 2027 target to $100k from $200k. Both are consensus and largely priced after a ~50% fall.
5. **[idiosyncratic]** 34.1% of supply (6.86M BTC) sits in addresses with exposed public keys: this sizes the downside tail if a break is demonstrated, but also is the pool that a migration plan would address first.

## Verify pass

Skeptic: 'AI-found attacks are real (Anthropic cost estimate); the short is working; Fed hikes and −50% price momentum.' Momentum and macro refuted as near-term risks. Absent thesis/cover rule and the end-Jan proposals catalyst unrefuted. Severity 4 (first test).

## Kill Trigger

A merged or Core-endorsed PQ signature path with dated wallet migration, OR BTC reclaiming the ~$51.8k realized price on rising spot volume, OR custody/insurance behaviour staying orderly through January.

## Verdict

Confirmed severity **4** (first test). `$deepen BTC-CRYPTO`: add a short-position section (premise, falsifiers, cover rules tied to the end-Jan BIP drafts and realized price). Conviction not changed; note the thesis conviction (medium) refers to the long case.

## Section Weakness Map

| Section | Weakness | Severity | What $deepen should fix |
|---|---|---|---|
| Conviction Triggers | Section absent | 🔴 | Short entry/cover rules |
| Bull/Bear Case | Written for long; short not underwritten | 🔴 | Write short thesis with falsifiers |
| Catalysts | Fed-cut row falsified; end-Jan BIP drafts absent | 🟡 | Rewrite catalysts for 1H27 |
