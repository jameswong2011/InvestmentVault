# Memory Made at Home, GPUs Imported, Optics Blank: The Third Layer of Korea's Sovereign AI Procurement

### $COHR $LITE $AVGO $MRVL $CIEN $FN $NVDA + OE Solutions (138080) | Sovereign AI Supply Chain

PhotonCap

Sep 14, 2026

### TL;DR

- The government says it will catalyze 550 trillion KRW of private investment to build 8.4 GW by 2029, SK signed a 2 GW AI factory LOI with NVIDIA, and NAVER put out a 200 MW expansion plan for Sejong [1][2][3][4]. Every announcement names an accelerator and a memory company, but not one line says who supplies the optical interconnect that links rack to rack.
- OE Solutions, a Korean listed transceiver maker, booked 57.38 billion KRW of revenue for fiscal 2025 with 283 employees. Coherent sold 7.12 billion dollars in the fiscal year ended June 2026 with 51,480 people [8]. That’s a 166x gap in revenue.
- The Ministry of Science and ICT budgeted 3.85 trillion KRW for 140 Vera Rubin NVL72 racks next year. That’s 27.5 billion KRW per rack, against Bernstein’s rack cost estimate of 12.2 billion KRW. The government said it allowed for GPU price rises and facility costs, and NVIDIA said the configuration includes networking, cooling and storage, so a simple comparison doesn’t work [6][7].
- Korean companies do hold 400G and 800G optical module supply contracts. But a supply contract, in-house production, and domestic sourcing of core parts are three different things, and whether Korea’s supply chain can carry the certification, capacity and component sourcing an AI factory of this scale requires isn’t something the public record confirms. There is one layer where a Korean company has done its own production and delivery, and it’s a layer that wasn’t on the SemiAnalysis map at all.
- My base case is that the bill for this layer ends up with vendors outside Korea. But who takes each layer splits differently than you’d expect, and whether Korea ends up at the back of that line is still an open question.

---

### Contents

1. The Layers SemiAnalysis Counted, and the One It Didn’t
2. The Plan in Practice: What the Announcements Say and What They Don’t
3. A Korean Supply Chain Audit: Who Is in the Optics Layer
4. 27.5 Billion KRW per Rack, and What’s Inside It
5. Five Layers, Five Bills
6. Dispersed Sites and Scale-Across
7. The Cross Constraint from the FCC Draft
8. How Far Localization Has Actually Come
9. The Price of the Queue, and What to Watch to Judge It

---

## 1. The Layers SemiAnalysis Counted, and the One It Didn’t

The conclusion of the September 1 piece is in its title. Nvidia wins, Hynix loses [9]. Follow the body, though, and what’s actually argued is a bit different. It estimates 2027 HBM4 pricing at 3.0 to 3.3 dollars per Gb for Nvidia versus 3.7 to 4.1 dollars for other tier-one customers like AMD and Broadcom, and reads the discount as the price of priority GPU allocation for SK Group [9]. That’s less an Nvidia win than value moving from SK hynix’s income statement to SK Group’s data center business. It’s a transfer between affiliates, and more a governance story than a semiconductor story.

Up to there it’s a well built analysis. But the piece counts two layers. Accelerators and memory. Inside the rack it’s dense, outside the rack it’s empty.

I’ve run into the same shape before. On the SemiAnalysis piece about Meta’s data center map, I dug one layer down in [One Layer Below SemiAnalysis’s Meta Map: Scale-Across Is Coherent, Not CPO](https://photoncap.net/p/one-layer-below-semianalysiss-meta), and what was missing then was the connectivity layer too. The same spot is empty this time.

If SemiAnalysis covered accelerators and memory, the question left is outside the rack. Unpack the 8.4 GW plan into procurement line items and the layers Korea can build split from the layers where it has to stand in a foreign queue.

## 2. The Plan in Practice: What the Announcements Say and What They Don’t

The government announcement came at a national briefing in late June. The structure isn’t direct fiscal spending but pulling in private investment: 550 trillion KRW to build 8.4 GW by 2029, then another 10 GW by 2035 for 18.4 GW and over 1,000 trillion KRW of investment drawn in [1]. The sites line up as SK Telecom targeting 2 GW plus across the Gyeongsang region starting from Ulsan, GS at 2.4 GW in Donghae, Gangwon, and NAVER aiming at 1 GW in Sejong [16][17][18].

One thing to flag. SemiAnalysis wrote the plan up as 919 billion dollars [9], but 1,000 trillion KRW at the September 7 rate of 1,341.88 works out to 745 billion dollars [8]. Back-solving gives 1,088 KRW, and it’s unclear which point in time that rate is from. The KRW figures are the primary ones, so this piece works mainly in KRW and quotes dollars alongside with the rate stated.

On July 24, SK Group and NVIDIA announced a partnership of more than 500 billion dollars. SK Telecom builds a 2 GW NVIDIA Vera Rubin DSX AI factory, the first unit runs in 2027, and it carries SK hynix HBM4 [3]. But the form on the document is an LOI. That means it isn’t a binding contract, so the amount shouldn’t be read as committed capex [3].

The NAVER side is a bit more specific. The plan starts at 55 MW in the first half of 2027 at the GAK Sejong data center, grows to 200 MW in 2028, and ultimately aims at 1 GW. The 200 MW stage was reported at roughly 100,000 GPUs, NVIDIA plans to invest 1 billion dollars in NAVER, with conditions attached including NAVER separately finalizing at least 9 billion dollars of committed financing, and Brookfield has signed a nonbinding term sheet to fund up to 9 billion dollars [4][5].

**Korea’s AI data center plan by procurement layer, and which layers are made at home**

Now let’s reread these announcements from a procurement angle. The accelerator is named: Vera Rubin. The memory is named: SK hynix HBM4. Power and land have named owners: SK, GS, NAVER. It’s a structure that names a supplier for each layer, **and only the optical interconnect goes unnamed.** The full text of the SK-NVIDIA release contains none of the words networking, transceiver, optics or CPO [3]. The NAVER release is the same [4].

Concluding from absence in a press release alone is a weak argument. Releases never list everything. What gives this absence meaning is the next section. A Korean supplier that could take that volume on a 2027 schedule doesn’t show up in the public record.

## 3. A Korean Supply Chain Audit: Who Is in the Optics Layer

The representative listed company in Korea whose core business is optical transceivers is OE Solutions (138080). Founded in Gwangju in 2003, it has developed its own transceivers and laser diodes.

For the fiscal year ended December 2025: revenue 57.38 billion KRW, net loss 27.04 billion KRW, 283 employees. At 21,400 KRW on September 7, the market cap is 251.9 billion KRW [8]. It’s up 125.5% over one year and 63.5% year to date, so the market is clearly treating it as an AI data center name [8].

Here’s the control group. Coherent sold 7.12 billion dollars in the fiscal year ended June 2026, with net income of 805 million dollars and 51,480 employees [8]. At the exchange rate that’s 9.554 trillion KRW, about 166 times OE Solutions’ revenue, and 182 times on headcount [8]. Lumentum is at 3.01 billion dollars and 13,760 people [8]. Turn to China and Innolight is number one with 21.2% of the global optical interconnect market on 2025 revenue as stated in its Hong Kong listing prospectus (market definition per the prospectus) [23]. On scale it overlaps head-on with Coherent.

**Revenue and headcount, OE Solutions versus Coherent**

Put the numbers side by side and the feeling is a little strange. The optics supply chain standard-bearer of a country that says it will build 8.4 GW is a 283-person company with annual revenue in the 57 billion KRW range and a loss. It’s far below one quarter of one US company’s data center segment.

Of course, the comparison isn’t meant to run the company down. OE Solutions built its position on 10G and 25G telecom transceivers and has been widening the lineup toward datacom recently. It already has an AI product out. In March it announced a 23 dBm cooled ELSFP, an external laser source module for CPO, stated it was aimed at 1.6T scaling, and set sampling for the third quarter of 2026 [12]. So writing that Korea has no technology would be wrong. The issue is weight class, not whether the technology exists. And in an AI data center scale-out fabric, weight class can turn into a constraint on certification, capacity ramps and delivery response. Light sources alone are a market where TrendForce sees combined monthly capacity for EML and CW-DFB lasers at 50.7 million units in 2026 [22], so the units of certification and capacity are of a different order.

There’s one more Korean name. Opticore (380540) lists an 800G OSFP and a 1.6T OSFP for AI and high performance computing on its official product page, and between September 2025 and May 2026 it filed four supply contracts on DART for 400G and 800G AI data center optical transceivers. The amounts are 6.68, 6.01, 4.01 and 2.42 billion KRW, and the supply region is Korea in every case [28]. So current-generation optical module supply contracts held by a Korean company do exist. But read the filing tables and a different picture appears alongside. All four list the production method as in-house production not applicable, outsourced production applicable, and the counterparty was withheld as a trade secret and then disclosed only as a domestic server and peripheral supplier [28]. On top of that, the company has been suspended from trading since March 23, 2026 after its auditor refused an opinion on fiscal 2025, and it sits in delisting review with an improvement period granted [28]. So whether a Korean company is party to the supply contract, whether it makes the product in a Korean factory, and whether core parts like light sources and DSPs come from a Korean supply chain are three different questions, and this case answers yes only to the first.

**The production-method row in Opticore’s DART supply-contract filing**

Light sources show the same picture. There is no Korean name on the top supplier list for AI data center EML and CW-DFB lasers [22]. OE Solutions’ ELSFP is Korea’s first attempt in this layer, and for DSPs and packet switch silicon I couldn’t find a Korean candidate in the public record.

So this is what Korea’s sovereign AI procurement stack looks like. Memory is domestic, accelerators are imported, and the layer that connects them has products but no scale. That third layer is the subject of this piece.

So who fills this gap? As you’ve probably guessed, American names come to mind first, but split the supply chain by layer and the answer doesn’t come out in one line. There’s a layer American companies take, a layer where China is hard to exclude, and one layer where a Korean company has already done production. And the two commitments NVIDIA locked in with Coherent and Lumentum this March show who grabbed capacity access first [14][15]. Whether that actually reaches Korea’s place in the procurement queue is still a hypothesis.

---

Share this with anyone who needs to see the world through a different wavelength.

[Share](https://photoncap.net/p/memory-made-at-home-gpus-imported?utm_source=substack&utm_medium=email&utm_content=share&action=share&token=eyJ1c2VyX2lkIjo0MTY2OTYyNywicG9zdF9pZCI6MjE1NjA2NDczLCJpYXQiOjE3ODk1MjU4MzgsImV4cCI6MTc5MjExNzgzOCwiaXNzIjoicHViLTcxNzM3NTAiLCJzdWIiOiJwb3N0LXJlYWN0aW9uIn0.oLwliO31g7KtwrbJzUCpJavCqSqvysduIxNk8lK7jOE)

## 4. 27.5 Billion KRW per Rack, and What’s Inside It

I was about to build the volume up from the bottom when the September 5 report put the government’s budget line out in the open [6].

The Ministry of Science and ICT allocated 3.85 trillion KRW for GPU server expansion next year, and all of it goes to securing 140 NVIDIA Vera Rubin NVL72 racks. Each rack holds 72 Rubin GPUs and 36 Vera CPUs, so in GPUs that’s 10,080 [6]. Deputy Prime Minister Bae Kyung-hoon said in June that building one frontier model needs about 10,000 Vera Rubins, and 140 racks is exactly that number [6].

What catches the eye here is the unit price. **27.5 billion KRW per rack.** This number isn’t a contract price. It’s the budget allocation from dividing 3.85 trillion KRW by 140.

Bernstein put NVL72 rack cost at 9.1 million dollars in a June report, and Morgan Stanley saw 7.8 million [6][7]. At the September 7 rate of 1,341.88 that’s 12.2 billion and 10.5 billion KRW respectively [8]. The government budget is 2.2 to 2.6 times that.

How should we read the difference? NVIDIA’s explanation ran in the same report: 27.5 billion KRW isn’t a GPU and CPU price but **a price that includes networking equipment, cooling systems and storage.** Specifically it listed NVLink 6 switches, ConnectX-9 SuperNICs and liquid cooling, and the gist was that it’s a custom OEM configuration rather than a standard one, so a simple comparison is hard [6].

Take that explanation at face value and the nature of the comparison sorts itself out. If the analyst estimates are mostly rack hardware, then the entire 15.3 billion KRW difference can’t be read as a premium. It’s apples laid over oranges. The government explanation points the same way: it said it set the budget allowing for possible price rises from GPU shortages and for facility costs [7]. So the delta can’t be read as a networking bill. There’s a good chance the analyst estimates already include some NVLink switches or NICs too. What is clear is that the government sees infrastructure beyond the GPU as a substantial budget item.

**The 27.5 billion KRW per-rack budget line, the 12.2 billion KRW analyst estimate, and how each side explained it**

Of the listed items, two have a certain supplier. NVLink 6 switches and ConnectX-9 SuperNICs are NVIDIA products. The supplier and origin of cooling, storage and system integration aren’t in the public record, so I won’t assert them here. Leave the scale-up domain inside the rack aside; step out to the scale-out that links rack to rack and optical transceivers attach, and as we saw in the previous section, a Korean company may hold a supply contract, but a path that carries in-house production and core parts within Korea isn’t confirmed.

For a sense of volume, take the conversion ladder from [SpaceX’s First Earnings Report: Revisiting the S-1, and the Hardware Value Chain Behind 10GW](https://photoncap.net/p/spacexs-first-earnings-report-revisiting), but rewrite it for Rubin. That piece assumed one 800G class scale-out link per GPU on a GB300 basis, whereas the official DGX Vera Rubin NVL72 specification (the page carries a preliminary marking) attaches 144 single-port 800G ConnectX-9 OSFPs to 72 GPUs [26]. That’s two NIC ports per GPU. The same table has 36 more 400G BlueField-4 ports, but those are on the storage and management side, so I left them out of the calculation below. But NIC port count isn’t module count. Depending on whether the run to the leaf is copper, whether only leaf to spine is optical, and whether the switch side uses 1.6T twin-port modules or CPO, the actual number of optical endpoints swings by multiples. So it has to be a range rather than a fixed multiplier. The table below is the author’s calculation on the assumptions of two 800G NIC ports per GPU, a non-blocking structure that carries bandwidth one to one up each tier, and every link converted to 800G equivalents. If optics enters at one tier, each port has two link ends, so four per GPU; two tiers, eight; three tiers, twelve.

| Case | Assumption | 800G class optical endpoints per GPU |
| --- | --- | --- |
| Low | Copper from NIC to leaf, optics only from leaf to spine | about 4 |
| Mid | Optics on every link across two tiers | about 8 |
| High | Optics on every link across three tiers, up to super-spine | about 12 |

Endpoints count the ports at both ends of a link, so with twin-port modules or CPO the module count comes in below this. The 140 racks carry 10,080 GPUs [6], so on this range optical endpoints run from 40,000 to 120,000. That much is pilot scale.

**The ConnectX-9 line in the NVIDIA DGX Vera Rubin NVL72 specification table**

The problem is that this is the leading digit of 8.4 GW. Anchor on NAVER’s disclosed ratio of about 100,000 GPUs for 200 MW [5] and you get 500,000 per GW, but GPUs per MW swings widely with PUE, rack power and GPU generation, so it can’t just be scaled up. That ratio is on facility power, so cooling, CPU and storage load are already baked in. Widen the density to 300,000 to 500,000 per GW and, if all 8.4 GW fills at that density, GPUs land between the 2.5 million range and 4.2 million. How much of the plan is actually operating by 2029 is another variable, so I didn’t multiply it in here. Multiply by the table above and optical endpoints climb into the ten million to fifty million range. That’s an order-of-magnitude feel on nameplate, not a precise forecast (author estimate, qualitative).

## 5. Five Layers, Five Bills

Getting to “if not at home, then an ally” is easy. The real question is which ally’s company takes how much in which layer. Lump it all as optics and no bill comes out. Split the layers and it does.

**The first layer is light sources and components.** InP epi, EML, CW-DFB lasers. The supply structure differs by device. On TrendForce’s 2026 numbers, the top three in EML, Lumentum, Broadcom and Mitsubishi Electric, hold a bit over 70%, and in CW-DFB capacity Broadcom and Sumitomo Electric lead with Coherent and LandMark/LuxNet behind them [22]. No Korean company is on this list. Lumentum closed September 4 at 881.26 dollars, market cap 79.05 billion dollars, one-year return 543.3% [8]. Coherent is at a 55.20 billion dollar market cap and 211.5% over one year [8]. Among listed names, the ones with clear exposure to this layer are Lumentum, Broadcom and Coherent.

**The second layer is transceiver modules.** 800G and 1.6T. There is competition here. On the Chinese side there are Innolight and Eoptolink from earlier, on the US side Coherent, Lumentum and Applied Optoelectronics, and Fabrinet takes contract manufacturing. AAOI is at an 8.96 billion dollar market cap, last fiscal year revenue of 456 million dollars, and a one-year return of 352.1% [8]. Fabrinet is at 14.60 billion dollars of market cap, 4.64 billion dollars of revenue, 21,520 employees, and a one-year return of 17.1%, which actually lags [8].

**The third layer is packet switch silicon.** Don’t mix this with the two layers above. The chips that actually switch traffic between racks are Broadcom’s Tomahawk line, NVIDIA’s Spectrum-X and Quantum, and Marvell’s Teralynx. Teralynx 10 is a 51.2T part already in volume production [10]. It’s not something Lumentum or Coherent makes. Broadcom is at a 1.70 trillion dollar market cap and 63.89 billion dollars of last fiscal year revenue, and in the fiscal third quarter announced September 2 it posted 16.7 billion dollars of AI semiconductor revenue, up 221% year on year [8]. The AI guide for the fourth quarter is 21.7 billion dollars, up 236% year on year [13]. Its one-year return is 17.3%, well behind the optics names [8]. There is no Korean candidate in this layer.

**The fourth layer is CPO and NPO.** This one is hard to line up in one row because the roles differ. Switch ASICs and platforms sit with Broadcom, Marvell and NVIDIA Photonics, optical engines and components come from Coherent and Lumentum, and TSMC COUPE supports foundry and packaging from underneath rather than from above. Marvell is at a 196.03 billion dollar market cap, a one-year return of 259.8%, and posted quarterly revenue of 2.74 billion dollars on August 27 [8]. This layer is still early in adoption, so the bill isn’t set, but its share rises toward the back end of the 8.4 GW.

**The fifth layer is optical switches.** Similar name to the packet switches of the third layer, different job. They switch the light path itself and don’t look at packets. Coherent has OCS out on liquid crystal from 64 by 64 up to 512 by 512 ports [24], and Lumentum has data center OCS separate from its telecom WSS line. Those are the MEMS based R300 at 300 by 300 ports and the R64 at 64 by 64 for GPU interconnect [11]. Splitting paths by wavelength is the WSS side; OCS splits by port. But this layer isn’t required in every cluster; it’s closer to a fabric design option.

**Five optical interconnect layers and who supplies each, with Korean candidates marked**

Split the layers and Lumentum and Coherent span the first, second and fifth (and they show up again in the sixth layer in the next section). The third and fourth belong to Broadcom, Marvell and NVIDIA. One caveat. These five aren’t independent bills. Light sources go inside modules and CPO engines, CPO partly replaces pluggable modules, and OCS is optional. So adding the five together double counts. The layers are split not to sum them but to see where a Korean name could stand.

## 6. Dispersed Sites and Scale-Across

The five layers above are all inside a single data center building. Put Korea’s plan on a map, though, and one more layer appears.

It’s not that Korea has no data centers. NAVER’s GAK Chuncheon, the floor space of KT, LG Uplus and Samsung SDS, Kakao’s Ansan, there are already plenty. But most of that is web service and enterprise floor space, a different thing from an AI training cluster, which is why the 8.4 GW being built now is needed separately.

That 8.4 GW isn’t in one place. SK Telecom said it will layer a cluster of over 2 GW across the Gyeongsang region starting from the data center it’s building in Ulsan [16], GS said it will complete a campus at the Bukpyeong second industrial complex in Donghae, Gangwon, at 1.2 GW in 2028 and 2.4 GW in 2029 [17], and NAVER said it will grow GAK Sejong from 55 MW to 1 GW [18]. Spreading sites across the country to avoid concentration around Seoul was a stated policy goal from the start [2].

A line has to be drawn here. The three projects are run by different operators. The fact that Ulsan, Donghae and Sejong sit hundreds of kilometers apart (rough straight-line distances from coordinates put Sejong to Ulsan, Ulsan to Donghae and Sejong to Donghae all a bit over 200 km, and Sejong to Chuncheon around 160 km, author estimate) doesn’t by itself mean training traffic moves between them or DCI orders appear. Coherent DCI becomes a real procurement line item when one operator pools several sites into one compute pool, or when checkpoint movement, data replication and disaster recovery design cross sites. And that condition is moving toward being met. SK Telecom said it will build 15 GW spread across several regions starting from Ulsan [16], and NAVER already runs GAK Chuncheon alongside Sejong. The moment sites split within one operator, the optical transport between them becomes part of compute performance. I laid out that structure from a capital allocation angle in [The GPU Repricing Cycle and Q2 Hyperscaler Earnings: Which Hardware Layer the Capex Flows To](https://photoncap.net/p/the-gpu-repricing-cycle-and-q2-hyperscaler).

Distance has two faces, though. Fiber propagation delay alone is around 1 ms one way per 200 km, so synchronous training across sites is still heavy, which is why DCI fills up first with asynchronous work, checkpoints and replication traffic. On transmission reach, on the other hand, Korea’s compact geography helps. The 800G ZR+ class reaches around 1,000 km given amplification and line design. Ciena’s WaveLogic 6 Nano is in that class [19], and Marvell’s COLORZ 800 went from 500 km at full rate at its 2023 launch to 1,000 km at 800G after PCS was added in 2024, with 1,200 km at reduced rates [20][25]. A span of a few hundred kilometers falls inside that range. But the 1,000 km isn’t a single-span figure; it’s the nominal reach on an amplified line with optical amplifiers every 80 to 100 km, which has to be kept apart from the 80 to 120 km single-span link that OIF 800ZR assumes [29]. So it means going end to end without regeneration equipment that turns the signal back to electrical in the middle, not that no optical amplification is needed, and 200 to 400 km is a configuration crossing roughly two to five amplified spans.

**Three dispersed sites, Ulsan, Donghae and Sejong, the inter-site DCI spans, and NAVER’s Chuncheon reference point**

The candidate supplier picture differs again from the five layers above. Ciena and Nokia (which acquired Infinera), supplying transport platforms and coherent optics together, are the big axis; pluggable modules include Coherent and Marvell’s COLORZ 800, and the DSP inside COLORZ 800 is Marvell’s Orion [20]. Ciena’s last fiscal year revenue was 4.77 billion dollars [8]. On the Korean side the candidate line operators are KT and SK Broadband, but the outcome of line and transport equipment orders for the three projects hasn’t been disclosed.

And this layer actually has a Korean name. OE Solutions and Coweaver began mass producing 100G coherent QSFP28s and delivering them to public institutions from March 2024. They reach 120 km, over 600 km with amplifiers, and the companies said at the time in 2024 they would also develop 400G coherent, though I couldn’t confirm progress since then in the public record [21]. 100G isn’t a current-generation AI data center spec, so this doesn’t mean Korea holds this layer. But coherent DCI is the same technology lineage with the speed generation stepping up, so of the six layers, this is the only one where a Korean company has done its own production and delivery. The Opticore contracts from section 3 are outsourced production, so they drop out under this criterion. What isn’t confirmed is 800G ZR+ production capability and a large AI data center DCI win. The barriers of DSPs, tunable lasers, module certification and transport system integration are all still there, so the advantage of short distances doesn’t automatically carry over into domestic equipment getting in.

## 7. The Cross Constraint from the FCC Draft

I wrote that the second layer has competition, but whether that competition is open to Korea as is is a separate matter.

Two matters have to be kept apart here. One is a rule already finalized. The FCC final rule published in the Federal Register on September 11 blocks new equipment authorization for devices incorporating logic-bearing hardware components made by entities on the Covered List, and it takes effect October 13 [30]. The words optical transceiver and China don’t appear in the rule text, and the proposal to widen it to every company owned by a foreign adversary regardless of Covered List designation wasn’t adopted this time [30]. The other is the draft reported August 4. It’s said to target import restrictions on new Chinese-made optical transceivers, but with no published text or docket, whether it covers finished products only or internal components too, and how far it defines Chinese-affiliated suppliers, can’t be known yet. The two do meet at one point. If the draft is finalized as a Covered List addition, the finalized rule’s component clause could spread to the host equipment that contains those transceivers. The variables that decide this rule and the difference between an origin test and a supplier nationality test are taken apart in [Five Days After Innolight’s $6.8B: The FCC Ban Draft and the AI Optical Module Supply Chain](https://photoncap.net/p/five-days-after-innolights-68b-the).

**The Covered List component clause in the Federal Register summary of the FCC final rule**

Korea isn’t a target country of this regulation. US regulation doesn’t directly block procurement by Korean data centers. But with the projects already signed up to build on the NVIDIA DSX architecture [3][4], Korean projects’ options can narrow along with how NVIDIA and the OEMs apply their approved vendor policies. Whether they actually narrowed can only be known once that project’s approved vendor list and contract terms are disclosed.

This is the most ironic part of the piece. It’s infrastructure built to establish sovereignty, and the structure makes it hard for a Korean operator to set procurement terms alone.

## 8. How Far Localization Has Actually Come

So how far have attempts to fill this layer from Korea come?

SK hynix published a CPO review paper in Nature Electronics in August [27]. To describe it precisely, though, it’s at the review paper stage, organizing a roadmap at rack, pod and system level. The company’s fifteen months of CPO track and its equity ties are laid out in [One Interconnect Company, All Three Memory Makers on the Cap Table: Fifteen Months of SK hynix’s CPO Track](https://photoncap.net/p/one-interconnect-company-all-three). No production roadmap has been disclosed, and it isn’t something going into the first unit in 2027.

Rebellions and FuriosaAI come up often, but what those companies make is accelerators, not interconnect. Even if accelerator localization succeeds, the layer linking racks stays empty. If anything, using domestic accelerators means designing the fabric outside the NVIDIA reference, so the interconnect problem gets bigger.

OE Solutions is the Korean name furthest forward in this layer, and the weight class problem from earlier remains as is. The ELSFP is a third quarter sampling plan too, not a completed certification or a shipping record [12]. Opticore’s supply contracts are outsourced production as seen in section 3, so they don’t count as localization progress. With a 125.5% one-year return already attached [8], I see this as a stretch where expectations run ahead of results. It’s a company that posted a 27.04 billion KRW net loss last fiscal year [8].

## 9. The Price of the Queue, and What to Watch to Judge It

Korea builds 8.4 GW, supplies memory from home, and leans on NVIDIA and Broadcom for accelerators and networking ASICs. Optics has the US as its big axis but spans China, Japan and Taiwan too. There are layers where a Korean company holds a supply contract, but control over parts, production and certification sits outside Korea. “If not at home, then an ally” is the right answer, but it comes with one condition. In March NVIDIA put 2 billion dollars each into Coherent and Lumentum and locked in multiyear purchase commitments. Both are nonexclusive agreements; the Coherent deal specifies future access and capacity rights for laser and optical networking products, and the Lumentum deal specifies capacity access rights for laser components [14][15]. What these commitments show is who grabbed access to optical component capacity first. But whether a Korean project stands in the position of competing with that volume, or receives that volume through NVIDIA and OEM systems, appears in neither announcement. The SK release said only that DSX integrates NVIDIA’s computing, systems, software and partner technologies, and didn’t mention optical components [3]. Buying full-stack systems could mean the capacity NVIDIA has locked up actually raises supply stability, while sourcing components separately means competing for volume with existing long-term contract customers. Which it is doesn’t resolve from the public record. So what shows up first here isn’t that Korea’s place in line is at the back, but that it’s hard for a Korean operator to set supply terms alone. To build the scenario where Korea gets pushed back, at least one of the ordering party, the allocation method, or lead times has to come out. And 27.5 billion KRW per rack is a budget allocation rather than a contract price, so it stays an observation indicator to check against later rather than evidence of pricing power.

When the FCC draft was reported in early August, I wrote that it was early to bid US optics names up on a succession narrative, and over the month since, Coherent fell 11.8% and Lumentum rose 6.9% on a one-month basis [8]. The directions split and the text of the transceiver draft is still unsettled. The right reading is that the call from then is still before judgment.

The points that could overturn this judgment open up within the next few months.

| What to watch | When | Where to check |
| --- | --- | --- |
| Whether the 3.85 trillion KRW GPU server budget passes as proposed | Budget finalization, late 2026 | National Assembly budget bill |
| Award price and included scope of the final procurement contract | After budget finalization | Procurement notices, contract disclosures |
| Customer concentration and design win commentary in AAOI, Fabrinet and Lumentum earnings | November 5, 9 and 10 (provider estimates as of September 10) | Earnings releases and calls |
| OE Solutions ELSFP sample shipment | Q3 2026 | Company announcements |
| Whether the text of the Chinese transceiver restriction draft is published | Undetermined | FCC notices, Covered List |
| NAVER Sejong 55 MW going live and vendor disclosure | 1H 2027 | NAVER and NVIDIA announcements |
| SK hynix CPO production schedule | Undetermined | SK hynix newsroom |

Whether the 3.85 trillion KRW passes the National Assembly budget review as is is the first gate on project scale. But a budget cut can’t be used to judge bargaining power against NVIDIA or the OEMs. That can only be known once the final award price, configuration scope, and warranty and service terms are disclosed. Earnings come next. Applied Optoelectronics is set for November 5, Fabrinet November 9 and Lumentum November 10 for quarterly results (data provider estimates as of a September 10 check, so confirmed notices need separate verification) [8]. But a jump in Asia Pacific revenue alone can’t be pinned on Korean volume. Chinese, Taiwanese and Japanese demand mixes into the same line. So what to watch is customer concentration and design win mentions more than regional revenue. Whether a vendor list is disclosed when NAVER Sejong’s 55 MW starts running in the first half of 2027 is also one to watch.

This piece isn’t saying Korea is doing something wrong. Optical interconnect isn’t a layer capital alone catches up on within a few years, and most countries are in the same position. But when using the word sovereignty, I think it’s better to count how many layers it actually covers. Count now, and the layer where Korea holds parts, production and certification is one.

And the moment that one layer becomes two, this piece has to be rewritten. That’s if OE Solutions’ ELSFP moves past third quarter samples into hyperscale certification and production volume, if a Korean AI factory win shows up in a disclosure, if SK hynix CPO moves from paper to a production schedule, or if the government carves out optical components as a separate procurement program. In the other direction, if the vendor list for Sejong’s 55 MW in the first half of 2027 fills only with suppliers outside Korea, the picture drawn here hardens as is. Right now neither shows in the public record, and not seeing something isn’t the same as it not existing.

---

## References & Sources

[1] [“Government to Drive 550 Trillion KRW of AI Data Center Investment”](https://www.korea.kr/news/policyNewsView.do?newsId=148968284)

[2] [“Government’s 1,000 Trillion KRW AI Data Center Investment Plan”](https://zdnet.co.kr/view/?no=20260630112325)

[3] [“SK Group and NVIDIA Expand Strategic Partnership Across AI Factories and Next-Generation Memory”](https://nvidianews.nvidia.com/news/sk-group-and-nvidia-expand-strategic-partnership-across-ai-factories-and-next-generation-memory)

[4] [“NAVER, NVIDIA and Brookfield to Expand Korea’s National AI Factory Infrastructure Buildout”](https://nvidianews.nvidia.com/news/naver-nvidia-and-brookfield-to-expand-koreas-national-ai-factory-infrastructure-buildout)

[5] [“South Korea’s Naver confirms it will expand Sejong data center to 200MW”](https://www.datacenterdynamics.com/en/news/south-koreas-naver-confirms-it-will-expand-sejong-data-center-to-200mw/)

[6] [“[Exclusive] Next-gen chip Vera Rubin keeps getting pricier: government to pay 27.5 billion KRW per rack”](https://www.mt.co.kr/tech/2026/09/05/2026090415342779235)

[7] [“[Exclusive] Next-gen chip Vera Rubin keeps getting pricier: government budgets 27.5 billion KRW per rack”](https://www.mt.co.kr/tech/2026/09/07/2026090612584118295)

[8] TradingView symbol pages - close, market cap, returns, summary financials, expected earnings dates. US listings at the 2026-09-04 close, Korean listing and FX as of 2026-09-07: [COHR](https://www.tradingview.com/symbols/NYSE-COHR/), [LITE](https://www.tradingview.com/symbols/NASDAQ-LITE/), [AVGO](https://www.tradingview.com/symbols/NASDAQ-AVGO/), [MRVL](https://www.tradingview.com/symbols/NASDAQ-MRVL/), [CIEN](https://www.tradingview.com/symbols/NYSE-CIEN/), [FN](https://www.tradingview.com/symbols/NYSE-FN/), [AAOI](https://www.tradingview.com/symbols/NASDAQ-AAOI/), [138080](https://www.tradingview.com/symbols/KRX-138080/), [USDKRW](https://www.tradingview.com/symbols/USDKRW/)

[9] [“Korea’s Trillion-Dollar Sovereign AI Investment: Nvidia Wins, Hynix Loses”](https://newsletter.semianalysis.com/p/koreas-trillion-dollar-sovereign)

[10] [“Marvell Teralynx 10 51.2T Ethernet Switch Enters Volume Production for Global AI Cloud Deployments”](https://investor.marvell.com/news-events/press-releases/detail/135/marvell-teralynx-10-51-2t-ethernet-switch-enters-volume-production-for-global-ai-cloud-deployments)

[11] [Optical Circuit Switches (R300, R64)](https://www.lumentum.com/en/products/data-center/optical-circuit-switches)

[12] [“OE Solutions Announces 23dBm Ultra-High Power Cooled ELSFP, Sampling Begins Q3 2026”](https://oesolutions.com/blog/oe-solutions-announces-23dbm-ultra-high-power-cooled-elsfp-sampling-begins-q3-2026/)

[13] [“Broadcom Inc. Announces Third Quarter Fiscal Year 2026 Financial Results and Quarterly Dividend”](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-third-quarter-fiscal-year-2026-financial)

[14] [“NVIDIA and Coherent Announce Strategic Partnership to Develop Optics Technology”](https://www.coherent.com/news/press-releases/nvidia-and-coherent-announce-strategic-partnership)

[15] [“NVIDIA Announces Strategic Partnership With Lumentum to Develop State-of-the-Art Optics Technology”](https://nvidianews.nvidia.com/news/nvidia-announces-strategic-partnership-with-lumentum-to-develop-state-of-the-art-optics-technology)

[16] [“SK Telecom Pursues 15GW AI Data Center Buildout, Aiming to Become Asia’s AI Infrastructure Hub”](https://news.sktelecom.com/en/3155)

[17] [“GS bets 30 trillion KRW on AI data centers, mobilizing power and construction capabilities”](https://zdnet.co.kr/view/?no=20260629165024)

[18] [“NAVER and NVIDIA Join Forces to Build Gigawatt-Scale AI Factory”](https://www.navercorp.com/media/pressReleasesDetail?seq=10034355)

[19] [WaveLogic 6 Nano 400G-800G Enhanced Pluggable Transceivers](https://www.ciena.com/insights/infobriefs/wavelogic-6-nano-400g-800g-enhanced-pluggable-transceivers)

[20] [“Marvell Launches Industry’s First 800G ZR/ZR+ Modules for Data Center Interconnects”](https://investor.marvell.com/news-events/press-releases/detail/174/marvell-launches-industrys-first-800g-zrzr-modules-for-data-center-interconnects)

[21] [“OE Solutions and Coweaver begin mass production and delivery of 100Gbps coherent optical transceivers with 120 km reach”](https://www.etnews.com/20240321000023)

[22] [“AI data-center expansion to drive monthly capacity of EML and CW-DFB lasers to 50.7 million in 2026”](https://www.semiconductor-today.com/news_items/2026/jun/trendforce-040626.shtml)

[23] [“Zhongji Innolight Co., Ltd. Global Offering (Prospectus)”](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0722/2026072200013.pdf)

[24] [Optical Circuit Switch](https://www.coherent.com/networking/optical-circuit-switch)

[25] [“Marvell Doubles Reach of 800 Gbps ZR/ZR+ Pluggable Modules with PCS, Expands Ecosystem for COLORZ 800”](https://www.prnewswire.com/news-releases/marvell-doubles-reach-of-800-gbps-zrzr-pluggable-modules-with-pcs-expands-ecosystem-for-colorz-800-302097862.html)

[26] [NVIDIA DGX Vera Rubin NVL72](https://www.nvidia.com/en-us/data-center/dgx-vera-rubin-nvl72/)

[27] [“Co-packaged optics for high-performance computing and artificial intelligence”](https://doi.org/10.1038/s41928-026-01681-6) - Kim, B. et al., Nature Electronics, review article (accepted 2026-07-08). Company explainer: [SK hynix Newsroom](https://news.skhynix.co.kr/cpo-in-nature-electronics/), 2026-08-20

[28] [“AI data center optical transceiver supply contract (400G, 800G)”](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20251219900688) - Opticore (380540), DART single sales/supply contract disclosure, 2025-12-19 (including the same-format filings of 2025-09-29, 2025-12-29 and 2026-05-19, the 2026-03-25 correction rcpNo=20260325900816, and the 2026-03-23 trading suspension notice). Product page: [800G OSFP](https://www.opticore.co.kr/bbs/board.php?bo_table=b1&wr_id=19)

[29] [“OIF-800ZR-01.0 Implementation Agreement”](https://www.oiforum.com/wp-content/uploads/OIF-800ZR-01.0.pdf) - OIF, 2024-10-08 (single-span, amplified, 80-120 km)

[30] [“Protecting Against National Security Threats to the Communications Supply Chain Through the Equipment Authorization Program”](https://www.federalregister.gov/documents/2026/09/11/2026-18535/protecting-against-national-security-threats-to-the-communications-supply-chain-through-the) - Federal Register 91 FR 57798, ET Docket No. 21-232, FCC 26-50, published 2026-09-11, effective 2026-10-13. Underlying order: [FCC 26-50](https://docs.fcc.gov/public/attachments/FCC-26-50A1.pdf), adopted 2026-07-22

---

> This article is an independent technical analysis published by PhotonCap, based on an engineering perspective. All content is derived from publicly available information and is intended solely for educational and informational purposes. In other words, nothing in this material should be construed as a recommendation to buy, sell, or hold any specific securities. Please note this carefully. The author may hold positions in the securities mentioned herein and reserves the right to trade such securities at any time without prior notice. Readers should conduct their own thorough review and research before making any investment decisions.

[Share](https://photoncap.net/p/memory-made-at-home-gpus-imported?utm_source=substack&utm_medium=email&utm_content=share&action=share&token=eyJ1c2VyX2lkIjo0MTY2OTYyNywicG9zdF9pZCI6MjE1NjA2NDczLCJpYXQiOjE3ODk1MjU4MzgsImV4cCI6MTc5MjExNzgzOCwiaXNzIjoicHViLTcxNzM3NTAiLCJzdWIiOiJwb3N0LXJlYWN0aW9uIn0.oLwliO31g7KtwrbJzUCpJavCqSqvysduIxNk8lK7jOE)
