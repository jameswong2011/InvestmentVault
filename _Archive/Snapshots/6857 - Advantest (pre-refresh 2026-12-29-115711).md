---
snapshot_of: "[[Theses/6857 - Advantest]]"
snapshot_date: 2026-12-29
snapshot_trigger: refresh
snapshot_batch: refresh-2026-12-29-115711
snapshot_publish: true
publish: false
date: 2026-12-03
tags: [thesis, semiconductors, semiconductor-test-equipment, ATE, HBM, AI-compute, 6857, ADVT]
status: active
conviction: medium
sector: Semiconductor Test Equipment
ticker: 6857.T
source: Q4 FY2025 results (8 May 2026), sell-side reports, vault sector note [[Sectors/Semiconductor Test Equipment]]
key_metrics_last_refreshed: 2026-12-24
quartr_id: 15570
---

# Advantest (6857.T)

## Summary


Advantest now expects ¥967bn operating income on ¥1.863tn sales, a 51.9% margin. This is strong evidence for test spending on increasingly complex AI logic, but it makes the valuation unusually sensitive to how many orders are permanent additions to required tester hours rather than customers reserving machines ahead of delivery. [Advantest October FY26 forecast](https://www.advantest.com/en/investors/financial-highlights/forecast/).

### Earlier underwriting and evidence

Advantest supplies the testers that every AI accelerator, custom ASIC, server CPU and high-performance memory device must pass before shipment, and the stock has worked on a different mechanism from the one we underwrote in May 2026. The original case was an under-modelled capacity step-function in HBM final test (HBM4 at 14-18 hours per stack on vendor field data, against ~10 hours flat in sell-side capacity models); three earnings prints later no company has disclosed per-stack hours, memory test systems are guided to ¥229.0B of ¥1,863.0B FY2026 sales (12%), and the realised driver is SoC test, where management puts share at 66% in CY2025 (56% in CY2024; the ~95% HBM-final-test and ~80% high-end-logic figures are sell-side estimates) with a stated path above 70%. FY2025 (to March 2026) printed ¥1,128.6B of sales (+44.7%) and EPS of ¥515, and the FY2026 guide has been raised at every print, from ¥1,420B of sales and ¥627.5B of operating income in April to ¥1,863B and ¥967B (51.9% margin, EPS ¥1,027) on 28 October; SoC-tester build capacity has passed 5,000 systems a year, the 10,000 target has been pulled from its original end-FY2028 schedule to end-CY2027 (Nikkei, 13 November; annual capacity, not installed base). Two May pillars have failed on their own metrics: Services and Others runs at 9-10% of sales against the ~22% baseline and >30% FY2027 target we wrote, and Teradyne's Magnum 7H is ramping at the largest HBM makers, though no final-test qualification win has been disclosed. At ~¥27,860 (~¥20.1T, ~26.6x FY2026e on FMP consensus EPS ¥1,046 / 35.2x TTM) the stock sits inside the 22-28x SEMICAP peer range after a 12.94% one-day fall on 25 November with the guide intact, so the residual risk is cyclical rather than a premium still to unwind: operating margins above 50% on a capacity base that has just doubled, 'just-in-case' inventory, and a 2028 AI-capex digestion debate in a business whose operating income halved on a 13% sales decline in FY2023. Medium conviction reflects a thesis that has been right on the stock and remains unproven on its mechanism, with Conviction Triggers that are mis-scaled on both their unit and price basis.

## Key Non-consensus Insights

**HBM4 test-time is a step-function in the engineering and still absent from the disclosure.** Sell-side ATE capacity models extrapolate ~10 hours/stack through HBM5; vendor field data and TSMC/SK Hynix CoWoS-L qualification trials pointed to 14-18 hours for HBM4, a 40-80% jump driven by higher die counts, doubled I/O lanes (2,048-bit vs 1,024-bit), expanded BIST coverage for thermal/timing failure modes, and KGSD (Known-Good Stacked Die) gates on $40K+ assemblies. Seven months on it is neither confirmed nor refuted: no memory vendor and no Advantest print has given per-stack hours, the supporting evidence is directional (management has test times rising 'by multiples' across some generations; an unconfirmed report puts Rubin final test at ~7x Hopper), and the die-count leg has weakened, with Rubin staying on 12-Hi HBM4 and Rubin Ultra weighing an 8-Hi mix that moves demand from hours per stack to stack count. The May arithmetic (16 hours across ~21M stacks requiring ~5,800 V93000 systems against ~3,000) should be set aside: the 5,000 → 10,000 capacity figure is SoC testers, while Advantest's high-speed DRAM platforms (T5503HS2, T5801) are reported as memory test systems, guided to ¥229.0B for FY2026 against ¥1,375.0B for SoC, so the step-function, if it exists, has to show up as memory test sales outgrowing HBM bit shipments, and so far it is in no sell-side model and no reported number.

**The 5,000 → 10,000 systems/year capacity option has been exercised early, and it is an AI-logic number.** SoC-tester build capacity (annual production capacity, not installed base) passed 5,000 systems a year by the 28 October call, about five months ahead of our May read of 5,000 as a March 2027 'bare minimum'; the 10,000 level originally scheduled for end-FY2028 has been pulled forward to end-CY2027 [2 sources: Nikkei; Digitimes via Semi Doped] ([[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]), with the date due to be confirmed on the January call, and Lefever describes the next step as 'another doubling from 10,000 to 20,000', for Mid-Term Plan 4 in May 2027. Buy-side discounted the target as aspirational after the FY2023 down-cycle (sales down 13% to ¥486.5B on mature-node inventory absorption, separate from leading-edge AI capacity); it has been delivered through contract manufacturers that carry the scale and keep fixed costs low. The capacity is sized to GPU, custom-ASIC and CPU tester demand under 18-month customer forecasts, and HBM test hours play no visible part in it. The open leg is price: the EXA Scale QX test head (17 November 2026) extends the platform, but the 15-20% ASP step-up we attached to a 'Gen 3' system in 2027 is our May estimate, unconfirmed by the company, and the evidence of pricing power so far is gross margin (57% in FY2024, 64% in FY2025, 71.1% in Q2 FY2026), part of it mix and a one-time inventory reversal.

**The services-annuity re-rating has failed on its own metric, and hardware margin has done the work instead.** We underwrote services at 18-22% of revenue rising to >30% by FY2027 on the SEMICAP playbook (ASML services ~35%, LRCX CSBG ~37%). The reported segment says otherwise: Services and Others was 9.7% of FY2025 sales (¥109.2B, growing 12.7% against 49.3% for Test Systems) and 8.9% of H1 FY2026, at a segment margin of ~8% in FY2025 and ~28% in H1 FY2026 against ~51% and ~59% for Test Systems, and the >30% target we attributed to a March 2026 CMD has not been corroborated in any filing or call. The installed-base lock-in is real (test programs, load boards and recipes are platform-native), but it is monetised through new systems, configurations and licensing rather than a contract annuity. The multiple argument therefore changes shape: at ~26.6x FY2026e (~¥27,860) the stock sits inside the 22-28x SEMICAP range on a 51.9% guided operating margin, the old 40-50x 'fully priced' bucket has gone, and what would hold or lift the multiple is evidence that margins above 50% survive a flat revenue year, which cannot be tested before the FY2027 guide in late April and Mid-Term Plan 4 in May 2027.

**AI-logic test proliferation was the second-derivative driver in May and is the first-order driver now.** Advantest holds incumbent test programs for AWS Trainium 2/3, Microsoft Maia, Meta MTIA and Google TPU v5/v6 (our May mapping, from teardown and channel chatter), each a 2-4 year tester deployment with custom load boards, probe cards (FormFactor single-source for high-end) and test methodology IP that does not port to Teradyne without 12-18 months of re-qualification. Since then the SoC tester market grew 68% to $6.9B in CY2025 and management's CY2026 estimate has moved from $8.7-9.5B in April to ~$11.5B in October, Advantest's share rose from 56% to 66% with further gains expected in 2026 and 2027, including at accounts 'where we weren't necessarily the incumbent', and agentic AI has added server CPUs (x86 and Arm on the same V93000) as a volume leg that was in nobody's model. Customers are quoting mid-to-high-50s CAGRs through 2029, which the base rate for sustained growth at this revenue scale argues against, and the counter-evidence sits at the edges of the share number: Teradyne's compute test rose nearly 50% YoY in Q3 2026, it expects dual-vendor sourcing to open more compute sockets in 2027, and its Titan HP burn-in adds an insertion outside the final-test socket where share is measured. Today's wins are forward bookings for as long as procurement teams tolerate a single vendor at 66-70%.

**Tokyo Seimitsu is the vertical-integration option, and FormFactor's move towards Teradyne has raised its strategic value without advancing its delivery.** The partnership with Tokyo Seimitsu (probe stations), announced on 16 December 2025 around a die-level prober, is the first equipment-level vertical move from a Japanese ATE OEM in 15 years: probe-to-tester integration is becoming a system optimisation problem (signal integrity at 2,048-bit I/O, thermal envelope over long test cycles, throughput on $40K+ assemblies), and an integrated platform by 2028 would compress the FormFactor moat (probe cards are a ~$2.5-3B TAM of which Advantest captures none). Since May, Teradyne has agreed a $300M equity stake in FormFactor (13 October 2026) under a collaboration naming HBM, advanced packaging and silicon photonics, so the prober and probe-card layer under Advantest's cells is partly aligned with its only rival, and Advantest's one shipped adjacency, the silicon-photonics cell, runs on the FormFactor/TEL TRITON prober. Twelve months on no Seimitsu product has shipped and no revenue is disclosed, so this stays option value outside the base case and sell-side models, now with a defensive purpose.

> [!question] 2026-05-17 → Addressed 2026-05-17
> **Prompt:** *Explain what a probe card is and how does it relate to a testing equipment.*
>
> **Response:** Probe card is the wear-part electromechanical interface that physically lands thousands of micro-spring contacts on die pads — for HBM4 at 2,048-bit I/O it lands ~3,000+ contacts at micron-level position tolerance while maintaining signal integrity at multi-GHz speeds, sitting between the V93000 tester and the wafer/die. Full breakdown of the tester + probe-card + load-board + handler stack and probe-card OPEX economics: §Business Model & Product Description → Tester ecosystem — probe cards, handlers, load boards.

> [!question] 2026-05-17 → Addressed 2026-05-17
> **Prompt:** *Are there test quality, test 'yield' issues for the ATE process, influenced by equipment age/quality and specific OSAT operating knowhow*
>
> **Response:** Yes — test "yield" is bidirectional (escapes vs overkill, with HBM4 overkill at 0.5% representing ~$260M/year of scrapped good silicon at 2027 industry volumes). Equipment age effects are modest on the leading-edge fleet (HBM lines run ≤3-year-old EXA Scale exclusively), but OSAT and customer operator know-how is the bigger variable and compounds the IP moat — pushing realistic switching cycles to 18-30 months rather than the 12-18 months cited from IP re-qualification alone. Full mechanism: §Industry Context → Test quality, yield, and operator know-how dynamics.

## Outstanding Questions

**Does HBM4 test-time actually run 14-18 hours in production, or do BIST optimisation and parallel test hold it near 10 hours?** This remains the variable the original thesis rests on, and it remains unanswered: the 14-18h number comes from CoWoS-L qualification trials at TSMC and early HBM4 sampling at SK Hynix M16, and no company disclosure through 3 December (SK Hynix's Q3 2026 results, Advantest's April, July and October prints) has given per-stack hours or an HBM-specific test revenue line. What the prints did say cuts both ways: management keeps buffer capacity because of 'uncertainties in test times and insertions' (July) and has test times rising by multiples across some generations (12 November), while the CY2026 memory-tester market stayed at the midpoint of $2.5-3.0B through two upward revisions to SoC. If memory vendors test 4-8 stacks in parallel the per-stack time stays high but per-system throughput improves, and if stack heights fall (the 8-Hi mix under discussion for Rubin Ultra) the driver becomes stack count. The next tests are SK Hynix's Q4 2026 results in late January 2027 and Advantest's Q3 FY2026 call on 27 January 2027, where management has promised a quantified CY2027 tester market.

**Will Teradyne win an HBM hybrid-bonding qualification, and does the window open before our Q4 2027 deadline?** Hybrid bonding (BESI's D2W moat) requires new test methodology and dual-source qualification trials, but JEDEC's April 2026 package-thickness relaxation deferred its mandatory adoption to HBM5, which puts the re-qualification window in 2028-2029, probably beyond the date our CLOSE trigger was written to. The gate is being probed earlier and lower in the stack instead: Teradyne's Magnum 7H (HBM2E through HBM4E, base-die wafer test to memory core test and burn-in) is shipping in volume at 'the largest HBM manufacturers', Magnum E2 launched in September for next-generation HBM, Teradyne reported a record Memory test quarter in Q3 2026 and agreed a $300M FormFactor stake in October, and Korean suppliers (Techwing's cube prober, Digital Frontier) plus SK Hynix's in-house HBM4 SiP/SLT test are taking insertions around the final-test socket. None of this is a disclosed final-test win at Samsung or SK Hynix, and SK Hynix remains on Advantest for HBM3/3e/4 final test as far as any source shows, but Samsung, the natural Teradyne path-in, has been closing the HBM revenue gap (Bernstein has it ahead of SK Hynix in 3Q26, [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]), which raises the weight of the less-locked customer. One Teradyne final-test slot moves the framing from 'Advantest monopoly' to roughly 70/30 and removes the scarcity premium on the memory line; it stays the explicit kill trigger in Conviction Triggers below, with the caveat that its deadline may now precede the event it was built to catch.

**Has the capacity question flipped from shortage to overbuild?** In May the worry was that Advantest could not build fast enough and would push customers into Teradyne dual-sourcing trials; with more than 5,000 SoC systems a year in place, 10,000 pulled into 2027 and 20,000 under discussion, the constraint has moved to components (memory for the testers themselves, where customers 'have to provide us the memory' to get testers) and the risk has moved to the other side of the ledger. Management now runs a 'just-in-case' model with strategic inventory, has lifted some product capacity tenfold and some module capacity twentyfold, and states that insufficient capacity is a greater risk than inventory write-downs, which is the correct call in an allocation market and also the posture equipment vendors hold at the top of a cycle. The offsets are that contract manufacturers carry most of the fixed cost, the platforms are long-lived so inventory does not obsolesce quickly, and customers are sharing 18-month forecasts. We need quarterly tracking of inventory against sales and of lead times (reported, unconfirmed, at 6-8 months for packaging and test tools in October), since lengthening inventory with shortening lead times would be the first sign that the build has overshot.

**What share of AI-logic test does Advantest hold once hyperscalers second-source?** Management's answer is 66% of SoC test in CY2025 heading above 70%, a majority in each of GPU, custom ASIC and CPU, and share gains continuing through 2027, with the official statement on the 70% level due around the April 2027 results. Trainium 2, Maia 100 and TPU v5p were V93000 per teardown chatter, but hyperscaler procurement teams avoid single-source dependencies, and the opposing datapoints have accumulated: Teradyne's first merchant-GPU win in Q1 2026 (customer unnamed through its Q3 release), its expectation that dual-vendor sourcing opens more compute sockets in 2027 with a hyperscaler ramp weighted to mid-2027, and Google's reported qualification of TPU v7 on both platforms. Nvidia expects its total test capacity to double from CY2026 to CY2027, funding KYEC's US and Singapore sites directly, and whether that floor fills with V93000 alone is the test of the 'industry standard' claim. A drift from 66% towards 60% by 2028 would not show in revenue while the market grows 50% a year, which is why the share figure at each calendar-year disclosure matters more than the sales line.

**Does China exposure shrink by regulation or by substitution?** China was about 19% of sales on the July 2026 call (our May figure of 12-15% understated it), primarily mature-node logic and memory test, and BIS's October 2024 controls already restrict certain test equipment above defined performance thresholds. The binary we wrote, an expansion that covers V93000 EXA Scale class testers, does not appear in any source we hold through the October 2026 update cycle; the live legislative vector is the Senate MATCH Act (S.4281), which would coordinate allied tool curbs, reaches servicing and foreign-direct-product rules, and could ride the FY2027 NDAA vote this month, with test equipment not named in the reporting we have. The slower channel is already running: China imports more than 80% of its memory testers, but TBSTest has shipped DRAM wafer and final-test systems in volume since 2024 (~15% of China memory ATE in 2026E) and CXMT is building a CNY 10.8B in-house test and module plant with the ATE vendor undisclosed. A regulatory hit would remove revenue at once and force inventory write-downs, on an exposure that at ~19% of guided FY2026 sales is roughly ¥350B [est.], several times the ~$400-600M we sized in May, while substitution bleeds the commodity-memory sleeve over years and leaves HBM and AI-logic test untouched, since no Chinese HBM final-test adoption is evidenced.

**Does final test move towards the foundry as the HBM base die becomes logic?** TSMC's CoWoS-L architecture for HBM4/5 pulls more of the integration value chain into the foundry (logic die, HBM stack and interposer tested as an integrated assembly), whereas HBM final test has historically been done by the memory vendors before shipment. There is a credible bear case in which TSMC pushes a 'ship-and-integrate' model where final test happens post-CoWoS-L and it procures its own ATE fleet; this would not eliminate Advantest demand but would reset pricing power, since TSMC has scale-buyer leverage that SK Hynix lacks. The April 2026 TSMC technology symposium and the JEDEC HBM4 updates passed without such a disclosure in any source we hold, and the question has instead sharpened at the custom base die: Google is reported to be sourcing a custom HBM5 base die through MediaTek for TPU v10, SK Hynix has built in-house HBM4 SiP/SLT test, and hybrid-bonded stacks blur who owns design-for-test between memory vendor, foundry and ASIC house. Advantest's seat in Applied's EPIC programme (joining front-end process data to back-end test, with Teradyne and FormFactor absent from the roster) is the hedge; the observable is who buys the testers for HBM4E/HBM5 base-die and stack test in 2027-2028.

**Does ~26.6x forward P/E leave V93000 EXA Scale any premium to the SEMICAP comp group, which trades 22-28x on the peers named below?** Advantest trades at ~26.6x FY2026e (FMP EPS ¥1,046, ~¥27,860) / 35.2x TTM: the May ¥420-480 EPS book is obsolete after FY25 printed ¥515. ASML at 28x, AMAT at 22x, LRCX at 24x, KLAC at 28x (peer multiples as set in May 2026, not re-verified at this refresh). The stock now sits inside that peer range on a raised earnings base, so any further compression is a multiple event, not a missed May-consensus print. Two adjustments cut against the headline: guided FY2026 net income of ¥741.5B carries ¥57.0B of H1 financial income, ¥54.2B of it valuation gains on strategic-investment instruments, so the multiple on operating earnings is nearer 29x than 27x [est.], and with the services pillar gone and the HBM step-function unreported the multiple rests on AI-logic test alone; a further ~25-30% compression would put the stock at ~19-20x, below every peer named, so the multiple-driven downside is narrower than at ¥36,870 while the earnings-driven downside (see Bear Case) is wider. The operating thesis can still be right while the stock underperforms.

**Is the SiPh production cell Advantest's socket or FormFactor's?** (added 2026-10-16) The V93000 + FormFactor/TEL TRITON electro-optical cell is installed at 300 mm SiPh foundries and in volume, and turnkey optical racks are selling out ("couldn't keep up with demand"), so SiPh test is now a small shipping line, not only press-release optionality. But the cell runs on FormFactor's optical/fiber-alignment prober IP, and Teradyne took $300M of FormFactor equity under a collab that names SiPh (13 Oct). If FormFactor offers the same stack under Teradyne testers, Advantest's first-mover cell becomes a contested socket — a SiPh version of the Teradyne-share question, and a challenge to Insight #5's tester-ecosystem framing. The 28 October call gave the first sizing: management sees CPO test doubling or tripling annually for a couple of years to a roughly $1B market, growing fast but 'smaller than SoC testing', and claims a strong and growing share; FormFactor lifted its 2026 TRITON/CPO outlook to >$30M the same day, and ficonTEC's ATE-agnostic prober (16 November) makes the prober layer a three-way contest with the tester socket left with the incumbents. *Still to be answered by*: TRITON exclusivity terms; any Advantest steer of SiPh probing to Tokyo Seimitsu; V93000 count per SiPh cell; Advantest's own SiPh revenue, which remains undisclosed, as does any OpenLight shipment ([[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]]; [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]).

## Business Model & Product Description

**Core business**: Automated Test Equipment (ATE): large-format semiconductor test systems that verify die functionality at wafer probe and final test stages. ATE is the "exit gate" for every advanced semiconductor before shipment. Advantest's product line splits across SoC test (logic, including AI accelerators and CPUs), memory test (DRAM, HBM, NAND), and a smaller mechanical handling/services arm.

**Revenue segmentation** (FY2025 actuals to March 2026, ¥1,128.6B total revenue; Advantest moved to two reportable segments from FY2025, and the four-way FY2024 split in our May underwriting summed to ¥622B against reported FY2024 sales of ¥779.7B, so it is withdrawn):

| Segment | FY2025 Revenue | % of Total | FY2026 read (28 Oct guide: ¥1,863.0B) | Key Products |
|---------|----------------|------------|----------------------------------------|--------------|
| Test System Business | ¥1,019.4B (+49.3%) | 90.3% | H1 ¥770.2B (+61.2%); SoC test systems guided to ¥1,375.0B and memory test systems to ¥229.0B for the year | V93000 EXA Scale (SoC); T5503HS2 / T5801 (DRAM), T5851 (NAND); M4841 / M5241 handlers |
| Services and Others | ¥109.2B (+12.7%) | 9.7% | H1 ¥75.0B (+53.7%), 8.9% of H1 sales | Support services, consumables, test interface boards |

**Flagship product, V93000 EXA Scale**: Multi-site, multi-platform ATE introduced 2021. Modular pin scale architecture allows configuration for 5nm/3nm/2nm leading-edge logic (GPUs, AI ASICs, CPUs, networking), extended in 2026 by the Pin Scale 5000B digital card (April) and the EXA Scale QX test head with 36 instrument slots (November). Single system price: $3-5M depending on pin count and instrument loadout (our May estimate). Advantest does not disclose unit shipments; annual SoC-tester build capacity passed 5,000 systems in October 2026, which makes the 800-1,000 unit figure in our May underwriting unreliable and leaves the unit thresholds in Conviction Triggers mis-scaled.

**HBM test workflow analogy**: Think of HBM final test like "stress-testing a 16-storey building before signing off occupancy." Each floor (DRAM die) must be individually verified, then the building's vertical integration (through-silicon vias, signal integrity across 2,048 I/O lanes, thermal performance under load) is tested as a system. A failed test means the entire $40K+ assembly is scrapped. The economic value of accurate test is therefore extreme, and the test step lengthens with every additional floor (HBM4 ships at 12-Hi for Rubin with 16-Hi in preparation; HBM5 is expected at 16/20-Hi), although a move to shorter 8-Hi stacks would trade hours per stack for more stacks.

**Business model nuances**:
- **Test program IP lock-in**: Customer engineering teams spend 6-12 months developing test programs for each new chip. The test program is V93000-platform-native. Switching to Teradyne requires a 12-18 month re-qualification cycle. This is the source of the high-end logic share moat (66% of SoC test in CY2025 on management's figure).
- **Capital intensity at customer**: A typical HBM final test cell costs $4-5M (tester + handler + probe card + load board). Our May 2026 estimate had SK Hynix deploying 200-400 cells for the HBM4 ramp and Samsung similar; neither has disclosed a count. Tester is the largest single line item, and since October 2026 customers have begun funding the test floor directly (Nvidia's $1.1B advance to KYEC).
- **Services revenue is sticky and lower margin than hardware**: the May underwriting had 35-40% operating margin on services against 25-30% on hardware; reported segment margins run the other way, ~8% for Services and Others in FY2025 and ~28% in H1 FY2026 against ~51% and ~59% for Test Systems, so mix shift towards hardware is what has lifted the blended margin from 29.3% in FY2024 to a guided 51.9%.

**Geographic mix**: overseas customers were 99.4% of H1 FY2026 sales; Taiwan is the largest shipping region, SoC-tester demand is driven predominantly by US fabless companies, and China was about 19% of sales on the July 2026 call. The FY2024 split in our May underwriting (Taiwan 31%, Korea 25%, China 14%, US 12%, Japan 11%, RoW 7%) is unverified and understated China.

### Tester ecosystem — probe cards, handlers, load boards

A complete test cell is an integrated four-component stack, not the ATE alone. The tester is the most expensive line item but the smallest fraction of total cell touchpoints over a 7-10 year service life.

| Component | Function | Vendor landscape | Price per HBM4 cell |
|-----------|----------|------------------|---------------------|
| **Tester** | Signal generation / measurement: drives test patterns into the die, captures response data, runs BIST routines | Advantest ~95% in HBM final test (sell-side est. at May 2026); Teradyne Magnum 7H now ramping at the largest HBM makers | $3-5M |
| **Probe card** | Electromechanical interface: thousands of micro-spring contacts land on die pads (wafer probe) or socket contacts (final test); routes signals tester ↔ die | FormFactor dominant in high-end; MJC/Micronics (Japan) and Korean players (Korea Instrument, MicroFriend) at adjacent tiers | $150K-$500K |
| **Load board** | PCB that routes signals between tester pin electronics and the probe card / socket; custom-designed per chip program | Customer engineering teams + third-party fabricators | $50K-$200K |
| **Handler** | Mechanical robot: picks, places, temperature-conditions, and presents die to the tester; performs binning and throughput sequencing | Advantest M4841 (memory) / M4171 (SoC), Cohu, Hon Tech | $400K-$1M |

**Probe card economics**: the probe card is the wear part. It physically contacts die pads hundreds of thousands of times per shift, oxidizes, deforms, and requires periodic cleaning + eventual replacement. For HBM4 the lifetime is roughly 2,000-10,000 touchdowns depending on geometry and contact metallurgy. Probe-card OPEX over a tester's service life can rival the tester capex itself, making FormFactor the single largest consumable-spend vendor in the V93000 HBM ecosystem.

**Why this matters to the Advantest thesis**: probe-card consumption scales with test cycles. As HBM4 final test lengthens from 10h to 14-18h per stack, probe-card touchdowns per assembly rise proportionally: replacement frequency goes up 40-80%, benefiting FormFactor. The December 2025 Tokyo Seimitsu partnership is strategically logical against this backdrop: vertical integration would let Advantest capture probe + test platform economics rather than leak rising probe-card value to FormFactor, a leak that matters more now that Teradyne is taking a $300M stake in FormFactor. The integrated platform is the optionality flagged in Non-consensus Insight #5.

## Industry Context

The ATE market is a structural duopoly that has tilted towards Advantest as AI took over the mix: the tester market reached ~$9B in CY2025, the SoC tester market within it grew 68% to $6.9B and is tracking ~$11.5B for CY2026 alongside $2.5-3.0B for memory testers, and management puts its SoC share at 66% (56% in CY2024) and cites 61% of the $2.1B CY2025 memory-tester market, which supersedes the ~31% / ~23% / ~6% Advantest / Teradyne / Cohu split we carried in May. The duopoly has been stable for two decades. Switching costs (test program IP), capital intensity of the equipment base ($3-5M per tester), and the multi-year qualification cycle for new chip programs prevent new entrants. China's domestic ATE push (Changchuan, Huafeng, TBSTest in memory) is targeted at mature nodes and commodity DRAM; 7nm and below remain Advantest/Teradyne.

**Sub-segment dynamics** (shares are vault sub-segment estimates set in May 2026 unless stated as management figures):

- **HBM final test**: Advantest ~95% share on sell-side estimates. The 'Teradyne <5%, Samsung legacy positions' framing is stale: Magnum 7H is ramping at the largest HBM manufacturers across wafer test, memory core test and burn-in, and our Teradyne work has it above 50% of HBM wafer test, a different insertion from final test. SK Hynix is single-sourced on Advantest for HBM3/3e/4 final test as far as any source shows. This is the most concentrated pocket of the ATE market, though at ~12% of Advantest's guided FY2026 sales the memory line is no longer the largest or fastest-growing one.
- **High-end logic (AI accelerators, advanced CPUs)**: Advantest ~80%, Teradyne ~20% on sell-side estimates, with management claiming a majority in each of GPU, custom ASIC and CPU. Custom AI ASICs (Trainium, Maia, MTIA, TPU) primarily V93000. NVIDIA Blackwell/Rubin uses V93000, although Teradyne booked a first merchant-GPU win in Q1 2026 with the customer unnamed. AMD MI300/MI350 uses both platforms.
- **Mobile SoC (smartphone application processors)**: Teradyne ~60%, Advantest ~40%. Apple A-series, Qualcomm Snapdragon historically Teradyne UltraFLEX.
- **Mature logic, microcontrollers**: Fragmented, Teradyne slight lead.
- **NAND test**: Advantest ~40%, Teradyne ~35%, others 25%.

**Value chain position**: ATE sits between fabrication (TSMC, Samsung Foundry, SK Hynix) and assembly/test outsourcers (ASE, Amkor, JCET), or, for IDMs (Samsung, Intel), inside the fab itself. The customer is the chip designer or memory vendor; the deployment is at the fab or at the OSAT. Test economics are increasingly being pulled forward in the value chain: wafer test (Cohu strength) handles defect screening before packaging, final test (Advantest strength) handles post-packaging validation. As HBM packaging value rises ($40K+ for HBM4), the cost of late-stage test failure rises proportionally, making final test ROI extremely positive even at elongated test cycles.

**Pricing power trajectory**: Improving, and visible in the margin more than in any disclosed ASP. ATE has historically been a price-taker in logic (Teradyne competition), but allocation has shifted dynamics: customers need throughput more than price, TSMC is reported to be forgoing tool discounts, and Advantest reprices through configurations and licensing to pass on DDR component costs. Gross margin has gone from 57% in FY2024 to 64% in FY2025 and 71.1% in Q2 FY2026 (with a one-time inventory reversal in H1 and management guiding operating margin to settle in the low 50s). The +15-20% ASP step on a V93000 'Gen 3' in 2027 remains our May estimate; the pricing-discipline test will come in the first flat year, since the last down-cycle (FY2023) took operating margin from 29.9% to 16.8%.

**Structural forces reshaping the sector**:
- AI-logic test content and insertions per device (the realised driver: GPU, custom ASIC, and CPU volume from agentic AI)
- HBM test-time elongation (the original central thesis, still unreported)
- Custom AI ASIC proliferation (every hyperscaler builds their own silicon, each needs a 5-7 year test infrastructure commitment)
- Hybrid bonding adoption (BESI's D2W moat; deferred to HBM5 in 2028-2029, which is when the Teradyne window opens)
- Customer-funded test capacity (Nvidia's $1.1B KYEC advance; total Nvidia test capacity to double CY2026 → CY2027)
- China onshore ATE buildout (targeted at mature nodes and commodity DRAM, not yet a leading-edge threat)
- Burn-in and system-level test growing outside the ATE socket (Aehr's WLBI, Teradyne's Titan HP; Advantest has not entered WLBI)
- Silicon-photonics / CPO test (a ~$1B market on management's estimate; Advantest ships the V93000 + TRITON cell on a FormFactor prober)

### Test quality, yield, and operator know-how dynamics

ATE test "yield" is a bidirectional problem and both sides have meaningful $-impact at HBM-class assembly values:

1. **Test escapes** (underkill): defective die passes test, ships, fails in the field. Worst outcome: for HBM4 a single escape contaminating a $40K+ HBM assembly triggers multi-million-dollar customer warranty claims plus brand damage at the memory vendor. Drivers: inadequate test coverage, BIST instrumentation gaps, recipe blind spots, measurement drift over calibration cycles.
2. **Overkill** (false rejects): good die fails test and gets scrapped. Pure yield loss: at HBM4 16-Hi stacks the marginal die value is ~$2,500, so overkill of 0.5% across 2027 industry volumes (~21M stacks) is ~$260M of scrapped good silicon annually. Drivers: tester calibration drift, recipe over-tightening, probe-card wear at end-of-life, handler thermal variability.

**Equipment age effects are modest on the leading-edge fleet**. V93000 Smart Scale systems deployed 2015-2019 require more frequent calibration, exhibit higher field-failure rates on legacy pin electronics, and lack the BIST instrument modularity of EXA Scale, but SK Hynix and Samsung have actively rotated those out of HBM lines. HBM3/3e/4 production uses ≤3-year-old EXA Scale exclusively. For mature-node logic and DRAM the legacy fleet matters more, but that segment is not where the thesis lives. Age is therefore not the differentiator at the leading edge.

**OSAT and customer operator know-how is the bigger variable, and it compounds the IP moat**. Test program development, recipe tuning, parallel-test choreography, BIST configuration, and handler-tester synchronization require 6-18 months of customer engineering effort per new chip program. ASE (Taiwan), Amkor (Korea), SPIL, JCET, plus SK Hynix and Samsung in-house test engineering teams have built institutional expertise in V93000 EXA Scale methodology across thousands of chip programs since 2021: recipe libraries, parallel-test patterns, handler-integration tricks, BIST tuning conventions, calibration workflows. This is operator tribal knowledge that lives in engineering teams, not codified IP.

Even if Teradyne's UltraFLEX matched V93000 spec-for-spec tomorrow, the operator know-how would take 12-18 additional months to rebuild equivalent recipe maturity at any given OSAT or memory vendor. The realistic switching cycle for high-complexity chips is therefore 18-30 months: IP re-qualification PLUS operator skill rebuild PLUS probe-card/handler ecosystem re-optimization, meaningfully stickier than the 12-18 month IP-only number cited in Non-consensus Insight #4.

Hyperscalers who actively multi-source ASIC test (Google maintaining both V93000 and UltraFLEX qualifications across TPU generations per industry chatter) deliberately preserve OSAT know-how on both platforms as a procurement hedge, confirming the know-how moat is real, valuable, and recognized by the most sophisticated procurement teams in the customer base.

## Key Metrics

**9 December review.** [6857.T price history](https://finance.yahoo.com/quote/6857.T/history/): JPY 28,035 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/6857.T/financials/), twelve months to 2026-09-30: operating revenue JPY 1.45tn, operating income JPY 723bn (50.0% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/6857.T/cash-flow/) was JPY 463bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ¥19.60T | At ~¥27,860/share, 724M shares outstanding |
| Enterprise Value | ¥19.8T (~$124B at ¥160/USD) | As of 2 Dec 2026: market cap ¥20.11T less net cash ~¥0.30T (30 Sep 2026 balance sheet) [est.] |
| EV/Revenue (FY2026e) | 12.2x | As of 2 Dec 2026: EV ¥19.8T over consensus FY2026e revenue ¥1.62T (FMP, 18 analysts), which lags the 28 Oct company guide of ¥1.863T (10.6x on guide); TTM EV/Sales ~13.7x [est.] |
| EV/EBITDA (FY2026e) | ~20x | As of 2 Dec 2026: EV ¥19.8T over guided FY2026 OP ¥967B plus FY25 D&A ¥25.6B [est.]; TTM ~26x [est.] |
| Forward P/E (FY2026e) | 26.6x | As of 2 Dec 2026: FMP FY2026e EPS ¥1,046 at ~¥27,860; 27.1x on company-guided EPS ¥1,027.08; TTM P/E 35.2x |
| Revenue Growth (FY2026e YoY) | +43% | FMP FY2026e ¥1.62T vs FY25 ¥1.13T; LFY was +44.7% |
| Gross Margin (FY2024) | 56% | FY25 printed 64%; TTM 65.7%: already through the ~63% FY26 guide |
| Operating Margin (FY2024) | 26% | FY25 printed 44%; TTM 45.8%: already through the 32% FY2027 target |
| FCF Yield (FY2026e) | 1.5% | Low: reflects valuation, not cash generation |
| Net Cash | ~¥302B (~$1.9B at ¥160/USD) | At 30 Sep 2026: cash ¥401.8B less ¥100B zero-coupon convertible bonds due 2031 [est.]; excludes investment securities. Funds the ¥280B buyback (to 24 Mar 2027) + capacity expansion |
| HBM final-test share | ~95% (sell-side est.) | NOT management-stated; mgmt discloses ~66% overall tester share (FY25, +10pp YoY) and "majority" in AI accelerators |
| High-end logic test share | ~80% (sell-side est.) | NVIDIA, custom AI ASICs; mgmt frames AI-accelerator share as "majority" globally |
| V93000 production capacity | >5,000 → 10,000 systems/yr | Annual SoC-tester build capacity (NOT installed base); >5,000/yr in place at the 28 Oct 2026 call; 10,000/yr target pulled forward to end-CY2027 (13 Nov 2026, Nikkei/Digitimes via Semi Doped) from an original end-FY2028 schedule; 20,000/yr under internal discussion ahead of MTP4 (May 2027) |
| Services Mix | 9.7% FY2025; 8.9% H1 FY2026 | 'Services and Others' segment: ¥109.2B of ¥1,128.6B and ¥75.0B of ¥845.2B; the 15% → >30% FY2027 path in the May underwriting is uncorroborated and the SEMICAP convergence narrative is refuted on this metric |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (HBM test-time, SiPh, die-level probing are a real optionality feed); Gate 2 failed when graded in August 2026 at ¥36,870 / 45.5x FY2026e, where the conversion premium was already in the multiple; at ~¥27,860 / ~26.6x the premium has largely left the price, so the gate needs re-grading before the Inert verdict is relied on. Org conversion would grade Weak if psychosis reopened. [MC-7] product/functional org confirmed: Test System Business Group with V93000 Product Unit (Ralf Stoffels), Memory Test BU (Mitsuru Sakai), DH/ATS units as Executive Officer seats; 7,241 employees (Mar 31, 2026) past any matrix ceiling. [MC-2] May 22, 2025 policy sets Group CEO mix 1:1:4 base:bonus:stock; FY2025 Lefever ¥1,217M (~68% RS+PSU); bonus on net income, PSU on EPS + r-TSR vs Nikkei Semiconductor Index; no ROIC or product-volume metric; no open-market buys found; parent policy-held listed book is Micronics Japan ¥1.4B (probe-card stake), not a keiretsu pile. [MC-6] fighting mechanisms vs 1954-vintage entropy: Apr 1, 2024 Lefever (Advantest America 1998) succeeded Yoshida as Group CEO, Tsukui as President/COO; Japan-parent tenure 20.16 years / age 45.68; MP-1 first graduates May 2025 (application-not-recommendation, 20s promoted); Feb 2026 authority delegated to unit leaders. [MC-6]/[G-10] not beaten: Yoshida remains Chair and Nom/Comp member; Tokyo Seimitsu die-level prober (Dec 16, 2025) and OpenLight SiPh (Jun 23, 2026) are unshipped press-release optionalities, and the one adjacency that has shipped, the V93000 + FormFactor/TEL TRITON SiPh cell (foundry volume, Oct 2026), runs on a partner's prober. Swing: a shipped Seimitsu/OpenLight product or ROIC in PSU; until then grade on #2 qualification-gate and [G-7].

## Bull Case


At [JPY 28,035 on 08 December](https://finance.yahoo.com/quote/6857.T/history/), using the note’s 724m-share assumption and management’s ¥741.5bn net-income forecast gives roughly 27× guided earnings. The previous bull case can work without an HBM test-time surprise if new SoC capacity is absorbed at firm prices and a larger installed base translates into paid upgrades.

The AI-logic test cycle runs through 2027 as management describes it: demand exceeds supply through CY2027, the tester market grows again at or above the ~50% of recent years, SoC share moves from 66% towards 70% as the V93000 holds its 'industry standard' position across GPU, custom ASIC and CPU (Trainium 3, Maia 200, MTIA and TPU generations stay on the platform, with Teradyne taking incremental compute sockets but under 15% of new high-end wins), and the 10,000 systems/year capacity lands by end-CY2027 through contract manufacturers without a fixed-cost step. The HBM leg, which has contributed little that is visible so far, becomes an add-on: SK Hynix's P&T6 back-end pull-in, Samsung's HBM4E ramp and Onyang back-end fab, and test times that do run 14-18 hours as stacks move to HBM4E/HBM5 lift memory test sales faster than HBM bits, with parallel-test optimisation recovering only ~15% of throughput and no Teradyne final-test slot. The MATCH Act passes without ATE in scope and China holds near 19% of sales, and Mid-Term Plan 4 in May 2027 commits to the 20,000-system step with operating margin held in the low 50s. On those assumptions FY2027 (to March 2028) sales reach ~¥2.6T (+40% on the FY2026 guide, +28% on the annualised H2 FY2026 run-rate), operating income ~¥1.35T at a 52% margin, and EPS ~¥1,370 on ~715M shares after the buyback [est.]; at 30x, above the 22-28x peer band and a multiple the stock exceeded as recently as October, that is ~¥41,000, about 47% above the current price and level with the ¥41,990 52-week high. The position would then carry a SEMICAP-grade margin profile with duopoly-leader share and a customer-funded demand base, earned on hardware and without the services annuity we originally required.

**Key valuation framework**: on the guided structure every ¥100B of sales at a 52% operating margin and a ~27% tax rate is ~¥52 of EPS on ~720M shares, and every point of operating margin on ¥1.86T of sales is ~¥19 of EPS [est.]. Guided FY2026 EPS is ¥1,027 (FMP consensus ¥1,046), so the earnings path turns on two variables, FY2027 sales growth and whether margin holds above 50%, with the buyback (up to 11M shares / ¥280B to 24 March 2027, after ¥114.3B in FY2025 and ¥105.9B in H1 FY2026) worth ~1.5% of the share count. A re-rating from ~26.6x to 30x adds ~13%; the rest of the bull case has to come from earnings.

## Bear Case


At the same equity value, a one-third decline in guided net income lifts the implied multiple to roughly 41×. Tester supply expanding faster than utilisation would hurt both price and factory absorption; slower memory test does not need to be disproved for this downside to materialise.

AI capex digests in CY2027-2028 as hyperscalers conclude that aggregate ROIC on AI infrastructure sits below the cost of capital, and tester orders, which customers placed on 18-month forecasts in an allocation market, are among the first items pushed out: SemiAnalysis has already cut its 2030 accelerator capex forecast by 40% to $923B (mostly price, with logic wafer area down 15% and HBM bits down 12%), GPU rental prices lost upward momentum in late November, and TrendForce has DRAM contract prices declining from 1Q28. Advantest enters that with capacity doubled and doubling again, 'just-in-case' inventory, and a 52-56% operating margin that includes mix and one-off benefits, and its own history gives the operating leverage, since a 13% sales decline in FY2023 halved operating income. Teradyne converts dual-vendor sourcing into compute share and its FormFactor-aligned stack into an HBM final-test slot at Samsung (the natural path-in, and the vendor gaining HBM share), HBM4 test-time is held to 10-12 hours by parallel test (16-32 stacks per system) so the memory leg never arrives, services stay near 10% of sales, the MATCH Act or a BIS listing reaches ATE and takes a slice of the ~19% China exposure with inventory write-downs, and the yen strengthens from the ¥160 H1 average through the ¥150 guidance rate. FY2027 sales fall ~20% from the FY2026 guide to ~¥1.5T (still a third above FY2025), operating margin retreats to ~42%, below FY2025's 44.2%, and operating income of ~¥630B gives EPS of ~¥640 [est.], nearly 40% under FY2026 guidance. At 20x, below the 22-28x peer band and where the further compression described in Outstanding Questions ends, the shares trade at ~¥12,800, about 54% below the current price and under the ¥18,270 52-week low. The 25 November session, a 12.94% fall with the guide intact, showed how little operating news that path needs in order to start; the operating thesis can be partly right and the shares can still underperform by a wide margin.

## Catalysts


The price exceeds the written ¥10,000 CLOSE line; the same rule describes 55–60× forward earnings, which is not replicated by the current guide. Flag the literal breach for reconciliation without revising the rule. No cited SK Hynix per-stack disclosure establishes the >14-hour HIGH leg; January system bookings and the competitor qualification window remain open.

Earlier catalyst calendar (dates and expectations as originally recorded):

| Date | Event | Direction |
|------|-------|-----------|
| 2026-07-29 / 2026-10-28 (passed) | Q1 and Q2 FY2026 earnings (Advantest) | Resolved bullish: record quarters and two guide raises (sales ¥1,420B → ¥1,714B → ¥1,863B; OP ¥627.5B → ¥846B → ¥967B); upside from SoC, memory testers at midpoint, no HBM4 per-stack disclosure |
| 2026-10 / 2026-11 (passed) | BIS update cycle; SK Hynix Q3 results | Resolved neutral: no ATE-specific listing in sources held; no HBM4 test-time disclosure, so the first HIGH leg went untested; Samsung 12-Hi HBM4E reported through Nvidia qualification with no Teradyne final-test mention |
| 2026-12-09 to 11 | SEMICON Japan (50th edition, Tokyo Big Sight) | Watch: Tokyo Seimitsu die-level prober a year after announcement; EXA Scale QX |
| 2026-12 | FY2027 NDAA vote, MATCH Act (S.4281) rider possible | Bear risk: allied tool curbs with servicing and FDPR scope; ATE not named so far |
| 2026-Q4 | Teradyne's $300M FormFactor stake expected to close | Bear watch: co-optimised FORM–TER cell for HBM and SiPh |
| 2027-01-27 | Advantest Q3 FY2026 earnings | Critical: quantified CY2027 tester market, date for 10,000 systems/yr, memory test trajectory; test date for the second HIGH leg |
| 2027-01 (late) | SK Hynix Q4 2026 and Teradyne Q4 2026 results | HBM4 test commentary; Teradyne memory test and compute dual-sourcing |
| 2027-03-24 | End of the ¥280B / 11M-share buyback window | Support: ~1.5% of shares outstanding |
| 2027-04 (late) | FY2026 results and first FY2027 guide; KYEC US test site HVM (April) | Critical: first guide for the year the capacity doubling lands in; official statement on SoC share |
| 2027-05 | Mid-Term Plan 4 | Critical: 20,000-system step, visibility through 2028-2029, margin targets |
| 2027-H1 | Vera Rubin ramp (slipped on HBM4 supply); Samsung HBM4E mass production; 8-Hi HBM4 shipments from 2Q27 | Mixed: more HBM test capacity against later GPU final-test volume |
| 2027-Q4 | End-CY2027 10,000 systems/yr target; deadline on the Teradyne HBM trigger legs | Trigger deadline; 'Gen 3' ASP step (our May estimate) unconfirmed |
| 2028-2029 | HBM5 hybrid-bonding re-qualification window | Critical: Teradyne's best opening in memory final test, after our Q4 2027 deadline |
- **Nvidia-funded test capacity doubling, 2026 → 2027 (added 2026-11-19):** Nvidia's supply-chain release recaps KYEC's commitment to double semiconductor test capacity from 2026 to 2027 and expand into the US, alongside SPIL's turnkey bump/interposer/assembly/test line (mid-2029). Each doubling of OSAT test floor is tester demand; watch V93000 bookings against the >900-unit HIGH leg ([[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]). SemiAnalysis's capex cut is mostly price, with wafer area −15% and HBM bits −12%, so unit-driven test demand is among the least-hit layers ([[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]).

## Risks

**Thesis risks** (the investment case is wrong):

1. **HBM4 test-time normalises via parallel test, or HBM4 volume arrives late**: the original pillar can fail two ways. If SK Hynix deploys 16-32-channel parallel test in 2027 H2, per-system throughput improves 50-100% and the step-function compresses by half; and the volume itself can defer, as it has with the Vera Rubin ramp slipping into H1 2027 on HBM4 supply, Rubin staying on 12-Hi and Rubin Ultra weighing 8-Hi, a deferral the May risk did not model and both monthly stress tests flagged. With memory test at ~12% of guided FY2026 sales the direct earnings exposure is smaller than our original framing implied, and the larger cost is to the mechanism that justified owning this name over other AI equipment. Mitigation: monitor SK Hynix HBM4 test commentary on earnings calls, FormFactor probe-card volume signals (parallel test requires more probe cards per tester), and Advantest's memory test sales against HBM bit growth.

2. **Teradyne wins an HBM final-test qualification at Samsung or SK Hynix**: see Conviction Triggers for the explicit threshold. Hybrid bonding requires new test methodology (BIST IP for D2W interface verification) and is the most plausible entry point in 5+ years, but its deferral to HBM5 puts that window in 2028-2029, and in the meantime Teradyne is building position around the socket: Magnum 7H in volume at the largest HBM makers, Magnum E2, a record Memory test quarter and a $300M FormFactor stake that aligns the prober layer with it. Mitigation: track Teradyne's memory disclosures each quarter, Samsung's HBM share (the less-locked customer), and FORM–TER product announcements once the stake closes.

3. **Services mix stays near 10%**: realised. The SEMICAP-annuity re-rating we underwrote required 22% rising to >30%; the reported segment is 9.7% of FY2025 sales and 8.9% of H1 FY2026, growing more slowly than hardware in FY2025 and at a lower margin. The live form of the risk is that 50%+ operating margins rest on hardware mix and allocation pricing with no annuity underneath them, so a flat year tests the margin directly. Mitigation: track Services and Others growth against the installed base, and segment margins by half.

4. **AI-logic test demand digests into a doubled capacity base**: the risk has widened from individual programs underperforming (Trainium failing commercially, Maia losing to Nvidia internally at Microsoft, MTIA cancelled) to the aggregate. Tester orders lag and amplify chip volumes, customers ordering on 18-month forecasts in allocation can push out as quickly as they pulled in, and Advantest is carrying strategic inventory and a 10,000-unit build plan into a period where the 2030 capex forecasts are being cut and the raised FY2026 guide has been named as first in line for revision if AI demand is double-counted. Mitigation: monitor inventory against sales, lead times, hyperscaler capex disclosures and OSAT test-floor plans (KYEC, ASE), where ASE has already put its 2027 priority on assembly and wafer probe over final test.

**Position risks** (the thesis is right but the stock underperforms):

5. **Multiple compression from peak valuation — now largely realised**: the de-rating this risk named has happened without a print miss. On 25 Nov the stock fell 12.94% to ¥23,745 with no company-specific news (Tokyo Electron −12.5%, SoftBank −14.8% the same session), ~32% below the 28 Oct guide-raise close, while the FY26 guide (OP ¥967B) went up; market cap over guided FY26 net income has moved from ~34.5x to ~23x [est.] `[1×: GuruFocus; CNBC cross-check]`. That puts Advantest inside the SEMICAP 22-28x band rather than far above it, so the residual risk is no longer convergence from a premium but a cyclical de-rating on post-2027 AI-spend doubts (Futurum's Bulk: Japanese equipment makers carry the most beta to a 2028 WFE decline), a sentiment argument with no order, booking or test-hour data behind it. The multiple recovers only if the 27 January 2027 Q3 print quantifies a CY2027 tester market and order book that outlast the 2028 doubts, with or without the HBM4 test-time step-function. The stock has since retraced to ~¥27,860 (~26.6x FY2026e, ~27x market cap over guided FY26 net income on the same basis), ~17% above the 25 Nov close and still inside the 22-28x peer range, so the de-rating is partly retraced rather than extended.

6. **Currency risk on JPY/USD**: Advantest reports in JPY and 99.4% of H1 FY2026 sales were to overseas customers. The yen has been a tailwind, averaging ¥160/USD in H1 FY2026 against a ¥150 guidance assumption, which management cites among the drivers of the record half and which inverts the yen-strength risk we wrote in May; the reversal tail is a Bank of Japan tightening path or an oil-shock rates move that takes the yen back through ¥150, where a move to ¥130 would cut translated revenue by roughly 19% from the H1 rate [est.]. Limited hedging.

7. **China, by regulation or by substitution**: China is ~19% of sales, not the 12-15% (~$500M) we sized in May. No BIS listing covering V93000-class testers has appeared through the October 2026 cycle; the MATCH Act (servicing and FDPR scope, possible NDAA vehicle in December 2026) is the regulatory vector to watch, and it would take revenue at once with inventory write-downs. The second channel is gradual and already running: domestic DRAM wafer and final-test substitution (TBSTest ~15% of China memory ATE in 2026E, CXMT's in-house test plant), which bleeds the commodity-memory sleeve without touching HBM or AI-logic test.

## Conviction Triggers

```
→ HIGH if:
  - SK Hynix Q3 2026 earnings (Nov 2026) confirms HBM4 final test time >14 hours per stack in production with explicit per-stack disclosure, AND
  - Advantest Q3 FY2026 backlog disclosure (Jan-Feb 2027) shows V93000 system bookings >900 units for CY2027, AND
  - No Teradyne HBM qualification win at SK Hynix or Samsung disclosed through Q4 2027

→ LOW if:
  - Services revenue mix tracks below 22% of total at any Q1/Q3 FY2027 disclosure (signal: SEMICAP re-rating thesis failing), OR
  - Two consecutive quarters of V93000 system shipment guidance below 700 units/year cadence (signal: capacity step-function deferred or absent), OR
  - China entity-list expansion published by BIS that explicitly covers V93000 EXA Scale class testers (signal: ~$500M revenue gone, multiple compresses)

→ CLOSE if:
  - Teradyne wins at least one HBM5 hybrid-bonding memory qualification at Samsung or SK Hynix by Q4 2027 (signal: duopoly resumes, monopoly multiple invalidated), OR
  - Stock trades above ¥10,000 (~55-60x forward P/E on FY2027 consensus) — reflecting full SEMICAP re-rating priced in with no remaining margin of safety, OR
  - SK Hynix or Samsung publicly disclose parallel-test deployment (>16 channels per system) that compresses HBM4 effective test time per stack below 9 hours
```

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-2 pass, evidence-tested against July-2026 web research; 2026-08-20 Management & Culture backfill; 2026-12-03 refresh added #3): [[Generalist - Overview]] · [[Industry - Semiconductors]] (#2, #3, #13, #18, #19) · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *#18 right stock, wrong mechanism*: the core HBM4 test-time pillar (14–18h/stack) remains UNCORROBORATED by any public source; the realized driver is SoC/AI-accelerator test (share 56%→66% CY2025, +10pp). FY26 guide raised ~33% within one quarter to ¥1.42T (Apr 27); the operating thesis is winning on the pillar the thesis called secondary. Needs decomposition before re-underwriting.
	- *#2 qualification-gate: eroding at the periphery before the CLOSE window*: Teradyne Magnum 7H "ramping at the largest HBM manufacturers" (plural, KGSD-capable; the <5%-Teradyne framing is stale); Korean insurgents at SK Hynix (Digital Frontier wafer-inspection kit, Techwing cube-prober first order); SK Hynix built in-house HBM4 SiP/SLT test. None trips the CLOSE trigger literally (no HBM5 hybrid-bonding qual win), but the kill-trigger's Q4-2027 timing may be too late: the gate is being probed now.
	- *Services annuity (Insight #3)*: REFUTED direction: services ~10% of sales (¥103B / ¥988B FY25), not the thesis's ~22% baseline, and falling as hardware surges; the SEMICAP-annuity re-rate pillar is failing on its own metric.
	- *Capacity call option (Insight #2)*: CONFIRMED: 3K→5K (Mar 2027 "bare minimum")→7.5K→10K by end-2028, may accelerate. *#5 Tokyo Seimitsu*: real, announced Dec 2025. New optionality: OpenLight silicon-photonics test partnership (Jun 23).
	- *#19*: >6-month ATE lead times are the demand signal; yen at 162 (guide assumes 150) is a tailwind that inverts the thesis's JPY-strength risk; BOJ at 1.00% hiking is the reversal tail.
	- *#3 capital cycle* (fired 2026-12-03 refresh; hypothesis): the supply response is now visible on the vendor's own side: SoC capacity >5,000/yr with 10,000 pulled to end-CY2027 and 20,000 discussed, 'just-in-case' strategic inventory, and management ranking under-capacity above write-down risk (12 Nov) while 18-month customer forecasts replace orders as the planning input. Reference class: FY2023, sales −13% and operating income −51%. Counter: EMS-carried fixed costs and long-lived platforms; test against inventory/sales and lead times.
	- *Price-basis caveat retired* (2026-12-03): the 'unusable until a `/numbers 6857` rebase' note in the disconfirming check below is superseded: the body is rebased to ¥27,860 / ~26.6x FY2026e (2 Dec); the >¥10,000 CLOSE leg stays literally breached and far from its 55-60x intent, and the unit legs stay mis-scaled against >5,000 systems/yr.
	- Management & Culture [MC-1] · gates: Gate 1 pass (HBM/SiPh/die-level probing feed); Gate 2 fail at 45.5x FY2026e, conversion premium already priced.
	- Management & Culture [MC-2] · incentive duration: CEO 1:1:4 mix, FY2025 Lefever ¥1,217M (~68% stock); bonus = net income, PSU = EPS + r-TSR; no ROIC/product-volume; no open-market buys.
	- Management & Culture [MC-5] · merit vs tenure: MP-1 (May 2025) opened manager seats to 20s via application; Japan-parent tenure still 20.16 years / age 45.68; Gallup engaged 26%→32% (2021→2024).
	- Management & Culture [MC-6] · entropy fighting mechanism: 1954-vintage JP instrument co.; Lefever Apr-2024 succession + Feb-2026 unit-leader delegation vs Yoshida still Chair/NomComp; Seimitsu/OpenLight unshipped.
	- Management & Culture [MC-7] · product/functional org: Test System Business Group with V93000 / Memory Test / DH / ATS product-unit EO seats; 7,241 headcount past matrix ceiling; form matches environment.
- **Disconfirming check** (evidence-updated): the CLOSE price trigger (>¥10,000) is literally breached ~3x (¥28,550), but the thesis's price basis (¥6,400 / ¥4.8T mcap, May 2026) is irreconcilable with market data (~¥21T mcap, no split): all trigger arithmetic is unusable until a `/numbers 6857` rebase; on the trigger's intent (~55–60x fwd) the stock sits at ~45x, inside the thesis's stated band. Data corrections: China 20–25% of revenue (thesis 12–15%; tail 2x modeled), services ~10% (thesis ~22%). The single falsifier to watch is SK Hynix parallel-test disclosure compressing test time <9h (CLOSE leg 3, unfired); nearest test: Q1 FY26 print Jul 29 into the post-rout tape (Jul 2: -6.7% with Nikkei chip rout). Batch flag: the test duopoly is re-converging (TER at 70% AI mix); the monopoly-multiple premise deserves the hardest disconfirm in this batch. [MC-6]/[G-10] adversary on this backfill: a 72-year-old Japanese instrument company is the entropy reference class, and most corporate new-venture pursuit destroys value; Lefever succession + MP-1 + stock-heavy EPS pay are fighting mechanisms, not proof the firm is the outlier; Tokyo Seimitsu and OpenLight remain announcement-stage, so the new-mines conversion claim has not beaten the base rate.

## Related Research

- [[Research/2026-10-15 - 6857 - Stress Test]] — portfolio monthly stress (2026-10-15)
- [[Research/2026-11-15 - 6857 - Stress Test]] — portfolio monthly stress (2026-11-15): trigger legs mis-scaled against the 10,000 testers/yr target; HBM4 volume deferral unmodelled
- [[Research/2026-12-01 - Portfolio - Internal Contradictions - sleeve]] — 6857 flagged: services / HBM mechanism against the thesis's own refutation and mis-scaled triggers
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]: FY25 call corrections (management-stated ~66% SoC share; HBM4 test-time uncorroborated)
- [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]] — Samsung ahead of SK Hynix in 3Q26 HBM revenue (Bernstein): the less-locked HBM test customer gains weight
- [[Sectors/Semiconductor Test Equipment]]: parent sector note; central HBM test-time scaling thesis
- [[Theses/000660 - SK Hynix]]: HBM4 lead customer (Vera Rubin ~70% allocation)
- [[Theses/BESI - BE Semiconductor Industries]]: hybrid bonding peer; HBM5 D2W ecosystem
- [[Theses/FORM - FormFactor]]: single-sourced probe card supplier for V93000 HBM4 deployments
- [[Theses/AEHR - Aehr Test Systems]]: WLBI burn-in adjacent; Advantest has not entered this segment
- [[Theses/TSM - Taiwan Semiconductor]]: CoWoS-L value chain capture risk
- [[Research/2025-11-27 - HBM4 Breakthroughs and Yields]]: HBM4 market sizing through 2030
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: equipment vs materials moat framework
- [[Research/2026-01-17 - Semis - Gemini AI Compute HBM Canvas]]: DeepSeek MLA + HBM "Three-to-One" wafer penalty
- [[Macro & Technology/AI Compute Infrastructure]]: adjacent macro context (if exists)
- [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Advantest vs Ajinomoto on ROIC × valuation × growth; AI-purity premium vs conglomerate-discount asymmetry, shared HBM/AI-capex driver overlap (~75%), and SEMICAP comp-anchor vs Japanese-conglomerate multiple-compression risk asymmetry
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: Advantest named among E/O photonic-test positioners (emerging un-standardized TAM); adjacent optionality to the core HBM/SoC ATE thesis
- [[Research/2026-08-12 - 6857 000660 BESI - HBM 3D Assembly Test Yield - news]]: HBM3D/hybrid bonding test & DFT ownership blur
- [[Research/2026-07-27 - FORM Advantest CPO HVM Testing Bottleneck - deep-dive]]: CPO HVM test stages; Advantest positioning
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Layer 5 test-time adjacency; no HBM4 test-time print

- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: Nomura medium-term Buy on Advantest — rising ASIC/CPU tester demand alongside GPU; sentiment/mix colour only

- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Teradyne Magnum E2 HBM/AI-DRAM test launch (watch)
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]] — China DUVi ban push; no ATE content (BIS update-cycle colour)
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: wafer-level ATE named as standard flow; Cerebras' bottleneck is system-level test ATE does not solve
- [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]] — China memory ATE >80% imported; Advantest >50% global memory test (61% of $2.1B 2025, own est.); TBSTest DRAM CP+FT volume since 2024, ~15% China memory ATE 2026E; SEICHITECH DDR RDBI validated; no Chinese HBM FT adoption
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]] — CXMT CNY 10.8B phase-two in-house DRAM test + module-assembly plant (Feixi, 37-month build); ATE vendor undisclosed
- [[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]] — Teradyne Titan HP enhanced burn-in (6 Oct): kW-class per-device power, per-site junction-temperature control, async slots; SLT + reliability on one tool; Atlas program portability; no customer/wattage/revenue disclosed
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: SK hynix validates 8-high HBM stacks in groups of four layers, so a stack with one bad group sells as 4-high
- [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]] — Aehr Sonoma follow-on: reliability stress stays a per-device insertion outside the ATE final-test socket frame

- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]] — Damnang Micron Taiwan PI: HBM die-value / W2W pushes inspection & yield-management intensity up — soft positive test-intensity framing
- [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]

- [[Research/2026-10-12 - Macro - Shanaka Geopolitics Monthly Issue 01 - deep-dive]] — Shanaka Geopolitics Monthly #01 — Japan semi test geo/policy adjacency
- [[Research/2026-10-13 - 6857 - FormFactor Teradyne 300M Strategic HBM Test Collab - news]] — FORM–TER HBM/test collab + $300M TER equity into FORM; no named customer
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]] — Advantest named EPIC innovation partner (front-end ↔ back-end test convergence for 3D/heterogeneous integration); Teradyne/FormFactor not on roster
- [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]] — Advantest SiPh: V93000 + FormFactor/TEL TRITON cell in foundry volume; ~40→80→100+ fibers; racks sold out; no orders/revenue disclosed
- [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]] — Nvidia GTC Berlin DSX Pods: seven Vera Rubin NVL72 racks per factory-built container (~25 EFLOPS), partner-built from early 2027, arrival-to-tokens ~4–5 months→~1; Huang: ~$10B/quarter cost of delay on a $50B 1 GW campus [NextPlatform; ServeTheHome]
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]] — 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]] — Report, unconfirmed by TSMC: another 10–20% CoWoS price increase under consideration, tool discounts forgone, equipment lead times 6–8 months, Rubin test time up to ~7x Hopper; 2027 wafer increase 3–6% vs 5–10% unsettled
- [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]] — ZDNet Korea / TrendForce: Nvidia in talks since 3Q26 to move Rubin Ultra from 12-Hi HBM4E to an 8-Hi HBM4/HBM4E mix; Samsung and SK hynix target 8-Hi mass shipments 2Q27 under a separate Nvidia qualification
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]] — Advantest Q2 FY2026: record quarter; FY guide raised (OP ¥967B, 51.9% margin, net profit ¥741.5B ≈ ¥1,020/sh [est.]); CY26 SoC tester market at top of range (~$11.5B), memory held at midpoint of $2.5–3.0B; >5,000 SoC systems/yr capacity in place, 10,000 'well ahead' of plan [Investing.com summary + prepared remarks]
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]] — Teradyne Q3 2026: revenue $1.306B (+70% YoY), record Memory test, Robotics profitable ($96M); Q4 guide $1.25–1.35B, non-GAAP EPS midpoint $2.10 vs Q3 $2.29 → H2 ≈ H1 (~$2.61B) on a three-quarter plateau [IR press release]
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]] — AEHR Q1 FY27: $33.0M, GM 47.5%, bookings $46.7M, backlog $100.9M, FY27 $150M; new FOX-XP HVM evaluation at a Taiwan OSAT; Sonoma >12 systems/month, second hyperscaler processor qualified; SiPh silent [IR via StockTitan]
- [[Research/2026-11-05 - 6857 - Advantest AI Demand Higher FY2026 Outlook - news]] — Advantest FY2026 outlook raise on AI demand; ¥280B buyback; H1 record [ad-hoc-news]
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]] — BigGo flags Advantest’s raised FY2026 guide as first in line for revision if AI demand is double-counted
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]] — KCS 1–10 Nov: Korean chip exports $16.6B (+331.2% YoY) [1×]
- [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]] — SEDaily: Samsung HBM4E mass production H1 2027; Onyang 46T-won back-end fab from June 2028 [1×]
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]] — Semi Doped Daily 13 Nov: DOJ probes incl. an antitrust probe aimed at Nvidia itself [1×: Semafor]; ≥4 export bills (overseas GPU-rental ban, allied tool pressure) aimed at the NDAA; SemiAnalysis >1.5GW restricted Nvidia chips in China [1×]; Huang testimony expected before Thanksgiving; AMAT 2027 WFE >+30% vs bullwhip caveat; Cisco FQ1 $18.5B, hyperscaler AI target $9B; Nebius/Cerebras both blame land/power/construction; Advantest 10,000 testers/yr pulled to end-2027 [Nikkei; Digitimes]; Samsung in talks to buy Modine [1×: Bloomberg]; Marvell adds Lam CFO Bettinger to board
- [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]] — ETNews: SK hynix HBM4 back-end POs (bonding, dicing, inspection) pulled into Q1/H1 2027 at P&T6, >20k wpm; no test vendor or tester count named
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: SK hynix P&T6 HBM4 back-end expansion (20,000+ wafers/month); test vendors not named
- [[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]] — Rubin ramp slip to H1 2027 on HBM4 supply; more HBM test capacity vs later GPU final-test volume (net ambiguous)
- [[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]] — Nvidia supply-chain commitments: KYEC test capacity doubling 2026→2027 with US expansion; SPIL turnkey incl. testing
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]] — SemiAnalysis capex cut mostly price; wafer area −15%, HBM bits −12% by 2030
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]] — China Customs Jan–Jul 2026: Singapore-origin tool imports into Shanghai/Beijing/Anhui $3.456B (2x YoY), CVD $1.93B (~56%), TC/bonding only $6.39M; Anhui heat-treatment Singapore share 3.9%→58.5%; CXMT reportedly mass-producing HBM3E; the US-share fall 16%→4.3% mixes FY2022 with 7M 2026 and is a country-of-origin series [1× web: BigGo/SEDaily]
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]] — SEMIVISION policy essay: the 16nm curb moves control from chip specs to eligibility to use the manufacturing ecosystem (fab, packaging, HBM, cloud access); scarcity shifts to trusted, traceable, compliant capacity; freed TSMC capacity absorbed with a reallocation lag; framing on public reporting, no new data, Chinese revenue at stake not quantified.
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]] — SEMIVISION ficonTEC/HTSI: photonic probing integrates into existing ATE (V93000 socket intact); DLT-D1 can also use dedicated instrumentation
- [[Research/2026-11-26 - 6857 - Advantest Stocks Crash 12p94pct in Tokyo Despite Raised Profit Forecast - news]] — GuruFocus/CNBC 25 Nov: −12.94% to ¥23,745 alongside TEL −12.5%, no company news; FY guide (OP ¥967B) intact; ~23x guided FY26 NI [est.]; Bulk: Japanese semicap most exposed to a 2028 WFE decline
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]] — 456X 29 Nov brief: Samsung pitches 2nm for Graviton 6 / Axion 3 (~2028, partial); MS advanced-logic WFE growth 42%→57% (2027E) vs memory flat at 40%; DRAM front-end shipments +58% YTD vs logic +16%; SK hynix LTSAs >50% of 2027–28 with some floors and no caps `[1×: fund estimate]`; IREN 90% prepay / $20.3B backlog
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: Advantest HA1210 prober tests individual dies before chiplet stacking [2 sources: Advantest, RTTNews]

## Log
### 2026-12-24
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ¥18.61T→¥19.60T (+5.3%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ¥19.32T→¥18.61T (-3.7%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ¥20.11T→¥19.32T (-3.9%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥19.63T→¥17.14T (Δ-12.7). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥22.70T→¥19.63T (Δ-13.5). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥24.96T→¥22.70T (Δ-9.1). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥25.22T→¥24.96T (Δ-1.0). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261105-012801)]]
- [[Research/2026-11-05 - 6857 - Advantest AI Demand Higher FY2026 Outlook - news]]: Oct 28 H1 record + July→Nov FY raise (sales ¥1,714→1,863B / OI ¥846→967B / NI ¥660→741.5B) plus ¥49 interim div and ¥280B buyback — incremental AI-tester demand confirmation; Investor Day not in extract — conviction unchanged (medium).

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥24.93T→¥25.22T (Δ1.2). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥29.23T→¥24.93T (Δ-14.7). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261022-012552)]]

### 2026-10-15
- [[2026-10-15]] | Stress test: confirmed sev 3 — Risk #1 misses HBM4 volume deferral from backend slip; FORM–TER collab live. [[Research/2026-10-15 - 6857 - Stress Test]] / [[Research/2026-10-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥29.89T→¥29.23T (Δ-2.2). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥24.80T→¥29.89T (Δ20.5). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥23.2T→¥24.80T (Δ6.9). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥22.2T→¥23.2T (+4.5%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥23.6T→¥22.2T. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260917-005712).md]]
### 2026-09-02
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-215550)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-215034)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-213947)]]
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥26.7T (~$172B USD)→¥23.6T. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260902-213309)]]
### 2026-05-16
- Initial thesis created. Conviction: medium — HBM test-time step-function + V93000 monopoly + 3K→10K capacity trajectory offset by 40-57x forward P/E multiple risk. Filename uses TSE code 6857 per vault convention for Japanese-listed equities (consistent with 285A-Kioxia, 6981-Murata, 2802-Ajinomoto); user-supplied alias ADVT retained in tags for search continuity. Kill trigger: any Teradyne HBM5 hybrid-bonding qualification win at Samsung or SK Hynix by Q4 2027.

### 2026-05-17
- Addressed user callouts: 6857 — added §Business Model → "Tester ecosystem — probe cards, handlers, load boards" (four-component test-cell stack table, probe-card OPEX economics, FormFactor consumable-spend dynamic, Tokyo Seimitsu MoU strategic logic) and §Industry Context → "Test quality, yield, and operator know-how dynamics" (test-escape vs overkill bidirectional economics with ~$260M/yr HBM4 overkill loss math, equipment-age effects modest on leading-edge fleet, OSAT operator know-how as moat-compounding factor pushing realistic switching cycles to 18-30 months). Conviction unchanged — additions strengthen moat understanding without altering the central HBM test-time scaling thesis.

### 2026-05-22 (manual)
- Status change: portfolio-wide realignment — not in current Live Portfolio holdings; status active→monitoring.

### 2026-05-24
- Comparison [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Advantest wins decisively on consolidated ROIC (~25-28% vs Ajinomoto group ~10-12%) and headline growth purity (+26% revenue, zero food/amino dilution), but trades at ~80% multiple premium to Ajinomoto on EV/Revenue (5.8× vs 3.2×) and ~50% FCF-yield discount (2.1% vs 3.5-4%) for ~75% of the same AI-capex correlation — the spread is the AI-purity premium and the SEMICAP comp anchor. The Ajinomoto ABF segment standalone (>50% margin, +31% growth) actually rivals Advantest's consolidated ROIC, meaning the cross-comparison reveals less about competitive superiority and more about whether the investor is paying for purity or buying embedded discount. Conviction unchanged at MEDIUM — comparison reinforces the multiple-compression risk already flagged (#5) and the China entity-list tail (#7) but introduces no new disconfirming evidence on the HBM test-time monopoly framing.

### 2026-05-29
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]: share corrected to mgmt-stated ~66% overall (+10pp) / "majority" in AI accelerators (95%/80% were sell-side est.); "10K by 2028" → 10K systems/yr capacity, "more likely CY2029"; FY26 GM guided ~63%. HBM4 test-time pillar uncorroborated in FY25 calls — realized driver is SoC/AI accelerators — conviction unchanged (medium).

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis names Advantest among E/O photonic-test positioners (un-standardized emerging TAM) — net-new optionality adjacent to the core HBM/SoC test thesis, not yet sized. Conviction unchanged (medium).

### 2026-07-09
- Mental models pass: batch-2 evidence sweep populated ## Mental Models — HBM4 test-time pillar still uncorroborated (#18: realized driver is SoC/AI share 56→66%), services annuity refuted (~10% mix not 22%), TER Magnum 7H + Korean insurgents probing the gate; CLOSE price trigger breached 3x on a broken price basis — /numbers 6857 + trigger re-anchor required — conviction unchanged (medium); Q1 FY26 print Jul 29.

### 2026-07-12
- Numbers refresh: 1 metric updated, 1 material. Market Cap ¥4.8T→¥21.6T (confirms the ¥28,550 vs ¥6,400 price-basis break already flagged in Mental Models; USD parenthetical left unconverted, JPY/USD rate not confirmed). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260712-173508)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 0 metrics changed — Market Cap ¥21.6T essentially flat (+0.1%), rounds to the same displayed value. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20260712-183936)]]

### 2026-08-12
- [[Research/2026-08-12 - 6857 000660 BESI - HBM 3D Assembly Test Yield - news]]: HBM4/5 test complexity + hybrid bonding raises ATE content — conviction unchanged (medium).

### 2026-08-15
- Metrics synced: 24 figures across 5 sections. Price basis ¥6,400 / ¥21.6T / 5.8x EV-Rev → ¥36,870 / ¥26.7T / 16.3x; fwd P/E 40-57x→45.5x on ¥810 EPS. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Inert (Gate 2 fail; org conversion Weak); 45.5x already prices the pipeline. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-27
- Status change: monitoring → active — watchlist coverage-tier review; conviction unchanged (medium). Sector note annotation corrected in [[Sectors/Semiconductor Test Equipment]].

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Layer-5 adjacency (100-second / 4-stage CPO test stack); does not print HBM4 production test-time >14h or Teradyne HBM5 qual — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).

### 2026-09-12
- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: Nomura Buy + ASIC/CPU tester mix colour — no HBM4 test-time or backlog unit print — conviction unchanged (medium).

### 2026-10-02
- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Teradyne Magnum E2 launches for next-gen HBM/AI-DRAM test — product-roadmap watch vs Outstanding Q / CLOSE trigger; not a disclosed HBM5 qual win — conviction unchanged (medium).

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap — optical probe / packaging-test constraint beside SiPh foundry scarcity — soft ATE adjacency — conviction unchanged.
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang — path-agnostic optical/ATE test toll; CPO ramp multiplies full-wafer/double-sided probe intensity — conviction unchanged.

### 2026-10-05
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]]: no ATE content — export-control colour for the 2026-10 BIS update-cycle catalyst only — conviction unchanged (medium).

### 2026-10-06
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA names wafer-level ATE (Teradyne/Advantest) as standard flow, but the Cerebras bottleneck is system-level test of an assembled wafer that ATE does not solve — no incremental test-intensity read — conviction unchanged (medium).
- [[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]]: weakens, does not break, Risk #7 — domestic DRAM CP/FT substitution (TBSTest TM8000 in volume since 2024, 300+ systems, ~15% China memory ATE 2026E) is a second, gradual, non-BIS channel into the China sleeve (unsized); HBM final-test share not contradicted (no Chinese HBM FT adoption evidenced); Insight #1 mechanism supported but no per-stack hours, so HIGH leg 1 not touched and "HBM4 test-time UNCORROBORATED" stands; MM #2 periphery now has Chinese counterparties; LOW leg 3 (BIS) untouched — conviction unchanged (medium).

### 2026-10-07
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]: mixed for the China OQ (~12–15% exposure) / Risk #7 — a larger captive test floor at China's largest DRAM maker supports test-intensity volume, but CXMT is plausibly the unnamed TBSTest CP+FT user in the 10-06 note [inference], so commodity-memory test localises at Advantest's expense; HBM test untouched; LOW leg 3 (BIS) untouched — conviction unchanged (medium).
- [[Research/2026-10-07 - AEHR 6857 TER - Teradyne Titan HP Burn-In Into System Level Test - news]]: widens the AI-ASIC share OQ — Teradyne adds a reliability-stress insertion per AI device outside the ATE final-test socket where the ~80% share is measured, a per-device test-spend pool the thesis does not model; whether Advantest has an AI-logic SLT/burn-in answer is open (sources silent); MM #2 periphery read extended; no HIGH/LOW/CLOSE leg touched — conviction unchanged (medium).

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: low weight — layer-group partial-good binning implies more test insertions per HBM stack [VB read, low confidence]; no vendor named — conviction unchanged (medium).
- [[Research/2026-10-08 - AEHR - 6M Sonoma Follow-On Second Hyperscale AI Processor - news]]: low weight — same read as 10-07: burn-in is a per-device insertion outside V93000 final test; no registered trigger touched — conviction unchanged (medium).

### 2026-10-10
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]]: soft positive for HBM test-intensity framing — PI expects inspection/metrology to matter more as die value rises; no Advantest order content — conviction unchanged (medium).
- [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]: Counterpoint — 16-Hi remains prep-not-volume for Rubin (12-Hi stays primary); do not treat Rubin as near-term demand catalyst for broad 16-Hi/hybrid-bonding ATE ramp — conviction unchanged (medium).

### 2026-10-13
- [[Research/2026-10-12 - Macro - Shanaka Geopolitics Monthly Issue 01 - deep-dive]]: Shanaka Issue 01 — Hormuz/geo monthly; Japan semi-test equipment geo-risk adjacency only — conviction unchanged (medium).
- [[Research/2026-10-13 - 6857 - FormFactor Teradyne 300M Strategic HBM Test Collab - news]]: FORM–TER broad HBM/advanced-pkg/SiPh test collab + TER $300M FORM equity; no end-customer/SKU; FORM already largest V93000 HBM consumable — peer ecosystem deepen, not Advantest displacement print — conviction unchanged (medium).

### 2026-10-14
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]]: Advantest joins AMAT EPIC innovation tier (Lefever: joining front-end process data with back-end test for 3D/heterogeneous integration, yield and ramp); Teradyne/FormFactor absent from roster — option value on test intensity, mildly supportive of incumbency; no HBM4 test-time/V93000/Teradyne trigger touch — conviction unchanged (medium).

### 2026-10-16
- [[Research/2026-10-16 - 6857 - Advantest Readies Silicon Photonics Test for Volume Production - news]]: SiPh test moves from option to small shipping line (TRITON cell in foundry volume at five-foundry 300 mm SiPh base; racks sold out) but depends on FormFactor prober IP now partly Teradyne-aligned → Insight #5 challenged, new OQ added; no HBM/V93000-unit/BIS trigger touched; still unsized — conviction unchanged (medium).

### 2026-10-22
- [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]]: weak match — Nvidia supply-chain test capacity doubling cited with DSX/Rubin ramp [inference] — conviction unchanged.

### 2026-10-23
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: Nvidia expects total test capacity 2× CY26→CY27 (KYEC $1.1B US advance, HVM Apr 2027; Singapore Feb 2027) — cleanest third-party SoC-tester volume signal this cycle and relevant to the LOW '<700 units/yr V93000 guidance' leg (moves away) ahead of the 28 Oct print; but 5,000/yr Advantest plan (+67%) < 2×, so either test time per device rises or another vendor (TER/SLT) takes share — watch 28 Oct; HIGH legs (HBM4 test time, >900 CY27 bookings) untouched — conviction unchanged.

### 2026-10-24
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: weak match — test names caught in the 22 Oct macro sell-off; no structural input — conviction unchanged.

### 2026-10-28
- [[Research/2026-10-28 - NVDA 000660 AMAT LRCX KLAC - TSMC Weighs 20pct CoWoS Price Increase Equipment Lead Times Eight Months - news]]: Rubin final-test time up to ~7x Hopper (no vendor or units named) → colour for the test-intensity insight, not a trigger touch — conviction unchanged (medium).
- [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]]: weak match — more, shorter 8-Hi stacks per bit imply more HBM test inserts (analysis) — conviction unchanged.

### 2026-10-29
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]]: Record Q2; FY guide raised (OP ¥967B, 51.9%; net ¥741.5B ≈ ¥1,020/sh [est.] vs FMP ¥810 → ~34x, not ~45x, guided EPS; Risk #5 / 45.5x question overstated); upside from SoC (top of range ~$11.5B) while memory held at midpoint → #18 'right stock, wrong mechanism' confirmed a third quarter; >5,000 SoC systems/yr already in place (Insight #2 pulled forward ~5 months). ⚠️ Conviction Triggers unit basis looks mis-scaled (>900 V93000 bookings HIGH / <700 units/yr LOW vs >5,000/yr capacity) — re-anchor via /deepen Conviction Triggers; no trigger fired — conviction unchanged (medium).
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]]: Peer read: Teradyne record Memory test quarter is not a disclosed HBM final-test/HBM5 qualification → HIGH leg (no Teradyne HBM qual through Q4 2027) and CLOSE leg untouched; peer-demand confirmation, not share loss — conviction unchanged.

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: restates the 29 Oct guide raise (HBM + advanced-logic test); no trigger touched — conviction unchanged (medium).

### 2026-11-03
- [[Research/2026-11-02 - AEHR - Q1 FY2027 Record Revenue 33M Bookings 46p7M FY27 Guide 150M New FOX-XP Customer - earnings]]: weak match — Aehr's Q1 FY27 (Sonoma >12 systems/month; new FOX-XP HVM evaluation at a Taiwan OSAT) implies no Advantest WLBI entry; AEHR's incumbent-native-WLBI LOW leg not fired — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]: Raised FY2026 guide flagged as first in line for revision; no V93000 / services / BIS leg touched — conviction unchanged (medium).

### 2026-11-13
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]]: Memory output at record pace supports memory test-time demand (HBM/DRAM test intensity) — supportive, low signal, conviction unchanged (medium).
- [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]]: A new Samsung back-end fab plus HBM4E is incremental memory test demand in 2027–28 — supportive, conviction unchanged (medium).

### 2026-11-14
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]: 10,000 testers/yr target pulled forward a year to end-CY2027 [2 sources: Nikkei; Digitimes via Semi Doped], superseding 'end-CY2028, more likely CY2029' (Insight #2, Key Metrics, Bull Case updated, Tier A); unit-basis trigger legs still mis-scaled (29 Oct flag stands); bullwhip lag applies — supportive, conviction unchanged (medium).

- [[2026-11-15]] | Stress test: confirmed sev 3 (unchanged) — trigger legs mis-scaled vs the 10,000 testers/yr target; HBM4 volume-deferral still unmodelled. [[Research/2026-11-15 - 6857 - Stress Test]] / [[Research/2026-11-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.

### 2026-11-16
- [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]]: A new HBM4 back-end line at the V93000-single-sourced HBM customer implies more final-test cells in H1 2027 (inference; source says 'inspection', no ATE named), so the HBM4 test-time and >900-unit CY2027 legs are not touched — directional order-flow signal only, supportive, conviction unchanged (medium).

### 2026-11-17
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]]: SK hynix back-end tool orders are a weak positive; no test vendor named — unchanged.
- [[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]]: HBM4 output bottleneck argues for more test capacity, while a delayed Rubin ramp pushes GPU final-test volume right; read-through only — unchanged, conviction unchanged (medium).

### 2026-11-19
- [[Research/2026-11-19 - NVDA 000660 6857 - Nvidia Expands Commitments With Supply Chain Partners Kinsus Substrate 3.5x SPIL Packaging - news]]: KYEC test capacity doubling 2026→27 and SPIL turnkey test, Nvidia-funded — Catalyst — strengthened (tester demand), conviction unchanged (medium).
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]: AI capex cut lands on price rather than units; test volume least affected — Catalyst note — unchanged.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: ASE's NT$248.9B AI chip test plant (Kaohsiung, due 2028–2029) adds to test-capacity build-out evidence with no Advantest-specific data; no trigger leg touched — low signal, conviction unchanged (medium).
- [[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]]: test not covered; a real CXMT HBM3E ramp would need memory testers — context only — unchanged.
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]: WFE excludes test; logic and HBM ramps seen as robust — unchanged; conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]: test named as a leading indicator of AI supply constraints and a traceability requirement for test houses; no data and Advantest not named — low signal; conviction unchanged (medium).

### 2026-11-24
- [[Research/2026-11-24 - FORM 6857 AEHR TER - SEMIVISION ficonTEC HTSI Silicon Photonics Testing Lab to Fab - deep-dive]]: ATE-attached optical probers leave the tester socket with incumbents; the SiPh-cell question becomes three-way at the prober layer — Related Research only — strengthened (mild); conviction unchanged (medium).

### 2026-11-26
- [[Research/2026-11-26 - 6857 - Advantest Stocks Crash 12p94pct in Tokyo Despite Raised Profit Forecast - news]]: 25 Nov −12.94% to ¥23,745 on sector-wide AI-capex doubt with the FY26 guide intact → the 'de-rating, not a print miss' risk is realised (~23x guided NI [est.]) — Risks #5 (rewritten) — weakened (price/multiple, not operating); no Conviction Trigger touched (V93000 >900 HIGH, sub-700 cadence LOW and BIS legs untouched; excess-capacity tariff is not an export control); Key Metrics/Summary 45.5x basis flagged stale → /numbers 6857; conviction unchanged (medium).

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: KYEC (Nvidia GPU tester) files for a 2nd, larger Singapore site ~6 months after its first and cites strong AI test demand [1×: MoneyDJ]; ASE LEAP+test ~$8B 2027 — consistent with the 19 Nov test-capacity doubling — conviction unchanged (supports).

### 2026-11-30
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]]: 456X cites WinWay on test times doubling `[1×]` — supports the test-intensity insight; no new Advantest data — conviction unchanged (medium).

### 2026-12-02
- Numbers refresh: 1 metric updated (FMP), 0 material; 9 custom FY-basis rows skipped. Market Cap ¥17.14T→¥20.11T (+17.3%). Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 1 clusters updated across 8 locations in 5 sections (all via refreshed Key Metrics table). Largest: Stock Price / Market Cap / Forward P/E basis reconciled across 8 locations. Snapshot: [[_Archive/Snapshots/6857 - Advantest (pre-deepen-metrics-sync 2026-12-02-215119)]]
- Refreshed: body rebuilt on FY25 actuals (¥1,128.6B / EPS ¥515) and the 28 Oct FY26 guide (¥1,863B / OP ¥967B / EPS ¥1,027); realised driver is SoC test (66% share, >5,000 → 10,000 systems/yr by end-CY2027) while services (9.7%, not 22%) and the HBM4 test-time pillar (unreported; memory test 12% of sales) fail or stay unproven; Bull/Bear re-based (~¥41,000 / ~¥12,800 [est.]), Catalysts re-dated to 27 Jan 2027 and MTP4 — conviction unchanged (medium): right stock, wrong mechanism, cyclical risk now on a doubled capacity base.

### 2026-12-09
- Advantest October FY26 forecast: flagged the literal CLOSE-price breach and its conflicting valuation premise — conviction unchanged; see the revised case and catalyst assessment.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: HA1210 die-level prober supports chiplet test intensity — low signal, no trigger touched — conviction unchanged.
