---
date: 2026-10-22
tags: [research, Semiconductors, Compute & AI Compute Accelerators, OSAT, Semiconductor Test Equipment, ABF Substrates, Optical Networking, NVDA, 6857, AEHR, MRVL, LITE, COHR, TER]
sector: Semiconductors — Compute & AI Compute Accelerators / OSAT & Test supply chain
ticker: NVDA
source: 'https://www.theregister.com/ai-and-ml/2026/10/22/to-help-world-gorge-on-gpus-nvidia-brings-cash-bucket-to-fatten-wafer-thin-supply-chain/5304623'
source_type: news
propagated_to: ['NVDA', '6857', 'AEHR', 'MRVL', 'TER', 'LITE']
---

<!-- vault_filename: 2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news.md -->

# To Help World Gorge on GPUs, Nvidia Brings Cash Bucket to Fatten Wafer-Thin Supply Chain

## Thesis Delta

Consensus after the 21–22 October semis rout (LRCX −17%, KLAC −15%, AMAT −13% on the week [FMP, 1W 15→22 Oct], and the Morgan Stanley "hyperscaler capex growth peaking" frame) prices AI infrastructure as late-cycle, with demand the variable at risk. This announcement implies the opposite constraint. Nvidia disclosed at GTC Berlin on Wednesday 21 October that it is paying cash up front to six back-end suppliers for capacity that lands between Q2 2027 and end-2028: package substrates 2.5x, Amkor interposer capacity >300%, chip testing 2x from calendar 2026 to 2027, and SPIL co-packaged-optics (CPO) optical engines 15x by mid-2027. A supplier that expected a 2027 demand cliff would not pre-fund 2028 substrate lines, so Nvidia is effectively underwriting its own volume into 2028. The non-consensus read for the book is about where the money goes. For [[Theses/6857 - Advantest]], "test capacity doubles CY26→CY27" is a direct unit signal for SoC testers ahead of the 28 October print, and it is new versus the DSX pod note of 21 October ([[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]]). For [[Theses/MRVL - Marvell Technology]], a 15x Nvidia-controlled CPO engine ramp is a quiet negative for the switch-side DSP retimer pool. For [[Theses/AEHR - Aehr Test Systems]], the test-doubling claim is silent on burn-in, which leaves the AI-processor WLBI leg unconfirmed rather than supported.

## Summary

The Register argues that Nvidia has decided its growth now depends on the parts of the chain *around* the GPU die rather than the die itself, and that it is using its cash pile to fund suppliers directly. Huang's line at GTC Berlin, "Capacity is the constraint", is the article's frame. The outlet notes that manufacturers often invest in suppliers to create certainty and spread financial risk, but that announcing such deals at a flagship conference is "somewhat novel". It reads the disclosure as investor messaging: Nvidia wants to show it can meet demand and that the demand will last "for years". The piece lists the moves: Samsung Electro-Mechanics (SEMCO) joins the substrate chain with immediate Korean capacity, and by The Register's account about a quarter of SEMCO's substrate output goes to Nvidia by 2028. IBIDEN's plant triples, Unimicron gets a capacity reservation plus expansion, Amkor's capacity grows 300%, and SPIL's optical capacity grows 15x by mid-2027 and then doubles again by end-2028. The article closes that "Nvidia believes the AI infrastructure boom has years left to run". The Register's framing has two errors to discount. It calls the substrates "silicon substrates, aka wafers", but these are organic/ABF package substrates, not blank silicon wafers. It also calls Amkor a "Korean" packager, when Amkor is US-headquartered with large Korean operations.

Nvidia's own press release is the primary document behind the story, and it adds the dates and the test leg that The Register omits. IBIDEN's Ono Plant gets a "multibillion-dollar capacity reservation advance" (signed earlier in 2026) to reach 3x current plant capacity, with new capacity ramping from Q1 2028. SEMCO brings immediate capacity from existing Korean operations and adds upgrades and new factories in Sejong and Busan. The release says only that Nvidia will take "a significant portion" of SEMCO's total package-substrate capacity by 2028, so the "quarter" figure is The Register's alone. Unimicron's KF expansion in Taiwan adds capacity from Q2 2027 and reaches full capacity by mid-2028. The Amkor expansion is specifically interposer-wafer capacity in South Korea (>300% by end-2028). The test leg is new: Nvidia expects its total semiconductor testing capacity to double from calendar 2026 to 2027 across the US, Taiwan and Singapore. A **$1.1B capacity reservation advance to KYEC** funds new US test facilities and equipment, with high-volume production targeted for April 2027, and Singapore test expansion reaches HVM in February 2027. The release adds that "more [agreements are] underway" on substrates.

The supplementary coverage adds the money context and the mechanism. TechTimes ties the six deals to the $279B of supply and capacity commitments in Nvidia's Q2 FY2027 10-Q (as of 26 July 2026, up from $119B a quarter earlier) and puts the KYEC advance at about 0.4% of that total. It argues that test is the "final gating step": no other step can make up for a test shortfall, so doubling test capacity directly multiplies how many Rubin GPUs and Spectrum-6 ASICs can ship each quarter. It also explains why CPO is the hardest leg to build. Optical engines need photonic and electronic ICs co-packaged at wafer level with fibre arrays attached at submicron tolerances, which is why a 15x ramp in about 18 months "is considered ambitious". CPO removes the DSP retimer and cuts power by about 70% versus pluggables. TechTimes adds one caveat that matters: these are capacity targets, not shipment allocations or volumes reserved for Rubin. CryptoBriefing adds the earlier prepay history: a 13 October KYEC prepayment tied to a KYEC investment plan of up to $1.4B, a July 2026 $1.5B Amkor prepay for packaging and test, and Advantest lifting SoC-tester output to 5,000 units a year by March 2027 from 3,000 in mid-2025. It also cites Nvidia goals of doubling chip shipments in 2027 and 70% revenue growth in FY2028, both explicitly limited by memory and test supply.

The scope of the claims is narrow and should be read that way. These are reservation advances and capacity targets, with no volume commitments, no pricing and no take-or-pay terms disclosed. Most of the capacity arrives from Q2 2027 onward, which is after the Rubin ramp starts, so the practical constraint through mid-2027 is unchanged. What changes is the duration signal: Nvidia is spending cash on 2028 substrate and optics capacity, and the ABF lead time of two to three years from capex to qualified volume (per TechTimes) means these decisions also cover the platform after Rubin.

## Evidence

| Partner / item | Commitment | Timing | Tag |
|---|---|---|---|
| Aggregate substrate capacity (IBIDEN + SEMCO + Unimicron, "more underway") | **2.5x** over three years | to ~2029 | [IR] [3 sources] |
| IBIDEN Ono Plant (Japan) | multibillion-dollar reservation advance; plant to **3x** current | new capacity ramps **Q1 2028** | [IR] |
| Samsung Electro-Mechanics (Korea) | joins chain; immediate capacity; Sejong + Busan upgrades/new fabs | "significant portion" of SEMCO package-substrate capacity by 2028 | [IR] |
| SEMCO share to Nvidia | "about a quarter" of substrate output by 2028 | 2028 | [1×: theregister.com] |
| Unimicron KF expansion (Taiwan) | capacity reservation agreement | adds from **Q2 2027**; full by **mid-2028** | [IR] |
| Amkor (South Korea) | interposer-wafer capacity **>300%** | by end-2028 | [IR] |
| Amkor prior prepay | **$1.5B** for advanced packaging + test | July 2026 | [1×: cryptobriefing.com] |
| Nvidia total test capacity | **2x** CY2026 → CY2027 (US, Taiwan, Singapore) | CY2027 | [IR] |
| KYEC advance | **$1.1B** capacity reservation advance; new US test fabs + equipment | US HVM **April 2027**; agreement signed 13 Oct 2026 | [IR] [web: techtimes.com] |
| KYEC investment plan | up to **$1.4B**; Nvidia advance ≈ 79% of it | — | [1×: cryptobriefing.com] [est.] |
| KYEC record capex | $1.45B vs prior $1.14B (article says "2024"; year looks mislabelled) | — | [1×: cryptobriefing.com] |
| Singapore test expansion | HVM begins | **February 2027** | [IR] |
| SPIL CPO optical engines (Taiwan) | **15x** capacity; then another 2x (≈30x baseline) | mid-2027; end-2028 | [IR] [web: techtimes.com] |
| Advantest SoC tester output | 3,000/yr (mid-2025) → **5,000/yr** (+67%) | by March 2027 | [1×: cryptobriefing.com] |
| Nvidia supply + capacity commitments | **$279B** at 26 Jul 2026 vs $119B prior quarter | Q2 FY2027 10-Q | [1×: techtimes.com citing 10-Q] |
| KYEC advance vs commitments | ≈0.4% | — | [web: techtimes.com] |
| Nvidia shipment goal | 2x chip shipments in 2027 | CY2027 | [1×: cryptobriefing.com] |
| Nvidia FY2028 revenue growth projection | ~70%, contingent on memory + test supply | FY2028 | [1×: cryptobriefing.com] |
| CPO vs pluggable power | ~70% lower (DSP retimer removed); Spectrum-6 102.4 Tb/s | — | [1×: techtimes.com] |
| ABF capex-to-qualified-volume lead time | 2–3 years | — | [1×: techtimes.com] |
| Nvidia investment in Europe | ~$10B over the past year | — | [1×: techtimes.com, Huang] |

Derived reads [est.]:

- Test 2x against Advantest's +67% SoC-tester output implies more test hours per unit, longer cycles per device, or share for Teradyne/other ATE. The release names no ATE vendor.
- Substrate 2.5x over three years works out to about 36% a year compounded, slower than the 2x 2027 shipment goal. So substrate stays the slowest leg unless per-unit substrate area falls.

Vault links: [[Theses/NVDA - Nvidia]] (primary); holdings [[Theses/6857 - Advantest]], [[Theses/AEHR - Aehr Test Systems]], [[Theses/MRVL - Marvell Technology]]; actives [[Theses/TER - Teradyne]], [[Theses/FORM - FormFactor]], [[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]], [[Theses/2802 - Ajinomoto]] (ABF film into all three substrate partners), [[Theses/TSM - Taiwan Semiconductor]], [[Theses/AVGO - Broadcom]]. Sectors: [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]], [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]], [[Sectors/Semiconductor Test Equipment]], [[Sectors/Optical Networking & Photonics]], [[Sectors/Compute & AI Compute Accelerators]], [[Sectors/Custom Silicon & Networking Semiconductors]]. Prior notes: [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]] (same event, pods/racks, which this note does not repeat), [[Research/2026-07-27 - FORM Advantest CPO HVM Testing Bottleneck - deep-dive]], [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]], [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]], [[Research/2026-08-12 - 2802 - Ajinomoto Raises Guidance on AI Electronic Materials ABF - news]], [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]].

## Contradiction Check

**[[Theses/NVDA - Nvidia]]: supports the supply-constrained-growth thesis assumption and sharpens the balance-sheet risk.** The cash-advance model (IBIDEN multibillion, KYEC $1.1B, Amkor $1.5B in July) moves idle-capacity risk from suppliers onto Nvidia. Commitments of $279B (1×, techtimes) against a market starting to price a 2027 capex plateau mean the risk section should now carry prepay and commitment exposure as an explicit item: if hyperscaler capex flattens in 2027, Nvidia holds stranded advances and commitments rather than simply missing upside. It also challenges the consensus late-cycle frame, because Nvidia is visibly funding 2028 capacity. Together with the SpaceX 10GW/440k Rubin and Meta capex step-up notes of this week, the demand side is not where the evidence is weakening. The 70% FY2028 growth figure is single-sourced and should not enter Key Metrics untagged.

**[[Theses/6857 - Advantest]]: supports the SoC-tester volume thesis assumption heading into the 28 October result.** "Total test capacity 2x CY26→CY27" plus a KYEC US greenfield with "equipment" funded by Nvidia is the cleanest third-party volume signal for SoC ATE we have seen this cycle. The caveat is that Advantest's 5,000/yr target (+67%) is below 2x, so either test time per device is rising (positive for Advantest's content per unit) or part of the doubling goes to another vendor (TER, or Nvidia's own system-level test). Watch whether Advantest reaffirms or raises the 5,000-unit plan on 28 October. If it does not, the 2x claim is being met by someone else. HBM4 test time per stack is still unaddressed in all four sources.

**[[Theses/AEHR - Aehr Test Systems]]: neutral-to-negative on the AI-processor WLBI thesis assumption.** Nvidia's most detailed public account of its back-end chain names test houses (KYEC, Singapore) and packaging but never mentions burn-in or wafer-level burn-in. That is not evidence against AEHR, since burn-in sits inside the "testing" bucket at the OSATs. But a 2x test-capacity disclosure that does not name a WLBI step means there is still no confirmation that Nvidia-class processors move to wafer-level burn-in. The thesis should keep that leg as unconfirmed.

**[[Theses/MRVL - Marvell Technology]]: challenges the optics-DSP thesis assumption at the switch layer.** A 15x, then 30x, Nvidia-directed CPO optical-engine ramp at SPIL, with DSP retimers removed (about 70% lower power, 1× techtimes), shrinks the pluggable-DSP content per scale-out switch port on Nvidia fabrics over 2027–28. NIC-side and non-Nvidia pluggables persist, and Marvell's custom-silicon and Celestial AI photonic-fabric legs are unaffected or even validated by the push to optics. This is a mix shift worth flagging at `$sync`, not a break. The base for "15x" is undisclosed, so the absolute size could be small.

**Optics actives ([[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]])**: supports the laser-content leg (CPO engines still need external laser sources), consistent with [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]. The engine packaging value goes to SPIL/ASE, not to the laser vendors.

Mental-model triggers for `$sync`: supplier-finance and prepay chains (same pattern as [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]]); bottleneck migration from wafer to back-end (substrate, test, optics); and new supply arriving into a possible 2028 demand plateau, which is the shadow risk of every capacity reservation. Conviction-trigger touches: possible 6857 volume trigger (flag only); no conviction or status change is implied for any thesis.

## Source Excerpts

> "Capacity is the constraint." (Jensen Huang, GTC Berlin, via The Register)

> "For those deals to be announced at a major tech company's conference – as Nvidia did at its Berlin GTC gabfest – is somewhat novel, suggesting the company feels the need to show investors it is working to ensure it can meet demand for its products, and that demand will persist for years." (The Register)

> "The deal means that by 2028, about a quarter of Sammy's substrate output will go to Nvidia." (The Register)

> "NVIDIA expects its total semiconductor testing capacity to double from calendar 2026 to 2027, supported by buildouts in the U.S., Taiwan and Singapore." (NVIDIA press release)

> "NVIDIA's $1.1 billion capacity reservation advance to KYEC will support new U.S. testing facilities and equipment, with high-volume production targeted for April 2027." (NVIDIA press release)

> "NVIDIA plans to increase substrate capacity for its products by 2.5x over the next three years. The agreements below will contribute to this capacity expansion, with more underway." (NVIDIA press release)

> "One caveat is worth stating explicitly: NVIDIA disclosed these as planned capacity targets, not confirmed shipment allocations or volumes reserved exclusively for Vera Rubin." (TechTimes)

> "Advantest plans to raise production of system-on-chip testers to 5,000 a year by March 2027. That compares with 3,000 in mid-2025." (CryptoBriefing)

Also reported by: https://nvidianews.nvidia.com/news/nvidia-and-supply-chain-partners-expand-capacity-to-accelerate-ai-infrastructure-buildout (primary press release, used for dates and the test leg), https://www.techtimes.com/articles/329359/20261022/nvidia-commits-11-billion-chip-testing-targets-15x-optics-capacity-vera-rubin.htm (used for commitments and CPO mechanism), https://cryptobriefing.com/nvidia-semiconductor-testing-capacity-doubling-2027/ (used for KYEC/Amkor prepay history and Advantest tester units), https://www.taiwannews.com.tw/news/6463331 and https://www.sdxcentral.com/news/nvidia-targets-15x-optics-capacity-expansion-by-2027-to-meet-cpo-demand/ (not used for figures).
