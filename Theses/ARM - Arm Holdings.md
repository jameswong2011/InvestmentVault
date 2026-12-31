---
publish: true
date: 2026-06-09
tags: [thesis, semiconductors, compute-ai-accelerators, cpu-ip, ARM]
status: draft
conviction: low
sector: Compute & AI Compute Accelerators
ticker: ARM
source: FY2026 full-year + Q4 FYE26 results (May 2026) + AGI CPU "Phoenix" launch (Mar 24, 2026) + FTC antitrust investigation opened (May 15, 2026) + Qualcomm/Nuvia litigation final judgment (2025) + sell-side coverage + vault sector/research context
key_metrics_last_refreshed: 2026-12-31
---

# ARM — Arm Holdings plc

## Summary


Datacentre royalty revenue doubled year on year, yet all royalty revenue rose only 8% to $670m while licensing and other revenue increased 50% to $773m. Arm can collect more per server from higher-volume customers without improving the blended royalty per chip, and a large licence quarter can flatter group growth without producing the same recurring economics. [Arm Q2 FY27 shareholder letter](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000141/exhibit992fye27q230-sepx26.htm).

### Earlier underwriting and evidence

The market is celebrating ARM crossing ~50% hyperscaler CPU share and launching its first in-house chip (the AGI CPU, codenamed Phoenix) as a clean datacenter-AI growth story, tripling the stock to ~$412 (+277% YTD) at ~200x forward EPS, ~80x EV/sales, and ~38% above the $245 mean analyst target. This re-rating conflates **ISA share with royalty capture** and prices the vertical-integration pivot as pure upside while ignoring that ARM is funding it by spending the one asset that made the IP model work: ecosystem neutrality. ARM's highest-value datacenter customers (NVIDIA's custom Olympus core, Qualcomm's Nuvia-derived Oryon, Apple, and increasingly Google/Amazon in-house silicon) are designing away from stock Neoverse onto Architecture Licenses that pay lower per-chip royalties, so the 50%-share headline overstates dollar capture per high-end socket. The AGI CPU competes head-on with the same Graviton/Axion/Cobalt/Vera licensees that drive the share; the FTC opened a formal antitrust probe (May 15, 2026) into whether ARM is degrading those licenses; and ARM lost the Qualcomm/Nuvia case meant to force higher royalties. Conviction is **low**: the franchise is elite (98.3% gross margin, 22M+ developers, 350B+ cumulative chips, third straight year of 20%+ revenue growth) and the rate×content royalty engine (Armv9 ~5% vs ~2.5–3% for v8; CSS >10%) is genuinely durable, but at ~200x forward earnings with operating margin already declining (43.0% from 46.7%) and $882M FCF (~0.2% yield), the price embeds flawless multi-year execution of a strategy that is simultaneously antagonizing the ecosystem and inviting RISC-V defection. Negative skew at this entry; a great franchise at a broken price.

## Key Non-consensus Insights

**1. ISA share ≠ royalty capture: the "50% datacenter share" headline is mispriced as proportional dollar capture.** ARM crossed ~50% hyperscaler CPU share in 2026 (from ~15% in 2024) and datacenter royalty more than doubled YoY, but the customers driving that share are precisely the ones minimizing per-socket royalty. The frontier designs its own cores under Architecture License Agreements (ALAs), which carry lower per-chip royalties than ARM's higher-value Cortex/Neoverse Technology Licenses (TLAs) and far below CSS (>10%): NVIDIA abandoned stock Neoverse V2 (Grace) for a custom Olympus core in Vera, and the vault's [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]] documents the Grace branch-predictor bottleneck as the engineering reason; Qualcomm's server push runs on Nuvia-derived Oryon (custom), and Apple has designed custom for a decade. CSS at >10% royalty captures the long tail that does not want to design cores (AWS Graviton, Google Axion, Microsoft Cobalt take Neoverse), but the highest-ASP, highest-volume frontier sockets are migrating to the lowest-royalty license type. The market reads "ARM is in every AI server" and assumes royalty scales with share; the mechanism diverges: share rises on ALAs while dollar capture per premium socket compresses.

**2. The AGI CPU is a defensive admission that pure-IP cannot capture the datacenter value ARM created, executed by spending 35 years of neutrality, rather than optionality (bull) or simple margin dilution (Morgan Stanley bear).** ARM earns ~5% on a Neoverse-based datacenter chip; the chip vendor or hyperscaler keeps the other 90%+. By shipping its own 136-core Neoverse V3 silicon (Phoenix, Meta as lead co-developer; OpenAI/Cerebras/Cloudflare launch partners; >$2B demand booked for FY27–28, double the initial forecast), ARM attempts to capture the full ASP at 40–50% chip gross margin, 10–20x more dollars per socket than royalty. But this ends the neutrality that let licensees build on ARM without fearing it, and it competes directly with Graviton/Axion/Cobalt/Vera. ARM is signaling it no longer believes IP royalties can monetize the inflection, choosing to grab downstream value at the cost of the upstream trust that underwrites the entire royalty base, rather than pure TAM or pure dilution. The FTC probe (May 15, 2026) and the structural RISC-V hedging by Meta and Qualcomm are the first installments of that cost.

**3. ARM's royalty growth is a rate×content tax on compute, not a unit story: more durable than the unit-volume bears fear, but more concentrated than the annuity bulls believe.** Smartphone units are guided to "flip negative" (DRAM scarcity rippling into handsets), yet Q4 royalty grew 11% because Armv9 (~5% royalty vs ~2.5–3% for v8) and CSS (>10%) raise dollars-per-device even as units stall, the same content-inflation mechanism that lets TSMC and Broadcom grow through flat unit cycles. Armv9 is only ~31% of royalties (it just passed v7; v8 is still 44%), so the rate-mix tailwind has years left to run irrespective of the handset cycle. The nuance cuts both ways: this insulates ARM from the unit cycle (good), but the incremental growth is concentrating in datacenter, a handful of hyperscalers who are simultaneously ARM's largest competitive threat (custom cores, RISC-V orchestration, their own chip ambitions). The royalty base is shifting from a diversified 350B-chip mobile/IoT annuity toward a concentrated, contested datacenter cohort.

**4. The Qualcomm loss + AGI CPU competition + FTC probe form a compounding ecosystem-trust erosion that is the real RISC-V accelerant: a slow burn the market is not pricing.** ARM sued Qualcomm to force a renegotiation (higher royalties) after the Nuvia acquisition and lost decisively (Dec 2024 jury; 2025 final judgment that neither Qualcomm nor Nuvia breached the ALA; new-trial denied), establishing that architecture licensees have more latitude than ARM wanted: a roadmap for others to minimize royalties. Qualcomm's countersuit (interference, breach) trials March 2026. Simultaneously ARM now competes with its licensees (AGI CPU) and faces an FTC antitrust investigation (opened May 15, 2026) into whether it degrades the very licenses Apple/Qualcomm/NVIDIA depend on. RISC-V is at ~25% global penetration; Qualcomm bought RISC-V server-CPU designer Ventana, Meta bought Rivos and uses RISC-V for MTIA orchestration, NVIDIA embedded 40+ RISC-V microcontrollers in Blackwell/Rubin and is porting CUDA to RISC-V hosts. RISC-V does not displace ARM in servers/phones today; it wins greenfield where no software incumbency exists and where royalty cost matters at scale. Every neutrality breach pushes more of that greenfield to RISC-V. The market treats RISC-V as a distant tail risk; the AGI CPU just shortened the fuse.

**5. SoftBank's ~90% ownership makes ARM a momentum vehicle with a structural supply overhang: the ~200x multiple is partly a float-scarcity artifact, not a pure fundamental verdict.** Float is ~10% (~100M shares, ~$14B), turning over roughly every 16 trading days; the stock tripled in 2026 on a base the mean sell-side target ($245) sits ~38% below. Thin float amplifies moves in both directions and lets a small marginal buyer set a price disconnected from any DCF. SoftBank simultaneously needs capital for OpenAI (>$30B committed), the $6.5B Ampere acquisition, and Stargate; any secondary to fund those ambitions is a direct supply overhang on the 10% float. The fundamental bulls model ARM on royalty CAGR; a meaningful share of the current price is the scarcity premium of an 87–90%-locked register, a position risk that reverses violently if SoftBank monetizes or float expands.

## Outstanding Questions

**1. Can ARM convert ISA share into royalty-dollar capture, or does the frontier's ALA/custom-core migration cap blended datacenter royalty rate?** Resolution: datacenter royalty-per-chip trajectory and whether CSS attach grows faster than ALA share among the top-10 datacenter customers. The 50%-share narrative is unfalsifiable as a thesis until the blended $/socket is disclosed or modellable.

**2. Does the AGI CPU convert the >$2B FY27–28 order book into margin-accretive revenue, or does channel conflict cause hyperscalers to slow-walk it to protect their own silicon?** Resolution: whether AWS/Google/Microsoft publicly endorse the AGI CPU alongside their Graviton/Axion/Cobalt roadmaps (validation) or stay silent / counter-position (conflict materializing). First volume shipments end-2026; material revenue from 2028.

**3. What does the FTC antitrust investigation (opened May 15, 2026) actually constrain?** A consent decree limiting ARM's ability to differentiate license terms, raise royalty rates, or compete with licensees would damage both the rate-uplift story and the AGI CPU economics simultaneously. Resolution: FTC complaint, settlement, or closure over the next 6–18 months.

**4. How fast does RISC-V cross from embedded/greenfield (25% penetration) into ARM's royalty-bearing core markets?** Resolution: Qualcomm/Ventana server-CPU timeline, Meta/Rivos production deployment, automotive standardization (Quintauris: Bosch/Infineon/NXP/Qualcomm). RISC-V in servers/phones is the question that breaks or confirms the royalty-base durability.

**5. Is the $882M FCF / declining-operating-margin profile a temporary AGI-CPU investment phase or a structural reset?** Operating margin fell 46.7%→43.0% on 33% opex growth (R&D hiring). Resolution: FY27–28 operating-margin trajectory: does it re-expand once the chip platform is built, or does funding a 40–50%-GM silicon business permanently dilute the 98%-GM IP model?

**6. What is the recoverable value of Arm China (~24% of revenue, 48% ownership, governance outside ARM's control)?** A forced impairment, revenue-recognition change, or export-control escalation would hit roughly a quarter of the top line. Resolution: 20-F disclosure evolution; any change in the Arm China commercial/governance arrangement.

**7. Can any reasonable DCF support ~200x forward / ~80x EV/sales, or is the stock dependent on continued multiple expansion plus float scarcity?** Resolution: back-solve the royalty CAGR and terminal operating margin required to justify $412 at a normal discount rate, and stress how much downside exists if growth normalizes to the guided ~20%.

**8. Does SoftBank monetize any of its ~90% stake in the next 12–24 months to fund OpenAI/Stargate/Ampere?** A secondary expands the float and removes the scarcity premium embedded in the current price. Resolution: SoftBank capital-allocation disclosures; any registered secondary or block sale. → Data point 2026-11-22: Son shopped financing for a ~$1T SK hynix buyout (~29x SoftBank's standalone cash of ~$34B [est.]) in a month SoftBank stock fell 31%, and SoftBank has raised its Arm-share-backed loan limit to $25B [1×: Chosunbiz]. Arm is the obvious collateral for any future large move (margin loan, block or secondary), nudging the monetisation-overhang probability up; the deal itself is dead ([[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]]).

## Business Model & Product Description

ARM is the toll-collector on the world's instruction sets, closer to a Visa/Mastercard of compute (a standard everyone must transact on, paid a small percentage of each transaction) than to a chipmaker. It designs CPU instruction-set architectures (the Armv8/Armv9 ISA) and CPU core designs, licenses them to virtually the entire semiconductor industry, and manufactures nothing (until the AGI CPU). The model has two legs:

- **Licensing, FY26 $2.31B (+25%)**: upfront fees for access to ARM IP. Two structures: **TLA** (Technology License Agreement: pre-designed Cortex/Neoverse cores and, increasingly, CSS validated subsystems; higher downstream royalty) and **ALA** (Architecture License Agreement: the ISA only; the licensee designs entirely custom cores; lower downstream royalty). The strategic up-the-value-chain move is **CSS (Compute Subsystems)**: pre-validated, semi-customizable Neoverse blocks (memory/IO/accelerator customization) carrying >10% royalties vs the 1–3% of traditional licenses.
- **Royalty, FY26 $2.61B (+21%)**: per-chip, charged as a percentage of chip ASP on every shipped chip using ARM IP. ~5% for Armv9, ~2.5–3% for Armv8, >10% for CSS. This is the annuity: 350B+ cumulative chips shipped, a record ~6.4B Arm-based chips in a single recent quarter (incl. ~4.2B Cortex-M).

**Why the two-license structure matters to the thesis:** ARM monetizes most when a customer takes a TLA/CSS (ARM does the design work, captures higher royalty); it monetizes least when a customer takes an ALA and designs its own core. The datacenter frontier (NVIDIA, Qualcomm, Apple, hyperscaler in-house) is concentrated in ALAs: the structural tension at the heart of Insight #1.

**The AGI CPU (Phoenix): the business-model break.** Announced March 24, 2026: ARM's first in-house production silicon, up to 136 Neoverse V3 cores on TSMC 3nm, targeting agentic-AI inference orchestration. Meta is lead customer and co-developer (integrating it with Meta's training/inference accelerators); OpenAI, Cerebras, and Cloudflare are launch partners. Production silicon orderable immediately; volume shipments by end-2026; material revenue from 2028. CEO Rene Haas is accelerating a ~$15B proprietary-chip revenue ambition. This converts ARM from a ~98%-GM IP licensor into a (partial) merchant chip vendor at 40–50% chip GM.

### Revenue segmentation (FY26)

| Segment | FY26 | YoY | Notes |
|---|---|---|---|
| **Royalty** | $2.61B | +21% | Per-chip % of ASP; Armv9 (~5%) + CSS (>10%) mix-up; datacenter royalty **>2x YoY**; smartphone, Edge AI, Physical AI, Cloud AI |
| **Licensing** | $2.31B | +25% | Upfront access fees; TLA/ALA/CSS; ~19 CSS licenses across ~11 companies, 5 shipping CSS chips |
| **Total** | **$4.92B** | **+22.8%** | Third consecutive year of >20% growth since IPO; non-GAAP EPS $1.77 (record); net income ~$904M (+14%) |

### End-market trajectory (Q4 FYE26 framing)

| End-market | Signal |
|---|---|
| Smartphone | ~99% ISA share; royalty up on Armv9 mix despite units guided to "flip negative" (DRAM scarcity) |
| Cloud AI / datacenter | ~50% hyperscaler CPU share (from ~15% in 2024); royalty >2x YoY; "biggest business soon" |
| Edge AI / Physical AI | Cortex-M volume (4.2B/quarter); robotics/automotive orchestration |
| Proprietary silicon | AGI CPU; >$2B FY27–28 demand booked; ~$15B ambition |

## Industry Context

**Where ARM sits in the value chain:** the architecture/IP layer *upstream* of foundries (TSMC), chip designers (Qualcomm, MediaTek, Apple, hyperscalers), and merchant CPU vendors. It is the rare layer that touches ~99% of smartphones and ~50% of hyperscaler CPUs without fabricating anything: a structural choke-point analogous to the ISA equivalent of TSMC's process monopoly. Its leverage is near-absolute in mobile (no rival ISA has the software ecosystem) and contested in datacenter (RISC-V greenfield below, x86 incumbency beside, and customers' own custom cores above).

**The competitive map (by ISA):**

| Architecture | Position | Royalty / cost to user | Trajectory |
|---|---|---|---|
| **ARM (Armv8/v9)** | ~99% mobile, ~50% hyperscaler CPU, embedded leader | 2.5–3% (v8), ~5% (v9), >10% (CSS) of ASP | Share gaining in datacenter; rate-mix up; neutrality eroding |
| **x86 (Intel, AMD)** | Incumbent datacenter/PC; ceding share | Internal (no per-chip license) | Structurally weakening: Intel Diamond Rapids dropped SMT + cancelled 8-ch mainstream ([[Theses/INTC - Intel]]); AMD per-core lead ([[Theses/AMD - Advanced Micro Devices]]) |
| **RISC-V** | ~25% penetration (embedded/greenfield/China) | Royalty-free, open | Rising via Meta/Rivos, Qualcomm/Ventana, NVIDIA MCUs; greenfield + China + automotive |
| **In-house custom (ALA)** | NVIDIA Olympus, Qualcomm Oryon, Apple, hyperscaler | Lowest ARM royalty (ISA-only) | The frontier: compresses ARM $/socket even as ISA share rises |

**Structural forces reshaping the layer:**

1. **Agentic AI makes the CPU a co-equal compute layer.** The vault's [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]] (Sekar framework) shows tool processing is 50–90% of agentic latency on the CPU, pushing CPU:GPU rack ratios above 1:1 and expanding ARM's datacenter TAM.
2. **Hyperscaler vertical integration runs on ARM.** AWS Graviton5, Google Axion, Microsoft Cobalt are all Neoverse: ARM share gain, but captive and ALA/CSS-tilted, and the same customers are the AGI CPU's direct competitors.
3. **x86 self-harm accelerates ARM datacenter share.** Intel's SMT removal and cancelled mainstream SKU (per [[Sectors/Compute & AI Compute Accelerators]]) cede share to ARM-based designs faster than ARM's own execution would.
4. **The neutrality break is the counterforce.** AGI CPU + FTC probe + Qualcomm precedent + RISC-V adoption by ARM's own top customers form the first credible structural threat to the royalty base since the IPO.

See [[Sectors/Compute & AI Compute Accelerators]] for the full CPU-layer competitive matrix and [[Sectors/Custom Silicon & Networking Semiconductors]] for the custom-ARM-silicon design-services context (AVGO/MRVL implement hyperscaler ARM chips).

## Key Metrics

**9 December review.** [ARM price history](https://finance.yahoo.com/quote/ARM/history/): USD 153.43 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/ARM/financials/), twelve months to 2026-09-30: operating revenue USD 5.46bn, operating income USD 930m (17.0% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/ARM/cash-flow/) was USD 1.18bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market cap sensitivity | ~$164bn | $153.43 at 8 Dec × [1.070bn ordinary shares at 30 Sep](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000142/arm-20260930.htm); $412 early-June price not used |
| Equity value / FY26 revenue | ~33.4× | $164bn / FY26 $4.92bn; before net cash, not EV/revenue |
| Revenue Growth | +22.8% | Third straight year >20%; Q1 FY27 guide $1.26B ±$50M |
| Gross Margin | 95.4% | Pure-IP economics; AGI CPU silicon will dilute blended GM toward 40–50% on that revenue |
| FCF yield sensitivity | ~0.54% | FY26 non-GAAP FCF $882m against illustrative $164bn December equity value; not a forecast |
| Forward P/E | Not re-struck | June’s ~200× and a later ~72× estimate use different prices and EPS vintages; neither establishes the December trigger level |
| Royalty / Licensing | $2.61B (+21%) / $2.31B (+25%) | Datacenter royalty >2x YoY |
| Operating Margin | 17.0% | Declining: 33% opex growth (R&D hiring for AGI CPU) |
| Mean Analyst PT | ~$245 (range $120–$500) | ~38% below the ~$412 price; 28 buy / 10 hold / 2 sell (~40 analysts); Mizuho high $360→$500 |
| Armv9 mix | ~31% of royalties | Passed v7; v8 still 44%: rate-mix runway remains |
| CSS | ~19 licenses / ~11 companies; 5 shipping | >10% royalty rate; >1B Neoverse cores deployed |
| SoftBank ownership | ~87–90% | Float ~10% (~100M shares, ~$14B); turns ~every 16 days |
| Arm China | ~24% of revenue (FY23) | ARM/SoftBank hold only 48% of Arm China; governance outside ARM's control |
| Ecosystem moat | 22M+ developers; 350B+ chips shipped | Switching-cost barrier vs RISC-V |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (Armv9 mix, CSS >10% attach, AGI CPU); Gate 2 fails because the 14 Sep 2023 IPO already priced the AI pipeline ($51 / $54.5B ≈ 20× FY23 $2.68B sales) and FY26 still sits at ~80× EV/sales, so conversion is inside the multiple and the name is graded on [G-7]/[G-13]. [MC-2] SoftBank 86.4% (20-F, 21 May 2026); Son chairs the Board and the Remuneration Committee; Haas 396,007 shares (<0.04%). FY26 single-figure $60.6M; bonus on 50/50 revenue + non-GAAP OI. FY27 PSU 14× salary is 75% one-year revenue/OI/strategic + 25% three-year rTSR vs S&P 500 IT, no ROIC or CSS/chip-unit metric; VCP 425,000 PSUs on $1.0T/$1.5T/$2.0T market-cap by 31 Mar 2029/30/31. Form 4 2026 is 10b5-1 sales (31,853 ADSs 25–26 Mar), no clustered open-market buys. [MC-3] Haas dual-reports to Son as ARM CEO (Son Chairman since Mar 2018) and, from 20 Apr 2026, as part-time SBGI CEO over SoftBank's chip/AI book: hop-count of 1 at the owner interface, bandwidth tax at the product interface. [MC-7] 9,584 employees (31 Mar 2026; 8,058 engineering; 7,096→8,330→9,584) is a product/functional IP org past the ~5,000 matrix heuristic; FY26 $8M engineering-alignment restructure. [MC-6]/[G-10] 9.6k-head entropy plus a $15B merchant-silicon new-venture is the destruction base rate a market-cap VCP does not beat. Swing: whether Son-duration converts CSS/AGI-CPU without the FTC/neutrality tax already in the thesis.

## Bull Case


The [USD 153.43 on 08 December](https://finance.yahoo.com/quote/ARM/history/) quote replaces the early-June $412 reference. A lower entry valuation and rising datacentre royalties restore the possibility of upside without a move into merchant CPUs; a separately disclosed customer and meaningful AGI shipments would add a distinct product profit stream rather than another valuation multiple on the existing ISA.

ARM compounds revenue 20%+ for years as the Armv9 mix (still only 31% of royalties) plus CSS (>10% rate) plus datacenter (royalty >2x, ~50% share) override flat smartphone units; the rate×content engine grows through any handset cycle. The AGI CPU adds a genuinely new TAM at chip-scale dollars: CEO Haas is accelerating a ~$15B proprietary-silicon ambition, with >$2B already booked for FY27–28 (double the initial forecast) and Meta co-developing. The 98.3%-GM IP base plus a 22M-developer / 350B-chip ecosystem means RISC-V cannot displace ARM where software incumbency exists (servers, phones); it stays contained to greenfield. Agentic AI structurally lifts CPU:GPU ratios (Sekar), and x86 self-harm (Intel) hands ARM datacenter share without ARM needing flawless execution. If ARM holds ~20–25% revenue CAGR to ~$10B+ by FY29 and the AGI CPU proves the vertical model is additive rather than ecosystem-destructive, the multiple is "earned" by growth + optionality and the equity compounds with earnings. ~$10B revenue FY29 at a sustained premium multiple supports the Street-high ~$500 target; the bull does not need multiple expansion, only continued execution.

## Bear Case


Management describes up to $2bn of AGI CPU revenue over FY27–28, a target rather than booked sales. If a first-party CPU displaces a licensee design or adds working capital without earning comparable returns, sales can increase while blended margins and the willingness of licensees to co-invest deteriorate.

At ~$412 (~200x forward, ~80x EV/sales, +277% YTD, ~38% above the mean target) ARM is priced for perfection plus a successful pivot that is actively destroying the conditions for perfection. Royalty-dollar capture compresses as the frontier (NVIDIA Olympus, Qualcomm Oryon, Apple, hyperscaler custom) migrates to lowest-royalty ALAs: "50% share" becomes a vanity metric while blended $/socket falls. The AGI CPU triggers three simultaneous problems: (i) **margin dilution**: 40–50% chip GM vs 98% IP, with operating margin already down 46.7%→43.0%; (ii) **channel conflict**: Graviton/Axion/Cobalt customers slow-walk ARM IP and accelerate RISC-V (Meta/Rivos, Qualcomm/Ventana); (iii) the **FTC probe** (May 15, 2026), which can impose license-term remedies that hit both the rate-uplift story and the chip economics. Smartphone units go negative and DRAM scarcity caps high-end device adoption into FY27. FCF is $882M, a ~0.2% yield on a ~$410B+ cap. When AI multiples compress (the sector already wobbled on Broadcom's cautious outlook plus rates), a 90%-SoftBank-owned, 10%-float momentum stock retraces violently, and a SoftBank secondary to fund OpenAI/Stargate adds supply. A re-rating to even ~60–80x forward (still rich) on normalized ~20% growth roughly halves the stock toward the $200–245 analyst range; an FTC remedy or a flagship RISC-V defection takes it lower.

## Catalysts


The Q2 report supersedes the July catalyst. Royalties doubling is not two disclosed increases in royalty per chip, and the up-to-$2bn target is not two named hyperscaler endorsements beyond Meta. The full HIGH test remains unconfirmed; do not infer the >150× LOW multiple from the obsolete $412 price or a competing ISA commitment from discussion alone.

Earlier catalyst calendar (dates and expectations as originally recorded):

**Positive:**
- **Q1 FY27 print (~late Jul / early Aug 2026)**: datacenter royalty-per-chip disclosure, AGI CPU order book, Armv9/CSS mix; first read on whether share is converting to dollars.
- **AGI CPU volume shipments (end-2026)**: and any *named hyperscaler endorsement* (vs Meta-only) that would refute the channel-conflict thesis.
- **Continued x86 self-harm**: Intel Diamond Rapids stumbles ceding more datacenter share to ARM designs.
- **CSS license adds / >10%-royalty attach growth**: each new CSS company lifts blended royalty rate.

**Negative:**
- **FTC investigation developments** (opened May 15, 2026): any formal complaint or consent decree.
- **Qualcomm countersuit**: trial March 2026 (interference/breach); adverse outcome or damaging discovery.
- **RISC-V design-win announcements**: Qualcomm/Ventana server CPU, Meta/Rivos production, a flagship datacenter program moving off ARM.
- **SoftBank secondary / block sale**: float expansion removing the scarcity premium.
- **Smartphone royalty miss**: DRAM-driven unit declines undershooting the rate-mix offset.
- **AI-multiple compression**: sector-wide de-rating (rates, capex-ROI scrutiny).

## Risks

**Thesis risks (investment case is wrong):**

1. **Royalty-capture compression.** The frontier's ALA/custom-core migration means ISA share rises while blended datacenter royalty-per-socket stalls: the growth the multiple requires fails to materialize even as headline share climbs.
2. **AGI CPU channel conflict.** Competing with Graviton/Axion/Cobalt/Vera licensees drives hyperscalers to slow-walk ARM IP and accelerate RISC-V/custom alternatives: ARM trades a high-margin royalty base for a low-margin chip business and a hostile ecosystem.
3. **RISC-V crosses into royalty-bearing markets.** At 25% penetration and adopted by ARM's own largest customers, RISC-V moves from greenfield embedded into servers/automotive faster than the software-incumbency moat assumes.
4. **FTC remedy.** A consent decree constraining differential licensing, royalty increases, or competing-with-customers damages the rate-uplift and the chip strategy at once.
5. **Structural margin reset.** Funding a 40–50%-GM silicon business permanently dilutes the 98%-GM IP model rather than re-expanding once Phoenix is built.

**Position risks (thesis right, stock down anyway):**

6. **Valuation / multiple compression.** ~200x forward, trading ~38% above the mean target, ~0.2% FCF yield, highly rate-sensitive: a normalization to even a "rich" multiple implies a large drawdown independent of fundamentals.
7. **SoftBank ~90% / 10% float.** Monetization overhang plus momentum-driven volatility; the price is partly a float-scarcity artifact that reverses on any supply event.
8. **Arm China.** ~24% of revenue inside an entity ARM owns only 48% of and does not control: geopolitical/governance impairment risk on a quarter of the top line.
9. **Smartphone unit declines.** DRAM scarcity pressures the largest royalty base; if the rate-mix offset under-delivers, royalty growth disappoints.
10. **Key-person: Rene Haas as a reported Nvidia CEO candidate (added 2026-11-15).** The FT (via Tom's Hardware) reports Nvidia's board approached Haas, 'among several candidates', with no formal offer and no comment from Arm or Nvidia [1×: FT]. Haas executes the CSS / AGI-CPU pivot (OQ #2, the ~$15B proprietary-chip ambition) and is part-time CEO of SoftBank Group International; a live approach is distraction or departure risk for the person the Son-duration swing depends on, and the thesis had no key-person line. ARM fell 4.63% to $190.53 on the day [1×: Fox Business], a position-risk datapoint given the ~10% float, not a thesis input. Second-order (speculative): an Nvidia led by Arm's former CEO would be Arm's largest ALA licensee run by the architect of its compete-with-customers strategy ([[Research/2026-11-13 - NVDA ARM - Nvidia Board Reportedly Approached Arm CEO Rene Haas During Replacement Search - news]]).
- **Captive Arm head nodes can be displaced SKU by SKU (added 2026-11-18):** Google replaced its own Axion with AMD EPYC as the TPU 8TX host because tenants need SEV-class confidential computing with 'flight history'; Arm CCA exists but lacks it [1×: Semi Doped hosts]. Mild challenge to §Business 'hyperscaler vertical integration runs on Arm'. Offsets: Arm's social team says 8i Max stays on Axion, head-node volume rides TPU volume, and a secure Axion variant is plausible. Triggers (royalty/chip, AGI CPU endorsements, RISC-V shift) not touched. See [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]].

## Conviction Triggers

**→ HIGH if**: blended datacenter royalty-per-chip rises for ≥2 consecutive quarters **AND** the AGI CPU converts its >$2B FY27–28 order book into shipping revenue with ≥2 *named hyperscaler endorsements* beyond Meta (proving vertical integration is additive, not ecosystem-destructive) **AND** the stock has de-rated below ~80x forward. (All three: strategy works + sane price.)

**→ LOW if**: ARM trades >150x forward and >30% above the mean analyst target while operating margin continues to decline **AND** a top-5 datacenter licensee publicly commits a flagship server program to RISC-V or fully custom non-ARM ISA. (This is approximately the current state; the trigger formalizes what keeps conviction low.)

**→ CLOSE if**: the FTC issues a formal complaint or consent decree materially constraining ARM's license terms **OR** two of {Qualcomm, NVIDIA, a top-3 hyperscaler} publicly shift a flagship CPU roadmap off ARM to RISC-V: either event breaks the royalty-base durability that underwrites any valuation.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Generalist - Overview]] · [[Lens - Management and Culture]]
- **Triggers that fired**:
	- Management & Culture [MC-1] · gates: Gate 1 pass (v9/CSS/AGI-CPU feed); Gate 2 fail (IPO multiple already prices conversion at ~80× EV/sales); lens inert as conviction modifier.
	- Management & Culture [MC-2] · incentive duration: SoftBank 86.4% / Son chairs rem committee; Haas <0.04%; PSU is revenue/OI/rTSR not ROIC or CSS/chip-unit; VCP is $1–2T market-cap; Form 4 sales-only.
	- Management & Culture [MC-3] · information-hop count: Haas dual-reports to Son (ARM Chair + SBGI CEO from 20 Apr 2026): hop-1 at the owner, bandwidth tax at product.
	- Management & Culture [MC-7] · org form: 9,584-head product/functional IP org past the ~5,000 matrix heuristic; FY26 $8M engineering-alignment restructure.
	- Management & Culture [MC-6] · bureaucratic entropy: 9.6k-head growth + merchant-silicon new-venture is the attractor; no dated fighting mechanism beyond owner control.
- **Disconfirming check**: Gate 2 is already closed: the IPO multiple priced the optionality feed, so [MC-2] owner-duration plus [MC-3] hop-1-to-Son is a cue to disconfirm, not to raise conviction. [MC-6]/[G-10]: most corporate new-venture pursuit destroys value; ARM's $15B merchant-silicon ambition is the reference-class destruction case (IP licensor → chip vendor) and a market-cap VCP does not beat it. Single falsifier remains the thesis CLOSE trigger: FTC consent decree or two of {Qualcomm, NVIDIA, a top-3 hyperscaler} shifting a flagship CPU off ARM.

## Related Research

- [[Sectors/Compute & AI Compute Accelerators]]: Parent sector; CPU-layer competitive matrix (Vera/Venice/Diamond Rapids/Graviton/Axion/Cobalt/Phoenix)
- [[Sectors/Custom Silicon & Networking Semiconductors]]: AVGO/MRVL implement hyperscaler ARM silicon; AGI CPU competes with the in-house chips they build
- [[Theses/NVDA - Nvidia]]: Grace (stock Neoverse V2) → Vera (custom Olympus); the royalty-capture-compression exhibit; ARM ALA licensee
- [[Theses/AMD - Advanced Micro Devices]]: x86 datacenter competitor (Venice); the action-CPU counter to ARM reasoning-CPU positioning
- [[Theses/INTC - Intel]]: x86 incumbent ceding datacenter share to ARM designs (Diamond Rapids SMT regression)
- [[Theses/AVGO - Broadcom]]: designs/implements hyperscaler ARM custom silicon; AGI CPU is a new competitive vector
- [[Theses/MRVL - Marvell Technology]]: implements Google Axion (Neoverse ARM CPU); custom-ARM design services
- [[Theses/TSM - Taiwan Semiconductor]]: fabricates the AGI CPU (3nm) and effectively all leading-edge ARM-based silicon
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: flagged ARM as the vault's "most thesis-worthy gap"; documents Phoenix/Venom chip-vendor pivot, Grace branch-predictor bottleneck, >1B Neoverse cores, CSS >50% of royalty projection
- [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]: Sekar 9-metric framework; Vera (custom Olympus ARM) 5/2 reasoning; agentic CPU TAM expansion
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: Google Axion (ARM) built for agentic classical-compute coexistence alongside TPUs
- [[Research/2026-03-14 - CXL Technology Adoption]]: datacenter memory-architecture context for ARM head-node CPUs
- [[AI Bubble Risk and Semiconductor Valuations]]: ARM's ~200x forward multiple is a focal point of the AI-valuation question
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce Radar 003 — CSP custom CPU / Muse VM load
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct: Arm FQ2 FY27 results 4 Nov 2026 after close; Qualcomm–Arm trial returns Q4 2026
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]] — Nvidia Vera (Armv9.2 custom cores) sold standalone as "the agentic CPU"; competes with Arm's AGI CPU for the orchestration socket
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-28 - NVDA ORCL INTC - Nvidia and Oracle Bring Vera CPU Instances Online Multi-Gigawatt OCI Superclusters Rubin HGX NVL8 Dual Xeon 6 Hosts Acceleron - news]] — Oracle AI World: multi-gigawatt OCI Vera Rubin superclusters plus GA of standalone Vera CPU instances (first hyperscaler standalone Vera); HGX NVL8 Rubin clusters on dual Xeon 6 hosts; in-house Acceleron networking replaces 'some' Nvidia networking chips; no units [Tom's Hardware]
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-12 - NVDA AMD ARM INTC - Semi Doped Jensen Huang Resigns - video-transcript]] — Semi Doped podcast: Huang resigns, Kress interim; near-term demand intact, medium-term entropy risk; succession list (Buck, Haas; Su/Tan/Cook ruled out) [opinion]
- [[Research/2026-11-13 - NVDA ARM - Nvidia Board Reportedly Approached Arm CEO Rene Haas During Replacement Search - news]] — Tom's Hardware relaying the FT: Nvidia board approached Rene Haas as a possible Huang successor, 'among several candidates', no formal offer; ARM −4.63% on the day [1×]
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]] — Semi Doped episode: TPU 8TX swaps Axion for AMD EPYC (SEV); 8i Max keeps Axion per Arm.
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]] — SoftBank's ~$1T SK hynix idea (dropped); Arm-backed loan limit raised to $25B; SoftBank −31% in November; overhang data point
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: Haas committed to Arm through 2033 (Nvidia CEO speculation); SoftBank's memory-layer interest (SK hynix sounding)
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov roundup: Arm CEO Rene Haas agreement runs to 2033 with a SoftBank role (low signal)
- [[Research/2026-11-29 - ARM - Semi Doped TIL The First ARM Chip Ran With Its Power Disconnected - deep-dive]]: ARM1 (1985) history: power efficiency came from design style under a 1 W plastic-package cost budget, not the ISA; Apple/VLSI and TI/Nokia (Thumb) pulled the architecture into products
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]] — SemiAnalysis 3 Dec: Amazon to sell Annapurna silicon — Trn3SR SRAM decode 'no longer needs Cerebras', Graviton vs Vera/x86 cost-per-core, Trainium4 8x HBM4 12-Hi, Astera Scorpio/Leo/Aries content; NVLink Fusion option on Trainium4

## Legacy Callouts

<!-- Auto-managed by /archive-callouts. Addressed callouts older than the sweep threshold (default 180 days) are moved here from their original sections as plain bulleted entries: `- **<addressed-date>** · <type> · <section> · raised <fresh-date> → <body>` with a `**Response:**` sub-bullet. Sorted descending (newest first). Do NOT hand-edit. To exempt a callout from sweeping, add `[[pinned]]` to its header in-place. -->

## Log
### 2026-12-24
- Numbers refresh: 0 metrics updated (FMP), 0 material. No mapped cell changes (deliberate leaves/unchanged values). Left unchanged: Forward P/E. Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 0 metrics updated (FMP), 0 material. No mapped cell changes (deliberate leaves/unchanged values). Left unchanged: Forward P/E. Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261217-013644).md]]

### 2026-11-26
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$196B→~$173B (Δ-11.8). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$194B→~$196B (Δ1.1). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 5 metrics updated, 0 material. Largest Δ: Fwd P/E ~91.7x→~81.2x (Δ-11.5). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Fwd P/E ~105.7x→~91.7x (Δ-13.3). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Fwd P/E ~99.8x→~105.7x (Δ5.9). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Fwd P/E ~109.4x→~99.8x (Δ-8.7). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$317B→~$260B (Δ-17.9). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Fwd P/E ~128x→~133.2x (Δ4.1). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261008-014025)]]


### 2026-09-30
- Numbers refresh: 4 metrics updated, 1 material. Largest Δ: EV/Revenue ~80x (range ~76–88x)→~58.7x (Δ-26.7). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20260930-003639)]]

### 2026-09-02
- Numbers refresh: 6 metrics updated, 2 material. Largest Δ: Fwd P/E ~149x (cited ~190x at lower price)→~105x. Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20260902-221057)]]
### 2026-06-09
- Initial thesis created. Conviction: low — the non-consensus core is that the market conflates ARM's ~50% hyperscaler CPU **ISA share** with **royalty-dollar capture**: the frontier (NVIDIA custom Olympus, Qualcomm Oryon/Nuvia, Apple, hyperscaler in-house) is migrating to lowest-royalty ALAs, so $/socket compresses even as share climbs. The AGI CPU "Phoenix" (Mar 24, 2026; 136 Neoverse V3 cores, Meta co-dev, >$2B FY27–28 booked) is a defensive vertical-integration land-grab — ARM spending 35 years of ecosystem neutrality to capture downstream dollars — not pure optionality (bull) or simple margin dilution (Morgan Stanley bear). Compounding ecosystem-trust erosion: Qualcomm/Nuvia litigation loss (2025 final judgment), FTC antitrust probe opened May 15 2026, and RISC-V at ~25% penetration with ARM's own top customers adopting (Meta/Rivos, Qualcomm/Ventana, NVDA 40+ RISC-V MCUs) — the real RISC-V accelerant. Royalty is a durable rate×content tax (Armv9 ~5% vs v8 2.5–3%, only 31% of royalties so runway remains; CSS >10%) but increasingly concentrated in a contested datacenter cohort. Low not medium: ~200x fwd / ~80x EV/sales / +277% YTD / ~38% ABOVE the $245 mean target, operating margin already declining 46.7%→43.0%, $882M FCF (~0.2% yield) — price embeds flawless execution of a strategy that is antagonizing the ecosystem; negative skew at entry. Low not avoid-entirely: elite franchise (98.3% GM, 22M devs, 350B+ chips, 3rd straight 20%+ revenue year), real datacenter inflection (royalty >2x YoY), x86 self-harm tailwind. FY26 rev $4.92B (+22.8%); royalty $2.61B (+21%); licensing $2.31B (+25%); Q1 FY27 guide $1.26B. Sector: Compute & AI Compute Accelerators. Status: draft (excluded from /catalyst, /prune, conviction drift). /thesis run. Run `/graph last`.

### 2026-07-12
- Numbers refresh: 5 metrics updated, 3 material. Operating margin 43.0%→18.3% (largest delta — FMP-sourced figure likely reflects GAAP incl. SBC drag vs the thesis's non-GAAP framing; directionally consistent with the "margin already declining" pillar). Market Cap range ~$410–435B collapsed to point estimate ~$344B; Fwd P/E ~200x→~149x; Gross Margin 98.3%→94.6%; FCF Yield ~0.2%→~0.3%. Revenue Growth left unedited (new figure rounds to same displayed text). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20260712-173508)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 0 metrics changed — Market Cap, Revenue Growth, Gross Margin, FCF Yield, Fwd P/E, and Operating Margin all round to the same displayed values as the prior pass (all deltas <0.5%). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20260712-183936)]]

### 2026-08-12
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]: Arteris/chiplet NoC interconnect thesis — adjacent to ARM chiplet royalty attach; conviction unchanged (low).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert; Gate 2 fail (IPO multiple already prices v9/CSS/AGI-CPU). Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — CSP in-house CPU acceleration + Muse agentic VM load soft-supports datacenter-CPU share narrative — not royalty-per-chip/AGI-CPU HIGH — conviction unchanged (low).

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: catalyst dating — FQ2 FY27 results 4 Nov after close; Qualcomm–Arm retrial Q4 2026 — conviction unchanged (low).

### 2026-10-19
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]]: standalone Vera racks add Arm-ISA datacenter sockets but at architecture-licence royalty rates (Insight #1) and make Nvidia a direct rival to Arm's own AGI CPU for the agentic orchestration socket (Insight #2); HIGH leg (≥2 named AGI CPU hyperscaler endorsements beyond Meta) faces a new rival, not touched — conviction unchanged (low).

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — CPU Tight on inference/agentic demand (25–30W) — conviction unchanged (low).

### 2026-10-29
- [[Research/2026-10-28 - NVDA ORCL INTC - Nvidia and Oracle Bring Vera CPU Instances Online Multi-Gigawatt OCI Superclusters Rubin HGX NVL8 Dual Xeon 6 Hosts Acceleron - news]]: weak match — standalone Vera at OCI adds an Arm data-centre socket (no volume disclosed) — conviction unchanged.

### 2026-11-07
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: rev +27% / royalties +8% miss on phones; data-center royalties doubled; hyperscaler server share >50%→>60% by end-2026; AGI CPU ~$2B FY27–28 POs — HIGH not fired (no blended $/socket / new named hyperscaler) — conviction unchanged.

### 2026-11-13
- [[Research/2026-11-12 - NVDA AMD ARM INTC - Semi Doped Jensen Huang Resigns - video-transcript]]: Rene Haas named a credible external Nvidia CEO candidate [opinion]; matters only via ARM key-person risk if he were actually approached; no trigger touched — weak, conviction unchanged (low).

### 2026-11-15
- [[Research/2026-11-13 - NVDA ARM - Nvidia Board Reportedly Approached Arm CEO Rene Haas During Replacement Search - news]]: FT-reported Nvidia approach to Haas is a new, unregistered key-person risk for the CSS/AGI-CPU pivot; added as Risk #10; Conviction Triggers (royalty/chip, AGI CPU endorsements, FTC, RISC-V) not touched — headwind, conviction unchanged (low).

### 2026-11-18
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]]: x86-for-Arm substitution on one TPU SKU for confidential compute; Risks bullet — weakened (mild), triggers untouched.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: Unconfirmed chatter names Heidrick & Struggles (Nvidia's search firm) as the party that approached Rene Haas, repeating the 13 Nov FT report already carried as Risk #10; no trigger touched — headwind (key-person, unconfirmed), conviction unchanged (low).

### 2026-11-22
- [[Research/2026-11-22 - 000660 ARM - SoftBank Son Explored 1 Trillion Buyout of SK Hynix Information Reports - news]]: Son's appetite for deals far beyond SoftBank's liquidity, with a $25B Arm-backed loan limit, raises the odds that Arm funds the next move — OQ #8 data point — weakened (mild, float overhang); conviction unchanged (low).

### 2026-11-24
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]: CEO-retention and SoftBank context — Related Research only — unchanged.

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: CEO continuity through 2033 plus SoftBank role — Related Research only — unchanged; conviction unchanged (low).

### 2026-11-29
- [[Research/2026-11-29 - ARM - Semi Doped TIL The First ARM Chip Ran With Its Power Disconnected - deep-dive]]: ARM1 history: 1985 efficiency was a design-style outcome under a hard cost budget, not an ISA trait; the durable asset is the customer-pulled ecosystem (Apple/VLSI, TI/Nokia Thumb) — supports Insight #4 (neutrality/ecosystem trust), mild support for Risk #3 (RISC-V and ALA custom cores can match efficiency); no Conviction Trigger touched, low signal — Related Research only — conviction unchanged (low).

### 2026-12-08
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]]: Graviton's main IP cost is Arm royalties (supportive), but Arm's own AGI CPU described as weak on cost — mixed — conviction unchanged (low).

### 2026-12-09
- Arm Q2 FY27 shareholder letter: separated recurring royalty capture, lumpy licensing and the still-unproven merchant CPU — conviction unchanged; see the revised case and catalyst assessment.

### 2026-12-31
- Numbers refresh: 0 metrics updated (0 FMP), 0 material. No mapped cell changes (values already current or unmapped). Snapshot: [[_Archive/Snapshots/ARM - Arm Holdings (pre-numbers 20261231-013433)]]
