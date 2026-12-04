---
date: 2026-11-01
tags: [research, daily-intel-triage, Semiconductors, DRAM & HBM Memory, Semiconductor Capital Equipment, 000660, DRAM, LRCX, AMAT, KLAC, MU, CXMT, Samsung, 4F2, hybrid-bonding]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://finance.biggo.com/news/a68f4d67-0e12-4def-b2f4-449160328760'
source_type: news
propagated_to: ['000660', 'LRCX', 'AMAT', 'KLA', 'MU']
---

<!-- vault_filename: 2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news.md -->

# CXMT Completes Validation of 4F² DRAM Prototype, Kicking Off Commercialization Ahead of Samsung and SK Hynix

## Thesis Delta

After the mid-October sell-off, consensus settled on Citi's framing, already logged in [[Research/2026-10-17 - 000660 DRAM - SK Hynix Confirms 4F2 DRAM as Citi Dates CXMT Mass Output 2028 - news]]: CXMT's 4F² talk is a conference claim, mass output comes no earlier than 2028, and Korean industry dates CXMT commercialization to 2030. This source moves the claim up one evidence tier. CXMT's own Q3 earnings release (30 October) states that engineering-sample (ES) validation of a sixth-generation 4F² platform is complete on real wafers, and that DDR5 RDIMM server samples go to customers by end-2026. The 9M results show the shortage is funding the effort at scale: ¥269.0B revenue, ¥132.0B attributable net profit, ¥11.1B R&D. So the market prices 4F² as a 2030 CXMT story, while the filing implies a 2027 customer-qualification story in server DRAM, the commodity pool that funds the non-HBM margin in [[Theses/000660 - SK Hynix]]. Two qualifiers matter, and they come from CXMT itself. Mass production is gated on customer validation and demand, and the company says the product "cannot be entirely converted into current profit in the short term." The delta is therefore about timing risk to Key Non-consensus Insight #4 (CXMT as a 2028–29 commodity-DRAM risk), not about 2026–27 earnings. For [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]] and [[Theses/KLA - KLA Corporation]], the read is that 4F² is a density path around EUV denial. It shifts China DRAM tool intensity toward vertical-transistor etch/deposition, wafer-level hybrid bonding and process control rather than lithography [est.]. Conviction-trigger touch: the 000660 CLOSE trigger (CXMT HBM qualification at a hyperscaler plus Samsung HBM5 hybrid-bonding yield) is **not touched**, because this is a commodity server-DRAM milestone with no HBM claim. Flag only. Conviction and status are unchanged. Mental-model trigger (hypothesis for `/sync`): Industry · constraint-driven architecture leap. A player denied the frontier tool (EUV) jumps to the next architecture first, because it has less installed 6F² base to protect.

## Summary

BigGo Finance (published 1 November 2026, 04:25 UTC, 15:25 AEDT) reports that ChangXin Memory Technologies officially disclosed, for the first time, completion of engineering-sample validation of a sixth-generation DRAM process platform built on a 4F² cell. The disclosure came in CXMT's third-quarter earnings release and accompanying statement on 30 October. CXMT says the validation means the platform hit its core performance targets on actual wafers and can move to mass production once customer validation is complete. It also claims to be the first company to complete such validation, and says it will launch the world's first 4F²-based product if development proceeds smoothly. The first product is a DDR5 RDIMM server module, with customer samples promised by the end of 2026. The technology goes first to high-density, high-value server products and then spreads to other lines. Management deliberately hedged the volume timeline: mass production "will proceed gradually depending on the progress of customer validation and market demand." The new product is framed as medium- to long-term competitiveness rather than near-term profit.

The article's mechanism is that EUV denial pushes CXMT toward 4F². US-led export controls block ASML EUV tools, so CXMT shrinks line width with DUV quadruple patterning. Its G5 process, in mass production since September, reaches an active-area half-pitch of about 11.95nm. That is roughly where Samsung and SK hynix were in 2021 when they moved 1a onto EUV, which leaves CXMT one to two generations behind on line width. A 4F² cell occupies about two-thirds the area of a 6F² cell at the same feature size, so it raises density without further lithographic shrink. IEEE IRDS calls the 6F²→4F² transition "the most promising path to sustaining the cost trend," and it is also seen as the gateway to 3D DRAM. CXMT's implementation uses a self-developed vertical surrounding gate (VSG) transistor for stronger gate control and lower leakage. It builds the DRAM array and CMOS periphery on separate wafers and joins them with wafer-level hybrid bonding. The article names two engineering hurdles. First, dense cells leave no room for sense amplifiers, which forces the cell-on-periphery bonding approach (Samsung COP, SK hynix PUC). Second, the floating-body effect in vertical channels traps charge and degrades retention. Samsung said at ISSCC 2026 that this is the key remaining 4F² problem.

The competitive map is uneven. Samsung presented a 10nm-class 4F² paper (16Gb silicon) at ISSCC 2026, and its CTO Song Jae-hyuk confirmed the work in October. SK hynix calls 4F² vertical-gate and 3D DRAM its two technology pillars, but it said in its latest earnings release that it will make maximum use of proven 6F² while developing 4F² in parallel. Micron formally ruled out 4F² at its October webinar. CTO Scott DeBoer argued that capacitor pitch, not cell area, defines DRAM density, so Micron will extend 6F² for a few generations and then go to 3D DRAM, which also frames the ¥1.5T Hiroshima HBM4/1γ fab. The article adds context on CXMT's scale: the July STAR Market IPO raised ¥57.92B, TrendForce puts Q2 DRAM revenue share at 9.5% (fourth), and the company claims more than 300 4F²-related patent families and top-10 hybrid-bonding patent counts. Management also said server demand stays strong in Q4, the DRAM shortage continues, and AI, smart devices and automotive drive 2027. The Korean response stresses the prototype-to-production gap. KSIA says comparison requires testing under identical conditions, and Korean industry forecasts put Samsung/SK hynix 4F² commercialization at 2028 and CXMT's at 2030. BigGo's own conclusion is balanced. If CXMT meets its validation and volume schedule, its pricing and supply leverage in server DRAM could change. For now the move is about long-run competitiveness, and incumbents' yield and mass-production stability will decide the outcome.

## Evidence

| Item | Figure / fact | Provenance |
|---|---|---|
| Disclosure date / venue | 30 Oct 2026, CXMT Q3 earnings release + statement | [1×: finance.biggo.com] |
| Milestone | ES validation complete, 6th-gen 4F² DRAM platform, "on actual wafers"; claims industry first | [1×: finance.biggo.com citing CXMT] |
| First product | DDR5 RDIMM server module; customer samples by end-2026 | [1×: finance.biggo.com citing CXMT] |
| Mass production | gated on customer validation + demand; no date | [1×: finance.biggo.com citing CXMT] |
| Transistor / integration | VSG (vertical surrounding gate); array + CMOS on separate wafers, wafer-level hybrid bonding | [1×: finance.biggo.com] |
| 4F² vs 6F² cell area | ~2/3 | [web: finance.biggo.com] |
| G5 process | mass production Sep 2026; DUV quadruple patterning; active-area half-pitch ~11.95nm (≈ incumbents' 2021 1a) | [1×: finance.biggo.com citing industry analysis] |
| Line-width gap | 1–2 generations behind (vs Citi "four generations" in vault 2026-10-17) | [1×: finance.biggo.com] |
| 4F² patent families | >300; hybrid bonding developed in-house since 2019, top-10 patent count | [1×: finance.biggo.com citing CXMT] |
| 9M 2026 revenue | ¥269.024B, +738.51% YoY | [1×: finance.biggo.com] |
| 9M 2026 attributable net profit | ¥132.04B (vs −¥5.28B loss 9M 2025) | [1×: finance.biggo.com] |
| 9M 2026 R&D | ¥11.071B, +73.03% YoY | [1×: finance.biggo.com] |
| Q3 2026 net profit | ¥54.4B (~40% of 9M); inside 17 Oct guide ¥53.4–54.9B | [1×: finance.biggo.com] / [vault: Research 2026-10-17] |
| IPO | STAR Market, 27 Jul 2026; ¥57.92B (~$8.7B) raised; offer ¥8.66; opened >470% above | [1×: finance.biggo.com] |
| Q2 2026 DRAM revenue share | Samsung 39.4%, SK hynix 24.9%, Micron 23.3%, CXMT 9.5% (Q1 7.6%) | [1×: finance.biggo.com citing TrendForce] |
| Samsung 4F² | VCT + COP; 16Gb silicon at ISSCC Feb 2026; 10a-class; mass production 2028 (reported) | [1×: finance.biggo.com; media reports] |
| SK hynix 4F² | VG + PUC; VLSI Jun 2026 electricals; 10b-class (reported); "maximize 6F²" | [1×: finance.biggo.com] |
| Micron 4F² | ruled out (Oct 2026 webinar); extend 6F² then 3D DRAM | [2 sources: finance.biggo.com; vault Research 2026-10-21] |
| Micron Hiroshima | ~¥1.5T (~$9.5B), METI subsidy up to ¥500B; HBM4/1γ; tool install 2H28 | [1×: finance.biggo.com] |
| Korean commercialization forecasts | Samsung/SK hynix 2028; CXMT 2030 | [1×: finance.biggo.com citing Korean industry] |
| Stock reaction cited | Samsung >−10%, SK hynix −13% "on Oct. 15" (conflicts with vault: −10% / −7.4% on 13 Oct per CNBC) | [1×: finance.biggo.com — date/magnitude unverified] |

## Contradiction Check

**[[Theses/000660 - SK Hynix]]: Key Non-consensus Insight #4 (CXMT as a 2028–29 commodity-DRAM risk).** This challenges the insight's timing at the margin, though not its conclusion. The 17 October sync effectively restored the 2028+ timing on Citi's "four generations behind" call. This source documents a company-filed ES milestone and a dated sample commitment (end-2026). Server qualification typically takes several quarters, so a 2027 qualification window and a 2028 first-volume ramp now look like the base case for CXMT, not the bull case. That brings CXMT's timing level with Samsung's reported 2028, rather than the 2030 Korean forecast. The source also undercuts the "four generations" framing: on line width CXMT is one to two generations behind, and 4F² is designed to make line width matter less. Against that, nothing here shows yield, cost per bit, die density or a named customer. The floating-body retention problem Samsung flagged at ISSCC applies to VSG too. `/sync` should log this as evidence moving toward the trigger, not as a trigger event.

**000660: the "6F² maximization" strategy.** This is neutral to mildly negative. SK hynix's stated plan to ride proven 6F² while developing 4F² in parallel is rational for an incumbent with a large installed base. If CXMT's 4F² server parts qualify in 2027, though, the incumbent's cost-per-bit lead in commodity server DRAM narrows faster than node-count comparisons suggest. The non-HBM DRAM margin leg is the exposed one. HBM is untouched by this source.

**[[Theses/MU - Micron Technology]]: skip-4F² roadmap.** This raises the stakes rather than contradicting the roadmap. Micron's capacitor-pitch argument, recorded in [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]], is now being tested against a competitor that has bet the other way and filed a milestone. Whoever is right on 4F² density economics gains relative cost position around 2028.

**[[Theses/LRCX - Lam Research]] / [[Theses/AMAT - Applied Materials]] / [[Theses/KLA - KLA Corporation]]: China DRAM WFE durability.** This supports durability, but with the caveat recorded in [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]: CXMT is pushing domestic tool substitution. A 4F² + hybrid-bonding roadmap is etch-, deposition-, bonding- and inspection-intensive, which is a tailwind for those categories in aggregate [est.]. Whether US vendors capture it depends on export licensing and NAURA/AMEC substitution, and the source does not address either. CXMT's ¥132B 9M profit makes the capex budget credible.

**Honest read.** This is the first company-filed confirmation of a claim the vault had held only through conference remarks and second-hand broker notes, plus 9M actuals that confirm the 17 October guide. It is incremental evidence, not a regime change. The stock-reaction figures in the article conflict with the CNBC-sourced vault record and should not be propagated.

## Source Excerpts

> "will be able to send samples of its first server memory product using the 4F² architecture, DDR5 RDIMM, to customers by the end of this year" — CXMT, via BigGo Finance

> "the new product is more about building medium- to long-term competitiveness and cannot be entirely converted into current profit in the short term" — CXMT, via BigGo Finance

> "the transition from 6F² to 4F² cells is the most promising path to sustaining the cost trend" — IEEE IRDS, via BigGo Finance

> "what defines DRAM is capacitor pitch … even if you reduce cell area with 4F², if you cannot stack capacitors more densely, density does not rise and the process only becomes more complex" — Scott DeBoer, Micron, via BigGo Finance

> "with the spread of AI applications, server customer demand will remain strong in the fourth quarter and the DRAM supply shortage will continue" — CXMT management, via BigGo Finance

> "comparison is only possible when tested under the same conditions" — Korea Semiconductor Industry Association official, via BigGo Finance
