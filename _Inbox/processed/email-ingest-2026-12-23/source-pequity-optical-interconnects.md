---
title: 'Expert Call | AI Optical Interconnects: NPO Ramps, OCS Supply Bottlenecks, and AOI’s AWS Deal'
source: 'https://pequityresearch.substack.com/p/expert-call-ai-optical-interconnects'
publication: P Equity Research (Substack)
published: 2026-12-11
gmail_id: 1a29bf4956722353
source_words: 7626
access: free full text
---

Please be advised, expert transmitted information may not be entirely accurate. Discretion is advised.

## Questions:

- Market rumors say NVIDIA has formally placed an NPO order, with a first batch of 5 million units and more to follow. Is this true? Roughly what are the suppliers’ shares?

- Roughly what are Innolight’s and Eoptolink’s supply shares at NVIDIA? Can it be understood that Innolight designs, defines and produces on its own, while Eoptolink does contract manufacturing using NVIDIA’s design?

- How does Tianfu participate in NPO? Does it participate via Fabrinet? Roughly what share of NVIDIA’s NPO demand might it have in the future?

- Looking at NPO demand, how large is next year’s industry-wide demand? Of the previously mentioned 20 million units of demand, how much do NVIDIA, Google and other vendors each account for?

- Demand is about 20 million units, but actual supply may be only 5 million. What factors mainly constrain it? If only 5 million can be delivered, how much can be delivered to NVIDIA, Google and other customers respectively?

- Why do about 1 million Rubin Ultra units correspond to about 1.5 million NPO units? Dividing 14.4T per card by 3.2T gives 4.5, so why is it not actually fully configured with 4 to 5 units? Is NVIDIA unwilling to configure them because the cost is too high?

- Since actual deployment is not that high, why did NVIDIA place such a large order? Was the earlier 20 million units demand for next year or multi-year demand? How much demand will truly land next year and be deployed alongside GPUs or ASICs?

- CPO has recently suffered technical delays, so in principle NPO usage should increase. Why has next year’s actual shipment expectation still not been revised up noticeably? Is NVIDIA’s recent 5-million-unit order incremental to the original expectation of 5 to 7 million units? What does this order mean for the industry?

- Roughly how many NPO units can Innolight ship continuously next year? How many can Eoptolink ship? Besides these two, which vendors supply the remainder?

- There was earlier news that Innolight and Eoptolink have basically taken all of Tower’s silicon photonics PIC capacity for NPO. Is that true? If Innolight’s 30,000 wafers account for about 40%, is Tower’s total capacity about 70,000 to 80,000 wafers?

- What are the competitive landscape and market prospects of the NPO route versus the 3.2T pluggable module route? Are the several million NPO units actually shipped next year all 3.2T specification?

- Why did NVIDIA choose an integrated light source? Does the integrated solution have heat dissipation problems? Of the roughly 5 million units actually shipped next year, how many are on the GPU side and how many on the switch side, and how many use integrated versus external light sources?

- Has the recent demand expectation for OCS changed? How much incremental demand will Google’s next-year demand and the 6D Torus architecture bring respectively?

- What is the penetration of Google OCS in Scale-Up or Scale-Out scenarios? We understand Scale-Out penetration may be only about 5%; does the calculation of 50,000 units of demand use this penetration?

- Has NVIDIA’s OCS demand changed recently? What network architecture does the 2028 demand of 200,000 units correspond to, and what is the GPU-to-OCS ratio?

- With about 50,000 units of OCS demand from Google and several thousand from NVIDIA next year, can industry supply capacity keep up? Can Google’s 50,000 units of demand ultimately be fully delivered?

- Is Calient developing OCS with Guangku Technology as contract manufacturer? Does it have a chance to enter Google’s supply chain?

- From the perspective of industry momentum and demand growth, are OCS’s future prospects still good?

- AOI’s new long-term agreement has a minimum scale of USD 2.2 billion and a maximum of possibly about USD 10 billion. Is the agreement in line with or above expectations? What do USD 10 billion and USD 2.2 billion respectively represent?

- Is this long-term agreement hard-binding? If AOI cannot deliver, or AWS demand falls and it no longer buys that many products, is there any liability for breach?

- AOI’s North American domestic capacity still appears small. Does the agreement stipulate a North American production ratio? Is its goal of reaching monthly capacity of 1 million units by the end of 2027 reliable?

- What have been the main reasons AOI’s capacity has repeatedly fallen short of expectations historically? Is the problem mainly expansion, or process and engineering capability?

- What is the status of AOI’s laser business? What stage are high-power CW light sources and low-power CW light sources each at, and when might external sales become possible?

- Why did AOI sign such a large indium phosphide supply agreement? Does this mean it will produce hundreds of millions of optical chips next year? Was the earlier 20 to 30 million units output or capacity, and what is the expansion pace over the next two years?

- What are the current expectations for FCC policy? Will this policy have a fatal impact on mainland China optical communication component companies?

## Summary:

## NPO (Near-Packaged Optics) Demand & Supply

- NVIDIA order & ramp: Placed a 5-million-unit first-batch NPO order (toward 10M initial guidance and up to 25M multi-year demand) mainly for Rubin Ultra in H2 2027, though multi-year demand is not a single-year shipment and no vendor can supply >5M units/year at scale.

- 2027 vs. 2028 market scale: Industry demand guidance reaches ~20M units next year, but actual shipments will likely hit ~5M (5–6M deployed across racks) due to Beta-stage testing, tight NPO packaging, and silicon photonics wafer bottlenecks before scaling to ~15–25M in 2028.

- Customer mix & GPU ratio: Next year’s demand is led by NVIDIA (~5M order; ~1.5M actual Rubin Ultra shipments at ~1:1.5 card-to-NPO ratio rather than theoretical 4.5x due to >$1,000/unit optical engine cost), Google (~4M demand; ~1.2–1.5M actual), AWS (~4M), ByteDance/Alibaba/Tencent (~1.5–2M combined), Meta (~2M), Oracle (~1.5M), and Microsoft (~1–1.5M).

- Architecture & light source split: NPO targets Scale-Up interconnects (replacing intra-rack copper) mostly at 3.2T (6.4T converted as two 3.2T equivalents), with ~5M next-year shipments split roughly ~3M switch-side/external light source and ~2M GPU-side/integrated light source (cutting CW laser power from ~200–300 mW to ~120–150 mW).

## NPO Suppliers & Foundry Capacity

- Innolight: Designs its own silicon photonics chip and handles NPO packaging using ~30k reserved 12-inch wafers at Tower (~150 chips/wafer), positioning for up to ~70% early share (normalizing toward ~50% long-term) and ~3M actual shipments next year.

- Eoptolink: Relies on ODM packaging of NVIDIA’s silicon photonics chip plus external supply (NVIDIA, Xihe) due to weaker in-house SiPh, targeting up to ~30% long-term share with next-year shipments likely ≤1M units.

- Tianfu & Fabrinet: Tianfu transitions from supplying 800G/1.6T optical engines via Fabrinet to direct Mellanox-design optical engine supply plus FAU components for Fabrinet, capping Tianfu at ≤15% long-term NVIDIA share with minimal or no complete NPO shipments next year.

- Coherent & foundry allocation: Coherent (in NVIDIA/Google chains) targets up to ~1M units next year with ~500K–700K expected actuals alongside Lumentum, AOI, Guangku, and Calient, while Tower’s ~70–80k total 12-inch wafer capacity is split ~65% to Innolight (~40%) and Eoptolink (~20–25%) combined.

## OCS (Optical Circuit Switch) Outlook

- Google demand & architecture: 2027 OCS demand rises above 50,000 units (up from ~40,000) as TPU shipments jump from ~4M to ~8.5–10M (including ~$40B Anthropic order) and small-scale 6D Torus adds several thousand units, driven mainly by Scale-Up rather than 5% traditional Scale-Out assumptions.

- NVIDIA & broader adoption: NVIDIA stays at ~2,000 prototype units next year (Lumentum, Coherent, Decolight) ahead of a 200,000-unit master order for 2028 Feynman (72-port, 36:1 card ratio; ~60–70k actual year-one deployment), alongside Company H’s 960 super-node tendering and evaluations by Oracle, Meta, ByteDance, and Alibaba.

- Supply constraints: Supply remains tight as Google phases out its ~10k/yr (rising to ~14k) 128-port in-house units in favor of external vendors; Lumentum targets 15k–20k units (~40% Google share), Coherent ≥5k, Decolight ~3k–4k, and Calient/Guangku (320-port) is not yet formally qualified.

## AOI Long-Term Agreement, Lasers & InP Supply

- AWS contract & execution: Framework agreement with AWS carries a $2.2B base floor and up to ~$10B total AWS purchase scale (~20–25% of AWS’s >20M 800G demand next year, or ~5M units / ~$1.5B), with no prepayment or breach penalties and ~30% U.S. supply share by end-2027; 800G shipments rose from ~40k in Q2 to ~150–160k in Q3 and >400k expected in Q4, though year-end monthly capacity guidance was cut from 650k to 500k (making 1M/month by end-2027 uncertain).

- Laser & optical chip roadmap: Lower labor intensity favors AOI’s North American MOCVD/cleaning expansion, with optical chip capacity at ~20–30M units/yr today (targeting ~50M next year, ~100–150M the year after, and 300–500M long-term); 70 mW and 100 mW low-power CW lasers are currently produced for internal module use (potentially sold to AWS later), while 400 mW high-power CW lasers (benchmarked against Coherent) sample in Q3 2027 with surplus external sales unlikely before 2028.

- Indium phosphide (InP) stockpiling: Signed a 5-year supply agreement with Yunnan Germanium’s Yunnan Xinyao unit for 180,000 4-inch InP substrates per year (900,000 total; ~$194M–$200M for 2027) to hedge against potential Chinese dual-use export controls, building a 3–4 year inventory buffer rather than consuming all wafers immediately.

## U.S. FCC Optical Policy Outlook

- Timeline & exemptions: Expected between December 2026 and Q1 2027 to impose certification restrictions on non-North American vendors entering the U.S. market, likely carving out exemptions for lower-rate products (such as 800G and 1.6T, focusing tighter rules on next-gen 3.2T) or modules exceeding a 65% North American/U.S. component BOM threshold.

- Supply chain impact: Because electrical chips (DSP, TIA, Driver) and optical chips (lasers, detectors) account for >70% of module BOM value, a >65% North American sourcing rule would severely restrict mainland Chinese optical chips in U.S. data centers while leaving passive components (FAUs, lenses, isolators, filters) largely unaffected due to low BOM share and lack of overseas substitutes.

Expert: N/A

Date: November 26, 2026

Content below is translated with the use of Claude AI. Inconsistencies may appear

## Transcript

Q1: Market rumors say NVIDIA has formally placed an NPO order, with a first batch of 5 million units and more to follow. Is this true? Roughly what are the suppliers’ shares?

A: NVIDIA has indeed placed an order against next year’s demand. However, the order represents total demand and has not been explicitly allocated to specific supply volumes by supplier. Judging by the vendors that are already running actual tests at NVIDIA and have built up corresponding capacity, Innolight and Eoptolink (Xinyisheng) are definitely the main suppliers.

NVIDIA earliest gave demand guidance of 10 million units, and total demand could eventually reach 25 million units. The current 5 million is a first-batch order, mainly to support the launch of Rubin Ultra in the second half of 2027, with up to another 20 million units of demand possibly added later. However, this demand will not all be issued within one year, because NVIDIA’s NPO is still in the development and testing stage, and no vendor has the capability to supply at large scale, i.e., more than 5 million units per year.

Q2: Roughly what are Innolight’s and Eoptolink’s supply shares at NVIDIA? Can it be understood that Innolight designs, defines and produces on its own, while Eoptolink does contract manufacturing using NVIDIA’s design?

A: After NVIDIA provides the specifications, Innolight develops and designs on its own, mainly because Innolight has strong silicon photonics chip design capability as well as NPO advanced packaging capability and resources. Innolight’s share is expected to be higher in the future, with a long-term actual share of about 50%. The market rumor of 70% probably does not account for other suppliers, including potential suppliers such as Tianfu and Fabrinet; these vendors are also within NVIDIA’s supply chain, just with somewhat later shipment timing.

In the early 5-million-unit order, Innolight is likely to obtain a higher share, even up to 70%; but in the long run, within NVIDIA’s total demand of 25 million units, Innolight’s share will be more balanced and may fall to about 50%. Eoptolink’s in-house silicon photonics capability is currently relatively weak. NVIDIA has its own silicon photonics chip for NPO products, which may later be handed to Eoptolink for ODM contract manufacturing. Eoptolink’s future share in NVIDIA’s supply chain could reach 30% at most.

The core difference lies in the chip. NVIDIA’s specification requirements for Innolight and Eoptolink are the same: both require an integrated light source, 3.2T rate and the same interface. Innolight packages based on its own silicon photonics chip, while Eoptolink packages based on the silicon photonics chip designed by NVIDIA; this is the main difference.

Q3: How does Tianfu participate in NPO? Does it participate via Fabrinet? Roughly what share of NVIDIA’s NPO demand might it have in the future?

A: In the past, for NVIDIA’s in-house 800G and 1.6T optical modules, Tianfu handled optical engine contract manufacturing and then passed them to Fabrinet to assemble the modules, which is why more than 50% of Tianfu’s revenue in its financial reports came from Fabrinet. In the NPO era, optical modules are no longer used; optical engines are used instead. Tianfu is currently also working with NVIDIA’s in-house solution, i.e., directly contract-manufacturing optical engines per the Mellanox design, and may in the future bypass Fabrinet and supply NVIDIA directly.

Part of Mellanox’s orders are also handled by Fabrinet for optical engine contract manufacturing, so future orders will be split between Tianfu and Fabrinet. When Fabrinet packages optical engines, the FAU is still purchased from Tianfu. Therefore, in the NPO optical engine space, Tianfu can on one hand directly supply optical engines and on the other supply FAU components to Fabrinet. However, Tianfu’s capability and capacity in active packaging are relatively small, and its share of NVIDIA supply may be at most 15% in the future; it does not even have shipment capability at present and may still lack it in 2027.

Q4: Looking at NPO demand, how large is next year’s industry-wide demand? Of the previously mentioned 20 million units of demand, how much do NVIDIA, Google and other vendors each account for?

A: Purely from customer demand guidance, next year’s demand could even reach 20 million units, which is extremely large. But given the actual development and testing progress of NPO, ramp-up will only start in the second half of next year, and final actual shipments are expected at about 5 million units. NVIDIA’s 5 million units of demand also cannot be fully delivered in the second half of next year, because this NPO mainly supports Rubin Ultra, which itself only starts shipping in the second half of next year.

Rubin Ultra shipments may be only about 1 million units, with the NPO actually needed being about 1.5 million units, so the 5-million-unit order will not be delivered in one go in the second half of next year. By 2028, the NPO industry is generally expected to enter large-scale ramp-up, with volume potentially reaching 15 to 20 million units.

Currently all NPO supports next-generation AI chips, including NVIDIA’s Rubin, Google’s TPU V9, AWS Trainium, and Microsoft’s and Meta’s in-house ASICs. The largest demand is from NVIDIA, whose 5 million units is clearly higher than previously expected, because NVIDIA’s CPO ramp has been difficult and more orders have shifted to NPO. Next are Google and AWS, with demand of about 4 million units each next year; Meta about 2 million, Oracle about 1.5 million, and Microsoft about 1 to 1.5 million. Microsoft’s demand is smaller mainly because its ASIC progress is relatively slow.

By 2028, each player’s demand is expected to reach the 4 to 5 million unit level. Currently those above 4 million are mainly NVIDIA, Google and AWS, while Meta, Oracle and Microsoft are at the 1 to 2 million level. In addition, the mainland China market must be considered: ByteDance, Alibaba and Tencent combined also have purchasing scale of 1.5 to 2 million units next year.

Q5: Demand is about 20 million units, but actual supply may be only 5 million. What factors mainly constrain it? If only 5 million can be delivered, how much can be delivered to NVIDIA, Google and other customers respectively?

A: The main constraints come from NPO packaging processes and silicon photonics chip supply capacity; both are tight. 5 million units is a fairly realistic actual deliverable volume, but demand is very strong. NPO is currently still in the Beta-stage sample-testing period and has not even formed a Production volume-manufacturing version; the design is still being optimized and adjusted continuously and the final solution has not been fixed, so volume production is not possible.

Even if NVIDIA has placed a 5-million-unit order, given that Rubin Ultra ships about 1 million units next year, its actual NPO shipments would be only about 1.5 million. Google’s actual deployment can basically reach 1.2 to 1.5 million units. Google’s TPU V9 has been delayed at the wafer end and was recently redesigned, so actual deployment will not necessarily be completed in one go at the 4-million-unit demand level. In addition, Google has a 2.4T lite coherent solution that will divert some NPO demand; how the two solutions are ultimately proportioned depends on their respective volume-production timing and costs. Other vendors’ progress will only be slower than Google’s and NVIDIA’s. Therefore, although leading players will begin to ramp in the second half of 2027, it will be hard to reach the market-expected scale of 10 to 20 million units.

Q6: Why do about 1 million Rubin Ultra units correspond to about 1.5 million NPO units? Dividing 14.4T per card by 3.2T gives 4.5, so why is it not actually fully configured with 4 to 5 units? Is NVIDIA unwilling to configure them because the cost is too high?

A: Rubin Ultra may ship at most 1 million units in the second half of next year, and 1 million units naturally will not need 5 million NPO. NPO is currently deployed near the Rubin compute side, and the actual ratio is basically about 1:1.5, with some future versions possibly configured at 1:1, so the calculated upper limit is about 1.5 million units.

Calculated on full bandwidth, 14.4T per card divided by 3.2T does equal 4.5, but it will not actually be fully configured, because full configuration is very expensive. One optical engine sells for basically more than USD 1,000, so configuring 4.5 optical engines per card means about USD 4,500 of optical interconnect cost, which many customers find hard to bear. It is not that NVIDIA is unwilling to configure them; the actual ratio has to be determined by network architecture and cost. Only the very top-tier architectures may consider a higher configuration, and NVIDIA also has other solutions that divert some demand, so the actual configured quantity will not be that high.

Q7: Since actual deployment is not that high, why did NVIDIA place such a large order? Was the earlier 20 million units demand for next year or multi-year demand? How much demand will truly land next year and be deployed alongside GPUs or ASICs?

A: The order does not cover only next year. Currently, when the industry negotiates agreements and purchases, they usually cover 3 to 5 years, and some demand has been discussed out to 2031. Placing an order now does not mean everything must be delivered within half a year; in fact that cannot be done. Placing the order is also meant to strengthen supply-chain confidence and push all parties to accelerate development and prepare capacity in advance, but it does not require immediate full delivery.

The demand that can truly be used next year is about 5 to 6 million units, i.e., the quantity actually deployed in racks and shipped in step with GPUs and ASICs. Of this, NVIDIA is about 1.5 million and Google about 1.2 to 1.5 million; the other vendors’ progress is slower.

Q8: CPO has recently suffered technical delays, so in principle NPO usage should increase. Why has next year’s actual shipment expectation still not been revised up noticeably? Is NVIDIA’s recent 5-million-unit order incremental to the original expectation of 5 to 7 million units? What does this order mean for the industry?

A: NVIDIA has now explicitly put forward NPO orders and demand, which is indeed an upward revision compared with the past. In the past, even when NVIDIA was developing NPO, it was only an alternative; as long as CPO could be supplied, NVIDIA would certainly prioritize CPO. NVIDIA is also pushing TSMC and other suppliers to expand capacity at scale, but CPO expansion is harder and has fewer suppliers, so at least for supply arrangements in the next two years NVIDIA has shifted its focus to NPO.

However, near-term shipment expectations have not been revised up. NVIDIA did place the order, but the order is within the original expectation and is not a sudden additional 5 million on top of the original 5 to 7 million.

NVIDIA placing a 5-million-unit order first means it clearly endorses the NPO technology route, and also strengthens industry confidence in NPO development and in suppliers’ future capacity expansion. Second, next year’s actual shipments of about 5 million are not constrained by customer orders but by industry-chain technology and capacity. No matter how demand is revised up, the capacity side cannot respond that quickly. Therefore, one cannot conclude that because NVIDIA has now placed a 5-million-unit order, next year’s shipments will rise from 5 million to 10 million.

But the order will affect 2028 shipment expectations. The market is currently expanding capacity at scale, and 2028 shipments may be higher than the originally expected 15 million, even reaching 25 million, which is fairly likely because customers may add further orders on top of the first batch. Additional orders will be reflected mainly in 2028 deliveries, and expanding for 2028 now is still in time.

Q9: Roughly how many NPO units can Innolight ship continuously next year? How many can Eoptolink ship? Besides these two, which vendors supply the remainder?

A: Innolight has reserved 30,000 12-inch silicon photonics wafers at Tower for NPO production. One wafer yields about 150 silicon photonics chips, equivalent to a theoretical scale of about 4.5 million NPO units. But considering yield and capacity ramp, actual shipments next year are expected at about 3 million units, accounting for more than 50% of next year’s overall shipments.

Eoptolink’s silicon photonics progress has started to lag Innolight, and it relies fairly heavily on external supply from NVIDIA and mainland vendors such as Xihe. Although it can currently also showcase some NPO products, its shipment scale next year is expected to hardly exceed 1 million units.

Other suppliers include Coherent, Fabrinet and Tianfu Communication. Coherent is also within NVIDIA’s and Google’s supply chains, but these vendors’ shipments will only be smaller. Tianfu Communication may not be able to ship complete NPO next year, and may only supply components such as FAU and ELS.

Coherent’s target is above 1 million units but it also faces supply constraints; its highest target is about 1 million units, and actual volume may be only several hundred thousand, about 500K to 700K.

Q10: There was earlier news that Innolight and Eoptolink have basically taken all of Tower’s silicon photonics PIC capacity for NPO. Is that true? If Innolight’s 30,000 wafers account for about 40%, is Tower’s total capacity about 70,000 to 80,000 wafers?

A: A foundry would not concentrate capacity on two customers, otherwise if these two customers’ demand falls short of expectations the capacity would sit idle, so foundries distribute supply as widely as possible. The capacity allocated to Innolight is capped at basically 40%; Eoptolink’s share is lower because its in-house silicon photonics has not gone smoothly and it obtains some supply mainly through Xihe and NVIDIA, with an expected share of about 20% to 25%. Innolight and Eoptolink together account for about two-thirds, i.e., around 65%, definitely not 100%.

Related capacity is currently in short supply, and the foundry will allocate capacity in a planned way to Coherent, Lumentum, AOI and other vendors, but most capacity has indeed gone to these two mainland China vendors. Based on Innolight’s 30,000 wafers being about 40%, a total of about 70,000 to 80,000 wafers is reasonable. The 12-inch wafer line has not yet formally entered volume production; Tower’s existing silicon photonics capacity is mainly in three fabs in the U.S. and Israel, all using 8-inch wafers, mainly supplying silicon photonics chips for optical modules. Next year’s 12-inch capacity will mainly be used to supply NPO.

Q11: What are the competitive landscape and market prospects of the NPO route versus the 3.2T pluggable module route? Are the several million NPO units actually shipped next year all 3.2T specification?

A: In terms of timing, NPO is further ahead. The NPO solution has entered the Beta stage, customers have completed two rounds of testing, and volume production is set for the second half of next year. 3.2T pluggable modules must be developed on 400G per wavelength, will only be sampled to customers next year, and will enter volume production in 2028, so NPO’s timeline is earlier.

The application scenarios of the two also differ. NPO supports the latest-generation AI chips of NVIDIA, Google and AWS and is used for Scale-Up network connectivity, a brand-new application scenario and incremental market; what it replaces is not optical modules but the copper cabling formerly used inside racks. After volume production in 2028, 3.2T pluggable modules will mainly be used to upgrade the 1.6T optical modules in current Scale-Out networks. The two do not conflict, and at least for now they will ramp in parallel, with NPO simply earlier.

Next year’s shipments will mainly be 3.2T products, but specifications are not entirely consistent across customers. AWS requires 6.4T, because industry standards have not yet been unified. In the future 3.2T/6.4T/7.2T will coexist, with 12.8T as the next-generation evolution.

Shipment volumes referred to next year are basically measured mainly in 3.2T. AWS’s 6.4T product is converted to the 3.2T basis, because one 6.4T product uses two 16-transmit/16-receive silicon photonics chips, equivalent to two 3.2T products. Google, Meta, Oracle and NVIDIA mainly use the 3.2T specification; the difference is that NVIDIA chooses an integrated light source, while other CSPs currently basically use external light sources.

Q12: Why did NVIDIA choose an integrated light source? Does the integrated solution have heat dissipation problems? Of the roughly 5 million units actually shipped next year, how many are on the GPU side and how many on the switch side, and how many use integrated versus external light sources?

A: An integrated light source sits close to the heat source, which indeed requires NVIDIA to have strong thermal management capability. It is not that the integrated solution was adopted for heat dissipation; rather, because NVIDIA has the thermal capability, it can adopt the integrated solution. With an integrated light source, a separate external ELS laser module is no longer needed, and size and space occupied shrink; power consumption also falls, with CW light source power dropping from about 200 to 300 mW in the external solution to about 120 to 150 mW in the integrated solution, and cost falls accordingly. This is the core factor behind NVIDIA’s choice of an integrated light source.

Other CSPs choose external light sources mainly because light sources are heat-sensitive, and placing them externally makes heat dissipation easier and allows direct plug-and-play replacement after a failure, which eases maintenance. In first-generation solutions, basically everyone except NVIDIA uses external light sources, so external-solution shipments will be larger. In the long run, space on the compute side is more compact, and Company H and AMD are also developing integrated light source solutions, so the compute side will tend toward integrated light sources; on the switch side space is relatively ample and each switch is configured with many optical engines, so external light sources are easier to maintain.

The 5-million-unit order NVIDIA placed currently mainly corresponds to GPU-side demand. Looking at next year’s actual industry-wide shipments of 5 to 6 million units, a considerable part comes from the switch side. For example, Alibaba and Tencent will integrate NPO into switches, configuring multiple optical engines around the switch chip. Calculated on 5 million units, products leaning to the switch side and using external light sources are about 3 million, and GPU-side products using integrated light sources are about 2 million.

The GPU-side solutions of Company H, AMD and NVIDIA basically all use integrated light sources.

Q13: Has the recent demand expectation for OCS changed? How much incremental demand will Google’s next-year demand and the 6D Torus architecture bring respectively?

A: Google’s OCS demand next year is certain to grow to more than 50,000 units, up from the earlier expectation of about 40,000. This may be related to Google’s TPU ramp next year and the potential new 6D Torus architecture. 6D Torus will be deployed on a small scale in TPU V9 and will not necessarily become the standard configuration of the next-generation chip, but it may add several thousand units of demand.

The core driver remains growth in Google’s TPU volume. Google’s TPU shipments this year are about 4 million units; next year, because part of the products will be supplied to Anthropic with an order of about USD 40 billion, TPU shipments are expected at about 8.5 to 10 million units, more than double year on year. Using Google’s current configuration of at least one OCS per 200 cards, this corresponds to about 40,000 to 50,000 units; adding the several thousand incremental units from small-scale 6D Torus deployment, demand will indeed exceed 50,000 units.

Q14: What is the penetration of Google OCS in Scale-Up or Scale-Out scenarios? We understand Scale-Out penetration may be only about 5%; does the calculation of 50,000 units of demand use this penetration?

A: The typical Scale-Out application is Google’s early use of OCS in traditional data centers to replace electrical switches. Currently in the TPU network, OCS is also deployed at higher layers. In the past, Google’s 140,000-card clusters basically used about 256 high-port-count OCS, corresponding to a ratio of about 700:1. Next year’s main demand still comes from Scale-Up, with Scale-Out volume about one-third to one-quarter of Scale-Up.

Using OCS to replace electrical switches in traditional data centers and adding OCS at an upper layer in AI networks are two different application scenarios. AI networks add one more network layer on top of the original layers, so demand is greater than in traditional scenarios, but whether it is deployed depends on cluster size; if it is not a large cluster of over a hundred thousand cards, the top-layer OCS can be eliminated. The 50,000-unit demand calculation did not use the so-called 5% traditional Scale-Out penetration and basically did not consider traditional data center replacement demand; it mainly considered the TPU network, especially Scale-Up demand, and that part alone is enough to form the above scale.

Q15: Has NVIDIA’s OCS demand changed recently? What network architecture does the 2028 demand of 200,000 units correspond to, and what is the GPU-to-OCS ratio?

A: NVIDIA’s OCS next year is still at the prototype-purchase and internal-testing stage, with total purchases of about 2,000 units, a small scale, already engaged with Lumentum, Coherent, Decolight (Dekeli) and others. Recently demand expectations have not changed. NVIDIA’s 2028 demand guidance of 200,000 units has also not changed; 2028 demand will be very large, but 2027 will not change noticeably.

These OCS will be used in the Feynman network architecture; neither Rubin nor Rubin Ultra will use them. The solution uses 72-port OCS and is currently being customized with various vendors. One rack is configured with 72 ports and two tray-type OCS, equivalent to one OCS per 36 cards, i.e., 36:1. Google mainly uses OCS with about 300 high port counts, with a ratio of about 200:1. By port count, Google is about 1.5 ports per GPU, while NVIDIA is about two ports per GPU.

NVIDIA’s 200,000-unit demand will also not be delivered entirely within 2028; it is first a large master-package order. Following the cadence of one product generation per year, Feynman’s first-year shipments may be about 1.5 to 2 million units, with an upper limit of about 2 million and possibly as few as 1 million. Therefore the OCS corresponding to actual deployment may be only 60,000 to 70,000 units, which differs from the total order of 200,000.

Q16: With about 50,000 units of OCS demand from Google and several thousand from NVIDIA next year, can industry supply capacity keep up? Can Google’s 50,000 units of demand ultimately be fully delivered?

A: The vendors that truly have shipment capability today are mainly Lumentum and Coherent. Lumentum shipped about 1,600 units last quarter, Coherent only several hundred, and most other vendors are still at the sampling or demo stage, so supply capability is clearly insufficient. Google’s in-house solution is relatively mature but has a small port count, at 128 ports, is contract-manufactured by related vendors, and can produce about 10,000 units a year. Google has clearly said its in-house solution will gradually fade out and not be upgraded, and in the next two years it may stop in-house manufacturing and turn fully to external purchasing. Therefore the supply-demand gap over the next two to three years remains large, with Google’s demand growing and its self-made share falling.

Whether the 50,000 units of demand can be fully delivered depends on whether Google qualifies and introduces new suppliers. Lumentum plans to ship 15,000 to 20,000 units, targeting a 40% share at Google; Google’s in-house solution may rise from 10,000 to about 14,000 units next year, for a combined total of about 34,000. Coherent can ship at least about 5,000 units, Decolight has a chance to ship 3,000 to 4,000, and overseas there are other suppliers undergoing qualification, mostly shipping several thousand units each. Basically only Lumentum and Google’s in-house solution have the capability to ship over ten thousand units, so supply remains tight.

Q17: Is Calient developing OCS with Guangku Technology as contract manufacturer? Does it have a chance to enter Google’s supply chain?

A: What Calient is currently showing is a 320-port solution, the same specification as the product Lumentum currently mainly supplies to Google. Calient has been deeply engaged in this industry for a long time, and its earlier 128-port OCS-related solution was provided to Google, which optimized it and developed its own on that basis. Therefore Calient’s 320-port solution has a chance of re-entering Google’s supply chain.

Google purchases in large volume, and if it does not introduce new suppliers, it may not be able to meet demand next year. If Google is willing to introduce new suppliers such as Calient, as well as mainland vendors that can supply 300-port MEMS solutions, demand could still be met. But Calient has not yet been seen formally entering Google’s supply chain. If it does formally enter, Guangku Technology, as Calient’s only contract manufacturer at present, would benefit significantly. Guangku Technology and Calient both showed 320-port OCS solutions at this year’s OFC and at CIOE in September.

Q18: From the perspective of industry momentum and demand growth, are OCS’s future prospects still good?

A: OCS’s prospects are decent, and doubling every year is not a problem. Google has applied OCS for more than four years, demand certainty is very strong, and its TPU network must use OCS. Subsequent new increments include NVIDIA’s large-scale deployment in 2028 and Company H’s 960 super-node next year, which clearly introduces OCS and for which tendering has already started. Oracle, Meta, ByteDance, Alibaba and more customers have not yet clearly given demand guidance but are all evaluating OCS.

Q19: AOI’s new long-term agreement has a minimum scale of USD 2.2 billion and a maximum of possibly about USD 10 billion. Is the agreement in line with or above expectations? What do USD 10 billion and USD 2.2 billion respectively represent?

A: Overall, the agreement exceeds expectations. The order comes from AWS. AWS’s total 800G demand next year exceeds 20 million units, and it currently plans to allocate about 20% to 25% to AOI, corresponding to about 5 million units and an order of about USD 1.5 billion. The key is whether AOI can complete delivery.

The roughly USD 10 billion that AOI cites is in fact AWS’s total future purchase scale. Even if AWS has 20 million units of demand next year, it cannot all be given to AOI, and AOI does not have the ability to deliver all of it. AOI may obtain a share of more than 20%, and its four-year guidance was also set according to this plan. USD 2.2 billion is the base scale of the renewed agreement with AWS, while about USD 10 billion is the upper limit, representing the customer’s total purchase scale.

Q20: Is this long-term agreement hard-binding? If AOI cannot deliver, or AWS demand falls and it no longer buys that many products, is there any liability for breach?

A: The agreement is not strongly binding, and the two sides’ rights and obligations are basically symmetric. AOI has not explicitly committed that it will definitely complete delivery, and there is no penalty if it cannot deliver; AWS can shift the order to Eoptolink or Innolight. Conversely, if AWS’s future demand is revised down or it reduces purchases, AOI cannot hold it accountable, because AWS has not paid a prepayment and the agreement is only a framework agreement.

The agreement will proceed against targets according to the cooperation between the two sides and delivery capability. If AOI can deliver 5 million units next year and AWS does not cut orders, this capacity can be absorbed. The two sides have merely aligned on a base target: AOI opens up capacity for production, and AWS purchases under normal circumstances, with no strong deposit, penalty or payment-withholding constraints.

Still, the reliability of this contract remains fairly high, because AWS does have supply-chain-security needs for purchasing and delivery in North America, and AWS has also taken an equity stake in AOI. Based on these factors, the contract performance rate is expected to be high, although the agreement has no prepayment or strong constraints.

Q21: AOI’s North American domestic capacity still appears small. Does the agreement stipulate a North American production ratio? Is its goal of reaching monthly capacity of 1 million units by the end of 2027 reliable?

A: The agreement does not stipulate that all products must be delivered in North America, but it stipulates that North American delivery begins from Q1 next year. AOI is also expanding capacity at scale in Taiwan. According to AOI’s targets and the agreement reached with AWS, by the end of 2027 the target for the U.S. supply share will rise to about 30%.

Judging by AOI’s past completion of targets, the probability of failing to meet them is far higher than that of meeting them. The company’s targets are usually large but actual execution often falls short. That said, its growth is indeed visible: 800G shipments this year were about 40,000 units in Q2, reached 150,000 to 160,000 in Q3, and are expected to reach more than 400,000 in Q4, so actual capacity is indeed rising.

But there is still a large gap between AOI’s actual capacity ramp and its external commitments. Early this year AOI said monthly capacity would reach 650,000 units, theoretically close to 2 million a quarter, but actual Q4 deliveries may be only 400,000, a completion rate of about 20%. Therefore AOI also dares not sign a supply-assurance agreement with AWS with explicit penalty terms. In the latest quarter, AOI lowered its year-end monthly capacity target from 650,000 to 500,000, and even the 500,000 target may contain some padding. Therefore, reaching monthly capacity of 1 million units next year remains highly uncertain.

Q22: What have been the main reasons AOI’s capacity has repeatedly fallen short of expectations historically? Is the problem mainly expansion, or process and engineering capability?

A: In 2023 AOI even prepared to sell its optical module business. In large-scale optical module volume production, whether in experience, equipment commissioning or supply-chain management, AOI has not reached the management level needed for the ten-million-unit scale. Its management model must be upgraded with production scale, which takes a process.

At the same time, AOI chose the most difficult route, i.e., expanding in North America. Optical modules are still a labor-intensive industry requiring many skilled workers, while AOI had no related capacity in North America in the past and its foundation is weaker than leading vendors’. When AOI obtained an order of about USD 100 million from Microsoft around June 2023, it said it would begin delivery at the end of 2023, but it has since slipped by more than three years, and it can currently deliver only a little over 100,000 800G optical modules per quarter, showing that large-scale volume production is indeed difficult.

Q23: What is the status of AOI’s laser business? What stage are high-power CW light sources and low-power CW light sources each at, and when might external sales become possible?

A: AOI does have a certain capability in laser production. Around 2016, AOI was also a vertically integrated optical module and optical chip vendor, at a scale similar to Innolight’s at the time. AWS’s and Microsoft’s support of AOI is also related to its chip capability. Over the past year or two, AOI has continuously purchased MOCVD, cleaning and other equipment in North America to expand, and optical chip annual capacity is now about 20 to 30 million units, with a long-term plan to expand to 300 to 500 million.

The chips actually produced today are still basically for internal use, with very small external shipments. But AOI has the corresponding process foundation and is purchasing equipment in large quantities. Optical chip production does not require much labor like optical modules, so AOI is relatively better positioned in optical chip expansion.

High-power CW light sources are planned to be sampled to customers in Q3 2027 and are still in development; the specification already approved is 400 mW, benchmarked against Coherent, with good technical specifications. What is mainly produced today is the 70 mW and 100 mW low-power CW light sources used in optical modules, also for internal use, which may be sold to AWS in the future. Truly forming surplus capacity and selling externally may not happen until 2028. High-power CW light sources will only be at the sampling stage in the second half of 2027, are not yet at the point of external sale, and are very difficult to develop and cost-control.

Q24: Why did AOI sign such a large indium phosphide supply agreement? Does this mean it will produce hundreds of millions of optical chips next year? Was the earlier 20 to 30 million units output or capacity, and what is the expansion pace over the next two years?

A: The industry is generally stockpiling at present. Considering potential U.S.-China policy changes, if mainland China later takes countermeasures and restricts indium phosphide exports, AOI might be unable to purchase, so it is building inventory in advance now. Whether this agreement will ultimately be fully implemented also carries great uncertainty. Current purchases are stockpiled against 3 to 4 years of future demand and do not mean all materials will be put into production next year.

AOI signed with Yunnan Germanium a supply agreement of 180,000 wafers per year, corresponding to a value of about USD 200 million. But demand over the next four years cannot stay flat; capacity should rise gradually or even rapidly. Therefore not all substrates purchased next year will be put into production, and part will be held as inventory.

The earlier 20 to 30 million units is capacity, not actual output, i.e., existing equipment has the corresponding production capability but actually has not produced that many, because optical module shipments have not reached the corresponding scale. Related equipment has been ordered and is arriving progressively. According to its plan, capacity reserve next year is about 50 million units and could reach about 100 to 150 million the year after.

Q25: What are the current expectations for FCC policy? Will this policy have a fatal impact on mainland China optical communication component companies?

A: The U.S. government is still pushing FCC-related policy hard, and the policy will certainly be issued. The specific release time may be announced in December, at the latest delayed to Q1 next year, and is not expected to be later. The policy will mainly set certification-related restrictions on non-North American vendors entering the North American market.

When the policy is issued, exemption measures will most likely accompany it. For example, relatively low-rate products such as 800G and 1.6T may be exempted; if the share of optoelectronic chips and materials purchased from North America exceeds 65%, some exemption may also apply. The most core materials in an optical module are electrical chips such as DSP, TIA and Driver, and optical chips such as lasers and detectors, whose value share exceeds 70%. Once the FCC requires more than 65% of materials to be purchased from North America, domestic Chinese optical chips will find it hard to enter the North American market, so this policy has a considerable impact on domestic optical chips.

But for optical components such as FAU, lenses, isolators and filters, the impact is expected to be small. These components account for a low share of value and there are no replacement vendors overseas, so they will still need to be purchased.

Disclosure: Author does not retain rights to this content, it is licensed from another party with their permission.
