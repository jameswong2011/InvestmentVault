---
publish: true
date: 2026-08-16
tags: [thesis, semiconductors, photonics, optics, EML, CPO, COHR]
status: draft
conviction: medium
sector: Optical Networking & Photonics
ticker: COHR
source: FQ4'26 earnings (2026-08-12) + [[Research/2026-08-08 - LITE COHR Laser Market Repriced by Scale-Up CPO - deep-dive]] + PhotonCap/Irrational Analysis Q4 FY26 recaps + web research
key_metrics_last_refreshed: 2026-12-31
quartr_id: 3554
---

# COHR — Coherent Corp

## Summary

Coherent reported $2.37bn fiscal Q1 sales and 40.6% adjusted gross margin, but operating cash flow was negative $92.7m as inventory reached $3.34bn. At $230.50 on 8 December, using the share count implied by the note’s 2 December capitalisation gives about $45bn of equity, or ~4× its FY27 revenue assumption before net debt; the apparent discount to peers depends on how much cash is needed to bring the new capacity into volume. [Fiscal Q1 results, 4 November](https://ir.coherent.com/news-releases/news-release-details/coherent-corp-reports-first-quarter-fiscal-2027-results) [~$20B five-year PhotonLink agreement](https://web.quartr.com/m/sources/s50253177276298900519641) · [~$15,000 of optical content per 100 Tbps chip](https://web.quartr.com/m/sources/s69933693894842425931218)

## Key Non-consensus Insights

- **Scale-up is where PhotonLink's revenue sits, and the $20B agreement is a scale-up commitment in all but name**
  - **Consensus:** The CPO debate is run on scale-out switch timing and on whether Nvidia's NVL576 ships in 2027; Coherent's agreement is read as generic 'AI optics visibility', and because Damnang's company map names Lumentum and omits Coherent from Nvidia's CPO chain ([[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]), CPO upside is assumed to accrue to Lumentum.
  - **Variant:** Management's content figure is $150 per Tbps of chip I/O converted to optics, and a Rubin-class accelerator carries 14.4 Tbps of scale-up I/O against 1.6 Tbps of scale-out, so the same accelerator exposes ~$720 of PhotonLink ceiling content when its scale-out switches go CPO and ~$4,300–8,600 when its scale-up links leave copper [est.]. A single customer averaging $4B a year would need ~5.6M accelerators a year of fully CPO-converted scale-out at full content (over a fifth of 2030 industry units on Damnang's model, at a CPO share more than three times what that model assumes) but only ~0.5–0.9M accelerators a year of optical scale-up, which is one hyperscaler's fleet; the agreement is thus only reconcilable with scale-up. The customer is also not Nvidia, so Coherent's scale-up clock is a custom-silicon and hyperscaler clock, and NVL576 slippage, the market's proxy for 'CPO delay', is the wrong watch for this name. Full arithmetic in §Business Model → Scale-up CPO: sizing the revenue.
  - **First confirming observable [2027-05 → 2028-05]:** PhotonLink above $100M in the March 2027 quarter (scale-out, proves the product ships at volume); first scale-up CPO/NPO shipments by the December 2027 quarter; agreement revenue recognised in the March 2028 quarter; customer deposits visible as contract liabilities in a 10-Q.
  - **Falsifier:** PhotonLink exits calendar 2027 below $250M a quarter, or the agreement's start slips past mid-2028, or the customer turns out to be buying passives and single-wavelength scale-out content only (= → LOW trigger).

- **The price embeds a plateau after FY28; the Street's out-years already carry the scale-up leg, so the gap sits between the price and the estimates**
  - **Consensus:** The tape treats booked calendar 2027 and 2028 as the top of a pluggable cycle funded by negative free cash flow: the stock fell 13% to $169.76 the session after a beat-and-raise print and, at 16x FY28E, still trades on a cyclical-peak multiple after a 54% rebound [FMP].
  - **Variant:** The leg that begins in early 2028 is greenfield (copper links becoming optical, with no pluggable revenue cannibalised), anchored by a contract that carries an upfront customer payment, and on management's framing a technology transition that proceeds whether or not data-centre capex grows; our base case has scale-up alone earning ~$8 of EPS by calendar 2030 [est.], against FY28 consensus of $16.09 that contains only the first two quarters of the agreement. The caution runs the other way on estimates: FY30 consensus revenue of $28.8B (8 analysts) already requires ~$6B of PhotonLink plus a ~27% CAGR in everything else from FY27, so there is no upside to Street numbers in our base case, and what remains mispriced is the multiple the market pays once a second curve prints behind the first. Estimates past FY28 rest on two to eleven analysts and deserve to be held loosely.
  - **First confirming observable [2027-08]:** FQ4'27 print with the first $3B quarter, an FY28 frame that reaffirms the PhotonLink run-rate and the early-2028 agreement start, and broader sell-side coverage of FY29.
  - **Falsifier:** FY28 consensus EPS revised below ~$14 on pluggable pricing or gross margin, meaning the base business erodes faster than scale-up adds.

- **The 6-inch cost lead still has not reached margin, and scale-up CPO now competes with insourcing for the same wafers**
  - **Consensus:** First-in-production 6-inch InP (yields above 3-inch, internal capacity doubled year on year a quarter early, doubling again by end-2027) is a structural cost advantage, and the gross-margin target raise from 42% to above 45% before the end of calendar 2028 confirms it.
  - **Variant:** A year of doubled capacity went entirely into transceiver volume: the internal-versus-external laser mix has barely moved [web: simpletechtrend.com], management states that [all InP output is consumed in its own products and still falls short of them](https://web.quartr.com/m/sources/s94346131984315141724161), and that [most of the 6-inch margin benefit is 'still ahead'](https://web.quartr.com/m/sources/s90285110235157566888729). Four claims now sit on one wafer supply (EMLs for 800G/1.6T modules, 400 mW CW lasers for PhotonLink that yield fewer die per wafer, scale-across components, and replacement of purchased lasers), and the CFO [ranks new-product ramps first](https://web.quartr.com/m/sources/s76612820505145703238871) among the drivers of the 45% target, so the margin path leans on PhotonLink mix arriving on time more than on proven parametric yield. The agreement anchored on the 400 mW laser is the first customer-signed evidence against the Irrational Analysis claim that the laser is off-spec, though the eight-wavelength scale-up source is a different part.
  - **First confirming observable [2027, during FY]:** A disclosed shift toward internal lasers together with a single-quarter non-GAAP gross-margin step well above the ~47 bps quarterly slope of the past year.
  - **Falsifier:** Non-GAAP gross margin at or below 42% through FQ4'27 while InP capacity doubles again, which would validate the 'yield is bad' read (= → LOW trigger).

- **Laser supply is consolidating into the chip vendors, which gives Coherent's independence a narrower door than the 'last neutral supplier' narrative implies**
  - **Consensus:** Marvell buying Lumentum leaves Coherent as the only independent InP laser house at scale, so module makers and hyperscalers migrate to it and the deal is an unambiguous positive.
  - **Variant:** By 2028 Broadcom (own InP fab in Singapore, expected at ~10x today's capacity by 2030 [1×: Damnang]) and Marvell (Lumentum) will both carry captive lasers into the custom accelerator sockets they design, so the merchant scale-up laser market is what is left over: Nvidia's second source, hyperscalers that buy the light path themselves instead of through their ASIC partner, AMD, and smaller programmes such as Apple's. The $20B agreement, signed in the September quarter before the Marvell announcement, is the evidence that the direct-procurement channel exists at fleet scale, and Coherent's breadth (laser, laser module, isolator, thermoelectric cooler, fibre assembly and connector, in both InP and GaAs) is what lets a hyperscaler bypass a chip vendor's bundle, which is 'platform envelopment' in Value Layer Monopoly terms with the caveat that Coherent owns no gate a buyer must traverse.
  - **First confirming observable [2027-H1]:** A second and third PhotonLink agreement with customers outside Nvidia, and a module-maker qualification of Coherent EMLs or CW lasers during the Marvell–Lumentum interim.
  - **Falsifier:** Nvidia discloses a rebalancing of optical volume toward Lumentum under Marvell, or the anchor customer dual-sources the agreement into a Broadcom or Marvell bundle, or no further agreement is signed through calendar 2027 (= → CLOSE leg).

- **Cash conversion is the gate, and the first report card failed**
  - **Consensus:** Negative free cash flow is demand-pull capex already de-risked by agreements that carry customer prepayments, and a $2B buyback authorisation signals management's confidence.
  - **Variant:** FQ1'27 was the observable this thesis nominated in August and it printed the wrong way: operating cash flow of [−$92.7M](https://web.quartr.com/m/documents/4004724), capex of $776M rising again in FQ2, inventory up 29% sequentially against revenue up 16%, $773M of new borrowing and leverage back to 1.1x from 0.7x. The quarter in which the $20B agreement was signed shows no visible prepayment in operating cash flow, so 'customers fund the capacity' stays an assertion until deposits appear on the balance sheet, and capacity for PhotonLink has to be built at least five quarters before the agreement's revenue starts. A buyback authorised while borrowing to fund capex is a capital-allocation question under [G-8] before it is a comfort.
  - **First confirming observable [2027-02]:** FQ2'27 (3 February 2027) operating cash flow positive, inventory growth below revenue growth, and contract liabilities or customer deposits disclosed.
  - **Falsifier:** FQ2'27 operating cash flow negative again with inventory still outrunning revenue (= → LOW trigger; the August falsifier is half-fired on FQ1'27).

## Outstanding Questions

- **Who is the $20B customer, which network domain does the agreement cover, and what are its minimums?** Management describes 'a leading AI datacenter customer', anchored on the 400 mW CW laser 'but more than just that laser', with revenue from early 2028; it gives neither the domain (our arithmetic says scale-up), the take-or-pay floor, the size of the upfront payment, nor cancellation terms. Answered by a 10-Q contract-liability line, an 8-K exhibit, or the customer's own disclosure.

- **Does Coherent's light source clear the scale-up specification, as distinct from the scale-out one?** The OCI MSA Gen-1 link is eight wavelengths, bidirectional on one fibre at 200G a direction, with a <1 MHz effective-linewidth gate and ±30 GHz (~±0.17 nm) grid; Irrational Analysis reads Coherent's ECOC phase-noise chart as intrinsic linewidth mislabelled and the part as failing the effective-linewidth gate ([[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]], [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]) [1×: IA]. Answered by Coherent publishing the four-plot characterisation at 50°C, or by a named customer qualifying its multi-wavelength source at volume.

- **Whose clock sets scale-up timing?** Management has first scale-up shipments at the end of calendar 2027 and agreement revenue from early 2028; Damnang has scale-up CPO introduced in 2028 with the earnest ramp after 2H 2029 ([[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]); PhotonCap puts ~60% on NVL576 not shipping in meaningful volume by end-2027 ([[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]). The three are compatible only if the first volume is a non-Nvidia, NPO-first or pluggable-first deployment, which is what an early-2028 start with a customer other than Nvidia would imply.
  - *2026-12-23 /sync (anonymous P Equity expert call, held 26 Nov 2026, published 11 Dec 2026; unverified channel colour):* the expert frames NPO as a Scale-Up technology replacing intra-rack copper, consistent with Insight #1, and places NPO volume production in H2 2027, consistent with management's first scale-up shipments at end-2027. Coherent is placed inside both the NVIDIA and Google NPO chains, but its own 2027 NPO actuals are put at only ~500K–700K units against a ~1M target, and NVIDIA's integrated light source lowers CW laser power from ~200–300 mW to ~120–150 mW, reducing laser content per engine [1×: P Equity expert]. On OCS, Coherent shipped 'only several hundred' last quarter and can ship at least ~5,000 next year, behind Lumentum [1×: P Equity expert]. The LOW leg on PhotonLink missing $250M a quarter exiting calendar 2027 gets an adverse timing read, not a touch, since the expert gives units rather than PhotonLink revenue ([[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]]).

- **How much of the $15,000 does a customer take, at what margin, and how fast does the price per Tbps fall?** The figure is a full-portfolio ceiling; the laser alone is 25–50% of it on Damnang's per-port numbers [est.], the passive content earns 30–40% gross margin on the Irrational Analysis read, and Damnang's model has price per port roughly halving by 2030. Answered by PhotonLink gross-margin disclosure and by the ratio of agreement revenue to the customer's deployed bandwidth.

- **Why has the internal-versus-external laser mix not moved if 6-inch yields exceed 3-inch, and what share of InP output is 6-inch?** Mix, parametric yield at the tails and wafer allocation to transceiver volume are all candidate explanations, and the share of 6-inch in total output was withheld on the two calls before November and is absent from the November record we hold. Answered by a gross-margin bridge by product and the 6-inch share.

- **What is the realised return on $1.1B of FY26 capex and $776M in FQ1'27, and is customer co-funding real?** The August claim of an ~18-month payback on data-centre capacity is a forward estimate; inventory at $3.34B is 141% of quarterly revenue. Answered by operating cash flow through FQ2–FQ4'27 and by disclosed prepayments.

- **Where does Nvidia sit once Lumentum belongs to Marvell?** The 400 mW laser is 'covered by our NVIDIA partnership' and generates revenue from the December 2026 quarter, which contradicts Coherent's omission from Damnang's Nvidia chain, yet Nvidia-attributed revenue, minimums and the split against Lumentum remain undisclosed, and Nvidia backed the Marvell–Lumentum merger. Answered by a 10-K concentration line and by which vendor is named on NVL576 and Feynman light sources.

- **Does VCSEL-based NPO ship at a workable datarate?** Management expects multi-core VCSELs in scale-up NPO in early 2028 and showed 1 pJ/bit at ECOC; the optimum is 32G/64G NRZ and 200G PAM4 on a VCSEL fails GR-468 reliability on the Irrational Analysis read. *Partially answered 2026-10-23: industry micro-VCSEL demos run at ~25–26G, deliberately below the ~50G capability, consistent with the 32G/64G NRZ optimum ([[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]); PhotonLink's own spec and qualification remain open.*

- **Is the substrate seat secure?** Coherent cites more than five substrate suppliers under long-term agreements and capacity secured for the end-2027 doubling, yet the largest disclosed commitment (Guangzhi, ≥$600M of 6-inch InP over three years from 2027) is cancellable if a Chinese export licence is not granted, InnoLight is reported to be locking ~80% of Sumitomo's capacity [1×: @aleabitoreddit via Semi Doped], and AXT's 6-inch remains in development.

- **What multiple does an integrated #2 hold when AI-optics growth normalises, and does Industrial (18% of revenue, flat pro forma) get divested or carried?** Answered by the first deceleration print and the pace of remaining portfolio pruning.

## Business Model & Product Description

Coherent is the one listed photonics company that owns the optical signal chain end to end (indium phosphide and gallium arsenide wafers, EML, CW and VCSEL lasers, silicon-photonic and InP modulators, isolators, thermoelectric coolers, fibre and fibre assemblies, transceiver modules, optical circuit switches and coherent line systems), which makes it closer to a peak-era integrated device manufacturer than to Lumentum's concentration on the single highest-value die, and that integration is both the reason a customer can buy a complete light path from one vendor and the reason blended gross margin sits ~12.6 points below Lumentum's, since Coherent carries assembly, passives and a module business that still runs partly on lasers bought from its rival.

| Segment | FQ1'27 revenue | Growth | Contents |
|---|---|---|---|
| **Datacenter & Communications** | $1,951.7M (82%) | +79% YoY, +21% QoQ; data centre +85% YoY; communications +84% YoY | 800G/1.6T transceivers (EML and SiPh); InP EML and CW lasers, all consumed internally; PhotonLink; ZR/ZR+ pluggables; pump lasers; Scale Across (DCI modules, line cards, MultiRail); OCS |
| **Industrial** | $418.6M (18%) | −15% reported, flat pro forma | SiC substrates; industrial lasers; semiconductor-equipment optics; consumer VCSELs (Apple Face ID) |

The reported segments hide four revenue curves of different ages, and the investment case is about how the younger ones stack on the oldest:

1. **Pluggable transceivers and their lasers (the mature curve).** The bulk of data-centre revenue, sold out through calendar 2027, with record EML output in FQ1'27 and a 3.2T OSFP on Coherent's own 400G differential EMLs shown at ECOC; module ASPs compress 30–40% a generation against Chinese merchants (InnoLight, Eoptolink) and this is the curve the market assumes peaks in FY28.
2. **Scale Across (the young curve, already printing).** Data-centre interconnect passed $200M in FQ1'27 (+53% QoQ, ~4x YoY, [a nearly $1B annualised run-rate](https://web.quartr.com/m/sources/s48630626557174966057133)) and is guided above $400M a quarter by end-2027, with MultiRail ramping from the March 2027 quarter; the August thesis dated this observable to 2027-H1 and it arrived two quarters early.
3. **PhotonLink (the contracted curve).** Integrated optics for CPO, NPO and chip-to-chip links, launched at ECOC in September 2026; small revenue in the December 2026 quarter, sized below.
4. **Optical circuit switching (undisclosed).** 320×320 liquid-crystal systems shipping, denser configurations aimed at scale-up, two sites ramping, [at least $4B of market by 2030](https://web.quartr.com/m/sources/s61656444289033352577895) on management's estimate, and no revenue figure yet.

**Key products and specifications:**

- **6-inch InP platform:** fabs in Sherman (Texas) and Järfälla (Sweden) in production on EMLs, CW lasers and high-speed photodiodes, with Zurich starting 6-inch in 1H 2027; a 6-inch wafer carries ~4x the devices of a 3-inch at ~60% lower cost per laser, internal output capacity doubled year on year in FQ1'27 and is planned to more than double again by end-2027, and all of it is consumed in Coherent's own products.
- **EML lasers (100G/200G, 400G differential demonstrated):** distributed-feedback laser with an integrated electro-absorption modulator on InP; Coherent still buys part of its 200G requirement externally and expects to shift the mix toward internal supply 'over the coming quarters'.
- **High-power CW and external laser source:** the 400 mW CW laser for CPO is in production on 6-inch, is covered by the Nvidia agreement and [anchors the $20B agreement](https://web.quartr.com/m/sources/s69291759840703646236555); management reportedly sees one competitor at this power level, read as Lumentum [1×: simpletechtrend.com].
- **PhotonLink:** lasers, laser modules, isolators, thermoelectric coolers, fibre assemblies and connectors sold as a full or partial light path for CPO and NPO, supporting InP CW sources and multi-core VCSELs paired with Coherent's own multi-core fibre; first deployed in scale-out CPO, with scale-up CPO and NPO from 2H 2027 and chip-to-chip links in 2029–30.
- **VCSELs:** more than 700M shipped into data-centre applications in the past year and capacity for over 1B arrays annually on GaAs, the hedge if part of the 5–50 m scale-up band moves from InP to GaAs.
- **OCS and coherent transport:** liquid-crystal switching (non-mechanical, lower power, slower to reconfigure than MEMS) and ZR/ZR+, pump lasers, amplifiers and MultiRail line systems for links between buildings and campuses.

### Scale-up CPO: sizing the revenue

The FQ1'27 call supplied the first dated, dollar-denominated schedule for integrated optics, all figures [Quartr] from the [4 November 2026 transcript](https://web.quartr.com/m/events/731576):

| Disclosure | Figure | Read |
|---|---|---|
| December 2026 quarter | Small revenue: 400 mW CW laser and fibre assemblies, all scale-out CPO | Product ships; the Nvidia-partnership laser is generating revenue |
| March 2027 quarter | [>$100M](https://web.quartr.com/m/sources/s50253177276298900519641) | First CPO revenue test |
| Before end of calendar 2027 | >$250M a quarter | >$1B annualised before the agreement contributes |
| First scale-up CPO and NPO shipments | [2H 2027, 'towards the end'](https://web.quartr.com/m/sources/s88136418147376192856459) | InP high-power CW first; [VCSEL NPO in early 2028](https://web.quartr.com/m/sources/s56722175607364436759271) |
| PhotonLink agreement | ~$20B over five years, one customer, revenue from early 2028 | ~$4B a year on average, additional to the Nvidia agreement |
| Pipeline beyond the two anchors | >10 CPO, >10 NPO, >5 chip-to-chip engagements | Chip-to-chip in 2029–30 |
| Content | ~$15,000 per 100 Tbps XPU or switch chip, full portfolio | $150 per Tbps of converted I/O; a ceiling, with some customers taking a subset |
| Market | [~$30B by 2030](https://web.quartr.com/m/sources/s52865000324060287076712) for CPO, NPO and chip-to-chip, inside ~$90B for data centre and communications | ['Most of PhotonLink adoption over time will be driven by scale-up'](https://web.quartr.com/m/sources/s74034831398278019812902), 'all greenfield' |

Management's content figure converts into a unit the rest of the vault's research can be laid against, since $15,000 per 100 Tbps is $150 for every Tbps of chip I/O that moves from copper or a pluggable onto Coherent's light path, and the question for any link becomes how many Tbps of I/O it exposes per accelerator. A Rubin-class GPU carries 14.4 Tbps of NVLink scale-up bandwidth against 1.6 Tbps of scale-out, the ~9x ratio SemiAnalysis and PhotonCap both report ([[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]], [[Research/2026-07-28 - NVDA AMD PhotonCap Rack Split Optics Paypoints - deep-dive]]), and the number of optical ends per link depends on where the conversion happens:

| Link converted | Optical I/O exposed per accelerator | PhotonLink ceiling at $150/Tbps | Laser-anchored subset (25–50%) |
|---|---|---|---|
| Scale-out, switch-side CPO (two-tier fabric; the NIC end stays pluggable) | 3 ends × 1.6T = 4.8T | ~$720 | ~$180–360 |
| Scale-up, rack-to-rack through CPO switches (NVL576-type; copper inside the rack) | 2 ends × 14.4T = 28.8T | ~$4,300 | ~$1,100–2,150 |
| Scale-up, accelerator-side CPO or NPO (every lane optical, two tiers) | 4 ends × 14.4T = 57.6T | ~$8,600 | ~$2,150–4,300 |

All three rows are our estimates [est.]: they assume non-blocking fabrics, treat the full bandwidth as leaving the rack, and take the laser share from Damnang's per-port figures ($30 per 800G CPO port on a single wavelength and $60 on the eight-wavelength scale-up specification, so $37.5–75 per Tbps against Coherent's $150 for the full kit) ([[Research/2026-08-08 - LITE COHR Laser Market Repriced by Scale-Up CPO - deep-dive]]). The order of magnitude is the finding: an accelerator whose scale-up links leave copper exposes six to twelve times the PhotonLink content of the same accelerator's scale-out switches going CPO, which is why scale-out CPO share, the variable the market argued over all year, barely moves Coherent's revenue while scale-up attachment sets it.

The same unit dates the $20B agreement. An average of $4B a year from one buyer, at full content, corresponds to ~5.6M accelerators a year of entirely CPO-converted scale-out, against ~26M accelerators for the whole industry in 2030 on Damnang's model [est.: $100B ÷ $3,857 per accelerator] and a 28% CPO share of scale-out ports in that same model; it corresponds to ~0.9M accelerators a year of rack-to-rack optical scale-up or ~0.5M of accelerator-side scale-up, which is the annual fleet of one large hyperscaler or AI lab. We therefore treat the agreement as scale-up revenue with a contract attached, and note that its early-2028 start with a customer other than Nvidia fits PhotonCap's reading that the first optical scale-up ramps come from Google-style and custom-silicon domains ahead of NVL576, as well as Marvell's reported 1 December statement that its own scale-up optics exceed a $1B run-rate by the end of its FY28 [1×: Daily Intel brief, not ingested]. Management has not named the domain, and the inference fails if the customer is taking far more than the scale-out bandwidth per accelerator we assume.

| Calendar 2030 [est.] | Bear | Base | Bull |
|---|---|---|---|
| Scale-up clock | First volume in 2029 (Damnang: introduction 2028, earnest ramp after 2H 2029); agreement deferred ~1 year | Management schedule: shipments end-2027, agreement from early 2028 | 30% of accelerators optically scaled-up by 2030 (Damnang's $155.5B case) |
| Agreement revenue in the year | ~$2.5B | ~$4.5B (ramp of $2.0B / $3.5B / $4.5B / $5.0B / $5.0B over 2028–32) | ~$5.5B (upsized) |
| Nvidia agreement and other engagements | ~$1.0B | ~$2.5B | ~$5.0B |
| **PhotonLink revenue** | **~$3.5B** | **~$7.0B** | **~$10.5B** |
| Share of management's ~$30B market | ~12% | ~23% | ~35% |
| Of which scale-up (75–85%) | ~$2.6B | ~$5.6B | ~$8.9B |
| EPS from scale-up | ~$4 | ~$8 | ~$13 |

The EPS line assumes a 35–40% incremental operating margin (PhotonLink gross margin of 45–50%, blending a laser at Lumentum-like margins with passives at 30–40%, less ~10 points of operating expense), a 19% tax rate and 202M diluted shares, so each $1B of PhotonLink revenue is worth ~$1.50 a share; management says only that the new products are gross-margin accretive. For scale, FY27 consensus EPS for the whole company is $10.41 [FMP], so the base case adds a scale-up earnings stream three-quarters the size of today's Coherent within three years of first shipment.

| Cross-check | Scope | 2030–31 figure | Scale-up portion |
|---|---|---|---|
| Coherent management | CPO, NPO and chip-to-chip light-path content | ~$30B (2030) | 'Most' |
| Damnang, November 2026 model | All AI optical interconnect revenue | ~$100B base ($73.8B–$135.4B) | ~40% of the $69.3B increase, ~$28B [est.] |
| Damnang, August 2026 model | Optics market | $113.8B with scale-up against $70–74B without | ~$40–44B; laser-die CAGR 24% without, up to 61% with |
| Yole, 25 November 2026 | InP and GaAs bare die for AI interconnect | ~$30B by 2031, ~13x today | 74% [1×: Yole via Converge Digest, Daily Intel brief, not ingested] |
| Ours, bottom-up | 26% of ~26M accelerators × $4,300 | ~$29B at full content | All |

Four independent framings landing within a factor of two is weaker evidence than it looks under [G-10], since every one is a model of a market with no revenue in 2026 and two come from parties with something to sell, but the bear end of the range still exceeds 2.4x the 2026 optics market on Damnang's figures and the scale-up portion is the piece that did not exist on copper. Against the Street, the base case is already in the numbers: FY30 consensus revenue of $28.8B less ~$6B of base-case PhotonLink leaves ~$22.5B for transceivers, Scale Across, OCS and Industrial, a ~27% CAGR from FY27's ~$10.9B [est.]. Against the price it is absent, as the Summary sets out.

## Industry Context

Coherent spans five of the six optical strata (III-V substrate and epitaxy, laser chips, transceiver modules, integrated-optics content and OCS) and lacks two layers that take value in the scale-up transition: the DSP and switch ASIC (Marvell, Broadcom), where the pluggable value that CPO removes used to sit, and the optical engine itself, which in both volume CPO chains is fabricated at TSMC (COUPE) and assembled at SPIL. PhotonLink is everything around the engine, which is why Coherent calls it a light path and why its content per chip is a ceiling that the customer's architecture can cut.

**Two CPO supply chains.** Damnang's typology splits switch CPO into Nvidia's division-of-labour model (chip and engine designed in-house; TSMC, SPIL, an outside laser vendor and Foxconn for the rest, with yield multiplicative across companies and volume set by the slowest layer) and Broadcom's vertically integrated model (chip, engine and CW laser in-house). Outside laser makers' switch-CPO revenue therefore depends on Nvidia's volume, and that source names Lumentum alone in Nvidia's chain; the primary record is more favourable to Coherent, since SemiAnalysis had Coherent as second source from late 2026 and management states the 400 mW laser is in production under the Nvidia agreement and begins revenue in the December 2026 quarter. SPIL's contracted ramp of Nvidia optical-engine assembly (low volume since Q3 2026, 15x by 2027, doubling again by Q4 2028) is the best external evidence on Nvidia-side timing ([[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]]), and it is contracted intent whose alignment yield at 15x is unproven.

**Laser supply moving inside the chip vendors.** Five players control high-speed EML (Lumentum at 50–60% and sole volume supplier at 200G, Coherent, Broadcom captive, Mitsubishi, Sumitomo), and at 400 mW CW management reportedly sees one competitor [1×: simpletechtrend.com]. Marvell's all-stock purchase of Lumentum at ~$115B EV ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]), with close now reportedly targeted by end-2027 [1×: Daily Intel brief on the Marvell filing], and Broadcom's Singapore InP expansion mean the two merchant custom-silicon houses arrive at the scale-up transition with their own light sources. Lumentum carries more than $5B of CPO/NPO purchase commitments against Coherent's ~$20B agreement plus the Nvidia agreement, and Coherent's pitch is the supplier with no chip to sell against its customers, valid for hyperscalers procuring optics directly and for Nvidia's second source, and of little use inside a Broadcom- or Marvell-designed socket where the chip vendor specifies the bundle.

**Scale-up roadmaps, the clocks that matter for PhotonLink.**

| Platform | Optical scale-up step | Timing | Light source |
|---|---|---|---|
| Nvidia Vera Rubin Ultra (NVL576) | Copper inside the rack, CPO NVLink switches across eight racks; an NPO configuration also prepared in the supply chain | 2027 launch; ~60% odds of no meaningful volume by end-2027 [est.: PhotonCap] | Undisclosed for NVL576; Lumentum named on Nvidia switch CPO, Coherent 400 mW under agreement |
| Nvidia Feynman | NVLink 8 CPO switch, accelerator-side NPO and CPO in parallel | 2028 on Damnang's map; reported as 2029 at a 1 December conference [1×: Daily Intel brief] | TSMC microring reaches 400G only in 2030 |
| Broadcom LightStream | 1.6T OSFP-LS, 12.8T NPO-LS, TH6-LS; 3.2T VCSEL NPO | 2026–27 | Captive |
| Marvell (Celestial, Photonic Fabric) | Scale-up optics above $1B run-rate | By end of FY28 (January 2028) [1×] | Lumentum after close |
| AMD MI500 | CPC, CPO and NPO options | 2027 | Open |
| Google TPU 8i | Copper to a 32-chip group, OCS-stitched pods of up to 1,152 chips | Current generation | Lasers at both ends of every OCS link |
| OCI MSA | Gen-1: eight wavelengths, bidirectional on one fibre, 200G a direction, ~500 m; Gen-2: 400G a direction | Formed March 2026 (AMD, Broadcom, Meta, Microsoft, Nvidia, OpenAI) | Fewer qualified makers than single-wavelength CW |

The table explains why the three timing views in §Outstanding Questions can coexist: Nvidia's accelerator-side CPO is the late item, rack-to-rack optics and NPO are the early ones, and non-Nvidia domains are not waiting for Nvidia. It also locates the risk in Coherent's own product, because the scale-up standard is a multi-wavelength source with precise spacing, which Damnang expects to carry more pricing power than switch lasers precisely because fewer vendors can make it.

**Binding layers and substitutes.** InP is the shared constraint: Yole reportedly estimates qualified InP wafer capacity covers only 29% of 2026 demand [1×: Yole via Converge Digest, not ingested], substrate prices are rising and InnoLight is said to be locking Sumitomo capacity ([[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]), and the epi and substrate layer ([[Theses/IQE - IQE]], AXT) holds leverage over every laser maker. Optical-engine packaging at TSMC and SPIL caps volume for every chain, and optical test is a toll on each path. The substitutes are copper (in-rack links stay copper on every roadmap, and co-packaged copper could extend reach a generation), GaAs micro-VCSELs and microLEDs for the 5–50 m band, where Coherent is hedged and Lumentum also has 1060 nm VCSELs, and OCS, which re-routes light but still needs a laser at each end. Pricing splits as before: module ASPs compress 30–40% a generation and price per port roughly halves by 2030 on Damnang's model, while laser dollars per port rise from $8 to $30–60 as CW sources move to higher power and more wavelengths [est.: Damnang].

**Peer position.**

| | Coherent | Lumentum |
|---|---|---|
| Market cap [FMP, 2 Dec 2026] | $51.3B | $53.3B |
| Latest quarter revenue | $2.37B | $1.26B [web: simpletechtrend.com] |
| Non-GAAP gross margin | 40.6% | 53.2% [web: simpletechtrend.com] |
| Price / FY27E EPS | 25.0x [FMP] | ~23.8x [est.: $587.32 on Street EPS ~$24.66] |
| Disclosed CPO/NPO commitments | ~$20B agreement plus Nvidia agreement | >$5B [1×: Damnang] |
| Ownership | Independent; Nvidia ~4% common | Agreed sale to Marvell at 4.5 shares; trades ~15% below deal value |

The August framing of Coherent as the cheaper #2 no longer holds on FY27 earnings, since the two now trade at similar market values and Coherent's multiple is the higher, and Lumentum's price has become a derivative of Marvell's ([[Theses/LITE - Lumentum]], [[Theses/MRVL - Marvell Technology]]). For the live book, which holds neither name, the read-across runs to [[Theses/MRVL - Marvell Technology]] (a hyperscaler buying its light path from an independent at $20B is the channel-conflict risk on the Lumentum deal made concrete), to [[Theses/NVDA - Nvidia]] (a division-of-labour chain whose scale-up optics may trail custom-silicon domains by a year or more), and to the optical-test holdings, which collect on every engine whichever laser vendor wins.

## Key Metrics

**9 December review.** [COHR price history](https://finance.yahoo.com/quote/COHR/history/): USD 230.50 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/COHR/financials/), twelve months to 2026-09-30: operating revenue USD 7.91bn, operating income USD 1.12bn (14.1% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/COHR/cash-flow/) was USD -1.84bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$49.2B | At $260.64 (2 Dec 2026 close) [FMP]; 39% below the $426.89 closing high (2 Jun 2026); 54% above the $169.76 low (5 Nov 2026) |
| EV/Revenue | ~6.6x | EV ~$54.1B on TTM revenue $7.91B [FMP]; ~4.8x FY27E ($11.21B), ~3.5x FY28E ($15.59B) |
| Revenue Growth | +22.5% YoY | FY26 annual; FQ1'27 +49.9% (+56% pro forma), DC&C +79%; FQ2'27 guide $2.55–2.75B; FY27 pro forma growth guided >60% |
| Gross Margin | 38.2% | TTM GAAP [FMP]; FQ1'27 non-GAAP 40.6% vs LITE 53.2%; FQ2 guide 40–42%; target >45% in a quarter before end-2028 |
| FCF Yield | -3.7% | TTM FCF ~−$1.83B (OCF −$59M, capex $1.77B) [est. from Quartr filings]; FQ1'27 OCF −$92.7M, capex $776M; inventory $3.34B |
| Forward P/E | ~24.1x | FY27E EPS $10.41; 16.2x FY28E $16.09; 11.5x FY29E $22.68 (6 analysts); 9.4x FY30E $27.87 (2 analysts) [FMP] |
| Net Debt / Leverage | ~$1.7B / 1.1x | Cash $2.34B incl. restricted, debt ~$4.0B; leverage up from 0.7x after $773M borrowed in FQ1'27 |
| NVIDIA stake | $2B / ~4% | 7.79M common @ $256.80 (Mar 2026); non-convertible; multi-year purchase agreement covering the 400 mW CW laser |
| Order book | CY27 "basically booked out" | Customers booking calendar 2028; LTAs to end of decade, each with an upfront payment (prepay or NRE) |
| PhotonLink | >$100M Mar-27 qtr; >$250M/qtr by end-CY27 | ~$20B five-year agreement from early 2028; >10 CPO, >10 NPO, >5 chip-to-chip engagements |
| Analyst consensus | PT ~$396 | Median $410, range $297–450 [FMP]; ~52% above spot |

## Management and culture

Hypothesis: Weak-to-mixed fit on [[Lens - Management and Culture]]; Gate 1 passes (InP/CPO/NPO/OCS/scale-across is a high-frequency architecture-optionality feed, and PhotonLink shows the organisation packaging that feed into a contracted product inside fifteen months of the two-segment collapse), while Gate 2, a fail in August at ~44x forward, is now arguable at 16x FY28E, since the multiple no longer pays for the pipeline even though the NVIDIA stake and the sell-side integration narrative remain consensus; we still grade conversion on [G-7] cash returns and 6-inch gross margin and ascribe no organisational premium. [MC-2] 2-Oct-2025 DEF 14A: PSUs remain 100% rTSR vs S&P 1500 Electronic Equipment (FY23 vintage paid 108% at 53rd percentile); GRIP cash is 50/50 Revenue/Adj. EBITDA with no ROIC or product-volume metric; CEO ownership guideline is 3× salary; Anderson held 166,438 shares as of 3-Jun-2026 Form 4 (RSU tax-withhold, not a sale) plus four 500-share open-market buys Sep–Dec 2024 (~$175k), token rather than a clustered catalyst. [MC-7]/§4: II-VI+Coherent (1-Jul-2022) ran Networking/Lasers/Materials fiefdoms for three years; Anderson (CEO 3-Jun-2024) collapsed reporting to two product-market segments on 1-Jul-2025, sold A&D to Advent ($400M, closed 2-Sep-2025) and materials-processing tools to Bystronic (closed Jan-2026). Headcount 26,157 (FY24) → 30,216 (FY25) → 51,478 (30-Jun-2026 10-K), 89% manufacturing / 6% R&D, 44,582 APAC vs 3,719 Americas: product/functional at 10× the ~5,000 matrix ceiling. China revenue $813M / 11% of FY26 vs NA $4.63B / 65%. [MC-6]/[G-10] entropy base rate is not beaten: 6-inch has not converted to margin, and a 51k two-culture merger is the ossification reference class. Swing variable: whether two-segment collapse kills leftover fiefdoms or buries them in Industrial (18% of mix, flat pro forma). The board authorised a $2B buyback with no expiration in November [1×: SEC filing via Semi Doped] in a quarter where operating cash flow was negative and $773M was borrowed to fund capex, which under [G-8] reads either as a management that judges the stock below intrinsic value near $200 or as price-signalling by a team whose PSUs are 100% relative TSR; the price and pace of execution against the authorisation is the tell.

## Bull Case

The five-year PhotonLink agreement makes scale-up optics a customer-backed option, while management’s Q2 guide of $2.55–2.75bn gives a separate near-term check on the existing business. Capturing internal laser content and achieving yield on new wafers would allow the second revenue curve to improve margin rather than only add revenue.

- **A second curve with a contract behind it:** PhotonLink goes from near zero to more than $1B annualised by end-2027, mostly on scale-out CPO, and the ~$20B agreement then adds ~$4B a year on average from early 2028 with an upfront customer payment; our base case has ~$7B of PhotonLink revenue in calendar 2030, ~$5.6B of it scale-up, worth ~$8 of EPS against $10.41 for the whole company in FY27E [est.].
- **Greenfield, and less tied to capex than the pluggable business:** every scale-up Tbps converted from copper is revenue that did not exist, at six to twelve times the content per accelerator of scale-out switch CPO, and management frames the conversion as [a technology transition independent of data-centre demand](https://web.quartr.com/m/sources/s71729011635980890846012) because bandwidth and reach in the scale-up domain force it; a capex pause would slow the rate and leave the direction intact.
- **The independent seat as Lumentum goes inside Marvell:** more than 25 CPO, NPO and chip-to-chip engagements beyond the two anchors, a twelve-to-eighteen-month window in which module makers and hyperscalers wary of a chip-vendor-owned laser house can qualify an alternative, and the only vendor offering the light path in both InP and GaAs. Korea's sovereign AI build names accelerators and HBM and leaves optical interconnect unassigned, a bill that can accrue to US photonics names subject to Nvidia and OEM allocation [1×: PhotonCap] ([[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]).
- **Margin levers that have not been pulled:** the mix shift to internal lasers and the PhotonLink ramp are both ahead, the target has moved to above 45% with 45% described as ['a stop along the way'](https://web.quartr.com/m/sources/s93828771052265144638055), and operating expense fell to 17.4% of revenue, so EPS has grown 80% on 50% revenue growth without either lever.
- **Scale Across and OCS already printing:** DCI at a ~$1B run-rate guided to more than $400M a quarter by end-2027, OCS ramping at two sites, and demand duration corroborated outside the company (Dell'Oro has optical vendors' revenue from large North American clouds up ~75% last quarter with orders taken for 2028 delivery [1×: Dell'Oro via Semi Doped], [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]).
- **Valuation framework:** FY28E EPS of $16.09 at the 22–25x a growing semiconductor supplier holds gives $350–400, in line with the $396 consensus target; on FY30, a 20x multiple discounted at 10% for three and a half years gives ~$315 if the Street's increment over FY28 is half right (~$22 of EPS) and ~$400 if it is fully right ($27.87), against $260.64 [est.]. The thickest-substance, cheapest-on-out-years name in Damnang's 'Mispriced' group remains conditional on cash conversion ([[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]).

## Bear Case

Q1 operating cash flow less $776m capex was roughly negative $869m. An agreement scheduled to start in 2028 does not pay those bills today; extended inventory holding, a late design or customer rescheduling can lower the return on capital even if terminal link demand is correct.

- **Scale-up arrives later than the contract implies:** Damnang dates the earnest scale-up CPO ramp after 2H 2029, PhotonCap gives ~60% odds that NVL576 misses meaningful volume in 2027, a mid-year research report pushed scale-up CPO introduction to 2029, and Feynman is now reported for 2029 [1×]; a one-year slip takes ~$2B out of calendar 2030 agreement revenue in our bear case while the capacity built for it sits in inventory and depreciation.
- **The laser clears scale-out and fails scale-up:** if the eight-wavelength OCI source needs linewidth and grid control Coherent cannot yield, the claim Irrational Analysis has made since August ([[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]]), Coherent keeps the isolators, coolers and fibre at 30–40% gross margin and cedes the source to Lumentum or Broadcom, which cuts scale-up content per accelerator by a quarter to a half and removes the margin accretion the 45% target relies on.
- **A $20B headline is a forecast with a deposit:** the base rate for multi-year supply agreements in semiconductors is renegotiation when the buyer's build slows, the largest single buyer of AI infrastructure has warned suppliers that announced demand is double-counted ([[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]), and neither the minimums nor the size of the upfront payment is disclosed.
- **Cash conversion is broken until shown otherwise:** TTM free cash flow of ~−$1.83B, operating cash flow negative in FQ1'27, capex rising, inventory at 141% of quarterly revenue, leverage rising and a buyback authorised on top; if growth wobbles before the PhotonLink capacity earns, the build is a value trap and the balance sheet is no longer the 0.7x one the NVIDIA investment bought.
- **Captive lasers shrink the open market:** Broadcom's own InP and Marvell's ownership of Lumentum close the sockets those two design, and Damnang's map has Coherent outside Nvidia's named chain, a weak evidence-touch on the CLOSE trigger that the 400 mW shipments under the Nvidia agreement only partly answer.
- **The margin gap is structural:** a year of doubled InP capacity moved neither the laser mix nor gross margin by more than ~47 bps a quarter, Lumentum earns 53% on half the revenue, and with four claims on one wafer supply the insourcing that would close the gap is the claim most easily deferred.
- **Substitution at the edges:** copper keeps the in-rack links on every roadmap and co-packaged copper could hold another generation; part of the 5–50 m band may move to GaAs micro-VCSELs or microLEDs, where Coherent participates at lower content per link.
- **Where it loses money:** scale-up slips to 2029, the scale-up source is not qualified, FQ2'27 operating cash flow is negative again and gross margin stalls near 41%, so FY28 EPS is cut toward $13 and the stock holds a 14x cyclical multiple, ~$180 and a retest of the November low [est.].

## Catalysts

HIGH has not fired: positive cash generation for two quarters, a ~44% adjusted margin and the 2027 PhotonLink exit run rate remain outstanding. Q2 cash flow together with inventory relative to sales is the first dated LOW test; Q1 alone is insufficient.

- **FQ2'27 earnings (3 February 2027):** the cash-conversion retest (operating cash flow, inventory against revenue, any disclosed customer deposits), gross margin against the 40–42% guide, and the first full quarter of PhotonLink shipments. [±]
- **March 2027 quarter PhotonLink above $100M (reported ~May 2027):** the first volume test of integrated optics and of the 400 mW laser in the field. [+]
- **OFC, March 2027:** scale-up interface announcements, OCI MSA Gen-1 sources by vendor, and whether Coherent publishes multi-wavelength and effective-linewidth data. [±]
- **Nvidia Vera Rubin Ultra and NVL576 launch (2027), with named light-source suppliers:** dates Nvidia-side scale-up and answers the Lumentum-versus-Coherent allocation question. [±]
- **Further PhotonLink agreements (management expects more 'over the coming quarters'):** each one outside Nvidia widens the direct-procurement channel. [+]
- **Marvell–Lumentum approvals and close (targeted by end-2027 [1×]):** the interim is the qualification window for module makers; a disclosed EML or CW award to Coherent would convert rhetoric into share. [+]
- **Zurich 6-inch start and MultiRail ramp (1H 2027); first $3B quarter and FY28 frame (FQ4'27, August 2027).** [+]
- **First scale-up CPO and NPO shipments (December 2027 quarter) and agreement revenue start (March 2028 quarter):** the two observables the scale-up case rests on. [±]
- **Guangzhi export-licence decision and AXT 6-inch shipments:** substrate security for the capacity beyond 2027. [±]
- **Apple data-centre SoC optics supplier (undated):** disclosure of a CW-laser or optical-engine supplier for Apple's package-level silicon-photonics programme would add a non-hyperscaler customer; none is named and the first generation is probably electrical [1×: PhotonCap] ([[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]).
- **Broadcom earnings (9 December 2026):** TPU volume and LightStream commentary as a read on captive-laser scale-up timing. [±]

## Risks

**Thesis risks (the investment case is wrong):**
1. **Scale-up timing:** first volume in 2029 instead of 2028, the agreement deferred or re-scoped, and capacity built five or more quarters ahead of revenue left idle.
2. **Scale-up laser qualification:** the eight-wavelength source fails linewidth or grid specification at volume and Coherent captures only the passive subset of PhotonLink content.
3. **Yield-convergence failure:** the 6-inch cost lead never reaches the parametric tail, the internal mix does not shift, and gross margin stays in the low 40s.
4. **Customer concentration twice over:** NVIDIA as equity holder and anchor, and one undisclosed customer behind ~$20B; Damnang names Lumentum, and omits Coherent, as the laser layer in Nvidia's CPO switch chain, and Broadcom's in-house lasers close the other volume switch-CPO platform [1×: Damnang] ([[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]); an evidence-touch on CLOSE leg (a) only, with the data-centre growth and cash conjuncts unmet.
5. **Substrate dependency with a China licence attached:** Guangzhi's letter of intent for ≥$600M of 6-inch InP substrates to the Swiss and Swedish plants over three years from 2027 is cancellable if a Chinese export licence is not obtained [1×: 6 November filing via PhotonCap] ([[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]), and merchant 6-inch uniformity may cap yield outside Coherent's control.
6. **Architecture leakage:** copper reach extends, or GaAs and microLED links take the short scale-up band at lower content.

**Position risks (thesis right, stock down anyway):**
7. **Cash-flow prints:** sustained negative free cash flow and inventory build get sold whatever the order book says, as on 5 November (−13% on a beat).
8. **AI-capex cyclicality and beta:** the stock fell 60% from June to November and rose 54% in the four weeks after; a hyperscaler capex pause hits the whole optics complex at once.
9. **Estimate fragility:** FY29–30 numbers rest on two to eleven analysts and already embed the base-case scale-up ramp, so a timing slip cuts estimates even if the long-run case holds.
10. **Deal crosswinds:** Marvell–Lumentum terms, approvals or a break change the competitive map in either direction, and Nvidia's support for that merger complicates its role as Coherent's anchor.

## Conviction Triggers

- **→ HIGH if**: operating cash flow is positive for two consecutive quarters with inventory growing slower than revenue, AND PhotonLink exits calendar 2027 at or above $250M a quarter with scale-up shipments under way and the early-2028 agreement start reaffirmed, AND non-GAAP gross margin crosses ~44% with a disclosed shift toward internal lasers: the capex bet de-risks, the second curve prints and the 6-inch cost lead reaches margin. (Re-cut 2026-12-03: the 'by FQ4'27' date is dropped since management's own slope reaches ~44% in calendar 2028, and the '<5 points to Lumentum' clause is retired because Lumentum stops reporting standalone on the Marvell close.)
- **→ LOW if**: FQ2'27 operating cash flow is negative again with inventory still outrunning revenue, OR non-GAAP gross margin is at or below 42% through FQ4'27 while InP capacity doubles, OR PhotonLink misses $100M in the March 2027 quarter or $250M a quarter exiting calendar 2027, OR a hyperscaler or Nvidia publicly qualifies a competitor's scale-up (multi-wavelength) source with Coherent absent, OR the agreement's revenue start slips past mid-2028. (Expired unfired: FQ1'27 revenue below $2.2B; the print was $2.37B.)
- **→ CLOSE if**: NVIDIA discloses (or guidance implies) a rebalancing of optical volume toward Lumentum under Marvell AND COHR data-centre growth decelerates below 20% YoY while free cash flow stays negative, OR the ~$20B agreement is cancelled or materially reduced while free cash flow is still negative: the #2 loses an anchor without having earned margin independence.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-08-16 thesis creation): [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]] · [[Lens - Automation & AI Readiness]] (sector overlay only) · [[Lens - Management and Culture]] (2026-08-20 backfill) · all re-read for the 2026-12-03 rewrite ([[Lens - Automation & AI Readiness]] again sector overlay only)
- **Triggers that fired** (hypotheses to test, not verdicts):
	- Semis [#2] qualification-gate monopoly: COHR is the challenger to the gate rather than the owner: still buys 200G EMLs from LITE; the ~10-pt GM gap is the hypothesis it has not cleared the parametric tail. Unresolved: PhotonCap ("6-inch already > 3-inch yields") vs IA ("the only way the numbers make sense is if yield is bad") give opposite mechanisms on the same print.
	- Semis [#1] emerging bottleneck (InP production): COHR vertically integrated into the named bind (6-inch fabs + own substrate ramp); structurally bullish, but the rent accrues to best parametric yield, which is contested.
	- Semis [#8] architecture transition remaps value (module→InP wafer; EML→CW/ELS): COHR's vertical integration is the hedge, capturing value wherever it lands across CPO/NPO/OCS/transport. The structural edge over single-layer peers ([[Theses/AAOI - Applied Optoelectronics]]), and the risk that the CW/ELS layer it leans into is the contestable one.
	- ~~Semis [#13]/[#14] compounder-vs-cyclical classification: the live call is whether COHR is reclassifying up (vertical integration + booked FY27 + NVIDIA lock) or a #2 riding the cycle at 44x fwd with −$1B FCF. Unresolved; the November GM/OCF print is the arbiter.~~ → Retired 2026-12-03: the November print split the question instead of settling it.
	- Semis [#13]/[#14] compounder-vs-cyclical classification: FQ1'27 strengthened the reclassification inputs (a second anchor, ~$20B contracted from early 2028, calendar 2027 booked) and weakened the cash input (OCF −$92.7M); the price at 16x FY28E still classifies COHR as a cyclical at peak. Hypothesis: a contracted greenfield curve starting as FY28 ends is the reclassification trigger if it prints, and the first scale-up shipments plus FQ2'27 cash flow are the arbiters.
	- ~~Semis [#10] anchor concentration: NVIDIA binary; dual-source swing risk crystallizes at Greensboro mid-2028.~~ → Retired 2026-12-03: Lumentum is being acquired by Marvell and a second anchor has appeared.
	- Semis [#10] anchor concentration: two anchors now (NVIDIA, and one undisclosed AI customer behind ~$20B over five years); the question 'what happens if this anchor fails to renew' moves from NVIDIA rebalancing at Greensboro to the terms and domain of a single undisclosed agreement, with NVIDIA's support for the Marvell–Lumentum merger an added swing.
	- ~~VLM §1/§2: layer test: COHR does not own a single decisive layer (LITE owns the InP-laser gate). Its breadth reads as conglomeration/layer-renter on the laser layer unless reframed as platform-envelopment scale-across capture. WEAK-to-MIXED FIT vs LITE's STRONG. AI-era overlay §3: InP-laser is an infrastructure layer (moat widening); COHR is a toll-adjacent challenger rather than the toll owner.~~ → Retired 2026-12-03: the layer map changed with captive lasers at Broadcom and Marvell.
	- VLM §1/§2: layer test: still no single decisive layer owned; the ~$20B agreement is the first evidence that breadth sells as a bundle (platform envelopment of the light path around someone else's optical engine), while captive lasers at Broadcom and Marvell–Lumentum shrink the merchant layer to NVIDIA's second source and hyperscaler-direct procurement. WEAK-to-MIXED FIT, unchanged; swing variable is whether the scale-up multi-wavelength source becomes a gate COHR clears (fit improves) or fails (layer-renter on its own bundle).
	- ~~Generalist [G-13] expectations: price embeds ~40%+ datacenter growth + margin expansion to 42%; the single mispriced variable is 6-inch GM convergence, not revenue growth.~~ → Retired 2026-12-03: the multiple has compressed from ~44x to 25x FY27E / 16x FY28E and the mispriced variable has moved.
	- Generalist [G-13] expectations: at $260.64 the price embeds FY30 EPS of ~$18 on a 20x exit and 10% discount rate against FY28E of $16.09, a post-FY28 plateau; hypothesis: the single mispriced variable is the duration added by scale-up CPO from early 2028, which Street out-years carry and the price does not. Datapoint that confirms first: PhotonLink >$100M in the March 2027 quarter, then scale-up shipments by December 2027.
	- ~~Generalist [G-10] base rate: 80% CPO-laser GM (LITE) is an outlier that fades; a 44x-fwd, negative-FCF #2 up 214% is the reference class that mean-reverts hard on any growth wobble. The thesis must beat that with GM convergence, not "sold out."~~ → Retired 2026-12-03: the mean-reversion it described has happened (−60% June to November); the reference class to beat is now different.
	- Generalist [G-10] base rate: three reference classes to beat: multi-year supply agreements are renegotiated when the buyer's build slows; TAM models for a market with no current revenue (four framings of ~$30B scale-up by 2030–31, two from interested parties) overshoot on timing more often than on direction; and few firms hold a ~37% revenue CAGR for three years from an ~$11B base, which is what FY30 consensus requires.
	- Generalist [G-7]/[G-8] ROIIC / capital allocation: $1.1B capex at a stated 18-month payback is the bet; Anderson's pruning (exit non-#1/#2) is good allocation if the payback holds.
	- Automation/AI-readiness sector overlay: "split the company: fab yield knowledge is tacit analog context that resists serialization." Cuts both ways: durable gate for whoever holds it, and COHR cannot buy its way to Lumentum's parametric mastery with capital alone.
	- ~~Management & Culture [MC-1] · gates: Gate 1 pass (InP/CPO/NPO/OCS/scale-across feed); Gate 2 fail (~44x fwd + NVIDIA $2B + VI narrative already prices the pipeline). Hypothesis: lens is a weak modifier, not a standalone edge.~~ → Retired 2026-12-03: Gate 2 read changed with the multiple.
	- Management & Culture [MC-1] · gates: Gate 1 pass (PhotonLink contracted within fifteen months of the two-segment collapse); Gate 2 arguable at 16x FY28E, since the multiple no longer pays for the pipeline. Hypothesis: lens moves from weak toward mixed modifier, still no standalone edge until cash returns print.
	- Management & Culture [MC-2] · incentive duration: Oct-2025 DEF 14A PSUs 100% rTSR (no ROIC/product-volume); GRIP 50/50 Rev/Adj. EBITDA; CEO guideline 3× salary; token 4×500-share buys Sep–Dec 2024. Hypothesis: duration is stock-price, not operating-return.
	- Management & Culture [MC-7] · product vs matrix / §4 fiefdom transition: three-year Networking/Lasers/Materials split post-II-VI+Coherent collapsed to two segments 1-Jul-2025; 51,478 headcount, 89% manufacturing. Hypothesis: turnaround re-jig toward product-org; calibration incomplete if Industrial is a leftover fiefdom.
	- Management & Culture [MC-6] · bureaucratic entropy: 51k two-culture merger (II-VI materials / Coherent lasers / Finisar networking) is the gravitational attractor; Anderson pruning is the fighting mechanism, unproven until the GM gap closes.
	- Semis [#8] · copper→optical scale-up (NVL72→NVL576, custom-silicon domains): at management's $150 per Tbps, scale-up exposes ~6–12x the PhotonLink content per accelerator of scale-out switch CPO; hypothesis: the ~$20B agreement is scale-up revenue and its clock is a non-NVIDIA customer's, so NVL576 timing is the wrong proxy for this name.
	- Semis [#3] · inventory-as-commodity / double-ordering: customers booking calendar 2028, substrate lock-ups and inventory at 141% of quarterly revenue are the late-cycle hoarding signature as much as they are visibility; hypothesis to test against upfront-payment disclosure.
	- Semis [#17] · new entrants at tight prices: one competitor at 400 mW supports laser pricing through 2028, yet the relevant 'entrant' is captive supply (Broadcom Singapore ~10x by 2030 [1×: Damnang]), which removes demand from the merchant market instead of adding supply to it.
	- Generalist [G-8] · buyback while borrowing: $2B authorisation in a quarter of negative OCF and $773M of new debt; hypothesis: price-dependent allocation is defensible near $200 and unproven until executed, with rTSR-only PSUs the competing explanation.
	- Generalist [G-14] · Jevons on optical ports: price per port roughly halves by 2030 while ports rise 44M → 150M on Damnang's model; hypothesis: content per Tbps deflates and Coherent's revenue still grows only if scale-up attachment arrives on schedule.
- **Disconfirming check**: cross-model agreement (InP bind + vertical integration + booked book + NVIDIA + cheaper-than-LITE all flatter COHR) is the cue to disconfirm rather than to commit. Single falsifying datapoint = FY27 GM stalls in the low-40s as 6-inch share rises (diameter never becomes parametric yield; IA validated). Base rate to beat: the #2 in a two-horse race at 44x fwd with negative FCF does not out-return the #1 unless the margin gap closes; absent convergence, this is a lower-quality, more-cyclical Lumentum at a small discount. The [MC-6] entropy + [G-10] new-venture-destruction base rate this Weak-fit claim must beat: most 50k-person post-merger industrials do not convert a new process node (6-inch InP) into peer margins; Anderson's §4 collapse is dated evidence of fighting entropy, not proof it has been beaten. *Refined 2026-12-03:* the models now agree on a different story (Semis #8 scale-up remap + #1 InP bind + G-13 plateau pricing + VLM bundle + a signed ~$20B agreement), which is again the cue to disconfirm. Single falsifying datapoint for the scale-up case: PhotonLink below $250M a quarter exiting calendar 2027 with no scale-up shipments, or the agreement's start slipping past mid-2028. The cash falsifier is closer: one more quarter of negative OCF with inventory outrunning revenue. The 'cheaper-than-LITE' flatterer is retired, since the earlier valuation snapshot put COHR at 25.0x FY27E against ~23.8x for a deal-pinned LITE.

## Related Research

- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]

- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]

- [[Research/2026-08-08 - LITE COHR Laser Market Repriced by Scale-Up CPO - deep-dive]]: source note; scale-up laser-die CAGR up to 61%, CPO/pluggable coexistence, Coherent scored slightly ahead of Lumentum on vertical integration (6.4T socketed CPO + own ELS + 6-inch)
- [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]]: FQ4'26 call: InP as the named bind; 6-inch already > 3-inch yields; CPO/NPO content-parity; FY27 booked; $4B OCS
- [[Research/2026-08-14 - COHR LITE - Irrational Analysis Coherent Q4 FY26 - deep-dive]]: the yield-is-bad bear; four-plot CPO-laser characterization; 6-inch ≠ parametric yield; 80% LITE vs 30–40% COHR margin
- [[Research/2026-08-13 - LITE COHR Optical Investing Round Two Names - deep-dive]]: Damnang round-two screen: LITE+COHR core pair, COHR slightly preferred on integration
- [[Research/2026-08-04 - LITE COHR Optical Trade Phase Two Geopolitics - deep-dive]]: US-China optical trade phase two; COHR US-manufacturing sleeve
- [[Research/2026-07-19 - LITE COHR AEVA Practical SOA for CPO NPO - deep-dive]]: SOA/DFB physics for CPO/NPO
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: scale-up (not scale-out) as the real CPO TAM; CW/ELS as the contestable layer
- [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]]: InP substrate scarcity; the "fab capacity ≠ usable substrate" split relevant to COHR's 6-inch dependency
- [[Research/2026-04-15 - LITE COHR - Lumentum vs Coherent Analysis]]: "Great Photonic Divergence": pure-play vs integrated, the frame this thesis extends
- [[Research/2026-08-14 - LITE CRWV NBIS NVDA - Temple 8 Earnings Week 500B MOU - deep-dive]]: COHR-adjacent: AI-optics earnings-week cross-read, GPU-as-financeable-asset frame
- [[Research/2026-08-10 - SPCX PhotonCap First Earnings 10GW Hardware Chain - deep-dive]]: COHR-adjacent: optics/hardware-chain buildout context
- [[Sectors/Optical Networking & Photonics]]: sector MOC: EML oligopoly, CPO inflection, SiPh foundry paradox, Chinese module vs Western component asymmetry
- [[Theses/LITE - Lumentum]]: the #1; direct peer, dual-source counterpart, the margin/yield benchmark COHR must converge on
- [[Theses/AAOI - Applied Optoelectronics]]: module-layer competitor most exposed to CPO disintermediation
- [[Theses/IQE - IQE]]: III-V/InP epi upstream; the substrate-supply gate on COHR's yield
- [[Theses/SIVE - Sivers Semiconductors]]: Tier-2 ELS overflow name; COHR 6-inch compresses its cost-handicap window
- [[Theses/AVGO - Broadcom]]: captive EML + #1 VCSEL + CPO/switch-ASIC competitor
- [[Theses/MRVL - Marvell Technology]]: DSP/coherent layer COHR does not own
- [[Theses/NVDA - Nvidia]]: anchor customer, $2B investor, architecture setter of the copper→optics conversion
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: light-source/components layer: optical disaggregation of the capacity tier amplifies existing SAM
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: COHR share-count in the +1.73% fifteen-name cluster is classified as drift, not a Baker scale-across decision
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Optics layers already covered in archive; no new Coherent primary number
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: 1.7× fewer Spectrum-X switches is an optics unit headwind on multiplane scale-out

- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang Optical Round Two — COHR Mispriced (thickest substance of three; ~23× 2027E); 6" InP + CPO CW Texas ramp (Dec-qtr rev claim); open gate = FCF conversion ($1.1B capex / $79.5M OCF / ~−$1.02B FCF)
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA Hot Chips — AMS 850 nm packaging path vs COHR/LITE 1060 nm characterization latency on NPO/CPO <30 m; VI/InP seats from prior maps intact
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]
- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: IA ECOC birds — Coherent CPO/NPO UHP phase-noise chart alleged intrinsic-vs-effective mislabel; claims fail 1 MHz effective / OCI MSA gate
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-14 - NVDA - Meta Spectrum-6 Google Falcon ConnectX-10 OCP Networking - news]] — Multiplane fewer-tier fabrics at Meta vs USFP 400G/lane multi-source pluggables
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]] — Micro-VCSEL demos at ~25–26G (vs ~50G capability) support the 32G/64G NRZ optimum; GaAs VCSELs take part of the 5–50 m scale-up band from InP
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]] — Marvell reportedly buying Lumentum; Counterpoint: Lumentum + Coherent hold most global InP capacity — COHR would be the last independent InP house
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]] — Cignal AI on Semi Doped: Marvell–Lumentum is datacom-transceiver vertical integration (optics + PAM4 DSP ≈ all module value; component GM ~25%→~50%), not InP capacity; channel conflict with DSP customers; bidding war "good chance", Nvidia named; IEEE-lottery frame
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]] — Marvell–Lumentum definitive: 4.500x all-stock, ~$115B EV, ~23.9% premium, close 1H CY28; scale-up NPO DSP '(optional)'; $2.9B LITE break fee [TechCrunch; PR; deck; 8-K]
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]] — IA: Coherent's 'fragile neutrality' a 'bridge too far'
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — Semi Doped 2 Nov: deal terms restated; 18-month interim
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] — SEMIVISION (TE-aligned): 'no single architecture' — pluggable, NPO and CPO coexist; blast-radius serviceability frame
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]] — Yole: Coherent first 6-inch InP fab in production; Nvidia ~$2B stake; 2–3 yr InP catch-up [vendor-promo]
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: Nvidia $2B strategic stakes in Lumentum, Coherent, Marvell (Mar 2026)
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]] — PhotonCap: four Apple careers postings (Silicon Photonics EPM, Data Center SoC) staff a product-grade programme for package-level SiPh / optical I/O on Apple's own DC SoC, read as scale-up; FY26 capex $9.0B (−~30%); no supplier, chip or date named; first Baltra generation probably electrical.
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]] — PhotonCap: inference competition is moving to domain size (NVL72 72 GPUs on copper vs TPU 8i up to 1,152 chips via OCS, not a like-for-like 10x); Marvell–Lumentum read as a light-source/InP grab (AXT 6-yr reservation) as much as OCS; author puts ~60% (qualitative) on NVL576 not in meaningful customer volume by end-2027; NVL576 absent from 17 Nov call; Coherent InP capacity doubling again by end-2027, Guangzhi ≥$600M InP LOI cancellable on China licence.
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]] — Damnang CPO map: Coherent absent from Nvidia's named CPO chain; PhotonLink ~$20B LTA as hedge
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]] — SEMIVISION ficonTEC/HTSI: photonic test industrialisation in Taiwan (no customers named)
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]] — VLSI.kr deep dive: two Nvidia-direct SPIL tracks — multi-year deal to triple SPIL Taiwan advanced-packaging capacity by mid-2029 (18 Nov) and CPO optical-engine assembly, low volume since Q3 2026, 15X by 2027 (21 Oct); no wafer figure
- [[Research/2026-07-28 - NVDA AMD PhotonCap Rack Split Optics Paypoints - deep-dive]] — PhotonCap: NVL72 scale-up 260 TB/s against 28.8 TB/s scale-out (the ~9x per-accelerator ratio behind the scale-up content arithmetic); where E/O conversion sits on each link decides who is paid
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]] — Altman to Samsung presidents: announced AI demand is double-counted; base-rate caution on reading multi-year supply agreements as backlog
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-11-30 - COHR MRVL LITE NVDA AAOI - Damnang If I Have to Pick Only One Optical Company - deep-dive]] — Damnang 30 Nov: Coherent as the one optical pick — PhotonLink >$100M Mar-27 qtr, $250M/qtr by end-27, $20B scale-up contract ramp from early 2028; ~$868M Sep-qtr FCF burn vs $333M contract liabilities; Lumentum-under-Marvell supplier-neutrality risk
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]] — Irrational Analysis 2 Dec: Marvell/Credo 4QCY26 roundup — Lumentum value narrowed to micro-VCSEL/OCS co-design; Cloudlight risks shared transceiver customers (Innolight, Eopto, AAOI, Accelink) moving DSP sockets; Credo DSP > Ara; author short MRVL
- [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]] — The Inference 8 Dec: Marvell + Lumentum bundle argued to narrow the standalone case for merchant scale-up optics suppliers
- [[Research/2026-12-10 - MRVL LITE - Marvell CEO Says Combined Company Like 33 Billion for 2027 Up From 26 Billion - news]] — TIKR 10 Dec (UBS conference, 2 Dec): Murphy's pro forma CY27 'like $33B' vs ~$26B three months earlier ≈ consensus MRVL FY Jan-28 $22.0B + LITE FY Jun-28 $10.5B; ≥$4B of the jump is Marvell's own raises; Lumentum lasers running 'more output than expected'; BI sees 2028 capex growth at high single digits
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]] — TIKR 10 Dec: Murphy (UBS, 2 Dec): scale-up optics at a $1B annualised run rate in CY2027 from ~0 in 2026 (May guide ~$300M FY28); <5% of the >$22B FY28 outlook against ~1/3 of the combined company going to Lumentum holders; MRVL −6% on 10 Dec
- [[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]] — P Equity expert call (26 Nov 2026, published 11 Dec; anonymous, single-source channel colour): Coherent in NVIDIA and Google NPO chains, 2027 NPO actuals ~500K–700K units; OCS several hundred last quarter [1×: P Equity expert]

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~$49.5B→~$49.0B (-1.1%); Forward P/E ~24.2x→~23.9x (-1.1%). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~$46.2B→~$49.5B (+7.1%); Forward P/E ~22.6x→~24.2x (+7.0%). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~$51.3B→~$46.2B (-9.9%); Forward P/E ~25.0x→~22.6x (-9.8%). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: FCF Yield -4.4%→-5.2% (Δ-0.76). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: FCF Yield -4.3%→-4.4% (Δ-0.12). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 4 metrics updated, 1 material. Largest Δ: FCF Yield -2.5%→-4.3% (Δ-1.85). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~24.8x→~21.9x (Δ-11.6). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$46.3B→~$46.0B (Δ-0.6). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~29.4x→~24.9x (Δ-15.2). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$62.8B→~$54.2B (Δ-13.7). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$55.4B→~$62.8B (Δ13.3). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Market Cap ~$59.6B→~$55.4B (Δ-7.0). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20260930-003639)]]

### 2026-09-24
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~30.5x→~32.2x (+5.7%). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20260924-011202)]]

- [[Research/2026-09-21 - COHR LITE CBRS - IA Emergency Lunch Coherent Laser Roast - news]]: IA — public phase-noise plot read as intrinsic (not effective) linewidth; alleged catastrophic fail of 1 MHz / OCI MSA gate vs LITE — conviction impact: unchanged (challenges CPO laser qual narrative; no named trigger; [1×: IA])
### 2026-09-17
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Market Cap ~$53.2B→~$56.4B. Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 6 metrics updated, 2 material. Largest Δ: Forward P/E ~44.6x→~28.8x. Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20260902-221219)]]
### 2026-08-16
- Initial thesis created. Conviction: medium — vertically integrated #2 optics platform (InP→lasers→SiPh→module→OCS→transport) with booked FY27, NVIDIA $2B common-equity stake, 0.7× leverage, at ~44x fwd (discount to LITE ~50x). Held below high because the 6-inch cost lead has not converted to margin (40.2% GM vs LITE 50.4%), FY26 FCF is −$1.02B, and COHR remains the parametric-yield #2 that still buys EMLs from Lumentum — the bear (yield-quality gap + cash conversion + #2 anchor risk) is genuinely unresolved, not softballed.

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: optically connected HBF is SAM amplification for InP/engines — conviction unchanged (medium, draft).
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Baker optics-cluster +1.73% is drift (same second-decimal across 15 names), not a scale-across confirmation — conviction unchanged (medium, draft).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit (Gate 2 fail: photonics re-rate already prices VI/CPO optionality); §4 fiefdom collapse dated but GM conversion unprinted. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Named on layers 7–9 / 11 (InP / engines / scale-across); CPO vs NPO is the wrong axis — no new COHR print — conviction unchanged (medium).
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Multiplane 1.7× fewer switches is an optics unit headwind even while CPO on scale-out remains a power argument — conviction unchanged (medium).

### 2026-09-06
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang — Mispriced / thickest substance; CPO CW laser Dec-qtr recognition claim; cash conversion is the open gate — no conviction/status change (draft/medium).

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: 1060 nm fiber/GR-468 schedule tax flagged vs AMS 850 nm packaging; no FCF/VI print — conviction unchanged (medium, draft).

### 2026-09-12
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]: Augmented — component/metrology sleeve vs pure-play QPU; Convergence scored 3 after evidence-ladder cut (5→3); AI optics dominate returns — conviction unchanged.

### 2026-09-17
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]: Same Korea optics blank — US lasers/modules/CPO as the unnamed third procurement layer behind GPU+HBM — conviction unchanged.

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap SiPh foundry map — COHR laser rationer beside merchant PIC/SoIC scarce layer; not foundry-economics rewrite — conviction unchanged (medium).
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang — laser content form-factor-agnostic; NPO-first then CPO path does not retire discrete laser print — conviction unchanged (medium).

### 2026-10-14
- [[Research/2026-10-14 - NVDA - Meta Spectrum-6 Google Falcon ConnectX-10 OCP Networking - news]]: Multiplane production adoption at Meta is an optics-count headwind; USFP 400G/lane multi-source form factor supports pluggable transceiver vendors — two-sided weak match — conviction unchanged (medium).

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: IA repeats the UHP linewidth failure (<1 MHz OCI-MSA spec); → LOW (hyperscaler qualifies a competitor's CPO laser) still needs a disclosed qualification, not fired — conviction unchanged (medium).
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — USFP pluggables coexist with CPO — conviction unchanged (medium).

### 2026-10-23
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]: VCSEL datarate Outstanding Question partially answered (industry demos ~25–26G, against 200G PAM4-on-VCSEL) — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]: InP-scarcity insight contradicted at the margin by CRDO evidence — part of the 5–50 m scale-up band shifts to GaAs micro-VCSELs; COHR hedged via high-speed VCSELs / PhotonLink multimode CPO, so the question is mix, not direction. Review §Risks/§Bear Case.

### 2026-11-01
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]: validates the InP-scarcity premise; if LITE goes inside MRVL, COHR becomes the only independent high-volume InP laser source for Nvidia and module makers — pressure runs against the CLOSE leg (Nvidia rebalancing toward Lumentum), not fired; rumor — conviction unchanged (medium).

### 2026-11-02
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]: if MRVL–LITE closes, Coherent becomes the only large neutral Western InP laser house; Cignal declines to call a share shift to Coherent; Nvidia stake read as plain equity — no trigger touched — conviction unchanged (medium).

### 2026-11-03
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]: read-across — with Lumentum signed to Marvell (close 1H CY28), Coherent becomes the main independent scale InP laser source for module makers wary of a DSP-vendor-owned supplier; the ~18-month interim is their qualification window. No Coherent datapoint — draft, conviction unchanged (medium).

### 2026-11-05
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]: ambiguous — IA's remark could mean Coherent's own neutrality fails or that the deal pushes module makers toward Coherent; not propagated as directional — conviction unchanged (medium).
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: low signal — no new terms; the H1 2028 close leaves an ~18-month window with Coherent as the largest independent Western InP house (inference) — conviction unchanged (medium).

### 2026-11-06
- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]: Q1 FY27 beat ($2.37B / EPS $2.09) and PhotonLink ~$20B LTA; DC&C 82% of revenue accelerating — validates optical AI cycle thesis; draft status unchanged, conviction unchanged (medium).

### 2026-11-07
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: PhotonLink ~$20B/5yr LTA restated Sector Watch — vault 6 Nov earnings note authoritative; no HIGH/LOW/CLOSE touch — conviction unchanged.

### 2026-11-11
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]: 'No single architecture' supports the CPO/NPO content-parity insight; an NPO-first scale-up still ships COHR content, so the cross-vendor CPO push-out falsifier matters less. TE-aligned vendor education with TE specs only; no HIGH/LOW leg (GM, OCF, hyperscaler laser qualification) touched — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]]: First 6-inch InP fab in production + 2–3 yr catch-up support capacity-as-moat; no HIGH/LOW leg (GM, OCF, hyperscaler laser qualification) touched — conviction unchanged (medium).

### 2026-11-17
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: Restates the Nvidia $2B stake; no new Coherent data — unchanged.

### 2026-11-19
- [[Research/2026-11-19 - MRVL LITE COHR TSM AVGO NVDA AAPL - PhotonCap Apple Data Center SoC Silicon Photonics Hires - deep-dive]]: Apple staffing package-level SiPh for its DC SoC adds a possible non-hyperscaler laser customer; no supplier named; Catalysts bullet — unchanged, conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: Dell'Oro +75% cloud optical revenue, 2028-delivery orders; $2B open-ended buyback — Catalysts bullet — strengthened (mild, duration); conviction unchanged (medium).
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]: light sources needed in either camp; InP capacity doubling again by end-2027; Guangzhi ≥$600M InP LOI cancellable on China licence; independent-supplier angle vs MRVL–LITE — Risks bullet; no GM/OCF leg touched — strengthened (mild); conviction unchanged (medium).

### 2026-11-24
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]: weak evidence-touch on CLOSE leg (a) (Nvidia optical volume toward Lumentum); other CLOSE conjuncts unmet and the ~$20B LTA cuts the other way — Risks — weakened (mild); conviction unchanged (medium).
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]: test-capacity context — Related Research only — unchanged.

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Yuanjie short of CW laser capacity, InP substrate prices up and InnoLight locking ~80% of Sumitomo substrate capacity (chatter [1×: @aleabitoreddit on X]); ASE ~$500M CPO revenue 2027 — InP scarcity supports laser pricing, substrate lock-up is a supply watch item — conviction unchanged (draft).
- [[Research/2026-11-27 - NVDA - SPIL Deep Dive CoWoS Outsourcing to CPO - deep-dive]]: Nvidia CPO engine assembly at SPIL ramping 15X by 2027, 2x again by Q4 2028 — CPO timing pulled forward; laser/engine content vs pluggable cannibalisation — mixed; conviction unchanged (medium).

### 2026-12-03
- Rewrite: body re-underwritten on the FQ1'27 call and filing [Quartr] around scale-up CPO: PhotonLink scale-up sized at ~$5–6B/yr by CY2030 (range $2.5–9B [est.]), ~$20B agreement read as scale-up, price embeds a post-FY28 plateau (16x FY28E); cash falsifier half-fired on FQ1'27 OCF, triggers re-cut — conviction unchanged (medium): duration case stronger, cash and scale-up laser gates open. Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-rewrite 2026-12-03-092744)]]

### 2026-12-08
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Author short COHR on China capacity exposure (vs long AAOI) — single-author positioning, no figures — conviction unchanged (medium).
- [[Research/2026-11-30 - COHR MRVL LITE NVDA AAOI - Damnang If I Have to Pick Only One Optical Company - deep-dive]]: Dated milestones (PhotonLink >$100M Mar-27 qtr, $250M/qtr end-27, scale-up 2H27, $20B contract ramp early 2028) support CPO/margin legs; ~$868M Sep-qtr FCF burn vs $333M contract liabilities undercuts the 'prepayment-funded' framing — supportive with a new cash-flow risk; Feb-27 print is the test — conviction unchanged (medium).
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]]: Possible share gainer if Marvell keeps Cloudlight — mildly supportive — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-12-08 - MRVL LITE - Marvell 1 Billion Optics Claim Still Names No Customer - news]]: merchant optics share-gain assumption contradicted at the margin by Marvell buying Lumentum and bundling scale-up optics — hypothesis, COHR not named. Review §Risks/§Bear Case — conviction unchanged (medium).

### 2026-12-09
- Q1 sales and margins advanced but free cash outflow approached $0.87bn — unchanged; the second curve must fund itself.

### 2026-12-11
- [[Research/2026-12-10 - MRVL LITE - Marvell CEO Says Combined Company Like 33 Billion for 2027 Up From 26 Billion - news]]: Coherent's +50% to $2.37B in the September quarter is cited as industry-wide optical demand; Lumentum lasers bundled with Marvell DSPs is a potential share opening for Coherent on neutrality — directional — conviction unchanged.

### 2026-12-12
- [[Research/2026-12-10 - MRVL LITE - Marvell Scale-Up Optics Zero to 1 Billion Run Rate - news]]: Cross-thesis: a faster copper-to-optics shift supports the secular call, but a combined Marvell–Lumentum selling chips plus lasers could take scale-up sockets Coherent would bid on — merchant scale-up share assumption challenged (mechanism only) — conviction unchanged.

### 2026-12-23
- [[Research/2026-12-11 - NVDA AAOI LITE COHR TSEM - P Equity Expert Call AI Optical Interconnects NPO OCS - deep-dive]]: anonymous P Equity expert call, held 26 Nov 2026, published 11 Dec 2026, unverified channel colour: NPO framed as scale-up, volume production H2 2027, but Coherent 2027 NPO actuals only ~500K–700K and OCS well behind Lumentum — adverse timing read on the PhotonLink $250M/quarter exit-2027 LOW leg (Outstanding Questions), not touched; competitor-qualification LOW leg not touched (Coherent inside NVIDIA and Google NPO chains); conviction unchanged (medium).

### 2026-12-31
- Numbers refresh: 3 metrics updated (3 FMP), 0 material. Largest Δ: EV/Revenue ~6.8x→~6.6x (-3.3%). Snapshot: [[_Archive/Snapshots/COHR - Coherent (pre-numbers 20261231-013433)]]
