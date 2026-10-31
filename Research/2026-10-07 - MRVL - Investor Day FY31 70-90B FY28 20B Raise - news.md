---
date: 2026-10-07
tags: [research, daily-intel-triage, semiconductors, custom-silicon, optical-dsp, news, MRVL, NVDA, AVGO]
sector: Custom Silicon & Networking Semiconductors
ticker: MRVL
source: 'https://finance.biggo.com/news/bb924909-47be-43c8-a715-1f8d819d9732'
source_type: news
propagated_to: [MRVL]
---

# Marvell Lifts Fiscal 2028 Revenue Target to $20 Billion, Sets 2031 Goal of Up to $90 Billion

## Thesis Delta
Consensus going into the 6 October 2026 Investor Day modelled [[Theses/MRVL - Marvell Technology]] as a custom-silicon second-seat story with a ceiling: about $18.2B of FY28 revenue (LSEG, essentially the August $18B guide) and roughly $45–47B for FY31 (Piper Sandler ~$45B, Visible Alpha $46.85B average), and the thesis itself frames the swing variable as rented custom seats that churn (Insight #1, Insight #5). BigGo Finance's 6 October report, read alongside the full Investor Day transcript, implies the market has the *mix* wrong rather than just the level: FY28 moves to ~$20B and the first FY31 range is $70–90B, but the incremental $2B for FY28 is attributed to connectivity (scale-out optics, scale-up optics, switching), and at the FY31 midpoint ~$47.5B of the $80B is interconnect plus switching/storage versus ~$30B custom. Custom FY29 rises to >$12B, which management describes as "more than triple" FY28, so FY28 custom is implicitly below ~$4B [est.] and the FY28 raise carries almost no new custom risk. The thesis's three-engine weighting (rented custom / owned optics / bought fabric) should therefore be re-read as a connectivity-first plan whose largest unproven leg is scale-up optics, where Marvell says it has "virtually no revenue" today — that is the Celestial/Photonic Fabric binary of Insight #2, not the custom seat. Conviction-trigger touches (flag only, for `/sync`): HIGH trigger #2 (Trainium 3 ≥400K allocation) and CLOSE trigger #3 (Trainium 4) are untouched — Trainium is not named in the transcript; HIGH trigger #3 (Celestial PO / tape-out) gets colour but no disclosed PO; CLOSE trigger #1 (FY28 custom below a $3.6B implied run-rate) sits close to the implied FY28 custom base and needs the Q3/Q4 FY27 segment disclosure to resolve. No conviction or status change proposed.

## Summary
BigGo Finance reports that Marvell used its 6 October investor day (a Tuesday, in New York) to lift its fiscal 2028 revenue forecast to roughly $20B — above the $18.2B LSEG consensus and the $18B guide issued in August, which had itself been raised from $16.5B — and to set a first-ever fiscal 2031 range of $70–90B. Chief Executive Matt Murphy framed FY28 as ~67% growth on the ~$12B FY27 outlook, and the article stresses that reaching even the bottom of the FY31 range needs ~54% compound annual growth for five years (~61% for the top), against $8.2B of FY26 revenue and 42% growth that year. The shares rose more than 7% intraday to the highest level since June, with Broadcom up about 4% and connectivity peers Astera Labs (~8%) and Credo (~6%) rallying in sympathy. Murphy sized Marvell's AI addressable market at up to $400B by 2030, citing custom programmes with Amazon, Alphabet and Microsoft.

The article's mechanism is two mutually reinforcing engines: custom chips that hyperscalers design to cut cost and reduce dependence on Nvidia, and connectivity — the optical and networking chips that move data between those processors. More processors generate more traffic, which needs more optical links and therefore more Marvell silicon. At the $80B FY31 midpoint, BigGo puts ~$30B in custom and ~$37.5B in interconnect, with ~$18B of FY28 revenue expected from data centre. Custom revenue for FY29 is now targeted at more than $12B (from more than $10B). Two relationships complicate the "alternative to Nvidia" framing: Nvidia invested $2B in Marvell in March and brought it into NVLink Fusion, giving Marvell a route into Nvidia-architecture data centres even as its customers design alternatives; and the July Google agreement (inference accelerators, storage controllers, NICs, memory-interface controllers and near-memory compute tied to the TPU ecosystem) could generate up to $120B of sales through FY33 if milestones are hit, with a warrant for up to ~59M shares vesting one tranche per $500M of purchases. BigGo notes Murphy said in August that the main revenue impact from those programmes arrives in FY29 and beyond, and calls the higher custom target the first updated sizing since then.

The remainder of the article is about capacity and context: the $3.25B Celestial AI acquisition (closed February) whose Photonic Fabric moves optical I/O from the die edge into the package, GlobalFoundries' expanded silicon-germanium capacity at Burlington, Vermont for transceivers and co-packaged optics, and Taiwan-made DSPs (1.6T on TSMC 3nm, first to 2nm, talks on A14 for 2028 volume). It closes on momentum — the FY28 target has risen about 54% over ten months, Q2 FY27 revenue was $2.739B (+37%) with data centre $2.17B (+46%), Bank of America's Vivek Arya named Marvell a top-five chip pick on 30 September, and the stock is up ~217% over twelve months. Because the article is a short news synthesis, this note uses the free Investor Day transcript (stockanalysis.com) and the MarketBeat recap (via Yahoo Finance) as second sources for segment bridges, the FY31 margin model and management qualifiers; every figure below carries its provenance.

## Evidence

**Headline targets**

| Item | Figure | Tag |
|---|---|---|
| FY26 revenue (actual) | $8.2B, +42% YoY; data centre $6.1B (~75%) | [2 sources] |
| FY27 revenue outlook | ~$12B (unchanged; ~47% growth) | [2 sources] |
| FY28 revenue target | ~$20B (from $18B Aug; $16.5B before) — ~67% YoY | [3 sources] |
| FY28 consensus before event | $18.2B | [web: finance.biggo.com] (LSEG) |
| FY28 data-centre revenue | ~$18B, growth ~80% | [2 sources] |
| Source of FY28 +$2B | Interconnect / scale-up optics / switching | [web: qz.com; stockanalysis.com transcript] |
| FY31 revenue range | $70–90B; $80B midpoint (~10× FY26) | [3 sources] |
| FY31 Street before event | Visible Alpha $46.85B (4 analysts); Piper ~$45B | [web: finance.biggo.com] |
| Implied CAGR FY26→FY31 | ~54% (low) to ~61% (high) | [web: finance.biggo.com] |
| FY28 target drift | ~+54% in ~10 months; ~$13B "less than a year ago", raised five times | [web: benzinga.com] |
| Stock reaction 6 Oct | >7% intraday (BigGo) vs +3.99% at $282.08 at Benzinga publication / ~4% on the day (Quartz) | [3 sources, differ by timing] |

**FY31 midpoint bridge and TAM**

| Segment | FY31 midpoint revenue | Implied CAGR (mgmt) | CY30 TAM (mgmt) | Tag |
|---|---|---|---|---|
| Interconnect | ~$37.5B | ~65% | ~$65B (~65% CAGR) | [2 sources] |
| Switching & storage | ~$10B | ~45% | ~$85B (~40% CAGR) | [web: finance.yahoo.com; transcript] |
| Custom | ~$30B (">$12B FY29") | ~80% | ~$235B (~55% CAGR) | [2 sources] |
| Comms & other | ~$2.5B | low single digit | ~$15B | [web: finance.yahoo.com; transcript] |
| Total | ~$80B | 55–60% | ~$400B (~$385B DC) | [3 sources] |
| Data-centre revenue FY31 | $67.5–87.5B (55–70% growth band) | — | — | [1×: transcript] |
| DC capex CY30 assumed | ~$3T, ~35% CAGR CY25–30, decelerating in outer years | — | — | [2 sources] |
| FY26 mix | ~30% compute / ~70% connectivity | — | — | [1×: transcript] |
| Custom FY26 base | ~$1.5B; FY29 ">3×" FY28 → FY28 custom ≲$4B | — | — | [1×: transcript; est.] |
| Custom share of CY30 custom TAM | ~13% (Stifel's math, not disputed) | — | — | [1×: transcript] |

**FY31 financial model (CFO Dan Durn)**

| Item | Target | Tag |
|---|---|---|
| Non-GAAP gross margin | 56–59%, mix-dependent (low end needs custom upside) | [2 sources] |
| Operating margin | 44–46%; ~6 pts above prior LT target; opex grows ~½ revenue rate | [2 sources] |
| Tax rate / FCF margin | 15% / >36% over time | [2 sources] |
| Non-GAAP EPS FY31 | >$30 at revenue midpoint ("30 in 30") | [2 sources] |
| Capital return | >50% of FCF on average over time | [2 sources] |

**Segment and programme colour**

| Item | Figure | Tag |
|---|---|---|
| Custom customers | Shipping to all four US hyperscalers; strategic agreements with AWS (2024, five-year; CPO added after Celestial), NVIDIA, Google | [2 sources] |
| Google agreement | "$120 billion opportunity over six and a half years" for TPU-attach custom, separate from connectivity; ~59M-share warrant, 1 tranche / $500M | [2 sources] |
| Optical DSP | Multibillion-dollar annual revenue; 1.6T in volume, 3.2T in development | [web: finance.yahoo.com] |
| Analog business | Moving toward >$1B annual revenue | [web: finance.yahoo.com] |
| DCI | ~$500M FY26 → >$1B FY28 | [web: finance.yahoo.com] |
| Scale-out switching | >$1B next fiscal year on 51.2T; 100T still ahead | [2 sources] |
| Storage | Already >$1B, double-digit growth assumed | [1×: transcript] |
| Scale-up optics | "Virtually no revenue" today; strong growth from next year | [1×: transcript] |
| UALink switching | U115 releasing next year, "being deployed at one of the industry's leading hyperscalers"; U230/U460 behind | [1×: transcript] |
| Q2 FY27 DC annualised | $8.7B (≈4× FY24 $2.2B) | [1×: transcript] |
| Nvidia investment | $2B (March) + NVLink Fusion membership | [web: finance.biggo.com] |
| Celestial AI | $3.25B, closed February | [web: finance.biggo.com] |
| Supplier forecasts | Five-year forecasts given to key suppliers; capacity reserved | [2 sources] |
| Cumulative platform investment | ~$40B over 10 years | [1×: transcript] |

## Contradiction Check
**Challenges** [[Theses/MRVL - Marvell Technology]] §Summary and Insight #1 weighting. The thesis treats custom as the rented, churn-prone engine that the multiple hangs on; management's own FY31 bridge makes connectivity roughly 60% of the midpoint (interconnect $37.5B + switching/storage $10B) and attributes both FY28 raises (August and October) to connectivity rather than custom. Insight #1's "~60% GM ceiling" is not contradicted — Durn explicitly said the low end of the 56–59% FY31 gross-margin range requires custom upside, i.e. custom remains margin-dilutive — but the thesis's sense of where the risk sits should migrate from custom-seat churn toward execution of a connectivity ramp the company is underwriting with five-year supplier forecasts.

**Supports with a caveat** Insight #4 (LPO self-cannibalisation / blended GM). A 56–59% long-term range straddles the falsifier ("blended non-GAAP GM holds ≥58% for four quarters"); management describes mix as "a bit of a hedge" — connectivity outperformance pushes GM toward 59%. That is the opposite of the vault's assumption that optics is where margin compresses. The note cannot resolve it: none of the sources split DSP versus LPO margin.

**Untested** Insight #5, Outstanding Question #2, HIGH trigger #2 and CLOSE trigger #3. Chris Koopmans' line that Marvell needs "no new home run design wins or any new sockets" to hit the plan is a claim against the bear-case "seat churn compounds" driver, but neither BigGo nor the transcript names Trainium — the AWS socket question still resolves at re:Invent, as §Catalysts already says. CLOSE trigger #1 (FY28 custom path below a $3.6B implied run-rate) is not breached, but the "more than triple to >$12B" language puts FY28 custom near ~$4B [est.], so the margin of safety is thinner than the headline raise suggests.

**Supports** Insight #3 / Outstanding Question #4 (hedged across all scale-up fabrics). Koopmans listed the NVIDIA agreement (optics and photonics, NVLink Fusion scale-up networking, AI RAM) alongside AWS and Google, while Lazovsky's networking group laid out ESUN Ethernet scale-up switches and a UALink U115 switch deploying at a leading hyperscaler. That is the first named Marvell UALink switch product (U115) tied to a hyperscaler deployment in the vault's MRVL record (prior notes carried only the XConn team and T100 ESUN support) — it partly answers "hedged-everywhere means sub-scale?" in Marvell's favour, though the transcript gives no revenue. BigGo's "partner as well as rival" framing (Nvidia's $2B stake) is consistent with the containment reading rather than against it.

**Colour, not proof** Insight #2 and HIGH trigger #3 (Celestial). Dave Lazovsky (ex-Celestial CEO) said Marvell "won a major socket recently" in optics and has hyperscaler wins in "Flat Pipe", and scale-up optics starts growing next year — but no PO, tape-out date or named customer was disclosed, so the trigger is not touched in a countable way.

**Valuation pressure on the thesis** §Bull Case valuation targets ($210–245 base, $250–270 with Celestial) were built on FY28 $16.5B; the stock printed $282.08 on 6 October [web: benzinga.com], above the top of the bull band. The FY31 model (>$30 EPS) is new information the thesis has not priced. That calls for a thesis refresh via `/sync`, not a conviction change from one event.

**Second-order book read.** [[Theses/NVDA - Nvidia]] §Bear Case (hyperscaler custom ASICs maturing) gets a supplier-side data point — ~$235B CY30 custom TAM at ~55% CAGR and ~$30B for Marvell — but Marvell's NVLink Fusion positioning keeps part of that custom wave inside Nvidia's fabric. [[Theses/AVGO - Broadcom]] (unheld) §Risks "custom ASIC commoditisation" is touched. Marvell's ~13% custom-TAM share target is roughly the share the AVGO thesis already assumes (~13–15%), so the event says Marvell's custom share stays put, not that it gains. [[Theses/TSM - Taiwan Semiconductor]] and the book's equipment names ([[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/KLA - KLA Corporation]]) get only a demand-signal read: a fabless plan to go from $8.2B to $80B rests on leading-edge TSMC capacity (3nm/2nm, A14 talks), which matches MRVL Risk #7 (Taiwan concentration). The exogenous dependency remains [[Macro & Technology/Sustainability of AI Capex]]: the plan assumes ~$3T CY30 data-centre capex at a decelerating ~35% CAGR, so Bear-case driver #4 / Risk #9 (capex regime change) still sets the multiple independently of execution. Asked about cycle risk in Q&A, Murphy called the FY31 range "a three-year kind of a pick, not a five-year" because FY28's ~$20B is already in line of sight, while conceding "we are all exposed if the world turns upside down".

## Source Excerpts
> "The new fiscal 2028 outlook, announced during Marvell's investor day, tops the $18.2 billion consensus estimate compiled by LSEG. It also marks a significant step up from the $18 billion guidance issued in August, which itself had been raised from $16.5 billion." — BigGo Finance, 6 Oct 2026

> "At the midpoint of $80 billion, that figure dwarfs the $46.85 billion average estimate from four analysts surveyed by Visible Alpha. Piper Sandler had modeled about $45 billion for fiscal 2031 before the event, meaning even the bottom of Marvell's new range sits more than 50% above that projection." — BigGo Finance

> "We now expect custom revenue in FY 2029 to more than triple from FY 2028, reaching more than $12 billion and putting us well above our prior $10 billion target." — Investor Day transcript (custom segment presentation)

> "Scale-up optics, which is part of this, that's all in front of us. We have virtually no revenue in this area today, with strong growth beginning next year, and we already have significant traction." — Investor Day transcript (interconnect bridge)

> "We got all the demand and the supply I need to hit the $20 billion next year. We can certainly 4x from that with the wind at our back. We don't need any new home run design wins or any new sockets." — Chris Koopmans, President and COO, Investor Day transcript

> "The low end of the gross margin range, it likely requires a significant upside to the base case revenue forecast for our custom silicon business." — Dan Durn, CFO, Investor Day transcript

> "We're building now and will be releasing next year a UALink U115 switch that is being deployed at one of the industry's leading hyperscalers." — Dave Lazovsky, Investor Day transcript

Also reported by: [Investor Day 2026 transcript — stockanalysis.com](https://stockanalysis.com/stocks/mrvl/transcripts/724088-investor-day-2026/) · [MarketBeat via Yahoo Finance — Marvell targets up to $90B](https://finance.yahoo.com/technology/ai/articles/marvell-technology-targets-90b-revenue-200205162.html) · [Quartz — Marvell investor day FY31 target](https://qz.com/marvell-investor-day-fiscal-2031-revenue-target-100626) · [Benzinga — stock jumps on $90B goal](https://www.benzinga.com/news/26/10/62198187/marvell-investor-day-stock-jumps-90-billion-revenue-target). Prior vault context: [[Research/2026-08-29 - MRVL - Q2 FY27 Record Revenue FY28 Raise - news]] (FY28 $18B raise, Google warrant), [[Research/2026-10-03 - MRVL - 1.6T Optical DSP Yield Power Ramp - news]], [[Research/2026-10-03 - MRVL NVDA - Vultr HPE Helios Open Ethernet UALoE - news]], [[Research/2026-09-21 - MRVL - GF SiGe Burlington Optical Capacity Expand - news]]; sector context [[Sectors/Custom Silicon & Networking Semiconductors]] and [[Sectors/Optical Networking & Photonics]].
