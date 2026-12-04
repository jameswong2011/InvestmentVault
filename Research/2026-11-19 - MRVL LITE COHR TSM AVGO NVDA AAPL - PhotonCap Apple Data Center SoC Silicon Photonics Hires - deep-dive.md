---
date: 2026-11-19
tags: [research, Optical Networking & Photonics, Custom Silicon & Networking Semiconductors, MRVL, LITE, COHR, TSM, AVGO, NVDA, AAPL, TSEM, CRDO, GFS, GLW, ASX, AMKR, silicon-photonics, CPO, optical-IO, scale-up, Baltra, PCC]
sector: Optical Networking & Photonics
ticker: AAPL
source: 'https://photoncap.net/p/apples-data-center-soc-and-the-silicon'
source_type: deep-dive
publication: 'PhotonCap (Substack)'
title: 'Apple''s Data Center SoC and the Silicon Photonics Hires: Reading Four Job Postings'
source_words_basis: '4,591 words, TL;DR through section 7; excludes the pledge/share promo lines and the seven figure-caption lines'
capture_note: 'Full article text captured from the 2026-11-19 email edition (published 12:19 AEDT). Author data as of 17 Nov 2026; careers-site postings retrieved 17-18 Nov 2026.'
propagated_to: [NVDA, MRVL, CRDO, LITE, COHR, TSEM, TSM, AVGO, AAOI]
---

# Apple's Data Center SoC and the Silicon Photonics Hires: Reading Four Job Postings

## Thesis Delta

Consensus treats Apple as a non-participant in the AI-infrastructure optics trade. Its FY2026 capex fell about 30% to $9.0B while the hyperscalers guide to $135–220B each, so the optical names ([[Theses/LITE - Lumentum]], [[Theses/COHR - Coherent]], [[Theses/MRVL - Marvell Technology]]) are modelled on hyperscaler and Nvidia demand only, and Apple shows up for [[Theses/TSM - Taiwan Semiconductor]] and [[Theses/AVGO - Broadcom]] as a phone/Mac customer. PhotonCap's reading of four Apple careers postings implies something different: Apple is staffing a product-grade (mass production, BOM, vendor) programme to put silicon photonics and optical I/O at the package level of its own data center SoC. The author reads it as pointed at scale-up (chip-to-chip) links, not rack-to-rack networking. If that is right, one more custom-silicon house, and one of TSMC's largest customers, is moving toward compute-attached optics. That is the same architectural bet as Marvell's Celestial AI Photonic Fabric, and it adds a second, non-hyperscaler pull on CW lasers, SiPh foundry and fiber-attach capacity. The author is explicit that nothing here is a revenue event yet. No supplier is confirmed, no chip or date is named, and the most likely first Baltra generation is probably electrical. Conviction-trigger touches (flag only, for $sync): MRVL HIGH leg 3 (Celestial second named customer) is not touched, since Apple is a potential adopter of the same architecture and not a disclosed Photonic Fabric customer. MRVL Non-consensus Insight #3 (NVLink Fusion vs UALink containment) gets a new data point either way, because Apple sits on the UALink board while The Information reports it discussed NVLink Fusion for M8 servers. Nothing here changes conviction or status.

## Summary

PhotonCap monitors silicon photonics job postings on a regular basis to track demand. In early November Apple's careers site carried a new posting, "Silicon Photonics EPM, Data Center SoC" (San Diego and Cupertino). The same title has a September record, so either the seat is unfilled or Apple is adding headcount. Its first sentence states the optical-component bull case in Apple's own words: SiPh and optical I/O are becoming the foundation of next-generation data center SoCs, because electrical interconnects can no longer keep up on bandwidth, energy efficiency and reach. Against this, Apple's FY2026 10-K (filed early November) shows cash capex of $9.0B, down close to 30% from $12.7B, at a company worth more than $5T. A company spending less on facilities is hiring people to attach light to data center chips. The piece reads the postings line by line to work out where that light goes, and says it reads only as far as the text goes.

About twenty-five postings come up for "photonics" (17 Nov, multi-location duplicates counted once). Close to half belong to other groups: Biophotonics (health sensors) and the camera organisation behind Face ID and LiDAR. So Apple has at least two separate silicon photonics groups. Filtering to data center connectivity leaves four. The EPM role covers SerDes, TIAs, laser and modulator drivers, SiPh engines and optical I/O subsystems from concept through mass production, with 2.5D/3D packaging and near-packaged and co-packaged optics. The outside parties to manage are foundries, OSATs, and laser and optical component vendors. The other three share one title, "Silicon Photonics & Optical Packaging Eng", with the same job body at 3+, 10+ and 20+ years minimum experience (two posted late October, one mid-November; Austin and the Bay Area). That packaging title has existed for more than a year: there was a posting in October 2025, and mirror sites show records from February, April and May 2026. What is new this autumn is the programme manager seat with "Data Center SoC" in the title. The author puts most weight on the vocabulary. "Mass production", "BOM" and "high-volume production with optical component vendors, foundries and OSATs" are product-organisation words, not research-group words. The work sits in the back half of the process (fiber-to-chip coupling and assembly), where an earlier PhotonCap piece argued SiPh yield is actually decided ([[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]). The same data center hardware team has about twenty other open titles. One senior systems engineer posting says the team builds custom compute platforms behind Apple's services, designs its own circuits and boards, owns rack integration, and runs systems that span multiple racks.

The middle of the piece explains why Apple would want optics at all. Apple's spending is an order of magnitude below the hyperscalers. Its AI compute runs in two places: Private Cloud Compute on Apple-silicon servers in its own data centers, and, since June 2026, PCC extended to Google Cloud on Nvidia GPUs and Intel CPUs. Siri AI cloud costs sit in services cost of sales, so falling capex does not tell you which way AI spending is going. The M series is a single-package SoC with unified LPDDR memory (M5 Ultra up to 512GB). It is designed one-per-computer and has no disclosed link for tying dozens of chips together; Fusion and UltraFusion stop at the package edge. Chip-to-chip bandwidth matters once a single model is split across chips, which Apple's own October research showed paying off even across four Thunderbolt-linked Mac Studios. The author reads Apple's move of its heaviest models onto Nvidia GPUs as a sign that today's Apple-silicon servers cannot comfortably carry that work, and labels this his own interpretation. That gap is why Apple is reportedly building Baltra with Broadcom, and why it reportedly discussed NVLink Fusion for possible M8-family servers for outside sale (2029, not settled; see [[Research/2026-09-17 - NVDA - Apple NVLink Fusion M8 Baltra Servers - news]]).

The conclusion is deliberately hedged. The postings do establish optics integrated at package level close to a data center SoC. That this is a scale-up link is the author's own judgement. He bases it on the "short distances inside the board" phrasing, the term optical I/O, the uLED/uVCSEL qualification and Apple's January 2025 seat on the UALink Consortium board, and he lists the counter-readings himself. On supply, nobody is confirmed. He maps listed candidates per posting category: TSM/GFS/TSEM foundry, ASX/AMKR OSAT, LITE/COHR lasers, GLW fiber/connectors, plus his own additions of AVGO as design partner and CRDO/ams OSRAM/Avicena on micro-emitter links. He watches TSMC most closely, because Apple adopting TSMC's optical packaging at volume would validate that platform a step further, as Apple did for leading-edge logic. Tracking will be quarterly: whether the programme spreads into test, reliability and supply-chain postings, the February 2027 Apple capex print, whether Baltra's I/O is electrical or optical, OFC March 2027 papers with Apple-affiliated authors, and PCC hardware at WWDC in June.

## Framework / Mental Model

**Reading optics placement by location × use (PhotonCap's two-axis map).**

1. **Axis 1, where the optics sit (three locations):**
   - *Pluggable transceiver*: the oldest form, plugged into the front of the equipment.
   - *Switch CPO*: optical parts attached next to the network switch chip.
   - *Optical I/O on compute*: optics attached to the compute chip's package (co-packaged, or near-packaged on the board beside it).
2. **Axis 2, what is being connected (use):**
   - *Scale-up*: links that tie several chips into one logical body.
   - *Scale-out*: links between those tied-together blocks.
3. **Mapping rule:** location and use do not map one-to-one. Transceivers and switch CPO mostly serve scale-out, and compute optical I/O mostly serves scale-up, but there are exceptions. So the analyst has to establish *what is connected to what*, not infer use from location or light source alone. Credo's micro-emitter cable (up to 50m, aimed at scale-out/front-end) shows that short reach and micro-emitters do not by themselves mean scale-up.
4. **Methodology applied to job postings:** (a) filter postings by organisation and drop other photonics groups; (b) read vocabulary for stage (research words such as exploration, demo and papers versus product words such as BOM, mass production and vendor); (c) place each phrase on the location × use grid; (d) bring in outside facts (consortium seats, press reports) separately and label them as non-posting evidence; (e) separate "what the text says" from "my judgement"; (f) watch for *spread* into test, reliability and supply-chain roles rather than for *removal*, since a removed posting is ambiguous (filled or shelved).

## Evidence

| Item | Figure / fact | Tag |
|---|---|---|
| Apple FY2026 cash capex (PP&E) | $9.0B vs $12.7B FY2025, down close to 30% | [1×: PhotonCap citing 10-K] |
| Apple 5-year capex range | $9–13B a year; FY2026 at the low end | [1×: PhotonCap] |
| Apple market cap | >$5T (TradingView, 17 Nov 2026 close) | [1×: PhotonCap] |
| Amazon 2026 capex guide | ~$220B | [1×: PhotonCap] |
| Meta 2026 capex guide | $135–145B | [1×: PhotonCap] |
| Alphabet 2026 capex | ~$200B talked about | [1×: PhotonCap] |
| Microsoft capex (calendar-year basis) | roughly $170B | [1×: PhotonCap] |
| Apple-owned data centers | 8 (Maiden NC oldest; OR, NV, AZ, IA, Denmark, others) | [1×: PhotonCap citing Apple Apr 2026 release] |
| Apple US commitment | $500B over 4 yrs (Feb 2025), raised to $600B (Aug); includes components and payroll, not DC capex | [1×: PhotonCap] |
| Houston server factory | Announced Feb 2025; Foxconn reported as operator | [1×: PhotonCap, reports] |
| Apple "photonics" postings | ~25 (17 Nov; duplicates counted once); close to half in other groups | [1×: PhotonCap] |
| Data center SiPh postings | 4: 1 EPM (Data Center SoC) + 3 optical packaging eng (3+/10+/20+ yrs) | [1×: PhotonCap, Apple Careers] |
| EPM posting | Early Nov 2026; San Diego and Cupertino; prior record Sep 2026 | [1×: PhotonCap] |
| Packaging postings | Late Oct (3+, 10+ yrs), mid-Nov (20+ yrs); Austin and Bay Area | [1×: PhotonCap] |
| Packaging title history | Oct 2025 posting; mirror records Feb, Apr, May 2026 | [1×: PhotonCap] |
| Other DC hardware titles open | ~20 (server-management firmware, system integration, debug, product design) | [1×: PhotonCap] |
| PCC utilisation (Mar 2026) | ~one-tenth of PCC server capacity in use; some servers still in warehouses; unconfirmed by Apple | [1×: The Information via PhotonCap] |
| PCC on Google Cloud | Announced June 2026; uses Nvidia GPUs and Intel CPUs | [1×: PhotonCap citing Apple] |
| M5 Ultra | 4 dies (2× M5 Max via UltraFusion; each Max = 2 dies via Fusion); up to 512GB unified memory; announced Aug 2026 | [1×: PhotonCap] |
| M5 Pro memory | LPDDR5X | [1×: Counterpoint teardown via PhotonCap] |
| Apple internal AI servers | Reported on M2 Ultra and struggling (Jul 2026); M5-based server model number seen in PCC software (Feb 2026) | [1×: The Information; 9to5Mac via PhotonCap] |
| Apple Oct 2026 research | Up to 4 M5 Ultra Mac Studios over Thunderbolt 5; model that fits on one machine ran faster when split | [1×: PhotonCap] |
| Baltra | First reported Dec 2024 as Broadcom co-development; Kuo (Jan 2026) said 2H26 mass production; Jul 2026 report said 2026 debut fell through | [1×: reports via PhotonCap] |
| M8 AI servers for outside sale | Weighing NVLink Fusion; possible 2029 launch; may be dropped | [1×: The Information, Sep 2026] |
| NVLink Fusion medium | Runs over photonics or electrical interconnects (Nvidia, late Aug 2026) | [1×: PhotonCap citing Nvidia] |
| UALink | Apple joined the Consortium board Jan 2025 | [1×: PhotonCap] |
| Credo micro-emitter cable | Up to 50m; uses listed as scale-out and front-end (Oct 2026) | [1×: PhotonCap] |
| ams OSRAM | Micro-emitters used in a Credo cable demo (Nov earnings release) | [1×: PhotonCap] |
| Lumentum | Under acquisition agreement announced by Marvell early Nov 2026 | [1×: PhotonCap] |
| Existing Apple supplier ties | Coherent (Face ID lasers), Corning (iPhone glass), Broadcom (wireless), Amkor (Apple among first customers of Arizona plant) | [1×: PhotonCap citing Apple Oct 2026 release] |
| Next checkpoints | Apple earnings early Feb 2027; OFC Mar 2027; WWDC Jun 2027; careers re-check quarterly | [1×: PhotonCap] |

**Candidate supplier map (author's, none confirmed for this programme):**

| Category (posting-named unless noted) | Listed candidates | Existing Apple tie / status |
|---|---|---|
| SiPh foundry | TSM, GFS, TSEM | TSMC makes A/M series and has its own optical packaging platform (most natural picture); GF and Tower long-time outside PIC fabs |
| OSAT (fiber-to-chip at volume) | ASX, AMKR | Narrow category; demo capability ≠ HVM qualification; Amkor Arizona has Apple as an early customer |
| Lasers (CW for CPO) | LITE, COHR | Main CPO CW-laser suppliers; Coherent already supplies Face ID lasers; Lumentum's pending Marvell deal has unknown effect on Apple's choice |
| Fiber and connectors | GLW | Corning supplies iPhone glass; many private and Asian peers |
| Design partner (author-added) | AVGO | Reported Baltra partner with its own CPO products; Apple also wrote joint supplier development into postings |
| Micro-emitter links (author-added) | CRDO, ams OSRAM (not US-listed), Avicena (private) | Based on one preferred-qualification line (uLED/uVCSEL); weight lightly |

## Contradiction Check

- **[[Theses/MRVL - Marvell Technology]], Non-consensus Insight #2 (Celestial Photonic Fabric is a memory-disaggregation / scale-up architecture, not a CPO re-skin): supports, indirectly.** PhotonCap explicitly names Photonic Fabric as the best example of the compute-package optical-I/O idea, and reads Apple's postings as aimed at the same chip-to-chip / package-attached slot. A second custom-silicon designer converging on package-level optical I/O strengthens the "this becomes a rack primitive" leg. It is not evidence Apple buys from Marvell: Apple is building in-house teams with foundry/OSAT/vendor co-development, and the author repeats that Photonic Fabric is slow moving from demo to volume. **Insight #3 (NVLink Fusion as UALink containment):** Apple is a two-sided data point. It sits on the UALink board, yet reportedly discussed NVLink Fusion for M8 servers. The author warns that the NVLink Fusion report and the July report share one outlet, so they are not independent.
- **[[Theses/LITE - Lumentum]], Non-consensus Insight #3 (the SiPh foundry buildout is paradoxically bullish for InP lasers):** supports in mechanism. Apple's EPM posting explicitly lists laser and optical component vendors among outside parties, and every SiPh optical I/O engine needs an external light source. But the source states no Apple–Lumentum link. The pending Marvell acquisition ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]) adds an open question: a merchant laser vendor owned by a custom-silicon competitor could matter to an in-house designer's sourcing. The author says only that the effect is unknown.
- **[[Theses/COHR - Coherent]]:** marginally supportive. Coherent is the only listed laser candidate with an existing, disclosed Apple laser relationship (Face ID, in Apple's October US manufacturing partner list), but the author says an open relationship is not a win.
- **[[Theses/TSM - Taiwan Semiconductor]], Outstanding Question #5 (Apple revenue contribution trajectory) and the Apple-share bear case:** this pushes slightly against the "Apple share erodes as iPhone saturates" leg. If Apple's data center SoC adopts TSMC optical packaging at volume, Apple becomes a validation customer for TSMC's SiPh/CPO platform as it has been for leading-edge logic. The author calls this "only a possibility" and keeps GF/Tower in play for the optical devices.
- **[[Theses/TSEM - Tower Semiconductor]] (HIGH leg on 2027 SiPho deliveries):** not touched. Tower is named only as a capable candidate for optical devices, with no confirmed relationship.
- **[[Theses/AVGO - Broadcom]]:** neutral to mildly supportive of the Apple-relationship repair already logged (the >$30B wireless/FBAR agreement). Broadcom is the reported Baltra partner and has its own CPO products, but how far its role reaches into the optics is not public, and Apple's in-house hiring cuts against a full outsourcing read.
- **[[Theses/NVDA - Nvidia]]:** Apple moving its heaviest PCC models onto Nvidia GPUs in Google Cloud (Apple-stated GPU use; the "can't carry it" reading is the author's) is a small positive for Nvidia demand from a self-silicon holdout. The NVLink Fusion branch for M8 servers (2029, unsettled) is an optional future Fusion licensee, not a near-term revenue line.
- **[[Theses/CRDO - Credo Technology]]:** low weight. One preferred-qualification line (uLED/uVCSEL) keeps micro-emitter links in the candidate pool. The author's own framework says the light source does not settle the use, and his earlier microLED dispersion work ([[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]]) ties these links to short reach.
- **Honest read:** this is a low-signal-for-revenue but high-signal-for-direction source. It confirms the vault's existing prior that compute-attached optical I/O is spreading beyond Nvidia and the hyperscalers ([[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]], [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]). It challenges nothing in the optical theses, and it carries no near-term earnings consequence. It also gives a modest counterweight to [[Macro & Technology/Sustainability of AI Capex]]: the most capex-light megacap is still investing in AI-server interconnect, through opex hiring and rented cloud rather than capex.

## Source Excerpts

- On the EPM posting's opening line: "silicon photonics … and optical I/O are becoming the foundation of next-generation data center SoCs, and that electrical interconnects can no longer keep up on bandwidth, energy efficiency and reach. It's a sentence I see every day in investor decks from optical component companies, and this time Apple wrote it in its own job posting."
- On vocabulary as the signal: "Setting a bill of materials and going to high-volume production is the vocabulary of a product organization. That's the vocabulary, of course, and nowhere do the postings say which chip this goes into or when."
- On capex scale: "Apple's number is a result for the fiscal year that ended in September, the other four are full-year outlooks, and each company treats leases differently. Even allowing for that, the gap is an order of magnitude."
- On the scale-up call: "The postings do say that optics are integrated at the package level, close to the data center SoC. That this is a scale-up link is my judgment … The pieces fit together, and that's different from confirming Apple's product plan."
- On first-generation timing: "If light goes in from the first generation, that's much faster than I expect, and I think the odds of that are low."
- On TSMC: "Apple is a customer that has used TSMC's leading-edge processes early and at volume. If the same thing happens in optical packaging, volume validation of that platform moves up a step. For now that's only a possibility."
- On revenue: "There's nothing to say on revenue yet. When the optical parts go in, how many, and at what price are all undisclosed, so there's no basis for working out how much goes to which company."
- On falsification: "If a year passes with no such postings and no related technical presentations, I'll set aside my call, which read progress from the mass production vocabulary of the postings alone."

Related: [[Sectors/Optical Networking & Photonics]], [[Sectors/Custom Silicon & Networking Semiconductors]], [[Sectors/Compute & AI Compute Accelerators]], [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]], [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]], [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]], [[Research/2026-07-14 - AAPL - John Ternus CEO Succession - deep-dive]], [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]].
