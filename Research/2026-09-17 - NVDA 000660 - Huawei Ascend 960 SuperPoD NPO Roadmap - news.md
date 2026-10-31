---
date: 2026-09-17
tags: [research, daily-intel-triage, news, Compute & AI, NVDA, 000660]
sector: Compute & AI
ticker: NVDA
propagated_to: [NVDA, 000660]
source: 'https://wccftech.com/huawei-ascend-960dt-960pr-2027-970-2028980-2028-superpods-ai/'
source_type: news
---

# Huawei Ascend SuperPods AI roadmap at Connect

## Thesis Delta

Consensus still prices China Ascend as **structurally years behind** Nvidia on process, CUDA, and legal advanced HBM — so roadmap slides are discounted as aspirational, and the HBM gate (Dec 2024 US advanced-HBM controls + grey-market premium) is assumed to keep Ascend volume capped into 2027–28. Huawei Connect 2026 coverage (Wccftech primary specs; TechCrunch / ZeroHedge / SEDaily / TechNode, all 17 Sep 2026) instead pulls **Ascend 960DT to Q1 2027** (company: previously Q3 2027 per TechCrunch spokesperson; ~3 quarters early per Nikkei via ZeroHedge), locks a yearly path through **970 (2028) / 980 (2029)**, and pairs it with the first **NPO SuperPoD** (Atlas 960E, Q3 2027) claiming **288 GB HBM per 960DT**, **~1 PB HBM** at SuperPoD scale, and Hi-ONE near-package optics replacing tens of thousands of 800G pluggables. That is a **pulled-forward China system bet + HBM-content signal** for [[Theses/NVDA - Nvidia]] and [[Theses/000660 - SK Hynix]], **not** an independently verified Nvidia-parity print — same-day catch remains production shortage, SuperPoD size cut vs prior 15,488-chip framing, and still-Nvidia training at leading Chinese labs. No conviction or status change.

## Summary

At Huawei Connect 2026 in Shanghai (17 Sep 2026), rotating/acting chairman David Wang (Wang Tao) announced Ascend 960 launching ahead of schedule: training-oriented **960DT in Q1 2027** and inference-oriented **960PR in Q3 2027**, with Ascend **970 in 2028** and **980 in 2029**. A Huawei spokesperson told TechCrunch the prior 960DT plan was **Q3 2027**; ZeroHedge (Bloomberg/Nikkei) frames a **three-quarter** pull-forward from late 2027; SEDaily (Chinese-outlet syndication) says the prior window was **Q4** — sources agree on Q1'27 readiness and disagree slightly on the exact prior quarter. Wang's repeated claim is ~**2×** performance versus Ascend 950 — Huawei's own-line comparison, **not** an independent Nvidia Blackwell/Rubin benchmark.

Wccftech carries the densest claimed silicon table. Ascend **960DT**: new SIMD/SIMT architecture (FP32/HF32/FP16/BF16/FP8/MXFP8/HiF8/MXFP4/HiF4); up to **2 PFLOPS FP8 / 4 PFLOPS FP4**; **288 GB HBM @ 9.6 TB/s** (cited 2.4× Ascend 950 memory bandwidth); **2.2 TB/s** interconnect. Ascend **960PR** (Q3 2027): **2 PFLOPS FP8 / 8 PFLOPS FP4**, leaner **192 GB HBM @ 2.4 TB/s**, same interconnect — inference-skewed FLOPS, less on-package memory. Ascend **970** (2028): **3.6 PFLOPS FP8 / 14 PFLOPS FP4**, 288 GB @ **14.4 TB/s**, interconnect **4.4 TB/s** (Wccftech: bandwidth points beyond HBM3/E). Ascend **980** (2029 preliminary; Wccftech body once slips "2028" but title/table and other wires say 2029): **7.2 PFLOPS FP8 / 28 PFLOPS FP4**, **384 GB HBM @ 38.4 TB/s**, interconnect **8 TB/s**.

The systems story is Atlas **960E SuperPoD** — first SuperPoD with **NPO** via Huawei **Hi-ONE** (**7.2 Tbps**/engine), liquid-cooled, targeting **Q3 2027**. Claimed envelope: **4,096 NPUs**, unified memory, **8 EFLOPS FP8 / 16 EFLOPS FP4**, ~**5,500 Hi-ONE** modules replacing ~**48,000 800G** pluggables (TechNode), **>550 kW** saved, availability **99.8%**, MTBF "doubled." Memory framing splits by counting basis: Wccftech **256 TB unified memory pool**; TechNode **up to 1 PB HBM** — order-of-magnitude consistent with 4,096 × ~192–288 GB on-package aggregate. Versus Atlas 950: ~**2.3×** training / **2.5×** inference throughput on 10T-parameter examples, ~**70%** lower inference latency. Multi-SuperPoD clustering via RoCE/Lingqu framed up to **512,000** accelerators or **1 million** multi-track; Atlas 950 SuperCluster separately up to **256,000** cards (TechCrunch). KV-cache adjacency: OceanStor **M900** — one-hop NPU→SSD, **60 μs** latency (~90% cut), **64 PB** capacity, **40 TB/s** aggregate bandwidth (Wccftech).

The catch (ZeroHedge Bloomberg/Nikkei + TechCrunch Rui Ma): pulled-forward die ≠ shippable Nvidia displacement. Rui Ma flagged prior Atlas 960 SuperPoD talk of **15,488** Ascend 960 chips versus this week's **4,096** — earlier chip, smaller announced SuperPoD. Eric Xu: prioritize Chinese demand, **no broad international expansion**; overseas limited to testing. DeepSeek wants ≥**160,000 Ascend 950DT** that Huawei **cannot yet fulfill**; **950DT** prices raised **~60%** over summer on tight components. Xu cited shortages across optical, storage, and memory; global balance ~**2029**, China ~**2030**. Leading Chinese labs still largely **train on Nvidia**, use domestic more for inference. Morgan Stanley (WSJ/ZeroHedge): China AI chip market **$67B by 2030**, domestic share **86%** (vs <50% in 2025) — market-structure claim, not a Huawei unit print. Wang: **>1,000 SuperPoDs** to **>370** customers (unnamed). Strategy framing across wires: UnifiedBus / Peerium / **11** chip types and Guo Ping's "become Nvidia" software ambition — **system clustering to offset weaker single dies**, not process-node parity.

Vault mechanism: if 960DT ships near **288 GB HBM/card** into China AI buildouts, that is incremental **HBM content** colour for [[Theses/000660 - SK Hynix]] even under sanctions friction — sourcing may stay grey-market / HiBL-HiZQ-branded without disclosed fab path, so not automatic SKH contract revenue. For [[Theses/NVDA - Nvidia]], non-consensus is timeline compression of China's **system-scale** substitute (NPO SuperPoD + yearly Ascend cadence), while consensus "trains on Nvidia / can't build enough / software gap" constraints are explicitly restated same day. Trump–Xi meeting 24 Sep 2026 (TechCrunch) is political adjacency only.

## Evidence

| Claim | Figure / fact | Provenance |
|---|---|---|
| Event / date | Huawei Connect 2026, Shanghai; 17 Sep 2026 | [N sources: wccftech, techcrunch, zerohedge, sedaily, technode] |
| 960DT target | **Q1 2027** (pulled forward) | [N sources] |
| Prior 960DT plan | **Q3 2027** (Huawei spokesperson) | [1×: techcrunch.com] |
| Pull-forward magnitude | **~3 quarters** (Nikkei) | [1×: zerohedge.com / Nikkei] |
| Alt prior schedule | Originally **Q4** next year | [1×: en.sedaily.com] |
| 960PR / 970 / 980 | **Q3 2027** / **2028** / **2029** (980 prelim.) | [N sources] |
| Perf vs predecessor | **~2×** Ascend 950 (Huawei claim; not Nvidia-verified) | [N sources] |
| 960DT compute / HBM | **2 PFLOPS FP8 / 4 PFLOPS FP4**; **288 GB @ 9.6 TB/s**; interconnect **2.2 TB/s**; BW **2.4×** vs 950 | [1×: wccftech.com] |
| 960PR compute / HBM | **2 PFLOPS FP8 / 8 PFLOPS FP4**; **192 GB @ 2.4 TB/s**; interconnect 2.2 TB/s | [1×: wccftech.com] |
| 970 compute / HBM | **3.6 PFLOPS FP8 / 14 PFLOPS FP4**; 288 GB @ **14.4 TB/s**; interconnect **4.4 TB/s** | [1×: wccftech.com] |
| 980 compute / HBM (prelim.) | **7.2 PFLOPS FP8 / 28 PFLOPS FP4**; **384 GB @ 38.4 TB/s**; interconnect **8 TB/s** | [1×: wccftech.com] |
| SuperPoD NPU count | **4,096** NPUs (vs prior talk **15,488**) | [wccftech, technode; prior: techcrunch / Rui Ma] |
| SuperPoD compute | **8 EFLOPS FP8 / 16 EFLOPS FP4** | [2 sources: wccftech, technode] |
| SuperPoD memory framing | Up to **~1 PB HBM** (TechNode); **256 TB** unified pool (Wccftech) | [2 sources — different bases] |
| NPO / Hi-ONE | **7.2 Tbps**/engine; first NPO SuperPoD; ~**5,500** Hi-ONE vs ~**48,000** 800G; **>550 kW** saved; **99.8%** availability | [technode + wccftech] |
| vs Atlas 950 | ~**2.3×** train / **2.5×** infer; ~**70%** lower infer latency; SuperPoD target **Q3 2027** | [1×: wccftech.com] |
| Cluster scale | Up to **512k** / **1M** multi-track; Atlas 950 SuperCluster **256k** | [wccftech + techcrunch] |
| Comm bottleneck | In **100k**-card cluster, chip-to-chip comm **>40%** of training time | [1×: technode.com] |
| OceanStor M900 | **64 PB**; **60 μs**; **40 TB/s**; ~90% latency cut | [1×: wccftech.com] |
| Deployments to date | **>1,000** SuperPoDs to **>370** customers (unnamed) | [zerohedge/Reuters, sedaily] |
| Chip types / MS market | **11** chips; China AI chip market **$67B by 2030**, domestic **86%** (vs <50% in 2025) | [zerohedge, sedaily; MS via WSJ] |
| Supply catch | DeepSeek ≥**160k** 950DT unfulfilled; 950DT **+60%** summer; Xu balance global ~**2029** / China ~**2030**; no broad intl expansion | [1×: zerohedge.com / Bloomberg / Nikkei] |
| Train vs infer | Leading Chinese labs still largely train on **Nvidia**; domestic more for inference | [1×: zerohedge.com / Bloomberg] |
| Software ambition | "Goal is to become Nvidia" (Guo Ping) | [1×: en.sedaily.com] |
| Absences | Independent FLOPS vs Nvidia; process node; HBM vendor/fab for 288 GB; signed 960 volume; CUDA-gap benchmarks | [est. absence] |

## Contradiction Check

**Challenges (named timeline / system-scale):** [[Theses/NVDA - Nvidia]] China-competitive narrative that treats Ascend as permanently lagged and commercially thin into mid-decade — **Q1 2027** 960DT plus NPO SuperPoD with multi-EFLOPS and ~PB-class HBM claims compresses the *announced* China substitute calendar and raises the system-architecture (UnifiedBus / NPO / clustering) threat relative to single-die comparisons. Softly challenges any permanent assumption that "China cannot do advanced optical interconnect at SuperPoD scale" — Hi-ONE NPO is now a named product path, still unverified in volume.

**Supports (named constraint / HBM):** Same NVDA thesis's **software + manufacturing-scale** moat — Xu's no-broad-export stance, DeepSeek **160k** 950DT shortfall, **+60%** 950DT reprice, and Bloomberg's train-on-Nvidia / infer-on-domestic split are same-day corroboration that pulled-forward slides ≠ installed base. For [[Theses/000660 - SK Hynix]], **supports** scarcity / HBM-content colour if 960DT's **288 GB** (and SuperPoD ~1 PB HBM framing) ships into China AI clusters — consistent with prior vault Ascend-HBM stress ([[Research/2026-09-11 - 000660 - China Ascend HBM Shortage Price Hike - news]]) — but **does not fire** Conviction Triggers → HIGH/LOW/CLOSE (no Rubin allocation, no CXMT qualification, no HBM ASP contract print, no disclosed SKH→Huawei supply link). Rui Ma's **15,488 → 4,096** SuperPoD size cut is a named caveat against treating the system roadmap as monotonic upside.

**Does not rewrite** NVDA CUDA lock-in or 000660 Rubin HBM4 sole-source legs. **Conviction/status unchanged** for NVDA (Medium) and 000660 (High). Soft adjacency only: optical/networking TAM (Hi-ONE displacing 800G pluggables) — no Live Holdings optical pure-play action from this note alone.

## Source Excerpts

> "The Ascend 960DT is expected to be ready in Q1 2027. Ascend 960 chips are launching ahead of schedule, doubling performance and advancing year by year." — Huawei spokesperson to TechCrunch, 17 Sep 2026

> "The chip will feature up to 2 PFLOPs of FP8 and 4 PFLOPs of FP4 compute. In terms of memory, the chip will feature 288 GB of HBM operating at 9.6 TB/s, a 2.4x increase over the Ascend 950 series." — Wccftech on Ascend 960DT

> "The Huawei Atlas 960E SuperPoD has also been announced as the industry's first solution with NPO (Near-Package Optics)… The system will offer 8 Exaflops of FP8 and 16 Exaflops of FP4… total of 4096 NPUs… massive 256 TB unified memory pool." — Wccftech

> "In the Ascend 960 SuperPoD, around 5,500 Hi-ONE units can replace the 48,000 800G optical modules that would otherwise be required, reducing power consumption by more than 550kW… availability will reach 99.8%." — TechNode

> "The newly announced Ascend 960 SuperPoD supports up to 4,096 NPU cards, delivering up to 8E FP8 computing power and up to 1PB of HBM capacity." — TechNode

> "The chip itself is coming WAY earlier, but the SuperPoD they announced is much smaller than what they originally laid out." — Rui Ma on prior 15,488 vs announced 4,096 (via TechCrunch)

> "DeepSeek plans to deploy at least 160,000 Ascend 950DT chips… but Huawei cannot yet fulfill an order of that size. The company also raised prices for the 950DT by 60% over the summer…" — ZeroHedge / Bloomberg

> "We are doing some testing … providing some supply to those countries, but the volume is quite limited." — Eric Xu on overseas supply (Nikkei via ZeroHedge)

> "More than 1,000 sets of Atlas SuperPoD have already been deployed, with about 370 customers." — Wang Tao (SEDaily / Reuters)

Also reported by:
- [TechCrunch — Huawei plans Q1 2027 launch of new AI chip](https://techcrunch.com/2026/09/17/huawei-plans-q1-2027-launch-of-new-ai-chip-as-it-takes-on-nvidia/)
- [ZeroHedge — Huawei Pulls Its Nvidia-Killer Forward To Q1](https://www.zerohedge.com/ai/huawei-pulls-its-nvidia-killer-forward-q1-theres-catch)
- [Seoul Economic Daily — Huawei Moves Up AI Chip Launch](https://en.sedaily.com/international/2026/09/17/huawei-moves-up-ai-chip-launch-vowing-to-become-nvidia)
- [TechNode — Ascend 960 SuperPoD with NPO](https://technode.com/2026/09/17/huawei-unveils-ascend-960-superpod-with-npo-technology-to-power-next-generation-ai-infrastructure/)
