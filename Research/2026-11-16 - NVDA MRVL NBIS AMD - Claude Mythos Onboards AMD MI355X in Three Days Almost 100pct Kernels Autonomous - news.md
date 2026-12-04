---
date: 2026-11-16
tags: [research, semiconductors, NVDA, MRVL, NBIS, AMD]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-says-claude-mythos-slashed-software-work-to-onboard-amd-gpus-from-up-to-12-months-to-around-three-days-writing-almost-100-percent-of-kernels-autonomously-chips-away-at-nvidias-cuda-moat'
source_type: news
propagated_to: [NVDA, MRVL, NBIS, AMD]
---

<!-- vault_filename: 2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news.md -->

# Anthropic says Claude Mythos slashed software work to onboard AMD GPUs from 12 months to around three days, writing almost 100 percent of kernels autonomously, chips away at Nvidias CUDA moat

## Thesis Delta

Consensus still treats CUDA as a switching-cost moat measured in engineer-months: porting a frontier model to a non-Nvidia accelerator takes "dozens of engineers" and six to 12 months, so only a handful of labs with spare kernel teams can credibly multi-source. This 16 November Tom's Hardware analysis of Anthropic's 10 November IPO roadshow implies the rewrite-cost half of the moat is collapsing to a compute bill: Anthropic, a chip **buyer** speaking to its own investors rather than AMD on its own stage, says Claude Mythos Preview brought up prefill for one model on AMD MI355X in about **three days** with "basically no human intervention", writing or porting "almost 100%" of the kernels. For [[Theses/NVDA - Nvidia]] this does not break the thesis's stated non-consensus insight (which already argues the deeper moat is general-purpose architecture and systems velocity, not rewrite cost), but it removes the market's simpler version of the moat and makes the remaining moat conditional on decode performance, upstream stack velocity, and test-hardware access — none of which the roadshow disclosed. Second-order: cheaper silicon onboarding lowers the software hurdle for [[Theses/MRVL - Marvell Technology]] custom XPUs and makes [[Theses/NBIS - Nebius Group]]-style multi-vendor fleets more rentable to a "fungible pool" buyer. Conviction and status unchanged; no NVDA `## Conviction Triggers` exist to touch.

## Summary

The article's core claim comes from Anthropic co-founder and chief compute officer Tom Brown in the company's IPO roadshow video dated 10 November 2026. Brown told investors that Claude Mythos Preview "got Claude running on AMD in just three days with basically no human intervention", against a historical baseline of six to 12 months and a team of "dozens of engineers" drawn from Anthropic's "historical experience bringing up new accelerators using traditional engineering approaches." The slide footnote narrows the claim considerably: the three days cover **prompt processing (prefill) only, for one Anthropic model, on MI355X, "at a useful level of performance."** Anthropic did not say whether decode (the token-generation step) was included, its chart labelled "Time to onboard new silicon" shows two lines converging on an undefined "~100%" mark, and it gave no AMD-versus-Nvidia throughput comparison. The prospectus makes the same point in words without a number: "We can onboard new chip platforms in a fraction of the time it once took."

The mechanism Tom's Hardware proposes is that the low-level kernel code tying a model to a vendor's chips is exactly what has kept CUDA sticky; CUDA is nearly two decades old, while AMD's ROCm/HIP path has required transformation of CUDA code (AMD even built HIPify for it). If an AI agent can write that code in days, onboarding a new accelerator reduces to a purchase decision. Anthropic already runs on Nvidia GPUs, AMD GPUs, Google TPUs and AWS Trainium and manages them as "one fungible pool of compute"; Brown called the early multi-chip choice "an unconventional bet." Anthropic only began working with AMD GPUs this year and now has an agreement for up to 2 GW. The article argues that this disclosure carries more weight than AMD's earlier statements precisely because Anthropic buys rather than sells chips and is making the statement to IPO investors a week before listing.

The piece then assembles a timeline showing the claim is the culmination of an AMD-led narrative rather than a bolt from the blue: AMD's GEAK kernel agent (Aug 2025, 19 of 30 expert kernels correct at 0.92× expert speed), Lisa Su on software translating CUDA code (Sept 2025), AMD's Anush Elangovan saying "Claude is better than HIPify because it has web search built in" (April 2026), and the July Advancing AI event where Vamsi Boppana said AI-generated kernels were sometimes "better than the most manually tuned versions", OpenAI's Philippe Tillet said "agents are taking over our jobs, in a sense, as kernel engineers", and AMD's Andrew Dieckman said he has "almost zero conversations with our customers about CUDA." Brown had already said in July that one engineer asked Claude to bring up an MI355X rack and left it running "over the weekend"; the November roadshow is the first time the claim came with a time-to-onboard number. Under the July AMD–Anthropic agreement AMD also uses Claude to optimise Instinct workloads and accelerate ROCm development.

Tom's Hardware balances the claim on three fronts, and these qualifiers are the investable part. First, Jensen Huang's April position (Dwarkesh Patel interview) that Nvidia also uses "a ton of AI to create the kernels" and "nobody knows our architecture better than we do," and that Anthropic is "a unique instance, not a trend" — undercut by the article's observation that Nvidia and AMD are among seven companies buying **$26.0 billion** of Anthropic stock at the IPO price. Second, SemiAnalysis's July "Can AMD break the CUDA Moat?" conclusion that software creation is no longer the moat it was a year ago, but that "each agent requires GPUs to test their code against", with a chronic internal GPU shortage at AMD acting as a new bottleneck. Third, the "fungible pool" is not fully fungible: TPUs are becoming more specialised and peak performance on any chip still needs hardware to test on. The author's verdict is that the moat "is narrowing, but is not gone"; the next test is whether the three-day bring-up repeats on Anthropic's first AMD MI450 Helios racks, due in the first half of 2027.

## Evidence

### Anthropic's onboarding claim (IPO roadshow, 10 Nov 2026)

| Item | Figure / statement | Tag |
|---|---|---|
| New onboarding time (Mythos Preview) | ~3 days, "basically no human intervention" | [1×: Anthropic roadshow via tomshardware.com] |
| Historical onboarding time | 6–12 months, "dozens of engineers" | [1×: Anthropic roadshow via tomshardware.com] |
| Implied compression | ~60–120× on calendar time [est.] | [est.] |
| Kernels written/ported by Mythos | "almost 100%" | [1×: Anthropic roadshow via tomshardware.com] |
| Scope (slide footnote) | Prefill only, one model, MI355X, "useful level of performance" | [1×: Anthropic roadshow via tomshardware.com] |
| Decode included? | Not disclosed | [web: tomshardware.com] |
| AMD vs Nvidia throughput | Not disclosed | [web: tomshardware.com] |
| Prospectus language | "onboard new chip platforms in a fraction of the time" — no number | [S-1 via tomshardware.com] |

### Anthropic fleet and AMD relationship

| Item | Figure / statement | Tag |
|---|---|---|
| Accelerators in production | Nvidia GPU, AMD GPU, Google TPU, AWS Trainium | [web: tomshardware.com] |
| Fleet management | "one fungible pool of compute" | [1×: Tom Brown] |
| AMD agreement | Up to 2 GW; first AMD GPU work in 2026 | [web: tomshardware.com] |
| Next AMD generation | MI450 in Helios racks, 1H 2027 | [web: tomshardware.com] |
| IPO equity buyers | 7 companies incl. Nvidia and AMD, $26.0B at IPO price | [web: tomshardware.com] |
| IPO timing | "next week" from 16 Nov 2026 | [web: tomshardware.com] |

### AI-kernel timeline cited by the article

| Date | Who | Claim | Tag |
|---|---|---|---|
| 1 Aug 2025 | AMD researchers (GEAK) | 19 of 30 expert kernels correct; 0.92× expert speed avg | [1×: AMD ROCm blog] |
| 24 Sep 2025 | Lisa Su | CUDA code can largely be translated to AMD in software | [1×: Possible podcast] |
| 1 Apr 2026 | Anush Elangovan, AMD | "Claude is better than HIPify" | [1×: EE Times] |
| 15 Apr 2026 | Jensen Huang | Nvidia uses "a ton of AI" for its kernels; Anthropic "a unique instance, not a trend" | [1×: Dwarkesh Patel] |
| 23 Jul 2026 | Andrew Dieckman, AMD | "almost zero conversations" with customers about CUDA | [1×: PC Gamer] |
| 23 Jul 2026 | Vamsi Boppana, AMD | AI kernels sometimes beat best hand-tuned versions | [1×: AMD keynote] |
| 23 Jul 2026 | Philippe Tillet, OpenAI | One engineer validated Helios racks in a few days | [1×: AMD keynote] |
| 23 Jul 2026 | Tom Brown, Anthropic | Claude left to bring up an MI355X rack "over the weekend" | [1×: AMD keynote] |
| 10 Nov 2026 | Tom Brown, Anthropic | ~3-day Mythos bring-up, prefill, one model | [1×: Anthropic roadshow] |

### Open variables the source flags

| Variable | Status |
|---|---|
| Decode (token generation) on AI-written kernels | Unknown |
| Performance vs Nvidia on the same model | Unknown |
| Repeatability on a new generation (MI450 Helios, 1H 2027) | Untested |
| Test-GPU availability for agentic kernel work at AMD | Constrained, per SemiAnalysis |

## Contradiction Check

**Challenges the market version, not the thesis version, of [[Theses/NVDA - Nvidia]] Key Non-consensus Insight #1** ("CUDA is general-purpose; TPU and Trainium are workload-specific"). The thesis explicitly says "the market frames CUDA as a developer-switching-cost moat (rewriting code is expensive); the architectural moat is deeper," and the 24 Aug AgentX remap ([[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]]) already moved the moat from rewrite cost to systems velocity (DCP/PCP, upstream recipes, lifecycle tokens per GPU). This note is the strongest buyer-side evidence yet that the rewrite-cost layer is close to zero for a frontier lab; it therefore **weakens** the Insight's supporting line that ASIC/alt-GPU generations "routinely require bespoke kernel rewrites" and the 2026-04-23 "integration-cost differential 100–1000×" framing ([[Research/2026-04-23 - NVDA - CUDA Moat and Omniverse Upside - deep-dive]]). It does **not** yet test the systems-velocity half: prefill is the easier, compute-bound step; the thesis's AgentX evidence was about decode/context parallelism, and Anthropic disclosed neither decode nor a performance comparison.

**Bears on [[Theses/NVDA - Nvidia]] §Outstanding Questions** ("How durable is the CUDA moat as hyperscaler ASICs mature for inference?"). The sharpened answer there (ASICs win inside the owned, static, at-scale envelope) now has a mechanism that widens the envelope: if bring-up is days, the "paradigm shift strands the ASIC" argument weakens because re-porting to a new architecture is cheap too. Read with the 17 Nov Bear Case addition on 2028 share loss through budget reallocation ([[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]), this is a second, independent push in the same direction. Huang's "unique instance, not a trend" line is weakened by Nvidia's own participation in the $26.0B IPO equity purchase. No NVDA Conviction Triggers exist; the 15 Nov stress test already asked for an ASIC-share trigger, and this note is a candidate input for it (flag only).

**Supports [[Theses/MRVL - Marvell Technology]] custom-silicon framing, secondarily.** Lower software cost to onboard non-Nvidia silicon raises the value of Marvell-packaged XPUs (Trainium, Google programmes) to buyers who previously paid a CUDA porting tax. It does not touch any MRVL Conviction Trigger (signed Google contract, ≥400K Trainium 3 units, Celestial Photonic Fabric PO); it is demand-side colour, not a trigger observable. The counter-read: the same AI tooling also lowers the cost for AMD merchant GPUs, which compete with custom XPUs for the same non-Nvidia budget.

**Adjacent for [[Theses/NBIS - Nebius Group]].** A buyer that treats Nvidia, AMD, TPU and Trainium as "one fungible pool" is more willing to rent whatever capacity is available, which supports neocloud utilisation but also weakens the scarcity premium on Nvidia-only fleets. NBIS's book is Nvidia-centric; the note touches none of the registered NBIS triggers (power, ARR, EBITDA margin, financing). Treat as mix-risk colour, consistent with the existing frontier-lab-versus-residual-bidder discussion.

**Supports [[Theses/AMD - Advanced Micro Devices]]** directly and extends [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]] ("ROCm is no longer broken; the competitive frontier moved") from vendor-stage claims to a customer number. The SemiAnalysis test-GPU bottleneck is the honest offset: AI-written kernels shift AMD's constraint from engineers to hardware time. Related: [[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]] (MI400/MI450 roadmap that sets the 1H 2027 repeatability test), [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]] (the framework-layer route around CUDA), and [[Research/2026-11-15 - NVDA NBIS AVGO - Anthropic IPO Is Make or Break for the Technology Industry - news]] (IPO context; not re-covered here).

Mental-model triggers fired: **Lens - Value Layer Monopoly** · switching-cost layer commoditised by automation — the value may migrate from the kernel library to test hardware and system-level performance. **Generalist reflexivity** · the seller of the moat (Nvidia) is funding the buyer (Anthropic) whose disclosure erodes it.

## Source Excerpts

> "Anthropic told IPO investors that its Claude Mythos Preview model did the software work required to get its AI running on AMD's GPUs in about three days, with 'basically no human intervention,' a job it says used to take six to 12 months."

> "The three days cover prompt processing for one Anthropic model on AMD MI355X GPUs 'at a useful level of performance,' with Mythos porting or writing 'almost 100% of the kernels.'"

> "Removing that onboarding barrier could reduce things to a purchase decision, and Anthropic started working with AMD GPUs for the first time this year, with an agreement for up to 2 gigawatts now in place."

> "Until this week, though, all of this came from AMD or its stage, not from Anthropic to its own investors."

> "Nvidia and AMD, among seven companies, are buying $26.0 billion of Anthropic's stock at the IPO price, so Nvidia is investing in the very company Huang called the exception."

> "The catch for AMD is that with agentic coding, 'each agent requires GPUs to test their code against,' which means that the AI writing the code still needs the hardware."

> "The moat is narrowing, but is not gone."
