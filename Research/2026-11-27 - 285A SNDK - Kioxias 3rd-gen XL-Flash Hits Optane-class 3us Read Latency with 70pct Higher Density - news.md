---
date: 2026-11-27
tags: [research, nand, memory, enterprise-ssd, storage-class-memory, AI-storage, 285A, SNDK, NVDA]
sector: NAND Memory & Storage
ticker: 285A.T
source: 'https://www.tomshardware.com/pc-components/ssds/kioxias-3rd-gen-xl-flash-hits-optane-class-3-microsecond-read-latency-with-70-percent-higher-density-samples-march-2027-ahead-of-18-million-iops-gp2-ssds'
source_type: news
propagated_to: ['NVDA', 'SNDK', '285A', 'MU']
---


# Kioxia's 3rd-gen XL-Flash Hits Optane-class 3-Microsecond Read Latency with 70% Higher Density — Samples March 2027 Ahead of 18-Million-IOPS GP2 SSDs

## Thesis Delta

Consensus prices Kioxia as a commodity NAND bit-supplier whose AI exposure is capacity (high-cap QLC/TLC enterprise SSDs riding the current shortage), and treats storage-class memory as a dead category since Intel exited Optane in 2022. This source implies Kioxia is building a second, latency-defined AI product line on its existing BiCS/CBA process: a 3 µs SLC XL-Flash Gen 3 die, sampling by end-Q1 2027, feeding a GP2 "Super High IOPS" SSD (>18M 512-byte random-read IOPS, up to 50 DWPD) and later GP drives aimed at the ~100M-IOPS GPU-direct target Kioxia and Nvidia have been working toward. If that tier takes, part of Kioxia's AI revenue is priced on latency and endurance rather than $/bit, which is less exposed to the bit-price cycle the bear case leans on. The timing caveat is large: GP2 evaluation samples only reach select customers by end-2027, so this is a 2028+ revenue option, not a 2027 earnings input. For [[Theses/285A - Kioxia]] this is a product-roadmap datapoint supporting the AI-storage leg; no conviction trigger fires; flag only.

## Summary

The source is a Tom's Hardware news piece (Shane Downing, published 27 November 2026) reporting on Kioxia's showcase, at its KIOXIA Forum in Tokyo, of a prototype of XL-Flash Generation 3, its low-latency, high-endurance flash. The headline claims are an average read latency of 3 µs (under 10% of the ~40 µs of Kioxia's standard BiCS8 TLC), about 70% higher bit density and roughly 135% better efficiency than Gen 2. Customer samples of the flash are due by March 2027. Kioxia named its GP2 enterprise SSD, rated for more than 18 million 512-byte random-read IOPS, as the first product to use it. The article positions XL-Flash as "a new memory tier" between DRAM and conventional NAND. It can complement or replace some DRAM in AI servers and data centres to bring cost down, which is the role Intel and Micron's 3D XPoint (Optane) played as storage-class memory before Intel exited the business in 2022.

The mechanism the article describes has three parts. First, cell mode and die architecture: Gen 3 is reported to return to SLC (Gen 2 had added a 2-bit MLC option for lower bit cost), and XL-Flash uses more, smaller planes (16 per die with a 4KB page on earlier generations), which especially helps small I/O. Second, CBA (CMOS directly Bonded to Array): Kioxia builds the logic CMOS wafer and the memory-cell wafer separately and bonds them, which the article credits for holding performance while raising density. By Kioxia's own tests it also improves 512-byte read efficiency, matching the GP2 design target. Third, the workload fit: Kioxia's GP drives target 512B accesses rather than the usual 4KB, a pattern the author ties to AI and other emerging workloads that make constant fine-grained memory lookups. The flash is also reported to carry SLC-class endurance of 150,000 to 250,000 P/E cycles (at least 50x standard TLC) and a 4.8 Gb/s interface.

The article is careful about scope. The 2.5x IOPS claim versus "typical TLC-based SSDs" is a comparison against Kioxia's own CM10 drives at 512B I/O, not against competitors. The 28 GB/s sequential-read figure depends on GP2 saturating PCIe 6.0 x4 "as expected". Kioxia has not disclosed layer count or full flash details. Exact GP2 specifications may change before evaluation samples reach select customers by the end of 2027. The author also notes that 3D XPoint would still beat XL-Flash on writes because it does not need to erase before writing new data. Form factors under consideration are E1.S and E3.S with direct liquid cooling support, aimed at GPU-heavy data centres. A reader comment in the thread reinforces that this is not a client product. The piece closes by linking the roadmap to Kioxia's August announcement of the XL1 CXL memory-expansion modules built on XL-Flash, and to later GP drives targeting up to 100 million random-read IOPS for AI servers with Nvidia.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Event | XL-Flash Gen 3 prototype shown at KIOXIA Forum, Tokyo | [1×: tomshardware] |
| Article date | 27 November 2026 | [1×: tomshardware] |
| Gen 3 average read latency | 3 µs | [1×: tomshardware, citing Kioxia] |
| BiCS8 TLC read latency | ~40 µs (Gen 3 is <10% of it, >10x faster) | [1×: tomshardware] |
| Bit density vs Gen 2 | ~+70% | [1×: tomshardware, citing Kioxia] |
| Efficiency vs Gen 2 | ~+135% | [1×: tomshardware, citing Kioxia] |
| Cell type / die | SLC, 128Gb (both "reported") | [1×: tomshardware] |
| Endurance | 150,000–250,000 P/E cycles, ≥50x standard TLC ("reportedly") | [1×: tomshardware] |
| Interface speed | 4.8 Gb/s | [1×: tomshardware] |
| Plane architecture (earlier gens) | 16 planes per die, 4KB page | [1×: tomshardware] |
| Flash sampling | Select customers by end-Q1 2027 (March 2027) | [1×: tomshardware] |
| GP2 random read | >18M 512-byte IOPS | [1×: tomshardware, citing Kioxia] |
| GP2 vs "typical TLC SSD" | 2.5x IOPS, baseline is Kioxia's own CM10 at 512B | [1×: tomshardware] |
| GP2 sequential read | Up to 28 GB/s if it saturates PCIe 6.0 x4 | [1×: tomshardware] |
| GP2 endurance | Up to 50 DWPD | [1×: tomshardware] |
| GP2 form factors / cooling | E1.S and E3.S under consideration; direct liquid cooling | [1×: tomshardware] |
| GP2 evaluation samples | Select customers by end-2027 | [1×: tomshardware] |
| Later GP target | Up to 100M random-read IOPS, Kioxia–Nvidia AI-server goal | [1×: tomshardware] |
| Related product | XL1 CXL memory-expansion modules on XL-Flash, announced August 2026 | [1×: tomshardware] |
| Undisclosed | Layer count, full Gen 3 specs, pricing, customers | [1×: tomshardware] |

XL-Flash generation history (per source):

| Generation | Year | Cells | Die | Read latency |
|---|---|---|---|---|
| Gen 1 | 2019 | SLC | 128Gb | under 5 µs |
| Gen 2 | 2022 | SLC or MLC | 128Gb / 256Gb | under 5 µs (SLC), under 10 µs (MLC) |
| Gen 3 | 2026 prototype | SLC (reported) | 128Gb (reported) | 3 µs average |
| BiCS8 TLC (reference) | 2023 | TLC | 1Tb | 40 µs |

Implied density cost [est.]: a 128Gb SLC Gen 3 die against a 1Tb BiCS8 TLC die is about 8x fewer bits per die. Whatever XL-Flash earns has to come from latency/endurance pricing, not bit volume.

## Contradiction Check

- **[[Theses/285A - Kioxia]], AI-storage / enterprise SSD leg:** **supports**, on product roadmap rather than numbers. The thesis sections were not re-read for this draft; `/sync` should map the exact §. The source gives a dated path (flash samples March 2027, GP2 evaluation by end-2027, ~100M-IOPS GP drives with Nvidia after that) for Kioxia to sell into GPU-direct storage on latency, not just capacity. It contains no pricing, customer, volume or margin data, so it cannot move any revenue assumption, and with GP2 evaluation at end-2027 the earliest meaningful revenue is 2028 [est.]. This is a low-signal confirmation for the 2027 numbers and an option-value datapoint for the long-dated case.
- **285A cost-curve / technology-differentiation assumption (CBA):** **mixed.** The source credits CBA for keeping Gen 3 performance at 70% higher density and better 512B reads, so CBA becomes a product-performance argument as well as a cost argument. That cuts against the challenge in [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]] (pending filing from this cycle), where Samsung and SK Hynix reportedly license bonded-NAND IP and narrow the CBA lead. Bonding is becoming industry-standard, so the durable edge has to be what Kioxia builds on it (XL-Flash, GP, XL1 CXL), not the bonding itself.
- **[[Theses/SNDK - SanDisk]]:** **context only.** The source does not mention SanDisk. As background, not from this source, Kioxia and SanDisk co-develop BiCS and share JV fabs, but XL-Flash and the GP line are presented here as Kioxia products. Nothing in the source shows SanDisk participating in or selling a similar tier, so do not propagate this as SNDK evidence beyond a shared-process note.
- **[[Theses/NVDA - Nvidia]]:** **context.** The ~100M-IOPS target is described as a Kioxia–Nvidia effort for AI servers. That fits a storage tier sized for GPU-initiated fine-grained (512B) access. No Nvidia commitment, volume or timing is given.
- **[[Theses/MU - Micron Technology]] / DRAM tier ([[Sectors/DRAM & HBM Memory]]):** **weak challenge to the DRAM-content assumption, long-dated.** The article says XL-Flash "can complement or replace some DRAM" in AI servers to cut cost. Optane made the same pitch and failed commercially, so treat this as a claim to watch (XL1 CXL adoption), not evidence of DRAM displacement.
- **Optane precedent (bear read for 285A):** the source itself flags that 3D XPoint beat XL-Flash on writes, and Intel still exited in 2022. A category that failed once with a stronger write medium has to show demand pull, which here means the Nvidia GPU-direct storage workload. Kioxia's own baselines (CM10, BiCS8) also flatter the comparison. The honest read is promising engineering with commercial proof still two years out.

## Portfolio Impact

- **285A (held):** positive roadmap datapoint for the AI-storage narrative; no near-term earnings effect. Watch items are the March 2027 sampling, any named GP2 evaluation customers, and XL1 CXL design wins.
- **SNDK (held):** no direct effect; only the shared BiCS/CBA process link.
- **NVDA / DRAM names:** context only; no datapoint that changes their cases.

## Source Excerpts

> "The flash, which uses CMOS directly Bonded to Array, or CBA, for better power efficiency and storage density, is about 135% more efficient with 70% higher bit density than Gen 2, and its 3 µs average read latency is less than 10% of that of Kioxia's standard BiCS8 TLC."

> "The low-latency XL-Flash fills 'a new memory tier' to bridge the gap between DRAM and regular flash memory, in a way that can complement or replace some DRAM to help drive down costs, especially in AI servers and data centers."

> "Kioxia's GP drives target 512B accesses rather than the typical 4KB, a pattern that matches developments in enterprise storage requirements for AI and other emerging workloads that involve constant fine-grained memory lookups."

> "While the flash should sample to select customers before the end of the first quarter of 2027, Kioxia only promises GP2 evaluation samples to select customers by the end of that year."

> "Later GP drives will target up to 100 million random-read IOPS that Kioxia and Nvidia have been working toward for AI servers."

Single source; no cross-checks fetched. Reader comments on the page were excluded from source_words.
