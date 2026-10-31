---
date: 2026-09-11
tags: [research, semiconductors, AI, NVDA, AVGO, MRVL, NBIS, CRWV]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://bepresearch.substack.com/p/free-isnt-cheap-enough'
source_type: deep-dive
propagated_to: [NVDA, AVGO, MRVL, NBIS, CRWV, AMD]
---

# 2026-09-11 - NVDA AVGO MRVL - BEP Free Isn't Cheap Enough TPU vs NVL72

## Thesis Delta

Consensus (post [[Research/2026-09-08 - NVDA AVGO - SemiAnalysis InferenceX TPU Ironwood vs Blackwell - deep-dive]]) prices SemiAnalysis's 7 Sep InferenceX headline — Ironwood TPU "up to ~50% better" performance per dollar vs Blackwell, software externalization via TorchTPU — as the first independent print that TPU sell-through can undercut NVIDIA on the buyer metric that matters (tokens per dollar), compressing [[Theses/NVDA - Nvidia]]'s CUDA/system-moat half and lifting the external-TPU path for [[Theses/AVGO - Broadcom]] / [[Theses/MRVL - Marvell Technology]] custom programs. This source implies the opposite on the *same* dashboard: best-vs-best (GB300 NVL72 as NVIDIA ships it vs TPU7x as previewed) delivers **9.7–11.9× tokens per dollar** for the NVIDIA rack at interactive speeds, and even Google's internal $1.03 chip-hour only moves the gap to ~8.2× — so the "Nvidia tax" / cheap-chip share-loss leg of the bear loses its measured data on this chart, while custom-accelerator *share* of the open inference market (not the build fees AVGO/MRVL collect through 2027–28) is what an 8–12× squeeze questions. Touches NVDA §Outstanding Questions (ASIC durability / InferenceX apples-to-apples) and the Cheap Chip Trap cost leg; does **not** close the volume leg (where Claude/Gemini tokens actually run).

## Summary

BEP Research (11 Sep 2026) re-reads SemiAnalysis's own InferenceX dashboard against SemiAnalysis's own 7 Sep headline "TPU is King on Performance per Dollar." The article under scrutiny is SemiAnalysis's "TPU Inference Externalization Full Steam Ahead," which compares Ironwood (dashboard label TPU7x) to a single eight-chip NVIDIA box running FP8, single-token prediction, aggregated prefill+decode, and labels the full 72-chip GB300 NVL72 rack "apples to bananas." BEP's charge is methodological, not conspiratorial: the dashboard that contradicts the headline sits one click away, uses SemiAnalysis's cost model and methodology, and in the default Optimal-Only table sorts the rack's curve to the top. The buyer metric BEP insists on is tokens per dollar at the interactivity the user sees, with each machine configured the way its maker recommends — not chip-hour sticker after four NVIDIA product features have been switched off.

Four configuration switches, all on the NVIDIA side of the "apples-to-apples" chart, are visible in SemiAnalysis's own text and dashboard labels. The test runs FP8 instead of NVFP4 (Blackwell's native four-bit format; SemiAnalysis notes Ironwood cannot run four-bit natively and the next TPU will). It turns off multi-token prediction (MTP / speculative decoding). It uses an eight-chip box instead of the 72-chip NVL72 rack NVIDIA sells as one computer. It serves aggregated rather than disaggregated (prefill and decode on separate chip pools). On the same dashboard at 100 tokens/sec/user, BEP cites approximate multipliers: MTP alone ~2.3× on the rack; single-box aggregated → rack disaggregated ~2.7× (same format, same engine); TensorRT-LLM vs SGLang on the same rack/split ~3×; FP4 over FP8 on the same box ~1.9×. Ratios do not multiply cleanly across differently dated curves, but together they are where the 8–12× inversion comes from. BEP names this the **Peeled Apple**: an apples-to-apples comparison that only looks even after one side's product has been stripped.

Scope limits on the SemiAnalysis print are listed explicitly and matter for how hard the rebuttal travels. One model: Qwen3.5 397B (Feb release; Artificial Analysis intelligence score 19 / rank 52 of 113 as of the piece), not Qwen3.8 Flash Next (Aug 26, score 40 / rank 5), nor DeepSeek V4 Pro (1.6T) or Kimi K3 (2.8T) already present on the dashboard for NVIDIA chips. One of three workloads: 8K in / 1K out. Zero AgentX multi-step results for TPU ("later in the year"). Zero TPU accuracy submissions on a page that held 2,746 accuracy results as of 11 Sep. TPU7x curve captioned as "official preview and may change"; GB300 NVL72 points link to public GitHub runs with no preview label.

Best-vs-best on SemiAnalysis's cost model: TPU chip-hour $1.21 vs $2.31 for GB300 NVL72 ($1.03 Google internal). At 100 tok/s/user, NVL72 delivers 9.7× tokens per dollar (8.2× at Google's internal cost); ~6× at 50 tok/s; ~11.9× at 130 tok/s (the TPU curve's top). Same money buys ~4.3× speed (~430 vs 100 tok/s/user). TPU curve ends ~130 tok/s/user; rack runs to ~600. Tokens-written-only ratios barely move (9.6× / 11.9×). Modeled tokens/watt using SA power assumptions (2.12 kW GB300, 1.207 kW TPU7x) is ~10.5× / ~13× — a model, not a measurement. Jensen's "even when the competitor's chips are free, it's not cheap enough" (Stanford, Mar 2024) is stress-tested: halve the entire TPU chip-hour and the gap is still ~4×; quarter it and still ~2×.

Even inside SemiAnalysis's framing, the dashboard moved the day after the article. Article B200 at the headline operating point: 8,903 tok/s/chip and $0.222 / MTok at 100 tok/s/user, TPU "~19% lower cost than B200." Sep 8 dashboard run of the same B200 setup on newer open-source software: 10,389 tok/s/chip and $0.149 / MTok. On that run, FP8-vs-FP8 single B200 box beats TPU by 24–44% across 50–130 tok/s/user; TPU leads only under ~24 tok/s/user (29% on SA cost model, 51% on Google's). B300 comparison curve dates from 21 May. TTFT at the article's headline point favors B200/B300 (TPU median 3.6s / avg 5.4s vs B200 1.7/3.0 and B300 0.8/2.4); at the TPU's own 48–132 tok/s points, TPU first-token ~0.3s while the rack's cheapest points wait 1–3s because they serve hundreds-to-thousands concurrent users — a different buyer chart. One cut the other way: NVIDIA rack in FP8 without MTP (curve dated 13 Jul) trails TPU 10–30% at 75–130 tok/s/user — the "apples to bananas" print SemiAnalysis did make (~30% perf/$ mid-curve for GB300 vs TPUv7 agg, expecting TPU software to close in months). That July curve sits below a single B200 box on the Sep 8 run. SemiAnalysis's asserted FP4 quality loss vs FP8 is not shown on its own GSM8K accuracy page (B300 0.9685 vs 0.9700; B200 0.9682 vs 0.9694) — an easy test BEP would not hang a precision verdict on, but the claim is asserted and the same-site measurement does not show it.

Three risk legs BEP keeps open. (1) Software snapshot, not silicon verdict: TPU preview lacks public disagg and MTP; gate — if Google's best public TPU7x with both features comes within 2× of GB300 NVL72's best at 100 tok/s/user by end-Mar 2027 on the Qwen3.5 chart, the 12× was maturity. (2) One model, one workload: require a TPU7x accuracy-eval submission *and* an AgentX TPU result, or the preview stays a preview. (3) Volume / token-efficiency bear from the Cheap Chip Trap and NeoCloud Hypothesis: models that do the same work with far fewer tokens shrink the value of a tokens/$ gap; Claude/Gemini mostly on TPU/Trainium is untouched by this chart. Only (3) changes the *direction* of the call; (1)–(2) change the slope.

Strategic "so what": Ironwood is the first TPU generation Google sells/rents for *others'* inference; Blackstone JV equity backdrop (~$5B) makes the external buyer a stranger with a spreadsheet who can read the dashboard. VentureBeat's "Google doesn't pay the Nvidia margin" shows up as a cheaper chip-hour; the margin the buyer pays is per token, and on this chart the tax runs the other way. Jensen at Goldman's Communacopia: general-purpose compute's fungibility / rentability / investability — GPU as asset-backed collateral — is the financeability half; public tokens/$ data is the other half. Neoclouds in the Live Portfolio ([[Theses/NBIS - Nebius Group]], [[Theses/CRWV - CoreWeave]]) live inside that fungibility story. TPU 8i claim of ~80% better perf/$ than Ironwood does not close 8–12×; published 8i 10.1 PF FP4/chip vs Ironwood 4.6 at FP8 (~2×+ per gen) vs Vera Rubin rack ~3.3× GB300 NVL72 on FP4. For NVDA (BEP long since 2016), the Nvidia-tax leg loses its data on this point; share-loss needs a new number; feeds the sixth gate in "The Only Company That Can Afford Free" (open inference mix over two quarters, not one chart). For Google (no position), dual-fleet (Vera Rubin A5X next to TPU) looks like the right hedge. For Broadcom and Marvell (no position), build-through-2027/28 fees are not the question — *how much accelerator share those chips end up with* is what 8–12× squeezes. Fix is not a better rebuttal; it is a second independent number set. SemiAnalysis remains the reference.

## Framework / Mental Model

**1. Peeled Apple.** An "apples-to-apples" benchmark that only equalizes after one vendor's shipped product definition has been stripped (here: rack → 8-chip box; NVFP4 → FP8; disaggregated → aggregated; MTP on → off). The label "apples to bananas" for rack-vs-TPU hides that the buyer does not get a bananas column — the buyer pays for tokens at required interactivity on whatever each vendor ships. Fair = each side at its recommended best, same model, same speed target, same accuracy test. Diagnostic use: when a headline perf/$ lead requires four product features off on one side, re-run Optimal-Only / best-vs-best before updating share or tax narratives.

**2. LM-79 / tokens-as-lumens (buyer metric).** From BEP's lighting-company background (2005–2019): LM-79 tests the fixture as sold (LEDs + driver + optics), reporting lumens per watt at the wall — not the LED chip datasheet. Mapping: chip-hour = fixture sticker price; token = lumen; interactivity (tok/s/user) = required light level; serving fleet = layout tuned to that level. Buyers should compare tokens per dollar at target interactivity with each machine as shipped — the number the bill is computed on — not chip-hour after configuration peel. Same frame BEP used on AMD in July: move the wattage and you move the ratio; publish the number you can defend. Complements the Cheap Chip Trap ("the trap is not the chip price; it is the gigawatt that has to feed the chip for the next five years") with a first mark against a delivered TPU curve on a public dashboard.

## Evidence

### Headline inversion (best-vs-best on SemiAnalysis dashboard / cost model)

| Metric | Figure | Provenance |
|---|---|---|
| SA headline (7 Sep) | Ironwood up to ~50% better perf/$ vs Blackwell (peeled config) | [1×: BEP citing SemiAnalysis] |
| Tokens/$ @ 100 tok/s/user (NVL72 vs TPU7x) | **9.7×** NVL72 | [1×: BEP / InferenceX] |
| Same @ Google internal TCO ($1.03/hr) | **~8.2×** | [1×: BEP / InferenceX] |
| Tokens/$ @ 50 tok/s/user | **~6×** | [1×: BEP / InferenceX] |
| Tokens/$ @ 130 tok/s/user (TPU curve top) | **~11.9×** | [1×: BEP / InferenceX] |
| Speed at TPU's tokens/$ (@100) | NVL72 ~**430** tok/s/user (~**4.3×** faster) | [1×: BEP / InferenceX] |
| Interactivity curve ends | TPU7x ~**130** tok/s/user; NVL72 ~**600** | [1×: BEP / InferenceX] |
| Written-tokens-only @ 100 / 130 | **9.6×** / **11.9×** | [1×: BEP / InferenceX] |
| Chip-hour (SA model) | TPU **$1.21** vs NVL72 **$2.31** (Google internal **$1.03**) | [1×: BEP / SA cost model] |
| Modeled tokens/watt @ 100 / 130 | ~**10.5×** / ~**13×** (2.12 kW vs 1.207 kW assumptions) | [1×: BEP est. on SA power] |
| Free-chip stress | Halve TPU chip-hour → still ~**4×**; quarter → still ~**2×** | [1×: BEP] |

### Four peel switches (NVIDIA side) @ ~100 tok/s/user

| Switch | Approx multiplier on dashboard | Provenance |
|---|---|---|
| MTP on vs off (rack) | ~**2.3×** | [1×: BEP / InferenceX] |
| 8-chip agg → NVL72 disagg (same format/engine) | ~**2.7×** | [1×: BEP / InferenceX] |
| TensorRT-LLM vs SGLang (same rack/split) | ~**3×** | [1×: BEP / InferenceX] |
| FP4 vs FP8 (same box) | ~**1.9×** | [1×: BEP / InferenceX] |

Ratios from differently dated curves; do not multiply cleanly. [1×: BEP]

### Scope limits on the SA print

| Limit | Detail | Provenance |
|---|---|---|
| Model | Qwen3.5 397B only; AA score **19** / rank **52**/113; Qwen3.8 Flash Next score **40** / rank **5** not run | [1×: BEP citing Artificial Analysis] |
| Skipped models on NV dashboard | DeepSeek V4 Pro **1.6T**; Kimi K3 **2.8T** | [1×: BEP] |
| Workload | 8K in / 1K out only (of three) | [1×: BEP] |
| AgentX TPU | Not yet ("later in the year") | [1×: BEP citing SA] |
| TPU accuracy evals | **0** of **2,746** on page as of 11 Sep | [1×: BEP] |
| Curve status | TPU7x = official preview; NVL72 = published + GitHub-linked | [1×: BEP / InferenceX] |

### Dashboard moved the next day (inside SA framing)

| Item | Article / old | Sep 8+ dashboard | Provenance |
|---|---|---|---|
| B200 tok/s/chip (headline OP) | **8,903** | **10,389** (~**+17%**) | [1×: BEP / InferenceX] |
| B200 $/MTok @ 100 tok/s/user | **$0.222** | **$0.149** | [1×: BEP / InferenceX] |
| Article TPU vs B200 | TPU ~**19%** lower cost | — | [1×: BEP citing SA] |
| FP8 box vs TPU @ 50–130 tok/s/user | — | B200 box **+24–44%** | [1×: BEP / InferenceX] |
| TPU lead region | Headline OP | Only **<~24** tok/s/user (**29%** SA / **51%** Google) | [1×: BEP] |
| B300 curve date in comparison | — | **21 May** (matches article) | [1×: BEP] |
| TTFT @ article headline OP | TPU med **3.6s** / avg **5.4s** | B200 **1.7/3.0**; B300 **0.8/2.4** | [1×: BEP citing SA] |
| TTFT @ TPU's 48–132 tok/s points | TPU ~**0.3s** | Rack cheapest **1–3s** (high concurrency) | [1×: BEP] |
| Jul 13 NVL72 FP8 no-MTP vs TPU @ 75–130 | — | Trails **10–30%** (SA mid-curve ~**30%** GB300 vs TPUv7 agg) | [1×: BEP citing SA] |
| GSM8K FP4 vs FP8 (SA accuracy page) | Asserted quality loss | B300 **0.9685** vs **0.9700**; B200 **0.9682** vs **0.9694** | [1×: BEP / InferenceX eval] |

### Forward gates / roadmap (as stated by BEP)

| Gate / claim | Threshold or figure | Provenance |
|---|---|---|
| Software-maturity gate | Best public TPU7x + disagg + MTP within **2×** of best NVL72 @ 100 tok/s/user by **end-Mar 2027** on Qwen3.5 chart → regrade 12× as snapshot | [1×: BEP] |
| Preview-validity gate | TPU7x accuracy-eval submission **and** AgentX TPU result on public dashboard | [1×: BEP] |
| TPU 8i vs Ironwood (Google claim) | ~**80%** better perf/$ | [1×: BEP citing Google] |
| TPU 8i vs Ironwood FLOPs | **10.1** PF FP4/chip vs Ironwood **4.6** at FP8 (~**2×+**/gen) | [1×: BEP citing Google] |
| Vera Rubin rack vs GB300 NVL72 | ~**3.3×** on FP4 (NVIDIA published rack figure) | [1×: BEP citing NVIDIA] |
| Blackstone / Google TPU JV equity | ~**$5B** (WSJ-reported; BEP May coverage) | [1×: BEP] |
| NVDA financing platforms (Aug context) | **$500B** with six firms (compute-as-collateral backdrop) | [1×: BEP] |

### Portfolio / thesis map (no conviction change)

| Name | Live book? | Why this note hits |
|---|---|---|
| [[Theses/NVDA - Nvidia]] | Yes (Medium 3.5–10%) | Tokens/$ inversion; Nvidia-tax / share-loss data point; Outstanding Q on ASIC InferenceX |
| [[Theses/AVGO - Broadcom]] | Thesis only | Custom build fees intact; *share* of accelerator market squeezed by measured 8–12× |
| [[Theses/MRVL - Marvell Technology]] | Yes (Low <3.5%) | Same share question on custom programs through 2027–28 |
| [[Theses/NBIS - Nebius Group]] | Yes (Full 25%+) | GPU fungibility / rentability / collateral narrative vs less-portable TPU |
| [[Theses/CRWV - CoreWeave]] | Thesis only | Same financeability / re-rent half of Jensen Communacopia frame |
| [[Theses/AMD - Advanced Micro Devices]] | Thesis only | Merchant alternative still graded on rack-as-shipped, not peeled chip-hour |

## Contradiction Check

**Supports** [[Theses/NVDA - Nvidia]] §Key Non-consensus Insights on general-purpose / system-as-product (rack + format + serving software are the product, not the chip datasheet) and §Outstanding Questions' demand for a true apples-to-apples InferenceX print: this is that print *from SemiAnalysis's own dashboard*, and it inverts the 7 Sep headline that [[Research/2026-09-08 - NVDA AVGO - SemiAnalysis InferenceX TPU Ironwood vs Blackwell - deep-dive]] propagated as a CUDA-moat stress. Cheap Chip Trap **cost** leg now has a delivered TPU curve mark in NVIDIA's favor on tokens/$; the **volume** leg (where Anthropic/Google tokens run; token-efficiency shrinking work) is explicitly untouched — honest non-falsification. Financeability / fungibility half supports why Live Portfolio neocloud exposure ([[Theses/NBIS - Nebius Group]], [[Theses/CRWV - CoreWeave]]) is collateralized on CUDA-portable iron rather than single-customer ASICs.

**Challenges** the Sep 8 research note's working consensus that "perf/$ and system co-design already beat Blackwell on much of the Pareto for external buyers" when the Pareto is read off the peeled eight-chip FP8 aggregated chart — that consensus must now carry the best-vs-best 8–12× inversion as co-equal dashboard evidence, not a footnote. Soft challenge to [[Theses/AVGO - Broadcom]] / [[Theses/MRVL - Marvell Technology]] custom-silicon *share* narratives (not build-fee revenues through 2027–28): BEP's own framing is that programs get built either way; the open question is how much of the accelerator market those chips capture if external buyers read this chart. Does **not** challenge Anthropic >1M TPU commitment or TorchTPU externalization as volume/software facts from the Sep 8 note — only the economic ranking once NVIDIA is allowed its shipped stack.

**Low-signal if** treated as a permanent silicon verdict: BEP's own gates (disagg+MTP within 2× by Mar 2027; accuracy + AgentX submissions) are the falsifiers, and a second independent benchmark set is the stated fix. No conviction or status change implied; flag for `/sync` as a measured counterweight to the Sep 8 TPU externalization stress print.

## Source Excerpts

> "The discount is on the chip. The bill is per token."

> "We are calling this the Peeled Apple: an apples-to-apples comparison that only comes out even after one apple has been peeled."

> "Google's own $1.03 an hour only moves the ratio from 9.7x to 8.2x. Halve the TPU's entire chip-hour, silicon and power and building together, and the gap is still 4x. Quarter it and the gap is still 2x. No chip price on this chart closes it."

> "Our gate: on InferenceX's Qwen3.5 chart, if Google's best public TPU7x setup, with both features on, comes within 2x of GB300 NVL72's best at 100 tokens per second per user by the end of March 2027, the 12x was a software-maturity snapshot and the Peeled Apple was a snapshot too."

> "For Broadcom and Marvell, no position, the custom-chip programs they are paid to build through 2027 and 2028 are not the question; how much of the accelerator market those chips end up with is what a measured 8 to 12x squeezes."

> "Either way SemiAnalysis stays the reference. One shop runs these numbers, so its assumptions become the market's assumptions, holes and all. The fix is not a better rebuttal. It is a second, independent set of numbers."
