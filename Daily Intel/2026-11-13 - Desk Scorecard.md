---
date: 2026-11-13
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-13

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 227 | 49% | -0.13% |
| avoid | 59 | 34% | -2.42% |
| buy | 10 | 40% | -0.78% |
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
| 000660.KS | 501 | 420 | 0 | 921 |
| AVGO | 356 | 189 | 0 | 545 |
| NBIS | 300 | 173 | 0 | 473 |
| NVDA | 279 | 787 | 0 | 1066 |
| MRVL | 193 | 121 | 0 | 314 |
| CRWV | 176 | 159 | 0 | 335 |
| INTC | 171 | 88 | 0 | 259 |
| MU | 161 | 257 | 0 | 418 |
| AMD | 123 | 126 | 0 | 249 |
| 285A.T | 118 | 142 | 0 | 260 |
| CRCL | 86 | 38 | 1 | 125 |
| BESI.AS | 79 | 33 | 0 | 112 |
| LITE | 79 | 92 | 1 | 172 |
| META | 65 | 103 | 0 | 168 |
| TSM | 63 | 328 | 0 | 391 |
| SPCX | 59 | 289 | 0 | 348 |
| IREN | 57 | 109 | 0 | 166 |
| 6981.T | 53 | 19 | 0 | 72 |
| 2802.T | 47 | 32 | 0 | 79 |
| COHR | 45 | 76 | 0 | 121 |
| CBRS | 43 | 11 | 0 | 54 |
| NET | 43 | 28 | 0 | 71 |
| AAOI | 40 | 26 | 0 | 66 |
| SNDK | 40 | 228 | 0 | 268 |
| VRT | 38 | 109 | 0 | 147 |
| 6976.T | 37 | 19 | 0 | 56 |
| BE | 33 | 9 | 0 | 42 |
| IQE.L | 31 | 17 | 0 | 48 |
| 3110.T | 30 | 6 | 0 | 36 |
| ONTO | 30 | 19 | 0 | 49 |
| 6857.T | 29 | 32 | 0 | 61 |
| AMAT | 29 | 166 | 0 | 195 |
| KLAC | 28 | 74 | 0 | 102 |
| AIXA.DE | 27 | 24 | 0 | 51 |
| LRCX | 27 | 119 | 0 | 146 |
| 2454.TW | 26 | 21 | 0 | 47 |
| AEHR | 25 | 18 | 0 | 43 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 62 | 0 | 81 |
| PANW | 18 | 24 | 0 | 42 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3106 observations across 27 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1857 | -0.77% | -1.05% | 42% | +0.00% |
| covered | flat | lagged | 1092 | -0.05% | -0.39% | 47% | +0.72% |
| covered | flat | ran | 765 | -1.79% | -1.88% | 37% | -1.02% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 95 | 37 | -0.46% | -4.68% | +4.22% |
| compounder | 154 | 146 | +0.73% | -1.57% | +2.30% |
| unknown | 589 | 487 | +0.05% | -1.39% | +1.44% |
| semi_cyclical | 196 | 72 | -0.69% | -1.89% | +1.20% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1249 | -2.97% | -3.46% | 37% | +0.00% |
| covered | flat | lagged | 724 | -1.14% | -1.71% | 44% | +1.84% |
| covered | flat | ran | 525 | -5.51% | -5.41% | 28% | -2.53% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 105 | 91 | +4.69% | -3.02% | +7.71% |
| semi_cyclical | 127 | 52 | -3.78% | -7.72% | +3.94% |
| unknown | 382 | 344 | -1.03% | -4.78% | +3.75% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $134.26 across 1098 calls.
