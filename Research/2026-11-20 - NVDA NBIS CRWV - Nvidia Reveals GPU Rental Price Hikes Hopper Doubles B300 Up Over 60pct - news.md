---
date: 2026-11-20
tags: [research, neoclouds, gpu-rental, gpu-residual-value, ai-inference, jevons, NVDA, NBIS, CRWV]
sector: Neoclouds & GPU-as-a-Service
ticker: NVDA
source: 'https://kucoin.com/news/flash/nvidia-reveals-gpu-rental-price-hikes-hopper-doubles-b300-up-over-60'
source_type: news
propagated_to: [NVDA, NBIS, CRWV]
---

<!-- vault_filename: 2026-11-20 - NVDA NBIS CRWV - Nvidia Reveals GPU Rental Price Hikes Hopper Doubles B300 Up Over 60pct - news.md -->

# Nvidia Reveals GPU Rental Price Hikes: Hopper Doubles, B300 Up Over 60%

## Thesis Delta

Consensus prices GPU rental as a depreciating, deflating asset class: older chips are supposed to re-rent at lower and lower rates as each new generation lands, so the neocloud bear case is that Hopper contracts rolling off will reprice down and impair the collateral behind [[Theses/CRWV - CoreWeave]] and [[Theses/NBIS - Nebius Group]]. On the 17 Nov 2026 Q3 FY27 call, interim CEO/CFO Colette Kress said the opposite is happening: token prices fell nearly 60% since May, usage accelerated, and **Hopper GPUs were recontracted at up to twice their original price under multi-year agreements**, while **B300 rental rates rose more than 60% since introduction**. If that holds beyond the best renewals, the economics of cheaper inference are flowing to whoever owns the compute (Jevons on tokens, not a squeeze on GPU-hours). That makes the multi-year residual value of a neocloud's installed base higher than the market's straight-line depreciation debate assumes. The non-consensus caveat is just as important: this is a **vendor-side, "up to" claim** with no absolute $/GPU-hour, no named counterparties and no share of the Hopper fleet that repriced. It should be read as a ceiling, not an average, until a neocloud discloses realized renewal pricing. Conviction-trigger touch (flag only, for `/sync`): any NBIS/CRWV trigger keyed to GPU pricing, utilization or residual value is *supported directionally but not evidenced* by provider data. No conviction or status change.

## Summary

The primary source is a KuCoin news flash (19 Nov 2026) that mostly relays a CoinDesk write-up, which in turn cites Wccftech's coverage of Nvidia's fiscal Q3 FY27 earnings call. Its core claim: Nvidia disclosed on the call that GPU rental prices across generations have risen because AI inference demand keeps growing. The multi-year renewal lease price for Hopper-architecture GPUs has reached up to twice the original price, and Blackwell B300 lease prices are up more than 60% since launch. Kress tied this to token deflation: AI token prices dropped nearly 60% since May, which stimulated usage and compute demand, which pushed rental prices up for all generations. She also said the compute Nvidia supplies to hyperscalers and emerging cloud providers is running at full capacity. KuCoin's own framing adds that the B300 figure had been disclosed before, so the new information is that the price rise reaches back to the previous generation (Hopper), not just the newest parts. The flash then broadens into two side threads: consumer GPU price hikes in China (Gigabyte and ASUS raising RTX 5080 cards by 1,000 yuan and RTX 5060 cards by 150 yuan for November, per Bo Ban Tang), and an FT report that Nvidia verbally asked global data-center and cloud partners to allocate at least 51% of their services to non-China customers on future contracts (existing leases unaffected). The FT also reported a B300 rack that sells for about $600,000 internationally was priced at RMB 18.5 million in China last month. KuCoin closes with a crypto-flavored line linking compute demand to token-price trends, which is not analysis and is ignored here.

Because the KuCoin flash is a thin syndicate, the second source is Wccftech's original call write-up (17 Nov 2026), which supplies the verbatim quote: "Token prices have fallen nearly 60% since May. Accelerating token usage and demand for compute. As a result, GPU rental prices are rising across generations. Hopper GPUs have recontracted at up to twice their original price under the multi-year agreements. While the B300 rates have risen more than 60% since their introduction." Wccftech frames higher rental prices as good for Nvidia because they incentivize more spending and ease fears that unused inventory depreciates in storage. It backs the claim with an August report: H100 hourly rental was touching about $3, up from $2 in January, while B200 ranged $5.50–$5.80 from about $5 earlier. Wccftech also covers the CFO commentary's supply commitments, the agentic-AI remarks (Meta's Muse agent passing 10 million setups in the US and Canada in six weeks, with Meta expanding Vera Rubin deployment), Intel CEO Lip-Bu Tan's view that agentic AI cut the GPU-to-CPU ratio to 4:1 from 8:1, and Kress's statement that guidance includes no licensed Hopper data-center products for China and Nvidia is no longer shipping them. The supply-commitment figure is internally inconsistent in Wccftech: the headline and lead say $390 billion, the body says commitments rose to $309 billion from $279 billion, "primarily related to the multi-year procurement of memory supply." The body figure is the one tied to the CFO commentary; the headline is likely a transposition. The headline Q3 numbers themselves are owned by [[Research/2026-11-19 - NVDA NBIS CRWV 000660 - Nvidia Q3 FY27 Record 115p8B Q4 Guide 130B FY28 Growth 75pct Kress Interim CEO - earnings]] and are not repeated here.

What neither source says: no absolute renewal $/hour for Hopper or B300, no date range for "original price" (a 2023 peak-era contract and a January 2026 trough-era contract would give very different denominators), no named neocloud or hyperscaler counterparty, no share of the installed base that repriced, and no tenor for the "multi-year" renewals. "Up to twice" is the maximum observed, not the mix.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Disclosure venue | Nvidia Q3 FY27 earnings call, 17 Nov 2026; interim CEO/CFO Colette Kress | [2 sources: wccftech.com, kucoin.com] |
| Token prices since May 2026 | Down nearly 60% | [1×: Kress via Wccftech] |
| Hopper multi-year renewals | Recontracted at up to 2x original price | [1×: Kress via Wccftech] |
| B300 rental rates | Up more than 60% since introduction; previously disclosed | [1×: Kress via Wccftech; KuCoin] |
| Capacity supplied to hyperscalers and neoclouds | Running at full capacity | [1×: Kress via CoinDesk/KuCoin] |
| H100 hourly rental, Jan → Aug 2026 | ~$2 → ~$3 (≈+50%) | [1×: Aug report via Wccftech] |
| B200 hourly rental, earlier → Aug 2026 | ~$5 → $5.50–$5.80 | [1×: Aug report via Wccftech] |
| Supply commitments, end Q3 FY27 | $309B from $279B, mainly multi-year memory procurement (headline says $390B; body $309B) | [1× web: wccftech.com] |
| Meta Muse agent | >10M setups in US and Canada in first six weeks; Meta expanding Vera Rubin | [1×: Kress via Wccftech] |
| GPU-to-CPU ratio (agentic) | 4:1 from 8:1 | [1×: Lip-Bu Tan via Wccftech] |
| China licensed Hopper | Not in guidance; no longer shipping | [1×: Kress via Wccftech] |
| Non-China allocation ask | ≥51% of partner services to non-China customers, future contracts only, verbal | [1×: FT via KuCoin] |
| B300 rack price | ~$600,000 internationally vs RMB 18.5M in China last month | [1×: FT via KuCoin] |
| China channel card price hikes, Nov | RTX 5080 +1,000 yuan; RTX 5060 +150 yuan (Gigabyte, ASUS) | [1×: Bo Ban Tang via KuCoin] |

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] (GPU residual value and pricing durability; the funding/collateral assumption behind the capex plan):** this **supports** the view that NBIS's installed base keeps earning after the newest generation ships, and that rising rates on multi-year renewals improve cash cover for its build-out (the Q3 $12B deals were filed in the vault as 100% prepaid). It is the first vendor statement that *previous-generation* rental prices are rising, which counters the cleanest bear case on a Full-weight holding. But it is evidence about Nvidia's view of the market, not about NBIS contracts. The 20 Nov News Brief already flags NBIS utilization, rental cash rates and contract coverage as unresolved after the Q3 print, and this note does not resolve them. The test is NBIS disclosing renewal pricing or average revenue per GPU-hour for older fleets. Second-order risk: if NBIS sells inference per token, the 60% token deflation is a margin headwind on that line even as GPU-hour prices rise; the source does not split the two. Flag only.
- **[[Theses/CRWV - CoreWeave]] (Hopper re-rental / contract roll-off risk):** the 20 Nov brief frames this as a counterexample to the Hopper re-rental bear case for CRWV, where the worry is that older-generation contracts reprice down on renewal. "Up to 2x on multi-year recontracts" points the other way. CRWV is not in the live book, so this is context. The honest read is that the claim comes from CRWV's main supplier, which has every incentive to defend residual values (Wccftech says as much: higher rents "assuage fears of unused inventory depreciating").
- **[[Theses/NVDA - Nvidia]] (demand durability / "digestion" risk; China exposure):** this **supports** demand durability. Rising rents on old and new parts mean end demand is pulling the installed base, not just Nvidia's sell-in. It also strengthens Nvidia's leverage over neoclouds: the ≥51% non-China allocation ask (FT via KuCoin) shows Nvidia setting customer-mix terms for its cloud partners, on top of Kress confirming zero licensed Hopper China shipments in guidance. The challenge to the thesis is the denominator: in Jevons terms, a 60% token-price fall that lifts compute rents is bullish only while volume growth outruns price deflation. The source gives no volume number, so that elasticity is asserted, not shown.
- **Memory sleeve ([[Theses/000660 - SK Hynix]], [[Sectors/DRAM & HBM Memory]]):** the $309B commitments, mostly multi-year memory procurement, is consistent with multi-year memory supply agreements carrying through to HBM suppliers. Low incremental signal here; the earnings note owns it.
- **[[Theses/SPCX - SpaceX]]:** not mentioned in either source. A rising-rent backdrop helps any compute-leasing revenue line, but there is no supported transmission, so it is not used as evidence.
- **Mental-model triggers (for `/sync`):** Jevons paradox (token price −60% → compute demand up → rents up), with the caveat that it is vendor-asserted; residual-value / depreciation-life debate for GPU collateral ([[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/Compute & AI Compute Accelerators]]).

## Source Excerpts

> "Token prices have fallen nearly 60% since May. Accelerating token usage and demand for compute. As a result, GPU rental prices are rising across generations. Hopper GPUs have recontracted at up to twice their original price under the multi-year agreements. While the B300 rates have risen more than 60% since their introduction." (Colette Kress, Q3 FY27 call, via Wccftech)

> "This indicates that the rise in compute rental market prices is not limited to next-generation products—previous-generation Hopper architecture products are also being affected by increased demand." (KuCoin, relaying CoinDesk)

> "This requirement, communicated verbally by NVIDIA's sales team, applies to future contracts and does not affect existing lease agreements." (KuCoin, citing the FT on the ≥51% non-China allocation ask)

> "Higher prices are beneficial to the firm as they incentivize more spending and assuage fears of unused inventory depreciating by sitting in storage spaces." (Wccftech)

Also reported by: https://www.trendforce.com/news/2026/11/19/news-nvidia-highlights-rising-gpu-rental-rates-hopper-up-to-2x-b300-up-over-60/ (same Wccftech quote plus Thailand GPU-capacity context; not used as evidence because Wccftech was the second source).
