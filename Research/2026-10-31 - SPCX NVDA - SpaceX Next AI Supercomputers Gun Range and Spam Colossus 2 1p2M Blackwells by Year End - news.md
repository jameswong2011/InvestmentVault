---
date: 2026-10-31
tags: [research, daily-intel-triage, Neoclouds & GPU-as-a-Service, Compute & AI Compute Accelerators, SPCX, NVDA, Colossus, Anthropic, GB300, inference]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://teslanorth.com/2026/10/31/spacex-spam-gun-range-clusters/'
source_type: news
propagated_to: ['SPCX', 'NVDA']
---

<!-- vault_filename: 2026-10-31 - SPCX NVDA - SpaceX Next AI Supercomputers Gun Range and Spam Colossus 2 1p2M Blackwells by Year End - news.md -->

# SpaceX Spam and Gun Range Clusters — Next AI Supercomputers

## Thesis Delta

Consensus since the 20 October Q3 call treats the Colossus 2 year-end count as a stretch target. The last 220k batch was Musk's own "if we get lucky" December add-on ([[Research/2026-09-27 - NVDA SPCX - Musk Colossus 2 1p21M Nvidia GPUs YE - news]]), and the market reads the whole campus as a Grok training build that rents its spare capacity. This update implies two things the market has not priced. First, the conditional December batch is now a named cluster, **Spam (~200k GB300)**, with a month attached. That keeps the ~1.2M Blackwell year-end path on schedule rather than at risk. Second, Spam is configured for **inference**, not training, so the newest capacity is built for the rental and serving side. That is the side that depends on [[Theses/SPCX - SpaceX]]'s cancellable CSA paper. The article ties it to Anthropic's IPO filing: up to **$120.5B through 2029, ~$3.1B a month** at full delivery (expected December), but cancellable on **90 days' notice after early 2027**. At full run-rate, one tenant would be worth roughly a quarter of SpaceX's Q1 2027 revenue guide [est.]. So the build is on time, but the revenue it feeds is more concentrated in one competitor-tenant than the "50/50 internal vs rental" framing suggests. For [[Theses/NVDA - Nvidia]] it is a firm ~420k GB300 deployment at one buyer across November and December, which supports Blackwell Ultra demand into the January quarter. Conviction-trigger touch: SPCX YE26 ≥2 GW (HIGH leg) and <2 GW (LOW leg) are both touched only indirectly, because chip counts are not the nameplate definition. The CSA-termination LOW leg gains a dated window (post early 2027) but has not fired. This is flag-only, and conviction and status are unchanged for both theses.

## Summary

TeslaNorth (Sarah Lee-Jones, published 31 October 2026, 05:56 AEDT 1 November) reports Elon Musk's replies on X on Saturday 31 October (US time) to a walkthrough video of the Colossus 2 site in Memphis. Musk named two more AI supercomputer clusters. **Gun Range** will copy the two existing training clusters, **Macroharder** and **Minihard**, which each have **220,000 Nvidia GB300s with 800-gigabit NICs** configured for training. It is "tracking to be operational by end of November." **Spam** (the building "used to house Hormel products") will have **~200,000 GB300s configured for inference**, "so much simpler networking and less than half the fiber," and is due in **December**. Musk said Colossus 2 will hold "a total of around 1.2M Blackwells" by year-end. In a later reply he said the original **Macrohard** cluster is **110,000 GB200 plus 220,000 GB300**. Gun Range is literally a police gun range SpaceX bought. Musk said he walked the whole site around midnight and again in the morning and saw "good progress by the SpaceX team and contractors."

The article's mechanism is the training-versus-inference split. Training clusters need dense, high-bandwidth fabric between chips. Inference clusters can run on simpler networking, which is why Spam needs less than half the fiber. The article frames the buildout as "a two-way bet": SpaceX trains its own Grok models on part of Colossus and rents capacity to other AI labs, whose payments help fund the chips and buildings. Musk said on the Q3 call that the rough goal is a **50/50 split** between internal use and rentals, and that the mix can shift month to month. The article then cites Anthropic's IPO filing. Anthropic agreed to spend **up to $120.5B on SpaceX AI compute through 2029**, about **$3.1B a month** once all contracted capacity is delivered, which Anthropic expects in December. Those deals can be cancelled with **90 days' notice after early 2027**, so the article calls the total "a ceiling rather than a locked-in bill." It argues that Spam's inference setup fits this rental and serving side, because inference clusters answer queries at scale, which both a rented cloud and SpaceX's own Grok products need once models are trained.

The rest is context. In September Musk mapped a Colossus buildout that could reach **about 1.44 million chips by December** if later waves landed on time. SpaceX has also locked in **$40B of GPU debt** as it races to add AI capacity on the ground and, later, in orbit by 2028. Tesla and SpaceX have also broken ground on the Texas **Terafab** chip plant. The piece closes by asking whether renting Colossus to rivals like Anthropic strengthens the buildout or whether every new cluster should stay with Grok. That question maps directly onto the SPCX thesis's tenant-competitor issue.

**Reconciling to vault priors [est.].** The cluster figures add up. Macrohard (110k GB200 + 220k GB300 = 330k) plus Macroharder (220k) plus Minihard (220k) gives ~770k installed or near-installed. That matches the 27 September note's 550k plus the "next week" 220k batch. Gun Range (+220k, November) and Spam (+~200k, December) take it to **~1.19M**, which is Musk's "around 1.2M". So the September 1.21M path holds, except that the December batch is ~20k smaller and inference-configured. The article's "1.44 million" September figure does not match the vault's 1.21M Colossus 2 figure. The gap equals Colossus 1's 230k (H100/H200/GB200), so 1.44M is most likely a whole-campus count, not a Colossus 2 overshoot that has been missed. The article does not say this, so the reconciliation is ours.

## Evidence

| Item | Figure / fact | Provenance |
|---|---|---|
| Macrohard cluster | **110k GB200 + 220k GB300** | [1×: Musk on X via teslanorth.com] |
| Macroharder cluster | **220k GB300**, 800G NICs, training | [1×: Musk on X via teslanorth.com] |
| Minihard cluster | **220k GB300**, 800G NICs, training | [1×: Musk on X via teslanorth.com] |
| Gun Range | same as Macroharder (**220k GB300**, training); operational **end-November 2026** | [1×: Musk on X via teslanorth.com] |
| Spam | **~200k GB300**, inference; **<½ the fiber** of training builds; due **December 2026** | [1×: Musk on X via teslanorth.com] |
| Colossus 2 at YE26 | "around **1.2M** Blackwells" | [1×: Musk on X via teslanorth.com] |
| Sum of named clusters | ~**1.19M** (330k + 220k + 220k + 220k + ~200k) | [est.] |
| Nov–Dec adds | ~**420k** GB300 (Gun Range + Spam) | [est.] |
| Prior Colossus 2 YE path (27 Sep) | 1.21M incl. conditional "lucky" Dec 220k; 990k without it | [vault: 2026-09-27 note] |
| Article's Sep framing | ~**1.44M** chips by December | [1×: teslanorth.com]; ≈ 1.21M + Colossus 1 230k [est.] |
| Internal vs rental target | ~**50/50**, varies month to month | [1×: Q3 call via teslanorth.com] |
| Anthropic SpaceX compute commitment | up to **$120.5B** through **2029** | [1×: Anthropic IPO filing via teslanorth.com] |
| Anthropic run-rate at full delivery | ~**$3.1B/month** (~$37B annualised) | [1×: teslanorth.com]; annualised [est.] |
| Full delivery timing | **December 2026** (Anthropic expectation) | [1×: teslanorth.com] |
| Cancellation right | **90 days' notice after early 2027** | [1×: teslanorth.com] |
| Anthropic monthly vs Q1'27 group guide | ~$9.3B/qtr vs $33–37B guide ≈ **25–28%** | [est.; guide per vault 2026-10-20 note] |
| GPU debt | **$40B** locked in | [1×: teslanorth.com] |
| Orbital compute target | **2028** | [1×: teslanorth.com] |
| Nameplate context (Q3 call) | 1.7 GW at 30 Sep; **2.5–3 GW** end-Q4 target | [vault: 2026-10-24 note] |

## Contradiction Check

**[[Theses/SPCX - SpaceX]] Conviction Triggers (YE26 nameplate ≥2 GW HIGH leg / <2 GW LOW leg).** This supports delivery. With the December batch now named and dated, the 2.5–3 GW end-Q4 target ([[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX Will Spend 40B in a Single Quarter CFO Payback Less Than a Year - news]]) looks on track. Two caveats keep this from counting toward HIGH. Musk's chip counts are not the same-definition nameplate figure the trigger requires, and "tracking to be operational" is not energised load. Spam's lighter fibre build may make it the faster, cheaper cluster to bring up, which reduces December slip risk [est.].

**SPCX Non-consensus Insight #2 (CSA duration versus depreciation life; tenant-competitor).** This sharpens the challenge. The article's own numbers make Anthropic a dominant single tenant: ~$3.1B a month at full delivery is about a quarter of the Q1 2027 group revenue guide [est.], on paper that is cancellable 90 days after early 2027. That cancellation window opens before the 440k Vera Rubin cluster is due at end-Q2 2027 ([[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]]). Building the newest capacity as inference (Spam) points it at serving and rental demand, which is the most mobile kind of demand. The "first CSA termination cascade" LOW leg now has a dated window but has not fired. The "$120.5B" headline should be logged as a ceiling, as the article itself says, not as backlog. It also raises an open question for `$sync`. Is this Anthropic figure the same commitment as the SpaceX number in [[Research/2026-09-30 - SPCX NBIS NVDA - Anthropic IPO 518B Compute SpaceX 845B - news]] and [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]], or a later revision? The article does not say.

**[[Theses/NVDA - Nvidia]] (Blackwell demand durability into the Rubin transition).** This supports the thesis. About 420k GB300s deployed at one buyer in November and December [est.] is firm Blackwell Ultra volume in Nvidia's January quarter. It is consistent with the 200k-a-month pace from the Q3 call ([[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]]). There is one mild counter-signal on attach. An inference cluster with "less than half the fiber" implies lower networking and optics content per GPU than a training cluster. If more of the 2027 buildout tilts to inference, Nvidia's networking attach (and the optics names) grows more slowly than GPU units [est.]. No pricing or margin data is in the source, so it is a volume datapoint only.

**[[Theses/000660 - SK Hynix]] (HBM read-through).** The article does not mention memory, HBM or suppliers. Any HBM read-through from ~420k incremental GB300s would be inference by the vault, not evidence from this source. It is therefore not propagated, and 000660 is excluded from the filename and `propagated_to`.

Mental-model trigger (hypothesis for `$sync`): Generalist [G-10] base rates. A vendor-financed, spot-priced capacity build with a single dominant tenant holding a dated exit option is the classic setup in which a capacity boom breaks at the tenant, not at the builder. This source gives SPCX's version of that setup a date.

## Source Excerpts

> "Macroharder and Minihard both have 220k GB300s with 800 gig nics configured for training. Gun Range will have the same. Spam (used to house Hormel products) will have ~200k GB300s, but configured for inference, so much simpler networking and less than half the fiber." — Elon Musk on X, via TeslaNorth

> "Gun Range is tracking to be operational by end of November and Spam in December." — Elon Musk on X, via TeslaNorth

> "Anthropic's IPO filing said the Claude maker agreed to spend up to $120.5 billion on SpaceX AI compute through 2029, about $3.1 billion a month once all contracted capacity is delivered, which Anthropic expects in December. Those deals can be canceled with 90 days' notice after early 2027, so the full total is a ceiling rather than a locked-in bill." — TeslaNorth

> "Musk said on SpaceX's third-quarter earnings call that the rough goal is about a 50/50 split between internal use and rentals, though that mix can shift month to month." — TeslaNorth
