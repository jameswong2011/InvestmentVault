---
date: 2026-09-13
tags: [research, daily-intel-triage, news, Memory, AI-Accelerators, 000660, NVDA]
sector: Memory Semiconductors / AI Accelerators
ticker: 000660
source: 'https://www.techtimes.com/articles/327400/20260912/positron-ai-raises-875m-prove-commodity-memory-can-beat-hbm-inference.htm'
source_type: news
propagated_to: [000660, NVDA]
---

# Positron Raises $875M at $5B to Prove LPDDR Can Beat HBM in Inference

## Thesis Delta
Consensus still prices AI inference memory as an **HBM-attach + CoWoS scarcity** problem — peak terabytes-per-second on GPU packages, SK Hynix/Samsung as the scarce stack suppliers, and Nvidia Rubin as the bandwidth reference — so High-weight [[Theses/000660 - SK Hynix]] stays an HBM-cycle / share story and Medium-weight [[Theses/NVDA - Nvidia]] stays a CUDA + HBM system-moat story. TechTimes (12 September 2026; Jackie Manning), synthesizing Positron's 10 September PR Newswire round, implies the opposite architecture for *decode*: commodity **LPDDR5X** on a purpose-built inference ASIC (Asimov, TSMC N3P, tapeout late 2026 / production **H2 2027**) can match *effective* HBM throughput if utilization is >90% vs claimed <30% on GPU decode — and $875M at a $5B post-money (Dylan Patel / SemiAnalysis Capital on the board; Atlas already >50 racks at OCI) is capital voting that path. High colour for 000660 **HBM attach intensity** if LPDDR inference works at frontier scale; Medium colour for NVDA **inference competitive architecture** (Atlas@OCI; Register peak-BW math still favours Rubin). Soft LPDDR bit-demand colour only (SK Hynix named as LPDDR supplier alongside Samsung/Micron) — **no MU thesis invent**; Micron not in the Live Portfolio Holdings table. No conviction or status change.

## Summary
TechTimes' Jackie Manning piece (published 12 September 2026, 8:32 AM EDT) is the primary long-form read of Positron AI's $875 million Series C at a **$5 billion post-money** valuation — roughly a fivefold step-up from the **$1 billion-plus** mark after a **$230 million Series B in February 2026**. The financing closed Wednesday relative to the round's announcement window; PR Newswire's company release is dated **10 September 2026** and is used here only for Evidence/Excerpts corroboration (tranche split, board seats, Atlas customer names, Asimov/Titan specs). Capital funds Asimov tapeout on **TSMC N3P** (late 2026), a **2 MW+** engineering data center / emulation platform, and Titan production ramp in **H2 2027**. Asimov's defining choice is **LPDDR5X** — commodity mobile DRAM — rather than HBM on CoWoS. Timing colour in the TechTimes frame: the round landed **two days after** Qualcomm and Amazon disclosed a multi-generational **LPDDR-based inference** partnership worth **up to $60 billion** in purchases, which the article treats as independent validation of the same memory-class bet.

The mechanism argument is utilization, not datasheet peak. TechTimes walks prefill (compute-bound, parallel) versus decode (memory-bound, sequential KV-cache reads). Positron claims GPU inference decode typically realizes **<30%** of available memory bandwidth, while its memory-first architecture targets **>90%**. If both hold in production, effective bandwidth can converge even when peak HBM numbers dwarf LPDDR. The same article immediately qualifies the claim: company-stated, **unverified by third parties**; Tom's Hardware (July 2025) said Atlas vs H200 DGX comparisons "require verification by a third party"; The Register's earlier analysis put Asimov's design target at roughly **2.76 TB/s** realizable versus ~**22 TB/s** peak HBM on Rubin — and notes that even at 30% GPU utilization Rubin would still be ~**2.4×** faster. Every Asimov performance figure is a **design target**, not silicon: the chip has **not taped out**.

Capacity and packaging are the complementary half. Asimov targets **288 GB to 2,304 GB** per chip (upper end via **CXL** expansion); Titan packs **four to eight** Asimov chips to serve models **>16 trillion parameters** and context windows **>10 million tokens** in a single node. Organic substrate replaces CoWoS silicon interposer. TechTimes contrasts Nvidia H100 **80 GB** HBM3, H200 **141 GB** HBM3e, and Rubin targeting **288 GB** HBM4 after a reported scale-back from a **1 TB** HBM4E ask (Forest Baskett / NEA cites ~**192 GB** on Rubin Ultra). Atlas — the shipping first generation — is already at **Oracle Cloud Infrastructure in >50 racks**, with Parasail drawing capacity; Jump Trading and i3d.net are named production customers; Cloudflare tested in 2025. Tom's Hardware-relayed Atlas claim: **280 tok/s/user** on Llama 3.1 8B in a **2,000 W** envelope vs ~**180** for an eight-way H200 DGX — again flagged as needing third-party verification and covering Atlas, not Asimov.

Financing and competitive field close the piece. Two tranches: **$375M Series C** at **$3.5B pre-money** (co-led NEA, Andra Capital, Atreides, Valor, SemiAnalysis Capital) and **Series C-1 up to $500M** led by NEA and **Jim Clark**; board adds Baskett, Gavin Baker, Thomas Jermoluk, and Dylan Patel. Gartner colour (August 2026): inference spend **$23.3B** vs training **$19B**; AI-optimized infrastructure **+96% YoY to $42.3B**; HBM demand ~**60%/yr**. Peer LPDDR inference is not Positron-only: Intel Crescent Island up to **480 GB** LPDDR5X (air-cooled **350 W**), Qualcomm AI200 up to **768 GB** LPDDR (AWS deal), Samsung **LPDDR5X-PIM** at Hot Chips 2026. Positron's differentiator claim is purpose-built inference ASIC + utilization thesis, not a GPU/CPU retrofit. Installed base remains small (**~50 racks** at one hyperscaler) versus Nvidia's multi-cloud fleet; Groq licensed inference tech to Nvidia in **December 2025**. For the book: High 000660 watches whether H2'27 LPDDR inference **detaches HBM attach** from a growing inference dollar pool; Medium NVDA watches whether Atlas→Asimov becomes a credible tokens/$ / tokens/W alternative in air-cooled enterprise racks — claims still unverified at Asimov silicon.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Round size / valuation | $875M Series C; $5B post-money | [web: techtimes.com] / [web: prnewswire.com] |
| Prior round | $230M Series B (Feb 2026); ~$1B+ then valuation; ~5× step-up | [web: techtimes.com] |
| Tranche split | $375M Series C @ $3.5B pre; Series C-1 up to $500M (NEA + Jim Clark) | [web: techtimes.com] / [web: prnewswire.com] |
| Co-leads / board | NEA, Andra, Atreides, Valor, SemiAnalysis Capital; board: Baskett, Baker, Jermoluk, Patel | [web: techtimes.com] / [web: prnewswire.com] |
| Asimov process / timing | TSMC N3P; tapeout late 2026; production H2 2027 | [web: techtimes.com] / [web: prnewswire.com] |
| Memory class | LPDDR5X (not HBM); organic substrate (not CoWoS Si interposer) | [web: techtimes.com] |
| Asimov capacity | 288 GB – 2,304 GB/chip (upper via CXL) | [web: techtimes.com] / [web: prnewswire.com] |
| Titan config | 4–8 Asimov chips; >16T params; >10M-token context / node | [web: techtimes.com] / [web: prnewswire.com] |
| Utilization claim | GPU decode <30% BW used; Positron >90% (company-stated) | [web: techtimes.com] / [1×: Positron] |
| Register peak-BW math | Asimov ~2.76 TB/s realizable vs Rubin ~22 TB/s peak; ~2.4× Rubin edge at 30% GPU util | [web: techtimes.com] / [1×: The Register via TechTimes] |
| Verification status | Asimov figures = design targets; chip not taped out; Atlas vs H200 needs 3P verify (Tom's Hardware Jul 2025) | [web: techtimes.com] |
| Atlas deploy | >50 racks at OCI; Parasail; Jump Trading; i3d.net | [web: techtimes.com] / [web: prnewswire.com] |
| Atlas tok/s claim | 280 tok/s/user Llama 3.1 8B @ 2 kW vs ~180 eight-way H200 DGX | [web: techtimes.com] / [1×: Tom's Hardware via TechTimes] |
| Rubin Ultra HBM colour | Reportedly scaled 1 TB HBM4E → ~192 GB (Baskett / NEA) | [web: techtimes.com] / [web: prnewswire.com] |
| Nvidia capacity refs | H100 80 GB HBM3; H200 141 GB HBM3e; Rubin ~288 GB HBM4 (post scale-back) | [web: techtimes.com] |
| Gartner Aug 2026 | Inference $23.3B vs training $19B; AI infra +96% YoY → $42.3B | [web: techtimes.com] / [1×: Gartner via TechTimes] |
| HBM demand growth | ~60%/yr; CoWoS scarce | [web: techtimes.com] |
| LPDDR suppliers named | SK Hynix, Samsung, Micron (commodity scale) | [web: techtimes.com] |
| Adjacent LPDDR inference | Intel Crescent Island ≤480 GB LPDDR5X / 350 W; Qualcomm AI200 ≤768 GB LPDDR; Samsung LPDDR5X-PIM (Hot Chips 2026) | [web: techtimes.com] |
| Qualcomm–Amazon deal (timing) | Multi-gen LPDDR inference partnership; up to $60B purchases; ~2 days before Positron round | [web: techtimes.com] |
| Capex use | Asimov tapeout; 2 MW+ eng DC/emulation; Titan ramp + LPDDR5X supply commitments | [web: techtimes.com] / [web: prnewswire.com] |
| Field / installed base | vs Cerebras, d-Matrix, Tenstorrent, FuriosaAI, Rebellions; ~50 racks vs Nvidia multi-cloud; Groq→NVDA license Dec 2025 | [web: techtimes.com] |
| Cooling | Air- or liquid-cooled; varying rack densities | [web: techtimes.com] / [web: prnewswire.com] |
| Primary URL | https://www.techtimes.com/articles/327400/20260912/positron-ai-raises-875m-prove-commodity-memory-can-beat-hbm-inference.htm | [web: techtimes.com] |
| Second source (Evidence only) | https://www.prnewswire.com/news-releases/positron-ai-raises-875-million-at-a-5-billion-valuation-to-bring-its-next-generation-inference-silicon-to-market-302874601.html | [web: prnewswire.com] |

## Contradiction Check
**Challenges (conditional, H2'27)** [[Theses/000660 - SK Hynix]] HBM-attach / scarcity framing that underwrites the High book weight: if Positron-class LPDDR inference ASICs deliver competitive tokens/$ without CoWoS HBM, incremental inference dollars can grow while **HBM bits-per-inference-watt** fall — a soft attach-risk distinct from Insight #1's Samsung *share* path and Insight #2's MR-MUF vs hybrid-bonding packaging race. Soft offset inside the same thesis: TechTimes explicitly lists **SK Hynix as an LPDDR5X supplier** alongside Samsung and Micron, so a successful LPDDR inference wave is not pure HBM-negative for 000660's commodity DRAM book — it is a **mix / ASP / attach** question, not an automatic kill. **Does not fire** → HIGH (Rubin ≥60% + HBM4E sole-source + Kinex 16-Hi + Namics), → LOW (Samsung >35% Rubin allocation + HBM price −>10% YoY H1 2026), or → CLOSE (CXMT + Samsung HBM5 hybrid yield). No Rubin allocation print, no HBM ASP print, no packaging-yield print in this source.

**Challenges / extends** [[Theses/NVDA - Nvidia]] Bear Case ASIC-inference and Risk #7 (inference architecture disruption; Groq LPX already logged): Atlas at OCI is a named hyperscaler production beachhead, and the utilization thesis attacks GPU decode bandwidth *efficiency* rather than CUDA library inheritance. Counterweights already in the TechTimes piece itself — Register peak-BW math still favours Rubin even at 30% utilization; Asimov unverified / pre-tapeout; Atlas tok/s claim needs third-party verification; installed base ~50 racks. Baskett's Rubin Ultra **1 TB → ~192 GB** HBM4E colour is investor-cited scarcity narrative, not an Nvidia primary disclosure in this article — treat as single-path colour already consistent with vault 8-Hi / density notes, not a new allocation fact. Does **not** rewrite CUDA moat for training or general-purpose dynamic workloads; scope is memory-first *inference decode* silicon aimed at H2 2027.

**Soft / non-book.** Micron appears only as a named LPDDR commodity supplier in the TechTimes architecture section — **do not invent a MU thesis delta**; MU is not in the Live Portfolio Holdings table this note targets. Qualcomm–Amazon $60B LPDDR partnership and Intel/Qualcomm/Samsung LPDDR inference peers are **field validation** that the architectural debate is industry-wide, not Positron-idiosyncratic. Mental-model lenses: Semiconductors architecture remap (peak BW → utilization + capacity + cooling envelope); Perez install/frenzy (inference spend crossing training). Confirm: independent Asimov silicon benchmarks post-tapeout; OCI/Parasail utilization and tokens/$ vs Rubin/Blackwell racks; LPDDR5X ASP/bit demand prints if inference ASICs scale. Refute: third-party decode BW shows GPU util ≫30% or Asimov ≪90%; Titan fails air-cooled tok/$ vs HBM GPU at frontier context; HBM attach per inference token stays rigid through 2028. No conviction or status change.

## Source Excerpts
> "Positron AI announced Wednesday the close of an $875 million Series C financing round at a $5 billion post-money valuation — a roughly fivefold increase from the $1 billion-plus valuation the company held after its $230 million Series B in February 2026." [web: techtimes.com]

> "GPU inference deployments … typically achieve less than 30 percent of their available memory bandwidth during inference decode, according to Positron's own claims. Positron says its memory-first architecture achieves over 90 percent." [web: techtimes.com]

> "The Register's analysis earlier this year calculated that Asimov's design target of approximately 2.76 terabytes per second of realizable bandwidth compares to roughly 22 terabytes per second of peak HBM bandwidth in Nvidia's Rubin accelerator. Even at 30 percent GPU utilization, Rubin's memory system would be roughly 2.4 times faster." [web: techtimes.com]

> "Asimov is designed to carry between 288 gigabytes and 2,304 gigabytes of memory per chip … Titan … designed to serve models exceeding 16 trillion parameters with context windows beyond 10 million tokens in a single node." [web: techtimes.com]

> "Its first-generation Atlas inference system is already deployed at Oracle Cloud Infrastructure in more than 50 racks … Jump Trading and i3d.net are also confirmed Atlas production customers." [web: techtimes.com]

> "the system claimed 280 tokens per second per user on the Llama 3.1 8B benchmark in a 2,000-watt power envelope, compared to roughly 180 tokens per second per user for an eight-way Nvidia DGX H200 server. That comparison requires third-party verification." [web: techtimes.com]

> "the Rubin Ultra GPU reportedly scaled back from a terabyte of HBM4E memory to approximately 192GB because the supply simply wasn't available." [web: techtimes.com]

> "LPDDR5X is produced at commodity scale by multiple suppliers including SK Hynix, Samsung, and Micron." [web: techtimes.com]

> "Funding will support the Asimov silicon tapeout and Titan system production ramp, following Positron's 50-plus-rack Atlas deployment at Oracle Cloud Infrastructure." [web: prnewswire.com]

> "Positron's architecture addresses the real constraint — memory — without depending on HBM or advanced packaging for its next-generation systems." — Dylan Patel [web: techtimes.com] / [web: prnewswire.com]
