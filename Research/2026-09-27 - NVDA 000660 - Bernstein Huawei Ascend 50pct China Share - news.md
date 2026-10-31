---
date: 2026-09-27
tags: [research, Compute, NVDA, 000660]
sector: Compute & AI Compute Accelerators
ticker: NVDA
propagated_to: [NVDA, 000660]
source: 'https://startupfortune.com/huaweis-ascend-chips-have-overtaken-nvidia-in-chinas-ai-market'
source_type: news
---

# Huawei's Ascend Chips Have Overtaken Nvidia in China's AI Market

## Thesis Delta

Consensus still treats US export controls as a **temporary China revenue haircut** for [[Theses/NVDA - Nvidia]] — with latent H200 optionality and a path back if licensing or tariffs reopen the channel — while pricing [[Theses/000660 - SK Hynix]] HBM share risk almost entirely as Samsung/Micron dual-source erosion on global Rubin attach. This Bernstein-via-StartupFortune read implies something sharper: **China's AI accelerator market has already flipped to a Huawei-captive stack** (~50% Ascend share vs Nvidia ~8%, from ~40%/40% a year earlier), funded by a 2026 production ramp to **1.6M Ascend dies** and a domestic memory substitute (**HiBL 1.0**, 128GB on the 950PR) that SemiAnalysis itself has flagged as the binding Huawei constraint. That is not "NVDA lost China sales"; it is **policy creating a permanent domestic champion with no incentive to return**, and a second-order HBM-share risk for SK Hynix if HiBL scales beyond a one-off Huawei stack.

## Summary

StartupFortune (Dave Barr, Sep 27, 2026) reports Bernstein Research estimates that Huawei's Ascend chips now hold roughly **half of China's AI accelerator market**, up from about **40% in 2025** (the lede also frames the year-ago baseline as "near zero" — both phrasings appear in the piece; treat the ~40%→~50% YoY step as the Bernstein comparison the body repeats). Over the same stretch Nvidia's China AI-accelerator share collapsed from roughly **40% to about 8%**. The article's policy frame is explicit: two years of tightening US export restrictions were meant to box in China's AI ambitions; instead they "cleared the floor for a domestic champion."

The production mechanism is the center of the piece. Huawei is targeting **1.6 million Ascend dies in 2026**, nearly triple the roughly **600,000** shipped the year before — a ramp Bernstein ties to SMIC capacity, not spare foundry slack. SMIC, Huawei's main fab partner after TSMC stopped serving Huawei under US pressure, is estimated to dedicate **15% to 20% of its advanced-node output** to Ascend alone, with fabs already running above **93% utilization**. That leaves little headroom for upside without new tools Washington will not sell. At the product center is the **Ascend 950PR**, launched earlier in 2026: **2 petaflops FP4**, **128GB proprietary HiBL 1.0** memory (not SK Hynix or Samsung HBM), and **2.0 TB/s** interconnect bandwidth. The later **Ascend 960PR** is due in **2027** with higher FP4 throughput and **2.2 TB/s** interconnect. The article stresses that the 950PR trails Nvidia's actual flagship silicon (H100/H200/B200) — and does not need to win that fight, because those parts are not normally available to Chinese buyers and Nvidia has said it has **not generated H200 revenue** there. Huawei only has to be good enough against what Chinese buyers can actually obtain.

Demand color in the piece is not "hedging" language. DeepSeek reportedly plans to deploy at least **160,000 Huawei Ascend 950DT** chips at a gigawatt-scale data-center campus in Inner Mongolia (Bloomberg reporting cited via TFTC). ByteDance has been reported committing **billions** toward **950PR** orders. The author argues those are roadmap-defining purchases around a chip that "didn't meaningfully exist in the market a year ago." Globally, the piece is careful: Nvidia still dominates everywhere export controls do not apply, and China was never going to be the majority of Nvidia revenue going forward — but China's AI-accelerator market was worth **billions of dollars a year** to Nvidia before restrictions tightened, and Bernstein's share math implies most of that has already changed hands. Nvidia's own disclosures (as summarized here) have acknowledged the China business shrinking sharply as licensing requirements and bans piled up since 2022. Closing line of the argument: Huawei did not win by beating Nvidia's best chip; it won by being the only chip left standing once Nvidia's best chip was taken off the table.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Huawei China AI-accelerator share (Bernstein) | **~50%** (up from ~**40%** in 2025; lede also says "near zero" a year ago) | [1×: StartupFortune citing Bernstein / AP] |
| Nvidia China AI-accelerator share (Bernstein) | **~8%** (from ~**40%**) | [1×: StartupFortune citing Bernstein] |
| Huawei Ascend die target 2026 | **1.6M** dies | [1×: Bernstein via StartupFortune] |
| Huawei Ascend dies prior year | ~**600,000** | [1×: Bernstein via StartupFortune] |
| SMIC advanced-node share to Ascend | **15–20%** of advanced-node output | [est. / 1×: StartupFortune citing Bernstein] |
| SMIC fab utilization | **>93%** | [1×: StartupFortune] |
| Ascend 950PR compute | **2 PFLOPS FP4** | [web: startupfortune.com] |
| Ascend 950PR memory | **128GB HiBL 1.0** (proprietary; not SK Hynix/Samsung HBM) | [web: startupfortune.com] |
| Ascend 950PR interconnect | **2.0 TB/s** | [web: startupfortune.com] |
| Ascend 960PR (2027) interconnect | **2.2 TB/s** (+ higher FP4 throughput) | [web: startupfortune.com] |
| 950PR workload aim | Prefill + recommendation | [web: startupfortune.com] |
| Nvidia China H200 revenue (company) | **None** generated (per article) | [1×: StartupFortune summarizing Nvidia] |
| Nvidia flagships vs China availability | H100 / H200 / B200 **not normally available** to Chinese buyers | [web: startupfortune.com] |
| DeepSeek Ascend commitment (reported) | ≥**160,000** Ascend **950DT** at GW-scale Inner Mongolia campus | [1×: Bloomberg via TFTC, via StartupFortune] |
| ByteDance Ascend orders (reported) | **Billions** toward **950PR** | [1×: StartupFortune ("has been reported")] |
| Binding Huawei scale constraint (third-party) | **HBM / memory supply**, not design or fab capacity (SemiAnalysis) | [1×: StartupFortune citing SemiAnalysis] |
| China AI-accelerator market to Nvidia (pre-tighten) | **Billions $/year** (qualitative; not a precise TAM) | [web: startupfortune.com] |
| Policy mechanism claimed | Export controls remove best foreign silicon → captive domestic market funds next gen | [web: startupfortune.com] |

Primary ticker for this note is [[Theses/NVDA - Nvidia]] (China DC compute exposure / share collapse). Secondary holding signal is [[Theses/000660 - SK Hynix]]: HiBL 1.0 as a commercialized domestic HBM substitute inside shipping Ascend silicon — relevant only if HiBL scales beyond Huawei captive attach; this article does not quantify SK Hynix China HBM $ at risk.

## Contradiction Check

**Supports / hardens** [[Theses/NVDA - Nvidia]] §Bear Case ("China export revenue never materializes… ~$50B addressable market increasingly likely permanently lost") and §Risks #5 (China export uncertainty + Ascend shipping at scale): Bernstein's ~40%→~8% Nvidia China AI-accelerator share and the 1.6M-die 2026 Ascend ramp are consistent with the thesis already treating China DC compute as structurally gone (Q3 FY27 guide with **no China DC compute**). Also feeds Outstanding Question on whether export controls are a resolved risk or evolving vulnerability — this source answers the "does a domestic alternative exist at commercial share?" half in the affirmative and shifts the open variable to **HiBL/HBM yield** and whether 950DT/960 close bandwidth gaps.

**Does not auto-fire a conviction cut on NVDA**: the article itself says Nvidia still dominates outside the controlled market and China was never majority revenue. This is confirmation of a China-local share transfer already largely priced in the thesis's China-zero framing, not a new global CUDA-moat falsifier.

**Challenges a soft consensus** that export controls merely defer Chinese demand until compliant Nvidia SKUs return: the piece's mechanism is captive-market path dependence — once DeepSeek (≥160k 950DT) and ByteDance (billions of 950PR) build roadmaps on Ascend, switching costs and political preference reinforce Huawei even if a licensed Nvidia part reappears.

**For [[Theses/000660 - SK Hynix]]**: touches Outstanding **Q3** (CXMT / Chinese HBM credibility) and the broader China-memory timing bear — not by claiming CXMT HBM, but by documenting **Huawei HiBL 1.0 already in commercial 950PR silicon** with SemiAnalysis naming HBM supply as Huawei's binding constraint. That is a **substitute-signal**, not a 2026 SK Hynix unit-share print: the article does not say Chinese buyers are dropping SK Hynix HBM for HiBL on non-Huawei accelerators, nor that SK Hynix China HBM revenue fell. Honest read: **second-order risk if HiBL yields allow the 1.6M-die plan**; no thesis kill-trigger (Samsung Rubin >35% allocation) is touched. Conviction/status: **unchanged** — flag for `/sync` Log/RR only.

No conviction-trigger auto-fire from this article alone: no NVDA China $ re-guide, no SK Hynix China HBM revenue line, and Bernstein share figures are single-path sell-side estimates filtered through a secondary web write-up (AP-cited), not an IR primary.

## Source Excerpts

> "Huawei's Ascend chips now hold about 50% of China's AI accelerator market, up from roughly 40% in 2025, according to Bernstein Research estimates reported by the Associated Press this month. Nvidia's share over the same stretch collapsed from roughly 40% to about 8%."

> "The company is targeting 1.6 million Ascend dies in 2026, according to Bernstein, nearly triple the roughly 600,000 it shipped the year before. … SMIC … is now dedicating an estimated 15% to 20% of its advanced-node output to Ascend chips alone. Its fabs are already running above 93% utilization…"

> "Huawei's chip delivers 2 petaflops of FP4 compute and pairs it with 128GB of proprietary HBM memory, called HiBL 1.0, rather than relying on standard HBM from SK Hynix or Samsung. … Semianalysis has flagged HBM supply as the real constraint on how fast Huawei can actually scale, not chip design or fab capacity."

> "The 950PR is the current 950-series part aimed at prefill and recommendation workloads, with 2 petaflops of FP4 performance, 128GB of HiBL 1.0 memory and 2.0TB/s of interconnect bandwidth. The later Ascend 960PR is due in 2027 with higher FP4 throughput and 2.2TB/s of interconnect bandwidth."

> "DeepSeek reportedly plans to deploy at least 160,000 Huawei Ascend 950DT chips at a gigawatt-scale data center campus in Inner Mongolia, according to Bloomberg reporting cited by TFTC. ByteDance has been reported committing billions toward 950PR orders as well."

> "Huawei didn't win this by being better than Nvidia's best chip. It won by being the only chip left standing once Nvidia's best chip was taken off the table."
