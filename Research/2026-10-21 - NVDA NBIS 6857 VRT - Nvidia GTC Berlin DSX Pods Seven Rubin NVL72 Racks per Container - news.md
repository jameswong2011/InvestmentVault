---
date: 2026-10-21
tags: [research, Semiconductors, Compute & AI Compute Accelerators, Neoclouds & GPU-as-a-Service, NVDA, NBIS, 6857, VRT]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.nextplatform.com/control/2026/10/21/huang-shrugs-off-protestors-to-kick-off-gtc-berlin-with-dsx-pods-robots/5304447'
source_type: news
propagated_to: ['NVDA', 'NBIS', '6857']
---

<!-- vault_filename: 2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news.md -->

# Huang Shrugs Off Protestors to Kick Off GTC Berlin with DSX Pods, Robots

## Thesis Delta

Consensus treats Nvidia's revenue as a function of GPU supply (CoWoS, HBM, wafers) and treats the gap between GPU sell-in and powered, token-producing capacity as the customer's problem. At GTC Berlin on 21 October 2026 Huang made that gap Nvidia's problem in public: by his own arithmetic a 1 GW campus costs about $50B and is expected to earn about $40B a year, so a three-month delay forfeits about $10B, and the DSX Pod is meant to cut arrival-to-tokens from roughly four to five months to about one month. The read for [[Theses/NVDA - Nvidia]] is that Nvidia now openly accepts that idle, uninstalled GPUs at customer sites are a demand risk. That is the same idle-inventory channel that [[Research/2026-10-20 - NVDA NBIS - AWS Early Rack Receipt Buys GB300 Racks Then Waits for Power - news]] documented. The fix arrives in early 2027 and goes through partners, so it does nothing for the current quarter's idle inventory. For [[Theses/NBIS - Nebius Group]] the non-consensus angle runs the other way: if factory-integrated Rubin pods make install labour and integration time a commodity, part of the neocloud speed-to-tokens premium moves from operator know-how to whoever owns energised, permitted megawatts. That raises the value of NBIS's powered sites and lowers the value of its integration skill. Conviction-trigger touch: none (no Rubin allocation print, no NBIS contracted-power print); flag only, conviction and status unchanged.

## Summary

The Next Platform's write-up (21 October 2026) presents the DSX Pod as the hardware highlight of a keynote that was mostly about reassuring Europe that it has a future in AI, with plenty of name-checking of partners like Schneider Electric and Siemens. The Pod is a containerised version of Nvidia's existing DSX reference architecture. Per Nvidia's keynote video, seven liquid-cooled Vera Rubin NVL72 compute racks, linked by 17 km of Spectrum-X cabling, make up one Vera Rubin DSX Pod. Each Pod is integrated, fully cabled and factory tested, then shipped in transportable containers, and the design uses dry cooling rather than evaporative cooling plus 800 V DC power delivery. The author points out that none of these parts is new, since all of them already sit in the standard DSX architecture. What is new is that Nvidia is now going after the deployment and supply-chain friction that data-centre operators face. The article ties this to an earlier Next Platform report on TeraWulf's Lake Mariner site near Buffalo, where nearly half of the 1,800 on-site trades are electricians and labour shortages bite before GPU or DRAM shortages do.

The argument rests on Huang's economics. He said that even at today's unheard-of production scale, systems arriving on site still need "months and months of assembly". Building, burning in and qualifying everything inside the supply chain before shipping would sharply cut cabling and on-site work. Just as important, he said, it would reduce "the amount of idle computing" sitting in customers' data centres. A 1 GW data centre costs about $50B, and operators expect about $40B of revenue from it. A three-month delay therefore means missing about $10B of revenue, which Huang said "will make anybody anxious". Nvidia's estimate is that arrival-to-token time falls from "four to five months down to about a month". The partner logos on the slide included Schneider Electric, "Vertiz" (almost certainly Vertiv), HPE, Lenovo and Dell, and Nvidia's statement says it will work with them and others "to deliver DSX POD AI factories worldwide in early 2027."

The rest of the keynote covered robotics, supply chain and policy. Nvidia announced a reference humanoid, the Agile One SN, under its Isaac platform: 1.4 m tall, with five-finger tactile hands, 2,070 FP4 TFLOPS of onboard compute and 128 GB of unified memory, available pre-assembled in the first quarter of next year. It also announced a capacity push with Amkor, IBIDEN, KYEC, Samsung Electro-Mechanics, SPIL and Unimicron across substrates, advanced packaging, test and optical engines. Samsung Electro-Mechanics joins Nvidia's substrate supply chain with immediate capacity from South Korea. Nvidia expects its total semiconductor test capacity to double from calendar 2026 to 2027, with buildouts in the US, Taiwan and Singapore. SPIL's optical-engine capacity for co-packaged optics in Taiwan targets 15x by mid-2027 and another doubling by end-2028. The author notes it is unclear where moving existing capacity into Nvidia's ecosystem leaves other silicon suppliers. Huang repeated his 1,000,000x AI performance gain over ten years against Moore's Law's roughly 100x. He also highlighted European DSX users that rely on liquid cooling and dry coolers to cut water and power use, against wider European pushback on data centres. Protesters, thought to be from Greenpeace, interrupted the keynote early on, citing environmental damage and reports of Nvidia technology in Russian drones.

ServeTheHome (Ryan Smith, same day) adds structural detail that changes the commercial reading. Nvidia will not build or sell DSX Pods. The Pod is a reference design for direct customers and partners, with a partner list including Gigabyte, HPE, Dell, Delta and QCT, and first partner deliveries expected in early 2027. STH suspects a 40 ft container (Nvidia has not confirmed the size) and rates each Pod at 25 EFLOPS of AI inference. A Pod can be installed within 14 days, but it is not self-contained: it still needs site power, networking and a larger cooling plant. Because it uses a standard intermodal box, it can travel by truck rather than heavy rail. STH also puts numbers on the supply-chain targets: substrate capacity up 2.5x over three years (IBIDEN, SEMCO, Unimicron), Amkor interposer wafers up 4x by end-2028, KYEC test capacity up 2x by 2027, and SPIL CPO optical engines up 15x and then 30x by end-2028. The software headline was the OpenShell secure-agent reference architecture, which uses Rubin for reasoning, Vera CPUs for agent execution and BlueField-4 as the hardware enforcement point. DGX Spark Sync Cluster Assistant now supports clusters of eight units.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| DSX Pod composition | **7** liquid-cooled Vera Rubin NVL72 racks + networking, cooling, management per container | [2 sources: nextplatform.com, servethehome.com] |
| Spectrum-X cabling per Pod | **17 km** (keynote video); Huang's spoken line says "17,000 kilometers", which looks like a slip | [1×: nextplatform.com] |
| Inference compute per Pod | **~25 EFLOPS** AI inference | [1×: servethehome.com] |
| Implied GPUs per Pod | 7 × 72 = **504** Rubin GPUs | [est.] |
| Container size | Unconfirmed; STH suspects **40 ft** intermodal | [1×: servethehome.com] |
| Install time | **14 days** after delivery vs months on-site | [1×: servethehome.com] |
| Arrival-to-tokens | **~4–5 months → ~1 month** (Nvidia estimate, "we think") | [1×: nextplatform.com, Huang] |
| 1 GW campus capex | **~$50B** | [1×: nextplatform.com, Huang] |
| 1 GW expected revenue | **~$40B** (read as annual; implied by the $10B per quarter delay maths) | [1×: nextplatform.com, Huang; est.] |
| Cost of a 3-month delay | **~$10B** forgone revenue | [1×: nextplatform.com, Huang] |
| Power / cooling design | **800 V DC**; dry cooling (non-evaporative) | [2 sources] |
| Availability | Partners deliver worldwide from **early 2027**; Nvidia does not build or sell Pods | [2 sources] |
| Named partners | Schneider, "Vertiz" (likely Vertiv), HPE, Lenovo, Dell (NP); Gigabyte, HPE, Dell, Delta, QCT (STH) | [2 sources] |
| Lake Mariner (TeraWulf) labour | ~**half** of **1,800** on-site trades are electricians | [1×: nextplatform.com] |
| Substrate capacity | **2.5x** over three years — IBIDEN, SEMCO, Unimicron; SEMCO adds immediate Korea capacity | [2 sources] |
| Advanced packaging | Amkor interposer wafers **4x** by end-2028 | [1×: servethehome.com] |
| Test capacity | Nvidia total test capacity **2x** CY2026→CY2027 (US, Taiwan, Singapore); KYEC named | [2 sources] |
| CPO optical engines (SPIL, Taiwan) | **15x** by mid-2027; **30x** (another doubling) by end-2028 | [2 sources] |
| Agile One SN humanoid | 1.4 m; **2,070** FP4 TFLOPS; **128 GB** unified memory; Q1 2027 | [1×: nextplatform.com] |
| AI performance claim | **1,000,000x** in 10 years vs Moore's Law ~100x | [1×: nextplatform.com, Huang] |

Vault links: [[Theses/NVDA - Nvidia]] (primary), [[Theses/NBIS - Nebius Group]], [[Theses/6857 - Advantest]] (test-capacity doubling), [[Theses/VRT - Vertiv Holdings]] (not held; logo-slide partner), sectors [[Sectors/Compute & AI Compute Accelerators]], [[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/Data Center Power & Cooling]], [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]], [[Sectors/Optical Networking & Photonics]], macro [[Macro & Technology/800VDC Adoption]], [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]], [[Macro & Technology/Humanoid Robotics Supply Chain]]. Related prior notes: [[Research/2026-10-20 - NVDA NBIS - AWS Early Rack Receipt Buys GB300 Racks Then Waits for Power - news]], [[Research/2026-10-18 - NBIS NVDA CRWV - Microsoft Cancels Nscale Loughton on UK Grid Delay IPO Risk - news]], [[Research/2026-10-13 - NVDA - Vera Rubin OCP MGX 1.2 and Vera CPU Racks Shipping - news]], [[Research/2026-09-30 - NVDA - SEMCO FC-BGA Customer Backed Buildout - news]], [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]].

## Contradiction Check

**[[Theses/NVDA - Nvidia]], Conviction Triggers and the revenue-leads-deployment question.** The 21 October Insight Surface Scan flagged that Nvidia's revenue runs ahead of physical deployment. Huang's keynote supports that concern rather than easing it. Nvidia's CEO says out loud that customer sites carry months of idle compute and that a quarter's delay costs a 1 GW operator about $10B, and the AWS Early Rack Receipt note shows the same pattern from the buyer's side. This **challenges** any thesis wording that treats sell-in as a clean demand proxy. The DSX Pod is the remedy, but it is a partner reference design shipping from early 2027, so it shortens the sell-in-to-tokens lag for Rubin builds and does nothing for GB300 inventory already waiting for power. One source claim cuts the other way. If arrival-to-tokens really drops to about a month, Nvidia's customers earn on their capex sooner, which supports reorder cadence through 2027, so this is a timing risk and not a demand-collapse signal. The 1M-times performance line and the humanoid are low-signal for the thesis. Nvidia does not sell the Pods, so there is no new revenue line: the economics stay in GPU and networking sell-in, with Spectrum-X attach (17 km per Pod) as the one mix detail worth tracking.

**[[Theses/NVDA - Nvidia]], supply constraint.** The supply-chain targets (substrate 2.5x, interposer 4x, test 2x, CPO engines 15–30x) **support** the view that Nvidia is planning for continued growth through 2028. They also show where it sees bottlenecks: substrates and optical engines, not just CoWoS. SEMCO joining the substrate chain with immediate capacity is consistent with [[Research/2026-09-30 - NVDA - SEMCO FC-BGA Customer Backed Buildout - news]]. Whether IBIDEN and Unimicron are capacity-constrained into Rubin, as the brief asked, is not answered by either source.

**[[Theses/NBIS - Nebius Group]], energisation edge.** The 21 October scan dated NBIS's energisation edge as lasting until roughly a Q4 2028 surplus. DSX Pods do not create power. Both sources say a Pod still needs site power, networking and a cooling plant, which is the scarce input in the Nscale Loughton cancellation and the AWS power wait. So the scarce-megawatt part of the NBIS edge is **intact or strengthened**. What the Pod commoditises is the integration and install layer, which is part of how neoclouds beat hyperscalers on time-to-tokens. This is a **mild challenge** to any NBIS insight built on build-speed execution, and it gives a tailwind to operators with energised shells but thin integration teams. Net for NBIS: power ownership matters more, integration skill less. That reading is an inference, not a source claim.

**[[Theses/6857 - Advantest]].** Nvidia's plan to double test capacity from 2026 to 2027, plus 15–30x CPO optical-engine capacity, supports tester demand and fits the silicon-photonics test readiness in the 16 October note. Neither source names a tester vendor, so this remains a weak, inferred link.

**[[Theses/VRT - Vertiv Holdings]] (not held).** Only a logo on a slide, rendered "Vertiz", and STH's partner list omits Vertiv. No commercial role is confirmed, so we should treat it as unverified.

Caveats: every economic figure comes from Huang alone; the 17 km vs 17,000 km discrepancy is unresolved; container size and the first named customers are unconfirmed; and "14 days" and "about a month" are marketing estimates, not contractual terms. Action for `$sync`: Log entries on NVDA and NBIS, with sector Recent Research on Compute & AI Compute Accelerators and Neoclouds & GPU-as-a-Service; no conviction or status change.

## Source Excerpts

> "By moving this into the supply chain the amount of idle computing, the amount of idle computing that's going to be sitting inside at your datacenters will reduce dramatically." (Huang, via The Next Platform)

> "By moving this into the supply chain, the speed by which we can turn on go from installation, arrival of computing, to production of tokens, will go from We think something along the lines of four to five months down to about a month." (Huang)

> "Seven liquid-cooled compute racks connected with 17 kilometers of Spectrum X cables form a Vera Rubin DSX pod. Vera Rubin DSX pods are integrated, fully cabled, and factory tested, then delivered in transportable containers." (Nvidia keynote video)

> "NVIDIA will not build or sell DSX PODs itself." (ServeTheHome)

> "The expansion targets an increase of 15x by mid-2027, with aims for another doubling by the end of 2028." (Nvidia on SPIL optical engines)

Also reported by: https://www.servethehome.com/nvidia-gtc-berlin-2026-nvidia-intros-dsx-pods-and-more/ (Ryan Smith, 21 October 2026; used above for the container, 25 EFLOPS, 14-day install, partner list and quantified supply-chain targets).
