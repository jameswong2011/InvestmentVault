---
date: 2026-10-20
tags: [research, Optical-Networking-Photonics, Custom-Silicon-Networking, CRDO, ALAB, LITE, COHR, IQE, MRVL, NVDA, 2454, microVCSEL, microLED, ALC, SRMO, OCP-2026]
sector: Optical Networking & Photonics
ticker: CRDO
source: 'https://daily.semidoped.com/p/new-episode-microvcsels-vs-microleds'
source_type: video-transcript
title: '🎙️ NEW EPISODE: MicroVCSELs vs MicroLEDs, a MicroExplainer'
publication: Semi Doped
author: 'Austin Lyons (Chipstrat) and Vik Sekar (Vik''s Newsletter / Semi Exponent)'
source_words: 6076
propagated_to: ['CRDO', 'ALAB', 'LITE', 'COHR', 'IQE', 'MRVL', 'NVDA', '2454']
---

# 🎙️ NEW EPISODE: MicroVCSELs vs MicroLEDs, a MicroExplainer

## Thesis Delta

Consensus coming out of OCP 2026 (the show-floor read Vik describes, and the "capitulation" framing in [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]) treats [[Theses/CRDO - Credo Technology]]'s first active light cable (ALC) shipping on micro-VCSELs as "microLED is dead" and as a write-off of the ~$92M Hyperlume buy; this Semi Doped explainer implies something narrower and more useful: the micro-emitter market is re-segmenting **by reach band**, not picking a single winner. Micro-VCSELs (GaAs, 850/1060 nm, ~50 m, 25–50 Gbps/lane) take the 5–50 m pluggable scale-up gap between copper (~7 m at 224G) and InP lasers, while microLEDs (GaN, ~420 nm, ~5 m, 3–5 Gbps/lane) retreat to in-tray "scale-in", where GaN's high band gap makes them heat-insensitive. The investable consequence the market has not separated: once the ALC emitter is a commodity GaAs VCSEL built on 8-inch wafers with a phone-scale supply chain, Credo's ALC moat has to live in the SerDes/gearbox, spare-lane management and system reliability ("ZeroFlap" extended to light), not in proprietary emitter IP. The same carve-out diverts part of the scale-up optical volume that the InP-scarcity theses ([[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]]) currently price as incremental InP laser demand toward GaAs VCSEL supply, where LITE (1060 nm VCSELs), COHR (high-speed VCSELs, Face ID) and [[Theses/IQE - IQE]] (GaAs VCSEL epi) all have seats. Flag only: no conviction or status change; no registered → HIGH/LOW/CLOSE trigger fires on this source alone.

Conviction-trigger touches (ingest identifies, `/sync` writes): CRDO Insight #4 ("copper short-reach is a bridge whose asymptote optics can reset") gains a named mechanism: Credo itself is building the optical lane that compresses its own AEC TAM beyond ~7 m, so the falsifier "AEC content per rack still rising at 448G" now has an internal competitor. CRDO → LOW clause "optical gross margin compresses below 64% on mix" is the clause to watch if ALC economics depend on bought-in GaAs VCSEL arrays. [[Theses/COHR - Coherent]] Outstanding Question "does VCSEL-based CPO/NPO ship at a workable datarate, or chase 200G PAM4-on-VCSEL?" is touched: Vik says demos run at "like 25 or 26", deliberately below the ~50G capability, consistent with the vault's 32G/64G NRZ optimum. Mental-model triggers for a later `/sync`: Industry-Semis #8 (architecture transition remaps the bottleneck: InP scarcity pushes the 5–50 m band onto GaAs), Industry-Semis #1 (emerging bottleneck → substitution, InP shortage creates the opening for a non-InP emitter), Industry-Semis #2 (qualification gate: VCSELs already have datacom deployment history, microLEDs do not), Generalist [G-10] base rates (VCSELs shipped in billions of phones vs microLED never deployed in data communications), Generalist [G-13] expectations (price embeds "microLED dead" sentiment; the mispriced variable is who captures ALC emitter value).

## Summary

The episode is a post-OCP "micro-explainer" by Austin Lyons (Chipstrat) and Vik Sekar (Vik's Newsletter, Semi Exponent), recorded the week of the 2026 OCP Global Summit. Its hook is Credo CEO Bill Brennan's early keynote: Credo had bought a microLED interconnect startup (rendered "Hyperloom" in the transcript; Hyperlume in earlier vault notes) for about $92M, yet its first active light cable uses micro-VCSELs, justified "for the sake of reach". Vik reports that this triggered a show-floor consensus that micro-VCSELs are the future and microLEDs are finished; both hosts push back on that reading. Credo frames the category as "micro-emitters", OCP launched a Short Reach Micro-emitter Optics (SRMO) workstream, and Credo's own booth did not yet show a micro-VCSEL cable carrying live electrical data, only microLED hardware. Vik's verdict is that the industry "has at least for the near term chosen a path of micro-VCSELs", but that the question "is not by any way settled".

The structural argument is a reach-gap map. Copper beyond about 7 m at 224G is "already pushing it", with PAM6 under study to extend it. InP lasers can go thousands of kilometres but are scarce (3-inch wafers, struggling to 6-inch) and overkill inside a data centre. Scale-up domains are being pushed beyond one rack (Ian Buck's NVL576 picture at OCP showed eight racks joined with co-packaged optics), creating a 5–50 m band where "you could do other things" than CPO/NPO with InP. Micro-emitters target that band. Austin places Credo's product logic in the same frame: AECs extended copper reach with DSP plus a little power, but each speed generation shrinks copper reach, leaving a portfolio gap between passive copper, AEC, ALC and traditional optics.

The physics section explains why microLEDs struggle in that band. A microLED is a GaN p-n diode emitting near 420 nm (blue) by spontaneous emission: no threshold ("the dimmer switch"), uncorrelated photons, wide emission angle, and a broad linewidth of roughly ±10% (about 400–440 nm). Broad linewidth produces chromatic dispersion: different wavelengths travel at different speeds, so pulses smear in time and adjacent bits overlap, a penalty that grows with distance (Vik's marathon-vs-100 m analogy). MicroLEDs are also slow to switch, so the result is about 3–5 Gbps per lane at ~5 m. Reaching a 1 Tbps link takes roughly 300 parallel lanes, each needing a lens to capture the fanned-out light into its own fibre. Vik calls that "doable", but the industry dislikes the coupling and fibre count.

Micro-VCSELs (vertical-cavity surface-emitting lasers) sit in between. They are GaAs lasers emitting vertically from the wafer surface, use stimulated emission (no light until a threshold, then coherent "marching" photons), and therefore have a narrower linewidth that delays dispersion. They are built on 8-inch GaAs wafers on the same supply chain as phone power amplifiers and Face ID, and already have a datacom deployment history. Publicised reach is ~50 m at 50 Gbps per lane "easily", with 100–200G discussed but hard; demos run at 25–26G because running slow helps. Wavelength choice is 850 nm (incumbent multimode) or 1060 nm (Lumentum, Coherent). Austin adds Brennan's reliability argument: put 55 emitters in a 50-lane array and switch to spares on failure. Vik corrects that this is a property of any "wide and slow" design, not micro-VCSELs specifically. The hosts close on where microLEDs survive: scale-in inside the server tray, a few feet of hot, hard-to-service space where GaN's high band gap makes emission insensitive to temperature. Micro-VCSELs may later move into NPO (seen at the Astera Labs booth) and eventually CPO, but Credo's first product is pluggable.

## Framework / Mental Model

**Name:** "Wide and slow" micro-emitter reach-band map (hosts' framing; Credo's "micro-emitter" category).

**Components.**

| Component | Definition | How the episode applies it |
|---|---|---|
| Fast-and-narrow | Few lanes, each pushed to 200G-plus (InP lasers, re-timed SerDes) | Overkill and InP-constrained for 5–50 m; the default for long reach |
| Wide-and-slow | Many parallel lanes at 3–50 Gbps each, aggregated to link rate | Shared by microLED and micro-VCSEL; enables spare-lane redundancy |
| Emission physics | Spontaneous (LED, no threshold, broad linewidth) vs stimulated (laser, threshold, narrow linewidth) | Linewidth sets dispersion and therefore reach × rate |
| Material system | GaN (high band gap, ~420 nm, heat-insensitive), GaAs (8-inch, abundant, 850/1060 nm), InP (scarce, long reach) | Material sets supply-chain risk and thermal fit |
| Reach band | ≤~1 m in-tray scale-in; ~5 m microLED; ≤~7 m copper at 224G; ≤~50 m micro-VCSEL; km InP | Each emitter gets the band where it is the cheapest adequate option |
| Form factor | Pluggable ALC → NPO → CPO | Micro-VCSEL starts pluggable (Credo), NPO next (Astera booth) |

**Methodology.** For a given link, first fix the reach band, then the thermal environment, then supply availability. Choose the cheapest emitter whose linewidth × switching speed clears the reach at a lane rate the electrical side can drive without re-timing. The spare-lane count follows from lane count, so reliability is an architecture choice rather than an emitter property. Applied here: 5–50 m pluggable scale-up → micro-VCSEL; in-tray hot zone → microLED; over 50 m or highest per-lane rate → InP.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Credo microLED acquisition (Hyperlume, transcript "Hyperloom") | ~$92M | [1×: Semi Doped transcript] |
| Credo first ALC emitter | micro-VCSEL, pluggable | [1×: Semi Doped transcript] |
| Copper reach limit at 224G | beyond ~7 m "already pushing it" | [1×: Semi Doped transcript] |
| Target micro-emitter reach band | ~5 m to ~50 m | [1×: Semi Doped transcript] |
| Nvidia NVL576 (OCP keynote image) | 8 racks linked with CPO | [1×: Semi Doped transcript] |
| microLED material / wavelength | GaN, ~420 nm (blue) | [1×: Semi Doped transcript] |
| microLED spectral width | ~400–440 nm, "about 10%" | [1×: Semi Doped transcript] |
| microLED lane rate / reach | ~3–5 Gbps at ~5 m | [1×: Semi Doped transcript] |
| Lanes for 1 Tbps via microLED | ~300 | [1×: Semi Doped transcript] |
| micro-VCSEL material / wafer size | GaAs, 8-inch (vs InP 3-inch → 6-inch) | [1×: Semi Doped transcript] |
| micro-VCSEL wavelengths | 850 nm (incumbent); 1060 nm (Lumentum, Coherent) | [1×: Semi Doped transcript] |
| micro-VCSEL reach | ~50 m publicised | [1×: Semi Doped transcript] |
| micro-VCSEL lane rate | 50 Gbps "easily"; 100–200G discussed, hard; demos at ~25–26G | [1×: Semi Doped transcript] |
| micro-VCSEL vs microLED data rate | ~10× | [1×: Semi Doped transcript] |
| Spare-lane example (Brennan) | 55 emitters for 50 lanes | [1×: Semi Doped transcript] |
| Reach extension by micro-VCSEL vs copper | ~7 m → ~50 m | [1×: Semi Doped transcript] |
| OCP workstream | Short Reach Micro-emitter Optics (SRMO) | [1×: Semi Doped transcript] |
| Other microLED programs named | Avicena; Microsoft + MediaTek (Mosaic); Marvell + Mojo Vision | [1×: Semi Doped transcript] |
| micro-VCSEL NPO | shown at Astera Labs booth | [1×: Semi Doped transcript] |
| Credo booth status | no live micro-VCSEL electrical-data cable; microLED hardware shown | [1×: Semi Doped transcript] |

Cross-reference (prior vault sources, not this episode): Credo stated 30 m ALC reach on the 1 Sep FQ1 FY27 call with first ALC revenue in FY2028 [transcript, via [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]]].

## Contradiction Check

[[Theses/CRDO - Credo Technology]] (draft, low). The episode **challenges** the optionality framing carried from [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]] and [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]. Those notes treated microLED ALC as a live slow-and-wide option whose physics objection (dispersion) was solved and whose remaining question was cost. Credo has instead moved the first product to micro-VCSEL for reach. It also **supports and sharpens** Key Non-consensus Insight #4 (copper short-reach is a bridge). The 5–50 m band the hosts describe is exactly where AEC runs out, and Credo is now the vendor pre-building the optical replacement. Net read: Credo keeps the customer and socket if ALC wins, but the emitter is now merchant GaAs. That lowers the IP moat on ALC relative to the microLED story and makes optical gross margin (the → LOW clause at <64%) the variable to track at the 2 Dec print. A counter-point the thesis should hold onto: Vik says Credo has not abandoned microLED. Credo branded the category "micro-emitter", and microLED may return for scale-in, so the ~$92M is not cleanly written off.

[[Theses/ALAB - Astera Labs]] (draft, low). Micro-VCSEL NPO at the Astera booth is a new data point for Insight #3 (cadence lead, not standard ownership). It shows Astera following the same emitter as Credo, so near-packaged optics does not differentiate either vendor. No conviction trigger is touched: the triggers are Scorpio share, qual conversion and customer concentration.

[[Theses/LITE - Lumentum]] (active, high) and [[Theses/COHR - Coherent]] (draft, medium). This **challenges at the margin** the InP-scarcity Non-consensus Insight in both theses. That insight implicitly assumes incremental scale-up optics are InP lasers; the episode's whole premise is that the 5–50 m band can be served without InP because InP is short. Both firms are hedged: Lumentum's §Business Model lists 1060 nm VCSELs for scale-up, and Coherent's PhotonLink includes "a multimode socketed CPO built on COHR's high-speed VCSELs". The question for `/sync` is mix, not direction. For COHR, the episode partly answers the Outstanding Question on VCSEL datarate: industry demos run near 25G, consistent with the vault's 32G/64G NRZ optimum, and against 200G PAM4-on-VCSEL.

[[Theses/IQE - IQE]] (active, medium). This **supports** the §Business Model line on short-reach data-centre VCSEL epiwafers and the US GaAs VCSEL footprint. It adds an AI-scale-up demand vector to a GaAs franchise the thesis currently frames mostly through the Apple/Lumentum 3D-sensing anchor. It **challenges** the datacom microLED partnership, which loses its nearest-term AI application to VCSELs and survives only in scale-in. No conviction trigger is registered for this; flag only.

[[Theses/MRVL - Marvell Technology]] (active, medium; held). Marvell's microLED path via Mojo Vision now has a short-reach peer (Credo) pivoting away. This is colour for the existing Mojo / fiber-array bottleneck notes, not a change to the DSP/LPO Insights.

[[Theses/NVDA - Nvidia]] (active, high; held). The NVL576 eight-rack CPO image confirms Nvidia's chosen scale-up optics is CPO on InP-class lasers. Merchant micro-emitter ALCs are an alternative for non-Nvidia scale-up rather than a threat to NVLink. No trigger touched.

[[Theses/2454 - MediaTek]] (draft, medium). Microsoft–MediaTek Mosaic is named as a microLED program. That is a weak read-through that its interconnect optionality sits on the side of the debate the market just marked down; no trigger touched.

Honest overall read: this is an explainer, so most of its value is mechanism and taxonomy rather than new data. The one load-bearing new fact is Credo's micro-VCSEL first product, already in the vault via the 19 Oct IA recap. The incremental contribution is the reach-band and materials framing that turns "microLED dead" into "GaAs captures 5–50 m; GaN keeps scale-in."

## Source Excerpts

> Vik: "Credo bought Hyperloom, a microLED interconnect startup. Then at OCP this week, Credo's first active light cable turned out to use micro-VCSELs. Why buy one technology and pick the other for your first product?"

> Vik: "Copper beyond 7 meters at 224 gig is about already pushing it... So there is a reach between say 5 meters and 50 meters where there's a lot of applications you could do other things."

> Vik: "right now we can only send about, I don't know, maybe three to five gigabit per second on a cable of 5 meter reach... The LEDs can't go faster inherently, and they don't have reach. So, both ways."

> Vik: "You can build them on 8-inch wafers. So it's not like indium phosphide, you're limited to 3-inch and now people are struggling to get to 6-inch."

> Vik: "the publicized reach at least now is 50 meters... it can do data rates of 50 gigabit per second easily... they all run it at like 25 or 26 or something. You don't even have to run it at its capability and that has its benefits."

> Austin: "if you're going to use, let's say, 50 of them, why not have 55 of them in there and have some spares?" Vik replied that this "is not really a feature that is specific to micro-VCSELs. It's just wide but slow."

> Vik: "even Credo's booth did not actually have a cable that was showing electrical data on micro-VCSELs... I don't think that we are done with microLEDs or it's dead or anything like that."

> Vik: "MicroLEDs are still good for one fundamental reason that I think a lot of the discussion misses is that they're extremely heat insensitive... one of those applications is scale-in where you use optics within the tray."
