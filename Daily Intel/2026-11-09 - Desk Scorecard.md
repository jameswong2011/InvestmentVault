---
date: 2026-11-09
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-09

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| avoid | 17 | 35% | -0.88% |
| buy | 5 | 20% | -1.94% |
| sell | 1 | 0% | -9.70% |
| flat | 1 | 0% | -11.45% |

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
| 000660.KS | 543 | 353 | 0 | 896 |
| NVDA | 307 | 715 | 0 | 1022 |
| NBIS | 292 | 143 | 0 | 435 |
| AVGO | 243 | 291 | 0 | 534 |
| MRVL | 193 | 115 | 0 | 308 |
| INTC | 167 | 84 | 0 | 251 |
| CRWV | 164 | 131 | 0 | 295 |
| MU | 160 | 250 | 0 | 410 |
| AMD | 122 | 104 | 0 | 226 |
| 285A.T | 118 | 134 | 0 | 252 |
| CRCL | 84 | 38 | 1 | 123 |
| BESI.AS | 79 | 32 | 0 | 111 |
| LITE | 77 | 88 | 1 | 166 |
| META | 65 | 100 | 0 | 165 |
| IREN | 56 | 99 | 0 | 155 |
| SPCX | 56 | 256 | 0 | 312 |
| TSM | 53 | 327 | 0 | 380 |
| 6981.T | 51 | 19 | 0 | 70 |
| COHR | 48 | 65 | 0 | 113 |
| 2802.T | 45 | 32 | 0 | 77 |
| NET | 42 | 27 | 0 | 69 |
| CBRS | 41 | 10 | 0 | 51 |
| SNDK | 40 | 215 | 0 | 255 |
| VRT | 38 | 104 | 0 | 142 |
| 6976.T | 37 | 19 | 0 | 56 |
| 3110.T | 30 | 6 | 0 | 36 |
| AAOI | 29 | 33 | 0 | 62 |
| AMAT | 29 | 157 | 0 | 186 |
| BE | 29 | 9 | 0 | 38 |
| ONTO | 28 | 14 | 0 | 42 |
| 6857.T | 27 | 30 | 0 | 57 |
| KLAC | 27 | 71 | 0 | 98 |
| 2454.TW | 26 | 21 | 0 | 47 |
| AIXA.DE | 26 | 22 | 0 | 48 |
| LRCX | 26 | 113 | 0 | 139 |
| AEHR | 25 | 16 | 0 | 41 |
| IQE.L | 24 | 23 | 0 | 47 |
| CAMT | 21 | 13 | 0 | 34 |
| ASM.AS | 18 | 60 | 0 | 78 |
| PANW | 17 | 23 | 0 | 40 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 2801 observations across 25 formation dates and 76 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1697 | -0.71% | -1.06% | 42% | +0.00% |
| covered | flat | lagged | 1007 | -0.11% | -0.49% | 46% | +0.60% |
| covered | flat | ran | 690 | -1.59% | -1.76% | 37% | -0.88% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 89 | 33 | -0.33% | -4.98% | +4.65% |
| compounder | 133 | 115 | +0.83% | -1.42% | +2.25% |
| unknown | 565 | 470 | +0.06% | -1.20% | +1.26% |
| semi_cyclical | 166 | 52 | -1.00% | -1.61% | +0.61% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1104 | -3.00% | -3.47% | 37% | +0.00% |
| covered | flat | lagged | 637 | -1.18% | -1.88% | 42% | +1.82% |
| covered | flat | ran | 467 | -5.49% | -5.36% | 29% | -2.49% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 85 | 70 | +4.84% | -2.53% | +7.37% |
| unknown | 347 | 328 | -0.79% | -4.92% | +4.13% |
| semi_cyclical | 105 | 37 | -4.95% | -6.07% | +1.12% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $132.51 across 1063 calls.
