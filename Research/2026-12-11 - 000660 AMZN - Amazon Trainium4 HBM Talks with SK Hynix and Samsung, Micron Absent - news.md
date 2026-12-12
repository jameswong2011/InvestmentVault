---
date: 2026-12-11
tags: [research, semiconductors, memory, hbm, 000660, AMZN, MU, TSM]
sector: Semiconductors
ticker: '000660'
tickers: ['000660', 'AMZN', 'MU', 'TSM']
title: 'Amazon Is in Talks With SK Hynix and Samsung for Trainium4 Memory. Where’s Micron?'
source: 'https://www.tikr.com/blog/amazon-trainium4-hbm-sk-hynix-samsung-micron'
source_type: news
publisher: TIKR.com
propagated_to: ['000660', ANT, AVGO, MRVL, MU, NVDA, TSM]
---

# Amazon Trainium4 HBM talks with SK Hynix and Samsung, Micron absent

## Thesis Delta

Consensus treats the memory cycle's late-2027/2028 HBM demand as largely a function of Nvidia's order book, and the bear case after the reported OpenAI revenue miss is that this window is where the cycle breaks. This source implies a second, independently funded demand leg for [[Theses/000660 - SK Hynix]]: Amazon, with $132B of 2025 capex, is reportedly negotiating HBM4/HBM4E supply for Trainium4, which launches in 2H27 with 2x Trainium3's memory capacity, so roughly twice the HBM per accelerator deployed. That lands right in the period bears doubt most. The offset is price, not volume. Amazon is running a two-supplier process, and Samsung has been shipping HBM4 since February, so the delta for the SK Hynix holding is "more design-in-anchored volume into 2028, with some ASP leverage shifting to the buyer." No deal is signed, so this is a directional read and does not touch any conviction trigger yet.

## Summary

Amazon disclosed, through Nafea Bshara (co-founder and vice president of Annapurna Labs, its in-house chip unit), that it is in talks with SK hynix and Samsung to supply the high-bandwidth memory for Trainium4. Bshara told The Korea Economic Daily at AWS re:Invent last week that the HBM4 and HBM4E specification had been worked out with both companies' top leadership on speed and capacity. He also reportedly said Amazon will keep fabricating the chip at TSMC. Amazon's stated targets for Trainium4 are 10x Trainium3's compute, 5x its memory bandwidth and 2x its memory capacity, with launch in the second half of 2027. TIKR stresses that no supply agreement has been signed, so these remain talks. The author's mechanical inference is that doubling memory capacity per chip roughly doubles the HBM content in every Trainium4 Amazon deploys.

The article's main argument is that hyperscaler custom silicon gives SK hynix a "second front" of HBM demand beyond Nvidia. Every hyperscaler designing its own accelerator needs HBM, and SK hynix holds the leading share: citing IDC, the company put its Q1 2026 share of HBM revenue at 56.4%. Timing matters here. Trainium4 arrives in the stretch memory bears worry about most, and that worry was renewed last week when OpenAI's revenue reportedly fell short of its own target. The author concedes that a chip Amazon is still designing cannot settle the late-cycle demand question. The point is that a buyer spending $132B a year in capex (up from $52.7B in 2023) is planning HBM purchases for those years and can afford to. The named risk for SK hynix is pricing. Amazon has two suppliers at the table, and Samsung's HBM4 shipments since February give Amazon leverage.

On Micron, the third major HBM maker, the author argues that being left out is awkward but not a reason to sell today. Micron's revenue more than tripled to $133B in the fiscal year ended August 2026, from $37.4B the year before. CEO Sanjay Mehrotra said in early December that memory supply could get even tighter in 2027 and 2028. With every HBM maker sold out, missing one customer's chip costs Micron very little now. The risk the author flags as "my read" comes later: if supply loosens in 2028, suppliers already designed into chips like Trainium4 will have orders to lean on, and Micron would have fewer of them. The article also notes the TSMC angle. Analysts expect TSMC's normalized EPS to rise to $23.42 in 2027 from $17.50 in 2026, and a Trainium4 ramp would add to the leading-edge demand behind that. Micron's December 17 report is named as the next checkpoint for how much HBM is committed for 2027 and 2028.

## Evidence

| Data point | Value | Tag |
|---|---|---|
| Trainium4 compute vs Trainium3 | 10x | [1× source: web tikr.com, citing Amazon] |
| Trainium4 memory bandwidth vs Trainium3 | 5x | [1× source: web tikr.com, citing Amazon] |
| Trainium4 memory capacity vs Trainium3 | 2x (≈2x HBM per chip, author inference) | [1× source: web tikr.com] |
| Trainium4 memory type | HBM4 / HBM4E | [1× source: web tikr.com, citing KED interview] |
| Trainium4 launch window | 2H 2027 | [1× source: web tikr.com] |
| HBM suppliers in talks | SK hynix, Samsung (Micron not named) | [1× source: web tikr.com, citing KED] |
| Supply agreement signed | No | [1× source: web tikr.com] |
| Trainium4 foundry | TSMC (reportedly retained) | [1× source: web tikr.com] |
| SK hynix HBM revenue share, Q1 2026 | 56.4% | [1× source: web tikr.com, citing SK hynix/IDC] |
| SK hynix 2026 revenue, consensus | ≈4x y/y ("nearly quadruple"), growth through 2028 | [1× source: web tikr.com consensus] |
| Samsung HBM4 shipping since | February 2026 | [1× source: web tikr.com] |
| Amazon capex, 2025 | $132B | [1× source: web tikr.com] |
| Amazon capex, 2023 | $52.7B | [1× source: web tikr.com] |
| Micron revenue, FY ended Aug 2026 | $133B | [1× source: web tikr.com] |
| Micron revenue, prior FY | $37.4B | [1× source: web tikr.com] |
| TSMC normalized EPS, 2026 → 2027 (consensus) | $17.50 → $23.42 | [1× source: web tikr.com consensus] |
| Micron next report | December 17, 2026 | [1× source: web tikr.com] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] (held, Full).** This supports the thesis's demand-durability leg, specifically the assumption that HBM demand broadens beyond Nvidia into hyperscaler ASICs and holds through 2027–2028. It mildly challenges the pricing/margin assumption, since a dual-source negotiation with a Samsung already shipping HBM4 is the standard way buyers compress HBM premiums. The honest read is that this is incremental confirmation of a known non-consensus point (custom-silicon HBM pull), not new information that changes position sizing. No signed contract, volume or price was disclosed, so it touches no conviction trigger. Flag only for `/sync`: the "HBM demand diversification beyond Nvidia" evidence line, plus a pricing-leverage watch item on Samsung HBM4 qualification at hyperscalers.
- **[[Theses/MU - Micron Technology]] (not held).** This challenges any assumption that Micron is a default third source on every major HBM program. The near-term P&L impact is negligible because supply is sold out, but it raises the 2028 design-in risk the author flags. The December 17 print is the test of committed 2027/2028 HBM volume.
- **[[Theses/TSM - Taiwan Semiconductor]].** This supports the leading-edge custom-silicon demand leg. Amazon reportedly retains TSMC for Trainium4, which removes a foundry-switch question.
- **Cross-read for the book.** The source is silent on design partners. It does not say which custom-silicon partner (if any) works on Trainium4, so nothing here should be propagated to [[Theses/MRVL - Marvell Technology]] or [[Theses/AVGO - Broadcom]] as evidence either way. [[Theses/NVDA - Nvidia]] gets a soft read only: one more hyperscaler is committing HBM wafers and capex to an in-house alternative in the 2H27 window. The demand-collapse narrative tied to OpenAI's reported revenue shortfall ([[Theses/ANT - Anthropic]] sits in the same AI-lab-spend complex) is not refuted here, just partially hedged by a cash-rich buyer planning purchases.

Mental-model triggers (for `/sync`): supplier-concentration/buyer-leverage. A dual-source negotiation shifts pricing power toward the buyer even in a tight market. Design-in lock-in: memory vendors qualified on a program carry orders through a downturn. No conviction or status change implied.

## Source Excerpts

- "Custom chips like Trainium give SK hynix a second big source of HBM demand beyond Nvidia, arriving in the late-2027 and 2028 window that memory bears most doubt about."
- "No supply agreement has been signed yet, so for now these are just talks. Still, twice the memory capacity means roughly twice the HBM on every Trainium4 Amazon deploys."
- "For SK hynix, the risk is price. Amazon is talking to two suppliers, and Samsung has been shipping HBM4 since February, which gives Amazon leverage."
- "While every HBM maker is sold out, missing one customer's chip costs Micron very little."
- "If supply loosens in 2028, the suppliers already designed into chips like Trainium4 will have orders to lean on, and Micron would have fewer of them."

Also reported by: KED Global (https://www.kedglobal.com/us/korean-chipmakers/newsView/ked202612030015), the original Bshara interview, published 2026-12-03.
