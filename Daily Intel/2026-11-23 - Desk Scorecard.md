---
date: 2026-11-23
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-23

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 718 | 54% | +0.50% |
| avoid | 136 | 38% | -3.06% |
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
| 000660.KS | 465 | 516 | 0 | 981 |
| AVGO | 385 | 187 | 0 | 572 |
| NBIS | 342 | 192 | 0 | 534 |
| NVDA | 313 | 886 | 0 | 1199 |
| CRWV | 243 | 130 | 0 | 373 |
| MRVL | 187 | 136 | 0 | 323 |
| MU | 162 | 287 | 0 | 449 |
| INTC | 153 | 127 | 0 | 280 |
| AMD | 137 | 148 | 0 | 285 |
| 285A.T | 98 | 183 | 0 | 281 |
| CRCL | 87 | 41 | 1 | 129 |
| BESI.AS | 85 | 37 | 0 | 122 |
| META | 67 | 104 | 0 | 171 |
| TSM | 60 | 354 | 0 | 414 |
| IREN | 57 | 113 | 0 | 170 |
| LITE | 56 | 124 | 1 | 181 |
| SPCX | 56 | 313 | 0 | 369 |
| 2802.T | 55 | 34 | 0 | 89 |
| 6981.T | 53 | 21 | 0 | 74 |
| COHR | 51 | 79 | 0 | 130 |
| NET | 46 | 34 | 0 | 80 |
| AAOI | 41 | 29 | 0 | 70 |
| CBRS | 38 | 58 | 0 | 96 |
| VRT | 38 | 116 | 0 | 154 |
| 6976.T | 37 | 21 | 0 | 58 |
| BE | 36 | 11 | 0 | 47 |
| LRCX | 36 | 114 | 0 | 150 |
| 6857.T | 34 | 29 | 0 | 63 |
| 3110.T | 32 | 6 | 0 | 38 |
| IQE.L | 31 | 22 | 0 | 53 |
| ONTO | 31 | 20 | 0 | 51 |
| SNDK | 31 | 255 | 0 | 286 |
| KLAC | 29 | 76 | 0 | 105 |
| AIXA.DE | 28 | 24 | 0 | 52 |
| AMAT | 28 | 183 | 0 | 211 |
| AEHR | 25 | 18 | 0 | 43 |
| CAMT | 22 | 14 | 0 | 36 |
| 2454.TW | 21 | 36 | 0 | 57 |
| INTU | 21 | 16 | 2 | 39 |
| ASM.AS | 19 | 64 | 0 | 83 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3596 observations across 30 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2086 | -0.69% | -0.77% | 44% | +0.00% |
| covered | flat | lagged | 1234 | -0.19% | -0.30% | 47% | +0.50% |
| covered | flat | ran | 852 | -1.41% | -1.55% | 40% | -0.72% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| cyclical | 74 | 46 | -0.13% | -3.05% | +2.92% |
| binary | 83 | 34 | -0.16% | -2.71% | +2.54% |
| compounder | 161 | 146 | +0.04% | -1.24% | +1.28% |
| unknown | 827 | 591 | -0.14% | -1.31% | +1.17% |
| semi_cyclical | 89 | 35 | -1.09% | -0.28% | -0.82% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1467 | -2.71% | -3.29% | 39% | +0.00% |
| covered | flat | lagged | 860 | -0.91% | -1.24% | 46% | +1.80% |
| covered | flat | ran | 607 | -5.26% | -5.34% | 29% | -2.55% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| cyclical | 57 | 30 | -3.34% | -9.96% | +6.62% |
| compounder | 113 | 96 | +3.59% | -2.16% | +5.75% |
| unknown | 574 | 435 | -1.12% | -5.74% | +4.62% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 63 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 43 | -8.25% | -3.58% | 35% | +0.00% |
| covered | flat | ran | 22 | -9.76% | -4.34% | 27% | -1.50% |
| covered | flat | lagged | 21 | -6.68% | -1.85% | 43% | +1.58% |

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $195.32 across 1519 calls.
