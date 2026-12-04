---
date: 2026-11-19
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-19

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 541 | 53% | +0.19% |
| avoid | 109 | 37% | -3.12% |
| buy | 12 | 33% | -1.17% |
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
| 000660.KS | 577 | 370 | 0 | 947 |
| AVGO | 326 | 230 | 0 | 556 |
| NBIS | 313 | 199 | 0 | 512 |
| NVDA | 259 | 862 | 0 | 1121 |
| CRWV | 236 | 117 | 0 | 353 |
| MRVL | 211 | 106 | 0 | 317 |
| MU | 167 | 261 | 0 | 428 |
| INTC | 165 | 99 | 0 | 264 |
| 285A.T | 145 | 118 | 0 | 263 |
| AMD | 128 | 137 | 0 | 265 |
| IREN | 93 | 73 | 0 | 166 |
| CRCL | 86 | 40 | 1 | 127 |
| BESI.AS | 81 | 34 | 0 | 115 |
| LITE | 81 | 95 | 1 | 177 |
| META | 67 | 103 | 0 | 170 |
| SPCX | 58 | 299 | 0 | 357 |
| 6981.T | 53 | 20 | 0 | 73 |
| TSM | 51 | 350 | 0 | 401 |
| 2802.T | 47 | 33 | 0 | 80 |
| COHR | 46 | 81 | 0 | 127 |
| NET | 45 | 29 | 0 | 74 |
| CBRS | 41 | 47 | 0 | 88 |
| AAOI | 40 | 27 | 0 | 67 |
| VRT | 38 | 114 | 0 | 152 |
| 6976.T | 37 | 20 | 0 | 57 |
| BE | 36 | 10 | 0 | 46 |
| SNDK | 35 | 238 | 0 | 273 |
| 6857.T | 34 | 29 | 0 | 63 |
| 3110.T | 32 | 6 | 0 | 38 |
| 2454.TW | 31 | 20 | 0 | 51 |
| IQE.L | 31 | 17 | 0 | 48 |
| ONTO | 31 | 19 | 0 | 50 |
| AIXA.DE | 28 | 24 | 0 | 52 |
| KLAC | 28 | 75 | 0 | 103 |
| LRCX | 27 | 120 | 0 | 147 |
| AEHR | 25 | 18 | 0 | 43 |
| AMAT | 23 | 183 | 0 | 206 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 63 | 0 | 82 |
| PANW | 18 | 24 | 0 | 42 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 13.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 3406 observations across 29 formation dates and 77 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2011 | -0.76% | -0.90% | 44% | +0.00% |
| covered | flat | lagged | 1189 | -0.20% | -0.37% | 47% | +0.56% |
| covered | flat | ran | 822 | -1.57% | -1.64% | 39% | -0.81% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 82 | 31 | -0.21% | -3.35% | +3.14% |
| compounder | 158 | 139 | +0.69% | -1.55% | +2.24% |
| unknown | 755 | 583 | -0.24% | -1.45% | +1.21% |
| semi_cyclical | 154 | 51 | -1.10% | -0.68% | -0.42% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1395 | -2.87% | -3.40% | 38% | +0.00% |
| covered | flat | lagged | 814 | -1.12% | -1.53% | 44% | +1.75% |
| covered | flat | ran | 581 | -5.33% | -5.34% | 29% | -2.45% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 111 | 88 | +4.30% | -2.35% | +6.65% |
| unknown | 509 | 429 | -1.50% | -5.90% | +4.40% |
| semi_cyclical | 102 | 34 | -5.01% | -3.41% | -1.60% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $164.80 across 1316 calls.
