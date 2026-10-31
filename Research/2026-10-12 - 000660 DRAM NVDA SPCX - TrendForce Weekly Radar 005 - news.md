---
date: 2026-10-12
tags: [research, semiconductors, DRAM & HBM, NAND, packaging, '000660', dram, sndk, '285a', nvda, spcx, amat, lrcx, klac, mrvl, tsm, samsung, amd, asml]
sector: Semiconductors
ticker: '000660'
source: 'https://insights.trendforce.com/p/weekly-radar-005'
source_type: news
propagated_to: ['000660', '285A', AMAT, AMD, KLAC, LRCX, MRVL, NVDA, SNDK, SPCX, TSM]
pub: 'TrendForce Insights (free)'
title: 'Weekly Radar 005: AI Demand Pulls DRAM Supply Toward Servers'
---

# Weekly Radar 005: AI Demand Pulls DRAM Supply Toward Servers

## Thesis Delta

Consensus still prices AI memory scarcity as a uniform HBM/DRAM boom and treats PC vs server bit mix as a secondary detail; TrendForce Weekly Radar 005 (12 Oct 2026) instead makes the **reallocation** the headline — DRAM stays **Very Tight at 20W vs 8W balanced**, and suppliers are shifting bits **from PC DRAM toward server DRAM for US CSPs** because PC OEMs cannot absorb 4Q26 contract hikes. That mix move sits directly on [[Theses/000660 - SK Hynix]] / [[Theses/DRAM]] allocation and ASP durability, soft-supports flash/storage scarcity for [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]] (eSSD **16W**, HDD **50W**, both locked through 2027), and leaves [[Theses/NVDA - Nvidia]] GPU lead times **Balanced at 30–40W** while ABF stays the widest gap (**48–56W vs 12W**, +10–15% QoQ through 4Q27). Terafab colour — Musk caps TSMC at a possible sublease, Intel stays in, SpaceX/Tesla build and operate — is a foundry-strategy watch for [[Theses/SPCX - SpaceX]] ahead of TSMC’s 15 Oct print, not a conviction print. No conviction or status change on any thesis.

## Summary

TrendForce’s fifth Weekly Radar keeps the Monday Supply Chain Radar + Last Week in Tech + Week Ahead format. The 30-second frame is blunt: memory and storage stay tight well into 2027; DRAM is Very Tight at 20 weeks versus an 8-week balanced level while bit supply rotates PC → server; CSPs are securing eSSD and HDD through 2027 with HDD still at 50 weeks; Terafab puts foundry strategy back in focus ahead of TSMC earnings; and the OCP Global Summit (12–15 Oct, San Jose) is where the AI rack stack fights megawatt-scale bottlenecks — 800 VDC, liquid cooling, and co-/near-packaged optics.

The radar panel now tracks seven SKUs (CPU, GPU, DRAM, NAND/eSSD, HDD, ABF, MLCC). Status colour first, then current vs balanced lead time, then a one-line quick take. Issue 005’s tell is not a new component on the panel but a **mix shift inside DRAM**: PC OEMs’ limited ability to absorb 4Q26 contract price increases is prompting suppliers to reallocate bits toward server DRAM for US CSPs. GPU alone remains Balanced (30–40W = balanced), with NVIDIA/AMD shipping mainly Blackwell and MI350 while Rubin and MI450 systems still need tuning. Three of seven are Very Tight (DRAM, HDD, ABF); CPU, NAND eSSD, and MLCC are Tight. ABF is still the widest gap and carries an explicit sequential price call — 10–15% per quarter from 3Q26 through 4Q27. MLCC prints 35W vs 12W as smartphone and notebook ODMs slow consumer inventory builds; consumer-grade demand splits weak for low-capacitance, strong for high-capacitance.

Last Week’s three industry shifts reinforce the same tightness. (1) **Samsung preliminary 3Q26 guidance**: operating profit **KRW 107.4 trillion** (+782.5% YoY), first print through the KRW 100T mark; sales **KRW 195 trillion** (+126.6%). TrendForce reads the memory upcycle as far from over after Micron’s September strength — conventional DRAM prices still climbing, HBM4 now a meaningful contributor on NVIDIA Vera Rubin demand — while soaring memory costs squeeze Samsung’s smartphone and appliance P&L; full release **29 Oct** will show DX losses expected to widen. (2) **Terafab**: Intel CEO Lip-Bu Tan says Intel stays involved amid TSMC chatter; Musk at the 10 Oct X Takeover caps TSMC at a possible sublease “if they want, but nothing more than that,” says Tesla/SpaceX will build and operate the fab themselves, calls chipmaking one of the hardest things in the world (years to master), and still targets ~10 chip designs a year versus the industry’s roughly two years per major design. Analysts note US-government shareholding in Intel makes displacement hard. (3) **AMD Lisa Su in Korea**: meetings with Samsung and SK hynix; HBM4 shipments for MI455 getting underway; floated 3–5 year (or longer) supply-chain partnerships. LTAs are the scarce-memory playbook; deeper Samsung memory ties could also give Samsung leverage in foundry talks amid speculation AMD may adopt Samsung 2nm.

Week Ahead anchors three calendar events the live book already watches. **OCP Global Summit (Mon 12 – Thu 15 Oct)**: theme “Scaling Innovation for the AI Era”; hyperscalers (Meta, Google) plus NVIDIA, AMD, Broadcom, Marvell and rack makers on power, cooling, networking, and memory — key focus **800 VDC** as an open standard NVIDIA/Google/Microsoft are pushing, plus liquid cooling over air and optical interconnects (CPO/NPO) beyond copper. **ASML 3Q26 (Wed 14 Oct)**: sole EUV maker; after lifting 2026 twice to **€43–45B** sales and **54–56%** gross margin, will it raise again? Parse 2027 outlook for foundry/memory spend durability and China (already **14%** of 2Q26 sales) under US restrictions. **TSMC 3Q26 (Thu 15 Oct)**: guided record **$44.6–45.8B**; 2026 capex **$60–64B** with 2027 plans in focus; management has flagged **3–4 pts** margin dilution from the 2nm ramp in 2H26 plus **2–3 pts** from early overseas fabs; rivalry with Intel on A16/A14 vs 14A and CoWoS vs EMIB; possible Terafab tie-up remains a wrinkle after Intel joined.

## Framework / Mental Model

**Weekly Radar multi-component lead-time tracker.** Fixed panel this week: CPU, GPU, DRAM, NAND (eSSD), HDD, ABF, MLCC. Per item: status colour (Very Tight / Tight / Tightening / Balanced / Easing), current vs balanced lead time (weeks), one-line quick take. Re-apply weekly by updating status and lead times only. When GPU is Balanced while DRAM/HDD/ABF are Very Tight **and** DRAM’s quick take is an explicit PC→server bit reallocation, the binding constraint has moved **off the accelerator die onto memory mix, storage, and substrate film** — not a GPU shortage story. Complementary Week Ahead frame: open standards / rack architecture (OCP) vs lithography-cycle bellwether (ASML) vs AI foundry capacity/margins/Terafab (TSMC).

## Evidence

| Item / claim | Figure / fact | Holding / thesis link | Tag |
|---|---|---|---|
| DRAM | **Very Tight**; **20W** vs **8W**; PC OEMs cannot absorb 4Q26 contract hikes → bit reallocation PC → **server DRAM** for US CSPs | [[Theses/000660 - SK Hynix]], [[Theses/DRAM]] | [1×: TrendForce radar table] |
| NAND (eSSD) | **Tight**; **16W** vs **8W**; CSPs securing supply **through 2027** | [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]] | [1×: TrendForce] |
| HDD | **Very Tight**; **50W** vs **16W**; no shortening through **2027** | Storage adjacency (CSP TCO) | [1×: TrendForce] |
| GPU | **Balanced**; **30–40W** = balanced; Blackwell + MI350 main ship; Rubin / MI450 still tuning | [[Theses/NVDA - Nvidia]] | [1×: TrendForce] |
| CPU | **Tight**; **25–30W** vs **16–20W**; server CPU supply expanding but orders hard to fill | Server host / agentic mix (peer) | [1×: TrendForce] |
| ABF | **Very Tight**; **48–56W** vs **12W**; +**10–15%** QoQ price from **3Q26 through 4Q27** | Packaging / substrate; WFE backdrop [[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/KLA - KLA Corporation]] | [1×: TrendForce] |
| MLCC | **Tight**; **35W** vs **12W**; smartphone/notebook ODMs slow inventory; low-C weak / high-C strong | Consumer vs AI mix (no live MLCC holding) | [1×: TrendForce] |
| Tightness horizon | Memory + storage tight **well into 2027** | 000660 / DRAM / SNDK / 285A | [1×: TrendForce] |
| Samsung 3Q26 OP (prelim) | **KRW 107.4T** OP (+**782.5%** YoY); first >**KRW 100T**; sales **KRW 195T** (+**126.6%**) | Peer memory boom vs [[Theses/000660 - SK Hynix]] | [1×: TrendForce] |
| HBM4 / Rubin | HBM4 meaningful contributor on **NVIDIA Vera Rubin** demand; conventional DRAM prices still climbing | [[Theses/NVDA - Nvidia]], [[Theses/000660 - SK Hynix]] | [1×: TrendForce] |
| Samsung DX | Full release **29 Oct**; DX losses expected to widen as memory costs squeeze phones/appliances | Samsung concentration risk (not live book) | [1×: TrendForce] |
| Terafab roles | Tesla/SpaceX build & operate; Intel stays; TSMC at most a **sublease**; Musk ~**10** designs/yr vs ~2 yrs/major design | [[Theses/SPCX - SpaceX]]; TSMC/Intel foundry | [1×: TrendForce] |
| Lisa Su Korea | HBM4 for **MI455** underway; **3–5 year** (or longer) partnership talks with Samsung + SK hynix | [[Theses/000660 - SK Hynix]] dual-source / allocation | [1×: TrendForce] |
| Samsung foundry angle | Deeper AMD memory ties → possible leverage toward Samsung **2nm** (speculation) | Samsung foundry vs TSMC (AMD) | [1×: TrendForce] |
| OCP Summit | **12–15 Oct** San Jose; 4 days; “Scaling Innovation for the AI Era” | Rack / power / optics stack | [1×: TrendForce] |
| OCP watch points | **800 VDC** open standard (NVIDIA/Google/Microsoft); liquid cooling; CPO / near-packaged optics | [[Theses/NVDA - Nvidia]], [[Theses/MRVL - Marvell Technology]] optics adjacency | [1×: TrendForce] |
| ASML 3Q26 | Reports **14 Oct**; 2026 guide **€43–45B** / **54–56%** GM (lifted twice); China **14%** of 2Q26 sales | Litho cycle / WFE peer | [1×: TrendForce] |
| TSMC 3Q26 | Reports **15 Oct**; guided **$44.6–45.8B**; capex **$60–64B** (2026); **3–4 pts** 2nm dilution 2H26; **2–3 pts** overseas; CoWoS vs EMIB; Terafab wrinkle | TSM peer; [[Theses/NVDA - Nvidia]] / AMD demand gauge; [[Theses/SPCX - SpaceX]] | [1×: TrendForce] |
| Absences | No audited DRAM ASP % move this week; no named CSP LTA volumes; radar quick takes are TrendForce judgment, not vendor confirmations | — | [est. absence] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] / [[Theses/DRAM]]**: supports the scarcity / allocation leg already on the book. DRAM **20W vs 8W** plus an explicit PC→server bit reallocation for US CSPs is confirmatory colour for AI-server mix winning the bit fight, not a new HIGH/LOW trigger print (no named LTA volumes, no HBM4 share meter, no Samsung >35% answer). Lisa Su’s 3–5 year ask covering SK hynix + Samsung HBM4 MI455 is consistent with AMD dual-sourcing under tightness — monitoring for /sync, not a conviction raise. Samsung’s record OP reinforces extreme memory pricing power and the mean-reversion risk Vik-style roundups already flag. Net: monitoring / sync; conviction and status unchanged.

- **[[Theses/NVDA - Nvidia]]**: GPU **Balanced 30–40W** with Blackwell as the main ship **supports** delivery colour and **challenges** any residual “GPU is the only scarce AI SKU” framing — same fork prior Radars have drawn. HBM4 as a meaningful Rubin contributor is demand-side colour for the next platform, not a board-meter or CUDA/ASIC trigger. OCP 800 VDC / optics watch is rack-architecture adjacency. Conviction / status unchanged.

- **[[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]**: eSSD **16W vs 8W** with CSP securing through 2027, plus HDD **50W** with no shortening through 2027, **supports** multi-year flash/storage tightness as CSP TCO keeps HDD in the stack then fills with QLC eSSD. No SanDisk/Kioxia-named ASP or bit-supply print in this issue — soft adjacency only. Conviction / status unchanged.

- **[[Theses/SPCX - SpaceX]]**: Musk’s Terafab comments (build/operate themselves; TSMC sublease-only; ~10 designs/yr ambition; years to master) **support** SpaceX/Tesla as the operator of record and **cap** the market chatter that TSMC displaces Intel. This is strategy colour ahead of TSMC’s 15 Oct print, not fab groundbreaking, process-node proof, or a capital-structure trigger. US-government Intel shareholding as analyst glue is political colour, not a SpaceX falsifier. Conviction / status unchanged.

- **Equipment stack ([[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/KLA - KLA Corporation]])**: ABF **48–56W** with a named **+10–15% QoQ through 4Q27** is the sharpest packaging/substrate price signal on the table — WFE/AP backdrop, not a Lam/AMAT/KLA order print. ASML 14 Oct (2026 guide already lifted twice; 2027 outlook; China mix) and TSMC 15 Oct (capex $60–64B; 2nm/overseas dilution) are the near-term cycle reads. Conviction / status unchanged.

- **[[Theses/MRVL - Marvell Technology]]**: OCP optics watch (CPO / near-packaged optics alongside Broadcom/NVIDIA) is networking adjacency for the megawatt-rack stack — no Marvell-named product or attach print here. Soft watch only.

- **Samsung (no live-book thesis assumed)**: record memory OP with DX losses expected to widen is the strongest single confirmation that AI memory is carrying Korean electronics P&L — and the concentration risk if DRAM/HBM pricing rolls over. Full divisional break on **29 Oct** is the next data point.

No conviction or status changes on any thesis.

## Source Excerpts

> "DRAM stays Very Tight at 20 weeks versus an 8-week balanced level, while suppliers are shifting bit supply from PC DRAM toward server DRAM. CSPs are also moving to secure eSSD and HDD supply through 2027, with HDD lead times still at 50 weeks." [1×: TrendForce]

> "PC OEMs' limited ability to absorb the 4Q26 contract price increases is prompting DRAM suppliers to reallocate bit supply from PC DRAM toward server DRAM, primarily to meet demand from US CSPs." [1×: TrendForce radar table]

> "Capacity additions for ABF substrates are lagging well behind fast-growing demand… We expect sequential price increases of 10–15% per quarter from 3Q26 through 4Q27." [1×: TrendForce radar table]

> "Operating profit exploded 782.5% year over year to KRW 107.4 trillion… sales more than doubled to KRW 195 trillion… HBM4 is now a meaningful contributor, riding demand for NVIDIA’s Vera Rubin." [1×: TrendForce]

> "Musk… saying the foundry giant could sublease part of Terafab 'if they want, but nothing more than that.'… Tesla and SpaceX plan to build and operate the fab themselves… goal of advancing around 10 chip designs a year." [1×: TrendForce]

> "AMD CEO Lisa Su… confirming that HBM4 shipments for the MI455 are getting underway… supply-chain partnerships spanning three to five years or more." [1×: TrendForce]

> "A key focus is 800 VDC… NVIDIA, Google and Microsoft are working to establish as an open industry standard… optical interconnects, including co-packaged and near-packaged optics." [1×: TrendForce]

> "TSMC… guided for record revenue of $44.6–45.8B… 2026 budget of $60–64B… 3–4 points of dilution from the 2nm ramp in 2H26, plus 2–3 points from overseas fabs… possible tie-up with Musk’s Terafab." [1×: TrendForce]
