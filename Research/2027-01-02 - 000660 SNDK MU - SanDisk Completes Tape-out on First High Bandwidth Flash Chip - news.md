---
date: 2027-01-02
tags: [research, semiconductors, DRAM, HBM, memory, NAND, HBF, '000660', SNDK, MU]
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://theinference.org/article/sandisk-tapes-out-its-first-high-bandwidth-flash-chip-512gb-samples-2027'
source_type: news
propagated_to: ['000660', SNDK, MU, MRVL]
---

# SanDisk completes tape-out on its first High Bandwidth Flash chip

*The Inference, Vincent Jiang, 2 January 2027 at 01:21 AEDT (1 January 2027 in the US), an aggregation of earlier reports, principally NewDaily Global of 28 December 2026. Primary holding: [[Theses/000660 - SK Hynix]] (Full in [[Live Portfolio]]).*

## Thesis Delta

Consensus assumes that SK Hynix's role as co-author of the High Bandwidth Flash (HBF) standard makes flash moving into inference a net benefit to it → this source implies that an early standard gives SK Hynix a chance to retain some of the bytes while buyers gain leverage over HBM prices before HBF reaches volume in 2028. We keep HBF at zero separate value and treat it as a further outside option for customers negotiating unreserved memory.

**Conviction-trigger touches (flag only):** [[Theses/000660 - SK Hynix#Conviction Triggers|SK Hynix Conviction Triggers]] are untouched. HBM4E being in mass production ahead of schedule does not establish sole-source qualification, the Hanwha hybrid bonder is not the BESI Kinex 16-high qualification, and the article reports no realised HBM price decline or hybrid-bonding yield. Counterpoint's shipment forecast is already under §Risks and is not the revenue-share reading used by the forward review test on trailing Samsung. No trigger is met, and we propose no change to conviction or status.

## Summary

The Inference reports that SanDisk has finished the design of its first HBF product and handed it to a factory. Samples are targeted for 2027 and mass production for 2028. HBF stacks NAND flash in the way high-bandwidth memory stacks DRAM, and the article presents it as a cheaper place to keep the context used during AI inference at a time when HBM is sold out for 2027. Its investment conclusion is that the change favours co-developer SK Hynix and bonding-tool maker Hanmi Semiconductor, and puts the most pressure on Micron, which it describes as having no flash hedge.

The demand argument rests on a shared standard and on customers that want more capacity without paying for every property of HBM. SK Hynix and SanDisk published the first specification through the Open Compute Project in August 2026, with Google and Tenstorrent participating in technology validation. Tenstorrent is an example of a designer whose accelerator uses no HBM at all. SanDisk's chief executive argues that flash density makes it good enough for some inference work even without every attribute of HBM. It cites SanDisk's recent revenue growth and the data-centre share of flash demand as evidence of present demand, although neither measures demand for HBF itself.

The manufacturing constraint is bonding: NAND tolerates less heat and pressure than DRAM, and hybrid-bonding yields are unproven at mass-production scale. The article also records the defence of incumbent HBM: HBF is pitched as a complement, and Samsung may add DRAM capacity that pressures Micron before HBF reaches volume. It places the competitive effect at the 2028 HBM contract round, after customers evaluate 2027 samples. It gives no HBF pricing, measured latency, endurance, yields or named production customer.

The vault already recorded a SanDisk first HBF die tape-out in [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]], which reported the same 2027 sample target. This article does not date the tape-out or say whether it refers to a separate product milestone. We therefore do not count it as independent new evidence unless SK Hynix or SanDisk confirms a later step; the useful content here is the late-December market and equipment context.

## Evidence

### Reported by the source

| Item | Figure | Provenance |
|---|---|---|
| Timeline | Tape-out completed; samples targeted for 2027; mass production for 2028 | [1×: NewDaily Global via theinference.org] |
| Standard specification | Up to 512GB and 3TB/s; published by SK Hynix and SanDisk on 3 August 2026, six months after consortium work began | [web: theinference.org, citing SanDisk and SK hynix release] |
| Tenstorrent | Blackhole uses local SRAM and GDDR6 with no HBM; raised $1.5 billion in October 2026 | [1×: Tom's Hardware; Live Trading News, via theinference.org] |
| SanDisk CEO density claim, December 2026 UBS conference | Flash described as 10x more dense than HBM | [1×: Yahoo Finance via theinference.org] |
| SanDisk fiscal Q1 2027 revenue (quarter ended 2 October 2026) | $11.03 billion, +378% YoY; $1.90 billion in calendar Q2 2025; $1.67 billion in calendar Q4 2023 | [filing] via [web: theinference.org, citing SanDisk SEC filings] |
| Memory market size | $230 billion in 2025 to just over $1 trillion in 2026, most of the increase from price | [1×: Live Trading News via theinference.org] |
| SK Hynix customer agreements | 14 customers; more than half of capacity for 2027 and 2028 | [1×: Live Trading News via theinference.org] |
| Samsung and Micron 2027 supply | Samsung has sold all HBM it will make in 2027; Micron's 2027 supply sold out, with prices and volumes final; article also says every 2027 HBM wafer is spoken for | [web: theinference.org, citing Live Trading News and Yahoo Finance] |
| Counterpoint forecast, 2027 HBM shipment share | Samsung 40%, SK Hynix 37%, Micron 23%; share of shipments, excluding price | [1×: Counterpoint via theinference.org] |
| Hanmi Semiconductor | Industry observers see it furthest ahead on HBF bonding tools; first equipment prepared for H2 2026; Q3 operating margin 50.2% | [1×: NewDaily Global via theinference.org] |
| Hanwha Semitech | SHB2 Nano hybrid bonder delivered to an SK Hynix production line in April 2026; evaluations not yet formal orders; equipment 18% of H1 revenue | [1×: NewDaily Global via theinference.org] |
| SK Hynix DRAM alternatives | 32GB HBM4E in mass production ahead of schedule; prototype stacking DRAM directly on processors targeted for 2027 | [web: theinference.org, citing Semiconductor Engineering] |
| Bernstein price view | NAND and DRAM prices peaking within six to twelve months | [1×: Bernstein via theinference.org] |
| Custom versus merchant accelerators | Google expects its accelerator output at contract chipmakers to roughly match Nvidia's in 2027 | [1×: Semiconductor Engineering via theinference.org] |

### Comparison with prior vault evidence

| Comparison | Figure | Provenance |
|---|---|---|
| Counterpoint HBM shipment share, 2026E to 2027 | SK Hynix 46% to 37% (−9 points); Samsung 31% to 40% (+9 points) | [web: counterpointresearch.com], via [[Theses/000660 - SK Hynix]] §Risks |
| SK Hynix revenue share, Q3 2026 | 19% of NAND revenue including Solidigm versus 29% of DRAM | [1×: Counterpoint via finance.biggo.com] |
| NAND contract prices | −20.8% over the latest two months reported 31 December 2026; TrendForce Q1 2027 forecast −3–8% QoQ | [web: trendforce.com], via [[Research/2027-01-01 - 000660 MU - DDR5 Contract Price Drops as NAND Falls - news]] and [[Theses/000660 - SK Hynix]] §Key Metrics |

## Portfolio Implications

**000660 (Full).** The opening says every 2027 HBM wafer is spoken for, while the more specific figure for SK Hynix is that agreements with 14 customers cover more than half its capacity for 2027 and 2028. Those may describe different product sets, and the article does not disclose price terms or substitution rights. HBF cannot affect shipped 2027 volumes on the stated schedule. Its possible effect starts when customers design systems and negotiate the capacity that remains open for 2028.

Writing the standard gives SK Hynix an early view of customer designs, consistent with [[Theses/000660 - SK Hynix]] §Management and culture, but the open specification reserves no HBF sales for it. SanDisk is the company reported to have taped out a product. SanDisk would gain from any shift to flash, whereas SK Hynix must weigh new flash sales against lost HBM and possibly lost Solidigm SSD sales. Weak NAND contract prices make the replacement revenue less secure than the article implies.

**SNDK and MU (not held).** HBF is [[Theses/SNDK - SanDisk]]'s route from storage into accelerator memory, but its reported revenue growth predates any HBF sample. [[Theses/MU - Micron Technology]] has no HBF consortium seat, as the article says, though prior vault research recorded Micron job postings that may relate to through-silicon-via NAND, and Micron already sells enterprise SSDs for inference caching. Its disadvantage is therefore relative. The article does not say how Samsung, the forecast 2027 HBM shipment leader, would respond.

**Equipment.** Hanmi's reported lead concerns preparation of HBF bonding equipment, and Hanwha's delivery to SK Hynix remains an evaluation. We would require formal orders before treating either as evidence of a production ramp. These are separate from the HBM bonding plans involving [[Theses/BESI - BE Semiconductor Industries]]; see [[Sectors/DRAM & HBM Memory]].

**Other holdings.** Cheaper context memory could reduce inference costs for [[Theses/ANT - Anthropic]] and hardware costs for [[Theses/NBIS - Nebius Group]], both Full positions, only from 2028. Near-term demand still depends on [[Theses/NVDA - Nvidia]] and custom accelerators such as Google's. No direct read-through to [[Theses/NET - Cloudflare]], [[Theses/PANW - Palo Alto Networks]] or the BTC short in [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]].

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] §Business Model & Product Description, Economics of the product decision** (no separate HBF value until a named production system demonstrates lower cost per completed workload after displaced HBM or SSD purchases): unchanged. Google and Tenstorrent contributed to validating the technology, which is weaker than either naming a production system. The density and bandwidth figures are vendor claims or specification targets.
- **[[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #4** (a high-density drive can gain share while the NAND franchise loses pricing power): this is the main disagreement with The Inference's classification of SK Hynix as a beneficiary. Bytes that move from HBM to flash enter a market where SK Hynix has a smaller share and where NAND contract prices have already fallen. HBF could carry a premium over ordinary NAND, but no price is given.
- **[[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #1 and §Bear Case** (buyers can honour contracts, then reduce memory content or direct less frequently accessed data to flash): supported. A standardised flash tier with Google involved widens the set of alternatives a customer can cite in negotiations, even if only some customers deploy it. This challenges any reading of sold-out 2027 HBM as evidence that 2028 pricing is equally secure.
- **[[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #3** (customisation extends SK Hynix's lead only when the solution cannot be presented through a common interface to rival suppliers): an open HBF interface could expand adoption while limiting the premium SK Hynix earns from co-development. Earlier packaging research, [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]], also questioned how soon HBF could sit beside HBM at the edge of the processor package.
- **[[Theses/MRVL - Marvell Technology]] §Key Non-consensus Insights #2** (falsifier: NVLink and Ethernet-attached NAND plus HBF capture the main KV-cache socket): a weak confirming signal at most. No customer has selected HBF over Marvell's CXL or photonic memory products in this report.
- **Mental models (hypotheses):** [[Generalist - Overview]] [G-3], [G-10] and [G-13], cycle versus duration: scarcity can encourage customers to qualify substitutes. [[Industry - Semiconductors]] #2, #8 and #14, qualification and architecture: tape-out is still several steps from proven bonding yields. [[Industry - Semiconductors]] #10 and #17, anchor risk and supply response: consortium membership is not a funded deployment.
- **What would settle it:** SK Hynix's January 2027 results would help if management names HBF customers or gives its own sampling and production dates. During 2027, formal orders for HBF bonders and a disclosed system design would establish progress. We would lower our view of 2028 HBM pricing if a named customer commits to an HBF production design and reduces HBM per accelerator; we would treat HBF as additive if early designs keep HBM content per accelerator while adding flash.
