---
snapshot_of: "[[Macro & Technology/AI Datacenter Financing Mechanism Design]]"
snapshot_date: 2026-11-13
snapshot_trigger: sync
snapshot_batch: sync-2026-11-13-170111
publish: false
date: 2026-08-15
tags: [macro, technology, ai-capex, datacenters, financing, credit, SPV, vendor-financing, prepayments, NVDA, AVGO, META, ORCL, CRWV, NBIS]
status: active
source: vault synthesis (2026-08-15) — Superposition AI-factory underwriting Part 2 (Aug-11), Shanaka "Clocks on One Building" Hyperion/El Paso reconstruction (Aug-8), NVDA $500B platform MOUs + Stratechery 1873 overlay (Aug-12), Theseus/Anthropic/Macquarie/GIC (Aug-12), Temple 8 (Aug-14), TSPA ODM working-capital tranche (Aug-14), Rubin fleet-economics prepay math (Aug-5); cross-referenced against [[Macro & Technology/Sustainability of AI Capex]], [[Theses/META - Meta]], [[Theses/NVDA - Nvidia]], [[Theses/AVGO - Broadcom]], [[Theses/CRWV - CoreWeave]], [[Theses/NBIS - Nebius Group]], [[Theses/ORCL - Oracle Corporation]]
---

# AI Datacenter Financing Mechanism Design

Every live AI-factory financing is one machine with three interchangeable parts: a **revenue underwriting** (whose cash flow services the debt), a **residual claim** (who owns the box when the contract ends or the tenant leaves), and a **loss waterfall** (who pays, in what order, when both fail together). The template names in the press (SPV, JV, DDTL, prepay, vendor backstop, financing platform) are permutations of where those three parts sit. This note is the deal-level mechanism manual: how each structure works, what each party buys and sells, and the permutation grid across templates. The macro layer (how much leverage exists (~$0.8–1.1T complex debt-like claims incl. ~$200–350B of SPV/vendor-finance/prepay structures), tranche funding mix, the race-to-the-financing-ceiling game, historical cycle analogs) lives in [[Macro & Technology/Sustainability of AI Capex]] §XI and is not repeated here.

## Why structures proliferate now

**Nvidia backstop universe (SemiAnalysis, Sep 2026):** Disclosed gross OBS guarantees jumped ~$184B→~$530B (supply/capacity ~$279B, LPS/guarantees ~$108.5B, AICP ~$36B, lease reassignment ~$20B). The mechanism manufactures alternative investment-grade-like credit anchors so Neoclouds/Neolabs can raise without the four Gigascalers — asymmetric payoff (GPU sale + revenue share above floor vs floors keeping operators solvent). Obligation-efficiency favors residual-value (~$9.4B/GW) and LPS over AICP (~$59B/GW). Binding risk named is leadership loss to competing chips hitting both sides of coverage, not a cyclical air pocket alone. Cross-check ORCL RPO-quality and DoD Fluidstack creditor colour from Semi Doped 11 Sep. *(propagated 2026-09-17)*

The marginal capex dollar crossed from cash flow to structure in mid-2026: hyperscaler IG issuance ran $194B YTD to Jul-7 vs $108B in all of 2025, interest cover compressed <2x from ~5x in February, and 86% of those bonds trade wider than issue; Alphabet's Q2 was the first quarterly crossover ($44.9B capex vs $39.1B OCF); Oracle's FY26 FCF was ~-$24B; Meta's Q2 FCF fell to $784M against $349.31B of non-cancellable commitments and $278.99B of leases not yet commenced. 2026 AI-related debt issuance projects to ~$570B against ~$850B of DC capex. When internal funding caps out, every incremental structure is engineered to do some weighting of three jobs:

| Job | What it buys | Who pays for it |
|---|---|---|
| **Balance-sheet relief** | Rating preservation, capex→opex conversion, VIE deconsolidation | Sponsor pays a spread + writes residual-value support |
| **Risk transfer** | Moves utilization / counterparty / residual risk to whoever prices it cheapest | Lender/insurer AUM absorbs tail; sponsor keeps first loss via guarantee |
| **Demand enablement** | Vendor financing that lets under-capitalized customers keep buying | Vendor descends its own loss waterfall (margin defense dressed as credit support) |

Every template below is a different mix of the three. Reading a deal = identifying the mix.

## The underwriting frame every structure must answer

From [[Research/2026-08-11 - NVDA Superposition AI Factory Underwriting - deep-dive]], the credit grammar underneath all templates:

**Two sequential questions.** Performing state: does CFADS (contract/lease/merchant revenue − power − opex − maintenance − taxes − required reinvestment) cover scheduled debt service (DSCR), under normal and stressed conditions? Default state: what is *net* recovery after downtime, dismantling, transport, porting, requalification, legal enforcement, and price discounts, and who absorbs first loss? Heuristic EL = PD × LGD × EAD, with the AI-specific pathology that the three are **correlated**: one AI-demand shock simultaneously raises customer PD, cuts rack remarketing value (LGD), and lands when EAD is highest (just after rapid deployment).

**Two ideal underwriting poles, one connective layer.** No live deal is a pure type:

| Pole | Performing-state assumption | Default-state assumption | What still must be underwritten |
|---|---|---|---|
| **Fungibility / residual-value** (NVDA public framing) | Factory reassignable to other customers/workloads | Re-lease or sale reduces loss severity | Paying customers *now*; CFADS before anyone leaves |
| **Offtake / contracted-cash-flow** (AVGO XPV framing) | Current customer stays obligated long-term | Debt service continues without immediate replacement buyer | Collateral value *after* customer default; termination and acceptance terms |

Between them sits the **credit-support layer** (guarantees, backstops, escrow, lease assumption, residual-value support), which allocates the interval between contract failure and asset recovery. Rather than a third underwriting type, it is what turns ideal types into signable paper, and it is where the interesting design choices live.

**Four-layer asset map** (why "GPU collateral" is the wrong unit): (1) site-fixed: land, shell, interconnection, substations, cooling; long life, one power market; (2) movable equipment: accelerators, servers, racks; relocatable only with destination power/cooling/networking + requalification; (3) intangible operating layer: licenses, monitoring, certifications, operator; title can transfer without the rights to run the box; (4) contract & credit-support layer: the legal layer that converts 1–3 into CFADS and into a loss waterfall. Each template finances a *different subset* of these layers, which is the first permutation axis.

**Redeployability is three nested tests, not one**: technical versatility (can run many models) → operational redeployability (moves without excessive downtime/requalification/capex) → **bankable redeployability** (returns to a *billable* state within bounded time and cost, proceeds material to lender recovery). Vendor marketing occupies the first test; loan pricing requires the third; no downturn print yet exists for any of them.

## The waterfall grammar

Standard project-finance priority of payments, which the live AI paper adapts:

1. Project revenue (lease / take-or-pay / merchant) →
2. Power + opex + maintenance →
3. Senior debt service (interest + scheduled amortization) →
4. Reserve accounts / covenant tests (DSCR triggers, cash traps) →
5. Mezzanine / subordinated →
6. Equity distributions.

The **loss waterfall** runs the other direction on default: equity → credit-support layer per its written triggers (RVG shortfall payment, vendor backstop, lease assumption) → subordinated/unsecured → senior. What is confirmed in live AI paper: Beignet sized to **1.12× DSCR flat through maturity** (S&P); CRWV DDTL covenants at **1.15–1.20× DSCR** with amortization *inside* the contract term. What is not disclosed anywhere yet: reserve mechanics, cash-trap triggers, lien priority among platform participants (Apollo vs banks vs Blackstone vs Broadcom in XPV is explicitly undisclosed), claim/cure procedures, and commencement-of-pay vs completion terms. The waterfall everyone is pricing (first loss vs last loss when PD and LGD move together) is exactly the part with no public print.

## Template catalog

### T1 — Hyperscaler corporate balance sheet

No SPV; the "waterfall" is the corporate capital structure. MSFT/GOOGL/AMZN/META fund from OCF + IG bonds + finance/operating leases; Google added an $85B equity raise (incl. $10B Berkshire). Cheapest capital in the complex, zero structural risk transfer: utilization, residual, and counterparty risk all stay on the franchise, absorbed by ads/search/cloud incumbency cash flow. The constraint is ratings math, not project math, which is why the crossover (capex > OCF from Q3 2026) pushes the marginal dollar into T2–T6. Meta's disclosure shows the migration in one balance sheet: $784M quarterly FCF, yet $349.31B commitments + $278.99B uncommenced leases + ~$68B July leases + $46.03B Louisiana maximum-exposure perimeter: the burden is dated, not instantaneous, and increasingly not on the GAAP balance sheet at all.

### T2 — Site-layer SPV JV: short lease + declining residual-value guarantee (the Hyperion template)

The hyperscaler off-balance-sheet workhorse, reconstructed in [[Research/2026-08-08 - META Shanaka Clocks on One Building DC Finance - deep-dive]]:

**Structure**: External capital owns 80% of a project SPV (Blue Owl at Hyperion, ~$27B; BlackRock-managed funds at El Paso, ~$14B/1GW), hyperscaler keeps 20%, constructs, and occupies 100%. SPV issues amortizing notes (Beignet Investor LLC, ~$27.3B due May 2049, S&P A+, one notch below Meta's AA−). Tenant signs a **4-year initial lease** with options to 20 years, plus a **declining residual-value guarantee** (~$28B threshold at Hyperion) running the first 16 operating years: if the tenant walks and a marketed sale clears below the contractual floor, tenant pays the shortfall (conditions-precedent, not automatic on departure).

**The design trick is the duration stack**: 4-year lease / 20-year options / 16-year RVG / 23-year debt. The RVG is the bridge instrument that converts a 4-year lease into 25-year A+ debt capacity: S&P rates the *guarantee-plus-forced-sale-process* (sized to 1.12× DSCR, sale must start promptly, guarantee proceeds on a short timetable), not campus liquidity. Flagged rating weakness: no direct asset pledge.

**The consolidation trick is a control sacrifice**: Meta fails the VIE primary-beneficiary test because it gave up power over remarketing, successor negotiation, and property sale, the activities most significant to SPV economics. Surrendering remarketing control is the deconsolidation mechanism. Recognized investment $2.92B vs $46.03B maximum exposure.

**Loss waterfall on non-renewal**: noteholders → made whole by RVG before market-clearing value is discovered; tenant → holds the gap to the declining floor; SPV equity → holds unsupported residual above the floor. Nobody holds a price: a public search 2015–Aug 2026 found zero qualifying prints of a vacated single-tenant >100MW hyperscale campus sold at arm's length (Cyxtera was multi-tenant colo; King Mountain was BTM bitcoin; Core Scientific→CRWV was powered-site conversion). The template's four clocks (credit recovery, accounting control, physical succession, workload continuity) are four different outcomes that cannot substitute; first renewal cluster ~2033 is when the first clock can strike.

**The template now has a curve** (web pass, Aug-15): Beignet priced 2025-10-16 at **6.581%** (Pimco anchored ~$18B, BlackRock >$3B); the El Paso twin priced Aug-2026 as [Sopaipilla Investor LLC](https://www.ifre.com/bonds/2462406/priced-sopaipilla-investor-llc-us-12547235000-22.3yr-at-t287.5bp): **$12.547B amortizing notes due Nov-2048 at 7.534% / T+287.5bp, S&P A+**, ~40bp of spread wider than Hyperion ten months earlier, on reported soft demand with no tightening from price talk. Identical structure, identical rating, wider print: the first hard evidence the SPV curve reprices as supply arrives. El Paso equity mechanics: the BlackRock side includes GIP and HPS; Meta contributes land + construction-in-progress (~$2.3B) against ~$4.9B of consortium cash and takes a **~$1B one-time distribution at close**: the sponsor monetizes development margin at signing, before first rent.

**Why the sponsor pays up: the T1-vs-T2 calculus.** T2 is *more expensive money* than T1: the SPV borrows at A+, one notch below the tenant's own AA−, at 6.581%/7.534%, 80% of equity economics go to the partner, and in the renewal state (20 years of rent covering 1.12× DSCR plus partner equity returns) T2 costs more in total than self-funding. Nobody pays a premium to hide leverage that is disclosed in their own 10-Q ($46.03B maximum exposure, printed). The premium buys four goods, ranked:

1. **Debt-capacity preservation + investor-pool arbitrage**: project paper taps insurance/annuity AUM for 20yr+ amortizing A+ credit (Pimco anchored ~$18B of Beignet) without supply-pressuring the corporate unsecured curve or consuming capacity that also backs buybacks, M&A, and the next AI round. Binding as the complex crosses capex>OCF and corporate cover compresses <2x.
2. **Reported-number shaping**: the 80% never enters capex guidance; expense arrives as rent at lease commencement (2029) rather than as D&A into the 2028 wave ($170B→$260–300B); the 4-year initial term minimizes the lease liability booked at commencement (PV of 4 years, not 20). In a sell-the-guide tape (Alphabet −7% on a capex *raise*) the label is a stock-price variable.
3. **The 2033 walk option, the real risk transfer**: non-renewal caps the tenant at the declining-RVG shortfall after a marketed sale, versus owning 100% of a possibly-stranded campus for 25 years under T1. An option premium paid via above-self-funding rent: full freight in the good state, capped exposure in the bad state.
4. **Capital velocity + development-margin recycling**: 80% partner equity lets one sponsor dollar seed five campuses' 20% slices instead of one campus outright; El Paso monetized at signing (~$2.3B land+CIP in, ~$1B distribution out). Required to run the [G-4] race past internal funding without corporate-debt tripwires.

Off-balance-sheet treatment is the weakest leg, not the point: post-Enron consolidation rules force a real control sacrifice (deconsolidation obtains only because the tenant genuinely surrendered remarketing / successor-negotiation / property-sale power) and the exposure is disclosed regardless. The accounting outcome protects only against mechanical consumers: leverage screens, covenant math, headline capex guidance [G-1]. Disconfirm to carry [G-13]: the sponsor bought a 4-year exit on a 25-year asset, a revealed confidence interval on its own AI-asset-duration conviction, and the market has started charging for the structure (Sopaipilla ~40bp wider, no tightening from talk). If the third campus prints wider still, the optics premium is competing away and T2 converges back to plain cost of funds.

### T3 — GPU-collateralized delayed-draw term loan (the CoreWeave template)

**Structure**: SPV holds GPUs + assigned customer contracts; lender commits a delayed-draw facility that funds as racks deploy (EAD path matches deployment); amortization is front-loaded *inside* the anchor contract term; DSCR covenant 1.15–1.20×. [[Theses/CRWV - CoreWeave]] DDTL 4.0 (closed Mar-31): **$8.5B, first investment-grade-rated GPU-collateral facility (Moody's A3 / DBRS A-low), fixed ~5.9% / floating SOFR+225, matures Mar-2032, non-recourse**; collateral is a single SPV (CoreWeave Compute Acquisition Co. VIII) holding the fleet plus one IG customer contract (reported as Meta backlog), Blackstone Credit & Insurance anchor.

**Mechanism**: the IG rating is manufactured from the *contract*, not the asset: take-or-pay from OpenAI ($22.4B through May 2031) and Meta ($14B+) makes the paper a secured corporate exposure to the offtaker with GPU salvage as secondary. Collateral is valued at contracted/acquisition-cost rates during the term; at the **amortization cliff** the residual is whatever re-rent the market gives. The capital structure prices this split explicitly: ~5.9% senior contract-backed vs **9.625% unsecured notes** funding the residual claim, the 370bp gap is the market's live quote on GPU residual risk. The stack compounds quarterly (web pass, Aug-15): [DDTL 5.0 ($3.1B, May-18)](https://investors.coreweave.com/news/news-details/2026/CoreWeave-Closes-3-1-Billion-Loan-Facility-Expanding-Access-to-Public-Markets-for-GPU-Backed-Financing/default.aspx) and continued draws took total principal debt from $25.15B (Mar-31) to **~$35.6B at Jun-30** with $10B undrawn; a further [$2.6B JPMorgan/MUFG facility closed Aug-10](https://www.businesswire.com/news/home/20260810690198/en/CoreWeave-Closes-$2.6-Billion-Loan-Facility-Expanding-Financing-Flexibility-for-AI-Infrastructure) (due 2031, reported SOFR+550, oversubscribed). Q2 net interest $640M ≈ **24.9% of $2.575B revenue**, still pinned to the 20–25% historical vendor-finance break line ($6.07B of 2026-scheduled principal per the Q1 10-Q; Q2 schedule not yet surfaced). One issuer now quotes a full credit curve: SOFR+225 (A3, contract-backed) → SOFR+550 (Aug-10 marginal facility, unrated) → 9.625% unsecured, a 325bp step between the contract-wrapped and marginal GPU paper. Backlog $104B at Jun-30, ~$129B including >$25B of early-Q3 signings; top-three revenue concentration 36%/26%/10%. The CRWV thesis Mental Models log carries the systemic point: **~$120B of sector AI debt has moved off-books via SPVs**; reported leverage understates the complex.

### T4 — Customer prepayment / customer-as-lender (the Nebius–Oracle template)

**Structure**: the customer finances the vendor's capex, positionally senior to every external lender because the cash arrives *before* the asset exists. Variants: cash prepay ([[Theses/NBIS - Nebius Group]]: Microsoft ~$7B upfront on a ~$17.4–19.4B deal, ~40% upfront, ~$51K/GPU ≈ 28% of Vera Rubin per-GPU capex of $183K; Meta $27B = $12B dedicated + $15B flexible); in-kind prepay ([[Theses/ORCL - Oracle Corporation]]: **$75B of the $638B RPO is customer-prepaid or customer-supplied GPUs**; Oracle's FY27 plan nets $20–25B of customer prepays from $90–95B gross capex); deposits-against-shipments in the component chain (AXT–Lumentum $87M InP deposits, the late-2000s solar-polysilicon shape); and power-side queue prepays (10–15% behind-the-meter deposits now standard to hold interconnection slots).

**Mechanism and price**: from [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]], prepay value to the operator is PV = q·TCV + (1−q)·TCV·A(r,60); a 40% upfront lifts 5-year contract PV ~8% at an 8% discount rate: the customer is selling the operator ~8 points of PV in exchange for capacity priority and price. What the customer buys back is delivery risk: a prepay claim in operator insolvency is trade-credit-shaped (unsecured unless escrowed; Meta's $10.80B restricted MMFs under infrastructure purchase-agreement escrow shows the mitigation form). What the operator buys is escape from T3: NBIS Insight #5 treats prepay/contract-secured funding as the anti-DDTL, offtake underwriting with **no residual-value put written on the box**, and the thesis carries → CLOSE if capex migrates to primarily GPU-collateralized debt. Prepay share of new deals is therefore a *structure-quality* signal, not just a funding line. NBIS's Q2 (Aug-12) turned the template into an operating model: **>70% of new deals carry upfront payments, >$9B of 2026 prepayments expected, offsetting 50–60% of related capex**, target funding mix ~60% prepay / 40% equity+debt across a raised 5GW contracted-power target, and the Microsoft upfronts ($6.96B) are **milestone-gated to deployment/availability rather than lump-sum at signing**: the customer writes its completion-risk protection into the prepay schedule itself, T4's native answer to underwriting criterion #1. The residual above prepay is corporate paper, not T3: on 24 Aug 2026 NBIS closed $5.75B of convertible notes (0.50% due 2030 at $313.46, 4.50% due 2034 at $324.65; 40–45% premia) plus a negotiated exchange of its 2029 notes into shares, taking 2026 external funding to ~$15.7B, and it sold none of the ClickHouse/Avride stakes the sell-side counts as a reserve (Nebius books ClickHouse at ~$1.5B against a $3.75–4.2B headline; Avride has no priced round; [[Research/2026-08-25 - NBIS - ClickHouse and Avride Private Stakes - synthesis]]). Prepay share, convert premium and stake sales are three separate structure-quality dials on the same operator.

### T5 — Vendor financing & credit support (the NVDA / AVGO templates)

The vendor descends its own loss waterfall to make customers financeable. Four NVDA instruments, escalating in commitment:

| Instrument | Terms on record | Layer financed | Status |
|---|---|---|---|
| Customer equity | ~$40B+ AI portfolio; ~13% of CRWV (~$4.7B) | Whole-co | Live |
| Site-lease guarantees | **$3.5B max aggregate, 5–7y terms, $712M partner escrow**; remedy: take over lease / occupy / sublease | Site layer only (land, power, shell, not compute) | Live (FY26 10-K) |
| Residual-value support | "Up to 25% of an opportunity," selected deals; denominator, legal form (guarantee vs put vs repurchase), trigger, valuation date, priority: all undisclosed | Movable-equipment layer | Offered, none entered |
| $500B platform MOUs | Aug-10 MOUs with Apollo, BlackRock, Blackstone, Brookfield, Goldman, KKR; independent project-level underwriting; >$500B mobilization ambition *over time* | Market-building | Uncommitted |

Three formulations are false on the public record: NVIDIA has not raised $500B; no single $500B vehicle exists; NVIDIA has not guaranteed the amount. The 10-K states financing requests were received and *none entered*; the $3.5B site guarantees are a separate, narrower instrument than the RV support Huang "may" offer. Reported and unsettled (Jul-27, unconfirmed by either company): NVDA weighing **~$250B of lease/construction-debt guarantees** to let OpenAI lease SB Energy's 10GW Piketon campus, plus discussions on up to **$350B of chip financing**, two orders of magnitude above the live $3.5B layer; any closed version converts vendor first-loss from footnote to capital structure.

AVGO's XPV is the disclosed contrast: vendor-financed *offtake* paper. Apollo assumed the rack purchase agreements + customer leases (Jun-8 10-Q); **Broadcom backstops 5 years of customer lease obligations, maximum exposure $29B, rising as racks deploy and falling as the customer pays**; post-default remedies: assume the leases or sell the racks. The $35B initial Apollo-led capital connects (per press, not the filing) to >1GW of Anthropic capacity from mid-2026 at Fluidstack sites, inside a >20GW-by-2028 ambition. $29B is a dynamic EAD path, not a guarantee of the $35B. Sell-side dimensionalized the scaling path Aug 11–14: BofA cut its AVGO credit view and modeled tranche-one RVG exposure peaking ~$26B in Sep-2027 (max loss ~$2.9B), and at the full >20GW ambition, **maximum RVG exposure ~$370B by mid-2029 with loss scenarios up to ~$42B**; AVGO fell ~6% on the framing. The market began pricing the vendor's waterfall seat before a single default.

**Mechanism**: vendor support fills the interval between contract failure and asset recovery so a third party will fund the purchase, demand enablement priced as credit support. The correlation problem is squared for the vendor: the same AI-demand shock that raises customer PD and rack LGD also hits the vendor's own P&L (AVGO's top-5 end customers ≈ 45% of revenue), so the support is weakest exactly when drawn. Reference class: Lucent/Nortel 1999–2001 vendor finance; Stratechery's 1873 Jay Cooke/Northern Pacific overlay: financing innovation as margin defense, not demand proof.

The instrument set mutated through 2025–26 (web pass, Aug-15). **De-escalation**: NVDA's $100B OpenAI LOI (Sep-25, one tranche per GW deployed) stalled and resolved into a **$30B straight equity ticket** inside OpenAI's $122B round (closed Mar-31-26 at $852B; Amazon $50B, SoftBank $30B); the loudest circularity headline ended in the weakest instrument: unsecured equity, no deployment gating, Huang calling the full $100B "probably not in the cards." **Escalation elsewhere**: the [Valor Compute Infrastructure fund](https://www.apollo.com/insights-news/pressreleases/2026/01/apollo-backs-5-4-billion-valor-and-xai-data-center-compute-infrastructure-transaction-with-3-5-billion-capital-solution-3214463) bought ~100k GB200s for $5.4B (Apollo $3.5B debt, **NVDA as anchor LP (~$1.9B)**) and triple-net leases the compute to an xAI subsidiary, inside a reported $20B program ($7.5B equity incl. up to $2B NVDA + ~$12.5B debt): the vendor sits in the equity of the vehicle financing its own product, one seat below the backstop. The sponsor's own curve explains why: xAI's Jun-25 corporate package priced at **12.5%** (secured notes and term loan; TLB SOFR+725 at 96 OID), the wide end of the complex, so the SPV manufactures cheaper credit than the sponsor's name can. Two mirror instruments complete the set: NVDA paid Crusoe **~$150M to hold the Abilene expansion on NVDA sockets** after the anchor tenant walked (a vendor capacity option: paying the developer rather than financing the buyer), and AMD granted OpenAI a **160M-share penny warrant** (~10% of AMD at $0.01) vesting per-GW against a 6GW commitment plus AMD share-price targets to $600, vendor financing inverted: the vendor pays the customer synthetic equity for demand.

### T6 — Infra-platform / sovereign offtake wrap (the Theseus template)

**Structure**: infrastructure GP + sovereign wealth own the platform and fund majority equity (Theseus = Macquarie AM funds + GIC); the AI lab anchors under long-term leases (Anthropic, US-first) with novel indemnities (Anthropic covers consumer electricity-price increases from the sites, a political-risk absorption clause with no precedent in DC leasing); the chip-lease leg is confirmed (Bloomberg, Jun-9): a **Compute SPV bought ~1GW of TPUs for ~$35B and leases them to Anthropic, with Google backstopping the lease payments at five datacenters, off both Google's and Anthropic's balance sheets**; Blackstone is in early talks on a second ~$36B Ironwood-TPU package that would take Google-hardware chip-lease credit to **~$71B**, against Anthropic's ~$19B/yr compute spend and a confidential S-1 draft (Jun-1). The sponsor backstop is the vendor backstop's mirror image: the platform selling the chips guarantees its customer's leases so third-party credit funds the purchase; same waterfall seat as AVGO's $29B, entered from the customer side. Adjacent prints: BlackRock AIP targeting up to $100B incl. debt; GIP's $40B Aligned acquisition closed Jul-21. The capital pool is the point: Apollo (~$1.05T), Blackstone (>$1.3T), Brookfield (>$1T), BlackRock (~$15.3T) appear across *both* NVDA and AVGO platforms; the financing layer is silicon-agnostic and rents to every stack.

**Stargate runs the grid at maximum depth** (web pass, Aug-15): topco equity reported (never confirmed by the parties) as SoftBank/OpenAI ~40%/40% ($19B each) with Oracle/MGX ~20%; underneath, each site is its own stack. Abilene: a Blue Owl / Crusoe / Primary Digital JV owns the shell, financed by JPMorgan construction loans ($2.3B, then $7.1B; ~$15B committed) → **Oracle leases the site for 15 years and owns the 450,000+ GB200s** → OpenAI consumes under its 4.5GW Oracle agreement. The end customer's credit never touches the SPV; Oracle's corporate wrap interposes, which is exactly where [[Theses/ORCL - Oracle Corporation]]'s $638B RPO risk concentrates. The chain [fractured in March](https://www.bloomberg.com/news/articles/2026-03-06/oracle-and-openai-end-plans-to-expand-flagship-data-center): Oracle and OpenAI scrapped the ~600MW Abilene expansion after unresolved financing talks and shifting demand forecasts, the first marquee break in a flagship chain, with Meta in talks for the freed capacity. A duration lesson sits inside it: a 15-year operator lease over a 4.5GW consumption agreement still fractured at the *expansion* decision, where no instrument had locked anyone in.

**Below the SPV sits a fifth tranche** ([[Research/2026-08-14 - TSM NVDA - TSPA AI Servers Bottleneck Money - deep-dive]]): ODM working capital. Foxconn/Quanta/Wistron/Wiwynn fund rack builds on bank credit; +$5B of AI-server sales adds $0.5B (capital-efficient) to $1.5B (capital-heavy) of WC; Taiwan banks are hitting *group-concentration* caps, not liquidity caps; consignment vs ODM-owned GPU inventory is the swing on who carries the float. A financed factory can miss a quarter because a bank concentration limit binds two layers below the SPV.

**The anti-template, merchant short-tenor**: SpaceX sells compute on **90-day cancellation at $30–50M/MW/yr** (vs the 15–20-year take-or-pay standard), claiming <1yr payback. Extraordinary price, zero debt capacity: 90-day paper underwrites no waterfall, which is why the model runs on equity + vendor support (NVDA vendor financing is the stated basis of SpaceX's NVDA exclusivity). The power-market version of the same trade: ~$5,000/MWh on 90-day terms vs ~$271/MWh on 20-year take-or-pay. Near-term willingness-to-pay and financeable duration are different commodities. The long end is now printing too: Anthropic signed a **20-year, ~$19B lease** at TeraWulf's 401MW Hawesville miner-conversion (Jul-26, online 2H-27) and Bitdeer a 16-year $4.7B lease at Tydal, converted-power sites supplying the first 15–20-year offtake prints, the far end of the barbell the 90-day merchant model anchors.

### T7 — Powered-shell ABS: the layer that already standardized

**The securitization frontier runs exactly along the four-layer map's layer-1/layer-2 boundary** (web pass, Aug-15). Site-fixed DC paper is a functioning asset class: US DC ABS issuance $2.4B (2020) → $15.5B (2025) with 2026 pacing a record; outstanding $4B → **$61B** (Barclays, YTD-26), projected ~$180B by YE-2028; 69 ABS deals / 19 issuers / $34.4B through Sep-25 (Sabey most active; DataBank largest at $3.2B). Conventions are settled: master trusts, ~5-year anticipated-repayment dates against 30-year legal finals, senior tranches capped at **A/A−** (84% of S&P-rated issuance at A), mean senior spreads ~138–145bp over 5-yr UST, 2026 curve AAA ~100–160bp → BBB 230–300 → BB 320–410. Fresh prints: [Aligned $1.183B (Jul-28, upsized ~30%)](https://www.globenewswire.com/news-release/2026/07/28/3334210/0/en/aligned-data-centers-completes-1-18-billion-securitization-financing.html), Vantage's EMEA sterling tap (Jan-26), and the first big stabilized cap-rate mark: Digital Realty buying Blackstone's 64% of three fully-leased NoVA campuses at $7.8B gross, **>6.5% cap rate** (Jun-29). Methodology exists at every agency: S&P (Jun-24, rev. Aug-25), Moody's (Feb-25), KBRA (final Jan-26), Fitch (single-borrower exposure draft Jul-25, consulting on residual-value relevance); and [SEC staff no-action relief (Jul-29-26)](https://www.dechert.com/knowledge/onpoint/2026/8/sec-staff-grants-no-action-relief-to-direct-issuance-data-center.html) confirmed direct-issuance DC securitizations sit outside Exchange Act ABS treatment, removing Reg-AB drag from the growth path.

**What has never priced: a single GPU- or compute-backed ABS** ([SFA, Jul-26](https://structuredfinance.org/wp-content/uploads/2026/07/SFA-Research-Corner_How-Data-Center-ABS-and-CMBS-Fit-in-a-Broader-Financing-Ecosystem.pdf): equipment financings "may emerge as a complementary sector"). Compute collateral lives in private credit instead: Lambda's ~$500M Macquarie-led GPU SPV loan (2024), Fluidstack's approved up-to-**$10B GPU-secured warehouse** capacity, Crusoe's ~$425M, CRWV's DDTL series. Two structural reasons: no agency methodology covers equipment residuals, and scale mismatch: average DC ABS is ~$600M (CMBS ~$1.2B) against Beignet's $27.3B, so mega-projects route through T2 SPV notes and private credit. Morgan Stanley's channel split of the ~$1.5T external financing need through 2028: $200B corporate debt, $150B securitized, **$800B private credit**, $350B other. The hierarchy is observable: shells securitize, contracts wrap in SPV notes, compute stays private; each layer priced by a different market at different disclosure.

## The permutation grid

Every deal is a position on eight axes. The templates are just recognizable clusters:

| Axis | Range of positions | Live extremes |
|---|---|---|
| Financed layer | Site-fixed ↔ racks ↔ whole project | NVDA $3.5B guarantees (site only) ↔ XPV/DDTL (racks) ↔ Theseus (campus + chips) |
| Revenue underwriting | Tenant corporate credit ↔ contracted offtake ↔ merchant | Beignet (rides Meta AA−) ↔ XPV (Anthropic lease) ↔ SpaceX (90-day) |
| Residual-value bearer | Tenant RVG ↔ vendor backstop ↔ lender LTV haircut ↔ equity | Meta ~$28B/16y ↔ AVGO $29B/5y ↔ DDTL post-cliff ↔ T1 |
| Recourse & consolidation | Non-recourse SPV + VIE deconsolidation ↔ full corporate | Hyperion (control sacrifice = deconsolidation) ↔ hyperscaler bonds |
| Draw / EAD path | Delayed-draw matched to deployment ↔ upfront | DDTL 4.0, XPV exposure path ↔ corporate issuance |
| Duration stack | Aligned ↔ deliberately mismatched | DDTL amortizes inside contract ↔ 4y lease / 23y debt bridged by RVG |
| Customer capital | 0% ↔ ~40% prepaid (cash or in-kind) | Hyperscaler self-build ↔ NBIS-MSFT 40%; ORCL $75B in-RPO |
| Vendor capital | None ↔ equity ↔ guarantee ↔ backstop ↔ RV put | T1 ↔ NVDA CRWV stake ↔ site guarantee ↔ AVGO $29B ↔ "up to 25%" |

Template comparison:

| Template | Example paper | Equity | Senior debt | Revenue underwriting | RV bearer | First loss | Sponsor B/S treatment | Observed pricing |
|---|---|---|---|---|---|---|---|---|
| T1 Corporate | Hyperscaler IG bonds | Retained earnings | Corporate unsecured | Whole franchise | Equity | Equity | On-balance | Cover <2x, 86% wider |
| T2 Site SPV + RVG | Beignet $27.3B; Sopaipilla $12.5B | Blue Owl/BlackRock 80 / tenant 20 | SPV amortizing notes to 2049 | 4y lease + tenant credit | Tenant (declining RVG, 16y) | SPV equity, then tenant via RVG | Deconsolidated VIE; $2.92B recognized vs $46.03B max exposure | A+, DSCR 1.12× |
| T3 GPU DDTL | CRWV DDTL 4.0 $8.5B | Neocloud equity + 9.625% notes | Non-recourse delayed-draw | Take-or-pay (OpenAI/Meta) | Lender post-cliff; unsecured notes economically | Equity + unsecured | On neocloud B/S (SPV-pledged) | A3, ~5.9% vs 9.625% residual |
| T4 Prepay | NBIS-MSFT ~$7B; ORCL $75B | Operator equity + converts | Reduced need | Same contract that prepays | No put written on the box | Customer (delivery risk, unsecured claim) | Deferred revenue / contract liability | ~8% of contract PV for 40% upfront |
| T5 Vendor support | AVGO $29B backstop; NVDA $3.5B + 25% offer | Financier (Apollo) buys the racks | Financier capital | Customer lease, 5y | Vendor inside backstop; financier beyond | Vendor (dynamic EAD) | Contingent liability footnote | $35B initial; spreads undisclosed |
| T6 Infra wrap | Theseus | Macquarie/GIC majority | Platform-level, undisclosed | Long-term lab lease + indemnities | Platform, offset by customer-side backstop (Google) | Platform equity | Fully off every operator B/S | Undisclosed |
| T7 Shell ABS | Aligned $1.18B; Vantage EMEA | Operator equity | Master-trust notes, ~5y ARD / 30y legal final | Multi-tenant colo/lease pool | Noteholders past ARD | Class B, then operator equity | On operator B/S (secured) | A/A− cap; ~138–145bp senior |

**Hybridity is the norm, and it concentrates.** The same counterparties occupy different seats across templates simultaneously: Meta is the T2 off-balance-sheet tenant at Hyperion *and* a ~$27B T4 prepay customer to NBIS *and* a $14B+ T3 offtaker at CRWV. Anthropic anchors T5 (XPV offtake), T6 (Theseus), and carries a Google backstop. Apollo and Blackstone hold paper on both silicon stacks. CRWV alone stacks T3 (DDTL) + T4 (prepays) + T5 (NVDA equity). NVDA now occupies five seats at once: OpenAI equity ($30B), CRWV equity (13%), Valor anchor LP (~$1.9B), the Crusoe capacity option (~$150M), and the $500B platform MOUs, plus offered-but-unentered RV support. Deal-level documents show none of this: each structure is underwritten as if independent, while the complex nets to a handful of anchor names and one demand variable, the correlated-PD/LGD failure mode at portfolio scale, per [semis #10] anchor-concentration logic.

## Reading a new deal — the screen

Four criteria, in order (Superposition):
1. **Completion**: when do power, cooling, racks, networking reach commercial operation, and who bears delay and overruns? (Payment usually starts at acceptance; pre-completion risk sits with sponsors/vendors/contractors. Energy expansion is multiyear; a single missing component stalls the project.)
2. **First performing-state repayment source**: long-term contract, diversified market revenue, or mix; does CFADS cover debt service, stressed?
3. **Bankable redeployability**: time and cost to a *billable* state with a replacement user; net recovery after discounts, requalification, relocation, enforcement, downtime.
4. **Duration alignment + loss waterfall**: do contract term, vendor-support period, loan maturity, and technology economic life align, and who takes first loss / last loss?

Headline hygiene, from 2026's live errors: an MOU is not a fund ($500B); a dynamic maximum exposure is not a guarantee of deal size ($29B ≠ $35B); "up to 25% of an opportunity" with no denominator is not $125B; a press-release counterparty is not a filing counterparty (Anthropic appears in the XPV announcement, "customer" in the 10-Q); an A+ on SPV notes rates the guarantee-plus-sale-process, not the building; current GPU rental prices are not collateral value at maturity.

## Standardization test — does factory paper become an asset class?

Aircraft finance (EETC), CMBS, and powered-shell DC ABS each became asset classes when five inputs standardized: loss-waterfall conventions, completion conditions, collateral rights, performance measurement, and secondary-market pricing. The shell layer now has all five (T7); compute-layer paper has none, and the missing empirical inputs are dated:

| Missing input | What exists instead | First possible print |
|---|---|---|
| Empty-campus clearing price | Zero qualifying vacated single-tenant >100MW transactions, 2015–Aug 2026 | Whenever a tenant first walks; Hyperion renewal cluster ~2033 |
| GPU residual in a downcycle | Acquisition-cost collateral marks; 4-y-old H100s at $2.29–3.12/hr rental, $12–22K resale | First Hopper re-rent prints 2026–27 (CRWV → HIGH if >70% of contracted rate) |
| Platform economics | MOU headlines; no committed tickets, spreads, LTVs, maturities | First closed ticket under the NVDA platforms |
| RV-support contract form | "Up to 25%" with undefined denominator/trigger/priority | First signed platform agreement |
| Correlated-downturn waterfall print | Untested; PD/LGD/EAD correlation is theoretical until it isn't | First neocloud restructuring or backstop draw |
| Settled rating methodology for GPU collateral | Shell-layer methodologies published at four agencies (S&P Jun-24, Moody's Feb-25, KBRA final Jan-26, Fitch exposure draft Jul-25 consulting on residual-value relevance); none covers compute equipment; the reported Fitch "GPU depreciation consultation" did not verify against any agency and is likely a garble of the exposure draft | First agency methodology naming GPU/equipment collateral |

Until these print, the complex is running a **credit experiment at installation-phase scale**: the structures are functioning as capital-mobilization machinery (the [G-4] frenzy mechanism working as designed), while the loss-allocation machinery (the actual product being sold to pension and insurance AUM) has never run once. Both readings of the same fact are live: standardization succeeding would cut WACC across every thesis in the complex; the first bad print into an oversupplied re-rent market would reprice all six templates simultaneously, because they share anchors.

## Mental Models

Applied per the READING PROTOCOL in [[Generalist - Overview]]: hypotheses to test, not verdicts:

- **[G-4] Perez frenzy-phase machinery**: the templates are financial capital's transmission into physical build; T3/T5/T6 carry the installation-phase signature (return-agnostic capital, vendor credit, narrative-priced equity). Hypothesis: if economic life exceeds financing maturity and oversupply stays limited, the same loop cheapens deployment; if capital outruns demand, "highly redeployable" assets chase the same replacement buyers. Test: duration-alignment axis per deal, not aggregate capex.
- **[G-3] Reflexivity as credit math**: correlated PD × LGD × EAD is reflexivity written into a loss formula: cheap credit → deployment → apparent demand → cheaper credit, reversing all at once. Test: does any new structure *break* the correlation (true third-party demand diversification) or only relabel it?
- **[G-10] Outside view**: reference class is specialized-lending books on short-cycle equipment with correlated offtake (Basel object finance; 1999–2001 vendor finance; 1880s→93 railroad receiverships resolved by Morganization). Base rate: such books get larger, then tighter rather than cheaper, as the installed base scales into a boom; consolidation, not construction, is where returns accrued. The vault's own agreement across templates ("finance unlocks deployment") is the cue to hunt the single falsifier: one downturn print where PD and LGD move together and a waterfall is disclosed.
- **[G-13] Priced variable**: the market prices headline capital ($500B) and FLOPS; the actual value driver is the loss waterfall and duration stack. Expectations edge = tracking the undisclosed terms (spreads, LTVs, denominators) as they surface, ahead of consensus re-rating.
- **[G-7]/[G-1] ROIIC optics**: structures exist partly to keep reported ROIC and leverage clean while claims migrate off-book ($2.92B recognized vs $46.03B exposure; ~$120B sector debt in SPVs). Quantitative-screen investors consume the flattered numbers; the edge is reading the footnotes as the real balance sheet.
- **[VLM] financing-layer test**: NVDA sells lenders an infrastructure-toll story (CUDA + installed-base remarketing) while stepping *down* into first-loss via guarantees and RV support: a layer-owner voluntarily descending the stack is a durability test of the toll, not proof it is widening. The silicon-agnostic AUM platforms (Apollo/Blackstone on both stacks) are candidates for the actual new layer, capital that taxes every silicon outcome. CRWV/NBIS remain layer-renters whose WACC is set by whichever underwriting pole their paper uses.
- **[Automation lens, §3]**: the duration mismatch that every template must bridge is organizational: supply installs on financing clocks (quarters), demand matures on enterprise-readiness clocks (years). The templates are all, at bottom, devices for carrying that gap; none of them closes it.
- **[semis #5, #10]**: the credit regime is the economic-cycle overlay (a spread shock compresses the cycle regardless of bottlenecks); anchor concentration makes each template's "diversified" book a single-anchor survival test.

## Catalysts & observables

| When | Observable | Read |
|---|---|---|
| 2026 H2 | First closed ticket under NVDA platforms with disclosed spread/LTV/maturity | Converts MOU to market; terms reveal how lenders price bankable redeployability |
| 2026 H2–2027 | First Hopper re-rent prints vs contracted rates | The residual-value leg's first real number; CRWV → HIGH >70% |
| Quarterly | NVDA 10-K/Q financing-arrangements line flips from "not entered" to entered; RV-support legal form disclosed | Vendor formally enters the waterfall |
| Quarterly | AVGO XPV exposure path vs $29B max | Dynamic EAD trajectory; a draw = first backstop test |
| Quarterly | Prepay share and weighted-average contract term / cancellation rights of new deals | Structure-quality mix shift: toward T4 = customers funding (healthier); toward T3/T5 = leverage + vendor support (later-cycle) |
| 2026 H2–2027 | CRWV maturity wall + marginal-facility pricing (Aug-10 print: SOFR+550 vs DDTL 4.0's SOFR+225) | Refi test at the ~25% interest/revenue line; the marginal spread moves before the rated stack does |
| Now live | T2 SPV curve: Beignet 6.581% (Oct-25) → Sopaipilla 7.534% (Aug-26), ~40bp spread widening | Same structure, same rating, softer demand; track the third print |
| Quarterly | NBIS prepay telemetry (>70% of new deals upfront-paying; >$9B 2026 expected) | Live T4 health metric: falling prepay share = falling customer completion-confidence |
| 2026 H2 | Direct-issuance DC securitization volume post SEC no-action (Jul-29) | Reg-AB drag removed; watch issuance mix shift toward operator-direct |
| Any | First GPU/compute-backed ABS pricing (none exists per SFA Jul-26) | Compute crossing into public securitization = the standardization event |
| Semiannual | Regulator cadence: FSB (May-26: $2T private credit, ~$220–500B bank lines), IMF GFSR DC boxes (Apr-26), Fed FSR (May-26: avg bank AI exposure ~0.8% of assets), BoE FPC UK-DC probe (Jul-26) | Capital-layer fragility watch: the lenders' lenders |
| Ongoing | AI paper share of IG/HY issuance (~$570B 2026) | Tripwire 2 in [[Macro & Technology/Sustainability of AI Capex]] §XI: 15–20%+ of IG supply by 2028 |
| Ongoing | Private-credit gating spread (Blue Owl OTIC 41% redemptions gated, same GP as Hyperion equity) | Funding-side fragility of the capital layer itself |
| Any | A financing that breaks the 4y/20y/16y template | Shanaka falsifier: the template's terms are the consensus; deviation is information |
| Any | First qualifying vacated single-tenant >100MW campus transaction | Replaces the residual-value assumption with a price |
| ~2033 | Hyperion first renewal cluster | The T2 duration stack's first live test |
| Nov 2026 → | Nvidia–Nscale residual value guarantee on WV construction + electricity debt formalised (size, trigger, take-over mechanics) and Anthropic's post-IPO rating ([[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]]) | First vendor RVG on *construction* (not chips/leases): sets whether T5 vendor-finance extends to real-estate credit and what a guarantor-less neocloud pays |
| Each 10-Q → | Alphabet backstops ($91.9B at 30 Sep: $75.7B DC + $16.2B power equipment) and Meta RVG max exposure ($68.4B, +49% in nine months); first booked RVG liability; agency add-backs (S&P Meta outlook negative 30 Oct) ([[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]]) | Ceiling disclosed, probability not: a first recorded RVG liability or a second agency add-back is where the contingent claim prices back onto the sponsor; the ~6%/~9% tenant spread is the neocloud translation |

## Affected theses

- [[Theses/NVDA - Nvidia]]: Risk #11 (third-party financing cycle); the T5 catalog is the tracking framework for whether vendor support stays optional or becomes load-bearing.
- [[Theses/AVGO - Broadcom]]: $29B backstop = retained customer-credit + recovery risk inside "contracted" XPV revenue; exposure path is the observable.
- [[Theses/META - Meta]]: T2 mechanics answer the Outstanding Question on residual-value transfer: creditor-complete in most non-renewal cases, equity-silent on unsupported campus value.
- [[Theses/CRWV - CoreWeave]]: T3 is its capital structure; the 5.9%/9.625% split and amortization cliff are the thesis's priced variables.
- [[Theses/NBIS - Nebius Group]]: T4-vs-T3 funding mix is the thesis's own → CLOSE trigger; prepay share is the health metric.
- [[Theses/ORCL - Oracle Corporation]]: $638B RPO contains $75B of T4 in-kind/prepaid structure; RPO quality = template mix, not backlog size.
- [[Theses/SPCX - SpaceX]]: merchant anti-template: highest price, no financeable duration; vendor support fills the gap, and post the Feb-2026 xAI merger, the Valor GPU-lease fund (12.5% corporate curve, NVDA anchor LP) sits inside the same entity.
- [[Theses/TSM - Taiwan Semiconductor]]: ODM working-capital tranche is a completion-risk overlay on wafer/CoWoS pull-through timing.
- [[Theses/VRT - Vertiv Holdings]] / [[Theses/IREN - IREN Limited]]: backlog and expansion sit downstream of which template funds the campus; the clocks diverge before the order book shows it.

## Related Research
- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]
- [[Research/2026-09-14 - NVDA CRWV NBIS - Viks AI Buildout Will Continue - news]]
- [[Research/2026-10-04 - NVDA NBIS - Amazon GPU Rental Hike 8B Leaseback - news]]
- [[Research/2026-10-04 - NBIS - Lambda 1B GPU Term Loan IG - news]]
- [[Research/2026-10-07 - NBIS NVDA SPCX - Lambda 4B Raise at 14.5B Pre Before 2027 IPO - news]] — Lambda: contract-anchored IG term debt ($1B) + primary equity (up to $4B at $14.5B pre) within a week; $50B backlog on Anthropic $35B
- [[Research/2026-10-07 - NBIS NVDA - Nscale Anthropic Compute Financing Monarch IPO - deep-dive]] — Nscale: Microsoft chain financed on acceptance (prepay + lender facilities, Dell $2.54B equipment rent) vs Anthropic Monarch chain with no prepay / credit support / committed financing
- [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]] — SpaceX ~$40B (~$10B loans + ~$30B IG) Apollo-led, likely GPU-collateralised; close 2027; CDS ~197bp record [1×]
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] — US$60bn Broadcom structure: guaranteed US$42bn first, unguaranteed US$18bn later
- [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]] — HB Capital: MS ~$800B asset-level/SPV need; ~$130B US DC ABS/CMBS 2026–28; lenders tier neocloud-tenant deals
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — CoreWeave CDS >60% implied default; ~15% lender cost and insurance-pool raise; Nvidia $6.3B capacity commitment to Apr 2032
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]] — Project North Star: $60B lease-backed TPU debt; Broadcom-guaranteed ~$42B senior; $18B first-loss junior at 10%+ (8.5% in June)
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]] — CoreWeave unsecured ~15% vs ~6% IG need; ~6.3x 2026E gross leverage
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]] — Anthropic updated S-1 (WSJ via ZeroHedge): 1H26 revenue ~$16.3B vs $80.7B GAAP loss (~$72B convert reval), >$600B contracted compute heading to ~$750B, two customers 20% of revenue [1×: ZeroHedge]
- [[Research/2026-10-20 - NBIS NVDA - Nscale Anthropic in Talks for Second 45B Monarch Rubin Cloud Deal - news]] — Nscale–Anthropic in talks on second ~$45B deal for a 460 MW Monarch (WV) building on Vera Rubin; ROFR on a third building [Reuters via Korea Times; CNBC]
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]] — Meta Q3: revenue $64.6B (+26%), OI −37% incl $9.89B legal charge; capex range narrowed to $135–145B → implied Q4 ~$49–59B [est.] vs Q3 $34.9B; FCF −$2.1B, LTD +$22B, new non-voting Class C for fundraising [Meta IR + CNBC]
- [[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]] — SpaceX call: 'highly confident' +10 GW compute in 2027 (≥13 GW total YE27), 440k Vera Rubin training cluster by end-Q2'27, power/cooling the constraint, payback <1 yr, Google contract cancellable on 90 days after 31 Dec [Blockspace + TSN/Fool transcript]
- [[Research/2026-10-21 - NBIS NVDA SPCX - Nebius CRO Says Compute Prices Rising Ahead of Plan Despite Neocloud Debt Fears - news]] — Nebius CRO: price per MW rising; neocloud debt-fear context
- [[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]] — Nebius $3.5B senior secured Citi facility: 364-day, Term SOFR +2.75% stepping to max +3.50%, sole MLA, DC/GPU/general corporate use; vs July $775M asset-backed SOFR +2.50% to Oct 2030; NBIS short interest 20% of float (15.4% Jan), Piper PT −22% to $185, CRWV bonds ~15% [Invezz; Nebius release]
- [[Research/2026-10-22 - NBIS NVDA CRWV - Jensen Huang Neocloud Demand Off the Charts but Capital Is Scarce - news]] — Huang at GTC Berlin: neocloud demand 'off the charts' but 'scarcity of capital' is the gap; Nvidia working to make its GPUs a 'financeable asset' (residual value), ties to Aug $500B financing platforms; Nebius/Mistral named for European power priority; 'no market is closed forever' on CXMT [CNBC; Stocktwits/Yahoo]
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]]: IFR: CoreWeave rout freezes DC financing — five DC IPOs pulled/delayed, Sept 8.875% DC construction bond ~90, banks holding back underwriting; Nvidia backstop (SB Energy) and sponsorship (Firmus) failing to clear [IFR]
- [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]: SpaceX $40B chip financing restructured into Apollo-backed Atlas SP off-balance-sheet SPV, three 144A tranches: junior $25–30B ~8.3%, chip-secured senior ~7.75%, >100bp wide of SpaceX bonds; SPV to protect ratings [Benzinga/Semafor; Bloomberg via Mint]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]: Bernstein CoreWeave $76B funding gap vs Goldman $23B (deducts ~$15.7B 20%-TCV prepay) vs HSBC Reduce (8.9% ROIC); CRWV −10%, NBIS −7%; first DDTL 5.0 1.35x DSCR test ~30 Nov [Crypto Briefing]
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]] — SpaceX $40B Apollo deal is a ~5–5.25-yr sale-to-lessor GPU lease (SpaceX lessee); Musk 'guppy-level death' for 200+ neoclouds
- [[Research/2026-10-26 - NBIS CRWV SPCX NVDA - Nebius CEO Admits Neocloud Financing Has Tightened Says Company Has Enough to Build Its Gigawatt - news]] — Volozh: neocloud asset-backed/debt channel 'temporarily dried up'; customer advances fund 'this gigawatt at least'
- [[Research/2026-10-25 - NBIS NVDA CRWV - H100 Rental Prices Spiking Even as Wall Street Worries About an AI Bubble - news]] — Silicon Data H100 index $2.00 → $2.88 (+44%) while CoreWeave CDS ~1,200bp: scarcity and solvency are separate variables
- [[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]] — $63B BofA/Blackstone/Citi/MS Broadcom XPU SPV for Anthropic; Broadcom RVS at 72.5% of lease balance (~$43B peak)
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]] — Meta up to ~$97.5B equity raise (incl. unagreed $60B ATM) with Nvidia $3B / AMD $1B cornerstone checks; Helios racks in test, custom Instinct planned; Vera Rubin / Spectrum-X / BlueField-4 deployment
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]] — Microsoft FQ1 FY27: Azure +48% cc, Q2 Azure guide 49–50%; capex incl. finance leases $45.2B vs $50.67B expected (delayed GPU-as-a-service deliveries pushed to H2), ~75% short-lived GPU/CPU; commercial bookings −12% y/y, commercial RPO flat at $677B; FCF −27%; CNBC forward-capex figures internally inconsistent [CNBC + ZeroHedge]
- [[Research/2026-10-29 - SPCX NBIS PLTR VRT HPS.A - SEMIVISION YC Requests for Startups Winter 2027 Beyond AI Models - news]] — SEMIVISION on YC's Winter 2027 Requests for Startups: venture marginal dollar moving to physical/financial/domain layers (transformers ~3yr lead time, switchgear, cooling, compute-backed lending, space, robotics, small/private models) — narrative diffusion; contrarian read: a bottleneck listed as a startup category is close to being competed [1×: SEMIVISION]
- [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]] — Nvidia weighs residual value guarantee on Nscale's Anthropic WV construction/electricity debt ($44.6B / 460 MW building 1); ~$170B Nvidia credit support [1×]; Anthropic possible sub-IG
- [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]] — FourWeekMBA from 10-Qs: Alphabet $91.9B backstops, Meta $41.5B RVGs / $68.4B max exposure, Beignet 6.581% vs Meta notes 4.55–6.45%, Nvidia $105B SB Energy cap, AMD–Fermi, SpaceX $40B on-balance-sheet lease, ~6%/~9% tenant spread
- [[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]] — Hyperscaler CFOs blame late third-party capacity; Firmus IPO withdrawn; Gartner 80% neocloud consolidation by 2030
- [[Research/2026-11-07 - NBIS - CoreWeave Bond Yield Tops 16pct AI Credit Stress - news]] — CoreWeave >16% yield; $67B AI bonds since 29 Oct — price re-rating not shutdown
- [[Research/2026-11-07 - NBIS - Microsoft Winds Down Oracle AI Capacity Rental - news]] — MS winds down Oracle AI rental — tenant refusal of older rented capacity
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]] — Temple 8: private-credit 'landmine' for AI financing by Q2 2027 as a hawkish Fed tightens; size-versus-leverage heuristic; generic version of this note's loss-waterfall model
- [[Research/2026-11-12 - GLD CCJ - TSCSW Are Commodities The Buy Of The Decade - deep-dive]] — TSCSW: AI borrowers (hyperscaler bonds >$228B YTD, CoreWeave >16%) crowding junior resource issuers out of the capital queue; Alphabet/Amazon self-fund much of the build

## Log

- 2026-08-15 — Created: deal-level mechanism-design companion to [[Macro & Technology/Sustainability of AI Capex]] — underwriting frame, waterfall grammar, six templates (corporate / site-SPV+RVG / GPU-DDTL / prepay / vendor support / infra wrap), eight-axis permutation grid, standardization test, observables. Sources: Superposition Part 2, Shanaka Hyperion, platform/Theseus/TSPA/Temple-8 notes.
- 2026-08-15 — Web-verification pass: superseded CRWV debt ($25.15B→~$35.6B Jun-30; DDTL 5.0 + Aug-10 SOFR+550 facility) and El Paso (priced: Sopaipilla $12.547B, 7.534%, ~40bp wide of Beignet); added BofA XPV scaling model ($370B max RVG at 20GW), Google Compute-SPV mechanics + ~$36B Ironwood talks (→~$71B), NBIS milestone-gated prepay telemetry, reported NVDA Piketon guarantee talks. Platform MOUs confirmed uncommitted as of Aug-15.
- 2026-08-15 — Gap-fill pass (2nd agent): added T7 shell-ABS template ($61B outstanding, A/A− cap, zero GPU ABS ever priced — securitization frontier = layer-1/2 boundary), Stargate Abilene three-tier lease chain + Mar-26 expansion fracture, Valor GPU triple-net fund (NVDA anchor LP; xAI 12.5% corporate curve), AMD penny-warrant inverse instrument, NVDA-OpenAI $100B LOI → $30B equity de-escalation, TeraWulf/Bitdeer 16–20yr miner-conversion leases, SEC direct-issuance no-action, FSB/IMF/Fed/BoE capital-layer observables. Corrected: Fitch "GPU depreciation consultation" unverified at any agency — row rewritten against the published shell-layer methodology landscape.
- 2026-08-15 — Manual edit: added "Why the sponsor pays up — the T1-vs-T2 calculus" subsection to T2 (session Q&A fold-in) — more-expensive-money inversion, four purchased goods ranked, OBS as weakest leg, renewal-state cost > T1, walk-option-as-revealed-duration-confidence disconfirm.
- 2026-08-15 — Website essay derived: [[Website/2026-08-15 - Circular Financing - The Wrong Diagram]] — anti-circularity argument (entered vendor credit ≪ external capital; risk-seat decomposition; opacity conceded as structural byproduct; waterfall-reading edge). Note body unchanged.

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-26 (/sync all)
- [[Research/2026-08-25 - NBIS - ClickHouse and Avride Private Stakes - synthesis]]: T4 residual funded by corporate converts, not T3 — NBIS closed $5.75B (0.50% 2030 / 4.50% 2034 at 40–45% premia) on 24 Aug plus a 2029-note exchange; 2026 external funding ~$15.7B; the ClickHouse/Avride 'reserve' (booked ~$1.5B vs $3.75–4.2B headline; Avride unpriced) untouched — §T4 updated; template grid unchanged. Snapshot: [[_Archive/Snapshots/AI Datacenter Financing Mechanism Design (pre-sync 2026-08-25-000009)]]
### 2026-09-02
- [[Research/2026-09-02 - NVDA NBIS - Anthropic Lambda 35B Nvidia Lease - news]]: Reported Nvidia leasehold at Hut 8 Beacon Point under Anthropic–Lambda ~$35B / ~350MW wrap — T5/vendor-support + infra-wrap adjacency (IG landlord between Hut 8 and neocloud), not a new template; confirmation still pending — framework unchanged.

### 2026-09-17
- [[Research/2026-09-11 - NVDA CRWV NBIS AVGO - SemiAnalysis Nvidia Backstop Universe - deep-dive]]: Nvidia $530B OBS (AICP/LPS/leases) as alternative credit-anchor manufacturing for Neoclouds — validates financing-mechanism design outside pure Gigascaler IG offtake.
- [[Research/2026-09-11 - ORCL TSM MU 000660 NVDA BE - Semi Doped Daily Update September 11 - news]]: ORCL OCI peer RPO + DoD-as-creditor Fluidstack talks expand the creditor set.
- [[Research/2026-09-14 - NVDA CRWV NBIS - Viks AI Buildout Will Continue - news]]: Safety-pacing rhetoric ≠ medium-term withdrawal of financing demand for AI infrastructure.

### 2026-10-04
- [[Research/2026-10-04 - NVDA NBIS - Amazon GPU Rental Hike 8B Leaseback - news]]: Amazon exploring ~$8B Grace Blackwell SPV sale-leaseback (FT/Reuters colour) alongside Capacity Blocks hike — hyperscaler off-BS GPU funding template adjacency — framework unchanged.
- [[Research/2026-10-04 - NBIS - Lambda 1B GPU Term Loan IG - news]]: Lambda $1B IG delayed-draw fully amortizing GPU term loan (6.78%/2033; DBRS A(low)/Moody's Baa1; hardware+contract CF; insurer buyers) — contracts-not-chips private neocloud credit print — framework unchanged.

### 2026-10-07
- [[Research/2026-10-07 - NBIS NVDA SPCX - Lambda 4B Raise at 14.5B Pre Before 2027 IPO - news]]: [G-8] capital-structure menu in one operator inside a week — IG amortizing term debt plus a primary equity round at a private mark, both anchored on one lab contract; the customer-credit tranche is Anthropic.
- [[Research/2026-10-07 - NBIS NVDA - Nscale Anthropic Compute Financing Monarch IPO - deep-dive]]: the customer-credit tranche splits by counterparty — hyperscaler acceptance + prepayment underwrites lender facilities (Microsoft chain), while frontier-lab paper with 0% prefund, termination rights and stricter uptime leaves the supplier on best-efforts financing (Monarch); power rights booked at ~$0.37M/MW are development rights, not delivered power.

### 2026-10-08
- [[Research/2026-10-08 - SPCX NVDA - SpaceX 40B Apollo GPU-Collateralized Nvidia Chip Financing - news]]: FLAG — contradicts the T-catalog placement of SpaceX as "merchant anti-template … zero debt capacity" (runs on equity + vendor support): either 90-day paper can raise IG debt (rating from SpaceX corporate credit + GPU salvage, not the contract, unlike CRWV DDTL 4.0) or the terms will price the gap; a candidate for the "first closed ticket under NVDA platforms with disclosed spread/LTV/maturity" row only if it closes and links to Nvidia's structures (unconfirmed); GPUs are movable layer-2 collateral whose value depends on destination power [VB inference]; placement not rewritten.
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]]: the unguaranteed US$18bn tranche's placement speed is a dated test of appetite for model-maker credit without a guarantor; sits beside Nscale/Monarch (10-07).
- [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]]: confirms T7 (MS ~$130B DC ABS/CMBS vs Barclays $61B→~$180B) and the template shift; the sector note's "$800B private credit" and this "$800B asset-level/SPV need" may be one bucket labelled two ways; HB Capital's ~$33.5B gross 2026 US DC debt is a narrow DC-real-estate perimeter, not comparable with the vault's ~$570B AI-related debt.

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: CDS pricing >60% CoreWeave default odds is the market discounting the T3 GPU-collateralised template's reliance on hyperscaler contracts as collateral at the unsecured layer; Nvidia's $6.3B unused-capacity commitment is a T5 vendor credit-support layer already in place under that T3 stack.
- [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]: Project North Star is a live template datapoint: lease-backed chip debt with a vendor-guaranteed senior (~$42B, Broadcom) and an $18B first-loss junior at 10%+ (8.5% in June; ~3 pts over public BB+ comps) → the waterfall's first-loss price is rising while vendor-wrapped senior stays near IG; watch the second $9B junior slice (below 10% = one-off, above = still repricing).
- [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]]: CoreWeave unsecured ~15% vs ~6% IG need on ~6.3x leverage → unsecured neocloud paper prices as high yield; the spread, not earnings, is the observable to track.

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: reported violent trading in neocloud convertible notes (no issuer named) — market-access warning for the T3 GPU-collateralised / convert templates.
- [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]]: Anthropic take-or-pay ~1x revenue run-rate per year for up to a decade; ~80% non-cancellable.
- [[Research/2026-10-20 - NBIS NVDA - Nscale Anthropic in Talks for Second 45B Monarch Rubin Cloud Deal - news]]: Nscale–Anthropic second Monarch building; ~$98M contract value per MW [est.].

### 2026-10-22
- [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]]: Meta Class C non-voting stock for fundraising; LTD +$22B.
- [[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]]: SpaceX ~50/50 spot rentals; Google 90-day cancellable after 31 Dec.

### 2026-10-23
- [[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]]: Nebius 364-day secured bridge vs July asset-backed term template — term take-out cadence slower than build.
- [[Research/2026-10-22 - NBIS NVDA CRWV - Jensen Huang Neocloud Demand Off the Charts but Capital Is Scarce - news]]: Huang: GPUs as 'financeable asset'; capital scarcity the neocloud constraint.
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: Nvidia capacity-reservation advances to IBIDEN/KYEC/Amkor — vendor-funded supply chain.

### 2026-10-24
- [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]]: IFR: asset-backed / IG-guaranteed routes the only ones clearing; Nvidia backstop and sponsorship failing — guarantees repriced.
- [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]]: SpaceX $40B in an off-balance-sheet SPV (junior ~8.3% / senior ~7.75%) — T3/T5 architecture adopted by the strongest borrower; recourse is the open question.
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: Oil/Fed-hike pricing raises the hurdle on debt-funded builds.
- [[Research/2026-10-22 - NBIS CRWV NVDA - Bernstein CoreWeave 76B Funding Gap vs Goldman 23B HSBC Reduce - news]]: Bernstein vs Goldman CRWV gap = prepay assumption; reflexive loop: falling bonds → less prepay → more funding need.

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: CASPA: unsecured neocloud paper ~15% (12% coupon at 95c) and 'financing very difficult without hyperscaler/lab offtake'; Nvidia ~10% revenue share and Broadcom installment terms as vendor-financing templates.

### 2026-10-27
- [[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]]: Broadcom XPU SPV discloses the vendor-RVS template formula (72.5% of lease balance, ~$43B peak, five-year amortisation) — T5 caveat applies (support weakest when drawn).
- [[Research/2026-10-26 - SPCX NVDA NBIS - SpaceX Locks In 40B GPU Financing Deal With Apollo - news]] + [[Research/2026-10-26 - NBIS CRWV SPCX NVDA - Nebius CEO Admits Neocloud Financing Has Tightened Says Company Has Enough to Build Its Gigawatt - news]]: SpaceX sale-to-lessor lease (operator is lessee, no vendor backstop disclosed) and Nebius customer-advance funding are the two non-RVS templates of the week; asset-backed channel shut for AI-only issuers.
- [[Research/2026-10-25 - NBIS NVDA CRWV - H100 Rental Prices Spiking Even as Wall Street Worries About an AI Bubble - news]]: weak match — CRWV CDS ~1,200bp with rising H100 rents; contagion colour.

### 2026-10-28
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]]: Meta Class C equity (up to ~$97.5B incl. $60B ATM) with supplier cornerstone checks — hyperscaler equity joins the credit structures (AVGO SPV, SpaceX Apollo lease) in the same week.

### 2026-10-29
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]]: Microsoft pushes delayed third-party (GPU-as-a-service) capacity to H2 and flags 'other options' for funding — more capacity and balance-sheet load shifted to lessors.

### 2026-10-31
- [[Research/2026-10-29 - SPCX NBIS PLTR VRT HPS.A - SEMIVISION YC Requests for Startups Winter 2027 Beyond AI Models - news]]: YC requests compute-backed lending, leasing and securitisation startups — narrative diffusion of GPU-collateral finance; no deal data.

### 2026-11-01
- [[Research/2026-10-30 - NVDA NBIS SPCX - Nvidia Weighs Playing the Cosigner for Nscale West Virginia AI Data Center - news]]: vendor-finance template (T5) extends from chips/leases to construction debt via residual value guarantee — chain: weak builder + possibly sub-IG anchor → lenders demand a strong third balance sheet; observable added.

### 2026-11-02
- [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]]: filed sizing of the T2 (SPV + RVG) and backstop templates — Alphabet $91.9B, Meta $41.5B RVG ($68.4B max exposure); SPV paper is not cheaper money (6.581% vs 4.55–6.45%); risk transfer, not removal; observables row added.
- [[Research/2026-10-30 - NBIS NVDA CRWV - Microsoft and Alphabet Cap AI Spending Forecasts as Infrastructure Delays Expose Risks for Neoclouds - news]]: weak-builder leg of the chain shows up in hyperscaler capex timing (late third-party capacity) and in failed exits (Firmus IPO withdrawn).

### 2026-11-07
- [[Research/2026-11-07 - NBIS - CoreWeave Bond Yield Tops 16pct AI Credit Stress - news]]: CRWV >16% with $67B AI bond wave — AI credit card re-priced; financing continues at higher cost.
- [[Research/2026-11-07 - NBIS - Microsoft Winds Down Oracle AI Capacity Rental - news]]: MS winding down Oracle AI capacity rental — deepest-pocket tenant turning off older rented GPUs.

### 2026-11-12
- [[Research/2026-11-12 - NVDA CRWV NBIS IREN - Temple 8 Bear Market Rally Now What - deep-dive]]: Adds a dated contagion path (Q2 2027) and heuristic, not a mechanism; source factual edges loose.
- [[Research/2026-11-12 - GLD CCJ - TSCSW Are Commodities The Buy Of The Decade - deep-dive]]: New second-order channel: AI debt crowds out junior resource equity issuance, not only IG credit; limited by self-funded hyperscalers.

