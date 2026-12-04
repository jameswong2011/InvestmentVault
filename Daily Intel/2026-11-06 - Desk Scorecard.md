---
date: 2026-11-06
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-06

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| — | 0 | — | window has not elapsed |

## 21-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| — | 0 | — | window has not elapsed |

## 63-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| — | 0 | — | window has not elapsed |

## On-claim coverage

On-claim stories per name over the slow window. `min_stories` is the floor a formula buy and a shadow entry must clear, so this table decides whether the gate is reachable.

| Ticker | On-claim | Side | Kill | Total |
|---|---|---|---|---|
| 000660.KS | 535 | 335 | 0 | 870 |
| NVDA | 303 | 696 | 0 | 999 |
| NBIS | 275 | 130 | 0 | 405 |
| AVGO | 240 | 281 | 0 | 521 |
| MRVL | 191 | 111 | 0 | 302 |
| INTC | 164 | 81 | 0 | 245 |
| MU | 159 | 237 | 0 | 396 |
| CRWV | 158 | 120 | 0 | 278 |
| AMD | 120 | 100 | 0 | 220 |
| 285A.T | 117 | 126 | 0 | 243 |
| CRCL | 81 | 34 | 1 | 116 |
| BESI.AS | 78 | 31 | 0 | 109 |
| LITE | 72 | 83 | 1 | 156 |
| META | 64 | 96 | 0 | 160 |
| SPCX | 56 | 241 | 0 | 297 |
| TSM | 53 | 321 | 0 | 374 |
| 6981.T | 51 | 16 | 0 | 67 |
| IREN | 51 | 83 | 0 | 134 |
| 2802.T | 45 | 31 | 0 | 76 |
| COHR | 44 | 58 | 0 | 102 |
| CBRS | 41 | 8 | 0 | 49 |
| NET | 40 | 23 | 0 | 63 |
| SNDK | 40 | 213 | 0 | 253 |
| VRT | 38 | 101 | 0 | 139 |
| 6976.T | 36 | 18 | 0 | 54 |
| 3110.T | 29 | 6 | 0 | 35 |
| AMAT | 29 | 153 | 0 | 182 |
| ONTO | 28 | 14 | 0 | 42 |
| 6857.T | 27 | 29 | 0 | 56 |
| AAOI | 27 | 28 | 0 | 55 |
| KLAC | 27 | 70 | 0 | 97 |
| 2454.TW | 26 | 19 | 0 | 45 |
| LRCX | 26 | 106 | 0 | 132 |
| AIXA.DE | 25 | 21 | 0 | 46 |
| BE | 25 | 8 | 0 | 33 |
| IQE.L | 24 | 23 | 0 | 47 |
| AEHR | 21 | 14 | 0 | 35 |
| CAMT | 19 | 12 | 0 | 31 |
| ASM.AS | 18 | 59 | 0 | 77 |
| PANW | 17 | 21 | 0 | 38 |

## Reachability

79 of 90 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 13.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 2661 observations across 24 formation dates and 76 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1628 | -0.77% | -1.08% | 42% | +0.00% |
| covered | flat | lagged | 963 | -0.18% | -0.50% | 46% | +0.59% |
| covered | flat | ran | 665 | -1.63% | -1.80% | 37% | -0.86% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 85 | 32 | -0.39% | -4.98% | +4.59% |
| compounder | 128 | 109 | +0.79% | -1.34% | +2.13% |
| unknown | 540 | 454 | +0.01% | -1.25% | +1.25% |
| semi_cyclical | 158 | 50 | -1.16% | -1.77% | +0.60% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1033 | -3.10% | -3.63% | 36% | +0.00% |
| covered | flat | lagged | 587 | -1.13% | -1.73% | 43% | +1.97% |
| covered | flat | ran | 446 | -5.69% | -5.60% | 28% | -2.59% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 77 | 67 | +5.11% | -2.82% | +7.94% |
| unknown | 320 | 312 | -0.73% | -5.06% | +4.33% |
| semi_cyclical | 98 | 35 | -5.28% | -6.30% | +1.02% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $105.21 across 916 calls.
