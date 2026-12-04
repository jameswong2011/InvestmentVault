---
date: 2026-11-02
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-02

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
| 000660.KS | 529 | 314 | 0 | 843 |
| AVGO | 346 | 159 | 0 | 505 |
| NBIS | 246 | 150 | 0 | 396 |
| MRVL | 200 | 89 | 0 | 289 |
| CRWV | 180 | 93 | 0 | 273 |
| NVDA | 177 | 806 | 0 | 983 |
| MU | 165 | 225 | 0 | 390 |
| INTC | 157 | 79 | 0 | 236 |
| 285A.T | 138 | 84 | 0 | 222 |
| AMD | 116 | 95 | 0 | 211 |
| LITE | 84 | 61 | 0 | 145 |
| CRCL | 77 | 32 | 1 | 110 |
| BESI.AS | 76 | 33 | 0 | 109 |
| SPCX | 61 | 219 | 0 | 280 |
| META | 60 | 93 | 0 | 153 |
| TSM | 53 | 314 | 0 | 367 |
| IREN | 48 | 84 | 0 | 132 |
| 6981.T | 47 | 11 | 0 | 58 |
| 2802.T | 45 | 29 | 0 | 74 |
| COHR | 43 | 56 | 0 | 99 |
| CBRS | 41 | 8 | 0 | 49 |
| NET | 40 | 22 | 0 | 62 |
| SNDK | 40 | 200 | 0 | 240 |
| VRT | 38 | 97 | 0 | 135 |
| 6976.T | 31 | 20 | 0 | 51 |
| 2454.TW | 30 | 12 | 0 | 42 |
| 3110.T | 29 | 6 | 0 | 35 |
| AMAT | 29 | 152 | 0 | 181 |
| ONTO | 28 | 14 | 0 | 42 |
| AAOI | 27 | 28 | 0 | 55 |
| KLAC | 26 | 69 | 0 | 95 |
| LRCX | 26 | 105 | 0 | 131 |
| 6857.T | 24 | 29 | 0 | 53 |
| AIXA.DE | 24 | 19 | 0 | 43 |
| BE | 24 | 6 | 0 | 30 |
| IQE.L | 24 | 23 | 0 | 47 |
| ORCL | 23 | 51 | 0 | 74 |
| AEHR | 20 | 11 | 0 | 31 |
| CAMT | 19 | 11 | 0 | 30 |
| ASM.AS | 18 | 57 | 0 | 75 |

## Reachability

78 of 89 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 13.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 2370 observations across 22 formation dates and 74 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1477 | -0.95% | -1.21% | 41% | +0.00% |
| covered | flat | lagged | 864 | -0.29% | -0.62% | 45% | +0.66% |
| covered | flat | ran | 613 | -1.88% | -2.04% | 35% | -0.93% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 77 | 30 | -0.50% | -5.65% | +5.15% |
| cyclical | 57 | 31 | -0.68% | -4.49% | +3.80% |
| semi_cyclical | 116 | 49 | -1.21% | -2.99% | +1.78% |
| compounder | 129 | 84 | -0.13% | -1.80% | +1.67% |
| unknown | 485 | 419 | -0.03% | -1.30% | +1.27% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 893 | -3.15% | -3.82% | 36% | +0.00% |
| covered | flat | lagged | 515 | -1.58% | -2.04% | 40% | +1.57% |
| covered | flat | ran | 378 | -5.28% | -5.30% | 30% | -2.13% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| unknown | 280 | 268 | -0.67% | -4.69% | +4.03% |
| compounder | 79 | 45 | +0.72% | -1.88% | +2.60% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $103.14 across 866 calls.
