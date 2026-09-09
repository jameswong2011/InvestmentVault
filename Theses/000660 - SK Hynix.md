---
publish: true
date: 2026-04-23
tags: [thesis, semiconductors, DRAM, HBM, memory, 000660]
status: active
conviction: medium
sector: DRAM & HBM Memory
ticker: 000660.KS
source: vault synthesis + Q1 2026 earnings (SK Hynix filings, 2026-04-23) + sell-side consensus (Mirae, Samsung Securities, IBK, UBS, BofA, Goldman)
key_metrics_last_refreshed: 2026-09-02
---

# SK Hynix — 000660.KS

## Summary

The monopoly narrative is ending, and the market has not re-priced the thesis. SK Hynix printed Q2 2026 revenue of ₩79.3T (~$55B) at a 76% operating margin (reported 2026-07-29), the second consecutive all-time memory-industry record, which nonetheless missed consensus (₩60.5T operating profit vs ₩64T expected) on HBM4 shipments landing below plan, on the back of a 57% HBM market share and a $30B 2026 HBM revenue book. Market cap re-rated to ~$1.03T by mid-July (from $587.6B in April), driven by the HBM-cycle repricing and a $26.5B Nasdaq ADR listing (2026-07-10), and has since retraced to ~$827B (₩1,167.7T): the stock is down 45% from its June ATH (₩2,987,000 → ₩1,645,000 at the 2026-08-14 close), and the latest leg down now has the catalyst the June-July decline lacked: a record quarter that missed AI-charged expectations, with shares -9% on the print. The non-consensus read: Samsung HBM4 passed Nvidia qualification with "best scores" for Vera Rubin, Micron ramped to ~25% HBM share, and Gemini's consensus-skeptic model projects SK Hynix share tracking 62% → 57% → 52% → 48% → 45% (2024 → 2030), an "Incumbent Erosion" path that the sell-side's price targets (~KRW 3.16M avg across 39 analysts, still more than double April's KRW 1.43M and ~92% above the current price) do not reflect; the trailing P/E has meanwhile collapsed from ~20x to ~7.2x, driven by record H1 earnings plus a large one-off non-operating gain rolling into the TTM base while the price fell, not by the market pricing erosion, so the target-vs-price gap is the widest since thesis creation and the erosion-risk-vs-consensus gap keeps widening. The thesis is medium-conviction long because the HBM4 Rubin cycle (H2 2026 through 2028) anchors a 2026 operating-profit base whose low end is already booked (H1 actuals of ₩98T (~$70B) match the floor of April's $70-120B full-year consensus with the HBM4 ramp still H2-weighted) and that compounds even while share erodes from 62% toward 45%, and because two asymmetric call options, the SanDisk-partnered HBF (High-Bandwidth Flash) standardization at OCP and the Solidigm 51% QLC market-share position inside a bifurcating AI-storage market, are unpriced in the current valuation. Thesis kill trigger is specific: Samsung HBM4 capturing >35% of Rubin SKU allocation in the first two shipping quarters would validate the 45% terminal-share path ahead of schedule and make current multiples indefensible.

## Key Non-consensus Insights

**1. Share erosion from 62% → 45% by 2030 is priced as a cyclical dip, not the structural regression it is.** Sell-side 12-month targets averaging ~KRW 3.16M (39 analysts, Aug 2026; up from KRW 1.43M in April) extrapolate the current 57% HBM share forward on the thesis that MR-MUF packaging, 1c DRAM yields (~80%, nearing 90%), and Nvidia cycle familiarity constitute a durable moat. Gemini's HBM4 Market Canvas projects the opposite: Samsung's "U-Shape Recovery" (24% → 33% by 2030) and Micron's "Steady Climb" (15% → 21% by 2030) erode SK Hynix from 58% to 45% within five years. The consensus error is treating Samsung's HBM3E qualification miss (2024) as permanent rather than self-correcting: Samsung passed Nvidia's HBM4 qualification with "best scores" for Vera Rubin-specific SKUs in Q1 2026. Once Samsung's 1c DRAM yield crosses 70% (50% pilot in April; by Aug 2026 Samsung's HBM4 package yield was reported at ~80% "golden yield": Risk #11), Nvidia's procurement posture shifts from "SK Hynix preferred" to "dual-source at parity pricing", which compresses SK Hynix's blended HBM gross margin from the current 60%+ toward 40-45% as Samsung and Micron take unit share and reset pricing at the marginal supplier.

**2. MR-MUF is a process moat, not an architectural one, and architecture wins long-cycle memory battles.** Consensus treats MR-MUF (Mass Reflow Molded Underfill) as SK Hynix's structural advantage for HBM4 12-Hi and HBM4E 16-Hi because it delivers superior thermal performance and lower warpage than Samsung's TC-NCF at equivalent stack heights. The non-consensus read: Samsung is betting on hybrid bonding (via BESI Kinex qualification, 16-Hi and 20-Hi enablement by 2027) as a leap-frog technology, and SK Hynix's March 2026 Kinex order from BESI signals that even SK Hynix sees MR-MUF as a temporary cushion. Once hybrid bonding crosses the yield threshold (currently 50% at 16-Hi, target >70% by H2 2027), it collapses SK Hynix's differentiation, because the 20-Hi stack becomes the architectural standard for HBM5 (2028-2029), and hybrid bonding is the only packaging path that delivers 20-Hi at acceptable thermals. SK Hynix is a fast follower on hybrid bonding, not a leader; this concession is what the MR-MUF narrative obscures. A 20 August Damnang system-budget read then contests the *timing* of the stack-height premium, not the terminal hybrid-bonding claim: SemiAnalysis’s main Rubin Ultra SKU is moving toward HBM4 8-Hi 192GB, NVL576 plus software tiering absorb lost per-GPU capacity, and the binding constraint is already data movement (local HBM ~21–22TB/s vs NVLink 6 ~3.6TB/s). If 8-Hi life extends, yield, capacity, and supply stability outweigh 12-Hi / 16-Hi qualification as the near-term competitive axis. Sensitivities, not shipment forecasts: ~1.63× output ceiling → ~81.5% / ~98% of planned HBM revenue at 50% / 60% of planned HBM4E price. HIGH/LOW/CLOSE (Rubin share / Namics / CXMT / Kinex 16-Hi) are **no-touch**. Per [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]. Two 24–27 August Hot Chips notes now sit on this insight and **do not agree on the current-process fact**. [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]] (Viks, free) transcribes SK Hynix still selling MR-MUF for 16-Hi at **775 µm** (JEDEC revised) and states the load-bearing terminal claim in the author's own words: once hybrid bonding arrives, "the secret sauce of SK Hynix with MRMUF is no more" and competition collapses to execution. That **supports** the architectural-not-process half of this insight and Outstanding Q2 without adding a Rubin/Namics print. [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]] (Jason's Chips, free) is the contradiction that must not be smoothed: the author writes, as an aside on a "nothing new" packaging talk, that "SK hynix actually uses **TC-NCF in HBM4 now**." If that ship-process claim is true, the *current* MR-MUF-as-HBM4-moat language in §Business Model and the industry table is already stale — the process cushion would have ended one generation earlier than the 2028–29 hybrid-bond leap-frog window, leaving execution + custom base die (Samsung 1c + **4nm** in-house vs SKH/MU partnered) as the live axis even at 8-/12-Hi. Do **not** silently overwrite MR-MUF→TC-NCF off one conference aside against Viks' same-week MR-MUF slide capture. Watch: a second source on HBM4 ship process (SKH IR, teardown, or equipment-vendor mix). HIGH/LOW/CLOSE (Rubin share / Namics / CXMT / Kinex 16-Hi) remain **no-touch**. Custom-base-die / HPB / ICE / MU circuit-design-only cooling is sector colour, not a 000660 allocation print. Per those two notes plus [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]] (optical ranking is announcement-volume, not a 2026 EPS line).

**3. HBF (High-Bandwidth Flash) co-invented with SanDisk is an unpriced $5-10B TAM option inside the thesis.** SK Hynix architecture simulations (H3 architecture) show a 2.69x perf/watt improvement, 18.8x batch size expansion, and GPU-count reduction from 32 → 2 when HBF replaces a portion of HBM in inference workloads. OCP's HBF standardization workstream (SK Hynix + SanDisk + Samsung) creates a new memory category by 2027. The sell-side models SK Hynix as a pure DRAM/HBM/NAND business and assigns zero value to HBF because it is pre-revenue. If HBF captures even 10% of the HBM TAM by 2030 (Gemini projects HBM at $98-101B by 2030), that is a $10B+ revenue line at 50%+ gross margin where SK Hynix shares the architectural IP with only one partner. This call option has a strike price embedded in the March 2026 HBF OCP spec release and an exercise window that opens when Nvidia's post-Rubin architecture (likely 2028+) selects HBF as a memory tier. Do not merge the 20 August PhotonCap SKHY CPO track into this line item: Avicena’s $65M Series B (2025-05-14) with SK hynix on the cap table — after Samsung Catalyst and Micron Ventures in the 2022 Series A — is a standards-layer / micro-LED interconnect mark, not a 2027 CPO product or an HBF earnings print. Memory gets priced on that layer when an optical memory-link latency and coherence protocol land in a standards document. Per [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]].

**4. CXMT is the right bear case, but the wrong timing bear case.** The consensus bear on Chinese memory (CXMT ramping from 70K → 200K → 300K WSPM and capturing 15% of global DRAM share) is correct on the end state but wrong on the timing. CXMT is still three nodes behind on leading-edge DRAM (1gamma vs SK Hynix 1c) and has no HBM product at all. The genuine CXMT threat is legacy-DRAM commoditization by 2028-2029, which compresses SK Hynix's commodity-DRAM segment (~40% of DRAM revenue) from 30-35% gross margin to 15-20%. But HBM, which carries 60%+ gross margin and represents the earnings engine, is insulated from CXMT through at least 2028 by the 1c node gap and the absence of a Chinese hybrid-bonding packaging ecosystem. The bear case that matters is Samsung capturing Nvidia Rubin share in 2026, not CXMT capturing share in 2029. The market conflates these and mis-prices the nearer-term threat.

**5. Solidigm is a hidden $8-12B asset trapped inside SK Hynix's consolidated reporting.** SK Hynix paid $9B for Solidigm in 2021 at what looked like a top-of-cycle multiple. At Q3 2025 NAND share of 21.1% (SK Group combined, up from 16.6% in Q1 2025) with a record $3.34B quarterly revenue run-rate and a 51% QLC market share, Solidigm alone would command a standalone valuation of $15-25B at Kioxia-comparable 8-10x EBITDA, inside a ~$827B consolidated market cap (vs $587.6B in April, ~$1.03T at the July peak) where NAND contributes ~30% of revenue but receives zero separate multiple recognition. A Solidigm IPO (rumored for 2027, post-Kioxia public float re-pricing) would crystallize $6-15B of hidden value and reset the parent-company multiple by separating a 15% EBITDA-margin NAND business from an 80% EBITDA-margin DRAM/HBM business. **This pillar's easy re-rating case played out, then round-tripped: the blended multiple ran from 8x to ~16.3x EV/EBITDA by mid-July, past even the bullish 10-11x sum-of-parts fair value (DRAM/HBM at 12x + Solidigm at 8x) this insight originally flagged as the unpriced 20-30% opportunity, and has since compressed to ~6.9x TTM as record H1 EBITDA rolled into the trailing base while the stock fell ~20%. The market is again pricing the combined entity below sum-of-parts fair value on trailing numbers; the open question has reverted to whether that trailing EBITDA is peak-cycle, i.e. whether ~6.9x is cheapness or a correctly-priced cyclical top, ahead of the Solidigm IPO crystallizing a clean split.**

## Outstanding Questions

**Q1: What percentage of Nvidia Rubin HBM4 allocation does Samsung actually ship in the first two quarters (Q3 2026–Q4 2026)?** Samsung passed qualification with "best scores," but qualification is necessary, not sufficient: 1c DRAM yield was 50% pilot vs a 70% target in April (Samsung's HBM4 package yield reportedly reached ~80% "golden yield" by Aug 2026: Risk #11), and Nvidia's dual-source posture for Rubin-specific SKUs could range from 20% (SK Hynix preferred, Samsung backup) to 40% (genuine dual-source). The answer determines whether 2026 HBM4 market share is SK Hynix 62%/Samsung 25%/Micron 13% (favorable) or SK Hynix 52%/Samsung 35%/Micron 13% (adverse). Confirmed via Nvidia quarterly disclosures and Samsung's own Q3 2026 earnings HBM revenue line item.

**Q2: Does MR-MUF scale to 20-Hi at acceptable thermals, or does SK Hynix need hybrid bonding for HBM5?** **Partial resolution (2026-05-11)**: JEDEC HBM4 height-spec relaxation 720→775→900µm gives MR-MUF a longer thermal-budget runway than previously assumed: MR-MUF can carry HBM4E 16-Hi (2026-2027) and likely HBM5 first-gen 20-Hi (2028-2029) before hybrid bonding becomes architecturally mandatory at HBM5+ 24-Hi. The March 2026 SK Hynix BESI Kinex order is **logic-line/2nm primary, dual-use for HBM**, not a direct HBM5 hybrid-bonding qualification signal. Still open: hybrid-bonding yield trajectory at SK Hynix for 24-Hi (2029+ HBM5+) and whether SK Hynix retains process lead at the architectural inflection point. See [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]. **Hot Chips 2026 addendum (2026-08-27):** Viks restates the 775 µm / 16-Hi MR-MUF claim and the hybrid-bonding erasure; Jason claims HBM4 already ships TC-NCF. Q2 is no longer only "does MR-MUF scale to 20-Hi?" — it is also "which process is actually on HBM4 cubes shipping now?" Unresolved until a second source. Does not fire HIGH/LOW/CLOSE.

**Q3: Does CXMT produce a credible HBM product (HBM2e or HBM3) by 2028, and at what yield?** This is the single question that determines whether Chinese memory is a 2028-2029 commodity-DRAM threat (contained) or a 2028+ HBM threat (thesis-breaking). CXMT is three DRAM nodes behind and has no public HBM roadmap, but the PRC's $142B semiconductor-subsidy fund and the Huawei-CXMT integration path could compress the timeline. Confirmed via CXMT equipment orders (EUV would be the giveaway), Huawei Ascend roadmap specifications, and export-control enforcement effectiveness on TEL/AMAT advanced-node tools.

**Q4: Does HBF achieve hyperscaler production deployment by 2027, or does it slip to 2028+?** The H3 architecture simulation results are compelling, but architecture simulations consistently under-estimate real-world integration cost (memory coherency, power delivery, software stack). OCP standardization (target H2 2026) is the leading indicator; hyperscaler qualification at Meta or Microsoft is the confirming indicator. If HBF slips to 2028, the option value discounts by ~30% (one generation pushed out); if it slips to 2029, the HBF thesis dilutes to zero value in the base case.

**Q5: Does the 2026 HBM market enter oversupply as Goldman Sachs projects (25% oversupply, 10-15% price drop), and if so, does SK Hynix hold pricing better than Samsung/Micron?** SK Hynix 2026 HBM revenue of $30B is modeled at current-price assumptions. A Goldman-scenario 15% price decline on a full-year basis trims $4.5B from revenue and ~$3B from operating profit (100% decremental margin on HBM downside). The question is whether 57% market share + MR-MUF technical advantage translates into 10-20% price premium retention under oversupply, or whether HBM follows commodity DRAM's historical full pass-through of price declines to all suppliers equally.

**Q6: When does SK Hynix IPO or carve out Solidigm, and at what valuation?** Rumored 2027 IPO window. At $15-20B standalone valuation, Solidigm monetization crystallizes $6-11B of hidden value (net of $9B 2021 purchase price and intervening capex). Timing matters: Kioxia's public float in late 2024 at ~$5B market cap and subsequent re-rating to $17B+ by mid-2026 established the NAND public-market valuation template. A 2027 Solidigm IPO could be priced against Kioxia's then-multiple (Kioxia 285A currently at ~8x forward EBITDA).

**Q7: What is the Taiwan-tail HBM exposure, and what is the playbook if CoWoS capacity disappears?** SK Hynix ships HBM to Taiwan for TSMC CoWoS integration with Nvidia/AMD silicon. A China-Taiwan kinetic scenario (binary, low-probability, high-impact) invalidates 60-80% of HBM end-market demand for 12-24 months until CoWoS-class packaging capacity can be rebuilt outside Taiwan. The vault's `[[Macro & Technology/AI Bubble Risk and Semiconductor Valuations]]` macro note flags this as a $650B-annual-revenue-requirement threshold risk; SK Hynix has no public disclosed hedge.

## Business Model & Product Description

SK Hynix is the world's second-largest memory-semiconductor manufacturer by revenue and the dominant producer of HBM, the high-bandwidth memory stack that attaches to GPU and ASIC accelerators in AI compute systems. The company's revenue mix is **~70% DRAM/HBM, ~30% NAND flash**, with NAND housed primarily inside the Solidigm subsidiary (acquired from Intel for $9B in 2021) plus organic 3D NAND fabs in South Korea.

**DRAM segment (~55% of revenue):** SK Hynix manufactures DDR5 commodity DRAM, LPDDR5X mobile DRAM, GDDR7 graphics DRAM, and (the profit center) HBM3E, HBM4, and HBM4E stacks. HBM currently represents approximately **40% of DRAM revenue but 54% of DRAM operating profit**, reflecting HBM's 60%+ gross margin vs commodity DRAM's 30-35%. HBM is sold almost exclusively to Nvidia (primary customer, ~70% of HBM revenue), AMD (second), and Broadcom/AWS/Google TPU custom-silicon programs (combined third). The HBM stack is manufactured by bonding 8-16 layers of DRAM die with through-silicon vias (TSV) and a logic base die, using SK Hynix's proprietary **MR-MUF (Mass Reflow Molded Underfill)** packaging process that outperforms Samsung's TC-NCF on thermal performance and warpage: the key reason SK Hynix captured HBM3E sole-source Nvidia qualification in 2024. **Process-current caveat (flag, do not silently rewrite):** Jason's Chips Hot Chips Day 1 (24 Aug) claims HBM4 now ships TC-NCF; Viks' same-conference note still transcribes MR-MUF for 16-Hi @ 775 µm. Hold both until a second source.

**HBM segment revenue trajectory:** $12B (2024) → $30B (2026E, per Gemini Market Canvas) → $45B (2028E, on HBM4E + HBM5 ramp). Capacity is supply-constrained through 2026 and partially through 2027: SK Hynix's M15X fab is ramping from 10K → 50K WSPM by Q4 2026, and the company's total DRAM capacity target is ~620K WSPM by end-2026 (nearly doubling to match Samsung's scale). CapEx guidance for 2026 was set at $20.5B (+17% YoY) in April; TTM capex through Q2 2026 is already ~$25.5B (₩36T), with capex/revenue falling to ~19% only because the revenue denominator exploded. 1c DRAM is expanding 800% to 160-190K WSPM by end-2026, enabled by a $7.9B ASML EUV order placed in 2025.

**NAND segment (~30% of revenue):** Solidigm subsidiary handles enterprise QLC SSDs (PS1012 244TB QLC on track for 2026) and captures **51% combined QLC market share**. Organic SK Hynix NAND serves mobile (UFS), client SSD, and datacenter TLC markets. Q3 2025 NAND revenue hit a then-record $3.34B (+52.5% QoQ), with SK Group NAND share reaching 21.1% (up from 16.6% in Q1 2025), driven by AI-storage demand for high-capacity QLC arrays used as cold-tier storage in inference clusters; Q2 2026 NAND ASPs rose a further mid-50% QoQ. NAND gross margin runs 20-30% depending on cycle phase; currently cycle-peak at ~30%. SK Hynix announced a NAND CapEx pullback for 2026 to redirect fab space to DRAM/HBM conversion, a posture since reversed by the long-range program's Cheongju NAND expansion (see Mental Models).

**HBF (High-Bandwidth Flash): emerging category:** Jointly developed with SanDisk, HBF is a 3D NAND stack engineered for GPU-attached memory-tier service. H3 architecture simulations show 2.69x perf/watt and 18.8x batch-size expansion vs HBM-only configurations on large-batch inference workloads. OCP standardization workstream is in flight (SK Hynix + SanDisk + Samsung); first-production deployment targeted for 2027. Not yet in revenue.

**Revenue segmentation heuristic (margin-weighted view):** Approximately **$30B HBM (60%+ GM, ~$18B gross profit) + $40B commodity DRAM/LPDDR/GDDR (30% GM, ~$12B) + $25B NAND via Solidigm + organic (25% GM, ~$6B) = $95B revenue, $36B gross profit**, an April-2026 model that actuals have overrun: TTM revenue through Q2 2026 is ₩189T (~$134B) at a ~76% company-wide gross margin, with commodity repricing (Q2 DRAM ASP +~30% QoQ, NAND +mid-50%), not HBM alone, driving the overshoot. The original claim that HBM delivers 50% of gross profit on 30% of revenue has softened accordingly: commodity DRAM margins caught HBM in late 4Q25 (see Industry Context), so the valuation now rests on the whole contracted DRAM complex, not the HBM line alone.

## Industry Context

**HBM is a three-supplier triopoly with demand-binding structural scarcity through 2027.** SK Hynix (57% 2026 share), Samsung (30%+ recovering), and Micron (~25% climbing) exhaust the global HBM supply. HBM demand is tied directly to AI-accelerator unit shipments (Nvidia H200/B200/B300/Rubin, AMD MI300X/MI350/MI450, Broadcom TPU v6/v7, Google TPU v5p/v6p); HBM content per GPU is increasing 20-30% per generation, with Rubin Ultra targeting ~1TB HBM per GPU. TrendForce projects HBM demand growth of >130% in 2025 and 77% in 2026. HBM capacity from all three suppliers was **sold out through CY2026** as of mid-2025; current supply-demand balance is tightening again after brief fear-driven softness around TurboQuant selloff (March 24, 2026). **DRAM prices surged 171.8% YoY** in late 2025; H1 2026 delivered the projected 40-50% follow-through and more: Q2 2026 contracts printed +58-63% QoQ (SK Hynix blended DRAM ASP +~30% QoQ), with Q3 momentum decelerating to a forecast +13-18% QoQ.

**SemiAnalysis (Feb 2026) quantifies the shortage as structural and surfaces a strategic wrinkle.** Their Memory Model puts DRAM ~7% below demand in both 2026 and 2027 (vs only mid-single-digit at the 2017-18 peak), with the HBM-specific shortfall widening 5%→6%→9% (2025→2027). The mechanism is "reverse scaling": a commodity wafer yields ~3x the bits of an HBM3E 12-Hi wafer, widening to ~4x at HBM4, so every wafer shifted to HBM tightens the whole market. The wrinkle: commodity DRAM margins have caught or exceeded HBM margins since late 4Q25 (sharpest at Samsung, whose HBM economics lag), giving suppliers an incentive to deliberately balance HBM against high-margin commodity in 2026, which self-reinforces the dual shortage and, for Samsung specifically, blunts the urgency to grab HBM4 share. On HBM4, SemiAnalysis sees ~60% SK Hynix / ~30% Samsung / ~0% Micron of R200-class supply in Rubin's first 12 months (modestly below the ~70/30/0 initial-allocation figure above), both Korean samples at ~10 Gbps pin speed (Micron lower) with SK Hynix retaining a signal-integrity/jitter package-execution lead, and HBM3E 12-Hi 2026 pricing now tracking flat vs the prior -15-20% consensus. See [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]].

**The packaging-technology arms race is the competitive axis.** Three vendor philosophies:

| Vendor | Packaging | Current Stack | 2027 Roadmap | Strategic Bet |
|---|---|---|---|---|
| SK Hynix | MR-MUF *(Jason 24 Aug: HBM4 already TC-NCF — unconfirmed vs Viks MR-MUF 16-Hi slides)* | HBM4 12-Hi | HBM4E 16-Hi | Process + materials lead (Namics exclusive EMC) preserves margin through HBM4/4E cycle **if MR-MUF is still the ship process**; BESI Kinex qual ordered Mar 2026 is logic-line/2nm primary, dual-use for HBM5 hybrid bonding. Parallel axis: custom logic base die (Samsung 4nm in-house; SKH partners TSMC) |
| Samsung | TC-NCF → Hybrid Bonding | HBM3E 8-Hi → HBM4 12-Hi qualified for Rubin | HBM4 12-Hi production + HBM5 hybrid 20-Hi pilot | Leap-frog via hybrid bonding; regain leadership at HBM5; aggressive HBM4 pricing (8-Hi at $200 vs HBM3E 7-Hi ASP to drive volume) |
| Micron | TC-NCF pragmatic | HBM3E 8-Hi | HBM4 12-Hi redesign — late to first Rubin cycle | Re-enter with mid-tier Rubin CPX variant; steady share gain on Rubin Ultra and AMD MI450 |

**HBM4 Vera Rubin initial allocation (confirmed via [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]])**: ~70% SK Hynix / ~30% Samsung / 0% Micron. Samsung's allocation reflects HBM4 12-Hi passing Nvidia qualification with "best scores" rather than yield parity: first-shipment allocation favors SK Hynix's MR-MUF process maturity; mid-cycle re-balancing (Rubin Ultra, 2027) likely shifts toward dual-source parity if Samsung's 1c DRAM yield clears 70%.

**JEDEC HBM4 height-spec relaxation extends the MR-MUF runway**: JEDEC raised the HBM4 package-height limit from 720µm → 775µm and again to 900µm (HBM4E 16-Hi enablement). Each 25µm of thermal-budget cushion buys ~1 generation of MR-MUF extension before hybrid bonding becomes architecturally mandatory. Under the 900µm spec, MR-MUF can carry SK Hynix through HBM4E 16-Hi (2026-2027) and potentially HBM5 first-gen 20-Hi (2028-2029) before hybrid bonding is required for HBM5+ 24-Hi and beyond, pushing the Samsung leap-frog window out by ~1-2 years versus the prior 2027-2028 baseline.

Samsung's hybrid-bonding bet (enabled by BESI Kinex tool, 67% D2W hybrid-bonding market share: see [[Theses/BESI - BE Semiconductor Industries]]) is the existential competitive threat beginning **2028-2029** (revised later from prior 2027-2028). If hybrid bonding yields cross 70% at 20-Hi, Samsung leap-frogs SK Hynix's MR-MUF lead at HBM5 24-Hi (2029-2030) and reverses the 2024-2028 share trajectory.

**Value chain leverage analysis:** SK Hynix sits downstream of ASML (EUV scanner monopoly: $7.9B order in 2025) and upstream of TSMC CoWoS (sole-source packaging integrator). The value chain leverage is asymmetric: ASML captures ~8% of SK Hynix CapEx as pure equipment margin, and TSMC captures 30-40% gross margin on CoWoS integration that locks in SK Hynix's HBM customer delivery. SK Hynix's own leverage comes from (1) HBM scarcity vs Nvidia's GPU-unit growth curve and (2) Samsung's yield catch-up lag. Both are time-bounded advantages.

**Macro demand anchor:** J.P. Morgan calculates **$650B annual AI revenue by 2030** is required to justify current AI capex through that date. HBM capex is a ~15% slice of total AI-capex flow. If AI revenue tracks below $400B by 2030 (bear case: T. Rowe 95% zero-return enterprise-adoption signal), HBM enters oversupply one year sooner than Goldman's 2026 warning, and SK Hynix's 57% share dominance converts from asset to liability (highest absolute unit exposure to a price-decline cycle). See [[AI Bubble Risk and Semiconductor Valuations]].

- **TSMC HBM hybrid-bonding CapEx pause (Sep 2026):** Semi Doped — TSMC at ~6 µm HB pitch for advanced packaging but no near-term CapEx commit to HB for HBM (sticks with microbumps); sequence hands Samsung/SK the first window on memory HB. Vik explicitly bearish HB-for-HBM (bandwidth > stack height). Continuous with vault Tom's HB survey / JEDEC height path; not a Rubin-share print ([[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]).


## Key Metrics

| Metric | Value | Notes |
|---|---|---|
| Market Cap | ~$1144996B | 2026-04-23, KRX close |
| Enterprise Value | ~$778B | Net cash position ~$96B post-Q1 2026 |
| EV/Revenue (LTM) | 5.8x | On $87B LTM revenue |
| EV/EBITDA (LTM) | 6.9x | On ~$60B LTM EBITDA |
| P/E (TTM) | ~7.0x | Post-Q1 2026 earnings |
| P/B | 4.5x | Book value inflated by HBM capex |
| Revenue Growth (Q1 2026 YoY) | +198% | $37.9B Q1 rev vs prior year comp |
| Revenue Growth (Q1 2026 QoQ) | +60% | Sequential AI-demand pull-in |
| Operating Margin (Q1 2026) | 72% | Record — highest in memory industry history |
| Operating Profit (Q1 2026) | $27.1B | ~60% of LTM operating profit booked in one quarter |
| Gross Margin (HBM) | 60%+ | Contributes 54% of DRAM operating profit |
| Gross Margin (commodity DRAM) | 30-35% | Cycle-dependent |
| Gross Margin (NAND) | 25-30% | Cycle-peak |
| FCF Yield | ~8.0% | On $35B 2025 FCF; suppressed by $20.5B 2026 capex |
| HBM Market Share | 57% (2026) | Down from 62% (2024), 57-62% (Q2 2025) |
| 2026 HBM Revenue | $30B est | >40% of corporate revenue |
| 2026 CapEx | $20.5B | +17% YoY; mid-30% CapEx/revenue |
| DRAM Capacity Target (end-2026) | ~620K WSPM | Doubling vs 2024 to match Samsung scale |
| 1c DRAM Capacity (end-2026) | 160-190K WSPM | 800% expansion, ASML EUV-enabled |
| Sell-side 12-month target | KRW 3.16M avg (~$2,240) | Range 255K–2.5M; Samsung Securities + IBK at 1.8M |
| 2026 Op Profit Consensus | $70-120B | Some estimates W148T (+213% YoY) |

## Management and culture

Hypothesis: Weak fit on [[Lens - Management and Culture]]: Gate 1 passes (HBM architecture, HBF, Indiana packaging, NAND conversion); Gate 2 is partial because HBM leadership is already the 39-analyst ₩3.16M narrative versus a ~₩1.645M / 7.2x TTM print, with HBF and Indiana still near zero. [MC-2] Kwak Noh-jung (CEO March 2022–, 2028 AGM term; Hyundai Electronics 1994) holds 14,312 shares as of 6 May 2026 IR (0.0%); the 6 April option exercise (2,329 shares at ₩138,980) and 4 May LTI treasury grant (5,878 shares, ₩9.4B) are compensation, not open-market buys, and Chey's 30 July first purchase (3,620 shares, ~₩4.8B) is economically nil. H1 2026 DART paid Kwak ₩26.1B on prior-year sales and operating profit plus qualitative leadership (OP-linked, not TSR, ROIC, or HBM-unit volume), matching the 10%-of-OP employee PS (cap removed September 2025) the union refused as lockup stock in August 2026 talks. [MC-7] the 4 December 2025 five-division product org and dedicated Americas HBM/packaging-yield units fit 36,150 employees (30 June 2026 DART), not a matrix. [MC-6]/[G-10] entropy is not beaten at a 36k-person chaebol operator; Song Hyun-jong's 2018 HBM-equipment bet (pre-run) is the outlier HBM5/HBF/Indiana must re-earn. Swing variable: converting 2027 HBF samples and 2H28 Indiana packaging before SK Group redeploys the cash: that tax is already [G-8], not this lens.

## Bull Case

The bull case rests on four pillars compounding through 2028:

1. **Rate-cut-driven multiple expansion on proven earnings.** H1 2026 operating profit of ₩98T (~$70B), the low end of April's $70-120B full-year consensus already booked in two quarters, puts the ~$827B market cap at roughly 6x annualized H1 operating profit. Korean equity multiples compress historically at 8-10x for cyclical peaks; a Fed-cycle-aligned KRW appreciation (USDKRW 1,588 high → 1,412) + Korean equity re-rating toward 12-15x P/E on 2026 earnings delivers 22-46% upside to KRW 2.0-2.4M by mid-2027, and the sell-side now runs ahead of this thesis's own bull target (consensus avg ~KRW 3.16M, high estimates to 5.3M).

2. **HBM supercycle extension through 2028: materials moat reinforced.** If Rubin ship-through runs ahead of Nvidia's current guidance (supported by TSM CoWoS capacity expansion to 80K wafers/month by Q4 2026) and HBM4E captures the 16-Hi stack premium at 1.5-2x ASP vs HBM4 12-Hi, 2027 HBM revenue reaches $40-45B at 65%+ gross margin. JEDEC's HBM4 height-spec relaxation (720→775→900µm) gives MR-MUF enough thermal-budget cushion to carry through HBM4E 16-Hi AND likely HBM5 first-gen 20-Hi (2028-2029), extending the SK Hynix process+materials moat by ~1-2 years vs prior consensus. Critical dependency: Namics EMC contract renewal (see Risk #10). With Namics renewed, SK Hynix runs a 2024-2029 HBM earnings super-cycle, not a peak in 2026 and not a 2027-2028 step-down.

3. **HBF monetization at OCP-standard deployment (2027+).** If OCP HBF spec finalization in Q3 2026 triggers Meta/Microsoft qualification in Q1 2027 and production-scale deployment in H2 2027, SK Hynix books $2-5B incremental 2028 revenue at 50%+ gross margin. The option value is un-modeled in current sell-side estimates.

4. **Solidigm IPO re-rating.** A 2027 Solidigm spinoff at $15-20B valuation crystallizes $6-11B net value transfer to SK Hynix shareholders and unlocks a 20-30% sum-of-parts re-rating on the remaining DRAM/HBM-pure business.

**Bull valuation target:** KRW 2.4M per share, ~$1.67T market cap (FX-adjusted), by end-2027. Path: 2026 EPS of $60 × 14x multiple + $80B Solidigm/HBF option value.

## Bear Case

The bear case is Samsung execution combined with a 2026 oversupply:

1. **Samsung HBM4 captures 35%+ of Rubin allocation in H2 2026.** Samsung's Vera Rubin qualification with "best scores" converts from qualification to unit-ship allocation. SK Hynix 2026 HBM share drops to 50-52% from 57%: a -5pp share loss, compounded by Micron climbing to 25%. SK Hynix 2026 HBM revenue tracks $25B vs consensus $30B (-17% miss).

2. **Goldman Sachs 25% oversupply materializes.** HBM pricing declines 10-15% on a full-year 2026 basis as Samsung capacity adds come online. $30B revenue × -12% blended = -$3.6B revenue, -$2.4B operating profit (67% decremental). Q4 2026 realized Op profit misses consensus by 20%.

3. **MR-MUF lead erodes at HBM5 transition, but later than previously feared.** Revised timeline: by H2 2028 (not Q4 2027), Samsung's hybrid-bonding yield crosses 70% at 20-Hi. JEDEC HBM4 900µm relaxation gives MR-MUF runway through HBM5 first-gen 20-Hi (2028-2029); Samsung leap-frog materializes at HBM5+ 24-Hi (2029-2030) where hybrid bonding becomes architecturally mandatory. SK Hynix HBM5 roadmap requires hybrid-bonding adoption (via BESI Kinex) that it cannot ramp as fast as Samsung's native investment once architecturally forced. 2029 HBM share steps to 50%; 2030 to 45%, tracking Gemini's Incumbent Erosion path delayed by ~1 year. Bear thesis softer on timing, unchanged on terminal state.

4. **CXMT accelerates legacy DRAM commoditization.** CXMT reaches 200K WSPM by end-2027 (vs current 70K WSPM). Commodity DRAM prices drop 20-25% per year 2027-2029. SK Hynix's $40B commodity-DRAM segment loses $8-10B revenue on price. Blended 2028 SK Hynix operating profit drops to $35-45B (vs peak $70-120B in 2026).

5. **Taiwan tail.** Probability-weighted 5-10% through 2028. A single kinetic event zeros 18-24 months of HBM revenue, permanently re-rates KRX memory multiples, and invalidates the sum-of-parts thesis. No disclosed hedge.

**Bear valuation target:** KRW 900K per share, ~$450B market cap (at USDKRW 1,412). Path: 2028 EPS of $30 × 10x multiple, -45% from current.

## Catalysts

| Date | Event | Directional Impact |
|---|---|---|
| H2 2026 | HBM4E sample shipments (SK Hynix, Samsung) | **Positive** if SK Hynix maintains sole-source; **neutral/negative** if Samsung samples match |
| Q3 2026 | Nvidia Rubin initial ship quarter HBM allocation disclosure | **Central catalyst** — determines 2026 HBM share split |
| Q4 2026 | M15X fab ramp to 50K WSPM | **Positive** — supply unlock validates $30B HBM revenue |
| H2 2026 | BESI Kinex hybrid bonding qualification results (SK Hynix) | **Tell** — pass at 16-Hi = HBM5 insurance; fail = Samsung gets HBM5 lead |
| Q3 2026 | Samsung Q3 HBM revenue disclosure | **Confirming indicator** of share gain velocity |
| 2026-04-23 | Q1 2026 earnings — reported | **Positive** — 72% op margin, $37.9B revenue; superseded by Q2 (2026-07-29): record ₩79.3T rev / ₩60.5T OP at 76% margin, but consensus miss — shares -9% on print |
| H2 2026 | OCP HBF spec finalization | **Option-value unlock** for HBF thesis |
| 2027E | Solidigm IPO or carve-out | **Positive** — sum-of-parts re-rating |
| H2 2027 | HBM5 roadmap specifications from Nvidia | **Critical** — architecture choice (stack height, bonding method) determines vendor fit |
| Ongoing | Goldman-scenario oversupply materialization | **Negative watch** — quarterly HBM ASP tracking |

## Risks

**Thesis risks (investment case is wrong):**

1. **Samsung Rubin allocation exceeds 30% in 2026.** Directly invalidates the 57% share base that anchors the current earnings profile. Trigger: Nvidia Q3 2026 Rubin ship disclosure showing Samsung supply allocation. Response: conviction → low, re-evaluate kill trigger at 35%.

2. **HBM4E MR-MUF process issue delays sole-source opportunity.** SK Hynix's 12-Hi MR-MUF stack has not been ramp-proven at 16-Hi scale; any yield issue in H2 2026 hands Samsung a sole-source window. Trigger: SK Hynix Q3 2026 HBM revenue miss >10% vs guidance.

3. **HBM5 hybrid-bonding dependency.** SK Hynix 20-Hi HBM5 requires hybrid bonding; BESI Kinex qualification is not guaranteed. Trigger: Q4 2026-Q1 2027 Kinex qualification fail.

**Position risks (thesis is right but stock drops):**

4. **Taiwan kinetic event.** Binary, low-probability, high-severity. Probability-weighted 5-10% over 3 years per vault macro analysis. Unhedged in the thesis.

5. **Korean macro: KRW depreciation shock.** SK Hynix is KRX-listed but earns in USD. A KRW-strengthening shock (BOK rate divergence from Fed) compresses KRW-denominated earnings optics; historical pattern shows -10 to -15% stock decline on 5%+ KRW appreciation shocks.

6. **Memory cycle downturn despite HBM strength.** If commodity DRAM enters down-cycle while HBM stays strong, blended margin compresses 300-500bps and multiples de-rate faster than HBM revenue growth compensates. Trigger: TrendForce commodity DRAM contract pricing Q-Q decline for 2 consecutive quarters.

7. **Solidigm IPO delay or cancellation.** If Solidigm IPO slips to 2028+ or is cancelled, the sum-of-parts re-rating thesis pillar disappears. Removes ~15-20% of bull-case upside.

8. **TurboQuant-style algorithmic-compression event re-rates memory demand.** March 24, 2026 TurboQuant shock caused SK Hynix -6.23% in one session. A follow-on breakthrough (e.g., 2-bit weight quantization at <1% accuracy loss) could trigger a 15-25% single-day drop even if Jevons absorbs the demand impact over 6-12 months. See [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]].

9. **Japanese photo-materials supply chain disruption (new, 2026-04-22).** Iran War Hormuz blockade cut 40%+ of Japan naphtha → propylene → PGME/PGMEA solvent production at Daicel/Toagosei → PR/BARC/SOH/HBM temporary-bonding adhesive supply from Shin-Etsu/TOK/JSR/Fujifilm/Nissan Chemical into SK Hynix wafer fabs. HBM temporary-bonding adhesives are specifically named in the disruption: directly threatens HBM3E/HBM4 ramp. PCN requalification for alternative solvents: ~1 year standard, longer for leading-edge. Korean alternatives (Chemtronics, Jaewon Industrial) exist but need qualification. Not yet priced in. See [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]].

10. **Namics EMC contract expiration (new, 2026-05-11).** Namics (Japan) is SK Hynix's exclusive supplier of MR-MUF epoxy molding compound (EMC), the single proprietary input that delivers MR-MUF's thermal performance and warpage advantage over Samsung's TC-NCF. The current exclusivity contract is approaching expiration (timing not publicly disclosed); non-renewal or shared-supply transition opens MR-MUF process licensing to Samsung and Micron, collapsing the differentiator that underpins HBM3E/HBM4/HBM4E margin profile. Alternative EMC suppliers (Nagase ChemteX, Resonac) exist but have not been qualified in production at HBM4E 16-Hi thermal envelope. Renewal is the highest-leverage near-term tell: confirms or invalidates the materials-moat thesis pillar. See [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]].
11. **Samsung HBM4 "golden yield" (~80%) + share catch-up path**: Seoul Economic Daily (Aug 10) + UBS path to Samsung 41% vs SKH 39% HBM bit share in 2027 ([[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]). Directly pressures the thesis's Samsung-allocation kill trigger and monopoly-ending narrative already in Summary: treat as live competitive evidence, not rumor.

**Governance & capital-allocation risks (chaebol structure: new, 2026-08-14):**

SK Hynix is the cash engine at the bottom of a control pyramid whose controlling family holds ~1% of its economics but commands its board: the wedge that makes minority-cash diversion a structural incentive, not a hypothetical. The thesis Summary and sector Investor Heuristic #9 treat the ~30-40% "Korea discount" as a spring-loaded re-rate; part of that discount is a rational price for the wedge mapped below, and will not close until the structure simplifies on fair terms. Chairman Chey made his *first-ever* personal purchase of SK Hynix shares in 2026 `[1×: Korea Herald]`, i.e. direct economic alignment with Hynix minorities was, until then, essentially zero.

| Tier | Entity | Control link | SK Hynix look-through |
|---|---|---|---|
| Family | Chey Tae-won + family | **17.9%** of SK Inc. `[1×: Forbes/Sedaily]` | **~1%** effective economic interest `[derived]` |
| Group holdco | SK Inc. (034730) | ~30% of SK Square `[est — SK Inc. is SK Square's controlling holder]` | controls the SK Square block |
| Sub-holdco | SK Square (402340) | **~20.1%** of SK Hynix `[MarketScreener/SK hynix IR]` | largest holder; stake ≈ 158% of its own mkt cap; trades 38-46% NAV discount |
| Operating co | **SK Hynix (000660)** | free float — foreign ~54%, NPS ~7.5-8% `[Q1 2025]` | generates the group's cash |

**12. Control-ownership wedge + the "golden dividend pipeline."** SK Hynix's 2025-27 policy (50% of FCF; a ~₩100T program with up to ~₩40T of buybacks `[1×: Sedaily/company]`) is pro-rata and minority-friendly *at the Hynix level*, but the dividend leg (fixed ₩1,500/share, ~₩0.22T/yr to SK Square `[1×: koreainvestinsights]`) upstreams to SK Square → SK Inc., where a controller with ~1% Hynix economics redeploys it at group discretion. SK Square recycling receipts into its own buyback/cancellation benefits SK Square minorities; routing them to group support (SK On, SK Inc. AI vehicles) does not benefit SK Hynix minorities. The crux is not the payout ratio: it is where Hynix cash stops being Hynix cash.

**13. Inter-group co-investment entanglement.** The $500B SK Group–Nvidia deal (Jul 2026) braids arm's-length HBM supply (Hynix → Nvidia, accretive) with SKT's 2GW→15GW data-center buildout and group AI vehicles that are not Hynix's core `[1×: Reuters/Nvidia]`. The plumbing already runs the other way: SKT committed **₩738.4B** to SK Hynix's US AI hub (2026-06-25, flagged in [[Theses/SKM - SK Telecom]] Mental Models as breaking the "clean chaebol unwind"), and the same conduits that let an affiliate fund a Hynix vehicle let a future group cash call route Hynix FCF into SKT / SK Inc. / SK On priorities: SK On borrowings ballooned **₩4.5T → ₩19T** before the SK Innovation / SK E&S rescue `[1×: Reuters/KED]`. Precedent for minority-adverse group action: the 2015 SK C&C / SK Holdings merger, which the National Pension Service took the rare step of opposing as harmful to minority investors `[1×: Bloomberg 2015]`. An SK Inc./SK Square merger (structurally logical to lift the family's diluted Hynix economics) is the forward event to watch: fair-ratio vs. minority-adverse execution is the swing.

**Mitigants and net read.** Four counterweights bound this to a valuation/tail risk, not an imminent event: (a) Korea's **July-2025 Commercial Act §382-3** extends directors' fiduciary duty from "the company" to "the company and its shareholders," making minority-adverse related-party deals legally challengeable `[1×: Berkeley JIL/Open Korea]`; (b) the SK On rescue was ring-fenced inside the energy silo (SK Innovation/SK E&S/SK Enmove): Hynix's balance sheet was not tapped; (c) ~54% foreign ownership plus the new SEC-reporting US ADR raise the disclosure cost of tunneling; (d) SK Square's own 38-46% NAV discount penalizes diverting Hynix cash to group support. Strongest disconfirming datapoint: the ₩100T / 50%-FCF program is the largest, most pro-rata return in Hynix history, executed in the same window as peak group cash needs: the controller is choosing to distribute broadly, not hoard for diversion. **Tells that would flip the read:** a Hynix capital commitment to a group AI/data-center vehicle not matched by proportional Hynix economic return; a new material line in the annual report's 특수관계자 (related-party) transactions note; or an SK Inc./SK Square merger struck at a ratio NPS or foreign holders contest. Conviction impact: unchanged (medium): this reframes, not breaks, the Korea-discount leg of the bull case. See [[Research/2026-08-14 - 000660 - SK Group Governance and Minority Cashflow Risk - deep-dive]].

## Conviction Triggers

→ **HIGH if**: Nvidia Q3 2026 Rubin HBM allocation discloses SK Hynix ≥60% share AND HBM4E samples qualify sole-source AND BESI Kinex hybrid-bonding qualification passes at 16-Hi by Q4 2026 AND **Namics EMC exclusivity contract is renewed through ≥2028 (or equivalent qualified Korean/Japanese second source secured at production thermal envelope)**. Combined signal confirms MR-MUF lead preserved through HBM4E, HBM5 insurance in place, and materials moat intact.

→ **LOW if**: Samsung HBM4 captures >35% of Nvidia Rubin allocation in the first two shipping quarters (Q3-Q4 2026) AND realized HBM pricing declines >10% YoY in H1 2026. Combined signal confirms Gemini's Incumbent Erosion path is tracking ahead of schedule.

→ **CLOSE if**: CXMT produces a qualified HBM2e or HBM3 product at a hyperscaler by end-2028 AND Samsung HBM5 hybrid-bonding yield crosses 70% at 16-Hi by mid-2027. Combined signal means the 45% terminal-share path is arriving two years early and SK Hynix becomes a structural share-loser rather than a cyclical share-holder.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-10 batch-4 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (reflexivity, expectations) · [[Industry - Semiconductors]] (#2, #7, #13, L1) · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *L1 (DRAM no longer as cyclical: contracted markets, winner-take-most): CONFIRMED beyond the model's own claims*: CSPs moved from annual deals to **3–5-yr LTAs**; SK Hynix **removed price caps in LTAs** (Jul 2, diverging from Micron); Q2 DRAM contracts +58–63% QoQ, Q3 forecast +40–50%; all 2026 HBM sold out. The L1 re-rate (7–10x → 15–25x mid-cycle) is happening: trailing P/E ~20.7, NTM ~6.6x on supercycle EPS; the debate is entirely whether the EPS is mid-cycle or peak.
	- *Role reversal on the commodity-milking mechanism*: the thesis had Samsung milking commodity while SKH sprints HBM; evidence INVERTS it: **SK Hynix is throttling HBM4 to harvest ~90%-margin DDR5**, ceding full-year HBM4 shipment parity to Samsung (TrendForce 4B/4B Gb). Rubin allocation still ~60–70% SKH (HIGH leg 1 holding), but the 2027 sustainability of ≥60% is now the live question the thesis didn't have to ask.
	- *Trigger scoreboard*: HIGH: leg 1 tracking (≥60% Rubin), leg 2 partial (HBM4E 12-Hi first-mover, not sole-source), leg 3 OBSOLETE-BY-DESIGN (hybrid bonding deferred industry-wide to 16-Hi HBM4E+; Insight #2's Samsung-leapfrog risk WEAKENED: Samsung is deferring too, pursuing HPB), leg 4 (Namics renewal) NO DATA and now MORE critical: MR-MUF dependence extends just as the exclusivity contract runs toward ~early-2027 expiry: **the most under-watched falsifier in the thesis**. LOW cannot fire in 2026 (pricing leg dead: HBM prices rising, not -10%). CLOSE legs not near, but **CXMT insulation claim is dead**: HBM3 samples at Huawei + 60K-wpm dedicated line plan: 2 years ahead of the thesis's "no HBM product, no roadmap."
	- *#7 cycle-phase + reflexivity: the bear axis rotated from share/pricing to multiple/positioning*: no thesis falsifier fired, yet the stock fell 30% from the Jun 25 ATH (₩2,987,000 → ₩2,076,000) as memory entered a formal bear market on "record results only beating by 6%." At ~$1.05–1.1T market cap (2x the thesis's $587.6B basis), the operative risk is crowding psychology, a mode the thesis never priced. The **$29.4B ADR** (priced $149, 7x oversubscribed, trading from today) is double-edged: US-multiple re-rate channel AND fresh supply into a crowded trade.
	- *VLM*: HBM qualified-leader position + LTA-contracted book + Namics/MR-MUF materials moat = strong layer position with a dated materials-contract dependency; capex ₩1,100T long-range (Yongin 1M wpm by 2030, Cheongju $65B NAND: the thesis's "NAND capex pullback" claim is REVERSED) is the #15-style supply response that eventually ends every memory pricing regime: 2028+, self-inflicted.
	- *[G-8] capital allocation + [G-5] governance quality + VLM conglomeration-disqualifier: FIRED (2026-08-14 governance deepen), hypothesis-to-test*: SK Hynix is the cash engine at the base of a Chey→SK Inc→SK Square→Hynix pyramid: controlling family ~1% economics vs board control (the control-ownership wedge). Minority-cashflow-diversion vectors: golden-dividend-pipeline to SK Square/SK Inc, $500B group–Nvidia deal, ₩738.4B intragroup SKT→Hynix transfer, SK On as standing cash call. Counterweights: §382-3 (Jul-2025 director duty to shareholders), ring-fenced SK On rescue, ~54% foreign + SEC-reporting ADR, 50%-FCF pro-rata returns. Net hypothesis: a rational component of the "Korea discount" the bull case treats as spring-loaded: reframes, not breaks. See [[Research/2026-08-14 - 000660 - SK Group Governance and Minority Cashflow Risk - deep-dive]].
	- Management & Culture [MC-1] · gates: Gate 1 passes (HBM/HBF/Indiana/NAND feed); Gate 2 partial: HBM is consensus-priced (₩3.16M sell-side vs ~₩1.645M print), HBF/Indiana still near zero.
	- Management & Culture [MC-2] · incentive duration / ownership: OP-linked PS and stock LTI (not TSR-only); CEO 14,312 shares (0.0% as of 6 May 2026); Chey 3,620-share open-market buy 30 Jul 2026 is symbolic; union refused lockup-stock conversion of 2026 bonus.
	- Management & Culture [MC-7] · product-org match: 4 Dec 2025 five-division + dedicated Americas HBM/packaging-yield orgs at 36,150 headcount; correct pole, not a matrix-scaling event.
	- Management & Culture [MC-6] · entropy base rate: 36k-person chaebol operator + revived Corporate Center + cash-max union; 2018 HBM-equipment bet is the outlier HBM5/HBF/Indiana must re-earn.
- Industry Semiconductors #8 · architecture remap [added 2026-08-27]: Hot Chips custom-base-die / HPB / ICE plus hybrid-bonding erasure is a second remap alongside the 8-Hi density-peak read — hypothesis: the near-term axis is execution + in-house logic B-die, not MR-MUF chemistry, **if** Jason's TC-NCF ship-process aside confirms. Held as hypothesis; two conference notes disagree on current process. Per [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]] and [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]].
- **Disconfirming check** (evidence-updated): the thesis is winning on every falsifier it wrote and losing on the one it didn't: position/multiple risk at a $1T cap into a Jul 29 print (consensus OP ₩63–66T, ~77% OPM) where the Samsung template says a <10% beat sells off. Base rate: memory names at all-time-high share prices AND all-time-high margins AND all-time-high capex have never sustained all three through the following 24 months. Single falsifiers, dated: Namics renewal disclosure (or absence) by early 2027; TrendForce HBM4 share splits each quarter (Samsung >35% = LOW leg 1); Q3 DRAM pricing momentum (+40–50% forecast holding). Update Key Metrics + Catalysts (ADR, Jul 29): thesis Log silent for 34 days across the largest events since creation. Management & Culture [MC-6]/[G-10]: a Weak-fit conversion claim must still beat the memory new-venture destruction base rate (Solidigm 2021 $9B, ₩1,100T long-range, Indiana 2028): 2018 HBM-equipment conviction is one outlier, not a standing exemption.

## Related Research



- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]
- [[Research/2026-09-09 - 000660 - Samsung P5 Cleanroom Piping Phase One Active - news]]
- [[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]]: smaller active params cut FLOPs; MoE/KV still wants HBM; 10× concurrent sessions at same quality is HBM-positive if on-box
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]

- [[Research/2026-08-28 - 000660 - SK Hynix HBM4E MR-MUF HBM5 Hybrid Bonding - news]]

- [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]

- [[Research/2026-08-28 - NVDA NBIS MRVL 000660 - AWS 2M GPUs NVHBM Vera Expansion - news]]

- [[Research/2025-11-27 - Semis - Gemini HBM4 Market Canvas]]: HBM market sizing, vendor-share trajectories 2024-2030
- [[Research/2025-11-27 - HBM4 Breakthroughs and Yields]]: HBM3E/HBM4 yield benchmarks across vendors
- [[Research/2025-11-01 - DRAM HBM Competitive Dynamics]]: SK Hynix 2025 Op profit record, 1c DRAM capacity trajectory
- [[Research/2026-01-15 - AI Compute and Memory Demands - HBM Shortage]]: Memory-centric architecture shift; HBM as 77% of Q2 2025 revenue
- [[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]]: HBF architecture simulations; Solidigm 51% QLC share
- [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]]: March 2026 selloff mechanics; Jevons-paradox analyst pushback
- [[AI Bubble Risk and Semiconductor Valuations]]: $650B J.P. Morgan revenue requirement; Taiwan CoWoS concentration
- [[Sectors/DRAM & HBM Memory]]: New sector note created with this thesis
- [[Theses/SNDK - SanDisk]]: HBF co-developer; Flash Ventures JV with Kioxia
- [[Theses/285A - Kioxia]]: NAND competitive benchmark; SK Hynix ~15% convertible bond holding
- [[Theses/BESI - BE Semiconductor Industries]]: Hybrid-bonding tool supplier; March 2026 SK Hynix Kinex order
- [[Theses/NVDA - Nvidia]]: Primary HBM customer; Rubin allocation is central catalyst
- [[Theses/TSM - Taiwan Semiconductor]]: CoWoS integration bottleneck upstream of HBM end-delivery
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Iran War naphtha disruption threatens Japanese PR/BARC/HBM bonding adhesive supply to SK Hynix; direct 2026 HBM ramp risk; PCN cycle ~1 year
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: DRAM prices projected "double or triple" from current; validates HBM supercycle extension thesis through 2027+
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: JEDEC 720→775→900µm height relaxation extends MR-MUF runway through HBM5 first-gen (2028-29); Namics EMC exclusivity is the materials moat (contract renewal pending); Vera Rubin HBM4 ~70/30/0 SK Hynix/Samsung/Micron split; Mar 2026 BESI Kinex order is logic-line/2nm primary, dual-use for HBM
- [[Research/2026-05-22 - 000660 - Stress Test]]: Adversarial short case: 5/10 assumptions rated 🔴 (HBM share durability, materials moat permanence, base-die lock-in symmetry across vendors, Iran War supply-chain risk, Nvidia anchor concentration); sector note probability-weights bull case at 15%, weighted-expected multiple ≈ current trading level; kill trigger = Samsung >35% Nvidia Rubin allocation in either Q3 OR Q4 2026 earnings
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 3 memory cycle-trade; CUT Full 25%+→10-12% (L1 thesis intact but binary Samsung Rubin HBM4 allocation kill trigger + stress test 5🔴 argue against 25%+ binary exposure)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: SemiAnalysis "Memory Mania": structural ~7% DRAM deficit through 2027, HBM shortfall →9% by 2027, reverse-scaling 3x→4x bit penalty; commodity DRAM margins now ≥ HBM (Samsung milking commodity); HBM4 R200 first-12-mo ~60/30/0 SK Hynix/Samsung/Micron; Samsung ~30% sits at the →MEDIUM trigger
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: "CPUs are back": DRAM shortage now gates server-CPU allocation (demand-side tightness confirmation) + datacenter LPDDR demand leg (Grace/Vera/Venom LPDDR5X/SOCAMM/LPDDR6)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis "memory the next constraint": HBM ~3x→4x wafer/bit crowds out commodity DRAM; DDR margins now ≥ HBM-contracted (removes supply-side incentive to add HBM → 2027 HBM repricing higher); ~11 Gb/s HBM4 pin-speed gate (Micron lagging SK Hynix/Samsung); corroborates supercycle
- [[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]: Samsung HBM4 ~80% yield; UBS 2027 share path Samsung 41% vs SKH 39%
- [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]]: Kyber rack HBM4E \$/GB economics
- [[Research/2026-08-12 - 000660 SNDK - SK hynix Solidigm Dalian NAND Expansion - news]]: Solidigm Dalian +50k WSPM NAND expansion; possible minority listing
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]: Rubin Ultra 8-Hi despec / pin-speed vs capacity coordination
- [[Research/2026-08-11 - MU CXMT Apple DRAM Repricing Fourth Supplier - deep-dive]]: Apple testing CXMT: fourth-supplier procurement leverage
- [[Research/2026-07-23 - MU Shanaka Memory Queue Scarcity vs Rent - deep-dive]]: Queue framework: scarcity vs rent; price before physical response
- [[Research/2026-08-01 - MU SKHY PhotonCap Compute Short Memory Long - deep-dive]]: Compute-short/memory-long; SKH CEO 2027 worst supply year framing
- [[Research/2026-08-12 - 6857 000660 BESI - HBM 3D Assembly Test Yield - news]]: HBM4/5 hybrid bonding + test/DFT ownership blur
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]
- [[Research/2026-08-12 - 000660 SNDK 285A - Nintendo Memory Cost Inflation - news]]
- [[Research/2026-08-12 - AMAT LRCX KLAC - SpaceX Terafab Off-Grid Power - news]]
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]
- [[Research/2026-08-13 - 000660 AMAT LRCX - SK hynix Yongin Y2 Cheongju M17 Fabs - news]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]
- [[Research/2026-08-13 - 000660 MU - Samsung zHBM 3D Memory Vision FMS 2026 - news]]
- [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]]
- [[Research/2026-08-13 - MU - DDR HBM Yield vs Samsung SK Hynix Deep Dive]]
- [[Research/2026-07-21 - TSM NVDA PhotonCap Kimi K3 MoE Memory Load - deep-dive]]
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]
- [[Research/2026-08-01 - META MU SKHY IA SALP Unwind Market Memo - deep-dive]]
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]

- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]
- [[Research/2026-08-14 - 000660 - SK hynix Indiana 3.9B Packaging Groundbreaking - news]]
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]
- [[Research/2026-08-14 - 000660 - SK Group Governance and Minority Cashflow Risk - deep-dive]]: SK Group control pyramid (Chey→SK Inc→SK Square→Hynix); ~1% family economics vs board control; golden-dividend-pipeline + $500B group–Nvidia deal + ₩738.4B intragroup transfer as minority-cashflow-diversion vectors; §382-3 / ring-fenced SK On / 50%-FCF pro-rata returns as mitigants
- [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]]: [1×] ZDNet/Wccftech: Samsung eyeing NRD-K Line 2 as 2nm HBM base-die send-fab (2H28) for HBM5/custom HBM to NVIDIA: Insight #1 U-shape capacity-option tell, no trigger fires
- [[Research/2026-08-15 - 000660 - CXMT Most Valuable China Chipmaker - news]]: CXMT $540.5B LSEG / #24 globally; $8.6B IPO; Nomura ~18% DRAM production share by end-2028 (vs Insight #4 ~15%); no qualified HBM
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: OCP HBF spec published (~3 Aug); Meta joined; H2 2026 OCP-spec catalyst landed. HIGH/LOW/CLOSE remain Rubin/CXMT/Namics: HBF does not fire them
- [[Research/2026-08-15 - 000660 - Stress Test]]: $720B / Indiana 2028 supply-response clock; deepen Industry Context
- [[Research/2026-08-18 - SPCX - 10GW Datacenter Pipeline Feasibility - deep-dive]]: SPCX 10GW HBM pull-through: terrestrial base case 4–6GW YE27 (incremental HBM4), orbital ~0 pre-2029; feasibility-gated, not a near-term allocation print
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: HBC mix-shift is memory-oligopoly-neutral; HBF teaser only; Rubin/Namics/CXMT handles no-touch
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: Q4 evidence-touched toward Google/Meta path, not answered
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: Rubin Ultra 8-Hi working spec; stack-height premium timing contested
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: Avicena Series B + Nature Electronics review = standards-layer, not 2027 EPS
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: CMM-Ax is Structera A CXL-PNM (validation, no production customer); not an HBM-allocation print; no three-party NVIDIA–SK hynix–Marvell program; HIGH/LOW/CLOSE no-touch

- [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]]: custom base die (Samsung 1c+4nm in-house) + HB erasure of MR-MUF — supports Insight #2 terminal claim; 775 µm / 16-Hi restated — HIGH/LOW/CLOSE no-touch
- [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]]: 2014 permeating-interposer + Indiana ~₩5.9T packaging/R&D colour; announcement-volume ≠ research intensity — no 2026 EPS; HIGH/LOW/CLOSE no-touch
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: Jason TC-NCF-in-HBM4 aside contradicts current-process MR-MUF language — do not silently merge vs Viks; HBF 25x α is SNDK's problem — HIGH/LOW/CLOSE no-touch
- [[Research/2026-08-27 - 000660 - SK hynix HBM4 12-Hi MP 16-Hi Qual - news]]: Hot Chips 12-Hi MP / 16-Hi customer qual; hybrid bonding for 20-Hi+
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: NVIDIA NVHBM unnamed memory partners; architecture remap of the base die
- [[Research/2026-08-27 - AVGO NVDA 000660 - OpenAI Jalapeno ASIC Hot Chips - news]]: Jalapeño 216 GiB HBM4/package; supplier unnamed
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]]: MU $22B SCA deposits; CEO tightness through 2028
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: DRAM+NAND 68% of CSP capex by 2027 (TrendForce)
- [[Research/2026-08-27 - NVDA - Q2 FY27 Earnings Vera Rubin Production - earnings]]: NVIDIA restates multiyear SK hynix memory partnership; Rubin full production
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: CPO track stays off the HBF line; HBM is layer 2 on the 19-layer map
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: CXL/NAND-tier companion to Day-1 HBF pass; not HBM bandwidth news
- [[Research/2026-08-29 - 000660 - Indiana HBM Packaging Groundbreaking H2 2029 - news]]: Official Indiana groundbreaking >$4B; cleanroom Oct 2028 / H2 2029 MP; wafers still Korea
- [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]: Samsung 8-Hi NVHBM path is a mix-shift / competitive signal; unverified
- [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]]: Kwak: shortage through end-2030 then balance not collapse; custom mix; Solidigm IPO not withdrawn; Kioxia stake open
- [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]: 64GB DDR5 kit $1118 (+485%); HBM/server wafers starve client DIMMs; tightness into 2027-28
- [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Phase 2 may drop DC carve-outs; Indiana >$4B as Lutnick quota relief, not 2026-27 bits
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Indiana 2029 output / shortage through 2030; CXMT H1 scale print

- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Samsung 70% memory capacity booked through 2031; HBM3E spot ~5× LTA; S5 foundry conversion considering
- [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]]

- [[Research/2026-09-02 - NVDA 000660 - Rubin CPX Revived With HBM4 - news]]: Kuo — Rubin CPX revived 1Q27 with 168 GB HBM4 (not GDDR7); standalone MGX ETL 1:1 with NVL72
- [[Research/2026-09-02 - 000660 - CXMT HBM3E Risk Production - news]]: CXMT HBM3E risk production (Tom's/The Information); domestic T-Head/Cambricon soak, not Western HBM4 share leak
- [[Research/2026-09-02 - 000660 285A - SK Hynix Japan Memory JV Feasibility - news]]: SK Hynix Japan memory JV feasibility study only (Chey power/water); no fab/partner/bits; Kioxia stake open

- [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]]: Samsung numbers HBM5 ~2x / +20% P/W / -20% Rth vs sampling HBM4E (~2028 MP, 2 nm base die); HCB applied to zHBM not 2028 HBM5; no Rubin split
- [[Research/2026-09-03 - 000660 - Hybrid Bonding Roadmap Examined - news]]: Logic HB already HVM; 16-Hi HBM4 stays MR-MUF after JEDEC 720 to 775 um; HB HBM debut HBM4E/HBM5. Do not overwrite 900 um. Kinex logic-weighted
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: HBM high scarcity→pricing-power score; 2027 bits +50–60% still short; price × GB/accelerator earnings path
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: CXMT HBM3E risk production / Alibaba testing; Vik China-not-near-term; Indiana packaging colour
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: Est. Nvidia HBM4 sweetheart ASP; SK Group GPU↔HBM barter; Samsung relative FCF path
- [[Research/2026-09-04 - 000660 - KEPCO 25T Won Power Bill Prepay Ask - news]]: KEPCO asks Samsung/SK Hynix to prepay ~25T won (~$18B) power bills — grid/prepay constraint on Korean memory fabs
- [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]]: Samsung HBM share to 33% Q2 — share gap vs SK Hynix narrows

- [[Research/2026-09-05 - 000660 SNDK 285A - TrendForce Enterprise SSD Revenue Doubles 37B 2Q26 - news]]: Top-5 eSSD revenue $37.59B (+103.6% QoQ); SKH Group >$8.63B with Solidigm QLC — Insight #5 NAND leg; not HBM/Rubin
- [[Research/2026-09-05 - 000660 - Micron HBM Capacity Toward 100k Wafers Month YE26 - news]]: MU HBM ~40–50k→~100k wpm YE26 + HBM4 mix↑ — Insight #1 capacity-race colour; not Rubin allocation

- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — TSMC near-term CapEx pause on HBM hybrid bonding (sticks microbumps; SoIC at 6 µm) hands Samsung/SK first HB-HBM window; Vik bearish HB-for-HBM (bandwidth > stack height)
- [[Research/2026-09-06 - 000660 - SK Hynix Wafer Purchases Jump 104pct QoQ HBM4 Stockpile - news]]: SKH Q2 wafer spend +104% QoQ vs Samsung conservative; Counterpoint HBM share 58%; industry colour >70% initial Vera Rubin HBM4; 1C 170–200k wpm end-Q1 2027
- [[Research/2026-09-06 - 000660 - Samsung SK Hynix AMEC China Tools After VEU Ends - news]]: VEU ended Dec 31 2025 → annual BIS licenses (2026 granted Dec 30); reported AMEC China-fab evaluation (firms deny) — durability downgrade, not active wafer disruption

- [[Research/2026-09-07 - 000660 - Washington 100pct Memory Tariff Threat Samsung SK Hynix - news]]: Lutnick up-to-100% memory-tariff threat; Indiana packaging≠DRAM front-end; Politico 2.5×/1.5× quota design
- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: YMTC parent CCSH STAR IPO inquiry ~$4.9B; YMTC ~14% NAND bits #3; Solidigm/Insight #5 share-context only
- [[Research/2026-09-07 - 000660 - NAURA 3D DRAM Etch CXMT 10pct Share - news]]: Counterpoint Q2 DRAM share SKH 25% (−4ppt) / CXMT 10%; NAURA IEEE 64-layer 3D DRAM etch paper (EUV-avoidance)

- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA Hot Chips — HBM de-spec (12→8/4-Hi) + Tanj roast vindicate High-Bandwidth Mistake; Samsung base-die D2D/controller-offload praised vs SKH packaging story; BESI HB-for-HBM liquidated in IA book; HBF niche still unsized — HIGH/LOW/CLOSE (Rubin/Namics/CXMT/Kinex) no-touch
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung SF4 50–60% on HBM4 base dies (~15k wpm); Q3 HBM4 rev >3× Q2; captive base-die vs SKH→TSMC
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: KB Securities — Samsung/SKH finished memory inventory <10 days; HBM4 ~3× wafer vs DDR; 2027 bit gap >10pp
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic $517B / ≥14.8GW decade compute lock; Amazon+Google 11GW majority ASIC; SpaceX ≤$45B; AVGO TPU seat
- [[Research/2026-09-08 - 285A SNDK - Apple NAND LTA Kioxia 3-5yr No Cap - news]]: Apple→Kioxia NAND LTA 3–5yr no price cap (unconfirmed); allocation-over-ASP; foldable iPhone supply colour

## Log

### 2026-04-23
- Initial thesis created. Conviction: medium — HBM supercycle extension through 2028 and HBF/Solidigm asymmetric options support long bias; Samsung HBM4 Rubin qualification and Gemini Incumbent Erosion path (62%→45% by 2030) cap conviction at medium pending Q3 2026 Rubin allocation disclosure. Q1 2026 earnings (same-day): $37.9B revenue, 72% operating margin, 57% HBM share. Kill trigger: Samsung HBM4 captures >35% Rubin allocation H2 2026.
- Wikilink cleanup: Related Research — `[[Research/2026-04-16 - NAND Sector Key Questions Deep Dive]]` → `[[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]]` (actual filename includes ` - deep-dive` suffix); `[[Theses/TSM - TSMC]]` → `[[Theses/TSM - Taiwan Semiconductor]]` (actual thesis filename uses full brand).

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Added new Risk #8 — Japanese PR/BARC/HBM-adhesive supply chain exposure via Iran War naphtha disruption; adds unmodeled 2026 HBM supply risk distinct from Taiwan tail. Conviction directionally weaker on 2026 HBM revenue ($30B est); unchanged on 2027-2028 longer-arc thesis.
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: DRAM prices "double or triple" from current + true incremental supply not until 2028 — directly strengthens HBM supercycle extension Bull Case pillar #2. Conviction strengthened on pricing durability; unchanged on 5-year thesis.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: 1T-parameter dense-model "entry ticket" + research-bucket = 3x pre-train compute directly raise HBM demand floor through 2028; pre-training-not-dead empirical refutation from frontier-lab insider strengthens HBM supercycle extension Bull Case pillar #2. Conviction unchanged — reinforces but does not move 5-year thesis.

### 2026-05-11 (/sync)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: JEDEC HBM4 720→775→900µm height relaxation extends MR-MUF runway 1-2 years (carries HBM5 first-gen 20-Hi 2028-2029 before hybrid bonding architecturally mandatory at 24-Hi); Namics EMC exclusivity is the materials moat — contract renewal added as Risk #10 and HIGH-conviction trigger #4; Bull Case pillar #2 strengthened on materials-moat reinforcement; Bear Case pillar #3 timeline pushed 1 year later (Samsung leap-frog window 2029-2030 not 2027-2028); Industry Context HBM4 Rubin allocation confirmed ~70/30/0 SK Hynix/Samsung/Micron; Mar 2026 BESI Kinex order reclassified as logic-line/2nm primary (dual-use for HBM5 hybrid bonding, not direct HBM5 qual). Conviction directionally strengthened on 2026-2028 earnings durability; unchanged on 2030 terminal-share trajectory.
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Outstanding Q2 partial resolution — JEDEC height cushion + Kinex-logic-line reclassification narrows MR-MUF vs hybrid-bonding transition uncertainty; remaining open question is SK Hynix hybrid-bonding ramp velocity for HBM5+ 24-Hi (2029+).

### 2026-05-22
- Stress test [[Research/2026-05-22 - 000660 - Stress Test]]: materials moat (Namics EMC) is in active renegotiation while Samsung passed Vera Rubin qualification "best scores" and HBM share already eroded 62%→57% in 12mo, 5/10 assumptions rated 🔴 — conviction weakened: reassess pending Q3 2026 Rubin allocation disclosure and Namics contract resolution.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-05-24
- Retro insight: 1w retrospective — **largest narrative-price gap in the portfolio**: stock stayed near ATH (~1,995,000 KRW) while May 22 stress test flagged 5🔴/5🟡/0🟢 ("low conviction with optionality"); inverted-bear classification (×1.5 gap weighting) — vault weakened, price has not reflected. Resolution path is OR-gated: Samsung >35% Rubin allocation Q3 OR Q4 2026 earnings is the kill trigger; SK Hynix Jul 29 own earnings + Samsung late-July Q2 are the catalyst window. Read together with the manual medium→high (Live Portfolio alignment): the position is held but the analytical case is now binary-anchored, not directionally positive. Watch Namics liquid-EMC renewal and Japanese photo-materials disruption as secondary triggers. [[Research/2026-05-24 - Retrospective 1w - Synthesis]] [[Research/2026-05-22 - 000660 - Stress Test]]

### 2026-05-24 (/sync all)
- [[Research/2026-05-23 - Iran-US Peace Deal Polymarket Signal Deterioration - web-clip]]: Marginal indirect-negative — extended Scenario A keeps Japanese naphtha → PGMEA/photo-materials transmission chain in months-to-year rebuild zone; reinforces 2026-04-24 Risk #8 (Japanese PR/BARC/HBM-adhesive supply exposure). Tertiary trigger alongside Samsung Rubin allocation + Namics EMC contract binary watchlist. Conviction unchanged (high).

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags CUT to 10-12% (cycle position + binary Q3/Q4 2026 Samsung Rubin HBM4 allocation kill trigger; largest narrative-price gap in book) — sizing call; conviction unchanged (high), L1 thesis plays out without 25%+ binary exposure.

### 2026-06-01 (/sync)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: SemiAnalysis quantifies ~7% structural DRAM deficit through 2027 + commodity margins now ≥ HBM (Samsung milking commodity) — reinforces supply tightness; conviction unchanged (high), but Samsung ~30% R200 HBM share sits AT the →MEDIUM trigger (watch Q3/Q4 Rubin allocation).

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: SemiAnalysis "CPUs are back" — DRAM shortage now gates *server-CPU* allocation ("prioritized to those who can prove secure memory supply"), demand-side confirmation of structural tightness; datacenter LPDDR adoption (Grace LPDDR5X / Vera SOCAMM / ARM Venom LPDDR6) adds a server-LPDDR demand leg beyond HBM + commodity DDR5. Reinforces supercycle; conviction unchanged (high).

### 2026-06-03 (/sync)
- [[Research/2026-06-03 - AI Value Capture and GPU Rental Economics - deep-dive]]: SOCAMM/LPDDR tightness reinforces the DRAM supercycle (memory the "tightest constraint"; Nvidia 3-yr LTAs), but Nvidia captures the SOCAMM ~60% system markup — memory-vendor upside is volume/ASP, not the system rent. Conviction unchanged (high), nuance on who captures the value.

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: Silicon-shortage memory leg corroborates the supercycle — HBM 3x→4x wafer/bit crowd-out + the DDR-margin-≥-HBM reversal (removes the supply-side incentive to convert capacity → customers must pay above current contracts for incremental HBM, visible in 2027 negotiations) + ~11 Gb/s HBM4 pin-speed gate with Micron lagging. Consistent with the 05-31 "Memory Mania" framing already integrated; the 2027-repricing-higher dynamic is a forward pricing-power positive. Conviction unchanged (high).

### 2026-07-10
- Mental models pass: batch-4 evidence sweep populated ## Mental Models — L1 contracted-DRAM re-rate confirmed (LTAs 3-5yr, price caps removed), but role reversal found: SKH throttling HBM4 for 90%-margin DDR5, ceding 2026 HBM4 shipment parity to Samsung; CXMT insulation claim dead (HBM3 samples at Huawei); Namics renewal = most under-watched falsifier; bear axis rotated to multiple/positioning (-30% off ATH, $1T cap, $29.4B ADR trading today) — conviction unchanged (high); Jul 29 Q2 print.

### 2026-07-11
- Status change: conviction high → medium — vault-wide multi-agent valuation scoreboard: ~6x forward earnings embeds true-cyclical mean reversion, but Q3 DRAM contract price growth is decelerating (~60%→13-18% QoQ) while Samsung HBM4 ships at scale and record capex lands — the pricing second derivative has already turned against the bull case even as the multiple stays cheap. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-status 2026-07-11-063211)]]

### 2026-07-12
- Numbers refresh: 1 metric updated, 1 material. FCF Yield ~6%→~3% (higher 2026 capex suppressing yield). Market Cap left unedited — FMP raw figure appears denominated in KRW (unconverted), not USD; skipped rather than fabricate an FX rate. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-numbers 20260712-173508)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 0 metrics changed — FCF Yield 2.68% rounds to the same displayed ~3%; all other mapped rows unchanged. Market Cap re-skipped: fmp_symbol resolves an obvious KRW/USD unit mismatch (~1,544T vs $587.6B), not a genuine correction. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-numbers 20260712-183936)]]

### 2026-07-17
- Metrics synced: 4 clusters (Market Cap $587.6B→~$1.03T, P/E 13x→~19.7x, EV/EBITDA 8x→~16.3x, sell-side target KRW1.43M→~KRW3.4M) reconciled across Summary + Key Non-Consensus Insights #5, all via web (stockanalysis.com + TradingView/MarketScreener, 2026-07-16) — notable: the Solidigm sum-of-parts re-rating case (8x→10-11x fair value) has already played out and overshot to ~16.3x actual. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-deepen-metrics-sync 2026-07-17-002434)]]

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: TSMC HPC 66% of revenue (+20% QoQ) + packaging at 10-20% of a $60-64B capex tracks HBM unit volume; NVDA confirmed first HBM4 customer with Hynix reportedly ~70% of orders (Samsung still awaiting a volume order) — conviction unchanged (medium); HBM4 leadership corroborated from the demand side.

### 2026-08-12
- [[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]: Samsung HBM4 ~80% golden yield + UBS 2027 share flip path — conviction unchanged (medium) but **weakened on share-durability leg**; kill-trigger watch window live.
- [[Research/2026-07-23 - MU Shanaka Memory Queue Scarcity vs Rent - deep-dive]] / PhotonCap memory-long: queue/scarcity framing supports L1 contracted markets while Samsung catch-up contests winner-take-most — conviction unchanged (medium).
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]: Alphabet 2026 capex $195–205B + sell-the-guide regime — order-book constructive for HBM but multiple risk elevated; conviction unchanged (high).
- [[Research/2026-08-12 - 000660 SNDK 285A - Nintendo Memory Cost Inflation - news]]: Nintendo memory cost inflation corroborates broader tightness beyond HBM — constructive for DRAM pricing power; conviction unchanged.
- [[Research/2026-08-12 - AMAT LRCX KLAC - SpaceX Terafab Off-Grid Power - news]]: Terafab off-grid aspirational capacity is optional future foundry/customer ecosystem noise — not near-term HBM thesis change; conviction unchanged.
- [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]: CoWoS near-balance may shift binding constraint toward HBM/assembly yield — supports memory as residual governor; conviction unchanged.
- [[Research/2026-08-10 - Semis Polysilicon Section 232 Upstream Security - deep-dive]]: Polysilicon Section 232 — upstream policy risk for memory supply chain; conviction unchanged.
- [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]]: Kyber HBM4E rack $/GB + LPDDR share — memory residual governor as CoWoS balances; conviction unchanged (medium).
- [[Research/2026-08-11 - MU CXMT Apple DRAM Repricing Fourth Supplier - deep-dive]]: Apple testing CXMT as fourth supplier — procurement leverage vs contracted DRAM rents; conviction unchanged (medium).

### 2026-08-13
- [[Research/2026-08-13 - 000660 AMAT LRCX - SK hynix Yongin Y2 Cheongju M17 Fabs - news]]: Board KRW 54T Y2 (Jun 2029 CR) + M17 (Dec 2028 CR) — demand-visibility bull, 2028–29 bit-supply risk; WFE pull — conviction unchanged (medium).
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon 2026 capex ~$220B, named driver higher memory costs; AWS constrained into 2028 — HBM/DRAM demand corroboration — conviction unchanged (medium).
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]: MI455X 12-stack HBM4 on TSMC N2 — incremental HBM4 stack demand — conviction unchanged (medium).
- [[Research/2026-08-13 - 000660 MU - Samsung zHBM 3D Memory Vision FMS 2026 - news]]: Samsung zHBM (memory-on-accelerator) is a roadmap end-run, not a Rubin-allocation print — no production silicon/timeline — conviction unchanged (medium).
- [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]]: CXMT is a near-term price-taker, not a 2026 glut; walled Chinese demand + cycle-turn export risk are the deferred vectors — conviction unchanged (medium).
- [[Research/2026-08-13 - MU - DDR HBM Yield vs Samsung SK Hynix Deep Dive]]: Samsung HBM4 ~80% = SKH ~80%; yield parity removes MU's excuse, does not fill SKH's Rubin slot — conviction unchanged (medium).
### 2026-08-14
- [[Research/2026-07-21 - TSM NVDA PhotonCap Kimi K3 MoE Memory Load - deep-dive]]: MoE resident-set keeps HBM intensity up — not a Samsung>35% print — conviction unchanged (medium).
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]: HBM4 as decode constraint — vendor mix unprinted — conviction unchanged (medium).
- [[Research/2026-08-01 - META MU SKHY IA SALP Unwind Market Memo - deep-dive]]: IA Samsung base-die preference vs SKH winner-take-most — hypothesis, not Q3 allocation — conviction unchanged (medium).
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]: leftover-HBM path — do not read as HBM-dead — conviction unchanged (medium).
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]: L3 memory rent hypothesized — L1 less-cyclical DRAM still a hypothesis — conviction unchanged (medium).
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]: 8-Hi despec is stack-count × take-up, not GB/GPU; SKH still layer-renter on NVDA design — conviction unchanged (medium).
- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]: CNBC Yongin tour $720B / Counterpoint Q1 HBM 58% / Nvidia $500B SK Group supply+co-dev — 58% is market share not Rubin allocation; → HIGH unfired — conviction unchanged (medium).
- [[Research/2026-08-14 - 000660 - SK hynix Indiana 3.9B Packaging Groundbreaking - news]]: Aug 27 West Lafayette $3.87B HBM packaging groundbreaking; MP 2H28; CHIPS $450M+$500M — not 2026 bits — conviction unchanged (medium).
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]: SanDisk first HBF die tape-out; 2027 samples; SKH MoU — Insight #3 option, not a revenue line — conviction unchanged (medium).
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]: YMTC #3 NAND shipments 14% Q2; CXMT DRAM 7%; Dalian recap — not CXMT-qualified-HBM CLOSE — conviction unchanged (medium).

### 2026-08-14 (/deepen)
- Deepened Risks: added SK Group governance risk cluster (#12-13) + control-pyramid map — family holds ~1% of Hynix economics but controls the board (Chey→SK Inc→SK Square→Hynix); golden-dividend-pipeline + ₩738.4B intragroup transfer + $500B group–Nvidia deal are the diversion vectors, bounded by §382-3 / ring-fenced SK On rescue / 50%-FCF pro-rata returns. Conviction unchanged (medium) — reframes the Korea-discount leg as partly a rational wedge price, not a pure spring-loaded re-rate. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-deepen 2026-08-14-162638)]]

### 2026-08-15
- [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]]: Samsung repurposing Giheung NRD-K Line 2 → 2nm HBM base-die send-fab (2H28) for HBM5/custom HBM to NVIDIA; [1×] ZDNet-via-Wccftech, no PO — Insight #1 capacity-option tell, no LOW/CLOSE trigger fires — conviction unchanged (medium).
- [[Research/2026-08-15 - 000660 - CXMT Most Valuable China Chipmaker - news]]: $540.5B / Nomura ~18% production share by end-2028 challenges Insight #4 scale timing, not HBM-insulation; CLOSE (qualified HBM + Samsung HBM5 yield) unfired — conviction unchanged (medium).
- Metrics synced: 24 figures updated across 9 sections (FMP primary; web: SK hynix IR, stockanalysis.com, CNBC/Investing). Q2 record ₩60.5T OP missed ₩64T consensus — drawdown extended to -45% from ATH (₩1,645,000, ~$827B cap) while trailing EV/EBITDA compressed 16.3x→6.9x on supercycle earnings rolling into the TTM base. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: first OCP HBF spec + Meta membership — Insight #3 optionality de-risked on process/standard, not a Rubin allocation or Namics print; H2 2026 OCP-spec catalyst landed — conviction unchanged (medium).
- [[Research/2026-08-15 - 000660 - Stress Test]]: $720B / Indiana 2028 supply-response vs LTA-cycle class; deepen Industry Context — conviction unchanged (medium).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit; Gate 2 only partial (HBM priced, HBF/Indiana not) and 0.0% CEO ownership vs OP-linked PS. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: HBC is a customer routing around the cube, not a Samsung-Rubin print; memory oligopoly neutral-to-bullish on the mix-shift — HIGH/LOW/CLOSE unfired — conviction unchanged (medium).
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: Q4 (hyperscaler production by 2027) evidence-touched toward Google/Meta, not answered — conviction unchanged (medium).
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: 8-Hi life would flip the near-term competitive axis from 12-Hi/16-Hi qualification to yield/capacity; HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: fifteen-month Avicena/CPO track is standards-layer money, not a price-target move — do not merge into Insight #3 HBF — conviction unchanged (medium).
- ⚡ Trigger hit: none fired. Flag-only.
### 2026-08-22
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: CMM-Ax is a CXL-PNM co-dev (Structera A + SK hynix memory/software), not a Rubin/HBM-share datapoint; no three-party program; HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).

### 2026-08-25
- [[Macro & Technology/AI Supply-Demand Considerations to 2030]]: token-supply cap ≈ HBM-bit growth (+50-60% 2027, still short of demand) × fleet efficiency; Samsung Rubin HBM4 share (25-30%) is the erosion vector to the winner-take-most rent, HBM4 contract pricing ~2x into 2027 — reinforces the memory-gate rent — conviction unchanged (medium).

### 2026-08-27
- [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]]: Viks confirms HB erases MR-MUF and Samsung owns the 4nm base-die axis; supports Insight #2 terminal half, no Rubin/Namics print — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: Jason's "TC-NCF in HBM4 now" contradicts the current-process MR-MUF table — flag, do not silently overwrite vs same-week Viks slides — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]]: optical ranking is announcement-volume; Indiana ~₩5.9T is packaging/system-architecture budget already pointed at — no 2026 EPS — conviction unchanged (medium).
- [[Research/2026-08-27 - 000660 - SK hynix HBM4 12-Hi MP 16-Hi Qual - news]]: 12-Hi HBM4 MP + 16-Hi qual confirmed; HB for 20-Hi+; supports Insight #2 / Q2 vs Jason TC-NCF aside — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: NVHBM unnamed 'multiple memory providers' — architecture axis, not a Rubin-share print — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]]: peer-CEO $22B take-or-pay + 2028 tightness supports L1 contracted-scarcity — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: TrendForce 47%→68% CSP-capex share + HBM4 0% QoQ through 4Q26F vs Goldman 2026 oversupply — Q5 flag, not a trigger — conviction unchanged (medium).

### 2026-08-28
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]: TrendForce 68% memory CSP HW capex + Bloomberg NVIDIA >15% early-2027 server hike (memory-driven) — ASP pass-through — conviction unchanged
- [[Research/2026-08-28 - 000660 - SK Hynix HBM4E MR-MUF HBM5 Hybrid Bonding - news]]: Hot Chips: HBM4E stays MR-MUF; hybrid bonding earliest HBM5 (~2029–30); 775µm height / 16-Hi ~50µm — process continuity — conviction unchanged
- [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]: NVHBM moves controller into HBM base die; Annapurna first collaborator / Trainium4 Fusion — Fusion lock-in around XPUs — conviction unchanged
- [[Research/2026-08-28 - NVDA NBIS MRVL 000660 - AWS 2M GPUs NVHBM Vera Expansion - news]]: AWS plans 2M additional NVIDIA GPUs 2027–28 (Rubin/Blackwell Ultra) plus NVHBM on Trainium4 / Vera / 100k IL6 gov — demand expand not substitute — conviction unchanged

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Layer 2 vs layer 19 hygiene (do not merge CPO/HBF into HBM); map is coverage taxonomy, not a Rubin-share / Namics / CXMT print — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: XCENA MX1 CXL near-memory is a NAND-tier companion to the Day-1 HBF realism pass, not HBM bandwidth / Rubin-share news — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-29 - 000660 - Indiana HBM Packaging Groundbreaking H2 2029 - news]]: Official groundbreaking firms >$4B West Lafayette packaging/test/R&D; cleanroom by Oct 2028 and next-gen HBM MP in H2 2029 (~1yr slip vs 14 Aug Herald 2H28); Korea wafers shipped for back-end; ~1,000 site / ~7,000 claimed jobs — does not loosen 2026–27 HBM bits — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]: Unverified SEDaily: Nvidia asked Samsung for 8-Hi HBM4E at 17–18 Gbps for NVHBM (sample baseline 14.4 vs SammyFans 16 Gbps conflict); Rubin Ultra 72→576 absorbs lost per-GPU bits — Insight #1/#2 mix-shift or industry-wide 8-Hi validation; LOW (Samsung >35% of first two Rubin quarters) unfired — conviction unchanged (medium).

### 2026-08-30
- [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]]: Kwak: shortage through end-2030 then balance not collapse; custom mix damps boom-bust; Solidigm IPO not withdrawn; Kioxia stake open as largest holder — Q5 Goldman 2026 glut unretired — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]: 64GB DDR5 kit $1,118 (+485%); HBM/server wafers starve client DIMMs; IDC/TF/Samsung tightness into 2027-28 — L1 mix-plus-scarcity, not Rubin share — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Phase 2 may drop DC carve-outs and tax servers; Indiana >$4B as Lutnick quota relief, not 2026-27 bits (HBM4E MP H2 2029) — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-30 - Token Efficiency Workload Hurdle - synthesis]]: 6B-active mix shift cuts FLOPs/job but MoE/KV still pulls HBM; concurrent-session jump is HBM-positive if on-box — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).

### 2026-09-01
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Indiana groundbreaking 27 Aug (~$4B, Purdue); output dated 2029 and shortage through 2030 (Kwak) — same clock as [[Research/2026-08-29 - 000660 - Indiana HBM Packaging Groundbreaking H2 2029 - news]]; CXMT H1 +873% / ¥77B profit is scale colour for Insight #4, not qualified-HBM CLOSE — conviction unchanged (medium).
- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: SEDaily via Wccftech: Samsung books 70% of memory capacity into LTAs as far as 2031 (MSFT/NVDA/GOOG named); 36GB HBM3E spot ₩2.87M vs LTA ₩500–700k (~5×) [1×: SEDaily]. Supports L1 contracted-markets; challenges Q5 on duration not 2026 ASP; Insight #1 dual-source pressure without LOW fire (no Rubin split). S5 foundry→memory and unnamed Japan JV are considering/interested, not 2026–27 bits — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).

### 2026-09-02
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: P/E (TTM) ~7.2x→~7.0x. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-numbers 20260902-215326)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-numbers 20260902-214829)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-numbers 20260902-213754)]]
- Numbers refresh: 2 metrics updated, 1 material. Largest Δ: Market Cap ~$827B→~$1144996B. Snapshot: [[_Archive/Snapshots/000660 - SK Hynix (pre-numbers 20260902-213042)]]
- [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]]: Two-sided — NVHBM can normalize bespoke base-die lock; MoL/3D Stacked DRAM on Logic + TSMC path is where switching cost re-forms — no triggers — conviction unchanged (medium).
- [[Research/2026-09-02 - NVDA 000660 - Rubin CPX Revived With HBM4 - news]]: Revived CPX consumes HBM4 (168 GB/GPU) vs prior GDDR7 design — incremental HBM4 wafer pull into 1Q27 if Kuo holds; not a share-split print — conviction unchanged (medium).
- [[Research/2026-09-02 - 000660 - CXMT HBM3E Risk Production - news]]: CXMT HBM3E risk production; one gen behind HBM4 MP incumbents; evaluators Alibaba T-Head/Cambricon — domestic soak not Rubin share leak; CLOSE unfired — conviction unchanged (medium).
- [[Research/2026-09-02 - 000660 285A - SK Hynix Japan Memory JV Feasibility - news]]: Japan memory JV is feasibility/site scout (power+water), one of several options — not 2026–27 bits; Kioxia indirect stake / co-develop language continuous with 30 Aug note — conviction unchanged (medium).

### 2026-09-03
- [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]]: Samsung numbers HBM5 at ~2x / +20% P/W / -20% Rth vs sampling HBM4E (~2028 MP, 2 nm in-house base die); HCB/multi-wafer applied to zHBM not 2028 HBM5; no Rubin split — conviction unchanged (medium).
- [[Research/2026-09-03 - 000660 - Hybrid Bonding Roadmap Examined - news]]: Tom's: logic HB already HVM; 16-Hi HBM4 stays MR-MUF after JEDEC 720 to 775 um; HB HBM debut HBM4E/HBM5. Do not overwrite 900 um. Jason TC-NCF still one-source. HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: HBM scores high on scarcity→pricing-power filters; earnings amplify if price and GB/accelerator rise together through 2027 bit tightness — conviction unchanged (medium).
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: CXMT HBM3E risk production + Alibaba testing; Vik: China not near-term HBM threat (custom base-die widens gap) — domestic-soak, not Rubin share leak; CLOSE/HIGH/LOW no-touch — conviction unchanged (medium).
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: Est. Nvidia HBM4 sweetheart ~$3.0–3.3/Gb (~70% YoY) vs peers steeper; group GPU↔HBM barter can spend pricing power — different FCF haircut mechanism; LOW unfired — conviction unchanged (medium).
- [[Research/2026-09-04 - 000660 - KEPCO 25T Won Power Bill Prepay Ask - news]]: KEPCO asks Samsung/SK Hynix to prepay ~25T won (~$18B) power bills to fund Korean chip-grid — working-capital / energisation friction on Yongin–Cheongju path, not HBM demand destroy — conviction unchanged (medium).
- [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]]: Samsung HBM share jumps to 33% Q2 (SEDaily) narrowing vs SK Hynix leadership — share-mix watch into HBM4, not a volume cliff — conviction unchanged (medium).

### 2026-09-05
- [[Research/2026-09-05 - 000660 SNDK 285A - TrendForce Enterprise SSD Revenue Doubles 37B 2Q26 - news]]: TrendForce top-5 eSSD $37.59B (+103.6% QoQ); SKH Group >$8.63B / Solidigm ultra-high-capacity QLC named — supports Insight #5 AI-storage leg; HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-09-05 - 000660 - Micron HBM Capacity Toward 100k Wafers Month YE26 - news]]: ETNews/TrendForce: Micron HBM toward ~100k wpm YE26 (~60k add) with HBM4 mix→~50%; capacity≠allocation — Insight #1 share-defense watch beside Samsung 33% Q2; triggers unfired — conviction unchanged (medium).

### 2026-09-06
- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — TSMC HBM HB CapEx pause + Vik bandwidth-over-capacity bearishness supports vault HB split (logic ahead; HBM delayed); Samsung zHBM/HBM5 HB without ship date — competitive colour not Rubin print — conviction unchanged (medium).
- [[Research/2026-09-06 - 000660 - SK Hynix Wafer Purchases Jump 104pct QoQ HBM4 Stockpile - news]]: Digitimes — SKH wafer procurement +104% QoQ locking HBM4 materials; Samsung conservative; >70% initial Rubin HBM4 colour + 1C lift to 170–200k wpm end-Q1 2027; HIGH/LOW no-touch — conviction unchanged (medium).
- [[Research/2026-09-06 - 000660 - Samsung SK Hynix AMEC China Tools After VEU Ends - news]]: Tech Insider — VEU→annual licensing for Wuxi/Dalian/Xi'an; AMEC evaluation reported/denied; 2026 licenses in hand — China-fab tool-access durability risk, not HBM4 cut — triggers no-touch — conviction unchanged (medium).

### 2026-09-07
- [[Research/2026-09-07 - 000660 - Washington 100pct Memory Tariff Threat Samsung SK Hynix - news]]: Lutnick/Startup Fortune+KH — up to 100% tariffs on memory not made in US; Indiana HBM packaging/R&D may not qualify if wafer-keyed; pass-through into tight DRAM — regulation axis, triggers unfired — conviction unchanged (medium).
- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: TechTimes — CCSH (YMTC parent) SSE first-round STAR inquiry for ~¥33.3B/~$4.9B IPO (list ~2027); YMTC ~14% NAND bits #3 / revenue #5; Insight #5 share-context only — CLOSE/HIGH/LOW no-touch — conviction unchanged (medium).
- [[Research/2026-09-07 - 000660 - NAURA 3D DRAM Etch CXMT 10pct Share - news]]: BigGo/Counterpoint — CXMT Q2 DRAM rev share 10% (+2ppt) with SKH 25% (−4ppt) attributed to CXMT; NAURA 64-layer SiGe etch paper unverified/no MP — Insight #1 timing compression; triggers unfired — conviction unchanged (medium).

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: De-spec + Tanj roast challenge Insight #2 process-moat read; Samsung base-die color favors recovery path not a HOLD swap; HB-for-HBM timing stress aligns Damnang 8-Hi life — triggers no-touch — conviction unchanged (medium).
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung SF4 50–60% HBM4 base dies captive; SKH outsources base die to TSMC — competitive architecture stress on Insight #2 — conviction unchanged (medium).
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: KB <10-day finished inventory + HBM4 ~3× wafer squeeze; SKH ~30% DRAM→HBM 2026 — pricing-power confirm, triggers no-touch — conviction unchanged (medium).
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic July supply agreements colour — SKH HBM4→Nvidia→Anthropic partner (foundry seat is Samsung) — pull-through not a foundry win — conviction unchanged (medium).
- [[Research/2026-09-08 - 285A SNDK - Apple NAND LTA Kioxia 3-5yr No Cap - news]]: Apple NAND LTA points at Kioxia (unconfirmed); SKH remains Apple NAND peer — allocation-cycle colour, not an SKH award — conviction unchanged (medium).

### 2026-09-09
- [[Research/2026-09-09 - 000660 - Samsung P5 Cleanroom Piping Phase One Active - news]]: Samsung P5 Phase 1 cleanroom piping under signed ₩148bn Hanyang ENG contract; RFE ~mid-2027 / mass-prod late-2028 — medium-term capacity overhang clock, not near-term share-leg →LOW — conviction unchanged
- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]: CXMT 10% global DRAM Q2; SKH share 39%→26% YoY while DRAM rev +214% YoY — mix-shift intact; HBM3E small-batch + T-Head/Cambricon testing is longer-dated China HBM risk — conviction unchanged
