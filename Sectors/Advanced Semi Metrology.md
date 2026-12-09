---
publish: true
date: 2026-12-09
tags: [sector, moc, semiconductors, semiconductor-capital-equipment, process-control, metrology, inspection, KLA, CAMT, NVMI, ONTO]
status: draft
sector: Semiconductor Capital Equipment
---

# Advanced Semi Metrology

> **Map of Content**: The process-control sub-stratum of WFE: the inspection and metrology tools that find defects, measure features, and verify yield at every fab step. If etch/deposition/litho are the makers, process control is the quality auditor, and at 2nm and HBM4 a fab cannot make a yielding chip without it, because rework is impossible and a single missed defect ruins thousands of wafers. Process control is the structurally fastest-growing slice of WFE: its share has risen from ~9% at 28nm to a projected 16-19% at 2nm/1.4nm because every architectural transition (FinFET → GAA → CFET, monolithic → HBM stacking → hybrid bonding) adds inspection passes without removing any. This note is a sub-cluster of [[Sectors/Semiconductor Capital Equipment]] (the broad WFE hub) and sits alongside [[Sectors/Photonic Metrology]] (the optical-domain test sister cluster) and [[Sectors/Semiconductor Test Equipment]] (back-end ATE). **Analytical spine: [[Theses/KLA - KLA Corporation]] is the leading-edge inspection monopoly; Nova (NVMI), Camtek (CAMT), and Onto (ONTO) are the three specialist challengers, and the central question is whether they share one market with KLA or occupy adjacent niches KLA is now invading.** Process control is not one market, but an inspection monopoly (KLA) bolted to a contestable metrology field and an emerging advanced-packaging battleground, and the market misprices the difference.

## Active Theses

*Scope: leading-edge process control (front-end inspection + metrology + advanced-packaging inspection).*

- [[Theses/KLA - KLA Corporation]]: **HIGH (active).** The qualification-gate monopoly of the sub-sector: 56-63% process-control share, 75-80% patterned-wafer inspection, 80%+ reticle inspection. Growth algorithm is WFE × intensity × share; FY26 (June YE) printed $13.58B (+11.7%), $1.3B short of the April thesis on optics supply rather than demand, and FQ1 FY27 ($4.14B, +29%; $4.7B December guide) starts the catch-up. Service ~$3.1B (23% of mix), AP process control ~$1.1B CY26 (+>70%), ~61-62% gross margin, 73% ROIC.
- [[Theses/CAMT - Camtek]]: **MEDIUM (draft).** HBM/AP inspection specialist and HBM 3D-metrology tool of record at all three memory makers; FY26 guided ~$595M, 2027 outlook >$800M on >$800M of 2026 orders, $1.2B three-year target, against ~49% China revenue (FY25) and the field's lowest gross margin (~51%).
- [[Theses/ONTO - Onto Innovation]]: **MEDIUM (active).** Diversified AP metrology + inspection + panel-litho challenger; Q3 2026 revenue $409.7M (+88%, flattered by Semilab), backlog >$1.3B, FY26 guided >45% growth (~$1.48B), non-GAAP gross margin 57.6%, plus a 27% Rigaku stake ($720M) funded by $1.5B of 0% 2031 converts.

*No thesis note yet: research candidate (flagged for `/thesis` promotion):*
- **Nova (NVMI)**: metrology pure-play (OCD/scatterometry + materials/chemical metrology), the closest thing to a 'mini-KLA' but confined to the metrology half of process control; trailing revenue crossed $1B in Q3 2026 ($287.8M, +28%) a year ahead of plan at 59.1% non-GAAP gross / 35.5% operating margin; ~34x forward at May 2026, unrefreshed.

*Adjacent active theses (competitors, customers, parent):*
- [[Theses/AMAT - Applied Materials]]: bundled in-line metrology (PVI strategy) + AMAT-BESI Kinex D2W inspection; the integration threat to standalone process control.
- [[Theses/BESI - BE Semiconductor Industries]]: hybrid-bonding (Kinex); creates the advanced-packaging inspection categories the whole sub-sector is racing to serve.
- [[Theses/TSM - Taiwan Semiconductor]], [[Theses/000660 - SK Hynix]]: the customers whose GAA / HBM4 / CoWoS roadmaps drive process-control intensity.
- [[Sectors/Semiconductor Capital Equipment]]: parent hub (Top-5 WFE oligopoly, PC share trajectory).
- [[Sectors/Photonic Metrology]]: sister sub-cluster (AEHR/FORM optical wafer test) applying the same picks-and-shovels framing to the photonic domain.

## Key industry questions

1. **Is process control one market the four players split, or a leading-edge inspection monopoly (KLA) wrapped around three adjacent niches (the trio)?** Headline "process-control share" tables (KLA 56-63%, Onto 6-8%, Camtek 3-4%) imply a fragmented field; the reality is KLA owns front-end leading-edge inspection near-monopolistically while the trio own faster-growing-but-smaller adjacencies (metrology, advanced-packaging inspection) where KLA is weak or only now entering.
2. **Does the HBM / advanced-packaging boom put KLA and the trio on a collision course?** KLA's AP revenue grew 70% to $950M in FY25 and tracks ~$1.1B in CY26, while Onto guides AP +>80% for 2026 and Camtek draws ~80% of revenue from AP; KLA is invading exactly the AP-inspection niche where Camtek and Onto live. Is AP inspection a KLA-takes-the-high-end outcome (sub-0.5nm copper-recess defect resolution) or a durable specialist stronghold?
3. **Which of the four is a genuine qualification-gate monopoly, and which are semi-cyclical specialists riding an S-curve?** ([[Mental Models/Industry - Semiconductors]] #2 + #13). Misclassifying a contestable specialist as a monopoly, and paying a monopoly multiple, is the most expensive error available here.
4. **Is metrology as defensible as inspection?** Metrology (Nova, Onto's Atlas) faces two threats inspection largely escapes: bundled in-line metrology inside process tools (AMAT PVI, LRCX Equipment Intelligence) and ML-based virtual metrology that predicts measurements from sensor data. Does this make NVMI/ONTO structurally more exposed than KLA despite similar multiples?
5. **How does Chinese substitution risk differ across the four?** The precision-optics supply chain (ZEISS, Nikon) sits outside China, making front-end inspection (KLA) the hardest to indigenise, but Camtek's AP-inspection franchise has its largest growth market and its most credible substitution threat in the same place: China.
6. **Was Onto's ~24x P/E (May 2026) vs the trio's ~33x a value opportunity or a correct read on sub-scale structural disadvantage?** The market re-rated ONTO to ~46x forward by June 2026 ([[Theses/ONTO - Onto Innovation]]), so the live question is whether ~$1.48B of 2026 revenue, Semilab and Rigaku bought the scale it lacked or whether $1.5B of converts merely financed the chase.
7. **Is the real moat the hardware or the software/service layer?** KLA's ~$3.1B service annuity and Klarity/RAPID yield platform, not the tools alone, are what make it a compounder. Does any of the trio have an equivalent recurring-revenue substrate, or are they hardware-cyclical names dressed as quality compounders?
8. **What reclassification trigger (model #14) would flip the competitive order?** A credible Chinese front-end inspector, a metrology bundling breakthrough, or KLA winning AP inspection outright would each rerate one or more of these names by a full multiple band.

## Industry history

The template's discipline (trace every incumbent to its origin and track how pricing power shifted) matters here because the inspection/metrology split that defines today's competitive map was set at birth.

**1940s–1980s: two separate lineages are born.** The oldest root is **Rudolph Research (1940)**, an ellipsometry/film-measurement house: metrology DNA, decades before "process control" was a category. The inspection lineage starts later: **KLA Instruments (1975**, Santa Clara, founded by Kenneth Levy and Robert Anderson; the company name derives from the founders) built the first automated reticle and wafer defect-inspection systems, and **Tencor Instruments (1976)** built surface/film metrology. The metrology field filled in around them: **Nanometrics (1975**, Milpitas CA, thin-film and OCD), **Camtek (1987**, Migdal HaEmek, Israel, beginning in PCB automated optical inspection), and **Nova (1993**, Rehovot, Israel, integrated OCD metrology). The structural seed: inspection (KLA, Tencor) was about finding unknown defects across a whole wafer; metrology (Rudolph, Nanometrics, Nova) was about measuring known features precisely. The first is a data-accumulation problem; the second a physics-and-modeling problem. That distinction explains everything that followed.

**1990s: the data-accumulation flywheel and the defining merger.** Through the DRAM and early-foundry boom, KLA's inspection installed base compounded a cross-customer defect library: every wafer run taught the system to classify more defect types, a moat newcomers could never retroactively buy. The pivotal event was the **1997 KLA-Tencor merger**, fusing KLA's patterned-wafer inspection with Tencor's unpatterned/film metrology into a single dominant franchise spanning the whole process-control stack. Pricing power consolidated decisively toward the merged entity; metrology, by contrast, stayed contestable because node-specific measurement recipes, not a multi-decade defect corpus, were the entry ticket, leaving room for Nova and Nanometrics to win share without a library.

**2000s: immersion litho, OCD's rise, metrology proliferation.** The 193nm immersion and early FinFET-research era multiplied the number of measured parameters per wafer; OCD/scatterometry became the dominant CD-metrology method, and Nova, Nanometrics, Therma-Wave, and Timbre (later absorbed) proliferated on the metrology side. KLA defended and extended inspection (Surfscan, the 2xxx patterned series, reticle inspection) and built overlay metrology (Archer). The period entrenched the asymmetry: inspection concentrated, metrology fragmented.

**2010s: FinFET intensity inflection and the 2019 double-consolidation.** The FinFET transition (2011 onward) was the first big intensity step: 3D structures forced more inspection and metrology passes per wafer, lifting process control's share of WFE structurally (the mechanic that still drives KLA's growth algorithm). Two 2019 deals then set today's board in a single year: **Rudolph Technologies merged with Nanometrics to form Onto Innovation** (combining inspection + metrology + advanced-packaging lithography into a diversified mid-scale challenger), and **KLA acquired Orbotech (~$3.4B)**, extending into PCB/display/specialty AOI and reticle. KLA-Tencor renamed to **KLA Corporation** the same year. Nova meanwhile broadened from pure OCD into **materials metrology** via **ReVera (2015**, X-ray photoelectron spectroscopy) and later **Ancosys (2021**, in-line chemical/electrochemical metrology).

**2020–2023: the AI/HBM inflection opens a new front.** HBM stacking and 2.5D/3D packaging (CoWoS, SoIC, Foveros) created inspection/metrology categories that did not exist before ~2020: bump and RDL inspection, microbump and copper-pad-recess metrology, bond-line void detection. Camtek and Onto, already AP-adjacent, were first movers; the category's youth meant no defect-library moat yet existed, so it was the most contestable battleground in process control, and the fastest growing.

**2024–2026: GAA HVM, HBM4, hybrid bonding, and the incumbents' counter-moves.** The 2nm GAA ramp and HBM4 16-Hi pushed intensity and AP demand simultaneously. KLA pressed into advanced packaging aggressively (AP revenue $950M FY25, +70% YoY), turning the specialists' growth niche into a contested zone. In parallel, the integration threat sharpened: AMAT's PVI strategy and the AMAT-BESI Kinex D2W platform embed metrology/inspection inside process tools, and ASML's HMI eScan multi-beam e-beam plus "Holistic Litho" bundling press the metrology edge at High-NA. China's domestic push (Skyverse in inspection; Zhongke Jingyuan and others in metrology) advanced fastest exactly where the optics barrier is lowest (mature nodes and AP), which is Camtek's turf, not KLA's. The 2026 up-cycle then lifted all four at once, which is itself the datapoint that needs disconfirming: KLA's FY26 shortfall was supply-gated (optics, memory components), Nova crossed $1B of trailing revenue a year early, Camtek took >$800M of orders by October, and Onto bought scale twice (Semilab, ~$520M, November 2025; 27% of Rigaku, ~$720M, August 2026), so the specialists exit 2026 at roughly 1.2-1.55x the revenue scale this note assumed in May while KLA's fiscal year grew ~12%. Pricing power today: strengthening for KLA (intensity + inelastic-through-cycle), strengthening modestly for Nova (metrology intensity), strong-but-cyclical for Camtek (HBM tightness, though input-cost inflation held gross margin near 51%), and still weakest for Onto, though its non-GAAP gross margin rising from ~54.6% (Q4 2025) to 57.6% (Q3 2026) is the first evidence of scale converting into price.

## Competitive dynamics

9 December 2026. Onto’s [9 November results](https://investors.ontoinnovation.com/news/news-details/2026/Onto-Innovation-Reports-2026-Third-Quarter-Results/default.aspx) put quarterly sales at $409.7M, up 87.8%, with record revenue in both advanced nodes (Atlas G6 optical metrology) and advanced packaging/specialty devices (Dragonfly G5 and Firefly inspection). Attributing the consolidated increase to packaging assumes away the first business, while treating it as share taken from KLA assumes the competing tools inspect the same defects at the same process step.


Camtek's October pre-announce (>$800M of 2026 orders, 2027 outlook >$800M on Hawk/Eagle G5, per [[Research/2026-10-15 - KLAC - Camtek YTD Orders Over 800M 2027 Outlook Over 800M Advanced Packaging - earnings]]) and the November Q3 print that confirmed it are multi-year visibility for the AP-inspection adjacency, reinforcing the collision-zone framing without evidencing share displacement in either direction.

The defining fact: **these are not four companies splitting one pie. KLA is a qualification-gate monopoly at the leading-edge front end; the trio are specialists in adjacencies that are individually smaller but faster-growing, and advanced packaging is the battleground where their territories now overlap.**

### The four players

**KLA: structural compounder, monopoly economics (model #13).** 56-63% process-control share, ~75-80% patterned-wafer inspection, 80%+ reticle inspection. Moat = 25-year cross-customer defect library + Klarity/RAPID yield-management software (the de-facto fab standard, switching cost measured in months of yield risk) + recipes co-developed across decades. Pricing power inverts the equipment cycle: process-control ASPs rise per node and are price-inelastic in downturns because a fab cannot run without inspection (model #6). Gross margin ~61-62.5% (the December-quarter guide carries a memory-cost headwind) and operating margin above 46% for the first time in FQ1 FY27; 73% ROIC. KLA's growth has three legs the trio lack at scale: intensity (+100-200bp PC%/node), a ~$3.1B service annuity (+14% YoY, guided to ~$6B by 2030), and the AP franchise (~$1.1B CY26). KLA shares a category label with three semi-cyclical hardware specialists, but it is a different kind of business (compounder with recurring revenue), not the biggest of four similar companies.

**Nova (NVMI): the metrology pure-play.** OCD/scatterometry dimensional metrology + materials/chemical metrology (built out via ReVera and Ancosys). Competes with KLA's overlay/metrology line (Archer/SpectraShape) and Onto's Atlas, not with KLA's inspection monopoly. Its moat is a partial qualification gate: OCD recipe/algorithm models become embedded in customer flows at each node, but it lacks a defect-library substrate. Levered to metrology-step intensity: GAA nanosheet and advanced-DRAM structures require more measurement points per wafer, and management now quantifies GAA metrology intensity at ~30% above FinFET. High quality (non-GAAP gross margin 59.1%, operating margin 35.5% in Q3 2026), high multiple (~34x forward at May 2026): the market treats it almost as a metrology-side mini-KLA, and 2026 delivered like one (records across memory, AP, integrated, standalone and chemical metrology in Q3 2026). The bull read is that materials metrology (composition, not just dimension) is a genuinely scarce capability as gate-all-around stacks and high-k metal layers proliferate; the bear read is that metrology is precisely the half of process control most exposed to bundling and ML virtual metrology; Nova itself now flags a new XPS competitor for H2 2027, the first named threat to its most defensible leg.

**Camtek (CAMT): the advanced-packaging/HBM inspection specialist.** Eagle/Hawk inspection+metrology for bumps, RDL, and microbumps: exactly the categories HBM stacking multiplies. Highest revenue growth of the trio. But the most contestable moat: AP inspection is a younger, less defect-library-dependent discipline than front-end inspection, and **China is simultaneously Camtek's largest growth market and the most credible source of a domestic substitute**, the double-edged exposure that should cap the multiple it deserves, yet it traded at ~33x at note creation, near KLA (it has since swung from ~49x at the spring peak to ~37x forward by July 2026 per [[Theses/CAMT - Camtek]]). Camtek's revenue concentration in advanced packaging (~80% of Q3 2026 revenue, Asia 95%, OSATs above 50% of orders) makes it the purest HBM-cycle play of the four; that is its appeal in an up-cycle and its vulnerability when the AP capex wave digests. Management dates material hybrid-bonding business to 2028, beyond the 2027 outlook, and the recurring cushion starts from a low base (service ~$40M, +35-40% a year; software from Q1 2027).

**Onto (ONTO): the diversified mid-scale challenger.** Dragonfly (inspection), Atlas/Iris (metrology), JetStep (AP lithography), plus Discover analytics software. The broadest portfolio of the trio and a genuine AP-metrology position (die-to-die/die-to-wafer for CoWoS/HBM), but sub-scale (~5-8% PC share) against KLA's full-spectrum machine, and it has cycled through specialty/PC softness. Cheapest of the four at note creation (~24x P/E), it re-rated to ~46x forward by June 2026, so the value case is priced and the live question is execution: AP guided +>80% in 2026 and +>35% in 2027 (split evenly between 2.5D logic and HBM), Atlas G6 in advanced-node OCD, and Dragonfly G5 front-end evaluations with customer decisions from 2027, the most direct test yet by any of the trio of KLA's patterned-wafer inspection row. Onto's Discover software is the one asset among the trio that gestures toward KLA's data/software moat, but it is a fraction of KLA's installed-base scale and lacks the cross-customer defect corpus that makes Klarity/RAPID sticky.

### Sub-segment share map — who wins where

The single most useful lens on this sub-sector: decompose "process control" into its sub-segments and the monopoly-vs-contestable split becomes obvious. KLA dominates the optics-and-data-intensive inspection segments; metrology and advanced packaging are where the trio live and where contestability is highest.

| Sub-segment | Leader | Challengers | Contestability |
|:---|:---|:---|:---|
| Patterned-wafer optical inspection | **KLA** (29xx) ~75-80% | Applied, Onto | Very low — defect library |
| Unpatterned / bare-wafer inspection | **KLA** (Surfscan) | — | Very low |
| E-beam inspection & review | **KLA** (8 Series) | Applied (SEMVision), Hitachi HT, ASML eScan | Low-rising (ASML e-beam) |
| Reticle / mask-pattern inspection | **KLA** (Teron) 80%+ | Lasertec (blank/actinic), Applied | Low — different physics |
| Overlay metrology | **KLA** (Archer) / **ASML** (YieldStar) | Onto, Nova | Medium — litho-bundled |
| OCD / scatterometry metrology | split: **KLA / Nova / Onto** | — | Medium-high |
| Thin-film metrology | **Onto** (Atlas/Iris) / KLA | Nova | Medium |
| Materials / chemical metrology | **Nova** (ReVera/Ancosys) | KLA | Medium |
| Advanced-packaging inspection | split: **Camtek / Onto** | KLA (entering fast), Cohu | High — China, AP-young |
| AP metrology (bump/microbump/recess) | contested: **KLA (high-end) / Onto / Camtek** | — | High |
| Bond-line / hybrid-bond void inspection | **KLA** (emerging) | Onto, AMAT-BESI bundled | New category — open |
| Yield-management software | **KLA** (Klarity/RAPID) de-facto std | Onto (Discover), PDF Solutions | Low — data lock-in |

KLA's strongholds (rows 1-4, 12) are the optics-precision and data-accumulation segments that are nearly uncontestable; the contestable rows (6-11) are exactly where Nova, Camtek, and Onto compete. KLA's invasion vector is rows 9-11 (advanced packaging), where it is leveraging defect-resolution superiority to take the high end.

### Value-chain position

Process control sells primarily to (a) leading-edge logic foundries: TSMC, Samsung, Intel; (b) DRAM/HBM makers: SK Hynix, Samsung, Micron; and (c) for the AP specialists especially, OSATs and packaging houses: ASE, Amkor, SPIL, plus Chinese packaging/IDM customers (a disproportionate share of Camtek's book). Customer pricing power against the vendors is **low at the leading edge** (12-24 month tool-of-record qualification cycles; switching costs in the millions per tool per node) and **moderate at mature nodes and in AP** (where Onto, Camtek, and Chinese alternatives provide partial substitutes). Supplier power over the vendors is also low: the critical input is precision optics (ZEISS, Nikon mid-segment lenses) and photodetectors, split across customers, and KLA carries internal optics R&D. The strategic implication is that the leading-edge fabs cannot squeeze KLA (no alternative qualifies), but they can squeeze the AP specialists, and increasingly play them against Chinese entrants: another reason Camtek's pricing power is structurally weaker than its multiple implies.

### Pricing-power trajectory

| Player | Historical | Current | Forward (3-5 yr) | Driver / risk |
|:---|:---|:---|:---|:---|
| **KLA** | Rising every node | Strong, inelastic in downturns | **Strengthening** | Intensity + software lock-in; risk = AP bundling at mature edge |
| **Nova** | Contestable, recipe-won | Firm (metrology intensity) | Modestly strengthening | GAA/DRAM measurement points; risk = bundling + ML virtual metrology |
| **Camtek** | Cyclical (PCB heritage) | Strong (HBM tightness) | **Cyclical / capped** | HBM unit growth; risk = China price competition + AP digestion |
| **Onto** | Sub-scale, niche-won | Soft-to-firm | Weakest / niche-dependent | Discover software is the one lever; risk = KLA high-end capture |

### The collision and the integration threat

Advanced packaging is where KLA's invasion meets the specialists' home turf. KLA's edge is defect resolution at the bleeding HBM4 16-Hi / hybrid-bonding node (sub-0.5nm copper-recess), suggesting a KLA-takes-the-high-end, specialists-hold-the-cost-sensitive-mid-range split rather than a winner-take-all. The economic stakes scale with the node: per [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]], HBM4 16-Hi bump-pitch tightening to sub-10μm drives ~3x bond-line inspection intensity per stack, and HBM5 24-Hi hybrid bonding adds another ~2x, so even a mid-range position in AP inspection grows in absolute terms, but the highest-margin, highest-resolution work concentrates with KLA. Orthogonal to all four is the **integration threat**: [[Theses/AMAT - Applied Materials]]'s bundling push, embedding metrology inside process tools (PVI) and the AMAT-BESI Kinex D2W platform, plus LRCX's Equipment Intelligence (100k+ instrumented chambers) and ASML's eScan/Holistic Litho. This pressures standalone metrology (Nova, Onto) more than KLA's defect-inspection core, because at the leading edge independent verification on isolated vibration- and thermal-controlled tools cannot be matched by process-tool-integrated sensors, and yield-attribution decisions worth millions per wafer-rework event require a vendor with no conflict of interest. The threat hierarchy, therefore: bundling erodes the metrology half of the field (Nova/Onto) faster than the inspection half (KLA/Camtek-AP).

### KLA vs the trio — side-by-side

| | **KLA** | **Nova (NVMI)** | **Camtek (CAMT)** | **Onto (ONTO)** |
|:---|:---|:---|:---|:---|
| Core domain | Front-end inspection (wafer + reticle) + metrology + yield SW | Metrology (OCD + materials/chemical) | Advanced-packaging / HBM inspection+metrology | AP metrology+inspection + litho + analytics SW |
| PC share (est.) | **56-63%** | metrology-segment specialist | ~3-4% | ~5-8% |
| Revenue scale (approx.) | $13.58B FY26 (Jun YE); FQ1 FY27 $4.14B | >$1.0B FY26E (Q4 guide $305-315M) | ~$595M FY26E; >$800M 2027E | ~$1.48B FY26E (>45% growth) |
| Moat type (model #2) | **(ii) full qualification-gate monopoly** — defect library + yield SW | (ii) partial — OCD recipe lock-in, no defect-library substrate | (i)/(iii) contestable — AP inspection, China-exposed | (iii) niche scale + software stickiness, sub-scale |
| Classification (model #13) | **Structural compounder** | Semi-cyclical, metrology-intensity-levered | Semi-cyclical, AP-S-curve-levered | Semi-cyclical specialist |
| Recurring revenue | ~$3.1B service (23% mix) + Klarity/RAPID SW | service at record; value-added services +~50% YoY | thin: service ~$40M (+35-40%/yr), SW from Q1 2027 | Discover SW (small) + service |
| Primary growth driver | Intensity × WFE × share + AP + service | Metrology intensity at GAA/adv-DRAM | HBM stacking / AP unit growth | CoWoS/HBM AP metrology |
| Quality (gross margin) | **~61-62%, 73% ROIC** | 59.1% non-GAAP (Q3'26) | ~51% non-GAAP (Q3'26) | 57.6% non-GAAP (Q3'26); 57.7-58.3% Q4 guide |
| Forward P/E (vault comp, May 2026) | 30-36x | ~34x | ~33x | **~24x** |
| China exposure | moderate: ~34.5% of Sep-2026 qtr (39.5% YoY) per [[Research/2026-11-09 - LRCX KLAC AMAT - China Revenue Share Plunges at Top 4 Chip Equipment Makers - news]], vs ~22% FY25 in KLA thesis | low-moderate | **high (~49% FY25; largest growth + substitution)** | moderate |
| Relationship to KLA | n/a (the incumbent) | competes in metrology only, complementary to inspection | competitor in AP; collision zone | competitor in AP/metrology; collision zone |
| Key risk | premium multiple; AP bundling; ML virtual metrology at mature nodes | bundled in-line + ML virtual metrology; narrower TAM | China substitution; AP-pricing contestability | sub-scale vs KLA; AP share loss to KLA high-end |

*Multiples sourced from the vault comp set in [[Theses/AIXA - Aixtron]] §Key Metrics (small-cap WFE) and [[Theses/KLA - KLA Corporation]] §Key Metrics; approximate and as at May 2026, not refreshed. Subsequent moves per the thesis notes: KLA ~55x LTM / ~37x FY27E (August 2026), ONTO ~46x forward (June 2026), CAMT ~37x forward (July 2026); December 2026 third-party screens disagree by 10-20 turns, so run `/numbers` before using any multiple. Revenue and margin rows refreshed to Q3 CY2026 prints (KLA per [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]]; Nova [Q3](https://web.quartr.com/m/events/726235), Camtek [Q3](https://web.quartr.com/m/events/729189), Onto [Q3](https://web.quartr.com/m/events/726665)).*

## Product level analysis

### KLA — the full-spectrum inspection + yield platform

- **Surfscan SP-series**: unpatterned/bare-wafer inspection: laser-scattering detection of particles and crystal-originated defects on blank and film-coated wafers. Gating tool for incoming-wafer and film-quality control; near-uncontested.
- **29xx-series**: patterned-wafer optical (broadband-plasma) inspection: the workhorse that finds yield-killing defects on production wafers at ~75-80% share. Throughput (~100+ wph) is the differentiator vs e-beam.
- **8 Series**: e-beam inspection and defect review: higher resolution, lower throughput; used where optical cannot resolve. Competes with Applied SEMVision, Hitachi High-Tech, and ASML eScan.
- **Teron 600/650**: e-beam reticle/mask-pattern inspection at 80%+ share. Distinct physics from Lasertec's actinic mask-blank inspection: the two are complements, not substitutes, a point the sell-side frequently conflates.
- **Archer**: overlay metrology (layer-to-layer registration), competing with ASML's litho-bundled YieldStar.
- **Klarity / RAPID**: yield-management software: the integration substrate that ingests inspection/metrology data fab-wide and encodes 25 years of defect-classification IP. Klarity/RAPID is the true moat: switching cost is measured in months of yield risk, not dollars, and that is what converts KLA from a hardware vendor into a compounder. ~30-35% of revenue sits in the service+software layer at ~70-75% gross margin.

### Nova (NVMI) — dimensional + materials metrology

- **OCD / scatterometry**: measures 3D transistor dimensions by modeling reflected-light spectra; offered in **integrated** (mounted on the process tool for in-line feedback) and **standalone** configurations. The value is the physical models converting raw optical signal into nanometer-accurate structure data; recipe development per node is the qualification gate.
- **Materials metrology (ReVera, Ancosys)**: composition and chemical metrology: X-ray photoelectron spectroscopy for film composition, and in-line chemical/electrochemical analysis of plating and wet-process baths. This composition-measurement capability is genuinely scarce and grows with high-k/metal-gate and advanced-packaging plating chemistry: Nova's most defensible leg.
- **2026 proliferation**: Metrion at four of five targeted major customers, WMC at >10 customers, AncoScene released for HVM at a leading foundry; the materials leg broadens just as Nova flags a new XPS entrant for H2 2027.
- Business model: metrology hardware + a rising integrated/in-line attach. Narrower TAM than KLA (metrology only), but levered directly to measurement-point proliferation at GAA and advanced DRAM.

### Camtek (CAMT) — advanced-packaging inspection + metrology

- **Eagle** and **Hawk** platforms: combined automated optical inspection + 2D/3D metrology purpose-built for advanced packaging throughput and coverage: bump height/coplanarity, RDL line/space, microbump and TSV inspection, panel- and wafer-level. Optimised for the HBM and 2.5D/3D problem where every added die in a stack multiplies inspection touchpoints.
- End markets beyond HBM: CMOS image sensors, RF/SiP, fan-out, and compound-semi packaging, but the growth engine is unambiguously HBM/AI advanced packaging.
- Business model: hardware-cyclical, high AP concentration, large China customer base: the purest HBM-cycle exposure of the four, with the thinnest recurring-revenue cushion.

### Onto (ONTO) — diversified AP metrology + inspection + litho + software

- **Dragonfly**: macro/AP inspection (wafer-, panel-, and package-level defect detection).
- **Atlas / Iris**: OCD and thin-film metrology spanning front-end and advanced packaging; Atlas G6 drove a record advanced-node quarter in Q3 2026 (segment +35% guided for 2026).
- **Semilab USA (acquired Nov 2025) + 27% of Rigaku (Aug 2026)**: contamination-monitoring, surface-charge and X-ray metrology, which moves Onto toward the materials-metrology territory that has been Nova's preserve; Dragonfly G5 meanwhile sits at >10 customers with 2027 POs double 2026 G5 revenue.
- **JetStep**: advanced-packaging lithography stepper (large-format/panel), a unique adjacency among the trio that gives Onto a foothold in AP patterning, not just measurement.
- **Discover**: analytics/data software, Onto's gesture toward a KLA-style data layer, though far smaller in installed-base scale and without the cross-customer defect corpus.
- Business model: the broadest portfolio of the trio (inspection + metrology + litho + software), which diversifies end-market risk but spreads R&D thinner than the pure-plays, the structural tension behind both its lower multiple and its "value or value-trap" question.

## Acquisitions and new entrants

### Historical M&A — strategic rationale and outcome

| Year | Deal | Strategic objective | Outcome |
|:---|:---|:---|:---|
| 1997 | KLA Instruments + Tencor → KLA-Tencor | Unify inspection + film metrology into one franchise | Created the dominant process-control company; consolidated pricing power decisively |
| 2015 | Nova + ReVera | Add materials metrology (XPS composition) | Broadened Nova beyond OCD into a second, scarcer metrology leg |
| 2019 | Rudolph + Nanometrics → Onto Innovation | Combine inspection + metrology + AP litho at scale | Created today's diversified mid-scale challenger; integration spread focus |
| 2019 | KLA + Orbotech (~$3.4B) | PCB/display/specialty AOI + reticle breadth | Extended KLA into adjacent inspection markets; modest cyclicality added |
| 2021 | Nova + Ancosys | In-line chemical/electrochemical metrology | Strengthened materials-metrology leg; in-line attach to wet process |
| 2025 | Onto + Semilab materials-analysis (~$520M) | Contamination + surface-charge metrology | Integrated 2026; $22.5M Q3 2026 revenue, loss-making |
| 2026 | Camtek + Visual Layer | AI software on a ~4,000-system installed base | Software revenue from Q1 2027; too early |
| 2026 | Onto 27% of Rigaku (~$720M) | X-ray metrology adjacency + board seat | Unconsolidated; $40.8M Q3 mark-to-market loss puts Rigaku's share price into Onto's GAAP EPS |

**Strategic pattern.** The two 2019 deals are the tell: KLA used M&A to broaden an already-dominant inspection core (Orbotech), while Rudolph+Nanometrics merged defensively to gain scale against that core. Nova's bolt-ons (ReVera, Ancosys) built depth in the one metrology niche, materials/chemical, least exposed to KLA and to bundling. Camtek, by contrast, has grown largely organically, reflecting both the youth of the AP-inspection category and the absence of obvious scale-additive targets. Notably, the leading-edge inspection monopoly has never been consolidated away: no acquirer has assembled a credible challenger to KLA's defect-library + yield-software position, because that asset cannot be bought, only accumulated.

### New entrants and quasi-entrants

- **Chinese inspection/metrology.** Skyverse (inspection), Zhongke Jingyuan and others (metrology) are climbing the mature-node curve. The precision-optics dependency (ZEISS/Nikon-class lenses China does not domestically produce) keeps front-end inspection a 5-7 year substitution horizon vs 2-3 years at etch/deposition. **AP inspection (Camtek's turf) is the most exposed** because it is less optics-bound and the customer base (Chinese OSATs/IDMs) is policy-motivated to localise. The single most important asymmetry in the sub-sector's China risk is that KLA is nearly insulated; Camtek is directly in the path.
- **Equipment-maker bundling (the quasi-entrant).** AMAT (PVI in-line metrology; AMAT-BESI Kinex D2W) and LRCX (Equipment Intelligence) are absorbing metrology into process tools, a slow-moving structural threat to standalone metrology that requires no new company to materialise. ASML's HMI eScan multi-beam plus Holistic Litho is the analogous vector at the litho/e-beam edge. None of these contest KLA's core defect inspection, but they steadily compress the standalone-metrology TAM that Nova and Onto depend on.
- **The acquisition-target question.** Onto (sub-scale, diversified, software-bearing) is the most plausible consolidation target of the trio, for an equipment prime wanting an instant AP-metrology + software position. Camtek's China exposure complicates any Western acquisition (regulatory + customer-base risk). Nova's materials-metrology niche is strategically attractive but its premium multiple is a deterrent.

## Macro shifts

- **Process-control intensity rises every node and never reverses** ([[Mental Models/Industry - Semiconductors]] L2: WFE rising floors). PC% of WFE: ~9% (28nm) → ~12% (16/14nm FinFET) → ~14% (5/3nm) → 16-17% (2nm GAA) → 17-19% (1.4nm CFET). HBM stacking adds another 200-300bp because every die layer needs inspection. This is the structural tailwind under all four, weighted toward KLA (inspection-heavy) and Nova (metrology-intensity). Mechanism: smaller features and 3D structures push defect/measurement tolerances below what fewer passes can guarantee, so pass-count per wafer rises monotonically with each node.
- **Advanced packaging is a TAM-creation event, not a reallocation.** Front-end inspection passes do not disappear when back-end packaging adds its own: they stack. New categories (bond-line voids, copper-recess metrology) had no commercial products before ~2022. This is the trio's growth engine and KLA's fastest-growing segment simultaneously; the binding question is margin, not growth: whoever wins the high-resolution tier captures disproportionate profit.
- **The HBM4 → HBM5 hybrid-bonding transition (2026-2030)** is the specific architecture shift (model #8) that remaps where AP measurement intensity concentrates: sub-10μm bump pitch at HBM4 16-Hi (~3x bond-line inspection intensity) and a hybrid-bonding mandate at HBM5 24-Hi (~2x again). Timing tracks SK Hynix/Samsung/Micron HBM roadmaps.
- **GAA → CFET (2025-2028+)** drives metrology intensity hardest: nanosheet and stacked-device structures multiply the measurement points per layer, favouring Nova and the metrology lines.
- **China substitution asymmetry.** <15% domestic share at process control vs 40%+ at etch/deposition, because of the optics supply chain. Risk is bottom-up (mature nodes, AP) and slower-moving; Camtek most exposed, KLA least. A credible Chinese 28nm-capable patterned-wafer inspector would be the reclassification trigger that breaches KLA's mature-node floor, currently a 2027+ watch-item.
- **ML-based virtual metrology** at TSMC/Samsung/Intel, predicting defects/measurements from process-tool sensor data, threatens to compress metrology passes at mature/mid nodes by 10-20%, a sharper risk for Nova/Onto than for KLA's leading-edge defect inspection (where tolerances exceed predictive-model accuracy).
- **Service and software as the cycle dampener.** KLA's ~$3.1B service annuity (23% of FY26 mix, +14% YoY, guided to ~$6B by 2030) and Klarity/RAPID platform convert a cyclical equipment business into a partial subscription model: the structural reason KLA's trough floor is the highest in WFE. None of the trio has an equivalent at scale; Onto's Discover is directionally similar but a fraction of the size. The service/software layer is the most under-modelled differentiator in the group.
- **Geopolitical / export-control overlay.** Process-control tools sit inside the broader US/allied export-control regime; tightening generally entrenches the Western incumbents' leading-edge position (analogous to ASML's EUV monopoly post-2022) while accelerating Chinese localisation at mature nodes, a split that again helps KLA's leading-edge mix and pressures the AP/mature-node specialists.

## Investor heuristics

Compare the number of wafers inspected per hour at the customer’s defect threshold and the cost of false rejects, then look for fleet purchases after the pilot. A specialist adding packaging revenue alongside KLA is consistent with more inspection steps per package; a second production order that displaces an incumbent tool on the same qualified layer would establish actual share transfer.

### What is priced in

At note creation (May 2026) the market paid a premium-compounder multiple for KLA (30-36x forward) and near-equivalent premium-growth multiples for the two Israeli specialists (NVMI ~34x, CAMT ~33x), while discounting Onto (~24x) as the sub-scale laggard; since then KLA re-rated to ~55x LTM / ~37x FY27E despite FY26 landing $1.3B below the April thesis, Onto to ~46x forward on scale it bought, and Camtek de-rated from its spring peak, so the gap this note argued should widen (Camtek vs KLA) did, and the relative value it flagged in Onto closed before being tested. The consensus frame treats all three challengers as "AI/HBM-levered process-control growth" and prices them accordingly, i.e., as if they were smaller versions of the same high-quality business. On EV/Revenue the dispersion is starker (KLA ~17-20x vs NVMI/CAMT ~10x vs ONTO ~5x), reflecting KLA's superior margins, but the P/E convergence between KLA, Nova, and Camtek is the mispricing this note flags.

### Where consensus could be wrong

1. **Camtek needs evidence of customer-level qualification durability to justify a near-KLA multiple.** KLA is the only unambiguous full qualification-gate monopoly of the four (model #2 flavor ii); Camtek's AP-inspection franchise is contestable and China-double-exposed, a semi-cyclical specialist (model #13) priced as if it shared KLA's structural durability. The multiple gap between Camtek (~33x) and a true monopoly should be wider, not ~flat.
2. **The multiple-compression risk is mis-located.** Consensus worries about KLA's "expensive" 30-36x, but KLA's leading-edge inspection core is the most insulated from the two structural threats (bundling, ML virtual metrology), which fall hardest on standalone metrology, i.e., on Nova and Onto, the names trading at similar or only modestly-lower multiples. The derating risk is larger where the market perceives it as smaller.
3. **The AP boom is a double-edged sword for the trio.** It is their growth engine and the reason KLA (AP +70% to $950M in FY25, ~$1.1B tracking for CY26) and AMAT (bundling) are entering their turf. The likely equilibrium (KLA captures the high-resolution HBM4/hybrid-bonding tier while specialists hold the cost-sensitive mid-range) means the trio's AP growth comes at structurally lower incremental margins than their current multiples imply.
4. **Onto's discount may be the most defensible relative value** if it holds AP-metrology share against KLA and monetises Discover, but that "if" is exactly the swing factor, and its sub-scale R&D budget is the bear case. Onto is the clearest "value or value-trap" call in the group.
5. **Service/software is the un-priced moat.** The market values these four largely on hardware/growth multiples and under-credits KLA's recurring-revenue annuity (the KLA thesis now values it at ~$47-56B, ~18-21% of market cap at 25-30x service EBITDA, against the $80-120B this note first carried, once FY26 service landed at ~$3.1B / 23% of mix, so the annuity remains under-credited but by less than first claimed). The corollary: the trio's lack of a comparable annuity is also under-penalised; they are more cyclical than their multiples suggest.

### Reclassification triggers to watch (model #14)

- **KLA → de-rate:** TSMC discloses ML virtual metrology displacing ≥10% of inspection passes; or a Chinese 28nm-capable patterned-wafer inspector wins at SMIC (breaches the mature-node floor).
- **Camtek → de-rate:** Chinese AP-inspection substitute takes material share at domestic OSATs; or HBM AP capex digests and reveals the cyclicality under the growth multiple.
- **Nova → re-rate up:** materials/chemical metrology proves a durable, bundling-resistant gate at GAA/CFET; **→ de-rate:** in-line bundled metrology (AMAT/LRCX) demonstrably displaces standalone OCD, or the H2 2027 XPS entrant Nova expects wins a top-five-customer qualification.
- **Onto → re-rate up:** wins/holds AP-metrology share against KLA's high-end push, Discover attach climbs, and Dragonfly G5 converts a front-end evaluation into a 2027 tool-of-record win (also the first crack in KLA's row 1); **→ confirmed value-trap:** loses AP high-end to KLA while remaining sub-scale, now carrying $1.5B of converts.

### Non-consensus insights

- **Classify before you value (model #13).** KLA = structural compounder (qualification-gate monopoly, widening lock-in each node). Nova = semi-cyclical metrology-intensity play with a partial gate. Camtek and Onto = semi-cyclical AP-S-curve specialists. Only one of the four earns a true compounder multiple on the moat test, yet at May 2026 the market priced three of them near it (Camtek has since de-rated toward the discount this framework asks for; Onto has moved the other way). The pair trade the framework implies: own the monopoly (KLA) and the clearest niche-monopoly-adjacent metrology gate (Nova) at premium multiples; demand a wider discount for the contestable AP specialists (Camtek) than the market currently offers.
- **"Picks-and-shovels at rising floors" (L2) applies to all four, but floor height tracks moat type.** KLA's trough floor is the highest in WFE (intensity + service annuity); the specialists' floors rise with AP/HBM but remain cyclically exposed and contestable. The category is attractive; the dispersion within it is the alpha.
- **The metrology/inspection distinction is the single most important and least-appreciated split.** Inspection (data-accumulation moat) is KLA-monopolistic and bundling-resistant; metrology (physics-and-modeling) is contestable and bundling/ML-exposed. Investors treating "process control" as one homogeneous high-quality bucket are mispricing the structurally weaker metrology half, which is most of what the trio actually sells.
- **The AP collision resolves on resolution, not price.** Because a missed defect at HBM4/hybrid-bonding scraps a multi-thousand-dollar stacked package, the highest-resolution inspector wins the highest-value work regardless of price, and that is KLA. The specialists' durable territory is therefore the cost-sensitive, lower-stakes mid-range, which grows in volume but not in pricing power. This reframes the trio's AP exposure from "high-margin growth" to "high-volume, margin-capped growth."

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this sector. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the sector evidence above, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Generalist - Overview]] · [[Industry - Semiconductors]] (not yet applied: [[Lens - Value Layer Monopoly]] to the Klarity/RAPID yield-software layer, [[Lens - Automation & AI Readiness]] to ML virtual metrology)
- **Triggers that fired**:
	- Industry - Semiconductors · #2 qualification-gate monopolies — KLA's share understates a flavour-(ii) gate in patterned-wafer/reticle inspection; Camtek's HBM 3D-metrology tool-of-record status may be a narrower gate than the 'contestable specialist' label allows. Tested by Onto's Dragonfly G5 front-end decisions (2027) and Camtek's HBM share as KLA pushes the high end.
	- Industry - Semiconductors · #13/#14 classification and reclassification — only KLA passes the compounder test; live reclassification watch-items are a Chinese 28nm-capable patterned-wafer inspector (KLA), the H2 2027 XPS entrant (Nova), Dragonfly G5 front-end conversion (Onto) and Chinese AP-inspection substitution at domestic OSATs (Camtek).
	- Industry - Semiconductors · #18 cycle vs structural — all four printed records in the same 2026 quarter on a ~39% WFE year, so the split between AP/GAA intensity (structural) and cycle is unresolved, and the specialists' order books are #19-type noisy proxies rather than proof of share.
- **Disconfirming check**: the models agree KLA is the only true compounder, which is the cue to hunt its bear case: FY26 landed $1.3B short on optics supply, one third-party tally puts its China share at ~34.5% of the September 2026 quarter (not the thesis's ~22%), and ~55x LTM into back-to-back ~39%/38% WFE years is the peak-multiple base rate the 'monopoly at any price' read must beat.

## Related Research

- [[Research/2026-10-15 - KLAC - Camtek YTD Orders Over 800M 2027 Outlook Over 800M Advanced Packaging - earnings]]

- [[Theses/KLA - KLA Corporation]]: anchor thesis; process-control intensity growth algorithm, competitive set, 5 non-consensus insights
- [[Research/2026-03-20 - Lam Research and Applied Materials Evaluation]]: KLA process-control share, GM/OM/ROIC profile, "highest-quality compounder" framing
- [[Research/2026-03-20 - Semis - Gemini WFE Equipment Canvas]]: KLA PC share trajectory; 8 Series / Surfscan detail; AP $950M (+70% YoY)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: HBM4 16-Hi sub-10μm bump-pitch → ~3x bond-line inspection intensity (the AP-collision driver)
- [[Mental Models/Industry - Semiconductors]]: #2 qualification-gate monopolies, #6 asymmetric margin reversion, #8 architecture transitions remap bottlenecks, #13/#14 classification & reclassification, L2 WFE rising floors
- [[Sectors/Semiconductor Capital Equipment]]: parent WFE hub (Top-5 oligopoly, PC share, AP scaling)
- [[Sectors/Photonic Metrology]]: sister sub-cluster (AEHR/FORM optical wafer test)
- [[Sectors/Semiconductor Test Equipment]]: back-end ATE adjacency
- [[Research/2026-09-17 - AMAT 000660 - PhotonCap Hybrid Bonding 22 Company Map - deep-dive]]: PhotonCap HB map — KLA SoIC defect ~10× / AP PC intensity; Onto/Camtek bump-metrology misclassification
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: internal 3D-structure metrology "not yet" broadly available; destructive TEM cross-sectioning bottlenecks the 3D DRAM learning loop; KLA named as a candidate
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]] — Terafab research fab trains a first-time operator team on a transferred node from 2028: metrology/inspection-heavy ramp [est.]
- [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]] — KLA FQ1 FY27: revenue $4.14B (+13% QoQ, +29% YoY); Dec-qtr guide $4.7B ± $0.2B (~$210M above consensus), non-GAAP EPS $1.44 ± $0.11, non-GAAP GM 62.5% (memory-cost headwind); CY26 WFE mid-$150B, CY27 >$200B; FY26 shortfall supply-gated (optics); memory ~60% of 2027 mix [IR + call]
- [[Research/2026-11-14 - NBIS AMAT ONTO RKLB ASTS - Analytical Edge Earnings Review November 9-13 2026 11 Watchlist Tickers Q3 - earnings]] — The Analytical Edge: ONTO record $409.7M, ~57.6% non-GAAP GM, backlog >$1.3B, advanced-node +~50% [1×]
- [[Theses/CAMT - Camtek]] · [[Theses/ONTO - Onto Innovation]]: specialist theses (CAMT draft / medium; ONTO active / medium) promoted from this note's research-candidate list
- [[Research/2026-11-05 - KLAC - Q3 CY2026 AI Advanced Packaging Beat Raise - earnings]] — KLA FQ1 FY27: AP ~$1.1B CY26 (+>70%), services +14%, operating margin >46%
- [[Research/2026-11-09 - LRCX KLAC AMAT - China Revenue Share Plunges at Top 4 Chip Equipment Makers - news]] — KLA China 39.5% → 34.5% of Q3 revenue YoY (denominator effect); conflicts with KLA thesis ~22%
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]] — MS: WFE +38% 2027 after +39% 2026, logic tools 42% → 57%; a logic-weighted 2027 favours GAA metrology and KLA's foundry mix
- [[Research/2026-11-29 - LRCX AMAT KLAC - Senate MATCH Act Would Coordinate Tool Curbs With Allies Morgan Stanley NDAA Path - news]] — Silicon Report/EE Times + Morgan Stanley via Longbridge: Senate MATCH Act (S.4281) — allied tool-curb coordination, 150-day review, FDPR fallback, servicing restrictions; could ride the FY27 NDAA in December; MS sees no US semicap winner, Lam China ~+19% to ~$6B in 2026 [1×: MS]

## Legacy Callouts
<!-- Auto-managed by /archive-callouts. Addressed callouts older than the sweep threshold (default 180 days) are moved here from their original sections as plain bulleted entries: `- **<addressed-date>** · <type> · <section> · raised <fresh-date> → <body>` with a `**Response:**` sub-bullet. Sorted descending (newest first). Do NOT hand-edit. To exempt a callout from sweeping, add `[[pinned]]` to its header in-place. -->

## Log

### 2026-05-27
- Initial sector note created — process-control (inspection + metrology) sub-cluster of [[Sectors/Semiconductor Capital Equipment]], sibling to [[Sectors/Photonic Metrology]]. Analytical spine benchmarks [[Theses/KLA - KLA Corporation]] (the leading-edge inspection qualification-gate monopoly) against the three specialist challengers Nova (NVMI), Camtek (CAMT), Onto (ONTO). Core thesis: the four do not split one market — KLA owns front-end leading-edge inspection near-monopolistically (56-63% PC share, defect-library + Klarity/RAPID software moat), while the trio occupy faster-growing-but-smaller adjacencies (metrology, AP inspection), with advanced packaging the collision zone KLA is now invading (AP +70% to $950M FY25). Applied [[Mental Models/Industry - Semiconductors]] #2 (qualification-gate monopoly), #6 (asymmetric margin reversion), #13 (compounder vs semi-cyclical classification), L2 (WFE rising floors). Non-consensus call: only KLA earns a true compounder multiple on the moat test, yet the market prices Camtek (~33x) and Nova (~34x) near it; metrology (Nova/Onto) is structurally more exposed to bundling + ML virtual metrology than KLA's inspection core, so the multiple-compression risk is mis-located. No thesis notes exist for NVMI/CAMT/ONTO — flagged as `/thesis` research candidates. Sector status `draft` pending decision to promote. Next: run `/graph last` to register the new sector note + inbound adjacencies (KLA, AMAT, BESI, SemiCap, Photonic Metrology).
- Expanded ~2x (depth pass, same day): added sub-segment share map (12 process-control sub-segments mapped to leader/challengers/contestability), value-chain position, pricing-power trajectory table, per-company product + business-model deep dives (KLA/Nova/Camtek/Onto), fuller industry history with founder-level lineage tracing (KLA Instruments 1975 + Tencor 1976 → 1997 merger; Rudolph 1940 + Nanometrics 1975 → Onto 2019; KLA-Orbotech 2019; Nova-ReVera 2015 / Ancosys 2021), expanded M&A rationale/outcome table, deeper macro-shift mechanisms (intensity, AP TAM-creation, HBM4→HBM5, GAA→CFET, China asymmetry, ML virtual metrology, service/software dampener, export-control overlay), and a reclassification-triggers-to-watch block (model #14) in Investor heuristics. Analytical conclusions unchanged from the initial creation — this is a depth/scope expansion, not a thesis revision.

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-20
- [[Research/2026-09-17 - AMAT 000660 - PhotonCap Hybrid Bonding 22 Company Map - deep-dive]]: PhotonCap HB map — metrology as delay-window winner (SoIC defect specs tighten ~10×; bump inspection protected while bumps persist; Onto/Camtek sold as HB when bump-revenue) — KLA sleeve colour; no conviction/status change.

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: evaluation-method readiness is a development-speed limit for 3D DRAM — today TEM/FIB (failure analysis) carries it; inline internal-layer metrology is an open category where KLA is named and ONTO/CAMT fit is unproven [VB read] — no conviction/status change.

### 2026-10-15
- [[Research/2026-10-15 - KLAC - Camtek YTD Orders Over 800M 2027 Outlook Over 800M Advanced Packaging - earnings]]: Camtek YTD orders >$800M + 2027 outlook >$800M on AI AP — AP-inspection intensity confirmation for metrology sleeve.

### 2026-10-20
- [[Research/2026-10-19 - SPCX LRCX AMAT KLAC - Terafab First ASML EUV Scanner Mid-2027 Volume Fab Mid-2030 - news]]: a first-time fab operator learning a transferred Intel 14A node in a research fab is a metrology- and inspection-heavy ramp from 2028 [est.]; unsized, no vendors named beyond ASML. No peer contradicted.

### 2026-10-29
- [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]]: KLA: AP process-control ~$1.1B CY26 (+>70%, claimed ~2x AP market), hybrid-bonding sensitivity toward ~100nm drives laser-scanning/Gen4 mix; DRAM needs logic-class process-control intensity; memory ~60% of 2027.

### 2026-11-15
- [[Research/2026-11-14 - NBIS AMAT ONTO RKLB ASTS - Analytical Edge Earnings Review November 9-13 2026 11 Watchlist Tickers Q3 - earnings]]: ONTO Q3 restated; AP vs advanced-node attribution unresolved; wikilink only.

### 2026-11-29
- [[Research/2026-11-29 - LRCX AMAT KLAC - Senate MATCH Act Would Coordinate Tool Curbs With Allies Morgan Stanley NDAA Path - news]]: Related Research + Log. Process control explicitly inside the MATCH scope debate (servicing + FDPR): KLA by inference, Camtek ~49% China directly exposed.

### 2026-12-02
- Refreshed: Q3 CY26 prints re-scale the trio (Nova >$1B FY26, Camtek ~$595M / 2027 >$800M, Onto ~$1.48B + Semilab + 27% Rigaku), CAMT/ONTO promoted to Active Theses, KLA FY26 $13.58B / AP ~$1.1B / service ~$3.1B, multiples dated to May 2026 — sector view unchanged: KLA-only-compounder holds, but Nova XPS entrant (H2 2027) and Onto Dragonfly G5 front-end evals are new tests.

### 2026-12-09
- Sector review: Onto discloses two record businesses; reframed share transfer around same-step tool displacement.
