---
publish: true
date: 2026-12-09
tags: [sector, moc]
status: active
---

# Optical Networking & Photonics

## Active Theses
- [[Theses/LITE - Lumentum]]: Lumentum (physics-gated 200G EML laser monopoly / 50-60% EML share / $2B NVIDIA investment / FY26 revenue $3.01B, FQ1'27 $1.26B at 53.2% non-GAAP GM / signed to [[Theses/MRVL - Marvell Technology]] 2 Nov 2026 at a fixed 4.5x all-stock ratio, ~$115B EV, originally guided to 1H CY28; [December S-4](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133358/tm2630233-1_s4.htm) now targets end-CY2027, conditional / Cloud Light transceiver vertical integration / HIGH conviction)
- [[Theses/IQE - IQE]]: IQE (world's largest independent III-V epitaxy / strategic review concluded 27 Apr 2026 with no bid and no Taiwan sale / £81M raise at 19.8p with MACOM taking ~11.5% / Tower InP epiwafer LTA Jun 2026 / ~28p at Dec 2026 / MEDIUM conviction, M&A leg refuted, InP supply-agreement leg intact)
- [[Theses/SIVE - Sivers Semiconductors]]: Sivers Semiconductors (ELS layer of the CPO ramp / Glasgow 100mm InP fab / DFB laser arrays for Ayar Labs + Aeva + POET + Imec / 'only listed ELS pure-play' framing contradicted by AAOI's Nov 2026 hyperscaler CPO laser-diode contract / thesis now MONITORING, LOW conviction)
- Draft theses in the sector, not yet active: [[Theses/COHR - Coherent]] (draft, medium) and [[Theses/AAOI - Applied Optoelectronics]] (draft, low).

## Key industry questions
- Does the **1.6T/CPO inflection year** (2026) unfold as consensus expects (22M 1.6T units, ~49M 800G+, $26B Ethernet AI optics), or does the Goldman upward revision (+58% to 33.5M 1.6T units) point to consensus being systematically late on ramps that are now physics-limited rather than demand-limited? By December 2026 the supplier prints lean towards the latter, with Lumentum's FQ1'27 at $1.26B (more than double the year-earlier quarter), Coherent's Datacenter & Communications segment +79% YoY to $1.95B in the September quarter, Eoptolink confirming 1.6T modules in volume production, and Nvidia Spectrum-6 CPO switches shipping on TSMC COUPE from August, while the published 2026 unit forecasts above are still the March 2026 vintage and have not been re-based in the vault.
- Will **Chinese module dominance** (Innolight 50-60% 1.6T share, 7 of top 10 merchants, 60% of NVDA GB200 volume) extend up the stack into laser chips and DSPs, or does the 3% Chinese InP localization rate at 25G+ and 0% at 200G represent a permanent Western chokepoint that compounds with each speed generation because failure rates scale with the 4th power of bandwidth?
- Does **co-packaged optics (CPO)** redistribute value away from transceiver makers (Lumentum Cloud Light, Coherent, Innolight) toward silicon photonics foundries (TSMC COUPE, GlobalFoundries/AMF, Tower) and vertically integrated ASIC houses (Broadcom, NVIDIA, Marvell/Celestial), or does the "SiPh paradox" (every SiPh chip needs an external InP laser) mean component-level chokepoint players are net winners regardless of where module value shifts?
- Is the **EML five-player oligopoly** (Lumentum + Coherent + Broadcom + Mitsubishi Electric + Sumitomo ≈ 75.9% of EML revenue) structurally durable given butt-joint regrowth barriers, or does Coherent's 6-inch InP platform lead (2+ years ahead of Lumentum's Greensboro 2028 target, 4x device density, 50% cost reduction) collapse Lumentum's pricing power by 2027-2028 even if it doesn't close yield parity? The oligopoly question changed shape in November 2026, since Lumentum signing to Marvell (originally guided to 1H CY28; [December S-4](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133358/tm2630233-1_s4.htm) now targets end-CY2027, conditional) leaves Coherent as the last large independent Western InP house at the same moment it booked a ~$20B five-year PhotonLink LTA, doubled internal InP capacity a quarter ahead of plan and pitched itself as the 'independent optical partner without competitive conflict', so the live test is whether module makers re-source EML and CW volume to Coherent during the ~18-month interim before close.
  - *2026-08-15 /sync: same-week COHR recaps contradict on the mechanism; do not merge.* PhotonCap: 6-inch already yields higher than 3-inch on EML/CW/PD; InP production (not demand) is the named bind; FY27 booked / 2028 POs; CPO/NPO as content-parity not a TAM cliff [1×: PhotonCap / COHR call]. IA: "the only way the numbers make sense is if yield is bad"; wafer-diameter ≠ parametric yield (RIN / PCE / λ-grid); hide-the-four-plots; 80% CPO-laser GM vs 30–40% isolator-FAU [1×: IA]. Arbiter: COHR publishes the 50°C four-plots near LITE's RIN < −155 dBc/Hz, *or* a hyperscaler qualifies COHR 200G EML at volume, *or* FQ1 misses $2.2B. (per [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]], [[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]])
- How does the **optical circuit switch (OCS)** market, revised from $500M to $1.5B for 2026 and projected at $2.5B by 2029, reshape hyperscaler capex allocation? Is this a permanent category (Google Apollo, Marvell-Lumentum R300 demo at OFC 2026, Ironwood TPU) that compresses traditional electrical spine-switch TAM, or a niche for workloads where topology reconfiguration dominates vs. pure bandwidth?
- Are **transitional architectures** (Linear Pluggable Optics removing the DSP, DSP-lite coherent-lite, NPO near-packaged optics) a multi-year deployment category or a 12-18 month bridge, and does LPO adoption at ~33% of 800G intra-datacenter by 2026-2027 structurally damage the Marvell/Broadcom DSP duopoly before CPO matures?
- Can **AAOI** execute $1B FY26 revenue (+120% YoY) on $200M+ 1.6T orders and $124M+ 800G orders from hyperscalers, or does its customer concentration (Microsoft 44% in 2024, top-10 = 95%), prior hyperscaler churn allegations (Amazon/Microsoft "walked away" per Culper/BMF short reports), and dependence on merchant Western EML chips make it a structurally lower-moat path into the supercycle? Execution has largely held through Q3 2026 (revenue $269.9M, Q4 guide $385-420M, which puts FY26 near $1.0B at the midpoint), but non-GAAP GM of 28.7% missed its own 29-30.5% guide on 400G mix, the top three customers took 41% / 28% / 23% of the quarter, capacity expansion is running late on supply and construction delays, and the $550M ATM plus a second hyperscaler deal of ~$2.2B committed against a '>$10B' headline reframe the question from 'can it hit $1B' to whether it can earn above a 30% gross margin at 1.6T.
- Does **thin-film lithium niobate (TFLN)** (HyperLight/UMC/Wavetek foundry partnership March 2026, 400G-per-lane PICs, 145 GHz bandwidth) emerge as the dominant modulator technology at 3.2T/6.4T, displacing both EML and Mach-Zehnder SiPh and resetting the competitive clock?

## Industry history

**Phase 1: Laser fundamentals (1960–1990):** Theodore Maiman's ruby laser (1960, Hughes Research Labs) and Kao/Hockham's optical fiber transmission theory (1966, STL Harlow; earned Kao the 2009 Nobel) established the two primitives. Corning demonstrated 20 dB/km silica fiber (1970). The first commercial optical telecom systems went live in the early 1980s at 45 Mbps using 850nm multimode GaAs lasers. **II-VI Incorporated** was founded in 1971 by Carl Johnson and James Hawkey as a materials specialist in ZnSe/ZnS infrared optics for CO2 lasers. **JDS Fitel** (Canada) and **Uniphase** (USA) emerged as independent optical component makers through the 1980s. **Corning, Lucent (Bell Labs), and Nortel** led long-haul WDM system development.

**Phase 2: WDM buildout and telecom bubble (1990–2001):** Wavelength-division multiplexing arrived commercially in 1995: a single fiber carrying 40+ wavelengths at 2.5 Gbps each. Internet traffic tripled annually 1995-2000. **JDSU** formed July 1999 from the $6B merger of JDS Fitel and Uniphase and peaked at $153B market cap March 2000, the largest component vendor in optical networking. **Nortel Networks** peaked at $398B market cap September 2000 (35% of TSX weighting) as the dominant optical transport equipment maker. **Applied Optoelectronics (AAOI)** was founded 1997 in Sugar Land, Texas by Thompson Lin. **Lumentum's roots** trace through JDS Fitel's InP laser programs acquired 1997-1999. Fiber infrastructure buildout added 39M miles of fiber 1996-2001, most of it "dark" (unused) for years. The bubble burst March 2000: JDSU collapsed 99%, Nortel 99%, Global Crossing/WorldCom bankrupted. Optical component market revenue fell from ~$40B (2000) to ~$7B (2002).

**Phase 3: Telecom consolidation and survival (2002–2013):** Surviving optical vendors consolidated. Cisco acquired **Cerent** ($7B, 1999), **Pirelli Optical Systems** ($2.2B, 2000), and later Acacia Communications ($4.5B announced 2019, closed 2021). **Ciena** acquired Nortel's MEN (optical networking) business March 2010 for $773M out of bankruptcy, its survival moat. **Finisar** consolidated transceivers. **Oclaro** formed 2009 from the Bookham/Avanex merger. **II-VI** pivoted from CO2 laser optics into RF/compound-semi diversification. **Nortel** bankrupted 2009. The industry entered a ~10-year revenue-flat period 2003-2013 as dark fiber was lit up organically without new capacity buildout. EML and DFB laser development continued quietly at JDSU, Oclaro, Finisar, Sumitomo, Mitsubishi.

**Phase 4: Datacom takeover and company reformation (2015–2020):** JDSU split August 1, 2015 into **Lumentum** (optical components, chips, lasers) and **Viavi Solutions** (network test/measurement). Datacenter interconnect became the primary growth driver as hyperscale cloud (AWS, Azure, GCP) passed telecom as the largest optical buyer. **Finisar merged with II-VI** ($3.2B, closed September 2019). **Oclaro acquired by Lumentum** ($1.8B, closed December 2018), consolidating InP and indium phosphide foundry assets. **Acacia Communications** went public (2016), acquired by Cisco ($4.5B, 2021) for coherent DSP + pluggable ZR technology. **Broadcom** entered EML lasers via its **Avago → Emulex → Infineon Fiber Optics** heritage (Breinigsville, PA InP fab from former Agere/Bell Labs). **Innolight Technology** (China, founded 2008) scaled from $50M (2015) to $1B+ (2021) on 100G/400G datacom demand.

**Phase 5: Pre-AI optical stabilization (2020–2022):** 400G ramp dominated datacom 2020-2022. **II-VI acquired Coherent Inc.** ($7B, closed July 2022) and adopted the Coherent name, creating a vertically integrated $5B+ photonics conglomerate spanning materials (SiC, InP) → lasers → transceivers → industrial/auto. Post-merger integration pain (high debt, margin compression, SiC overcapacity) weighed on COHR through 2023-2024. **Jim Anderson** (ex-Lattice Semiconductor) appointed CEO effective June 3, 2024 and began aggressive margin turnaround. **Lumentum acquired Cloud Light** ($750M, closed October 2023) for pluggable transceiver vertical integration. NVIDIA's DGX-H100 (2022) launched the current AI networking era but optical deployment density stayed limited to ~4-8 transceivers per GPU.

**Phase 6: AI optical supercycle and CPO inflection (2023–2026):** NVIDIA's H100/H200/Blackwell/GB200 ramp drove optical interconnect demand exponentially: a single GB200 NVL72 rack uses 288 GPUs requiring thousands of optical interconnects per rack. **800G shipments grew from ~5M (2023) to 24.5M (2025) to forecast 63M (2026, 2.6x YoY).** **1.6T commercial launch began 2025, with 22M unit forecast for 2026 (and Goldman upward revision to 33.5M).** **Innolight** overtook Finisar/Cloud Light as #1 transceiver vendor 2024 at ~40% 800G share. **Chinese merchant suppliers** (Innolight, Eoptolink, Accelink, Hisense, Hilink, Source Photonics China) captured 7 of top 10 positions and 60% of NVIDIA GB200 volume. **Lumentum became sole 200G EML supplier at volume** with 8x capacity expansion from FY23 and still demand-constrained. **Broadcom Bailly CPO** shipped 50,000+ switches (first commercial CPO product). **NVIDIA announced Spectrum-X and Quantum-X CPO switches** with TSMC COUPE optical engines for 2026 deployment. **NVIDIA invested $2B each** in Lumentum and Coherent (March 2026): explicit dual-supplier hedge on the InP EML bottleneck. **GlobalFoundries acquired AMF** (November 2025) for world's largest dedicated SiPh foundry. **Tower Semiconductor tripling SiPh capacity** by mid-2026 on $650M investment. **TSMC COUPE entered risk production with AMD** February 2026, targeting 6.4T per package H2 2026. **HyperLight/UMC/Wavetek announced TFLN Chiplet foundry partnership** March 12, 2026. **OCS market revised from $500M to $1.5B for 2026**, $2.5B by 2029. **IQE placed under UK Takeover Code offer period** September 2025, stock rallied >1,000% from 4.7p to ~52p; the review then concluded on 27 April 2026 with no bid and no Taiwan sale, replaced by an £81M raise at 19.8p in which MACOM took ~11.5% plus two board seats. The second half of 2026 turned guidance into prints and the laser layer into an M&A asset: Lumentum posted its first $1B quarter (FQ4'26, $1,006M) in August and $1.26B in FQ1'27; Nvidia Spectrum-6 CPO began shipping on COUPE in August while SPIL started low-volume CPO optical-engine assembly in Q3 2026; a Reuters-reported FCC draft (4 August) to bar Chinese transceivers put Innolight's ~62% US revenue share in play; Coherent printed $2.37B in the September quarter with a ~$20B single-customer PhotonLink LTA; and on 2 November **Marvell signed to acquire Lumentum** in a ~$115B EV all-stock deal, the first time a DSP and custom-silicon vendor has bought the largest merchant InP laser house.

**Phase 7: 2026-2030 outlook (forward roadmap):** 1.6T volume mainstream 2027 (consensus 22M units 2026 → 65M+ 2028); 3.2T pilots emerge 2028 with EML at 200G/lane ×16 or TFLN at 400G/lane ×8 lanes; 6.4T appears 2029-2030 in CPO-only deployments. TSMC COUPE 12.8T per package targeted by 2028. Lumentum Greensboro 6-inch InP fab production mid-2028 ($5B revenue capacity); Coherent's four 6-inch InP fabs fully online ~2027 (internal InP capacity doubled YoY by September 2026, Zurich six-inch starts 1H 2027, capacity more than doubles again by end-2027); Eindhoven Smart Photonics 6-inch online 2028 (€150M EU Chips Act). CPO penetration projected 5-10% of new deployments 2026, 25-35% by 2028, 50%+ by 2030. OCS market $2.5B by 2029 per Cignal AI. TFLN volume via UMC 8-inch foundry 2027-2028 enables 3.2T modulator alternatives. Chinese 200G EML localization milestones expected 2028-2030 (Yuanjie / Everbright / Henlitz roadmaps; Source Photonics China demo timelines slip 12-24 months from Western leader). Optical AI compute (Lightmatter Passage, Lightelligence) crosses commercial threshold ~2027 for hyperscaler trials. By 2030, optical interconnect TAM ~$90-100B, SiPh foundry $10B+, EML chips $3-4B, OCS $2.5-3B.

## Technology primitives — modulators, modulation formats, wavelengths, reach

The optical interconnect stack stratifies along four orthogonal technology axes; understanding which axis competition operates on disambiguates most architectural debates.

**Modulator architectures (the active element converting electrical signals to optical):**

| Architecture                                 | Material                       | Bandwidth ceiling                                  | Power efficiency             | Cost per Gbps     | 2026 commercial state                            |
| -------------------------------------------- | ------------------------------ | -------------------------------------------------- | ---------------------------- | ----------------- | ------------------------------------------------ |
| **DML** (Directly Modulated Laser)           | InP DFB                        | ~50G NRZ / 100G PAM4                               | High (no external modulator) | Lowest            | Volume at 100G; declining at 200G+               |
| **EML** (Electro-absorption Modulated Laser) | InP DFB+EA butt-joint regrowth | ~200G PAM4 commercial; 400G demoed (LITE OFC 2026) | Moderate                     | Mid (single chip) | **Sole commercial 200G/lane volume modulator**   |
| **MZM-SiPh** (Mach-Zehnder, silicon)         | Silicon waveguide + ext. InP CW laser | 100-200G PAM4; 400G coherent                       | Lower (drivers required)     | Low at scale      | CPO dominant: TSMC COUPE, Broadcom Bailly, NVIDIA Quantum-X / Spectrum-X |
| **MZM-InP** (Mach-Zehnder, indium phosphide) | InP MZM (monolithic with laser) | 200G PAM4; 400G coherent                                  | Moderate                     | Mid-high          | Coherent telecom: NEL/NTT, Fujitsu Optical, Ciena WaveLogic 6 |
| **TFLN** (Thin-Film LiNbO3 — MZM topology)   | Thin-film LiNbO3 on Si + ext. laser | 145 GHz demoed; 400G/lane                            | Highest at high BW           | Higher initially  | 2026 foundry launch (HyperLight/UMC/Wavetek); pre-volume |
| **EOP** (Electro-Optic Polymer)              | Organic polymer + ext. laser   | 100GHz+                                                  | Moderate                     | Unknown at scale  | R&D (Lightwave Logic LWLG)                       |
| **MRM / Ring resonator**                     | Silicon resonant + ext. laser  | Wavelength-selective; ≤100G/lane                          | Highest (resonant)           | Low               | Niche CPO + DWDM intra-DC (Ayar Labs TeraPHY)    |

> [!error] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *What is the material used for **MZM** (Mach-Zehnder) lasers, silicon photonics is not the right answer. Is this the standard (and only) architecture for CPO?*
>
> **Response:** MZM is a topology (Mach-Zehnder interferometer), not a material — silicon photonics is the CPO-dominant implementation but MZMs are also built in InP (NEL/Fujitsu/Ciena coherent line cards), thin-film LiNbO3 (the TFLN row), and bulk LiNbO3 (legacy coherent). MZM-SiPh leads CPO today (TSMC COUPE, Broadcom Bailly, NVIDIA Quantum-X) but is not the only viable architecture — ring resonators (Ayar Labs TeraPHY) compete on density and TFLN-MZM (HyperLight 2028+) on bandwidth. Table updated to split MZM by material; full breakdown in §Technology primitives → Modulator topology vs material clarification immediately below.

> [!todo] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *Can you map this table to actual listed companies and the products that they're selling. I want to understand who are the players at each technology stack.*
>
> **Response:** Mapping table added immediately below — each modulator architecture mapped to listed-ticker exposure with specific products and stack position. Key clusters: LITE/COHR at DML+EML; MRVL/AVGO/CSCO/INTC/GFS/TSEM at MZM-SiPh; NTT/Fujitsu/CIEN at MZM-InP; QUBT/LWLG at TFLN/EOP frontier; Ayar Labs (private) holds the ring-resonator path. See §Technology primitives → Modulator architecture → listed-company exposure mapping.

**MZM topology vs material clarification.** MZM (Mach-Zehnder) is a *modulator topology*, not a material: light splits into two arms, one arm receives an electrically-induced phase shift via the host material's electro-optic effect, and the recombined output produces intensity/phase modulation by interference. The MZM is the modulator; in most implementations it requires a separate CW laser source (only InP-MZM is monolithic with its own laser). Implementations differ by material with distinct physics tradeoffs:

- **Silicon-photonic MZM (CPO-dominant):** silicon waveguide + thermal or p-n junction phase shifter; requires external InP CW laser (silicon's indirect bandgap cannot lase). Power-efficient at 300mm-wafer scale and CMOS-compatible. TSMC COUPE, Broadcom Bailly, NVIDIA Quantum-X / Spectrum-X all use SiPh-MZM.
- **InP-MZM (coherent telecom standard):** monolithic InP wafer integrating laser + MZM modulator on the same die. InP's electro-optic coefficient is ~3x silicon's, enabling shorter arms and lower insertion loss, but InP wafers are 3-4-inch (vs silicon's 300mm) and ~10x more expensive per area. NEL (NTT subsidiary), Fujitsu Optical Components, and Ciena WaveLogic 6 use this for 400G/600G/800G coherent line cards.
- **TFLN MZM (next-gen, 3.2T+):** thin-film lithium niobate bonded on silicon. LiNbO3's electro-optic coefficient is ~30x silicon's, the highest of any practical material, enabling 145 GHz demonstrated bandwidth at short arm lengths. HyperLight/UMC/Wavetek announced 6/8-inch foundry partnership March 2026; commercial volume targeted 2027-2028. The TFLN row above represents this path.
- **Bulk LiNbO3 MZM (legacy coherent):** discrete waveguide-on-LiNbO3 chip, the ≥1990s long-haul coherent standard. Bulky form factor (~50mm chip length) ages out as TFLN scales; Sumitomo Electric, Fujitsu, and Exail are residual incumbents.

**Is MZM-SiPh the only CPO architecture?** No: three viable CPO modulator paths in 2026:

1. **MZM-SiPh (dominant, ~95% of 2026 CPO volume):** TSMC COUPE 6.4T-class engines (AMD risk prod Feb 2026); Broadcom Bailly (50K+ switches shipped, first commercial CPO product); NVIDIA Quantum-X / Spectrum-X with TSMC COUPE engines; Marvell-Celestial AI Photonic Fabric. Industry default for 2026-2028.
2. **Ring resonator (MRM, niche but growing):** Ayar Labs TeraPHY chiplet (Intel co-package partnership, NVIDIA + GlobalFoundries co-investors); IBM Research demos. ~10x denser per Tb/s than MZM (resonator footprint << arm length) but temperature-sensitive: it requires precise thermal stabilization to lock the resonant wavelength to the laser carrier. Better suited to dense WDM where density matters more than thermal margin.
3. **TFLN MZM (future, 3.2T+ deployments):** HyperLight foundry roadmap targets CPO integration where SiPh-MZM hits voltage-length-product limits at 6.4T+. The 30x-stronger EO coefficient becomes essential when the modulator (not the laser) becomes the bandwidth bottleneck. Pre-volume in 2026; expected hyperscaler trials 2028-2029.

**Modulator architecture → listed-company exposure mapping.** Each architecture maps to specific listed-ticker exposure for portfolio construction:

| Architecture | Listed Companies (tickers) | Specific Products / Programs | Stack Position |
|---|---|---|---|
| **DML (100G)** | Lumentum (LITE), Coherent (COHR), Broadcom (AVGO), Mitsubishi Electric (TYO:6503), Sumitomo Electric (TYO:5802), Innolight (300308.SZ) | LITE 100G CWDM4/LR4 DFB chips; COHR 100G DFB; AVGO Breinigsville-fab DFBs; merchant 100G DFBs (Mitsubishi/Sumitomo) | Component (laser chip) |
| **EML (200G PAM4)** | Lumentum (LITE — sole 200G volume, 50-60% share), Coherent (COHR — qualifying), Broadcom (AVGO — captive), Mitsubishi Electric (TYO:6503), Sumitomo Electric (TYO:5802) | LITE 200G EML; COHR Greensboro 6-inch InP 200G (qualifying); AVGO captive EML for Tomahawk linkages; Mitsubishi 200G mass prod April 2024; Sumitomo qualifying | Component (laser chip) |
| **MZM-SiPh (CPO + pluggable + coherent)** | Cisco/Acacia (CSCO), Marvell (MRVL), Broadcom (AVGO), Intel Foundry (INTC), GlobalFoundries (GFS via AMF), Tower Semi (TSEM), TSMC (TSM) | TSMC COUPE 6.4T optical engine (AMD risk prod); AVGO Bailly CPO (50K+ shipped); CSCO/Acacia coherent ZR/ZR+; MRVL COLORZ + Celestial Photonic Fabric; GFS-AMF SiPh foundry; TSEM ARM/PCIe SiPh PIC | Foundry / module / system |
| **MZM-InP (coherent telecom)** | NTT (TYO:9432, NEL subsidiary), Fujitsu (TYO:6702, Fujitsu Optical Components), Ciena (CIEN), Lumentum (LITE) legacy, Coherent (COHR) | NEL InP MZM modulators for 400G/600G/800G coherent; Fujitsu InP MZMs for telecom equipment; Ciena WaveLogic 6 with InP MZM; LITE/COHR legacy InP MZMs | Component / line card |
| **TFLN (thin-film LiNbO3)** | Quantum Computing Inc (QUBT), United Microelectronics (UMC) for foundry, HyperLight (private — Series A 2024), Wavetek (private) | QUBT TFLN process / NJ fab; HyperLight-UMC-Wavetek foundry March 2026 (6/8-inch wafers); HyperLight 400G-per-lane PIC | Foundry / IP / PIC |
| **EOP (electro-optic polymer)** | Lightwave Logic (LWLG) | LWLG polymer modulator IP; MPW samples; pre-revenue at <$300M mkt cap | IP / R&D |
| **MRM / Ring resonator** | Ayar Labs (private — VC-backed by Intel Capital, NVIDIA, GlobalFoundries; reported $2.5B valuation 2024), IBM (IBM, research only) | Ayar Labs TeraPHY optical I/O chiplet (Intel co-package partnership); IBM CPO research demos | Component / chiplet |
| **Bulk LiNbO3 (legacy coherent)** | Sumitomo Electric (TYO:5802), Fujitsu (TYO:6702), Exail (private — Eutelsat-spun-out post-2022 merger) | Legacy 100G/400G coherent modulators (declining); displaced by TFLN over 2027-2030 | Component (legacy) |

Reading this mapping for portfolio expression: **DML/EML capture the laser-chip layer that every external-laser MZM/MRM/TFLN module requires** (per the SiPh paradox: silicon cannot lase), making LITE/COHR "arms-dealer" exposure to the entire MZM-SiPh CPO buildout regardless of which module/ASIC vendor wins downstream. **MZM-SiPh listed exposure is broad** (CSCO/MRVL/AVGO/INTC/GFS/TSEM) but each is diversified: no pure-play public ticker captures the SiPh-MZM stratum the way LITE captures EML. **TFLN and EOP are pre-revenue venture-stage bets** with limited public expression (QUBT, LWLG); the Ayar Labs ring-resonator path remains private. **MZM-InP is a legacy + coherent-telecom layer** captured most directly through CIEN (US-listed) and JP-listed NTT/Fujitsu, counter-cyclical exposure to the telecom optical re-investment thesis (heuristic #11).

Physics gates: DML hits chirp ceiling at >100G; EML faces butt-joint regrowth yield wall at >200G/lane (failure rate ∝ bandwidth^4); MZM-SiPh faces voltage-length product limits at 6.4T+ requiring complex drivers (silicon's small electro-optic coefficient forces long arms); TFLN's 30x-stronger EO coefficient unblocks this electrically but manufacturing maturity lags 3-5 years behind SiPh. The 200G EML chokepoint reflects this physics ladder: every commercial modulator architecture strains its respective limit at 200G/lane simultaneously, which is why the Lumentum monopoly is structurally durable through the 1.6T cycle.

**Modulation formats by speed generation:**

| Format | Bits/symbol | Used at | Driver complexity |
|---|---|---|---|
| NRZ (Non-Return-to-Zero) | 1 | ≤100G/lane | Simplest |
| PAM4 (4-level pulse amplitude) | 2 | 200G/400G/800G/1.6T per lane | Moderate (DSP heavy) |
| PAM6 / PAM8 | 2.58 / 3 | 3.2T+ (development) | Higher SNR demand |
| DP-QPSK / DP-16QAM / DP-64QAM | 4 / 8 / 12 | Coherent telecom + ZR/ZR+ pluggables | Highest (coherent DSP) |
| OOK (on-off keying) | 1 | LPO short reach | Simplest (no DSP) |

**Wavelength assignments (datacenter optics):**

| Band | Wavelength | Use | Trajectory |
|---|---|---|---|
| 850nm multi-mode | 850nm | AOC + SR <100m (VCSEL) | Phasing out at 1.6T |
| O-band | 1310nm region | DR/FR ≤2km (zero-dispersion in SMF) | Dominant for AI clusters |
| C-band | 1550nm region | LR/ER/ZR ≥10km (fiber loss minimum) | DCI + telecom |
| CWDM4 | 1271/1291/1311/1331 | Legacy QSFP+ multiplex | Sunsetting |
| LAN-WDM (LR8) | 1295-1310 dense grid | 800G/1.6T DR8/FR8 | 1.6T dominant scheme |

**Reach categories** (defines transceiver SKU proliferation and laser power requirements):

| Category | Reach | Typical use | Power draw 800G |
|---|---|---|---|
| AOC (active optical cable) | <3m | Chip-to-chip intra-rack (often LPO/DML) | ~12W |
| SR (short reach) | <100m | Rack-to-rack intra-row | ~15W |
| DR (data center reach) | ≤500m | Within data hall | ~17W |
| FR (far reach) | ≤2km | Cross-campus | ~20W |
| LR (long reach) | ≤10km | Metro DCI | ~22W |
| ER / ZR / ZR+ | ≤40/120/400km | Long-haul DCI; coherent | ~25-30W |

Form factor evolution: SFP+ (10G) → QSFP+ (40G) → QSFP28 (100G) → QSFP-DD/OSFP (400G/800G) → OSFP-XD (1.6T) → NPO/CPO integrated (3.2T+). Each form factor halves power per Gbps roughly every 2 generations; pluggable thermal headroom exhausts at OSFP-XD ~30W per 1.6T port, forcing CPO migration at 3.2T+ deployment density.

**Speed-generation timeline and ASP curve:**

| Speed | First commercial | Volume year | Peak ASP | Mature ASP | Notes |
|---|---|---|---|---|---|
| 100G | 2014 | 2018 | ~$800 | $80-150 | CWDM4 / LR4 stable platform |
| 400G | 2018 | 2022 | ~$2,000 | $400-600 | DR4/FR4; 4×100G PAM4 |
| 800G | 2022 | 2024 | ~$1,500-2,000 | $600-800 (2025) | 8×100G or 4×200G PAM4 |
| 1.6T | 2025 | 2026-2027 | ~$3,000-4,000 | est. $1,200-1,500 (2028) | 8×200G PAM4 (EML-gated) |
| 3.2T | 2028E | 2029-2030E | est. $5,000+ | TBD | EML 200G×16 or TFLN 400G×8 |
| 6.4T | 2029-2030E | 2031+E | TBD | TBD | CPO-only; pluggable infeasible |

ASP compression cycle ~30-40% per generation as Chinese module scale catches up; component-level (EML, DSP) ASP rises 1.5-2x per generation due to physics-gated supply.

## Competitive dynamics

9 December 2026. [Marvell’s December call](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133817/tm2630233d7_425.htm) treats scale-up optics as a family of products and guides to a run rate; [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]] flags the missing customer attribution. Near-package modules, optical chiplets and co-packaged optics move the electrical-to-optical boundary to different points, so a dollar booked in one family cannot also count as a separate Photonic Fabric or CPO sale.

**Korea optics procurement blank (PhotonCap, Sep 2026):** Public Korean AI announcements name GPU + HBM and leave optical interconnect unspecified; domestic optics chain cannot yet certify/capacity at AI-factory scale — directing spend to US lasers/modules/packet-switch/CPO names already on NVIDIA capacity locks, with FCC transceiver-draft risk still able to reshape China-exposed module capacity. *(propagated 2026-09-17)*

**NPO supply versus orders, and the OCS supply stack (P Equity expert call, 26 Nov 2026, published 11 Dec; anonymous, single-source channel colour):** an anonymous expert says NPO is still in Beta-stage sample testing with no production version, that industry 2027 NPO demand guidance of ~20M units meets supply-capped shipments of ~5M, and that NVIDIA's 5M-unit NPO order is a 3–5 year master order within the prior 5–7M expectation rather than incremental demand [1×: P Equity expert]. On suppliers, Innolight is put at ~3M NPO units in 2027 (>50% of industry shipments), Eoptolink at hardly above 1M, and Coherent at ~500K–700K against a ~1M target, while Tower's 12-inch line has not yet formally entered volume production [1×: P Equity expert]. OCS supply is likewise tight: Lumentum 15,000–20,000 units targeting 40% of a Google 2027 demand above 50,000, Coherent at least ~5,000, Google in-house ~14,000, and NVIDIA only ~2,000 prototypes in 2027 before a 200,000-unit 2028 master order [1×: P Equity expert]. The sector read is that 2027 scale-up optical volume is set by packaging and silicon-photonics supply rather than by announced orders, and that Lumentum leads the OCS bottleneck; because the source is one anonymous expert, treat the split as channel colour until company disclosures confirm it ([[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]]).

The optical networking & photonics value chain splits into six strata with distinct competitive structures, each with its own pricing power trajectory:

| Stratum | Lead Players | Moat Structure | Pricing Power 2026 |
|---|---|---|---|
| **III-V epitaxy (upstream substrate)** | Coherent (6-inch InP, vertically integrated), IQE (pure-play Western, UK/US/Taiwan), Win Semiconductors (>50% GaAs foundry), IntelliEPI (CHIPS-funded, US), VPEC (Taiwan), LandMark Opto | 12-24mo customer qualification; MOCVD/MBE process know-how; 70% InP supply gap | Strengthening — 70% InP demand shortfall, LandMark trades at ~79x revenue on scarcity |
| **EML / DFB / CW laser chips** | **Lumentum 50-60% (sole 200G at volume; would become Marvell-owned only upon closing)**, Coherent (6-inch InP, qualifying 200G), Broadcom (Breinigsville InP fab, 50M unit capacity 2026), Mitsubishi Electric (200G mass-prod since Apr 2024), Sumitomo Electric (200G qualifying), Source Photonics | Butt-joint regrowth; failure rate scales with 4th power of bandwidth; top-5 = 75.9% of EML revenue | Strengthening at 200G+ (sole supplier pricing; double-digit price increases expected 2026); weakening at 100G (Chinese catch-up Yuanjie/Everbright) |
| **Optical DSP + ASIC** | Marvell (80%+ 800G DSP share; 1.6T Ara 3nm; 2nm Coherent roadmap), Broadcom (Tomahawk 6 switch ASIC, EML, DSP, BOLT; Bailly CPO), Cisco/Acacia (coherent DSP, pluggable ZR), MaxLinear, MACOM | 3nm/2nm design cycle cost; ecosystem lock-in; Chinese zero localization | Flat (Marvell gaining on Broadcom at 1.6T, but LPO threatens DSP TAM at short-reach) |
| **Transceiver modules (pluggable)** | **Innolight ~40% 800G, 50-60% 1.6T (#1 merchant)**, Eoptolink (#3 globally), Accelink, Cloud Light (Lumentum-owned), Coherent, AAOI, Hisense, HG Genuine | Vertical integration advantage; ASP compression from ~$1,200 (2023) to $600-800 (2025) at 800G; Chinese cost advantage | Weakening at module level (ASPs down 30-40%), except at bleeding edge (Cloud Light 70.5% GM on 1.6T EML-based) |
| **Optical contract manufacturing (EMS)** | **Fabrinet (dominant; FY26 to June printed $4.64B, +36%, vs $5.39B April estimate; ≥10% customers Cisco 20% / NVDA 16% / Nokia 11% / Amazon 11%)**, Benchmark Electronics, Sanmina, Celestica (selective) | Thailand concentration; precision optical alignment expertise; 50% capacity expansion underway | Strong — sold out through 2027, 2M sq ft expansion for +$2.4B capacity |
| **Advanced packaging / CPO integration** | **TSMC COUPE (risk prod with AMD Feb 2026; 6.4T H2 2026)**, Broadcom (Bailly 50K+ shipped), NVIDIA (Spectrum-X/Quantum-X 2026), Marvell (Celestial AI $3.25B — Photonic Fabric), GlobalFoundries/AMF (SiPh foundry), Tower Semi, Intel Foundry, Ayar Labs, Lightmatter, Ciena/Nubis ($270M Sept 2025) | Heterogeneous integration yield <70%; CoWoS capacity; wafer-scale optical alignment | Emerging — 2026 inflection year; hyperscaler adoption gated by yield |
| **Silicon photonic foundries** | **GlobalFoundries (AMF acquisition Nov 2025 — largest pure-play SiPh foundry)**, Tower Semiconductor ($650M capacity tripling by mid-2026), TSMC (COUPE 65nm+ PIC/7nm+ EIC), AIM Photonics, STMicroelectronics (re-entering), Intel Foundry | 300mm wafer scale; PDK maturity; 3 foundries = 60% of photonic wafer contracts | Strengthening as CPO scales; SiPh TAM $2.86B (2025) → $10.36B (2030) |
| **Optical circuit switching** | **Lumentum R300 (300x300 ports) + R64 MEMS-based**, Coherent (liquid crystal approach — second-scale switching), Google (internal Apollo OCS, deployed for years), Ciena Nubis (CPO angle) | MEMS mirror mfg knowledge; patent moat (1T+ mirror operating hours); physics advantage (ms vs s switching) | Emerging monopoly — Lumentum $400M+ backlog, market revised $500M → $1.5B for 2026 |

**Pricing-power trajectory is bifurcated by stratum.** Module-level ASPs compressed over the longer term (800G transceivers from ~$1,200 to $600-800 in 24 months as Chinese scale drove commoditization), but component-level pricing is moving the opposite direction. At the end of December 2026 shortages also interrupted module price declines: some makers raised 800G prices by 10% and some 1.6T modules by 25–30%, mainly for urgent distributor orders, because DSPs, particularly those on 3nm and 5nm, had been short all year [1×: China Securities Net via trendforce.com]. TrendForce subsequently reported that advanced optical DSP waits already exceeded a year and could reach the end of 2028 for some new orders [1×: TrendForce via benzinga.com]; AAOI said it had secured its H1 2027 DSPs, while late changes in specifications could not obtain extra chips [web: benzinga.com] ([[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]). Module makers that reserve supply early are therefore less exposed than those taking late customer upgrades. Major customers received priority, and industry feedback was mixed; whether contracted prices follow in H1 2027 will show if this is more than a spot squeeze. Chinese producers still account for about 56% of global module contract manufacturing capacity [web: trendforce.com]. Lumentum 200G EML pricing is increasing at double-digit rates in 2026 because it is the sole volume supplier and sold out through 2027 at 8x prior capacity. Mitsubishi Electric's April 2024 200G EML mass-production launch added a second source but at low volume. Coherent's qualifying 200G EML platform and Broadcom's Breinigsville fab (projected 50M 2026 units) are adding meaningful capacity only in 2027+. The structural asymmetry of Chinese merchant dominance at module level against a Western chokepoint at EML + DSP level creates a bifurcated pricing regime that favors the laser chip layer for at least 2-3 more speed generations. This is the structural foundation of the Lumentum monopoly thesis and the reason IQE commands acquisition interest disproportionate to standalone financials.

**Market-share shifts 2022-2026:**
- Transceiver modules: Innolight from ~25% 400G share (2022) to ~40% 800G (2025) to projected 50-60% 1.6T (2026). Chinese top-10 share rose from ~45% (2022) to 70%+ (2026). Finisar/Coherent lost share as capacity couldn't ramp fast enough for 800G demand.
- EML lasers: Lumentum's share rose from ~40% (2022) to 50-60% (2026) at 200G (sole volume supplier). Coherent ramping 6-inch but still buying EMLs from Lumentum (the tell). Mitsubishi and Sumitomo hold ~20-25% combined at 100G but trail 200G by 12-18 months.
- DSP: Marvell gained from ~50% to 80%+ at 800G, Broadcom holding ~15% merchant DSP (vertically integrated into Bailly CPO). Chinese DSP localization 0%.
- OCS: Lumentum ~100% merchant share (excluding Google's internal Apollo OCS): first-mover monopoly.
- Optical EMS: Fabrinet ~30% of optical transceiver assembly globally, rising as Celestica exits and Sanmina loses NVDA share.

**Five-front competitive war in 2026:**

- *Module makers vs. CPO displacement.* Innolight, Eoptolink, Coherent, Cloud Light, AAOI face the CPO threat: if hyperscalers deploy Broadcom Bailly / NVIDIA Quantum-X at scale, the TAM for bleeding-edge pluggable transceivers erodes by 2027-2028. Counter-move: Innolight and Cloud Light are designing hybrid pluggable-CPO architectures; Coherent is positioning SiC + InP as TSMC-independent CPO alternative.
- *EML suppliers vs. TFLN / MZ modulator substitution.* HyperLight (UMC foundry, March 2026), Lightium, and AIM Photonics position TFLN as the bandwidth leader at 400G/lane and 800G/lane (145 GHz demonstrated). SiPh Mach-Zehnder modulators remain cost-efficient for integrated CPO. If TFLN scales to volume via UMC's 8-inch foundry platform, Lumentum's EML lead resets at the 3.2T/6.4T transition.
- *Marvell vs. Broadcom at DSP.* Marvell gained 800G DSP share via earlier 5nm ramp; Broadcom's Tomahawk 6 co-designed with Bailly CPO creates a vertically integrated alternative. LPO (linear pluggable optics) threatens both by eliminating DSP for short-reach; Broadcom already achieves 35% power saving with LPO. If >33% of 800G goes LPO by 2026-2027, DSP TAM compresses before CPO replaces it.
- *TSMC COUPE vs. GlobalFoundries/AMF vs. Tower.* SiPh foundry war is the CPO manufacturing battleground. TSMC COUPE has NVDA, AMD, Broadcom early design wins but capacity-constrained. GF/AMF acquisition (Nov 2025) gives full SiPh stack ownership. Tower's $650M capacity tripling pursues the "best-of-breed specialty foundry" niche. The winner captures the CPO advanced packaging revenue pool ($95M 2025 → $1.05B 2034). The decisive 2026 tell: Broadcom, the most CPO-experienced vendor (50k+ Bailly shipped), is abandoning its own SPIL fan-out (FOWLP, capped ~100G/lane by through-mold-via parasitics) and moving its future roadmap to COUPE, forced to "start fresh" on grating coupling + micro-ring modulators versus its incumbent edge-coupling + Mach-Zehnder design. COUPE's bumpless SoIC hybrid bond delivers >23× the bandwidth density of a bumped optical engine at iso-power, and TSMC will not package third-party SiPho wafers, so a COUPE win locks the customer into TSMC-fabbed PICs, concentrating CPO value at TSMC rather than dispersing it across the SiPh foundries that historically led the field.
- *US vs. China supply chain bifurcation.* 75% of module fabrication in China, 70% of indium from Chinese zinc smelters, 98% gallium from China. China InP export controls imposed Feb 2025. US side: 145% tariffs on Chinese-origin transceivers (circumvented via Thailand/Vietnam final assembly). NVIDIA's Greensboro, NC InP fab funding (Lumentum) + dual-supplier $2B investments are explicit supply-chain resilience bets. Reciprocal vulnerability: Chinese modules can't run without Western EMLs and DSPs; Western systems can't scale without Chinese indium and module capacity.

**Hyperscaler deployment matrix (deployment columns at April 2026; capex column refreshed to mid-2026 calendar-2026 guidance, Oracle and below still April estimates):**

| Hyperscaler | 2026 capex | 800G state | 1.6T state | CPO posture | Optical strategy |
|---|---|---|---|---|---|
| **Microsoft Azure** | ~$175-190B | Volume — primary AAOI customer (44% of AAOI 2024); Innolight + Cloud Light dual-source | Ramping H2 2026 — $200M AAOI 1.6T order; Cloud Light qualified | Evaluating Bailly + Quantum-X | Ethernet-heavy; NVDA + AMD ASIC dual-track; Maia internal silicon |
| **AWS** | ~$200-220B | Trainium/Inferentia internal + NVDA H100/B200 mixed; Innolight + Eoptolink primary | Q3 2026 commercial deployment | Evaluating internal CPO via Annapurna | Ethernet (EFA); aggressive cost optimization → Chinese module preference |
| **Meta** | ~$125-145B | Volume — Innolight ~50%; LPO leadership (35% power saving) | Pilot H2 2026; volume 2027 | Evaluating Bailly | LPO emphasis; MTIA internal silicon; Llama training scale |
| **Google** | ~$180-205B | Apollo OCS internal (years deployed); 800G external pluggables ramping | TPU Ironwood + 1.6T external 2026 | Internal CPO via TPU integration; OCS+CPO hybrid | OCS-first architecture; Marvell-Lumentum R300 partner; Broadcom co-designed Ironwood |
| **Oracle Cloud** | ~$30-35B | RDMA-heavy; NVDA H100/B200; Innolight primary | H2 2026 alongside GB300 | Following NVIDIA reference design | Stargate JV ($500B partnership with OpenAI announced Jan 2025) |
| **CoreWeave / Crusoe / Nebius** | ~$15-20B combined | NVDA reference architecture; Cloud Light + Innolight dual-source | 2026-2027 GB300 platform | NVIDIA-led CPO adoption | Pure-NVDA stack; no internal silicon |
| **Tencent / Alibaba / Baidu / ByteDance** | ~$50B combined | Chinese domestic merchant modules (Innolight, Eoptolink, Accelink) | 2026 ramp domestic + Western EML | Domestic CPO efforts (HiSilicon, Suzhou Lasertec) | Chinese-localization mandate; Western EML dependency at top speed |

Hyperscaler optical procurement converges on three patterns: (a) **dual-source merchant modules** to avoid single-vendor concentration (Innolight + Cloud Light + Eoptolink mix); (b) **vertical integration trials** (Google Apollo OCS, Meta MTIA, AWS Annapurna CPO, Microsoft Maia ASIC); (c) **NVIDIA reference architecture adoption** by emerging AI clouds (CoreWeave / Crusoe / Nebius / Lambda) without internal silicon teams. Implications: Cloud Light's bleeding-edge volume capture depends on Microsoft + Meta adoption (both willing to dual-source); Innolight's flat 50%+ share depends on hyperscaler tolerance for Chinese vendors at top speed (constrained by tariff + InP export risk). The big four's combined 2026 capex roughly doubled between the April estimates in this table and the mid-year guidance (~$700-745B, with Microsoft attributing ~$25B of its budget to higher component pricing), so part of the increase is memory and component inflation rather than incremental optical ports, which is why we track optics through supplier prints (Coherent DC&C +79%, Lumentum FQ1'27 $1.26B) rather than through capex pass-through ratios.

## Product level analysis

### Lumentum (LITE) — pure-play laser chip + Cloud Light + OCS

Vertically positioned at the deepest-moat layer of the stack (laser chips) with expanding coverage into modules and systems.

| Product | Function | 2026 Position |
|---|---|---|
| **200G EML lasers** | Electro-absorption modulated laser on InP; single die DFB+EA via butt-joint regrowth; 8 lanes = 1.6T module | Sole volume supplier; 50-60% share; sold out through 2027; 8x capacity from FY23; 400G differential EML demo'd at OFC 2026 |
| **CW / SHP (800mW) lasers** | Continuous-wave external laser source for SiPh PICs + CPO modules | Named in NVIDIA Spectrum-X/Quantum-X specs; scales 1:1 with every SiPh shipment |
| **Narrow-linewidth tunable lasers (nano-ITLAs)** | Coherent telecom; >12.4 THz tuning range | Telecom diversification; stable |
| **1060nm VCSELs** | Co-packaged UCIe/PCIe optical links; >150°C operation | Emerging chip-to-chip optical TAM |
| **Cloud Light 1.6T transceivers** | Pluggable modules vertically integrating Lumentum's own 200G EMLs | Launched summer 2026; 70.5% GM on select products; >$1.3B FY27E revenue |
| **R300 / R64 MEMS OCS** | 300x300 / 64x64 port all-optical circuit switches; ms switching | Merchant near-monopoly; $400M+ backlog; Marvell co-demo OFC 2026; >$100M/quarter target by end-2026 |
| **Greensboro 6-inch InP fab** | $18M Qorvo facility acquisition April 2026; $5B revenue capacity | Production targeted mid-2028; NVIDIA-funded |

FY26 (to June) revenue $3.01B (+83%); FQ4'26 $1,006M was the first $1B quarter and FQ1'27 printed $1.26B at 53.2% non-GAAP GM, so the 40% operating-margin model from OFC arrived roughly a year early. On 2 November 2026 Marvell signed to buy Lumentum at a fixed 4.5 Marvell shares per Lumentum share (~$1,132 per share at signing, ~23.9% premium, ~$115B EV, $2.9B Lumentum break fee, originally guided to 1H CY28; [December S-4](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133358/tm2630233-1_s4.htm) now targets end-CY2027, conditional), and NVIDIA's $2B convertible preferred converts into Marvell preferred at close; from that date Lumentum equity trades as a spread on [[Theses/MRVL - Marvell Technology]] rather than on its own laser economics.

### Coherent (COHR) — vertically integrated photonics conglomerate

FY26 (to June) revenue $7.12B; Q1 FY27 (September quarter) $2.37B (+49.9% YoY) with Datacenter & Communications at $1.95B (+79% YoY, 82% of revenue), Q2 guide $2.55-2.75B and a first $3B quarter targeted by end-FY27; non-GAAP GM 40.6% against a target raised to 45% by end-2028; a ~$20B five-year PhotonLink LTA with one customer flows from early 2028; the cost is cash, with capex $776M (33% of sales), free cash flow ~−$868M and inventory +29% QoQ in the quarter. 6-inch InP production leader.

| Product | Function | 2026 Position |
|---|---|---|
| **6-inch InP platform** | 4x device density, ~50% cost reduction vs 3-inch; four fabs (Sherman TX, Järfälla Sweden, others) | Internal InP capacity doubled YoY by September 2026, a quarter ahead of plan; six-inch yields running above three-inch per management; 2+ year lead over Lumentum |
| **EML lasers (100G/200G)** | Internal for Coherent modules + external sales | Qualifying 200G; still buying 200G from Lumentum (telling gap at yield tails) |
| **Differential EML / DFB-MZ** | Alternative modulator architecture at 200G+ | Development path; reduces butt-joint regrowth dependency |
| **Transceivers (800G/1.6T)** | ~25% merchant share; volume leadership | Vertically integrated; lower GM than Cloud Light but scale advantage |
| **VCSELs (Apple Face ID)** | 3D sensing for consumer electronics | Major Apple contract (share from Lumentum); IQE-supplied epiwafers |
| **SiC substrates** | Power electronics, auto EV | Lower-growth segment; valuation drag 2023-2024 |
| **Laser systems (industrial)** | High-power industrial lasers; Rofin-Baasel divested to Bystronic | Divested 2025 to focus on datacom |

### Applied Optoelectronics (AAOI) — pluggable transceiver vendor

Sugar Land, TX; Thompson Lin CEO (founder); vertically integrated laser-to-module maker tracking ~$1.0B FY2026 revenue (Q3 2026 $269.9M with datacenter $155.6M and record CATV $110.9M; Q4 guide $385-420M at 29.5-31% non-GAAP GM).

| Product | Function | 2026 Position |
|---|---|---|
| **400G / 800G datacenter transceivers** | Pluggable modules for hyperscaler deployment | Q4 2025 datacenter revenue $74.9M (+69% YoY); 90K/month 800G capacity end-2025 |
| **1.6T datacenter transceivers** | Next-gen pluggable | $200M+ single-customer order announced March 2026; production ramp H2 2026 |
| **CATV / RF laser modules** | Cable infrastructure | Legacy segment; stable |
| **In-house DFB/EML laser chips** | Vertically integrated laser production | Not at 200G volume — relies on merchant Western EMLs for top speeds |
| **500K/month 800G+1.6T capacity target** | End-2026 production ramp | 5.5x expansion vs 90K/month end-2025 |
| **$4B Amazon 10-year agreement** | Multi-year volume commitment | Disputed — Culper/BMF short reports allege Amazon/Microsoft "walked away"; reaffirmed by Zacks/Yahoo analyst coverage |

Customer concentration: Microsoft ~44% (2024), top-10 = ~95% (99% in Q3 2026, with three customers at 41% / 28% / 23%). FY2025 revenue $455.7M → FY2026 ~$1.0B on the Q4 guide midpoint. Stock +237% YTD at April 2026 (peaked $233.67 on 13 May). Short interest elevated. Since April: a $550M ATM (November), a second Tier-1 hyperscaler agreement of ~$2.2B committed (~$1.5B 800G in 2027, ~$0.7B laser diodes in 2028-29 partly for CPO light sources) and management-acknowledged supply and construction delays on the capacity expansion.

### IQE (IQE.L) — compound semiconductor epitaxial wafer foundry

World's largest independent III-V epitaxy supplier; only scaled Western provider spanning GaAs + InP + GaN + GaSb across MBE + MOCVD + CBE.

| Product | Function | 2026 Position |
|---|---|---|
| **GaAs VCSEL epiwafers** | 3D sensing (Apple Face ID via Lumentum), automotive LiDAR, short-reach datacom | Extended Lumentum supply agreement Dec 2025 |
| **InP epiwafers (EML, CW, photodetector)** | Upstream substrate for every high-speed laser | 6-inch InP foundry platform launched; multiple Tier-1 AI/hyperscale design wins |
| **GaN RF/defense epiwafers** | Military radar, electronic warfare, satellite comms | H2 2025 beat driven by US defense program funding; UK CSconnected Defence & Security Cluster anchor |
| **GaN-on-Si (sovereign supply)** | Western defense supply chain for power amps | Under development with US/UK government funding |
| **GaN microLED epiwafers** | Porotech partnership for AR/VR displays + datacom microLEDs | 8-inch GaN-on-Si foundry with unnamed consumer multinational |
| **GaSb epiwafers** | IR detectors, thermal imaging | Defense-focused; small but strategic |

FY25 revenue ~£97M (upper end £90-100M guide); adj EBITDA ~£2M (2% margin); net debt ~£70M at FY25. The strategic review concluded on 27 April 2026 with all buyer discussions terminated and no Taiwan sale; in its place an £81M raise at 19.8p (58.4% discount) brought in MACOM (£45M for ~11.5%, two board seats, £15M zero-coupon CLNs, warrants) at ~34% dilution, the HSBC RCF was repaid, Tower signed a multi-year InP epiwafer agreement with minimum purchase commitments on 15 June, and FY26 is guided to >20% revenue growth; the stock sat near 28p in early December 2026.

### Chinese merchant transceiver leaders

| Company | 2025 Revenue / Share | Positioning |
|---|---|---|
| **Innolight Technology** | ~$5.3B revenue, +60% YoY; ~40% 800G share; 50-60% 1.6T projected | First to complete 1.6T testing with NVIDIA; 86% overseas revenue; structural Western-component dependency |
| **Eoptolink** | 33% net margin; 179% growth; #3 globally | Aggressive 1.6T ramp; Nvidia top-2 supplier |
| **Accelink (Wuhan Research Institute)** | 500K units/month 1.6T capacity | SOE-adjacent; strong government support; coherent and datacom breadth |
| **Hisense Broadband** | Top-10 globally | Domestic + export mix |
| **HG Genuine, Hilink, Source Photonics China** | Top-10 collectively | Combined Chinese share ~70% of global merchant module market |

All Chinese merchants depend on Western EMLs (Lumentum, Coherent, Broadcom, Mitsubishi) at 200G+ and Western DSPs (Marvell, Broadcom) at 800G+. Chinese 200G EML localization estimated at 0% (BOC International).

### Silicon photonics foundries

| Foundry | 2026 Position | Customer wins |
|---|---|---|
| **TSMC COUPE** | 300mm SiPh N65 PIC + N7 EIC; CoWoS integration H2 2026; 6.4T per package | AMD (Feb 2026 risk prod), NVIDIA (Quantum-X engines), Broadcom (next-gen roadmap) |
| **GlobalFoundries / AMF** | Largest pure-play SiPh foundry post Nov 2025 acquisition; Singapore + US + Europe | Marketing "China-free" photonics supply chain; $1B+ photonics rev target by 2030 |
| **Tower Semiconductor** | 2x SiPh capacity by end-2025, 3x by mid-2026; $650M investment; CPO foundry platform | OpenLight (InP-on-Si), diverse CPO startups |
| **AIM Photonics** | US consortium; government-backed; smaller scale | Defense-adjacent; TFLN process access |
| **STMicroelectronics** | Re-entering SiPh after ~5yr absence | Auto/industrial focus |
| **Intel Foundry** | Legacy 300mm SiPh; shifted focus to CPO integration | Internal Xeon networking; selective external |

### Optical DSP

| Vendor | 2026 Position |
|---|---|
| **Marvell** | 80%+ 800G merchant DSP share; 1.6T Ara/Aquila 3nm portfolio Q1 2026; 2nm coherent DSP roadmap; $3.25B Celestial AI acquisition for CPO |
| **Broadcom** | ~15% merchant DSP but vertically integrated into Bailly CPO + Tomahawk 6 switch ASIC; Davisson-TH6 102.4 Tbps |
| **Cisco/Acacia** | Coherent DSP + pluggable ZR specialist; $4.5B acquisition closed 2021 |
| **MaxLinear, MACOM, Inphi (Marvell)** | Niche DSP + driver roles; MACOM focuses on linear drivers for LPO |

### Fabrinet (FN) — optical EMS

$3.42B FY25 revenue → $4.64B FY26 actual (+36%, fiscal year to 26 June 2026; the April $5.39B estimate overshot by ~$750M); Q4 FY26 $1.316B (+45% YoY) and Q1 FY27 guided $1.375-1.425B; 2M sq ft facility expansion underway; Thailand concentration. FY26 ≥10% customers were Cisco 20%, NVDA 16%, Nokia 11% and Amazon 11% (NVDA was 28% of FY25), so the customer base broadened rather than concentrated through the ramp; Lumentum, Ciena and Coherent remain customers. Dominant in 1.6T module assembly for NVIDIA Blackwell/Rubin. Capacity capacity +50% post-expansion = +$2.4B annual revenue potential. Sold out through 2027.

### Optical circuit switches

| Vendor | Technology | 2026 Position |
|---|---|---|
| **Lumentum R300 / R64** | MEMS (microelectromechanical mirrors); ms switching | Merchant near-monopoly; $400M+ backlog; Marvell OFC 2026 co-demo |
| **Coherent** | Liquid crystal approach; second-scale switching | Trailing; slower switching disadvantageous for AI bursty traffic |
| **Google Apollo** | Internal MEMS OCS | Deployed across Google DCs for years; not sold externally |
| **Ciena / Nubis** | CPO-adjacent intra-DC switching | $270M acquisition Sept 2025; 6.4 Tbps modules |

OCS market revised $500M → ~$1.5B for 2026; $2.5B by 2029 (Cignal AI).

### TFLN (thin-film lithium niobate) modulator startups

| Company | 2026 Position |
|---|---|
| **HyperLight** | TFLN Chiplet platform; UMC/Wavetek foundry partnership March 2026; 400G-per-lane PICs; 145 GHz bandwidth |
| **Lightium** | TFLN startup with VC funding; less visible 2026 commercial progress |
| **Quantum Computing Inc** | TFLN fab for quantum photonic applications |
| **Lightwave Logic** | Electro-optic polymer modulator alternative; 100GHz+ |

TFLN market projected at 44.4% CAGR through 2032: early stage but threatens EML at 3.2T/6.4T.

### Optical test equipment — wafer-level capacity bottleneck

**Memory-side CPO is still paper (PhotonCap 23 Aug).** Ranking Samsung/SK Hynix/Micron optical readiness by PDKs and newsrooms inverts the patent-priority + hiring order. Four pick-and-shovel layers recur whichever memory maker wins: fibre-attach/alignment, wafer-level optical test (memory volumes dwarf switch CPO), the substrate light travels through (glass as candidate, not confirmed), optical EDA. Observables before treating as an investment map: CPO share of alignment orders and lead times; optical-probe orders and the memory-customer share; glass-pilot qualification; PDK tools used in tapeouts. Today's volume is switches and accelerators. Samsung Foundry PDK + 2027 thermocompression optical engines / 2029 turnkey CPO is competitor colour for TSMC COUPE, not a 2026 memory EPS line. Per [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]].

Photonic chips test fundamentally differently from electrical ICs: each device requires a wavelength sweep across 10-50 wavelengths, sub-micron grating-coupler alignment, simultaneous photonic + electrical measurement, and laser burn-in days per wafer for reliability qualification. Result: photonic test runs 5-10x slower per device than electrical probing. Hyperscaler-grade SiPh + CPO ramps explicitly bottleneck on test capacity, not wafer fab: TSMC, GlobalFoundries, and Tower have flagged photonic test as the throttle on COUPE and AMF expansion. Aehr Test management commentary (Q4 2025) corroborates: photonic burn-in customer adds 4x volume YoY but shipping is gated by FOX-XP delivery slots through 2027.

| Vendor | Listed (mkt cap) | Photonic product line | 2026 photonic position |
|---|---|---|---|
| **Aehr Test Systems (AEHR)** | Yes (~$0.7-0.9B; thin sell-side) | FOX-XP wafer-level burn-in for laser/PIC reliability qualification | Wafer burn-in exposure; stand-alone photonic revenue and end-customer concentration are not separately confirmed. Laser reliability screening and foundry optical probing have different buyers |
| **FormFactor (FORM)** | Yes (~$3-4B) | Cascade optical probe cards + photonic engineering probe systems | Photonic ~10-15% of probe-card revenue, growing 30-40% YoY; SiPh wafer-level alignment + photonic DC/RF concurrent probing |
| **Teradyne (TER)** | Yes (~$15-20B) | UltraFlex / J750 platforms with photonic instrument modules; Optical Test Cell (OTC) integrated handler | Photonic test ~$80-120M FY26E; gaining share at hyperscaler IDMs (NVDA, AMD captive lines); production-scale handler integration play |
| **MKS Instruments (MKSI)** | Yes (~$8-10B) | Newport-Spectra-Physics tunable lasers + Photon Control optical metrology + vacuum systems for InP MOCVD/MBE | Optical/photonic ~5-10% of revenue (high-margin, accelerating); upstream tool play for III-V epitaxy capacity adds (IQE, COHR, Win Semi, VPEC) |
| **Keysight Technologies (KEYS)** | Yes (~$25-30B) | N4391A optical modulation analyzer; M8000 BERT family; lightwave component analyzers; high-speed sampling oscilloscopes | Photonic ~10% of test sector revenue; design-side test for every coherent ZR/ZR+ + 800G/1.6T PHY validation; recurring service revenue |
| **Anritsu (TYO:6754)** | Yes | MP2110A BERT, MS9740B OSA, signal/spectrum analyzers | Asia-strong test footprint; 800G/1.6T BERT for component qualification; smaller than KEYS, cost-competitive |
| **Viavi Solutions (VIAV)** | Yes (~$1.5-2B) | OSA, OTDR, network test for transceiver manufacturing + field test | Spun from JDSU 2015; 30%+ datacom exposure; transceiver production-line test complement to design-side KEYS |
| **EXFO (private since 2022)** | No (taken private by Germain Lamonde) | Optical test for telecom + datacenter field deployment | Private — benchmark for telecom-side test market structure but not a public-market expression |
| **Captive (LITE, COHR in-house)** | LITE, COHR | Internal proprietary photonic production test cells | Vertically integrated; adds to merchant test demand only via expansion (not 3rd-party purchases) |

**Investment dynamics at the test stratum:**

1. **Aehr Test (AEHR) is the most concentrated pure-play photonic test bet.** Wafer-level burn-in is the most constrained step in the photonic test sequence (days per wafer vs minutes for electrical probing). Each FOX-XP system supports ~$200-500M of laser-chip qualification volume over its lifetime, and current order book extends through 2027. Revenue ramp scenario: 30%+ photonic burn-in penetration of CPO line by 2028 implies $200-300M revenue (vs ~$50-80M FY26E photonic), a 4-5x revenue scenario at sub-$1B current cap. Risk: AEHR's customer concentration mirrors TSMC COUPE concentration risk; if CPO yields disappoint or schedules slip, AEHR's photonic ramp slips proportionally. Limited sell-side coverage (<6 active analysts) keeps the thesis structurally non-consensus.

2. **FormFactor (FORM) and Teradyne (TER) are diversified photonic test exposure.** Both have advanced-node electrical test as the dominant business line, with photonic test as an attached growth vector (~10-15% of probe-card / handler revenue). FORM's optical probe-card business attaches to GF-AMF and TSMC COUPE wafer flow; TER's OTC handlers integrate at hyperscaler IDMs. Beta exposure to photonic supercycle without binary ramp risk, but lower upside per dollar invested vs AEHR.

3. **Keysight (KEYS) and Anritsu are design-side test equipment.** Every PHY design house and validation lab needs high-speed BERT, optical signal analyzer, and component analyzer for 800G/1.6T validation. Lower revenue concentration to photonics (KEYS ~10% of sector revenue) but high margin and recurring service revenue. KEYS particularly benefits from coherent ZR/ZR+ design proliferation across telecom equipment vendors (heuristic #11: telecom optical re-investment cycle).

4. **MKS Instruments (MKSI) is the upstream tool play.** InP epitaxy and metrology demand scales with III-V wafer fab capex, indirectly tracking IQE / Coherent / Win Semi / VPEC capacity adds. Lower beta than AEHR but linked to total III-V fab investment cycle. Also exposed to lithography metrology for SiPh and standard semiconductor process control.

5. **The test-bottleneck thesis is structurally non-consensus.** Sell-side coverage for AEHR is thin; the photonic test category is not standardly broken out in industry forecasts (LightCounting and Yole estimate photonic device TAM at $90B+ by 2030 but do not separately size test infrastructure); and most institutional photonic exposure flows to LITE / COHR / FN without recognizing the upstream test capacity bottleneck. AEHR's <$1B market cap with $200-300M revenue trajectory through 2028 (assuming 30% photonic burn-in penetration) creates asymmetric exposure to the same physics-gated supercycle as LITE, a "second-derivative" photonics trade with much lower entry valuation.

## Acquisitions and new entrants

On 3 December [ST agreed to acquire PICadvanced](https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-to-expand-silicon-photonics-design-and-development-capabilities-with-the-acquisition-of-picadvanced-2026-c3429.html), adding optical and electronic chip design, validation and packaging development to a foundry offering that can serve pluggable, near-package or co-packaged optics; closing remained subject to conditions. Together with [NVIDIA’s Lambda deployment](https://blogs.nvidia.com/blog/gtc-washington-dc-gilad-shainer/), where more than 10,000 Blackwell Ultra GPUs span both pluggable and co-packaged networks, this gives us an operating comparison and a competing integration model, not 10,000 all-CPO GPUs or a new Marvell customer.

**NVIDIA's dual $2B photonics investment (March 2026)** is the defining capital event of the cycle: explicit supply-chain resilience bet on the InP laser chokepoint. $2B convertible preferred to Lumentum (tied to Greensboro 6-inch fab development) + $2B to Coherent. Structured as capacity lock-out + multi-year purchase commitments. Mirrors NVIDIA's earlier SK Hynix / Samsung / Micron HBM allocation playbook. For context: NVIDIA's own market cap ~$3.5T could comfortably fund outright acquisition of either, but dual-investment preserves merchant supply-chain optionality while de-risking.

**GlobalFoundries acquisition of Advanced Micro Foundry (AMF), November 2025** positioned GF as the world's largest dedicated SiPh foundry. Strategic logic: create a "China-free" SiPh supply chain ahead of expected Commerce Department export restrictions on Chinese silicon photonics (Moolenaar/Krishnamoorthi Congressional push).

**Other major M&A 2022-2026:**

| Transaction | Value | Closed | Strategic Purpose |
|---|---|---|---|
| **II-VI - Coherent Inc** | $7B | Jul 2022 | Vertical integration across materials/lasers/modules; re-branded as Coherent Corp |
| **Lumentum - Cloud Light** | $750M | Oct 2023 | Pluggable transceiver vertical integration |
| **Cisco - Acacia Communications** | $4.5B | Mar 2021 | Coherent DSP + pluggable ZR technology |
| **Marvell - Celestial AI** | $3.25B | 2025 | CPO Photonic Fabric; OMIB 16 Tbps modules |
| **GlobalFoundries - AMF** | undisclosed | Nov 2025 | SiPh foundry scale; "China-free" supply chain |
| **Ciena - Nubis Communications** | $270M | Sep 2025 | Intra-DC CPO angle; 6.4 Tbps modules |
| **Lumentum - NeoPhotonics** | ~$900M | 2022 | Coherent + 100G+ laser capacity |
| **Panasonic - Blue Yonder** (adjacent) | $7.1B | 2021 | Supply-chain-adjacent optical enablement |
| **Lumentum - Qorvo Greensboro facility** | $18M | Apr 2026 | Future 6-inch InP site; $5B revenue capacity |
| **Coherent - Rofin-Baasel divestiture** | undisclosed | 2025 | Portfolio rationalization; focus on datacom |

**Emerging / new entrant disruption strategies (2023-2026):**

- **HyperLight + UMC + Wavetek (TFLN)**: March 12, 2026 foundry partnership for 6-inch and 8-inch TFLN chiplet volume production. Targets 400G-per-lane and beyond where EML physics becomes constrained.
- **Ayar Labs (optical I/O)**: Secured $155M Series D funding 2024; Intel and NVIDIA investors; TeraPHY optical I/O chiplets for XPU-to-XPU intra-package optics.
- **Lightmatter**: $850M Series D at $4.4B valuation; Passage photonic interconnect for 3D-stacked compute; targeting 2027 commercial CPO for hyperscaler AI clusters.
- **OpenLight** (Synopsys spin-out; HPE, Juniper backing): InP-on-silicon integration via Tower Semiconductor foundry; reduces external laser packaging dependence.
- **Lightwave Logic**: Electro-optic polymer modulators, 100GHz+; longer-term threat to EML and TFLN if standard fab integration succeeds.
- **Celestial AI** (acquired by Marvell $3.25B): Photonic Fabric with OMIB delivering 16 Tbps, 25x bandwidth vs conventional CPO. Example of successful startup exit to integrated player.
- **Digital twins for optical networks, AI-driven characterization test bottleneck startups**: Aehr Test (FOX-XP wafer-level burn-in for SiPh dies); testing is the systemic bottleneck throttling the entire sector's ramp.
- **Chinese SiPh push**: Moolenaar-Krishnamoorthi Congressional letter (2025) specifically targeted Chinese SiPh as "next front": regulatory headwind against Chinese photonic foundry scale.

**Key incumbent conclusion**: acquisition intensity reflects a recognition that single-point-of-value bets (only EML, only DSP, only module assembly) are structurally exposed to architecture shifts (CPO, TFLN, LPO). Vertical integration (Coherent II-VI + Coherent Inc; Lumentum Cloud Light + Qorvo Greensboro; Marvell Celestial AI) and dual-sourcing (NVIDIA both Lumentum and Coherent) are the twin hedging patterns. AAOI and IQE represent the "unconsolidated middle" where M&A outcomes dominate standalone narrative.
**2026-11-01: Marvell–Lumentum (reported, unconfirmed).** Marvell is reported in advanced talks to buy Lumentum in an all-stock deal at a modest premium, announcement expected ~3–5 Nov [2 sources for talks; terms 1×: GuruFocus] ([[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]). Counterpoint (Gareth Owen) frames it as defensive: CPO/NPO moves optics onto the XPU/switch package and erodes per-link DSP demand, while InP laser fab capacity — mostly held by Lumentum and Coherent, years to build — survives the transition. It extends the Celestial AI ($5.5B) photonics push and would make Marvell one of the few suppliers spanning electrical and optical AI networking. Second-order: Coherent becomes the last independent high-volume InP house; module makers buying Marvell DSPs face a supplier-competitor (DSP sockets to Broadcom/Credo); Nvidia's external CW-laser sourcing concentrates [est.]. Consistent with the key incumbent conclusion above: single-point-of-value bets are being consolidated.

**2026-11-02: industry-side counterview.** Cignal AI (Andrew Schmitt, Scott Wilkinson; no deal information) rejects the InP-capacity rationale: Marvell buys only tunable coherent lasers for ZR today, and Lumentum's ~4× InP expansion is sized for merchant sale. Their read is margin-dollar vertical integration in datacom transceivers. Optics plus PAM4 DSP are "almost all" module value, and component GM has roughly doubled from ~25% to ~50% after a decade of consolidation that left two major Western laser suppliers (Coherent, Lumentum) [1×: Cignal AI]. The cost is channel conflict: at least one module maker is exiting 400G coherent rather than compete with Marvell's in-house modules, and a Marvell-owned Lumentum would supply lasers to the same module makers it competes with, leaving Coherent as the only large neutral Western InP house. Broadcom and Credo (possibly Nvidia) are the alternative PAM4 sources. Cignal expects a possible bidding war with Nvidia as the logical rival integrator, and adds two frames for value capture in this cycle: the "IEEE lottery" (~2 vendors ship 80–90% of a new standard's volume) and volume capacity beating first-to-market (Eoptolink late at 800G, now ~#2) ([[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]).

**2026-11-05: practitioner bear view.** Irrational Analysis (3 Nov; long LITE and SMTC, short MRVL) calls the deal value-destructive and makes three sector-level claims. First, because Cloudlight is not spun out, module makers will move their DSP business to Broadcom, Credo, Semtech and MACOM. IA does not claim they will move laser purchases, which is what decides Lumentum's arms-dealer toll. Second, OCS reconfiguration forces a full link retrain, so mirror switching speed (MEMS ms vs liquid-crystal s) matters less than the vault's OCS heuristic assumes, unless DSP firmware co-designed with the OCS control plane shortens retraining. Third, Chinese suppliers may crack a 300+ mW UHP laser within 12–18 months (YJ Semi already has one at small scale, with Nvidia taking the supply), which would hit Lumentum's 80–90%-GM tier [1×: IA] ([[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]). The tape priced the deal on the day at MRVL −12.7% and LITE −18.6%, leaving a ~12.7% gross spread at the 4.5x ratio [est.]. Semi Doped adds that Nvidia's $2B Lumentum stake converts to Marvell stock at close ([[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]).

## Macro shifts

**1. The copper-to-optics transition is physically mandatory, not demand-elastic.** Electrical signaling over copper traces hits reach/bandwidth limits at ~100-200 Gbps per lane over distances >~1m. AI clusters beyond 8-GPU pods require optical interconnects by physics, not preference. NVIDIA estimates a million-GPU datacenter with pluggable optics would consume 180 MW just for networking, forcing CPO adoption. McKinsey / Cignal AI / LightCounting triangulate that all AI datacenter interconnects become optical within 5 years. Implication: optical demand is growth-inelastic to individual AI capex pullbacks; the only real bear case is a full AI capex crash that reduces raw cluster build-out, not a relative compute/optical rebalancing.

**2. $18B → $90B optical interconnect TAM expansion (2025-2030).** 5x market expansion driven by AI-specific workloads. LightCounting March 2026 forecast: $100B market for AI cluster optics by 2030. 2026-specific: $26B Ethernet AI optics (+60% YoY); 63M 800G+ units (2.6x YoY); 22M 1.6T units (first year of 1.6T commercialization with upward revision pressure per Goldman). SiPh foundry market $2.86B (2025) → $10.36B (2030) → $28.75B (2034) at ~29% CAGR.

**3. CPO inflection year 2026: capacity-constrained, not demand-constrained.** NVIDIA Spectrum-X/Quantum-X deployments begin H2 2026. TSMC COUPE entered risk production with AMD February 2026, targeting 6.4T per package volume H2 2026. Broadcom Bailly 50,000+ switches already shipped (first commercial CPO). But heterogeneous integration yields remain <70% (vs 80-85% needed for commercial viability). Advanced optical chip production projected +80% YoY 2026 but still 5-15% short of demand. The 2026 bull case is capacity-gated ramp; the bear case is a high-profile CPO field failure chilling adoption for 12-18 months and reverting demand to pluggable + OCS architectures. By December 2026 neither has resolved cleanly: Nvidia Spectrum-6 CPO shipped on COUPE from August, SPIL has assembled Nvidia CPO optical engines in low volume since Q3 2026 with a 15x step targeted by 2027, and ASE sizes CPO at ~$500M of 2027 revenue, yet no field-failure dataset larger than the 15-switch Meta/Broadcom study has been published, ASE says a multi-vendor test ecosystem is still missing, and late-November trade chatter turned sceptical on CPO timing while warming to near-packaged optics.

**3a. Scale-out is a pipe-cleaner; scale-up is the prize** (per [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]). The headline products, Nvidia's *scale-out* Quantum-X / Spectrum-X co-packaged switches, deliver thin economics: switching a GB300 NVL72 cluster to CPO cuts networking power 23% but total-cluster power only 2% (4% at two layers) and total-cluster cost only 3-7%, because networking is just ~9% of cluster power and ~15-18% of cluster cost. The co-packaged 60% GM markup can even make CPO more expensive to the buyer than transceivers ($80-90k vs ~$72k on Nvidia's X800-Q3450). Nvidia's 2025-26 launch (~10-15k units) is therefore a low-volume supply-chain practice run: "not if and why, but when and how." The real investable inflection is *scale-up* CPO: copper NVLink is hitting a ~2-meter reach wall and a SerDes-doubling grind that caps scale-up world size to 1-2 racks; CPO removes the reach constraint and offers four independent bandwidth-scaling vectors (fiber count × baud × modulation order × WDM) versus copper's single SerDes lever. Scale-up bandwidth per GPU is ~9× scale-out, so scale-up CPO TAM already dwarfs scale-out and lands later-decade, first quantified by Marvell/Celestial's $1B-run-rate-by-CY2028 ramp into AWS Trainium 4. Reliability evidence remains thin: the Meta/Broadcom Bailly ECOC 2025 study (cited everywhere as proof) covers just 15 switches over ~11 months; the "15M hours" headline is 400G port-device-hours ≈ 325 wall-clock days, showing CPO MTBF 2.6M device-hours vs 0.5-1M for 400G pluggables and zero uncorrectable codewords to 4M port-device-hours, but the author explicitly calls for far larger field testing before billions are committed, and Google (Broadcom's largest ASIC customer) refuses CPO on reliability grounds. Interoperability is "wild west": no IEEE/OIF/MSA equivalent yet, with vendors pushing system-level lock-in.

**4. Linear pluggable optics (LPO) as transitional architecture.** LPO eliminates the DSP, cutting power 30-50% and latency to <15 ns. Broadcom reports ~35% power savings with its LPO implementation. >33% of intra-datacenter 800G deployments forecast to adopt LPO or LPO/DSP hybrid by 2026-2027. Already shipping in NVIDIA Spectrum-X and Meta AI networks. Implication: DSP revenue (Marvell + Broadcom) faces compression before CPO matures; LPO benefits linear driver specialists (MACOM) and component-side players (Lumentum 200G EMLs work in both DSP and LPO modules).

**5. Geopolitical supply-chain bifurcation accelerates.** Mutual weaponization: (a) US 145%+ tariffs on Chinese-origin transceivers (circumvented via Thailand/Vietnam final assembly); (b) Chinese export controls on gallium (Aug 2023, 98% primary Ga), indium (Feb 2025, 59% primary In), and InP (Feb 2025). Reciprocal dependency: Chinese modules depend on Western EMLs (100% at 200G) and DSPs (100% at 800G+). NVIDIA Greensboro fab mandate for Lumentum, Coherent's US/EU fab footprint, GlobalFoundries "China-free" marketing, Moolenaar/Krishnamoorthi Congressional letter all point to deliberate supply-chain resilience bets. Western InP capacity expansion: Lumentum Greensboro $5B revenue capacity (mid-2028); Coherent 6-inch InP doubling (completed by September 2026, a quarter early, with a further doubling by end-2027); Eindhoven 6-inch InP (EU Chips Act, €150M, 2028); IntelliEPI CHIPS-funded MBE expansion.

**Materials concentration detail** (the deeper supply chain layer below epitaxy):

| Material | Use | China share of primary supply | Key non-China sources | Spot-price trajectory 2024-2026 |
|---|---|---|---|---|
| **Indium (In)** | InP substrate (1g/InP wafer); ITO displays | ~59% primary; Chinese zinc smelter byproduct | Korea (~13%), Japan (~12%), Canada (Teck), Peru | $400 → $700/kg (+75%); Feb 2025 export controls compounded scarcity |
| **Gallium (Ga)** | GaAs/GaN substrate; LEDs | 98% primary | Russia, Germany (Recovery), Hungary | $300 → $1,200/kg (+300%); Aug 2023 controls drove 4x spike |
| **Germanium (Ge)** | Optical fiber dopant; IR optics; III-V epitaxy | ~60% primary | Russia, US (Teck Trail), Belgium | $1,500 → $4,000/kg (+167%) |
| **Phosphorus (P, high-purity 6N+)** | InP precursor | ~70% China | Morocco, US, Russia (lower purity) | Stable but specialty grades constrained |
| **Lithium niobate (LiNbO3 wafers)** | TFLN modulators | ~50% China + Russia | Crystal Technology (US), Yamaju Ceramics (Japan) | Shortage emerging as TFLN scales |
| **Rare earths (Yb, Er, Nd doping)** | EDFA fiber amplifiers; doped fiber | ~70-90% China primary | Lynas (Australia), MP Materials (US), Vital Metals | Erbium $80 → $150/kg in 2024-25 |

**InP wafer pricing dynamics:** 4-inch InP wafer ~$1,500-2,000; 6-inch ~$3,000-4,000 (cost scales with crystal-pulling complexity, not area). 6-inch yields 4x devices per wafer at ~50% cost reduction per device, which explains why Coherent's 6-inch lead is structurally meaningful. IQE, Win Semiconductors, and LandMark Optoelectronics are the only scaled non-Chinese pure-play epi houses. China's Suzhou Lasertec and Shenzhen Han's Photonics are 2-3 years behind 6-inch InP.

**Indium criticality math:** Each 1.6T module uses ~1 gram InP across 8 EMLs + ~0.5g for CW lasers + InP photodetectors. 22M 1.6T units (2026) ≈ 33 metric tons InP demand. Global primary indium production ~900 tons/year; datacom optics already consumes 3-4% and rising 30% YoY. Spot indium prices doubled 2024-2025 reflecting this sectoral shift.

**6. S&P 500 inclusion / passive flow structural tailwind.** Lumentum joined S&P 500 in 2026 (a floor that lapses at the Marvell close, when Lumentum shares convert into Marvell stock); with $7T+ benchmarked to the index, passive buying creates a structural valuation floor through price-insensitive institutional buying. Coherent is S&P 500 constituent. Fabrinet moved from IWM to S&P 400; AAOI remains small-cap. The S&P 500 inclusion mechanic creates a 2-3 day demand shock equivalent to ~1-2% of outstanding shares at inclusion and persistent rebalancing demand.

**7. Test and characterization as systemic bottleneck.** SiPh and CPO manufacturing is throttled less by wafer fabrication capacity than by test throughput: photonic chip testing requires full wavelength sweeps and repeated alignment, ~10x slower than electrical probing. Aehr Test's FOX-XP wafer-level burn-in is the first volume solution. MKS Instruments and FormFactor also position for optical characterization. Implication: the "picks and shovels" trade within the photonics supercycle includes optical test equipment makers that solve the ramp bottleneck.

**8. Defense / sovereign supply chain premium on Western III-V.** GaN RF for military radar, electronic warfare, satellite communications requires domestic sourcing by regulation. UK CSconnected cluster (2,800+ jobs, £160M Investment Zone, Wales Defence & Security Cluster launched March 2026) anchors IQE in a government-backed ecosystem. US CHIPS Act $10.3M to IntelliEPI for III-V expansion. EU Chips Act €150M to Eindhoven 6-inch InP fab. This creates acquisition value for Western III-V assets disproportionate to their standalone commercial financials; the IQE offer period dynamic reflects this premium.

**9. Power / thermal as the new scaling axis.** Per-rack compute power exceeds 100 kW for GB200 NVL72 and beyond. Pluggable transceivers consume ~30W/port at 1.6T; CPO ~9W/port. Power per bit is the gating constraint at million-GPU scale. CPO + OCS + LPO together could reduce networking power per bit by 70-80% vs. traditional DSP-based pluggable architectures, unlocking 2-3x more compute for the same data center power envelope. This is the non-cyclical demand driver behind the optical supercycle.

## Investor heuristics

For our Marvell holding, the more informative disclosure would pair a named customer’s architecture and port count with delivered revenue, along with who bears laser replacement and yield risk. If scale-up sales grow through near-package modules that customers can replace independently, the optical opportunity is real but the assumed package-level switching cost and associated margin need to come down.

**Current consensus framing.** Investors broadly treat optical networking as "pick the NVIDIA beneficiary list": Lumentum, Coherent, Fabrinet, Arista (networking adjacent), Marvell, Broadcom. The sell-side narrative centers on hyperscaler capex pass-through: every incremental $100B of AI infrastructure spending flows ~10-15% to optical interconnect revenue. Valuations re-rated sharply into April 2026 (Lumentum +1,098% trailing 12 months, Coherent +328%, AAOI +237% YTD), then de-rated: Damnang's September screen had the optical group −42% from peak on average while August reporters still grew >20% YoY. Forward P/E multiples compressed from peak to 20-50x range as earnings caught up to price. The consensus bull case: continued hyperscaler capex growth + CPO inflection = multi-year earnings compounding. The consensus bear case: AI capex pullback + Chinese component catch-up + CPO architectural disruption to pluggable TAM.

**Valuation dispersion within the sector is extreme, reflecting investor disagreement on which layer captures durable value (estimates at April 2026; see the update beneath the table):**

| Company | Est. Mkt Cap | Est. EV/Rev FY26E | Rev Growth FY26E | Pricing Narrative |
|---|---|---|---|---|
| **LITE** (Lumentum) | ~$55-62B | ~19-22x | +79-85% (reported) | Physics-gated EML monopoly; S&P 500 inclusion; Greensboro 6-inch InP optionality |
| **COHR** (Coherent) | ~$40-50B | ~8.2x | +17-25% | 6-inch InP lead; vertical integration; Anderson turnaround |
| **AAOI** (Applied Optoelectronics) | ~$4-5B | ~5-7x | +120% ($455M→$1B) | Hyperscaler concentration bet; short-interest elevated; 1.6T order catalysts |
| **FN** (Fabrinet) | ~$20-25B | ~4-5x | +33% ($3.4B→$5.4B) | Optical EMS monopoly; 2M sq ft expansion; sold out through 2027 |
| **IQE** (IQE.L) | ~£525M (~$660M) | ~6.1x | Revenue recovering | Takeover special situation; Taiwan sale pending; EV/Rev at peer parity |
| **MRVL** (Marvell) | ~$75-90B | ~6-8x | +12-20% | Optical DSP + Celestial AI + custom silicon |
| **AVGO** (Broadcom) | ~$1.3T+ | embedded | high teens | Bailly CPO + Tomahawk 6 + DSP; horizontal play |
| **Innolight** (China-listed) | ~$30-40B | ~5-7x | +50-60% | Merchant module #1; Western component dependence |

Two marks have since moved the table's meaning more than any multiple: Lumentum now trades off a fixed 4.5x Marvell exchange ratio (deal ~$115B EV, ~22x annualised FQ1'27 revenue per NAND Research), and IQE's takeover premium is gone (~28p, ~£371M market cap post the 19.8p raise). Coherent was ~$35.7B (~8.1x EV/Revenue on FY26 $7.12B) at mid-August.

**What's priced in (April 2026):**
- Lumentum: physics-gated EML monopoly recognized; $2B quarterly run-rate by late 2027 embedded; modest Greensboro execution risk priced.
- Coherent: 6-inch InP lead recognized; Anderson margin expansion partially priced; vertical integration narrative complete.
- AAOI: $1B FY26 revenue fully in; hyperscaler concentration risk + short thesis partially discounted.
- Fabrinet: optical EMS monopoly recognized; expansion capacity priced; execution on 2M sq ft is the swing factor.
- IQE: ~45-60p takeover outcome priced; residual downside to 4.7p if offer period lapses.
- Outcomes by December 2026: Lumentum's run-rate path is ahead (FQ1'27 $1.26B) but the equity is now a deal spread on MRVL; Coherent added a ~$20B LTA but burned ~$868M FCF in one quarter; AAOI lands near $1.0B FY26 at a sub-30% gross margin; Fabrinet printed $4.64B against the $5.39B priced in; IQE's offer period lapsed without a bid (review closed 27 April) and the stock went to the 19.8p raise price before recovering to ~28p.

**Where consensus is likely wrong (non-consensus framings):**

1. **The "arms dealer" asymmetry: Lumentum wins regardless of which module vendor captures downstream share.** Investor debate centers on "Innolight vs Cloud Light vs Coherent" for module share, but at 200G+ only Lumentum (sole volume) + Coherent (qualifying) + Broadcom (internal) + Mitsubishi (low vol) can supply the EML. Every merchant module shipped pays a toll to 2-3 Western laser makers. The component-level structural premium to module-level scale is inverted from typical SaaS/software framing where scale is the moat. Research: [[Research/2026-04-15 - LITE COHR - Lumentum vs Coherent Analysis]] Module-level gross margin 70.5% on Cloud Light 1.6T vs industry 30-40% quantifies this asymmetry.

2. **Silicon photonics foundry buildout is paradoxically bullish for InP laser demand.** Consensus reads GF/AMF acquisition, Tower 3x expansion, TSMC COUPE, STMicro re-entry as threats to InP. Physics: silicon has indirect bandgap and cannot generate laser light. Every SiPh transceiver and CPO module requires external InP or GaAs laser sources. SiPh penetration rising from 24% (2022) to 44% (2028) of transceivers = 1.8x InP laser demand growth from this vector alone, on top of volume growth. LightCounting: laser + PIC revenue $2.4B (2023) → $5.9B (2029). EML market specifically $1.3B (2023) → $3.0B (2027) concurrent with SiPh $0.8B → $4.6B: complementary, not substitutive. This is explicitly not priced in Lumentum's current multiple.

3. **Chinese module dominance masks a critical Western chokepoint: the asymmetry compounds each speed generation because failure rate scales with the 4th power of bandwidth.** Innolight + Eoptolink 60% of NVDA GB200 volume looks existentially threatening to Western module makers, but at the component level Chinese InP laser localization is ~3% at 25G+ and 0% at 200G. Every 800G module paid ~$40-80 to Lumentum for its 8 EMLs; every 1.6T module pays $80-160. ASP doubles with speed while manufacturing cost rises only ~15%, creating 16x harder yield problem that physics-gates the competitive gap. The bear narrative ("China catches up to everything eventually") misunderstands that the gap widens at each speed generation, not narrows. Chinese 200G EML timeline: Yuanjie/Everbright 2027-2030, vs Western 200G at volume today.

4. **OCS is a structural category, not a niche, and Lumentum has a merchant monopoly.** Consensus models OCS as a $500M-$1B specialty market. Cignal AI upward revision to $1.5B (2026) and $2.5B (2029) reflects Google Apollo going external and Marvell-Lumentum R300 demo at OFC 2026 signaling broader hyperscaler adoption. OCS advantages (95% power reduction vs electrical switches, ms switching speed for AI training dynamic reconfiguration, data-rate agnosticism allowing "deploy once, upgrade edges" economics) are structural. Coherent's liquid crystal approach (second-scale switching) is inferior for AI training: it's a real competitive gap, not a technology race. Lumentum's $400M+ backlog and $100M/quarter target by end-2026 understates the durability of a near-merchant-monopoly in a compounding category.

5. **IQE's acquisition value decouples from standalone fundamentals: the M&A discount has partially closed but strategic value is still mispriced.** At ~52p / ~6.1x EV/Rev, IQE trades near peer multiple (Win Semi 6.7x, Coherent 6.9x) on pro-forma view. But Takeover Code offer period + Taiwan sale + UK Defence & Security Cluster anchor + sole Western pure-play multi-III-V epitaxy supplier = strategic premium reflection incomplete. LandMark Optoelectronics (~$4.77B mkt cap on ~$60M revenue, ~79x rev) demonstrates the acquisition multiple for pure InP capability. A strategic acquirer (defense, foundry, or integrated photonics player) with CPO ambitions could justify 80-120p+. Research: [[Research/2026-03-02 - Chinese Silicon Photonics Threat]]: Moolenaar-Krishnamoorthi Congressional push for Chinese SiPh export restrictions strengthens Western epitaxy scarcity value. The April 2026 outcome refuted the acquisition leg of this framing: MACOM, the strategic buyer with the best information, chose an ~11.5% stake plus supply agreements at 19.8p over a bid, so the market's own mark says the epi layer is upstream and contestable rather than scarce at a takeover multiple, and what survives is the demand leg (Tower InP LTA, MACOM LTSAs, FY26 guided >20% growth).

6. **AAOI's $1B guidance depends on specific hyperscaler contracts that Culper Research and BMF Reports have aggressively shorted.** Consensus treats the $200M 1.6T order + $124M 800G order + $4B 10-year Amazon agreement as reliable forward signals. Culper Research ("An Optical Illusion") and BMF Reports allege Amazon and Microsoft "walked away" after September 2024 delivery disappointments. Microsoft 44% of 2024 revenue + top-10 = 95% customer concentration is binary: if any major customer reduces orders, the $1B target fails spectacularly. AAOI lacks the vertical laser chip integration Lumentum has at 200G (buys merchant EMLs), meaning its gross margin at 1.6T depends on merchant component availability it doesn't control. The short thesis is not trivially dismissible; the long thesis requires belief in hyperscaler dual-sourcing discipline maintained through AAOI's ramp execution. Through Q3 2026 the revenue leg held (FY26 ~$1.0B on the Q4 guide) and the 'walked away' allegation has not shown up in the numbers, but concentration rose to 99% top-10, gross margin stayed below 30% and the company issued a $550M ATM, so the margin and dilution half of the bear case is the half the prints have confirmed.

7. **Fabrinet is the under-appreciated pure-play on optical volume, independent of which module/component vendor wins.** $3.42B FY25 → $4.64B FY26 actual (+36%, below the $5.39B April estimate); NVDA down from 28% to 16% of revenue as Cisco (20%), Nokia and Amazon (11% each) broadened the base; 2M sq ft expansion = +$2.4B future capacity; sold out through 2027. Fabrinet captures revenue regardless of whether Innolight, Cloud Light, Coherent, AAOI, or Ciena wins the module contract: all assemble through Fabrinet. The optical EMS monopoly at 1.6T is as structural as Lumentum's EML monopoly at the laser chip layer. At ~4-5x EV/Rev vs Lumentum ~20x, Fabrinet captures similar upside exposure at a third the multiple. Consensus under-weights Fabrinet because it lacks IP/moat narrative, but ramp-constrained capacity + Thailand concentration + precision optical alignment expertise + customer diversification is the moat in a supply-constrained cycle.

8. **TFLN is a 3-5 year threat to EML at 3.2T+ that resets the competitive clock.** HyperLight + UMC + Wavetek March 2026 announcement = TFLN Chiplet foundry on 6-inch and 8-inch wafers. HyperLight 400G-per-lane demo on TFLN + 145 GHz bandwidth vs EML 200G-per-lane commercial = bandwidth leadership. Lightwave Logic's 100GHz+ electro-optic polymer modulators are a second-horizon alternative. If TFLN scales to volume at 3.2T/6.4T transition (2028-2030), Lumentum's EML monopoly resets and Coherent's 6-inch InP lead becomes less relevant. This is the longest-duration structural risk to the current laser chip pricing power, and it is not priced in LITE's forward multiple.

9. **Coherent's Anderson turnaround uses a Lattice-Semi playbook that the market discounts.** Jim Anderson grew Lattice from $5B to ~$20B market cap (~4x) over six years (2018-2024) by exiting non-core lines, refocusing R&D, and lifting gross margin from ~57% to ~70%. At Coherent he has parallel levers: (a) Rofin/Bystronic divestiture 2025; (b) SiC overcapacity wind-down (consensus headwind already in numbers); (c) 6-inch InP scale economics (~50% device cost reduction); (d) Datacom mix shift from 50% → 70%+ of revenue. Coherent's ~30% GM has 600-800 bps expansion runway by FY28 on the same Lattice trajectory. Consensus models 50-100 bps/year; Anderson's track record points to 200-300 bps/year. The valuation gap to LITE (~8x vs ~20x EV/Rev) embeds none of this. Research: [[Research/2026-04-15 - LITE COHR - Lumentum vs Coherent Analysis]]

10. **The optical-test-equipment "picks and shovels" trade is the underappreciated scarcity bottleneck.** Every photonic chip requires full wavelength sweep + alignment testing, 5-10x slower than electrical probing. Current test capacity is the binding constraint on SiPh + CPO ramp: TSMC, GF, and Tower all flag test as the throttle, not wafer fab. Aehr Test FOX-XP wafer-level burn-in is sole volume solution; FormFactor optical probes; Teradyne IST optical handlers; MKS Instruments optical metrology. AEHR alone could see 5-10x revenue if SiPh test penetrates 30%+ of CPO line. Yet AEHR trades at <$1B market cap with limited sell-side coverage. Consensus treats test as commodity; physics says test capacity bottlenecks the entire $90B optical TAM through 2028.

> [!todo] 2026-04-28 → Addressed 2026-04-28
> **Prompt:** *Provide more detailed analysis on the test equipment vendors and dynamics at play here*
>
> **Response:** Detailed analysis added as new subsection §Product level analysis → Optical test equipment — wafer-level capacity bottleneck. 9-vendor breakdown (AEHR, FORM, TER, MKSI, KEYS, Anritsu, VIAV, EXFO, captive LITE/COHR) with mkt cap, photonic product line, and 2026 position; plus 5 investment-dynamic conclusions on test as the binding capacity constraint. AEHR is the highest-asymmetry expression — sub-$1B mkt cap with 4-5x revenue scenario at 30% CPO photonic-burn-in penetration; structurally non-consensus given thin sell-side coverage and that photonic test is not separately sized in standard industry forecasts.

11. **Telecom optical re-investment cycle is an unmodeled second wave.** Hyperscaler optics dominates 2024-2027 narrative, but tier-1 telcos (AT&T, Verizon, Deutsche Telekom, NTT, BT) cut optical capex 60%+ from 2018-2023. AI inference deployment requires regional edge data centers + DCI buildout; 400G/800G ZR/ZR+ pluggables are the deployment mechanism. Cisco/Acacia, Ciena, Nokia, Adtran position for this cycle. ZR/ZR+ pluggable shipment forecast 2.4M (2025) → 8.5M (2028). LITE's nano-ITLA tunable lasers, COHR's coherent transceivers, and Marvell's coherent DSP all benefit. Telecom optical re-investment = 2027-2030 secular tailwind not in current 2026 multiples.

12. **The "memory wall" is becoming the "interconnect wall", and optical is the only solution.** HBM4/HBM5 add 2-4x bandwidth per stack but GPU-to-GPU and rack-to-rack bandwidth scales worse than memory bandwidth. NVLink 5 (1.8 TB/s/GPU bidirectional) and NVLink 6 require optical at >10m reach. CXL 3.0 fabric expansion across racks demands optical interconnect. The next bottleneck after memory is the network, and optical interconnect is the only physics-feasible path. This shifts the "AI bottleneck" trade from HBM (Hynix/Micron/Samsung) to optical interconnect (LITE/COHR/MRVL/AVGO/FN). Multi-year mind-share rotation from memory to optics could expand sector multiples by 30-50% as institutional capital re-categorizes the AI bottleneck thesis.

**Non-consensus framing for portfolio construction:** Optical networking & photonics is a **stratified value chain where different layers have fundamentally different moat durability**. The portfolio expression is thus:
- **Structural longs**: Lumentum (component-level monopoly; SiPh paradox + OCS + Cloud Light triple expansion; NVIDIA alignment); Fabrinet (optical EMS near-monopoly at volume); IQE (M&A special situation with Western III-V scarcity premium; the M&A leg was refuted in April 2026 and the position now rests on InP epi supply agreements). The agreed 4.5-share exchange ratio links Lumentum’s price to Marvell’s before closing, but Lumentum’s assets and earnings still belong to its shareholders. We hold Marvell, not Lumentum, Fabrinet or IQE, so the present exposure is to the proposed deal and its risks, not ownership of Lumentum’s laser business.
- **Avoid middle-layer consolidators without clear moats**: module-only plays (AAOI hyperscaler concentration; Innolight Western-component exposure); DSP-only plays (LPO compression risk).
- **Monitor for inflection**: TFLN volume ramp (HyperLight/UMC/Wavetek); CPO yield improvement (TSMC COUPE, Bailly); Chinese 200G EML localization milestones.
- **Hedging dynamics**: Coherent as partial hedge to Lumentum execution risk (6-inch lead); Broadcom as hedge on vertical integration winning at CPO; Marvell as hedge on DSP continuation + Celestial CPO optionality.

**Cross-cycle valuation context.** The 2000 telecom bubble peaked at JDSU $153B + Nortel $398B = ~$550B optical equipment-and-component sector cap. The 2026 AI photonics sector cap (LITE + COHR + FN + AAOI + MRVL optical share + AVGO optical share + Innolight + Eoptolink + Accelink) ≈ $400-500B at current multiples, approaching but not yet matching the 2000 absolute peak. Critical difference: 2026 optical revenue runs ~$30B vs 2000 peak ~$40B (in nominal dollars; ~$70B inflation-adjusted), but customer concentration is healthier (8+ hyperscalers vs 1990s telco oligopoly), order visibility extends 18-24 months (vs 1990s build-on-spec), and the demand driver is physics-mandatory (vs 1990s speculative dark fiber). The 2000-2002 collapse was a 99% derate over 24 months on an industry that overbuilt 5-7x demand on dark fiber speculation. The 2026 cycle is supply-constrained, not demand-speculative; this asymmetry caps the symmetric downside risk.

- **Damnang Sep 2026 bucket map:** Mispriced = COHR (thickest substance; FCF gate) / CRDO / FN; Worth-paying-up = LITE / MRVL / AEHR; drawdown −42% avg is multiple compression (rates, cash burn, layer-local headlines) while Aug reporters grew >20% YoY. Relative-value: LITE no longer the cheap accumulate vs COHR on Damnang’s screen ([[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]).
- **"microLED is dead" is the wrong read of OCP 2026 (added 2026-10-23).** Consensus took Credo's first ALC shipping on micro-VCSELs as a single-winner verdict. The better frame is reach-band segmentation: GaAs micro-VCSELs (8-inch wafers, phone/Face ID supply chain, ~50 m, 25–50G/lane) take the 5–50 m pluggable scale-up gap between copper (~7 m at 224G) and InP; GaN microLEDs (~5 m, 3–5G/lane, heat-insensitive) retreat to in-tray scale-in. Where consensus is likely wrong: part of the scale-up optical volume priced as incremental InP laser demand diverts to GaAs VCSEL supply, so the InP-scarcity theses carry a mix question, and ALC emitter value accrues to merchant VCSEL/epi suppliers rather than to the cable vendor ([[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]). **Refined 2026-11-09:** microLED is not only retreating to scale-in. Avicena is attacking the 5–10 m pluggable band with a gearboxed 1.6T AOC whose October build passed 1e-12 pre-FEC BER on 98.5% of active lanes [1×: IA, under NDA]. The uLED-versus-micro-VCSEL call then reduces to fibre cost per reach band: uLED needs ~6x the fibres of a 25.78G micro-VCSEL cable but can run on cheaper custom GRIN glass or plastic, while micro-VCSEL needs OM3-class fibre and keeps the intrinsic reach advantage (20 m easily, perhaps 30 m). IA also puts copper's 1.6T AEC ceiling nearer ~5 m than ~7 m (Credo, Broadcom and Marvell reportedly failing 6 m). If GRIN plastic fibre works at volume the 5–10 m band goes to uLED; the arbiter is H2 2027 volume quotes, and uLED emitter epi is in-house (Avicena runs its own Aixtron MOCVD), not merchant ([[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]).
- **Model optical revenue per accelerator on bandwidth, and separate the laser makers by who buys lasers (added 2026-11-24).** Damnang's 2030 map has switch CPO already in volume (Broadcom Bailly/Davisson, Nvidia Spectrum-X Photonics), pluggables still ~72% of scale-out ports in 2030, and AI optical interconnect revenue ~$100B in 2030 (bear $73.8B, bull $135.4B), with ~40% of the increase from scale-up that does not exist on copper today [1×: Damnang model]. The supply-side split matters more for the book: Broadcom self-supplies CW lasers from a Singapore InP fab expected near 10x by 2030 [1×: Damnang, experts], so merchant laser makers' switch-CPO revenue rides Nvidia volume, and TSMC plus SPIL carry every CPO engine. Cross-thesis sweep: contradicts LITE Insight #2 ('regardless of who wins') on the switch side; contradicts COHR (absent from Nvidia's named chain; CLOSE leg (a) touched only); contradicts MRVL's DSP leg (no DSP in CPO ports); validates SIVE (multi-wavelength ELS scarcity for scale-up) and IQE (InP capacity as the binding layer). Hold the single-author TAM against base rates ([[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]).
- **Read hyperscaler optics deals as floor plus option, and note who is buying lasers for CPO (added 2026-11-26):** AOI's second Tier-1 hyperscaler deal is ~$2.2B committed (~$1.5B 800G in 2027, ~$0.7B laser diodes in 2028–29, partly for CPO light sources) against a '>$10B' uncommitted headline, and the customer funds no capacity [1×: Semi Doped citing AOI]. The CPO piece is the durable signal: an independent US laser maker holds a contracted hyperscaler CPO light-source seat from 2028, which complicates 'ELS = LITE/COHR plus Sivers' framings ([[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]).

## Adjacent applications and TAM extension vectors

Optical networking IP and component supply chain extends across multiple adjacent verticals that compound the supercycle thesis. These are second-order beneficiaries with longer-duration adoption curves but materially expand the addressable market for the same Western III-V chokepoint suppliers.

**1. Optical AI compute (photonic neural networks).**

| Company | Approach | Stage | Backers |
|---|---|---|---|
| **Lightmatter** | Passage photonic interconnect for 3D-stacked compute | $850M Series D at $4.4B valuation | Google Ventures, GV, SIP Global |
| **Lightelligence** | Photonic computing for AI inference (Hummingbird) | Series C | Hopu, Maverick, Baidu |
| **Luminous Computing** | Optical AI accelerator | Series A | Bill Gates, Capricorn, Schmidt Futures |
| **Salience Labs** | Multi-chip wavelength-multiplexed photonic | Series A | Cambridge Innovation Capital |
| **PsiQuantum** | Photonic quantum computer | $665M raised | BlackRock, Microsoft, Temasek |

Photonic computing TAM est. $1B (2026) → $8-10B (2030); commercial inference deployment crosses threshold ~2027. Implication: Lumentum CW lasers + InP photodiodes + IQE epi-wafers feed photonic AI accelerator manufacturing: same chokepoint suppliers, parallel revenue stream.

**2. Quantum networking and photonic quantum compute.**

| Company | Application | Tech basis |
|---|---|---|
| **PsiQuantum** | Photonic quantum compute | SOI silicon photonics + InP single-photon sources |
| **Xanadu** | Photonic quantum processor | TFLN modulators + InGaAs photodetectors |
| **Q-CTRL** | Quantum control software | Hardware-agnostic |
| **IonQ** | Trapped-ion (photonic readout) | InP / TFLN read-out optics |
| **Quantum Computing Inc** | TFLN fabrication for photonic quantum | TFLN process |
| **PsiQuantum (DARPA quantum)** | Defense quantum networking | InP single-photon sources |

Quantum networking is 5-10 year horizon but increases InP and TFLN demand at low volume / high margin. PsiQuantum's $1B+ committed funding signals long-tail demand for InP single-photon emitters, a Lumentum / IQE adjacent revenue line. China's MICIUS satellite (quantum key distribution) drove parallel research at CAS Shanghai, NTNU.

**3. LiDAR and 3D sensing.**

| Application | Volume drivers | III-V dependency |
|---|---|---|
| **Automotive LiDAR** | L4 robotaxi (Waymo, Cruise, Pony.ai) + L2+ ADAS | 905nm and 1550nm InGaAs |
| **Industrial LiDAR** | Robotics, warehouse automation | InGaAs |
| **Consumer 3D sensing** | Apple Face ID + AR glasses + Meta/Apple Vision Pro | GaAs VCSELs (Lumentum/Coherent + IQE epi) |
| **Drone / aerospace LiDAR** | Defense ISR, drone delivery (Zipline, Wing) | InGaAs + GaAs |

VCSEL TAM ~$1.5B (2025) → ~$2.5B (2030). Apple's Vision Pro 2026 generation refresh and Meta's Orion glasses both expand 3D sensing optic content per device. Coherent supplies Apple VCSELs (took share from Lumentum); IQE supplies VCSEL epi for both.

**4. Free-space optical (FSO) and satellite optical.**

| Application | Lead players | Optical content |
|---|---|---|
| **Inter-satellite links (ISL)** | Mynaric, Tesat-Spacecom, BridgeComm, Cailabs | Coherent terminals; gimbal-mounted lasers; Lumentum + Coherent components |
| **Starlink ISL** | SpaceX (laser ISL on Gen2 satellites) | Internal + commercial supply |
| **Project Kuiper** | Amazon (laser ISL planned) | Commercial supply |
| **Direct-to-cell (Starlink, AST Mobile)** | Various | Optical backhaul to gateway stations |
| **Defense FSO (Space Development Agency)** | Mynaric, Tesat, General Atomics | DARPA + SDA Tranche 1/2/3 contracts |

ISL optical terminal market est. $400M (2026) → $2-3B (2030) on SDA Tranche 3 + Starlink Gen3 + Kuiper deployment. Mynaric stock +1,200% from 2024 lows on Tranche 2 awards.

**5. AR/VR and waveguide displays.** GaN microLED epiwafers (IQE-Porotech partnership; 8-inch GaN-on-Si foundry with unnamed consumer multinational). Apple Vision Pro / Meta Orion successor generations + AR glasses (Snap Spectacles, Google AR initiatives) create incremental microLED demand. III-V epi house customer diversification.

**6. Defense / aerospace optical.** GaN RF (radar, electronic warfare, satellite comms) demands sovereign US/UK supply. UK CSconnected Defence & Security Cluster (March 2026 launch, IQE anchor); Wales Investment Zone £160M; US CHIPS Act $10.3M IntelliEPI; AFRL/DARPA programs. Higher margin than commercial (defense CAGR ~8% vs commercial 25-30% in volume cycles, but counter-cyclical and stickier). Coherent/IPG/Lumentum/IQE all have defense exposure; II-VI legacy CO2 laser optics for materials processing also defense-adjacent.

**7. Optical biosensing and medical.** Photonic biosensors (Genalyte, Imec spin-outs), DNA sequencing optics (Illumina, PacBio, Ultima Genomics), surgical laser systems (Coherent legacy), retinal imaging (Lumentum). Smaller TAM (~$2B optical content) but high-margin and counter-cyclical.

**Cross-vertical observation:** the same Western III-V epitaxy chokepoint (IQE + Coherent + Win Semi + LandMark + IntelliEPI + VPEC) supplies datacom optics, automotive LiDAR, AR/VR microLED, defense GaN RF, optical AI compute, quantum networking, and ISL terminals. Aggregate demand from these adjacent verticals could 2-3x the III-V epitaxy TAM through 2030; IQE's ~£525M market cap captures a fraction of optionality across these verticals. This is the deeper structural reason behind takeover offer interest.

## Mental Models

<!-- Outputs from applying the /Mental Models context files to this sector. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the sector evidence above, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]]
- **Triggers that fired**:
  - Industry Semiconductors #1 · emerging bottleneck: hypothesis: InP laser / EML capacity (not SiPh wafers) is the binding optics constraint into CPO/NPO scale-up (per PhotonCap SiPh→InP paradox + LITE FQ4 ~$1B print).
  - Industry Semiconductors #14 · reclassification trigger: hypothesis: LITE’s NVLink/CPO qualification path is a cyclical→semi-compounder re-rate only while dual-source + China-export geopolitics do not re-commoditize the laser layer.
  - Value Layer Monopoly §1 · interface/standard control: hypothesis: owning the qualified laser/EML interface into hyperscaler CPO is closer to a layer gate than transceiver assembly share (AAOI); falsify if merchant DSP/SiPh verticals internalize lasers.
- **Disconfirming check**: Models agree LITE sits on a scarce qualified-laser layer; hunt the bear: Innolight-ban share gains prove temporary if COHR/Chinese substitutes clear same quals, or if NVDA rack-split optics paypoints shift content away from LITE’s mix. Single falsifier: hyperscaler dual-source laser quals with ASP compression > volume growth into 2H26/2027.
  - Industry Semiconductors #8 / VLM §1: hypothesis: the *increment* of AI capacity growth, once package beachfront is full, sits on optically connected flash, so CPO/LPO/NPO + InP/engines strengthen as HBF-beyond grows; on-package HBF is not a bear for optics unless models stop growing (per [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]). Baker’s 13F does not corroborate a scale-across cluster: LITE was the one decision (sold to zero); Ciena/COHR/Nokia/Semtech +1.73% is drift (per [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]).
  - Industry Semiconductors #8 · architecture transition remaps the bottleneck (2026-11-09): hypothesis: in slow-and-wide optics the binding variable moves from emitter/SerDes physics to fibre count and fibre cost per reach band (uLED ~6x fibres vs micro-VCSEL, offset only by custom GRIN/plastic fibre). Discount for source quality (NDA, company pre-approved draft, author's 'vibe' 70%); weight the measured lane data above the market conclusions (per [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]).
## Related Research
- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]

- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]

- [[Research/2026-04-15 - LITE COHR - Lumentum vs Coherent Analysis]]: "Great Photonic Divergence" LITE +1,098% vs COHR +328%; pure-play vs integrated value capture; 70.5% Cloud Light module-level gross margin
- [[Research/2026-03-10 - LITE - Gemini Photonics CPO Canvas]]: CPO adoption timeline, NVIDIA $4B dual-investment intervention, OCS market dynamics, photonics investment outcomes
- [[Research/2025-11-26 - Semis - Gemini Silicon Photonics Canvas]]: SiPh supply chain architecture for post-copper era; tiered investment framework
- [[Research/2025-11-25 - LITE - Silicon Photonics Supply Chain]]: Full SiPh supply chain mapping: design, fabrication, packaging, testing, transceivers, systems
- [[Research/2026-03-09 - Photonics and CPO Investment Outlook]]: X-sourced photonics investment perspectives; CPO yield dynamics; company-level positioning; IQE takeover speculation
- [[Research/2026-03-18 - CPO Market Entry for Pluggable Optics]]: LITE/COHR CPO transition; "arms dealer" component-level positioning; Broadcom/NVIDIA vertical integration advantage; InP CW lasers as critical CPO bottleneck
- [[Research/2026-03-02 - Chinese Silicon Photonics Threat]]: Chinese supply chain competitive analysis; 3% InP localization at 25G+; trade policy impact; Moolenaar-Krishnamoorthi Congressional letter
- [[Research/2025-11-25 - LITE - Silicon Photonics Supply Chain]]: Full SiPh supply chain for 2026-2030 era
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO "book": scale-out CPO TCO dilution (2-4% cluster power / 3-7% cost) reframes scale-out as a pipe-cleaner vs scale-up as the real later-decade TAM; COUPE the integration option of choice (Broadcom FOWLP→COUPE migration, 23× SoIC density, TSMC PIC lock-in); thin reliability evidence (Meta/Broadcom 15-switch ECOC 2025, Google refuses CPO); four bandwidth-scaling vectors + modulator typology (MZM/MRM/EAM); Nvidia ELS supply map
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis silicon shortage: Rubin's 1.6T scale-out per GPU kicks off 3nm 200G optical DSPs (Marvell DSP franchise); networking silicon (Tomahawk 6, Spectrum 6) on the binding N3 node; optical-DSP demand pull tied to the Rubin ramp
- [[Research/2026-08-12 - LITE PhotonCap FQ4 2026 First 1B Quarter - deep-dive]]
- [[Research/2026-08-12 - LITE Irrational Analysis Q4 FY26 Call Alpha - deep-dive]]
- [[Research/2026-08-11 - LITE PhotonCap Innolight FCC Ban Optics Chain - deep-dive]]
- [[Research/2026-08-08 - LITE COHR Laser Market Repriced by Scale-Up CPO - deep-dive]]
- [[Research/2026-08-04 - LITE COHR Optical Trade Phase Two Geopolitics - deep-dive]]
- [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]]
- [[Research/2026-07-29 - LITE Aurelion PhotonCap Management Meeting - deep-dive]]
- [[Research/2026-07-19 - LITE COHR AEVA Practical SOA for CPO NPO - deep-dive]]
- [[Research/2026-07-16 - UMC TSEM LITE PhotonCap SiPh Capacity InP Paradox - deep-dive]]
- [[Research/2026-08-13 - LITE AAOI - Lumentum Q4 FY26 1.25B Guide - news]]
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]]
- [[Research/2026-08-05 - AXTI LITE IA Chinese Transceiver Ban Memo - deep-dive]]
- [[Research/2026-07-25 - AEVA AXTI Stranded InP SOA ELSFP Math - deep-dive]]

- [[Research/2026-08-13 - LITE COHR Optical Investing Round Two Names - deep-dive]]: Damnang round-two layer screen; L2 lasers + L6B form-factor-agnostic; LITE/COHR core
- [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]]: InP-as-bind; 6-inch already > 3-inch; CPO/NPO content-parity
- [[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]]: contradictory yield-is-bad / four-plot CPO-laser moat
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: LITE beat-and-raise confirmatory; cycle-timing is the payload

- [[Research/2026-08-15 - LITE AAOI NVDA - CPO Delay Rumors Crushed - news]]: Wccftech: LITE/COHR deny CPO delay; scale-out 2H26 / scale-up 2027 / deploy 2028; NVL576 copper-break
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: four-layer optics map (package-boundary optical I/O, scale-up fabric, InP/engines, stacking equipment); increment accumulates beyond the package
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Baker sold LITE to zero; remaining optics-cluster share-count deltas are drift, not a scale-across bet
- [[Research/2026-08-15 - LITE - Stress Test]]: missing triggers + unresolved IA vs PhotonCap 6-inch; deepen not cut
- [[Research/2026-08-15 - IQE - Stress Test]]: M&A premise dead Apr 27; rewrite to MACOM/InP foundry
- [[Research/2026-08-15 - SIVE - Stress Test]]: already LOW; three HIGH legs failing; do not promote
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: Intel shared-SOA FWM vs NVDA/LITE per-λ MOPA; research-array RIN unusable vs LITE discrete < −155 dBc/Hz
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: July optics-cluster drawdown; POET/Celestial PO cancel; layer skeleton intact, names rotate

- [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]]: announcement vs priority ranking; four layers (align / optical probe / glass / EDA); memory volume later
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: 19-layer AI-infra coverage map; NVIDIA guidance as spreading bottlenecks
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Hot Chips Day 3: Spectrum-X multiplane, BlueField-4, Jalapeño process/moat, MX1 CXL
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Light sources/InP tight; CPO pluggable-content risk
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang Optical Round Two factor map — Mispriced COHR/CRDO/FN; Conditional CIEN/GLW/…; Worth-paying-up LITE/MRVL/AEHR; −42% drawdown = multiple compression
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA — AMS OSRAM 850 nm + OM3 packaging vs LITE/COHR 1060 nm GR-468/OM-fiber schedule tax on <30 m NPO/CPO
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]
- [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]]: PhotonCap microLED dispersion — physics→cost; OCP Oct falsifier
- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: IA ECOC — Coherent CPO/NPO UHP phase-noise alleged intrinsic mislabel vs 1 MHz effective gate; LITE parametric winner
- [[Research/2026-10-01 - MRVL NVDA - Huawei Hi-ONE NPO Ascend 960 Open CPX - deep-dive]]: Huawei Hi-ONE NPO 7.2T / Ascend 960 SuperPoD
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]

- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]] — PhotonCap: HBF→optics pull walked back; board/rack optics before package-edge; Avicena unnamed; Samsung SiPh hotter than SK packaging tone
- [[Research/2026-10-12 - MRVL - Mugalli Investor Day Take PT420 FY31 Model - analyst-report]] — Mugalli: interconnect is the largest FY31 bucket (~$37.5B on ~$65B CY30 TAM ≈58% share [est.]); scale-up NPO/CPO multi-hundred-million from next year off ~zero; 1.6T ramp + 3.2T path; Teralynx past $1B next year
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — Nvidia places optical engines directly on the interposer (CPO) [1×: The Elec]
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]] — NTT-led optical-chiplet CPO consortium; Advanced Photonics Coalition manufacturing specs (directional, no numbers)
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]] — Reach-band map: GaAs micro-VCSEL takes 5–50 m pluggable scale-up, GaN microLED keeps in-tray scale-in; Credo ALC on micro-VCSEL; Astera NPO; OCP SRMO workstream
- [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]] — Nvidia GTC Berlin DSX Pods: seven Rubin NVL72 racks per container
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: SpaceX in talks for ~80,000 US cell sites (Crown Castle et al.) toward a fourth national carrier; big three down, towers up; OpenAI round cut $1.4T→$1.25T line [BigGo Finance, 1× wrap]
- [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]]: PECC: Marvell/Celestial Photonic Fabric Memory Appliance pools 16–32 TB DDR5 behind ~1 TB HBM3e across up to 16 hosts; ~6× concurrent conversations is simulation-only, latency pre-silicon; 25–30 m practical reach [Converge Digest]
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]] — Semi Doped podcast with EMIB inventor Ravi Mahajan (Intel Foundry): EMIB's hard yield step is thin-bridge embedding plus mixed-pitch thermo-compression attach (substrate/assembly), not bridge silicon; foreign-foundry dies 'conceptually very similar'; interposer area scales with die area vs EMIB panel-scalable (16–20 bridges per package); EMIB-T 'will take a lot more work'; no yield/cost/capacity numbers, sponsored + inventor bias
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]] — Marvell reportedly near all-stock Lumentum deal; InP laser capacity (Lumentum + Coherent) as the CPO-era bottleneck; channel conflict; LITE −9.6%, MRVL −6.9%
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]] — Cignal AI on Semi Doped: Marvell–Lumentum as datacom-transceiver vertical integration (not InP capacity); DSP channel conflict; bidding war "good chance", Nvidia named; IEEE lottery (~2 vendors ship 80–90% of a standard)
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]] — Marvell–Lumentum definitive: 4.500x all-stock, ~$115B EV, ~23.9% premium, originally guided to 1H CY28; [December S-4](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133358/tm2630233-1_s4.htm) now targets end-CY2027, conditional; 'world's largest InP wafer fab capacity' claim; Nvidia holds ~$2B of each party
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]] — IA: DSP (not laser) customer flight from a Marvell-owned Cloudlight; OCS retrain point; Chinese UHP laser 12–18 months [1×]
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — Semi Doped 2 Nov: deal terms restated; Nvidia Lumentum stake converts to MRVL stock; Coherent as largest independent Western InP house over the ~18-month interim (inference)
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]] — IA reverses on uLED after measured lanes (98.5% at 1e-12 pre-FEC, sub-10 ns); Avicena gearboxed 1.6T AOC targets 10 m; 5–10 m contest reduces to fibre cost (~6x fibre count vs micro-VCSEL; GRIN plastic upside); 1.6T AEC ceiling ~5 m [1×: IA]
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] — SEMIVISION (TE-aligned vendor education, TE specs only): NPO as a distinct optimisation (electrical reach removed while ASIC, engine and laser stay separately testable/replaceable); blast-radius serviceability frame; 224G–448G socket = channel; ELSFP external laser
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]] — Yole: InP nominal capacity ~2x demand but only 35% of 2026 wafer demand usable-covered; ~$4B of $21B real fab spend; 2–3 yr catch-up; Nvidia ~$4B laser stakes [vendor-promo]
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]] — PhotonCap: four Apple careers postings (Silicon Photonics EPM, Data Center SoC) staff a product-grade programme for package-level SiPh / optical I/O on Apple's own DC SoC, read as scale-up; FY26 capex $9.0B (−~30%); no supplier, chip or date named; first Baltra generation probably electrical.
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]] — PhotonCap: inference competition is moving to domain size (NVL72 72 GPUs on copper vs TPU 8i up to 1,152 chips via OCS, not a like-for-like 10x); Marvell–Lumentum read as a light-source/InP grab (AXT 6-yr reservation) as much as OCS; author puts ~60% (qualitative) on NVL576 not in meaningful customer volume by end-2027; NVL576 absent from 17 Nov call; Coherent InP capacity doubling again by end-2027, Guangzhi ≥$600M InP LOI cancellable on China licence.
- [[Research/2026-11-21 - MRVL LITE - Lumentum CEO on 115 Billion Marvell Deal - news]] — Lumentum CEO on the $115B Marvell all-stock deal: ~40% drop in both, ~80% holder overlap, MAC 'very limited', vote + SAMR remain; backs Murphy for Nvidia CEO
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]] — Vik's Newsletter (22 Nov, post-TomorrowX): Druckenmiller 'least 12-month clarity in ~50 years', infrastructure a tactical trade on washed-out positioning but no longer the engine, 'tasks, not tokens'; Vik calls bottleneck hunting over and favours TSMC (capex conservatism), WFE and perf-per-watt; cites SemiAnalysis 2030 capex ~$1.5T → ~$900B [1×].
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]] — Damnang CPO map to 2030: switch CPO in volume; Nvidia division-of-labour vs Broadcom vertical (own InP); pluggables 72% of scale-out ports 2030; optical TAM ~$100B 2030 [1×]
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov chatter: skepticism on co-packaged optics timing; sentiment improving for near-packaged optics
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]] — Semi Doped 25 Nov: AOI second hyperscaler ~$2.2B floor incl. CPO laser diodes 2028–29; Avicena $100M microLED raise; Samsung Display €210M into ams OSRAM; Nokia repeat AIXTRON InP orders
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]] — VLSI.kr deep dive: two Nvidia-direct SPIL tracks — multi-year deal to triple SPIL Taiwan advanced-packaging capacity by mid-2029 (18 Nov) and CPO optical-engine assembly, low volume since Q3 2026, 15X by 2027 (21 Oct); no wafer figure
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-11-30 - COHR MRVL LITE NVDA AAOI - Damnang If I Have to Pick Only One Optical Company - deep-dive]] — Damnang 30 Nov: Coherent as the one optical pick — PhotonLink >$100M Mar-27 qtr, $250M/qtr by end-27, $20B scale-up contract ramp from early 2028; ~$868M Sep-qtr FCF burn vs $333M contract liabilities; Lumentum-under-Marvell supplier-neutrality risk
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]] — Damnang 1 Dec: GlobalFoundries SiGe/SiPh booked through 2027 with ~10% 2027 price rise; TSMC interposer outsourcing to GF from 1H28; Soitec ~71% of GF SOI purchases; field claims of photonics designs moving TSMC→GF `[1×: field]`
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]] — Irrational Analysis 2 Dec: Marvell/Credo 4QCY26 roundup — Lumentum value narrowed to micro-VCSEL/OCS co-design; Cloudlight risks shared transceiver customers (Innolight, Eopto, AAOI, Accelink) moving DSP sockets; Credo DSP > Ara; author short MRVL
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]] — The Inference 8 Dec: Marvell $1B optics claim (NPO modules + own designs + Celestial CPO) names no customer; Lumentum deal terms confirmed; Ayar Labs–MediaTek COUPE tape-out
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]] — TIKR 10 Dec: Murphy (UBS, 2 Dec): scale-up optics at a $1B annualised run rate in CY2027 from ~0 in 2026 (May guide ~$300M FY28); <5% of the >$22B FY28 outlook against ~1/3 of the combined company going to Lumentum holders; MRVL −6% on 10 Dec
- [[Research/2026-12-21 - MRVL Marvell - Lumentum Deal FTC Second Request and 3.2 Billion Break Fee - News]]
- [[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]] — P Equity expert call (26 Nov 2026, published 11 Dec; anonymous, single-source channel colour): 2027 NPO shipments ~5M vs ~20M demand guidance; Lumentum OCS 15,000–20,000 units; AOI–AWS framework non-binding [1×: P Equity expert]
- [[Research/2026-12-24 - MRVL LITE - Marvell Lumentum 424B3 Prospectus Sets February 9 Votes - deep-dive]] — Form 424(b)(3) (scoped extract, filed 22 Dec EST): sets 9 Feb 2027 virtual special meetings for LITE & MRVL (record date 15 Dec), turnout-sensitive LITE majority-of-outstanding vote; fixed 4.500x ratio, stale ~$1,132 off 28 Oct close
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]] — Reported increases in 800G and 1.6T transceiver prices amid DSP shortages.
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]] — Advanced optical DSP waits extend as far as the end of 2028.

## Log
### 2026-04-22
- Initial sector note created via subsector split from [[_Archive/Sectors/Semiconductors]] — pending prompt-fill of sector analysis sections.
- Reordered sections: Active Theses moved to first position per Sector Template / CLAUDE.md §Sector Notes (MOC navigation goes first).
- Sector populated: 7 analytical sections + Active Theses + Related Research filled via web-primary research (optical networking history 1960-2026 from Maiman's ruby laser / JDSU-Nortel telecom bubble / II-VI + Coherent Inc merger 2022 / Lumentum spinoff 2015; AAOI $1B FY26 revenue guidance with $200M 1.6T + $124M 800G hyperscaler orders; Fabrinet $5.39B FY26E / 28% NVDA / 2M sq ft expansion; Innolight ~40% 800G / 50-60% 1.6T share / Western EML + DSP dependency; GlobalFoundries-AMF Nov 2025 largest pure-play SiPh foundry; TSMC COUPE Feb 2026 risk prod with AMD; Lumentum Marvell R300 OCS OFC 2026 demo; LightCounting $26B 2026 Ethernet AI optics / 63M 800G / 22M 1.6T units; HyperLight-UMC-Wavetek TFLN March 2026; Goldman +58% 1.6T revision; 75.9% EML market share top-5; Coherent 6-inch InP 80% complete; NVIDIA $2B dual investments March 2026; Jim Anderson Coherent CEO turnaround) and vault-secondary references to 7 LITE/IQE research notes. Status: draft → active.

### 2026-04-28
- Manual enhancement: deepened sector note across seven dimensions. Added (a) Phase 7 — 2026-2030 forward outlook (1.6T mainstream 2027, 3.2T pilots 2028, 6.4T CPO-only 2029-2030, fab buildout completion timelines, Chinese 200G EML localization milestones); (b) Technology primitives section — 6-architecture modulator comparison table (DML / EML / MZM / TFLN / EOP / Ring resonator), modulation formats (NRZ / PAM4 / PAM6 / QAM / OOK), wavelength assignments (850nm / O-band / C-band / CWDM4 / LAN-WDM), reach categories (AOC / SR / DR / FR / LR / ZR with power draw at 800G), speed-generation timeline + ASP curve table from 100G→6.4T; (c) hyperscaler deployment matrix — Microsoft / AWS / Meta / Google / Oracle / CoreWeave-Crusoe-Nebius / Tencent-Alibaba-Baidu-ByteDance with capex, 800G + 1.6T state, CPO posture, optical strategy; (d) materials concentration detail — indium / gallium / germanium / phosphorus / lithium niobate / rare earths with China share + non-China sources + spot price trajectory + InP wafer pricing + indium criticality math (33 metric tons demand from 1.6T ramp); (e) 4 additional non-consensus framings (#9 Coherent Anderson Lattice playbook, #10 optical test bottleneck Aehr/FormFactor/Teradyne/MKS, #11 telecom optical re-investment 2027-2030 wave, #12 memory-wall to interconnect-wall thesis rotation); (f) cross-cycle valuation context (2000 telecom bubble $550B sector cap vs 2026 ~$400-500B; supply-constrained vs demand-speculative asymmetry caps downside); (g) Adjacent applications section — optical AI compute (Lightmatter/Lightelligence), quantum networking (PsiQuantum/Xanadu), LiDAR + 3D sensing (Apple Vision Pro/automotive), free-space optical/ISL (Mynaric/Tesat/Starlink/Kuiper), AR/VR microLED (IQE-Porotech), defense/aerospace, biosensing/medical — same Western III-V chokepoint suppliers across verticals. No content removed; all additions are analytical depth on existing themes.
- Addressed user callouts: 3 fresh callouts (2 in §Technology primitives, 1 in §Investor heuristics #10) addressed in single pass. (1) MZM material correction — split MZM row into MZM-SiPh and MZM-InP, renamed TFLN row to clarify MZM-topology relationship; added 4-material breakdown (SiPh / InP / TFLN / bulk LiNbO3) with EO-coefficient physics + 3-path CPO modulator analysis (MZM-SiPh dominant ~95%, MRM/Ayar Labs niche, TFLN-MZM future at 3.2T+). (2) Listed-company → architecture mapping table added — 8 architectures × tickers/products/stack-position; key takeaway: LITE/COHR DML+EML "arms-dealer" exposure to entire MZM-SiPh CPO buildout; MZM-InP captured via CIEN/NTT/Fujitsu (telecom optical cycle hedge); TFLN/EOP pre-revenue (QUBT/LWLG); Ayar Labs (private) holds MRM. (3) Optical test equipment deep-dive added as new §Product level analysis subsection — 9-vendor table (AEHR, FORM, TER, MKSI, KEYS, Anritsu, VIAV, EXFO, captive LITE/COHR) + 5 investment dynamics; AEHR identified as highest-asymmetry pure-play (<$1B mkt cap, 4-5x rev scenario at 30% photonic burn-in penetration, structurally non-consensus given thin sell-side coverage). No conviction or status changes; analytical depth only.

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: Added §Macro shifts #3a (scale-out CPO = thin-economics pipe-cleaner, 2-4% cluster power / 3-7% cost; scale-up is the real later-decade TAM, ~9× bandwidth/GPU, Marvell/Celestial $1B CY2028 the first quantified ramp; reliability evidence thin per Meta/Broadcom 15-switch ECOC 2025, Google refuses CPO) and sharpened five-front war #4 (Broadcom FOWLP→COUPE "start fresh", 23× SoIC density, TSMC PIC lock-in → value concentrates at TSMC). No status change; analytical depth on the CPO inflection narrative.

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: Rubin's 1.6T scale-out per GPU kicks off 3nm 200G optical DSPs — incremental optical-DSP/transceiver demand pull tied to the Rubin ramp; networking silicon (NVLink 6, Tomahawk 6, Spectrum 6) on the binding N3 node. Marginal sector touch (demand-tailwind datapoint); no status/framework change.

### 2026-08-12
- [[Research/2026-08-12 - LITE PhotonCap FQ4 2026 First 1B Quarter - deep-dive]]: LITE FQ4 ~$1B quarter — optics upcycle print
- [[Research/2026-08-12 - LITE Irrational Analysis Q4 FY26 Call Alpha - deep-dive]]: FQ4 call alpha on laser/CPO demand
- [[Research/2026-08-11 - LITE PhotonCap Innolight FCC Ban Optics Chain - deep-dive]]: Innolight FCC ban reshapes optics chain share
- [[Research/2026-08-08 - LITE COHR Laser Market Repriced by Scale-Up CPO - deep-dive]]: Scale-up CPO reprices laser market
- [[Research/2026-08-04 - LITE COHR Optical Trade Phase Two Geopolitics - deep-dive]]: Optical trade geopolitics phase two
- [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]]: InP substrate LTA/prepay chain
- [[Research/2026-07-29 - LITE Aurelion PhotonCap Management Meeting - deep-dive]]: Aurelion management meeting color
- [[Research/2026-07-19 - LITE COHR AEVA Practical SOA for CPO NPO - deep-dive]]: Practical SOA for CPO/NPO
- [[Research/2026-07-16 - UMC TSEM LITE PhotonCap SiPh Capacity InP Paradox - deep-dive]]: SiPh capacity → InP paradox

### 2026-08-13
- [[Research/2026-08-13 - LITE AAOI - Lumentum Q4 FY26 1.25B Guide - news]]: LITE Q4 $1.01B / Q1 FY27 mid $1.25B ~40% OM a quarter early; CPO lasers/ELS/NPO named.
- [[Research/2026-08-13 - NVDA LITE AAOI TSM - Nvidia Spectrum-6 CPO Shipping - news]]: NVDA Spectrum-6 CPO shipping on TSMC COUPE; ASE says multi-vendor test ecosystem missing — pluggable window ~1 switch gen.

### 2026-08-14
- Re-ingest expansion: Innolight FCC draft + scale-up CPO laser TAM + UHP-CW/cavity gate + AXT LTA — LITE remains the EML/CW layer; AAOI stays assembly-renter; qualification still binds share transfer.
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]]: SerDes IP is a layer-renter; 224G co-design is the gate before CPO mix.
- [[Research/2026-08-13 - LITE COHR Optical Investing Round Two Names - deep-dive]]: August LITE/COHR/AEHR prints used to falsify SemiAnalysis scale-up-CPO-past-2029; two-axis screen still ranks lasers then fiber; AAOI remains assembler until 400mW HP laser volumes.
### 2026-08-15
- [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]] / [[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]]: same-week COHR recaps contradict on 6-inch yield (operating vs parametric) — surfaced in Key Q, not merged.
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: LITE print confirmatory; Temple 8 cycle-peak / valuation-duration is the non-consensus payload.
- [[Research/2026-08-15 - LITE AAOI NVDA - CPO Delay Rumors Crushed - news]]: supplier calendar on-track vs SemiAnalysis “massive delay”; NVL576 copper-break is the architecture remap — AAOI → LOW ≥20% switch-share unfired.

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: hold memory *and* optics — the increment of HBF capacity is the optical seat (energy-per-bit wall, time’s side). Counter: on-package HBF reduces travel only if models stop growing.
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: LITE sold-to-zero is the connection-layer decision; +1.73% 15-name cluster is drift — do not read Baker as scale-across confirmation.
- [[Research/2026-08-15 - LITE - Stress Test]]: LITE portfolio stress-test filed — missing triggers + unresolved IA vs PhotonCap 6-inch; print not the break — conviction unchanged (high).
- [[Research/2026-08-15 - IQE - Stress Test]]: IQE portfolio stress-test filed — M&A premise dead (review closed Apr 27); rewrite to MACOM/InP — conviction unchanged (medium).
- [[Research/2026-08-15 - SIVE - Stress Test]]: SIVE portfolio stress-test filed — already LOW; three HIGH legs failing; do not promote — conviction unchanged (low).

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - NVDA LITE - Irrational Intel CPO Papers - news]]: qualification is bathtub BER / RIN / SMSR / WPE 10%, not a paper count; Intel C+ vs NVDA A+; NVDA/LITE MOPA fails RIN.
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: four-month book −10.4pp vs SMH, all July; Celestial/POET PO cancel is a named-customer delay, not a layer change.

### 2026-08-27
- [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]]: memory talking in light makes optical probe a design-stage constraint and puts the 100-second CPO test stack in front of memory volumes — still the story stage until probe orders print a memory-customer share. Cross-thesis: FORM/6857 layer-touched, not trigger-touched; TSM COUPE competitor colour (Samsung 2027/2029 schedule).

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]], [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: PhotonCap optics-layer coverage + Day 3 multiplane 1.7× fewer switches (unit headwind) — no conviction/status change.

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Light sources/InP substrate tight past 2027; CPO architecture risk on pluggable dollar content — no conviction/status change.

### 2026-09-06
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang Sep 4 redraw — substance-vs-expectation buckets; optical dollars move to light sources/materials/OCS/DCI/scale-up; LITE Worth-paying-up / COHR Mispriced relative-value flip. No conviction/status change.

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: Wavelength/packaging fork (850 vs 1060) is schedule tax, not ELS/OCS seat rewrite — no conviction/status change.

### 2026-09-12
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]: PhotonCap Quantum Map — optical interconnect as modality-neutral bottleneck; COHR Convergence 3 after ladder cut; component sleeve (+129%) mostly AI optics not disclosed quantum revenue.

### 2026-09-17
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]: Korea sovereign AI third blank layer — optics unnamed; bill for lasers/modules/CPO/OCS lands primarily on US names (LITE/COHR/AVGO/MRVL) behind NVIDIA allocation.
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]: Credo uLED 30 m claim physics-challenged (maybe 10 m) — optical colour scrutiny.

### 2026-09-18
- [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]]: PhotonCap — microLED ALC dispersion contained (MOSAIC/Avicena) inside slow-and-wide architecture; investment question moves to fiber-bundle + analog-EQ cost vs laser optics on 5–50 m — CRDO option / MRVL Mojo proxy.

### 2026-09-24
- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: Effective-vs-intrinsic linewidth gate challenge to Coherent UHP; LITE relative edge ([1×: IA])

### 2026-10-01
- [[Research/2026-10-01 - MRVL NVDA - Huawei Hi-ONE NPO Ascend 960 Open CPX - deep-dive]]: LeiPhone — Huawei Hi-ONE NPO 7.2T (~5 cm electrical hop) + Ascend 960 SuperPoD scale claims + Open CPX — NPO/CPO competitive colour — conviction/status unchanged on active theses.

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap SiPh foundry layer — scarce asset merchant PIC + Photonics-SOI through 2027; CPO value in SoIC slots; lasers beside foundry — no conviction/status change on active theses.
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang CPO/NPO/Always-Tested — unit of analysis is packaging path + path-agnostic optical test toll, not binary CPO timeline — no conviction/status change.

### 2026-10-11
- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]: optics adjacency colour — UCIe electrical HBF; board/rack first; packaging lukewarm on microLED CPO-for-memory — no conviction/status change.

### 2026-10-12
- [[Research/2026-10-12 - MRVL - Mugalli Investor Day Take PT420 FY31 Model - analyst-report]]: Marvell's FY31 plan needs ~58% of the ~$65B CY30 interconnect TAM [est.] while scale-up optics starts from ~zero — a heavy share assumption against the October 1.6T ramp-impairment channels; no named scale-up optics customers or POs — no conviction/status change.

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: Nvidia interposer-level CPO is single-sourced (The Elec) — package-level optics colour, no volume or supplier names.

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: OCP 2026: 448G PAM4/PAM6 undecided, slow-and-wide NRZ over direct-drive optics, integrated-laser NPO looks like a reliability trap (four cold-spare lasers) → ELS economics and the laser oligopoly (LITE cutting off Ayar) favoured; COHR UHP linewidth miss repeated.
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: USFP (NVIDIA + Cisco, 400G/lane) keeps pluggables alongside CPO.

### 2026-10-23
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: optics bullets (NTT optical-chiplet consortium for CPO, Advanced Photonics Coalition specs) point the same way as existing CPO notes; no number.
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]: micro-emitter market re-segments by reach band (GaAs micro-VCSEL 5–50 m; GaN microLED scale-in) — Investor heuristics updated. Cross-thesis contradictions: [[Theses/LITE - Lumentum]] and [[Theses/COHR - Coherent]] InP-scarcity insight contradicted at the margin (GaAs serves the 5–50 m band; both hedged via VCSELs → mix, not direction; Tier B peer Log entries appended); [[Theses/IQE - IQE]] GaAs VCSEL epi validated, datacom microLED partnership contradicted; [[Theses/SIVE - Sivers Semiconductors]] ELS/CPO lasers — no read (different reach band).
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: SPIL CPO optical engines 15× by mid-2027, ~2× again by end-2028; DSP retimer removed (~70% lower power).

### 2026-10-24
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: weak match — optical names rallied with the SpaceX cell-site story.
- [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]]: Celestial Photonic Fabric reach 25–30 m practical (50 m qualified), ~230–300 ns at 1 m + ~10 ns/m; PFMA memory appliance.

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: CASPA: >$60B/GW, ~15% unsecured neocloud yields, financing needs hyperscaler/lab offtake; substrates #2 and optics #3 bottlenecks; 2026 WFE ~$155B.

### 2026-10-31
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]]: Mahajan points EMIB co-packaged optics to a top-side optics direction; fits Marvell OMIB 'PIC only where needed'; no numbers.

### 2026-11-01
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]: Acquisitions section — MRVL–LITE (reported): DSP vendor buys the InP light source CPO needs; COHR last independent InP house; Industry #8 architecture remap (bottleneck moves from DSP to laser).

### 2026-11-02
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]: Acquisitions — Cignal counterview added (vertical integration for module GM dollars, not InP capacity; channel conflict; Coherent as last neutral InP house; Nvidia possible rival bidder). Cross-thesis: LITE arms-dealer and Nvidia lock-out insights contradicted/challenged (Log entries on LITE); COHR neutrality upside; AVGO/CRDO alternative PAM4 sources.

### 2026-11-03
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]: Lumentum signed to Marvell (close 1H CY28) — the largest merchant EML/InP laser supplier is joining a DSP/custom-silicon vendor. Cross-thesis sweep: LITE neutrality (arms-dealer) contradicted; COHR validated as the main independent InP source during an ~18-month interim.

### 2026-11-05
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]: Acquisitions — practitioner bear view added; cross-thesis: LITE Insight #1 neutrality and OCS insight contradicted at the margin (DSP not laser flight; retrain not mirror speed); COHR ambiguous, not propagated as directional; AAOI named module maker, no impact.
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: low signal — terms restated; stake conversion noted.

### 2026-11-06
- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]: COHR Q1 FY27 beat + ~$20B PhotonLink LTA; DC&C accelerating — optical AI cycle confirmation, LTA competitive bar rises for LITE/MRVL.

### 2026-11-09
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]: Investor heuristics 'microLED is dead' refined — uLED contests 5–10 m via gearboxed AOC; decision variable is fibre cost per reach band; copper 1.6T ceiling ~5 m. Cross-thesis contradictions: [[Theses/IQE - IQE]] datacom-microLED merchant-epi assumption contradicted (Avicena in-house Aixtron epi; uLED also contests GaAs VCSEL epi volume in 5–10 m; Tier B peer Log appended); [[Theses/LITE - Lumentum]] neutral (both emitters bypass InP in 5–20 m); [[Theses/SIVE - Sivers Semiconductors]] no read.

### 2026-11-11
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]: Bears on the key question 'LPO/NPO: multi-year category or 12–18 month bridge?' — source argues multi-year on serviceability and factory-yield grounds but gives no volumes, customers or dates (low signal on timing, higher on where value sits). New angle: value may migrate to the detachable interface layer (socket, compression, cold-plate integration) owned by connector houses such as TE (no vault thesis). Supports LITE/COHR/SIVE external-laser leg; cross-thesis: mildly contradicts 2383 Insight #4 (shorter switch-board channel), consistent with CRDO copper-reach variant.

### 2026-11-12
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]]: Second analyst house corroborates the sector InP supply gap (~65% vs ~70%) and dates catch-up to 2028–29; supports LITE/COHR capacity-as-moat and MRVL InP-scarcity deal read; NVDA ‘through 2027’ laser-lock horizon flagged as too short.

### 2026-11-19
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]: Apple careers postings imply a product-grade package-level SiPh / optical I/O programme for its DC SoC (scale-up, undated, no supplier) — a second non-hyperscaler pull on CW lasers, SiPh foundry and fiber attach. Sweep: LITE/COHR validated as option value; AAOI pluggable-module assumption contradicted at the margin (Log). [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: AAOI $550M ATM.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: Soitec ~$1.2B deposit-backed photonics-SOI capacity deals, business to more than triple this year [1×]; Eoptolink denies order-cut rumours, 1.6T modules in volume production. Supportive for the SiPh substrate layer; no peer contradicted.

### 2026-11-21
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]], [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: light sources/InP are needed in either camp (CPO, transceiver, OCS); Coherent InP capacity doubling again by end-2027 and a ≥$600M Guangzhi InP LOI tied to a China licence; Lumentum–AXT reservation; Dell'Oro +75% cloud optical revenue with 2028-delivery orders; Samsung buys 4 Rockley SiPh patents. Sweep: validates IQE/LITE InP scarcity; no peer contradiction.
- [[Research/2026-11-21 - MRVL LITE - Lumentum CEO on 115 Billion Marvell Deal - news]]: the Marvell–Lumentum combination is near-locked; LITE's standalone optical upside is traded for combined-entity exposure. Sweep: LITE Bear Case (contradicts standalone thesis); MRVL Risks (CEO key person) + Catalysts (proxy); COHR not addressed.

### 2026-11-23
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]]: Related Research only; co-packaged optics named among Vik's perf-per-watt levers (no data). Sweep: no peer contradiction.

### 2026-11-24
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]: Investor heuristics bullet (per-accelerator bandwidth model; laser self-supply split); cross-thesis sweep: LITE #2, COHR CLOSE (a), MRVL DSP leg contradict (direct targets, Log entries landed); SIVE, IQE validate — Investor heuristics + Related Research.

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: Related Research only (CPO timing skepticism, NPO sentiment; unconfirmed).

### 2026-11-26
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]: Investor heuristics bullet (floor-plus-option deals; CPO laser buyers). Cross-thesis: SIVE contradicted ('only listed ELS pure-play, no hyperscaler laser PO' — AAOI now holds a hyperscaler CPO laser contract; Tier B Log appended); IQE validated (InP laser demand); LITE not contradicted on available evidence (unnamed customer, 2028–29).

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Related Research. InP squeeze (Yuanjie CW laser shortfall, InnoLight ~80% Sumitomo substrate, chatter) validates the LITE/COHR InP-scarcity read; ASE CPO ~$500M 2027.
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]]: Related Research. Nvidia CPO engine assembly at SPIL since Q3 2026, 15X by 2027 — CPO earlier than 2028+ consensus; LITE/COHR/AAOI laser content supportive, yield unproven.

### 2026-12-03
- Refreshed: April-vintage body re-based to Dec 2026: LITE FQ1'27 $1.26B + Marvell 4.5x signing, COHR $2.37B/$20B LTA, FN FY26 $4.64B vs $5.39B est, IQE review closed/MACOM 19.8p, AAOI ~$1.0B FY26 at <30% GM, big-four capex ~$700-745B — sector view unchanged: laser-layer scarcity confirmed by prints, but its neutrality now rides on the MRVL close.

### 2026-12-08
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Related Research + Log. DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-11-30 - COHR MRVL LITE NVDA AAOI - Damnang If I Have to Pick Only One Optical Company - deep-dive]]: Related Research + Log. Coherent as the one optical pick — PhotonLink >$100M Mar-27 qtr, $250M/qtr by end-27, $20B scale-up contract ramp from early 2028; ~$868M Sep-qtr FCF burn vs $333M contract liabilities; Lumentum-under-Marvell supplier-neutrality risk
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]]: Related Research + Log. GlobalFoundries SiGe/SiPh booked through 2027 with ~10% 2027 price rise; TSMC interposer outsourcing to GF from 1H28; Soitec ~71% of GF SOI purchases; field claims of photonics designs moving TSMC→GF `[1×: field]`
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]]: Related Research + Log. Marvell/Credo 4QCY26 roundup — Lumentum value narrowed to micro-VCSEL/OCS co-design; Cloudlight risks shared transceiver customers (Innolight, Eopto, AAOI, Accelink) moving DSP sockets; Credo DSP > Ara; author short MRVL
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Related Research + Log. Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Related Research + Log. GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Related Research + Log. three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- Cross-thesis signal via [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]]: Related Research + Log. Merchant scale-up optics share assumption (COHR) contradicted at the margin by Marvell + Lumentum vertical bundling; Ayar–MediaTek COUPE tape-out keeps a merchant CPO path open.

### 2026-12-09
- Sector review: Separated bundled scale-up optics guidance from CPO penetration and merchant capture.

### 2026-12-12
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]]: Marvell: scale-up optics $1B annualised run rate in CY2027 from ~0 in 2026. Cross-thesis: supports copper-to-optics; challenges COHR merchant scale-up share (Marvell–Lumentum chips + lasers) and CRDO copper durability (mechanism only).

### 2026-12-21
- [[Research/2026-12-21 - MRVL Marvell - Lumentum Deal FTC Second Request and 3.2 Billion Break Fee - News]]: Anticipated FTC second request and outstanding China approval extend the Marvell–Lumentum deal timeline; the $3.2B break fee sits with Marvell, while Lumentum holders receive MRVL stock on close.

### 2026-12-23
- [[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]]: anonymous expert call (channel colour) — 2027 NPO shipments supply-capped at ~5M vs ~20M demand guidance, NVIDIA 5M order a multi-year master order; Lumentum leads OCS supply vs Coherent; AOI–AWS agreement described as non-binding; Tower 12-inch not yet in volume. Competitive dynamics paragraph added. Cross-thesis sweep: no peer assumption contradicted (IQE, SIVE unaffected; MRVL/AVGO not named).

### 2026-12-24
- [[Research/2026-12-24 - MRVL LITE - Marvell Lumentum 424B3 Prospectus Sets February 9 Votes - deep-dive]]: Related Research + Log (Tier B). Form 424(b)(3) (scoped extract) dates LITE/MRVL votes to 9 Feb 2027 with LITE majority-of-outstanding threshold (unvoted = against); deal economics unchanged. Sector analysis unchanged.

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: denser ASIC racks raise networking value per accelerator.

### 2026-12-30
- [[Research/2026-12-30 - MRVL - Optical Transceiver Prices Climb as DSP Supply Tightens with 1.6T Modules Reportedly Up to 30 Percent Higher - news]]: Reported increases in 800G and 1.6T transceiver prices amid DSP shortages. Updated §Competitive dynamics.

### 2027-01-01
- [[Research/2027-01-01 - MRVL AVGO - Broadcom Marvell AI Chip Shortage Pushes DSP Waits to Two Years - news]]: Advanced optical DSP waits extend as far as the end of 2028. Updated §Competitive dynamics.
