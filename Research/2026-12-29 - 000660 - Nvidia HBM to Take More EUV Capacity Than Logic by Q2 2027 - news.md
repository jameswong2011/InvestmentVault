---
date: 2026-12-29
tags: [research, semiconductors, memory, HBM, EUV, 000660]
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://www.tomshardware.com/tech-industry/semiconductors/nvidia-ai-chips-set-to-account-for-up-to-9-percent-of-all-total-euv-capacity-by-q2-2027-with-more-than-half-dedicated-to-memory-production-report-claims-hbm-production-comes-into-focus-as-ai-demand-continues-to-swell'
source_type: news
propagated_to: ['000660', ANT, MRVL, MU, NBIS, NVDA, TSM]
---

# Nvidia AI chips set to account for up to 9% of all total EUV capacity by Q2 2027, with more than half dedicated to memory production, report claims

*Tom's Hardware (Shane Downing), published 28 December 2026 (29 December 2026, 00:50 AEDT), reporting estimates from Epoch AI. Held exposure: [[Theses/000660 - SK Hynix]] (Full 25%+ in [[Live Portfolio]]).*

## Thesis Delta

Consensus, as described in the article, usually frames [[Theses/NVDA - Nvidia]] supply as a question of [[Theses/TSM - Taiwan Semiconductor]] capacity for GPU dies → Epoch AI's estimates imply that Nvidia's HBM now takes more EUV capacity than its logic dies, which makes ASML scanner access at [[Theses/000660 - SK Hynix]] and its rivals a direct limit on accelerator output. The effect on SK hynix cuts both ways: its position as Nvidia's main HBM supplier and its early EUV purchases support tight supply, while the same process intensity raises capital spending and gives Nvidia a reason to value [[Theses/MU - Micron Technology]] memory, which uses little or no EUV in current HBM.

**Conviction-trigger touches (flag only):** none met. The estimated 70–75% SK hynix share is for B300 memory, not the Rubin allocation named in the HIGH trigger. The around $8 billion EUV purchase relates to the forward review test on equipment spending. See Contradiction Check.

## Summary

Tom's Hardware, as of 28 December 2026, reported Epoch AI's estimate that Nvidia AI systems will take roughly 8–9% of global EUV output by Q2 2027. HBM, the stacked DRAM that SK hynix, Samsung and Micron supply alongside TSMC's GPU dies, accounts for most of that share. Nvidia's EUV use is growing much faster than worldwide capacity, and because only TSMC, SK hynix and Samsung currently run EUV tools for Nvidia's chips, Nvidia's share at those three companies is higher than its global share. Memory's portion was negligible in 2023 and has been a majority since the first quarter of 2025. Many memory makers are shifting capacity toward HBM.

Two developments explain the shift. Accelerators carry far more memory than they did in the H100 generation, and the memory itself now uses EUV: HBM3 used almost none, whereas HBM3E and HBM4 from SK hynix and Samsung use it on several layers. A GPU wafer still needs more EUV layers than a memory wafer, but each package contains many more memory dies. Rubin also adds EUV work on the logic side.

The supplier mix changes the result considerably. Micron uses EUV for standard DRAM but still prints its current HBM with older deep ultraviolet (DUV) lithography, and its CEO said on 1 December 2026 that the company had done so successfully through its 1-beta process. Giving Micron more B300 business would therefore cut EUV use without reducing total lithography, because the layers would move to DUV machines. That difference narrows in 2027, when Micron plans volume production of 1-gamma HBM4E, its first EUV-based HBM, including NVHBM, a custom HBM4E developed with Nvidia. SK hynix is reportedly adding EUV layers for its own HBM4E.

All three major HBM makers are consequently becoming dependent on ASML, the sole maker of EUV machines, in much the way GPU production already is. ASML expects to fall short of customer demand in 2027 and 2028 despite expanding its ability to build standard machines, and SK hynix and Micron are buying ahead. The article stresses that Epoch's figures are modeled estimates with a wide range, while two other models with different coverage also assign memory a large share.

## Framework / Mental Model

Epoch AI measures lithography consumption in **EUV exposures**. One exposure is one pass of one silicon wafer through an EUV machine to print one layer. World capacity is the sum of all exposures that all machines could perform.

- **Per-chip exposure count:** each package's share of the exposures needed for its GPU dies and its HBM dies. A wafer produces many dies, so a single chip can account for a fraction of an exposure. The article's table shows the estimate and, for some chips, the value before yield gains.
- **Memory share:** the memory portion divided by the package total. It depends on memory capacity, the number of EUV layers in the process, and which supplier makes the memory.
- **Aggregate share:** exposures across Nvidia's chips divided by world capacity.
- **Timing and assumptions:** wafers are started about two quarters before chips are sold, so current production reflects expected later sales. No manufacturer publishes yields, and direct EUV layer counts are scarce, so Epoch assumes HBM has the same EUV layer count as ordinary DRAM on the same process.

Applied across suppliers, the method shows that Nvidia can change its EUV demand by reallocating memory orders even if memory capacity per chip stays constant.

## Evidence

Table separators and symbols are as reported. Values in parentheses are before yield gains.

| Item | Figure | Provenance |
|---|---|---|
| Nvidia share of global EUV output, by Q2 2027 | ~8–9%; HBM ~5%; logic wafers ~3.6% | [1×: tomshardware.com] |
| Memory share of Nvidia EUV demand, Q2 2027 | ~58% | [1×: tomshardware.com] |
| Epoch projected range for Nvidia share, first half of 2027 | 6.3%–11% | [1×: tomshardware.com] |
| Nvidia EUV exposures, annual | 2023: ~0.73 million; 2025: 7.4 million (more than 10×); 2026 estimate: 12.6 million | [1×: tomshardware.com] |
| Growth in 2026 | Nvidia EUV use ~72%; world capacity 24–25% | [1×: tomshardware.com] |
| Companies using EUV for Nvidia chips | TSMC, SK hynix, Samsung; Nvidia's share of their capacity unknown | [1×: tomshardware.com] |
| History of memory share | ~2% in 2023; majority from Q1 2025 | [1×: tomshardware.com] |
| Memory per chip | 80GB H100 → 141GB H200 → 180GB B200 → 288GB B300 and Rubin | [1×: tomshardware.com] |
| Increase in memory content, H100 to Rubin | 3.6× | [est.: 288 / 80] |
| EUV layers, HBM | HBM3: almost none; SK hynix and Samsung HBM3E and HBM4: 4–7 layers | [1×: tomshardware.com] |
| EUV layers, GPU wafers | 11–16 for H100 and Blackwell; more for Rubin GPU dies | [1×: tomshardware.com] |
| B300 die count | 2 GPU dies, 96 DRAM dies | [1×: tomshardware.com] |
| Per-chip exposures, H100 to Rubin | ~8.5× | [est.: 2.64 / 0.31] |
| B300 with only Micron existing memory | 0.63 exposures, all for GPU dies; Micron HBM3E and HBM4 are 1-beta, printed with DUV | [1×: tomshardware.com] |
| B300 with Samsung memory | 2.21 exposures, ~3.5× the all-Micron case | [1×: tomshardware.com] |
| B300 average across suppliers | ~1.51 exposures | [1×: tomshardware.com] |
| SK hynix share of B300 memory | ~70–75%; most of the rest from Micron | [1×: tomshardware.com] |
| Micron HBM4E | 1-gamma, first Micron HBM using EUV; samples with customers; volume planned 2027; custom NVHBM with Nvidia | [1×: tomshardware.com] |
| Micron 1-gamma EUV layers | Not disclosed; early ordinary DDR5 samples reportedly used only 1 layer, versus 4 for SK hynix HBM4 | [1×: tomshardware.com] |
| SK hynix HBM4E | Reportedly moving to a process needing 5 or more EUV layers | [1×: tomshardware.com] |
| ASML supply outlook, Christophe Fouquet, October 2026 | Planned supply will not fully meet customer demand in 2027 and 2028 | [1×: tomshardware.com] |
| ASML standard (low-NA) EUV manufacturing capacity | ~65 machines in 2026; planned capacity to build 30% more in 2027 | [1×: tomshardware.com] |
| Implied 2027 ASML manufacturing capacity | ~85 machines; this is manufacturing capacity, not necessarily shipments | [est.: 65 × 1.30] |
| SK hynix EUV purchases | ~$8 billion by end of 2027, for mass production of next-generation products; Micron has also secured EUV capacity in advance | [1×: tomshardware.com] |
| Production lead time | Wafers made ~2 quarters before chip sales; more than half of the 2026 total depends on projected 2027 sales | [1×: tomshardware.com] |
| Range for memory share of 2026 total | 44%–66%; at the low end GPUs would still account for more | [1×: tomshardware.com] |
| AI 2040 comparison model | Memory ~two-thirds of EUV use for all AI chips in 2025 | [1×: tomshardware.com] |
| Center for Technology & Statecraft comparison model | Memory ~half for US-designed AI chips in 2027, including CPUs and networking chips | [1×: tomshardware.com] |

Estimated EUV exposures per Nvidia AI chip:

| Chip | Memory | EUV exposures per chip | Memory share of exposures | Provenance |
|---|---|---|---|---|
| H100 | 80GB HBM3 | 0.31 (0.33) | ~2% | [1×: tomshardware.com] |
| H200 | 141GB HBM3E | 0.67 | 54–59% | [1×: tomshardware.com] |
| B200 | 180GB HBM3E | 1.20 (1.41) | 46–48% | [1×: tomshardware.com] |
| B300 | 288GB HBM3E | 1.51 (1.56) | 54–59% | [1×: tomshardware.com] |
| Rubin | 288GB HBM4 | 2.64 | 54–59% | [1×: tomshardware.com] |

Vault context, kept separate from the article:

| Item | Figure | Provenance |
|---|---|---|
| 000660.KS holding | Full (25%+) | [[Live Portfolio]] Holdings table |
| SK hynix earlier disclosed EUV purchase | ~KRW 11.95 trillion, delivery by 31 December 2027, for 1c DRAM | [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]] |
| SK hynix unrecognised capital commitments | ₩6.67tn at December 2025; ₩42.71tn at September 2026 | [[Theses/000660 - SK Hynix]] |

## What is new versus prior vault coverage

The ASML shortfall and SK hynix's early equipment orders were already recorded in [[Research/2026-11-11 - 000660 DRAM LRCX AMAT KLAC - Samsung SK Hynix Race for ASML EUV 2027-2028 Shortages Orders Up to KRW 20T Each - news]] and in [[Sectors/DRAM & HBM Memory]]. The sector note records a $7.9 billion ASML order, possibly the same commitment as the approximately $8 billion in this article; the article does not identify the order, so the two figures should not be added together.

What is new is a per-package measurement that splits Nvidia's EUV demand between logic and memory and between memory suppliers. It also identifies a second route by which EUV shortage could affect SK hynix: Nvidia choosing a supplier whose memory consumes fewer EUV exposures.

## Analysis: implications for SK hynix

**Scarcity supports conventional DRAM as well as HBM.** The [[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #2 says HBM consumes wafers that could otherwise serve ordinary servers, and that the marginal price of ordinary server DRAM matters more to the equity than the number of HBM stacks. EUV is another shared input. If each new HBM generation uses more EUV layers, diverting scanner time to HBM also limits how much advanced conventional DRAM SK hynix can make. This could support the pricing duration discussed in [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]. It also caps SK hynix's own shipment growth.

**Micron is the swing supplier.** Until HBM4E volumes arrive, allocating more B300 memory to Micron would relieve Nvidia's EUV constraint. That is a technical incentive alongside price and qualification. Samsung memory sits at the other extreme in Epoch's B300 comparison. If Micron's 1-gamma HBM also uses only a few EUV layers, Micron could retain part of this advantage into HBM4E, especially through its custom NVHBM work. The only layer figure for Micron 1-gamma comes from early DDR5 samples, so this remains uncertain. The article itself names Micron's ramp, the actual 1-gamma layer count and Nvidia's supplier choice as the determinants after the first half of 2027.

**Early purchases are both a hedge and a capital commitment.** SK hynix has already placed a large EUV order, which may let it expand while rivals wait. Those tools also consume cash. If demand weakens after they are installed, the company would carry the cost, which is the mechanism described in the thesis §Bear Case.

**Downstream exposure is indirect.** A limit on Nvidia accelerator shipments could delay GPU availability for [[Theses/NBIS - Nebius Group]] and compute for [[Theses/ANT - Anthropic]], and a shift in supplier mix could affect custom-silicon designers competing for the same scanners. The article gives no figures for these companies or for [[Theses/MRVL - Marvell Technology]], so this is a directional read-through only; see [[Macro & Technology/AI Supply-Demand Considerations to 2030]] and [[Sectors/Semiconductor Capital Equipment]].

Signals to watch: SK hynix disclosure on EUV deliveries and HBM4E layer counts; Micron disclosure of 1-gamma HBM layers and the timing of NVHBM volume; any change in Nvidia's HBM supplier allocation; and ASML updates on 2027 and 2028 capacity.

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #2** (HBM consumes capacity that could serve ordinary servers): supports and extends it from wafer area and dies to EUV scanner time. No pricing data are given, so it does not show how much longer conventional DRAM prices stay firm.
- **[[Theses/000660 - SK Hynix]] §Key Non-consensus Insights #3** (Micron's HBM4E sampling and customisation; an incumbent selling out does not prove sole qualification): challenges any reading of SK hynix's B300 lead as secure. SK hynix holds an estimated 70–75% today, but Nvidia is co-developing NVHBM with Micron, whose process may need fewer EUV layers.
- **[[Theses/000660 - SK Hynix]] §Risks, "Capital commitments outlast the customer"** and **§Bear Case**: adds the roughly $8 billion EUV purchase to the capital side. The sector's view that EUV scarcity delays oversupply is consistent with the bear case in a different way: all suppliers are buying tools at the same time, and those tools will eventually add supply.
- **[[Theses/000660 - SK Hynix]] §Risks, "Samsung HBM shipment-share lead forecast for 2027"** and **"Samsung and Micron close the qualification gap"**: Samsung's memory makes the B300 far more EUV-intensive in this model, which could weigh against Samsung allocations if scanners are scarce. The article does not report any allocation change.
- **[[Theses/000660 - SK Hynix]] §Outstanding Questions**, "How much additional supply can reach customers without a new fab opening?" and "Can the buyer defer orders more readily than SK hynix can defer tools?": EUV deliveries are a separate limit on supply from installed tools. The article gives no cancellation terms for SK hynix's order.
- **[[Theses/000660 - SK Hynix]] §Conviction Triggers**: no trigger is met. The HIGH condition requires SK hynix ≥60% of Nvidia's Q3 2026 Rubin HBM allocation among other conditions; B300 share is a different product. LOW concerns Samsung's Rubin share and realised HBM pricing, and CLOSE concerns CXMT and Samsung yields; neither is addressed. The forward test "Recheck position size" refers to equipment spending becoming non-cancellable; the EUV purchase is adjacent evidence only. Flag only; no conviction or status change is proposed.
- **Scope of the headline:** memory accounting for more of Nvidia's EUV use does not by itself prove that memory EUV is the single binding bottleneck for all HBM makers. The estimates are uncertain, and at the low end of the 2026 range GPU dies still used more EUV than memory.
- **Mental models** (hypotheses): Industry - Semiconductors #8 · architecture transitions remap the bottleneck location — larger stacks and EUV-based HBM move part of the lithography constraint from TSMC to memory makers. Industry - Semiconductors #1 · emerging bottlenecks drive asymmetric pricing-power shifts — scarce scanners could support memory pricing while increasing capital intensity. Industry - Semiconductors #19 · reading equipment orders as a direct demand signal — advance EUV purchases may reflect long lead times as well as end demand. Generalist [G-7] · return on incremental capital — the return on SK hynix's EUV purchases depends on keeping its Nvidia share through HBM4E.

## Source caveats

- All Epoch AI figures are modeled. Companies do not publish yields, and direct EUV layer counts are lacking.
- The other two models cover different sets of chips, so their percentages are not directly comparable with Epoch's Nvidia-only estimate.
- SK hynix's HBM4E layer count and Micron's early 1-gamma layer count are described as reported, not as company disclosures.
- The chart in the original page was an image; this note uses only the figures stated in text and the table.
- Memory share falls slightly from H200 to B200 in the table before rising again on B300; the article does not explain that movement.

## Source Excerpts

> "The HBM3 generation used almost no EUV while HBM3E and HBM4, from SK hynix and Samsung, use it on between four and seven layers."

> "Only TSMC, SK hynix, and Samsung use its EUV machines for Nvidia’s chips, so Nvidia’s share of those companies’ capacity is higher, although the exact figure is unknown."

> "“Up to one beta DRAM technology, we managed it without EUV very successfully,” Micron CEO Sanjay Mehrotra said on Dec. 1."

> "Memory’s share of the 2026 total ranges from 44% to 66%, although at the low end GPUs would still be ahead."

Cited primary source: [Epoch AI](https://epoch.ai/data-insights/nvidia-euv-capacity-share). Also reported by: [Gazewire](https://gazewire.com/technology-innovation/semiconductors/nvidia-ai-chips-to-consume-up-to-9-percent-of-global-euv-capacity-by-2027-report-says).
