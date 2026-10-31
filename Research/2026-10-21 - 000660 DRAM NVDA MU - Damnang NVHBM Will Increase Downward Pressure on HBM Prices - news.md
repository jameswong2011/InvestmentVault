---
date: 2026-10-21
tags: [research, Semiconductors, DRAM & HBM Memory, 000660, DRAM, NVDA, MU, NVHBM]
sector: Semiconductors — DRAM & HBM Memory
ticker: 000660
source: 'https://abmedia.io/nvidia-nvhbm-will-increase-downward-pressure-on-hbm-prices'
source_type: news
propagated_to: ['000660', 'NVDA']
---

<!-- vault_filename: 2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news.md -->

# Nvidia NVHBM Will Increase Downward Pressure on HBM Prices, Damnang Warns

## Thesis Delta

Consensus prices HBM4 pricing power as a function of tightness alone: KeyBanc's doubling of HBM prices into Q1 2027 LTA renewals and Samsung's 80% booked 2027 output are read as a seller's market that lasts as long as wafers are short. Damnang's 19 October thread, which ABMedia reported on 21 October, argues the opposite mechanism. Once Nvidia standardises the NVHBM base die and interface (reportedly on TSMC 3nm) and a second and third supplier qualify with enough capacity, the HBM premium becomes contestable *even in shortage*. That caps the upside on price hikes and forces yield and cost gains to be passed through. For [[Theses/000660 - SK Hynix]] this is a pricing-power (ASP and mix) risk, not a volume risk. It also sharpens the author's own 30 August deep-dive, which had said explicitly that the shift "does not mean … prices automatically fall"; the October thread now says it will.

## Summary

ABMedia (Crumax, 21 October 2026) is a Chinese-language write-up of an X thread that Korean semiconductor analyst Damnang posted on 19 October. The lead post drew about 25k impressions. Its headline claim is that NVHBM "will ultimately increase downward pressure on HBM prices." The mechanism is substitutability. Damnang gives Nvidia two motives. The first is irritation at memory makers' recent pricing power. The second is the cost and qualification burden created by each supplier's different HBM4 base-die implementation, which made onboarding and switching vendors expensive. If Nvidia sets the base-die controller and interface to its own spec, and the reports that these base dies will be standardised on TSMC's 3nm process prove right, then the vendors' differentiation shrinks to the DRAM core dies, stacking, yield and power. In his paraphrase of Nvidia's message: "You just make the DRAM and hand it over. We'll handle the base die and put it all together."

He draws two consequences. First, yield and cost improvements stop accruing to the memory maker as margin and get competed away into lower selling prices. Second, when shortages lift prices, the increases are smaller because no single vendor holds the upper hand that one supplier has in HBM4 today. In a reply to a bullish follower he added that overall demand growth will keep pushing prices higher; his point is about *who* holds pricing power, not about the direction of the market. ABMedia reads his terse answer to Evergreen Capital, "think about the supply and demand curves", as saying that standardisation makes qualified supply more elastic and shifts bargaining leverage to the buyer. His bigger worry is reach. AWS Annapurna Labs has already announced NVHBM cooperation with Nvidia and the memory makers. If other hyperscalers adopt the same architecture for their own accelerators, Nvidia becomes the de facto HBM spec-setter across XPUs and could resell NVHBM priced around its NVLink specification.

The article frames Evergreen Capital's rebuttal as a difference of perspective. Evergreen argues NVHBM is an incremental, architecturally sensible innovation that makes the package more efficient and benefits both sides. Damnang is talking about how value is split, not system efficiency, and something that is technically win-win does not guarantee memory makers keep their margins. Other replies in the thread push back harder. One says NVHBM still consumes about 3× the DRAM wafers per bit and that demand is outgrowing XPUs. Another says the three majors are standardising among themselves and there are many other buyers. A third says Google and Meta are unlikely to adopt NVHBM. Damnang conceded the last one was plausible, but asked "what if the price and performance make it something they have no choice but to use?"

The prescriptions are vendor-specific. Samsung has to prove that Samsung Foundry base dies beat TSMC's on both performance and cost. He thinks that will be hard, but sees an opening if TSMC's base-die capacity cannot keep up with demand. SK hynix should broaden its base-die sourcing to alternative foundries such as Intel, and must own its design IP and products it can sell to customers other than Nvidia. He closes with an anecdote. A few months ago, an executive at a major memory company told him the answer was to follow whatever the customer wanted, which he calls the old subordinate-supplier mindset. If makers keep thinking "we're making plenty of money right now, so why go to all that trouble?", he says he will sell and short his memory stocks. In Korean-language replies he cited SK hynix's MARS and Samsung's zHBM as signs that the vendors are looking for breakthroughs, and offered three reasons the market has not reacted: demand is strong enough that nobody worries, vendors disagree on how HBM should be priced, or there is a fatalistic "Nvidia does it, what can you do."

## Evidence

| Item | Figure / claim | Provenance |
|---|---|---|
| Thread date | Lead post 19 Oct 2026 18:11 UTC (20 Oct 05:11 AEDT) | [web: x.com/damnang2] |
| Article date | ABMedia, 21 Oct 2026 08:02 UTC (19:02 AEDT) | [web: abmedia.io] |
| Thread reach | ~24.9k impressions, 134 likes, 27 replies, 15 reposts, 53 bookmarks at read time | [1×: X API, 23 Oct] |
| NVHBM base-die process | "Reports" of standardisation on **TSMC 3nm** (not an Nvidia disclosure) | [2 sources: x.com/damnang2, abmedia.io] |
| Samsung base-die sourcing | Reportedly turning to TSMC 3nm for NVHBM base dies, dropping turnkey model (headline/teaser only) | [1×: digitimes.com, 22 Oct] |
| Nvidia motive #1 | Dissatisfaction with memory makers' pricing power | [1×: Damnang opinion] |
| Nvidia motive #2 | Supplier-to-supplier HBM4 base-die performance gaps and qualification burden | [1×: Damnang opinion] |
| Consequence A | Yield/cost gains passed through as lower ASPs | [1×: Damnang opinion] |
| Consequence B | Shortage-driven price increases capped; no single vendor keeps HBM4-style upper hand | [1×: Damnang opinion] |
| Hyperscaler adoption | AWS Annapurna Labs has announced NVHBM cooperation | [web: abmedia.io; vault prior 2026-08-28] |
| Samsung counter | Samsung Foundry base die must beat TSMC on perf and cost; opening if TSMC base-die capacity binds | [1×: Damnang] |
| SK hynix counter | Alternative foundry (e.g. Intel) for base die; own design IP and saleable products | [1×: Damnang] |
| Rebuttal (reply) | NVHBM uses ~**3×** DRAM wafers per bit vs commodity; demand outgrowing XPUs | [1×: @Steve_4_SI, unverified] |
| Rebuttal (reply) | Google / Meta unlikely to adopt NVHBM | [1×: @kijju81 opinion] |
| Vault baseline: HBM price path | KeyBanc: HBM prices to double in Q1 2027 on LTA renewals | [vault: 2026-10-19 note] |
| Vault baseline: Samsung booking | KB: ~80% of Samsung 2027 memory output booked | [vault: 2026-10-20 note] |
| SK hynix position | Holding, High weight (10–25%); last ₩1,681,000 in Live Portfolio table | [FMP via Live Portfolio] |

Vault links: [[Theses/000660 - SK Hynix]] (primary), [[Sectors/DRAM & HBM Memory]] (DRAM ETF sleeve), [[Theses/NVDA - Nvidia]], [[Theses/MU - Micron Technology]], [[Theses/TSM - Taiwan Semiconductor]], [[Theses/INTC - Intel]], [[Sectors/Custom Silicon & Networking Semiconductors]]. Prior notes: [[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]] (the TSMC 3nm base-die report this thread reacts to), [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]] (same author's design-value framing), [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]], [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]], [[Research/2026-10-04 - 000660 DRAM - Micron NVHBM TSMC Foundry Base Die - news]], [[Research/2026-10-21 - 000660 DRAM NVDA - Samsung Narrows SK Hynix HBM Lead as HBM4 Delays Cut Q3 Consensus - news]], [[Research/2026-10-19 - 000660 DRAM NVDA SNDK 285A - KeyBanc HBM Prices to Double in Q1 2027 on LTA Renewals - news]].

## Contradiction Check

**Challenges [[Theses/000660 - SK Hynix]] on the HBM pricing-power leg** (the HBM-price side of the LOW conviction trigger and the moat argument that SK hynix's base-die and packaging know-how makes it hard to replace at Nvidia). The 18 October note logged the TSMC 3nm base-die report mainly as a Samsung catch-up story. Damnang's reading is that the same fact erodes the *incumbent's* premium, because a common Nvidia-defined base die lowers the switching cost that protects whichever vendor leads, and right now that is SK hynix on HBM3E and early HBM4. It fits the 21 October Samsung-narrows-the-lead note: if Samsung's qualification problem was partly a base-die problem, moving the base die to TSMC on Nvidia's spec takes away SK hynix's lead faster than a DRAM-core gap would. This is a touch on the trigger's spirit, not on its observable. No HBM contract price, LTA term or share figure has moved, so no trigger fires and conviction and status stay unchanged.

**Partly self-contradicting relative to the source's own prior.** The 30 August deep-dive said NVHBM "does not mean … prices automatically fall" and that capacity, yield, speed, power and thermal differences remain real. The October thread drops that qualifier for a firmer bear call, while saying in replies that overall demand keeps pushing prices up and that his strongest case is "an extreme hypothetical". The honest read is a shift of share in the *price-setting* function from vendor to Nvidia over HBM4E/HBM5 contract cycles. It is not a near-term ASP cut, and it does not conflict with KeyBanc's Q1 2027 doubling, which is a tightness print.

**Supports [[Theses/NVDA - Nvidia]]** on platform control (Value Layer Monopoly lens): Nvidia is pulling the memory interface inside its own spec, alongside NVLink Fusion. **Neutral to mildly positive for [[Theses/TSM - Taiwan Semiconductor]]** (incremental 3nm base-die logic demand), and an optional angle for [[Theses/INTC - Intel]] foundry if SK hynix dual-sources. Mental-model triggers: tech-curve vs bargaining-power (supplier power erodes when a buyer standardises the interface), and conflating cycle with structure (HBM tightness is cyclical, base-die control is structural). What would confirm: a named NVHBM qualification at a second vendor, TSMC disclosing 3nm base-die capacity, or an AWS or other hyperscaler SKU on NVHBM. What would refute: HBM4/4E LTAs that keep take-or-pay floors with vendor-specific base dies on shipping Rubin cubes. Caveats: the source is one analyst's opinion relayed through a crypto-and-tech outlet, the TSMC 3nm standardisation is itself a "report", and the DIGITIMES corroboration is a headline only. Action for `$sync`: Log entry on 000660 (pricing-power risk) and NVDA (platform control), sector Recent Research on DRAM & HBM Memory; no conviction or status change.

## Source Excerpts

> "NVHBM will ultimately increase downward pressure on HBM prices." (Damnang, 19 October)

> "Once alternative suppliers have passed qualification and secured sufficient capacity, NVIDIA can shift orders more easily. Memory companies will have to compete on price to win those orders."

> "Even when shortages push prices up, the size of those increases could be constrained. After all, one particular memory supplier would no longer enjoy the upper hand in the way it does with HBM4 today."

> "I share your bullish view on memory. Overall demand will naturally continue to grow, pushing prices higher. But my point is about pricing power."

> "If memory companies remain stuck in the naive mindset of 'We're making plenty of money right now, so why go to all that trouble?' I will dump all my memory stocks and short them."

Also reported by: https://x.com/damnang2/status/2112245369312874509 (primary thread, quotes above), https://www.digitimes.com/news/a20261021PD243/samsung-hbm-nvidia-tsmc-design.html (headline and teaser only; no figures used).
