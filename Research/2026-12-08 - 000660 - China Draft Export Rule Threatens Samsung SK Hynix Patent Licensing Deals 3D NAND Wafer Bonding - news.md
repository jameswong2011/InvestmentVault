---
date: 2026-12-08
tags: [research, NAND Memory & Storage, DRAM & HBM Memory, '000660', SNDK, '285A', MU, Samsung, YMTC, Xtacking, wafer-bonding, export-controls, China]
sector: NAND Memory & Storage
ticker: '000660'
source: 'https://www.tomshardware.com/tech-industry/semiconductors/chinas-draft-export-rule-threatens-samsung-and-sk-hynixs-reported-patent-licensing-deals-with-countrys-premier-flash-fab-exporting-3d-nand-wafer-bonding-tech-would-need-beijings-approval'
source_type: news
propagated_to: ['000660', '285A', 'SNDK', 'MU']
---

# China's Draft Export Rule Threatens Samsung and SK hynix's Patent Licensing Deals (Exporting 3D NAND Wafer-Bonding Tech Would Need Beijing's Approval)

*Tom's Hardware, Shane Downing, published 7 Dec 2026, relaying an Economy Tribune report and a Nikkei Asia industry-executive quote. Affects [[Theses/000660 - SK Hynix]] (NAND leg, V10 roadmap); secondary read-through to [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]] and [[Theses/MU - Micron Technology]] as the other NAND makers moving to wafer bonding.*

## Thesis Delta

Consensus treats YMTC as a pure supply-side risk to SK hynix's NAND business: a Chinese competitor adding capacity and pressuring prices. This source implies a second, less-watched channel. SK hynix (and Samsung) reportedly took cross-licences on parts of YMTC's Xtacking wafer-bonding IP, and its first bonded NAND, the 375-layer V10 "4D NAND", is due in enterprise SSDs entering mass production in 1H27. A Chinese draft rule that puts bonded 3D NAND design know-how under an export-approval requirement would give Beijing a say over IP that sits on SK hynix's 2027 NAND roadmap. The risk is legal and roadmap friction on the NAND leg, not a hit to the HBM/DRAM core. This is a draft rule and the licence terms are unpublished, so it is a Risks-section watch item, not a Conviction Trigger touch. No conviction or status change.

## Summary

China has issued a draft revision to its technology export list that would require permission to export the design technology behind 3D NAND flash. Economy Tribune reports, via Tom's Hardware, that this could cause problems for the cross-licensing deals YMTC, China's top flash producer, has reportedly negotiated with Samsung and SK hynix for parts of its Xtacking wafer-bonding technology. Samsung plans to use that technology in its next-generation NAND. The deals were struck even though YMTC is on the US Entity List and cannot buy many tools. Xtacking builds the memory cells and the CMOS logic that drives them on separate wafers and then fuses them together. The article calls this a viable scaling method and says the whole NAND industry is heading toward similar bonding as layer counts move from 300 to 400 and beyond. An industry executive told Nikkei Asia the main reason the Korean makers licensed the IP was to avoid potential legal disputes; adopting parts of Xtacking could also be useful in its own right.

The scope of the draft is wider than NAND and set deliberately low. The entry sits under "AI chip design technology", alongside DRAM design technology, and covers the know-how and IP for designing chips, not the chips or SSDs themselves. Any one of three traits qualifies a design: bonding, I/O of 1.5 Gbps or more, or density of 8 Gb/mm² or more. The author notes the speed and density thresholds are several times below even today's newest NAND, which looks intentional and would likely cover all of YMTC's current designs. The draft adds 40 technologies across AI, biomedicine and solar; a Commerce Ministry spokesperson said it is "not aimed at any specific country, region or entity."

The article ties the AI label to where memory demand is growing, the data centre. Bonding, adopted by both Samsung and SK hynix, helps meet SSD demand and is a key part of 2027 roadmaps. SK hynix's 375-layer V10 4D NAND is its first wafer-bonded part and should go into enterprise SSDs entering mass production in the first half of next year. Samsung's V10 BV-NAND, at 400-plus layers, uses similar technology. The source does not give licence terms, royalty rates, a comment deadline or an effective date for the rule, and does not say whether existing licences would be grandfathered.

## Evidence

| Data point | Value | Provenance |
|---|---|---|
| Rule status | Draft revision to China's technology export list | [1×: Tom's Hardware via Economy Tribune] |
| Technologies added by draft | 40 (AI, biomedicine, solar) | [1×: Tom's Hardware] |
| Category used for NAND/DRAM | "AI chip design technology" (design know-how/IP, not chips or SSDs) | [1×: Tom's Hardware] |
| Qualifying trait 1 | Wafer bonding | [1×: Tom's Hardware] |
| Qualifying trait 2 | I/O ≥1.5 Gbps | [1×: Tom's Hardware] |
| Qualifying trait 3 | Density ≥8 Gb/mm² | [1×: Tom's Hardware] |
| Threshold vs current NAND | "several times below" today's newest NAND | [1×: Tom's Hardware] |
| Licensees reported | Samsung, SK hynix (cross-licences on parts of Xtacking) | [1×: Economy Tribune via Tom's Hardware] |
| Licence rationale | Avoid legal disputes (main reason) | [1×: industry executive via Nikkei Asia] |
| SK hynix V10 4D NAND | 375 layers; first wafer-bonded part | [1×: Tom's Hardware] |
| V10 enterprise SSD mass production | 1H27 | [1×: Tom's Hardware] |
| Samsung V10 BV-NAND | 400+ layers, similar bonding | [1×: Tom's Hardware] |
| Industry layer-count path | 300 → 400+ with bonding | [1×: Tom's Hardware] |
| YMTC US status | Entity List; cannot buy many tools | [1×: Tom's Hardware] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] §Risks / China exposure:** adds a new item rather than confirming one. The vault's China risks for SK hynix have run through US policy (Dalian tool licences, Section 301 leverage) and through YMTC as a capacity competitor (the 10 Nov fourth Wuhan fab). This source points the other way: Beijing controlling IP that SK hynix reportedly licensed for its first bonded NAND. If approval were needed for future technology transfers or licence extensions, the V10 enterprise SSD ramp in 1H27 is the exposed item. Three things are unknown and cap the weight: whether already-signed licences are covered, what the licences actually include, and whether SK hynix relies on Xtacking IP at all or licensed it mainly as legal cover. The Nikkei executive's "avoid legal disputes" rationale suggests the second, which would make this a litigation-risk item more than a manufacturing dependency.
- **§Bear Case / Conviction Triggers:** no touch. The thesis case rests on HBM/DRAM, and the source says chips and SSDs themselves stay off the list, so product exports from SK hynix's China operations are not targeted. HIGH/LOW/CLOSE: no touch.
- **Non-consensus framing:** the market reads export controls as a US-to-China flow. This draft is a Chinese control on Chinese memory IP, with thresholds set low enough to cover YMTC's whole current lineup, at the point where the industry is moving to bonding. That gives YMTC's IP strategic weight beyond its own wafer output.
- **[[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]] / [[Theses/MU - Micron Technology]]:** the source names only Samsung and SK hynix as licensees. It says the whole NAND industry is moving toward similar bonding, but it does not say SanDisk, Kioxia or Micron hold YMTC licences. Read-through is limited to the general point that bonded-NAND IP is becoming a geopolitical lever. Not held: SNDK, 285A, MU are not in the live book.
- **Other live-book names (NBIS, ANT, NET, PANW, MRVL, BTC short):** no direct transmission.
- **Mental-model triggers (for `/sync`, hypotheses):** Industry-Semis §F geopolitical overlay (China using export-licensing over memory design IP) and IP/standards control as a moat (bonding as the shared next-node method). Sectors for `/sync`: [[Sectors/NAND Memory & Storage]], [[Sectors/DRAM & HBM Memory]] (DRAM design tech is in the same entry).
- **Honest read:** a single-source report on a draft rule. It is new information for the 000660 NAND risk register, but it should be followed up with the rule text and any SK hynix comment before it carries weight.

## Source Excerpts

> "China's recent draft export rule, which proposes that exporting the design technology behind 3D NAND flash requires permission, could cause problems for Samsung and SK hynix's reported YMTC patent deals" (Tom's Hardware, citing Economy Tribune)

> "any one of three traits qualifies a design — bonding, I/O of 1.5 Gbps or more, or density of 8 Gb/mm² or more — and the speed and density thresholds are several times below even today's newest NAND." (Tom's Hardware)

> "SK hynix's 375-layer V10 '4D NAND' is its first with wafer bonding, which should go into enterprise SSDs that enter mass production in the first half of next year" (Tom's Hardware)

> "not aimed at any specific country, region or entity." (China Commerce Ministry spokesperson, via Tom's Hardware)
