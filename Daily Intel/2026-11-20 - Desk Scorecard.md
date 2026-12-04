---
date: 2026-11-20
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-20

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 600 | 54% | +0.35% |
| avoid | 118 | 37% | -3.14% |
| buy | 12 | 33% | -1.17% |
| sell | 1 | 0% | -9.70% |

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
| 000660.KS | 510 | 451 | 0 | 961 |
| NVDA | 401 | 764 | 0 | 1165 |
| AVGO | 328 | 233 | 0 | 561 |
| NBIS | 327 | 195 | 0 | 522 |
| CRWV | 217 | 145 | 0 | 362 |
| MRVL | 211 | 110 | 0 | 321 |
| INTC | 172 | 97 | 0 | 269 |
| MU | 162 | 275 | 0 | 437 |
| 285A.T | 133 | 137 | 0 | 270 |
| AMD | 132 | 144 | 0 | 276 |
| CRCL | 86 | 40 | 1 | 127 |
| BESI.AS | 82 | 34 | 0 | 116 |
| TSM | 70 | 335 | 0 | 405 |
| META | 67 | 103 | 0 | 170 |
| LITE | 62 | 116 | 1 | 179 |
| IREN | 58 | 111 | 0 | 169 |
| SPCX | 57 | 306 | 0 | 363 |
| 6981.T | 53 | 21 | 0 | 74 |
| 2802.T | 48 | 34 | 0 | 82 |
| COHR | 47 | 81 | 0 | 128 |
| NET | 45 | 30 | 0 | 75 |
| AAOI | 41 | 28 | 0 | 69 |
| CBRS | 38 | 55 | 0 | 93 |
| VRT | 38 | 114 | 0 | 152 |
| 6976.T | 37 | 21 | 0 | 58 |
| SNDK | 37 | 239 | 0 | 276 |
| BE | 36 | 11 | 0 | 47 |
| 6857.T | 34 | 29 | 0 | 63 |
| LRCX | 33 | 115 | 0 | 148 |
| 3110.T | 32 | 6 | 0 | 38 |
| IQE.L | 31 | 20 | 0 | 51 |
| ONTO | 31 | 20 | 0 | 51 |
| AMAT | 30 | 179 | 0 | 209 |
| AIXA.DE | 28 | 24 | 0 | 52 |
| KLAC | 28 | 76 | 0 | 104 |
| 2454.TW | 27 | 25 | 0 | 52 |
| AEHR | 25 | 18 | 0 | 43 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 63 | 0 | 82 |
| LPK.DE | 18 | 5 | 0 | 23 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3410 observations across 29 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2009 | -0.76% | -0.90% | 44% | +0.00% |
| covered | flat | lagged | 1188 | -0.19% | -0.37% | 47% | +0.56% |
| covered | flat | ran | 821 | -1.57% | -1.64% | 39% | -0.81% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 102 | 40 | -0.78% | -4.37% | +3.59% |
| cyclical | 49 | 38 | +0.80% | -2.45% | +3.26% |
| unknown | 726 | 525 | -0.08% | -1.47% | +1.39% |
| compounder | 178 | 175 | +0.18% | -1.19% | +1.37% |
| semi_cyclical | 133 | 43 | -1.26% | -0.90% | -0.36% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1401 | -2.86% | -3.36% | 38% | +0.00% |
| covered | flat | lagged | 819 | -1.12% | -1.52% | 45% | +1.75% |
| covered | flat | ran | 582 | -5.32% | -5.35% | 29% | -2.46% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| unknown | 493 | 387 | -1.17% | -5.96% | +4.79% |
| compounder | 128 | 113 | +2.81% | -1.50% | +4.31% |
| semi_cyclical | 84 | 31 | -5.73% | -4.05% | -1.68% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $166.11 across 1345 calls.
