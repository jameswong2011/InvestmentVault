---
snapshot_of: "[[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]"
snapshot_date: 2026-12-24
snapshot_trigger: sync
snapshot_batch: sync-2026-12-24-170154
snapshot_publish: true
publish: false
date: 2026-12-09
tags: [macro, semiconductors, memory, catalyst, sector/semiconductors]
status: active
sector: semiconductors
source: Synthesis — TrendForce/IDC/SemiAnalysis web data (July 2026) + vault sector notes and research
---

# DRAM Memory Cycle — Duration, Peak Timing and Second-Order Effects

## The Call (opinion, falsifiable)

On 9 December our working case is that the June equity high can stand even as conventional DRAM contract prices rise into 2027; the July probabilities below attached the equity and pricing peaks to the same three scenarios and we no longer use those weights to size the SK hynix position. The check is what customers actually pay and take: [TrendForce’s 1 December survey](https://www.trendforce.com/presscenter/news/20261201-13333.html) forecasts 10–15% sequential Q4 price growth for conventional DRAM and 15–20% including HBM, whereas the +5% / +5% for the first two quarters of 2027 in [[Daily Intel/2026-12-08 - Theme Tracker]] is a broker estimate relayed on X, not two settled contracts. A smaller positive increase can put earnings estimates at risk while the absolute price is still rising.

For the full SK hynix holding, and indirectly for Nebius as a buyer of computing capacity, cheaper server memory has opposite immediate effects if shipments hold; if prices instead fall because customers defer whole clusters, both positions lose demand. [TrendForce’s November scenarios](https://www.trendforce.com/presscenter/news/20261127-13327.html) identify the distinguishing order flow: US cloud buyers had largely absorbed supply freed by Chinese buyers. If US customers also defer shipments and vendor inventories rise, an earlier pricing peak becomes credible; if contracted volumes ship and server DRAM prices hold through a client correction, NAND spot weakness alone does not bring the DRAM peak forward. [Micron reports on 17 December](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/default.aspx); compare DRAM selling prices against bit shipments rather than treating a blended revenue beat as evidence for both.

July 2026 scenarios (historical forecasts, not current targets):

| Question | Base case (55%) | Partial structural reset (25%) | Peak already in (20%) |
|---|---|---|---|
| Commodity DRAM contract price peak | Q2–Q3 2027 | H2 2027, plateau not spike | Q4 2026 (demand destruction + CXMT bites early) |
| Memory equity peak | **Q4 2026 – Q1 2027**, ~2 quarters ahead of price peak | H2 2027 | **Mid-June 2026 highs were the top** |
| Peak level (SK Hynix / Micron) | ~$1.3–1.5T market caps each (+30–50% from July 2026), at 5–6x peak-forward EPS | $1.8–2.2T caps, multiple holds 10–12x | No new high; 40–60% drawdown from June highs by mid-2027 |
| Downcycle | Prices roll H2 2027, capitulation 2028–29 | Shallow correction, trough margins above prior peaks | Sharp 2027 downturn on hyperscaler capex digestion |

The blended view as written in July 2026: this cycle has **2–4 quarters of equity upside left, not 8**, and the remaining return is the melt-up phase: the worst risk/reward segment of any memory cycle. The scenario weights deliberately track the sector note's Evergreen Reset probabilities (60/25/15 there) but shift 5pts toward "peak already in" because three tells have fired since April: the QoQ contract-price second derivative peaked in Q1 2026 (+90–95% → +58–63% in Q2), the late-June equity correction (SK Hynix −23%, MU from 11x to 7x forward in two weeks) shows the marginal buyer is already fighting about the top, and **SK Hynix's $29B Nasdaq listing (priced at $149 per ADR on 10 July 2026) is a textbook cycle-top tell**: mega equity issuance clusters at peak enthusiasm (base rate: secondary listings/IPOs of cyclicals near cycle highs; Kioxia's Dec 2024 IPO marked the NAND trough; issuance direction follows insider information asymmetry).

**2026-12-03 status (hypothesis, not verdict).** The equity path has run well ahead of the price path in a way the table did not weight: SK Hynix is at ₩1.68M against the ₩2.987M June ATH (about −44%, a ₩910T market cap against ~$1.03T in mid-July; [[Theses/000660 - SK Hynix]]) while it printed a record Q3 on 28 October (₩83.3T operating profit at an 80% margin on ₩104.6T revenue) and TrendForce still carries positive DRAM contract increments through 1Q27 (+8% 4Q26, +5% 1Q27 on one web source, below the +20% it published on 20 October, so treat the level as unsettled). The listing tell resolved as the table suggested: the Seoul shares fell 15.4% on 13 July, the largest one-day drop in the stock's history, and the stock traded below the $149 ADR issue price by late July as CXMT's STAR listing added a second supply-side scare. The 'Peak already in' row's −40–60% drawdown has thus arrived in December 2026 rather than mid-2027, but with the price cycle intact, which is the base case's equity-leads-price mechanic running about three quarters early instead of two; the base row's $1.3–1.5T cap would need roughly a doubling from the ~$0.65–0.7T of today, so a Q4 2026 – Q1 2027 equity peak as a new high is no longer the operative path, and the staged-reduction recommendation below now applies to rebounds rather than to a melt-up that did not arrive. Weights (55/25/20) are left as written pending the Q4 contract prints and Micron's FQ1 report (17 December, subsequently confirmed); the live reading is 'June was the equity top, 2027 is the price top', and whether the equity leg now belongs in the 20% row, with the price leg staying in the base case, is the weight decision these datapoints do not settle on their own.

## Why the price cycle runs into 2027 but not beyond

**Demand.** DRAM deficit ~4.9%, HBM ~5.1% (mid-2026 estimates): widest since 2011 ([source](https://finance.biggo.com/news/Vta3FZ4B6tLPsnrZ5pOO)). 2026 supply bit growth only ~16% YoY vs 20–30% norms ([IDC via storageswiss](https://storageswiss.com/2026/05/06/memory-and-flash-prices-not-coming-down/)). HBM 2026 fully sold out, 2027 HBM contract prices negotiated "multiples higher" per [TrendForce](https://www.trendforce.com/presscenter/news/20260602-13074.html), which by mid-November put the 2027 average HBM price at +122% (KB Securities +100–150% on Samsung's book). The 3:1 HBM wafer penalty (see [[Sectors/DRAM & HBM Memory]]) means a given quantity of HBM bits uses roughly three times the wafer capacity of the same quantity of conventional bits on the assumed process; one physical wafer is still one wafer: the shortage is a reallocation, not a demand spike alone.

**Supply: the consensus blind spot.** Sell-side extrapolates "shortage through 2027+" from big-three capex caution ([TrendForce Nov 2025](https://www.trendforce.com/presscenter/news/20251113-12780.html)), but the supply response is larger and earlier than the narrative admits:

| Capacity event | Bits land | Note |
|---|---|---|
| SK Hynix M15X | Mid-2027 ramp → bits Q4 2027 | 1b DRAM, plus M14/M16 1c conversions scaling 10k→70k wpm in 2026 |
| Samsung P5 Pyeongtaek | 2028 | Part of the joint ~$870B decade plan ([DCD](https://www.datacenterdynamics.com/en/news/samsung-and-sk-hynix-to-scale-up-memory-production-capacity-in-2026-to-meet-ai-demand/)) |
| Micron ID1 (Boise) | 2027+ | MU exited consumer memory Dec 2025 to concentrate on DC |
| **CXMT** | Continuous | ~350 kwspm by end-2026 (≈ Micron's ~385k), 420–600 kwspm range by end-2027, ~17% of global wafer capacity; HBM capacity 5k→30k→55k wpm 2025→2027 ([SemiAnalysis](https://newsletter.semianalysis.com/p/chinas-cxmt-is-set-to-challenge-dram)); STAR listing in July 2026 (~$8.6B raised) now funds ¥80.5B of 2026 capex, and HBM3E samples go to domestic designers with limited production from late 2026 at 20–30% yield |

Per mental model #16, CXMT is a parallel market, but only for leading-edge/qualified product. In commodity DDR4/DDR5 and LPDDR, Chinese bits are fungible with Western bits at the margin (CXMT modules already shipping in Lenovo ThinkBooks, March 2026). CXMT doesn't need HBM qualification to end the commodity shortage; it needs wafers, and it is adding the equivalent of a fourth major by end-2027.

**Demand destruction is the underpriced accelerant.** Consumer is the balancing item: [IDC](https://www.idc.com/resource-center/blog/global-memory-shortage-crisis-market-analysis-and-the-potential-impact-on-the-smartphone-and-pc-markets-in-2026/) is cutting 2026–27 smartphone/PC forecasts as OEMs cut specs or raise prices. Memoryflation also feeds the AI-monetization gap (per [[AI Bubble Risk and Semiconductor Valuations]]: DDR5 +638% YoY raises AI-server BoM, mechanically widening the $650B threshold). The cycle's demand side is eating itself at both ends: consumer bits priced out now, AI capex ROI pressure building for 2027 budget season.

**Duration arithmetic.** Contract prices inflected Q3–Q4 2025. A Q2–Q3 2027 price peak = a 7–8 quarter upswing, at the long end of the historical 6–9 quarter range (2016–18 ran ~9). Extending the price peak into 2028 requires believing both that CXMT + M15X + conversions add nothing to commodity balance and that hyperscaler capex accelerates a third consecutive year. That is a compound bet, not a base case.

## The equity peak — mechanics of the top

Memory equities peak ahead of earnings in prior cycles, though the lead varies: MU topped May 2018 at 4–5x forward while earnings rose into Q4 2018, then fell 56%; the historical give-back is 40–60% within six months of the pricing peak ([UncoverAlpha](https://www.uncoveralpha.com/p/every-memory-cycle-ends-the-same), [Luminix](https://www.useluminix.com/reports/industry-analysis/dram-cycle-position-analysis-peak-timing-indicators)). That historical relationship underlay the July Q4 2026–Q1 2027 equity projection; the December working case above supersedes it.

The multiple math caps the upside more than bulls model. SK Hynix (+186% YTD) and MU (+141% YTD) both crossed $1T caps ([Yahoo](https://finance.yahoo.com/markets/stocks/article/sk-hynix-joins-micron-in-1-trillion-club-as-ai-memory-chip-rally-accelerates-024514610.html)) and traded at 6–7x forward after the June correction (July 2026 basis; SK Hynix was at ~7.8x trailing earnings on the 2 December refresh). From here, forward EPS rises maybe 40–60% into mid-2027 estimates while the peak multiple historically compresses toward 4–6x as the market smells the top: the two forces largely cancel. That is how +30–50% (not +150%) becomes the ceiling even in the base case. The market pays peak multiples at the trough and trough multiples at the peak; at 6–7x forward we are already in trough-multiple territory, meaning **consensus already treats these earnings as peak**: the remaining upside is earnings drift, not re-rating.

The 25% scenario is the one that breaks this template: if the [[Sectors/DRAM & HBM Memory]] Evergreen Reset diagnostic confirms (two consecutive quarters of flat/rising HBM ASP while a vendor's share falls ≥5pp; first testable window **Q3–Q4 2026**), contracted HBM has genuinely converted the leaders into semi-cyclicals, mid-cycle multiples re-anchor at 12–15x, and the equity peak moves out to H2 2027 at ~2x current caps. Per Industry mental model L1 this is the user's own live theory, which is exactly why it must be tested adversarially, not assumed: the same L1 logic (winner-take-most, SK Hynix 70% Rubin share) is contradicted by the vault's own Incumbent Erosion model (SKH HBM share 62%→45% by 2030) and by the unactioned 2026-05-22 stress-test flag on [[Theses/000660 - SK Hynix]]. The first Q3 2026 data lean toward the diagnostic without completing it: Counterpoint has SK Hynix's HBM revenue share down from 58% to 50% in Q2 against Samsung's 21% to 33%, Bernstein's export-data regression has Samsung ahead on Q3 HBM revenue (~$8.7B vs ~$7.6B, a broker model and not reported revenue) with SK Hynix's value-per-weight proxy flat since 3Q25, and Samsung put HBM4 at roughly 60% of its HBM sales on 29 October; all of it rests on tracker and broker estimates rather than vendor-reported ASPs and no Rubin-specific allocation has been disclosed, so the 25% row is neither confirmed nor retired and the kill-trigger status on [[Theses/000660 - SK Hynix]] is unchanged.

**This note sides with the 2026-05-24 rebalancing synthesis over the sector note's structural framing on position sizing, while agreeing with the sector note on cycle length.** The reconciliation the vault has been missing is that both can be right: the price cycle extends into 2027 (sector note correct) AND the equity risk/reward has already inverted (rebalancing correct), because equities lead. Staged reduction into Q4 2026 – Q1 2027 strength, cutting commodity-torque exposure first (SNDK at 65–67% guided GM is the textbook cyclical at peak) and HBM-qualified leader exposure last.
**2026-11-01 read (sync, hypothesis not verdict).** Three prints in one week fit this section's mechanics better than the "peak already in" scenario: SanDisk fell 13.5% on a beat-and-raise with a flat ~85% margin guide ([[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]); Kioxia sold off on a flat yen guide that was mostly FX and shipment timing while like-for-like ASP still rose ([[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]); and Intel put a number on demand destruction — industry PC units −12% in 2026 and −10% in 2027 ([[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]). Equities are selling the second derivative while fundamentals still rise, which is the base case's Q4 2026 – Q1 2027 equity-peak window. Against that, SK hynix management keeps dating the shortage "through the end of 2030", with LTAs covering >50% of 2027–28 output inside market-linked bands ([[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]) — evidence for the 25% partial-reset path, but a management claim that is itself typical of late-cycle language. Scenario weights left unchanged pending the Q4 contract prints; the decisive datapoint is whether client DRAM prices fall while server holds.

## Winners beyond the big three

| Name / group | Mechanism | Torque vs durability |
|---|---|---|
| **Nanya, Winbond, PSMC (Taiwan legacy DRAM)** | Big-three DDR4/DDR3 EOL abandonment → EOL parts on allocation, DDR2 contracts +55–60% in a quarter ([VideoCardz](https://videocardz.com/newz/ddr2-memory-is-still-sold-under-contracts-prices-expected-to-rise-55-to-60-this-quarter)) | Highest % torque in the complex; pure true cyclicals: trade, never own. Exit with the equity peak window |
| **Seagate, WDC (HDD)** | NAND price umbrella + nearline sold out through 2027; exabyte pricing power without memory capex risk | Semi-cyclical; cleaner risk/reward than NAND names at this stage |
| **Memory WFE: LRCX, TEL, AMAT, ASMI** | M15X + P5 + ID1 + CXMT tool orders = 2026–28 memory capex wave; DRAM etch/dep intensity rises with 4F2/vertical transitions | Per L2, floors rise each cycle, but orders peak before memory prices peak; [[Theses/LRCX - Lam Research]] and [[Theses/AMAT - Applied Materials]] are the right structure but wrong entry at cycle top |
| **HBM test/assembly chain: Advantest, Camtek/Onto, Besi/Hanmi/ASMPT** | Test intensity per HBM stack is multiples of commodity DRAM; HBM4E/HBM5 → hybrid bonding transition re-rates bonder vendors ([[Theses/BESI - BE Semiconductor Industries]]) | Most durable winner group: qualification-gated (#2), rides HBM units not DRAM price |
| **TSMC** | HBM4 base die migrates to foundry logic: the memory value chain now pays a per-stack toll to [[Theses/TSM - Taiwan Semiconductor]]; layer-monopoly fit under [[Lens - Value Layer Monopoly]] | Structural, cycle-agnostic; memory boom accretes to logic |
| **Materials: Ajinomoto ABF, Namics EMC, Simmtech, Soulbrain** | Substrate/underfill/precursor content per HBM stack; Namics MR-MUF exclusivity (expiry 2026–27 is the swing factor: see [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]) | [[Theses/2802 - Ajinomoto]] qualification-gate economics; least cyclical of the winners |
| **SRAM-first inference silicon (Cerebras, post-Groq NVDA)** | Memoryflation is a relative subsidy to architectures that dodge the HBM tax: every HBM price hike improves wafer-scale SRAM's comparative economics per token ([[Theses/CBRS - Cerebras Systems]]) | Second-order and partial (MemoryX still buys DDR5), but a genuine non-consensus lens on the CBRS thesis: the memory cycle is a tailwind to its cost position |
| **Chinese memory stack: CXMT ecosystem, NAURA** | Parallel market (#16): domestic HBM3 by end-2026 with domestic toolchain ([Tom's Hardware](https://www.tomshardware.com/pc-components/dram/chinese-semiconductor-industry-gears-up-for-domestic-hbm3-production-by-the-end-of-2026-cxmt-to-produce-chips-while-naura-maxwell-and-u-preseason-design-tools-for-assembly)) | Non-investable directly for this book but the decisive 2027 supply variable |

Already-played (do not chase): module/inventory holders (Kingston-type, Phison, distributors) made their cycle profit on the 2025 inventory revaluation; at this stage they hold expensive inventory into a future price peak: their next move is the write-down.

## Losers

| Group | Mechanism | Severity |
|---|---|---|
| **Low-end Android OEMs: Transsion, TCL, Realme, Honor, Xiaomi** | Memory is the largest BoM line in a sub-$200 phone; thin-margin models cannot absorb 60%+ LPDDR inflation → spec cuts reverse a decade of spec democratization ([IDC](https://www.idc.com/resource-center/blog/global-memory-shortage-crisis-market-analysis-and-the-potential-impact-on-the-smartphone-and-pc-markets-in-2026/)) | Existential for Transsion-tier margins through 2027 |
| **Consumer PC OEMs (Acer, Asus consumer lines)** | Same squeeze; Lenovo partially hedged via inventory + CXMT sourcing | Margin compression, unit cuts |
| **Industrial / auto Tier-1s on legacy DDR4** | Big-three EOL + allocation on parts designed into 10-year product cycles; no requalification path before 2027 | Underappreciated: shows up as 2026–27 margin misses outside tech |
| **GPU AIBs, consoles, smart TV / set-top** | GDDR7/LPDDR cost inflation into fixed retail price points | Moderate |
| **The AI capex complex itself (second-order)** | Memoryflation widens the $650B monetization gap ([[AI Bubble Risk and Semiconductor Valuations]]); HBM at "multiples higher" 2027 pricing raises accelerator BoM → either NVDA margin pressure or hyperscaler ROI pressure: someone absorbs it | The bear-amplifier: the memory cycle's peak pricing is itself a catalyst for the AI capex digestion that ends the memory cycle. Reflexive loop, not independent risk |
| **[[Theses/PSTG - Pure Storage]] and enterprise storage buyers** | NAND cost pass-through lag compresses gross margin for 2–3 quarters per repricing | Manageable, timing risk only |

## Monitoring dashboard (falsifiable, dated)

| Signal | Window | Reading |
|---|---|---|
| Samsung Rubin HBM4 allocation >35% | Q3–Q4 2026 earnings | Fires the 000660 kill trigger AND the Evergreen Reset diagnostic simultaneously. Q3 prints (28–29 Oct) gave Samsung HBM4 ~60% of HBM sales and SK Hynix a ₩83.3T OP, but no Rubin allocation split; not fired, Q4 prints are the next test |
| HBM ASP flat/rising while a vendor loses ≥5pp share, 2 consecutive quarters | Q3 2026 – Q1 2027 | Confirms partial reset → shift to 25% scenario, extend equity peak to H2 2027 |
| QoQ DRAM contract increments fall to single digits | Any quarter | Review on a realised single-digit increase for comparable contracts; TrendForce’s 1 December conventional Q4 forecast is +10–15%, and broker estimates of a smaller Q1 increase do not constitute an observed trigger. Check bit shipments and long-term agreement terms alongside prices |
| 2027 HBM LTA pricing confirmed "multiples higher" | H2 2026 negotiations | Extends earnings visibility; supports base case over peak-already-in. Largely confirmed in broker/TrendForce estimates (HBM average +122% 2027; KB +100–150%), still not a vendor-disclosed price; Google buying HBM direct and LTA price caps are the offsetting signals |
| Hyperscaler FY2027 capex guides | Jan–Feb 2027 | First deceleration = the cycle's demand-side kill switch |
| CXMT Shanghai Phase 1 ramp + HBM3 domestic qualification | End-2026 | Commodity balance turns 2 quarters after wafers start. HBM3E samples and limited production from late 2026 at 20–30% yield vs ~70% at SK Hynix: captive, behind-generation, not yet a Western-hyperscaler threat |
| SK Hynix Nasdaq listing completion and aftermarket | July–Aug 2026 (resolved) | Listed 10 July at $149 ($29.4B); −15.4% in Seoul on 13 July and below the issue price by late July: distribution, not absorption, so the top tell confirmed on the equity side |
| Client vs server contract-price spread; PC OEM memory-config cuts | 4Q26 – 1Q27 | Intel plans PC units −12% (2026) / −10% (2027); widening spread = consumer absorbing (base case), client prices falling = transmission (peak-already-in) |
| Kioxia Oct–Dec like-for-like NAND ASP + Jan–Mar shipment rebound | Feb 2027 print | Flat/down like-for-like = level peak, not just rate of change |
| Share reaction to beat-and-raise prints | Every print | SanDisk −13.5% on a beat (Oct 2026) = equity-peak mechanics live; strong absorption would argue the 25% partial-reset path |
| Korea Customs full-month October chip exports, working-day adjusted | mid-Nov 2026 | 1–20 Oct $27.5B (+222.5%, 44.7% share) is mostly price (Industry #7) and flattered by the Chuseok base [est.]; full month holding well above +150% on a working-day basis confirms the price leg, a sharp fade says base effect; 1–10 Nov (+331%) and 1–20 Nov (+294%, row below) and Jan–Oct at $396.8B (2.9x) show no fade ([[Research/2026-11-01 - 000660 DRAM NVDA - South Korea October Exports Hit Record on AI Chip Export Surge - news]]) |
| CXMT 4F² DDR5 RDIMM samples → first named server qualification | end-2026 → 2027 | ES validation filed 30 Oct ([[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]]); a named server qualification in 2027 pulls the 2028 commodity-supply wave into the cycle's tail |
| Samsung LTA price terms (floors vs market-linked bands) on 2027–2031 bookings | 2027 | Samsung reportedly ~fully booked through 2029, 10 LTAs signed + 10 negotiating, 2031 tenors sought ([[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]]) |
| Korea Customs 1–20 Nov chip exports; LTA cut requests; downstream memory-per-unit cuts | late Nov 2026 → 2027 | $38.5B (~4x y/y, 49.7% of exports); no LTA cut requests (Hankyung); 2027 sold out, >half of 2028 under LTA; OEMs reprice servers 25–45%, Tesla AI4.5 32→24GB — volume holds, spec bends ([[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]) |
- **2028 commodity roll-over vs shortage (added 2026-11-25):** Goldman — HBM $200B (2027) / $237B (2028) but conventional DRAM/NAND roll over in 2028, Korean PTs cut up to 43%; HPE — constraints through at least 2H28. Consistent with the Call's 'runs into 2027 but not beyond'; HPE's buyer view is the disconfirming datapoint to watch [1×: Goldman; 1×: HPE; via Semi Doped] ([[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]).
- **TrendForce 2027 cut + consumer demand destruction (added 2026-11-26):** TrendForce cut 2027 DRAM/NAND revenue after Chinese cloud order cuts; DRAM increases narrow and may flatten in 2H27, NAND prices fall in 2027; HP units −29%, Ambarella guide −35%, Xiaomi 2027 −25% [1×: Semi Doped]. Consistent with the base case (price peak Q2–Q3 2027, roll H2 2027) and the client-price transmission row; nudges weight toward the partial-reset/plateau path for DRAM and toward an earlier NAND turn. Dell's '2027 tighter than 2026' is the opposing buyer datapoint ([[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]).
- **Demand-side peak tell: Chinese cloud orders (added 2026-12-09):** Bernstein (Mark Li, chatter) puts the NAND peak within six months and DRAM within twelve, gradual decline from 2028, and downgraded Micron citing falling Chinese cloud orders as export controls close offshore compute routes. The DRAM timing sits close to the Q2–Q3 2027 base case, so it is a price-path confirm and an equity-timing warning; the driver is demand-side, a route to an earlier peak the scenario table does not weight alongside CXMT supply. Track Chinese hyperscaler order commentary and the ~mid-Feb 2027 offshore-compute licence deadline. [1×: Seoul Economic Daily, via [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]]
- **China supply-response tells (added 2026-12-09):** CXMT HBM3E yield (Morgan Stanley ~40% at the November start; 50–70% by Q2 2027 is a Chinese-media target) and YMTC wafer input (Omdia 666k a quarter by Q4 2027, ~48% above SK hynix plus Solidigm). A printed CXMT yield above 50% with named repeat customers, or YMTC enterprise-SSD qualification, would pull the supply response inside the 2027 price window; Morgan Stanley's China HBM3E shortage through 2027 and Counterpoint's ~20% 2027 NAND bit growth keep the base case intact for now ([[Research/2026-12-09 - 000660 - CXMT Begins HBM3E Mass Production at 40pct Initial Yield Morgan Stanley - news]]; [[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]]).

## Mental Models applied (hypotheses, not verdicts)

- **#3/#7 (capital cycle, phase diagnostic)**: units up + prices up = shortage phase confirmed; the second derivative of contract prices already peaked Q1 2026. Hypothesis: the phase clock is later than the narrative clock.
- **#9 (inventory propagation)**: spot led contract up in 2025; watch spot for the reverse signal: spot softening while contracts still rise = 1–2 quarters to price peak.
- **#17 (supply lags 18–30 months)**: cuts both ways: capacity ordered in the 2025 panic lands 2027–28, on schedule for the historical bust timing.
- **#18 (cycle vs structural decomposition)**: the structural component (HBM contracted, qualification-gated, winner-take-most) is real and owned by SK Hynix/leaders; the cyclical component (commodity DRAM, NAND, legacy) is behaving exactly like every prior cycle. The error to avoid is letting the structural HBM story extend holding periods on the cyclical commodity exposure: that is "AI demand is forever at the 2025 peak" wearing new clothes.
- **L1 (DRAM less cyclical going forward)**: the user's live theory; the Evergreen Reset test Q3–Q4 2026 is its first falsification window. This note deliberately does not assume it.
- **Base rates (Generalist)**: every one of ~8 DRAM upcycles since 1995 ended with a 40–60% equity drawdown; the reference class says the burden of proof is on "this time is contracted," and the June 2026 correction shows the market will not pay for the structural story until the diagnostic confirms.
- **Perez (frenzy phase)**: memory capex is now part of the AI installation-phase over-build; the capacity laid down in this frenzy becomes 2028's cheap substrate: the winners of that phase are memory consumers, not producers.

## Related

[[Sectors/DRAM & HBM Memory]] · [[Sectors/NAND Memory & Storage]] · [[Theses/000660 - SK Hynix]] · [[Theses/SNDK - SanDisk]] · [[Theses/285A - Kioxia]] · [[Theses/CBRS - Cerebras Systems]] · [[Theses/TSM - Taiwan Semiconductor]] · [[Theses/BESI - BE Semiconductor Industries]] · [[Theses/LRCX - Lam Research]] · [[Theses/AMAT - Applied Materials]] · [[Theses/2802 - Ajinomoto]] · [[Theses/NVDA - Nvidia]] · [[Theses/PSTG - Pure Storage]] · [[AI Bubble Risk and Semiconductor Valuations]] · [[CXL Memory Disaggregation Framework]] · [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]] · [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]

Coverage gap: no Micron thesis exists despite MU being load-bearing across every memory note; if the partial-reset scenario confirms, MU (0% Rubin allocation, pure commodity torque + US listing premium) is the highest-beta expression and needs its own note before it can be traded.

- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]: NAND-side contracted book $93.9B / 80% floor-GM; does not retire the DRAM cycle-top call (NAND floors untested; DRAM still the tighter 2026–27 constraint)
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: memory ~70% of rack; a Hot Chips day dedicated to cutting DRAM's price is the demand-side response the destock analog needs on the table

- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Samsung 70% memory LTAs through 2031; HBM spot ~5× contract — duration/structure vs 2026 glut

- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 — scarcity duration / no LOS supply catch-up
- [[Research/2026-10-05 - 000660 DRAM - SK Hynix MSFT Google LTA Deposits Presale Mode - news]]: SK Hynix LTA deposits 10–30% + DDR5 floors; three price lists (LTA → contract → spot) and three turn signals
- [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]]: Brodog — 6.1x FY27 = peak priced; FQ1 implied ASP decel; 2H28 Micron supply cluster → 2029 inversion
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]] — CXMT CNY 34.9B capex (93% tools), ~300–320k wspm now / ~420k 2027E, yield-gated; TrendForce gap widening into 2027
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]] — TrendForce Big Three calendar: major adds cluster 2H28–2029; Samsung P5 tools May–Jun 2027, ops 2028; Micron mid-2027 to 2H28 gap
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call: VG 4F² ~1–2 nodes; POC possibly "more important next year than 1d"; 3D DRAM ~2033 (unconfirmed); SK hynix weighing node steps vs etch/EUV cost
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] — TrendForce 4Q26 standard DRAM contract +10–15% QoQ (3Q +13–18%, 2Q +58–63%); Nanya +612% YoY price-led on flat volume; Winbond "2027 tighter than 2026"
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]] — Micron Taoyuan strike auth; Taichung mediation 22 Oct; supply-shock optionality under cycle tightness
- [[Research/2026-10-12 - NVDA 000660 DRAM AMAT LRCX - Meta Infra Chief Over 100bn Capex Nuclear 6.5GW - news]] — Meta $130–145B 2026 capex guide (paid-interview "well over $100bn"), Alphabet $195–205B, GW training campuses; Q2 FCF $784M vs $8.55B YoY + $24.91B LT debt issuance
- [[Research/2026-10-14 - DRAM 000660 - Nanya Q3 85.7pct GM ASP Plus 60pct LTA Pricing - earnings]] — Nanya 3Q26 85.7% GM; ASP +>60% QoQ is a lagged LTA re-strike (not the contract index); shipments flat until Fab 5A 4Q27; Fab 5A 35.9k→50k wspm
- [[Research/2026-10-16 - DRAM 000660 - Micron Taiwan Plant Sold Out for 2027 Workers Want 15pct of Profits - news]] — Micron AATT2 sold out for 2027; Taichung union 15%-of-OI ask; Singapore 2027 / Hiroshima 2028 back-end adds
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]] — SEMI global DRAM capacity +41% by 2030; Samsung/CXMT 4F²; Korean makers absorbed ~10% ASML parts hike
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — MS: memory at peak, cycle lengthens not collapses; LTAs ≈ COVID analog LTAs
- [[Research/2026-10-17 - 000660 DRAM AMAT LRCX KLAC - CXMT Q3 Guide 115-120B Yuan Capex 80.5B Korea Competition - news]] — CXMT self-funded ¥80.5B capex (+62%) off ~46% net margin
- [[Research/2026-10-17 - 000660 DRAM - SK Hynix Confirms 4F2 DRAM as Citi Dates CXMT Mass Output 2028 - news]] — industry 4F² density step ~2028 (Citi: CXMT ≥2028)
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-20 - 000660 DRAM NVDA - TrendForce DRAM Contract Plus 20pct QoQ 4Q26 Slower Gains LTA Caps - news]] — TrendForce: DRAM contract +20% QoQ 4Q26 after ~+80%/+40% in 2Q/3Q, slowing partly on LTA price caps; 8-Hi HBM 10–20% costlier per Gb than 12-Hi in 2027 [1×: TrendForce]
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]] — KB Securities: ~80% of Samsung 2027 memory output booked (100% HBM), HBM ASP +100–150% 2027, HBM4 to 80% of HBM revenue, 2027 OP ₩555T [EconoTimes/Korea Herald]
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]] — Micron CTO DeBoer: 4F² density edge 'a bit of a myth', 3D DRAM after 1-zeta; 2H27 roadmap 1-delta DRAM, 400+ layer G11 NAND, vertical HBM; supply tight ≥2 years [Stocktwits; vlsi.kr]
- [[Research/2026-10-21 - 000660 DRAM NVDA - Samsung Narrows SK Hynix HBM Lead as HBM4 Delays Cut Q3 Consensus - news]] — SK hynix Q3 OP consensus cut 5.6% in 3 months to ₩76.96T; Counterpoint HBM share 58%→50% vs Samsung 21%→33% Q1→Q2; UBS Samsung ahead on 2027 HBM bits 41% vs 39%; LS cuts 2027 HBM OPM ~80%→~60% [1×: CHOSUNBIZ]
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]] — Meta Q3 capex implies Q4 ~$49–59B [est.] → 2027 memory demand support
- [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]] — Bernstein export-data regression: 3Q26 HBM revenue Samsung ~$8.7B (+33% QoQ, 10% below its forecast) vs SK hynix ~$7.6B (+11%, in line); SKH value-per-weight proxy flat since 3Q25 vs ~3× Samsung, ~5× conventional DRAM; broker model, not reported revenue [Investing.com; BigGo]
- [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]] — Damnang (via ABMedia): Nvidia-spec NVHBM base die (reportedly TSMC 3nm) makes HBM vendors substitutable, so the premium is contestable even in shortage and cost gains pass through; AWS Annapurna already on NVHBM; analyst opinion, not a price print [ABMedia; X thread]
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]] — SK hynix: >50% 2027–28 under market-linked LTAs; shortage 'through end of 2030', balance after 2030; PC/mobile shipments to fall; Samsung KRW 84.4T capex
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] — Intel: PC units −12% 2026 / −10% 2027 on memory price — demand destruction quantified
- [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]] — Kioxia flat ¥ guide: rate-of-change peak, level unproven; price restraint; undisclosed LTA terms
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]] — SanDisk −13.5% on a beat with flat ~85% GM guide — equity-peak mechanics
- [[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]] — CXMT 4F² ES validation filed, samples end-2026; 2028 commodity-server supply step
- [[Research/2026-11-01 - 000660 DRAM NVDA - South Korea October Exports Hit Record on AI Chip Export Surge - news]] — Korea 1–20 Oct chip exports +222.5%: price-led national cross-check

## Related Research

- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]] — TSMC 3D DRAM at Nvidia request — long-dated supply-structure option
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]] — Micron Fab11E construction pause — 2028 incremental bits at risk
- [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]] — TrendForce: Samsung/SK hynix reportedly committing KRW 10–20T each to ASML EUV [1×, unconfirmed]; lead times doubled; ASML short in 2027 and 2028; memory 46% of ASML system sales
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]] — Wccftech/AMD slide: MEXT AI page-tiering to NVMe cuts DRAM per server 20–75% at ~80–99% of all-DRAM perf (vendor, illustrative); Phase 1 EPYC + NVMe only, AMD IT 145→2,000 servers
- [[Research/2026-11-12 - MU 000660 DRAM LRCX AMAT KLAC ASML - Damnang When Will Next Generation DRAM Make Economic Sense - deep-dive]] — Damnang expert call: expert refuses to treat 3–4 years of tightness as settled; supply in good bits not fab counts; HBM mix lowers bits per wafer; boom delays node transitions [1×: Damnang]
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]] — Temple 8: 'Kospi tops first' staged-bear template treats Korean memory leaders as the cracked canary
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]] — Altman: double-counted AI demand; bullwhip / phantom-order risk at peak
- [[Research/2026-11-15 - 000660 DRAM MU - Judge Denies Motion to Dismiss DRAM Price-Fixing Lawsuit Against Micron Samsung SK hynix - news]]
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: Samsung + SK hynix record KRW 88.16T 9M capex; Samsung–Apple 4–5-year DRAM LTA rumour; TrendForce 2027 server DRAM raise.
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]] — TrendForce: NAND contract turn to Q1'27 (flat to −5%), widening through 2027, while DRAM contracts stay +8% Q4'26 / +5% Q1'27
- [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]] — Apple +$33B manufacturing purchase obligations to lock memory supply; LTAs replace short contracts; Dec-quarter GM guide 45–46%
- [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]] — Google direct HBM buying; price caps in some LTAs; SemiAnalysis 2028 HBM −30%; Morgan Stanley capex +75% 2027 / +7% 2028
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]] — Samsung memory ~fully booked through 2029; customers seek supply deals to 2031 with prepayments; NAND Q1'27 decline restated
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: Korea 1–20 Nov exports $38.5B; LTAs hold; OEM repricing; Samsung Xi'an NAND conversion
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov: Goldman 2028 roll-over vs HPE 2H28 shortage
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]] — Semi Doped 25 Nov: TrendForce 2027 DRAM/NAND cut; consumer unit destruction; YMTC Xtacking licensing
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: USTR 301 spares memory (232) but names Korean subsidies; SK hynix 3D DRAM ~2031; Micron Taoyuan chatter
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-28 - 000660 MU NVDA - Damnang Is the Memory Industry Done - deep-dive]]: Damnang "Is the Memory Industry Done?" — 2028 as partial structural reset, not capitulation
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]] — Goldman 2028 conventional DRAM −19% / NAND −21% quantifies the 2028 roll-over against Micron Japan / HPE 2H28 tightness — supports the 'runs into 2027 but not beyond' call; capex stress cases are the falsifier
- [[Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news]] — Tesla AI4.5 32→24GB is a named OEM bit-content cut (weak, trimming unused content); Samsung refusing customer-funded capex is not late-cycle behaviour
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]] — floors without caps (if real) dampen a price turn for the LTA-covered half; logic overtakes memory as the marginal WFE dollar in 2027
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: Bernstein NAND peak within 6 months, DRAM within 12, decline from 2028, Micron downgraded; Gwangju four fabs first output June 2030 [1×, chatter]
- [[Research/2026-12-09 - 000660 - CXMT Begins HBM3E Mass Production at 40pct Initial Yield Morgan Stanley - news]] — M Today 8 Dec: Morgan Stanley (5 Dec) — CXMT HBM3E mass production from November at ~40% initial yield vs 20–30% expected [1×]; China 2027 HBM3E enough for only ~800k accelerators, shortage through 2027
- [[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]] — Korea Herald 8 Dec: Omdia — YMTC wafer input 345k → 666k/quarter by Q4 2027 vs SK hynix+Solidigm flat ~450k; Solidigm drops two Marcy NY fabs (~$45B); M17 output H1 2029; Counterpoint 'first major test' for NAND prices
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]] — Korea Herald 6 Dec: SK hynix Japan division-head post, US/Japan/Taiwan AI R&D hubs, TSMC logic base die from HBM4; Counterpoint HBM revenue share 50% in Q2 2026 vs 64% a year earlier
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]] — P Equity 'Industry Chatter' roundup (17 Dec; second-hand, unverified): UBS DRAM industry ASPs +6/+5/+3/+2% Q/Q C1Q–C4Q27, flat C1Q28E, negative C2Q28E; Goldman tour: DRAM tightening further in 2027; Edgewater: one US CSP halted December DRAM/SSD purchases over pricing

## Log
- 2026-07-09: Note created. Call: commodity price peak Q2–Q3 2027, equity peak Q4 2026–Q1 2027 at ~$1.3–1.5T caps (55%), with 20% weight that mid-June 2026 was the top. Reconciles sector-note bull framing with unactioned 2026-05-24 rebalancing rec: both right — equities lead prices by ~2 quarters.

### 2026-08-14
- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]: Chey $720B + ten LTAs + custom-HBM — scarcity can persist through 2027 *and* 2029 glut can be seeded by the same buildout.
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]: YMTC 14% NAND units / CXMT 7% DRAM — China as complementary bits this cycle, substitute at destock.
### 2026-08-15
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]: NAND NBM $93.9B / 80% floor-GM is a contracted-book claim on the *other* memory cycle — does not move the DRAM equity-peak call; floors untested and DRAM remains the tighter 2026–27 constraint.

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-27
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: shortage confirmed (memory already ~70% of a rack) and simultaneously the response function is in the room — does not move the Q2–Q3 2027 commodity-price-peak call, does keep the destock analog live.
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]]: Mehrotra expects 2027 tighter than 2026; industry DRAM/NAND tight beyond 2027 — extends the peak window vs an early-2027 fade.
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: TrendForce memory share of CSP capex 47% (2026) → 68% (2027); HBM4 modelled 0% QoQ through 4Q26F.

### 2026-09-01
- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: 70% Samsung memory capacity locked as far as 2031 with a 5× spot/LTA gap is a duration print against a 2026 dump; does not retire a 2026 contracted-ASP decline. S5 conversion is considering, not a 2026 bit add.

### 2026-09-30
- [[Research/2026-09-30 - 000660 DRAM - Samsung HBM 30pct Wafer Capacity 2027 - news]]: AllWeather/TrendForce — Samsung EVP: HBM ~30% of DRAM wafer capacity next year; commodity DRAM supply may tighten further — structural wafer-share regime colour for HBM/legacy split — conviction unchanged (medium).

### 2026-10-01
- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 — Mehrotra no LOS to supply catching demand; Q1 FY27 GM floor ~86% — duration colour vs equity-peak call; does not retire peak-timing framework — conviction unchanged on macro frame.

### 2026-10-02
- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Samsung HBM ≈30% industry DRAM capacity by 2027 + CXMT $5.2B domestic-tool path — structural mix / self-sufficiency colour; does not retire equity-peak framework — conviction unchanged on macro frame.

### 2026-10-03
- [[Research/2026-10-03 - 000660 DRAM - Samsung HBM4 3x Bit Price Ask - news]]: Samsung 2027 HBM4 ~$4/Gb ask (~3× HBM3E) — named reservation-price print into Oct annual round — cycle ASP duration colour.
- [[Research/2026-10-03 - 000660 - Samsung HBM4E Interposer Heat Cooling - news]]: Samsung HBM4E thermal/packaging push as interposers scale — packaging CapEx adjacency to memory cycle, not commodity ASP.
- [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]]: Micron Taiwan Fab11E/Houli/Miaoli dated capacity map — geography of incremental bits/packs into 2027–28 tightness window.

### 2026-10-04
- [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]: Micron NVHBM/HBM4E foundry base-die path (TSMC) + ASP-premium customization colour — custom-HBM margin layer vs commodity cycle; does not retire peak-timing framework — conviction unchanged on macro frame.

### 2026-10-05
- [[Research/2026-10-05 - 000660 DRAM - SK Hynix MSFT Google LTA Deposits Presale Mode - news]]: deposits/floors raise the trough on the contracted slice but not the peak; SMZDM turn signals (LTA behaviour flips, new-capacity hard evidence, enterprise eSSD/server DRAM roll first) map onto the dashboard — supports duration, mgmt KEPCO refusal = suppliers hedging permanence.
- [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]]: dashboard row "QoQ DRAM contract increments fall to single digits" APPROACHING, not fired — FQ1 guide implies blended realized ASP single/low-double-digit QoQ (author inference, not a contract print; test = Dec FQ1 print + FQ2 guide); 6.1x FY27 supports "equity peak at 5–6x peak-forward"; timing challenge: author puts inversion 2029 (Micron 2H28 cluster) vs base-case H2 2027 roll.

### 2026-10-07
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]: the 2028+ China supply response is already funded (IPO over-raise), tooled (CNY 22.4B) and partly localised — supports tightness through 2027 and sharpens the 2028–29 inversion leg; CXMT is a more plausible supply-side driver of an H2 2027 roll than Big Three greenfield.
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]]: challenges the §The Call H2 2027 roll on supply — beyond a few mid-2027 starts, Big Three adds cluster 2H28–2029 and Micron has a mid-2027 to 2H28 gap, so the base case leans on CXMT and demand destruction; flag §Monitoring dashboard: a 2027 price roll with no matching Big Three wafer adds = demand signal, not supply.

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: structural, not cycle — bit growth beyond 1d looks set to come from structure (POC, VG, 3D) rather than shrink, and SK hynix is weighing node steps against tool cost; nothing on 2026–27 pricing, so §The Call is untouched; second-order: 2028+ DRAM WFE mixes toward bonding/clean/metrology.
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]]: §Monitoring dashboard row "QoQ DRAM contract increments fall to single digits" APPROACHING, not fired — the 4Q26 low end (+10%) is one point above the threshold and the step has narrowed every quarter; test = TrendForce 1Q27 guide (~late Dec); §The Call (contract peak Q2–Q3 2027, equity peak Q4 2026–Q1 2027) supported on timing; Winbond "2027 tighter" is duration, not acceleration; Nanya/Winbond torque peaking in YoY terms (§Winners: trade, never own).
### 2026-10-09
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]]: Micron Taoyuan (~majority of MU 2025 DRAM) strike authorization + Taichung mediation 22 Oct = unpriced supply-shock option into a market management says tightens further in 27–28 vs 26; base case Samsung-style settle — monitor whether authorization converts to idle wafers.

### 2026-10-11
- [[Research/2026-10-11 - 000660 DRAM NVDA - Samsung 2027 Memory LTAs 75-80pct HBM Incl - news]]: Samsung ~75–80% 2027 memory LTAs (HBM incl.) + SKH/Micron locking race = contracted-markets / demand-floor colour under the cycle peak call; pricing and HBM-vs-NAND mix inside the cover undisclosed — challenges volume-clearing half of oversupply paths, not ASP arithmetic alone.

### 2026-10-12
- [[Research/2026-10-12 - NVDA 000660 DRAM AMAT LRCX - Meta Infra Chief Over 100bn Capex Nuclear 6.5GW - news]]: demand-side support for the price-cycle-into-2027 call (GW co-located training campuses keep HBM/DRAM intensity high), but Meta Q2 FCF $784M and +$24.91B debt are the funding-strain variable the equity-peak section should watch; no 2027 capex outlook ("highly dynamic") — no conviction/status change.

### 2026-10-14
- [[Research/2026-10-14 - DRAM 000660 - Nanya Q3 85.7pct GM ASP Plus 60pct LTA Pricing - earnings]]: dashboard row "QoQ DRAM contract increments fall to single digits" NOT fired — Nanya's ASP +>60% is a one-time July LTA re-strike, not the contract index, and does not reverse the logged narrowing (+58–63% → +13–18% → +10–15%); do not cite it as second-derivative re-acceleration. New dated supply marker: Nanya Fab 5A tool move-in 1Q27 → first wafers 4Q27 (30k wspm end-2028), stacking on CXMT into the 2028 window. Base case (contract price peak 2Q–3Q 2027) unchanged.

### 2026-10-16
- [[Research/2026-10-16 - DRAM 000660 - Micron Taiwan Plant Sold Out for 2027 Workers Want 15pct of Profits - news]]: Micron AATT2 (Taichung HBM A&T) sold out for 2027 on opening day, Micron "most" 2027 HBM booked, Singapore HBM packaging 2027 / Hiroshima 1γ 2028 → incremental #3-vendor back-end supply is pre-committed, supporting the price-cycle-into-2027 call; dashboard row "2027 HBM LTA pricing 'multiples higher'" not fired (no price). Taichung strike tail (mediation 22 Oct) is a supply-shock upside under tightness.

### 2026-10-17
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: SEMI projects +41% global DRAM capacity by 2030 [1×: The Elec via Semi Doped] and Samsung/CXMT 4F² (CXMT mass production post-2027) — a dated supply response consistent with 'price cycle into 2027 but not beyond'; no dashboard row fired (no contract-price print). Base case (contract price peak 2Q–3Q 2027) unchanged.

### 2026-10-18
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: MS 'good news is bad news' regime (YoY peaked, inventory weeks up, DDR5/SSD softening) and LTA-renegotiation precedent support 'price cycle into 2027, equity peak earlier'; 2027 DRAM capex Samsung +67%/MU +55%/CXMT +60%/SKH +40% is the dated supply response.
- [[Research/2026-10-17 - 000660 DRAM AMAT LRCX KLAC - CXMT Q3 Guide 115-120B Yuan Capex 80.5B Korea Competition - news]]: CXMT Q3 ~46% net margin covers ~two-thirds of 2026 capex — supply response is reflexive to shortage duration.
- [[Research/2026-10-17 - 000660 DRAM - SK Hynix Confirms 4F2 DRAM as Citi Dates CXMT Mass Output 2028 - news]]: 4F² across SK hynix/Samsung (~2028) and CXMT (≥2028 per Citi) stacks a density step on the 2028 supply wave.

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: module silicon (PMIC/RCD) now caps DRAM output — supports price duration; CXMT 4F² DDR5 'year-end' vs Citi 2028 adds to the 2028 supply-wave debate.
- [[Research/2026-10-20 - 000660 DRAM NVDA - TrendForce DRAM Contract Plus 20pct QoQ 4Q26 Slower Gains LTA Caps - news]]: contract gains slowing (+80%→+40%→+20%) partly on LTA caps, not supply.
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]]: Samsung 2027 ~80% booked pushes the bear case toward 2028.

### 2026-10-22
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]: Micron: supply tight ≥2 years, 4F² edge overstated.
- [[Research/2026-10-21 - 000660 DRAM NVDA - Samsung Narrows SK Hynix HBM Lead as HBM4 Delays Cut Q3 Consensus - news]]: HBM share shifting to Samsung; LS 2027 HBM margin cut.

### 2026-10-23
- [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]: Bernstein: SKH HBM pricing proxy flat since 3Q25 vs ~5× conventional DRAM — reset ahead.
- [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]]: NVHBM shifts HBM price-setting toward Nvidia over HBM4E/HBM5 cycles.

### 2026-10-24
- [[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]]: Huang: no memory glut through 2029 (duration) vs CXMT 500–600k wpm by 2028 (capacity-led end) — long cycle financing its own supply response.

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: CASPA: HBM 3–4× wafers per bit vs DDR5; new cleanrooms 2027, more 2028–29; single-digit memory P/Es price a post-2028 supply release (duration support, timing caveat).

### 2026-11-01
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] / [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]] / [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]: dashboard +3 rows and dated equity-peak read — second-derivative selling while fundamentals rise fits the base-case Q4 26–Q1 27 equity peak; weights unchanged.
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]: management dates the shortage to 2030 with market-linked LTAs (>50% 2027–28) — partial-reset evidence, held as a late-cycle management claim to test.

### 2026-11-02
- [[Research/2026-11-01 - 000660 DRAM NVDA - South Korea October Exports Hit Record on AI Chip Export Surge - news]] / [[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]]: dashboard rows added — full-month Korea exports (price vs base effect) and CXMT 4F² server qualification (2028 supply wave timing); the call is unchanged.

### 2026-11-07
- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]]: Nvidia asking TSMC for 3D DRAM — potential fourth advanced-DRAM source; plans only.
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]]: Micron Fab11E construction pause — construction not production; prolonged slip tightens 2028 incremental supply.

### 2026-11-11
- [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]]: Challenges §Supply 'larger and earlier than the narrative admits' — ASML's stated 2027 and 2028 shortfall adds a lithography gate on top of the fab-shell calendar, so a Big Three leading-edge flood before 2028 is less likely; flagged for reconciliation, call not rewritten.
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]]: Demand-side substitution at peak price (AMD MEXT, vendor-claimed −20–75% DRAM per server) is a new falsifier input for the 2027 price roll — watch for a named hyperscaler in production.

### 2026-11-12
- [[Research/2026-11-12 - MU 000660 DRAM LRCX AMAT KLAC ASML - Damnang When Will Next Generation DRAM Make Economic Sense - deep-dive]]: Consistent with Industry-Semis #18 (cycle vs structural decomposition); adds good-bits-not-fabs test and the node-delay catch-up mechanism; does not endorse 2028–29 oversupply.
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]]: Weak match: index-sequencing argument vs this note's supply/pricing-based peak dating; flag only.
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]: Demand-side bullwhip signal (double ordering at peak) from the largest buyer; consistent with the call that the price cycle runs into 2027 but not beyond; no supply or price print changes.

### 2026-11-16
- [[Research/2026-11-15 - 000660 DRAM MU - Judge Denies Motion to Dismiss DRAM Price-Fixing Lawsuit Against Micron Samsung SK hynix - news]]: §1 class action survives dismissal; plus factors target the supply restraint behind the 2027 price call. Falsifier to watch: litigation-driven capacity or conventional-LTA announcements pulling the supply response forward; base rate (2002–07 pleas) says discipline bends, not breaks.

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: Monitoring-dashboard read: capex record plus customer LTAs with minimum volumes is late-cycle behaviour; server DRAM demand still being raised. Consistent with the call (price cycle into 2027, not beyond); no change.

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: Monitoring-dashboard read: TrendForce no DRAM decline in any 2027 quarter, increases slowing to 0–5% by late 2027, HBM avg +122%, 2028 the named supply-add year; Nvidia $390B commitments = buyers agree. Consistent with the call (price cycle into 2027, not beyond); NAND turns first (Q2 2027).

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: Monitoring-dashboard read: Micron says 75% of 2027 is sold, 2028 under negotiation, 2027–28 tighter than 2026, under $32B take-or-pay agreements with pricing bands. Consistent with the call (price cycle into 2027). The second-order effect is that bands cap the upside of the peak and shift the downside to buyer credit; stacked 3D DRAM (2028–29) and DDR6 are 2028+ items.

### 2026-11-21
- [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]], [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]], [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]]: consistent with the call that the price cycle runs into 2027 but not beyond — NAND turns first (Q1'27), DRAM still rising; Apple's LTAs extend duration; LTA price caps, SemiAnalysis's 2028 HBM cut and MS's +7% 2028 capex are early 'not beyond' markers. Tier B — Related Research + Log. Eligible via Step 5.-1 (i): research-driven changed thesis SNDK wikilinks this note.

### 2026-11-22
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]]: supports 'price cycle runs into 2027' with volume booked further out; adds a dashboard row on Samsung LTA price terms (booked volume ≠ protected price). The Call unchanged.

### 2026-11-24
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]: supports 'price cycle runs into 2027'; first evidence of demand elasticity in spec rather than volume — Monitoring dashboard row + Related Research.

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: Monitoring dashboard — Goldman supports the 2027-peak call; HPE is the opposing buyer datapoint.

### 2026-11-26
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]: Monitoring dashboard — supports the 2027-peak call; first forecaster cut to 2027 plus visible consumer unit losses; Dell is the opposing datapoint.

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: Monitoring dashboard — policy leverage toward US memory capex is a supply-side duration input (more non-Korean DRAM capacity later in the decade); no change to the 2027-peak call.

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Peak timing — TrendForce dates contract declines from 1Q28 (bear 4Q27), demand-led (China CSP server cuts, device price ceilings); BofA 50–60% 2028 margin floor (chatter) is the counter.

### 2026-11-29
- [[Research/2026-11-28 - 000660 MU NVDA - Damnang Is the Memory Industry Done - deep-dive]]: Downcycle row challenged: Damnang agrees prices roll 2H27 but rejects 2028–29 capitulation — fits the "Partial structural reset (25%)" row (bear brokers' own 60% GM at $4/GB, ₩34.6T SKH OP > 2024). Single-source field claims (60–70% fill, 50–70% LTA volume). Flag: TrendForce +0–5%/qtr 2027 would trip the "single-digit QoQ → staged exit" rule — decide whether band-structured LTAs change that rule; Call not edited.

### 2026-11-30
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]]: Goldman 2028 conventional DRAM −19% / NAND −21% quantifies the 2028 roll-over against Micron Japan / HPE 2H28 tightness — supports the 'runs into 2027 but not beyond' call; capex stress cases are the falsifier.
- [[Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news]]: Tesla AI4.5 32→24GB is a named OEM bit-content cut (weak, trimming unused content); Samsung refusing customer-funded capex is not late-cycle behaviour.
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]]: floors without caps (if real) dampen a price turn for the LTA-covered half; logic overtakes memory as the marginal WFE dollar in 2027.

### 2026-12-03
- Refreshed: SK Hynix is −44% from the June ATH (₩1.68M vs ₩2.987M) with a record Q3 and positive 1Q27 contract forecasts, so the equity-peak call ran ~3 quarters early; Nasdaq-listing tell resolved, dashboard rows updated, CXMT STAR listing added — price-cycle call unchanged, equity-top timing strengthened toward the 20% row (weights not changed).

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: Related Research + Log. Macro framework unchanged. SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Related Research + Log. Macro framework unchanged. DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Related Research + Log. Macro framework unchanged. Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Related Research + Log. Macro framework unchanged. Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Related Research + Log. Macro framework unchanged. GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Related Research + Log. Macro framework unchanged. three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead

### 2026-12-09
- TrendForce pricing surveys and Micron calendar: retired July joint equity/price probabilities for sizing — H1 2027 pricing remains a forecast; track actual server orders and realised prices.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: added Chinese cloud orders as a demand-side peak tell on the monitoring dashboard; Bernstein timing near the base case — framework unchanged.
- [[Research/2026-12-09 - 000660 - CXMT Begins HBM3E Mass Production at 40pct Initial Yield Morgan Stanley - news]]: CXMT HBM3E ~40% initial yield added to the monitoring dashboard as a China supply-response tell — framework unchanged (parallel-market substitution in 2027).
- [[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]]: YMTC sets the 2027 marginal NAND bit — the NAND price leg faces its first test earlier than DRAM's; dashboard bullet shared with CXMT — framework unchanged.
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]]: custom HBM (TSMC base die) shifts competition to the design layer; SK hynix HBM revenue share 50% vs 64% — no change to cycle timing.

### 2026-12-24
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]]: Related Research + Log. Macro framework unchanged. Unverified second-hand price paths: UBS (via P Equity) keeps DRAM ASPs rising through 2027 and turns negative Q/Q in C2Q28E, consistent with the working case of prices rising into 2027; the Edgewater CSP purchase-halt chatter is the kind of US-buyer deferral the note treats as the distinguishing order flow, but it is unconfirmed.
