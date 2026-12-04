---
date: 2026-11-24
tags: [research, deep-dive, Photonic-Metrology, silicon-photonics, cpo, npo, photonic-test, known-good-optical-engine, ficonTEC, HTSI, FORM, 6857, AEHR, TER, LITE, COHR, TSM]
sector: Photonic Metrology
ticker: FORM
source: 'https://tspasemiconductor.substack.com/p/from-lab-to-fab-how-ficontec-and'
source_type: deep-dive
title: 'From Lab to Fab: How ficonTEC and HTSI Are Scaling Silicon Photonics Testing for the AI Era'
publication: SEMIVISION
propagated_to: [FORM, '6857', AEHR, TER, LITE, COHR, TSM]
---

# From Lab to Fab — ficonTEC and HTSI Scale Silicon Photonics Testing (SEMIVISION)

## Thesis Delta

The vault's current map of photonic test, set out in [[Sectors/Photonic Metrology]], files ficonTEC as a packaging-stage alignment vendor that is "not directly competitive with AEHR or FORM". [[Theses/FORM - FormFactor]] Insight #4 goes further and calls FORM "the only credible candidate" to own wafer-level CPO optical test. Consensus on the Street is similar: it treats electro-optical wafer probe as a FORM/Advantest (with TEL TRITON) cell and treats ficonTEC as a fibre-attach supplier. This SEMIVISION piece (24 Nov 2026) describes something else. ficonTEC now sells a 300 mm **double-sided** wafer-level electro-optical test platform (INS-2 / WLT-D2), a refreshed **single-sided** 300 mm wafer-level platform for photonic foundries (WLT-S2), and a die-level known-good-optical-engine tester (INS-3 / DLT-D1). It says sales volumes of both INS systems are rising. On 16 Nov 2026 it moved final assembly, factory acceptance and field engineering to Hermes Testing Solutions (HTSI) in Hsinchu so it can ramp in Taiwan. If that holds, the vault should read the optical-probe and prober layer as contested, with a well-funded private specialist inside steps 3 and 5 of the AEHR seven-step SiPh test chain. It should not read that layer as a FORM default. The piece is also mildly **positive** for the ATE incumbents ([[Theses/6857 - Advantest]], [[Theses/TER - Teradyne]]). ficonTEC explicitly plugs into existing ATE rather than replacing it, so tester sockets stay with the incumbents while the optical-access layer fragments. No pre-registered conviction trigger is touched. This is a flag for /sync and a challenge to an Insight, not a status event.

## Summary

SEMIVISION is a Taiwan-based semiconductor Substack. This is a free, public post of about 2,260 words, sent 24 Nov 2026 at 01:53 UTC (12:53 AEDT). It argues that silicon photonics has moved past the "does it work" stage and into the "can it be made in the millions" stage. AI infrastructure is pushing optical interconnect closer to the processor through near-packaged optics (NPO) and co-packaged optics (CPO), because electrical interconnects are hitting limits on bandwidth density, signal integrity and power. The author's core claim is that the binding constraint is no longer optical performance. It is the ability to make millions of optical devices with consistent performance, acceptable yield and competitive cost, and automated photonic test is the step that makes that possible. The news hook is the 16 Nov 2026 expansion of the ficonTEC–HTSI partnership. HTSI's Hsinchu operation takes on final equipment assembly, factory acceptance testing (FAT), system integration, installation and local engineering support. ficonTEC keeps core system design, process technology development and global application engineering. The stated rationale is that Taiwanese customers need production-capable optical test equipment now, not demonstrations, and that local assembly shortens deployment, qualification and ramp response.

The analytical core is the explanation of why photonic test differs from conventional semiconductor test. A photonic integrated circuit (PIC) combines electrical and optical functions, so a full test must cover light transmission, optical coupling, modulation and photodetection as well as electrical behaviour. The author organises this into four measurement domains (O–O, O–E, E–O, E–E). He stresses that these are measurement types, not sequential process steps, and may recur at several points in the flow. The hard part is combining them inside an automated production cell. On that frame the piece places two ficonTEC products at the two stages it treats as most important. **INS-2** is wafer-level electro-optical test after the photonic IC and electronic IC have been joined. In some 2.5D/3D integration architectures the electrical and optical interfaces sit on opposite faces of the wafer, which conventional electrical probers cannot handle. The WLT-D2 platform probes electrically from the top and aligns optically from below on 300 mm wafers, with a special chuck, precision positioning, automated handling, machine vision and a six-axis optical alignment system. **INS-3** is die-level test of singulated optical engines before they are attached to high-value processors, switch ASICs or advanced packages. The DLT-D1 combines high-frequency electrical probing with precision optical alignment, covers DC through high-speed electro-optical measurement, handles devices automatically and supports up to three parallel test heads connected to ATE or dedicated instruments.

The economic argument repeats the known-good-die logic for optics. Wafer-level test avoids "adding expensive manufacturing value to components that will ultimately fail qualification". Die-level test finds bad optical engines before downstream assembly, where a late discovery is much more expensive. Throughout, the author stresses the production metrics a lab tool does not need: stable throughput, repeatable optical coupling, uptime, consistency across lots, units per hour (UPH) and calibration stability. Optical alignment and cleanliness add sources of variance that electrical probing does not have; "a minor change in optical coupling conditions can affect measured insertion loss or receiver performance". That is the stated case for local engineering support. HTSI builds a feedback loop between how tools behave in the factory and how ficonTEC develops them.

The final third widens to ficonTEC's portfolio strategy. The pieces are (1) single-sided wafer-level test (WLT-S2) with grating-coupler and edge-coupler access, integrated with standard ATE, which the author calls an increasingly standardised foundry-level approach; (2) automated assembly and test for 800G/1.6T pluggable modules, with the point that pluggables remain central to AI data-centre build-outs even as CPO draws attention; (3) external laser source (ELS) assembly and test, covering output power, wavelength stability, E-O characteristics and reliability, which the piece calls a growing category because many CPO designs move the laser off-package for thermal and serviceability reasons; and (4) a joined-up wafer → die → module test flow with shared software and data management, sold across foundries, OSATs, contract manufacturers and OEMs. The closing claim is that the next competitive advantage in silicon photonics "will not come from optical performance alone" but from testing, assembling, qualifying and manufacturing at scale. The piece contains no revenue, unit, customer-name, pricing or throughput figures. "Sales volumes are increasing" is ficonTEC's own claim, passed on without numbers.

## Framework / Mental Model

**Four-domain photonic test taxonomy plus a stage map.** The source gives a reusable way to break any photonic test flow into what is measured (domains) and where it is measured (insertion stage). It is useful for working out which vendor captures which slice.

| Measurement domain | What it characterises | Typical parameters named |
|---|---|---|
| O–O (optical-to-optical) | Passive light path | Optical transmission, insertion loss, polarisation behaviour, wavelength-dependent performance |
| O–E (optical-to-electrical) | Receive side | Photodetector responsivity, receiver characteristics, conversion bandwidth |
| E–O (electrical-to-optical) | Transmit side | Modulator performance, optical signal quality, E-to-O conversion |
| E–E (electrical-to-electrical) | Supporting electronics | Continuity, leakage, control circuitry |

**How to apply it.** The domains are not process steps. Each insertion point uses some subset of them, so each stage needs a tool that can deliver the right mix of electrical contact and optical access together and automatically. The source's stage map, with the ficonTEC platform it positions at each stage:

| Insertion stage | Access geometry | ficonTEC platform | Primary buyer |
|---|---|---|---|
| PIC wafer (foundry) | Single-sided: electrical and optical from the same face (grating / edge couplers) | WLT-S2 | Photonic foundries |
| EIC-PIC wafer after 2.5D/3D integration | Double-sided: electrical from top, optical from bottom | INS-2 / WLT-D2 | Foundries, advanced packaging |
| Singulated optical engine (KGOE) | Die-level, double-sided capable, high-frequency E + optical alignment | INS-3 / DLT-D1 | OSATs, optical engine makers |
| Pluggable module (800G/1.6T) | Module-level assembly and functional test | Assembly and test lines | CMs / module makers |
| External laser source | Module-level laser characterisation and reliability | ELS assembly and test | Laser / ELS suppliers |

The diagnostic question this frame raises for the book is which stage each listed vendor wins and whether the stage is ATE-attached. When the optical-access layer sits on top of an incumbent tester, value splits: the tester stays with Advantest/Teradyne, while the prober, handler, fibre alignment and optical instruments become contested ground between FORM (with TEL), ficonTEC, MPI and others. When a stage needs a dedicated optical instrument, the ATE share falls.

## Evidence

| Item | Data point | Tag |
|---|---|---|
| Partnership expansion announced | 16 Nov 2026 (ficonTEC, Germany; Hermes Testing Solutions Inc., Taiwan) | [1×: SEMIVISION] |
| HTSI scope | Final equipment assembly, FAT, system integration, installation, local engineering support, from Hsinchu | [1×: SEMIVISION] |
| ficonTEC retained scope | Core system design, process technology development, global application engineering | [1×: SEMIVISION] |
| INS-2 / INS-3 demand | Sales volumes "increasing", demand "continuing to accelerate" (no units or revenue given) | [1×: ficonTEC via SEMIVISION] |
| WLT-D2 wafer size | 300 mm | [1×: SEMIVISION] |
| WLT-D2 access geometry | Electrical probing from top, optical alignment and test from bottom | [1×: SEMIVISION] |
| WLT-D2 alignment axes | Six-axis optical alignment system | [1×: SEMIVISION] |
| WLT-D2 ATE posture | Integrates with established semiconductor ATE; does not replace testers | [1×: SEMIVISION] |
| DLT-D1 parallelism | Up to 3 parallel test heads, connected to ATE or dedicated instruments | [1×: SEMIVISION] |
| DLT-D1 measurement range | DC electrical through high-speed electro-optical | [1×: SEMIVISION] |
| WLT-S2 access | Same-side electrical + optical; grating couplers and edge-coupled structures | [1×: SEMIVISION] |
| Pluggable generations cited | 800G and 1.6T modules | [1×: SEMIVISION] |
| Measurement domains | 4 (O–O, O–E, E–O, E–E) | [1×: SEMIVISION] |
| Production metrics stressed | UPH, availability, repeatable coupling, calibration stability | [1×: SEMIVISION] |
| ficonTEC growth (vault prior) | "Reportedly" 30%+ annually | [1×: vault Photonic Metrology sector note, unsourced] |
| Vault prior on PIC wafer test time | Up to 12 hours per 12-inch PIC wafer (PIC portion) | [1×: SEMIVISION/TSPA, via vault note 2026-07-27] |
| Revenue, ASP, customers, throughput, market size | None disclosed | — |
| Disclosure | No sponsorship statement; the piece reads as ficonTEC-sourced product education built around a partnership press release | [1×: SEMIVISION] |

## Contradiction Check

- **[[Theses/FORM - FormFactor]] (Insight #4, "Optical test consolidation window is 2026-2028, and FORM is the only sub-scale incumbent positioned to consolidate"; Structural force #3, "No probe-card vendor has scale capability today… FORM is the only credible candidate").** **Challenges.** This is the most direct contradiction. ficonTEC is not a probe-card vendor, but WLT-D2 and WLT-S2 are 300 mm wafer-level electro-optical probing platforms with their own alignment systems, built to sit alongside ATE. That is the cell FORM's optical probe card plus TEL/FORM prober is meant to own. The double-sided geometry matters most. For EIC-PIC stacks with optical access from the back face, a probe-card-plus-standard-prober design cannot reach the optics, and ficonTEC is positioning exactly there. This does not show that ficonTEC is winning sockets; the piece names no customers. It does weaken the "only credible candidate" wording, and it weakens the Bull Case step that has CPO/optical test consolidation "begin in 2027 with FORM either organic or via $300-500M acquisition". A specialist already shipping at volume would raise the price of that acquisition or reduce the need for it. Note also that ficonTEC is a possible target for FORM, which keeps the M&A branch open. No FORM conviction trigger is touched, since those triggers are HBM/Technoprobe-based.
- **[[Sectors/Photonic Metrology]] (§Adjacent equipment: ficonTEC "Not directly competitive with AEHR or FORM… Used downstream of wafer test, at packaging stage"; Key question #3, "Does CPO architecture shift test value from wafer-level (AEHR/FORM) to integration-level (ficonTEC, Fabrinet)?").** **Challenges the premise of the framing.** The source shows ficonTEC moving *upstream* into wafer-level test, not waiting for value to move down to integration. Key question #3 therefore offers a false choice between wafer-level and integration-level, because one vendor now competes at both. /sync should consider moving ficonTEC from "adjacent" to "competitor at steps 3 and 5" in the sector map. That is an edit for /sync or the user, not for this ingest.
- **[[Theses/AEHR - Aehr Test Systems]] (§SiPh test value chain table; step 5 "Singulated die test (pre-bond)" lists Quantifi Photonics, ficonTEC and in-house tooling at ~8-12% of SiPh test value; AEHR "adjacent via DiePak, sub-dominant").** **Mostly neutral to mildly supportive.** INS-2/INS-3 are functional electro-optical test, not high-temperature, multi-hour, wafer-level burn-in. Nothing in the piece describes thermal-stress soak, so AEHR's step 4 (WLBI) is unchallenged. The source does confirm ficonTEC's step-5 position and adds a step-3 presence. That marginally lowers the chance that AEHR extends DiePak into die-level optical-engine test. The supportive reading is that the whole known-good-optical-engine logic ("defects after expensive downstream assembly") is the same economics that makes WLBI mandatory in the CPO bull case. AEHR → LOW clause (b) (Advantest or Teradyne announcing a WLBI-capable platform partnership) is **not touched**: ficonTEC is neither, and the product is not burn-in. AEHR → HIGH (SiPh customer $10M+ systems order before end-CY2026) is not touched.
- **[[Theses/6857 - Advantest]] (open question added 2026-10-16, "Is the SiPh production cell Advantest's socket or FormFactor's?"; [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]]).** **Mildly supportive of the ATE leg, and it complicates the question.** ficonTEC's design choice of "rather than replacing conventional semiconductor testers… integrates specialized photonic probing and alignment capabilities into existing ATE environments" leaves the V93000 tester socket intact whichever optical prober wins. The question becomes three-way at the prober layer (FORM/TEL TRITON vs ficonTEC vs others), while the tester socket stays Advantest-weighted. Per [[Research/2026-07-27 - FORM Advantest CPO HVM Testing Bottleneck - deep-dive]], the "rack-and-stack instrumentation" gap is the part Advantest wants to close. DLT-D1's option to connect to "dedicated test instrumentation" instead of ATE is the leak to watch. No 6857 trigger is touched, since those are HBM-based.
- **[[Theses/TER - Teradyne]] (Insight #3, "CPO test is a 2026-2028 capacity step-function captured almost entirely by Teradyne via Quantifi Photonics + UltraFLEXplus").** **Challenges "almost entirely".** The ATE-agnostic ficonTEC platforms make the optical front end a shared layer that can feed either Teradyne or Advantest testers. That weakens any idea that Quantifi gives Teradyne a lock on the optical cell. Quantifi (instrument cards) and ficonTEC (alignment/probing hardware) do overlap at die-level optical-engine test (AEHR table step 5). No TER trigger is touched.
- **[[Theses/LITE - Lumentum]] and [[Theses/COHR - Coherent]] (vault records them as ficonTEC customers per [[Sectors/Photonic Metrology]]).** Neutral. The piece names no customers. The pluggable 800G/1.6T and ELS test lines are the parts that apply to LITE/COHR volume, and the claim that pluggables "remain critical" agrees with the vault's "no single architecture" reading in [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]].
- **[[Theses/TSM - Taiwan Semiconductor]] (COUPE / SiPh platform).** Weakly supportive of the Taiwan-centric industrialisation story: local FAT and engineering in Hsinchu exists because Taiwanese foundries and OSATs are where volume qualification is happening. There is nothing TSM-specific, and the piece does not name TSMC.
- **Source-quality discount.** Every product claim is ficonTEC's own positioning, and the only hard numbers are product specs (300 mm, six-axis, three heads). "Sales volumes are increasing" is unquantified, and the piece has no throughput or test-time figures, which are what decide cost of test against FORM/TEL or in-house cells. Treat it as vendor-aligned trade education. Its *direction* (ficonTEC moving upstream into wafer-level E-O test; ATE-attached architecture) is signal. Its *magnitude* is unknown. Mental Models #19 applies: an "accelerating demand" claim is not a demand measurement.
- **Mental-model triggers (for /sync).** (1) [[Industry - Semiconductors]] #8, "Architecture transitions remap the bottleneck location", fires. 2.5D/3D EIC-PIC integration with opposite-face optical access creates a *new* test geometry, and new geometries are where incumbents' install-base advantage counts least. That favours a specialist entrant over the probe-card incumbent at this insertion. (2) [[Industry - Semiconductors]] #2, "Qualification-gate monopolies", is held as a hypothesis to test. The FORM bull case assumes optical probe becomes a qualification-gated monopoly built on FORM's electrical install base. A credible, shipping alternative at the same insertion is the disconfirming case to watch, and grade-adjusted share data (who is qualified at which 300 mm SiPh line) would settle it. (3) [[Lens - Value Layer Monopoly]] §2 disqualifier, "credible challenger at the layer". For the optical-probe layer this is now a live candidate disqualifier against FORM, not a verdict. (4) [[Generalist - Overview]] base-rate check. Partnership press releases about "growing sales" from private equipment vendors have weak predictive value for market share, so do not raise ficonTEC's standing beyond "credible contender" without customer or throughput evidence.

## Source Excerpts

> "Yet the industry's biggest challenge is no longer simply demonstrating that silicon photonics works. The next step is manufacturing millions of reliable optical devices with consistent performance, acceptable yields, and competitive production costs."

> "Under the expanded collaboration, HTSI will leverage its Hsinchu operations to provide final equipment assembly, factory acceptance testing, system integration, installation, and local engineering support. ficonTEC will continue to provide core system design, process technology development, and global application engineering."

> "According to ficonTEC, sales volumes for both systems are increasing, with demand continuing to accelerate as customers prepare for the transition from engineering development toward scalable manufacturing."

> "In certain 2.5D and 3D integration architectures, the electrical and optical interfaces are positioned on opposite sides of the wafer. Conventional electrical wafer probers are not designed to provide simultaneous high-precision optical access from the opposite side."

> "Rather than replacing conventional semiconductor testers, ficonTEC's approach integrates specialized photonic probing and alignment capabilities into existing ATE environments."

> "The DLT-D1 is designed for automated device handling and can support up to three parallel test heads connected to ATE or dedicated test instrumentation."

> "A device that requires extensive manual intervention may be technically measurable but economically difficult to manufacture in large quantities."

> "A minor change in optical coupling conditions can affect measured insertion loss or receiver performance."

> "As PIC manufacturing expands, single-sided wafer-level testing is becoming an increasingly important standardized approach for foundry-level photonic device characterization."

> "The next competitive advantage in silicon photonics will not come from optical performance alone. It will also come from the ability to test, assemble, qualify, and manufacture photonic devices reliably at scale."

## Open Questions for /sync and Follow-up

- What is the throughput (wafers per hour or UPH) and per-wafer test time of WLT-D2 against the FORM/TEL TRITON + V93000 cell, given the vault's prior of up to 12 hours for a 12-inch PIC wafer? Cost of test, not capability, decides the socket.
- Which 300 mm SiPh lines (TSMC COUPE, GlobalFoundries/AMF, Tower, ASE/SPIL, Amkor) have qualified INS-2 or WLT-S2? None are named in the piece.
- Does ficonTEC's ATE integration favour one tester family? If WLT-D2 is co-qualified with V93000, that supports 6857; if with UltraFLEX, it supports TER's Quantifi story.
- Does HTSI's Taiwan assembly lower ficonTEC's cost base enough to price below FORM optical probe cards plus a prober at the die-level insertion?
- Does the vault's "reportedly 30%+ annual growth" figure for ficonTEC have a primary source? It is currently untagged in the sector note.
