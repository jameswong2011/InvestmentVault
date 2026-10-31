---
date: 2026-10-20
tags: [research, Semiconductors, Neoclouds & GPU-as-a-Service, Data Center Power & Cooling, NVDA, NBIS, AMZN]
sector: Neoclouds & GPU-as-a-Service
ticker: NVDA
source: 'https://www.businessinsider.com/amazon-nvidia-ai-gpu-data-centers-power-shortages-2026-10'
source_type: news
propagated_to: ['NVDA', 'NBIS']
---

<!-- vault_filename: 2026-10-20 - NVDA NBIS - AWS Early Rack Receipt Buys GB300 Racks Then Waits for Power - news.md -->

# Amazon Buys Nvidia Racks That Wait in Warehouses as Data Centers Face Power Shortages

## Thesis Delta

Consensus reads hyperscaler capex as a single number that converts into Nvidia revenue and then, a quarter or two later, into cloud revenue; this Business Insider scoop (20 October 2026, Eugene Kim) shows the two conversions have come apart at AWS. Nvidia gets paid earlier, because AWS now takes ownership of GB300 racks upstream of the data centre under an 'Early Rack Receipt' process (≈$5B received, ≈$3B more per month 'for the foreseeable future'), while AWS's own revenue is gated later, because some sites have floor space but no power and finished racks are staged in intermediary warehouses. For [[Theses/NVDA - Nvidia]] that is a demand-pull-forward that is robust to power delays at the buyer, but it also means some of Nvidia's GB300 shipments are now inventory on a customer's balance sheet rather than running capacity, which is the kind of channel stuffing-by-the-customer that reverses if the buyer's cash or credit tightens. For [[Theses/NBIS - Nebius Group]] (Full) it is a direct read on the book's energised-MW-versus-contracted-GW priority: if the largest, best-capitalised cloud cannot match rack arrivals to commissioned power, the market's habit of valuing neoclouds on contracted GW or GPU count overstates near-term revenue for anyone without power already live, and it raises the relative value of NBIS capacity that is genuinely energised. Conviction-trigger touch: none directly (no NBIS-disclosed MW, cash rate or contract; no Nvidia guide); flag only, conviction and status unchanged.

## Summary

The article's core claim, sourced to August internal emails reviewed by Business Insider, is a change in when AWS takes ownership of Nvidia hardware. Previously AWS took ownership of a finished rack only on delivery to a data centre; under the new Early Rack Receipt process it can pay for and record certain racks earlier in the supply chain. AWS expected to receive roughly $5 billion of Nvidia GB300 server racks at US facilities before final deployment, and one email projected roughly $3 billion more GB300 racks each month 'for the foreseeable future'. People familiar with the effort said some AWS sites had room for more racks but not enough available power to switch them on, so finished equipment was staged at intermediary warehouses until the facilities were ready, and at least one AWS team lacked 'a clear forecasted path' for getting incoming racks into data centres at the time.

The mechanism BI proposes is a deliberate trade-off. Securing scarce GPU racks before competitors do is worth more to AWS than the cost of holding hardware that cannot yet earn revenue, but early ownership ties up billions in equipment before it generates cloud revenue. The piece places this inside the 'dark GPUs' phenomenon, chips and servers bought but idle because of power supply (or, in a second usage, because of system-design flaws that leave plugged-in gear under-utilised), and links it to mounting financial pressure on large data-centre projects: money must be spent upfront on Nvidia GPUs and other components, and while debt can fill the gap, lenders have lately become less willing to fund some of these projects.

BI frames the programme as one piece of Amazon's broader AI buildout that is pressuring cash flow, citing its own scoop earlier the same week: Amazon expects roughly $220 billion of 2026 capex, more than any Big Tech peer, and its free cash flow turned negative last quarter for the first time since 2023 and could stay negative for a while. Amazon's rebuttal is narrow: a spokesperson said staging finished hardware near deployment sites so it can be installed once capacity is available is 'best business practice', that Amazon has long-established systems for tracking infrastructure assets, and disputed that the broader company lacked a path for getting racks into data centres. The rebuttal does not deny the Early Rack Receipt process, the $5 billion or $3 billion-a-month figures, or that some sites lack power. The article closes on Andy Jassy's prior claims of a 'clear line of sight' to returns and the shareholder-letter line that Amazon liked the results of the first AWS growth wave and expects to feel the same about this one.

Scope limits matter for how far we push this. The figures are from August emails, so they describe a plan two months old, not a measured Q3 outcome; the article does not quantify how many racks sit dark, for how long, at which sites, or how many MW are missing; it does not say whether the change is an accounting recognition point, a payment-timing change, or both; and it gives no GB300 unit count or price per rack. Everything below that converts dollars into racks or MW is our estimate, not BI's.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| GB300 racks received under Early Rack Receipt (US, pre-deployment) | ≈$5B | [1×: businessinsider.com, Aug internal emails] |
| Projected further GB300 rack intake | ≈$3B per month 'for the foreseeable future' | [1×: businessinsider.com, internal email] |
| Annualised run-rate implied | ≈$36B/yr | [est.: $3B × 12] |
| Share of Amazon 2026 capex | ≈16% of ≈$220B | [est.: $36B / $220B] |
| Amazon 2026 capex | ≈$220B, largest among Big Tech | [web: businessinsider.com] |
| Amazon free cash flow | Negative last quarter, first time since 2023 | [web: businessinsider.com] |
| Prior ownership point | On delivery to data centre | [1×: businessinsider.com, internal documents] |
| New ownership point | Earlier in supply chain (pay for and record) | [1×: businessinsider.com] |
| Racks staged | Intermediary warehouses; site has space, not power | [1×: businessinsider.com, people familiar] |
| Deployment planning gap | At least one team without 'a clear forecasted path' | [1×: businessinsider.com, email] |
| Implied rack count in the $5B | ≈1,300–1,700 GB300 NVL72 racks at an assumed ≈$3–4M per rack | [est.] |
| Implied monthly power need for $3B intake | ≈110–150 MW of IT load per month at ≈800–1,000 racks × ≈130–150 kW | [est.] |
| Amazon response | Staging is 'best business practice'; disputes no path for racks | [web: businessinsider.com] |

The two estimate rows are the bridge to the book's unit of account. At our assumptions, $3 billion a month of GB300 racks needs on the order of 1.3–1.8 GW of new energised IT load per year at AWS alone just to stop the warehouse from growing, which is why the power gate, not Nvidia supply or AWS appetite, is the binding constraint the article describes.

Vault links: [[Theses/NVDA - Nvidia]], [[Theses/NBIS - Nebius Group]], [[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/Data Center Power & Cooling]]. Prior related notes: [[Research/2026-10-18 - NBIS NVDA CRWV - Microsoft Cancels Nscale Loughton on UK Grid Delay IPO Risk - news]] (same power-gate mechanism, buyer walking instead of staging), [[Research/2026-10-04 - NVDA NBIS - Amazon GPU Rental Hike 8B Leaseback - news]] (Amazon's earlier balance-sheet move on GPUs), [[Research/2026-10-17 - NBIS NVDA CRWV - CoreWeave 15pct Bond Yield Is the AI Credit Tell - news]] (the credit channel BI alludes to), [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]], [[Research/2026-10-08 - NBIS SPCX NVDA - HB Capital Hyperscaler Capex Exceeds Cash Flow Q3 2026 - deep-dive]], [[Research/2026-10-19 - NBIS NVDA 000660 SPCX - SemiAnalysis Datacenters 2027 Year of Acceleration 50GW - deep-dive]], [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]].

## Contradiction Check

**Supports the NBIS energised-MW priority, and sharpens it, on** [[Theses/NBIS - Nebius Group]]. The 18 October Loughton note showed a hyperscaler walking from a neocloud site when grid power slipped; this story shows the same constraint inside a hyperscaler's own estate, where the response is to keep buying and warehouse the output. Together they say the scarce asset is commissioned power, not GPUs or contracts, which favours NBIS to the extent its capacity is live and argues against crediting contracted GW that is not yet energised. It also cuts the other way: a hyperscaler with dark racks of its own has less reason to rent neocloud capacity at premium cash rates once its sites energise, so a wave of AWS power coming online in 2027 is a pricing risk to neocloud renewals. That inference is ours, not BI's, and needs AWS energisation data to test. For the November Q3 print, the variables to read are energised MW versus contracted MW, any customer prepay against capacity not yet powered, and whether Nebius itself stages hardware ahead of power.

**Mixed for** [[Theses/NVDA - Nvidia]] **on the demand-durability leg.** It supports GB300 demand being supply-gated rather than demand-gated: AWS is accepting hardware before it can use it, at a stated ≈$3B a month. It challenges the clean read of Nvidia data-centre revenue as deployed compute. Revenue recognised on racks that sit in warehouses is real cash to Nvidia, but it adds an unmeasured buffer of customer-held inventory between Nvidia shipments and end usage, and that buffer is exactly what compresses orders if hyperscaler free cash flow stays negative and financing tightens (BI notes Amazon FCF already turned negative; the CoreWeave note shows the credit market charging distressed yields). It also front-loads GB300 into AWS just as Vera Rubin ramps, so racks staged for months risk energising into a fleet already a generation behind, which bears on the useful-life argument in the vault's Rubin economics notes. Mental-model touch: buyer behaviour during scarcity (hoarding ahead of a bottleneck inflates apparent demand) and the cycle-versus-structural distinction; the source supports scarcity as the cause, not an AWS demand error.

**Low signal on Amazon's own return case.** Jassy's 'clear line of sight' quote is restated, not new, and Amazon's denial is limited to the broader company having a deployment path. No figure in the article is contested by Amazon. Caveats: single-outlet scoop on internal emails from August; no rack count, MW, dark-rack duration or site named; dollar-to-MW conversions above are estimates. Action for `$sync`: Log on NBIS (energised-MW priority, supporting evidence plus the renewal-pricing caveat) and NVDA (demand pull-forward plus customer-inventory buffer), Recent Research on Neoclouds & GPU-as-a-Service and Data Center Power & Cooling; no conviction or status change.

## Source Excerpts

> "Under a new Early Rack Receipt process, AWS expected to receive roughly $5 billion in Nvidia's GB300 server racks at US facilities before final deployment, according to August internal emails reviewed by Business Insider."

> "The company projected roughly $3 billion more in GB300 racks each month 'for the foreseeable future,' one of the emails said."

> "Some AWS sites had room for more racks but not enough available power to turn them on, people familiar with the effort said, leaving finished equipment to be staged at intermediary warehouses until the facilities were ready."

> "Previously, AWS took ownership of a finished rack only upon delivery to a data center, according to internal documents. Under the new approach, it can pay for and record certain racks earlier in the supply chain."

> "Debt financing can fill in the gaps, but the market has become less willing to lend against some of these projects lately."
