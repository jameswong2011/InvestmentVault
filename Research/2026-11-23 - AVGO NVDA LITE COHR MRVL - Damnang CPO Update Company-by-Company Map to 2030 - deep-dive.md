---
date: 2026-11-23
tags: [research, Optical Networking & Photonics, Custom Silicon & Networking Semiconductors, AVGO, NVDA, LITE, COHR, MRVL, TSM, AMD, CPO, NPO, OCI, InP, scale-up, scale-out, pluggables, optical-TAM-2030]
sector: Optical Networking & Photonics
ticker: AVGO
source: 'https://www.damnang.com/p/cpo-update-the-company-by-company'
source_type: deep-dive
publication: 'Damnang Research (Substack; full post delivered by email, not a teaser)'
title: 'CPO Update: The Company-by-Company Map to 2030'
published: '2026-11-23T20:35Z (2026-11-24 07:35 Sydney)'
source_words_basis: '3,889 words: staged email body excluding the staging frontmatter (title through the end of section 4)'
propagated_to: [AVGO, NVDA, LITE, COHR, MRVL, AMD, TSM]
---

# CPO Update: The Company-by-Company Map to 2030

## Thesis Delta

Consensus still frames co-packaged optics (CPO) as a pluggable-killer that is perpetually "delayed", and prices the optical trade mainly off accelerator unit growth. Damnang argues the opposite on both counts. First, the delay talk applies only to accelerator-side (scale-up) CPO. Switch CPO is already in volume at [[Theses/AVGO - Broadcom]] and [[Theses/NVDA - Nvidia]], and pluggables still hold about 72% of scale-out ports in 2030, with scale-out pluggable revenue nearly doubling. Second, optical revenue is driven by bandwidth per accelerator rather than accelerator count. The author's model takes AI optical interconnect revenue to about $100B in 2030 (more than 3x 2026), and about 40% of the increase comes from scale-up, a market that does not exist on copper today. The non-consensus kicker for the book is supply-side. The market is overlooking Broadcom's own InP laser fab in Singapore, which experts expect to reach nearly 10x today's capacity by 2030. After 2028 that opens a cost and supply gap between chip vendors that make their own lasers (Broadcom) and those that buy them (Nvidia, and [[Theses/MRVL - Marvell Technology]] until the Lumentum close). On this reading the [[Theses/LITE - Lumentum]] deal and Nvidia's laser investments are defensive necessities, not overreach. It also means outside laser makers' switch-CPO revenue ([[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]]) leans heavily on Nvidia CPO volume.

Conviction-trigger touches (flag only, for $sync; no conviction or status change implied): MRVL → LOW leg 3 (DSP-to-LPO share loss) is evidence-touched toward LOW on mechanism only: CPO ports carry no DSP and LPO halves 800G module power. There is no share figure and the trigger is not fired. COHR → CLOSE leg (a) (Nvidia optical volume rebalancing toward Lumentum) is weakly touched: the author names Lumentum as the laser layer in Nvidia's CPO switch chain and does not mention Coherent there. The other CLOSE conjuncts are unmet and the ~$20B PhotonLink LTA cuts the other way. NVDA, LITE and AVGO have no Conviction Triggers section, so there are no triggers to test. Mental-model triggers fired: Industry-Semis #1 (InP laser fabs and TSMC/SPIL optical-engine packaging as the binding layers for 2027–28), #8 (copper→optics remaps the scale-up bottleneck), #10 (outside laser vendors anchored on Nvidia CPO volume), #14 (module/DSP vendors lose share per switch port but gain accelerator-side revenue, so reclassify source and destination together), and Generalist [G-10] (a single-author 4-year TAM model with a $74B–$135B range should be held against base rates).

## Summary

The article updates Damnang's March CPO series eight months on, moving from technology concepts to company-by-company progress, roadmaps and supply-chain roles through 2030, informed by conversations with optics industry experts. It opens with the evidence that CPO is now real. Lambda ran more than 10,000 Blackwell Ultra GPUs on Nvidia CPO switches. Nvidia began volume production of its Ethernet CPO switch in August and named early adopters including Microsoft, Oracle and CoreWeave. Broadcom delivered the 51.2T Bailly in 2024 and is shipping the third-generation 102.4T Davisson to early hyperscaler customers. On the laser side, Coherent signed a roughly $20B five-year contract and Lumentum holds more than $5B of CPO/NPO purchase commitments. The framing device is the four places an electrical signal from the switch chip can become light, from farthest to closest: pluggable at the faceplate, on-board optics (OBO), near-packaged optics (NPO) beside the package, and CPO inside the package. Closer means less power but forces optics to be assembled and tested together with the chip.

The core argument splits the market into scale-out (between compute groups, via NICs and Ethernet/InfiniBand switches, already optical) and scale-up (accelerator-to-accelerator inside a compute group, historically copper within a rack). Switch CPO in scale-out has shipped from Broadcom since 2024 and Nvidia since 2026 and should grow sharply through 2028. Scale-up is only now crossing from copper to light because once a group spans more than one rack copper cannot cover the distance. Optics arrive first at the switches between racks in 2027, and accelerator CPO (the optical engine next to the GPU or XPU) is adopted in earnest around 2028. The author's key clarification is that most news about CPO "delays" refers to this accelerator side. Even there, pluggables or socketed NPO are expected to grow before true CPO. Every copper segment that moves to optics creates optical revenue that did not exist before. That is why scale-up drives about 40% of the incremental revenue in the author's model.

On supply chain, the author describes two models. Nvidia runs a division-of-labor model: it designs the switch chip and optical engine and splits the rest across TSMC (optical engines), SPIL (packaging), Lumentum (lasers) and Foxconn (assembly). This ramps volume without owning fabs, but system yield is the product of each layer's yield, root-causing defects spans companies, and volume is capped by the slowest layer. The author ties the recurring Feynman CPO delay rumours to this structure. Broadcom runs the vertically integrated model: it makes the chip, the optical engine and its own CW laser, and has been expanding laser fabs steadily. The author reads the two firms' optical-engine design choices through this lens. Nvidia uses many small microring engines that are easy to test before attach. Broadcom uses fewer, larger Mach–Zehnder engines on a proven process, which only pays if yield is high. Both still have to go through TSMC and SPIL, so whoever wins CPO share, those two capture the volume, and no CPO shipments can grow faster than their capacity.

The forecast section argues optical revenue should be modelled per accelerator on bandwidth, not on units. Accelerator shipments grow 1.9x to 2030. Scale-out bandwidth per accelerator triples. The share of accelerators using optics for scale-up beyond the rack rises from 10% to 26%. So even with price per port nearly halving, optical content per accelerator rises from $2,211 to $3,857. The model depends on two premises: 400G lanes going mainstream around 2028, which halves EMLs and PDs per 1.6T port, and InP laser fabs plus upstream InP substrates keeping up with 2027–28 volumes. The author's close is that the companies holding the tightest supplies, InP lasers and optical-engine packaging, gain the edge and take volume first. The piece carries a standard disclaimer that the figures are scenarios from the author's model, not recommendations.

## Framework / Mental Model

**Framework 1: Four optical attach points (distance-to-chip ladder).** Components: (1) pluggable at the equipment front panel; (2) OBO on the main board; (3) NPO immediately beside the chip package, often socketed; (4) CPO inside the chip package. Methodology: for any link, ask where the electrical-to-optical conversion happens. Moving down the ladder cuts electrical reach and power but couples optics to chip assembly, test and yield, which shifts value from module makers to chip vendors and packaging houses.

**Framework 2: Scale-out vs scale-up transition timeline.** Components: scale-out (NIC plus switch fabric, already optical, CPO entering at the switch); scale-up within rack (copper); scale-up beyond rack (optics from 2027 at rack-to-rack switches, accelerator NPO/CPO from ~2028). Optical circuit switches (Google) sit alongside and still need optical modules at both ends. Methodology: every copper segment that converts creates new optical revenue; segments that are already optical grow only with bandwidth.

**Framework 3: Division-of-labor vs vertical integration (CPO supply-chain typology).** Components: *Nvidia model*, where chip plus engine design is in-house, and foundry, packaging, laser and assembly are outsourced, so yield is multiplicative across vendors, volume is set by the slowest layer and revenue is dispersed across suppliers. *Broadcom model*, where chip, engine and CW laser are all in-house, so it controls InP supply, compounds a proven process each generation and keeps revenue concentrated. Methodology: use it to predict who captures laser revenue (outside laser makers capture Nvidia-chain volume only), why engine granularity differs (test-before-attach economics vs proven-yield economics), and why non-laser chip vendors buy laser capacity or laser companies (Nvidia investments, Marvell–Lumentum).

**Framework 4: Bandwidth-per-accelerator revenue model.** Components: accelerator units × scale-out bandwidth per accelerator × share of accelerators with beyond-rack optical scale-up × price per port, split into scale-out (pluggable and CPO) and scale-up. Methodology: decompose growth into a bandwidth-led scale-out piece and a copper-substitution scale-up piece, then stress the inputs together for bear and bull scenarios. Watch-points are 400G lane timing, InP fab and substrate supply, modulator choice at 400G, and engine attach yield.

## Evidence

**CPO deployment status (2026)**

| Item | Data point | Tag |
|---|---|---|
| Lambda CPO cluster | >10,000 Blackwell Ultra GPUs on Nvidia CPO switches (Nov) | [1×: Damnang] |
| Nvidia Spectrum-X Photonics (Ethernet) | 102.4T; full production Aug 2026; Nov call: scale-out CPO in volume | [2 sources: Damnang; NVDA Nov call per vault] |
| Nvidia Quantum-X Photonics (InfiniBand) | 115.2T | [1×: Damnang] |
| Nvidia named early adopters | 6, incl. Microsoft, Oracle, CoreWeave | [1×: Damnang] |
| Broadcom Bailly | 51.2T, first CPO switch in volume, delivered 2024, deployed at Meta among others | [1×: Damnang] |
| Broadcom Davisson | 102.4T, third gen; shipping to early hyperscalers / in qualification 2026; volume + cost targets 2027 | [1×: Damnang] |
| Broadcom 4th gen | 204.8T on 400G lanes, planned 2027 (Aug roadmap) | [1×: Damnang] |
| Coherent laser contract | ~$20B over five years (PhotonLink) | [2 sources: Damnang; [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]] |
| Lumentum CPO/NPO commitments | >$5B | [1×: Damnang] |

**Switch CPO engineering**

| Metric | Nvidia | Broadcom | Tag |
|---|---|---|---|
| Lane speed | 200Gb/s | 200Gb/s | [1×: Damnang] |
| Engines per switch | 32 | 16 | [1×: Damnang] |
| Engine size | 3.2T (16 lanes) | 6.4T (32 lanes) | [1×: Damnang] |
| Modulator | Microring (density) | Mach–Zehnder (thermal robustness) | [1×: Damnang] |
| Lanes lost per scrapped engine | 16 | 32 | [1×: Damnang] |
| Power reduction vs pluggable | 44–58% (both vendors) | 44–58% | [1×: Damnang, industry experts] |
| Field optical-link failure rate | ~0% over a "meaningful" period | — | [1×: Damnang, reliability engineers] |
| TSMC microring 400G roadmap | 2030 (Feynman 2028 would need a 2-year pull-in, a different modulator, or more lanes) | — | [1×: Damnang] |

**Pluggable vs CPO coexistence**

| Item | Data point | Tag |
|---|---|---|
| Optical connection points server→switches | 4 (NIC port stays pluggable even if all switches go CPO) | [1×: Damnang] |
| LPO power saving (800G, no DSP) | ~50% | [1×: Damnang] |
| USFP single-module bandwidth | 6.4 Tbps | [1×: Damnang] |
| Pluggable share of scale-out ports, 2030 | 72% | [1×: Damnang model] |
| Scale-out pluggable revenue | $28.8B (2026) → $55.6B (2030), ~1.9x | [1×: Damnang model] |

**Scale-up roadmaps**

| Company | Roadmap item | Timing | Tag |
|---|---|---|---|
| OCI MSA | AMD, Broadcom, Meta, Microsoft, Nvidia, OpenAI; Gen-1 8λ bidirectional single fiber, 200G/direction, ~500m; Gen-2 400G/direction | Formed Mar 2026 | [1×: Damnang] |
| Nvidia | 576 Rubin Ultra GPUs across racks via CPO NVLink switches; NPO and CPO developed in parallel for Feynman | 2027 / 2028 | [1×: Damnang, field experts] |
| Broadcom | LightStream: 1.6T OSFP-LS pluggable, 12.8T NPO-LS, TH6-LS (102.4T with optics); 3.2T VCSEL NPO unveiled Mar | 2026–27 | [1×: Damnang] |
| Marvell | Optics "busiest group"; acquisitions plus optical DSP hiring; multiple prototypes; extending optics to intra-accelerator and accelerator–HBM | Volume target 2028 | [1×: Damnang, field contacts] |
| AMD | Building in-house optical interconnect, starting with MI500 scale-out links; contact would not be surprised by an optics acquisition | 2027 | [1×: Damnang, single industry contact] |

**InP / laser supply**

| Item | Data point | Tag |
|---|---|---|
| Broadcom own InP fab | Sizable fab in Singapore; experts expect ~10x current capacity by 2030 | [1×: Damnang, experts]; Singapore InP capex also in [[Research/2026-09-04 - AVGO - Anthropic Largest XPU Customer FY27 FY28 Roadmap - news]] |
| InP fab expansions industry-wide | Concentrated 2027–28 | [1×: Damnang] |
| Pluggable EML vs CPO lag per lane-speed step | ~1–2 years (400G EML/PD upgrade window 2027–28) | [1×: Damnang] |
| Scale-up light source | Multi-wavelength (8λ OCI) source with precise spacing; fewer qualified makers than high-power single-λ CW | [1×: Damnang] |

**AI optical interconnect revenue model (author's scenarios)**

| Metric | 2026 | 2030 | Tag |
|---|---|---|---|
| Total AI optical interconnect revenue (base) | ~$30.7B | ~$100B | 2030 [1×: Damnang model]; 2026 [est.: $100B − $69.3B, consistent with bear $73.8B ÷ 2.4] |
| Increase 2026→2030 | — | $69.3B | [1×: Damnang model] |
| Share of increase from scale-up | — | ~40% (~$28B) | [1×: Damnang model]; $ [est.] |
| Bear / bull 2030 | — | $73.8B / $135.4B | [1×: Damnang model] |
| Bear vs 2026 | — | 2.4x | [1×: Damnang model] |
| Accelerator shipments | 1.0x | 1.9x | [1×: Damnang model] |
| Scale-out bandwidth per accelerator | 1.0x | 3x | [1×: Damnang model] |
| Accelerators with beyond-rack optical scale-up | 10% | 26% | [1×: Damnang model] |
| Price per port | 1.0x | ~0.5x | [1×: Damnang model] |
| Optical content per accelerator | $2,211 | $3,857 (+~74%) | [1×: Damnang model]; % [est.] |
| Fastest optical-module growth window | — | 2027–28 | [1×: Damnang] |

## Contradiction Check

**[[Theses/AVGO - Broadcom]] — Key Non-consensus Insight on the networking chokepoint (Tomahawk 80–90% merchant share).** Supports and extends it. The new element is laser self-supply. If the Singapore InP fab reaches ~10x by 2030, Broadcom's CPO cost and supply edge widens after 2028 just as Nvidia's chain is capped by its slowest outside layer. This conflicts with the SemiAnalysis read in [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]. That note had Broadcom moving away from its own SPIL FOWLP packaging toward TSMC COUPE and "starting fresh" on grating couplers plus microrings. Damnang instead says Broadcom keeps compounding its proven Mach–Zehnder engine and packaging/fiber-attach process. Both may be partly right: Damnang also says both vendors go through TSMC and SPIL. But the "proven process" advantage the author credits to Broadcom is exactly what SemiAnalysis said was being reset. $sync should not merge the two reads into one claim.

**[[Theses/NVDA - Nvidia]] — Bear Case / roadmap-execution risk.** Challenges. Two structural reasons for Feynman CPO slippage are given. First, multiplicative yield across TSMC, SPIL, Lumentum and Foxconn, with volume set by the slowest layer. Second, the modulator problem: TSMC's microring roadmap reaches 400G only in 2030, so Feynman (2028) needs a two-year pull-in, a different modulator, or more lanes. This adds mechanism to the NVL576 lag view in [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]. It also bears on NVDA's 17 Nov call statement that the CPO roadmap is on schedule. NVDA has no Conviction Triggers section to test.

**[[Theses/LITE - Lumentum]] — Key Non-consensus Insight #2 ("arms dealer" toll on every module) and #3 (SiPh buildout bullish for InP).** Mixed. Supports #3: CPO and NPO basically use InP lasers, and InP fab capacity is called the key supply-chain constraint. Challenges the "regardless of who wins" part of #2 on the switch side: Broadcom makes its own lasers, so outside laser revenue in switch CPO depends on how many Nvidia CPO switches sell. The scale-up side supports LITE's ELS/multi-wavelength positioning, since fewer companies can make precisely spaced multi-wavelength sources and laser pricing power should grow more there than on switches. Post-close under Marvell, Lumentum's Nvidia-chain laser revenue becomes revenue Marvell takes from Nvidia's CPO, which sharpens the neutrality risk already in the thesis.

**[[Theses/COHR - Coherent]] — CLOSE leg (a) (Nvidia rebalancing toward Lumentum) and Bull Case on CPO lasers.** Mildly challenges. Coherent is absent from the author's Nvidia CPO chain (Lumentum is named), and Broadcom's in-house lasers shut Coherent out of the other volume switch CPO platform. The author frames PhotonLink (engines plus lasers plus fiber, for CPO and NPO) as Coherent's hedge against depending on one chip vendor's volume, which fits the ~$20B LTA. Net: evidence-touched toward CLOSE leg (a) only. The DC growth and FCF conjuncts are not addressed, so the trigger is not fired.

**[[Theses/MRVL - Marvell Technology]] — Lumentum acquisition rationale and LOW leg 3 (DSP→LPO share loss).** Supports the acquisition logic. Without lasers, Marvell would face a post-2028 cost and supply gap against Broadcom, and owning Lumentum makes it vertically integrated and gives it the laser content in Nvidia's CPO. Challenges the DSP leg: CPO ports carry no DSP, LPO removes it from 800G modules, and module/DSP share per switch port shrinks as scale-out CPO matures. The author offsets this with accelerator-side growth: OCI plus the Open CPX MSA spread scale-up suppliers more widely, and the market can be larger. The Celestial HIGH/LOW legs get only adjacent colour (prototypes, 2028 volume target) with no tape-out datapoint.

**[[Theses/TSM - Taiwan Semiconductor]] — monopoly durability.** Supports. Every CPO optical engine, Nvidia's or Broadcom's, goes through TSMC (and SPIL), so CPO volume cannot outgrow TSMC capacity. No trigger touch.

**[[Theses/AMD - Advanced Micro Devices]].** Low signal. A single-contact report of in-house optics starting with MI500 scale-out links in 2027 and a possible optics acquisition. No trigger bears on optics.

**Honest read.** The article mostly confirms the vault's existing optical priors: CPO/pluggable coexistence, scale-up as the larger inflection, and InP as the bottleneck. The new, testable elements are the Broadcom ~10x InP claim, the 72% pluggable-share-in-2030 figure, and the $2,211→$3,857 content-per-accelerator path. The reliability claim (0% field failures) is single-sourced. It conflicts with the thin-evidence caution in the 2026-05-31 SemiAnalysis note (15 Bailly switches, ~11 months in a lab) and should not propagate as fact. Disconfirming check: if 400G lanes slip past 2028, or InP substrate supply binds, the model's port-cost halving and volume premises both break at once.

## Source Excerpts

- "Most of the talk in the news and from many experts about CPO being delayed applies to this accelerator side, scale-up CPO."
- "According to industry experts, both Nvidia's and Broadcom's products cut power consumption by at least 44% and as much as 58%."
- "In particular, TSMC's microring roadmap puts 400G in 2030, so for Nvidia's 2028 Feynman to move to 400G lanes, it would have to pull that roadmap in by two years, use a different modulator, or add more lanes."
- "In the model I'll discuss in Section 4, pluggable optics still account for 72% of all scaleout ports in 2030."
- "As a result, Nvidia's CPO volume is set by the capacity of the slowest layer, and the revenue is spread across many companies in the supply chain instead of concentrating in one."
- "This means that no matter whose CPO sells more, the volume goes to these two companies, and no CPO shipments, from anyone, can grow faster than their capacity." (TSMC and SPIL)
- "With lasers, on the other hand, Broadcom makes its own, so outside laser companies' switch CPO revenue has to depend heavily on how many Nvidia CPO switches sell."
- "In fact, according to Broadcom's announcements, it is building a sizable InP fab of its own in Singapore, and I am told experts expect its capacity to reach nearly 10 times today's level by 2030."
- "For Nvidia and Marvell, which do not make lasers, there is no way to close this gap other than securing laser capacity in advance or owning a laser company outright."
- "So when looking at optical component and module companies, it will become more important to watch the size of the new revenue on the accelerator side than the share they lose on the switch side."
- "Even the bear scenario is 2.4 times the 2026 level, so the direction of growth is clear."
