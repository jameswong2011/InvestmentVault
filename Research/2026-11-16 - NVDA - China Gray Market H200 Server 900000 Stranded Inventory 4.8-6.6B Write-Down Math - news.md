---
date: 2026-11-16
tags: [research, semiconductors, NVDA, china-export, inventory]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://wccftech.com/china-gray-market-prices-nvidia-8-gpu-h200-server-900000-600k-stranded-warehouses/'
source_type: news
propagated_to: [NVDA]
---

<!-- vault_filename: 2026-11-16 - NVDA - China Gray Market H200 Server 900000 Stranded Inventory 4.8-6.6B Write-Down Math - news.md -->

# China gray market prices Nvidia H200 server near $900k with 600k stranded in warehouses

## Thesis Delta

The 2026-11-08 vault read ([[Research/2026-11-08 - NVDA - China Stalls H200 Imports 600000 Chips in Hong Kong - news]]) already established the physical facts: ~600,000 H200s sit in Hong Kong, Beijing is drip-feeding ~10,000 units to a few internet majors, and an 8-GPU H200 server fetches more than 6 million yuan on the mainland, about triple a year earlier. Consensus treats that pile as free optionality, because the Q3 FY2027 guide already excludes China DC compute: if Beijing relents, it's upside, and if not, nothing is lost. This 16 November Wccftech piece adds a balance-sheet frame that challenges the "nothing lost" half. It says Nvidia recorded a **~$400 million loss in 1H FY2027 tied to excess H200 inventory and purchase commitments**. It also costs the 600,000 units at **$8,000–11,000 each, giving $4.8–6.6 billion of book value**, so the charge taken so far covers only **~6–8%** of the exposure. If even part of that pile is still on Nvidia's books or under its purchase commitments, the China tail is a potential write-down and gross-margin hit, not a zero-cost call option. For the Medium sleeve in [[Theses/NVDA - Nvidia]], this is a falsifiable question for the FQ3 FY27 print (inventory and purchase-obligation lines plus any H200 charge). It is not a conviction change. The core figures are thinly sourced, and ownership of the stranded units is unproven (see Contradiction Check). Conviction and status are unchanged.

## Summary

Wccftech (Omar Sohail, published 16 November 2026, 12:04pm EST) restates that about 600,000 Nvidia H200 chips were still stranded in Hong Kong warehouses as of early November 2026, waiting for clearance into mainland China. It ties the import freeze to a roughly threefold gray-market premium on Nvidia AI GPUs [web: wccftech.com]. The article opens by linking the escalation to "Jensen's admission of having an affair with alleged Chinese spy Alice Huang". The vault already tracks that backdrop in [[Research/2026-11-11 - NVDA - Alice Huang 7.5B Nvidia GPU Imports 240000 Banned Chips China Megaspeed Century Litong - news]] and [[Research/2026-11-12 - NVDA - Nvidia Confirms Jensen Huang Resigned Colette Kress Interim CEO - news]]. Here it is scene-setting, not new evidence. The US side is framed as permissive: Washington allows H200 exports because it "helps pocket that 25 percent tariff cut", which matches the thesis's 25% tariff / 50% volume-cap frame. Beijing is the binding gate because it has withheld approval for large-scale imports [web: wccftech.com].

The channel detail comes from a single X account, @tuolaji2024. It says ByteDance and Tencent have received only small batches, that even their RTX PRO 5500 orders are not yet fulfilled, and that each company has received about 10,000 units [web: wccftech.com citing 1×: @tuolaji2024 on X]. The sentence is ambiguous: it does not say whether the ~10,000 is H200s (which would match the Reuters figure in the 11-08 note) or RTX PRO 5500s. The new claim is the second one. The export-compliant RTX PRO 5500 workaround, which Reuters sized at more than 3 million units and more than $35B list in October, also appears to be stuck behind Beijing's approvals. If true, that weakens the idea that the compliant SKU is a frictionless substitute revenue line. The author argues the CUDA moat explains the waiting: ByteDance, Tencent, Alibaba and others will wait months for Nvidia shipments rather than deploy local alternatives. Meanwhile, gray-market operators sell 8-GPU H200 servers at about 6 million yuan, which Wccftech converts to roughly $900,000, three times the year-earlier price [web: wccftech.com]. The 6 million yuan figure is the same Reuters end-October datapoint already in the vault. At a ~7.1 CNY/USD rate, 6 million yuan is closer to ~$845k [est.], so the "$900,000" headline rounds up.

The material addition is the inventory-exposure arithmetic. Wccftech says Nvidia "could face up to $6.6 billion in write-down risk". It says the company booked a $400 million loss in the first half of fiscal 2027 tied to excess H200 inventory and purchase commitments, and it notes that actual GPU shipments into China are under 1% of data-centre revenue [web: wccftech.com]. The unit economics behind the range: an H200 sells for $30,000–35,000 at gross margins of about 73–75%. Baseline production cost per chip is $7,500–9,450, rising to an estimated $8,000–11,000 after HBM3E price increases across 2025–2026. Multiplying that cost by 600,000 units gives $4.8–6.6 billion of book value, and the $400 million already taken covers only 6–8% [web: wccftech.com]. The arithmetic is internally consistent: 600k × $8k = $4.8B, 600k × $11k = $6.6B, and $0.4B ÷ $4.8–6.6B ≈ 8.3–6.1% [est.]. The article gives no source for the $400 million figure, the cost per chip, or the assumption that all 600,000 units are Nvidia-owned inventory.

That ownership assumption carries the whole $4.8–6.6B framing, and the article never examines it. Chips already exported to Hong Kong would normally have been sold to customers or distributors. In that case the risk shows up as order cancellations, returns, receivable stress or distributor-level losses, and only partly, through purchase commitments for undelivered supply, as Nvidia inventory. The figure is better read as an upper bound on gross exposure if the full pile came back to Nvidia than as a write-down estimate. Two details do cut against the "free option" view, though: the H200-specific charge already taken, and the HBM3E-driven rise in unit cost. They suggest the China tail has a real cost line attached even with China excluded from guidance. The HBM3E point is also weak colour for [[Theses/000660 - SK Hynix]]: memory price increases are big enough to move H200 bill-of-materials cost by about $500–1,550 per unit [est.].

## Evidence

### Gray-market pricing and channel (new vs 2026-11-08 marked)

| Item | Fact | Tag |
|---|---|---|
| H200 stranded in Hong Kong | ~600,000 units as of early Nov 2026 (already in vault) | [web: wccftech.com] |
| Gray-market premium | ~3× on Nvidia AI GPUs vs a year ago (already in vault via Reuters) | [web: wccftech.com] |
| 8-GPU H200 server price | ~6M yuan ≈ "$900,000" per Wccftech; ~$845k at 7.1 CNY/USD | [web: wccftech.com]; [est.] |
| US export economics | US takes a 25% cut on permitted H200 exports | [web: wccftech.com] |
| ByteDance / Tencent receipts | Small batches only, ~10,000 units each (SKU ambiguous) | [1×: @tuolaji2024 via wccftech.com] |
| RTX PRO 5500 orders | "Yet to be fulfilled" for ByteDance / Tencent (NEW) | [1×: @tuolaji2024 via wccftech.com] |
| China share of shipments | Actual GPU shipments into China <1% of DC revenue | [web: wccftech.com] |

### Inventory exposure math (NEW)

| Item | Fact | Tag |
|---|---|---|
| Charge taken | ~$400M loss in 1H FY2027 on excess H200 inventory + purchase commitments | [1×: wccftech.com, unsourced] |
| H200 selling price | $30,000–35,000 per unit | [web: wccftech.com] |
| H200 gross margin | ~73–75% | [web: wccftech.com] |
| Baseline unit cost | $7,500–9,450 | [1×: wccftech.com] |
| Unit cost incl. HBM3E increases (2025–26) | ~$8,000–11,000 | [1×: wccftech.com] |
| Book value of 600k units | $4.8–6.6B | [web: wccftech.com]; arithmetic checks [est.] |
| Charge coverage | $0.4B ÷ $4.8–6.6B ≈ 6–8% | [web: wccftech.com]; [est.] |
| Headline write-down risk | Up to $6.6B | [web: wccftech.com] |
| HBM3E cost uplift per H200 | ~$500–1,550 (implied from ranges) | [est.] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Key Metrics "Q3 FY2027 Guidance $108.0B ± 2% — No China DC compute in outlook" and §Risks #5 China export uncertainty ("$4.5B charge already taken"):** this challenges the comfort that excluding China from guidance means zero downside. The thesis records the older $4.5B H20 charge but no H200-specific charge. Wccftech's ~$400M 1H FY27 H200 inventory and purchase-commitment loss, if accurate, shows the H200 China tail already hitting the P&L, with a stated $4.8–6.6B gross ceiling. Falsifier: the FQ3 FY27 10-Q and call (17 Nov US time) on inventory, purchase obligations and any further H200 provision. If there's no incremental charge and inventory isn't building, the $6.6B headline is a non-owned-units artefact.
- **§Mental Models (">2M latent H200 orders = unpriced optionality") and the 11-08 note's "physically stranded inventory" reframing:** partly supports both. The demand side (CUDA lock-in, months-long waits, 3× gray-market premium) argues the option is real. The supply side argues it decays: HBM3E cost inflation raises the carrying cost, and the possibly unfulfilled RTX PRO 5500 orders suggest Beijing is gating the compliant SKU too, not just the H200. That is a new challenge to the RTX PRO 5500 substitute line in [[Research/2026-09-30 - NVDA - RTX PRO 5500 China Export Prospects - news]].
- **Ownership caveat (does not support the headline):** the $4.8–6.6B assumes Nvidia still owns all 600,000 units. Neither this article nor the 11-08 Reuters-based note shows that. Treat it as an upper bound, not a base case.
- **Honest read:** medium-to-low signal. The pricing and stockpile facts duplicate 11-08. The new parts are a thinly sourced charge figure, a cost-per-unit estimate, and a single-X-account channel claim. Nothing here fires a conviction trigger (the thesis has no `## Conviction Triggers` section), and nothing changes Medium sizing, conviction or status.

## Source Excerpts

> "The government's decision to restrict imports has made gray market operators walk happily to the bank as 8-GPU H200 server prices have soared to around 6 million yuan, or roughly $900,000, making it three times the price from a year ago." [web: wccftech.com]

> "The latest details shared by @tuolaji2024 on X reveal that technology titans like ByteDance and Tencent have only received small batches, with even their RTX PRO 5500 orders yet to be fulfilled, with each company receiving approximately 10,000 units." [web: wccftech.com]

> "Additionally, the GPU manufacturer's balance sheet will be adversely affected, with the company recording a $400 million loss in the first half of fiscal 2027 tied to excess H200 inventory and purchase commitments, since actual GPU shipments into China account for less than 1 percent of the company's data center revenue." [web: wccftech.com]

> "A single H200 unit carrying a market price of $30,000 to $35,000 brings gross margins of around 73 to 75 percent, given that the baseline production cost per chip sits around $7,500 to $9,450, rising to an estimated $8,000 to $11,000 after factoring in HBM3E memory price increases across 2025 and 2026. Looking at these metrics, the book value of 600,000 H200 units represents between $4.8 billion and $6.6 billion." [web: wccftech.com]

> "Since the $400 million charge already taken covers only 6 to 8 percent of that total, NVIDIA could face substantial additional inventory write-downs if Beijing's import restrictions persist." [web: wccftech.com]
