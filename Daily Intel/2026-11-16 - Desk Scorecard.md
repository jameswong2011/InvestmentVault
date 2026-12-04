---
date: 2026-11-16
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-16

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 339 | 50% | +0.15% |
| avoid | 79 | 35% | -2.98% |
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
| 000660.KS | 597 | 334 | 0 | 931 |
| AVGO | 373 | 175 | 0 | 548 |
| NBIS | 317 | 177 | 0 | 494 |
| MRVL | 196 | 118 | 0 | 314 |
| CRWV | 188 | 159 | 0 | 347 |
| NVDA | 186 | 904 | 0 | 1090 |
| INTC | 176 | 86 | 0 | 262 |
| MU | 151 | 271 | 0 | 422 |
| AMD | 135 | 122 | 0 | 257 |
| 285A.T | 118 | 143 | 0 | 261 |
| CRCL | 86 | 40 | 1 | 127 |
| BESI.AS | 80 | 33 | 0 | 113 |
| LITE | 80 | 92 | 1 | 173 |
| META | 67 | 102 | 0 | 169 |
| TSM | 63 | 333 | 0 | 396 |
| CBRS | 62 | 19 | 0 | 81 |
| SPCX | 59 | 296 | 0 | 355 |
| 6981.T | 53 | 19 | 0 | 72 |
| IREN | 53 | 113 | 0 | 166 |
| 2802.T | 47 | 32 | 0 | 79 |
| COHR | 46 | 79 | 0 | 125 |
| NET | 43 | 29 | 0 | 72 |
| AAOI | 40 | 26 | 0 | 66 |
| SNDK | 40 | 229 | 0 | 269 |
| VRT | 38 | 111 | 0 | 149 |
| 6976.T | 37 | 19 | 0 | 56 |
| 6857.T | 34 | 29 | 0 | 63 |
| BE | 34 | 10 | 0 | 44 |
| 3110.T | 31 | 6 | 0 | 37 |
| IQE.L | 31 | 17 | 0 | 48 |
| ONTO | 31 | 19 | 0 | 50 |
| KLAC | 28 | 75 | 0 | 103 |
| 2454.TW | 27 | 22 | 0 | 49 |
| AIXA.DE | 27 | 24 | 0 | 51 |
| LRCX | 27 | 120 | 0 | 147 |
| AEHR | 25 | 18 | 0 | 43 |
| AMAT | 23 | 177 | 0 | 200 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 63 | 0 | 82 |
| PANW | 18 | 24 | 0 | 42 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 13.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3116 observations across 27 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1858 | -0.78% | -1.06% | 42% | +0.00% |
| covered | flat | lagged | 1093 | -0.08% | -0.39% | 46% | +0.71% |
| covered | flat | ran | 765 | -1.79% | -1.88% | 37% | -1.01% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 95 | 37 | -0.46% | -4.68% | +4.22% |
| cyclical | 46 | 35 | +0.61% | -3.10% | +3.71% |
| compounder | 154 | 146 | +0.73% | -1.57% | +2.31% |
| unknown | 656 | 502 | -0.02% | -1.64% | +1.62% |
| semi_cyclical | 142 | 45 | -1.20% | -0.87% | -0.33% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1258 | -3.01% | -3.47% | 37% | +0.00% |
| covered | flat | lagged | 727 | -1.16% | -1.71% | 43% | +1.85% |
| covered | flat | ran | 531 | -5.55% | -5.43% | 28% | -2.53% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 105 | 93 | +4.69% | -3.21% | +7.91% |
| unknown | 426 | 363 | -1.43% | -5.60% | +4.17% |
| semi_cyclical | 92 | 30 | -5.81% | -4.37% | -1.45% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $163.22 across 1271 calls.
