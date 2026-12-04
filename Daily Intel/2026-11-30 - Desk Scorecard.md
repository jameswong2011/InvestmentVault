---
date: 2026-11-30
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-30

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 972 | 52% | -0.04% |
| avoid | 176 | 33% | -3.39% |
| hold | 22 | 50% | -11.40% |
| buy | 16 | 31% | -2.06% |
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
| 000660.KS | 452 | 583 | 0 | 1035 |
| AVGO | 386 | 209 | 0 | 595 |
| NBIS | 349 | 210 | 0 | 559 |
| NVDA | 270 | 1002 | 0 | 1272 |
| MRVL | 212 | 119 | 0 | 331 |
| CRWV | 206 | 201 | 0 | 407 |
| 285A.T | 181 | 125 | 0 | 306 |
| MU | 157 | 313 | 0 | 470 |
| AMD | 143 | 164 | 0 | 307 |
| INTC | 132 | 174 | 0 | 306 |
| LITE | 88 | 97 | 1 | 186 |
| CRCL | 87 | 41 | 1 | 129 |
| BESI.AS | 85 | 37 | 0 | 122 |
| META | 70 | 109 | 0 | 179 |
| CBRS | 63 | 38 | 0 | 101 |
| IREN | 61 | 113 | 0 | 174 |
| TSM | 60 | 372 | 0 | 432 |
| 2802.T | 59 | 37 | 0 | 96 |
| 6981.T | 53 | 21 | 0 | 74 |
| SPCX | 52 | 345 | 0 | 397 |
| COHR | 48 | 89 | 0 | 137 |
| NET | 48 | 37 | 0 | 85 |
| 2454.TW | 45 | 25 | 0 | 70 |
| AAOI | 43 | 35 | 0 | 78 |
| BE | 41 | 13 | 0 | 54 |
| VRT | 38 | 117 | 0 | 155 |
| 6976.T | 37 | 21 | 0 | 58 |
| LRCX | 37 | 118 | 0 | 155 |
| 3110.T | 35 | 6 | 0 | 41 |
| 6857.T | 32 | 34 | 0 | 66 |
| AIXA.DE | 32 | 25 | 0 | 57 |
| ONTO | 31 | 20 | 0 | 51 |
| IQE.L | 30 | 23 | 0 | 53 |
| KLAC | 29 | 79 | 0 | 108 |
| AMAT | 28 | 187 | 0 | 215 |
| AEHR | 25 | 18 | 0 | 43 |
| SNDK | 25 | 270 | 0 | 295 |
| INTU | 23 | 17 | 2 | 42 |
| CAMT | 22 | 16 | 0 | 38 |
| ASM.AS | 19 | 68 | 0 | 87 |

## Reachability

79 of 92 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 14.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3990 observations across 32 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2233 | -0.74% | -0.78% | 44% | +0.00% |
| covered | flat | lagged | 1311 | -0.26% | -0.31% | 47% | +0.48% |
| covered | flat | ran | 922 | -1.43% | -1.61% | 40% | -0.68% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 86 | 39 | -0.21% | -2.10% | +1.88% |
| compounder | 159 | 141 | +0.42% | -1.07% | +1.49% |
| unknown | 929 | 675 | -0.39% | -1.37% | +0.98% |
| semi_cyclical | 95 | 46 | -0.84% | -1.66% | +0.82% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1619 | -2.47% | -2.72% | 40% | +0.00% |
| covered | flat | lagged | 960 | -0.70% | -0.76% | 47% | +1.76% |
| covered | flat | ran | 659 | -5.04% | -5.26% | 30% | -2.57% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 120 | 92 | +3.60% | -1.20% | +4.81% |
| unknown | 674 | 500 | -1.32% | -5.96% | +4.64% |
| semi_cyclical | 62 | 31 | -2.96% | -0.74% | -2.21% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 63 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 138 | -8.56% | -4.72% | 36% | +0.00% |
| covered | flat | ran | 70 | -10.34% | -5.65% | 30% | -1.78% |
| covered | flat | lagged | 68 | -6.72% | -2.76% | 41% | +1.83% |

Chase penalty by regime at 63 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| unknown | 56 | 54 | -7.26% | -12.34% | +5.08% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $224.35 across 1733 calls.
