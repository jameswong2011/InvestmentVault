---
date: 2026-11-25
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-25

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 845 | 53% | +0.17% |
| avoid | 156 | 34% | -3.46% |
| buy | 14 | 36% | -1.39% |
| hold | 10 | 30% | -17.50% |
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
| 000660.KS | 521 | 468 | 0 | 989 |
| AVGO | 375 | 204 | 0 | 579 |
| NBIS | 330 | 208 | 0 | 538 |
| NVDA | 300 | 916 | 0 | 1216 |
| CRWV | 241 | 138 | 0 | 379 |
| 285A.T | 186 | 98 | 0 | 284 |
| MRVL | 181 | 142 | 0 | 323 |
| MU | 163 | 288 | 0 | 451 |
| INTC | 160 | 130 | 0 | 290 |
| AMD | 140 | 155 | 0 | 295 |
| CRCL | 87 | 41 | 1 | 129 |
| BESI.AS | 85 | 37 | 0 | 122 |
| META | 69 | 104 | 0 | 173 |
| SPCX | 66 | 309 | 0 | 375 |
| TSM | 60 | 358 | 0 | 418 |
| IREN | 59 | 113 | 0 | 172 |
| 2802.T | 57 | 34 | 0 | 91 |
| COHR | 54 | 76 | 0 | 130 |
| 6981.T | 53 | 21 | 0 | 74 |
| LITE | 53 | 127 | 1 | 181 |
| NET | 48 | 34 | 0 | 82 |
| SNDK | 40 | 248 | 0 | 288 |
| 2454.TW | 38 | 23 | 0 | 61 |
| CBRS | 38 | 59 | 0 | 97 |
| VRT | 38 | 116 | 0 | 154 |
| 6976.T | 37 | 21 | 0 | 58 |
| BE | 36 | 11 | 0 | 47 |
| LRCX | 36 | 114 | 0 | 150 |
| 6857.T | 34 | 29 | 0 | 63 |
| AAOI | 33 | 37 | 0 | 70 |
| 3110.T | 32 | 6 | 0 | 38 |
| ONTO | 31 | 20 | 0 | 51 |
| IQE.L | 30 | 23 | 0 | 53 |
| AIXA.DE | 29 | 24 | 0 | 53 |
| KLAC | 29 | 76 | 0 | 105 |
| AMAT | 28 | 183 | 0 | 211 |
| AEHR | 25 | 18 | 0 | 43 |
| INTU | 23 | 16 | 2 | 41 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 64 | 0 | 83 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3786 observations across 31 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2156 | -0.73% | -0.77% | 44% | +0.00% |
| covered | flat | lagged | 1271 | -0.29% | -0.37% | 47% | +0.44% |
| covered | flat | ran | 885 | -1.36% | -1.55% | 40% | -0.63% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| cyclical | 70 | 52 | +0.39% | -3.19% | +3.58% |
| binary | 85 | 36 | -0.13% | -2.34% | +2.20% |
| compounder | 147 | 142 | -0.03% | -1.16% | +1.12% |
| unknown | 889 | 630 | -0.28% | -1.23% | +0.95% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1543 | -2.58% | -2.85% | 40% | +0.00% |
| covered | flat | lagged | 910 | -0.79% | -0.97% | 47% | +1.79% |
| covered | flat | ran | 633 | -5.16% | -5.33% | 30% | -2.58% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| cyclical | 56 | 34 | -0.67% | -8.57% | +7.90% |
| compounder | 103 | 98 | +4.01% | -2.51% | +6.52% |
| unknown | 634 | 464 | -1.13% | -5.57% | +4.43% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 63 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 87 | -9.20% | -4.75% | 32% | +0.00% |
| covered | flat | ran | 46 | -11.48% | -5.65% | 24% | -2.28% |
| covered | flat | lagged | 41 | -6.64% | -3.86% | 41% | +2.56% |

Chase penalty by regime at 63 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| unknown | 35 | 33 | -6.37% | -14.28% | +7.91% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $196.27 across 1544 calls.
