---
date: 2026-09-29
tags: [research, Semiconductors, HBM, Advanced Packaging, 000660, NVDA, DRAM]
sector: Semiconductors — HBM / Advanced Packaging
ticker: 000660
source: 'https://www.businesskorea.co.kr/news/articleView.html?idxno=277764'
source_type: news
propagated_to: [000660, NVDA]
---

# SK hynix Verifies HBM5 with TSMC — OIP Partner of the Year + Vera Rubin Showcase

## Thesis Delta

Consensus still prices [[Theses/000660 - SK Hynix]] next-node strength as an **HBM4 / HBM4E commercial race** (Rubin attach, stack height, SOCAMM adjacency) and treats **HBM5** as distant roadmap colour that does not yet bind packaging partners. This source implies a **nearer packaging lock-in**: at TSMC’s Santa Clara OIP Conference on **Sept. 23**, SK hynix won **Partner of the Year** in the **3DFabric-HBM Integration** category for the **second straight year**, specifically for **joint CoWoS validation of HBM5 from the early design stage** — a co-design signal with the CoWoS landlord, not a bit-shipment or ASP print. The same booth also put [[Theses/NVDA - Nvidia]] **Vera Rubin** on the floor with SK hynix **12-layer 36GB HBM4** and **96GB SOCAMM2**, so the market’s “HBM4 is the live attach” assumption is reinforced even as the award itself points one node ahead. Market assumption to pressure-test: that HBM5 is too early to matter for CoWoS scarcity / partner selection; the award framing says early-stage CoWoS compatibility work is already underway.

## Summary

BusinessKorea (published after SK hynix’s Sept. 28 disclosure) reports that the company participated in the **TSMC Open Innovation Platform (OIP) Conference** in Santa Clara on **Sept. 23** local time, where it introduced next-generation AI memory products and its development strategy. OIP is TSMC’s ecosystem forum for joint technology development across the semiconductor supply chain; SK hynix has attended related forums since **2024** and used them to disclose AI memory work developed with TSMC. The load-bearing award in this piece is **Partner of the Year** in the **“3DFabric-HBM Integration”** category, recognizing collaborative achievement in **validating HBM5** on TSMC’s **2.5D Chip-on-Wafer-on-Substrate (CoWoS)** advanced packaging. It is the company’s **second consecutive** Partner of the Year win. The mechanism BusinessKorea stresses is generational: as HBM stack count and data rates rise, realizing that performance in AI accelerators requires packaging that places HBM beside the GPU on a shared substrate — so SK hynix and TSMC have jointly validated packaging compatibility and performance **since the early stages of HBM5 development**. That is a co-design / compatibility signal, not a production-volume or customer-allocation disclosure.

The exhibition theme in the primary piece is **“Memory that underpins massive intelligence.”** The booth spanned HBM, server DRAM, and enterprise SSDs. The headline commercial showcase is **NVIDIA’s next-generation superchip Vera Rubin** equipped with SK hynix **12-layer 36GB HBM4** and **96GB SOCAMM2**: HBM4 is framed as the high-bandwidth path around the Rubin GPU; SOCAMM2 (low-power DRAM AI-server module) is framed as main memory for the Vera CPU. Adjacent next-gen displays included **12-layer 48GB HBM4E**, **16-layer 48GB HBM4**, **12-layer 36GB HBM3E**, and **192GB SOCAMM2**. Server DRAM on the floor: **256GB 3DS RDIMM** (AI-workload capacity), high-bandwidth **128GB MRDIMM**, and **64GB RDIMM** on the **10-nanometer-class sixth-generation (1c)** process. Enterprise SSD: **PEB210 E1.S** supporting direct liquid cooling (DLC), and **PS1101 E3.S**, described as SK hynix’s **first QLC-based eSSD** (4 bits per NAND cell for capacity density).

In the technology presentation, **Park Dae-sik** (principal, PCIe design) projected the **PCIe-based eSSD market** growing about **3.8×**, from **509EB in 2026** to **1933EB in 2030**, as AI infrastructure expands, with **E1.S and E3** form-factor demand rising on capacity, density, and cooling requirements. SK hynix is preparing **chiplet-based** next-generation SSD solutions from **PCIe Gen 6 and Gen 7**, splitting a conventional single SSD controller across chiplets connected by **UCIe** to shorten development time while pursuing capacity expansion and power optimization. Company quote: winning Partner of the Year two years running “confirmed the results of the cooperation the two companies have built up,” with a pledge to keep working with partners on AI-era memory solutions.

A same-day / next-morning alternate (The Elec, Lee Jun, published **2026-09-29**) covers the same OIP award and booth and adds useful nomenclature without changing the primary provenance. The Elec explicitly labels HBM5 as **eighth-generation HBM**, repeats that SK hynix’s packaging development team validated HBM5 with TSMC **from the initial design stage**, and names award recipients **Park Jin-woo** (Packaging Product Team) and **Lee Jae-sik** (Advanced Packaging Research). It also notes CoWoS as the packaging path that combines HBM and GPUs on a silicon interposer for high-performance AI accelerators, and that major AI accelerators are currently packaged using CoWoS — reinforcing why early HBM5–CoWoS co-validation matters even before HBM5 volume. Product colour is consistent with BusinessKorea (36GB 12Hi HBM4 + 96GB SOCAMM2 for Vera Rubin; 256GB 3DS RDIMM / 64GB 1c RDIMM / 128GB MRDIMM; PEB210 E1.S / PS1101 E3.S / PEB210 M.2). Treat BusinessKorea as the `source:` of record; use The Elec for corroboration and the “eighth-generation / initial design stage” phrasing only.

Optional enrichment from SK hynix’s own English newsroom post (Sept. 28) — **not** substituted into `source:` — aligns on award category, Vera Rubin attach (HBM4 around Rubin GPU; SOCAMM2 as Vera CPU main memory), the adjacent HBM4E / 16Hi HBM4 / HBM3E / 192GB SOCAMM2 lineup, “world’s first” framing for the **1c 64GB RDIMM**, and Park’s **509EB → 1,933EB / ~3.8×** PCIe eSSD projection plus Gen 6/7 chiplet–UCIe roadmap. Newsroom colour also notes SK hynix has used TSMC processes for SSD controllers since PCIe Gen 3 and mentions **HBF** (High Bandwidth Flash) as a discussed memory layer between HBM and SSD in the PCIe presentation — adjacency only; do not invent an HBF product commit from this note.

Net for the book: **000660** gets a next-node **CoWoS co-design / Partner-of-the-Year** signal plus a live **Rubin HBM4 + SOCAMM2** showcase; **DRAM** sleeve gets server-DRAM / 1c / MRDIMM / 3DS capacity colour under the same AI-infra booth; **NVDA** gets attach confirmation that SK hynix memory is what the company put on the Vera Rubin demo floor — not a Nvidia IR volume or allocation print. No conviction or status change.

## Evidence

| Item | Figure / fact | Provenance |
|---|---|---|
| Event | TSMC **OIP Conference**, Santa Clara, **Sept. 23** (local) | [web: businesskorea.co.kr] |
| Company disclosure date | SK hynix said **Sept. 28** | [web: businesskorea.co.kr] |
| Award | **Partner of the Year**, category **3DFabric-HBM Integration** | [web: businesskorea.co.kr] |
| Award streak | **Second consecutive year** | [web: businesskorea.co.kr] / [web: thelec.net] |
| Award substance | Joint validation of **HBM5** on TSMC **CoWoS** (2.5D) | [web: businesskorea.co.kr] |
| HBM5 generation label (alt) | **Eighth-generation** HBM | [1×: thelec.net] |
| Co-design timing | Validated with TSMC from **early / initial design stage** of HBM5 | [web: businesskorea.co.kr] / [web: thelec.net] |
| OIP participation history | SK hynix in OIP forums since **2024** | [web: businesskorea.co.kr] |
| Vera Rubin memory (demo) | **12-layer 36GB HBM4** + **96GB SOCAMM2** | [web: businesskorea.co.kr] |
| HBM4 role (framing) | High-bandwidth data path around **Rubin GPU** | [web: businesskorea.co.kr] |
| SOCAMM2 role (framing) | Main memory for **Vera CPU** (LPDRAM AI-server module) | [web: businesskorea.co.kr] |
| Adjacent HBM lineup | **12Hi 48GB HBM4E**; **16Hi 48GB HBM4**; **12Hi 36GB HBM3E** | [web: businesskorea.co.kr] |
| Adjacent SOCAMM | **192GB SOCAMM2** displayed | [web: businesskorea.co.kr] |
| Server DRAM | **256GB 3DS RDIMM**; **128GB MRDIMM**; **64GB RDIMM** on **1c** (10nm-class 6th gen) | [web: businesskorea.co.kr] |
| eSSD products | **PEB210 E1.S** (DLC); **PS1101 E3.S** (first **QLC** eSSD) | [web: businesskorea.co.kr] |
| PCIe eSSD market projection | **509EB (2026) → 1933EB (2030)** ≈ **3.8×** (Park Dae-sik) | [web: businesskorea.co.kr] |
| SSD controller roadmap | Chiplet + **UCIe** for **PCIe Gen 6 / Gen 7** | [web: businesskorea.co.kr] |
| Award recipients (alt) | Park Jin-woo (PKG Product); Lee Jae-sik (Advanced PKG Research) | [1×: thelec.net] |
| CoWoS role (alt) | Combines HBM + GPU on silicon interposer; major AI accelerators use CoWoS | [1×: thelec.net] |
| Absent | HBM5 volume / timing guidance; Nvidia IR allocation; SK hynix vs Samsung HBM share; CoWoS wafer starts; ASP | [est. — not in sources] |

Relevant vault links: [[Theses/000660 - SK Hynix]] (primary — HBM5–CoWoS co-design + HBM4/Rubin/SOCAMM2 attach); [[Theses/NVDA - Nvidia]] (Vera Rubin demo floor attach — not a volume print); DRAM sector sleeve (server DRAM / 1c / MRDIMM / 3DS colour under the same booth). TSMC is the packaging landlord in the award, not a book ticker here.

Also reported by: [The Elec](https://www.thelec.net/news/articleView.html?idxno=14233) (HBM5 as 8th-gen; initial-design-stage validation; named award recipients — `source:` remains the BusinessKorea URL). Optional company post: [SK hynix Newsroom](https://news.skhynix.com/en/tsmc-oip-conference-2026/) (aligned product/award colour; HBF mention in PCIe talk only).

## Contradiction Check

**Supports** [[Theses/000660 - SK Hynix]] on the structural claim that **advanced packaging co-design with TSMC is a durable HBM franchise input** — Partner of the Year two years running in **3DFabric-HBM Integration**, this year specifically for **early-stage HBM5–CoWoS validation**, is consistent with a supplier that wins by locking packaging compatibility ahead of the volume node, not only by shipping the current stack. The Vera Rubin booth (12Hi 36GB HBM4 + 96GB SOCAMM2) also **supports** the live-book HBM4 / SOCAMM attach narrative already watched against [[Theses/NVDA - Nvidia]] Rubin cadence.

**Challenges the soft “HBM5 is only far-roadmap vapour” read** that treats next-node headlines as non-binding until qualification or revenue disclosure. The award is explicitly for **HBM5 validation on CoWoS from early design**, which is earlier in the fuse than a shipment print but later than pure slideware — it is a **partner-selection / packaging-compatibility** signal. Do not over-read it as HBM5 mass-production timing, Nvidia POR confirmation for HBM5, or a share shift versus Samsung/Micron.

**Does not** by itself change 000660 ASP, HBM bit mix, CoWoS allocation shares, or NVDA GPU shipment cadence. No MW, no wafer starts, no customer PO, no stack-yield figures. **Caveats:** (1) Partner of the Year is TSMC ecosystem recognition, not a Nvidia IR or SK hynix earnings disclosure; (2) Vera Rubin on the booth is a **product showcase**, not disclosed attach volumes or exclusive supply; (3) The Elec’s “eighth-generation HBM” label and named recipients are single-source corroboration — keep tagged; (4) Park’s **3.8× / 509→1933EB** eSSD projection is a company presentation estimate, not a third-party consensus; (5) HBF appears only in optional newsroom colour around the PCIe talk — do not invent an HBF SKU. No conviction or status change implied; flag for `/sync` Log/RR only on [[Theses/000660 - SK Hynix]] HBM roadmap / TSMC packaging co-design and [[Theses/NVDA - Nvidia]] Rubin memory-attach narrative.

## Source Excerpts

> "At this event, SK hynix received the Partner of the Year award in the “3DFabric-HBM Integration” category in recognition of its collaborative achievement in validating HBM5 based on TSMC’s 2.5D advanced packaging technology, “Chip on Wafer on Substrate (CoWoS).” It marked the company’s second straight year receiving the award following last year."

> "SK hynix and TSMC have jointly validated packaging compatibility and performance since the early stages of HBM5 development."

> "In particular, it unveiled NVIDIA’s next-generation superchip “Vera Rubin” equipped with SK hynix’s 12-layer 36GB HBM4 and 96GB SOCAMM2. HBM4 rapidly delivers the data required for large-scale computing around the Rubin GPU, while SOCAMM2, a low-power DRAM-based memory module for AI servers, serves as the main memory for the Vera central processing unit, or CPU."

> "Also displayed nearby were next-generation products including 12-layer 48GB HBM4E, 16-layer 48GB HBM4, 12-layer 36GB HBM3E, and 192GB SOCAMM2."

> "Park Dae-sik, principal in charge of PCIe design at SK hynix, projected that the PCI Express-based eSSD market would grow about 3.8 times, from 509EB in 2026 to 1933EB in 2030, as AI infrastructure expands."

> "SK hynix’s packaging development team validated HBM5 with TSMC from the initial design stage." — The Elec

Also reported by: [The Elec](https://www.thelec.net/news/articleView.html?idxno=14233) (same OIP / HBM5–CoWoS Partner of the Year story; used for eighth-generation label, initial-design-stage phrasing, and named award recipients — `source:` remains the BusinessKorea URL).
