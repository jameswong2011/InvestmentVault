---
date: 2026-10-03
tags: [research, daily-intel-triage, news, 000660, DRAM, HBM, HBM4E, Samsung, NVDA, interposer, packaging, thermal, HCB, HPB]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://biz.chosun.com/en/en-it/2026/10/02/6IRHMQAOHVFIBMEHDWSP4XRSQQ/'
source_type: news
propagated_to: [000660, NVDA]
---

<!-- vault_filename: 2026-10-03 - 000660 - Samsung HBM4E Interposer Heat Cooling - news.md -->
# Samsung HBM4E Thermal Push as AI Interposers Scale Toward 40× EUV Field

## Thesis Delta

Consensus treats Samsung's HBM4 catch-up as a **qualification / yield / share** story (golden-yield ~80%, dual-source into Rubin) and [[Theses/000660 - SK Hynix]]'s near-term packaging cushion as **MR-MUF continuity through HBM4E** (Hot Chips: hybrid bonding earliest at HBM5). This Chosun Biz exclusive (2 Oct 2026; EN + Korean; BigGo free full-text for implication depth) sharpens the **thermal / packaging** axis: as AI interposers expand from ~**5.5×** the EUV single-shot field (**858 mm²**) through **9× / 12× toward as much as 40×**, heat becomes the binding next-gen HBM constraint, and Samsung is preparing **Hybrid Copper Bonding (HCB)** plus **Heat Pass/Path Block (HPB)** inside the stack **and** package-/system-level cooling with equipment and back-end partners for **HBM4E** volume **next year**. Consensus prices MR-MUF thermal as SKH's durable HBM4E differentiator; this source prices Samsung **parallel HCB + HPB + package cooling** to match thermal envelopes without waiting on hybrid-bonding yield alone — **Incumbent Erosion / packaging colour** for 000660, soft [[Theses/NVDA - Nvidia]] adjacency (GTC 2026 HCB; denser GPU+HBM packages). Distinct from [[Research/2026-10-03 - 000660 DRAM - Samsung HBM4 3x Bit Price Ask - news]] (ASP ask) and [[Research/2026-10-02 - 000660 - Samsung HBM4 Base Die Foundry Loss Narrow - news]] (foundry P&L). No conviction or status change.

## Summary

On 2 Oct 2026, Chosun Biz (조선비즈; EN + Korean same day) reported that AI-semiconductor **interposers** — the "base plate" mounting GPUs/chiplets and HBM — are already ~**5.5×** the EUV single-shot max (**858 mm²**), and that an equipment official expects the HBM-carrying interposer to expand through **9× and 12× to as much as 40×**. Mechanism: fine-process single-die scaling cannot meet AI compute, so **2.5D chiplet** assemblies on larger interposers are the server standard; more board = more compute + more HBM. Parallel memory constraint: on-die **SRAM** stops shrinking with node, so off-die HBM carries rising system memory — and rising heat as stack height, pin rate, and package density climb together.

Samsung frames **seventh-generation HBM4E**, slated for full-scale mass production **starting next year (2027)**, as an AI-memory turning point and is concentrating on **thermal stabilization** after beginning to seize HBM4 leadership. Competitive timeline: Samsung shipped the **industry's first 12-high HBM4E samples in May**; SK hynix supplied 12-high HBM4E samples to key customers in **June**. HBM4E colour: **10 nm-class sixth-generation (1c) DRAM** plus a **4 nm foundry** base die — consistent with vault Samsung in-house base-die reads.

Thermal mitigation is multi-layer. Baseline is **low-power design**. Flagship stack approaches: **Hybrid Copper Bonding (HCB)** — remove micro-bumps between DRAM layers and bond copper interconnects directly (thinner stack, better heat path), introduced at **Nvidia GTC 2026 in March**; and **Heat Pass Block / Heat Path Block (HPB)** — cuts heat **without** hybrid bonding (Chosun EN "heat pass block"; BigGo "Heat Path Block"; same HPB acronym). Samsung is also reviewing **package- and server system-level cooling**, widening cooperation with **core equipment makers and back-end (OSAT) firms**. BigGo's free full-text (same story family) adds the supply-chain cut the Chosun EN shortened: 5.5×→40× interposer scale implies **proportional front-end equipment demand** (litho / etch / deposition for interposers); package cooling aligns with **air → liquid → immersion**; and competitively, thermal control becomes a **key HBM differentiator** — HCB is the fundamental path but faces **hybrid-bonding yield and cost** hurdles, while **HPB keeps existing flows** for a faster volume ramp. Parallel HCB+HPB = schedule/customer flexibility.

Net for the live book: **[[Theses/000660 - SK Hynix]]** gets **competitive thermal/packaging colour** that pressures the MR-MUF-as-HBM4E-cushion narrative (Insight #2; Aug Hot Chips) — Samsung is preparing HCB (GTC) **and** non-hybrid HPB plus package cooling for the HBM4E volume window, while SKH also has 12-Hi HBM4E samples out. That is **Incumbent Erosion substrate**, not a Rubin allocation print. Soft **[[Theses/NVDA - Nvidia]]** adjacency: denser multi-HBM packages make supplier thermal competence a qualification axis Nvidia already saw at GTC 2026. **DRAM sleeve**: packaging/thermal CapEx adjacency only — not a commodity ASP line. Do not invent Rubin %, Namics, settled HCB yield, or SKH iHBM vs Samsung HPB specs from this exclusive. No conviction or status change.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Current AI interposer vs EUV single-shot field | ~**5.5×** max EUV exposure area | [2 sources: biz.chosun.com + finance.biggo.com] |
| EUV single-shot max area cited | **858 mm²** | [2 sources: biz.chosun.com + finance.biggo.com] |
| Forward interposer scaling path (equipment official) | Through **9× → 12× → as much as 40×** EUV field | [2 sources: biz.chosun.com + finance.biggo.com] |
| Why interposers grow | Fine-process single-die limits → **2.5D chiplet** standard for advanced server semis | [2 sources] |
| SRAM / on-die cache constraint | SRAM size **stops shrinking** with node; off-die HBM role grows | [2 sources] |
| Samsung HBM4E volume timing | Full-scale mass production **starting next year** (2027); framed as AI-memory **turning point** | [2 sources] |
| Samsung HBM4E sample status | **Industry-first 12-high HBM4E samples shipped May 2026** | [2 sources] |
| SK hynix HBM4E sample status | **12-high HBM4E samples to key customers in June 2026** | [2 sources] |
| HBM4E process stack (Samsung colour) | **10 nm-class 6th-gen (1c) DRAM** + **4 nm foundry** base die | [2 sources] |
| Stack thermal path A | **Hybrid Copper Bonding (HCB)** — Cu–Cu direct bond, thinner stack, better heat path | [2 sources] |
| HCB public demo | Samsung introduced HCB at **Nvidia GTC 2026 (March)** | [2 sources] |
| Stack thermal path B | **HPB** — Heat Pass Block (Chosun EN) / Heat Path Block (BigGo); reduces heat **without** hybrid bonding | [2 sources: naming variant noted] |
| Baseline thermal lever | Low-power design as foundation under HCB/HPB | [2 sources] |
| Beyond-die cooling scope | **Package-level** and **server system-level** cooling under review | [2 sources] |
| Partner set | Core **equipment** makers + **back-end / post-process** companies | [2 sources] |
| Source quote on package cooling | "possibility of introducing/adopting package- and system-level cooling" + active collaboration | [2 sources: attributed Samsung-familiar person] |
| Front-end equipment second-order (BigGo) | 5.5×→40× interposer scale → proportional demand for interposer **litho / etch / deposition** tools | [1×: finance.biggo.com editorial expansion] |
| Cooling-tech industry shift (BigGo) | Aligns with **air → liquid → immersion** cooling transition | [1×: finance.biggo.com] |
| Competitive read on HCB vs HPB (BigGo) | HCB = fundamental thermal-resistance cut but **yield/cost hurdles**; HPB = keep existing process, **faster volume ramp**; parallel development = schedule/customer flexibility | [1×: finance.biggo.com] |
| Delta vs Aug Hot Chips SKH note | That note = SKH keeps **MR-MUF through HBM4E**, hybrid bonding earliest **HBM5**; **this note** = Samsung pushing **HCB + HPB + package cooling** into **HBM4E** volume window | [vault delta vs [[Research/2026-08-28 - 000660 - SK Hynix HBM4E MR-MUF HBM5 Hybrid Bonding - news]]] |
| Delta vs today's Samsung HBM4 ASP note | That note = **>$4/Gb bit ask** vs ~$1.5 HBM3E; **this note** = **thermal/packaging/interposer** competitive colour — do not merge | [vault delta vs [[Research/2026-10-03 - 000660 DRAM - Samsung HBM4 3x Bit Price Ask - news]]] |

Second free full-text sources (Evidence / Summary depth only; do **not** replace primary `source:`):

- [BigGo — AI Semiconductor Interposers to Expand 40-Fold… HBM4E Thermal Solutions (2 Oct 2026)](https://finance.biggo.com/news/fbd1df40-4a0b-4577-b566-8613c560068c) — English free full-text with market-implication section.
- [조선비즈 Korean original — AI 칩 '받침판' 40배 커진다… 삼성전자, HBM4E 발열 문제 해결에 고심](https://biz.chosun.com/it-science/ict/2026/10/02/MHAFNCALYJDI5P3MKV3F3MXINE/) — same-day Korean original (입력 2026.10.02. 15:21).

**Holdings transmission (evidence only).** **000660 (High):** HCB + HPB + package/system cooling for HBM4E volume next year, with 12-Hi samples already out (May) alongside SKH (June), is **Incumbent Erosion / packaging-thermal colour** — pressures MR-MUF-as-HBM4E-differentiator vs Samsung TC-NCF / delayed hybrid bonding. Soft support for Insight #2 (HCB leap-frog) and Mental Models HPB-as-non-hybrid path. **Does not** print Rubin %, Namics, Kinex 16-Hi, or CXMT HBM. **DRAM sleeve (Low):** interposer → WFE / advanced-packaging CapEx adjacency only. Soft **NVDA:** GTC 2026 HCB + denser packages = thermal qualification input; no allocation figure. No conviction or status change.

## Contradiction Check

**Supports** [[Theses/000660 - SK Hynix]] **§Key Non-consensus Insights #2** (MR-MUF is a process moat, not an architectural one; Samsung hybrid-bonding leap-frog / HPB path): a same-day industry exclusive that Samsung is preparing **HCB (shown at Nvidia GTC 2026)** **and** **HPB without hybrid bonding**, plus package-/system-level cooling for the **HBM4E** volume window, is inconsistent with a clean narrative that Samsung remains thermally behind SKH's MR-MUF through the entire HBM4E generation. Soft adjacency to thesis Mental Models language already noting Samsung **HPB** pursuit while hybrid bonding is deferred industry-wide.

**Pressures** the near-term **process-continuity comfort** from [[Research/2026-08-28 - 000660 - SK Hynix HBM4E MR-MUF HBM5 Hybrid Bonding - news]] (SKH Hot Chips: MR-MUF through HBM4E; hybrid bonding earliest HBM5): that note remains valid as **SKH's stated roadmap**; this Chosun package says Samsung is **not waiting** for HBM5 to field hybrid-bonding-class (HCB) and alternative (HPB) thermal answers into HBM4E. Both can be true — SKH iterates MR-MUF while Samsung dual-tracks HCB/HPB — and the competitive implication is **narrowing thermal differentiation**, which is the Incumbent Erosion substrate.

**Supports** [[Theses/000660 - SK Hynix]] **§Bear Case #3** timing colour only in the weak sense that Samsung's HCB push keeps the hybrid-bonding leap-frog **live as a technology program** even if volume HCB yield is still a hurdle (BigGo explicitly flags yield/cost). Does **not** move the revised H2 2028 / HBM5 20-Hi timing on its own.

**Soft adjacency** [[Theses/NVDA - Nvidia]]: 40×-path interposers + multi-HBM heat constrain how densely Nvidia can pack successor GPUs with HBM; Samsung's GTC 2026 HCB demo is supplier-roadmap colour already seen. Not a CoWoS/CoPoS or GPU-shipment print — shared density language only with [[Macro & Technology/CoWoS-to-CoPoS Panel-Level Packaging Transition]].

**Supports** [[Sectors/DRAM & HBM Memory]] and [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]] / [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]] only as **second-order CapEx / thermal-ecosystem** colour (interposer WFE, liquid/immersion partners) — not a DRAM ASP revision.

**Does not fire** → **HIGH** (Rubin ≥60% SKH + HBM4E sole-source + Kinex 16-Hi + Namics — none printed), → **LOW** (Samsung >35% first-wave Rubin **AND** HBM pricing −10% YoY — allocation unprinted; pricing leg already contradicted by concurrent ASP-up colour), or → **CLOSE**. Confirm: HCB in Samsung HBM4E **volume** vs demo-only; HPB vs HCB attach; teardown / equipment confirmation of package-cooling partners; next Hot Chips / GTC on SKH iHBM vs Samsung HCB/HPB; OSAT interposer field-multiplier roadmaps. Refute: HBM4E ships without HCB/HPB (TC-NCF incremental only); officials walk the 40× path; SKH discloses clear MR-MUF thermal lead at 12-/16-Hi quals. No conviction or status change.

## Source Excerpts

Primary: [CHOSUNBIZ EN — Samsung boosts HBM4E cooling as interposer size and heat soar in Korea](https://biz.chosun.com/en/en-it/2026/10/02/6IRHMQAOHVFIBMEHDWSP4XRSQQ/) — 입력 2026.10.02. 15:22.

Also reported by (cited free full-text; body depth only — do not change `source:`):

- [BigGo — AI Semiconductor Interposers to Expand 40-Fold—Samsung Electronics Extends HBM4E Thermal Solutions to Package and System Level](https://finance.biggo.com/news/fbd1df40-4a0b-4577-b566-8613c560068c) — published 2026-10-02.
- [조선비즈 — AI 칩 '받침판' 40배 커진다… 삼성전자, HBM4E 발열 문제 해결에 고심](https://biz.chosun.com/it-science/ict/2026/10/02/MHAFNCALYJDI5P3MKV3F3MXINE/) — 입력 2026.10.02. 15:21.

> "At the current pace, the interposer that carries HBM looks set to expand through nine times and 12 times to as much as 40 times." [web: biz.chosun.com] (equipment-company official; current size ~5.5× of 858 mm² EUV field)

> "In May, it shipped the industry's first 12-high HBM4E samples. HBM4E is known to apply 10-nanometer-class sixth-generation (1c) DRAM and a 4-nanometer foundry process. SK hynix also supplied 12-high HBM4E samples to key customers in June." [web: biz.chosun.com]

> "HCB removes the tiny bumps between stacked DRAM layers and directly bonds copper interconnects. The smaller interlayer gap reduces thickness and improves heat dissipation. Samsung Electronics introduced this technology at Nvidia's developer conference GTC 2026 in March. HPB is an alternative that can reduce heat even without hybrid bonding." [web: biz.chosun.com]

> "There is a possibility of introducing package- and system-level cooling technologies… We are working with core equipment makers and back-end companies to that end." [web: biz.chosun.com] (person familiar with Samsung)

> "HCB is a fundamental solution that reduces stack thickness to lower thermal resistance, but hybrid bonding process yields and costs remain hurdles. HPB can mitigate thermal issues while maintaining existing processes, enabling relatively faster volume production ramp-up." [web: finance.biggo.com]
