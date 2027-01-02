---
publish: true
date: 2026-04-15
tags: [thesis, semiconductors, NAND, SNDK, SanDisk, memory, AI-storage, HBF]
status: active
conviction: medium
sector: NAND Memory & Storage
ticker: SNDK
key_metrics_last_refreshed: 2026-12-31
quartr_id: 20214
---

# SanDisk Corporation (SNDK) — The AI Storage Pure-Play Building the Missing Memory Tier

## Summary

9 December 2026. Sandisk’s $11.03B Q1 FY27 revenue and 85.1% adjusted gross margin established exceptional pricing on the existing book, while the [19 November filing](https://www.sec.gov/Archives/edgar/data/2023554/000162828026075127/sndk-20261119.htm) settles the per-share confusion: an eight-for-one split, not a discontinuity in enterprise value. The holding was removed on 5 December; the sector exposure still in the live book is SK hynix [Company disclosure](https://www.sandisk.com/company/newsroom/press-releases/2026/2026-10-29-sandisk-reports-fiscal-first-quarter-2027-financial-results). The core question survives the split: contracted enterprise flash and future high-bandwidth flash may retain more value than commodity wafers, but neither a tape-out nor near-peak current margins constitutes a contractual floor on the next generation.

## Key Non-consensus Insights

- **HBF fills Jensen Huang's "completely unserved market": this is a TAM creation event rather than a TAM capture event, and the market is pricing it as an option rather than a probability.** HBF bridges HBM ($8-10/GB, 24-144GB) and enterprise SSDs ($0.10-0.20/GB) with ~$1/GB, 1.6 TB/s bandwidth (within 2.2% of HBM on Llama 3.1 405B inference), and 512GB-1TB per stack. SK Hynix OCP standardization partnership (February 2026) eliminates "Betamax risk": the two largest NAND and HBM suppliers jointly defining the standard. First HBF die taped out August 2026; samples 2027 (slipped from H2 2026), commercial products to follow. The commercially realistic early form is mixed HBF (+HBM) — read-dominant weights in HBF, write-heavy KV remaining in HBM — not the Investor Day HBF-only demo. Damnang’s 18 August bottom-up puts Google, not NVIDIA, at ~89% of a $0.95B base-case HBF revenue line ($0.84B of $0.95B); NVIDIA’s disclosed Rubin stack (288GB HBM4, 22TB/s, Dynamo, Groq LPX SRAM, NVLink Fusion) gives it little incentive to put HBF in a general-purpose GPU baseline. Direct revenue even at a $4.22B scale case is not the re-rate; second-order mix, 3–4× wafer absorption, and NBM-style cyclicality are. The Low-sleeve option’s strike is Google/Meta attach plus 512GB-class packaging yield, not Rubin HBF confirmation. Per [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]. **Hot Chips Day 1 (Jason's Chips, 24 Aug) is the HBF-realism pass, not a kill.** OXMIQ/PRAXMATI: HBF is **8–16× HBM capacity** and **25× worse** on bandwidth/latency vs HBM-G2 (~13× vs G3 on α); the metric that matters is $/token, not $/GB; useful attach is low-batch, personal/private boxes, and expert-parallelism (8 GPUs sharded → 2 HBF-capacity nodes), **off** the high-batch / high-interactivity Pareto where you are memory-bandwidth constrained [web: jasonschips.ai]. Author entered bullish after SanDisk Investor Day, left "slightly less bullish." That is closer to this file's own 18 August mix-HBF sleeve and "Google not NVIDIA" attach than to Investor Day "within 2.2% of HBM." Challenges the HBM-equivalent wording of this insight and Q1; does **not** answer Q4 (2027 samples vs 2028+ slip) and is not a 2027 sample-yield print. If the category works, NAND bit-to-HBM-like-cube conversion is a ~9× trade (SLC not TLC, then HBM-style stack) — shared with [[Theses/285A - Kioxia]] via Flash Ventures, not a 2026 earnings line. Per [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]. SNDK has no `## Conviction Triggers` to test.

- **The margin trajectory is structural, not cyclical: SanDisk is undergoing a permanent business model transformation.** Gross margins: 22.7% to 29.9% to 51.1%, guided 65-67%, then Q3 78.4% / Q4 printed **84.6%** on $8.97B (+51% QoQ; ~2/3 of sequential growth from price), Q1 FY27 guided 83–85%. Investor Day FY28–30 model: ~80% GM / 75% OM / 50% FCF, "revenue consistent with bit growth" (implied flat ASP). NBM floors now $93.9B / 10 agreements / ~50% FY27 bits, with management claiming ~80% GM even at the floor, every year. Pre-acquisition SanDisk peaked at 42-43%; 65%+ was already unprecedented; the 80% floor-GM guide is the explicit bet against that base rate, still untested in a downcycle.

- **The March 2026 TurboQuant selloff was a category error that created a re-entry point: NAND is architecturally immune to KV cache compression.** TurboQuant compresses DRAM-resident KV cache 6x; SanDisk fell 5.7-10% alongside DRAM/HBM names. Zero effect on training data storage (Llama 3 = 2.4 exabytes), checkpoint storage (105GB-18TB per save, every 1-4 hours), enterprise SSD throughput, or model weight storage. Jevons Paradox applies: TurboQuant enables concurrency scaling from 16 to 100 users per H100, context window inflation to 1M-10M tokens, and local AI inference democratization, all increasing aggregate storage demand.

- **SanDisk's consumer brand heritage is an underappreciated pipeline into enterprise qualification: the Stargate program's progress validates this.** 35+ years of procurement relationships with every major OEM convert into enterprise qualification pipelines. Stargate program: 2 hyperscaler qualifications active, 5 more in pipeline. DC SN670 128TB described as "gold standard" for AI inference. Enterprise SSD share entered 2026 at just 4.1%; Datacenter revenue then printed $2.98B in Q4 FY2026 (+103% QoQ; FY2026 $5.15B, +437% YoY); the step-change is underway in revenue terms, with the remaining quals the next leg.

- **Edge AI and local inference create a net-new NAND demand vector that no analyst model has properly sized.** Local inference on Apple M3 Ultra/M4 Max via Q4.2/Q3.6 quantization creates demand for fast storage (model loading, checkpointing, caching) that didn't exist 18 months ago. Microsoft AI PC spec mandates shift average SSD capacity from 512GB to 1-2TB. SanDisk's Edge segment: 60% of FY2026 revenue at $12.16B, +195% YoY. Entirely outside traditional NAND forecasting models built on unit shipments and rack counts.

## Outstanding Questions

- **Can HBF achieve commercial viability, or will it follow Intel Optane into technology graveyard?** HBF's 2.2%-of-HBM performance on Llama 3.1 405B is compelling in simulation, but Optane also showed promising lab results before failing commercially due to niche TAM, high manufacturing costs, and ecosystem resistance. The critical differences (SK Hynix partnership for standardization, OCP workstream, alignment with NVIDIA Rubin) reduce but don't eliminate this risk. The IC should assess: (1) whether NVIDIA commits to HBF integration on Rubin PCBs, (2) CBA-based manufacturing yields at scale, (3) whether hyperscalers are willing to re-architect their memory hierarchy for a new tier. The H2 2026 sampling window has been missed (first samples now 2027); if yields disappoint or NVIDIA stays uncommitted, the "AI premium" embedded in SanDisk's valuation could evaporate rapidly. *(Sources: [[Research/2026-01-18 - SNDK - Gemini AI Investment Canvas]], [[Research/2026-01-17 - SanDisk HBM and NAND in AI]])*
  - *2026-08-15 /sync:* Ilkbahar taped out the first HBF memory die; **first samples moved to 2027** (H2 2026 sample window has slipped). Authors treat the slip as acceptable because FY30 HBF revenue is modeled at $0: free upside, not a loaded estimate. META joined the consortium (with SKHY / GOOG / Tencent). The 4-HBF-GPU = 8-HBM-GPU coding-agent benchmark is single-sourced [1×: Asymmetrical Bets]. NVIDIA ICMS/GIDS route-around is unchanged.
  - *2026-08-27 /sync:* Jason's Chips Hot Chips Day 1 — HBF 25× α gap vs HBM-G2; attach is low-batch / EP capacity, not HBM-substitute in a dense rack. Sentiment mark ("slightly less bullish"), not a sample-yield print. Q4 (2027 vs 2028+) untouched.

- **Is the ~80%+ gross margin structure sustainable, or is it a cyclical peak that will revert?** NAND gross margins at this level (84.6% printed in Q4 FY2026, 83–85% guided for Q1 FY2027, ~80% modeled for FY28–30) are unprecedented in industry history. The structural arguments (CBA cost efficiency, mix shift to enterprise, separation from HDD drag) are compelling, but NAND has a 100% historical track record of creating oversupply that crushes margins. If Samsung breaks capex discipline (it has done so in every prior cycle) or YMTC Phase III ramps aggressively, pricing could reverse. The IC should model: (1) SanDisk's margin floor under a severe pricing scenario (the 2022–2023 trough saw single-digit to negative margins), (2) whether the enterprise/AI mix shift genuinely provides structural margin protection, (3) the degree to which LTA contracts vs. spot pricing affect margin durability. **2026-10-14:** S&P's ~80% FY27 EBITDA-margin base case puts an outside view inside the bull range for one more year, but S&P names competitor capacity "by 2028" as its risk, the same fork as the 2028–29 supply wave. The IG/Stable rating moves the solvency leg, not the margin leg.

- At $89.60, roughly 3.4× the earlier $211 pre-split FY27 estimate after dividing EPS by eight, how much of prospective earnings can survive the first genuine NAND contract repricing? A lower market price alone cannot establish an entry multiple on mid-cycle earnings.

- **Can SanDisk's enterprise SSD market share inflect from 4.1% to meaningful levels?** SanDisk ranks behind Samsung (35%), Solidigm/SK Hynix (30%), and Micron in enterprise SSD revenue. The Stargate program's 2 hyperscaler quals + 5 in pipeline is promising, but hyperscaler qualification cycles are 12–18 months. Q4 FY2026 Datacenter revenue of $2.98B (+103% QoQ) says the inflection has begun in revenue terms even before the pending quals convert. Samsung and Micron have deeper data center relationships, dedicated enterprise sales forces, and the bundling advantage of offering DRAM + NAND as a package. SanDisk's 89% customer concentration in top 7 cloud providers creates both opportunity (massive individual contracts) and risk (asymmetric negotiating leverage if they consolidate suppliers).

- **What is the tail risk from Kioxia JV competitive tension?** Kioxia and SanDisk share fabs but compete on controllers, firmware, and enterprise SSD sales. SanDisk's Stargate DC SN670 128TB competes directly with Kioxia's LC9 245TB. If one partner gains significant enterprise share at the other's expense, the incentive to cooperate on shared capacity could erode. Additionally, Kioxia's die-supply model to hyperscalers could undercut SanDisk's finished SSD sales if hyperscalers prefer bare die. The JV extension to 2034 provides structural stability, but competitive friction within the partnership is an underappreciated risk.

- **How does SanDisk compete in a world where Samsung enters HBF?** Samsung has announced aggressive CXL Memory and Z-NAND initiatives. If Samsung, with its 30–35% NAND share and $73.2B capex budget, launches a competitive HBF product, SanDisk's first-mover advantage narrows. Samsung's scale advantage means it can outspend SanDisk 10-to-1 on R&D and manufacturing capacity. The SK Hynix partnership provides some protection through joint standardization, but Samsung has historically bulldozed through standards with volume and pricing.

- **What is the real exposure to algorithmic efficiency compounding?** TurboQuant alone doesn't threaten NAND. But if TurboQuant + Muon optimizer (35% training acceleration, halves GPU requirement) + Block AttnRes + quantization compound, total GPU count per data center drops dramatically → fewer enterprise SSDs per rack. Current evidence favours Jevons Paradox (proliferation > efficiency), but a scenario where algorithmic efficiency gains outpace demand growth is the genuine non-obvious bear case. The IC should monitor aggregate hyperscaler GPU procurement trends as a leading indicator.

- **Are the NBM ≥80% GM contracts enforceable in a NAND glut?** Management frames the floor; the sources disclose no pricing mechanism, duration, take-or-pay penalty or volume ([[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]]). Morgan Stanley models 2027 NAND bit supply +30% against demand +23% and calls AI an offset to consumer weakness, not a NAND transformation ([[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]). Answered by: 10-Q contract liabilities and customer deposits, and how contract prices behave if 2028 spot falls below them.
- **What share of Datacenter bits shifts to SLC, and does '1–1.5% of capacity → ~4% of effective supply' hold? (added 2026-11-26)** Management's claim (via Citi's 23 Nov note) would offset a meaningful slice of the 25–30% 2027 bit-supply growth TrendForce projects, but it is a management estimate passed through three intermediaries with no customer, volume or price attached `[1×: Citi via Longbridge]`. Answered by: SLC share of Datacenter bits and any LTA price disclosure in the Q2 FY27 print (late Jan 2027).
- **Where are SanDisk's HBF wafers made, and is the Flash Ventures veto leverage or a renegotiation trigger? (added 2026-11-26)** The JV bars third-party production and above-plan capacity through 2034, which makes SanDisk the gatekeeper on any SK hynix–Kioxia production cooperation; SanDisk is aligned with SK hynix on HBF while Kioxia sits outside it `[1×: BigGo/Yonhap]`. Using JV tools for HBF could force an allocation renegotiation with Kioxia. Answered by: HBF fab-location disclosure; any Flash Ventures amendment; SK hynix stake moves after the 2028 voting-cap lapse.

## Business Model & Product Description

SanDisk Corporation was founded in Silicon Valley in 1988 (as SunDisk Corp.) by three immigrant technologists: Dr. Eli Harari (Israel), Sanjay Mehrotra (India), and Jack Yuan (Taiwan). Harari had developed critical floating-gate EEPROM technology at Intel that proved the viability of flash memory storage. The team pioneered what Harari called "System Flash": combining flash memory with a controller to emulate a disk drive. In 1991, SanDisk produced the world's first flash-based SSD (2.5-inch, 20MB, for IBM). The company IPO'd on NASDAQ in November 1995, co-developed the CompactFlash standard, and formed a transformative joint venture with Toshiba (now Kioxia) in 2000 that gave SanDisk guaranteed supply of cutting-edge flash at cost. SanDisk was acquired by Western Digital in May 2016 for ~$16B. After nearly a decade inside the conglomerate, SanDisk was spun back out as an independent public company on February 24, 2025, re-listing on NASDAQ under its original SNDK ticker.

**The Business Model in Analogy:** SanDisk can be understood as "AMD post-spinoff of GlobalFoundries": a fabless-like designer that accesses manufacturing through a dedicated JV partner at cost-plus economics, competing on product design, firmware, and go-to-market rather than bearing full fab ownership. The Flash Ventures JV with Kioxia (SanDisk holds 49.9%) provides wafers from eight fabs in Japan at cost-plus pricing, giving SanDisk functionally equivalent economics to a fully integrated manufacturer without the capital burden. This is SanDisk's most underappreciated structural advantage.

**Revenue Segments (FY2026, ended July 3, 2026):**

1. **Edge (formerly Client): 60% of revenue ($12.16B FY2026, +195% YoY):** Storage for PCs, smartphones, automotive, and IoT. The largest segment by revenue. Benefiting from the "AI PC" upgrade cycle (Microsoft mandating high-speed storage, average SSD capacity shifting from 512GB to 1–2TB) and edge AI inference requirements. Products include PCIe Gen 4/Gen 5 NVMe client SSDs and UFS 4.0 mobile storage. The "SanDisk Optimus" rebrand at CES 2026 positions these products at premium price points for AI developers and gamers.

2. **Consumer: 15% of revenue ($2.94B FY2026, +29% YoY; Q4 $556M, -32% QoQ as supply steers to datacenter):** Retail products including SD cards, microSD, USB flash drives, and portable SSDs. SanDisk is the dominant global brand in removable consumer storage. Steady cash flow generator with brand moat. Recent success with co-branded storage for Nintendo Switch 2.

3. **Datacenter: 25% of revenue ($5.15B FY2026, +437% YoY; Q4 $2.98B, +103% QoQ = a third of Q4 revenue):** Enterprise SSDs for hyperscale data centers and enterprise OEMs. The fastest-growing and highest-margin segment: overtook Consumer during FY2026. The Stargate program's DC SN670 128TB enterprise SSD is the flagship product, described as the "gold standard" for AI inference workloads. BiCS8 QLC Stargate product advancing through hyperscaler qualification. This segment represents the future of SanDisk's margin expansion story.

**Key Product Lines:**

- **DC SN670 "Stargate" Enterprise SSD:** 128TB capacity, BiCS8 QLC NAND, PCIe NVMe interface. Designed for AI inference workloads. Two hyperscaler qualifications active, three more plus a top storage OEM planned for calendar 2026.
- **DC SN861 Enterprise SSD:** PCIe Gen5, 1 DWPD, up to 7.68TB. Competitive but not class-leading (Micron 9550 MAX dominates benchmarks).
- **SanDisk Optimus GX Pro:** Consumer/prosumer NVMe SSD, marketed for AI developers and high-end gaming.
- **High-Bandwidth Flash (HBF):** Pre-revenue, in development with SK Hynix. Combines 3D NAND flash with advanced packaging (TSVs, CBA) to create NAND-based memory with HBM-like bandwidth. 512GB–1TB per stack. First die taped out August 2026; samples 2027, commercial products to follow (the company's FY2030 model still carries $0 HBF revenue).

**HBF Technology Deep Dive:**

HBF borrows architectural principles from HBM to create what is effectively "NAND-based HBM." The key innovations:
- **CBA (CMOS directly Bonded to Array):** Memory array and control logic on separate wafers, bonded together. Enables faster, more complex logic to drive memory cells, unlocking parallelism impossible in traditional NAND.
- **Through-Silicon Vias (TSVs):** 16 layers of 3D NAND stacked vertically with thousands of simultaneous data pathways, delivering 1.6 TB/s read bandwidth in Gen 1.
- **Non-volatility advantage:** Unlike HBM (DRAM-based, requires constant refresh power), HBF retains data without power, critical as AI clusters scale to megawatt power envelopes.
- **Performance benchmark:** Within 2.2% of hypothetical unlimited-capacity HBM on Llama 3.1 405B inference. "98% of the performance for 10% of the cost per gigabyte."

**Financial Trajectory:**

| Period | Revenue | Gross Margin | EPS | Key Events |
|--------|---------|-------------|-----|------------|
| Q1 FY2026 (Oct 2025) | $2.31B | 29.9% | $1.22 | Beat consensus; Datacenter +26% QoQ |
| Q2 FY2026 (Jan 2026) | $3.025B | 51.1% | $6.20 | Beat by $350M; 61% YoY growth |
| Q3 FY2026 (Apr 2026) | $5.95B | 78.4% | $23.41 | ~$1.2B above the $4.4–4.8B guide high |
| Q4 FY2026 (Aug 2026) | $8.97B | 84.6% | $39.25 | +51% QoQ (~2/3 price); guide was $7.75–8.25B / $30–33 |
| Q1 FY2027 (guide) | $10.3–10.8B | 83–85% | $44–46 | Bit growth + higher pricing |
| FY2027E (consensus) | ~$48.6B | — | ~$211 | Pre-split historical estimate; $26.38 post-split, not a current forecast |

**Balance Sheet:** Net cash ~$4.4B at FY2026 close (cash ~$4.8B; $500M net debt at separation). FY2026 operating cash flow $11.7B vs $84M in FY2025. $4.5B of the April $6B buyback executed within FY2026; a new $14B authorization (Aug 5, 2026) lifts remaining repurchase capacity to $15.5B (~14.5% of the refreshed ~$106.9B market cap, against ~8.6% of shares on the earlier basis), funded from operating cash flow, at cycle-peak prices. WD stake liquidation (February 2026) generated $3.17B for debt reduction. S&P 500 member since November 2025. **S&P upgraded SanDisk BB+ → BBB, Stable (12 Oct 2026)**: two notches into investment grade on AI NAND pricing plus a debt-free balance sheet. S&P's FY27 base case is ~80% EBITDA margin, revenue +125% (Investing.com: "double") and FCF >$23B (from >$15B), and SanDisk stays net cash on an adjusted basis that counts Flash Ventures equipment-lease guarantees as debt [3 sources: investing.com, tipranks.com, S&P summary] ([[Research/2026-10-14 - SNDK 285A - SP Upgrades SanDisk BBB From BB Plus 23B FCF FY27 - news]]).

## Industry Context


**2026-10-15 NAND competitive colour (synced).** Counterpoint (via Chosun Biz): **YMTC ranked #3 by global NAND shipment volume in Q2 2026 at 14%**, ahead of Kioxia and Micron, behind Samsung (25%) and SK hynix (22%) — **#2 if Solidigm counted separately** — while still **#5 by revenue** on consumer mix (eSSD lag). Near-term falsifier for oligopoly insulation is **pricing power / mix**, not whether YMTC ships bits; Counterpoint sketches eSSD ~39% of YMTC revenue by 2028. Separately, CXMT’s 4F² DRAM rout spilled into NAND names including SanDisk on perception — soft adjacency only. Per [[Research/2026-10-15 - SNDK 285A - YMTC Q2 2026 Third Global NAND Shipments Counterpoint - news]] / [[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]].

SanDisk is a **true cyclical (contestable capacity + commodity output) priced at the sharpest margin peak in NAND history**. Q4 FY2026 printed **84.6%** non-GAAP gross margin (Q3: 78.4%), Q1 FY2027 is guided 83–85%, and no NAND vendor has held >70% gross margin beyond ~3 quarters in the industry's history; the streak stands at two printed quarters with a third guided. Three forward questions decide whether this is a cycle top to fade or a genuine reclassification toward semi-cyclical (the [[Industry - Semiconductors]] #13 call, held here as a live tension, not a verdict): (1) is SanDisk's **production cost/yield edge structural** or a shared-JV artifact that commoditizes; (2) does **HBF create an owned layer** or a co-led open standard NVIDIA routes around; (3) does the **NAND supply/demand deficit persist to 2030** or roll in 2027–28. The evidence below arms both sides; the disconfirming datapoints are dated at the end.

**The AI memory hierarchy and the "missing middle":**

| Tier | Technology | Speed | Capacity | Cost/GB | Purpose |
|------|-----------|-------|----------|---------|---------|
| L1 | GPU Registers/SRAM | Fastest | KB–MB | Extremely high | Active computation |
| L2 | HBM (HBM3E/HBM4) | ~2 TB/s | 24–144GB | $8–10 | GPU-adjacent; model weights, hot KV cache |
| **GAP** | **HBF (2027+) contested — see below** | **1.6 TB/s** | **512GB–1.5TB** | **~$1** | **"Working memory" for inference** |
| L3 | Enterprise SSD (NVMe) | ~14 GB/s | 4–256TB | $0.10–0.20 | Cold storage, training data, checkpoints |
| L4 | HDD | ~0.5 GB/s | 20–30TB | $0.02 | Archive, backup, data lake |

Jensen Huang called this gap a "completely unserved market" at CES 2026. The unresolved question is who fills it and how: on-package HBF (SanDisk/SK Hynix), or networked flash reached via NVIDIA's own DPU path (see HBF subsection). Both validate NAND-as-AI-memory-tier; only one carries a premium for SanDisk. Another route to flash does not require HBF: MiniMax's open-source MFlashKV keeps full KV-cache history on NVMe, Google stores persistent Gemini API cache on SSDs, and Iluvatar CoreX moves data directly between GPU memory and NVMe [1×: finance.biggo.com]. These broaden enterprise SSD demand, but BigGo expects 2027 NAND growth from shipments rather than further price increases, consistent with the contrast between volume and pricing below; SanDisk co-launched the first HBF specification with SK hynix in June 2026, and no HBF shipment figures were reported ([[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]).

### NAND supply & demand to 2030 — the cycle math

**The second derivative has already rolled.** NAND contract pricing decelerated from **+70–75% QoQ (Q2 2026) to +10–15% QoQ (Q3 2026, TrendForce July 2026)**: still rising, but the pace collapsed. Sigmaintell reported at the end of December that general-purpose NAND shows signs of oversupply, contrasting with higher mobile DRAM prices caused by capacity moving to AI servers [1×: Sigmaintell via Seoul Economic Daily, invezz.com]; the DRAM increase does not indicate a recovery across all memory ([[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]). This corrects the vault's earlier "flat-to-−5%" read: blended contract is not negative; **only client SSD, NAND wafer, and spot/consumer are flat-to-soft, while enterprise SSD keeps climbing.** Per [[Industry - Semiconductors]] #7, this is the classic "units-up + price-increments-fading" signature of a cycle transitioning from shortage toward peak; the phase clock now runs ahead of the "supercycle-through-2027" narrative clock.

| Year | Bit demand growth | Bit supply growth | Balance | Contract pricing direction |
|------|-------------------|-------------------|---------|----------------------------|
| 2026 | +20–22% | +15–17% | 3–7pp deficit | Up sharply H1, decelerating H2 (Q3 +10–15%) |
| 2027 | ~16–20% (AI/eSSD-led) | Mid-to-high teens; new fabs not yet in volume | Deficit narrows, tips mid-year | **Peak then roll H2** (bull: still tight; Yole: down-cycle begins) |
| 2028 | ~15–16% | Rising — P5, Micron Fab 10B (both H2'28), YMTC Wuhan-3 | Surplus risk | Normalizing / down |
| 2029 | ~14–16% | Elevated (Kioxia 2× vs FY24, YMTC ramp) | Oversupply plausible | Trough / normalization |
| 2030 | ~14–16% (IDC ~16% bit-CAGR '24–'29) | Density-led + YMTC | Balancing; HBF net-new upside | Normalized; long-run ASP erosion reverts toward ~13%/yr |

**Supply is the consensus blind spot, and it cuts both ways.** Near-term the deficit is real and *structural*, not voluntary discipline: Korea+US NAND wafer capacity has been **cut ~40% from the Q4-2022 peak (~1,100K → 670–700K wpm)**, Samsung is **physically removing NAND tools and converting lines to DRAM**, and 2026 NAND capex is just **$22.2B (+5%) vs DRAM $61.3B (+14%)**. The mechanism is margin arbitrage (HBM ROIC ~2× NAND, SK Hynix operating margins ~62%), so **the NAND deficit is mathematically protected only as long as the HBM-to-NAND margin spread stays wide** (per [[Sectors/NAND Memory & Storage]]: HBM gross margin is the single best leading indicator of NAND cycle exit). But the same 2025–26 panic seeded a **2028–29 supply wave**: Samsung P5 (MP H2 2028, likely net-neutral as it backfills converted NAND), **Micron Fab 10B ($24B, H2 2028)**, Kioxia doubling bits by FY2029, and **YMTC scaling Wuhan-3 toward a stated ~500K-wpm ambition**, landing exactly on the historical 18–30-month-lagged bust timing ([[Industry - Semiconductors]] #3/#17). SanDisk and Kioxia are themselves now marginal supply: **combined Flash Ventures capex +41% YoY**.

Demand mix is the durability argument. **Enterprise/AI SSD overtook smartphones as the single largest NAND end-market in 2026**: 48% of industry bits shipped by Q2 2026 (Counterpoint) (~16TB SSD per high-end AI GPU; an NVL72 rack ≈ 1.16 PB of NAND). Consumer is the offsetting drag: Gartner sees **global PC units −10.4% in 2026** as memoryflation pushes memory to ~35% of PC BOM (from 15–18%), forcing spec cuts. Net industry revenue: 2025 NAND ~$65–70B → 2026 estimates span **$94B (Gartner, stale) to $147B (TrendForce, +112%)**; a clean 2030 $-TAM is genuinely un-forecast by tier-1 houses (realistic $100–150B+ depending on where ASP normalizes). This directly feeds [[Theses/PSTG - Pure Storage]] COGS and parallels the [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects|DRAM cycle note]]'s "equities lead prices by ~2 quarters" framing: the NAND price peak (H2 2027 consensus) is later than the equity risk/reward inversion.

### Production cost & yield delta vs peers

**The 78.4% gross margin is a price story, not a cost story, and the distinction is the whole thesis.** Gross margin moved 51.1% → 78.4% in one quarter while bit shipments were flat-to-down; cost-per-bit cannot move 27 points in a quarter. Management attributes the beat to **"mix shift and the pricing environment, not cost reductions."** The JV + technology edge explains a defensible mid-cycle *floor* (NAND mid-cycle GM historically 25–40%), never the peak.

Absolute $/GB and yield-% are **modeled, not disclosed**: no vendor publishes them, so the vault's prior $0.055–0.077/GB bands are unverifiable model outputs. What is measurable (bit density, deck count, relative wafer cost) revises the prior cost ranking on two names:

| Vendor (leading node) | TLC density | Decks for that density | Rel. wafer cost | Node-transition yield posture | Structural cost read |
|---|---|---|---|---|---|
| **Kioxia/SanDisk — Flash Ventures** (BiCS10 332L) | **>29 Gb/mm² (industry lead)** | fewest HAR-etch steps for density | **~$2,000 (UBS — lowest)** | BiCS10 sampling 2026 → MP 2027 | **Cost + density leader** |
| Micron (G9 276L) | 21.5 Gb/mm² (measured) | **2 decks** | Model-dependent | "Mature yields in record time" | **Now cost-competitive — contradicts prior "laggard" tag** |
| SK Hynix/Solidigm (V9 321L) | 21 Gb/mm² | **3 decks** (V8→V9: +30% process, +20% etch steps) | ~$6,000 (UBS) | High step-count | Structurally expensive despite first QLC |
| Samsung (V9 286L / V10 400L+) | n/d — QLC delayed | 1 → 2 (V10 W2W) | ~$4,000 (UBS) | Cryo-etch delays; dual-node slip | Density/cost **laggard** at leading edge |
| YMTC (Xtacking 294L) | ~20.5 Gb/mm² | 2 (W2W) | Subsidy-driven | Opaque | Edge is subsidy/price (>15%), **not density** |

Two revisions to the prior vault view: **Micron's 2-deck G9 achieves the same 21 Gb/mm² SK Hynix needs 3 decks for, making Micron cost-competitive-to-leading, not the cost laggard the thesis previously assumed**; and **SanDisk/Kioxia's edge is not primarily "CBA architecture."** UBS pegs Kioxia wafer cost at **~$2,000 vs Samsung ~$4,000 and Micron/SK Hynix ~$6,000**, ~50% of Samsung, and attributes it to **lateral (cell-shrink) scaling discipline + JV capex-sharing + Japan fab base**, not CBA per se. The "12–15% CBA cost advantage" claim is not cleanly corroborated (vendors decline to quantify it; the disclosed figure is ~10% cost/GB from staying at 332L vs racing to 400L+). **This architecture edge commoditizes by 2027–28** as all five vendors reach wafer-to-wafer hybrid bonding (Kioxia/YMTC 2024–25 → Samsung 2026 → SK Hynix/Micron 2027); W2W bonding is "already mature and not particularly expensive." The durable moat is wafer-cost discipline + the JV, not the bonding technique.

**The forward cost-curve is the bear's strongest card.** Bit-cost decline is decelerating: Micron guides to **"low-to-mid-teens %/yr" (down from the ~21% 3D-NAND-era rate)** as HAR-etch physics, string-stacking, and rising capital intensity bite (1,000 layers by 2030 yields only ~100 Gbit/mm², i.e. 3× layers → ~3.4× density, sublinear). SanDisk is **one node behind on raw layers** (332L vs Samsung V10 400L+, SK Hynix 375L) but ahead on density-per-wafer. The genuinely thesis-critical fork: bears argue **BiCS10 inverts the historical cost-per-bit downtrend** (rising per-bit cost → margin compression from the 84.6% peak independent of the price cycle); management claims capex-as-%-of-revenue "continues down substantially." The Aug 2026 print + Investor Day settled only the price side (84.6% printed, FY28–30 ~80% modeled); the cost-curve fork stays open until pricing normalizes and per-bit cost becomes visible.

**JV structure carries an under-appreciated downcycle risk.** SanDisk (49.9%) pays cost-plus-small-markup on wafers, funds ~half of Flash Ventures capex, but **pays half of FV fixed costs regardless of output taken**, i.e. operating deleverage in a downturn. The $1.165B services agreement (2026–2029) and JV extension to 2034 lock the structure in both directions. S&P (Oct 2026) counts the FV equipment-lease guarantees as debt and still gets net cash, and flags rising parent loans to Flash Ventures inside capex: the deleverage risk is real but now sits on a third-party stress-tested balance sheet.

### NAND competitive position & the $93.9B contracted book

SanDisk's ~12% NAND share ranks it #5 (Q1 2026 top-5 revenue: Samsung $13.5B/31.6% · SK Hynix+Solidigm $7.5B · Kioxia $6.0B · **Micron & SanDisk ~$5.95B each**, SanDisk datacenter revenue +200% QoQ). Combined Flash Ventures output with [[Theses/285A - Kioxia]] is ~30% of global bits. The genuinely new structural datapoint is the **"New Business Model" contracted book**, stepped up at the 13 Aug 2026 Investor Day ([[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]): **$93.9B minimum revenue at floor prices across 10 agreements / 8 customers (3 hyperscalers), ~50% of FY27 bits and ~two-thirds of FY28 bits, average ~4-year tenor, bank-backed guarantees** [1×: Asymmetrical Bets / IR]. Prior vault book was ~$42B / 5 agreements / >1/3 of FY27 bits. Visoso's application: even the lowest floor is an ~80% gross-margin company every year through FY28–30: the explicit bet against the "no NAND vendor has held >70% GM for more than 3 consecutive quarters" base rate. This is the vault's strongest evidence for a #13 reclassification toward semi-cyclical (it manufactures qualification-like stickiness in a commodity business), but the floors have **not faced a test**: historical LTA walk-aways and SK Hynix / peer capacity from 2027 remain the authors' own unretired bear.

Enterprise SSD remains the growth lever and the weakness: SanDisk holds ~4% share vs Samsung ~35%, Solidigm ~30%, Micron ~16%. The **256TB UltraQLC (Stargate controller ASIC, BiCS8 QLC; 128/256TB shipping H1 2026 → 512TB 2027 → 1PB roadmap)** is the catalytic product: 2 hyperscaler qualifications active, 3 more + a top storage OEM in the CY2026 pipeline. Within-western spec deltas are <10%; procurement is decided by qualification track record (SanDisk <3 years post-spin vs 15+ for incumbents), not datasheets.

### HBF & novel flash — the 2027–2030 financial call

**HBF is a margin/multiple/optionality story for 2030+, not a revenue engine by 2030, and the market prices it correctly as a call option (no bank models a discrete HBF revenue line).** Gen1 spec: 16 stacked BiCS dies + logic via CBA, **512GB/stack, 1.6 TB/s (HBM4-stack-equivalent bandwidth), ~$1/GB (≈10× cheaper than HBM), 8–16× HBM capacity.** Sizing from the industry HBF TAM ($1B 2027 → **$12B 2030**, SK Hynix single-source) × SanDisk share:

| Year | Industry HBF TAM | Bear (SNDK ~15%) | Base (SNDK ~27.5%) | Bull (SNDK ~38%) |
|------|------------------|------------------|--------------------|-------------------|
| 2027 | $1B | ~$0.15B | ~$0.25B | ~$0.4B |
| 2028 | ~$2.5–3B | ~$0.4B | ~$0.8B | ~$1.1B |
| 2029 | ~$5–7B | ~$0.9B | ~$1.7B | ~$2.5B |
| **2030** | **$12B** | **~$1.8B (~6% of rev)** | **~$3.3B (~9–10% of rev)** | **~$4.6B (~11–12% of rev)** |

Even the bull case is ~12% of revenue in 2030; the volume inflection (KAIST's "HBF surpasses HBM") is a **2038** call, not a 2030 one. HBF matters more for profit mix than revenue: it sells at ~HBM-stack pricing on NAND-like cost, so its margin contribution exceeds its revenue share, but the current re-rating is NAND-supercycle-driven, not HBF.

**Three findings reframe HBF against the thesis's prior "TAM-creation, first-mover" framing:**

1. **SanDisk co-leads, does not own.** It authored an *open* OCP/JEDEC standard (with SK Hynix) deliberately to set terms before Samsung defines a proprietary alternative. Samsung (independent HBF R&D), YMTC (Xtacking HBF), and even **JV partner Kioxia, which declined HBF for its own XL-Flash/GP-Series 100M-IOPS SSD path**, all crowd the category. Realistic 2030 share ~25–30%. Under [[Lens - Value Layer Monopoly]] this is a **weak layer-monopoly fit**: an open standard is not an owned layer, and the layer below (the GPU platform) can squeeze it.

2. **NVIDIA is the swing factor and the mid-2026 signal is adverse.** NVIDIA has shown **no interest in on-package HBF** and is building the competing path, **ICMS/CMX on the BlueField-4 DPU (networked NVMe SSDs) + GPU-Initiated Direct Storage (GIDS)**, reaching flash around the GPU package, plus a Kioxia Gen7 SSD collaboration. SK Hynix, HBF's own co-developer, is simultaneously building NVIDIA's "AIN-P" 100M-IOPS SSD that could "eliminate the need for HBF entirely." Net: NVIDIA's roadmap **validates NAND-as-AI-memory-tier (bullish for SanDisk eSSD/bits broadly) while routing around the high-margin HBF-on-package product** SanDisk is banking on. The [[Theses/NVDA - Nvidia]] Bluefield-4 vector cited in the Bull Case is double-edged: it is both third-party validation and the disintermediation risk.

3. **Optane-failure risk is real, ~45–55% for "disappoints into a niche."** HBF avoids Optane's fatal single-source and bespoke-fab traps (multi-source standard, reuses NAND/HBM infrastructure → soft-fail, not a $7B write-off). But it repeats the decisive one: it needs a platform owner (NVIDIA) it cannot force, and adds an **endurance–density–cost trilemma**: ~100K-cycle endurance confines HBF to read-mostly weights (not the hot KV cache), and hitting that endurance may require SLC, which halves density and erodes the ~$1/GB advantage that is HBF's entire reason to exist. Catastrophic write-off risk is lower (~15–25%). The binary: does NVIDIA put HBF on-package on a Rubin-successor?

Novel flash beyond HBF nets modestly positive but mostly not to SanDisk: 3D NAND layer-scaling to ~1,000 layers (post-2030) is the core cost engine; **XL-Flash/SCM accrues to Kioxia, not SanDisk**; Samsung's revived **Z-NAND** threatens the SCM tier; PLC (5-bit) and FeNAND are post-2030 non-factors where SanDisk is a follower. SanDisk's differentiated IP is the compute-co-location patent (US 12,430,274 B2: processor bonded onto a CBA NAND tile with HBM on a shared interposer, up to 4TB), "beyond HBF."

**Disconfirming datapoints, dated:** the first two arbiters have reported bull-side: the **Aug 5 Q4 print** ($8.97B, 84.6% GM, Q1 FY27 guided $10.3–10.8B at 83–85%: holding, not reverting) and the **Aug 13 Investor Day** (FY28–30 model ~80% GM / 75% OM / 50% FCF, a company slide, not a print; the BiCS10 cost-curve question stays open until a downcycle exposes per-bit cost). Still live: the **HBF fork resolves only when NVIDIA commits or doesn't** to on-package HBF on a post-Rubin platform; and the **2028–29 supply wave + HBM-to-NAND margin spread** are the leading indicators of cycle exit. Base rate (adversarial, per the READING PROTOCOL): every one of ~8 NAND upcycles since 1995 ended in a 40–60% peak-to-trough margin round-trip, and the 83–85% Q1 FY27 guide bets against that base rate with a contracted book as the justification: a bet worth monitoring, not assuming.

- **Phison 2027 shortage messaging + Chey optionality (Sep 2026):** Semi Doped pairs Phison's "worst-ever 2027 NAND shortage" with Chey Asahi "one option" Kioxia courtship / overseas-plant-this-year; Vik wait-and-see blocks treating Phison as a new bit-gap print; ~$31B combo doesn't resolve timeline ([[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]).


## Key Metrics

**9 December review.** [SNDK price history](https://finance.yahoo.com/quote/SNDK/history/): USD 89.60 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/SNDK/financials/), twelve months to 2026-09-30: operating revenue USD 29bn, operating income USD 21.1bn (72.7% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/SNDK/cash-flow/) was USD 17.4bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Stock Price | $89.05 | 8 Dec 2026, post 8:1 split; $28 at spin-off would be $3.50 on the same basis |
| Market Cap | ~$101.4B basic | $89.60 × 1.1383B split-adjusted basic shares using the 26 Oct 10-Q cover count; not the weighted diluted EPS denominator |
| Q2 FY2026 Revenue | $3.025B | +61% YoY, +31% QoQ; beat by $350M |
| Q3 FY2026 Revenue (guide) | $4.4–4.8B | Acceleration continuing |
| Q2 FY2026 Gross Margin | 51.1% | Guided 65–67% for Q3 |
| Q2 FY2026 EPS | $6.20 | vs. $1.22 prior quarter; 71% surprise |
| FY2027E EPS (earlier consensus) | ~$26.38 split-adjusted | $211 / 8; $89.60 implies ~3.4× that historical estimate, not a verified current consensus |
| NAND Market Share | ~12% | 5th globally; combined JV ~30% |
| Enterprise SSD Share | ~4.1% | Major growth opportunity via Stargate |
| Net Cash | ~$4.4B | Flipped from $500M net debt at spin-off |
| Credit Rating (S&P) | BBB, Stable | Upgraded from BB+ 12 Oct 2026; FY27 base case ~80% EBITDA margin, FCF >$23B (was >$15B); JV partner Kioxia BBB/Positive 13 Oct |
| 2026 Capacity | 100% sold out | Firm POs from top 7 customers; 2027 negotiations underway |
| HBF Timeline | Samples 2027 | Commercial products early 2027 |

## Management and culture

Hypothesis: Weak fit on [[Lens - Management and Culture]]: Gate 1 passes (NAND/HBF/AI-storage is a changeable industry); Gate 2 largely fails after the +5,761% re-rate because cycle and enterprise-NAND optionality already sit in the multiple and the "AI storage pure-play" narrative, with HBF still $0 in the FY30 model. [MC-2] Oct 7 2025 DEF 14A (first standalone; FY26 proxy not filed): CEO/Chair David Goeckeler is the WDC CEO (Mar 2020–Feb 2025) who took the flash spin, not a founder return; 2H FY25 STI formula 139.9% cut to 90% by negative discretion; FY26 STI is profit 50%/FCF 25%/strategy 25% (datacenter share) and LTI is revenue/EPS 50/50, no ROIC; March 2025 launch-grant PSUs hurdle 90-day averages from a $47.07 post-spin base (max $105.91), already spent; combined D&O <1%; Form 4s are 10b5-1 sales, zero clustered buys. [MC-7] July 2026 10-K: ~11,100 employees versus 11,000 in June 2025, three-segment product org. Flash Ventures 49.9% is the execution constraint: Kioxia took XL-Flash, so SNDK cannot force HBF silicon the JV will not vote. §4 calibration is partial: WDC directors Massengill and Alexy were not re-nominated (Nov 2025), Ilkbahar and Shek were promoted to CTO/CLO, Jim Elliott was hired from Samsung DSA as CRO (Jun 2025), NBM rewrote the commercial process; same parent CEO, no headcount purge. [MC-6]/[G-10] entropy base rate is not beaten. Swing variable: the pending FY26 DEF 14A and any open-market insider buys.

## Bull Case
[The Q1 filing](https://www.sec.gov/Archives/edgar/data/2023554/000162828026068601/sndk-20261002.htm) gives 142.289M basic shares on 26 October, equivalent to 1.1383B after the split; $89.60 on 8 December implies ~$102B basic equity on that count. Q2 adjusted EPS guidance of $55–57 pre-split becomes $6.88–7.13, so the price is ~3.2× annualised midpoint EPS, a peak-quarter sensitivity, not an FY27 P/E.

- **HBF creates a new $12B+ market:** Fills the "missing middle" in AI memory hierarchy; SK Hynix partnership + OCP standardization de-risks adoption
- **Structural margin transformation:** 51.1% → 78.4% → 84.6% → 85.1% printed gross margins (Q2 FY27 guided flat at 84.5–85.5%, so expansion has stopped and growth is now bits + Datacenter mix; ~80% modeled FY28–30) are structural (mix shift, CBA, separation from HDD), not cyclical
- **NAND supercycle extension:** HBM capacity diversion, AI demand, sold-out 2026 capacity sustain pricing through 2027
- **Enterprise SSD share inflection:** Stargate program converting hyperscaler quals could step-change Datacenter revenue in 2H 2026
- **Edge AI demand vector:** AI PCs, local inference, context window inflation create net-new NAND demand not in traditional models
- **Jevons Paradox on efficiency gains:** TurboQuant/algorithmic improvements increase total AI adoption → more storage demand
- **Flash Ventures JV:** Cost-plus wafer economics without full fab capex; extended to 2034
- **Forward P/E ~7.8x on FY2027E:** Not expensive if ~$211 consensus EPS holds
- **Bluefield-4 KV-cache-to-NAND independently validates the "NAND as AI memory tier" thesis:** NVIDIA's Bluefield-4 Context Memory Storage Platform (Grace + ConnectX-9) offloads model KV-cache to high-speed NAND, the same "missing middle" HBF targets, reached via NVIDIA's DPU/networking path. A net-new high-performance-NAND demand vector and third-party architectural validation that AI working-memory is migrating into NAND. Per [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]].
- **Margin partly contracted, not just priced (added 2026-11-20):** at the MS APAC Summit (19 Nov) management said data-center NAND revenue rose 1,700% YoY to about half of sales; eight hyperscaler 'new business model' contracts commit volumes and are structured for at least 80% gross margin in every contract year, and are expected to be ~2/3 of FY2028 revenue; ~95% of customers are investment grade and some have placed deposits for 2029–2031 [2 sources: ad-hoc-news, Investing.com] ([[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]]). This turns the margin-reversion question into an enforceability question. The pricing formula, duration, penalties and volumes are undisclosed, and the 2023 'customers honoured agreements' precedent was set at much thinner margins. There is no Conviction Triggers section to test this claim against (see Outstanding Questions).
- **The largest consumer OEM commits rather than capitulates (added 2026-11-21):** Apple raised manufacturing purchase obligations ~$33B in one quarter to $89.7B (26 Sep 2026) to lock in memory supply and guided December-quarter GM to 45–46% (from 47.9%) rather than give up supply; IDC reads this as long-term agreements replacing short contracts [1×: IDC via supplychaindive.com]. NAND is named only in passing and Apple gave no supplier or memory split, so this is directional for SanDisk ([[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]]).
- **First High Bandwidth Flash (HBF) chip tape-out opens accelerator-memory path (added 2027-01-02):** SanDisk completed tape-out on its first HBF chip (512GB, 3TB/s spec co-authored with SK Hynix in Aug 2026; samples targeted 2027, mass production 2028 [1×: NewDaily Global via theinference.org]) alongside FQ1 2027 revenue of $11.03B (+378% YoY [filing]). Revenue growth to date predates HBF samples, but HBF gives SanDisk a direct route from storage into AI inference memory ([[Research/2027-01-02 - 000660 SNDK MU - SanDisk Completes Tape-out on First High Bandwidth Flash Chip - news]]).

## Bear Case
A wafer-market reversal hurts the marginal price before an enterprise SSD customer can requalify or renegotiate its allocation. If the contracts merely delay lower pricing rather than set enforceable floors, a superficially tiny multiple on peak earnings can coexist with a steep fall in through-cycle free cash flow.

- **Stock up ~5,761% from spin-off:** Limited margin for error even -30% below the July ATH ($2,354)
- **HBF execution risk:** Pre-revenue technology; if sampling is delayed or yields are poor, AI premium evaporates
- **Cycle timing:** Memory supercycles have never sustained beyond 2–3 years; 84.6% gross margins are historically unprecedented in NAND
- **Enterprise SSD share is only 4.1%:** Samsung/Solidigm/Micron have entrenched enterprise relationships; qualification takes 12–18 months
- **No HBM diversification:** 100% NAND exposure; cannot participate in the highest-margin memory segment ($98B HBM TAM by 2030)
- **Samsung competitive response:** If Samsung enters HBF with 10x the R&D budget, SanDisk's first-mover advantage narrows rapidly
- **Customer concentration:** 89% of enterprise revenue from top 7 cloud providers; asymmetric negotiating leverage
- **Algorithmic efficiency compounding:** If TurboQuant + Muon + quantization compound → fewer GPUs per DC → fewer SSDs per rack
- **Margin expansion has stopped (added 2026-11-01):** Q2 FY27 guide holds non-GAAP GM flat at 84.5–85.5% after 29.9% → 85.1% in four quarters; from here earnings growth needs bits and Datacenter mix, and second-derivative tells are appearing: NBM prepayment inflow $1.94B → $0.47B QoQ, receivables +40% vs revenue +23% (DSO ~48 → ~54 days [est.]), SBC step-up to $137–185M implied by the GAAP opex guide ([[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]])
- **Consumer/client demand destruction is now printed, not modelled (added 2026-11-01):** SanDisk Consumer −29% QoQ / −39% YoY ($397M, ~3.6% of revenue); Intel plans industry PC units −12% 2026 / −10% 2027 on DRAM/NAND cost; SK hynix's CFO sees 2027 NAND bit demand only high-teens % vs mid-20s % for DRAM. Edge (+7% QoQ, ~53% of revenue) is the segment to watch: flat-to-down Edge while Datacenter grows = the bear's NBM-renegotiation mechanism spreading ([[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]], [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]], [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]])
- **First product repriced in this upcycle (added 2026-11-17):** BofA (13 Nov) forecasts a low-single-digit blended NAND ASP decline in Q1 2027 (IT NAND −5% to −10% q/q, enterprise flat to slightly up) against a sell-side consensus of ~+10%, with NAND spot down ~20%, while DRAM holds +8%/+5% [1×: BofA via Bitbase]. SanDisk's Datacenter mix is partly protected (enterprise flat to up), but the legacy-capacity point (20–30% of wafers stuck on IT NAND) is a structural reason client pricing cannot follow eSSD. Industry #7 fires again (units up, price increments fading, now negative in spot); the stress test's suggested LOW ('NAND contract negative') would be touched if Q1 2027 contracts print down (flag only). ([[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]]).
- **Second independent NAND price-turn call (added 2026-11-19):** TrendForce now has NAND contract prices falling from Q2 2027 as Chinese cloud providers cut enterprise SSD orders, while it sees no conventional DRAM decline in any 2027 quarter [1×: Semi Doped / TrendForce] ([[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]). With BofA's Q1 2027 NAND ASP call ([[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]]) that is two sources about a quarter apart. The NAND leg should no longer be read as the same trade as DRAM/HBM; this cuts against the Bull Case 'through 2027' pricing claim (reconcile, not merged). *Supply-side driver (fuller TrendForce account, 18 Nov Seoul roadshow):* senior analyst Eli Wang ties the Q2 2027 decline to YMTC pouring supply into the market as its Wuhan Fab 3 line completes 'at an unprecedented pace', with 294-layer chips shipping and 300+ layer mass production in preparation. The turn therefore has a supply cause as well as the China eSSD demand cause, and HBM is the only memory leg TrendForce still has accelerating in 2027 [1×: Semiconductor Insider citing ZDNet Korea] ([[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]]).
- **Third NAND price-turn call pulls the inflection into Q1 2027 (added 2026-11-21):** TrendForce cut its Q4'26 NAND contract-growth forecast to +8–13% (from +15–20%) and now sees Q1'27 flat to −5% QoQ with declines widening through 2027, naming Chinese cloud eSSD order cuts as the swing factor [1×: TrendForce via finbold.com], one quarter earlier than the Q2'27 start it flagged on 19 Nov. Consumer spot fell ~20% in a month (512Gb wafer $14.30, −32% QoQ) [1× web: tokenpost.com], so spot-then-contract arrived within days (Industry - Semiconductors #9). SNDK fell 12.5% to $82.50 on its first split-adjusted session. With NBM covering ~half of FY27 bits, the open half reprices into a falling market; the test is whether the ≥80% GM floors protect price, not just volume ([[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]]).

## Catalysts
There is no formal trigger section. Compare actual Q2 with guidance of $12.2–12.6B and split-adjusted EPS, then track like-for-like enterprise SSD prices and contractual floors against wafer contract declines. HBF sampling and management’s forecast do not prove a protected gross margin.

- **Q3 + Q4 FY2026 earnings, cleared:** Q3 (Apr 30) printed $5.95B / 78.4% GM / $23.41 vs $4.4–4.8B guided; Q4 (Aug 5) printed $8.97B / 84.6% / $39.25 and guided Q1 FY2027 to $10.3–10.8B at 83–85% GM; the next make-or-break is the late-October Q1 print delivering that guide; S&P's >$23B FY27 FCF case needs sequential growth beyond the annualised Q1 guide (~$41–43B) toward ~$45.6B (+125%) [est.], so a soft Q1/Q2 guide puts the credit base case at risk too
- **~~HBF sampling milestone (H2 2026)~~ → slipped:** first HBF die taped out; customer samples now **2027** ([[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]). FY30 model still $0 HBF revenue.
- **Stargate hyperscaler qualification conversions:** 3 additional qualifications + top storage OEM expected in calendar 2026
- **NVIDIA Rubin architecture reveal:** If HBF integration is confirmed, validates SanDisk's strategic roadmap
- **Flash Memory Summit 2026:** HBF yield data, competitive landscape updates, BiCS roadmap
- **2027 LTA contract announcements, realized:** NBM contracted book stepped to $93.9B / 10 agreements / ~50% of FY27 bits at the Aug 13 Investor Day; the open question is no longer signing but whether floors hold through a downcycle
- **Q1 FY27 print (29 Oct 2026), cleared on numbers, failed on price:** $11.03B / 85.1% GM / $49.51 non-GAAP EPS vs $10.3–10.8B guided; Datacenter $4.80B (+61% QoQ, ~88% of the QoQ increase [est.]); NBM ~half FY27 bits / ~two-thirds FY28 [1×: simplywall.st — confirm via `$transcript SNDK`]; stock −13.5% first session. The 8-for-1 split took effect in November. Next: Q2 FY27 (late Jan 2027) vs $12.2–12.6B / flat GM, with Edge vs Consumer as the demand-destruction read ([[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]])
- **Kioxia Oct–Dec like-for-like ASP and Jan–Mar 2027 shipment rebound (Feb 2027 print):** the JV partner's flat ¥ guide sold SNDK off on a mix-inclusive deceleration that SanDisk's own Datacenter mix does not share; the like-for-like series is the falsifier for "NAND price level has peaked" ([[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]])
- **Q1 2027 NAND contract prints (Jan–Apr 2027) (added 2026-11-21):** TrendForce's flat-to-−5% Q1'27 call vs sell-side ~+10% decides whether the NBM floors act as price floors; the eSSD-vs-consumer split is the tell (TokenPost still shows eSSD +15–20% in Q4'26, likely pre-revision) ([[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]]).
- **2027 HBF customer sampling & 2028 mass production (added 2027-01-02):** Watch named production-system wins (beyond Google/Tenstorrent validation) and whether HBF commands a durable pricing premium over commodity NAND ([[Research/2027-01-02 - 000660 SNDK MU - SanDisk Completes Tape-out on First High Bandwidth Flash Chip - news]]).

## Risks
1. **HBF commercialization failure:** If sampling is delayed, yields are poor, or NVIDIA doesn't adopt, the AI premium in the stock evaporates
2. **Cycle peak and margin reversion:** If NAND pricing reverts to 2023 levels, margins collapse from the mid-80s to single digits; pure NAND exposure amplifies cyclicality
3. **Valuation compression:** The re-rating has partly happened through earnings: ~23x trailing / ~7.8x FY2027E consensus (struck at $1,641, not restated to the $93.87 basis) was already a memory-cyclical forward multiple; the 50–70% downside now runs through FY27 EPS collapsing in a cycle roll (trough EPS makes today's $93.87 expensive again once EPS is restated on the same basis), not through the P/E alone
4. **Samsung competitive entry into HBF:** CXL Memory, Z-NAND, or direct HBF competitor from the industry's largest player
5. **Kioxia JV tension:** Competitive overlap in enterprise SSDs (Stargate vs. LC9) could create friction in shared fab operations
6. **Customer concentration:** 89% enterprise revenue from 7 customers; loss of a major account is disproportionate
7. **Algorithmic efficiency compounding:** Genuine bear scenario if GPU count per data center drops faster than AI adoption grows
8. **Japanese photo-materials supply chain disruption (new, 2026-04-22):** Iran War Hormuz blockade disrupts Japanese PGME/PGMEA solvent supply → threatens PR/BARC/SOH production at Shin-Etsu/TOK/JSR/Fujifilm consumed by the Flash Ventures JV fabs (Yokkaichi + Kitakami). SNDK is 49.9% JV partner with Kioxia; any JV fab-output slippage directly hits SNDK's cost-plus wafer access. PCN requalification cycle ~1 year for standard nodes, longer for BiCS10 332L. Korean alternatives (Chemtronics, Jaewon Industrial) require qualification. See [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]].
- **JV partner's largest holder is a NAND rival (added 2026-11-21):** after the 4 Dec close SK hynix (owner of Solidigm) indirectly holds ~14.1% of Kioxia, ahead of Toshiba's ~10.46%, with votes through the holding vehicle; voting is capped at 15% until 2028 and SK hynix states no intent to buy, sell or seek a management role [1×: Yonhap via Semi Doped] ([[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]). Near-term effect nil; treat the 2028 cap expiry as a dated watch item for any change in Kioxia's capacity or JV behaviour.
- **DRAM/HBM over NAND inside the memory sleeve (added 2026-11-22):** Samsung's reported booking through 2029 is a DRAM/HBM story; the same article restates TrendForce's Q1 2027 NAND contract decline and explicitly separates NAND from the tightness (third mention in a week: an echo, not independent evidence) [1×: Wccftech] ([[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]]). This bears on the open question whether NBM ≥80% GM contracts hold in a NAND glut. Offset: Phison's procurement-bottleneck read through H2 2027 mildly supports NAND tightness; a 1-for-8 reverse-split claim in the same brief is uncorroborated in the vault, so verify before comparing per-share figures ([[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]).
- **Samsung's Xi'an NAND conversion is bigger than logged (added 2026-11-24):** Samsung will lift ninth-generation NAND at Xi'an X2 to 50,000–60,000 wpm from ~10,000, with tools around February 2027 and conversion done by November 2027 [1×: Seoul Economic Daily via Semi Doped], above the 40k wpm by December 2027 logged from Reuters in October. Negative at the margin for 2028 NAND supply discipline, arriving just as TrendForce put NAND pricing duration in question ([[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]). No Conviction Triggers section exists to test this.
- **Goldman's 2028 commodity DRAM/NAND roll-over vs HPE's shortage-through-2H28 (added 2026-11-25):** Goldman cut Korean memory targets by up to 43% on a 2028 conventional DRAM/NAND price roll-over despite raising HBM to $237B; HPE's CEO sees memory and NAND constraints through at least 2H28 and says customer behaviour has not changed [1×: Goldman via Semi Doped; 1×: HPE via Semi Doped]; the read-across is sharpest for NAND, which has no HBM offset. Debate is now 2028 shortage vs roll-over, not demand ([[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]).
- **TrendForce now has NAND prices falling in 2027, a year ahead of the thesis's 2028 competitor-capacity fork (added 2026-11-26):** TrendForce cut its 2027 NAND revenue forecast after Chinese cloud providers reduced orders and sees NAND prices falling next year as supply grows [1×: Semi Doped citing TrendForce]. Consumer NAND demand is shrinking on top (HP PC units −29%; Xiaomi 2027 phone target −25% with Samsung, Apple, Oppo and Vivo also trimming [1×]). Samsung and SK hynix licensing YMTC's Xtacking wafer bonding suggests YMTC's 12,000+ patents are hard to design around in the CMOS-bonded architecture family that includes Kioxia/SanDisk CBA; no SanDisk licensing was reported [1×: Nikkei via Semi Doped]. This directly challenges the ~80% FY27 margin base case in Key Non-consensus Insights ([[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]).
- **YMTC Fab 3 dates the reversal test (added 2026-12-09):** Counterpoint calls YMTC's Fab 3 and 300-plus-layer ramp NAND pricing's 'first major test', and Omdia has YMTC wafer input at 666k a quarter by Q4 2027 [1×: Omdia via Korea Herald]. That lands inside FY27–28, when NBM renewal pricing on the ~50% of bits outside floors is set. YMTC's enterprise-SSD controller lag (13% of revenue vs 16% of bits) is the near-term buffer ([[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]]).
- **TrendForce pulls mild NAND oversupply forward into 2027 (added 2026-12-24):** TrendForce (secondary report via Tom's Hardware; no absolute prices or percentage forecasts) now sees mild NAND oversupply in 2027, NAND contract prices dropping by 1H 2027, and slowing eSSD demand growth as US BIS remote-access rules squeeze CSP cash flows, alongside spot prints showing 512Gb TLC wafers down >20% and Japanese retail Buffalo SSDs down 60% [1×: TrendForce via Tom's Hardware]. Directly tests NBM floor durability on the ~50% of bits outside floors ([[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]]).

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-10 batch-4 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (mean-reversion vs trend, expectations) · [[Industry - Semiconductors]] (#3, #7, #13, #18, L1) · [[Lens - Value Layer Monopoly]] · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *#13, the classification call of the whole vault, now at maximum tension*: the vault's own 2026-05-24 rebalancing labeled SNDK "Tier 3 true cyclical, CUT, Q3 print as sell window"; the stock then **tripled** post-print to $2,354 before the July -30%. The evidence for reclassification toward semi-cyclical is now real: **"New Business Model": $93.9B minimum at floor prices across 10 agreements / 8 customers, ~50% of FY27 bits and ~2/3 of FY28 bits** (prior book $42B / 5 / >1/3), the single strongest structural datapoint since creation, exactly the L1 contracted-markets pattern. Suggested HIGH ("NBM coverage >50% of FY27 bits at fixed pricing") is now claimed as fact by this source, but SNDK still has **no registered Conviction Triggers section** to fire. The evidence for cyclical is equally real: **calendar-Q3 NAND contract pricing decelerated to +10–15% QoQ from +70–75% in Q2** (client SSD / wafer / spot flat-to-soft); the second derivative rolled hard even as enterprise SSD and DRAM keep climbing. Insight #2 (structural margins) and the mean-reversion base rate got their dated arbiter: the Aug 5 Q4 print sided near-term with structural (84.6% GM printed; Q1 FY27 guided 83–85%); the downcycle floor test remains unrun.
	- *Q3 FY26 blowout*: the thesis's own make-or-break CONFIRMED at a scale beyond its bull case: revenue $5.95B (+251%, ~$1.2B above guide high), GM 78.4% vs 65–67% guided, EPS $23.41 vs $12–14; Q4 guide $7.75–8.25B / GM 79–81% / EPS $30–33; $6B buyback at cycle high (read both ways).
	- *#7 cycle-phase decomposition*: units up + prices up (shortage) transitioning to units up + prices flat (healthy expansion?) in ONE quarter; the DRAM:NAND divergence (AI consumes DRAM/HBM 5–8:1; inference-NAND demand is 2027–28) undercuts the "NAND supercycle through 2027" plank even as the contracted book insulates near-term P&L. Supply discipline eroding at the edges: Samsung P5 NAND expansion, Kioxia +66% capex weighing a third fab: bit impact late-2027/2028.
	- *HBF (Insight #1)*: timeline **slipped** (first die taped out; customer samples now 2027, not H2'26; FY30 model still $0 HBF; META joined consortium) but the moat narrowed on both flanks: **NVIDIA built its own KV-cache-to-flash tier** (Rubin ICMS + GIDS on Vera Rubin H2'26), validating the "missing middle" while routing around HBF-on-package, and Samsung + SK Hynix + YMTC all target HBF-class parts by 2027. HBF is becoming a category SNDK co-leads, not owns; the option is worth less per unit but more likely to pay.
	- *Valuation decomposition (the +3,638% 1Y)*: overwhelmingly earnings revision, not multiple: ~23x FY26 printed non-GAAP EPS (~$70) but **~7.8x FY27E** ($211 consensus); the entire multiple debate is whether FY27 EPS is real, which is the same question as #13 above. July rout: -30% from ATH on the Meta excess-compute signal (Risk #7's first real-world datapoint) + Samsung sell-the-news; at $1,641 the stock still sits ~-30% off the $2,354 ATH.
	- Management & Culture [MC-1] · gates: Gate 1 pass (NAND/HBF/AI-storage feed); Gate 2 largely fails after the +5,761% re-rate: cycle and enterprise-NAND optionality already sit in the multiple and the "AI storage pure-play" narrative; HBF remains $0 in the FY30 model.
	- Management & Culture [MC-2] · incentive duration: Oct 2025 DEF 14A: FY26 STI profit/FCF/datacenter-share, LTI revenue/EPS not ROIC; March 2025 launch-grant PSUs are stock-price hurdles from a $47.07 base already spent; combined D&O <1%; Form 4s are 10b5-1 sales, no clustered buys.
	- Management & Culture [MC-5] · talent gravity: Jun 2025 Jim Elliott hire from Samsung DSA as CRO is one pre-rerate inbound; not yet a pattern.
	- Management & Culture [MC-6] · entropy base rate: spin inherited WDC deadweight; headcount 11,000 (Jun 2025) → 11,100 (Jul 2026), same parent CEO, no dated purge; §4 calibration is only partial (WDC directors off-board, Ilkbahar/Shek promoted, NBM rewrite).
	- Management & Culture [MC-7] · product vs matrix: 11.1k three-segment product/functional org above the matrix scaling heuristic; Flash Ventures 49.9% is the execution ceiling on optionalities (HBF) the JV partner will not vote.
- **Disconfirming check** (evidence-updated): the models genuinely split: L1/contracted-book says regime change, #3/#7 says the sharpest NAND price ramp in history just ended and five suppliers are adding capacity into it. The thesis has **no Conviction Triggers section** to arbitrate (structural gap: write one; suggested LOW: FY27 guide implies GM <65% OR NAND contract prices -10%+ for 2 consecutive quarters; suggested HIGH: NBM coverage >50% of FY27 bits at fixed pricing). Single falsifiers, dated: the ~early-Aug Q4 print has reported bull-side (84.6% GM printed; Q1 FY27 guided 83–85%); next falsifiers: the late-Oct Q1 FY27 print vs its guide, two consecutive quarters of NAND contract-price declines, Kioxia US listing (spring 2027) as the "cheaper NAND play" relative-value drain. Base rate: no NAND vendor has held >70% GM for more than 3 consecutive quarters in the industry's history; the Q1 FY27 guide (83–85%) would be the third, betting against that base rate with contracts as the justification. Management & Culture [MC-6] + [G-10]: a Weak-fit conversion claim on a same-CEO spin must beat the spin-out deadweight and new-venture-destruction base rates: 11k-flat headcount, no open-market insider buys, and a 49.9% JV that declined HBF are the current falsifiers, not yet beaten.
- Industry Semiconductors #8 / VLM §1 interface · beside/above/beyond: hypothesis: HBF is three processes × three seats; only TSV/package stacking changes the interface, and the *increment* of capacity once beachfront fills sits on optically connected flash, not another on-package stack. Sell-memory-because-optics-wins is the wrong reading (per [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]], 2026-08-16).
- Generalist [G-13] / [G-10] · expectations vs base rate [added 2026-11-01]: hypothesis: −13.5% on a beat-and-raise says the price embeds a *peak rate of change*, not a contract break — the mispriced variable is FY28 NBM renewal pricing, not FY27 volume. Base-rate update: Q1 FY27 (85.1%) is the third consecutive >70% GM quarter and the Q2 guide would make a fourth, so the "no NAND vendor >70% GM for >3 quarters" reference class is now being beaten on guidance, with contracts as the stated reason. Suggested (unregistered) triggers touched, not fired: HIGH "NBM >50% of FY27 bits at fixed pricing" — coverage ~50% but floor/market-linked and single-sourced; LOW "FY27 GM <65%" — nowhere near. Still no `## Conviction Triggers` section to arbitrate (per [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]], [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]).
## Related Research

- [[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]]

- [[Research/2026-10-15 - SNDK - Stress Test]] — portfolio monthly stress (2026-10-15)
- [[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]]
- [[Research/2026-10-15 - SNDK 285A - YMTC Q2 2026 Third Global NAND Shipments Counterpoint - news]]

- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]

- [[Research/2026-08-28 - SNDK 285A - HBF Capacity Tier Not HBM Replacement Hot Chips - news]]

- [[Research/2026-01-18 - SNDK - Gemini AI Investment Canvas]]: Comprehensive SanDisk AI storage thesis, HBF technology deep dive, financial analysis
- [[Research/2026-04-15 - SNDK - Investment Evaluation]]: Post-separation assessment, competitive positioning, HBM exclusion analysis
- [[Research/2026-03-31 - SanDisk Valuation Assessment]]: NAND structural shortage thesis, wafer supply-demand model, margin analysis
- [[Research/2026-01-17 - SanDisk HBM and NAND in AI]]: HBF technology analysis, stock attribution, WDC comparison
- [[Research/2026-03-27 - Semis - Gemini TurboQuant Memory Canvas]]: TurboQuant impact on memory demand; Jevons Paradox framework
- [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]]: Full deep-dive: NAND architecturally immune to KV cache compression; reinforces Insight #3 on March 24 selloff as category error; concurrency scaling 16→100 users/H100, context inflation 1M-10M tokens as net-new storage demand
- [[Research/2026-03-28 - AI - Gemini AI Ecosystem Canvas]]: Edge/local AI inference, Muon optimizer, open-source model parity
- [[Research/2025-11-27 - HBM4 Breakthroughs and Yields]]: HBM4 vendor yields; capacity diversion quantification
- [[Research/2025-11-01 - DRAM HBM Competitive Dynamics]]: Samsung/Micron/SK Hynix HBM-vs-NAND capex allocation
- [[Research/2026-01-17 - Semis - Gemini AI Compute HBM Canvas]]: HBM shortage dynamics; inference economics
- [[Theses/285A - Kioxia]]: Flash Ventures JV partner; shared thesis dynamics
- [[Sectors/Semiconductor Capital Equipment]]: Sector-level WFE thesis: TEL cryogenic etch for 400-layer NAND in 2026 volume deployment; etch intensity ~5x increase vs 2D NAND; 3D NAND recovery as equipment demand driver
- [[Sectors/NAND Memory & Storage]]: NAND sector note: competitive dynamics, YMTC disruption analysis, HBF category assessment, product-level differentiation
- [[Sectors/Semiconductor Capital Equipment]]: WFE sector hub: hybrid-bonded flash (HBF) as second hybrid-bonding TAM vector; pilot line accelerated H2 2026; TEL cryogenic etch HVM 2026 for 400L NAND; equipment-adjacent secondary sector reference
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Iran War naphtha disruption threatens Japanese PR/BARC supply to Flash Ventures JV fabs (Yokkaichi/Kitakami); direct impact on SNDK's cost-plus wafer access
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 3 true cyclical; CUT High→2-3% (65-67% GM guide unprecedented in NAND history = cycle peak; keep HBF option only)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: DRAM/HBM supercycle read; adjacent NAND context (memoryflation + supply-discipline parallels), no NAND-specific delta
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: "CPUs are back": Bluefield-4 KV-cache-to-NAND independently validates the HBF "missing middle" NAND-as-AI-memory-tier thesis via NVIDIA's DPU path (added to Bull Case)
- [[Research/2026-07-12 - SNDK - Industry Context (Cost, HBF, Supply-Demand to 2030) Deep Dive]]: Deepen support: production cost/yield vs peers (UBS wafer cost, deck-count, CBA commoditization), HBF financial model to 2030 (~9–10% of rev base case, NVIDIA ICMS route-around), NAND supply/demand to 2030 (Q3 pricing decel to +10–15%, 2028–29 supply wave)
- [[Research/2026-08-12 - 000660 SNDK - SK hynix Solidigm Dalian NAND Expansion - news]]: Solidigm Dalian NAND +50k WSPM; listing optionality
- [[Research/2026-08-12 - 000660 SNDK 285A - Nintendo Memory Cost Inflation - news]]: Nintendo ¥100B memory-cost hit: consumer NAND/DRAM tightness spillover
- [[Research/2026-08-13 - SNDK 285A - Kioxia SanDisk 2Tb QLC BiCS9 - news]]
- [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]]

- [[Research/2026-08-14 - SNDK - Investor Day 2026 FY28-30 Model - news]]
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]: NBM $93.9B / 10 agreements / 80% floor-GM; BiCS 27% vs mid-teens withheld supply; HBF tape-out, samples 2027, $0 in FY30 model
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: Beside/above/beyond: OCP spec + Meta in consortium; increment of HBF capacity accumulates on optics, not a knockout of on-package NAND
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Situational Awareness 55.6% reported in SNDK+MU unhedged after stripping the put sleeve: crowded/forced-liq setup, not a surviving compute-short/memory-long
- [[Research/2026-08-15 - SNDK - Stress Test]]: Insight #1 HBF date 2027; Insight #2 vs 80% NBM; deepen Insights
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: mixed HBF(+HBM) base; Google ~89% of $0.95B case; Rubin not the swing customer
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: 5.5% / +745% still an HBF sampling-stage roadmap, not storage revenue
- [[Research/2026-08-18 - NVDA TSM BESI 000660 - BEP Qualcomm HBC 133TBs - news]]: HBF teaser adjacent; no SNDK trigger registered

- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: HBF 8–16× capacity / 25× worse BW-latency vs HBM-G2; useful off the high-batch Pareto — challenges Investor Day HBM-equivalent wording, not Q4 sample window
- [[Research/2026-08-27 - 285A SNDK - Kioxia Kitakami 1T Yen Fab - news]]: Kitakami third building >¥1T inside already-modelled ¥470B/yr capex (Flash Ventures bit-add)
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]]: MU $22B SCA deposits / NAND ~1/3 of volumes under take-or-pay
- [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: eSSD +~235% in 2026; memory 68% of CSP capex 2027
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: HBF / optical memory pooling live on layer 19, not inside the HBM line
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: XCENA MX1 CXL 'infinite memory' is NAND-bullish; not an HBF bandwidth print
- [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]]: Kwak leaves Solidigm IPO on table; SK Hynix is Kioxia's largest holder after Toshiba sales — JV/competitor layer, not HBF/NBM
- [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]: TrendForce Feb Q1 NAND forecast lift to +55-60% on DC/eSSD — demand-signal, not an LTA
- [[Research/2026-08-30 - 285A SNDK - 31B Japan NAND Kitakami Fab3 FY2029 - news]]: Flash Ventures Y5T/~$31B through 2032; Kitakami Fab3 FY2029 + Y243B METI — 2028-29 supply-wave co-funder

- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Samsung 70% memory LTA colour; S5 is foundry→memory not NAND-tool-to-DRAM


- [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]]: Samsung zNAND-O (TSV V-NAND, 2028 samples) is not HBF; do not merge into Insight #3
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: $31B Kioxia–SanDisk Japan NAND expand gov-contingent; Iwate site prep only

- [[Research/2026-09-05 - 000660 SNDK 285A - TrendForce Enterprise SSD Revenue Doubles 37B 2Q26 - news]]: SanDisk eSSD ~$2.98B (+102.9% QoQ) as high-capacity QLC enters volume ramp — enterprise-QLC path, not HBF/NBM

- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — Phison "worst-ever 2027 NAND shortage" messaging + Chey Asahi Kioxia "one option" / overseas-plant-this-year; Vik wait-and-see; ~$31B combo doesn't resolve timeline

- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: YMTC parent CCSH STAR IPO inquiry ~$4.9B; ~14% NAND bits / enterprise-mix push — cycle-funding competitor vs LTA/eSSD path
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA Hot Chips — HBF economic niche restated as long-context + multi-turn KV; IA cannot size — consistent with optionality posture, not near-term EPS
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: KB Securities — Samsung/SKH finished memory inventory <10 days; HBM4 ~3× wafer vs DDR; 2027 bit gap >10pp
- [[Research/2026-09-08 - 285A SNDK - Apple NAND LTA Kioxia 3-5yr No Cap - news]]: Apple→Kioxia NAND LTA 3–5yr no price cap (unconfirmed); allocation-over-ASP; foldable iPhone supply colour
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce Radar 003 — NAND ASP / Micron FQ4 colour

- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 — NAND ASP/scarcity duration colour

- [[Research/2026-10-02 - 000660 DRAM - HBM ASP Double TrendForce 121pct - news]]: TrendForce HBM ASP double — advanced-wafer competition / assertive memory pricing colour for NAND sleeve
- [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]]
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-01 - Semis - P Equity WF6 Tungsten Lifecycle Chip Gas - deep-dive]]
- [[Research/2026-10-05 - 000660 DRAM - SK Hynix MSFT Google LTA Deposits Presale Mode - news]] — eSSD contract +23–28% QoQ (TrendForce Q4) vs consumer SSD 0–3%; eSSD-led split, nothing SNDK-specific
- [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]] — MU DC SSD ~$10B/q (>2/3 NAND), NAND ASP ~+30%; DC SSD rated medium-high hardness (SSD-for-HDD price-elastic); NAND bits re-accelerate to mid-20s% CY27–28
- [[Research/2026-10-06 - 000660 SNDK 285A - Solidigm Nasdaq Listing Minority Shareholder Block - news]] — Solidigm listing proceeds earmarked for production facilities/R&D (competitor NAND capex); governance delay mildly SNDK-positive; flag only
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]] — CXMT evaluating a Beijing NAND R&D/production line (market sources) — possible second China NAND entrant beside YMTC; contradicts vault "CXMT DRAM-pure"
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]] — Big Three NAND greenfield 2H28+ (Micron Singapore NAND 2H28, SK hynix M17 first cleanroom Dec 2028); Samsung P5 Ph2 likely V10 NAND, no PO yet
- [[Research/2026-10-05 - NVDA SPCX NBIS - SemiAnalysis Anthropic Subscriptions 5x More Value Than OpenAI - deep-dive]] — weak: SemiAnalysis agentic workload mix is 96.6% cache reads, discounted ~90× vs API inside plans — subscription economics hinge on cheap KV-cache serving [inference]
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]] — Damnang expert call (SK hynix engineer, 19 Sep): wafer-to-wafer bonding "relatively less difficult" because NAND industrialised it; SK hynix future forum proposing an HBF tier between DRAM and NAND; Damnang asks whether customers would change OS/system behaviour for a new tier
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]] — Semi Doped 5 Oct: first public close-up of the Kioxia/SanDisk BiCS Gen 10 1Tb TLC die (ServeTheHome); Micron sues YMTC over 3D NAND technology
- [[Research/2026-10-09 - 000660 SNDK - Solidigm Taiwan DC SSD ODM Site Dec Shipments - news]] — Solidigm Taiwan ODM DC SSD site Dec 2026; co-locate with Foxconn/Quanta/Wistron/Wiwynn AI-server flow
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]] — Micron Taoyuan union ~99% strike authorization; Taichung mediation 22 Oct; MU closed +4.06% after Street-high PT; base case Samsung-style ~10.5% chip-OP pool settle
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]] — Damnang Micron Taiwan PI call: labor benchmark / strike-auth context at MU Taiwan — peer continuity watch under NAND/DRAM tightness, not SNDK ops
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]] — Semi Doped 8 Oct: SK Hynix NAND unit said to have selected banks for 2027 US IPO — peer flash capital-markets read

- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]] — PhotonCap: Sandisk–SK HBF co-standardizer; samples slipped to 2027; zero named buyers; Oct 29 earnings = falsifier host
- [[Research/2026-10-12 - 000660 DRAM - SK Hynix Q3 OP Consensus 77T Meritz 80T - news]] — NAND peer read-through: Kioxia Apr–Jun non-GAAP OM 75%; NAND price streak 21 months; 128Gb $17.73 → $30.61; Hynix NAND ASP +12–15% QoQ / NAND OM 69% (Meritz)

- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]] — no direct NAND ops; Broadcom capital-vs-memory framing touches scarcity narrative
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — TrendForce: NAND/eSSD + HDD CSPs securing supply through 2027; DRAM Very Tight context
- [[Research/2026-10-13 - 000660 SNDK - Solidigm 5B Open Bidding Pre-IPO Nasdaq - news]] — peer Solidigm ~$5B open pre-IPO bidding (SKH NAND); flash capital-markets colour
- [[Research/2026-10-13 - 285A SNDK - Kioxia Sold-Out NAND Through 2027 TOPIX Reweight - news]] — peer Kioxia sold-out thru 2027; TOPIX FF step-up; NAND tightness colour
- [[Research/2026-10-14 - SNDK 285A - SP Upgrades SanDisk BBB From BB Plus 23B FCF FY27 - news]] — S&P BB+→BBB/Stable; FY27 ~80% EBITDA, FCF >$23B (from >$15B); FV lease guarantees counted as debt, still net cash; 2028 competitor capacity named risk
- [[Research/2026-10-14 - 285A SNDK - SP Upgrades Kioxia to BBB Positive Outlook AI NAND - news]] — JV partner Kioxia BBB/Positive (13 Oct); both FV partners now IG at S&P
- [[Research/2026-10-16 - 000660 - SEDEX 2026 Samsung SK Hynix HBM4E 16Gbps HBF zHBM Base Die - news]] — SEDEX 2026: SK hynix HBF ~10× HBM capacity, undated; Samsung zNAND-O
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — MS: NAND equities −49% since 30 Jun; Kioxia+SanDisk 2027 capex flat vs YMTC +67%; tactical
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]] — Kioxia two-thirds off peak; YMTC #3 NAND shipments; SK hynix 3D FeNAND A-CiM at OCP
- [[Research/2026-10-18 - 000660 SNDK 285A - Solidigm IPO Leads Goldman MS Lobbying Dilution Debate - news]] — Goldman/Morgan Stanley named Solidigm IPO leads; Bloomberg $10–15B raise / $100–150B value; 1H26 revenue ₩12.25T (eSSD comp)
- [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]] — KeyBanc: NAND ~+20% QoQ Q4 2026; SanDisk LTAs with 8 customers (secondary text); PC/phone memory supply −20–30% 2027
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]] — UBS (Aug model): server + storage SSD bits +62% 2026 / +51% 2027; NAND upcycle to ~Q4 2027 (weak match)
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]] — KB Securities: ~80% of Samsung 2027 memory output booked (100% HBM), HBM ASP +100–150% 2027, HBM4 to 80% of HBM revenue, 2027 OP ₩555T [EconoTimes/Korea Herald]
- [[Research/2026-10-20 - 000660 SNDK 285A - SK Hynix Drops 30pct Solidigm IPO Doubts FSS Dual Listing NPS Trim - news]] — SK Hynix −30% in a month: FSS says Solidigm US listing breaches dual-listing rules, Governance Forum demands halt, NPS trims to 7.32% [Benzinga/Edaily]
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]] — Micron CTO DeBoer: 4F² density edge 'a bit of a myth', 3D DRAM after 1-zeta; 2H27 roadmap 1-delta DRAM, 400+ layer G11 NAND, vertical HBM; supply tight ≥2 years [Stocktwits; vlsi.kr]
- [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]] — Lam Sep-Q: revenue $8.22B (+54% y/y) vs ~$8.13B, non-GAAP GM 52.4%; Dec guide $8.6B ±$0.4B vs ~$9B whisper (−~6% AH); CY26 WFE mid-$150B, prelim 2027 >$200B DRAM-led; China 26%→35% of revenue [Lam press release + MarketBeat/Investing.com]
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]] — Samsung and SK Hynix upgrading China NAND fabs; YMTC overtakes Samsung in China domestic NAND (Digitimes)
- [[Research/2026-10-21 - 000660 SNDK 285A LRCX AMAT KLAC DRAM - Samsung SK Hynix Upgrading China Plants Xian 286L Dalian 240L NAND - news]] — Reuters: Samsung Xi'an 'Monami' ~200L→286L V9 NAND (5k wpm Dec 2026 → 40k wpm Dec 2027), SK hynix Dalian/Solidigm 192L→240L+ (possible 300L+ R&D), 'in close consultation with Washington'; licence status unknown; Omdia China NAND YMTC 38.5% vs Samsung 33.5%, SKH 17% [CNBC/Reuters; Investing.com]
- [[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]] — SK hynix halts Solidigm pre-IPO round and US IPO review (23 Oct) under FSS/dual-listing pressure; SKHY ADR +~4% to $136.58 vs MU/SNDK +1–2% [24/7 Wall St; Korea Times]
- [[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]] — Huang (GTC Berlin): memory glut unlikely through 2029; Goldman raises CXMT target to ¥130 — Q3 rev ¥115–120B at ~46% net margin, +100k wpm within a year, 500–600k wpm by 2028, 2026 GM cut ~2.8pt [BigGo Finance, 1×]
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]] — SpaceX in talks for ~80,000 US cell sites (Crown Castle et al.) toward a fourth national carrier; big three down, towers up; OpenAI round cut $1.4T→$1.25T line [BigGo Finance, 1× wrap]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]] — 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-24 - SPCX LRCX AMAT KLAC SNDK 285A - Citi SpaceX 90-Day Catalyst Watch Mizuho Buy Lam Pullback SLC NAND Terafab WFE - news]] — Citi opens positive 90-day Catalyst Watch on SpaceX (six catalysts incl. $/W 'above consensus', Flight 15, mobile, Grok cadence); Mizuho buy-the-pullback on LRCX (PT $360 from $365): 2027 revenue +37% vs ~30% consensus, ~90% NAND share claim (market undefined, 1×), Tesla Terafab WFE '10s of $B' early 2028 / $100B long-term [Investing.com]
- [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]] — Counterpoint preliminary: Q3 2026 global PC shipments 57M, −21% YoY / −13.8% QoQ; Q4 forecast −27% YoY, 2027 flat; memory prices named as the cause; despec and DDR4 revival [BigGo; Counterpoint; The Verge]
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]] — Google Cloud A5X bare-metal Vera Rubin NVL72 GA 'coming' November 2026: Virgo scale-out fabric, Managed Lustre with GPUDirect Storage, planned tiered KV-cache offload beyond HBM, sovereign EMEA regions, planned ceiling 960k Rubin GPUs, first customer Ineffable Intelligence [Converge Digest; Google Cloud blog]
- [[Research/2026-10-25 - 285A 000660 DRAM SNDK LRCX - YMTC Enters DRAM With 9600 MTs LPDDR and 4F2 VCT Cell Fab 3 Contingent - news]] — YMTC developing its first DRAM: 9,600 MT/s LPDDR on a 4F² vertical-channel-transistor cell; Wuhan Fab 3 the named mass-production home if validated; Counterpoint's ~500k wpm long-term target includes DRAM; 16.5% NAND shipment-share vector [CloudNews/DIGITIMES; Counterpoint]
- [[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]] — Unverified expert-interview quote: Samsung HBM ~$4.50 vs Micron ~$4.00 vs SK hynix $3.60–3.80 (Samsung up to 25% premium on 'supply reliability'); generation, unit and contract basis unstated — low signal [Wccftech, 1×]
- [[Research/2026-10-28 - 000660 285A DRAM SNDK - SK hynix 3Q26 Business Results Record 104.6T Won Revenue 80pct Margin LTAs Over Half of 2027-28 Capacity - earnings]] — SK hynix 3Q26: revenue ₩104.6T, OP ₩83.3T (80% OM) vs ₩77.2–80.1T pre-print; DRAM ASP +high-20% QoQ, NAND ASP +mid-20%; 14 customers on ~5-yr LTAs covering >50% of 2027–28 capacity; 2027 HBM volume/price finalised; ₩10,000/sh Kioxia special inside ₩20,000 Q3 dividend; ₩22.9T investment valuation loss [IR + transcript]
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-29 - 000660 SNDK 285A DRAM LRCX AMAT - Solidigm Plotting 45B US Flash Memory Factory Wants China Equipment Export Go-Ahead - news]] — Solidigm reportedly plotting a $45B first US NAND fab (up to $100B US total), funded via Dalian cash flow and conditional on a US Commerce licence to export upgrade equipment to Dalian (current licence expires 31 Dec 2026) [Bloomberg via Tom's Hardware / SEDaily]
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]] — Microsoft FQ1 FY27: Azure +48% cc, Q2 Azure guide 49–50%; capex incl. finance leases $45.2B vs $50.67B expected (delayed GPU-as-a-service deliveries pushed to H2), ~75% short-lived GPU/CPU; commercial bookings −12% y/y, commercial RPO flat at $677B; FCF −27%; CNBC forward-capex figures internally inconsistent [CNBC + ZeroHedge]
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]] — SK hynix CFO: 2027 NAND bit demand high-teens % vs DRAM mid-20s %; PC/mobile shipments to fall on memory cost — mix-shift warning for consumer/client NAND
- [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]] — Intel Q3: industry PC units −12% 2026 / −10% 2027 on DRAM/NAND price; client revenue −20%+ QoQ — first large-scale client-NAND elasticity datapoint
- [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]] — Kioxia flat ¥ guide (FX ¥161→¥157 + DC shipments slipping into Jan–Mar); mix-ASP decel, like-for-like low-30%; price restraint + undisclosed LTA terms; SNDK sold off in sympathy
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]] — SanDisk Q1 FY27: $11.03B (+23% QoQ), 85.1% GM, Datacenter $4.80B (+61%), Consumer −29%; Q2 guide $12.2–12.6B flat GM; NBM ~half FY27 / ~2/3 FY28 bits [1×]; 8-for-1 split; −13.5%
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-02 - 285A SNDK DRAM 000660 - Kioxia Record Q2 Profit 80p4pct Operating Margin 2027 Allocated Half of 2028 Under LTA - earnings]] — Kioxia Q2 FY26: 80.4% GAAP OM, Oct–Dec ~80% non-GAAP plateau; 2027 allocated, ~50% of 2028 LTA with remainder open; K3 FY2029 phased (Flash Ventures supply response) [The Elec; Tanshin]
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]] — TrendForce Radar 008: GPU Balanced→Tightening (Rubin); DRAM 19 wks but Very Tight in 32/64GB RDIMM; MLCC 38 wks; Samsung 70–80% / SK hynix 50% under LTA, shortage into 2028–30; Alphabet FCF −$9.1B, Meta first burn, MSFT FCF $18.6B
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — SanDisk −~12% in Kioxia sympathy; AI NAND demand hard to size
- [[Research/2026-11-05 - 000660 285A SNDK - Apple Unprecedented Memory Warning Micron SK Hynix Trade - news]] — Apple unprecedented memory warning — consumer NAND ASP spill colour [Investing.com]
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]] — Micron Taoyuan Fab11E construction pause — NAND/enterprise-SSD adjacency via peer capacity slip
- [[Research/2026-11-08 - 000660 SNDK 285A - Solidigm and YMTC IPOs Stall as Enterprise SSD Booms While November NAND Spot Falls - news]] — JKN: NAND market splits — eSSD bits >80% YoY vs weak client/consumer and falling November spot; Solidigm/YMTC IPOs stall [1×: JKN]
- [[Research/2026-11-08 - 000660 SNDK 285A LRCX AMAT KLAC - YMTC Fourth Wuhan Factory Targets 60-70pct Homegrown Tools - news]] — Reuters: YMTC Fab 4 aims >300L NAND at DC/AI storage; Fabs 3–5 ~100k wpm each (>2× capacity); construction 2027, no orders [1×: Reuters]
- [[Research/2026-11-10 - 285A 000660 SNDK DRAM - AI Server Demand Reshapes NAND Market as Samsung SK hynix Kioxia Diverge - news]] — ChosunBiz: NAND cycle split by end market (eSSD 48% of Q2 bits); consumer mix exposed first if Xi'an/Dalian-2 ramp 2H27 [1×: ChosunBiz]
- [[Research/2026-11-11 - SPCX 000660 SNDK LRCX - Terafab Targets 1M Wafers Month 700k Memory DRAM HBM - news]] — El Chapuzas/TrendForce via Nikkei: Terafab targets ~1M wpm by 2032, ~700k for memory; Musk-stated mass production Q3/H2 2028 (conflicts with 2026-10-19 mid-2030 volume-fab read); no partner, node or POs
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]] — Wccftech/AMD slide: MEXT AI page-tiering to NVMe cuts DRAM per server 20–75% at ~80–99% of all-DRAM perf (vendor, illustrative); Phase 1 EPYC + NVMe only, AMD IT 145→2,000 servers
- [[Research/2026-11-11 - 285A SNDK - Kioxia Locked-In Capacity Meets Shrinking TOPIX Tailwind 470B Yen - news]] — Ad-hoc News citing Nikkei: 30 Nov TOPIX-stage passive bid ~¥470B (from ~¥1T expected) on lower price; flat ¥1.995T Oct–Dec OP guide restated; '¥600B capex' unverified (vault ¥470B stands)
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]] — Altman double-counted demand; AI eSSD demand runs through the same lab/neocloud buildouts
- [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]] — YMTC targets a ~33B yuan Shanghai STAR IPO in early 2027 while the memory shortage drags on [1×: Bloomberg via Startup Fortune]
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]] — KCS 1–10 Nov: Korean chip exports $16.6B (+331.2% YoY), 49.7% of exports; no product split [1×]
- [[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]] — BofA: NAND spot −20%, Q1 2027 blended NAND ASP seen lower; DRAM holds firm
- [[Research/2026-11-16 - 000660 DRAM SNDK 285A LRCX AMAT KLAC - Counterpoint Q3 DRAM Revenue Nears 200B Pricing Super-Cycle Not Volume Cycle - news]] — Counterpoint Q3 DRAM ~$200B price-led cycle; read-through only (memory-as-scarce-resource regime, edge-cost pressure; no NAND data)
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov Sector Watch: NAND spot −~20% in two weeks on weak consumer demand and rising YMTC supply (TrendForce); server DRAM 2027 demand raised while mobile/PC trimmed.
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]] — TrendForce: NAND prices may fall from Q2 2027 on YMTC Wuhan Fab 3 ramp (294L shipping, 300L+ prep); HBM ~2× per GB in 2027; 2028 memory oversupply risk
- [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]] — Morgan Stanley (17 Nov): WFE +39%/+38%/+19% → ~$163.6B/$225.5B/$266–269B (2028 raised from $254B), short of the $300B street number because the tool supply chain would need ~2.5x capacity; DRAM is half the gap ($79.5B vs $95B); big-four DRAM adds ~450k/445k wpm in 2027/28; 2027 NAND WFE cut to $22.8B, 2027 NAND demand +23% vs supply +30%; advanced logic ~$92B [BigGo; growth path 2 sources]
- [[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]] — Micron +6.63% on 19 Nov: 75% of 2027 capacity sold and $32B of multiyear agreements (TomorrowX, 18 Nov), but no product mix, price or cancellation terms; Investing.com attributes the move 'primarily' to Anthropic's $83 IPO ($1B Micron placement); Hynix and SanDisk >+5% premarket, so sector beta [2 sources: GuruFocus/Yahoo, Investing.com]
- [[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]] — Sandisk at the MS APAC Summit (19 Nov): data-center NAND +1,700% YoY to ~half of revenue; 8 hyperscaler NBM contracts with volume commitments structured for ≥80% GM each year, ~2/3 of FY28 revenue; deposits for 2029–31; mid-to-high-teens bit growth (not chasing demand); NAND replaces some DRAM uses at 20–40x lower cost; Kioxia JV ~30% more capital-efficient [2 sources: ad-hoc-news, Investing.com]
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]] — Finbold 20 Nov: SNDK −12.5% to $82.50 (first split-adjusted session) on TrendForce cutting Q4'26 NAND contract growth to +8–13% (from +15–20%) and calling Q1'27 flat to −5% with widening 2027 declines; Chinese cloud eSSD cuts outweigh US AI demand; TokenPost: consumer spot −20% in a month, 512Gb wafer $14.30 [2 sources]
- [[Research/2026-11-21 - 000660 285A - SK hynix to Convert Kioxia Bonds to Become Largest Indirect Shareholder - news]] — Korea JoongAng Daily 20 Nov (primary): SK hynix converts ¥129B SPC2 CBs + buys 1,001 SPC2 shares from Bain for ¥100M → 14.1% indirect Kioxia stake, largest holder ahead of Toshiba 10.46%; no plans to buy more or sell; no expanded management role
- [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]] — Apple FQ4 2026: manufacturing purchase obligations +~$33B to $89.7B to secure memory; Dec-quarter GM guide 45–46% mainly on memory; IDC sees LTAs replacing short contracts; Mac/iPad memory-constrained [2 sources]
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]] — Samsung DRAM/HBM booked through 2029 vs TrendForce Q1'27 NAND contract decline restated; DRAM/HBM-over-NAND read
- [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]] — 456X: Phison sees NAND procurement bottleneck through H2 2027; uncorroborated reverse-split claim
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]] — Semi Doped 23 Nov: Samsung Xi'an X2 9th-gen NAND to 50–60k wpm by Nov 2027 (vs 40k logged); memory LTAs hold
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov: Goldman 2028 commodity DRAM/NAND roll-over vs HPE shortage through 2H28
- [[Research/2026-11-25 - 000660 DRAM SNDK 285A NBIS MU - AI Server Buyers Face Surprise Price Hikes After Signing Contracts - news]] — FT via JoongAng: OEMs re-price signed AI-server orders up to 45% at delivery; XTX paid $5M for price certainty and still got a $62–70M ask; HPE sees memory and storage tight into 2027
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]] — Semi Doped 25 Nov: Dell AI backlog $132.3B, 2027 tighter than 2026, orders vetted for capital/power; TrendForce cuts 2027 DRAM/NAND revenue (NAND prices fall 2027, DRAM flattens 2H27); HP units −29%, Xiaomi 2027 −25%; AOI second hyperscaler ~$2.2B floor incl. CPO lasers 2028–29; Samsung/SK hynix license YMTC Xtacking
- [[Research/2026-11-26 - SNDK 285A DRAM - Sandisk Investor Update NAND Has No Downside Risk Three AI Storage Opportunities Show Healthy Growth China Can Absorb Supply - news]] — investor call via Citi 23 Nov: 'NAND has no downside risk', 1.2 ZB demand, SLC removes ~4% effective supply, China absorbs its own supply (contested), HBF samples early 2027 [1×]
- [[Research/2026-11-26 - 000660 285A SNDK - SK Hynix Push to Expand Production Cooperation With Kioxia Hits Roadblock SanDisk 2034 Contract - news]] — Flash Ventures lock-in to 2034 ($1.165B payment); SanDisk veto over third-party production = gatekeeper vs SK hynix and Kioxia; HBF aligned with SK hynix
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: Kioxia XL-FLASH GP2 + Nvidia SCADA SSD-as-GPU-memory demo (competing route to HBF); USTR: Samsung + SK hynix 51% of NAND
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]] — Nikkei: Samsung and SK hynix cross-license parts of YMTC Xtacking wafer-bonding patents for 3D NAND; YMTC ~14% share; SNDK +11.07%, Hynix +5.41% on the day [1×: Nikkei via Investing.com]
- [[Research/2026-11-26 - 000660 SNDK 285A DRAM - Samsungs Memory Chip Production Capacity Through 2029 Is Already Booked - news]] — SamMobile/Economy Tribune: Samsung 2027–29 memory capacity "mostly" booked, customers asking to 2031, signed LTAs carry price floors, ceilings under discussion (one unnamed source; LTA counts from 29 Oct call) [1×]
- [[Research/2026-11-27 - 285A SNDK - Kioxias 3rd-gen XL-Flash Hits Optane-class 3us Read Latency with 70pct Higher Density - news]] — Tom's Hardware: Kioxia XL-Flash Gen 3 — 3 µs SLC read, ~70% higher density, samples end-Q1 2027; GP2 'Super High IOPS' SSD >18M IOPS, up to 50 DWPD, eval samples end-2027 [1×]
- [[Research/2026-11-29 - LRCX AMAT KLAC - Senate MATCH Act Would Coordinate Tool Curbs With Allies Morgan Stanley NDAA Path - news]] — Silicon Report/EE Times + Morgan Stanley via Longbridge: Senate MATCH Act (S.4281) — allied tool-curb coordination, 150-day review, FDPR fallback, servicing restrictions; could ride the FY27 NDAA in December; MS sees no US semicap winner, Lam China ~+19% to ~$6B in 2026 [1×: MS]
- [[Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news]] — USTR Section 301 Korea report (25 Nov): chips exempt (Section 232) but names the levers — 35% US tax-credit cuts, DRAM at Intel's stalled Ohio site, Dalian tool limits; 15–25% Korea tariff range; unnamed 'expert' SK hynix 2028 revenue −45% `[1×: USTR via Seoul Economic Daily]`
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]] — TIKR on Goldman: 2028 conventional DRAM −19% (was −5%), NAND −21% (was −14%); memory ~40% of $1.2–1.3T 2028 hyperscaler capex; SK hynix and Sandisk hit hardest `[1×: Goldman via TIKR]`
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]] — Semi Doped 1 Dec: Huang sworn testimony + Senate hearing + floated government stake; Nvidia–Cerebras decode partnership on Dynamo; 200k+ GPU Israel programme incl. Nebius; WSTS growth mostly memory price; SK hynix Ohio report denied
- [[Research/2026-12-02 - NBIS CRWV NVDA 000660 SNDK - Semi Doped Beyond GPU Rental Crusoe Managed Inference MemoryAlloy - video-transcript]] — Semi Doped 2 Dec (Crusoe-sponsored): Crusoe pitches per-token managed inference, fine-tune/RL and MemoryAlloy KV-cache fabric on a vertically integrated build — same full-stack playbook as Nebius; self-described, no third-party numbers
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]] — Semi Doped 3 Dec: GC Teter testimony — no real owner of export compliance, undisclosed Mellanox China commitment; >10M RTX PRO 5500 orders; TPU7x 2.3x per-token cost gap, Meta ~375 MW TPU lease; IDC device cuts; Terafab first EUV slips to early 2027
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-04 - NVDA 000660 SNDK LRCX AMAT KLAC NBIS - SemiAnalysis No Red Flags Jensen Is Back But Things Have Changed - deep-dive]] — SemiAnalysis 4 Dec: $12.58B AI-cloud business delayed/cancelled under remote-access rule; MATCH bans all DUV + TSV dep/etch for listed fabs; SK hynix Wuxi (~30% DRAM wafers) capped at 1a, Solidigm IPO delayed, V10 NAND needs MOFCOM licence; installed compute appreciates
- [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]] — Tom's Hardware 8 Dec: China draft export rule on bonded 3D NAND design IP; SanDisk not named as a YMTC licensee
- [[Research/2026-12-08 - 285A 000660 - Kioxia Shares Surge on Buyback US Listing Plans - news]] — Investing.com 8 Dec: Kioxia buyback + US ADS listing plan; a second US-listed NAND name next to SanDisk
- [[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]] — Korea Herald 8 Dec: Omdia — YMTC wafer input 345k → 666k/quarter by Q4 2027 vs SK hynix+Solidigm flat ~450k; Solidigm drops two Marcy NY fabs (~$45B); M17 output H1 2029; Counterpoint 'first major test' for NAND prices
- [[Research/2026-12-10 - 000660 - Bank of Korea Says Samsung and SK Hynix on Track for Record 363 Trillion Won Unspent Cash - news]] — The Inference 10 Dec: BOK projects a record ₩363T of 2026 unspent cash at Samsung + SK hynix (~8× 2025) and calls low payouts structural; Hynix payout 0.4% → 8.4%, ₩14T Q3 payout; buyback ~700k shares/day; Nov NAND contract ~−8%; 2027 capex est. ~₩62.4T (plan due late January)
- [[Research/2026-12-14 - 000660 SNDK 285A MU - JPMorgan Memory Prices to Peak in First Half of 2027 NAND to Plunge 23pct in 2028 - news]] — BigGo Finance/JPMorgan 12 Dec report: memory prices peak in 1H27; 2028 conventional DRAM −10%, NAND −23%, HBM ASP +15%; LTAs covering >50% of DRAM bits and >40% of NAND bits act as a floor — far shallower than the ≥50% 2028 bust implied by <3x 2027E P/Es.
- [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]] — Tom's Hardware 23 Dec (secondary report of TrendForce): mild 2027 NAND oversupply, 1H27 NAND contract drop, slowing eSSD demand growth, 512Gb TLC wafers >−20% spot, Buffalo retail SSDs −60%
- [[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]] — BigGo 23 Dec, cross-checked to TrendForce: DDR5 2Gx8 spot −16% from early December to 22 Dec, 16Gb −4.44% w/w to $50.17; 512Gb TLC −1.48% w/w to $9.236; spot only, thin volume
- [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]] — High memory costs push inference cache toward NAND.
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]] — Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens.
- [[Research/2027-01-02 - 000660 SNDK MU - SanDisk Completes Tape-out on First High Bandwidth Flash Chip - news]] — SanDisk tapes out first 512GB/3TB/s HBF chip (samples 2027, mass prod 2028); FQ1 2027 revenue $11.03B (+378% YoY).
- [[Research/2027-01-02 - 000660 - Samsung and SK Hynix China Fab License Expiry Leaves 2027 Approval Pending - news]] — Korean China fab licence expiry could tighten Samsung/SK Hynix NAND bit growth at the margin.

## Log
### 2026-12-25
- [[Research/2026-12-25 - 000660 MU SNDK - DDR5 Spot Down 16 Percent in December as NAND Nears a Floor - news]]: 512Gb TLC wafer decline slows to −1.48% w/w at $9.236; sellers firmer but bids still below and volume thin — conviction unchanged (medium).

### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. Stock Price $82.25→$86.34 (+5.0%); Market Cap ~$93.6B basic→~$98.3B basic (+5.0%). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Stock Price $90.69→$82.25 (-9.3%); Market Cap ~$103.2B basic→~$93.6B basic (-9.3%). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Stock Price $89.60→$90.69 (+1.2%); Market Cap ~$102.0B basic→~$103.2B basic (+1.2%). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 2 material. Largest Δ: Stock Price $797.24→$72.12 (Δ-27.6). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Stock Price $859.99→$797.24 (Δ-7.3). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$163B→~$122B (Δ-24.9). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Stock Price $1,358.16→$1,126.52 (Δ-17.1). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261105-012801)]]
- [[Research/2026-11-05 - 000660 285A SNDK - Apple Unprecedented Memory Warning Micron SK Hynix Trade - news]]: Apple memory-price warning + Mac/iPad constraints — consumer NAND ASP spill from AI HBM prioritization supports the scarcity sleeve — conviction unchanged (medium).

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Stock Price $1,364.90→$1,358.16 (Δ-0.5). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$213B→~$197B (Δ-7.4). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261022-012552)]]

### 2026-10-15
- [[2026-10-15]] | Stress test: confirmed sev 3 — no Conviction Triggers while YMTC #3 bits + S&P BBB landed; HBF samples still 2027. [[Research/2026-10-15 - SNDK - Stress Test]] / [[Research/2026-10-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$252B→~$213B (Δ-15.5). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261015-012702)]]
- [[Research/2026-10-15 - SNDK 285A - YMTC Q2 2026 Third Global NAND Shipments Counterpoint - news]]: YMTC Q2’26 #3 NAND shipments (14%; revenue still #5 / consumer mix) — LTA/oligopoly seat pressure-test on volume, not yet ASP — conviction unchanged (medium).
- [[Research/2026-10-15 - 000660 SNDK DRAM - CXMT 4F2 Server DDR5 End-2026 Stock Rout - news]]: CXMT 4F² DRAM rout spilled to NAND names including SNDK — perception adjacency only — conviction unchanged (medium).

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Stock Price $1,737.03→$1,700.01 (Δ-2.1). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261008-014025)]]

### 2026-09-30
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Stock Price $1,536.87→$1,737.03 (Δ13.0). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20260930-003641)]]

### 2026-09-02
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20260902-215455)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20260902-214957)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20260902-213919)]]
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Stock Price $1,641.11→$1,536.87. Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20260902-213228)]]
### 2026-04-16 (NAND sector research sync)
- [NAND sector creation + web research]: Three conviction-relevant findings: (1) SanDisk HBF pilot line accelerated 6 months to H2 2026 (TrendForce Apr 13) — Japan production site, materials/components/equipment ecosystem engagement underway — strengthened, timeline de-risks execution concern. (2) Samsung now developing own HBF — validates category as real market rather than science project, reduces "next Optane" probability; however introduces competitive threat from player with 10x R&D budget — net neutral for conviction, positive for category validation. (3) YMTC at 13% shipment share targeting 15% by end-2026, but Entity List + enterprise qual barriers keep western enterprise/AI market protected — YMTC impact is consumer ASP pressure, which is actually bullish for SanDisk's enterprise mix shift. Additional: NAND Q2 2026 contract prices +70-75% QoQ (TrendForce); "Father of HBM" (KAIST Prof. Joungho Kim) predicts HBF could surpass HBM by 2038; SK Hynix H3 architecture simulation shows 2.69x perf/watt improvement with HBF+HBM hybrid — conviction unchanged (medium), HBF optionality strengthening.

### 2026-04-16 (sector key questions deep dive)
- [[Research/2026-04-16 - NAND Sector Key Questions Deep Dive - deep-dive]]: HBF de-risking accelerates — 5 signals (OCP standard, Samsung patents, pilot acceleration, H3 32→2 GPU benchmark, Kioxia GP Series). NVIDIA Rubin does NOT natively support HBF; first GPU integration late 2027/early 2028. Write endurance ~100K cycles limits Gen1 to read-intensive workloads. YMTC enterprise gap now 16x (15.36TB PCIe 4.0 vs 245TB PCIe 5.0) — enterprise barrier widening, not narrowing. Conviction unchanged (medium); HBF optionality strengthening incrementally, but GPU integration timeline remains the binding constraint.

### 2026-04-15 (SEMICAP cross-thesis sync)
- [SEMICAP thesis]: TEL cryogenic etch enters volume for 400-layer NAND in 2026; etch intensity ~5x vs 2D NAND. WFE $135B CY2026 (+17%) — reinforces bull case: equipment layer investing in NAND production infrastructure.

### 2026-04-15
- [Thesis created]: Split from KIOXIA-SNDK archive. Consolidated ChatGPT/Gemini/Claude/web research. Stock $944 vs $65-70 at original thesis. Q2 FY2026 $3.025B rev, 51.1% GM, $6.20 EPS. HBF OCP standardization kicked off. Conviction medium — HBF + NAND tailwinds offset by extreme valuation and cycle risk.

### 2026-04-15 (BESI cross-thesis sync)
- [BESI hybrid bonding research]: Samsung licensing W2W from Changjiang for V10 NAND (420-430 layers) could pressure Kioxia JV manufacturing differentiation. NAND packaging at 26% CAGR — conviction unchanged, indirect impact.

### 2026-04-22
- Sector re-scoped: Semiconductors & Photonics → NAND Memory & Storage (vault-wide subsector taxonomy reorganization).

### 2026-04-22 (Semicap sector rebuild sync)
- Wikilink cleanup: Replaced stale `[[Sectors/Semiconductors]]` parent reference with `[[Sectors/Semiconductor Capital Equipment]]` in Related Research; SNDK remains listed in Semicap sector's Equipment-Adjacent scope (HBF as second hybrid-bonding TAM vector beyond HBM; pilot line accelerated H2 2026). Thesis body unchanged; conviction unchanged.

### 2026-04-23
- Wikilink cleanup: Related Research: `[[Sectors/NAND Flash & Storage]]` → `[[Sectors/NAND Memory & Storage]]` (sector file renamed; rename-only fix). Conviction unchanged.

### 2026-04-23 (/sync — orphan linking)
- [[Research/2026-03-27 - TurboQuant Impact on Memory Demand]]: Validates Insight #3 — SNDK -5.7 to -10% March 24 selloff was category error since TurboQuant compresses DRAM KV cache only; zero effect on training data, checkpoint storage, model-weight storage, or enterprise SSD throughput. Conviction unchanged (medium).

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Added Risk #8 — JV-partner-fab Japanese PR/BARC supply chain exposure via Flash Ventures (Yokkaichi + Kitakami). Directly hits cost-plus wafer access if disruption materializes. Conviction unchanged — 12-18mo manageable vulnerability per 2019 HF-dispute precedent, but previously-unmodeled risk on the bull case.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: 1T-parameter dense models + 3:1:1 research-allocation framework = NAND demand floor (training data, checkpoint storage, enterprise SSD) extends through agent-era buildout — strengthens Insight #3 (TurboQuant doesn't displace NAND demand). Conviction unchanged.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-05-24 (/sync all)
- [[Research/2026-05-23 - Iran-US Peace Deal Polymarket Signal Deterioration - web-clip]]: Marginal indirect-negative — extended Scenario A sustains Japanese photo-materials supply tail through Flash Ventures JV fabs (Yokkaichi + Kitakami); reinforces 2026-04-24 Risk #8 cost-plus wafer-access exposure. 12-18mo manageable per 2019 HF-dispute precedent. Conviction unchanged (high).

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags CUT to 2-3% (single largest mispricing per #13/#18 — true cyclical at peak margins, +3,866% 1Y; Q3 FY26 print as sell window) — sizing call; conviction unchanged (high), HBF option retained.

### 2026-06-01 (/sync)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: DRAM/HBM supercycle read — adjacent NAND context (memoryflation + supply-discipline parallels); no NAND-specific delta, conviction unchanged (high).

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: NVIDIA Bluefield-4 KV-cache-to-NAND ("third network") added as Bull vector — independent validation of the HBF "missing middle" thesis via NVIDIA's DPU/networking path; net-new high-performance-NAND demand. Conviction unchanged (high). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-sync 2026-06-02-121812)]]

### 2026-07-10
- Mental models pass: batch-4 evidence sweep populated ## Mental Models — #13 at maximum tension: $42B NBM contracted backlog (structural) vs calendar-Q3 NAND pricing rollover flat-to--5% (cyclical); Q3 blowout beat its own bull case ($5.95B/78.4% GM); HBF moat narrowed both flanks (NVIDIA GIDS route-around, Samsung/SKH/YMTC entering); no Conviction Triggers section — write one — conviction unchanged (high); ~early-Aug Q4 print + FY27 guide = the arbiter.

### 2026-07-11
- Status change: conviction high → medium — vault-wide multi-agent valuation scoreboard: no NAND vendor has held >70% GM beyond 3 quarters historically, and Q3'26 contract prices already rolled flat-to--5% while Kioxia-SanDisk capex +41% and Samsung P5 restarts — the classic peak-cyclical setup at ~10x FY27E. Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-status 2026-07-11-063211)]]

### 2026-07-12
- Deepened Industry Context: added production cost/yield-vs-peers, HBF-to-2030 financials, and NAND supply/demand-to-2030 (web-refreshed to mid-2026). Key deltas — 78.4% GM is price not cost (structural floor ~25–40%); HBF base case ~9–10% of 2030 rev, co-led not owned, NVIDIA ICMS/GIDS routes around on-package (Optane-niche risk ~45–55%); Q3 pricing decelerated to +10–15% QoQ (corrects prior flat-to−5%); Micron 2-deck G9 now cost-competitive (prior "laggard" tag revised), UBS wafer cost ~$2k Kioxia vs ~$4–6k peers; CBA edge commoditizes 2027–28. Conviction unchanged (medium) — evidence arms both #13 cyclical/structural sides; arbiter = ~Aug-5 Q4 print + first FY27 guide + Investor Day cost-curve read. Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-deepen 2026-07-12-112007)]]. See [[Research/2026-07-12 - SNDK - Industry Context (Cost, HBF, Supply-Demand to 2030) Deep Dive]].

### 2026-07-12
- Numbers refresh: 2 metrics updated, 2 material. Stock price stale $944.51→$1,915.92 (+103%), market cap ~$200B→~$284B — Key Metrics table had not caught up to the +3,638% 1Y run already noted in the Log/Mental Models sections. Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20260712-173752)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass, fmp_symbol SNDK verified): 0 rows edited — Stock Price ($1,915.92) and Market Cap (~$284B) re-render identical to current cell text; no material change since last-hour refresh. Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20260712-184025)]]

### 2026-08-12
- [[Research/2026-08-12 - 000660 SNDK - SK hynix Solidigm Dalian NAND Expansion - news]]: SKH/Solidigm NAND capacity adds competitive supply into 1H27 — conviction unchanged (medium); watch HBF vs commodity NAND mix.

### 2026-08-13
- [[Research/2026-08-13 - SNDK 285A - Kioxia SanDisk 2Tb QLC BiCS9 - news]]: 9th-gen 2Tb QLC CBA, 6-plane, 4.8 Gb/s (+33%) — capital-efficient NAND scaling; HBF not in this PR — conviction unchanged (medium).
- [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]]: walled Chinese memory market is a parallel NAND/DRAM bucket, not a 2026 Western glut — conviction unchanged (medium).

### 2026-08-14
- [[Research/2026-08-14 - SNDK - Investor Day 2026 FY28-30 Model - news]]: Investor Day FY28–30 model ~80% GM / ~75% OM / ~50% FCF; 8 NBM customers ~2/3 FY28 bits — company slide, not a print — conviction unchanged (medium).
- [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]: First HBF die taped out; 512GB/stack 1.6 TB/s; 2027 samples — TAM-creation milestone — conviction unchanged (medium).
- [[Research/2026-08-14 - 000660 SNDK 285A - YMTC NAND Third Place - news]]: YMTC #3 NAND units 14% Q2, still behind on revenue (consumer mix) — NBM/enterprise is the hedge — conviction unchanged (medium).
### 2026-08-15
- [[Research/2026-08-14 - SNDK - Asymmetrical Bets Investor Day Recap - deep-dive]]: NBM stepped to $93.9B / 10 agreements / ~50% FY27 bits; Visoso 80% GM even at the floor; HBF samples slipped to 2027 (FY30 HBF still $0) — strengthens Insight #2 / #13 tension, does not retire Bear cycle-timing or LTA-walk-away — conviction unchanged (medium).
- Metrics synced: 36 figures updated across 11 sections (FMP quote/estimates + company IR/press). Q4 FY26 print + Q1 FY27 guide reconciled throughout — margin arbiter reported bull-side (84.6% printed, 83–85% guided); stock $1,915.92→$1,641.11, FY27E EPS $90→$211 (~7.8x forward). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: OCP HBF spec + Meta membership; placement framework (beside beachfront / above heat / beyond energy-per-bit) — increment of capacity growth is optical, not a memory-vs-optics binary — conviction unchanged (medium).
- [[Research/2026-08-17 - SNDK MU SPCX - PhotonCap Aschenbrenner Baker 13F - deep-dive]]: Aschenbrenner 13F ~$5.7B SNDK / 55.6% with MU, puts gone — crowded-tape risk, not a new product print — conviction unchanged (medium).
- [[Research/2026-08-15 - SNDK - Stress Test]]: Insight #1 HBF samples 2027 not H2'26; Insight #2 vs 80% NBM; deepen Insights — conviction unchanged (medium).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit (Gate 2 largely fails post-rerate; §4 calibration only partial); same-CEO spin, no insider buys. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]]: HBF-only low-applicability (KV write burden); Google/Meta attach + yield are the strike, not Rubin confirmation — conviction unchanged (medium).
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: sized 5.5% as HBF sampling-stage, not a FY26 print — conviction unchanged (medium).
- ⚡ Trigger hit: none registered (SNDK has no Conviction Triggers). Flag-only.

### 2026-08-27
- [[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]]: HBF is capacity at a 25× α haircut, not HBM bandwidth; mix-HBF / Google-not-NVIDIA sleeve already in the file — no triggers registered — conviction unchanged (medium).
- [[Research/2026-08-27 - 285A SNDK - Kioxia Kitakami 1T Yen Fab - news]]: Kitakami third building is a use of the ¥470B/yr envelope, not extra — JV bit-add, not a controller print — no SNDK triggers — conviction unchanged (medium).
- [[Research/2026-08-27 - 000660 SNDK 285A - Micron 22B Prepay Memory Crunch 2028 - news]] / [[Research/2026-08-27 - 000660 SNDK 285A - Memory 68pct Cloud Capex 2027 - news]]: industry take-or-pay + eSSD +235% supports the structural-GM debate as industry-wide — conviction unchanged (medium).

### 2026-08-28
- [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]: TrendForce 68% memory CSP HW capex + Bloomberg NVIDIA >15% early-2027 server hike (memory-driven) — ASP pass-through — conviction unchanged
- [[Research/2026-08-28 - SNDK 285A - HBF Capacity Tier Not HBM Replacement Hot Chips - news]]: OXMIQ Hot Chips: HBF capacity tier not HBM replacement (HBM rack / HBF box); MoE/cold fit; software gate — conviction unchanged

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: HBF stays on layer 19 (storage / memory disaggregation), not the HBM line; no SNDK triggers to test — conviction unchanged (medium).
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: MX1 (SSD-as-memory / DRAM-as-cache; 'infinite memory') is generally NAND-bullish; not an HBF bandwidth print — conviction unchanged (medium).

### 2026-08-30
- [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]]: Kwak leaves Solidigm IPO on table and SK Hynix as Kioxia's largest holder after Toshiba sales — JV/competitor layer, not HBF/NBM — no SNDK triggers — conviction unchanged (medium).
- [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]: TrendForce Feb Q1 NAND forecast lift to +55-60% on DC/eSSD — demand-signal for Insight #2 mix-plus-pricing, not an LTA/NBM print — conviction unchanged (medium).
- [[Research/2026-08-30 - 285A SNDK - 31B Japan NAND Kitakami Fab3 FY2029 - news]]: Flash Ventures ¥5T/~$31B through 2032; Kitakami Fab3 FY2029 first wafers + ¥243B METI — 2028-29 supply-wave co-funder, not 2027-28 book — conviction unchanged (medium).

### 2026-09-01
- [[Research/2026-09-01 - 000660 SNDK NVDA - Samsung 70pct Memory Capacity LTA Through 2031 - news]]: Samsung 70%/2031 is HBM/DRAM LTA colour for Insight #2 (NAND analogue, not a SanDisk book print). S5 Pyeongtaek foundry→memory is a different supply vector than NAND-tool-to-DRAM in §Industry Context — incremental DRAM/HBM wafers need not come out of NAND. Japan JV partner unnamed (not Flash Ventures/Kitakami). No SNDK triggers — conviction unchanged (medium).

### 2026-09-04
- [[Research/2026-09-01 - 000660 SNDK 285A - Semi Doped Daily Update September 1 - news]]: Kioxia–SanDisk $31B Japan NAND expand contingent on gov support; Iwate site prep only — not near-term wafer start / supercycle softener — conviction unchanged (medium).

### 2026-09-05
- [[Research/2026-09-05 - 000660 SNDK 285A - TrendForce Enterprise SSD Revenue Doubles 37B 2Q26 - news]]: SanDisk eSSD ~$2.98B (+102.9% QoQ) on high-capacity QLC volume ramp inside top-5 $37.59B print — enterprise SSD revenue confirmation, not HBF attach; no SNDK triggers — conviction unchanged (medium).

### 2026-09-06
- [[Research/2026-09-03 - NVDA AVGO 000660 SNDK - Semi Doped Daily Update September 3 - news]]: Semi Doped — Phison 2027 NAND-shortage messaging (Vik: said before / wait-and-see) + Chey Asahi "one option" Kioxia courtship; continuous with Japan JV feasibility, not wafer-start — conviction unchanged (medium).

### 2026-09-07
- [[Research/2026-09-07 - SNDK 285A 000660 - YMTC Parent STAR IPO Inquiry 4.9B - news]]: TechTimes — CCSH STAR inquiry ~$4.9B (list ~2027); Xtacking 4.0 / 267L; Q1'26 GM 76.8%; enterprise security+1260H friction delays CSP qualify — LTA floors remain hedge; no SNDK triggers — conviction unchanged (medium).

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: HBF niche (long-context multi-turn KV) hard to size — optionality intact, no registered trigger fire — conviction unchanged (medium).
- [[Research/2026-09-08 - 000660 - Memory Inventories Below 10 Days HBM4 Squeeze - news]]: Memory inventories <10 days + 2027 bit-gap >10pp across DRAM/NAND — cycle-tightness confirms eSSD/QLC pricing power — conviction unchanged (medium).
- [[Research/2026-09-08 - 285A SNDK - Apple NAND LTA Kioxia 3-5yr No Cap - news]]: Apple→Kioxia NAND LTA 3–5yr no-cap (unconfirmed) — peer OEM allocation race; SNDK not named awardee — conviction unchanged (medium).

### 2026-09-09
- [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]: CXMT 10% DRAM + Big-3 <90% — China commodity-memory share displacement / pricing intensity colour for NAND sleeve; not a direct HBM contest — conviction unchanged

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — prior-q NAND ASP mid-80% + Micron FQ4 as NAND-cycle ASP confirmation colour — not LTA/shipment print — conviction unchanged (medium).

### 2026-10-01
- [[Research/2026-10-01 - MU SNDK 000660 285A - Micron Q4 FY26 Earnings Memory Shortage - earnings]]: Micron Q4 FY26 — NAND scarcity + ASP transmission via industry printer; CapEx/LTA duration colour for SanDisk cycle — conviction unchanged (medium).

### 2026-10-02
- [[Research/2026-10-02 - 000660 DRAM - HBM ASP Double TrendForce 121pct - news]]: TrendForce/Sedaily HBM ASP +121% / stack ~2× — sector-tape supportive for NAND LTAs and Flash Ventures scarcity; no NAND ASP/HBF print — conviction unchanged (medium).

### 2026-10-03
- [[Research/2026-10-03 - 000660 DRAM - Micron Taiwan Fab11E Houli HBM Expand - news]]: Taipei Times Micron Taiwan CapEx/packaging acceleration — industry-tightness / LTA-duration adjacency for NAND sleeve; no NAND ASP/HBF print — conviction unchanged (medium).

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap — soft adjacency only — conviction unchanged.
- [[Research/2026-10-01 - Semis - P Equity WF6 Tungsten Lifecycle Chip Gas - deep-dive]]: P Equity WF6 — NAND fab WF6/W-fill qualification colour; midstream concentration not binary gas ban — conviction unchanged.

### 2026-10-05
- [[Research/2026-10-05 - 000660 DRAM - SK Hynix MSFT Google LTA Deposits Presale Mode - news]]: weak — eSSD contract +23–28% vs consumer SSD 0–3% reinforces eSSD-led, consumer-lagging split; no SanDisk-specific content — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-10-05 - MU 000660 SNDK 285A DRAM - Brodog Micron FQ4 FY26 DRAM Over HBM Margin 6x Peak Multiple - deep-dive]]: Insight #2 (structural margin) / OQ "~80%+ GM sustainable?" partly contradicted by MU evidence — DC SSD demand rated only medium-high hardness (SSD-for-HDD substitution price-elastic) and industry NAND bits re-accelerate to mid-20s% CY27–28 while DRAM decelerates, so NAND is the earlier-loosening market; NBM LTA floors untested here. Review §Risks/§Bear Case — conviction unchanged (medium).

### 2026-10-06
- [[Research/2026-10-06 - 000660 SNDK 285A - Solidigm Nasdaq Listing Minority Shareholder Block - news]]: low weight — listing proceeds would fund Solidigm production facilities/R&D; with the US NAND fab study on file, externally funded Solidigm capex is a supply-side adjacency for the eSSD-share / LTA-floor case, and a governance delay pushes it out (mildly SNDK-positive); no bit or fab numbers — flag only — conviction unchanged (medium).

### 2026-10-07
- [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]: new watch item for the 2028–30 supply rows — a CXMT Beijing NAND line, if pursued, adds a second IPO-funded China NAND entrant on the "surplus risk" horizon; evaluation-stage and market-sourced, so not a supply-table edit; contradicts the 08-13/08-15 "CXMT DRAM-pure" claim — conviction unchanged (medium).
- [[Research/2026-10-07 - 000660 DRAM SNDK 285A - Big Three Memory Capacity Timeline Samsung P5 Pull In - news]]: mixed for OQ2 (is ~80% GM structural?) — near term supportive (new Big Three NAND wafers are a 2H28 event), but P5 Phase 2 V10 NAND under discussion (no PO; suppliers asked to pre-secure parts) is the first dated Samsung NAND greenfield re-entry signal to watch against the FY28–30 margin model — conviction unchanged (medium).

### 2026-10-08
- [[Research/2026-10-05 - NVDA SPCX NBIS - SemiAnalysis Anthropic Subscriptions 5x More Value Than OpenAI - deep-dive]]: weak — agentic subscription traffic is ~97% cache reads priced ~90× below API, so subscription viability leans on cheap KV-cache serving, a memory/storage-tier argument [inference, not a source claim] — no trigger — conviction unchanged (medium).
- [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]: supports OQ1 (HBF viability) on intent — an SK hynix insider says its future forum is proposing new tiers such as HBF, and ranks W2W bonding as the easier bonding problem because NAND already industrialised it (bonded-NAND know-how is transferable); Damnang's counterpoint (would customers change OS/system behaviour for a new tier?) is the adoption falsifier beside the samples-to-2027 slip — conviction unchanged (medium).
- [[Research/2026-10-05 - NVDA SPCX NET TSM - Semi Doped Daily Update October 5 - news]]: BiCS Gen 10 1Tb TLC die close-up is technical, no pricing; Micron v. YMTC adds legal pressure on China NAND supply (OQ2 margin durability, low weight) — conviction unchanged (medium).
### 2026-10-09
- [[Research/2026-10-09 - 000660 SNDK - Solidigm Taiwan DC SSD ODM Site Dec Shipments - news]]: Solidigm deepens Taiwan ODM eSSD channel; tightens Stargate/enterprise competitive clock vs SNDK ~4.1% eSSD share — conviction unchanged.
- [[Research/2026-10-09 - 000660 DRAM SNDK 285A - Micron Taoyuan Union Strike Authorization - news]]: Low spillover ASP option if Micron Taiwan bits lost under complex tightness; base case settlement not stoppage — conviction unchanged.

### 2026-10-10
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]]: peer labor continuity watch — MU Taiwan compensation dispute + Taoyuan strike-auth deepens unpriced supply-shock option under memory tightness; no SNDK ops content — conviction unchanged (medium).
- [[Research/2026-10-08 - 000660 NVDA TSM - Semi Doped Daily Update October 8 - news]]: SKH NAND-unit banks for 2027 US IPO = peer capital-markets colour for flash; no SanDisk pricing/bit-supply print — conviction unchanged (medium).

### 2026-10-11
- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]: HBF co-lead intact but schedule/buyers soft (samples 2027, demand ~2030 language at SK); Oct 29 earnings falsifier — conviction unchanged (medium).

### 2026-10-12
- [[Research/2026-10-12 - 000660 DRAM - SK Hynix Q3 OP Consensus 77T Meritz 80T - news]]: NAND peer colour — Kioxia 75% non-GAAP OM, NAND contract streak 21 months (128Gb $17.73 → $30.61), Meritz Hynix NAND ASP +15% QoQ / 69% OM — supports cycle-strength into the Oct 29 print; no SanDisk-specific bit/pricing data — conviction unchanged (medium).

### 2026-10-13
- [[Research/2026-10-12 - NVDA NBIS TSM VICR - Semi Doped Daily Update October 12 - news]]: Semi Doped — no SanDisk ops update; Broadcom 'capital not memory' framing is shared scarcity-narrative touch only — conviction unchanged (medium).
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: TrendForce Radar 005 — CSPs securing eSSD/HDD through 2027; DRAM Very Tight + server reallocation tightens storage adjacency — conviction unchanged (medium).
- [[Research/2026-10-13 - 000660 SNDK - Solidigm 5B Open Bidding Pre-IPO Nasdaq - news]]: peer Solidigm ~$5B open-bidding pre-IPO (SKH NAND sub) — capital-markets/scarcity colour for flash complex, not SNDK primary — conviction unchanged (medium).
- [[Research/2026-10-13 - 285A SNDK - Kioxia Sold-Out NAND Through 2027 TOPIX Reweight - news]]: peer Kioxia sold-out NAND through 2027 + TOPIX reweight path — oligopoly tightness corroboration for flash ASP; demand-destruction caution on further hikes — conviction unchanged (medium).

### 2026-10-14
- [[Research/2026-10-14 - SNDK 285A - SP Upgrades SanDisk BBB From BB Plus 23B FCF FY27 - news]]: S&P BB+→BBB/Stable; FY27 ~80% EBITDA / >$23B FCF (from >$15B); LTA volume+price protections credited; FV lease guarantees counted as debt, still net cash; 2028 competitor capacity named — Balance Sheet/OQ margins/JV/Key Metrics/Catalysts updated — conviction unchanged (medium): solvency leg strengthened, margin leg unresolved.
- [[Research/2026-10-14 - 285A SNDK - SP Upgrades Kioxia to BBB Positive Outlook AI NAND - news]]: JV partner Kioxia BBB/Positive a day later; both FV partners IG supports the JV cost-sharing framing; outlook asymmetry favours Kioxia — conviction unchanged (medium).

### 2026-10-16
- [[Research/2026-10-16 - 000660 - SEDEX 2026 Samsung SK Hynix HBM4E 16Gbps HBF zHBM Base Die - news]]: SK hynix pitched HBF at SEDEX (~10× HBM capacity, between HBM and DRAM/SSD) but gave no date and coverage calls it concept-stage, consistent with the 2027 sample slip; Samsung showed no HBF (zNAND-O edge part only) — conviction unchanged (medium).

### 2026-10-18
- Cross-thesis signal via [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: 'margin trajectory is structural, not cyclical' tested by MS 'memory at peak / tactical' frame (NAND equities −49%; Kioxia+SanDisk 2027 capex flat vs YMTC +67%) — discipline supports margins near-term, share-loss setup if YMTC → 470k wpm. Review §Risks/§Bear Case — conviction unchanged (medium).

### 2026-10-19
- [[Research/2026-10-16 - AMAT BESI NBIS TSM 000660 - Semi Doped Daily Update October 16 - news]]: Kioxia two-thirds off peak and YMTC #3 in NAND shipments restate YMTC share risk; SK hynix 3D FeNAND A-CiM (in-NAND compute) is research-stage memory-centric colour, no product timing — low signal — conviction unchanged (medium).
- [[Research/2026-10-18 - 000660 SNDK 285A - Solidigm IPO Leads Goldman MS Lobbying Dilution Debate - news]]: a Solidigm IPO at Bloomberg's $100–150B (~5.4–8.2× annualised 1H26 revenue [est.]) would set a public eSSD multiple SanDisk is measured against; a discounted or delayed print supports the double-count bear and the Goldman NAND-oversupply path — comp framing only, no trigger — conviction unchanged (medium).

### 2026-10-20
- [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]]: KeyBanc NAND ~+20% QoQ in Q4 2026 and SanDisk LTAs with 8 customers support the contract-floor framing; one-line forecast, low signal — conviction unchanged (medium).
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]]: weak match — UBS's August SSD-bit lifts (+62% / +51%) and NAND upcycle to ~Q4 2027 are not part of the October story — conviction unchanged (medium).

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: Alibaba CXL phase-change memory for warm KV cache is a new contender for the HBF/CMX tier → adds to the Optane-risk paragraph; QLC direct-write talk unexplained, not negative — conviction unchanged (medium).
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: HDD 50W vs 16W with a 2028 shortage expected after 2028 LTAs (duration +) vs first 4Q26 eSSD round capped ~30% QoQ (slope −) → both legs of the MM #13 tension; no Conviction Triggers section to arbitrate (gap) — conviction unchanged (medium).
- [[Research/2026-10-20 - 000660 DRAM SNDK 285A - KB Securities Estimates Samsung Has Booked 80pct of 2027 Memory Output - news]]: weak match — KB's five-year deals cover conventional NAND as well as DRAM → supports the LTA-floor framing — conviction unchanged.
- [[Research/2026-10-20 - 000660 SNDK 285A - SK Hynix Drops 30pct Solidigm IPO Doubts FSS Dual Listing NPS Trim - news]]: weak match — Solidigm IPO delay keeps a large eSSD competitor's capital structure in limbo — conviction unchanged.

### 2026-10-22
- [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]]: Micron: supply tight ≥2 years supports LTA price floors; G11 400+ layer doubling bit density is a 2028 NAND supply watch — conviction unchanged.
- [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]]: weak match — Lam NAND upgrade/storage-tier commentary and 2027 WFE >$200B — conviction unchanged.

### 2026-10-23
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: weak match — YMTC overtaking Samsung in China domestic NAND restates the existing YMTC risk; Samsung/SK Hynix China NAND fab upgrades add supply-side colour, no number — conviction unchanged (medium).
- [[Research/2026-10-21 - 000660 SNDK 285A LRCX AMAT KLAC DRAM - Samsung SK Hynix Upgrading China Plants Xian 286L Dalian 240L NAND - news]]: Samsung Xi'an ~200L→286L conversion (5k wpm Dec 2026 → 40k wpm Dec 2027) and Dalian 192L→240L+ pull a layer-migration bit-supply step into 2027, ahead of the 2028 P5/Fab 10B/YMTC Wuhan-3 surplus row — challenges 'deficit is structural/protected' framing (Samsung 'not expanding capacity' is true on wafers, not bits); size modest/back-end loaded, unnamed sources, licences unconfirmed — conviction unchanged.

### 2026-10-24
- [[Research/2026-10-23 - 000660 SNDK 285A DRAM - SK Hynix Halts Solidigm US IPO and Pre-IPO Round on Dual Listing Pressure - news]]: Solidigm IPO halt removes a competing eSSD equity supply and a multiple reference; SNDK +2% in line with DRAM (no specific read); slower internally-funded Solidigm US build would modestly help the eSSD qualification push — conviction unchanged (medium).
- [[Research/2026-10-24 - 000660 DRAM SNDK 285A NVDA - Jensen Huang No Memory Glut Through 2029 Goldman CXMT 130 Yuan Target - news]]: low signal — DRAM-only item; only the CXMT perception adjacency carries to NAND — conviction unchanged.
- [[Research/2026-10-23 - SPCX 000660 SNDK - SpaceX Talks for 80000 US Cell Sites Fourth National Carrier Crown Castle - news]]: weak match — >+3% pre-market rebound; WDC beat and visibility to 2030–31 mildly support the AI-storage demand-duration frame (HDD read-across) — conviction unchanged.
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: weak match — caught in the 22 Oct macro sell-off; no structural input — conviction unchanged.

### 2026-10-26
- [[Research/2026-10-24 - SPCX LRCX AMAT KLAC SNDK 285A - Citi SpaceX 90-Day Catalyst Watch Mizuho Buy Lam Pullback SLC NAND Terafab WFE - news]]: weak match — SLC wafer multiplier is bit-pricing support only if NAND makers add wafers — conviction unchanged (medium).
- [[Research/2026-10-23 - 000660 DRAM SNDK 285A - Counterpoint Global PC Shipments Minus 21pct Q3 Minus 27pct Q4 on Memory Prices - news]]: PC −21%/−27% with despec works against the Edge/AI-PC SSD capacity insight on units (mix may help) — the key question for the 29 Oct print; reinforces the eSSD-led price split — conviction unchanged.
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]]: Consistent with §Industry Context pt 2: hyperscaler KV tiering validates NAND-as-AI-memory via software/storage, bypassing HBF — conviction unchanged.
- [[Research/2026-10-25 - 285A 000660 DRAM SNDK LRCX - YMTC Enters DRAM With 9600 MTs LPDDR and 4F2 VCT Cell Fab 3 Contingent - news]]: YMTC's 500k wpm target includes DRAM and Fab 3 may host DRAM → the YMTC line in the 2028–29 NAND supply table likely overstates NAND (no split given); ⚠️ share flag: Counterpoint 16.5% shipment share vs thesis 14% (source's 14% = Q1'26 revenue share) — reconcile, not overwritten — conviction unchanged.
- [[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]]: weak match — HBM vendor pricing only; no NAND read — conviction unchanged.

### 2026-10-28
- [[Research/2026-10-28 - 000660 285A DRAM SNDK - SK hynix 3Q26 Business Results Record 104.6T Won Revenue 80pct Margin LTAs Over Half of 2027-28 Capacity - earnings]]: SK hynix NAND ASP +mid-20% QoQ with bits slightly down and Q4 bits only +MSD; KV-cache tiering / HBF named as demand vectors (no partner named) → supports pricing-led NAND cycle; HBF optionality unchanged — conviction unchanged (medium).

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: Azure qualifies Seagate HAMR-SMR with Broadcom HBAs → cheaper HDD terabytes at hyperscale cap the cold-data share moving to high-capacity QLC eSSD (no number) — flag only — conviction unchanged (medium).
- [[Research/2026-10-29 - 000660 SNDK 285A DRAM LRCX AMAT - Solidigm Plotting 45B US Flash Memory Factory Wants China Equipment Export Go-Ahead - news]]: Cross-thesis signal via [[Research/2026-10-29 - 000660 SNDK 285A DRAM LRCX AMAT - Solidigm Plotting 45B US Flash Memory Factory Wants China Equipment Export Go-Ahead - news]]: $45B US NAND fab (2027 construction) + Dalian layer migration add bits into/just after the 2028–29 protected window if Commerce approves — contradicts 'structural deficit, supply wave 2028–29' at the margin; neutral if refused; not a trigger. Review §Risks/§Bear Case — conviction unchanged.
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]]: weak match — Microsoft's H2 capex explicitly includes higher storage costs — conviction unchanged.

### 2026-11-01
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]: Summary + Bull margin bullet refreshed (85.1% printed, Q2 flat); Bear +2 bullets; Catalysts + MM — contracts supported, margin expansion over, NBM cash/DSO second-derivative tells; NBM coverage single-sourced. Suggested triggers touched not fired (no registered section) — conviction unchanged (medium).
- [[Research/2026-10-31 - 285A SNDK DRAM - Kioxia Guides Just 0p8pct Revenue Growth Next Quarter Is NAND Pricing Peaking - news]]: JV partner's flat guide = rate-of-change de-rating; Kioxia's mix headwind (DC shipments slipping) is not SanDisk's (DC +61%) — shared risk is LTA price opacity — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-10-30 - INTC 000660 SNDK DRAM AMAT LRCX KLAC NVDA - Intel Q3 2026 Earnings Data Center Up 78pct PC Units Down 12pct on Memory Q4 Guide Miss Fab 28 - earnings]]: Insight #5 'Edge AI / AI-PC net-new NAND demand' contradicted by Intel's industry PC units −12% 2026 / −10% 2027 on memory price — AI-PC capacity uplift must now beat a shrinking unit base. Review §Bear Case/§Key Non-consensus Insights. Conviction unchanged (medium).
- [[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]: SK hynix CFO 2027 NAND bit demand high-teens (vs DRAM mid-20s) + PC/mobile decline admission → the deficit leg needs data-centre NAND to carry it — no trigger — conviction unchanged (medium).

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: restates the Q1 FY27 print and Seagate nearline booked through 2028; no trigger touched — conviction unchanged (medium).

### 2026-11-03
- [[Research/2026-11-02 - 285A SNDK DRAM 000660 - Kioxia Record Q2 Profit 80p4pct Operating Margin 2027 Allocated Half of 2028 Under LTA - earnings]]: JV partner guides ~80% non-GAAP margin flat into Oct–Dec on the same fabs and BiCS nodes (plateau, not rollover) → supportive but shared read on the ~80%+ margin OQ; contract-design contrast favours SanDisk (NBM ~50% of FY27 bits) over Kioxia's deliberately open 2028; K3 FY2029 phasing dates the Flash Ventures supply response. No registered triggers — conviction unchanged (medium).

### 2026-11-04
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]]: not tested — the NAND radar value was not captured; the Korean DRAM suppliers' 2028–30 shortage view does not offset Kioxia's +0.8% guide — conviction unchanged (medium).

### 2026-11-05
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: low signal — sympathy move on the Kioxia guide; no NAND pricing data — conviction unchanged (medium).

### 2026-11-06
- [[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]]: Solidigm NY NAND fab investment complicated by US hold on SK Hynix Dalian equipment licences — US capacity timeline risk for SNDK/Solidigm path; no trigger — conviction unchanged (medium).

### 2026-11-07
- [[Research/2026-11-07 - 000660 - Micron Pauses Taoyuan Fab11E Construction Labor Dispute - news]]: Micron Fab11E construction pause — peer incremental-bit slip adjacency for NAND/enterprise SSD; not a SNDK demand print — conviction unchanged (medium).

### 2026-11-09
- [[Research/2026-11-08 - 000660 SNDK 285A - Solidigm and YMTC IPOs Stall as Enterprise SSD Booms While November NAND Spot Falls - news]]: Falling November spot and limited client-SSD gains support Bear "consumer/client demand destruction is printed" and challenge the "structural, not cyclical" margin insight via ~half Edge/Consumer revenue; Datacenter leg reinforced (eSSD >80% bits) — case narrows to mix — conviction unchanged (medium).

### 2026-11-10
- [[Research/2026-11-08 - 000660 SNDK 285A LRCX AMAT KLAC - YMTC Fourth Wuhan Factory Targets 60-70pct Homegrown Tools - news]]: Fab 4 targets DC/AI NAND (the enterprise-mix hedge); Fabs 3–5 at ~100k wpm each fit the 2028–29 YMTC surplus-risk rows; 2028+ bits leave 2026–27 tightness intact; no trigger section — conviction unchanged (medium).
- [[Research/2026-11-10 - 285A 000660 SNDK DRAM - AI Server Demand Reshapes NAND Market as Samsung SK hynix Kioxia Diverge - news]]: Server-vs-consumer split favours Datacenter, but Edge (~60% of FY26 revenue) is the mix exposed first if Xi'an/Dalian-2 ramp in 2H27; sharpens the FY28 NBM renewal-pricing question — conviction unchanged (medium).

### 2026-11-11
- [[Research/2026-11-11 - SPCX 000660 SNDK LRCX - Terafab Targets 1M Wafers Month 700k Memory DRAM HBM - news]]: Terafab's 700k wpm is framed as memory/DRAM, not NAND — low signal — conviction unchanged (medium).
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]]: MEXT needs dedicated NVMe sized to absorb 20–75% of former DRAM footprint — directionally positive eSSD pull-through (mirrors the TurboQuant category-error insight), immaterial at 2,000 servers — conviction unchanged (medium).
- [[Research/2026-11-11 - 285A SNDK - Kioxia Locked-In Capacity Meets Shrinking TOPIX Tailwind 470B Yen - news]]: Kioxia's smaller TOPIX bid (~¥470B, Nikkei) does not touch SanDisk flows; JV capacity commitments already in vault — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]: Demand-quality flag on the server-NAND mix argument (same lab/neocloud buildouts); no volume or price change — conviction unchanged (medium).

### 2026-11-13
- [[Research/2026-11-11 - SNDK 285A 000660 DRAM LRCX AMAT KLAC - YMTC Targets Shanghai IPO Early 2027 as Memory Shortage Drags On - news]]: A funded YMTC adds Chinese NAND bit supply into the 2027–28 window, the main medium-term threat to NAND pricing power; nothing until it ramps — headwind (dated, not near-term), conviction unchanged (medium).
- [[Research/2026-11-12 - 000660 DRAM SNDK 285A NVDA - South Korea Chip Exports Quadruple in Early November Customs Service Says - news]]: Country-level confirmation that the memory price/demand backdrop held into November; no NAND split — supportive, low signal, conviction unchanged (medium).
- [[2026-11-15]] | Stress test: confirmed sev 3 (unchanged) — still no Conviction Triggers; YMTC Shanghai IPO (early 2027) and MS legacy-deficit narrowing add unhandled supply signals. [[Research/2026-11-15 - SNDK - Stress Test]] / [[Research/2026-11-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.

### 2026-11-17
- [[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]]: BofA forecasts Q1 2027 blended NAND ASP decline vs consensus +10%; Bear Case bullet — weakened (blended-price leg), conviction unchanged (medium).
- [[Research/2026-11-16 - 000660 DRAM SNDK 285A LRCX AMAT KLAC - Counterpoint Q3 DRAM Revenue Nears 200B Pricing Super-Cycle Not Volume Cycle - news]]: DRAM-only source; scarce-memory regime read-through — unchanged.

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: NAND spot −~20% in two weeks (TrendForce) corroborates the 17 Nov BofA Bear Case bullet; no new section edit — weakened (near-term NAND ASP).

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: TrendForce NAND contract decline from Q2 2027 (China eSSD cuts) vs no DRAM decline in 2027 — second source after BofA; Bear Case bullet; contradicts Bull 'through 2027' pricing — weakened, conviction unchanged (medium).
- [[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]]: TrendForce adds a supply driver (YMTC Wuhan Fab 3, 294L/300L+) to the Q2 2027 NAND price turn; HBM-heavy names favoured over NAND inside the book — Bear bullet addition — weakened (2027 NAND pricing), conviction unchanged (medium).

### 2026-11-20
- Cross-thesis signal via [[Research/2026-11-20 - AMAT LRCX KLAC 000660 - Morgan Stanley Says 300B 2028 WFE Target May Fall Short - news]]: AI-driven NAND re-rating assumption contradicted by MS (2027 NAND bits +23% demand vs +30% supply; 2027 NAND WFE cut) — Outstanding Question added. Review §Risks/§Bear Case. — weakened (mild).
- [[Research/2026-11-20 - MU 000660 SNDK DRAM - Micron Stocks Jump 6p63pct as 75% of 2027 Capacity Sells Out - news]]: SanDisk's >+5% premarket move was sympathy beta; none of Micron's sold-out 2027 is shown to be NAND — unchanged.
- [[Research/2026-11-20 - SNDK 285A MU - Sandisk Stock Highlights 1700pct Data Center NAND Growth - news]]: NBM contracts (8 hyperscalers, ≥80% GM floor, ~2/3 of FY28 revenue) move the debate from price to enforceability — Bull Case bullet + Outstanding Question — strengthened; conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: SK hynix becomes Kioxia's largest single (voting) holder, cap 15% to 2028 — Risks bullet (dated watch item) — unchanged; conviction unchanged (medium).
- [[Research/2026-11-21 - SNDK 285A DRAM 000660 - Sandisk Stock Suffers a Monster Crash on TrendForce NAND Cut - news]]: TrendForce pulls the NAND contract turn into Q1'27 (flat to −5%, widening) on Chinese cloud eSSD cuts; stock −12.5% on the split-adjusted debut; contradicts the Bull Case 'sustain pricing through 2027' leg — Bear Case + Catalysts — weakened (pricing duration); conviction unchanged (medium).
- [[Research/2026-11-21 - 000660 285A - SK hynix to Convert Kioxia Bonds to Become Largest Indirect Shareholder - news]]: primary-source confirmation of SK hynix's 14.1% Kioxia stake and no-sale intent; JV read-through unchanged — Related Research only — unchanged.
- [[Research/2026-11-21 - 000660 SNDK 285A DRAM - Apple Boosts Manufacturing Purchase Obligations by 33 Billion to Secure Memory Supply - news]]: Apple locks memory supply with +$33B obligations and longer contracts instead of cutting builds; NAND only in passing — Bull Case bullet — strengthened (mild, demand durability); conviction unchanged.

### 2026-11-22
- [[Research/2026-11-22 - 000660 DRAM SNDK 285A MU - Samsung Memory Production Reportedly Almost Fully Booked Through 2029 Customers Seek Supply Deals Until 2031 - news]]: NAND counter-signal restated against DRAM/HBM tightness (echo of 18–21 Nov) — Risks bullet — weakened (mild, NAND pricing); conviction unchanged (medium).
- [[Research/2026-11-22 - NVDA AVGO NBIS 000660 MU AMAT - 456X Evening Brief Nvidia Purchase Commitments Up 100B QoQ TPU 8i Targets Cut 20pct - news]]: Phison H2 2027 procurement bottleneck mildly offsets; reverse-split claim unverified — Risks mention — unchanged.

### 2026-11-24
- [[Research/2026-11-23 - NVDA 000660 AVGO 2454 CRWD SNDK - Semi Doped Daily Update November 23 - news]]: larger Samsung Xi'an NAND conversion challenges 2028 supply discipline — Risks — weakened (supply); conviction unchanged (medium).

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: sector read-across — Goldman's 2028 commodity roll-over vs HPE's 2H28 shortage call; no trigger touched — Risks — weakened (mild, 2028 duration); conviction unchanged.
- Cross-thesis signal via [[Research/2026-11-25 - 000660 DRAM SNDK 285A NBIS MU - AI Server Buyers Face Surprise Price Hikes After Signing Contracts - news]]: the assumption that margin is 'partly contracted, not just priced' (eight hyperscaler contracts structured for ≥80% GM) is contradicted by analogy, because signed AI-server contracts are bending at delivery in this cycle. Direction favours the supplier for now. Review §Risks/§Bear Case. Conviction unchanged (medium).

### 2026-11-26
- [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]]: TrendForce NAND price decline in 2027 + consumer unit cuts + possible Xtacking IP exposure for CBA — Risks (new bullet) — weakened (NAND price leg pulled into 2027); conviction unchanged (medium).
- [[Research/2026-11-26 - SNDK 285A DRAM - Sandisk Investor Update NAND Has No Downside Risk Three AI Storage Opportunities Show Healthy Growth China Can Absorb Supply - news]]: investor call (via Citi): SLC removes ~4% effective supply; China absorbs its own supply; HBF samples early 2027 (restated) — Outstanding Questions (new: SLC share) — mixed (architecture argument supportive; China-absorption claim contested by TrendForce's CSP order cuts; no price/LTA data); no Conviction Triggers section; conviction unchanged (medium).
- [[Research/2026-11-26 - 000660 285A SNDK - SK Hynix Push to Expand Production Cooperation With Kioxia Hits Roadblock SanDisk 2034 Contract - news]]: Flash Ventures veto over third-party production makes SanDisk the gatekeeper with both Kioxia and SK hynix — Outstanding Questions (new: HBF wafer location / JV allocation) — supportive (leverage), JV-tension risk sharpened; conviction unchanged (medium).

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: Kioxia's XL-FLASH/SCADA SSD-as-GPU-memory demo is a Kioxia-only product route that competes with SanDisk's HBF framing for NAND in the AI memory tier; no figures — Related Research only — unchanged (relative-positioning watch item); conviction unchanged (medium).

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: low signal — no NAND-specific item (TrendForce turn is conventional DRAM); Formosa Sumco 2027 wafers sold out [1×: BigGo Finance] is a cost input — conviction unchanged.
- [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]]: Cross-thesis signal via the YMTC Xtacking licence: bonded-array (CBA) differentiation narrows if wafer bonding becomes a licensed industry standard; YMTC ~14% share with Entity-List-proof IP (market read the opposite: SNDK +11.07%) — weakened (mild, watch); conviction unchanged (medium).
- [[Research/2026-11-26 - 000660 SNDK 285A DRAM - Samsungs Memory Chip Production Capacity Through 2029 Is Already Booked - news]]: Samsung capacity booked through 2029 with LTA floors; enterprise SSD fulfilment >50% (cross-check) — supports a contract regime over a 2028 spot cliff, single-source — strengthened (mild); conviction unchanged (medium).
- [[Research/2026-11-27 - 285A SNDK - Kioxias 3rd-gen XL-Flash Hits Optane-class 3us Read Latency with 70pct Higher Density - news]]: Kioxia XL-Flash Gen 3 (3 µs SLC, samples end-Q1 2027) is a Kioxia-only latency tier — relative product gap for SNDK, 2028+ — conviction unchanged.

### 2026-11-29
- [[Research/2026-11-29 - LRCX AMAT KLAC - Senate MATCH Act Would Coordinate Tool Curbs With Allies Morgan Stanley NDAA Path - news]]: MS: a hard landing on YMTC servicing puts ~half of 2027 NAND greenfield adds at risk → price tailwind and a partial hedge for semicap exposure [1×: MS] — strengthened (mild); conviction unchanged (medium).

### 2026-11-30
- [[Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news]]: USTR Section 301 targets Korean memory; Japan faces the same 15% proposal but nothing in the source targets the Kioxia/Sandisk JV — context only — conviction unchanged (medium).
- [[Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news]]: Goldman's 2028 NAND deck −21% (from −14%) names Sandisk among the hardest hit and undercuts management's 'NAND has no downside risk' line; burden shifts to data-center SSD volume — weakened (mild); conviction unchanged (medium).

### 2026-12-02
- Numbers refresh: 2 metrics updated (FMP), 2 material. Largest Δ: Stock Price $72.12→$93.87 (+30.2%), Market Cap ~$82.1B→~$106.9B (+30.2%). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 3 clusters updated across 11 locations in 5 sections (all via refreshed Key Metrics table). Largest: Stock Price reconciled across 6 locations. Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: Solidigm US NAND fab at Marcy is unconfirmed chatter with no dates — low-signal onshore eSSD capacity risk — conviction unchanged (medium).
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Author runs long MU / short SNDK up to 1:2 with no NAND argument stated — positioning evidence only, adds to the Q2-27 NAND price-decline risk — conviction unchanged (medium).
- [[Research/2026-12-01 - NVDA 000660 NET SPCX NBIS CBRS - Semi Doped Daily Update December 1 - news]]: Enterprise SSD named as a Korean-export driver; YMTC 16% bit share at #5 by revenue implies low pricing — mildly supportive, price-discipline risk if YMTC grows — conviction unchanged (medium).
- [[Research/2026-12-02 - NBIS CRWV NVDA 000660 SNDK - Semi Doped Beyond GPU Rental Crusoe Managed Inference MemoryAlloy - video-transcript]]: KV-cache fabric supports inference-driven memory/storage demand, but SSD tier not confirmed — directional only — conviction unchanged (medium).
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Kioxia >50% 2028 LTA coverage `[chatter]` supports custom-DC NAND; 512Gb TLC spot −8.18% w/w to be watched against SanDisk's 'no downside risk' claim — conviction unchanged (medium).
- [[Research/2026-12-03 - NVDA 000660 DRAM SNDK SPCX CRWV - Semi Doped Daily Update December 3 - news]]: IDC PC/phone cuts reduce client SSD and mobile NAND units; no NAND number — low signal — conviction unchanged (medium).
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Samsung 60–70% NAND fill rate `[chatter]` and KV-cache-on-SSD (MFlashKV) add to inference-pulls-NAND demand — supportive — conviction unchanged (medium).
- [[Research/2026-12-04 - NVDA 000660 SNDK LRCX AMAT KLAC NBIS - SemiAnalysis No Red Flags Jensen Is Back But Things Have Changed - deep-dive]]: Korean NAND at Chinese fabs (40–45% of Korean NAND wafers) constrained raises relative scarcity of Japan-based JV capacity — supportive; YMTC expansion the China-domestic offset — conviction unchanged (medium).
- [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]]: Bonded-NAND IP becomes a Chinese export-control lever as the industry moves to bonding; SanDisk not named as a licensee — limited read-through — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-12-08 - 285A 000660 - Kioxia Shares Surge on Buyback US Listing Plans - news]]: US NAND scarcity-flow assumption (SanDisk as the main US-listed pure play) contradicted at the margin by a planned Kioxia ADS that could split US NAND flows across two names — hypothesis only. Review §Risks — conviction unchanged (medium).

### 2026-12-09
- Underwriting review: SEC split reconciliation resolves basic capitalisation and Q2 EPS basis; durability of enterprise pricing unproven — conviction unchanged.
- Cross-thesis signal via [[Research/2026-12-08 - 000660 SNDK 285A - YMTC Projected to Overtake SK Hynix in NAND Wafer Input by Late 2027 - news]]: 'margin trajectory is structural' contradicted on timing by YMTC's 2027 wafer ramp (000660-ticker evidence) — new Risks bullet; no Conviction Triggers section exists to settle it. Review §Risks/§Bear Case. Conviction unchanged (not held).

### 2026-12-11
- Cross-thesis signal via [[Research/2026-12-10 - 000660 - Bank of Korea Says Samsung and SK Hynix on Track for Record 363 Trillion Won Unspent Cash - news]]: NAND contract-pricing assumption contradicted by 000660 evidence — benchmark NAND contract ~−8% in November (first drop in nearly two years), TrendForce flat to −5% for early 2027, Bernstein nearly halving memory targets. Review §Risks/§Bear Case.
### 2026-12-15
- Cross-thesis signal via [[Research/2026-12-14 - 000660 SNDK 285A MU - JPMorgan Memory Prices to Peak in First Half of 2027 NAND to Plunge 23pct in 2028 - news]]: 'NAND has no downside risk' (Sandisk investor update) contradicted by 000660-sourced JPMorgan evidence — NAND −23% in 2028 after a 1H27 peak, with only >40% of NAND bits under LTA versus >50% for DRAM. Review §Risks/§Bear Case.
- [[Research/2026-12-24 - 000660 SNDK 285A NBIS - TrendForce Sees Mild NAND Oversupply and Improving DRAM Supply in 2027 - news]]: TrendForce (via Tom's Hardware) pulls mild NAND oversupply into 2027 with 1H27 contract drops and slowing eSSD demand growth (512Gb TLC >−20% spot) — new Risks bullet; no Conviction Triggers section — conviction unchanged (medium).

### 2026-12-29
- [[Research/2026-12-29 - 000660 - Memory Costs Climb to One-Third of AI Data Center Spend as High DRAM Prices Push NAND Alternatives - news]]: §Industry Context adds SSD-cache deployments; memory estimated at one-third of AI data center costs [1×: finance.biggo.com]; inference builders are moving cold KV cache to NAND — conviction unchanged (medium); volume growth may not support pricing.

### 2026-12-31
- Numbers refresh: 2 metrics updated (2 FMP), 0 material. Largest Δ: Stock Price $86.34→$89.05 (+3.1%). Snapshot: [[_Archive/Snapshots/SNDK - SanDisk (pre-numbers 20261231-013433)]]

### 2027-01-01
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]: §Industry Context: Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens — conviction unchanged: the evidence does not change the central investment case (medium).
- Cross-thesis signal via [[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]]: structural rather than cyclical NAND margins contradicted by memory-market evidence — NAND contract prices fell 20.8% over two months [1×: TrendForce DRAMeXchange via Yonhap and wccftech.com], although enterprise SSD exposure is undisclosed. Review §Risks/§Bear Case.

### 2027-01-02
- [[Research/2027-01-02 - 000660 SNDK MU - SanDisk Completes Tape-out on First High Bandwidth Flash Chip - news]]: §Bull Case, §Catalysts: First HBF chip tape-out (2027 samples, 2028 mass prod) and $11.03B FQ1 2027 revenue open accelerator-memory optionality — conviction unchanged (medium).
- [[Research/2027-01-02 - 000660 - Samsung and SK Hynix China Fab License Expiry Leaves 2027 Approval Pending - news]]: Log-only; peer context: Samsung/SK Hynix China fab licence expiry could curb Korean NAND bit growth if delayed — conviction unchanged (medium).
