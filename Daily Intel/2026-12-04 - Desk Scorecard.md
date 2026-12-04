---
date: 2026-12-04
tags: [meta, daily-intel]
origin: divergence-desk
---

# Desk Scorecard — 2026-12-04

Realised forward residuals on every published action and shadow hold, against the same benchmark and beta the chair was shown. This is the only thing that can tell us whether the divergence signal works. A buy or a hold is right when the residual is positive, a sell or an avoid when it is negative; flat asserts no direction. Rows on consecutive runs overlap, so n counts name-days, not independent bets.

## 5-session horizon

| Side | n | Went the side's way | Share that rose | Mean forward residual |
|---|---|---|---|---|
| flat | 1345 | — | 52% | +0.26% |
| avoid | 242 | 62% | 38% | -1.66% |
| hold | 53 | 64% | 64% | +1.53% |
| buy | 18 | 28% | 28% | -3.18% |
| sell | 5 | 20% | 80% | +7.21% |

## 21-session horizon

| Side | n | Went the side's way | Share that rose | Mean forward residual |
|---|---|---|---|---|
| flat | 97 | — | 49% | +1.09% |
| avoid | 37 | 54% | 46% | -1.89% |
| buy | 8 | 38% | 38% | -4.32% |
| sell | 1 | 100% | 0% | -28.30% |

## 63-session horizon

| Side | n | Went the side's way | Share that rose | Mean forward residual |
|---|---|---|---|---|
| — | 0 | — | — | window has not elapsed |

## On-claim coverage

On-claim stories per name over the slow window. `min_stories` is the floor a formula buy and a shadow entry must clear, so this table decides whether the gate is reachable.

| Ticker | On-claim | Side | Kill | Total |
|---|---|---|---|---|
| 000660.KS | 528 | 557 | 0 | 1085 |
| AVGO | 400 | 205 | 0 | 605 |
| NVDA | 392 | 953 | 0 | 1345 |
| NBIS | 369 | 212 | 0 | 581 |
| CRWV | 249 | 177 | 1 | 427 |
| MRVL | 225 | 124 | 0 | 349 |
| MU | 201 | 300 | 0 | 501 |
| 285A.T | 193 | 135 | 0 | 328 |
| INTC | 164 | 152 | 0 | 316 |
| AMD | 148 | 170 | 0 | 318 |
| CRCL | 89 | 41 | 1 | 131 |
| LITE | 87 | 105 | 1 | 193 |
| BESI.AS | 86 | 39 | 0 | 125 |
| META | 68 | 113 | 0 | 181 |
| IREN | 62 | 114 | 0 | 176 |
| 6981.T | 61 | 23 | 0 | 84 |
| 2802.T | 60 | 37 | 0 | 97 |
| SPCX | 60 | 348 | 0 | 408 |
| TSM | 59 | 386 | 0 | 445 |
| CBRS | 57 | 49 | 0 | 106 |
| 2454.TW | 53 | 20 | 0 | 73 |
| NET | 53 | 32 | 0 | 85 |
| COHR | 51 | 88 | 0 | 139 |
| AIXA.DE | 46 | 15 | 0 | 61 |
| BE | 45 | 14 | 0 | 59 |
| AAOI | 43 | 37 | 0 | 80 |
| 6976.T | 39 | 27 | 0 | 66 |
| VRT | 37 | 119 | 0 | 156 |
| KLAC | 35 | 74 | 0 | 109 |
| 6857.T | 34 | 36 | 0 | 70 |
| LRCX | 34 | 125 | 0 | 159 |
| AEHR | 32 | 15 | 0 | 47 |
| AMAT | 31 | 187 | 0 | 218 |
| ONTO | 30 | 21 | 0 | 51 |
| SNDK | 29 | 284 | 0 | 313 |
| PANW | 28 | 43 | 0 | 71 |
| 3110.T | 27 | 16 | 0 | 43 |
| INTU | 26 | 15 | 3 | 44 |
| IQE.L | 24 | 30 | 0 | 54 |
| CAMT | 22 | 17 | 0 | 39 |

## Reachability

80 of 93 covered names clear `min_stories` = 1 on-claim stories. A gate no name can clear is a desk that never trades; a gate every name clears is not a gate. Median on-claim count is 17.

## Retrospective reading on the premise

Scored retroactively over the labelled news history: 4335 observations across 34 formation dates and 78 names. The claims, kill sets and regime labels are as of today applied to past news, so there is hindsight in the definition of on-claim, though none in the price — every residual and forward return uses only bars that existed on the formation date. The windows overlap heavily, so these are nowhere near independent observations. A smell test, not a Sharpe.

### 5 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 2353 | -0.44% | -0.66% | 45% | +0.00% |
| covered | flat | lagged | 1357 | +0.00% | -0.21% | 48% | +0.45% |
| covered | flat | ran | 996 | -1.05% | -1.34% | 41% | -0.61% |

Chase penalty by regime at 5 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| cyclical | 81 | 55 | +0.25% | -3.73% | +3.99% |
| semi_cyclical | 200 | 113 | +0.83% | -1.77% | +2.61% |
| compounder | 221 | 171 | +0.33% | -1.27% | +1.61% |
| unknown | 793 | 615 | -0.34% | -0.72% | +0.38% |
| binary | 62 | 42 | +0.18% | +0.35% | -0.17% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 21 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 1727 | -2.25% | -2.53% | 41% | +0.00% |
| covered | flat | lagged | 1021 | -0.62% | -0.81% | 47% | +1.63% |
| covered | flat | ran | 706 | -4.60% | -4.96% | 32% | -2.35% |

Chase penalty by regime at 21 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| compounder | 163 | 132 | +1.45% | -2.59% | +4.04% |
| unknown | 594 | 447 | -1.14% | -5.15% | +4.01% |
| semi_cyclical | 148 | 66 | +0.65% | -3.31% | +3.96% |
| cyclical | 61 | 41 | -5.25% | -8.63% | +3.38% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

### 63 sessions forward

| Coverage | On-claim news | Tape | n | Mean fwd residual | Median | Hit | vs baseline |
|---|---|---|---|---|---|---|---|
| ALL | — | — | 255 | -6.70% | -3.64% | 40% | +0.00% |
| covered | flat | lagged | 137 | -6.27% | -2.38% | 44% | +0.43% |
| covered | flat | ran | 118 | -7.19% | -5.10% | 36% | -0.49% |

Chase penalty by regime at 63 sessions, lagged minus ran:

| Regime | n lagged | n ran | Mean lagged | Mean ran | Spread |
|---|---|---|---|---|---|
| unknown | 89 | 74 | -7.72% | -7.24% | -0.48% |

The spread is what `pen_compounder` 0.5, `pen_semi_cyclical` 1.0 and `pen_cyclical` 2.0 assert a ratio for. If the ordering here disagrees with that ratio, the multipliers are wrong and not the other way round.

The cell the desk exists to trade is `covered / pos / lagged`: on-claim news positive and the month's residual negative. Compare it against `covered / pos / ran` (the chase it declines to buy) and `covered / neg / lagged` (the confirmation it declines to call a buy). If those three are indistinguishable, the premise is not there on this sample.

## Shadow-book positions, entry to exit

7 positions since the book opened, 2 closed. Residual is the stock against its benchmark from the entry date, on the beta stored that day; an open position is marked to the newest bar.

| Ticker | Entered | Exited | Sessions | Stock | Bench | Residual | Exit reason |
|---|---|---|---|---|---|---|---|
| 2802.T | 2026-11-16 | open | 11 | +7.6% | +1.6% | +6.5% |  |
| 285A.T | 2026-11-16 | 2026-12-04 | 11 | +22.5% | +1.6% | +19.4% | 2 bearish chair reads in a row |
| MRVL | 2026-11-16 | open | 12 | +11.1% | +1.6% | +8.8% |  |
| NBIS | 2026-11-16 | 2026-12-04 | 12 | +7.2% | +3.7% | +2.7% | 3 bearish chair reads in a row |
| NOW | 2026-11-16 | open | 12 | -11.7% | +3.3% | -16.6% |  |
| SNDK | 2026-11-16 | open | 12 | -0.0% | +1.6% | -3.0% |  |
| VICR | 2026-11-27 | open | 4 | +19.7% | +7.2% | -2.4% |  |

2 closed: 2 ahead of benchmark, mean residual +11.0%.
5 open, marked to the newest bar: 2 ahead of benchmark, mean residual -1.4%.

Entry is the first close on or after the decision date, so the session between the signal's last bar and that close is not in these figures.

## The chair's price-blind call

Pass one says, before it sees a price, what the residual should have done over the 21 sessions behind it. Against that trailing residual, over 337 memos: sign right on 197 of 277 directional calls; inside the stated band on 111 of 323. This measures whether the evidence explains the tape. It is not a forecast.

## Does the read predict

Forward residual by the price-blind read, one row per memo, from the first date it was published. This is the evidence for the read gate on the book.

| Horizon | Read | Memos | Mean residual after | Rose |
|---|---|---|---|---|
| 5 sessions | deteriorating | 49 | -2.82% | 15 of 49 |
| 5 sessions | improving | 78 | +0.37% | 46 of 78 |
| 5 sessions | mixed | 127 | +0.52% | 69 of 127 |
| 5 sessions | unchanged | 16 | -1.46% | 8 of 16 |
| 21 sessions | deteriorating | 12 | -11.23% | 1 of 12 |
| 21 sessions | improving | 13 | -1.60% | 6 of 13 |
| 21 sessions | mixed | 28 | +4.73% | 17 of 28 |
| 21 sessions | unchanged | 5 | -0.47% | 2 of 5 |



Model spend on the desk ledger, all time: $238.29 across 1844 calls. Calls to the local model carry no cost.
