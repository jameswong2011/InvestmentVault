R = {
 1: "2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news",
 2: "2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news",
 3: "2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news",
 4: "2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive",
 5: "2026-11-30 - SPCX NVDA - Musk Colossus 2 TVA 500kV Grid Link Nearly 1GW - news",
 6: "2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news",
 7: "2026-11-30 - NVDA - Four Federal Cases Trace 974M in Nvidia Chips and Servers to China - news",
 8: "2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news",
 9: "2026-11-30 - NVDA - China Telecom Trains 285B Xing4.1 Model on 8192 Huawei Ascend 910C - news",
}
L = lambda i: f"[[Research/{R[i]}]]"
RR = {
 1: "USTR Section 301 Korea report (25 Nov): chips exempt (Section 232) but names the levers — 35% US tax-credit cuts, DRAM at Intel's stalled Ohio site, Dalian tool limits; 15–25% Korea tariff range; unnamed 'expert' SK hynix 2028 revenue −45% `[1×: USTR via Seoul Economic Daily]`",
 2: "The Information via Crypto Briefing: Nvidia requires neoclouds to submit client lists and per-client GPU needs before allocation, can reclaim hardware if builds slip; neocloud contingent commitments down to $32B `[1×: unnamed sources]`",
 3: "TIKR on Goldman: 2028 conventional DRAM −19% (was −5%), NAND −21% (was −14%); memory ~40% of $1.2–1.3T 2028 hyperscaler capex; SK hynix and Sandisk hit hardest `[1×: Goldman via TIKR]`",
 4: "BuySellRam, 1,330 dated price points (25–26 Nov): H100 indices ~$3.10–3.16/hr, +29.6% y/y; used 8-GPU H100 server ~$235k (Sep 2026) vs ~$210k (Sep 2024); 17–20-month gross payback at 70% utilisation `[1×: ITAD dealer dataset]`",
 5: "Musk/TVA (29 Nov): 500 kV TVA tie-in adds 'almost a gigawatt' at Colossus 2 on top of ~1.24 GW turbines (≈2.2 GW gross [est.]); TVA record supports only >100 MW firm power `[1×: Musk post via Crypto Briefing]`",
 6: "WSJ via Yahoo: Samsung turned down a Tesla long-term purchase commitment plus fab financing (June anecdote); Musk cut AI4.5 DRAM 32→24GB on cost `[1×]`",
 7: "TechBytes aggregation: four ECRA cases trace ~$974M of Nvidia chips/servers to China via Malaysia and Thailand (incl. a Super Micro ring and a reseller); none charges Nvidia `[1×: DOJ filings aggregated]`",
 8: "456X 29 Nov brief: Samsung pitches 2nm for Graviton 6 / Axion 3 (~2028, partial); MS advanced-logic WFE growth 42%→57% (2027E) vs memory flat at 40%; DRAM front-end shipments +58% YTD vs logic +16%; SK hynix LTSAs >50% of 2027–28 with some floors and no caps `[1×: fund estimate]`; IREN 90% prepay / $20.3B backlog",
 9: "ChipDispatch via MLQ.ai: China Telecom trained 285B-parameter Xing 4.1 MoE on 8,192 Huawei Ascend 910C, no Nvidia hardware; company-run benchmarks only `[1×]`",
}
THESES = {
 "000660 - SK Hynix": {"tk":"000660","log":[
   (1,"USTR names the levers behind the 27 Nov Section 301 Risk (35% credit cut, Intel Ohio DRAM ask, Dalian tool limits): capex-mix / return-on-capital risk, not a tariff on HBM; no Conviction Trigger touched — conviction unchanged (medium)."),
   (3,"Goldman's 2028 conventional DRAM −19% (from −5%) quantifies Bear Case #6's commodity roll-over and conflicts with the Micron Japan / Samsung 2H28-tight supply read; HBM leg and the HBM-price LOW trigger untouched — weakened (mild, commodity sleeve); conviction unchanged (medium)."),
   (6,"Samsung refusing customer-funded capex is supplier pricing power (supports Mental Models L1, contracted DRAM); Tesla AI4.5 32→24GB is a small demand-destruction datapoint; June anecdote, low-medium signal — conviction unchanged (medium)."),
   (8,"Floor-without-cap LTSA claim would make the DRAM sleeve asymmetric, but it is one fund's estimate on 'select recent contracts' and 3Q26 spoke of price ranges — not upgraded to fact; triggers untouched — conviction unchanged (medium)."),
  ], "rr":[1,3,6,8], "risk":"- **USTR levers on the Section 301 record (added 2026-11-30):** the 25 Nov Korea report names the levers behind the 27 Nov entry above: possible cuts to the 35% US tax credit, a request to make DRAM at Intel's stalled Ohio site, and tighter tool shipments to Dalian, with a 15–25% Korea tariff range while chips stay exempt under Section 232 `[1×: USTR via Seoul Economic Daily]`. Comments are due 5 Jan and hearings run 25 Jan 2027. The cost is a forced, lower-return US front-end at the top of the cycle, not a tariff on HBM. The USTR's unnamed-'expert' forecast of SK hynix 2028 revenue −45% `[1×: USTR]` is advocacy in a trade filing, not new evidence for the Bear Case. No Conviction Trigger touched."},
 "SNDK - SanDisk": {"tk":"SNDK","log":[
   (1,"USTR Section 301 targets Korean memory; Japan faces the same 15% proposal but nothing in the source targets the Kioxia/Sandisk JV — context only — conviction unchanged (medium)."),
   (3,"Goldman's 2028 NAND deck −21% (from −14%) names Sandisk among the hardest hit and undercuts management's 'NAND has no downside risk' line; burden shifts to data-center SSD volume — weakened (mild); conviction unchanged (medium)."),
  ], "rr":[1,3]},
 "285A - Kioxia": {"tk":"285A","log":[
   (1,"USTR Section 301 report targets Korean memory; nothing aimed at Kioxia beyond Japan's 15% proposal — context only — conviction unchanged (medium)."),
   (3,"Goldman's 2028 NAND −21% deck applies through Flash Ventures; Kioxia not named, so the read-across is inferred — weakened (mild, inferred); conviction unchanged (medium)."),
  ], "rr":[1,3]},
 "MU - Micron Technology": {"tk":"MU","log":[
   (1,"As the US-based producer, Micron is the relative winner if Washington pulls Korean front-end capacity onshore — validates (mild) — conviction unchanged (low)."),
   (3,"Goldman's 2028 roll-over makes the CLOSE leg's '−20%+ contracts' look like a base case (annual average, not two consecutive contract prints); flag only — conviction unchanged (low)."),
   (6,">75% of 2027 committed duplicates the 20 Nov note; Micron's largest LTAs capped near 2Q26 prices vs uncapped SK hynix means less upside capture if prices keep rising — conviction unchanged (low)."),
  ], "rr":[1,3,6]},
 "META - Meta": {"tk":"META","log":[
   (3,"Goldman puts memory at ~40% of 2028 hyperscaler capex and its volume floor needs capex growth >10% in 2028; memory inflation is a rising share of Meta's capex bill — context only — conviction unchanged (high)."),
  ], "rr":[3]},
 "LRCX - Lam Research": {"tk":"LRCX","log":[
   (8,"MS: advanced-logic tool growth 42%→57% (2027E) while memory flattens at 40%, and DRAM front-end shipments +58% YTD vs logic +16% — 2026's memory-heavy mix reads cyclical; supports Insight #2 (GAA etch) with a timing qualifier; no trigger touched — conviction unchanged (high)."),
  ], "rr":[8]},
 "AMAT - Applied Materials": {"tk":"AMAT","log":[
   (8,"Logic-weighted 2027 WFE (advanced logic +57%) supports Insight #1 (broadest WFE at GAA/2nm); a Samsung 2nm second source for Graviton 6 / Axion 3 adds a ~2028 ramp, yield-gated — conviction unchanged (high)."),
  ], "rr":[8]},
 "KLA - KLA Corporation": {"tk":"KLA","log":[
   (8,"Logic carries the higher process-control intensity and a second-source 2nm yield ramp at Samsung front-loads inspection — supports Insight #1 (WFE × PC% × share) more than for LRCX/AMAT; no trigger touched — conviction unchanged (high)."),
  ], "rr":[8]},
 "TSM - Taiwan Semiconductor": {"tk":"TSM","log":[
   (8,"Samsung pitches 2nm as a second source for Graviton 6 / Axion 3 because TSMC leading-edge capacity is 'fully committed' — demand corroboration now, partial share-leak risk ~2028 if Samsung yields ramp — conviction unchanged (high)."),
  ], "rr":[8]},
 "6857 - Advantest": {"tk":"6857","log":[
   (8,"456X cites WinWay on test times doubling `[1×]` — supports the test-intensity insight; no new Advantest data — conviction unchanged (medium)."),
  ], "rr":[8]},
 "NBIS - Nebius Group": {"tk":"NBIS","log":[
   (2,"Demand-disclosure gate rewards named offtake (Meta, Microsoft) — supports Insights #1/#5; the reclaim clause adds an allocation penalty to power-ramp slips (DataOne NJ), a new route to the LOW leg, flag only — conviction unchanged (medium)."),
   (4,"Hopper rents near year highs and used H100 servers priced above 2024 support the older-vintage cash rate (Insight #6) but say nothing about Rubin-tranche ROIC; lender residual curves sit far below market — conviction unchanged (medium)."),
   (8,"IREN 90% prepay / $20.3B backlog repeats the 8 Nov notes; 'still requires billions' shows prepayment alone does not close a funding gap (Insight #2) — low signal — conviction unchanged (medium)."),
  ], "rr":[2,4,8], "risk":"- **Allocation reclaim clause (added 2026-11-30):** Nvidia reportedly now requires neoclouds to disclose client lists and per-client GPU needs before allocating, and keeps the right to reclaim hardware if a data-center project slips `[1×: The Information via Crypto Briefing, unnamed sources]`. A power-ramp delay like DataOne New Jersey (~140MW into 2027) could now cost GPU allocation as well as revenue timing. Test: Q2 2027 third-party capacity handovers. Flag only; no Conviction Trigger fired."},
 "CRWV - CoreWeave": {"tk":"CRWV","log":[
   (2,"CoreWeave carries the largest Nvidia backstop ($6.3B unsold capacity) and the most to lose as neocloud contingent commitments shrink to $32B — weakened (mild) — conviction unchanged (medium)."),
   (4,"H100 indices +29–32% y/y and CoreWeave's Ampere/Hopper fleet re-priced 30–50% above original contracts challenge the 'DDTL collateral broken' bear angle; credit leg intact (2032 notes ~14%, ~300k GPUs rolling off 2027–28) — mixed — conviction unchanged (medium)."),
  ], "rr":[2,4]},
 "NVDA - Nvidia": {"tk":"NVDA","log":[
   (2,"Allocation now runs through demand-disclosure terms, partly answering the who-funds-the-next-$50B question and squeezing phantom B300 orders; risk that marginal neocloud demand drifts to AMD/ASIC capacity; single source — conviction unchanged (high)."),
   (4,"Hopper re-contracting up to 2× and used H200 servers near new quotes support installed-base value; counterweights listed ($118B guarantee exposure, $32B neocloud commitments) — conviction unchanged (high)."),
   (5,"Customer power, not Blackwell supply, gates the next Colossus tranche; ~1 GW TVA link is a Musk claim — low signal, confirmatory — conviction unchanged (high)."),
   (7,"Four ECRA cases (~$974M via Malaysia/Thailand, incl. an OEM and a reseller ring) show diversion exposure is channel-wide, not Megaspeed-only — widens the compliance discount into Huang's 3 Dec Senate testimony; none charges Nvidia — weakened (mild); conviction unchanged (high)."),
   (9,"China Telecom 285B MoE trained on 8,192 Ascend 910C challenges the CUDA integration-cost insight inside China only and extends Bear Case / Risks #5 to 8k-card pretraining; no revenue impact vs a China-ex guide — weakened (mild, China option value); conviction unchanged (high)."),
  ], "rr":[2,4,5,7,9], "risk":"- **Diversion exposure spans the indirect channel (added 2026-11-30):** four federal ECRA cases trace ~$974M of Nvidia chips and servers to China via Malaysia and Thailand, including one ring through an OEM (Super Micro) and one through a reseller `[1×: TechBytes aggregation of DOJ filings]`. None charges Nvidia, but the breadth argues the KYC question is channel-wide rather than Megaspeed-specific, ahead of Huang's 3 Dec Senate testimony; under-funded enforcement invites a statutory vendor KYC duty. These are older cases re-aggregated, not a new action."},
 "SPCX - SpaceX": {"tk":"SPCX","log":[
   (4,"If H100s keep earning ~$3/hr three-plus years in and H200 server prices rise y/y, a 90-day-terminable CSA is less fatal because hardware re-rents — partial support for the bull rebuttal on the → CLOSE leg (D&A lives vs CSA duration); the ~50k-H200 re-rent price stays uncertain; flag only — conviction unchanged (medium)."),
   (5,"500 kV TVA tie-in Musk says adds 'almost a gigawatt' (≈2.2 GW gross envelope [est.]) vs >100 MW firm in TVA's record — enabling input for the YE26 ≥2 GW nameplate trigger, nothing fired; do not add to filed totals until a TVA filing — conviction unchanged (medium)."),
  ], "rr":[4,5]},
}
SECTORS = {
 "Sectors/DRAM & HBM Memory.md": [(1,"USTR levers (35% credit, Intel Ohio DRAM, Dalian tools) — Korean capex-mix risk; MU relative winner"),(3,"Goldman 2028 DRAM −19% / NAND −21% vs Micron Japan / Samsung 2H28-tight supply — quantified disagreement on 2028"),(6,"Samsung refused Tesla-funded capex (pricing power); Tesla AI4.5 32→24GB (small demand destruction)"),(8,"floor-without-cap LTSA claim [1×: fund]; DRAM front-end shipments +58% YTD")],
 "Sectors/NAND Memory & Storage.md": [(1,"USTR Section 301 Korea report; Japan 15% proposal, Kioxia not targeted"),(3,"Goldman 2028 NAND −21% (from −14%), Sandisk named among hardest hit — cross-thesis: SNDK 'no downside' line contradicted")],
 "Sectors/Semiconductor Capital Equipment.md": [(8,"MS advanced-logic WFE 42%→57% (2027E) vs memory flat 40% — 2027 incremental WFE dollar logic-weighted; Samsung 2nm second-source pitch (~2028)")],
 "Sectors/Neoclouds & GPU-as-a-Service.md": [(2,"Nvidia demand-disclosure + reclaim terms on neocloud allocations; contingent commitments $32B"),(4,"H100 rents +29.6% y/y, used H100 servers above 2024 prices — challenges the DDTL-collateral bear heuristic; credit leg intact"),(5,"Colossus 2 500 kV TVA tie-in (~1 GW claimed, >100 MW firm on record)")],
 "Sectors/Compute & AI Compute Accelerators.md": [(7,"four ECRA diversion cases (~$974M) — channel-wide KYC exposure"),(9,"China Telecom 285B MoE on 8,192 Ascend 910C — China substitution datapoint")],
}
MACROS = {
 "Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects.md": [(3,"Goldman 2028 conventional DRAM −19% / NAND −21% quantifies the 2028 roll-over against Micron Japan / HPE 2H28 tightness — supports the 'runs into 2027 but not beyond' call; capex stress cases are the falsifier"),(6,"Tesla AI4.5 32→24GB is a named OEM bit-content cut (weak, trimming unused content); Samsung refusing customer-funded capex is not late-cycle behaviour"),(8,"floors without caps (if real) dampen a price turn for the LTA-covered half; logic overtakes memory as the marginal WFE dollar in 2027")],
 "Macro & Technology/Sustainability of AI Capex.md": [(3,"memory ~40% of $1.2–1.3T 2028 hyperscaler capex; Goldman's volume floor needs capex growth >10% in 2028, stress cases flat to −20%"),(8,"MS WFE +38% 2027 with advanced logic +57%")],
 "Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030.md": [(5,"Colossus 2 adds a 500 kV TVA link (~1 GW claimed vs >100 MW firm on record) — grid path beside turbines; connected ≠ firm ≠ measured load")],
}
