---
date: 2026-09-16
tags: [research, Optical-Networking-Photonics, Compute-AI, CRDO, MRVL, 000660, NVDA, MU, GLW, microLED, ALC, MOSAIC, Avicena, Hyperlume, CPO]
sector: Optical Networking & Photonics
ticker: CRDO
source: 'https://photoncap.net/p/the-dispersion-problem-in-microled'
source_type: deep-dive
title: 'The Dispersion Problem in microLED Optical Interconnects: Credo 30 Meters, MOSAIC Data, and the Hyperlume Patent'
publication: PhotonCap
author: PhotonCap
gmail_digest_id: 1a0b0b64fd466567
source_words: 6179
propagated_to: [CRDO, MRVL, 000660]
---

# The Dispersion Problem in microLED Optical Interconnects — PhotonCap Dispersion / Credo 30 m

## Thesis Delta

Consensus still treats microLED Active LED Cables (ALCs) as physics-blocked past ~10 m — IEEE Spectrum 2022’s “incoherent LED → dispersion restricts reach to ~10 m” line, Counterpoint’s March 2026 chromatic-dispersion objection, and the IEEE Computer Society claim that dispersion is only acceptable under 30 m — and therefore prices [[Theses/CRDO - Credo Technology]]’s >40% drawdown (near $257 in early July → ~$150 on 2026-09-14, ~$28B market cap) as ALC-schedule or microLED-feasibility risk. This 16 September 2026 PhotonCap deep-dive implies the opposite sequencing: published measurements (Microsoft MOSAIC SIGCOMM 2025; Avicena LightBundle ECOC 2024) already contain dispersion inside a 20–30 m window with slow lanes, micro-optics, analog equalization, and fiber design, and Brennan’s September 1 Q1 FY2027 call put 30 m into a listed product spec while reconfirming fiscal 2028 first revenue and an October OCP demo. Consensus that “30 m is physically out of reach” is behind the numbers; the non-consensus question that actually decides ticker exposure has moved to **production cost set by the fiber bundle and the DSP-free equalizer**, not the GaN emitter. Live-book [[Theses/MRVL - Marvell Technology]] is Mojo Vision’s largest investor and the name whose Xi Wang publicly asked whether the industry can make billions of microLED-specific fiber arrays and connectors — bottleneck signal, not a near-term P&L line. [[Theses/000660 - SK Hynix]] and the MU-related memory sleeve get only indirect, years-out optionality (Nature Electronics Fig. 4f microLED array; SK hynix newsroom “massively parallel optical interconnects based on microLED”; all three memory makers on Avicena’s cap table). [[Theses/NVDA - Nvidia]] is named by skeptics as an adoption gate, not as a microLED vendor in this piece. [[Theses/GLW - Corning]] appears only as AUO’s fiber partner for a development-stage 10 m microLED CPO module — the sole listed fiber name on public record for item-one cost, nowhere near P&L materiality. Conviction/status unchanged; no Conviction Trigger fired — flag for `/sync` only that the physics-objection → cost-objection handoff is now the CRDO ALC option’s load-bearing frame, with October OCP lane-count / per-lane-speed and December 2 earnings schedule as the next falsifiers.

## Summary

PhotonCap opens on Credo’s September 1 fiscal Q1 2027 earnings call: CEO Bill Brennan put Active LED Cable reach at 30 m, called it “just step 1,” scheduled an OCP October demonstration, and kept first ALC revenue in fiscal 2028 (year ending late April 2028). The same 30 m / AEC-to-30 m / 75% smaller-by-volume claim was restated at Goldman Sachs on September 10. Over the same stretch that microLED news improved, CRDO fell more than 40% from the early-July ~$257 level cited in PhotonCap’s prior five-ticker pile-in piece to a September 14 close near $150 (~$28B market cap). Q1 revenue was $479M (>2× YoY); full-year optical revenue target >$600M stood; top-two customers were 60% of the quarter. PhotonCap’s first check-off: the drawdown was not caused by the company pulling ALC schedule. The 30 m number matters because scale-up wiring (GPU-to-GPU as one machine) ends in copper inside the rack today; 10–30 m is the row-scale range that has belonged to laser optics, and it is exactly the distance skeptics say chromatic dispersion blocks.

The skeptics’ case is sorted carefully. Chromatic dispersion (broad-spectrum pulse spreading in glass), modal dispersion (multi-path arrival in thick-core fiber), and spatial crosstalk (neighbor-channel leak) are three different mechanisms; MOSAIC and Avicena LightBundle do not WDM-stack colors on one fiber — they send hundreds of emitters down separate cores in parallel — so the real handicap is one microLED’s >10 nm linewidth versus a laser’s <1 pm (Microsoft paper), compounded by GaN blue ~450 nm sitting where fused-silica material dispersion is largest (~−770 ps/(nm·km) by PhotonCap’s Malitson-based estimate) while data-center lasers sit at 850/1310 nm where silica dispersion is small or near zero. Author arithmetic: 25 nm spectral width × 50 m → ~960 ps smear vs 500 ps bit period at 2 Gbps (~two bits); at 20 m ~385 ps (inside one bit). That arithmetic correctly explains why this camp keeps lane speed ~2 Gbps and why the reach line falls between 20 and 30 m. PhotonCap grants every skeptical sentence as physically right — and then shows that the usual conclusion “so 30 m is out of reach” requires there to be no lever. Levers exist inside the very MOSAIC paper skeptics cite.

MOSAIC (Microsoft Research, SIGCOMM September 2025) sent 2 Gbps/channel over 20 m on a 100-channel prototype (BER <10⁻⁶, >100× below Ethernet/InfiniBand FEC threshold); at 30 m 2 Gbps edged over threshold so they dropped to 1.6 Gbps. Production-grade simulation: 2 Gbps at 50 m; >8 Gbps/channel within 10 m. Caveat: hand-wiring forced 25 channels at a time, not 100 simultaneous — but any 25 could be chosen, so each channel was validated. Levers: TIR micro-lens collimating ±90° emission into a ±12° cone (wafer-scale nano-imprint claim); imaging fiber (endoscope-class, up to ~10k cores) with one microLED spread across several cores; NRZ + analog equalizers only — no DSP, no ADC/DAC; Ethernet PCS FEC retained plus lightweight Hamming + spare-channel switchover. Power estimate for one end of an 800G link: 3.1–5.3 W vs 9.8–12 W for today’s laser 800G measured the same way; digital backend only 0.4 W. Avicena had already announced 10→30 m LightBundle reach at ECOC September 2024, with CEO color that 100 m+ could be possible — so Brennan’s 30 m is a listed company putting a startup-demonstrated distance into a product spec, not a first breaking of a physical limit. Separately, USPTO published Hyperlume’s “System for Optimizing Propagation and Dispersion of an Optical Signal” on 2026-09-03 (filed 2025-02-28, seven months before Credo’s Hyperlume acquisition); inventors include Hyperlume CEO Mohsen Asad and CTO Hossein Fariborzi. The patent attacks dispersion through fiber design (NA 0.17–0.7, core 2–400 µm, GI index profile, fluorinated polymer / PMMA / silica), not the emitter. FIG. 8 at 10 m: chromatic dispersion bandwidth 2.8 GHz for most samples, 5 GHz best. Critically: 30 m appears nowhere; worked examples are 1/3/10 m. PhotonCap’s read stops at “the team Credo bought had been building fiber-side dispersion IP before the deal” — not “this patent made the ALC’s 30 m.”

The paid/economic half of the piece is the investment load-bearing section. Physics solved means the link works, not that it wins against InP lasers, VCSELs, and silicon photonics on 5–50 m scale-up cost. Four deciding items: (1) fiber bundle + connector — specialty GI fluorinated polymer, imaging fiber, multicore bundles are not telecom silica; Marvell’s Xi Wang at Display Week 2026 asked whether the industry can make billions of microLED-specific fiber arrays/connectors; industry targets cited ~10 Gbps NRZ/lane, ~1,000 LEDs/bundle, 1–2¢/Gbps; if dispersion engineering is cheap inside the bundle the thesis holds, if it requires expensive specialty fiber the power advantage is eaten back; MOSAIC itself calls detailed cost analysis out of scope; (2) equalizer ceiling — DSP-free is the power advantage, but analog-only lane-speed is limited (MOSAIC sim 2 Gbps@50 m / 8 Gbps@10 m; Avicena eval kit 3 Gbps; ams OSRAM ≥3 Gbit/s at <2 pJ/bit; Avicena Nov demo 4 Gbps; industry target 10 Gbps still 2–3× away). At 2 Gbps an 800G link needs ~400 data lanes (MOSAIC budgeted 460 with spares); at 8 Gbps that drops to 100 — lane count is core count and connector alignment count, so items (1) and (2) are really one item; (3) timing — Counterpoint notes 400G–800G may look dated by 2027–28 when 1.6T/3.2T are mainstream; Nature Electronics roadmap denser arrays + 4–8 Gbps/lane → 1.6–3.2 Tbps is roadmap not measurement; Microsoft commercialization with partners late 2027; (4) reliability qualification — favors microLED (hundreds of lanes + hitless failover to spare; Brennan’s Goldman qualification process). Exposure order: CRDO most direct (option on top of AEC/optical-DSP/ZeroFlap core; ALC lane count, per-lane speed, total bandwidth, connector not yet on product page); MRVL Mojo multi-gen deal + Xi Wang bottleneck question, but ~$200B cap so microLED barely a share-price variable; ams OSRAM component seat for lane-speed rises (Swiss-listed, awkward for US-ticker readers); GLW only listed fiber name on AUO’s Aug 31 SEMICON Taiwan microLED CPO module release (10 m target, Ennostar epi, Tyntek receivers) — watch OFC for multicore/polymer bundle line; Avicena/Mojo private (MRVL is Mojo listed proxy); SKHY/MU indirect via post-HBM fabric power/latency and Avicena shareholding — HBM cycle sets the tape, microLED is a years-out option. Closing falsifiers: OCP October ALC demo (if ~2 Gbps@30 m on specialty imaging fiber → AEC extension, not scale-up candidate; if >4 Gbps on commodity polymer GI → both cost items resolve); Avicena year-end commercial product fiber/connector spec; Microsoft late-2027 partner name; December 2 earnings — another FY2028 first-revenue slip forces option recompute. July watch item (FY2027 sampling / FY2028 revenue) was reconfirmed September 1; schedule held, spec has not appeared — verdict handed to October. No listed pure play appeared in two months; the option-carrying name got cheaper.

## Framework / Mental Model

**Name:** Dispersion-physics objection → production-cost objection. Levers that contain chromatic dispersion inside a slow-and-wide architecture, then the four items that decide whether a contained link wins on 5–50 m scale-up economics, then ticker exposure ordered by who holds those cost items.

**Components.**

| Axis | Definition | How the source applies it |
|---|---|---|
| Three dispersion mechanisms | Chromatic (wavelength-dependent group delay), modal (multi-path in thick core), spatial crosstalk (neighbor leak) | Skeptics lump as “color interference”; MOSAIC/Avicena are parallel-core, not WDM — chromatic width of one emitter is the real handicap |
| Linewidth handicap | Laser <1 pm vs microLED >10 nm (~10,000×); GaN blue ~450 nm at peak silica dispersion vs NIR lasers at low-dispersion bands | Author Malitson calc: −770 ps/(nm·km) at 450 nm; 25 nm × 50 m ≈ 960 ps smear vs 500 ps @ 2 Gbps |
| Reach line without levers | ~20–30 m at ~2 Gbps lane speed for silica + broad blue spectrum | IEEE Spectrum 2022 ~10 m line; IEEE CS “only acceptable under 30 m”; Counterpoint March 2026 |
| Lever 1 — beam | TIR micro-lens: ±90° → ±12° cone; wafer-scale nano-imprint claim | MOSAIC: coupling up, crosstalk down |
| Lever 2 — fiber | Imaging / multicore / GI polymer-or-silica; one emitter across several cores | MOSAIC imaging fiber; Hyperlume patent NA/core/GI/material; Avicena multicore on 1 Tbps kit |
| Lever 3 — signal processing | NRZ + analog EQ only; no DSP/ADC/DAC; PCS FEC + Hamming + spare switchover | Dispersion contained, not eliminated; digital backend ~0.4 W |
| Contained reach evidence | Measured 2 Gbps@20 m; 1.6 Gbps@30 m; sim 2 Gbps@50 m / >8 Gbps@10 m; Avicena 30 m (2024) | Two independent demonstrations; Credo productizes 30 m |
| Hyperlume patent bound | Fiber-side dispersion IP; examples to 10 m; 30 m absent | Pre-acquisition IP (filed Feb 2025); do not equate patent → ALC 30 m |
| Econ item 1 — bundle/connector | Specialty fiber + alignment at ~1k lanes; 1–2¢/Gbps industry cost test | Xi Wang question; fluorinated GI ~half silica dispersion at 450 nm (eye-read of patent FIG. 7); Chromis GigaPOF historical not buyable |
| Econ item 2 — EQ ceiling | Analog-only lane-speed limit; lane count ↔ core/connector count | 2→8 Gbps cuts 800G lane need ~400→100; gap to 10 Gbps target still 2–3× |
| Econ item 3 — timing | 400/800G vs 1.6/3.2T deployment window 2027–28 | Nature Electronics denser-array roadmap; MSFT late-2027 commercialization |
| Econ item 4 — reliability | Multi-lane + hitless spare failover vs single-laser kill | Favors microLED; possible hyperscaler willingness-to-pay |
| Exposure order | Who holds light source vs who holds bundle/EQ cost | CRDO option most direct; MRVL/ams OSRAM analog+component; GLW sole listed fiber name; memory (000660/MU) years-out option; bottleneck names not all public |
| Falsifier pair | OCP Oct lane/speed/fiber type; Dec 2 FY2028 schedule | ~2 Gbps + specialty imaging → AEC extension; ≥4 Gbps + commodity polymer GI → both cost items resolve |

**Methodology.** Put the skeptics’ documents next to MOSAIC measured BER-vs-distance and the Hyperlume patent, grant the physics, then ask which levers already moved the reach line. Separate “link works” from “link wins on cost.” Rank tickers by who holds fiber-bundle and equalizer cost, not by who owns the GaN die. Hold Hyperlume patent claims to the distances actually tabulated (≤10 m). Treat AUO–Corning and SK hynix newsroom lines as direction signals, not product announcements. Hand commercial verdict to October OCP demo specs and the next earnings schedule print.

## Evidence

All figures below are single-sourced to this 2026-09-16 PhotonCap deep-dive unless a primary named in the piece is restated. Tags are `[1×: PhotonCap]` or `[1×: <primary> via PhotonCap]`. Author arithmetic marked `[est.: PhotonCap]`.

### Credo call, price, schedule

| Item | Figure | Tag |
|---|---|---|
| CRDO early July (prior piece) | ~$257 | [1×: PhotonCap] |
| CRDO 2026-09-14 close | ~$150; mkt cap ~$28B | [1×: TradingView via PhotonCap] |
| Drawdown | >40% in ~2 months while microLED news improved | [1×: PhotonCap] |
| Call date | Q1 FY2027 earnings 2026-09-01 | [1×: Credo / Motley Fool transcript via PhotonCap] |
| ALC reach (Brennan prepared + Q&A) | 30 m; “just step 1”; next step → scale-up | [1×: Credo call via PhotonCap] |
| OCP demo | October | [1×: Credo call via PhotonCap] |
| First ALC revenue | Fiscal 2028 (YE late Apr 2028) | [1×: Credo call via PhotonCap] |
| Q1 revenue | $479M; >2× YoY | [1×: Credo release via PhotonCap] |
| FY optical revenue target | >$600M (stood) | [1×: Credo call via PhotonCap] |
| Top-2 customers | 60% of quarter revenue | [1×: Credo call via PhotonCap] |
| Goldman 2026-09-10 | 3 yr micro-emitter work; 7 m AEC → 30 m; 75% smaller by volume vs 7 m AEC @ 200G/lane | [1×: Investing.com transcript via PhotonCap] |
| Prior FY core revenue | ~$1.3B last FY; NQ guide ~$530M; >$2B annualized run-rate | [1×: Credo via PhotonCap] |
| Valuation vs run-rate | ~$28B ≈ ~13× annualized run-rate | [1×: PhotonCap] |
| FY2027 sampling schedule | Still in place per March call restatement | [1×: Motley Fool Mar transcript via PhotonCap] |
| ALC product-page gap | Lane count, per-lane speed, total BW, connector spec not published | [1×: Credo ZeroFlap MicroLED page via PhotonCap] |
| Next earnings (schedule watch) | Expected 2026-12-02 | [1×: PhotonCap] |
| Hyperlume acquisition | Announced 2025-09-29 | [1×: Credo release via PhotonCap] |

### Skeptics’ physics and author dispersion arithmetic

| Item | Figure | Tag |
|---|---|---|
| IEEE Spectrum 2022 | LED incoherent → dispersion restricts ~10 m | [1×: IEEE Spectrum via PhotonCap] |
| Network World / Counterpoint Mar 2026 | Power granted; chromatic dispersion limits reach; cabling/rack cost; adoption hard without NVDA/AMD | [1×: Network World via PhotonCap] |
| IEEE Computer Society Dec 2025 | Wide divergence → coupling hard; dense MCF crosstalk; dispersion acceptable only <30 m | [1×: IEEE CS via PhotonCap] |
| Laser vs microLED linewidth (MSFT) | Laser <1 pm; microLED >10 nm (~10,000×) | [1×: MOSAIC / Microsoft via PhotonCap] |
| Silica material dispersion @ 450 nm | ~−770 ps/(nm·km) | [est.: PhotonCap from Malitson 1965] |
| Assumed spectral width | 25 nm | [est.: PhotonCap] |
| Pulse smear @ 50 m / 20 m | ~960 ps / ~385 ps | [est.: PhotonCap] |
| Bit period @ 2 Gbps | 500 ps | [est.: PhotonCap] |
| Silica dispersion @ 850 / 1310 nm | ~−84 / near zero | [est.: PhotonCap from Malitson] |
| Working lane-speed camp | ~2 Gbps; reach line ~20–30 m | [1×: PhotonCap synthesis] |

### MOSAIC measured / simulated results

| Item | Figure | Tag |
|---|---|---|
| Venue | ACM SIGCOMM 2025 (Benyahya et al., Microsoft Research) | [1×: MOSAIC via PhotonCap] |
| Prototype | 100-channel; experiments ran 25 channels at a time (hand-wiring) | [1×: MOSAIC via PhotonCap] |
| 20 m | 2 Gbps/ch; BER <10⁻⁶ (>100× below Eth/IB FEC threshold) | [1×: MOSAIC via PhotonCap] |
| 30 m | 2 Gbps edged over threshold → dropped to 1.6 Gbps | [1×: MOSAIC via PhotonCap] |
| Production-grade sim | 2 Gbps @ 50 m; >8 Gbps/ch within 10 m | [1×: MOSAIC via PhotonCap] |
| Micro-lens | TIR; ±90° → ±12°; wafer-scale nano-imprint claim | [1×: MOSAIC via PhotonCap] |
| Fiber | Imaging fiber (endoscope-class, up to ~10k cores); one μLED across several cores better | [1×: MOSAIC via PhotonCap] |
| Modulation / EQ | NRZ; analog EQ only; no DSP, no ADC/DAC | [1×: MOSAIC via PhotonCap] |
| FEC architecture | Ethernet PCS FEC kept; + Hamming + spare-channel switchover | [1×: MOSAIC via PhotonCap] |
| Power (one end, 800G) | 3.1–5.3 W vs laser 800G 9.8–12 W (same accounting) | [1×: MOSAIC via PhotonCap] |
| Digital backend power | 0.4 W (no DSP/ADC/DAC) | [1×: MOSAIC via PhotonCap] |
| 800G lane budget @ 2 Gbps | 400 data + spares → 460 channels | [1×: MOSAIC via PhotonCap] |
| Cost analysis in paper | Explicitly out of scope; “should be low” is a supposition | [1×: MOSAIC via PhotonCap] |

### Avicena, Hyperlume patent, memory / fiber side signals

| Item | Figure | Tag |
|---|---|---|
| Avicena ECOC 2024 | LightBundle reach 10→30 m; CEO color 100 m+ possible | [1×: Avicena via PhotonCap] |
| Avicena Aug 2026 | Shipped 1 Tbps evaluation kits; multicore bundle attached | [1×: Avicena via PhotonCap] |
| Avicena lane speeds | Eval kit 3 Gbps/ch; Nov 2025 demo 4 Gbps | [1×: Avicena via PhotonCap] |
| Hyperlume patent | US 2026/0261342 A1; filed 2025-02-28; published 2026-09-03 | [1×: USPTO via PhotonCap] |
| Inventors | Incl. Mohsen Asad (CEO), Hossein Fariborzi (CTO) | [1×: USPTO via PhotonCap] |
| Fiber params claimed | NA 0.17–0.7; core Ø 2–400 µm; GI; fluorinated polymer / PMMA / silica | [1×: USPTO via PhotonCap] |
| FIG. 8 @ 10 m chromatic BW | 2.8 GHz most samples; 5 GHz best | [1×: USPTO via PhotonCap] |
| Distances in patent | Background 1–10 m; examples 1/3/10 m; **30 m absent** | [1×: USPTO via PhotonCap] |
| Nature Electronics review | Kim et al.; published 2026-08-19; Fig. 4f μLED→microlens→PD array; no-SerDes parallel optical I/O | [1×: Nature Electronics via PhotonCap] |
| Review on μLED drawbacks | Wide spectrum, Lambertian beam, reach tens of meters — matter little inside short chip-to-chip CPO | [1×: Nature Electronics via PhotonCap] |
| Review power claim | Per-link power >half below laser AOC | [1×: Nature Electronics via PhotonCap] |
| Review roadmap color | Denser arrays + 4–8 Gbps/lane → 1.6–3.2 Tbps | [1×: Nature Electronics via PhotonCap] |
| SK hynix newsroom 2026-08-20 | Will keep working with partners on ultrathin photonic integration + massively parallel μLED optical interconnects | [1×: SK hynix Newsroom via PhotonCap] |
| AUO 2026-08-31 | microLED CPO module w/ Corning fiber solutions; Ennostar epi; Tyntek receivers; target 10 m; CPO + AOC uses | [1×: AUO / GlobeNewswire via PhotonCap] |
| Corning own statement | None — name only as AUO partner | [1×: PhotonCap] |
| Microsoft commercialization | With partners, late 2027 | [1×: Microsoft Source via PhotonCap] |

### Economics targets, specialty fiber, peer lane speeds, ticker sizing

| Item | Figure | Tag |
|---|---|---|
| Display Week 2026 industry targets | ~10 Gbps NRZ/lane; ~1,000 LEDs/bundle; 1–2¢/Gbps | [1×: Insight Media panel report via PhotonCap] |
| Xi Wang (Marvell) question | Can industry make billions of μLED-specific fiber arrays + connectors? | [1×: Insight Media via PhotonCap] |
| Fluorinated GI POF @ 850 nm | 0.0055 ns/(nm·km) vs silica/PMMA 0.0084 (~30%+ lower) | [1×: Koike/Keio 2000 via PhotonCap] |
| Chromis GigaPOF (historical) | >300 MHz·km @ 850 nm; 10GbE to 50 m w/ dispersion-compensating TRx; product exited | [1×: Chromis datasheet / successor site via PhotonCap] |
| Hyperlume FIG. 7 eye-read @ 450 nm | Fluorinated polymer dispersion coeff. ~½ of silica; PMMA larger than silica | [est.: PhotonCap eye-read of patent fig.] |
| ams OSRAM Mar 2026 array | ≥3 Gbit/s/lane; <2 pJ/bit; BER <10⁻¹⁵; into product development | [1×: ams OSRAM via PhotonCap] |
| ams OSRAM Aug Q2 | Started micro photodiode arrays on receive side | [1×: ams OSRAM via PhotonCap] |
| LEDinside 2027 launch | Secondary, not company-confirmed | [1×: LEDinside via PhotonCap] |
| MRVL Mojo deal | Largest investor; multi-generation development agreement Mar 2026; pixel-level redundancy mapping μLEDs↔fiber channels | [1×: Marvell release via PhotonCap] |
| MRVL sizing | Mkt cap ~$200B; 1y return >3× — μLED barely a share-price variable | [1×: TradingView via PhotonCap] |
| GLW sizing | Mkt cap ~$120B; 1y return >80% — μLED bundles not P&L-visible | [1×: TradingView via PhotonCap] |
| Memory exposure | All three memory makers on Avicena cap table (Samsung/Micron Series A 2022; SK hynix Series B 2025-05-14) | [1×: Avicena releases via PhotonCap] |
| Incumbent silica bundle makers | Corning, Sumitomo Electric, Fujikura — none publicly mass-producing DC μLED bundles today | [1×: PhotonCap] |
| Analog EQ seat | Overlaps Credo/Marvell SerDes circuit capability | [1×: PhotonCap] |

## Contradiction Check

**Supports, with a named frame shift, on [[Theses/CRDO - Credo Technology]].** If the live thesis still carries any residual “microLED reach physics may not clear row-scale 10–30 m” objection — or prices the July→September >40% drawdown as ALC-feasibility risk — this source challenges that framing: MOSAIC measured 20–30 m, Avicena demonstrated 30 m in 2024, Brennan productized 30 m on 2026-09-01 while reconfirming FY2028 revenue and October OCP. The honest support is for the **option’s technical existence**, not for the option’s NPV. What the source does *not* clear — and what should sit in Contradiction / Open risk for `/sync` — is production economics: ALC lane count, per-lane speed, total bandwidth, and connector are still absent from the ZeroFlap MicroLED product page; bundle + EQ cost are outside Credo’s light-source/SerDes seat; Brennan’s “multibillion dollar opportunity” attaches a number larger than today’s revenue to an undated/underspec’d option. Concentration (top-2 = 60% of quarter) and optical-multiple repricing remain the author’s preferred drawdown attribution — not ALC delay. **No conviction/status change.** Falsifiers to watch without writing triggers: OCP October demo prints ~2 Gbps@30 m on specialty imaging fiber → treat as AEC extension; ≥4 Gbps on commodity polymer GI → both econ items resolve; Dec 2 earnings another FY2028 slip → recompute option.

**Touches but does not fire [[Theses/MRVL - Marvell Technology]].** Mojo Vision multi-gen agreement + largest-investor seat is already known color; Xi Wang’s public fiber-array manufacturing question is new evidence that Marvell is doing the arithmetic on the bottleneck of a technology it invested in. At ~$200B cap, microLED remains a non-driver for share price. No Celestial / SerDes Conviction Trigger named in this source’s observables.

**Indirect, years-out on [[Theses/000660 - SK Hynix]] and MU-sleeve color.** Nature Electronics Fig. 4f + Aug 20 newsroom microLED interconnect language extend the Aug 20 PhotonCap CPO-track reading (Avicena cap table + review paper) without adding a product, partner name, or schedule. Explicit author instruction: do not read as SK hynix building microLED products. HBM cycle still sets the tape. **No-touch** on 000660 HIGH/LOW/CLOSE HBM/Rubin/Namics/Kinex/CXMT handles.

**Adoption-gate color only on [[Theses/NVDA - Nvidia]].** Counterpoint’s “hard without NVIDIA and AMD” is restated; no NVDA microLED product, roadmap, or CPO-vs-μLED verdict in this piece. Scale-up wiring context (copper-in-rack today; laser optics for 10–30 m) is ambient NVDA rack architecture color, not a thesis delta.

**Watch-only on [[Theses/GLW - Corning]] (or GLW watch note if no full thesis).** Sole listed fiber name on AUO’s development-stage 10 m microLED CPO module; no Corning primary release; not P&L material at ~$120B. Useful as the public proxy for econ item 1 — next OFC multicore/polymer bundle line is the watch, not a book add.

**Low-signal confirmation vs priors.** Relative to PhotonCap’s early-July five-listed-ticker microLED pile-in and the Aug 20 SKHY CPO track, this piece does not invent a new pure play and does not move memory names onto an earnings line. What changed is the **objection layer**: physics lost to measurement from two places (Microsoft + Avicena); cost (bundle + EQ) is now the binding constraint. A source that upgrades the objection from “does it work?” to “does it win at production cost?” is high-signal for CRDO option framing and low-signal for near-term live-book P&L on MRVL / 000660 / NVDA / MU.

## Source Excerpts

> “Key difference there is we will extend the length to 30 meters.” … “I think that is just step 1 for ALCs and the micro emitter technology. A next natural step forward on that is to apply that to what comes with the scale up opportunity.” — Bill Brennan, Credo Q1 FY2027 call, 2026-09-01 [2 via PhotonCap]

> “The physics the objection points at is real. But how far that physics has already been worked around is a matter of published numbers, and the numbers are ahead of the objection. … The biggest question is moving from whether it works to whether it works at production cost, and that cost is set by the fiber bundle and the equalizer. My read is that who holds those cost items decides the order in which the tickers get exposure.” — PhotonCap framing graf

> MOSAIC measured: 2 Gbps/channel @ 20 m with BER <10⁻⁶; at 30 m, 2 Gbps edged over FEC threshold so they dropped to 1.6 Gbps; production-grade simulation gives 2 Gbps @ 50 m and >8 Gbps/channel within 10 m [9 via PhotonCap]

> Hyperlume patent bound: “30 m appears nowhere in this patent. The existing microLED link distances in the background are 1 to 10 m, and the worked examples are 1 m, 3 m and 10 m. So writing that this application is the technology that made the ALC’s 30 m would be an exaggeration.” — PhotonCap §4

> Cost-test sentence: “If dispersion engineering can be folded cheaply into the bundle cost, the thesis holds. If it takes expensive specialty fiber, the cost eats the power advantage back. This is the sentence I held onto longest while writing this piece.” — PhotonCap §6

> Xi Wang (Marvell) at Display Week 2026: can the industry make billions of microLEDs — and billions of the fiber arrays and connectors specific to microLED links? Industry targets cited: ~10 Gbps NRZ/lane, ~1,000 LEDs/bundle, 1–2¢/Gbps [21 via PhotonCap]

> Falsifier pair: “If Credo demonstrates the ALC at OCP in October and publishes a lane count and per-lane speed that stay near 2 Gbps at 30 m, and the bundle still uses specialty imaging fiber, then this cable is an extension of the AEC, not a scale-up candidate. If instead per-lane speed clears 4 Gbps and the fiber is a commodity polymer GI bundle, the two items in the previous section resolve at once.” — PhotonCap §8

> Memory sleeve bound: “It should not be read as SK hynix building microLED products, but a memory company pointing at this path through its own channel is a fact. … Even if this piece’s thesis is right, the value that attaches to these two tickers [SKHY, MU] is an option years out.” — PhotonCap §5 / §7

> Exposure close: “the listed company most directly tied to the microLED thesis is still Credo alone, and the fiber and analog sides that actually decide the economics are either small units inside large caps or still private. … If you want the option itself, that is Credo. If you want the side that earns on component pricing when the option is exercised, that is ams OSRAM. If you are looking for the company that holds the bottleneck of this thesis itself, the names are not all on public record yet.” — PhotonCap §7
