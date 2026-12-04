---
date: 2026-11-03
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-03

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
| 000660.KS | 503 | 350 | 0 | 853 |
| AVGO | 348 | 159 | 0 | 507 |
| NVDA | 256 | 732 | 0 | 988 |
| NBIS | 230 | 166 | 0 | 396 |
| MRVL | 207 | 85 | 0 | 292 |
| INTC | 160 | 80 | 0 | 240 |
| MU | 159 | 233 | 0 | 392 |
| CRWV | 147 | 126 | 0 | 273 |
| 285A.T | 144 | 87 | 0 | 231 |
| AMD | 117 | 95 | 0 | 212 |
| BESI.AS | 78 | 31 | 0 | 109 |
| CRCL | 78 | 34 | 1 | 113 |
| LITE | 72 | 75 | 0 | 147 |
| META | 61 | 96 | 0 | 157 |
| SPCX | 60 | 222 | 0 | 282 |
| TSM | 53 | 314 | 0 | 367 |
| 6981.T | 47 | 12 | 0 | 59 |
| IREN | 47 | 85 | 0 | 132 |
| 2802.T | 45 | 29 | 0 | 74 |
| COHR | 43 | 56 | 0 | 99 |
| CBRS | 41 | 8 | 0 | 49 |
| NET | 40 | 23 | 0 | 63 |
| SNDK | 40 | 200 | 0 | 240 |
| VRT | 38 | 97 | 0 | 135 |
| 2454.TW | 31 | 12 | 0 | 43 |
| 6976.T | 31 | 20 | 0 | 51 |
| 3110.T | 29 | 6 | 0 | 35 |
| AMAT | 29 | 152 | 0 | 181 |
| ONTO | 28 | 14 | 0 | 42 |
| AAOI | 27 | 28 | 0 | 55 |
| KLAC | 26 | 69 | 0 | 95 |
| LRCX | 26 | 105 | 0 | 131 |
| 6857.T | 25 | 29 | 0 | 54 |
| AIXA.DE | 24 | 19 | 0 | 43 |
| BE | 24 | 6 | 0 | 30 |
| IQE.L | 24 | 23 | 0 | 47 |
| AEHR | 20 | 11 | 0 | 31 |
| CAMT | 19 | 11 | 0 | 30 |
| ASM.AS | 18 | 58 | 0 | 76 |
| PANW | 17 | 20 | 0 | 37 |

## Reachability

78 of 89 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 13.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 2509 observations across 23 formation dates and 75 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1552 | -0.83% | -1.15% | 42% | +0.00% |
| covered | flat | lagged | 913 | -0.22% | -0.52% | 45% | +0.62% |
| covered | flat | ran | 639 | -1.72% | -1.90% | 36% | -0.88% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 130 | 118 | +0.75% | -1.32% | +2.07% |
| unknown | 519 | 430 | -0.01% | -1.37% | +1.36% |
| semi_cyclical | 147 | 50 | -1.36% | -2.71% | +1.35% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 957 | -3.19% | -3.83% | 36% | +0.00% |
| covered | flat | lagged | 544 | -1.42% | -1.99% | 41% | +1.77% |
| covered | flat | ran | 413 | -5.52% | -5.56% | 29% | -2.33% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 77 | 71 | +4.26% | -2.29% | +6.54% |
| unknown | 300 | 287 | -0.76% | -5.37% | +4.61% |
| semi_cyclical | 87 | 34 | -6.92% | -7.66% | +0.74% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $103.72 across 881 calls.
