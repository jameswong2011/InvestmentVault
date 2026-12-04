---
date: 2026-11-06
tags: [research, Semiconductors, Optical-Networking, slow-and-wide, microLED, CRDO, MRVL, AVGO, NVDA, TSM, AIXA, LITE]
sector: Optical Networking & Photonics
ticker: CRDO
source: 'https://irrationalanalysis.substack.com/p/avicena-deep-dive'
source_type: deep-dive
propagated_to: [CRDO, MRVL, AVGO, NVDA, TSM, AIXA, LITE]
---

# Avicena Deep-Dive (Irrational Analysis)

## Thesis Delta

Consensus, including the vault's own sector read after OCP 2026, treats microLED (uLED) optical interconnect as the loser of the slow-and-wide contest: Credo's first active light cable shipped on micro-VCSELs, uLED was pushed back to in-tray scale-in, and Irrational Analysis (IA) itself had spent most of 2026 calling Avicena close to fraudulent after a 'garbage' OFC demo. IA's 6 Nov deep-dive, written after 6–7 hours with 15+ Avicena staff across three days under a double NDA, reverses that view on the engineering (an October 2026 epi unit passing 1e-12 pre-FEC BER on 325–335 of 340 lanes, sub-10 ns total link latency, ±5–7 µm fibre-alignment tolerance, a 0.2 pJ/bit transmitter demo at 8 Gbps per LED) and relocates the whole contest onto a single commercial variable that consensus has not priced: fibre count and fibre cost, where uLED needs roughly 6x the fibres of a 25.78G micro-VCSEL cable for the same 1.6T, offset only if Avicena's custom low-layer-count GRIN or GRIN plastic fibre works at volume. For [[Theses/CRDO - Credo Technology]] this is a named, dated competitive threat to the 5–10 m active-light-cable band rather than a confirmation that micro-VCSEL has already won, with IA giving Avicena a 70% chance of reaching 10 m and naming H2 2027 sample quotes at 1K/10K/100K/1M volumes as the arbiter; it also hardens the 1.6T copper reach ceiling at ~5 m (Credo, Broadcom and Marvell all reportedly failing 6 m), which bears on CRDO Insight #4 and the → LOW clause on optical gross margin. Flag only: no conviction or status change, and no registered → HIGH/LOW/CLOSE trigger fires on this source alone.

## Summary

Irrational Analysis, an engineer-investor with disclosed heavy semiconductor positions, published a free ~9,250-word deep-dive on Avicena, the private uLED interconnect start-up, on 6 Nov 2026 (US time; 7 Nov Sydney). The piece is explicitly framed as a reversal: IA describes having been 'virulently anti-uLED', having attacked Avicena by name several times, and having walked past its OFC 2026 booth without speaking to anyone because the demo looked like garbage. IA is under NDA with Avicena twice, sent a private draft to the company for written approval before publishing, and states that Avicena could dispute content and request removals but could not change IA's opinions; IA and IA's employer have no commercial or financial engagement with Avicena at the time of writing. Several slides were redacted at Avicena's request (custom fibre index profiles, the inner-FEC code dimensions, lane counts, fibre-cost claims, the AOC preliminary datasheet), and the text-only extract we work from loses the eye diagrams and plots IA annotates, so many judgements survive only as IA's verdicts and every figure below is single-source.

The argument has four movements. First, a long teaching section explains why IA's priors were wrong, all of which stem from IA's own background (never worked on a SerDes below 53G NRZ, never on an analogue SerDes, never on multimode fibre, never on a link where chromatic or modal dispersion matters, never on a system reliant on a single light FEC). The key insight is that a 2–4 Gbps analogue, clock-forwarded SerDes with a capacitor-based CTLE and one or two analogue DFE taps strips out nearly every source of asynchronous noise and inductive coupling that makes 224G DSP/ADC SerDes so hard, so electrical crosstalk, which IA had planned to spend half an hour 'torching' Avicena over, was dismantled by an Avicena engineer within five minutes. Second, IA walks through the Avicena system as it exists: GaN-class LEDs grown on Avicena's own Aixtron MOCVD reactor, die-to-wafer bonded onto a TSMC N12 logic wafer, wafer-level replicated lenses, a test vehicle that still uses wire bonds instead of its TSVs, current-mode drivers, poor first-generation photodiodes that next generation replaces with TSMC co-designed silicon PDs, and a light BCH inner FEC striped across a very large number of clock-forwarded lanes.

Third, IA presents the measured results that drove the reversal. A summer-2026 evaluation kit at 3 Gbps per LED passed 1e-12 pre-FEC BER on about 85% of 340 lanes (and visibly degraded when people bumped the table, a reminder that optics are vibration-sensitive), and a mid-October unit with new epi passed on 98.5% of active lanes (95.6% if ten defective-off LEDs are counted). The failing lanes are mostly manufacturing and assembly defects or optical crosstalk from the forwarded-clock LED, not electrical crosstalk. IA's chronology is the investment-relevant fact: garbage in ~Feb 2026, ~85% in summer, 95–98% by October, with the step attributed to moving from multi-project wafers to single-design runs that finally gave wafer-level uniformity data. Fourth, IA turns to product and market: the first product is a gearboxed 1.6T active optical cable targeting 10 m; the longer-term prizes are 'IO-squared' direct drive (LEDs printed directly onto a leading-edge TSMC logic wafer, with the CEO claiming 400 Tbps from 20 mm² of die area) and a secret optical-waveguide package that IA says would make Lightmatter's executives' heads explode.

The commercial section is where the piece earns its place in the vault. IA's physics frame is a clean trade: uLED is incoherent light, so it is largely immune to mode partition noise but severely hurt by chromatic dispersion; micro-VCSEL is coherent, so it is largely immune to chromatic dispersion but severely hurt by mode partition noise and modal effects, which forces it onto expensive many-layer GRIN OM3 or better fibre while uLED can use cheaper custom GRIN glass fibre or even plastic. The consequence is that micro-VCSEL holds an intrinsic reach advantage (20 m easily, perhaps 30 m), while uLED holds a potential fibre-cost advantage that it needs, because at 4.25 Gbps per LED it needs ~384 fibres against ~64 for a 25.78G micro-VCSEL 1.6T cable. Copper AEC owns ≤5 m. IA concludes that Avicena must hit 10 m and make its cheaper custom fibre work to be commercially viable, that a 7 m product would be too narrow because Credo would simply 'scale, bundle, and cross-sell', and that if GRIN plastic fibre works the entire 5–10 m market becomes Avicena's. IA is personally more excited by scale-in direct drive than by the retimed cable, and closes by calling next year 'very exciting'.

## Framework / Mental Model

**IA's uLED vs micro-VCSEL impairment trade (how to judge any slow-and-wide optical link).** IA reduces the contest to which impairment each emitter is exposed to, and therefore which fibre it can tolerate:

| Axis | uLED (Avicena) | Micro-VCSEL (Credo et al.) | Consequence |
|---|---|---|---|
| Coherence | Incoherent; 'vomits' light smoothly and randomly | Coherent; spiky spectrum with mode hops | LED gets 'free intrinsic waveform averaging' against mode noise |
| Mode partition noise (MPN) | Mostly unaffected | Severely harmed; mode phase delay shows up as jitter and RIN | VCSEL needs precisely designed, expensive fibre and coupling |
| Chromatic dispersion | Severely harmed (broad linewidth widens main pulse) | Mostly unaffected | VCSEL holds an intrinsic reach advantage |
| Modal dispersion | Compensable with custom GRIN profiles and lens design | Must be handled with OM3-class many-layer GRIN | uLED can use cheaper custom GRIN or plastic |
| Fibre options | Custom reduced-layer GRIN glass; step-index or GRIN plastic | OM3 or better only | Fibre cost is the decisive economic variable |
| Lane rate | 3 Gbps today; 4.25 Gbps realistic next gen; 8 Gbps device demo | ~25.78 Gbps (PSM4 heritage) | Fibre count ratio ~6:1 at 1.6T |

**Methodology for reading a slow-and-wide claim.** IA's procedure is repeatable on any vendor: (1) pick the post-FEC target the application needs (UCIe as proxy for die-to-die), (2) back out the pre-FEC BER the claimed FEC requires using its coding gain, (3) add three orders of magnitude of margin for worst PVT corner, and another three if the simulation assumes independent lanes, (4) check whether demos used waveform averaging, ideal triggers or free-space optics, and (5) translate the lane rate into fibre count and fibre type, because that is where the cost lives. IA's broader rule is that faster is not better: 32–64G NRZ is the purist sweet spot for most electrical and optical links, and every step faster or slower creates its own set of problems that must be engineered around.

**Reach-band market map.** ≤5 m: copper AEC (Credo, Broadcom, Marvell), with active debate over whether 1.6T copper reaches 6 m. 5–10 m: the contested uLED target band. 10–20 m (perhaps 30 m): micro-VCSEL comfortable, uLED economics questionable. 0.5–3 m scale-in over plastic: uLED's natural home, but needing a different, non-gearboxed tape-out.

## Evidence

| Item | Data point | Tag |
|---|---|---|
| IA engagement | 15+ Avicena staff; three days; 6–7 hours total; 5+ demos | [1×: IA] |
| NDA status | Under NDA twice; draft pre-approved by Avicena; no commercial relationship | [1×: IA] |
| SerDes rate | Analogue 2–4 Gbps NRZ, clock-forwarded, no CDR | [1×: IA] |
| Current eKit EQ | No CTLE; 1-tap analogue DFE | [1×: IA] |
| Next-gen EQ | Capacitor-based CTLE + 2-tap analogue DFE; 3-tap near-perfect but diminishing returns | [1×: IA / Avicena sim] |
| DFE worst-case model | H1/H0 = 0.6 | [1×: Avicena] |
| Synopsys 224G reference | 80 ADC interleaves (IA: competent teams use ~48; >64 causes problems) | [1×: IA] |
| Crosstalk rule of thumb | >18–24 adjacent 112G-plus lanes create dangerous coupling problems | [1×: IA] |
| Light-FEC pass bar | 1e-12 pre-FEC BER; IA commercial bar 3 orders of margin at worst PVT corner | [1×: IA] |
| Base die | TSMC N12; large SRAM area for diagnostics; TSVs present but unused this gen | [1×: IA] |
| Fibre alignment tolerance | ±5 µm all axes (more in z); IA comfortable at ±7 µm | [1×: IA / Avicena demo] |
| SMF alignment comparison | ±0.5 µm bare minimum, ±0.2 µm real target | [1×: IA] |
| eKit drive | 1.5 mA per LED; swing redacted | [1×: IA] |
| Next-gen drive | Silicon PD co-designed with TSMC, up to ~10 dB gain; drive could fall to ~0.5 mA/LED (untested) | [1×: IA / Avicena] |
| eKit energy | Tx 0.9 pJ/bit; Rx 0.6 pJ/bit at 3 Gbps | [1×: IA] |
| 8 Gbps LED demo | Tx 0.2 pJ/bit vs 2.4 pJ/bit for current gen linearly scaled to 8 Gbps | [1×: IA] |
| FEC energy | 0.2 pJ/bit (UCIe 0.5 pJ/bit Tx+Rx, no FEC) | [1×: Avicena] |
| FEC coding gain | ~4.5 dB from very wide codeword striping | [1×: Avicena] |
| FEC latency | Naive BCH at 8 GHz 36.5 ns; full-parallel theoretical 0.14 ns; claimed product <5 ns | [1×: Avicena] |
| Analogue latency | ~4 ns; total link likely <10 ns | [1×: IA] |
| Pre-FEC BER requirement | 4e-8 to meet UCIe after FEC; 5e-9 with 3 orders margin; IA 8e-10 with lane-correlation buffer; Avicena target ~1e-9 | [1×: IA] |
| Outer FEC | RS(544,514) Ethernet; IA expects BCH inner alone to suffice | [1×: IA] |
| Summer-2026 eKit | 298/340 lanes pass 1e-12 (87.6%), falling to 291/340 (85.6%) after ~15 min of table bumping | [1×: IA] |
| IA prior expectation | 30–50% lane pass rate | [1×: IA] |
| Oct-2026 new-epi unit | 5/330 active lanes fail 1e-12 (98.5% pass); 325/340 = 95.6% incl. 10 dead LEDs; no fibre epoxy | [1×: IA] |
| OFC 2026 demo | Wafers returned 25 days before OFC; un-diced wafer to live demo in under two months | [1×: Avicena] |
| Progress chronology | ~Feb 2026 most lanes failing → summer ~85% → Oct 95–98% | [1×: IA] |
| Plastic fibre reach | Degrades sharply beyond ~3 m (modal dispersion) | [1×: Avicena sim] |
| Glass fibre reach | Up to ~10 m in theory, slowly degraded by chromatic dispersion | [1×: Avicena sim] |
| Chromatic penalty | Plot's 10 nm FWHM assumption understated; real penalty ~2.5x higher | [1×: IA] |
| Plastic lens crosstalk | ~10 dB optical crosstalk improvement (measured) | [1×: Avicena] |
| uLED coupling loss | ~4 dB (Avicena claims rival uLED firms worse) | [1×: Avicena] |
| SMF edge coupling | 0.5–1.5 dB; Lumentum, TFC, Innolight consistently <1 dB | [1×: IA] |
| 1.6T AEC reach | Cannot pass 5 m; rumours Credo, Broadcom, Marvell all failing 6 m | [1×: IA, rumour] |
| Avicena first product | Gearboxed 1.6T AOC, 10 m target; 15–20 m SKU planned | [1×: Avicena] |
| IO-squared claim | 400 Tbps from 20 mm² of die (reticle ~825 mm²) | [1×: Avicena CEO] |
| Micro-VCSEL 1.6T | 25.78125 Gbps × 64 fibres | [est.: IA] |
| uLED 1.6T | 4.25 Gbps → 376.5 fibres, rounded to 384 (6 × 64) | [est.: IA] |
| Fibre ratio | ~6x uLED vs micro-VCSEL (ex-redundancy, spares, clock fibres) | [est.: IA] |
| IA probability | 70% Avicena reaches 10 m | [1×: IA, self-described 'vibe'] |
| Customer test | Samples from Avicena and Credo H2 2027; quotes at 1K/10K/100K/1M | [1×: IA] |
| 224G SerDes in gearbox | Avicena's third-party 224G SerDes at a disadvantage to Credo's (reach, interop, pJ/bit) | [1×: IA] |

## Key Segments

### Background and biases: why IA changed its mind

IA opens by listing the experience gaps that shaped its hostility, then uses the electrical-crosstalk debate as the case study: IA arrived planning to spend half an hour on crosstalk and lost the argument in five minutes. The underlying lesson IA draws for readers is that engineering-driven investment analysis is shaped by past experience, which occasionally over-fits; a DSP SerDes veteran will instinctively import 224G failure modes into a 3 Gbps analogue system where most of them do not exist.

### What a SerDes is, and why speed is a spectrum

IA gives a pedantic definition (any I/O faster than the core clock in NRZ is by definition a SerDes, so even Avicena at 4 Gbps on a 2 GHz host qualifies) and then dismisses its practical value: modern AI systems are so I/O-starved that they are effectively building parallel ports out of SerDes lanes. Serialising requires a mux tree whose selector clocks multiply up the stages (a 16 Gbps NRZ lane on a 2 GHz chip needs a three-layer mux at 4/8/16 GHz), and both the multi-rate clock distribution with minimal skew and the final high-speed mux are hard to design. Placing more than 18–24 lanes at 112G PAM4 or faster side by side invites dangerous coupling problems. Faster is not automatically better; 32–64G NRZ is IA's purist optimum.

### Analogue versus DSP/ADC SerDes

A modern 224G PAM4 SerDes is a stack of complexity: sliced DAC transmitters, time-interleaved ADCs (IA notes Synopsys uses 80 interleaves, calling it a skill issue), many-tap FFE, MLSD/Viterbi detection that drives most of the latency, a complex CDR with a phase interpolator, and multi-stage CTLE/VGA blocks built around large inductors. IA's example of the risk is a die shot of Marvell's 224G SerDes, which IA calls garbage and says had to be re-spun, with fines allegedly paid to Innolight. Avicena has almost none of this: the upcoming product has a single capacitor-peaked CTLE and two analogue DFE taps, and the current kit has only one DFE tap and no CTLE. Slow links can use capacitor-based peaking, which removes the inductor that so often acts as a coupling aggressor or victim.

### Crosstalk, CDR, clock forwarding, synchronous noise and current loops

IA's model is that everything is an antenna and inductive coupling is the single biggest project killer, hard to simulate and miserable to debug in silicon. Ground is not 0 V and references are not ground, so voltage noise on shared rails flips bits. Synchronous noise, time-aligned across circuits sharing VDD and VSS, is easy to mitigate; asynchronous noise, generated by ADC interleaves, phase-interpolator INL/DNL, Tx driver slices, inductive CTLEs and multi-rate clock-tree skew, is what drives most DSP SerDes design complexity. Nvidia's 32G die-to-die clock-forwarded SerDes is the midpoint: no ADC interleaves, no DSP, no CDR, a simple clock tree, with micro-ring optics introducing their own asynchronous noise. Avicena, also clock-forwarded but at 2–4G with no thermal tuning and lower gain needs, is simpler still, so electrical crosstalk is unusually easy to control. IA notes that the D2D peers (Nvidia, Broadcom, UCIe, Marvell) still spend real effort keeping clean, and that in the measured data only one bad eye looks like electrical crosstalk, possibly caused by the wire bonds that disappear next generation.

### Forward error correction and striping

Using Cathy Liu's (Broadcom) 224G Ethernet FEC analysis as the reference, IA explains how to read SNR-versus-post-FEC-BER curves (1 dB is a lot, 0.5 dB meaningful), that DFE error propagation creates burst errors worth over 1 dB of penalty, that 1e-12 pre-FEC is the bar for running without FEC, and that interleaving across codewords and lanes decorrelates bursts. Light FECs (2-bit BCH-class, lighter even than Hamming(128,120)) are cheap in energy, area and latency; RS(544,514) KP-FEC is heavy. IA attacks Microsoft's MOSAIC paper for citing the 802.3ck 2e-4 pre-FEC threshold as a reasonable bar, notes hyperscalers pushed IEEE 802.3dj to a 2e-13 post-FEC target instead, and keeps the uLED/uVCSEL pass bar at 1e-12 pre-FEC.

### Fibre attach, fibre cost and dispersion

Single-mode fibre attach is where yield 'goes to die' because the core is tiny; grating couplers have severe drawbacks (IA points at TSMC and Nvidia), while multimode fibre is far easier to edge-couple, improving yield and assembly cost. The catch is cost: single-mode at 1310 nm is essentially one commodity product, whereas multimode OM fibre comes in five variants and is appallingly more expensive because its preform is complex. Both uLED and micro-VCSEL suffer chromatic and modal dispersion, but uLED is hit harder and its BER degrades more steeply. IA's intuition for ISI: chromatic dispersion widens the main pulse, while modal dispersion adds spikes far from it that only long FFEs can address. IA used AI tools (named as 'Fable 5.1' and 'Opus 5.5') to generate dispersion-impaired eye diagrams, needing six iterations and still getting a partly wrong result, with outcomes either superb or catastrophic depending on task difficulty.

### Avicena system: fabrication, test die, packaging and electronics

Each LED is a rectangle (the hexagons are an epi growth artefact) and only a sub-rectangle emits, so the lenses sit off-centre when the LEDs are off. Tx looks larger than Rx in photographs only because of beam-shaping lenses; coupling Tx light into fibre is far harder than coupling fibre output into the Rx. LEDs are grown on their own wafer, then die-to-wafer bonded to the N12 logic wafer, and lenses are added by wafer-level lens replication (IA lists MoveOn, VisEra and EV Group as specialists). Because every step joins lithographically uniform grids, IA is not worried about it; the real concern is fibre attach. The current gen uses wire bonds for power, ground and low-speed signals because something went wrong with grinding down to the TSVs, which IA says murders power integrity, making the existing results more impressive. The live alignment demo, one micron per knob tick with the eye updating in real time, showed ±5 µm tolerance, against ±0.2–0.5 µm needed for single-mode. Electronics are simple current-mode drivers, which avoids the voltage-swing problem that forces external amplification for MZI, ring and EAM modulators. The first-gen photodiodes are poor (bad linearity, roughly 0 dB gain), which explains why Tx burns 0.9 pJ/bit against Rx's 0.6 pJ/bit, the reverse of most systems.

### Medium options: fibre versus plastic (the section IA says not to skip)

IA calls this the most important section. uLED can use plastic or glass; micro-VCSEL must use glass. In Avicena's simulation, plastic collapses beyond ~3 m on modal dispersion while glass reaches ~10 m, eroded by chromatic dispersion. Step-index fibre is cheap but poor; GRIN compensates modal dispersion but is expensive and hard to make; plastic is good on chromatic dispersion, so GRIN plastic is the 'holy grail'. Avicena's custom fibre designs were redacted, leaving only its measurement of a commercial OM3 (smooth and wide: smooth means many layers and expense, wide means easier coupling) against a cheaper and a much cheaper custom design. IA's corrected understanding, after Avicena's optics lead Howard spent ~1.5 hours on it, is that uLED modal dispersion can be compensated with custom GRIN and lens design, whereas chromatic dispersion is what limits uLED, and the reverse holds for micro-VCSEL. Lens design improves plastic-fibre optical crosstalk by a measured ~10 dB; fibre bundles take sharp 90-degree bends; but coupling loss is an 'appalling' ~4 dB, which Avicena admits, against 0.5–1.5 dB for single-mode edge coupling at competent firms (Lumentum, TFC, Innolight; IA excludes Fabrinet West). A paper shared by Avicena explains why micro-VCSEL cannot use cheaper few-layer GRIN fibre. Fibre is drawn from a preform like candy: single-mode preforms have two layers, multimode GRIN preforms have hundreds.

### Equalisation and FEC in the product

Two DFE taps is optimal, with a large gain from one to two; Avicena modelled worst-case back-propagation at H1/H0 = 0.6. The product has two inner-FEC options under an RS(544,514) outer code; IA argues, and says several Avicena staff agreed, that the low-power BCH option will suffice once silicon is tuned. Aggressive codeword striping across a very large number of synchronised lanes spreads a 10-error burst on one lane so each BCH symbol sees one error, cutting naive 36.5 ns latency towards a theoretical 0.14 ns; the product claim is <5 ns FEC plus ~4 ns analogue, under 10 ns total, at 0.2 pJ/bit with ~4.5 dB coding gain. Working back from UCIe (CRC and retry, no FEC), IA derives a pre-FEC requirement of 4e-8, 5e-9 with standard margin, and 8e-10 after allowing for real lane correlation from optical crosstalk, close to Avicena's own ~1e-9 target. IA's philosophy differs from the company's: Avicena wants to push speed until FEC breaks, while IA wants enough PHY margin that retry only fires on cosmic-ray events.

### Real vertical integration and next-gen improvements

IA stresses that Western optics manufacturing is close to non-existent, with nearly everything in China, and that Avicena is unusually vertically integrated: an Aixtron MOCVD reactor, an over-specified lithography tool, wafer dicing and grinding, its own hydrogen generator, and in-house assembly, inspection, process control and failure analysis. Fast iteration is the advantage, visible in how much epi settings changed results. Next gen (tape-out soon) adds the CTLE, second DFE tap, TSVs, better PDs and 8 Gbps-capable LEDs. IA initially worried that chasing 8 Gbps per LED invites risks (tighter electronics, more inductive coupling, power-supply ripple, optical crosstalk), but accepts the counter-argument that the faster device is bandwidth margin rather than a committed lane rate, backed by a tunable Rx front end that can narrow bandwidth to cut noise; Avicena's line was that it is 'not trying to push a 1 Gbps LED to 4 Gbps', a dig at rival uLED firms. The single-LED 8 Gbps demo was properly disclosed (4-tap Tx FIR to de-embed fixtures, high-quality scope trigger, free space, an off-the-shelf TI PON TIA, lab lenses worse than production) and used no waveform averaging; it showed a clean, linear eye with no RIN issues.

### Eye diagrams deep-dive

The evaluation kits are self-contained boxes; IA had detailed data on two at 3 Gbps per LED. The older summer build (old epi, epoxied fibres) passed ~85–88% of lanes at 1e-12 after IA reset the GUI's default 1e-8 colour scale, with bad lanes clustered. Most failures looked like over-driven or non-uniform LEDs or lens and focus issues; IA categorised them as hot 1-levels (better manufacturing), skew (better clock distribution in the EIC) and two outliers possibly from wire bonds. Avicena then identified one root cause of hot 1-levels as optical crosstalk from the forwarded-clock LED into a vertical line of nearby data lanes, which IA considers an easy fix. The October new-epi build (fibres held on a bench, no epoxy, so production will be slightly worse) failed only 5 of 330 active lanes, two dead and three apparently skew-limited. Avicena's explanation for the sudden progress is that earlier runs were multi-project wafers without good uniformity data, and single-design runs now allow final tuning. IA also notes double-traced horizontal lines in the eyes, which Avicena attributes to the DFE interacting with its eye monitor.

### Product roadmap: gearboxed 1.6T cables, IO-squared and the waveguide package

Everything Avicena has today is a demo-grade science project. The first product targets the gap left by copper: 1.6T AECs cannot pass 5 m, and transceivers that reach 100 m are expensive and 'extremely Chinese', with rumours of tighter US restrictions on Chinese transceivers by year-end. A gearbox converts host 224G lanes to slow-and-wide; the AOC targets 10 m, and IA agrees with Avicena executive Nigel that a 20 m variant's economics do not work. IA dislikes gearboxing as a form of re-timing and sees direct drive as the 'holy grail'; Avicena is working with TSMC on IO-squared, printing LEDs onto the logic wafer, and IA's own pessimistic version (25 mm² of a ~825 mm² reticle die for 400 Tbps over 1.5–3 m of cheap plastic fibre) would be 'amazing', but it is hopes and dreams while a resource-constrained company focuses on the AOC. The waveguide package, built on a secret specialty material for on-package optical bandwidth, is too sensitive to describe.

### Competitive positioning against micro-VCSEL and mode partition noise

Prompted by an Avicena reviewer comment, IA works through mode partition noise from first principles: a VCSEL's spectrum is spiky with mode hops, and poor coupling or imprecise multimode fibre phase-delays the modes into jitter and RIN, which is why micro-VCSEL needs costly OM3-class fibre. LEDs are incoherent, so they are mostly immune to this, at the cost of chromatic dispersion. Thus micro-VCSEL always has the intrinsic reach advantage, and uLED's route to winning is cheaper fibre.

### Market and economics

IA compares Credo (micro-VCSEL) and Avicena (uLED) on data rate alone, ignoring redundancy, spares and clock fibres, and warns both may change fibre counts within six months. Credo at 25.78125 Gbps needs 64 fibres for 1.6T; Avicena at an assumed next-gen 4.25 Gbps (IA does not believe 8 Gbps at system scale is near-term) needs ~384, a 'huge structural cost disadvantage' that makes fibre the only thing that matters competitively. Most of IA's follow-up questions to Avicena were fibre-related, out of worry that Credo would 'decapitate' it. Avicena's fibre-cost claims were withheld as proprietary and unverifiable, and IA notes customers care about cable price, not raw fibre cost; still, Howard moved IA from 'Credo/uVCSEL will vaporize you' to 'maybe they have a chance to be cost competitive'. IA and other potential customers will request samples and volume quotes from both in H2 2027. Market map: ≤5 m copper AEC from Credo, Broadcom and Marvell; micro-VCSEL easily to 20 m and probably 30 m; uLED's target 5–10 m; scale-in at 0.5–3 m feasible but probably needing a dedicated tape-out. IA rejects Nigel's argument that hyperscalers optimise for every reach: if Credo covers 7/10/15/20 m with unified firmware, support, qualification and volume discounts, a 7 m-only rival struggles to win a purchase order. A smaller problem is that Avicena's licensed 224G SerDes in the gearbox is weaker than Credo's. The upside case is GRIN plastic fibre: if it works, the 5–10 m band becomes Avicena's property because micro-VCSEL cannot follow onto plastic.

## Contradiction Check

- **[[Theses/CRDO - Credo Technology]] — Insight #4 (copper short-reach is a bridge) and §Risks 'ALC emitter commoditisation'.** Supports Insight #4's mechanism with a sharper number: IA puts the 1.6T AEC ceiling at ~5 m today, with Credo, Broadcom and Marvell all reportedly failing 6 m, so the copper asymptote is arriving at 224G rather than 448G. It challenges the post-OCP consensus that Credo's micro-VCSEL choice has already won the optical leg: the 5–10 m band now has a credible, measured uLED challenger whose 6x fibre-count handicap is the only structural weakness IA could find, and whose plastic-fibre option would take that band outright. The → LOW clause (optical gross margin <64% on mix) is evidence-touched in the bear direction, since a viable uLED rival pressures ALC pricing in exactly the sub-10 m band, but nothing fires: Avicena has no product, no customer and no quote until H2 2027. In Credo's favour, IA explicitly ranks Credo's 224G SerDes above the one Avicena licenses and credits Credo with the reach-portfolio and bundling advantage in procurement. The Bear Case note that IA treated 30 m uLED as non-viable remains consistent; IA still sees uLED limited to ~10 m (15–20 m questionable). Net: two-sided, conviction unchanged (low).
- **[[Theses/MRVL - Marvell Technology]] — Insight #1 / Bull Case #5 (SerDes and DSP technical leadership).** IA again calls Marvell's 224G SerDes 'garbage' that required a re-spin with fines allegedly paid to Innolight, and lists Marvell among AEC vendors failing 6 m. Single-observer colour adding to the October OCP critique; no trigger fires.
- **[[Theses/AVGO - Broadcom]] — AEC / connectivity leg.** Broadcom is cited positively for FEC analysis quality and negatively as one of the AEC vendors failing 6 m at 1.6T. Low signal; Broadcom's thesis does not rest on AEC.
- **[[Theses/NVDA - Nvidia]] — scale-up interconnect.** Nvidia's clock-forwarded 32G D2D SerDes is held up as the architectural template that Avicena pushes further; IA also notes grating-coupler pain at TSMC and Nvidia. No thesis element moves; long-run, IO-squared-style direct drive is an alternative scale-up path outside NVLink copper.
- **[[Theses/TSM - Taiwan Semiconductor]] — advanced packaging and specialty process optionality.** Avicena builds on TSMC N12, co-designs silicon PDs with TSMC and is developing IO-squared with TSMC, another small example of TSMC capturing whichever optical-interconnect architecture wins. Supports, but low materiality.
- **[[Theses/AIXA - Aixtron]] — microLED / optoelectronics demand.** Avicena runs an Aixtron MOCVD reactor and attributes its biggest 2026 step-change to epi tuning on it; datacom uLED is a small, real optionality on the AIXA LED/microLED line rather than a near-term order driver. Flag only.
- **[[Theses/LITE - Lumentum]] — laser and coupling competence.** IA names Lumentum among the competent edge-coupling firms (<1 dB). Neutral colour; uLED and micro-VCSEL both bypass InP lasers in the 5–20 m band, consistent with the sector-note reach-band segmentation.
- **[[Sectors/Optical Networking & Photonics]] — 'microLED is dead is the wrong read of OCP 2026' (added 2026-10-23).** This source strongly supports that framing but refines it: uLED is not only retreating to in-tray scale-in, it is attacking the 5–10 m pluggable band with a gearboxed AOC, and the uLED-versus-micro-VCSEL decision reduces to fibre cost per reach band. Connects to [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]], [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]] (dispersion physics → cost handoff, now confirmed by IA) and [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]], where IA had promised this write-up.
- **Mental-model triggers (for /sync):** Industry-Semis 'architecture transition remaps the bottleneck' fires, since the slow-and-wide bottleneck moves from emitter and SerDes physics to fibre manufacturing cost; the source-quality discount also applies, given NDA, company pre-approval and the author's self-described 'vibe' 70% estimate, which argues for weighting the measured lane data above the market conclusions.

## Source Excerpts

> "In the past, I have been virulently anti-uLED and attacked Avicena directly several times. Their public demo at OFC 2026 was extremely bad."

> "I am under NDA with Avicena… twice. Thus, I have no choice but to send private draft link to Avicena and request written approval before publishing. Opinions will not change but Avicena reserves the right to try and convince me, dispute things they don't like, and request outright removal of information they wish to remain secret."

> "In the original meeting with Avicena, I had planned at least half an hour to torch them over this. Within 5 minutes one of their engineers dismantled my priors."

> "Look at this! Only 5/330 lanes fail 1e-12 pre-FEC BER… A 98.5% pass rate!"

> "uLED severely harmed by chromatic dispersion but mostly unaffected to MPN. uVCSEL severely harmed by MPN but mostly unaffected to chromatic dispersion."

> "Thus roughly, Avicena needs 6x the fibers as Credo for the same 1.6T… This is a huge structural cost disadvantage."

> "Howard managed to move my opinion from 'Credo/uVCSEL will vaporize you' to 'maybe they have a chance to be cost competitive'."

> "Avicena 1.6T cables must hit 10 meter to be commercially successful, in addition to getting cheaper/customer OM fibers to work to mitigate the ~6x fiber cost penalty against Credo/uVCSEL."

> "If Credo/uVCSEL can hit 7/10/15/20 meter reach and you can only hit 7 meter, it will be extraordinarily difficult for Avicena to get a real purchase order."

> "Personally I am much more excited for scale-in. Direct-drive optics is the dream. Re-timing is a necessary evil right now that I hope the industry can band together and banish."
