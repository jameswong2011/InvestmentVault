---
publish: true
date: 2026-12-09
tags: [macro, technology, semiconductors, packaging, substrates, glass-core, ABF, LIDE, INTC, TSM, 2802, LPKF, BESI]
status: active
sector: ABF Substrates & Advanced Packaging Supply Chain
source: vault synthesis — Intel NEPCON Jan-2026 disclosure (78×77mm glass core, 10 RDL layers, 45µm bump pitch, no SeWaRe), TSMC C.C. Wei CoPoS 2-3yr commercialisation roadmap, Samsung E-M Sejong pilot via SEMCO + Absolics Georgia plant, DNP late-2025 pilot + FY2028 mass production, LPKF AGM Jun-4 2026 + LIDE EU/Korea patents defended 2025, BESI hybrid bonding installed base; cross-referenced against [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]], [[Theses/LPKF - LPKF Laser & Electronics]], [[Theses/INTC - Intel]], [[Theses/2802 - Ajinomoto]]
---

# Organic ABF to Glass-Core Substrate Transition

*Tracker document for the multi-year architectural transition in advanced packaging substrate cores from organic (Ajinomoto Build-up Film + MGC BT resin + glass cloth) to inorganic (glass) at the leading edge of AI accelerator + Foveros + EMIB + CoPoS packaging. Multi-source synthesis intended to be updated as inflection points hit. Companion to [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] which covers the incumbent organic-ABF oligopoly in depth.*

## Thesis Delta

- **The transition is driven by warpage, interconnect density, and reticle-size physics, not cost.** At 100×100mm body size with 14-16 build-up layers, organic ABF substrates exhibit warpage >50µm across 100mm spans vs <20µm for Intel's "Thick Core" glass equivalent (Intel NEPCON Jan-2026 disclosure). Through-glass-vias (TGVs) via LIDE enable ~10× interconnect density vs mechanical drilling in organic, and glass survives reticle-size scaling (120×180mm Intel EMIB-T 2026 → 150×200mm projected Rubin Ultra 2028) that compresses organic-substrate yield geometrically. Cost is initially adverse (glass tooling + LIDE equipment + new manufacturing line cap-ex), turning favourable only when substrate body sizes exceed ~120×120mm at production yield.

- **Three customer S-curves with different timelines: Intel ahead, Samsung middle, TSMC behind; and the market alternates between conflating them and over-distinguishing them.** Intel's Chandler line is still pilot-scale in the latest reporting (the volume ambition has moved to Rio Rancho, New Mexico, and Intel's own public commercial target is the second half of the decade; the 'Q1 2026 HVM' framing in our June draft rested on low-quality January 2026 sources and is unverified), with the $3.3B India plant on a 5-6yr buildout, which leaves Intel first on demonstrated architecture but not on proven volume. Samsung's GlaSSEM JV (SEMCO 66% / Dongwoo Fine-Chem 34%, signed 2 July 2026, ~₩480bn) targets glass-core material in 2H27 and finished glass substrates in 2028, Absolics Georgia has slipped from a 2024 target to 2027 with final customer validation targeted by end-2026, and LG Innotek and BOE sit at 2028. TSMC CoPoS has a pilot line (C.C. Wei, June 2026 AGM: mass production 2-3 years out, "no shortcuts"), trial production in 2027 and mass production in 2H28, but gen-1 CoPoS is reportedly glass-free and TrendForce puts commercial glass-core volume (TSMC working with Ibiden and Innolux) after 2030. DNP's Kuki pilot line began phased operation in December 2025 with line operation planned for 2028 and mass production targeted for FY2030. Rapidus 2027+. The new variable is Nvidia pull: Nvidia has reportedly asked substrate makers to accelerate glass before 2028 and SCHMID names Nvidia, Intel and AMD supply chains for its glass-core equipment, though TGV metallisation is unfinished and final customer qualification incomplete (SCHMID, September 2026). The Tier-1 substrate customer programs now span 4-6 years of mass-production timing variance: equipment vendors (LPKF, BESI) see orders 12-24 months before mass production at each customer; substrate vendors and dielectric incumbents (Ajinomoto, Ibiden, Unimicron) lose share at the leading edge over a staged 2027-2032 window, not in a single 2028 cliff.

- **The equipment-S-curve leads the substrate-end S-curve by 12-24 months, and this offset is mispriced bilaterally.** Equipment vendors (LPKF for LIDE, BESI for hybrid bonding, AMAT/LRCX for CMP + deposition) need tool orders 12-24 months before substrate volume production at customers. Glass-substrate enablement implies LPKF tool revenue ramp 2026-2027; substrate-vendor revenue ramp 2028-29; AI accelerator revenue impact 2029-30. Sell-side models compress these three S-curves into a single timeline anchored on substrate-end mass production, which (a) makes equipment vendors look "early" in 2026-27 cash terms and (b) makes substrate-end disruption look "late" in incumbent-displacement terms. The actual sequence creates a 3-year window where equipment vendors compound while incumbent organic-ABF substrate vendors retain peak earnings. The 2026 leg of this claim has not validated on schedule: LPKF's nine-month 2026 revenue fell 28.1% to €60.3M on flat order intake (€65.1M), full-year guidance was cut to €93-100M (adjusted EBIT margin -7.0% to -2.5%), and the first named evidence of a glass ramp is a 23 September letter of intent for NEXAR LIDE systems from an unnamed Asian packaging manufacturer that already runs and has fully qualified LIDE, followed by a mid-single-digit €M order on 16 November, so the equipment lead holds in direction but has arrived later and smaller than the June framing implied and the 'compounding' window now depends on Samsung and Absolics qualification landing in 2H27.

- **For the vault, this is the macro thesis-fabric that connects [[Theses/LPKF - LPKF Laser & Electronics]] (LIDE qualification-gate duopoly), [[Theses/INTC - Intel]] (glass-substrate first-mover + Foveros/EMIB-T enabler), [[Theses/2802 - Ajinomoto]] (incumbent ABF dielectric monopolist: long-term displacement vector but durable through 2030), [[Theses/BESI - BE Semiconductor Industries]] (hybrid bonding adjacency to 3D structures on glass), [[Theses/TSM - Taiwan Semiconductor]] (CoPoS customer for glass), and [[Theses/5332 - TOTO Ltd]] (ceramic substrate adjacent alternative).** It also introduces new monitoring candidates: Corning (NYSE: GLW) glass-panel supplier, Schott AG (private), AGC (5201.T) glass-panel supplier, Absolics (SKC + Hansol Chemical JV), Samsung Electro-Mechanics (009150.KS), and DNP (7912.T).

- **Real adoption is gated by substrate-customer yield curves, qualification matrix depth, and Ajinomoto's defensive product roadmap, not by laser-process readiness.** LIDE technology has been at production-ready spec since 2023 (LPKF dozens of installed tools globally; Plan Optik smaller scale). The binding constraint is the substrate-customer side: yield ramps at Samsung E-M + Absolics + DNP + TSMC + Intel, qualification cycles 18-36 months per substrate-vendor × customer pair, and Ajinomoto's incentive to develop a glass-core-compatible ABF variant (preserving the dielectric-film monopoly while ceding the core material). The near-term constraint sits on the organic side instead: ABF substrate lead times run 48-56 weeks, Ajinomoto raised its FY3/27 forecast on 6 August on AI electronic-materials demand (a ~30% ABF price rise from Q3 2026 is reported), and Nvidia disclosed on 21 October reservation advances funding Ibiden (3× Ono plant capacity from Q1 2028), Unimicron (KF expansion from Q2 2027, full capacity by mid-2028) and SEMCO, which lengthens the window in which organic substrates earn peak returns and lowers the urgency of a glass switch at the volume end of the market. Base case adoption (June 2026 estimate, not re-derived; the 2027 figure now rests on 2H27 qualifications at Samsung and Absolics and we would hold it at the low end): ~5-10% of leading-edge AI substrate volume 2027, ~25-35% by 2030, ~50-65% by 2033. Mainstream foundry/server substrate stays predominantly organic ABF through 2030+: economics do not pencil below 80×80mm body size.

## Summary

Dai Nippon Printing has committed [¥43B over FY2026–28 at Kuki](https://www.global.dnp/en/news/detail/2026/12/03/), with the new line due to start operating in 2028, mass production targeted for FY2030 and ¥30B in annual sales targeted for FY2032. This puts a price on the supplier’s willingness to build ahead of demand, and two years between operating the line and expecting volume; it gives equipment vendors an earlier opportunity without establishing which vendor wins or how many glass cores customers will buy. As of 9 December we would bring the volume case forward only on a named production package, evidence of acceptable yield after assembly and repeat orders. In the meantime the SK hynix and Marvell positions depend on substrates reaching qualified accelerator and custom-silicon programmes, with organic supply still able to serve them.

The glass-core substrate transition is the architectural endpoint of three converging physical limits in the organic-ABF substrate stack: (a) **substrate body-size scaling** driven by AI accelerator reticle-size growth (50×50mm Skylake 2015 → 80×100mm B200/B300 2025 → 120×180mm Intel EMIB-T 2026 → 150×200mm projected Rubin Ultra 2028), where organic ABF yield drops geometrically with area at 60-70% on advanced bodies and approaching uneconomic territory above 120mm; (b) **interconnect density requirements** at AI-accelerator-class signal/power density, where 10× density via TGV becomes binding above 14-16 build-up layers and 45µm bump pitch; and (c) **warpage tolerance** at sub-20µm across 100mm spans for hybrid-bonding and ultra-flat HBM stack assembly: glass-cores demonstrate this naturally while organic ABF requires increasing process complexity to control thermal-mechanical stress. Cost is initially adverse (new manufacturing lines + LIDE equipment + glass-panel handling + qualification matrix), turning favourable only as substrate body sizes exceed organic-ABF economic crossover (~120mm) at scaled volume.

The customer ecosystem materialised through 2024-2026 and is now in pilot-to-production transition. **Intel** is structurally first: Chandler Arizona pilot line demonstrated (NEPCON Japan, January 2026) the "10-2-10" architecture (78×77mm glass core, 10 RDL layers top and bottom), <20µm warpage across 100mm and 45µm bump pitch in zero-microcrack ("no SeWaRe") condition, but remains pilot-scale with the volume ambition shifting to Rio Rancho and a public commercial target of the second half of the decade; Intel's $3.3B India plant has a 5-6 year buildout, and its nearer-term packaging pull is on organic substrates (Google TPU v9 on EMIB-T 1H28 and Trainium 3 on EMIB-M 1H27 per DIGITIMES, with Intel naming the shortage of advanced organic substrates as a limit on EMIB output on its Q3 2026 call). **Samsung Electronics** is mid-stack: Samsung Electro-Mechanics (SEMCO) operates the Sejong pilot line with Chemtronics + LPKF partnership disclosed May-2024 and has formed the GlaSSEM JV with Dongwoo Fine-Chem (glass-core material 2H27, finished substrates 2028), while Absolics (SKC + Hansol Chemical JV, SKC now ~82% after the September 2026 rights offering) has built the Georgia line but slipped from 2024 to a 2027 mass-production target pending first-customer qualification. **TSMC's CoPoS** is structurally behind: pilot line in place 2026 (earlier vault drafts cited VisEra), trial production 2027, mass production 2H28 per C.C. Wei's explicit "no shortcuts" roadmap, with gen-1 reportedly glass-free and glass core after 2030. **DNP** (Dai Nippon Printing) began phased operation of its Kuki TGV glass-substrate pilot line in December 2025 and on 3 December committed ¥43B to the next line, with operation scheduled for 2028 and mass production targeted for FY2030. **Rapidus** is the Japanese state-backed wildcard at 2027+ via the PACE consortium.

The equipment-side enablement is dominated by the **LIDE process** (Laser-Induced Deep Etching), the femtosecond-pulse + chemistry-etch combination that creates through-glass-vias without microcracks at production yield. **LPKF + Plan Optik are the only two vendors with proven LIDE-at-scale globally**; LPKF dominates with dozens of installed tools at Tier-1 customers + 12+ year head start + LIDE core patents defended in EU (Apr-2025) and Korea (Sep-2025), though the CEO has since conceded share falling from ~80% to ~70% and named TRUMPF and SCHMID as the top threat (per the LPKF thesis). A full glass-packaging line consumes a 4-tool LIDE stack (drilling + multilayer-glass bonding + glass-package singulation + CPO waveguide structuring) at ~€13M up-front equipment + €1.5-2M annual service per line, ~3× the consensus single-tool model. **BESI's hybrid bonding** is the complementary process for 3D-stacked structures on glass cores. **Corning + Schott + AGC + Nippon Electric Glass (NEG)** supply the underlying glass panels at sizes up to 550×650mm (AGC), 510×515mm (Schott), 515×515mm (Corning).

The structural alpha is not where retail attention concentrates. The widely-discussed names (Intel, TSMC, Samsung, NVIDIA via substrate consumption) are correctly priced or hyped; the under-priced qualification-gate plays sit at five distinct layers: (a) **LIDE equipment duopoly** (LPKF + Plan Optik) with patent moat and customer-co-qualification stickiness; equipment-S-curve leads substrate-end by 12-24 months; (b) **Glass-panel oligopoly** (Corning + Schott + AGC + NEG) with industrial-glass manufacturing barriers and qualification-history advantages; (c) **Glass substrate fabrication new entrants** (Absolics SKC/Hansol, JNTC Korea, Samsung E-M, DNP) emerging in greenfield economics outside the organic-ABF oligopoly; (d) **Hybrid bonding equipment** (BESI's D2W process) for 3D-stacked structures on glass that don't tolerate microbump-on-organic; (e) **Incumbent organic-ABF stack** (Ajinomoto + MGC + Ibiden + Unimicron + Shinko + Nan Ya + AT&S) facing slow displacement at the leading edge but retaining peak earnings through 2028-2030 due to the multi-vendor × multi-customer requalification matrix. The shared characteristic across these five categories: qualification-gate barriers (12-36 months per pair) compound regardless of which customer (Intel vs TSMC vs Samsung) ultimately leads on volume timing.

## Framework / Mental Model

### "Three physics constraints, not cost arbitrage"

| Conventional framing | Correct framing |
|---|---|
| Glass substrates compete with ABF on cost | Glass substrates compete on warpage, density, and reticle-size physics first; cost crossover comes later at scale |
| TSMC/Intel/Samsung all transition in 2027-28 | Intel 2026-30 / Samsung 2027-30 / TSMC 2028-31: three staggered S-curves |
| Substrate vendors get displaced by glass | Substrate vendors retain organic-ABF revenue at trailing edge; new vendor cohort enters at glass leading edge |
| Bull case: glass substrates dominate by 2030 | Bull case: ~25-35% of leading-edge AI substrate by 2030; organic + glass co-exist for 5-10 years |
| Ajinomoto loses the franchise | Ajinomoto retains the dielectric layer on glass cores via product extension; loses ~20-40% leading-edge volume by 2032 in the displacement scenario |

### Architecture fork: organic-ABF vs glass-core substrates

| Dimension | Organic-ABF substrate (incumbent) | Glass-core substrate (challenger) |
|---|---|---|
| **Core material** | Mitsubishi Gas Chemical BT resin + glass-cloth reinforcement (~400-800µm) | Solid glass plate (AGC / Schott / Corning / NEG) at 200-1000µm |
| **Dielectric film** | Ajinomoto Build-up Film (ABF): ~95% share at <2 microns precision | Surface dielectric still TBD: could remain Ajinomoto-compatible epoxy buildup OR shift to polyimide/alternative |
| **Through-via process** | Mechanical drilling + plasma etch + Cu plating | LIDE (femtosecond laser modify + chemistry etch + Cu plating): 10× density at zero microcrack |
| **Body size economic limit** | ~120×120mm at acceptable yield | ~200×300mm projected; reticle-size scaling natural |
| **Layer count** | 14-16 build-up layers typical at AI accelerator class | Sub-20 RDL layers theoretical; 10-RDL demonstrated Intel (NEPCON Jan 2026) |
| **Warpage (per 100mm span)** | >50µm at advanced spec | <20µm demonstrated by Intel "Thick Core" |
| **Bump pitch** | ~45µm at advanced ABF | ~10µm theoretical; 45µm demonstrated Intel (NEPCON Jan 2026) |
| **Substrate vendor cohort** | Ibiden + Unimicron + Nan Ya + Shinko + AT&S (5-player oligopoly) | Samsung E-M + Absolics + SEMCO + DNP + JNTC + TSMC-internal (greenfield entrants) |
| **Equipment vendor** | AMAT/LRCX/KLAC (deposition + etch + inspection) | LPKF + Plan Optik (LIDE duopoly); BESI hybrid bonding; AMAT/LRCX adjacent |
| **Mass-production timing** | Mature; declining at leading edge 2028-30 | Intel pilot (Chandler; Rio Rancho volume site, public target 2H of decade); Samsung GlaSSEM core 2H27 / substrates 2028; Absolics 2027 (slipped from 2024); TSMC CoPoS 2H28 on organic, glass after 2030 (reported); DNP FY2030 target (line starts 2028) |
| **Hyperscaler/foundry posture** | Required for all advanced packaging through 2030+ | Greenfield AI-substrate enabler for highest-density packaging |

The strategic implication: hyperscalers + foundries operate **both architectures in parallel**: leading-edge AI accelerators on glass-core; trailing-edge AI accelerators + standard server CPUs + memory packages on organic ABF. Total substrate-equipment TAM expands; any single-architecture bet (e.g., "Ajinomoto is dead") is fragile through 2030.

### Historical analog: Ajinomoto Build-up Film displacing ceramic substrates (1996-2008)

The closest historical analog is the previous substrate architectural transition: **ceramic substrates (LTCC/HTCC, dominated by Kyocera + NGK + Ibiden + Shinko, 1980s-1990s) → organic ABF substrates (Ajinomoto + Ibiden Intel partnership)**. Timeline:

- **1996**: Ajinomoto invents ABF dielectric in the "Fine Chemicals" division (originally amino-acid chemistry)
- **1998-1999**: Intel co-qualifies ABF for Pentium III flip-chip BGA substrate; Pentium III ships 1999 as first volume product
- **2000-2005**: Ibiden + Shinko + Unimicron + Nan Ya PCB scale ABF substrate manufacturing capacity; ABF displaces ceramic at flip-chip class
- **2005-2008**: Ceramic substrates retreat to RF + automotive + LTCC-specialty niches; ABF reaches dominant share for high-end flip-chip BGA

**Total transition time: ~10-12 years from invention to dominant share at the leading edge.** Ceramic substrates did NOT disappear: Kyocera retains the LTCC/HTCC franchise in automotive, RF, space, defense to this day. The displacement was confined to the highest-volume flip-chip BGA segment.

**Applied to glass-core transition**: invention of LIDE (Laser-Induced Deep Etching) circa 2013-2015 → first commercial proof-points 2020-2024 → Intel pilot 2026 → Samsung and Absolics 2027-28 → TSMC CoPoS 2028-29 on organic with glass after 2030 (reported) → broad leading-edge displacement 2030-2033, with the TSMC leg now the one most likely to slip. Total transition ~15-18 years on a slightly longer timeline than ABF because (a) glass requires whole-substrate-vendor cohort transition (not just dielectric chemistry), (b) the customer end-market scaling (AI accelerator + Foveros + CoPoS reticle-size growth) is the demand-pull that makes glass economically rational at scale rather than physics-mandatory. The ABF stack does NOT disappear: Ajinomoto + Ibiden + Unimicron retain the trailing-edge organic-ABF franchise through 2030 and likely beyond at server CPU, memory, mid-tier AI accelerator class.

### Historical analog: 48V displacing 12V in OCP racks + 12V→48V industrial transitions

The 48V over 12V transition in Open Compute racks took ~8 years from spec (~2014) to majority adoption (~2022) when Hopper-era HGX broadly shipped on 48V. The substrate architectural shift has the same gating mechanism (architectural change driven by physics at the compute layer) but moves slower because (a) substrate vendors are 5-player oligopoly with multi-year qualification cycles, vs the 48V transition where the silicon vendor (NVIDIA) had direct roadmap control; (b) the rate-limiting factor is downstream substrate-customer yield qualification, not upstream technology readiness.

### The bottleneck cascade

Five layers, each with a binding constraint that gates the next:

1. **Glass-panel supply** (Corning + Schott + AGC + NEG): industrial-glass manufacturing capacity + dimensional precision at panel sizes 500-650mm + qualification-history advantages. Binding constraint: panel-supplier capacity at advanced spec (550×650mm AGC). Beneficiary: Corning (NYSE: GLW), Schott (private), AGC (5201.T), NEG (5214.T).

2. **LIDE equipment installation** (LPKF + Plan Optik): qualification-gate duopoly with patent moat. Binding constraint: customer co-qualification capacity (each customer needs 12-24 month qualification cycle on first tool). Beneficiary: [[Theses/LPKF - LPKF Laser & Electronics]], Plan Optik (private).

3. **Glass-substrate fabrication** (Samsung E-M + Absolics + SEMCO + DNP + JNTC + TSMC-internal): qualification of new substrate vendors at customer end + yield ramp. Binding constraint: substrate-vendor yield maturity + customer multi-vendor qualification matrix (5+ vendors × 5+ customers × 18-36 months per pair). Beneficiary: SKC (011790.KS), Samsung E-M (009150.KS), DNP (7912.T), JNTC (Korean private), various Chinese glass-substrate state-backed entrants.

4. **Hybrid bonding for 3D structures on glass cores** ([[Theses/BESI - BE Semiconductor Industries]]): glass-core enables hybrid-bonded multi-die assemblies that don't tolerate microbump-on-organic at advanced HBM5+ density. Binding constraint: BESI Kinex bonder capacity + customer pull-through from 3D structures. Beneficiary: BESI, AMAT (9% BESI stake).

5. **Customer end-market scaling** (Intel + Samsung + TSMC + DNP + Rapidus → NVIDIA + AMD + AVGO + Apple): AI accelerator reticle-size + signal-density growth that makes glass economically necessary. Binding constraint: AI accelerator volume sustaining the substrate body-size growth curve. Beneficiary: [[Theses/INTC - Intel]] (early pilot, no demonstrated HVM), [[Theses/TSM - Taiwan Semiconductor]] (CoPoS path), [[Theses/NVDA - Nvidia]] (potential large-package customer; glass selection unconfirmed), [[Theses/AMD - Advanced Micro Devices]], [[Theses/AVGO - Broadcom]].

The cascade matters because the layer with the slowest-moving bottleneck sets the adoption pace for the whole chain. Today the binding layer is **substrate-customer yield qualification at Samsung E-M / Absolics / SEMCO / DNP / Intel Chandler**: the equipment is ready (LPKF), the glass panels are ready (Corning/Schott/AGC), but the substrate-vendor-level yield ramp is the choke point that determines whether 2027 mass production happens on schedule. On the evidence to December 2026 that choke point has not cleared (Absolics final validation targeted by year-end, SEMCO customer evaluations ongoing, SCHMID's TGV metallisation unfinished), and the AI-substrate bottleneck that binds today is organic (build-up lines and Nittobo T-glass), which makes glass an option on 2028+ rather than a relief valve for 2026-27 shortages (Semis #8: the architecture transition relocates the bottleneck, but the old layer is still the one binding).

## Substrate body-size and architecture trajectory

| Generation (year) | AI accelerator | Body size | Layer count | Yield (mature) | Substrate generation |
|---|---|---|---|---|---|
| Skylake-EP (2015) | Intel Xeon | 50×50mm | 8-10 | 90-95% | Consumer CPU ABF |
| Sapphire Rapids (2022) | Intel Xeon | 70×70mm | 12-14 | 80-90% | Server CPU ABF |
| H100 (2022) | NVIDIA Hopper | 70×80mm | 12-14 | 75-85% | Standard AI accelerator ABF |
| B100/B200 (2024) | NVIDIA Blackwell | 80×80mm | 14-16 | 70-80% | Advanced AI accelerator ABF |
| B300 / Hopper Ultra (2025) | NVIDIA | 80×100mm | 14-16 | 65-75% | Advanced AI accelerator ABF |
| Intel EMIB-T (2026) | Intel 24-HBM-stack | 120×180mm | 16+ | 55-65% est | Intel + ABF + EMIB-T |
| Rubin (2026) | NVIDIA Rubin | 100×100mm | 14-16 | 60-70% | Advanced AI accelerator ABF |
| Intel Glass Pilot (Q1 2026) | Intel 10-2-10 | 78×77mm | 10 RDL × 2 | Pilot scale | **Glass core** |
| Samsung 2027 target | Samsung internal + 3rd party | ~100×100mm | 12-16 | Pre-HVM | **Glass core** |
| TSMC CoPoS 2027 | TSMC for hyperscaler ASICs | 100×100mm+ | 14+ | Pre-HVM | Panel-level; gen-1 reportedly glass-free, glass core after 2030 |
| Rubin Ultra Kyber (2027; rack reportedly slipped to 2028, SemiAnalysis, Nvidia says roadmap intact) | NVIDIA | ~120×120mm projected | 16+ | 50-60% est | Organic CoWoS-L reported; glass unconfirmed |
| Feynman generation (2028+) | NVIDIA | 150×200mm projected | 18+ | n/a | **Glass core dominant** (June 2026 projection; Nvidia reportedly asking suppliers to pull glass ahead of 2028) |

The decisive number is **substrate-body area divided by mature-yield**: organic ABF at 120×180mm × 55-65% yield produces 35-45% scrapped material per panel, uneconomic at scale. Glass cores at 78×77mm × pilot-scale yield (Intel Q1 2026) demonstrate the warpage + density advantages but have not yet proven HVM yield economics at the 100mm+ body sizes that Rubin / Rubin Ultra / Feynman generation actually require. The 2026-2028 window is the proving period: equipment vendors compound on installation revenue; substrate-end vendors prove yield; AI accelerator customers commit volume.

## Customer adoption timeline and capex commitments

| Customer | Pilot start | First HVM target | Mass production target | Capex commitment (est) | Equipment / substrate partners |
|---|---|---|---|---|---|
| **Intel** | 2023 R&D; Chandler pilot 2024 | Chandler pilot-scale ($1B+ Chandler; Q1 2026 'HVM' unverified); Rio Rancho named as volume site | Public target 2H of decade; 2030+ for full HVM at 18A/14A class | $3.3B India plant (5-6yr buildout); Chandler $1B+ pilot; total $5-7B 2024-2030 | LPKF + Schott (Mar-2024 BusinessKorea); Absolics Arizona pilot |
| **Samsung Electronics** | Samsung E-M Sejong pilot 2023-24 | Sejong full pilot 2026; customer evaluations ongoing (SEMCO denied Aug-2026 reports of failed qualification) | GlaSSEM JV (SEMCO 66% / Dongwoo Fine-Chem 34%, ~₩480bn, Pyeongtaek): core material 2H27, finished substrates 2028 | $2-4B est across Samsung E-M + Absolics Georgia + SEMCO | LPKF + Chemtronics May-2024 partnership; Absolics Georgia plant |
| **TSMC CoPoS** | Pilot line 2026 (C.C. Wei, Jun-2026 AGM; earlier vault drafts cited VisEra) | Trial production 2027 | 2H28 mass production; gen-1 reportedly glass-free, glass core after 2030 (TrendForce, Jun-2026) | $5-8B est across CoPoS-specific lines (within the $60-64B FY26 capex guide reaffirmed on the Q3 2026 call) | PACE consortium qualification; Ibiden + Innolux on glass core; likely LPKF + Plan Optik LIDE |
| **DNP (Dai Nippon Printing)** | Kuki pilot line, phased operation from Dec-2025 | Sample evaluations; new line operates in 2028 | FY2030 mass production target | ¥43B FY2026–28 | Tool supplier not named in DNP release |
| **Rapidus** | Japanese state-backed pilot 2026 | 2027 small volume | 2028+ | $5-7B Japanese state capital allocation (BLOC fund) | Likely LPKF + Tier-1 Japanese substrate partners |
| **Absolics (SKC + Hansol Chemical JV)** | Sejong 2024 + Georgia line built; embedded samples in package-level reliability (SKC, Jul-2026); final validation targeted end-2026 | 2027 Georgia (slipped from 2024) | 2028-29 mass production | $1.4B+ Georgia plant capex; +₩92.1bn Sep-2026, ₩373.1bn total commitment | SKC + Hansol Chemical; LPKF-aligned for LIDE |
| **LG Innotek / BOE** | LG Innotek showed at KPCA Show 2026; BOE 24-layer >100×100mm, 15:1 TGV, customer validation underway | BOE investment-decision gate 1H27 | LG Innotek 2028; BOE no earlier than 2028 | n/a | Per TrendForce, Sep-2026 |
| **JNTC Korea** | Vitrion-foundry partnership early-2025 | Already shipping low-volume substrates via Vitrion | 2027-28 mass production | $0.5-1B est | LPKF (Vitrion partnership) |
| **Chinese state-backed entrants** | 2025-26 pilot | 2027-28 small volume | 2030+ for domestic-China substrate | $3-5B state capital | Locked out of LPKF/Plan Optik; alternative TGV processes |

**Total committed capex through 2030: ~$18-30B across announced glass-substrate manufacturing programs.** This is roughly 3-5× the equipment-vendor TAM that LPKF + BESI + Corning + Schott + AGC capture at the highest level of the value chain. Substrate-vendor revenue ramp is back-loaded to 2028-2030; AI accelerator customer cost-savings materialize 2029-2032.

## Where the structural alpha sits

The widely-discussed glass-substrate names (Intel as customer, NVIDIA via reticle-size scaling) are correctly priced or hyped via downstream demand-pull. The under-priced opportunities concentrate in qualification-gate sub-layers:

### Equipment-side (12-24 month lead on substrate-end S-curve)

**[[Theses/LPKF - LPKF Laser & Electronics]]: LIDE qualification-gate duopoly.** Market cap has fallen from ~€590M at the June-4-2026 AGM (where the CEO refused a capital raise) to ~€173M at 26 November 2026 per the thesis numbers refresh. The thesis: Street models tool-1 only (~€3.5-5M LIDE-A drilling); LPKF disclosed 4-tool line (drilling + bonding + singulation + CPO waveguide structuring) ~€13M + €1.5-2M annual = ~3× per-line content gap; LPKF + Plan Optik only proven LIDE-at-scale (patents defended EU Apr-2025 + Korea Sep-2025). The binary Q2-2026 LIDE production-order test was missed (goalposts moved to end-2026) and cash fell from €5.8M to €4.0M by August; the 23 September LOI for NEXAR LIDE systems and the 16 November mid-single-digit €M order partially answer it, against nine-month revenue of €60.3M (-28.1%) and FY2026 guidance cut to €93-100M. Thesis stays draft, medium (watch-not-add per the 9 July thesis log).

**[[Theses/BESI - BE Semiconductor Industries]]: D2W hybrid bonding for 3D structures on glass.** ~67% D2W hybrid-bonding share; 150+ installed bonders at 18 customers; March 2026 SK Hynix mass-production Kinex order; Q3 2026 orders of €342.6M (+96%) with year-to-date hybrid-bonding orders more than 2× 2025 (Besi Q3 print, 27 October). Glass-core substrates enable hybrid-bonded multi-die assemblies that don't tolerate microbump-on-organic at advanced density. BESI structurally benefits from both the HBM hybrid-bonding transition (HBM5 2028-29) and the glass-core enablement of 3D structures (Foveros Direct / SoIC variants). MEDIUM conviction in current vault book.

**Corning (NYSE: GLW): uncovered glass-panel supplier.** Specialty glass at 515×515mm panel size with EAGLE XG® formulations. Industrial-glass manufacturing barrier + customer qualification history. Not in current vault book; candidate for `/thesis GLW` after Intel HVM volume confirms substrate-end demand.

**Schott AG (private): uncovered glass-panel supplier.** BF 33 glass substrate for laser drilling; 510×515mm panels. Privately held; no listed-equity exposure path. Industrial context only.

**AGC (5201.T): uncovered Japanese glass-panel supplier at largest panel size.** 550×650mm panels. Largest format among glass-panel suppliers; enables panel-level packaging economics. Candidate for `/thesis 5201` if Samsung Sejong + TSMC CoPoS volume confirms panel-level packaging demand.

### Substrate-vendor side (greenfield entrants at the leading edge)

**Absolics (private JV: SKC 011790.KS + Hansol Chemical 014680.KS).** Georgia plant; Intel-aligned. Listed-equity exposure via SKC (70.05% → 82.37% after the September 2026 rights offering, in which AMAT under-subscribed) and Hansol Chemical; IBK Securities names first-customer mass-production qualification as the key variable for SKC's share price, and reports naming AMD and AWS as sample customers are unconfirmed by Absolics. Both Korean mid-caps with mixed exposure to other businesses. Candidate for /thesis SKC or Hansol after first glass-substrate revenue prints.

**Samsung Electro-Mechanics (009150.KS): uncovered Korean substrate vendor.** Captive Samsung Galaxy AP + Exynos substrate plus external substrate business; ~3-4% global ABF substrate share + emerging glass-substrate position via SEMCO Sejong pilot and the GlaSSEM JV; Nvidia's October 2026 disclosure that it will take a 'significant portion' of SEMCO package-substrate capacity by 2028 makes organic the larger near-term earnings driver. Listed mid-cap; cleaner equity exposure than Absolics. Candidate for `/thesis 009150`.

**DNP (7912.T): uncovered Japanese printing conglomerate with glass substrate exposure.** Glass-substrate program in phased pilot operation at Kuki since December 2025, with line operation planned for 2028 and mass production targeted for FY2030. DNP is a diversified ¥1.5T revenue printing + electronics + packaging conglomerate; glass substrates would be a small but high-growth segment. Listed large-cap with significant non-substrate exposure. Candidate for /thesis 7912 if glass-substrate volume materializes.

### Incumbent organic-ABF stack (slow displacement; durable through 2028-2030)

**[[Theses/2802 - Ajinomoto]]: incumbent ABF dielectric monopolist.** ~95% share; Kawasaki single-facility; trade-secret-protected chemistry IP. Per [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] §ABF monopoly durability, glass-core substrate scaling at the leading edge from 2030+ is the most credible structural-bearish path if Ajinomoto fails to develop a glass-core-compatible variant (epoxy buildup over glass). 4+ year window for Ajinomoto product extension. The thesis is active, medium (frontmatter at 3 December 2026); the 6 August forecast raise (FY3/27 business profit ¥197B → ¥202B) on AI electronic-materials demand and a reported ~30% ABF price rise from Q3 2026 make this a near-term tailwind, no glass-compatible dielectric had been announced by December 2026 (Thintronics, a rival film start-up, has disclosed no substrate-vendor qualification), and long-term displacement risk is priced low.

**Ibiden (4062.T, uncovered): ABF substrate #1 (~30-35% global share).** Intel-anchor partnership 1998-present; 16-layer high-end AI substrate process. Loses Intel substrate volume gradually 2027-30 as Intel transitions to glass at top accelerator class; retains server CPU + lower-end AI substrate franchise through 2030+; Nvidia's 21 October reservation advance triples the Ono plant from Q1 2028, which extends the organic earnings window before any glass displacement. Candidate for `/thesis 4062` from the "incumbent durability + displacement timing" angle.

**Unimicron (3037.TT, uncovered): ABF substrate #2 (~22-25% global share).** TSMC CoWoS carrier-substrate primary supplier. TSMC CoPoS at 2028-29 mass production = direct Unimicron displacement risk at advanced AI substrate class, though the reported glass-free gen-1 CoPoS and glass core after 2030 push that risk later, and Unimicron's KF expansion (from Q2 2027, full capacity by mid-2028) is under an Nvidia capacity reservation. Candidate for `/thesis 3037` from the same angle.

**Mitsubishi Gas Chemical (4182.T, uncovered): BT resin core supplier ~70-80% global share.** BT resin is the structural inner core for organic ABF; glass-core substrates entirely replace this material at the leading edge. Smaller revenue contribution than Ajinomoto but structurally similar monopoly. Candidate for `/thesis 4182` from the "second monopoly within the substrate stack" angle.

### Foundry / IDM end-customer side (timing-arbitrage)

**[[Theses/INTC - Intel]]: glass-substrate early pilot, no demonstrated HVM.** Chandler pilot line (volume ambition at Rio Rancho, public target 2H of decade; the earlier 'Q1 2026 HVM' wording is unverified) + India $3.3B 5-6yr buildout. EMIB-T at 120×180mm 24-HBM-stack package at $120-180/package (Bernstein) vs CoWoS-L $900-1,000 = potential cost leadership in advanced packaging if glass + EMIB-T converges to scale. Per [[Theses/INTC - Intel]], the thesis is monitoring, LOW conviction (frontmatter at 3 December 2026), so the glass first-mover framing is optionality rather than support; the near-term Intel packaging pull is organic EMIB (Google TPU v9 EMIB-T 1H28, Trainium 3 EMIB-M 1H27 per DIGITIMES; an unconfirmed 20 November report has Google EMIB-T yields short of target and volume returning to TSMC; Intel named advanced organic substrate supply as a limit on its Q3 2026 output).

**[[Theses/TSM - Taiwan Semiconductor]]: CoPoS path to glass.** Pilot line 2026 + trial production 2027 + mass production 2H28, with gen-1 reportedly glass-free and glass core after 2030. TSMC retains CoWoS franchise through the transition; CoPoS is incremental rather than displacement, and the Q3 2026 call (shortage on the back end, a third-party interposer deal) keeps CoWoS the binding packaging layer. The thesis is active, HIGH conviction (frontmatter at 3 December 2026); glass-core adds optionality on TSMC's substrate vertical-integration scenario only after 2030.

## Catalysts and signposts

**Near-term (December 2026 to Q1 2027):**
- **LPKF year-end order test**: the June-4 AGM commitment of Q2-2026 LIDE production orders was missed and re-cut to end-2026; the 23 September NEXAR LOI and 16 November mid-single-digit €M order are partial answers, and conversion of the LOI to firm named-customer POs (Absolics Georgia is the nearest candidate per the [[Theses/LPKF - LPKF Laser & Electronics]] thesis) is the binary that remains.
- **Absolics final customer validation** (targeted end-2026) and the first-customer mass-production qualification that IBK flags as the SKC share-price variable.
- **TSMC Q4 2026 print (January 2027)**: first 2027 capex guide (the TSM thesis tests a ≥$70B leg) and any CoPoS roadmap change after the June 'pilot line in place, 2-3 years' statement.
- **SEMICON Japan (December 2026)**: substrate-vendor and glass-panel disclosures; LPKF/Plan Optik competitive intelligence.
- **Resolved since June**: TSMC Q2 print (CoPoS gen-1 reportedly glass-free; packaging 10-20% of a $60-64B capex), Intel Q3 (29-30 October; advanced organic substrates named as an EMIB limit, no glass milestone) and LPKF's nine-month report (29 October). Samsung Q2, DNP H1 FY2026 and SEMICON West glass commentary were not verified for this refresh.

**Medium-term (3-12 months):**
- **1H27**: BOE glass-substrate investment-decision gate; Unimicron KF capacity and Nvidia-funded test and substrate capacity begin landing from Q2 2027, which tests how long the organic bottleneck outlasts the glass timeline.
- **Intel Q4 2026 + Q1 2027 earnings**: Chandler/Rio Rancho glass progress, EMIB-T yield at Google (the 20 November shortfall report is unconfirmed), any India plant timeline updates
- **Annual reports / investor days** (March-April 2027): first full-year glass-substrate revenue disclosure at multiple substrate vendors

**Long-term (12-36 months):**
- **2027 mass production starts**: Samsung GlaSSEM core material (2H27) and Absolics Georgia; first credible substrate-end S-curve validation
- **TSMC CoPoS trial production 2027**: TSMC substrate-end demand confirmation (on organic if gen-1 is glass-free)
- **2028-29 TSMC CoPoS mass production + Samsung finished substrates + LG Innotek/BOE FY2028 targets**: check qualified shipments; DNP targets FY2030 for mass production
- **Rubin Ultra / Kyber substrate decisions**: the rack has reportedly slipped to 2028 (SemiAnalysis; Nvidia says its roadmap is intact) and Rubin Ultra is reported on organic CoWoS-L, so the glass decision gate moves to the Feynman generation, where Nvidia is reportedly asking suppliers to accelerate glass ahead of 2028
- **2030+ Feynman generation**: projected glass-core dominance at top AI accelerator class
- **Ajinomoto glass-core-compatible dielectric variant announcement**: would preserve Ajinomoto franchise through 2030+; absence would confirm displacement vector

**Negative catalysts (downside paths for the transition):**
- TSMC explicitly defers CoPoS beyond 2030 (would push entire transition right 12-24 months); the glass leg has partly happened already, with TrendForce (June 2026) putting glass-core volume after 2030 and gen-1 CoPoS reportedly glass-free
- Intel India plant timeline slip / cancellation (would compress Intel first-mover advantage)
- Samsung 2027 mass production target slip to 2028-29 (would compress equipment-S-curve revenue); the target is already split into core material 2H27 and finished substrates 2028, and August 2026 reports of ramp uncertainty were denied by SEMCO
- LPKF patent challenge in US or Japan (Plan Optik or new entrant patent litigation)
- Plan Optik wins a Tier-1 customer evaluation that LPKF was triangulated to (would split the duopoly into a contested market)
- TRUMPF (largest industrial laser company at ~€5B revenue) develops and qualifies a LIDE-equivalent process (would change duopoly to oligopoly by 2028)
- Ajinomoto announces glass-core-compatible ABF variant qualified at multiple substrate customers (would extend organic-ABF franchise through 2032-2035)
- AI accelerator demand cycle inflection (per [[AI Bubble Risk and Semiconductor Valuations]]) compresses substrate body-size growth and removes the physics-mandate for glass

## Trading and portfolio implications

**Long the equipment-S-curve, neutral the substrate-vendor cohort, gradually short the dielectric monopoly through 2030+ (June 2026 stance; the short leg is deferred while organic ABF is the binding bottleneck, since Ajinomoto's forecast raise and reported 30% price rise argue against shorting before glass volume is qualified):**

- **Candidate long [[Theses/LPKF - LPKF Laser & Electronics]] (draft MEDIUM)** as the cleanest equipment-S-curve play: 12-24 months earlier than substrate-end revenue; qualification-gate duopoly with patent moat. The September letter of intent converted to a mid-single-digit-million-euro order in November; a second production order and its contribution to gross profit carry more weight than the first sale to an unnamed buyer.

- **Track [[Theses/BESI - BE Semiconductor Industries]] (active MEDIUM)** as complementary equipment-side play: hybrid bonding adjacency to 3D structures on glass. Covered in the vault, not listed in the live holdings table; a bonding order needs to be tied to a glass programme before we assign it to this theme.

- **Watchlist Corning (GLW) + AGC (5201.T)** as glass-panel supplier optionality. Initiate /thesis after first substrate-end mass production confirmations 2027.

- **Monitor [[Theses/INTC - Intel]] (monitoring LOW)** as glass-substrate first-mover. The Chandler pilot + India $3.3B plant is optionality on top of the existing Intel thesis, and the nearer-term packaging read-through is organic EMIB demand.

- **Monitor [[Theses/2802 - Ajinomoto]] (active MEDIUM)** as long-term displacement vector. Time horizon 2030+; the near-term organic-ABF tightness (reservation advances, price rise) supports the incumbent business while end-customer qualification proceeds.

- **Watchlist Ibiden (4062.T) + Unimicron (3037.TT) + MGC (4182.T)** as incumbent organic-ABF stack: durable through 2028-2030 but displacement risk in 2030+ window. Initiate /thesis if cyclical downturn provides entry at <1.5x P/B.

- **Sector-level reads** via [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] (organic incumbents) + [[Sectors/Semiconductor Capital Equipment]] (equipment-side) + [[Sectors/Optical Networking & Photonics]] (CPO waveguide adjacency).

**Key portfolio question for 2026-2030**: how much capital to allocate to the equipment-S-curve (LPKF, BESI, Corning candidates) vs the substrate-vendor cohort (Samsung E-M, Absolics, DNP candidates) vs incumbent durability (Ibiden, Unimicron, Ajinomoto, MGC). The base-rate observation from the ABF-replacing-ceramic transition is that equipment vendors captured 80%+ of the value created during the transition years, while substrate vendors captured residual share at lower multiples, and the dielectric monopolist retained peak earnings until displacement crossed ~30% of leading-edge volume.

## Related theses + sectors

- [[Macro & Technology/CoWoS-to-CoPoS Panel-Level Packaging Transition]]: **companion macro note**; the panel-level format transition (round wafer → rectangular panel) that converges with this glass-core material transition at the 515mm panel generation (2028–29). Read together: CoPoS = carrier format, glass-core = core material.
- [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]]: primary companion sector note; covers incumbent organic-ABF oligopoly in depth
- [[Sectors/Semiconductor Capital Equipment]]: covers equipment-side picks-and-shovels framework
- [[Sectors/Optical Networking & Photonics]]: CPO waveguide adjacency for LPKF 4-tool line
- [[Sectors/Display Technology & E-Paper]]: adjacent glass-processing context (LPKF Vitrion serves display + semiconductor)
- [[Theses/LPKF - LPKF Laser & Electronics]]: LIDE qualification-gate duopoly equipment play (draft MEDIUM, Jun-2026)
- [[Theses/INTC - Intel]]: glass-substrate early pilot, no demonstrated HVM (Chandler pilot Q1 2026)
- [[Theses/2802 - Ajinomoto]]: incumbent ABF dielectric monopolist; long-term displacement vector
- [[Theses/5332 - TOTO Ltd]]: ceramic substrate adjacent alternative material play
- [[Theses/BESI - BE Semiconductor Industries]]: hybrid bonding equipment for 3D structures on glass
- [[Theses/TSM - Taiwan Semiconductor]]: CoPoS path consumer; 2028-29 mass production
- [[Theses/NVDA - Nvidia]]: substrate consumer; Rubin Ultra / Feynman generation substrate decisions
- [[Theses/AMD - Advanced Micro Devices]]: substrate consumer
- [[Theses/AVGO - Broadcom]]: substrate consumer
- [[Theses/AMAT - Applied Materials]]: semicap equipment adjacent (CMP, deposition); 9% BESI stake
- [[Theses/LRCX - Lam Research]]: semicap equipment adjacent (etch, deposition)
- [[Mental Models/Industry - Semiconductors]]: #1 (emerging bottlenecks), #2 (qualification-gate monopolies hidden behind share data), #8 (architecture transitions remap bottleneck), #13/14 (compounder vs cyclical classification; reclassification triggers), #18 (cycle vs structural shifts)
- [[AI Bubble Risk and Semiconductor Valuations]]: AI accelerator demand cycle overlay; substrate-body-size growth gated by AI demand
- [[Research/2026-09-24 - AMAT - Absolics Rights SKC Stake to 82pct - news]]: Absolics Georgia rights — AMAT under-subscribes; SKC to ~82%; two-track embedded/non-embedded commercialization (Sedaily)
- [[Research/2026-09-25 - NVDA 000660 AMAT - Nvidia Weighs Glass Substrates HBM - news]]: Nvidia glass pull (SCHMID collaboration, TGV metallisation unfinished, no final customer qualification) plus the SEMCO / Absolics / LG Innotek / BOE supply race
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: Nvidia reservation advances fund organic substrate capacity (Ibiden 3×, Unimicron, SEMCO) to 2028
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]: EMIB-T as CoWoS substitute; Intel 510×515mm 24-layer glass-core panel
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]

## Log

### 2026-06-07
- Initial macro note created consolidating glass-core substrate transition framework from research generated during /thesis LPKF (Jun-2026). Synthesized customer-program timelines, equipment-S-curve framework, historical ABF-replacing-ceramic analog, and bottleneck cascade across 5 layers. Coverage includes Intel Chandler pilot Q1 2026 HVM, Samsung E-M Sejong + Absolics Georgia 2027 target, TSMC CoPoS 2028-29 per C.C. Wei March-2026 roadmap, DNP FY2028, Rapidus 2027+. Identified 4 new monitoring candidates (Corning, AGC, Samsung E-M, DNP) beyond existing vault coverage.

### 2026-06-18
- [[Macro & Technology/CoWoS-to-CoPoS Panel-Level Packaging Transition]] created as companion note (panel-level *format* transition vs this note's glass-core *material* transition); cross-link added to Related theses + sectors. This note's CoPoS timing (VisEra pilot 2026, 2028–29 mass production) is consistent with June-2026 reporting — no body reconciliation needed here. The stale "Q4 2030" CoPoS-delay claim lived in the OSAT + Semicap sector notes (which mis-cited this note) and was corrected in the same /sync.

### 2026-07-14 (/sync)
- [[Research/2026-07-14 - Intel Foveros Direct vs CoWoS Advanced Packaging - deep-dive]]: Corroborates the Intel-first-mover framing on advanced packaging but adds a skeptical read on external monetization — Foveros Direct is a "credible-but-evidence-light" second-source option gated by yield economics (D0<0.1 parity vs early ~0.2-0.25, 18-24mo learning window) and named-customer production, not by tooling readiness. TSMC owns the current packaging profit pool. No change to the glass-core transition timeline/framework.

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: CommonWealth Magazine (Jul-06, surfaced in post-print digest flow) reports TSMC's first-generation CoPoS may be glass-free — consistent with this note's "TSMC structurally behind on glass" S-curve, but a datapoint AGAINST early glass-core pull-in at TSMC: if CoPoS gen-1 ships on a non-glass core, TSMC's glass adoption leg shifts toward 2029-31 and the equipment-lead window rests on the Intel/Samsung legs alone. TSMC Q2'26 also raised packaging to 10-20% of a $60-64B capex — substrate volume demand-pull intact regardless of core material. Signpost updated; framework unchanged.

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-24
- [[Research/2026-09-24 - AMAT - Absolics Rights SKC Stake to 82pct - news]]: TheElec/Sedaily — Absolics rights offering; AMAT takes ~₩28bn of ~₩120.2bn pro-rata; SKC 70.05%→82.37% and pays early (28 Sep vs 24 Nov); two-track embedded (Georgia reliability) / non-embedded (2H26 supplier review). Soft capital-allocation signal on AMAT glass-equity perimeter; Absolics remains on Samsung mid-stack / Georgia fabrication cohort — framework S-curve unchanged.

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: Nittobo T-glass to 3x FY2025 'only meets expectations', ABF 48–56W → organic substrate bottleneck persists.

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: CASPA: Patel ranks substrates the #2 AI bottleneck after memory (Japanese materials suppliers expanding conservatively), constraining accelerators for two years.

### 2026-10-31
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]]: EMIB embeds bridges in organic substrate and scales at panel level; the yield step sits in substrate embed + attach — no glass-core data.

### 2026-11-07
- [[Research/2026-11-04 - 2802 3110 NVDA AVGO INTC - Damnang Why Substrates Are Bottleneck - deep-dive]]: Glass-core substrates 'not yet stable / not in ground use' (via drill/fill brittle) — CLOSE glass-volume legs not fired; T-glass organic cores remain near-term warpage fix; film next choke only ~2030 if organic packages keep growing.

### 2026-12-03
- Refreshed: Intel Chandler downgraded from 'Q1 2026 HVM' to pilot (unverified), Absolics slipped to 2027, TSMC glass core reported after 2030, LPKF 2026 equipment leg late (9M revenue -28%, mcap ~€590M → ~€173M), organic ABF is today's binding layer (Nvidia reservation advances) — equipment-lead and Intel first-mover legs weakened, organic-durability leg strengthened; transition S-curve shifts right, direction unchanged.

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: Log only (note has no Related Research section). Macro framework unchanged. SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Log only (note has no Related Research section). Macro framework unchanged. GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027

### 2026-12-09
- DNP’s 3 December capital plan: ¥43B committed, line operation in 2028 and mass production targeted for FY2030 — equipment opportunity strengthened; volume timing later.
