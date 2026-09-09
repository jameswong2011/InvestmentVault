---
date: 2026-08-30
tags: [research, synthesis, ai-compute, token-economics, neoclouds, NBIS, NVDA]
status: active
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
tickers: [NBIS, NVDA, AVGO, 000660, TSM]
source: vault synthesis — session 2026-08-30, from critique of [[Website/2026-08-26 - AI Compute - The Token Factory and the Demand Hurdle]]; figures from Epoch AI, Anthropic, Alibaba/Qwen, Stanford/OpenHands, METR, SWE-rebench, Gundlach et al. arXiv:2511.23455
source_type: synthesis
propagated_to: [NBIS, NVDA, AVGO, 000660]
---

# Token efficiency as a third supply term: the workload-count hurdle

## Thesis Delta

The token-factory note's 40% dollar hurdle is rent-per-watt **conditional on utilisation**. GPU-hours per completed job of a given quality are tokens-per-task × FLOPs-per-token / GPU-throughput; the note prices only GPU-throughput (fleet tokens/watt 1.7–2.0×/yr). Two omitted terms multiply: active-parameter collapse at a fixed quality bar (~2.5–3×/yr 2023–26, with a possible 5–15× mix-shift year if 6B-active becomes the default serving model for last-year frontier) and output-tokens-per-completed-task at a frozen bar (flat on knowledge benches 2023–25, then 2–4× per generation on coding/math from late 2025). The planning hurdle for 2026–28 is **~6–9× completed jobs a year** to keep the growing fleet full (~4–6× offsetting efficiency, ~1.4× filling new watts). A verified 6B-active = Opus-class-on-long-horizon mix shift is 25×+ in that year, which adoption cannot print; that is the kill shot for [[Theses/NBIS - Nebius Group]] rents at renewal, not for [[Theses/NVDA - Nvidia]] training. Current 5–9× token prints, if η_tok is 1.5–2×, already imply 8–18× task counts.

## Summary

The factory identity in [[Website/2026-08-26 - AI Compute - The Token Factory and the Demand Hurdle]] and [[Macro & Technology/AI Supply-Demand Considerations to 2030]] treats a token as homogeneous output of a watt. Token capacity is watts × tokens-per-watt; cost is a bill for watts; dollar demand has to grow with watts (~40%/yr) for rent-per-watt to hold. That is correct as a take-or-pay GPU-hour statement and incomplete as a utilisation statement. A contracted hour only collects if the box is full, and 'full' is capability-adjusted GPU-seconds of work, not tokens produced.

Three efficiencies sit in `GPU-hours/task = (tokens/task) × (FLOPs/token) / (FLOPs per GPU-second)`. Hardware tokens-per-watt (η_hw) is what the note measures: silicon, precision ladder, kernels, speculative decode, 1.7–2.0× a year on a fleet basis, fading toward 1.4–1.7× after Feynman as the precision ladder runs out. Active parameters at a fixed quality bar (η_size) is the critic's lever: distillation and MoE sparsity catch last year's frontier with this year's small model. GPT-4-class work in 2023 ran on roughly 90–200B active parameters (the ~1.8T total is the MoE envelope); Qwen 3.8 Flash Next (26 August 2026) activates 6B of 125B total and posts vendor SWE-bench Pro of 62.5 against Opus 4.6 Max at 53.4, GPQA Diamond 91.7 against 91.3, still behind on HLE (35.9 vs 40.0). Against 2023 active-param estimates that is a 15–30× collapse over three years (~2.5–3.1×/yr), not a dense-1T-to-6B 167×; against last-gen MoE (Qwen 3.7-Plus 17B active, DeepSeek-V4-Flash 13B) it is 2–3× in one release. Those are Qwen's harnesses. Output tokens per completed task at a frozen bar (η_tok) is the third term: Opus 4.5 matched Sonnet 4.5 SWE-bench Verified at medium effort with 76% fewer output tokens [1×: Anthropic, Nov 2025]; FrontierMath ~27% accuracy fell from 43M to 5M output tokens in eight months (o4-mini high → GPT-5.2 low), 8.6×, ~3× in dollars after price/token [1×: Epoch, Feb 2026]; Epoch's 2023–25 knowledge-bench series found evaluation costs fell within 2× of per-token prices, so tokens-per-benchmark were roughly flat on that window, and they excluded reasoning models. The 76% is output, the GPU-bound term; agentic sessions are 80–95% input and mostly cache (SWE-rebench Opus-class cache rates ~95%), so input compression is mostly a billing event. Harness-side cuts do not automatically cut GPU-hours: a 2026 Claude Code study cut raw tool-output tokens 38% and raised billed cost 7% because compression destroyed edit anchors and the agent retried.

The other direction is larger. Stanford/OpenHands on SWE-bench Verified averaged 4.17 million tokens per agentic task against ~1–3k for code-chat, a 1,000–3,500× inflation of the job; METR's 50% time horizon doubled every ~7 months 2019–23 and every 4.3 months post-2023, reaching ~12 hours on Opus 4.6; OpenRouter agentic volume rose 14× in six months and by August 2026 agents were burning ~5× human tokens on that router. Historically the unit of economic work inflated faster than tokens-per-item compressed. That is [G-14]: efficiency on workload X funds categorically larger workload Y.

Algebra for a frozen mix: ΔN_tasks_to_hold_GPU-hours = η_hw × η_size × η_tok; to fill a fleet growing ~40% in watts, multiply by 1.4. Conservative (1.7 × 1.3 × 1.3) ≈ 2.9× flat / 4.0× filling; base (1.8 × 2.0 × 1.7) ≈ 6× / 8.5×; aggressive run-rate (2.0 × 3.0 × 2.5) ≈ 15× / 21×; mix-shift year (1.8 × 8–15 × 1.7) ≈ 25–45× to hold, 35–65× to fill. Planning number we would underwrite for 2026–28: **~6–9× completed jobs a year**. Implied task counts behind the 5–9× token prints, if η_tok is 1.5–2×, are already 8–18×. The mix-shift row is the one that breaks NBIS rents in a single year; the run-rate is high but Jevons-plausible given 2–5% enterprise penetration and 15–25% of developers seated.

## Evidence

| Claim | Figure | Tag |
|---|---|---|
| Fleet tokens/watt | 1.7–2.0×/yr, additions ~2.5× fleet average, software 1.3–1.4× on standing fleet | vault; SemiAnalysis CoreWeave Rubin vs GB200 |
| Pretraining algorithmic efficiency 2012–23 | Compute to a given LM performance halved every ~8 months (~2.8×/yr) | [web: epoch.ai] |
| Inference price-per-capability | 5–10×/yr frontier; algorithmic ~3×/yr hardware-adjusted on open weights; Epoch median 50×/yr (range 9–900×) on $/token to a bench bar | [web: epoch.ai]; Gundlach et al. arXiv:2511.23455 |
| FrontierMath 27% output tokens | 43M (o4-mini high, Apr 2025) → 5M (GPT-5.2 low, Dec 2025) = 8.6× in 8 months; ~3× in $ after price/token | [1×: Epoch Denain, Feb 2026] |
| Opus 4.5 vs Sonnet 4.5, matched SWE-bench Verified | 76% fewer output tokens at medium effort (4.2×); 48% fewer at high effort with +4.3 points | [1×: Anthropic, Nov 2025] |
| Qwen 3.8 Flash Next | 125B total / 6B active / 51B n-gram embeddings; 512 experts, 10 routed + 1 shared; vendor SWE-bench Pro 62.5 vs Opus 4.6 Max 53.4; GPQA-D 91.7 vs 91.3; HLE 35.9 vs 40.0; API $0.15/$0.47 per M | [1×: Qwen model card, 26 Aug 2026] |
| GPT-4-class active params (2023) | ~90–200B active, ~1.8T total (MoE envelope, unofficial) | [est.] [1×: LifeArchitect / Epoch size estimates] |
| SWE-bench Verified agentic tokens | 4.17M tokens/task average, ~$1.86; code-chat ~1.2k; models differ by >1.5M tokens on the shared-success subset | [web: Stanford / Bai et al.] |
| SWE-rebench tokens/problem (2026) | 0.7–3.7M; Opus 4.5 ~1.36M at 95.3% cached; GPT-5.4 medium ~0.77M | [web: swe-rebench.com] |
| METR 50% time horizon | Doubling ~7 months 2019–23; ~4.3 months post-2023 (TH1.1); Opus 4.6 ~12 hours | [web: metr.org] |
| Writer harness | 38% fewer tokens, 41% lower cost/task, quality held, frozen model | [web: VentureBeat / Writer, Jul 2026] |
| Token reduction ≠ cost reduction | 38.4% tool-output cut, +6.8% billed cost on Claude Code | [web: arXiv:2607.12161] |
| OpenRouter agentic | +14× in six months; agents ~5× human tokens by Aug 2026 | vault; a16z/OpenRouter |

## Contradiction Check

The note already lists Opus 4.5 −76% as a falsifier of the 3× token-demand line, and §4 of the macro says rationing and tokens-per-task compression 'roughly offset'. That offset is an accounting convenience, not an identity: if tokens print 5–9× while η_tok is 2×, tasks are 10–18×, which is bullish for utilisation, not a wash. The contradiction that matters is the other way. Treating tokens as homogeneous **understates** capability-supply if the serving mix migrates to 6B-active, so the famine on 100B-class models can coexist with empty boxes on the next mix. Qwen's benches are vendor-reported on Qwen harnesses; HLE still favours Opus; METR time-horizon for Flash Next is unpublished. Until an independent long-horizon replicate lands, η_size belongs at 1.5–2.5×/yr run-rate, not at the 8–15× mix-shift row. Reasoning-tax era (2024–25) **raised** tokens per query by 10–100×; compression since late 2025 is a partial claw-back, not a return to chat-length jobs. Input-dominated agentic traces mean the GPU-relevant η_tok is the output/thinking cut, not the headline token bill.

Cross-thesis: bullish for utilisation at current mix ([[Theses/NBIS - Nebius Group]] take-or-pay collects if 6–9× tasks print); bearish for merchant GPU-hour rates if the mix-shift row fires. [[Theses/NVDA - Nvidia]] splits: inference serving of last-year-frontier is where η_size hits; training of the next teacher, and fast-tier decode that still wants HBM and NVLink, is where it does not. Custom silicon ([[Theses/AVGO - Broadcom]]) captures η_hw internally and does not protect the buyer from η_size if the model served is 6B-active. Memory ([[Theses/000660 - SK Hynix]]) is mixed: smaller active params cut FLOPs, MoE still wants weight bandwidth, KV cache still wants HBM, and a 10× jump in concurrent sessions at the same quality is HBM-positive if it happens on-box.

## Framework / Mental Model

- Generalist [G-14] · Jevons — cheaper capability unlocks workload Y (hour-scale agents, background fleets) that is orders of magnitude more GPU-hungry than workload X (chat); historically Y's inflation has dominated X's compression. Hypothesis: the 6–9× task hurdle is cleared by mix shift into agents, not by more GPT-4-class queries. Falsifier: agentic tokens per resolved issue on a frozen SWE-rebench slice falling 2× while pass rate holds **and** seat counts stall.
- Generalist [G-10] · base rate — no computing input has sustained rising unit prices over a multi-year window; capability-adjusted $/task falling 5–10×/yr (Epoch/Gundlach) is the outside view the 40% dollar hurdle has to beat via utilisation. Hypothesis: the dollar hurdle holds through 2028 on take-or-pay even as $/task collapses, because 80–90% of capacity is price-fixed. Falsifier: ageing-Hopper re-rents at 35–40% of launch.
- Lens - Value Layer Monopoly · application vs infrastructure — model-size collapse commoditises the token layer faster than the watt layer; rent stays at owned layers (energised MW, HBM qualification, NVDA allocation) only while utilisation holds. Hypothesis: a 6B-active mix shift moves surplus from watt-owner to buyer at renewal. Falsifier: independent Flash Next long-horizon within 20% of Opus 4.6.
- Semis #8 · architecture remap — MoE + sparse attention + n-gram embeddings remaps the bottleneck from FLOPs toward memory bandwidth and KV cache; smaller active params need not mean less HBM per concurrent session.

## Source Excerpts

## Related

- [[Website/2026-08-26 - AI Compute - The Token Factory and the Demand Hurdle]]
- [[Macro & Technology/AI Supply-Demand Considerations to 2030]]
- [[Theses/NBIS - Nebius Group]]
- [[Theses/NVDA - Nvidia]]
- [[Theses/AVGO - Broadcom]]
- [[Theses/000660 - SK Hynix]]
- [[Theses/TSM - Taiwan Semiconductor]]
- [[Sectors/Neoclouds & GPU-as-a-Service]]
- [[Sectors/Compute & AI Compute Accelerators]]
