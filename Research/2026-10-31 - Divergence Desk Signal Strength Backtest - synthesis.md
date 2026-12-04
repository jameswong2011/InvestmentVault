---
date: 2026-10-31
tags: [research, synthesis, divergence-desk, backtest, signal-strength, market-structure]
status: draft
sector: cross-book
ticker:
source: internal backtest over `.data/desk/desk.sqlite` (4,453 labelled score>=8 stories from Workflow 3, 2026-08-02 to 2026-10-31; FMP dividend-adjusted bars 2025-07-07 to 2026-10-30; 91 priceable Watchlist names) via `tools/divergence-desk/lib/evaluate.py`
source_type: synthesis
---

# Divergence Desk Signal Strength Backtest

## Thesis Delta

The Divergence Desk's published score has no measurable predictive power, and the reason is that a genuinely strong one-month reversal effect is being cancelled by a news term that is both mis-scaled and inverted. Cross-sectional information coefficient at the twenty-one session horizon: the reversal term `−R_21` scores **+0.159** and is positive on **thirteen of fourteen** formation dates, while `shadow_score` scores **−0.004**, the on-claim news impulse scores **−0.056**, and the on-claim story count scores **−0.053** and is positive on **one of fourteen** dates. The desk is therefore worse than its own price input, and the component the vault spent the most effort building is the one subtracting value. No conviction or status change on any ticker: this is a finding about our machinery, not about a company. The effective sample is two independent draws, so nothing here is established, and the one thing that does work sits in the horizon [[Generalist - Overview]] [G-2] says is the most competitive. Supersedes the figures in [[Build documents/Divergence Desk]] §11.10, which were contaminated by lookahead.

## Summary

We rebuilt the desk on 31 October and then tested whether the thing it computes predicts anything, which had never been asked of it. The first answer was encouraging and wrong: an early pass showed the target cell beating its base rate by 2.4 points, until we found that `score.impulse` clamped a negative story age to zero rather than excluding the story, so in a backtest every observation was being fed news dated *after* the formation date at full weight. Removing the lookahead takes the target cell from +2.39% against baseline to −0.44%, which is to say from a result to nothing, and it is worth recording that the contaminated number looked exactly as plausible as the clean one.

What survives the fix, and what does not, separates cleanly along the two axes the score combines. The price axis works: ranking names within each formation date by how far they have lagged their sector benchmark over the past month produces a mean cross-sectional rank correlation with the next month's residual of +0.159, a top-minus-bottom quintile spread of +5.79%, and the right sign on thirteen of fourteen dates. It is broad rather than concentrated, holding in every cohort large enough to measure (semiconductors +0.169, software +0.301, communications +0.299, compounders +0.214, semi-cyclicals +0.087, active names +0.132, drafts +0.220), and it strengthens with horizon, from +0.084 at five sessions to +0.159 at twenty-one, which is the signature of a one-month effect rather than a one-week one.

The fundamental axis does not work, and it is not merely uninformative. Inside every tape tercile, positive on-claim news predicts a *lower* forward residual than negative on-claim news, by 3.5 points among names that have lagged and 4.8 points among names that have run. The best cell in the entire table is a name that has lagged its benchmark and has **no** on-claim news at all, at +1.96%; the cell the desk is built to buy, lagged with positive on-claim news, is −1.84%. The story count behaves the same way and more consistently than any other variable we tested, with a quintile spread of −6.34% that has the wrong sign on thirteen of fourteen dates, which makes `min_stories = 8` a filter that selects systematically toward the names that did worse.

The two findings interact through a scaling defect, and that is what reduces the composite to zero rather than merely weakening it. `F_slow_on_claim` is an unnormalised sum over on-claim stories, so it grows with coverage: its median absolute value is 2.0 against a median lag-and-chase reward of 0.54, a four-to-one dominance at the median that runs to a hundred-to-one in the tail, where Broadcom carries a shadow score of 193.7 against an entry threshold of 1.5. A term with negative predictive value outweighing a term with positive predictive value by four to one produces a composite indistinguishable from noise, which is precisely what `shadow_score` is: IC −0.004, quintile spread −1.78%, right sign on four of fourteen dates, and a monotonically *worse* top quintile. Normalising the news term per story moves its IC from −0.056 to +0.018 and makes it positive on nine of fourteen dates, so the scaling is not cosmetic, it inverts the sign of the contribution; but the normalised version's quintile spread is still −2.06% and non-monotonic, so normalising rescues the term from being actively harmful without making it useful.

The most likely reading of the news result is not that fundamentals are contrarian. It is that 'on-claim news volume' in this corpus is a disguised crowding factor. Workflow 3's admission rule is ticker-matched and standing-question-matched, so the names that generate the most on-claim stories are the names already most discussed, which over this particular window were the crowded AI-infrastructure trades that gave back the most. That the story count is the single most reliably wrong variable we measured, more consistent in its wrongness than the reversal term is in its rightness, points the same way. One regime cannot separate 'our news signal is inverted' from 'our news signal is a crowding proxy and crowding underperformed this quarter', and the distinction decides whether the term should be repaired or deleted.

## Evidence

### Method

One observation is a (formation date, name) pair. Every signal uses only bars and stories dated on or before the formation date; every forward return starts there. Formation dates are spaced two sessions apart across the usable window, and all statistics are computed **within** a date before being averaged across dates, because a pooled mean over a universe where roughly half the names are the same AI-capex trade mostly measures what that trade did, while a within-date rank correlation measures whether the signal ordered the names correctly, which is the only part a book can monetise. Forward residuals use the same benchmark and shrunk beta the chair is shown. Code: `tools/divergence-desk/lib/evaluate.py`, panel of 2,002 rows over 91 names and 22 formation dates.

### Signal strength, cross-sectional information coefficient

Spearman rank correlation between the signal and the forward residual, computed within each formation date. `t(opt)` is deliberately labelled optimistic: it assumes the per-date ICs are independent when consecutive dates share nineteen of twenty-one days of outcome.

| Signal | h | mean IC | sd IC | t(opt) | IC > 0 |
|---|---|---|---|---|---|
| `−R_21` (one-month reversal) | 21 | **+0.159** | 0.104 | 5.74 | **93%** |
| `−R_5` | 21 | +0.054 | 0.151 | 1.34 | 50% |
| `F_slow_on` per story | 21 | +0.018 | 0.122 | 0.55 | 64% |
| `F_fast_on` | 21 | +0.004 | 0.122 | 0.12 | 50% |
| `−R_126` (six-month) | 21 | −0.004 | 0.157 | −0.10 | 50% |
| **`shadow_score` (published)** | 21 | **−0.004** | 0.124 | −0.11 | 43% |
| `formula_strength` | 21 | −0.041 | 0.163 | −0.93 | 36% |
| `n_on` (story count) | 21 | −0.053 | 0.168 | −1.18 | 36% |
| `F_slow_on` (news impulse) | 21 | **−0.056** | 0.158 | −1.32 | 36% |
| `−R_21` | 5 | +0.084 | 0.172 | 2.29 | 59% |
| `shadow_score` | 5 | +0.003 | 0.153 | 0.09 | 55% |

The six-month residual is worth nothing (IC −0.004), which matters because `str_r126` assigns it ten strength points and `w_chase_6` and `w_lag_6` give it a third of the price weight in `shadow_score`.

### Quintile forward residual, 21 sessions, ranked within date

| Signal | Q1 | Q2 | Q3 | Q4 | Q5 | Q5 − Q1 | right sign on |
|---|---|---|---|---|---|---|---|
| `−R_21` | −6.39% | −3.69% | −1.75% | +0.46% | −0.69% | **+5.79%** | 86% of dates |
| `shadow_score` | −2.41% | −1.40% | −1.39% | −2.86% | −4.19% | **−1.78%** | 29% |
| `F_slow_on` per story | +1.23% | −2.92% | −7.01% | −2.85% | −0.83% | −2.06% | 36% |
| `F_slow_on` | +1.23% | −2.91% | −3.35% | −3.60% | −3.77% | −4.99% | 36% |
| `n_on` | +0.82% | −4.41% | −1.99% | −1.27% | −5.52% | **−6.34%** | **7%** |

`−R_21` is close to monotonic, with only Q4 and Q5 out of order. `shadow_score` is monotonically backwards across its top three quintiles.

### The news term inside each tape tercile

| Tape tercile | News sign | n | Mean forward residual | Hit |
|---|---|---|---|---|
| lagged | flat | 146 | **+1.96%** | 47% |
| lagged | negative | 73 | +1.69% | 44% |
| lagged | positive | 210 | −1.84% | 41% |
| mid | negative | 40 | −0.83% | 42% |
| mid | positive | 229 | −1.47% | 41% |
| mid | flat | 149 | −1.97% | 34% |
| ran | negative | 43 | −1.44% | 47% |
| ran | positive | 263 | −6.18% | 27% |
| ran | flat | 112 | −6.85% | 29% |

Positive news contributes −3.53 points inside the lagged tercile, −0.64 in the middle and −4.75 among the names that ran. The desk's target cell is the third row; the best cell is the first.

### Scale, and why the composite nets to nothing

| Quantity | Median | Tail |
|---|---|---|
| \|`F_slow_on`\| | 2.0 | 193.4 (AVGO) |
| \|lag and chase reward\| | 0.54 | ~3 |
| ratio | **4×** | ~60× |

`enter_score` is 1.5 and `f_slow_min` is 2.0. Both were calibrated when five stories were labelled; against 4,453 they are cleared by 55 of 91 names on a single run.

### Where the reversal term holds

| Cut | Group | n | `−R_21` IC |
|---|---|---|---|
| benchmark | SMH | 598 | +0.169 |
| benchmark | IGV | 112 | +0.301 |
| benchmark | XLC | 112 | +0.299 |
| regime | compounder | 348 | +0.214 |
| regime | unknown | 526 | +0.109 |
| regime | semi_cyclical | 251 | +0.087 |
| status | draft | 428 | +0.220 |
| status | active | 545 | +0.132 |
| status | monitoring | 292 | +0.120 |

Positive in every measurable cohort, which is the strongest thing in this report. It also replicates the regime result from the first pass: reversal is **strongest in compounders** and weakest in semi-cyclicals, the reverse of what `pen_compounder = 0.5` and `pen_cyclical = 2.0` assert.

### Analytical weight, stated plainly

| Constraint | Value |
|---|---|
| Formation dates, h = 21 | 14 |
| **Non-overlapping formation dates, h = 21** | **2** (2026-08-24, 2026-09-24) |
| Formation dates, h = 63 | 0; the window has not elapsed, so the horizon the shadow book is held over is untested |
| Overlap inflation on t-stats | roughly √(21/2) ≈ 3.2×, so t = 4.58 reads nearer 1.4 |
| Regimes covered | one: formation August to September 2026, outcomes into October and November, a semiconductor drawdown |
| Universe | today's Watchlist, so names dropped before today are absent |
| Claim definitions | as of today, applied to past news: hindsight in what counted as on-claim, none in the price |
| Chair evaluability | nil. 91 chair memos exist, all dated 31 October, so the model layer cannot be tested at all |

On the two non-overlapping draws, `−R_21` scores +0.240 on both and `shadow_score` −0.023. Two draws agreeing is not evidence; it is the absence of a contradiction.

## Framework / Mental Model

The result is a clean instance of [G-10]'s discipline turned on our own machinery rather than on a company. The desk was built from an inside-view narrative, that a gap between fundamentals and price is an opportunity, and the narrative was coherent enough that nobody asked the reference-class question until the table existed. Running the outside view adversarially produces the uncomfortable version: of the two things the desk combines, the one with a large literature behind it (short-horizon cross-sectional reversal) works, and the one that is our own idea does not.

[G-2] then sharpens rather than softens the problem. The surviving effect is a one-month cross-sectional reversal, which is the single most strip-mined anomaly in equity markets and sits squarely in the one-to-six month window the note calls the most competitive regime. We should expect to be paid least for the part that works and should not conclude that the part that does not work is therefore the edge.

[G-3]'s mean-reversion-versus-trend question gets a measured answer that contradicts the code twice over: reversal is strongest among compounders (IC +0.214) and weakest among semi-cyclicals (+0.087), while `shadow_score` discounts the chase penalty most for compounders. Held as a hypothesis, not a verdict: one drawdown quarter is exactly the regime in which quality names that lagged snap back hardest, and the opposite regime would plausibly invert it.

The crowding reading of the news result connects to the sensory-layer critique already recorded in [[Research/2026-09-11 - LLM vs Vault Divergence Battery - synthesis]]: Workflow 3's admission rule is salience-matched, so story volume measures attention rather than information, and the vault's stated edge is the optically insignificant datapoint that such a rule discards by construction. If `n_on` is a crowding proxy, the desk has accidentally built a consensus-exposure factor and given it a positive weight.

## Contradiction Check

Supports the §8.1 limitation already written into [[Build documents/Divergence Desk]] that most of the signal is the tape rather than the news, and strengthens it from 'three times' to 'all of it'. Supports [G-2] and the LLM-proliferation finding that news-driven drift has decayed: Lu, Vulicevic and Xu's 46 to 61 per cent reduction in next-day post-news drift is consistent with a news impulse that prices out before a twenty-one session horizon, though our result is stronger than decay and would need a crowding explanation to account for the negative sign.

Contradicts the premise of the desk as named. A system built to buy fundamentals-versus-price divergence measures a fundamentals term with negative predictive value, and its best-performing cell is a lagged name with no fundamental news at all.

Contradicts the regime penalties in `shadow_score` and the `min_stories` floor, both twice and from independent tests.

Does not contradict any ticker thesis, and should not be read as doing so. A negative IC on the aggregate news impulse across 91 names says nothing about whether a specific claim on a specific company is right; it says our method of turning a news corpus into a number does not rank names usefully.

The result that would overturn this report is a second regime. Everything here rests on two independent draws from one drawdown quarter, and the honest prior is that a reversal IC of +0.159 is too large to persist and a news IC of −0.056 is too strange to be structural. The falsifier to watch is the live `outcome` table: if `−R_21` keeps a positive IC through a quarter in which semiconductors rise, the reversal result is real; if the news term's IC crosses zero as crowding unwinds, the crowding explanation is right and the term is repairable rather than wrong.

## Source Excerpts

None. All figures computed from the desk database; no external source was read for this note.

## Log

- 2026-10-31: Created. Backtest of the rebuilt Divergence Desk after the lookahead fix in `score.impulse`. Published score has IC −0.004; the reversal component carries IC +0.159 and the news component −0.056. No conviction or status change on any ticker.
