---
date: 2026-10-01
tags: [research, photonics, siph, lite, cohr, tsm, mrvl, avgo, nvda, form, 6857]
source: 'https://photoncap.net/p/the-silicon-photonics-foundry-layer'
source_type: deep-dive
propagated_to: [LITE, COHR, TSM, MRVL, AVGO, NVDA, FORM, 6857, AMAT, LRCX, KLA, 000660, SNDK, NBIS]
---

# The Silicon Photonics Foundry Layer: Who Can Actually Make a PIC

## Thesis Delta

Consensus assumes the AI optical bottleneck is lasers and transceiver ASPs (Lumentum/Coherent rationing, 1.6T module scarcity) and models TSMC photonics as ordinary merchant foundry capacity → this co-authored map implies the scarce asset through 2027 is **merchant PIC wafer starts plus Photonics-SOI substrates**, with CPO value accruing inside [[Theses/TSM - TSMC]] SoIC bonding slots rather than bare-wafer ASP, and with [[Theses/LITE - Lumentum]] / [[Theses/COHR - Coherent]] still the laser rationers sitting *beside* — not inside — the foundry layer. For the live book, that reframes [[Theses/NVDA - Nvidia]] CPO and [[Theses/MRVL - Marvell Technology]] / [[Theses/AVGO - Broadcom]] switch engines as packaging-and-test constrained (SoIC + optical probe), while pluggable/NPO volume keeps [[Theses/LITE - Lumentum]] CW/EML tightness and merchant foundry prepayments as the near-term pricing signal — not an undifferentiated “optics supercycle.”

## Summary

PhotonCap and Crack The Market (Ozeco) jointly map the silicon-photonics foundry layer that fabricates the photonic integrated circuits (PICs) sitting between lasers and AI optical links. The piece’s spine is simple: the optical transition is becoming consensus; the scarce asset is capacity to fabricate a PIC; the scarcer asset is the Photonics-SOI wafer that PIC sits on. Six companies fabricate datacom PICs at production scale as of September 2026. Three merchant names are already taking customer prepayments or cash-advance LTAs (Tower, STMicroelectronics, and — via substrate reservations — Soitec feeding them). One supplier, TSMC via COUPE/SoIC-X, is functionally quasi-captive: it fabricates for named CPO customers but monetises photonics inside its own 3DFabric bonding and optical-test flow rather than as bare merchant wafers. GlobalFoundries’ “largest pure-play SiPh foundry” claim no longer holds on revenue once Tower’s run-rate is put beside GF’s guide. STM, absent from most sell-side foundry maps, is a merchant PIC supplier at roughly Tower’s wafer-comparable scale and is signing the same prepayment behaviour PhotonCap earlier flagged at Tower.

Form factor, not process node, decides where value lands. Pluggables remain a merchant wafer market into which Tower, GF, STM and (from late 2027) UMC sell. Co-packaged optics is a captive packaging-slot market dominated by TSMC COUPE engines on Nvidia Quantum-X / Spectrum-X and Broadcom Tomahawk 6 Davisson. Near-packaged optics (NPO) is the contested middle — NewPhotonics already shipping laser-integrated Tower PICs for swappable engines — and the 400G-per-lane contest between CPO power and NPO serviceability is where much of 2028+ value allocation will be decided. Four merchant 300mm expansions (Tower Japan Arai + second fab, GF Malta/Singapore path, STM Crolles quadruple, UMC Singapore shells, with Samsung foundry service from 2027) land in a tight 2027–28 window. On the authors’ base-case die/wafer arithmetic, Tower’s Japan minimum alone can exceed industry 2030 SiPh wafer need — so the primary 2028 risk is **wafer ASP compression**, not fab shortage. Tower’s CFO already names selling price per wafer as the largest model sensitivity.

Beneath every expansion sits Soitec: ~95% of 300mm Photonics-SOI, FY27 Photonics-SOI guided 2.5–3× FY26, multi-year reservation agreements with eight of ~ten major customers. The chokepoint ranking from hardest to easiest to substitute is Photonics-SOI → InP epi/6-inch substrates → SoIC hybrid bond + engine optical test (CPO only) → merchant SiPh wafer starts → MOCVD tools. That ranking is the investment map: substrate monopoly first, laser/InP second (where Nvidia’s $2bn equity stakes and capacity rights into Coherent and Lumentum sit), CPO bonding/test third (TSMC + FormFactor/Advantest/Teradyne probe economics), merchant foundry prepayments fourth with a 2028 overbuild overhang, tools fifth.

Portfolio-relevant paypoints are explicit where the piece speaks. [[Theses/NVDA - Nvidia]] switch CPO engines are TSMC COUPE with external field-replaceable lasers; scale-up CPO beside GPU/XPU on CoWoS-class packaging is framed for ~2028 NVLink. [[Theses/AVGO - Broadcom]] Davisson puts COUPE engines on the package substrate. [[Theses/MRVL - Marvell Technology]] appears via Celestial AI as a named COUPE customer. [[Theses/LITE - Lumentum]] and [[Theses/COHR - Coherent]] remain the InP laser rationers — capacity-is-revenue — with LITE >50% EML share at 100G/200G and COHR doubling 6-inch InP capacity through end-2027; Nvidia could take all remaining Lumentum capacity per LITE’s CEO. Test adjacency: FormFactor guides 2026 CPO revenue to significantly exceed $20m; Advantest is developing high-volume SiPh test with OpenLight; Teradyne’s Photon 100 targets double-sided probe of hybrid-bonded engines — relevant to live-book [[Theses/6857 - Advantest]] as optical wafer/engine test ramps beside memory ATE. Neocloud / GPU-cloud names ([[Theses/NBIS - Nebius]], SPCX adjacency) are downstream demand for links, not foundry owners; the piece does not reprice them directly, but every AI optics unit still terminates in a PIC wafer start or a COUPE slot.

What the authors explicitly do *not* claim: that the foundry layer captures more stack value than lasers, or that today’s contracted revenue survives a 2022-style hyperscaler optics capex reset. The falsifiers are wafer ASP in 2028, 200mm→300mm requalification dual-sourcing away from Tower, CPO going captive faster than pluggables/NPO absorb merchant capacity, thinner-than-headline contract books, earlier Soitec second-source qualification (GlobalWafers), sticky InP rationing, and early TFLN/SiN displacing silicon modulators at 400G/lane.


Mechanically, a PIC is never a standalone product. Beside it sit an electronic IC (driver + TIA, sometimes folded into a 3nm DSP), a continuous-wave or EML indium-phosphide laser because silicon does not emit light, and fibre attach. Parallel SiPh modules (e.g. 1.6T DR8) can share two to four high-power CW lasers across eight lanes, whereas an EML-based DR8 needs eight 200G EMLs — the laser-count saving is why SiPh keeps winning parallel sockets even when EML holds in WDM FR4-style designs. That is also why the foundry map and the laser map must be read together: Tower’s PH18DA on-chip InP bond and NewPhotonics NPO engines pull laser yield inside the PIC gate, while GF’s SMART Photonics flip-chip path (generally available 2H27), STM’s un-lasered PIC100, and UMC leave CW attach with the module maker who still queues at Lumentum or Coherent.

Three 2026 regime changes, none of them “laser shortage” headlines, motivate the map. First, foundries and the substrate vendor started taking deposits for capacity that does not yet exist. Second, silicon photonics crossed roughly half of AI optics units in 2026 and is headed toward roughly 73–84% by 2030 depending on who wins 400G-per-lane modulation. Third, every major merchant foundry announced a 300mm SiPh expansion into the same 2027–28 landing window. The layer was not unknown — Tower and Soitec had already tripled, and PhotonCap had flagged foundry pricing before laser pricing in June — but it was unmapped: who can fabricate, on which PDK and wafer size, for which customers, at what disclosed scale, and what substrate/InP/epitaxy stack sits underneath. Missing maps produce mispricing: STM counted as a generic chip IDM rather than a Tower-scale merchant PIC supplier; GF still branded as largest pure-play after Tower’s run-rate overtook it; TSMC modelled as merchant SiPh wafer ASP when monetisation is SoIC slots.

## Framework / Mental Model

**1. Merchant vs captive by form factor (not by lithography).** A PIC waveguide is ~0.5 µm with finest features ~140 nm on 193 nm DUV — mature-node work on mostly-paid-for CMOS lines with photonics adders (modulator implants, Ge detectors, SiN, fibre trenches). EUV advantage does not decide the PIC foundry race. What does: whether the customer buys a **wafer** (pluggable / NPO module maker) or a **packaging slot** (CPO engine inside SoIC/3DFabric that cannot be reworked). Merchant = Tower, GF, STM, UMC (and Samsung service later). Quasi-captive = TSMC COUPE, sold only through TSMC’s bonding line even when the PIC itself is mature-node.

**2. Chokepoint ranking (substitutability × lead time).** (1) Soitec Photonics-SOI — no qualified 300mm second source, 6–12 month qualification, order book leads fabs ~1 year; (2) InP epi and 6-inch substrates — tight through 2027, balanced 2H28, now locked by foundries *and* laser makers; (3) SoIC hybrid bonding + engine-level optical test — CPO-only, non-reworkable, single advanced-packaging supplier class; (4) merchant SiPh wafer starts — tight today, four expansions 2027–28; (5) MOCVD tools (Aixtron ~90% opto epi) — unit-count constrained, eased by 6-inch G10 productivity.

**3. Prepayment as scarcity signal.** In semis, customers prepay for capacity that does not yet exist only when they believe it will not be there otherwise. Tower’s ~$290m single-quarter prepayments / ~$320m advances+deferred by June 2026, STM cash-advance LTAs, and Soitec multi-year Photonics-SOI reservations with 8/10 majors are the same mechanism at three layers. Pricing power sits where the deposit is taken — currently merchant foundry + substrate, with laser capacity rights (Nvidia into COHR/LITE) as the parallel rationing instrument.

**4. Wafer-comparable IDM adjustment.** STM headline SiPh/datacenter dollars are IDM bundles (PIC + BiCMOS EIC + MCU). Rough BOM-and-margin haircut: ~40–50% of ST’s SiPh line is PIC value, ~60–70% of that is merchant-foundry-equivalent → ~$0.6–0.8bn 2027 wafer-comparable vs headline ~$2bn. Maps that omit STM or treat the headline as wafer ASP mis-rank the merchant tier.

**5. Demand arithmetic (explicit assumptions).** LightCounting-path: AI optical modules ~36m (2025) → ~130m (2030); SiPh share 38% → up to ~84% (authors flag CIC/InnoLight prospectus ~73% as lower public series if 400G/lane goes EML). Base case: 2 PICs/module × ~1,000 known-good dies/300mm wafer → ~18k wpm industry in 2030 (range ~9–37k if die count or yield shifts). Compare to Tower Japan 20–25k wpm 300mm minimum alone.


**PDK lock-in and the 200→300mm requalification trap.** A process design kit is the foundry’s rulebook; porting a PIC across PDKs is a six-to-twelve-month redesign and module requalification. Tower’s installed customer base was built on 200mm PH18; growth is on 300mm PH45 at Arai. Every PDK change is a dual-source opportunity at GF, STM, or UMC. STM’s structural counter-advantage is the opposite: SiPh capacity at Crolles is “an increase in slicing” on fungible 300mm MCU/logic shells, so adds come without customer requal. That asymmetry is why Tower’s Japan programme is both the clearest contracted bull signal through 2027 and the clearest dual-source risk into 2028.

**Modulator physics as foundry sorting mechanism.** Silicon MZMs need large drive swing and fit GF’s 45nm monolithic Fotonix and Tower’s DSP-backed pluggable path (Tower×Coherent 420 Gb/s/lane demo). Micro-rings need less swing but thermal lock logic that is cheap at advanced nodes — which is why TSMC COUPE hybrid-bonds an advanced-node EIC onto the PIC and why Nvidia/Broadcom leading switch engines went COUPE rather than GF monolithic. Linear-drive NPO/CPO without DSP lean toward InP modulators (Tower PH18DA) or later TFLN. GF’s SCALE (50G/100G multi-wavelength rings, OCI MSA, detachable fibre, wafer-level optical test) is therefore read as chasing open scale-up engines and second-source custom buyers, not displacing TSMC’s switch engines. UMC’s combination of 300mm SiPh + separate TFLN line (Wavetek 150/200mm) + in-house packaging is the merchant package no peer offers today; silicon MZM and TFLN are expected to coexist at 400G/lane rather than instantly substitute.

## Evidence

### A. Foundry map — platform and model [1×: PhotonCap/Crack The Market, Sep 2026 disclosures]

| Supplier | Model | Wafer / platform | Form-factor exposure | SiPh scale signal |
|---|---|---|---|---|
| Tower | Merchant | 200mm PH18 (+PH18DA InP bond); 300mm PH45 → Arai Q4'27, 2nd JP fab Q4'28 | Pluggables + NPO (NewPhotonics); SiGe driver/TIA | ~$680m AR Q2'26 → ~$1bn Q4 aim; ~$1.3bn 2027 contracted; advances+deferred ~$320m Jun'26 [1×: Tower/PhotonCap] |
| GlobalFoundries | Merchant | 300mm Fotonix 45nm SOI monolithic (+bonded EIC option) | Pluggables primary; SCALE for OCI MSA scale-up; CPO “relatively small” by 2028 per GF | 2026 SiPh “more than double” from >$200m 2025 base; LOI ~$300m Commerce award [1×: GF/PhotonCap] |
| TSMC COUPE | Quasi-captive | Mature-node PIC + SoIC-X hybrid bond; CoWoS-class later for XPU scale-up | CPO switch engines 2026; GPU/XPU scale-up ~2028; pluggable bare-wafer sales unproven | No separate SiPh P&L; value in SoIC/packaging; 10–20% of $60–64bn capex bucket includes adv. packaging/test/mask/other [1×: TSMC AR/PhotonCap] |
| STMicroelectronics | Merchant IDM | 300mm PIC100 Crolles HVM since Q1'26; BiCMOS B55X EIC; STM32 MCU | Pluggables (800G/1.6T); CPO “ingredients” customer-driven, no timing | Sell-side SiPh ~$800m'26 / ~$2.0bn'27 / ~$2.5bn'28; wafer-equiv ~$0.6–0.8bn'27; datacenter raise to ~$1bn'26 / ~$2bn'27; book-to-bill ≫2 Comms [1×: STM/sell-side via PhotonCap] |
| UMC | Merchant (ramping) | iSiPP300 (imec license); SILITH 1.6T 200G/lane mass delivery Jul'26; TFLN at Wavetek | Pluggables; 400G/lane Si MZM + TFLN paths | Capex raised $1.5→$2.0bn Jul'26; SiPh wpm/revenue undisclosed; P4 Singapore late'27–early'28 [1×: UMC/PhotonCap] |
| Samsung Foundry | Entrant | 300mm SiPh (305nm top-Si per SemiVision/OFC'26 secondary) | Foundry service from 2027; in-house PIC wafer test still underway Sep'26 | Undisclosed [1×: SemiVision/Elec via PhotonCap] |

Blanks in source tables are gaps, not zeros. Below-tier: X-FAB XPH90 (NRE→product revenue 2027–28), Silterra, SMART Photonics (InP), Intel (longest volume record, little merchant traction), CanSemi (China 300mm trial, no named datacom customer). [1×: PhotonCap]

### B. Prepayments and scarcity signals

| Signal | Figure | Provenance |
|---|---|---|
| Tower customer advances + deferred revenue | ~$320m end-Jun'26 vs <$30m end-2025 | [1×: Tower via PhotonCap] |
| Tower single-quarter prepayments | ~$290m to reserve 2027 capacity | [1×: PhotonCap] |
| Tower 2027 SiPh contracted | ~$1.3bn; remainder capacity “spoken for” not all booked | [1×: Ellwanger/PhotonCap] |
| Tower company GM | ~30% Q2'26 vs ~22% YoY (not SiPh-split) | [1×: Tower] |
| STM LTAs | Customers asking 1–3y agreements locking capacity, volumes, pricing, cash advance | [1×: STM transcript via Investing.com/PhotonCap] |
| STM 2027 orders secured pre-June raise | >$1bn'26 and >$2bn'27 bookings; >half Q2 bookings for 2027; backlog 4.5–5 quarters | [1×: STM] |
| Soitec Photonics-SOI FY26 | Slightly above $100m (YE Mar'26) | [1×: Soitec] |
| Soitec FY27 Photonics-SOI guide | 2.5–3× FY26 → ~$250–300m; Q2 FY27 ~3× YoY (~$75m) | [1×: Soitec 2 Sep'26] |
| Soitec major-customer reservations | Multi-year CRAs with 8 of ~10 majors “within weeks”; prepaid book up to €1.1bn future sales at 31 Mar'26 | [1×: Soitec] |
| Soitec 300mm share | ~95% Photonics-SOI; ~80% SOI overall; Smart Cut ≈ entire SOI market | [1×: Ozeco/PhotonCap] |
| Soitec fab loading | ~50% vs 60–70% leverage band; “no expansion needed” as of FY26 — still absorbing 2027–28 foundry ramps | [1×: Soitec] |

### C. CPO / packaging / test (live-book adjacency)

| Item | Detail | Tag |
|---|---|---|
| Named COUPE CPO customers | Nvidia (Quantum-X Photonics, Spectrum-X engines), Broadcom (Tomahawk 6 Davisson), Ayar Labs, Marvell (Celestial) | [1×: PhotonCap disclosures] |
| Bond process | SoIC-X solder-free Cu–Cu; non-reworkable; known-good engines only (Nvidia) | [1×: TSMC/PhotonCap] |
| Today’s switch packaging | Substrate-level / module substrate (not yet CoWoS for volume switch engines); CoWoS-class for ultra-high-end + GPU scale-up later | [1×: PhotonCap] |
| Nvidia scale-up optics | CPO on NVLink ports planned ~2028 | [1×: PhotonCap] |
| FormFactor CPO | 2026 CPO revenue expected to “significantly exceed the $20 million level” | [1×: FORM Q2 transcript via Investing.com] |
| Advantest | High-volume SiPh test development with OpenLight | [1×: PhotonCap] |
| Teradyne | Photon 100 at OFC Mar'26; prior double-sided cell with ficonTEC for hybrid-bonded wafers | [1×: PhotonCap] |
| TrendForce CPO limits | Optical engine yield + advanced packaging capacity listed beside SiPh fab as CPO ramp limits | [web: trendforce via PhotonCap] |
| NPO complement | NewPhotonics volume shipments of laser-integrated Tower PICs from 17 Sep'26; 6.4T NPO chipsets 1H27 | [1×: Tower/NewPhotonics] |

### D. Laser / InP layer (LITE / COHR paypoints)

| Name | Capacity / share signal | Tag |
|---|---|---|
| Coherent InP | Output +80% YoY Jun qtr; doubles by end-Sep qtr and again by end-2027; mostly 6-inch (>4× die/wafer, ~½ cost/device); fabs Fremont, Sherman (first 6" ultra-high-power CPO lasers), Järfälla, Zurich | [1×: COHR via Ozeco/PhotonCap] |
| Lumentum | Two JP 4" fabs fully allocated; capacity ~+40% in three quarters; Greensboro native 6" first revenue early'28; >50% EML share 100G/200G | [1×: LITE] |
| Nvidia into both | $2bn equity each Mar'26 + multi-year purchase commitments + capacity rights; LITE CEO: Nvidia could take all remaining capacity | [1×: LITE/COHR/PhotonCap] |
| InP substrates | Sumitomo (target >2× capacity 2023–28), AXT (not yet 6", China mfg), JX, Freiberger | [1×: PhotonCap] |
| Epi | IQE multi-year min-commitment with Tower; VPEC; Aixtron ~90% MOCVD opto; 60–120 InP tools/yr guided post-Nvidia deals at €3–3.5m → €180–420m vs ~€100m 2025 base | [1×: Aixtron/IQE/PhotonCap] |
| Consensus timing | Light sources tight through 2027, balanced 2H28 | [1×: industry consensus via PhotonCap] |

Tower PH18DA bonds InP on-chip (NewPhotonics HVM) — pulls laser bottleneck inside foundry gate. GF (SMART Photonics flip-chip generally available 2H27), STM, and UMC leave CW laser attach with the module maker. [1×: PhotonCap]

### E. Capacity arithmetic 2026–28

| Cross-check | Result | Tag |
|---|---|---|
| Merchant SiPh revenue (Tower+GF+STM wafer-eq+UMC) | ~$1.5bn'26 → ~$2.8bn'27 | [est. PhotonCap] |
| GF slide SiPh wafer SAM | ~$0.7bn'26 → ~$6.5bn'32 — 2026 merchant booking already ~2× SAM (stale slide and/or lower PIC ASP definition) | [1×: GF slide via PhotonCap] |
| Tower Japan min | 20–25k wpm 300mm ≡ 45–56k 200mm-equivalent/mo | [1×: PhotonCap] |
| Soitec 2025 base | ~65k 8"-eq Photonics-SOI wafers/yr ≈ 5.4k/mo across *all* customers | [1×: Ozeco model] |
| Soitec FY27 run-rate path | Volumes ~triple → ~15–20k 8"-eq/mo by early'27; Japan-programme-equivalent by ~2028 if growth holds | [est. PhotonCap] |
| 2030 demand base case | ~110m SiPh modules × 2 PICs × ~1k KGD/wafer ≈ 18k wpm (9–37k sensitivity) | [est. PhotonCap from LightCounting path] |
| Implication | Tower Japan alone ≥ base-case 2030 industry need → **2028 overcapacity / ASP risk** unless PIC/module or die size rises at 3.2T | [1×: authors' conclusion] |

### F. Who designs into which fab (evidence grades D/A/I per source)

Tower has the broadest confirmed list (DustPhotonics, NewPhotonics, Credo PIC volume on 200mm — Credo FY27 optical target >$600m across DSP/PIC/ZeroFlap with two merchant 1.6T PIC wins for FY28). CPO names that started at GF (Ayar Labs; leading Nvidia/Broadcom edge) left for TSMC COUPE; GF’s remaining list reads pluggable + quantum. Chinese module leaders InnoLight (~1/5 of 2025 optical interconnect per CIC) and Eoptolink-like #2 use non-China PIC foundries exclusively in the mapped set — nationality rules would move module share before necessarily moving wafer geography. [1×: PhotonCap/CIC]

SiPh unit share: authors treat 84% by 2030 as upper bound needing silicon to hold next lane speed; CIC ends ~73% of datacom optical revenue if 400G/lane skews EML. Tower×Coherent silicon MZM passed 420 Gb/s/lane (Mar); Coherent also showed 400G differential EML; InnoLight showed 200G/lane TFLN — TFLN bonded on Si PIC still starts on a SiPh wafer. [1×: PhotonCap]

### G. Value capture by layer 2026–28 (authors' ranking)

| Tier | Names | Why |
|---|---|---|
| Highest / durable | Soitec | Single-source substrate, prepaid CRAs, loading headroom |
| High / time-limited | Tower, STM | Contracted'27 / LTAs, fat incremental GM; STM AWS concentration + post-2027 model flattening |
| Medium | GlobalFoundries | Scale + Commerce co-funding; mobile drag; lost CPO customers |
| Optionality | UMC, X-FAB, Samsung | Late ramps / specialty |
| Indirect (CPO path) | TSMC (SoIC→CoWoS), ASE/SPIL, Amkor, FORM/Advantest/Teradyne | Packaging + double-sided optical test |
| Parallel (not inside map) | LITE, COHR, Aixtron, IQE/VPEC, Sumitomo/AXT | Laser/InP/tool rationing at least as strong |

Scenario map: base-case demand overhang through 2027 → Soitec > Tower > STM > GF by signal quality. CPO acceleration → TSMC/OSAT/test, relative headwind Tower/GF. Capex reset → contracted Tower/STM cushion; UMC/X-FAB/Samsung hurt most; Soitec 50% load least exposed to overbuild. [1×: PhotonCap §15]


### H. Tower and STM operating detail (merchant leaders)

Tower Fab 7 runs above its 85% utilisation model; SiGe + SiPh growth is expected “all” on 300mm sometime between 2027 and mid-2028 per CEO Ellwanger. PH18→PH45 is a real port (new lithography/etch, waveguide/coupler/doping re-characterisation); most customers are expected to move at the 3.2T / 400G-per-lane tape-out boundary when a new PIC is required anyway. Bonded on-chip lasers need no active alignment and can be wafer-probed, but a bad laser cannot be swapped — unpublished laser yield multiplies into PIC yield — which is why switch CPO keeps external CW lasers field-replaceable. Q3 results versus a ~$520m company guide (November) are the next public check on whether the $1bn Q4 SiPh run-rate path is intact. [1×: Tower/PhotonCap]

STM optical was roughly $0.3bn in 2025 at above 40% gross margin; Comms Equipment & Computer Peripherals grew ~50% YoY in Q2 and is guided ~60% Q3 / ~90% Q4. Crolles targets 15,000 wpw and can go above; Crolles+Agrate can reach 20,000 300mm wpw before 2028 at full build-out; SiPh capacity planned to quadruple by 2027 with 2026 net capex at the high end of $2.0–2.2bn rebalanced toward optical interconnect. The tighter near-term gate is BiCMOS equipment (12–18 month lead times), plus a pocket of OSAT constraint. AWS multi-year multi-billion agreement (19 Feb 2026) with warrants on up to 24.8m shares at $28.38 vesting on purchase volumes covers PICs, EICs, MCUs and power together — sell-side has AWS ≤~30% of 2027 datacenter revenue with STM engaged across >80% of the AI optical ecosystem including Chinese AI datacentres via InnoLight and peers. Missing disclosures: laser sourcing (implies un-lasered PIC), CPO timing, and node. [1×: STM/PhotonCap]

### I. European specialty and second-source watchpoints

Europe owns one volume SiPh fab (STM Crolles), one volume Photonics-SOI supplier (Soitec), and 200mm specialty platforms (X-FAB with Ligentec SiN/TFLN, SMART Photonics InP) that serve low-loss / heterogeneous / high-mix markets rather than today’s pluggable volume. LightCounting has TFLN barely visible in 2026 and appearing from 2027 in DWDM — that is where Ligentec×X-FAB and UMC’s TFLN compete, not where Tower/GF earn today. Soitec second-source risk: Shin-Etsu (licensee since 1997, shareholder), Siltronic (2004), GlobalWafers (licence terminated 2025, shipping 300mm SOI, stated photonics intent). Ozeco model drifts Soitec share 95%→80% by 2030 on 6–12 month quals; the risk the piece flags is qualification during the 2027–28 capacity build bringing that drift forward to 2028. Lithium-niobate-on-insulator for beyond-1.6T is in development at Soitec as the bridge to TFLN substrates. [1×: Ozeco/PhotonCap]

## Contradiction Check

**Supports / sharpens (named targets):**
- [[Theses/NVDA - Nvidia]] CPO / optical interconnect narrative — piece confirms Quantum-X / Spectrum-X engines on TSMC COUPE with external replaceable lasers, and frames 2028 NVLink CPO as the CoWoS-adjacent scale-up wave. Does **not** claim Tower builds Nvidia switch PICs; NPO (NewPhotonics/Tower) is complementary for non-Nvidia switches/ASICs/operators today, competitive for scale-out ports at 400G/lane later. Challenges any thesis framing that treats “Nvidia optics” as a single merchant-wafer TAM.
- [[Theses/MRVL - Marvell Technology]] and [[Theses/AVGO - Broadcom]] — Celestial (MRVL) and Davisson (AVGO) as COUPE customers support packaging-slot scarcity (SoIC + optical probe) over generic SiPh wafer scarcity for switch CPO. Anchors to custom-silicon / switch interconnect assumptions rather than pluggable module ASP.
- [[Theses/LITE - Lumentum]] / [[Theses/COHR - Coherent]] — reinforces capacity-is-revenue and Nvidia capacity rights; places them as chokepoint #2 beside (not behind) foundries. Does **not** move laser pricing power into Tower/GF wafer ASP.
- [[Theses/TSM - TSMC]] — challenges “TSMC = merchant SiPh foundry” modelling; photonics monetisation is SoIC/3DFabric quasi-captive. Capex 10–20% advanced packaging/test/mask bucket is the P&L home, not a SiPh wafer line.
- [[Theses/6857 - Advantest]] / FormFactor adjacency — engine-level and double-sided optical probe as required CPO steps supports ATE/test content growth as bond yields multiply; soft support for test exposure if thesis carries SiPh/CPO optionality.
- Live neocloud / GPU-cloud ([[Theses/NBIS - Nebius]], SPCX) — only indirect: every deployed GPU cluster still terminates in pluggable, NPO, or CPO links that consume PIC wafers or COUPE slots. No direct foundry ownership claim.

**Challenges / open risks vs common bull framing:**
- Any “SiPh foundry shortage through 2030” framing is challenged by the 2028 four-expansion arithmetic and Tower-Japan ≥ industry base-case wpm — **ASP**, not starts, is the named risk (Tower CFO).
- Memory/semicap live book ([[Theses/000660 - SK Hynix]], [[Theses/SNDK - Sandisk]], [[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/KLA - KLA Corporation]]) is largely **orthogonal** here: Photonics-SOI and SiPh adders are not HBM/DRAM tooling; do not treat this note as HBM tightness confirmation. Soft adjacency only via shared advanced-packaging CapEx pools (CoWoS vs SoIC competition for TSMC packaging slots) and Advantest multi-business ATE.
- If a live thesis assumes STM is irrelevant to AI optics or that GF remains #1 pure-play SiPh, both are contradicted by the map.

**No live thesis — open questions the piece raises for watchlist names:** Soitec as the tighter monopoly than the foundry layer (no live Soitec thesis flagged in holdings); Tower Semiconductor as cleanest contracted merchant signal; whether NPO (serviceable) or CPO (power) wins 400G/lane scale-out — the contested middle that decides if 2028 merchant capacity is absorbed or stranded.


**Falsifier checklist (where the thesis breaks — use as monitoring list, not as conviction changes):**
1. **Wafer ASP 2028** — four 300mm merchant expansions + share-hungry UMC; if demand slope flattens, Tower’s ~8 points of GM expansion reverse. Watch Tower incremental GM and disclosed SiPh ASP commentary on Q3/Q4 prints.
2. **PDK dual-source** — PH18 customers requalifying onto GF/STM/UMC 300mm at 3.2T tape-outs. Watch second named UMC SiPh customer beyond SILITH before P4 ramp.
3. **CPO captive pull-forward** — if Rubin Ultra / Tomahawk 6 and 400G/lane scale-out skew hard to COUPE, and industry path toward ~two-thirds of 3.2T ports on CPO by 2030 arrives early, merchant 2028 starts strand. Watch Nvidia/Broadcom CPO attach rates versus NewPhotonics/Tower NPO design wins.
4. **Contract book quality** — Tower’s non-contracted “spoken for” third; GF unnamed SiPh customers; STM LTAs cancellable in a 2022-style optics reset. Prepaid capacity becomes overcapacity fastest on newest shells.
5. **Soitec monopoly duration** — GlobalWafers photonics qualification at any of the four merchants during build-out.
6. **InP slip** — if COHR 6-inch and LITE Greensboro slip, CW supply for SiPh pluggables stays Nvidia-rationed and merchant wafers ship dark. Tower–IQE min-commitment and PH18DA integration are the only foundry-level hedges mapped.
7. **TFLN/SiN early** — UMC TFLN modulator in production and hybrid PIC risk production Q2'27; GF Commerce-funded BTO/TFLN; if 400G/lane needs non-silicon modulators first, platform advantage shifts and 200mm specialty re-enters volume.
8. **Israel concentration** — Tower SiPh base remains Migdal HaEmek until Japan scales; management cites geopolitical neutrality as a Japan rationale.

None of the above is a status/conviction recommendation. They are the source’s own break conditions, recorded so `/sync` can attach monitoring language without inventing new thesis claims.

## Source Excerpts

> "The optical transition is consensus, the scarce asset is the capacity to fabricate the PIC, and the scarcer asset is the wafer it is fabricated on." — PhotonCap × Crack The Market executive framing.

> "Tower took $290m in a single quarter to reserve 2027 capacity. STMicroelectronics is signing long-term agreements with cash advances. Soitec is signing multi-year reservation agreements with eight of its roughly ten major Photonics-SOI customers." — scarcity-as-prepayment triad.

> "On our base-case arithmetic, Tower’s Japan programme alone exceeds the industry’s 2030 wafer requirement. The risk is therefore wafer pricing, not fab capacity." — 2028 falsifier.

> "CPO does not route through the merchant foundries. TSMC COUPE fabricates for Nvidia, Broadcom, Ayar Labs and Marvell (Celestial), and it only monetises inside TSMC’s own 3DFabric flow." — quasi-captive definition.

> "Our ranking, from hardest to substitute to easiest, is the substrate, InP lasers, SoIC bonding, merchant wafer starts and finally the epitaxy tools." — chokepoint stack.

> "Nvidia put $2bn of equity into each [Coherent and Lumentum] in March 2026 with multi-year purchase commitments and capacity rights. Lumentum’s CEO said Nvidia could take all remaining capacity." — laser-layer rationing parallel to foundry prepayments.

