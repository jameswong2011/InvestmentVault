---
date: 2026-11-12
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-11-12

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works.

## 5-session horizon

| Side | n | Hit rate | Mean forward residual |
|---|---|---|---|
| flat | 170 | 52% | +0.43% |
| avoid | 49 | 37% | -2.17% |
| buy | 9 | 33% | -1.32% |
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
| 000660.KS | 592 | 313 | 0 | 905 |
| AVGO | 355 | 185 | 0 | 540 |
| NBIS | 285 | 164 | 0 | 449 |
| MRVL | 193 | 117 | 0 | 310 |
| INTC | 168 | 85 | 0 | 253 |
| CRWV | 161 | 146 | 0 | 307 |
| MU | 160 | 254 | 0 | 414 |
| AMD | 122 | 114 | 0 | 236 |
| 285A.T | 118 | 139 | 0 | 257 |
| NVDA | 105 | 939 | 0 | 1044 |
| CRCL | 86 | 38 | 1 | 125 |
| BESI.AS | 79 | 32 | 0 | 111 |
| LITE | 78 | 90 | 1 | 169 |
| META | 65 | 100 | 0 | 165 |
| TSM | 63 | 323 | 0 | 386 |
| SPCX | 59 | 278 | 0 | 337 |
| IREN | 57 | 106 | 0 | 163 |
| 6981.T | 53 | 19 | 0 | 72 |
| 2802.T | 46 | 32 | 0 | 78 |
| COHR | 45 | 71 | 0 | 116 |
| NET | 42 | 27 | 0 | 69 |
| CBRS | 41 | 10 | 0 | 51 |
| SNDK | 40 | 223 | 0 | 263 |
| AAOI | 39 | 26 | 0 | 65 |
| VRT | 38 | 109 | 0 | 147 |
| 6976.T | 37 | 19 | 0 | 56 |
| BE | 31 | 9 | 0 | 40 |
| IQE.L | 31 | 16 | 0 | 47 |
| 3110.T | 30 | 6 | 0 | 36 |
| ONTO | 30 | 16 | 0 | 46 |
| 6857.T | 29 | 31 | 0 | 60 |
| AMAT | 29 | 160 | 0 | 189 |
| KLAC | 28 | 73 | 0 | 101 |
| AIXA.DE | 27 | 23 | 0 | 50 |
| LRCX | 27 | 117 | 0 | 144 |
| 2454.TW | 26 | 21 | 0 | 47 |
| AEHR | 25 | 16 | 0 | 41 |
| CAMT | 22 | 14 | 0 | 36 |
| ASM.AS | 19 | 61 | 0 | 80 |
| PANW | 18 | 24 | 0 | 42 |

## Reachability

79 of 91 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 12.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 2965 observations across 26 formation dates and 76 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1780 | -0.75% | -1.05% | 42% | +0.00% |
| covered | flat | lagged | 1053 | -0.11% | -0.42% | 46% | +0.64% |
| covered | flat | ran | 727 | -1.68% | -1.82% | 37% | -0.93% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| binary | 93 | 34 | -0.30% | -4.98% | +4.68% |
| compounder | 138 | 123 | +0.85% | -1.40% | +2.25% |
| unknown | 591 | 493 | +0.02% | -1.32% | +1.33% |
| semi_cyclical | 175 | 55 | -0.87% | -1.60% | +0.73% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1185 | -3.00% | -3.46% | 37% | +0.00% |
| covered | flat | lagged | 686 | -1.18% | -1.84% | 43% | +1.82% |
| covered | flat | ran | 499 | -5.50% | -5.36% | 29% | -2.50% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 92 | 76 | +4.83% | -2.81% | +7.65% |
| unknown | 376 | 349 | -0.81% | -5.00% | +4.18% |
| semi_cyclical | 112 | 39 | -4.67% | -5.88% | +1.21% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.


Model spend this run: $133.67 across 1089 calls.
