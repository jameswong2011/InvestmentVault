---
date: 2026-11-11
tags: [research, deep-dive, Optical-Networking, npo, cpo, external-laser, interconnect, TEL, COHR, LITE, SIVE, MRVL, NVDA, AVGO, TSEM, FORM, 6515, 2383, CRDO]
sector: Optical Networking & Photonics
ticker: TEL
source: 'https://tspasemiconductor.substack.com/p/the-last-electrical-inches-why-near'
source_type: deep-dive
title: 'The Last Electrical Inches: Why Near-Package Optics Is Becoming Critical to AI Infrastructure'
publication: SEMIVISION
propagated_to: [NVDA, AVGO, LITE, COHR, SIVE, MRVL, TSEM, FORM, 6515, 2383, CRDO]
---

# The Last Electrical Inches — Near-Package Optics (SEMIVISION)

## Thesis Delta

Consensus treats near-package optics (NPO) as a waystation on a linear pluggable → NPO → CPO road, and frames the investable optics question as CPO timing plus who owns the laser and the engine ([[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]], [[Theses/AVGO - Broadcom]], [[Theses/NVDA - Nvidia]]). SEMIVISION's 11 Nov 2026 piece implies something different. NPO solves a separate problem, which is how much electrical reach you can remove while keeping the ASIC, optical engine and laser as separately testable, replaceable parts. If that is right, the new value pool is the detachable interface itself: the 224G–448G-capable socket, the compression and retention hardware, and the cold-plate integration. That layer belongs to connector houses such as TE Connectivity (TEL, no vault thesis), not to laser or DSP vendors. The piece also restates the serviceability case for external-laser (ELS/ELSFP) NPO over integrated-laser NPO, which supports the ELS leg in [[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]] and [[Theses/SIVE - Sivers Semiconductors]]. It also supports COHR's 'CPO/NPO content-parity' Non-consensus Insight, because optical content lands under either acronym. Read this as an engineering frame, not market evidence. It has no volumes, customers, dates or prices, and it reads as TE-aligned content (it names TE products throughout and ends with a call to action for TE's NPO Socket Design Guide). Flag only: it touches no registered → HIGH/LOW/CLOSE trigger, and conviction and status are unchanged.

## Summary

SEMIVISION (a Taiwan semiconductor Substack; free post, about 2,350 words, published 11 Nov 2026 at 01:38 UTC, which is 12:38 AEDT) argues that AI networking is breaking an old design assumption. That assumption is that high-speed electrical signals can cross a long stretch of PCB before they are turned into light. As switch bandwidth moves from 51.2T toward 102.4T and beyond, and electrical lanes go from 200/224G toward 448G-class signalling, the hard problem is no longer how much traffic the switch ASIC can process. It is how efficiently that traffic can get out of the package and reach an optical interface. For a decade the industry extended copper with lower-loss PCB materials, better SerDes, retimers, DSPs and better connector geometry. Each step costs power, money and complexity, and every transition between the ASIC and the optical engine uses up part of a shrinking channel budget. So the goal is shifting from making long electrical links work better to removing the electrical distance altogether. That is why improved pluggables, linear pluggable optics (LPO), NPO and CPO are all being developed at once.

The core claim is that NPO is not a half-finished CPO. CPO cuts electrical reach to the minimum and gives the best bandwidth density and interconnect power. But it fuses the switch ASIC, substrate, optical engines, fibre interfaces and thermal system into one assembly. That makes repair harder and makes each failure more costly. NPO puts the optical engines millimetres to centimetres from the ASIC but outside its package. That removes most of the long PCB channel while keeping assembly, qualification and replacement separate. The author calls this a valuable 'service boundary' between processor and optics. NPO therefore answers its own optimisation question, and for operators serviceability can matter as much as raw bandwidth density.

The piece then works through NPO as a design space with four coupled constraints. (1) Laser placement. Silicon cannot emit light efficiently, so III-V lasers are still required. They can sit externally, sending continuous-wave light over fibre from a cooler location; TE's pluggable ELSFP is the example. Or they can be integrated next to the engine, which gives better density but exposes the laser's efficiency, wavelength stability and lifetime to the ASIC's heat. (2) Signal integrity becomes mechanical engineering. At 224G–448G, package escape, BGA balls, connector transitions, vias and even a small contact stub cause loss, reflection and crosstalk, so connector geometry becomes channel geometry. (3) Compression, tolerance and warpage. A dense socket with thousands of terminals needs large aggregate force and micron-level flatness, so PCB warpage turns into an electrical-margin problem. (4) Thermal. Power delivery, heat removal, signal escape, optical engines and fibre routing all compete for the same 3-D volume around the ASIC, and cold plates and compression hardware merge into one mechanical assembly.

The economic argument comes in the reliability section. The author proposes judging each component on two questions: how often it fails, and how much of the system it takes down when it does (its 'blast radius'). External lasers and socketed engines can be swapped without scrapping the ASIC. Deeper integration puts a larger and more expensive assembly at risk of replacement. The same logic runs back into the factory, as known-good-device screening, photonic test, fibre alignment, and rework before final assembly. 'Serviceability begins in the factory, not only in the field.' NPO's competitiveness therefore depends on qualified yield, assembly cost, repairability and system availability, not only on watts per bit. The author does not expect one winning architecture. Pluggables stay where reach is manageable and field swaps matter. NPO wins where channels must shrink but modularity must survive. CPO wins where maximum density justifies tight coupling. The piece ends on TE. Its xLGA and dual-compression sockets are presented as part of the electrical channel and the serviceable boundary, and NPO as a way for TE to help define how advanced optics are assembled, qualified and maintained, beyond selling more connector content.

## Framework / Mental Model

**Blast-radius serviceability frame for optics placement.** The source offers a reusable way to compare pluggable, NPO and CPO without starting from watts per bit.

| Axis | Pluggable (front panel) | NPO (near-package, outside ASIC package) | CPO (in or adjacent to package) |
|---|---|---|---|
| Electrical reach ASIC → optics | Long PCB channel | Millimetres to centimetres | Minimum; inside or beside the package |
| Equalisation / retimer burden | Highest | Reduced | Lowest |
| Bandwidth density / interconnect power | Lowest | Intermediate | Best |
| Service boundary | Per-port swap | Socketed engine and (if external) laser swappable without the ASIC | Engines, fibre and ASIC tied into one assembly |
| Failure blast radius | One port | One engine or laser | Larger, higher-value assembly |
| Manufacturing / qualification | Fully separable | Separable via detachable interface; rework possible | Known-good-device critical; late defects costly |
| Where it fits (author) | Manageable reach, simple field replacement | Channel must shrink, modularity must survive | Maximum density justifies tight coupling |

**Method.** For any architecture, (1) state the electrical channel budget at the target lane rate (224G today, 448G next), (2) ask how much reach the architecture removes, (3) score reliability on both failure frequency *and* blast radius, (4) cost in factory yield and rework, not just field repair, and (5) check that the electrical, mechanical, thermal and optical constraints hold *together*. The author's rule is that a connector that is electrically excellent but mechanically stressful, or an engine that is easy to service but over its channel budget, fails as a system.

**Laser-placement sub-frame.** External-laser NPO gives thermal isolation and a replaceable source, at the cost of more fibre routing, coupling loss and connectors. Integrated-laser NPO gives density and less laser distribution, at the cost of laser lifetime and wavelength stability that depend on local cooling. 'Neither architecture eliminates complexity. Instead, each distributes it differently.'

**Coupling chain (the source's causal loop).** PCB warpage → contact compression → contact geometry → impedance → return loss → channel margin. In this chain a mechanical tolerance shows up as an electrical failure.

## Evidence

| Item | Data point | Tag |
|---|---|---|
| Switch bandwidth trajectory | 51.2T → 102.4T and beyond | [1×: SEMIVISION] |
| Electrical lane trajectory | 200/224G today → future 448G-class | [1×: SEMIVISION] |
| NPO electrical reach | Optical engines 'millimetres to centimetres' from ASIC (no exact figure) | [1×: SEMIVISION] |
| Huawei Hi-ONE NPO comparison (vault) | ~5 cm electrical hop at 7.2T (36×200G) | [1×: leiphone.com, via vault note 2026-10-01] |
| Per-terminal compression | ~15 gram-force per terminal | [1×: SEMIVISION citing TE engineering analysis] |
| Single-interface terminal count (example) | 768 terminals | [1×: SEMIVISION / TE] |
| Total compression for 768-terminal interface | ~11.5 kg-force (15 gf × 768 = 11.52 kgf, arithmetic consistent) | [1×: SEMIVISION / TE] |
| Multiple connectors around one ASIC | 'Aggregate force can become substantial'; no count given. Illustration only: eight such interfaces ≈ 92 kgf | [est.] |
| TE xLGA pitch | 0.6 mm | [1×: SEMIVISION / TE] |
| xLGA vertical working range | ~70 μm total, ~35 μm per side | [1×: SEMIVISION / TE] |
| Mating-surface flatness and tilt guidance | ~40 μm per side | [1×: SEMIVISION / TE] |
| Implied tolerance tension | 40 μm per side flatness and tilt budget vs ~35 μm per side working range, so the flatness budget alone roughly matches the compliance window | [est.] |
| Socket / compression-hardware material rating | Continuous operation around 105°C | [1×: SEMIVISION / TE] |
| TE products named | ELSFP pluggable external laser source; dual-compression NPO socket; xLGA socket; NPO Socket Design Guide | [1×: SEMIVISION] |
| Volumes, customers, ASPs, dates | None disclosed | — |
| Disclosure | No sponsorship statement in the text; TE-centric framing and closing CTA to TE's design guide | [1×: SEMIVISION] |

## Contradiction Check

- **[[Theses/COHR - Coherent]] (Non-consensus Insight 'CPO/NPO content-parity means COHR wins the copper→optics conversion regardless of which acronym standardizes').** Supports. SEMIVISION's 'no single architecture' conclusion is the engineering basis for content-parity. The optical content (SiPh PIC, ELS, high-power CW) lands whether the attach point is CPO or NPO, and the piece says the market will run pluggable, NPO and CPO side by side. It also adds a nuance to the 'CPO timing is the wrong axis' variant. If NPO's selling point is serviceability, the falsifier 'cross-vendor CPO push-out' matters less, because an NPO-first scale-up still ships COHR content. COHR's own socketed 6.4T CPO with its own ELS fits the 'detachable boundary' frame closely. No → HIGH/LOW trigger is touched (the triggers are GM, OCF and hyperscaler laser qualification).
- **[[Theses/LITE - Lumentum]] (Insight 'SiPh foundry buildout is paradoxically bullish for InP lasers', and the ELS/CW scarcity line in the Sep 2026 valuation-bucket update).** Supports the external-laser leg. The source restates that silicon cannot lase and that external-laser NPO is the serviceable, thermally isolated option. That matches IA's OCP 2026 read of integrated-laser NPO as a reliability trap (four cold-spare lasers) in [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]. The challenge is that the article names TE's ELSFP as the example of a pluggable external laser source. In the module layer, the cage, connector and replaceability may be owned by connector houses, with LITE selling CW die or sub-assemblies. The ELSFP cost stack in [[Research/2026-07-25 - AEVA AXTI Stranded InP SOA ELSFP Math - deep-dive]] already put the CM take at about 12% and the residual laser-vendor GM at about 51% on the DFB path. This piece does not change that split, but it is a reminder that the 'ELS module' is not automatically laser-vendor value. Low materiality; no trigger touched.
- **[[Theses/SIVE - Sivers Semiconductors]] (Insight 'only listed pure-play on the External Light Source tier').** Mildly supportive in direction, because serviceable external-laser NPO is the architecture that needs DFB arrays. It does nothing for the → HIGH clause, which needs a hyperscaler-named CPO ELS qualification and Photonics run-rate of SEK 200M+. The article names no laser die supplier. Still flag only.
- **[[Theses/MRVL - Marvell Technology]] and [[Theses/NVDA - Nvidia]] (scale-up NPO/CPO roadmaps).** Consistent with the Open CPX MSA (Coherent, Marvell, Molex) socketed-NPO frame in [[Research/2026-10-01 - MRVL NVDA - Huawei Hi-ONE NPO Ascend 960 Open CPX - deep-dive]], and with Damnang's read that the Rubin Ultra supply chain is preparing an NPO configuration for maintainability in [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]. Neither thesis rests on NPO-vs-CPO, so there is no change. For MRVL, a socket-defined NPO standard keeps the merchant optical-engine and DSP seat open.
- **[[Theses/AVGO - Broadcom]] (Tomahawk 6 at 102.4T and the CPO roadmap).** The piece's 102.4T bandwidth step is the Tomahawk 6 generation. The serviceability argument is the standard bear point against switch-level CPO lock-in (Bailly), but the source gives no deployment data. Neutral.
- **[[Theses/TSEM - Tower Semiconductor]] (management view that XPO/NPO ramps before CPO, with more channels and higher photonic content).** Supports the sequencing. A modular NPO with separately qualified engines also suits a merchant PIC foundry more than TSMC COUPE's logic-coupled CPO, but this is inference; the piece does not discuss foundries.
- **[[Theses/FORM - FormFactor]] (photonic test as a path-agnostic toll).** Supports. The source's 'known-good-device strategies, photonics-specific testing and precise fibre alignment' and 'discovering a defective optical engine late … considerably more expensive' match Damnang's point that socketed NPO grows optical-engine test, socket-contact test and wide-temperature test. No trigger touched.
- **[[Theses/6515 - WinWay Technology]] (Insight 'the test socket re-rates with AI chip power, not units').** Adjacent analogy, not direct evidence. WinWay sells *test* sockets, not production NPO sockets. But the source's claim that at 224G+ a socket's contact geometry, compression and thermal design *are* the electrical channel is the same mechanism behind WinWay's thermal-socket moat. If production NPO sockets become a product category, they are a possible new adjacency, and socket-contact test is new test content. Speculative; no trigger touched.
- **[[Theses/2383 - Elite Material]] (Insight #4, content-per-server compounding on board count, layer count and material grade) and [[Theses/CRDO - Credo Technology]] (copper short-reach as a bridge).** Mild challenge at the margin. The source's premise is that the industry is *giving up* on extending long PCB channels with better laminates and retimers, and is shortening the channel instead. On a switch board, NPO removes the long ASIC→front-panel trace that justifies M8/M9-grade laminate and retimers. This is bounded: the ASIC board, power delivery and the rest of the rack still need high-grade CCL, and the source names 'controlled cable and twinax connections' as alternative short-reach paths, which is CRDO-adjacent. For [[Theses/CRDO - Credo Technology]] this matches the existing variant that copper reach roughly halves each speed generation. Neither is a trigger touch.
- **[[Sectors/Optical Networking & Photonics]] (open question 'are transitional architectures (LPO, NPO) a multi-year deployment category or a 12–18 month bridge?').** The source argues firmly for 'multi-year category' on serviceability and manufacturing grounds, but with no deployment numbers. The honest read is that it is low-signal on timing and higher-signal on *where value sits* (the interface layer).
- **Source-quality discount.** Every hard figure is a TE product spec (15 gf, 768 terminals, 0.6 mm, 70 μm, 40 μm, 105°C), and the piece ends with a TE call to action. Treat it as vendor-aligned engineering education. Its mechanisms are sound and match independent vault sources (IA, Damnang, LeiPhone), but its conclusion that 'socket and interconnect technologies may become essential enabling layers' is the sponsor's thesis and should not be treated as an independent market read.
- **Mental-model triggers (for /sync).** [[Industry - Semiconductors]] 'architecture transition remaps the bottleneck' fires: at 224G–448G the bottleneck moves from SerDes reach to the mechanical-thermal-electrical interface, so value may move to a non-semiconductor connector layer the semis framework usually ignores. [[Lens - Value Layer Monopoly]] is a hypothesis to test, not a verdict. If the detachable NPO interface becomes a qualified, per-platform spec-in (like test sockets), it could become a toll layer. There is no evidence of concentration yet, and Open CPX-style standardisation argues against monopoly rents.

## Source Excerpts

> "The challenge is no longer simply how much traffic a switch ASIC can process, but how efficiently that traffic can escape the package and reach an optical interface."

> "NPO should therefore not be understood simply as an incomplete version of CPO. Rather, it addresses a different optimization problem: how much electrical reach can be eliminated while preserving practical manufacturing, testing, repair and upgrade paths?"

> "Laser placement becomes a thermal, reliability, mechanical and serviceability decision rather than merely an optical design choice."

> "In NPO systems, mechanical geometry becomes signal-integrity geometry."

> "At approximately 15 gram-force per terminal, an interface with 768 terminals requires roughly 11.5 kg-force of total compression."

> "TE's 0.6 mm-pitch xLGA implementation has a typical vertical working range of approximately 70 μm, or about 35 μm per side. Its design guidance also calls for mating-surface flatness and tilt control on the order of 40 μm per side."

> "Warpage is therefore no longer exclusively a mechanical reliability or packaging-yield concern. It can become an electrical performance constraint."

> "Reliability must therefore be evaluated through two questions: how frequently a component fails, and how much of the system is affected when it does."

> "Serviceability begins in the factory, not only in the field."

> "For TE, NPO therefore represents more than an opportunity to supply additional connector content. It offers a role in defining the infrastructure that allows advanced optical architectures to be assembled, qualified and maintained at scale."
