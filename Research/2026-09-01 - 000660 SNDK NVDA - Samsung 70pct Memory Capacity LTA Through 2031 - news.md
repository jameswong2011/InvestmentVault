---
publish: false
date: 2026-09-01
tags: [research, daily-intel-triage, news, Memory, HBM, 000660, SNDK, NVDA]
sector: DRAM & HBM
ticker: 000660
source: 'https://wccftech.com/samsung-locks-70-of-memory-capacity-into-2031-deals-long-term-hbm-deals-run-5x-cheaper-than-spot-as-ai-demand-chokes-the-dram-market/'
propagated_to: [000660, SNDK, NVDA]
source_type: news
---

# Samsung Locks 70% of Memory Capacity Into 2031 LTAs; HBM Spot Runs ~5x Contract (SEDaily via Wccftech)

## Thesis Delta
Consensus still models the HBM/DRAM complex as a 2026–27 allocation contest that mean-reverts once Samsung and Micron fill cubes ([[Theses/000660 - SK Hynix]] Outstanding Q5: Goldman 25% 2026 oversupply and a 10–15% HBM price drop) and treats long-term agreements as the 3–5-year CSP contracts already in that file's Mental Models L1, without a published Samsung coverage ratio or a tenor past the current cycle. Ramish Zafar at Wccftech, relaying SEDaily, says Samsung has booked **70% of its memory production capacity** into LTAs lasting **as far as 2031**, that HBM spot is **as much as 5×** the contracted price, that named counterparties include Microsoft, NVIDIA and Google, and that HBM4's extra DRAM layers are choking non-HBM DRAM output so both Korean makers are considering incremental fabs (Samsung converting Pyeongtaek S5 foundry to memory; SK hynix a joint factory with an unnamed Japanese firm). That is a Samsung **coverage-and-duration** print plus a two-tier HBM price tape (36GB HBM3E spot ₩2.87M vs LTA ₩500–700k), not an Nvidia Rubin unit split and not an SK Hynix book. It **supports** 000660 L1 (contracted markets, cyclicality dampened by demand visibility) and **challenges Q5 on duration**; named NVIDIA-on-Samsung LTAs through 2031 are Insight #1 dual-source pressure without firing LOW (Samsung >35% of the first two Rubin quarters). For [[Theses/SNDK - SanDisk]] the S5 foundry→memory conversion is a different supply vector than the NAND-tool-to-DRAM conversion already in §Industry Context. For [[Theses/NVDA - Nvidia]] Risk #4 (HBM supply) eases via a named Samsung lock, while the 5× spot/LTA gap is a BOM advantage versus uncontracted buyers. Single-source Korean trade press. No conviction or status change.

## Summary
Wccftech (Ramish Zafar, relaying SEDaily) writes that AI HBM demand has led Samsung to book 70% of its memory production capacity under long-term agreements, with those contracts running as far as 2031 and offering customers "significant price reductions" against an HBM spot market that is as much as five times the LTA price [1×: SEDaily via wccftech.com]. The 70% figure is Samsung's **memory** book, not a disclosed HBM-only share and not SK hynix's book: the remaining ~30% is the only Samsung capacity the piece leaves uncommitted [est. residual = 100% − 70%]. Named LTA counterparties are Microsoft, NVIDIA and Google [1×: SEDaily via wccftech.com]. Analysts cited in the relay treat LTAs as a new feature of the memory market that has "removed the cyclicality" by giving suppliers visibility into demand — the same contracted-markets claim already sitting in 000660 Mental Models L1, now with a Samsung coverage ratio (70%) and a far date (2031, ~5 years from this note [est.]) rather than the thesis's generic 3–5-year CSP tenor.

The price tape is the load-bearing quantitative add. SEDaily puts the **spot** price of a 36GB HBM3E module at roughly **₩2.87 million** and the price of similar products **inside LTAs at ₩500,000–700,000** [1×: SEDaily via wccftech.com]. That range is 4.10× at the expensive contract end (₩2.87M / ₩700k) and 5.74× at the cheap contract end (₩2.87M / ₩500k), which is what the "as much as five times" headline is doing [est.]. A two-tier market follows directly: Microsoft / NVIDIA / Google pay the contracted ₩500–700k band on locked Samsung bits, while anyone buying residual Samsung supply or uncontracted cubes pays toward ₩2.87M. The piece then says prices "further rise" for an **HBM4 model with 16 DRAM layers at roughly ₩4.8 million** [1×: SEDaily via wccftech.com]. That ₩4.8M print is **ambiguous as to spot versus LTA**: the more natural read is a spot ladder (₩4.8M / ₩2.87M ≈ 1.67× the HBM3E 36GB spot [est.]), because a ₩4.8M *contract* would be 6.9–9.6× the HBM3E LTA band and the article does not say that. Do not collapse ₩4.8M into the LTA column.

The DRAM-choke mechanism is reverse scaling, stated in factory language rather than bit-penalty multiples. An HBM module is assembled from several DRAM modules packed together; as makers shift to HBM4, which uses more DRAM layers per module than older generations, overall DRAM output available for non-HBM use cases falls and the DRAM market tightens [1×: SEDaily via wccftech.com]. That is the same wafer-reallocation channel already logged from the client-DIMM side in [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]] (HBM/server wafers starve client DIMMs) and from the CSP-BOM side in [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]]. What this clip adds is Samsung's *response* to that choke: both Korean manufacturers are considering further memory-capacity expansion. Samsung is reportedly considering converting the **S5 foundry at its Pyeongtaek campus** into a memory manufacturing facility; SK hynix is "interested in collaborating with a Japanese firm to establish a joint factory" [1×: SEDaily via wccftech.com]. Both are **considering / interested**, not approved capex or a 2026 bit print. S5 is a logic foundry line being studied for memory conversion — incremental memory wafers from a foundry footprint, not the NAND-tool-removal-to-DRAM conversion already in the SNDK industry section. The Japanese JV partner is unnamed; do not fill in Kioxia, Rapidus, or a materials vendor.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Date / byline | Wccftech relay of SEDaily; Ramish Zafar | [web: wccftech.com] |
| Samsung memory capacity under LTAs | 70% of memory production capacity booked | [1×: SEDaily via wccftech.com] |
| Implied Samsung uncommitted residual | ~30% of Samsung memory capacity | [est. from 100% − 70%] |
| LTA tenor | Lasting as far as 2031 (~5 years from this note) | [1×: SEDaily via wccftech.com]; [est. tenor] |
| Named LTA counterparties | Microsoft, NVIDIA, Google | [1×: SEDaily via wccftech.com] |
| HBM spot vs LTA (headline) | Spot as much as 5× the LTA price | [1×: SEDaily via wccftech.com] |
| 36GB HBM3E module, spot | ~₩2.87 million | [1×: SEDaily via wccftech.com] |
| Similar product, LTA | ₩500,000–700,000 | [1×: SEDaily via wccftech.com] |
| Spot / LTA multiple at band edges | 4.10× (vs ₩700k) to 5.74× (vs ₩500k) | [est. from SEDaily won prints] |
| HBM4 16-layer module | ~₩4.8 million (spot vs LTA not labelled; treat as spot-ladder unless a primary says otherwise) | [1×: SEDaily via wccftech.com] |
| HBM4 16-Hi vs HBM3E 36GB spot | ~1.67× if both are spot (₩4.8M / ₩2.87M) | [est.] |
| DRAM-choke mechanism | HBM cube = stacked DRAM; HBM4 uses more layers → less non-HBM DRAM output | [1×: SEDaily via wccftech.com] |
| Samsung capacity response | Considering converting Pyeongtaek S5 foundry → memory manufacturing | [1×: SEDaily via wccftech.com] |
| SK hynix capacity response | Interested in a joint factory with an unnamed Japanese firm | [1×: SEDaily via wccftech.com] |
| Analyst claim in the piece | LTAs have "removed the cyclicality" via demand visibility | [1×: SEDaily via wccftech.com] |
| Source quality | Secondary English relay of Korean trade press (SEDaily); not a Samsung IR or 000660 disclosure | [est.] |

Won figures are as printed. No USD conversion is in the extract; do not back into dollars off an assumed FX print. The 70% is Samsung memory capacity, not SK hynix coverage, not a Rubin SKU split, and not NAND NBM coverage for SNDK.

## Contradiction Check
**Supports** [[Theses/000660 - SK Hynix]] Mental Models L1 (contracted markets; CSPs on 3–5-year LTAs, SK Hynix removed price caps Jul 2) with a Samsung **coverage ratio (70%)** and a **2031** far date the thesis did not have; the analysts in this piece name the same cyclicality-dampening mechanism. **Challenges** Outstanding Q5 (Goldman 25% 2026 oversupply, 10–15% HBM price drop) on duration and structure, not on 2026 realised contract ASP: 70% locked through 2031 is not a 2026 dump, and a 5× spot/LTA gap is the opposite of a glut tape, but spot ₩2.87M can coexist with cheaper contracted ASP, so Q5 is not retired. **Competitive pressure, not a trigger, on Insight #1** (dual-source recovery), Risk #1 / Outstanding Q1 (Samsung Rubin allocation), and Risk #11 (HBM4 ~80% golden yield): Microsoft / NVIDIA / Google on Samsung LTAs through 2031 is the dual-source path, not an Nvidia Q3 Rubin % print. HIGH / LOW / CLOSE stay unfired — LOW cannot fire where spot HBM3E is 4–6× contract and no Rubin split is given. Do not invert the Mental Models role-reversal off this clip: if Samsung's locked 70% is the cheap ₩500–700k band, Samsung is selling visibility at a discount to spot while residual bits clear toward ₩2.87M; this article does not quote an SK hynix contract price. Risk #6 (commodity DRAM down-cycle while HBM stays strong) is the other way — HBM4 layer-count tightens non-HBM DRAM, the mix-plus-scarcity read in [[Research/2026-08-30 - 000660 SNDK - 64GB DDR5 Kit 1118 AI Datacenters Eat Supply - news]]. S5 conversion and the unnamed Japan JV are the #15 / VLM supply-response clock (Yongin / long-range capex, 2028+); "considering" / "interested" do not move 2026–27 bits.

**Supports** [[Theses/SNDK - SanDisk]] Insight #2 only as sector-structure colour: SNDK's $93.9B NBM / 10 agreements / ~50% of FY27 bits is the NAND analogue of Samsung's 70% memory lock; this clip does not confirm or floor-test that book, and the 5× gap is HBM, not a SanDisk LTA. **Challenges, softly, SNDK §Industry Context** (NAND deficit protected by Samsung removing NAND tools for DRAM): S5 is a **foundry** (logic) conversion into memory, so incremental DRAM/HBM wafers would not have to come out of NAND. Japan JV partner unnamed — not Flash Ventures, Kitakami, or Kioxia. HBF (Insight #1, Outstanding Q1/Q4) is not in the article. SNDK has no Conviction Triggers. Do not read Microsoft/Google as Stargate qualification.

**Supports** [[Theses/NVDA - Nvidia]] Risk #4 (HBM supply; Samsung dual-source already opening) by naming NVIDIA as a Samsung LTA customer to 2031 — insurance, not a Rubin mix. If NVIDIA sits in the cheap band, the 5× gap is a BOM advantage versus uncontracted buyers, adjacent to [[Research/2026-08-28 - 000660 SNDK 285A NVDA - Memory 68pct Capex NVIDIA 15pct Server Hike - news]], not a CUDA/ASIC answer. NVDA has no Conviction Triggers. ₩4.8M HBM4 16-Hi is stack-cost colour next to [[Research/2026-08-29 - NVDA 000660 - Samsung 8-Layer HBM4E for NVHBM - news]]; this clip does not adjudicate 8-Hi versus 16-Hi. Lenses: L1, #1, #15 supply-response; #8 only as reverse scaling. Single-source SEDaily via Wccftech until Samsung IR, SK hynix IR, or a second Korean primary. No conviction or status change on 000660, SNDK, or NVDA.

## Source Excerpts
> "The growing demand for high bandwidth memory (HBM) from the AI buildout has led to Samsung having booked 70% of its memory production capacity for long-term agreements (LTAs)… The HBM spot price, which is as much as five times higher than that of the LTAs." [1×: SEDaily via wccftech.com]

> "Newer generations of HBM, such as HBM4, use more DRAM layers per module than older generations, leading to an impact on overall DRAM output available for non-HBM use cases." [1×: SEDaily via wccftech.com]

> "Samsung is reportedly considering converting the S5 foundry at its Pyeongtaek campus into a memory manufacturing facility, while SK hynix is interested in collaborating with a Japanese firm to establish a joint factory." [1×: SEDaily via wccftech.com]

> "Samsung has booked as much as 70% of its production capacity to cater to long-term agreements for memory chip supply lasting as far as 2031… Among Samsung's customers for the LTAs are Microsoft, NVIDIA and Google." [1×: SEDaily via wccftech.com]

> "The spot price of a 36GB HBM3E module is roughly 2.87 million Korean won, the price of similar products in the LTAs ranges between 500,000 and 700,000 won. The prices further rise for an HBM4 model with 16 DRAM layers, as they sit at roughly 4.8 million won." [1×: SEDaily via wccftech.com]
