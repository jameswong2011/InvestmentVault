---
publish: false
date: 2026-09-06
tags: [mental-model, index, reference, infographic]
status: draft
---
# Master Mental Models: Infographic Map

## What this is

A compressed node-and-edge form of [[Master Mental Models List]], built to be rendered as an interactive infographic: the same seven clusters, the 41 self-standing entries folded into 31 distinct nodes (entries that are one idea seen from two sides share a node, and every node lists the entries it folds), typed edges between nodes, and a three-level zoom spec. Each node carries a title of six words or fewer, a claim of one sentence, a mechanism chain of three to six steps that a diagram draws as arrows, one anchor example, and one 'breaks when' condition. The Master list remains the authority where the two disagree; this file is a projection of it, and the JSON block at the foot is the same content in the form a builder consumes directly.

## Zoom spec

| Level | Unit | Shows | Interaction |
|---|---|---|---|
| 0 | Seven cluster tiles | Title, the question the cluster answers, node count, a 'live 2026 H1' badge on `EQ` | Click a tile to open it; hover a cross-cluster edge to read its type |
| 1 | Nodes inside a cluster | Title and claim per node, intra-cluster edges drawn, cross-cluster edges shown as ports on the tile edge | Click a node to expand it; filter by load tier or by source lens |
| 2 | One node | Mechanism chain as an arrow sequence, example as annotation, 'breaks when' as a warning label, the Master-list entries it folds as deep links | Follow an edge to the linked node without leaving the level |

Suggested arrangement at level 0: `LR` and `BM` as the base (static then dynamic structure, an arrow from `LR` to `BM`), `CY` above them on a time axis with `EQ` docked inside it as a dated inset, `ST` as an outer ring enclosing the chain, `CX` as a side overlay tied to `LR`, and `EV` as the frame around everything, since it governs the evidence every other cluster consumes. Filters worth exposing: load tier (always-on `LR`, `BM`, `EV`; semiconductors `CY`, `EQ`; state `ST`; AI `CX`), evergreen against live, and source lens (`SEMI`, `VLM`, `AIR`, `MC`, vault-native). The closing check belongs in a persistent footer: state the base rate, write the falsifier, one datapoint fires one model, weight `EQ` down for its age.

Edge types: **feeds** (the source node's output is the target's input), **tests** (the source diagnoses or falsifies the target), **caps** (the source limits the target), **instance** (the target is a specific case of the source), **mirror** (the same test run in another direction or domain; drawn bidirectional).

## Cluster map

| Cluster | Question | One-line thesis | Nodes |
|---|---|---|---|
| `LR` Layer and rent | Who collects the toll | Value concentrates in narrow functional layers; a firm paying rent to a layer it does not own is a renter however good its product | 5 |
| `BM` Bottleneck migration | Where does scarcity go next | The current constraint's owner is priced and the next is not; the learning curve is an industry property, so the surplus lands on the bottleneck the volume must traverse | 4 |
| `CY` Cycle or regime | Cycle phase or regime change | Classification precedes valuation; misapplying reversion to a compounder is the costliest error and continuation to a cyclical the second | 6 |
| `EQ` Equilibrium hypothesis (live, 2026 H1) | Has the semiconductor game changed | Dated personal theory that the price war's incentives are gone; the adversary is roughly eight DRAM upcycles since 1995, each ending in a 40 to 60 per cent drawdown | 3 |
| `ST` State and chain as players | What does each node rationally do | Read constraints, not statements; the qualification gate that delays the entrant protects the incumbent | 3 |
| `CX` The context layer | Automate, sell context, or defend it | Readiness is organisational before technical; the concept is partly vendor-marketed and tacit judgement is not fully serialisable | 6 |
| `EV` Evidence discipline | How is organisational evidence weighed | Culture is the most halo-contaminated variable; date every datapoint and let one datapoint fire one model | 4 |

## Nodes

### LR · Layer and rent

- **lr1 · Name the layer, name the rent** (folds `LR-1`, `LR-2`)
	- Claim: A candidate is graded only after the single function it is traversed by is named and the layer it pays rent to is named; failure at either step makes it a renter or a diversified operator, and the same test run outward finds aggregation, the firm that takes the margin-bearing function and leaves the incumbent the capital.
	- Chain: Name the function traversed → Name who can squeeze it → Name whom it squeezes → Grade only what survives
	- Example: Cloudflare takes AWS's interface economics (R2 at $15 against $923 of egress for ten terabytes) while AWS keeps the datacentres.
	- Breaks: The layer below is contestable at grade, so the rent is a competitive price rather than a toll.
	- Edges: → lr2 *tests* · → lr3 *feeds* · → lr5 *feeds* · ↔ cx2 *mirror* · → cx3 *instance*
- **lr2 · Grade-adjusted share** (folds `LR-3`)
	- Claim: In yield- or failure-sensitive markets a share leader with several small rivals is an absolute monopoly once share is measured at the grade the customer's process demands; the three flavours, capacity scarcity, qualification gate and design lock-in, carry three different durations.
	- Chain: Qualification sets the grade → One vendor clears it → Reported share blends grades → Qualified share is the denominator
	- Example: Ajinomoto ABF, KLA inspection, ASML EUV and BESI hybrid bonding at low reported share; TSMC CoWoS as the cycle-dependent flavour; CUDA as lock-in.
	- Breaks: A second vendor completes qualification at an anchor customer, visible before share moves.
	- Edges: → cy3 *feeds* · → eq3 *feeds* · → lr4 *tests* · ← bm2 *tests*
- **lr3 · Insulation and envelopment** (folds `LR-4`, `LR-5`)
	- Claim: Durability rests on assets a challenger cannot replicate rather than on winning every round, and breadth across functions disqualifies unless each adjacency traces to one dominated core asset, which is platform envelopment and attracts the political ceiling.
	- Chain: Must the incumbent win the next round? → If yes, fragile in proportion to the pace of change → Does each adjacency trace to the core asset? → If not, conglomeration wearing a platform story
	- Example: Qualified equipment vendors held margin through 2019 and 2020 without out-innovating anyone; hyperscaler managed services trace to the compute fleet.
	- Breaks: Open standards or interoperability mandates lower the cost of leaving, or the core layer is itself contestable.
	- Edges: → st2 *feeds* · ← lr1 *feeds*
- **lr4 · Anchor dependence is binary** (folds `LR-7`)
	- Claim: A non-monopoly leading-edge vendor lives on one or two anchor customers, so losing one is exit rather than concentration risk, and the anchor's motive for keeping the vendor alive is the other half of the same structure.
	- Chain: Capacity built ahead of demand → Only anchors can qualify it → Anchor volume is the segment's whole economics → No diversification path bypasses the anchor
	- Example: Tesla AI6 into Samsung Taylor, $16.5 billion through 2033; Intel 18A needs two or more 14A customers and has none committed.
	- Breaks: The vendor is the monopoly at grade, so the concentration runs the other way.
	- Edges: → eq1 *feeds* · → cy1 *feeds* · ← lr2 *tests*
- **lr5 · The clean pair** (folds `LR-6`)
	- Claim: Long the toll collector and short the renter priced as if it owned the layer, both legs sharing end demand so that the spread is the rent itself; reflexivity does not repair the renter's dependency, and the pair is found as a by-product of the long work rather than hunted.
	- Chain: Shared end demand nets the unknowns → Rent is the only separating variable → A rising renter price repairs nothing → Express small, in puts where volatility permits
	- Example: A model wrapper priced on the model's economics; an accelerator designer priced without its packaging and memory dependencies.
	- Breaks: The renter integrates into the layer, or end demand diverges between the legs.
	- Edges: ← lr1 *feeds* · ← st2 *caps*

### BM · Bottleneck migration

- **bm1 · Two conditions, one a choice** (folds `BM-1`)
	- Claim: A bottleneck reprices only when demand outruns supply and supply stays inelastic, and inelasticity is as often an oligopolist's decision not to build as a physical limit, which a capacity model built from announced capex cannot see; the location moves every cycle.
	- Chain: Demand outruns supply → Suppliers stay conservative or choose not to build → Rent accrues to the constraint's owner → Relief exposes the next constraint
	- Example: Logic wafers 2021, CoWoS 2024, HBM4 and advanced packaging 2026 to 2027, energised watts thereafter.
	- Breaks: A supplier breaks ranks and builds into the shortage, the capital-cycle base rate.
	- Edges: → bm2 *feeds* · → bm3 *instance* · → bm4 *instance* · → cy4 *feeds* · → eq1 *feeds*
- **bm2 · Relocation triggers** (folds `BM-2`, `BM-3`)
	- Claim: An architecture transition and the end of a scaling regime both move scarcity to the layer the new system stresses hardest, on a path set by physics and readable one to two years before it is priced; source and destination are reclassified together.
	- Chain: New architecture or slowed node cadence → A different component binds → Its vendors qualify a year or two before revenue → Source rerates down as destination rerates up
	- Example: Chiplets moved scarcity to packaging; HBM test time 6h to 10h to 14 to 18h per stack as front-end cadence slowed to roughly three years per node.
	- Breaks: The transition slips or is skipped, or the newly stressed layer has slack capacity.
	- Edges: → cy1 *feeds* · → lr2 *tests* · → cy5 *caps* · ← bm1 *feeds* · ← cx4 *feeds*
- **bm3 · The binding-step test** (folds `BM-4`)
	- Claim: A speedup earns rent only on the share of the customer's workflow it touches, so that share is named before any benchmark is credited; the end-to-end gain is 1 / ((1 − s) + s/k), and a step that is 10 per cent of the workflow caps at 1.11 times.
	- Chain: s = share touched, k = step speedup → Workflow gain bounded by the untouched share → Vendors quote k, buyers pay for the bound → Purchase orders follow end-to-end time
	- Example: Cerebras at 27.8 times decode speed: 7.6 times at 90 per cent share, 1.9 at 50, 1.1 at 10; a quantum step 100 times faster on 1 per cent of processing moves nothing.
	- Breaks: The step dominates the workflow (interactive coding), or the speedup changes the workflow itself, the Jevons case.
	- Edges: → cx3 *feeds* · → bm4 *tests* · ← bm1 *instance*
- **bm4 · Where the surplus lands** (folds `BM-5`)
	- Claim: When AI makes design nearly free the rent moves to the step that must absorb the volume, which in biology is measurement; Eroom's Law, drugs per research dollar falling for seventy years, is the base rate the bull case must beat.
	- Chain: Design, Make, Test, Learn → Design commoditises in months → Test binds on instruments few can build → Surplus to NMR, mass spectrometry, consumables
	- Example: Ten to fifteen years and over $1 billion per drug; nine of ten fail in trials; Evo's 16 working designs of 285; Bruker NMR and Thermo mass spectrometry.
	- Breaks: Measurement itself commoditises (cloud labs at scale), or the Eroom series inflects for reasons unconnected to AI.
	- Edges: ← bm1 *instance* · ← bm3 *tests*

### CY · Cycle or regime

- **cy1 · Classify, then watch for the flip** (folds `CY-1`, `CY-2`)
	- Claim: Compounder, true cyclical or the misread semi-cyclical middle is a claim about what sets the trough, and any dated event that changes the trough-setter (a qualification won or lost, a commodity-tier consolidation) flips the category and, on a lag, the multiple.
	- Chain: What sets the trough: qualified base, cash cost, or a gated floor in a cyclical market? → The market prices the middle as cyclical at the trough and compounder at the peak → A qualification event changes the trough-setter → The multiple follows on a lag
	- Example: SK Hynix upgraded after the 2023 HBM position; Intel downgraded 2018 to 2024; Samsung Foundry after the HBM3 loss; selling Nvidia in 2017 and chasing SanDisk at peaks are the same error.
	- Breaks: The trigger is announced but never executed, or the market has already priced it.
	- Edges: → cy2 *feeds* · ← bm2 *feeds* · ← lr4 *feeds*
- **cy2 · Decompose cycle from structure** (folds `CY-3`)
	- Claim: Every move carries a cyclical and a structural component at once, and 'memory is dead' in 2019 and 'AI demand is forever' in 2025 are the same error with opposite signs; size to the structural share only.
	- Chain: Does the segment's history support reversion? → Where on the S-curve does it sit? → The second disciplines the first → Split the move and size the structural share
	- Example: In 2026 the structural HBM story must not extend holding periods on commodity DRAM and NAND, which behave as in every prior cycle.
	- Breaks: The decomposition is made and then ignored in sizing.
	- Edges: → eq3 *tests* · ↔ cy6 *mirror* · ← cy1 *feeds* · ← cy4 *feeds*
- **cy3 · Floors rise at qualification gates** (folds `CY-4`)
	- Claim: Where new supply must be qualified before a customer can use it, downcycle margin compression is shallower than the industrial template and trough margins can exceed the prior peak, because capacity arrives unqualified and the next upcycle begins before validation completes.
	- Chain: Capacity arrives unqualified → No competitor at grade until validation completes → Leader holds price on lower volume → Next upcycle starts first
	- Example: Applied Materials and Lam Research 2019 and 2020 trough margins above their prior-cycle peaks.
	- Breaks: A second supplier completes qualification during the downcycle.
	- Edges: → eq2 *feeds* · ← lr2 *feeds*
- **cy4 · Read the phase** (folds `CY-6`, `CY-7`)
	- Claim: Units against price gives the phase and its second derivative the bottom; inventory unwinds spot-first with the sell-side turn one to two quarters late; supply lags demand eighteen to thirty months at every node transition, and equipment orders are not a demand signal.
	- Chain: Units and prices both up is shortage, both down is capitulation → Prices firm while units still fall: the bottom → Spot leads contract by one to two quarters, the sell side by one to two more → Capacity ordered in a panic lands eighteen to thirty months later
	- Example: The contract-price second derivative peaked in the first quarter of 2026 (increments of 90 to 95 per cent falling to 58 to 63); that June SK Hynix fell 23 per cent and Micron went from 11 to 7 times forward in two weeks.
	- Breaks: Contracted pricing replaces spot and the spot signal loses its lead.
	- Edges: → cy2 *feeds* · → eq1 *tests* · ← bm1 *feeds*
- **cy5 · The tech-curve race** (folds `CY-5`)
	- Claim: A supply addition is also a technology-generation decision; disciplined firms are outrun by upgraders and over-upgraders go bankrupt, so capacity plus upgrade calibrated to committed demand is the rare signature that separates the durable operator.
	- Chain: A new generation reprices every existing fab → Add old capacity: undercut at the turn → Add new capacity into a failed forecast: highest fixed cost into the trough → Calibrate both to anchor commitments
	- Example: TSMC against Samsung Foundry and Intel Foundry on the same node race.
	- Breaks: The curve flattens, or the foundry model removes the race from the product vendor.
	- Edges: → eq1 *feeds* · ← bm2 *caps*
- **cy6 · Perez per tranche** (folds `CY-8`)
	- Claim: Installation against deployment is read per tranche of capital rather than per era; the correction lands on capacity funded by debt, SPVs, prepays and circular finance while cash-funded tranches keep building, so a build can be functionally underbuilt and financially overbuilt at once.
	- Chain: Who funds the increment? → Below cost of capital plus debt or circular finance: financial capital → Above cost on flat intensity plus operating cashflow: production capital → Correction concentrates in the leveraged tranches
	- Example: OpenAI's roughly $1.4 trillion of commitments against $25 to 30 billion of revenue; tranches A and B at 55 to 60 per cent of spend are cash-funded, C and D are the fragile third.
	- Breaks: Every tranche races to the financing ceiling at once, or the cash-funded tranches stop earning above cost.
	- Edges: → st2 *feeds* · ↔ cy2 *mirror* · ← cx5 *feeds*

### EQ · The equilibrium hypothesis (live, 2026 H1)

- **eq1 · Five mechanisms ended the price war** (folds `EQ-1`)
	- Claim: Consolidation removed the last competitor to annihilate, contracts replaced spot, fab and power caps removed the need to sprint, the foundry model broke the volume-to-node link, and customers now fund the second source, so neither leader nor laggard wants to move on price.
	- Chain: No last competitor to annihilate → Contracts replace spot → Volume capped by fabs, power, permits → Foundry breaks the volume-to-node link → Customers fund the laggard → Neither side moves on price
	- Example: AMD in GPUs and Marvell in switches as customer-funded second sources; the 2002 to 2007 DOJ pleas as the antitrust precedent.
	- Breaks: A player chooses share over price, a fourth entrant scales (CXMT), or a customer drops its second source.
	- Edges: → eq2 *feeds* · → eq3 *feeds* · ← st1 *feeds* · ← lr4 *feeds* · ← bm1 *feeds* · ← cy5 *feeds* · ← cy4 *tests*
- **eq2 · WFE floors ratchet up** (folds `EQ-2`)
	- Claim: More process steps per node, more customers through regional duplication and higher capital intensity per wafer raise every equipment trough above the last, so WFE earns an industrial-monopoly multiple rather than a capital-goods one.
	- Chain: Gate-all-around needs more layers than FinFET → Duplication adds qualified customers → Fab cost up 30 to 40 per cent per node → Each trough above the last
	- Example: Applied Materials and Lam Research 2019 and 2020 troughs above prior peaks; TransDigm-style multiples as the comparison.
	- Breaks: A node transition adds no steps, or a regional fab is cancelled.
	- Edges: ← eq1 *feeds* · ← cy3 *feeds* · ← st3 *feeds*
- **eq3 · DRAM winner-take-most and the Evergreen Reset** (folds `EQ-3`)
	- Claim: Contracted HBM converts the qualified leader into a semi-cyclical, technology deltas produce winner-take-most with a customer-funded second source, best-of-breed DRAM re-rates from 7 to 10 times toward 15 to 25, and the trough level has permanently reset rather than merely deepened its upswing.
	- Chain: HBM under long-term agreements → Qualification gate gives real pricing power → Yield and speed deltas → Leader takes most, second source persists → Trough resets
	- Example: SK Hynix at roughly 70 per cent of Nvidia's HBM volume in the Rubin generation; the pre-registered test is two quarters of flat or rising HBM ASP while a vendor loses five points of share, first window Q3 to Q4 2026.
	- Breaks: The diagnostic fails, Samsung's Rubin allocation exceeds 35 per cent, or the commodity book behaves as in every prior cycle.
	- Edges: ← eq1 *feeds* · ← lr2 *feeds* · ← cy2 *tests*

### ST · The state and the chain as players

- **st1 · Chokepoint modelling** (folds `ST-1`)
	- Claim: What is executed is the intersection of every node's constraint rather than any node's stated preference, so listing each constraint and solving jointly produces the call before the announcement; a focal point is the case where nodes converge on a visible anchor without negotiating.
	- Chain: List each node's binding constraint → Discard the stated policy → Solve for the joint outcome → Trade the gap before the announcement
	- Example: The 2026 optical draft: Innolight at 27 per cent of the market with no Western capacity to replace it, so the executable rule grandfathers installed 800G and bites at 1.6T design-in; three disclosed memory capex plans as a focal point.
	- Breaks: A node acts against its own constraint, which is rare and is itself the datapoint.
	- Edges: → eq1 *feeds* · → st2 *instance* · → st3 *instance*
- **st2 · The political ceiling: cap or duplicate** (folds `ST-2`)
	- Claim: The state does not restore competition inside a layer; it caps the toll (a take-rate limit, interoperability, separation) or duplicates the layer per bloc, and the 'silicon shield' invites duplication rather than protection, so the binding limit on the largest positions is political.
	- Chain: Layer becomes essential and visible → Regulator prices its surface → Bloc duplicates it, one champion each → Indispensability motivates duplication
	- Example: App-store cases resolving into caps and payment mandates; export controls with subsidised regional fabs; an executive calling the product a utility makes the regulator's case.
	- Breaks: The layer is essential but invisible, or the state depends on the owner and protects it as a champion.
	- Edges: → st3 *feeds* · → lr5 *caps* · ← lr3 *feeds* · ← cy6 *feeds* · ← st1 *instance*
- **st3 · Duplication's two results** (folds `ST-3`, `ST-4`)
	- Claim: Subsidised regional duplication dilutes incumbent peak margins for a decade and enriches their tool vendors, while bifurcation creates parallel, non-contestable markets that raise Western leading-edge concentration above what aggregate share shows.
	- Chain: Subsidy builds strategic, high-cost capacity → Qualified base grows faster than demand → Peak margins discounted, tool vendors gain customers → The Chinese stack decouples and is not future Western supply → Western share of the contestable market rises
	- Example: CHIPS Act, EU €43 billion, Rapidus; the leading edge more than 95 per cent Taiwan-physical through 2028; Huawei's Atlas 950DT removes a $40 to 50 billion bucket from the Western chain.
	- Breaks: Subsidised capacity is cancelled (dilution deferred), or controls relax enough for re-entry.
	- Edges: → eq2 *feeds* · ← st2 *feeds* · ← st1 *instance*

### CX · The context layer

- **cx1 · The missing 'why'** (folds `CX-1`)
	- Claim: Corporate systems store the final state of a decision and drop the evidence, policy version and override that made it good; an agent fills that gap with general knowledge, which is hallucination, so readiness is the rate at which the 'why' gets written before decisions are final.
	- Chain: Decision stored as final state → Evidence, policy, override discarded → Agent fills the gap from world-knowledge → Written-before-final cultures produce context as a byproduct
	- Example: '20 per cent discount approved' with no record of why, for whom, or who overrode.
	- Breaks: The 'why' was never recorded, or the decision is genuinely tacit (craft, relationship, liability).
	- Edges: → cx2 *feeds* · → cx3 *feeds* · → cx5 *feeds* · ← ev1 *feeds*
- **cx2 · Three lenses, never averaged** (folds `CX-2`)
	- Claim: Operator (margin trajectory), Vendor (TAM and pricing power) and Moat (durability against 'everyone has the same model') predict different things from different evidence; score each separately, let anti-signals veto, and output a conviction modifier rather than a position.
	- Chain: Which lens applies? → Score each on its own evidence → Anti-signals veto → Conviction modifier, never a position
	- Example: A developer-tools platform scoring Operator and Vendor at once compounds; the Vendor lens on a fab is 'not applicable', not Anti-fit.
	- Breaks: The lens is applied where it does not bite, or the modifier opens a position on its own.
	- Edges: → cx3 *feeds* · ← cx1 *feeds* · ↔ lr1 *mirror*
- **cx3 · Vendor and moat tests** (folds `CX-3`, `CX-4`)
	- Claim: A context vendor wins by being present at the decision and owning the ontology, and context is a moat only if every override feeds back, is proprietary and is current; the test is what cannot be bought with the same model and the same money.
	- Chain: Present at the decision, not queried after → Owns entity meaning and lineage → Overrides written back → Precedent ages out → Vertical early, horizontal if it survives heterogeneity
	- Example: Decision-centric architectures with human-in-the-loop write-back; a firm that logs everything and uses none of it scores zero.
	- Breaks: Context windows become large and cheap (Vendor and Moat weaken, Operator survives), or the corrections are generic.
	- Edges: → cx4 *feeds* · ← cx1 *feeds* · ← cx2 *feeds* · ← bm3 *feeds* · ← lr1 *instance*
- **cx4 · Anti-signals and the sector split** (folds `CX-5`, `CX-6`)
	- Claim: Garbage-in governance, stale precedent and roll-up estates veto a high score, and readiness does not transfer across sectors: code is a native context graph, fab yield is tacit, finance is governance-gated, healthcare is slow but durable, heavy industry is capped.
	- Chain: Inconsistent core definitions scale bias → Acquisitions import definitional chaos → Apply the sector overlay → Split semiconductors: design automatable, fab tacit
	- Example: Financial services carries the highest garbage-in risk; the vault's semiconductor exposure to the theme is indirect, selling the compute.
	- Breaks: The estate is genuinely consolidated, or fab knowledge is serialised.
	- Edges: → ev1 *feeds* · → bm2 *feeds* · ← cx3 *feeds*
- **cx5 · The clocks** (folds `CX-7`, `CX-8`)
	- Claim: The dynamo pattern puts enterprise depth on a decade clock, since organisations must be rebuilt around the capability rather than retrofitted, and service work is enclosed on five unsynchronised clocks (capability, capacity, capital, evidence decay, liability), so demand is a schedule rather than a volume.
	- Chain: Motor available, factory still built around the shaft → Rebuild around workflow: decades → Enterprise: decision rights, liability, change capacity mature slowly → Each service category enclosed when all five clocks run → Risk is repricing speed against financed duration
	- Example: Token growth of 3.5 to 4.5 times in 2027 fading to 2 to 2.5 by 2029 and 2030; the Claude suspension of 12 to 30 June 2026 as a compliance-clock demonstration; open-weight models at 29 per cent of tokens and under 4 per cent of spend.
	- Breaks: Digital-native firms with no shaft to remove; real-time compliance without outages; open-weight spend converging with token share.
	- Edges: → cy6 *feeds* · ← cx1 *feeds*
- **cx6 · Crowding check** (folds `CX-9`)
	- Claim: 'Context is the moat' is going consensus faster than it is validated, so the lens pays only where the market still sees a product story; state the variant perception or stop.
	- Chain: Concept diffuses faster than it validates → Premium enters the multiple → Correct reading, no variant perception → State the variant or stop
	- Example: Developer tools carry the highest readiness scores and the highest crowding.
	- Breaks: A readiness narrative fails elsewhere and reopens the gap, or the concept proves to be marketing and the whole frame retires.
	- Edges: ↔ ev2 *mirror* · ← ev3 *mirror*

### EV · Evidence discipline

- **ev1 · Evidence tiers and anti-signals** (folds `EV-1`, `EV-3`)
	- Claim: Weight evidence by the cost of faking it, revealed behaviour, then structural artifacts, then workforce exhaust, with narrated culture near zero, date every datapoint, and let four observable anti-signals (waterfall sycophancy, unrewarded originators, meetings as input-output, fiefdoms) override a high score.
	- Chain: Proxy comp and open-market buys, costly → Handbooks and org design → Review deltas and alumni flows → Values decks, free → Date each against the price chart → Transitions are the cleanest evidence
	- Example: A comp redesign to ROIC, clustered executive buys, or a founder re-jig graded on calibration (blockers removed, originators promoted, processes re-examined).
	- Breaks: A Tier 1 metric chosen because it is already met, or a transition announced and not executed.
	- Edges: → cx1 *feeds* · → ev3 *feeds* · ← cx4 *feeds*
- **ev2 · Two gates** (folds `EV-2`)
	- Claim: Grade culture only where the industry supplies a feed of mispriced optionalities and the market prices the pipeline at zero or below; otherwise 'great culture, great company' is consensus quality investing, and the market's zero has a rational core since most new-venture pursuit destroys value.
	- Chain: Is there an optionality feed? → Is the pipeline priced at zero or below? → Both: grade conversion capacity → Either fails: grade on economics alone
	- Example: The vault targets only names in 'capital markets psychosis' on this framework.
	- Breaks: The premium goes consensus, or names bought on the lens systematically fail to convert.
	- Edges: ↔ cx6 *mirror*
- **ev3 · Reader contamination** (folds `EV-4`)
	- Claim: A company's reputation is the consensus and a language model's priors are that consensus read back, worst on the most famous names; the lens pays at the gap between reputation and dated organisational reality, in either direction.
	- Chain: Rising price reads as nimble, falling as complacent → The corpus encodes the halo → The model returns consensus as evidence → Require dated, pre-performance evidence → Trade the reputation-reality gap
	- Example: A decaying organisation still wearing its halo (avoid); an improving one still wearing its stigma (long).
	- Breaks: The firm is obscure enough that there is no reputation to contaminate.
	- Edges: → cx6 *mirror* · ← ev1 *feeds*
- **ev4 · One datapoint, one model** (folds `EV-5`)
	- Claim: Shared evidence firing several models manufactures the cross-model agreement the reading protocol uses as its disconfirmation trigger, so each datapoint is cited once at the most specific level, and a note firing nine triggers is usually one insight nine times.
	- Chain: List the datapoint under each fired trigger → Remove the less specific duplicate → Agreement now means independent evidence → Cite fewer models better
	- Example: A written culture fires cx1 for machine-readable context and ev1 for optionality capture, one each and only when both mechanisms are live.
	- Breaks: Two mechanisms are genuinely both in play, which is permitted if the note says so.
	- Edges: → every node *caps*

## Data

The same content as JSON. `folds` are headings in [[Master Mental Models List]]; `chain` steps are in order; `edges` are directed except where `bidirectional` is true; `"to": "*"` means every node.

```json
{
  "meta": {
    "source": "Mental Models/Master Mental Models List.md",
    "version": "2026-09-06",
    "edge_types": {
      "feeds": "source output is target input",
      "tests": "source diagnoses or falsifies target",
      "caps": "source limits target",
      "instance": "target is a specific case of source",
      "mirror": "same test in another direction or domain"
    },
    "load_tiers": {"always_on": ["LR", "BM", "EV"], "semiconductors": ["CY", "EQ"], "state": ["ST"], "ai": ["CX"]}
  },
  "clusters": [
    {"id": "LR", "title": "Layer and rent", "question": "Who collects the toll", "thesis": "Value concentrates in narrow functional layers; a firm paying rent to a layer it does not own is a renter however good its product.", "live": false, "nodes": ["lr1", "lr2", "lr3", "lr4", "lr5"]},
    {"id": "BM", "title": "Bottleneck migration", "question": "Where does scarcity go next", "thesis": "The current constraint's owner is priced and the next is not; the learning curve is an industry property, so the surplus lands on the bottleneck the volume must traverse.", "live": false, "nodes": ["bm1", "bm2", "bm3", "bm4"]},
    {"id": "CY", "title": "Cycle or regime", "question": "Cycle phase or regime change", "thesis": "Classification precedes valuation; misapplying reversion to a compounder is the costliest error and continuation to a cyclical the second.", "live": false, "nodes": ["cy1", "cy2", "cy3", "cy4", "cy5", "cy6"]},
    {"id": "EQ", "title": "The equilibrium hypothesis", "question": "Has the semiconductor game changed", "thesis": "Dated personal theory that the price war's incentives are gone; the adversary is roughly eight DRAM upcycles since 1995, each ending in a 40 to 60 per cent drawdown.", "live": true, "dated": "2026 H1", "nodes": ["eq1", "eq2", "eq3"]},
    {"id": "ST", "title": "The state and the chain as players", "question": "What does each node rationally do", "thesis": "Read constraints, not statements; the qualification gate that delays the entrant protects the incumbent.", "live": false, "nodes": ["st1", "st2", "st3"]},
    {"id": "CX", "title": "The context layer", "question": "Automate, sell context, or defend it", "thesis": "Readiness is organisational before technical; the concept is partly vendor-marketed and tacit judgement is not fully serialisable.", "live": false, "nodes": ["cx1", "cx2", "cx3", "cx4", "cx5", "cx6"]},
    {"id": "EV", "title": "Evidence discipline", "question": "How is organisational evidence weighed", "thesis": "Culture is the most halo-contaminated variable; date every datapoint and let one datapoint fire one model.", "live": false, "nodes": ["ev1", "ev2", "ev3", "ev4"]}
  ],
  "nodes": [
    {"id": "lr1", "cluster": "LR", "title": "Name the layer, name the rent", "folds": ["LR-1", "LR-2"], "claim": "A candidate is graded only after the single function it is traversed by is named and the layer it pays rent to is named; failure at either step makes it a renter or a diversified operator, and the same test run outward finds aggregation, the firm that takes the margin-bearing function and leaves the incumbent the capital.", "chain": ["Name the function traversed", "Name who can squeeze it", "Name whom it squeezes", "Grade only what survives"], "example": "Cloudflare takes AWS's interface economics (R2 at $15 against $923 of egress for ten terabytes) while AWS keeps the datacentres.", "breaks": "The layer below is contestable at grade, so the rent is a competitive price rather than a toll."},
    {"id": "lr2", "cluster": "LR", "title": "Grade-adjusted share", "folds": ["LR-3"], "claim": "In yield- or failure-sensitive markets a share leader with several small rivals is an absolute monopoly once share is measured at the grade the customer's process demands; the three flavours, capacity scarcity, qualification gate and design lock-in, carry three different durations.", "chain": ["Qualification sets the grade", "One vendor clears it", "Reported share blends grades", "Qualified share is the denominator"], "example": "Ajinomoto ABF, KLA inspection, ASML EUV and BESI hybrid bonding at low reported share; TSMC CoWoS as the cycle-dependent flavour; CUDA as lock-in.", "breaks": "A second vendor completes qualification at an anchor customer, visible before share moves."},
    {"id": "lr3", "cluster": "LR", "title": "Insulation and envelopment", "folds": ["LR-4", "LR-5"], "claim": "Durability rests on assets a challenger cannot replicate rather than on winning every round, and breadth across functions disqualifies unless each adjacency traces to one dominated core asset, which is platform envelopment and attracts the political ceiling.", "chain": ["Must the incumbent win the next round?", "If yes, fragile in proportion to the pace of change", "Does each adjacency trace to the core asset?", "If not, conglomeration wearing a platform story"], "example": "Qualified equipment vendors held margin through 2019 and 2020 without out-innovating anyone; hyperscaler managed services trace to the compute fleet.", "breaks": "Open standards or interoperability mandates lower the cost of leaving, or the core layer is itself contestable."},
    {"id": "lr4", "cluster": "LR", "title": "Anchor dependence is binary", "folds": ["LR-7"], "claim": "A non-monopoly leading-edge vendor lives on one or two anchor customers, so losing one is exit rather than concentration risk, and the anchor's motive for keeping the vendor alive is the other half of the same structure.", "chain": ["Capacity built ahead of demand", "Only anchors can qualify it", "Anchor volume is the segment's whole economics", "No diversification path bypasses the anchor"], "example": "Tesla AI6 into Samsung Taylor, $16.5 billion through 2033; Intel 18A needs two or more 14A customers and has none committed.", "breaks": "The vendor is the monopoly at grade, so the concentration runs the other way."},
    {"id": "lr5", "cluster": "LR", "title": "The clean pair", "folds": ["LR-6"], "claim": "Long the toll collector and short the renter priced as if it owned the layer, both legs sharing end demand so that the spread is the rent itself; reflexivity does not repair the renter's dependency, and the pair is found as a by-product of the long work rather than hunted.", "chain": ["Shared end demand nets the unknowns", "Rent is the only separating variable", "A rising renter price repairs nothing", "Express small, in puts where volatility permits"], "example": "A model wrapper priced on the model's economics; an accelerator designer priced without its packaging and memory dependencies.", "breaks": "The renter integrates into the layer, or end demand diverges between the legs."},
    {"id": "bm1", "cluster": "BM", "title": "Two conditions, one a choice", "folds": ["BM-1"], "claim": "A bottleneck reprices only when demand outruns supply and supply stays inelastic, and inelasticity is as often an oligopolist's decision not to build as a physical limit, which a capacity model built from announced capex cannot see; the location moves every cycle.", "chain": ["Demand outruns supply", "Suppliers stay conservative or choose not to build", "Rent accrues to the constraint's owner", "Relief exposes the next constraint"], "example": "Logic wafers 2021, CoWoS 2024, HBM4 and advanced packaging 2026 to 2027, energised watts thereafter.", "breaks": "A supplier breaks ranks and builds into the shortage, the capital-cycle base rate."},
    {"id": "bm2", "cluster": "BM", "title": "Relocation triggers", "folds": ["BM-2", "BM-3"], "claim": "An architecture transition and the end of a scaling regime both move scarcity to the layer the new system stresses hardest, on a path set by physics and readable one to two years before it is priced; source and destination are reclassified together.", "chain": ["New architecture or slowed node cadence", "A different component binds", "Its vendors qualify a year or two before revenue", "Source rerates down as destination rerates up"], "example": "Chiplets moved scarcity to packaging; HBM test time 6h to 10h to 14 to 18h per stack as front-end cadence slowed to roughly three years per node.", "breaks": "The transition slips or is skipped, or the newly stressed layer has slack capacity."},
    {"id": "bm3", "cluster": "BM", "title": "The binding-step test", "folds": ["BM-4"], "claim": "A speedup earns rent only on the share of the customer's workflow it touches, so that share is named before any benchmark is credited; the end-to-end gain is 1 / ((1 − s) + s/k), and a step that is 10 per cent of the workflow caps at 1.11 times.", "chain": ["s = share touched, k = step speedup", "Workflow gain bounded by the untouched share", "Vendors quote k, buyers pay for the bound", "Purchase orders follow end-to-end time"], "example": "Cerebras at 27.8 times decode speed: 7.6 times at 90 per cent share, 1.9 at 50, 1.1 at 10; a quantum step 100 times faster on 1 per cent of processing moves nothing.", "breaks": "The step dominates the workflow (interactive coding), or the speedup changes the workflow itself, the Jevons case."},
    {"id": "bm4", "cluster": "BM", "title": "Where the surplus lands", "folds": ["BM-5"], "claim": "When AI makes design nearly free the rent moves to the step that must absorb the volume, which in biology is measurement; Eroom's Law, drugs per research dollar falling for seventy years, is the base rate the bull case must beat.", "chain": ["Design, Make, Test, Learn", "Design commoditises in months", "Test binds on instruments few can build", "Surplus to NMR, mass spectrometry, consumables"], "example": "Ten to fifteen years and over $1 billion per drug; nine of ten fail in trials; Evo's 16 working designs of 285; Bruker NMR and Thermo mass spectrometry.", "breaks": "Measurement itself commoditises (cloud labs at scale), or the Eroom series inflects for reasons unconnected to AI."},
    {"id": "cy1", "cluster": "CY", "title": "Classify, then watch for the flip", "folds": ["CY-1", "CY-2"], "claim": "Compounder, true cyclical or the misread semi-cyclical middle is a claim about what sets the trough, and any dated event that changes the trough-setter (a qualification won or lost, a commodity-tier consolidation) flips the category and, on a lag, the multiple.", "chain": ["What sets the trough: qualified base, cash cost, or a gated floor in a cyclical market?", "The market prices the middle as cyclical at the trough and compounder at the peak", "A qualification event changes the trough-setter", "The multiple follows on a lag"], "example": "SK Hynix upgraded after the 2023 HBM position; Intel downgraded 2018 to 2024; Samsung Foundry after the HBM3 loss; selling Nvidia in 2017 and chasing SanDisk at peaks are the same error.", "breaks": "The trigger is announced but never executed, or the market has already priced it."},
    {"id": "cy2", "cluster": "CY", "title": "Decompose cycle from structure", "folds": ["CY-3"], "claim": "Every move carries a cyclical and a structural component at once, and 'memory is dead' in 2019 and 'AI demand is forever' in 2025 are the same error with opposite signs; size to the structural share only.", "chain": ["Does the segment's history support reversion?", "Where on the S-curve does it sit?", "The second disciplines the first", "Split the move and size the structural share"], "example": "In 2026 the structural HBM story must not extend holding periods on commodity DRAM and NAND, which behave as in every prior cycle.", "breaks": "The decomposition is made and then ignored in sizing."},
    {"id": "cy3", "cluster": "CY", "title": "Floors rise at qualification gates", "folds": ["CY-4"], "claim": "Where new supply must be qualified before a customer can use it, downcycle margin compression is shallower than the industrial template and trough margins can exceed the prior peak, because capacity arrives unqualified and the next upcycle begins before validation completes.", "chain": ["Capacity arrives unqualified", "No competitor at grade until validation completes", "Leader holds price on lower volume", "Next upcycle starts first"], "example": "Applied Materials and Lam Research 2019 and 2020 trough margins above their prior-cycle peaks.", "breaks": "A second supplier completes qualification during the downcycle."},
    {"id": "cy4", "cluster": "CY", "title": "Read the phase", "folds": ["CY-6", "CY-7"], "claim": "Units against price gives the phase and its second derivative the bottom; inventory unwinds spot-first with the sell-side turn one to two quarters late; supply lags demand eighteen to thirty months at every node transition, and equipment orders are not a demand signal.", "chain": ["Units and prices both up is shortage, both down is capitulation", "Prices firm while units still fall: the bottom", "Spot leads contract by one to two quarters, the sell side by one to two more", "Capacity ordered in a panic lands eighteen to thirty months later"], "example": "The contract-price second derivative peaked in the first quarter of 2026 (increments of 90 to 95 per cent falling to 58 to 63); that June SK Hynix fell 23 per cent and Micron went from 11 to 7 times forward in two weeks.", "breaks": "Contracted pricing replaces spot and the spot signal loses its lead."},
    {"id": "cy5", "cluster": "CY", "title": "The tech-curve race", "folds": ["CY-5"], "claim": "A supply addition is also a technology-generation decision; disciplined firms are outrun by upgraders and over-upgraders go bankrupt, so capacity plus upgrade calibrated to committed demand is the rare signature that separates the durable operator.", "chain": ["A new generation reprices every existing fab", "Add old capacity: undercut at the turn", "Add new capacity into a failed forecast: highest fixed cost into the trough", "Calibrate both to anchor commitments"], "example": "TSMC against Samsung Foundry and Intel Foundry on the same node race.", "breaks": "The curve flattens, or the foundry model removes the race from the product vendor."},
    {"id": "cy6", "cluster": "CY", "title": "Perez per tranche", "folds": ["CY-8"], "claim": "Installation against deployment is read per tranche of capital rather than per era; the correction lands on capacity funded by debt, SPVs, prepays and circular finance while cash-funded tranches keep building, so a build can be functionally underbuilt and financially overbuilt at once.", "chain": ["Who funds the increment?", "Below cost of capital plus debt or circular finance: financial capital", "Above cost on flat intensity plus operating cashflow: production capital", "Correction concentrates in the leveraged tranches"], "example": "OpenAI's roughly $1.4 trillion of commitments against $25 to 30 billion of revenue; tranches A and B at 55 to 60 per cent of spend are cash-funded, C and D are the fragile third.", "breaks": "Every tranche races to the financing ceiling at once, or the cash-funded tranches stop earning above cost."},
    {"id": "eq1", "cluster": "EQ", "title": "Five mechanisms ended the price war", "folds": ["EQ-1"], "claim": "Consolidation removed the last competitor to annihilate, contracts replaced spot, fab and power caps removed the need to sprint, the foundry model broke the volume-to-node link, and customers now fund the second source, so neither leader nor laggard wants to move on price.", "chain": ["No last competitor to annihilate", "Contracts replace spot", "Volume capped by fabs, power, permits", "Foundry breaks the volume-to-node link", "Customers fund the laggard", "Neither side moves on price"], "example": "AMD in GPUs and Marvell in switches as customer-funded second sources; the 2002 to 2007 DOJ pleas as the antitrust precedent.", "breaks": "A player chooses share over price, a fourth entrant scales (CXMT), or a customer drops its second source."},
    {"id": "eq2", "cluster": "EQ", "title": "WFE floors ratchet up", "folds": ["EQ-2"], "claim": "More process steps per node, more customers through regional duplication and higher capital intensity per wafer raise every equipment trough above the last, so WFE earns an industrial-monopoly multiple rather than a capital-goods one.", "chain": ["Gate-all-around needs more layers than FinFET", "Duplication adds qualified customers", "Fab cost up 30 to 40 per cent per node", "Each trough above the last"], "example": "Applied Materials and Lam Research 2019 and 2020 troughs above prior peaks; TransDigm-style multiples as the comparison.", "breaks": "A node transition adds no steps, or a regional fab is cancelled."},
    {"id": "eq3", "cluster": "EQ", "title": "DRAM winner-take-most and the Evergreen Reset", "folds": ["EQ-3"], "claim": "Contracted HBM converts the qualified leader into a semi-cyclical, technology deltas produce winner-take-most with a customer-funded second source, best-of-breed DRAM re-rates from 7 to 10 times toward 15 to 25, and the trough level has permanently reset rather than merely deepened its upswing.", "chain": ["HBM under long-term agreements", "Qualification gate gives real pricing power", "Yield and speed deltas", "Leader takes most, second source persists", "Trough resets"], "example": "SK Hynix at roughly 70 per cent of Nvidia's HBM volume in the Rubin generation; the pre-registered test is two quarters of flat or rising HBM ASP while a vendor loses five points of share, first window Q3 to Q4 2026.", "breaks": "The diagnostic fails, Samsung's Rubin allocation exceeds 35 per cent, or the commodity book behaves as in every prior cycle."},
    {"id": "st1", "cluster": "ST", "title": "Chokepoint modelling", "folds": ["ST-1"], "claim": "What is executed is the intersection of every node's constraint rather than any node's stated preference, so listing each constraint and solving jointly produces the call before the announcement; a focal point is the case where nodes converge on a visible anchor without negotiating.", "chain": ["List each node's binding constraint", "Discard the stated policy", "Solve for the joint outcome", "Trade the gap before the announcement"], "example": "The 2026 optical draft: Innolight at 27 per cent of the market with no Western capacity to replace it, so the executable rule grandfathers installed 800G and bites at 1.6T design-in; three disclosed memory capex plans as a focal point.", "breaks": "A node acts against its own constraint, which is rare and is itself the datapoint."},
    {"id": "st2", "cluster": "ST", "title": "The political ceiling: cap or duplicate", "folds": ["ST-2"], "claim": "The state does not restore competition inside a layer; it caps the toll (a take-rate limit, interoperability, separation) or duplicates the layer per bloc, and the 'silicon shield' invites duplication rather than protection, so the binding limit on the largest positions is political.", "chain": ["Layer becomes essential and visible", "Regulator prices its surface", "Bloc duplicates it, one champion each", "Indispensability motivates duplication"], "example": "App-store cases resolving into caps and payment mandates; export controls with subsidised regional fabs; an executive calling the product a utility makes the regulator's case.", "breaks": "The layer is essential but invisible, or the state depends on the owner and protects it as a champion."},
    {"id": "st3", "cluster": "ST", "title": "Duplication's two results", "folds": ["ST-3", "ST-4"], "claim": "Subsidised regional duplication dilutes incumbent peak margins for a decade and enriches their tool vendors, while bifurcation creates parallel, non-contestable markets that raise Western leading-edge concentration above what aggregate share shows.", "chain": ["Subsidy builds strategic, high-cost capacity", "Qualified base grows faster than demand", "Peak margins discounted, tool vendors gain customers", "The Chinese stack decouples and is not future Western supply", "Western share of the contestable market rises"], "example": "CHIPS Act, EU €43 billion, Rapidus; the leading edge more than 95 per cent Taiwan-physical through 2028; Huawei's Atlas 950DT removes a $40 to 50 billion bucket from the Western chain.", "breaks": "Subsidised capacity is cancelled (dilution deferred), or controls relax enough for re-entry."},
    {"id": "cx1", "cluster": "CX", "title": "The missing 'why'", "folds": ["CX-1"], "claim": "Corporate systems store the final state of a decision and drop the evidence, policy version and override that made it good; an agent fills that gap with general knowledge, which is hallucination, so readiness is the rate at which the 'why' gets written before decisions are final.", "chain": ["Decision stored as final state", "Evidence, policy, override discarded", "Agent fills the gap from world-knowledge", "Written-before-final cultures produce context as a byproduct"], "example": "'20 per cent discount approved' with no record of why, for whom, or who overrode.", "breaks": "The 'why' was never recorded, or the decision is genuinely tacit (craft, relationship, liability)."},
    {"id": "cx2", "cluster": "CX", "title": "Three lenses, never averaged", "folds": ["CX-2"], "claim": "Operator (margin trajectory), Vendor (TAM and pricing power) and Moat (durability against 'everyone has the same model') predict different things from different evidence; score each separately, let anti-signals veto, and output a conviction modifier rather than a position.", "chain": ["Which lens applies?", "Score each on its own evidence", "Anti-signals veto", "Conviction modifier, never a position"], "example": "A developer-tools platform scoring Operator and Vendor at once compounds; the Vendor lens on a fab is 'not applicable', not Anti-fit.", "breaks": "The lens is applied where it does not bite, or the modifier opens a position on its own."},
    {"id": "cx3", "cluster": "CX", "title": "Vendor and moat tests", "folds": ["CX-3", "CX-4"], "claim": "A context vendor wins by being present at the decision and owning the ontology, and context is a moat only if every override feeds back, is proprietary and is current; the test is what cannot be bought with the same model and the same money.", "chain": ["Present at the decision, not queried after", "Owns entity meaning and lineage", "Overrides written back", "Precedent ages out", "Vertical early, horizontal if it survives heterogeneity"], "example": "Decision-centric architectures with human-in-the-loop write-back; a firm that logs everything and uses none of it scores zero.", "breaks": "Context windows become large and cheap (Vendor and Moat weaken, Operator survives), or the corrections are generic."},
    {"id": "cx4", "cluster": "CX", "title": "Anti-signals and the sector split", "folds": ["CX-5", "CX-6"], "claim": "Garbage-in governance, stale precedent and roll-up estates veto a high score, and readiness does not transfer across sectors: code is a native context graph, fab yield is tacit, finance is governance-gated, healthcare is slow but durable, heavy industry is capped.", "chain": ["Inconsistent core definitions scale bias", "Acquisitions import definitional chaos", "Apply the sector overlay", "Split semiconductors: design automatable, fab tacit"], "example": "Financial services carries the highest garbage-in risk; the vault's semiconductor exposure to the theme is indirect, selling the compute.", "breaks": "The estate is genuinely consolidated, or fab knowledge is serialised."},
    {"id": "cx5", "cluster": "CX", "title": "The clocks", "folds": ["CX-7", "CX-8"], "claim": "The dynamo pattern puts enterprise depth on a decade clock, since organisations must be rebuilt around the capability rather than retrofitted, and service work is enclosed on five unsynchronised clocks (capability, capacity, capital, evidence decay, liability), so demand is a schedule rather than a volume.", "chain": ["Motor available, factory still built around the shaft", "Rebuild around workflow: decades", "Enterprise: decision rights, liability, change capacity mature slowly", "Each service category enclosed when all five clocks run", "Risk is repricing speed against financed duration"], "example": "Token growth of 3.5 to 4.5 times in 2027 fading to 2 to 2.5 by 2029 and 2030; the Claude suspension of 12 to 30 June 2026 as a compliance-clock demonstration; open-weight models at 29 per cent of tokens and under 4 per cent of spend.", "breaks": "Digital-native firms with no shaft to remove; real-time compliance without outages; open-weight spend converging with token share."},
    {"id": "cx6", "cluster": "CX", "title": "Crowding check", "folds": ["CX-9"], "claim": "'Context is the moat' is going consensus faster than it is validated, so the lens pays only where the market still sees a product story; state the variant perception or stop.", "chain": ["Concept diffuses faster than it validates", "Premium enters the multiple", "Correct reading, no variant perception", "State the variant or stop"], "example": "Developer tools carry the highest readiness scores and the highest crowding.", "breaks": "A readiness narrative fails elsewhere and reopens the gap, or the concept proves to be marketing and the whole frame retires."},
    {"id": "ev1", "cluster": "EV", "title": "Evidence tiers and anti-signals", "folds": ["EV-1", "EV-3"], "claim": "Weight evidence by the cost of faking it, revealed behaviour, then structural artifacts, then workforce exhaust, with narrated culture near zero, date every datapoint, and let four observable anti-signals (waterfall sycophancy, unrewarded originators, meetings as input-output, fiefdoms) override a high score.", "chain": ["Proxy comp and open-market buys, costly", "Handbooks and org design", "Review deltas and alumni flows", "Values decks, free", "Date each against the price chart", "Transitions are the cleanest evidence"], "example": "A comp redesign to ROIC, clustered executive buys, or a founder re-jig graded on calibration (blockers removed, originators promoted, processes re-examined).", "breaks": "A Tier 1 metric chosen because it is already met, or a transition announced and not executed."},
    {"id": "ev2", "cluster": "EV", "title": "Two gates", "folds": ["EV-2"], "claim": "Grade culture only where the industry supplies a feed of mispriced optionalities and the market prices the pipeline at zero or below; otherwise 'great culture, great company' is consensus quality investing, and the market's zero has a rational core since most new-venture pursuit destroys value.", "chain": ["Is there an optionality feed?", "Is the pipeline priced at zero or below?", "Both: grade conversion capacity", "Either fails: grade on economics alone"], "example": "The vault targets only names in 'capital markets psychosis' on this framework.", "breaks": "The premium goes consensus, or names bought on the lens systematically fail to convert."},
    {"id": "ev3", "cluster": "EV", "title": "Reader contamination", "folds": ["EV-4"], "claim": "A company's reputation is the consensus and a language model's priors are that consensus read back, worst on the most famous names; the lens pays at the gap between reputation and dated organisational reality, in either direction.", "chain": ["Rising price reads as nimble, falling as complacent", "The corpus encodes the halo", "The model returns consensus as evidence", "Require dated, pre-performance evidence", "Trade the reputation-reality gap"], "example": "A decaying organisation still wearing its halo (avoid); an improving one still wearing its stigma (long).", "breaks": "The firm is obscure enough that there is no reputation to contaminate."},
    {"id": "ev4", "cluster": "EV", "title": "One datapoint, one model", "folds": ["EV-5"], "claim": "Shared evidence firing several models manufactures the cross-model agreement the reading protocol uses as its disconfirmation trigger, so each datapoint is cited once at the most specific level, and a note firing nine triggers is usually one insight nine times.", "chain": ["List the datapoint under each fired trigger", "Remove the less specific duplicate", "Agreement now means independent evidence", "Cite fewer models better"], "example": "A written culture fires cx1 for machine-readable context and ev1 for optionality capture, one each and only when both mechanisms are live.", "breaks": "Two mechanisms are genuinely both in play, which is permitted if the note says so."}
  ],
  "edges": [
    {"from": "lr1", "to": "lr2", "type": "tests"}, {"from": "lr1", "to": "lr3", "type": "feeds"}, {"from": "lr1", "to": "lr5", "type": "feeds"}, {"from": "lr1", "to": "cx2", "type": "mirror", "bidirectional": true}, {"from": "lr1", "to": "cx3", "type": "instance"},
    {"from": "lr2", "to": "cy3", "type": "feeds"}, {"from": "lr2", "to": "eq3", "type": "feeds"}, {"from": "lr2", "to": "lr4", "type": "tests"}, {"from": "bm2", "to": "lr2", "type": "tests"},
    {"from": "lr3", "to": "st2", "type": "feeds"},
    {"from": "lr4", "to": "eq1", "type": "feeds"}, {"from": "lr4", "to": "cy1", "type": "feeds"},
    {"from": "st2", "to": "lr5", "type": "caps"},
    {"from": "bm1", "to": "bm2", "type": "feeds"}, {"from": "bm1", "to": "bm3", "type": "instance"}, {"from": "bm1", "to": "bm4", "type": "instance"}, {"from": "bm1", "to": "cy4", "type": "feeds"}, {"from": "bm1", "to": "eq1", "type": "feeds"},
    {"from": "bm2", "to": "cy1", "type": "feeds"}, {"from": "bm2", "to": "cy5", "type": "caps"}, {"from": "cx4", "to": "bm2", "type": "feeds"},
    {"from": "bm3", "to": "cx3", "type": "feeds"}, {"from": "bm3", "to": "bm4", "type": "tests"},
    {"from": "cy1", "to": "cy2", "type": "feeds"}, {"from": "cy4", "to": "cy2", "type": "feeds"}, {"from": "cy2", "to": "eq3", "type": "tests"}, {"from": "cy2", "to": "cy6", "type": "mirror", "bidirectional": true},
    {"from": "cy3", "to": "eq2", "type": "feeds"}, {"from": "cy4", "to": "eq1", "type": "tests"}, {"from": "cy5", "to": "eq1", "type": "feeds"}, {"from": "cy6", "to": "st2", "type": "feeds"}, {"from": "cx5", "to": "cy6", "type": "feeds"},
    {"from": "eq1", "to": "eq2", "type": "feeds"}, {"from": "eq1", "to": "eq3", "type": "feeds"}, {"from": "st1", "to": "eq1", "type": "feeds"},
    {"from": "st1", "to": "st2", "type": "instance"}, {"from": "st1", "to": "st3", "type": "instance"}, {"from": "st2", "to": "st3", "type": "feeds"}, {"from": "st3", "to": "eq2", "type": "feeds"},
    {"from": "cx1", "to": "cx2", "type": "feeds"}, {"from": "cx1", "to": "cx3", "type": "feeds"}, {"from": "cx1", "to": "cx5", "type": "feeds"}, {"from": "ev1", "to": "cx1", "type": "feeds"},
    {"from": "cx2", "to": "cx3", "type": "feeds"}, {"from": "cx3", "to": "cx4", "type": "feeds"}, {"from": "cx4", "to": "ev1", "type": "feeds"},
    {"from": "cx6", "to": "ev2", "type": "mirror", "bidirectional": true}, {"from": "ev3", "to": "cx6", "type": "mirror"},
    {"from": "ev1", "to": "ev3", "type": "feeds"}, {"from": "ev4", "to": "*", "type": "caps"}
  ]
}
```

## Log
- 2026-09-06: Created as the infographic projection of [[Master Mental Models List]]: 41 entries folded into 31 nodes across the same seven clusters, each node with title, claim, mechanism chain, example and 'breaks when', 50 typed edges (feeds, tests, caps, instance, mirror), a three-level zoom spec with a suggested level-0 arrangement and filters, and the same content as a JSON block for a builder. The Master list is the authority where the two disagree.
