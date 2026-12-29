---
snapshot_of: "[[Theses/6515 - WinWay Technology]]"
snapshot_date: 2026-12-29
snapshot_trigger: refresh
snapshot_batch: refresh-2026-12-29-115711
snapshot_publish: true
publish: false
date: 2026-06-08
tags: [thesis, semiconductors, test-equipment, 6515]
status: draft
conviction: medium
sector: Semiconductor Test Equipment
ticker: 6515
fmp_symbol: 6515.TW
source: Web research June 2026 — WinWay investor materials (winwayglobal.com), Digitimes, Taipei Times, CommonWealth, stockanalysis.com (TPE:6515), Simply Wall St, Goldman Sachs note (via Investing.com). Disambiguated from MA-tek / 3587.
key_metrics_last_refreshed: 2026-12-24
---

# 6515 - WinWay Technology

## Summary

WinWay’s 7 December release put November sales at NT$1.175bn, up 87.9% year on year, and January–November at NT$13.341bn, up 92.5%. That establishes demand for its test interface but not socket share or pricing; at NT$3,485 the written 50× forward-entry threshold requires EPS above NT$69.70 on a comparable share basis. [November sales release](https://www.winwayglobal.com/zh-TW/news-detail/hjOWyg1DhheOms8U)

## Key Non-consensus Insights

**1. The test socket re-rates with AI chip power, not chip units, so WinWay's growth decouples from accelerator volume.** Consensus models the socket as units shipped × roughly flat ASP. The reality: as accelerator TDP climbs past 1kW, the test interface must actively cool the device under test, turning a commodity mechanical part into a thermal-engineering system. WinWay's "Liquid Cooling Total Solution" (HyperSocket + HEATCon Titan) means the same chip tested now generates multiples of the socket-plus-thermal revenue it did two generations ago. This is mental-model L2 ("rising floors") expressed at the consumable layer: content-per-chip-tested compounds with every power and packaging step, independent of how many units ship.

**2. WinWay has already displaced the incumbents in the only segment that matters; the share tables haven't caught up.** The Yamaichi-28% / Cohu-22% / "WinWay serves Taiwan" league table describes the legacy mobile-and-commodity socket market. In high-power AI/HPC test sockets, where sub-7nm is 87% of WinWay's book, WinWay is the named leader and self-describes (corroborated by trade press) as "the world's largest test socket supplier." This is mental-model #14 reclassification in progress: the market still prices a regional component maker while a global AI test-interface leader emerges underneath. The multiple follows the reclassification, which is why the stock is up 680% in twelve months, and why the durability question (Insight 3) decides whether that re-rate holds.

**3. The qualification gate is the moat, and AI is widening it.** A test socket and probe card must be qualified per-device, per-program, per-OSAT; swapping interface vendors mid-program risks yield on multi-thousand-dollar packaged parts, so the incumbent interface is sticky for a program's 3-5 year life. AI raises the qualification bar (thermal margin under 1kW+ loads, high-speed SerDes/HBM signal integrity, 2.5D/3D package geometries, and lengthening system-level-test (SLT) sequences), and WinWay's mechanical-electrical-thermal co-simulation with customers earns it design-in before the chip tapes out. This is mental-model #2 (qualification-gate monopoly) at the consumable layer, structurally more durable than the ATE tool it plugs into because revenue is per-chip-tested (consumption), not per-tool-sold (capex). It is the same per-unit-consumed annuity dynamic the [[Sectors/Semiconductor Test Equipment]] note flags for Cohu's contactors: WinWay is the purer, more AI-levered expression.

**4. SLT and probe-card vertical integration are a TAM-expansion the market underweights as "one product."** WinWay is moving from functional-test sockets into system-level test for its US AI GPU/ASIC customers (longer, more thorough test runs = more sockets + more thermal hours per chip) and into vertical/MEMS probe cards via the Wentworth SaberProbe acquisition, putting it adjacent to [[Theses/FORM - FormFactor]] in probe cards while uniquely owning the socket-plus-thermal stack. In-house probe-card output is scaling 6M → 9M units/month into 2026 with a 14M target after the Renwu (Kaohsiung) plant opens in 2027. Two growth legs feeding the same AI-test demand, not one.

**5. This is the cleanest "picks-and-shovels of the picks-and-shovels" AI-test consumable in the vault, and a structural diversifier.** The vault owns the ATE tools ([[Theses/6857 - Advantest]], [[Theses/TER - Teradyne]]) and the probe/burn-in layer ([[Theses/FORM - FormFactor]], [[Theses/AEHR - Aehr Test Systems]]) but not the consumable interface that wears out and is re-bought per program. WinWay is consumption exposure (per-chip-tested), structurally less order-cyclical than the tool-makers whose revenue pulses with book-to-bill. The [[Research/2026-06-06 - semiconductors - Surface Scan]] flagged exactly this gap (the consumable/qualification-gate layers below the equipment) without naming WinWay; this thesis fills it.

## Outstanding Questions

**1. How durable is the liquid-cooling lead: quarters or years?** WinWay holds a world-first US patent on a high-current liquid-cooling test socket, but Cohu (high-end non-memory sockets) and Yamaichi have scale and motive to close the gap. *What answers it:* a competitor liquid-cooling-test launch, or AI-socket share data showing WinWay holding/losing the high-power segment through the Rubin/MI400 ramp.

**2. How much of revenue is genuinely recurring consumable vs one-time new-program sell-in?** The thesis rests on sockets being re-bought as they wear and as programs scale. *What answers it:* management disclosure of consumable/spares mix (changeover kits, plungers) vs new-program revenue, and socket replacement cadence under aggressive AI thermal-test cycles.

**3. What is the real customer concentration behind "North America ~67-80%"?** Nvidia and AMD are confirmed customers; the split across them, hyperscaler ASICs, and OSATs is undisclosed. A single >25% customer would materially change the risk profile. *What answers it:* 10%+ customer disclosures or segment color in filings/calls.

**4. Is liquid-cooling test a structural ASP step-up or a one-time mix win that normalizes?** *What answers it:* gross-margin trajectory as liquid-cooling scales: sustained/expanding ~44% GM confirms pricing power; compression signals the premium is competing away.

**5. What revenue and margin path actually sustains ~76x forward P/E?** Even the +66% 2026 / +30% 2027 consensus growth leaves the multiple rich. *What answers it:* delivery against (or above) that guide, and whether the forward multiple de-rates toward the ~40-57x band the vault tolerates for [[Theses/6857 - Advantest]].

**6. Geography and the Taiwan tail: where is end-demand vs manufacturing?** Sources conflict (NA 67-80% of end-revenue vs an older "majority from China" characterization). Manufacturing is Kaohsiung-centric with a North America plant expansion underway. *What answers it:* segment geographic disclosure and the export-control posture given US AI customers.

**7. Can the probe-card leg take share from FormFactor/Technoprobe, or is it sub-scale?** *What answers it:* probe-card revenue ramp and design wins at advanced-packaging/HBM customers versus the FORM (~31%) / Technoprobe (~15%) incumbents.

**8. What happens to the consumable layer in an AI-capex digestion?** If accelerator unit growth pauses but power keeps rising, does socket+thermal content growth offset volume softness? *What answers it:* revenue resilience in any 2027 hyperscaler capex slowdown: the [[AI Bubble Risk and Semiconductor Valuations]] scenario.

## Business Model & Product Description

WinWay sells the disposable blades and the cooling jacket of chip test. The ATE tool ([[Theses/6857 - Advantest]] V93000, [[Theses/TER - Teradyne]] UltraFLEX) is the razor: a multi-million-dollar capex purchase. The **test socket** is the blade: the consumable electromechanical interface that holds the chip against the tester's pins, re-bought per program and as it wears. As AI accelerators run hot, WinWay also supplies the **thermal "cooling jacket"** the highest-power blades now require, and is the only vendor with a liquid-cooled version in production.

**Product stack:**

| Layer | Products | Economics |
|---|---|---|
| Test sockets | HyperSocket (ultra-large-package, high-freq/high-speed, 2.5D/3D), coaxial, burn-in, PoP, CRS sockets | Consumable, per-program, qualification-gated |
| Thermal control | HEATCon Titan (high-power), ATC, E-Flux 4.0, chillers; world-first liquid-cooling socket (US patent); "Liquid Cooling Total Solution" = HyperSocket + HEATCon Titan | ASP step-up, AI-power-levered, the differentiator |
| Probe cards | Vertical (Wentworth SaberProbe), WLCSP, MEMS probe cards | Newer leg; 6M→9M→14M units/mo capacity ramp into 2027 |
| Interposers / spares | i-Bump interposers; changeover kits, plungers | Recurring consumable / aftermarket |
| Services | Mechanical / electrical / thermal simulation; B2B technical support | Design-in lock-in, drives qualification |

**Revenue heuristic (the economics the reported segments obscure):** the durable way to read WinWay is (a) consumable sockets + spares: recurring, per-program, the annuity base; (b) thermal-control systems: the AI-power-levered ASP step-up, where the moat lives; (c) probe cards: the second growth leg. By application, AI/HPC is ~42-50%+ and rising; sub-7nm is 87% of the book (leading-edge concentration). By geography, North America is ~67-80%, with Taiwan and China splitting the remainder. Founded 2001 in Kaohsiung; ~36.0M shares outstanding, ~21% insider-owned, net cash.

## Industry Context

WinWay sits in the test-interface node of the back-end value chain, between the ATE tool and the chip, physically in the test cell at the OSAT or foundry. The overall semiconductor test-socket market is ~$2.5B (2024), growing 6-8%, but that blended figure masks a two-speed market: a commoditizing legacy/mobile socket business and a high-power AI/HPC segment growing multiples faster, where WinWay leads.

**Competitive map:**

| Segment | Leaders | WinWay position |
|---|---|---|
| Test sockets (overall, legacy) | Yamaichi (~28%), Cohu (~22%, high-end non-memory), Enplas, ISC (elastomer), LEENO (#2, also sells pins), Yokowo (mobile/5G), Smiths, Johnstech | Historically regional; now segment leader in AI/high-power |
| AI / high-power sockets + thermal | **WinWay** (liquid-cooling, HyperSocket) | **#1 / "world's largest"** |
| Vertical / MEMS probe cards | FormFactor (~31%), MJC/Micronics (~20%), Technoprobe (~15%), MPI (~10%) | New entrant via Wentworth; scaling capacity |

The market is fragmented (50+ socket suppliers), which is the bear's anchor, but fragmentation describes the commodity tier, not the AI/thermal tier where qualification and thermal IP concentrate demand. Pricing power is rising in AI sockets (thermal complexity + design-in lock-in) and flat-to-down in legacy sockets. Customer power is the asymmetry: WinWay's AI customers (Nvidia, AMD) are few and powerful, but in-program switching cost is high, so leverage is balanced during a program and contested at each new design-in. The structural forces all push the same way (accelerator power scaling past 1kW, 2.5D/3D packaging multiplying test touchpoints, SLT adoption lengthening test time, and HBM/advanced-packaging test intensity), the same intensity dynamic the [[Sectors/Semiconductor Test Equipment]] note documents for ATE and the [[Mental Models/Industry - Semiconductors]] frames as #1 (emerging bottleneck) and L2 (rising floors).

## Key Metrics

**9 December review.** [6515.TW price history](https://finance.yahoo.com/quote/6515.TW/history/): TWD 3,485 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/6515.TW/financials/), twelve months to 2026-09-30: operating revenue TWD 13.3bn, operating income TWD 3.31bn (24.9% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/6515.TW/cash-flow/) was TWD 1.35bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~NT$96.9bn [illustrative] | NT$3,485 on 8 December × ~36.0m historical shares; confirm current shares before using for per-share targets. |
| EV/Revenue | ~20.1x | EV ~NT$298.6B; net cash ~NT$3.4B; EV/EBITDA ~126x: rich on any horizon |
| Revenue Growth | +35.5% | TTM ~NT$8.54B; Q1'26 ~NT$2.98B; FY24 was +57%. 2026/27E per Goldman |
| Gross Margin | ~40.6% | Operating margin ~24.8%; net margin ~20.6%; EBITDA margin ~30%; EPS (TTM) ~NT$48.9 |
| FCF Yield | ~1.4% | FCF ~NT$596M (OCF ~NT$1.12B) vs ~NT$302B cap: suppressed by capacity-expansion capex. Quality offsets: ROIC ~49.7%, ROE ~29.8%; div NT$25 (~0.3% yield) |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (AI sockets/SLT/probe/CPO still throw a high-frequency feed), Gate 2 fails because ~171x trailing / ~76x forward after +680% already prices it. Founder-CEO Mark Wang (Apr 2001–, dual Chairman+President) holds 13.33% as of the 18 Apr 2026 年報; 2022 RSA vests 80% on EPS; 2025 pay averaged ~35 months on 1,219 people (31 Mar 2026) vs 994 YE2024, via bonus + matching ownership trust. Insiders were net sellers through 1Q26. [MC-6]/[G-10] entropy is not live at this scale, so the lens does not lift the [G-7] pipeline coefficient. Swing: whether EPS-tied RSA and the trust still bind as headcount heads for ~1,500.

## Bull Case

Higher accelerator power can raise thermal-management content and replacement frequency per test insertion. If the present sales run rate survives slower accelerator unit growth and gross margin holds, a consumables multiple has a stronger foundation than the legacy share tables imply.

AI test-interface leadership compounds into a multi-year, ~30%+ revenue grower at ~44% gross margin and ~50% ROIC: a genuine compounder, not a cyclical. Each accelerator generation (Nvidia Rubin, AMD MI400, hyperscaler ASICs) pushes TDP higher and packaging more complex, making the test-thermal problem harder and widening WinWay's liquid-cooling lead while lifting socket-plus-thermal content per chip faster than units. SLT expansion and the probe-card leg roughly double the addressable content per customer. Orders booked 5-6 months out and a 14M-unit probe-card capacity target by 2027 give visibility. The equity math mirrors [[Theses/6857 - Advantest]]: the forward multiple is full, so the story works on earnings: if WinWay holds AI-socket leadership and scales SLT/probe, 30%+ EPS growth carries the stock even through multiple compression. Sell-side targets sit NT$11,545-15,000 (vs ~NT$8,665), and consensus is Strong Buy (9 buys, 0 sells).

## Bear Case

A record November can equally represent customers fitting new lines or buying spares ahead of a ramp. A premium multiple puts the loss on the shareholder if equipment installations peak before the replacement stream is large enough, even if the initial socket design wins are real.

The June valuation priced multi-year flawless execution. At that reference date ~171× trailing / ~76× forward P/E, ~126x EV/EBITDA, and a ~0.2% FCF yield after a +680% twelve-month run is a momentum structure as much as a fundamental one. The product is, at bottom, a mechanical consumable in a fragmented 50+-supplier market where Yamaichi (28%) and Cohu (22%) have scale and every incentive to close a thermal lead that may be 1-2 years, not structural. The kill mechanism is concentration: ~67-80% of revenue rides on a handful of US AI-accelerator customers, so a single adverse event (an AI-capex digestion (an inference-efficiency breakthrough of the TurboQuant/DeepSeek type per [[AI Bubble Risk and Semiconductor Valuations]]), a customer in-sourcing the test interface, or one lost design-in at Nvidia or AMD) hits revenue and the multiple simultaneously. The losing world: AI capex plateaus in 2027, competitors reach thermal parity, socket ASPs normalize, growth decelerates to ~15%, and a 76x→25x forward de-rate halves the equity even as earnings rise. A Taiwan-tail manufacturing disruption or export-control entanglement (US customers, Kaohsiung fabs) is the tail on top.

## Catalysts

The >30% growth leg is met for November, not sustained through 2027; named top-two-customer share gains, stable gross margins through that period and <50× forward P/E remain unconfirmed. The monthly statement alone cannot test two-quarter margin compression or a competitor design win.

- **Monthly revenue prints** (Taiwan-listed; disclosed monthly): the highest-frequency momentum/deceleration signal. Ongoing.
- **Q2 2026 earnings (~Aug 2026):** SLT volume ramp evidence, AI-socket mix, margin trajectory as liquid-cooling scales.
- **Nvidia Rubin / AMD MI400 test ramps (H2 2026-2027):** next-gen >1kW accelerators that need liquid-cooling test; the clearest demand pull.
- **Renwu (Kaohsiung) probe-card plant start-up (2027):** capacity step to 14M units/month; validates the second growth leg.
- **Negative watch:** hyperscaler capex commentary signalling AI digestion; any competitor liquid-cooling-test launch; first customer-concentration disclosure; momentum unwind from the NT$11,490 high.

## Risks

- **Thesis risk: contestable thermal moat.** The liquid-cooling lead is patent-protected but Cohu/Yamaichi/ISC have scale; thermal parity within 1-2 years would erase the ASP premium that justifies the re-rate.
- **Thesis risk: reclassification reverses.** If the AI-socket premium proves cyclical rather than structural, WinWay reverts to a fragmented-market component maker and the multiple compresses hard.
- **Thesis risk: customer in-sourcing / design-in loss.** A top AI customer bringing test-interface in-house, or choosing a competitor at the next tape-out, removes a large revenue block given concentration.
- **Position risk: valuation de-rate.** At ~171x trailing / ~76x forward, the stock can halve on multiple compression alone (AI Bubble Risk macro, momentum unwind) with no change in fundamentals.
- **Position risk: Taiwan tail + export controls.** Kaohsiung-centric manufacturing and ~67-80% US-customer revenue create geopolitical and supply-disruption exposure.
- **Position risk: liquidity/accessibility.** TWSE-listed, high nominal share price (~NT$8,665), ~21% insider-held float: harder to size and exit than the vault's US/JP test names.

## Conviction Triggers

→ **HIGH if:** WinWay sustains >30% YoY revenue growth through 2027 with stable-to-rising gross margin AND discloses AI-socket or SLT share gains at a top-2 US AI accelerator (confirming durable design-in), AND the forward P/E de-rates below ~50x (valuation catches down to growth).

→ **LOW if:** gross margin compresses >300bp over 2 consecutive quarters (signal: competitor thermal parity / pricing pressure) OR Cohu/Yamaichi wins a liquid-cooling AI-socket design-in at Nvidia or AMD.

→ **CLOSE if:** AI/HPC revenue declines YoY for 2 consecutive quarters (signal: AI-capex digestion reaching the consumable layer) OR a top customer in-sources the test interface, removing >15% of revenue.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: <!-- [[Generalist - Overview]] (always) · the matching Industry note (e.g. [[Industry - Semiconductors]]) · any relevant Lens note (e.g. [[Lens - Automation & AI Readiness]], [[Lens - Value Layer Monopoly]]) --> [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Management and Culture]]
- **Triggers that fired**: <!-- For each pertinent trigger/test/lens: name it, the model it came from, and the one-line read it produced for this opportunity — held as a hypothesis to test -->
	- Management & Culture [MC-1] · gates: Gate 1 pass (AI sockets/SLT/probe/CPO feed); Gate 2 fail (~171x / ~76x after +680% already prices conversion); lens inert as conviction modifier.
	- Management & Culture [MC-2] · incentive duration: founder-CEO 13.33% (18 Apr 2026 年報); 2022 RSA 80% EPS-gated not TSR; employee matching ownership trust; insider Form-equivalent transfers are net sales/gifts through 1Q26, not clustered buys.
	- Management & Culture [MC-7] · org form: ~1,219-head (31 Mar 2026) product/functional precision manufacturer, well below the ~5,000 matrix heuristic; no dated pole-transition.
	- Management & Culture [MC-6] · bureaucratic entropy: headcount 994→1,219 in 15 months is scaling, not decay; founder dual-role is the fighting mechanism, untested past ~1,500.
- **Disconfirming check**: <!-- Where multiple models agree, treat it as a trigger to disconfirm: the bear case, the single falsifying datapoint, and the base-rate / outside view this thesis must beat --> Gate 2 is already closed (the 股后 multiple priced the optionality feed), so [MC-2] founder-ownership plus EPS-tied RSA is a cue to disconfirm, not to raise conviction. [MC-6]/[G-10]: most corporate new-venture pursuit destroys value; SLT/probe/CPO adjacencies must beat the reference class of mid-cap component makers over-extending at cycle peak. Single falsifier remains the thesis CLOSE trigger: AI/HPC revenue down YoY for two quarters, or a top customer in-sourcing the test interface.

## Related Research

- [[Sectors/Semiconductor Test Equipment]]: sector home; ATE duopoly, contactor/socket layer, HBM test-intensity step-function, Cohu consumable-annuity insight
- [[Theses/6857 - Advantest]]: ATE peer; the tester WinWay's sockets interface with; valuation-on-earnings analog (~40-57x forward)
- [[Theses/TER - Teradyne]]: ATE peer; UltraFLEX platform; custom AI ASIC test ramp
- [[Theses/FORM - FormFactor]]: probe-card #1 (~31%); direct competitor in WinWay's probe-card leg
- [[Theses/AEHR - Aehr Test Systems]]: wafer-level burn-in; adjacent test-interface consumable
- [[AI Bubble Risk and Semiconductor Valuations]]: the de-rate / AI-capex-digestion scenario that frames the position risk
- [[Research/2026-06-06 - semiconductors - Surface Scan]]: flagged the consumable/qualification-gate test-interface gap this thesis fills
- [[Mental Models/Industry - Semiconductors]]: #1 (emerging bottleneck), #2 (qualification-gate monopoly), #14 (reclassification), L2 (rising floors)
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] — SEMIVISION (TE-aligned): at 224G+ socket contact geometry, compression and thermal design are the electrical channel

## Legacy Callouts
<!-- Auto-managed by /archive-callouts. Addressed callouts older than the sweep threshold (default 180 days) are moved here from their original sections. Do NOT hand-edit. To exempt a callout from sweeping, add [[pinned]] to its header in-place. -->

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~NT$110.5bn [illustrative]→~NT$96.9bn [illustrative] (-12.3%); FCF Yield ~1.2%→~1.4% (+0.20pp). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~NT$124.1bn [illustrative]→~NT$110.5bn [illustrative] (-11.0%); FCF Yield ~1.1%→~1.2% (+0.13pp). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ~NT$125.5bn [illustrative]→~NT$124.1bn [illustrative] (-1.1%); FCF Yield ~1.2%→~1.1% (-0.11pp). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~NT$129.3B→~NT$109.5B (Δ-15.3). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: FCF Yield ~0.4%→~1.1% (Δ0.65). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$145.4B→~NT$148.5B (Δ2.1). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~NT$178.4B→~NT$145.4B (Δ-18.5). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$179.7B→~NT$178.4B (Δ-0.7). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$202.4B→~NT$179.7B (Δ-11.2). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$198.9B→~NT$202.4B (Δ1.7). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ~NT$213.7B→~NT$198.9B (Δ-6.9). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: EV/Revenue ~21.1x→~20.1x (Δ-4.5). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~NT$223.8B→~NT$216.0B (-3.5%). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 2 metrics updated, 1 material. Largest Δ: EV/Revenue ~32x→~21.1x. Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Market Cap ~NT$279.8B (~US$10.2B)→~NT$254.1B. Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20260902-221940)]]
### 2026-06-08
- Initial thesis created. Conviction: medium — world's #1 AI test-socket supplier with a world-first liquid-cooling thermal moat (sub-7nm 87% of book, AI/HPC ~42-50%) compounding on per-chip test-interface content growth, but ~171x trailing / ~76x forward P/E and ~67-80% North-American AI-customer concentration cap the case. Disambiguated from MA-tek (3587). Status draft pending `/status 6515 status draft→active`.

### 2026-07-12
- Numbers refresh: 1 metric updated, 0 material. Market cap ~NT$302B→~NT$279.8B (-7.3%, immaterial). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20260712-173508)]]

### 2026-07-12 (/numbers)
- Numbers refresh: 1 metric updated, 0 material. Gross margin (TTM) ~43.5%→~43.3% (fmp_symbol confirmed 6515.TW, exchange-suffix fix re-fetch). Snapshot: [[_Archive/Snapshots/6515 - WinWay Technology (pre-numbers 20260712-184014)]]

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert; Gate 2 fail after 股后 re-rate (171x/76x prices the pipeline). Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-11-11
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]: Adjacent analogy only (WinWay sells test, not production NPO sockets): the 'socket is the channel' mechanism matches the thermal-socket moat; production NPO sockets and socket-contact test are a speculative adjacency — conviction unchanged (medium).

### 2026-12-09
- November sales +87.9%: near-term volume strengthened — unchanged; gross margin, replacement demand and the full 2027 gate remain open.
