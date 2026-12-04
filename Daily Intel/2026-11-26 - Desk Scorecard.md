---
date: 2026-11-26
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-26

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 912 | 52% | +0.03% |
| avoid | 166 | 33% | -3.49% |
| hold | 16 | 44% | -15.91% |
| buy | 15 | 33% | -1.55% |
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
| 000660.KS | 594 | 401 | 0 | 995 |
| AVGO | 377 | 204 | 0 | 581 |
| NBIS | 325 | 215 | 0 | 540 |
| NVDA | 251 | 974 | 0 | 1225 |
| CRWV | 195 | 186 | 0 | 381 |
| INTC | 192 | 104 | 0 | 296 |
| 285A.T | 186 | 100 | 0 | 286 |
| MRVL | 182 | 144 | 0 | 326 |
| MU | 182 | 272 | 0 | 454 |
| AMD | 141 | 156 | 0 | 297 |
| CRCL | 87 | 41 | 1 | 129 |
| BESI.AS | 85 | 37 | 0 | 122 |
| META | 70 | 105 | 0 | 175 |
| TSM | 60 | 366 | 0 | 426 |
| IREN | 59 | 113 | 0 | 172 |
| 2802.T | 57 | 34 | 0 | 91 |
| COHR | 55 | 76 | 0 | 131 |
| 6981.T | 53 | 21 | 0 | 74 |
| LITE | 53 | 128 | 1 | 182 |
| SPCX | 53 | 325 | 0 | 378 |
| NET | 48 | 34 | 0 | 82 |
| CBRS | 42 | 55 | 0 | 97 |
| 2454.TW | 39 | 24 | 0 | 63 |
| VRT | 38 | 116 | 0 | 154 |
| 6976.T | 37 | 21 | 0 | 58 |
| BE | 36 | 12 | 0 | 48 |
| LRCX | 36 | 115 | 0 | 151 |
| AAOI | 35 | 38 | 0 | 73 |
| 6857.T | 34 | 29 | 0 | 63 |
| SNDK | 34 | 255 | 0 | 289 |
| 3110.T | 32 | 6 | 0 | 38 |
| ONTO | 31 | 20 | 0 | 51 |
| AIXA.DE | 30 | 24 | 0 | 54 |
| IQE.L | 30 | 23 | 0 | 53 |
| KLAC | 30 | 76 | 0 | 106 |
| AMAT | 28 | 184 | 0 | 212 |
| AEHR | 25 | 18 | 0 | 43 |
| INTU | 23 | 17 | 2 | 42 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 65 | 0 | 84 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3794 observations across 31 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2163 | -0.71% | -0.77% | 44% | +0.00% |
| covered | flat | lagged | 1278 | -0.27% | -0.32% | 47% | +0.45% |
| covered | flat | ran | 885 | -1.36% | -1.55% | 40% | -0.65% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| cyclical | 63 | 30 | +0.37% | -5.39% | +5.76% |
| binary | 85 | 36 | -0.13% | -2.34% | +2.20% |
| compounder | 148 | 142 | -0.01% | -1.16% | +1.14% |
| unknown | 901 | 652 | -0.25% | -1.20% | +0.95% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1543 | -2.58% | -2.85% | 40% | +0.00% |
| covered | flat | lagged | 910 | -0.79% | -0.99% | 47% | +1.79% |
| covered | flat | ran | 633 | -5.16% | -5.33% | 30% | -2.58% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 103 | 98 | +4.01% | -2.51% | +6.52% |
| unknown | 643 | 478 | -1.07% | -5.48% | +4.41% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 63 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 88 | -9.21% | -5.15% | 32% | +0.00% |
| covered | flat | ran | 47 | -11.46% | -5.71% | 23% | -2.25% |
| covered | flat | lagged | 41 | -6.64% | -3.86% | 41% | +2.57% |

Chase penalty by regime at 63 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| unknown | 35 | 35 | -6.37% | -13.11% | +6.75% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $197.10 across 1563 calls.
