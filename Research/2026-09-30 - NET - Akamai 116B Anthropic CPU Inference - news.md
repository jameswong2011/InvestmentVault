---
date: 2026-09-30
tags: [research, daily-intel-triage, news, Cloud Infrastructure, NET, NVDA, NBIS]
sector: Cloud Infrastructure
ticker: NET
source: 'https://www.techtimes.com/articles/328105/20260928/akamai-lands-116-billion-anthropic-deal-cpu-inference-defies-gpu-consensus.htm'
source_type: news
propagated_to: [NET, NVDA, NBIS]

---

# Akamai Lands $11.6 Billion Anthropic Deal as CPU Inference Defies GPU Consensus

## Thesis Delta
Consensus still prices serious AI infra as **GPU-cluster offtake** — hyperscaler/neocloud megawatts, H100/H200/Blackwell density, InfiniBand fabrics — and treats [[Theses/NET - Cloudflare]]'s edge story as mostly **security / Workers / crawler-Act IV** rather than a wallet that can absorb multi-billion frontier **CPU** offtake. TechTimes' 28 Sep 2026 deep dive on Akamai's SEC-backed **$11.6B** Anthropic expansion (from a May **$1.8B** MSA) implies a sharper split: **inference is memory-bandwidth constrained, not GPU-bound**, so a CDN-native 4,400-site edge can win the latency-sensitive half of a frontier lab's stack while Trainium/TPU/GPU clusters keep training and dense-batch serving. For the live book this is **Low primary peer colour for NET** (named net-commoditize peer validating distributed CPU/edge inference at frontier scale — complementary to, not proof of, Cloudflare's Workers AI / Agent Cloud path), with **read-through for [[Theses/NVDA - Nvidia]]** (Akamai's AI Grid still cites NVIDIA AI Grid + RTX PRO 6000 Blackwell in the core tier; the deal does *not* erase GPU demand) and **[[Theses/NBIS - Nebius Group]]** (Anthropic still buys CoreWeave GPU inference; CPU-edge offtake is additive diversification, not a neocloud kill). Deeper architectural substrate than the 24 Sep SiliconANGLE headline already filed as [[Research/2026-09-26 - NET SNDK - Akamai 11p6B Anthropic Cloud Deal - news]] — **new URL**, same deal family. No conviction or status change.

## Summary
TechTimes (Earl Bensen, **28 Sep 2026**) frames Thursday's Akamai–Anthropic disclosure as the **largest AI cloud contract signed anywhere in 2026**, but argues the buried SEC fact matters more than the dollar print: Anthropic is paying **$11.6 billion specifically for CPU workloads**, not GPU clusters. For three years the dominant infra assumption has been that "serious compute" means dense NVIDIA clusters on InfiniBand — the same hardware envelope used to train frontier models. The piece reads the Akamai deal as the clearest public signal that **inference workloads are splitting from training workloads**, and that Akamai's **4,400-location** distributed edge — designed in 1998 for a different internet bottleneck — maps onto the latency-sensitive half of that split.

The commercial path is an expansion, not a cold start. Akamai and Anthropic signed a Master Services Agreement on **5 May 2026**, disclosed at Q1 earnings as a **$1.8B, seven-year** "landmark" from an unnamed frontier lab (Bloomberg later named Anthropic). **Project Plans 2 and 3**, signed **18 Sep 2026** and announced publicly **24 Sep**, expand that MSA more than sixfold to **$11.6B** over seven years, subject to delivery and availability. Akamai can terminate a plan on Anthropic's uncured breach of that plan; Anthropic can terminate the MSA if Akamai undergoes a change of control favoring a direct Anthropic competitor — a hard constraint on Akamai M&A optionality. Revenue does **not** begin until **2H 2027**, with an annualized run-rate target of ~**$1.7B by YE2028**; **2026 revenue guidance is unchanged**. CapEx tied to the commitment is ~**$5.5B**, with a **+$1.7B** raise to 2026 capex guidance to lock supply-chain components this year; the credit agreement's max leverage ratio was amended and the buyback paused. YTD 2026 CIS signed contract value reaches ~**$14.4B** when this deal is included (prior YTD multi-year CIS >**$2.8B**, plus a **$600M** four-year robotics cloud contract in August). AKAM surged on **25 Sep** on elevated volume; analysts lifted price targets (piece does not name firs).

The architectural argument is the article's load-bearing contribution versus thinner deal headlines. **Training** stays centralized: all-reduce across tens of thousands of accelerators at terabytes-per-second cannot fan out across a dispersed PoP mesh. **Inference** is different: each Claude query is an independent computation (read weights, emit tokens). Academic LLM-serving work, as summarized here, treats the bottleneck as **memory bandwidth**, not FLOPs — a **70B** model at **4-bit** needs ~**38 GB** of resident weights fetched per output token — so CPU-class machines with large, fast memory pools can serve interactive queries in that size band. At Anthropic's production scale (piece cites **~$30B** revenue run-rate in 2026, up from ~**$9B** end-2025), CPU-heavy work — request routing, preprocessing, orchestration between model calls, agentic multi-invocation management — aggregates into real spend. Akamai's **AI Grid** (launched Mar 2026 as a global-scale NVIDIA AI Grid reference design) routes across three tiers: **edge** (4,400+ sites; ultra-low latency + WebAssembly/Akamai Functions semantic cache that can answer without a GPU round-trip), **core** (multi-thousand GPU clusters on **NVIDIA RTX PRO 6000 Blackwell Server Edition** for heavy multimodal / continuous post-training), and orchestration that scores **tokenomics** (cost/token, TTFT, throughput) in real time. Sub-**200 ms** enterprise agent pipelines are the wedge versus a Virginia-centric hyperscaler hop.

Anthropic's other offtake underscores complementarity, not substitution. Amazon: up to **$25B** invest and up to **5 GW** Trainium2/3. Google/Broadcom: multi-GW next-gen TPU from **2027**. SpaceX Colossus 1: **>300 MW** and **>220,000** NVIDIA GPUs. CoreWeave: additional NVIDIA GPU inference. Akamai is the inverse geometry — **low-density, geographically dispersed** compute in **100+** countries — for Claude enterprise paths where latency, not batch FLOPs, binds. The CDN analogy is explicit: semantic edge cache for inference outputs is cast as the 2026 equivalent of caching a web page. Warrant mechanics align incentives: Series B warrant for up to **387,051** preferred shares (20:1 → **7,741,020** common, ~**5%**), strike **$111.33** per common-equivalent (**$2,226.60**/warrant share; 30-day VWAP as of 18 Sep); ~**40%** (~**2%** of shares) vests on first Project Plan 3 payment; each further **$3B** of Anthropic cloud commit (up to **+$9B**) vests another ~**1%**; full **5%** only if the relationship expands toward ~**$20B**. Supply chain: Lenovo Global Technologies Ireland MPSA (3-year master / 7-year SOW) on **23 Sep**; Jabil authorized to buy ~**$1.7B** memory on consignment as bailee on **24 Sep** — framed as acute AI-driven memory gatekeeping. Concentration risk is stated plainly: ~**$5.5B** CapEx largely for one still-private customer, revenue lag >1 year, buyback pause, leverage headroom, and CoC termination for Anthropic.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Article date / author | 28 Sep 2026; Earl Bensen | [web: techtimes.com] |
| Contract headline | $11.6B; called largest AI cloud contract signed in 2026 | [web: techtimes.com] |
| Workload type | CPU workloads (not GPU clusters) per SEC framing in piece | [web: techtimes.com] / [1×: AKAM SEC via TechTimes] |
| Edge footprint | 4,400-location / 4,400+ PoPs; 100+ countries | [web: techtimes.com] |
| Prior MSA | Signed 5 May 2026; $1.8B / 7yr "landmark"; Bloomberg named Anthropic | [web: techtimes.com] |
| Expansion plans | Project Plans 2 & 3 signed 18 Sep 2026; public 24 Sep; >6× MSA | [web: techtimes.com] |
| Term / payment | Full $11.6B over 7 years subject to delivery/availability | [web: techtimes.com] |
| Expansion path | +$9B → ~$20B; warrant vesting tied to further $3B commits | [web: techtimes.com] |
| Warrant size | Up to 387,051 Series B preferred; 20:1 → 7,741,020 common (~5%) | [web: techtimes.com] |
| Warrant strike | $111.33 / common-eq; $2,226.60 / warrant share; 18 Sep 30-day VWAP | [web: techtimes.com] |
| Warrant vesting | ~40% (~2%) on first Plan 3 payment; +1% per further $3B; full 5% @ ~$20B path | [web: techtimes.com] |
| CoC / termination | Anthropic may terminate MSA if AKAM CoC favors Anthropic competitor | [web: techtimes.com] |
| Lenovo supply | Hardware/software/services MPSA 23 Sep; 3y master / 7y SOW | [web: techtimes.com] |
| Jabil memory | ~$1.7B memory components on consignment (bailee) authorized 24 Sep | [web: techtimes.com] |
| CapEx for deal | ~$5.5B total; +~$1.7B to 2026 capex guidance | [web: techtimes.com] |
| Financing response | Credit agreement leverage-ratio raise; share buyback paused | [web: techtimes.com] |
| Revenue timing | No 2026 revenue impact; start 2H 2027; ~$1.7B annualized by YE2028 | [web: techtimes.com] |
| CIS growth colour | CIS +40% YoY Q1 / +39% Q2 2026; legacy CDN declining | [web: techtimes.com] |
| Prior YTD CIS TCV | >$2.8B multi-year CIS earlier in 2026; +$600M 4y robotics (Aug) | [web: techtimes.com] |
| YTD signed after deal | ~$14.4B 2026 YTD signed contract value | [web: techtimes.com] |
| Linode / Guardicore | Linode ~$900M cash (2022); Guardicore (2021) as pivot steps | [web: techtimes.com] |
| Inference bottleneck claim | Memory bandwidth, not FLOPs; 70B @ 4-bit ≈ 38 GB weights / output token | [web: techtimes.com] / [1×: academic summary via TechTimes] |
| Anthropic scale (piece) | ~$30B revenue run-rate 2026; ~$9B end-2025 | [1×: TechTimes] |
| AI Grid | Mar 2026; "first global-scale" NVIDIA AI Grid reference design | [web: techtimes.com] |
| Edge tier | 4,400+ PoPs; Akamai Functions / Wasm semantic cache | [web: techtimes.com] |
| Core GPU tier | Multi-thousand GPUs; NVIDIA RTX PRO 6000 Blackwell Server Edition | [web: techtimes.com] |
| Latency wedge | ~200 ms Virginia round-trip framed as agent UX degrader | [web: techtimes.com] |
| Amazon / Anthropic | Up to $25B invest; up to 5 GW Trainium2/3 | [web: techtimes.com] |
| Google / Broadcom | Multi-GW next-gen TPU capacity from 2027 | [web: techtimes.com] |
| SpaceX Colossus 1 | >300 MW; >220,000 NVIDIA GPUs | [web: techtimes.com] |
| CoreWeave | Additional NVIDIA GPU-based inference capacity | [web: techtimes.com] |
| Tape reaction | AKAM surged Fri 25 Sep on elevated volume; PTs revised up | [web: techtimes.com] |
| Concentration risk | ~$5.5B CapEx largely one private customer; >1y revenue lag | [web: techtimes.com] |

## Contradiction Check
**Supports (Low / peer) [[Theses/NET - Cloudflare]] §AI Inference: The Emerging Battleground and the Bull Case physics/edge-latency moat — without proving Cloudflare won the wallet.** The thesis already bifurcates heavy/centralized GPU inference from latency-sensitive edge inference; TechTimes' memory-bandwidth + three-tier AI Grid narrative is the same split, now with a **named $11.6B / 7yr CPU** offtake at the Akamai peer. That **supports** reading distributed edge as a real frontier budget line, and soft-challenges any market frame that "only GPU neoclouds / hyperscalers clear multi-billion AI TCV." It does **not** print NET Workers AI / Agent Cloud mix, does **not** show Cloudflare displacing Akamai (or vice versa), and does **not** fire a named NET Conviction Trigger (thesis has no `## Conviction Triggers` section analogous to NBIS). Prior SiliconANGLE ingest ([[Research/2026-09-26 - NET SNDK - Akamai 11p6B Anthropic Cloud Deal - news]]) already carried deal/warrant/Jabil mechanics — this note adds the **CPU-vs-GPU consensus** substrate and Anthropic multi-supplier portfolio map. Confirm at NET's next print whether AI-compute commentary acknowledges peer frontier CPU TCV; refute if Akamai build slips past 2H27 revenue start or CoC/termination language is exercised.

**Read-through [[Theses/NVDA - Nvidia]] — does not break the CUDA/GPU cash-engine case; nuances the "all inference = GPU cluster" shorthand.** Core-tier **RTX PRO 6000 Blackwell** + NVIDIA AI Grid branding keep NVDA inside Akamai's stack even when the *contracted Anthropic dollars* are labeled CPU. Anthropic's SpaceX Colossus (**>220k** NVIDIA GPUs) and CoreWeave GPU inference in the same article **support** diversified GPU demand beside the CPU edge sleeve. Soft challenge only to a lazy tape that equates every frontier infra headline with incremental H100/H200 cluster MW. Does not resolve Groq-LPX / InferenceX Outstanding Questions; no NVDA Conviction Trigger fire. Conviction/status unchanged.

**Read-through [[Theses/NBIS - Nebius Group]] — additive Anthropic supplier map, not a GPU-MW falsifier.** CoreWeave (and SpaceX GPU) remaining in Anthropic's portfolio **supports** the view that CPU-edge offtake is a **different SKU** from neocloud dense-GPU rental; it does **not** touch NBIS Q3 active-power / exit-ARR Conviction Triggers, Meta tranche, or GPU-collateralized-debt CLOSE paths. Mild competitive-set colour only: frontier labs can route orchestration/edge CPU away from GPU-as-a-service vendors without cancelling GPU reservations. Conviction/status unchanged.

## Source Excerpts
> "Anthropic is paying that sum specifically for CPU workloads, not GPU clusters." [web: techtimes.com]

> "Academic research on LLM serving has established that the bottleneck in this process is memory bandwidth… not floating-point throughput. A 70-billion-parameter model quantized to 4-bit precision needs approximately 38 gigabytes of resident weights fetched per output token." [web: techtimes.com]

> "Akamai and Anthropic signed a Master Services Agreement on May 5, 2026… a $1.8 billion, seven-year 'landmark' commitment… The September 18, 2026 Project Plans 2 and 3… expanded that agreement more than sixfold." [web: techtimes.com]

> "Its AI Grid, launched in March 2026 as 'the first global-scale implementation of NVIDIA AI Grid reference design,' provides an orchestration layer that routes inference requests across three tiers." [web: techtimes.com]

> "The core tier hosts multi-thousand GPU clusters powered by NVIDIA RTX PRO 6000 Blackwell Server Edition GPUs…" [web: techtimes.com]

> "Amazon is investing up to $25 billion in Anthropic and committed up to 5 gigawatts… Google and Broadcom committed multiple gigawatts of next-generation TPU capacity… SpaceX's Colossus 1… more than 300 megawatts and over 220,000 NVIDIA GPUs. CoreWeave provides additional NVIDIA GPU-based inference capacity." [web: techtimes.com]

> "Akamai issued Anthropic a Series B warrant to purchase up to 387,051 shares… total potential common-stock equivalent 7,741,020 shares, or approximately 5%… exercise price is $111.33 per common-share equivalent…" [web: techtimes.com]

> "On September 24, Akamai authorized Jabil to purchase approximately $1.7 billion in memory components… Total capital expenditures tied to the $11.6 billion commitment are estimated at approximately $5.5 billion… Revenue from the Anthropic commitment is not expected to begin until the second half of 2027, with an annualized run rate of approximately $1.7 billion targeted by the end of 2028." [web: techtimes.com]

> "With the September 24 announcement, Akamai's 2026 year-to-date signed contract value reached approximately $14.4 billion." [web: techtimes.com]
