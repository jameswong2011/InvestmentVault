---
date: 2026-11-05
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-05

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
| 000660.KS | 457 | 405 | 0 | 862 |
| AVGO | 352 | 164 | 0 | 516 |
| NBIS | 258 | 142 | 0 | 400 |
| NVDA | 219 | 777 | 0 | 996 |
| MRVL | 189 | 107 | 0 | 296 |
| INTC | 164 | 81 | 0 | 245 |
| MU | 159 | 235 | 0 | 394 |
| CRWV | 158 | 118 | 0 | 276 |
| AMD | 118 | 96 | 0 | 214 |
| 285A.T | 116 | 124 | 0 | 240 |
| CRCL | 80 | 34 | 1 | 115 |
| BESI.AS | 78 | 31 | 0 | 109 |
| SPCX | 68 | 224 | 0 | 292 |
| META | 64 | 95 | 0 | 159 |
| LITE | 62 | 88 | 1 | 151 |
| TSM | 53 | 318 | 0 | 371 |
| 6981.T | 52 | 12 | 0 | 64 |
| IREN | 50 | 83 | 0 | 133 |
| 2802.T | 45 | 30 | 0 | 75 |
| COHR | 43 | 57 | 0 | 100 |
| CBRS | 41 | 8 | 0 | 49 |
| NET | 40 | 23 | 0 | 63 |
| SNDK | 40 | 209 | 0 | 249 |
| VRT | 38 | 100 | 0 | 138 |
| 6976.T | 33 | 20 | 0 | 53 |
| 2454.TW | 32 | 12 | 0 | 44 |
| 3110.T | 29 | 6 | 0 | 35 |
| AMAT | 29 | 153 | 0 | 182 |
| ONTO | 28 | 14 | 0 | 42 |
| 6857.T | 27 | 29 | 0 | 56 |
| AAOI | 27 | 28 | 0 | 55 |
| KLAC | 26 | 71 | 0 | 97 |
| LRCX | 26 | 106 | 0 | 132 |
| AIXA.DE | 25 | 20 | 0 | 45 |
| BE | 24 | 7 | 0 | 31 |
| IQE.L | 24 | 23 | 0 | 47 |
| AEHR | 19 | 13 | 0 | 32 |
| CAMT | 19 | 11 | 0 | 30 |
| ASM.AS | 18 | 59 | 0 | 77 |
| PANW | 17 | 20 | 0 | 37 |

## Reachability

78 of 89 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 13.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 2650 observations across 24 formation dates and 76 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1621 | -0.80% | -1.10% | 42% | +0.00% |
| covered | flat | lagged | 961 | -0.19% | -0.50% | 46% | +0.61% |
| covered | flat | ran | 660 | -1.68% | -1.86% | 37% | -0.88% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 128 | 108 | +0.79% | -1.44% | +2.23% |
| unknown | 574 | 464 | -0.02% | -1.44% | +1.42% |
| semi_cyclical | 137 | 46 | -1.33% | -1.67% | +0.34% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1029 | -3.13% | -3.69% | 37% | +0.00% |
| covered | flat | lagged | 583 | -1.17% | -1.71% | 43% | +1.96% |
| covered | flat | ran | 446 | -5.69% | -5.60% | 28% | -2.56% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 77 | 67 | +5.12% | -2.82% | +7.94% |
| unknown | 341 | 322 | -0.93% | -5.56% | +4.63% |
| semi_cyclical | 80 | 34 | -5.74% | -6.49% | +0.75% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $104.50 across 899 calls.
