---
date: 2026-11-04
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-04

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
| 000660.KS | 504 | 356 | 0 | 860 |
| AVGO | 349 | 163 | 0 | 512 |
| NBIS | 257 | 142 | 0 | 399 |
| NVDA | 256 | 739 | 0 | 995 |
| MRVL | 189 | 106 | 0 | 295 |
| INTC | 163 | 81 | 0 | 244 |
| MU | 159 | 234 | 0 | 393 |
| CRWV | 158 | 117 | 0 | 275 |
| AMD | 117 | 96 | 0 | 213 |
| 285A.T | 115 | 122 | 0 | 237 |
| BESI.AS | 78 | 31 | 0 | 109 |
| CRCL | 78 | 34 | 1 | 113 |
| META | 64 | 95 | 0 | 159 |
| LITE | 61 | 88 | 1 | 150 |
| SPCX | 59 | 230 | 0 | 289 |
| TSM | 53 | 318 | 0 | 371 |
| 6981.T | 51 | 12 | 0 | 63 |
| IREN | 49 | 83 | 0 | 132 |
| 2802.T | 45 | 30 | 0 | 75 |
| COHR | 43 | 57 | 0 | 100 |
| CBRS | 41 | 8 | 0 | 49 |
| NET | 40 | 23 | 0 | 63 |
| SNDK | 40 | 205 | 0 | 245 |
| VRT | 38 | 98 | 0 | 136 |
| 6976.T | 33 | 20 | 0 | 53 |
| 2454.TW | 31 | 12 | 0 | 43 |
| 3110.T | 29 | 6 | 0 | 35 |
| AMAT | 29 | 153 | 0 | 182 |
| ONTO | 28 | 14 | 0 | 42 |
| AAOI | 27 | 28 | 0 | 55 |
| 6857.T | 26 | 29 | 0 | 55 |
| KLAC | 26 | 70 | 0 | 96 |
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

Scored retroactively over the labelled news history: 2510 observations across 23 formation dates and 75 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1552 | -0.84% | -1.15% | 42% | +0.00% |
| covered | flat | lagged | 913 | -0.22% | -0.52% | 45% | +0.62% |
| covered | flat | ran | 639 | -1.72% | -1.90% | 36% | -0.88% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 130 | 118 | +0.75% | -1.32% | +2.07% |
| unknown | 538 | 434 | -0.03% | -1.50% | +1.47% |
| semi_cyclical | 128 | 46 | -1.47% | -1.67% | +0.19% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 958 | -3.20% | -3.84% | 36% | +0.00% |
| covered | flat | lagged | 545 | -1.44% | -2.02% | 41% | +1.76% |
| covered | flat | ran | 413 | -5.52% | -5.56% | 29% | -2.32% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 77 | 71 | +4.26% | -2.29% | +6.54% |
| unknown | 311 | 291 | -1.26% | -5.49% | +4.23% |
| semi_cyclical | 77 | 30 | -5.83% | -6.80% | +0.97% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $104.22 across 893 calls.
