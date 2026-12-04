---
date: 2026-11-12
tags: [research, memory, semicap, dram, MU, '000660', LRCX, AMAT, KLAC, ASMI, BESI, CBRS, NVDA, ASML, CXMT, Samsung]
sector: 'DRAM & HBM Memory'
ticker: MU
source: 'https://www.damnang.com/p/when-will-next-generation-dram-make'
source_type: deep-dive
publication: 'Damnang (paid subscriber)'
propagated_to: [MU, '000660', LRCX, AMAT, KLA, ASMI, BESI, CBRS, NVDA]
---

# When Will Next Generation DRAM Make Economic Sense? (Damnang)

*Damnang expert interview, published 2026-11-11. The call took place on 25 October 2026 (US Pacific time) and ran about 92 minutes. The guest is an engineer at an unnamed global semiconductor equipment company, with a background in memory device development and process integration. His current job is translating DRAM roadmaps roughly five years out into equipment requirements. Damnang reorganised the call into 40 Q&As and says AI helped summarise and organise it. The expert's views are personal and not his employer's. In this note, **Expert** marks the engineer's claims, **Damnang** marks the editor's framing or added perspective, and **[VB read]** marks this vault's own inference.*

## Thesis Delta

**Consensus treats** the post-6F² DRAM transition as a race scored by structure names: whoever announces 4F² / vertical-channel (VCT) or 3D DRAM first is "ahead." That framing drove the 15 October CXMT 4F² headline sell-off in Micron, SK hynix and Samsung ([[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]]). Memory-WFE is likewise modelled as lithography-led, with High-NA EUV demand read straight off node migrations. **This source implies** the right scoreboard is cost per *good, saleable* bit, and that differs company by company. CXMT reaching 4F² first from a larger starting cell proves nothing about overtaking the leaders. Micron skipping 4F² is a cost-recovery judgement, not a capability gap. 3D DRAM's gating item is the *speed of layer-by-layer single-crystal silicon epitaxy* (a deposition/epitaxy throughput problem), not EUV resolution. In a shortage, the equipment value proposition moves from "cheaper bits" to "more good output per square metre of scarce cleanroom." For [[Theses/MU - Micron Technology]] this is mild support for the 6F²-extension + 3D path as rational rather than lagging. For [[Theses/000660 - SK Hynix]] it is a framework for discounting CXMT 4F²/3D headlines, though not a dismissal of CXMT. For [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]] and [[Theses/ASMI - ASM International]] it is a mix signal (epi/deposition throughput, bonding, overlay metrology) rather than a volume signal. **Conviction-trigger touch (flag for /sync, not a status change):** MU → CLOSE leg "CXMT qualified HBM to a Western hyperscaler" and 000660 → CLOSE leg "CXMT qualified HBM2e/HBM3 at a hyperscaler by end-2028" both gain an explicit evaluation standard (yield, cell area, volume, qualification as separate rungs). Neither trigger moves. No → HIGH/LOW/CLOSE fires on this source.

## Summary

The interview's central argument is that the next DRAM architecture is an *economic* decision before it is a technical one. Its output is a company-specific calculation. **Expert:** the industry converged on similar 6F² cells after a 2000s period when trench vs stacked capacitors and several layouts competed (the Qimonda/Elpida era). Taking 6F² through even one more node "has become very difficult" just as node names approach 10nm. He acknowledges the "boy who cried wolf" history of scaling-limit warnings. The candidates after 6F² are 4F² with a vertical channel transistor, 3D DRAM (stacked cell arrays), new channel materials, or a different memory type altogether. A winning structure has to offer more than one shrink: it needs an economical path that stays useful for "another 10 years or so." That multi-generation requirement explains why well-informed companies with deep wafer data still choose differently. Samsung, SK hynix, Micron, and Chinese and Taiwanese makers are all on different paths, and there is "no consensus yet." For an equipment vendor that uncertainty is the hardest part of the job, because tools have to be prepared before the architecture is chosen.

The core metric is cost per good bit, with a worked example. If wafer processing cost rises 10% and good bits rise 20%, cost per bit is 1.1 ÷ 1.2 ≈ 91.7% of before, a cut of about 8.3%. If process cost rises faster, or initial yield is lower, a smaller cell may deliver *no* reduction. The relevant count is sellable good bits after yield, packaging and test, not the bits the design could theoretically hold. "Area reduction alone does not establish the benefit." From this the expert reads the 4F² split as a set of company-specific cost curves. Each company's installed equipment, labour cost, choice of existing vs new fab, and *expected useful life of the structure* (how many generations it has to recover development spend) all change the answer. His read of Micron is that it judged 4F²'s *actual* density gain insufficient for the complexity and cost. If capacitor spacing limits density, changing the transistor layout does not buy the shrink that "6 → 4" implies. A short-lived 4F² would also leave too little time to recover development cost. Micron has studied 4F² for 20+ years, so skipping it is a cost/performance choice, not an inability to build it. Skipping the intermediate step also gives Micron more reason to prepare 3D early. CXMT, by contrast, appears (per public analyses) to approach 4F² from a relatively *larger* starting cell, so its transition is a different, arguably easier, challenge. Being first to 4F² therefore does not establish that a company has overtaken the leaders.

On 3D DRAM the expert draws a sharp line between *demonstrating* a structure and *making it cheaply and quickly enough*. Public roadmaps place 3D DRAM around 2030 or later. Micron says it will adopt it "when it makes business sense," and he thinks the industry broadly agrees that process cost currently outweighs the density gain. The device problem is that every layer needs a low-leakage access transistor so the capacitor keeps its charge. In the single-crystal-silicon approach he describes, that requires high-quality crystalline channels on *every* layer. Epitaxy that keeps that quality is slow, and with "hundreds of layers" growth time accumulates across the process. That cuts tool output per period, leaves fewer units to absorb equipment cost, and stops 3D from beating 2D on cost. His prescription is not a new structure ("the basic ideas for the structures are already there") but equipment that builds the same stack faster and more cheaply. Memory makers will co-develop processes with suppliers, as they did for 3D NAND. He is optimistic it will be solved, and says the timing depends on how fast equipment improves. A further point: if the bottleneck is channel growth, it belongs to deposition/epitaxy, and "better EUV resolution will not directly solve it." 3D could rely less on EUV than continued 2D scaling, but EUV exposures do not scale with layer count either way.

The second half widens the frame. **China:** compare like with like. A company calling development "complete" at ~20% yield and another that means sustained ~90% yield have achieved different things (these are hypothetical illustrations, not actual yields). Samsung and CXMT both shipping DDR5 does not mean equal economics once cell area, chip size, die per wafer and yield are counted. Subsidies extend how long a company can produce uneconomically, but they do not close the cell-area or yield gap. On 3D, the denser your 2D product, the more layers 3D needs to beat it. CXMT could be first to a 3D part that beats *its own* 2D product without being ahead of Samsung or SK hynix. EUV denial shows up as more steps, tighter alignment control and higher cost per good die (DUV multipatterning), not as a binary can/cannot, and the burden grows as dimensions shrink. **Cycle:** forecasts of 3–4 more years of strong demand rest on existing applications even without physical AI. But forecasters (NVIDIA, memory makers, equipment vendors) all have a stake, KV-cache efficiency cuts both ways, and Jevons is not a proof. Supply should be measured in good bits, not fab counts, and HBM mix consumes more wafer per bit. The current boom also gives leaders a reason to *delay* node transitions, since a transition costs output when everything sells. **HBM:** performance premia let makers adopt new processes earlier, and Samsung's 1c appears to stabilise HBM first rather than DDR. **New tiers:** DRAM-on-logic (Samsung zHBM, Micron vHBM) may add bits or just relocate them. **Alternatives:** SRAM-heavy wafer-scale (Cerebras) and LPDDR tiers compete with an HBM that keeps improving, like MRAM/FeRAM vs DRAM. **EUV/High-NA:** judge them on whole-fab good output and bottleneck removal (the bakery analogy), not tool wafers per hour. **Damnang's closing frame:** "The calculation differs from company to company." A research result, a product launch and high-yield volume production are not equivalent achievements, and assessing a technology means understanding the conditions that would make it worth adopting and how those conditions could change.

## Framework / Mental Model

**1. Cost per good bit, the expert's core switching test.** Components:
- *Wafer processing cost* (C): includes added steps, tools, fab (existing vs greenfield) and labour.
- *Good bits per wafer* (B): theoretical cells × array efficiency (peripheral circuits do not shrink with the cell) × yield.
- *Back-end adders:* packaging and test cost per finished product.
- *Structure life:* how many generations the new structure serves, which sets the window to recover development cost.
- **Method:** a transition is justified only when (C_new/B_new) + back-end < (C_old/B_old) + back-end, sustained over the structure's useful life. Worked example: C +10%, B +20% → 0.917× cost per bit. A name change (6F² → 4F²) is an input to B, never the answer.

**2. "Check F" density decomposition (for any 6F² vs 4F² comparison).**
- Same F: 6F² → 4F² cuts cell area ~33% and fits ~50% more cells (6 ÷ 4). These are *different* percentages.
- Different companies: F, capacitor pitch and real cell area differ, so compare physical dimensions.
- 6F² is not literally 2F×3F. In a honeycomb capacitor layout some models use ~2.6F × 3F pitches (3F × √3/2 ≈ 2.6F), giving ~7.8F² under that definition. 4F² coefficients also vary by layout.
- A cell-area cut does not shrink the chip proportionally, because decoders, sense amplifiers and I/O stay.

**3. Development-claim ladder (read any "X developed Y" headline against it).**
1. Structure researched / demonstrated (one or two layers, research wafer)
2. Samples shipped (possibly at low yield, e.g. a hypothetical ~20%)
3. Volume production (sustained, e.g. a hypothetical ~90%)
4. Competitive cost parity with leaders (same capacity/spec, cost per good chip)
- Separate axis: *starting point*. Improvement over a company's own prior product ≠ advantage over the industry frontier (CXMT 4F²/3D vs its own 2D).
- Separate axis: *financial endurance*. Subsidy changes how long uneconomic production lasts, not the gap itself.
- **[VB read]** This complements the four-rung milestone ladder in [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] (patents → structure → stack height → competitive mass production) by adding yield definition and starting-cell size.

**4. 3D DRAM layer-count threshold.** Layers required to beat 2D = f(density of the company's existing 2D product). The denser the incumbent 2D, the higher the bar, and difficulty rises with layer count. Cost bottleneck = per-layer epitaxial growth time × layers ÷ tool throughput. The lever is deposition/epi tool speed and price, not lithography.

**5. Equipment value regime switch (EUV, High-NA, step reduction).**
- *Ample-supply regime:* value = lower cost per bit.
- *Shortage / cleanroom-scarce regime:* value = more good output per unit of fab space and time. Micron itself cites cleanroom shortages and longer construction times.
- *Bottleneck test (bakery analogy):* removing steps raises output only if those steps were the constraint. If the "oven" (another etch, deposition or inspection step) still binds, output barely moves. A percentage cut in steps ≠ the same percentage gain in output.
- High-NA: 1 exposure replacing 3–4 Low-NA exposures for selected patterns ≠ 4× output. Weight it by how many such patterns the product has, High-NA throughput/availability, and resist/mask/metrology readiness.

**6. DRAM wafer demand identity (used for new tiers).** Wafers needed = target bit shipments ÷ good bits per wafer, where good bits per wafer embeds cell scaling, peripheral/connection area, fab yield and stacking loss. New-tier test: does the design *add* bits (DRAM taking SRAM roles with HBM kept) or *relocate* them (DRAM-on-logic replacing equal HBM capacity)?

## Evidence

**Scaling and structure economics**

| Data point | Attribution | Qualifier |
|---|---|---|
| Cost +10%, good bits +20% → cost/bit 1.1÷1.2 ≈ 91.7% (−8.3%) | Expert worked example [1×: Damnang call] | Illustrative arithmetic |
| 6F² → 4F² at same F: area −~33%, cells per area +50% (6÷4) | Expert [1×: Damnang call] | Only if F is identical |
| Honeycomb 6F² pitch model ~2.6F × 3F → ~7.8F² | Expert [1×: Damnang call] | Definition-dependent; not every 6F² cell |
| 6F² "very little room left"; one more node "very difficult" | Expert [1×: Damnang call] | Coincides with node names nearing 10nm |
| Target life for next structure ~10 years / several generations | Expert [1×: Damnang call] | Planning criterion, not a forecast |
| Vertical-channel 4F² presented at conferences since the 2000s | Expert [1×: Damnang call] | Industry-wide history |
| Micron studied 4F² for 20+ years (per its webinar) | Expert citing Micron webinar [1×: Damnang call] | Company statement relayed |
| Equipment planning horizon ~5 years out and beyond | Expert [1×: Damnang call] | Nearer nodes are co-developed already |

**Micron roadmap as relayed (October 2026 technology webinar)**

| Node / item | Timing / role | Attribution |
|---|---|---|
| 1δ volume production | 2H 2027 | Expert citing Micron [1×: Damnang call] |
| Wafer bonding | Introduced at 1ε | Expert citing Micron [1×: Damnang call] |
| High-NA EUV + new materials | Evaluation at 1ζ and 1η | Expert citing Micron [1×: Damnang call] |
| 3D DRAM | Placed between 1ζ and 1η; developed alongside planar | Expert citing Micron [1×: Damnang call] |
| 4F² | Skipped; 6F² extended several generations | Expert citing Micron [1×: Damnang call] |
| 1γ | Used for HBM4E | Expert citing Micron [1×: Damnang call] |
| HBM3E vs DDR5 wafer intensity | ~3× wafers for same bits on same node | Micron, relayed [1×: Damnang call] |
| NVDRAM (ferroelectric) | Separate from the DRAM discussed | Expert [1×: Damnang call] |

**3D DRAM timing and gating**

| Item | Value | Attribution / qualifier |
|---|---|---|
| Public roadmap transition window | ~2030 or later | Expert reading public roadmaps [1×: Damnang call] |
| Industry view on today's economics | Process cost > density gain | Expert, "widely shared" [1×: Damnang call] |
| Gating mechanism | Slow single-crystal Si epitaxy per layer × "hundreds of layers" | Expert, for the Si approach he describes [1×: Damnang call] |
| Lever | Faster stacking / cheaper deposition-epi equipment | Expert [1×: Damnang call] |
| Process/equipment overlap with 2D | "Differ substantially"; NAND-style co-development needed | Expert [1×: Damnang call] |
| Published 3D DRAM device/process sessions | Samsung, SK hynix (technical); Micron (roadmap-level) | Expert [1×: Damnang call] |

**China benchmarks (illustrative, not company yields)**

| Item | Value | Qualifier |
|---|---|---|
| "Development complete" standard A | ~90% sustained volume yield | Hypothetical [1×: Damnang call] |
| "Development complete" standard B | Samples + production at ~20% | Hypothetical [1×: Damnang call] |
| CXMT 4F² starting cell | Relatively larger than leaders | Expert citing public analyses [1×: Damnang call] |
| EUV to China | Not supplied; advanced DUV immersion export-licensed | Expert [1×: Damnang call] |
| DUV multipatterning penalty | More exposures, etch and deposition steps; more alignment/defect points | Expert [1×: Damnang call] |
| Vault cross-ref: CXMT HBM3E yield | 20–30% vs ~70% at SK hynix | [1×: Reuters via TrendForce], per [[Research/2026-10-29 - 000660 DRAM - CXMT Ships HBM3E Samples Eyes Limited Production Within 2 Months Despite 20-30pct Yields - news]] |

**Cycle, HBM and EUV**

| Item | Value | Attribution |
|---|---|---|
| Consensus demand window in reports he sees | Strong for 3–4 years | Expert [1×: Damnang call] |
| Basis of those forecasts | Existing applications, ex physical AI | Expert [1×: Damnang call] |
| Oversupply risk window raised by Damnang | 2028–2029 | Damnang question [1×: Damnang call] |
| Samsung next-node pacing | Reportedly adjusted to protect existing-line profit | Expert citing public reports [1×: Damnang call] |
| Samsung HBM4 | 1c DRAM + 4nm logic base die; HBM-first stabilisation | Expert citing Samsung disclosures [1×: Damnang call] |
| High-NA vs Low-NA for selected patterns | 1 exposure replaces 3–4 | Expert citing presented examples [1×: Damnang call] |
| EUV order-to-delivery | >1 year | Expert [1×: Damnang call] |
| DRAM-on-logic concepts | Samsung zHBM; Micron vHBM | Expert [1×: Damnang call] |

## Key Segments

*Source is under 15,000 words, so this section is optional. It is kept because the 12 chapters carry distinct mechanisms the tables compress away.*

### Why companies split on 4F²

The expert's point is that *the same technology name carries different economics*. Inputs include installed tools, labour, existing vs new fab, and how many generations the structure will last. A company that expects to move on quickly has less time to recover development spend, so it rationally skips. "One company skipping 4F² does not mean the companies preparing it have made the wrong decision." The density inside "4F²" can be capped by capacitor pitch, so transistor re-layout alone may not deliver the headline shrink. **[VB read]** This lines up with Micron CTO DeBoer calling the 4F² density edge "a bit of a myth" ([[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]). An equipment-side engineer now gives the capacitor-pitch mechanism, not just the CTO's assertion.

### 3D DRAM: having the technology vs making it pay

The structure is not the issue; cycle time is. A low-leakage access transistor needs a high-quality crystalline channel, and building that on every layer by epitaxy is slow. One or two demonstration layers have "different economics from building many layers quickly enough." The expert explicitly redefines "having the technology" as feasibility *and* manufacturing economics. A company that skips 4F² "has even more reason to help drive equipment development for 3D DRAM," which reads as Micron leaning harder on vendor co-development. **[VB read]** The 2D→3D NAND analogy implies a period when deposition/epi and etch intensity per wafer rise sharply. This source puts the first-order bottleneck in growth throughput, which favours epitaxy franchises ([[Theses/AMAT - Applied Materials]], [[Theses/ASMI - ASM International]]). High-aspect-ratio etch ([[Theses/LRCX - Lam Research]]) is not discussed here; that is an inference gap, not a negative.

### Reading China's progress

Three distinctions: making a device vs volume production vs catching up; own-baseline improvement vs frontier lead; manufacturing efficiency vs financial endurance (subsidy). "The terminology tells us nothing about the actual dimensions, yield, or production volume." Equipment restrictions show up as time and cost to make the same product, not a binary wall. Domestic tools should be judged on cost per good device (speed, uptime, variation), not purchase price: a cheap tool that is slow or unstable can make output dearer. A domestic tool can still be "economical for a particular application" without matching the frontier. **[VB read]** This maps onto Industry-Semis #16 (parallel markets) and #17 (assuming entrants materialise at tight prices). CXMT can be economically durable *inside* China while not being competitive at Western cost parity.

### Capacity, demand and node pacing

Supply = good bits, staged across building completion → tool install/wafer start → saleable yield. HBM mix lowers bits per wafer even as new nodes raise them, so bit supply ≠ capex. The demand side splits into units × memory per system, and Chinese import substitution only counts at spec and volume. The expert's sceptical lens: forecasters are market participants, and when everyone uses the same assumption, a change in that assumption can shift expectations all at once. The boom itself slows transitions, because converting a line loses output when everything sells. That is a window in which Chinese makers can narrow the gap, unless they also choose to harvest current product.

### HBM economics and process sequencing

Commodity DRAM is a cost game, and HBM lets suppliers charge for performance. That justifies adopting a new process earlier, absorbing early-yield cost. The traditional DDR-first → HBM-later sequence is compressing, and Samsung's 1c looks close to HBM-first. Product claims are not judged on peak pin speed but on sustained speed inside the customer's power/thermal envelope and on delivery volume. The weak point: "Customers can need HBM without being willing to pay much more for HBM made on a newer process." If the performance premium fades, the incentive to rush nodes fades too. **[VB read]** That premium is exactly what [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]] argued is under pressure.

### DRAM on logic, and alternatives

zHBM / vHBM shorten and densify logic-memory links. The production effect hinges on add vs relocate. Equipment demand first lands on bonding, planarisation, thinning, inspection and known-good-die selection, and only later on front-end litho/etch/deposition if wafer input rises. Stacked dies do not multiply EUV exposures per wafer. If fabs are full, wafers for a new tier come out of DDR or conventional HBM. On alternatives: Cerebras-style on-wafer SRAM still needs external memory for oversize models, and LPDDR tiers lose appeal if inter-tier data movement costs more than the power/cost saved. The incumbent keeps improving, as DRAM did against MRAM and FeRAM. **Damnang's aside:** HBM share growth and memory-business profit maximisation are "not necessarily the same decision."

### EUV and High-NA as whole-fab decisions

EUV pays when it removes repeated patterning and the related steps and tools. Its value is highest when cleanroom space, not cash, binds ("having the money to order a tool does not mean there is space to install and run it"). The bakery analogy: removing intermediate steps frees space and time, but if the oven binds, output does not rise. High-NA pays when finer printing simplifies the flow enough to beat its purchase and operating cost. That depends on pattern count, tool availability, and resist/mask/metrology readiness.

### Equipment roadmap under shifting demand

Customer requirements change quarter to quarter while tools take years, and EUV takes more than a year order-to-delivery. AI model changes have to be decoded as capacity vs bandwidth needs. KV-cache compression can be spent on fewer GPUs or on more concurrency/longer contexts, and offloading cache to CPU DRAM or SSD reshapes the HBM / commodity DRAM / NAND mix rather than eliminating bits. Device targets become equipment specs: which patterns shrink by how much, overlay tolerance, and within-wafer uniformity. As cell contacts shrink, inter-layer alignment matters alongside linewidth, so measurement-to-control feedback (hardware + sensors + correction software) must improve together.

## Contradiction Check

- **[[Theses/MU - Micron Technology]]** (draft, low). *Supports, mildly,* the reading that skipping 4F² is a rational cost-recovery choice rather than a technology lag. This is relevant to the 15 Oct CXMT 4F² sell-off logged in §Industry Context and to the 2026-10-06 entry in §Log, which treated the skip as single-source secondhand colour. This source upgrades that to a second, independent industry voice (an equipment-side engineer) with an explicit mechanism (capacitor-pitch-limited density). It does **not** touch any MU Key Non-consensus Insight (Rubin HBM4 board share, LTA caps), and no → HIGH/LOW/CLOSE leg fires. *Challenges* nothing new; the 2H27 1δ timing simply restates Micron's own webinar. Mental-model triggers: Industry-Semis #4 (tech-curve race, where the middle path of calibrated upgrades is the rare signature). Micron's 6F² extension plus early 3D preparation is a candidate example; flag for /sync, not a reclassification.
- **[[Theses/000660 - SK Hynix]]** (active, medium). *Supports* Key Non-consensus Insight #4 ("CXMT is the right bear case, but the wrong timing bear case") by supplying a standard to discount 4F² / 3D announcements. These include CXMT's 4F² ES validation ([[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]]): first-to-4F² from a larger cell, own-baseline 3D, and subsidy-extended low-yield production. *Partially challenges* the same insight's comfort on timing. The expert adds that the boom gives leaders reason to *delay* node transitions while Chinese makers keep developing, which "may narrow the gap in the meantime." That is a mechanism for faster convergence in commodity DRAM than the 2028–29 framing assumes. → CLOSE leg (CXMT qualified HBM at a hyperscaler by end-2028) is **no-touch**; the source gives a reading standard, not an observation. Separately, the HBM-premium section bears on Insight #1 (margin compression as Samsung reaches parity). If the performance premium for newer-node HBM fades, the node race matters less than supply, which is consistent with, not new to, the 20 Aug Damnang density-peak read.
- **[[Theses/LRCX - Lam Research]]** (active, high), **[[Theses/AMAT - Applied Materials]]** (active, high), **[[Theses/ASMI - ASM International]]** (active, high). The source locates the 3D DRAM cost bottleneck in **epitaxial / deposition throughput**. That *supports* AMAT Non-consensus #1 (category multipliers across epi/deposition) and ASMI's "two-engine (ALD + Epi)" insight, which argues the epi franchise is under-weighted. It is DRAM-side colour on an insight framed around CFET logic, so flag as an adjacent data point, not confirmation. For LRCX it is *neutral to slightly cautionary*. The source does not name etch as the gating step, so LRCX Insight #4's 3D-NAND-style etch-intensity analogy is untested here. The timing (3D DRAM ~2030+, with the current economics negative) argues that 3D DRAM is not a CY26–27 WFE driver for any of the three. No HIGH/LOW/CLOSE leg touched (LRCX legs are Aether/NAND/AP; AMAT legs are ALD/HBM/ICAPS/EPIC; ASMI legs are logic POR and capex).
- **[[Theses/KLA - KLA Corporation]]** (active, high). *Supports* Non-consensus #1 (process-control intensity rises per node): the expert says overlay/alignment tolerance grows in importance alongside linewidth as cell contacts shrink, and that measurement-to-control feedback must improve with the hardware. It also supports #4 (AP inspection) through the DRAM-on-logic bonding/inspection demand. Low specificity, with no numbers; no trigger touched.
- **[[Theses/BESI - BE Semiconductor Industries]]**. DRAM-on-logic (zHBM / vHBM) and Micron's wafer-bonding-at-1ε plan both add bonding demand, but the expert does not specify hybrid vs other bonding or D2W vs W2W. Weak-match colour only.
- **[[Theses/CBRS - Cerebras Systems]]**. The expert frames wafer-scale SRAM as reducing, not removing, external-memory dependence: oversize models still need external memory and cross-system links. This *contests* any reading of CBRS as an HBM-replacement story, but it is consistent with Cerebras's own description. No trigger.
- **[[Theses/NVDA - Nvidia]]**. The expert flags NVIDIA among self-interested demand forecasters and gives a balanced KV-cache read. Low signal for NVDA.
- **ASML (no thesis).** The source *challenges* a simple "3D DRAM → more EUV" or "High-NA 4:1 → 4× output" inference. This is relevant to [[Research/2026-09-17 - LRCX AMAT KLAC 000660 - ASML High-NA Industry Adoption - news]] and [[Research/2026-09-24 - AMAT LRCX KLAC - ASML Exploring 110 EUV Tools 2028 - news]]. Sector-level only.
- **Macro / sector.** [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]: the expert does not endorse 2028–29 oversupply but explicitly refuses to treat 3–4 years of tightness as settled, and gives the good-bits-not-fabs test. That is consistent with Industry-Semis #18 (decompose cycle vs structural). Sector notes: [[Sectors/DRAM & HBM Memory]], [[Sectors/Semiconductor Capital Equipment]].
- **Honest signal read:** this is a framework-heavy, low-data source. It contains no new company figures beyond Micron's already-public roadmap. Its value is evaluation discipline (cost per good bit, starting-cell size, yield definitions, bottleneck location), not a new observation. It mostly *confirms* existing vault priors on CXMT timing and Micron's 4F² skip, and its one genuine pushback is the delayed-transition catch-up mechanism for China.

## Source Excerpts

> "Suppose processing cost rises 10% but good bits increase 20%. Cost per bit becomes 1.1 ÷ 1.2, or about 91.7% of the previous level. That is a reduction of roughly 8.3%." (Expert)

> "My understanding is that Micron judged the actual density gain from 4F² to be insufficient relative to the added complexity and cost. Changing the name of the cell layout from 6 to 4 does not guarantee the shrink those numbers suggest." (Expert)

> "Public analyses suggest that CXMT is approaching the next architecture from a relatively larger cell than the leading manufacturers." (Expert)

> "Suppose, for example, that you need to build hundreds of layers. The growth time for each one accumulates across the process." (Expert, on single-crystal Si epitaxy for 3D DRAM)

> "If the bottleneck is the speed of silicon channel growth, it belongs to deposition and epitaxy equipment. Better EUV resolution will not directly solve it." (Expert)

> "CXMT could therefore be the first to introduce a 3D DRAM product that outperforms its own existing product. That would not, by itself, establish that its 3D DRAM technology was ahead of Samsung or SK hynix." (Expert)

> "If the leaders slow that transition and Chinese manufacturers keep developing their next nodes, the latter may narrow the gap in the meantime." (Expert)

> "It said HBM3E uses about three times as many wafers as DDR5 to produce the same number of bits on the same node." (Expert, relaying Micron)

> "Customers can need HBM without being willing to pay much more for HBM made on a newer process." (Expert)

> "Having the money to order a tool does not mean there is space to install and run it." (Expert)

> "Four exposures becoming one for a particular pattern does not make a fab produce four times as much." (Expert)

> "When everyone uses the same assumption, a change in that assumption can shift expectations all at once." (Expert)
