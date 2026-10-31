---
date: 2026-10-16
tags: [research, semiconductor-test-equipment, 6857, FORM, TER, silicon-photonics, CPO]
sector: Semiconductor Test Equipment
ticker: '6857'
source: 'https://semiconductor-digest.com/advantest-readies-silicon-photonics-test-for-volume-production'
source_type: news
propagated_to: [6857, FORM, TER, TSEM, TSM]
---

# Advantest Readies Silicon Photonics Test for Volume Production

## Thesis Delta

Consensus and the [[Theses/6857 - Advantest]] thesis both treat silicon-photonics (SiPh/CPO) test as unsized option value, an "unshipped press-release optionality" in §Management and culture, while the multiple is underwritten by HBM and AI-SoC test. This source says the V93000 + FormFactor/TEL TRITON electro-optical cell is already installed at 300 mm SiPh foundries and running volume production, and that turnkey optical racks are selling out. That moves SiPh test from an option to a small shipping product line. The catch is that the cell runs on a FormFactor prober, and FormFactor took $300M of Teradyne equity three days ago in a deal that explicitly covers SiPh test. No Conviction Trigger fires: all HIGH/LOW/CLOSE legs are HBM4 test-time, V93000 unit bookings, services mix, BIS and Teradyne HBM5 quals, and this source touches none of them.

## Summary

Semiconductor Digest (Pete Singer, published 15–16 Oct 2026) interviewed Dr. Clemens Leichtle, who heads Advantest's V93000 photonics business, and Michael Kwok, its SiPh business-development manager. The core claim is that silicon photonics has moved from "coming" to volume. Leichtle names five foundries with 300 mm SiPh lines (TSMC, Tower, GlobalFoundries, STMicroelectronics, Samsung) and says the production test cell Advantest built with FormFactor is installed at foundries, with volume production started. The interview does not say which of the five foundries run the cell, how many cells are installed, or what revenue they bring in.

The mechanism the article offers is that SiPh test is hard in ways that favour an integrated vendor cell over lab gear. Test requirements change at each insertion. A bare photonic IC has electrical pads and optical I/O on the same side, so one-sided probing works. Once an electronic IC is stacked on top, optical access may only be possible from the bottom of the wafer. That needs new probers whose chucks have cutouts so a fiber can reach underneath. Packaged final test has a different problem: pushing a fiber with a detachable connector into the device socket automatically. Fiber alignment is a six-degree-of-freedom problem (X, Y, distance, height and three rotations) solved across an air gap without touching the device. Advantest's SmarTest software runs the whole cell, including a newly released optical test rack that holds third-party lasers, polarization controllers, attenuators, power meters and optical spectrum analyzers, all driven through an optical control library. Advantest has filed a patent on a calibration method that equalizes optical power at every fiber tip, since path loss varies with wavelength and polarization.

On scale, today's devices have about 40 fibers. The next generation will likely double that, and Leichtle expects more than 100 fibers soon. Combined with parallel test of two or four devices, he says the instrument count "balloons" because rack instruments "do not scale nicely with the number of resources." Advantest says it is "committed to a scalable solution," but the article gives no product or architecture for it. On demand, Kwok says a dedicated San Jose team now builds the racks turnkey: instruments installed and calibrated, a seismic base for shipment to Taiwan, TÜV safety/EMI certification, Class 3B laser support, and a laser interlock tied to the prober door. There was no rack on the show floor because "we're so busy shipping them, we couldn't keep up with demand."

The article is narrow. It is a vendor interview plus press materials, and the editor's note says it was drafted with AI help from a recording arranged by a PR firm. It has no orders, revenue, unit counts, ASPs or customer names beyond the foundry list. Treat it as qualitative confirmation that the SiPh cell is being deployed, not a sizing input.

## Evidence

| Data point | Value | Tag |
|---|---|---|
| 300 mm SiPh foundries named | 5: TSMC, Tower, GlobalFoundries, STMicro, Samsung | [1×: semiconductor-digest.com] |
| Production cell | Advantest V93000 + FormFactor optical/fiber alignment on TEL production prober = TRITON | [1×: semiconductor-digest.com] |
| Partnership start | about 2 years ago (about late 2024) | [1×: semiconductor-digest.com] |
| Deployment status | systems installed at foundries; volume production started; counts undisclosed | [1×: semiconductor-digest.com] |
| Fiber alignment | 6 degrees of freedom, non-contact across an air gap | [1×: semiconductor-digest.com] |
| Fibers per device | about 40 today, about 80 next gen, >100 expected "soon" | [1×: semiconductor-digest.com] |
| Parallelism | 2 or 4 devices per insertion, so instrument count scales sharply | [1×: semiconductor-digest.com] |
| Optical rack contents | lasers, polarization controllers, attenuators, power meters, OSAs from "selected vendors" (third-party), SmarTest-controlled | [1×: semiconductor-digest.com] |
| Calibration IP | patent applied for: equal power at every fiber tip | [1×: semiconductor-digest.com] |
| Rack build | turnkey, San Jose, seismic base for Taiwan, TÜV safety/EMI, Class 3B laser interlock | [1×: semiconductor-digest.com] |
| Demand signal | no show-floor rack; "couldn't keep up with demand" (qualitative) | [1×: semiconductor-digest.com] |
| Orders / revenue / units / ASP | not disclosed | — |
| Next check | Advantest Q2 FY2027 earnings, 28 Oct 2026 | [vault catalyst calendar] |

## Contradiction Check

- **[[Theses/6857 - Advantest]] §Management and culture / Mental Models MC-6 ("OpenLight SiPh … unshipped press-release optionalities")**: this partly challenges that line. A SiPh test product is shipping and in foundry volume. But it is the FormFactor/TEL TRITON cell, not the OpenLight partnership (23 Jun 2026), which the article does not mention. The fair update is that SiPh test has shipped through TRITON while OpenLight is still unproven. It does not change the Gate 2 valuation verdict.
- **Mental Models #18 (right stock, wrong mechanism)**: supportive. This is another non-HBM driver, next to the AI-SoC share gain that already beat the uncorroborated HBM4 14–18h/stack pillar. The thesis keeps earning on pillars it calls secondary. That raises how much the stock depends on the SoC/SiPh mix and lowers how much the HBM test-time math actually carries.
- **Insight #5 / §Tester ecosystem (FormFactor moat, Tokyo Seimitsu vertical move)**: challenges. In SiPh, Advantest's production cell depends on FormFactor's optical prober IP on a TEL chassis, so the prober is FormFactor's lock, not Advantest's. Read this next to [[Research/2026-10-13 - 6857 - FormFactor Teradyne 300M Strategic HBM Test Collab - news]]: Teradyne now holds FormFactor equity under a collab that names SiPh. If FormFactor offers the same optical/fiber-alignment stack under Teradyne testers, Advantest's first-mover cell becomes a contested socket. That opens a SiPh-specific version of the Outstanding Q on Teradyne share. Watch for any TRITON exclusivity, or whether Advantest steers SiPh probing to Tokyo Seimitsu.
- **Insight #2 (capacity call option, 5K→10K V93000/yr)**: weak support. More fibers and 2–4× parallelism increase optical instrument count per cell, but the rack instruments are third-party. The V93000 count per cell is not given, so this cannot be turned into V93000 units. LOW leg 2 (<700 units/yr) and HIGH leg 2 (>900 CY2027 bookings) are not touched.
- **Risk #1 (HBM4 test-time normalizes)**: no read. This says nothing on HBM, so the 15 Oct stress test's sev-3 read on HBM4 deferral stands. SiPh is a hedge to that risk only if it gets sized.
- **Honest read**: mostly confirms the prior that CPO/SiPh test is real (2026-05-31 SemiAnalysis, 2026-07-27 CPO HVM, 2026-10-02 Damnang notes). The new parts are the "volume started" timing and the FormFactor dependency, which the FORM–TER deal now makes a live competitive variable. It is low-signal on sizing.

Related: [[Theses/FORM - FormFactor]] (owns the optical prober IP in TRITON; gains either way), [[Theses/TER - Teradyne]] (the SiPh path in through FORM), [[Theses/TSEM - Tower Semiconductor]] and [[Theses/TSM - Taiwan Semiconductor]] (named 300 mm SiPh foundries, signalling volume), [[Sectors/Semiconductor Test Equipment]], [[Research/2026-07-27 - FORM Advantest CPO HVM Testing Bottleneck - deep-dive]], [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]].

## Source Excerpts

> "On the foundry side, the big ones are TSMC, Tower, GlobalFoundries, STMicroelectronics and Samsung… Basically five companies which have 300 mm lines for silicon photonics." (Clemens Leichtle, Advantest)

> "From our perspective, it's the very first electro-optical test cell built for production." Systems are installed at foundries, and volume production has started.

> "Instruments in the rack typically do not scale nicely with the number of resources."

> "We're so busy shipping them, we couldn't keep up with demand… I like to say that we're busy building versus boasting." (Michael Kwok, Advantest)
