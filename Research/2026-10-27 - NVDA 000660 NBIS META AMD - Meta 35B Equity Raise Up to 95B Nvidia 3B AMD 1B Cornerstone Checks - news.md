---
date: 2026-10-27
tags: [research, daily-intel-triage, news, Compute & AI Compute Accelerators, DRAM & HBM Memory, Neoclouds & GPU-as-a-Service, NVDA, '000660', NBIS, META, AMD, AVGO, AI-capex, equity-financing, vendor-financing]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://convergedigest.com/meta-35b-equity-raise-nvidia-amd-ai-infrastructure-2026'
source_type: news
propagated_to: ['NVDA', '000660', 'AMD', 'AVGO', 'META', 'NBIS']
---

<!-- vault_filename: 2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news.md -->
<!-- secondary sources used: https://siliconangle.com/2026/10/26/meta-to-sell-up-to-95b-in-stock-to-finance-ai-infrastructure-buildout/ ; https://siliconangle.com/2026/10/27/nvidia-amd-to-buy-4b-in-meta-shares-as-part-of-expanded-chip-partnerships/ ; https://www.datacenterdynamics.com/en/news/nvidia-to-invest-3bn-in-metas-975bn-equity-offering-as-social-media-giant-plans-to-deploy-more-nvidia-hardware/ ; https://www.streetinsider.com/Reuters/Meta+eyes+record+%2497.5+billion+equity+raise+to+fund+AI+expansion/27230549.html (Reuters, free full text) ; https://www.cnbc.com/2026/10/27/nvidia-invest-meta.html ; https://www.cnbc.com/2026/10/26/meta-35-billion-stock-offering-ai-expansion.html ; https://xenospectrum.com/en/amd-meta-1b-investment-warrant/ -->

# Meta 35B Equity Raise: Nvidia and AMD Buy In as AI Infrastructure Funding Goes External

## Thesis Delta

Consensus has read the 26–27 October announcements through the 'circular financing' lens Reuters put on them, chip suppliers writing checks into their largest customer, and on that lens the story is immaterial, because $4B of named supplier money is about 3% of Meta's $135–145B 2026 capex guide and a rounding error against Nvidia's ~$99B equity book. We think the circularity framing misses the two parts that matter for the book: first, the Class C share created on 21 October ([[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]]) has now been used within a week to put up to ~$97.5B of equity behind the build, about 6% of Meta's market value [est.], which converts the 2027 demand leg of [[Theses/NVDA - Nvidia]] and [[Theses/000660 - SK Hynix]] from 'funded from free cash flow' to 'funded from Meta's share price and an ATM programme that has no agreement yet'; second, the paired deployment releases are a dual-sourcing disclosure, with Nvidia paying three times AMD's check on the same day Meta confirms initial AMD Helios racks are installed and in test and a custom Instinct GPU is planned, so the cornerstone checks read as the price of rack allocation at Meta rather than as financing Meta needs. Conviction-trigger touches: [[Theses/NBIS - Nebius Group]] CLOSE leg ('Meta $15B flexible tranche amended down / not drawn'), counterparty-funding read only, mildly supportive; [[Theses/AMD - Advanced Micro Devices]] HIGH leg ('Meta publicly confirms … on ROCm'), not met, Helios is in test only. Flag-only for `$sync`; conviction and status unchanged everywhere.

## Summary

Converge Digest (27 October 2026) lays out the full structure of Meta's raise from the company's release. It starts with about $35B of concurrent underwritten public offerings: about $22.5B of Class A common stock sold under forward sale agreements, and about $12.5B of depositary shares (250 million, each a 1/20th interest in a new Series A Mandatory Convertible Preferred with a $1,000 liquidation preference, converting automatically on or about 15 August 2029, dividend and conversion terms set at pricing). Underwriters hold 30-day options on up to 37.5 million more depositary shares and up to $3.375B more Class A stock, and Morgan Stanley and Goldman Sachs are lead bookrunners and forward purchasers. Meta then plans an approximately $60B at-the-market programme in the new Class C stock, not expected to start before Q1 2027 after Class C trading begins, and states that it "has not entered into any agreement" on that programme, whose timing, size and terms are undetermined. Meta frames the equity as complementary to operating cash flow ($97B over the first three quarters), investment-grade debt and partnerships, against ~$82B of cash and securities at end-Q3. Reuters and DCD report that the common tranche was upsized on 27 October to $25B, priced at $625 a share against a $630.56 Monday close, which takes the headline plan to $97.5B; Converge Digest, SiliconANGLE and CNBC carry the original ~$35B / ~$95B framing.

The second half of the story is the supplier participation. Meta's release said Nvidia, AMD and Broadcom had "severally and not jointly" indicated interest in up to $5.0B of Class A stock at the offering price, and that these indications "are not binding agreements or commitments to purchase". On 27 October Nvidia said it "will invest $3 billion" and AMD said it "will invest $1 billion"; Broadcom gave no figure, and SiliconANGLE infers ~$1B from the $5B aggregate. Each check came with a deployment release. Nvidia's covers wider use of Vera Rubin GPUs and Vera CPUs for Meta's Muse agents and models, Spectrum-X Ethernet and BlueField-4, joint workflow optimisation on performance and total cost of ownership, and possible work on the OpenShell Reference Architecture and Nvidia Sentry for agent monitoring. AMD's covers initial Helios rack-scale systems installed and in test "on the path to a broader deployment in the near future", millions of EPYC processors already deployed (EPYC hosts the Muse personal-agent environments; Meta is lead customer for 6th Gen EPYC and is working on 'Verano'), Instinct GPUs in production for training, ranking and recommendation, Meta as early definition customer for MI450, a custom Instinct GPU for Meta's workloads, and Meta input into MI500 and next-generation racks.

Converge Digest's own analysis reads the financing as making Meta's "two-vendor AI factory strategy plain", notes that $4B is small against the capex plan but ties supplier balance sheets more closely to hyperscaler demand, and observes that running Nvidia's Spectrum-X scale-out fabric alongside AMD's Helios scale-up racks forces Meta to plan power, liquid cooling and optical interconnect for two system designs across four superclusters of more than 1 GW each. SiliconANGLE adds the build context: the 5 GW Hyperion campus in Louisiana (a joint venture with Blue Owl, which has committed $7B, and ten new power plants), a Texas supercluster on a similar BlackRock partnership, and a Meta roadmap emphasis on cost efficiency, smaller hardware footprints per model and better use of 'off-peak capacity'. Reuters adds ~$825B of future commitments, the first negative quarterly free cash flow in more than a decade (−$2.12B in Q3), William Blair's expectation that investors "continue to question the financing and potential for future capital raises", and the comparison with Alphabet's $84.75B June equity programme. Market reaction was muted: Meta −~2% on Monday and −~1% Tuesday, AMD +3%, Nvidia flat.

Xenospectrum supplies the two contractual details the releases leave out, both single-sourced. The forward sale means Meta receives cash only as the forwards settle, with a deadline no later than 19 November 2027, and delivery was scheduled for 29 October. It also reports that Nvidia described its commitment as subject to conditions, and recalls the February 2026 AMD 8-K warrant giving Meta the right to buy up to 160 million AMD shares at $0.01, vesting with GPU shipments from the first 1 GW up to 6 GW and share-price hurdles up to $600, with only the first 1 GW contractually obligated and no tranche vested as of 27 June 2026.

## Evidence

**Offering structure**

| Item | Figure | Provenance |
|---|---|---|
| Underwritten offerings (initial) | ~$35B = ~$22.5B Class A forward sale + ~$12.5B mandatory convertible depositary shares | [3 sources: convergedigest.com, siliconangle.com, cnbc.com] |
| Class A tranche after 27 Oct upsizing | $25B at $625/share | [2 sources: Reuters via streetinsider.com, datacenterdynamics.com] |
| Depositary shares | 250M at $50 = $12.5B; 1/20th of a $1,000-preference preferred; converts ~15 Aug 2029 | [3 sources: convergedigest.com, siliconangle.com, datacenterdynamics.com] |
| Underwriter options | +37.5M depositary shares; +$3.375B Class A | [2 sources: convergedigest.com, siliconangle.com] |
| Planned Class C ATM | ~$60B, from Q1 2027, no agreement or terms | [4 sources] |
| Headline plan | ~$95B (original) / $97.5B (upsized) | [cnbc.com, siliconangle.com / Reuters, datacenterdynamics.com] |
| Forward settlement deadline | No later than 19 Nov 2027 | [1×: xenospectrum.com] |
| Meta close before pricing | $630.56 (26 Oct) | [1×: Reuters] |
| 9M 2026 operating cash flow / cash and securities | $97B / ~$82B ($82.45B) | [convergedigest.com; Reuters] |
| 2026 capex guide | $135–145B | [3 sources] |
| Future commitments | ~$825B | [1×: Reuters] |

**Supplier checks and deployment terms**

| Supplier | Equity | Deployment disclosed | Provenance |
|---|---|---|---|
| Nvidia | $3B; conditional per one report | Wider Vera Rubin + Vera CPU, Spectrum-X Ethernet, BlueField-4; Muse optimisation; OpenShell/Sentry exploration | [4 sources]; conditionality [1×: xenospectrum.com] |
| AMD | $1B; no share count or date | Initial Helios racks installed and in test; custom Instinct GPU; MI450 definition customer; millions of EPYC | [4 sources] |
| Broadcom | Not disclosed (~$1B implied) | None named | [convergedigest.com]; implied [1×: siliconangle.com inference] |
| Aggregate indication | Up to $5.0B, non-binding | — | [3 sources] |
| AMD warrant to Meta (Feb 2026) | Up to 160M AMD shares at $0.01, ~9.8% of AMD shares; 1 GW to 6 GW vesting | — | [1×: xenospectrum.com citing 8-K] |

**Our arithmetic**

| Ratio | Value | Provenance |
|---|---|---|
| Upsized Class A shares issued | ~40M ($25B ÷ $625), ~1.6% of 2,573M Q3 diluted shares | [est.] |
| Mandatory convertible, max shares if converted at $625 | ~20M, ~0.8% (conversion premium will lower it) | [est.] |
| $60B ATM at ~$630 pre-split equivalent | ~95M, ~3.7% | [est.] |
| Full $97.5B vs Meta market value (~$1.62T at $630.56 × diluted shares) | ~6% | [est.] |
| $97.5B vs 2026 capex midpoint ($140B) | ~70% | [est.] |
| Named supplier money ($4B, or $5B incl. Broadcom) vs capex midpoint | ~2.9% / ~3.6% | [est.] |
| Supplier money vs $37.5B underwritten book | ~11% / ~13% | [est.] |

Vault links: holdings [[Theses/NVDA - Nvidia]], [[Theses/000660 - SK Hynix]], [[Theses/NBIS - Nebius Group]], [[Sectors/DRAM & HBM Memory]]; theses [[Theses/META - Meta]], [[Theses/AMD - Advanced Micro Devices]], [[Theses/AVGO - Broadcom]]; sectors [[Sectors/Compute & AI Compute Accelerators]], [[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/Social Platforms & Digital Advertising]]; macro [[Macro & Technology/Sustainability of AI Capex]], [[Macro & Technology/AI Datacenter Financing Mechanism Design]].

## Contradiction Check

**[[Theses/NVDA - Nvidia]], Industry Context / Risks on vendor financing ([[Research/2026-09-07 - NVDA NBIS SPCX MRVL - Equity Portfolio Hits 99bn Flywheel - news]], [[Research/2026-10-24 - NVDA NBIS CRWV - Nvidia AI Guarantees 108.5B Gross Exposure SB Energy OpenAI Backstop - news]]).** The $3B is small next to the $108.5B of gross guarantees logged on 24 October, and it is common equity in an investment-grade hyperscaler at the market price, which makes it the lowest-risk instrument in Nvidia's support stack so far. The new information is competitive rather than credit: Nvidia paid three times AMD's check on the day Meta disclosed Helios racks in test and a custom Instinct part, and the deployment language it secured (Vera Rubin, Vera CPU, Spectrum-X, BlueField-4) is a full-stack win including networking. That supports the thesis view that Nvidia defends share by owning the system and fabric, and it also shows the price of that defence rising, after the 26 October Broadcom residual-value structure ([[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]]) made custom silicon a contest of financing capacity. It does not challenge the 'share moderates from ~87% toward ~75%' path in the thesis Summary; Meta was already a 6 GW AMD customer.

**[[Theses/AMD - Advanced Micro Devices]], Outstanding Question #3 (firmness of the Meta 6 GW commitment) and the HIGH trigger.** 'Initial Helios racks installed and being tested' is the first public operating milestone on the Meta deal, but the warrant terms say only the first 1 GW is contractually obligated, and nothing here confirms production training on ROCm. Supportive of the deal being live, silent on the remaining 5 GW.

**[[Theses/000660 - SK Hynix]] and [[Sectors/DRAM & HBM Memory]], demand-durability assumption behind the 2027 volume case.** Dual-sourcing between Nvidia and AMD is close to neutral for aggregate HBM bits, since both Vera Rubin and Helios are HBM4 systems (vault: Helios 31TB HBM4 per rack, [[Theses/AMD - Advanced Micro Devices]]). What changes is that Meta's 2027 HBM pull now sits partly on equity-market access, and the source that would fund much of it, the $60B ATM, is explicitly unagreed. This sharpens the 21 October funding-risk flag rather than adding a new one, and it lands in the same week as SpaceX's $40B Apollo lease ([[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]]) and the Anthropic S-1 ([[Research/2026-10-26 - SPCX NVDA NBIS MRVL - Anthropic Files S-1 417B Compute Commitments - news]]), so three of the largest compute buyers went to capital markets within days. It does not touch the 000660 HIGH/LOW triggers, which turn on Rubin allocation share and HBM pricing, though Meta's stated push to cut hardware footprint per model and use off-peak capacity is a mild, unquantified negative for the bit-intensity assumption.

**[[Theses/NBIS - Nebius Group]], CLOSE trigger on the Meta $15B flexible tranche ([[Research/2026-09-30 - NBIS - Meta Enterprise Platform Neocloud Bet - news]]).** Meta raising equity to keep spending, rather than cutting, is mildly supportive of the counterparty's capacity to draw and pay for third-party capacity, and contrasts with the tightened neocloud credit Nebius' CEO described ([[Research/2026-10-26 - NBIS CRWV SPCX NVDA - Nebius CEO Admits Neocloud Financing Has Tightened Says Company Has Enough to Build Its Gigawatt - news]]). Against that, the same release stresses cost efficiency and 'off-peak capacity' use, which is the behaviour that would let Meta under-draw a flexible tranche. Net: no trigger crossed, and the read is inference because no neocloud contract is named.

**[[Theses/META - Meta]] (thesis, not held).** Dilution is modest if fully used (~6% [est.]), but the Q3 note's point that per-share economics weaken under issuance is now concrete. Mental-model triggers: reflexive capex financing (demand legs now depend on the customer's share price) and vendor financing as share defence. This is a low-signal ingest for conviction; its value is the funding-source and dual-sourcing evidence for `$sync`.

## Source Excerpts

> NVIDIA, AMD and Broadcom "have, severally and not jointly, indicated an interest in purchasing up to an aggregate of $5.0 billion of shares of Class A Common Stock" … these indications "are not binding agreements or commitments to purchase." (Converge Digest, quoting Meta)

> Meta "has not entered into any agreement with respect to any such program, and the timing, size and terms of any such program, if established, have not been determined." (on the ~$60B ATM)

> Initial AMD Helios rackscale systems are installed and being tested by Meta "on the path to a broader deployment in the near future."

> "NVIDIA and Meta are expanding our partnership to optimize the computing infrastructure end to end for capable, efficient and secure AI agents." (Jensen Huang)

> "Together, we are building and deploying infrastructure at gigawatt scale." (Lisa Su)

> "We expect investors to continue to question the financing and potential for future capital raises." (William Blair, via Reuters)

> "Meta now plans to raise $25 billion in common stock at $625 per share, compared with $22.5 billion disclosed on Monday." (Reuters)

Also reported by: https://siliconangle.com/2026/10/26/meta-to-sell-up-to-95b-in-stock-to-finance-ai-infrastructure-buildout/ ; https://siliconangle.com/2026/10/27/nvidia-amd-to-buy-4b-in-meta-shares-as-part-of-expanded-chip-partnerships/ ; https://www.datacenterdynamics.com/en/news/nvidia-to-invest-3bn-in-metas-975bn-equity-offering-as-social-media-giant-plans-to-deploy-more-nvidia-hardware/ ; https://www.streetinsider.com/Reuters/Meta+eyes+record+%2497.5+billion+equity+raise+to+fund+AI+expansion/27230549.html ; https://www.cnbc.com/2026/10/27/nvidia-invest-meta.html ; https://www.cnbc.com/2026/10/26/meta-35-billion-stock-offering-ai-expansion.html ; https://xenospectrum.com/en/amd-meta-1b-investment-warrant/ (single source for forward settlement deadline, Nvidia conditionality and warrant terms).
