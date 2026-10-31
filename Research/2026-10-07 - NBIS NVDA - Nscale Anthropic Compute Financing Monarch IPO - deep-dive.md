---
date: 2026-10-07
tags: [research, daily-intel-triage, deep-dive, Neoclouds, NBIS, NVDA, SPCX, Nscale, NSCL, Anthropic]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://www.decodingdiscontinuity.com/p/nscale-anthropic-compute-financing'
source_type: deep-dive
author: 'Raphaëlle d''Ornano (Decoding Discontinuity)'
published: '2026-10-06 11:28 UTC (22:28 Sydney, 6 Oct)'
propagated_to: [NBIS, NVDA, SPCX]
---

# Nscale Anthropic Compute Financing Chain at Monarch and the IPO Price

## Thesis Delta

Consensus reads the Nscale S-1 book ($103B+ contracted, Anthropic $44.6B, Microsoft $43.8B) and a reported IPO target of up to $35B as proof that frontier-lab offtake is bankable demand, and imports that read into public neocloud comps for [[Theses/NBIS - Nebius Group]] (Full). Decoding Discontinuity's 6 Oct deep-dive implies the opposite split: only the **Microsoft** chain is financed (about $6.49B of deferred revenue from prepayments plus lender facilities underwritten on Microsoft acceptance), while the **Anthropic** Monarch chain carries **no prepayment, no credit support, no committed financing, stricter uptime terms and termination rights for missed deadlines**. The author would cap Nscale equity at about $15B, and only after three gates clear. For NBIS that converts Insight #5 (customer prepayment as the escape from the DDTL trap) from a Nebius-specific claim into a sector-wide pricing rule: **prepaid hyperscaler paper is financeable, unprepaid frontier-lab paper is not yet**. It also gives Outstanding Q#7 (does prefund step 50→10?) its first outside print: the largest frontier lab is offering **0% prefund** to a supplier that cannot self-fund. No conviction or status change. No Conviction Trigger fires.

## Summary

Raphaëlle d'Ornano's companion essay to a paid institutional report (the essay itself is a free, complete public post) treats Nscale's IPO as the supplier-side view of what she has called Anthropic's "Compute Trap". Her argument is that Anthropic solved its compute-access problem by committing to more capacity than any lab before it, and has so far managed the financing burden by moving it onto suppliers' balance sheets. Nscale's S-1, filed 18 September for a New York listing, lets investors see what one of those suppliers is carrying. The filing sets no price or share count. The Financial Times reported a target valuation of up to $35B, more than twice the $14.6B March Series C mark. The essay's question is how much of an unfinished delivery chain that valuation already prices.

The mechanism is a "credit chain". A customer commitment has to persuade builders and equipment vendors to commit, financiers to fund, and the customer to accept the finished capacity. A large contract signals expected demand. It does not prove each step is financeable. Nscale's book shows two chains at different stages. The Microsoft chain is advanced: prepayments sit in deferred revenue, lenders funded GPU facilities in Ward County ($1.85B) and North Carolina ($1.2B) against Microsoft's acceptance of delivered capacity, Norway and Iceland carry project debt, and Dell framework agreements include $2.54B of equipment rent. The Anthropic chain is not: the S-1 discloses no comparable prepayment or financing for the four Monarch tranches. Nscale must use best efforts to obtain qualifying financing, had no binding commitments, must place GPU orders within a set window, deliver four tranches by redacted dates, pass acceptance, and meet stricter uptime terms than its other contracts. Anthropic pays nothing before a tranche is accepted, and can terminate if certain delivery deadlines are missed. The author's conclusion: the $44.6B is a contractual commitment, not operating backlog. Anthropic's own footnotes describe it as a non-cancelable spend obligation. The two companies' filings therefore describe the same contract from opposite ends.

Monarch, the 2,250-acre West Virginia campus, is where the gap is physical. The growth narrative cites up to 8 GW of gross behind-the-meter power potential, 2 GW of generation by H1 2028 and a longer runway to more than 6.5 GW of IT load. The acquisition accounting is starker. Nscale bought AIPCorp (which held Monarch) on 31 March 2026 for $792.6M, mostly in Series C shares, and booked it as an asset purchase of a "prospective data center site" with "no outputs". $743.4M was assigned to power rights using "megawatt-based market benchmarks", about $0.37M per gross MW of the planned 2 GW first phase. That is a price for development rights, not delivered power. Between the rights and electricity sit permits, generation design and commissioning, gas at commercially viable prices, and Caterpillar as generator supplier. The author fills the timeline from state records: West Virginia published a draft air-permit notice for 864 gas engines on 29 September, the public meeting is 26 October, written comments close 30 October, and the notice anticipates startup in April 2027. The supplying pipeline targets year-end completion. No gas supply contract has been disclosed. Anthropic has taken 460 MW of the first phase's 1.37 GW of IT load, leaving 910 MW without a disclosed tenant. A prior non-binding Microsoft LOI for 1.35 GW lapsed over the summer, with no reason given in the S-1.

The valuation section is the essay's sharpest contribution. The report puts Nscale at $12–22B EV and $11–20B equity, centred near $15B. That centre sits above an owned-power cash-flow case of $6–13B because the market pays a premium for financed megawatts, at margins seen at CoreWeave but not yet at Nscale, and the author accepts that premium only on the lender-underwritten Microsoft book. At assumed rented-site margins of 50–60% (unreported by Nscale), equity is $2–8B, largely land. If Monarch earns owned off-grid power margins and clears financing, permit and gas hurdles, its value rises to $6–13B. If every contract earns peer-best margins, the upside case is $16–22B. The ~$15B is framed as a ceiling, payable only once (1) Anthropic financing is committed with named counterparties, (2) more than 120 MW is energised and delivered rather than guided, and (3) Monarch holds a final air permit and a signed gas-supply agreement. At up to $35B, buyers would pay "a GPU-cloud multiple for unfinanced megawatts and a tenanted-land price for Monarch's unlet expansion runway". The author lists five disclosures the amended S-1 (expected mid-October) must carry, and closes with near-term tests: the 26 October permit meeting, a reportedly targeted November listing, and year-end energised-capacity disclosure.

## Framework / Mental Model

**Framework: the supply-side credit chain (with a staged value-of-a-megawatt ladder).**

Components:
1. **Customer commitment**: signed contract value. Signals expected demand only; it is the first link, not proof of the chain.
2. **Customer credit support**: prepayment, deposit, letter of credit, guarantee or acceptance-based payment. This decides whether lenders will underwrite the next links. Microsoft provides it; Anthropic (per unredacted S-1 text) does not.
3. **Project financing**: debt or equity committed against the commitment, such as Microsoft-backed GPU facilities. Absent for Monarch.
4. **Permits and power**: air permits, generation, gas supply, interconnect. At Monarch these are draft permit, pipeline under construction, and no gas contract.
5. **Construction and equipment commissioning**: GPU orders within a window, data-center build.
6. **Customer acceptance**: the trigger for revenue under the Anthropic tranches, under stricter uptime terms.
7. **Margins and repeatability**: proof that delivered capacity earns returns that justify the build, and that each completed campus makes the next easier to finance.

Methodology: follow the milestones in sequence and value only the links that are actually done. If any link weakens, risk shifts back to counterparties, timing, or the capital needed to keep building, as Oracle's force-majeure notice on Project Jupiter illustrates. The companion **value-of-a-megawatt ladder** prices power by stage. Pre-permit rights are worth a few hundred thousand dollars per MW (Monarch is about $0.37M). Value rises as permits, financing and a creditworthy tenant attach. Even energised power can be worth less than build cost without a tenant. The valuation corollary is to pay a GPU-cloud multiple only for lender-underwritten megawatts, an owned-power cash-flow multiple for financed off-grid power, and land value for untenanted runway.

Re-application to the vault: the same ladder can be run on Nebius's ~4.5–5 GW contracted versus ~170 MW YE2025 active (NBIS Q#1), and on SpaceX Colossus capacity leased to Anthropic.

## Evidence

**Nscale operating base vs contracted book** (S-1 figures as relayed by the author; "DD" = Decoding Discontinuity)

| Metric | Figure | Share | Tag |
|---|---|---|---|
| H1'26 revenue / net loss | $140.6M / $1.02B | — | [1×: S-1 filing via DD] (matches [[Research/2026-09-19 - NBIS - Nscale S-1 NSCL IPO Filing Peer - news]]) |
| Contracted value (founder letter) | >$103B (from $100M) | — | [1×: S-1 filing via DD] |
| Microsoft SOWs (Sep 2025–Apr 2026, through 2033) | $43.8B | — | [1×: S-1 filing via DD] |
| Anthropic agreements (four) | $44.6B | MSFT + Anthropic ≈ 85% of book | [1×: S-1 filing via DD] |
| Largest (unnamed) customer | 52% of H1'26 revenue | — | [1×: S-1 filing via DD] |
| Book tied to active capacity (31 Aug) | $2.6B | ~2.5% | [1×: S-1 filing via DD] |
| Live vs signed power (31 Aug) | 55 MW vs 1,370 MW | ~4% | [1×: S-1 filing via DD] |
| Live power at Nscale-owned sites | 7 MW | ~13% of live | [1×: S-1 filing via DD] |
| Active vs contracted GPUs | 25,000 vs 461,000 | ~5.4% | [1×: S-1 filing via DD] |
| Equipment + construction commitments vs cash (30 Jun) | $27.5B vs $1.5B, before Monarch GPU orders | — | [1×: S-1 filing via DD] |

**The two credit chains**

| Item | Microsoft chain | Anthropic (Monarch) chain | Tag |
|---|---|---|---|
| Customer prepayment | ~$6.49B deferred revenue (30 Jun), almost all Microsoft | None disclosed; pays nothing pre-acceptance | [1×: S-1 filing via DD] |
| Lender financing | Ward County $1.85B; North Carolina $1.2B, vs MSFT acceptance | No binding commitments; "best efforts" | [1×: S-1 filing via DD] |
| Other supports | Norway/Iceland project debt; Dell $2.54B equipment rent | "Plan involving multiple financing sources" (unspecified) | [1×: S-1 filing via DD] |
| Delivery terms | — | GPU orders within set period; four tranches, redacted dates; acceptance; stricter uptime | [1×: S-1 filing via DD] |
| Exit rights | — | Anthropic may terminate on certain missed deadlines | [1×: S-1 filing via DD] |
| Going concern | Funding plan initially raised substantial doubt; capex can be deferred, reduced or cancelled | — | [1×: S-1 filing via DD] |

**Monarch campus, accounting, permits**

| Item | Figure | Tag |
|---|---|---|
| Site | 2,250 acres, West Virginia; up to 8 GW gross BTM potential | [1×: S-1 filing via DD] |
| Generation target | First 2 GW by H1 2028; runway >6.5 GW IT load | [1×: S-1 filing via DD] |
| AIPCorp acquisition (31 Mar 2026) | $792.6M stated consideration, mostly Series C shares; asset purchase, "no outputs" | [1×: S-1 filing via DD] |
| Power-rights value | $743.4M ≈ $0.37M per gross MW (on 2 GW) | [1×: S-1 filing via DD; DD calc] |
| Draft air permit | 864 gas engines; notice 29 Sep 2026 | [1×: WV state filing via DD] |
| Public meeting / comments close | 26 Oct / 30 Oct 2026 | [1×: WV state filing via DD] |
| Anticipated startup (permit notice) | April 2027 | [1×: WV state filing via DD] |
| Gas pipeline / supply contract | Under construction, year-end target / none disclosed | [web: decodingdiscontinuity.com · 1×] |
| Anthropic share of phase 1 IT load | 460 MW of 1.37 GW; 910 MW untenanted | [1×: S-1 filing via DD] |
| Prior Microsoft LOI | 1.35 GW, non-binding, lapsed over summer | [1×: S-1 filing via DD] |

**Valuation and comparables**

| Item | Figure | Tag |
|---|---|---|
| Reported IPO target | Up to $35B (FT) vs $14.6B Series C (Mar 2026) | [1×: FT via DD web] |
| DD EV / equity range | $12–22B / $11–20B; centre ~$15B | [web: decodingdiscontinuity.com · 1×] |
| Owned-power cash-flow case | $6–13B | [web: decodingdiscontinuity.com · 1×] |
| Rented-site case (50–60% margin, unreported) | $2–8B equity | [web: decodingdiscontinuity.com · 1×] |
| Peer-best margin upside | $16–22B | [web: decodingdiscontinuity.com · 1×] |
| Ceiling gates | Anthropic financing committed; >120 MW energised and delivered; final air permit + gas contract | [web: decodingdiscontinuity.com · 1×] |
| Fermi America | 2025 IPO ~$14.8B equity value → ~$2.58B mkt cap / ~$3.11B EV (2 Oct 2026); TensorWave lease, no revenue until delivery | [web: decodingdiscontinuity.com · 1×] |
| Oracle Project Jupiter (NM) | 2.45 GW Bloom fuel cells; pipeline delayed to Feb 2027; Sep force-majeure notice to defer payments if 2028 target missed | [web: decodingdiscontinuity.com · 1×] (see [[Research/2026-09-25 - NBIS SPCX - Oracle Blue Owl Force Majeure Stargate NM - news]]) |
| Timing | Amended S-1 expected mid-Oct; November listing reportedly targeted | [web: decodingdiscontinuity.com · 1×] |

**Five disclosures the author demands in the amended S-1**: Anthropic longstop length; financing status of each tranche and its sources; any Anthropic credit support; the financing-cost assumption behind the fixed price; Anthropic's share of contract value and planned capex [web: decodingdiscontinuity.com · 1×].

## Contradiction Check

**[[Theses/NBIS - Nebius Group]] (Full).** *Supports* Insight #5 and *sharpens* Insight #2. The author accepts a GPU-cloud premium only on the Microsoft book "where a lender has underwritten the capacity". That is the vault's own claim that customer prepayment, not contract size, separates financeable neocloud paper from DDTL-trap paper, now applied by an outside analyst to price a peer. It strengthens the case that NBIS's ~70% prepaid Q2 deals and Microsoft/Meta advances deserve a different quality rating. *Challenges* the Q#7 assumption set (prefund stepping 50→30→20→10 as halls get larger). The first large frontier-lab contract with visible terms carries **0% prefund, no credit support and termination rights**, and it was offered to a supplier that cannot self-fund. If NBIS's 5 GW book has to be filled with lab paper on Monarch-like terms, prefund could collapse well before the modelled glide path. That pushes more of the $22B primary [est.] into equity or debt and moves the CLOSE trigger (capex funded primarily by GPU-collateralised debt) from a tail toward a live question for any lab-anchored hall. This is a peer observation, not a Nebius print, so no trigger fires.

*Supports* Outstanding Q#1 / Insight #1 methodology. Nscale's 55 MW live of 1,370 MW (~4%), 7 MW owned, 25k of 461k GPUs, and the author's gate of ">120 MW energised and delivered, rather than guided" are the same energised-versus-contracted discipline the thesis applies to Nebius's ~170 MW YE2025 base against its 800 MW–1 GW YE2026 target. *Sharpens* the Industry Context paragraph "Nscale is a lighthouse, not the clearing price". The ~$7.30 Monarch hour is a **fixed price struck before financing**, which the author calls "a bet on the rate at which the financing eventually arrives". The lighthouse rate is therefore an upper bound on Nscale's realised return, not a floor, which further weakens any read of it as the Rubin clearing price. *Position-risk read* (Risk #7, Q#6): if NSCL prices near $35B, the market is paying for contracted rather than energised MW, a supportive comp for NBIS's premium. A pricing well below that, or a Fermi-style post-IPO collapse (~$14.8B to ~$2.58B), would be the AI-infra risk-off channel that hits NBIS's multiple first. Mental-model lenses: [G-4] Perez frenzy ($14.6B to up to $35B in roughly six months on 55 MW live); [G-1] reverse-DCF (do not import $35B or $103B into NBIS EV math); [G-10] 5 GW self-fund base rate (Nscale's $27.5B commitments against $1.5B cash is the base-rate outcome for a developer without prepay).

**[[Theses/NVDA - Nvidia]] (Medium).** *Challenges* the demand-conversion read under Risk #11 (third-party AI infrastructure financing cycle). Nvidia-side disclosures count Nscale inside >$180B of Anthropic cloud and neocloud contracted value ([[Research/2026-09-29 - NBIS NVDA - Anthropic Cloud Neocloud Contracts 180B - news]]). This source says the Monarch tranche of that demand has no committed financing for the GPU orders it requires, and Nvidia has already stepped in as financier and guarantor ([[Research/2026-09-25 - NBIS NVDA - Nscale Nvidia 3p1B Financing Going Concern - news]]). Either third-party lenders close the gap, or Nvidia's own balance sheet sits deeper in the chain, or the Monarch GPU order slips. That is a financing-layer timing risk to the Rubin ramp, not a CUDA or share challenge. Honest read: incremental to a risk the thesis already names.

**[[Theses/SPCX - SpaceX]] (Medium, light).** *Supports* the Key Non-consensus Insight "Demand is printed; capital recovery is not". Anthropic's Nscale terms (termination on missed deadlines, nothing paid pre-acceptance, no credit support) fit the same pattern as Colossus capacity under 90-day post-ramp termination rights: Anthropic structures paper so suppliers carry duration and delivery risk. The distinction that matters for SPCX is balance sheet. SPCX can carry unprepaid Anthropic paper on ~$100B cash, while Nscale needs outside capital to perform. The "first CSA termination cascade" LOW trigger is untouched.

**Weak-match context (not holdings):** [[Theses/CRWV - CoreWeave]] (the author's margin benchmark for financed MW); [[Theses/BE - Bloom Energy]] (Project Jupiter's 2.45 GW fuel-cell swap and the air-permit risk the BE thesis already flags); [[Theses/ORCL - Oracle Corporation]] (force-majeure precedent); [[Sectors/Neoclouds & GPU-as-a-Service]]; [[Sectors/Data Center Power & Cooling]]; [[Macro & Technology/AI Datacenter Financing Mechanism Design]] (customer-credit tranche in the financing template).

**Signal caveat:** a single-author analytical post that relays S-1 and state-record facts and adds its own valuation. The S-1 facts are partly continuous with prior vault notes. What is new is the two-chain split, the Monarch accounting and permit calendar, the Anthropic contract-term detail, and the independent ~$15B ceiling. Treat the valuation as one analyst's view `[1×]`.

## Source Excerpts

Also reported by: none fetched. The up-to-$35B valuation is attributed by the author to the Financial Times and was not independently fetched. Prior vault coverage of the S-1 core facts: [[Research/2026-09-19 - NBIS - Nscale S-1 NSCL IPO Filing Peer - news]], [[Research/2026-09-25 - NBIS NVDA - Nscale Nvidia 3p1B Financing Going Concern - news]], [[Research/2026-08-27 - NVDA NBIS - Nscale 45B Vera Rubin Anthropic - news]].

> "Microsoft's prepayments and the financing raised against them have supported capacity; Anthropic's $44.6 billion Monarch commitment still depends on Nscale securing capital and delivering the campus."

> "Nscale had 55 MW running against 1,370 MW signed, roughly 4 percent; only 7 MW of the running capacity was at sites Nscale owned."

> "Anthropic pays nothing before a tranche is accepted; the unredacted terms disclose no prepayment or credit support."

> "That makes the $44.6 billion a contractual commitment, not operating backlog."

> "They record $743.4 million for Monarch's power rights, valued using 'megawatt-based market benchmarks.' Against the planned 2 GW first phase, that comes to about $0.37 million per gross megawatt: a value for development rights, not delivered power."

> "We would cap our equity value at about $15 billion, and pay even that only once three conditions are met."

> "At a reported IPO valuation of up to $35 billion, investors would be paying a GPU-cloud multiple for unfinanced megawatts and a tenanted-land price for Monarch's unlet expansion runway."

> "A fixed-price GPU-services contract with no financing is a bet on the rate at which the financing eventually arrives."

> "So far, it has managed the second by moving much of the financing burden onto other balance sheets."
