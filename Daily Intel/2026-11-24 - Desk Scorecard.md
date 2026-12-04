---
date: 2026-11-24
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-24

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 780 | 53% | +0.25% |
| avoid | 146 | 36% | -3.35% |
| buy | 13 | 38% | -1.05% |
| hold | 4 | 25% | -23.92% |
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
| 000660.KS | 468 | 521 | 0 | 989 |
| AVGO | 390 | 189 | 0 | 579 |
| NBIS | 343 | 195 | 0 | 538 |
| NVDA | 315 | 901 | 0 | 1216 |
| CRWV | 245 | 134 | 0 | 379 |
| MRVL | 187 | 136 | 0 | 323 |
| MU | 163 | 288 | 0 | 451 |
| INTC | 160 | 130 | 0 | 290 |
| AMD | 140 | 155 | 0 | 295 |
| 285A.T | 100 | 184 | 0 | 284 |
| CRCL | 87 | 41 | 1 | 129 |
| BESI.AS | 85 | 37 | 0 | 122 |
| META | 69 | 104 | 0 | 173 |
| TSM | 60 | 358 | 0 | 418 |
| 2802.T | 57 | 34 | 0 | 91 |
| IREN | 57 | 115 | 0 | 172 |
| LITE | 56 | 124 | 1 | 181 |
| SPCX | 56 | 319 | 0 | 375 |
| 6981.T | 53 | 21 | 0 | 74 |
| COHR | 51 | 79 | 0 | 130 |
| NET | 46 | 36 | 0 | 82 |
| AAOI | 41 | 29 | 0 | 70 |
| CBRS | 38 | 59 | 0 | 97 |
| VRT | 38 | 116 | 0 | 154 |
| 6976.T | 37 | 21 | 0 | 58 |
| BE | 36 | 11 | 0 | 47 |
| LRCX | 36 | 114 | 0 | 150 |
| 6857.T | 34 | 29 | 0 | 63 |
| 3110.T | 32 | 6 | 0 | 38 |
| IQE.L | 31 | 22 | 0 | 53 |
| ONTO | 31 | 20 | 0 | 51 |
| SNDK | 31 | 257 | 0 | 288 |
| AIXA.DE | 29 | 24 | 0 | 53 |
| KLAC | 29 | 76 | 0 | 105 |
| AMAT | 28 | 183 | 0 | 211 |
| AEHR | 25 | 18 | 0 | 43 |
| 2454.TW | 24 | 37 | 0 | 61 |
| INTU | 23 | 16 | 2 | 41 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 64 | 0 | 83 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 14.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3599 observations across 30 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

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
| ALL | — | — | 1469 | -2.72% | -3.29% | 39% | +0.00% |
| covered | flat | lagged | 861 | -0.90% | -1.22% | 46% | +1.82% |
| covered | flat | ran | 608 | -5.29% | -5.35% | 29% | -2.58% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| cyclical | 57 | 30 | -3.34% | -9.96% | +6.62% |
| compounder | 113 | 97 | +3.59% | -2.41% | +6.00% |
| unknown | 575 | 435 | -1.10% | -5.74% | +4.63% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 63 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 44 | -8.41% | -3.78% | 34% | +0.00% |
| covered | flat | lagged | 22 | -7.06% | -2.72% | 41% | +1.35% |
| covered | flat | ran | 22 | -9.76% | -4.34% | 27% | -1.35% |

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $195.62 across 1523 calls.
