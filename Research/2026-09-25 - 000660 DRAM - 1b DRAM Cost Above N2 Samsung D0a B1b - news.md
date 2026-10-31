---
date: 2026-09-25
tags: [research, DRAM, HBM, news, 000660, SNDK]
sector: DRAM & HBM Memory
propagated_to: [000660, SNDK]
ticker: 000660
source: 'https://wccftech.com/1b-dram-now-costs-54-more-per-square-millimeter-than-tsmcs-equal-sized-n2-wafer-despite-being-far-easier-to-fabricate/'
source_type: news
tickers: [000660, DRAM, SNDK]
---

# 1b DRAM $/mm² 54% Above TSMC N2; Samsung Moves B1b Hybrid Bonding Into Official D0a

## Thesis Delta

Consensus still treats leading-edge foundry wafers as the expensive object and commodity DRAM as the easier, cheaper silicon — so a square millimetre of TSMC N2 should clear a 1b DDR5 die on cost. WCCFTech (Rohail Saleem, 24 Sep 2026), citing Kernel Insight via ZDNet, inverts that ranking: **1b DRAM at ~$0.654/mm² sits ~54% above TSMC N2 at $0.424/mm²**, even though DDR5 fabrication is far easier than an equal-sized N2 wafer. That is shortage-ASP colour, not a process miracle — DRAM Exchange’s 21 Sep **16Gb DDR5 eTT at $24.80 (~$1.55/Gb)** validates the $1.50/Gb reference, and even multi-generation-old **1z (~$0.410/mm²)** is already near N2 on an area basis. The second half of the cluster is the architecture response: SammyFans (24 Sep; ZDNet Korea 23 Sep depth) reports Samsung has pulled **B1b** — cell and peri on separate wafers joined by **W2W hybrid bonding** — into the **official D0a** designation (first sub-10nm DRAM class), while the prior VCT path is rebadged **D0a-V**. Hybrid bonding is expensive; WCCFTech’s forward inference is that next-gen DRAM will carry an “eye-watering” premium. High-weight for [[Theses/000660 - SK Hynix]] and the [[Sectors/DRAM & HBM Memory]] sleeve as **cost-curve / ASP confirmation** of the tight commodity + HBM complex; Low-weight cross-read for [[Theses/SNDK - SanDisk]] on hybrid-bonding / memory cost-curve adjacency only (no NAND ASP or HBF print). Does **not** fire share, Rubin-allocation, or pricing Conviction Triggers. No conviction or status change.

## Summary

WCCFTech’s load-bearing comparison is Kernel Insight’s per-square-millimetre ledger as quoted through ZDNet. A 300 mm TSMC **N3** wafer is ~**$20,000** → **$0.283/mm²**; **N2** is ~**$30,000** → **$0.424/mm²**. 1b DRAM bit density is **0.436 Gb/mm²**; at **$1.50/Gb** that is **~$0.654/mm²**, about **54%** above equal-sized N2. The article anchors the reference to DRAM Exchange’s **21 September** print of **$24.80** for a **16Gb DDR5 eTT** (~**$1.55/Gb**). Legacy **1z** at **0.273 Gb/mm²** maps to ~**$0.410/mm²** — already near cutting-edge N2 on area value — which makes the “easier to fabricate, yet dearer per mm²” claim structural rather than a 1b-only spike. SammyFans’ same-day TSMC/DRAM-value mirror (Kernel Insights 1y ~$0.329 / 1z ~$0.410 / 1b ~$0.654) adds the caveat that TSMC figures are wafer-processing cost while DRAM figures are finished-chip *value*, with packaging differences — useful discipline, not a rebuttal of the ranking.

The roadmap half is Samsung’s D0a rename. ZDNet Korea (Jang Kyung-yoon, 23 Sep 2026; updated 24 Sep) is the Korean-language report; SammyFans (24 Sep) is the designated English second source and attributes the move to ZDNet. Matching facts: **B1b**, previously an R&D / standalone track, is now on Samsung’s **official DRAM roadmap** as **D0a**; the earlier VCT concept is separated as **D0a-V**. B1b manufactures the **memory cell array and the peri on separate wafers**, then stacks cell on peri via **wafer-to-wafer hybrid bonding** (direct Cu–Cu, no micro-bumps), letting each side take an optimized process. ZDNet situates the ladder: commercial **1c** (~11–12 nm marketing) current; **1d** (~10–11 nm) effectively the last 10nm-class step; D0a = first sub-10nm designation. VCT would shrink cell area **6F² → 4F²** but needs high-aspect-ratio etch and new leakage materials; B1b’s W2W hybrid bonding is already in volume in CIS and 400-layer-plus NAND. TechInsights SVP Choi Jeong-dong says B1b will ultimately run **alongside** VCT / 3D DRAM as a platform.

Timing stays forward-looking. First **B1b-based D0a** commercialization earliest **~2 years**; MP investment schedules firm **around mid-2027** (ZDNet) / **later in 2027** (SammyFans). Samsung is **reviewing B1b for HBM5** (HBM5 MP ~**2029**, ≥**50%** speed vs HBM4E per ZDNet). Separate SammyFans HBM cluster colour linked alongside the D0a piece (22 Sep accelerate-HBM; 20 Sep HBM4/HBM4E) — **not** inside the D0a article body — puts Samsung HBM wafer input at ~**180k wpm this year → ~250k wpm in 2027** (~+40%) with **HBM4-family ~80% of HBM shipments** next year (vs ~40% this year on the 20 Sep piece). Near-term object is the cost inversion; medium-term object is hybrid bonding entering the official commodity-DRAM scaling path as an HBM5 candidate. Neither source names SK hynix process counters, Nvidia Rubin allocation, or a NAND bit/HBF figure.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| TSMC N3 / N2 wafer → $/mm² | N3 ~**$20k** → **$0.283**; N2 ~**$30k** → **$0.424** | [web: wccftech.com] / Kernel Insight via ZDNet |
| 1b density → $/mm² at $1.50/Gb | **0.436 Gb/mm²** → **~$0.654/mm²** (**~54%** above N2) | [web: wccftech.com] |
| DRAM Exchange 16Gb DDR5 eTT | **$24.80** on **21 Sep 2026** → ~**$1.55/Gb** | [web: wccftech.com] / DRAM Exchange |
| 1z density / $/mm² | **0.273 Gb/mm²** → ~**$0.410/mm²** | [web: wccftech.com] |
| Kernel Insights ladder (SammyFans mirror) | 1y ~**$0.329**; 1z ~**$0.410**; 1b ~**$0.654**/mm² | [web: sammyfans.com TSMC/DRAM-value 24 Sep] |
| Method caveat | TSMC = wafer process cost; DRAM = finished-chip value; packaging differs | [web: sammyfans.com TSMC/DRAM-value] |
| D0a rename | **B1b** → official roadmap as **D0a** (first sub-10nm-class); VCT → **D0a-V** | [web: sammyfans.com D0a] / [web: zdnet.co.kr] |
| B1b architecture | Cell + peri on **separate wafers**; **W2W hybrid bonding** (Cu–Cu, no micro-bumps) | [web: sammyfans.com D0a] / [web: zdnet.co.kr] / [web: wccftech.com] |
| Why B1b before VCT | W2W HB already in CIS / high-stack NAND; VCT needs HAR etch + leakage materials (6F²→4F²) | [web: zdnet.co.kr] |
| Product ladder | 1c ~11–12 nm; 1d ~10–11 nm (last 10nm-class); D0a = first sub-10nm designation | [web: zdnet.co.kr] |
| B1b × HBM5 | Reviewing B1b for HBM5; HBM5 MP ~**2029**; ≥**50%** speed vs HBM4E | [web: sammyfans.com D0a] / [web: zdnet.co.kr] |
| First B1b D0a / capex colour | Commercial earliest **~2 years**; MP investment ~**mid-2027** / later 2027 | [web: zdnet.co.kr] / [web: sammyfans.com D0a] |
| Platform view (TechInsights) | B1b ultimately alongside VCT / 3D DRAM | [1×: Choi Jeong-dong via ZDNet] |
| Samsung HBM wafer input (adjacency) | ~**180k wpm** this year → ~**250k wpm** 2027 (~+40%) | [web: sammyfans.com 22 Sep] / [web: sammyfans.com 20 Sep] |
| HBM4-family mix (adjacency) | **~80%** of Samsung HBM shipments next year (vs ~**40%** this year) | [web: sammyfans.com 22 Sep] / [web: sammyfans.com 20 Sep] |
| Absent | SKH D0a counter-roadmap; Rubin allocation %; NAND bit / HBF ASP; named B1b customer quals | [est. — not in sources] |

Second source (English; does not replace primary `source:`): [SammyFans — D0a / B1b](https://sammyfans.com/2026/09/24/samsung-d0a-dram-strategy-takes-a-new-direction-with-b1b). Optional Korean depth: [ZDNet Korea](https://zdnet.co.kr/view/?no=20260923090551). HBM wpm / 80% mix from SammyFans HBM adjacency (22 Sep / 20 Sep), linked alongside the D0a page.

**Holdings transmission.** **000660 (High):** 1b $/mm² > N2 = commodity-DRAM ASP / shortage confirmation under the AI memory complex; Samsung B1b→D0a = competitor architecture colour that extends hybrid-bonding cost into the official scaling path (premium-supportive), not a share or Rubin print. **DRAM (Low):** primary sleeve object. **SNDK (Low):** hybrid-bonding cited for 400L+ NAND in ZDNet — **cost-curve / packaging cross-read only**; do not invent NAND ASP or HBF. Confirm: third-party Kernel Insight replicate; Samsung IR confirmation of D0a = B1b; non-SammyFans HBM wpm. Refute: DDR5 eTT collapses below $1/Gb while N2 holds; B1b slips past ~2 years; HBM input misses 250k.

## Contradiction Check

**Supports** tight-memory / ASP-power on [[Theses/000660 - SK Hynix]] and [[Sectors/DRAM & HBM Memory]] without rewriting share math. 1b DDR5 $/mm² clearing TSMC N2 is the opposite of “DRAM is the easy, cheap silicon”; WCCFTech’s punchline is chronic commodity shortage. Soft support for existing HBM + commodity margin narratives — this cluster adds *area-cost inversion* and *hybrid-bonding-into-D0a*, not a new share table.

**Does not fire → LOW / → HIGH / → CLOSE.** No Rubin allocation %, no HBM ASP −>10% YoY, no CXMT hyperscaler-HBM qualifier, no named SKH process miss. Samsung HBM 180k→250k wpm and HBM4-family ~80% mix are **Samsung capacity-mix** adjacency from SammyFans HBM posts — directionally consistent with prior vault Samsung HBM4 share / yield colour, but **not** a Counterpoint Q3/Q4 share print and **not** a SK hynix volume cut. Keep series separate: (1) Kernel Insight $/mm² inversion; (2) B1b = official D0a / VCT = D0a-V; (3) SammyFans HBM wpm / mix adjacency; (4) still-unprinted Rubin allocation.

**Mechanism discipline.** DRAM $/mm² here is **finished-bit value**; N2 $/mm² is **wafer process cost** — do not equate into a foundry-vs-memory gross-margin claim. B1b raises *Samsung’s* next-gen DRAM cost structure (WCCFTech: “eye-watering premium”) — competitor ASP colour for 000660, not evidence SK hynix adopted the same cell/peri split. TechInsights platform view (B1b alongside VCT/3D) is longer-cycle architecture, not a 2026 P&L switch. **SNDK:** hybrid-bonding overlap with 400L+ NAND is adjacency only — zero NAND pricing / bit / HBF content; do not map 1b DDR5 $/mm² onto a SanDisk Conviction Trigger. Confirm: DRAM Exchange path after 21 Sep; Samsung tech-day D0a = B1b; independent HBM wpm. Refute: Kernel Insight restated with 1b well below N2; official roadmap still labels D0a as VCT-only. No conviction or status change.

## Source Excerpts

Primary: [WCCFTech](https://wccftech.com/1b-dram-now-costs-54-more-per-square-millimeter-than-tsmcs-equal-sized-n2-wafer-despite-being-far-easier-to-fabricate/) — Rohail Saleem, 24 Sep 2026. Second (`source:` unchanged): [SammyFans D0a/B1b](https://sammyfans.com/2026/09/24/samsung-d0a-dram-strategy-takes-a-new-direction-with-b1b). Optional Korean: [ZDNet Korea](https://zdnet.co.kr/view/?no=20260923090551).

> "…TSMC N3 (3nm) wafer is around $20,000, while the N2 wafer… around $30,000. This then equates to… $0.283 for N3 and $0.424 for N2." [web: wccftech.com]

> "1b DRAM has a bit density of 0.436 Gb per square millimeter. At a reference price of $1.50 per Gb, this equates to… $0.654 per square millimeter, which is around 54 percent more expensive than TSMC's equal-sized N2 wafer." [web: wccftech.com]

> "…on September 21, DRAM Exchange disclosed a price of $24.80 for a 16 Gb DDR5 eTT, which equates to around $1.55 per Gb." [web: wccftech.com]

> "…B1b technology now taking the lead in what was previously positioned as the company's D0a generation. … earlier D0a concept, based on Vertical Channel Transistor (VCT) DRAM, is reportedly being separated as D0a-V." [web: sammyfans.com]

> "B1b separates memory cells from their peripheral circuitry and manufactures them independently before connecting the two wafers through wafer-to-wafer hybrid bonding." [web: sammyfans.com] / [web: zdnet.co.kr]

> "Samsung plans to raise average monthly HBM wafer input from around 180,000 units this year to approximately 250,000 in 2027… HBM4 and HBM4E are expected to account for about 80% of Samsung's HBM shipments next year." [web: sammyfans.com 22 Sep HBM adjacency]

No conviction or status change.
