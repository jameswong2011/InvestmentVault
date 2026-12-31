---
snapshot_of: "[[Sectors/DRAM & HBM Memory]]"
snapshot_date: 2026-12-31
snapshot_trigger: sync
snapshot_batch: sync-2026-12-31-165745
snapshot_publish: true
publish: false
date: 2026-12-09
tags: [sector, moc, DRAM, HBM, memory]
status: active
sector: DRAM & HBM Memory
---
> [!question] 2026-04-26 → Addressed 2026-04-27 [[pinned]]
>
> **Prompt:** *Does memory market structurally reset to a evergreen industry with minimal cyclicality underpinned by oligopolistic dynamics, rational pricing and capacity additions to harvest the demand boom from AI. The bull case argues that this happens due to sufficient consolidation to 3 players (can no longer drive out the incremental lowest share player), relative technological parity (no room for technological displacement by ramping capex and R&D), and ease of pricing coordination with only three players. This would drive a re-rating to 25x+ mid-cycle earnings on low teens growth. What is the upside to all memory names under this scenario. What might make this not play out.*
>
> **Response:** Bull case requires three independent structural changes to hold simultaneously (no fourth entrant breaking the triopoly, sustained Samsung capex discipline against share-defending temptation, sustained +30-40% YoY AI demand). Probability-weighted 60% base case / 25% partial reset (12-15x → +50-80%) / 15% full reset (25x → SK Hynix +210-310%, Samsung +50-110%, Micron +90-130%, Kioxia +120%); diagnostic test is two consecutive quarters of HBM ASP flat/rising while one vendor's share falls 5+pp — never observed in DRAM history, first testable window Q3-Q4 2026 on Rubin allocation data. Full analysis in §Cycle Dynamics & Game Theory → The Evergreen Reset Hypothesis — Bull Scenario and Break Conditions.
# DRAM & HBM Memory

## Active Theses
- [[Theses/000660 - SK Hynix]]: HBM triopoly leader whose lead is now contested (Counterpoint HBM revenue share 58% in 1Q26 → 50% in 2Q26, Samsung 21% → 33%; Bernstein's export model puts Samsung ahead on 3Q26 HBM revenue), while 3Q26 printed a sixth straight record at ₩104.6T revenue and an 80% operating margin with LTAs covering more than half of 2027–28 capacity; conviction medium, with the LOW trigger (Samsung >35% of Rubin allocation) still unprinted because Nvidia has disclosed no Rubin split
- Draft coverage, not active: [[Theses/MU - Micron Technology]] (draft, conviction low), the US-listed co-supplier with >75% of FY27 output committed and calendar-2027 HBM mostly under agreement

## Key Industry Questions

- **What does it take for triopoly pricing discipline to break?** The 2002-2007 DOJ cartel pleas disciplined the oligopoly rather than breaking it. Five tier-2 vendors then exited (Infineon, Elpida, Qimonda, ProMos, Nanya commodity), leaving the 3-vendor structure that prints simultaneous 60-80% op margins today. Cycle peaks of 1995, 2000, 2006, 2017 each broke for a different reason: capacity overshoot (1995, 2017), demand collapse (2000, 2008), or marginal-vendor desperation discount (2006). The unresolved question is which of these mechanisms triggers in the current cycle, and whether Samsung's record ₩84.4T 2026 capex (the April framing was $73B across the group) represents disciplined capacity-add or the seed of the next overshoot, a question sharpened by Samsung and SK hynix sitting on ₩329T of combined cash after ₩88T of 9M 2026 capex, so that 2028 restraint is a choice rather than a balance-sheet constraint.

- **Why does each cycle produce a different share leader?** Mostek (1980s) → Hitachi/NEC (1990s) → Samsung (2000-2024) → SK Hynix (2024) → contested (2026). Cycle leadership maps to which segment is the marginal-margin product: when commodity DRAM leads, the highest-volume scale player wins; when HBM leads, the highest-yield specialty player wins. The non-trivial question is whether the Q1 2026 inversion (DDR5 profitability surpassing HBM3E for the first time since 2024) signals a return to scale dominance (Samsung favored) or a one-quarter aberration before HBM4 reasserts (SK Hynix favored). The answer determines whether SK Hynix's 2024 #1 position is cyclical or structural. Three quarters on, the inversion has proved neither an aberration nor a clean return to scale: commodity DRAM held the margin lead through 3Q26 (Nanya 85.7% gross margin, UBS's Micron commodity estimate of 89-91% against 63-70% for HBM) and Samsung retook #1 in total DRAM revenue at 38%, which is the scale reading, while SK hynix's 2027 HBM re-strike and the decelerating commodity contract path close the gap from the HBM side in 2027, so the question has narrowed to which vendor holds the uncontracted 2028 commodity output when that gap reverses.

- **Is the 3:1 wafer penalty self-correcting or self-reinforcing?** Each 1pp shift of capacity from DDR5 to HBM tightens commodity DRAM by ~3pp of effective bit supply, raising commodity prices, suppressing demand destruction, and making the next 1pp HBM shift more attractive at the margin. The self-reinforcing case argues HBM share rises faster than Yole's 50%-by-2030 base. The self-correcting case argues hyperscalers absorb the price hike and shift workloads onto GPU architectures with lower HBM-per-FLOP (efficiency-driven memory dilution; TurboQuant March 2026 was the first signal). The unresolved diagnostic: does the marginal hyperscaler pay for memory or refactor to use less of it?

- **What is the kill mechanism on an HBM incumbent?** Samsung's 2024 HBM3E qualification miss was a thermal-and-noise issue at the stack level after MR-MUF integration; Samsung's individual die yield was competitive. SK Hynix's potential HBM5 stumble would not be on individual die quality either; it would be on 20-Hi hybrid bonding equipment maturity. **Incumbents in HBM lose at the integration boundary rather than at the die.** The diagnostic question for any vendor change is: at which integration step does the next failure happen, and which vendor's tooling and process IP is positioned for it?

- **Does foundry-base-die vendor lock-in compound, or does it reset every two GPU generations?** Consensus reads HBM4 custom base dies (TSMC 3nm for SK Hynix, Samsung 2nm internal, Micron TSMC custom logic) as creating sticky hyperscaler relationships: once an OpenAI Titan ASIC is built around Samsung 2nm HBM4, switching to SK Hynix on TSMC means full re-validation. The skeptical case: every GPU/ASIC generation re-opens base-die selection, and if Rubin Ultra (2027) or Feynman (2028) requires base-die specs that one vendor cannot meet, the lock-in resets. The question is the half-life of lock-in across architectural generations, not whether lock-in is real.

- **Does the Korean memory equity discount represent persistent governance risk or a clean re-rating opportunity?** SK Hynix at 5-8x P/E vs Micron at 11-14x P/E on equivalent 2026 earnings (April 2026 framing; on the 1 Dec 2026 Live Portfolio print SK hynix trades at ₩1,681,000, 7.3x LTM and 4.7x NTM P/E, so the discount persisted through a year in which the stock rose ~290%). Sell-side treats the 30-40% gap as a fixed Korean discount. Two precedents argue otherwise: the 2016-2017 KOSPI re-rating cycle (KOSPI 2x in 18 months on chaebol governance reform), and Kioxia's 2024 IPO at $5B re-rated to $17B+ by April 2026 on memory normalization. The question is whether multiple expansion is the asymmetric driver vs earnings revision; if so, downside is bounded by earnings power and upside is multiplicative. **Vault answer (2026-08-14 governance deep-dive): both.** A rational wedge-price component (SK Group control pyramid, ~1% family economics vs board control) sits underneath the spring-loaded mispriced component; the discount closes only partially and only on minority-fair structural simplification. See §Investor Heuristics #9.

- **Is the consumer the shock absorber or the transmission channel?** (added 2026-11-01) Suppliers now say on the record that PC and mobile units will fall on memory cost (SK hynix CFO) and Intel plans industry PC units −12% in 2026 and −10% in 2027 with client revenue down >20% QoQ ([[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]], [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]). The bull reading is reallocation: wafers move to HBM/server, price is set by AI attach ("priced for the value attached to AI nodes"), and consumer volume absorbs the shock. The bear reading is transmission: client bit demand shrinks, the 2027 DRAM bit-growth call (mid-20s %) proves too high, and the ~half of 2027–28 output that is unsigned or market-band-priced reprices first. Test: client vs server contract-price spread and 4Q26/1Q27 PC OEM memory-config cuts.

---

## Industry History

### Genesis (1966-1980): The American Era

DRAM was invented at IBM (Robert Dennard, 1966). Intel's 1024-bit 1103 launched the commodity-DRAM market in 1970 at 1¢/bit, the price point that displaced magnetic core memory and made silicon main memory economical. **Mostek**, founded 1969 by ex-TI engineers, invented address multiplexing with the MK4096 (1973), which fit a 4Kb DRAM into a 16-pin DIP. By the late 1970s Mostek held 85% global DRAM share. Intel, TI, and Mostek collectively dominated through the 64Kb generation.

### Japanese Conquest (1980-1991): Loss of US Leadership

Japanese conglomerates (Hitachi, NEC, Toshiba, Mitsubishi, Fujitsu) entered aggressively at the 64Kb node with manufacturing-scale strategies. Intel exited DRAM in 1985 under Andy Grove ("we don't have a memory company"), the most consequential strategic exit in semiconductor history. By 1986 most US DRAM producers (including Mostek, acquired by United Technologies then Thomson SA) had withdrawn. Japanese share peaked at >75% of global DRAM in 1988. The US Semiconductor Trade Agreement (1986) imposed price floors, ironically benefiting Korean entrants by establishing a global pricing cushion.

### Korean Ascent (1983-2002): Samsung's Industrial Industrial Triumph

**Samsung Semiconductor** (founded 1978, transferred Sharp/Micron technology in 1983) shipped Korea's first 64Kb DRAM in 1984. Samsung's countercyclical investment doctrine, building capacity into downcycles to bankrupt weaker competitors, defined the next two decades. Samsung passed every Japanese leader through the 1990s on the strength of the chaebol balance sheet absorbing two consecutive industry losses (1996, 2001) that Japanese keiretsus could not. By 2000, Samsung held the #1 DRAM position globally, a rank it would hold for 24 of the next 25 years.

**Hyundai Electronics** (1983) acquired LG Semicon (1998, Asian Financial Crisis-driven Korean government merger) for $2.1B, then renamed itself **Hynix** in 2001. Hynix nearly went bankrupt twice (2002 Korean creditor restructuring, 2009 down-cycle) before SK Group acquired control in 2011 and renamed it SK Hynix.

### The Cartel Era and Forced Consolidation (1998-2013)

The DOJ DRAM price-fixing investigation (2002-2007) established a $731M settlement, the second-largest criminal antitrust fine in US history at the time, with guilty pleas from Samsung ($300M), Hynix ($185M), Infineon ($160M), and Micron (cooperation). Five vendors plus Elpida pleaded to a 1998-2002 cartel. The settlement disciplined the oligopoly rather than breaking it. Within a decade, four of those five vendors (Infineon, Elpida, Qimonda, Promos) exited, leaving Samsung, SK Hynix, and Micron as the modern triopoly.

| Year | Event | Structural Impact |
|---|---|---|
| 1999 | NEC + Hitachi DRAM operations merge → Elpida | Japanese consolidation begins |
| 2006 | DRAM cartel investigation pleas settle | $731M fines; oligopoly disciplined, not broken |
| 2008-09 | Qimonda (formerly Infineon DRAM) bankruptcy with $3B accumulated losses | German DRAM exit; Samsung/Hynix absorb share |
| 2011 | SK Group acquires Hynix (renamed SK Hynix) | Korean #2 stabilizes financially |
| 2012 | Elpida bankruptcy ($5.5B liabilities, largest Japan corporate failure since JAL) | Japanese DRAM exits as standalone industry |
| 2013 | Micron acquires Elpida for ¥200B (¥60B cash + ¥140B installment), effectively a free acquisition | Micron jumps to #3 globally; modern triopoly forms |
| 2017-18 | Samsung peak DRAM cycle: operating margin >50% on commodity DRAM | Wealth concentration; $84B Samsung Electronics annual op profit |
| 2018-19 | DRAM downcycle: prices fall 50%+; all three post YoY revenue declines | Capex discipline mantra emerges |
| 2019 | Japan-Korea trade dispute: Japan restricts fluorinated polyimide, photoresist, hydrogen fluoride exports to Korea | Korea sources 87.9% HF from Japan pre-dispute; Korean memory makers diversified to Belgian/US/Taiwanese suppliers within 18 months |
| 2021 | SK Hynix acquires Intel NAND/SSD for $9B (Phase 1: $6.61B) → Solidigm | SK Group becomes #2 NAND; QLC enterprise leadership |
| 2022 | YMTC (Chinese NAND) added to US Entity List | Bifurcates NAND equipment market; signals Chinese memory containment posture |
| 2023-24 | NAND/DRAM trough: Samsung memory division posts losses | Forced 20-30% wafer-start cuts set up 2025-2027 supply deficit |

### The HBM Era (2013-Present): Architecture as Pricing Power

HBM was conceptualized at AMD/SK Hynix (joint development 2008-2013); first JEDEC standard (HBM1, JESD235) ratified October 2013. AMD's Fiji GPU (Fury X, 2015) was the first commercial HBM product. HBM remained a niche through HBM2/HBM2E (2016-2020), used primarily in HPC accelerators and select Nvidia data-center products (Tesla V100, A100). The category was effectively dormant, at sub-$3B annual revenue, until ChatGPT (November 2022) created the first AI-accelerator demand wave.

| Year | HBM Generation | Defining Event | SK Hynix Share |
|---|---|---|---|
| 2013 | HBM1 ratified | Joint AMD-SK Hynix specification | >90% (sole supplier) |
| 2016 | HBM2 | Nvidia Tesla P100 first volume HBM customer | ~70% |
| 2020 | HBM2E | A100 ramp; Samsung enters | ~50% |
| 2022 | HBM3 | H100 launch; SK Hynix wins sole-source | ~50%, growing |
| 2024 | HBM3E | H200/B200 ramp; Samsung HBM3E qualification miss at Nvidia | **62%** (peak share) |
| 2025-2026 | HBM3E 12-Hi + HBM4 12-Hi | Samsung HBM4 qualification at Nvidia ("best scores"); Rubin SKU allocation 70/30 SK Hynix/Samsung | **57%** (Q1 2026) |
| 2027-2028 | HBM4E 16-Hi | Hybrid bonding adoption inflection; Micron HBM4E custom base die | Forecast 48-52% |
| 2029-2030 | HBM5 20-Hi (4096-bit IO, 4 TB/s, 80 GB/stack) | Samsung leap-frog if hybrid bonding leads | Forecast 40-45% |

**The defining structural feature of DRAM history is asymmetric capital intensity rewarding the deepest pocket through downcycles.** From >12 producers in the 1980s to 3 in 2025. Each downcycle (1996, 2001, 2008, 2018, 2023) killed one or more competitors. The current cycle is the first where structural demand-side change (AI accelerator volume) plus capacity-allocation prioritization (HBM diversion crowds out commodity DRAM at 3:1 wafer penalty) extends the upcycle beyond historical 18-24 month patterns. Macquarie expects this cycle to extend through 2027, vs the 6-12 months prior cycles ran.

---

## Cycle Dynamics & Game Theory

Every DRAM cycle since 1995 has been won and lost on the same five themes: capital investment timing, technology roadmap race, yield, pricing volatility tolerance, and margin trajectory through the trough. Vendors converge on identical mental models of these dynamics; what differs is execution. The 2017-2019 and 2023-2024 cycles establish the modern playbook.

### Game Theory of Capital Investment

DRAM is a Hotelling-type oligopoly with three strategic instruments (capacity timing, technology-node timing, and packaging-process commitment) and a fourth instrument that emerged in the HBM era: customer co-engineering on packaging IP. The dominant strategy across cycles has been **commit-and-bankrupt**: invest counter-cyclically into a downturn to bankrupt the marginal vendor, then capture their share when prices recover. Samsung deployed this doctrine in 1996, 2001, 2008, 2018, and 2023; SK Hynix joined the playbook from 2018 onward. The asymmetric loss function favors the deepest balance sheet: a downcycle at -10% gross margin is survivable for the vendor with lowest unit cost, a bankruptcy event for the marginal vendor.

| Strategic Move | Game-Theoretic Function | Recent Example |
|---|---|---|
| Counter-cyclical capacity expansion | Commit to volume to bankrupt marginal vendor | Samsung 2008/2018/2023; SK Hynix M15X 2024-2026 |
| Process-node leap | Force competitor capex obsolescence at the next inflection | SK Hynix 1c EUV 800% expansion to 160-190K WSPM end-2026 |
| Packaging-IP specialization | Convert process advantage into customer lock-in | SK Hynix MR-MUF + Nvidia sole-source 2023-2024 |
| Coordinated capacity withholding | Discipline pricing in the trough, rewarded only if all three coordinate | All-three-vendor 20-30% wafer-start cuts at 2023 trough |
| Equipment pre-booking | Lock competitor out of tool capacity at the inflection | SK Hynix $7.9B ASML 2025 order; BESI Kinex hybrid-bonding March 2026 |
| Foundry partnership for base die | Capture downstream integration economics; create vendor lock-in | All three vendors HBM4 base die at TSMC/Samsung Foundry |
| Customer co-engineering | Shorten yield-debug loop through preferential customer access | SK Hynix-Nvidia HBM3 2022-2024; AMD-SK Hynix HBM1 2008-2013 |

The structural shift from prior cycles is that the fourth instrument (customer co-engineering) is **non-fungible across customers and generations**. SK Hynix's MR-MUF process did not emerge in isolation; it was co-developed with AMD on HBM1 and refined with Nvidia on HBM2/HBM3 across 12 years of debug data. Samsung's late HBM3E qualification window in 2024-2025 reflects the absence of this co-engineering loop, not a fundamental capability gap. This is why Samsung's 2026 HBM4 recovery is not symmetric: Samsung re-enters with a thinner debug data set than SK Hynix carries forward.

### Technology Roadmap Race

Each HBM generation creates a window for share rotation. The sole-source position carries 1.3-1.5x ASP premium over dual-source; once a generation transitions from sole to dual source, that 30-50% premium evaporates and the next-generation game restarts. SK Hynix held HBM3 sole-source from 2022-2024, captured 60%+ HBM share, and ceded the premium when Micron and Samsung qualified for HBM3E in 2025. The HBM4 game restarted at Rubin on a reported 70/30/0 SK Hynix/Samsung/Micron initial allocation that Nvidia never disclosed, and the premium did not survive the generation intact: SK hynix's HBM4 certification slipped on interface-sync tuning and volume moved to Q3, Samsung shipped HBM4 at a reported ~80% yield after early-2026 Korean reports had the two Korean suppliers pricing HBM4 to Nvidia at comparable levels, and by 2Q26 SK hynix's HBM revenue share had fallen to 50% (Counterpoint), so the sole-to-dual transition arrived inside the HBM4 generation rather than at its end, which is the faster of the two rotation paths this section allowed for.

The race penalty is asymmetric across the cycle. **A vendor that misses one generation can regain the next; missing two consecutive generations is structurally fatal.** Samsung missed HBM3E (2024-2025) but recovered for HBM4 (2026). Micron missed HBM2/HBM2E but caught HBM3E and HBM4. The only vendor that missed two consecutive cycles in modern memory history was Elpida (DDR3 + DDR4 transitions), and Elpida went bankrupt. This sets the threshold for SK Hynix at HBM5: a single-generation lag is recoverable, a two-generation lag is not.

### Yield Deltas — What Actually Drives the 30-Point Spread

Vendor public yield disclosures (at April 2026: SK Hynix HBM3E ~80%, Samsung ~50% pilot, Micron 60-70% reported; by August Samsung's HBM4 was reported at ~80%, which closes the headline gap without telling us whether effective stack yield followed) are headline yield, not effective yield. Effective HBM stack yield is a multiplicative product: (DRAM die yield)^N × (TSV yield) × (microbump yield) × (logic base-die yield) × (final stack test yield). At 16-Hi, even 95% per-die yield compounds to ~44% effective stack yield. The 30-point gap between SK Hynix and Samsung HBM3E effective yields produces ~30-50% unit-cost differential, the single largest competitive variable in the industry.

| Yield Driver | Mechanism | Vendor Differentiation |
|---|---|---|
| **Process-node maturity** | EUV layer count + multi-patterning precision; 1c uses 5+ EUV layers vs 1b's 3 | SK Hynix 1c production maturity ~6 months ahead of Samsung; Micron 1b extending into HBM4 |
| **Packaging integration physics** | MR-MUF gap-fill vs TC-NCF film thickness control vs hybrid bonding particle defect | SK Hynix MR-MUF refined across AMD + Nvidia 2013-2024 (12-yr learning curve); Samsung TC-NCF retrofit |
| **Stack-height compounding** | Each layer multiplies defect probability geometrically; 16-Hi ≈ (per-die yield)^16 × interconnect yield | Vendor ranking inverts at 16-Hi vs 8-Hi because compounding penalizes lower per-die yield disproportionately |
| **Customer co-engineering loop** | Sole-source customer participates in yield debug (tester boards, system-level thermal data) | SK Hynix-Nvidia HBM3 debug 2022-2024; Samsung-AMD HBM3E debug had thinner volume = thinner data |
| **Test capacity & KGD methodology** | Known-good-die screening before stack assembly; test escape sets stack rebuild cost | Vendor-specific; Micron historically strong on test discipline |
| **Substrate / interposer ecosystem** | TSMC CoWoS quality, ABF substrate, interposer warpage | All three exposed equally to TSMC CoWoS; substrate suppliers (Ibiden, Unimicron, Shinko) supply all |
| **Equipment vintage uniformity** | Cross-fab tool drift; recipe transfer fidelity | SK Hynix M16 + M15 + M15X identical-tool installation; Samsung Pyeongtaek P3/P4 split nodes hurts uniformity |
| **Engineering team continuity** | Yield debug is implicit-knowledge-heavy; turnover destroys debug velocity | Samsung Hwaseong DRAM organizational restructuring 2024-2025 cited as yield-impact factor |

The leading-indicator metric for yield catch-up is **time-to-third-generation-match**: Samsung HBM3 qualification miss (2023-2024) → HBM3E partial recovery (2025) → HBM4 full qualification (Q1 2026) = three generations to fully close. If hybrid bonding follows the same curve from 2025 entry, Samsung clears the yield gap at HBM5 (~2028), exactly when SK Hynix's MR-MUF advantage expires.

### Pricing Volatility Patterns

Commodity DRAM peak-to-trough swings run 70-80% over 18-24 months historically. HBM swings have been milder (30-40%) because of triopoly discipline and customer concentration: Nvidia + AMD + 3-4 hyperscalers cannot commodity-shop the way PC OEMs can.

| Cycle | Trough → Peak | DDR/DDR5 Spot ASP Move | HBM ASP Move | Trigger of Trough Reversal |
|---|---|---|---|---|
| 1995-1998 | 1998 trough | -85% | n/a | Asian Financial Crisis-driven Korean exit consolidation |
| 1999-2001 | 2001 trough | -75% | n/a | Internet bust + Hynix near-bankruptcy |
| 2007-2009 | 2009 trough | -82% | n/a | Qimonda bankruptcy + financial crisis recovery |
| 2018-2019 | Q4 2019 trough | -65% | n/a | Wafer-start cuts (10-20%) + Samsung discipline floor |
| 2022-2023 | Q3 2023 trough → Q1 2026 (spot print at April 2026, not the peak: contract prices kept rising through 4Q26, conventional DRAM ~5x since 3Q25 per Bernstein) | -68% trough → +723% peak (1Tb DDR5 spot $1.30 → $10.70) | $4-6/GB → $10/GB (HBM3E) | ChatGPT (Nov 2022) demand wave + 20-30% wafer cuts at trough |

The current cycle is the **first cycle in DRAM history where HBM extends rather than compresses the cycle**. Prior cycles saw HBM volumes too small to influence commodity pricing dynamics. The 2024-2026 3:1 wafer penalty plus AI capex magnitude converted HBM into a structural-cycle-extender; Macquarie's 2027+ extension call is the consensus expression of this regime change. Within this cycle, HBM and conventional DRAM prices are diverging at the margin: ETNews reports some conventional DRAM spot prices turning down, which it attributes to suppliers prioritising contracts, while Bernstein forecasts 2027 HBM prices at 2–2.2 times [1×: Bernstein via etnews.com]. Samsung reportedly targets about ₩580 trillion of 2027 operating profit [1×: etnews.com] (unconfirmed by Samsung), in line with the upper half of recent broker forecasts; with at least 98% of its Q1–Q3 2026 operating profit from semiconductors [1×: etnews.com companion], its incentive to defend memory share is high once new capacity arrives ([[Research/2026-12-29 - 000660 - Samsung Reportedly Targets 580 Trillion Won Operating Profit in 2027 - news]]). Spot and contract divergence should be read against demand: general-purpose DRAM contract increases already narrowed from 93–98% quarter on quarter in Q1 2026 to 13–18% in Q3 [1×: finance.biggo.com] ([[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]). DRAM suppliers are now holding up PC, mobile and graphics prices largely by withholding capacity and moving it toward HBM and server DRAM, and some allocations originally meant for Greater China may remain in supplier inventories [web: trendforce.com]. IDC nevertheless forecasts 2027 memory revenue rising 97% to $2.05T, about 88% of the increase in global semiconductor revenue [web: eetasia.com] [est.], helped by 50% growth in server CPU shipments [web: eetasia.com]; that earlier forecast does not separate price from volume, and its baseline correction in 2028 could begin in H2 2027 if North American clouds turn cautious.

### Margin Trajectory Outcomes

The cyclical winner exits each cycle with 50%+ operating margin; the laggard with single-digit or negative. The 2017 cycle peak handed Samsung memory division ₩58.9T (~$53B) in 2018 operating profit; the 2023 trough produced -$2-4B quarterly losses across all three. The gap between cycle winner and cycle laggard exceeds 40 percentage points of operating margin. **The vendor that emerges strongest is the one with both lowest unit cost and highest capacity utilization, and these correlate, because the lowest-cost vendor can hold capacity online through the trough while higher-cost vendors must idle wafers.** Idle wafers compound the cost gap: under-utilized fabs absorb fixed depreciation per bit shipped, widening the unit-cost differential by 5-15% relative to the run-cycle baseline.

### Case Study: 2017-2019 Cycle — The Last "Pure" Commodity DRAM Supercycle

**Setup (2016-2017):** Smartphone unit growth + first-wave server-CPU memory expansion (Skylake-SP ramp) + 3D NAND-driven DRAM capacity diversion drove a 40%+ DRAM price surge in 2017. Samsung memory division operating margin peaked at ~56% in Q3 2018. Samsung 2018 operating profit hit ₩58.9T. The record stood until SK Hynix's 2025 result.

**Trigger (Q4 2018-Q1 2019):** Two simultaneous shocks: (a) iPhone XR/XS demand miss + Chinese smartphone consolidation cut mobile DRAM bookings 20-25%; (b) Intel CPU shortage delayed server refresh into H2 2019. DRAM contract prices fell 20% in Q1 2019 alone, compounding to -55% by year-end.

**Vendor outcomes:**
- **Samsung:** Held capacity online (no public wafer cuts until Q3 2019). Memory operating margin compressed 56% → 25% by Q4 2019. Absorbed share from Toshiba/Western Digital NAND distress; held DRAM share at ~45%.
- **SK Hynix:** Cut wafer starts 10-15% in Q2 2019. Operating margin compressed 50% → 8% by Q4 2019. Used the cycle to delay M16 tool installation by 6 months: capex restructuring under cover of cycle weakness.
- **Micron:** Cut wafer starts 5% in Q3 2019; took $0.5B inventory write-down in Q4. Margin compressed 51% → -9% by Q4 2019. Used the cycle to refocus on bit-density and high-margin LPDDR5.

All three vendors cut, but Samsung's smaller cuts created the implicit signal that Samsung would tolerate a larger trough margin to defend share. Once Samsung ratified the floor at ~25% margin, SK Hynix and Micron stabilized cuts and prices found a bottom in Q4 2019. The "rationality test" of the cycle: each vendor cut just enough capacity to clear the inventory glut without ceding share, none cut so deeply that a competitor could capture marginal hyperscaler share. The same playbook is now running in reverse: coordinated capacity-add against the 2024-2026 demand wave.

### Case Study: 2023-2024 Cycle — The HBM Inflection Cycle

**Setup (2022-2023):** Post-pandemic DRAM/NAND inventory glut + crypto NAND collapse drove a -70%+ DRAM price decline from Q1 2022 to Q3 2023. All three vendors posted Q-Q operating losses. Samsung memory cut wafer starts 25% in late 2023, the largest cut since 2009. SK Hynix and Micron cut 20-30%. Second-deepest trough in DRAM history (only 2008-2009 worse on a percentage basis).

**Trigger (November 2022 → 2023):** ChatGPT's release initiated AI accelerator demand. Nvidia H100 production ramped from <1K units/quarter (Q4 2022) to 100K+ units/quarter (Q4 2023), driving HBM demand 4x in 12 months. SK Hynix held the only fully-qualified HBM3 product at scale and captured >90% of the demand surge.

**Vendor outcomes:**
- **SK Hynix:** Pivoted M15 fab to HBM3 + 1b DRAM in Q1 2023. HBM share rose 50% → 62% by Q2 2024. Operating margin recovered -10% (Q3 2023) → 50%+ by Q4 2024, the fastest margin recovery in DRAM history. The MR-MUF packaging IP became the single most valuable IP in memory in 18 months.
- **Samsung:** HBM3 qualification at Nvidia missed (thermal issues identified in field testing). HBM share dropped 50% → 20% by Q4 2024. Memory margin recovered slower (-12% → 25% Q4 2024). Lost the HBM3 generation entirely; began HBM3E qualification mid-2024.
- **Micron:** Skipped HBM3 (had no qualified product); jumped to HBM3E with 1-beta DRAM. Achieved Nvidia qualification Q1 2024 and ramped to 12% HBM share by Q4 2024. Memory recovered fastest in absolute % terms (-15% → 35%). The HBM3-skip strategy was vindicated within 12 months.

The HBM3 cycle was the first cycle where one packaging-process IP (MR-MUF) outperformed scale (Samsung's larger fab footprint). Prior cycles rewarded scale; the 2023-2024 cycle rewarded specialty process. This is the structural break that justifies the 2024-2026 SK Hynix re-rate. **The risk for SK Hynix is repeating Samsung's 2023 mistake at HBM5: being a generation late on hybrid bonding while Samsung is on time.**

The two case studies establish the cycle-to-cycle template:
1. Each cycle's defining technology shifts the share calculus (DDR4 in 2017, HBM3 in 2024, hybrid bonding HBM5 in 2028)
2. Capacity cuts at trough are coordinated; prices recover when all three cut (2018-19 and 2022-23 both followed this pattern)
3. A vendor that misses one generation can recover the next *only if* the missed generation does not establish customer lock-in. Samsung's HBM3 miss recovered at HBM4 because the foundry-base-die transition reset the qualification baseline. Had HBM4 stayed on memory-process buffer dies, Samsung's HBM3 miss would have compounded into HBM3E + HBM4 fatality.

### The Evergreen Reset Hypothesis — Bull Scenario and Break Conditions

The hypothesis: memory exits the cyclical-commodity classification and re-rates as an evergreen oligopoly. Three structural arguments anchor the case:
1. **Three-player floor**: sufficient consolidation that the bankrupt-the-laggard playbook no longer functions. Killing the third player creates a duopoly that triggers anti-trust review at every Nvidia/hyperscaler procurement cycle. The 2002-2007 DOJ pleas establish the precedent: once an oligopoly tightens past three vendors, behavior becomes regulated.
2. **Technological parity**: all three vendors converge on adjacent process nodes (1b/1c DRAM), all three move to hybrid bonding at HBM5, all three book base dies at TSMC/Samsung Foundry. No room for technology arbitrage means no room for the share-rotation game that defined HBM3 → HBM3E → HBM4.
3. **Coordination tractability**: three publicly-disclosed capex plans (April 2026: Samsung ₩110T, SK Hynix ₩35T, Micron $13.5B; by December the prints read Samsung a record ₩84.4T on a narrower scope, SK hynix guided to the high-₩40T range on its 2Q26 call [1×], and Micron ~$25B for H1 FY27 alone, so all three re-struck the reference point upward together while selling the added output forward under LTAs) create a Schelling-point on aggregate capacity vs aggregate AI demand. Re-rate target: 25x+ on low-teens growth.

**Quantified upside per memory name**:

| Vendor | Current Multiple | Earnings Power | Reset Multiple | Implied Move | Notes |
|---|---|---|---|---|---|
| **SK Hynix (000660)** | 6-8x peak P/E | KRW 105K / share peak-cycle EPS | 25x mid-cycle | **+210-310%** (KRW 2.1-2.5M target) | Largest absolute re-rate; Korean discount + cyclical discount both compress |
| **Samsung Electronics (005930)** | 12x blended | ~₩9,500 / share blended (memory ~50% of EPS) | 25x on memory line | **+50-110%** | Re-rate biggest in absolute won; AVP + foundry + memory all benefit |
| **Micron (MU)** | 11-13x P/E | ~$40 EPS peak | 25x mid-cycle | **+90-130%** ($90-100 target) | Cleanest US-listed expression of the thesis; LPDDR5X sole-source adds option |
| **Kioxia (285A)** | 8x P/E | NAND-only earnings | 18x (NAND tier) | **+120%** (~$45 target) | Partial discount because NAND faces parallel CXMT-adjacent commoditization risk |

The table is anchored at April 2026 prices and earnings and has been overtaken on both legs: at the 1 Dec 2026 Live Portfolio print of ₩1,681,000, the KRW 2.1-2.5M reset target implies roughly +25-50% for SK Hynix rather than +210-310%, while Micron's FY26 diluted EPS printed $75.52 (not ~$40) with the stock near $1,057 on 1 Oct, so the Micron row's $90-100 target is a stale artefact rather than a live valuation. The reset case dominated April's sell-side bull targets by 50-100%. SK Hynix moves from cyclical-trade frame ("price target KRW 1.4M, implied 8x peak earnings") to compounder frame ("KRW 2-2.5M base, implied 25x mid-cycle"). Samsung re-rates the most in absolute won terms because the Korean discount compounds with cyclical discount on the memory line.

**Five conditions that prevent the reset**:

1. **CXMT enters as the fourth credible player by 2028-2029.** Domestic-only at scale (15-20% of global HBM bit demand by 2028 per §Macro Shifts §5) destroys the three-player coordination assumption. The triopoly model holds only within the US-aligned supply pool; if Huawei HiBL + CXMT cleave the global market, neither pool exhibits coordination. They exhibit two parallel oligopolies with different rationality functions, and the Western pool's loss of the China TAM (~20%) creates structural over-capacity that breaks pricing discipline.

2. **Capex coordination breaks under asymmetric ambition.** Samsung's record ₩84.4T 2026 capex (the $73B of the April framing) is the live test case. If Samsung floods capacity to retake HBM share from 30% → 40%+, the disciplined-capacity assumption collapses. By December Samsung had reached 33% of HBM revenue in 2Q26 without breaking price, because the capacity it added was sold forward (10 LTAs signed, 2027–29 output mostly booked), so the test has moved from whether Samsung adds capacity to whether it sells uncontracted 2028 output from P5 and Onyang (from June 2028) below the banded price. Historical precedent: Samsung's 2008 capex doubled while the cycle was peaking, deliberately seeding the 2009 trough that drove Qimonda bankrupt. Samsung has the balance sheet and incentive to repeat the playbook against SK Hynix at HBM5.

3. **Demand-side regime change.** TurboQuant/MLA compression compounding (per §Investor Heuristics #8) plus the "marginal hyperscaler refactors workloads" branch of the 3:1 wafer penalty question both kill the demand-floor assumption. If AI memory demand grows +10-15% YoY instead of +30-40%, the oligopoly is sized for structural surplus and pricing discipline collapses through inventory pressure, the same mechanism as 2018-2019 but with a longer correction tail.

4. **Process-node dispersion persists.** The technological-parity assumption is weak today: SK Hynix's 1c production maturity is 6+ months ahead of Samsung, and the yield-delta drivers in §Yield Deltas argue parity does not happen automatically. Parity requires Samsung to close the customer co-engineering gap, which had not happened by April 2026; since then Samsung's reported ~80% HBM4 yield, its reported 12-Hi HBM4E pass at Nvidia (October) and Nvidia's own TSMC N3 base-die design for NV-HBM have narrowed the gap from both the vendor and the buyer side, so this break condition is losing force, which helps the reset's parity leg while eroding SK hynix's share. If the gap holds at HBM4E/HBM5, the share-rotation game restarts and the cyclical frame reasserts.

5. **One vendor's capacity-allocation flexibility resets pricing.** SK Hynix's reported (never disclosed) 70% Rubin allocation + TSMC custom base die creates structural commitment Samsung does not face. If Samsung swings 10-15% of HBM4 wafers to commodity DRAM at moments of HBM softness, Samsung becomes the marginal supplier at HBM and resets pricing, the same role Samsung played in 2018-19 commodity DRAM. Vendor lock-in on the demand side does not eliminate Samsung's flexibility on the supply side.

**Diagnostic test for whether the reset is real**: two consecutive quarters of HBM ASP holding flat or rising while one vendor's HBM share falls 5+pp. That combination (disciplined pricing despite share movement) is the unique signature of a coordinated oligopoly. The 2018-19 cycle showed disciplined capacity but pricing fell with share. The combination has never been observed in DRAM history. First testable window: Q3 2026 → Q4 2026 once Rubin allocation data is public. By December 2026 the window has opened without Nvidia disclosing a Rubin split, and the tracker data reads as a first, confounded print of the signature: Counterpoint has SK hynix's HBM revenue share falling 58% → 50% between 1Q26 and 2Q26 (−8pp, with Bernstein's export model putting Samsung ahead in 3Q26), while Bernstein's SK hynix 'value per weight' price proxy has held flat since 3Q25 and 2027 contracts reset upward (TrendForce HBM4 at $3-5.5/Gb in 2027 vs $2.05/Gb in 2026). The confound is that HBM is priced annually under LTAs, so a flat ASP through a share loss is contract mechanics rather than proof of coordination; the cleaner test thus moves to the 2027 renewals, where a share-losing SK hynix still re-strikes upward, and to the 2028 supply wave, where coordination either holds price against new P5, Yongin and CXMT capacity or does not.

**Net read**: The bull case requires three independent structural changes to hold simultaneously (no fourth entrant breaking triopoly, sustained Samsung capex discipline against share-defending temptation, sustained +30-40% YoY AI demand). Subjective probability weighting: **60% base case (cycle persists, multiples stay 8-12x), 25% partial reset (multiples expand to 12-15x = +50-80% upside), 15% full reset (25x+ = full upside above)**. Expected value of the partial-reset outcome alone justified the April long bias on SK Hynix at 6-8x; at 4.7x NTM P/E on the 1 Dec Live Portfolio print the stock sits below even the base-case multiple band, because the market discounts the 2028 commodity roll-over rather than the contracted 2027 earnings, and the full reset remains the asymmetric tail.

---
- **2028: shortage year or commodity roll-over year? (added 2026-11-25):** Goldman models HBM at $60B (2026) / $200B (2027) / $237B (2028) yet cut Samsung and SK hynix targets by up to 43%, arguing conventional DRAM/NAND prices roll over in 2028 once new capacity lands; HPE's CEO, a buyer, sees memory/NAND constraints through at least 2H28 and no change in customer behaviour, while HPE keeps passing component costs through [1×: Goldman via Semi Doped; 1×: HPE via Semi Doped]. The debate has moved from demand to the 2028 HBM-vs-commodity profit mix per vendor; custom chips reach 44% of HBM demand by 2028 in Goldman's model, making TPU volume an HBM input. Tests L1 duration ([[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]).

## Competitive Dynamics

9 December 2026. [TrendForce’s 1 December survey](https://www.trendforce.com/presscenter/news/20261201-13333.html) puts SK hynix at 28.7% of Q3 DRAM industry revenue and estimates 10–15% sequential Q4 contract-price growth for conventional DRAM versus 15–20% including HBM. The share measures all DRAM and the forecasts describe two different mixes; none measures SK hynix’s Rubin allocation. A customer paying more for a higher-spec stack can lift blended selling prices even if the matching commodity contract has stopped rising.

**4-hi vs taller-stack (SemiAnalysis, Sep 2026):** If inference is bandwidth-constrained past a capacity threshold, identical BW per cube at 4-/8-/12-hi with cost scaling in bits makes 4-hi the tokens-per-scarce-wafer winner — Micron as sole current tester for ≥2 clients vs Samsung/SK Hynix resistance. Softens near-term MR-MUF taller-stack moat timing without retiring HBM4 qualification races. TrendForce Very Tight DRAM corroborates scarcity over GPU-lead-time. *(propagated 2026-09-17)*

### Market Position Snapshot (Q3 2026)

| Vendor | DRAM Revenue Share | HBM Revenue Share | HBM4 Rubin Allocation | Capex | Strategic Position |
|---|---|---|---|---|---|
| **SK Hynix** | Not split in Counterpoint's 3Q26 release (revenue +40% QoQ, the fastest of the leaders, 'recovering some of its earlier market-share losses'); ~36% at Q1 2025 | **50%** (Counterpoint 2Q26; 58% 1Q26, 62% 2024 peak); ~$7.6B 3Q26 per Bernstein's export model | ~70% initial (reported, never disclosed by Nvidia) | 2026 investment guided to the high-₩40T range on the 2Q26 call [1×] (the thesis still carries an older $20.5B estimate); 2027 to 'increase significantly' with Yongin Phase 1, shells ahead of demand, tools in line with demand | Incumbent with MR-MUF moat through HBM4/4E; HBM4 overtakes HBM3E in shipments and revenue in 4Q26 (guided); Besi hybrid bonders planned for next-gen HBM (Nov 2026 report) |
| **Samsung** | **38%** (Counterpoint 3Q26, #1) | **33%** (Counterpoint 2Q26; 21% 1Q26); ~$8.7B 3Q26 per Bernstein, ahead of SK hynix on that model; Counterpoint expects Samsung to lead HBM in 2027 | ~30% initial (reported); 12-Hi HBM4E reportedly passed Nvidia qual (Oct 2026) | Record ₩84.4T 2026 | HBM4 at ~80% reported yield on 1c DRAM + 4nm base die; 2027–29 output mostly booked under LTAs; hybrid bonding deferred with the industry to 16-Hi HBM4E+, pursuing HPB instead |
| **Micron** | Not split in the 3Q26 release (~21% at April 2026) | ~18% (Counterpoint 2Q26 via Chosunbiz); tracker-dependent | Minimal in the first Rubin wave ('the remainder', not literally 0%) | FQ4 FY26 $10.8B; H1 FY27 ~$25B with H2 higher | >75% of FY27 output committed, 26 SCAs, ~$150B RPO; HBM toward ~100k wpm by YE26; NV-HBM custom HBM4E work with Nvidia; ~$7B Singapore HBM packaging plant outputs early 2027 |
| **CXMT** (China) | **9%** (Counterpoint 3Q26; 10% 2Q26) | **0% global** (HBM3E samples to domestic designers; limited production within ~2 months of 28 Oct 2026 at 20–30% yield vs SK hynix ~70%; HBM3-class performance, costlier than imported HBM [1×: Reuters via TrendForce]; supersedes the earlier HBM3 / ~50% yield framing) | — | 2026 ¥80.5B (+62%, Visible Alpha) funded by the ~$8.6B July 2026 STAR IPO plus state subsidy ($142B PRC fund) | Domestic-only; 1gamma node = 3 nodes behind leaders; G4 16-nm HBM3 platform; Huawei lead customer; 4F² engineering samples validated, DDR5 RDIMM server samples promised by end-2026 |

Share data is tracker-dependent and the two most-cited sources disagree in direction for 2H26: Counterpoint and Bernstein show SK hynix ceding HBM revenue share, while Bernstein's own pricing proxy shows SK hynix shipping 3Q26 on pre-squeeze HBM3E contract prices, which makes the revenue gap partly a price-reset timing gap that 2027 renewals can close ([[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]], [[Research/2026-11-16 - 000660 DRAM SNDK 285A LRCX AMAT KLAC - Counterpoint Q3 DRAM Revenue Nears 200B Pricing Super-Cycle Not Volume Cycle - news]]). Counterpoint's Q3 2026 HBM tracker (reported 13–14 Dec) puts revenue share at SK hynix 44%, Samsung 35% and Micron 21%, with SK hynix's lead down from 33 points to 9 in a year after three straight quarterly declines (58 → 52 → 44) `[1×: businesskorea.co.kr]`. It gives no HBM4-only split, so Samsung's first-to-ship timing and lost Rubin sockets remain indistinguishable, and Micron's +4-point quarter supports a three-way HBM4 market rather than a Korean duopoly ([[Research/2026-12-14 - 000660 MU NVDA - SK Hynix HBM Crown Looks Less Secure as Samsung Closes the Gap - news]]).

**SK Hynix dethroned Samsung in DRAM revenue for the first time in Q1 2025** (36% vs 34%), the first time since SK Hynix's 1983 Hyundai-Electronics founding. Samsung reclaimed #1 in Q4 2025 on commodity-DRAM allocation and DDR5 pricing strength. The seesaw reflects which segment is the cycle leader: when HBM is the marginal-margin product (2024-Q3 2025), SK Hynix wins; when conventional DDR5 commands premium pricing (Q4 2025-2026), Samsung's scale dominates.

### Packaging-Technology Hierarchy (the Competitive Axis)

Three vendor philosophies define the 2026-2030 share trajectory:

| Vendor | Current Packaging | HBM3E/HBM4 (12-Hi/16-Hi) | HBM4E (16-Hi/20-Hi) | HBM5 (20-Hi/24-Hi) | Strategic Bet |
|---|---|---|---|---|---|
| **SK Hynix** | MR-MUF (Mass Reflow Molded Underfill): liquid epoxy fills gaps; thermal-conductivity advantage | MR-MUF extended to 16-Hi; yield stability | Advanced MR-MUF + parallel hybrid-bonding development (BESI Kinex pilot) | Hybrid bonding (Cu-Cu direct, no microbumps) | Process incumbent moat through HBM4/4E; insurance for HBM5 transition |
| **Samsung** | TC-NCF (Thermal Compression Non-Conductive Film) → Hybrid Bonding | Hybrid bonding on HBM4 if yields hit thresholds; TC-NCF backup | Hybrid bonding standard | Hybrid bonding 20-Hi | Leap-frog technology to retake leadership at HBM5; the May-June 2026 hybrid-bonding decision flagged by BESI resolved into deferral, with hybrid bonding pushed industry-wide to 16-Hi HBM4E+ and Samsung pursuing HPB while HBM4 ships on existing bonding |
| **Micron** | TC-NCF pragmatic | TC-NCF HBM4 12-Hi | TC-NCF + selective hybrid bonding | Hybrid bonding HBM5 | Power-efficiency leadership (1-beta then 1-gamma node); custom base die TSMC 3nm for HBM4E |
| **CXMT** | MR-MUF (copying SK Hynix) | HBM3E samples (HBM3-class performance, G4 16-nm DRAM); 20–30% yield, limited production ~end-2026 [1×: Reuters via TrendForce, 2026-10-28] | Speculative | Speculative | Domestic-only; YMTC hybrid-bonding patent pool potential domestic shortcut |

**Hybrid bonding is the "great filter" for HBM5+ 24-Hi (revised 2026-05-11; see Macro Shift §8 for full reframe).** Under JEDEC's relaxed 900µm HBM4 height spec, MR-MUF underfill physics extend through HBM5 first-gen 20-Hi (2028-2029); hybrid bonding becomes architecturally mandatory at HBM5+ 24-Hi (2029-2030). Samsung's hybrid-bonding gamble (BESI Kinex tool + AMAT Kinex platform, ~$10.7M per system) is timed to hit yield maturity at the 24-Hi inflection. If Samsung clears 70% hybrid-bonding yield at 20-Hi by H2 2028, the 2024-2028 share trajectory inverts at HBM5+ (not HBM5 first-gen). **SK Hynix's March 2026 BESI Kinex order is logic-line/2nm primary with dual-use HBM5 hybrid-bonding qualification path**, not a direct HBM5 production order. MR-MUF is now a 2024-2029 process moat (extended by Namics EMC exclusivity per Macro Shift §8), not a 2-year cushion. **Hot Chips 2026 (do not silently merge):** Viks restates MR-MUF for 16-Hi @ 775 µm and says hybrid bonding erases the chemistry edge (competition → execution). Jason's Chips claims SK Hynix already ships HBM4 on **TC-NCF**. Hold both until a second source. Parallel competitive axis now live even at 8-/12-Hi: **custom logic base die** (Samsung 1c + 4nm in-house + HPB; SKH ICE; MU circuit-design only) — stack-height ambition is no longer the only axis. Per [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]] and [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]].

**Irrational Hot Chips 2026 recap (2026-09-06 — do not silently merge with Aug notes):** IA frames DRAM vendors as having overplayed GM (>80%) into customer **HBM de-spec** (12-Hi → 8-Hi / 4-Hi while still maximizing stack count) — vindication of the May 31 "High-Bandwidth Mistake" and a conference Tanj roast of SK Hynix [1×: IA]. Samsung's load-bearing slide set is **base-die value migration** (real D2D PHY replacing JEDEC HBM PHY; controller off ASIC onto base die; extender D2D because TSV shoreline binds stacks; reject compute-offload on base die). IA liquidated BESI on "8-Hi needs no hybrid bonding" — same timing challenge as the vault's logic-ahead / HBM-delayed HB split, now with an explicit portfolio action. HBF stays a hard-to-size long-context multi-turn KV niche. Hold beside Aug Viks/Jason process disagreement; **do not** convert IA liquidation or de-spec color into a vault CLOSE without shipment-mix confirmation. Per [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]].

### Logic Base Die — Foundry Lock-in

HBM4 introduces foundry-fabricated logic base dies (replacing the legacy memory-process buffer dies). This adds vendor lock-in dynamics absent from prior generations:

| Vendor | HBM4 Base Die Process | HBM4E Base Die Plan | Foundry Partnership |
|---|---|---|---|
| **SK Hynix** | TSMC 12FFC+/N5 | **TSMC 3nm (reported, March 2026)** | TSMC strategic alliance: synchronizes HBM with Nvidia/AMD GPU process |
| **Samsung** | Samsung 4nm internal *(Hot Chips 2026: 1c DRAM + 4nm logic stated on-slide; three-phase custom-B-die roadmap — PHY shrink / controller offload / RAS+PIM / zHBM 2030+)* | Samsung 2nm (first time, January 2026 report); may also offer custom designs to OpenAI ASIC | Internal "One Samsung" turnkey (memory + foundry + AVP). IDM logic is the durable differentiator vs TSMC-partnered SKH/MU even if stacks stay 8-/12-Hi |
| **Micron** | TSMC partner ecosystem | TSMC custom base dies for HBM4E | TSMC custom logic for hyperscaler-specific designs |

**Vendor lock-in is the asymmetric pricing-power lever.** In HBM3 era, hyperscalers could swap SK Hynix → Samsung HBM with limited revalidation. In HBM4 era, a hyperscaler's custom base die (e.g., OpenAI Titan ASIC choosing Samsung 2nm) cannot easily port to TSMC. This makes 2026 share losses/gains "stickier": SK Hynix's HBM4 Rubin allocation becomes structural for the Rubin/Rubin Ultra/Feynman roadmap (H2 2026 → 2028); Samsung's 30% Rubin allocation is similarly defended for the same lifecycle. **Custom HBM (HBM4 + ASIC base die) is forecast at ~33% of total HBM market in 2026, growing 82% YoY.** The buyer side has since moved to own the base die itself: Nvidia's NV-HBM programme reportedly specifies an Nvidia-designed TSMC N3 base die across all three vendors ([[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]]), and Google's reported TPU v10t custom HBM5 puts a MediaTek base die on TSMC A14 for 2028 ([[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]]), so where the buyer owns the logic the switching cost sits in the buyer's design rather than the memory vendor's, and share stickiness reverts to core-die yield, stacking and capacity, with Goldman putting custom chips at 44% of HBM demand by 2028.

### Pricing Power Trajectory

| Segment | Q3 2025 | Q1 2026 | H2 2026 (actual where printed) | 2027E (as of Dec 2026) | 2028E |
|---|---|---|---|---|---|
| HBM3E 8-Hi ASP | Stable peak | Down ~5% YoY (supplier competition) | Flat, not down 10-15% as April's Goldman scenario assumed: SK hynix's export-value-per-weight proxy flat since 3Q25 (Bernstein) on legacy contracts | Re-struck upward with the 2027 renewals rather than down 15-20% | Phase out |
| HBM4 12-Hi ASP | n/a | Premium $30+/GB | ~$2.05/Gb 2026 average (TrendForce); Nvidia reportedly ~19% below other buyers (SemiAnalysis est.) | **$3-5.5/Gb** (1.5-2.7x 2026, TrendForce Nov 2026); volume and price finalised with majors at higher YoY prices (SK hynix, Micron) | Contested: SemiAnalysis cuts 2028 HBM shipments ~30% and lowers its price path; Goldman still models HBM $237B |
| HBM4E 16-Hi ASP | n/a | n/a | Samples shipped (SK hynix Q2); Rubin Ultra reportedly rethinks 12-Hi HBM4E for 8-Hi HBM4 | **>$5/Gb** under discussion, terms firm in H1 2027 | Volume |
| Server DDR5 (64GB RDIMM) | +30-40% QoQ | **+55-60% QoQ** (TrendForce) | Exceeded 'doubles YoY': conventional DRAM ~5x since 3Q25 (Bernstein), Counterpoint DDR revenue +500% YoY in 3Q26; contract +10-15% QoQ in 4Q26 | Decelerating every quarter: +5-10% Q1, +3-8% Q2, 0-5% Q3 and Q4 (TrendForce) | Goldman: conventional DRAM −19%; Micron Japan and Samsung see 2H28 still tight |
| Server DDR5 (128GB RDIMM) | Allocation-only | 40-60% of hyperscaler ask filled | 32/64GB RDIMMs still 'Very Tight' while headline lead time eased to 19 weeks (TrendForce Nov) | Customers get ~50% of requested DRAM in 2027-28 (Micron Japan, on inflated requests) | Normalize as P5 / Yongin / CXMT capacity lands |
| LPDDR5X (mobile/data center) | +20-25% QoQ | +25-30% QoQ | Premium pricing on Nvidia GB300 sole-source (Micron); LPDDR revenue ~+400% YoY in 3Q26 (Counterpoint) | Stable | — |
| 1Tb DDR5 die (spot) | $4.80 | $10.70 (+123%) | Not re-verified since April 2026 | Peak | Soften |

**The 2026 inversion: DDR5 profitability surpasses HBM3e for the first time since 2024.** TrendForce projects this in Q1 2026 because (1) HBM3e becomes a three-supplier-competitive product as Micron and Samsung 12-Hi capacity comes online, while (2) DDR5 64GB/128GB modules remain effectively sole-supplier-allocated due to fab-space crowding-out by HBM. The HBM premium over server DDR5 narrows from 4-5x (peak 2024) to 1-2x by end-2026. This is the first cycle where HBM is the de-rating product and conventional DRAM is the re-rating product, counterintuitive to consensus framing. The inversion arrived larger than TrendForce projected (UBS has Micron commodity DRAM at 89-91% gross margin against 63-70% for HBM, and pure-commodity Nanya printed 85.7% in 3Q26), and it now closes from the HBM side rather than the commodity side, as the 2027 HBM re-strike lands while conventional DRAM increases decelerate towards 0-5% a quarter, which is why SK hynix and Micron both guide the HBM-versus-conventional margin gap to narrow in 2027.

### The 3:1 Wafer Penalty (Structural Supply Constraint)

To produce one HBM-grade wafer, vendors sacrifice three wafers of standard DDR5 capacity: HBM requires extensive TSV (Through-Silicon Via) formation, 1c DRAM die (premium-process), longer cycle times, and larger die area for the 2048-bit interface. As HBM share of DRAM revenue rises from 18% (2024) → 33% (2025) → 50%+ (2030E per Yole), commodity-DRAM bit supply growth structurally lags demand growth. **AI was forecast to consume 20% of global DRAM wafer capacity in 2026**; TrendForce's November figures put HBM alone at 23% of the three makers' DRAM wafer input in 2026 rising to ~30% in 2027, at 3-4x the wafers per bit ([[Research/2026-11-20 - 000660 MU NVDA DRAM - TrendForce HBM4 Prices to Jump Up to 2.7-Fold in 2027 HBM4E Above 5 Dollars per Gb - news]]). SemiAnalysis (Feb 2026) reframes this 3:1 penalty as "reverse scaling" and quantifies the trajectory: the commodity-to-HBM bit ratio widens from ~3x (HBM3E 12-Hi) to ~4x at HBM4; HBM rises from <5% of the three makers' DRAM wafers (2022) to ~20% (2025) to ~35% (2027); and the resulting structural deficit holds DRAM ~7% below demand through 2027 (HBM shortfall widening to ~9%), far above the mid-single-digit gap at the 2017-18 peak. The self-reinforcing read is now compounded by commodity DRAM margins reaching or exceeding HBM margins (late 4Q25, sharpest at Samsung), which incentivizes suppliers to throttle HBM expansion in favor of high-margin commodity, answering Key Industry Question #3 (self-reinforcing, not self-correcting). See [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]].

---
### 2026-08-21
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: density peak — 8-Hi life would flip the near-term axis from stack-height qualification to yield/capacity/supply.
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: SKHY CPO track is cap-table + Review, not a product schedule.

- **TSMC HBM HB CapEx pause (Sep 2026 sector):** Semi Doped — TSMC pauses near-term CapEx on hybrid bonding for HBM (microbumps while yield matures at ~6 µm packaging HB), handing Samsung/SK a first-mover window on memory HB; Vik bearish HB-for-HBM on bandwidth-over-capacity grounds. Sequence colour vs vault JEDEC-height / MR-MUF path — not a near-term HBM volume cutover ([[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]).
- **CXMT 4F² company-filed milestone (2026-11-02 sector):** CXMT's Q3 release (30 Oct) files completed engineering-sample validation of a sixth-generation 4F² platform (VSG + wafer-level hybrid bonding) and promises DDR5 RDIMM server samples by end-2026; mass production gated on qualification [1×: BigGo citing CXMT] ([[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]]). The 4F² map is now three different bets: CXMT first (no 6F² installed base to protect, EUV-denied: Industry #8/#16), Samsung (VCT + COP, reported 2028) and SK hynix ('maximise 6F²', 4F² in parallel) as incumbents, and Micron out (extend 6F², then 3D DRAM). A 2027 server qualification would put CXMT's 2028 commodity-server wave level with Samsung's 4F² timing rather than the Korean-press 2030 [est.]; no yield, cost-per-bit or customer data yet, and HBM is untouched. Korea's 1–20 Oct chip exports ($27.5B, +222.5%) confirm the price leg at the national level but mix price and volume ([[Research/2026-11-01 - 000660 DRAM NVDA - South Korea October Exports Hit Record on AI Chip Export Surge - news]]).
- **Samsung contract-izes its book through 2029 (2026-11-22 sector):** Samsung is reportedly almost fully booked for 2027–2029 memory output, with 10 LTAs signed and 10 in negotiation, a 60–70% contracted-capacity target by 2030 and customers seeking tenors to 2031 with possible prepayments and pricing mechanisms [1×: Wccftech] ([[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]]). The debate moves from whether DRAM stays tight in 2027 to at what price booked volumes settle: booked volume is not protected price. For the duopoly it pushes the 'Samsung floods the market' risk out (capex looks committed to LTA volume) while giving hyperscalers a contracted second source that caps the 2029–31 pricing tail. Separately, a reported ~20% cut to Broadcom-designed TPU 8i 2027 targets trims 2027 TPU HBM bits, partly offset by 8t ([[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]); and the dead ~$1T SoftBank approach to SK hynix shows the leader's control is not contestable (government approval, SK Square ~20%) ([[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]]).


## Product-Level Analysis

The historical generational progression (HBM1 → HBM3) is in §Industry History. Spec-level interest is concentrated on what is in production or sampling now (HBM3E, HBM4) and what defines the next inflection (HBM4E, HBM5). The current commercially-relevant data points are below.

### Vendor HBM Product Specifications (Q1 2026 base, status updated December 2026)

| Product | Vendor | Stack | Bandwidth | Capacity | Customer | Status |
|---|---|---|---|---|---|---|
| HBM3E 12-Hi | SK Hynix | 12-Hi | 1.2 TB/s | 36 GB | Nvidia B200, B300 | Volume; ~80% yield |
| HBM3E 12-Hi | Micron | 12-Hi | 1.2 TB/s | 36 GB | Nvidia GB200/300; AMD MI350 | Volume; mid-2025 ramp |
| HBM3E 12-Hi | Samsung | 12-Hi | 1.0 TB/s | 36 GB | AMD MI350 (qualified); Nvidia (HBM3E qualification miss) | Volume to AMD |
| HBM4 12-Hi | SK Hynix | 12-Hi | 2.0 TB/s | 36 GB | Nvidia Vera Rubin (~70% allocation, reported) | Mass production Q1 2026; certification slipped on interface sync, volume moved to Q3; HBM4 overtakes HBM3E in 4Q26 shipments and revenue (guided) |
| HBM4 12-Hi | Samsung | 12-Hi | 2.0-2.6 TB/s (11.7-13 Gbps) | 36 GB | Nvidia Vera Rubin (~30% allocation, reported), AMD MI400 | Mass production Q1 2026; ~80% reported yield; >60% of 2H26 HBM sales guided as HBM4 |
| HBM4 12-Hi | Micron | 12-Hi | 2.0+ TB/s | 36 GB | AMD MI400; Nvidia (minimal in first Rubin wave) | Volume 2026; redesign reportedly slipped 2027 |
| HBM4E 16-Hi | All three | 16-Hi | 2.5-3.2 TB/s | 48 GB | Vera Rubin Ultra (2027); Nvidia Feynman (2028) | SK hynix samples shipped Q2 2026; Samsung 12-Hi HBM4E reportedly passed Nvidia qual (Oct 2026); Rubin Ultra reportedly rethinks 12-Hi HBM4E for 8-Hi HBM4 with separate 2Q27 qualification, and Nvidia lowered the Rubin HBM4 bin to ~9.6 Gbps (Oct 2026) |
| **HiBL 1.0** | Huawei (in-house) | 12-Hi (estimate) | 1.6 TB/s | 128 GB | Ascend 950PR (Q1 2026) | Production; SMIC N+3 process |
| **HiZQ 2.0** | Huawei (in-house) | 16-Hi (estimate) | 4 TB/s | 144 GB | Ascend 950DT (Q4 2026) | Sampling |

### Conventional DRAM Product Hierarchy (April 2026 base, pricing updated December 2026)

| Product Class | Vendor Strength | Process Node | Use Case | Pricing Trajectory |
|---|---|---|---|---|
| DDR5 server RDIMM (64GB/128GB) | Samsung scale leader; SK Hynix 1c-node leader (SK hynix server DDR5 shipments +40% QoQ in 3Q26) | 1b/1c (Samsung 1c yield ~50% pilot, 70% target end-2026, at April 2026) | Hyperscaler general-purpose servers; agentic-AI CPU attach (Vera Rubin CPU DRAM per socket ~3x to 1.5 TB) now the marginal driver | Overshot the April '2x YoY' call (conventional ~5x since 3Q25); 2027 increases decelerate to 0-5% a quarter by 2H27 (TrendForce); customers filled ~50% of requests (Micron Japan) |
| DDR5 client UDIMM | Samsung volume leader | 1a/1b | PC, workstation | +40-50% Q1 2026 QoQ; price now transmits into units (Counterpoint PC shipments −21% Q3, −27% Q4E; Intel plans PC units −12% 2026 / −10% 2027) |
| DDR4 (legacy) | Samsung exits; Micron exits; CXMT, Nanya, Winbond expanding (Nanya Fab 5A: 35.9k wspm phase 1, first wafers 4Q27, up to 50k by 2030) | Mature | Industrial, telecom, embedded | Spot prices doubled 2025; allocation tight through 2027 |
| LPDDR5X (mobile + data center) | **Micron sole-supplier to Nvidia GB300** | 1b | Smartphones, Nvidia data-center superchips | Premium (Nvidia GB200/GB300 LPDDR doubled with rack volume) |
| GDDR7 graphics DRAM | SK Hynix leader; Samsung, Micron parity | 1b | Nvidia GeForce, AMD Radeon, AI training secondary tier | Premium; AI demand consumption rising |

### The "Bit Crossover" Year 2026

By end-2026, HBM bit shipments cross 50% of DRAM bit shipments at SK Hynix and ~40% at Samsung (April 2026 projection). HBM is now the dominant bit-volume product as well as the dominant revenue product at SK Hynix. The bit claim does not reconcile with later wafer data and is better read as a revenue-share statement: TrendForce puts HBM at 23% of the three makers' DRAM wafer input in 2026 rising to ~30% in 2027, and at 3-4x the wafers per bit a 50% HBM bit share is arithmetically out of reach, while Counterpoint shows HBM's share of total DRAM revenue falling in 3Q26 as DDR and LPDDR grew faster. Within the AI server market, HBM + LPDDR5X + DDR5 RDIMM combined consume ~35% of all DRAM wafer capacity globally, a category that did not meaningfully exist 4 years ago.

---

## Acquisitions and New Entrants

### Major M&A History (DRAM Sub-Sector)

| Year | Acquirer | Target | Price | Strategic Rationale | Outcome |
|---|---|---|---|---|---|
| 1998 | Hyundai Electronics | LG Semicon | $2.1B | Korean government-forced post-Asian-crisis consolidation | Created Hynix; later renamed SK Hynix |
| 1998 | Micron | Texas Instruments memory | ~$1B | US DRAM consolidation around Micron | Cemented Micron as #3 globally |
| 1999 | NEC + Hitachi (JV) | DRAM operations merged | n/a | Japanese consolidation against Korean cost advantage | Created Elpida, Japan's last DRAM hope |
| 2009 | (none) | Qimonda bankruptcy | $3B accumulated losses | Failed to compete; German government $500M support insufficient | Capacity absorbed by Samsung/SK Hynix |
| 2011 | SK Group | Hynix (35% stake) | KRW 3.4T | Korean-conglomerate ownership stabilizes #2 player | SK Hynix renamed; financial discipline |
| 2013 | Micron | Elpida | ¥200B (¥60B cash) | Japanese DRAM exit; absorption of remaining Tier-2 | Modern triopoly forms; Micron #3 cemented |
| 2021 | SK Hynix | Intel NAND/SSD (→ Solidigm) | $9B (Phase 1 $6.61B) | NAND vertical integration; QLC enterprise leadership | SK Group #2 NAND; Solidigm 51% QLC share by 2025 |
| 2025 | SK Hynix | Solidigm Phase 2 | $1.9B remaining | Final IP + R&D + workforce transfer (March 2025) | Full Solidigm consolidation |
| 2025 | (Carve-out) | Samsung HBM division reform | n/a | "AI-innovation oriented approach"; $73.2B 2026 capex (April framing; record ₩84.4T reported in 3Q26) | HBM4 mass-production focus |
| 2026 | (IPO, 27 Jul 2026) | CXMT Shanghai STAR | ~$8.6B raised (planned at $4.2B) | Domestic-funded HBM expansion under sanctions | Closed +466% on day one; $540.5B market cap by 14 Aug, the most valuable company listed in mainland China; proceeds fund ¥80.5B 2026 capex |
| 2026 | (Discontinued) | Solidigm IPO carve-out | Target $15-25B valuation (April framing; $150B bake-off chatter by Sep) | Crystallize hidden NAND value inside SK Hynix consolidated cap | Pre-IPO round and US listing halted in Oct on Korean dual-listing pressure; IPO review discontinued on the 3Q26 call citing market volatility |

### New Entrants and Disruptors

**CXMT (ChangXin Memory Technologies), DRAM disruptor:**
- Founded 2016 with Hefei municipal + state-level subsidy backing (~$24B+ cumulative subsidies estimated)
- Achieved 1ynm DDR4 production 2020; 1z (~17nm) DDR4 by 2022; 1alpha (~14nm) by 2024; G4 (16nm) for HBM3 by 2026
- ~3 nodes behind SK Hynix's 1c (~10nm-class) leading-edge
- Total wafer capacity targeted at 300K WSPM by end-2026 (vs SK Hynix ~620K target, Samsung ~750K)
- HBM3E samples to domestic designers with limited production targeted within ~2 months of 28 Oct 2026 at 20–30% yield and HBM3-class performance (superseding the April HBM3 / ~50% yield framing); explicitly copying SK Hynix MR-MUF process
- Shanghai STAR Market IPO completed 27 July 2026, raising ~$8.6B (double the planned $4.2B); 3Q26 preliminary revenue ¥114.7–119.7B (+589–619% YoY) and net profit ~¥54B, so the price leg of the cycle is funding the challenger's capex as much as the incumbents'
- Global DRAM revenue share 10% in 2Q26 and 9% in 3Q26 (Counterpoint); Nomura sees ~18% of global DRAM production by end-2028
- Customer base: Huawei (lead), Cambricon, Biren, Moore Threads (Chinese AI accelerator designers)
- US export-control posture: hard line on HBM as "choke point" per January 2026 framework update; CXMT cannot access leading-edge ASML EUV (no scanners imported); confined to DUV multi-patterning at trailing-edge
- **Pentagon delisting (28 December 2026):** the US Department of Defense removed CXMT from its Chinese military companies list before the June 2027 ban on contractors buying products with listed companies' components. A separate federal purchasing restriction remains until December 2027 and relisting is possible. CXMT produces around 300,000 wafers per month across DDR5 and LPDDR5X, and its memory is reportedly used by Dell, Asus, HP and Lenovo [1×: tomshardware.com]; this modestly erodes the view of CXMT as confined to China in conventional DRAM ([[Research/2026-12-29 - 000660 - CXMT Removed from Pentagon Chinese Military Companies List - news]]).

**Huawei in-house HBM (HiBL/HiZQ), vertically-integrated entrant:**
- HiBL 1.0: 128 GB capacity, 1.4-1.6 TB/s bandwidth, paired with Ascend 950PR (Q1 2026 production; SMIC N+3 process)
- HiZQ 2.0: 144 GB capacity, 4 TB/s bandwidth, paired with Ascend 950DT (commercial release still targeted Q4 2026; DeepSeek is reported to be preparing V5 pre-training on a ≥160,000-chip 950DT cluster in Ulanqab, the first test of whether the in-house stack carries frontier training rather than only inference, per [[Research/2026-11-05 - NVDA - DeepSeek V5 Pre-Train 160K Huawei Ascend 950DT - news]])
- Marketed as "more cost-effective than HBM3E/HBM4E": lower-spec but vertically integrated cost structure
- Dies fabricated by SMIC; packaging by Tongfu Microelectronics (CoWoS-equivalent domestic packaging)
- 2026 die volume target: ~1.6M dies for the Ascend 950 family
- ByteDance committed $5.6B for Ascend 950PR; ~750K-unit shipment target FY2026
- Strategic implication: removes the SK Hynix/Samsung HBM chokepoint for the Chinese AI compute stack, the most consequential supply-chain decoupling event in memory since the 1990s

**YMTC (Yangtze Memory Technologies), NAND vendor with hybrid-bonding patent pool:**
- Primarily NAND (see [[Sectors/NAND Memory & Storage]])
- Wafer-to-wafer hybrid-bonding patent portfolio reportedly larger than SK Hynix and Samsung combined
- Strategic convergence with CXMT plausible: YMTC hybrid-bonding IP applied to CXMT DRAM stacking could enable "Hybrid HBM" pathway bypassing restricted Western packaging tools
- Samsung licensed YMTC's hybrid-bonding patents for V10 NAND (March 2026), the first time Samsung NAND depended on external IP and an Entity-List-restricted vendor

### Why No US/EU/Japan Re-entry

The DRAM industry has not seen a meaningful new entrant in 30+ years (CXMT excepted, and only with state subsidy). Three structural barriers:

1. **Capital intensity**: A modern DRAM fab requires $20-30B with 5-7 year payback under best-case pricing
2. **Process knowledge**: 1c DRAM EUV process mastery requires 8-15 years of cumulative engineering; Samsung's 50% pilot yield (early 2026) reflected this learning curve even with record capex available
3. **Customer qualification**: Hyperscalers and Nvidia require 12-18 month qualification cycles with sustained reliability data, a barrier YMTC and CXMT face in international markets, and that protects the triopoly globally

**The CXMT IPO + Huawei HiBL combination is the first credible new-entrant ecosystem in 30 years.** Whether it remains a sanctioned domestic-only ecosystem (base case through 2028) or merges into the global supply chain (low-probability scenario) is the binary question for the long-term DRAM market structure. Reported CXMT use by global PC makers and the December 2026 Pentagon delisting show some movement between the two outcomes for conventional DRAM, while HBM and equipment controls still largely separate the markets ([[Research/2026-12-29 - 000660 - CXMT Removed from Pentagon Chinese Military Companies List - news]]).

**CXMT HBM3E yield moves faster than priced (2026-12-09).** Morgan Stanley (5 Dec) estimates CXMT began HBM3E mass production in November at ~40% initial yield against the 20–30% market expectation [1×: Morgan Stanley via M Today], with Chinese media targeting 50–70% by Q2 2027 (unrealised). Samples still perform closer to HBM3, and Morgan Stanley sizes 2027 domestic HBM3E at ~800k accelerators with shortage through 2027, so the entrant is a parallel-market substitution story (Industry - Semiconductors #16) before it is an export-price threat; the falsifier for #17's 'no price break' read is CXMT quoting below Korean suppliers outside China ([[Research/2026-12-09 - 000660 - CXMT Begins HBM3E Mass Production at 40pct Initial Yield Morgan Stanley - news]]). The incumbent response is moving to the customer-design layer: SK hynix is building US/Japan/Taiwan AI R&D hubs around a TSMC logic base die from HBM4, while Counterpoint has its HBM revenue share at 50% in Q2 2026 from 64% a year earlier ([[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]]).

---

## Macro Shifts

### 1. AI Accelerator Unit Growth Binds HBM Demand (Current — Structural)

HBM demand is now mechanically tied to AI accelerator unit shipments × HBM-content-per-GPU. Both are accelerating:

| Driver | 2024 | 2026E | 2030E | Compounding Factor |
|---|---|---|---|---|
| Total HBM revenue | $17B | $42-62B (Goldman ~$60B, Nov 2026) | $90-101B (Yole, April framing; Goldman now models $200B in 2027 and $237B in 2028) | Yole CAGR 33% now looks conservative on price alone |
| HBM as % of DRAM revenue | 18% | 33% (April forecast; HBM's share fell in 3Q26 as conventional DRAM revenue grew faster, with total DRAM revenue near $200B in the quarter) | 50%+ | Inversion of historical commodity-DRAM dominance |
| HBM content per Nvidia GPU | 80GB (H100) | 192GB (B200) → 288GB (Rubin) | **1TB (Rubin Ultra HBM4E)** | 12.5x in 6 years |
| HBM content per AMD GPU | 192GB (MI300X) | 288GB (MI350) → 432GB (MI400) | 600GB+ (MI500) | 3.1x in 5 years |
| AI capex (hyperscaler) | $256B | $602B (CreditSights top five, April framing); J.P. Morgan now $697B | $1T+ (Goldman ~$1.2-1.3T by 2028, with memory near 40% of it) | 4x in 6 years |

**The supply side is structurally constrained through 2027.** The April question of how 2027 allocations would settle has been answered by contract: SK hynix has 2027 HBM volume and price finalised with major customers and LTAs covering more than half of 2027–28 capacity, Samsung reports 2027 HBM sold out with LTAs at 10 customers and 2027–29 output mostly booked, and Micron has calendar-2027 HBM mostly under agreement at significantly higher YoY prices. M15X reaches full HBM4 capacity by end-2026, but Samsung's Onyang back-end fab starts only in June 2028, so 2028 (P5, Yongin, Onyang, CXMT) remains the earliest year supply may catch demand, and the live dispute is now whether 2028 is a shortage year (Micron Japan, Samsung, HPE) or a roll-over year (Goldman, TrendForce's 1Q28 base case).

### 2. CoWoS Packaging as the True AI Bottleneck (Current — Structural)

HBM dies are useless without TSMC CoWoS (Chip-on-Wafer-on-Substrate) integration with the GPU/ASIC. CoWoS capacity is the binding constraint, not HBM dies:

| Year | TSMC CoWoS Capacity | Status | Limiter for AI Compute |
|---|---|---|---|
| 2024 | 35K-40K WSPM | Baseline | Nvidia pre-booked 60-65% |
| 2025 | 75K-80K WSPM | +100% YoY | Sold out |
| 2026E | 100K-130K WSPM | +60-80% YoY (TSMC quadrupling) | Tight; CoWoS-L sold out, OSAT partners (ASE CoWoP) stepping in |
| 2027E | ~228K WSPM average (Goldman, Oct 2026: 2.73M wafers/yr); UBS ~260K exit | ~4x 2025 on Goldman's own 56K 2025 average | Near-balance signalled from August 2026; the binding constraint migrates to HBM and LPDDR content |
| 2028E | ~290K WSPM average (Goldman: 3.48M wafers/yr) | ~+27% | Coincides with the 2028 memory supply wave |

The 2027 row was ~150K WSPM in the April framing; Goldman's path roughly quadruples capacity from 2025 to 2027 ([[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]]), which is why the vault's Industry #1 bottleneck read has moved from CoWoS to memory content. Nvidia pre-booked 60-65% of TSMC's 2026 CoWoS output (April estimate; later reporting says >50%); AMD secured ~11% for MI400. **Without CoWoS, HBM dies sit on shelves.** This makes TSMC the upstream constraint for HBM revenue realization, capturing 30-40% gross margin on every CoWoS wafer that contains HBM.

### 3. ASML EUV Equipment as Upstream Equipment Dependency (Current — Locked-in)

1c DRAM (10nm-class) requires extensive EUV layers. SK Hynix placed a $7.9B ASML order in 2025 to enable 1c capacity expansion (160-190K WSPM by end-2026, 800% expansion). ASML installed the **first commercial High-NA EUV system at SK Hynix's Icheon DRAM fab in September 2025**, ahead of any logic foundry. 1c uses at least 5 EUV layers (vs 3 in 1b). ASML captures ~8% of SK Hynix's DRAM capex as pure equipment margin. Samsung and Micron similarly committed to 1c EUV ramps.

**ASML is the equipment-layer monopolist**; see [[Theses/ASML]] (if exists) and [[Sectors/Semiconductor Capital Equipment]]. No 1c DRAM scaling without ASML. No HBM4/HBM4E without 1c DRAM. Equipment-layer pricing power passes through to HBM cost structure. Epoch AI estimates that Nvidia will take about 8–9% of global EUV output by Q2 2027, about 5% through HBM and 3.6% through logic [1×: tomshardware.com] [est.]. The burden differs by supplier: Micron still prints current HBM on DUV, whereas SK hynix and Samsung use EUV on 4–7 layers of HBM3E and HBM4 [1×: tomshardware.com], giving Nvidia a lithography reason to diversify toward Micron until all three use EUV in HBM4E. The roughly $8 billion of SK hynix EUV purchases cited in the same report may be the $7.9B order above and is not added to it ([[Research/2026-12-29 - 000660 - Nvidia HBM to Take More EUV Capacity Than Logic by Q2 2027 - news]]).

### 4. The 3:1 Wafer Penalty — Structural Cross-Cannibalization (Current — Worsening)

To produce one wafer of HBM-grade DRAM, vendors sacrifice three wafers of standard DDR5. As HBM shifts from 18% (2024) → 33% (2025) → 50%+ (2030E) of DRAM revenue, the bit-shipment penalty cascades:

- 2026: HBM consumes ~20% of global DRAM wafer capacity (TrendForce: 23% of the three makers' wafer input) but generated a share of revenue that fell in 3Q26 as conventional DRAM prices outran HBM's annual contracts
- Server DDR5 RDIMM (64GB/128GB) experiences allocation rationing: hyperscalers received only 40-60% of ask in 1H26, and Micron Japan says customers still get ~50% of requested DRAM in 2027-28, on requests it regards as inflated
- Client DRAM (PC, mobile) overshot the April call of 'doubled YoY by late 2026' as conventional DRAM ran ~5x from 3Q25 (Bernstein), and price has now transmitted into units: HP PC units −29% on revenue +14%, Intel planning industry PC units −12% in 2026 and −10% in 2027, Xiaomi's 2027 target cut to ~90M from ~120M
- Smartphone OEMs (Samsung, Apple supply chain) downgrading specs to manage memory cost, while Apple has reportedly locked a 4-5 year DRAM supply deal with Samsung

The 3:1 penalty is the mechanism by which the AI memory cycle generates pricing power across the entire DRAM stack, not just HBM. **DDR5 profitability surpassed HBM3e in Q1 2026** for the first time since 2024; by 3Q26 the inversion had widened rather than closed and has become consensus (pure-commodity Nanya at 85.7% gross margin), so the non-consensus question is no longer whether commodity out-earns HBM but whether the 3:1 penalty stops binding in 2028 when HBM wafer share plateaus near 30% and P5, Yongin and CXMT capacity arrives.

### 5. Geopolitical Bifurcation (Structural — Accelerating 2026)

US policy moved in two directions at the end of December 2026: Trump will allow the tightened China chip export-control bill to become law on 1 January 2027 without signing it ([[Research/2026-12-29 - 000660 - SK Hynix and Samsung Stocks Slide in Asias First Trade on Trumps Chip-Bill Flip - news]]), while the Pentagon removed CXMT from its military companies list on 28 December ([[Research/2026-12-29 - 000660 - CXMT Removed from Pentagon Chinese Military Companies List - news]]). The separate approvals for US equipment at the Korean makers' Chinese plants expire on 31 December 2026 [1×: 247wallst.com].

The DRAM/HBM market is bifurcating along US-aligned vs PRC-aligned supply chains:

| Pool | Vendors | Equipment Access | Customer Base | HBM Capability |
|---|---|---|---|---|
| US-aligned (95%+ of merchant supply) | SK Hynix, Samsung, Micron | ASML EUV, AMAT, LRCX, TEL, KLA full access | Nvidia, AMD, Broadcom, AWS, Google, Meta, Microsoft + global enterprise | HBM3E, HBM4 production; HBM5 development |
| PRC-domestic | CXMT, Huawei (HiBL) | DUV multi-patterning + domestic AMEC, Naura, Maxwell tools; export-controlled from EUV | Huawei Ascend, Cambricon, Biren, Alibaba, Tencent, ByteDance, domestic enterprise | HBM3E samples / limited production at 20–30% yield (CXMT late 2026; HBM3-class performance); HiBL/HiZQ vertically integrated for Ascend |

The US Department of Commerce updated its export-control framework in January 2026, maintaining HBM as a "choke point" technology with case-by-case review for some chips. The bifurcation is now de facto permanent through at least 2028 absent major policy change. The US policy pressure has since turned onto the Korean incumbents themselves: the USTR's 25 November Section 301 overcapacity finding exempts semiconductors from the proposed Korea tariff, but the accompanying push to onshore SK hynix's next front-end capacity (possible cuts to the 35% US tax credit, a request to make DRAM at Intel's stalled Ohio site, tighter tool shipments to Dalian) is a capex-mix and return-on-capital risk rather than a tariff, and the USTR put on record an 'expert' forecast that memory prices peak in 2027 and SK hynix's 2028 revenue falls 45% ([[Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news]]).

**The Korean memory dependency on Japanese chemical inputs (fluorinated polyimide, photoresist, hydrogen fluoride) was largely diversified post-2019 trade dispute.** Korea sourced 87.9% of HF from Japan pre-dispute, dropped that to ~30% by 2022 via Belgian/US/Taiwan substitution. This historical episode informs how supply-chain dependencies get re-priced rapidly under geopolitical stress; the reverse case (US dependency on Korean HBM) does not have an equivalent fast-substitute.

**April 2026 Iran War overlay: photo-materials supply chain reactivated as a tail risk.** The Strait of Hormuz blockade cut 40%+ of Japan's naphtha supply; 6 of 12 Japanese NCCs entered production cuts; propylene → Propylene Oxide → PGME/PGMEA solvent production collapsed. Japanese suppliers Shin-Etsu Chemical, Tokyo Ohka Kogyo (TOK), JSR, Fujifilm, and Nissan Chemical notified Samsung Electronics and SK Hynix through their Korean subsidiaries of PR/BARC/SOH/HBM-temporary-bonding-adhesive supply disruptions. This is distinct from the 2019 episode in two ways: (i) HBM temporary-bonding adhesives are directly named as at-risk, creating a clean causal chain to HBM3E/HBM4 fab output; (ii) Korean alternative PGMEA producers (Chemtronics, Jaewon Industrial) exist but need PCN requalification (~1 year standard, longer for leading-edge 1c DRAM / HBM4 12-Hi). Taiwan PR/BARC localization is farther along than Korean per the source, implying TSM is less exposed than Samsung/Hynix but not zero. The risk was unpriced in consensus HBM revenue estimates for 2026 at April 2026; the 2026 HBM4 shortfalls that did occur were attributed to Rubin timing and interface-sync tuning rather than materials, and no vault source since May records a photo-materials-driven output loss, so the tail has not converted into lost output. See [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]].

### 6. The Taiwan Tail (Binary Structural Risk)

SK Hynix and Samsung HBM dies → Taiwan TSMC CoWoS integration → Nvidia/AMD silicon → global AI compute. A China-Taiwan kinetic event invalidates 60-80% of HBM end-market demand for 12-24 months until non-Taiwan CoWoS-class capacity can be rebuilt. SK Hynix and Samsung have **no public disclosed hedge** to this concentration. See [[AI Bubble Risk and Semiconductor Valuations]] §2026-04-19 update: TSMC stress-test rated permanent impairment at -85-92% under invasion; HBM revenue collapses synchronously with TSMC output collapse.

### 7. Algorithmic Compression Risk (Bear-Case Optionality)

TurboQuant (Google, March 2026): 6x KV-cache compression, zero accuracy loss. DeepSeek MLA: 93.3% KV-cache reduction. Both compress dynamic memory (KV cache) but not static (model weights). Per Jevons Paradox + 2026 supply reality:
- Initial market reaction: SK Hynix -6.23% intraday, Samsung -4.71% (March 24-25, 2026)
- Analyst consensus pushback: efficiency expands AI deployments; total memory demand rises despite per-token efficiency
- Long-term unresolved: if compression algorithms continue to compound (e.g., 2-bit weight quantization at <1% accuracy loss), HBM demand inflection point shifts forward by 12-24 months
- Contrarian bear: TurboQuant-class compression deployed at scale could compress 2027-2028 HBM demand growth from forecast +30-40% YoY toward +10-15% YoY, invalidating the AI memory supercycle

See [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]] and [[Research/2026-01-15 - AI Compute and Memory Demands - HBM Shortage]].

### 8. Materials Moat — Namics EMC Exclusivity and JEDEC Height-Spec Relaxation (NEW — Structural, 2026-05-11)

The MR-MUF vs TC-NCF vs hybrid-bonding debate is widely framed as a process-technology contest. The non-consensus reframe per [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: **the moat is supplier-anchored, not process-anchored**.

**Namics (Japan): SK Hynix exclusive epoxy molding compound (EMC) supplier.** MR-MUF's thermal-performance advantage over Samsung's TC-NCF is delivered by a proprietary Namics EMC formulation that no other supplier has qualified at production thermal envelope. Namics' contract with SK Hynix is approaching expiration. Three scenarios:

| Scenario | Probability | Impact on SK Hynix HBM Differentiator |
|---|---|---|
| Namics renews exclusivity through ≥2028 | ~55% | MR-MUF moat intact through HBM4/4E/HBM5 first-gen 20-Hi; SK Hynix margin advantage persists |
| Namics negotiates shared supply (SK Hynix + Samsung/Micron) | ~30% | MR-MUF moat collapses; SK Hynix loses ~$3-5B HBM gross profit annually as Samsung/Micron equivalence develops |
| Non-renewal, alternate-supplier transition (Nagase ChemteX, Resonac) | ~15% | Multi-quarter MR-MUF disruption; SK Hynix forced into accelerated hybrid bonding adoption |

**Renewal is the highest-leverage near-term tell** for the SK Hynix differentiator thesis. No renewal, sharing or transition has been disclosed as of December 2026, and the tell has become more load-bearing rather than less, because the industry-wide deferral of hybrid bonding to 16-Hi HBM4E+ extends SK hynix's dependence on MR-MUF just as the exclusivity contract runs down.

**JEDEC HBM4 height-spec relaxation 720→775→900µm extends MR-MUF runway by ~1-2 years.** Each 25µm of thermal-budget cushion buys ~1 generation of MR-MUF extension before hybrid bonding becomes architecturally mandatory. Under the 900µm spec:

| HBM Gen | Stack | MR-MUF Feasibility | Hybrid Bonding Status |
|---|---|---|---|
| HBM4 12-Hi | 720µm | ✓ SK Hynix sole-source | Not required |
| HBM4E 16-Hi | 775µm | ✓ Production (2026-2027) | Optional (Samsung leap-frog attempt) |
| HBM5 first-gen 20-Hi | 900µm | ✓ Likely production (2028-2029) | Pilot/parallel |
| HBM5+ 24-Hi | >900µm | ✗ Architecturally infeasible | **Mandatory** (2029-2030) |

This pushes the Samsung leap-frog window from 2027-2028 to 2029-2030. SK Hynix's March 2026 BESI Kinex order is **logic-line/2nm primary with dual-use HBM5 hybrid-bonding qualification path**, not a direct HBM5 production order. The "MR-MUF is temporary cushion" framing is now too aggressive; MR-MUF is a 2024-2029 process moat anchored by Namics, with hybrid bonding inflection moving to HBM5+ 24-Hi at decade-end.

**Dual-sourcing waterfall framework (NEW)**: HBM customer-side dual-sourcing follows a 3-stage waterfall: (1) qualification (Samsung HBM4 "best scores" Q1 2026), (2) production allocation (Vera Rubin ~70/30/0 SK Hynix/Samsung/Micron initial), (3) parity pricing (forward, conditional on Samsung 1c yield clearing 70%). Stages 1-2 are visible and partially complete; stage 3 (true parity) only materializes when secondary-supplier yields clear the 70% threshold, which compresses SK Hynix's blended HBM gross margin from 60%+ toward 40-45% at HBM5 inflection (2029-2030, not 2027-2028). By December 2026 the yield gate has reportedly been crossed at HBM4 (Samsung ~80%) and stage 2 has run further than the 70/30 split implied (Samsung 33% of HBM revenue in 2Q26), yet stage 3 has not printed as margin compression because 2027 HBM is re-struck upward under annual LTAs; the waterfall thus holds in sequence but runs ahead on share and behind on price, and the LS cut of SK hynix's 2027 HBM operating margin assumption from ~80% to ~60% is the first sell-side attempt to date stage 3.

---

## Investor Heuristics

For the full SK hynix position we give more weight to committed bits actually taken at the reset price than to the years covered by an agreement. The broker’s two quarters of +5% DRAM pricing in [[Daily Intel/2026-12-08 - Theme Tracker]] are estimates, not a triggered exit or a validated floor; compare bit shipments with inventories and the same product’s realised price as PC buyers trim configurations. If US cloud buyers stop absorbing deferred Chinese orders, commodity and contracted HBM may turn at different dates. See [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]].

### What Is Priced In (Consensus)

1. **HBM supercycle through 2026-2027.** Sell-side targets averaged KRW 1.43M for SK Hynix in April 2026 (Mirae 1.37M, Samsung Securities + IBK 1.8M, high-end 2.5M); the stock went through that range, peaked at ₩2,987,000 intraday in June and printed ₩1,681,000 on 1 Dec (Live Portfolio; late-November research notes cite ~₩1.11M, an unreconciled gap), with the average target ~KRW 3.16M across 39 analysts by August and cuts since (DS to ₩2.64M in October). Bank of America designated SK Hynix as memory industry "Top Pick" for the 2026 supercycle. Macquarie's call that the cycle extends through 2027 is now the base case of the suppliers themselves, and the consensus argument has moved to whether 2028 rolls over (Goldman cut Samsung and SK hynix targets by up to 43% on a 2028 conventional DRAM/NAND roll-over), so what is priced at a 4.7x NTM P/E is the end of the cycle, not its extension.

2. **SK Hynix maintains HBM leadership (April 2026 consensus, since reversed).** In April, Goldman Sachs called ">50% HBM share through 2026" and UBS 70% of Rubin HBM4, with Q1 2026's 57% treated as the trough. By the fourth quarter the sell-side had moved to the erosion view: JP Morgan has SK hynix at 60% (2025) → 46% (2026) → 41% (2027), UBS has Samsung at 41% of 2027 bits against SK hynix's 39%, LS cut its 2027 HBM operating margin assumption from ~80% to ~60%, and Counterpoint expects Samsung to take the HBM lead in 2027.

3. **Samsung HBM4 recovery validated.** Morgan Stanley projected Samsung 2026 EPS +150% YoY on HBM4 + DRAM combined, and the 30% Rubin allocation was treated as the baseline, not the upper bound. Both were conservative: Samsung's 3Q26 preliminary printed ₩195T of revenue and ₩107.4T of operating profit, it retook #1 in DRAM revenue (38%) and reached 33% of HBM revenue in 2Q26, so the recovery is now priced as share gain, and the open question is how much of that operating profit Samsung's own device division gives back as memory costs it as a buyer.

4. **2026 DRAM market growth +51% YoY.** Bank of America "supercycle similar to 1990s boom." Nomura forecast memory market +98% YoY to $445B in 2026. Both April forecasts proved far too low: Counterpoint has global DRAM revenue near $200B in 3Q26 alone, ~5x a year earlier, on bit growth of only ~4% QoQ, a pricing super-cycle rather than a volume cycle.

5. **CXMT as a 2027-2028 risk factor.** Most sell-side models include CXMT as a future bear-case scenario, not an active 2026 concern; the July 2026 STAR listing (~$8.6B raised, $540.5B market cap by August) and ¥80.5B 2026 capex have pulled the commodity-DRAM version of that risk into the 2028 supply wave, while CXMT's HBM remains a 20–30%-yield domestic product.

### What Is Not Priced In (Non-Consensus)

**1. Incumbent Erosion path: SK Hynix 62% → 45% by 2030 is a structural regression, not a cyclical dip.** Sell-side extrapolates current 57% forward as if MR-MUF, 1c yield (~80%), and Nvidia cycle familiarity constitute a durable moat. Gemini's HBM4 Market Canvas projects Samsung "U-Shape Recovery" (24% → 33% by 2030) and Micron "Steady Climb" (15% → 21% by 2030) erode SK Hynix from 58% → 45% within five years. **Once Samsung's 1c yield crosses 70%, Nvidia's posture shifts from "SK Hynix preferred" to "dual-source at parity pricing"**, which compresses SK Hynix's blended HBM gross margin from current 60%+ toward 40-45%. This is the single most important non-consensus call. See [[Theses/000660 - SK Hynix]] §Non-consensus #1. December 2026 update: the call has migrated from non-consensus to consensus faster than the 2030 path assumed, with sell-side share forecasts now at 39-46% for SK hynix by 2026-27 (Priced-In #2), so the variant view has inverted; the mispriced variable is now whether share loss carries the margin loss the erosion model assumes, given that SK hynix's 2027 HBM is re-struck at higher prices under LTAs and Bernstein reads the 3Q26 revenue gap as price-reset timing rather than bit share ([[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]).

**2. The packaging hierarchy inverts at HBM5.** MR-MUF is a process moat, not an architectural one. At 20-Hi (HBM5, 2028-2029), MR-MUF physics break down; hybrid bonding becomes mandatory. SK Hynix's March 2026 BESI Kinex order = explicit acknowledgment that the company is buying insurance, not extending dominance. Samsung's hybrid-bonding lead at 2-3 years could leap-frog SK Hynix at HBM5. The market reads MR-MUF as a permanent advantage rather than a temporary cushion. See [[Theses/000660 - SK Hynix]] §Non-consensus #2. **2026-08-27 addendum:** custom base die on leading-edge logic is a *second* inversion that does not wait for 20-Hi — Viks: even at lower stacks the B-die is the differentiator. Jason's unconfirmed "TC-NCF in HBM4 now" would pull the first inversion forward by a generation if a second source confirms. December 2026 status: Samsung's hybrid-bonding leap did not happen at HBM4 (the May-June decision resolved into deferral to 16-Hi HBM4E+ and HPB), so the inversion's timing has slipped while its likely mechanism has shifted to the buyer-owned base die; the November report of SK hynix planning Besi bonders for its next HBM means the incumbent is buying the same tools at the same time, which weakens the 'leap-frog' leg more than the 'MR-MUF is temporary' leg.

**3. CXMT is the wrong-timing bear case.** Consensus bears treat CXMT 2027-2028 ramp as the threat. Reality: CXMT is 3 nodes behind on DRAM and its only HBM product is a captive HBM3E part entering limited production at 20–30% yield in late 2026 with HBM3-class performance ([[Research/2026-10-29 - 000660 DRAM - CXMT Ships HBM3E Samples Eyes Limited Production Within 2 Months Despite 20-30pct Yields - news]]). The genuine threat is **commodity-DRAM commoditization 2028-2029**, which compresses SK Hynix's $40B commodity-DRAM segment from 30-35% gross margin to 15-20%. HBM (60%+ gross margin, the earnings engine) is insulated through at least 2028 by 1c-node gap. The bear case that matters in 2026 is Samsung Rubin allocation expansion, not CXMT. Consensus conflates these and mis-prices the nearer threat.

**4. The DDR5/HBM profitability inversion.** Q1 2026: DDR5 profitability surpasses HBM3e for the first time in two years (TrendForce). Server DDR5 64GB RDIMM doubles YoY by late 2026 while HBM3e ASPs decline 5-15% on three-supplier competition. Samsung's commodity-DRAM scale becomes the cyclical winner, not the cyclical laggard. Sell-side models the inverse, assigning premium multiples to HBM-pure exposure when the cyclical leader is moving toward Samsung's commodity strength. Outcome by December 2026: the call was right in direction and wrong in magnitude on both legs, as conventional DRAM ran ~5x from 3Q25 rather than doubling while HBM3E held flat on legacy contracts rather than falling, and Samsung did take #1 in DRAM revenue; the call has since migrated to consensus, and the residual edge is the reversal, with the 2027 HBM re-strike and 0-5% quarterly commodity increases in 2H27 handing the margin lead back to HBM ahead of the 2028 commodity supply wave.

**5. The Solidigm carve-out re-rating is unpriced.** SK Hynix paid $9B for Solidigm in 2021. At 51% QLC market share + $3.34B Q3 2025 quarterly run-rate, Solidigm standalone valuation = $15-25B. A 2027 IPO crystallizes $6-15B of hidden value and resets parent multiple by separating 15% EBITDA-margin NAND from 80% EBITDA-margin DRAM/HBM. Sell-side blended 8x EV/EBITDA on SK Hynix; sum-of-parts (DRAM/HBM 12x + Solidigm 8x) argues 10-11x, a 20-30% re-rating independent of HBM share trajectory. The catalyst is off for now: after Korean dual-listing pressure halted the US pre-IPO round in October, SK hynix discontinued the IPO review on its 3Q26 call, citing market volatility, so the hidden value stays inside the consolidated multiple and the parent's ₩100T 2026 return programme becomes the substitute route to crystallising cash value.

**6. Custom HBM (foundry-fabricated base dies) creates vendor lock-in that makes share losses sticky in either direction.** A hyperscaler's HBM4 base die fabricated at Samsung 2nm cannot port to TSMC for SK Hynix HBM4, and vice versa. This makes 2026 HBM4 share allocation structural for 3+ year GPU/ASIC roadmaps. Counter to the consensus framing of "Nvidia/AMD will dual-source on price every cycle," the HBM4 allocations are now sticky. SK Hynix's 70% Rubin lock-in is durable through 2028; Samsung's 30% is similarly defended. **Custom HBM share grows 82% YoY in 2026, reaching ~33% of total HBM market**; the unpriced lock-in is the single largest counter to the Incumbent Erosion thesis. This heuristic has been weakened on both of its premises by December 2026: the 70% Rubin figure was never disclosed and SK hynix's HBM revenue share fell to 50% by 2Q26, and the buyer-designed base die (Nvidia NV-HBM on TSMC N3, Google's MediaTek base die for 2028) moves the lock-in from the memory vendor to the GPU/ASIC designer, so what remains sticky is the annual LTA volume rather than the base die, and the counter to Incumbent Erosion now rests on contracts, not on foundry choice.

**7. The Huawei HiBL + CXMT bifurcation is more consequential than consensus models.** China's vertical-integration of in-house HBM + domestic GPU + domestic packaging removes the SK Hynix/Samsung chokepoint for the China AI compute stack. ByteDance's $5.6B Ascend 950PR commitment is the first major hyperscaler-class order outside the SK Hynix/Samsung HBM ecosystem in 10+ years. The China-domestic pool may reach 15-20% of global HBM bit demand by 2028, cleaving global HBM into two non-interchangeable markets. Implication: SK Hynix/Samsung lose the China HBM TAM permanently; Western HBM pricing power retains for the addressable ~80% of global TAM.

**8. The TurboQuant/algorithmic-compression risk is currently mispriced as bullish.** Consensus: Jevons Paradox absorbs efficiency gains, total HBM demand rises. Counter: if compression algorithms compound (TurboQuant 2-bit weights, MLA, KV-cache offload to CXL), 2027-2028 HBM demand growth could decelerate from +30-40% YoY to +10-15%. The market absorbed the March 24, 2026 TurboQuant shock (-6.23% SK Hynix) within a week and re-anchored on Jevons; a follow-on breakthrough has unmodeled tail risk for the supercycle thesis.

**9. The Korean equity multiple re-rating is a real but partial path to upside: a material slice of the discount is a rational price for the SK Group control-ownership wedge, not pure mispricing.** SK Hynix at ~6-8x forward vs Micron at 11-14x on equivalent 2026 earnings (April 2026; 4.7x NTM by the 1 Dec Live Portfolio print) is the largest single-stock discount in global semis, and multiple expansion (not earnings revision) is the asymmetric driver consensus prices as fixed (precedent: 2016-2017 KOSPI re-rate). The 2026-08-14 governance deep-dive ([[Research/2026-08-14 - 000660 - SK Group Governance and Minority Cashflow Risk - deep-dive]]) sharpens the non-consensus call: SK Hynix is the cash engine at the base of a Chey → SK Inc. → SK Square → Hynix control pyramid where the family holds ~1% of Hynix economics but commands the board, the control-ownership wedge that makes minority-cash diversion (golden-dividend pipeline upstream to SK Square/SK Inc., the $500B SK Group-Nvidia co-investment, SK On as a standing cash call) a structural incentive. A rational component of the discount therefore prices that wedge and will not fully close until the structure simplifies on minority-fair terms; an SK Inc./SK Square merger at a contested ratio is the forward risk (2015 SK C&C/SK Holdings merger, NPS-opposed, is the precedent). The spring-loaded, mispriced slice is the discount above the rational wedge price, bounded and improving at the margin by Korea's July-2025 Commercial Act §382-3 (director fiduciary duty extended to shareholders), the ring-fenced SK On rescue, ~54% foreign ownership + SEC-reporting ADR, and the ₩100T / 50%-of-FCF pro-rata return program (the strongest disconfirming datapoint that the controller is distributing broadly, not diverting). See [[Theses/000660 - SK Hynix]] §Risks #12-13.

**10. Commodity DRAM is currently the best-margin business in memory, and it is pulling capital.** Consensus treats commodity DRAM as a residual that HBM starves of wafers. Counter: pure-commodity Nanya printed 85.7% GM / 80% OM in 3Q26 [1×: investing.com] and is turning those rents into a TWD 346.6B, 35.9k→50k wspm fab underwritten by AI LTAs, landing 4Q27 on top of CXMT's ramp. The ASP +>60% QoQ was a one-time July LTA re-strike (bits −MSD; shipments flat until 4Q27), not a re-acceleration of the contract index (+58–63% → +13–18% → +10–15%). Read: near-term earnings support, but record margins + record capex is the late-phase tell (#3/#7), and the 2028 commodity-margin bear for 000660/MU/the DRAM sleeve starts from ~80%, not 30–35% ([[Research/2026-10-14 - DRAM 000660 - Nanya Q3 85.7pct GM ASP Plus 60pct LTA Pricing - earnings]]).

**11. "Sold out" is a contract-structure claim, not a price claim.** (added 2026-11-01) SK hynix's "effectively sold out through 2029" decomposes into >50% of 2027–28 capacity under LTAs with 14 customers (typically five years, price floating inside a per-customer market-linked band [1×: Evertiq]) plus demand still under negotiation; Samsung reports 2027 HBM sold out with LTAs at 10 customers and record KRW 84.4T capex ([[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]). Consensus reads "sold out" as fixed-price visibility; the bands make it a damped floor. Corollary from the same week: SanDisk fell 13.5% on a beat with ~half of FY27 bits contracted ([[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]) — the market still gives contracted memory revenue no durability premium, which is the gap L1-style theses depend on and also the reason second-derivative prints still move the stocks.

**12. Back-end capacity is the HBM supply clock; read fab ground-breakings by start date, not won headline.** (added 2026-11-13) Samsung's Onyang back-end fab (46T won [1×: SEDaily]; a 56T headline is unreconciled) starts in June 2028, while its HBM4E pledge is H1 2027 on existing lines. So 2027 allocation is fought on installed capacity and 2028 is when new supply lands, alongside CXMT and 4F². Country export data (KCS 1–10 Nov +331% YoY) confirms the demand side without a company split ([[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]]; [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]]). Samsung's stated Q3 HBM share (high-30s) conflicts with the Bernstein 22 Oct revenue-share read: flagged, not merged.

**13. Buyer-mix diversification is a price lever, not only a demand risk.** (added 2026-11-15) Consensus sold [[Theses/000660 - SK Hynix]] on the Huang exit (foreign net selling ₩471.4B on 13 Nov after ₩872B) on the view that losing Nvidia's founder hurts the most Nvidia-tied supplier most. KSIA's on-record line ("where are those alternatives?") and the buyer-mix forecasts (Nvidia 66% of HBM demand in 2025 → 57% in 2026e → 37.3% in 2027e per Morgan Stanley, Google 36%) say the opposite: with SemiAnalysis's 2027 HBM4 split ($3.00–3.30/Gb to Nvidia vs $3.70–4.10/Gb to others [est.]), every point of mix leaving Nvidia lifts the blended price. The catch is the one this section already names: contracts, not share, set value, so the gain only shows as non-Nvidia volume is signed, and the 2028 back-end wave (heuristic #12) is what reverses it. Peer read: same direction for Samsung and [[Theses/MU - Micron Technology]] as co-suppliers; no peer assumption contradicted ([[Research/2026-11-13 - 000660 NVDA DRAM - Nvidia CEO Exit Could Give South Korean Chipmakers Greater Leverage in HBM Supply Deals - news]]).

**14. Supply discipline now carries legal cost, and the leader is adding back-end capacity anyway.** (added 2026-11-16) Consensus prices triopoly restraint as a pure market outcome. On 14 Nov the N.D. Cal. court let a Sherman Act §1 class action proceed against Micron, Samsung and SK hynix, accepting as plausible plus factors the exact behaviour the cycle bull relies on (no expansion at record prices, refused conventional-DRAM LTAs, HBM lock-ups, same-quarter DDR4 wind-downs, Jan 2026 vetting); answers are due 7 Dec, CMC 12 Jan 2027 [2 sources]. The same week ETNews reported SK hynix pulling HBM4 back-end POs forward to Q1/H1 2027 at P&T6 (>20k wpm, ~13% of its end-2025 HBM base [est.]) [1×]. The heuristic: discovery gives every member a reason to be seen competing, so read capacity announcements and conventional-LTA signings in 2027 partly as litigation behaviour, not only as demand response. Base rate against a break: the 2002–07 DOJ pleas disciplined the oligopoly rather than ending it, and back-end adds produce no DRAM bits without front-end wafers. Peer read: [[Theses/MU - Micron Technology]] is named for the Crucial closure (logged); [[Theses/6857 - Advantest]] gets a supportive back-end order read-through (logged); NAND names ([[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]]) are outside the case ([[Research/2026-11-15 - 000660 DRAM MU - Judge Denies Motion to Dismiss DRAM Price-Fixing Lawsuit Against Micron Samsung SK hynix - news]]; [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]]).

**15. 2027 is three memory markets, not one; 2028 is where the cycle question moves.** (added 2026-11-19) Consensus trades DRAM, HBM and NAND as one upcycle. TrendForce's Seoul roadshow splits them: HBM $2.05/GB (2026) → $3–5.5/GB (2027) as HBM takes ~30% of DRAM wafers; commodity DRAM gains decelerate every quarter to 0–5% by Q3 2027; NAND declines from Q2 2027 as YMTC's Wuhan Fab 3 ramps ([[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]]). SemiAnalysis agrees on HBM bits but lowers its HBM price assumptions and cuts 2028 HBM shipments ~30% ([[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]). Samsung + SK hynix enter that with ₩329T of cash after ₩88T of 9M capex ([[Research/2026-11-19 - 000660 LRCX AMAT KLAC - Samsung SK Hynix 9M Capex 88T Won Cash 329T Won Net Cash 99T - news]]), so 2028 discipline is a choice, not a balance-sheet constraint (P5 ~200k wpm, Yongin 300k wpm targets). Read-through for the book: 000660 is held; SNDK and 285A are NAND comparators, not holdings; all three face the 2028 test. Cross-thesis: contradicts SNDK/285A Bull 'through 2027' pricing (already logged 2026-11-19 via the Semi Doped note; supply driver added). TrendForce's 29 December 2026 forecast moved the NAND decline forward to Q1 2027, at −3–8% quarter on quarter, with NAND oversupplied during 2027 and only enterprise SSDs stable; conventional DRAM contracts are still forecast to rise 3–8% [web: trendforce.com].

---
- **Contracted cycle, banded price (added 2026-11-20):** consensus still trades memory on 'how close is the top' of a spot cycle. Micron (75% of 2027 sold, $32B take-or-pay with pricing bands, 2027–28 tighter than 2026) now joins SK hynix and Samsung in describing a contracted 2027–28 [1×: Micron at TomorrowX via Semi Doped] ([[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]). Where consensus is likely wrong is the shape of the downside: bands and take-or-pay move the risk from a price collapse to a capped upside and to buyer credit. Track whose paper is banded (Micron) and whose is uncapped (SK hynix since 2 Jul).
- **Demand destruction shows up at the consumer edge first, and the first forecaster has blinked on 2027 (added 2026-11-26):** HP PC units −29% on revenue +14%, Ambarella guiding $70–75M from $115M on the memory spike, Xiaomi's 2027 target ~90M from ~120M [1×]; TrendForce cut 2027 DRAM and NAND revenue after Chinese cloud order cuts and now sees DRAM increases narrowing, possibly flattening, in 2H27, with North American clouds absorbing China's share [1×: Semi Doped citing TrendForce]. Against it, Dell says 2027 is tighter than 2026. The base case is a 2027 price deceleration, not a second leg; HBM is untouched, commodity DRAM and NAND carry the risk ([[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]).

**Seven-year LTAs versus 2027 supply softening and two-way China policy risk (2026-12-24):** Two opposite signals landed in the same 24 hours. On the bull side, Seoul Economic Daily (23 Dec, industry sources) reports Samsung and SK hynix extending Big Tech memory LTAs from five to seven years (through 2033), matching Micron's 18 Dec FQ1 FY27 filing stretching contracted-revenue recognition to within seven years with RPO up +28% q/q to $172B and deposit returns extended to 2028–2033 [1×: en.sedaily.com] ([[Research/2026-12-24 - 000660 MU - Samsung and SK Hynix Extend Memory Supply Deals to Seven Years - news]]). On the bear side, TrendForce (secondary report via Tom's Hardware, no percentage forecasts) now sees mild NAND oversupply and improving DRAM supply in 2027 as US BIS remote-access rules squeeze CSP cash flows, alongside spot prints showing 32GB DDR5 RDIMMs down 38% and DDR5 down >4% in early December [1×: TrendForce via Tom's Hardware] ([[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]]), plus an unconfirmed report (The Information via TIKR) that Alibaba, ByteDance and Tencent want to trim multiyear memory volumes [1×: The Information via TIKR]. Reconciling the two: longer LTA tenor discloses nothing about binding price floors, minimum draws or deposit forfeiture, so contract-price enforcement against −38% server-module spot remains the test. Separately, the House passed S.6088 (MATCH Act) 331–0 on 21 Dec (presidential signing unconfirmed as of 23 Dec KST); while SK hynix's China units generated only ~1.2% [est.] of Korean-parent pre-consolidation OP on 24.6% of H1 revenue, 31 Dec Wuxi/Dalian US tool-licence expiries, MOFCOM's 22 Dec countermeasure warning (unnamed instruments), and an unconfirmed FT report of an NDRC CXMT/YMTC DUV inventory check turn containment into a two-way policy risk ([[Research/2026-12-24 - 000660 - SK Hynix Sinks 6 Percent on 331-0 China Chip Bill - news]]; [[Research/2026-12-24 - 000660 MU LRCX AMAT - China Warns of Countermeasures to S.6088 and NDRC Checks CXMT YMTC DUV Inventory - news]]).

**DDR5 chip spot joins the correction (2026-12-25):** TrendForce's 23 Dec survey puts DDR5 2Gx8 spot down 16% since early December, against the 4% early-December slip logged a day earlier, as sellers clear year-end inventory and buyers wait. Longer contracts and falling spot can coexist until renewals, so contract prints remain the test [web: trendforce.com, finance.biggo.com] ([[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]]).

**The 2027 HBM crossover reaches revenue forecasts (2026-12-27):** TrendForce sees Samsung's HBM revenue share rising from 34% in 2026 to 40% in 2027 while SK hynix falls from 45% to 32% and Micron edges from 21% to 23% [web: trendforce.com]. Hankyung separately reports a Samsung HBM4E plan of up to 160,000 wafers a month, including 30,000–40,000 converted from conventional DRAM at P3; Samsung has not confirmed it, and the first P5 phase is targeted for 1H 2028 [1×: Hankyung via cloudnews.tech]. If the conversion happens, it tightens conventional DRAM before new fab supply arrives ([[Research/2026-12-27 - 000660 MU NVDA - Samsung Plans 20 Trillion Won HBM4E Build of up to 160,000 Wafers - news]]). Probe cards are a further gate on shipments, with lead times above one year at SK hynix [1×: vlsi.kr] ([[Research/2026-12-27 - 000660 FORM - SK Hynix Qualifies Korean HBM Probe Card Makers as FormFactor Lead Times Pass a Year - deep-dive]]).

## Memory Tier Architecture (2026-2030)

```
    ┌──────────────────────────────────────────────────────────┐
    │              AI INFERENCE / TRAINING SERVER              │
    │                                                          │
    │  ┌────────────┐  ┌───────────────┐                       │
    │  │  GPU/ASIC  │──│  HBM (Hot)    │                       │
    │  │ Compute    │  │  36-144GB     │                       │
    │  │ Tensor/    │  │  $8-10/GB     │                       │
    │  │ Matrix     │  │  2-4 TB/s     │                       │
    │  │            │  │  HBM3E/HBM4   │                       │
    │  └────────────┘  └───────────────┘                       │
    │       │                                                  │
    │       └─────┐                                            │
    │             ▼                                            │
    │  ┌──────────────────┐                                    │
    │  │ DDR5 RDIMM 64-128GB │  ← Server CPU + auxiliary       │
    │  │ ~$0.50/GB         │     memory pool                   │
    │  │ 64-100 GB/s/channel │                                 │
    │  └──────────────────┘                                    │
    │             │                                            │
    │             ▼                                            │
    │  ┌──────────────────────────────────────────────────────┐│
    │  │     Enterprise SSD (Cold Storage)                    ││
    │  │     61-245TB per drive                               ││
    │  │     $0.10-0.20/GB                                    ││
    │  │     14-28 GB/s sequential                            ││
    │  └──────────────────────────────────────────────────────┘│
    └──────────────────────────────────────────────────────────┘
```

The DRAM/HBM sector owns the top two tiers (HBM + DDR5). Pricing power, gross margin, and capital intensity all decline monotonically down the stack. Within the AI server, the top tier (HBM) consumes 25-40% of total system memory cost despite representing <5% of total bit volume, the inversion that defines AI-era memory economics. The per-GB prices in the diagram are April 2026 figures: TrendForce's 2026 HBM average of ~$2.05/Gb is ~$16/GB, rising to ~$24-44/GB on its 2027 range, while the DDR5 tier has repriced several-fold and Vera Rubin's ~3x CPU DRAM per socket (to 1.5 TB) makes the second tier a larger share of the rack bill than the 2026 layout implies. BigGo puts memory at one-third of total AI data center costs [1×: finance.biggo.com], and buyers are responding by placing cold KV cache directly on NVMe, sometimes bypassing server DRAM; MiniMax's open-source MFlashKV and Google's persistent Gemini API caching are examples. This preserves DRAM and HBM pricing for hot data while shifting incremental capacity into NAND ([[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]).

---

## Watchlist

- **Samsung Electronics (005930.KS)**: DRAM #1 (38% in 3Q26 per Counterpoint); HBM #2 at 33% revenue share in 2Q26 but ahead of SK hynix on Bernstein's 3Q26 export model, with ~30% initial Rubin allocation (reported); record ₩84.4T 2026 capex; 3Q26 group revenue ₩195.3T and operating profit ₩107.4T, with the device division in loss as memory prices tax Samsung's own handset and appliance margins. HBM4 yield reportedly ~80% and 12-Hi HBM4E reportedly through Nvidia qualification, so the 1c-yield catalyst has largely played out; the May-June 2026 hybrid-bonding decision resolved into deferral (HPB instead). 2027–29 output mostly booked under LTAs, including a reported 4-5 year Apple DRAM deal. **No vault thesis yet**; the April trigger for opening one (>35% Rubin allocation in H2 2026) cannot be tested until Nvidia discloses a split, so tracker share (Counterpoint's call that Samsung leads HBM in 2027) is the nearer proxy (Bear case for SK Hynix; Bull case for Samsung).
- **Micron Technology (MU)**: DRAM #3 (~21% at April 2026); HBM ~18% (Counterpoint 2Q26, tracker-dependent); minimal share of the first Rubin wave. FQ4 FY26 (Aug quarter) revenue $54.23B (+379% YoY) at 87% gross margin and 82.3% operating margin; FY26 revenue $133.2B and diluted EPS $75.52; FQ1 FY27 guide $61.5B ±$1.5B at ~86.25% GM, flagged as the FY27 margin floor; >75% of FY27 output committed, 26 SCAs, ~$150B RPO with floor-and-ceiling pricing on three-quarters of SCA revenue; FY27 H1 capex ~$25B. LPDDR5X sole-supplier to Nvidia GB300. Thesis now open as [[Theses/MU - Micron Technology]] (draft, conviction low): the second-derivative HBM exposure with cleaner US public-market access than SK Hynix, held back by banded contract pricing that caps the upside the SK hynix paper keeps, and by its status as a named defendant in the Sherman Act §1 DRAM class action.
- **CXMT (STAR Market-listed since 27 July 2026)**: ~$8.6B IPO raise against a $42B pre-IPO valuation (Cryptopolitan), +466% on day one and $540.5B by 14 August; 9% global DRAM revenue share in 3Q26; 2026 capex ¥80.5B; HBM3E limited production targeted within ~2 months of 28 Oct 2026 (20–30% yield) [1×: Reuters via TrendForce]; 300K WSPM total wafer capacity target; 4F² engineering samples validated with DDR5 RDIMM server samples promised by end-2026. Monitor HBM3E yield disclosures (20–30% per Reuters Oct 2026; earlier 50% HBM3 pilot claim superseded), 4F² server qualification in 2027, HBM tooling imports via Singapore, Huawei Ascend allocation.
- **Huawei (private)**: HiBL 1.0 + HiZQ 2.0 in-house HBM; Ascend 950PR (Q1 2026) + 950DT (Q4 2026); 1.6M die volume FY2026 target. The single largest competitive risk to global HBM pricing power outside the triopoly, although November 2026 reporting cuts both ways: an Ascend 960DT client pitch built on Samsung/SK hynix HBM with a Q1 2027 pull-in suggests the in-house stack still leans on Korean parts at the margin, while a reported custom HBM architecture with 2x HBM4 interface width and wafer-to-wafer hybrid bonding is a 2028+ architectural workaround.
- **BESI (BESI.AS)**: Hybrid-bonding tool monopolist (~67% D2W hybrid-bonding share). Joint Kinex platform with AMAT. SK Hynix March 2026 Kinex order is the leading indicator for HBM5 hybrid-bonding adoption timing; a November 2026 report has SK hynix planning Besi hybrid bonders for its next HBM (16-Hi+), with Korean bonders second-tier, and Besi's 3Q26 orders rose 96% to €342.6M. See [[Theses/BESI - BE Semiconductor Industries]].
- **ASML (ASML)**: EUV scanner monopolist; First commercial High-NA EUV at SK Hynix Icheon (Sept 2025); $7.9B SK Hynix order (2025). Equipment-layer pricing power passes through to HBM cost structure.

---

## Mental Models

<!-- Outputs from applying the /Mental Models context files to this sector. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the sector evidence above, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Generalist - Overview]] · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]]
- **Triggers that fired**:
  - Industry Semiconductors #1 · emerging bottleneck. Hypothesis: with CoWoS approaching near-balance, HBM/LPDDR content (Kyber: LPDDR bill can exceed HBM per rack) is the residual governor on AI rack shipments (per [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]], [[Research/2026-08-12 - TSM BESI AMAT - TSMC CoWoS 5.5x Reticle 99pct Yield - news]]).
  - Industry Semiconductors #14 · reclassification / dual-source. Hypothesis: Samsung HBM4 ~80% “golden” yield opens a second-source path that caps SK hynix ASP premium even if bits remain tight ([[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]).
  - Generalist [G-3] mean-reversion vs trend. Hypothesis: memory-supercycle rent persists only while dual-source quals lag demand; dual-source success is the mean-reversion trigger on HBM margins.
- **Disconfirming check**: Models agree memory is the residual scarce layer; hunt the bear: Samsung quals fail at volume, or LPDDR/HBM content mix shifts down on architecture change. Single falsifier: NVDA dual-sources HBM4 at scale with visible ASP compression into 2H26 while CoWoS stays balanced.
  - Industry Semiconductors #8 · zHBM vs HBF seats. Hypothesis: Samsung zHBM is a placement of HBM (above the accelerator; wall = heat), not a fourth stacking process and not a 2026 cube; HBF beside the processor is zero-sum with an HBM seat (per [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]).
  - Industry Semiconductors #2 · qualification gate standardised [added 2026-10-19]. Hypothesis: NVHBM's Nvidia-designed TSMC N3 base die for all three vendors converts base-die co-design from a vendor qualification gate into a buyer spec, shifting logic value to NVDA/TSM and leaving memory makers to compete on core-die yield, stacking and capacity. Disconfirm if SK hynix/Micron decline or Nvidia keeps vendor base dies beyond Feynman ([[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]]).
  - Industry Semiconductors L1 · contracted market vs winner-take-most [added 2026-12-03]. Hypothesis: L1 has split in two, with its contract leg confirmed (LTAs covering >50% of SK hynix's 2027–28 capacity, Samsung booked through 2029, Micron >75% of FY27, banded pricing) and its winner-take-most leg contradicted (SK hynix HBM revenue share 58% → 50% in 1H26, Micron not excluded); the test of the 15-25x mid-cycle re-rating is whether contracts hold price through the 2028 supply wave, since the market at 4.7x NTM is pricing the reverse. Disconfirm if 2027 renewals re-strike down or uncontracted 2028 output clears below band.

## Related Research

- [[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]]
- [[Research/2026-11-06 - 000660 - Samsung Giheung Kairos 2nm 4nm HBM Base Die Fab - news]]

- [[Research/2026-10-17 - 000660 AMAT LRCX KLAC - SK Hynix US Factory Dalian Equipment Export Approval - news]]: SK Hynix US fab ↔ Dalian Mod B tool-export approval



**2026-10-15 sync delta.** HBM4 contract path projected **+121% YoY into 2027** with reported SK ~60–70% / Samsung ~25–30% Rubin HBM4 mix ([1×: Korea Economic Daily]); backend-tool slip colour for SK HBM4 into 2027 keeps MR-MUF vs TC-NCF / capital-allocation as an open schedule variable (no yield failure shown). CXMT **4F² server DDR5 end-2026** + ~10% DRAM share claim pulls China commodity-server timing forward without an HBM qual — peer pressure on the non-HBM DRAM sleeve across SK/Samsung/Micron. Per [[Research/2026-10-15 - 000660 NVDA - HBM4 Contract Prices Plus 121pct AMD Seoul Supply Scramble - news]] / [[Research/2026-10-15 - 000660 - HBM4 Backend Equipment Orders Slip to 2027 MR-MUF Spec - news]] / [[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]].

- [[Research/2026-09-17 - 000660 - Solidigm Pre-IPO Fund TechBridge Noh - news]]: Solidigm pre-IPO fund (TechBridge / Noh)
- [[Research/2026-09-17 - 000660 - SK Hynix Intel US Memory Ohio JV Talks - news]]: SK hynix–Intel Ohio US memory JV / lease talks
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]

- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]

- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]
- [[Research/2026-09-09 - 000660 - Samsung P5 Cleanroom Piping Phase One Active - news]]
- [[Research/2026-08-28 - 000660 - SK Hynix HBM4E MR-MUF HBM5 Hybrid Bonding - news]]
- [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]

- [[Research/2025-11-01 - DRAM HBM Competitive Dynamics]]: Q4 2025 DRAM revenue +29.4% sequential; conventional DRAM contract prices +45-50% QoQ; SK Hynix 2025 op profit ₩47.2T ($31.59B); Samsung 110T won 2026 capex; Samsung HBM 250K WSPM target by end-2026
- [[Research/2025-11-27 - HBM4 Breakthroughs and Yields]]: JEDEC HBM4 (JESD238) ratified April 2025; vendor-by-vendor yield benchmarks (SK Hynix 1c ~80%, Samsung 1c ~50% pilot); HBM4 2030 revenue scenario $93B at SK Hynix 40% share
- [[Research/2025-11-27 - Semis - Gemini HBM4 Market Canvas]]: Vera Rubin HBM4 architecture deep-dive; 2030 share trajectory SK Hynix 45% / Samsung 33% / Micron 21% / Others 1%; vendor-lock-in second-order effect
- [[Research/2026-01-15 - AI Compute and Memory Demands - HBM Shortage]]: Memory bandwidth grew 17x while FLOPS grew 80x (2012-2022); HBM provided 77% of SK Hynix Q2 2025 revenue; Engram architecture redirects demand to DRAM
- [[Research/2026-01-17 - Semis - Gemini AI Compute HBM Canvas]]: DeepSeek MLA architecture; HBM4 "bit crossover" 2026; 3:1 wafer penalty for HBM vs DDR5
- [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]]: March 24 2026 selloff mechanics (SK Hynix -6.23%); Jevons Paradox analyst pushback; structural HBM supply shortage through 2027
- [[Research/2026-04-23 - NVDA - Investment Brief]]: NVDA's HBM consumption profile; Rubin/Rubin Ultra/Feynman roadmap; Taiwan tail risk
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Iran War naphtha disruption → PGME/PGMEA shortage → Japanese PR/BARC/HBM-adhesive supply threat to Samsung/SK Hynix; new 2026 HBM tail risk, PCN cycle ~1 year
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: DRAM pricing "double or triple from here"; true incremental supply only from 2028; reinforces DRAM supercycle extension through 2027+
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: JEDEC HBM4 720→775→900µm relaxation extends MR-MUF runway through HBM5 first-gen 20-Hi (2028-2029); Namics EMC exclusivity as the SK Hynix MR-MUF moat anchor (contract renewal pending); Vera Rubin HBM4 ~70/30/0 SK Hynix/Samsung/Micron confirmed; Mar 2026 SK Hynix BESI Kinex order is logic-line/2nm primary (dual-use HBM5); Hanmi 71% TCB falling, ASMPT ~100-unit Dec 2025 SK Hynix TC-bonder order; dual-sourcing waterfall framework
- [[Research/2026-05-22 - 000660 - Stress Test]]: SK Hynix 5🔴/5🟡/0🟢 stress: Namics EMC sole-supplier moat dependency is single largest unhedged tail (contract expiring 2026-2027); Samsung 30% Rubin allocation reset watchlist; §Evergreen Reset Hypothesis testability tightens through H2 2026 HBM5 sampling visibility
- [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Ajinomoto ABF substrate (2802.T) vs Advantest HBM/SoC test (6857.T) parallel: test-equipment-tier monopoly mirrors ABF moat; reinforces backend equipment intensity captured in §Cycle Dynamics & Game Theory
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: SemiAnalysis "Memory Mania": ~7% structural DRAM deficit through 2027, HBM shortfall →9% (2027), reverse-scaling 3x→4x bit penalty, HBM <5%→20%→35% of DRAM wafers (2022→25→27); commodity margins now ≥ HBM (Samsung); R200 HBM ~60/30/0; memory WFE capex +26/34/20% (Samsung/Hynix/Micron)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis "silicon shortage": memory the next constraint after N3 logic; HBM 3x→4x wafer/bit crowd-out; DDR margins now ≥ HBM-contracted (removes incentive to add HBM → 2027 repricing higher); ~11 Gb/s HBM4 pin-speed gate, Micron lagging; consumer-DRAM bit-reallocation scenarios (50% cut ≈ 14% of 2026 DRAM)
- [[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]
- [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]]
- [[Research/2026-08-12 - 000660 SNDK - SK hynix Solidigm Dalian NAND Expansion - news]]
- [[Research/2026-08-12 - 000660 SNDK 285A - Nintendo Memory Cost Inflation - news]]
- [[Research/2026-08-11 - MU CXMT Apple DRAM Repricing Fourth Supplier - deep-dive]]
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]
- [[Research/2026-08-01 - MU SKHY PhotonCap Compute Short Memory Long - deep-dive]]
- [[Research/2026-07-23 - MU Shanaka Memory Queue Scarcity vs Rent - deep-dive]]
- [[Research/2026-08-13 - 000660 AMAT LRCX - SK hynix Yongin Y2 Cheongju M17 Fabs - news]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]
- [[Research/2026-08-13 - 000660 MU - Samsung zHBM 3D Memory Vision FMS 2026 - news]]
- [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]]
- [[Research/2026-08-13 - MU - DDR HBM Yield vs Samsung SK Hynix Deep Dive]]
- [[Research/2026-07-21 - TSM NVDA PhotonCap Kimi K3 MoE Memory Load - deep-dive]]
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]

- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]
- [[Research/2026-08-14 - 000660 - SK hynix Indiana 3.9B Packaging Groundbreaking - news]]
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]
- [[Research/2026-08-14 - 000660 - SK Group Governance and Minority Cashflow Risk - deep-dive]]: SK Group control-pyramid / minority-cashflow-diversion deep-dive; reframes the Korea-discount leg (Investor Heuristic #9 + Key Industry Question #6) as part rational wedge-price, part spring-loaded mispricing
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: zHBM = stacking of position (heat wall); HBF beside is one HBM seat dropped; MU TSV-NAND-outside-the-standard is a job-posting primary
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: SA ~$5.6B MU common after put-strip; does not fire Rubin board / LTA / destock / CXMT handles
- [[Research/2026-08-15 - 000660 - Stress Test]]: $720B / Indiana 2028 supply-response clock; deepen Industry Context
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: Rubin Ultra 8-Hi 192GB; value migrating to optics/CXL; stack-height premium timing contested
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: all three memory makers on Avicena cap table; standards-layer, not 2027 EPS
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: HBC mix-shift memory-oligopoly-neutral

- [[Research/2026-08-27 - 000660 - SK hynix HBM4 12-Hi MP 16-Hi Qual - news]]
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]]
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: 19-layer AI-infra coverage map; NVIDIA guidance as spreading bottlenecks
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Hot Chips Day 3: Spectrum-X multiplane, BlueField-4, Jalapeño process/moat, MX1 CXL
- [[Research/2026-08-29 - 000660 - Indiana HBM Packaging Groundbreaking H2 2029 - news]]: SK hynix Indiana HBM packaging groundbreaking; MP H2 2029
- [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]: Samsung 8-Hi HBM4E for NVHBM (SEDaily, unverified)
- [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]]: Kwak: shortage through end-2030; custom mix; Indiana still H2 2029 bits
- [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]: 64GB DDR5 kit $1118 (+485%); client DIMMs starved for HBM/server wafers
- [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Indiana packaging as Lutnick quota relief, not 2026-27 HBM bit supply
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Indiana 2029 / shortage through 2030; CXMT H1 scale

- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Samsung 70% memory capacity into 2031 LTAs; HBM3E spot ~5× contract; S5 foundry conversion considering

- [[Research/2026-09-02 - NVDA 000660 - Rubin CPX Revived With HBM4 - news]]: Kuo — Rubin CPX revived 1Q27 with 168 GB HBM4 (not GDDR7); standalone MGX ETL 1:1 with NVL72
- [[Research/2026-09-02 - 000660 - CXMT HBM3E Risk Production - news]]: CXMT HBM3E risk production (Tom's/The Information); domestic T-Head/Cambricon soak, not Western HBM4 share leak
- [[Research/2026-09-02 - 000660 285A - SK Hynix Japan Memory JV Feasibility - news]]: SK Hynix Japan memory JV feasibility study only (Chey power/water); no fab/partner/bits; Kioxia stake open

- [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]]: Samsung HBM5 ~2x / +20% P/W / -20% Rth vs sampling HBM4E (~2028 MP); HCB applied to zHBM not 2028 HBM5
- [[Research/2026-09-03 - 000660 - Hybrid Bonding Roadmap Examined - news]]: Logic HB already HVM; 16-Hi HBM4 stays MR-MUF after JEDEC 720 to 775 um; HB HBM debut HBM4E/HBM5
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: HBM scarcity→pricing-power / earnings path; 2027 bit tightness
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: CXMT HBM3E risk production; Vik China-not-near-term
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: Nvidia HBM4 sweetheart ASP estimate; group barter channel
- [[Research/2026-09-04 - 000660 - KEPCO 25T Won Power Bill Prepay Ask - news]]: KEPCO ~25T won power-bill prepay ask to Samsung/SK Hynix
- [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]]: Samsung HBM share to 33% Q2 — gap vs SK Hynix narrows

- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — TSMC no near-term CapEx for HBM hybrid bonding; Vik bearish HB-for-HBM; Samsung zHBM/HBM5 HB without ship date

- [[Research/2026-09-07 - 000660 - Washington 100pct Memory Tariff Threat Samsung SK Hynix - news]]: Lutnick up-to-100% memory tariff threat; Indiana packaging vs wafer-keyed exemptions; KR HBM→TSMC→US server routing ambiguity
- [[Research/2026-09-07 - 000660 - NAURA 3D DRAM Etch CXMT 10pct Share - news]]: CXMT Q2 DRAM rev share 10%; SKH 25% (−4ppt); NAURA IEEE 64-layer 3D DRAM SiGe etch (EUV-avoidance claim)
- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: YMTC parent STAR IPO inquiry ~$4.9B — NAND-primary; Solidigm/SKH bit-share context only (not HBM trigger)
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA — HBM de-spec overhang + Samsung base-die D2D roadmap + BESI HB-for-HBM liquidation; HBF niche unsized; SKH roast with Tanj
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung SF4 50–60% on HBM4 base dies (~15k wpm); Q3 HBM4 rev >3× Q2; captive base-die vs SKH→TSMC
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: KB Securities — Samsung/SKH finished memory inventory <10 days; HBM4 ~3× wafer vs DDR; 2027 bit gap >10pp
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic $517B / ≥14.8GW decade compute lock; Amazon+Google 11GW majority ASIC; SpaceX ≤$45B; AVGO TPU seat
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — XL1 CXL flash-for-DRAM long-dated server-DRAM displacement framing

- [[Research/2026-09-10 - 000660 - CXMT HBM3E Yield Stuck Near 25pct - news]]: CXMT HBM3E ~25% yield (TSV); planar ~90% — HBM catch-up delayed; commodity DRAM share separate
- [[Research/2026-09-10 - 000660 - OpenAI Samsung Next-Gen Chip Joint Production - news]]: OpenAI–Samsung next-gen chip joint production (logic path); memory LOIs already in Stargate frame
- [[Research/2026-09-11 - 000660 - China Ascend HBM Shortage Price Hike - news]]: China Ascend/Cambricon ASP +20–50% on grey-market HBM several× — scarcity premium, not domestic HBM flood
- [[Research/2026-09-11 - 000660 - SKH HBF San Jose R&D Team - news]]: SKH San Jose HBF R&D founding team — HBM+HBF+3D DRAM full-stack productization adjacent to HBM4 book

- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: Memory-only excess-profit note — OM >76% cohort; DRAM OM →81%; LTAs/prepay; no peak catalyst 2026–27

- [[Research/2026-09-12 - 000660 - Samsung HBM Share Toward 40pct Q4 - news]]: KB path Samsung HBM ~40% Q4 on HBM4 mix velocity; keep revenue-share vs Rubin-allocation series separate

- [[Research/2026-09-13 - 000660 SNDK 285A - DeepSeek V4.1 Flash KV Cache HBM Cut - news]]: DeepSeek V4.1 Flash KV 1/4 HBM — Asia memory selloff; per-token cache≠total HBM demand; Lim sentiment-dampener framing
- [[Research/2026-09-13 - 000660 NVDA - Positron 875M LPDDR vs HBM Inference - news]]: Positron $875M LPDDR5X inference ASIC (H2'27) — conditional HBM-attach intensity debate; SKH/Samsung/Micron named LPDDR suppliers

- [[Research/2026-09-13 - MU 000660 NVDA - SemiAnalysis Long Live Short King 4hi HBM - deep-dive]]
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]
- [[Research/2026-09-15 - TSM NVDA AMAT ASML AVGO - Semi Doped Daily Update September 15 - news]]: Semi Doped — SKH–TSMC 3D DRAM logic partnership

- [[Research/2026-09-16 - 000660 SNDK - Samsung Memory Boom 100T OP HBM4 Share - news]]: Samsung memory boom / HBM4 share chase (000660 / SNDK)
- [[Research/2026-09-19 - 000660 SNDK - Apple Accepts Samsung 2027 Memory ASP Hikes - news.md]]: Apple accepts Samsung 2027 LPDDR/NAND ASP hikes — OEM ASP floor
- [[Research/2026-09-19 - 000660 SNDK - Solidigm US NAND Fab Study New York - news.md]]: Solidigm US NAND fab study (NY) — onshore capacity colour
- [[Research/2026-09-17 - AMAT 000660 - PhotonCap Hybrid Bonding 22 Company Map - deep-dive]]: PhotonCap HB map — SK MR-MUF→HBM4E / HB@20-high clock; NVDA lower-stack eval
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — SKH HBM4/CXL summit vs OpenAI CXL dismissal; CXMT China DRAM/HBM plans
- [[Research/2026-09-20 - 000660 MRVL NVDA - TrendForce CoWoS-L Mainstream Through 2028 - news]]: TrendForce CoWoS-L through 2028 — HBM stacks/package attach (000660)
- [[Research/2026-09-21 - 000660 - Samsung HBM4 80pct Yield Double Output - news]]: Samsung HBM4 ~80% yield + glass-carrier 2.5× / ≥2× HBM4-family output + wafer +40% — volume follow-through on Q2 share recovery

- [[Research/2026-09-20 - NVDA MU 000660 - IA Calm Before Anthropic IPO Storm - news]]: IA Calm — Sanjay/Lee HBM wafer-start discipline analogy; memory-supply politics colour
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS — CoWoS wafer-eq ~2× 2027 — absolute HBM-cube attach positive on packaging expansion
- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: SemiAnalysis — HBM as hot working tier; bandwidth-over-capacity under MoE serving
- [[Research/2026-09-21 - 000660 AMAT LRCX - PhotonCap SK Hynix Four Packaging Paths - deep-dive]]: PhotonCap — four post-HBM packaging paths; cross-path test/inspection toll; 16L/HB gates
- [[Research/2026-09-24 - AMAT LRCX - UBS Silicon Wafer 40pct Hike Capacity Incentive - analyst-report]]: UBS — DRAM capacity expansion + 2029 wafer-util cliff without greenfield
- [[Research/2026-09-24 - AMAT LRCX KLAC - ASML Exploring 110 EUV Tools 2028 - news]]: ASML >110 EUV 2028 scenario — HBM/advanced-memory scanner-capacity colour
- [[Research/2026-09-25 - 000660 DRAM - 1b DRAM Cost Above N2 Samsung D0a B1b - news]]: 1b DRAM cost > N2 $/mm²; Samsung B1b hybrid bonding → official D0a
- [[Research/2026-09-27 - NVDA 000660 - Bernstein Huawei Ascend 50pct China Share - news]]: Huawei HiBL 1.0 in Ascend 950PR — domestic HBM-substitute signal if HiBL scales beyond captive stack
- [[Research/2026-09-27 - 000660 SNDK DRAM - Micron HBM Sold Out 22B Backlog Preview - news]]: MU preview — entire CY2026 HBM sold out; ~$22B take-or-pay; firm DRAM ASPs (Citi) / cycle-duration debate (Wells)
- [[Research/2026-09-25 - NVDA 000660 MU - Semi Doped Daily Update September 25 - news]]: Semi Doped 25 Sep — SK hynix HBM CEO + YMTC/MU memory friction
- [[Research/2026-09-29 - 000660 - SK Hynix HBM5 TSMC Verification - news]]: SK hynix HBM5 CoWoS TSMC verification; Rubin 12Hi HBM4/SOCAMM2
- [[Research/2026-09-29 - DRAM 000660 SNDK - JPM HBM Shortage Through 2028 - analyst-report]]: JPM HBM shortage through 2028; TAM $160B/$282B
- [[Research/2026-09-30 - 000660 DRAM - Samsung HBM 30pct Wafer Capacity 2027 - news]]

- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 — scarcity duration / Q1 FY27 GM floor

- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Samsung HBM~30% DRAM capacity 2027 + CXMT $5.2B

- [[Research/2026-10-02 - 000660 DRAM - HBM ASP Double TrendForce 121pct - news]]: TrendForce — blended HBM ASP +121% YoY; 12-Hi HBM4 stack ~2×
- [[Research/2026-10-02 - 000660 - Samsung HBM4 Base Die Foundry Loss Narrow - news]]: Samsung HBM4 base-die foundry loss narrow — captive engine / dual-source colour
- [[Research/2026-10-03 - 000660 DRAM - Samsung HBM4 3x Bit Price Ask - news]]
- [[Research/2026-10-03 - 000660 - Samsung HBM4E Interposer Heat Cooling - news]]
- [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]]
- [[Research/2026-10-01 - Semis - P Equity WF6 Tungsten Lifecycle Chip Gas - deep-dive]]
- [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]
- [[Research/2026-10-05 - 000660 DRAM - SK Hynix MSFT Google LTA Deposits Presale Mode - news]] — SKH LTA deposits 10–30% + DDR5 floors (MSFT/Google, press-reported); ~10 LTAs w/ deposits; three price lists
- [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]] — commodity DRAM GM > HBM (Micron ~90% vs 83%); 6.1x FY27 peak-discount; 2H28 supply cluster → 2029
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]] — CXMT NXT:1980i access post-2024; CXMT HBM3 ~25% yield; DUVi ban push
- [[Research/2026-10-06 - 000660 SNDK 285A - Solidigm Nasdaq Listing Minority Shareholder Block - news]] — SK hynix governance: minority bloc ties the Solidigm listing to the ₩375 Q2 dividend and the Q3 return add
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]] — CXMT CNY 34.9B capex (93% of R&D budget = tools); ~300–320k wspm now, ~420k 2027E; capacity ~Micron, revenue ~1/5 (yield-gated); 9.5% DRAM share Q2
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]] — TrendForce Big Three calendar: majors cluster 2H28–2029; Samsung P5 tools May–Jun 2027, ops 2028, Yongin 2029; Micron mid-2027 to 2H28 gap
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call (SK hynix engineer, 19 Sep, personal view): SK hynix late on cell/peripheral separation and HB HBM samples vs Samsung; Micron to skip VG for 3D DRAM; VG 4F² ~1–2 nodes; 3D DRAM ~2033 unconfirmed; YMTC/CXMT patent-heavy on 3D
- [[Research/2026-10-08 - 000660 NVDA DRAM - Samsung 12-Hi HBM4E Reportedly Passes Nvidia Qual - news]] — Samsung 12-Hi HBM4E reportedly qualified at Nvidia + hyperscalers end-Sep (unconfirmed; no volumes)
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] — 4Q26 standard DRAM contract +10–15% QoQ (3Q +13–18%); Nanya +612% YoY price-led; MS: the power gap may delay deliveries and memory carries most inventory exposure
- [[Research/2026-10-09 - 000660 NVDA - AMD Lisa Su Samsung HBM4 Ask Foundry Leverage - news]] — AMD/Samsung HBM4 deepen; foundry leverage ask
- [[Research/2026-10-09 - 000660 SNDK - Solidigm Taiwan DC SSD ODM Site Dec Shipments - news]] — Solidigm Taiwan DC SSD ODM Dec 2026
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]] — Micron Taoyuan strike authorization; Taichung mediation 22 Oct
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]] — Damnang Micron Taiwan PI: HBM Cu/TSV on-wafer process-window collision; Taiwan capacity reallocation; labor benchmark → Taoyuan strike-auth
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]] — Semi Doped 8 Oct: Samsung Q3 OP record memory-led 107.4T won; AMD first discloses SKH in AI systems (HBM4 dual-source); SKH NAND IPO banks

- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]] — PhotonCap SK Forum: HBF lukewarm packaging; SoC-edge land; box-side ~2030; NVHBM peer response

- [[Research/2026-10-08 - NVDA Macro - SemiAnalysis Beijing Speed-First AI Safety - deep-dive]] — SemiAnalysis China speed-first compute as soft HBM-demand adjacency

- [[Research/2026-10-11 - 000660 DRAM NVDA - Samsung 2027 Memory LTAs 75-80pct HBM Incl - news]] — Samsung ~75–80% 2027 memory LTAs (HBM incl.); NVDA/Google/MSFT named; SKH/Micron race to lock — contracted-markets / demand-floor colour
- [[Research/2026-10-11 - NVDA 000660 DRAM - vLLM Vera Rubin NVL72 7.8x Throughput vs GB200 - news]] — soft: Rubin HBM4 ≈2.4× BW intensity vs GB200 supports HBM content/attach narrative
- [[Research/2026-10-12 - 000660 DRAM - SK Hynix Q3 OP Consensus 77T Meritz 80T - news]] — SK hynix Q3e OP ₩77.2T / 78.3% (WiseReport) vs Meritz ₩80.1T / ~80% (DRAM OM 84%); Micron FQ4 80.7% OM; Kioxia 75%; Samsung Q3 prelim ₩107.4T; Nanya Q3 +612%; KRW strength the won-P&L haircut

- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]] — Broadcom capital-not-memory counter-narrative; Penguin AI memory outlook; CXMT 4F²
- [[Research/2026-10-12 - NVDA - BEP Vera CPU Agentic Execution Economics - deep-dive]] — soft HBM attach via agentic CPU stack intensity
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — DRAM Very Tight 20w; PC→server bit reallocation; Samsung ₩107.4T / HBM4
- [[Research/2026-10-13 - 000660 DRAM NVDA - Microsoft Maia GM HBM Scarce Five Year Supply - news]] — MSFT Maia GM: HBM scarce; 5y supply lock ask; all-vendors for Maia 300+
- [[Research/2026-10-13 - DRAM 000660 - Barclays DDR4 Contract Plus 24pct Three Month Shortage - news]] — Barclays DDR4 +24% 3mo; LTA market-pricing; shortage thru CY28–29
- [[Research/2026-10-14 - DRAM 000660 - Nanya Q3 85.7pct GM ASP Plus 60pct LTA Pricing - earnings]] — Nanya 3Q26 85.7% GM / 80% OM; ASP +>60% QoQ on one-time LTA re-strike, bits −MSD; Fab 5A TWD 346.6B 35.9k→50k wspm from 4Q27
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]] — SK hynix + Micron + Samsung founding EPIC seats (HBM/DRAM/NAND scope) — parity infrastructure
- [[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]]: Damnang — SK 12-Hi HBM4 NVIDIA SiP defects (field); despec = qualifying-supply signal, not NPO; NVIDIA HBM4 share 65%→~38% model; Samsung 1c + SF4 base-die headroom; 2027 price round favours the multi-customer supplier [1×: Damnang est.]
- [[Research/2026-10-13 - AMAT LRCX KLAC - Nutty 10 Semiconductor Equipment Stories 2026 - deep-dive]]: Nutty — ASML +10% DUV/EUV parts to Samsung/SKH (Jan 2027; ~0.5% of process cost illustrative); 8-Hi = die-rationing with more base dies / stack tests
- [[Research/2026-10-16 - 000660 - SEDEX 2026 Samsung SK Hynix HBM4E 16Gbps HBF zHBM Base Die - news]] — SEDEX 2026 HBM4E parity; base die + packaging axis; HBF/zHBM concept-stage
- [[Research/2026-10-16 - DRAM 000660 - Micron Taiwan Plant Sold Out for 2027 Workers Want 15pct of Profits - news]] — Micron AATT2 sold out for 2027; Taichung labour tail
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]] — Samsung 4F² development complete; CXMT 4F² ≈ Korea 6F²; SEMI DRAM capacity +41% by 2030; Anthropic/NTT 500MW Osaka
- [[Research/2026-10-17 - 000660 DRAM - SK Hynix Confirms 4F2 DRAM as Citi Dates CXMT Mass Output 2028 - news]] — Citi: CXMT 4F² ≥2028, four generations behind; SK hynix + Samsung 4F² ~2028
- [[Research/2026-10-17 - 000660 DRAM AMAT LRCX KLAC - CXMT Q3 Guide 115-120B Yuan Capex 80.5B Korea Competition - news]] — CXMT Q3 ~46% net margin self-funds ¥80.5B 2026 capex (+62%)
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — MS: memory at cycle peak; capex increment peaks 2027; LTA ≈ COVID analog LTAs; DRAM capex 2027 Samsung +67% / MU +55% / CXMT +60% / SKH +40%
- [[Research/2026-10-17 - NVDA NBIS 000660 - Microsoft Maia 300 Google Route Margin Shift Not Spend Cut - news]] — Maia 300 288GB HBM4 = Rubin parity
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — HBM-grade hybrid bonding still slow/expensive at high stacks; SK hynix 3D FeNAND A-CiM at OCP; CXMT DDR5 RDIMM end-2026
- [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]] — NVHBM: TSMC 3nm base die (memory controller absorbed, PHY −60%) + 1c core die for Samsung/SK hynix/Micron; UBS 2027 HBM 61.5B Gb (+91%) vs 54.6B Gb supply
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]] — standalone Vera CPU racks: LPDDR5X/SOCAMM bits with no HBM; CPU:GPU ratio "shifting towards CPUs" (no number)
- [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]] — KeyBanc: HBM +80–100% QoQ in Q1 2027 on LTA renewals; LTA share ~50% SK hynix vs 60–70% Samsung; DRAM +15–20% Q4 2026; LTAs to 2031–2035, 20–25% prepay
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]] — UBS (headline figures date to 7 Aug): 2027 accelerator HBM 61.5bn Gb (+91%); Nvidia 58%→41%, Google 18%→31%; CoWoS finished-stack inventory risk
- [[Research/2026-10-19 - 000660 DRAM LRCX AMAT KLAC - CXMT 320k to 600k wpm Capacity Path Apple Pricing Beijing Fab - news]] — CXMT 320k→420k (2027)→500–600k wpm (end-2028); prices at or above incumbents; mostly domestic absorption; ~75% LPDDR5/DDR5
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]] — SemiAnalysis DC Industry Model: +51.2 GW ex-China IT capacity in 2027 (39.4 GW operational/under construction), ~$1.36T leases 1Q–3Q26, −6.6 GW Q1'27 deficit flipping to ~9.7 GW shell surplus by Q4'28; HBM bits +27% 2027 [1×: SemiAnalysis]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-18 - META AAPL - Semi Doped From the Editor Zucks Week Sams Week - news]] — Semi Doped editorial: Meta ships Muse Wonder (top-two) and releases Muse Spark Open weights (816B MoE, runs on two Mac Studios with Apple); OpenAI defends device program, IPO pushed out of 2026 [1×: Semi Doped]
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]] — KB Securities: ~80% of Samsung 2027 memory output booked (100% HBM), HBM ASP +100–150% 2027, HBM4 to 80% of HBM revenue, 2027 OP ₩555T [EconoTimes/Korea Herald]
- [[Research/2026-10-20 - 000660 DRAM NVDA - TrendForce DRAM Contract Plus 20pct QoQ 4Q26 Slower Gains LTA Caps - news]] — TrendForce: DRAM contract +20% QoQ 4Q26 after ~+80%/+40% in 2Q/3Q, slowing partly on LTA price caps; 8-Hi HBM 10–20% costlier per Gb than 12-Hi in 2027 [1×: TrendForce]
- [[Research/2026-10-20 - DRAM 000660 MU - Tape Out Strike One Micron Taoyuan One-Day Strike Taichung Swing - news]] — Tape Out: Micron Taoyuan (~3k staff) one-day strike Thu 22 Oct; Taichung (~12.3k) mediates same day; DDR5 16Gb spot $60.70 (+0.11%) [1×: Tape Out]
- [[Research/2026-10-20 - 000660 SNDK 285A - SK Hynix Drops 30pct Solidigm IPO Doubts FSS Dual Listing NPS Trim - news]] — SK Hynix −30% in a month: FSS says Solidigm US listing breaches dual-listing rules, Governance Forum demands halt, NPS trims to 7.32% [Benzinga/Edaily]
- [[Research/2026-10-21 - 000660 DRAM NVDA - Samsung Narrows SK Hynix HBM Lead as HBM4 Delays Cut Q3 Consensus - news]] — SK hynix Q3 OP consensus cut 5.6% in 3 months to ₩76.96T; Counterpoint HBM share 58%→50% vs Samsung 21%→33% Q1→Q2; UBS Samsung ahead on 2027 HBM bits 41% vs 39%; LS cuts 2027 HBM OPM ~80%→~60% [1×: CHOSUNBIZ]
- [[Research/2026-10-21 - 000660 DRAM - SK Hynix iHBM Mass Production Supply Chain Talks 30pct Thermal Resistance HBM5 - news]] — SK hynix opens mass-production talks with suppliers on iHBM (base-die integrated cooling, ≥30% lower thermal resistance) aimed at HBM5 ~2029; testing HBM5 on TSMC CoWoS [Wccftech; ETNews]
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]] — Micron CTO DeBoer: 4F² density edge 'a bit of a myth', 3D DRAM after 1-zeta; 2H27 roadmap 1-delta DRAM, 400+ layer G11 NAND, vertical HBM; supply tight ≥2 years [Stocktwits; vlsi.kr]
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]] — Meta Q3: revenue $64.6B (+26%), OI −37% incl $9.89B legal charge; capex range narrowed to $135–145B → implied Q4 ~$49–59B [est.] vs Q3 $34.9B; FCF −$2.1B, LTD +$22B, new non-voting Class C for fundraising [Meta IR + CNBC]
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]] — Samsung 4nm → HBM base dies (Vik: in-house logic is the base-die edge vs SKH TSMC 12nm); SKH foreign net selling 18 sessions; SKH Q3 call 28 Oct; Micron–Indium investment
- [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]] — Lam Q1 FY27: Dec guide $8.6B, 2027 WFE >$200B DRAM-led
- [[Research/2026-10-20 - NVDA - ByteDance Alibaba Tencent Order 35B RTX PRO 5500 Against 3M Global Cap - news]] — ByteDance/Alibaba/Tencent $35B RTX PRO 5500 orders against a 3M global cap
- [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]] — Bernstein export-data regression: 3Q26 HBM revenue Samsung ~$8.7B (+33% QoQ, 10% below its forecast) vs SK hynix ~$7.6B (+11%, in line); SKH value-per-weight proxy flat since 3Q25 vs ~3× Samsung, ~5× conventional DRAM; broker model, not reported revenue [Investing.com; BigGo]
- [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]] — Damnang (via ABMedia): Nvidia-spec NVHBM base die (reportedly TSMC 3nm) makes HBM vendors substitutable, so the premium is contestable even in shortage and cost gains pass through; AWS Annapurna already on NVHBM; analyst opinion, not a price print [ABMedia; X thread]
- [[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]: SK hynix halts Solidigm pre-IPO round and US IPO review (23 Oct) under FSS/dual-listing pressure; SKHY ADR +~4% to $136.58 vs MU/SNDK +1–2% [24/7 Wall St; Korea Times]
- [[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]]: Huang (GTC Berlin): memory glut unlikely through 2029; Goldman raises CXMT target to ¥130 — Q3 rev ¥115–120B at ~46% net margin, +100k wpm within a year, 500–600k wpm by 2028, 2026 GM cut ~2.8pt [BigGo Finance, 1×]
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: SpaceX in talks for ~80,000 US cell sites (Crown Castle et al.) toward a fourth national carrier; big three down, towers up; OpenAI round cut $1.4T→$1.25T line [BigGo Finance, 1× wrap]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]]: PECC: Marvell/Celestial Photonic Fabric Memory Appliance pools 16–32 TB DDR5 behind ~1 TB HBM3e across up to 16 hosts; ~6× concurrent conversations is simulation-only, latency pre-silicon; 25–30 m practical reach [Converge Digest]
- [[Research/2026-10-25 - NVDA 000660 MU ISRG DE - Damnang Physical AI Explained Eight Layers - deep-dive]] — Damnang: L1 needs HBM; L3 on-device memory spend = devices × capacity/device × mix × price; Micron/Samsung/SK hynix cross-platform
- [[Research/2026-10-23 - NVDA NBIS 000660 DRAM SNDK 285A AMZN - Jassy Says AWS Sold Out 2026 Largely 2027 and a Chunk of 2028 Ahead of Q3 Print - news]] — Jassy (23 Oct): AWS sold out 2026, 'largely' 2027, 'a good chunk' of 2028 on ~$220B 2026 capex and still leaving demand on the table; constraint is power/shells/memory, memory shortage seen beyond 2027; Trainium pitched as Graviton-style 30–40% price-performance; Q3 print 29 Oct [TokenPost; BigGo; Dealroom]
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]] — Counterpoint preliminary: Q3 2026 global PC shipments 57M, −21% YoY / −13.8% QoQ; Q4 forecast −27% YoY, 2027 flat; memory prices named as the cause; despec and DDR4 revival [BigGo; Counterpoint; The Verge]
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]] — Google Cloud A5X bare-metal Vera Rubin NVL72 GA 'coming' November 2026: Virgo scale-out fabric, Managed Lustre with GPUDirect Storage, planned tiered KV-cache offload beyond HBM, sovereign EMEA regions, planned ceiling 960k Rubin GPUs, first customer Ineffable Intelligence [Converge Digest; Google Cloud blog]
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]] — TrendForce (19 Oct): high-performance package-substrate lead times 48–56 wks, MLCC 35 wks vs ~12 balanced; Nvidia ~₩2tn into SEMCO, Sejong MP Sep 2028; Morgan Stanley $14.3B HP-substrate capex tally with SEMCO ~35% and most capacity after 2H28; SEMCO vs LG Innotek profit divergence [CHOSUNBIZ]
- [[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]] — Unverified expert-interview quote: Samsung HBM ~$4.50 vs Micron ~$4.00 vs SK hynix $3.60–3.80 (Samsung up to 25% premium on 'supply reliability'); generation, unit and contract basis unstated — low signal [Wccftech, 1×]
- [[Research/2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news]] — Nvidia quietly cut Rubin HBM4 22→19.2 TB/s/GPU, NVLink 6 3.6→3.0 TB/s, HGX NVL8 HBM4 −26%; pin rate reportedly 11.7→9.6 Gbps
- [[Research/2026-10-25 - 000660 285A - SK Hynix Reportedly Weighs 16T Won Special Dividend From Kioxia Gains - news]] — SK Hynix reportedly weighs ₩16T special dividend from Kioxia gain (~₩3.2T to SK Square); Kioxia −3.7%
- [[Research/2026-10-26 - SPCX NVDA NBIS - Measured AI SpaceXSI Compute Ramp Highly Confident 13 GW YE2027 - deep-dive]] — Measured AI: SpaceXSI ~2.7 GW GPU-implied YE26, 13 GW YE27 needs ~3.8M GPUs, $300–350B, power the binding gap; backlog ≈1.2 yrs of run-rate [est.]
- [[Research/2026-10-28 - 000660 285A DRAM SNDK - SK hynix 3Q26 Business Results Record 104.6T Won Revenue 80pct Margin LTAs Over Half of 2027-28 Capacity - earnings]] — SK hynix 3Q26: revenue ₩104.6T, OP ₩83.3T (80% OM) vs ₩77.2–80.1T pre-print; DRAM ASP +high-20% QoQ, NAND ASP +mid-20%; 14 customers on ~5-yr LTAs covering >50% of 2027–28 capacity; 2027 HBM volume/price finalised; ₩10,000/sh Kioxia special inside ₩20,000 Q3 dividend; ₩22.9T investment valuation loss [IR + transcript]
- [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]] — ZDNet Korea / TrendForce: Nvidia in talks since 3Q26 to move Rubin Ultra from 12-Hi HBM4E to an 8-Hi HBM4/HBM4E mix; Samsung and SK hynix target 8-Hi mass shipments 2Q27 under a separate Nvidia qualification
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]] — Meta up to ~$97.5B equity raise (incl. unagreed $60B ATM) with Nvidia $3B / AMD $1B cornerstone checks; Helios racks in test, custom Instinct planned; Vera Rubin / Spectrum-X / BlueField-4 deployment
- [[Research/2026-10-27 - ASMI AMAT LRCX KLAC 000660 - ASM Reports Third Quarter 2026 Record 1p16B Revenue 2027 Above 5p7B First 1p4nm Sales - earnings]] — ASM Q3 2026: record ~€1.16B revenue; 2027 revenue guided above €5.7B; first solid 1.4nm sales; 1.4nm SAM up 'solid double-digit' vs 2nm with 'higher market share'; supply chains, not orders, the constraint
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-27 - AMD NVDA 000660 MU META - Damnang Can AMD Beat NVIDIA Part 2 Rubin HBM4 Downgrade - deep-dive]] — Damnang part 2: Rubin HBM4 cut (~9.4 Gbps, 19.2 TB/s) flips bandwidth lead to MI455X (+21%); Meta–AMD production training paper; HBM4 allocation becomes AMD's binding constraint
- [[Research/2026-10-29 - 000660 DRAM - CXMT Ships HBM3E Samples Eyes Limited Production Within 2 Months Despite 20-30pct Yields - news]] — CXMT ships HBM3E samples (two versions) to domestic chip designers; limited production within ~2 months at 20–30% yield vs SK hynix ~70%; performance closer to SK hynix HBM3, costlier than imported HBM [1×: Reuters via TrendForce]
- [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]] — KLA FQ1 FY27: revenue $4.14B (+13% QoQ, +29% YoY); Dec-qtr guide $4.7B ± $0.2B (~$210M above consensus), non-GAAP EPS $1.44 ± $0.11, non-GAAP GM 62.5% (memory-cost headwind); CY26 WFE mid-$150B, CY27 >$200B; FY26 shortfall supply-gated (optics); memory ~60% of 2027 mix [IR + call]
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]] — Advantest Q2 FY2026: record quarter; FY guide raised (OP ¥967B, 51.9% margin, net profit ¥741.5B ≈ ¥1,020/sh [est.]); CY26 SoC tester market at top of range (~$11.5B), memory held at midpoint of $2.5–3.0B; >5,000 SoC systems/yr capacity in place, 10,000 'well ahead' of plan [Investing.com summary + prepared remarks]
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]] — Microsoft FQ1 FY27: Azure +48% cc, Q2 Azure guide 49–50%; capex incl. finance leases $45.2B vs $50.67B expected (delayed GPU-as-a-service deliveries pushed to H2), ~75% short-lived GPU/CPU; commercial bookings −12% y/y, commercial RPO flat at $677B; FCF −27%; CNBC forward-capex figures internally inconsistent [CNBC + ZeroHedge]
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]] — Teradyne Q3 2026: revenue $1.306B (+70% YoY), record Memory test, Robotics profitable ($96M); Q4 guide $1.25–1.35B, non-GAAP EPS midpoint $2.10 vs Q3 $2.29 → H2 ≈ H1 (~$2.61B) on a three-quarter plateau [IR press release]
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]] — SK hynix 'sold out to 2029' = >50% LTAs (14 customers, ~5-yr, market-linked bands) + negotiation; CFO: PC/mobile shipments to fall; balance after 2030; Samsung 2027 HBM sold out, KRW 84.4T capex; Q2 DRAM share 38/25/24
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] — Intel Q3: PC units −12% 2026 / −10% 2027 on DRAM/NAND price; memory pricing pressure into 2027; server CPU +30% supply-gated
- [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]] — Kioxia: LTA price terms undisclosed vs SK hynix bands; memory equities trade on second-derivative price signals
- [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]] — Merchant Trainium (late 2027) + TPU revenue ramp (2027): broader accelerator base for HBM (no HBM data)
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]] — SanDisk −13.5% on a beat: sentiment transmission to the DRAM ETF basket; NBM contracts mirror DRAM LTAs
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nscale $45B Anthropic contract + ~$35B IPO under Nvidia credit support; Samsung Q3 record with device loss; TSMC buying 2 AUO fabs for CoWoS; Kinsus AlN substrate; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ~50% OPM on TC bonders; Ibiden, Unimicron 30-month PCB tool lead times
- [[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]] — CXMT files 4F² ES validation, DDR5 RDIMM samples by end-2026; 9M ¥269.0B rev / ¥132.0B NP; Micron skips 4F²
- [[Research/2026-11-01 - 000660 DRAM NVDA - South Korea October Exports Hit Record on AI Chip Export Surge - news]] — Korea 1–20 Oct chip exports $27.5B (+222.5%, 44.7% share); unattributed SK hynix 54%/70% HBM4 claims not adopted
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]] — TrendForce Radar 008: DRAM 19 wks but Very Tight (32/64GB RDIMM); Samsung 70–80% (10 customers) / SK hynix 50% (14) under LTA; shortage into 2028–30; Alphabet FCF −$9.1B, Meta first burn, MSFT $18.6B
- [[Research/2026-11-05 - 000660 - Alleged HBM China Packaging Loophole Junk-Chip Strip - news]] — alleged HBM China packaging loophole / Shenzhen strip [BigGo]
- [[Research/2026-11-05 - 000660 285A SNDK - Apple Unprecedented Memory Warning Micron SK Hynix Trade - news]] — Apple memory warning; consumer ASP spill [Investing.com]
- [[Research/2026-11-05 - 000660 NVDA - Huawei Ascend 960DT Samsung SK Hynix HBM - news]] — Huawei 960DT on Samsung/SK Hynix HBM Q1 2027 [aiweekly]
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]] — TSMC 3D DRAM plans at Nvidia request — long-dated fourth-source competitive structure
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]] — Micron Fab11E construction pause (labor) — incremental 2028 bits, not current output
- [[Research/2026-11-07 - 000660 - Taiwan Short Curbs 15BN Fund Korea Margin Waiver AI Rout - news]] — Taiwan/Korea trading interventions during AI/semiconductor liquidation
- [[Research/2026-11-08 - 000660 NVDA - TSMC Denies Exploring 3D DRAM at Nvidia Request - news]] — Tom's Hardware: TSMC denies exploring 3D DRAM at Nvidia request; years from viability even for memory incumbents [Tom's Hardware]
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]] — NVHBM base die as buyer-side price lever; 111% share arithmetic
- [[Research/2026-11-07 - 000660 - SK Hynix 75B Payout Plan Roughly Equals Its Net Cash - news]] — SK hynix ~₩100T return plan ≈ 101% of net cash
- [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]] — TrendForce: Samsung/SK hynix reportedly committing KRW 10–20T each to ASML EUV [1×, unconfirmed]; lead times doubled; ASML short in 2027 and 2028; memory 46% of ASML system sales
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]] — Wccftech/AMD slide: MEXT AI page-tiering to NVMe cuts DRAM per server 20–75% at ~80–99% of all-DRAM perf (vendor, illustrative); Phase 1 EPYC + NVMe only, AMD IT 145→2,000 servers
- [[Research/2026-11-12 - MU 000660 DRAM LRCX AMAT KLAC ASML - Damnang When Will Next Generation DRAM Make Economic Sense - deep-dive]] — Damnang expert call: cost per good, saleable bit as the switching test; 'check F' density decomposition; development-claim ladder; HBM3E ~3× DDR5 wafers per bit; leader node-delay as China catch-up window [1×: Damnang]
- [[Research/2026-11-12 - 000660 NVDA - SK hynix Tops 70pct HBM4 Yield Race With Samsung and Micron - news]] — Chosun Biz: SKH HBM4 >70% yield (unofficial, basis undisclosed) vs Samsung ~80% (Sept); fight moves to yield/cost competitiveness [1×]
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]] — Altman to Samsung affiliate heads: double-counted AI demand, only OpenAI + Anthropic driving large-scale growth; near-term instability risk
- [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]] — SEDaily: Samsung HBM4E mass production H1 2027; Onyang 46T-won back-end fab from June 2028; Q3 HBM share conflicts with Bernstein 22 Oct [1×]
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]] — KCS 1–10 Nov: chip exports $16.6B (+331.2% YoY), 49.7% of exports [1×]
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]] — P Equity (opinion, free post): three-channel key-person read of the Huang exit — regulatory (Megaspeed → tighter export/remote-access controls → guidance risk even on a small DOJ fine), supply-chain relationship discount (restates SemiAnalysis 2027 HBM4 ~$3.0–3.3 vs ~$3.7–4.1/Gb [est.]), vendor financing (Kress questioned backstop deal selection/ROI per WSJ → less neocloud financing → ASIC opening); doubts Culper's >20% grey-channel China share; competitor growth figures [1×: P Equity]
- [[Research/2026-11-13 - 000660 NVDA DRAM - Nvidia CEO Exit Could Give South Korean Chipmakers Greater Leverage in HBM Supply Deals - news]] — ANI/Korea Herald + ad-hoc-news: KSIA leverage argument; Nvidia HBM demand share 66% → 57% → 37.3%; foreign selling of 000660 [1×]
- [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]] — 456X Evening 13 Nov: DDR5 16Gb spot +877% since Aug 2025; HBM packaging 210k → 370k wafers/month by YE28; SK hynix MARS/HBF [1×]
- [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]]
- [[Research/2026-11-15 - 000660 DRAM MU - Judge Denies Motion to Dismiss DRAM Price-Fixing Lawsuit Against Micron Samsung SK hynix - news]]
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: ASIC proliferation adds HBM buyers with own specs (TPU 8i Max 2x HBM bandwidth; Trainium4 NVHBM); HBM pass-through can inflate ASIC revenue
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]] — Semi Doped 16 Nov: SK hynix −7.89% on Nvidia contagion; HBM4 bottleneck rumour pushes Rubin to 1H27; Korean visits to Nvidia postponed; Nanya/Winbond EUV
- [[Research/2026-11-15 - 000660 - Stress Test]] — Stress test: confirmed severity 3 (down from 4); rewrite LOW leg to include share-down/price-up and a Nvidia-demand/buyer-mix leg
- [[Research/2026-11-16 - 000660 DRAM SNDK 285A LRCX AMAT KLAC - Counterpoint Q3 DRAM Revenue Nears 200B Pricing Super-Cycle Not Volume Cycle - news]] — Counterpoint Q3 2026: DRAM revenue ~$200B (~5× y/y), bits ~+4% q/q; conventional DDR/LPDDR now the marginal driver via CPU attach; Samsung seen taking HBM lead in 2027
- [[Research/2026-11-16 - NVDA 000660 NBIS - Nvidia 530B Financial Guarantees Supply Commitments Quarter Trillion - news]] — $530B Nvidia commitments 'mainly memory'; ~19% Nvidia HBM discount
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: Samsung + SK hynix record KRW 88.16T 9M capex, KRW 329.2T cash, SK hynix KRW 98.66T net cash; Samsung–Apple DRAM LTA rumour; TrendForce raises 2027 server DRAM.
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]]
- [[Research/2026-11-19 - 000660 LRCX AMAT KLAC - Samsung SK Hynix 9M Capex 88T Won Cash 329T Won Net Cash 99T - news]]
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]] — China Customs Jan–Jul 2026: Singapore-origin tool imports into Shanghai/Beijing/Anhui $3.456B (2x YoY), CVD $1.93B (~56%), TC/bonding only $6.39M; Anhui heat-treatment Singapore share 3.9%→58.5%; CXMT reportedly mass-producing HBM3E; the US-share fall 16%→4.3% mixes FY2022 with 7M 2026 and is a country-of-origin series [1× web: BigGo/SEDaily]
- [[Research/2026-11-20 - 000660 MU NVDA DRAM - TrendForce HBM4 Prices to Jump Up to 2.7-Fold in 2027 HBM4E Above 5 Dollars per Gb - news]] — TrendForce Seoul roadshow (18 Nov): 2027 HBM4 $3–5.5/Gb vs $2.05/Gb in 2026 (~1.5–2.7x), HBM4E >$5/Gb under discussion; HBM ~30% of DRAM wafer input in 2027 (23% in 2026); conventional DRAM QoQ +10–15% Q4'26 slowing to 0–5% by Q3'27; CXMT 30k→36k wpm in 2027; 2028 supply shift (P5 2×200k, Yongin +300k, CXMT +100–200k post-2028) [1×: TrendForce via SEDaily]
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]] — Micron +6.63% on 19 Nov: 75% of 2027 capacity sold and $32B of multiyear agreements (TomorrowX, 18 Nov), but no product mix, price or cancellation terms; Investing.com attributes the move 'primarily' to Anthropic's $83 IPO ($1B Micron placement); Hynix and SanDisk >+5% premarket, so sector beta [2 sources: GuruFocus/Yahoo, Investing.com]
- [[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]] — Sandisk at the MS APAC Summit (19 Nov): data-center NAND +1,700% YoY to ~half of revenue; 8 hyperscaler NBM contracts with volume commitments structured for ≥80% GM each year, ~2/3 of FY28 revenue; deposits for 2029–31; mid-to-high-teens bit growth (not chasing demand); NAND replaces some DRAM uses at 20–40x lower cost; Kioxia JV ~30% more capital-efficient [2 sources: ad-hoc-news, Investing.com]
- [[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]] — Reuters (19–20 Nov): after the BIS rule effective 19 Nov, TSMC halts affected Chinese ≤16nm orders without a licence and limits them to 28/40nm with no HBM or advanced packaging; self-verification and third-party packaging/test certification routes closed; smartphone exemption removed; KYC on parents, shareholders, intermediaries and shipping routes; Samsung also paused some China orders (ByteDance, Kunlun) [2 sources: Reuters, FT via TradingView]
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]] — SEMIVISION policy essay: the 16nm curb moves control from chip specs to eligibility to use the manufacturing ecosystem (fab, packaging, HBM, cloud access); scarcity shifts to trusted, traceable, compliant capacity; freed TSMC capacity absorbed with a reallocation lag; framing on public reporting, no new data, Chinese revenue at stake not quantified.
- [[Research/2026-11-21 - 000660 BESI AMAT - SK hynix Plans to Order Hybrid Bonders for Next HBM From Besi - news]] — SK hynix plans initial + follow-on hybrid bonders for 16-Hi+ HBM from Besi (~100 nm vs ~500 nm for Hanwha Semitech/Hanmi); plan, not placed order
- [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]] — Google buys TPU v8t HBM direct; Bernstein's ~$50B is Broadcom margin, not HBM price; price caps in some LTAs; SemiAnalysis 2028 HBM −30% (9.0→6.4 EB); design-stage involvement becomes the axis
- [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]] — Apple +$33B purchase obligations to secure memory; Samsung/SK hynix shifting wafers to server DRAM and HBM4
- [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]] — NAND contract turn to Q1'27 while DRAM contracts stay +8% Q4'26 / +5% Q1'27 (TokenPost)
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]] — Samsung ~fully booked through 2029; 10 LTAs signed + 10 negotiating; 2031 tenors sought
- [[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]] — SoftBank ~$1T SK hynix idea, dropped; foreign control needs Korean approval
- [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]] — Memory/substrates/optics drive Nvidia's ~$100B commitment build; TPU 8i 2027 targets −20%; Wonik IPS DRAM tools +177%
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]] — Vik's Newsletter (22 Nov, post-TomorrowX): Druckenmiller 'least 12-month clarity in ~50 years', infrastructure a tactical trade on washed-out positioning but no longer the engine, 'tasks, not tokens'; Vik calls bottleneck hunting over and favours TSMC (capex conservatism), WFE and perf-per-watt; cites SemiAnalysis 2030 capex ~$1.5T → ~$900B [1×].
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: no LTA cuts, 2027 sold out, >half of 2028 under LTA; OEM server repricing 25–45%; Tesla AI4.5 32→24GB
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov: Goldman 2028 commodity roll-over (PTs −43%) vs HPE shortage through 2H28; HBM $237B 2028
- [[Research/2026-11-25 - 000660 DRAM SNDK 285A NBIS MU - AI Server Buyers Face Surprise Price Hikes After Signing Contracts - news]] — FT via JoongAng: OEMs re-price signed AI-server orders up to 45% (documented ~11–13%); memory-heavy nodes 2–3×; buyers mostly pay
- [[Research/2026-11-25 - 000660 AMAT LRCX KLAC MU - Micron Accelerates HBM Expansion in Singapore and Taiwan - news]] — Chosunbiz: Rubin HBM4 SKH 60–70 / Samsung 25–30 / Micron remainder; Micron HBM wafer input ~100k/mo by YE26; capex skewed to post-2028 cleanrooms [1×]
- [[Research/2026-11-25 - 000660 DRAM MU - Apple Nears 4-5 Year DRAM Deal With Samsung a Break From Short Contracts - news]] — Korea Herald: Apple nears 4–5yr Samsung DRAM deal at market-linked price (no floor); SK hynix–Apple LTA reportedly signed; 4Q26 conventional DRAM +10–15% QoQ forecast
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]] — Semi Doped 25 Nov: TrendForce cuts 2027 DRAM/NAND revenue (DRAM flattening 2H27); consumer unit destruction (HP, Ambarella, Xiaomi); SK hynix licenses YMTC Xtacking; Samsung 48GB HBM4E at ISSCC; CXMT vertical-gate DDR5 / Huawei custom HBM papers
- [[Research/2026-11-26 - 000660 - SK hynix Reaffirms 100T Won 2026 Shareholder Return in Value-up Filing Credit Upgrades - news]] — SK hynix value-up 6-K: ₩100T restated; Moody's A3 / S&P A- / Fitch BBB+; only ₩64.6T board-approved; Q4 dividend floor ≥₩15.4T
- [[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]] — ODM GPU lead times 14–40 wks; server prioritised over graphics DRAM; first PC-side memory-elasticity signal [1×]
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: USTR 301 Korea report (>70% DRAM; memory exempt via 232); SK hynix 3D DRAM ~2031; Micron Taoyuan chatter; Samsung MD310 CXL 3.2 module (samples early 2027)
- [[Research/2026-11-27 - NVDA ALAB AMZN 000660 MRVL - SemiAnalysis AWS Challenger Trainium3 Inference and Microarchitecture Deep Dive - deep-dive]] — SemiAnalysis 27 Nov: Trainium3 on vLLM beats every accelerator except Vera Rubin on perf/TCO vs p90 interactivity (73.5% vs GB300+SGLang 53% modelled margin at 135 tok/s/user [1×: SemiAnalysis]); 17% of GB300 FP4 flops but 61% of bandwidth at ~30% TCO; 144GB HBM "Short King"; Trainium3n on 320-lane Scorpio X
- [[Research/2026-11-27 - 2344 MU PANW CRWD IOT - Semi Doped Why NOR Flash Memory Is the Attackers Holy Grail - video-transcript]] — Semi Doped 27 Nov (Winbond guest Nir Tasher): AI-lowered attack cost + EU Cyber Resilience Act push root of trust into monolithic hardware-only secure NOR; vendor-sourced, no financials
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-26 - 000660 SNDK 285A DRAM - Samsungs Memory Chip Production Capacity Through 2029 Is Already Booked - news]] — SamMobile/Economy Tribune: Samsung 2027–29 memory capacity "mostly" booked, customers asking to 2031, signed LTAs carry price floors, ceilings under discussion (one unnamed source; LTA counts from 29 Oct call) [1×]
- [[Research/2026-11-26 - 000660 - Huawei May Unveil Custom HBM Architecture with 2x HBM4 Interface Width and Hybrid Bonding - news]] — TrendForce: Huawei ISSCC 2027 paper on 4096-bit, 64-channel HBM with integrated controller, 5-layer W2W hybrid bonding; Ascend 960DT (Q1 2027) still uses Samsung/SK hynix HBM via grey market [1×]
- [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]] — Nikkei: Samsung and SK hynix cross-license parts of YMTC Xtacking wafer-bonding patents for 3D NAND; YMTC ~14% share; SNDK +11.07%, Hynix +5.41% on the day [1×: Nikkei via Investing.com]
- [[Research/2026-11-27 - 000660 - SK Hynix Doubles Share Buyback Pace After 63pct Plunge - news]] — SK hynix doubles daily buyback execution (~350k→~700k shares) after a 62.8% fall from the June high; ₩100T FY26 envelope unchanged; follow-up ≥₩10T decision pulled forward [1×: BigGo]
- [[Research/2026-11-27 - NVDA SPCX CRWV - NVIDIA Rack Shipment Forecasts Raised as Nomura Lifts 2027 NVL72 Target to 75000 - news]] — Nomura lifts 2027 NVL72 racks 66k→75k (≈2k is 2026 slip; 2026 62k→60k; two-year +5.5% [est.]); SpaceX +7 GW ≈21k racks ≈28% of 2027 [est.]; 2028 flat at 77k [1×: Nomura via 456x]
- [[Research/2026-11-27 - 285A SNDK - Kioxias 3rd-gen XL-Flash Hits Optane-class 3us Read Latency with 70pct Higher Density - news]] — Tom's Hardware: Kioxia XL-Flash Gen 3 — 3 µs SLC read, ~70% higher density, samples end-Q1 2027; GP2 'Super High IOPS' SSD >18M IOPS, up to 50 DWPD, eval samples end-2027 [1×]
- [[Research/2026-11-26 - SPCX - SpaceX Funds Half of 18B Share Grant Under 5-Year Lockup - news]] — SpaceX funds half of an $18B child-account share grant: Musk $9B existing stock + SpaceX $9B new issuance (~70M shares at ~$127 [est.]); unlock at 5 yrs or age-17 year-end, whichever first [1×: 456x]
- [[Research/2026-11-28 - 000660 MU NVDA - Damnang Is the Memory Industry Done - deep-dive]]: Related Research. Damnang: memory downturn as plateau with a floor (LTAs, annual HBM pricing)
- [[Research/2026-11-29 - 000660 DRAM MU - Micron Japan Head Says Customers Get About Half Their DRAM 2027-28 Tighter Hiroshima 2H28 - news]] — Nikkei interview (Micron Memory Japan president Nosaka): customers get ~50% of requested DRAM in 2026; 2027–28 "tighter still"; Hiroshima greenfield tool move-in 2H28, volume 2029+; 2027 book ~75% sold (Mehrotra), "sold out" is relay inflation [4 relays, one origin]
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]] — KGI (10 Nov) + Korean exclusive via PBX Science: Google TPU v10t (2028/29) custom HBM5 up to 512GB (~2.7× Ironwood), MediaTek candidate for base die + SerDes, TSMC A14 compute die, Intel EMIB-T packaging; no stacked-DRAM vendor named [1× broker origin]
- [[Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news]] — USTR levers (35% credit, Intel Ohio DRAM, Dalian tools) — Korean capex-mix risk; MU relative winner
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]] — Goldman 2028 DRAM −19% / NAND −21% vs Micron Japan / Samsung 2H28-tight supply — quantified disagreement on 2028
- [[Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news]] — Samsung refused Tesla-funded capex (pricing power); Tesla AI4.5 32→24GB (small demand destruction)
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]] — floor-without-cap LTSA claim [1×: fund]; DRAM front-end shipments +58% YTD
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: 30 Nov report of SK hynix Ohio DRAM fab ahead of 31 Dec credit deadline (subsequently denied; distinct from Solidigm’s dropped New York NAND project); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]] — Semi Doped 7 Dec: Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks
- [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]] — Tom's Hardware 8 Dec: China draft export rule covers DRAM design technology in the same 'AI chip design' entry as bonded 3D NAND
- [[Research/2026-12-08 - 000660 285A NVDA - SK Hynix Drops NY Fab Plans - news]] — Chip Briefing 8 Dec: Solidigm NY fab dropped; FT: Nvidia ~1/5 of SK hynix revenue
- [[Research/2026-12-08 - 285A 000660 - Kioxia Shares Surge on Buyback US Listing Plans - news]] — Investing.com 8 Dec: Kioxia buyback + US ADS; SK hynix stake mechanics
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]] — TrendForce 8 Dec: 2027 AI server growth ~30%, GPU ~30%, NA CSP ASIC +85%, top-9 CSP capex +55%
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: Bernstein (chatter) NAND peak within 6 months, DRAM within 12, decline from 2028, Micron downgraded on falling Chinese cloud orders; SK hynix HBM base-die MAC study (~2030); Gwangju four memory fabs, first output June 2030 [1×]
- [[Research/2026-12-08 - NVDA AMD VRT 000660 NBIS SPCX - Semi Doped Why Akash Systems Uses Diamonds to Cool GPUs - video-transcript]] — Semi Doped / Akash Systems: vendor claim that inference code throttles GPU–HBM transfers to respect a thermal limit; HBM5 integrated-cooling roadmaps, no vendor named [1×, sponsored]
- [[Research/2026-12-08 - NBIS 000660 MRVL NVDA - BIS Interim Final Rule Restricts Remote Access To Advanced SI Chips - news]] — Jones Day via Legal 500, 8 Dec: BIS remote-access IFR — exporter presumed to know of a violation if a data centre won't document ownership screening; >12M TPP (~750 H100) threshold; no license exceptions; incumbent licences due 17 Feb 2027; US-HQ carve-out; AI Diffusion tiers repealed
- [[Research/2026-12-09 - 000660 - CXMT Begins HBM3E Mass Production at 40pct Initial Yield Morgan Stanley - news]] — M Today 8 Dec: Morgan Stanley (5 Dec) — CXMT HBM3E mass production from November at ~40% initial yield vs 20–30% expected [1×]; China 2027 HBM3E enough for only ~800k accelerators, shortage through 2027
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]] — Korea Herald 6 Dec: SK hynix Japan division-head post, US/Japan/Taiwan AI R&D hubs, TSMC logic base die from HBM4; Counterpoint HBM revenue share 50% in Q2 2026 vs 64% a year earlier
- [[Research/2026-12-09 - 000660 - RBC Says SK Hynix Chinese NAND Weakness Contained to Consumer and Spot - news]] — TheFly/TipRanks 9 Dec: RBC (Outperform, $200 on SKHY) after an IR call — China NAND weakness 'contained largely to consumer/spot'; clean-room-first flexible capex; ₩100T 2026 return well covered by FCF; no outlook update
- [[Research/2026-12-10 - 000660 - Bank of Korea Says Samsung and SK Hynix on Track for Record 363 Trillion Won Unspent Cash - news]] — The Inference 10 Dec: BOK projects a record ₩363T of 2026 unspent cash at Samsung + SK hynix (~8× 2025) and calls low payouts structural; Hynix payout 0.4% → 8.4%, ₩14T Q3 payout; buyback ~700k shares/day; Nov NAND contract ~−8%; 2027 capex est. ~₩62.4T (plan due late January)
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]] — TIKR 11 Dec (KED interview): Amazon in HBM4/4E talks with SK hynix and Samsung for Trainium4 (2H27, 2x Trainium3 memory capacity, TSMC retained); Micron not named; no contract signed; dual-sourcing gives Amazon price leverage
- [[Research/2026-12-14 - 000660 - SK Hynix Roughly 15 Billion Buyback to End Early Testing Market Buying - news]] — TradingKey 14 Dec: SK hynix's ₩20T buyback set to complete as early as 15–16 Dec (Seoul); the program was 23.69% of 7–11 Dec volume (~₩815.5B/day) yet the stock fell 8.12% on 11 Dec; foreigners net sold ₩2.96T in a week; only ~half of repurchased shares slated for cancellation.
- [[Research/2026-12-14 - 000660 MU NVDA - SK Hynix HBM Crown Looks Less Secure as Samsung Closes the Gap - news]] — BusinessKorea/Counterpoint 13–14 Dec: Q3 2026 HBM revenue share SK hynix 44%, Samsung 35%, Micron 21%; SK hynix's lead fell from 33 to 9 points YoY and 8 points QoQ (58→52→44); Counterpoint expects Samsung's share to keep rising as HBM4 scales; no HBM4-only split.
- [[Research/2026-12-14 - 000660 - Alibaba Tencent ByteDance Pursuing SK Hynix Memory Deals Into 2035 per KeyBanc - news]] — TIKR/KeyBanc 14 Dec: Alibaba, Tencent and ByteDance reportedly negotiating server-DRAM supply agreements with SK hynix and Samsung running as far as 2035 (vs 3–5-year norm); China entities ~24.6% of SK hynix revenue; Chinese order cuts read as an export-policy supply limit, not a demand fade; price terms unknown.
- [[Research/2026-12-14 - 000660 SNDK 285A MU - JPMorgan Memory Prices to Peak in First Half of 2027 NAND to Plunge 23pct in 2028 - news]] — BigGo Finance/JPMorgan 12 Dec report: memory prices peak in 1H27; 2028 conventional DRAM −10%, NAND −23%, HBM ASP +15%; LTAs covering >50% of DRAM bits and >40% of NAND bits act as a floor — far shallower than the ≥50% 2028 bust implied by <3x 2027E P/Es.
- [[Research/2026-12-21 - 000660 SK Hynix - HBM Triples in 2027 as Sold-Out Micron Leaves Overflow - News]]
- [[Research/2026-12-21 - 000660 SK Hynix - Second Buyback Closes as Analysts Split on 2027 Earnings - News]]
- [[Research/2026-12-21 - 000660 SK Hynix - Huawei Targets Over 2 Million AI Chips in 2027 but Memory Shortage Threatens Goal - News]]
- [[Research/2026-12-22 - 000660 MU - Samsung to Overtake SK Hynix with 40 Percent HBM Shipment Share - news]]
- [[Research/2026-12-22 - 000660 MU BESI LRCX AMAT - US Targets China DRAM TSV and Hybrid Bonding Tools - news]]
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]] — P Equity 'Industry Chatter' roundup (17 Dec; second-hand, unverified): UBS DRAM ASP path through 2027 turning negative Q/Q in C2Q28E; Goldman tour sees DRAM tightening further in 2027; Edgewater chatter of one US CSP halting December DRAM/SSD purchases; ChosunBiz on 2-Hi/4-Hi HBM configurations
- [[Research/2026-12-24 - 000660 - SK Hynix Sinks 6 Percent on 331-0 China Chip Bill - news]] — TIKR 22 Dec: House 331-0 China chip bill (unsigned); SK hynix China units 24.6% H1 rev / ₩1.1T pre-consolidation OP vs ₩92.0T parent; Dec 31 Wuxi/Dalian licences; unconfirmed Chinese hyperscaler LTA cut talks
- [[Research/2026-12-24 - 000660 MU - Samsung and SK Hynix Extend Memory Supply Deals to Seven Years - news]] — Seoul Economic Daily 23 Dec: Samsung/SK hynix extending Big Tech LTAs to 7 yrs (to 2033); Micron 18 Dec filing RPO $172B (+28% q/q), 7-yr recognition, deposits 2028–2033
- [[Research/2026-12-24 - 000660 MU LRCX AMAT - China Warns of Countermeasures to S.6088 and NDRC Checks CXMT YMTC DUV Inventory - news]] — VLSI Korea 23 Dec: S.6088 passed House 331-0 (unsigned as of 23 Dec KST); MOFCOM countermeasure warning (unnamed); unconfirmed FT NDRC CXMT/YMTC DUV audit
- [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]] — Tom's Hardware 23 Dec (TrendForce secondary report): mild 2027 NAND oversupply, improving 2027 DRAM supply on BIS remote-access CSP squeeze, 32GB DDR5 RDIMM −38% spot
- [[Research/2026-12-25 - 000660 MRVL NVDA AMAT - Trump Says He Will Sign the Chip Export Controls Bill - news]] — NBC News 24 Dec: Trump says he will sign the export-controls bill and will not veto it, 'soon, as it gets sent to me' (stated intention, no signature reported); China's Foreign Ministry threatens 'resolute countermeasures'
- [[Research/2026-12-25 - 000660 - SK Hynix Board Approves 10 Billion AI and Chip Fund for 2027 - news]] — Seoul Economic Daily 24 Dec: board approved $10B (~₩13.4T, ~14% of ₩98.7T net cash) for outside AI/chip funds in quarterly 2027 instalments; managers unselected, size and timing may change
- [[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]] — BigGo 23 Dec, cross-checked to TrendForce: DDR5 2Gx8 spot −16% from early December to 22 Dec, 16Gb −4.44% w/w to $50.17; 512Gb TLC −1.48% w/w to $9.236; spot only, thin volume
- [[Research/2026-12-25 - 000660 - US and China Extend Trade Truce to July 2027 - news]] — SiliconANGLE 23 Dec: US–China tariff and rare-earth truce extended six months to 10 July; does not settle S.6088; predates Trump's 24 Dec statement that he will sign
- [[Research/2026-12-25 - 000660 NBIS NVDA - Man Group Sees Hyperscaler Capex Expectations Peaking in 2027 - deep-dive]] — Man Group 2027 outlook (early Dec, undated): hyperscaler capex expectations 'appear to have peaked' and look biased to the downside in 2027; an expectations call, not a forecast that spending falls
- [[Research/2026-12-27 - 000660 MU NVDA - Samsung Plans 20 Trillion Won HBM4E Build of up to 160,000 Wafers - news]] — Cloud News 26 Dec relaying Hankyung: Samsung reportedly plans >₩20T and up to 160,000 wafers/month for HBM4E, 30–40K of it converted from P3 conventional DRAM (unconfirmed); TrendForce separately sees 2027 HBM revenue share Samsung 40% vs SK hynix 32%
- [[Research/2026-12-27 - 000660 - SK Hynix China Fab Tool Licences Expire 31 December with Renewal Clouded - news]] — Korea JoongAng Daily 22 Dec: annual US tool licences for Samsung and SK hynix China fabs expire 31 Dec; bill text exempts existing non-Chinese-owned fabs, batch approvals remain possible, last year's approval came on 30 Dec
- [[Research/2026-12-27 - 000660 FORM - SK Hynix Qualifies Korean HBM Probe Card Makers as FormFactor Lead Times Pass a Year - deep-dive]] — VLSI Korea 26 Dec: SK hynix is qualifying TSE, Micro2Nano and PMT for HBM probe cards after overseas lead times passed one year; FormFactor still >80% of supply (industry est.), meaningful Korean volume 2028 at the earliest
- [[Research/2026-12-28 - 000660 - SK hynix HBM4E 8-Hi mass production starts early - news]] — Wccftech / Chosun 27 Dec: SK hynix starts early mass production of 8-Hi (32 GB, >16 Gbps, 20% lower power, 1.5x stack yield per die vs 12-Hi) HBM4E for customer qualification; mix shifted from 12-Hi on customer demand
- [[Research/2026-12-28 - 000660 - SK hynix ADRs Trade 44 Above Seoul Shares Despite Nasdaq Listing - news]] — Seoul Economic Daily 27 Dec: SK hynix Nasdaq ADRs averaged a 40.8% Dec premium (44.3% on 23/24 Dec closes, up from 30.7% in Jul) as the 177.9M-share conversion cap exhausted in the offering blocks arbitrage to 000660
- [[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]] — BigGo / Omdia 27 Dec: Nvidia's share of total HBM demand projected to fall 71% -> 57% -> 43% in 2027 as AMD/ASICs grow; Goldman/TrendForce/Counterpoint see Samsung overtaking SK hynix in 2027, offset by 2026-27 LTAs and 50-90% higher 2027 HBM prices
- [[Research/2026-12-28 - 000660 - Trump Reportedly Rules Out a Veto on the China Chip Bill SK Hynix China Fabs Just Lost Their Way Out - news]] — TIKR 27 Dec: Trump reportedly ruled out vetoing the China chip bill; even if Wuxi DRAM and Dalian NAND qualify for the existing-fab exemption, maintenance-only US licensing leaves best case as two fabs frozen at current technology (small profit share; 2.4x fwd P/E)
- [[Research/2026-12-29 - 000660 - SK Hynix and Samsung Stocks Slide in Asias First Trade on Trumps Chip-Bill Flip - news]] — Trump lets China chip bill become law unsigned; mixed first-session selling.
- [[Research/2026-12-29 - 000660 - CXMT Removed from Pentagon Chinese Military Companies List - news]] — CXMT removed from Pentagon military companies list; modest widening of Western DRAM access.
- [[Research/2026-12-29 - 000660 - Nvidia HBM to Take More EUV Capacity Than Logic by Q2 2027 - news]] — Epoch AI estimates of Nvidia logic and HBM EUV consumption.
- [[Research/2026-12-29 - 000660 - Samsung Reportedly Targets 580 Trillion Won Operating Profit in 2027 - news]] — Reported Samsung 2027 profit target and diverging DRAM spot prices.
- [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]] — High memory costs push inference cache toward NAND.
- [[Research/2026-12-30 - 000660 - TrendForce Q1 2027 DRAM Contract Prices Rise as NAND Turns to Oversupply - news]] — TrendForce expects Q1 2027 DRAM contract prices to rise and NAND contract prices to fall.
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]] — IDC forecasts record 2027 semiconductor revenue driven mainly by memory.

## Related Sectors and Macro

- [[Sectors/NAND Memory & Storage]]: Sister memory sub-sector; Solidigm IPO catalyst inside SK Hynix
- [[Compute & AI Compute Accelerators]]: HBM downstream demand source; Nvidia 60-65% CoWoS pre-booking; HBM content per GPU trajectory
- [[Sectors/Semiconductor Capital Equipment]]: ASML EUV monopoly upstream of HBM; BESI hybrid bonding; HBM4 packaging equipment intensity
- [[AI Bubble Risk and Semiconductor Valuations]]: $650B AI revenue requirement for 2030; Taiwan kinetic tail risk; hyperscaler capex digestion-phase scenarios

- [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]]: Samsung Giheung NRD-K Line 2 → 2nm HBM base-die send-fab 2H28 [1×]

- [[Research/2026-08-15 - 000660 - CXMT Most Valuable China Chipmaker - news]]: CXMT $540.5B / Nomura ~18% DRAM production share by end-2028; no qualified HBM

- [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]]: custom B-die axis + HB erasure of MR-MUF; MU no cooling block
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: memory ~70% of rack; Jason TC-NCF-in-HBM4 aside; d-Matrix 3D DRAM; HBF 25× α
- [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]]: announcement-volume vs patent-priority ranking; four pick-and-shovel layers; near-term P&L still electrical
- [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]]

- [[Research/2026-09-05 - 000660 - Micron HBM Capacity Toward 100k Wafers Month YE26 - news]]: Micron HBM toward ~100k wpm YE26 (~60k add); HBM4 mix→~50%; gap vs Koreans ~150–200k each narrows — capacity≠Rubin allocation

- [[Research/2026-09-06 - 000660 - SK Hynix Wafer Purchases Jump 104pct QoQ HBM4 Stockpile - news]]: SKH wafer spend +104% QoQ HBM4 stockpile vs Samsung conservative; HBM share 58%; >70% initial Rubin HBM4 colour; tool 3–4% hike window
- [[Research/2026-09-06 - 000660 - Samsung SK Hynix AMEC China Tools After VEU Ends - news]]: Korean China fabs post-VEU on annual BIS licenses; AMEC etch/dep evaluation reported (denied) — tool-access hedge, not live supply cut

- [[Research/2026-09-23 - TSM CRWV NVDA - Semi Doped Daily Update September 23 - news]]: Semi Doped 23 Sep — CXMT AI DRAM factory tripling colour
- [[Research/2026-09-24 - TSM 000660 AMAT - SEMIVISION Taiwan Localization Supply Chain - news]]: SEMIVISION — Yongin mega-cluster KR memory self-sufficiency vs Taiwan ecosystem
- [[Research/2026-10-10 - NVDA 000660 AMAT LRCX KLAC - GF TSMC 2B CoWoS Interposer Malta 1H28 - news]]
- [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]
## Log


### 2026-11-05
- [[Research/2026-11-05 - 000660 - Alleged HBM China Packaging Loophole Junk-Chip Strip - news]]: Alleged HBM China packaging loophole (junk-chip strip; gray HBM3E ~$4k) + Huawei 960DT Korean-HBM pitch — distributor-layer leakage colour for the HBM sleeve; alleged/reported only.
- [[Research/2026-11-05 - 000660 285A SNDK - Apple Unprecedented Memory Warning Micron SK Hynix Trade - news]]: Apple 'unprecedented' memory warning + Dec GM down + Mac/iPad constraints — consumer DRAM/NAND ASP spill from AI HBM prioritization.
- [[Research/2026-11-05 - 000660 NVDA - Huawei Ascend 960DT Samsung SK Hynix HBM - news]]: Huawei Ascend 960DT client pitch on Samsung/SK Hynix HBM with Q1 2027 pull-in — tests Dec-2024 HBM control effectiveness at Korean distributor layer.
### 2026-09-28
- [[Research/2026-09-25 - NVDA 000660 MU - Semi Doped Daily Update September 25 - news]]: Semi Doped 25 Sep — SK hynix HBM CEO colour + YMTC/MU patent friction as HBM/server-DRAM scarcity sleeve adjacency.
### 2026-04-23
- Sector note created by /thesis 000660 — first thesis in this sector. Scaffold-only; analytical content to be added via /deepen or /surface. DRAM/HBM sector split from prior NAND-inclusive memory coverage; now symmetric with [[Sectors/NAND Memory & Storage]].
- **Full population from vault synthesis + deep web research.** Replaced placeholder content across all 8 sections (Active Theses, Key industry questions, Industry history, Competitive dynamics, Product level analysis, Acquisitions and new entrants, Macro shifts, Investor heuristics). Sources: SK Hynix Q1 2026 earnings (record 72% op margin, 57% HBM share), TrendForce/UBS/BofA/Goldman/Morgan Stanley/Macquarie consensus aggregation, vault research notes (5 HBM-specific deep dives), web research (CXMT IPO + HBM3 timeline slip, Samsung HBM4 Nvidia qualification + 30% Rubin allocation, Micron Rubin exclusion, BESI Kinex hybrid-bonding qualification timing, TSMC CoWoS quadrupling to 130K WSPM, Huawei HiBL/HiZQ in-house HBM). Status changed draft → active. Key non-consensus calls: (1) Incumbent Erosion (62%→45%) is structural, not cyclical; (2) MR-MUF lead inverts at HBM5; (3) CXMT is wrong-timing bear case (commodity DRAM 2028-2029, not HBM); (4) DDR5 profitability surpasses HBM3e Q1 2026; (5) HBF $5-10B option unpriced; (6) custom HBM vendor lock-in makes 2026 share allocations sticky for 3+ year roadmaps; (7) Korean equity discount = clean multiple-expansion path. Reminder to run `/graph last` after this edit per CLAUDE.md metadata-ownership rule.

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Integrated into Macro Shifts §5 Geopolitical Bifurcation as April 2026 overlay — distinct from 2019 HF precedent because HBM-temporary-bonding adhesives are directly named at risk. Adds unpriced 2026 HBM tail risk for Samsung/Hynix; TSM less exposed per Taiwan/Korean localization. Snapshot: [[_Archive/Snapshots/DRAM & HBM Memory (pre-sync 2026-04-24-101646)]]
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: DRAM pricing trajectory "double or triple" + true incremental supply not until 2028 reinforces Macro Shifts §1 (AI Accelerator Unit Growth Binds HBM Demand) and the 3:1 Wafer Penalty section. Added to Related Research.

### 2026-04-26
- Refactored: Restructured Key Industry Questions from research summaries to six framework-level analytical tensions (triopoly discipline kill mechanism, cycle-leader rotation logic, 3:1 wafer penalty self-correcting vs self-reinforcing, HBM incumbent kill mechanism at integration boundary, base-die lock-in half-life, Korean equity multiple re-rate). Inserted new §Cycle Dynamics & Game Theory between Industry History and Competitive Dynamics — covers (1) game theory of capital investment with strategic-instrument table, (2) technology roadmap race with sole-source ASP premium logic, (3) yield deltas with 8-driver decomposition table explaining the 30-point HBM3E vendor spread, (4) pricing volatility patterns across 5 cycles, (5) margin trajectory outcomes with idle-wafer cost-compounding mechanism, (6) 2017-2019 cycle case study (Samsung peak → -55% trough recovery), (7) 2023-2024 cycle case study (HBM3 inflection → SK Hynix sole-source). Stripped HBM1-HBM6 verbose generational roadmap table from Product-Level Analysis (current-generation vendor specs retained). Stripped all HBF commentary: Macro Shifts §7 deleted (renumbered §8 → §7), Investor Heuristics #5 deleted (renumbered 6→5 through 10→9), Memory Tier diagram HBF column removed, Related Sectors HBF reference removed. Reminder to run `/graph last` per CLAUDE.md metadata-ownership rule.

### 2026-04-27
- Addressed user callouts: Added new subsection §Cycle Dynamics & Game Theory → The Evergreen Reset Hypothesis — Bull Scenario and Break Conditions, addressing the 2026-04-26 [!question] callout on whether memory structurally re-rates from cyclical to evergreen oligopoly. Analysis covers (a) three structural arguments anchoring the bull case (three-player floor, technological parity, capex coordination tractability), (b) quantified upside per memory name under 25x re-rate (SK Hynix +210-310%, Samsung +50-110%, Micron +90-130%, Kioxia +120%), (c) five conditions that prevent reset (CXMT 4th-entrant, Samsung capex breakout, demand-side compression, persistent process-node dispersion, Samsung's HBM-to-commodity wafer-swing flexibility), (d) diagnostic test (HBM ASP flat/rising while one vendor's share falls 5+pp — never observed in DRAM history; first testable Q3-Q4 2026 on Rubin allocation), (e) probability-weighted net read (60% base / 25% partial / 15% full reset). Callout converted to addressed ledger entry with pointer to body section. Reminder to run `/graph last` per CLAUDE.md metadata-ownership rule.

### 2026-05-11 (/sync)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Added new Macro Shift §8 (Materials Moat — Namics EMC Exclusivity and JEDEC Height-Spec Relaxation) reframing MR-MUF debate as supplier-anchored not process-anchored; introduced 3-scenario Namics renewal probability table; documented JEDEC 720→775→900µm height extension pushing MR-MUF runway through HBM5 first-gen 20-Hi (2028-2029); introduced dual-sourcing waterfall framework (qual → allocation → parity pricing). Competitive Dynamics Packaging-Technology Hierarchy: revised "MR-MUF temporary cushion" framing to "2024-2029 process moat anchored by Namics"; reclassified Mar 2026 SK Hynix BESI Kinex order as logic-line/2nm primary (dual-use HBM5). HBM5 hybrid-bonding mandate moved from HBM5 first-gen to HBM5+ 24-Hi (2029-2030).

### 2026-05-24 (/sync all)
- [[Research/2026-05-22 - 000660 - Stress Test]]: SK Hynix 5🔴/5🟡/0🟢 stress test surfaces HBM-incumbency fragility: (1) Namics EMC sole-supplier exclusivity (contract expiring 2026-2027) is the single largest unhedged tail for the entire sector's MR-MUF moat — already captured in Macro Shift §8 but warrants explicit Bear-scenario testability framing; (2) Samsung 30% Rubin allocation reset risk feeds the §Cycle Dynamics → Evergreen Reset Hypothesis diagnostic (HBM ASP flat/rising while one vendor's share falls 5+pp); (3) testability tightens H2 2026 — HBM5 sampling visibility + Samsung HBM4 Rubin allocation print are the leading observables. No sector-conviction change — basket framing unchanged; stress test reinforces the "Namics renewal is the single decisive event for triopoly stability" framing already documented.
- [[Research/2026-05-24 - 2802 vs 6857 - Competitive Comparison]]: Ajinomoto (ABF substrate, 2802.T) vs Advantest (HBM/SoC test, 6857.T) competitive comparison surfaces test-equipment-tier as a picks-and-shovels insulation parallel to ABF moat — both names monopolize a chemistry-IP / capacity-scarcity stratum in the HBM/Vera-Rubin backend that is structurally orthogonal to upstream WFE cycle volatility. Direct sector relevance: Advantest HBM-test monopoly (3K→5K capacity scale-up 2025-2026) is the backend complement to the Namics EMC moat documented in Macro Shift §8 — both rely on single-vendor chemistry/process-IP at backend-of-line; both are leading observables for HBM4 yield-ramp pull-through. No conviction change at sector level; reinforces backend-monopoly framing as a parallel-to-Namics moat structure.

### 2026-06-01 (/sync)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: SemiAnalysis quantifies reverse-scaling (3x→4x bit penalty) + ~7% structural DRAM deficit through 2027 + commodity-margin parity (Samsung milking commodity); integrated into §Competitive Dynamics → 3:1 Wafer Penalty (answers Key Question #3: self-reinforcing). No sector-conviction change.

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis frames memory as the constraint behind N3 logic — reaffirms reverse-scaling (3x→4x bit penalty), the commodity-margin-≥-HBM reversal (removes supply-side incentive to convert → 2027 HBM repricing higher), and the ~11 Gb/s HBM4 pin-speed gate (Micron lagging). Consumer-cut bit-reallocation scenarios: base 10-15% ≈ 3% of DRAM (immaterial); 50% ≈ 14%. Consistent with existing §3:1 Wafer Penalty + Macro Shift §8 framing. No sector-conviction change.

### 2026-08-12
- [[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]: Samsung HBM4 ~80% yield — second-source ASP pressure
- [[Research/2026-08-12 - NVDA 000660 - Kyber HBM4E Rack Economics - news]]: Kyber: LPDDR bill can exceed HBM per rack
- [[Research/2026-08-12 - 000660 SNDK - SK hynix Solidigm Dalian NAND Expansion - news]]: Solidigm Dalian NAND expansion
- [[Research/2026-08-12 - 000660 SNDK 285A - Nintendo Memory Cost Inflation - news]]: Nintendo memory cost inflation
- [[Research/2026-08-11 - MU CXMT Apple DRAM Repricing Fourth Supplier - deep-dive]]: CXMT/Apple fourth-supplier DRAM repricing
- [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]]: Rubin Ultra 8-Hi HBM despec
- [[Research/2026-08-01 - MU SKHY PhotonCap Compute Short Memory Long - deep-dive]]: Compute-short / memory-long
- [[Research/2026-07-23 - MU Shanaka Memory Queue Scarcity vs Rent - deep-dive]]: Memory queue scarcity vs rent

### 2026-08-13
- [[Research/2026-08-13 - 000660 AMAT LRCX - SK hynix Yongin Y2 Cheongju M17 Fabs - news]]: SK hynix KRW 54T Y2+M17 with 2028–29 cleanrooms — supply response lagged (Industry #17); near-term scarcity can coexist with 2029 bit-risk.
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon names higher memory costs as the $20B capex delta to ~$220B — HBM/DRAM as residual governor.
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]: MI455X 12-stack HBM4 — incremental HBM4 stack demand on N2 GPUs.
- [[Research/2026-08-13 - 000660 MU - Samsung zHBM 3D Memory Vision FMS 2026 - news]]: Samsung zHBM is a memory-on-logic roadmap claim, not a near-term allocation print.
- [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]]: CXMT near-term price-taker; glut is a cycle-turn / walled-export problem, not 2026.
- [[Research/2026-08-13 - MU - DDR HBM Yield vs Samsung SK Hynix Deep Dive]]: HBM4 yield ~80% at both Koreans; MU has no public % — yield is not the Rubin-slot excuse.

### 2026-08-14
- Re-ingest expansion: Rubin Ultra 8-Hi (~192 vs ~384GB) is stack-count × take-up not GB/GPU; bit-supply ≤1.63×; CXMT still near-term price-taker. No Samsung>35% or MU board-meter print.
- [[Research/2026-08-14 - 000660 NVDA - SK hynix 720B AI Memory Buildout - news]]: Chey $720B / 58% Q1 HBM / custom-HBM + Nvidia $500B SK Group deal — demand-visibility now, 2028–29 bit-supply later; Rubin allocation still unprinted.
- [[Research/2026-08-14 - 000660 - SK hynix Indiana 3.9B Packaging Groundbreaking - news]]: Indiana $3.87B HBM packaging groundbreaking 27 Aug; MP 2H28 — geographic pack-out, not 2026 wafers.
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]: SanDisk HBF die tape-out; 2027 samples; SKH partner — inference-tier option under HBM, not a 2026 cube.
- [[Research/2026-08-14 - 000660 - SK Group Governance and Minority Cashflow Risk - deep-dive]]: SK Group control-ownership wedge (Chey ~1% Hynix economics vs board control via SK Inc/SK Square pyramid) — reframed Investor Heuristic #9 + Key Q#6: a rational slice of the Korea discount prices the wedge and won't close until the structure simplifies on fair terms; the spring-loaded slice is the discount above it. Snapshot: [[_Archive/Snapshots/DRAM & HBM Memory (pre-sync 2026-08-14-172039)]]

### 2026-08-15
- [[Research/2026-08-15 - 000660 TSM NVDA - Samsung 2nm HBM Base Die - news]]: Samsung extends in-house base-die 4nm→2nm for HBM5/custom (2H28); does not unwind SKH/MU TSMC HBM4 wins.
- [[Research/2026-08-15 - 000660 - CXMT Most Valuable China Chipmaker - news]]: equity-currency / ~18% production-share path; CLOSE qualified-HBM handle unfired.

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: zHBM is placement (heat), not a new process; on-package HBF is beachfront-zero-sum with HBM. MU Tokyo TSV postings ≠ product.
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Aschenbrenner MU line is 13F crowding, not a Q3 allocation print.
- [[Research/2026-08-15 - 000660 - Stress Test]]: 000660 portfolio stress-test filed — $720B / Indiana 2028 supply-response vs LTA-cycle class; deepen Industry Context — conviction unchanged (medium).

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-27
- [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]]: custom logic base die is the durable axis even at 8-/12-Hi; HB erases MR-MUF chemistry — do not silently pick Jason's TC-NCF ship-process aside over Viks' same-week slides.
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: conference dedicated to cutting DRAM's ~70% rack cost is the demand-side response the destock analog needs on the table; HBF is capacity not HBM-BW.
- [[Research/2026-08-23 - MU 000660 - PhotonCap Samsung SK Hynix Went Optical - deep-dive]]: ranking memory-makers by PDK/newsroom inverts the patent+hire order; optics is not 2026 EPS.
- [[Research/2026-08-27 - 000660 - SK hynix HBM4 12-Hi MP 16-Hi Qual - news]]: SK hynix 12-Hi MP / 16-Hi qual; hybrid bonding still 20-Hi+.
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: NVIDIA NVHBM = controller-in-HBM-base-die vs standard HBM4E.
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]] / [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: $22B MU prepay + TrendForce 68% CSP-capex share — contracted scarcity into 2027–28.

### 2026-08-28
- Daily Intel triage: linked new research (AWS 2M / NVHBM / Jalapeño / HBM packaging / memory hike / HBF / Maven / Starbase as applicable).

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]], [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]], [[Research/2026-08-29 - 000660 - Indiana HBM Packaging Groundbreaking H2 2029 - news]], [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]: PhotonCap layer-2 HBM + Day 3 CXL/NAND-tier (not HBM BW) + Indiana H2 2029 MP + unverified Samsung 8-Hi NVHBM — no conviction/status change.

### 2026-08-30
- [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]], [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]], [[Research/2026-08-30 - NVDA 000660 NBIS - Chip Tariff Phase 2 Kills DC Carve-Outs - news]]: Kwak shortage-through-2030 + custom-mix vs Goldman 2026 glut; 64GB DDR5 $1,118 is mix-plus-scarcity transmission; Indiana is quota-relief not near-term bits — no conviction/status change.

### 2026-09-01
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Indiana groundbreaking + 2029 output / shortage through 2030; CXMT first public print (scale, not qualified HBM).
- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Samsung 70%/2031 coverage is a contracted-markets duration print (MSFT/NVDA/GOOG named) and a two-tier HBM tape (spot ~5× LTA) [1×: SEDaily via Wccftech]; S5 foundry→memory and SK hynix Japan JV are considering, not 2026 bits. Challenges Goldman-2026-glut duration, not a Rubin split. No conviction/status change.

### 2026-09-02
- [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]]: NVHBM = platform-defined cHBM (multi-supplier common controller/interface); near-term P×Q redistribution across SKH/MU/Samsung; next rent pool in Memory-on-Logic integration/yield liability — watch GP per accelerator + contract boundary, not share alone. No conviction/status change.
- [[Research/2026-09-02 - NVDA 000660 - Rubin CPX Revived With HBM4 - news]]: CPX HBM4 attach adds incremental stack demand into 1Q27 if revived; flips HBM-sparing GDDR7 narrative. No conviction/status change.
- [[Research/2026-09-02 - 000660 - CXMT HBM3E Risk Production - news]]: CXMT HBM3E risk production = China domestic soak / self-sufficiency; still one gen behind HBM4 MP triopoly — not near-term Western share leak. No conviction/status change.
- [[Research/2026-09-02 - 000660 285A - SK Hynix Japan Memory JV Feasibility - news]]: SK Hynix Japan JV feasibility (power/water site scout) — not committed wafers; continuous with open Kioxia-stake language. No conviction/status change.

### 2026-09-03
- [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]]: Samsung numbers HBM5 ~2x vs sampling HBM4E (~2028 MP); HCB applied to zHBM not 2028 HBM5.
- [[Research/2026-09-03 - 000660 - Hybrid Bonding Roadmap Examined - news]]: Logic HB already HVM; 16-Hi HBM4 stays MR-MUF; HB HBM debut HBM4E/HBM5. Do not overwrite 900 um.

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: HBM highest scarcity→pricing-power / earnings-amplification layer on shipment clock through 2027 — no conviction/status change.
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: CXMT HBM3E risk production + Alibaba testing; Vik China-not-near-term (custom base-die) — domestic-soak not Rubin leak — no conviction/status change.
- [[Research/2026-09-01 - NVDA 000660 - SemiAnalysis Korea Sovereign AI Nvidia Wins Hynix Loses - deep-dive]]: Est. Nvidia HBM4 sweetheart vs peers; SK Group GPU↔HBM barter as alternate FCF-haircut channel — no conviction/status change.
- [[Research/2026-09-04 - 000660 - KEPCO 25T Won Power Bill Prepay Ask - news]]: KEPCO asks memory majors to prepay ~25T won (~$18B) power bills — Korean fab grid/working-capital constraint.
- [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]]: Samsung HBM share 33% Q2 — multi-supplier HBM mix watch into HBM4.

### 2026-09-05
- [[Research/2026-09-05 - 000660 - Micron HBM Capacity Toward 100k Wafers Month YE26 - news]]: ETNews/TrendForce Micron HBM ~40–50k→~100k wpm YE26 with HBM4 mix rising; Korean nameplate still ~150–200k each — triopoly capacity race, not allocation print — no conviction/status change.

### 2026-09-06
- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — TSMC HBM HB CapEx pause hands Samsung/SK first memory-HB window; Vik bandwidth-over-capacity; Samsung HBM5 HB "a while". No conviction/status change.
- [[Research/2026-09-06 - 000660 - SK Hynix Wafer Purchases Jump 104pct QoQ HBM4 Stockpile - news]]: SKH +104% QoQ wafer buy ahead of HBM4; Samsung conservative; >70% initial Rubin allocation colour; upstream tool pricing power returning — no conviction/status change.
- [[Research/2026-09-06 - 000660 - Samsung SK Hynix AMEC China Tools After VEU Ends - news]]: VEU→annual licensing; AMEC China-fab evaluation colour (firms deny); 2026 licenses in hand — structural certainty down, active disruption no — no conviction/status change.

### 2026-09-07
- [[Research/2026-09-07 - 000660 - Washington 100pct Memory Tariff Threat Samsung SK Hynix - news]]: Lutnick/CNBC+KH — up to 100% tariffs on memory not made in America; Indiana packaging/R&D may miss wafer-keyed relief; pass-through into tight DRAM. No conviction/status change.
- [[Research/2026-09-07 - 000660 - NAURA 3D DRAM Etch CXMT 10pct Share - news]]: Counterpoint Q2 — CXMT 10% DRAM rev share / SKH 25% (−4ppt at CXMT expense); NAURA 64L 3D DRAM etch paper unverified. No conviction/status change.
- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: CCSH STAR inquiry ~$4.9B; YMTC ~14% NAND bits — DRAM/HBM sleeve gets Solidigm share-context only. No conviction/status change.

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: De-spec / High-Bandwidth Mistake vindication + Samsung base-die axis + IA BESI liquidation; do not silently merge with Aug Viks/Jason process split — no conviction/status change.
- [[Research/2026-09-08 - 000660 NVDA - Samsung SF4 Half Capacity HBM4 Base Dies - news]]: Samsung SF4 50–60% on HBM4 base dies (~15k wpm); captive vs SKH→TSMC outsourcing split — no conviction/status change.
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: KB Securities <10-day finished inventories; HBM4 ~3× wafer vs DDR; 2027 demand-supply gap >10pp — no conviction/status change.
- [[Research/2026-09-08 - AVGO 000660 SPCX - Anthropic 517B 14.8GW Compute Lock - news]]: Anthropic HBM4→Nvidia partner colour via SKH July agreements; foundry seat Samsung — no conviction/status change.

### 2026-09-09
- [[Research/2026-09-09 - 000660 - Samsung P5 Cleanroom Piping Phase One Active - news]]: Samsung P5 Phase 1 piping contract active (₩148bn); 2027 RFE → late-2028 HBM hub volume — competitive capacity calendar colour for SKH book
- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]: CXMT 10% global DRAM Q2; SKH 26% share / +214% DRAM rev YoY mix-shift; small-batch HBM3E test path — China commodity + longer-dated HBM risk colour

### 2026-09-10
- [[Research/2026-09-07 - NVDA 285A AMD TSM - Semi Doped Daily Update September 7 - news]]: Semi Doped 7 Sep — XL1 three-tier CXL beneath DRAM = long-dated capacity-tier displacement framing (not near-term HBM share/pricing) — no conviction/status change.
- [[Research/2026-09-10 - 000660 - CXMT HBM3E Yield Stuck Near 25pct - news]]: CXMT HBM3E science-project yields (~25%) — China HBM risk deferred; do not merge with 10% DRAM share print — 000660 conviction unchanged.
- [[Research/2026-09-10 - 000660 - OpenAI Samsung Next-Gen Chip Joint Production - news]]: Samsung foundry credibility colour via OpenAI next-gen joint production — adjacent to HBM competitive frame — conviction unchanged.

### 2026-09-11
- [[Research/2026-09-11 - 000660 - China Ascend HBM Shortage Price Hike - news]]: China AI accelerators reprice on grey HBM several× outside-China cost; Huawei HiBL/HiZQ claims lack fab trail — near-term HBM scarcity colour for SKH–Samsung–Micron book.
- [[Research/2026-09-11 - 000660 - SKH HBF San Jose R&D Team - news]]: SKH Americas stands up San Jose HBF org (Founding Technical Lead + AI Workload Intelligence) one month after OCP HBF first spec w/ SanDisk — post-HBM option productization, not 2026 HBM ASP.

### 2026-09-12
- [[Research/2026-09-09 - TSM 000660 SNDK 285A NVDA NBIS - Semi Doped Daily Update September 9 - news]]: Samsung High-NA DRAM HVM target ~2028 (industry first) as process colour vs SK Hynix HBM/AI-memory growth; CXMT 10% DRAM share / HBM3 yield lag in sector watch.
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]: PhotonCap Quantum Map does not score DRAM/HBM sleeve — no quantum revenue print for 000660/memory complex.
- [[Research/2026-09-12 - 000660 285A SNDK - Nomura Memory Margins Toward 80pct - analyst-report]]: Nomura — shortages intensify / prepaid LTAs extend past 2028; Amazon capex partially price not volume — cycle-duration colour for DRAM/HBM sleeve.
- [[Research/2026-09-12 - 000660 - Samsung HBM Share Toward 40pct Q4 - news]]: Sell-side forward share path (33%→~40%) vs Counterpoint ex-post Q2 — competitive HBM revenue-mix colour; allocation still unprinted.

### 2026-09-13
- [[Research/2026-09-13 - 000660 SNDK 285A - DeepSeek V4.1 Flash KV Cache HBM Cut - news]]: DeepSeek Flash KV HBM 1/4 claim — SKH/Samsung ID selloff; unit-error framing (cache slice vs weights/activations) — no conviction/status change.
- [[Research/2026-09-13 - 000660 NVDA - Positron 875M LPDDR vs HBM Inference - news]]: Positron $875M/$5B LPDDR inference path vs HBM+CoWoS — attach-intensity colour for HBM sleeve; Asimov pre-tapeout — no conviction/status change.

### 2026-09-17
- [[Research/2026-09-13 - MU 000660 NVDA - SemiAnalysis Long Live Short King 4hi HBM - deep-dive]]: 4-hi HBM as best $/bandwidth for inference; MU testing vs Korean resistance — mix-shift challenge to taller-stack bit-maximization.
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]: DRAM Very Tight / inventories depleted; GPU only Balanced.
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]: Korea sovereign AI names HBM4 domestic layer; optics blank is US-optics story.
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]: Positron LPDDR inference funding pulse as adjacent colour.
- [[Research/2026-09-17 - 000660 - SK Hynix Intel US Memory Ohio JV Talks - news]]: Tom's Hardware — SK hynix discussing US front-end memory with Intel (Ohio lease or hyperscaler JV) beyond Indiana packaging — conviction unchanged.
- [[Research/2026-09-17 - 000660 - Solidigm Pre-IPO Fund TechBridge Noh - news]]: GlobalNewsTop — ex-SK hynix president marketing Solidigm pre-IPO fund (TechBridge/Noh) ahead of rumored 2027 path — conviction unchanged (Insight #5 / Q6 colour).

### 2026-09-18
- [[Research/2026-09-15 - TSM NVDA AMAT ASML AVGO - Semi Doped Daily Update September 15 - news]]: Semi Doped 15 Sep — SK Hynix deepening TSMC logic partnership for 3D DRAM; same advanced foundry/CoWoS contest as AWS/MTK/Google TPU — memory-side claimant colour.
- [[Research/2026-09-16 - 000660 SNDK - Samsung Memory Boom 100T OP HBM4 Share - news]]: SEDaily memory boom — server DDR5 $1,500 fixed / spot $3,100; Samsung HBM rev-share 21%→33% vs SKH 58%→50%; UBS 2027 bit-share Samsung 41% vs SKH 39% — pricing-power + HBM4 share-chase sector colour.

### 2026-09-19
- [[Research/2026-09-19 - 000660 SNDK - Apple Accepts Samsung 2027 Memory ASP Hikes - news]]: Apple reportedly accepts Samsung LPDDR5X (~+33%) and NAND (~+27%) into Q1 2027 — OEM ASP-floor / buyer-capitulation for commodity memory complex (not HBM4 allocation).
- [[Research/2026-09-19 - 000660 SNDK - Solidigm US NAND Fab Study New York - news]]: Solidigm/SKH US NAND fab study (New York) — onshore NAND optionality adjacent to DRAM/HBM sleeve capacity planning.

### 2026-09-20
- [[Research/2026-09-17 - AMAT 000660 - PhotonCap Hybrid Bonding 22 Company Map - deep-dive]]: PhotonCap HB map — memory HB clock slips ~3y (SK Hot Chips); logic HB already shipping; buyer lower-stack eval pushes 16-high/HB further out — sector packaging-path colour.
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — HBM4 allocation scramble through 2027 intact; CXL attach narrative takes operator-side hit (Morris); CXMT China smartphone DRAM share + HBM entry plans = competitive-pressure colour.
- [[Research/2026-09-20 - 000660 MRVL NVDA - TrendForce CoWoS-L Mainstream Through 2028 - news]]: CoWoS-L vs CoWoS-S (2 SoC+8 HBM ceiling) → higher HBM modules/package on mainstream AI packaging through 2028; EMIB-T overflow not displacement — 000660 attach colour.

### 2026-09-21
- [[Research/2026-09-21 - 000660 - Samsung HBM4 80pct Yield Double Output - news]]: Samsung HBM4 ~80% yield; glass-carrier cleaning 20k→50k → ≥2× HBM4-family output; wafer input +40%; mix ~40%→80%; Counterpoint Q2 SKH 50%/Samsung 33% restated — competitive volume/ASP colour for HBM sleeve; commodity DRAM squeeze second-order.


### 2026-09-23
- [[Research/2026-09-20 - NVDA MU 000660 - IA Calm Before Anthropic IPO Storm - news]]: Frontier-lab rivalry mapped onto HBM supply politics (Micron beg vs SKH rational cuts) — sector supply-discipline colour only; not HBM4 allocation ladder.
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS — CoWoS wafer-eq ~2× 2027 — absolute HBM-cube attach positive on packaging expansion — conviction/status unchanged on active theses.

### 2026-09-24
- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: HBM sleeve reframed as bandwidth/working-set economics, not max-capacity race
- [[Research/2026-09-21 - 000660 AMAT LRCX - PhotonCap SK Hynix Four Packaging Paths - deep-dive]]: Fight after HBM migrates to packaging platforms; electrical-test toll collecting now
- [[Research/2026-09-24 - AMAT LRCX - UBS Silicon Wafer 40pct Hike Capacity Incentive - analyst-report]]: UBS — 12″ DRAM-linked util path + 40–50% ASP gate — start-constraint colour for HBM cubes — conviction/status unchanged on active theses.
- [[Research/2026-09-24 - AMAT LRCX KLAC - ASML Exploring 110 EUV Tools 2028 - news]]: SemiWiki — ASML exploring >110 EUV in 2028; memory chipmakers among supported set — HBM/advanced-memory colour — conviction/status unchanged on active theses.

### 2026-09-25
- [[Research/2026-09-25 - 000660 DRAM - 1b DRAM Cost Above N2 Samsung D0a B1b - news]]: 1b DRAM $/mm² ~54% above TSMC N2; Samsung moves B1b HB into official D0a — cost/scarcity + HBM bonding roadmap — conviction/status unchanged on active theses.

### 2026-09-26
- [[Research/2026-09-23 - TSM CRWV NVDA - Semi Doped Daily Update September 23 - news]]: Semi Doped 23 Sep — CXMT tripling factory commitments into AI DRAM — China DRAM competitive-pressure colour — conviction/status unchanged on active theses.
- [[Research/2026-09-24 - TSM 000660 AMAT - SEMIVISION Taiwan Localization Supply Chain - news]]: SEMIVISION 24 Sep — Korea Yongin mega-cluster aims to replicate Taiwan dense network (fabs+materials+equipment); short-term WFE pull / long-term import substitution for memory ecosystem — conviction/status unchanged on active theses.

### 2026-09-27
- [[Research/2026-09-27 - NVDA 000660 - Bernstein Huawei Ascend 50pct China Share - news]]: Bernstein — Huawei HiBL 1.0 shipping in Ascend 950PR; HBM supply named as Huawei scale bind — China domestic-memory substitute colour for HBM sleeve — conviction/status unchanged on active theses.
- [[Research/2026-09-27 - 000660 SNDK DRAM - Micron HBM Sold Out 22B Backlog Preview - news]]: ad-hoc-news MU FQ4 preview — CY2026 HBM sold out + ~$22B take-or-pay across 16 agreements; firm DRAM ASPs vs Wells cycle-duration trim; Nvidia ramp-delay as conversion-timing falsifier — sector scarcity/ASP colour — conviction/status unchanged on active theses.

### 2026-09-29
- [[Research/2026-09-29 - 000660 - SK Hynix HBM5 TSMC Verification - news]]: SK hynix early CoWoS HBM5 validation with TSMC (OIP Partner) + Rubin 12Hi HBM4/SOCAMM2 — HBM next-node sector colour — conviction/status unchanged on active theses.
- [[Research/2026-09-29 - DRAM 000660 SNDK - JPM HBM Shortage Through 2028 - analyst-report]]: JPM — HBM shortages 20/19/16% through 2026–28; TAM $160B/$282B 2027/28 — multi-year scarcity/pricing-power sector floor into MU Sep 30 — conviction/status unchanged on active theses.

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — Micron FQ4 as first post-surge DRAM ASP read + HBM4 catch-up framed as harder test — sector cycle/HBM colour into 30 Sep print — conviction/status unchanged on active theses.
- [[Research/2026-09-30 - 000660 DRAM - Samsung HBM 30pct Wafer Capacity 2027 - news]]: AllWeather/TrendForce — Samsung EVP: HBM ~30% of DRAM wafer capacity next year; commodity DRAM supply may tighten further — structural wafer-share regime colour for HBM/legacy split — conviction unchanged (medium).

### 2026-10-01
- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 industry print — Q1 FY27 guide + Mehrotra no LOS supply catch-up; HBM/DRAM scarcity duration colour — conviction/status unchanged on active theses.

### 2026-10-02
- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — Samsung HBM ≈30% industry DRAM capacity 2027 + CXMT $5.2B domestic-tool expansion + Teradyne Magnum E2 / Netlist–Micron ITC — sector mix/self-sufficiency colour — conviction/status unchanged on active theses.
- [[Research/2026-10-02 - 000660 DRAM - HBM ASP Double TrendForce 121pct - news]]: Sedaily/TrendForce — HBM ASP +121% / stack ~2×; 8-Hi carries 10–20% per-Gb premium; Samsung HBM share recovery keeps oligopoly contest live — conviction/status unchanged on active theses.
- [[Research/2026-10-02 - 000660 - Samsung HBM4 Base Die Foundry Loss Narrow - news]]: Samsung HBM4 base-die foundry losses narrow; recovery narrative shifts to HBM+foundry share vs commodity DRAM ASP — sleeve competitive colour — conviction/status unchanged on active theses.

### 2026-10-03
- [[Research/2026-10-03 - 000660 DRAM - Samsung HBM4 3x Bit Price Ask - news]]: Maeil — Samsung 2027 HBM4 ask mid-high ~$4/Gb (~3× HBM3E); Oct price-wrap window — named supplier bit-price floor colour — conviction/status unchanged on active theses.
- [[Research/2026-10-03 - 000660 - Samsung HBM4E Interposer Heat Cooling - news]]: Chosun — Samsung HBM4E HCB/HPB + package cooling as interposers scale toward 40× EUV; thermal differentiator colour vs MR-MUF cushion — conviction/status unchanged on active theses.
- [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]]: Taipei Times — Micron Taiwan Fab11E EUV + 2nd Houli HBM packaging mid-Nov 2026 + Miaoli 2H27 — capacity geography / tightness-duration colour — conviction/status unchanged on active theses.

### 2026-10-04
- [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]]: Micron NVHBM/HBM4E base die to TSMC foundry (vs HBM4 in-house); customization lifts ASP/margin path — custom-HBM / logic-base-die competitive colour — no conviction/status change.

### 2026-10-05
- [[Research/2026-10-05 - 000660 DRAM - SK Hynix MSFT Google LTA Deposits Presale Mode - news]]: SK Hynix deposits + DDR5 floors (MSFT/Google press-reported; ~10 LTAs w/ deposits on Q2 call) — deposits/floors are now industry structure (MU SCA, Samsung 70%/2031), not an SKH edge; KEPCO prepay refusal = suppliers hedging duration — no conviction/status change.
- [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]]: Brodog — margin leadership migrated from HBM to commodity DRAM (Micron CDBU/MCBU ~90% vs CMBU 83%); 6.1x FY27 back-solves to normalized EPS ≈ FY26 (market prices peak); FQ1 implied blended ASP decel — cross-thesis: 000660 Risk #6 sizing challenged, MU HIGH leg 2 contradicted; Industry #8/#7/#13 — no conviction/status change.
- [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]]: CTS — CXMT kept NXT:1980i after 2024 licence rule (HBM2/2e-capable nodes); HBM3 yield ~25% — CXMT HBM path physically open absent ban; 000660 CLOSE not fired — no conviction/status change.

### 2026-10-06
- [[Research/2026-10-06 - 000660 SNDK 285A - Solidigm Nasdaq Listing Minority Shareholder Block - news]]: governance-only for the DRAM complex — the SK hynix minority bloc bundles the Solidigm listing with payout (₩375 Q2 dividend; "additional shareholder returns" at Q3 earnings), so the note expects a larger Q3 return package as the price of acquiescence; no DRAM pricing or supply content — no conviction/status change.

### 2026-10-07
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]: CXMT at ~300–320k wspm (~420k 2027E) is Micron-scale in wafers but ~1/5 in revenue — the China supply leg is yield-gated, funded from IPO cash and partly localised in tools and test; TrendForce still sees the gap widening into 2027 — a 2028+ supply response, not a near-term price break — no conviction/status change.
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]]: cross-maker calendar — beyond a few mid-2027 starts (ID1, Tongluo, Y1; plus Miaoli, Fab 11E, M15X already in vault) the Big Three's major adds cluster 2H28–2029, so a 2027 price roll needs demand or CXMT, not greenfield; Samsung is the maker pulling in hardest (P5 tools May–Jun 2027, Yongin 2029, 10 of 17 Korean fabs) — no conviction/status change.

### 2026-10-08
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: technology-by-technology lens — leadership is earned per structure: SK hynix leads conventional TSV/MR-MUF HBM (rung four) but by one insider's view is late on POC and on HB HBM samples (Samsung sampled; performance reservations), Micron reportedly goes straight to 3D DRAM, China sits on the patent rung; VG 4F² buys ~1–2 nodes — a 2028+ structure race (MM #4 / #8), not a 2026–27 pricing input. Cross-thesis: contradicts 000660 "lead transfers to HB" reading (logged on 000660), validates MU roadmap optionality — no conviction/status change.
- [[Research/2026-10-08 - 000660 NVDA DRAM - Samsung 12-Hi HBM4E Reportedly Passes Nvidia Qual - news]]: challenges §Technology Roadmap Race / §Yield Deltas — a completed Samsung HBM4E Nvidia qual 9–12 months before the 2H27 ramp reads as parity one generation early, so the 1.3–1.5× sole-source premium may never form for HBM4E; also cuts against "customer co-engineering is non-fungible"; single-outlet, unconfirmed (base rate: the 2024 HBM3E miss). Cross-thesis: 000660 HIGH leg 2 touched dir=LOW (logged on 000660); MU neutral — no conviction/status change.
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]]: the second derivative keeps falling (+58–63% → +13–18% → +10–15%) while YoY looks euphoric — the commodity price clock is later than the headlines; adds a demand-side channel (power-gap delivery delays → memory inventory, Industry #9 in reverse) that the hyperscaler-capex kill-switch framing does not carry — no conviction/status change.
### 2026-10-09
- [[Research/2026-10-09 - 000660 NVDA - AMD Lisa Su Samsung HBM4 Ask Foundry Leverage - news]]: AMD MI455X HBM4 already Samsung-led; Su Seocho visit + foundry quid aspirational — SKH HBM lock not customer-universal; Nvidia Rubin share kill still the held-book trigger.
- [[Research/2026-10-09 - 000660 SNDK - Solidigm Taiwan DC SSD ODM Site Dec Shipments - news]]: Solidigm Taiwan ODM DC SSD site (Dec 2026) — backend co-location with AI-server ODMs; eSSD bit tightness colour into 4Q26 (NAND leg of memory complex).
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]]: Micron Taoyuan strike auth = unpriced supply-shock option under HBM/DRAM tightness; ASP transmission to sellers if bits lost; Taichung mediation 22 Oct; base case settle not stoppage.

### 2026-10-10
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]]: Micron Taiwan PI — HBM complexity starts pre-stack (Cu/TSV vs array process windows); Taiwan volume base reallocated to current/next-gen; SKH packages as labor benchmark behind MU strike-auth — sector continuity/tightness colour.
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]]: Samsung record OP reinforces extreme HBM/DRAM pricing power; AMD–SKH second-source disclosure supports dual-source allocation map; NAND IPO banks = flash capital-markets adjacency.

- [[Research/2026-10-10 - NVDA 000660 AMAT LRCX KLAC - GF TSMC 2B CoWoS Interposer Malta 1H28 - news]]: CoWoS interposer capacity add at Malta 1H28 — delayed HBM-attach transmission only; no 2026–27 unlock.
- [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]: Counterpoint Oct — Rubin 12-Hi HBM4 not 8; HBM wafer divert persists; DRAM tightness path supported vs capacity-release scare.

### 2026-10-11
- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]: HBF timing/adjacency reset (box/board ~2030; SoC-edge blocked by HBM4 PHY land); NVHBM = Micron/NVIDIA land-grab on same beachfront — no conviction/status change.
- [[Research/2026-10-08 - NVDA Macro - SemiAnalysis Beijing Speed-First AI Safety - deep-dive]]: soft demand adjacency — unconstrained China frontier path supports domestic compute/HBM narrative vs pacing hopes — no conviction/status change.

- [[Research/2026-10-11 - 000660 DRAM NVDA - Samsung 2027 Memory LTAs 75-80pct HBM Incl - news]]: reported Samsung 75–80% 2027 memory LTA cover (HBM incl.) + oligopoly locking race flips spot-to-contract framing; terms/pricing/mix undisclosed — volume-floor colour vs oversupply clearing narrative.
- [[Research/2026-10-11 - NVDA 000660 DRAM - vLLM Vera Rubin NVL72 7.8x Throughput vs GB200 - news]]: soft — Vera Rubin HBM4 ≈2.4× BW vs GB200 raises per-GPU memory-bandwidth intensity; orthogonal to 12-Hi stack debate.

### 2026-10-12
- [[Research/2026-10-12 - 000660 DRAM - SK Hynix Q3 OP Consensus 77T Meritz 80T - news]]: peer margin convergence near 80% (SKH Q3e 78–80%, Micron 80.7%) with DRAM 18 / NAND 21 consecutive months of contract increases; Meritz frames the B2B/AGI cycle as price-inelastic with 2027 shortage "clear" — validates MU (USD reporter, no KRW haircut) and the contracted-markets read; cross-thesis contradictions: none — no conviction/status change.

### 2026-10-13
- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]]: Broadcom capital-not-memory counter-narrative; Penguin AI memory outlook; CXMT 4F²
- [[Research/2026-10-12 - NVDA - BEP Vera CPU Agentic Execution Economics - deep-dive]]: soft HBM attach via agentic CPU stack intensity
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: DRAM Very Tight 20w; PC→server bit reallocation; Samsung ₩107.4T / HBM4
- [[Research/2026-10-13 - 000660 DRAM NVDA - Microsoft Maia GM HBM Scarce Five Year Supply - news]]: MSFT Maia GM Wall — HBM "very constrained"; planning horizon → 5y supply trust; Maia 200 used SKH; Maia 300+ shopping all memory cos + AMD Korea parallel — contracted-markets / scarcity horizon colour.
- [[Research/2026-10-13 - DRAM 000660 - Barclays DDR4 Contract Plus 24pct Three Month Shortage - news]]: Barclays DDR4 contract +24% / DDR5 +20% 3mo; LTAs shift floor/ceiling → market pricing; MU shortage colour thru CY28–29; Citi deficit into 2028 — conventional leading HBM cycle tape.

### 2026-10-14
- [[Research/2026-10-14 - DRAM 000660 - Nanya Q3 85.7pct GM ASP Plus 60pct LTA Pricing - earnings]]: Nanya 3Q26 85.7% GM on one-time LTA re-strike (bits −MSD, flat until 4Q27) + Fab 5A 35.9k→50k wspm; DDR4 row + Investor heuristic #10 added. Cross-thesis sweep: 000660 commodity-margin baseline (30-35%) contradicted — enlarges 2028 bear leg (thesis updated); MU (draft) same exposure; L1 contracted-markets supported (Nanya capacity planned on LTAs) while #15 supply response fires.
- [[Research/2026-10-14 - AMAT 6857 000660 285A - EPIC Center 5B Founding Partners Advantest SKH Kioxia - news]]: all three non-China DRAM/HBM majors hold identical founding EPIC seats — no relative share signal.

### 2026-10-15
- [[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]]: HBM4 mix/share-shock reconstruction — Samsung's 2024 1c + SF4 base-die bet vs SK's 1b + TSMC 12nm + MR-MUF reuse under NVIDIA's >11 Gbps raise; "largest HBM share gets the lowest 2027 price" inverts the HBM3E-era pricing-power map [1×: Damnang est.]. Reconciles with [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]] if the Rubin 12-Hi is mostly Samsung's. Cross-thesis sweep: 000660 Bull #2 / HIGH leg 1 contradicted (flagged in thesis, not merged); MU neutral (Samsung, not Micron, gains). Existing Mental Models #14 dual-source trigger strengthened (no new line; idempotent).
- [[Research/2026-10-13 - AMAT LRCX KLAC - Nutty 10 Semiconductor Equipment Stories 2026 - deep-dive]]: ASML parts repricing = installed-base opex, not CapEx-scale; 8-Hi raises stack count from a fixed die pool — no sector-body delta beyond Related Research.
- [[Research/2026-10-15 - 000660 NVDA - HBM4 Contract Prices Plus 121pct AMD Seoul Supply Scramble - news]]: HBM4 contract +121% YoY 2027 + SK 60–70% Rubin share colour — sector pricing/allocation franchise read.
- [[Research/2026-10-15 - 000660 - HBM4 Backend Equipment Orders Slip to 2027 MR-MUF Spec - news]]: SK HBM4 backend equipment may slip to 2027 — schedule variable (DRAM-first vs MR-MUF drag).
- [[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]]: CXMT 4F² server DDR5 end-2026 + ~10% DRAM share — commodity-server timing pulled forward; not HBM.

### 2026-10-16
- [[Research/2026-10-16 - 000660 - SEDEX 2026 Samsung SK Hynix HBM4E 16Gbps HBF zHBM Base Die - news]]: SEDEX HBM4E spec parity (Samsung + SKH both 16 Gbps, 12-Hi; Samsung sampled first; SKH >20% efficiency); competition moving to custom base die + packaging (Samsung 4nm in-house + Cube) → Industry #8 remap / #2 qualification gate; HBF ~10× HBM capacity, undated. Cross-thesis sweep: 000660 HIGH leg 2 (sole-source HBM4E) contradicted (source thesis, logged); MU unaffected; NVDA procurement leverage mild positive.
- [[Research/2026-10-16 - DRAM 000660 - Micron Taiwan Plant Sold Out for 2027 Workers Want 15pct of Profits - news]]: Micron AATT2 Taichung sold out for 2027, Micron-wide "most" 2027 HBM booked → cube A&T stays the 2027 bottleneck; leans against Goldman oversupply (no price print); Taichung mediation 22 Oct. Cross-thesis sweep: validates 000660 Bear #2 rebuttal and MU volume; a Micron stoppage would shift ASP to SKH/Samsung.

### 2026-10-17
- [[Research/2026-10-15 - TSM 000660 NBIS LRCX AMAT - Semi Doped Daily Update October 15 - news]]: 4F² is now a two-vendor public commitment (Samsung development complete; CXMT unveil YE26, mass production post-2027, cell ≈ Korea's 6F² = parity, not leapfrog); SEMI +41% global DRAM capacity by 2030 is the dated capital-cycle supply response (Industry #15/#17) for the non-HBM sleeve; Anthropic/NTT ~500MW Osaka = HBM demand node. Cross-thesis sweep: 000660 Insight #4 validated (timing, not leapfrog); MU no named assumption touched (Damnang 'skip VG for 3D DRAM' fork already logged).
- [[Research/2026-10-17 - 000660 AMAT LRCX KLAC - SK Hynix US Factory Dalian Equipment Export Approval - news]]: SK Hynix/Solidigm seeking Commerce licence to fill Dalian Mod B with AMAT/LRCX/KLA tools as bargain for US NAND fab — China-tool-for-US-fab dipole; Softigm/000660 adjacency.

### 2026-10-18
- [[Research/2026-10-17 - 000660 DRAM - SK Hynix Confirms 4F2 DRAM as Citi Dates CXMT Mass Output 2028 - news]]: 4F² is now an industry-wide 2028 density step (SK hynix confirmed, Samsung ~2028, CXMT ≥2028 per Citi) — 2028 commodity supply risk is not CXMT-only.
- [[Research/2026-10-17 - 000660 DRAM AMAT LRCX KLAC - CXMT Q3 Guide 115-120B Yuan Capex 80.5B Korea Competition - news]]: shortage pricing finances the competitor: the 2028 wave scales with shortage duration (Industry #3/#17); CXMT a price-follower near term.
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: sell-side 'cycle lengthens, not collapses' base case; revision breadth rolling over while magnitude extreme (late-cycle signature); SKH least aggressive spender.
- [[Research/2026-10-17 - NVDA NBIS 000660 - Microsoft Maia 300 Google Route Margin Shift Not Spend Cut - news]]: GPU→ASIC inference shift is HBM-neutral.

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: HB-for-HBM timing still slipping (Vik) while ASML's D2W entrant targets logic; CXMT DDR5 RDIMM by end-2026 restates the commodity-DRAM timing already logged.
- [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]]: NVHBM base die standardised on TSMC N3 across Samsung/SK hynix/Micron → base-die differentiation leaves the vendor layer for Feynman-era custom HBM; UBS 2027 demand 61.5B Gb (+91%) vs 54.6B Gb supply (~10% short) supports tightness through 2027. Cross-thesis sweep: 000660 share-defence contradicted (Risk 11c), MU validated (easier qual), Samsung qual friction reduced; who books the N3 wafer is open. Mental Models #2 line added.
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]]: standalone Vera CPU racks add LPDDR5X/SOCAMM datacenter bits with no HBM [est.]; no capacity per socket — low signal.

### 2026-10-20
- [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]]: KeyBanc puts the 2027 HBM step in one quarter (Q1 2027, +80–100% QoQ) because LTAs reprice at renewal; take-or-pay, prepaid LTAs to 2031–2035 pre-commit supply to the data centre, leaning against the 2027–28 oversupply path (Industry #17); LTA-share split (SK hynix ~50% vs Samsung 60–70%) is a new asymmetry.
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]]: UBS held its 2027 HBM model through the August–October drawdown (a hold, not a raise); three-buyer market healthier for industry pricing, but the fastest-growing pool (TPU/ASIC) is where SK hynix's lead is least proven; CoWoS binding would show up as finished-stack inventory.
- [[Research/2026-10-19 - 000660 DRAM LRCX AMAT KLAC - CXMT 320k to 600k wpm Capacity Path Apple Pricing Beijing Fab - news]]: CXMT is a commodity-DRAM floor-setter through 2027 and a quantified 2028 supply leg (+56–88% vs 2026), converging with the 4F² step and Gartner's late-2027/early-2028 price call. Cross-thesis sweep: 000660 share leg challenged by the UBS buyer-mix (logged on 000660 Risk 11d); MU validated (KeyBanc top LTA beneficiary); no Tier B peer contradiction appended.

### 2026-10-21
- [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]]: HBM bit supply +27% in 2027, no new fab before 2028 → memory is the binding 2027 input; despec (4-Hi, 192 GB Rubin Ultra) is the customer escape route.
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: binding constraint moved to module silicon (PMIC/RCD/CKD/EPD) capping 32/64GB RDIMM; CXMT 4F² DDR5 'year-end', yield undisclosed.
- [[Research/2026-10-18 - META AAPL - Semi Doped From the Editor Zucks Week Sams Week - news]]: ~1TB-unified-memory frontier model = hypothesis-grade edge LPDDR pull.
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]]: KB: Samsung ~80% of 2027 output / 100% of HBM booked, HBM ASP +100–150% 2027.
- [[Research/2026-10-20 - 000660 DRAM NVDA - TrendForce DRAM Contract Plus 20pct QoQ 4Q26 Slower Gains LTA Caps - news]]: contract DRAM +20% QoQ 4Q26 after ~+80%/+40%; slowing partly on LTA price caps; 8-Hi HBM costlier per Gb than 12-Hi in 2027.
- [[Research/2026-10-20 - DRAM 000660 MU - Tape Out Strike One Micron Taoyuan One-Day Strike Taichung Swing - news]]: Micron Taoyuan one-day strike 22 Oct; Taichung mediation is the swing.
- [[Research/2026-10-20 - 000660 SNDK 285A - SK Hynix Drops 30pct Solidigm IPO Doubts FSS Dual Listing NPS Trim - news]]: FSS: Solidigm US listing breaches dual-listing rules; NPS trims SK Hynix to 7.32%.

### 2026-10-22
- [[Research/2026-10-21 - 000660 DRAM NVDA - Samsung Narrows SK Hynix HBM Lead as HBM4 Delays Cut Q3 Consensus - news]]: HBM share: SK hynix 58%→50%, Samsung 21%→33% (Q1→Q2); UBS Samsung ahead on 2027 bits; LS 2027 SKH HBM OPM ~60%.
- [[Research/2026-10-21 - 000660 DRAM - SK Hynix iHBM Mass Production Supply Chain Talks 30pct Thermal Resistance HBM5 - news]]: SK hynix iHBM mass-production supplier talks, HBM5 ~2029.
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]: Micron: 4F² edge 'a bit of a myth'; 3D DRAM after 1-zeta; supply tight ≥2 years.
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]]: Meta implied Q4 capex ~$49–59B [est.].

### 2026-10-23
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: Samsung reorganising 4nm foundry capacity onto HBM base dies gives the Samsung share-recapture story a capacity mechanism, not just a qualification headline (Industry-Semis #8 base die moves to logic foundry; #2 qualification gate) [1×]. Cross-thesis sweep: [[Theses/000660 - SK Hynix]] HBM4 share/LOW leg — evidence-touched (contradicts the lead-preservation assumption at the base-die layer); [[Theses/MU - Micron Technology]] — no read. AI-server demand read not sized (Super Micro ranges inconsistent in source). SKH Q3 call 28 Oct.
- [[Research/2026-10-22 - 000660 DRAM NVDA - Bernstein Says Samsung Overtook SK Hynix in 3Q26 HBM Revenue - news]]: Bernstein 3Q26 HBM revenue Samsung ~$8.7B vs SK hynix ~$7.6B (export regression); SKH value-per-weight flat since 3Q25.
- [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]]: Damnang: NVHBM base-die standardisation makes HBM premium contestable even in shortage.

### 2026-10-24
- [[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]: SK hynix halts Solidigm US IPO/pre-IPO round; ADR +~4% — listing was priced as a discount.
- [[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]]: Huang 'no glut through 2029' vs Goldman CXMT 500–600k wpm by 2028 — buyer-vouched duration financing a 2028–29 supply wave; customer dual-sourcing erodes the oligopoly assumption (Risks #1).
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: weak match — one-session memory rebound after SOX −6.7%.
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: Kospi/memory drawdown on oil/Fed, not a memory datapoint.
- [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]]: Marvell PFMA pools DDR5 behind HBM3e for the KV-cache tier — DRAM (not NAND) content if it wins [inference].

### 2026-10-25 (/sync)
- [[Research/2026-10-25 - NVDA 000660 MU ISRG DE - Damnang Physical AI Explained Eight Layers - deep-dive]]: edge memory content-per-device as a long-dated demand vector, unquantified — no change to 2026–27 HBM4 share read.

### 2026-10-25
- [[Research/2026-10-23 - NVDA NBIS 000660 DRAM SNDK 285A AMZN - Jassy Says AWS Sold Out 2026 Largely 2027 and a Chunk of 2028 Ahead of Q3 Print - news]]: Jassy: memory shortage lasts beyond 2027; AWS rationing HBM vs DRAM.

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: CASPA: >$60B/GW, ~15% unsecured neocloud yields, financing needs hyperscaler/lab offtake; substrates #2 and optics #3 bottlenecks; 2026 WFE ~$155B.
- [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]]: Counterpoint: PC shipments −21% Q3 / −27% Q4E, flat 2027, memory prices the cause — units down, prices up (rationed-shortage clearing, not demand collapse).
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]]: Google Cloud A5X Vera Rubin NVL72 GA in November; planned tiered KV-cache offload beyond HBM.
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]: Substrate lead times 48–56 wks, MLCC 35 wks; Nvidia ~₩2tn into SEMCO; MS $14.3B HP-substrate capex tally (SEMCO ~35%), capacity after 2H28 — SEMCO share row flagged as contradicted.
- [[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]]: Unverified Samsung-over-SKH HBM price ladder (up to 25%) — low signal.

### 2026-10-27
- [[Research/2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news]]: lowered Rubin HBM4 bin (reportedly 9.6 Gbps) sits below SK hynix's 10 Gbps design point → weakens the Samsung speed-premium leg; per-GPU capacity (288 GB) unchanged so bits are not cut on NVL72.
- [[Research/2026-10-25 - 000660 285A - SK Hynix Reportedly Weighs 16T Won Special Dividend From Kioxia Gains - news]]: SK Hynix ₩16T special-dividend report is governance/capital-allocation colour (SK Square pipeline), not an HBM-franchise input.
- [[Research/2026-10-26 - SPCX NVDA NBIS - Measured AI SpaceXSI Compute Ramp Highly Confident 13 GW YE2027 - deep-dive]]: weak match — HBM and advanced packaging named as gating inputs on SpaceXSI's 3.8M-GPU 2027 path (no volumes).

### 2026-10-28
- [[Research/2026-10-28 - 000660 285A DRAM SNDK - SK hynix 3Q26 Business Results Record 104.6T Won Revenue 80pct Margin LTAs Over Half of 2027-28 Capacity - earnings]]: SK hynix 3Q26: price-led beat, LTAs >50% of 2027–28 capacity, HBM-vs-conventional margin gap to narrow, 2027 capex up significantly → shortage-quadrant read with a first-party 2028 supply response to watch.
- [[Research/2026-10-28 - 000660 NVDA DRAM - Nvidia Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4 Samsung SK hynix 2Q27 Separate Qualification - news]]: Rubin Ultra 8-Hi (2Q27, separate qual) → 2027 HBM share set by yield and delivery at 8-Hi, not stack height; serves more GPUs per bit under a sold-out market rather than freeing wafers.
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]]: Meta 2027 HBM pull now partly equity-funded; Nvidia/AMD dual-sourcing ~neutral for HBM bits.
- [[Research/2026-10-27 - ASMI AMAT LRCX KLAC 000660 - ASM Reports Third Quarter 2026 Record 1p16B Revenue 2027 Above 5p7B First 1p4nm Sales - earnings]]: ASM: strong HBM-related DRAM tool demand into 2027 = more HBM-capable capacity (supply side).

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: Vik: HBM stacks back at 12-Hi and Nvidia slowing pin speeds push hybrid-bonding timing out (AMAT still buys Besi to ~20%); CXMT declines discounted DRAM to Apple (pricing discipline); Rambus record Q3 $218.3M.
- [[Research/2026-10-27 - AMD NVDA 000660 MU META - Damnang Can AMD Beat NVIDIA Part 2 Rubin HBM4 Downgrade - deep-dive]]: Rubin ~9.4 Gbps HBM4 floor opens the in-between ~9.4–10.7 Gbps bins to Nvidia → AMD's 2027 HBM4 tighter, SK's speed gate removed, Samsung's headroom premium eroded; AMD may mix 8-Hi/12-Hi (extra Samsung 8-Hi samples) [1×: Damnang].
- [[Research/2026-10-29 - 000660 DRAM - CXMT Ships HBM3E Samples Eyes Limited Production Within 2 Months Despite 20-30pct Yields - news]]: CXMT rows corrected: HBM3E (not HBM3) samples, limited production within ~2 months at 20–30% (not ~50%) yield, HBM3-class performance, costlier than imports → strengthens Heuristic #7 (China pool separates earlier; TAM subtraction, not price competition).
- [[Research/2026-10-29 - KLAC AMAT LRCX 000660 - KLA Fiscal 2027 First Quarter Results 4p14B Dec Guide 4p7B 2027 WFE Over 200B - earnings]]: KLA: some DRAM products need logic-class process-control intensity; memory ~60% of KLA's 2027 = DRAM greenfield datapoint.
- [[Research/2026-10-29 - 6857 AEHR 000660 - Advantest Q2 FY2026 Record Quarter FY Guide Raised OP 967B Margin 51p9pct - earnings]]: Advantest: memory chips its main component-cost headwind; memory-tester market held at midpoint ($2.5–3.0B).
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]]: Microsoft builds higher memory/storage costs into H2 capex; devices −22% on memory-driven PC price increases.
- [[Research/2026-10-29 - TER 6857 AEHR 000660 - Teradyne Q3 2026 Revenue 1p306B Up 70pct Record Memory Test Q4 Guide 1p25-1p35B - earnings]]: Teradyne record Memory test quarter (no $ figure, no HBM qual disclosed).

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: CXMT HBM3E 20–30% yield, China-only (Samsung 12-Hi qualification precedent suggests faster learning than the headline); 4F² (CXMT) vs EUV-extended 6F² (SK hynix) scaling split = parallel market; SK hynix $75B return vs Bloomberg $45B unreconciled.

### 2026-11-01
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]: Investor Heuristic #11 + Key Question (consumer absorber vs transmission) — 'sold out' = LTAs with market-linked bands + negotiation; Samsung KRW 84.4T capex = discipline-break variable.
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]: Intel PC units −12%/−10% = first large-scale DRAM/NAND elasticity datapoint; feeds the new Key Question.
- [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]: NAND-only; transmission to DRAM is sentiment (second derivative); LTA-transparency comparison favours SK hynix.
- [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]]: HBM demand breadth beyond Nvidia from 2027 (directional, no supplier data).
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]: contracted memory revenue still gets no durability premium (−13.5% on a beat) — sentiment risk for the DRAM ETF sleeve independent of fundamentals.

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: Samsung Q3 ₩195.3T rev / ₩107.4T OP with device-division loss (memory taxing its own customers' margins; #7 unit-vs-price divergence alongside Intel PC −12%); "shortage worsening" supports HBM pricing; no HBM4 allocation figure; Hanmi decade-alliance plaque with SK Hynix.
- [[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]]: Competitive Dynamics bullet — CXMT 4F² ES milestone filed; three-way 4F² map (CXMT first / Samsung-SK hynix incumbents / Micron out). Cross-thesis: 000660 Insight #4 timing challenged at the margin (source thesis, flagged); MU skip-4F² roadmap contested, not contradicted (raises the stakes ~2028); 'Oct 15' drop figures not propagated.
- [[Research/2026-11-01 - 000660 DRAM NVDA - South Korea October Exports Hit Record on AI Chip Export Surge - news]]: national export data confirms the price leg (Industry #7: dollars mix price and volume; Chuseok base [est.]); 54%/70% HBM4 share claims unattributed, not adopted; Samsung 'no 2027 HBM left' consistent with the 75–80% LTA record.

### 2026-11-04
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]]: DRAM tightness splits by capacity — headline lead time eased to 19 weeks while 32/64GB server RDIMMs stay Very Tight; Korean suppliers have converted the shortage into contracted volume (Samsung 70–80% / SK hynix 50% under LTA), so the sector's live variable shifts from supply loosening to buyer cash flow (Alphabet −$9.1B FCF, Meta first burn vs Microsoft $18.6B). Peer sweep: 000660 validates (LTA/pricing legs); SNDK/285A not tested (NAND radar value not captured).

### 2026-11-06
- [[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]] / [[Research/2026-11-06 - 000660 - Samsung Giheung Kairos 2nm 4nm HBM Base Die Fab - news]]: US holds SKH Dalian licences (Solidigm NY stall link); Samsung Giheung Kairos 2nm/4nm + HBM base-die — China-tool and peer base-die capacity context.

### 2026-11-07
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: Micron Fab 11E construction pause (2028 conventional DRAM; Taiwan ~60% Micron conventional) + Kairos restatement (Samsung HBM base-die foundry) — commodity-sleeve tightness / base-die competitive axis; no HBM allocation print.
- [[Research/2026-11-07 - 000660 NVDA - TSMC Drafts 3D DRAM Plans at Nvidia Request - news]]: TSMC drafting 3D DRAM at Nvidia request — long-dated oligopoly-structure threat; plans only.
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]]: Micron Taoyuan Fab11E construction pause (fuller DCD/Bloomberg note) — construction not production; 2028 incremental-bit slip if prolonged.
- [[Research/2026-11-07 - 000660 - Taiwan Short Curbs 15BN Fund Korea Margin Waiver AI Rout - news]]: Taiwan short curbs + $15B fund / Korea margin waiver — policy floor vs foreign selling; not HBM demand fix.

### 2026-11-08
- [[Research/2026-11-08 - 000660 NVDA - TSMC Denies Exploring 3D DRAM at Nvidia Request - news]]: TSMC denies 3D DRAM-at-Nvidia-request; multi-year viability even for memory incumbents; near-term fourth-source overhang cut; leak not retracted.

### 2026-11-09
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]: Buyer-side HBM price lever: a common TSMC 3nm base die converts three suppliers into price-takers; the 52% holder bears most give-back — contradicts 000660 Bull #2 (flagged), mildly supports MU.
- [[Research/2026-11-07 - 000660 - SK Hynix 75B Payout Plan Roughly Equals Its Net Cash - news]]: SK hynix capital return ≈ net cash at a 25.8% lower price — return yield up while the market sells cycle duration.

### 2026-11-11
- [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]]: Lithography, not money, now gates 2027–28 Big Three leading-edge bits (ASML short both years; KRW 10–20T each [1×]) — a 2027 price roll must come from demand or CXMT's non-EUV ramp.
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]]: First vendor-productised DRAM-thrift lever (AMD MEXT): buyers can engineer around ~$10+/GB DDR5 — a price-elasticity ceiling for commodity server DRAM; HBM untouched.

### 2026-11-12
- [[Research/2026-11-12 - MU 000660 DRAM LRCX AMAT KLAC ASML - Damnang When Will Next Generation DRAM Make Economic Sense - deep-dive]]: Evaluation-discipline framework for 4F²/3D/CXMT headlines (good bits, starting cell, yield ladder); one genuine pushback: boom-driven node delay narrows the CXMT gap in commodity DRAM. Cross-thesis: 000660 Insight #4 timing partially challenged; MU 4F² skip supported.
- [[Research/2026-11-12 - 000660 NVDA - SK hynix Tops 70pct HBM4 Yield Race With Samsung and Micron - news]]: HBM4 vendor yields not rankable across stages/dates (definition risk); reported figures show SKH/Samsung parity at best, consistent with the dual-source path. Basis-labelled vs vault Aug ~80% SKH figure; not overwritten.
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]: Demand-quality challenge to the shortage-through-2030 premise — buyer base effectively two labs plus intermediaries; supply side (capacity +2%) still tight. Cross-thesis: 000660 Bear Case #6 challenged; MU shortage-duration assumption contradicted (Tier B Log on MU); SNDK/285A/6857 flagged.

### 2026-11-13
- [[Research/2026-11-13 - 000660 DRAM NVDA - Samsung Chairman Vows Mass Production of HBM4E at Onyang Plant - news]]: Heuristic #12 added (back-end start date as the HBM supply clock); 46T kept single-source, 56T unreconciled; Samsung vs Bernstein Q3 share conflict flagged, not merged.
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]]: Demand backdrop confirmed at country level into November; no company/product split.

### 2026-11-14
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]]: P Equity restates SemiAnalysis's ~19% Nvidia HBM4 discount [est.] as relational (Huang) and flags the SK Group priority-GPU-allocation quid pro quo; renewal pricing pressure points up for SK hynix if the discount unwinds — no new data.

### 2026-11-15
- [[Research/2026-11-13 - 000660 NVDA DRAM - Nvidia CEO Exit Could Give South Korean Chipmakers Greater Leverage in HBM Supply Deals - news]], [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]]: Huang exit reframed as supplier leverage via buyer-mix diversification (new Investor Heuristic #13); conditional on signed non-Nvidia orders; packaging-capacity path noted as the falsifier; no peer thesis contradicted.

### 2026-11-16
- [[Research/2026-11-15 - 000660 6857 - SK Hynix Accelerates HBM4 Capacity Expansion PT6 Back-End Tool Orders H1 2027 - news]], [[Research/2026-11-15 - 000660 DRAM MU - Judge Denies Motion to Dismiss DRAM Price-Fixing Lawsuit Against Micron Samsung SK hynix - news]]: Investor heuristic #14 added (supply discipline under §1 scrutiny; SK hynix P&T6 back-end pull-in). Cross-thesis: MU named defendant (headwind, logged), 6857 supportive order read-through (logged); NAND out of scope.

### 2026-11-17
- [[Research/2026-11-16 - NVDA 000660 TSM NBIS CRWV INTC - Semi Doped Daily Update November 16 - news]], [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: HBM4 supply, not demand, reads as the binding constraint (Rubin-slip rumour, P&T6 orders) while the tape sells Korean memory on Nvidia contagion; ASIC buyers widen the HBM customer base. Cross-thesis: 000660 validated (buyer-mix leverage); no peer contradiction.
- [[Research/2026-11-15 - 000660 - Stress Test]]: Queued 15 Nov stress test linked; its buyer-mix LOW-leg recommendation matches today's wider-HBM-buyer read.
- [[Research/2026-11-16 - 000660 DRAM SNDK 285A LRCX AMAT KLAC - Counterpoint Q3 DRAM Revenue Nears 200B Pricing Super-Cycle Not Volume Cycle - news]], [[Research/2026-11-16 - NVDA 000660 NBIS - Nvidia 530B Financial Guarantees Supply Commitments Quarter Trillion - news]]: Cycle is price, not volume (bits +4%), so the risk is an ASP reversal, not a demand cliff (Industry #18); marginal demand shifts from HBM to conventional DRAM, widening the base beyond Nvidia allocation. Cross-thesis: 000660 mixed (demand base validated, HBM mix contradicted by the Samsung-lead call, analyst forecast only).

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: Record Korean capex with cash still piling up is the supply-discipline break variable moving the wrong way (Industry - Semiconductors #3); Altman frames it as supply planned against the same few buyers. Sweep: 000660 supply-discipline premise contradicted (direct target, Bear Case bullet).

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: Buyer-side confirmation (Nvidia $390B commitments, mainly multiyear memory) plus TrendForce HBM avg +122% 2027 and no DRAM decline in 2027; 2028 named as the supply-add year (P5, Yongin, CXMT). Sweep: 000660 duration validated; MU HIGH leg 3 (≥+13% QoQ prints) harder as increases slow to 0–5% by late 2027.
- [[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]], [[Research/2026-11-19 - 000660 LRCX AMAT KLAC - Samsung SK Hynix 9M Capex 88T Won Cash 329T Won Net Cash 99T - news]], [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]: TrendForce three-way split (HBM accelerating, DRAM decelerating, NAND turning Q2 2027) and 2028 oversupply risk; ₩329T Korean cash; SemiAnalysis lower HBM price path — Investor Heuristic #15 added.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: Micron's contracted 2027–28 (75% sold, $32B take-or-pay, pricing bands) makes three suppliers on the same structure; Investor Heuristics bullet. Sweep: 000660 duration validated (uncapped paper = relative edge); MU duration validated but banded pricing is adverse for its cap-removal HIGH leg; 3D DRAM penetration 2028–29 and DDR6 preview are 2028+ items.
- [[Research/2026-11-20 - 000660 MU NVDA DRAM - TrendForce HBM4 Prices to Jump Up to 2.7-Fold in 2027 HBM4E Above 5 Dollars per Gb - news]], [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]], [[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]], [[Research/2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news]], [[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]], [[Research/2026-11-20 - TSM NVDA 000660 2454 AMAT LRCX KLAC - TSMC Tightens China AI Chip Curbs as New US Rules Close Manufacturing Loophole - news]]: TrendForce 2027 HBM4 $3–5.5/Gb and HBM4E >$5/Gb; the 2028 supply wave now quantified from two sides (TrendForce sites; MS big-four adds ~450k/445k wpm); Micron's 75% sold is volume, not price; CXMT assembling HBM tooling via Singapore; Sandisk's NAND-for-DRAM substitution claim. Sweep: 000660 Bear Case + Risks bullets; MU Outstanding Question on price terms; NVDA BOM (Risks); semicap and memory legs partly opposed on DRAM capex; SNDK/285A not affected by the Micron story.

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]], [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]]: Samsung hands memory to its HBM developer (HBM catch-up priority, no share data); Micron's ~$7B Singapore HBM packaging plant outputs early 2027; Besi bonder chatter at SK hynix (unconfirmed); HBM carve-out keeps affected Chinese designers off HBM-integrated products at TSMC. Sweep: Samsung reshuffle is a mild competitive negative for 000660/MU HBM share, no numbers.
- [[Research/2026-11-21 - 000660 BESI AMAT - SK hynix Plans to Order Hybrid Bonders for Next HBM From Besi - news]], [[Research/2026-11-21 - 000660 DRAM - Google Direct HBM Buying Bypasses Broadcom Markup - news]], [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]], [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]]: hybrid bonding for 16-Hi+ goes to Besi at the leader (Korean bonders second-tier); Google's direct HBM buying moves margin away from the ASIC intermediary, not from memory (Value Layer Monopoly: intermediary layer removed); price caps and SemiAnalysis's 2028 cut are the real buyer-leverage signals; Apple commits rather than cuts; DRAM/NAND divergence widens. Sweep: 000660 Risks (single vendor; price caps) + Bull (Apple; design-in); MU context only; AVGO cross-thesis signal (turnkey HBM markup).

### 2026-11-22
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]], [[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]], [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]: Competitive Dynamics bullet: Samsung LTA contract-ization through 2029 (duration up, 2029–31 price tail contestable), TPU 8i cut trims 2027 TPU HBM bits, SK hynix control not contestable. Cross-thesis sweep: MU validates (allocation duration); no peer contradiction.

### 2026-11-23
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]]: Related Research only; Micron CTO DeBoer names memory-on-logic the highest priority (roadmap signal). Vik's 'bottleneck hunting is over' runs against the HBM/DRAM 2027 sell-out evidence — recorded as dissent, not adopted. Sweep: no peer contradiction.

### 2026-11-24
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]: Related Research only; validates 000660 duration (direct target); downstream spec trimming noted as elasticity watch in the thesis.

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: Cycle Dynamics — 2028 shortage vs roll-over framing. Cross-thesis: contradicts (mild) the L1 duration assumption in 000660 / MU (Tier B logged on targets).
- [[Research/2026-11-25 - 000660 DRAM SNDK 285A NBIS MU - AI Server Buyers Face Surprise Price Hikes After Signing Contracts - news]], [[Research/2026-11-25 - 000660 AMAT LRCX KLAC MU - Micron Accelerates HBM Expansion in Singapore and Taiwan - news]], [[Research/2026-11-25 - 000660 DRAM MU - Apple Nears 4-5 Year DRAM Deal With Samsung a Break From Short Contracts - news]]: Competitive dynamics — contract-ization reaches Apple, but on volume rather than protected price (Samsung terms market-linked); system-level buyers absorb signed-order repricing, so elasticity will show first on OEM/self-builder balance sheets; Micron is building to compete in the 2027–28 midrange HBM4 tier. Cross-thesis: contradicts (mild) 000660's incumbent-share durability via Micron capacity (logged on thesis Bear Case); contradicts by analogy SNDK's 'partly contracted' margin assumption (Tier B logged on SNDK); read-across headwind to NBIS capex-per-MW (logged on NBIS Risks). Mental-model hypotheses: [G-3] late-cycle pricing behaviour vs 2028 supply; [G-13] mispriced variable may be OEM/self-builder capex overruns, not DRAM ASPs; Industry Semiconductors #10 consumer datapoint (Apple moves from price-setter to multiyear volume-taker).

### 2026-11-26
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]: Investor Heuristics (consumer-edge demand destruction; TrendForce 2027 flattening). Cross-thesis: 000660 commodity leg contradicted (mild; HBM intact) and MU HIGH pricing leg contradicted — both are direct targets with own Log entries; no other active DRAM thesis.
- [[Research/2026-11-26 - 000660 - SK hynix Reaffirms 100T Won 2026 Shareholder Return in Value-up Filing Credit Upgrades - news]], [[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]]: SK hynix moved to single-A at all three agencies on ₩98.7T net cash while the equity is ~26% off the October print — the credit market is pricing memory cash flows as less cyclical than equity (held as a hypothesis: ratings price solvency, not margin durability); ₩100T payout restated, not new. Memory makers prioritising server over graphics DRAM supports the server leg; the PC-side CY-6 signal (weaker PCs after price rises, NA channel inventory, Q1 2027 memory buys re-evaluated; single-sourced) is the first consumer-edge elasticity read in this cluster. Cross-thesis: MU HIGH leg 3 OEM-days conjunct leaned against (mild, logged on MU); no HBM leg contradicted.

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: Related Research. Cross-thesis: MU US-supplier position validated (mild) by US leverage on Korean memory capex; 000660 policy overhang logged directly; 3D DRAM ~2031 sits outside all trigger windows.

### 2026-11-28
- [[Research/2026-11-27 - NVDA ALAB AMZN 000660 MRVL - SemiAnalysis AWS Challenger Trainium3 Inference and Microarchitecture Deep Dive - deep-dive]]: Related Research. Cross-thesis: 000660 and MU HBM content-per-socket contradicted (mild) — Short King, best inference margin on 144GB, next-gen on 8-Hi; peer Log appended to MU.
- [[Research/2026-11-27 - 2344 MU PANW CRWD IOT - Semi Doped Why NOR Flash Memory Is the Attackers Holy Grail - video-transcript]]: Related Research only — Winbond's specialty secure-NOR identity is a coverage gap (sector lists it only as a DDR4 adder).
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Related Research. TrendForce demand-led turn (1Q28 base / 4Q27 bear); Google/MediaTek custom HBM5 base die; Samsung Logic Development Team. Cross-thesis: 000660 Q9/Q10/Q11 sharpened, MU scarcity window capped; SNDK/285A low signal.
- [[Research/2026-11-26 - 000660 SNDK 285A DRAM - Samsungs Memory Chip Production Capacity Through 2029 Is Already Booked - news]]: Related Research. Samsung 2027–29 capacity mostly booked with LTA floors (single source) — supports contract-regime read; ceilings cap reset upside.
- [[Research/2026-11-26 - 000660 - Huawei May Unveil Custom HBM Architecture with 2x HBM4 Interface Width and Hybrid Bonding - news]]: Related Research. Huawei W2W hybrid-bonded 4096-bit HBM — China architectural workaround (2028+); 000660/MU moat watch, BESI/AMAT hybrid-bonding validated.
- [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]]: Related Research only — YMTC Xtacking licence (NAND-side).
- [[Research/2026-11-27 - 000660 - SK Hynix Doubles Share Buyback Pace After 63pct Plunge - news]]: Related Research only — SK hynix buyback pace doubled; envelope unchanged.
- [[Research/2026-11-27 - NVDA SPCX CRWV - NVIDIA Rack Shipment Forecasts Raised as Nomura Lifts 2027 NVL72 Target to 75000 - news]]: Related Research only — Nomura 2027 rack lift supports HBM volume.
- [[Research/2026-11-27 - 285A SNDK - Kioxias 3rd-gen XL-Flash Hits Optane-class 3us Read Latency with 70pct Higher Density - news]]: Related Research only — XL-Flash Gen 3 SCM tier.
- [[Research/2026-11-26 - SPCX - SpaceX Funds Half of 18B Share Grant Under 5-Year Lockup - news]]: Related Research only — SpaceX grant; no memory delta.

### 2026-11-29
- [[Research/2026-11-28 - 000660 MU NVDA - Damnang Is the Memory Industry Done - deep-dive]]: Related Research. Damnang "plateau with a floor": take-or-pay LTAs on 50–70% of volume and annual HBM pricing [1×: damnang] challenge a 2023-style 2028 capitulation; falsifier = March 2027 RPO disclosures; Samsung HBM4 to Nvidia and Google "can choose better conditions" supports the 000660 share-erosion read. Single-source field claims.
- [[Research/2026-11-29 - 000660 DRAM MU - Micron Japan Head Says Customers Get About Half Their DRAM 2027-28 Tighter Hiroshima 2H28 - news]]: Related Research + Log. Micron Japan: ~50% fill, 2027–28 tighter, Hiroshima tools 2H28 vs TrendForce 2H27-flat / 2028-down; fill rate on inflated requests (vendor view).
- [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]]: Related Research + Log. Google TPU v10t HBM5 up to 512GB (~2.7× Ironwood) on a MediaTek-designed, Google-owned base die — content up, stacked-DRAM suppliers more interchangeable (extends heuristic #6 NVHBM to the TPU channel).

### 2026-11-30
- [[Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news]]: Related Research + Log. USTR levers (35% credit, Intel Ohio DRAM, Dalian tools) — Korean capex-mix risk; MU relative winner.
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]]: Related Research + Log. Goldman 2028 DRAM −19% / NAND −21% vs Micron Japan / Samsung 2H28-tight supply — quantified disagreement on 2028.
- [[Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news]]: Related Research + Log. Samsung refused Tesla-funded capex (pricing power); Tesla AI4.5 32→24GB (small demand destruction).
- [[Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news]]: Related Research + Log. floor-without-cap LTSA claim [1×: fund]; DRAM front-end shipments +58% YTD.

### 2026-12-03
- Refreshed: body re-dated to Dec 2026 (Samsung 38% DRAM / 33% HBM share vs April's ~70/30 Rubin framing, HBM4 2027 re-strike $3-5.5/Gb, CoWoS 2027 ~228K wpm, capex ₩84.4T/high-₩40T, USTR onshoring push) — sector view unchanged: share erosion confirmed but contracts, not share, now set price; 2028 supply wave is the test.

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: Related Research + Log. SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Related Research + Log. DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Related Research + Log. Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Related Research + Log. Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: Related Research + Log. GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Related Research + Log. three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-07 - NBIS 000660 NVDA MOD TSM MU - Semi Doped Daily Update December 7 - news]]: Related Research + Log. Nvidia late 10-Q, material weaknesses + 'tone at the top', new deadline 9 Dec; BI cuts 2027-30 neocloud spend $1.27T→$754.8B (−40%) on financing/permitting; B300/GB300 contract ~−10%; Samsung 4Q DRAM ~+20%; CXMT HBM3E ~40% yield `[chatter: MS]`; Samsung–Modexus ~$15B talks
- [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]]: Related Research + Log. DRAM design tech sits in the same draft Chinese export entry; product exports untouched — geopolitical overlay, no HBM read-through yet.
- [[Research/2026-12-08 - 000660 285A NVDA - SK Hynix Drops NY Fab Plans - news]]: Related Research + Log. FT puts Nvidia at ~1/5 of SK hynix revenue — supplier concentration on one buyer now quantified; governance, not demand.
- [[Research/2026-12-08 - 285A 000660 - Kioxia Shares Surge on Buyback US Listing Plans - news]]: Related Research + Log. Low signal for DRAM fundamentals; SK hynix's Kioxia stake % drifts with buyback and ADS reissue.
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]]: Related Research + Log. AI-server/GPU growth trimmed to ~30% but CSP capex +55% and ASIC +85% still consume HBM — slower growth rate, not a demand break.

### 2026-12-09
- Sector review: Separated conventional and HBM-inclusive prices, supplier revenue share and customer allocation.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: Bernstein's demand-side peak call (Chinese cloud orders under export controls) and the 2030 Gwangju supply response added. Cross-thesis: MU contradicted (downgrade, forecast only — CLOSE untouched); 000660 price leg validated, equity-timing leg challenged.
- [[Research/2026-12-08 - NVDA AMD VRT 000660 NBIS SPCX - Semi Doped Why Akash Systems Uses Diamonds to Cool GPUs - video-transcript]]: thermal gating of GPU–HBM transfers — low-weight support for the thermal-envelope framing; no vendor named.
- [[Research/2026-12-09 - 000660 - CXMT Begins HBM3E Mass Production at 40pct Initial Yield Morgan Stanley - news]]: CXMT HBM3E ~40% initial yield (MS) — Acquisitions and New Entrants paragraph added (Tier A, snapshot); 000660 Insight #4 yield anchor flagged; MU read is substitution in a market it cannot serve (validates).
- [[Research/2026-12-09 - 000660 TSM - SK Hynix Taps TSMC and Japanese Suppliers in Race for Custom HBM - news]]: SK hynix reorganises toward custom HBM (TSMC base die, Japan materials partners) with HBM revenue share 50% vs 64% — supports the 'each generation resets leadership' framing.
- [[Research/2026-12-08 - NBIS 000660 MRVL NVDA - BIS Interim Final Rule Restricts Remote Access To Advanced SI Chips - news]]: chip-manufacturer clause narrows grey-channel HBM pull-through for China/SEA designers; core volumes unaffected.

### 2026-12-11
- [[Research/2026-12-09 - 000660 - RBC Says SK Hynix Chinese NAND Weakness Contained to Consumer and Spot - news]]: RBC: SK hynix sees China NAND weakness confined to consumer/spot; ₩100T return well covered — low signal.
- [[Research/2026-12-10 - 000660 - Bank of Korea Says Samsung and SK Hynix on Track for Record 363 Trillion Won Unspent Cash - news]]: BOK: record ₩363T unspent cash at Samsung + SK hynix, low payouts called structural; Nov NAND contract ~−8% and TrendForce flat to −5% early 2027 — the late-January 2027 capex plans decide cash-to-shareholders vs capacity.

### 2026-12-12
- [[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]]: Amazon negotiating Trainium4 HBM4/4E (2H27, 2x capacity) with SK hynix and Samsung, Micron not named, nothing signed: custom-silicon HBM pull into the 2027–28 window, with dual-source buyer leverage on price. Cross-thesis: contradicts any MU default-third-source assumption (2028 design-in risk).
### 2026-12-15
- [[Research/2026-12-14 - 000660 - SK Hynix Roughly 15 Billion Buyback to End Early Testing Market Buying - news]]: SK hynix's ₩20T buyback ends after absorbing ~24% of volume without stopping the drawdown — Korea memory equities lose a price-insensitive bid; flow, not fundamentals.
- [[Research/2026-12-14 - 000660 MU NVDA - SK Hynix HBM Crown Looks Less Secure as Samsung Closes the Gap - news]]: Counterpoint Q3 HBM share 44/35/21 — Competitive Dynamics share paragraph updated (Tier A, snapshot). Cross-thesis: 000660 moat assumption contradicted (already reflected in its 13 Dec refresh); MU three-way-split read validated.
- [[Research/2026-12-14 - 000660 - Alibaba Tencent ByteDance Pursuing SK Hynix Memory Deals Into 2035 per KeyBanc - news]]: Chinese hyperscalers reportedly seek server-DRAM LTAs to 2035 — contract tenor as cycle insurance, value depends on undisclosed price floors; China volume is an export-policy variable.
- [[Research/2026-12-14 - 000660 SNDK 285A MU - JPMorgan Memory Prices to Peak in First Half of 2027 NAND to Plunge 23pct in 2028 - news]]: JPMorgan: price peak 1H27, 2028 DRAM −10% / HBM ASP +15%, LTAs >50% of DRAM bits — a dated, shallow-downturn forecast against the market's ≥50% bust; observed contract prices remain the test.

### 2026-12-21
- [[Research/2026-12-21 - 000660 SK Hynix - HBM Triples in 2027 as Sold-Out Micron Leaves Overflow - News]]: Micron sold out of HBM for 2027 while its CEO sees the HBM TAM tripling toward ~$200B; overflow priced above Micron's contracts favours SK hynix (44% Q3 share, Yongin Feb 2027). Cross-thesis: supports 000660 tightness read; MU upside capped by finalized 2027 volumes; Samsung +12 pts share in a year is the offset.
- [[Research/2026-12-21 - 000660 SK Hynix - Second Buyback Closes as Analysts Split on 2027 Earnings - News]]: SK hynix's second buyback closed (₩20.01T, half for cancellation) as 2027 estimates split (Citi −5.6%, JPM target cuts vs Mirae/bull upgrades); spot DRAM/NAND down, contracts barely moved — the pass-through is the swing variable.
- [[Research/2026-12-21 - 000660 SK Hynix - Huawei Targets Over 2 Million AI Chips in 2027 but Memory Shortage Threatens Goal - News]]: China HBM shortage binds Huawei's >2M AI-chip 2027 target (CXMT HBM3E ~40% yield; domestic supply ~800k accelerators) — scarcity support, offset by substitution to older HBM or LPDDR5 and export-control channel risk.
### 2026-12-22
- [[Research/2026-12-22 - 000660 MU - Samsung to Overtake SK Hynix with 40 Percent HBM Shipment Share - news]]: Counterpoint forecasts Samsung leading 2027 HBM shipment share at 40% vs SK hynix 37% (2026E 46%/31%); revenue-share gap narrowed to 9 pts in Q3 2026; HBM/DRAM tightness expected to persist into 2027 — leadership rotation within a short market.
- [[Research/2026-12-22 - 000660 MU BESI LRCX AMAT - US Targets China DRAM TSV and Hybrid Bonding Tools - news]]: Senate-passed S.6088/MATCH Act targets China TSV, TC-bonding and hybrid-bonding tools plus servicing; existing foreign-owned China fabs may be exempt — Chinese HBM substitution stays equipment-constrained.

### 2026-12-24
- [[Research/2026-12-17 - 000660 NVDA NBIS ANT MRVL AVGO - P Equity Industry Chatter AI and Tech - news]]: Related Research + Log. Unverified second-hand chatter: sources agree 2027 DRAM stays tight but differ on 2028 timing (UBS via P Equity: DRAM ASPs flat C1Q28E, negative Q/Q C2Q28E; Goldman tour: tightening further in 2027); Edgewater's unnamed US CSP purchase halt is behavioural colour. Omdia 2028–29 decline already recorded. Sector analysis unchanged.
- [[Research/2026-12-24 - 000660 MU - Samsung and SK Hynix Extend Memory Supply Deals to Seven Years - news]] + [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]] + [[Research/2026-12-24 - 000660 - SK Hynix Sinks 6 Percent on 331-0 China Chip Bill - news]] + [[Research/2026-12-24 - 000660 MU LRCX AMAT - China Warns of Countermeasures to S.6088 and NDRC Checks CXMT YMTC DUV Inventory - news]]: Updated §Investor Heuristics on the 7-year LTA vs TrendForce 2027 improving-DRAM-supply / −38% RDIMM spot tension and two-way S.6088/MOFCOM policy risk. Cross-thesis sweep: appended Tier B signal on [[Theses/MU - Micron Technology]] (TrendForce 2027 DRAM softening challenges sold-out pricing read).

### 2026-12-25
- [[Research/2026-12-25 - 000660 MRVL NVDA AMAT - Trump Says He Will Sign the Chip Export Controls Bill - news]]: signing of the export bill is now stated intent.
- [[Research/2026-12-25 - 000660 - SK Hynix Board Approves 10 Billion AI and Chip Fund for 2027 - news]]: SK hynix recycles part of its cash into outside AI/chip funds.
- [[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]]: §Investor Heuristics updated — DDR5 chip spot −16% in December while NAND wafers steady.
- [[Research/2026-12-25 - 000660 - US and China Extend Trade Truce to July 2027 - news]]: truce extended without settling S.6088.
- [[Research/2026-12-25 - 000660 NBIS NVDA - Man Group Sees Hyperscaler Capex Expectations Peaking in 2027 - deep-dive]]: hyperscaler capex expectations seen peaking.

### 2026-12-27
- [[Research/2026-12-27 - 000660 MU NVDA - Samsung Plans 20 Trillion Won HBM4E Build of up to 160,000 Wafers - news]]: §Investor Heuristics updated: HBM revenue-share crossover and P3 conversion.
- [[Research/2026-12-27 - 000660 - SK Hynix China Fab Tool Licences Expire 31 December with Renewal Clouded - news]]: non-renewal is a graded outcome: batch approvals remain possible.
- [[Research/2026-12-27 - 000660 FORM - SK Hynix Qualifies Korean HBM Probe Card Makers as FormFactor Lead Times Pass a Year - deep-dive]]: probe cards are a test-side gate on HBM shipments.

### 2026-12-28
- [[Research/2026-12-28 - 000660 - SK hynix HBM4E 8-Hi mass production starts early - news]]: SK hynix starts early 8-Hi HBM4E mass production for qualification; mix shifting toward 8-Hi over 12-Hi on customer demand.
- [[Research/2026-12-28 - 000660 - SK hynix ADRs Trade 44 Above Seoul Shares Despite Nasdaq Listing - news]]: SK hynix Nasdaq ADR trades at 44.3% premium to Seoul shares due to exhausted 177.9M conversion cap; valuation segmentation persists.
- [[Research/2026-12-28 - 000660 MRVL - Omdia Nvidia Share of HBM Demand to Fall to 43 in 2027 Samsung vs SK hynix HBM4E - news]]: Omdia projects Nvidia HBM demand share falling to 43% in 2027; three houses see Samsung overtaking SK hynix while 2027 HBM contract prices rise 50–90% under LTAs.
- [[Research/2026-12-28 - 000660 - Trump Reportedly Rules Out a Veto on the China Chip Bill SK Hynix China Fabs Just Lost Their Way Out - news]]: No-veto signal on S.6088 leaves SK hynix Wuxi DRAM facing a maintenance-only licensing ceiling (frozen at current technology even if exempted).

### 2026-12-29
- [[Research/2026-12-29 - 000660 - SK Hynix and Samsung Stocks Slide in Asias First Trade on Trumps Chip-Bill Flip - news]]: Trump will let the China chip bill become law on 1 January 2027 without signing; first Korean session also reflected retail tax selling.
- [[Research/2026-12-29 - 000660 - CXMT Removed from Pentagon Chinese Military Companies List - news]]: Pentagon removed CXMT from its Chinese military companies list, modestly widening Western access to CXMT conventional DRAM.
- [[Research/2026-12-29 - 000660 - Nvidia HBM to Take More EUV Capacity Than Logic by Q2 2027 - news]]: Epoch AI estimates Nvidia HBM will use more EUV capacity than Nvidia logic by Q2 2027 [1×: tomshardware.com] [est.].
- [[Research/2026-12-29 - 000660 - Samsung Reportedly Targets 580 Trillion Won Operating Profit in 2027 - news]]: Samsung reportedly targets about ₩580 trillion of 2027 operating profit [1×: etnews.com] (unconfirmed), while some conventional DRAM spot prices weaken.
- [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]: memory estimated at one-third of AI data center costs [1×: finance.biggo.com]; inference builders are moving cold KV cache to NAND.

### 2026-12-30
- [[Research/2026-12-30 - 000660 - TrendForce Q1 2027 DRAM Contract Prices Rise as NAND Turns to Oversupply - news]]: TrendForce expects Q1 2027 DRAM contract prices to rise and NAND contract prices to fall. Updated §Investor Heuristics, §Cycle Dynamics & Game Theory.
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]]: IDC forecasts record 2027 semiconductor revenue driven mainly by memory. Updated §Investor Heuristics, §Cycle Dynamics & Game Theory.
