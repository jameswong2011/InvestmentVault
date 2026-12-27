---
date: 2026-12-27
tags: [research, custom-silicon, networking, MRVL, AVGO, NVDA, CRDO]
sector: Custom Silicon & Networking Semiconductors
ticker: MRVL
source: 'https://www.weex.com/news/detail/ai-inference-is-reshaping-the-chip-landscape-mizuho-sees-asic-shipments-overtaking-gpus-next-year-with-broadcom-the-biggest-winner-v74biknemd88nuus311uw3go'
source_type: news
propagated_to: [NVDA, ANT, MRVL, AVGO, CRDO, '2454', LITE, CBRS, TSM, INTC]
---

# AI Inference Is Reshaping the Chip Landscape: Mizuho Sees ASIC Shipments Overtaking GPUs Next Year, With Broadcom the Biggest Winner

## Thesis Delta

Consensus, as carried in the vault, treats the shift from GPUs to custom ASICs as a category tailwind for Marvell: the [[Theses/MRVL - Marvell Technology]] §Bull Case rests on "the custom-silicon category outruns seat churn", and the MRVL log has read North American CSP ASIC growth of +85% in 2027 as support for the custom-silicon mix leg. This source, a WEEX relay credited to laohunote.com of a Mizuho report dated December 23, gives the most explicit version of that category call yet: custom ASIC shipments pass GPU shipments for the first time in 2027, at 54% of AI accelerator units, and Mizuho's own case is above 60% by 2028. But the source does not mention Marvell. Its beneficiaries are Broadcom, Credo, Lumentum and possibly MediaTek. The ramping programs it lists, OpenAI Jalapeño, Google TPU v8i and Max, Apple Baltra, Microsoft Maia and Meta MTIA, are all described as Broadcom programs. Consensus assumes a rising ASIC share lifts the custom-silicon group, including the second-source vendor → this source implies the 2027 unit crossover accrues to the primary design partner and to interconnect suppliers. Marvell's absence from a Mizuho roadmap of the custom-ASIC wave may itself be the signal, a mild negative for [[Theses/MRVL - Marvell Technology]], but only by omission. That MRVL read-through is our inference, not a claim in the source. No MRVL conviction trigger is touched; flag only.

## Summary

WEEX Crypto News republishes a piece credited to laohunote.com on a Mizuho Securities report by a team led by analyst Vijay Rakesh, published December 23 after Mizuho's quarterly conference call on the AI ASIC roadmap. It is relayed, translated press coverage of a sell-side report. The core claim is that as AI moves from training to inference, custom ASICs could pass GPUs in unit shipments for the first time in 2027, reaching 54% of global AI accelerator shipments. Industry experts cited on the call put the ASIC share at about 41% in 2026, 54% in 2027 and 55% in 2028; Mizuho's own forecast is higher, above 60% by 2028. Mizuho expects ASIC shipments to grow 2.6-fold from 2026 to 2028, driven by Google's TPU and by in-house chips from OpenAI and Anthropic. The article warns that ASIC servers deploy chips more densely, so the unit crossover need not mean ASIC servers or ASIC revenue pass GPUs.

The mechanism Mizuho gives is cost. Technology giants are moving workloads onto in-house chips to lower total cost of ownership, and inference decode, which leans on memory bandwidth, suits specialised chips, while Nvidia GPUs keep an edge in compute-heavy training and prefill. That split is drawing attention to disaggregated inference, with Cerebras paired with Nvidia or AMD cited as an example. Mizuho is especially bullish on Jalapeño, the OpenAI–Broadcom inference chip, calling its B0 version a potential "disruptor". B0 is scheduled for 2027 and expected to deliver about 25% better performance per watt than the lower-power A0, which is already in volume shipments. Jalapeño is expected to start at 300 MW in Texas and reach 1.3 GW in 2027, within a 10 GW OpenAI–Broadcom collaboration.

On suppliers, Mizuho expects Google TPU to remain the custom-chip leader. Its 2026 TPU growth is mainly internal; in 2027 and 2028 external deployments of v8 and v9 for Anthropic and OpenAI could exceed internal ones. Broadcom is the biggest winner because it is involved in nearly all major custom programs with external partners that are ramping, and it has six key custom-chip customers with room for more. Mizuho expects OpenAI to become Broadcom's second-largest customer as Jalapeño ramps in 2027, Apple to be the sixth customer at limited initial scale, and Oracle, xAI and Arm as possible later customers. Google added a second supplier only after about eight years with Broadcom, and newer first-generation customers may need three to five years or longer to do the same.

The second-order claim is networking. ASIC racks may hold 1,000 to 9,000 chips against 144 to 576 in GPU racks, and mixed architectures will need several interconnect protocols (NVLink, UALink, NeuronLink). Mizuho says this raises networking hardware value per accelerator, with Broadcom and Credo among the main beneficiaries, and it kept Outperform ratings on both, with targets of $475 and $200. The constraint is advanced packaging: even if TSMC doubles monthly CoWoS capacity from its 2026 level to 260,000 units, Mizuho expects supply constraints could persist through 2028. CoPoS could start as early as the second half of 2028. Marvell is not named anywhere in the article.

## Evidence

All figures are from the WEEX/laohunote relay of the Mizuho report unless marked as vault context. "Experts" means industry experts cited on Mizuho's conference call, as relayed.

| Item | Figure | Provenance |
|---|---|---|
| Mizuho report date | December 23 (year not stated; 2026 inferred) [est.] | [1×: weex.com] |
| ASIC share of AI accelerator shipments, 2026 / 2027 / 2028 | ~41% / 54% / 55% | [1×: experts cited on Mizuho call, via weex.com] |
| Mizuho own ASIC share forecast, 2028 | >60% | [1×: weex.com] |
| ASIC shipment growth, 2026 to 2028 | 2.6-fold | [1×: weex.com] |
| Broadcom-related custom deployments | more than 20 GW in 2027 and 2028 (combined or per year not stated) | [1×: weex.com] |
| Jalapeño B0 specs | 216 GiB HBM4; 15.4 TB/s; 13.4 PFLOPS at MXFP4; 700 W TDP | [1×: weex.com] |
| Some high-end AMD and Nvidia GPUs, TDP | 1,400–2,200 W | [1×: weex.com] |
| Jalapeño B0 TDP vs that GPU range | ~50% of the low end, ~32% of the high end [est.: 700 / 1,400; 700 / 2,200] | [est.] |
| Jalapeño A0 | 550 W TDP; already in volume shipments | [1×: weex.com] |
| Jalapeño B0 performance per watt vs A0 | ~25% better; B0 deployment 2027 | [1×: weex.com] |
| Jalapeño deployment | 300 MW initial in Texas; 1.3 GW in 2027 (~4.3x [est.]) | [1×: weex.com] |
| OpenAI–Broadcom collaboration; OpenAI long-term capacity | 10 GW; potentially >30 GW | [1×: weex.com] |
| Google TPU v8t timing; OCS cluster scale | first half of 2027; ~9,600 TPUs | [1×: weex.com] |
| Broadcom key custom-chip customers | six | [1×: weex.com] |
| Google–Broadcom tie before a second supplier; time for newer customers to add suppliers | ~8 years; three to five years or longer | [1×: weex.com] |
| Broadcom AI revenue, fiscal 2027 / fiscal 2028 | $125 billion (+~115% YoY) / $230 billion (+~84%) | [1×: weex.com] |
| Implied Broadcom AI revenue, fiscal 2026 | ~$58 billion [est.: 125 / 2.15; "~115%" is rounded] | [est.] |
| Chips per rack, GPU vs ASIC | 144 to 576 vs potentially 1,000 to 9,000 | [1×: weex.com] |
| Mizuho ratings and targets | Broadcom Outperform $475; Credo Outperform $200 | [1×: weex.com] |
| TSMC monthly CoWoS capacity if doubled from 2026 | 260,000 units; constraints could persist through 2028 | [1×: weex.com] |
| TSMC CoPoS production | as early as second half of 2028 | [1×: weex.com] |
| MediaTek TPU v9 on Intel EMIB-T | possibly first half of 2028 | [1×: weex.com] |
| Marvell mentions | none | [1×: weex.com] |

Vault context, kept separate from the article:

| Item | Figure | Provenance |
|---|---|---|
| MRVL holding | Medium | Known holdings for this run |
| MRVL conviction / status | medium / active | [[Theses/MRVL - Marvell Technology]] frontmatter |
| Broadcom + MediaTek 2027 CoWoS demand | ~393k wafers; Marvell not mentioned | [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]] |
| North American CSP ASIC vs GPU growth, 2027 | +85% vs ~30% | [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]] |
| Custom ASIC share, Broadcom / Marvell | ~60–70% / ~13–25% | [[Sectors/Custom Silicon & Networking Semiconductors]] |

## What is new versus prior vault coverage

The 2027 ASIC-over-GPU crossover is not new to the vault. The MRVL log for 2026-12-03 records "ASICs > GPUs 2027 chatter" with no attribution to Marvell, and the 2026-12-08 TrendForce note gives ASIC +85% against GPU ~30% server growth in 2027. Mizuho adds the unit-share path, the unit-versus-revenue caveat, and a Broadcom-led beneficiary ranking. On packaging, the DIGITIMES note put 2027 TSMC CoWoS customer demand at 2.165M wafers (~180k a month) against Nomura capacity of ~1.81M; Mizuho now says constraints could persist through 2028 even at 260,000 monthly units. The bases differ (wafers versus "units"), so the figures are not directly comparable.

The omission pattern repeats. The DIGITIMES note recorded that Broadcom and MediaTek were named as ASIC CoWoS consumers and Marvell was not, and logged it as absence of evidence with no lost socket reported. Mizuho's Broadcom program list includes Microsoft Maia, where the MRVL thesis calls Marvell's seat contested, and it names no Trainium design partner. A second such roadmap fits that caution but is still not evidence of a lost socket.

## Contradiction Check

- **[[Theses/MRVL - Marvell Technology]] §Bull Case, opening paragraph**: "Measure attachments on accepted systems, not the percentage growth of captive ASIC units across the industry." Mizuho's 54% is exactly that category measure. By the thesis's own rule, the crossover neither confirms nor breaks the MRVL case; what matters is Marvell attach and seat content on these programs, which the source does not address.
- **[[Theses/MRVL - Marvell Technology]] §Bull Case, core thesis**: "the custom-silicon category outruns seat churn". The category leg is supported by 2.6-fold ASIC shipment growth from 2026 to 2028. The seat leg is untested, and the beneficiary ranking points to Broadcom.
- **[[Theses/MRVL - Marvell Technology]] §Key Non-consensus Insights #1**: "individual seats churn (T3 lost, Maia contested) even while the category compounds." Broadcom's presence in nearly all major ramping programs, and a three-to-five-year lag before newer customers add suppliers, fits a durable but slow-opening second seat. Nothing here names Marvell.
- **[[Theses/MRVL - Marvell Technology]] §Key Non-consensus Insights #3 and §Outstanding Questions #4**: Trainium 4 and d-Matrix Raptor adopting NVLink Fusion supports NVLink Fusion as a cross-architecture bridge. Marvell is not named, so this is context only.
- **[[Theses/MRVL - Marvell Technology]] §Risks, "MediaTek entrenching in Google custom-silicon blocks (added 2026-11-29)"**: Mizuho says MediaTek may win some Google TPU orders and may use EMIB-T for TPU v9 in the first half of 2028, the same timing as DIGITIMES. Mildly consistent; Marvell's Google role is not discussed.
- **[[Theses/MRVL - Marvell Technology]] §Conviction Triggers**: no touch. None of the HIGH, LOW or CLOSE legs is addressed by a unit-share forecast that does not name Marvell. No conviction or status change is proposed.
- **[[Theses/AVGO - Broadcom]]**: supports. Broadcom is the biggest beneficiary, with AI revenue of $125 billion in fiscal 2027 and $230 billion in fiscal 2028. The bear-side qualifier is financing: [[Research/2026-12-22 - ANT AVGO MRVL NBIS - OpenAI Lenders Demand Shorter Repayment Periods and Stricter Terms - news]] reports Broadcom backing most of the Jalapeño deployment.
- **[[Theses/CRDO - Credo Technology]]**: supports the demand backdrop; Credo is named a main networking beneficiary. None of its §Conviction Triggers legs is addressed.
- **[[Theses/NVDA - Nvidia]]**: mixed. GPUs lose unit share but keep training and prefill, and unit share is not revenue share. NVLink Fusion adoption by ASIC programs keeps Nvidia's fabric in mixed systems.
- **Other theses**: [[Theses/2454 - MediaTek]], [[Theses/LITE - Lumentum]], [[Theses/CBRS - Cerebras Systems]], [[Theses/TSM - Taiwan Semiconductor]], [[Theses/INTC - Intel]], [[Theses/ANT - Anthropic]].
- **Sectors and macro**: [[Sectors/Custom Silicon & Networking Semiconductors]], [[Sectors/Compute & AI Compute Accelerators]], [[Sectors/Optical Networking & Photonics]], [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]]; [[Macro & Technology/CoWoS-to-CoPoS Panel-Level Packaging Transition]], [[Macro & Technology/AI Supply-Demand Considerations to 2030]].

## Source caveats

- Third-hand relay of a Mizuho report; the report itself was not seen.
- The year of "December 23" is not stated.
- "More than 20 GW in 2027 and 2028" does not say whether the figure is combined across both years.

## Source Excerpts

> "The team said custom ASIC shipments could exceed GPU shipments for the first time in 2027, accounting for 54% of global AI accelerator shipments."

> "According to industry experts cited on Mizuho's conference call, custom ASICs are expected to rise from about 41% of AI accelerator shipments in 2026 to 54% in 2027 and 55% in 2028."

> "The forecast is also about chip shipment volumes; it does not mean that ASIC market revenue will exceed GPU revenue next year."

> "Mizuho said Broadcom is involved in nearly all major custom chip programs with external partners that are ramping up, including OpenAI's Jalapeño, Google's TPU v8i and Max, Apple's Baltra, Microsoft's Maia, and multiple generations of Meta's MTIA chips."

> "GPU racks typically hold 144 to 576 chips, compared with a potential 1,000 to 9,000 chips in ASIC racks."

> "Mizuho believes this will increase the value of networking hardware per AI accelerator, with Broadcom and Credo among the main beneficiaries."

> "Mizuho expects that even if TSMC doubles its monthly CoWoS capacity from its 2026 level to 260,000 units, supply constraints could persist through 2028."
