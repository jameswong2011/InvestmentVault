---
date: 2026-11-17
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-17

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 407 | 53% | +0.31% |
| avoid | 89 | 36% | -2.96% |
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
| 000660.KS | 549 | 386 | 0 | 935 |
| AVGO | 373 | 176 | 0 | 549 |
| NVDA | 319 | 777 | 0 | 1096 |
| NBIS | 317 | 187 | 0 | 504 |
| CRWV | 225 | 124 | 0 | 349 |
| MRVL | 196 | 119 | 0 | 315 |
| MU | 167 | 257 | 0 | 424 |
| 285A.T | 118 | 143 | 0 | 261 |
| AMD | 118 | 141 | 0 | 259 |
| INTC | 107 | 156 | 0 | 263 |
| CRCL | 86 | 40 | 1 | 127 |
| BESI.AS | 81 | 34 | 0 | 115 |
| LITE | 80 | 94 | 1 | 175 |
| META | 67 | 103 | 0 | 170 |
| IREN | 63 | 103 | 0 | 166 |
| TSM | 63 | 333 | 0 | 396 |
| SPCX | 58 | 297 | 0 | 355 |
| 6981.T | 53 | 20 | 0 | 73 |
| 2802.T | 47 | 32 | 0 | 79 |
| COHR | 46 | 80 | 0 | 126 |
| NET | 44 | 29 | 0 | 73 |
| AAOI | 40 | 26 | 0 | 66 |
| SNDK | 40 | 229 | 0 | 269 |
| VRT | 38 | 111 | 0 | 149 |
| 6976.T | 37 | 20 | 0 | 57 |
| CBRS | 36 | 49 | 0 | 85 |
| 6857.T | 34 | 29 | 0 | 63 |
| BE | 34 | 10 | 0 | 44 |
| 3110.T | 31 | 6 | 0 | 37 |
| IQE.L | 31 | 17 | 0 | 48 |
| ONTO | 31 | 19 | 0 | 50 |
| AIXA.DE | 28 | 24 | 0 | 52 |
| KLAC | 28 | 75 | 0 | 103 |
| 2454.TW | 27 | 23 | 0 | 50 |
| LRCX | 27 | 120 | 0 | 147 |
| AEHR | 25 | 18 | 0 | 43 |
| AMAT | 23 | 181 | 0 | 204 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 63 | 0 | 82 |
| PANW | 18 | 24 | 0 | 42 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 13.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3258 observations across 28 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1935 | -0.75% | -0.95% | 43% | +0.00% |
| covered | flat | lagged | 1144 | -0.12% | -0.38% | 47% | +0.64% |
| covered | flat | ran | 791 | -1.68% | -1.71% | 38% | -0.92% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 151 | 134 | +0.83% | -1.64% | +2.48% |
| unknown | 726 | 563 | -0.13% | -1.56% | +1.43% |
| semi_cyclical | 148 | 48 | -1.16% | -0.73% | -0.43% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1323 | -2.96% | -3.45% | 38% | +0.00% |
| covered | flat | lagged | 767 | -1.23% | -1.67% | 44% | +1.73% |
| covered | flat | ran | 556 | -5.35% | -5.39% | 29% | -2.39% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 104 | 84 | +4.66% | -2.66% | +7.32% |
| unknown | 478 | 412 | -1.59% | -5.82% | +4.23% |
| semi_cyclical | 96 | 33 | -5.60% | -3.68% | -1.92% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $163.71 across 1284 calls.
