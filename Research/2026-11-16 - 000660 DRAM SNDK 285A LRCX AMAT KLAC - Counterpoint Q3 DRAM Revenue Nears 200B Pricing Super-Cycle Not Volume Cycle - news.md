---
date: 2026-11-16
tags: [research, semiconductors, DRAM, HBM, memory, WFE, 000660, DRAM-ETF, SNDK, 285A, LRCX, AMAT, KLAC, NVDA]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://www.eetasia.com/dram-revenue-nears-200b-as-ai-demand-drives-pricing-surge/'
source_type: news
propagated_to: ['000660', SNDK, 285A, LRCX, AMAT, KLA]
---

<!-- vault_filename: 2026-11-16 - 000660 DRAM SNDK 285A LRCX AMAT KLAC - Counterpoint Q3 DRAM Revenue Nears 200B Pricing Super-Cycle Not Volume Cycle - news.md -->

# DRAM Revenue Nears $200B as AI Demand Drives Pricing Surge

## Thesis Delta

Consensus has spent the past week treating memory as an AI-capex bubble near its top: Altman's "double-counted demand" warning, the 1W drawdown in [[Theses/000660 - SK Hynix]] (−8.7%), SNDK (−8.0%) and the DRAM ETF (−7.4%), and the read that HBM is the only part of DRAM that matters. Counterpoint's Q3 2026 tracker, republished by EE Times Asia on 16 November 2026, implies two different things. First, the cycle is almost entirely price (bits only about +4% q/q, revenue nearly $200B, ~5x y/y), so the risk is a price reversal, not a demand cliff. Second, the marginal driver has moved from HBM to conventional DDR/LPDDR, pulled by agentic-AI CPU attach (GPU:CPU 4:1 → 2:1 → toward 1:1). That second point widens the demand base beyond Nvidia HBM allocation. It also cuts against 000660 on mix. Counterpoint says SK hynix's HBM3E growth has slowed, Samsung's HBM4 is "well received," and Samsung is expected to take the HBM lead in 2027. That moves toward the thesis **LOW-if trigger** (Samsung >35% of Rubin allocation), although it is an analyst call, not an allocation disclosure. Conviction and status are unchanged. This note flags the trigger touch for `/sync` and does not act on it.

## Summary

EE Times Asia republishes a Counterpoint Research release based on its Q3 2026 Global Memory Tracker. The release came out on 5 November, and EE Times dates its version 16 November. The headline: global DRAM revenue approached $200 billion in Q3 2026, close to 5x a year earlier, "driven primarily by rising average selling prices" from AI accelerator and data-center demand. Senior Analyst Jeongku Choi calls it "a pricing super-cycle, not yet a volume cycle": bit shipments rose only about 4% in the quarter. Blended DRAM ASP reached $1.9/Gb even though price increases slowed from the steep first-half pace. Choi's framing of buyer behaviour is that memory has gone "from a commodity into a valuable scarce resource," with buyers "competing for supply rather than negotiating on price." Suppliers are "on track to set new earnings records again next quarter," which points to a Q4 2026 print above Q3.

On supplier share, Samsung kept the top position at 38%. SK hynix had the strongest sequential growth of the leaders, with revenue up more than 40% q/q, "recovering some of its earlier market-share losses." Micron also grew strongly, but more slowly than the two Korean makers. China's CXMT slipped from 10% share in Q2 to 9% in Q3. For the book, this partly reverses the H1 2026 share drift against 000660 in commodity DRAM. It sits next to a forward-looking HBM call that runs the other way.

The mix shift is the article's most important structural point. Conventional DDR and LPDDR grew faster than HBM, so HBM's share of total DRAM revenue fell even though HBM revenue nearly doubled. Associate Director Brady Wang attributes this to agentic AI. Counterpoint's Cloud AI compute tracker shows the GPU-to-CPU ratio narrowing from 4:1 to 2:1 and "trending towards 1:1," and in Nvidia's Vera Rubin rack, CPU DRAM per socket rises almost threefold to 1.5 TB against the prior generation. DDR revenue rose 500% y/y and LPDDR nearly 400%, both at record ASPs. On HBM, Research Director MS Hwang says "every new HBM generation is resetting the leadership position." SK hynix dominated HBM3E, but its growth there has slowed, and Samsung, having turned its earnings around this year, "is expected to take the top spot in HBM next year."

Counterpoint expects memory prices to stay strong in 2027, supported by long-term supply agreements and limited near-term capacity growth. Major new fabs are not expected to produce until 2028. Rising server-CPU demand should keep conventional DRAM consumption high and push prices further up, which brings cost pressure for edge markets (PC and mobile). The release does not quantify Q4 pricing, give SK hynix's or Micron's exact share, or name the customers behind the HBM4 acceptance claim.

## Evidence

| Metric (Q3 2026, Counterpoint Global Memory Tracker) | Value | Tag |
|---|---|---|
| Global DRAM revenue | nearly $200B; close to 5x y/y | [1×: eetasia.com citing Counterpoint] |
| DRAM bit shipment growth | about +4% q/q | [1×: eetasia.com citing Counterpoint] |
| Blended DRAM ASP | $1.9/Gb; increases slower than H1 2026 | [1×: eetasia.com citing Counterpoint] |
| Samsung DRAM revenue share | 38% (No. 1) | [1×: eetasia.com citing Counterpoint] |
| SK hynix revenue growth | >40% q/q (strongest of leaders) | [1×: eetasia.com citing Counterpoint] |
| CXMT DRAM share | 10% (Q2) → 9% (Q3) | [1×: eetasia.com citing Counterpoint] |
| HBM revenue | nearly doubled; share of DRAM revenue fell | [1×: eetasia.com citing Counterpoint] |
| DDR / LPDDR revenue | +500% / nearly +400% y/y | [1×: eetasia.com citing Counterpoint] |
| GPU:CPU ratio (cloud AI) | 4:1 → 2:1, trending to 1:1 | [1×: eetasia.com citing Counterpoint] |
| Vera Rubin CPU DRAM per socket | ~1.5 TB, almost 3x prior generation | [1×: eetasia.com citing Counterpoint] |
| Major new fab output | not before 2028 | [1×: eetasia.com citing Counterpoint] |

| Vault cross-check | Value | Tag |
|---|---|---|
| SK hynix Q3 2026 revenue / OP (reported 28 Oct) | ₩104.6T / ₩83.3T, 80% OM; DRAM ASP up high-20s% q/q, bits ~+10% | [IR: news.skhynix.com, via thesis Key Metrics] |
| SK hynix Q2 2026 revenue | ₩79.3T → Q3 is about +32% q/q in KRW | [est.] |
| Gap to Counterpoint's >40% | consistent with USD reporting during won strength and DRAM outgrowing NAND | [est.] |
| 1W move (Live Portfolio, w/e 13 Nov) | 000660 −8.7%, SNDK −8.0%, DRAM ETF −7.4%, 285A −9.3% | [vault: Live Portfolio] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] §Conviction Triggers, LOW-if (Samsung HBM4 >35% of Rubin allocation in Q3–Q4 2026):** this **challenges** the thesis. Counterpoint's "Samsung expected to take the top spot in HBM next year" and "SK hynix HBM3E growth has slowed" both point toward the LOW leg. It is still an analyst forecast with no allocation number, and it conflicts with the vault's 12 Nov note that SK hynix leads the HBM4 yield race at above 70% ([[Research/2026-11-12 - 000660 NVDA - SK hynix Tops 70pct HBM4 Yield Race With Samsung and Micron - news]]). Treat it as directional, not a trigger hit.
- **000660 Key Non-consensus Insight #1 (share erosion is structural, not cyclical):** mixed. In HBM the source supports it ("every generation resets leadership"). In commodity DRAM, SK hynix *regained* share in Q3. Because the conventional-DRAM pool is now growing faster than HBM, SK hynix's earnings depend less on holding HBM share than Insight #1 assumes. That partly weakens the bear framing.
- **000660 Q9 (how much of "sold out through 2029" is signed; consumer shock absorber):** supports it. Counterpoint ties 2027 price strength to LTAs and no new fabs before 2028, and flags "headwinds for edge markets." This matches the CFO's PC/mobile-down comments and Intel's −12% / −10% PC unit plan ([[Research/2026-10-30 - 000660 DRAM SNDK - SK Hynix Memory Shortage Sold Out to 2029 PC Shipments - news]]).
- **Altman double-counting warning ([[Research/2026-11-11 - 000660 SNDK 285A DRAM NVDA - Altman Warns Samsung of Double-Counted AI Demand Near-Term Correction - news]]):** partly contradicted, partly sharpened. Q3 revenue is shipped and billed, not forecast. But "bits +4%, price ~5x" means the whole cycle rests on price. If double-ordering is real, it shows up as an ASP reversal with no volume cushion. **Mental-model trigger:** commodity cycle / pricing-power reflexivity (Cycle Dynamics): price-led peaks without volume growth have historically been the most fragile.
- **DRAM ETF / [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]:** the source is DRAM-only. For SNDK and 285A, the read-through is the "memory as scarce resource" regime and edge-cost pressure; there is no NAND data. The DRAM ETF basket gets a direct boost from the record-revenue and 2027 price call.
- **[[Theses/LRCX - Lam Research]] / [[Theses/AMAT - Applied Materials]] / [[Theses/KLA - KLA Corporation]] (memory WFE):** supports them. Bits growing only ~4% against a price-led shortage, with new fabs not producing until 2028, means the industry is capacity-short, which supports the 2027–28 memory WFE ramp ([[Research/2026-11-12 - AMAT LRCX KLAC 000660 285A - Applied Materials Q4 FY26 Record 10p41B DRAM 33pct China 25pct Q1 Guide 11p1B - earnings]]; [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]]). Sector context: [[Sectors/DRAM & HBM Memory]].
- **[[Theses/NVDA - Nvidia]]:** Rubin CPU DRAM per socket roughly tripling to 1.5 TB raises the memory bill of materials per rack. This is a cost-side point for Nvidia margins, not new demand evidence.

## Source Excerpts

> "This is a pricing super-cycle, not yet a volume cycle... Bit shipments rose only about 4% this quarter, yet DRAM revenue reached nearly $200 billion, close to 5x a year ago." (Jeongku Choi, Counterpoint)

> "AI has turned memory from a commodity into a valuable scarce resource, and buyers are now competing for supply rather than negotiating on price. With prices still rising, suppliers are on track to set new earnings records again next quarter." (Jeongku Choi)

> "The GPU-to-CPU ratio has narrowed considerably from 4:1 to 2:1 and is even trending towards 1:1. For example, in NVIDIA's Vera Rubin rack, CPU DRAM per socket rises almost threefold to 1.5 TB versus the previous generation." (Brady Wang, Counterpoint)

> "Every new HBM generation is resetting the leadership position. SK hynix dominated HBM3E, but its growth has slowed, while Samsung's HBM4 is being well received by customers. After turning its earnings around this year, Samsung is expected to take the top spot in HBM next year." (MS Hwang, Counterpoint)

Also reported by: Counterpoint Research original release, 5 November 2026 (https://counterpointresearch.com/en/insights/dram-super-cycle-nears-dollar-200b); Electronics Weekly; Dataconomy; TechRadar.
