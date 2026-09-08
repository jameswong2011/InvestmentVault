---
date: 2026-08-31
tags: [research, Macro, Settlement-Finality, Payments-Infrastructure, Legal-Finance, CHAPS, RTGS]
sector: 'Macro & Technology'
source: 'https://shanakaanslemperera.substack.com/p/the-unfinished-conversion'
source_type: deep-dive
propagated_to: [BTC-CRYPTO, CRCL]
---

# THE UNFINISHED CONVERSION — Settlement Finality, Collateral Day Types, and Near-24x7 CHAPS

## Thesis Delta

Consensus treats near-24x7 wholesale settlement as an operations and liquidity problem — longer CHAPS/RTGS hours, staff coverage, prefunding, and cross-border overlap — and prices legal finality as already solved once a designated system settles in central-bank money. This source implies the opposite sequencing: British law already uses **different temporal units** for linked parts of one collateralised payment (Settlement Finality Regulations regulation 20 follows the **business day of the designated system**; Financial Collateral Arrangements regulation 13(1) still says unqualified **"on the day of"**), the Bank of England's May 2026 consultation makes that unfinished conversion economically reachable via a proposed four-hour calendar-date vs value-date discrepancy under option one (20:00 reopen on the next value date), and the public CHAPS Reference Manual (30 June 2026) still does **not** map future value date → system business cycle. Alpha here is a **diligence and catalyst map**, not a directional FX/rates trade: base case is an explicit legal/rulebook bridge before any cross-midnight 22-hour design goes live; material risk is private workarounds absorbing uncertainty as cutoffs, prefunding, and agent concentration; financial materiality remains **unproved** as of 31 Aug 2026. Not a Live Portfolio holdings thesis — structural adjacency only to payment-rail / tokenised-finance temporal-buffer debates in [[Macro & Technology/Stablecoin Regulation as Geopolitical Infrastructure]] (and monitoring theses [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]], [[Theses/CRCL - Circle Internet Group]] on settlement-layer design), none of which are in the current Live Portfolio Holdings book.

## Summary

Shanaka Anslem Perera's 31 August 2026 deep-dive argues that British settlement-finality and financial-collateral law still contain an **unfinished conversion**: five words added in 2010 tied one insolvency protection to a designated system's own business day (including night settlement and every event in the system cycle), while a parallel collateral saving kept an unqualified "day." Near-continuous sterling settlement does not automatically finish that conversion. The Bank of England's 18 May 2026 consultation on extending RTGS/CHAPS hours identifies a four-hour window in which, under its emerging preference (option one), the calendar date still shows "today" while the system's value date already shows "tomorrow" after a 20:00 reopen — named by the Bank as a "discrepancy between calendar day and value date" for 20:00–00:00. That wording is exact; the equivalence it invites (value date = system business day = collateral "day") remains unproved in the public rulebook.

The article's discipline is deliberately narrow. It does **not** claim a failed CHAPS payment, disputed collateral transfer, capital charge, or price dislocation. It does **not** claim that option one creates a demonstrated legal breach. It claims a **joint**: (1) different temporal units in provisions that can touch linked parts of one collateralised payment; (2) an operating proposal that makes the mapping between those units economically relevant; (3) a public CHAPS rulebook that does not yet complete that mapping. Until a future rulebook, amended regulation, or authoritative construction bridges the units, equivalence is an assumption — load-bearing for the narrow night fact pattern, not a holding.

Three legal "day" types sit beside civil time. A **value date** is the reference time used to calculate interest on money debited or credited to a payment account. A **calendar date** records when an event occurs in civil time. A designated system's **business day** is defined by the Settlement Finality Regulations via the system's business cycle and expressly allows day and night settlement. CHAPS is designated; that designation gives its business cycle statutory work. The current CHAPS Reference Manual (v. 30 June 2026) separately defines Business Day (banks open in London, excluding Saturday/Sunday), CHAPS Business Day (any day the CHAPS System is operating), and CHAPS Operating Day (hours of a CHAPS Business Day per the Timetable, subject to Extensions). Value date appears once, in a resilience provision; the glossary has no definition. The statutory phrase "business cycle of a system" (regulation 2) appears nowhere in the manual. The Bank presented two designs: option one keeps the familiar 18:00 end, completes end-of-day processing, and reopens at 20:00 on the next value date; option two runs to 23:00, reopens at 01:00, and keeps value-date change closer to midnight. Option one is the emerging preference "subject to further clarity on legal and regulatory issues"; option two "may avoid identified legal and regulatory issues." Further work with the FCA on Payment Services Regulations consistency is flagged. None of that states that option one is legally defective — it states the conversion is unfinished.

The 2010 amendment is the textual core. As made in 1999, Settlement Finality regulation 20(2)(a) required a transfer order to be carried out on the **"same day"** as the insolvency event. On 15 December 2010 the Treasury's Financial Markets and Insolvency (Settlement Finality and Financial Collateral Arrangements) (Amendment) Regulations 2010 (in force 6 April 2011) substituted **"same business day of the designated system"** and defined business day to cover night settlement and every event in a system business cycle — language that reads as allowing a cycle to cross midnight without identifying CHAPS's boundary. The same instrument amended collateral regulation 13(3) (Scottish references) but left regulation 13(1)'s **"on the day of, but after the moment of commencement"** wording untouched. The Explanatory Note summarised amended regulation 20 in language that omitted "of the designated system" and used settlement rather than irrevocability as the notice point — two compressions of temporal concepts even in the official gloss. The divergence can be ordinary institutional sequencing (Directive 2009/44/EC required the finality change; Directive 2002/47/EC Article 8(2)'s "on the day of" was never amended by the 2009 Directive) rather than mistake or concealment. Both instruments remain operative on 31 August 2026 even though FSMA 2023 Schedule 1 Part 2 lists them for revocation that has not yet taken effect.

Finality and collateral enforceability are **different legal objects**. Regulation 20 asks whether a transfer order that entered a designated system after insolvency began can retain finality protection — among other conditions, carried out on the same system business day, with the operator bearing a notice burden (and paragraph (3) deeming notice if the operator deliberately failed to enquire). Regulation 13 asks whether a financial collateral arrangement, secured obligation, or delivery/transfer/holding/registration/designation of financial collateral into the collateral-taker's possession or control that occurs on the day of but after commencement remains enforceable if the collateral-taker was not aware, nor should have been aware, of commencement — a knowledge standard the Financial Markets Law Committee itself describes as ambiguous between implied- and constructive-notice tests. A cash leg can be final in CHAPS while collateral priority remains a separate question, and the reverse. One movement can be a payment transfer order under the Settlement Finality Regulations **and** a regulation 13(2)(c) collateral event if the arrangement and cash qualify — without either provision governing the other. For outcomes to diverge, the cash transfer must satisfy both regimes' scope; insolvency and transfer must share one system business day for regulation 20; the collateral event must fall outside regulation 13's unqualified day on the calendar-day construction tested; no contract, rulebook, statute, or judgment cures the result; and the missing protection must alter an actual right. Dramatic examples fail this chain: Banking Act resolution is not automatically a regulation 13(3) commencement event; rumour is not notice; a payment that is not qualifying financial collateral does not enter regulation 13 because someone calls it margin; a 21:00 timestamp alone proves nothing without a rule that changes what is required.

The only night scenario worth testing is therefore tightly engineered. Regulation 13(3) commencement for reorganisation measures includes administrator appointment. Rule 3.20 of the Insolvency (England and Wales) Rules 2016 permits out-of-hours filing by a qualifying floating charge holder when the court is closed (email-only from 22 June 2026). Paragraph 14 Schedule B1 appointments take effect when filing requirements are satisfied; out-of-hours appointments take effect from the email-send time. FSMA s.362A consent gates paragraph 22 (company/directors) appointments for authorised persons but does **not** list paragraph 14 — removing a consent gate that might otherwise make out-of-hours appointment implausible. Hypothetical: Monday 23:58 appointment of an English CHAPS direct participant; 23:59 cash-collateral transfer; 00:02 Tuesday second transfer; future CHAPS rules assign all post-20:00 activity to Tuesday's CHAPS Business Day continuing through Tuesday morning, and that day is treated as the designated-system business day for regulation 20. The 23:59 transfer does not demonstrate divergence (both labels can still put linked acts together). The 00:02 transfer is the test: civil Tuesday vs civil Monday commencement; on a calendar-day construction regulation 13(1)'s specific saving may not cover the later event while regulation 20's day condition may still be satisfied. Even then the accurate statement is not "collateral is invalid" — it is that one statutory saving may be available to the transfer order while the parallel collateral saving is unavailable, and counsel must identify what else decides status. Notice races narrow the window further: UK-law system rules require forthwith notification of paragraph 14/22 appointments; CHAPS Manual s.8.6 requires immediate notice to the Bank as operator of administrator appointment; regulation 20's paragraph (2) route fails if the operator had notice at irrevocability. A four-minute cross-midnight sequence is a stronger stress than a transfer hours later, and still depends on proof not in the public record.

Prior art limits novelty without killing the residual claim. The Financial Markets Law Committee's 25 November 2025 letter to HMT addresses overlapping notice burdens under the collateral regulations, Companies Act 1989 Part VII, and Settlement Finality Regulations, and uses "same day or business day" language — establishing that overlapping regimes and inconsistent notice burdens are known. It does **not** equate value date with CHAPS Business Day, does not construe regulation 13's unqualified day, and predates the Bank's May 2026 publication of the proposed 20:00 discrepancy. CPMI (2016 fast payments; 2022 longer wholesale hours), an ECB 2018 AMI-Pay workshop on Saturday conventions, Mexico's SPEI/SIAC block during value-date mismatch, Tobias Adrian's April 2026 IMF Note on temporal buffers in tokenised finance, Darrell Duffie's 22 August 2026 Jackson Hole paper on fragmentation vs interoperability costs, Sir Dave Ramsden's December 2023 "disappearing weekend" warning, and the Federal Reserve's October 2025 Fedwire Funds / NSS Sunday-and-holiday decision (implementation no earlier than 2028; Fedwire Securities / FedACH / FedNow not extended) all establish that finance runs multiple clocks and that opening a rail spends reserved time. The British residual is specific: 2010's unfinished statutory conversion plus a 2026 proposal that makes the open rule mapping reachable.

The operating thesis that rides on top of the legal joint is **narrowest-window governance**. Usable settlement time is the intersection of cash rail, asset rail, liquidity/collateral mobility, authority to act, notice/default procedures, and a defensible legal result. The widest platform hours do not determine service; the narrowest required layer does. CHAPS early-morning opening targeted for September 2027 (01:30 receive into settlement accounts even if sending is optional; other named systems including CREST retain existing schedules) and Sunday/selected holiday settlement no earlier than 2029, then 22-hour six-day operation no earlier than 2031, make this measurable in take-up, client cutoffs, prefunding, exceptions, and agent concentration. An hour users avoid is capacity on paper. Duffie's illustrative parameter set (shifting a tenth of trade into a novel system raising reserve/funding cost ~30% under stated assumptions — model result, not measured universal penalty) frames why **legal** interoperability can matter alongside technical interoperability: two systems can exchange messages perfectly while assigning different legal types to the same event, and the cost appears as retained liquidity, earlier cutoffs, blocked transactions, manual approvals, narrower product sets, or correspondent concentration rather than litigation. Cost channels are ordered: first opinions/rules/controls; second liquidity and access; third network tiering; fourth authority gap (interval from legally relevant event → verified institutional knowledge → authorised response → effective system action, compared with time to irrevocability). Identification before attribution: compare boundary transactions needing the disputed conversion with otherwise similar transactions that do not, controlling for month-end, holidays, stress, participant size, and product mix.

Scenario ordering as of 31 August 2026 (no numerical probabilities): **base case** — explicit bridge (CHAPS rules, Bank/FCA explanation, legislation, or authoritative construction) before cross-midnight 22-hour design goes live; **leading alternative** — design choice (option two or calendar-aligned treatment) removes the clearest four-hour separation; **material implementation risk** — no single public bridge, private opinions and operational workarounds absorb uncertainty transaction-by-transaction; **tail** — contested event before authoritative reconciliation in which temporal classification changes available protection (not implied systemic loss). Hostile cases that can kill or demote the thesis include: the Bank's consultation already containing the control process; the operator defining the system cycle so no harmful divergence occurs; deliberate different words for different protected objects; judicial construction avoiding incoherence; fact-pattern rarity; negligible economic price of clarification; automation outperforming nightly stops; and international normality of multi-day conventions. Kill conditions are asymmetric: one authoritative source can defeat an absence claim. Until then the correct verdict is **conditional novelty, high-confidence textual divergence, unresolved implementation, and unproved financial materiality**. The board test is operational: pick one real post-20:00-capable transaction; record every temporal field with cited authority; insert a valid out-of-hours appointment and pre-/post-midnight collateral events; vary notice channels; require ops, treasury, collateral, counsel, and risk to answer from the same log. If answers converge and reproduce, conversion is controlled; if they differ only because the future rulebook is unpublished, the dependency is identified; if they differ after the rule exists, implementation is incomplete.

## Framework / Mental Model

### 1. Three (plus) types of day — conversion table, not a better clock

| Type | What it answers | Primary authority in this article | Can diverge from calendar? |
|---|---|---|---|
| Calendar / civil date | When the event occurred in civil time | Civil time / timestamp | Reference baseline |
| Value date | Which balance-sheet day receives interest on debit/credit | Payment Services Regulations definition; RTGS/CHAPS value-date roll | Yes — Bank names 20:00–00:00 discrepancy under option one |
| Designated-system business day | Which statutory finality saving remains available for transfer orders | Settlement Finality Regulations reg 2 (business cycle; day+night settlement) + reg 20 | Yes — cycle may cross midnight by definition |
| CHAPS Business Day / Operating Day | Whether/when the CHAPS System is operating | CHAPS Reference Manual glossary + Timetable (+ Extensions) | Manual does **not** equate these with value date or statutory "business cycle of a system" |
| Provider business day | Whether a payment-service provider is open to execute | Payment Services Regulations (actor-specific; deeming rules in reg 81) | Yes — functional and provider-specific |
| Unqualified "day" (collateral) | Whether regulation 13(1)'s post-commencement saving can cover the collateral event | Financial Collateral Arrangements (No. 2) Regulations 2003 reg 13(1) | Construction open — calendar-day reading is a **testable hypothesis**, not a reported holding |

Control objective is **explicit interoperability between types**, not forced uniformity. A rule can map them; a statute can set priority; a contract can allocate consequence; a system can **block** the conversion (Mexico SPEI↔SIAC during mismatch); a participant can apply a conservative default until authority is available. The control fails only when a conversion is **reachable, consequential, and implicit**.

### 2. Finality vs collateral enforceability (two questions, one cash movement)

| Regime | Protected object | Temporal unit | Knowledge / notice burden | Same-day condition? |
|---|---|---|---|---|
| Settlement Finality reg 20 (paragraph 2 route) | Transfer order / system action finality after insolvency begins | **Business day of the designated system** (since 2010) | System operator must lack notice at **irrevocability**; deemed notice if deliberate failure to enquire | Yes — same system business day as insolvency event |
| Settlement Finality reg 20 (paragraph 4 route) | CCP operator default-rules transfer of positions/assets | Different route | Own conditions | **No** same-day / notice condition of paragraph (2) |
| Collateral reg 13(1) | Arrangement / secured obligation / collateral event enforceability after commencement | Unqualified **"on the day of"** | Collateral-taker: not aware, nor should have been aware (FMLC: ambiguous implied vs constructive) | "On the day of, but after the moment of commencement" |
| Collateral reg 13(3) | Defines commencement for reg 13 | Winding-up order / administrator appointment (+ Scottish provisions) | — | Banking Act resolution **not** automatically in this list |

Analytical error to avoid: treating settlement finality and collateral enforceability as one question. A system log proves time, sequence, message status, and value date; it does **not** by itself prove a court should classify the event under the same temporal unit.

### 3. Narrowest-window / reserved-time identity

Usable settlement time = intersection of {cash rail open, asset rail open, liquidity & eligible collateral movable, authority present, notice/default path staffed or automated, legal classification defensible}. Opening a rail **spends** a temporal buffer (netting, liquidity mobilisation, verification, official intervention before finality — Adrian; Ramsden weekend-for-resolution). Replacement controls must be named: automated netting, intraday liquidity, delegated authority, continuous notice monitoring, blocked conversion, or explicit legal bridge. Nominal hours ≠ usable hours. Gross benefit (faster completion, shorter exposure, better time-zone overlap, better access to central-bank money) minus gross cost (staffing/tech, lower netting, incremental liquidity, fragmented collateral, complex controls, legal remediation) must be observed across the **complete chain**, not inferred from the central rail's timetable. Risk metric proposed: seconds to settlement vs seconds to lawful and operational response (authority gap).

### 4. Scenario ordering and kill graph (as of 2026-08-31)

Ordered scenarios (defensible without fake probabilities): (1) explicit bridge before go-live — base; (2) design removes clearest boundary (option two / calendar-aligned); (3) no public bridge — private workarounds absorb; (4) contested event before reconciliation — tail. Causal graph the thesis must close in sequence: extended hours → cross-midnight system day → divergent statutory classification → unresolved legal consequence → institutional behaviour. Rival arrows at every step. Decisive experiment without waiting for insolvency: publish the mapping, run the cross-midnight default test, disclose aggregate use and liquidity by hour.

### 5. Board / allocator / jurisdiction tests

**Board test:** one real transaction × full temporal field matrix × out-of-hours appointment × pre/post-midnight collateral events × varied notice channels × five-function answer comparison from one evidence packet (statutes, current rules, proposed/final value-date design, contracts, opinions, procedures, notice channels, authority matrix, logs, fallback). **Allocator test:** send/receive/credit support in added hours; restricted product types; securities/collateral leg; prefunding; client cutoffs; 03:00 sanctions/fraud/insolvency handling; which rule assigns the day; midnight-crossing default path tested. **Jurisdiction test:** for every market extending hours, map settlement-finality instrument, collateral instrument, payment-services rules, system rulebook, value-date convention, insolvency commencement — then run a cross-midnight default.

## Evidence

**Headline claim stack** `[1×: Shanaka Anslem Perera, 2026-08-31]` `[web: shanakaanslemperera.substack.com]`

| Claim tier | Content | Confidence per source |
|---|---|---|
| Textual | Reg 20 and reg 13 use different temporal units; 2010 instrument created the difference | High |
| Implementation | May 2026 consultation proposes value-date transition; public CHAPS rules as of 31 Aug 2026 do not publish future mapping equating value date with system business day | Open |
| Loss / price | No realised loss, court dispute, capital adjustment, or observable price difference attributed to this interaction in public evidence reviewed | Unsupported (absence claim) |
| Alpha form | Diligence map with observable catalysts — not a directional trade | Author judgment |

**Bank of England operating designs (May 2026 consultation)** `[1×: BoE via Shanaka]` `[web: bankofengland.co.uk]`

| Design | Settlement end | Reopen | Value-date vs midnight | Legal framing in paper |
|---|---|---|---|---|
| Option one (emerging preference) | Retain **18:00** end; end-of-day processing; reopen **20:00** next value date | 20:00 | ~**4-hour** calendar vs value-date discrepancy (20:00–00:00 named) | Subject to further clarity on legal/regulatory issues; further work with FCA on PSR consistency |
| Option two | Run to **23:00**; reopen **01:00** | 01:00 | Closer alignment with midnight | May avoid identified legal/regulatory issues |
| Current (as characterised) | Settlement closed **19:00–00:15**; CHAPS across RTGS; familiar treasury hours **06:00–18:00** | — | Value date rolls each calendar day today | Baseline |
| Consultation close | Responses by **10 Aug 2026** | — | — | As of 31 Aug 2026 Shanaka found no public formal response selecting 20:00 vs 23:00 design |

**CHAPS rulebook day vocabulary (manual 30 June 2026)** `[1×: CHAPS Reference Manual via Shanaka]`

| Term | Definition / note |
|---|---|
| Business Day | Any day (other than Sat/Sun) on which banks are open for business in London |
| CHAPS Business Day | Any day on which the CHAPS System is operating |
| CHAPS Operating Day | Hours of a CHAPS Business Day during which the system is operational per Timetable (subject to Extension / s.10.2 changes) |
| Value date | Appears once — resilience provision; **no glossary definition** |
| "Business cycle of a system" | Statutory phrase (Settlement Finality reg 2) — **absent** from public manual |
| s.25.2 | Direct participants must design processes to complete payments deemed critical by end of **value date** in severe-but-plausible disruption (resilience, not general completion duty) |
| Extensions | s.27.6 capacity to support Extensions up to latest close **20:00**; request windows close 17:50; Bank approval; Extensions lengthen operating day **inside same CHAPS Business Day** — does not create the cross-midnight case |

**2010 unfinished conversion** `[1×: SI 2010/2993 + SI 1999/2979 + SI 2003/3226 via Shanaka]`

| Instrument / clause | Pre-2010 / as-made | Post-2010 / current |
|---|---|---|
| Settlement Finality reg 20(2)(a) | "same day" | **"same business day of the designated system"** (five added words) |
| Business-day definition | — | Includes day and night settlement + every event in system business cycle |
| Collateral reg 13(1) | "on the day of, but after the moment of commencement…" | **Unchanged** |
| Collateral reg 13(3) | Commencement definitions | Amended (Scottish references) — **not** the unqualified day in 13(1) |
| Transposition map | — | Definition → Directive 2009/44/EC Art 1(5)(i); reg 20(2) sub → Art 1(6)(a); collateral "on the day of" ← Directive 2002/47/EC Art 8(2) (unamended by 2009 Directive) |
| In force | Amendment laid 16 Dec 2010 | In force **6 Apr 2011**; still operative **31 Aug 2026** |
| Revocation list | — | Both instruments listed in FSMA 2023 Sch 1 Pt 2 — **revocation not yet effective** for these instruments |

**Night-scenario machinery (hypothetical stress, not an incident)** `[1×: Shanaka]` `[1×: Insolvency Rules 2016 / 2026 amendment via Shanaka]`

| Element | Detail |
|---|---|
| Out-of-hours appointment route | Rule 3.20 — qualifying floating charge holder only; when court closed; **email-only** from **22 Jun 2026** (fax removed) |
| Effective time | Rule 3.22(2)(a) — from email-send time; hard-copy presumption |
| Consent gate | FSMA s.362A consent for paragraph 22 appointments over authorised persons — **does not list paragraph 14** |
| Test sequence | Mon **23:58** appointment; **23:59** transfer (non-decisive); Tue **00:02** transfer (decisive under calendar-day construction of reg 13) |
| Assumed future rule | Post-20:00 session = next CHAPS Business Day continuing through morning = designated-system business day for reg 20 (**assumption, not finding**) |
| Notice narrowers | Schedule paragraph 5(4)(c) forthwith notify system + designating authority (since 31 Dec 2020); CHAPS Manual s.8.6 immediate notify Bank as operator; reg 20 fails if operator had notice at irrevocability |

**Staged hours calendar (BoE + Fed comparison)** `[1×: BoE Feb 2026 policy statement + May 2026 consultation via Shanaka]` `[1×: Fed Oct 2025 via Shanaka]`

| Phase | Timing | Content | What it does / does not do |
|---|---|---|---|
| Early-morning CHAPS | Target **Sep 2027** | Open **01:30** (vs 06:00); receive into settlement accounts even if send optional; participant discretion on internal/customer credit subject to law | Does **not** move CREST / Bacs / FPS / cheque imaging / Visa / Mastercard / LINK / PEXA into same hours; does **not** create the 20:00 value-date transition |
| Fedwire Funds + NSS Sundays/weekday holidays | No earlier than **2028** (FR notice 2028 or 2029) | 22h Fedwire Funds; 21.5h NSS | Does **not** extend Fedwire Securities, FedACH, FedNow |
| BoE Sunday + selected holidays | No earlier than **2029** | Likely Sundays + certain bank holidays; **01:30–18:00**; exclude Christmas, NY Day, Easter Sunday | Moves activity into periods now used for maintenance/crisis action |
| BoE 22h × 6 days | No earlier than **2031** | Phase for which 20:00 value-date design is directly relevant | Long-term 22×7 / 23.5×7 remain consultation options, not commitments |
| Consultation response | After **10 Aug 2026** close | First potentially decisive public document selecting option one vs two and/or mapping units | Shanaka: no formal public selection located through 31 Aug 2026 |
| Next CHAPS Reference Manual | After current **30 Jun 2026** version | Decisive if it defines cross-midnight CHAPS Business Day, relation to value date, and system day for insolvency events | — |

**International / prior-art controls** `[1×: Shanaka citing CPMI / ECB / BoM / Adrian / Duffie / FMLC / Ramsden]`

| Source | Date | Relevant finding |
|---|---|---|
| CPMI Fast payments | Nov 2016 | Continuously available service still needs defined value-date begin/end; Mexico SPEI/SIAC run different value dates part of day — **BoM blocks transfers between them while mismatch persists** |
| ECB AMI-Pay workshop | Mar 2018 | Three Saturday instant-payment conventions (calendar Sat / next central-bank business day / provider own) — divergence risk = confusion + arbitrage |
| CPMI longer wholesale hours | May 2022 | Business-day and value-date conventions bear on legal/regulatory, accounting, risk, reference, monetary policy; longer hours can decrease **or** increase certain risks; date-convention changes need reflection in legal/regulatory frameworks |
| FMLC letter to HMT | 25 Nov 2025 | Overlapping regimes; inconsistent notice burdens; "same day or business day" language — does **not** resolve value-date↔CHAPS Business Day or reg 13 construction; predates May 2026 20:00 discrepancy publication |
| Ramsden (BoE) | 15 Dec 2023 | Authorities may not always have an actual weekend to deliver resolution — operational time for official action |
| Adrian IMF Note | Apr 2026 | End-of-day settlement, batch processing, delayed reconciliation = temporal buffers; faster tokenised systems can shrink the interval |
| Fed Board | Oct 2025 | Expand Fedwire Funds / NSS operating days; securities/retail rails not moved — clean narrowest-window example |
| Duffie Jackson Hole | 22 Aug 2026 | Illustrative params: shift **1/10** of trade → ~**+30%** reserve demand/funding cost; cost of fragmentation can be dominated by interoperability benefits — model, not measured market penalty |

**Cost / behaviour channels to monitor (unproved for proposed CHAPS design)** `[1×: Shanaka]`

| Order | Channel | Observable |
|---|---|---|
| 1st | Opinions, rules, controls | Opinion coverage of cross-midnight system day; data-field / notice / default-procedure updates; conversion reproducibility |
| 2nd | Liquidity and access | Prefunding; earlier private cutoffs; product limits in new window; HQLA; agent routing; receive-without-send behaviour (2027 model default) |
| 3rd | Network structure | Direct vs correspondent tiering; concentration of overnight expertise |
| 4th | Authority under continuous traffic | Authority gap vs irrevocability/settlement time in tail scenarios |
| ID design | Boundary vs non-boundary comparison | Prefunding, cutoff, exception rate, manual approval, price, collateral eligibility, agent use — after mix/calendar controls; three consecutive reporting months as practical review threshold |

**SONIA / reporting knock-on (consultation observation)** `[1×: BoE via Shanaka]`

| Item | Note |
|---|---|
| Value-date transition point | "will also likely have knock-on implications for reporting standards and benchmarks across the financial services sector" including **SONIA** production |
| Framing | Applies whichever transition option is chosen; Bank does not say who resolves it; no quantified welfare estimate for 20:00 option |

## Contradiction Check

No Live Portfolio holding thesis is directly in scope — the book (PLTR, NBIS, 000660, SPCX, NVDA, NET, AVGO, MRVL, SNDK, 285A, 6857) is AI/semiconductor infrastructure, not sterling wholesale payments or UK bank legal opinions. Do **not** change conviction or status on any thesis from this ingest.

Structural adjacency (weak, for `/sync` review only): the source's reserved-time / temporal-buffer / legal-interoperability framing overlaps the payment-infrastructure layer of [[Macro & Technology/Stablecoin Regulation as Geopolitical Infrastructure]] and the settlement-layer design debates in monitoring theses [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] and [[Theses/CRCL - Circle Internet Group]] — specifically where tokenised or always-on rails are assumed to inherit finality from faster clocks. Consensus in those notes prices regulatory clarity (GENIUS/CLARITY/MiCA) and fee-vs-yield business models; this source adds a different non-consensus cut: **even after a rail is open, the legal type conversion (system day vs value date vs unqualified day) can remain unfinished**, and usable capacity is governed by the narrowest incomplete layer. That is corroborative of "infrastructure completeness > headline hours," not a falsifier of stablecoin geopolitics or Circle fee-transition theses. No named Conviction Trigger on those notes is printed as touched with a direction here — flag for human review only if a thesis later registers a trigger on settlement-finality / cross-midnight legal mapping.

Contradiction vs a naive "24x7 = progress" macro assumption: supports the view that longer hours can **transfer option value** (payer/payee certainty up; treasury funding time, fraud investigation time, and authority intervention time down) and that absence of public litigation is not proof of safety. Contradiction vs a dramatic "legal timebomb / short sterling infrastructure" reading: the source itself ranks clarification-before-loss as base case, holds loss/price claims unsupported, and supplies kill conditions (no cross-midnight day in final rules; authoritative construction aligns units; fact pattern fails scope; boundary behaviour shows no attributable friction). Honest low-signal admission for the live book: this is a high-quality structural note with catalyst calendar value for payment-rail underwriting, not a portfolio delta.

## Source Excerpts

> "One settlement-finality protection follows the business day of the designated system. A parallel collateral protection still uses the unqualified word day. Near 24x7 settlement could require institutions to prove how those units connect." `[1×: Shanaka]`

> "The Bank called this a 'discrepancy between calendar day and value date', naming the window as 20:00 to 00:00. That wording is exact. The equivalence it invites remains unproved." `[1×: Shanaka / BoE]`

> "in sub-paragraph (a), for 'same day' substitute 'same business day of the designated system';" — SI 2010/2993 on Settlement Finality reg 20(2)(a). `[1×: legislation via Shanaka]`

> "Where any of the events specified in paragraph (2) occur on the day of, but after the moment of commencement of, winding-up proceedings or reorganisation measures…" — Financial Collateral Arrangements reg 13(1), unchanged. `[1×: legislation via Shanaka]`

> "The textual claim I hold at high confidence. … The implementation claim I hold open. … The loss claim I regard as unsupported." `[1×: Shanaka]`

> "The infrastructure I would build is the conversion table, not a better clock." `[1×: Shanaka]`

> "The widest layer does not determine the service. The narrowest layer does." `[1×: Shanaka]`

> "Until then, the correct verdict is conditional novelty, high-confidence textual divergence, unresolved implementation, and unproved financial materiality." `[1×: Shanaka]`

> "At 00:02 after a pre-midnight appointment, the question is not what time the payment settled. The system already knows that. The important question is which day the law assigns it to." `[1×: Shanaka]`
