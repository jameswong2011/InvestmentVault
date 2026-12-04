---
date: 2026-12-02
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-12-02

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 1083 | 51% | -0.21% |
| avoid | 196 | 35% | -2.88% |
| hold | 32 | 53% | -7.99% |
| buy | 18 | 28% | -3.18% |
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
| 000660.KS | 559 | 492 | 0 | 1051 |
| AVGO | 387 | 209 | 0 | 596 |
| NBIS | 365 | 197 | 0 | 562 |
| NVDA | 232 | 1052 | 0 | 1284 |
| MRVL | 212 | 119 | 0 | 331 |
| CRWV | 209 | 203 | 0 | 412 |
| 285A.T | 184 | 131 | 0 | 315 |
| MU | 157 | 319 | 0 | 476 |
| AMD | 144 | 164 | 0 | 308 |
| INTC | 132 | 176 | 0 | 308 |
| LITE | 88 | 97 | 1 | 186 |
| CRCL | 87 | 41 | 1 | 129 |
| BESI.AS | 86 | 38 | 0 | 124 |
| META | 71 | 109 | 0 | 180 |
| CBRS | 63 | 38 | 0 | 101 |
| IREN | 61 | 113 | 0 | 174 |
| TSM | 60 | 373 | 0 | 433 |
| 2802.T | 59 | 37 | 0 | 96 |
| 6981.T | 57 | 23 | 0 | 80 |
| SPCX | 52 | 345 | 0 | 397 |
| COHR | 48 | 89 | 0 | 137 |
| NET | 48 | 37 | 0 | 85 |
| 2454.TW | 45 | 25 | 0 | 70 |
| AAOI | 43 | 36 | 0 | 79 |
| BE | 41 | 13 | 0 | 54 |
| 6976.T | 40 | 22 | 0 | 62 |
| VRT | 38 | 117 | 0 | 155 |
| LRCX | 37 | 119 | 0 | 156 |
| 3110.T | 35 | 6 | 0 | 41 |
| AIXA.DE | 34 | 25 | 0 | 59 |
| 6857.T | 32 | 34 | 0 | 66 |
| ONTO | 31 | 20 | 0 | 51 |
| IQE.L | 30 | 23 | 0 | 53 |
| KLAC | 29 | 79 | 0 | 108 |
| AMAT | 28 | 187 | 0 | 215 |
| AEHR | 25 | 18 | 0 | 43 |
| SNDK | 25 | 273 | 0 | 298 |
| INTU | 23 | 17 | 2 | 42 |
| CAMT | 22 | 16 | 0 | 38 |
| ASM.AS | 19 | 68 | 0 | 87 |

## Reachability

80 of 93 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 14.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 4000 observations across 32 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2241 | -0.74% | -0.76% | 44% | +0.00% |
| covered | flat | lagged | 1316 | -0.26% | -0.30% | 47% | +0.48% |
| covered | flat | ran | 925 | -1.42% | -1.59% | 40% | -0.68% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 109 | 48 | -1.14% | -3.18% | +2.05% |
| compounder | 176 | 157 | +0.14% | -0.98% | +1.13% |
| unknown | 893 | 651 | -0.24% | -1.30% | +1.06% |
| semi_cyclical | 95 | 48 | -0.84% | -1.52% | +0.68% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1620 | -2.48% | -2.74% | 40% | +0.00% |
| covered | flat | lagged | 961 | -0.72% | -0.81% | 47% | +1.76% |
| covered | flat | ran | 659 | -5.04% | -5.26% | 30% | -2.56% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 85 | 32 | -3.74% | -9.76% | +6.02% |
| compounder | 128 | 108 | +3.24% | -2.08% | +5.32% |
| unknown | 652 | 475 | -1.02% | -5.59% | +4.57% |
| semi_cyclical | 62 | 31 | -2.96% | -0.74% | -2.21% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 63 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 139 | -8.59% | -4.75% | 35% | +0.00% |
| covered | flat | ran | 71 | -10.38% | -5.71% | 30% | -1.79% |
| covered | flat | lagged | 68 | -6.72% | -2.76% | 41% | +1.87% |

Chase penalty by regime at 63 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| unknown | 54 | 50 | -5.87% | -11.48% | +5.61% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $224.76 across 1741 calls.
