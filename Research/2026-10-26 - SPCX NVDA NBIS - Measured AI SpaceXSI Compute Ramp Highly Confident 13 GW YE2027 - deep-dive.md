---
date: 2026-10-26
tags: [research, daily-intel-triage, deep-dive, Neoclouds & GPU-as-a-Service, Data Center Power & Cooling, Compute & AI Compute Accelerators, SPCX, NVDA, NBIS, Colossus, GW-ramp]
sector: Neoclouds & GPU-as-a-Service
ticker: SPCX
source: 'https://measuredai.substack.com/p/spacexsi-compute-ramp'
source_type: deep-dive
propagated_to: [SPCX, NVDA, NBIS]
---

<!-- vault_filename: 2026-10-26 - SPCX NVDA NBIS - Measured AI SpaceXSI Compute Ramp Highly Confident 13 GW YE2027 - deep-dive.md -->
<!-- secondary sources used: none (primary is free full text, audience=everyone; source_words counted on article body only, excluding the reader comment thread and the Measured AI sign-off). Three tables in the source (8.7 GW power inventory, Southaven 41-turbine breakdown, Doosan delivery schedule) are images; only figures stated in prose are used here. -->

# SpaceXSI Compute Ramp: Highly Confident in 13 GW by Year-End 2027

## Thesis Delta
Consensus treats the SpaceX AI build as a GW-count story, with sell-side debating whether 10 GW in 2027 is reachable and the vault's own [[Theses/SPCX - SpaceX]] LOW trigger still keyed to a YE26 nameplate below 2 GW. This source implies the GW question for 2026 is effectively settled (1.7 GW printed nameplate at 30 September, roughly 2.7 GW of GPU-implied compute by year-end on Measured AI's rack-power math, with Musk at 2.5–3.0 GW), while the variable the thesis calls mispriced, contract duration, gets worse on the disclosed numbers: five cloud agreements carry about $54.5B of annualized revenue, yet consolidated backlog is only $63.0B, with about $42B recognised inside 12 months. That leaves roughly $21B, or about 4–5 months of contracted run-rate, sitting beyond the next year [est.], which fits contracts that are nominally three years but walkable on 90 days' notice after an initial period. The market is pricing GW; the enforceable book is barely more than one year deep, and the 2027 ramp is 2.7× the GPUs and a $300–350B capital bill funded partly by GPU leases.

## Summary
Measured AI's Corey Trinetti (26 October 2026) uses satellite imagery, permit filings, pipeline easements and SpaceX's own disclosures to map how the Super Intelligence segment (formerly xAI, then SpaceXAI, now SpaceXSI) turns contracted demand into energised compute, and whether Musk's "highly confident" target of 10 GW of additional compute in 2027, for 13 GW total by year-end 2027, is achievable. The commercial premise is that speed itself is the product: customers pay a premium for immediately available capacity in large, tightly interconnected GPU clusters, with SpaceX citing pricing slightly above $50 per watt annually on short-duration contracts and new deployments paying back in under a year (Musk has floated six months in 2027). Revenue proves the demand side is real: Super Intelligence reported $7.56B in Q3 2026, up 195% quarter-on-quarter and about 52% of SpaceX revenue, driven by newly activated cloud agreements with Anthropic, Google and Reflection AI, alongside internal demand from Grok and Cursor. The author also flags the catch the vault has been tracking since the IPO: these agreements typically run three years but either party can walk on 90 days' notice after an initial period.

The physical section is the article's core contribution. The author maps five operational or under-construction data-centre sites across Memphis, Tennessee and Southaven, Mississippi, plus a possible sixth retrofit, and shows a deliberate evolution of the build method. Colossus I (a retrofit of the old Electrolux plant) established the template: grid power from TVA supplemented by on-site gas turbines and Megapacks, compute online three months after retrofit start. Colossus II extends it as a cluster rather than a building: Macrohard (a 1-million-square-foot logistics warehouse, online January 2026) and Macroharder (a GXO warehouse across the state line) are retrofits powered behind-the-meter from the 1.24 GW Southaven Power Plant, while Minihard and the Southaven Gun Range Datacenter mark a shift to purpose-built pre-engineered metal buildings. Minihard went from building permit in March 2026 to operational in October 2026, seven months, and packs the same 220,000 GB300s and 443 MW as Macroharder into well under half the floor space. Recent land purchases (53 acres with a 776,000 sq ft cold-storage warehouse on 28 September, 85.2 acres on 29 September, plus at least 130 earlier acres) give room for further retrofits and new builds. SpaceXSI builds exclusively on NVIDIA, which calls it a "lead partner"; inventory is 1 million GPUs today, with two more 220,000-GPU GB300 tranches in November and late December taking the fleet to as many as 1.44 million.

The power section argues that generation, fuel and storage are now direct dependencies of the compute business because SpaceX deliberately builds ahead of the grid. The company and Musk-affiliated entities hold about 8.7 GW of potential power infrastructure, but it does not all arrive at once: the largest block, Doosan Enerbility gas and steam turbines (6.78 GW), delivers from late 2026 through 2029; an FTAI Aviation order for 25 MW aeroderivative sets runs through November 2027; and 57 temporary turbines (about 1.5 GW) still running at Southaven must all be retired by July 2027 under an agreed order with Mississippi's environmental regulator, with 41 of them (about 1.2 GW) retiring between March and July 2027. Texas Gas Transmission easements recorded on 19 October and transport contracts running to June 2035 tie the permanent plant to physical gas. About 1,200 Megapacks (4.7 GWh) smooth training loads that can swing 10–20 MW several times a second, with roughly 1,380 more implied by renderings.

The final section tests the 2027 target and its economics, and this is where the author turns sceptical. One illustrative path to +10 GW needs 3.8 million GPUs, 2.7× the YE26 fleet, with monthly Vera Rubin installs climbing from 220,000 in June 2027 to about 570,000 in December (nearly 1.6 GW in a single month), 70% of capacity landing in the second half, and HBM, advanced packaging and NVIDIA allocation all as gating inputs. At $30–35B per GW (below the $40–50B industry cost), 10 GW implies $300–350B of 2027 investment. At $50/W per year, gross revenue repays build cost in 7.2–8.4 months and operating cash flow in roughly 10–12 months before financing and tax, so the author concludes Musk's six-month payback "appears difficult to achieve." Financing so far (a $25B June IG bond, $12.9B of Valor sale-leasebacks, and a binding $40B Apollo GPU-lease commitment signed 24 October) covers only a small fraction, and the central challenge is funding upfront capex against short payback while keeping the investment-grade rating.

## Framework / Mental Model
**Measured AI's GPU-count-to-GW method (implicit, applied throughout).** Components: (1) a disclosed GPU count per site and chip generation; (2) a chip-specific rack-power assumption (145 kW per 72 GB300 GPUs, 200 kW per 72 Vera Rubin GPUs); (3) facility overhead (PUE) excluded, so the result is IT compute load, not grid or generation demand. Application: multiply GPUs by per-GPU rack power to get site MW (e.g., 220,000 GB300 → 443 MW), sum across sites for campus GW, and project forward by assuming a monthly install cadence and a generation mix-shift date (GB300 through April 2027, Vera Rubin from May). The method's caveat is definitional: it measures compute load from GPU counts, which may not match SpaceX's own "installed nameplate compute capacity" line, and power and cooling behind it must be larger still.

**Build sequence (the author's four-step description of the SpaceX playbook).** Accelerate initial deployment through retrofits; scale by acquiring land for purpose-built AI data centres; assemble power ahead of GPU arrivals; and install large grid-connected battery storage to smooth GPU load swings and stabilise generation.

## Evidence

**Commercial and contract data**

| Item | Figure | Provenance |
|---|---|---|
| Super Intelligence Q3 2026 revenue | $7.56B, +195% q/q, ~52% of SpaceX revenue | [web: measuredai.substack.com] |
| Consolidated backlog | $47.5B (end Q2) → $63.0B (end Q3) | [web: measuredai.substack.com] |
| Backlog recognised within 12 months | ~$42B | [web: measuredai.substack.com] |
| Backlog beyond 12 months | ~$21B | [est.] |
| Cloud agreements | 5; >700,000 NVIDIA GPUs; >1.2 GW; $54.5B annualized revenue | [web: measuredai.substack.com] |
| Unit economics, all five | $76,494 per GPU/yr; $8.73 per GPU-hour; $44 per W/yr | [web: measuredai.substack.com] |
| Anthropic (May 2026) | 325,000 GPUs (largely H100/H200); $15B/yr; ~$33/W | [web: measuredai.substack.com] |
| Google (June 2026) | 110,000 GPUs; $11B/yr; nearly $50/W | [web: measuredai.substack.com] |
| Non-Anthropic four | 54% of GPUs, 72% of annualized revenue; >2× revenue per GPU | [web: measuredai.substack.com] |
| Contract structure | typically 3 years; either party may exit on 90 days' notice after an initial period | [web: measuredai.substack.com] |
| Short-duration pricing cited | slightly above $50 per W/yr | [web: measuredai.substack.com] |
| Q3 AI revenue annualized vs contracted annualized | ~$30.2B vs $54.5B | [est.] |

**Compute fleet**

| Site | GPUs | Compute MW | Status / dates | Provenance |
|---|---|---|---|---|
| Colossus I (Electrolux plant, Memphis) | 230,000 H100/H200/GB200 | ~294 | retrofit Apr 2024, compute Jul 2024, full Jul 2025; all contracted to Anthropic | [web: measuredai.substack.com] |
| Macrohard (Memphis) | 330,000 (110k GB200 + 220k GB300) | 634 | retrofit Feb 2025, online Jan 2026 | [web: measuredai.substack.com] |
| Macroharder (Southaven) | 220,000 GB300 | 443 | conversion from Dec 2025; 810,225 sq ft | [web: measuredai.substack.com] |
| Minihard (Memphis, purpose-built) | 220,000 GB300 | 443 | permit Mar 2026, operational Oct 2026; 312,365 sq ft | [web: measuredai.substack.com] |
| Southaven Gun Range DC | n/a | n/a | under construction; 642,660 sq ft; design approved 1 Sep 2026 | [web: measuredai.substack.com] |
| Installed nameplate (company), 30 Sep 2026 | — | 1.7 GW | SpaceX disclosure | [web: measuredai.substack.com] |
| Inventory, Oct 2026 | 1,000,000 | — | 230k Colossus I + 770k Colossus II | [web: measuredai.substack.com] |
| Nov + late-Dec GB300 tranches | +440,000 | +886 | YE26 fleet up to 1.44M GPUs, ~2.7 GW (Musk 2.5–3.0 GW) | [web: measuredai.substack.com; est. by Measured AI] |
| Current cadence | 220,000 GB300/month (~443 MW/month) | | | [web: measuredai.substack.com] |

**2027 target and illustrative path (Measured AI estimates)**

| Item | Figure | Provenance |
|---|---|---|
| Company target | +10 GW in 2027; ~13 GW total YE27; +20 GW power and cooling ahead of GPUs | [web: measuredai.substack.com] |
| Required average | >800 MW/month of new compute in 2027 | [web: measuredai.substack.com] |
| Vera Rubin training cluster | 440,000 GPUs by end Q2 2027 | [web: measuredai.substack.com] |
| GPUs needed on illustrative path | 3.8M (2.7× YE26's 1.44M) | [est. by Measured AI] |
| Dec 2027 monthly install | ~570,000 Vera Rubin, ~1.6 GW, 2.6× today's GPU cadence | [est. by Measured AI] |
| Vera Rubin share of +10 GW | 8.2 GW; 70% of capacity in H2 2027 | [est. by Measured AI] |
| Rack power assumptions | 145 kW / 72 GB300; 200 kW / 72 Vera Rubin; PUE excluded | [web: measuredai.substack.com] |

**Power and storage**

| Item | Figure | Provenance |
|---|---|---|
| Potential power infrastructure, SpaceX + Musk-affiliated | ~8.7 GW (excl. temporary turbines) | [web: measuredai.substack.com] |
| Southaven Power Plant (permanent) | 1.24 GW permitted, 41 turbines; 33 Solar Turbines units (840 MW) leased via Stateline Power JV with Solaris | [web: measuredai.substack.com] |
| APR Energy acquisition (May 2026) | $2B; 1.1 GW fleet incl. 20 GE TM2500, 10 Mitsubishi FT8 | [web: measuredai.substack.com] |
| Temporary turbines at Southaven | 57 (~1.5 GW) Sep 2026; 11 (~350 MW) retired by 28 Aug; 16 (~290 MW) by 31 Dec; 41 (~1.2 GW) Mar–Jul 2027 | [web: measuredai.substack.com] |
| Doosan Enerbility order | 12 × 380 MW gas + 6 × 370 MW-class steam = 6.78 GW; late 2026–2029 | [web: measuredai.substack.com] |
| FTAI Aviation contract (22 Jul 2026, linked to SpaceX) | $1.465B; 25 MW sets; deliveries through Nov 2027; FTAI 2027 target ~100 units (2.5 GW) | [web: measuredai.substack.com] |
| Colossus I power | 150 MW TVA (to 300 MW with second substation) + ~247 MW on-site gas (15 × 16.5 MW) | [web: measuredai.substack.com] |
| Gas supply | Texas Gas easements recorded 19 Oct 2026; 3 contracts, one to Jun 2035; 278,000 MMBtu scheduled 20 Oct | [web: measuredai.substack.com] |
| Megapacks | ~1,200 deployed (4.7 GWh); ~1,380 more implied | [web: measuredai.substack.com; est. by Measured AI] |
| Load-swing smoothing | 10–20 MW swings several times/sec; >70% variability removed | [web: measuredai.substack.com] |

**Capital and financing**

| Item | Figure | Provenance |
|---|---|---|
| Industry full build cost | ~$40–50B per GW | [web: measuredai.substack.com] |
| SpaceX assumed cost | $30–35B per GW → $300–350B for 10 GW | [est. by Measured AI] |
| Gross-revenue payback at $50/W | 7.2–8.4 months | [est. by Measured AI] |
| Operating-cash payback at 70% site margin | ~10–12 months | [est. by Measured AI] |
| June 2026 IG bond | $25B (largely refinancing) | [web: measuredai.substack.com] |
| Valor GPU sale-leasebacks | $12.9B | [web: measuredai.substack.com] |
| Apollo GPU lease commitment (24 Oct 2026) | $40B; ~5-year lease; close before YE26; deliveries H1 2027 | [web: measuredai.substack.com] |
| Apollo share of 2027 requirement | 11–13% | [est. by Measured AI] |

## Contradiction Check
**[[Theses/SPCX - SpaceX]] → LOW trigger (YE26 nameplate <2 GW same-definition): moving decisively away from firing, with a definitional caveat.** SpaceX's own line was 1.4 GW at Q2 and 1.7 GW at 30 September. Measured AI's site sum (294 + 634 + 443 + 443 MW ≈ 1.8 GW for the 1M GPUs on hand) plus 886 MW of November–December GB300s gets to ~2.7 GW, and Musk guides 2.5–3.0 GW. The caveat is that the 2.7 GW is GPU-count × rack power with PUE excluded, not the company's "installed nameplate compute capacity" definition, so the trigger still waits for the YE print, but even a 0.3 GW Q4 add clears 2 GW. That also satisfies one of the three HIGH legs; the HIGH trigger still needs Connectivity ~60% and a duration/payback disclosure, and this source supplies no duration fix. No conviction or status change; flag for /sync, not /status.

**SPCX Non-consensus Insight #2 (covered-offtake vs cancellable paper): supported, and quantified more sharply.** The thesis variant says CSA sales count only the non-cancellable window. Backlog of $63.0B against $54.5B of annualized contract revenue means the enforceable book is about 1.2 years of run-rate [est.], and only ~$21B of it sits beyond 12 months. Analysis: that is what a "three-year" contract with a 90-day exit looks like on a balance sheet. It also undercuts the article's own framing of Anthropic's 325,000 GPUs as a durable anchor: that contract runs on older H100/H200 hardware at ~$33/W, the lowest unit price in the book, and Anthropic is the tenant the vault has already documented multi-sourcing (Lambda, Nscale). The four newer contracts carry the pricing (72% of revenue on 54% of GPUs), and the article gives no duration for any of them beyond the general 90-day rule.

**SPCX Insight #3 and the 2026-08-18 base case (4–6 GW online YE27): the build-rate gap has narrowed, the power gap has not.** The thesis's feasibility note had realized cadence at 100–130 MW/month vs ~667 MW/month required. Today's 220,000 GB300s/month is ~443 MW/month, so cadence is roughly 3.5–4× the rate that note used, and Minihard's seven-month permit-to-online proves the purpose-built path. But the binding constraint is now generation, not buildings: Doosan's 6.78 GW arrives through 2029, the FTAI sets through November 2027, and ~1.2 GW of temporary turbines must retire between March and July 2027, exactly when the Vera Rubin ramp is meant to accelerate. Analysis: 13 GW of compute before PUE needs well over 13 GW of delivered power, against an identified ~8.7 GW of potential infrastructure that is not all online in 2027. On this evidence the base case moves up from 4–6 GW toward the upper end, but 13 GW still looks like a target that needs power the article cannot locate. This addresses the thesis Outstanding Question "Does the power architecture hold at 2 GW+?" directly: yes at ~3 GW, unproven at 10+.

**SPCX → CLOSE leg (capital-recovery clock vs CSA duration): the payback math is the clearest evidence yet.** The author's own figures put operating-cash payback at ~10–12 months before financing and tax, against a 90-day exit after an initial period and a five-year Apollo lease. Analysis: the Apollo lease converts upfront capex into a five-year fixed obligation funding GPUs whose revenue can walk in a quarter; the duration mismatch the CLOSE leg describes is now visible in instrument terms. Not fired: Connectivity margin is not degrading and no termination has occurred.

**[[Theses/NVDA - Nvidia]] (2027 Rubin ramp; Risk 11 financed demand): supports demand, reinforces the financing risk.** An exclusive NVIDIA buyer at 1.44M GPUs by YE26 and a path needing 3.8M by YE27, "primarily" Vera Rubin with a 440,000-GPU cluster by end Q2 2027, is direct demand colour for the Rubin ramp. The same source says that ramp depends on NVIDIA allocations amid competition from other buyers and that ~$300–350B of spending is needed, of which the Apollo GPU lease covers 11–13%. That supports the NVDA Risk 11 reading already logged from the 10-08 and 10-24 notes: a large slice of the marginal Rubin order book is credit-financed and backed by GPU collateral. No NVDA trigger touched; conviction unchanged.

**[[Theses/NBIS - Nebius Group]] (Insight #5 prepay vs GPU-collateral; CLOSE leg): read-across, not touched.** The article does not mention Nebius. Analysis: SPCX now funds compute with $12.9B of Valor sale-leasebacks plus a $40B Apollo GPU lease, putting the category's strongest balance sheet in the GPU-collateral instrument class the NBIS CLOSE leg warns against, which keeps NBIS's prepay-funded structure the differentiated one. The commercial read cuts both ways: the $33–50/W short-duration pricing SpaceX gets is evidence that scarce, available capacity commands a premium, supportive of neocloud pricing power; but +10 GW of SpaceX capacity sold on 90-day paper into the same lab demand (Anthropic, Google) is a potential 2028 supply overhang for every neocloud's re-rent. Nothing here touches the NBIS Q3 active-power ≥600MW binary.

**Weak-match: [[Sectors/DRAM & HBM Memory]] and [[Sectors/Data Center Power & Cooling]].** The article names HBM supply and advanced packaging as gating inputs on the 3.8M-GPU path, which is directionally supportive of the memory-tightness frame for SK Hynix, but it is one sentence with no volumes, so no 000660 propagation is proposed. The turbine, Megapack and gas-pipeline detail belongs in [[Sectors/Data Center Power & Cooling]], [[Sectors/Batteries & Energy Storage]] and [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]] (turbine blades and vanes carry 12–18 months longer lead times than other components; SpaceX is applying its rocket metal-casting to make them in-house).

**Mental-model triggers:** Generalist [G-13] expectations investing (the dispersion is about duration, not GW; this source moves GW toward resolved and leaves duration unresolved); [G-10] base rate (no one has energised >3 GW of IT load in a year; the 2027 path needs ~10 GW, so the bull still has to beat the base rate on power). **Conviction-trigger touches:** SPCX LOW leg 1 (moving away from firing), HIGH leg 3 (likely satisfied at YE print), CLOSE leg (mismatch sharpened, not fired).

## Source Excerpts
- "customers are paying a premium for immediately available capacity in large, tightly interconnected GPU clusters, with SpaceX reporting pricing slightly above $50 per watt annually for short-duration contracts."
- "SpaceX's cloud agreements, including those with Anthropic and Google, show how scarce capacity is being contracted: they typically run three years, yet either party can walk away on 90 days' notice after an initial period."
- "The four non-Anthropic agreements account for just 54% of contracted GPUs but 72% of annualized revenue, generating more than twice the revenue per GPU and highlighting the substantial monetization premium associated with the latest NVIDIA GB300 systems."
- "SpaceX's current deployment cadence is 220,000 NVIDIA GB300s a month, and Musk said, 'That pace will obviously accelerate next year. We're not going to slow down.'"
- "The remaining 41 temporary units, about 1.2 GW, will retire between March and July 2027, by which point Colossus II must run on the permanent plant, TVA supply, and whatever Doosan capacity has arrived."
- "Even if the facilities are ready, the ramp also depends on high-bandwidth memory supply, advanced chip-packaging capacity, and sufficient NVIDIA GPU allocations for SpaceX amid competition from other buyers."
- "Even under these aggressive assumptions, Musk's six-month payback target appears difficult to achieve."
- "Even that $40 billion would cover only 11%–13% of the estimated 2027 investment requirement."
