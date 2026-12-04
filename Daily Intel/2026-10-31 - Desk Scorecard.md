---
date: 2026-10-31
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-10-31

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
| 000660.KS | 492 | 347 | 0 | 839 |
| NVDA | 332 | 642 | 0 | 974 |
| AVGO | 322 | 179 | 0 | 501 |
| NBIS | 263 | 127 | 0 | 390 |
| MRVL | 190 | 95 | 0 | 285 |
| MU | 173 | 217 | 0 | 390 |
| 285A.T | 157 | 63 | 0 | 220 |
| INTC | 149 | 81 | 0 | 230 |
| CRWV | 136 | 134 | 0 | 270 |
| AMD | 106 | 101 | 0 | 207 |
| LITE | 82 | 61 | 0 | 143 |
| CRCL | 77 | 32 | 1 | 110 |
| BESI.AS | 76 | 33 | 0 | 109 |
| IREN | 75 | 56 | 0 | 131 |
| SPCX | 64 | 215 | 0 | 279 |
| TSM | 54 | 311 | 0 | 365 |
| META | 53 | 96 | 0 | 149 |
| 6981.T | 49 | 8 | 0 | 57 |
| COHR | 47 | 52 | 0 | 99 |
| 2802.T | 43 | 29 | 0 | 72 |
| SNDK | 43 | 191 | 0 | 234 |
| NET | 42 | 20 | 0 | 62 |
| CBRS | 38 | 11 | 0 | 49 |
| VRT | 36 | 97 | 0 | 133 |
| LRCX | 34 | 95 | 0 | 129 |
| 6976.T | 31 | 19 | 0 | 50 |
| AIXA.DE | 31 | 9 | 0 | 40 |
| 2454.TW | 30 | 12 | 0 | 42 |
| 3110.T | 30 | 5 | 0 | 35 |
| 6857.T | 30 | 22 | 0 | 52 |
| AMAT | 28 | 151 | 0 | 179 |
| IQE.L | 28 | 19 | 0 | 47 |
| ONTO | 26 | 16 | 0 | 42 |
| BE | 23 | 7 | 0 | 30 |
| ORCL | 23 | 49 | 0 | 72 |
| AAOI | 22 | 33 | 0 | 55 |
| KLAC | 22 | 72 | 0 | 94 |
| AEHR | 20 | 11 | 0 | 31 |
| ASM.AS | 19 | 56 | 0 | 75 |
| CAMT | 19 | 11 | 0 | 30 |

## Reachability

79 of 89 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 2300 observations across 22 formation dates and 74 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1437 | -0.87% | -1.16% | 41% | +0.00% |
| covered | pos | lagged | 652 | -0.23% | -0.54% | 45% | +0.64% |
| covered | pos | ran | 520 | -1.83% | -2.23% | 35% | -0.96% |
| covered | neg | lagged | 170 | -0.55% | -1.05% | 42% | +0.32% |
| covered | neg | ran | 90 | -0.22% | -0.11% | 48% | +0.64% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 211 | 176 | +0.50% | -1.80% | +2.30% |
| semi_cyclical | 197 | 95 | -1.10% | -2.54% | +1.44% |
| cyclical | 51 | 49 | -0.43% | -1.56% | +1.13% |
| unknown | 318 | 277 | -0.24% | -1.09% | +0.85% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 863 | -2.78% | -3.34% | 37% | +0.00% |
| covered | pos | lagged | 390 | -1.73% | -2.17% | 41% | +1.06% |
| covered | pos | ran | 312 | -5.37% | -5.30% | 30% | -2.58% |
| covered | neg | lagged | 100 | +0.56% | -2.04% | 41% | +3.34% |
| covered | neg | ran | 56 | -0.49% | -0.25% | 50% | +2.29% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 127 | 107 | +1.57% | -3.24% | +4.81% |
| unknown | 184 | 175 | -0.95% | -4.73% | +3.77% |
| semi_cyclical | 122 | 49 | -4.52% | -4.60% | +0.08% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $69.72 across 614 calls.
